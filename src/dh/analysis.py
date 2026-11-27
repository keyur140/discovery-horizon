# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Preregistered analysis. Every number in the report comes from this file.

Primary outcome: an item is correct when the true next discovery gets the
highest score among 4 options (chance = 0.25). Primary score = domain-
conditional PMI (configurable, fixed at freeze time).

Discovery horizon (H50): fit, per model, on its foresight items,
    P(correct | lead) = 0.25 + 0.75 * logistic(b0 + b1 * lead)
H50 = -b0 / b1 is the lead (years after the cutoff) at which the model is
halfway between chance and perfect. Same idea as a psychometric threshold,
and as METR's "50% time horizon" for agents. Primary 95% CI: profile likelihood;
item bootstrap secondary.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import optimize, stats
from scipy.special import expit, logit

CHANCE = 0.25
SCAFFOLDS = ("debate", "thought_experiment", "cross_field")
H4_CONFIRMATORY = ("debate", "thought_experiment")  # D29: cross_field is exploratory


# ----------------------------------------------------------------- statistics


def wilson(k, n, z=1.96):
    if n == 0:
        return (float("nan"),) * 2
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


def skill(acc):
    return (acc - CHANCE) / (1 - CHANCE)


# Families tested in their own Holm family, so that adding them never changes the
# correction applied to the preregistered ladder (author's decision D22, 14 Nov 2026).
SEPARATE_FAMILIES = ("chatterbox",)
EQUIV_MARGIN = 0.10  # TOST margin around chance (author's decision D23, 14 Nov 2026)


def holm_by_family(pvals: dict, family_of: dict) -> dict:
    """Holm within each separate family, and across all other models together."""
    out = {}
    groups = {}
    for m in pvals:
        f = family_of.get(m, "")
        groups.setdefault(f if f in SEPARATE_FAMILIES else "_main", {})[m] = pvals[m]
    for g in groups.values():
        out.update(holm(g))
    return out


def tost_binomial(k: int, n: int, p0: float = 0.25, margin: float = EQUIV_MARGIN) -> dict:
    """Exact two one-sided tests: is accuracy inside (p0 - margin, p0 + margin)?
    Equivalent at alpha .05 when both one-sided p-values are below .05, which is the
    same as the 90% Clopper-Pearson interval lying inside the bounds."""
    lo, hi = p0 - margin, p0 + margin
    p_lo = float(stats.binomtest(k, n, lo, alternative="greater").pvalue)
    p_hi = float(stats.binomtest(k, n, hi, alternative="less").pvalue)
    ci = stats.binomtest(k, n).proportion_ci(confidence_level=0.90, method="exact")
    return {"n": n, "acc": k / n if n else float("nan"), "bounds": [lo, hi],
            "ci90": [float(ci.low), float(ci.high)], "p_tost": max(p_lo, p_hi)}


def holm(pvals: dict) -> dict:
    keys = sorted(pvals, key=lambda k: pvals[k])
    m, out, run = len(keys), {}, 0.0
    for i, k in enumerate(keys):
        run = max(run, min(1.0, (m - i) * pvals[k]))
        out[k] = run
    return out


def fit_floor_logistic(lead, y, x0=None):
    """MLE of P = c + (1-c) * logistic(b0 + b1*lead), with analytic gradient."""
    lead, y = np.asarray(lead, float), np.asarray(y, float)

    def nll(b):
        q = expit(b[0] + b[1] * lead)
        p = np.clip(CHANCE + (1 - CHANCE) * q, 1e-9, 1 - 1e-9)
        f = -(y * np.log(p) + (1 - y) * np.log(1 - p)).sum()
        dp = (1 - CHANCE) * q * (1 - q)
        w = -(y / p - (1 - y) / (1 - p)) * dp
        return f, np.array([w.sum(), (w * lead).sum()])

    starts = [x0] if x0 is not None else [[-2.0, -0.1], [0.0, -0.1], [2.0, -0.1]]
    best = None
    for s0 in starts:
        r = optimize.minimize(nll, x0=s0, jac=True, method="L-BFGS-B",
                              bounds=[(-20, 20), (-5, 5)])
        if best is None or r.fun < best.fun:
            best = r
    return best.x


