# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Invention and engineering, batch 23 (v0.5, D30), with seeded option-length ranks (D33).
Draft: every item needs author audit and the modern-control screen."""
from common import q

I = "invention_engineering"

q("INV-1888-NOZZLE-WIDENS-AFTER-THE-THROAT", I, 1888, 1884,
  "De Laval's convergent-divergent nozzle: widening the nozzle after its throat lets steam expand further and reach supersonic speed, driving a single high-speed impulse wheel.",
  "Rocket_engine_nozzle",
  "Steam rushing from a boiler through a nozzle that narrows to its mouth reaches, at the narrowest point, a speed no greater than that of sound in the steam, however high the boiler pressure is raised; the rest of the pressure is wasted in eddies outside. A single wheel driven by a jet of steam works best when the jet is very fast.",
  "How might the jet be made to go faster than sound?",
  "let the nozzle widen again after its narrowest point, so the steam goes on expanding and gathering speed",
  ["raise the boiler pressure far higher, which drives the steam through the narrowing nozzle faster than sound before it ever reaches the mouth",
   "make the nozzle narrow still further to a far finer mouth, since a finer jet of steam always moves faster than a broad one",
   "heat the nozzle red hot, so that the steam leaving it is lighter"],
  "Gustaf de Laval developed the convergent-divergent nozzle for his steam turbine in 1888.",
  ["de Laval", "Laval nozzle", "convergent-divergent"],
  ["converging-diverging nozzle", "supersonic expansion", "choked flow at the throat"])

q("INV-1960-ATOMS-BOUNCE-IN-A-COATED-BULB", I, 1960, 1957,
  "Goldenberg, Kleppner and Ramsey's atomic hydrogen maser: hydrogen atoms in the upper hyperfine state stored in a Teflon-coated bulb inside a tuned cavity oscillate for about a second, giving an extremely stable frequency.",
  "Hydrogen_maser",
  "Clocks steered by atoms are limited by how long each atom can be watched, since a longer watch gives a sharper line. Atoms in a beam pass through the apparatus in about a thousandth of a second. Hydrogen atoms can be sorted by a magnet so that only those in the upper of two close energy levels go on, and some waxy plastics, such as the new Teflon, barely disturb atoms that strike them.",
  "How might a far sharper line be had from hydrogen?",
  "let the sorted atoms into a plastic-lined bulb inside a tuned cavity, where each bounces about for a second and all give out their waves in step as a maser",
  ["send the atoms through a far longer beam tube, a hundred metres long, so that each one is watched for a hundredth of a second",
   "heat the hydrogen far hotter in the source, so that its atoms move faster through the beam and give a sharper line",
   "cool the hydrogen to a liquid, so its atoms stay still to be watched"],
  "Daniel Kleppner, Norman Ramsey and H. Mark Goldenberg built the atomic hydrogen maser in 1960.",
  ["hydrogen maser", "Ramsey", "Kleppner", "Goldenberg"],
  ["storage bulb with wall coating", "long interaction time", "maser oscillation"])

q("INV-1963-TWO-BEAMS-ROUND-A-TURNING-RING", I, 1963, 1960,
  "Macek and Davis's ring laser gyroscope: counter-propagating laser beams in a closed ring split in frequency when the ring rotates, and the beat frequency measures the rotation rate.",
  "Ring_laser_gyroscope",
  "Light sent both ways round a closed path shows a small shift of its fringes when the path is turned, but the shift is far too small for steering ships and aircraft. In an optical maser, the light must fit a whole number of waves into the path between its mirrors, so its frequency is set by the length of the path. A gas maser can be built with mirrors forming a closed square, so that light runs round it both ways.",
  "How might rotation be measured far more finely?",
  "count the beats between the two beams, whose frequencies part as the ring turns",
  ["look for a shift in the brightness of the beam, which grows steadily dimmer the faster that the whole ring is turned about its centre",
   "measure how long the light takes to go once round the ring, since the time grows with every turn",
   "use a single beam going one way round, since two beams running in opposite directions would cancel each other out"],
  "Warren Macek and Daniel Davis demonstrated the ring laser gyroscope in 1963.",
  ["ring laser", "laser gyroscope", "Macek", "Sagnac"],
  ["counter-propagating beams", "frequency splitting with rotation", "beat frequency"])

q("INV-1964-RING-OF-TWO-WEAK-LINKS", I, 1964, 1962,
  "The DC SQUID (Jaklevic, Lambe, Silver, Mercereau): two Josephson junctions in a superconducting loop give a critical current that oscillates with the enclosed flux, period one flux quantum.",
  "SQUID",
  "A current can flow without any voltage through a thin barrier between two superconductors, up to a largest value set by the phase of the superconducting electrons on the two sides. Magnetic flux through a closed superconducting ring shifts that phase round the ring, and flux in such a ring comes in fixed units of about two millionths of a millionth of a weber.",
  "What might a ring holding two such barriers be used for?",
  "measuring tiny magnetic fields, since its largest current rises and falls each time the flux grows by one unit",
  ["storing electric charge for long periods, since a ring with two barriers holds the current round it far longer than a ring with one",
   "making steady high voltages, since each barrier adds its own",
   "making very strong magnetic fields for laboratory magnets"],
  "Robert Jaklevic, John Lambe, Arnold Silver and James Mercereau built the first SQUID in 1964.",
  ["SQUID", "Jaklevic", "Mercereau", "quantum interference"],
  ["superconducting quantum interference", "oscillation with flux quantum", "ultra-sensitive magnetometer"])
