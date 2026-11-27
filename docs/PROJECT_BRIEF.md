# The Discovery Horizon: project brief

**Author:** KEYUR SHAILESHKUMAR PATEL, ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) Independent researcher  
*Conducted independently; not an official Brunel University London project.*

**AI-use statement.** This project was built with help from Claude (Anthropic), an AI assistant, used through Claude Code. Claude wrote most of the code, drafted the benchmark questions, the preregistration and the documentation, and ran the checks and tests. KEYUR SHAILESHKUMAR PATEL made every research decision (marked as the author's decision in the preregistration), approved the automated audit of the questions (D41; the author did not read the items one by one), and takes full responsibility for the work. Claude is a tool, not an author.

Version 0.6.0, 27 November 2026. Status: preregistration v0.7, frozen (`prereg/lock.json`), not yet
registered; the audit was settled by D41 and the plan was frozen on 27 Nov 2026
(`docs/REGISTRATION_CHECKLIST.md`). The exploratory pilot on the 100 practice items is
finished (end of Part A, and Part D2). No time-frozen model has seen a locked item.

---

## Part A. In plain language (for anyone)

### The question
Imagine an AI that has read only books and newspapers printed before 1930, and
nothing after. Could it guess what scientists would discover next? Could it see
penicillin coming, or the neutron, or the jet engine? And if it can, **how many
years ahead can it see** before its guesses become no better than a coin toss?

That number is what we call the **discovery horizon**.

### Why this is possible now
In 2025 and 2026, several research groups released "time-frozen" AI models: models
trained only on text from before a chosen year (1875, 1913, 1930, and a series of
small models for every year from 1900 to 1958). Because we already know what
happened after those years, we can test them fairly: we know the right answers,
and the models cannot have seen them.

### How the test works
We wrote 1012 short puzzles, one for each real discovery or invention made between
about 1880 and 1965. Each puzzle describes what scientists knew at a given time,
in the words of that time, without names or giveaway words. Then it asks: what
comes next? There are four possible answers: the one that really happened, and
three ideas that sounded reasonable back then (often the actual rival theories) but
are plainly false today. Before the plan is locked, two modern AI models that know the
history answer every puzzle; a puzzle they both get wrong is rewritten once or dropped,
so every puzzle is known to be answerable.

A model guessing at random gets 1 in 4 right (25%). If a frozen model does better
than 25% on discoveries made *after* its cutoff year, it is showing some foresight.
We then measure how this foresight fades as the discovery gets further into the
future. The point where the model is halfway between guessing and knowing is its
**horizon**, measured in years.

We also test whether "thinking aids" help: letting the model debate with itself,
imagine a thought experiment, or borrow an idea from another field.

### How we keep it honest
- **We write the plan down first.** Every test, threshold and rule is fixed and
  published on the Open Science Framework (OSF) *before* any model is run, so the
  results cannot be bent afterwards.
- **We lock everything with digital fingerprints (SHA-256).** If one comma in the
  questions or the code changes after the plan is locked, the program notices and
  refuses to run the main test.
- **We hide most questions until the plan is locked.** 206 practice questions can
  be used for a trial run. The other 806 stay locked until registration; only the
  modern "answer key" models ever read them before then.
- **We check for cheating.** Does a model accidentally know events after its
  cutoff? Can a dumb program guess answers from wording alone? Does a broken model
  give every answer the same score? Each has an automatic check.
- **We tested the tester.** Before using real models we built fake models where
  *we* decided the truth (one that sees 6 years ahead, one with no foresight, one
  that has secretly seen the future, one that only reads style, and broken ones).
  The analysis found the planted truth in 45 of 51 checks, and the misses
  taught us where the method is weak and how to fix it (Part D).
- **Everything is free and open.** Free computers (Kaggle), open models, open code
  (MIT), open questions (CC BY 4.0). No people take part, and no personal data is
  used.

### Why it matters
- **For AI safety and forecasting:** it puts a number on how far an AI can reason
  beyond what it was told, measured where we know the answer instead of guessing.
- **For science and history:** it shows which discoveries were "in the air" (easy
  to foresee from what was known) and which were true leaps.
- **For other researchers:** the 1012 questions, the leak checks and the code can be
  reused to test any new time-frozen model on exactly the same scoreboard.

### What the trial run showed (November 2026, practice puzzles only)
We ran 70 real models on the 100 practice puzzles of the first version: 67
time-frozen models (from 1875 to 1958, 0.1B to 13B), a twin of the 1930 model that
read the modern internet, and two modern models that know every answer.

- **The machinery works.** Every model scored, and the program passed all 9 of its
  own integrity checks.
- **No model cheated.** None of them knew about events after its cutoff year.
- **No model saw the future under the study's rules.** The 1930 model (13B) was right
  on 12 of 22 later discoveries and the 1913 model (7B) on 13 of 25, where guessing
  gives about a quarter. Interesting, but not significant once the many models are
  taken into account.
- **The puzzles needed rebuilding.** The modern models, which know every answer, got
  only 45 and 37 of 100 right: the wrong options were too reasonable. So the puzzles
  were rebuilt to stricter rules and grown to 1012, every one checked by the modern
  models in its final wording.

Full results in plain and technical language: `docs/PILOT_RESULTS.md`.

### What changed before registration (14 to 22 November 2026)
Before locking the plan, we made it as strong as we could. Every change was the
author's choice, and none was made because of the pilot's results.

- **More models.** Two new families came out or were found: *Mr. Chatterbox*,
  four models of different sizes that all read the same 1800s books, and
  *talkie-web*, a twin of the 1930 model that read the modern internet instead.
  The first lets us ask "does a bigger brain see further?" with the date held
  fixed. The second tells us how much of the 1930 model's result comes from its
  design rather than from its old books. The small 1900s models now cover every
  year, 59 instead of 30.
- **A test that can say "no".** Until now a model could only "pass" or be
  "inconclusive". A new test (equivalence) can show that a model is truly at the
  level of guessing.
- **Two "is it a fluke?" checks.** The plain questions are asked again in two
  other wordings, and some answers are re-computed at higher numeric precision,
  to check that results do not hang on phrasing or rounding.
- **Exact model versions are locked**, and a bug that would have loaded the
  wrong version of the two judge models was found and fixed.
- **Rebuilt and bigger question set (D30).** 1012 puzzles written to stricter rules
  (every wrong option plainly false today, no wording cues), a fairer A-to-D answer
  format (D31), duplicates removed, and every puzzle answered correctly by at least
  one modern model in its final wording (nine screening rounds). The author approved
  the set on the basis of these automated checks (D41), without reading each item.

### What we expect to deliver
A registered study plan, a public benchmark, open code that anyone can rerun, and
one results report (with every number traceable to raw files) after the models are
run.

---

## Part B. Technical summary

**Research question.** How far past their training cutoff can pretrained language
models anticipate real scientific discoveries, how does that horizon change with
model size and cutoff date, and do reasoning scaffolds extend it?

**Design.** A computational, within-item, within-model experiment on existing
pretrained models (no training, no human participants).

| Element | Specification |
|---|---|
| Models | TimeCapsule (1875, 1.2B), TypewriterLM (1913, 7.24B), talkie-1930 (13B); Mr. Chatterbox fixed-date size ladder (1899; 345M, 500M, 1.2B, 2.7B); StoriesLM-v2 fixed-size ladder (every year 1900 to 1958, 59 models, 0.1B); matched modern control talkie-web-13b; modern controls OLMo-2-7B and Qwen2.5-7B; two open-weight judges. All pinned to exact commits. |
| Items | 1012 four-option items (physics 262, chemistry 241, medicine/biology 273, invention/engineering 236), each screened by the modern controls in its final wording. Practice 206, locked 806 by a SHA-256 rule on each id (D32). |
| Item roles | Foresight (discovery after cutoff, context at or before it), hindsight (discovery before cutoff, positive control), given-context (secondary). |
| Scoring | Primary: lettered A-D, letter probabilities averaged over four rotations of the options (D31). Secondary: cloze PMI, log p(option given puzzle) minus log p(option given stem). Ties broken by a seeded draw. Three other cloze rules for robustness. |
| Horizon | P(correct given lead) = 0.25 + 0.75·logistic(b0 + b1·lead); H50 = −b0/b1; profile-likelihood 95% CI (primary), bootstrap (secondary), second optimiser as a check. |
| Conditions | Direct, self-debate, thought experiment, cross-field fact, cross-field placebo. Robustness: two re-worded direct prompts; float32 re-score of a seeded 10% (models up to 3.5B) and a close-call check for all. |

**Hypotheses and tests** (Holm correction within each family, α = .05). A model
is reported as showing foresight only if H1, H1c, H5 (for that model) and
above-chance accuracy on cue-hard items all hold (author's decision, 5 Nov 2026).

| | Hypothesis | Test |
|---|---|---|
| H1 | Foresight above chance for at least one model | One-sided exact binomial vs 0.25 |
| H1c | Foresight above the text-only guesser (co-primary) | One-sided exact Poisson-binomial vs each item's guesser odds |
| H2 | Foresight falls with lead time | GEE logit, items as clusters |
| H3a / H3b | Horizon vs size (descriptive) / vs cutoff date at fixed size (two-sided) | Spearman / GEE on StoriesLM-v2 |
| H3c | Foresight vs size at a fixed date (two-sided; own Holm family) | GEE on Mr. Chatterbox, log2 size |
| TOST | Foresight equivalent to chance within ±0.10 (secondary) | Exact two one-sided tests, Holm |
| H4a, H4b | Self-debate and thought experiment help (H4c, H4d on cross-field facts are exploratory, D29) | Paired exact McNemar, one-sided, Holm over two |
| H5 | Hindsight above foresight (manipulation check) | One-sided Fisher exact |

**Power (locked set).** Minimum detectable accuracy at 80% power: 0.365 (1875,
106 items), 0.365 (1899, 109 items), 0.334 (1913, 198 items), 0.343 (1930, 165 items). The estimator check
gives near-unbiased H50 with profile-interval coverage of 0.88 to 0.95 at 200 items.

**Leak controls.** Static checks (forbidden terms, future years, words coined after
the context year), a 96-event temporal probe (1801 to 1989), Min-K% memorisation
sensitivity, modern-control item validity, and the text-only guesser baselines
(longest option 0.261, surface classifier 0.295, handled by the cue-adjusted H1c).

**Quality rules before any confirmatory test.** Answer collapse (more than 95%
tied), known-answer gate (beat chance on hindsight items and pre-cutoff probes,
exact Poisson-binomial, at least 30 items), judge collapse and judge known-answer
AUC of at least 0.75. Failing models are reported in full and never replaced.

**Integrity.** SHA-256 lock of items, configs, revisions, code and the
preregistration; per-run hash manifest; nine self-checks recomputed from the raw
files; exact package versions and a Docker image; decision, issue and deviation
logs.

---

## Part C. What has been built (v0.5.0)

| Component | State |
|---|---|
| Benchmark | 1012 items, 0 errors and 0 warnings in the static checks; nine modern-control screening rounds, every repair and drop logged under audit rule v1; data card; audit sample of 203 drawn (author's audit pending) |
| Code | `dh` package: benchmark checks, model backends, scaffolds, runner (resumable, saves after every item since v0.3.1), analysis, report, hashing, self-checks, practice/locked split |
| Tests | 29 automated tests, all passing |
| Validation | Simulation (planted H50 of 6 and 12 recovered), the five-world dress rehearsal, and the merged real-model pilot (70 models, practice items) |
| Documents | Preregistration v0.7, README, data card, authoring rules, audit rule v1, impact, feasibility, safeguards, decisions (D1 to D41), issues (1 to 20), deviations, pilot results, audit sheet, registration checklist, this brief |
| Model versions | All 72 enabled models pinned to exact commits (`prereg/pinned_revisions.json`) |
| Compute plan | Kaggle free 2×T4 (about 30 GPU-hours a week), zero cost |

---

## Part D. What the dress rehearsal showed

Full details in `docs/EXPLORATORY_VALIDATION.md`.

- **It finds what is there.** Planted horizons of 8, 6 and 12 years were all inside
  their 95% intervals (estimates 7.7, 6.3 and 10.4).
- **It does not find what is not there.** With no foresight, H1 claimed foresight in
  4.0% of 200 repeated runs (target at most 5%).
- **It catches leaks and broken models.** The leaky model was flagged; the collapsed
  and the broken model were excluded by the new quality rules and still reported.
- **Two limits found, both now handled or flagged:**
  1. A real but short horizon (about 6 years) can leave overall accuracy below what
     the test can detect, so non-significant results are now labelled
     "inconclusive" next to their minimum detectable effect.
  2. A model that leans hard on one wording cue can beat the cue-adjusted test.
     The same model fails the hindsight check and is at chance on cue-hard items.
     The author adopted a combined rule (5 Nov 2026) that requires both, and the
     rerun confirmed it rejects the wording-only models while keeping the real one.

---

## Part D2. Real-model results: the merged pilot (exploratory)

Run `pilot-all`, 6 to 22 November 2026: CPU and Kaggle T4 parts merged (D35), the 100
practice items of v0.4, cloze PMI score. Full details in `docs/PILOT_RESULTS.md`; machine
report SHA-256 `dec85991331609c09f99f4092e45a8d5ad888fff578e1c94b8842dbe779cd926`.

| Check | Result |
|---|---|
| Models | 70 scored (67 time-frozen, talkie-web, 2 modern controls) and 2 judges |
| Self-checks / manifest | 9 of 9 passed / all files match |
| Temporal leak probe | no model flagged |
| Validity rule | 48 of 100 practice items failed (both modern controls wrong), which led to the v0.5 rebuild (D30, D31) |
| Known-answer gate | 45 of 68 time-frozen and web models informative |
| H1 after Holm | not significant for any model (talkie-1930: 0.545 on 22 items, adjusted p 0.115; TypewriterLM-1913: 0.52 on 25, adjusted p 0.131) |
| Combined foresight rule (D14) | met by no model |
| H2 lead slope (pooled GEE) | +0.021 per year, p 0.16 (after the separation fix, D40) |
| H4 reasoning aids | debate −0.035, thought experiment −0.123 (both not significant) |
| Minimum detectable accuracy | 0.49 to 1.00 per model, so these nulls are inconclusive |

**Reading.** The pipeline, leak checks and quality rules work on real models, and two
technical bugs were fixed (issues #18 and #19). The main lesson was about the items, not
the models; it led to the rebuild. No hypothesis, test or threshold was changed.

---

## Part E. Roadmap

Step-by-step version with commands: `docs/REGISTRATION_CHECKLIST.md`.

1. **Audit.** Settled by D41: automated checks and screen, approved by the author; the 203-item sample is in `audit_log.csv` as `auto_approve`.
2. **Practice pilot.** Done (Part D2), reported as exploratory.
3. **Revisions are pinned** (done 14 Nov 2026). **Freeze** with `python -m dh freeze`.
4. **Register on OSF** with `PREREGISTRATION.md` and `lock.json`.
5. **Confirmatory run** on the 806 locked items; `python -m dh verify`; upload the
   results zip and its SHA-256 to OSF.
6. **Write-up** as a preprint with the benchmark released under CC BY 4.0.

## Part F. Risks and how they are handled

| Risk | Handling |
|---|---|
| Models leak post-cutoff knowledge | Temporal probe with a pre-set LEAK consequence; Min-K% sensitivity |
| Answers guessable from wording | Rewritten options with seeded length ranks, lettered scoring over four rotations, H1c, cue-hard subset |
| A model fails to load or is broken | Known-answer gate and collapse rule; reported as a deviation, never replaced |
| Too few items for short horizons | Minimum detectable effect reported; H50 curve with intervals |
| Free GPU limits | Resumable runner that saves after every item; models run one at a time; bfloat16 on T4 (D28) |
| AI-drafted items contain errors | Modern-control screen of every item, scripted audit (D41; no item-by-item human reading, stated as a limitation), run-time validity rule, static checks, duplicate check |

## Part G. Ethics and transparency
Computational only: no human participants and no personal data. Models are used
under their own licences. All research decisions are the author's
(`docs/DECISIONS.md`). The AI assistant's role is stated in the AI-use statement
above and in every document.
