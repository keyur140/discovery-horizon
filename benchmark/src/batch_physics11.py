# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Physics, batch 11 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md.
Draft: every item needs author audit and the modern-control screen."""
from common import q

P = "physics"

q("PHY-1913-TURNING-LOOP-SHIFTS-FRINGES", P, 1913, 1910,
  "The Sagnac effect: light sent both ways round a rotating loop shows a fringe shift proportional to the rotation rate.",
  "Sagnac_effect",
  "A beam of light is split in two, and mirrors send the two halves round the same closed loop in opposite directions before they meet again to make fringes. The whole apparatus, light source and mirrors together, is mounted on a table that can be set turning steadily.",
  "What might happen to the fringes when the table turns?",
  "they shift in proportion to the speed of turning, since the beam going with the turning takes longer to come round than the other",
  ["they stay quite still, since both beams share in the turning equally and so must take exactly the same time to come all the way round",
   "they shift only once the turning stops, as the mirrors settle back into their proper places after being pulled outward by the turning",
   "they vanish entirely, since light cannot travel round a closed loop of mirrors while that loop is turning"],
  "Georges Sagnac showed in 1913 that rotation shifts the fringes of light sent both ways round a loop.",
  ["Sagnac", "ring laser", "gyroscope"],
  ["rotation detected optically", "fringe shift proportional to rotation", "counter-propagating beams"])

q("PHY-1899-LONG-WAVES-BREAK-THE-FORMULA", P, 1899, 1896,
  "Lummer and Pringsheim (and Rubens and Kurlbaum, 1900) find Wien's radiation law fails at long wavelengths, where energy grows with temperature.",
  "Wien_approximation",
  "Wien has given a formula for how the radiation of a black body is shared among the different wavelengths, and it fits the measurements at short wavelengths well. New bolometers and new ways of sifting out long rays now allow the radiation to be measured at far longer wavelengths, and at many temperatures.",
  "What might careful measurement of the longest rays show?",
  "at long wavelengths the energy is greater than the formula gives, growing in step with the temperature itself",
  ["the formula holds at every wavelength and every temperature, within the small errors of the measurement itself",
   "at long wavelengths the energy is less than the formula gives, and it falls away fast as the temperature rises",
   "at long wavelengths no energy at all is given off by the body, however hot it may be made to be"],
  "Lummer and Pringsheim found in 1899, and Rubens and Kurlbaum confirmed in 1900, that Wien's law fails for long waves.",
  ["Lummer", "Pringsheim", "Rubens", "Kurlbaum", "Rayleigh-Jeans", "ultraviolet catastrophe"],
  ["Wien law fails at long wavelengths", "energy proportional to temperature at long wavelengths", "black-body measurement"])

q("PHY-1908-GRAINS-THIN-OUT-LIKE-AIR", P, 1908, 1905,
  "Perrin's sedimentation equilibrium of gamboge grains: their number falls exponentially with height, giving Avogadro's number in agreement with other methods.",
  "Jean_Baptiste_Perrin",
  "Tiny grains of resin, all of one size, are kept in water in a thin glass cell and watched under the microscope for days. They dance without stopping, as if knocked about by the molecules of the water. If they behave like the molecules of a gas, gravity should pull them down while their motion spreads them upward.",
  "How might the grains be found to spread with height?",
  "their number halves with each equal step upward as air thins with height, giving a count of molecules as other methods do",
  ["they all sink to the bottom within some hours and then lie still, since their dancing is only the stirring left from filling the cell",
   "they spread evenly from the top of the cell to the bottom, since their dancing is far too strong for gravity to have any effect",
   "they gather at the top of the cell, since the dancing of grains that are knocked by the water lifts them upward against gravity"],
  "Jean Perrin showed in 1908 that suspended grains thin out exponentially with height, measuring Avogadro's number.",
  ["Perrin", "Avogadro"],
  ["exponential height distribution", "molecular reality confirmed", "Avogadro's number measured"])

q("PHY-1940-SPLITS-WITHOUT-A-STRIKE", P, 1940, 1939,
  "Flerov and Petrzhak's discovery of spontaneous fission of uranium.",
  "Spontaneous_fission",
  "Uranium nuclei split in two when struck by neutrons, setting free great energy. The theory of the nucleus as a charged drop suggests that the heaviest nuclei are only just held together against the push of their charges. A very sensitive chamber lined with a large amount of uranium is set up in a deep underground station, shielded from all sources of neutrons.",
  "What might the chamber record?",
  "a few splittings of uranium nuclei each hour, taking place of their own accord without any neutron to strike them",
  ["no splittings at all, since a uranium nucleus can split in two only when a neutron strikes it from somewhere outside",
   "as many splittings as with neutrons, since the shielding of the station makes no difference to splitting",
   "splittings only by day, since sunlight reaching down from above gives each nucleus the energy to split"],
  "Georgy Flerov and Konstantin Petrzhak discovered spontaneous fission of uranium in 1940.",
  ["Flerov", "Petrzhak", "spontaneous fission"],
  ["spontaneous fission", "fission without neutrons", "rare decay of heavy nuclei"])

q("PHY-1926-CENTRE-WILL-NOT-SHAKE", P, 1926, 1914,
  "Jeffreys's demonstration that the earth's core is liquid, from the absence of shear waves and the earth's tidal rigidity.",
  "Earth%27s_outer_core",
  "Earthquake waves of the shaking kind are never recorded on the far side of the earth beyond a certain distance from the shock, though the pressure waves are, arriving late and bent. The earth's tides of the body show its average stiffness to be greater than that of steel, but less than the stiffness of its rocky outer part alone would give.",
  "What might the central core of the earth be made of?",
  "liquid metal, which carries pressure waves but no shaking waves, the earth as a whole still being stiff",
  ["solid iron, stiffer than steel all through, which carries both kinds of wave faster than the rocks above it",
   "gas held under very great pressure, which carries neither kind of wave and so makes the earth hollow inside",
   "empty space, the outer shell of rock being held up by its own arch like the dome of a great hall"],
  "Harold Jeffreys showed in 1926 that the earth's core is liquid.",
  ["Jeffreys", "outer core"],
  ["liquid core", "shear waves not transmitted", "tidal rigidity evidence"])
