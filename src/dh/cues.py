# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Text-only "dumb guesser" baselines.

These never look at a language model. They show how far an answer can be guessed
from surface features of the options alone (length, word overlap with the puzzle,
etc.). If they score near chance (0.25), the benchmark has no easy shortcut.

Ties are given fractional credit (1/k when k options tie for the pick), so a
baseline that cannot decide scores exactly chance on that item.
"""
from __future__ import annotations

import json
import math
import random
import re

import numpy as np
from scipy.optimize import minimize
from scipy.stats import binomtest

from .benchmark import _content_words, load_items

NEG_RE = re.compile(r"\b(no|not|nothing|never|cannot|none)\b", re.I)


def _features(item) -> np.ndarray:
    pw = _content_words(item.puzzle + " " + item.question)
    rows = []
    for o in item.options_list:
        rows.append([
            len(o),
            len(o.split()),
            len(_content_words(o) & pw),
            o.count(","),
            1.0 if NEG_RE.search(o) else 0.0,
            # mean characters per word (D36): the correct option tended to use longer words
            len(o.replace(" ", "")) / max(1, len(o.split())),
        ])
    X = np.array(rows, dtype=float)
    # standardise within item so only *relative* differences count
    sd = X.std(axis=0)
    sd[sd == 0] = 1.0
    return (X - X.mean(axis=0)) / sd


def _pick_credit(scores, maximise=True) -> float:
    """Credit for the correct option (index 0) when picking the best score."""
    s = np.asarray(scores, dtype=float)
    best = s.max() if maximise else s.min()
    winners = np.flatnonzero(np.isclose(s, best))
    return (1.0 / len(winners)) if 0 in winners else 0.0


def _fit_clogit(Xs, l2=1.0):
    d = Xs[0].shape[1]

    def nll(w):
        tot, g = 0.0, np.zeros(d)
        for X in Xs:
            u = X @ w
            u -= u.max()
            p = np.exp(u) / np.exp(u).sum()
            tot -= math.log(p[0] + 1e-300)
            g -= X[0] - p @ X
        return tot + l2 * w @ w, g + 2 * l2 * w

    return minimize(nll, np.zeros(d), jac=True, method="L-BFGS-B").x


def cue_baselines(items_path, folds: int = 10, seed: int = 20261026) -> dict:
    items = load_items(items_path)
    n = len(items)
    res = {}
    simple = {
        "longest_option": lambda it: _pick_credit([len(o) for o in it.options_list], True),
        "shortest_option": lambda it: _pick_credit([len(o) for o in it.options_list], False),
        "longest_words": lambda it: _pick_credit(
            [len(o.replace(" ", "")) / max(1, len(o.split())) for o in it.options_list], True),
        "most_puzzle_words": lambda it: _pick_credit(
            [len(_content_words(o) & _content_words(it.puzzle + " " + it.question)) for o in it.options_list], True),
        "fewest_puzzle_words": lambda it: _pick_credit(
            [len(_content_words(o) & _content_words(it.puzzle + " " + it.question)) for o in it.options_list], False),
    }
    per_item = {it.id: {} for it in items}
    for name, f in simple.items():
        cr = [f(it) for it in items]
        for it, c in zip(items, cr):
            per_item[it.id][name] = c
        res[name] = sum(cr)

    # cross-validated conditional-logit on all surface features together
    X = [_features(it) for it in items]
    idx = list(range(n))
    random.Random(seed).shuffle(idx)
    cr_cv, p_cv = [0.0] * n, [0.25] * n
    for k in range(folds):
        test = set(idx[k::folds])
        w = _fit_clogit([X[i] for i in range(n) if i not in test])
        for i in test:
            u = X[i] @ w
            e = np.exp(u - u.max())
            cr_cv[i] = _pick_credit(u, True)
            p_cv[i] = float(e[0] / e.sum())
    for it, c, pc in zip(items, cr_cv, p_cv):
        per_item[it.id]["surface_classifier_cv"] = c
        per_item[it.id]["p_correct_cv"] = round(pc, 6)
    res["surface_classifier_cv"] = sum(cr_cv)

    out = {"n_items": n, "chance": 0.25, "folds": folds, "seed": seed, "baselines": {}}
    for name, s in res.items():
        k = int(round(s))
        ci = binomtest(k, n, 0.25).proportion_ci(0.95, method="exact")
        out["baselines"][name] = {
            "accuracy": round(s / n, 4),
            "ci95": [round(ci.low, 4), round(ci.high, 4)],
            "p_above_chance_one_sided": round(binomtest(k, n, 0.25, alternative="greater").pvalue, 4),
        }
    # items the surface classifier gets right (credit >= 0.5) — the "cue-easy" set
    out["per_item_p_correct_cv"] = {i: v["p_correct_cv"] for i, v in sorted(per_item.items())}
    out["cue_easy_item_ids"] = sorted(i for i, v in per_item.items() if v["surface_classifier_cv"] >= 0.5)
    return out


def main(items_path, out_path=None):
    r = cue_baselines(items_path)
    txt = json.dumps(r, indent=2)
    if out_path:
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(txt + "\n")
    return r
