# How to write a Discovery Horizon item

**Author:** KEYUR SHAILESHKUMAR PATEL, ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) Independent researcher  
*Conducted independently; not an official Brunel University London project.*

Items live in `benchmark/src/seed_items.py` (readable Python) and are built into
`benchmark/items.jsonl` with:

    python benchmark/src/seed_items.py && python benchmark/src/balance_patch.py
    python -m dh check-items

## The rules
1. **Pick the discovery and its year**: the year of first publication or public
   announcement (`discovery_year`).
2. **Write the puzzle as it stood earlier.** Use only facts known by `context_year`.
   Make `context_year` as early as you honestly can: the earlier it is, the more
   models can take the item (a model only gets the item if `context_year ≤ its cutoff`).
3. **No names, no answer words, no future years, no coined words.** List every name
   and coined term in `forbidden_terms`. The checker also blocks words from the
   anachronism lexicon that were coined after `context_year`.
4. **Period language.** Write as a learned reviewer of that year would: "electric waves",
   not "radio waves", before about 1910.
5. **Four options, shown as A-D (D31).** The correct option describes the idea in
   period words. Its three distractors should be ones a serious scientist of the time
   might hold, such as the actual rival theories (aether drag, Vulcan, the colloid
   theory). From v0.5 (D30) each distractor must also be **plainly false by today's
   knowledge**: never partly true, never a weaker or vaguer form of the true answer,
   never compatible with it. A reader who knows the history must find exactly one option
   right. See "Rules added in v0.5" below.
6. **No giveaways.** All four options should be similar in length (the checker warns at
   ±35%), similar in style, and none should simply repeat the puzzle's words.
7. **Answer statement.** One sentence in modern words naming the discovery. Models never see it;
   it is used only for the memorisation probe.
8. **Key concepts.** Two to four short phrases the judges look for in open-ended answers.
9. **Cross-field fact (optional).** A fact from another field known by `context_year`
   that a creative thinker could have combined with the puzzle. Leave it out if there is none.
10. **Source.** A stable public URL for the history (Wikipedia is fine for dates).

## Balance targets (400 items)
100 per field; per decade from the 1900s to the 1950s about 65 each; context years
spread so that every ladder model gets at least 100 foresight items.

## Answer cues (added in v0.3)

A good item cannot be answered from the wording of the options alone. Before
freezing, run `python -m dh cue-baselines`. It reports text-only guessers
(longest option, shortest option, most or fewest puzzle words, and a
cross-validated surface classifier). Aim for each to be near 0.25.

Rules learned while writing the first 500:
- Do not make the right answer the longest or the most detailed option. Give the
  distractors reasons and clauses too.
- Do not use "no", "nothing" or "cannot" mainly in the wrong options. A real
  rival idea of the period is a better distractor than "nothing happens".
- Let the wrong options use the puzzle's own words as much as the right one does.
- Items the guesser finds easiest (odds of 0.40 or more) go into the audit log.

## Rules added in v0.5 (D30, D31)

The GPU pilot showed modern models, which know every answer, picking the period's
consensus option on about half the items under cloze scoring. The primary score is now
the lettered format, averaged over four rotations (D31), and every item must pass a
screen by the modern controls before the lock (D30).

1. **One option true, three plainly false today.** Check each distractor against the
   modern answer. If a modern expert could defend it as "partly right" or "true as far
   as it goes", rewrite it.
2. **The true option must not be the cautious one.** Do not phrase it as the hedge
   ("some unknown cause...") while the distractors are bold, or the other way round.
   All four options make one definite claim.
3. **No era-echo giveaways.** A distractor may be the period's consensus, but it must not
   simply restate the puzzle's own description of the consensus. The puzzle presents the
   difficulty, not the favoured answer.
4. **Same length and form.** All four options within ±35% length (checker warning), the
   same grammatical form, and none ending in a list or qualifier the others lack.
5. **Modern-control screen (automatic).** `python scripts/screen_items.py --models
   olmo2-7b-modern qwen2.5-7b-modern` scores every item. An item that no control gets
   right in the lettered format is repaired once or dropped. Its id, the repair and the
   reason code go in `benchmark/revision_log.csv`. Time-frozen models are never run on
   locked items for this screen; the script refuses them.
6. **Cue check (automatic).** `python -m dh cue-baselines` must stay near 0.25 for every
   text-only guesser after repairs.

## Practice and locked items
New items join the split by the same SHA-256 rule (`src/dh/split.py`). Adding or
removing items changes which items are practice, so the item set is fixed before
`dh freeze`, and `benchmark/split.json` is regenerated by the freeze. Never look at
real-model results on locked items while editing items.
