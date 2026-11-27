# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Invention and engineering, batch 7 (v0.5, D30). Written to the v0.5 rules in
../AUTHORING.md. Draft: every item needs author audit and the modern-control screen."""
from common import q

I = "invention_engineering"

q("INV-1906-ALLOY-HARDENS-ON-THE-SHELF", I, 1906, 1899,
  "Wilm's discovery of age hardening in an aluminium-copper-magnesium alloy (later Duralumin).",
  "Duralumin",
  "Aluminium is light but soft, and attempts to harden it as steel is hardened, by heating and plunging into water, have failed. A metallurgist heated an alloy of aluminium with a few parts of copper and a little magnesium, quenched it in water, and found it no harder. He tested the same pieces again a few days later.",
  "What might he have found?",
  "the pieces had grown much harder and stronger by themselves at room temperature, without further treatment",
  ["the pieces had grown softer by themselves, since quenching leaves aluminium in a state that slowly relaxes at room temperature",
   "the pieces were unchanged in every way, since an alloy cannot alter at room temperature once it has cooled to it",
   "the pieces had cracked and crumbled to powder, since magnesium in aluminium slowly rots it when kept in the open air"],
  "Alfred Wilm discovered age hardening of aluminium alloys in 1906.",
  ["Wilm", "Duralumin", "age hardening", "precipitation hardening"],
  ["age hardening", "strength rises at room temperature after quenching", "aluminium-copper alloy"])

q("INV-1922-RUDDER-BY-ERROR-AND-RATE", I, 1922, 1913,
  "Minorsky's three-term (PID) controller for automatic ship steering.",
  "Proportional%E2%80%93integral%E2%80%93derivative_controller",
  "An automatic steering gear moves a ship's rudder when the gyro compass shows the ship off its course. If the rudder is put hard over whenever the ship is off course, the ship swings past the course and back again. A steady wind or current pushes the ship slightly off course all the time.",
  "How should the rudder be set to hold the course steadily?",
  "in proportion to how far the ship is off course plus how fast it is swinging plus how long it has been off course",
  ["always hard over to one side or the other, since full rudder brings the ship back fastest",
   "only in proportion to how far off course, since the rate of swing and time off course add little",
   "at random small amounts, since the sea moves the ship at random and only random helm matches it"],
  "Nicolas Minorsky analysed three-term (proportional-integral-derivative) automatic ship steering in 1922.",
  ["Minorsky", "PID", "proportional-integral-derivative"],
  ["proportional, derivative and integral terms", "feedback control", "eliminates steady error"])

q("INV-1923-WIND-SPUN-ROTOR", I, 1923, 1919,
  "De la Cierva's autogiro: an unpowered rotor turned by the air flowing through it, with flapping hinges to balance lift.",
  "Autogyro",
  "Aeroplanes fall when they fly too slowly, since their wings lose lift. A windmill turns of itself when air flows through it. Rotating wings tried so far have rolled the machine over, because the blade moving forward meets the air faster than the blade moving back and lifts more.",
  "How might a machine fly safely at very low speeds?",
  "use a large rotor that is not driven by the engine but spun by the air flowing up through it, its blades hinged so they can rise and fall",
  ["use a large rotor driven by the engine at great speed, its blades fixed rigidly, since only a rotor driven by an engine can lift any machine",
   "use very small wings that flap like a bird's, worked by the engine, since flapping gives lift at any speed at all, even when standing still",
   "use a gas bag above ordinary wings, since gas alone keeps a heavy machine up at low speed without any loss of control"],
  "Juan de la Cierva flew his autogiro with an unpowered rotor and flapping hinges in 1923.",
  ["Cierva", "autogiro", "autogyro", "flapping hinge"],
  ["autorotation", "unpowered rotor", "flapping hinges balance lift"])
