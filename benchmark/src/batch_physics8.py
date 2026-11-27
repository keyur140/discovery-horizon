# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Physics, batch 8 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md.
Draft: every item needs author audit and the modern-control screen."""
from common import q

P = "physics"

q("PHY-1895-WEAKER-AS-IT-WARMS", P, 1895, 1890,
  "Curie's law: the magnetic susceptibility of paramagnetic substances varies inversely with absolute temperature.",
  "Curie%27s_law",
  "Oxygen gas and many salts of iron are drawn weakly toward a magnet, much less than iron itself. Iron loses its strong magnetism suddenly when heated to a bright red. Careful measurements of how strongly oxygen and other such bodies are drawn can now be made from the cold of melting ice up to several hundred degrees.",
  "How might the pull on such weakly magnetic bodies change with temperature?",
  "it falls steadily as they are warmed, in inverse proportion to the temperature counted from the absolute zero",
  ["it stays exactly the same at every temperature, since weak magnetism belongs to the atoms and heat cannot touch it",
   "it grows steadily as they are warmed, since the heat stirs the particles to answer the magnet",
   "it stays the same until a red heat and then vanishes suddenly, as the strong magnetism of iron does"],
  "Pierre Curie established the inverse-temperature law of paramagnetism in 1895.",
  ["Curie", "Curie's law", "paramagnetism", "susceptibility"],
  ["inverse dependence on absolute temperature", "paramagnetic susceptibility", "Curie's law"])

q("PHY-1906-EACH-ELEMENT-ITS-OWN-RAYS", P, 1906, 1899,
  "Barkla's characteristic X-rays: each element struck by X-rays emits secondary X-rays of a definite penetrating power peculiar to it.",
  "Charles_Glover_Barkla",
  "X-rays falling on a plate of matter cause it to send out secondary X-rays in all directions. With light elements such as carbon, these are much like the rays that struck the plate. With plates of heavier metals, the secondary rays are found to differ from the first rays, and their power to pass through aluminium can be measured.",
  "What might the secondary rays from the heavier metals be like?",
  "each metal sends out rays of its own fixed penetrating power, the same whatever rays strike it, harder for the heavier metals",
  ["each metal sends out rays exactly like those that strike it, only weaker, the metal itself adding nothing at all of its own to them",
   "each metal sends out rays whose hardness depends only on how hard the first rays were, not at all on the metal",
   "each metal sends out only electric particles and no rays, the secondary radiation being only a stream of charge"],
  "Charles Barkla discovered characteristic X-rays of the elements from 1906.",
  ["Barkla", "characteristic X-rays", "K-series", "fluorescent X-rays"],
  ["characteristic X-ray emission", "depends on the element", "harder for heavier elements"])

q("PHY-1915-MAGNETISED-ROD-TWISTS", P, 1915, 1913,
  "The Einstein-de Haas effect: magnetising a suspended iron rod makes it rotate, showing magnetism carries angular momentum.",
  "Einstein%E2%80%93de_Haas_effect",
  "Ampère proposed that magnetism comes from tiny electric currents circulating within the molecules, and electrons are now known to be the moving charges in atoms. A whirling charged particle has both magnetism and the turning motion of a spinning top. An iron rod hangs from a fine thread inside a coil, free to turn about its length.",
  "What might happen when a current is suddenly sent through the coil to magnetise the rod?",
  "it twists a little one way, for setting the tiny circulating charges in order alters their spin and the bar must take up the opposite spin",
  ["the rod hangs quite still, since magnetism and turning motion are unconnected in any piece of iron",
   "the rod swings round on its thread until one end points north, since a magnetised iron rod always lines up with the earth's field",
   "the rod grows warm and sags a little on its thread, since the only work done by magnetising iron is to heat it by the current"],
  "Albert Einstein and Wander de Haas demonstrated in 1915 that magnetising a rod causes it to rotate.",
  ["Einstein", "de Haas", "gyromagnetic"],
  ["magnetism carries angular momentum", "rotation on magnetisation", "gyromagnetic effect"])

q("PHY-1919-CRACKLING-IRON", P, 1919, 1913,
  "The Barkhausen effect: magnetisation of iron proceeds in tiny discrete jumps, heard as clicks in a telephone.",
  "Barkhausen_effect",
  "It has been proposed that iron is made of small regions, each already fully magnetised, pointing in different directions. A coil of wire around an iron rod is joined through valve amplifiers to a telephone receiver, and a magnet is slowly brought near the rod so that the magnetism of the iron rises smoothly.",
  "What might be heard in the telephone?",
  "a rustling of many small clicks, as the iron's magnetism changes in tiny sudden jumps, not smoothly",
  ["perfect silence, since a slowly rising magnetism can make no sound at all in a telephone joined to the coil",
   "one steady hum at a single pitch, set by the length of the iron rod, as a tuning fork rings at its own note",
   "one loud click at the very start only, when the magnet first comes near, and nothing at all after that"],
  "Heinrich Barkhausen discovered the discontinuous magnetisation of iron in 1919.",
  ["Barkhausen"],
  ["discontinuous magnetisation", "domain jumps", "magnetic noise"])

q("PHY-1938-COUNTERS-FAR-APART-FIRE-TOGETHER", P, 1938, 1935,
  "Auger's discovery of extensive air showers: cosmic-ray counters many metres apart fire in coincidence, caused by single primaries of enormous energy.",
  "Air_shower_(physics)",
  "Counters that each click when a charged particle passes through them are set up in a high mountain laboratory. Showers of particles from cosmic rays striking lead are known. When two counters are moved apart, out in the open, they still fire together far more often than chance would allow, even when hundreds of yards apart.",
  "What might cause these distant counters to fire together?",
  "single particles from space of enormous energy, each starting a vast shower that spreads over hundreds of yards before reaching the ground",
  ["chance alone, since so many cosmic particles fall each second that some pairs of distant counters must fire together by pure accident from time to time",
   "electric storms in the mountain air, which send a single spark through all the wiring of the station, setting off every one of the counters at once",
   "slow particles from the rocks of the mountain itself, which rise into the air and fall back over a wide area at once"],
  "Pierre Auger discovered extensive cosmic-ray air showers in 1938.",
  ["Auger", "air shower", "extensive air shower"],
  ["extensive air showers", "very high energy primary cosmic rays", "coincidences over large distances"])

q("PHY-1948-EMPTY-GAP-PULLS-PLATES", P, 1948, 1946,
  "The Casimir effect: two uncharged parallel conducting plates in vacuum attract because of zero-point fluctuations of the field.",
  "Casimir_effect",
  "Quantum theory gives every mode of the electromagnetic field a small least energy even in empty space, the so-called zero-point energy. Between two flat, uncharged, perfectly conducting plates set very close and parallel, only waves that fit between them can exist, while outside the plates all waves can exist.",
  "What might happen to the two plates?",
  "they are drawn together by a small force that grows very fast as the gap narrows, from the zero-point energy of the field",
  ["nothing at all happens, since uncharged plates in empty space feel no force whatever but their own very feeble gravitation",
   "they are pushed apart by a small force, since the waves trapped between them press outward on the inner faces of the plates",
   "they are drawn together only when they are heated, since the force comes from heat radiation passing between the two plates"],
  "Hendrik Casimir predicted the attraction between uncharged plates due to vacuum fluctuations in 1948.",
  ["Casimir", "vacuum fluctuation", "van der Waals"],
  ["vacuum energy force", "attraction between neutral plates", "zero-point fluctuations"])

q("PHY-1962-CURRENT-THROUGH-THE-GAP", P, 1962, 1958,
  "Josephson's prediction: a supercurrent flows without voltage through a thin insulating barrier between superconductors, and a DC voltage gives an AC current.",
  "Josephson_effect",
  "In a superconductor, electrons are bound in pairs that move together in one single quantum state spread over the whole metal. Electrons can pass one at a time through an insulating layer only a few atoms thick by the quantum leaking through barriers. Two superconductors are separated by such a thin layer.",
  "What current might flow across the layer?",
  "a steady current of pairs with no voltage at all, and with a steady voltage, a current alternating at a frequency fixed by it",
  ["no current at all, since pairs are far too large to leak through any barrier, only single electrons ever being able to pass through",
   "a current of single electrons only, obeying the ordinary law of resistance, so that the layer acts just as a simple resistor would",
   "a current that flows only while the metals are warmed above the point at which they stop being superconductors"],
  "Brian Josephson predicted the supercurrent tunnelling effects in 1962.",
  ["Josephson", "tunnel junction", "SQUID"],
  ["Josephson effect", "supercurrent through barrier", "AC effect frequency proportional to voltage"])
