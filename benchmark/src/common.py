# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Shared helper for writing items compactly. See ../AUTHORING.md for the rules."""
ST = "The most probable answer is that"
ITEMS = []
W = "https://en.wikipedia.org/wiki/"


def q(id, field, dy, cy, discovery, source, puzzle, question, correct, distractors,
      answer, forbidden, concepts, cross=None, stem=ST):
    r = dict(id=id, field=field, discovery_year=dy, context_year=cy, discovery=discovery,
             source=source if source.startswith("http") else W + source,
             puzzle=puzzle, question=question, stem=stem,
             options={"correct": correct, "distractors": list(distractors)},
             answer_statement=answer, forbidden_terms=list(forbidden), key_concepts=list(concepts),
             notes="draft v0.2; needs author audit")
    if cross:
        r["cross_field_context"] = cross
    ITEMS.append(r)
