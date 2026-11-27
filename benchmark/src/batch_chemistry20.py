# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Chemistry, batch 20 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

C = "chemistry"

q("CHE-1894-CROWDED-ACID-RESISTS-ESTER", C, 1894, 1890,
  "Victor Meyer's esterification law and steric hindrance: benzoic acids with substituents in both ortho positions esterify very slowly because the groups crowd the reacting site.",
  "Steric_effects",
  "Benzoic acid is easily turned into its ester by warming it with alcohol and a little hydrochloric acid gas. Benzoic acids that carry groups such as methyl or bromine on both of the ring carbons next to the acid group give almost no ester in the same way, while those with the same groups placed further round the ring react as readily as benzoic acid itself.",
  "What might explain the difference?",
  "the groups on the two neighbouring carbons crowd round the acid group, leaving the alcohol too little room to reach it",
  ["the groups on the neighbouring carbons make the acid far weaker, so that it has too little power left to join with the alcohol",
   "the groups on both neighbouring carbons draw the hydrochloric acid gas to themselves, leaving the acid group without the helper it needs",
   "the ring carrying groups on both neighbouring carbons bends, so that the acid group lies folded within the bent ring"],
  "Victor Meyer explained the slow esterification of 2,6-disubstituted benzoic acids by steric hindrance in 1894.",
  ["Victor Meyer", "steric", "hindrance", "esterification law"],
  ["steric hindrance", "crowding of the reacting group", "ortho substituents block reaction"])

q("CHE-1962-CARBON-ION-KEPT-IN-STRONG-ACID", C, 1962, 1959,
  "Olah's preparation of stable carbocations (e.g. tert-butyl cation) in antimony pentafluoride, observed directly by NMR.",
  "George_Andrew_Olah",
  "Carbonium ions, in which a carbon atom has three bonds and a positive charge, are believed to form for an instant in many reactions, but none has ever been kept long enough to be studied directly. Antimony pentafluoride pulls fluoride to itself more strongly than almost any other substance. Magnetic resonance can now show the arrangement of the hydrogen atoms in a dissolved substance.",
  "What might happen when tertiary butyl fluoride is dissolved in cold antimony pentafluoride?",
  "the fluoride is pulled off and the carbonium ion stays in the cold solution, where its spectrum can be taken",
  ["the carbonium ion forms for an instant and takes back its fluoride at once, so that the solution holds only the butyl fluoride as it was",
   "the whole substance is torn apart into carbon and hydrogen fluoride, since antimony pentafluoride attacks every bond it meets",
   "the carbonium ions form and join at once into long chains, so that the cold solution sets into a solid plastic"],
  "George Olah obtained stable carbocations in antimony pentafluoride and studied them by NMR in 1962.",
  ["Olah", "carbocation", "superacid", "magic acid", "SbF5"],
  ["long-lived carbocations", "very strong Lewis acid", "direct observation by magnetic resonance"])

q("CHE-1964-DOUBLE-BOND-HALVES-TRADED", C, 1964, 1961,
  "Banks and Bailey's olefin disproportionation (metathesis): propylene over molybdenum catalyst gives ethylene and butene by exchange of alkylidene halves.",
  "Olefin_metathesis",
  "Propylene gas passed over a catalyst of molybdenum oxide on alumina at moderate heat comes out as a mixture of nearly equal amounts of ethylene and butylene, with little else. Propylene has a double bond between a carbon carrying two hydrogens and a carbon carrying one hydrogen and a methyl group.",
  "What might be happening to the propylene?",
  "two molecules trade the halves of their double bonds, the two end halves giving ethylene and the two methyl halves butylene",
  ["the propylene is cracked into ethylene and hydrogen gas, and the hydrogen then adds to more of the propylene, giving butylene",
   "the propylene joins into long chains that then break at random, ethylene and butylene being the pieces made",
   "the alumina takes a methyl group off one propylene, which then joins it to a second propylene, giving butylene"],
  "Robert Banks and Grant Bailey reported olefin disproportionation (metathesis) of propylene in 1964.",
  ["metathesis", "disproportionation", "Banks", "Bailey"],
  ["exchange of double-bond partners", "ethylene plus butene from propylene", "metal-catalysed"])

