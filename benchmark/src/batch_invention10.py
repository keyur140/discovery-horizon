# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Invention and engineering, batch 10 (v0.5, D30). Written to the v0.5 rules in
../AUTHORING.md. Draft: every item needs author audit and the modern-control screen."""
from common import q

I = "invention_engineering"

q("INV-1910-BULB-BELOW-THE-BOW", I, 1910, 1905,
  "Taylor's bulbous bow: a rounded bulb below the waterline at the bow sets up a wave that partly cancels the bow wave, reducing resistance.",
  "Bulbous_bow",
  "At high speeds much of a ship's resistance comes from the great wave it raises at its bow. Two sets of waves can cancel where the crest of one meets the trough of the other. Models of ships can be towed along a long basin of water to measure their resistance at different speeds.",
  "How might the bow wave be reduced without changing the ship's length?",
  "fit a rounded bulb below the waterline at the foot of the bow, which raises its own wave that partly cancels the bow wave",
  ["make the bow as blunt and broad as possible above the water, since a blunt bow pushes the water aside without raising any wave",
   "fit sharp fins along the sides near the waterline, which cut each wave into ripples that carry away no energy",
   "make the hull of rough plates rather than smooth ones, since roughness holds the water to the hull and so stops the bow wave"],
  "David W. Taylor introduced the bulbous bow on USS Delaware, designed around 1907-1910.",
  ["bulbous bow", "Taylor"],
  ["wave cancellation", "reduced wave-making resistance", "bulb below the waterline"])

q("INV-1912-OUTPUT-FED-BACK-TO-GRID", I, 1912, 1910,
  "Armstrong's regenerative circuit: feeding part of the valve's plate output back to its grid in phase gives enormous amplification (and oscillation).",
  "Regenerative_circuit",
  "The three-electrode valve amplifies weak signals from an aerial a few times when they are applied to its grid and taken from its plate. Faint distant stations are still too weak to hear. Some of the signal in the plate circuit can be passed back to the grid circuit through a coil coupled to both.",
  "How might the valve be made to amplify far more?",
  "pass part of the amplified plate current back to the grid in step with the signal, so the valve amplifies it again and again",
  ["pass part of the amplified plate current back to the grid in opposition to the signal, which always multiplies the amplification",
   "join many aerials together to the one grid, since a signal grows without limit with the number of aerials",
   "remove the grid altogether, since it only holds back the electrons and the valve amplifies better with two electrodes"],
  "Edwin Howard Armstrong invented the regenerative (positive feedback) circuit in 1912.",
  ["Armstrong", "regenerative", "positive feedback", "regeneration"],
  ["positive feedback", "regenerative amplification", "valve oscillator"])

q("INV-1926-ROW-OF-IDLE-RODS", I, 1926, 1920,
  "The Yagi-Uda antenna: a driven dipole with unpowered parasitic reflector and director rods beams short waves in one direction.",
  "Yagi%E2%80%93Uda_antenna",
  "A straight rod half a wave long, fed with short-wave currents at its middle, sends waves out equally on both sides. A second rod of nearly the same length placed close by, not joined to anything, picks up the waves and sends them out again, and its effect depends on whether it is a little longer or a little shorter than the fed rod.",
  "How might short waves be sent strongly in one direction only?",
  "place a slightly longer unfed rod behind the fed one and several slightly shorter unfed rods in a row in front, so the waves add up forward",
  ["use one fed rod many waves long, since a longer rod always sends its waves along its own length in one direction only, whatever its feed may be",
   "surround the fed rod with a closed metal box, since a box lets the waves out only through its open end and so needs no other rods of any kind",
   "place unfed rods of exactly the same length all around the fed one, since equal rods add their waves together equally on every side"],
  "Shintaro Uda and Hidetsugu Yagi described the directional parasitic array in 1926.",
  ["Yagi", "Uda", "parasitic element"],
  ["parasitic elements", "director and reflector", "directional antenna"])

q("INV-1952-PINCHED-WAIST-FUSELAGE", I, 1952, 1950,
  "Whitcomb's area rule: transonic drag depends on the smooth variation of total cross-sectional area along the aircraft, so the fuselage is narrowed where the wings join.",
  "Area_rule",
  "Aircraft flying near the speed of sound meet a sudden steep rise of drag, and new fighters with powerful engines cannot fly through it. Wind tunnels with slotted walls can now test models near the speed of sound. The drag rise is far greater for some shapes than others of the same frontal size.",
  "How might the drag rise be lessened?",
  "shape the whole craft so its total cross-section area changes smoothly from nose to tail, narrowing the body where the wings join",
  ["make the body as wide as possible where the wings join, since a wide body there shields the wings from the shock of the air",
   "make every surface of the craft as rough as possible, since roughness breaks up the shock waves into many small weak ones",
   "fly with the wings swept forward and the body made very thick, since thickness at speed of sound lowers the drag of the air"],
  "Richard Whitcomb discovered the transonic area rule in 1952.",
  ["area rule", "Whitcomb", "coke bottle", "wasp waist"],
  ["area rule", "smooth cross-sectional area distribution", "transonic drag reduction"])
