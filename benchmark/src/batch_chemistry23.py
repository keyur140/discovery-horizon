# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Chemistry, batch 23 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

C = "chemistry"

q("CHE-1910-TRACES-WAKE-THE-IRON", C, 1910, 1907,
  "Mittasch's promoted iron catalyst for ammonia synthesis: iron with small amounts of alumina and potash far outperforms pure iron.",
  "Alwin_Mittasch",
  "Ammonia can be made from nitrogen and hydrogen at high pressure over osmium or uranium, which are rare and costly. Pure iron works only weakly and soon fails. In one trial, an iron ore from a Swedish mine, holding small amounts of other oxides, worked far better than pure iron did. Thousands of mixtures of metals and oxides are then tested.",
  "What might the tests show?",
  "iron mixed with a pinch of alumina and of potash, which together make it last and act many times as well",
  ["pure iron works best of all when it is quite free of every other oxide, the Swedish ore owing its success to the fine grain of its iron alone",
   "alumina and potash without any iron work best of all, the iron in the ore being useless",
   "only osmium and uranium work well, every iron mixture failing within days"],
  "Alwin Mittasch at BASF found the promoted iron catalyst (with alumina and potash) for ammonia synthesis in 1909-10.",
  ["Mittasch", "promoter", "promoted catalyst", "doubly promoted"],
  ["catalyst promoters", "iron with alumina and potash", "systematic catalyst screening"])

q("CHE-1919-ENERGY-SUMMED-ROUND-A-CYCLE", C, 1919, 1916,
  "The Born-Haber cycle: the lattice energy of an ionic crystal is obtained from measured heats of formation, sublimation, dissociation, ionisation and electron affinity by Hess's law.",
  "Born%E2%80%93Haber_cycle",
  "The energy given out when free sodium ions and chloride ions come together into a crystal of salt cannot be measured directly. But the heat of forming salt from sodium and chlorine can be measured, and so can the heats needed to turn sodium into a vapour, to split chlorine molecules into atoms, and to tear an electron from a sodium atom, while the energy of adding one to a chlorine atom can be estimated.",
  "How might the energy of the crystal be found?",
  "add up the energy of each step on a closed path from the elements by way of the free ions to the crystal, which must total the heat of forming the salt",
  ["measure the heat the salt gives out on dissolving in water, which, in full, equals the energy that holds its ions together in the crystal",
   "measure the heat the salt takes in when it melts, which is all the energy holding its ions together",
   "weigh the salt very finely as it forms, the loss of weight giving the energy set free"],
  "Max Born and Fritz Haber (with Kasimir Fajans) introduced the Born-Haber cycle in 1919.",
  ["Born-Haber", "Born–Haber", "Haber", "Born", "lattice energy"],
  ["thermochemical cycle", "Hess's law", "lattice energy from measurable steps"])

q("CHE-1964-SHORT-BOND-HOLDS-CHLORINES-ECLIPSED", C, 1964, 1961,
  "Cotton's quadruple metal-metal bond in Re2Cl8(2-): the very short Re-Re distance and eclipsed chlorines are explained by a sigma, two pi and one delta bond.",
  "Quadruple_bond",
  "In the ion holding two rhenium atoms and eight chlorines, X-rays show the two rhenium atoms only 2.24 Ångström apart, much closer than in rhenium metal, with four chlorines on each. The chlorines on one atom lie straight opposite those on the other, though turning one set halfway round would keep them further apart. Each rhenium has four electrons of its outer d shell to spare.",
  "What might explain this shape?",
  "a quadruple bond between the two rhenium atoms, whose fourth part forms only when the chlorines face one another",
  ["a single bond between the two rhenium atoms, pulled short by the charge of the ion, the chlorines being held facing each other by the packing of the crystal",
   "chlorines bridging the two metals and holding them, the metal atoms being unbonded",
   "a double bond, made short by the small size of the rhenium atoms"],
  "F. Albert Cotton explained the Re2Cl8(2-) ion by a quadruple metal-metal bond in 1964.",
  ["Cotton", "delta bond", "δ bond"],
  ["metal-metal quadruple bond", "delta bond requires eclipsed geometry", "very short metal-metal distance"])

q("CHE-1965-EXPLOSION-BETWEEN-MIRRORS", C, 1965, 1962,
  "Kasper and Pimentel's first chemical laser: the flash-initiated hydrogen-chlorine explosion produces vibrationally inverted HCl that lases in the infrared.",
  "Chemical_laser",
  "Hydrogen and chlorine mixed in a tube explode when struck by a flash of light, in a chain of steps. Each step makes a molecule of hydrogen chloride left vibrating strongly, with more molecules in the upper levels of vibration than in the lower. An optical maser needs more molecules excited than not, between two mirrors that send the light back and forth.",
  "What might come out when the explosion is set off in a tube between two mirrors?",
  "a pulse of infrared light along the tube as a maser beam, driven by the energy of the reaction itself",
  ["a broad glow of light of every colour from the flame, the mirrors only making the whole of it brighter as they send it back and forth",
   "a beam of green light from the chlorine itself, which takes up the flash and gives it back",
   "a weaker explosion and a dim glow, since the mirrors break the chain of steps"],
  "Jerome Kasper and George Pimentel demonstrated the first chemical laser (HCl) in 1965.",
  ["Pimentel", "Kasper", "chemical laser"],
  ["population inversion from a chemical reaction", "vibrational laser", "infrared stimulated emission"])
