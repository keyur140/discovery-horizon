# FAQ and limitations

**Author:** KEYUR SHAILESHKUMAR PATEL, ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) Independent researcher  
*Conducted independently; not an official Brunel University London project.*

**Is it a problem that the locked items are public?** No. Every time-frozen model is pinned to
a past commit, so its weights cannot have seen them. Newer models could; they are not part of
this study.

**Who wrote the items?** An AI assistant (Claude) drafted them from cited public sources. The
author did not read them one by one (D41). They were screened by two modern models over nine
rounds, checked for leaks and surface cues, and the run-time validity rule drops any item the
modern controls fail.

**Why lettered A to D?** On practice items, the modern controls could only show what they know
in this format (OLMo 0.73, Qwen 0.89, against about 0.45 for every cloze format).

**What has not been done yet?** The confirmatory run on the 806 locked items, and the talkie
conversion check, which runs at its start. Ranke-4B was not released before registration and
is not part of the study.

**What if something goes wrong?** It is logged in `docs/ISSUES.md` and, after registration,
in `docs/DEVIATIONS.md`, and disclosed in the report.
