<p align="center">
  <img src="https://raw.githubusercontent.com/keyur140/keyur140/main/assets/kp26-banner.png" alt="KP26 Research Lab — Keyur Patel" width="720"></p> <p align="center"><img src="https://capsule-render.vercel.app/api?type=waving&color=0:0072B2,50:6C5CE7,100:CC79A7&height=150&section=header&text=The%20Discovery%20Horizon&fontColor=ffffff&fontSize=44&desc=How%20many%20years%20ahead%20can%20a%20time-frozen%20language%20model%20see%3F&descSize=15&descAlignY=72" alt="The Discovery Horizon" width="100%"/>
</p>

# The Discovery Horizon

**A KP26 Research Lab project**

**How many years ahead can a time-frozen language model see?**

[![Live ledger](https://img.shields.io/badge/live%20ledger-keyur140.github.io-6C5CE7)](https://keyur140.github.io/discovery-horizon/)
[![Preregistration](https://img.shields.io/badge/OSF-preregistered%20aevj8-success)](https://osf.io/aevj8/)
[![DOI](https://img.shields.io/badge/DOI-10.17605%2FOSF.IO%2FAEVJ8-blue)](https://doi.org/10.17605/OSF.IO/AEVJ8)
[![Status](https://img.shields.io/badge/status-confirmatory%20run%20in%20progress-6C5CE7)](prereg/lock.json)
[![Benchmark](https://img.shields.io/badge/benchmark-1012%20items-00b894)](benchmark/items.jsonl)
[![Pre-freeze audit](https://img.shields.io/badge/pre--freeze%20audit-96%2F96%20checks-success)](docs/PREREG_AUDIT.md)
[![Python](https://img.shields.io/badge/python-3.13-257de0)](Dockerfile)
[![Code license](https://img.shields.io/badge/code-MIT-yellow)](LICENSE)
[![Data license](https://img.shields.io/badge/benchmark%20%26%20docs-CC%20BY%204.0-orange)](LICENSE)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0008--5261--043X-a6ce39)](https://orcid.org/0009-0008-5261-043X)
[![Zenodo DOI](https://zenodo.org/badge/1474816433.svg)](https://zenodo.org/badge/latestdoi/1474816433)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/keyur140/discovery-horizon/badge)](https://scorecard.dev/viewer/?uri=github.com/keyur140/discovery-horizon)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18005/badge)](https://www.bestpractices.dev/projects/18005)
[![checks](https://github.com/keyur140/discovery-horizon/actions/workflows/checks.yml/badge.svg)](https://github.com/keyur140/discovery-horizon/actions/workflows/checks.yml)

Language models trained only on text written before a fixed date now exist for
several dates (1875, 1899, 1913, 1930, and every year from 1900 to 1958). This
project asks whether such a model can pick the **next real scientific discovery**
from four options, using only what was known before its cutoff, and how quickly
that ability fades with the number of years to the discovery. The answer is one
number per model, the **discovery horizon H50**: the lead time at which the model
is halfway between chance and perfect.

This repository holds the whole Study 1 package: the **Discovery Horizon
benchmark** (1012 discovery puzzles), the code, the preregistration, the frozen
hash lock, the item screen, the exploratory pilot and every log.

> **Where things stand (28 Nov 2026).** The plan is frozen (`prereg/lock.json`,
> version 0.6.0) and preregistered on OSF: https://osf.io/aevj8/
> (DOI 10.17605/OSF.IO/AEVJ8, 28 Nov 2026). **No time-frozen model has
> seen any of the 806 locked items.** The only real-model results so far come
> from an exploratory pilot on practice items, and in that pilot **no model met
> the foresight rule**.

## Author

**KEYUR SHAILESHKUMAR PATEL**, KP26 Research Lab (independent) · ORCID [0009-0008-5261-043X](https://orcid.org/0009-0008-5261-043X)
(1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) Independent researcher.
*Conducted independently; not an official Brunel University London project.*
*KP26 Research Lab is the author's personal research name. It is not a registered company.*

**AI-use statement.** This project was built with help from Claude (Anthropic), an AI assistant, used through Claude Code. Claude wrote most of the code, drafted the benchmark questions, the preregistration and the documentation, and ran the checks and tests. KEYUR SHAILESHKUMAR PATEL made every research decision (marked as the author's decision in the preregistration), approved the automated audit of the questions (D41; the author did not read the items one by one), and takes full responsibility for the work. Claude is a tool, not an author.

## The study in one picture

```mermaid
flowchart LR
    A["1012 discovery puzzles<br/>1880 to 1969"] --> B{"SHA-256 split<br/>(D32)"}
    B -->|"206 practice"| P["Exploratory pilot<br/>(done)"]
    B -->|"806 locked"| L["Sealed until<br/>OSF registration"]
    L --> R["Confirmatory run<br/>time-frozen models"]
    R --> Q["Quality rules<br/>(answer collapse, known-answer gate)"]
    Q --> H["H1 to H5<br/>+ horizon H50"]
    H --> V["Report with 9 self-checks<br/>+ MANIFEST.sha256"]
```

Each model sees each item in the role its dates give it:

```mermaid
flowchart TB
    I["Item: context year c, discovery year d<br/>Model: cutoff year m"] --> Q1{"d ≤ m ?"}
    Q1 -->|yes| HS["hindsight<br/>(positive control, H5)"]
    Q1 -->|no| Q2{"c ≤ m ?"}
    Q2 -->|yes| FS["foresight<br/>(H1 to H4); lead = d − m"]
    Q2 -->|no| EX["excluded<br/>(the puzzle itself would leak the future)"]
```

## The benchmark

![Items by decade and field](docs/figures/benchmark_by_decade.png)

Each item describes the state of knowledge at its **context year**, in period
language with no names, dates or words coined later, and asks for the next step.
One option is the real discovery; three are plausible rivals of the time that are
plainly false today. The model sees the four options labelled A to D, and each
option takes every letter once over four rotations, so letter position cannot help.

| | |
|---|---|
| Items | 1012: physics 262, chemistry 241, medicine/biology 273, invention/engineering 236 |
| Split | 206 practice, 806 locked (practice if SHA-256 of the id is below 2^256/5) |
| Locked foresight items | 106 (cutoff 1875), 109 (1899), 198 (1913), 165 (1930) |
| Static leak checks | 0 errors, 0 warnings (`python -m dh check-items`) |
| Files | `benchmark/items.jsonl`, data card `benchmark/DATACARD.md`, writing rules `benchmark/AUTHORING.md`, split `benchmark/split.json` |
| License | CC BY 4.0 |

Publishing the locked items here does not affect the study: every time-frozen
model is pinned to an exact past commit (`prereg/pinned_revisions.json`), so its
weights cannot have seen this repository.

### Every item was checked by two modern models

![Screening rounds](docs/figures/screening_rounds.png)

Modern models know every answer, so an item that both OLMo-2-7B and Qwen2.5-7B
get wrong is faulty. Such an item was repaired once and dropped if it failed
again. After nine rounds every item passes in its final wording; every repair and
drop is in `benchmark/revision_log.csv`, coded under `benchmark/AUDIT_RULE_v1.md`.

| round | items screened | both controls wrong |
|---|---|---|
| 1 | 500 | 21 |
| 2 | 214 | 15 |
| 3 | 164 | 16 |
| 4 | 127 | 13 |
| 5 | 219 | 4 |
| 6 | 218 | 3 |
| 7 | 49 | 20 |
| 8 | 28 | 5 |
| 9 | 6 | 2 |

### Can the answer be guessed without reading the puzzle?

![Text-only guessers](docs/figures/cue_baselines.png)

Only the surface classifier beats chance (0.295, p 0.0006). Because some signal
remains, H1 has a cue-adjusted co-primary test (H1c) that scores each model
against each item's own guesser odds.

| guesser | accuracy (chance 0.25) |
|---|---|
| longest option | 0.261 |
| shortest option | 0.254 |
| longest words | 0.254 |
| most puzzle words | 0.239 |
| fewest puzzle words | 0.198 |
| surface classifier, 10-fold CV | 0.295 |

## Hypotheses (confirmatory, locked items only)

| | Prediction | Test |
|---|---|---|
| H1 | Foresight accuracy above chance (0.25) for at least one model | exact binomial + cue-adjusted H1c, Holm; combined foresight rule |
| H2 | Accuracy falls as lead time grows | GEE logistic, `correct ~ lead + model` |
| H3b | Effect of cutoff date at fixed size (StoriesLM-v2, 0.1B) | GEE, two-sided |
| H3c | Effect of size at fixed date (Mr. Chatterbox, 1899) | GEE, two-sided |
| H4a, H4b | Self-debate and thought-experiment scaffolds beat direct prompting | exact McNemar, one-sided, Holm |
| H5 | Hindsight items beat foresight items (manipulation check) | Fisher exact, one-sided |

H3a (size, three points) and H4c/H4d (cross-field facts, 4 items) are descriptive
or exploratory. Full plan: [`prereg/PREREGISTRATION.md`](prereg/PREREGISTRATION.md).

## Results so far: exploratory pilot (practice items only)

![Pilot foresight and hindsight accuracy](docs/figures/pilot_foresight.png)

70 models (67 time-frozen) and 2 judges ran on the 100 v0.4 practice items
(run `pilot-all`, 9,956 rows, 9 of 9 self-checks). The pilot was a technical
test, scored with the PMI score in use at the time, with 2 to 26 foresight items
per model, so it has little power and tests no hypothesis.

- **No model met the combined foresight rule.** The closest were talkie-1930
  (foresight accuracy 0.545 on 22 items, Holm-adjusted p 0.115) and TypewriterLM-1913
  base (0.52 on 25 items, Holm p 0.131).
- 45 of the 68 models checked by the quality rules passed; the other 23 (21 of
  them 0.1B StoriesLM rungs) failed the known-answer gate.
- The modern controls got about half of the old practice items wrong. That
  finding (not any time-frozen result) led to the rebuilt, screened v0.5 benchmark
  and the lettered A-D score (D30, D31).

Details: [`docs/PILOT_RESULTS.md`](docs/PILOT_RESULTS.md), raw run in `runs/pilot-all/`.

## How to run it

```bash
git clone https://github.com/keyur140/discovery-horizon
cd discovery-horizon
pip install -r requirements.txt          # exact versions: requirements.lock
export PYTHONPATH=$PWD/src

# Checks that need no GPU (a few minutes)
python -m dh check-items                 # leak and quality checks on the benchmark
python scripts/audit_prereg.py           # does the plan match the code and data?
python -m dh simulate                    # must recover planted horizons
sha256sum -c PACKAGE_MANIFEST.sha256     # every file as published

# The confirmatory run (GPU; refuses to start unless lock.json matches)
export HF_TOKEN=...                      # free read token from huggingface.co
python -m dh run --run-id study1         # resumable
python -m dh verify runs/study1          # check MANIFEST.sha256 of the run
```

Free GPUs: Kaggle notebooks (2× T4) run every model, talkie 13B in bfloat16
across both GPUs (`notebooks/kaggle_pilot.ipynb`, `docs/FEASIBILITY.md`). The
full run is estimated at about 75 GPU-hours.

## Integrity

- `prereg/lock.json` holds SHA-256 hashes of the items, split, configs, model
  revisions, audit and revision logs, cue baselines, every code file and the
  preregistration. `dh run` stops if any of them changed.
- `docs/PREREG_AUDIT.md`: 96 scripted checks that the preregistration says what
  the code and data do (counts, power, thresholds, formulas, models, hashes,
  author block, no email addresses).
- `docs/DECISIONS.md` (D1 to D41), `docs/ISSUES.md` (#1 to #20),
  `docs/DEVIATIONS.md` (filled after registration).
- **Limitation, stated plainly:** the items were drafted by an AI assistant and
  were not read one by one by the author (D41). They rest on cited public sources,
  the nine-round modern-control screen and the automated checks, and the run-time
  validity rule (section 5.1) still drops any item the modern controls fail.

## Folder map

| Path | What it is |
|---|---|
| `benchmark/` | The benchmark: items, split, data card, writing rules, lexicon, temporal probes, audit and revision logs |
| `prereg/` | Preregistration, `lock.json`, pinned model revisions, estimator check |
| `src/dh/` | The code (benchmark checks, models, prompts, runner, analysis, report, hashing) |
| `scripts/` | Pilot, screening, pinning, audit, duplicate scan, figures |
| `config/` | Study and model settings (frozen) |
| `runs/` | Item screen (rounds 1 to 9), frame calibration, pilot runs, simulations |
| `docs/` | Decisions, issues, safeguards, feasibility, pilot results, figures |
| `tests/` | Automated tests (30 pass) |

## How to cite

PATEL, KEYUR SHAILESHKUMAR (2026). *The Discovery Horizon: measuring how many years ahead time-frozen language models anticipate scientific discoveries* (Version 0.6.0) [Software and benchmark]. https://github.com/keyur140/discovery-horizon. ORCID: https://orcid.org/0009-0008-5261-043X. OSF preregistration: https://doi.org/10.17605/OSF.IO/AEVJ8.

```bibtex
@software{patel2026discoveryhorizon,
  author  = {PATEL, KEYUR SHAILESHKUMAR},
  title   = {The Discovery Horizon: measuring how many years ahead time-frozen language models anticipate scientific discoveries},
  year    = {2026},
  version = {0.6.0},
  url     = {https://github.com/keyur140/discovery-horizon},
  doi     = {10.17605/OSF.IO/AEVJ8},
  note    = {ORCID https://orcid.org/0009-0008-5261-043X. Conducted independently; not an official Brunel University London project.}
}
```

GitHub's "Cite this repository" button reads `CITATION.cff`.

To reproduce or verify the work, see [REPRODUCE.md](REPRODUCE.md): exact commands, the frozen hashes, seeds, and every model with its pinned revision. Third-party licences are in [NOTICE.md](NOTICE.md).

## Licenses

Code (`src/`, `scripts/`, `tests/`): MIT. Benchmark items and documentation: CC BY 4.0.

The code stays under MIT. Every frozen file carries an MIT licence header, and those files are hashed in
`prereg/lock.json`, which the OSF registration points to. Changing the licence header would change
the hashes and break the lock, so Discovery Horizon is not moved to the AGPL-3.0 plus commercial licence
used by some other KP26 Research Lab projects. MIT already allows any use, commercial use included,
so no separate commercial licence is offered.
Models are used under their own licenses and are not redistributed here.
