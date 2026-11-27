# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Chemistry, batch 15 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

C = "chemistry"

q("CHE-1882-BLUE-TEST-FAILS-PURE-BENZENE", C, 1882, 1880,
  "Viktor Meyer's discovery of thiophene: the blue isatin test for benzene is given by an impurity in coal-tar benzene, not by benzene itself.",
  "Thiophene",
  "Benzene from coal tar, shaken with isatin and strong oil of vitriol, turns deep blue, and this colour is taken as the test for benzene. A chemist showing the test in a lecture used benzene made by heating benzoic acid with lime, and no blue colour appeared. The two benzenes boil at the same point and have the same formula.",
  "What might explain the failure of the test?",
  "the coal-tar benzene holds a little of another substance much like benzene, and it alone gives the blue colour",
  ["benzene made from benzoic acid is a different substance from coal-tar benzene, alike in formula and boiling point but with its atoms arranged otherwise",
   "traces of lime carried over from the heating spoil the strong acid, so that the made benzene is the same but the colour is held back",
   "the colour needs benzene that has long stood in light and air, as coal-tar benzene has, while fresh benzene from any source stays colourless"],
  "Viktor Meyer discovered thiophene in 1882 as the impurity in coal-tar benzene that gives the indophenin colour.",
  ["Meyer", "thiophene", "indophenin"],
  ["impurity in coal-tar benzene", "benzene-like sulphur compound", "the test detects the impurity"])

q("CHE-1890-NITROGEN-BONDS-POINT-IN-SPACE", C, 1890, 1888,
  "Hantzsch and Werner's explanation of oxime isomerism: the bonds of nitrogen point in fixed directions, so groups lie on either side of the C=N double bond.",
  "Arthur_Rudolf_Hantzsch",
  "Several oximes, made from aldehydes or ketones with hydroxylamine, have been found in two forms with the same formula and, as far as tests can show, the same joining of atoms, but with different melting points. One form can be turned into the other. The oximes hold a double bond between a carbon atom and a nitrogen atom.",
  "What might explain the two forms?",
  "the bonds of the nitrogen point in fixed directions in space, so the group on it may lie on one side of the double bond or the other",
  ["the two halves of the molecule are locked against turning about the single bond that joins them, and so are held fast in two different fixed positions",
   "one form is made of two molecules joined loosely together, which part from each other again whenever that form is melted or dissolved",
   "one form is the true oxime and the other is that oxime holding a trace of the parent ketone, which lowers its melting point"],
  "Arthur Hantzsch and Alfred Werner explained the isomerism of oximes in 1890 by the fixed spatial direction of the bonds of nitrogen.",
  ["Hantzsch", "Werner", "stereoisomer", "geometric isomer"],
  ["spatial direction of nitrogen bonds", "isomers about the carbon-nitrogen double bond", "stereochemistry of nitrogen"])

q("CHE-1903-ION-ADDS-NOT-THE-ACID", C, 1903, 1900,
  "Lapworth's mechanism of cyanohydrin formation: the cyanide ion, not prussic acid itself, adds to the ketone, so bases speed and acids stop the reaction.",
  "Arthur_Lapworth",
  "Prussic acid adds to camphorquinone and other ketones to give cyanohydrins. Pure prussic acid acts very slowly, over days or weeks, but a trace of potassium cyanide or of alkali makes the addition go in minutes, and a little strong mineral acid stops it almost entirely. In water, salts are split into charged parts, while prussic acid is split only very slightly.",
  "What might explain these effects?",
  "the charged cyanide part adds to the ketone first, and alkali gives more of it, but acid takes it away",
  ["the potassium itself joins the ketone and loosens it for the prussic acid to enter, so that a potassium salt of any kind would speed the addition",
   "the alkali first opens the ring of the ketone, and the opened chain then takes up the acid at once, while mineral acid closes the ring again",
   "a trace of the cyanide salt coats the glass and acts on the surface, so that the prussic acid adds only at the walls of the vessel"],
  "Arthur Lapworth showed in 1903 that cyanohydrin formation goes through addition of the cyanide ion, an early ionic reaction mechanism.",
  ["Lapworth", "nucleophile", "nucleophilic"],
  ["cyanide ion is the attacking agent", "base catalysis", "ionic reaction mechanism"])

q("CHE-1917-THREE-PARTS-JOIN-IN-WATER", C, 1917, 1914,
  "Robinson's one-step synthesis of tropinone from succinaldehyde, methylamine and acetonedicarboxylic acid in water at room temperature.",
  "Tropinone",
  "Tropinone, the parent of the alkaloids of belladonna and coca, has been built in the laboratory only by a route of some twenty steps with a tiny yield. Plants make such alkaloids in their watery sap at ordinary warmth. On paper, the molecule can be cut at a few bonds into three simple parts: a dialdehyde of four carbons, methylamine, and an acid derived from acetone.",
  "What might happen if the three parts are simply mixed in water?",
  "they join of themselves in a single step at room warmth, giving tropinone in fair yield as the plant itself may do",
  ["they give only a brown tar, since three such parts mixed together join at random and never close the double ring",
   "they give tropinone only when an extract of the living plant is added, since the double ring can be closed by a ferment of the sap alone",
   "they give a ring made of carbons alone, since the methylamine is driven off from the water at room warmth"],
  "Robert Robinson made tropinone in one step from succinaldehyde, methylamine and acetonedicarboxylic acid in 1917.",
  ["Robinson", "Willstätter", "Mannich", "biomimetic"],
  ["one-pot synthesis", "mild aqueous conditions", "biomimetic route"])

q("CHE-1933-STALE-SAMPLES-ADD-BACKWARDS", C, 1933, 1930,
  "Kharasch and Mayo's peroxide effect: traces of peroxides formed by air reverse the orientation of hydrogen bromide addition to allyl bromide.",
  "Morris_S._Kharasch",
  "Hydrogen bromide adds to allyl bromide to give a dibromopropane. Different workers report different products, some chiefly the one expected from Markovnikov's rule and others chiefly the other, and one worker's results can change from one week to the next. Samples of allyl bromide that have stood in air for some time most often give the unexpected product.",
  "What might explain the different results?",
  "air forms traces of an oxygen compound in the stored liquid, which reverses the addition, while pure samples kept from air obey the rule",
  ["stored samples take up moisture from the air, and the water in them reverses the addition, while samples kept perfectly dry obey the rule",
   "on standing, allyl bromide slowly turns into a second form with its bromine at the other end, which adds the other way",
   "the heat given out decides it, so that mixtures cooled in ice always give the expected product, whatever their age"],
  "Morris Kharasch and Frank Mayo showed in 1933 that peroxides reverse the addition of hydrogen bromide to alkenes (the peroxide effect).",
  ["Kharasch", "Mayo", "peroxide effect", "anti-Markovnikov", "free radical"],
  ["peroxide effect", "traces of peroxides reverse orientation", "radical chain addition"])
