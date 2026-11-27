# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Single source of the author block. Reports, run records, hash files and the
data card all read it from here, so they always match."""

AUTHOR = {
    "name": "KEYUR SHAILESHKUMAR PATEL",
    "orcid": "https://orcid.org/0009-0008-5261-043X",
    "affiliations": [
        "MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK",
        "Independent researcher",
    ],
    "note": "Conducted independently; not an official Brunel University London project.",
}


def author_markdown() -> str:
    a = AUTHOR
    return (f"**Author:** {a['name']}, ORCID {a['orcid']}  \n"
            f"**Affiliations:** (1) {a['affiliations'][0]}; (2) {a['affiliations'][1]}  \n"
            f"*{a['note']}*")
