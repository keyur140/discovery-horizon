# Pre-freeze audit of the preregistration

**Author:** KEYUR SHAILESHKUMAR PATEL, ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) Independent researcher  
*Conducted independently; not an official Brunel University London project.*

Written by `PYTHONPATH=src python scripts/audit_prereg.py --write`. Every value is recomputed from the items, configs, code and logs; nothing is typed in by hand. No model is loaded and no model output on a locked item is read.

**Result: 96 of 96 checks pass.**

| check | result | value from the files |
|---|---|---|
| item ids unique | pass | 1012 items |
| prereg states the item count | pass | 1012 |
| prereg states the split | pass | 206 practice / 806 locked |
| field counts | pass | physics 262, chemistry 241, medicine/biology 273, invention/engineering 236 |
| each field at least 20% | pass | min share 0.233 |
| practice counts by field | pass | medicine/biology 59, invention 59, physics 45, chemistry 43 |
| decade counts | pass | 1880s 102, 1890s 102, 1900s 107, 1910s 112, 1920s 116, 1930s 121, 1940s 110, 1950s 136, 1960s 106 |
| discovery years inside 1880 to 1969 | pass | 1880 to 1969 |
| cross-field item count | pass | 4 |
| foresight count, cutoff 1875 | pass | all 139 / locked 106 |
| foresight count, cutoff 1899 | pass | all 138 / locked 109 |
| foresight count, cutoff 1913 | pass | all 251 / locked 198 |
| foresight count, cutoff 1930 | pass | all 215 / locked 165 |
| locked foresight sentence (2.5) | pass | Locked foresight items: 106 (cutoff 1875), 109 (1899), 198 (1913), 165 (1930) |
| power row, locked cutoff 1875 | pass | / 106 (locked, cutoff 1875) / 0.28 / 0.45 / 0.70 / 0.94 / |
| power row, locked cutoff 1899 | pass | / 109 (locked, cutoff 1899) / 0.28 / 0.44 / 0.70 / 0.94 / |
| power row, locked cutoff 1930 | pass | / 165 (locked, cutoff 1930) / 0.36 / 0.58 / 0.85 / 0.99 / |
| power row, locked cutoff 1913 | pass | / 198 (locked, cutoff 1913) / 0.43 / 0.67 / 0.91 / >0.99 / |
| no power row at an out-of-date item count | pass | none |
| power sentence for talkie-1930 | pass | talkie-1930 has 165 locked foresight items, giving 85% power to detect a true accuracy of 0.35 and 58% for 0.32 |
| cue baselines computed on the final items | pass | 1012 vs 1012 |
| cue table: longest_option | pass | file 0.2609, prereg 0.261 |
| cue table: shortest_option | pass | file 0.2538, prereg 0.254 |
| cue table: longest_words | pass | file 0.2540, prereg 0.254 |
| cue table: most_puzzle_words | pass | file 0.2395, prereg 0.239 |
| cue table: fewest_puzzle_words | pass | file 0.1984, prereg 0.198 |
| cue table: surface_classifier_cv | pass | file 0.2955, prereg 0.295 |
| only the surface classifier is above chance | pass | ['surface_classifier_cv'] |
| classifier p-value | pass | 0.0006 |
| most-commas guesser | pass | 0.2478 (ties split evenly) |
| audit sample size is 20% of the items | pass | 202 random of 1012 |
| audit sample stated | pass | 202 random + 1 flagged = 203 |
| every guesser-easy item is in the audit | pass | 1 items with odds >= 0.40 |
| static checks: 0 errors, 0 warnings | pass | 0 errors, 0 warnings, 1012 valid |
| audit log valid and every row decided | pass | {'auto_approve': 203} |
| revision log valid under audit rule v1 | pass | valid |
| duplicate drops | pass | 8 drop_duplicate rows |
| no dropped id is still in the items | pass |  |
| every repaired id that was not later dropped is in the items | pass |  |
| primary score lettered | pass |  |
| run seed | pass | 20261026 |
| conditions | pass |  |
| bootstrap resamples | pass |  |
| H4 one-sided | pass |  |
| wording variants | pass |  |
| precision check settings | pass |  |
| split = locked for the confirmatory run | pass |  |
| given-context secondary on | pass |  |
| min_k fraction | pass |  |
| chance 0.25 | pass |  |
| TOST margin 0.10 | pass |  |
| chatterbox own Holm family | pass |  |
| answer collapse > 95% | pass |  |
| known-answer gate: 30 items, p < .05 | pass |  |
| judge rules: >95% same score, AUC < 0.75, 40 items | pass |  |
| item validity: fewer than half of controls | pass |  |
| combined foresight rule has 4 parts | pass |  |
| H2 GEE formula | pass |  |
| H2 drops constant-outcome models (D40) and says so | pass |  |
| H3b uses all foresight rows (not the H2-filtered set) | pass | H3b data frame: F_all |
| H3b formula | pass |  |
| H3c formula | pass |  |
| H4 confirmatory family = debate, thought experiment | pass |  |
| H5 Fisher one-sided | pass |  |
| leak flag: post-cutoff probe > 0.5, p < .05 | pass |  |
| Min-K% drops top 10% | pass |  |
| close calls 0.05 nats | pass |  |
| H50 optimiser disagreement 0.05 years | pass |  |
| length warning 35% | pass |  |
| overlap warning > 2 | pass |  |
| split threshold 2^256/5 | pass |  |
| audit odds 0.40 | pass |  |
| temporal probe counts | pass | 96 dated events (1801 to 1989) with a true and a false ending (39 at or before 1875, 61 at or before 1913, 77 at or before 1930) |
| model timecapsule-1875-1.2b | pass | 1875, 1.2B |
| model typewriter-1913-7b-base | pass | 1913, 7.24B |
| model talkie-1930-13b-base | pass | 1930, 13.0B |
| model talkie-web-13b-base | pass | 2024, 13.0B |
| model chatterbox-1899-345m | pass | 1899, 0.345B |
| model chatterbox-1899-2.7b | pass | 1899, 2.7B |
| model olmo2-7b-modern | pass | 2024, 7.3B |
| model qwen2.5-7b-modern | pass | 2024, 7.6B |
| every enabled model (72) has an exact 40-hex revision matching prereg/pinned_revisions.json | pass | all match |
| StoriesLM ladder every year 1900 to 1958 | pass | 59 rungs |
| no stale text: Options are scored independently (cloze style), so | pass | the primary score is lettered (D31): options and letters are shown |
| no stale text: 1000 in v0.5 | pass | final v0.5 set has 1012 items |
| no stale text: draft v0.6 (21 Nov 2026) | pass | header date out of date |
| no stale text: audits the questions | pass | audit is the D41 automated audit, not an item-by-item reading |
| no stale text: the author audits them as above | pass | D41 |
| no stale text: [DECISION] | pass | unfilled decision marker |
| no stale text: TODO | pass | unfilled marker |
| no stale text: TBD | pass | unfilled marker |
| no stale text: [fill | pass | unfilled marker |
| no email address in any text file | pass | none |
| author name and ORCID in every source, config and doc file | pass | all present |
| delivered zip matches its .sha256 | pass | d829079d6df19158 |
| PACKAGE_MANIFEST.sha256 verifies | pass | ok |
