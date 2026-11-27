# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Chemistry, batch 10 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md.
Draft: every item needs author audit and the modern-control screen."""
from common import q

C = "chemistry"

q("CHE-1922-COLLISIONS-ENERGISE-WAITING-MOLECULES", C, 1922, 1920,
  "Lindemann's mechanism for unimolecular reactions: molecules are energised by collisions and then wait before reacting, so the rate falls off at low pressure.",
  "Lindemann_mechanism",
  "Some gases break up at a rate proportional to the amount present, as if each molecule broke up by itself, with no need to meet another. If molecules gained the needed energy by collisions, the rate ought to depend on the square of the amount. It has been suggested instead that the energy comes from heat radiation from the walls.",
  "How might collisions still supply the energy?",
  "a molecule energised by a collision waits for some time before breaking up, so at high pressures collisions keep pace, but at low pressures the rate falls",
  ["a molecule can never be energised by collisions, so the energy must come from heat radiation alone, and the rate is the same at any pressure",
   "a molecule breaks up at the very instant it is struck, so the rate must always depend on the square of the amount at every pressure",
   "a molecule takes its energy from the walls of the vessel by touching them, so the rate depends only on the size of the vessel used"],
  "Frederick Lindemann proposed the collisional activation mechanism for unimolecular reactions in 1922.",
  ["Lindemann", "Hinshelwood", "unimolecular"],
  ["collisional activation", "time lag before reaction", "fall-off at low pressure"])

q("CHE-1929-MIRRORS-EATEN-BY-FREE-GROUPS", C, 1929, 1925,
  "Paneth and Hofeditz's demonstration of free methyl radicals using the removal of metallic lead mirrors.",
  "Friedrich_Paneth",
  "It has long been argued whether groups such as methyl, made of one carbon and three hydrogens, can exist free even for a moment. Vapour of lead tetramethyl carried quickly through a heated glass tube by hydrogen leaves a mirror of lead at the hot spot. A second lead mirror placed further downstream disappears when the tube is heated upstream of it.",
  "What might remove the second mirror?",
  "free methyl groups set loose at the hot spot, which live for a small fraction of a second, carried downstream to join with the lead",
  ["the hydrogen carried downstream, which dissolves a lead mirror placed further down the glass tube once the tube is heated anywhere upstream",
   "the heat carried downstream by the moving vapour, which melts the second lead mirror away from the glass, since lead melts at a low heat",
   "light given out at the heated spot of the tube, which shines downstream and drives the second mirror off the glass as lead vapour"],
  "Friedrich Paneth and Wilhelm Hofeditz demonstrated free methyl radicals with lead mirrors in 1929.",
  ["Paneth", "Hofeditz", "free radical", "radical"],
  ["free radicals exist", "short-lived methyl radicals", "mirror removal technique"])

q("CHE-1933-MADE-VITAMIN-WORKS-THE-SAME", C, 1933, 1932,
  "Reichstein's (and Haworth's) synthesis of ascorbic acid, identical to and as effective as the natural vitamin C.",
  "Vitamin_C",
  "The substance in lemons and peppers that prevents scurvy has been isolated as a pure crystalline acid of six carbons, and its structure has been worked out. Chemists now attempt to build the same acid from grape sugar by a series of ordinary laboratory reactions, with no living thing involved. Some still doubt that a substance made in a flask can act as the one made by a living plant.",
  "What might be found if the made substance is tested?",
  "it is identical to the natural acid in every chemical and physical property and cures scurvy in guinea pigs just as well",
  ["it is identical in its chemistry but does nothing against scurvy, since only the substance made by a plant is active",
   "it cures scurvy only when mixed with lemon juice, since the made acid needs a living helper from the fruit to work in the body",
   "it is a mirror form of the natural acid, since flask reactions can make only the mirror forms of plant substances"],
  "Tadeus Reichstein synthesised ascorbic acid in 1933, independently of Norman Haworth.",
  ["Reichstein", "Haworth", "ascorbic acid", "vitamin C"],
  ["synthetic vitamin identical to natural", "total synthesis of ascorbic acid", "biological activity of synthetic product"])

q("CHE-1940-METHYL-CHLORIDE-OVER-HOT-SILICON", C, 1940, 1938,
  "Rochow's direct process: methyl chloride passed over heated silicon with copper gives methylchlorosilanes for silicone manufacture.",
  "Direct_process",
  "Compounds in which silicon carries methyl groups and chlorine can be turned with water into oily and rubbery substances that resist heat far better than any carbon compound. They are now made by the magnesium method, step by step, using ether, which is slow, dangerous and costly. Copper is known to help reactions of halides with metals.",
  "How might these silicon compounds be made cheaply in quantity?",
  "pass methyl chloride gas over heated silicon mixed with copper, giving the methyl silicon chlorides in one step",
  ["pass methane over heated silicon in bright sunlight, which joins the carbon to the silicon and leaves the chlorine behind",
   "dissolve silicon in hydrochloric acid with methyl alcohol, since silicon dissolves easily in acids and joins the methyl group",
   "melt sand with charcoal and salt in an arc furnace, which gives the methyl silicon chlorides as a vapour from the melt"],
  "Eugene Rochow discovered the direct process for methylchlorosilanes in 1940.",
  ["Rochow", "direct process", "Müller-Rochow", "silicone"],
  ["direct synthesis", "copper-catalysed reaction of silicon with methyl chloride", "organosilicon production"])

q("CHE-1951-THREE-LINES-FROM-ALCOHOL", C, 1951, 1949,
  "The NMR chemical shift: Arnold, Dharmatti and Packard resolved three proton lines in ethanol (CH3, CH2, OH) in intensity ratio 3:2:1.",
  "Chemical_shift",
  "Atomic nuclei of hydrogen held in a strong magnetic field absorb radio waves of one sharp frequency, which is used to measure magnetic fields with great accuracy. The electrons around a nucleus are known to screen it slightly from the outside field. With a very uniform magnet, the absorption of ordinary ethyl alcohol is examined closely.",
  "What might be seen?",
  "three separate lines, one for each kind of hydrogen in the molecule with strengths in the ratio of three to two to one",
  ["one single line only, since every hydrogen nucleus in every molecule absorbs at exactly the same frequency in the magnet's field",
   "two lines only, one for the hydrogens of the alcohol and one for those of the water that is always mixed in the alcohol",
   "a single broad smear, since the liquid's molecules tumble so fast that every sharp absorption is blurred away into it"],
  "James Arnold, S. S. Dharmatti and Martin Packard resolved the three proton signals of ethanol in 1951.",
  ["chemical shift", "NMR", "Arnold", "Packard"],
  ["chemical shift", "proton NMR distinguishes chemical environments", "signal intensity proportional to number of protons"])
