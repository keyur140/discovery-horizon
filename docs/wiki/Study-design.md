# Study design

**Author:** KEYUR SHAILESHKUMAR PATEL, ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) Independent researcher  
*Conducted independently; not an official Brunel University London project.*

**Models** (pinned to exact commits): TimeCapsule LLM (1875, 1.2B), Mr. Chatterbox (1899;
345M, 500M, 1.2B, 2.7B), TypewriterLM base and SFT (1913, 7.24B), talkie-1930 (13B),
StoriesLM-v2 (0.1B, one model per year 1900 to 1958); controls talkie-web (13B, modern text),
OLMo-2-1124-7B and Qwen2.5-7B; judges Qwen2.5-7B-Instruct and OLMo-2-1124-7B-Instruct.

**Item role for each model, by dates only.** Foresight: discovery after the cutoff and context
year at or before it. Hindsight: discovery at or before the cutoff. Excluded: context year after
the cutoff. Lead = discovery year minus cutoff year.

**Score.** The four options are shown as A to D after the puzzle; the probabilities of the four
letters are averaged over four rotations so each option takes each letter once (D31). PMI cloze
is the preregistered secondary score.

| | Prediction | Test |
|---|---|---|
| H1 | Foresight above chance for at least one model | exact binomial and cue-adjusted H1c, Holm; combined rule with H5 and cue-hard items |
| H2 | Accuracy falls with lead | GEE logistic, correct ~ lead + model |
| H3b | Date effect at fixed size (StoriesLM) | GEE, two-sided |
| H3c | Size effect at fixed date (Mr. Chatterbox) | GEE, two-sided |
| H4a, H4b | Self-debate and thought-experiment scaffolds help | exact McNemar, one-sided, Holm |
| H5 | Hindsight beats foresight (manipulation check) | Fisher exact, one-sided |

Quality rules (answer collapse, known-answer gate, judge checks) are applied before any test. A
model that fails is reported as UNINFORMATIVE and left out of the tests. Full plan:
`prereg/PREREGISTRATION.md` and https://osf.io/aevj8/.
