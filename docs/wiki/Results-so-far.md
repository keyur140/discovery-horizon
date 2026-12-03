# Results so far: exploratory pilot (practice items only)

**Author:** KEYUR SHAILESHKUMAR PATEL, ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) Independent researcher  
*Conducted independently; not an official Brunel University London project.*

Run `pilot-all` (6 to 22 Nov 2026, re-analysed 27 Nov): 70 models (67 time-frozen) and 2
judges on the 100 v0.4 practice items, 9,956 rows, 9 of 9 self-checks, report SHA-256
`dec85991331609c09f99f4092e45a8d5ad888fff578e1c94b8842dbe779cd926`. It used the PMI score in
use at the time and 2 to 26 foresight items per model, so it tests no hypothesis.

- **No model met the combined foresight rule.** Closest: talkie-1930, 0.545 on 22 foresight
  items (Holm p 0.115); TypewriterLM-1913 base, 0.52 on 25 (Holm p 0.131).
- 45 of the 68 models checked by the quality rules passed; 23 (21 of them StoriesLM rungs)
  failed the known-answer gate.
- Judge agreement was low (quadratic kappa 0.23); judge scores are secondary.
- The modern controls got about half the old practice items wrong. That finding, not any
  time-frozen result, led to the rebuilt and screened benchmark (D30, D31).

Details: `docs/PILOT_RESULTS.md`, `runs/pilot-all/`.
