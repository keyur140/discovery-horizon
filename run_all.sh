#!/usr/bin/env bash
# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
# Full study, start to finish. Safe to re-run: model scoring resumes where it stopped
# if you pass the same RUN_ID (e.g. RUN_ID=study1 ./run_all.sh).
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONPATH="$PWD/src"
: "${HF_TOKEN:?Set HF_TOKEN (free Hugging Face read token) first}"
RUN_ID="${RUN_ID:-study1}"

pip install -q -r requirements.txt
python -m pytest -q tests                       # 1. code works
python -m dh simulate                           # 2. analysis recovers a planted horizon
python -m dh check-items                        # 3. static leak checks pass
if [ ! -f prereg/lock.json ]; then
  python scripts/pin_revisions.py               # 4. pin exact model versions
  python -m dh freeze                           # 5. hash-lock everything
  echo ">>> Now upload prereg/PREREGISTRATION.md + prereg/lock.json to OSF and REGISTER."
  echo ">>> Then run this script again to collect data."
  exit 0
fi
python -m dh run --run-id "$RUN_ID"             # 6. data collection + analysis
python -m dh verify "runs/$RUN_ID"              # 7. integrity check
zip -qr "results_${RUN_ID}.zip" "runs/$RUN_ID" prereg
sha256sum "results_${RUN_ID}.zip" | tee "results_${RUN_ID}.zip.sha256"
echo "Done. Upload results_${RUN_ID}.zip and its .sha256 to the OSF project."
