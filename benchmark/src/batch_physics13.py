# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Physics, batch 13 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

P = "physics"

q("PHY-1923-RINGS-OF-EDDIES-BETWEEN-CYLINDERS", P, 1923, 1920,
  "G. I. Taylor's instability of flow between rotating cylinders: above a critical speed the flow forms a regular stack of ring vortices (Taylor vortices).",
  "Taylor%E2%80%93Couette_flow",
  "Water between two upright cylinders, one inside the other, flows in smooth circles when the inner cylinder is turned slowly and the outer one is held still. Rayleigh has shown that flow in circles in a fluid without friction is unsettled wherever the product of the speed and the distance from the axis falls off outward. The friction of the water steadies slow flows.",
  "What might happen as the inner cylinder is turned faster and faster?",
  "at a certain speed the flow breaks into a stack of evenly spaced ring eddies round the axis, turning each way in turn",
  ["the flow stays in smooth circles at every speed, since the still outer wall holds the water steady however fast the inner cylinder is turned",
   "the water climbs the inner cylinder in one great sheet and is flung off at the top, as thick cream climbs a turning rod",
   "at a certain speed the water turns in one solid body with the inner cylinder, slipping freely past the still outer wall"],
  "G. I. Taylor showed in 1923, by theory and experiment, that flow between rotating cylinders becomes unstable to a regular stack of ring vortices.",
  ["Taylor", "Couette", "Taylor vortex", "Taylor vortices"],
  ["Taylor vortices", "centrifugal instability", "critical rotation speed"])

q("PHY-1925-RAY-AND-ELECTRON-COUNTED-TOGETHER", P, 1925, 1924,
  "Bothe and Geiger's coincidence experiment: the scattered X-ray and its recoil electron appear at the same instant, so energy is conserved in each event (against the BKS theory).",
  "Walther_Bothe",
  "When X-rays are scattered by the electrons of a light gas, each scattered ray comes out with a lower frequency, and electrons are found recoiling from the scattering. Two point counters can each register single events, and an apparatus can mark when both fire within a thousandth of a second of each other. One counter is set to catch the recoiling electrons and the other the scattered rays.",
  "What might the two counters show?",
  "the two counters fire together far more often than chance would give, each electron leaving at the same instant as its scattered ray",
  ["the two counters fire together no more often than chance, since energy is kept only on the average over many scatterings and not in each one",
   "the electron counter fires a full second after the ray counter for each scattering, the electron being held back by the gas",
   "the ray counter never fires at all, since a scattered ray spreads as a wave in all directions and is too weak anywhere"],
  "Walther Bothe and Hans Geiger showed in 1925 by coincidence counting that the scattered X-ray and the recoil electron appear together.",
  ["Bothe", "Geiger", "Bohr-Kramers-Slater", "BKS", "Compton"],
  ["coincidence counting", "energy conserved in each event", "simultaneous recoil electron and scattered ray"])

q("PHY-1926-IONS-SHAKEN-FROM-THEIR-PLACES", P, 1926, 1922,
  "Frenkel's theory of ionic conduction: heat displaces ions into interstitial sites, leaving vacancies, and both can move (Frenkel defects).",
  "Frenkel_defect",
  "Crystals of silver bromide and silver chloride conduct electricity when warm, well below their melting points, and the current is carried by silver ions, as the silver that gathers at one electrode shows. In a perfect crystal every place is filled by an ion and none is left between them. The conduction rises very steeply with the temperature.",
  "What might explain how the ions move?",
  "heat shakes a few ions out of their places into the spaces between, leaving gaps, and both the loose ions and the gaps can wander",
  ["the crystal melts along thin cracks between its grains, and the silver ions move freely through this thin liquid while the rest of the crystal stays solid",
   "neighbouring ions swap places with each other in pairs, twisting round one another, so that the crystal stays perfect and whole throughout",
   "the current is carried by electrons set free from the bromide, and the silver gathers only because the electrons drag it along"],
  "Yakov Frenkel proposed in 1926 that ionic conduction in crystals is due to ions displaced into interstitial sites, leaving vacancies (Frenkel defects).",
  ["Frenkel", "Schottky", "interstitial", "vacancy", "vacancies"],
  ["lattice defects", "interstitial ions and vacancies", "thermally created defects"])

