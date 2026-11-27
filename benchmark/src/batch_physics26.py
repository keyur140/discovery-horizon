# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Physics, batch 26 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

P = "physics"



q("PHY-1897-CHARGE-ON-EACH-GAS-ION", P, 1897, 1896,
  "Townsend's cloud method: the charge on each gaseous ion (about 3e-10 esu) is about the same as that on a hydrogen ion in electrolysis.",
  "John_Sealy_Townsend",
  "Gas given off in electrolysis carries a charge, and in damp air each charged particle becomes the centre of a cloud drop. The total charge of the cloud can be measured with an electrometer, its weight found by drying it, and the size of the drops from how fast the cloud settles, which gives the number of drops. From electrolysis, the charge carried by each hydrogen atom can be estimated from the number of molecules in a gram of hydrogen.",
  "How might the charge on each cloud drop compare with that on a hydrogen atom in electrolysis?",
  "about the same, suggesting a single natural unit of charge shared by ions in gases and in solution",
  ["many thousands of times larger, since each cloud drop gathers up a great crowd of charged particles from the gas",
   "far smaller, a mere fraction of the hydrogen charge, since electricity in gases is spread thinly over many drops",
   "random from drop to drop, scattered over a wide range"],
  "John Townsend found in 1897 that the charge on each gaseous ion is about the same as that on a hydrogen ion in electrolysis.",
  ["Townsend", "elementary charge", "electron"],
  ["unit of electric charge", "cloud method"])

q("PHY-1899-LIGHT-FREED-CARRIERS-WEIGHED", P, 1899, 1898,
  "J. J. Thomson measured e/m for the negative carriers released by ultraviolet light from metals and found it equal to that of cathode-ray corpuscles.",
  "J._J._Thomson",
  "Ultraviolet light drives negative electricity off a clean zinc plate. In a vacuum tube the carriers leaving such a lit plate can be bent by a magnetic field across their path, and from the bending and the current carried, the ratio of their charge to their mass can be found. For the particles of cathode rays this ratio is about a thousand times that of the hydrogen ion in electrolysis.",
  "How might this ratio for the carriers freed by light compare?",
  "about the same as for cathode-ray particles, so light frees the very same tiny negative particles from the metal",
  ["about the same as for the hydrogen ion, so the carriers are charged atoms of zinc torn off the plate",
   "far smaller than for either, the carriers being charged specks of oxide dust flung off the lit surface",
   "different for each metal, every metal giving off its own kind of carrier when lit"],
  "J. J. Thomson found in 1899 that the carriers freed by ultraviolet light have the same charge-to-mass ratio as cathode-ray particles.",
  ["Thomson", "electron"],
  ["photoelectrons are electrons", "charge-to-mass ratio"])

q("PHY-1898-HYDROGEN-COOLED-PAST-ITS-TURN", P, 1898, 1897,
  "Dewar liquefied hydrogen in 1898 by precooling it with liquid air below its Joule-Thomson inversion temperature and expanding it through a valve with counterflow regeneration; the liquid is clear, colourless, of low density, and boils near 20 K.",
  "James_Dewar",
  "Hydrogen, unlike air, warms slightly when it streams through a valve from high to low pressure at room temperature. The van der Waals theory says that every gas cools on such an expansion below a certain temperature, which for hydrogen should lie far below the freezing point of mercury. Hydrogen at high pressure is first chilled in liquid air boiling at about 190 degrees below zero, then let stream through a valve at the end of a long coil, the escaping gas flowing back over the coil to chill the gas still coming.",
  "What might collect below the valve after the apparatus has run for a time?",
  "a clear colourless fluid of great lightness that simmers some twenty degrees above the coldest point",
  ["a dull steel-grey liquid metal, the hydrogen condensing as a metal much like mercury",
   "a fog of frozen air specks alone, hydrogen itself staying a gas at every reachable cold",
   "solid white hydrogen snow at once, the gas passing straight to solid without a liquid stage"],
  "James Dewar liquefied hydrogen in 1898 by precooling it in liquid air and expanding it through a valve.",
  ["Dewar"],
  ["liquefaction of hydrogen", "Joule-Thomson inversion"])
