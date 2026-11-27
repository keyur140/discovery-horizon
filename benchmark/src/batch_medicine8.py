# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Medicine and biology, batch 8 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md.
Draft: every item needs author audit and the modern-control screen."""
from common import q

M = "medicine_biology"

q("MED-1884-GERM-STAYS-POISON-SPREADS", M, 1884, 1880,
  "Loeffler's finding that the diphtheria bacillus stays in the throat while the disease's damage elsewhere comes from a circulating poison.",
  "Friedrich_Loeffler",
  "In children dying of the throat disease with a grey membrane, a rod-shaped germ is found in great numbers in the membrane. Yet the heart and the nerves are also damaged, often fatally, and the germ cannot be found in the heart, the nerves or the blood.",
  "How might the germ harm parts of the body where it is not found?",
  "it stays in the throat and makes a poison that is carried by the blood to the heart and nerves",
  ["it spreads through the whole body soon after death, so it must be sought there at once",
   "it does no harm itself, the heart and nerves being damaged by the fever that goes with the disease",
   "it harms the heart and nerves by the swelling of the throat, which cuts off their air"],
  "Friedrich Loeffler identified the diphtheria bacillus in 1884 and proposed that a toxin causes its distant effects.",
  ["Loeffler", "Löffler", "diphtheria toxin", "toxin", "Corynebacterium"],
  ["bacterial toxin", "local infection with distant damage", "toxin carried in the blood"])

q("MED-1891-HALF-EGG-MAKES-WHOLE-LARVA", M, 1891, 1889,
  "Driesch's experiment: each of the first two cells of a sea-urchin embryo, separated, develops into a complete small larva.",
  "Hans_Driesch",
  "It has been proposed that the egg contains a fixed plan, each part of which passes to a particular cell at each division, and when one of the first two cells of a frog's egg was killed with a hot needle, the other formed only half an embryo. The eggs of sea urchins can be shaken in sea water until their first two cells fall apart, both still alive.",
  "What might each separated cell grow into?",
  "a whole larva of half the usual size, complete in every part, since each cell keeps the power to form the whole animal",
  ["half a larva only, the right or the left half, since each cell holds only the part of the plan it received at division",
   "nothing at all, since a cell parted from its partner dies at once and can grow no further in any sea water",
   "a shapeless clump of cells only, since the plan of the animal is held by the contact between the two cells"],
  "Hans Driesch showed in 1891 that each of the first two sea-urchin blastomeres can form a whole larva.",
  ["Driesch", "regulative development", "totipotent", "totipotency"],
  ["regulative development", "each blastomere can form a whole embryo", "totipotency"])

q("MED-1907-ACID-OF-TIRED-MUSCLE", M, 1907, 1899,
  "Fletcher and Hopkins's finding that lactic acid builds up in muscle contracting without oxygen and disappears when oxygen is supplied.",
  "Frederick_Gowland_Hopkins",
  "Earlier workers disagreed on whether muscles form lactic acid at all, since it forms rapidly in cut muscle while it is being handled. Using ice-cold alcohol to stop all change at once, two physiologists measured it in frog muscles at rest, after being stimulated till tired in nitrogen, and after resting in oxygen.",
  "What might they have found?",
  "little acid in rested muscle, much after work without oxygen, and the acid gone again after rest in oxygen",
  ["much acid in rested muscle, less after work without oxygen, since work burns the acid stored in muscle",
   "the same small amount in every case, since lactic acid forms only after death and never at all in working muscle",
   "acid only after rest in oxygen, since oxygen itself turns the muscle's sugar directly into lactic acid"],
  "Walter Fletcher and Frederick Gowland Hopkins showed in 1907 how lactic acid forms in muscle without oxygen.",
  ["Fletcher", "Hopkins", "anaerobic", "glycolysis"],
  ["lactic acid forms without oxygen", "removed in recovery with oxygen", "anaerobic muscle metabolism"])

q("MED-1948-WHICH-CELLS-MAKE-ANTIBODY", M, 1948, 1945,
  "Fagraeus's demonstration that plasma cells produce antibodies.",
  "Plasma_cell",
  "Antibodies appear in the blood some days after a germ or a foreign substance is injected, but no one knows which cells make them. Cells that make much protein are rich in the nucleic acid of the ribose kind. The liver makes most proteins of the blood plasma, and pieces of spleen, liver and blood can now be kept alive in glass.",
  "Which cells might make the antibodies?",
  "a large white cell that multiplies in the spleen and lymph glands after injection, rich in ribose nucleic acid",
  ["the red blood cells, which take up the injected substance from the blood and give out antibody as they slowly wear out",
   "the liver cells, which make most proteins of the blood plasma and are rich in the ribose nucleic acid, so they make antibody too",
   "the small white cells that eat germs, which turn the remains of the germs they have eaten directly into antibody"],
  "Astrid Fagraeus showed in 1948 that plasma cells produce antibodies.",
  ["Fagraeus", "plasma cell", "plasma cells", "B cell"],
  ["plasma cells secrete antibody", "antibody production in lymphoid tissue", "in vitro antibody formation"])

q("MED-1962-GUT-CELL-NUCLEUS-MAKES-FROG", M, 1962, 1958,
  "Gurdon's nuclear transfer: a nucleus from a differentiated tadpole gut cell, placed in an enucleated egg, can produce a normal adult frog.",
  "John_Gurdon",
  "Nuclei taken from early frog embryos and put into eggs whose own nucleus has been removed can grow into normal tadpoles. Nuclei from later embryos do so less often, and it has been concluded that, as cells become specialised, their nuclei lose for ever the power to direct a whole animal. A worker uses the gut cells of a feeding tadpole, which are fully specialised.",
  "What might the nuclei of such gut cells do in an emptied egg?",
  "some can still direct the growth of an entire healthy frog, so the specialised nucleus keeps every needed instruction",
  ["all of them fail to direct any growth, since a specialised nucleus has lost the parts of its threads it has stopped using",
   "some can direct the growth of gut tissue only, since the nucleus keeps the instructions for its own type of cell",
   "all of them form normal frogs as readily as the earliest nuclei do, since every nucleus stays the same throughout development"],
  "John Gurdon showed in 1962 that nuclei from specialised tadpole gut cells can give rise to normal frogs.",
  ["Gurdon", "cloning", "clone", "somatic cell nuclear transfer"],
  ["nuclear reprogramming", "differentiated nuclei keep full genetic information", "cloning by nuclear transfer"])
