# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Physics, batch 17 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

P = "physics"

q("PHY-1883-HOT-THREAD-CHARGES-THE-PLATE", P, 1883, 1880,
  "The Edison effect: in a lamp with an extra plate sealed inside, current flows across the vacuum from the hot filament to the plate only when the plate is positive.",
  "Thermionic_emission",
  "The glass of carbon-thread lamps darkens with use, except along a clean line just behind one leg of the thread, the leg joined to the negative side of the supply, as though something were being thrown off the hot thread from that side. A metal plate is sealed into such a lamp near the thread but touching nothing, and a galvanometer is joined between the plate and one end of the thread.",
  "What might the galvanometer show as the lamp glows?",
  "a current when the plate is joined to the thread's positive end, and hardly any to its other end",
  ["a current of the same strength whichever end of the thread the plate is joined to, carried across the bulb by the little gas left in it",
   "a current only when it joins the plate to the negative end of the thread, that negative end drawing charge back from the plate",
   "the needle stays at rest in both cases, since the plate touches only the empty space within the bulb"],
  "Thomas Edison observed in 1883 that current flows across the vacuum from a hot filament to a positively charged plate.",
  ["Edison effect", "thermionic", "Edison", "emission"],
  ["thermionic emission", "one-way current across vacuum", "negative charge leaves the hot filament"])

q("PHY-1887-CONE-BEHIND-THE-BULLET", P, 1887, 1884,
  "Mach and Salcher's spark photographs of supersonic bullets showing the conical shock (Mach) wave, with sine of its half-angle equal to the sound speed over the bullet speed.",
  "Ernst_Mach",
  "A sharp change in the density of air bends light passing through it, and so can be seen against a bright ground. A bullet fired faster than sound is photographed in the flash of an electric spark lasting a millionth of a second. A boat moving faster than the waves it makes leaves a V of waves spreading back from its bow.",
  "What might the photograph show around the bullet?",
  "a cone-shaped wave trailing from the bullet's nose, its angle narrower the faster the bullet flies compared with sound",
  ["a round wave going out ahead of the bullet evenly in every direction, as from a bell",
   "a single flat wave that stands still in the air at a fixed distance in front of the bullet's nose",
   "the bullet alone, since air moving past a bullet stays clear as glass"],
  "Ernst Mach and Peter Salcher photographed the conical shock wave of a supersonic bullet in 1887.",
  ["Mach", "Salcher", "shock wave", "Mach cone", "Mach angle"],
  ["conical shock wave", "angle set by ratio of speeds", "supersonic projectile"])

q("PHY-1965-PLANET-TURNS-TWICE-IN-THREE-YEARS", P, 1965, 1962,
  "Pettengill and Dyce's radar finding that Mercury rotates in about 59 days, two-thirds of its 88-day orbit, not synchronously.",
  "Mercury_(planet)",
  "Mercury has long been believed to keep one face always toward the sun, turning once in its 88-day year as the moon does toward the earth. Radar pulses from a great dish are now bounced off the planet, and the spread in frequency of the echo shows how fast its surface turns. Mercury's path round the sun is markedly oval.",
  "What might the echoes show?",
  "it turns once in about 59 days, two thirds of its year, so that the sun rises and sets on every side of it",
  ["it turns once in exactly 88 days, keeping the same face toward the sun as long believed, as tides would make it do",
   "it turns once in about a day, as the earth and Mars do, its turning left quite untouched by the pull of the nearby sun",
   "it turns very slowly backward, once in several years, opposite to its path round the sun"],
  "Gordon Pettengill and Rolf Dyce found by radar in 1965 that Mercury rotates in about 59 days.",
  ["Pettengill", "Dyce", "spin-orbit resonance", "3:2"],
  ["non-synchronous rotation", "rotation two-thirds of orbital period", "radar measurement"])

q("PHY-1965-RIDGE-ENDS-JOINED-BY-FAULTS", P, 1965, 1962,
  "Tuzo Wilson's transform faults: the offsets of mid-ocean ridges are faults that slip only between the ridge ends, in the sense opposite to the apparent offset.",
  "Transform_fault",
  "Mid-ocean ridges, where new sea floor is thought to form and spread away on both sides, are cut across and offset sideways at many places along great fracture zones. If the ridge had once been straight and the offsets were ordinary faults, the pieces would have been dragged apart by sliding along each fracture zone in the direction of the offset.",
  "What might the true sliding along the fracture zones be like?",
  "sliding only on the part between the two ridge ends, and in the opposite sense to that which the offset suggests",
  ["sliding along the whole length of each fracture zone, in the sense of the offset, the ridge pieces being dragged ever further apart",
   "sliding straight up and down, the ridge pieces on either side rising and sinking against each other",
   "slow bending of the sea floor, with the ridge pieces bowed apart"],
  "J. Tuzo Wilson proposed transform faults linking offset ridge segments in 1965.",
  ["Wilson", "transform fault", "transform faults", "Tuzo"],
  ["transform fault", "motion between ridge segments", "slip opposite to apparent offset"])

q("PHY-1968-TOO-FEW-ATOMS-FROM-SUN-PARTICLES", P, 1968, 1965,
  "Davis's Homestake chlorine experiment: the solar neutrino capture rate was well below the predicted value (the solar neutrino problem).",
  "Solar_neutrino_problem",
  "The sun is believed to shine by joining hydrogen into helium, which must give off a great flood of neutrinos, and the number of the more energetic ones reaching the earth has been worked out from the theory of the sun's interior. A great tank of cleaning fluid rich in chlorine, deep in a gold mine, catches such neutrinos, each one turning an atom of chlorine into argon, and the argon atoms are counted every few months.",
  "What might the count show?",
  "well under half the argon atoms the theory of the sun predicts, a shortfall that lasts as the counts go on",
  ["about the number of argon atoms that the theory of the sun predicts, to within the errors of the counting in the mine",
   "far more argon atoms than predicted, the extra being made by cosmic rays reaching down into the mine",
   "the predicted number by night and far fewer by day, since daylight hinders the neutrinos"],
  "Raymond Davis reported in 1968 that solar neutrinos arrive well below the predicted rate.",
  ["Davis", "Homestake", "solar neutrino", "Bahcall"],
  ["deficit of solar neutrinos", "radiochemical detection", "disagreement with solar model"])

q("PHY-1968-HARD-POINTS-INSIDE-THE-PROTON", P, 1968, 1965,
  "SLAC-MIT deep inelastic electron-proton scattering: large-angle inelastic scattering is far stronger than elastic and nearly independent of momentum transfer (scaling), indicating point-like constituents.",
  "Deep_inelastic_scattering",
  "Electrons of very high energy from a new two-mile machine are fired at protons. When they bounce off leaving the proton whole, the scattering falls off very steeply at large angles, since the proton's charge is spread over a cloud of definite size. In most hard collisions, though, the proton is broken up into many particles, and the electron loses much of its energy.",
  "What might the rate of the hard break-up scatterings at large angles be found to be?",
  "far higher than for the whole proton, as if the electrons were striking small hard points within it",
  ["falling off just as steeply as for the whole proton, the charge being spread smoothly through all of it and its pieces",
   "nil beyond a certain angle, since an electron is too light to throw back a heavy proton's parts at large angles",
   "far higher, but only at the lowest energies, the hard scatterings fading away as the energy of the electrons is raised"],
  "Experiments at SLAC from 1968 found strong deep inelastic electron-proton scattering, showing point-like constituents.",
  ["deep inelastic", "SLAC", "parton", "scaling", "Bjorken", "quark"],
  ["point-like constituents in the proton", "scaling", "large-angle inelastic scattering"])
