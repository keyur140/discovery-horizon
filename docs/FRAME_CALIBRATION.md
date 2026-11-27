# Frame calibration (D30), 20 Nov 2026

**Author:** KEYUR SHAILESHKUMAR PATEL, ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) Independent researcher  
*Conducted independently; not an official Brunel University London project. Analysis prepared with Claude (Anthropic) as a tool.*

This run used the 100 practice items and modern models only (OLMo-2-7B, Qwen2.5-7B, talkie-web-13B). No time-frozen model was used. Kaggle 2x T4, bf16, script `scripts/frame_calibration.py`.

## Accuracy: share of 100 items where the true option scores highest (guessing = 0.25)

| Frame | OLMo | Qwen | talkie-web | Both controls wrong |
|---|---|---|---|---|
| F0 period stem, PMI (current registered frame) | 0.45 | 0.37 | 0.39 | 48 |
| F1 baseline includes the question, PMI | 0.49 | 0.50 | 0.44 | 44 |
| F2 "in the years that followed, it was established that" | 0.41 | 0.44 | 0.39 | n/a |
| F3 options listed, then cloze (best scoring) | 0.49 | 0.50 | 0.38 | n/a |
| **F4 lettered A-D, letter after "Answer:"** | **0.73** | **0.89** | **0.55** | **10** |

None of the cloze frames gets the controls much above 50%. Only the lettered format lets them use what they know.

## Cue checks on F4

1. **Without the puzzle**, OLMo scores 0.51 and Qwen 0.58. This is **knowledge, not a surface cue**. A modern model knows that, for example, energy quanta are real, so it can pick the true option from the options alone. With the puzzle shown, 25 (OLMo) and 31 (Qwen) more items become right, and only 3 and 0 items get worse. A time-frozen model lacks that knowledge, so the right surface-cue tests are (a) the text-only guessers (`dh cue-baselines`, already near 0.25) and (b) the time-frozen models run without the puzzle, on practice items only.
2. **Letter position.** The seeded shuffle happened to put the true answer at A in 40 of 100 items, against 25 expected. OLMo and Qwen pick each letter evenly (20-30 each). talkie-web picks A 45 times and B only 4 times, so it has a letter bias that the uneven layout rewards. **Fix:** score each item in all 4 rotations (the true answer at A, B, C and D once each) and average. Position then cannot help any model.
3. **Longest option.** The pick matches the longest option 20-38% of the time without the puzzle (chance 25%). There is no strong length cue.

## The issue for the author

Switching from PMI cloze to lettered MCQ changes the main measurement. Small time-frozen models (StoriesLM 0.1B, Chatterbox 345M) may not handle a lettered question at all, so they would score at chance because of the format, not because of what they know. A format gate would handle this: a model is scored on lettered items only if it passes the known-answer probe in the lettered format.
