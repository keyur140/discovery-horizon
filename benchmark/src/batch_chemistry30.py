# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Chemistry, batch 30 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

C = "chemistry"



q("CHE-1887-ALKOXIDE-JOINS-TWO-ESTERS", C, 1887, 1886,
  "Claisen's ester condensation (1887): sodium ethoxide, not metallic sodium, is the agent that condenses two molecules of ethyl acetate to acetoacetic ester.",
  "Claisen_condensation",
  "Ethyl acetate warmed with metallic sodium gives the sodium compound of acetoacetic ester, a new link between carbon atoms being formed between two acetate units, and alcohol is set free. Ester as bought always holds a little alcohol, and the change goes badly when the ester has first been carefully dried and freed of alcohol. Sodium and alcohol together give sodium ethylate.",
  "What might the true agent of the joining be?",
  "the sodium ethylate made from the alcohol present, which alone brings about the change",
  ["the metallic sodium itself, which takes hydrogen from the ester and joins the fragments, the alcohol only helping it to dissolve",
   "the hydrogen gas set free from the sodium, which reduces one acetate unit so that it can join the other",
   "traces of water in the alcohol, which split the ester so that its acid joins the next"],
  "Ludwig Claisen showed in 1887 that sodium ethoxide brings about the condensation of esters (Claisen condensation).",
  ["Claisen", "Claisen condensation", "ethoxide", "enolate"],
  ["base-catalysed ester condensation", "alkoxide as the condensing agent"])

q("CHE-1926-PROTEIN-SPUN-TO-ONE-WEIGHT", C, 1926, 1925,
  "Svedberg's ultracentrifuge (1926) showed haemoglobin sediments with a single sharp boundary: proteins are molecules of one definite, very large mass (about 68,000).",
  "The_Svedberg",
  "Many chemists hold that dissolved proteins are loose colloidal clumps whose weights mean little. A new centrifuge spins a small cell of solution so fast that the force is many thousand times that of gravity, and the boundary of the sinking substance can be photographed as it moves down the cell; a boundary that spreads as it moves means particles of many sizes.",
  "What might a solution of purified haemoglobin show?",
  "a single sharp boundary with every particle sinking alike, as molecules of one definite and very large weight",
  ["two sharp boundaries, the haemoglobin parting under the great force into its colourless protein and its red iron-bearing part",
   "a boundary that rises instead of sinking, the protein becoming lighter than water once its water of combination is spun out",
   "a still boundary, the particles being far too light for any force to drive them"],
  "The Svedberg showed in 1926 with the ultracentrifuge that haemoglobin is a monodisperse molecule of definite mass.",
  ["Svedberg", "ultracentrifuge", "sedimentation coefficient", "monodisperse", "68,000"],
  ["proteins as molecules of definite mass", "ultracentrifuge sedimentation"])

q("CHE-1912-ALLYL-ETHER-MOVES-ONTO-THE-RING", C, 1912, 1911,
  "The Claisen rearrangement (1912): allyl phenyl ethers heated near 200 degrees rearrange to ortho-allylphenols, the allyl group attaching by its far end.",
  "Claisen_rearrangement",
  "Phenols are made into ethers by joining an alkyl group to their oxygen, and such ethers stand heating well. When the group joined is allyl, carrying a double bond one carbon away from the oxygen, the ether heated to about two hundred degrees changes into a substance of the same formula that dissolves in alkali like a phenol.",
  "What might the new substance be?",
  "a phenol bearing the allyl unit on a ring carbon next to the oxygen, its ends having swapped so that the old far end is attached",
  ["the same ether bent into a ring, its double bond closing back onto the oxygen to make a second ring beside the first",
   "phenol and a doubled allyl compound, the ether split apart by the heat and its two pieces then joined anew",
   "an acid formed as the oxygen moves over into the allyl group, its double bond becoming a carbonyl group"],
  "Ludwig Claisen found in 1912 that allyl aryl ethers rearrange on heating to ortho-allylphenols (Claisen rearrangement).",
  ["Claisen", "Claisen rearrangement", "sigmatropic", "[3,3]"],
  ["Claisen rearrangement", "ortho-allylphenol"])

