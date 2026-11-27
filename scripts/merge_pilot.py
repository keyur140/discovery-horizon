# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Merge every pilot part into runs/pilot-all (D35).
Usage: python scripts/merge_pilot.py benchmark/archive/items_v0.4.0.jsonl
Kaggle part outputs are read from ../kaggle/out_*/ (as downloaded)."""
# Merge every pilot part (all scored on the same v0.4 items file, sha 78696bac...) into runs/pilot-all.
import json, shutil, sys, hashlib
from pathlib import Path
sys.path.insert(0, "src")
import yaml
from dh.runner import expand_models, build_scores
from dh.benchmark import load_items
K = Path(__file__).resolve().parents[2] / "kaggle"
R = Path("runs")
# part dir, label; later parts win on duplicate model ids, so order = priority low -> high
parts = [
  (R/"pilot-cpu", "pilot-cpu (CPU, 6-7 Nov)"),
  (R/"pilot-cpu2", "pilot-cpu2 local (CPU float32)"),
  (K/"out_e/discovery-horizon/runs/pilot-cpu2", "pilot-cpu2 Kaggle CPU e1"),
  (R/"pilot_parts/e2", "pilot-cpu2 Kaggle CPU e2"),
  (R/"pilot_parts/e3", "pilot-cpu2 Kaggle CPU e3"),
  (R/"pilot_parts/e4", "pilot-cpu2 Kaggle CPU e4"),
  (K/"out_e5/discovery-horizon/runs/pilot-cpu2", "pilot-cpu2 Kaggle CPU e5"),
  (K/"out_a/discovery-horizon/runs/pilot-gpu-a", "pilot-gpu-a (T4, bf16)"),
  (K/"out_b/discovery-horizon/runs/pilot-gpu-b", "pilot-gpu-b (T4, bf16)"),
  (K/"out_c/discovery-horizon/runs/pilot-gpu-c", "pilot-gpu-c (T4, bf16)"),
  (K/"out_d/discovery-horizon/runs/pilot-gpu-d", "pilot-gpu-d (T4, bf16)"),
]
ITEMS_SHA = "78696bac5b87cb9a80f7be7d8c628281b853c5980aaafe42dd801c019c600104"
items_path = Path(sys.argv[1])
assert hashlib.sha256(items_path.read_bytes()).hexdigest() == ITEMS_SHA
out = R/"pilot-all"
if out.exists(): shutil.rmtree(out)
(out/"raw").mkdir(parents=True); (out/"models").mkdir()
owner = {}   # model id -> part label
for d, lab in parts:
    assert list(json.load(open(d/"inputs.json"))["items"].values())[0] == ITEMS_SHA, d
    for f in (d/"raw").glob("mc_*.jsonl"):
        owner[f.stem[3:]] = (d, lab)
    for f in (d/"raw").glob("open_*.jsonl"):
        assert owner.get(f.stem[5:], (None,))[0] == d, f
# copy per-model files from the owning part
for m, (d, lab) in sorted(owner.items()):
    for pre in ("mc_", "open_", "precision_"):
        f = d/"raw"/f"{pre}{m}.jsonl"
        if f.exists(): shutil.copy(f, out/"raw"/f.name)
    mj = d/"models"/f"{m}.json"
    if mj.exists(): shutil.copy(mj, out/"models"/mj.name)
# probes: take each model's rows from its owning part
for p in ("probe_temporal.jsonl", "probe_mink.jsonl"):
    rows = []
    for m, (d, lab) in sorted(owner.items()):
        rows += [l for l in open(d/"raw"/p, encoding="utf-8") if l.strip() and json.loads(l)["model"] == m]
    (out/"raw"/p).write_text("".join(rows), encoding="utf-8")
# judges (only part b has run them so far)
for p in ("judge.jsonl", "judge_known.jsonl"):
    rows = []
    for d, lab in parts:
        if (d/"raw"/p).exists(): rows += [l for l in open(d/"raw"/p, encoding="utf-8") if l.strip()]
    (out/"raw"/p).write_text("".join(rows), encoding="utf-8")
for mj in (K/"out_b/discovery-horizon/runs/pilot-gpu-b/models").glob("judge-*.json"):
    shutil.copy(mj, out/"models"/mj.name)
# model specs: union of the three pilot model files (gpu file wins)
specs = {}
for f in ["config/models_pilot_cpu.yaml", "config/models_pilot_cpu2.yaml", "config/models_pilot_gpu.yaml"]:
    for s in expand_models(yaml.safe_load(open(f))):
        specs[s.id] = s
missing = [m for m in owner if m not in specs]; assert not missing, missing
items = load_items(items_path)
build_scores(out, [specs[m] for m in owner], {it.id: it for it in items})
# run.json from the gpu-a part, with the merge recorded
base = json.load(open(K/"out_a/discovery-horizon/runs/pilot-gpu-a/run.json"))
base.update({"run_id": "pilot-all", "primary_score": "pmi",
             "merged_from": {m: lab for m, (d, lab) in sorted(owner.items())},
             "merge_note": "All parts scored the same v0.4 items file (sha256 " + ITEMS_SHA + "); "
                           "each model's rows come from one part only (later GPU parts override earlier CPU copies)."})
base.pop("sessions", None)
json.dump(base, open(out/"run.json", "w"), indent=1)
for f in ["AUTHOR.json", "cue_baselines.json", "item_check.json", "inputs.json", "environment.json"]:
    shutil.copy(K/"out_a/discovery-horizon/runs/pilot-gpu-a"/f, out/f)
tim = {}
for d, lab in parts:
    p = d/"pilot_timing.json"
    if p.exists():
        for m, v in json.load(open(p)).items():
            if m in owner and owner[m][0] == d: tim[m] = {**v, "part": lab}
json.dump(tim, open(out/"pilot_timing.json", "w"), indent=1)
print(len(owner), "models;", sum(1 for _ in open(out/"scores.csv")) - 1, "score rows")
from collections import Counter; print(Counter(lab for d, lab in owner.values()))
