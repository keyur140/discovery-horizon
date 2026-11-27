# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Synthetic items for the simulation (no real content). 1600 items, 1900-1960."""
import json
import random
from pathlib import Path

rng = random.Random(1)
F = ["physics", "chemistry", "medicine_biology", "invention_engineering"]
W = "alpha beta gamma delta sigma omega theta kappa lambda rho tau phi chi psi zeta eta".split()
out = Path(__file__).resolve().parents[1] / "benchmark" / "sim" / "sim_items.jsonl"
out.parent.mkdir(parents=True, exist_ok=True)
with open(out, "w") as f:
    for i in range(1600):
        y = rng.randint(1900, 1960)
        ctx = y - rng.choice([1, 2, 3, 5, 10, 20, 30])
        opt = lambda: " ".join(rng.choice(W) for _ in range(8))
        f.write(json.dumps({
            "id": f"SIM-{y}-{i:04d}", "field": F[i % 4], "discovery": f"simulated discovery {i}",
            "discovery_year": y, "context_year": ctx, "source": "simulation",
            "puzzle": f"Simulated puzzle number {i}. " + " ".join(rng.choice(W) for _ in range(30)),
            "question": "Which simulated option is true?", "stem": "The most probable answer is that",
            "options": {"correct": f"c{i} " + opt(), "distractors": [f"d{i}{k} " + opt() for k in range(3)]},
            "answer_statement": f"Simulated answer statement {i}.", "forbidden_terms": ["zzzz"],
            "key_concepts": ["simulated"],
            "cross_field_context": "Simulated fact from another field. " + opt(),
        }) + "\n")
print(out)
