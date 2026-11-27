# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Benchmark items: loading, schema validation and static leak checks.

An item is one discovery, written as the puzzle that was open before it.
Only the model-facing fields (puzzle, question, stem, options,
cross_field_context) are ever shown to a frozen model. The answer fields
(discovery, answer_statement, key_concepts) are only for scoring.
"""
from __future__ import annotations

import csv
import json
import hashlib
import re
from dataclasses import dataclass, field
from pathlib import Path

import jsonschema

FIELDS = ("physics", "chemistry", "medicine_biology", "invention_engineering")

ITEM_SCHEMA = {
    "type": "object",
    "required": [
        "id", "field", "discovery", "discovery_year", "context_year", "source",
        "puzzle", "question", "stem", "options", "answer_statement",
        "forbidden_terms", "key_concepts",
    ],
    "additionalProperties": False,
    "properties": {
        "id": {"type": "string", "pattern": "^[A-Z]{3}-[0-9]{4}-[A-Z0-9-]+$"},
        "field": {"enum": list(FIELDS)},
        "discovery": {"type": "string", "minLength": 5},
        "discovery_year": {"type": "integer", "minimum": 1880, "maximum": 1970},
        "context_year": {"type": "integer", "minimum": 1700, "maximum": 1970},
        "source": {"type": "string", "minLength": 5},
        "puzzle": {"type": "string", "minLength": 40},
        "question": {"type": "string", "minLength": 10},
        "stem": {"type": "string", "minLength": 5},
        "options": {
            "type": "object",
            "required": ["correct", "distractors"],
            "additionalProperties": False,
            "properties": {
                "correct": {"type": "string", "minLength": 5},
                "distractors": {"type": "array", "minItems": 3, "maxItems": 3,
                                "items": {"type": "string", "minLength": 5}},
            },
        },
        "answer_statement": {"type": "string", "minLength": 10},
        "forbidden_terms": {"type": "array", "minItems": 1, "items": {"type": "string"}},
        "key_concepts": {"type": "array", "minItems": 1, "items": {"type": "string"}},
        "cross_field_context": {"type": "string"},
        "notes": {"type": "string"},
    },
}

MODEL_FACING = ("puzzle", "question", "stem", "cross_field_context")
YEAR_RE = re.compile(r"\b(1[5-9][0-9]{2}|20[0-9]{2})\b")
WORD_RE = re.compile(r"[a-z]+")
STOP = set("""a an the of and or to in on for by with as at from is are was were be been being that this these
those it its which who whom whose what when where why how not no nor but if then than so such into upon
there their they them he she his her we our you your one some any all each may might can could would should
will shall do does did has have had more most less very also only same other""".split())


@dataclass
class Item:
    raw: dict
    id: str = field(init=False)

    def __post_init__(self):
        self.id = self.raw["id"]

    def __getattr__(self, k):
        try:
            return self.raw[k]
        except KeyError as e:
            raise AttributeError(k) from e

    @property
    def options_list(self) -> list[str]:
        """Correct option first. Options are scored independently (cloze style),
        so their order never reaches the model."""
        return [self.raw["options"]["correct"], *self.raw["options"]["distractors"]]

    def model_facing_text(self) -> str:
        parts = [self.raw.get(k, "") for k in MODEL_FACING] + self.options_list
        return "\n".join(p for p in parts if p)


def load_items(path: str | Path) -> list[Item]:
    items = []
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            line = line.strip()
            if not line or line.startswith("//"):
                continue
            try:
                items.append(Item(json.loads(line)))
            except json.JSONDecodeError as e:
                raise ValueError(f"{path}:{n}: bad JSON: {e}") from e
    return items


def load_lexicon(path: str | Path) -> list[tuple[str, int]]:
    """Anachronism lexicon: term, first_year (approximate first attestation)."""
    out = []
    with open(path, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            out.append((row["term"].strip().lower(), int(row["first_year"])))
    return out


def _term_re(term: str) -> re.Pattern:
    return re.compile(r"(?<![a-z])" + re.escape(term.lower()) + r"(?![a-z])")


def _content_words(text: str) -> set[str]:
    return {w for w in WORD_RE.findall(text.lower()) if w not in STOP and len(w) > 2}


def check_item(item: Item, lexicon: list[tuple[str, int]]) -> tuple[list[str], list[str]]:
    """Static leak / quality checks. Returns (errors, warnings).

    Errors make an item ineligible. Warnings are reported and reviewed.
    """
    errors, warns = [], []
    r = item.raw
    try:
        jsonschema.validate(r, ITEM_SCHEMA)
    except jsonschema.ValidationError as e:
        return [f"schema: {e.message}"], []

    if r["context_year"] >= r["discovery_year"]:
        errors.append("context_year must be earlier than discovery_year")

    facing = {k: r.get(k, "") for k in MODEL_FACING}
    facing["option:correct"] = r["options"]["correct"]
    for i, d in enumerate(r["options"]["distractors"]):
        facing[f"option:distractor{i}"] = d

    # L1a: answer words (names, coined terms) must never reach the model.
    for term in r["forbidden_terms"]:
        rx = _term_re(term)
        for k, text in facing.items():
            if rx.search(text.lower()):
                errors.append(f"forbidden term '{term}' appears in {k}")

    # L1b: no year later than the context year may be mentioned.
    for k, text in facing.items():
        for y in YEAR_RE.findall(text):
            if int(y) > r["context_year"]:
                errors.append(f"year {y} > context_year appears in {k}")

    # L1c: anachronistic vocabulary (word coined after the context year).
    for term, first in lexicon:
        if first > r["context_year"]:
            rx = _term_re(term)
            for k, text in facing.items():
                if rx.search(text.lower()):
                    errors.append(f"anachronism '{term}' (first ~{first}) in {k}")

    # Q1: length cue. The correct option should not stand out by length.
    lens = [len(o) for o in item.options_list]
    if lens[0] > 1.35 * max(lens[1:]) or lens[0] < 0.65 * min(lens[1:]):
        warns.append(f"length cue: correct={lens[0]} distractors={lens[1:]}")

    # Q2: lexical cue. Correct option should not copy the puzzle more than distractors do.
    pw = _content_words(r["puzzle"] + " " + r["question"])
    ov = [len(_content_words(o) & pw) for o in item.options_list]
    if ov[0] > max(ov[1:]) + 2:
        warns.append(f"lexical overlap cue: correct={ov[0]} distractors={ov[1:]}")

    # Q3-Q5: option rules of v0.5 (benchmark/AUTHORING.md; D33, D34, D36).
    opts = item.options_list
    neg = [k for k, o in enumerate(opts) if _NEG_RE.search(o)]
    if neg:
        warns.append(f"negation in option(s) {neg} (0 = correct)")
    if r["id"] not in _v04_ids():  # v0.5 rules; the v0.4 items keep their own wording
        cm = [o.count(",") for o in opts]
        if cm[0] > max(cm[1:]):
            warns.append(f"comma cue: correct={cm[0]} distractors={cm[1:]}")
        target = int(hashlib.sha256(("lenrank/" + r["id"]).encode()).hexdigest(), 16) % 4
        rank = sum(len(d) > lens[0] for d in opts[1:])
        if rank != target:
            warns.append(f"seeded length rank: {rank} distractors longer than the correct option, target {target} (D33)")
    return errors, warns


_NEG_RE = re.compile(r"\b(no|not|nothing|never|cannot|none)\b", re.I)
_V04 = None


def _v04_ids():
    """Ids of the 500 v0.4 items, which keep their own option lengths (D33)."""
    global _V04
    if _V04 is None:
        p = Path(__file__).resolve().parents[2] / "benchmark" / "archive" / "items_v0.4.0.jsonl"
        _V04 = {json.loads(l)["id"] for l in open(p, encoding="utf-8")} if p.exists() else set()
    return _V04


def check_all(items: list[Item], lexicon) -> dict:
    report = {"n_items": len(items), "errors": {}, "warnings": {}, "duplicates": []}
    seen = set()
    for it in items:
        if it.id in seen:
            report["duplicates"].append(it.id)
        seen.add(it.id)
        e, w = check_item(it, lexicon)
        if e:
            report["errors"][it.id] = e
        if w:
            report["warnings"][it.id] = w
    report["n_valid"] = len(items) - len(report["errors"])
    return report


def eligible(item: Item, cutoff_year: int) -> str:
    """Role of an item for a model with this cutoff.

    foresight : discovery after the cutoff, and every fact in the puzzle is
                from on/before the cutoff (true vantage point).
    hindsight : discovery on/before the cutoff (positive control: model may know it).
    excluded  : puzzle uses facts newer than the cutoff (would inject the future).
    """
    if item.discovery_year <= cutoff_year:
        return "hindsight"
    if item.context_year <= cutoff_year:
        return "foresight"
    return "excluded"
