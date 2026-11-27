# Data card: the Discovery Horizon benchmark (v0.3.0)

**Author:** KEYUR SHAILESHKUMAR PATEL, ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) Independent researcher  
*Conducted independently; not an official Brunel University London project.*

**AI-use statement.** This project was built with help from Claude (Anthropic), an AI assistant, used through Claude Code. Claude wrote most of the code, drafted the benchmark questions, the preregistration and the documentation, and ran the checks and tests. KEYUR SHAILESHKUMAR PATEL made every research decision (marked as the author's decision in the preregistration), approved the automated audit of the questions (D41; the author did not read the items one by one), and takes full responsibility for the work. Claude is a tool, not an author.

**Licence:** CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/)  
**File:** `benchmark/items.jsonl`, 1012 items (v0.5), one JSON object per line  
**SHA-256 of `items.jsonl`:** recorded in `lock.json` at freeze time and in every run's `MANIFEST.sha256`. Check it with `sha256sum benchmark/items.jsonl`.

## What it is
1012 multiple-choice items. Each one is a real scientific discovery or invention, mostly made between 1900 and 1960 (range 1880 to 1965). The fields are physics, chemistry, medicine/biology, and invention/engineering. Each item describes what was known at a **context year** in period language, with no names and no answer words. It then asks what comes next. There are four options: the true next step and three rivals that were plausible at the time but are plainly false today (v0.5 rule, D30).

Counts by field: physics 262, chemistry 241, medicine/biology 273, invention/engineering 236.

Foresight items (discovery after the cutoff, context at or before it): 139 for a cutoff of 1875, 138 for 1899, 251 for 1913, and 215 for 1930.

**Practice and locked split.** An item is *practice* (for pilots) when SHA-256(`discovery-horizon/split/v1/` + id), read as a number, is below one fifth of the range (D32), so each item's side depends on its own id only; the others are *locked* (confirmatory tests only, opened by a matching preregistration lock). 206 practice, 806 locked; the practice ids are in `split.json`. Locked foresight items: 106 (1875), 109 (1899), 198 (1913), 165 (1930).

**Temporal probes.** `temporal_probes.jsonl` holds 96 dated events (1801 to 1989), each with a true and a false ending. They check for leaks after a model's cutoff and, before it, serve as known-answer items for the quality gate.

## Fields of each item
`id`, `field`, `discovery_year`, `context_year`, `discovery`, `source`, `puzzle`, `question`, `stem`, `options` (`correct`, `distractors`), `answer_statement`, `forbidden_terms`, `key_concepts`, `cross_field_context`, `notes`.

Only `puzzle`, `question`, `stem`, the options and (in one condition) `cross_field_context` are shown to models. `answer_statement` is used only for the memorisation probe.

## How it was made
- **Drafting and audit:** an AI writing assistant (Claude, Anthropic) drafted the items from public sources, mainly Wikipedia articles listed in `source`, following `AUTHORING.md`. Each discovery appears once (duplicate check, D38).
- **Modern-control screen (D30, D34):** before the lock, every item was scored by two modern models (OLMo-2-7B, Qwen2.5-7B; lettered score). An item both got wrong was repaired once or dropped; nine rounds, every change logged in `revision_log.csv` under audit rule v1 (`AUDIT_RULE_v1.md`). Every final item passed in its final wording. No time-frozen model read a locked item.
- **Audit (D41):** a seeded random 20% of items plus every flagged item (203 items) was drawn for an author audit. The author instead approved the set on the basis of the automated checks and the nine-round modern-control screen, without reading items one by one; the 203 rows are recorded in `audit_log.csv` as `auto_approve` (hashed in the lock), so anyone can audit that sample. **Limitation:** no human expert has read every item; errors in AI-drafted items are possible and are guarded against by the screen and the run-time validity rule.
- **Static checks** (`python -m dh check-items`):
  - No forbidden term, no year after the context year, and no word first used after the context year (`anachronism_lexicon.csv`).
  - Warnings for length cues and wording-overlap cues.
  - Frozen state: 0 errors, 0 warnings.
- **Text-only guessers** (`python -m dh cue-baselines`, results in `cue_baselines.json`):
  - Picking the longest option scores 0.261, the shortest 0.254, the one with the longest words 0.254.
  - A cross-validated surface classifier scores 0.295, where chance is 0.25.
  - The study's co-primary H1c test counts only accuracy beyond each item's guesser odds.

## Intended use
The intended use is measuring how far ahead language models trained only on text before a cutoff date can anticipate later discoveries. The study plan is in `prereg/PREREGISTRATION.md`.

## Known limits
- **Distractors:** the distractors were written for this benchmark. Where possible they follow real rival ideas of the period.
- **Lexicon dates:** the dates in the anachronism lexicon are approximate.
- **Language and sources:** the items are in English and lean on English-language sources.
- **Modern-control exclusion:** an item is excluded from analysis if most modern control models get it wrong. This rule is preregistered.
- **Human data:** the benchmark contains no personal data and involved no human participants.

## How to cite
See `CITATION.cff` and the "How to cite" section of `README.md`.
