# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Power for H1 (one-sided exact binomial against chance = 0.25)."""
from scipy import stats


def binomial_power(n, p1, p0=0.25, alpha=0.05):
    # smallest k with P(X >= k | p0) <= alpha
    k = int(stats.binom.isf(alpha, n, p0)) + 1
    while k > 0 and stats.binom.sf(k - 2, n, p0) <= alpha:
        k -= 1
    return float(stats.binom.sf(k - 1, n, p1)), k


def table(ns=(50, 100, 150, 200, 300, 400), p1s=(0.30, 0.32, 0.35, 0.40)):
    rows = []
    for n in ns:
        for p1 in p1s:
            pw, k = binomial_power(n, p1)
            rows.append({"n_foresight_items": n, "true_acc": p1, "power": round(pw, 3), "k_needed": k})
    return rows


def mde(n, power=0.80, p0=0.25, alpha=0.05):
    """Smallest true accuracy that the one-sided binomial test detects with the given power."""
    if n <= 0:
        return None
    lo, hi = p0, 1.0
    for _ in range(40):
        mid = (lo + hi) / 2
        if binomial_power(n, mid, p0, alpha)[0] >= power:
            hi = mid
        else:
            lo = mid
    return round(hi, 3)
