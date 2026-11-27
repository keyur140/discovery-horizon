# Exploratory validation: a dress rehearsal on synthetic models

**Author:** KEYUR SHAILESHKUMAR PATEL, ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) Independent researcher  
*Conducted independently; not an official Brunel University London project.*

**AI-use statement.** This project was built with help from Claude (Anthropic), an AI assistant, used through Claude Code. Claude wrote most of the code, drafted the benchmark questions, the preregistration and the documentation, and ran the checks and tests. KEYUR SHAILESHKUMAR PATEL made every research decision (marked as the author's decision in the preregistration), approved the automated audit of the questions (D41; the author did not read the items one by one), and takes full responsibility for the work. Claude is a tool, not an author.

**Status: exploratory. No real language model was run.** This is a test of the
pipeline, not a result about language models. Run on 4 Nov 2026, before the
preregistration is registered, on all 500 real benchmark items of v0.4 (the v0.5 set has 1012).

Reproduce: `PYTHONPATH=src python scripts/validate_worlds.py` (about 2 minutes on a
laptop CPU, no GPU, no internet, no paid service). Full numbers:
`docs/validation/validation_results.json`. Every world's full run folder, with its
own report, self-checks and SHA-256 manifest, is in `runs/worlds/`.

## Why do this
A pipeline that has only been tested on data where it *should* find something can
still fail silently. So we built five small "worlds" where we decide the truth in
advance, ran the full preregistered analysis on each, and checked that it reports
what we planted. Each simulated model (a "mock") behaves by a written rule; it has
no language ability at all. A modern control mock (knows every answer) is included
in every world so that the item-validity rule also runs.

## Headline
- **45 of 51 planted expectations were met.** All 9 self-checks passed in every world.
  Of the 42 checks that the pipeline must always get right, 41 passed; the one miss
  (W4) is now caught by the combined foresight rule the author adopted on 5 Nov 2026.
  The other 5 misses are power findings (short horizons, explained below).
- **False alarms under no foresight:** across 200 repeated null runs, H1 (Holm over
  three cutoffs) claimed foresight in **4.0%** of runs (95% CI 1.7% to 7.7%). The
  target is at most 5%.
- **H50 interval coverage:** across 200 repeated runs with a planted H50 of 6 years
  (cutoff 1913, 229 foresight items), the 95% profile interval contained the truth
  in **93.5%** of runs (95% CI 89.1% to 96.5%). Mean estimate 5.87, SD 1.69.
- **Final verdicts were right in every world where a verdict was possible.** Under
  the combined foresight rule, the wording-only models and all no-foresight models
  were rejected, and the 1930 planted-horizon model was accepted. The 1875 and 1913
  planted models were not accepted because their true horizons are short for the
  benchmark's lead times (a power limit, not a false verdict).

## The five worlds

| World | What we planted | What the pipeline reported | Met |
|---|---|---|---|
| W1 planted horizon | Models see the answer up to H50 = 8 (1875), 6 (1913), 12 (1930); scaffolds help the 1913 model | H50 = 7.7 (CI −4.1 to 9.8), 6.3 (4.2 to 8.1), 10.4 (8.7 to 12.3): all three truths inside their intervals; optimisers agree; no leak flags; debate gain +5.7 points (Holm p = .018) | 15 / 20 |
| W2 no foresight | Models know the past, guess about the future | H1 and H1c not supported for any model (Holm p ≥ .84); hindsight 0.96 to 0.98, foresight 0.25 to 0.27; all three pass the known-answer gate | 13 / 13 |
| W3 leaky model | The 1913 model has seen later text | LEAK flag raised (after-cutoff probe accuracy 1.00); the clean 1930 model is not flagged | 3 / 3 |
| W4 style-cue exploiter | Models know nothing and pick by wording (length, negations, puzzle words) | H1 "passes" (as expected for a pure-chance test); H1c rejects the 1930 model but not the 1913 model; cue-hard accuracy at chance for both; hindsight is *not* above foresight; the combined rule rejects both | 8 / 9 |
| W5 broken models | One model gives every option the same score; one knows nothing, even the past | Collapsed model removed by the collapse rule (100% tied rows), and its accuracy is 0.25, not 1.0; broken model removed by the known-answer gate (0.30 vs chance); both still reported in full; the good model is kept (H50 = 12.0) | 6 / 6 |

![World 1: recovered vs planted H50](validation/w1_h50_recovery.png)

![Foresight accuracy in each world](validation/worlds_foresight_accuracy.png)

![H50 sampling distribution](validation/h50_coverage.png)

## What the misses teach us

**1. Short horizons are hard to detect with H1 alone (power finding).** In W1 the
1913 model truly has foresight (H50 = 6 years), yet H1 was not significant
(Holm p = .079). The reason is the benchmark's lead times: most foresight items for
a 1913 model are discovered 10 to 50 years later, far past a 6-year horizon, so
overall foresight accuracy is only 0.29. That is below the smallest effect 225
items can detect with 80% power (0.326). The horizon curve still recovered the
truth (6.3, CI 4.2 to 8.1). The same applies to H1c for the 1875 model.
*Consequence:* a non-significant H1 must be read next to its minimum detectable
effect (now printed in every report) and next to the H50 curve. It is
"inconclusive", never "no foresight".

**2. A strong cue exploiter can beat the cue-adjusted test (safeguard gap).** In W4
the 1913 cue mock scored 0.373 on foresight items, while the text-only guesser
predicts 0.287, so H1c was significant (Holm p = .006). The guesser is a simple
linear model of five surface features; a model that leans harder on one feature
(shared puzzle words) can exceed it. Two other signals caught it at once:
- on the 139 cue-hard items its accuracy fell to chance (0.266);
- its hindsight accuracy (0.27) was *lower* than its foresight accuracy (0.37).
  A model that truly reasons from period knowledge cannot be worse on the past than
  on the future.

*Fix adopted (author's decision D14, 5 Nov 2026):* a model is reported as showing
foresight only if, for that same model, H1, H1c, H5 and above-chance accuracy on
the cue-hard items all hold. With this rule both wording-only models are rejected
(cue-hard p = .36 and .19), while the planted 1930 model is still accepted
(cue-hard p < .001). See `docs/ISSUES.md` #2.

## What this rehearsal does not show
- Nothing about real language models. Mocks follow rules we wrote.
- The judge known-answer gate (open-ended answers) is built into the analysis code
  but is not exercised here or by a unit test yet, because mock judges cannot write
  scores. It will first run for real in the practice pilot.
- Time and memory on a real GPU. That is the job of the practice-split pilot
  (`python -m dh run --split practice`), which uses only the 100 practice items.

## Next: real models
The first real-model pilot (CPU, practice items) is reported in `docs/PILOT_RESULTS.md`.
