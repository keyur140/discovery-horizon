# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Invention and engineering, batch 27 (v0.5, D30), with seeded option-length ranks (D33).
Draft: every item needs author audit and the modern-control screen."""
from common import q

I = "invention_engineering"



q("INV-1923-CANCELLING-THE-VALVE-FEEDBACK", I, 1923, 1922,
  "Hazeltine's neutrodyne: feeding back an antiphase signal through a small capacitor equal to the triode's grid-plate capacitance neutralizes it, stopping oscillation in tuned RF amplifiers.",
  "Neutrodyne",
  "Radio amplifiers built from several triode stages, each tuned to the incoming wave, tend to break into a howl of their own, because the small capacitance between grid and plate inside each valve feeds part of the output back to the input. A small adjustable capacitor can be wired from an extra coil winding, wound the reverse way, back to the grid, feeding back a signal opposite in phase to the one leaking through the valve.",
  "What might happen when the small capacitor is set to match the valve's own grid-plate capacitance?",
  "it amplifies steadily without howling, the two fed-back signals cancelling",
  ["it howls louder than before, the extra capacitor doubling the signal that is fed back to the grid",
   "it falls silent altogether, the cancelling signal wiping out the wanted signal along with the howl",
   "it amplifies a hundred times more than before, each stage now feeding itself into a runaway gain"],
  "Louis Hazeltine showed in 1923 that an equal and opposite feedback through a small capacitor neutralizes triode amplifiers.",
  ["Hazeltine", "neutrodyne", "neutralization", "neutralisation"],
  ["neutralization of feedback", "stable tuned amplification"])
