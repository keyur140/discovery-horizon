# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Build the results page for everyone: plain words, colour, charts, one drawing to scale.

    python scripts/build_results.py [RUN_DIR] [OUT.html]     # default runs/study1 _site/results.html

Written and tested on pilot data in December 2026, before any answer of the confirmatory run
was opened. Every number is read from the run (analysis/results.json, scores.csv). Every
sentence that depends on a result was written in advance, one version per possible outcome,
and is picked by the registered verdict (scripts/build_site.py, verdicts()). Nothing is
worded after seeing the results. Standard library only.
"""
import csv
import hashlib
import json
import math
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "src")]
from build_site import AUTHOR, CHIP, DOI, E, FIELD_COL, FIELD_NAME, HYP, OSF, REPO, fmt_p, sig, verdicts  # noqa: E402

CHANCE = 0.25
NAMES = {"talkie-1930-13b-base": "talkie 1930", "typewriter-1913-7b-base": "TypewriterLM 1913",
         "typewriter-1913-7b-sft": "TypewriterLM 1913 (chat)", "timecapsule-1875-1.2b": "TimeCapsule 1875",
         "chatterbox-1899-345m": "Mr. Chatterbox 1899 (0.3B)", "chatterbox-1899-500m": "Mr. Chatterbox 1899 (0.5B)",
         "chatterbox-1899-1.2b": "Mr. Chatterbox 1899 (1.2B)", "chatterbox-1899-2.7b": "Mr. Chatterbox 1899 (2.7B)",
         "talkie-web-13b-base": "talkie web", "olmo2-7b-modern": "OLMo 2", "qwen2.5-7b-modern": "Qwen 2.5"}

# ---------- text fixed in advance, one version per outcome ----------
HEADLINE = {
    "gate": ("The test could not answer the question",
             "No frozen model did better on the past than on the future. So the questions did not measure what the models "
             "know, and nothing below can be read as evidence for or against foresight."),
    "Supported": ("Yes: some frozen models saw discoveries coming",
                  "{yes} of {all} frozen models picked the real next discovery more often than guessing allows, more often "
                  "than clues in the wording explain, and passed every extra check."),
    "Not supported": ("No: the frozen models did not see discoveries coming",
                      "None of the {all} frozen models passed the full test for foresight."),
    "Inconclusive": ("Not proven",
                     "Some frozen models beat blind guessing, but clues in the wording or a failed check could explain it. "
                     "That is not enough to claim foresight."),
}
MEANING = {
    "gate": [("🤖", "For AI", "No claim about foresight can be made from this run."),
             ("🔬", "For science", "The questions need to be rebuilt so that knowledge of the past shows up first.")],
    "Supported": [
        ("🤖", "For AI", "A model can sometimes rank a discovery it never read about above believable rivals. Part of the "
                         "next step was already readable in the text of its time."),
        ("🛡️", "For AI safety", "Tests of modern models should expect some inference beyond the training data, and measure "
                                "how far it goes."),
        ("🔬", "For science", "The discoveries that were seen coming are the ones to study next: they were close to ideas "
                              "that people had already written down.")],
    "Not supported": [
        ("🤖", "For AI", "Models of this size did not anticipate discoveries from text alone. When an AI seems to discover "
                         "something, the first question should be whether it had already read the answer."),
        ("🛡️", "For AI safety", "There is no sign here that models this small see past their training data. Larger models "
                                "need their own test, and these questions can be used for it."),
        ("🔬", "For science", "This does not show that the discoveries were impossible to foresee. It shows that these "
                              "models could not pick them out from the text they had read.")],
    "Inconclusive": [
        ("🤖", "For AI", "The signal is too weak or too mixed to claim foresight, or to rule it out."),
        ("🛡️", "For AI safety", "Larger frozen models and more questions are needed before anyone builds on this."),
        ("🔬", "For science", "The single questions below are leads for a new test, not findings.")],
}
NEXT = [("🚀", "What comes next", "The questions, the code and every answer are open. Anyone can give the same test to a new frozen "
                                  "model and place it on the same scale.")]
OPEN = "The main check failed, so this question stays open."
LIMITS = [
    "The largest frozen model here has {big:g} billion parameters. Much larger models frozen in the past do not exist yet.",
    "Picking one of four options is easier than having the idea. Open answers were collected too and are in the full report.",
    "The questions were drafted with AI help and checked by scripts and by modern models, not one by one by historians.",
    "Most of the discoveries are Western science and engineering, described in English.",
    "Old text collections can hide later additions, such as reprints. The leak check above looks for this.",
]


# ---------- small helpers ----------
def num(x):
    try:
        x = float(x)
    except (TypeError, ValueError):
        return None
    return x if math.isfinite(x) else None


def pct(x):
    return "n/a" if num(x) is None else f"{100 * num(x):.0f}%"


def name(m):
    return NAMES.get(m) or (f"StoriesLM {m[-4:]}" if m.startswith("storieslm") else m)


def short(m):
    return re.sub(r" \([\d.]+B\)$", "", name(m))


def big(params):
    return f"{round(params, 1):g}B parameters"


def by_size(models, res):
    size = {r["model"]: r["params_b"] for r in res["descriptives"]}
    return sorted(models, key=lambda m: (-size.get(m, 0), m)), size


def table(head, rows):
    cell = lambda v: "n/a" if v is None else E(str(v))  # noqa: E731
    return ('<details><summary>Show the numbers</summary><div class="scroll"><table><tr>' + "".join(f"<th>{E(h)}</th>" for h in head)
            + "</tr>" + "".join("<tr>" + "".join(f"<td>{cell(v)}</td>" for v in r) + "</tr>" for r in rows) + "</table></div></details>")


def legend(*items):
    return '<div class="legend">' + "".join(f'<span><i class="{c}"></i>{E(t)}</span>' for c, t in items) + "</div>"


def dot_rows(rows, ref, ref_name):
    """Rows of dots on a 0-100% scale. rows = [(label, note, [(css class, value, low, high, tooltip)])]."""
    out = []
    for label, note, marks in rows:
        body = ""
        for cls, v, lo, hi, tip in marks:
            if num(lo) is not None and num(hi) is not None:
                body += f'<i class="ci {cls}" style="left:{100 * lo:.1f}%;width:{100 * (hi - lo):.1f}%"></i>'
            body += f'<b class="dot {cls}" style="left:{100 * v:.1f}%" data-t="{E(tip)}" tabindex="0"></b>'
        out.append(f'<div class="row"><div class="rl">{E(label)}<small>{E(note)}</small></div>'
                   f'<div class="track"><i class="ref" style="left:{100 * ref:.0f}%"></i>{body}</div></div>')
    ticks = "".join(f'<span style="left:{t}%">{t}%</span>' for t in (0, 50, 100))
    return (f'<div class="rows">{"".join(out)}<div class="row axis"><div class="rl"></div><div class="track">{ticks}'
            f'<em style="left:{100 * ref:.0f}%">{E(ref_name)}</em></div></div></div>')


# ---------- the drawing: how far the light reaches, to scale ----------
def scene(h50, caption):
    x = lambda year: 104 + 6.6 * year  # noqa: E731
    reach = 0 if h50 is None else min(max(h50, 1), 54)
    stars = "".join(f'<circle cx="{37 + i * 53 % 440}" cy="{14 + i * 37 % 62}" r="{.7 + i % 3 * .4}"/>' for i in range(26))
    icons = ""
    for year, icon in ((6, "💊"), (17, "📡"), (28, "🧬"), (39, "💻"), (50, "🚀")):
        seen = year <= reach
        icons += (f'<g opacity="{1 if seen else .45}"><circle cx="{x(year):.0f}" cy="128" r="17" fill="{"#FFE08A" if seen else "#3d3780"}"/>'
                  f'<text x="{x(year):.0f}" y="134" font-size="17" text-anchor="middle">{icon}</text></g>')
    beam = (f'<path d="M92 121 L{x(reach):.0f} 88 L{x(reach):.0f} 168 Z" fill="url(#beam)"/>'
            f'<path d="M{x(reach):.0f} 82 V186" stroke="#FFE08A" stroke-width="2" stroke-dasharray="6 4"/>' if reach else
            f'<g fill="#cfcaf5" opacity=".55"><ellipse cx="{x(4):.0f}" cy="130" rx="30" ry="15"/><ellipse cx="{x(9):.0f}" cy="118" rx="26" ry="13"/>'
            f'<ellipse cx="{x(12):.0f}" cy="140" rx="34" ry="14"/></g>')
    ticks = "".join(f'<path d="M{x(y):.0f} 186 v6" stroke="#fff"/><text x="{x(y):.0f}" y="206" font-size="12.5" fill="#fff" '
                    f'text-anchor="middle">{"cutoff" if y == 0 else f"+{y}"}</text>' for y in range(0, 51, 10))
    return f'''<figure class="scene"><svg viewBox="0 0 480 232" role="img" aria-label="{E(caption)}">
<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#17124d"/><stop offset=".55" stop-color="#5b46c9"/><stop offset="1" stop-color="#f08a6c"/></linearGradient>
<linearGradient id="beam" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFE08A" stop-opacity=".95"/><stop offset="1" stop-color="#FFE08A" stop-opacity=".25"/></linearGradient></defs>
<rect width="480" height="232" fill="url(#sky)"/><g fill="#fff" opacity=".8">{stars}</g>
<path d="M150 186 Q230 146 310 176 T480 158 V232 H150Z" fill="#3b2a86" opacity=".55"/><path d="M0 232 V160 Q50 140 104 172 Q180 192 480 186 V232Z" fill="#1c1650"/>
{beam}{icons}
<g stroke="#0d0a2e" stroke-width="3" stroke-linecap="round"><path d="M66 134 L56 160 M66 134 L76 160 M66 134 V160"/></g>
<rect x="44" y="121" width="50" height="10" rx="3" transform="rotate(-7 69 126)" fill="#e9b44c"/><rect x="84" y="116" width="11" height="14" rx="3" transform="rotate(-7 89 123)" fill="#ffd166"/>
<circle cx="33" cy="118" r="8" fill="#f3c9a5"/><path d="M24 160 Q22 130 33 128 Q44 130 43 160Z" fill="#CC79A7"/><path d="M35 137 L52 129" stroke="#CC79A7" stroke-width="5" stroke-linecap="round"/>
<path d="M{x(0):.0f} 186 H{x(54):.0f}" stroke="#fff"/>{ticks}<text x="{x(25):.0f}" y="224" font-size="12.5" fill="#fff" text-anchor="middle">years after the model stopped reading</text>
</svg><figcaption>{E(caption)}</figcaption></figure>'''


# ---------- charts ----------
def before_after(res):
    d = {(r["model"], r["item_role"]): r for r in res["descriptives"] if r["family"] != "storieslm"}
    models, size = by_size({m for m, _ in d}, res)
    rows, tab, gone = [], [], set(res.get("excluded_models") or [])
    for m in models:
        marks = []
        for role, cls, txt in (("hindsight", "past", "before its cutoff"), ("foresight", "future", "after its cutoff")):
            r = d.get((m, role))
            if r:
                marks.append((cls, r["acc"], r["acc_lo"], r["acc_hi"], f"{name(m)}: {pct(r['acc'])} right {txt} ({r['n']} questions)"))
                tab.append((name(m), txt, r["n"], pct(r["acc"]), f"{pct(r['acc_lo'])} to {pct(r['acc_hi'])}"))
        note = ", modern text" if (m, "foresight") not in d else ", left out of the tests" if m in gone else ""
        rows.append((short(m), big(size[m]) + note, marks))
    return (legend(("past", "Discoveries before its cutoff"), ("future", "Discoveries after its cutoff"))
            + dot_rows(rows, CHANCE, "guessing 25%") + '<p class="note">Lines show 95% confidence intervals. A model that knew too little of the past, or '
              'could not tell the options apart, is shown but left out of the tests.</p>'
            + table(["Model", "Discoveries", "Questions", "Right", "95% interval"], tab))


def year_ladder(res):
    by = defaultdict(dict)
    for r in res["descriptives"]:
        if r["family"] == "storieslm" and r["item_role"] in ("hindsight", "foresight"):
            by[int(r["cutoff"])][r["item_role"]] = r
    if len(by) < 3:
        return ""
    years = sorted(by)
    X = lambda y: 42 + 364 * (y - years[0]) / (years[-1] - years[0])  # noqa: E731
    Y = lambda v: 186 - 172 * v  # noqa: E731
    s = "".join(f'<path class="{"refline" if v == CHANCE else "grid"}" d="M42 {Y(v):.1f}H406"/><text x="36" y="{Y(v) + 4:.1f}" text-anchor="end">{pct(v)}</text>'
                for v in (0, CHANCE, .5, 1))
    s += "".join(f'<text x="{X(y):.1f}" y="204" text-anchor="middle">{y}</text>' for y in years if y % 10 == 0)
    for role, cls in (("hindsight", "past"), ("foresight", "future")):
        pts = [(X(y), by[y][role]) for y in years if role in by[y]]
        if role == "foresight":
            s += ('<path class="band future" d="M' + "L".join(f"{x:.1f} {Y(r['acc_hi']):.1f}" for x, r in pts) + "L"
                  + "L".join(f"{x:.1f} {Y(r['acc_lo']):.1f}" for x, r in reversed(pts)) + 'Z"/>')
        s += f'<path class="line {cls}" d="M' + "L".join(f"{x:.1f} {Y(r['acc']):.1f}" for x, r in pts) + '"/>'
    w = 364 / (len(years) - 1)
    tab = []
    for y in years:
        got = {k: (pct(by[y][k]["acc"]), by[y][k]["n"]) if k in by[y] else ("n/a", 0) for k in ("hindsight", "foresight")}
        tip = f"Frozen in {y}: {got['hindsight'][0]} right before the cutoff, {got['foresight'][0]} after it ({got['foresight'][1]} questions)"
        s += f'<rect class="hit" x="{X(y) - w / 2:.1f}" y="14" width="{w:.1f}" height="172" data-t="{E(tip)}" tabindex="0"/>'
        tab.append((y, got["hindsight"][0], got["hindsight"][1], got["foresight"][0], got["foresight"][1]))
    return (legend(("past", "Before its cutoff"), ("future", "After its cutoff, with 95% band"), ("dash", "Guessing"))
            + f'<svg class="chart year" viewBox="0 0 412 212" role="img" aria-label="Share of right answers by cutoff year">{s}</svg>'
            + table(["Frozen in", "Right before cutoff", "Questions", "Right after cutoff", "Questions"], tab))


def horizon_panels(res, rows):
    bins = defaultdict(lambda: [0, 0])
    for r in rows:
        if r["item_role"] == "foresight":
            b = bins[r["model"], int(float(r["lead"])) // 10]
            b[0] += r["ok"]
            b[1] += 1
    fits = [(m, h) for m, h in res["horizon"].items() if h.get("family") != "storieslm" and num(h.get("b0")) is not None]
    fits.sort(key=lambda t: (-t[1]["params_b"], t[0]))
    panels, tab = [], []
    top = max([40] + [10 * (b + 1) for (m, b), v in bins.items() if v[1] >= 3 and any(m == f[0] for f in fits)])
    for m, h in fits:
        X = lambda x: 40 + 150 * x / top  # noqa: E731
        Y = lambda v: 106 - 92 * v  # noqa: E731
        f = lambda x: CHANCE + (1 - CHANCE) / (1 + math.exp(-max(-60, min(60, h["b0"] + h["b1"] * x))))  # noqa: E731
        s = "".join(f'<path class="{"refline" if v == CHANCE else "grid"}" d="M40 {Y(v):.1f}H190"/><text x="35" y="{Y(v) + 4:.1f}" text-anchor="end">{pct(v)}</text>'
                    for v in (0, CHANCE, 1))
        s += f'<path class="line future" d="M' + "L".join(f"{X(x):.1f} {Y(f(x)):.1f}" for x in [1 + (top - 1) * i / 40 for i in range(41)]) + '"/>'
        for (mm, b), (ok, n) in sorted(bins.items()):
            if mm == m and n >= 3:
                s += (f'<circle class="pt future" cx="{X(10 * b + 5):.1f}" cy="{Y(ok / n):.1f}" r="5" tabindex="0" '
                      f'data-t="{E(name(m))}: {pct(ok / n)} right, {10 * b} to {10 * b + 9} years ahead ({n} questions)"/>')
        s += "".join(f'<text x="{X(x):.0f}" y="121" text-anchor="middle">+{x}</text>' for x in range(0, top + 1, 20 if top <= 60 else 40))
        h50 = num(h.get("H50"))
        lo, hi = num(h.get("H50_plo")), num(h.get("H50_phi"))
        says = ("cannot be measured" if h50 is None or h50 > 200 else "under 1 year" if h50 < 1 else f"{h50:.0f} years")
        ci = f"{'open' if lo is None else round(lo)} to {'open' if hi is None else round(hi)}"
        panels.append(f'<div class="panel"><b>{E(short(m))}</b><small>{big(h["params_b"])} · halfway point: {says}</small><svg class="chart" viewBox="0 0 196 126" role="img" '
                      f'aria-label="{E(name(m))}, right answers by years ahead">{s}</svg></div>')
        tab.append((name(m), h["n"], says, ci, pct(h.get("skill_at_lead1"))))
    if not panels:
        return ""
    return ('<div class="panels">' + "".join(panels) + '</div><p class="note">Dots: share of right answers in steps of ten years. Line: fitted curve. '
            "Dashed line: guessing. Sideways: years after the cutoff.</p>"
            + table(["Model", "Questions", "Halfway point (H50)", "95% interval, years", "Skill one year ahead"], tab))


def aids(res):
    names = {"debate": "Argue with itself", "thought_experiment": "Thought experiment", "cross_field": "Fact from another field", "placebo": "Unrelated fact"}
    sc = {k: v for k, v in (res.get("H4_scaffolds") or {}).items() if k in names and num(v.get("gain")) is not None}
    if not sc:
        return ""
    big = max([.1] + [abs(v["gain"]) for v in sc.values()]) * 1.35
    out = tab = ""
    rows = []
    for k, v in sc.items():
        g, w = v["gain"], 50 * abs(v["gain"]) / big
        side = f"left:50%;width:{w:.1f}%;border-radius:0 4px 4px 0" if g >= 0 else f"left:{50 - w:.1f}%;width:{w:.1f}%;border-radius:4px 0 0 4px"
        pos = "right:calc(50% + 8px)" if g >= 0 else "left:calc(50% + 8px)"
        tip = f"{names[k]}: {pct(v['acc_direct'])} without, {pct(v['acc_scaffold'])} with, {v['n_pairs']} pairs"
        out += (f'<div class="row"><div class="rl">{E(names[k])}<small>{v["n_pairs"]} pairs of answers</small></div><div class="track aid">'
                f'<i class="zero"></i><b class="abar" style="{side}" data-t="{E(tip)}" tabindex="0"></b><span style="{pos}">{100 * g:+.1f} points</span></div></div>')
        rows.append((names[k], v["n_pairs"], pct(v["acc_direct"]), pct(v["acc_scaffold"]), f"{100 * g:+.1f}", fmt_p(v.get("p_holm", v.get("p")))))
    tab = table(["Thinking aid", "Pairs", "Right without", "Right with", "Change, points", "Test"], rows)
    return f'<div class="rows">{out}</div><p class="note">Left of the line: worse than answering directly. Right of it: better.</p>{tab}'


def leak(res):
    rows, tab = [], []
    probes = res.get("leak_temporal") or {}
    for m in by_size(probes, res)[0]:
        r = probes[m]
        a, b = num(r.get("pre_cutoff_acc")), num(r.get("post_cutoff_acc"))
        if m.startswith("storieslm") or a is None or b is None:
            continue
        rows.append((name(m), "possible leak" if r.get("LEAK_FLAG") else "no leak found",
                     [("past", a, None, None, f"{name(m)}: {pct(a)} on events before the cutoff"),
                      ("future", b, None, None, f"{name(m)}: {pct(b)} on events after the cutoff ({r.get('n_post')} questions)")]))
        tab.append((name(m), pct(a), pct(b), r.get("n_post"), "yes" if r.get("LEAK_FLAG") else "no"))
    if not rows:
        return ""
    return (legend(("past", "Events before its cutoff"), ("future", "Events after its cutoff")) + dot_rows(rows, .5, "guessing 50%")
            + table(["Model", "Right before cutoff", "Right after cutoff", "Questions after", "Leak flag"], tab))


def gallery(rows, items, easy):
    """Single questions that many or few models got right, without those that wording gives away."""
    hit = defaultdict(lambda: [0, 0])
    for r in rows:
        if r["item_role"] == "foresight" and r["item"] in items and r["item"] not in easy:
            hit[r["item"]][0] += r["ok"]
            hit[r["item"]][1] += 1
    need = max([3] + [.4 * n for _, n in hit.values()])
    ranked = sorted(((k / n, n, i) for i, (k, n) in hit.items() if n >= need), key=lambda t: (-t[0], -t[1], t[2]))
    if len(ranked) < 10:
        return ""

    def card(share, n, i):
        it = items[i]
        return (f'<div class="disc" style="border-top-color:{FIELD_COL.get(it["field"], "#6C5CE7")}"><div class="when">{it["discovery_year"]}'
                f'<small>{E(FIELD_NAME.get(it["field"], it["field"]))}</small></div><p>{E(it["answer_statement"])}</p>'
                f'<div class="meter"><i style="width:{100 * share:.0f}%"></i></div><small>{round(share * n)} of {n} models picked it</small></div>')
    return ('<h3>Seen coming by the most models</h3><div class="discs">' + "".join(card(*t) for t in ranked[:6])
            + '</div><h3>Seen coming by the fewest</h3><div class="discs">' + "".join(card(*t) for t in ranked[-6:]) + "</div>")


def fields(rows):
    n = defaultdict(lambda: [0, 0])
    for r in rows:
        if r["item_role"] == "foresight" and r["family"] != "storieslm":
            n[r["field"]][0] += r["ok"]
            n[r["field"]][1] += 1
    got = [(FIELD_NAME.get(f, f), FIELD_COL.get(f, "#6C5CE7"), ok / t, t) for f, (ok, t) in n.items() if t]
    return "".join(f'<div class="row"><div class="rl">{E(a)}<small>{t} answers</small></div><div class="track aid"><i class="ref" style="left:25%"></i>'
                   f'<b class="abar" style="left:0;width:{100 * v:.1f}%;background:{c};border-radius:0 4px 4px 0"></b><span style="left:calc({100 * v:.1f}% + 6px)">{pct(v)}</span></div></div>'
                   for a, c, v, t in sorted(got, key=lambda g: -g[2]))


# ---------- sentences picked by the verdicts ----------
def story(res, ver):
    comb = res.get("H1_combined_rule") or {}
    yes = [m for m, r in comb.items() if r.get("foresight_supported")]
    eq = [m for m, r in (res.get("equivalence_tost") or {}).items() if r.get("equivalent_to_chance")]
    key = "gate" if ver["H5"][0] != "Supported" else ver["H1"][0]
    title, text = HEADLINE[key]
    say = {"key": key, "title": title, "text": text.format(yes=len(yes), all=len(comb)), "yes": yes, "h50": None}
    if key == "Not supported" and eq:
        say["text"] += f" For {len(eq)} of them we can go further: they did as well as guessing, to within 10 points."

    best = max(((num(res["horizon"][m].get("H50")), m) for m in yes if num((res["horizon"].get(m) or {}).get("H50")) is not None), default=None)
    if key != "Supported":
        say["far"] = "No model passed the foresight test, so there is no horizon to report. The fitted curves below are shown for the record."
        say["scene"] = "Drawn to scale: no foresight was shown, so the light stops at the cutoff."
    elif best is None or best[0] > 200:
        say["far"] = "Foresight was found, but it did not fade enough within these years to measure where it ends."
        say["scene"], say["h50"] = "Drawn to scale: the light does not end within the years we could test.", 54
    else:
        years = "less than one year" if best[0] < 1 else "about one year" if best[0] < 1.5 else f"about {best[0]:.0f} years"
        say["far"] = f"The furthest-seeing model, {name(best[1])}, was halfway between guessing and knowing at {years} after its cutoff."
        say["scene"], say["h50"] = f"Drawn to scale: the light ends at the halfway point of {name(best[1])}, {years} after its cutoff.", best[0]

    g = res.get("H2_pooled_gee") or {}
    b = num((g.get("params") or {}).get("lead"))
    if b is None:
        say["fade"] = "There were not enough usable answers to test whether foresight fades with distance."
    else:
        change = 100 * (math.exp(10 * b) - 1)
        clear = sig((g.get("pvalues") or {}).get("lead"))
        say["fade"] = (f"Right answers got rarer with distance: ten more years ahead cut the odds by {-change:.0f}%." if clear and b < 0 else
                       f"Unexpectedly, right answers got more common with distance: ten more years ahead raised the odds by {change:.0f}%." if clear else
                       "There was no clear fall with distance.")

    def effect(gee, coef, unit, up, none):
        d = res.get(gee)
        b = num((d.get("params") or {}).get(coef)) if isinstance(d, dict) else None
        if b is None:
            return "There was not enough data for this test."
        if not sig(d["pvalues"].get(coef)):
            return none
        return f"{up if b > 0 else up.replace('better', 'worse')}: the odds of a right answer change by {100 * (math.exp(b) - 1):+.0f}% per {unit}."
    say["date"] = effect("H3_storieslm_gee", "cutoff_c", "decade", "Models frozen later did better at the same distance",
                         "At the same size and distance, the cutoff year made no clear difference.")
    say["size"] = effect("H3c_chatterbox_size_gee", "log2_params", "doubling in size", "Bigger models did better at the same date",
                         "At the same date, size made no clear difference between 0.3 and 2.7 billion parameters.")
    helped = [t for h, t in (("H4a", "arguing with itself"), ("H4b", "a thought experiment")) if ver[h][0] == "Supported"]
    if key == "gate":
        say.update(dict.fromkeys(("far", "fade", "date", "size", "think"), ""), far=OPEN, date=OPEN, think=OPEN)
        return say
    say["think"] = (f"Yes: {' and '.join(helped)} raised the share of right answers." if helped else
                    "Not testable in this run." if all(ver[h][0] == "Not testable" for h in ("H4a", "H4b")) else
                    "No: neither arguing with itself nor a thought experiment made the models see further.")
    return say


def deviations():
    text = (ROOT / "docs" / "DEVIATIONS.md").read_text(encoding="utf-8")
    return re.findall(r"^\| (\d+) \|", text, re.M)


CSS = """
:root{--bg:#f7f8fc;--card:#fff;--ink:#1b1f3b;--mute:#5b6078;--line:#e3e6f0;--blue:#0072B2;--violet:#6C5CE7;--green:#0f8a5f;--amber:#b86e00;--slate:#5b6078;--past:#00897b;--future:#6C5CE7}
@media (prefers-color-scheme:dark){:root{--bg:#0f1226;--card:#171a2e;--ink:#eef0ff;--mute:#a6abc9;--line:#2a2f52;--violet:#a29bfe;--blue:#56b4e9;--past:#1ba394;--future:#8f82f2}}
*{box-sizing:border-box}body{margin:0;font:16px/1.55 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:var(--bg);color:var(--ink)}a{color:var(--blue)}
.wrap{max-width:860px;margin:0 auto;padding:0 16px}.hero{background:linear-gradient(135deg,#0072B2,#6C5CE7 55%,#a8527f);color:#fff;padding:34px 0 64px}
.hero h1{font-size:clamp(28px,7vw,46px);line-height:1.1;margin:.2em 0}.hero p{font-size:clamp(17px,4vw,21px);margin:0}.lab{font-size:14px;opacity:.92}
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:20px;margin:0 0 20px;box-shadow:0 6px 24px rgba(20,24,60,.06)}.up{margin-top:-44px}
h2{font-size:24px;line-height:1.2;margin:2px 0 8px}h3{font-size:18px;margin:20px 0 8px}.answer{font-size:clamp(24px,5.5vw,34px);line-height:1.15;font-weight:800;margin:0 0 8px}
.scene{margin:16px 0 0}.scene svg{width:100%;display:block;border-radius:14px}figcaption,.note{font-size:14px;color:var(--mute);margin:8px 0}
.three,.steps,.mean,.tiles{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(215px,1fr))}.three>div,.mean>div{border:1px solid var(--line);border-radius:14px;padding:14px}
.three h3,.mean h3{margin:0 0 6px}.three p,.mean p{margin:6px 0 0}.steps{grid-template-columns:repeat(auto-fit,minmax(180px,1fr))}.steps>div{border-radius:14px;padding:16px;color:#fff}.steps>div:nth-child(1){background:#0067a1}.steps>div:nth-child(2){background:#5a4bd1}
.steps>div:nth-child(3){background:#99497a}.steps>div:nth-child(4){background:#00766a}.steps h3{margin:4px 0}.steps p{margin:0}.steps span,.mean span{font-size:26px}
.tiles{grid-template-columns:repeat(auto-fit,minmax(140px,1fr))}.tiles div{border:1px solid var(--line);border-radius:14px;padding:12px}.tiles b{display:block;font-size:26px;line-height:1.15}.tiles small{color:var(--mute);font-size:14px}
.chip{display:inline-block;font-size:14px;font-weight:700;padding:2px 11px;border-radius:99px;color:#fff;background:#5b6078}.chip.yes{background:#0f7a55}.chip.maybe{background:#a05f00}.chip.desc{background:#99497a}.chip.na{background:#6d7390}
.legend{display:flex;flex-wrap:wrap;gap:6px 18px;font-size:14px;margin:10px 0}.legend i{display:inline-block;width:12px;height:12px;border-radius:50%;margin-right:7px;vertical-align:-1px}.legend i.dash{width:20px;height:0;border-radius:0;border-top:2px dashed var(--mute);vertical-align:4px}
i.past,.dot.past{background:var(--past)}i.future,.dot.future,.abar{background:var(--future)}
.row{display:grid;grid-template-columns:minmax(118px,32%) 1fr;gap:12px;align-items:center;min-height:42px;padding:3px 0}.rl{font-size:14px;font-weight:600;line-height:1.25}.rl small,.panel small,.when small{display:block;font-weight:400;color:var(--mute);font-size:13px}
.track{position:relative;height:26px;margin-right:14px}.track::before{content:"";position:absolute;left:0;right:0;top:50%;border-top:1px solid var(--line)}.aid::before{display:none}
.dot{position:absolute;top:50%;width:14px;height:14px;margin:-7px 0 0 -7px;border-radius:50%;box-shadow:0 0 0 2px var(--card);cursor:pointer}.dot::after{content:"";position:absolute;inset:-8px}
.ci{position:absolute;top:50%;height:4px;margin-top:-2px;border-radius:2px;opacity:.32}.ref,.zero{position:absolute;top:-8px;bottom:-8px;border-left:1.5px dashed var(--mute)}.zero{left:50%;border-left:1px solid var(--mute)}
.axis{min-height:34px}.axis .track::before{display:none}.axis span,.axis em{position:absolute;transform:translateX(-50%);font-size:13px;font-style:normal;color:var(--mute);white-space:nowrap}.axis em{top:15px}
.abar{position:absolute;top:4px;height:18px;cursor:pointer}.track.aid span{position:absolute;top:2px;font-size:14px;font-weight:600;white-space:nowrap}
.chart{width:100%;max-width:640px;display:block}.chart text{font-size:11.5px;fill:var(--mute)}.grid{stroke:var(--line)}.line{fill:none;stroke-width:2;stroke-linejoin:round}.line.past{stroke:var(--past)}.line.future{stroke:var(--future)}
.band{opacity:.14;fill:var(--future)}.refline{stroke:var(--mute);stroke-width:1.5;stroke-dasharray:6 4;fill:none}.pt{fill:var(--future);stroke:var(--card);stroke-width:2;cursor:pointer}.hit{fill:var(--ink);opacity:0;cursor:pointer}.hit:hover,.hit:focus{opacity:.12;outline:none}
.panels{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(200px,1fr))}.panel{border:1px solid var(--line);border-radius:12px;padding:10px}.panel b{font-size:15px}.panel .chart{max-width:290px}
.discs{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(230px,1fr))}.disc{border:1px solid var(--line);border-top:6px solid;border-radius:12px;padding:12px}.disc p{margin:6px 0 10px;font-size:15px}.when{font-size:22px;font-weight:800;line-height:1.1}
.meter{height:8px;border-radius:9px;background:var(--line);overflow:hidden;margin-bottom:4px}.meter i{display:block;height:100%;background:var(--future)}.disc>small{color:var(--mute);font-size:14px}
@media(max-width:560px){.panels,.discs{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;margin:0 -20px;padding:0 20px 8px;scroll-padding:20px}.panel,.disc{flex:0 0 80%;scroll-snap-align:start}.year text{font-size:13px}}
details{margin-top:12px}summary{cursor:pointer;font-weight:600;color:var(--violet);padding:6px 0}.scroll{overflow-x:auto}table{border-collapse:collapse;font-size:14px;width:100%}th,td{text-align:left;padding:6px 10px 6px 0;border-bottom:1px solid var(--line);vertical-align:top}
.hyp{display:grid;grid-template-columns:52px 1fr;gap:2px 10px;border-top:1px solid var(--line);padding:12px 0}.hyp b.id{font-size:19px}.hyp p{margin:4px 0 0}.kind{font-size:13px;color:var(--mute)}
.warn{background:#fff4e0;color:#6b4300;border:2px solid #ffb84d;border-radius:12px;padding:12px 14px;font-weight:700;margin:16px 0 0}code{word-break:break-all;font-size:13px}pre{white-space:pre-wrap;word-break:break-all;background:var(--bg);border:1px solid var(--line);border-radius:10px;padding:10px;margin:8px 0}
.btn{display:inline-block;background:#5a4bd1;color:#fff;padding:9px 16px;border-radius:10px;text-decoration:none;font-weight:600;margin:4px 6px 4px 0}footer{font-size:14px;color:var(--mute);padding:8px 0 40px}
#tip{position:fixed;z-index:9;max-width:260px;background:#1b1f3b;color:#fff;font-size:14px;line-height:1.35;padding:8px 11px;border-radius:9px;pointer-events:none}
@media print{.hero{-webkit-print-color-adjust:exact}*{print-color-adjust:exact}.card{box-shadow:none;break-inside:avoid-page}details{display:none}}
"""
JS = """
const tip=document.getElementById('tip');
document.querySelectorAll('[data-t]').forEach(e=>{
  const on=()=>{tip.textContent=e.dataset.t;tip.hidden=false;const r=e.getBoundingClientRect(),w=tip.offsetWidth,h=tip.offsetHeight;
    tip.style.left=Math.max(8,Math.min(innerWidth-w-8,r.left+r.width/2-w/2))+'px';tip.style.top=(r.top>h+14?r.top-h-10:Math.min(innerHeight-h-8,r.bottom+10))+'px'};
  const off=()=>{tip.hidden=true};
  e.addEventListener('pointerenter',on);e.addEventListener('focus',on);e.addEventListener('click',on);e.addEventListener('pointerleave',off);e.addEventListener('blur',off)});
addEventListener('scroll',()=>{tip.hidden=true},{passive:true});
"""


def build(run, out):
    run, out = Path(run), Path(out)
    res = json.loads((run / "analysis" / "results.json").read_text(encoding="utf-8"))
    ver = verdicts(res)
    say = story(res, ver)
    ok_col, gone, dropped = "correct_" + res["primary_score"], set(res.get("excluded_models") or []), set(res.get("excluded_items") or [])
    direct, used = [], set()
    with open(run / "scores.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["condition"] == "direct" and r["item"] not in dropped:
                used.add(r["item"])
                if r["role"] == "ladder" and r["model"] not in gone and r[ok_col] != "":
                    direct.append({**r, "ok": int(float(r[ok_col]))})
    with open(ROOT / "benchmark" / "items.jsonl", encoding="utf-8") as f:
        items = {i["id"]: i for i in map(json.loads, f)}
    cue = run / "cue_baselines.json"
    easy = set(json.loads(cue.read_text())["cue_easy_item_ids"]) if cue.exists() else set()
    frozen = [m for m, r in {r["model"]: r for r in res["descriptives"]}.items() if r["cutoff"] < 2000]
    largest = max(r["params_b"] for r in res["descriptives"] if r["cutoff"] < 2000)
    sc, rules = res.get("selfcheck") or {}, res.get("quality_rules") or {}
    flags = [m for m, r in (res.get("leak_temporal") or {}).items() if r.get("LEAK_FLAG")]
    words = [r["H1_same_verdict_as_direct"] for c in (res.get("robustness_wording") or {}).values() for r in c.values()]
    cuts = sorted(r["cutoff"] for r in res["descriptives"] if r["cutoff"] < 2000)
    devs = deviations()
    n5 = [sig(r.get("p")) for m, r in (res.get("H5_hindsight_vs_foresight") or {}).items() if m not in gone]
    chip = lambda h, tag=True: (f'<span class="chip {CHIP.get(ver[h][0], "")}">{h + ": " if tag else ""}'  # noqa: E731
                                f'{E(ver[h][0][0].lower() + ver[h][0][1:] if tag else ver[h][0])}</span>')
    tile = lambda v, t: f"<div><b>{E(str(v))}</b><small>{E(t)}</small></div>"  # noqa: E731
    sha = lambda p: hashlib.sha256((run / p).read_bytes()).hexdigest()  # noqa: E731
    section = lambda title, *body: f'<section class="card"><h2>{title}</h2>{"".join(body)}</section>' if body[-1] else ""  # noqa: E731
    kind = "on pilot data (practice questions)" if res["run_id"].startswith("pilot") else "with made-up numbers"
    test = "" if res["run_id"] == "study1" else f'<div class="warn">Layout test {kind}. These are not the results of the study.</div>'
    ledger = "".join(f'<div class="hyp"><b class="id">{h}</b><div><b>{E(t)}</b> <span class="kind">{E(kind)}</span><br>{chip(h, False)}<p>{E(ver[h][1])}</p></div></div>'
                     for h, t, _, _, kind in HYP)
    best = gallery(direct, items, easy)

    doc = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Discovery Horizon: results</title><meta name="description" content="Can a model that stopped reading in the past see discoveries coming? Results of a preregistered study.">
<meta name="author" content="{E(AUTHOR['name'])}"><style>{CSS}</style></head><body>
<header class="hero"><div class="wrap"><div class="lab">Results · preregistered on OSF · {E(AUTHOR['name'])}</div>
<h1>🔭 The Discovery Horizon</h1><p>If a language model stopped reading in 1930, could it see the discoveries that came next?</p></div></header>
<main class="wrap"><section class="card up"><p class="answer">{E(say['title'])}</p><p>{E(say['text'])}</p>{scene(say['h50'], say['scene'])}{test}</section>
<section class="card"><h2>Three questions, three answers</h2><div class="three">
<div><h3>How far ahead?</h3>{chip('H2')}<p>{E(say['far'])} {E(say['fade'])}</p></div>
<div><h3>Do date and size matter?</h3>{chip('H3b')} {chip('H3c')}<p>{E(say['date'])} {E(say['size'])}</p></div>
<div><h3>Does thinking first help?</h3>{chip('H4a')} {chip('H4b')}<p>{E(say['think'])}</p></div></div></section>
<section class="card"><h2>What we did</h2><div class="steps">
<div><span>🧊</span><h3>Freeze</h3><p>We took {len(frozen)} models that stopped reading in a fixed year, from {cuts[0]:.0f} to {cuts[-1]:.0f}. A model frozen in 1930 has read nothing about anything later.</p></div>
<div><span>❓</span><h3>Ask</h3><p>Each got the same {len(used)} questions about real discoveries, told as the puzzle that existed just before. One of four next steps is what really happened.</p></div>
<div><span>⚖️</span><h3>Compare</h3><p>We compared discoveries before the cutoff, which a model may have read about, with later ones, which it can only anticipate. Guessing gets 25%.</p></div>
<div><span>🔒</span><h3>Lock</h3><p>Every prediction, question and line of analysis was fixed and fingerprinted in public before the run.</p></div></div></section>
{section("Before and after the cutoff", f'<p>{sum(n5)} of {len(n5)} models did clearly better on the past than on the future, as they should if the questions measure knowledge. {chip("H5")}</p>', before_after(res))}
{section("How far ahead could they see?", f'<p>{E(say["far"])} {E(say["fade"])} {chip("H2")}</p>', horizon_panels(res, direct))}
{section("One small model for every year", f'<p>StoriesLM is the same small model trained again and again, frozen one year later each time. {E(say["date"])} {chip("H3b")}</p>', year_ladder(res))}
{section("Does thinking first help?", f'<p>{E(say["think"])} {chip("H4a")} {chip("H4b")}</p>', aids(res))}
{section("Which discoveries did they see coming?", '<p>Exploratory: a look at single questions, not a test. Questions whose wording gives the answer away are left out.</p>', best)}
{section("Which fields?", '<p>Exploratory: right answers on later discoveries, all text-writing models together. Dashed line: guessing, 25%.</p>', f'<div class="rows">{fields(direct)}</div>')}
{section("What it means", '<div class="mean">' + "".join(f"<div><span>{i}</span><h3>{E(t)}</h3><p>{E(x)}</p></div>" for i, t, x in MEANING[say["key"]] + NEXT) + "</div>")}
{section("Had they already read the answers?", '<p>We asked each model which of two dated events really happened. After its cutoff it should be guessing, at 50%. More than that would mean later text had slipped in.</p>', leak(res))}
{section("Can you trust this?", '<div class="tiles">' + tile(E(res["lock"]["status"]), "lock: questions and code unchanged since registration")
         + tile(f"{sc.get('n_passed', 'n/a')} of {sc.get('n_checks', 'n/a')}", "self-checks passed, recomputed from the raw answers")
         + tile(f"{sum(r.get('status') == 'informative' for r in rules.values())} of {len(rules)}", "models knew enough of the past to be tested")
         + tile(len(flags), "models with a possible leak") + (tile(f"{sum(map(bool, words))} of {len(words)}", "same verdict when the question was worded differently") if words else "")
         + tile(len(devs), "deviations from the plan, all public") + "</div>",
         "<h3>Limits</h3><ul>" + "".join(f"<li>{E(t.format(big=largest))}</li>" for t in LIMITS) + "</ul>",
         f'<p><a href="{REPO}/blob/main/docs/DEVIATIONS.md">Read every deviation</a></p>')}
{section("Every prediction and its result", "<p>The verdicts follow rules that were registered before the run.</p>", ledger)}
{section("Check it yourself", f'<p><a class="btn" href="{REPO}">Code and data</a><a class="btn" href="{OSF}">Preregistration</a><a class="btn" href="{REPO}/blob/main/runs/{E(res["run_id"])}/analysis/report.md">Full technical report</a></p>',
         f"<p>Fingerprints (SHA-256) of the files behind this page:</p><pre>results.json {sha('analysis/results.json')}\nscores.csv   {sha('scores.csv')}</pre>",
         f"<p>Recompute the checks: <code>python -m dh verify runs/{E(res['run_id'])}</code></p>",
         f"<p>Cite: {E(AUTHOR['name'])} (2026). The Discovery Horizon: how far ahead can a time-frozen language model see? OSF. https://doi.org/{DOI}</p>")}
<footer>{E(AUTHOR['name'])} · KP26 Research Lab · Conducted independently; not an official Brunel University London project. Built with help from Claude (Anthropic). The wording for every possible outcome was written before the results were known.</footer></main>
<div id="tip" hidden></div><script>{JS}</script></body></html>"""
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc, encoding="utf-8")
    return out


if __name__ == "__main__":
    args = sys.argv[1:] + [None, None]
    print(build(args[0] or ROOT / "runs" / "study1", args[1] or ROOT / "_site" / "results.html"))
