# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Invention and engineering, batch 11 (v0.5, D30). Written to the v0.5 rules in
../AUTHORING.md. Draft: every item needs author audit and the modern-control screen."""
from common import q

I = "invention_engineering"

q("INV-1893-FUEL-SPRAYED-INTO-AIR", I, 1893, 1885,
  "Maybach's spray-nozzle (float-feed) carburettor: incoming air draws petrol from a jet as a fine mist.",
  "Carburetor",
  "Small petrol engines draw in a mixture of air and petrol vapour. The usual way to make it is to pass the air over the surface of petrol in a closed vessel, but the lighter parts of the petrol go off first, so the mixture grows weaker as the vessel empties and the engine runs badly. A scent spray breaks a liquid into a fine mist with a rush of air.",
  "How might the engine be given a steady mixture?",
  "let the air drawn in rush past a fine jet fed from a small bowl kept full by a float, so the petrol is sprayed into it as mist",
  ["heat the petrol in the closed vessel until it boils, so that the vapour drawn off has the same strength from the first stroke to the last",
   "let the engine draw pure petrol vapour with no air at all, since the air only thins the charge and so weakens every stroke of the piston",
   "pour the liquid petrol straight onto the hot top of the piston, where it burns at once without any need of air"],
  "Wilhelm Maybach patented the float-fed spray-nozzle carburettor in 1893.",
  ["Maybach", "carburettor", "carburetor"],
  ["spray nozzle", "float-fed constant level", "fuel atomised by the air stream"])

q("INV-1914-SPINNING-WHEELS-HOLD-IT-LEVEL", I, 1914, 1910,
  "Sperry's gyroscopic stabiliser (autopilot): gyroscopes sense tilt and servo motors move the control surfaces, demonstrated in 1914.",
  "Autopilot",
  "A flying machine must be kept level by the pilot moving the controls at every gust, which is tiring on long flights. A fast-spinning wheel keeps its axis pointing the same way in space however its frame is turned, and such wheels already steer torpedoes and give the north to ships' compasses.",
  "How might a flying machine be kept level without the pilot?",
  "mount spinning wheels in the machine, and let any tilt away from their steady axis work motors that move the controls back",
  ["fill the wings with a light gas, which lifts each wing equally and so keeps the machine level in every gust that blows",
   "let a magnetic compass needle work the controls, since the needle always lies level and so tilts whenever the machine tilts",
   "let a long streamer of cloth at the tail work the controls, since the streamer always points level with the ground below"],
  "Lawrence Sperry demonstrated a gyroscopic automatic stabiliser for aircraft in 1914.",
  ["Sperry", "autopilot", "gyroscope", "gyroscopic"],
  ["gyroscopic reference", "automatic control of surfaces", "feedback stabilisation"])

q("INV-1915-THICK-METAL-WING-NO-WIRES", I, 1915, 1910,
  "Junkers J 1: the first all-metal aircraft, with thick internally braced (cantilever) wings and no external wires or struts.",
  "Junkers_J_1",
  "Flying machines are built of wood and cloth, their thin wings held by struts and many bracing wires, which cause much of the drag. Tests in the wind channel show that thick, curved wings lift as well as thin ones or better. Iron and steel can now be had in thin, strong sheets.",
  "How might a faster flying machine be built?",
  "build one thick wing of thin metal sheet, strong enough inside to carry its load without any struts or wires outside it",
  ["add a third and a fourth wing above the others, joined by more wires, since each added wing gives the whole machine less drag",
   "make the wings as thin as paper with no frame inside them, since a wing needs no strength at all to lift the machine",
   "coat every wire with thick oil, which lets the air slip past it so that the wires then cause no drag at all in flight"],
  "Hugo Junkers flew the J 1, an all-metal aircraft with thick internally braced wings, in 1915.",
  ["Junkers", "cantilever", "monoplane"],
  ["internally braced wing", "thick wing section", "all-metal construction"])

q("INV-1939-SMALL-SIDEWAYS-ROTOR", I, 1939, 1936,
  "Sikorsky's VS-300: a single main rotor with a small sideways-thrusting tail rotor to counter torque.",
  "Sikorsky_VS-300",
  "A machine lifted by one large rotor turned by an engine in its body has a problem: as the engine turns the rotor one way, the rotor turns the body the other way. A machine with two rotors turning in opposite directions on side arms has now flown well, but it is heavy and complicated.",
  "How might a machine with one lifting rotor be kept from spinning round?",
  "fit a small rotor blowing sideways at the end of a long tail, whose push holds the body straight and can steer it",
  ["let the body spin freely along with the rotor, since the men inside feel the turning hardly at all when it turns at the same rate",
   "make the rotor blades of very light wood, since light blades can be turned round without twisting the body in any way",
   "fit a heavy weight low beneath the body, since a low weight stops the body from turning round in the air"],
  "Igor Sikorsky flew the VS-300 with a single main rotor and an anti-torque tail rotor in 1939.",
  ["Sikorsky", "tail rotor", "helicopter"],
  ["anti-torque tail rotor", "single main rotor", "torque reaction"])

q("INV-1946-STEEL-SNAPS-WHEN-COLD", I, 1946, 1943,
  "Tipper's explanation of the fracture of welded ships: mild steel has a ductile-to-brittle transition at low temperature, and cracks start at stress raisers.",
  "Constance_Tipper",
  "Many welded cargo ships, built quickly, have cracked, and a few have broken in two while lying calm in harbour, mostly in cold winter seas. Steel from the same plates, tested in the usual way in a warm testing room, stretches a good deal before it breaks. The cracks often start at sharp square corners of openings in the deck.",
  "What might explain the sudden breaking?",
  "the steel that is tough when warm turns brittle in the cold, so a crack begun at a sharp corner runs through it",
  ["sea salt slowly eats into the welded joints over months, until they part in any weather, the cold of the sea counting for little",
   "summer sun on the deck softens the steel until it tears like lead, the winter cracks being only the ones found later",
   "the earth's magnetism gathers in the steel of the hull in winter, until it grows strong enough to pull the plates apart"],
  "Constance Tipper showed from 1946 that ship steel becomes brittle below a transition temperature.",
  ["Tipper", "brittle transition", "Liberty"],
  ["ductile-brittle transition", "temperature-dependent toughness", "cracks start at stress concentrations"])
