# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Chemistry, batch 31 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

C = "chemistry"


q("CHE-1908-ACYL-GROUP-MIGRATES-TO-THE-RING", C, 1908, 1907,
  "The Fries rearrangement: phenyl esters heated with aluminium chloride rearrange to ortho- and para-hydroxyaryl ketones.",
  "Fries_rearrangement",
  "Aluminium chloride lets acid chlorides attach their acyl group directly to the benzene ring, giving ketones. Phenols given an acid chloride take up the acyl group at their oxygen instead, as esters. Such a phenyl ester, phenyl acetate for example, is now heated with aluminium chloride alone, with no acid chloride or other reagent added, and the product is worked up with water.",
  "What might the ester become?",
  "a hydroxy ketone, the acyl group moving from the oxygen onto the ring beside or opposite it",
  ["phenol and acetyl chloride again, the aluminium chloride splitting the ester back into the two pieces it was made from",
   "acetic acid and chlorobenzene, the chlorine of the aluminium chloride taking the place of the oxygen on the ring",
   "a dark resin alone, ester and chloride charring together into a pitch that yields only coloured, shapeless matter"],
  "Karl Fries showed in 1908 that phenolic esters rearrange with aluminium chloride to hydroxyaryl ketones.",
  ["Fries", "Fries rearrangement"],
  ["acyl migration from oxygen to the ring", "hydroxyaryl ketone from phenyl ester"])

q("CHE-1894-ALDEHYDE-JOINS-THE-MALONIC-ESTER", C, 1894, 1893,
  "The Knoevenagel condensation: aldehydes condense with active methylene compounds such as malonic or acetoacetic ester under catalysis by small amounts of amines (diethylamine, piperidine).",
  "Knoevenagel_condensation",
  "Aldehydes join with compounds whose CH2 group lies between two carbonyl groups, such as malonic ester or acetoacetic ester, losing water to give an unsaturated product. Until now this has needed strong agents such as sodium ethylate, acetic anhydride or hydrogen chloride, which also bring side reactions. A trace of an organic base is tried instead: benzaldehyde and acetoacetic ester are mixed in the cold with a few drops of diethylamine or piperidine.",
  "What might the drops of base do?",
  "bring about the joining and the loss of water smoothly at room warmth, a little serving for a large quantity",
  ["split the ester into alcohol and acid in the cold, the few drops of base saponifying it before any joining",
   "leave the mixture unchanged for weeks, so weak a base being far too feeble to start the joining that sodium ethylate brings about",
   "turn the benzaldehyde into benzoic acid and benzyl alcohol as strong alkali does, the ester unchanged"],
  "Emil Knoevenagel found in 1894-1898 that small amounts of amines catalyse condensation of aldehydes with active methylene compounds.",
  ["Knoevenagel"],
  ["amine-catalysed condensation", "active methylene condensation"])

q("CHE-1897-CARBON-MONOXIDE-ADDS-AN-ALDEHYDE", C, 1897, 1896,
  "The Gattermann-Koch reaction: benzene with carbon monoxide and hydrogen chloride, aluminium chloride and cuprous chloride gives benzaldehyde.",
  "Gattermann_reaction",
  "Acid chlorides with aluminium chloride attach acyl groups to the benzene ring, giving ketones. Carbon monoxide joined to hydrogen chloride would amount to the acid chloride of formic acid, a compound that has never been isolated. Cuprous chloride is known to absorb carbon monoxide, as in gas analysis. A stream of carbon monoxide and hydrogen chloride is passed into benzene holding aluminium chloride and a little cuprous chloride.",
  "What might be formed?",
  "benzaldehyde, the formyl group joining the ring just as an acyl group does from a true acid chloride",
  ["benzophenone, two rings joining to each molecule of carbon monoxide, just as phosgene joins two rings",
   "chlorobenzene and formaldehyde, the hydrogen chloride chlorinating the ring while the carbon monoxide is reduced",
   "the benzene unchanged, the gases merely forming a copper compound holding the carbon monoxide fast"],
  "Gattermann and Koch showed in 1897 that CO and HCl with AlCl3 and CuCl formylate benzene to benzaldehyde.",
  ["Gattermann", "Koch", "Gattermann-Koch"],
  ["formylation of the ring", "benzaldehyde from carbon monoxide"])

