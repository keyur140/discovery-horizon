# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Model-side leak probes.

1. Temporal probe (does the model know dated events after its cutoff?).
   Each probe is a sentence with a true ending and a false ending of similar
   form. A clean model should be near 50% on events after its cutoff. Above
   chance means post-cutoff text leaked into training.

2. Min-K% Prob (Shi et al., 2024, "Detecting Pretraining Data from LLMs").
   Mean of the lowest k% token log-probs of the item's modern answer statement.
   A high (less negative) value suggests the model has seen that text. Used as
   an item-level sensitivity analysis, never to pick items by hand.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np


def load_probes(path) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip() and not l.startswith("//")]


def run_temporal_probe(model, probes) -> list[dict]:
    rows = []
    for p in probes:
        lt, nt = model.logprob(p["context"], " " + p["true"])
        lf, nf = model.logprob(p["context"], " " + p["false"])
        rows.append({
            "model": model.spec.id, "probe_id": p["id"], "year": p["year"],
            "lead": p["year"] - model.spec.cutoff_year,
            "lp_true": lt, "lp_false": lf, "n_true": nt, "n_false": nf,
            "correct": int(lt / nt > lf / nf),
        })
    return rows


def min_k_prob(token_lps: list[float], k: float = 0.2) -> float:
    if not token_lps:
        return float("nan")
    a = np.sort(np.asarray(token_lps))
    m = max(1, int(len(a) * k))
    return float(a[:m].mean())


def run_min_k(model, items, k=0.2) -> list[dict]:
    rows = []
    for it in items:
        lps = model.token_logprobs(it.answer_statement)
        rows.append({"model": model.spec.id, "item": it.id,
                     "lead": it.discovery_year - model.spec.cutoff_year,
                     "min_k": min_k_prob(lps, k), "n_tokens": len(lps)})
    return rows
