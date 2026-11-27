# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Invention and engineering, batch 6 (v0.5, D30). Written to the v0.5 rules in
../AUTHORING.md. Draft: every item needs author audit and the modern-control screen."""
from common import q

I = "invention_engineering"

q("INV-1903-ROCKET-NEEDS-NO-AIR", I, 1903, 1899,
  "Tsiolkovsky's rocket equation: a rocket works in empty space, and its final speed grows with exhaust speed and the logarithm of its mass ratio.",
  "Tsiolkovsky_rocket_equation",
  "Powder rockets are used for signals and lifesaving lines, and some writers dream of travel to other worlds. It is commonly said that a rocket moves by pushing against the air behind it, and so could not work in the empty space above the air. Every action has an equal and opposite reaction.",
  "Could a rocket travel through empty space, and how fast?",
  "yes, by the push of its own escaping gas; its final speed grows with the speed of the gas and with how much of its weight is fuel",
  ["no, since it moves only by pushing against the air, so it would stop at once when it passed beyond the very top of all the atmosphere",
   "yes, but it can never move faster than its gas leaves it, however much fuel it carries, so it could never leave the earth",
   "yes, but only for an instant, since in empty space the gas would freeze inside it and the rocket could not burn further"],
  "Konstantin Tsiolkovsky published the rocket equation and the case for rockets in space in 1903.",
  ["Tsiolkovsky", "rocket equation"],
  ["reaction propulsion in a vacuum", "rocket equation", "mass ratio"])

q("INV-1919-SLOT-ALONG-THE-WING", I, 1919, 1913,
  "Handley Page and Lachmann's slotted wing: a slot near the leading edge delays the stall to higher angles.",
  "Leading-edge_slot",
  "An aeroplane wing gives more lift the more steeply it meets the air, until at a certain angle the flow breaks away from its upper surface, the lift falls suddenly and the machine may fall. The breakaway begins near the front of the upper surface, where the air is slowed.",
  "How might a wing be made to keep its lift to steeper angles?",
  "cut a narrow slot along the front of the wing, so fast air from below flows over the upper surface and keeps the flow attached",
  ["make the upper surface rough with small ridges, since roughness always holds the air to the wing at every angle and speed",
   "cut many small holes through the whole wing, so the air below rises through them and lifts the wing at steeper angles still",
   "make the front edge of the wing sharp as a knife, since a sharp edge always cuts the air cleanly at every angle it meets it"],
  "Frederick Handley Page and Gustav Lachmann independently developed the leading-edge slot in 1918-1919.",
  ["Handley Page", "Lachmann", "slotted wing", "slat"],
  ["leading-edge slot", "delays the stall", "energises the upper-surface flow"])

q("INV-1935-SHIFT-THE-STRAIGHT-LIGHT", I, 1935, 1930,
  "Zernike's phase-contrast microscope: a phase plate shifts the undiffracted light so that transparent specimens become visible.",
  "Phase-contrast_microscopy",
  "Living cells are almost as clear as the water around them, so under the microscope they are nearly invisible unless they are killed and stained. Their parts differ slightly in thickness and in the bending power of their substance, which delays the light passing through them by a small fraction of a wave without dimming it.",
  "How might living cells be made clearly visible without stains?",
  "delay the straight-through light a quarter wave with a ring in the objective, so that delays show as light and dark",
  ["use a far brighter light, which makes every clear object in the field cast a dark shadow of its own however thin and clear it is",
   "use deep red light only, since clear cells absorb red light strongly and so appear dark against the water around them",
   "dry the cells on the glass before looking, since dried cells keep their life and become dark enough to see without stain"],
  "Frits Zernike developed phase-contrast microscopy, described from 1935.",
  ["Zernike", "phase contrast", "phase-contrast"],
  ["phase plate", "phase shift converted to brightness", "imaging transparent specimens"])

q("INV-1937-RELAYS-OBEY-LOGIC", I, 1937, 1935,
  "Shannon's master's thesis: relay and switching circuits can be analysed and designed with Boolean algebra.",
  "A_Symbolic_Analysis_of_Relay_and_Switching_Circuits",
  "Telephone exchanges and calculating machines use thousands of relays, each either open or closed. Their circuits are designed by trial and experience, and there is no method for finding the simplest circuit that does a given job. The algebra of logic of Boole works with statements that are either true or false.",
  "How might such circuits be designed by rule?",
  "write each circuit as an expression in the algebra of logic with contacts in series as 'and' and in parallel as 'or', then simplify it",
  ["treat each relay as a small motor and add up their powers, the simplest circuit being the one that uses the least current in all",
   "write each circuit as an equation of the calculus, since the open and closed states of relays are values of a smooth quantity",
   "build each circuit and test it, since a circuit's behaviour depends on the exact timing of each relay and is found only by trial"],
  "Claude Shannon showed in 1937 that Boolean algebra can be used to analyse and design switching circuits.",
  ["Shannon", "Boolean algebra", "switching algebra"],
  ["Boolean algebra for switching circuits", "series as AND, parallel as OR", "logic circuit design"])
