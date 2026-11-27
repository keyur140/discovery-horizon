# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Invention and engineering, batch 19 (v0.5, D30), with seeded option-length ranks (D33).
Draft: every item needs author audit and the modern-control screen."""
from common import q

I = "invention_engineering"

q("INV-1891-BODY-SWUNG-UNDER-THE-WINGS", I, 1891, 1889,
  "Lilienthal's hang gliders: the pilot hangs below the wings and controls the craft by swinging his body to shift its weight.",
  "Otto_Lilienthal",
  "Wings curved like a bird's can carry a man down a hillside into the wind, but gusts tip them one way or the other, and wings fixed rigidly have no means of being righted. The man hangs beneath the wings, held up by his arms, and his own weight is a good part of the whole.",
  "How might he keep the craft steady in the air?",
  "swing his legs and body to one side or forward and back, moving the weight below the wings to set them right",
  ["hold quite still and leave the wings alone in the gusts, since a gust always lifts the low wing as much as it lifts the high one",
   "lie flat along the top of the wings, where the wind presses his weight into them and holds them steady",
   "beat the wings quickly by hand, as birds do, whenever a gust strikes them"],
  "Otto Lilienthal flew hang gliders from 1891, steering them by shifting his body weight.",
  ["Lilienthal", "hang glider", "weight shift", "weight-shift"],
  ["weight-shift control", "pilot hangs below the wings", "controlled gliding"])

q("INV-1897-SENDER-AND-RECEIVER-IN-TUNE", I, 1897, 1894,
  "Lodge's syntonic tuning: sender and receiver given matched coils and condensers so they resonate at the same frequency.",
  "Oliver_Lodge",
  "Electric waves from sparks can now carry signals across a field, picked up by a tube of loose metal filings. But the waves of every sender set off every receiver near it, so two senders close together cannot be worked at once. A tuning fork sets ringing another fork of the same pitch and leaves forks of other pitches still.",
  "How might each receiver be made to answer its own sender alone?",
  "fit sender and receiver each with a coil and a condenser chosen to ring at the same rate, so each answers waves of its own rate",
  ["make each sender's sparks far stronger than any other sender's, so that every receiver near it answers the strongest waves reaching it",
   "fill each receiver's tube with filings of a different metal, so that each one answers only the waves from a sender of its own metal",
   "make all the senders spark at once, so that their waves add into one signal that every receiver reads"],
  "Oliver Lodge patented syntonic (tuned) wireless circuits in 1897.",
  ["Lodge", "syntonic", "tuned circuit", "resonance"],
  ["tuned circuits", "sender and receiver at the same frequency", "selective reception"])

q("INV-1899-NICKEL-AND-CADMIUM-IN-POTASH", I, 1899, 1895,
  "Jungner's nickel-cadmium storage battery with an alkaline (potash) electrolyte.",
  "Nickel%E2%80%93cadmium_battery",
  "The lead cell standing in acid is heavy, and its plates are spoilt if it is left long uncharged. In a solution of potash, nickel oxide can take up and give back oxygen over and over without dissolving. Cadmium and iron, unlike zinc, are hardly attacked by potash.",
  "What might make a lighter and longer-lived storage cell?",
  "plates of nickel oxide and of cadmium standing in potash, which only carries the charge between them and is not used up",
  ["plates of lead and of nickel oxide standing in strong acid, which attacks the nickel less and less the more often the cell is charged",
   "plates of zinc and of copper standing in salt water, charged afresh each time by sending the current back through the cell",
   "a single plate of nickel oxide standing in potash, the solution itself giving up oxygen in place of a second plate"],
  "Waldemar Jungner invented the nickel-cadmium battery with a potash electrolyte in 1899.",
  ["Jungner", "nickel-cadmium", "NiCd", "Ni-Cd", "alkaline battery"],
  ["alkaline electrolyte", "nickel oxide and cadmium plates", "rechargeable cell"])

q("INV-1960-BEST-GUESS-UPDATED-EACH-STEP", I, 1960, 1957,
  "Kalman's recursive filter: predict the state from the model, then correct it with the new measurement weighted by the relative uncertainties.",
  "Kalman_filter",
  "A moving craft is tracked by a series of measurements, each of them noisy, and its motion follows known laws apart from small random pushes. Its position and speed must be estimated afresh as each measurement arrives, quickly enough for a computing machine to keep pace with the craft.",
  "How might the best estimate be kept up to date?",
  "predict ahead from the last estimate by the laws of motion, then add a share of the new reading's error set by how uncertain each one is",
  ["keep every measurement taken so far and fit a fresh curve through them all at each step, as the one way to make use of all the information",
   "use the newest measurement alone and set the laws of motion aside, since old estimates carry their old errors forward into every later step",
   "average the last few measurements with equal weights, since the laws of motion add nothing once there are several readings"],
  "Rudolf Kalman published his recursive filter in 1960.",
  ["Kalman", "Kalman filter", "recursive filter"],
  ["predict then correct", "weighting by uncertainty", "recursive estimation"])

q("INV-1965-QUIET-PASSAGES-RAISED-BEFORE-TAPE", I, 1965, 1962,
  "Dolby's noise reduction (Dolby A): quiet high-frequency signals are boosted before recording and cut by the same amount on playback, lowering tape hiss.",
  "Dolby_noise-reduction_system",
  "Sound recorded on magnetic tape carries a faint hiss. It is heard plainly in the quiet passages of music, but in the loud passages the music covers it. The hiss lies chiefly in the higher pitches, and tape will distort sounds recorded too loudly.",
  "How might the hiss be lessened using the same tape?",
  "raise the quiet high parts of the sound before recording and lower them just as much in playback, lowering the hiss with them",
  ["cut away all the higher pitches in playback, which takes out the hiss and leaves the music sounding just as it did before it was recorded",
   "run the tape past the head much more slowly, so that the hiss has less time to form at each point along the whole length of the tape",
   "record the sound twice on the tape and play both copies back together, so that the hiss of each one cancels the hiss of the other"],
  "Ray Dolby introduced the Dolby A noise reduction system in 1965.",
  ["Dolby", "noise reduction", "compander", "companding"],
  ["pre-emphasis of quiet signals", "matched expansion on playback", "noise masked by signal"])

q("INV-1966-PURER-GLASS-CARRIES-LIGHT-FAR", I, 1966, 1963,
  "Kao and Hockham's proposal that glass fibre loss is caused by removable impurities and could fall low enough (about 20 dB/km) for long-distance optical communication.",
  "Charles_K._Kao",
  "Light can be guided along a thin glass thread by reflection at its walls, and bundles of such threads carry pictures over a metre or so. But in the best glass of the kind used, most of the light is lost within twenty metres. Pure fused quartz is clearer than any ordinary glass. Telephone engineers want a guide for light that would carry many calls far.",
  "What might chiefly limit how far light can go along such a thread?",
  "traces of iron and other metals left in the glass, which absorb it, so a far purer glass might carry light for miles",
  ["the glass itself, whose own atoms absorb light so strongly that every thread must lose it within some tens of metres of length",
   "the bends in the thread, which let light leak from its sides at every curve, so only a straight thread carries it far",
   "the heat the light makes in the glass, which dims the glass more and more the further the light runs along it"],
  "Charles Kao and George Hockham proposed in 1966 that purified glass fibres could carry light over long distances.",
  ["Kao", "Hockham", "optical fibre", "optical fiber", "attenuation"],
  ["loss due to impurities", "purified silica", "long-distance optical communication"])

q("INV-1966-ONE-TRANSISTOR-ONE-CHARGE", I, 1966, 1963,
  "Dennard's one-transistor dynamic memory cell (DRAM): one transistor and one capacitor per bit, refreshed periodically.",
  "Robert_H._Dennard",
  "Computer memories are made of tiny magnetic rings threaded on wires, or of six transistors for each bit on a slice of silicon, and both are costly. A tiny condenser made on the slice can hold a charge standing for a one, but the charge leaks away within a fraction of a second.",
  "How might each bit be stored more cheaply on a slice?",
  "one transistor to fill or read a tiny condenser for each bit, every bit read and written afresh many times a second",
  ["one tiny condenser for each bit with walls made perfectly tight, since a well-made condenser keeps its charge for years when left to itself",
   "one large condenser for many bits, each bit stored as a different amount of charge held together in the same large condenser",
   "bits stored as tiny magnets on the face of the slice, written and read by a fine needle that moves over its whole surface"],
  "Robert Dennard invented the one-transistor dynamic memory cell in 1966.",
  ["Dennard", "DRAM", "dynamic memory", "dynamic random-access"],
  ["one transistor and one capacitor per bit", "periodic refresh", "dense memory"])

q("INV-1969-CHARGE-PASSED-ALONG-THE-ROW", I, 1969, 1966,
  "Boyle and Smith's charge-coupled device: packets of charge held under electrodes are shifted from one to the next by clocked voltages and read at the end.",
  "Charge-coupled_device",
  "On a slice of silicon covered with a thin oxide, a metal plate held at a voltage gathers a small packet of charge beneath it and holds it there for a time. Many such plates can be laid close together in a row. Light falling on the silicon frees charge in proportion to its brightness.",
  "How might such a row be used as a memory or as a camera?",
  "change the voltages on the plates in turn, so each packet of charge is passed along from plate to plate and read at the end of the row",
  ["wire each plate to a lead of its own off the slice, since a packet of charge can be read only where it was first gathered",
   "warm the slice gently so the charge spreads evenly along the row, the spread then telling the brightness at each spot",
   "let each packet leak away through the oxide, the time it takes to vanish telling how much charge it held"],
  "Willard Boyle and George Smith invented the charge-coupled device in 1969.",
  ["charge-coupled", "CCD", "Boyle", "Smith"],
  ["charge packets shifted by clocked voltages", "serial readout", "image sensor"])
