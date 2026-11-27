# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Invention and engineering, batch 25 (v0.5, D30), with seeded option-length ranks (D33).
Draft: every item needs author audit and the modern-control screen."""
from common import q

I = "invention_engineering"


q("INV-1881-ONE-TELEPHONE-FOR-EACH-EAR", I, 1881, 1879,
  "Ader's théâtrophone at the 1881 Paris Electrical Exhibition: pairs of transmitters on the left and right of the stage fed a separate receiver to each ear, giving binaural (stereo) sound.",
  "Th%C3%A9%C3%A2trophone",
  "Telephone transmitters can be placed along the front of a theatre stage and wired to rooms far away, where listeners hold receivers to their ears to hear the opera. A person judges where a sound comes from largely because it reaches the two ears a little differently. Each transmitter picks up most strongly the singers nearest to it.",
  "How might the listeners hear the performance with a sense of where each singer stands?",
  "give each listener a pair of earpieces, the left one wired to the left side of the stage and the right one to the right",
  ["join all the transmitters to one receiver at one ear, since the mixed sound of many transmitters already carries the place of each singer",
   "make the receivers much louder, since a loud enough sound shows its direction to a single ear",
   "give each listener a printed plan of the stage, the telephone carrying sound alone"],
  "Clément Ader demonstrated binaural telephone transmission from the Paris Opéra in 1881, a separate channel for each ear.",
  ["Ader", "théâtrophone", "theatrophone", "stereo", "stereophonic", "binaural"],
  ["two channels for two ears", "binaural hearing", "spatial sound by telephone"])

q("INV-1887-EACH-CAR-PASSES-THE-SIGNAL-ON", I, 1887, 1886,
  "Westinghouse's quick-action triple valve: each car's valve, on sensing a pressure drop, vents brake-pipe air locally into its brake cylinder, propagating the brake signal quickly along long freight trains.",
  "Railway_air_brake",
  "Each car of a train carries its own air reservoir and brake, and the brakes go on when the driver lets air out of a pipe running the length of the train. On long freight trains of fifty cars, the drop in pressure travels so slowly along the pipe that the front cars brake seconds before the rear ones, and the rear cars run violently into the front, breaking couplings. The valve on each car already senses the drop in the pipe.",
  "How might the brakes on the rear cars be made to act almost as soon as those in front?",
  "have every car's own valve, at the first fall, let some of the line's air into its cylinder so the fall travels on faster",
  ["run the train more slowly on every downgrade, since the trouble lies only in the speed of the train and the brakes themselves need little change",
   "put a man with a hand brake at the rear of every train, who brakes the last few cars as soon as the engine whistles for brakes",
   "fit stronger couplings and springs between all the cars, so that the rear cars may run into the front ones without harm, the late braking being accepted"],
  "George Westinghouse introduced the quick-action triple valve in 1887, making brakes apply almost at once along long trains.",
  ["Westinghouse", "triple valve", "quick-action"],
  ["local venting speeds the signal", "propagation along a pipe", "distributed relay of a command"])

q("INV-1967-KEEP-ONLY-THE-BEST-PATH", I, 1967, 1965,
  "The Viterbi algorithm: maximum-likelihood decoding of convolutional codes by keeping, at each step, only the best (survivor) path into each encoder state.",
  "Viterbi_algorithm",
  "A message is sent with a convolutional code, in which each sent symbol depends on the current bit and the few bits before it, so the coder at each moment is in one of a small number of states. Noise corrupts some symbols on the way. Trying every possible message to find the one closest to what was received takes work that doubles with each added bit, and the usual sequential methods for searching sometimes take very long.",
  "How might the receiver find the closest message with work that grows only in step with its length?",
  "at each step keep only the single best path into every coder state and drop the rest, tracing back from the best at the end",
  ["decode each received symbol on its own as soon as it arrives, choosing the nearest symbol, since the earlier bits add little that helps decide it",
   "send each message three times and take a vote on every bit, without any code",
   "keep only the one best path overall at each step, dropping all others at once"],
  "Andrew Viterbi described in 1967 decoding by keeping only the best path into each coder state.",
  ["Viterbi", "dynamic programming", "trellis"],
  ["survivor path per state", "maximum-likelihood decoding", "work linear in length"])

q("INV-1963-DRAWING-ON-THE-SCREEN-WITH-A-PEN", I, 1963, 1961,
  "Sutherland's Sketchpad: interactive drawing on a display with a light pen, the computer storing shapes and their constraints and redrawing dependent parts automatically.",
  "Sketchpad",
  "Computers can show points on a cathode-ray screen, and a light pen held to the screen can tell the computer which point it is touching. Engineers' drawings are made by hand, and a change to one part means redrawing everything that depends on it. Programs today are written out in full and run as a batch, the user waiting hours for the results.",
  "How might a computer and light pen let an engineer draw and change a design directly?",
  "let the engineer sketch and shift lines directly with the pen while the machine keeps each shape and its ties to the others, redrawing all at once",
  ["have the user punch the coordinates of every point onto cards, which the machine turns into a printed drawing some hours later, faster than a draughtsman could manage",
   "photograph the hand drawings and let the computer store the photographs on tape, so that a picture can be shown on the screen whenever it is called for",
   "draw on paper laid over the screen, the light pen tracing the lines onto the paper"],
  "Ivan Sutherland's Sketchpad (1963) let users draw on a screen with a light pen while the computer kept shapes and their constraints.",
  ["Sutherland", "Sketchpad", "graphical user interface", "GUI", "CAD"],
  ["interactive graphics", "stored constraints between shapes", "direct manipulation"])
