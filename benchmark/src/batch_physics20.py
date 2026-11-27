# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Physics, batch 20 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

P = "physics"


q("PHY-1881-IRON-LAGS-BEHIND-THE-CURRENT", P, 1881, 1878,
  "Warburg (1880) and Ewing (1881) find magnetic hysteresis: the magnetisation of iron lags behind the magnetising force and depends on its past, with energy lost as heat in each cycle.",
  "Hysteresis",
  "A bar of soft iron sits in a coil, and the current in the coil is slowly raised, then slowly lowered to nothing, then reversed and raised again, while a magnetometer measures how strongly the iron is magnetised at each step. Iron is pictured as made of tiny magnets that turn to line up with the force acting on them.",
  "What might the measurements show as the current is lowered again?",
  "at each current the iron is more strongly magnetised on the way down than it was on the way up, keeping some magnetism at zero current",
  ["the iron retraces its path exactly, taking at every current on the way down the same magnetism it had at that current on the way up, as the tiny magnets simply follow the force",
   "the iron is less strongly magnetised on the way down than on the way up, losing the whole of its magnetism a little before the current has fallen all the way to zero",
   "the iron's magnetism doubles each time the current is reversed, growing larger with every round"],
  "Emil Warburg (1880) and James Alfred Ewing (1881) found that the magnetisation of iron lags behind the magnetising force: magnetic hysteresis.",
  ["Ewing", "Warburg", "hysteresis"],
  ["magnetisation depends on history", "remanent magnetism", "energy lost in each cycle"])

q("PHY-1885-WAVES-THAT-KEEP-TO-THE-SURFACE", P, 1885, 1880,
  "Rayleigh's surface waves: elastic waves travelling along the free surface of a solid, slower than shear waves and decaying with depth, which carry the large later shocks of earthquakes.",
  "Rayleigh_wave",
  "An elastic solid such as rock carries two kinds of wave through its body: waves of push and pull, and slower waves of side-to-side shake. A mathematician asks whether a third kind of wave can run along the free surface of such a solid, its motion dying away quickly with depth, as waves on water do. Earthquake shocks felt far away often come in their strongest form well after the first tremors.",
  "If such surface waves exist, what might they be like?",
  "a little slower than even the shake waves, and since they spread over a surface rather than through the rock they weaken less with distance",
  ["faster than the waves of push and pull themselves, since a free surface lets the rock move more easily, so that they always arrive first at a distant place and bring the first tremors",
   "exactly as fast as the waves of push and pull, since any wave in rock must travel at the one speed set by its stiffness, and they die away with distance far sooner than the others",
   "slower than the shake waves and gone within a mile or so, being too weak to be felt far off"],
  "Lord Rayleigh showed in 1885 that elastic waves can travel along the surface of a solid, slower than shear waves, and suggested they carry the large later shocks of earthquakes.",
  ["Rayleigh", "Rayleigh wave"],
  ["surface elastic waves", "slower than shear waves", "decay with depth and slow geometric spreading"])

q("PHY-1889-MOVING-ARM-SHORTENS", P, 1889, 1887,
  "FitzGerald's (1889) and Lorentz's (1892) contraction hypothesis: bodies moving through the ether shorten along their motion, explaining the null result of the Michelson-Morley experiment.",
  "Length_contraction",
  "A very careful test sent light to and fro along two arms at right angles, one along and one across the earth's motion through the ether, expecting the light in the arm along the motion to come back a little later. The instrument could have shown a delay many times smaller than the one expected, yet no delay at all was found. The forces holding the particles of a body together are thought to be electrical, and the field around a moving charge has been worked out to be squashed along its line of motion.",
  "What might explain the missing delay?",
  "every body moving through the ether shortens along its motion by just the amount needed to hide the delay",
  ["every body moving through the ether lengthens along its line of motion, by just the amount needed to make the two beams of light come back together",
   "the light leaving each mirror is carried along with the speed of the instrument, as a ball thrown from a moving cart is, so both beams always take the same time",
   "the delay is real but the light in the arm across the motion is delayed by the same amount, the two delays being always equal"],
  "George FitzGerald (1889) and Hendrik Lorentz (1892) proposed that bodies moving through the ether contract along their motion.",
  ["FitzGerald", "Lorentz", "contraction", "length contraction", "Michelson", "Morley"],
  ["contraction along the motion", "electrical forces between particles", "explaining the null ether-drift result"])

