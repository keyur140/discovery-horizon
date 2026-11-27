# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Chemistry, batch 13 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md.
Draft: every item needs author audit and the modern-control screen."""
from common import q

C = "chemistry"

q("CHE-1896-CARBONIC-ACID-WARMS-EARTH", C, 1896, 1890,
  "Arrhenius's calculation that halving atmospheric CO2 would cool the earth by several degrees and doubling it would warm it similarly.",
  "Svante_Arrhenius",
  "Carbonic acid gas and water vapour in the air let sunlight through but absorb the dark heat rays given off by the warm ground. The earth has passed through ice ages, whose cause is unknown. Measurements of the moon's heat rays seen through different depths of air allow the absorption by the air to be worked out.",
  "What might a large change in the carbonic acid of the air do to the earth's temperature?",
  "halving it would cool the earth by several degrees, and doubling it would warm the earth by a similar amount",
  ["a change too slight to be noticed, since the carbonic acid in the air is far too little to hold back any part of the earth's heat",
   "doubling it would cool the earth by several degrees, since the extra gas would stop much of the sunlight from reaching the ground",
   "halving it would warm the nights and leave the days unchanged, keeping the earth's average heat the same"],
  "Svante Arrhenius calculated in 1896 that changes in atmospheric carbonic acid would change the earth's temperature by several degrees.",
  ["Arrhenius", "greenhouse", "global warming", "climate change"],
  ["CO2 controls temperature", "greenhouse effect", "sensitivity of several degrees"])

q("CHE-1929-OXYGEN-HAS-LONE-SPINS", C, 1929, 1927,
  "Molecular orbital theory (Lennard-Jones, after Hund and Mulliken) explains the paramagnetism of O2 by two unpaired electrons in degenerate orbitals.",
  "Triplet_oxygen",
  "Liquid oxygen is drawn strongly toward the poles of a magnet, while liquid nitrogen is not. The theory of the bond by shared pairs of electrons puts every electron of the oxygen molecule in a pair, which should leave it without magnetism. Wave mechanics now lets electrons be described in states spread over a whole molecule.",
  "What might explain the magnetism of oxygen?",
  "two of its electrons sit in separate states of equal energy spread over both atoms, their spins unpaired and pointing alike",
  ["the liquid oxygen holds a trace of iron dust from the air, which is drawn to the magnet and carries the liquid along",
   "the molecule of oxygen is built of three atoms and not two, and the electrons of the odd third atom are left without partners",
   "the cold of the liquid makes oxygen magnetic, as great cold makes every liquid drawn toward the poles of a magnet"],
  "John Lennard-Jones explained the magnetism of oxygen by molecular orbitals in 1929.",
  ["Lennard-Jones", "Mulliken", "molecular orbital", "paramagnetic", "triplet"],
  ["unpaired electrons in oxygen", "molecular orbitals", "degenerate antibonding orbitals"])

q("CHE-1938-OLEFIN-TAKES-ON-CARBON-MONOXIDE", C, 1938, 1935,
  "Roelen's hydroformylation (oxo synthesis): an alkene with CO and H2 over cobalt gives an aldehyde with one more carbon.",
  "Hydroformylation",
  "In making liquid fuels from carbon monoxide and hydrogen over a cobalt catalyst, a chemist added the gas ethylene to the mixture, expecting it to join in the growing chains. Instead he found among the products a new substance containing oxygen.",
  "What might the ethylene have been turned into?",
  "an aldehyde with one more carbon atom, the carbon monoxide and hydrogen having added across its double bond",
  ["carbon dioxide and marsh gas, the ethylene having been broken apart on the hot cobalt by the carbon monoxide",
   "acetic acid with the same two carbons, the ethylene having taken oxygen from the carbon monoxide",
   "ordinary alcohol with the same two carbons, the carbon monoxide having handed its oxygen over"],
  "Otto Roelen discovered hydroformylation (the oxo process) in 1938.",
  ["Roelen", "hydroformylation", "oxo"],
  ["alkene plus CO and H2", "aldehyde with one more carbon", "cobalt catalysis"])

q("CHE-1945-CRYSTALS-SORT-BY-SHAPE", C, 1945, 1940,
  "Barrer's molecular-sieve action of dehydrated zeolites: straight-chain molecules enter the uniform pores, branched ones are excluded.",
  "Molecular_sieve",
  "Certain minerals, heated to drive out their water, take up gases and vapours eagerly. X-rays show their crystals to be open frameworks pierced by channels all of one fixed width, about that of small molecules. Straight-chain hydrocarbons are thin, while branched ones of the same weight are bulkier.",
  "What might happen when a mixture of straight-chain and branched vapours is passed over the dried crystals?",
  "the unbranched chains slip into the narrow tunnels and are taken up, as the bulkier branched ones pass by",
  ["the branched ones are taken up first, since bulkier molecules are always held more firmly than thin ones",
   "both kinds are taken up equally, since the dried crystals hold any vapour whatever its shape may be",
   "neither kind is taken up, since these crystals take up water alone and hold back every other vapour"],
  "Richard Barrer showed the molecular-sieve separation of hydrocarbons by dehydrated zeolites in 1945.",
  ["Barrer", "zeolite", "molecular sieve"],
  ["size-selective adsorption", "uniform pores", "molecular sieving"])
