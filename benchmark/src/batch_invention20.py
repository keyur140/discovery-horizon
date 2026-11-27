# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Invention and engineering, batch 20 (v0.5, D30), with seeded option-length ranks (D33).
Draft: every item needs author audit and the modern-control screen."""
from common import q

I = "invention_engineering"

q("INV-1895-TALL-WIRE-AND-BURIED-PLATE", I, 1895, 1892,
  "Marconi's elevated aerial and earth connection (1895): raising one side of the spark gap on a tall wire and earthing the other greatly increased wireless range.",
  "Guglielmo_Marconi",
  "Signals sent by electric waves from a spark between two short rods, of the kind Hertz used, reach only a few hundred metres before the receiver of loose filings fails to answer. Longer waves bend round hills and buildings more readily than short ones, and the earth itself is a fair conductor of electricity.",
  "How might the signals be made to reach a mile or more?",
  "raise one side of the spark gap on a tall wire and join the other to a plate in the ground, at both ends",
  ["make the rods far shorter and the sparks hotter, so that the waves grow shorter, since short waves always travel furthest over land",
   "shut the sender inside a copper box with one small opening, so that all of the waves leave it in a single narrow beam",
   "use a far larger tube of filings at the receiver, so that it gathers more of the weak waves reaching it from afar"],
  "Guglielmo Marconi extended wireless range in 1895 using an elevated aerial and an earth connection.",
  ["Marconi", "aerial", "antenna", "earth connection", "ground plane"],
  ["elevated aerial", "earth connection", "longer waves and greater range"])

q("INV-1897-OXIDE-ROD-GLOWS-WHEN-HOT", I, 1897, 1894,
  "The Nernst lamp: a rod of rare-earth oxides (zirconia with yttria), an insulator when cold, is preheated and then kept incandescent in open air by the current.",
  "Nernst_lamp",
  "The carbon thread of the electric lamp must be sealed in a glass bulb emptied of air, or it burns away. A thin rod made of mixed earth oxides, such as those used in gas mantles, glows a brilliant white when heated and cannot burn, since it is already an oxide. Cold, it barely carries a current, but when hot it carries one well.",
  "How might such a rod be made into an electric lamp?",
  "warm the rod first with a small heater, then let the current through it keep it white hot in the open air",
  ["pass a far higher voltage through the cold rod, which drives the current through it from the first moment and leaves it glowing from then on",
   "coat the rod with a thin film of carbon, which carries the current while cold and burns away for good as the rod heats",
   "seal the rod in a bulb of hydrogen, which carries the current to the rod until the rod is hot"],
  "Walther Nernst invented the Nernst lamp, an oxide glower heated before use, in 1897.",
  ["Nernst", "Nernst lamp", "glower", "zirconia"],
  ["ceramic oxide glower", "conducts only when hot", "preheating"])

q("INV-1961-ARM-REPLAYS-RECORDED-MOTIONS", I, 1961, 1957,
  "Devol and Engelberger's Unimate: a programmable arm whose joint positions, taught once, are stored on a magnetic drum and replayed, first installed on a die-casting line in 1961.",
  "Unimate",
  "Factory machines repeat one fixed motion set by cams and stops, and setting one to a new task means rebuilding it. A magnetic drum can store a long list of numbers and give it back on command. Hot castings must be lifted out of die-casting machines and stacked, a dangerous task done by men.",
  "How might a machine do such work and be set to new tasks easily?",
  "an arm whose joints move to a list of positions held on a drum, the list made by leading the arm through the task once",
  ["a machine given a new set of cams cut for each new task, since cams are the one means of setting a fixed path in a machine",
   "a long moving belt carrying the castings past fixed tongs, each pair of tongs set by hand to grip at one spot along the line",
   "a machine that copies each motion as a man makes it, at the very moment he makes it, by levers joined to his arms and hands"],
  "George Devol and Joseph Engelberger's Unimate, a programmable robot arm, went to work at a General Motors plant in 1961.",
  ["Unimate", "Devol", "Engelberger", "industrial robot", "robot"],
  ["programmable arm", "stored sequence of positions", "teach by leading through"])

q("INV-1961-SMALL-CRAFT-DOWN-FROM-MOON-ORBIT", I, 1961, 1958,
  "Houbolt's lunar orbit rendezvous: the main spacecraft stays in lunar orbit while a small lander descends and returns to rendezvous with it.",
  "Lunar_orbit_rendezvous",
  "To land men on the moon and bring them home, one plan sends a single great ship that lands whole on the moon and takes off again, which needs a rocket of enormous size. Every kilogram set down on the moon and lifted off again costs many kilograms of fuel at the start of the journey, and the moon has no air.",
  "How might the launching rocket be made much smaller?",
  "keep the main ship circling the moon and send down a small, light craft to land, which then climbs back up to meet it",
  ["carry the whole ship down to the moon and back but slow its fall with great parachutes, which spares the fuel for landing",
   "send the ship on a longer and slower path to the moon, since a ship arriving slowly needs far less fuel to set it down there",
   "make the landing ship heavier, with thicker walls, so that its own weight carries it down to the moon's surface more steadily"],
  "John Houbolt advocated lunar orbit rendezvous for the Moon landing from 1961.",
  ["Houbolt", "lunar orbit rendezvous", "LOR", "lunar module"],
  ["separate small lander", "rendezvous in lunar orbit", "mass saving"])

q("INV-1962-CHARGED-FILM-MICROPHONE", I, 1962, 1959,
  "Sessler and West's foil electret microphone: a thin permanently charged polymer film replaces the high polarising voltage of a condenser microphone.",
  "Electret_microphone",
  "Condenser microphones give clear sound, but need a high steady voltage across a thin diaphragm and a nearby plate, from a battery or the mains. Some plastics, warmed in a strong electric field and cooled again, keep a lasting electric charge for years. Very thin films of such plastics can now be made.",
  "How might a simple condenser microphone be made that needs no such voltage?",
  "make the diaphragm a thin film of such charged plastic, its lasting charge taking the place of the voltage",
  ["make the plate a strong permanent magnet, whose steady field across the gap takes the place of the voltage in the circuit",
   "charge the diaphragm once by rubbing it with silk, since a charge rubbed onto any thin sheet stays there for many years",
   "let the sound waves themselves give the voltage, since air pressing on the diaphragm charges it as it moves"],
  "Gerhard Sessler and James West invented the foil electret microphone in 1962.",
  ["electret", "Sessler", "West"],
  ["permanently charged film", "no polarising voltage", "condenser microphone"])

q("INV-1962-SLANTED-BACKGROUND-WAVE", I, 1962, 1960,
  "Leith and Upatnieks's off-axis holography: a reference beam at an angle separates the real and twin images.",
  "Holography",
  "Gabor's method records on a plate the light from an object together with a plain background wave travelling the same way. Lit again, the plate gives back an image of the object, but a second, blurred twin image lies along the same line and spoils it. The light of the new optical maser stays in step over great distances.",
  "How might the twin image be kept from spoiling the true one?",
  "bring the background wave in at a slant to the object's light, so that the two images come out in different directions",
  ["record two plates and lay one upon the other, so that the twin image made by each plate cancels the twin image of the other",
   "light the plate afterward with white light from an ordinary lamp, which blurs the twin away and leaves the true image sharp",
   "set the object very close against the plate, so that its twin falls outside the edge of the plate"],
  "Emmett Leith and Juris Upatnieks introduced off-axis holography in 1962.",
  ["Leith", "Upatnieks", "off-axis", "hologram", "holography"],
  ["off-axis reference beam", "separation of twin images", "coherent light"])

q("INV-1965-FLAT-TOPPED-WING", I, 1965, 1962,
  "Whitcomb's supercritical airfoil: a flattened upper surface and cambered rear lower surface weaken the shock on the wing near the speed of sound.",
  "Supercritical_airfoil",
  "Near the speed of sound, the air speeding over the well-rounded top of a wing passes the speed of sound in a region that ends in a sudden shock, and the drag of the wing rises steeply. A thinner wing delays this, but it is weaker, holds less fuel and lifts less at low speeds.",
  "How might a thick wing be made to fly nearer the speed of sound?",
  "flatten the top of the wing and curve the rear of its underside more, so the air over the top speeds up less and the shock is weak",
  ["round the top of the wing still more, so the air over it reaches the speed of sound sooner and passes the shock by before drag rises",
   "make the front edge of the wing sharp as a blade, since a sharp edge cuts through the shock, so that the drag stays low at every speed",
   "cover the top of the wing with fine holes, so that the shock goes into the wing"],
  "Richard Whitcomb developed the supercritical airfoil at NASA from about 1965.",
  ["Whitcomb", "supercritical", "airfoil", "aerofoil"],
  ["flattened upper surface", "weak shock", "delayed drag rise near Mach 1"])

q("INV-1965-HALVING-THE-WAVE-SUMS", I, 1965, 1962,
  "Cooley and Tukey's fast Fourier transform: a record of N samples split recursively into even and odd halves is analysed in about N log N operations.",
  "Cooley%E2%80%93Tukey_FFT_algorithm",
  "Breaking a record of N samples into its frequencies by the direct sums takes about N times N multiplications, which for many thousands of samples is too slow even for computing machines. For a record whose length is a power of two, the sums repeat one another a great deal.",
  "How might the work be cut down?",
  "split the samples into even and odd ones, treat each half the same way again and again and join the results in about N log N steps",
  ["work out every tenth frequency by the direct sums and fill in the ones between them by guesswork, which is good enough for every use that matters",
   "round each sample to a whole number first, so every multiplication can be done as a few additions",
   "use a machine with ten times as many memory cells, which cuts the number of sums by ten"],
  "James Cooley and John Tukey published the fast Fourier transform algorithm in 1965.",
  ["Cooley", "Tukey", "FFT", "fast Fourier transform"],
  ["divide and conquer", "even and odd samples", "N log N operations"])