q("PHY-1932-HEAT-PEAK-IN-COLD-HELIUM", P, 1932, 1929,
  "Keesom and Clusius's measurement of the specific heat of liquid helium: a sharp lambda-shaped peak at 2.2 K with no latent heat.",
  "Lambda_point",
  "Liquid helium, cooled by pumping away its vapour, shows a change near 2.2 degrees above absolute zero. Its density passes through a greatest value there, and below this point the liquid stops boiling. The heat needed to warm the liquid by a small step can now be measured at such low temperatures.",
  "What might be found for this heat close to the point of change?",
  "it climbs to a sharp peak at the point and drops abruptly above it, with no heat taken in at one fixed temperature",
  ["a fixed amount of heat is taken in at the point itself, the temperature standing still meanwhile, just as when ice melts into water",
   "it changes smoothly through the point, since the change of density there is far too small to show in the heat at all",
   "it falls suddenly to zero below the point, so that the colder liquid then warms up at the very least touch of heat added to it"],
  "Willem Keesom and Klaus Clusius found in 1932 the sharp lambda-shaped peak in the specific heat of liquid helium at 2.2 K.",
  ["Keesom", "Clusius", "lambda"],
  ["specific heat peak", "lambda transition", "no latent heat"])

q("PHY-1953-NUCLEI-ALIGNED-BY-ELECTRON-SPINS", P, 1953, 1951,
  "The Overhauser effect: saturating the electron spin resonance in a metal raises the nuclear polarisation by roughly the ratio of electron to nuclear magnetic moments.",
  "Overhauser_effect",
  "In a magnetic field the nuclei of a metal are aligned only very slightly at ordinary temperatures, far less than its conduction electrons, whose magnetism is about a thousand times greater. The nuclei and the conduction electrons constantly exchange their turning through their contact with each other. Radio waves at the electrons' resonance, made strong enough, wipe out the electrons' alignment.",
  "What might then happen to the alignment of the nuclei?",
  "it grows by hundreds of times, toward what the electrons alone would have at rest, through the constant exchange between the two kinds",
  ["it is wiped out as well, since the nuclei lose their order together with the electrons, with which they exchange their turning",
   "it stays just as it was, since the alignment of nuclei depends on the temperature of the metal and the field alone",
   "the metal glows faintly, the energy the electrons take from the waves being sent out as light by the nuclei"],
  "Albert Overhauser predicted in 1953 that saturating electron spin resonance in a metal greatly enhances nuclear polarisation, as Carver and Slichter confirmed.",
  ["Overhauser", "Carver", "Slichter", "dynamic nuclear polarization", "dynamic nuclear polarisation"],
  ["dynamic nuclear polarisation", "electron-nuclear exchange", "large enhancement of nuclear alignment"])

q("PHY-1960-CURRENT-WAITS-FOR-THE-GAP", P, 1960, 1958,
  "Giaever's tunnelling experiment: current from a normal metal through a thin oxide into a superconductor stays small until the voltage reaches the energy gap.",
  "Ivar_Giaever",
  "Two metal films separated by an oxide layer a few atoms thick pass a small current, electrons leaking through the layer, which grows in step with the voltage. A new theory of superconductivity holds that in a superconductor the electrons can take up energy only in amounts above a certain gap. One film, of lead, is cooled until it superconducts, while the other, of aluminium, stays an ordinary metal.",
  "What might be found for the current through the layer?",
  "it hardly flows until the voltage matches the gap, then climbs swiftly to the value an ordinary pair of metals would give",
  ["it flows with no voltage at all, since the lead film carries current without any resistance",
   "it is just as before, since the leaking of electrons through such a layer is blind to the metal's state",
   "it is largest at the smallest voltages and falls as the voltage rises, the gap drawing electrons through"],
  "Ivar Giaever showed in 1960 that electron tunnelling into a superconductor reveals its energy gap.",
  ["Giaever", "Josephson", "BCS", "Bardeen"],
  ["single-electron tunnelling", "superconducting energy gap", "threshold voltage"])
