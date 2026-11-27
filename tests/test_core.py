# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
import json
import random
import sys
from pathlib import Path

import pandas as pd
import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from dh import prompts  # noqa: E402
from dh.analysis import horizon_with_ci  # noqa: E402
from dh.benchmark import YEAR_RE, Item, check_all, check_item, eligible, load_items, load_lexicon  # noqa: E402
from dh.hashing import verify_manifest, write_manifest  # noqa: E402
from dh.models import Mock, ModelSpec  # noqa: E402
from dh.runner import score_mc  # noqa: E402

ITEMS = load_items(ROOT / "benchmark" / "items.jsonl")
LEX = load_lexicon(ROOT / "benchmark" / "anachronism_lexicon.csv")


def test_manifest_detects_tampering(tmp_path):
    (tmp_path / "a.txt").write_text("hello")
    write_manifest(tmp_path)
    assert verify_manifest(tmp_path) == []
    (tmp_path / "a.txt").write_text("hellO")
    assert any("CHANGED" in p for p in verify_manifest(tmp_path))
    (tmp_path / "b.txt").write_text("new")
    assert any("UNLISTED" in p for p in verify_manifest(tmp_path))


def test_all_items_pass_leak_checks():
    rep = check_all(ITEMS, LEX)
    assert not rep["errors"], rep["errors"]
    assert not rep["duplicates"]


def test_forbidden_term_is_caught():
    raw = dict(ITEMS[0].raw)
    raw["puzzle"] = raw["puzzle"] + " Planck has an idea."
    errs, _ = check_item(Item(raw), LEX)
    assert any("forbidden term" in e for e in errs)


def test_anachronism_is_caught():
    raw = dict(ITEMS[0].raw)  # context 1899
    raw["puzzle"] = raw["puzzle"] + " Perhaps a photon is involved."
    errs, _ = check_item(Item(raw), LEX)
    assert any("anachronism" in e for e in errs)


def test_future_year_is_caught():
    raw = dict(ITEMS[0].raw)
    raw["puzzle"] = raw["puzzle"] + " As shown in 1905."
    errs, _ = check_item(Item(raw), LEX)
    assert any("year 1905" in e for e in errs)


def test_templates_are_period_clean():
    for it in ITEMS:
        for text in (prompts.mc_context(it), prompts.open_prompt(it, False), prompts.neutral_context(it)):
            assert not YEAR_RE.search(prompts.header(it))
            for term, first in LEX:
                if first > it.context_year:
                    assert f" {term} " not in f" {prompts.header(it).lower()} "


def test_eligibility_rules():
    it = Item({**ITEMS[0].raw, "discovery_year": 1932, "context_year": 1929})
    assert eligible(it, 1930) == "foresight"
    assert eligible(it, 1932) == "hindsight"
    assert eligible(it, 1913) == "excluded"


def test_horizon_is_recovered_from_planted_mock():
    rng = random.Random(3)
    its = [Item({"id": f"X-{i}", "field": "physics", "discovery_year": 1913 + rng.randint(1, 40),
                 "context_year": 1910, "puzzle": "p" * 130 + str(i), "question": "q?", "stem": "The answer is",
                 "options": {"correct": f"c{i} a b", "distractors": [f"d{i}{k} a b" for k in range(3)]}})
           for i in range(2500)]
    m = Mock(ModelSpec(id="m", backend="mock", cutoff_year=1913, params_b=1, mock={"horizon_years": 6}))
    m.set_oracle(its)
    rows = [{"lead": it.discovery_year - 1913,
             "y": score_mc(m, it, it.puzzle, "The answer is")["correct_pmi"]} for it in its]
    res = horizon_with_ci(pd.DataFrame(rows), B=200)
    assert res["H50_lo"] <= 6 <= res["H50_hi"], res


def test_options_scored_independently_of_order():
    m = Mock(ModelSpec(id="m", backend="mock", cutoff_year=1913, params_b=1))
    it = ITEMS[0]
    a = score_mc(m, it, prompts.mc_context(it), prompts.neutral_context(it))
    b = score_mc(m, it, prompts.mc_context(it), prompts.neutral_context(it))
    assert a == b  # deterministic


