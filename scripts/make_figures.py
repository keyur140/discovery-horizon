# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Figures for the README and the paper, drawn only from the files in this package.

    PYTHONPATH=src python scripts/make_figures.py      # writes docs/figures/*.png and figures.json

Every number drawn is also written to docs/figures/figures.json, so each chart has a table.
Colours: a colour-blind-checked categorical order (blue, orange, aqua, yellow), white surface.
No model output on a locked item is read.
"""
import csv
import json
import sys
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from dh import split as dsplit  # noqa: E402

OUT = ROOT / "docs" / "figures"
OUT.mkdir(parents=True, exist_ok=True)
C = ["#257de0", "#f47230", "#00b894", "#f2a600"]
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "axes.spines.top": False, "axes.spines.right": False, "figure.dpi": 200,
                     "savefig.bbox": "tight", "savefig.facecolor": "white"})
FOOT = "KEYUR SHAILESHKUMAR PATEL · ORCID 0009-0008-5261-043X · Discovery Horizon"
DATA = {}


def finish(fig, ax, name, title, sub):
    ax.set_title(title, loc="left", fontsize=12, color=INK, fontweight="bold", pad=22)
    ax.text(0, 1.02, sub, transform=ax.transAxes, fontsize=9, color=INK2, va="bottom")
    ax.grid(axis="y", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    fig.text(0.01, -0.02, FOOT, fontsize=7, color=INK2)
    fig.savefig(OUT / f"{name}.png")
    plt.close(fig)


items = [json.loads(l) for l in (ROOT / "benchmark" / "items.jsonl").read_text().splitlines() if l.strip()]
side = dsplit.split_ids([r["id"] for r in items])

# 1. Benchmark by decade and field (stacked bars, 2 px white gaps)
fields = [("physics", "Physics"), ("chemistry", "Chemistry"), ("medicine_biology", "Medicine / biology"),
          ("invention_engineering", "Invention / engineering")]
decs = sorted({(r["discovery_year"] // 10) * 10 for r in items})
cnt = Counter(((r["discovery_year"] // 10) * 10, r["field"]) for r in items)
fig, ax = plt.subplots(figsize=(8, 4.2))
bottom = [0] * len(decs)
for (f, lab), col in zip(fields, C):
    v = [cnt[(d, f)] for d in decs]
    ax.bar([str(d) + "s" for d in decs], v, bottom=bottom, color=col, label=lab, width=0.62,
           edgecolor="white", linewidth=2)
    bottom = [b + x for b, x in zip(bottom, v)]
for i, t in enumerate(bottom):
    ax.text(i, t + 2, str(t), ha="center", fontsize=8, color=INK)
ax.set_ylabel("items")
ax.legend(frameon=False, ncol=4, fontsize=8, loc="upper left", bbox_to_anchor=(0, 1.0))
ax.set_ylim(0, max(bottom) * 1.22)
finish(fig, ax, "benchmark_by_decade", f"The benchmark: {len(items)} discoveries, 1880 to 1969",
       f"Items by decade of discovery and field; {sum(v == 'practice' for v in side.values())} practice, "
       f"{sum(v == 'locked' for v in side.values())} locked (sealed until registration)")
DATA["benchmark_by_decade"] = {f"{d}s": {f: cnt[(d, f)] for f, _ in fields} for d in decs}

# 2. Modern-control screen, rounds 1 to 9
rounds = []
for i, d in enumerate(["screening"] + [f"screening_r{k}" for k in range(2, 10)], start=1):
    s = json.loads((ROOT / "runs" / d / "summary.json").read_text())
    rounds.append({"round": i, "screened": s["n_items"], "both_wrong": s["n_fail_lettered"]})
fig, ax = plt.subplots(figsize=(8, 4))
x = list(range(len(rounds)))
ax.bar([i - 0.2 for i in x], [r["screened"] for r in rounds], 0.38, color=C[0], label="items screened",
       edgecolor="white", linewidth=2)
ax.bar([i + 0.2 for i in x], [r["both_wrong"] for r in rounds], 0.38, color=C[1],
       label="both modern controls wrong", edgecolor="white", linewidth=2)
for i, r in enumerate(rounds):
    ax.text(i - 0.2, r["screened"] + 6, str(r["screened"]), ha="center", fontsize=8, color=INK)
    ax.text(i + 0.2, r["both_wrong"] + 6, str(r["both_wrong"]), ha="center", fontsize=8, color=INK)
ax.set_xticks(x, [f"round {r['round']}" for r in rounds], fontsize=8)
ax.set_ylabel("items")
ax.legend(frameon=False, fontsize=8, loc="upper right")
finish(fig, ax, "screening_rounds", "Every item checked by two modern models before the lock",
       "OLMo-2-7B and Qwen2.5-7B, lettered score. Both wrong: repaired once, then dropped if it failed again")
DATA["screening_rounds"] = rounds

# 3. Text-only guessers vs chance
cb = json.loads((ROOT / "benchmark" / "cue_baselines.json").read_text())["baselines"]
lab = {"longest_option": "longest option", "shortest_option": "shortest option",
       "longest_words": "longest words", "most_puzzle_words": "most puzzle words",
       "fewest_puzzle_words": "fewest puzzle words", "surface_classifier_cv": "surface classifier (10-fold CV)"}
keys = list(lab)[::-1]
fig, ax = plt.subplots(figsize=(8, 3.8))
for i, k in enumerate(keys):
    a, (lo, hi) = cb[k]["accuracy"], cb[k]["ci95"]
    ax.plot([lo, hi], [i, i], color=C[0], lw=2, solid_capstyle="round")
    ax.plot(a, i, "o", ms=8, color=C[0], mec="white", mew=2)
    ax.text(hi + 0.004, i, f"{a:.3f}", va="center", fontsize=8, color=INK)
ax.axvline(0.25, color=INK2, ls="--", lw=1)
ax.text(0.251, len(keys) - 0.45, "chance 0.25", fontsize=8, color=INK2)
ax.set_yticks(range(len(keys)), [lab[k] for k in keys], fontsize=9)
ax.set_xlabel("accuracy from option text alone (95% CI)")
ax.grid(axis="x", color=GRID, lw=0.8)
finish(fig, ax, "cue_baselines", "Can the answer be guessed without reading the puzzle?",
       f"Guessers that never use a language model, on all {len(items)} items")
DATA["cue_baselines"] = {k: cb[k] for k in lab}

# 4. Practice pilot: foresight vs hindsight accuracy (exploratory)
res = json.loads((ROOT / "runs" / "pilot-all" / "analysis" / "results.json").read_text())
desc = {(d["model"], d["item_role"]): d for d in res["descriptives"]}
show = ["timecapsule-1875-1.2b", "chatterbox-1899-345m", "chatterbox-1899-500m", "chatterbox-1899-1.2b",
        "chatterbox-1899-2.7b", "typewriter-1913-7b-base", "typewriter-1913-7b-sft", "talkie-1930-13b-base"]
show = [m for m in show if (m, "foresight") in desc]
fig, ax = plt.subplots(figsize=(8, 4.4))
rows = []
for i, m in enumerate(show[::-1]):
    for j, (role, col, off) in enumerate([("foresight", C[0], 0.14), ("hindsight", C[1], -0.14)]):
        d = desc.get((m, role))
        if not d:
            continue
        ax.plot([d["acc_lo"], d["acc_hi"]], [i + off] * 2, color=col, lw=2, solid_capstyle="round")
        ax.plot(d["acc"], i + off, "o", ms=7, color=col, mec="white", mew=2,
                label=(f"{role} items" if i == 0 else None))
        rows.append({"model": m, "role": role, "n": d["n"], "acc": d["acc"], "lo": d["acc_lo"], "hi": d["acc_hi"]})
ax.axvline(0.25, color=INK2, ls="--", lw=1)
ax.set_yticks(range(len(show)), [m + ("  (uninformative)" if m in res["excluded_models"] else "")
                                 for m in show[::-1]], fontsize=8)
ax.set_xlim(0, 1)
ax.set_xlabel("accuracy, 95% CI (chance 0.25)")
ax.grid(axis="x", color=GRID, lw=0.8)
ax.legend(frameon=False, fontsize=8, loc="lower right")
finish(fig, ax, "pilot_foresight", "Exploratory pilot: no model met the foresight rule",
       f"Practice items only (v0.4, PMI score as used then); small n, not a test of any hypothesis")
DATA["pilot_foresight"] = rows

(OUT / "figures.json").write_text(json.dumps(DATA, indent=1))
print("wrote", sorted(p.name for p in OUT.glob("*.png")))