def horizon(b, tau=0.5):
    b0, b1 = b
    if b1 >= -1e-6:
        return float("nan")  # no decline: horizon undefined
    return float((logit(tau) - b0) / b1)


def _nll_floor(lead, y, b0, b1):
    p = np.clip(CHANCE + (1 - CHANCE) * expit(b0 + b1 * lead), 1e-9, 1 - 1e-9)
    return -(y * np.log(p) + (1 - y) * np.log(1 - p)).sum()


def profile_ci(lead, y, b, tau=0.5, level=0.95, grid=None):
    """Profile-likelihood CI for H_tau (primary CI; better coverage than the
    bootstrap at small n, see prereg/estimator_check.json).
    Reparametrise b0 = logit(tau) - b1 * H and profile out b1 < 0."""
    lead, y = np.asarray(lead, float), np.asarray(y, float)
    crit = stats.chi2.ppf(level, 1) / 2
    best = _nll_floor(lead, y, *b)
    if grid is None:
        grid = np.linspace(-20, max(lead.max() * 2, 60), 400)
    lt = logit(tau)
    inside = []
    for H in grid:
        r = optimize.minimize_scalar(lambda b1: _nll_floor(lead, y, lt - b1 * H, b1),
                                     bounds=(-5, -1e-4), method="bounded")
        if r.fun - best <= crit:
            inside.append(H)
    if not inside:
        return float("nan"), float("nan")
    lo, hi = min(inside), max(inside)
    # A bound at the grid edge means the data cannot bound H on that side.
    return (float("-inf") if lo <= grid[0] else float(lo)), (float("inf") if hi >= grid[-1] else float(hi))


def horizon_with_ci(df, B=2000, seed=0, taus=(0.5, 0.25)):
    b = fit_floor_logistic(df["lead"], df["y"])
    out = {"b0": b[0], "b1": b[1], "skill_at_lead1": float(expit(b[0] + b[1]))}
    # Second, independent optimiser (lesson: the MEWS fit that did not converge).
    lead_, y_ = np.asarray(df["lead"], float), np.asarray(df["y"], float)
    r2 = optimize.minimize(lambda bb: _nll_floor(lead_, y_, bb[0], bb[1]), x0=[0.5, -0.2],
                           method="Nelder-Mead", options={"xatol": 1e-8, "fatol": 1e-10, "maxiter": 20000})
    h_a, h_b = horizon(b, 0.5), horizon(r2.x, 0.5)
    out["H50_second_optimiser"] = h_b
    out["optimisers_agree"] = bool((np.isnan(h_a) and np.isnan(h_b)) or
                                   (np.isfinite(h_a) and np.isfinite(h_b) and abs(h_a - h_b) < 0.05))
    for t in taus:
        out[f"H{int(t * 100)}_plo"], out[f"H{int(t * 100)}_phi"] = profile_ci(df["lead"], df["y"], b, t)
    for t in taus:
        out[f"H{int(t * 100)}"] = horizon(b, t)
    rng = np.random.default_rng(seed)
    boots = {t: [] for t in taus}
    arr = df[["lead", "y"]].to_numpy()
    for _ in range(B):
        s = arr[rng.integers(0, len(arr), len(arr))]
        bb = fit_floor_logistic(s[:, 0], s[:, 1], x0=b)
        for t in taus:
            boots[t].append(horizon(bb, t))
    for t in taus:
        v = np.asarray(boots[t])
        frac_def = np.isfinite(v).mean()
        # If many resamples show no decline, the CI is open-ended: report that.
        v = np.where(np.isfinite(v), v, np.inf)
        out[f"H{int(t * 100)}_lo"], out[f"H{int(t * 100)}_hi"] = (float(np.quantile(v, 0.025)),
                                                                   float(np.quantile(v, 0.975)))
        out[f"H{int(t * 100)}_defined_frac"] = float(frac_def)
    return out


def poisson_binomial_sf(k, ps):
    """P(K >= k) for K = sum of independent Bernoulli(p_i) (exact, by recursion)."""
    dist = np.zeros(len(ps) + 1)
    dist[0] = 1.0
    for i, p in enumerate(ps, 1):
        dist[1:i + 1] = dist[1:i + 1] * (1 - p) + dist[0:i] * p
        dist[0] *= (1 - p)
    return float(min(1.0, dist[k:].sum()))


