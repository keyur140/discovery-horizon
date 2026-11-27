# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Invention and engineering, batch 17 (v0.5, D30), with seeded option-length ranks (D33).
Draft: every item needs author audit and the modern-control screen."""
from common import q

I = "invention_engineering"

q("INV-1915-SEND-ONE-SIDE-BAND-ONLY", I, 1915, 1912,
  "Carson's single-sideband suppressed-carrier transmission: only one sideband carries the speech, so the carrier and the other sideband can be left out.",
  "Single-sideband_modulation",
  "A steady carrier wave whose strength is varied by a voice tone of one pitch can be shown, by simple trigonometry, to be the sum of three steady waves: the carrier itself and two others, just above and just below it by the pitch of the voice. Wires and the space for radio can carry only so many such channels side by side, and most of the power of the transmitter goes into the carrier.",
  "How might the power and the room each channel needs be cut without losing the speech?",
  "send only one of the two waves beside the carrier, leaving out the carrier and the other one and putting a steady wave back in at the receiving end",
  ["send only the carrier itself, since the speech is held in the carrier's own strength and the waves beside it are mere byproducts",
   "send the carrier at a far lower frequency, since a lower carrier takes up less room whatever the voice it carries",
   "send both waves beside the carrier at half power each, since either one alone holds none of the speech"],
  "John Renshaw Carson patented single-sideband suppressed-carrier transmission in 1915.",
  ["Carson", "single-sideband", "single sideband", "suppressed carrier"],
  ["single sideband", "suppressed carrier", "half the bandwidth"])

q("INV-1940-CRACKED-SILICON-GIVES-VOLTAGE", I, 1940, 1938,
  "Ohl's discovery of the p-n junction: a cracked silicon rod whose two sides froze with different impurities gives a large voltage in light.",
  "Russell_Ohl",
  "A rod of silicon purified by melting in a quartz tube, meant for crystal detectors of very short radio waves, has a crack across its middle. When light from a lamp falls near the crack, about half a volt appears between the two ends, far more than any known photocell of the kind gives. Silicon on one side of the crack, tested with a point contact, rectifies in the opposite direction to the silicon on the other side.",
  "What might explain the voltage?",
  "impurities gathered unequally as the melt froze, leaving a boundary between two kinds of silicon, where light frees charges that the boundary drives apart",
  ["the warmth of the lamp, which heats one end more than the other, and so makes the rod work as a thermocouple of a single metal",
   "light knocking electrons right out of the silicon into the air at the crack, as it does from metals in a vacuum tube",
   "a chemical action at the crack, the damp of the air making a tiny battery there that the light speeds up"],
  "Russell Ohl discovered the p-n junction and its photovoltaic effect in a cracked silicon rod in 1940.",
  ["Ohl", "p-n", "p–n", "junction", "photovoltaic"],
  ["p-n junction", "impurity segregation on freezing", "photovoltaic voltage at a boundary"])

q("INV-1940-FAST-CURRENT-CLEANS-THE-TAPE", I, 1940, 1937,
  "High-frequency AC bias in magnetic tape recording (von Braunmühl and Weber): an inaudible fast alternating current added to the signal makes the recording linear and quiet.",
  "Tape_bias",
  "Recordings on magnetic tape are noisy and distorted, because the magnetism left on the tape does not grow in step with weak signals: iron takes up magnetism only grudgingly at first. Adding a steady current to the signal in the recording head helps only a little. Shaking or tapping iron while it lies in a weak field makes it take up far more magnetism.",
  "What might greatly improve the recording?",
  "add a strong current alternating faster than any sound, which shakes the grains so the magnetism left follows the signal",
  ["add to the signal a much stronger steady current, which carries the iron past its grudging start so that weak sounds are then taken up fully and faithfully",
   "run the tape very much slower past the recording head, so that each grain has far longer to take up the magnetism of the sound",
   "heat the tape as it passes the head, so that the iron takes up magnetism readily and then holds it"],
  "Hans Joachim von Braunmühl and Walter Weber introduced high-frequency AC bias for magnetic tape recording in 1940.",
  ["Weber", "Braunmühl", "AC bias", "high-frequency bias", "Magnetophon"],
  ["high-frequency AC bias", "linear magnetic recording", "low noise and distortion"])
