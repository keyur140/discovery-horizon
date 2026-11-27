# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Invention and engineering, batch 13 (v0.5, D30). Written to the v0.5 rules in
../AUTHORING.md. Draft: every item needs author audit and the modern-control screen."""
from common import q

I = "invention_engineering"

q("INV-1883-MIDDLE-WIRE-SAVES-COPPER", I, 1883, 1880,
  "The three-wire distribution system (Edison; Hopkinson): two dynamos in series with a neutral middle wire, so lamps are fed at double voltage overall.",
  "Three-wire_single-phase_electric_power",
  "Electric lamps of about one hundred volts are to be fed from a central station through copper mains. The copper is the largest cost, and for the same power sent the waste in the mains falls greatly as the voltage is raised, but the lamps cannot be made to run at more than about one hundred volts each.",
  "How might much less copper be used in the mains?",
  "join two dynamos in series with a third middle wire and share the lamps between the two halves, so most of the power goes at double voltage",
  ["use much thinner wires for the mains, since a thin copper wire carries a current with far less waste than a thick one does",
   "feed the lamps from one single main without any return wire, since the current of the lamps goes back to the station through the air",
   "run the dynamos very slowly, since a slowly turning dynamo puts little strain on the mains and so lets far thinner copper be used"],
  "Thomas Edison (and John Hopkinson) patented the three-wire distribution system in 1883.",
  ["Edison", "Hopkinson", "three-wire"],
  ["three-wire system", "neutral conductor", "higher voltage saves copper"])

q("INV-1902-SPARK-AT-A-FIXED-GAP", I, 1902, 1897,
  "Bosch and Honold's high-voltage magneto ignition with a spark plug.",
  "Spark_plug",
  "Petrol engines fire their charge with a tube kept glowing by a small flame, or by contacts snapped apart inside the cylinder by a moving lever. Both often fail, and the snapping contacts wear and stick at high speeds. A coil turned in the field of a magnet can be made to give a current of high voltage.",
  "How might the charge be fired reliably at high speed?",
  "let a magneto turned by the engine send its pulse to a plug in the cylinder, where it sparks between two fixed points",
  ["fire the charge with sunlight gathered through a glass lens set in the head of the cylinder, which lights it at each stroke without fail",
   "make the glowing tube white-hot with a larger flame, since a hotter tube in the cylinder can never fire the charge too early",
   "fire the charge only once each minute, since once the charge is lit the flame keeps burning in the cylinder through every stroke"],
  "Robert Bosch's firm, with Gottlob Honold, introduced high-voltage magneto ignition with a spark plug in 1902.",
  ["Bosch", "Honold", "spark plug"],
  ["high-voltage magneto", "spark plug with fixed gap", "electrical ignition"])

q("INV-1915-VAPOUR-JET-SWEEPS-THE-GAS", I, 1915, 1912,
  "Gaede's mercury diffusion pump: a stream of mercury vapour sweeps gas molecules toward a backing pump.",
  "Diffusion_pump",
  "Valves and X-ray tubes need an emptiness far better than the best piston and rotary pumps give. At very low pressures the remaining molecules of gas fly about without striking one another, wandering into the pump only by chance. Mercury boiled in a flask gives a stream of vapour that condenses again on any cooled wall.",
  "How might a far better emptiness be made?",
  "boil mercury so its jet drives the stray molecules toward an ordinary pump, the mercury then condensing again",
  ["work the piston pump ever faster without limit, since a pump worked fast enough draws out every last molecule from the vessel",
   "fill the tube with water and drain it out again, since the draining water carries off every molecule of gas left in the tube",
   "heat the tube white-hot for some hours, since great heat burns up every molecule of gas so that no gas at all remains"],
  "Wolfgang Gaede invented the mercury vapour diffusion pump in 1915.",
  ["Gaede", "diffusion pump"],
  ["vapour jet pumping", "molecular flow regime", "high vacuum"])
