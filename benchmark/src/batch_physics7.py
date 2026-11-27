# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Physics, batch 7 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md.
Draft: every item needs author audit and the modern-control screen."""
from common import q

P = "physics"

q("PHY-1901-HOT-METAL-BOILS-OFF-ELECTRONS", P, 1901, 1899,
  "Richardson's law of thermionic emission: hot metals emit electrons at a rate rising steeply (exponentially) with temperature.",
  "Thermionic_emission",
  "A glowing wire in a vacuum bulb lets negative electricity pass to a nearby plate, but not positive. The negative particles of the cathode rays are found in all metals. The current from the hot wire is tiny when it is dull red and grows enormously as the wire is made white hot.",
  "What might be happening at the hot wire?",
  "the metal itself boils off its negative particles like vapour from a liquid, in numbers rising steeply with its heat",
  ["the gas left in the bulb is broken up by the great heat, and the current is carried only by the charged parts of that gas",
   "impurities on the surface of the wire burn off as a charged smoke, which is all used up once the wire has become clean",
   "the glowing light of the wire charges the plate, and the current would pass just as well through glass"],
  "Owen Richardson formulated the law of thermionic emission from hot metals in 1901.",
  ["Richardson", "thermionic"],
  ["thermionic emission", "electrons evaporate from hot metal", "emission rises steeply with temperature"])

q("PHY-1902-AIR-STOPS-COOLING-ALOFT", P, 1902, 1899,
  "Teisserenc de Bort's discovery of the stratosphere: above about 11 km the temperature stops falling with height.",
  "Stratosphere",
  "The air grows colder as one climbs a mountain, by about one degree for every five hundred feet, and it has been assumed that this goes on up to the top of the air. Small balloons without crews, carrying self-recording thermometers, can now be sent up to heights of more than ten miles and recovered.",
  "What might the thermometers show at the greatest heights?",
  "above about seven miles the cooling stops, and the air keeps nearly the same temperature to the greatest heights reached",
  ["the cooling goes on at the same rate to the greatest heights, so the top of the air must lie very close to the absolute zero",
   "the air grows warmer again above about one mile, reaching at ten miles the temperature found at the level of the sea",
   "the readings scatter at random above a few miles, since thermometers cannot work in air so thin and give no true reading there"],
  "Léon Teisserenc de Bort discovered the stratosphere with sounding balloons in 1902.",
  ["stratosphere", "tropopause", "Teisserenc de Bort"],
  ["stratosphere", "temperature stops falling with height", "layered atmosphere"])

q("PHY-1909-FRINGES-IN-FEEBLE-LIGHT", P, 1909, 1905,
  "G. I. Taylor's experiment: interference fringes persist even in extremely feeble light, fewer than one light quantum at a time in the apparatus.",
  "Double-slit_experiment",
  "It has been proposed that light is given out and taken up in small separate parcels of energy. A photograph is taken of the shadow of a needle, whose edges show fine bright and dark bands, using light so feeble that the exposure lasts three months, and on average much less than one parcel of light is in the apparatus at any moment.",
  "What might the photograph show?",
  "the same fine bands as in strong light, unchanged though the parcels pass one at a time",
  ["a plain even patch of light, since bands need many parcels at once to meet and interfere with each other",
   "bands only half as wide as in strong light, since each parcel can interfere only with itself",
   "a blurred shadow only, since the needle's edges scatter feeble light in every direction alike"],
  "Geoffrey Ingram Taylor showed in 1909 that interference fringes form even in extremely feeble light.",
  ["Taylor", "photon", "wave-particle"],
  ["interference with single quanta", "wave-particle duality", "fringes independent of intensity"])

q("PHY-1910-GIANTS-AND-DWARFS", P, 1910, 1905,
  "Hertzsprung and Russell's finding that stars of the same colour (red stars) divide into giants and dwarfs of very different brightness.",
  "Hertzsprung%E2%80%93Russell_diagram",
  "The distances of a few hundred stars are known, so their true brightness can be found. Among the white stars the brightness is much the same, but among the red stars some are hundreds of times brighter than others of exactly the same colour and spectrum. A hot body's colour tells its surface temperature, and so how much light each patch of its surface gives.",
  "What might explain red stars of one colour differing so much in brightness?",
  "the bright ones are giants far larger than the faint ones, so though each patch of surface gives the same light, their whole surface gives far more",
  ["the bright ones are far nearer than measured, so their distances are wrong, and all red stars of one colour really have one and the very same brightness",
   "the bright ones are made of an element that glows more strongly than the matter of the faint ones, though both are of the same heat",
   "the bright ones are seen through less dust than the faint ones, so that dust between the stars alone has dimmed the faint red stars"],
  "Ejnar Hertzsprung and Henry Norris Russell distinguished giant and dwarf stars, Hertzsprung from 1905 and Russell by 1910-1913.",
  ["Hertzsprung", "Russell", "red giant", "main sequence", "dwarf star"],
  ["giant and dwarf stars", "size from luminosity and temperature", "same colour, different radius"])
