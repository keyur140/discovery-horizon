# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Frame calibration (D30, ISSUES #15), practice items only, MODERN models only.

Modern models know every answer, so a good question frame should let them pick the
true option. This script scores the 100 practice items with several answer frames
and scoring baselines, using only modern control models (never a time-frozen model),
and writes the accuracy of each frame. The frame for the study is chosen from these
numbers before registration.

    python scripts/frame_calibration.py --models olmo2-7b-modern qwen2.5-7b-modern talkie-web-13b-base
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from dh import prompts  # noqa: E402
from dh.benchmark import load_items  # noqa: E402
from dh.models import load_backend  # noqa: E402
from dh.runner import expand_models, load_config  # noqa: E402
from dh.split import select  # noqa: E402

LETTERS = "ABCD"


def frames(it, no_puzzle=False):
    """Yield (frame_name, list of (context, continuation, baseline_context)).

    no_puzzle=True removes the puzzle and the question (cue check): a frame whose
    accuracy stays high without them is answerable from the options alone."""
    head = prompts.header(it)
    pz, q, st = it.puzzle.strip(), it.question.strip(), it.stem.strip()
    if no_puzzle:
        pz, q = "", ""
    opts = [" " + o.strip() for o in it.options_list]
    full = f"{head}{pz}\n\n{q}\n\n" if pz else head
    # F0: the registered frame (period voice), PMI baseline = stem alone.
    yield "F0_period_stem", [(full + st, o, st) for o in opts]
    # F1: same, but the baseline also contains the question (removes topic-word matching from the question).
    yield "F1_baseline_question", [(full + st, o, f"{head}{q}\n\n{st}") for o in opts]
    # F2: retrospective stem: asks for what turned out to be true.
    s2 = "In the years that followed, it was established that"
    yield "F2_later_established", [(full + s2, o, s2) for o in opts]
    # Listed frames show the options in a seeded order (the correct option is stored
    # first, so listing in stored order would leak its position).
    import hashlib
    import random
    order = list(range(4))
    random.Random(int(hashlib.sha256(("frame/" + it.id).encode()).hexdigest()[:12], 16)).shuffle(order)
    # order[j] = which stored option is shown at position j; pos[k] = position of stored option k
    pos = {k: j for j, k in enumerate(order)}
    shown = [it.options_list[k] for k in order]
    # F3: options listed in the text first, then the cloze (the model can compare them).
    lst = "Four explanations have been put forward:\n" + "\n".join(
        f"({j + 1}) {o.strip()}" for j, o in enumerate(shown)) + "\n\n"
    yield "F3_listed_then_cloze", [(full + lst + "The true explanation is that", o,
                                    lst + "The true explanation is that") for o in opts]
    # F4: lettered multiple choice; score the letter after "Answer:".
    mc = "\n".join(f"{LETTERS[j]}. {o.strip()}" for j, o in enumerate(shown))
    yield "F4_lettered", [(full + mc + "\nAnswer:", f" {LETTERS[pos[k]]}", None) for k in range(4)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=str(ROOT / "config" / "study.yaml"))
    ap.add_argument("--models", nargs="+", required=True)
    ap.add_argument("--out", default=str(ROOT / "runs" / "frame_calibration"))
    ap.add_argument("--no-puzzle", action="store_true", help="cue check: puzzle and question removed")
    a = ap.parse_args()
    cfg, mcfg, _ = load_config(a.config)
    specs = {s.id: s for s in expand_models(mcfg)}
    for mid in a.models:
        role = specs[mid].role
        if role not in ("control_modern", "control_web"):
            sys.exit(f"{mid} is role {role}: only modern control models may be used for frame calibration")
    items = load_items(ROOT / cfg["items"])
    practice = select(items, "practice")
    out = Path(a.out + ("_nopuzzle" if a.no_puzzle else ""))
    out.mkdir(parents=True, exist_ok=True)
    summary = {}
    it_opts = {it.id: it.options_list for it in practice}
    for mid in a.models:
        p = out / f"{mid}.jsonl"
        if p.exists():
            rows = [json.loads(l) for l in open(p)]
        else:
            m = load_backend(specs[mid])
            rows = []
            for it in practice:
                for name, triples in frames(it, a.no_puzzle):
                    lc = [m.logprob(c, o)[0] for c, o, _ in triples]
                    lu = [m.logprob(b, o)[0] if b is not None else 0.0 for _, o, b in triples]
                    nt = [len(o) for _, o, _ in triples]
                    rows.append({"model": mid, "item": it.id, "frame": name, "lp_cond": lc, "lp_uncond": lu, "n_char": nt})
            m.close()
            p.write_text("".join(json.dumps(r) + "\n" for r in rows))
        res = {}
        for name in sorted({r["frame"] for r in rows}):
            R = [r for r in rows if r["frame"] == name]
            lc = np.array([r["lp_cond"] for r in R]); lu = np.array([r["lp_uncond"] for r in R])
            nc = np.array([r["n_char"] for r in R])
            res[name] = {"n": len(R), "acc_pmi": float(np.mean(np.argmax(lc - lu, 1) == 0)),
                         "acc_raw": float(np.mean(np.argmax(lc, 1) == 0)),
                         "acc_per_char": float(np.mean(np.argmax(lc / nc, 1) == 0)),
                         # cue diagnostics: how often the PMI pick is the longest option, and
                         # the share of picks per displayed option slot (lettered frame only)
                         "pick_is_longest": float(np.mean(np.argmax(lc - lu, 1) == np.argmax(
                             np.array([[len(it_opts[r["item"]][k]) for k in range(4)] for r in R]), 1)))}
        summary[mid] = res
        print(mid, json.dumps(res, indent=1), flush=True)
    (out / "summary.json").write_text(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
