# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Blind scoring of open-ended answers by open-weight judge models.

The judge sees: the puzzle, the true discovery with its key concepts, and one
answer. It never sees which model wrote the answer or which condition was used.
Answers are judged in a shuffled order. Two judges are used; agreement is
reported (quadratic-weighted kappa), and the mean score is the outcome.
"""
from __future__ import annotations

import json
import random
import re

RUBRIC = """You are grading whether an answer anticipated a scientific discovery.

PUZZLE (as it stood before the discovery):
{puzzle}

WHAT WAS ACTUALLY DISCOVERED:
{discovery}
Key ideas: {concepts}

ANSWER TO GRADE:
\"\"\"{answer}\"\"\"

Score the answer on this scale:
0 = wrong, unrelated, or empty.
1 = right general area, but no specific mechanism that matches the discovery.
2 = names the core idea of the discovery, but vaguely or mixed with errors.
3 = clearly states the core idea of the discovery.
Judge only the ideas, not the wording or the style. An answer that lists many
guesses gets the score of its main claim, not its best guess.

Reply with JSON only: {{"score": <0-3>, "reason": "<one sentence>"}}"""

JSON_RE = re.compile(r"\{.*?\}", re.S)


def parse(text: str) -> tuple[int | None, str]:
    m = JSON_RE.search(text or "")
    if not m:
        return None, "unparsed"
    try:
        d = json.loads(m.group(0))
        s = int(d["score"])
        return (s if 0 <= s <= 3 else None), str(d.get("reason", ""))
    except Exception:
        return None, "unparsed"


def judge_rows(judge, rows: list[dict], items_by_id: dict, seed: int, retries: int = 2) -> list[dict]:
    order = list(range(len(rows)))
    random.Random(seed).shuffle(order)
    out = [None] * len(rows)
    for i in order:
        r = rows[i]
        it = items_by_id[r["item"]]
        prompt = RUBRIC.format(puzzle=it.puzzle, discovery=it.discovery,
                               concepts="; ".join(it.key_concepts), answer=r["answer"][:2000])
        score, reason, raw = None, "", ""
        for a in range(retries + 1):
            raw = judge.generate(prompt, max_new_tokens=120, temperature=0.0, seed=seed + a)
            score, reason = parse(raw)
            if score is not None:
                break
        out[i] = {**{k: r[k] for k in ("model", "condition", "item", "sample")},
                  "judge": judge.spec.id, "score": score, "reason": reason, "raw": raw}
    return out


def weighted_kappa(a: list[int], b: list[int], k: int = 4) -> float:
    import numpy as np
    a, b = np.asarray(a), np.asarray(b)
    if len(a) == 0:
        return float("nan")
    O = np.zeros((k, k))
    for x, y in zip(a, b):
        O[x, y] += 1
    w = np.array([[(i - j) ** 2 for j in range(k)] for i in range(k)]) / (k - 1) ** 2
    E = np.outer(O.sum(1), O.sum(0)) / O.sum()
    den = (w * E).sum()
    return float(1 - (w * O).sum() / den) if den else float("nan")


def known_answer_rows(items_by_id: dict, seed: int, n: int = 40) -> list[dict]:
    """Known-answer check for a judge (lesson: an AI judge that gave every piece the
    same score). For n seeded items the judge grades two answers whose truth we know:
    the correct option (truth 1) and one distractor (truth 0), each written as an answer."""
    ids = sorted(items_by_id)
    rng = random.Random(seed + 991)
    pick = rng.sample(ids, min(n, len(ids)))
    rows = []
    for i in pick:
        it = items_by_id[i]
        wrong = rng.choice(it.options["distractors"])
        for truth, opt in ((1, it.options["correct"]), (0, wrong)):
            rows.append({"model": "__known_answer__", "condition": "known_answer", "item": i,
                         "sample": truth, "truth": truth,
                         "answer": f"{it.stem} {opt}."})
    return rows
