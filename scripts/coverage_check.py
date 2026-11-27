# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Simulation check of the H50 estimator: bias and 95% CI coverage at a given
number of foresight items. Result goes into the preregistration."""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from dh.analysis import horizon_with_ci  # noqa: E402


def sim(n, H, slope, rng, max_lead=40):
    lead = rng.integers(1, max_lead + 1, n)
    s = 1 / (1 + np.exp(-slope * (H - lead)))
    p = 0.25 + 0.75 * s
    return pd.DataFrame({"lead": lead, "y": (rng.random(n) < p).astype(int)})


def main(reps=200, B=100):
    rng = np.random.default_rng(11)
    out = []
    for n in (100, 200, 400):
        for H in (3, 6, 12):
            est, cover, width, pcover = [], 0, [], 0
            for r in range(reps):
                res = horizon_with_ci(sim(n, H, 0.3, rng), B=B, seed=r)
                est.append(res["H50"])
                cover += res["H50_lo"] <= H <= res["H50_hi"]
                pcover += res["H50_plo"] <= H <= res["H50_phi"]
                width.append(res["H50_hi"] - res["H50_lo"])
            est = np.array(est)
            row = {"n_items": n, "true_H50": H, "median_est": float(np.nanmedian(est)),
                   "bias": float(np.nanmedian(est) - H), "coverage_95_bootstrap": cover / reps, "coverage_95_profile": pcover / reps,
                   "median_ci_width_bootstrap": float(np.median(width))}
            print(row, flush=True)
            out.append(row)
    Path("prereg/estimator_check.json").write_text(json.dumps(out, indent=2))


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 200)
