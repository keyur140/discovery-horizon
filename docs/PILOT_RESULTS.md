# Real-model pilot results: the merged pilot (exploratory)

**Author:** KEYUR SHAILESHKUMAR PATEL, ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) Independent researcher  
*Conducted independently; not an official Brunel University London project.*

**AI-use statement.** This project was built with help from Claude (Anthropic), an AI assistant, used through Claude Code. Claude wrote most of the code, drafted the benchmark questions, the preregistration and the documentation, and ran the checks and tests. KEYUR SHAILESHKUMAR PATEL made every research decision (marked as the author's decision in the preregistration), approved the automated audit of the questions (D41; the author did not read the items one by one), and takes full responsibility for the work. Claude is a tool, not an author.

Run `pilot-all`, 6 to 22 November 2026: 11 parts (CPU and Kaggle T4 GPUs, bfloat16 on GPU,
D28) merged into one run (D35, `runs/pilot-all/MERGE.json`). **100 practice items of v0.4
only.** No locked item was ever scored by a time-frozen model. This pilot is exploratory
(preregistration 3.1). It tests no hypothesis, and no hypothesis, threshold or analysis was
changed because of its results. The full machine-written report is
`runs/pilot-all/analysis/report.md` (SHA-256
`dec85991331609c09f99f4092e45a8d5ad888fff578e1c94b8842dbe779cd926`).

> **Old items, old score.** The pilot used the 500 v0.4 items and the cloze (PMI) score.
> Its findings on the modern controls led to the v0.5 rebuild (D30, D31): new writing
> rules, about 1000 items, a modern-control screen of every item, and lettered A-D as the
> primary score. The numbers below describe the v0.4 practice items, not the frozen set.

---

## In plain language

**What we did.** We ran 70 real models through the whole pipeline on the 100 practice
puzzles: 59 StoriesLM models (one per year from 1900 to 1958), four Mr. Chatterbox sizes
(1899), TimeCapsule-1875, TypewriterLM-1913 (base and instruction-tuned), talkie-1930 and
its web-trained twin, and two modern models that know every answer. Two more modern
models acted as blind judges of the written answers.

**Did the machinery work?** Yes. Every model loaded and scored. The program re-checked
its own results from the raw files and passed 9 of 9 checks, and every file matches its
SHA-256 fingerprint. Two technical bugs were found and fixed (below).

**Did any model "cheat"?** No. No model knew about events after its cutoff year on the
true-or-false history questions.

**Did any model see the future?** No, not under the study's rules. The 13B model
trained only on text up to 1930 picked the right answer on 12 of 22 foresight puzzles
(0.545, chance 0.25), and the 7B model up to 1913 on 13 of 25 (0.52). Those are the most
interesting numbers in the pilot, but after the correction for testing many models they
are not significant (adjusted p 0.115 and 0.131), and the puzzles were the old version.

**The most important finding was about the puzzles, not the models.** The two modern
models, which know every answer, got only 45 and 37 of the 100 practice puzzles right.
They kept choosing the option that people believed at the time. That showed the old
wrong options were too reasonable and the cloze score favoured them. So the questions
were rebuilt (D30): about 1000 items written to stricter rules, every one of them
screened by the modern models in its final wording, and a lettered A-D score (D31).

---

## Technical results

| Check | Result |
|---|---|
| Self-checks recomputed from raw files | 9 of 9 passed |
| Run manifest (`python -m dh verify runs/pilot-all`) | every file matches |
| Models | 70 scored (67 time-frozen, 1 web-text control, 2 modern controls), plus 2 judges |
| Raw scored rows | 9,956 |
| Validity rule (5.1) | 48 of 100 practice items excluded: both modern controls wrong (issue #15; led to D30) |
| Known-answer quality gate | 45 of 68 models informative; 23 excluded and reported (mostly 0.1B StoriesLM years and TimeCapsule-1875) |
| Temporal leak probe | no model flagged |
| H1 (above chance, Holm), informative models | none; smallest adjusted p 0.086 (StoriesLM 1929); talkie-1930 0.545 (n 22) raw p 0.003, adjusted 0.115; TypewriterLM-1913 base 0.52 (n 25) raw p 0.003, adjusted 0.131 |
| Combined foresight rule (D14) | not met by any model |
| H2 (pooled GEE, lead) | slope +0.021 per year, p 0.16 (738 rows; 2 models left out for constant outcome, issue #18) |
| H3b (StoriesLM cutoff date) | slope +0.067 per decade, p 0.75 |
| H4 (reasoning aids vs direct, 114 pairs) | debate −0.035, p 0.89; thought experiment −0.123, p 1.00 |
| H5 (hindsight > foresight, same model) | not met by any model |
| Precision check (float32 re-score, models up to 3.5B) | agreement 1.00 for every model checked |
| Judges (open answers) | both informative (known-answer AUC 0.975 and 0.995); agreement between them low (quadratic kappa 0.23). Judge scores are secondary |
| Minimum detectable accuracy (80% power) | 0.49 to 1.00 per model on the practice items, so every null is inconclusive |

**Run time.** Scoring took 52.5 hours in all: 43.3 hours on CPUs (StoriesLM odd years,
TimeCapsule-1875 and the CPU part) and 9.3 hours on Kaggle T4 GPUs (the 7B and 13B models,
Chatterbox, controls), plus 67 minutes for judges and analysis. The full run scores the
806 locked items, about 8 times the pilot: about 75 GPU-hours for the models timed on GPU,
plus the small StoriesLM models, which took 43 CPU-hours here and run far faster on a GPU.

**What failed.** talkie-1930 (13B) ended with a CUDA out-of-memory error on a T4 after
all of its rows were saved (100 direct rows, every condition, open answers and probes;
checked), so `PILOT_SUMMARY.md` lists it as failed but no data are missing. The full run
loads 13B models across both T4 GPUs.

## Technical changes after the pilot (all logged; none changes a hypothesis, test or threshold)

1. Issue #18 (D40): the pooled H2 GEE returned non-finite estimates because two models got
   every foresight practice item wrong (complete separation of their fixed effects). Models
   with a constant foresight outcome are now left out of the pooled fit and listed, and
   non-finite estimates are reported as an error instead of as numbers.
2. Issue #19: the practice-split self-check now applies the split rule to each id, so items
   dropped after the pilot no longer count as "outside the split".
3. Issues #12, #13, #16 and decisions D28 to D35 record the earlier GPU-part settings
   (bfloat16, judge loading, lettered score follow-up, merge).

The earlier CPU-only part (`runs/pilot-cpu`, 7 Nov 2026, report SHA-256
`fadd9932411f02f8167791a7763824e64b4d464573913d74e8421a782e77c5b9`) is kept unchanged
and is part of the merged run.