q("CHE-1913-ZINC-AMALGAM-STRIPS-THE-OXYGEN", C, 1913, 1912,
  "The Clemmensen reduction (1913): amalgamated zinc and concentrated hydrochloric acid reduce the carbonyl group of ketones directly to a methylene group.",
  "Clemmensen_reduction",
  "Ketones are readily reduced to secondary alcohols, but turning the carbonyl group of a ketone straight into a plain CH2 group, as is wanted in making hydrocarbons from ketones, has needed several steps with poor yields. Zinc whose surface is coated with mercury gives off hydrogen in strong hydrochloric acid only slowly, so the metal surface stays active for a long time.",
  "What might happen when a ketone is boiled with such zinc and strong hydrochloric acid?",
  "the carbonyl oxygen is removed entirely and the ketone becomes the hydrocarbon with a CH2 group in its place, in good yield",
  ["the ketone is reduced only as far as the secondary alcohol, which the acid then turns into an olefin",
   "the acid adds chlorine to the ketone's carbon, giving a chloride that the zinc leaves untouched",
   "the ketone is split at its carbonyl group into two smaller hydrocarbons"],
  "Erik Clemmensen found in 1913 that amalgamated zinc and hydrochloric acid reduce ketones directly to hydrocarbons.",
  ["Clemmensen", "Clemmensen reduction", "methylene"],
  ["carbonyl to methylene reduction", "amalgamated zinc"])

q("CHE-1912-AMINE-AND-FORMALDEHYDE-JOIN-KETONE", C, 1912, 1911,
  "The Mannich reaction (1912): a ketone with an alpha hydrogen, formaldehyde and a secondary amine hydrochloride give a beta-aminoketone (Mannich base).",
  "Mannich_reaction",
  "Formaldehyde joins readily with amines such as dimethylamine. Ketones like acetone carry hydrogen atoms on the carbon next to the carbonyl that are loosened enough to take part in condensations. A ketone, formaldehyde and the hydrochloride of a secondary amine are warmed together in alcohol.",
  "What might be formed?",
  "a basic ketone, the amine joined through a single CH2 to the carbon beside the carbonyl",
  ["a resin of formaldehyde and the ketone alone, the amine salt only speeding the hardening as an acid would on the carbonyl, and staying unchanged",
   "an amide, the amine taking the place of one side of the ketone",
   "the ketone with a plain methyl group added, the amine carrying off the oxygen"],
  "Carl Mannich described in 1912 the aminomethylation of ketones by formaldehyde and amine salts, giving beta-aminoketones.",
  ["Mannich", "Mannich base", "Mannich reaction", "iminium", "aminomethylation"],
  ["aminomethylation", "beta-aminoketone"])

q("CHE-1940-SIX-ATOM-CHAIN-SHUFFLES-ITS-BOND", C, 1940, 1939,
  "The Cope rearrangement (1940): 1,5-dienes isomerise on heating as the 3,4 bond breaks and a new 1,6 bond forms, shifting both double bonds.",
  "Cope_rearrangement",
  "An allyl ether of a phenol, when heated, moves its allyl group from the oxygen onto a carbon, the far end of the group becoming the joined end. In certain compounds made from malonic and cyanoacetic esters, an allyl group and a second double bond sit on the same carbon, so that a row of six carbons carries a double bond at each end. Such a compound is distilled at about one hundred and fifty degrees.",
  "What might happen to it?",
  "it turns into an isomer as the bond between the third and fourth carbons breaks and a new one forms between the ends, the double bonds shifting inward",
  ["it loses its allyl group as propylene gas on heating, leaving the ester behind carrying only a single double bond in the remaining chain",
   "the two double bonds join each other into a ring of four carbons, the chain of six carbons closing back on itself as it is heated",
   "it distils over unchanged, bonds between carbon atoms being far too strong to shift at so mild a heat as one hundred and fifty degrees"],
  "Arthur Cope found in 1940 that 1,5-dienes rearrange on heating (Cope rearrangement).",
  ["Cope", "Cope rearrangement", "sigmatropic", "Hardy"],
  ["Cope rearrangement", "1,5-diene isomerisation"])