q("CHE-1899-PERACID-PUTS-OXYGEN-INTO-THE-KETONE", C, 1899, 1898,
  "The Baeyer-Villiger oxidation: cyclic ketones such as menthone and camphor are oxidised by Caro's acid (permonosulphuric acid) to lactones, an oxygen atom being inserted next to the carbonyl group.",
  "Baeyer%E2%80%93Villiger_oxidation",
  "Ketones resist mild oxidising agents, while strong ones such as chromic acid or permanganate break the carbon chain beside the carbonyl group into acids. A new oxidising agent, made from a persulphate and strong sulphuric acid, gives up one active oxygen atom readily. Cyclic ketones from the terpenes, such as menthone, are treated with it in the cold.",
  "What might the ketone become?",
  "a lactone, one oxygen atom slipped into the ring beside the carbonyl group, enlarging it by one",
  ["a diketone, the oxygen being taken up at the carbon next to the carbonyl group, which becomes a second carbonyl group",
   "an oxide, the oxygen bridging the carbonyl carbon and its neighbour, while the ring itself keeps its former size",
   "two acids, the ring broken at the carbonyl group just as chromic acid would break it, only more gently and in the cold"],
  "Baeyer and Villiger showed in 1899 that peroxy acids convert cyclic ketones into lactones by inserting an oxygen atom.",
  ["Baeyer", "Villiger", "Baeyer-Villiger", "Caro"],
  ["oxygen insertion next to the carbonyl", "ketone to lactone"])

q("CHE-1937-SYMMETRIC-MOLECULE-MUST-DISTORT", C, 1937, 1936,
  "The Jahn-Teller theorem: a nonlinear molecule in an orbitally degenerate electronic state is unstable in its symmetric configuration and distorts to lift the degeneracy.",
  "Jahn%E2%80%93Teller_effect",
  "Quantum mechanics shows that when a molecule's electrons are in one of a set of states of exactly equal energy, the energies of that set may shift apart as the nuclei move. Consider a symmetric molecule, such as a metal ion with six equal groups at the corners of a regular octahedron, whose electronic state is one of such a set of two or three, as in some ions of copper.",
  "What might the theory say about the symmetric shape?",
  "it is unstable, the molecule distorting to a less symmetric shape that splits the equal energies",
  ["it is the most stable shape of all, the equal energies themselves holding the groups at the corners of the regular figure",
   "it is stable only when warm, the molecule taking a still more symmetric shape when it is cooled toward the absolute zero",
   "it is left exactly as it was, the motions of the nuclei and of the electrons being wholly separate from each other"],
  "Jahn and Teller showed in 1937 that nonlinear molecules in degenerate electronic states distort to lower symmetry.",
  ["Jahn", "Teller", "Jahn-Teller"],
  ["distortion lifting degeneracy", "symmetric degenerate state unstable"])

q("CHE-1887-ZINC-JOINS-BROMO-ESTER-TO-KETONE", C, 1887, 1886,
  "The Reformatsky reaction: an alpha-halo ester with zinc adds to the carbonyl group of an aldehyde or ketone, giving a beta-hydroxy ester.",
  "Reformatsky_reaction",
  "Zinc with alkyl iodides joins alkyl groups to the carbonyl carbon of ketones and of esters, giving alcohols once water is added. Ethyl iodoacetate or ethyl bromoacetate, whose halogen sits on the carbon next to the ester group, is now warmed with zinc and acetone, and water is added afterwards.",
  "What might be obtained?",
  "a hydroxy ester, the carbon that bore the halogen joined to the carbonyl carbon of the ketone",
  ["ethyl succinate, two molecules of the halogen ester joining as zinc takes their halogen, the acetone standing aside unchanged",
   "a keto ester, a methyl group of the acetone taking the place of the halogen on the carbon next to the ester group",
   "acetic ester and a zinc halide only, the zinc simply removing the halogen and putting hydrogen in its place once water is added"],
  "Sergei Reformatsky found in 1887 that alpha-halo esters with zinc add to ketones and aldehydes, giving beta-hydroxy esters.",
  ["Reformatsky", "Reformatskii"],
  ["beta-hydroxy ester", "zinc enolate addition to carbonyl"])
