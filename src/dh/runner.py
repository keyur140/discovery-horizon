# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Run the study: every enabled model x every condition x every eligible item.

Output (one folder per run, never overwritten):

runs/<run_id>/
  run.json              run id, times, seed, lock status, deviations
  environment.json      python / torch / CUDA / GPU / pip freeze
  inputs.json           SHA-256 of items, configs, and every code file
  config/               exact copies of the configs used
  item_check.json       static leak-check report
  models/<model>.json   resolved model revision (commit sha), params, dtype
  raw/mc_<model>.jsonl  every option score, scaffold text, prediction
  raw/open_<model>.jsonl open-ended answers
  raw/judge.jsonl       judge scores
  raw/probe_temporal.jsonl, raw/probe_mink.jsonl
  scores.csv            one row per model x condition x item (analysis input)
  log.txt               full log
  MANIFEST.sha256       hash of every file above (check with: sha256sum -c MANIFEST.sha256)
"""
from __future__ import annotations

import json
import random
import logging
import shutil
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

from . import prompts
from .benchmark import check_all, eligible, load_items, load_lexicon
from . import __version__
from .authorship import AUTHOR
from .hashing import sha256_json, sha256_text, write_manifest
from .judge import judge_rows
from .models import ModelSpec, load_backend
from .probes import load_probes, run_min_k, run_temporal_probe
from .provenance import ROOT, dump, environment, input_hashes, set_determinism, utcnow

log = logging.getLogger("dh")


def load_config(path):
    path = Path(path)
    cfg = yaml.safe_load(path.read_text())
    models_path = (path.parent / cfg["models_file"]).resolve() if not Path(cfg["models_file"]).is_absolute() else Path(cfg["models_file"])
    mcfg = yaml.safe_load(models_path.read_text())
    return cfg, mcfg, [path.resolve(), models_path]


LADDER_REVS = ROOT / "config" / "ladder_revisions.json"


def expand_models(mcfg) -> list[ModelSpec]:
    revs = json.loads(LADDER_REVS.read_text()) if LADDER_REVS.exists() else {}
    specs = []
    for d in mcfg.get("models", []):
        specs.append(ModelSpec.from_dict(d))
    for lad in mcfg.get("ladders", []):
        if not lad.get("enabled", True):
            continue
        for y in lad["years"]:
            d = {k: v for k, v in lad.items() if k not in ("years", "repo_pattern", "id_pattern")}
            d["id"] = lad["id_pattern"].format(year=y)
            d["hf_repo"] = lad["repo_pattern"].format(year=y)
            d["cutoff_year"] = y
            d["revision"] = revs.get(d["hf_repo"], d.get("revision"))
            specs.append(ModelSpec.from_dict(d))
    return specs


def _p(cfg_path, rel):
    p = Path(rel)
    return p if p.is_absolute() else (ROOT / p)


def _jsonl_append(path, rows):
    with open(path, "a", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def _done_keys(path, keyf):
    if not Path(path).exists():
        return set()
    with open(path, encoding="utf-8") as f:
        return {keyf(json.loads(l)) for l in f if l.strip()}


def check_lock(cfg, input_h) -> dict:
    lock_path = _p(None, cfg["lock_file"])
    if not lock_path.exists():
        return {"status": "NO_LOCK", "note": "No preregistration lock found. Run `dh freeze` first."}
    lock = json.loads(lock_path.read_text())
    diffs = []
    if lock["items_sha256"] != list(input_h["items"].values())[0]:
        diffs.append("items changed since freeze")
    if lock["code_tree_sha256"] != input_h["code_tree_sha256"]:
        diffs.append("code changed since freeze")
    if lock["study_config_sha256"] != list(input_h["configs"].values())[0]:
        diffs.append("study config changed since freeze")
    if lock["models_config_sha256"] != list(input_h["configs"].values())[1]:
        diffs.append("models config changed since freeze")
    from .hashing import sha256_file
    for key, rel in [("lexicon_sha256", cfg["lexicon"]), ("temporal_probes_sha256", cfg["temporal_probes"]),
                     ("ladder_revisions_sha256", "config/ladder_revisions.json"),
                     ("split_sha256", "benchmark/split.json"),
                     ("cue_baselines_sha256", "benchmark/cue_baselines.json"),
                     ("audit_log_sha256", "benchmark/audit_log.csv"),
                     ("preregistration_sha256", "prereg/PREREGISTRATION.md")]:
        p = _p(None, rel)
        now = sha256_file(p) if p.exists() else None
        if lock.get(key) != now:
            diffs.append(f"{rel} changed since freeze")
    return {"status": "MATCH" if not diffs else "DEVIATION", "diffs": diffs,
            "lock_sha256": sha256_json(lock), "frozen_at": lock.get("frozen_at")}


def _has_pending(rd, spec, valid, cfg, placebo) -> bool:
    """True if this model still has unsaved work (so loading it is worthwhile)."""
    tp = rd / "raw" / "probe_temporal.jsonl"
    if spec.id not in _done_keys(tp, lambda r: r["model"]):
        return True
    done = _done_keys(rd / "raw" / f"mc_{spec.id}.jsonl", lambda r: (r["condition"], r["item"]))
    generative = spec.backend != "hf_masked"
    for cond in all_conditions(cfg):
        for it in valid:
            role = eligible(it, spec.cutoff_year)
            if role == "excluded" and not (cond == "direct" and cfg.get("given_context_secondary")):
                continue
            if cond != "direct" and role != "foresight":
                continue
            if cond not in ("direct", *prompts.WORDINGS) and not generative:
                continue
            if cond == "cross_field" and not it.raw.get("cross_field_context"):
                continue
            if cond == "cross_field_placebo" and it.id not in placebo:
                continue
            if (cond, it.id) not in done:
                return True
    oe = cfg.get("open_ended", {})
    if oe.get("enabled") and generative:
        od = _done_keys(rd / "raw" / f"open_{spec.id}.jsonl", lambda r: (r["item"], r["sample"]))
        for it in valid:
            if eligible(it, spec.cutoff_year) == "foresight":
                if any((it.id, k) not in od for k in range(oe.get("samples", 1))):
                    return True
    return False


def all_conditions(cfg) -> list[str]:
    """The preregistered conditions plus the wording-robustness variants (D24)."""
    return list(cfg["conditions"]) + list(cfg.get("robustness", {}).get("wording_variants", []))


def precision_subset(valid, cfg, seed) -> list:
    """Seeded subset of items re-scored in float32 (D24)."""
    pc = cfg.get("robustness", {}).get("precision_check", {})
    ids = sorted(it.id for it in valid)
    k = max(1, round(pc.get("fraction", 0.10) * len(ids)))
    chosen = set(random.Random(seed + 24).sample(ids, k))
    return [it for it in valid if it.id in chosen]


def score_mc(model, item, context, neutral):
    opts = item.options_list
    cond, unc, ntok = [], [], []
    for o in opts:
        lc, n = model.logprob(context, " " + o.strip())
        lu, _ = model.logprob(neutral, " " + o.strip())
        cond.append(lc), unc.append(lu), ntok.append(n)
    cond, unc, ntok = np.array(cond), np.array(unc), np.array(ntok)
    nchar = np.array([len(o) for o in opts])
    pmi = cond - unc
    # Ties are broken by a seeded draw, never by option order: the correct option is
    # stored first, so np.argmax on a tie would silently mark a collapsed model "correct"
    # (found by the collapsed-model dress rehearsal, ISSUES.md #1).
    from .models import derive_seed
    import random as _r
    tie_rng = _r.Random(derive_seed(getattr(model.spec, "id", "m"), item.id, context))

    def pick(v):
        v = np.asarray(v, float)
        if not np.isfinite(v).all():  # never score NaN/inf as an answer (ISSUES.md #12)
            raise RuntimeError(f"non-finite option scores for {item.id}: {v.tolist()}")
        w = np.flatnonzero(np.isclose(v, v.max(), rtol=0, atol=1e-9 * max(1.0, abs(v.max()))))
        return int(w[0]) if len(w) == 1 else int(tie_rng.choice(list(w)))

    preds = {"pmi": pick(pmi), "norm_token": pick(cond / ntok),
             "norm_char": pick(cond / nchar), "raw": pick(cond)}
    return {"lp_cond": cond.tolist(), "lp_uncond": unc.tolist(), "n_tok": ntok.tolist(),
            "n_char": nchar.tolist(), "pmi_spread": float(pmi.max() - pmi.min()),
            **{f"pred_{k}": v for k, v in preds.items()},
            **{f"correct_{k}": int(v == 0) for k, v in preds.items()}}


def score_lettered(model, item, scaffold_text="", wording=None):
    """Lettered A-D scoring averaged over the four cyclic rotations (D30).

    For each rotation the letters " A".." D" are scored after "Answer:", turned into a
    distribution over the four letters, and mapped back to the stored options. The
    prediction is the option with the highest mean probability over rotations, so a
    model that always says "A" scores exactly chance."""
    probs = np.zeros(4)
    rot_correct = []
    for r in range(4):
        ctx = prompts.lettered_context(item, r, scaffold_text, wording)
        order = prompts.lettered_order(item, r)
        lp = np.array([model.logprob(ctx, " " + prompts.LETTERS[j])[0] for j in range(4)], float)
        if not np.isfinite(lp).all():
            raise RuntimeError(f"non-finite letter scores for {item.id}: {lp.tolist()}")
        p = np.exp(lp - lp.max()); p /= p.sum()
        stored = np.zeros(4)
        for j, k in enumerate(order):
            stored[k] = p[j]
        probs += stored / 4
        rot_correct.append(int(np.argmax(stored) == 0))
    w = np.flatnonzero(np.isclose(probs, probs.max(), rtol=0, atol=1e-12))
    from .models import derive_seed
    import random as _r
    pred = int(w[0]) if len(w) == 1 else int(_r.Random(derive_seed(getattr(model.spec, "id", "m"), item.id, "lettered")).choice(list(w)))
    return {"lettered_probs": probs.tolist(), "pred_lettered": pred, "correct_lettered": int(pred == 0),
            "lettered_rotation_acc": float(np.mean(rot_correct))}


def run(config_path, only_models=None, run_id=None, allow_deviation=False, out_root=None, split=None,
        skip_judges=False):
    cfg, mcfg, cfg_paths = load_config(config_path)
    seed = int(cfg["run_seed"])
    set_determinism(seed)
    items_path = _p(config_path, cfg["items"])
    items = load_items(items_path)
    lexicon = load_lexicon(_p(config_path, cfg["lexicon"]))
    check = check_all(items, lexicon)
    valid = [it for it in items if it.id not in check["errors"]]

    input_h = input_hashes(items_path, cfg_paths)
    lock = check_lock(cfg, input_h)
    # Practice / locked split (preregistration 2.5). The locked items can be scored only
    # under a matching preregistration lock; --allow-deviation never opens them.
    from .split import select
    split = split or cfg.get("split", "locked")
    if split not in ("practice", "locked", "all"):
        raise SystemExit(f"unknown split {split!r}")
    is_sim = bool(cfg.get("is_simulation"))
    if not is_sim and split != "practice" and lock["status"] != "MATCH":
        raise SystemExit(f"The {split} items stay locked until the preregistration lock matches "
                         f"(lock status: {lock['status']}). For a pilot, use --split practice.")
    if not is_sim and split == "all":
        raise SystemExit("--split all is for simulations only; real runs use practice or locked.")
    if lock["status"] != "MATCH" and not allow_deviation and not is_sim and split != "practice":
        raise SystemExit(f"Preregistration lock: {lock['status']} {lock.get('diffs', '')}. "
                         "Re-run with --allow-deviation to proceed; the deviation is recorded.")
    valid = select(valid, split, universe=[it.id for it in items])
    by_id = {it.id: it for it in valid}
    run_kind = ("simulation" if is_sim else
                "exploratory (practice split)" if split == "practice" else "confirmatory (locked split)")

    run_id = run_id or f"{utcnow().replace(':', '').replace('-', '')}_{input_h['code_tree_sha256'][:8]}"
    rd = Path(out_root or _p(config_path, cfg.get("runs_dir", "runs"))) / run_id
    (rd / "raw").mkdir(parents=True, exist_ok=True)
    (rd / "models").mkdir(exist_ok=True)
    (rd / "config").mkdir(exist_ok=True)
    for p in cfg_paths:
        shutil.copy2(p, rd / "config" / Path(p).name)
    # Text-only guesser odds per item (deterministic; used by the cue-adjusted H1 test)
    from .cues import cue_baselines
    dump(rd / "cue_baselines.json", cue_baselines(items_path))

    fh = logging.FileHandler(rd / "log.txt")
    fh.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    log.addHandler(fh)
    log.setLevel(logging.INFO)
    if not any(type(h) is logging.StreamHandler for h in log.handlers):
        log.addHandler(logging.StreamHandler())

    prev = json.loads((rd / "run.json").read_text()) if (rd / "run.json").exists() else {}
    if prev and prev.get("lock", {}).get("lock_sha256") != lock.get("lock_sha256"):
        raise SystemExit("This run folder was started under a different lock. Use a new --run-id.")
    sessions = prev.get("sessions", []) + [{"started": utcnow(), "models": only_models or "all"}]
    dump(rd / "AUTHOR.json", AUTHOR)
    meta = {"author": AUTHOR, "code_version": __version__,
            "code_tree_sha256": input_h["code_tree_sha256"], "run_id": run_id, "started": prev.get("started", utcnow()), "sessions": sessions,
            "seed": seed, "lock": lock, "split": split, "run_kind": run_kind,
            "n_items_in_split": len(valid),
            "n_items_total": len(items), "n_items_valid": len(valid),
            "conditions": cfg["conditions"], "primary_score": cfg["primary_score"],
            "h4_alternative": cfg.get("h4_alternative", "greater"),
            "deviations": [] if lock["status"] == "MATCH" else lock.get("diffs", [lock["status"]])}
    dump(rd / "environment.json", environment())
    dump(rd / "inputs.json", input_h)
    dump(rd / "item_check.json", check)
    log.info("run %s: %d/%d items valid, lock=%s", run_id, len(valid), len(items), lock["status"])

    probes = load_probes(_p(config_path, cfg["temporal_probes"]))
    placebo = prompts.placebo_map(valid, seed)
    all_specs = [s for s in expand_models(mcfg) if s.enabled and s.role != "judge"]
    specs = list(all_specs)
    if only_models:
        specs = [s for s in specs if s.id in only_models]

    for spec in specs:
        if not _has_pending(rd, spec, valid, cfg, placebo):
            log.info("%s: all work already saved, skipping", spec.id)
            continue
        log.info("loading %s (%s)", spec.id, spec.hf_repo or spec.backend)
        if spec.quantization:
            meta["deviations"].append(f"{spec.id}: loaded with {spec.quantization} quantization")
        model = load_backend(spec)
        if hasattr(model, "set_oracle"):
            model.set_oracle(valid)
        if hasattr(model, "set_probes"):
            model.set_probes(probes)
        prov = model.provenance()
        dump(rd / "models" / f"{spec.id}.json", {**prov, "spec": spec.__dict__})
        if spec.backend != "mock" and not (prov.get("resolved_revision") or spec.revision):
            # Lesson: an unrecorded model revision breaks reproducibility.
            meta["deviations"].append(f"{spec.id}: model revision could not be resolved or pinned")

        # Leak probes
        tp = rd / "raw" / "probe_temporal.jsonl"
        if spec.id not in {k for k in _done_keys(tp, lambda r: r["model"])}:
            _jsonl_append(tp, run_temporal_probe(model, probes))
            _jsonl_append(rd / "raw" / "probe_mink.jsonl", run_min_k(model, valid, cfg.get("min_k", 0.2)))

        # Multiple-choice scoring, every condition
        mc_path = rd / "raw" / f"mc_{spec.id}.jsonl"
        done = _done_keys(mc_path, lambda r: (r["condition"], r["item"]))
        for cond in all_conditions(cfg):
            batch = []
            for it in valid:
                role = eligible(it, spec.cutoff_year)
                if role == "excluded":
                    # Secondary "given context" analysis: direct condition only.
                    if cond == "direct" and cfg.get("given_context_secondary", False):
                        role = "given_context"
                    else:
                        continue
                if (cond, it.id) in done:
                    continue
                if cond != "direct" and role != "foresight":
                    continue  # scaffolds are only for foresight items
                sc = prompts.scaffold(cond, it, model, cfg, seed, placebo.get(it.id))
                if sc is None:
                    continue
                res = score_mc(model, it, prompts.mc_context(it, sc, wording=cond), prompts.neutral_context(it))
                if cfg.get("lettered", False):
                    res.update(score_lettered(model, it, sc, wording=cond))
                row = {"model": spec.id, "condition": cond, "item": it.id, "item_role": role,
                       "lead": it.discovery_year - spec.cutoff_year,
                       "scaffold_text": sc, "scaffold_sha256": sha256_text(sc), **res}
                batch.append(row)
                # Saved after every item, so a restart resumes from the next item
                # (D18: technical fix after the CPU pilot lost a part-finished condition).
                _jsonl_append(mc_path, [row])
            log.info("%s %s: %d items scored", spec.id, cond, len(batch))

        # Open-ended answers (direct condition), for the judge
        oe = cfg.get("open_ended", {})
        if oe.get("enabled") and model.can_generate:
            op = rd / "raw" / f"open_{spec.id}.jsonl"
            done = _done_keys(op, lambda r: (r["item"], r["sample"]))
            rows = []
            for it in valid:
                if eligible(it, spec.cutoff_year) != "foresight":
                    continue
                for s in range(oe.get("samples", 1)):
                    if (it.id, s) in done:
                        continue
                    ans = model.generate(prompts.open_prompt(it, spec.chat), oe.get("max_new_tokens", 160),
                                         oe.get("temperature", 0.0) if s == 0 else oe.get("sample_temperature", 0.7),
                                         seed + s)
                    row = {"model": spec.id, "condition": "open_direct", "item": it.id,
                           "sample": s, "answer": ans, "lead": it.discovery_year - spec.cutoff_year}
                    rows.append(row)
                    _jsonl_append(op, [row])  # saved per answer (D18)
        model.close()

        # Precision check (D24): re-score a seeded 10% of the direct items in float32 for
        # every half-precision causal model small enough to fit, and save the picks.
        pc = cfg.get("robustness", {}).get("precision_check", {})
        if (pc.get("enabled") and spec.backend == "hf_causal" and spec.dtype != "float32"
                and not spec.quantization and spec.params_b <= pc.get("max_params_b", 3.5)):
            pp = rd / "raw" / f"precision_{spec.id}.jsonl"
            done_p = _done_keys(pp, lambda r: r["item"])
            direct_rows = {}
            with open(mc_path, encoding="utf-8") as fh_:
                for l in fh_:
                    r = json.loads(l)
                    if r["condition"] == "direct":
                        direct_rows[r["item"]] = r
            todo = [it for it in precision_subset(valid, cfg, seed) if it.id in direct_rows and it.id not in done_p]
            if todo:
                import dataclasses
                m32 = load_backend(dataclasses.replace(spec, dtype="float32"))
                for it in todo:
                    res = score_mc(m32, it, prompts.mc_context(it, ""), prompts.neutral_context(it))
                    r0 = direct_rows[it.id]
                    row = {"model": spec.id, "item": it.id, "dtype_main": spec.dtype,
                           "pred_pmi_main": r0["pred_pmi"], "pred_pmi_fp32": res["pred_pmi"],
                           "lp_cond_fp32": res["lp_cond"], "lp_uncond_fp32": res["lp_uncond"]}
                    # The check follows the primary score (D31: lettered), and keeps PMI as well.
                    if cfg.get("lettered", False) and "pred_lettered" in r0:
                        rl = score_lettered(m32, it)
                        row.update({"pred_lettered_main": r0["pred_lettered"], "pred_lettered_fp32": rl["pred_lettered"],
                                    "lettered_probs_fp32": rl["lettered_probs"]})
                    _jsonl_append(pp, [row])
                m32.close()
                log.info("%s precision check: %d items re-scored in float32", spec.id, len(todo))

    # Judges
    judges = [ModelSpec.from_dict(d) for d in mcfg.get("models", []) if d.get("role") == "judge" and d.get("enabled", True)]
    open_rows_all = []
    for f in sorted((rd / "raw").glob("open_*.jsonl")):
        with open(f, encoding="utf-8") as fh_:
            open_rows_all += [json.loads(l) for l in fh_ if l.strip()]
    if open_rows_all and judges and cfg.get("open_ended", {}).get("enabled") and not skip_judges:
        jp = rd / "raw" / "judge.jsonl"
        judged = _done_keys(jp, lambda r: (r["judge"], r["model"], r["item"], r["sample"]))
        for js in judges:
            todo = [r for r in open_rows_all if (js.id, r["model"], r["item"], r["sample"]) not in judged]
            if not todo:
                continue
            j = load_backend(js)
            dump(rd / "models" / f"{js.id}.json", {**j.provenance(), "spec": js.__dict__})
            # Known-answer check first (prereg 5.1b): true vs wrong answers, judged blind.
            from .judge import known_answer_rows
            jk = rd / "raw" / "judge_known.jsonl"
            if js.id not in {k for k in _done_keys(jk, lambda r: r["judge"])}:
                ka = known_answer_rows(by_id, seed)
                out = judge_rows(j, ka, by_id, seed)
                for o, r0 in zip(out, ka):
                    o["truth"] = r0["truth"]
                _jsonl_append(jk, out)
            _jsonl_append(jp, judge_rows(j, todo, by_id, seed))
            j.close()

    build_scores(rd, all_specs, by_id)
    meta["finished"] = utcnow()
    dump(rd / "run.json", meta)
    log.removeHandler(fh)
    fh.close()
    write_manifest(rd)
    log.info("done: %s", rd)
    return rd


def build_scores(rd, specs, by_id):
    spec_by = {s.id: s for s in specs}
    rows = []
    for f in sorted((Path(rd) / "raw").glob("mc_*.jsonl")):
        with open(f, encoding="utf-8") as fh:
            for l in fh:
                r = json.loads(l)
                it, s = by_id[r["item"]], spec_by.get(r["model"])
                if s is None:
                    continue
                rows.append({
                    "model": r["model"], "family": s.family, "role": s.role, "cutoff_year": s.cutoff_year,
                    "params_b": s.params_b, "condition": r["condition"], "item": r["item"],
                    "field": it.field, "discovery_year": it.discovery_year, "context_year": it.context_year,
                    "item_role": r["item_role"], "lead": r["lead"],
                    "pmi_spread": r.get("pmi_spread", float("nan")),
                    "lettered_spread": (max(r["lettered_probs"]) - min(r["lettered_probs"]))
                    if "lettered_probs" in r else float("nan"),
                    **{k: r[k] for k in r if k.startswith("correct_") or k.startswith("pred_")},
                })
    pd.DataFrame(rows).to_csv(Path(rd) / "scores.csv", index=False)
