# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Physics, batch 10 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md.
Draft: every item needs author audit and the modern-control screen."""
from common import q

P = "physics"

q("PHY-1907-FALLING-CHEST-NO-WEIGHT", P, 1907, 1905,
  "Einstein's equivalence principle: gravity is locally indistinguishable from acceleration, implying light bends in gravity.",
  "Equivalence_principle",
  "All bodies fall alike in the gravity of the earth, whatever they are made of, to the finest accuracy yet measured. A man shut in a closed chest falling freely would see objects he let go float beside him, as if there were no gravity. A man in a chest pulled steadily upward through empty space would see them fall to the floor as if under gravity.",
  "What might this suggest about gravity and light?",
  "gravity cannot be told apart from steady acceleration, so a beam of light must be bent as it passes a heavy body",
  ["gravity acts only on matter and never on light, so a beam passing a heavy body always runs in a perfectly straight line",
   "gravity is a pressure of the ether on all bodies, so a man in a falling chest must feel twice his usual bodily weight",
   "clocks deep in gravity run faster than clocks high above, so light rising from the sun is shifted toward blue"],
  "Albert Einstein stated the equivalence of gravity and acceleration, and its consequences for light, in 1907.",
  ["Einstein", "equivalence principle"],
  ["equivalence of gravity and acceleration", "light bent by gravity", "free fall cancels gravity"])

q("PHY-1916-RIPPLES-OF-CURVED-SPACE", P, 1916, 1915,
  "Einstein's prediction of gravitational waves from the linearised field equations of general relativity.",
  "Gravitational_wave",
  "A new theory of gravitation holds that matter curves space and time, and that a change in this curving spreads outward at a finite speed rather than at once. In the theory of electricity, a charge that swings to and fro sends out waves of electric force, which travel at the speed of light and carry energy away.",
  "What might the new theory predict for masses that swing or circle each other?",
  "they send out waves of changing curvature, which travel at the speed of light and carry a little energy away",
  ["their pull changes at once everywhere in space, so that no waves of any kind can ever leave such masses",
   "they send out waves of ordinary light, whose colour tells how heavy the circling masses really are",
   "they send out waves of changing curvature, which travel far faster than light and carry great energy"],
  "Albert Einstein predicted gravitational waves in 1916.",
  ["Einstein", "gravitational wave", "gravitational waves"],
  ["waves of spacetime curvature", "travel at light speed", "carry energy away"])

q("PHY-1918-SAMENESS-GIVES-CONSERVATION", P, 1918, 1915,
  "Noether's theorem: each continuous symmetry of the laws corresponds to a conserved quantity (time to energy, space to momentum).",
  "Noether%27s_theorem",
  "In mechanics the energy of a closed system stays the same, and so does its momentum. The laws of motion are the same today as tomorrow, and the same here as in any other place. In the new theory of gravitation, the conservation of energy has proved puzzling, and mathematicians are studying how the laws behave under changes of time and place.",
  "What might connect the unchanging laws with the conserved quantities?",
  "each way the laws stay unchanged gives a conserved quantity: sameness in time gives energy, sameness in place momentum",
  ["nothing connects them, since conservation of energy is a separate fact of experience that no property of the laws can ever explain",
   "each way the laws stay unchanged gives a conserved quantity: sameness in time gives momentum, and sameness in place energy",
   "the conserved quantities come only from the friction between bodies, which keeps the totals fixed whatever the laws may happen to be"],
  "Emmy Noether proved in 1918 that every continuous symmetry of the laws gives a conservation law.",
  ["Noether"],
  ["symmetry implies conservation", "time symmetry gives energy", "space symmetry gives momentum"])

q("PHY-1922-WORLD-MAY-SWELL-OR-SHRINK", P, 1922, 1917,
  "Friedmann's solutions of general relativity for a uniform universe whose size changes with time.",
  "Friedmann_equations",
  "The new theory of gravitation has been applied to the whole universe, filled evenly with matter. To keep the universe unchanging in time, its author added an extra term to his equations, finely balanced against the pull of the matter. Without such a balance, gravity would draw all matter together.",
  "What might the equations allow if the universe need not stay unchanging?",
  "a universe whose size changes with time as it grows or shrinks, its matter thinning or crowding together",
  ["only the unchanging universe, since the equations of gravitation allow only a whole whose size stays fixed for ever",
   "a universe in which all the matter must lie in one small cluster, with endless empty space stretching away all round it",
   "a universe in which time runs backward in one half of it, which holds the matter there apart for ever and ever"],
  "Alexander Friedmann found solutions of general relativity for a universe that grows or shrinks in 1922.",
  ["Friedmann", "Big Bang", "expanding", "Lemaitre"],
  ["universe size changes with time", "non-static cosmology", "dynamic solutions of general relativity"])

q("PHY-1957-CURRENT-RISES-FALLS-RISES", P, 1957, 1954,
  "Esaki's tunnel diode: in a very heavily doped p-n junction, electrons tunnel through the thin depletion layer, giving negative differential resistance.",
  "Tunnel_diode",
  "In a junction of the two kinds of semiconductor, a thin layer between them holds no free charges and blocks the current in one direction. When very much more impurity is added to each side, this layer becomes only about a hundred atoms thick. Wave mechanics shows that an electron can pass through a thin enough barrier without the energy to climb over it.",
  "What might the current through such a junction do as a small forward voltage is raised?",
  "it first rises and then falls as the voltage is raised further, then rises again as electrons pass straight through the layer",
  ["it stays near zero until the voltage is high enough for the electrons to climb right over the layer, and then it rises steeply",
   "it rises in strict proportion to the voltage, as it does in an ordinary wire, and keeps rising at every voltage whatever",
   "it flows only in the blocking direction, since the two sides of the junction have swapped their parts with so much impurity added"],
  "Leo Esaki discovered the tunnel diode with its falling current-voltage region in 1957.",
  ["Esaki", "tunnel diode", "negative resistance"],
  ["tunnelling through a junction", "negative differential resistance", "heavily doped junction"])

q("PHY-1959-SHIFT-WITHOUT-A-FIELD", P, 1959, 1956,
  "The Aharonov-Bohm effect: electrons passing around a shielded magnetic flux show an interference shift though they meet no field.",
  "Aharonov%E2%80%93Bohm_effect",
  "In wave mechanics the motion of a charged particle is written using the magnetic potential, but it is generally held that only the magnetic field itself has any real effect. Picture a beam of electrons split in two, passing on either side of a long thin coil whose field is wholly shut inside it, and joined again to make fringes.",
  "What might happen to the fringes when the current in the coil is changed?",
  "they shift, since the potential outside the coil alters the waves even though the electrons meet no field at all",
  ["they stay quite still, since electrons that never meet a magnetic field cannot be affected by the coil at all",
   "they vanish, since the field of the coil leaks out and scatters the electrons in all directions at once",
   "they spread apart in step with the heat of the coil, since the warm coil heats the electrons passing it"],
  "Yakir Aharonov and David Bohm predicted in 1959 that enclosed magnetic flux shifts electron interference.",
  ["Aharonov", "Bohm"],
  ["vector potential has physical effects", "phase shift without field", "electron interference"])

q("PHY-1961-RING-HOLDS-HALF-STEPS", P, 1961, 1958,
  "Flux quantisation in superconducting rings (Deaver and Fairbank; Doll and Näbauer) in units of h/2e, showing paired electrons.",
  "Magnetic_flux_quantum",
  "A current set flowing in a ring of superconducting metal flows on without end. It has been suggested that the magnetic flux held in such a ring can take only whole multiples of a fixed small amount, set by Planck's constant divided by the charge of the electron. A new theory holds that the electrons in a superconductor move in bound pairs.",
  "What might careful measurement of the flux in a tiny ring show?",
  "the flux comes in whole steps, each only half the amount first suggested, since each pair carries twice the electron's charge",
  ["the flux comes in whole steps, each twice the amount first suggested, since the pairs of electrons move at half the speed",
   "the flux takes any value at all, smoothly, since the flux held in a ring of metal can never come in fixed steps",
   "the flux is always nothing at all, since a superconducting ring can never hold any magnetic flux within its hole"],
  "Deaver and Fairbank, and Doll and Näbauer, measured flux quantisation in units of h/2e in 1961.",
  ["Fairbank", "Deaver", "Doll", "fluxoid", "flux quantum"],
  ["flux quantised", "unit h/2e", "charge of the pair is 2e"])

q("PHY-1963-STRIPES-MIRRORED-AT-RIDGE", P, 1963, 1961,
  "The Vine-Matthews-Morley hypothesis: magnetic stripes parallel to mid-ocean ridges record field reversals in spreading sea floor, symmetric about the ridge.",
  "Vine%E2%80%93Matthews%E2%80%93Morley_hypothesis",
  "Ships towing instruments over the ocean floor have found long stripes in which the magnetism of the rocks is a little stronger or weaker than usual, running parallel to the great mid-ocean ridges. Lava records the direction of the earth's magnetic field as it cools, and the field is known to have reversed many times in the past.",
  "What might the stripes on the two sides of a ridge show?",
  "the same stripes mirrored on the two sides of the ridge, each being rock that cooled while the field pointed one way",
  ["quite different patterns on the two sides of the ridge, each stripe being rock that was magnetised by lightning in some great storm",
   "stripes caused by bands of iron ore dropped by melting ice far out at sea, the pattern having nothing to do with the ridge itself",
   "stripes of mud on the ocean floor magnetised by the sea's currents, which flow along the ridge and line up the grains of iron"],
  "Frederick Vine and Drummond Matthews (and Lawrence Morley) explained the ocean magnetic stripes in 1963.",
  ["Vine", "Matthews", "Morley", "seafloor spreading", "sea-floor spreading", "plate tectonics"],
  ["symmetric magnetic stripes", "field reversals recorded in new crust", "sea floor spreads from ridges"])
