# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Invention and engineering, batch 8 (v0.5, D30). Written to the v0.5 rules in
../AUTHORING.md. Draft: every item needs author audit and the modern-control screen."""
from common import q

I = "invention_engineering"

q("INV-1906-FINE-WIRE-ON-A-CRYSTAL", I, 1906, 1899,
  "The crystal detector (Bose, Pickard): a fine wire touching certain mineral crystals rectifies radio-frequency currents.",
  "Crystal_detector",
  "Electric waves can be caught on a wire aerial, but the currents they set up change direction far too fast to move a telephone receiver. The usual detector is a tube of metal filings that must be tapped after each signal, and it cannot reproduce speech. Some contacts between metals and certain minerals are found to pass current more easily one way than the other.",
  "How might a simple, steady detector be made?",
  "press a fine wire lightly against a crystal of such a mineral, so the rapid currents pass mostly one way and the telephone can follow them",
  ["press a thick copper plate firmly against a sheet of glass, since glass passes rapid currents in one direction only when it is pressed hard enough",
   "coil the aerial wire round a bar of soft iron, so the iron grows hot with each wave and its heat then moves the plate of the telephone directly",
   "pass the rapid currents through a tube of salt water, which turns them into a steady current by slowly breaking the water into gas"],
  "Greenleaf Whittier Pickard patented the silicon crystal detector in 1906, following Jagadish Chandra Bose's work.",
  ["crystal detector", "cat's whisker", "cat's-whisker", "Pickard", "Bose", "diode"],
  ["point-contact rectifier", "rectification of radio-frequency current", "crystal detector"])

q("INV-1913-HOT-WIRE-XRAY-TUBE", I, 1913, 1910,
  "The Coolidge tube: a heated tungsten cathode in a high vacuum gives a steady, controllable X-ray beam.",
  "X-ray_tube",
  "X-ray tubes work by a discharge through a little gas left inside, which gives the electrons that strike the target. As the tube is used, the gas is slowly taken up by the walls, the tube becomes harder and harder to run, and its rays change from hour to hour. A wire heated white hot in a vacuum gives off electrons in great numbers.",
  "How might a steady, controllable X-ray tube be made?",
  "use a hard vacuum and take the electrons from a hot tungsten wire, so current and hardness can be set apart",
  ["let more gas into the tube before each use, since a tube kept full of gas gives the same rays every hour it is in use",
   "run the tube on steady current from a battery, since it is the alternating current alone that makes the rays change",
   "coat the target with radium, since radium gives the same rays always and needs no electrons striking the target"],
  "William Coolidge introduced the hot-cathode high-vacuum X-ray tube in 1913.",
  ["Coolidge", "hot cathode"],
  ["hot-cathode X-ray tube", "high vacuum", "independent control of current and voltage"])

q("INV-1928-CLICK-FOR-EACH-PARTICLE", I, 1928, 1925,
  "The Geiger-Müller counter: a thin wire in a gas-filled tube at high voltage, where each ionising particle sets off a full discharge.",
  "Geiger%E2%80%93M%C3%BCller_tube",
  "A charged particle passing through a gas leaves a trail of a few charged molecules. With a high enough voltage, each freed electron gains enough energy to free others, so the charge multiplies. Counters with a fine point inside a metal tube can count particles, but they are unreliable and count only those entering a small space near the point.",
  "How might a reliable counter for every particle that crosses a tube be made?",
  "stretch a fine wire along a gas-filled tube held near breakdown voltage, so each particle inside sets off a brief full discharge",
  ["fill the tube with water instead of gas, since water stops every particle and gives a flash of light that the eye can count from outside",
   "remove all gas from the tube, since a particle crossing an empty tube makes a much larger pulse than one crossing a tube full of gas",
   "join the wire to a battery of only a few volts, since a low voltage keeps the charge from spreading and so marks each particle cleanly"],
  "Hans Geiger and Walther Müller introduced the Geiger-Müller counter in 1928.",
  ["Geiger", "Müller", "Muller", "Geiger counter"],
  ["gas discharge counter", "avalanche multiplication", "every ionising particle counted"])

q("INV-1937-BUNCHED-BEAM-AMPLIFIER", I, 1937, 1935,
  "The Varian brothers' klystron: velocity modulation bunches an electron beam in one cavity so it gives up energy in a second, amplifying microwaves.",
  "Klystron",
  "Ordinary valves fail at very short waves, since the electrons take longer to cross from grid to plate than one swing of the wave. A hollow metal box, or cavity, rings at a very short wavelength set by its size. Electrons passing a gap in such a box are sped up or slowed down by the field across the gap.",
  "How might very short waves be made and amplified?",
  "pass a beam through one cavity so its electrons are sped up or slowed, let them gather into bunches, and draw energy from them in a second cavity",
  ["make the electrons cross the gap between grid and plate even faster with a much higher voltage, so that ordinary valves can work at any wavelength whatever",
   "use a large cavity instead of a small one, since a larger box rings at shorter waves and so needs no beam of electrons to amplify them",
   "send the waves along a solid copper rod, which amplifies them by itself when it is cooled, since cold copper gives out energy to the waves"],
  "Russell and Sigurd Varian invented the klystron in 1937.",
  ["klystron", "Varian", "velocity modulation"],
  ["velocity modulation", "electron bunching", "resonant cavities"])

q("INV-1962-GLOWING-CRYSTAL-JUNCTION", I, 1962, 1958,
  "Holonyak's visible-light semiconductor diode (GaAsP), the first practical visible LED.",
  "Light-emitting_diode",
  "In a junction of two kinds of semiconductor, a current drives electrons across, where they meet holes and give up energy. In silicon and germanium this energy goes into heat, but in some compounds of gallium it comes out as invisible infra-red light. Mixing gallium arsenide with gallium phosphide widens the energy gap of the crystal.",
  "What might a junction of the mixed crystal do when current passes?",
  "give out visible red light directly, since the wider gap makes each meeting give a larger parcel of energy",
  ["give out no light at all, since only a heated wire, never a cold crystal, can ever give visible light",
   "give out only more infra-red light, since the colour of light from a junction never depends on the crystal used",
   "give out X-rays, since a wider gap makes each meeting give so much energy that light is far too weak"],
  "Nick Holonyak Jr. made the first visible-light LED, of gallium arsenide phosphide, in 1962.",
  ["Holonyak", "LED", "light-emitting diode", "electroluminescence"],
  ["light-emitting diode", "band gap sets colour", "direct conversion of current to light"])
