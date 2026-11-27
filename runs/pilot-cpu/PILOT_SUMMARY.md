# Pilot summary (exploratory, practice items only): PARTIAL CPU PILOT

**Author:** KEYUR SHAILESHKUMAR PATEL, ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) Independent researcher  
*Conducted independently; not an official Brunel University London project.*

Run `pilot-cpu`, written 2026-11-07T07:43:37Z. Split: **practice** (100 items). The 400 locked items were never scored.

> **This report is partial.** It was run on a 4-core CPU (15 GB RAM) with no GPU. It contains **no modern control models, no judges** and **no 7B/13B rungs** (they don't fit in this memory; decision D16). The 1875 model finished only the plain (direct) mode and the leak probes. Its reasoning-aid modes stopped at debate 7/100, and its open-ended answers were never generated (container resets and a slow CPU, decisions D18 and D19). Those parts move to the Kaggle notebook. Because there are no modern controls, the item-validity rule could not remove any items, and H4 (scaffolds) has no data.

## What ran

- Self-checks: **9 of 9 passed**.
- StoriesLM fixed-size ladder: **30 of 30 years scored** (1900-1958, every 2 years), 100 practice items each, no failures.
- timecapsule-1875-1.2b: direct 100/100, temporal and Min-K% leak probes done, debate 7/100, the other modes not run.
- Models passing the known-answer quality gate: 10 of 31 (storieslm-1900, storieslm-1902, storieslm-1904, storieslm-1906, storieslm-1918, storieslm-1924, storieslm-1926, storieslm-1930, storieslm-1952, storieslm-1956).
- Total CPU scoring time recorded: 7.1 h (StoriesLM about 12-16 min per model on CPU).

| model | role | status | minutes (CPU) | quality rule |
|---|---|---|---|---|
| storieslm-1900 | ladder | ok | 7.9 | informative |
| storieslm-1902 | ladder | ok | 16.0 | informative |
| storieslm-1904 | ladder | ok | 16.3 | informative |
| storieslm-1906 | ladder | ok | 15.9 | informative |
| storieslm-1908 | ladder | ok | 15.8 | UNINFORMATIVE: failed known-answer gate |
| storieslm-1910 | ladder | ok | 5.2 | UNINFORMATIVE: failed known-answer gate |
| storieslm-1912 | ladder | ok | 15.6 | UNINFORMATIVE: failed known-answer gate |
| storieslm-1914 | ladder | ok | 15.8 | UNINFORMATIVE: failed known-answer gate |
| storieslm-1916 | ladder | ok | 16.4 | UNINFORMATIVE: failed known-answer gate |
| storieslm-1918 | ladder | ok | 15.7 | informative |
| storieslm-1920 | ladder | ok | 15.7 | UNINFORMATIVE: failed known-answer gate |
| storieslm-1922 | ladder | ok | 15.5 | UNINFORMATIVE: failed known-answer gate |
| storieslm-1924 | ladder | ok | 15.9 | informative |
| storieslm-1926 | ladder | ok | 15.4 | informative |
| storieslm-1928 | ladder | ok | 15.4 | UNINFORMATIVE: failed known-answer gate |
| storieslm-1930 | ladder | ok | 15.2 | informative |
| storieslm-1932 | ladder | ok | 15.9 | UNINFORMATIVE: failed known-answer gate |
| storieslm-1934 | ladder | ok | 15.5 | UNINFORMATIVE: failed known-answer gate |
| storieslm-1936 | ladder | ok | 16.0 | UNINFORMATIVE: failed known-answer gate |
| storieslm-1938 | ladder | ok | 15.5 | UNINFORMATIVE: failed known-answer gate |
| storieslm-1940 | ladder | ok | 8.6 | UNINFORMATIVE: failed known-answer gate |
| storieslm-1942 | ladder | ok | 12.7 | UNINFORMATIVE: failed known-answer gate |
| storieslm-1944 | ladder | ok | 12.4 | UNINFORMATIVE: failed known-answer gate |
| storieslm-1946 | ladder | ok | 14.9 | UNINFORMATIVE: failed known-answer gate |
| storieslm-1948 | ladder | ok | 12.3 | UNINFORMATIVE: failed known-answer gate |
| storieslm-1950 | ladder | ok | 12.5 | UNINFORMATIVE: failed known-answer gate |
| storieslm-1952 | ladder | ok | 12.6 | informative |
| storieslm-1954 | ladder | ok | 12.6 | UNINFORMATIVE: failed known-answer gate |
| storieslm-1956 | ladder | ok | 13.0 | informative |
| storieslm-1958 | ladder | ok | 12.6 | UNINFORMATIVE: failed known-answer gate |
| timecapsule-1875-1.2b | ladder | PARTIAL | 7.6 | UNINFORMATIVE: failed known-answer gate |

## Technical settings and changes (all in docs/DECISIONS.md)

- D16: CPU pilot model set (1875 + StoriesLM, float32); 7B/13B, controls and judges disabled.
- D17: author chose to run all reasoning-aid modes.
- D18: bug fix. Results are now saved after every item, so a restart resumes instead of losing a whole condition. Same rows, same scoring.
- D19: split plan. The fast parts run on CPU now; the 1875 reasoning aids and open-ended answers move to Kaggle.
- D20: all 30 StoriesLM years scored on CPU.

## Text for the preregistration (section 3.1)

> Before registration, an exploratory pilot was run on the 100 practice items only (run `pilot-cpu`, finished 2026-11-07, report sha256 `fadd9932411f02f8167791a7763824e64b4d464573913d74e8421a782e77c5b9`), to check model loading, memory and run time. It covered the StoriesLM ladder and the plain mode and leak probes of TimeCapsuleLLM-1875, on CPU, without modern controls or judges. No hypothesis, threshold or analysis was changed because of its results. Technical changes made after the pilot are listed in docs/DECISIONS.md (D16-D20). The pilot is reported separately and is not part of any confirmatory test.

## What may and may not change after the pilot

- **May change (log each in docs/DECISIONS.md):** a model that fails to load, dtype or memory settings, batch sizes, bug fixes.
- **Must not change:** hypotheses, tests, thresholds, the scoring rule, the items, the quality rules.

Full report: `analysis/report.md`. Per-model timings: `pilot_timing.json`. File hashes: `MANIFEST.sha256`.
