# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Invention and engineering, batch 5 (v0.5, D30). Written to the v0.5 rules in
../AUTHORING.md. Draft: every item needs author audit and the modern-control screen."""
from common import q

I = "invention_engineering"

q("INV-1891-CALLER-WORKS-THE-SWITCH", I, 1891, 1880,
  "Strowger's automatic telephone exchange: the caller's electrical pulses step a switch to the wanted line.",
  "Almon_Brown_Strowger",
  "Every telephone call is joined by an operator at a switchboard, who must hear the number, find the line and plug it in. As towns grow, the boards become huge, calls are slow and mistakes are common. Electric magnets can be made to step a toothed wheel round one notch for each pulse of current.",
  "How might calls be joined without any operator?",
  "let the caller send a train of current pulses for each figure of the number, which step a switch at the exchange round to the wanted line",
  ["let the caller speak the number into a phonograph at the exchange, which hears the figures and closes the right contacts by itself",
   "join every telephone in the town by its own wire to every other, so that the caller only turns a handle to choose the line wanted",
   "let one great magnet at the exchange swing all the lines together, so that every telephone in the town rings at once and the wanted one answers"],
  "Almon Strowger patented the automatic step-by-step telephone exchange in 1891.",
  ["Strowger", "dial", "automatic exchange"],
  ["automatic switching", "pulses from the caller", "stepping switch"])

q("INV-1905-WASTE-GAS-PUMPS-AIR", I, 1905, 1899,
  "Büchi's exhaust-driven turbocharger: exhaust gas drives a turbine that drives a compressor to force air into the cylinders.",
  "Turbocharger",
  "An engine that burns oil or spirit in its cylinders can burn no more fuel than the air drawn in will burn, so its power is limited by the air it can take in at each stroke. Its exhaust gases leave the cylinders still hot and under some pressure, and their heat is thrown away. A fan driven fast enough can force air into a vessel under pressure.",
  "How might the engine be made more powerful without making it larger?",
  "let the hot exhaust gases spin a small turbine wheel, which turns a fan on the same shaft to force more air into the cylinders",
  ["let the exhaust gases flow back into the cylinders with the fresh air, since their heat makes the next charge burn twice as strongly",
   "nothing can be done with the exhaust gases, since spent gases have given up all their power and can do no more work",
   "cool the exhaust gases with water and feed the water to the cylinders as steam, which gives far more power than more air could give"],
  "Alfred Büchi patented the exhaust-gas turbocharger in 1905.",
  ["Büchi", "Buchi", "turbocharger", "supercharger"],
  ["exhaust-driven turbine", "compressor forces air into cylinders", "forced induction"])

q("INV-1910-HAMMERED-HOT-INTO-WIRE", I, 1910, 1899,
  "Coolidge's ductile tungsten: pressing, sintering and hot swaging tungsten powder until it can be drawn into lamp filament wire.",
  "William_D._Coolidge",
  "Lamps with filaments of carbon must be run cool, giving a yellow, wasteful light. The metal tungsten melts at a far higher heat than any other metal and would give a whiter light, but it is got only as a powder, and pressed bars of it are so brittle that they snap like glass and cannot be drawn into wire.",
  "How might fine tungsten wire be made for lamps?",
  "press the powder into bars and heat them till they knit together, then hammer them over and over while hot till it can be drawn",
  ["melt the powder in a clay crucible over a coke fire and cast the metal into long thin rods, since cast tungsten can be drawn like copper",
   "mix the powder with lead and draw the soft mixture into wire, since the lead holds the tungsten together and burns out when the lamp is lit",
   "the metal can be used only as powder pasted on a carbon thread, since tungsten is brittle by its very nature and breaks when drawn"],
  "William Coolidge made ductile tungsten wire for lamp filaments in 1910.",
  ["Coolidge", "ductile tungsten", "swaging"],
  ["ductile tungsten", "hot working of sintered metal", "drawn tungsten filament"])

q("INV-1925-LIGHT-CONE-ON-A-COIL", I, 1925, 1913,
  "Rice and Kellogg's moving-coil loudspeaker: a light cone, loosely suspended, driven by a coil in a strong magnetic field.",
  "Loudspeaker",
  "Valve amplifiers can now give strong currents copying speech and music. Telephone earpieces fixed to horns turn them into sound, but the stiff iron plate of the earpiece rings at its own pitches and the low notes are thin and faint. A coil carrying a current is pushed in and out in the field of a strong magnet.",
  "How might the currents be turned into loud, natural sound?",
  "fix a coil to a light paper cone held loosely at its rim, and let the magnet's field push the coil in and out so the cone moves the air",
  ["use a larger stiff iron plate clamped firmly at its edge, which rings at no pitch of its own once it is made large enough to fill a room",
   "pass the currents through a glowing gas in an open tube, whose flame swells and shrinks and gives out every note of music without loss",
   "pass the currents through a thin tight wire, which hums every pitch with equal strength when it is strung tightly enough on its frame"],
  "Chester Rice and Edward Kellogg described the moving-coil cone loudspeaker in 1925.",
  ["Rice", "Kellogg", "loudspeaker", "moving-coil", "moving coil"],
  ["moving-coil drive", "light cone diaphragm", "loose suspension"])

q("INV-1929-WIRE-INSIDE-A-TUBE", I, 1929, 1925,
  "Espenschied and Affel's coaxial cable for carrying many telephone channels at high frequencies.",
  "Coaxial_cable",
  "Many telephone talks can share one line if each is carried on its own high-frequency current. But on ordinary pairs of wire the high frequencies are lost quickly and leak out to disturb neighbouring lines, and outside noise leaks in. A metal tube shuts out electric disturbances from outside it.",
  "How might a line carry many such high-frequency talks at once?",
  "hold a wire at the centre of a metal tube, insulated from it, so the currents run between wire and tube without leaking",
  ["twist two bare iron wires tightly together, since iron carries the highest frequencies better than copper does, without leaking any",
   "string a single bare copper wire high on poles with no return wire, since the high frequencies then return through the air itself",
   "lay the wires in salt water, which keeps the high frequencies from leaking out of them and keeps all the outside noise away"],
  "Lloyd Espenschied and Herman Affel patented the coaxial cable for broadband telephony in 1929.",
  ["coaxial", "Espenschied", "Affel"],
  ["coaxial line", "central conductor inside a shield", "broadband multiplexed telephony"])

q("INV-1938-GLUED-WIRE-READS-STRAIN", I, 1938, 1935,
  "The bonded wire resistance strain gauge (Simmons, Ruge): a fine wire cemented to a surface changes resistance as it stretches.",
  "Strain_gauge",
  "Engineers wish to know how much the parts of bridges, aircraft and machines stretch under load, often in places too small or awkward for mechanical gauges, and while the parts are moving. A metal wire that is stretched becomes longer and thinner, and its electrical resistance rises.",
  "What small device might measure such stretching?",
  "a fine wire cemented flat to the surface and drawn out with it, so that the change in how well it conducts gives the stretch",
  ["a fine wire cemented flat to the surface, whose colour changes visibly with the stretch, so that it can be read at a single glance",
   "a small magnet laid on the surface, whose pull on a steel needle near it grows in strict proportion to the stretch of the part",
   "a drop of mercury sealed on the surface, which glows when the part is stretched and fades as the part relaxes"],
  "Edward Simmons and Arthur Ruge developed the bonded wire resistance strain gauge in 1938.",
  ["strain gauge", "Simmons", "Ruge"],
  ["bonded resistance wire", "resistance changes with strain", "electrical measurement of stretch"])

q("INV-1948-PETROL-FLOAT-FOR-THE-DEEP", I, 1948, 1946,
  "Piccard's bathyscaphe: a pressure sphere beneath a float filled with petrol, with droppable iron ballast.",
  "Bathyscaphe",
  "Divers in a steel ball lowered on a cable have reached about half a mile down, but a longer cable would break under its own weight, and the ball cannot move about. A free-floating craft must be able to sink and rise again on its own. Petrol is lighter than water and is squeezed very little by great pressure.",
  "How might men reach the deepest parts of the ocean?",
  "hang a small thick steel sphere beneath a large float filled with petrol, sinking with iron ballast and dropping it to rise",
  ["hang a large thin glass sphere beneath a float filled with air, which keeps its round shape however deep in the sea it is taken",
   "lower an open diving bell on a much longer steel cable, since a cable can never break under its own weight in deep sea water",
   "fill the steel sphere itself with petrol and seat the men inside, since petrol shields them from the pressure"],
  "Auguste Piccard first tested his petrol-float bathyscaphe FNRS-2 in 1948.",
  ["bathyscaphe", "Piccard", "Trieste"],
  ["petrol-filled float", "pressure sphere", "droppable ballast"])
