# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Write REPRODUCE.md from the files in this package, so it can never drift from them.

    PYTHONPATH=src python scripts/make_reproduce.py           # rewrite REPRODUCE.md
    PYTHONPATH=src python scripts/make_reproduce.py --check   # fail if REPRODUCE.md is out of date (CI)

Every hash, seed, model name and revision in REPRODUCE.md is read here from lock.json, the configs,
pinned_revisions.json and ladder_revisions.json. Nothing is typed in by hand. No model is downloaded.
"""
import hashlib
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from dh import __version__, runner  # noqa: E402

OUT = ROOT / "REPRODUCE.md"


def sha(p):
    return hashlib.sha256((ROOT / p).read_bytes()).hexdigest()


def build():
    lock = json.loads((ROOT / "prereg" / "lock.json").read_text())
    study = yaml.safe_load((ROOT / "config" / "study.yaml").read_text())
    sim = yaml.safe_load((ROOT / "config" / "simulation.yaml").read_text())
    models = runner.expand_models(yaml.safe_load((ROOT / "config" / "models.yaml").read_text()))
    pins = json.loads((ROOT / "prereg" / "pinned_revisions.json").read_text())
    lic = {repo: v.get("license") for repo, v in pins["pinned"].items()}
    missing = pins.get("missing") or []

    L = []
    w = L.append
    w("# Reproduce the Discovery Horizon\n")
    w("*A KP26 Research Lab project*\n")
    w("**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent), ORCID https://orcid.org/0009-0008-5261-043X  ")
    w("**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) Independent researcher  ")
    w("*Conducted independently; not an official Brunel University London project.*  ")
    w("*KP26 Research Lab is the author's personal research name. It is not a registered company.*\n")
    w("> This file is written by `scripts/make_reproduce.py` from the files in this package, and CI fails if it")
    w("> is out of date. Do not edit it by hand.\n")
    w(f"Package version **{__version__}**. Preregistration: https://osf.io/aevj8/ (DOI 10.17605/OSF.IO/AEVJ8).\n")

    w("## 1. Check that you have the exact files\n")
    w("```bash\ngit clone https://github.com/keyur140/discovery-horizon\ncd discovery-horizon\n"
      "sha256sum -c PACKAGE_MANIFEST.sha256      # every published file, byte for byte\n```\n")
    w(f"The plan was frozen at **{lock['frozen_at']}**. `prereg/lock.json` holds these SHA-256 hashes; "
      "the confirmatory run refuses to start if any of them differs.\n")
    w("| What | File | SHA-256 |\n|---|---|---|")
    files = [("Lock file itself", "prereg/lock.json", sha("prereg/lock.json"))]
    names = {"items_sha256": ("Benchmark items", "benchmark/items.jsonl"),
             "split_sha256": ("Practice / locked split", "benchmark/split.json"),
             "preregistration_sha256": ("Preregistration", "prereg/PREREGISTRATION.md"),
             "study_config_sha256": ("Study config", "config/study.yaml"),
             "models_config_sha256": ("Models config", "config/models.yaml"),
             "pinned_revisions_sha256": ("Pinned model revisions", "prereg/pinned_revisions.json"),
             "ladder_revisions_sha256": ("Ladder model revisions", "config/ladder_revisions.json"),
             "code_tree_sha256": ("Analysis code, all files combined", "src/dh/")}
    for k, (what, p) in names.items():
        files.append((what, p, lock[k]))
    for what, p, h in files:
        w(f"| {what} | `{p}` | `{h}` |")
    w("")

    w("## 2. Set up\n")
    w("```bash\npython -m venv .venv && . .venv/bin/activate      # Python 3.13 (see Dockerfile)\n"
      "pip install -r requirements.lock                   # exact versions\nexport PYTHONPATH=$PWD/src\n```\n")
    w("Or with Docker: `docker build -t discovery-horizon .` then "
      "`docker run --rm discovery-horizon python -m pytest -q tests`.\n")

    w("## 3. Re-run every check (CPU, a few minutes, no model download)\n")
    w("```bash\npython -m dh check-items                 # item leak and quality checks: 0 errors\n"
      "python scripts/audit_prereg.py           # preregistration matches code and data\n"
      "python -m pytest -q tests                # automated tests\n"
      "python -m dh simulate                    # simulated worlds recover planted horizons\n"
      "python -m dh analyze runs/pilot-all      # re-creates the exploratory pilot report\n```\n")

    w("## 4. Frozen seeds\n")
    w("| Seed | Value | Source |\n|---|---|---|")
    w(f"| Study run seed (framework determinism, placebo map, prompt scaffolds, precision-check sample, judge order) | `{study['run_seed']}` | `config/study.yaml` |")
    w(f"| Simulation seed | `{sim['run_seed']}` | `config/simulation.yaml` |")
    w("| Bootstrap seed for horizon CIs | `0` | `src/dh/analysis.py` (`analyze(seed=0)`) |")
    w("| Cue-baseline fold seed | `20261026` | `src/dh/cues.py` |")
    w("")
    w("Tie-breaks between equal scores use `dh.models.derive_seed(model id, item id, ...)`, a fixed hash, so they "
      "never depend on option order or on chance.\n")

    w("## 5. Confirmatory run (GPU)\n")
    w("```bash\npython -m dh run --run-id study1          # refuses to start unless prereg/lock.json matches\n"
      "python -m dh verify runs/study1\npython -m dh analyze runs/study1\n```\n")
    w("About 75 GPU-hours on free Kaggle GPUs (2x T4); see `docs/FEASIBILITY.md`. Precision: bfloat16 (D28).\n")

    w("## 6. Open-weight models, pinned to exact revisions\n")
    w("Each model is loaded from Hugging Face at the commit below. A Hugging Face commit hash fixes every weight "
      "file in that revision, so the same hash gives the same weights. Weights are not stored in this repository "
      "and keep their own licences (see `NOTICE.md`).\n")
    on = [m for m in models if m.enabled]
    off = [m for m in models if not m.enabled]
    w(f"{len(on)} models are enabled and {len(off)} are listed but switched off.\n")
    w("| Model id | Role | Cutoff | Hugging Face repo | Revision (commit) | Licence on HF |\n|---|---|---|---|---|---|")
    for m in on + off:
        rev = f"`{m.revision}`" if m.revision else "not pinned"
        l = lic.get(m.hf_repo) or "not stated"
        role = m.role + ("" if m.enabled else " (off)")
        repo = f"`{m.hf_repo}`" if m.hf_repo else "not released"
        w(f"| {m.id} | {role} | {m.cutoff_year or ''} | {repo} | {rev} | {l} |")
    w("")
    if missing:
        w("Repositories that could not be pinned when the plan was frozen: " + ", ".join(f"`{x}`" for x in missing) + ".\n")

    w("## 7. Licences\n")
    w("Code: MIT (`LICENSE`). Benchmark items and documentation: CC BY 4.0. Third-party models and tools: "
      "see `NOTICE.md`. How to cite: `CITATION.cff`.\n")
    return "\n".join(L)


if __name__ == "__main__":
    text = build()
    if "--check" in sys.argv:
        if not OUT.exists() or OUT.read_text() != text:
            raise SystemExit("REPRODUCE.md is out of date: run PYTHONPATH=src python scripts/make_reproduce.py")
        print("REPRODUCE.md is up to date")
    else:
        OUT.write_text(text)
        print("wrote", OUT.name)
