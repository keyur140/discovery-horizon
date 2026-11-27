# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Chemistry, batch 24 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

C = "chemistry"


q("CHE-1887-SAME-SIDE-OF-THE-DOUBLE-BOND", C, 1887, 1880,
  "Wislicenus's explanation of maleic and fumaric acids as geometric (cis-trans) isomers, using van 't Hoff's tetrahedra joined at a double bond.",
  "Johannes_Wislicenus",
  "Two acids, one made from the acid of apples and one found in plants, have the same make-up and the same chain of four carbons, with a double bond in the chain. Gentle heating turns the first readily into an anhydride, its two acid groups joining with loss of water, while the second forms one only after being changed into the first. Carbon has been pictured as the centre of a tetrahedron, with two such tetrahedra sharing an edge at a double bond, so that they cannot turn freely.",
  "What might explain the difference between the two acids?",
  "the two acid groups lie on the same side of the rigid double bond in the first acid and on opposite sides in the second",
  ["the first acid holds a molecule of water bound loosely inside it, which leaves on heating and lets the acid groups join, while the second is quite dry",
   "the double bond lies between different carbons in the two acids, next to one end in the first and in the middle in the second, so the acid groups lie at different distances",
   "the first acid is merely the second with a trace of some impurity that speeds the change"],
  "Johannes Wislicenus explained maleic and fumaric acids in 1887 as geometric isomers about a rigid double bond.",
  ["Wislicenus", "cis", "trans", "geometric isomer", "maleic", "fumaric"],
  ["cis-trans isomerism", "restricted rotation about a double bond", "groups on the same side react together"])

q("CHE-1886-MADE-ALKALOID-SPLIT-IN-TWO", C, 1886, 1884,
  "Ladenburg's synthesis of coniine, the first synthetic alkaloid: the inactive synthetic base was resolved with tartaric acid, one form matching natural coniine.",
  "Coniine",
  "The poison of hemlock, a simple base with a ring holding one nitrogen and a short side chain, turns the plane of polarised light to the right. A base with the same make-up and the same ring and chain has now been built from coal-tar materials, but it does not turn polarised light at all. Inactive acids have been parted into two mirror-image forms by crystallising their salts with natural active bases.",
  "What might be done with the made base?",
  "crystallise its salt with the active acid of grapes, which parts it into two forms, one of them the same as the poison",
  ["heat it strongly with acid, which turns the whole of it into the right-turning form, matching the poison",
   "give it up, since a base made from coal tar always differs from the plant's, lacking a vital force",
   "pass it through living hemlock leaves, the only place where it can gain its power to turn light"],
  "Albert Ladenburg synthesised coniine in 1886 and resolved it with tartaric acid, the first synthesis of an alkaloid.",
  ["Ladenburg", "coniine", "resolution", "racemic"],
  ["synthetic product is a racemate", "resolution with an optically active acid", "first synthetic alkaloid"])

q("CHE-1885-ONE-EARTH-SPLITS-INTO-TWO", C, 1885, 1880,
  "Auer von Welsbach's separation of 'didymium' by fractional crystallisation of the ammonium double nitrates into two elements, praseodymium (green) and neodymium (rose).",
  "Praseodymium",
  "A rare earth long taken for a single element gives salts of a soft lilac colour and a set of dark absorption lines in its spectrum. In samples from different minerals, the strengths of these lines relative to one another are not the same. Salts that differ only slightly in how readily they dissolve can be parted by crystallising them over and over, each crop taking a little more of the less soluble one.",
  "What might many rounds of crystallising its double salts with ammonium nitrate show?",
  "the crops part slowly into a green salt and a rose one, each with its own share of the lines, so the earth is a mixture of two new elements",
  ["every crop stays the same lilac colour with the same lines, the varying strengths coming only from the different minerals",
   "the crops part into lilac salts and colourless ones, the colour and the lines all belonging to an impurity of iron",
   "the crops grow steadily darker, since repeated crystallising builds up the lilac colour, until the salt is black"],
  "Carl Auer von Welsbach split didymium into praseodymium and neodymium by fractional crystallisation in 1885.",
  ["Welsbach", "Auer", "praseodymium", "neodymium"],
  ["fractional crystallisation", "an 'element' shown to be a mixture", "two new rare earths"])

