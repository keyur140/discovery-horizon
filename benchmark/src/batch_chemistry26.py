# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Chemistry, batch 26 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

C = "chemistry"


q("CHE-1880-HOT-IODINE-VAPOUR-HALVES", C, 1880, 1878,
  "Victor Meyer's (and Crafts and Meier's) vapour-density measurements showing that iodine vapour dissociates at high temperature into single atoms.",
  "Victor_Meyer",
  "A new apparatus measures the density of a vapour at very high temperatures by the volume of air it pushes out of a heated porcelain bulb. The density of a gas is taken to be in proportion to the weight of its molecule, and iodine vapour at moderate heat shows a density that fits a molecule of two atoms. The vapour of iodine is now measured at a bright red heat and above.",
  "What might the measurements show?",
  "the density falls steadily with greater heat toward half its usual value, as the molecules of two atoms split into single atoms",
  ["the density stays exactly the same at every heat, since a molecule of an element is fixed and unchanging",
   "the density doubles, as pairs of molecules join into larger ones in the strong heat",
   "the density falls to a third of its usual value, iodine being a molecule of three atoms"],
  "Victor Meyer found in 1880 that iodine vapour density falls at high temperature as its molecules split into atoms.",
  ["Meyer", "Victor Meyer", "dissociation"],
  ["thermal dissociation of molecules", "vapour density", "diatomic iodine splits into atoms"])

q("CHE-1914-LEAD-FROM-URANIUM-ORE-WEIGHS-LESS", C, 1914, 1913,
  "Richards and Lembert's (and Hönigschmid's) atomic-weight measurements: lead from uranium minerals has a lower atomic weight (about 206) than ordinary lead (207.2), confirming isotopes chemically.",
  "Theodore_William_Richards",
  "Uranium is thought to change through a chain of radioactive bodies ending in lead, while thorium ends in a different lead, and the new theory of isotopes says that these leads may differ in weight though alike in chemistry. The weight of the lead atom has been measured with great care, always giving the same figure for lead from ordinary ores. Lead can now be extracted from pure uranium minerals and weighed by the same careful methods.",
  "What might its atomic weight be found to be?",
  "measurably lower than for ordinary lead, near 206 in place of 207.2, though the metal is chemically pure lead",
  ["exactly the same as for ordinary lead, since an element always has one atomic weight whatever its source, as every past measurement of lead has shown",
   "higher than for ordinary lead by several units, since the lead from uranium still holds some uranium atoms bound within it",
   "wildly different in every sample, since radioactive lead is still changing and its weight shifts from day to day"],
  "Theodore Richards and Max Lembert found in 1914 that lead from uranium minerals has a lower atomic weight than ordinary lead.",
  ["Richards", "Lembert", "Hönigschmid", "lead-206"],
  ["isotopes differ in atomic weight", "radiogenic lead", "chemical proof of isotopes"])

q("CHE-1959-SWOLLEN-BEADS-SORT-BY-SIZE", C, 1959, 1957,
  "Porath and Flodin's gel filtration on cross-linked dextran (Sephadex): large molecules excluded from the pores elute first, small ones later.",
  "Size-exclusion_chromatography",
  "Cross-linked dextran, a sugar polymer, swells in water into soft beads full of pores of a fairly definite size. Small molecules such as salts and sugars can wander into the pores, while large proteins are too big to enter them. A column is packed with such beads and a mixture of a protein and salt is washed through it with water.",
  "What might come out of the column first?",
  "the protein, which stays in the water between the beads and so takes the shorter path, the salt following later",
  ["the salt, since small molecules always move faster than large ones through any column, slipping quickly through the pores while the heavy protein lags behind",
   "both together at the same moment, since water carries everything through a packed column at its own speed, whatever the size of what it carries",
   "neither, both being held fast in the beads until acid is added"],
  "Jerker Porath and Per Flodin introduced gel filtration on cross-linked dextran in 1959, large molecules leaving the column first.",
  ["Porath", "Flodin", "Sephadex", "gel filtration", "size-exclusion", "gel permeation"],
  ["exclusion from pores", "large molecules elute first", "separation by molecular size"])

q("CHE-1968-SPRAYED-DROPLETS-FREE-BIG-MOLECULES", C, 1968, 1966,
  "Dole's electrospray: a dilute polymer solution sprayed from a high-voltage needle into dry gas yields isolated, multiply charged macromolecules in the gas phase.",
  "Electrospray_ionization",
  "Large molecules such as proteins and long polymer chains break apart when heated, so they cannot be turned into a vapour of charged molecules for weighing in a mass instrument. A solution forced out of a fine needle held at a high voltage sprays into a mist of tiny charged droplets. As the solvent evaporates, each droplet shrinks while keeping its charge, until the push of the charges tears it into smaller droplets.",
  "What might such a spray of a dilute polymer solution, fed into dry gas, leave behind?",
  "single large molecules each carrying charges of their own, freed whole from the drying droplets without heating",
  ["a fine dust of molecules broken into small pieces, since the strong electric field tears every large molecule apart just as heating does",
   "uncharged dry flakes of polymer, the charges having flown off with the evaporating solvent and leaving the large molecules quite neutral",
   "a liquid film on the needle, the polymer refusing to spray"],
  "Malcolm Dole showed in 1968 that electrospraying a dilute polymer solution gives isolated charged macromolecules in the gas.",
  ["Dole", "electrospray", "Fenn", "ESI"],
  ["gas-phase ions of large molecules", "droplet fission", "soft ionisation"])

q("CHE-1968-TWISTED-PHOSPHINE-GIVES-ONE-HAND", C, 1968, 1966,
  "Knowles's (and Horner's) asymmetric hydrogenation: a rhodium catalyst bearing a P-chiral phosphine gives an excess of one enantiomer.",
  "William_Standish_Knowles",
  "Wilkinson's rhodium complex with three phosphines dissolves in organic solvents and adds hydrogen to double bonds in solution. Hydrogen added to a flat double bond that bears different groups can make a carbon with four different groups, in either mirror form, and plain catalysts give the two forms equally. Phosphines can be made in which the phosphorus itself carries three different groups and exists as one pure mirror form.",
  "What might hydrogenation with the rhodium complex bearing such a one-handed phosphine give?",
  "mostly one of the two products, the one-handed metal centre steering the incoming hydrogen onto one side of the bond",
  ["the two mirror forms in exactly equal amounts, since hydrogen is the same from either side",
   "a product that turns light far more strongly than either pure form could",
   "rhodium metal and free phosphine, the complex falling apart before any hydrogen is added"],
  "William Knowles (and Leopold Horner) reported in 1968 that rhodium catalysts with one-handed phosphines favour one mirror form.",
  ["Knowles", "Horner", "asymmetric hydrogenation", "chiral", "enantioselective", "L-DOPA"],
  ["asymmetric catalysis", "chiral ligand", "enantiomeric excess"])
