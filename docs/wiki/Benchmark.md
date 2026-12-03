# The benchmark

**Author:** KEYUR SHAILESHKUMAR PATEL, ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) Independent researcher  
*Conducted independently; not an official Brunel University London project.*

Each item is one discovery made between 1880 and 1969 in physics (262 items), chemistry (241),
medicine/biology (273) or invention/engineering (236). It has:
- a **puzzle** describing what was known at the **context year**, in period language with no
  names, no later dates and no words coined later;
- a **question** and four **options**: the real next step and three rivals of the time that are
  plainly false today;
- **forbidden terms**, an **answer statement** (for the memorisation probe) and **key concepts**
  (for the judges).

**Split (D32).** An item is practice if SHA-256("discovery-horizon/split/v1/" + id) is below
2^256/5, otherwise locked: 206 practice, 806 locked. Anyone can recompute it.

**Writing rules (D30, D33, D34, D36).** No negation in any option; in new items the correct
option has no more commas than the distractor with the most; the number of distractors longer
than the correct option is fixed by a seeded rank. Static checks: 0 errors, 0 warnings.

**Modern-control screen.** Two modern models (OLMo-2-7B, Qwen2.5-7B) answered every item before
the lock. An item both got wrong was repaired once and dropped if it failed again. Nine rounds;
every item passes in its final wording. Every repair and drop is in
`benchmark/revision_log.csv`, coded under `benchmark/AUDIT_RULE_v1.md`.

| round | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| items screened | 500 | 214 | 164 | 127 | 219 | 218 | 49 | 28 | 6 |
| both controls wrong | 21 | 15 | 16 | 13 | 4 | 3 | 20 | 5 | 2 |

**Text-only guessers** (never a language model): longest option 0.261, shortest 0.254, longest
words 0.254, most puzzle words 0.239, fewest 0.198, surface classifier 0.295 (the only one above
chance, p 0.0006). H1 therefore has a cue-adjusted co-primary test.

**Audit (D41).** A seeded 20% sample plus flagged items (203) was drawn for an author audit. The
author approved the set on the basis of the automated checks and the screen instead, without
reading items one by one. This is stated as a limitation.

Files: `benchmark/items.jsonl`, `benchmark/DATACARD.md`, `benchmark/AUTHORING.md`.
