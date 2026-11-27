# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Write the run report: results.json, tables, figures, report.md, all hashed."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from . import __version__
from .analysis import CHANCE, analyze, fit_floor_logistic
from .authorship import AUTHOR, author_markdown
from .hashing import sha256_file, write_manifest
from .provenance import utcnow
from .selfcheck import run_selfcheck


def _md_table(rows: list[dict], cols: list[str]) -> str:
    def f(v):
        if v is None:
            return "NA"
        if isinstance(v, bool):
            return "yes" if v else "no"
        if isinstance(v, float):
            return "NA" if not np.isfinite(v) else f"{v:.3f}"
        return str(v)
    out = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    out += ["| " + " | ".join(f(r.get(c, "")) for c in cols) + " |" for r in rows]
    return "\n".join(out)


def _figures(res, S, d, fd: Path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from scipy.special import expit

    fd.mkdir(parents=True, exist_ok=True)
    made = []
    F = S[(S.condition == "direct") & (S.item_role == "foresight") & S.role.isin(["ladder", "control_web"])]
    big = F[F.family != "storieslm"]
    if not big.empty:
        fig, ax = plt.subplots(figsize=(7, 4.5))
        for m, g in big.groupby("model"):
            g = g.copy()
            g["bin"] = (g.lead // 10) * 10 + 5
            b = g.groupby("bin").y.mean()
            pts = ax.plot(b.index, (b.values - CHANCE) / (1 - CHANCE), "o", alpha=.7, label=m)
            if m in res["horizon"]:
                h = res["horizon"][m]
                x = np.linspace(g.lead.min(), g.lead.max(), 200)
                ax.plot(x, expit(h["b0"] + h["b1"] * x), "-", color=pts[0].get_color())
        ax.axhline(0, color="grey", lw=.8)
        ax.axhline(0.5, color="grey", lw=.8, ls=":")
        ax.set_xlabel("Lead time: years from model cutoff to discovery")
        ax.set_ylabel("Foresight skill (0 = chance, 1 = perfect)")
        ax.set_title("Discovery horizon curves (dotted line = H50)")
        ax.legend(fontsize=8)
        fig.tight_layout()
        fig.savefig(fd / "horizon_curves.png", dpi=160)
        plt.close(fig)
        made.append("horizon_curves.png")

    st = F[F.family == "storieslm"]
    if not st.empty:
        fig, ax = plt.subplots(figsize=(7, 4))
        g = st.groupby("cutoff_year").y.mean()
        ax.plot(g.index, (g.values - CHANCE) / (1 - CHANCE), "o-")
        ax.axhline(0, color="grey", lw=.8)
        ax.set_xlabel("Cutoff year (StoriesLM-v2, fixed size)")
        ax.set_ylabel("Foresight skill")
        ax.set_title("Fixed-size yearly ladder")
        fig.tight_layout()
        fig.savefig(fd / "storieslm_ladder.png", dpi=160)
        plt.close(fig)
        made.append("storieslm_ladder.png")

    if res["H4_scaffolds"]:
        fig, ax = plt.subplots(figsize=(6, 4))
        ks = list(res["H4_scaffolds"])
        ax.bar(ks, [res["H4_scaffolds"][k]["gain"] for k in ks])
        ax.axhline(0, color="grey", lw=.8)
        ax.set_ylabel("Accuracy gain over direct")
        ax.set_title("Does scaffolding stretch the horizon?")
        fig.tight_layout()
        fig.savefig(fd / "scaffold_gain.png", dpi=160)
        plt.close(fig)
        made.append("scaffold_gain.png")

    T = d["temporal"]
    if not T.empty:
        fig, ax = plt.subplots(figsize=(7, 4))
        for m, g in T.groupby("model"):
            if m.startswith("storieslm") and not m.endswith(("1900", "1930", "1960")):
                continue
            g = g.copy()
            g["bin"] = (g.lead // 10) * 10 + 5
            b = g.groupby("bin").correct.mean()
            ax.plot(b.index, b.values, "o-", alpha=.7, label=m)
        ax.axvline(0, color="k", lw=.8)
        ax.axhline(0.5, color="grey", lw=.8, ls=":")
        ax.set_xlabel("Event year minus model cutoff")
        ax.set_ylabel("Temporal probe accuracy")
        ax.set_title("Leak check: knowledge should fall to 50% after the cutoff")
        ax.legend(fontsize=7)
        fig.tight_layout()
        fig.savefig(fd / "leak_temporal_probe.png", dpi=160)
        plt.close(fig)
        made.append("leak_temporal_probe.png")
    return made


def write_report(rd, B=2000, seed=0):
    rd = Path(rd)
    res, S, d = analyze(rd, B=B, seed=seed)
    res = {"author": AUTHOR, **res}
    sc = run_selfcheck(rd, res)
    res["selfcheck"] = {k: sc[k] for k in ("n_checks", "n_passed", "all_passed")}
    ad = rd / "analysis"
    ad.mkdir(exist_ok=True)
    (ad / "results.json").write_text(json.dumps(res, indent=2, default=str), encoding="utf-8")
    pd.DataFrame(res["descriptives"]).to_csv(ad / "descriptives.csv", index=False)
    if res["horizon"]:
        pd.DataFrame(res["horizon"]).T.to_csv(ad / "horizon.csv")
    figs = _figures(res, S, d, ad / "figures")

    hz_rows = [{"model": m, **v} for m, v in res["horizon"].items()]
    leak_rows = [{"model": m, **v} for m, v in res["leak_temporal"].items()]
    sc_rows = [{"scaffold": k, **v} for k, v in res["H4_scaffolds"].items()]
    run = d["run"]
    md = [
        f"# Discovery Horizon: run report",
        author_markdown(),
        "",
        f"Generated by the Discovery Horizon code (version {__version__}, code tree sha256 "
        f"`{run.get('code_tree_sha256', 'not recorded')}`).",
        f"Run `{run['run_id']}`, analysed {utcnow()}.",
        f"Preregistration lock: **{run['lock']['status']}**"
        + (f" (lock sha256 `{run['lock'].get('lock_sha256', '')[:16]}…`)" if run['lock'].get('lock_sha256') else ""),
        f"Deviations: {run.get('deviations') or 'none'}",
        f"Run kind: **{run.get('run_kind', 'unknown')}** (item split: `{run.get('split', 'all')}`, "
        f"{run.get('n_items_in_split', 'NA')} items).",
        f"Primary scorer: `{res['primary_score']}`. Item validity: {res['validity']}.",
        "", "## Can we trust this run? (self-checks recomputed from the raw files)",
        f"**{sc['n_passed']} of {sc['n_checks']} checks passed.**"
        + ("" if sc["all_passed"] else " **WARNING: at least one check failed. Read the table before any result.**"),
        _md_table([{"check": c["check"], "passed": "PASS" if c["passed"] else "FAIL", "detail": c["detail"]}
                   for c in sc["checks"]], ["check", "passed", "detail"]),
        "", "## Quality rules (applied before any confirmatory test; failing models are reported, never replaced)",
        _md_table([{"model": m, **v} for m, v in res.get("quality_rules", {}).items()],
                  ["model", "share_tied", "n_known", "known_acc", "known_chance", "gate_p", "status"])
        if res.get("quality_rules") else "_none_",
        f"\nModels left out of the confirmatory tests: {', '.join(res.get('excluded_models', [])) or 'none'}.",
        "", "## Accuracy by model and item role (direct condition)",
        _md_table(res["descriptives"], ["model", "cutoff", "params_b", "item_role", "n", "acc", "acc_lo", "acc_hi", "skill"]),
        "", "## H1: foresight above chance (one-sided binomial, Holm; the Chatterbox size ladder is its own Holm family, D22)",
        _md_table([{"model": m, "p": p, "p_holm": res["H1_p_holm"].get(m), "mde_80": res.get("H1_mde_80", {}).get(m)}
                   for m, p in res["H1_p"].items()], ["model", "p", "p_holm", "mde_80"]),
        "`mde_80` = smallest true accuracy this many items would detect with 80% power (one-sided alpha .05). "
        "A non-significant result below that accuracy is inconclusive, not evidence of no foresight.",
        "", "## H1c: foresight above the text-only guesser (co-primary; exact Poisson-binomial, Holm)",
        _md_table([{"model": m, **v} for m, v in res.get("H1c_cue_adjusted", {}).items()],
                  ["model", "n", "acc", "cue_expected_acc", "excess_over_cue", "p", "p_holm", "n_cue_hard", "acc_cue_hard"])
        if res.get("H1c_cue_adjusted") else "_cue_baselines.json missing_",
        "", "## Combined foresight rule (author's decision, 5 Nov 2026): a model shows foresight only if all four hold",
        _md_table([{"model": m, **v} for m, v in res.get("H1_combined_rule", {}).items()],
                  ["model", "H1", "H1c", "H5_same_model", "cue_hard_above_chance", "cue_hard_p", "foresight_supported"])
        if res.get("H1_combined_rule") else "_none_",
        "", "Text-only guessers on all items: " + ", ".join(
            f"{k} {v['accuracy']:.3f}" for k, v in res.get("cue_baselines", {}).items()),
        "", "## Equivalence to chance (secondary, D23): exact TOST, accuracy within 0.25 plus or minus 0.10, Holm",
        _md_table([{"model": m, **{k: v[k] for k in ("n", "acc", "ci90", "p_tost", "p_tost_holm", "equivalent_to_chance")}}
                   for m, v in res.get("equivalence_tost", {}).items()],
                  ["model", "n", "acc", "ci90", "p_tost", "p_tost_holm", "equivalent_to_chance"])
        if res.get("equivalence_tost") else "_none_",
        "`equivalent_to_chance` = yes means no meaningful foresight (within 0.10 of chance); no means the result stays as H1 reports it.",
        "", "## Discovery horizon (H50 = lead at which skill is halfway between chance and perfect; primary 95% CI = profile likelihood plo-phi, bootstrap lo-hi secondary)",
        _md_table(hz_rows, ["model", "cutoff", "params_b", "n", "skill_at_lead1", "H50", "H50_plo", "H50_phi", "H50_lo", "H50_hi",
                            "H25", "H50_defined_frac", "H50_second_optimiser", "optimisers_agree"]) if hz_rows else "_not enough foresight items_",
        "", "### Secondary: horizon with given-context items added (puzzles that mention facts newer than the cutoff)",
        _md_table([{"model": m, **v} for m, v in res.get("horizon_given_context_secondary", {}).items()],
                  ["model", "n", "n_given_context", "H50", "H50_plo", "H50_phi"])
        if res.get("horizon_given_context_secondary") else "_none_",
        "", "## H2: does foresight fall with lead time? (GEE logit, item clusters)",
        f"```\n{json.dumps(res['H2_pooled_gee'], indent=1, default=str)}\n```",
        "", "## H3: size and date",
        f"Spearman(params, H50) across the generative models: {res.get('H3_size_spearman_H50', 'NA')}",
        f"\nStoriesLM fixed-size ladder (GEE, per decade of cutoff):\n```\n{json.dumps(res.get('H3_storieslm_gee', 'NA'), indent=1, default=str)}\n```",
        f"\nH3c, size at a fixed date (Mr. Chatterbox, 1800-1899; GEE on log2 size, two-sided; models {res.get('H3c_chatterbox_models', [])}):\n```\n{json.dumps(res.get('H3c_chatterbox_size_gee', 'NA: fewer than 3 informative Chatterbox models'), indent=1, default=str)}\n```",
        "", "## H4: scaffolds vs direct (paired exact McNemar; Holm over debate and thought experiment only; cross-field is exploratory, D29)",
        _md_table(sc_rows, ["scaffold", "confirmatory", "n_pairs", "acc_direct", "acc_scaffold", "gain", "p", "p_holm", "note"]) if sc_rows else "_none_",
        f"\nCross-field vs placebo (exploratory, D29): {res.get('H4b_cross_vs_placebo', 'NA')}",
        "", "## H5: manipulation check (hindsight > foresight)",
        _md_table([{"model": m, **v} for m, v in res["H5_hindsight_vs_foresight"].items()], ["model", "hindsight", "foresight", "p"]),
        "", "## Leak checks",
        "Temporal probe: after-cutoff accuracy should be at chance (0.5).",
        _md_table(leak_rows, ["model", "pre_cutoff_acc", "post_cutoff_acc", "n_post", "p_leak", "LEAK_FLAG"]) if leak_rows else "_none_",
        f"\nMin-K% sensitivity:\n```\n{json.dumps(res['leak_mink_sensitivity'], indent=1, default=str)}\n```",
        "", "## Robustness: other scoring rules (foresight accuracy)",
        f"```\n{json.dumps(res['robustness_scorers'], indent=1, default=str)}\n```",
        "", "## Robustness: re-worded prompts (D24; foresight items, same tests as H1)",
        *([f"\n**{c}**\n\n" + _md_table([{"model": m, **v} for m, v in rows.items()],
                                          ["model", "n", "acc", "acc_direct", "pick_agreement_with_direct", "H1_p_holm", "H1_same_verdict_as_direct"])
           for c, rows in res.get("robustness_wording", {}).items()] or ["_no wording variants in this run_"]),
        "", "## Robustness: numeric precision (D24)",
        "float32 re-score of a seeded 10% of items (half-precision models up to 3.5B; agreement below 0.95 is flagged):",
        _md_table([{"model": m, **v} for m, v in res.get("precision_fp32_check", {}).items()],
                  ["model", "n", "dtype_main", "agreement", "PRECISION_FLAG"])
        if res.get("precision_fp32_check") else "_no float32 re-scores in this run_",
        "\nClose calls (top two PMI scores within 0.05 nats) and H1 without them:",
        _md_table([{"model": m, **v} for m, v in res.get("precision_margin", {}).items()],
                  ["model", "n", "share_close_calls", "acc_without_close_calls", "H1_p_without_close_calls"])
        if res.get("precision_margin") else "_none_",
        "", "## Open-ended answers (blind judges)",
        f"Judge agreement (quadratic kappa): {res.get('judge_kappa', 'NA')}",
        _md_table([{"judge": j, **v} for j, v in res.get("judge_quality", {}).items()],
                  ["judge", "share_most_common_score", "known_answer_auc", "status"])
        if res.get("judge_quality") else "_no judge quality data_",
        f"```\n{json.dumps(res.get('judge_by_model', 'NA'), indent=1, default=str)}\n```",
        "", "## Figures", *[f"![{f}](figures/{f})" for f in figs],
        "", "## Integrity",
        f"scores.csv sha256 `{sha256_file(rd / 'scores.csv')}`",
        "Every file in this run is listed in `MANIFEST.sha256`. Verify with `sha256sum -c MANIFEST.sha256` "
        "or `python -m dh verify <run_dir>`.",
    ]
    (ad / "report.md").write_text("\n".join(md), encoding="utf-8")
    write_manifest(rd)
    return ad / "report.md"
