# Before registering on OSF: the final checklist

**Author:** KEYUR SHAILESHKUMAR PATEL, ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) Independent researcher  
*Conducted independently; not an official Brunel University London project.*

**AI-use statement.** This project was built with help from Claude (Anthropic), an AI assistant, used through Claude Code. Claude wrote most of the code, drafted the benchmark questions, the preregistration and the documentation, and ran the checks and tests. KEYUR SHAILESHKUMAR PATEL made every research decision (marked as the author's decision in the preregistration), approved the automated audit of the questions (D41; the author did not read the items one by one), and takes full responsibility for the work. Claude is a tool, not an author.

Version 0.5 draft, 22 November 2026. Work through the steps in order. Each one says
who does it, what to run, and what "done" looks like. Steps 1 to 4 can only be
done by the author; the AI assistant can help with the others.

## Already done
- [x] Benchmark of 1012 items (v0.5, D30), 0 errors and 0 warnings in the static checks; practice 206 / locked 806 split (D32).
- [x] Dress rehearsal on five synthetic worlds; simulation recovers planted horizons.
- [x] CPU pilot on the practice items (`pilot-cpu`, `docs/PILOT_RESULTS.md`).
- [x] Merged pilot with GPU parts, judges and modern controls (`pilot-all`, 22 Nov 2026).
- [x] Modern-control screen of every item, rounds 1 to 9 (`runs/screening*`); 1012 items pass.
- [x] Audit (D41, 27 Nov 2026): the author approved the automated audit (static checks, guesser baselines, duplicate scan, nine-round screen, `scripts/audit_prereg.py`) instead of reading the 203 sampled items one by one; the sample is kept in `benchmark/audit_log.csv` as `auto_approve`.
- [x] Every enabled model (72) pinned to an exact commit (`prereg/pinned_revisions.json`); pinning bug fixed (`docs/ISSUES.md` #11).
- [x] New models added (D22, D25), equivalence test (D23), robustness checks (D24), H3c; 29 automated tests pass.
- [x] Preregistration v0.7 with decisions D1 to D41 recorded in `docs/DECISIONS.md`; scripted audit of the text against code and data passes (`docs/PREREG_AUDIT.md`).

## 1. Audit the questions (done by D41; kept for anyone who audits the sample later)
Open `benchmark/AUDIT_SHEET.md` (203 items: a seeded 20% plus every flagged item).
For each item write `approve`, `edit` or `reject` in the `decision` column of
`benchmark/audit_log.csv` (edit and reject also need audit rule v1 codes and a note),
or send lines like `PHY-1932-NEUTRON approve` in the project thread and the assistant
fills in the file. `python -m dh check-audit-log` checks it.

- Judge the items by the four questions on the sheet only. Do **not** look at how
  pilot models answered an item; an edit must come from the audit, not from results.
- After any edits: `python -m dh check-items` must show 0 errors, and the split is
  recomputed by its fixed rule.
- **Done when:** every row in `audit_log.csv` has a decision.

Doing the audit before step 2 is recommended, so the Kaggle pilot runs on the final items.

## 2. Kaggle pilot for the parts the CPU could not run (author presses Run All)
`notebooks/kaggle_pilot.ipynb` on free 2× T4, practice items only. It covers the 1875
reasoning aids and open answers, TypewriterLM-1913, talkie-1930, talkie-web, the four
Mr. Chatterbox sizes, StoriesLM 1900 to 1958, both modern controls, both judges, the
re-worded prompts and the float32 check. The last cell runs the talkie conversion check.

- Plan on roughly two or three 12-hour sessions (a rough guess, to be replaced by the
  pilot's own timing estimate). If a session ends, the notebook resumes; see its cell 6.
- If a model fails to load, only a technical fix is allowed (logged in `docs/DECISIONS.md`).
- **Done when:** you have `results_pilot.zip`, its `.sha256`, `PILOT_SUMMARY.md` and
  `prereg/talkie_repack_check.json`.

## 3. Fill in the pilot record (assistant, then author reads it)
Send the pilot zip to the project. The assistant fills in the GPU part of the pilot
record in preregistration 3.1 (run id, report SHA-256, failures, technical changes)
and checks the talkie conversion result. If a conversion differs from the official
package beyond numeric noise, preregistration 5.3 already says what happens: the
official package is used for generation and the difference is reported.

- **Done when:** no `[to be filled]` remains in `prereg/PREREGISTRATION.md`.

## 4. Final read and freeze (done 27 Nov 2026: `prereg/lock.json`, every hash re-checked; 30 tests passed before the freeze)
```bash
python -m pytest -q tests          # all pass
python -m dh simulate              # planted horizons recovered
python -m dh check-items           # 0 errors
grep -n "to be filled" prereg/PREREGISTRATION.md   # must print nothing
python -m dh freeze                # writes prereg/lock.json
```
- Read the whole preregistration once more. After freezing, any change to items,
  configs, code or the preregistration makes `dh run` refuse to start.
- **Done when:** `prereg/lock.json` exists and you have its SHA-256 (`sha256sum prereg/lock.json`).

## 5. Register on OSF (author)
1. Create an OSF project; add the code and benchmark (or link a public GitHub copy).
2. Start a registration with the **OSF Preregistration** template and paste the
   sections of `prereg/PREREGISTRATION.md`.
3. Attach: `PREREGISTRATION.md`, `lock.json`, `pinned_revisions.json`,
   both pilot zips with their `.sha256` files
   (`pilot-cpu-results.zip`, `results_pilot.zip`), and `PILOT_SUMMARY.md` files.
4. Submit. Put the registration link in the README citation and CITATION.cff.
- **Done when:** OSF shows the registration as public (or embargoed) with a DOI.
- Note: the talkie repack check (preregistration 5.3, `scripts/check_talkie_repack.py`) has not been run yet; it runs at the start of the confirmatory run and its result is reported there.

## 6. Confirmatory run (after registration only)
```bash
python -m dh run --run-id study1   # 400 locked items; refuses unless the lock matches
python -m dh verify runs/study1
```
On Kaggle, run the same command in a notebook cell (it uses the locked items by default).
Upload the results zip and its SHA-256 to OSF. Any change from the plan goes in
`docs/DEVIATIONS.md` and section 7 of the preregistration.

## Known limits stated in advance
- Most 0.1B StoriesLM rungs failed the known-answer gate in the pilot. H3b is run on
  the rungs that pass, as preregistered; if fewer than three pass, it is "not testable".
- 7B and 13B models do not fit in float32 on free GPUs, so their precision check is the
  close-call analysis only.
- Mr. Chatterbox is licensed for non-commercial use; this study is non-commercial and
  does not redistribute the weights.
