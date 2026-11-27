# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
# CPU image for the analysis, the simulation, the dress rehearsal and the tests.
# Build:  docker build -t discovery-horizon .
# Use:    docker run --rm -v "$PWD/runs:/app/runs" discovery-horizon python -m pytest -q tests
FROM python:3.13-slim
WORKDIR /app
COPY requirements.lock .
RUN pip install --no-cache-dir -r requirements.lock
COPY . .
ENV PYTHONPATH=/app/src
CMD ["python", "scripts/validate_worlds.py"]
