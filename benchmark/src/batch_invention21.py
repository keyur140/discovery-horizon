# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Invention and engineering, batch 21 (v0.5, D30), with seeded option-length ranks (D33).
Draft: every item needs author audit and the modern-control screen."""
from common import q

I = "invention_engineering"

q("INV-1900-STEEL-HEATED-NEAR-MELTING", I, 1900, 1896,
  "Taylor and White's high-speed steel treatment: tungsten-chromium tool steel quenched from near its melting point keeps its hardness when red hot, allowing much faster cutting.",
  "High-speed_steel",
  "Tool steels are hardened by heating them to a cherry red and quenching them, and heating them much hotter is known to spoil them. Steels holding tungsten keep some of their hardness when they grow hot in cutting. In tests on a steel holding tungsten and chromium, tools were heated far above the usual hardening heat, nearly to melting, before being cooled.",
  "What might such tools be found to do?",
  "cut metal two or three times faster than the best tools before, staying hard even while running red hot at the edge",
  ["crumble at the first cut, the steel being burnt by the great heat, as every tool steel heated so far above a cherry red is burnt",
   "cut just as the same steel did when hardened in the usual way, since the extra heat leaves it as it was",
   "turn as soft as wrought iron, the extra heat having drawn out the hardness of the steel"],
  "Frederick Taylor and Maunsel White showed high-speed steel at the Paris Exposition in 1900.",
  ["Taylor", "White", "high-speed steel", "Taylor-White"],
  ["quenching from near melting point", "red hardness", "faster machining"])

q("INV-1905-PUMP-AND-TURBINE-IN-ONE-CASE", I, 1905, 1901,
  "Föttinger's hydrodynamic transformer (torque converter/fluid coupling): a pump wheel and turbine wheel in one oil-filled casing, with guide vanes, transmit and change torque.",
  "Hermann_F%C3%B6ttinger",
  "Steam turbines work well only when spinning very fast, but a ship's screw works well only when turning slowly. Toothed gearing for such great power wears quickly and is noisy, and a pump driving water through pipes to a water turbine wastes much power in the pipes. A pump wheel throws liquid outward, and liquid flowing through a turbine wheel turns it.",
  "How might the power be passed to the screw at a lower speed?",
  "two bladed wheels facing each other in one closed case of oil, one on each shaft, the oil flung by the first driving the second",
  ["join the turbine to the screw by a long shaft of spring steel, which twists, and lets the screw turn more slowly",
   "drive the screw by a belt of leather running on two wheels of very different size, as in a mill",
   "fit the screw directly to the turbine shaft and make the screw blades very small"],
  "Hermann Föttinger patented the hydrodynamic transmission, ancestor of the fluid coupling and torque converter, in 1905.",
  ["Föttinger", "Fottinger", "torque converter", "fluid coupling", "hydrodynamic transmission"],
  ["pump and turbine wheels in one casing", "liquid transmits torque", "speed and torque conversion"])

q("INV-1923-HARD-GRAINS-BOUND-BY-COBALT", I, 1923, 1920,
  "Schröter's cemented carbide: tungsten carbide powder sintered with a few per cent cobalt binder gives tough, very hard cutting tools (Widia).",
  "Cemented_carbide",
  "Tungsten carbide is nearly as hard as diamond, but pieces cast from the melt are so brittle that they shatter at the first blow, and they are useless as tools. Drawing dies for lamp wire are needed that wear far less than steel. Melted cobalt wets tungsten carbide well and runs into the fine spaces between its grains.",
  "How might a tough cutting tool be made from it?",
  "press fine carbide powder mixed with a little cobalt into shape and heat it until the cobalt melts and binds the hard grains into one solid",
  ["cast the carbide from the melt into the shape of the tool and cool it very slowly, which makes any brittle cast tough",
   "rub a thin film of the carbide onto a steel tool, which then cuts as well as a solid carbide one",
   "mix the carbide powder with glue and dry it in the shape of the tool"],
  "Karl Schröter patented cemented tungsten carbide with a cobalt binder in 1923.",
  ["cemented carbide", "Schröter", "Schroter", "Widia", "hard metal"],
  ["hard grains in a tough metal binder", "sintering with cobalt", "cutting tools"])

q("INV-1928-SAMPLES-NEEDED-PER-SECOND", I, 1928, 1924,
  "Nyquist's result that a signal confined to a band of width W can be carried by 2W independent values per second (the Nyquist rate).",
  "Nyquist_rate",
  "Telegraph signals are sent as a train of separate pulses along a line that passes only a limited band of frequencies, up to some highest one. Engineers wish to know how many separate pulses per second such a line can carry so that each can still be told apart at the far end, and how often a smoothly varying signal must be measured to be recovered whole.",
  "What might the greatest number of separate values per second be?",
  "twice the highest frequency that the line passes, so a band of a thousand cycles carries two thousand separate values each second",
  ["the highest frequency the line passes, so a band of a thousand cycles carries a thousand separate values each second",
   "as many as are wished, since a line limited in band can carry pulses of any shortness",
   "half the highest frequency, since each value needs two full waves to be told apart"],
  "Harry Nyquist showed in 1928 that a channel of bandwidth W can carry 2W independent pulses per second.",
  ["Nyquist", "Nyquist rate", "sampling", "Shannon"],
  ["twice the bandwidth", "independent values per second", "band-limited signal"])

q("INV-1942-RADIO-IN-THE-SHELL", I, 1942, 1939,
  "The radio proximity fuze (VT fuze): a tiny rugged radio transmitter-receiver in the shell senses the reflection from the target and detonates the shell nearby.",
  "Proximity_fuze",
  "Anti-aircraft shells burst after a time set before firing, and very few burst close enough to an aircraft to harm it. Radio waves are reflected by aircraft, and the reflection grows stronger as the distance shrinks. Small radio valves can now be built to survive the shock of being fired from a gun.",
  "How might shells be made to burst close beside the aircraft?",
  "put a tiny sender and receiver in the nose of each shell, whose echo from the target swells as it nears and sets off the charge",
  ["set the timer of each shell far more finely, so that every shell bursts right at the aircraft's height",
   "fill each shell with a far larger charge, so that a burst anywhere near reaches the aircraft",
   "fit each shell with a magnet that steers it toward the steel of the aircraft"],
  "The radio proximity fuze was developed in 1940-42, chiefly at the Applied Physics Laboratory, and used from 1943.",
  ["proximity fuze", "VT fuze", "variable time fuze", "Tuve"],
  ["radio proximity detection", "reflection from the target", "rugged miniature valves"])

q("INV-1943-BEAM-ALONG-A-WIRE-HELIX", I, 1943, 1940,
  "Kompfner's travelling-wave tube: an electron beam inside a wire helix that slows the wave to the beam's speed gives broadband microwave amplification.",
  "Traveling-wave_tube",
  "Amplifiers for very short radio waves work with tuned metal cavities, so each amplifies only a narrow band. A wave sent along a wire wound into a long helix moves along the helix at only a small fraction of the speed of light, whatever its frequency. A beam of electrons can easily be made to move at such a speed, and electrons give up energy to a wave moving with them.",
  "How might a broad-band amplifier be made?",
  "send the beam of electrons down the inside of the helix, so the slowed wave and the electrons move together, the wave growing as it draws energy from the beam",
  ["wind the helix around a long cavity tuned to a single frequency, so the cavity rings, and the helix carries the ringing away",
   "fire the beam across the helix from side to side, so each electron meets the wave just once",
   "send the wave along a straight wire beside the beam, at the speed of light"],
  "Rudolf Kompfner invented the travelling-wave tube in 1943.",
  ["Kompfner", "travelling-wave tube", "traveling-wave tube", "TWT"],
  ["slow-wave helix", "beam and wave in step", "broadband amplification"])

q("INV-1957-THREE-CORNERED-ROTOR", I, 1957, 1954,
  "Wankel's rotary engine: a three-sided rotor turning eccentrically in an epitrochoid housing forms three chambers that perform the four-stroke cycle.",
  "Wankel_engine",
  "A piston engine draws in, squeezes, burns and expels its charge in a chamber that grows and shrinks, but its pistons must stop and reverse twice each turn, which shakes it and limits its speed. A shaped rotor turning off-centre inside a shaped housing can form closed spaces between them that grow and shrink as it turns.",
  "How might the four strokes be had with parts that only turn?",
  "a three-sided rotor running off its centre in a casing like a fat figure eight, its three faces making spaces that open and close in turn",
  ["a round rotor turning on its own centre within a round housing, the sealed spaces between them growing and shrinking as it turns, without any shaking at all",
   "two meshing toothed wheels as in a gear pump, the burning gas pushing their teeth round",
   "a fan blowing the charge into a pipe, where it burns and blows out"],
  "Felix Wankel ran his first rotary engine in 1957.",
  ["Wankel", "rotary engine", "epitrochoid"],
  ["eccentric triangular rotor", "epitrochoid housing", "chambers varying in volume"])

q("INV-1962-SHUTTER-INSIDE-THE-RUBY-MASER", I, 1962, 1960,
  "Q-switching (Hellwarth, demonstrated with McClung 1962): a fast Kerr-cell shutter in the laser cavity lets energy build up, then releases it as a single giant pulse.",
  "Q-switching",
  "The optical maser of ruby gives its light in a train of irregular spikes over half a thousandth of a second, as the stored energy is let out almost as fast as the flash lamp builds it up. The ruby can store much more energy in its excited atoms if light is kept from bouncing between its two mirrors. Electrical shutters of a special cell can open in a hundred millionth of a second.",
  "How might it be made to give a single, enormously strong pulse?",
  "put such a shutter between the ruby and one mirror, shut while the lamp fills the ruby, then open it suddenly so the stored energy leaves at once",
  ["flash the lamp far more brightly and briefly, so that the ruby gives out all of its spikes at once, joined into a single great pulse of the same strength",
   "cool the ruby greatly, so that its light comes out steadily instead of in spikes",
   "use mirrors that let more light out, so it leaves before spiking"],
  "Robert Hellwarth proposed Q-switching in 1961 and demonstrated it with Fred McClung in 1962.",
  ["Q-switch", "Q-switching", "Hellwarth", "McClung", "giant pulse"],
  ["shutter inside the cavity", "energy stored then released", "giant pulse"])
