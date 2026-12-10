# NOTICE

**The Discovery Horizon** · *A KP26 Research Lab project*  
Copyright (c) 2026 KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) · ORCID https://orcid.org/0009-0008-5261-043X  
Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) Independent researcher  
*Conducted independently; not an official Brunel University London project.*  
*KP26 Research Lab is the author's personal research name. It is not a registered company.*

## What this repository is licensed under

| Part | Licence |
|---|---|
| Code (`src/`, `scripts/`, `tests/`, `run_all.sh`, `Dockerfile`) | MIT, see `LICENSE` |
| Benchmark items (`benchmark/`), preregistration, documentation and figures | CC BY 4.0, see `LICENSE` |
| Preregistration on OSF (https://osf.io/aevj8/) | CC BY 4.0, set on OSF |

The code stays MIT because every frozen code file carries an MIT header and is hashed in `prereg/lock.json`.

## Third-party material that is not in this repository

**Language models.** No model weights are stored or redistributed here. The code downloads each model
from Hugging Face at the exact commit listed in `REPRODUCE.md`. Each model keeps its own licence, so
check the model's page before you use it. When the plan was frozen, `prereg/pinned_revisions.json`
recorded these licences on Hugging Face:

- apache-2.0: 6 repositories
- MIT: 1 repository (TimeCapsuleLLM)
- CC BY-NC-SA 4.0, which is **non-commercial**: 4 repositories (`tventurella/Mr.Chatterbox-*`)
- no licence stated: 61 repositories

A repository with no licence stated grants no rights by default. Ask its owner before using it beyond
what the law allows.

**Python packages.** These are installed from PyPI under their own licences (`requirements.lock`) and
are not copied into this repository.

**Benchmark sources.** The items were drafted from public sources, mainly Wikipedia, which is cited
per item in the `source` field (see `benchmark/DATACARD.md`).

## Earlier versions

Every released version of this repository is under the licences above. A future licence change would
apply only to new versions. Copies already released keep their licence.
