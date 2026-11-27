# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Invention and engineering, batch 16 (v0.5, D30), with seeded option-length ranks (D33).
Draft: every item needs author audit and the modern-control screen."""
from common import q

I = "invention_engineering"

q("INV-1913-DUCT-RAMS-ITS-OWN-AIR", I, 1913, 1910,
  "Lorin's ramjet: an open duct in which air rammed in by forward speed is compressed, burned with fuel and expelled faster, with no moving parts.",
  "Ramjet",
  "A gas engine must squeeze its charge before burning it, which a piston does in a closed cylinder. Air rushing into the open mouth of a tube carried swiftly forward is slowed and squeezed inside it, the more so the faster the tube moves. Hot gas streaming out of a nozzle pushes back on whatever it leaves.",
  "How might an engine for very fast flight be built with no moving parts?",
  "a pipe facing forward, where the rammed-in charge is burned with fuel and streams from the rear quicker than it entered",
  ["a tube closed at its front end, so that the air pressing ever harder on the closed front as the speed grows pushes the whole machine forward through the air",
   "an open tube that the air passes through unburned, its squeezing alone giving a push forward greater than the drag of the tube",
   "a tube filled with fuel alone, kept free of air, which burns faster in the rush of wind outside it"],
  "René Lorin proposed the ramjet in 1913: air rammed in by forward speed is compressed, heated by burning fuel and expelled faster.",
  ["Lorin", "ramjet", "athodyd", "Leduc"],
  ["ram compression", "jet engine with no moving parts", "combustion in a duct"])

q("INV-1916-CRYSTAL-DRAWN-FROM-THE-MELT", I, 1916, 1913,
  "Czochralski's crystal pulling: a thread drawn slowly and steadily from a metal melt grows as a single crystal.",
  "Czochralski_method",
  "To measure how fast metals crystallise, a fine glass tube is touched to the surface of molten tin held just above its melting point and then drawn slowly upward at a steady rate. A thread of solid metal comes up with it, growing at its foot where it leaves the melt. Single crystals of metals are wanted for study but are hard to grow.",
  "What might the thread prove to be?",
  "a single crystal along its whole length, all its atoms set in one regular order, so that single crystals can be grown at will this way",
  ["a bundle of countless tiny crystals turned every which way, since metal frozen in the open air, as here, sets as many grains",
   "a glass-like metal with no crystals in it at all, since the thread freezes too fast for any crystal to form",
   "a hollow pipe of oxide skin with liquid tin still inside it, which drains out when the thread breaks"],
  "Jan Czochralski discovered in 1916 that single crystals can be grown by slowly pulling a thread from a melt.",
  ["Czochralski", "crystal pulling"],
  ["single crystal pulled from the melt", "steady slow withdrawal", "controlled crystal growth"])

q("INV-1930-SPHERE-MIRROR-AND-THIN-PLATE", I, 1930, 1927,
  "Schmidt's wide-field camera: a spherical mirror with its aperture stop at the centre of curvature and a thin aspheric correcting plate there.",
  "Schmidt_camera",
  "A spherical mirror forms images equally well in every direction about its centre of curvature, but blurs each of them, since its edge brings light to a focus nearer than its middle does. A mirror of parabolic shape brings a star on its axis to a perfect point, but stars away from the axis are smeared, so it covers only a small field of sky.",
  "How might a telescope camera give sharp images over a wide field?",
  "use a spherical mirror with its opening at its centre of curvature, and a thin shaped glass plate there to cure the blur",
  ["use a parabolic mirror of much longer focus, which makes the smearing of the stars away from the axis vanish altogether, however wide the field",
   "use a spherical mirror with a small opening placed right against the mirror's face, which removes both kinds of blur at once",
   "use many small flat mirrors set in a bowl, each sending its own star image to the plate, so that every mirror can stay flat"],
  "Bernhard Schmidt invented the wide-field Schmidt camera in 1930: a spherical mirror with a correcting plate at its centre of curvature.",
  ["Schmidt", "corrector plate", "correcting plate"],
  ["spherical mirror with stop at centre of curvature", "aspheric correcting plate", "wide sharp field"])

q("INV-1933-MOULD-SHAKEN-AS-METAL-FREEZES", I, 1933, 1930,
  "Junghans's oscillating mould for continuous casting: the water-cooled mould moves up and down so that the solidifying shell does not stick.",
  "Continuous_casting",
  "Molten metal is cast into separate moulds, and each ingot must then be reheated and rolled. Attempts to cast metal endlessly, pouring it into an open water-cooled mould and drawing the frozen strand out of its bottom, fail because the thin frozen skin sticks to the mould wall and tears, letting liquid metal break out.",
  "How might the sticking be overcome?",
  "move the water-cooled mould up and down a little as the strand is drawn, freeing the skin from the wall at each stroke",
  ["heat the walls of the mould red hot, so that the metal never freezes against them at all, the strand freezing only after it has left the mould",
   "draw the strand out many times faster, so that the frozen skin is gone from the mould before it has time to stick to the wall",
   "line the mould with thick felt soaked in water, which turns to steam as the metal touches it and so lifts the skin from the wall"],
  "Siegfried Junghans patented the oscillating water-cooled mould for the continuous casting of metals in 1933.",
  ["Junghans", "continuous casting", "oscillating mould", "Rossi"],
  ["oscillating mould", "continuous casting", "preventing the shell from sticking"])