q("PHY-1894-RAYS-LET-OUT-THROUGH-A-FOIL", P, 1894, 1892,
  "Lenard's window: cathode rays pass out of the tube through a thin aluminium foil and travel several centimetres in open air, where they can be studied.",
  "Philipp_Lenard",
  "Cathode rays are known only inside highly exhausted glass tubes, where the glass wall stops them. It has just been found that the rays pass through a thin leaf of gold or aluminium placed inside the tube, still making the glass beyond it glow. Whether the rays are waves in the ether or streams of charged particles is hotly argued.",
  "What might happen if a small window of thin aluminium is set in the end of the tube?",
  "the rays pass out and travel a few centimetres in the open air beyond, blackening plates and making screens glow there",
  ["the rays are stopped dead at the window, since they are a state of the thin gas inside the tube and so exist only where that gas is present, dying at once in ordinary air",
   "the rays pass out and travel for miles through the air, which they cross without any loss",
   "the aluminium melts at once, since the rays carry far more heat than any flame"],
  "Philipp Lenard let cathode rays out of the tube through a thin aluminium window in 1894 and studied them in open air.",
  ["Lenard", "Lenard window"],
  ["cathode rays pass through thin foil", "rays studied outside the tube", "absorption in air"])

q("PHY-1895-INNER-RING-MOVES-FASTER", P, 1895, 1890,
  "Keeler's spectroscopic proof that Saturn's rings are made of separate particles: the inner parts of the ring orbit faster than the outer parts.",
  "James_Edward_Keeler",
  "A spectroscope slit laid across Saturn and its broad ring shows the speed of each part toward or away from us by the shift of its lines. It has been argued on paper that a solid or liquid ring would be torn apart, but this has never been tested by observation. Small separate moons farther out from a planet orbit more slowly than nearer ones.",
  "What might the lines from the ring show?",
  "the inner edge of the ring moves faster than the outer edge, as a swarm of small moons would",
  ["the outer edge of the ring moves faster than the inner edge, as the rim of a turning wheel does, so the ring turns with the planet as one solid sheet",
   "every part of the ring moves at one and the same speed, as a liquid sheet carried round by the planet's own turning would",
   "the ring turns the opposite way to the planet, its two sides moving as if it ran backward round the planet's middle"],
  "James Keeler showed spectroscopically in 1895 that the inner parts of Saturn's rings orbit faster than the outer, so the rings are made of separate particles.",
  ["Keeler"],
  ["Doppler shift across the rings", "inner parts orbit faster", "rings made of separate particles"])

q("PHY-1898-CANAL-RAYS-ARE-HEAVY", P, 1898, 1897,
  "Wien's measurement of the charge-to-mass ratio of canal rays by combined electric and magnetic deflection: positive, and comparable to that of the hydrogen ion, so the rays are charged atoms.",
  "Wilhelm_Wien",
  "Rays that stream backward through holes in the cathode of an exhausted tube are bent only slightly by a strong magnet, and in the opposite sense to cathode rays. The cathode rays have just been shown to carry a charge about a thousand times larger for their mass than a charged hydrogen atom in a solution. Very strong electric and magnetic fields can now be applied together to the backward rays.",
  "What might their ratio of charge to mass prove to be?",
  "at most that of a charged hydrogen atom, so they are charged atoms of the gas left in the tube",
  ["the same as that of the cathode rays, so that they are the same small particles moving the other way, carrying the opposite charge",
   "many thousands of times larger than that of the cathode rays, so they are particles far lighter still, bent only a little because they move so fast",
   "exactly zero, since the bending by the magnet comes from the gas in the tube pushing on them and carrying them sideways"],
  "Wilhelm Wien showed in 1898 that canal rays carry positive charge with a charge-to-mass ratio comparable to that of the hydrogen ion.",
  ["Wien", "proton", "anode ray"],
  ["positive rays are charged atoms", "combined electric and magnetic deflection", "charge-to-mass ratio near the hydrogen ion"])

q("PHY-1883-OXYGEN-STANDS-AS-A-LIQUID", P, 1883, 1878,
  "Wróblewski and Olszewski liquefy oxygen as a stable liquid by cooling it under pressure with liquid ethylene boiling under reduced pressure.",
  "Karol_Olszewski",
  "Oxygen squeezed hard and then suddenly let expand has been seen to form a passing mist of droplets, but never a liquid that stays. A gas squeezed hard turns liquid only if it is first colder than a certain temperature, different for each gas. Ethylene, a gas that liquefies easily, boils at a very low temperature, and lower still when the vapour above it is pumped away.",
  "How might oxygen be held as a lasting liquid?",
  "cool the squeezed oxygen in a tube bathed in liquid ethylene boiling under a pump",
  ["squeeze the oxygen far harder than before, at room warmth, since enough pressure alone will turn any gas to a liquid whatever its temperature",
   "cool the oxygen in a bath of ice and salt, the coldest mixture known, and then let it expand a second time",
   "dissolve the oxygen in cold water under pressure, where it gathers into drops of liquid that settle to the bottom"],
  "Zygmunt Wróblewski and Karol Olszewski liquefied oxygen as a stable liquid in 1883 using liquid ethylene boiling under reduced pressure.",
  ["Wróblewski", "Wroblewski", "Olszewski"],
  ["cascade cooling", "below the critical temperature", "stable liquid oxygen"])
