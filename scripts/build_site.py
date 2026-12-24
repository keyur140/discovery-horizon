# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Build the public live page (GitHub Pages): the hypothesis ledger, run progress,
exploratory pilot charts and the lock fingerprints.

    python scripts/build_site.py [OUT_DIR]          # default _site

When the confirmatory results exist it also builds results.html (scripts/build_results.py).

Reads only files in the repository (standard library only, so CI needs no installs):
  prereg/lock.json                      lock fingerprints
  kaggle/study1/status.json             progress of the confirmatory run
  runs/study1/analysis/results.json     confirmatory results (when the run is done)
  docs/figures/*.png                    pilot charts (exploratory, practice items)
Until results.json exists every confirmatory row shows "Sealed". Verdicts are read
from results.json by the preregistered rules (prereg 5.1b, 5.2); nothing is judged by hand.
"""
import hashlib
import html
import json
import math
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from dh.authorship import AUTHOR  # noqa: E402

REPO = "https://github.com/keyur140/discovery-horizon"
OSF = "https://osf.io/aevj8/"
DOI = "10.17605/OSF.IO/AEVJ8"
ALPHA = 0.05
# How H5 gates the rest (author decision D42, 19 Dec 2026): "floor" = if no informative model passes
# H5, every other hypothesis is inconclusive; "majority" = fewer than half pass -> inconclusive; "none".
H5_GATE = "floor"
E = html.escape

# Preregistered hypotheses (prereg/PREREGISTRATION.md 1.3 and 5.2), in plain words.
HYP = [
    ("H5", "Manipulation check", "Models do better on discoveries they have already read about (hindsight) than on ones after their cutoff (foresight).",
     "One-sided Fisher exact test, per model", "gate"),
    ("H1", "Foresight exists", "At least one frozen model picks the real next discovery more often than chance (25%), beyond surface cues, and passes all four parts of the combined rule.",
     "Exact binomial + cue-adjusted Poisson-binomial (H1c), Holm; combined rule", "confirmatory"),
    ("H2", "Foresight fades with distance", "The further away a discovery is (lead time), the less likely the model is to pick it.",
     "GEE logistic: correct ~ lead + model, two-sided", "confirmatory"),
    ("H3a", "Bigger models see further", "Horizon H50 rises with size: TimeCapsule 1.2B < TypewriterLM 7B < talkie 13B.",
     "Spearman correlation of H50 with size (3 points)", "descriptive"),
    ("H3b", "Date effect at a fixed size", "On the StoriesLM ladder (same size, one model per year 1900 to 1958), does the cutoff year change foresight? No direction predicted.",
     "GEE logistic: correct ~ cutoff decade + lead, two-sided", "confirmatory"),
    ("H3c", "Size effect at a fixed date", "On the Mr. Chatterbox ladder (all frozen at 1899, 345M to 2.7B), does size change foresight? No direction predicted.",
     "GEE logistic: correct ~ log2(size) + lead, two-sided", "confirmatory"),
    ("H4a", "Self-debate helps", "Letting the model argue with itself before answering raises foresight accuracy.",
     "Paired exact McNemar, one-sided, Holm over H4a/H4b", "confirmatory"),
    ("H4b", "Thought experiment helps", "Letting the model run a short thought experiment first raises foresight accuracy.",
     "Paired exact McNemar, one-sided, Holm over H4a/H4b", "confirmatory"),
    ("H4c", "Cross-field fact helps", "Giving the model a fact from another field raises accuracy (very few items carry one).",
     "Paired exact McNemar, one-sided", "exploratory"),
    ("H4d", "Cross-field beats placebo", "The cross-field fact helps more than an unrelated placebo fact.",
     "Paired exact McNemar, one-sided", "exploratory"),
]

CHIP = {  # label -> css class
    "Sealed": "sealed", "Supported": "yes", "Not supported": "no", "Inconclusive": "maybe",
    "Not testable": "na", "Descriptive": "desc", "Effect found": "yes", "No effect detected": "no",
    "Running": "run", "Resuming": "maybe", "Checking": "maybe", "Done": "yes", "Queued": "sealed", "Failed": "bad",
}


def _num(x):
    try:
        x = float(x)
        return None if math.isnan(x) else x
    except (TypeError, ValueError):
        return None


def sig(p):
    p = _num(p)
    return p is not None and p < ALPHA


def fmt_p(p):
    p = _num(p)
    if p is None:
        return "n/a"
    return "p < .001" if p < 0.001 else f"p = {p:.3f}".replace("0.", ".", 1)


def verdicts(res):
    """Preregistered verdict per hypothesis from runs/study1/analysis/results.json."""
    if not res:
        return {h[0]: ("Sealed", "Not yet run. Results appear here after the confirmatory run.") for h in HYP}
    v = {}
    excluded = set(res.get("excluded_models") or [])
    h5 = res.get("H5_hindsight_vs_foresight") or {}
    inf5 = {m: r for m, r in h5.items() if m not in excluded}
    n5 = sum(sig(r.get("p")) for r in inf5.values())
    v["H5"] = ("Supported" if n5 else "Not supported",
               f"Hindsight beat foresight (p < .05) for {n5} of {len(inf5)} informative models.")
    comb = res.get("H1_combined_rule") or {}
    yes = [m for m, r in comb.items() if r.get("foresight_supported")]
    if yes:
        v["H1"] = ("Supported", "Combined foresight rule met by: " + ", ".join(yes) + ".")
    else:
        h1 = res.get("H1_p_holm") or {}
        above = [m for m, p in h1.items() if sig(p)]
        tost = res.get("equivalence_tost") or {}
        eq = [m for m, r in tost.items() if r.get("equivalent_to_chance")]
        txt = "No model met the combined rule."
        if above:
            txt += f" Above chance on H1 alone (not beyond cues or H5): {', '.join(above)}."
        if eq:
            txt += f" Equivalent to chance (TOST): {len(eq)} models."
        v["H1"] = ("Not supported" if eq or not above else "Inconclusive", txt)
    g = res.get("H2_pooled_gee") or {}
    b, p = _num((g.get("params") or {}).get("lead")), _num((g.get("pvalues") or {}).get("lead"))
    if b is None or p is None:
        v["H2"] = ("Not testable", "Not enough informative data for the model.")
    else:
        v["H2"] = ("Supported" if (b < 0 and p < ALPHA) else "Not supported",
                   f"Lead coefficient {b:+.3f} per year, {fmt_p(p)}.")
    rho = _num(res.get("H3_size_spearman_H50"))
    v["H3a"] = ("Descriptive", "Spearman rho = " + (f"{rho:+.2f}" if rho is not None else "n/a (H50 not defined)") + ", reported descriptively.")
    for key, gkey, coef, name in (("H3b", "H3_storieslm_gee", "cutoff_c", "cutoff decade"),
                                  ("H3c", "H3c_chatterbox_size_gee", "log2_params", "log2 size")):
        g = res.get(gkey)
        if not isinstance(g, dict):
            v[key] = ("Not testable", str(g or "No informative models."))
            continue
        b, p = _num(g["params"].get(coef)), _num(g["pvalues"].get(coef))
        v[key] = (("Effect found" if p is not None and p < ALPHA else "No effect detected"),
                  f"{name} coefficient {b:+.3f}, {fmt_p(p)}, n = {g.get('n')}." if b is not None else "n/a")
    sc = res.get("H4_scaffolds") or {}
    for key, cond in (("H4a", "debate"), ("H4b", "thought_experiment"), ("H4c", "cross_field")):
        r = sc.get(cond)
        if not r:
            v[key] = ("Not testable", "No data.")
            continue
        disc = (r.get("scaffold_only_correct") or 0) + (r.get("direct_only_correct") or 0)
        if not disc:
            v[key] = ("Not testable", f"No discordant pairs (n = {r.get('n_pairs')}).")
            continue
        p = _num(r.get("p_holm", r.get("p")))
        gain = _num(r.get("gain")) or 0
        v[key] = ("Supported" if p is not None and p < ALPHA else "Not supported",
                  f"Gain {gain*100:+.1f} points over direct on {r.get('n_pairs')} pairs, {fmt_p(p)}.")
    r = res.get("H4b_cross_vs_placebo")  # H4d (exploratory): cross-field vs placebo fact
    if r:
        p = _num(r.get("p"))
        gain = (_num(r.get("acc_cross")) or 0) - (_num(r.get("acc_placebo")) or 0)
        v["H4d"] = ("Supported" if p is not None and p < ALPHA else "Not supported",
                    f"Cross-field minus placebo {gain*100:+.1f} points on {r.get('n_pairs')} pairs, {fmt_p(p)}.")
    else:
        v["H4d"] = ("Not testable", "No paired cross-field and placebo answers.")
    gate_fail = (H5_GATE == "floor" and n5 == 0) or (H5_GATE == "majority" and n5 < len(inf5) / 2)
    if gate_fail:
        for k in v:
            if k != "H5" and v[k][0] not in ("Not testable", "Descriptive"):
                v[k] = ("Inconclusive", f"H5 manipulation check failed, so by prereg 1.3 this is inconclusive. As tested: {v[k][0].lower()}; {v[k][1]}")
    return v


FIELD_NAME = {"physics": "Physics", "chemistry": "Chemistry", "medicine_biology": "Medicine & biology",
              "invention_engineering": "Inventions & engineering"}
FIELD_COL = {"physics": "#0072B2", "chemistry": "#6C5CE7", "medicine_biology": "#a8527f", "invention_engineering": "#00897b"}


def benchmark_section():
    """Facts about the benchmark, all computed here from the data files (stdlib only)."""
    from collections import Counter
    items = [json.loads(l) for l in (ROOT / "benchmark" / "items.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    split = json.loads((ROOT / "benchmark" / "split.json").read_text())
    practice = set(split["practice_ids"])
    locked = [i for i in items if i["id"] not in practice]
    cues = json.loads((ROOT / "benchmark" / "cue_baselines.json").read_text())
    n_probes = sum(1 for l in (ROOT / "benchmark" / "temporal_probes.jsonl").read_text().splitlines() if l.strip())
    n_lex = sum(1 for l in (ROOT / "benchmark" / "anachronism_lexicon.csv").read_text().splitlines()[1:] if l.strip())
    rounds = len(list((ROOT / "benchmark").glob("screen_round*_items.jsonl"))) + 1
    audit = (ROOT / "benchmark" / "audit_log.csv").read_text().splitlines()[1:]
    best_guesser = max(v["accuracy"] for v in cues["baselines"].values())
    fields = Counter(i["field"] for i in items)
    decades = Counter(i["discovery_year"] // 10 * 10 for i in items)
    years = [i["discovery_year"] for i in items]

    def role(it, cut):
        if it["discovery_year"] <= cut:
            return "hindsight"
        return "foresight" if it["context_year"] <= cut else "excluded"
    cuts = [("TimeCapsule", 1875), ("Mr. Chatterbox", 1899), ("TypewriterLM", 1913), ("talkie", 1930)]
    fore = [(n, c, sum(1 for it in locked if role(it, c) == "foresight")) for n, c in cuts]

    tiles = [(f"{len(items):,}", "questions about real discoveries"), (f"{len(locked)}", "locked for the confirmatory test"),
             (f"{len(items) - len(locked)}", "practice questions (pilot only)"), (f"{min(years)}–{max(years)}", "years of the discoveries"),
             ("4", "options each, one really happened"), (f"{rounds}", "screening rounds with modern models"),
             (f"{n_probes}", "dated leak probes"), (f"{n_lex}", "anachronism words banned from puzzles"),
             (f"{best_guesser*100:.1f}%", "best text-only guesser (chance 25%)"), (f"{len(audit)}", "questions in the audit sample")]
    tile_html = "".join(f'<div class="tile"><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in tiles)
    mx = max(fields.values())
    fbars = "".join(f'<div class="hb"><span class="hl">{E(FIELD_NAME.get(f, f))}</span><span class="ht"><i style="width:{100*n/mx:.0f}%;background:{FIELD_COL.get(f, "#6C5CE7")}"></i></span><span class="hn">{n}</span></div>'
                    for f, n in fields.most_common())
    mx = max(decades.values())
    dbars = "".join(f'<div class="vb"><i style="height:{100*n/mx:.0f}%"></i><span>{n}</span><em>{d}s</em></div>' for d, n in sorted(decades.items()))
    mxf = max(n for _, _, n in fore)
    fore_html = "".join(f'<div class="hb"><span class="hl">{E(n)} ({c})</span><span class="ht"><i style="width:{100*k/mxf:.0f}%;background:#6C5CE7"></i></span><span class="hn">{k}</span></div>' for n, c, k in fore)
    ex = next((i for i in items if i["id"] in practice and i["field"] == "physics"), None) or next(i for i in items if i["id"] in practice)
    import random
    opts = [ex["options"]["correct"]] + ex["options"]["distractors"]
    random.Random(ex["id"]).shuffle(opts)
    letters = "ABCD"
    right = letters[opts.index(ex["options"]["correct"])]
    ex_html = (f'<div class="example"><div class="exhead">Example (a practice question, never scored) · {E(FIELD_NAME.get(ex["field"], ex["field"]))} · '
               f'puzzle as known in {ex["context_year"]}</div><p>{E(ex["puzzle"])}</p><p><b>{E(ex["question"])}</b></p><ol type="A">'
               + "".join(f"<li>{E(o)}</li>" for o in opts)
               + f'</ol><details><summary>Show what really happened</summary><p><b>{right}.</b> {E(ex["answer_statement"])} '
                 f'<a href="{E(ex.get("source", ""))}">source</a></p></details></div>')
    return f"""<section class="card"><h2>The benchmark <small>every number computed from the data files</small></h2>
<p>Each question describes a real scientific puzzle as it stood just before it was solved, written in the language of its time, with no hint of the answer. A frozen model must pick the step that really came next.</p>
<div class="tiles">{tile_html}</div>
<div class="two"><div><h3>By field</h3>{fbars}</div><div><h3>Foresight questions per model (locked)</h3>{fore_html}
<p class="jobmeta">Questions whose discovery came after the model's cutoff, with a puzzle using only facts known by then.</p></div></div>
<h3>By decade of the discovery</h3><div class="vbars">{dbars}</div>
{ex_html}
<p><a class="btn" href="{REPO}/blob/main/benchmark/items.jsonl">All {len(items):,} questions</a><a class="btn alt" href="{REPO}/blob/main/benchmark/DATACARD.md">Data card</a><a class="btn pink" href="{REPO}/blob/main/benchmark/AUTHORING.md">How they were written</a><a class="btn alt" href="{REPO}/blob/main/docs/PREREG_AUDIT.md">Audit (96/96)</a></p></section>"""


MODELS = [  # (name, cutoff, size, role) for the ladder graphic; mirrors config/models.yaml
    ("TimeCapsule London", "1875", "1.2B", "ladder"),
    ("Mr. Chatterbox ×4", "1899", "0.35–2.7B", "size ladder (H3c)"),
    ("StoriesLM-v2 ×59", "1900–1958", "0.1B", "year ladder (H3b)"),
    ("TypewriterLM base + SFT", "1913", "7B", "ladder"),
    ("talkie-1930", "1930", "13B", "ladder"),
    ("talkie-web", "modern", "13B", "matched control"),
    ("OLMo-2 / Qwen2.5", "modern", "7B", "controls (item check)"),
    ("Qwen2.5 / OLMo-2 Instruct", "modern", "7B", "blind judges"),
]


def page(out):
    lock = json.loads((ROOT / "prereg" / "lock.json").read_text())
    lock_sha = hashlib.sha256(json.dumps(lock, sort_keys=True).encode()).hexdigest()
    try:
        from dh.hashing import sha256_json
        lock_sha = sha256_json(lock)
    except Exception:
        pass
    # status.live.json is the autopilot's own copy (branch study1-status); the newer file wins
    st = [ROOT / "kaggle" / "study1" / n for n in ("status.json", "status.live.json")]
    status = max((json.loads(p.read_text()) for p in st if p.exists()), key=lambda s: s.get("updated_utc", ""), default={})
    res_p = ROOT / "runs" / "study1" / "analysis" / "results.json"
    res = json.loads(res_p.read_text()) if res_p.exists() else None
    ver = verdicts(res)
    built = datetime.now(timezone.utc).strftime("%d %b %Y, %H:%M UTC")

    # --- progress ---
    jobs = status.get("jobs", [])
    STEPS = ("finish", "repack-check")
    n_models = sum(len([m for m in j.get("models", []) if m not in STEPS]) for j in jobs) or 70
    done = sum(sum(1 for m in j.get("models", []) if m in j.get("models_done", []) and m not in STEPS) for j in jobs)
    rows_done = sum(sum((j.get("rows") or {}).values()) for j in jobs)
    rows_exp = sum(sum((j.get("rows_expected") or {}).values()) for j in jobs)
    # The 12 StoriesLM CPU jobs are shown as one card, so the page stays short on a phone.
    cpu = [j for j in jobs if j.get("hw") == "CPU"]
    if cpu:
        order = ["Failed", "Running", "Checking", "Resuming", "Queued", "Done"]
        st = next((s for s in order if any(j.get("state") == s for j in cpu)), "Queued")
        if st == "Queued" and any(j.get("state") == "Done" for j in cpu):
            st = "Running"
        merged = {"label": "StoriesLM year ladder 1900–1958", "hw": f"CPU, {len(cpu)} parallel jobs", "state": st,
                  "models": sum((j["models"] for j in cpu), []), "models_done": sum((j.get("models_done", []) for j in cpu), []),
                  "rows": {k: v for j in cpu for k, v in (j.get("rows") or {}).items()},
                  "rows_expected": {k: v for j in cpu for k, v in (j.get("rows_expected") or {}).items()}}
        jobs = [j for j in jobs if j.get("hw") != "CPU"]
        jobs.insert(len(jobs) - 1 if jobs and jobs[-1]["models"] == ["finish"] else len(jobs), merged)
    pct = 100 * rows_done / rows_exp if rows_exp else 100 * done / max(n_models, 1)
    phase = "Results published" if res else ("Confirmatory run in progress" if status.get("started") else "Frozen, run not started")
    job_rows = []
    for j in jobs:
        md = len(j.get("models_done", []))
        tot = len(j.get("models", [])) or 1
        rd, rx = sum((j.get("rows") or {}).values()), sum((j.get("rows_expected") or {}).values())
        frac = rd / rx if rx else md / tot
        state = j.get("state", "Queued")
        job_rows.append(
            f'<div class="job"><div class="jobhead"><span class="jobname">{E(j["label"])}</span>'
            f'<span class="chip {CHIP.get(state, "sealed")}">{E(state)}</span></div>'
            f'<div class="bar"><span style="width:{100*frac:.0f}%"></span></div>'
            + (f'<div class="jobmeta">{md} of {tot} models · {rd:,} of {rx:,} answers · {E(j.get("hw", ""))}</div></div>'
               if j["models"] not in (["finish"], ["repack-check"])
               else f'<div class="jobmeta">{"after all models" if j["models"] == ["finish"] else "before talkie writes any text"} · {E(j.get("hw", ""))}</div></div>'))

    # --- ledger ---
    rows = []
    for hid, title, pred, test, kind in HYP:
        lab, note = ver[hid]
        kind_tag = {"confirmatory": "Confirmatory", "descriptive": "Descriptive", "exploratory": "Exploratory",
                    "gate": "Gate for all results"}[kind]
        rows.append(
            f'<article class="hyp {kind}"><div class="hid">{hid}</div><div class="hbody">'
            f'<h3>{E(title)} <span class="kind">{kind_tag}</span></h3><p>{E(pred)}</p>'
            f'<p class="test">Test: {E(test)}</p></div><div class="hres"><span class="chip {CHIP.get(lab, "sealed")}">'
            f'{"🔒 " if lab == "Sealed" else ""}{E(lab)}</span><p class="note">{E(note)}</p></div></article>')

    # --- fingerprints ---
    fp = [("Lock file (whole)", lock_sha)] + [(k.replace("_sha256", "").replace("_", " "), v) for k, v in lock.items()
                                              if k.endswith("_sha256") and v]
    fp_rows = "".join(f'<tr><td>{E(k)}</td><td><code>{E(v)}</code></td></tr>' for k, v in fp)

    # --- pilot charts ---
    figs = [("pilot_foresight.png", "Pilot foresight accuracy by model (100 practice items)"),
            ("pilot_storieslm_ladder.png", "Pilot: the StoriesLM year ladder"),
            ("cue_baselines.png", "How far text-only guessers get (the bar to beat)"),
            ("benchmark_by_decade.png", "The 1012 benchmark questions by decade and field"),
            ("screening_rounds.png", "Nine screening rounds with modern models")]
    (out / "img").mkdir(parents=True, exist_ok=True)
    fig_html = []
    for f, cap in figs:
        src = ROOT / "docs" / "figures" / f
        if src.exists():
            shutil.copy(src, out / "img" / f)
            fig_html.append(f'<figure><img src="img/{f}" alt="{E(cap)}" loading="lazy"><figcaption>{E(cap)}</figcaption></figure>')

    ladder = "".join(f'<li><b>{E(a)}</b><span>{E(b)}</span><span>{E(c)}</span><em>{E(d)}</em></li>' for a, b, c, d in MODELS)
    aff = " · ".join(AUTHOR["affiliations"])
    results_link = '<a class="btn" href="results.html">See the results</a>' if res else ""

    doc = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Discovery Horizon · live ledger</title>
<meta name="description" content="How many years ahead can a time-frozen language model see? Preregistered study, live hypothesis ledger.">
<meta name="author" content="{E(AUTHOR['name'])}">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>🔭</text></svg>">
<style>
:root{{--bg:#f7f8fc;--card:#fff;--ink:#1b1f3b;--mute:#5b6078;--line:#e3e6f0;--blue:#0072B2;--violet:#6C5CE7;--pink:#CC79A7;
--green:#0f8a5f;--amber:#b86e00;--slate:#5b6078;--red:#c0392b;--teal:#00897b}}
@media (prefers-color-scheme:dark){{:root{{--bg:#0f1226;--card:#181c36;--ink:#eef0ff;--mute:#a6abc9;--line:#2a2f52;
--green:#3ddc97;--amber:#ffb347;--slate:#a6abc9;--red:#ff6b6b;--teal:#4dd0c1;--blue:#56b4e9;--violet:#a29bfe}}}}
*{{box-sizing:border-box}}body{{margin:0;font:16px/1.55 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:var(--bg);color:var(--ink)}}
a{{color:var(--blue)}}
.hero{{background:linear-gradient(135deg,#0072B2 0%,#6C5CE7 55%,#CC79A7 100%);color:#fff;padding:42px 18px 56px}}
.wrap{{max-width:980px;margin:0 auto;padding:0 16px}}
.lab{{font-size:13px;letter-spacing:.12em;text-transform:uppercase;opacity:.9}}
.hero h1{{font-size:clamp(28px,6vw,46px);line-height:1.1;margin:.3em 0 .2em}}
.hero p.q{{font-size:clamp(17px,3.5vw,22px);margin:0 0 18px;opacity:.95}}
.pills{{display:flex;flex-wrap:wrap;gap:8px}}.pill{{background:rgba(255,255,255,.18);border:1px solid rgba(255,255,255,.35);color:#fff;
padding:6px 12px;border-radius:999px;font-size:14px;text-decoration:none}}
.status{{margin-top:-30px}}
.card{{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:20px;box-shadow:0 6px 24px rgba(20,24,60,.06);margin-bottom:22px}}
h2{{font-size:24px;margin:6px 0 10px}}h2 small{{font-size:14px;color:var(--mute);font-weight:500}}
.big{{display:flex;align-items:center;gap:16px;flex-wrap:wrap}}.big .pct{{font-size:44px;font-weight:800;background:linear-gradient(90deg,#0072B2,#6C5CE7,#CC79A7);
-webkit-background-clip:text;background-clip:text;color:transparent}}
.bar{{height:12px;border-radius:99px;background:var(--line);overflow:hidden;margin:6px 0}}.bar span{{display:block;height:100%;
background:linear-gradient(90deg,#0072B2,#6C5CE7,#CC79A7)}}
.jobs{{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:12px;margin-top:12px}}
.job{{border:1px solid var(--line);border-radius:12px;padding:10px 12px}}.jobhead{{display:flex;justify-content:space-between;gap:8px;align-items:center}}
.jobname{{font-weight:600;font-size:14px}}.jobmeta{{font-size:12px;color:var(--mute)}}
.explain{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px}}
.explain div{{border-radius:14px;padding:16px;color:#fff}}.explain div:nth-child(1){{background:#0072B2}}.explain div:nth-child(2){{background:#6C5CE7}}
.explain div:nth-child(3){{background:#a8527f}}.explain h3{{margin:.1em 0 .3em;font-size:18px}}.explain p{{margin:0}}
.hyp{{display:grid;grid-template-columns:64px 1fr;gap:4px 14px;border-left:6px solid var(--violet);border-radius:12px;padding:14px;margin:12px 0;
background:var(--card);border-top:1px solid var(--line);border-right:1px solid var(--line);border-bottom:1px solid var(--line)}}
.hyp.gate{{border-left-color:var(--blue)}}.hyp.descriptive{{border-left-color:var(--pink)}}.hyp.exploratory{{border-left-color:var(--teal)}}
.hid{{font-size:22px;font-weight:800;color:var(--violet)}}.hyp.gate .hid{{color:var(--blue)}}.hyp.exploratory .hid{{color:var(--teal)}}.hyp.descriptive .hid{{color:var(--pink)}}
.hyp h3{{margin:0;font-size:18px}}.hyp p{{margin:.3em 0}}.test{{font-size:13px;color:var(--mute)}}
.hres{{grid-column:2}}.note{{font-size:14px;color:var(--mute)}}
.kind{{font-size:12px;font-weight:600;color:var(--mute);border:1px solid var(--line);border-radius:99px;padding:1px 8px;margin-left:4px;white-space:nowrap}}
.chip{{display:inline-block;font-size:13px;font-weight:700;padding:3px 11px;border-radius:99px;color:#fff;white-space:nowrap}}
.chip.sealed{{background:#6C5CE7}}.chip.yes{{background:var(--green)}}.chip.no{{background:var(--slate)}}.chip.maybe{{background:var(--amber)}}
.chip.na{{background:#8d93ad}}.chip.desc{{background:var(--pink)}}.chip.run{{background:var(--blue)}}.chip.bad{{background:var(--red)}}
.warn{{background:#fff4e0;color:#6b4300;border:1px solid #ffd59a;border-radius:12px;padding:10px 14px;font-weight:600}}
@media (prefers-color-scheme:dark){{.warn{{background:#3a2b10;color:#ffd59a;border-color:#6b4c12}}}}
.figs{{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:14px}}figure{{margin:0;background:#fff;border:1px solid var(--line);border-radius:12px;padding:8px}}
figure img{{width:100%;height:auto;display:block;border-radius:8px}}figcaption{{font-size:13px;color:#444;padding:6px 4px 2px}}
ul.ladder{{list-style:none;padding:0;margin:0}}ul.ladder li{{display:grid;grid-template-columns:1.6fr .9fr .8fr 1.2fr;gap:8px;padding:9px 0;border-bottom:1px solid var(--line);font-size:14px}}
ul.ladder em{{color:var(--mute);font-style:normal}}
table{{width:100%;border-collapse:collapse;font-size:13px}}td{{padding:7px 6px;border-bottom:1px solid var(--line);vertical-align:top}}
pre{{overflow-x:auto;white-space:pre-wrap;word-break:break-all;background:var(--bg);border:1px solid var(--line);border-radius:10px;padding:10px}}
td:first-child{{white-space:nowrap;color:var(--mute);text-transform:capitalize}}code{{word-break:break-all;font-size:12px}}
.btn{{display:inline-block;background:var(--violet);color:#fff;padding:9px 16px;border-radius:10px;text-decoration:none;font-weight:600;margin:4px 6px 4px 0}}
.btn.alt{{background:var(--blue)}}.btn.pink{{background:#a8527f}}
.tiles{{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px;margin:12px 0 18px}}
.tile{{border-radius:14px;padding:12px;background:linear-gradient(135deg,rgba(0,114,178,.10),rgba(108,92,231,.12),rgba(204,121,167,.12));border:1px solid var(--line)}}
.tile b{{display:block;font-size:26px;line-height:1.1;color:var(--violet)}}.tile span{{font-size:13px;color:var(--mute)}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:20px}}h3{{font-size:17px;margin:14px 0 8px}}
.hb{{display:grid;grid-template-columns:42% 1fr 42px;gap:8px;align-items:center;font-size:14px;margin:5px 0}}.ht{{background:var(--line);border-radius:99px;height:12px;overflow:hidden}}
.ht i{{display:block;height:100%;border-radius:99px}}.hn{{text-align:right;font-weight:700}}
.vbars{{display:flex;gap:6px;align-items:flex-end;height:150px;padding-top:18px}}.vb{{flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;height:100%;position:relative}}
.vb i{{display:block;width:100%;border-radius:8px 8px 0 0;background:linear-gradient(180deg,#CC79A7,#6C5CE7,#0072B2)}}.vb span{{font-size:11px;font-weight:700}}.vb em{{font-size:11px;color:var(--mute);font-style:normal}}
.example{{border:2px dashed var(--violet);border-radius:14px;padding:14px;margin:16px 0}}.exhead{{font-size:12px;color:var(--mute);text-transform:uppercase;letter-spacing:.06em}}
.example ol{{padding-left:22px}}.example li{{margin:6px 0}}details summary{{cursor:pointer;font-weight:700;color:var(--violet)}}
@media (max-width:560px){{.two{{grid-template-columns:1fr}}}}
footer{{font-size:13px;color:var(--mute);padding:24px 0 40px}}
@media (max-width:560px){{.hyp{{grid-template-columns:1fr}}.hres{{grid-column:1}}ul.ladder li{{grid-template-columns:1fr 1fr}}}}
</style></head><body>
<header class="hero"><div class="wrap">
<div class="lab">A KP26 Research Lab project · preregistered on OSF</div>
<h1>🔭 The Discovery Horizon</h1>
<p class="q">How many years ahead can a language model see, if it has read nothing after a fixed date?</p>
<div class="pills"><a class="pill" href="{OSF}">OSF preregistration aevj8</a><a class="pill" href="https://doi.org/{DOI}">DOI {DOI}</a>
<a class="pill" href="{REPO}">Code &amp; data on GitHub</a><span class="pill">{E(phase)}</span></div>
</div></header>
<main class="wrap">
<section class="card status"><h2>Live run progress <small>updated {E(status.get('updated', built))}</small></h2>
<div class="big"><span class="pct">{pct:.0f}%</span><div style="flex:1;min-width:200px"><div class="bar"><span style="width:{pct:.1f}%"></span></div>
<div class="jobmeta">{rows_done:,} of {rows_exp:,} answers saved · {done} of {n_models} models complete on the 806 locked questions · free Kaggle GPUs and CPUs · resumes after every 12-hour session</div></div></div>
<div class="jobs">{''.join(job_rows)}</div>{results_link}</section>

<section class="card"><h2>The idea in one minute</h2><div class="explain">
<div><h3>1 · Freeze</h3><p>Use language models trained only on text written before a date: 1875, 1899, 1913, 1930, and every year from 1900 to 1958.</p></div>
<div><h3>2 · Ask</h3><p>Show each model a real scientific puzzle as it stood before the answer was found, with four possible next steps. Only one really happened.</p></div>
<div><h3>3 · Measure</h3><p>Count how often it picks the real discovery, and how fast that fades with the years to the discovery: its <b>discovery horizon</b>.</p></div>
</div></section>

{benchmark_section()}

<section class="card"><h2>Hypothesis ledger <small>written and registered before any locked question was scored</small></h2>
<p>Every prediction below was fixed in the <a href="{OSF}">OSF preregistration</a> on 28 Nov 2026. The result column stays <b>sealed</b> until the confirmatory run ends, then fills in automatically from the analysis file by the registered rules.</p>
{''.join(rows)}</section>

<section class="card"><h2>The model ladder</h2><ul class="ladder"><li><b>Model</b><span><b>Frozen at</b></span><span><b>Size</b></span><em><b>Role</b></em></li>{ladder}</ul></section>

<section class="card"><h2>Pilot charts <small>exploratory</small></h2>
<p class="warn">⚠️ Exploratory only. These come from the pilot on 100 practice questions, which are kept apart from the 806 locked ones. They tested the machinery, not the hypotheses.</p>
<div class="figs">{''.join(fig_html)}</div></section>

<section class="card"><h2>Lock fingerprints <small>SHA-256</small></h2>
<p>These hashes were registered on OSF. If any question, setting or line of code changed, its hash would change and the run would refuse to start. Check them yourself:</p>
<pre><code>git clone {REPO} &amp;&amp; cd discovery-horizon &amp;&amp; sha256sum benchmark/items.jsonl prereg/PREREGISTRATION.md</code></pre>
<table>{fp_rows}</table>
<p class="jobmeta">Frozen at {E(lock.get('frozen_at', ''))}.</p></section>

<section class="card"><h2>Read more</h2>
<a class="btn" href="{REPO}/blob/main/prereg/PREREGISTRATION.md">Preregistration</a>
<a class="btn alt" href="{REPO}/blob/main/docs/PILOT_RESULTS.md">Pilot results</a>
<a class="btn pink" href="{REPO}/blob/main/docs/IMPACT.md">Why it matters</a>
<a class="btn alt" href="{REPO}/blob/main/REPRODUCE.md">Reproduce it</a>
<a class="btn" href="{REPO}/wiki">Wiki</a></section>
</main>
<footer class="wrap"><b>{E(AUTHOR['name'])}</b> · <a href="{AUTHOR['orcid']}">ORCID</a> · {E(aff)}<br>
{E(AUTHOR['note'])} Built with help from Claude (Anthropic), an AI assistant; every research decision is the author's.<br>
Code MIT · benchmark and docs CC BY 4.0 · page built {E(built)}</footer>
</body></html>"""
    (out / "index.html").write_text(doc, encoding="utf-8")
    (out / ".nojekyll").write_text("")
    return out / "index.html"


if __name__ == "__main__":
    out = Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "_site")
    out.mkdir(parents=True, exist_ok=True)
    print(page(out))
    if (ROOT / "runs" / "study1" / "analysis" / "results.json").exists():
        from build_results import build
        print(build(ROOT / "runs" / "study1", out / "results.html"))