q("CHE-1960-NUCLEIC-BASE-FROM-CYANIDE", C, 1960, 1957,
  "Oró's synthesis of adenine from concentrated ammonium cyanide solution, a prebiotic route to a nucleic acid base.",
  "Joan_Or%C3%B3",
  "Electric sparks passed through methane, ammonia, hydrogen and water give amino acids, and hydrogen cyanide is among the chief products. The bases of the nucleic acids are flat rings rich in nitrogen, and the make-up of one of them, adenine, is just that of five molecules of hydrogen cyanide put together. A strong solution of ammonium cyanide in water is heated gently for some days.",
  "What might be found among the products?",
  "a small but clear yield of adenine, built up from cyanide units in the warm water",
  ["amino acids alone, since the bases of the nucleic acids can be built only inside living cells, where enzymes join the sugar and phosphate to them first",
   "only a dark tar of mixed matter, the cyanide simply breaking down",
   "urea alone, the cyanide joining with water and ammonia"],
  "Joan Oró showed in 1960 that adenine forms from concentrated ammonium cyanide solutions.",
  ["Oró", "Oro", "prebiotic"],
  ["adenine from hydrogen cyanide", "non-biological synthesis of a nucleic acid base", "origin of life chemistry"])

q("CHE-1967-ACID-RAIN-CROSSES-THE-SEA", C, 1967, 1963,
  "Odén's demonstration that acid precipitation in Scandinavia had increased and was caused by sulphur emissions carried long distances from Britain and central Europe.",
  "Svante_Od%C3%A9n",
  "Lakes and rivers in southern Scandinavia are growing more acid, and salmon and trout are vanishing from some of them, though the region has little industry. A network of stations across northern Europe has been sampling the chemistry of rain and snow since the 1950s. The burning of coal and oil in Britain and central Europe gives off great amounts of sulphur dioxide, and the winds over Scandinavia often blow from those regions.",
  "What might the records of rain show?",
  "the rain itself has grown steadily more acid over the years, most of all when the winds come from the far industrial regions, so the acid travels hundreds of miles",
  ["the rain over Scandinavia stays as mild as ever, the acid in the lakes rising instead from rotting needles on the forest floor",
   "the rain is acid only within a few miles of each chimney, since gases of sulphur fall out of the air quickly, close to home",
   "the rain is growing less acid each year, as the sea salt blown in from the ocean neutralises it"],
  "Svante Odén showed in 1967 that acid precipitation over Scandinavia was increasing and came from sulphur emissions carried from distant industrial regions.",
  ["Odén", "Oden", "long-range transport"],
  ["acidification of precipitation", "long-range transport of sulphur", "trend in rain acidity"])

q("CHE-1962-JELLYFISH-GLOW-WAITS-FOR-CALCIUM", C, 1962, 1960,
  "Shimomura, Johnson and Saiga's isolation of aequorin, a photoprotein from the jellyfish Aequorea that emits light on binding calcium, without a separate luciferase.",
  "Aequorin",
  "Glowing animals such as fireflies make light by an enzyme acting on a small fuel molecule with oxygen, and a cold extract holding the enzyme, mixed with a boiled extract holding the fuel, lights up. For a glowing jellyfish of the Pacific coast this test fails. Its extract, made with a substance that binds calcium, stays dark, but it flashes brightly as soon as sea water is added, even with little oxygen present.",
  "What might be found to make the light?",
  "a single protein that holds its fuel and oxygen bound ready inside it, and gives off its flash as soon as calcium from the sea water joins it",
  ["glowing bacteria living in the jellyfish's tissues, which wake and shine when they meet the salt of the sea",
   "a small fuel molecule that burns with the oxygen in sea water by itself, wholly unaided",
   "sunlight stored in the jellyfish's skin by day, which sea water sets free again as a glow"],
  "Osamu Shimomura and colleagues isolated aequorin in 1962, a protein that emits light when it binds calcium.",
  ["Shimomura", "aequorin", "photoprotein", "green fluorescent protein", "GFP"],
  ["calcium-triggered light emission", "photoprotein with bound fuel", "no separate enzyme needed"])
