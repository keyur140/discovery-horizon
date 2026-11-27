#!/usr/bin/env python3
# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Exploratory pilot on the 100 PRACTICE items, before registration.

What it is for: checking that every real model downloads, loads and runs on the
free hardware, how long each takes, and that the full pipeline produces a report.
What it is NOT for: testing hypotheses. The runner refuses to score the locked
items until the preregistration lock matches, so nothing here can touch them.

It runs each model on its own (so one failure does not stop the rest), records
the time and outcome of each, then runs the judges and the analysis, and writes
PILOT_SUMMARY.md with an estimate of the time the full run will need.

    python scripts/pilot.py                      # all enabled models
    python scripts/pilot.py --models talkie-1930-13b-base   # one model per Kaggle session
    python scripts/pilot.py --finish             # judges + analysis + summary only

Rules the author follows (prereg 3.1): hypotheses, thresholds and analyses are
not changed because of pilot results. Only bugs and technical settings (memory,
dtype, batch size) may change, and every change is logged in docs/DECISIONS.md.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from dh.authorship import author_markdown  # noqa: E402
from dh.hashing import sha256_file, write_manifest  # noqa: E402
from dh.provenance import utcnow  # noqa: E402
from dh.runner import expand_models, load_config  # noqa: E402

_SPLIT = ROOT / "benchmark" / "split.json"
N_LOCKED = json.loads(_SPLIT.read_text())["n_locked"] if _SPLIT.exists() else 400
N_PILOT = 100  # the v0.4 practice items every pilot part scored
LOCKED_PER_PRACTICE = N_LOCKED / N_PILOT


