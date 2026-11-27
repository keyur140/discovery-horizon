# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Invention and engineering, batch 18 (v0.5, D30), with seeded option-length ranks (D33).
Draft: every item needs author audit and the modern-control screen."""
from common import q

I = "invention_engineering"

q("INV-1891-TUNED-COILS-WITHOUT-IRON", I, 1891, 1889,
  "Tesla's resonant air-core transformer (Tesla coil): two coupled coils without iron, tuned to the same frequency, give very high voltage at high frequency.",
  "Tesla_coil",
  "A Leyden jar discharged through a coil by a spark sends a current swinging to and fro many thousands of times a second, at a rate set by the jar and the coil, as Hertz's experiments show. Transformers with iron cores waste most of their power in the iron at such rates. A swing, pushed in time with its own natural rate, grows higher with every push.",
  "How might very high voltages swinging at very high rates be produced?",
  "place two coils free of iron near each other, each tuned by a jar to one rate and the outer of far more turns, so energy swings into it and its voltage climbs enormously",
  ["use an iron-cored transformer with a great many more turns on its second coil, its iron, made thick, carrying such rapid swings without loss",
   "join a great many cells of a battery one after another, since their voltages add however fast the current swings",
   "spin a magnet very fast inside a single coil of wire, which alone gives the highest voltages"],
  "Nikola Tesla invented the resonant air-core transformer, the Tesla coil, in 1891.",
  ["Tesla", "Tesla coil", "resonant transformer"],
  ["resonant coupling", "air-core transformer", "high-frequency high voltage"])

q("INV-1908-STEAM-LEAVES-BY-THE-MIDDLE", I, 1908, 1905,
  "Stumpf's uniflow steam engine: steam enters at the cylinder ends and leaves through central exhaust ports uncovered by the piston, cutting condensation losses.",
  "Uniflow_steam_engine",
  "In a steam engine the steam enters and leaves each end of the cylinder through the same valves. The cool, spent steam passing out chills the cylinder walls and valves at that end, so that part of the fresh steam entering next condenses on them and its heat is lost. A long piston can uncover ports in the cylinder's wall as it reaches the end of its stroke.",
  "How might this waste be cut?",
  "admit steam at each end, but let it out by openings at mid-length that the piston bares, so the ends stay hot",
  ["wrap the whole cylinder in a jacket of cold running water, so that the walls stay at one even temperature and the steam then cannot condense on them",
   "let the spent steam out through the same valves but far faster, so that it is gone too soon to chill the walls at all",
   "make the cylinder of thick glass, which takes up hardly any heat from the steam passing through it, hot or cold"],
  "Johann Stumpf developed the uniflow steam engine in 1908.",
  ["Stumpf", "uniflow", "unaflow"],
  ["exhaust through central ports", "steam flows one way only", "less cylinder condensation"])

q("INV-1958-SHIP-FINDS-ITSELF-BY-SATELLITE", I, 1958, 1957,
  "Doppler satellite navigation (Guier, Weiffenbach and McClure): a receiver that knows a satellite's orbit can find its own position from the Doppler curve of one pass, leading to the Transit system.",
  "Transit_(satellite)",
  "The radio signal of the first artificial satellite, heard on the ground, falls in pitch as the satellite passes overhead, the change being fastest at its closest approach. From the curve of pitch against time heard during one pass by a station whose place is known, the satellite's orbit can be worked out. Satellites can be made to send out a steady signal and their orbits announced in advance.",
  "What might this make possible?",
  "a vessel told the path of such a craft in advance can fix its own position at sea from one passage overhead",
  ["nothing beyond the satellite's speed, since the change of pitch depends only on how fast the satellite moves and not at all on where the listener stands",
   "a ship can find its place only when it hears four or more satellites at the very same instant",
   "a ship can find its place from the loudness of the signal alone, louder meaning nearer"],
  "William Guier, George Weiffenbach and Frank McClure showed in 1958 that a known satellite orbit and its Doppler curve fix a receiver's position, leading to Transit navigation.",
  ["Guier", "Weiffenbach", "McClure", "Transit"],
  ["Doppler satellite navigation", "position from one pass", "known orbit inverts the problem"])

q("INV-1961-PLANET-FLINGS-THE-CRAFT", I, 1961, 1958,
  "Minovitch's gravity assist: a spacecraft passing close to a moving planet can gain (or lose) a large amount of speed relative to the sun.",
  "Gravity_assist",
  "A spacecraft coasting past a planet is swung round it by the planet's gravity, leaving it in a new direction at the same speed relative to the planet that it had when it arrived. The planet itself moves along its orbit about the sun at many kilometres a second. Reaching the outer planets directly from the earth needs a very large rocket.",
  "What might the swing do to the craft's speed relative to the sun?",
  "it can raise that speed greatly, taking a little of the planet's motion, so far worlds are reached with a smaller rocket",
  ["it leaves that speed unchanged, since gravity gives back on the way out exactly what it took on the way in, whatever way the planet is moving",
   "it always lowers that speed, since the planet's pull drags the craft back as it leaves",
   "it raises that speed only if the rocket is fired at the closest point"],
  "Michael Minovitch showed in 1961 that a close planetary flyby can greatly change a spacecraft's speed relative to the sun (gravity assist).",
  ["Minovitch", "gravity assist", "slingshot", "flyby"],
  ["gravity assist", "momentum exchange with a moving planet", "speed relative to the sun changes"])

q("INV-1963-TWO-KINDS-IN-SERIES-IDLE", I, 1963, 1961,
  "Wanlass's complementary MOS (CMOS) logic: an n-channel and a p-channel transistor in series with joined gates, so one is always off and almost no standby current flows.",
  "CMOS",
  "Transistors of metal over oxide on silicon come in two kinds: one conducts when its gate is made positive, the other when its gate is made negative. A switching circuit made of one kind with a resistor to the supply draws a steady current whenever its output is held low, so that a large machine built of them grows hot even when idle.",
  "How might such a circuit be made to draw almost no current when idle?",
  "put one transistor of each kind in series between the supply and ground with their gates joined, so in either state one of them is off and no steady current flows",
  ["use a far larger resistor to the supply, which stops all steady current at once while leaving the circuit just as fast as it was before",
   "put two transistors of the same kind in series with their gates joined, so each halves the current of the other",
   "run the circuit at a much higher supply voltage, so that the transistors switch more sharply and waste less power"],
  "Frank Wanlass invented complementary MOS (CMOS) logic in 1963.",
  ["Wanlass", "CMOS", "complementary"],
  ["complementary transistor pair", "near-zero standby current", "low-power logic"])
