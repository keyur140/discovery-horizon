# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Invention and engineering, batch 28 (v0.5, D30), with seeded option-length ranks (D33).
Draft: every item needs author audit and the modern-control screen."""
from common import q

I = "invention_engineering"



q("INV-1892-STAIRS-THAT-MOVE", I, 1892, 1891,
  "Jesse Reno's inclined elevator (patented 1892): an endless moving inclined belt of cleated slats with a moving handrail, the first escalator.",
  "Escalator",
  "Lifts carry only a few people at a time and make the rest wait. In large shops and railway stations crowds must climb between floors on foot. Endless belts of slats driven by engines already carry coal and grain up slopes continuously.",
  "How might crowds be carried between floors continuously?",
  "an endless chain of steps or slats moving up a slope with a handrail moving alongside, onto which people simply step",
  ["a wide lift carrying hundreds of people at a time, worked by water pressure so it rises in a few seconds and returns empty at once",
   "stairs moved by the weight of people coming down them, which hauls up those who are climbing",
   "a gentle ramp up the stairwell, built so shallow that climbing becomes as easy as walking on level ground"],
  "Jesse Reno patented the first working escalator (inclined elevator) in 1892.",
  ["Reno", "Seeberger", "escalator", "Otis", "travelator"],
  ["escalator", "moving stairway"])

q("INV-1901-THIN-BLADE-THROWN-AWAY", I, 1901, 1900,
  "King Gillette's safety razor (1901): a cheap, thin, double-edged blade stamped from sheet steel, held rigid in a clamping holder and thrown away when dull.",
  "Gillette",
  "A good razor is forged from thick steel and must be stropped and honed often, a skill that many men lack. Thin sheet steel can be stamped out and hardened cheaply by the thousand, but a thin sheet bends too easily to shave.",
  "How might shaving be freed of stropping and honing?",
  "clamp a cheap thin blade sharpened on both edges stiffly in a holder, and throw it away when dull",
  ["forge the razor from a far harder steel that holds its edge for a lifetime, so that it is sharpened once at the works and kept for good",
   "edge the razor with a strip of fine glass, which keeps sharp far longer than steel, cemented into a heavy back",
   "make the blade of soft copper, which the beard itself sharpens by rubbing at each stroke"],
  "King Camp Gillette patented in 1901 a safety razor with thin disposable double-edged blades.",
  ["Gillette", "safety razor", "King Camp"],
  ["disposable double-edged blade", "safety razor"])

q("INV-1921-CRYSTAL-HOLDS-THE-PITCH", I, 1921, 1920,
  "Walter Cady's piezoelectric resonator (1921): a quartz plate connected in a valve oscillator circuit controls its frequency, the first crystal oscillator.",
  "Crystal_oscillator",
  "Valve oscillators for wireless drift in pitch as their coils and condensers warm up and as their batteries run down. A plate of quartz, squeezed, gives a charge on its faces, and a voltage across it makes it strain; cut to size, it vibrates mechanically at one sharply defined rate, losing very little energy.",
  "How might an oscillator be held to one pitch?",
  "join the quartz into the valve's circuit so that its own vibration sets the rate of oscillation",
  ["place the quartz plate beside the coil, where its steady charge shields the coil from changes of warmth and holds its value fixed",
   "power the oscillator from a quartz plate squeezed by a heavy weight, whose steady charge replaces the failing batteries",
   "seal the whole oscillator in a case of quartz glass, which keeps out damp and draughts so that its pitch stays fixed"],
  "Walter Cady showed in 1921 that a quartz resonator in a valve circuit stabilises its frequency (crystal oscillator).",
  ["Cady", "crystal oscillator", "Pierce", "crystal control", "crystal-controlled"],
  ["quartz crystal oscillator", "piezoelectric frequency control"])

q("INV-1957-FORMULAS-INTO-MACHINE-ORDERS", I, 1957, 1956,
  "FORTRAN (1957): the first optimising compiler, translating algebraic formulas into machine code nearly as efficient as hand coding, which made high-level programming practical.",
  "Fortran",
  "Programs for electronic computers are written as long lists of numbered machine orders, a slow trade in which errors are common, and about half the cost of running a large machine goes on writing and correcting them. Earlier schemes that let a programmer write in a more convenient form gave programs that ran several times slower than hand-written orders, so they were little used.",
  "What might make a convenient form worth using on a large scientific machine?",
  "a program that turns ordinary algebraic formulas into machine orders as quick to run as a skilled programmer's, so the convenience costs little",
  ["teaching mathematicians to write machine orders directly in a short course, so that errors fall and the convenient forms become unnecessary altogether",
   "a machine wired to read formulas directly, its circuits doing the algebra so that programs disappear",
   "reading the convenient form afresh each time a line is reached, so that the machine stays busy and its time is fully used"],
  "John Backus's team at IBM released FORTRAN in 1957, an optimising compiler whose code rivalled hand coding.",
  ["FORTRAN", "Fortran", "Backus", "IBM 704", "high-level language"],
  ["optimising compiler", "FORTRAN"])

q("INV-1919-SOUND-PRINTED-BESIDE-THE-PICTURES", I, 1919, 1918,
  "Optical sound-on-film (Tri-Ergon, 1919; later de Forest's Phonofilm): sound recorded photographically as a track on the same film as the pictures, read by a light and a photocell.",
  "Sound-on-film",
  "Moving pictures shown with sound from a separate phonograph record drift out of step with the pictures whenever the film breaks and is mended, or the projector speeds up. A light whose brightness follows a telephone current can expose a photographic film, and selenium or a photoelectric cell gives a current that follows the light falling on it.",
  "How might the sound be kept in step with the pictures?",
  "print the sound photographically as a narrow track along the edge of the same film, and read it in the projector with a light and a cell",
  ["record the sound as a pattern of tiny holes punched along the film, read by air blown through them as in a player piano",
   "make the screen a large telephone receiver, so the light falling on it from the projector sounds out the voice of the film",
   "print the sound as part of each picture, the faces of the actors themselves carrying the voice to the cell"],
  "The Tri-Ergon inventors (1919) and Lee de Forest developed photographic sound tracks on motion-picture film.",
  ["Tri-Ergon", "Phonofilm", "de Forest", "Movietone", "optical sound", "soundtrack", "sound-on-film", "sound track"],
  ["optical sound-on-film track"])

q("INV-1931-TUBE-AND-PLATE-MOVE-TOGETHER", I, 1931, 1930,
  "Ziedses des Plantes's planigraphy (1931): moving the X-ray tube and film in opposite directions about a pivot plane blurs every layer except the chosen one (conventional tomography).",
  "Tomography",
  "An ordinary X-ray picture shows every layer of the body laid one over another, so a small shadow deep inside may be hidden by bones in front of it and behind it. When a camera moves while a photograph is taken, everything is blurred except what moves across the plate in step with it.",
  "How might an X-ray picture show one chosen layer sharply?",
  "move the tube and the plate in opposite directions about that layer, so that only it stays sharp",
  ["use rays of a softer kind that stop at the chosen depth, so that the deeper layers stay dark on the plate",
   "fill the body around the chosen layer with a fluid that stops the rays, so only that layer's shadows reach the plate",
   "focus the rays with a lens of glass at the chosen depth, as a camera lens focuses on a single distance"],
  "Bernard Ziedses des Plantes described planigraphy, the first body-section radiography (tomography), in 1931.",
  ["tomography", "planigraphy", "stratigraphy", "des Plantes", "Vallebona", "Bocage", "laminography", "tomogram"],
  ["conventional tomography", "focal-plane blurring"])