def dh(*args, log=None):
    t0 = time.time()
    env = {**os.environ, "PYTHONPATH": str(ROOT / "src") + os.pathsep + os.environ.get("PYTHONPATH", "")}
    p = subprocess.run([sys.executable, "-m", "dh", *args], cwd=ROOT, capture_output=True, text=True, env=env)
    if log:
        log.write(p.stdout + p.stderr)
        log.flush()
    return p.returncode, time.time() - t0, (p.stdout + p.stderr).strip().splitlines()[-6:]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=str(ROOT / "config" / "study.yaml"))
    ap.add_argument("--run-id", default="pilot")
    ap.add_argument("--models", nargs="*", help="only these model ids (default: all enabled, judges last)")
    ap.add_argument("--finish", action="store_true", help="skip per-model scoring; run judges, analysis, summary")
    ap.add_argument("--bootstrap", type=int, default=500)
    ap.add_argument("--summary-only", action="store_true", help="only rewrite PILOT_SUMMARY.md from saved results")
    a = ap.parse_args()

    cfg, mcfg, _ = load_config(a.config)
    runs = (ROOT / cfg.get("runs_dir", "runs")) if not Path(cfg.get("runs_dir", "runs")).is_absolute() else Path(cfg["runs_dir"])
    rd = runs / a.run_id
    rd.mkdir(parents=True, exist_ok=True)
    tpath = rd / "pilot_timing.json"
    timing = json.loads(tpath.read_text()) if tpath.exists() else {}
    specs = [s for s in expand_models(mcfg) if s.enabled and s.role != "judge" and (s.hf_repo or s.backend == "mock")]
    todo = [s for s in specs if not a.models or s.id in a.models]
    common = ["--config", a.config, "--split", "practice", "--run-id", a.run_id]

    with open(rd.parent / f"{a.run_id}_console.log", "a", encoding="utf-8") as log:
        if a.summary_only:
            pass
        elif not a.finish:
            for s in todo:
                if timing.get(s.id, {}).get("status") == "ok":
                    print(f"skip {s.id} (already done)")
                    continue
                print(f"{utcnow()}  scoring {s.id} on the practice items ...", flush=True)
                rc, sec, tail = dh("run", *common, "--models", s.id, "--no-analyze", "--skip-judges", log=log)
                timing[s.id] = {"status": "ok" if rc == 0 else "FAILED", "minutes": round(sec / 60, 1),
                                "role": s.role, "params_b": s.params_b, "finished": utcnow(),
                                "last_lines": [] if rc == 0 else tail}
                tpath.write_text(json.dumps(timing, indent=2))
                print(f"   -> {timing[s.id]['status']} in {timing[s.id]['minutes']} min", flush=True)
                if rc != 0:
                    print("   " + "\n   ".join(tail), flush=True)
            if a.models:
                print("Partial session done. Run again with other --models, then with --finish.")
                return
        # Judges (open-ended answers) and the full analysis on everything scored so far.
        if not a.summary_only:
            print(f"{utcnow()}  judges + analysis ...", flush=True)
            # "--models __judges_only__" matches no scoring model, so nothing is re-scored here;
            # unfinished models are resumed only by an explicit run (ISSUES.md #9).
            rc, sec, tail = dh("run", *common, "--models", "__judges_only__", "--bootstrap", str(a.bootstrap), log=log)
            timing["_judges_and_analysis"] = {"status": "ok" if rc == 0 else "FAILED", "minutes": round(sec / 60, 1),
                                              "last_lines": [] if rc == 0 else tail}
            tpath.write_text(json.dumps(timing, indent=2))

    # Summary
    res_p = rd / "analysis" / "results.json"
    res = json.loads(res_p.read_text()) if res_p.exists() else {}
    sc = res.get("selfcheck", {})
    q = res.get("quality_rules", {})
    rows = []
    tot = 0.0
    for m, v in timing.items():
        if m.startswith("_"):
            continue
        tot += v["minutes"]
        rows.append(f"| {m} | {v['role']} | {v['status']} | {v['minutes']} | {round(v['minutes'] * LOCKED_PER_PRACTICE / 60, 1)} | "
                    f"{q.get(m, {}).get('status', 'n/a')} |")
    ja = timing.get("_judges_and_analysis", {})
    failed = [m for m, v in timing.items() if v.get("status") == "FAILED"]
    md = [
        "# Pilot summary (exploratory, practice items only)", "", author_markdown(), "",
        f"Run `{a.run_id}`, written {utcnow()}. Split: **practice** (100 items). "
        "This run is exploratory. It checks that the pipeline works on real models; "
        f"it is not a test of any hypothesis, and the {N_LOCKED} locked items were never scored.", "",
        f"- Self-checks: **{sc.get('n_passed', 'NA')} of {sc.get('n_checks', 'NA')} passed**.",
        f"- Models that failed to run: **{', '.join(failed) if failed else 'none'}**.",
        f"- Total scoring time: {round(tot / 60, 1)} h; judges and analysis: {ja.get('minutes', 'NA')} min.",
        f"- Estimated time for the full confirmatory run ({N_LOCKED} locked items, about {LOCKED_PER_PRACTICE:.1f}× the pilot): "
        f"**{round(tot * LOCKED_PER_PRACTICE / 60, 1)} GPU-hours** plus judging.", "",
        "| model | role | status | minutes (pilot) | est. hours (full run) | quality rule |", "|---|---|---|---|---|---|", *rows, "",
        "## Text for the preregistration (section 3.1)", "",
        f"> Before registration, an exploratory pilot was run on the 100 practice items only "
        f"(run `{a.run_id}`, finished {utcnow()[:10]}, report sha256 "
        f"`{sha256_file(rd / 'analysis' / 'report.md') if (rd / 'analysis' / 'report.md').exists() else 'NA'}`), "
        f"to check model loading, memory and run time. No hypothesis, threshold or analysis was changed because "
        f"of its results. Technical changes made after the pilot are listed in docs/DECISIONS.md. "
        f"The pilot is reported separately and is not part of any confirmatory test.", "",
        "## What may and may not change after the pilot", "",
        "- **May change (log each in docs/DECISIONS.md):** a model that fails to load (disable it and say why), "
        "dtype or memory settings, batch sizes, bug fixes.",
        "- **Must not change:** hypotheses, tests, thresholds, the scoring rule, the items, the quality rules.",
        "", "Full report: `analysis/report.md`. Per-model timings: `pilot_timing.json`.",
    ]
    (rd / "PILOT_SUMMARY.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    write_manifest(rd)
    print("\n".join(md[:14]))


if __name__ == "__main__":
    main()
