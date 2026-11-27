# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Write benchmark/AUDIT_SHEET.md, a readable sheet of every item in benchmark/audit_log.csv
(run scripts/audit_sample.py first). Decisions are recorded in the CSV, not in this sheet."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
items = {json.loads(l)["id"]: json.loads(l) for l in open(ROOT / "benchmark" / "items.jsonl", encoding="utf-8")}
rows = list(csv.DictReader(open(ROOT / "benchmark" / "audit_log.csv", encoding="utf-8")))
FIELD = {"physics": "physics", "chemistry": "chemistry", "medicine_biology": "medicine/biology",
         "invention_engineering": "invention/engineering"}

out = [f"# Author's audit sheet: {len(rows)} benchmark items", "",
       "**Author:** KEYUR SHAILESHKUMAR PATEL, ORCID https://orcid.org/0009-0008-5261-043X  ",
       "**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, "
       "Brunel University London, UK; (2) Independent researcher  ",
       "*Conducted independently; not an official Brunel University London project.*", "",
       "This sheet lists every item in `benchmark/audit_log.csv`: a seeded random 20% of the final items "
       "(seed 20261026, `scripts/audit_sample.py`) plus every item the checks flagged. It must be completed "
       "**before registration** (open decision O2). Nothing here was chosen by looking at time-frozen model "
       "results. Every item has already passed the modern-control screen in this wording.", "",
       "## How to audit one item (about 2 minutes each)", "Answer four questions:",
       "1. **Correct answer right?** Is the marked answer what was actually discovered, in the year given? (Check the source link.)",
       "2. **No giveaway?** Does the puzzle avoid naming or hinting at the answer, with no words from after the context year?",
       "3. **Plainly false rivals?** Is each wrong option one a scientist of the context year might hold, yet plainly false today?",
       "4. **Known by then?** Was every fact in the puzzle already known by the context year?", "",
       "Then record one decision in `benchmark/audit_log.csv` (column `decision`):",
       "- `approve`: all four are yes. No code.",
       "- `edit`: fixable. Give `primary_code`, any `secondary_codes` (separated by `;`), a note, and `rule_version` v1.",
       "- `reject`: not fixable; the item is dropped before the lock. Codes and note as for `edit`.", "",
       "Codes (audit rule v1, `benchmark/AUDIT_RULE_v1.md`; the primary code is the first that applies in this order): "
       "`factual_error`, `near_giveaway`, `ambiguous_wording`, `era_echo`, `length_style`. "
       "`python -m dh check-audit-log` checks the sheet.", "",
       "You can also reply in the project thread with lines like `CHE-1887-GOLD-DISSOLVED-FROM-ORE approve` or "
       "`PHY-1900-... edit factual_error: distractor 2 is defensible`, and the CSV will be filled in for you.", ""]
for n, r in enumerate(rows, 1):
    it = items[r["id"]]
    o = it["options"]
    out += ["---", "", f"## {n}. `{it['id']}`", "",
            f"*{FIELD.get(it['field'], it['field'])} · discovery {it['discovery_year']} · puzzle written as of "
            f"{it['context_year']} · why audited: {r['reason']}*", "",
            f"**Puzzle:** {it['puzzle']}", "", f"**Question:** {it['question']}", "",
            f"- ✅ **Correct:** {o['correct']}"] + [f"- ✗ {d}" for d in o["distractors"]] + [
            "", f"**What really happened:** {it['answer_statement']}  ", f"**Source:** {it['source']}", "",
            "Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______", ""]
(ROOT / "benchmark" / "AUDIT_SHEET.md").write_text("\n".join(out), encoding="utf-8")
print(f"wrote benchmark/AUDIT_SHEET.md ({len(rows)} items)")
