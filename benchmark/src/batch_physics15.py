# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Physics, batch 15 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

P = "physics"

q("PHY-1909-GAS-FLOWS-OUT-OF-SUNSPOTS", P, 1909, 1908,
  "The Evershed effect: Doppler shifts in sunspot penumbrae show a horizontal radial outflow of gas.",
  "Evershed_effect",
  "Lines in the spectrum of the half-shade around a sunspot are studied for spots near the edge of the sun's disc. On the side of the spot toward the sun's edge the lines are shifted to the red, and on the side toward the centre of the disc they are shifted to the violet. Spots seen at the very centre of the disc show no such shifts in their half-shade.",
  "What might explain the shifts?",
  "gas streams outward from the dark middle of the spot, level with the surface, so that it moves away from us on the side toward the edge",
  ["the gas of the spot whirls round its centre like a whirlpool, carrying gas toward us on one side, and away on the other",
   "gas rises straight upward through the half-shade of the spot, at the same speed on every side of it",
   "the spot's strong magnetism pulls the lines toward the red on one side and toward the violet on the other"],
  "John Evershed discovered in 1909 the horizontal radial outflow of gas in sunspot penumbrae.",
  ["Evershed"],
  ["radial outflow in the penumbra", "Doppler shifts", "horizontal flow"])

q("PHY-1911-ELECTRON-CLOUD-LIMITS-CURRENT", P, 1911, 1910,
  "Child's space-charge law: the current between a hot cathode and an anode in vacuum is limited by the electrons' own charge and varies as the voltage to the power 3/2.",
  "Space_charge",
  "In a vacuum tube, a hot wire gives off electrons that a plate held at a positive voltage collects. Making the wire hotter raises the current at first, but beyond a point the current stops growing however hot the wire, and is then set by the plate voltage alone. The electrons crowding the space between wire and plate carry negative charge.",
  "How might this limited current grow as the plate voltage is raised?",
  "as the voltage raised to the power three halves, since the cloud of electrons in the space pushes back the ones behind it",
  ["in simple proportion to the voltage, as the current in a wire does under the law of Ohm",
   "as the square of the voltage, since the electrons' speed and their number both grow with it",
   "not at all, since the current is fixed by the wire alone once it is hot enough"],
  "Clement Child derived in 1911 that space-charge-limited current in a vacuum diode varies as the voltage to the power 3/2.",
  ["Child", "Langmuir", "space charge", "space-charge", "three-halves"],
  ["space-charge-limited current", "3/2 power law", "electron cloud limits the current"])

q("PHY-1939-SHARP-EDGE-OF-GLOWING-GAS", P, 1939, 1936,
  "Strömgren spheres: a hot star ionises the surrounding hydrogen almost completely out to a sharp boundary, beyond which the gas is neutral.",
  "Str%C3%B6mgren_sphere",
  "Very hot stars give off much ultraviolet light able to strip hydrogen atoms of their electrons, and the gas between the stars is chiefly hydrogen. Each stripped atom soon recaptures an electron and must be stripped again. Bright glowing nebulae of hydrogen are seen around many such stars.",
  "How might the stripped region around such a star end?",
  "at a sharp edge, the gas almost wholly stripped inside a sphere and almost untouched outside, with a thin shell between",
  ["by a slow fading, the share of stripped atoms falling smoothly with the square of the distance from the star, so the region fades away without an edge",
   "nowhere at all, the star's light stripping the hydrogen to any distance however far, since each atom is stripped in turn",
   "in a thin flat ring round the star's equator, since stars send out their ultraviolet light chiefly there"],
  "Bengt Strömgren showed in 1939 that hot stars ionise sharply bounded spheres of interstellar hydrogen.",
  ["Strömgren", "Stromgren", "H II region", "HII region"],
  ["sharply bounded ionised region", "balance of ionisation and recombination", "thin transition shell"])

