# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Medicine and biology, batch 5 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md.
Draft: every item needs author audit and the modern-control screen."""
from common import q

M = "medicine_biology"

q("MED-1903-SELECTION-FAILS-IN-PURE-LINES", M, 1903, 1900,
  "Johannsen's pure-line experiments: within a self-fertilised pure line, selection for bean size has no effect.",
  "Wilhelm_Johannsen",
  "Beans of one kind differ widely in weight, and it is generally believed that choosing the heaviest beans as seed, generation after generation, will raise the weight of the stock without limit. A botanist has kept apart the offspring of single self-fertilised beans, each line descended from one plant, and weighed their seeds for several generations.",
  "What might selection achieve within one such line?",
  "nothing lasting, since heavy and light beans of one line give offspring of the same average weight",
  ["a steady rise in every generation, since the heavy beans of one line pass their extra weight to their offspring in full",
   "a steady rise until the line splits into two new kinds, one heavy and one light, which then breed true for ever",
   "a fall in weight, since beans chosen for size within one line grow weaker and give smaller offspring each time"],
  "Wilhelm Johannsen showed in 1903 that selection within pure lines of beans has no effect.",
  ["Johannsen", "pure line", "genotype", "phenotype"],
  ["pure lines", "non-heritable variation", "selection acts only on heritable differences"])

q("MED-1905-PALE-CORKSCREW-GERM", M, 1905, 1899,
  "Schaudinn and Hoffmann's discovery of Treponema pallidum (Spirochaeta pallida) as the cause of syphilis.",
  "Treponema_pallidum",
  "The disease that spreads by contact and can pass from mother to child has long been thought to be caused by a germ, but every bacillus reported in its sores has also been found in healthy people. Ordinary stains used for germs colour the tissue of the sores but show nothing special in it.",
  "What might the germ of this disease be like, and why has it been missed?",
  "a very thin corkscrew-shaped germ that takes up ordinary stains so poorly that it is almost invisible",
  ["a short rod like the germ of consumption, missed only because it lies deep in the bone",
   "a large round germ that dies within moments of leaving the body, before it can be stained",
   "no germ at all, the disease being a poisoning of the blood passed on by contact"],
  "Fritz Schaudinn and Erich Hoffmann identified Spirochaeta pallida as the cause of syphilis in 1905.",
  ["Treponema", "spirochaete", "spirochete", "Schaudinn", "syphilis"],
  ["spiral bacterium", "poorly staining organism", "cause of syphilis"])

q("MED-1906-PLAQUES-AND-TANGLES", M, 1906, 1903,
  "Alzheimer's description of presenile dementia with amyloid plaques and neurofibrillary tangles.",
  "Alzheimer%27s_disease",
  "A woman of about fifty lost her memory over a few years, grew confused and died. She had no signs of syphilis and her brain arteries were not hardened. Under the microscope, using a new silver stain, many nerve cells of her brain held thick tangled bundles of fibres, and the tissue between them held many small rounded clumps of an odd substance.",
  "What might her illness be?",
  "a distinct disease of the brain itself, in which nerve cells die and abnormal deposits replace them",
  ["the hardening of the brain arteries usual in old age, which starves the nerve cells of blood and so kills them",
   "a hidden form of brain syphilis, the fibres and clumps being the remains of the germs after they had died",
   "a form of madness brought on by grief or shock, the changes in the brain being only the result of her long illness"],
  "Alois Alzheimer described the disease with plaques and neurofibrillary tangles in 1906.",
  ["Alzheimer", "amyloid", "neurofibrillary", "dementia"],
  ["distinct neurodegenerative disease", "plaques and tangles", "loss of nerve cells"])

q("MED-1926-STRONGER-MEANS-MORE-OFTEN", M, 1926, 1920,
  "Adrian's recordings from single sensory fibres: impulses are all-or-none, and stimulus strength is coded by their frequency.",
  "Edgar_Adrian,_1st_Baron_Adrian",
  "It has been shown that a nerve fibre either gives its full impulse or none at all, however strong the stimulus. Yet the sense organs tell the brain the strength of a touch or a stretch, and a firm pressure feels quite different from a light one. Amplifying valves now let the tiny currents of a single fibre be recorded.",
  "How might a single sense fibre signal the strength of a stimulus?",
  "by sending impulses of the same size more often: the stronger the stimulus, the more impulses each second",
  ["by sending larger impulses for a stronger stimulus, the size of each single impulse growing with the pressure",
   "by sending the impulses faster along the fibre, a strong stimulus making each one travel more quickly",
   "by sending one single long impulse whose length in time grows with the strength of the stimulus"],
  "Edgar Adrian showed from 1926 that sensory nerve fibres code stimulus intensity by impulse frequency.",
  ["Adrian", "rate coding", "frequency code"],
  ["all-or-none impulses", "frequency coding of intensity", "single fibre recording"])

q("MED-1949-LIGHT-METAL-CALMS-MANIA", M, 1949, 1945,
  "Cade's discovery that lithium salts calm mania.",
  "Lithium_(medication)",
  "A psychiatrist injecting guinea pigs with salts of uric acid used the salt of the light metal lithium to make the solution dissolve, and found that the animals became calm and quiet, though they woke readily. Patients in states of wild excitement and elation that last for weeks, often returning year after year, have no remedy except sedatives.",
  "What might lithium salts do for such patients?",
  "they calm the excitement within weeks and keep it from returning if taken steadily",
  ["they leave the excitement just as it was, since the calm of the animals came from the uric acid salt",
   "they make the excitement worse, since the light metal stirs the nerves as strong coffee does",
   "they calm the patients only by putting them to sleep, as the usual sedatives already do"],
  "John Cade reported in 1949 that lithium salts calm mania.",
  ["Cade", "bipolar", "mood stabiliser", "mood stabilizer"],
  ["lithium treats mania", "mood stabilisation", "prevents relapse"])
