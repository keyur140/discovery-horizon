# Reproduce

**Author:** KEYUR SHAILESHKUMAR PATEL, ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) Independent researcher  
*Conducted independently; not an official Brunel University London project.*

```bash
git clone https://github.com/keyur140/discovery-horizon
cd discovery-horizon
pip install -r requirements.txt            # exact versions: requirements.lock
export PYTHONPATH=$PWD/src
sha256sum -c PACKAGE_MANIFEST.sha256       # every file as published
python -m dh check-items                   # 0 errors, 0 warnings
python scripts/audit_prereg.py             # plan matches code and data
python -m pytest -q tests                  # automated tests
python -m dh simulate                      # recovers planted horizons
python -m dh analyze runs/pilot-all        # re-creates the pilot report (same except its timestamp line)
```

Confirmatory run (GPU; refuses to start unless `prereg/lock.json` matches):
`python -m dh run --run-id study1`, then `python -m dh verify runs/study1`. Free Kaggle
GPUs (2x T4) run every model; about 75 GPU-hours in all (`docs/FEASIBILITY.md`).

The full list of hashes, frozen seeds and pinned model revisions is in [REPRODUCE.md](https://github.com/keyur140/discovery-horizon/blob/main/REPRODUCE.md), which is generated from the package and checked by CI.
