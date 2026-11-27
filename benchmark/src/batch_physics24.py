# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Physics, batch 24 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

P = "physics"



q("PHY-1888-LIGHT-DRAINS-NEGATIVE-PLATE", P, 1888, 1887,
  "Hallwachs effect: ultraviolet light discharges a negatively charged clean zinc plate but not a positively charged one, and charges a neutral plate positive.",
  "Wilhelm_Hallwachs",
  "Hertz has found that light from one spark makes a second spark gap break down more easily, and that the effect comes from the ultraviolet part of the light, since a sheet of glass in between stops it. A freshly cleaned zinc plate is fixed to a gold-leaf electroscope, charged, and lit by an arc lamp rich in ultraviolet.",
  "What might happen to the charge on the plate?",
  "a negative charge leaks away quickly while a positive charge stays put, and an uncharged plate slowly gains a small positive charge",
  ["either charge leaks away at the same rate, since the light simply makes the air around the plate conduct",
   "a positive charge leaks away quickly while a negative charge holds, the light carrying positive charge to the zinc",
   "the charge stays exactly the same, light being far too feeble to move electricity"],
  "Wilhelm Hallwachs found in 1888 that ultraviolet light drives negative charge off a clean zinc plate, leaving it positively charged.",
  ["Hallwachs", "photoelectric", "photoemission"],
  ["photoelectric effect", "negative charge emitted by light"])

q("PHY-1885-SHEARED-SAND-SWELLS", P, 1885, 1884,
  "Reynolds's dilatancy: closely packed granular media must expand when sheared, so squeezing a rubber bag of water-saturated sand draws water in.",
  "Dilatancy_(granular_material)",
  "Sand on a beach just left by the tide is packed close and filled with water to its surface. When a foot presses down on it, the sand around the foot at once turns pale and dry-looking. A rubber bag is filled with tightly packed sand and water and fitted with a glass tube in which the water level can be read.",
  "What might the water level in the tube do as the bag is squeezed?",
  "fall, the jostled grains needing more room and drawing water in",
  ["rise, the squeeze driving water out of the sand as from a sponge pressed in the hand",
   "stay level, since sand and water are both nearly incompressible and the bag keeps its volume",
   "jump up and down in time with each squeeze, the water sloshing through the grains"],
  "Osborne Reynolds showed in 1885 that closely packed grains must swell when sheared, so a squeezed bag of wet sand draws water in.",
  ["Reynolds", "dilatancy", "dilatant"],
  ["dilatancy", "granular media expand under shear"])

q("PHY-1890-OLIVE-OIL-FILM-THICKNESS", P, 1890, 1889,
  "Rayleigh's oil-film measurement: the olive-oil film just able to stop camphor motion on water is about 1.6 millionths of a millimetre thick, of molecular size.",
  "John_William_Strutt,_3rd_Baron_Rayleigh",
  "Camphor scrapings dance about on clean water, and a trace of oil on the surface stops them. A weighed drop of olive oil is put on a large basin of clean water of known area, where it spreads into a film just thick enough that the camphor still stops. The thickness of the film follows from the volume of the drop and the area it covers.",
  "About how thick might the film be?",
  "less than two millionths of a millimetre, near the size other methods suggest for a molecule",
  ["about a thousandth of a millimetre, a thickness that would show the colours of a soap bubble in white light",
   "about a tenth of a millimetre, since oil clings to itself and floats on the water as a thick flat lens",
   "thinner without limit, the film spreading until it covers any basin"],
  "Lord Rayleigh found in 1890 that an olive-oil film just able to stop camphor motion is under two millionths of a millimetre thick.",
  ["Rayleigh", "monolayer", "monomolecular"],
  ["molecular size from oil films", "surface films"])

q("PHY-1888-JIGGLING-NEVER-STOPS", P, 1888, 1887,
  "Gouy's study of Brownian motion: it is livelier for smaller particles and less viscous liquids, independent of external vibration or light, persists indefinitely, and he attributed it to molecular agitation.",
  "Louis_Georges_Gouy",
  "Tiny grains suspended in water, seen under a microscope, jiggle without rest, and Brown showed that dead and mineral grains do it as well as pollen. Some have blamed tremors of the building, uneven warming by the lamp, or currents in the drop. Samples can be kept sealed for months, set up far from traffic in the country, and compared across grain sizes and liquids of different stickiness.",
  "What might such tests show about the jiggling?",
  "it is livelier for finer specks and in thinner fluids, and persists unchanged for months inside a closed vessel",
  ["it fades within hours in a sealed cell and stops entirely in the quiet countryside, so building tremors are its real cause after all",
   "it is the same for all grain sizes, being driven by small currents that the lamp's warmth sets up in the drop",
   "it is fastest for the largest grains, which feel more of the jostling, and in the stickiest liquids"],
  "Louis Georges Gouy showed in 1888 that Brownian motion is livelier for smaller particles and thinner liquids, persists indefinitely, and comes from molecular agitation.",
  ["Gouy", "molecular agitation", "thermal motion"],
  ["Brownian motion", "molecular agitation", "viscosity dependence"])

q("PHY-1899-RADIUM-RAYS-BENT-BY-MAGNET", P, 1899, 1898,
  "Giesel (and Becquerel, Meyer and von Schweidler): part of the radiation from radium is deflected by a magnetic field in the same sense as cathode rays.",
  "Friedrich_Oskar_Giesel",
  "Compounds of radium and polonium, newly separated from pitchblende, send out rays that darken plates and make air conduct, like the rays of uranium but far stronger. Cathode rays in a tube are bent aside by a magnet, while Röntgen's rays go straight on past the strongest magnet.",
  "What might a strong magnet do to the radium rays?",
  "bend part of them aside in the same sense as cathode rays, as if those carried negative charge",
  ["leave every ray running straight on, like Röntgen's rays, since radium rays are a kind of light",
   "bend all of them in a slow circle around the magnet's pole, the rays being swirls in the ether itself",
   "make them stronger, the magnet stirring the radium into giving off more rays"],
  "Friedrich Giesel (and Becquerel, Meyer and von Schweidler) found in 1899 that part of the radium rays is bent by a magnet like cathode rays.",
  ["Giesel", "Schweidler", "beta"],
  ["magnetic deflection of radium rays", "beta rays are charged particles"])
