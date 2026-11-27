# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Physics, batch 28 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q
from common import q

P = "physics"


q("PHY-1900-HEATED-LAYER-BREAKS-INTO-CELLS", P, 1900, 1899,
  "Bénard's cells: a thin liquid layer with a free surface, heated evenly from below, breaks into a regular mosaic of nearly hexagonal convection cells, rising at the centres and sinking at the edges.",
  "Rayleigh–Bénard_convection",
  "A liquid heated from below grows lighter at the bottom, and in a deep vessel it rises in irregular plumes and eddies. Suppose instead that a layer only a millimetre or so deep, of a liquid such as melted wax, is spread over a broad, evenly heated metal plate, its upper surface open to the air, and its motion is followed by fine dust scattered in it and by light reflected from its surface.",
  "What might the layer show once a steady state is reached?",
  "a regular mosaic of nearly equal six-sided cells, the liquid rising at each centre and sinking at the edges",
  ["a single broad circulation over the whole plate, the liquid rising over the middle of the dish and sinking only along its walls",
   "two separate sheets at rest, the hotter lower sheet spread out beneath the cooler upper one, the layer keeping that order",
   "a perfectly still layer at every strength of heating, so thin a sheet passing its heat upward by conduction alone"],
  "Henri Bénard found in 1900 that a thin liquid layer heated from below breaks into a regular pattern of hexagonal convection cells.",
  ["Bénard", "Benard", "Marangoni", "Rayleigh-Bénard"],
  ["hexagonal convection cells", "regular cellular pattern"])

q("PHY-1889-SPARK-VOLTAGE-HAS-A-MINIMUM", P, 1889, 1888,
  "Paschen's law: the sparking voltage of a gas gap depends only on the product of pressure and gap length; as the pressure falls it passes through a minimum and then rises steeply.",
  "Paschen%27s_law",
  "The voltage needed to make a spark leap between two metal balls in air grows with the width of the gap and with the pressure of the air: across a wider gap or in a denser gas it takes more. In tubes exhausted as far as the best pumps allow, a discharge is very hard to start at all. Air is now pumped slowly out of a vessel holding two such balls a millimetre apart, and the sparking voltage is measured at each pressure down to a small fraction of a millimetre of mercury.",
  "How might the sparking voltage change as the pressure falls?",
  "it falls at first and passes a lowest value before climbing steeply, being set by pressure times gap width",
  ["it falls steadily in proportion to the pressure, so that the emptiest vessel of all would need the feeblest voltage to carry a spark",
   "it stays the same at every pressure, since the spark is carried by matter torn from the balls",
   "it falls as the square root of the pressure, the gap width playing a quite separate part"],
  "Friedrich Paschen found in 1889 that sparking voltage depends on pressure times gap distance and has a minimum.",
  ["Paschen", "Paschen's law", "Paschen curve"],
  ["minimum sparking voltage", "breakdown depends on pressure times gap"])

q("PHY-1916-STOPPED-COIL-THROWS-A-CURRENT", P, 1916, 1915,
  "The Tolman-Stewart experiment: a rapidly rotating coil stopped suddenly gives a current pulse from the inertia of the conduction carriers, whose charge-to-mass ratio is close to that of the electron.",
  "Tolman%E2%80%93Stewart_experiment",
  "Metals are supposed to conduct because they hold a swarm of free charged carriers, but it has never been shown by direct mechanical means whether these are the light negative particles of the cathode rays. A long coil of fine copper wire is wound on a wheel, set spinning fast about its axis, and then stopped suddenly, its ends joined by sliding contacts to a sensitive ballistic galvanometer.",
  "What might the galvanometer show at the moment of stopping, and what might it tell?",
  "a brief kick of current, the carriers running on by their own inertia, its size giving a charge-to-mass ratio near that of cathode-ray particles",
  ["a brief kick of current, the carriers running on by their own inertia, its size giving a charge-to-mass ratio near that of hydrogen atoms in solution",
   "a steady needle, the carriers being bound so tightly to the copper atoms that they stop with the wire",
   "a kick of current lasting as long as the wheel had spun before it stopped, the turning wire storing up the charge as it goes round and round on its axis"],
  "Tolman and Stewart showed in 1916 that a suddenly stopped rotating coil yields a current pulse whose charge-to-mass ratio matches the electron's.",
  ["Tolman", "Stewart", "Tolman-Stewart"],
  ["inertia of conduction electrons", "charge-to-mass ratio of carriers in metals"])

