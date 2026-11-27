# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Invention and engineering, batch 29 (v0.5, D30), with seeded option-length ranks (D33).
Draft: every item needs author audit and the modern-control screen."""
from common import q

I = "invention_engineering"


q("INV-1920-HAND-NEAR-THE-ROD-SETS-THE-PITCH", I, 1920, 1919,
  "Theremin's electronic instrument: two radio-frequency oscillators beat together, and the player's hand near an antenna changes the capacitance of one, so the pitch of the audible beat note is controlled without touch.",
  "Theremin",
  "Two valve oscillators running at nearly the same high frequency, far above hearing, produce in a detector a beat note whose pitch is the difference of their frequencies. Anyone who has tuned a valve receiver knows that bringing a hand near the tuning parts shifts the frequency, because the body adds a little capacity. One oscillator is now connected to an upright metal rod, and the beat note is led to a loud-speaking telephone.",
  "What might such an apparatus become?",
  "an instrument played without touching, the pitch rising as the hand nears the rod, smoothly over several octaves",
  ["a curiosity of little use, the pitch wandering with each change of warmth so that a chosen note can be held for an instant at most",
   "an alarm against fire, the note rising as the heated air around the rod gains capacity",
   "a speaking machine, the motions of the hand near the rod shaping vowels out of the note, as the mouth does with the voice"],
  "Leon Theremin built in 1920 an instrument whose pitch is set by the hand's distance from an antenna, played without contact.",
  ["Theremin", "Termen", "etherphone", "thereminvox"],
  ["pitch controlled by hand capacitance", "electronic instrument played without touch"])

q("INV-1913-PRINT-HEARD-AS-TONES", I, 1913, 1912,
  "Fournier d'Albe's optophone: a row of light spots, each modulated at its own audio frequency, scans printed type; light reflected onto selenium produces tones in a telephone, so blind readers hear letters as chords.",
  "Optophone",
  "Selenium conducts electricity better in light than in darkness, the change following quickly. Printed letters are black on white paper. A short row of spots of light is moved along a line of ordinary type, the light reflected from the page falling on selenium in circuit with a telephone receiver, and each spot is interrupted at its own rate so that it gives its own musical note.",
  "What might this apparatus let a blind person do?",
  "read ordinary print by ear, each letter heard as its own changing chord of notes as the line is passed over",
  ["read only books printed specially in raised dots, the light following the shadows that the dots cast on the page",
   "tell daylight from darkness in a room, the printed letters themselves being far too small to change the current",
   "hear the words spoken aloud at once, the notes of each letter joining into the sounds of human speech"],
  "Edmund Fournier d'Albe's optophone (1913) let blind people read print by converting letters into tones with selenium cells.",
  ["optophone", "Fournier", "d'Albe"],
  ["reading print by sound", "selenium scanner for the blind"])

q("INV-1917-RANDOM-TAPE-ADDED-TO-MESSAGE", I, 1917, 1916,
  "Vernam's cipher: each five-unit teleprinter character is combined (exclusive-or) with a character of a key tape; the receiver applies the same tape to recover the text; with a random key used once (Mauborgne), the system is unbreakable.",
  "One-time_pad",
  "Printing telegraphs send each letter as a group of five marks or spaces punched across a paper tape. A second tape, punched with groups chosen wholly at random by drawing lots, is run through the machine together with the message, and at each of the five places the machine sends a mark where the two tapes differ and a space where they agree. At the receiving end a copy of the random tape is run in step with the incoming signal in the same way.",
  "What might this arrangement give?",
  "the original text printed out once more for the receiver, while anyone lacking that tape sees a meaningless jumble if each tape serves only once",
  ["a jumble at the receiver too, since combining the signal with the random tape a second time doubles the disorder",
   "a secret writing that a careful clerk could break within days, the groups betraying how often each letter occurs",
   "a doubled message, both tapes printing out side by side so that errors of the line can be put right"],
  "Gilbert Vernam's 1917 teleprinter cipher combined message and key tapes; with a random one-time key it is unbreakable.",
  ["Vernam", "Mauborgne", "one-time pad", "one-time tape", "XOR", "exclusive or"],
  ["combining message with a random key tape", "unbreakable one-time key"])

q("INV-1931-FLASHES-FREEZE-THE-MOTION", I, 1931, 1930,
  "Edgerton's electronic stroboscope: a gas-discharge flash tube fired by a thyratron at controlled rates gives microsecond flashes that freeze rapid motion for viewing and photography.",
  "Harold_Eugene_Edgerton",
  "A condenser discharged through a tube of gas gives a brilliant flash lasting only a few hundred-thousandths of a second, and a grid-controlled gas valve can fire such discharges at any chosen rate, hundreds of times each second, the tube recovering between flashes. A spinning motor, a fan or a splashing drop is now lit by this tube alone, flashing at the rate of the motion.",
  "What might an observer or a camera see?",
  "the moving part apparently at rest, sharp in every detail, or turning slowly if the rate is altered a little",
  ["a smooth blur, as in ordinary light, the eye and the plate both adding up the many flashes into one even glow",
   "a dim flicker only, each flash being too short to leave a visible impression on the eye or on a photographic plate",
   "a coloured image, the brief flashes splitting the light into rainbow fringes along the edges of each moving part"],
  "Harold Edgerton developed in 1931 the electronic stroboscope, whose short repetitive flashes freeze fast motion.",
  ["Edgerton", "stroboscope", "strobe", "xenon flash"],
  ["short repeated flashes freeze motion", "electronic flash photography"])

q("INV-1959-OXIDE-LEFT-OVER-THE-JUNCTIONS", I, 1959, 1958,
  "Hoerni's planar process: diffusions made through windows in a silicon dioxide layer left in place, so that p-n junctions meet the surface under protective oxide, giving flat, stable transistors made many at a time.",
  "Planar_process",
  "Transistors are made by diffusing impurities into a slice of silicon and then etching away surrounding silicon to leave a raised table, whose junctions reach the bare sides, where dust and moisture make them leaky and unreliable. A layer of silicon oxide grown by heating in steam is known to stop the impurities, and it is used as a mask through which windows are opened. Suppose the oxide is left in place over the slice and each diffusion is made through a window in it, so that the junctions turn up to meet the surface under the oxide.",
  "What might this method give?",
  "flat transistors whose junctions lie sealed under the oxide, far more stable and made many at a time",
  ["transistors far worse than the raised kind, the oxide holding moisture against the junctions and spoiling them within weeks",
   "transistors useful only at low frequencies, the oxide adding so much capacity that fast signals are lost in it",
   "transistors made one at a time by hand, since each window in the oxide has to be cut separately with a fine needle"],
  "Jean Hoerni's planar process (1959) left the oxide over the junctions, giving stable flat transistors and enabling integrated circuits.",
  ["Hoerni", "planar process", "planar transistor", "Fairchild"],
  ["junctions protected under oxide", "flat diffused transistors"])

q("INV-1918-WIRED-WHEELS-STEP-AT-EACH-LETTER", I, 1918, 1916,
  "The rotor cipher machine (Scherbius's patent of 1918, later the Enigma; Hebern and Koch independently): wired rotors that step with each key press give a polyalphabetic substitution with a very long period.",
  "Rotor_machine",
  "A machine like a typewriter has its keys wired to a row of lamps through a wheel whose two faces each carry twenty-six contacts, joined inside the wheel by wires in a scrambled order, so that each key lights the lamp of some other letter. The wheel turns one step after every press of a key, and three such wheels stand side by side, each turning one step whenever its neighbour completes a turn.",
  "What might happen when the same letter is typed many times over?",
  "a different letter lights at nearly every press, the sequence repeating only after many thousands of presses",
  ["the same substitute lights at every press, the scrambled wiring fixing one letter in the place of each key on the board",
   "the letters of the alphabet light in their plain order, one after another, the steps undoing the scramble",
   "the typed letter itself lights again at every second press, the scrambles of the three wheels cancelling in pairs"],
  "Rotor cipher machines (Scherbius 1918, later Enigma) step wired wheels at each key press, giving a substitution with a very long period.",
  ["Scherbius", "Enigma", "Hebern", "rotor machine"],
  ["stepping wired rotors", "polyalphabetic substitution with long period"])