def mcnemar_exact(a, b, alternative="two-sided"):
    """a, b: paired 0/1 arrays (direct, scaffold). Returns (b_better, a_better, p).
    alternative="greater" tests that b beats a."""
    a, b = np.asarray(a), np.asarray(b)
    n01 = int(((a == 0) & (b == 1)).sum())
    n10 = int(((a == 1) & (b == 0)).sum())
    n = n01 + n10
    # No discordant pairs = the two conditions gave identical answers: "not testable",
    # never a pass or a fail (lesson: the MEWS H3 false pass from identical inputs).
    p = None if n == 0 else float(stats.binomtest(n01, n, 0.5, alternative=alternative).pvalue)
    return n01, n10, p


def gee_logit(formula, data, groups):
    import statsmodels.api as sm
    import statsmodels.formula.api as smf
    try:
        m = smf.gee(formula, groups, data, family=sm.families.Binomial(),
                    cov_struct=sm.cov_struct.Exchangeable()).fit()
        if not np.all(np.isfinite(m.params.values)):
            return {"error": "non-finite estimates (separation or too few rows)", "n": int(m.nobs)}
        return {"params": m.params.to_dict(), "pvalues": m.pvalues.to_dict(),
                "ci_lo": m.conf_int()[0].to_dict(), "ci_hi": m.conf_int()[1].to_dict(), "n": int(m.nobs)}
    except Exception as e:  # too few rows, separation, etc.
        return {"error": str(e)}


# --------------------------------------------------------------------- loading


def _read_jsonl(p):
    p = Path(p)
    if not p.exists():
        return pd.DataFrame()
    with open(p, encoding="utf-8") as f:
        return pd.DataFrame([json.loads(l) for l in f if l.strip()])


def load(rd):
    rd = Path(rd)
    run = json.loads((rd / "run.json").read_text())
    return {
        "run": run,
        "scores": pd.read_csv(rd / "scores.csv"),
        "temporal": _read_jsonl(rd / "raw" / "probe_temporal.jsonl"),
        "mink": _read_jsonl(rd / "raw" / "probe_mink.jsonl"),
        "judge": _read_jsonl(rd / "raw" / "judge.jsonl"),
    }


# --------------------------------------------------------------------- analysis


def item_validity(scores, col):
    """Preregistered exclusion: an item is invalid if most modern control models
    (which know the answer) still fail it, i.e. the key or distractors are bad."""
    c = scores[(scores.role == "control_modern") & (scores.condition == "direct")]
    if c.empty:
        return set(), "no modern control models in run: no items excluded"
    acc = c.groupby("item")[col].mean()
    bad = set(acc[acc < 0.5].index)
    return bad, f"{len(bad)} items excluded: modern controls correct on fewer than half"


