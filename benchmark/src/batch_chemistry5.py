# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Chemistry, batch 5 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md.
Draft: every item needs author audit and the modern-control screen."""
from common import q

C = "chemistry"

q("CHE-1895-METAL-POWDER-BURNS-OXIDE", C, 1895, 1890,
  "Goldschmidt's aluminothermic (thermite) process: aluminium powder reduces metal oxides with intense heat, giving molten metal.",
  "Thermite",
  "Aluminium has become cheap enough to buy as a fine powder. It holds oxygen more firmly than any common metal: its oxide cannot be reduced by carbon in any furnace. Oxides of iron, chromium and manganese are easily had, but some of these metals are hard to free from carbon when smelted with coke.",
  "What might happen if aluminium powder is mixed with oxide of iron and set alight?",
  "the aluminium takes the oxygen from the iron so fiercely that the heat given out melts the iron set free, giving pure metal without carbon",
  ["the iron takes the oxygen from the aluminium, since iron holds oxygen the more firmly when both metals are heated together in a closed crucible",
   "nothing at all happens, since two metallic oxides cannot act on each other and the aluminium only melts and runs out of the mixture",
   "the mixture gives off a great volume of harmless steam and leaves the two powders unchanged, as dry metallic powders always do"],
  "Hans Goldschmidt developed the aluminothermic (thermite) process in 1895.",
  ["thermite", "Goldschmidt", "aluminothermic"],
  ["aluminium reduces metal oxides", "very exothermic reaction", "carbon-free metal"])

q("CHE-1898-ORE-MORE-ACTIVE-THAN-ITS-URANIUM", C, 1898, 1896,
  "The Curies' discovery of polonium and radium in pitchblende, which is more active than its uranium content explains.",
  "Radium",
  "Uranium and its compounds give off rays that make the air conduct electricity, and the strength of the rays is in proportion to the amount of uranium, whatever the compound. Pitchblende, the ore of uranium, is found to be about four times as active as its uranium alone can account for.",
  "What might explain the extra activity of the ore?",
  "the ore holds small amounts of one or more unknown elements that are far more active than uranium",
  ["the uranium of the ore is in a more active form, which is lost when it is extracted and purified",
   "the ore has stored up sunlight above ground over long ages, which it now gives out as stronger rays",
   "the ore is damp, and its moisture makes the air conduct better than the dry purified compounds do"],
  "Marie and Pierre Curie discovered polonium and radium in pitchblende in 1898.",
  ["radium", "polonium", "Curie"],
  ["new radioactive elements", "activity beyond the uranium content", "chemical separation of radioactive elements"])

q("CHE-1900-RADIUM-GIVES-OFF-A-GAS", C, 1900, 1899,
  "Dorn's discovery of the radium emanation (radon), a radioactive gas given off by radium compounds.",
  "Radon",
  "Air that has been near compounds of thorium or radium becomes able to carry electricity for some time, and the effect is carried along by a draught of air, through paper and cotton wool, though not through a thin sheet of mica. Any surface on which it settles becomes active for a time.",
  "What might carry the activity away from the radium?",
  "a heavy active gas given off by the radium itself, a new inert element",
  ["fine dust of radium blown off the surface, which settles and makes other surfaces active",
   "the air itself, which is made active by the rays and stays so until it is warmed",
   "ordinary moisture of the air, which takes up the rays and gives them off again slowly"],
  "Friedrich Ernst Dorn discovered the radium emanation (radon) in 1900.",
  ["radon", "emanation", "Dorn"],
  ["radioactive gas", "new inert element", "radium decay product"])

q("CHE-1903-RADIUM-STAYS-WARM", C, 1903, 1899,
  "Curie and Laborde's finding that radium salts continuously emit heat, about 100 calories per gram per hour.",
  "Radium",
  "A newly found element of the barium group is so active that its salts glow in the dark and give out rays without pause, with no change to be seen in them. The rays carry energy, and the element seems to keep giving them out year after year without any supply of energy from outside.",
  "What might a thermometer show if placed in a sample of the new salt?",
  "the salt stays steadily warmer than its surroundings, giving out more heat than any chemical action could supply",
  ["the salt stays at the temperature of its surroundings, since its rays carry far too little energy to warm anything at all",
   "the salt stays steadily colder than its surroundings, since it draws heat from the air to feed the rays it gives out",
   "the salt grows warm for some days only, from slow chemical action with the air, and then cools as the action ends"],
  "Pierre Curie and Albert Laborde showed in 1903 that radium salts continuously give out heat.",
  ["Curie", "Laborde", "radium"],
  ["continuous heat output", "atomic source of energy", "radioactive energy"])

q("CHE-1913-NO-MOLECULES-IN-ROCK-SALT", C, 1913, 1912,
  "The Braggs' X-ray determination of the rock salt structure: each sodium equally surrounded by six chlorines, with no NaCl molecules.",
  "Sodium_chloride",
  "It has just been shown that crystals bend X-rays into spots, as a grating does light, so the spacing of atoms in a crystal can be measured. Chemists have long written common salt as a molecule of one sodium joined to one chlorine, and suppose the crystal to be built of such molecules packed together.",
  "What might X-rays show about the arrangement of atoms in rock salt?",
  "there are no separate salt molecules: each sodium stands at equal distance from six chlorines, and each chlorine from six sodiums",
  ["the crystal is built of pairs of one sodium and one chlorine, the two in each pair lying far nearer to each other than to their neighbours",
   "the sodiums and chlorines are scattered at random through the crystal, without any order at all, the regular shape being only outward",
   "the crystal is made of long chains of sodium and chlorine in turn, joined end to end and laid side by side in layers"],
  "William Henry and William Lawrence Bragg showed by X-ray diffraction in 1913 that rock salt contains no discrete NaCl molecules.",
  ["Bragg", "X-ray crystallography", "ionic lattice"],
  ["no discrete molecules", "each ion surrounded by six of the other", "crystal lattice structure"])

q("CHE-1965-HEAT-ONE-WAY-LIGHT-OTHER", C, 1965, 1958,
  "The Woodward-Hoffmann rules: orbital symmetry decides the stereochemistry of electrocyclic reactions, which differs between heat and light.",
  "Woodward%E2%80%93Hoffmann_rules",
  "Some chains of carbon with alternating double bonds close into rings, or rings open into chains, in a single step. When driven by heat, a given chain gives one of two possible mirror-like arrangements of its end groups; when driven by light, it gives the other. The choice is always the same and does not depend on the solvent.",
  "What might decide which arrangement is formed?",
  "the symmetry of the outermost electron orbitals of the chain, which changes when light lifts an electron to a higher orbital",
  ["the size of the end groups alone, the bulkier groups always turning away from each other whether heat or light is used",
   "the amount of energy put in alone, light giving more energy than heat and so always forcing the more crowded arrangement",
   "chance alone, the same choice appearing every time only because impurities in the samples guide the reaction"],
  "Robert Burns Woodward and Roald Hoffmann formulated the conservation of orbital symmetry rules in 1965.",
  ["Woodward", "Hoffmann", "orbital symmetry", "conrotatory", "disrotatory"],
  ["conservation of orbital symmetry", "thermal versus photochemical", "stereochemistry of ring closure"])
