# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Chemistry, batch 9 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md.
Draft: every item needs author audit and the modern-control screen."""
from common import q

C = "chemistry"

q("CHE-1926-BIG-RING-IN-THE-MUSK", C, 1926, 1920,
  "Ruzicka's discovery that musk odorants (muscone, civetone) contain stable 15- and 17-membered carbon rings.",
  "Leopold_Ru%C5%BEi%C4%8Dka",
  "The strain theory holds that carbon rings are flat, so that rings much larger than six carbons would be strained and could hardly exist. The scent of musk from the musk deer and of civet comes from substances whose formulas show one ring and a carbon-oxygen double bond, but whose number of carbons is far too large for a ring of five or six.",
  "What might these scent substances be built of?",
  "very large rings of fifteen or seventeen carbons, quite stable because such rings are not flat but folded",
  ["small rings of five or six carbons bearing long side chains, since rings larger than six cannot exist",
   "long open chains with no ring at all, the formula showing a ring only through an error of analysis",
   "two small rings joined by a long bridge, since large single rings would burst apart under the strain"],
  "Leopold Ruzicka showed in 1926 that muscone and civetone contain large stable carbon rings.",
  ["Ruzicka", "Ružička", "muscone", "civetone", "macrocycle", "macrocyclic"],
  ["macrocyclic ketones", "large rings are stable", "non-planar rings"])

q("CHE-1944-SECOND-ROW-OF-RARE-EARTHS", C, 1944, 1942,
  "Seaborg's actinide concept: the elements from actinium onward form a second rare-earth-like series filling the 5f shell.",
  "Actinide_concept",
  "The newly made elements 93 and 94 have been placed in the table below rhenium and osmium, as heavier relatives of those metals, and uranium below tungsten. But their chemistry is found to be quite unlike that of rhenium and osmium, and much like that of uranium itself, and attempts to make elements 95 and 96 behave like iridium and platinum have failed.",
  "Where might these heavy elements truly belong?",
  "in a new series beginning after actinium, filling an inner shell as the rare earths do, so that 95 and 96 should resemble the rare earths",
  ["below rhenium and osmium after all, the unlike chemistry coming only from the tiny amounts of the new elements that can be studied at present",
   "in no series at all, each new element beyond uranium having its own chemistry unrelated to any element already known",
   "in the column of the inert gases, since the heaviest elements, like the inert gases, hold on to their outer electrons far too firmly to react"],
  "Glenn Seaborg proposed the actinide concept in 1944.",
  ["actinide", "actinoid", "Seaborg", "5f"],
  ["actinide series", "inner shell filling", "analogy with the lanthanides"])

q("CHE-1952-METAL-LEVELS-SPLIT", C, 1952, 1950,
  "Ligand (crystal) field theory applied to transition-metal complexes (Orgel and others): ligands split the d levels, explaining colours and magnetism.",
  "Crystal_field_theory",
  "Compounds of the metals from titanium to copper are often brightly coloured, and the colour of a metal ion changes when the groups around it are changed, as when water around copper is replaced by ammonia. The groups that hold to the metal ion are often arranged at the corners of an octahedron. The outer electrons of these metals lie in a set of five orbitals of equal energy in the free ion.",
  "What might cause the colours and their changes?",
  "the surrounding groups split the five orbitals into sets of different energy, and light is absorbed as electrons jump between them",
  ["the surrounding groups alone absorb the light, the metal playing no part, so that water and ammonia carry the colour themselves",
   "traces of iron always present as impurity absorb the light, the colours changing only as different amounts of iron are taken up",
   "the metal ion gives out a light of its own even in the dark, which we see as the colour, and the groups only dim it to different degrees"],
  "Leslie Orgel and others applied crystal field theory to the spectra of transition-metal complexes in 1952.",
  ["crystal field", "ligand field", "Orgel", "d-d transition"],
  ["d-orbital splitting", "ligand field theory", "colour from d-d transitions"])

q("CHE-1954-PHOSPHORUS-TRADES-ITS-CARBON", C, 1954, 1950,
  "The Wittig reaction: a phosphonium ylide reacts with an aldehyde or ketone to give an alkene with the double bond in a fixed position.",
  "Wittig_reaction",
  "Making a carbon-carbon double bond at an exact place in a molecule is difficult: the usual methods remove water or a halogen acid and often give the double bond in the wrong place. Compounds of phosphorus with a carbon carrying a negative charge next to a positive phosphorus are known, and phosphorus holds oxygen very firmly.",
  "What might such a phosphorus compound do with a ketone?",
  "its charged carbon joins the carbon of the carbon-oxygen group while the oxygen passes to the phosphorus, leaving a double bond exactly there",
  ["its charged carbon takes a hydrogen from the ketone, leaving a double bond at whatever place in the molecule is nearest to the phosphorus",
   "the phosphorus joins to the ketone's oxygen and stays there, giving a stable salt without forming any new carbon-carbon bond",
   "the two stay apart, since a negative carbon next to a positive phosphorus is held too firmly by it to react with any other molecule"],
  "Georg Wittig reported the olefination of carbonyl compounds with phosphonium ylides in 1954.",
  ["Wittig", "ylide", "ylid", "phosphonium"],
  ["olefination", "phosphorus ylide", "double bond at the carbonyl position"])

q("CHE-1956-CHAINS-THAT-STAY-ALIVE", C, 1956, 1953,
  "Szwarc's living anionic polymerisation: chains initiated by sodium naphthalene keep their reactive ends and resume growing when more monomer is added.",
  "Living_polymerization",
  "In the usual polymerisation of styrene, each chain grows for a fraction of a second and then stops for good when its growing end meets another or a stray impurity. When styrene is added to a green solution of sodium naphthalene in a carefully dried and purified solvent, it turns red and the styrene joins into chains. The red colour remains after all the styrene is used up.",
  "What might happen if more styrene is added a day later?",
  "the chains start growing again from their still-active ends, so their length is set by how much is added",
  ["nothing happens, since every chain stops for good within a second of its start, and new ones form only",
   "the old chains break apart into the first styrene, since chains without fresh styrene slowly fall to pieces",
   "a new set of short chains forms beside the old, since the red colour shows only spent sodium in solution"],
  "Michael Szwarc described living anionic polymerisation in 1956.",
  ["Szwarc", "living polymer", "living polymerization", "living polymerisation", "anionic polymerization"],
  ["living polymerisation", "no termination", "chains resume growth"])
