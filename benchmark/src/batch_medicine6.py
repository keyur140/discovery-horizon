# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Medicine and biology, batch 6 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md.
Draft: every item needs author audit and the modern-control screen."""
from common import q

M = "medicine_biology"

q("MED-1886-ROOT-SWELLINGS-TAKE-NITROGEN", M, 1886, 1880,
  "Hellriegel and Wilfarth's demonstration that legumes fix atmospheric nitrogen through the bacteria of their root nodules.",
  "Nitrogen_fixation",
  "Peas, beans and clover enrich the soil with nitrogen, while wheat and barley exhaust it. Grown in pots of sand washed free of all nitrogen, peas often thrive and gain much nitrogen, though at other times they starve. Their roots bear small swellings, and the plants that thrive are always those whose roots bear them.",
  "Where might the peas get their nitrogen?",
  "from the air, through living germs in the root swellings, which take up the free nitrogen and pass it to the plant",
  ["from the deeper sand, since their long roots reach the traces of nitrogen salts that wheat roots cannot reach",
   "from the rain, which brings down nitrogen salts that peas alone among crops are able to take up through the leaf",
   "from the air, taken in through the leaves by the plant itself, the root swellings being only a disease of the root"],
  "Hermann Hellriegel and Hermann Wilfarth showed in 1886 that legumes fix nitrogen through their root nodules.",
  ["Hellriegel", "Wilfarth", "rhizobium", "Rhizobium", "nodule bacteria"],
  ["biological nitrogen fixation", "root nodule bacteria", "legume symbiosis"])

q("MED-1890-SOIL-GERMS-MAKE-NITRATE", M, 1890, 1880,
  "Winogradsky's isolation of nitrifying bacteria that oxidise ammonia to nitrite and nitrate, living on inorganic matter.",
  "Sergei_Winogradsky",
  "Manure and sewage spread on soil give up their nitrogen as ammonia, which is turned within weeks into saltpetre, the form plants use best. The change stops in soil treated with chloroform vapour, and starts again when a little fresh soil is added. Yet no germ known will grow in the usual broth and do it.",
  "What might turn the ammonia into saltpetre?",
  "living germs of the soil that draw their energy from this very change and need no food of the usual kind",
  ["the oxygen of the air acting directly on the ammonia, the chloroform only shutting out the air",
   "the roots of plants growing in the soil, which give out an acid that slowly burns the ammonia into saltpetre",
   "the clay of the soil acting as a contact substance, which chloroform coats over and so makes useless for a time"],
  "Sergei Winogradsky isolated the nitrifying bacteria in 1890.",
  ["Winogradsky", "nitrification", "Nitrosomonas", "Nitrobacter", "chemosynthesis"],
  ["nitrifying bacteria", "chemosynthesis", "bacteria live on inorganic energy sources"])

q("MED-1893-TICKS-CARRY-CATTLE-FEVER", M, 1893, 1880,
  "Theobald Smith and Kilborne's demonstration that Texas cattle fever is a blood parasite transmitted by ticks.",
  "Theobald_Smith",
  "Cattle driven north from the southern ranges stay healthy themselves, yet northern cattle that later graze the same fields fall ill and die of a fever that destroys their blood, though the two herds never touch. Southern cattle are always covered with ticks, and a small parasite is found inside the red blood cells of the sick beasts.",
  "How might the fever be passed from the southern cattle to the northern?",
  "by the ticks, whose young hatched out on the pasture carry the parasite into the blood of the cattle they bite",
  ["by a poison in the grass, left by the droppings of southern cattle, which the northern cattle eat with it",
   "by the breath of the southern cattle, which leaves the fever lingering in the air over the fields for many weeks",
   "by the water of the ponds, in which the parasite lives after the southern cattle have drunk and waded in it"],
  "Theobald Smith and Fred Kilborne showed in 1893 that Texas cattle fever is transmitted by ticks.",
  ["Theobald Smith", "Kilborne", "Babesia", "babesiosis"],
  ["tick-borne transmission", "arthropod vector", "blood parasite"])

q("MED-1894-GLAND-EXTRACT-RAISES-PRESSURE", M, 1894, 1890,
  "Oliver and Schäfer's discovery that extract of the adrenal medulla powerfully raises blood pressure.",
  "Adrenaline",
  "Patients whose two small glands lying on the kidneys have been destroyed by disease grow weak, their skin darkens, and their pulse is feeble; they die within a few years. Extracts of the thyroid gland have recently cured the disease that follows the loss of that gland. A physician injects an extract of the inner part of these glands from a calf into a dog.",
  "What might the extract do to the dog's blood pressure?",
  "it raises the pressure sharply within moments, by narrowing the small arteries and quickening the heart",
  ["it lowers the pressure sharply within moments, by widening the small arteries and slowing the heart",
   "it does nothing to the pressure, since the glands act only on the colour of the skin of the body",
   "it raises the pressure only after some weeks, by slowly building up the strength of the heart muscle"],
  "George Oliver and Edward Schäfer showed in 1894 that adrenal medulla extract raises blood pressure.",
  ["adrenaline", "epinephrine", "Oliver", "Schäfer", "Schafer"],
  ["adrenal medulla hormone", "vasoconstriction", "raises blood pressure"])

q("MED-1954-RATS-PRESS-FOR-BRAIN-CURRENT", M, 1954, 1950,
  "Olds and Milner's discovery of brain reward sites: rats repeatedly self-stimulate the septal area.",
  "Brain_stimulation_reward",
  "Fine wires can now be fixed in the brain of a living rat so that a weak current can be passed to one small region while the animal moves freely. Some regions, when stimulated, make the animal stop and turn away from what it is doing. A rat is placed in a box where pressing a lever sends a brief current through a wire fixed deep in the front of its brain.",
  "What might the rat do?",
  "it may press the lever thousands of times an hour, as if the current were a strong reward",
  ["it presses the lever once and then avoids it, since any current in the brain is felt as pain and avoided",
   "it ignores the lever, since the front of the brain is without feeling of any kind",
   "it presses the lever only when hungry, the current reaching the brain through the gut"],
  "James Olds and Peter Milner discovered brain-stimulation reward in rats in 1954.",
  ["Olds", "Milner", "pleasure centre", "pleasure center", "reward centre", "reward center"],
  ["brain reward system", "intracranial self-stimulation", "septal area"])
