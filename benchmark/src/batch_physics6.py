# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Physics, batch 6 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md.
Draft: every item needs author audit and the modern-control screen."""
from common import q

P = "physics"

q("PHY-1888-CLOUDY-FLOWING-CRYSTAL", P, 1888, 1880,
  "Reinitzer and Lehmann's discovery of liquid crystals in cholesteryl benzoate.",
  "Liquid_crystal",
  "A substance prepared from carrot extract has two melting points. At the first it melts into a cloudy liquid that flows freely, and at a higher temperature the cloudy liquid suddenly turns clear. Seen through crossed polarising prisms, the cloudy liquid brightens the field, as crystals do and ordinary liquids do not.",
  "What might the cloudy liquid be?",
  "a new state of matter between solid and liquid, that flows like a liquid while its molecules keep an order like those of a crystal",
  ["a mixture of two substances, one melting at the lower and one at the higher temperature, the cloudiness being the unmelted part",
   "a liquid holding tiny crystals of an impurity in suspension, which dissolve at the higher temperature and so clear the liquid",
   "a liquid in the course of breaking down by heat, the cloudiness being the new substances formed as the old one decomposes"],
  "Friedrich Reinitzer and Otto Lehmann identified the liquid-crystal state in 1888.",
  ["liquid crystal", "Reinitzer", "Lehmann", "mesophase"],
  ["liquid crystal", "ordered fluid", "state between solid and liquid"])

q("PHY-1889-LINES-DOUBLE-AND-MERGE", P, 1889, 1880,
  "Pickering's discovery of the spectroscopic binary Mizar A, whose lines double periodically.",
  "Binary_star",
  "Photographs of the spectrum of a bright star show that its dark lines are sometimes single and sometimes doubled, the change repeating every few days. The star looks single in the largest telescopes. A source moving toward us has its lines moved toward the violet, and one moving away has them moved toward the red.",
  "What might cause the lines to double and merge?",
  "the star is two stars too close to be seen apart, circling each other so that their lines part and then rejoin",
  ["the star swells and shrinks every few days, so the near and far sides of its surface move apart and give two sets of lines",
   "the star is crossed every few days by a cloud of gas between us and it, which adds a second set of lines beside its own",
   "the star's light passes through a strong magnetic field near the earth every few days, which splits each line in two"],
  "Edward Pickering found the first spectroscopic binary, Mizar A, in 1889.",
  ["spectroscopic binary", "Pickering", "Mizar"],
  ["binary star", "Doppler shift of orbiting stars", "periodic line doubling"])

q("PHY-1902-SPEED-SET-BY-COLOUR", P, 1902, 1899,
  "Lenard's finding that the energy of photoelectrons depends on the light's frequency, not its intensity.",
  "Philipp_Lenard",
  "Ultraviolet light falling on a clean metal plate in a vacuum drives off negative particles of the kind found in cathode rays. The speed of the particles can be measured by the opposing voltage needed to stop them. On the wave theory, a brighter light shakes the particles more strongly.",
  "How might the speed of the particles depend on the light?",
  "the speed does not depend on the brightness at all; brighter light gives more particles, and only light of shorter wavelength gives faster ones",
  ["the speed grows steadily with the brightness of the light, a brighter light shaking the particles harder and so throwing them off very much faster",
   "the speed is the same for every kind of light and every brightness, the light only loosening particles that leave by their own heat",
   "the speed grows with the time the light has been shining, the particles gathering energy slowly until they leave with a full charge"],
  "Philipp Lenard showed in 1902 that photoelectron energy is independent of light intensity.",
  ["Lenard", "photoelectric", "photon", "work function"],
  ["energy independent of intensity", "number of electrons grows with intensity", "energy depends on frequency"])

q("PHY-1904-LINES-THAT-DO-NOT-MOVE", P, 1904, 1899,
  "Hartmann's discovery of stationary calcium lines in the spectrum of delta Orionis: interstellar gas.",
  "Interstellar_medium",
  "The lines in the spectrum of a double star shift back and forth as its two stars circle each other. In one such star the lines of calcium do not shift at all, while all the star's other lines shift as expected, and the calcium lines are much narrower than the rest.",
  "What might the unmoving lines come from?",
  "a thin gas spread through space between us and the star, which adds narrow lines that do not share the stars' motion",
  ["the air of the earth itself, which holds enough calcium dust to add its own lines to the light of every star seen through it",
   "a third star, too faint to see, which circles far from the pair and moves so slowly that its calcium lines seem not to move",
   "the spectrograph itself, whose glass holds calcium that adds its own lines to the starlight passing through the instrument"],
  "Johannes Hartmann discovered stationary calcium lines from interstellar gas in 1904.",
  ["interstellar", "Hartmann"],
  ["interstellar gas", "stationary absorption lines", "matter between the stars"])

q("PHY-1914-SMEARED-BETA-SPEEDS", P, 1914, 1913,
  "Chadwick's discovery that beta rays have a continuous energy spectrum.",
  "Beta_decay",
  "The alpha rays of each radioactive substance leave it with one fixed speed. Photographs of beta rays bent by a magnet have shown a few sharp lines, suggesting that beta rays too come out with a few fixed speeds. A counter of single particles placed behind a slit can now count the beta rays bent through each angle.",
  "What might such counting show about the beta rays of one substance?",
  "they come out with every speed over a wide, continuous spread, the sharp lines being only a small extra part on top",
  ["they come out with only a few fixed speeds, as the sharp lines show, and with no speeds at all in between them",
   "they come out all with one single fixed speed, as alpha rays do, the lines showing only faults in the photographs",
   "they come out with speeds that change from hour to hour, the substance giving fast rays when fresh and slow later"],
  "James Chadwick showed in 1914 that beta rays have a continuous energy spectrum.",
  ["Chadwick", "continuous spectrum", "neutrino"],
  ["continuous beta spectrum", "beta particles have a range of energies", "line spectrum is secondary"])

q("PHY-1939-THE-RARE-URANIUM-SPLITS", P, 1939, 1938,
  "Bohr and Wheeler's prediction, confirmed by Nier and colleagues in 1940, that uranium-235 is the isotope that fissions with slow neutrons.",
  "Uranium-235",
  "Uranium struck by neutrons has been found to split into two lighter nuclei. Natural uranium is a mixture of a common heavy kind with a rare lighter kind, less than one part in a hundred. Slow neutrons cause splitting more readily than fast ones, and a nucleus with an odd number of particles gains more energy when it takes up a neutron.",
  "Which kind of uranium nucleus might split when struck by slow neutrons?",
  "the scarce one, whose odd count of particles helps it split while the plentiful one needs faster neutrons",
  ["the common heavy kind, since natural uranium holds far more of it and its larger nucleus is less firmly held together",
   "both kinds equally, since splitting by neutrons depends only on the charge of a uranium nucleus whatever its weight",
   "neither kind, the splitting coming from a small amount of thorium that is always mixed with natural uranium"],
  "Niels Bohr and John Wheeler argued in 1939 that uranium-235 is the isotope that fissions with slow neutrons.",
  ["uranium-235", "U-235", "235", "Bohr", "Wheeler"],
  ["uranium-235 fissions with slow neutrons", "odd-even effect", "isotope dependence of fission"])
