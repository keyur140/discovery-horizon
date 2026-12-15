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
LABEL = {"g1-talkie1930": "talkie-1930 (13B)", "g2-tw-base": "TypewriterLM-1913 base (7B)",
         "g3-tw-sft": "TypewriterLM-1913 SFT (7B)", "g4-controls": "Modern controls (7B, 13B)",
         "g5-small": "TimeCapsule + Mr. Chatterbox", "z-finish": "Blind judges + analysis"}
STATE = {"RUNNING": "Running", "QUEUED": "Running", "COMPLETE": "Done", "ERROR": "Failed", "CANCEL": "Failed"}
prev = json.loads((HERE / "status.json").read_text()) if (HERE / "status.json").exists() else {}
prev_jobs = {j["job"]: j for j in prev.get("jobs", [])}
jobs = []
for job, spec in JOBS.items():
    done = set(prev_jobs.get(job, {}).get("models_done", []))
    if OUT:
        for f in glob.glob(str(OUT / job / "**" / "study1_sessions" / f"{job}_*.json"), recursive=True):
            s = json.load(open(f))
            done |= {m for m, r in s.get("models", {}).items() if isinstance(r, dict) and r.get("rc") == 0}
            if job == "z-finish" and s.get("finish_rc") == 0:
                done.add("finish")
    models = spec["group"] or ["finish"]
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
    jobs.append({"job": job, "label": label, "models": models, "models_done": sorted(done & set(models)),
                 "state": state, "hw": "2× T4 GPU" if spec["gpu"] else "CPU"})
status = {"run_id": "study1", "started": prev.get("started", "2026-12-15T01:15Z"),
          "updated": datetime.now(timezone.utc).strftime("%d %b %Y, %H:%M UTC"), "jobs": jobs}
(HERE / "status.json").write_text(json.dumps(status, indent=1) + "\n")
print(sum(len(j["models_done"]) for j in jobs), "models done;", {j["job"]: j["state"] for j in jobs})
