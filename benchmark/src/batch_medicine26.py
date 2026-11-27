# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Medicine and biology, batch 26 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

M = "medicine_biology"



q("MED-1914-EXCEPTIONAL-DAUGHTERS-CARRY-EXTRA", M, 1914, 1913,
  "Bridges's non-disjunction: exceptional white-eyed daughters from white female x red male crosses in Drosophila are XXY, both X chromosomes from the mother, proving genes lie on the X.",
  "Calvin_Bridges",
  "In the fruit fly, white eye is carried on the X chromosome; females have two X chromosomes and males one X with a Y. A white-eyed mother crossed with a red-eyed father normally gives red-eyed daughters and white-eyed sons, but in some strains about one fly in two thousand is an exception, a white-eyed daughter or a red-eyed son. The chromosomes of the exceptional white-eyed daughters can be examined under the microscope.",
  "What might their chromosomes show?",
  "two X chromosomes and a Y as well, both X taken from the mother",
  ["two X chromosomes like any female, the white eye having come from a fresh mutation in the father's X",
   "a single X and a Y, the exceptional flies being males that have been turned female in body",
   "one X chromosome alone, the daughters lacking their father's X altogether"],
  "Calvin Bridges showed in 1914 that exceptional white-eyed daughters carry two maternal X chromosomes and a Y.",
  ["Bridges", "nondisjunction", "non-disjunction"],
  ["chromosome theory of heredity", "non-disjunction"])

q("MED-1919-OILY-FOOD-SAVES-PUPPY-BONES", M, 1919, 1918,
  "Mellanby's rickets experiments: puppies on an oatmeal diet developed rickets, prevented by cod-liver oil and butter but much less by lard or vegetable oils, pointing to a fat-soluble accessory factor.",
  "Edward_Mellanby",
  "Puppies kept indoors on a diet of oatmeal, separated milk, rice and a little salt grow but develop rickets, with soft, bent bones. The diet can be made richer in fat by adding one of several fats in equal amounts, cod-liver oil, butter, lard or linseed oil, while all else stays the same.",
  "How might the different fats affect the rickets?",
  "cod-liver oil prevents it well and butter fairly well, while the other two give scant protection against the bending",
  ["every fat protects about equally, rickets being a matter of too little fat in the diet as a whole",
   "each fat leaves the rickets as it was, the disease coming from confinement indoors",
   "lard and linseed oil protect best and cod-liver oil worst, its strong taste putting the puppies off their food"],
  "Edward Mellanby found in 1919 that cod-liver oil and butter prevent rickets in puppies while lard and vegetable oils do little.",
  ["Mellanby", "vitamin D", "calciferol"],
  ["fat-soluble antirachitic factor", "dietary rickets"])