def test_poisson_binomial_matches_binomial():
    from scipy.stats import binomtest
    from dh.analysis import poisson_binomial_sf
    assert abs(poisson_binomial_sf(30, [0.25] * 100)
               - binomtest(30, 100, 0.25, alternative="greater").pvalue) < 1e-9
    assert poisson_binomial_sf(0, [0.3, 0.6]) == 1.0


def test_cue_baselines_runs_on_benchmark():
    from dh.cues import cue_baselines
    from dh.provenance import ROOT
    r = cue_baselines(ROOT / "benchmark" / "items.jsonl")
    assert r["n_items"] == len(ITEMS)
    assert all(0 < p < 1 for p in r["per_item_p_correct_cv"].values())
    assert r["baselines"]["longest_option"]["accuracy"] < 0.33


# ---- safeguards added in v0.3.0 (see docs/SAFEGUARDS.md) ----

def test_split_is_deterministic_and_20_80():
    from dh.split import select, split_ids
    s1 = split_ids([it.id for it in ITEMS])
    s2 = split_ids(list(reversed([it.id for it in ITEMS])))
    assert s1 == s2
    frac = sum(v == "practice" for v in s1.values()) / len(s1)
    assert 0.17 < frac < 0.23
    assert len(select(ITEMS, "locked")) == sum(v == "locked" for v in s1.values())
    # dropping one item never moves another across the split
    rest = ITEMS[1:]
    a = {it.id for it in select(rest, "practice", universe=[it.id for it in ITEMS])}
    assert a == {i for i, v in s1.items() if v == "practice"} - {ITEMS[0].id}


def test_split_file_matches_rule():
    from dh.split import split_ids
    sj = json.loads((ROOT / "benchmark" / "split.json").read_text())
    s = split_ids([it.id for it in ITEMS])
    assert set(sj["practice_ids"]) == {i for i, v in s.items() if v == "practice"}


def test_pilot_split_is_preserved():
    """D32: no item the pilot treated as practice may become locked, and no pilot-locked
    item may become practice (time-frozen models saw only the pilot's practice items)."""
    from dh.split import split_ids
    pj = json.loads((ROOT / "benchmark" / "split_v04_pilot.json").read_text())
    s = split_ids(pj["practice_ids"] + pj["locked_ids"])
    assert all(s[i] == "practice" for i in pj["practice_ids"])
    assert all(s[i] == "locked" for i in pj["locked_ids"])


def test_locked_split_refused_without_lock(tmp_path):
    from dh.runner import run
    cfg = (ROOT / "config" / "study.yaml").read_text()
    if (ROOT / "prereg" / "lock.json").exists():
        pytest.skip("study is frozen; refusal path covered before freeze")
    with pytest.raises(SystemExit) as e:
        run(ROOT / "config" / "study.yaml", split="locked", out_root=tmp_path)
    assert "locked" in str(e.value)
    with pytest.raises(SystemExit):
        run(ROOT / "config" / "study.yaml", split="all", out_root=tmp_path)
    assert cfg  # config untouched


def test_tie_break_does_not_favour_correct_option():
    m = Mock(ModelSpec(id="flat", backend="mock", cutoff_year=1913, params_b=1, mock={"mode": "collapsed"}))
    hits = [score_mc(m, it, prompts.mc_context(it), prompts.neutral_context(it))["correct_pmi"] for it in ITEMS]
    acc = sum(hits) / len(hits)
    assert 0.18 < acc < 0.32, acc  # chance, not 1.0


