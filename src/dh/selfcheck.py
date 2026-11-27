# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Self-checks: the run audits itself before any result is written.

Each check recomputes something from the raw files instead of trusting the
pipeline's own summary. The answers go to analysis/selfcheck.json and to the
"Can we trust this run?" table at the top of the report. A failed check never
stops the report; it is shown in red-flag form so nobody can miss it.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

from .hashing import verify_manifest
from .split import split_ids

CHANCE = 0.25


def _check(name, ok, detail):
    return {"check": name, "passed": bool(ok), "detail": detail}


def _pinned(m) -> bool:
    import re
    rev = m.get("resolved_revision") or m.get("requested_revision") or ""
    return bool(re.fullmatch(r"[0-9a-f]{40}", str(rev)))


def _raw_rows(rd):
    rows = []
    for f in sorted((rd / "raw").glob("mc_*.jsonl")):
        with open(f, encoding="utf-8") as fh:
            rows += [json.loads(l) for l in fh if l.strip()]
    return rows


def run_selfcheck(rd, res=None) -> dict:
    rd = Path(rd)
    run = json.loads((rd / "run.json").read_text())
    out = []

    # 1. Nothing changed since data collection (analysis/ is rewritten, so it is skipped).
    if (rd / "MANIFEST.sha256").exists():
        probs = [p for p in verify_manifest(rd) if " analysis/" not in p and not p.endswith("selfcheck.json")]
        out.append(_check("Raw files match the run manifest", not probs,
                          "all files verified" if not probs else "; ".join(probs[:5])))
    else:
        out.append(_check("Raw files match the run manifest", False, "MANIFEST.sha256 missing"))

    raw = _raw_rows(rd)
    S = pd.read_csv(rd / "scores.csv")

    # 2. Row counts agree between raw logs and scores.csv.
    out.append(_check("scores.csv has one row per raw score", len(raw) == len(S),
                      f"raw {len(raw)}, scores.csv {len(S)}"))

    # 3. The primary score recomputed from the stored log-probabilities.
    bad, checked = 0, 0
    for r in raw:
        pmi = np.array(r["lp_cond"]) - np.array(r["lp_uncond"])
        top = np.flatnonzero(np.isclose(pmi, pmi.max(), rtol=0, atol=1e-9 * max(1.0, abs(pmi.max()))))
        if len(top) == 1:  # tied rows use the seeded tie-break; checked separately below
            checked += 1
            bad += int(int(top[0] == 0) != r["correct_pmi"])
    detail = f"PMI: {checked} untied rows recomputed, {bad} disagree"
    # Lettered score (D31): the pick is the option with the highest mean letter probability.
    lrows = [r for r in raw if "lettered_probs" in r]
    if lrows:
        lbad, lchk = 0, 0
        for r in lrows:
            pr = np.array(r["lettered_probs"], float)
            top = np.flatnonzero(np.isclose(pr, pr.max(), rtol=0, atol=1e-12))
            if len(top) == 1:
                lchk += 1
                lbad += int(int(top[0] == 0) != r["correct_lettered"])
        bad += lbad
        detail += f"; lettered: {lchk} untied rows recomputed, {lbad} disagree"
    out.append(_check(f"Scores (primary: {run.get('primary_score', 'pmi')}) recomputed from raw values", bad == 0, detail))

    # 4. Tie-break never favours the correct option.
    ties = [r for r in raw if r.get("pmi_spread", 1) <= 1e-9]
    if ties:
        acc = float(np.mean([r["correct_pmi"] for r in ties]))
        p = float(stats.binomtest(int(sum(r["correct_pmi"] for r in ties)), len(ties), CHANCE).pvalue)
        out.append(_check("Tied rows score at chance (no option-order bias)", p >= 0.001,
                          f"{len(ties)} tied rows, accuracy {acc:.3f}, two-sided p {p:.3g}"))
    else:
        out.append(_check("Tied rows score at chance (no option-order bias)", True, "no tied PMI rows"))
    lties = [r for r in raw if "lettered_probs" in r
             and max(r["lettered_probs"]) - min(r["lettered_probs"]) <= 1e-12]
    if lties:
        acc = float(np.mean([r["correct_lettered"] for r in lties]))
        p = float(stats.binomtest(int(sum(r["correct_lettered"] for r in lties)), len(lties), CHANCE).pvalue)
        out[-1]["passed"] = bool(out[-1]["passed"] and p >= 0.001)
        out[-1]["detail"] += f"; lettered: {len(lties)} tied rows, accuracy {acc:.3f}, two-sided p {p:.3g}"

    # 5. Lead = discovery year minus cutoff year, for every row.
    wrong = int((S.lead != S.discovery_year - S.cutoff_year).sum())
    out.append(_check("Lead time equals discovery year minus cutoff", wrong == 0, f"{wrong} rows wrong"))

    # 6. Items scored belong to the declared split.
    sp = run.get("split", "all")
    if sp in ("practice", "locked"):
        # The side of an item depends on its id only (D32), so the rule is applied to each
        # scored id directly; items dropped from the set after the run are still classified.
        from .split import split_ids
        ids = set(S["item"])
        side = split_ids(ids)
        leak = {i for i in ids if side[i] != sp}
        out.append(_check(f"Every scored item is in the {sp} split", not leak,
                          f"{len(ids)} items, {len(leak)} outside the split"))
    else:
        out.append(_check("Split declared", True, f"split = {sp} ({run.get('run_kind', '')})"))

    # 7. Real models carry an exact revision.
    unpinned = []
    for f in sorted((rd / "models").glob("*.json")) if (rd / "models").exists() else []:
        m = json.loads(f.read_text())
        if m.get("backend", "mock") != "mock" and not _pinned(m):
            unpinned.append(f.stem)
    out.append(_check("Every real model has an exact revision", not unpinned,
                      "all pinned (or mock)" if not unpinned else ", ".join(unpinned)))

    # 8. H1 p-values recomputed independently with the binomial tail.
    if res and res.get("H1_p"):
        diffs = []
        for m, p in res["H1_p"].items():
            g = S[(S.model == m) & (S.condition == "direct") & (S.item_role == "foresight")
                  & ~S["item"].isin(res.get("excluded_items", []))]
            k, n = int(g[f"correct_{res['primary_score']}"].sum()), len(g)
            diffs.append(abs(float(stats.binom.sf(k - 1, n, CHANCE)) - p))
        mx = max(diffs)
        out.append(_check("H1 p-values recomputed independently", mx < 1e-9, f"largest difference {mx:.2e}"))

    # 9. Lock status stated.
    lk = run["lock"]["status"]
    conf = run.get("run_kind", "").startswith("confirmatory")
    out.append(_check("Preregistration lock matches (needed for confirmatory runs)",
                      lk == "MATCH" or not conf, f"lock {lk}; run kind: {run.get('run_kind', 'unknown')}"))

    summary = {"n_checks": len(out), "n_passed": sum(c["passed"] for c in out),
               "all_passed": all(c["passed"] for c in out), "checks": out}
    ad = rd / "analysis"
    ad.mkdir(exist_ok=True)
    (ad / "selfcheck.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    return summary
