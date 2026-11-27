# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Invention and engineering, batch 22 (v0.5, D30), with seeded option-length ranks (D33).
Draft: every item needs author audit and the modern-control screen."""
from common import q

I = "invention_engineering"

q("INV-1897-ONE-DRIVER-FOR-EVERY-MOTOR", I, 1897, 1894,
  "Sprague's multiple-unit train control: motors on every car worked together through relays from a light control line, from either end of the train.",
  "Multiple_unit_train_control",
  "Electric trains are hauled by a single heavy motor car, whose pull limits how fast a long train can start and climb. Motors could be fitted under every car, but the heavy currents for each must be switched by its own driver. A small current in a light wire can work a relay that switches a heavy current.",
  "How might all the motors of a long train be worked by one driver?",
  "lay a thin control wire along the train, so a switch in any cab works relays that set every car's motors alike",
  ["join the motors of all the cars to one great switch in the front car by heavy cables, so the whole current for the train passes through that switch",
   "let each car's motor start of itself whenever the car ahead pulls on its coupling, so that the heavy current of each car is switched by the pull alone",
   "fit only the front car with motors, but make them many times larger"],
  "Frank Sprague demonstrated multiple-unit train control in 1897.",
  ["Sprague", "multiple-unit", "multiple unit"],
  ["distributed traction", "relay control from one cab", "train line"])

q("INV-1897-SCREWS-TURN-IN-HOLLOWS", I, 1897, 1895,
  "Parsons's discovery of propeller cavitation on Turbinia and its cure: several slower screws on three shafts with larger blade area.",
  "Turbinia",
  "The first boat driven by a steam turbine, with a single small screw turning more than two thousand times a minute, made far less speed than was reckoned, its screw seeming to churn the water. Watched in a test trough, a model screw turning fast is seen to make hollow spaces of vapour behind its blades, where the pressure falls very low.",
  "How might the boat be made fast?",
  "fit several screws on three shafts, each turning slower with more blade area so the pressure on the blades stays higher",
  ["make the one screw turn faster still, so that its blades pass through the water before the hollow spaces of vapour have time to form behind them",
   "make the screw blades far thinner and sharper, so that they cut cleanly through the water and leave the hollows behind them too small to matter",
   "set the screw at the bow, so that it pulls the boat along instead of pushing"],
  "Charles Parsons identified propeller cavitation on Turbinia and cured it with three shafts of propellers; she reached 34 knots in 1897.",
  ["Parsons", "Turbinia", "cavitation"],
  ["cavitation", "lower blade loading", "several propellers on three shafts"])

q("INV-1898-BOAT-STEERED-BY-WAVES", I, 1898, 1895,
  "Tesla's radio-controlled boat (teleautomaton): bursts of radio waves received by a coherer step a switch that sets rudder and motor.",
  "Nikola_Tesla",
  "Torpedoes and small boats are steered from the shore by wires trailing behind them, which tangle and limit their range. Electric waves from a spark can make a receiver of loose filings close a relay for each burst. A switch can be made to step round one place each time a relay closes.",
  "How might a boat be steered from far off without any wires?",
  "send coded spark signals which, once picked up aboard the craft, move the rudder and motor one setting at a time as the operator ashore wishes",
  ["turn a great magnet on the shore this way and that, its pull, reaching across the water, swinging the boat's iron rudder after it",
   "let the boat ride a steady beam of the waves, which pushes it along as wind pushes a sail",
   "fill the boat with clockwork that steers it along a path set before it leaves"],
  "Nikola Tesla demonstrated a radio-controlled boat in 1898.",
  ["Tesla", "teleautomaton", "radio control", "remote control"],
  ["radio remote control", "coded pulses", "stepping switch"])

q("INV-1962-LIGHT-FROM-POLISHED-JUNCTION", I, 1962, 1960,
  "Hall's semiconductor injection laser: a GaAs p-n junction with polished parallel faces, driven by strong current pulses, gives coherent light.",
  "Laser_diode",
  "A junction in a crystal of gallium arsenide carrying a forward current gives out infrared light strongly, nearly every electron that crosses it giving one quantum. The optical maser needs a medium in which more atoms are excited than not, lying between two parallel mirrors. Crystals of gallium arsenide can be cleaved or polished to flat faces.",
  "How might such a junction be made into an optical maser?",
  "cleave the chip so that two of its ends are smooth and exactly facing, then pass heavy bursts of drive through the junction",
  ["cool the bare crystal down to near absolute zero in liquid helium, since cold alone is enough to make the light of a junction run in step",
   "drive the junction with a very weak and steady current, so that its light comes out in a single pure colour like that of a maser",
   "paint the whole crystal black except one small hole, so the light leaves as a beam"],
  "Robert Hall and colleagues at General Electric demonstrated the semiconductor laser in 1962.",
  ["Hall", "laser diode", "semiconductor laser", "injection laser"],
  ["population inversion at a junction", "cleaved-facet cavity", "high current density"])

q("INV-1964-CHARRED-WHILE-STRETCHED", I, 1964, 1961,
  "Watt, Johnson and Phillips's high-strength carbon fibre: polyacrylonitrile fibres oxidised under tension and then carbonised give highly oriented, stiff, strong fibres.",
  "Carbon_fibers",
  "Carbon fibres made by charring rayon thread are weak and of little use. Crystals of graphite are extremely stiff and strong along their layers. Threads of polyacrylonitrile, a kind of acrylic, char in hot air without melting, and keep their shape as they turn black.",
  "How might very stiff and strong carbon fibres be made?",
  "keep acrylic yarn pulled taut while it blackens, then bake it much hotter so the carbon sheets lie along it",
  ["char rayon thread far more slowly than before, over several weeks, so that the carbon has time to set into one perfect crystal along the whole length",
   "press powdered graphite through fine holes with a glue, then bake the glue away to leave threads of pure carbon",
   "melt carbon in an electric arc and draw it out into threads, as glass is drawn"],
  "William Watt, Leslie Phillips and William Johnson at the Royal Aircraft Establishment developed high-strength PAN carbon fibre from 1963-64.",
  ["carbon fibre", "carbon fiber", "Watt", "Phillips", "Johnson", "PAN"],
  ["stretching during oxidation", "aligned graphite planes", "polyacrylonitrile precursor"])
