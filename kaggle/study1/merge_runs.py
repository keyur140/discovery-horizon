# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Merge the Kaggle job outputs of the confirmatory run into one run folder.

    python kaggle/study1/merge_runs.py DEST SOURCE [SOURCE ...] [--config FILE] [--partial]

Every run folder found under a SOURCE is one part. The merge copies saved rows byte for
byte and stops at the first problem. It checks that
  1. every part used the same questions, configs and code, under the same MATCH lock;
  2. every model has exactly the rows the frozen runner asks for: none missing, extra or double;
  3. two copies of one model never disagree (an older copy must be an exact part of the newer);
  4. every saved reasoning-aid text matches its SHA-256;
  5. the leak probes and the float32 precision rows are complete;
  6. the model revision that was loaded is the one in the locked config.
DEST/MERGE.json records where every model came from, its row counts and file hashes.
It reads row keys and hashes and prints counts, never a score. --partial skips models that
are not complete yet (for testing the merge while the run is still going).
"""
import argparse, glob, hashlib, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))


def plan(config=None):
    """What each model must have saved, by the same rules as the frozen runner
    (src/dh/runner.py: run, _has_pending, precision_subset).

    Returns {model: {"spec", "rows": {(file, condition, item, sample)}, "temporal": ids,
    "mink": ids, "precision": ids}}."""
    from dh import prompts
    from dh.benchmark import check_all, eligible, load_items, load_lexicon
    from dh.probes import load_probes
    from dh.runner import _p, all_conditions, expand_models, load_config, precision_subset
    from dh.split import select
    cfgp = str(config or ROOT / "config" / "study.yaml")
    cfg, mcfg, _ = load_config(cfgp)
    items = load_items(_p(cfgp, cfg["items"]))
    chk = check_all(items, load_lexicon(_p(cfgp, cfg["lexicon"])))
    valid = select([i for i in items if i.id not in chk["errors"]], cfg.get("split", "locked"),
                   universe=[i.id for i in items])
    seed = int(cfg["run_seed"])
    placebo = prompts.placebo_map(valid, seed)
    probes = {p["id"] for p in load_probes(_p(cfgp, cfg["temporal_probes"]))}
    oe, pc = cfg.get("open_ended", {}), cfg.get("robustness", {}).get("precision_check", {})
    precise = {it.id for it in precision_subset(valid, cfg, seed)} if pc.get("enabled") else set()
    out = {}
    for spec in expand_models(mcfg):
        if not spec.enabled or spec.role == "judge":
            continue
        gen, rows = spec.backend != "hf_masked", set()
        for cond in all_conditions(cfg):
            for it in valid:
                role = eligible(it, spec.cutoff_year)
                if role == "excluded" and not (cond == "direct" and cfg.get("given_context_secondary")):
                    continue
                if cond != "direct" and role != "foresight":
                    continue
                if cond not in ("direct", *prompts.WORDINGS) and not gen:
                    continue
                if cond == "cross_field" and not it.raw.get("cross_field_context"):
                    continue
                if cond == "cross_field_placebo" and it.id not in placebo:
                    continue
                rows.add(("mc", cond, it.id, None))
        if gen and oe.get("enabled"):
            rows |= {("open", "open_direct", it.id, s) for it in valid if eligible(it, spec.cutoff_year) == "foresight"
                     for s in range(oe.get("samples", 1))}
        small = (spec.backend == "hf_causal" and spec.dtype != "float32" and not spec.quantization
                 and spec.params_b <= pc.get("max_params_b", 3.5))
        direct = {r[2] for r in rows if r[1] == "direct"}
        out[spec.id] = {"spec": spec, "rows": rows, "temporal": probes, "mink": {it.id for it in valid},
                        "precision": precise & direct if small else set()}
    return out


def _lines(path):
    """(raw line, parsed row) for every saved row of a .jsonl file."""
    path = Path(path)
    if not path.exists():
        return []
    return [(l, json.loads(l)) for l in path.read_text(encoding="utf-8").splitlines(keepends=True) if l.strip()]


def _by_key(rows, keyf, what):
    out = {}
    for line, r in rows:
        k = keyf(r)
        if k in out:
            raise SystemExit(f"{what}: row {k} is saved twice")
        out[k] = line if line.endswith("\n") else line + "\n"
    return out


def _compare(what, have, want):
    if have != want:
        raise SystemExit(f"{what}: {len(want - have)} rows missing, {len(have - want)} not asked for")


def find_parts(sources):
    """Run folders under the sources, each with its own session records."""
    runs = sorted({Path(f).parent.parent for s in sources
                   for f in glob.glob(f"{glob.escape(str(s))}/**/raw/mc_*.jsonl", recursive=True)})
    parts = []
    for i, rd in enumerate(runs):
        side = Path(f"{rd}_sessions")
        ses = sorted((json.loads(f.read_text()) for f in side.glob("*.json") if f.name != "talkie_repack_check.json"),
                     key=lambda s: s["started_utc"])
        # a job can score small models next to a large one, in a folder whose name ends in "-side"
        name = (ses[-1]["job"] if ses else f"part{i + 1}") + ("-side" if rd.parent.parent.name.endswith("-side") else "")
        parts.append({"dir": rd, "name": name, "sessions": ses})
    # the repack check has no scored rows, so its folder is found by its record
    checks = [Path(f) for s in sources for f in glob.glob(f"{glob.escape(str(s))}/**/talkie_repack_check.json", recursive=True)]
    return parts, checks


def merge(dest, sources, config=None, partial=False):
    dest = Path(dest)
    if dest.exists() and any(dest.iterdir()):
        raise SystemExit(f"{dest} is not empty")
    want = plan(config)
    parts, checks = find_parts(sources)
    if not parts:
        raise SystemExit("no run folder found under the sources")

    # 1. same inputs and lock everywhere
    inputs = {json.dumps({k: list(v.values()) if isinstance(v, dict) else v
                          for k, v in json.loads((p["dir"] / "inputs.json").read_text()).items()}, sort_keys=True) for p in parts}
    if len(inputs) != 1:
        raise SystemExit("the parts did not all use the same questions, configs and code")
    locks = [s["lock"] for p in parts for s in p["sessions"]]
    if any(l["status"] != "MATCH" for l in locks) or len({l["lock_sha256"] for l in locks}) > 1:
        raise SystemExit("a session did not run under the MATCH lock")

    (dest / "raw").mkdir(parents=True)
    (dest / "models").mkdir()
    report, skipped, probe_lines = {}, [], {"probe_temporal": [], "probe_mink": []}
    for m, w in want.items():
        # 3. choose the copy with the most rows; every other copy must be an exact part of it
        copies = []
        for p in parts:
            got = {}
            for kind in ("mc", "open"):
                got.update(_by_key(_lines(p["dir"] / "raw" / f"{kind}_{m}.jsonl"),
                                   lambda r, k=kind: (k, r["condition"], r["item"], r.get("sample")), f"{p['name']} {kind}_{m}"))
            if got:
                copies.append((len(got), p, got))
        if not copies:
            skipped.append(m)
            continue
        copies.sort(key=lambda c: c[0])
        n, part, rows = copies[-1]
        for _, other, got in copies[:-1]:
            if any(rows.get(k) != line for k, line in got.items()):
                raise SystemExit(f"{m}: the copies in {part['name']} and {other['name']} disagree")
        if partial and set(rows) != w["rows"]:
            skipped.append(m)
            continue
        # 2. exactly the rows the frozen runner asks for
        _compare(m, set(rows), w["rows"])
        for line in rows.values():
            r = json.loads(line)
            if r["model"] != m:
                raise SystemExit(f"{m}: a row belongs to {r['model']}")
            # 4. saved reasoning-aid text is intact
            if "scaffold_text" in r and hashlib.sha256(r["scaffold_text"].encode()).hexdigest() != r["scaffold_sha256"]:
                raise SystemExit(f"{m}: the saved text of {r['item']} does not match its hash")
        # 5. probes and precision rows
        for name, ids, key in (("probe_temporal", w["temporal"], "probe_id"), ("probe_mink", w["mink"], "item")):
            mine = [(l, r) for l, r in _lines(part["dir"] / "raw" / f"{name}.jsonl") if r["model"] == m]
            saved = _by_key(mine, lambda r: r[key], f"{m} {name}")
            _compare(f"{m} {name}", set(saved), ids)
            probe_lines[name] += saved.values()
        prec = _by_key(_lines(part["dir"] / "raw" / f"precision_{m}.jsonl"), lambda r: r["item"], f"{m} precision")
        _compare(f"{m} precision", set(prec), w["precision"])
        # 6. the revision that was loaded
        info = json.loads((part["dir"] / "models" / f"{m}.json").read_text())
        pinned, loaded = w["spec"].revision, info.get("resolved_revision")
        if pinned and loaded != pinned:
            raise SystemExit(f"{m}: loaded revision {loaded}, but the locked config pins {pinned}")
        files = {}
        for f in (*(f"raw/{k}_{m}.jsonl" for k in ("mc", "open", "precision")), f"models/{m}.json"):
            if (part["dir"] / f).exists():
                data = (part["dir"] / f).read_bytes()
                (dest / f).write_bytes(data)
                files[f] = hashlib.sha256(data).hexdigest()
        report[m] = {"job": part["name"], "rows": n, "precision_rows": len(prec), "revision": loaded, "sha256": files}
    if skipped and not partial:
        raise SystemExit(f"not in any part: {', '.join(skipped)}")
    for name, lines in probe_lines.items():
        (dest / "raw" / f"{name}.jsonl").write_text("".join(lines), encoding="utf-8")

    # how the parts were run: session records, environment and log of every job
    sessions = []
    for p in parts:
        d = dest / "jobs" / p["name"]
        d.mkdir(parents=True, exist_ok=True)
        for f in ("environment.json", "log.txt"):
            if (p["dir"] / f).exists():
                (d / f).write_bytes((p["dir"] / f).read_bytes())
        for s in p["sessions"]:
            (d / f"session_{s['started_utc'].replace(':', '').replace('-', '')}.json").write_text(json.dumps(s, indent=1))
            one = {"job": s["job"], "started": s["started_utc"], "ended": s.get("ended_utc"), "models": s["group"]}
            if one not in sessions:
                sessions.append(one)
    for f in checks[:1]:
        (dest / "talkie_repack_check.json").write_bytes(f.read_bytes())
    sessions.sort(key=lambda s: s["started"])
    # run.json lets the final `dh run` continue this folder: same lock, all sessions listed
    (dest / "run.json").write_text(json.dumps({
        "lock": locks[0] if locks else {}, "sessions": sessions,
        **({"started": sessions[0]["started"]} if sessions else {})}, indent=1))
    total = sum(r["rows"] for r in report.values())
    (dest / "MERGE.json").write_text(json.dumps({
        "tool": "kaggle/study1/merge_runs.py", "tool_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "models": report, "n_models": len(report), "n_rows": total, "not_complete": skipped,
        "inputs_sha256": hashlib.sha256(next(iter(inputs)).encode()).hexdigest()}, indent=1))
    print(f"merged {len(report)} of {len(want)} models, {total:,} rows, from {len(parts)} parts into {dest}"
          + (f"; left out (not complete): {len(skipped)}" if skipped else ""))
    return dest


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dest")
    ap.add_argument("sources", nargs="+")
    ap.add_argument("--config")
    ap.add_argument("--partial", action="store_true")
    a = ap.parse_args()
    merge(a.dest, a.sources, a.config, a.partial)