q("CHE-1966-RHODIUM-ADDS-HYDROGEN-IN-SOLUTION", C, 1966, 1963,
  "Wilkinson's catalyst: dissolved tris(triphenylphosphine)rhodium chloride catalyses hydrogenation of alkenes at room temperature and pressure (homogeneous catalysis).",
  "Wilkinson%27s_catalyst",
  "Hydrogen is added to the double bonds of carbon compounds over finely divided solid metals, such as nickel or platinum. A red compound of rhodium, holding one chlorine and three triphenylphosphine groups, dissolves in benzene, and its solution takes up hydrogen gas and gives it back again when the gas is pumped away.",
  "What might the solution do to a dissolved substance with a double bond, under hydrogen?",
  "add hydrogen across its double bond at room heat, the rhodium being freed each time to go on working",
  ["take up the hydrogen and hold it fast, the rhodium compound settling out as a solid that serves once and is then spent for good",
   "join the molecules with double bonds into long chains, the hydrogen being left over in the gas just as it was at the start",
   "break the double bond into two halves, each half then carrying off a part of the rhodium compound along with it"],
  "Geoffrey Wilkinson and coworkers reported homogeneous hydrogenation with tris(triphenylphosphine)rhodium chloride in 1966.",
  ["Wilkinson", "homogeneous catalysis", "RhCl(PPh3)3"],
  ["homogeneous catalyst", "hydrogenation in solution", "catalyst regenerated each cycle"])

q("CHE-1966-PULSE-THEN-SORT-FREQUENCIES", C, 1966, 1963,
  "Ernst and Anderson's Fourier-transform NMR: a short radio-frequency pulse excites all nuclei, and the computed transform of the decaying signal gives the spectrum far faster.",
  "Richard_R._Ernst",
  "Spectra of nuclear magnetic resonance are taken by sweeping slowly through the radio frequencies one at a time, which takes many minutes, so weak samples need hours. A short strong pulse of radio waves excites all the nuclei at once, which then ring together, giving a signal that dies away within a second as a jumble of many frequencies. Computing machines can now take a jumble of waves apart into its frequencies quickly.",
  "How might spectra of weak samples be taken much faster?",
  "strike the sample with short pulses, add up the dying signals and let the machine sort them into frequencies, giving the spectrum",
  ["sweep through the frequencies a hundred times faster, since the nuclei answer at once to each frequency however quickly it passes them by",
   "cool the sample to the cold of liquid helium, so that the jumble from a pulse sorts itself into its separate frequencies",
   "use a single long pulse lasting many minutes, which gives each line of the spectrum by itself, one after another"],
  "Richard Ernst and Weston Anderson introduced Fourier-transform NMR in 1966.",
  ["Ernst", "Anderson", "Fourier", "FT-NMR", "pulsed NMR"],
  ["pulse excitation", "Fourier transform of the decay", "signal averaging"])

q("CHE-1967-RING-OF-OXYGENS-HOLDS-THE-METAL", C, 1967, 1964,
  "Pedersen's crown ethers: cyclic polyethers bind alkali metal ions in their central cavity and carry their salts into non-polar solvents.",
  "Crown_ether",
  "While making another substance, a chemist obtains a little by-product: a large ring of carbon and oxygen atoms, with all the oxygen atoms facing inward. It dissolves in benzene. Salts of sodium and potassium hardly dissolve at all in benzene and other oily liquids, and metal ions in water are held by the oxygen atoms of the water around them.",
  "What might happen when the ring substance is shaken with a potassium salt in benzene?",
  "the salt goes into solution with its metal ion sitting inside the ring held by its oxygens, so the oily liquid carries it",
  ["the salt stays undissolved, and the ring substance itself comes out of the benzene to coat the salt crystals as a thin skin",
   "the ring breaks open at once, the potassium tearing its oxygen atoms out of the ring to form an ordinary oxide of the metal",
   "the benzene and the salt take up the ring between them, so that it is shared and both stay as they were"],
  "Charles Pedersen reported the crown ethers and their binding of alkali metal ions in 1967.",
  ["crown ether", "Pedersen", "polyether", "18-crown-6"],
  ["metal ion held in a ring cavity", "salts dissolved in non-polar solvent", "host-guest binding"])