q("PHY-1937-NUCLEUS-SWALLOWS-ITS-ELECTRON", P, 1937, 1934,
  "Electron capture (K-capture): a proton-rich nucleus captures one of its own inner-shell electrons, lowering its charge by one, detected by Alvarez in 1937 through the X-rays of the daughter element.",
  "Electron_capture",
  "Nuclei made artificially radioactive by bombardment, when they hold too much positive charge for their weight, are found to settle by throwing out a positive electron, the nuclear charge falling by one. Each atom also holds electrons of its own in close orbits, the innermost passing very near the nucleus. Suppose a nucleus of this sort has too little spare energy to create and throw out a positive electron.",
  "What else might such a nucleus do to lower its charge?",
  "seize one of its own innermost electrons, the atom then emitting the X-rays of the element one place below",
  ["remain as it is for ever, stable, the throwing out of a positive electron being the only road by which its charge could fall",
   "turn one of its protons into a neutron by giving out a ray of the gamma kind, that ray itself carrying the charge away",
   "pass its extra charge to a neighbouring atom of the surrounding matter through the electric field alone, during a collision"],
  "Electron capture: a proton-rich nucleus absorbs an inner atomic electron, observed by Luis Alvarez in 1937 via the daughter's X-rays.",
  ["Alvarez", "electron capture", "K-capture", "K capture"],
  ["capture of an inner atomic electron", "characteristic X-rays of the daughter"])

q("PHY-1925-COLD-GAS-PILES-INTO-LOWEST-STATE", P, 1925, 1924,
  "Einstein's prediction (1924-1925), from Bose's statistics, that an ideal gas of identical atoms below a critical temperature collects a macroscopic fraction of its atoms in the lowest quantum state (Bose-Einstein condensation).",
  "Bose%E2%80%93Einstein_condensate",
  "A new way of counting the states of light quanta, in which the quanta are treated as wholly alike so that exchanging two of them gives the same arrangement, yields the radiation law exactly. Applied to the atoms of an ideal gas held at fixed density, the same counting gives a largest number of atoms that can be spread over the states of motion at each temperature, and this number shrinks as the gas is cooled.",
  "What might become of the atoms in excess of that number when such a gas is cooled far enough?",
  "they collect in the single state of lowest energy, a growing share of the gas at rest there without any attraction",
  ["they join in pairs and small clusters held together by the counting itself, the gas turning into a fine fog of droplets",
   "they obey the old classical laws again, the new counting being valid only while the gas is warm and thin",
   "they press against the walls of the vessel in a thin layer, whose pressure rises steadily as the gas is cooled further"],
  "Einstein predicted in 1924-25 that below a critical temperature an ideal Bose gas condenses into its lowest quantum state.",
  ["Bose", "Einstein", "condensate", "Bose-Einstein"],
  ["condensation into the lowest state", "macroscopic occupation of the ground state"])

q("PHY-1912-STRONG-FIELD-SIMPLIFIES-THE-PATTERN", P, 1912, 1911,
  "The Paschen-Back effect: in a magnetic field strong enough that the splitting exceeds the fine-structure spacing, the anomalous Zeeman patterns of a close multiplet merge into the normal Zeeman triplet.",
  "Paschen%E2%80%93Back_effect",
  "In a magnetic field many spectral lines split not into the simple three parts first expected but into complicated patterns of four, six or more parts, and each line of a close pair or triple, as in sodium or oxygen, splits in its own way. The separations of the parts grow in proportion to the field. The lines of a very close group are now examined in fields far stronger than before, so that the splitting becomes larger than the spacing of the group itself.",
  "What might happen to the pattern?",
  "the whole group merges into a plain triple, as if it were a single line divided in the manner first looked for",
  ["each line keeps its own complicated pattern, the parts merely spreading farther apart in proportion to the field as before",
   "the pattern grows ever more complicated, each part splitting again into new parts as the field is raised higher and higher still",
   "the lines fade away, the strong field stopping the atoms from giving out light of those particular colours"],
  "Paschen and Back found in 1912 that in very strong fields anomalous Zeeman patterns of a multiplet go over into the normal triplet.",
  ["Paschen", "Paschen-Back", "Zeeman"],
  ["strong-field Zeeman effect", "anomalous pattern becomes normal triplet"])
