# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Physics, batch 23 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

P = "physics"


q("PHY-1967-RIGID-PLATES-TURN-ABOUT-POLES", P, 1967, 1965,
  "McKenzie and Parker's (and Morgan's) plate tectonics: the surface consists of a few rigid plates, each rotating about its own pole on the sphere, transform faults lying on small circles about that pole.",
  "Plate_tectonics",
  "The ocean floor is known to spread from the mid-ocean ridges, the ridges being cut into pieces by faults along which the two sides slide past each other. Earthquakes are crowded into narrow belts, while broad regions between them are almost free of quakes and hardly deformed. Any motion of a rigid cap on a sphere is a turning about some axis through the centre.",
  "How might the motions of the earth's surface be described?",
  "as a few stiff caps each spinning round its own pole, the slipping breaks lying on circles centred there and the spreading growing with distance from it",
  ["as a slow, even stretching of the whole surface as the earth swells, every point moving away from every other, the ridges marking where the stretching is strongest",
   "as many small blocks moving each in its own direction at random, jostled by currents in the mantle beneath them, so that the motions can be found only by measuring every block",
   "as a single shell sliding round the core, the whole surface turning together"],
  "Dan McKenzie and Robert Parker (1967) and Jason Morgan (1968) described the surface as rigid plates rotating about poles.",
  ["McKenzie", "Parker", "Morgan", "plate tectonics", "Euler pole"],
  ["rigid plates", "rotation about a pole on a sphere", "transform faults on small circles"])

q("PHY-1967-WARMING-WITH-HUMIDITY-HELD", P, 1967, 1964,
  "Manabe and Wetherald's radiative-convective model with fixed relative humidity: doubling CO2 warms the surface by about 2 degrees C, roughly double the fixed-water-vapour value, and cools the stratosphere.",
  "Syukuro_Manabe",
  "Earlier estimates of the warming from doubling the carbonic acid gas in the air disagree wildly, partly because they treat the ground's heat balance alone. A column of air can be modelled in which heat is carried upward by convection wherever the air becomes too steep in temperature, and radiation is worked out layer by layer. Warmer air can hold more water vapour, itself a strong absorber of heat radiation, and observations suggest that the relative humidity of the air stays roughly the same as it warms.",
  "What might such a model find for a doubling of carbonic acid gas?",
  "a surface warming of about two degrees, nearly double the figure with the water vapour held fixed and a cooling of the high air above",
  ["a warming of many tens of degrees, since vapour added by the warming adds more warming without end until the oceans boil",
   "a cooling of the surface, since the extra gas reflects sunlight back to space before it reaches the ground",
   "a warming far too small to measure, the gas already absorbing all the heat radiation it can"],
  "Syukuro Manabe and Richard Wetherald found in 1967 that doubling CO2 warms the surface by about 2 degrees C with relative humidity held fixed.",
  ["Manabe", "Wetherald", "climate sensitivity", "greenhouse"],
  ["water-vapour feedback", "radiative-convective equilibrium", "stratospheric cooling"])

q("PHY-1964-FALLING-GAS-LIGHTS-THE-QUASAR", P, 1964, 1963,
  "Zel'dovich and Salpeter's proposal that quasars are powered by accretion of gas onto a supermassive collapsed object, releasing a large fraction of the rest-mass energy.",
  "Quasar",
  "Some star-like radio sources lie at great distances yet shine more brightly than whole galaxies, and their light varies within months, so the source can be little larger than the solar system. Nuclear burning releases less than one per cent of the mass of the fuel as energy. Gas falling onto a very compact, massive body speeds up greatly and heats as it strikes itself.",
  "What might power such sources?",
  "matter dropping into a huge collapsed body at the heart of a galaxy, giving up a large share of its rest energy as radiation",
  ["the nuclear burning of an enormous number of ordinary stars packed together, each shining as the sun does, their light added up into a single point of light",
   "the light of a single bright star close to the sun, its great shift of colour coming from its fast motion",
   "the slow cooling of a hot young galaxy, which glows like an ember as it shrinks"],
  "Yakov Zel'dovich and Edwin Salpeter proposed in 1964 that quasars are powered by gas falling onto a massive collapsed object.",
  ["Salpeter", "Zel'dovich", "Zeldovich", "black hole", "accretion"],
  ["accretion power", "high efficiency compared with fusion", "compact massive central object"])

q("PHY-1964-ECHO-DELAYED-PASSING-THE-SUN", P, 1964, 1962,
  "Shapiro's prediction of a fourth test of general relativity: radar echoes passing near the sun are delayed (by up to about 200 microseconds).",
  "Shapiro_time_delay",
  "Radar echoes have now been received from Venus and Mercury, and the round-trip times can be measured to a few millionths of a second. The general theory of relativity says that light passing near the sun is bent and that clocks run slow near it, but these effects have so far been tested only by the bending of starlight and the shift of spectral lines. A planet's echo can be timed when the planet lies nearly behind the sun.",
  "What might the theory predict for such echoes?",
  "a round trip that takes longer than the straight-line distance allows, the extra growing to some two hundred microseconds near the sun",
  ["a round trip shorter than in flat space, since light near the sun falls toward it and gains speed, as a stone does, cutting the time by a measurable amount",
   "the same round trip as in flat space, since the bending of the path is too slight to change the time",
   "the echo lost entirely, since the sun swallows any radar wave passing near it"],
  "Irwin Shapiro predicted in 1964 that radar echoes passing near the sun are delayed by general relativity.",
  ["Shapiro", "Shapiro delay", "time delay"],
  ["gravitational time delay", "fourth test of general relativity", "radar timing"])

q("PHY-1966-FASTEST-PROTONS-STOPPED-BY-THE-GLOW", P, 1966, 1965,
  "The Greisen-Zatsepin-Kuzmin limit: cosmic-ray protons above about 5x10^19 eV lose energy by pion production on the cosmic microwave background, so few arrive from distant sources.",
  "Greisen%E2%80%93Zatsepin%E2%80%93Kuzmin_limit",
  "A faint glow of radio waves at a temperature of about three degrees has just been found filling all space evenly. The most energetic cosmic rays, thought to be protons from far beyond our galaxy, carry energies around a hundred million million million electron-volts. A proton striking a photon of enough energy, as measured in the proton's own frame, makes a pion and loses a fifth of its energy, and to a very fast proton the feeble photons of the glow appear as hard gamma rays.",
  "What might this mean for the energies of cosmic-ray protons from far away?",
  "beyond some fifty million million million volts the particles are slowed by the glow within a few hundred million light-years, so few such rays reach us",
  ["they arrive at every energy without loss, since a photon of a mere three degrees is far too weak to affect a proton however fast it moves",
   "they gain energy from the glow as they travel, so the fastest rays grow ever faster the farther they come",
   "they are all bent back by the glow at the edge of our galaxy, so the rays seen all come from our own galaxy"],
  "Kenneth Greisen, and Georgiy Zatsepin and Vadim Kuzmin, showed in 1966 that the microwave background limits cosmic-ray proton energies.",
  ["Greisen", "Zatsepin", "Kuzmin", "GZK", "cosmic microwave background"],
  ["energy cutoff", "pion production on background photons", "limited travel distance"])