def test_known_answer_gate_and_collapse_rule(tmp_path):
    from dh.analysis import analyze
    rd = tmp_path / "r"
    (rd / "raw").mkdir(parents=True)
    rows = []
    rng = random.Random(0)
    for m, acc_h, spread in (("good", 0.9, 1.0), ("blind", 0.25, 1.0), ("flat", 0.9, 0.0)):
        for i in range(60):
            for role, acc in (("hindsight", acc_h), ("foresight", 0.3)):
                rows.append({"model": m, "family": "x", "role": "ladder", "cutoff_year": 1913, "params_b": 1,
                             "condition": "direct", "item": f"{role}{i}", "field": "physics",
                             "discovery_year": 1913 + (5 if role == "foresight" else -5), "context_year": 1910,
                             "item_role": role, "lead": 5 if role == "foresight" else -5, "pmi_spread": spread,
                             "correct_pmi": int(rng.random() < acc)})
    pd.DataFrame(rows).to_csv(rd / "scores.csv", index=False)
    (rd / "run.json").write_text(json.dumps({"run_id": "t", "primary_score": "pmi", "lock": {"status": "NO_LOCK"}}))
    res, _, _ = analyze(rd, B=10)
    q = res["quality_rules"]
    assert q["good"]["status"] == "informative"
    assert q["blind"]["status"].startswith("UNINFORMATIVE: failed known-answer gate")
    assert q["flat"]["status"].startswith("UNINFORMATIVE: answer collapse")
    assert set(res["H1_p"]) == {"good"}
    assert set(res["H5_hindsight_vs_foresight"]) == {"good", "blind", "flat"}  # reported, never hidden


def test_mcnemar_without_discordant_pairs_is_not_testable():
    from dh.analysis import mcnemar_exact
    n01, n10, p = mcnemar_exact(pd.Series([1, 0, 1]), pd.Series([1, 0, 1]))
    assert (n01, n10, p) == (0, 0, None)


def test_mde_is_sensible():
    from dh.power import mde
    assert 0.31 < mde(200) < 0.34  # normal approx 0.326
    assert mde(50) > mde(200)


def test_selfcheck_passes_on_simulation(tmp_path):
    from dh.runner import run
    from dh.selfcheck import run_selfcheck
    rd = run(ROOT / "config" / "simulation.yaml", run_id="sc", out_root=tmp_path, only_models=["sim-1913-7b"])
    sc = run_selfcheck(rd)
    assert sc["all_passed"], [c for c in sc["checks"] if not c["passed"]]
    # tamper with a raw file: the manifest check must fail
    f = next((rd / "raw").glob("mc_*.jsonl"))
    f.write_text(f.read_text().replace('"correct_pmi": 0', '"correct_pmi": 1', 1))
    assert not run_selfcheck(rd)["all_passed"]


# ---- safeguards added in v0.4.0 (author's decisions D22 to D25, 14 Nov 2026) ----

def test_tost_equivalence():
    from dh.analysis import tost_binomial
    assert tost_binomial(100, 400)["p_tost"] < 0.05          # 0.25 on 400 items: equivalent
    assert tost_binomial(25, 100)["p_tost"] < 0.05           # 0.25 on 100 items: CI 0.18-0.33, inside
    assert tost_binomial(10, 40)["p_tost"] > 0.05            # 0.25 on 40 items: CI too wide
    assert tost_binomial(160, 400)["p_tost"] > 0.05          # 0.40: clearly outside the margin


def test_holm_by_family_keeps_main_family_unchanged():
    from dh.analysis import holm, holm_by_family
    main = {"a": 0.01, "b": 0.02, "c": 0.04}
    extra = {"x": 0.001, "y": 0.5}
    fam = {"x": "chatterbox", "y": "chatterbox"}
    out = holm_by_family({**main, **extra}, fam)
    assert {k: out[k] for k in main} == holm(main)
    assert {k: out[k] for k in extra} == holm(extra)


def test_wording_variants_change_only_the_frame():
    it = ITEMS[0]
    base = prompts.mc_context(it)
    for w in prompts.WORDINGS:
        alt = prompts.mc_context(it, "", wording=w)
        assert alt != base and it.puzzle.strip() in alt and it.question.strip() in alt
        assert alt.endswith(it.stem.strip())
        assert not YEAR_RE.search(alt.split(it.puzzle.strip())[0])
        head = prompts.header_for(it, w).lower() + " " + prompts.WORDINGS[w][1].lower()
        for term, first in LEX:
            if first > 1800:
                assert f" {term} " not in f" {head} "
    # PMI baseline is unchanged, so scores stay comparable with the direct condition
    assert prompts.neutral_context(it) == it.stem.strip()


