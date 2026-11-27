# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Invention and engineering, batch 15 (v0.5, D30), with seeded option-length ranks (D33).
Draft: every item needs author audit and the modern-control screen."""
from common import q

I = "invention_engineering"

q("INV-1907-SUNLIGHT-SHUTS-THE-GAS", I, 1907, 1904,
  "Dalén's sun valve: a blackened rod among polished ones lengthens in daylight and shuts a beacon's gas off until dusk.",
  "Gustaf_Dal%C3%A9n",
  "Unmanned beacons on rocks and buoys burn gas from a store by day and night alike, so much of the gas is wasted in daylight and the stores must be refilled often. A blackened surface warms far more in sunlight than a bright polished one, and a metal rod lengthens a little as it warms.",
  "How might a beacon be made to burn its gas only by night, with no keeper?",
  "set a blackened rod among polished ones, so that daylight lengthens the black rod more than the others and its growth closes the gas valve",
  ["set a polished rod among blackened ones, so that daylight lengthens the polished rod most of all and its growth closes the gas valve until dusk",
   "let the beacon's own flame warm a rod that closes the valve, since a flame burns hotter by day and so shuts itself off at sunrise",
   "paint the whole lantern black, so that sunlight falling on it warms the gas in the store until it is too thin to flow"],
  "Gustaf Dalén invented the sun valve in 1907, which shuts a beacon's gas off in daylight by the unequal heating of a blackened rod.",
  ["Dalén", "Dalen", "sun valve", "solventil"],
  ["blackened rod absorbs daylight", "thermal expansion shuts the gas", "automatic daylight switch-off"])

q("INV-1918-TWO-VALVES-HOLD-A-STATE", I, 1918, 1914,
  "Eccles and Jordan's trigger relay (the flip-flop): two cross-coupled valves with two stable states, switched by a pulse.",
  "Flip-flop_(electronics)",
  "In a three-electrode valve, a small change of voltage on the grid makes a large change in the current to the plate, and the voltage at one valve's plate can be led to the grid of another. Counting and signalling work needs a circuit with no moving parts that stays in one of two states until a short pulse turns it to the other.",
  "How might such a circuit be built from valves?",
  "join two valves so that each one's plate sets the other's grid, so that while one passes current it holds the other shut till a pulse flips them",
  ["use one valve with its plate joined straight to its own grid, which then holds whichever state a pulse last gave it for as long as it is heated",
   "heat the filament of one valve only for a moment, since a valve goes on passing current for hours after its filament has cooled",
   "set two valves side by side, plate joined to plate and grid to grid, so their two currents add and hold the circuit in one state until a pulse"],
  "William Eccles and F. W. Jordan patented the two-valve trigger circuit, the flip-flop, in 1918.",
  ["Eccles", "Jordan", "flip-flop", "bistable", "multivibrator"],
  ["cross-coupled valves", "two stable states", "switched by a pulse"])

q("INV-1922-COLD-FROM-A-FLAME-NO-PUMP", I, 1922, 1918,
  "Von Platen and Munters's pumpless absorption refrigerator: hydrogen fills the circuit so the pressure is equal everywhere and ammonia evaporates into it.",
  "Absorption_refrigerator",
  "In the absorption cold machine, a flame drives ammonia gas out of its solution in water at high pressure. The ammonia is cooled to a liquid, evaporates in the cold box at low pressure, and is taken up by the water again, and a pump must force the solution back into the boiler against the higher pressure. A liquid evaporates into a space filled with another gas just as it would into an empty space, at the pressure of its own vapour alone.",
  "How might such a machine be built with no pump or other moving part?",
  "fill the circuit with a light gas that the water does not take up, so the pressure is the same everywhere and the ammonia evaporates into that gas",
  ["leave out the water entirely, since pure ammonia driven off by the flame cools itself again in the cold box and so returns to the boiler of its own accord",
   "set the cold box high above the boiler, so that the liquid ammonia falls back of its own weight with force enough to raise the pressure",
   "warm the cold box with the flame as well as the boiler, since the ammonia then evaporates faster and takes up more heat"],
  "Baltzar von Platen and Carl Munters invented the pumpless absorption refrigerator, with hydrogen as a pressure-equalising gas, in 1922.",
  ["Platen", "Munters", "Electrolux"],
  ["pressure-equalising inert gas", "evaporation at partial pressure", "no moving parts"])

q("INV-1924-SPINNING-TOWERS-FOR-SAILS", I, 1924, 1920,
  "Flettner's rotor ship: tall spinning cylinders on deck, turned by small motors, use the sideways push of the wind (Magnus effect) to drive the ship.",
  "Rotor_ship",
  "A ball spun as it is thrown swerves in flight, and a cylinder spinning in a stream of air is pushed sideways, across the stream. The push grows with the speed of the spin and with the speed of the wind. Sailing ships need large crews to handle their many sails.",
  "How might this push be used to drive a ship?",
  "stand tall cylinders upright on the deck, spun by small motors, so that the wind blowing across them pushes the ship along with few hands",
  ["spin tall cylinders very fast on the deck in still air, since a spinning cylinder makes its own wind and so drives the ship along even in a flat calm",
   "spin tall cylinders on the deck, since their push drives a ship straight into the eye of the wind, a thing beyond any sail",
   "spin short cylinders lying flat below the waterline, so the water rushing past pushes the ship forward in any weather"],
  "Anton Flettner's rotor ship Buckau, driven by spinning cylinders through the Magnus effect, sailed in 1924.",
  ["Flettner", "Buckau", "rotor ship", "Magnus"],
  ["Magnus effect", "spinning cylinders as sails", "wind-driven propulsion"])
