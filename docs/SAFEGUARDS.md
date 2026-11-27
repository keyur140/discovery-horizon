# Safeguards: lessons from earlier projects, applied here

**Author:** KEYUR SHAILESHKUMAR PATEL, ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) Independent researcher  
*Conducted independently; not an official Brunel University London project.*

**AI-use statement.** This project was built with help from Claude (Anthropic), an AI assistant, used through Claude Code. Claude wrote most of the code, drafted the benchmark questions, the preregistration and the documentation, and ran the checks and tests. KEYUR SHAILESHKUMAR PATEL made every research decision (marked as the author's decision in the preregistration), approved the automated audit of the questions (D41; the author did not read the items one by one), and takes full responsibility for the work. Claude is a tool, not an author.

Before v0.3.0, six earlier documents by the same author were read for problems
that had already happened once: *Patel 2026 preprint* (AI music study), *The
Replication Oracle*, *The Monoculture Alarm*, *WakeUpEngine*, *Regional
Opportunity Finder*, and the *MEWS exploratory report 2014 to 2018*. Each row below
is a failure seen there and the guard now built into Discovery Horizon.

| # | Lesson (and where it came from) | Guard in Discovery Horizon | Where in the code | Tested by |
|---|---|---|---|---|
| 1 | A model checkpoint passed every software check yet scored AUC 0.495, pure chance (Patel 2026 preprint; Replication Oracle) | **Known-answer gate:** a model must beat chance on items it should know (hindsight items and temporal probes before its cutoff; exact Poisson-binomial, p < .05, at least 30 items) before its foresight counts | `analysis.py` quality rules | `test_known_answer_gate_and_collapse_rule`, world W5 |
| 2 | An AI judge gave the same score to all 1,152 pieces (Patel 2026 preprint) | **Answer-collapse rule:** a model tied on more than 95% of items is UNINFORMATIVE; a judge giving one score to more than 95% of answers, or with known-answer AUC below 0.75, is UNINFORMATIVE | `analysis.py` | same test, world W5 |
| 3 | Failed models were quietly swapped (preprint discussion) | **Report, never replace:** an excluded model stays in every descriptive table and in H5, marked UNINFORMATIVE | `analysis.py` (`D_all`) | world W5 |
| 4 | Tests with no data were reported as p = 1 (MEWS report) | **Not-testable rule:** McNemar with no discordant pairs returns "not testable", never a p-value | `analysis.mcnemar_exact` | `test_mcnemar_without_discordant_pairs_is_not_testable`, W1 cross-field |
| 5 | A null result was read as "no effect" without saying what could be detected (Replication Oracle) | **Minimum detectable effect** next to every H1 result | `power.mde`, report | `test_mde_is_sensible` |
| 6 | One optimiser gave no answer while another did (MEWS report) | **Two optimisers** (L-BFGS-B and Nelder-Mead) fit each H50; disagreement is shown | `analysis.horizon_with_ci` | world W1 |
| 7 | Looking at results before locking the plan (WakeUpEngine; Regional Opportunity Finder) | **Practice / locked split** by a SHA-256 rule: 206 practice items for piloting, 806 locked items that only open under a matching preregistration lock | `split.py`, `runner.py` | `test_split_*`, `test_locked_split_refused_without_lock` |
| 8 | A model revision was not pinned, so a rerun used different weights (Patel 2026 preprint) | **Unpinned-revision deviation:** a real model without an exact 40-character revision is written into the run's deviations and fails a self-check | `runner.py`, `selfcheck.py` | self-check 7 |
| 9 | Results trusted without recomputing (WakeUpEngine) | **Self-checks:** nine checks recompute scores, leads, split membership and p-values from the raw files, shown first in every report | `selfcheck.py` | `test_selfcheck_passes_on_simulation` (including a tamper test) |
| 10 | "Works on my machine" (Replication Oracle; Regional Opportunity Finder) | **Environment lock:** `requirements.lock` with exact versions, a CPU `Dockerfile`, and `environment.json` in every run | repo root | Docker build |
| 11 | A pipeline only tested where it should find something (WakeUpEngine; Regional Opportunity Finder) | **Synthetic worlds:** five planted truths, false-positive rate and interval coverage | `scripts/validate_worlds.py` | `docs/EXPLORATORY_VALIDATION.md` |
| 12 | Decisions and problems scattered across chats (all six) | **DECISIONS.md, ISSUES.md, DEVIATIONS.md** kept with the code and hashed in every zip | `docs/` | n/a |
| 13 | (Found here) argmax on tied scores picks the first option, which is always the correct one | **Seeded tie-break**, never option order | `runner.score_mc` | `test_tie_break_does_not_favour_correct_option` |
