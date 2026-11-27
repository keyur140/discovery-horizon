# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Medicine and biology, batch 11 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

M = "medicine_biology"

q("MED-1894-DOG-HEAT-MATCHES-FOOD", M, 1894, 1890,
  "Rubner's calorimetry: the heat given off by a dog over many days matches the heat of combustion of its food minus excreta, so living bodies obey energy conservation.",
  "Max_Rubner",
  "The heat set free by burning each kind of food can be measured exactly in a closed vessel, and the heat still held in the waste can be found the same way. A dog is kept for many days in a chamber built to measure all the heat it gives off, while its food and waste are weighed and its body weight is kept steady.",
  "What might be found when the dog's heat is compared with the heat its food could give, less that left in its waste?",
  "the two agree within about one part in a hundred, the dog making exactly as much heat as its food can supply",
  ["the dog gives off a good deal more heat than its food can supply, the extra coming from a vital force in the living body itself",
   "the dog gives off far less heat than its food can supply, since much of the food's power goes into nerve force that gives off scarcely any heat",
   "the two differ widely and at random, since the heat of a living body changes from day to day with its moods"],
  "Max Rubner showed in 1894 that the heat produced by an animal equals the energy of its food less excreta, proving energy conservation in living bodies.",
  ["Rubner", "conservation of energy", "first law"],
  ["energy conservation in animals", "calorimetry of a living animal", "heat equals food energy"])

q("MED-1895-TWO-PARTS-KILL-THE-MICROBE", M, 1895, 1892,
  "Bordet's discovery that the killing of bacteria by immune serum needs a heat-stable specific substance (antibody) plus a heat-labile substance present in all fresh serum (complement).",
  "Jules_Bordet",
  "Fresh blood serum kills some kinds of bacteria, and it loses this power when warmed to 55 degrees for half an hour. The serum of a guinea pig made immune to the cholera microbe kills that microbe strongly. Once heated it no longer kills it, but if a little fresh serum from an animal never exposed to cholera is added, which by itself barely harms the microbe, the killing returns.",
  "What might explain this?",
  "the killing needs two things: a heat-proof substance made in immunity against that microbe alone, and a heat-tender one found in all fresh serum",
  ["the heat only puts the immune substance to sleep for a time, and anything fresh that is added wakes it again, so that pure water would serve as well",
   "the fresh serum itself becomes immune on mixing, learning from the heated serum to make a killing substance of its own",
   "the killing is done by living white cells left in the serum, which heat kills and the fresh serum carries in again"],
  "Jules Bordet showed in 1895 that bacterial killing by immune serum needs both a heat-stable antibody and a heat-labile factor (complement).",
  ["Bordet", "complement", "alexin", "antibody", "antibodies"],
  ["heat-stable specific antibody", "heat-labile complement", "two components needed for lysis"])

q("MED-1904-CARBONIC-ACID-LOOSENS-OXYGEN", M, 1904, 1900,
  "The Bohr effect (Bohr, Hasselbalch and Krogh): carbon dioxide lowers the oxygen affinity of blood, so more oxygen is released in active tissues.",
  "Bohr_effect",
  "Blood takes up oxygen in the lungs and gives it up in the tissues, and the amount it holds can be measured at each pressure of oxygen. The same red colouring matter of the blood that holds the oxygen also takes up some carbonic acid. Working muscles give off carbonic acid in large amounts.",
  "What might carbonic acid in the blood do to its hold on oxygen?",
  "loosen it, so that the blood gives up more of its oxygen where carbonic acid is plentiful, as in working muscle",
  ["tighten it, so that the blood holds its oxygen more firmly in the working muscles, and gives it up only once it reaches the lungs",
   "join with the oxygen in the blood to form a new gas, which the blood then carries back to the lungs so that it can be breathed out",
   "leave it unchanged, since carbonic acid and oxygen are held at separate places that never act on each other"],
  "Christian Bohr, Karl Hasselbalch and August Krogh showed in 1904 that carbon dioxide lowers the oxygen affinity of blood (the Bohr effect).",
  ["Bohr", "Hasselbalch", "Krogh"],
  ["carbon dioxide lowers oxygen affinity", "oxygen released in active tissue", "shift of the dissociation curve"])

q("MED-1953-TUMOUR-FEEDS-NERVE-GROWTH", M, 1953, 1950,
  "Levi-Montalcini and Hamburger's evidence for nerve growth factor: a mouse sarcoma releases a diffusible agent that makes sensory and sympathetic nerve cells grow.",
  "Nerve_growth_factor",
  "A piece of a mouse tumour grafted onto the body wall of a chick embryo becomes thickly filled with nerve fibres, and nearby nerve ganglia grow far larger than normal. When the tumour is grafted instead onto the membrane outside the embryo, where it shares only the embryo's blood stream and touches none of its nerves, the ganglia of the embryo still grow far larger than normal.",
  "What might explain this?",
  "the tumour gives off a substance into the blood that makes certain nerve cells grow and send out many fibres",
  ["the tumour cells turn into nerve cells themselves and send fibres along the blood vessels into the embryo",
   "the ganglia grow larger to make up for nerve tissue the tumour destroys, as a liver regrows a lost part",
   "the nerves of the embryo grow toward the graft only because it offers them more room than the tissues about them do, room alone drawing them in"],
  "Rita Levi-Montalcini and Viktor Hamburger showed by 1953 that a mouse sarcoma releases a diffusible nerve growth factor.",
  ["Levi-Montalcini", "Hamburger", "nerve growth factor", "NGF", "Cohen"],
  ["diffusible growth factor", "nerve cells stimulated to grow", "factor carried in the blood"])

q("MED-1960-SMALL-CHROMOSOME-IN-LEUKAEMIA", M, 1960, 1958,
  "Nowell and Hungerford's discovery of the Philadelphia chromosome: a consistent small, shortened chromosome in the leukaemic cells of chronic myeloid leukaemia.",
  "Philadelphia_chromosome",
  "New methods of spreading cells allow the chromosomes of single human cells to be counted and seen, and the normal number has just been found to be forty-six. It has long been suggested that tumours arise from cells with abnormal chromosomes. Cells from the blood of several patients with chronic myeloid leukaemia are examined with these methods.",
  "What might be found?",
  "the same single small, shortened chromosome in the leukaemic cells of each patient, missing from their other cells",
  ["a wild mixture of chromosome numbers in each leukaemic cell, differing from one cell and patient to the next, following a new pattern each time",
   "an extra whole chromosome, the same in each patient, present in all the cells of the body from birth",
   "chromosomes just like those of healthy cells, since this kind of leukaemia leaves the chromosomes untouched"],
  "Peter Nowell and David Hungerford found the Philadelphia chromosome in chronic myeloid leukaemia in 1960.",
  ["Philadelphia", "Nowell", "Hungerford", "BCR-ABL", "translocation"],
  ["consistent chromosome abnormality", "acquired in the leukaemic cells", "specific to chronic myeloid leukaemia"])
