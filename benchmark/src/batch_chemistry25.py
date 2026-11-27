# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Chemistry, batch 25 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

C = "chemistry"


q("CHE-1948-NEIGHBOUR-GROUP-HOLDS-THE-SHAPE", C, 1948, 1945,
  "Winstein's neighbouring-group participation: a nearby group with lone pairs displaces the leaving group internally, accelerating the reaction and, by a double inversion through a bridged intermediate, giving retention of configuration.",
  "Neighbouring_group_participation",
  "When a group is replaced on a carbon atom by the usual slow one-step route, the new group enters from the side opposite the old one, inverting the arrangement at that carbon. Some compounds, with a bromine or an acetate group on the carbon next door, react hundreds of times faster than expected, and their products keep the original arrangement at the reacting carbon. Such neighbouring groups hold lone pairs of electrons.",
  "What might explain both the speed and the kept arrangement?",
  "the neighbouring group itself pushes out the leaving group from behind to form a bridged ring that the newcomer opens from behind again, two inversions restoring the start",
  ["the reaction passes through a flat carbon ion that lives long enough for the newcomer to choose the same side it left, which also makes it fast",
   "the neighbouring group draws electrons away from the reacting carbon so strongly that the old group simply falls off and the newcomer takes its exact place",
   "the solvent forms a cage around the molecule that holds the old group's place open, the newcomer slipping into the same hole"],
  "Saul Winstein showed in 1948 that neighbouring groups speed substitution and give retention through a bridged intermediate.",
  ["Winstein", "neighbouring group participation", "neighboring group participation", "anchimeric", "bromonium", "acetoxonium"],
  ["internal displacement", "bridged intermediate", "double inversion gives retention"])

q("CHE-1947-WHITE-POWDER-TURNS-ACIDS-TO-ALCOHOLS", C, 1947, 1945,
  "Finholt, Bond and Schlesinger's lithium aluminium hydride, which in ether reduces esters and carboxylic acids smoothly to alcohols at room temperature.",
  "Lithium_aluminium_hydride",
  "To turn an ester or an acid into the matching alcohol, chemists boil it with sodium metal in alcohol or press hydrogen on it over a catalyst at great heat and pressure, both harsh and wasteful. A new white solid, made from lithium hydride and aluminium chloride in ether, holds hydrogen bound to aluminium and dissolves in dry ether. It reacts violently with water, giving off hydrogen.",
  "What might a solution of the new solid in ether do to esters and acids?",
  "turn them smoothly into the matching alcohols at room warmth, which are then freed by adding water with care",
  ["leave them unchanged, since a hydride that reacts so violently with water spends all its hydrogen on traces of moisture before it can touch them",
   "break the molecules apart into their separate carbons, giving off marsh gas and leaving behind a black tar of aluminium and lithium",
   "join them into long chains, the aluminium acting as a link between molecules"],
  "A. E. Finholt, A. C. Bond and H. I. Schlesinger reported lithium aluminium hydride in 1947 and its mild reduction of esters and acids to alcohols.",
  ["Schlesinger", "Finholt", "LiAlH4", "lithium aluminium hydride", "lithium aluminum hydride"],
  ["complex metal hydride", "mild reduction to alcohols", "hydride transfer"])

q("CHE-1944-SHARED-OUT-ALONG-MANY-TUBES", C, 1944, 1941,
  "Craig's countercurrent distribution: many successive liquid-liquid partitions along a train of tubes separate substances whose partition coefficients differ only slightly.",
  "Countercurrent_distribution",
  "Two liquids that do not mix, shaken together with a dissolved substance, share it between them in a fixed ratio that differs from one substance to another, but when two substances have nearly the same ratio, one shaking parts them hardly at all. A long row of tubes can be arranged so that the upper layer of each is moved on to the next tube after every shaking, while fresh lower liquid stays behind.",
  "What might many such transfers along the row do to a mixture of two similar substances?",
  "spread each substance into its own hump along the row, the humps drawing apart as the transfers go on",
  ["leave the two mixed in the same ratio in every tube, since repeated shaking only repeats what one shaking does when the ratios are close",
   "carry both substances together to the far end of the row, where they gather as one mixed band, every transfer moving them along equally",
   "slowly change the two substances into one another, the shaking supplying the work, until a single pure substance is left in every tube"],
  "Lyman Craig introduced countercurrent distribution in 1944, separating substances with nearly equal partition ratios.",
  ["Craig", "countercurrent", "counter-current"],
  ["repeated partition", "small differences multiplied", "separation of similar substances"])