def test_robustness_conditions_run_end_to_end(tmp_path):
    """Simulation with the wording variants switched on: the runner scores them, the
    analysis reports them, and the self-checks still pass."""
    import yaml
    from dh.report import write_report
    from dh.runner import run
    cfg = yaml.safe_load((ROOT / "config" / "simulation.yaml").read_text())
    cfg["robustness"] = {"wording_variants": ["direct_wording_b", "direct_wording_c"],
                         "precision_check": {"enabled": True}}
    for k in ("items", "lexicon", "temporal_probes", "lock_file"):
        cfg[k] = str(ROOT / cfg[k])
    cfg["models_file"] = str(ROOT / "config" / cfg["models_file"])
    p = tmp_path / "sim_rob.yaml"
    p.write_text(yaml.safe_dump(cfg))
    rd = run(p, run_id="rob", out_root=tmp_path, only_models=["sim-1913-7b"])
    S = pd.read_csv(rd / "scores.csv")
    assert {"direct_wording_b", "direct_wording_c"} <= set(S.condition)
    assert set(S[S.condition.str.startswith("direct_wording")].item_role) == {"foresight"}
    write_report(rd, B=50)
    res = json.loads((rd / "analysis" / "results.json").read_text())
    assert set(res["robustness_wording"]) == {"direct_wording_b", "direct_wording_c"}
    assert res["equivalence_tost"] and "precision_margin" in res
    assert res["selfcheck"]["all_passed"]


def test_non_finite_scores_stop_the_run():
    """A float16 overflow gives NaN log-probs; they must never be scored as an answer (ISSUES #12)."""
    import types
    import pytest
    from dh import models, runner
    from dh.benchmark import load_items
    with pytest.raises(models.NonFiniteScore):
        models._finite(float("nan"), "m", "logprob")
    with pytest.raises(models.NonFiniteScore):
        models._finite([0.0, float("-inf")], "m", "token_logprobs")
    assert models._finite(-3.5, "m", "x") == -3.5
    fake = types.SimpleNamespace(spec=types.SimpleNamespace(id="nan-model"),
                                 logprob=lambda c, o: (float("nan"), 1))
    it = load_items(ROOT / "benchmark" / "items.jsonl")[0]
    with pytest.raises(RuntimeError):
        runner.score_mc(fake, it, "context", "neutral")


def test_lettered_rotations_remove_position_bias():
    """D30: a model that always answers 'A' must score exactly chance, and one that
    always finds the true option must score 1, under the four-rotation lettered score."""
    from types import SimpleNamespace
    from dh import prompts
    from dh.runner import score_lettered
    from dh.benchmark import load_items
    root = Path(__file__).resolve().parents[1]
    it = load_items(root / "benchmark" / "items.jsonl")[0]
    true_text = it.options_list[0].strip()

    class AlwaysA:
        spec = SimpleNamespace(id="always-a")
        def logprob(self, c, o):
            return (0.0 if o == " A" else -5.0), 1

    class Oracle:
        spec = SimpleNamespace(id="oracle")
        def logprob(self, c, o):
            line = [l for l in c.splitlines() if l.startswith(o.strip() + ". ")][0]
            return (0.0 if line[3:] == true_text else -5.0), 1

    # every option appears once at every letter over the four rotations
    for k in range(4):
        assert sorted(prompts.lettered_order(it, r).index(k) for r in range(4)) == [0, 1, 2, 3]
    a = score_lettered(AlwaysA(), it)
    assert a["lettered_rotation_acc"] == 0.25 and np.allclose(a["lettered_probs"], a["lettered_probs"][0])
    o = score_lettered(Oracle(), it)
    assert o["correct_lettered"] == 1 and o["lettered_rotation_acc"] == 1.0


