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
| `g2-tw-base` | 2× T4 | TypewriterLM-1913 base |
| `g3-tw-sft` | 2× T4 | TypewriterLM-1913 SFT and, next to it, TimeCapsule-1875 and Mr. Chatterbox 345M to 2.7B |
| `g4-controls` | 2× T4 | OLMo-2 7B, Qwen2.5 7B, talkie-web 13B |
| `c01` … `c12` | CPU | StoriesLM-v2, 5 years per job (1900 to 1958), float32 as in the pilot |
| `z-finish` | 2× T4 | merged run: blind judges, analysis, report, manifest |

A large model is split over the two GPUs, which take turns, so half of each GPU is idle. The
job `g3-tw-sft` uses that: the five small models run at the same time in a second copy of the
package (`discovery-horizon-side`), with the same frozen command and the same settings. This
saves GPU quota and changes nothing in what is scored.

**Files.** `make_jobs.py` writes one Kaggle kernel per job from `job_template.py`.
`autopilot.py` runs one cycle: it checks every job that stopped, counts the saved rows into
`status.json` (shown on the [live page](https://keyur140.github.io/discovery-horizon/)) and
starts the next sessions.

**Autopilot.** Kaggle stops every session at 12 hours, so the run needs a restart twice a day.
`.github/workflows/autopilot.yml` runs `autopilot.py --go` every two hours on GitHub, which is
free for a public repository. The rules it follows:

- up to 5 CPU sessions, and one GPU job at a time (decision D43), inside the weekly GPU quota;
- a job is restarted only after its last session was checked: lock MATCH, no saved row lost.
  This comes from the record at the end of the session's log;
- when a job is complete, all its files are downloaded and checked line by line, so that no row
  is there twice. Kaggle sometimes refuses downloads for days ("Too Many Requests"), but not
  logs: the run then goes on, and the download is tried again in every cycle;
- a session that saved nothing new is tried once more, then left for a person to check;
- it counts rows and never reads or prints an answer or a score, so the run stays blind.

It needs one repository secret, `KAGGLE_API_TOKEN` (Settings → Secrets and variables →
Actions). Without the secret it does nothing. To stop it, delete the secret or disable the
workflow in the Actions tab. Its progress file is kept on the branch `study1-status`. By hand:

```
python kaggle/study1/autopilot.py WORK_DIR         # look only
python kaggle/study1/autopilot.py WORK_DIR --go    # also start the next sessions
```

**Package.** Private Kaggle dataset `discovery-horizon-study1`: `git archive` of `main` at
`b2cce04` without `runs/`, zip SHA-256
`5628e910a1ddf4fa2997f18123a4bfff02b490bc8b84be31328dd1abe9a65c7b`.

**Same software everywhere.** `transformers==5.20.2`, `accelerate==1.15.0` (the pilot's
versions); every run folder also records its full environment in `environment.json`.

**Resuming (prereg 3.6).** Rows are saved after every question. A job that reaches the
12-hour limit stops cleanly at 11.3 hours; the next version of the same kernel gets its
own earlier output attached (`make_jobs.py OUT --resume <job>`) and continues. Rows
already scored are kept and never re-scored: since 22 Dec 2026 each session is told how many
rows were already saved, and stops before scoring anything if some are missing. Every
session writes a record to `runs/study1_sessions/<job>_<time>.json` (models, minutes, exit
codes, lock status, package hash, saved rows at the start and end) and its full console log.

**Merging.** When every row is in, the job `z-finish` starts. `merge_runs.py` first joins the
job outputs into one run folder. It copies rows byte for byte and stops if

- a row is missing, extra, saved twice, or different between two copies of the same model;
- a leak-probe row or a float32 precision row is missing;
- a saved reasoning-aid text does not match its SHA-256;
- a loaded model revision is not the pinned one, or a part used other inputs or another lock.

`MERGE.json` records the job, the row counts and the file hashes of every model. Then
`python -m dh run --run-id study1`, with nothing left to score, runs the judges and the
registered analysis and writes `scores.csv`, the report and `MANIFEST.sha256`, and
`python -m dh verify` checks it. `tests/test_merge.py` shows on simulated models that
splitting the run into jobs and merging them gives exactly the same scores and analysis as
one run done in one go.

Any departure from this plan is logged in `docs/DEVIATIONS.md` with date and reason.