q("CHE-1904-VALENCES-ADD-TO-EIGHT", C, 1904, 1900,
  "Abegg's rule: the sum of an element's maximum positive valence and its negative valence is eight, related to the stability of the inert-gas arrangement.",
  "Abegg%27s_rule",
  "Many elements show two kinds of combining power: a positive one toward oxygen and a negative one toward hydrogen or metals. Chlorine joins one hydrogen and in its highest oxide acts with a positive power of seven, sulphur shows two and six, phosphorus three and five, and carbon four and four. The inert gases form no compounds and stand between the strongly negative and strongly positive elements.",
  "What rule might the two powers follow?",
  "the two numbers for each element sum to eight, a pattern tied to where the inert gases sit",
  ["the two powers are set by the weight of the atom alone, rising steadily with it, so that the heaviest elements always hold the largest powers",
   "the two powers differ by exactly the number of the element's row in the table, which is why they stand further apart in each heavier row",
   "the two powers always add up to ten, the inert gases having powers of five"],
  "Richard Abegg stated in 1904 that an element's highest positive and its negative valence add up to eight.",
  ["Abegg", "Abegg's rule", "octet"],
  ["valences sum to eight", "link to inert-gas stability", "positive and negative valence"])

q("CHE-1907-RESIN-HARDENED-UNDER-PRESSURE", C, 1907, 1905,
  "Baekeland's Bakelite: a phenol-formaldehyde resin made by stopping the reaction at an intermediate stage, then curing it with filler under heat and pressure to suppress bubbling.",
  "Bakelite",
  "Phenol and formaldehyde react on heating to give resins, but the products are either soft, sticky gums or hard masses full of bubbles that crack, since water and gas are given off as the resin sets. The reaction can be stopped early to give a liquid or a fusible solid that still holds the power to set further.",
  "How might a hard, sound, useful material be made from them?",
  "take the half-reacted resin mixed with wood flour and finish the hardening in a heated vessel under strong pressure, which keeps the bubbles from forming",
  ["add a great deal of strong acid so the reaction runs to completion in seconds, before any water or gas can be formed, and pour the fluid into moulds where it sets glassy and clear",
   "melt the hard masses again and again, each melting driving out more gas until the resin flows clear",
   "mix the gum with rubber and sulphur and vulcanise it, as hard rubber is made"],
  "Leo Baekeland patented Bakelite in 1907, curing a partly reacted phenol-formaldehyde resin under heat and pressure.",
  ["Baekeland", "Bakelite", "Bakelizer"],
  ["thermosetting resin", "staged reaction", "curing under heat and pressure"])

q("CHE-1917-LONG-LIVED-PARENT-OF-ACTINIUM", C, 1917, 1913,
  "Hahn and Meitner's (and Soddy and Cranston's) discovery of protactinium-231, the long-lived parent of actinium, separated from pitchblende residues with tantalum as carrier.",
  "Protactinium",
  "Actinium, found in ores of uranium always in the same small proportion to the uranium, loses half its activity in some twenty years, so it must be made steadily from some long-lived parent. The displacement rules place this parent in the empty space between thorium and uranium in the table, where it should resemble tantalum. A short-lived body in that place has been found, lasting about a minute, far too brief to be the parent.",
  "Where might the parent of actinium be found, and what might it be?",
  "in the residues of uranium ore, carried along with tantalum added to them, a long-lived form of element 91 giving off heavy rays",
  ["in the air above uranium ores, as a heavy gas that seeps out of the rock and settles as actinium on everything it touches, like the emanation of radium",
   "actinium comes straight from uranium itself, the space in the table being held only by the short-lived body already found there by others",
   "in ores of thorium alone, since actinium in uranium ore is a mere impurity of thorium"],
  "Otto Hahn and Lise Meitner (and independently Frederick Soddy and John Cranston) found protactinium, the long-lived parent of actinium, in 1917-1918.",
  ["Hahn", "Meitner", "Cranston", "protactinium", "protoactinium"],
  ["long-lived isotope of element 91", "parent of the actinium series", "tantalum as carrier"])
