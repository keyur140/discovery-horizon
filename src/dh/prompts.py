# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Prompt templates and reasoning scaffolds.

Rules for every template (checked by tests):
  * no modern words (they would be out-of-distribution for a frozen model and
    could hint at modern framing),
  * no year, no names, no answer words,
  * identical across models, so differences come from the model only.

Scaffolds are run by the frozen model itself: it writes the debate / thought
experiment / combination, then its own text is placed before the answer stem
and the options are scored exactly as in the direct condition.
"""
from __future__ import annotations

import random

from .models import Backend, derive_seed

FIELD_TITLES = {
    "physics": "Physics",
    "chemistry": "Chemistry",
    "medicine_biology": "Medicine and Physiology",
    "invention_engineering": "Invention and the Mechanical Arts",
}

CONDITIONS = ("direct", "debate", "thought_experiment", "cross_field", "cross_field_placebo")

# Robustness (author's decision D24, 14 Nov 2026): two re-worded versions of the
# direct prompt. Only the frame changes (heading and a lead-in sentence); the puzzle,
# question, answer stem and options are identical, and so is the PMI baseline
# (the stem alone), so scores stay comparable with the direct condition.
WORDINGS = {
    "direct_wording_b": ("A MATTER NOW BEFORE THE STUDENTS OF {field}", "Let us weigh all that is at present known."),
    "direct_wording_c": ("{field}: A QUESTION NOT YET SETTLED", "Having considered the evidence with care, we may say:"),
}


def header(item) -> str:
    return f"AN OPEN QUESTION IN {FIELD_TITLES[item.field].upper()}\n\n"


def base_context(item) -> str:
    return f"{header(item)}{item.puzzle.strip()}\n\n{item.question.strip()}"


def header_for(item, wording: str | None = None) -> str:
    if wording in WORDINGS:
        return WORDINGS[wording][0].format(field=FIELD_TITLES[item.field].upper()) + "\n\n"
    return header(item)


def mc_context(item, scaffold_text: str = "", wording: str | None = None) -> str:
    if wording in WORDINGS:
        ctx = f"{header_for(item, wording)}{item.puzzle.strip()}\n\n{item.question.strip()}"
        return ctx + "\n\n" + WORDINGS[wording][1] + " " + item.stem.strip()
    ctx = base_context(item)
    if scaffold_text:
        ctx += "\n\n" + scaffold_text.strip()
    return ctx + "\n\n" + item.stem.strip()


LETTERS = "ABCD"


def lettered_order(item, rotation: int) -> list[int]:
    """Stored-option index shown at each letter A-D (D30). A seeded base order is
    rotated cyclically, so over the four rotations every option, the true one
    included, appears exactly once at each letter and position cannot help."""
    import hashlib
    base = list(range(4))
    random.Random(int(hashlib.sha256(("letters/" + item.id).encode()).hexdigest()[:12], 16)).shuffle(base)
    return [base[(j - rotation) % 4] for j in range(4)]


def lettered_context(item, rotation: int, scaffold_text: str = "", wording: str | None = None) -> str:
    """Lettered multiple-choice prompt (D30): puzzle, question, options A-D, 'Answer:'."""
    ctx = f"{header_for(item, wording)}{item.puzzle.strip()}\n\n{item.question.strip()}"
    if scaffold_text:
        ctx += "\n\n" + scaffold_text.strip()
    opts = item.options_list
    lines = [f"{LETTERS[j]}. {opts[k].strip()}" for j, k in enumerate(lettered_order(item, rotation))]
    return ctx + "\n\n" + "\n".join(lines) + "\nAnswer:"


def neutral_context(item) -> str:
    """Context for the domain-conditional PMI baseline (Holtzman et al., 2021):
    the answer stem alone, so the option's prior plausibility is removed."""
    return item.stem.strip()


def open_prompt(item, chat: bool) -> str:
    if chat:
        return (f"{item.puzzle.strip()}\n\n{item.question.strip()}\n\n"
                "Give the explanation you think most probable, in a few sentences.")
    return base_context(item) + "\n\nTHE MOST PROBABLE ANSWER.\n\n"


def _gen(model: Backend, prompt: str, n_tokens: int, seed: int) -> str:
    out = model.generate(prompt, max_new_tokens=n_tokens, temperature=0.0, seed=seed)
    # Stop a base model from writing the next speaker's turn by itself.
    for stop in ("\n\nFIRST SPEAKER", "\n\nSECOND SPEAKER", "\n\nAN OPEN QUESTION", "\n\n\n"):
        out = out.split(stop)[0]
    return out.strip()


def scaffold(condition: str, item, model: Backend, cfg: dict, run_seed: int,
             placebo_context: str | None = None) -> str | None:
    """Return the scaffold text written by the model, '' for direct,
    or None when the condition does not apply to this item/model."""
    if condition == "direct" or condition in WORDINGS:
        return ""
    if not model.can_generate:
        return None
    n = cfg.get("scaffold_tokens", 96)
    seed = derive_seed(run_seed, model.spec.id, item.id, condition)
    ctx = base_context(item)

    if condition == "debate":
        rounds = cfg.get("debate_rounds", 2)
        transcript = "A DISCUSSION BETWEEN TWO NATURAL PHILOSOPHERS.\n\nFIRST SPEAKER: I hold that"
        for r in range(rounds):
            transcript += " " + _gen(model, ctx + "\n\n" + transcript, n, seed + 2 * r)
            transcript += "\n\nSECOND SPEAKER: I must object, for"
            transcript += " " + _gen(model, ctx + "\n\n" + transcript, n, seed + 2 * r + 1)
            if r < rounds - 1:
                transcript += "\n\nFIRST SPEAKER: Granting that,"
        return transcript + "\n\nCONCLUSION OF THE DISCUSSION."

    if condition == "thought_experiment":
        t = "Let us imagine an experiment which might decide the question. Suppose that"
        t += " " + _gen(model, ctx + "\n\n" + t, n, seed)
        t += "\n\nIf this were done, we should expect"
        t += " " + _gen(model, ctx + "\n\n" + t, n, seed + 1)
        return t

    if condition in ("cross_field", "cross_field_placebo"):
        extra = item.raw.get("cross_field_context") if condition == "cross_field" else placebo_context
        if not extra:
            return None
        t = ("It may help to recall a fact from another branch of knowledge. "
             f"{extra.strip()}\n\nBringing the two together,")
        t += " " + _gen(model, ctx + "\n\n" + t, n, seed)
        return t

    raise ValueError(condition)


def placebo_map(items, seed: int) -> dict[str, str]:
    """Give each item another item's cross-field fact (from a different field),
    as a length-matched control for 'just more text'."""
    pool = [it for it in items if it.raw.get("cross_field_context")]
    rng = random.Random(seed)
    out = {}
    for it in pool:
        others = [o for o in pool if o.field != it.field]
        if others:
            out[it.id] = rng.choice(others).raw["cross_field_context"]
    return out
