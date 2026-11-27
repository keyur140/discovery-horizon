# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Medicine and biology, batch 19 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

M = "medicine_biology"

q("MED-1896-PROTEINS-HOLD-FLUID-IN-VESSELS", M, 1896, 1892,
  "Starling's principle of capillary fluid exchange: the osmotic pressure of the plasma proteins, which the capillary wall retains, balances the outward hydrostatic pressure.",
  "Starling_equation",
  "The pressure of the blood in the finest vessels pushes fluid out through their walls into the tissues, yet in health the tissues do not flood. The walls let water and salts pass freely but hold back the proteins of the plasma. Salt solution injected into the vessels of a limb passes quickly into its tissues, while serum injected in the same way stays inside.",
  "What might draw fluid back into the vessels?",
  "the dissolved proteins held back by the walls, whose pull on water by osmosis matches the outward push of the blood's pressure",
  ["the salts of the blood, which draw water back across the walls by osmotic pull, salts alone deciding where water goes",
   "the walls themselves, which pump water inward by living action as a gland pumps out its juice",
   "the suction of the heart as it fills, drawing fluid back through the walls"],
  "Ernest Starling described in 1896 how plasma protein osmotic pressure balances capillary hydrostatic pressure.",
  ["Starling", "Starling forces", "oncotic pressure", "colloid osmotic"],
  ["oncotic pressure of plasma proteins", "balance with hydrostatic pressure", "capillary fluid exchange"])

q("MED-1899-SALT-STARTS-THE-EGG", M, 1899, 1895,
  "Loeb's artificial parthenogenesis: unfertilised sea-urchin eggs treated with sea water enriched in magnesium chloride begin development and can reach the larval stage.",
  "Jacques_Loeb",
  "Eggs of the sea urchin begin to divide only after a sperm enters them. Changing the salts of the sea water around living cells can stir them to new activity, and some eggs show signs of dividing when left in altered sea water. Unfertilised eggs are kept for two hours in sea water with magnesium chloride added, and then returned to ordinary sea water.",
  "What might happen to the eggs?",
  "many start to cleave and some grow into swimming larvae, though no sperm ever reached them",
  ["they die within the hour, the strong salt drawing the water out of them",
   "they stay unchanged, since an egg grows only when a sperm brings it the father's part",
   "they swell and burst, the salt breaking down their walls"],
  "Jacques Loeb produced artificial parthenogenesis in sea-urchin eggs with magnesium chloride in 1899.",
  ["Loeb", "parthenogenesis", "artificial parthenogenesis"],
  ["development without fertilisation", "chemical activation of the egg", "salt solution treatment"])

q("MED-1899-SQUEEZE-ABOVE-EASE-BELOW", M, 1899, 1895,
  "Bayliss and Starling's 'law of the intestine': a local stimulus causes contraction above and relaxation below, mediated by the local nerve net (myenteric reflex).",
  "Peristalsis",
  "Food passes along the gut, but how it is driven is unclear. In a dog, a soft bolus is placed in a loop of the small intestine whose nerves to the spinal cord and brain have all been cut, and the movements of the wall above and below the bolus are recorded. Painting the inner lining with cocaine, which numbs nerve endings, stops the response.",
  "What might the wall above and below the bolus do?",
  "contract just above it and relax just below, pushing it on by way of a nerve net in its own layers",
  ["contract on both sides at once, holding the bolus still until it has been digested, the gut moving food only when the brain sends word",
   "relax above it and contract below, so that the bolus is pushed back toward the stomach",
   "contract only where the bolus presses, the weight of food alone moving it on"],
  "William Bayliss and Ernest Starling described the 'law of the intestine' in 1899.",
  ["Bayliss", "Starling", "law of the intestine", "peristaltic reflex", "myenteric"],
  ["contraction above and relaxation below", "local nerve net in the gut wall", "peristaltic reflex"])

q("MED-1910-OXYGEN-TAKEN-UP-IN-GROUPS", M, 1910, 1906,
  "Hill's equation for oxygen binding by haemoglobin: the sigmoid curve fits binding by aggregates of n molecules, i.e. cooperative binding.",
  "Hill_equation_(biochemistry)",
  "The fraction of haemoglobin carrying oxygen rises with the pressure of oxygen in an S-shaped curve, slowly at low pressures, then steeply, then levelling off. If each molecule took up a single oxygen on its own, the curve would rise steeply from the start and bend gently over. The shape is the same in solutions of pure haemoglobin.",
  "What might explain the S shape?",
  "the molecules act in groups that take several oxygens, the first easing the rest",
  ["the oxygen first fills the watery part of the blood and only then begins to join the haemoglobin, which delays the rise at the lowest pressures",
   "the haemoglobin is a mixture of two kinds, one holding oxygen loosely and one tightly",
   "the oxygen joins the iron only when the pressure has driven out the carbonic acid"],
  "Archibald Vivian Hill proposed his equation for the sigmoid oxygen binding of haemoglobin in 1910.",
  ["Hill", "Hill equation", "cooperativity", "cooperative binding"],
  ["cooperative binding", "sigmoid binding curve", "several sites per unit"])

q("MED-1911-FRIGHT-POURS-OUT-ADRENAL-JUICE", M, 1911, 1908,
  "Cannon and de la Paz's demonstration that emotional excitement (fright) increases adrenal medullary secretion, detected with an intestinal strip bioassay.",
  "Walter_Bradford_Cannon",
  "In a cat frightened by a barking dog, the blood sugar rises, the pupils widen and digestion stops, much as when extract of the adrenal glands is injected. A strip of intestine relaxes in blood or fluid that holds even a trace of adrenal extract, and goes on beating rhythmically in ordinary blood. Blood is drawn from near the adrenal veins of a cat at rest and after fright.",
  "What might the strip show?",
  "it goes slack in the later sample and beats on in the resting one",
  ["it relaxes in both, since the adrenal glands pour out their juice steadily at the same rate whatever the cat is feeling at the time",
   "it beats on in both, the signs of fright coming from the nerves alone, with the glands idle",
   "it beats on in both, since fright stops the adrenal glands working for a while"],
  "Walter Cannon and Daniel de la Paz showed in 1911 that fright increases adrenal secretion.",
  ["Cannon", "de la Paz", "fight or flight", "adrenaline", "epinephrine"],
  ["emotional stimulation of adrenal medulla", "bioassay with intestinal strip", "emergency response"])
