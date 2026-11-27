# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Medicine and biology, batch 21 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

M = "medicine_biology"


q("MED-1896-FEVER-SERUM-CLUMPS-THE-GERM", M, 1896, 1895,
  "Widal's serum diagnosis of typhoid: the serum of a typhoid patient agglutinates typhoid bacilli, building on Gruber and Durham's agglutination of bacteria by immune serum.",
  "Widal_test",
  "Serum from an animal made immune to a germ, mixed with a broth of that germ, stops the germs moving and gathers them into clumps, while other kinds of germ go on swimming freely. Typhoid fever is hard to tell from other fevers in its first weeks, and growing its germ from the patient is slow and often fails. A patient's serum is mixed with a broth of the typhoid germ in about the second week of a fever.",
  "What might be seen?",
  "the germs gather into clumps when the fever is typhoid, and swim on when it is another fever, giving an early test",
  ["the germs gather into clumps in every fever alike, since the serum of anyone who is sick clumps any germ it meets, so the clumping tells only that the patient is ill",
   "the germs clump only months after the patient has fully recovered, too late to help",
   "the germs are dissolved within seconds by the serum of any healthy person, as by the sick"],
  "Fernand Widal showed in 1896 that the serum of typhoid patients clumps typhoid bacilli, giving a diagnostic test.",
  ["Widal", "agglutination", "agglutinin"],
  ["serum diagnosis", "agglutination by patient serum", "specific antibody response during illness"])

q("MED-1896-STAB-WOUND-OF-HEART-SEWN", M, 1896, 1895,
  "Rehn's first successful suture of a stab wound of the heart.",
  "Ludwig_Rehn",
  "A young man stabbed in the chest is brought in at night, pale and gasping, with blood gathering in the sac round his heart and squeezing it so that it beats ever more weakly. Most surgeons hold that a wound of the heart lies beyond any help from the knife. Clean methods of surgery now let the chest be opened with little risk of festering, and in animals stitches placed in the beating heart have been found to hold.",
  "What might save him?",
  "open the chest, let out the blood pressing on the heart, and sew up the hole in its wall while it still moves",
  ["bleed him from the arm to lower the force of the blood, so the heart wound closes of itself",
   "give him strong wine and foxglove, so his heart beats harder, driving the blood out of the sac",
   "stitch the skin wound tightly shut, so the blood in the sac presses the heart wound closed"],
  "Ludwig Rehn successfully sutured a stab wound of the heart in 1896.",
  ["Rehn", "cardiorrhaphy"],
  ["heart surgery possible", "suture of the beating heart", "relief of blood in the pericardium"])

q("MED-1899-OIL-LOVING-DRUGS-PUT-TO-SLEEP", M, 1899, 1895,
  "The Meyer-Overton rule: the potency of narcotics and anaesthetics parallels their olive oil/water partition coefficient.",
  "Meyer%E2%80%93Overton_hypothesis",
  "Many quite unlike substances, from ether and chloroform to simple alcohols and some gases, put animals and tadpoles to sleep, though they share no common chemical group. The skin of every cell is thought to hold fatty substances, and nerve cells are especially rich in them. How readily a substance spreads between olive oil and water can be measured for each of them.",
  "What might decide how strongly each puts animals to sleep?",
  "how much more readily it dissolves in oil than in water, the higher the ratio the stronger",
  ["how readily it dissolves in water alone, since the blood that carries it to the nerve cells is mostly water, so those most soluble in water act most strongly",
   "the number of chlorine atoms in each of its molecules, chloroform with three being stronger than any substance holding fewer",
   "how quickly it boils away at the warmth of the body, the substances that boil most easily being always the strongest"],
  "Hans Horst Meyer (1899) and Charles Ernest Overton (1901) showed that anaesthetic potency parallels oil/water solubility.",
  ["Meyer", "Overton", "Meyer-Overton", "lipid"],
  ["oil/water partition", "potency parallels lipid solubility", "action in fatty cell membranes"])

