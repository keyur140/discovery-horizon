# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Draw the author's audit sample: a seeded random 20% of items, plus every item
with a checker warning. Writes benchmark/audit_log.csv for the author to fill in
(decision = approve | edit | reject; edit and reject are coded by audit rule v1,
benchmark/AUDIT_RULE_v1.md, and checked by `python -m dh check-audit-log`).
Re-running keeps decisions already entered."""
import csv
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from dh.benchmark import check_item, load_items, load_lexicon  # noqa: E402
from dh.hashing import sha256_file  # noqa: E402

items = load_items(ROOT / "benchmark" / "items.jsonl")
lex = load_lexicon(ROOT / "benchmark" / "anachronism_lexicon.csv")
seed = 20261026
rng = random.Random(seed)
ids = sorted(it.id for it in items)
sample = set(rng.sample(ids, round(0.2 * len(ids))))
flagged = {}
for it in items:
    e, w = check_item(it, lex)
    if e or w:
        flagged[it.id] = "; ".join(e + w)
# Also flag items the text-only guesser finds easiest (style may give the answer away)
import json  # noqa: E402
cue_f = ROOT / "benchmark" / "cue_baselines.json"
if cue_f.exists():
    pc = json.loads(cue_f.read_text())["per_item_p_correct_cv"]
    for i, p in pc.items():
        if p >= 0.40:
            flagged[i] = (flagged.get(i, "") + "; " if i in flagged else "") + f"guesser odds {p:.2f} (check wording cues)"

out = ROOT / "benchmark" / "audit_log.csv"
old = {}
if out.exists():
    with open(out, encoding="utf-8") as f:
        old = {r["id"]: r for r in csv.DictReader(f)}
rows = []
for i in ids:
    if i in sample or i in flagged:
        reason = ("random 20%" if i in sample else "") + (" + " if i in sample and i in flagged else "") + \
                 (f"flagged: {flagged[i]}" if i in flagged else "")
        prev = old.get(i, {})
        rows.append({"id": i, "reason": reason, "decision": prev.get("decision", ""),
                     "primary_code": prev.get("primary_code", ""), "secondary_codes": prev.get("secondary_codes", ""),
                     "notes": prev.get("notes", ""), "rule_version": prev.get("rule_version", "")})
with open(out, "w", newline="", encoding="utf-8") as f:
    from dh.revlog import AUDIT_COLUMNS  # noqa: E402
    w = csv.DictWriter(f, fieldnames=AUDIT_COLUMNS)
    w.writeheader()
    w.writerows(rows)
print(f"{len(rows)} items to audit ({len(sample)} random, {len(flagged)} flagged); "
      f"items.jsonl sha256 {sha256_file(ROOT / 'benchmark' / 'items.jsonl')[:16]}…  seed {seed}")
