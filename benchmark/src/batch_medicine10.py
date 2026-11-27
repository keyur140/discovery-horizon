# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Medicine and biology, batch 10 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md.
Draft: every item needs author audit and the modern-control screen."""
from common import q

M = "medicine_biology"

q("MED-1909-COLOUR-FROM-THE-MOTHER-ONLY", M, 1909, 1900,
  "Correns's discovery of non-Mendelian (plastid, maternal) inheritance of leaf variegation in Mirabilis jalapa.",
  "Carl_Correns",
  "The laws of heredity found with peas, lately brought to light again, show that each parent gives an equal share of each character to the offspring. The four-o'clock plant has branches with green, white or mottled leaves on the same plant. Flowers on each kind of branch can be crossed with pollen from each other kind.",
  "How might leaf colour be passed on in such crosses?",
  "the seedlings take the colour of the branch that bore the seed, whatever the pollen, so the character passes through the mother only",
  ["the seedlings follow the rule of the peas, showing green and white in the ratio of three to one in the second generation of the cross",
   "the seedlings take the colour of the branch that gave the pollen, whatever the seed parent, so it passes through the father alone each time",
   "the seedlings show colours at random, unrelated to either parent, since leaf colour is set by the soil and not inherited"],
  "Carl Correns described maternal (non-Mendelian) inheritance of leaf variegation in 1909.",
  ["Correns", "plastid", "cytoplasmic inheritance", "maternal inheritance", "non-Mendelian"],
  ["maternal inheritance", "inheritance outside the nucleus", "plastid inheritance"])

q("MED-1918-STRETCHED-HEART-BEATS-HARDER", M, 1918, 1910,
  "The Frank-Starling law: the more the heart is filled and stretched in diastole, the more forcefully it contracts.",
  "Frank%E2%80%93Starling_law",
  "The heart's output rises and falls to match the blood returned by the veins, even in a heart cut off from all its nerves in the dog heart-lung preparation. Muscle fibres of the frog give a stronger twitch when they are stretched before stimulation, up to a limit. In this preparation the amount of blood returned to the heart can be set at will.",
  "How might the nerveless heart match its output to the blood returned?",
  "the more blood fills it and stretches its walls, the more forcibly it contracts, so it pumps out what it receives",
  ["it beats faster when more blood returns, each beat as strong as before, the walls pumping the same each time",
   "it cannot match its output at all without its nerves, the extra blood pooling in the veins until the heart fails",
   "it contracts more weakly when overfilled, since stretching always weakens every kind of muscle fibre"],
  "Ernest Starling formulated the law of the heart in 1918, building on Otto Frank's work.",
  ["Starling", "Frank", "Frank-Starling", "law of the heart"],
  ["length-tension relationship", "preload sets stroke volume", "intrinsic regulation of the heart"])

q("MED-1952-VIRUS-CARRIES-GENES-BETWEEN-GERMS", M, 1952, 1950,
  "Zinder and Lederberg's discovery of transduction: a bacterial virus (phage) carries genes from one Salmonella strain to another.",
  "Transduction_(genetics)",
  "Two strains of a typhoid-like germ, each unable to make a different food substance, are grown on the two sides of a U-shaped tube separated by a filter that holds back all germs. After some hours, germs able to make both substances appear on one side. Adding the enzyme that destroys free nucleic acid does not stop this, but the filter lets through the bacterial viruses that infect these germs.",
  "What might carry the hereditary character across the filter?",
  "the bacterial viruses, which pick up a piece of the hereditary material of one strain and carry it into the other",
  ["free nucleic acid of the first strain, which passes through the filter and enters the second strain as in pneumococcus",
   "contact between the germs through the filter, which is not tight enough to stop the germs touching each other",
   "a change caused by the food given to the second strain, the very same change happening even without the first strain"],
  "Norton Zinder and Joshua Lederberg discovered phage-mediated transduction in 1952.",
  ["transduction", "Zinder", "Lederberg", "phage"],
  ["transduction", "virus-mediated gene transfer", "genetic exchange in bacteria"])

q("MED-1954-CARRIERS-RESIST-MALARIA", M, 1954, 1950,
  "Allison's evidence that sickle-cell carriers are protected against falciparum malaria, explaining the gene's high frequency.",
  "Sickle_cell_trait",
  "A gene that causes a severe, often fatal anaemia in those who inherit it from both parents is carried by up to a third of people in some parts of Africa, far more than new changes in genes could maintain. Carriers with one copy are mostly healthy. The gene is common in hot, low-lying regions where malaria is severe, and rare in the highlands.",
  "What might keep the gene so common?",
  "carriers with one copy resist severe malaria better than others, so where malaria is common they survive and leave more children",
  ["the gene is common only because these peoples marry close kin, since marriage within the family keeps any gene common",
   "the gene is caused by the malaria itself, the parasite changing the blood of each person it infects, so that it is not inherited at all",
   "the gene is new and is spreading by chance alone, and will become rare again within a few generations whatever the climate"],
  "Anthony Allison showed in 1954 that the sickle-cell trait protects against malaria.",
  ["Allison", "heterozygote advantage", "balanced polymorphism", "sickle"],
  ["heterozygote advantage", "malaria resistance in carriers", "balancing selection"])