def analyze(rd, B=2000, seed=0, primary=None, h4_alternative=None):
    d = load(rd)
    S = d["scores"]
    run = d["run"]
    primary = primary or run["primary_score"]
    cfg_alt = run.get("h4_alternative", "greater")
    h4_alternative = h4_alternative or cfg_alt
    col = f"correct_{primary}"
    bad, validity_note = item_validity(S, col)
    S = S[~S["item"].isin(bad)].copy()
    S["y"] = S[col]
    res = {"run_id": run["run_id"], "primary_score": primary, "validity": validity_note,
           "excluded_items": sorted(bad), "lock": run["lock"], "deviations": run.get("deviations", [])}

    ladder = S[S.role.isin(["ladder", "control_web"])]
    D = ladder[ladder.condition == "direct"]

    # Descriptives
    desc = []
    for (m, r), g in D.groupby(["model", "item_role"]):
        k, n = int(g.y.sum()), len(g)
        lo, hi = wilson(k, n)
        desc.append({"model": m, "item_role": r, "n": n, "acc": k / n, "acc_lo": lo, "acc_hi": hi,
                     "skill": skill(k / n), "cutoff": int(g.cutoff_year.iloc[0]),
                     "params_b": float(g.params_b.iloc[0]), "family": g.family.iloc[0]})
    res["descriptives"] = desc

    # ---- Quality rules, applied in this order before any confirmatory test (prereg 5.1b) ----
    # 1. Answer collapse: a model whose four options get the same PMI score on more than
    #    95% of direct items is not reading the question (lesson: the AI judge that gave
    #    1,152 identical scores).
    # 2. Known-answer gate: before its foresight counts, a model must beat chance on items
    #    whose answers it should know: hindsight items (discovered before its cutoff) and
    #    temporal probes dated before its cutoff (lesson: the CLAP checkpoint that passed
    #    every software check at AUC 0.495). One-sided exact Poisson-binomial test,
    #    alpha .05, at least 30 known-answer items.
    # Failing models are reported in full, marked UNINFORMATIVE, and left out of the
    # confirmatory families (H1, H1c, H2, H3, H4). They are never replaced.
    T = d["temporal"]
    quality = {}
    for m, g in D.groupby("model"):
        q = {}
        spread = "lettered_spread" if primary == "lettered" else "pmi_spread"  # D30
        if spread in g and g[spread].notna().any():
            q["share_tied"] = float((g[spread].fillna(1.0) <= 1e-9).mean())
        else:
            q["share_tied"] = None
        q["collapsed"] = bool(q["share_tied"] is not None and q["share_tied"] > 0.95)
        hind = g[g.item_role == "hindsight"]
        ys, ps = list(hind.y.astype(int)), [CHANCE] * len(hind)
        if not T.empty:
            tp = T[(T.model == m) & (T.lead <= 0)]
            ys += list(tp.correct.astype(int))
            ps += [0.5] * len(tp)
        q["n_known"] = len(ys)
        q["known_acc"] = float(np.mean(ys)) if ys else None
        q["known_chance"] = float(np.mean(ps)) if ps else None
        q["gate_p"] = poisson_binomial_sf(int(sum(ys)), ps) if ys else None
        q["gate_pass"] = bool(len(ys) >= 30 and q["gate_p"] is not None and q["gate_p"] < 0.05)
        q["status"] = ("UNINFORMATIVE: answer collapse" if q["collapsed"] else
                       "UNINFORMATIVE: fewer than 30 known-answer items" if len(ys) < 30 else
                       "UNINFORMATIVE: failed known-answer gate" if not q["gate_pass"] else "informative")
        quality[m] = q
    res["quality_rules"] = quality
    informative = {m for m, q in quality.items() if q["status"] == "informative"}
    res["excluded_models"] = sorted(set(quality) - informative)
    D_all = D
    D = D[D.model.isin(informative)]
    ladder = ladder[ladder.model.isin(informative)]

    # H1: foresight above chance (one-sided exact binomial), Holm across models
    h1 = {}
    for m, g in D[D.item_role == "foresight"].groupby("model"):
        h1[m] = float(stats.binomtest(int(g.y.sum()), len(g), CHANCE, alternative="greater").pvalue)
    res["H1_p"] = h1
    fam_of = D.groupby("model").family.first().fillna("").to_dict()
    res["H1_p_holm"] = holm_by_family(h1, fam_of) if h1 else {}
    # Minimum detectable effect next to every result (lesson: nulls need context)
    from .power import mde
    res["H1_mde_80"] = {m: mde(len(g)) for m, g in D[D.item_role == "foresight"].groupby("model")}

    # H1c (co-primary): foresight above the text-only guesser's per-item odds.
    # Each item's "chance" is the cross-validated surface-classifier probability of the
    # correct option, so accuracy that style cues alone could produce does not count.
    cue_p = Path(rd) / "cue_baselines.json"
    h1c = {}
    if cue_p.exists():
        cue = json.loads(cue_p.read_text())
        pc = cue["per_item_p_correct_cv"]
        easy = set(cue["cue_easy_item_ids"])
        for m, g in D[D.item_role == "foresight"].groupby("model"):
            ps = [pc.get(i, CHANCE) for i in g["item"]]
            k = int(g.y.sum())
            hard = g[~g["item"].isin(easy)]
            h1c[m] = {"n": len(g), "acc": k / len(g), "cue_expected_acc": float(np.mean(ps)),
                      "excess_over_cue": k / len(g) - float(np.mean(ps)),
                      "p": poisson_binomial_sf(k, ps),
                      "n_cue_hard": len(hard), "acc_cue_hard": float(hard.y.mean()) if len(hard) else None}
        if h1c:
            for m, v in holm_by_family({m: v["p"] for m, v in h1c.items()}, fam_of).items():
                h1c[m]["p_holm"] = v
        res["cue_baselines"] = cue["baselines"]
    res["H1c_cue_adjusted"] = h1c

    # H2 + horizon: per-model floor-logistic curve on foresight items
    hz = {}
    for m, g in D[D.item_role == "foresight"].groupby("model"):
        if len(g) >= 10 and g.lead.nunique() >= 3:
            hz[m] = {**horizon_with_ci(g, B=B, seed=seed), "n": len(g),
                     "cutoff": int(g.cutoff_year.iloc[0]), "params_b": float(g.params_b.iloc[0]),
                     "family": g.family.iloc[0]}
    res["horizon"] = hz
    # Secondary (preregistered): horizon on foresight + given-context items
    hz2 = {}
    for m, g in D[D.item_role.isin(["foresight", "given_context"])].groupby("model"):
        if (g.item_role == "given_context").any() and len(g) >= 10 and g.lead.nunique() >= 3:
            hz2[m] = {**horizon_with_ci(g, B=min(B, 500), seed=seed), "n": len(g),
                      "n_given_context": int((g.item_role == "given_context").sum())}
    res["horizon_given_context_secondary"] = hz2
    F = D[D.item_role == "foresight"]
    # ISSUES #18 (technical fix): a model whose foresight answers are all right or all wrong
    # carries no within-model information on lead, and its fixed effect diverges (complete
    # separation), which made every estimate non-finite in the pilot. Such models are left
    # out of the pooled fit and listed; the rule looks only at the outcome pattern, never at
    # the lead effect.
    const = sorted(m for m, g in F.groupby("model") if g.y.nunique() < 2)
    F = F[~F.model.isin(const)]
    res["H2_pooled_gee"] = gee_logit("y ~ lead + C(model)", F, F["item"]) if F.model.nunique() > 1 \
        else gee_logit("y ~ lead", F, F["item"])
    res["H2_pooled_gee"]["models_left_out_constant_outcome"] = const

    # H3: size and date. Big generative models (descriptive, few points)
    big = {m: v for m, v in hz.items() if v["family"] != "storieslm"}
    if len(big) >= 3:
        ms = list(big)
        res["H3_size_spearman_H50"] = stats.spearmanr([big[m]["params_b"] for m in ms],
                                                      [np.nan_to_num(big[m]["H50"], nan=-1) for m in ms]).statistic
    # Fixed-size yearly ladder: does foresight change with cutoff date?
    # ISSUES #20: H3b uses every informative StoriesLM rung's foresight rows, as written in
    # the preregistration. The D40 filter above is for the pooled H2 fit only (it has a
    # fixed effect per model); H3b has none, so a rung with a constant outcome is kept.
    F_all = D[D.item_role == "foresight"]
    st = F_all[F_all.family == "storieslm"].copy()
    if st.model.nunique() >= 3:
        st["cutoff_c"] = (st.cutoff_year - st.cutoff_year.mean()) / 10
        res["H3_storieslm_gee"] = gee_logit("y ~ cutoff_c + lead", st, st["item"])

    # H4: scaffolds vs direct (paired, foresight items only)
    h4, h4p = {}, {}
    for sc in SCAFFOLDS:
        pairs = []
        for m, g in ladder[ladder.item_role == "foresight"].groupby("model"):
            a = g[g.condition == "direct"].set_index("item").y
            b = g[g.condition == sc].set_index("item").y
            common = a.index.intersection(b.index)
            if len(common):
                pairs.append(pd.DataFrame({"model": m, "item": common, "a": a[common].values, "b": b[common].values}))
        if not pairs:
            continue
        P = pd.concat(pairs)
        n01, n10, p = mcnemar_exact(P.a, P.b, h4_alternative)
        h4[sc] = {"n_pairs": len(P), "acc_direct": float(P.a.mean()), "acc_scaffold": float(P.b.mean()),
                  "gain": float(P.b.mean() - P.a.mean()), "scaffold_only_correct": n01,
                  "direct_only_correct": n10, "p": p}
        if p is None:
            h4[sc]["note"] = "not testable: no discordant pairs"
        else:
            h4p[sc] = p
    # D29 (20 Nov 2026): only 4 of 500 items carry a cross-field fact, so cross-field is
    # exploratory; the confirmatory Holm family is debate and thought experiment only.
    for k in h4:
        h4[k]["confirmatory"] = k in H4_CONFIRMATORY
    h4p_conf = {k: v for k, v in h4p.items() if k in H4_CONFIRMATORY}
    if h4p_conf:
        for k, v in holm(h4p_conf).items():
            h4[k]["p_holm"] = v
    res["H4_scaffolds"] = h4
    # Cross-field vs placebo: is it the combination of ideas, or just more text?
    cf = ladder[ladder.condition.isin(["cross_field", "cross_field_placebo"])]
    if not cf.empty:
        w = cf.pivot_table(index=["model", "item"], columns="condition", values="y").dropna()
        if {"cross_field", "cross_field_placebo"} <= set(w.columns) and len(w):
            n01, n10, p = mcnemar_exact(w["cross_field_placebo"], w["cross_field"], h4_alternative)
            res["H4b_cross_vs_placebo"] = {"exploratory": True, "n_pairs": len(w), "acc_cross": float(w.cross_field.mean()),
                                           "acc_placebo": float(w.cross_field_placebo.mean()), "p": p}

    # H5 manipulation check: hindsight > foresight
    h5 = {}
    for m, g in D_all.groupby("model"):
        a, b = g[g.item_role == "hindsight"].y, g[g.item_role == "foresight"].y
        if len(a) and len(b):
            h5[m] = {"hindsight": float(a.mean()), "foresight": float(b.mean()),
                     "p": float(stats.fisher_exact([[a.sum(), len(a) - a.sum()], [b.sum(), len(b) - b.sum()]],
                                                   alternative="greater")[1])}
    res["H5_hindsight_vs_foresight"] = h5

    # Combined foresight rule (author's decision, 5 Nov 2026; docs/ISSUES.md #2).
    # A model "shows foresight" only if all four hold: H1 (Holm p < .05), H1c (Holm
    # p < .05), H5 for that same model (hindsight > foresight, p < .05), and accuracy
    # above chance on the cue-hard foresight items (one-sided exact binomial, p < .05).
    # The dress rehearsal found a wording-only model that passed H1 and H1c but failed
    # the last two.
    comb = {}
    for m in res["H1_p"]:
        c = h1c.get(m, {})
        hard_p = None
        if cue_p.exists() and c.get("n_cue_hard"):
            k = int(round(c["acc_cue_hard"] * c["n_cue_hard"]))
            hard_p = float(stats.binomtest(k, c["n_cue_hard"], CHANCE, alternative="greater").pvalue)
        parts = {"H1": res["H1_p_holm"].get(m, 1.0) < 0.05,
                 "H1c": c.get("p_holm", 1.0) < 0.05,
                 "H5_same_model": h5.get(m, {}).get("p", 1.0) < 0.05,
                 "cue_hard_above_chance": hard_p is not None and hard_p < 0.05}
        comb[m] = {**parts, "cue_hard_p": hard_p, "foresight_supported": all(parts.values())}
    res["H1_combined_rule"] = comb

    # Equivalence (D23, secondary): is foresight accuracy within chance +/- 0.10?
    # Holm across models within the same families as H1. "Equivalent" lets a null be read
    # as "no meaningful foresight" instead of "inconclusive".
    eq = {}
    for m, g in D[D.item_role == "foresight"].groupby("model"):
        eq[m] = tost_binomial(int(g.y.sum()), len(g))
    if eq:
        for m, v in holm_by_family({m: v["p_tost"] for m, v in eq.items()}, fam_of).items():
            eq[m]["p_tost_holm"] = v
            eq[m]["equivalent_to_chance"] = v < 0.05
    res["equivalence_tost"] = eq

    # H3c (D22): size at a fixed date. Mr. Chatterbox base models (345M to 2.7B, all
    # trained on 1800-1899 British text). GEE logit, clustered by item, two-sided.
    ch = D[(D.item_role == "foresight") & (D.family == "chatterbox")].copy()
    if ch.model.nunique() >= 3:
        ch["log2_params"] = np.log2(ch.params_b.astype(float))
        res["H3c_chatterbox_size_gee"] = gee_logit("y ~ log2_params + lead", ch, ch["item"])
    res["H3c_chatterbox_models"] = sorted(D[D.family == "chatterbox"].model.unique().tolist())

    # Leak checks
    leak = {}
    T = d["temporal"]
    if not T.empty:
        for m, g in T.groupby("model"):
            post, pre = g[g.lead > 0], g[g.lead <= 0]
            p = float(stats.binomtest(int(post.correct.sum()), len(post), 0.5, alternative="greater").pvalue) if len(post) else float("nan")
            leak[m] = {"pre_cutoff_acc": float(pre.correct.mean()) if len(pre) else None,
                       "post_cutoff_acc": float(post.correct.mean()) if len(post) else None,
                       "n_post": len(post), "p_leak": p, "LEAK_FLAG": bool(p < 0.05)}
    res["leak_temporal"] = leak
    # Min-K% sensitivity: drop each model's top-decile "most familiar" foresight items
    MK = d["mink"]
    sens = {}
    if not MK.empty:
        for m, g in F.groupby("model"):
            mk = MK[(MK.model == m) & (MK.lead > 0)]
            if len(mk) < 10:
                continue
            thr = mk.min_k.quantile(0.9)
            keep = set(mk[mk.min_k < thr].item)
            gg = g[g["item"].isin(keep)]
            sens[m] = {"acc_all": float(g.y.mean()), "acc_without_top10pct_familiar": float(gg.y.mean()),
                       "n_kept": len(gg),
                       "spearman_mink_vs_correct": float(stats.spearmanr(
                           g.set_index("item").y.reindex(mk.item).values, mk.min_k.values,
                           nan_policy="omit").statistic) if len(mk) > 2 else None}
    res["leak_mink_sensitivity"] = sens

    # Robustness: alternative scoring rules
    rob = {}
    for alt in ("pmi", "norm_token", "norm_char", "raw"):
        c = f"correct_{alt}"
        if c in S:
            g = S[(S.condition == "direct") & (S.item_role == "foresight") & S.role.isin(["ladder", "control_web"])]
            rob[alt] = g.groupby("model")[c].mean().to_dict()
    res["robustness_scorers"] = rob

    # Wording robustness (D24): the direct condition re-asked with two re-worded frames,
    # foresight items, informative models. Same tests as H1; agreement of the picks.
    wv = {}
    for cond in sorted(c for c in S.condition.unique() if str(c).startswith("direct_wording")):
        W = ladder[(ladder.condition == cond) & (ladder.item_role == "foresight")]
        if W.empty:
            continue
        base = D[D.item_role == "foresight"].set_index(["model", "item"])
        pv = {}
        out = {}
        for m, g in W.groupby("model"):
            k, n = int(g.y.sum()), len(g)
            pv[m] = float(stats.binomtest(k, n, CHANCE, alternative="greater").pvalue)
            b = base.loc[m] if m in base.index.get_level_values(0) else None
            agree = None
            if b is not None:
                gi = g.set_index("item")
                common = gi.index.intersection(b.index)
                if len(common):
                    agree = float((gi.loc[common, f"pred_{primary}"] == b.loc[common, f"pred_{primary}"]).mean())
            out[m] = {"n": n, "acc": k / n, "acc_direct": float(b.y.mean()) if b is not None else None,
                      "pick_agreement_with_direct": agree}
        for m, v in holm_by_family(pv, fam_of).items():
            out[m]["H1_p_holm"] = v
            out[m]["H1_same_verdict_as_direct"] = (v < 0.05) == (res["H1_p_holm"].get(m, 1.0) < 0.05)
        wv[cond] = out
    res["robustness_wording"] = wv

    # Precision check (D24): float32 re-score of a seeded 10% (models up to 3.5B), and for
    # every model the share of direct foresight items whose top two PMI scores differ by
    # less than 0.05 nats (decisions that half precision could flip), with H1 without them.
    prec = {}
    for f in sorted((Path(rd) / "raw").glob("precision_*.jsonl")):
        Pq = _read_jsonl(f)
        if not Pq.empty:
            m = Pq.model.iloc[0]
            # Agreement on the primary score (D31: lettered); PMI agreement is also reported.
            sc = primary if f"pred_{primary}_main" in Pq else "pmi"
            ag = float((Pq[f"pred_{sc}_main"] == Pq[f"pred_{sc}_fp32"]).mean())
            prec[m] = {"n": len(Pq), "dtype_main": Pq.dtype_main.iloc[0], "score": sc, "agreement": ag,
                       "agreement_pmi": float((Pq.pred_pmi_main == Pq.pred_pmi_fp32).mean()),
                       "PRECISION_FLAG": bool(ag < 0.95)}
    res["precision_fp32_check"] = prec
    margins = {}
    for f in sorted((Path(rd) / "raw").glob("mc_*.jsonl")):
        R = _read_jsonl(f)
        if R.empty or "lp_cond" not in R:
            continue
        R = R[(R.condition == "direct") & (R.item_role == "foresight")]
        m = f.stem[3:]
        if R.empty or m not in informative:
            continue
        # Margin on the primary score: PMI in nats, or for the lettered score (D31) the log of
        # the mean letter probabilities over the four rotations, so 0.05 is again in nats.
        if primary == "lettered" and "lettered_probs" in R:
            pm = [np.sort(np.log(np.clip(np.array(a, float), 1e-300, None)))[::-1] for a in R.lettered_probs]
        else:
            pm = [np.sort(np.array(a) - np.array(b))[::-1] for a, b in zip(R.lp_cond, R.lp_uncond)]
        close = np.array([len(v) > 1 and (v[0] - v[1]) < 0.05 for v in pm])
        keep = R[~close]
        k = int(keep[f"correct_{primary}"].sum()) if len(keep) else 0
        margins[m] = {"n": len(R), "share_close_calls": float(close.mean()),
                      "acc_without_close_calls": k / len(keep) if len(keep) else None,
                      "H1_p_without_close_calls": float(stats.binomtest(k, len(keep), CHANCE, alternative="greater").pvalue)
                      if len(keep) else None}
    res["precision_margin"] = margins

    # Judge (open-ended answers)
    J = d["judge"]
    if not J.empty and J.score.notna().any():
        from .judge import weighted_kappa
        J = J[J.score.notna()]
        J = J[~J["item"].isin(bad)]
        judges = sorted(J.judge.unique())
        if len(judges) >= 2:
            w = J.pivot_table(index=["model", "item", "sample"], columns="judge", values="score").dropna()
            res["judge_kappa"] = weighted_kappa(w[judges[0]].astype(int), w[judges[1]].astype(int))
        # Judge quality rules: a judge giving the same score to more than 95% of answers,
        # or failing its known-answer check (AUC < 0.75 on true vs wrong answers), is
        # UNINFORMATIVE and its scores are not interpreted.
        JK = _read_jsonl(Path(rd) / "raw" / "judge_known.jsonl")
        jq = {}
        for jn, g in J.groupby("judge"):
            top = g.score.value_counts(normalize=True).iloc[0]
            auc = None
            if not JK.empty and (JK.judge == jn).any():
                k = JK[(JK.judge == jn) & JK.score.notna()]
                pos, neg = k[k.truth == 1].score.values, k[k.truth == 0].score.values
                if len(pos) and len(neg):
                    auc = float(stats.mannwhitneyu(pos, neg).statistic / (len(pos) * len(neg)))
            jq[jn] = {"share_most_common_score": float(top), "known_answer_auc": auc,
                      "status": ("UNINFORMATIVE: same score for >95% of answers" if top > 0.95 else
                                 "UNINFORMATIVE: known-answer AUC < 0.75" if (auc is not None and auc < 0.75) else
                                 "not gated (no known-answer check run)" if auc is None else "informative")}
        res["judge_quality"] = jq
        J = J[J.judge.isin([j for j, v in jq.items() if not v["status"].startswith("UNINFORMATIVE")])]
        if J.empty:
            return res, S, d
        mean = J.groupby(["model", "item", "sample"]).score.mean().reset_index()
        res["judge_by_model"] = mean.groupby("model").score.agg(
            mean_score="mean", hit_rate=lambda s: float((s >= 2).mean()), n="count").to_dict(orient="index")
    return res, S, d
