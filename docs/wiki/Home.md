# The Discovery Horizon

*A KP26 Research Lab project*

**Author:** KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent), ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) Independent researcher  
*Conducted independently; not an official Brunel University London project.*  
*KP26 Research Lab is the author's personal research name. It is not a registered company.*

**How many years ahead can a time-frozen language model see?**

Language models trained only on text written before a fixed date exist for 1875, 1899, 1913,
1930 and every year from 1900 to 1958. This study asks whether such a model can pick the next
real scientific discovery from four options, and how fast that ability fades with the number of
years to the discovery. Each model gets one number, the **discovery horizon H50**: the lead time
at which it is halfway between chance (0.25) and perfect.

| | |
|---|---|
| Preregistration | https://osf.io/aevj8/ · DOI [10.17605/OSF.IO/AEVJ8](https://doi.org/10.17605/OSF.IO/AEVJ8) (28 Nov 2026) |
| Code and benchmark | https://github.com/keyur140/discovery-horizon (version 0.6.0, commit b03e773) |
| Benchmark | 1012 discovery puzzles, 1880 to 1969: 206 practice, 806 locked |
| Status | Plan frozen and registered. Confirmatory run not started. No time-frozen model has seen a locked item. |
| Licences | Code MIT; benchmark and documents CC BY 4.0 |

## Pages
- [Benchmark](Benchmark.md): what an item is, how items were written, screened and checked
- [Study design](Study-design.md): models, item roles, hypotheses and tests
- [Results so far](Results-so-far.md): the exploratory pilot on practice items
- [Reproduce](Reproduce.md): commands to check and rerun everything
- [FAQ and limitations](FAQ.md)

**AI-use statement.** This project was built with help from Claude (Anthropic), an AI assistant, used through Claude Code. Claude wrote most of the code, drafted the benchmark questions, the preregistration and the documentation, and ran the checks and tests. KEYUR SHAILESHKUMAR PATEL made every research decision (marked as the author's decision in the preregistration), approved the automated audit of the questions (D41; the author did not read the items one by one), and takes full responsibility for the work. Claude is a tool, not an author.