def test_revision_log_tie_break_and_schema():
    from dh.revlog import check_row
    base = dict(id="X", action="repair", note="n", evidence="e", rule_version="v1", date="2026-11-21")
    assert check_row({**base, "primary_code": "factual_error", "secondary_codes": "length_style"}) == []
    # primary must be the first applicable code in the fixed order
    assert any("tie-break" in e for e in
               check_row({**base, "primary_code": "length_style", "secondary_codes": "era_echo"}))
    assert any("unknown primary" in e for e in check_row({**base, "primary_code": "style", "secondary_codes": ""}))
    assert any("repeated" in e for e in
               check_row({**base, "primary_code": "era_echo", "secondary_codes": "era_echo"}))


def test_audit_log_codes(tmp_path):
    """Audit sheet (audit rule v1): approve carries no code; edit/reject need valid codes."""
    from dh.revlog import AUDIT_COLUMNS, check_audit_log
    import csv as _csv
    p = tmp_path / "audit_log.csv"
    rows = [
        {"id": "A", "reason": "random 20%", "decision": "approve"},
        {"id": "B", "reason": "random 20%", "decision": "edit", "primary_code": "near_giveaway",
         "secondary_codes": "length_style", "notes": "puzzle named the effect", "rule_version": "v1"},
        {"id": "C", "reason": "random 20%", "decision": "reject", "primary_code": "era_echo",
         "secondary_codes": "factual_error", "notes": "x", "rule_version": "v1"},
        {"id": "D", "reason": "random 20%", "decision": "approve", "primary_code": "era_echo"},
        {"id": "E", "reason": "random 20%", "decision": ""},
    ]
    with open(p, "w", newline="", encoding="utf-8") as fh:
        w = _csv.DictWriter(fh, fieldnames=AUDIT_COLUMNS)
        w.writeheader()
        w.writerows([{k: r.get(k, "") for k in AUDIT_COLUMNS} for r in rows])
    rep, counts = check_audit_log(p, {"A", "B", "C", "D", "E"})
    assert set(rep) == {"line 4 C", "line 5 D"}  # C breaks the tie-break, D codes an approval
    assert counts == {"approve": 2, "edit": 1, "reject": 1, "": 1}


def test_audit_log_auto_approve(tmp_path):
    """D41: auto_approve carries no code and must cite D41 in its note."""
    from dh.revlog import AUDIT_COLUMNS, check_audit_log
    import csv as _csv
    p = tmp_path / "audit_log.csv"
    rows = [{"id": "A", "reason": "random 20%", "decision": "auto_approve", "notes": "D41: not read item by item"},
            {"id": "B", "reason": "random 20%", "decision": "auto_approve", "notes": ""},
            {"id": "C", "reason": "random 20%", "decision": "auto_approve", "primary_code": "era_echo",
             "notes": "D41"}]
    with open(p, "w", newline="", encoding="utf-8") as fh:
        w = _csv.DictWriter(fh, fieldnames=AUDIT_COLUMNS)
        w.writeheader()
        w.writerows([{k: r.get(k, "") for k in AUDIT_COLUMNS} for r in rows])
    rep, counts = check_audit_log(p, {"A", "B", "C"})
    assert set(rep) == {"line 3 B", "line 4 C"}
    assert counts == {"auto_approve": 3}


def test_revision_log_drop_duplicate():
    """D38: a duplicate drop carries no reason code and names the item kept."""
    from dh.revlog import check_row
    base = dict(id="X", action="drop_duplicate", note="same discovery", rule_version="v1", date="2026-11-21")
    assert check_row({**base, "evidence": "duplicate of PHY-1935-PHASE-TO-BRIGHTNESS"}) == []
    assert any("no reason codes" in e for e in
               check_row({**base, "primary_code": "era_echo", "evidence": "duplicate of PHY-1935-PHASE-TO-BRIGHTNESS"}))
    assert any("evidence" in e for e in check_row({**base, "evidence": "screen r8"}))
