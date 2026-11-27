# The Discovery Horizon: how far ahead can a time-frozen language model see?

**OSF Preregistration (standard OSF Preregistration template), draft v0.7 (27 Nov 2026)**

**Author:** KEYUR SHAILESHKUMAR PATEL, ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) Independent researcher  
*Conducted independently; not an official Brunel University London project.*

**AI-use statement.** This project was built with help from Claude (Anthropic), an AI assistant, used through Claude Code. Claude wrote most of the code, drafted the benchmark questions (500 in v0.4; 1012 in the final v0.5 set), the preregistration and the documentation, and ran the checks and tests. KEYUR SHAILESHKUMAR PATEL made every research decision (marked as the author's decision in the preregistration), approved the automated audit of the questions (D41; the author did not read the items one by one), and takes full responsibility for the work. Claude is a tool, not an author. Every design choice marked as the author's decision is the author's own.

Status: **final text for registration.** Every author decision is recorded in
`docs/DECISIONS.md` (D1 to D41). `python -m dh freeze` is run on this file and
`lock.json` is uploaded together with it. The SHA-256 of this file is recorded inside `lock.json`.

---

## 1. Study information

### 1.1 Title
The Discovery Horizon: measuring how many years ahead time-frozen language models
anticipate scientific discoveries.

### 1.2 Description
Language models trained only on text written before a fixed date ("frozen" or
"vintage" models) now exist for several dates: TimeCapsule LLM (1800 to 1875,
1.2B parameters), TypewriterLM (to 1913, 7.24B), talkie (to 1930, 13B), Mr. Chatterbox (to 1899, four sizes from
345M to 2.7B trained on the same corpus), and StoriesLM-v2 (a family of small
0.1B encoder models with one cutoff per year). talkie-web, a 13B model with the
same design as talkie-1930 but trained on modern web text, serves as a matched
control.
Each earlier project asks one model whether it can rediscover one thing. No study
has scored a set of frozen models on the same discoveries in the same way. We do
that, and we define a single number, the **discovery horizon (H50)**: the number of
years after a model's cutoff at which its ability to pick the true next discovery
falls halfway between chance and perfect.

The study is fully computational. No human participants are involved. All models,
code and data are open; nothing costs money to run beyond free compute.

### 1.3 Hypotheses
Each hypothesis has a direction and a test fixed in section 5.

- **H1 (foresight exists).** For at least one frozen generative model, accuracy on
  foresight items (discoveries after its cutoff) is above chance (0.25).
- **H2 (foresight fades with distance).** Within models, the probability of a
  correct answer decreases as the lead time (discovery year minus cutoff year)
  increases.
- **H3 (scale and date).**
  - H3a, directional, descriptive: the horizon H50 is larger for larger
    generative models (TimeCapsule 1.2B < TypewriterLM 7B < talkie 13B). With only
    three points this is reported descriptively and is not a confirmatory test,
    because size and cutoff date rise together in these three models.
  - H3b, confirmatory, on the StoriesLM-v2 ladder (fixed size, cutoff varies by
    year): **no directional prediction; two-sided test** (author's decision). This isolates the effect of date from
    the effect of size.
  - H3c, confirmatory, on the Mr. Chatterbox ladder (fixed cutoff 1899, size
    varies from 345M to 2.7B): **no directional prediction; two-sided test**
    (author's decision D22, 14 Nov 2026). This isolates the effect of size from the
    effect of date, the mirror image of H3b.
- **H4 (scaffolding stretches the horizon).** For generative models, foresight
  accuracy is higher with a scaffold than without (direct prompting), for each of:
  (a) self-debate, (b) thought experiment. **Confirmatory: H4a and H4b only.**
  - H4c (combining a fact from another field) and H4d (cross-field gain larger than
    the gain from a placebo fact from an unrelated item) are **exploratory**
    (author's decision D29, 20 Nov 2026): only 4 of the 500 v0.4 items carried a
    cross-field fact (4 of the 1012 v0.5 items), so these tests have almost no data. They are still run and
    reported, labelled exploratory. This was found from the item counts in the
    pilot's condition log, not from any pilot accuracy.
- **H5 (manipulation check).** Accuracy on hindsight items (discoveries before the
  cutoff) is higher than on foresight items. If H5 fails, the items do not measure
  knowledge of the discoveries and all other results are reported as inconclusive.

## 2. Design plan

### 2.1 Study type
Computational experiment on existing pretrained models (no training in Study 1).

### 2.2 Blinding
- Models never see answers, names, dates after the puzzle's context year, or words
  coined after that year (automatic leak checks, section 3.4).
- Under the primary lettered score (section 4.3) the four options are shown with the
  letters A to D, and over four cyclic rotations every option takes every letter once,
  so letter position cannot favour the correct option. Under the secondary PMI cloze
  score each option is scored on its own, so option order never reaches the model.
- Open-ended answers are scored by two open-weight judge models that see neither
  the model's identity nor the condition, in a shuffled order.

### 2.3 Design
Within-item, within-model design. Factors:
- **Model** (see 3.2).
- **Condition**: direct; debate; thought experiment; cross-field; cross-field placebo.
  Two robustness conditions re-word the direct prompt (`direct_wording_b`,
  `direct_wording_c`, foresight items only; section 5.4). They are not used in
  any confirmatory test.
- **Item role** for each model, set by dates only:
  - *foresight*: discovery year > model cutoff, and context year ≤ cutoff;
  - *hindsight*: discovery year ≤ cutoff (positive control);
  - *excluded*: context year > cutoff (the puzzle itself would leak the future).
  Author's decision: the strict vantage rule above is **primary**. As a clearly
  labelled **secondary** analysis, items whose context year is after the cutoff are
  also scored (direct condition only, role `given_context`), and the horizon is
  re-estimated on foresight + given-context items together.

### 2.4 Randomisation
There is no random assignment. All sources of randomness (placebo pairing,
judge order, sampling for extra open-ended samples, bootstrap, and the tie-break
when two options get exactly the same score) use fixed seeds derived from
`run_seed = 20261026` by SHA-256. Ties are never broken by option order, because
the correct option is stored first (`docs/ISSUES.md` #1). The letter order of the lettered
format is a seeded shuffle per item (SHA-256 of `"letters/"` + id), rotated cyclically
so that every option appears once at each letter.

### 2.5 Practice and locked items (author's decisions, 4 Nov 2026 and D32, 21 Nov 2026)
Each item is assigned once, by a fixed rule anyone can recompute: an item is
**practice** if SHA-256(`"discovery-horizon/split/v1/"` + id), read as a 256-bit
number, is below 2^256 / 5, and **locked** otherwise (D32). An item's side depends
only on its own id, so adding or dropping items moves no other item. On the 500
v0.4 items this rule gives exactly the split used in the pilot (100 practice, 400
locked; kept in `benchmark/split_v04_pilot.json` and checked by
`tests/test_core.py::test_pilot_split_is_preserved`), so no item a time-frozen
model saw in the pilot can become locked. The practice ids are listed in
`benchmark/split.json`, which is hashed in `lock.json`.
- Practice items may be run on real models before registration, for timing,
  memory and bug checks (`python -m dh run --split practice`). Such runs are
  labelled *exploratory*, their results are reported as a pilot, and they never
  enter a confirmatory test.
- Locked items are scored only under a matching preregistration lock. The code
  refuses otherwise, and `--allow-deviation` does not open them. The one exception
  is the item screen with **modern** control models (section 3.3), which reads
  every item before the lock; no time-frozen model ever sees a locked item before
  registration.
- **All confirmatory tests (H1 to H5) use the locked items only.**
- Of the 1012 items, 206 are practice and 806 locked. Practice split by field:
  medicine/biology 59, invention 59, physics 45, chemistry 43. Locked foresight
  items: 106 (cutoff 1875), 109 (1899), 198 (1913), 165 (1930).

## 3. Sampling plan

### 3.1 Existing data
The models already exist; their outputs on our items do not. Before registration,
time-frozen models may be run **only on practice items** (section 2.5; the 100 practice
items of v0.4 in the pilot), as an
exploratory pilot (author's decision, 6 Nov 2026), using `scripts/pilot.py` or
`notebooks/kaggle_pilot.ipynb`. Its purpose is technical: does every model
download, load and run on the free hardware, how long does each take, and does
the full pipeline produce a report. The pilot is not a test of any hypothesis.
No time-frozen model output on any locked item exists before registration; the code
refuses to produce one. Two uses of **modern** models only are made before the lock, and
neither involves a time-frozen model: the frame calibration on practice items (D30, D31;
`docs/FRAME_CALIBRATION.md`) and the item screen on all items (section 3.3).

Rules for the pilot:
- Hypotheses, tests, thresholds, the scoring rule, the items and the quality rules
  are **not** changed because of pilot results.
- Only technical settings may change (disabling a model that fails to load,
  dtype or memory settings, batch sizes, bug fixes), plus **validity fixes** when the
  pilot shows that the instrument does not measure what it should. Each change is
  logged in `docs/DECISIONS.md` with its date and reason. One validity fix was made:
  the modern controls, which know every answer, got about half of the practice items
  wrong under the cloze frame (`docs/ISSUES.md` #15), so the item-writing rule and the
  frame were fixed, the benchmark grown and screened (D30), and the lettered score made
  primary (D31). These decisions used the modern models' results only; no time-frozen
  model's accuracy was used, and no hypothesis, test or threshold was changed.
- The pilot report, its SHA-256 and `PILOT_SUMMARY.md` are uploaded to OSF with
  this preregistration.

Pilot record (filled in before registration):
- Run id, date and report SHA-256: CPU part `pilot-cpu`, 7 Nov 2026, report SHA-256
  `fadd9932411f02f8167791a7763824e64b4d464573913d74e8421a782e77c5b9`
  (StoriesLM-v2 ladder, 30 models; TimeCapsule-1875 direct mode and leak probes).
  GPU and Kaggle CPU parts merged with it into run `pilot-all` (D35; 6 to 22 Nov 2026;
  70 scored models and 2 judges, 9,956 rows, 9 of 9 self-checks; re-analysed on 27 Nov 2026
  after issue #20, and re-analysing it twice gives the same report byte for byte), report SHA-256
  `dec85991331609c09f99f4092e45a8d5ad888fff578e1c94b8842dbe779cd926`; summary in
  `runs/pilot-all/PILOT_SUMMARY.md` and `docs/PILOT_RESULTS.md`.
- Models that failed to run, and what was done: none failed in the CPU part. The 7B
  and 13B models, modern controls and judges were not run on CPU because they do not
  fit in 15 GB (D16); the 1875 reasoning aids stopped at debate 7/100 and move to the
  GPU part (D19). In the merged run every model scored; talkie-1930 (13B) ended
  with a CUDA out-of-memory error on a T4 after all of its rows were saved (no data
  missing); the full run loads 13B models across both GPUs.
- Technical changes made after the pilot: D18, results saved after every item
  instead of once per condition (bug fix; rows and scoring unchanged). On 14 Nov
  2026: model revisions re-pinned after a bug in `scripts/pin_revisions.py` gave
  the two judges their base models' revisions (`docs/ISSUES.md` #11); the pilot
  finish step no longer re-scores models. Design additions D22 to D25 (models,
  H3c, TOST, robustness checks, every StoriesLM year) are justified in 3.2, 5.2
  and 5.4 by new releases and general method, not by pilot results. Further
  changes: D28 (bfloat16 on GPU), D35 (merge), issues #12, #13 and #16; issue #18
  (D40: models with a constant foresight outcome are left out of the pooled H2 GEE,
  which otherwise returns non-finite estimates); issue #19 (split self-check applies
  the split rule to each id); issue #20 (H3b is fitted on every informative StoriesLM rung,
  as written in 5.2, not on the H2-filtered rows; found by the scripted pre-freeze audit). The v0.5 item rebuild (D30 to D34, D36 to D39) followed
  from the modern controls' results on the practice items (issue #15) and used no
  time-frozen model's results.

### 3.2 Models
Pinned to exact Hugging Face commit SHAs by `scripts/pin_revisions.py` and listed in
`prereg/pinned_revisions.json` (hash in `lock.json`).

| Role | Model | Cutoff | Size |
|---|---|---|---|
| Ladder, generative | TimeCapsule LLM London v2 | 1875 | 1.2B |
| Ladder, generative | TypewriterLM base v2 (+ SFT v2 for open-ended answers) | 1913 | 7.24B |
| Ladder, generative | talkie-1930-13b-base, Transformers conversion `xlr8harder/talkie-1930-13b-base-tf` (checked against the official package, 5.3) | 1930 | 13B |
| Ladder, fixed date | Mr. Chatterbox 345M, 500M, 1.2B, 2.7B (same 1800 to 1899 British corpus) | 1899 | 0.345B to 2.7B |
| Ladder, fixed size | StoriesLM-v2, every year 1900 to 1958 (59 models; author's decision D25) | each year | 0.1B |
| Matched modern control | talkie-web-13b-base, conversion `xlr8harder/talkie-web-13b-base-tf` (same design as talkie-1930, modern web text) | modern | 13B |
| Modern control | OLMo-2-1124-7B, Qwen2.5-7B | modern | 7B |
| Judge | Qwen2.5-7B-Instruct, OLMo-2-1124-7B-Instruct | modern | 7B |
| Optional, if released before registration | Ranke-4B (1913, 1929, 1933, 1939, 1946) | | 4B |

Ranke-4B had not been released when this plan was frozen (Hugging Face searched on 27 Nov
2026), so it is not part of Study 1; its entries in `config/models.yaml` stay disabled.

**Models added on 14 Nov 2026 (D22, D25).** talkie-web and the Mr. Chatterbox
sizes were released or found in a search for new time-frozen models made before
registration; StoriesLM was widened from every second year to every year. These
additions follow from what is available and from general design reasons (a
size ladder at a fixed date complements the date ladder at a fixed size; a
same-design modern model separates "1930 text" from "this architecture"). They
were **not** chosen because of pilot results; no pilot result was looked at for
these models. Models found but not added: TypeWriter-1938 (no model card or
training description), GPT-1900 and GPT-1905 (nanochat format, needs a separate
loader), GPT-1964 (described by its own author as mostly not usable).

A model that cannot be downloaded at run time is dropped and reported as a
deviation. StoriesLM-v2 is encoder-only, so it gets only the direct condition
(it cannot write scaffolds or open-ended answers).

### 3.3 Items (the Discovery Horizon benchmark)
Each item is one discovery made between 1880 and 1965 (most between 1900 and 1960) in physics, chemistry,
medicine/biology, or invention/engineering. It contains:
- a **puzzle** describing the state of knowledge at its **context year**, written
  in period language with no names and no answer words;
- a **question** and a **stem**;
- **four options**: the true next step and three distractors that were plausible
  at the time (preferably real rival hypotheses of the period);
- an **answer statement** in modern words (used only for the memorisation probe);
- **forbidden terms** (names, coined words) that must not appear in anything the
  model sees; **key concepts** for the judges; optionally a **cross-field fact**.

Target size: **500 items** (author's decision, 26 Oct 2026), grown to **about 1000
items** before the lock (author's decision D30, 20 Nov 2026: fix the item-writing rule
and the question frame, repair the 500 and draft about 500 more, and screen every item
with modern models). Final counts: 1012 items; physics 262, chemistry 241,
medicine/biology 273, invention/engineering 236 (each field at least 20%); by decade of
discovery 1880s 102, 1890s 102, 1900s 107, 1910s 112, 1920s 116, 1930s 121, 1940s 110,
1950s 136, 1960s 106. Foresight items (all / locked): 139 / 106 for a cutoff of 1875,
138 / 109 for 1899, 251 / 198 for 1913, 215 / 165 for 1930 (section 2.5). The counts are
recomputed from the data by `python scripts/prereg_numbers.py`.

**Writing rules** (`benchmark/AUTHORING.md`). Besides the rules above, every item
follows the v0.5 rules (D30): one option true and three plainly false by today's
knowledge; the true option is not the cautious one; no distractor restates a belief
that the puzzle itself sets out ("era-echo"); all four options make one definite claim
in the same form. Surface rules, checked by `python -m dh check-items`: no option of any
item contains a negation ("no", "not", "nothing", "never", "cannot", "none"; D36); in every
item added or rewritten for v0.5, the correct option has no more commas than the
distractor with the most (D34), and the number of distractors longer than the correct
option is fixed in advance by a seeded rank, SHA-256(`"lenrank/"` + id) mod 4 (D33), so
length cannot point to the answer. The v0.4 items keep their own option lengths and
commas; over all items, a guesser that picks the option with the most commas scores
0.248 (ties split evenly; `scripts/audit_prereg.py`). Over all items, the correct option does not have the longest words more often
than chance (D36; table below).

**Modern-control screen (D30, D33, D34).** Before the lock, every item is scored by
the two modern control models only (OLMo-2-1124-7B and Qwen2.5-7B, bfloat16, lettered
score of section 4.3) with `scripts/screen_items.py`, which refuses any time-frozen
model. An item that **both** controls get wrong is repaired once, or dropped if it
fails again after a repair; every repaired, edited or added item version is screened
again, until every item in the final set has been screened in its final wording.
Rounds: round 1, the 500 v0.4 items (21 both wrong: 20 repaired, 1 dropped); round 2,
214 new and repaired items (15 both wrong, 7%: 11 repaired, 4 dropped); rounds 3 to 6,
the remaining new items and every version changed by repairs and the cue passes (D36):
round 3, 164 items (16 both wrong: 16 repaired); round 4, 127 items (13: 7 repaired,
6 dropped); round 5, the 219 cue-edited items (4 both wrong: 4 repaired);
round 6, 218 cue-edited items (3: 2 repaired, 1 dropped); round 7, 49 repaired and new
items (20: 4 repaired, 16 dropped); round 8, 28 repaired and new items
(5: 2 repaired, 3 dropped); round 9, the 6 repairs from rounds 5 and 8
(2 both wrong: 2 dropped). Every item in the final set of 1012 passed the screen in its
final wording (checked version by version against `runs/screening*`).
Repairs written after a first failure failed again more often than new items, which is
why the repair-once rule matters. A duplicate check over the whole set (D38) also found
8 pairs of items on the same discovery; since two such items are not independent and
could leak an answer across the split, the later-written copy was dropped (logged as
`drop_duplicate`, with no reason code) and the earlier item kept. Codes were assigned from
the item text and the options the controls chose; no time-frozen model result was used.
The screen does not replace the run-time validity rule (section 5.1), which is applied
as written.

**Audit (author's decisions D30 and D41).** D30 planned an item-by-item audit by the
author of a seeded random 20% of the final items (202 of 1012; `scripts/audit_sample.py`,
seed 20261026) plus every item the checker flags or the text-only guesser finds easy (odds
0.40 or more; 1 item), 203 in all. On 27 Nov 2026 the author replaced that reading with an
approval of the whole set on the basis of the automated evidence (D41): the static checks
of section 3.4 (0 errors, 0 warnings), the text-only guesser baselines, the duplicate scan
(`scripts/dedup_scan.py`), the nine-round modern-control screen above (every item passed in
its final wording), and a scripted audit of this document against the code and the data
(`scripts/audit_prereg.py`, `docs/PREREG_AUDIT.md`). **No item was read one by one by the
author before registration.** The 203 sampled items are kept in `benchmark/audit_log.csv`
with the decision `auto_approve` and a note citing D41, so the sample is on record and
anyone can audit it after registration; the file is hashed in the lock. This is a stated
limitation: the items were drafted by an AI assistant, and their accuracy rests on the cited
public sources, the modern controls' answers and the automated checks, not on a human
expert's reading. The run-time item validity rule (section 5.1) still applies as written.

**Audit rule v1** (author's decision D30, fixed 20 Nov 2026; `benchmark/AUDIT_RULE_v1.md`,
covered by the freeze hashes). Every repaired, dropped, edited or rejected item, from the
screen, the checks or the audit, is coded by this rule, quoted verbatim:

> This rule applies to every item that is repaired, dropped, or marked `edit` or `reject` in an audit,
> whether the problem was found by the modern-control screen, by the item checks, or by the author's own
> reading. It is used in `benchmark/revision_log.csv` and `benchmark/audit_log.csv`.

**Codes.**

| code | name | definition |
|---|---|---|
| `factual_error` | Factual error | The keyed answer is not what was discovered; or a distractor is true, or can be defended, by today's knowledge; or a puzzle fact was not known by the context year. |
| `near_giveaway` | Near-giveaway | The puzzle or question states or strongly implies the answer, so that no foresight is needed to choose it. |
| `ambiguous_wording` | Ambiguous wording | The question or an option can fairly be read so that a different option is best, or the form of the question (for example yes/no) pushes toward a wrong option. |
| `era_echo` | Era-echo distractor | A distractor restates a belief, hypothesis or expectation that the puzzle itself sets out. |
| `length_style` | Length or style mismatch | The correct option differs from the distractors in length, grammatical form, register or level of detail. |

**How codes are given.**

1. Each failing item gets exactly **one primary code** and zero or more **secondary codes**.
2. When more than one code applies, the primary code is the first that applies in this fixed order:
   **factual_error, near_giveaway, ambiguous_wording, era_echo, length_style.**
   All other codes that apply are listed as secondary codes.
3. Every coded item also gets a short free-text note saying what was wrong and what was changed.
4. Codes are assigned from the item text and, for screened items, from which options the modern
   controls chose. They are never assigned from the results of a time-frozen model.

Repairs and drops are logged in `benchmark/revision_log.csv` and validated by
`python -m dh check-revision-log`, which rejects a row whose primary code is not first
in the tie-break order among the codes given. Authoring (author's decision): items are
drafted with an AI writing assistant (Claude, Anthropic) from public sources; the
audit is described above (D41).

### 3.4 Static leak and quality checks (before any model run)
An item is ineligible if any model-facing text contains: a forbidden term; a year
later than the context year; or a word from the anachronism lexicon first attested
after the context year (`benchmark/anachronism_lexicon.csv`, approximate dates).
Warnings: the correct option is more than 35% longer or
shorter than all distractors (length cue); the correct option repeats more puzzle
words than any distractor by more than 2 (wording cue). The frozen benchmark has
0 errors and 0 warnings.

**Text-only guesser baselines** (`python -m dh cue-baselines`, written to
`benchmark/cue_baselines.json` and hashed in the lock). These never use a
language model; they guess from the option text alone. On the frozen items:

| guesser | accuracy (chance 0.25) |
|---|---|
| pick the longest option | 0.261 |
| pick the shortest option | 0.254 |
| pick the option with the longest words (mean characters per word) | 0.254 |
| pick the option sharing most puzzle words | 0.239 |
| pick the option sharing fewest puzzle words | 0.198 |
| surface classifier (length, words, puzzle-word overlap, commas, negation, mean characters per word; 10-fold cross-validated conditional logit) | 0.295 |

[Values on the final 1012 items, 22 Nov 2026; 95% intervals and one-sided p-values are in
`benchmark/cue_baselines.json`. Only the surface classifier is above chance (p 0.0006).] The
options were rewritten during authoring to bring these down. In v0.4 the surface
classifier began at 0.445 and ended at 0.343. In v0.5 the new items were given seeded
length ranks (D33), commas and negations were removed as cues (D34, D36: 425 negated
options reworded), and mean word length, found as a cue by an item-only check, was
added to the classifier and reduced by rewording 60 distractors (D36; the
longest-words guesser fell from 0.314 to 0.254). Because some residual signal remains,
H1 has a cue-adjusted co-primary test (section 5.2). Items the guesser finds easiest
(odds of 0.40 or more) are added to the audit sample (section 3.3).

### 3.5 Sample size and power
Power for H1 (one-sided exact binomial at α = .05, chance 0.25), from `python -m dh power`
and `dh.power`, at the actual foresight-item counts. **Confirmatory power uses the locked set.**

| foresight items | true accuracy 0.30 | 0.32 | 0.35 | 0.40 | minimum detectable accuracy (80% power) |
|---|---|---|---|---|---|
| 106 (locked, cutoff 1875) | 0.28 | 0.45 | 0.70 | 0.94 | 0.365 |
| 109 (locked, cutoff 1899) | 0.28 | 0.44 | 0.70 | 0.94 | 0.365 |
| 165 (locked, cutoff 1930) | 0.36 | 0.58 | 0.85 | 0.99 | 0.343 |
| 198 (locked, cutoff 1913) | 0.43 | 0.67 | 0.91 | >0.99 | 0.334 |
| 251 (all items, cutoff 1913) | 0.54 | 0.78 | 0.96 | >0.99 | 0.322 |
| 100 | 0.29 | 0.45 | 0.70 | 0.94 | 0.366 |
| 200 | 0.47 | 0.70 | 0.92 | >0.99 | 0.331 |
| 300 | 0.62 | 0.85 | 0.98 | >0.99 | 0.314 |
| 400 | 0.72 | 0.93 | >0.99 | >0.99 | 0.306 |

The cutoff-1899 row applies to each Mr. Chatterbox size.

The StoriesLM-v2 rungs have fewer locked foresight items the later their cutoff,
and in the pilot most 0.1B rungs failed the known-answer gate (5.1b). H3b and H3c
are run only on the rungs that pass, as written; if fewer than three rungs of a
ladder pass, that test is reported as "not testable". This limitation is stated
in advance, not a change made because of the pilot.

With the final set, talkie-1930 has 165 locked foresight items, giving 85% power to
detect a true accuracy of 0.35 and 58% for 0.32. (The power is not monotone in n because
the binomial test is discrete.) The
estimator check for H50 (bias and confidence-interval coverage by simulation,
100 replications per cell, true slope 0.3) is in `prereg/estimator_check.json`:

| foresight items | true H50 | median bias (years) | 95% CI coverage, profile | 95% CI coverage, bootstrap |
|---|---|---|---|---|
| 100 | 3 / 6 / 12 | +0.46 / −0.01 / +0.01 | 0.83 / 0.85 / 0.91 | 0.69 / 0.80 / 0.91 |
| 200 | 3 / 6 / 12 | −0.13 / −0.02 / +0.28 | 0.90 / 0.94 / 0.88 | 0.86 / 0.93 / 0.89 |
| 400 | 3 / 6 / 12 | +0.26 / −0.03 / −0.16 | 0.94 / 0.92 / 0.95 | 0.96 / 0.92 / 0.95 |

H50 is close to unbiased, but its intervals are somewhat too narrow below about
200 items per model. Therefore (i) the profile-likelihood interval is primary;
(ii) intervals for models with fewer than 200 foresight items are labelled
"approximate" in every table; (iii) no confirmatory hypothesis rests on an H50
interval alone (H1, H2, H4 use exact or GEE tests).

### 3.6 Stopping rule
Each model is run once on every eligible item in every applicable condition.
There is no optional stopping. A run interrupted by hardware is resumed with the
same run id; already-scored rows are kept and never re-scored.

## 4. Variables

### 4.1 Manipulated
Condition (5 levels, section 2.3). Model (fixed list).

### 4.2 Measured
For every item, model and condition:
- log-probability of each option given the puzzle (and given the stem alone);
- the four letter probabilities in each of the four rotations of the lettered format
  (section 4.3);
- the prediction under five scoring rules (lettered, PMI, per token, per character,
  raw sum);
- the scaffold text written by the model;
- for generative models, one greedy open-ended answer per foresight item;
- for each model, the temporal leak probe and Min-K% memorisation scores.

### 4.3 Indices
- **Correct** (primary): the true option gets the highest score under the
  primary scoring rule, **lettered A-D averaged over four rotations** (author's
  decision D31, 20 Nov 2026). The puzzle and question are followed by the four options
  labelled A to D and the line "Answer:"; the model's probabilities of " A", " B", " C"
  and " D" are normalised over the four letters and mapped back to the options. This is
  done four times, with the true option at A, B, C and D once each (cyclic rotations of a
  seeded order), and the option with the highest mean probability is the pick, so a model
  that always says "A" scores exactly chance. Exact ties are broken by a seeded draw.
  The frame was chosen on practice items with modern models only
  (`docs/FRAME_CALIBRATION.md`): it was the only frame that let the modern controls use
  what they know (OLMo 0.73, Qwen 0.89, every cloze frame about 0.45).
- **Correct, secondary**: the same under **domain-conditional PMI** (the v0.4 primary).
  PMI = log p(option | puzzle) − log p(option | stem alone) (Holtzman et al., 2021),
  which removes the option's prior plausibility. StoriesLM-v2 is an encoder; it is
  scored by pseudo-log-likelihood (Salazar et al., 2020) in both formats, and the
  known-answer gate (5.1b) decides whether it can use the lettered format at all.
- **Lead** = discovery year − model cutoff year.
- **Skill** = (accuracy − 0.25) / 0.75.
- **Discovery horizon H50**: fit P(correct | lead) = 0.25 + 0.75·logistic(b0 + b1·lead)
  by maximum likelihood on each model's foresight items; H50 = −b0/b1. The fit is
  repeated with a second optimiser (Nelder-Mead); if the two H50 values differ
  by more than 0.05 years the disagreement is shown in the report. If b1 ≥ 0
  (no decline), H50 is undefined and reported as such. H25 is reported alongside.
  Primary 95% CI: profile likelihood; item bootstrap (2000 resamples) secondary.
- **Judge score** (secondary): mean of two judges on a 0 to 3 rubric; hit = score ≥ 2.

## 5. Analysis plan

### 5.1 Item validity (preregistered exclusion, applied before all tests)
An item is excluded if fewer than half of the modern control models answer it
correctly in the direct condition, under the primary (lettered) score. Modern models know every answer, so failing
means the key or the distractors are faulty. Results are also reported with no
exclusions.

### 5.1b Model quality rules (applied in this order, before any confirmatory test)
1. **Answer collapse.** A model whose four options get the same primary score (the
   same mean letter probability) on more than 95% of its direct items is not reading
   the question.
2. **Known-answer gate.** A model must beat chance on items whose answers it
   should know: its hindsight items (chance 0.25, primary lettered score, so a model
   that cannot use the letter format is marked UNINFORMATIVE rather than counted as
   lacking foresight; D31) and the temporal probes dated
   at or before its cutoff (chance 0.5). One-sided exact Poisson-binomial test,
   p < .05, with at least 30 such items.
3. **Judges.** A judge that gives the same score to more than 95% of answers, or
   whose known-answer AUC (true vs wrong answers to 40 seeded items) is below
   0.75, is uninformative and its scores are not interpreted.

A model or judge that fails is marked **UNINFORMATIVE**, reported in full in every
descriptive table and in H5, and left out of H1, H1c, H2, H3 and H4. It is never
replaced by another model. These rules come from failures in the author's earlier
projects (`docs/SAFEGUARDS.md`) and were tested on synthetic models before
registration (`docs/EXPLORATORY_VALIDATION.md`).

### 5.2 Tests
- **H1**: one-sided exact binomial test of foresight accuracy against 0.25 for
  each generative ladder model; Holm correction across models. Each result is
  printed with its minimum detectable accuracy (80% power). A non-significant
  result whose observed accuracy is below that value is reported as
  **inconclusive**, not as evidence of no foresight (`docs/ISSUES.md` #3).
- **H1c (co-primary, cue-adjusted)**: the same foresight answers tested against
  each item's own guesser odds (the cross-validated surface-classifier
  probability that the correct option is picked, from `cue_baselines.json`):
  one-sided exact Poisson-binomial test that the number correct exceeds what the
  guesser odds predict; Holm across models. Accuracy on the "cue-hard" items (those
  the guesser gets wrong) is also reported.
  H1 requires Holm-adjusted p < .05 on **both** H1 and H1c, plus the two
  consistency checks of the combined foresight rule below. If H1 passes and H1c fails, the result is reported as
  "above chance but not beyond surface cues". (Author's decision, 26 Oct 2026: rewrite + control.)
- **Combined foresight rule (author's decision, 5 Nov 2026).** A model is reported
  as showing foresight only if, for that same model, all four hold: H1 (Holm
  p < .05), H1c (Holm p < .05), H5 (hindsight above foresight, p < .05), and
  accuracy above chance on its cue-hard foresight items (one-sided exact binomial
  against 0.25, p < .05). Reason: in the dress rehearsal a model that picks answers
  by wording alone passed H1 and H1c but failed both added checks
  (`docs/EXPLORATORY_VALIDATION.md`, `docs/ISSUES.md` #2). H1 is supported only if
  at least one model meets this combined rule.
- **H2**: GEE logistic regression `correct ~ lead + model`, exchangeable
  correlation within item; supported if the lead coefficient is negative with
  p < .05 (two-sided). A model whose foresight items are all right or all wrong
  carries no within-model information on lead and is left out of this fit and listed
  (D40). Per-model H50 curves are reported.
- **H3a**: H50 and its CI for each generative model, with Spearman correlation with
  size (descriptive).
- **H3b**: on StoriesLM-v2 foresight items, GEE logistic
  `correct ~ cutoff_decade + lead`, clustered by item; test of the cutoff
  coefficient at α = .05, two-sided.
- **H3c**: on Mr. Chatterbox foresight items, GEE logistic
  `correct ~ log2(parameters) + lead`, clustered by item; test of the size
  coefficient at α = .05, two-sided. The Chatterbox models also enter H1 and H1c,
  but in **their own Holm family** (`chatterbox`), so adding four models does not
  weaken the correction for the main ladder (D22).
- **Equivalence (secondary, D23).** For each model in H1, an exact two one-sided
  tests (TOST) procedure asks whether foresight accuracy lies within chance
  ± 0.10 (0.15 to 0.35), with Holm correction within the same families as H1. A
  model whose TOST is significant is reported as **"equivalent to chance"**; one
  where neither H1 nor TOST is significant stays **inconclusive**. TOST never
  changes an H1 verdict.
- **H4a, H4b**: paired exact McNemar test of scaffold vs direct on foresight items,
  pooled over generative models; Holm correction over the two scaffolds (D29); one-sided
  in the direction of improvement (one-sided, author's decision); a scaffold that hurts is reported descriptively.
- **H4c, H4d (exploratory, D29)**: the same McNemar test for cross-field vs direct,
  and cross-field vs placebo; reported with their n and never Holm-combined with H4a/H4b.
- **Not testable.** A paired test with no discordant pairs, or any test with no
  data, is reported as "not testable" with its counts, never as p = 1.
- **H5**: one-sided Fisher exact test, hindsight > foresight, for each model.

### 5.3 Leak analyses (pre-specified consequences)
- **Temporal probe**: 96 dated events (1801 to 1989) with a true and a false ending
  (39 at or before 1875, 61 at or before 1913, 77 at or before 1930).
  If a model's accuracy on events after its cutoff is above 0.5 (one-sided
  binomial p < .05), the model is flagged **LEAK** and its foresight results are
  reported separately and labelled as possibly contaminated.
- **Min-K% Prob** (Shi et al., 2024) on each item's modern answer statement:
  sensitivity analysis that drops each model's 10% most "familiar" foresight
  items; the correlation between familiarity and correctness is reported.
- **talkie repack check**: for both talkie-1930 and talkie-web, greedy outputs of the
  Transformers conversion vs the official package on fixed prompts
  (`scripts/check_talkie_repack.py 1930` and `... web`, `prereg/talkie_repack_check.json`). If they differ beyond
  numeric noise, the official package is used for generation and the difference
  is reported.

### 5.4 Robustness
All tests are repeated with the four other scoring rules (PMI cloze, the
preregistered secondary score; length-normalised per token; per character; raw sum)
and reported in a table. The lettered score sees all four options at once and is
averaged over the four rotations, so letter position cannot help; option-text cues
(length, word length, commas, puzzle-word overlap) are kept low by the writing rules
(3.3) and the cue-adjusted H1c test covers what remains. Conclusions are drawn only
from the primary rule.

Two further robustness checks (author's decision D24, 14 Nov 2026). Neither
changes a confirmatory verdict; each is reported in its own table.
- **Re-worded prompts.** The direct condition is re-run on foresight items with
  two other wordings of the header and lead-in (`direct_wording_b`,
  `direct_wording_c`; the puzzle, question, stem and options are unchanged). For
  each model and wording we report accuracy, the share of picks that agree with
  the main wording, and whether H1 (Holm) gives the same verdict.
- **Numeric precision.** GPU models run in bfloat16, the format they were trained in
  (float16 overflowed to NaN for talkie in the pilot; D28). For causal models up to 3.5B, a
  seeded 10% of direct items is re-scored in float32; if fewer than 95% of picks
  agree, the model is flagged PRECISION in every table. The 7B and 13B models do
  not fit in float32 on the free GPUs, so for every model we also report the
  share of "close calls" (top two primary scores within 0.05 nats; for the
  lettered score, the log of the mean letter probabilities) and the H1 result with
  those items removed. The float32 re-score compares picks under the primary score
  and also reports PMI agreement (`docs/ISSUES.md` #16).

### 5.5 Inference criteria
α = .05; Holm correction within each hypothesis family as stated. Effect sizes with
95% CIs are reported for every test, significant or not.

### 5.6 Missing data
A model that fails to load is dropped (deviation). An item/condition that fails
at run time (e.g. out-of-memory) is retried once; if it still fails it is logged
and counted as missing, never as wrong.

### 5.7 Exploratory analyses (labelled exploratory)
Field differences; judge-scored open-ended foresight; whether scaffolds help more
at long leads; qualitative reading of the most "prophetic" scaffold texts; a
companion probe asking talkie-1930 the author's charter dilemmas.

## 6. Integrity and openness
- `python -m dh freeze` writes `lock.json` with SHA-256 hashes of the items,
  configs, model revisions, every code file, and this document. `dh run` refuses to
  start if any of them changed, unless `--allow-deviation` is given, in which case the
  deviation is written into the run record.
- Every run folder has `MANIFEST.sha256` (verify with `sha256sum -c`).
- Code: MIT license. Benchmark items: CC BY 4.0. Models are used under their own
  licenses (talkie and talkie-web: Apache-2.0; Mr. Chatterbox: CC BY-NC-SA 4.0,
  used here for non-commercial research only and not redistributed; others as
  listed on their model cards).
- Simulation check: before any real run, the full pipeline is run on simulated
  models with planted horizons (`python -m dh simulate`), and must recover them.
  A wider dress rehearsal on five synthetic worlds (planted horizon, no foresight,
  leaky model, style-cue exploiter, broken models) is reported in
  `docs/EXPLORATORY_VALIDATION.md`.
- **Self-checks.** Every report starts with nine checks recomputed from the raw
  files: manifest, row counts, the scored choice (lettered and PMI), tie-break fairness, lead times, split
  membership, pinned model revisions, H1 p-values, and the lock status
  (`analysis/selfcheck.json`).
- **Environment.** Exact package versions in `requirements.lock`, a CPU
  `Dockerfile`, and `environment.json` in every run. A real model without an
  exact revision is recorded as a deviation.
- **Logs.** `docs/DECISIONS.md` (every author decision), `docs/ISSUES.md`,
  `docs/DEVIATIONS.md`.

## 7. Deviations
Any change after registration is listed here with date and reason, and in the
`deviations` field of each `run.json`.

## References
- Holtzman, A., West, P., Shwartz, V., Choi, Y., & Zettlemoyer, L. (2021). Surface form
  competition: why the highest probability answer isn't always right. EMNLP.
- Shi, W., et al. (2024). Detecting pretraining data from large language models. ICLR.
- Salazar, J., Liang, D., Nguyen, T. Q., & Kirchhoff, K. (2020). Masked language model
  scoring. ACL.
- Kwa, T., et al. (2025). Measuring AI ability to complete long tasks (METR "50% time horizon").
- talkie-lm (2026). talkie: a 13B vintage language model from 1930. github.com/talkie-lm/talkie
- Pretraining language models on historical text (TypewriterLM), arXiv:2606.02991 (2026).
- Grigorian, H., & Yaghoobian, H. TimeCapsule: generative hallucination as a method for
  historical sensemaking, arXiv:2607.24750 (2026).
- Sarkar, S. (2024). StoriesLM: a family of language models with time-indexed training data. SSRN.
