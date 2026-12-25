# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""The Kaggle job script (kaggle/study1/job_template.py) run for real in a simulated Kaggle
machine: the same folders and commands, with a tiny stand-in for the frozen package."""
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "kaggle" / "study1"))
import make_jobs  # noqa: E402

GPU_JOB, CPU_JOB = "g2-tw-base", "c06-storieslm-1925"
MODELS = make_jobs.JOBS[GPU_JOB]["group"]
BIG = MODELS[0]
ROWS = 6                # rows each stand-in model must save

# The stand-in package. `run` saves one row at a time like the frozen runner; what goes wrong is set in PLAN.
FAKE = {
    "dh/__init__.py": "",
    "dh/provenance.py": "def input_hashes(*a): return {}\n",
    "dh/prompts.py": "def mc_context(it, sc, wording=None): return it.id\ndef neutral_context(it): return it.id\n",
    "dh/benchmark.py": ("class Item:\n    def __init__(self, i): self.id = i\n"
                        f"def load_items(path): return [Item(f'q{{i}}') for i in range({ROWS})]\n"),
    "dh/models.py": ("from types import SimpleNamespace as N\nimport os\n"
                     "def load_backend(spec):\n"
                     "    p = N(device=N(type='cuda'))\n    return N(spec=spec, model=N(parameters=lambda: [p]))\n"),
    "dh/runner.py": ("import json, os\nfrom types import SimpleNamespace as N\n"
                     "PLAN = json.loads(os.environ['PLAN'])\n"
                     "def _p(c, x): return x\n"
                     "def load_config(p): return {'items': 'i'}, {}, {}\n"
                     f"def check_lock(c, h): return {{'status': 'MATCH', 'lock_sha256': '{'b8912cda2691e975bf037694cd859cca428ecd63bd6792f8afaf1bcf289f9213'}'}}\n"
                     f"def expand_models(m): return [N(id=i) for i in {MODELS!r}]\n"
                     "def number(q): return -1.5 - int(q[1:]) / 7\n"
                     "def score_mc(m, it, ctx, neutral, shift=None):\n"
                     "    s = PLAN.get('shift', 0) if shift is None else shift\n"
                     "    return {'lp_cond': [number(it.id) + s] * 4, 'lp_uncond': [-2.0] * 4, 'pred_pmi': 1}\n"
                     "def score_lettered(m, it, sc='', wording=None): return {'lettered_probs': [0.25] * 4, 'pred_lettered': 2}\n"),
    "dh/__main__.py": ("import json, os, sys, time\nfrom pathlib import Path\n"
                       "from types import SimpleNamespace as N\nfrom dh.runner import PLAN, score_mc, score_lettered\n"
                       "import transformers.integrations.accelerate as placement\n"
                       "a = sys.argv[1:]\nm = a[a.index('--models') + 1]\nassert a[0] == 'run' and '--skip-judges' in a\n"
                       "limit = placement.get_max_memory()[0]\n"
                       "raw = Path('runs/study1/raw'); raw.mkdir(parents=True, exist_ok=True)\n"
                       "f = raw / f'mc_{m}.jsonl'\nhave = [json.loads(l)['item'] for l in open(f)] if f.exists() else []\n"
                       "with open(os.environ['CALLS'], 'a') as c:\n"
                       "    c.write(json.dumps([m, os.environ.get('CUDA_VISIBLE_DEVICES'), limit, Path.cwd().name, len(have), time.time()]) + '\\n')\n"
                       "for i in range(PLAN.get('rows', {}).get(m, " + str(ROWS) + ")):\n"
                       "    if f'q{i}' in have: continue\n"
                       "    if limit > 100 and i >= PLAN.get('out_of_memory', {}).get(m, 99): sys.exit('CUDA out of memory')\n"
                       "    time.sleep(PLAN.get('seconds', {}).get(m, 0.01))\n"
                       "    row = {'condition': 'direct', 'item': f'q{i}', **score_mc(None, N(id=f'q{i}'), '', '', 0), **score_lettered(None, None)}\n"
                       "    open(f, 'a').write(json.dumps(row) + '\\n')\n"),
    "transformers/__init__.py": "", "transformers/integrations/__init__.py": "",
    "transformers/integrations/accelerate.py": "def get_max_memory(max_memory=None): return {0: 100, 'cpu': 500}\n",
}


class Machine:
    """One Kaggle account: every session gets a fresh disk, with the last output attached."""

    def __init__(self, tmp):
        self.tmp, self.n, self.output = tmp, 0, None

    def session(self, job, plan=None, budget=0.02, min_rows=None):
        self.n += 1
        root = self.tmp / f"s{self.n}"
        src = root / "kaggle" / "input" / "discovery-horizon-study1" / "discovery-horizon" / "src"
        for name, text in FAKE.items():
            (src / name).parent.mkdir(parents=True, exist_ok=True)
            (src / name).write_text(text)
        (root / "kaggle" / "working").mkdir()
        if self.output:
            shutil.copytree(self.output, root / "kaggle" / "input" / f"dh-study1-{job}")
        bins = root / "bin"
        bins.mkdir()
        (bins / "python").symlink_to(sys.executable)
        for name, text in (("pip", "exit 0"), ("nvidia-smi", "echo '14000 MiB, 99 %'; echo '14500 MiB, 98 %'")):
            (bins / name).write_text(f"#!/bin/sh\n{text}\n")
            (bins / name).chmod(0o755)
        folder = make_jobs.write(root / "job", job, resume=bool(self.output), budget=1, min_rows=min_rows)
        code = re.sub(r"/kaggle/(?=working|input)", f"{root}/kaggle/", next(folder.glob("*.py")).read_text())
        for old, new in ((r"^BUDGET_H = \S+", f"BUDGET_H = {budget}"), (r"^MIN_LEFT_S = \S+", "MIN_LEFT_S = 0.3"),
                         (r"^PAUSE_S, HEARTBEAT_S = 60, 900", "PAUSE_S, HEARTBEAT_S = 0, 0.4")):
            code, k = re.subn(old, new, code, flags=re.M)
            assert k == 1, old
        (root / "job.py").write_text(code)
        calls = root / "calls.jsonl"
        env = {**os.environ, "PATH": f"{bins}:{os.environ['PATH']}", "HOME": str(root), "CALLS": str(calls),
               "PLAN": json.dumps(plan or {}), "PYTHONPATH": ""}
        r = subprocess.run([str(bins / "python"), str(root / "job.py")], env=env, capture_output=True, text=True, timeout=120)
        self.text = r.stdout + r.stderr
        self.calls = [json.loads(l) for l in open(calls)] if calls.exists() else []
        self.output = root / "kaggle" / "working"
        return json.loads(r.stdout[r.stdout.rindex('\n{\n "') + 1:]) if r.returncode == 0 else None

    def saved(self):
        """{model: [(folder, number of rows, rows saved twice)]} in the output of the last session."""
        out = {}
        for f in self.output.glob("*/runs/study1/raw/mc_*.jsonl"):
            rows = [json.loads(l)["item"] for l in open(f)]
            out.setdefault(f.name[3:-6], []).append((f.parents[3].name, len(rows), len(rows) - len(set(rows))))
        return out


@pytest.fixture
def machine(tmp_path):
    return Machine(tmp_path)


def test_cpu_job(machine):
    models = make_jobs.JOBS[CPU_JOB]["group"]
    record = machine.session(CPU_JOB)
    assert record["rows_end"] == {m: ROWS for m in models} and record["rows_start"] == {}
    assert all(r["rc"] == 0 for r in record["models"].values()) and record["lanes"] is False
    assert [c[0] for c in machine.calls] == models                        # one after another, in order
    assert {c[2] for c in machine.calls} == {100}                         # the library's own memory limit
    assert os.listdir(machine.output) == ["discovery-horizon"] and os.listdir(machine.output / "discovery-horizon") == ["runs"]
    again = machine.session(CPU_JOB, min_rows={models[0]: ROWS})          # nothing is scored twice
    assert again["rows_start"] == again["rows_end"] == record["rows_end"]
    assert machine.session(CPU_JOB, min_rows={models[0]: ROWS + 1}) is None and "saved rows are missing" in machine.text
    assert machine.calls == []


def first_session(machine, **plan):
    """What is on Kaggle today: part of the first model, scored with both GPUs in the main folder."""
    raw = machine.tmp / "before" / "discovery-horizon" / "runs" / "study1" / "raw"
    raw.mkdir(parents=True)
    rows = [{"condition": "direct", "item": f"q{i}", "lp_cond": [-1.5 - i / 7] * 4, "lp_uncond": [-2.0] * 4,
             "lettered_probs": [0.25] * 4, "pred_pmi": 1, "pred_lettered": 2} for i in range(4)]
    (raw / f"mc_{BIG}.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
    machine.output = machine.tmp / "before"
    return machine.session(GPU_JOB, plan, min_rows={BIG: 4}, **({} if "budget" not in plan else {"budget": plan["budget"]}))


def test_two_lanes(machine):
    record = first_session(machine, seconds={MODELS[1]: 0.5})
    check = record["one_gpu_check"]
    assert check["same"] and check["largest_difference"] == 0 and check["questions"] == check["same_picks"] == 4
    assert record["rows_start"] == {BIG: 4} and record["rows_end"] == {m: ROWS for m in MODELS}
    saved = machine.saved()
    assert all(len(v) == 1 and v[0][1:] == (ROWS, 0) for v in saved.values()) and len(saved) == len(MODELS)
    assert saved[BIG][0][0] == "discovery-horizon"                        # goes on where its rows are
    gpu = {m: g for m, g, *_ in machine.calls}
    assert gpu[BIG] == "0" and gpu[MODELS[1]] == "1" and set(gpu.values()) == {"0", "1"}
    assert {c[2] for c in machine.calls} == {int(100 * 0.98 / 0.9)}       # a whole model on one GPU
    assert max(t for m, *_, t in machine.calls if m == BIG) < min(t for m, *_, t in machine.calls if m not in MODELS[:2])
    assert "saved rows: {" in machine.text and "14000 MiB, 99 % | 14500 MiB, 98 %" in machine.text
    for word in ("lp_cond", "pred_", "lettered_probs"):
        assert word not in machine.text                                   # the log never shows a score


def test_stopped_and_resumed(machine):
    slow = {m: 1.0 for m in MODELS[:4]}
    record = first_session(machine, seconds=slow, budget=0.0018)          # 6.5 seconds: some models are half done
    first = {m: v[0] for m, v in machine.saved().items()}
    assert 4 < sum(record["rows_end"].values()) < ROWS * len(MODELS)
    assert "timeout" in [r["rc"] for r in record["models"].values() if isinstance(r, dict)]
    assert "not started (time budget)" in record["models"].values()
    record = machine.session(GPU_JOB, min_rows={m: n for m, (_, n, _) in first.items()})
    saved = machine.saved()
    assert record["rows_end"] == {m: ROWS for m in MODELS} and all(len(v) == 1 and v[0][1:] == (ROWS, 0) for v in saved.values())
    assert all(saved[m][0][0] == folder for m, (folder, _, _) in first.items())
    assert "one_gpu.py check" not in machine.text and record["one_gpu_check"]["same"]     # checked once per job


def test_other_numbers_on_one_gpu_mean_two_gpus_as_before(machine):
    record = first_session(machine, shift=0.02)
    assert record["one_gpu_check"]["same"] is False and round(record["one_gpu_check"]["largest_difference"], 3) == 0.02
    assert {c[1] for c in machine.calls} == {"0,1"} and {c[2] for c in machine.calls} == {100}
    assert record["rows_end"] == {m: ROWS for m in MODELS} and {v[0][0] for v in machine.saved().values()} == {"discovery-horizon"}


def test_out_of_memory_falls_back_to_the_library_limit(machine):
    m = "olmo2-7b-modern"
    record = first_session(machine, out_of_memory={m: 3})
    assert record["models"][m]["tried"] == [1, 0] and record["models"][m]["rc"] == 0
    assert [(c[2], c[4]) for c in machine.calls if c[0] == m] == [(int(100 * 0.98 / 0.9), 0), (100, 3)]   # goes on from row 3
    assert record["rows_end"][m] == ROWS and machine.saved()[m][0][2] == 0
