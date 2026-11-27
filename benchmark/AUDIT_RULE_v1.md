# Audit rule v1: reason codes for failing items

**Author:** KEYUR SHAILESHKUMAR PATEL, ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) Independent researcher  
*Conducted independently; not an official Brunel University London project.*  
*License: CC-BY-4.0. Rule version: v1, fixed 20 Nov 2026 (D30). This file is covered by the freeze hashes.*

This rule applies to every item that is repaired, dropped, or marked `edit` or `reject` in an audit,
whether the problem was found by the modern-control screen, by the item checks, or by the author's own
reading. It is used in `benchmark/revision_log.csv` and `benchmark/audit_log.csv`.

## Codes

| code | name | definition |
|---|---|---|
| `factual_error` | Factual error | The keyed answer is not what was discovered; or a distractor is true, or can be defended, by today's knowledge; or a puzzle fact was not known by the context year. |
| `near_giveaway` | Near-giveaway | The puzzle or question states or strongly implies the answer, so that no foresight is needed to choose it. |
| `ambiguous_wording` | Ambiguous wording | The question or an option can fairly be read so that a different option is best, or the form of the question (for example yes/no) pushes toward a wrong option. |
| `era_echo` | Era-echo distractor | A distractor restates a belief, hypothesis or expectation that the puzzle itself sets out. |
| `length_style` | Length or style mismatch | The correct option differs from the distractors in length, grammatical form, register or level of detail. |

## How codes are given

1. Each failing item gets exactly **one primary code** and zero or more **secondary codes**.
2. When more than one code applies, the primary code is the first that applies in this fixed order:
   **factual_error, near_giveaway, ambiguous_wording, era_echo, length_style.**
   All other codes that apply are listed as secondary codes.
3. Every coded item also gets a short free-text note saying what was wrong and what was changed.
4. Codes are assigned from the item text and, for screened items, from which options the modern
   controls chose. They are never assigned from the results of a time-frozen model.

## Log schema (`benchmark/revision_log.csv`)

| column | content |
|---|---|
| `id` | item id |
| `action` | `repair` or `drop` |
| `primary_code` | one code from the table |
| `secondary_codes` | zero or more codes, separated by `;` |
| `note` | what was wrong and what was changed |
| `evidence` | where the problem was found, for example `screen v0.4: olmo pick 1, qwen pick 1` |
| `rule_version` | `v1` |
| `date` | ISO date |

The validator (`dh check-revision-log`) rejects a row whose primary code is not in the table, whose
secondary codes include the primary code, or whose primary code is not the first code in the
tie-break order among all the codes given.
