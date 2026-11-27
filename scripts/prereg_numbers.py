# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Print the item counts quoted in prereg sections 2.5, 3.3 and 3.5, recomputed from
benchmark/items.jsonl and the split rule, so the text can be checked against the data."""
import json, sys
from collections import Counter
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from dh.split import split_ids

items = [json.loads(l) for l in open(ROOT / "benchmark" / "items.jsonl", encoding="utf-8")]
sp = split_ids([r["id"] for r in items])
out = {"n_items": len(items),
       "split": dict(Counter(sp.values())),
       "field": dict(Counter(r["field"] for r in items)),
       "field_practice": dict(Counter(r["field"] for r in items if sp[r["id"]] == "practice")),
       "decade": dict(sorted(Counter(r["discovery_year"] // 10 * 10 for r in items).items())),
       "cross_field": sum(1 for r in items if r.get("cross_field_context"))}
for cut in (1875, 1899, 1913, 1930):
    fs = [r for r in items if r["discovery_year"] > cut and r["context_year"] <= cut]
    out[f"foresight_{cut}"] = {"all": len(fs), "locked": sum(sp[r["id"]] == "locked" for r in fs)}
print(json.dumps(out, indent=1))
