# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Splitting the run into Kaggle jobs and merging them must equal one run done in one go
(kaggle/study1/merge_runs.py), shown on simulated models."""
import json
import shutil
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "kaggle" / "study1")]
from dh.report import write_report  # noqa: E402
from dh.runner import run  # noqa: E402
from merge_runs import merge, plan  # noqa: E402

JOBS = {"jobA": ["sim-1875-1b", "sim-1913-7b"], "jobB": ["sim-1930-13b", "sim-modern"]}


@pytest.fixture(scope="module")
def split(tmp_path_factory):
    """One whole run, and the same run split into two jobs plus an older, shorter copy of jobA."""
    t = tmp_path_factory.mktemp("merge")
    cfg = yaml.safe_load((ROOT / "config" / "simulation.yaml").read_text())
    lines = (ROOT / cfg["items"]).read_text(encoding="utf-8").splitlines(keepends=True)
    (t / "items.jsonl").write_text("".join(lines[::8]), encoding="utf-8")
    cfg.update(items=str(t / "items.jsonl"), models_file=str(ROOT / "config" / cfg["models_file"]),
               open_ended={"enabled": True, "samples": 1},
               robustness={"wording_variants": ["direct_wording_b", "direct_wording_c"]})
    for k in ("lexicon", "temporal_probes", "lock_file"):
        cfg[k] = str(ROOT / cfg[k])
    config = t / "sim.yaml"
    config.write_text(yaml.safe_dump(cfg))
    run(config, run_id="study1", out_root=t / "whole")
    for i, (job, models) in enumerate(JOBS.items()):
        out = t / "in" / job / "runs"
        for m in models:
            run(config, run_id="study1", out_root=out, only_models=[m], skip_judges=True)
        (out / "study1_sessions").mkdir()
        (out / "study1_sessions" / f"{job}_1.json").write_text(json.dumps({
            "job": job, "group": models, "started_utc": f"2026-12-15T0{i}:00:00Z", "ended_utc": "2026-12-15T09:00:00Z",
            "lock": {"status": "MATCH", "lock_sha256": None}}))
    old = t / "in" / "jobA_session1"
    shutil.copytree(t / "in" / "jobA", old)
    f = old / "runs" / "study1" / "raw" / "mc_sim-1913-7b.jsonl"
    f.write_text("".join(f.read_text().splitlines(keepends=True)[:-7]))
    return t, config


def test_merged_parts_equal_one_run(split, tmp_path):
    t, config = split
    rd = merge(tmp_path / "study1", [t / "in"], config)
    raw = {f.name: f.read_bytes() for f in (rd / "raw").glob("*.jsonl")}
    run(config, run_id="study1", out_root=tmp_path)            # the final step: nothing left to score
    assert raw == {f.name: f.read_bytes() for f in (rd / "raw").glob("*.jsonl")}
    whole = t / "whole" / "study1"
    assert set(raw) == {f.name for f in (whole / "raw").glob("*.jsonl")}
    for name in raw:
        assert sorted(raw[name].splitlines()) == sorted((whole / "raw" / name).read_bytes().splitlines()), name
    assert (rd / "scores.csv").read_bytes() == (whole / "scores.csv").read_bytes()
    a, b = (json.loads((Path(write_report(d, B=40)).parent / "results.json").read_text()) for d in (rd, whole))
    for k in ("horizon", "descriptives", "H4_scaffolds", "robustness_wording", "leak_temporal", "equivalence_tost"):
        assert a[k] == b[k], k
    info = json.loads((rd / "MERGE.json").read_text())
    assert info["n_models"] == 4 and not info["not_complete"]
    assert info["n_rows"] == sum(len(w["rows"]) for w in plan(config).values())
    assert len(json.loads((rd / "run.json").read_text())["sessions"]) == 4   # three job sessions and the final one


@pytest.mark.parametrize("fault, message", [("missing", "rows missing"), ("double", "saved twice"), ("text", "does not match its hash"),
                                            ("copies", "disagree"), ("probe", "rows missing"), ("lock", "MATCH lock"),
                                            ("inputs", "same questions")])
def test_merge_stops_on_a_fault(split, tmp_path, fault, message):
    t, config = split
    src = tmp_path / "in"
    shutil.copytree(t / "in", src)
    rd = src / "jobB" / "runs" / "study1"
    f = rd / "raw" / "mc_sim-1930-13b.jsonl"
    rows = f.read_text().splitlines(keepends=True)
    if fault == "missing":
        f.write_text("".join(rows[1:]))
    elif fault == "double":
        f.write_text("".join(rows + rows[:1]))
    elif fault == "text":
        i, r = next((i, json.loads(l)) for i, l in enumerate(rows) if json.loads(l)["scaffold_text"])
        rows[i] = json.dumps({**r, "scaffold_text": r["scaffold_text"] + "!"}) + "\n"
        f.write_text("".join(rows))
    elif fault == "copies":
        g = src / "jobA_session1" / "runs" / "study1" / "raw" / "mc_sim-1913-7b.jsonl"
        g.write_text(g.read_text().replace('"pred_pmi": 0', '"pred_pmi": 3', 1))
    elif fault == "probe":
        g = rd / "raw" / "probe_mink.jsonl"
        g.write_text("".join(g.read_text().splitlines(keepends=True)[1:]))
    elif fault == "lock":
        g = next((src / "jobB" / "runs" / "study1_sessions").glob("*.json"))
        g.write_text(g.read_text().replace("MATCH", "DEVIATION"))
    elif fault == "inputs":
        g = rd / "inputs.json"
        g.write_text(json.dumps({**json.loads(g.read_text()), "code_tree_sha256": "0" * 64}))
    with pytest.raises(SystemExit, match=message):
        merge(tmp_path / "study1", [src], config)
