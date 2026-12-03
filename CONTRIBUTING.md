# Contributing to the Discovery Horizon

**Author:** KEYUR SHAILESHKUMAR PATEL, ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) Independent researcher  
*Conducted independently; not an official Brunel University London project.*

Thank you for helping. This is a **preregistered** study (OSF, DOI
[10.17605/OSF.IO/AEVJ8](https://doi.org/10.17605/OSF.IO/AEVJ8)), so the rules are stricter than
for most open-source projects.

## What is frozen
`prereg/lock.json` holds SHA-256 hashes of the items, split, configs, model revisions, logs,
every file in `src/` and the preregistration. **Pull requests that change any hashed file
cannot be merged before the confirmatory run ends**, because `dh run` would refuse to start.
After the run, any change is logged in `docs/DEVIATIONS.md`.

## Welcome now
- **Item errors.** If you think a benchmark item is factually wrong, ambiguous or gives its
  answer away, open an issue with the *Benchmark item problem* form. Reports are logged and
  coded under `benchmark/AUDIT_RULE_v1.md`; they are applied only as a documented deviation.
  Please do not post model outputs on locked items.
- **Reproduction reports.** Ran the checks or the pilot? Tell us what you got (form *Reproduction report*).
- **Documentation fixes** (README, `docs/`), new tests that do not change `src/`, and scripts
  under `scripts/` that only read the frozen files.

## How
1. Fork, branch, change.
2. Run `PYTHONPATH=src python -m dh check-items` and `PYTHONPATH=src python scripts/audit_prereg.py`;
   both must pass. Run `python -m pytest -q tests` if you touched tests.
3. Open a pull request and fill in the template.

By contributing you agree that your code is released under the MIT license and your text and
data under CC BY 4.0, as in `LICENSE`. Please follow `CODE_OF_CONDUCT.md`.
