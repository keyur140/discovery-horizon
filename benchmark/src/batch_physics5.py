# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Physics, batch 5 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md.
Draft: every item needs author audit and the modern-control screen."""
from common import q

P = "physics"

q("PHY-1884-ENERGY-ENTERS-FROM-OUTSIDE", P, 1884, 1880,
  "Poynting's theorem: electromagnetic energy flows through the field around a wire and enters it from the side.",
  "Poynting_vector",
  "Maxwell's theory holds that electric and magnetic forces exist in the space around a wire carrying a current, and that energy is stored in that space. A battery joined to a distant lamp by long wires lights it, and it is commonly supposed that the energy travels along the inside of the wire, as water flows along a pipe.",
  "By what path might the energy really reach the lamp?",
  "through the space around the wires, flowing at right angles to both the electric and the magnetic force, and entering the wire from its sides",
  ["along the inside of the wire only, carried by the current itself, the space around the wires playing no part except to store some energy",
   "along the surface of the wire only, carried by a thin skin of charge that slides from the battery to the lamp at the speed of the current",
   "through the ground between the battery and the lamp, the wires serving only to guide the energy and not to carry it along the way"],
  "John Henry Poynting showed in 1884 that electromagnetic energy flows through the field, perpendicular to E and B.",
  ["Poynting"],
  ["energy flows in the field", "perpendicular to electric and magnetic fields", "Poynting vector"])

q("PHY-1900-THIRD-KIND-OF-RAYS", P, 1900, 1899,
  "Villard's discovery of gamma rays from radium: highly penetrating rays not deflected by a magnetic field.",
  "Gamma_ray",
  "The rays of radium have been found to include some easily stopped by thin foil and some, bent strongly by a magnet, that pass through thicker metal. A photographic plate placed behind lead shows that a little of the radiation passes even through a thick sheet of lead, and a strong magnet does not bend that part at all.",
  "What might that part of the radiation be?",
  "a third kind of ray, far more penetrating than the other two and not bent by a magnet",
  ["the bent rays themselves, so fast that the magnet bends them too little to be noticed",
   "the easily stopped rays, which pass through lead when it has been warmed by the radium",
   "no ray at all, but a chemical vapour from the radium that darkens the plate lying behind it"],
  "Paul Villard discovered the penetrating, undeflected radiation from radium (gamma rays) in 1900.",
  ["gamma", "Villard"],
  ["third kind of radiation", "highly penetrating", "not deflected by magnetic field"])

q("PHY-1901-MASS-GROWS-WITH-SPEED", P, 1901, 1899,
  "Kaufmann's measurement that the charge-to-mass ratio of fast beta rays falls with speed, i.e. their mass grows with speed.",
  "Walter_Kaufmann_(physicist)",
  "The rays of radium that are bent by a magnet are small charged particles like the cathode rays, but much faster, some nearly as fast as light. Their bending by electric and magnetic fields gives their speed and the ratio of their charge to their mass. The ratio comes out smaller for the faster particles.",
  "What might this show?",
  "the mass of such a particle grows with its speed, rising without limit as it nears the speed of light",
  ["the charge of such a particle grows smaller with its speed, as it is rubbed off by the aether it passes",
   "the faster particles are of a different, heavier kind, mixed in with the slower light ones",
   "the measurement is faulty, since the fields cannot act on particles that move so fast"],
  "Walter Kaufmann showed in 1901 that the mass of fast beta particles increases with speed.",
  ["Kaufmann", "relativistic mass", "relativity"],
  ["mass increases with velocity", "electron mass depends on speed", "approach to the speed of light"])

q("PHY-1905-WIND-DRIFT-TURNED-ASIDE", P, 1905, 1899,
  "Ekman's theory of wind-driven currents: the earth's rotation turns the surface drift and each deeper layer further to the right (in the north), with net transport at right angles to the wind.",
  "Ekman_spiral",
  "During a long drift of a ship frozen into the Arctic ice, it was noticed that the ice drifted not straight down the wind but at an angle of twenty to forty degrees to the right of it. The rotation of the earth turns every moving body to the right in the northern half of the globe, and water slows as it is dragged by the layer above.",
  "What might explain the drift of the ice and the water beneath it?",
  "the earth's turning bends the drift to the right, and each deeper layer is turned further and moves more slowly, so the water as a whole moves across the wind",
  ["the deep keels of the floes catch a steady current far below that flows at an angle to the wind, which the earth's turning plays no part in",
   "the floes are shaped by the wind into sails set at an angle, which carry them sideways as a ship sails across the wind, the water beneath staying still",
   "the magnetism of the earth acts on the salt of the sea water, drawing the upper water and the ice toward the right of the wind in the north"],
  "Vagn Walfrid Ekman explained the angled wind drift of ice and water by the earth's rotation in 1905.",
  ["Ekman", "Coriolis"],
  ["Coriolis deflection", "spiral of currents with depth", "net transport at right angles to wind"])

q("PHY-1933-ICE-GROWS-AT-DROPS-EXPENSE", P, 1933, 1930,
  "The Bergeron (Wegener-Bergeron-Findeisen) process: ice crystals grow at the expense of supercooled droplets, forming precipitation.",
  "Wegener%E2%80%93Bergeron%E2%80%93Findeisen_process",
  "Cloud drops in our latitudes are often far colder than freezing yet stay liquid, and such a cloud may last for hours without rain. Where a few ice crystals appear among the drops, heavy rain or snow often follows soon after. Water vapour is in balance with ice at a lower pressure than with liquid water at the same temperature.",
  "Why might the ice crystals bring on rain or snow?",
  "vapour leaves the drops for the ice, so the crystals grow at the drops' expense until heavy enough to fall",
  ["the crystals cool the drops around them, which grow heavier with cold and fall at once as large drops of rain",
   "the crystals carry electric charges, which draw the drops together until they join into drops large enough to fall",
   "the crystals break the cloud open and let in dry air from above, which pushes the drops down to the ground as rain"],
  "Tor Bergeron described in 1933 how ice crystals grow at the expense of supercooled droplets to start precipitation.",
  ["Bergeron", "Findeisen", "Wegener"],
  ["ice crystals grow from vapour", "supercooled droplets evaporate", "lower vapour pressure over ice"])

q("PHY-1962-X-RAYS-FROM-BEYOND", P, 1962, 1958,
  "Giacconi and colleagues' rocket discovery of Scorpius X-1, a strong X-ray source outside the solar system.",
  "Scorpius_X-1",
  "X-ray counters can now be flown above the air on rockets, which absorbs X-rays from space. The sun gives off weak X-rays from its outer layers, and if other stars are like the sun their X-rays should be far too weak to detect. A rocket sent up to look for X-rays from the moon instead recorded a strong X-ray source in the direction of the constellation Scorpius.",
  "What might the source be?",
  "an object far beyond the solar system that is many times brighter in X-rays than in visible light",
  ["the moon itself, lit up by X-rays from the sun that it then reflects back toward the earth and the rocket",
   "the upper air of the earth, made to give off X-rays by the passage of the rocket through it at great speed",
   "a star quite like the sun, whose X-rays reach us because Scorpius has no dust"],
  "Riccardo Giacconi, Herbert Gursky, Frank Paolini and Bruno Rossi discovered Scorpius X-1 in 1962.",
  ["Scorpius X-1", "Sco X-1", "Giacconi", "X-ray binary", "neutron star"],
  ["cosmic X-ray source", "outside the solar system", "much brighter in X-rays than light"])
