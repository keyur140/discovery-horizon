# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Write kaggle/study1/status.json (read by the live page) from the job list, the Kaggle
kernel states and the downloaded job outputs.

    python kaggle/study1/update_status.py [OUTPUTS_DIR]

OUTPUTS_DIR holds one folder per job as downloaded with `kaggle kernels output`; a model
counts as done when its session record says rc 0 for it.
"""
import glob, json, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from make_jobs import JOBS, USER  # noqa: E402

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else None
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))


def expected_rows():
    """Rows each model must produce (multiple-choice rows + open answers), by the same
    rules as the frozen runner's _has_pending (src/dh/runner.py)."""
    from dh import prompts
    from dh.benchmark import check_all, eligible, load_items, load_lexicon
    from dh.runner import _p, all_conditions, expand_models, load_config
    from dh.split import select
    cfgp = str(ROOT / "config" / "study.yaml")
    cfg, mcfg, _ = load_config(cfgp)
    items = load_items(_p(cfgp, cfg["items"]))
    chk = check_all(items, load_lexicon(_p(cfgp, cfg["lexicon"])))
    valid = select([i for i in items if i.id not in chk["errors"]], "locked", universe=[i.id for i in items])
    placebo = prompts.placebo_map(valid, int(cfg["run_seed"]))
    exp = {}
    for spec in expand_models(mcfg):
        if not spec.enabled or spec.role == "judge":
            continue
        gen = spec.backend != "hf_masked"
        n = 0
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
                n += 1
        if gen and cfg.get("open_ended", {}).get("enabled"):
            n += sum(1 for it in valid if eligible(it, spec.cutoff_year) == "foresight") * cfg["open_ended"].get("samples", 1)
        exp[spec.id] = n
    return exp


def rows_done(job):
    """Rows saved so far for each model, from the newest downloaded output of this job."""
    got = {}
    if not OUT:
        return got
    for f in glob.glob(str(OUT / "**" / job / "**" / "runs" / "study1" / "raw" / "*.jsonl"), recursive=True):
        name = Path(f).name
        if name.startswith(("mc_", "open_")):
            m = name.split("_", 1)[1][:-6]
            keys = set()
            for l in open(f, encoding="utf-8"):
                if l.strip():
                    r = json.loads(l)
                    keys.add((r.get("condition"), r["item"], r.get("sample")))
            got[(name[:3], m)] = max(got.get((name[:3], m), 0), len(keys))
    out = {}
    for (kind, m), n in got.items():
        out[m] = out.get(m, 0) + n
    return out


EXP = expected_rows()
LABEL = {"g0-repack": "talkie repack check (prereg 5.3)", "g1-talkie1930": "talkie-1930 (13B)", "g2-tw-base": "TypewriterLM-1913 base (7B)",
         "g3-tw-sft": "TypewriterLM-1913 SFT (7B)", "g4-controls": "Modern controls (7B, 13B)",
         "g5-small": "TimeCapsule + Mr. Chatterbox", "z-finish": "Blind judges + analysis"}
STATE = {"RUNNING": "Running", "QUEUED": "Running", "COMPLETE": "Done", "ERROR": "Failed", "CANCEL": "Failed"}
prev = json.loads((HERE / "status.json").read_text()) if (HERE / "status.json").exists() else {}
prev_jobs = {j["job"]: j for j in prev.get("jobs", [])}
jobs = []
for job, spec in JOBS.items():
    done = set(prev_jobs.get(job, {}).get("models_done", []))
    if OUT:
        for f in glob.glob(str(OUT / "**" / job / "**" / "study1_sessions" / f"{job}_*.json"), recursive=True):
            s = json.load(open(f))
            done |= {m for m, r in s.get("models", {}).items() if isinstance(r, dict) and r.get("rc") == 0}
            if job == "z-finish" and s.get("finish_rc") == 0:
                done.add("finish")
        if glob.glob(str(OUT / "**" / job / "**" / "study1_sessions" / "talkie_repack_check.json"), recursive=True):
            done.add("repack-check")
    models = spec["group"] or (["repack-check"] if spec.get("talkie") else ["finish"])
    rd = rows_done(job)
    for m in spec["group"]:
        if EXP.get(m) and rd.get(m, 0) >= EXP[m]:
            done.add(m)
    try:
        r = subprocess.run(["kaggle", "kernels", "status", f"{USER}/dh-study1-{job}"], capture_output=True, text=True, timeout=60)
        raw = r.stdout.split("KernelWorkerStatus.")[-1].strip().strip('"') if "KernelWorkerStatus." in r.stdout else None
    except Exception:
        raw = None
    state = STATE.get(raw, "Queued") if raw else "Queued"
    if state == "Done" and len(done & set(models)) < len(models):
        state = "Resuming"   # session ended at the 12 h limit; next session continues
    if len(done & set(models)) == len(models):
        state = "Done"
    label = LABEL.get(job) or f"StoriesLM {spec['group'][0][-4:]}–{spec['group'][-1][-4:]}"
    prev_rows = prev_jobs.get(job, {}).get("rows", {})
    rows = {m: max(rd.get(m, 0), prev_rows.get(m, 0)) for m in spec["group"]}
    jobs.append({"job": job, "label": label, "models": models, "models_done": sorted(done & set(models)),
                 "rows": rows, "rows_expected": {m: EXP.get(m, 0) for m in spec["group"]},
                 "state": state, "hw": "2× T4 GPU" if spec["gpu"] else "CPU"})
status = {"run_id": "study1", "started": prev.get("started", "2026-12-15T01:15Z"),
          "updated": datetime.now(timezone.utc).strftime("%d %b %Y, %H:%M UTC"), "jobs": jobs}
(HERE / "status.json").write_text(json.dumps(status, indent=1) + "\n")
print(sum(len(j["models_done"]) for j in jobs), "models done;", sum(sum(j["rows"].values()) for j in jobs), "of",
      sum(sum(j["rows_expected"].values()) for j in jobs), "rows;", {j["job"]: j["state"] for j in jobs})
