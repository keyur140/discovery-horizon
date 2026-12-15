# Confirmatory run `study1`: how it runs on Kaggle

**Author:** KEYUR SHAILESHKUMAR PATEL, ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) Independent researcher  
*Conducted independently; not an official Brunel University London project.*

The confirmatory run scores every enabled model on the **806 locked questions** with the
frozen package (v0.6.0, lock `b8912cda…`, [OSF aevj8](https://osf.io/aevj8/)). It needs
about 75 GPU-hours, more than one free Kaggle session (12 hours), so it is split into jobs.
Nothing here changes what is scored: every job calls the frozen `python -m dh run`, which
refuses to start unless the lock matches, and each job also checks the lock itself first.

| Job | Hardware | Models |
|---|---|---|
| `g1-talkie1930` | 2× T4 | talkie repack check (prereg 5.3), then talkie-1930 13B |
| `g2-tw-base`, `g3-tw-sft` | 2× T4 | TypewriterLM-1913 base, SFT |
| `g4-controls` | 2× T4 | OLMo-2 7B, Qwen2.5 7B, talkie-web 13B |
| `g5-small` | 2× T4 | TimeCapsule-1875, Mr. Chatterbox 345M to 2.7B |
| `c01` … `c12` | CPU | StoriesLM-v2, 5 years per job (1900 to 1958), float32 as in the pilot |
| `z-finish` | 2× T4 | merged run: blind judges, analysis, report, manifest |

**Files.** `make_jobs.py` writes one Kaggle kernel per job from `job_template.py`.
`update_status.py` writes `status.json`, which the [live page](https://keyur140.github.io/discovery-horizon/) shows.

**Package.** Private Kaggle dataset `discovery-horizon-study1`: `git archive` of `main` at
`b2cce04` without `runs/`, zip SHA-256
`5628e910a1ddf4fa2997f18123a4bfff02b490bc8b84be31328dd1abe9a65c7b`.

**Same software everywhere.** `transformers==5.20.2`, `accelerate==1.15.0` (the pilot's
versions); every run folder also records its full environment in `environment.json`.

**Resuming (prereg 3.6).** Rows are saved after every question. A job that reaches the
12-hour limit stops cleanly at 11.3 hours; the next version of the same kernel gets its
own earlier output attached (`make_jobs.py OUT --resume <job>`) and continues. Rows
already scored are kept and never re-scored. Every session writes a record to
`runs/study1_sessions/<job>_<time>.json` (models, minutes, exit codes, lock status,
package hash) and its full console log.

**Merging.** Each job's run folder holds only its own models (one `mc_<model>.jsonl`,
`open_<model>.jsonl` and `precision_<model>.jsonl` per model; probe rows filtered by
model), so merging is copying. The `z-finish` job then runs `python -m dh run --run-id
study1` with nothing left to score, which runs the judges, writes `scores.csv`, the report
and `MANIFEST.sha256`, and `python -m dh verify` checks it.

Any departure from this plan is logged in `docs/DEVIATIONS.md` with date and reason.
