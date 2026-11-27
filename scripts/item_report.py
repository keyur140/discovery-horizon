# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Compact leak/quality report for the benchmark."""
import sys
from collections import Counter
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from dh.benchmark import check_item, load_items, load_lexicon  # noqa: E402
its = load_items(ROOT / "benchmark/items.jsonl"); lex = load_lexicon(ROOT / "benchmark/anachronism_lexicon.csv")
ne = nw = 0
for it in its:
    e, w = check_item(it, lex)
    if e or w:
        print(it.id, [len(o) for o in it.options_list], e, w)
    ne += bool(e); nw += bool(w)
print(f"\n{len(its)} items, {ne} with errors, {nw} with warnings")
print("field:", dict(Counter(i.field for i in its)))
print("decade:", dict(sorted(Counter(i.discovery_year // 10 * 10 for i in its).items())))
for c in (1875, 1913, 1930):
    print(f"foresight items for cutoff {c}:", sum(1 for i in its if i.discovery_year > c and i.context_year <= c))
