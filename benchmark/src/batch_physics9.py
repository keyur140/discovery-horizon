# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Physics, batch 9 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md.
Draft: every item needs author audit and the modern-control screen."""
from common import q

P = "physics"

q("PHY-1911-STAGGERED-EDDIES", P, 1911, 1905,
  "The Kármán vortex street: a cylinder in a stream sheds vortices alternately into two staggered rows, the only stable arrangement.",
  "K%C3%A1rm%C3%A1n_vortex_street",
  "Behind a round rod held in a steady stream of water, the flow breaks into eddies that are carried downstream, and wires hum in the wind at a pitch that rises with the wind's speed. It had been thought the eddies form in matched pairs, one from each side of the rod at the same moment.",
  "How might the eddies really be arranged downstream?",
  "in two rows, the eddies of one row turning opposite to the other and placed midway between them, shed from each side in turn",
  ["in matched pairs side by side, one from each side of the rod at the same moment, which keep their places as they drift downstream",
   "in one single row along the middle of the wake, each eddy formed by the joining of two smaller eddies from the two sides of the rod",
   "in no order at all, since eddies behind a rod form and vanish at random and so cannot give the steady hum of a wire in the wind"],
  "Theodore von Kármán analysed the stability of the staggered vortex street in 1911.",
  ["Kármán", "Karman", "vortex street", "von Karman"],
  ["alternate vortex shedding", "staggered double row", "stability of the vortex street"])

q("PHY-1919-SPOT-POLES-FLIP", P, 1919, 1913,
  "Hale's polarity law: the magnetic polarity of sunspot pairs reverses with each 11-year cycle, making a 22-year magnetic cycle.",
  "Hale%27s_law",
  "Sunspots are seats of strong magnetic fields and often come in pairs lying east and west of each other, of opposite magnetic sign. In one half of the sun, the leading spots of the pairs all have one sign, and in the other half, the other sign. The number of spots rises and falls over about eleven years.",
  "What might happen to the signs of the spots when a new eleven-year cycle begins?",
  "the signs reverse in both halves of the sun, so the full magnetic cycle takes about twenty-two years",
  ["the signs stay the same from cycle to cycle, since the sun's magnetism is fixed like that of a bar magnet",
   "the signs become mixed at random in each half, since a new cycle has no memory of the last",
   "the signs vanish, since the spots of a new cycle have no magnetism until it reaches its height"],
  "George Ellery Hale and colleagues established in 1919 that sunspot polarities reverse each cycle.",
  ["Hale", "Hale's law", "22-year"],
  ["polarity reversal each cycle", "22-year magnetic cycle", "sunspot magnetic polarity law"])

q("PHY-1920-ELECTRIC-TWIN-OF-IRON", P, 1920, 1913,
  "Valasek's discovery of ferroelectricity in Rochelle salt: electric polarisation with hysteresis, analogous to ferromagnetism.",
  "Ferroelectricity",
  "Iron is strongly magnetised by a field and keeps part of its magnetism when the field is removed, so that its magnetism lags behind the field in a loop. Crystals of Rochelle salt are known to give strong electric charges when squeezed. Thin plates of the salt with metal faces can be placed in a varying electric field and their charge measured.",
  "How might the charge of the plates follow the field?",
  "much as a magnet's strength does: hugely, trailing behind in a closed curve, and holding some polarisation once the voltage is gone",
  ["exactly in step with the field and in strict proportion to it, as in glass, with no lag at all and no lasting charge left on the plates",
   "not at all, since a crystal that gives charge when squeezed cannot also take charge from a field without being squeezed",
   "only while the field is rising, losing all of its charge the instant the field stops rising, since salts cannot ever hold any charge"],
  "Joseph Valasek discovered ferroelectric hysteresis in Rochelle salt in 1920.",
  ["Valasek", "ferroelectric", "ferroelectricity"],
  ["ferroelectricity", "electric hysteresis", "spontaneous polarisation"])

q("PHY-1924-PRESSURE-SEESAW", P, 1924, 1913,
  "Walker's Southern Oscillation: air pressure over the eastern Pacific and the Indian Ocean–Australia region see-saws over years, linked to monsoon failures.",
  "Southern_Oscillation",
  "Failures of the Indian monsoon bring famine, and attempts to forecast them from snow on the Himalaya have met little success. Long records of air pressure, rainfall and temperature from stations across the tropics are now available, and correlations between them can be worked out by the methods of the statisticians.",
  "What might such correlations reveal?",
  "a slow see-saw of pressure between the Pacific and the Indian Ocean side, rising at one as it falls at the other, tied to monsoons",
  ["no link at all between distant stations, since the weather of each region is wholly set by its own mountains and seas and cannot affect another",
   "a single rise and fall of pressure everywhere at once, the whole tropics wetter or drier together, so that one station could forecast all",
   "an exact eleven-year rhythm in every record, set by the sunspots, so that every monsoon failure could be read from the sunspot count"],
  "Gilbert Walker described the Southern Oscillation in 1924.",
  ["Walker", "Southern Oscillation", "El Niño", "El Nino", "ENSO"],
  ["Southern Oscillation", "pressure see-saw across the Pacific", "teleconnections"])

q("PHY-1927-FEWER-RAYS-AT-THE-EQUATOR", P, 1927, 1925,
  "Clay's latitude effect: cosmic-ray intensity is lower near the equator, showing the rays are largely charged particles deflected by the geomagnetic field.",
  "Jacob_Clay",
  "The penetrating radiation from above, first found on balloon flights, is thought by many to be a very hard kind of gamma ray from space. Gamma rays are not bent by magnets, while charged particles moving toward the earth would be turned aside by its magnetic field, most strongly where the field lines lie flat, near the equator. Ionisation chambers are carried on a voyage from Holland to Java.",
  "What might the chambers show along the voyage?",
  "the intensity dips in the tropics compared with northern waters, so much of it consists of electrified corpuscles deflected by terrestrial magnetism",
  ["the radiation is the same at every latitude of the voyage, so it must be gamma rays from space, not bent by the earth's magnetic field",
   "the radiation is stronger near the equator, since the sun is higher there and the radiation must come mostly from the sun itself",
   "the radiation is weaker at sea than on land everywhere, since it comes from the rocks of the land and the sea water shields it"],
  "Jacob Clay discovered the cosmic-ray latitude effect on voyages between Holland and Java in 1927.",
  ["Clay", "latitude effect"],
  ["latitude effect", "cosmic rays are charged particles", "geomagnetic deflection"])

q("PHY-1939-GREAT-WAVES-IN-THE-WESTERLIES", P, 1939, 1935,
  "Rossby waves: long waves in the westerlies drift westward relative to the flow because the Coriolis effect changes with latitude.",
  "Rossby_wave",
  "Weather maps of the upper air show the westerly winds of middle latitudes winding north and south in a few great waves round the globe. Some of these waves move east slowly, some stand still and some even move west, though the wind blows from the west. The turning effect of the earth's rotation on moving air grows from the equator toward the poles.",
  "What might make the great waves move more slowly than the wind?",
  "the way the deflecting force of rotation grows poleward, which pushes each meander back westward, the broadest ones hardest",
  ["friction with the mountains below, which holds back every wave by the same amount whatever its length, so all waves move alike",
   "the heat of the sun, which pushes each wave westward in the morning and lets it run east again in the evening, so it seems to stand",
   "the pull of the moon, which drags the great waves westward as it drags the tides, the longest waves being pulled the most strongly"],
  "Carl-Gustaf Rossby explained the long planetary waves in the westerlies in 1939.",
  ["Rossby", "planetary wave", "beta effect"],
  ["planetary waves", "westward drift relative to the flow", "variation of the Coriolis parameter"])

q("PHY-1947-FORKED-TRACKS-FROM-NOTHING", P, 1947, 1946,
  "Rochester and Butler's discovery of V particles (kaons and later hyperons): neutral heavy particles decaying into forked pairs of tracks.",
  "Kaon",
  "Cloud-chamber photographs of cosmic rays show the tracks of electrons, of the penetrating particles of middle weight, and of protons. On two photographs taken behind a lead plate, a pair of tracks spreads like a letter V from a point in the gas where nothing is seen to arrive, and the tracks are bent by the magnet in opposite directions.",
  "What might these forked tracks show?",
  "a new uncharged particle much heavier than the middle-weight ones, coming from the lead and breaking into two charged ones",
  ["an ordinary photon of light coming from the lead, making a pair of an electron and an anti-electron at that point in the gas",
   "two ordinary particles passing by chance close to each other, the point of the V only seeming to be one common source of both",
   "a flaw in the glass of the chamber, which bends the light of one track so it seems to be two tracks from one point"],
  "George Rochester and Clifford Butler discovered the V particles in cosmic rays in 1947.",
  ["kaon", "K meson", "V particle", "V-particle", "Rochester", "Butler", "strange particle"],
  ["new neutral unstable particle", "decay into two charged particles", "strange particles"])

q("PHY-1964-PARTS-WITH-THIRD-CHARGES", P, 1964, 1960,
  "Gell-Mann and Zweig's quark model: hadrons are built of three kinds of constituents with charges of one-third and two-thirds.",
  "Quark",
  "Scores of short-lived heavy particles have been found, and they fall neatly into families of eight and ten when sorted by charge and a new quantum number conserved in strong reactions. These patterns follow a mathematical group based on three objects. No particle with a charge smaller than that of the electron has ever been seen.",
  "What might the pattern suggest?",
  "the heavy particles are made of three kinds of smaller parts, with charges of one or two thirds of the electron's",
  ["the heavy particles are all truly elementary, the pattern being only a convenient way of listing them with no deeper cause",
   "the heavy particles are built from protons, neutrons and electrons bound tightly together in many different numbers",
   "the heavy particles are excited states of the electron, the pattern showing the steps of energy it is able to take"],
  "Murray Gell-Mann and George Zweig proposed the quark model in 1964.",
  ["quark", "Gell-Mann", "Zweig", "aces", "SU(3)", "eightfold way"],
  ["quark model", "fractional charges", "hadrons as composites"])
