# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Build benchmark/items.jsonl from all sources, in a fixed order:
seed_items.py (+ balance_patch.py), then every batch_*.py file (sorted),
then the repairs and drops in repair_v05.py.
Run:  python benchmark/src/build_items.py"""
import importlib
import json
import runpy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
runpy.run_path(str(HERE / "seed_items.py"), run_name="__main__")
runpy.run_path(str(HERE / "balance_patch.py"), run_name="__main__")
import common  # noqa: E402

for f in sorted(HERE.glob("batch_*.py")):
    importlib.import_module(f.stem)
out = HERE.parent / "items.jsonl"
rows = [json.loads(l) for l in out.read_text(encoding="utf-8").splitlines() if l.strip()]
rows += common.ITEMS
import repair_v05  # noqa: E402  (D30 repairs after the modern-control screen)
rows = repair_v05.apply(rows)
ids = [r["id"] for r in rows]
dups = {i for i in ids if ids.count(i) > 1}
if dups:
    sys.exit(f"duplicate ids: {sorted(dups)}")
out.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
print(f"built {len(rows)} items -> {out}")
