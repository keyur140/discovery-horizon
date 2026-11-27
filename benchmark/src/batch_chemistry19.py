# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Chemistry, batch 19 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

C = "chemistry"

q("CHE-1890-GAS-EATS-NICKEL-VALVES", C, 1890, 1888,
  "Mond, Langer and Quincke's discovery of nickel tetracarbonyl: carbon monoxide combines with nickel at gentle warmth into a volatile compound that gives back pure nickel on stronger heating.",
  "Nickel_tetracarbonyl",
  "Nickel valves in a soda works, exposed to gases rich in carbon monoxide, have been found slowly eaten away, though nickel resists most acids and gases. Carbon monoxide is held to be an inert gas toward metals. Finely divided nickel, made by reducing its oxide with hydrogen, is warmed to about fifty degrees in a stream of pure carbon monoxide.",
  "What might happen to the nickel?",
  "it combines with the gas into a colourless volatile liquid compound, which gives back pure nickel and the gas when heated more strongly",
  ["nothing happens to it, since carbon monoxide combines with no metal at any warmth and the valves were eaten by some other gas",
   "it burns slowly to its green oxide, taking the oxygen out of the gas and leaving soot behind",
   "the gas carries off a fine dust of the metal, which settles again further along the tube"],
  "Ludwig Mond, Carl Langer and Friedrich Quincke discovered nickel tetracarbonyl in 1890, leading to the Mond process for refining nickel.",
  ["Mond", "carbonyl", "Langer", "Quincke"],
  ["volatile metal carbonyl", "nickel refined through its carbonyl", "reversible combination with carbon monoxide"])

q("CHE-1896-BIG-CRYSTALS-EAT-SMALL", C, 1896, 1893,
  "Ostwald ripening: in a saturated solution, small crystals dissolve and large ones grow, since small particles are more soluble.",
  "Ostwald_ripening",
  "William Thomson showed that a small drop of liquid has a higher vapour pressure than a large one, because of its more sharply curved surface. A freshly made precipitate of crystals of many sizes is left standing for weeks in its own saturated solution, at a steady temperature and without stirring.",
  "What might happen to the crystals?",
  "the small ones slowly dissolve and the large ones grow, so the crystals become fewer and larger",
  ["they stay exactly as they are for good, since a solution that is saturated can neither dissolve any more of the solid nor lay down any more of it",
   "the large ones break up slowly into many small ones, since small crystals are the more stable",
   "all of them slowly dissolve, until no solid is left in the vessel"],
  "Wilhelm Ostwald described in 1896 the growth of large crystals at the expense of small ones (Ostwald ripening).",
  ["Ostwald", "ripening", "coarsening"],
  ["small crystals more soluble", "large crystals grow at the expense of small", "surface curvature"])

q("CHE-1954-HALF-BOND-CARBON-MAKES-RINGS", C, 1954, 1951,
  "Doering and Hoffmann's addition of dichlorocarbene, from chloroform and potassium tert-butoxide, to alkenes to give dichlorocyclopropanes.",
  "Dichlorocarbene",
  "Chloroform in strong alkali is broken down far faster than other such halides. Its rate and its exchange of hydrogen with heavy water show that it first loses a hydrogen ion and then a chloride ion, leaving for a moment a neutral fragment of one carbon and two chlorines with only two bonds. Potassium tertiary butoxide, a very strong base, is added to chloroform dissolved in cyclohexene.",
  "What might be formed?",
  "a ring of three carbons fused to the six-ring, the new carbon of it bearing the two chlorines, as the short-lived fragment adds across the double bond",
  ["methylene chloride, the short-lived fragment taking two hydrogens from the cyclohexene and turning it into benzene, which can be found in the mixture",
   "an ether of cyclohexanol, the butoxide itself joining across the double bond",
   "a dichlorocyclohexane, two chlorines adding across the double bond"],
  "William von Eggers Doering showed in 1954 that dichlorocarbene from chloroform and base adds to alkenes to give dichlorocyclopropanes.",
  ["Doering", "carbene", "dichlorocarbene", "cyclopropane"],
  ["carbene intermediate", "addition to the double bond", "three-membered ring"])
