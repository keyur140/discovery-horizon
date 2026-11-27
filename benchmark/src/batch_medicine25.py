# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Medicine and biology, batch 25 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

M = "medicine_biology"



q("MED-1937-CHICK-TISSUE-TAMES-THE-VIRUS", M, 1937, 1936,
  "Theiler and Smith's 17D strain: yellow fever virus long cultured in chick embryo tissue without nervous tissue lost both its liver and much of its brain virulence yet still immunised monkeys.",
  "Max_Theiler",
  "Yellow fever virus kills monkeys by attacking the liver, and passed repeatedly through mouse brains it loses much of its power against the liver but becomes more dangerous to the nervous system. The virus can also be grown in flasks of minced chick embryo tissue, and one line has been kept going through many dozens of transfers in embryo tissue from which the brain and spinal cord were removed.",
  "What might this long-cultured virus do when injected into monkeys?",
  "cause only a mild fever and leave them immune to the wild virus, its power against liver and brain both lost",
  ["kill them by attacking the brain, the virus having grown steadily fiercer against nerve tissue with every transfer",
   "kill them by attacking the liver just like virus taken fresh from a patient, the long culture leaving it as it was",
   "pass through harmlessly and leave them unprotected, having lost all power to grow in an animal"],
  "Max Theiler and Hugh Smith found in 1937 that virus long cultured in brainless chick embryo tissue was attenuated yet still immunised.",
  ["Theiler", "17D"],
  ["attenuated live vaccine", "serial passage in culture"])