q("MED-1891-NEEDLE-INTO-THE-SPINAL-FLUID", M, 1891, 1888,
  "Quincke's lumbar puncture: a hollow needle passed between the lumbar vertebrae below the end of the spinal cord withdraws cerebrospinal fluid.",
  "Lumbar_puncture",
  "Children with water on the brain suffer as fluid gathers under pressure round it, and drawing the fluid off at present means boring through the skull. The fluid bathing the brain flows down round the spinal cord, and in the lower back the cord itself ends well above the bottom of its bony canal, leaving below it only fluid and loose nerve roots.",
  "How might the fluid be drawn off, and studied, more simply?",
  "pass a fine hollow needle between two bones low in the back, into the fluid below the end of the cord, and draw some off",
  ["bore a fresh hole through the top of the skull, as is done now, since the fluid round the brain is shut off from that round the cord by a firm wall",
   "purge the bowels with strong salts, which draws the water off the brain into the gut",
   "draw blood from the great veins of the neck, which empties the fluid round the brain"],
  "Heinrich Quincke introduced lumbar puncture in 1891.",
  ["Quincke", "lumbar puncture", "spinal tap"],
  ["needle below the end of the cord", "access to cerebrospinal fluid", "diagnosis and pressure relief"])

q("MED-1898-FILTERED-LYMPH-PASSED-CALF-TO-CALF", M, 1898, 1897,
  "Loeffler and Frosch's demonstration that foot-and-mouth disease is caused by a filterable agent that multiplies in the host (the first animal virus), not a dissolved toxin.",
  "Friedrich_Loeffler",
  "Lymph from the blisters of cattle with foot-and-mouth disease, passed through a filter fine enough to hold back all known bacteria, still gives the disease to calves. Some take the filtered lymph to hold a dissolved poison made by bacteria. The filtered lymph is now given in a tiny dose to one calf, then lymph from that calf to the next, and so on through a long series.",
  "What might the series show?",
  "the disease passes on undiminished down the whole series, so the agent must multiply in each calf, being a living thing too small to be stopped by the sieve",
  ["the disease fades after the first few calves, as a dissolved poison is used up when spread ever thinner among more animals",
   "the disease grows milder in each calf, until the last ones in the series are made immune, like cowpox",
   "the disease appears only in calves kept in the same shed as the first, since it travels through the air alone"],
  "Friedrich Loeffler and Paul Frosch showed in 1898 that foot-and-mouth disease is caused by a filterable agent that multiplies in the host.",
  ["Loeffler", "Löffler", "Frosch", "virus"],
  ["filterable agent", "serial passage rules out a toxin", "agent multiplies in the host"])

q("MED-1892-PROTECTION-SUCKLED-WITH-THE-MILK", M, 1892, 1890,
  "Ehrlich's cross-fostering experiments: immunity to ricin and abrin passes from immune mothers to their young through the milk (and the blood), and is temporary.",
  "Passive_immunity",
  "Mice can be made proof against the plant poisons ricin and abrin by feeding them small and rising doses. The young born to such protected mothers are themselves protected for some weeks after birth. It is unclear whether this comes with the blood before birth, is inherited, or is passed on in another way. Litters are exchanged between protected mothers and ordinary mothers at birth, so that each mother suckles the other's young.",
  "What might be found?",
  "ordinary young suckled by protected mothers become protected, while the protected mothers' own young, suckled by ordinary mothers, soon lose it",
  ["every young mouse keeps the protection of its own mother, whoever suckles it, since protection is inherited along with the colour of the coat, and lasts for the whole of its life",
   "the young of both kinds of mother lose all protection within a day of the exchange",
   "the young of protected mothers die when suckled by ordinary mothers, whose milk poisons them"],
  "Paul Ehrlich showed in 1892 that immunity passes from mother to young through the milk and is temporary.",
  ["Ehrlich", "passive immunity", "antibody", "antibodies"],
  ["immunity transferred in milk", "passive and temporary protection", "cross-fostering experiment"])
