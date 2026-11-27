# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Invention and engineering, batch 9 (v0.5, D30). Written to the v0.5 rules in
../AUTHORING.md. Draft: every item needs author audit and the modern-control screen."""
from common import q

I = "invention_engineering"

q("INV-1897-BEAM-WRITES-ON-A-SCREEN", I, 1897, 1896,
  "Braun's cathode-ray tube oscilloscope: a cathode-ray beam deflected by a coil traces rapidly varying currents on a fluorescent screen.",
  "Cathode-ray_tube",
  "Alternating currents and the currents of electric waves change too fast for any galvanometer to follow, since the needle and mirror are too heavy. Cathode rays in a glass tube are bent by a magnet and make glass or certain powders glow where they strike. They have almost no weight.",
  "How might a very rapidly changing current be made visible?",
  "pass a narrow beam of cathode rays through the field of a coil carrying the current, so its glowing spot on a screen traces each change",
  ["use a galvanometer with a much lighter needle and mirror, since a light enough needle follows changes of a million times a second or more",
   "pass the current through a thin wire, whose glow brightens and dims at once with each change, so the eye can follow it",
   "pass the current through a vessel of water, whose bubbles of gas form and vanish in step with each change of the current"],
  "Karl Ferdinand Braun built the cathode-ray tube oscilloscope in 1897.",
  ["Braun", "oscilloscope", "cathode-ray tube", "CRT"],
  ["deflected electron beam", "fluorescent screen", "display of fast waveforms"])

q("INV-1910-START-AND-STOP-PULSES", I, 1910, 1905,
  "Start-stop synchronisation in teleprinters (Morkrum, Krum): each character is framed by start and stop signals, so the receiver resynchronises every character.",
  "Teleprinter",
  "Printing telegraphs send each letter as a code of five on-or-off signals, but the sending and receiving machines must run exactly in step, and their motors drift apart over minutes, garbling the message. Keeping them in step needs costly governors and skilled attendants.",
  "How might two printing telegraphs keep in step simply?",
  "begin each letter with a start signal that sets the receiver's distributor going and end it with a stop, so it falls into step afresh every letter",
  ["fit both machines with heavy flywheels, since a heavy enough wheel keeps two motors in step for many hours without any correction at all",
   "send all five signals of a letter at once on five separate wires, since five wires need no machines to run in step with one another",
   "send each letter twice in a row, since the receiver can always tell which copy came through when its motor had drifted out of step"],
  "Charles and Howard Krum's start-stop teleprinter system was developed from 1908-1910.",
  ["Krum", "Morkrum", "teletype", "start-stop", "asynchronous"],
  ["start-stop synchronisation", "start and stop bits", "asynchronous serial transmission"])

q("INV-1913-BLADES-TURN-WHILE-RUNNING", I, 1913, 1910,
  "The Kaplan turbine: a propeller-type water turbine with adjustable runner blades, efficient at low heads and varying flows.",
  "Kaplan_turbine",
  "On wide rivers with only a small fall of water, ordinary water turbines must be very large and turn too slowly for generators. A propeller-like wheel turns fast in such a flow, but with fixed blades it works well only at one rate of flow, and the flow of a river changes from season to season.",
  "How might a turbine work well at low falls and every rate of flow?",
  "use a propeller-like wheel whose blades can be turned on their axes while it runs, set to suit each rate of flow",
  ["use a large wheel with buckets at its rim, turned by the weight of the water filling them, which suits any low fall",
   "use a propeller-like wheel with many more fixed blades, since more blades always work equally well at every rate of flow",
   "use a propeller-like wheel turned the opposite way, since a wheel driven backward by the water runs faster"],
  "Viktor Kaplan developed the adjustable-blade propeller turbine in 1913.",
  ["Kaplan", "Kaplan turbine"],
  ["adjustable runner blades", "propeller turbine", "efficiency at low head"])

q("INV-1952-MACHINE-WRITES-ITS-OWN-ORDERS", I, 1952, 1950,
  "Hopper's A-0 compiler: a program that translates higher-level notation into machine code.",
  "Grace_Hopper",
  "Electronic calculating machines follow long lists of orders written as numbers, and writing them by hand is slow and full of errors. Many parts of these lists, such as the steps for finding a square root, recur in problem after problem and are kept on tape. The machine can treat its own orders as numbers and change them.",
  "How might the writing of orders be made easier?",
  "let the machine itself translate a shorter notation suited to the task into its own orders, joining in stored pieces as needed",
  ["leave the work to clerks, since a machine can only obey orders and is unable to write or arrange its own from any notation",
   "wire each machine for one problem only, so that orders need be written only once, when the machine is built for that one problem alone",
   "write the orders in ordinary English sentences, which the machine reads and understands as a clerk would, without any rules"],
  "Grace Hopper wrote the A-0 compiler in 1952.",
  ["Hopper", "compiler", "A-0", "FORTRAN"],
  ["compiler", "automatic translation into machine code", "subroutine library"])

q("INV-1959-FIELD-THROUGH-THE-OXIDE", I, 1959, 1955,
  "Atalla and Kahng's metal-oxide-semiconductor field-effect transistor (MOSFET).",
  "MOSFET",
  "It has long been proposed that a metal plate held close to a semiconductor could control the current in it by the electric field alone, but such devices failed because charges trapped at the surface of the semiconductor blocked the field. A thin layer of oxide grown on silicon by heating it in oxygen has been found to remove most of these surface charges.",
  "What might a metal plate laid on such an oxide layer do?",
  "control the current in the silicon beneath by its voltage alone, drawing almost no current itself, giving a new kind of amplifier",
  ["do nothing to the current, since the oxide is an insulator and no electric field can pass through any insulator",
   "carry the whole current itself through the oxide, which conducts when heated, so the silicon carries none at all",
   "only store charge like a condenser, since a plate laid on an insulator can never change the current that flows in the silicon beneath it"],
  "Mohamed Atalla and Dawon Kahng made the first MOSFET in 1959.",
  ["MOSFET", "Atalla", "Kahng", "field-effect transistor", "MOS"],
  ["field-effect transistor", "gate oxide", "voltage-controlled current"])

q("INV-1964-MESSAGE-IN-SMALL-BLOCKS", I, 1964, 1960,
  "Baran's distributed adaptive message-block switching (packet switching).",
  "Packet_switching",
  "Telephone and telegraph networks join their lines through a few large central exchanges, so that destroying a few of them would cut off most of the country. Messages now pass between computers as digital signals, and a small computer at each junction could store a message briefly and choose where to send it next.",
  "How might a network be made to survive the loss of many of its links?",
  "join many junctions in a mesh, split each message into small blocks sent by any free route, and rejoin them at the end",
  ["build one central exchange of great strength deep underground, through which every message passes, since one strong exchange is safest",
   "give every pair of users its own private line, laid separately, since separate lines cannot be cut off by damage to any other line",
   "send each whole message by radio to every junction at once, since a message that reaches all junctions needs no route at all"],
  "Paul Baran described distributed message-block (packet) switching in 1964.",
  ["Baran", "packet switching", "packet", "ARPANET"],
  ["packet switching", "distributed mesh network", "adaptive routing"])