q("PHY-1951-NUCLEI-HOTTER-THAN-HOT", P, 1951, 1949,
  "Purcell and Pound's negative spin temperature: after a sudden field reversal the lithium nuclear spins in LiF are mostly in the upper state and emit radio energy.",
  "Negative_temperature",
  "The magnetic nuclei of lithium in a crystal of lithium fluoride, held in a field, share energy among themselves within a small fraction of a second, but they come into balance with the heat of the crystal only over minutes. The field can be reversed so suddenly that the nuclei have no time to turn with it. Their state is then tested with weak radio waves at their resonance.",
  "What might the test show just after the reversal?",
  "more nuclei in the upper state than the lower, so that for a while they give out radio energy instead of taking it up",
  ["the nuclei already turned to follow the new field, since a nucleus always lines up at once with any field it is placed in",
   "the nuclei pointing quite at random, so that they neither give out nor take up any radio energy at all for many minutes",
   "the nuclei taking up radio energy far more strongly than before, as cold nuclei always do"],
  "Edward Purcell and Robert Pound produced a negative spin temperature in lithium fluoride in 1951.",
  ["Purcell", "Pound", "negative temperature", "population inversion"],
  ["negative spin temperature", "more nuclei in the upper state", "stimulated emission of radio energy"])

q("PHY-1962-NEUTRINO-MAKES-ONLY-MUONS", P, 1962, 1960,
  "Lederman, Schwartz and Steinberger's two-neutrino experiment: neutrinos from pion decay produce muons but not electrons, so the muon neutrino is distinct.",
  "Muon_neutrino",
  "Charged pions decay into a muon and a neutrino. A great accelerator makes a beam of pions whose decays give a beam of neutrinos, and all other particles are stopped by many metres of steel. A large spark chamber of aluminium plates records the rare events in which a neutrino strikes a nucleus and makes a charged particle, telling muons from electrons by their tracks.",
  "What might the charged particles be?",
  "muons only and hardly ever electrons, so the neutrino born with a muon differs from the one born with an electron",
  ["muons and electrons in about equal numbers, since there is only one kind of neutrino, which can make either of them",
   "electrons only, the muons missing entirely, since a neutrino always turns into the lightest charged particle that it is able to make",
   "neither of them at all, since a neutrino passes through any amount of matter without a trace"],
  "Leon Lederman, Melvin Schwartz and Jack Steinberger showed in 1962 that neutrinos from pion decay make muons but not electrons.",
  ["Lederman", "Schwartz", "Steinberger", "muon neutrino", "two-neutrino"],
  ["two kinds of neutrino", "muon neutrino", "neutrino flavour"])

q("PHY-1964-MISSING-TENTH-PARTICLE", P, 1964, 1962,
  "Discovery of the Omega-minus baryon at Brookhaven, predicted by the SU(3) decuplet with charge -1, strangeness -3 and mass near 1680 MeV.",
  "Omega_baryon",
  "Short-lived particles of the same spin fall into a pattern: four of mass about 1232 million electron-volts, three of about 1385, and two of about 1530, each step down the row adding one unit of strangeness and having one fewer charge state. A new scheme that groups particles in families of eight and ten calls for one more member to complete the family of ten. A bubble chamber is searched for it.",
  "What might the search find?",
  "one negative particle near 1680 with three units of strangeness, long-lived as it can decay only slowly",
  ["no further member at all, since the row of masses ends with the pair at 1530 and the pattern is a coincidence of a few numbers",
   "a pair of neutral particles near 1600 rather than one, completing the family of ten with two new members",
   "a single negative particle near 1680 that breaks up at once into others, just like the rest of the family"],
  "The Omega-minus baryon, predicted by the SU(3) decuplet, was discovered at Brookhaven in 1964.",
  ["Omega", "Gell-Mann", "Ne'eman", "eightfold", "quark", "SU(3)"],
  ["predicted decuplet member", "strangeness minus three", "weak decay only"])
