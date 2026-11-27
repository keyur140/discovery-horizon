# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Practice / locked split (author's decision, 4 Nov 2026: 20% practice, 80% locked).

A fixed SHA-256 rule decides which items are for practice: an item is practice
when sha256(SALT + id), read as a 256-bit number, is below 2**256 // 5 (one fifth
of the range), so about 20% of items are practice. Each item's side depends on its
own id only, so adding or dropping items never moves another item across the split
(D32, 21 Nov 2026). On the 500 v0.4 items this rule gives exactly the split used in
the pilot (benchmark/split_v04_pilot.json), which ranked items and took the first 20%. Nobody chooses them, and anyone
can recompute the split. The runner refuses to score locked items until the
preregistration lock matches (section 2.5 of the preregistration); the practice
items never enter a confirmatory test.
"""
from __future__ import annotations

import hashlib

SALT = "discovery-horizon/split/v1/"
PRACTICE_FRACTION = 0.20


def split_key(item_id: str) -> str:
    return hashlib.sha256((SALT + item_id).encode("utf-8")).hexdigest()


THRESHOLD = 2 ** 256 // 5  # PRACTICE_FRACTION of the 256-bit range


def split_ids(ids) -> dict[str, str]:
    return {i: ("practice" if int(split_key(i), 16) < THRESHOLD else "locked") for i in set(ids)}


def select(items, which: str, universe=None):
    """which = practice | locked | all. `universe` is kept for compatibility; under the
    threshold rule an item's side never depends on the other items."""
    if which == "all":
        return list(items)
    s = split_ids(universe if universe is not None else [it.id for it in items])
    return [it for it in items if s[it.id] == which]


def write_split_file(items, path) -> dict:
    """benchmark/split.json: the practice ids, the rule and the counts (hashed in the lock)."""
    import json
    from pathlib import Path
    s = split_ids([it.id for it in items])
    out = {"rule": f"practice if int(sha256('{SALT}' + id), 16) < 2**256 // 5 (about {PRACTICE_FRACTION:.0%})",
           "salt": SALT, "practice_fraction": PRACTICE_FRACTION,
           "n_practice": sum(v == "practice" for v in s.values()),
           "n_locked": sum(v == "locked" for v in s.values()),
           "practice_ids": sorted(i for i, v in s.items() if v == "practice")}
    Path(path).write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    return out
