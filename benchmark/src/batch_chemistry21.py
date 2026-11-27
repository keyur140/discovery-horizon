# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Chemistry, batch 21 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

C = "chemistry"

q("CHE-1898-WHITE-WAX-FROM-DIAZOMETHANE", C, 1898, 1895,
  "Pechmann's accidental polymethylene (polyethylene) from diazomethane, 1898; identified as long -CH2- chains by Bamberger and Tschirner in 1900.",
  "Polyethylene",
  "Diazomethane, a yellow gas of formula CH2N2, readily gives off its nitrogen. A solution of it in ether, left standing, deposits a little white waxy solid that holds carbon and hydrogen alone, in the proportion of one carbon to two hydrogens. The solid melts at about 128 degrees and dissolves in no ordinary solvent.",
  "What might the white solid be?",
  "very long chains of CH2 groups joined end to end in their thousands, a solid paraffin of very great molecular weight",
  ["rings of six CH2 groups, the same as hexahydrobenzene, which form whenever CH2 groups join in the cold",
   "ethylene gas held frozen in the solid by the ether, given off again when the solid is warmed",
   "a new form of carbon holding hydrogen loosely, which gives off the hydrogen when it is heated"],
  "Hans von Pechmann obtained polymethylene from diazomethane in 1898; Bamberger and Tschirner identified its long CH2 chains in 1900.",
  ["Pechmann", "polymethylene", "polyethylene", "polythene", "Bamberger"],
  ["long chains of CH2 units", "polymer from diazomethane", "high molecular weight paraffin"])

q("CHE-1898-ARC-MAKES-METAL-SOLS", C, 1898, 1895,
  "Bredig's arc method: an electric arc struck between metal wires under water gives pure colloidal solutions of platinum, gold and silver.",
  "Georg_Bredig",
  "Coloured solutions holding gold or platinum in a state of extremely fine division are made by reducing their salts with chemicals, and the products of the reduction stay in the liquid with the metal. Such solutions of platinum act on peroxide of hydrogen much as the ferments of living things do. A metal heated in an electric arc gives off a vapour of the metal.",
  "How might such a solution of the pure metal be made?",
  "strike an arc between two wires of the metal held under cold water, so that its vapour sets at once into tiny particles there",
  ["grind the metal for many days in a mortar under water, since grinding alone brings any metal down to particles that fine",
   "dissolve the metal in mercury and pour the mercury into water, leaving the metal behind as a fine powder in the liquid",
   "let a bar of the metal stand in pure water for some months, until enough of it has passed into the water by itself"],
  "Georg Bredig prepared colloidal metals by striking an arc between metal wires under water in 1898.",
  ["Bredig", "colloid", "colloidal", "sol"],
  ["electric arc dispersion", "pure colloidal metal", "condensation of metal vapour"])

q("CHE-1962-CAGE-CRYSTAL-CRACKS-OIL", C, 1962, 1959,
  "Plank and Rosinski's zeolite cracking catalysts: rare-earth-exchanged synthetic faujasite zeolites crack petroleum far more actively and selectively than amorphous silica-alumina.",
  "Fluid_catalytic_cracking",
  "Heavy oil is cracked into petrol over a catalyst of clay or of silica and alumina, whose acid spots are scattered without order through it, and much is lost as gas and coke. Some made crystals of silica and alumina hold regular cages with openings of fixed size, wide enough to let oil molecules in, and with their sodium changed for ions of the rare earths they become strongly acid throughout.",
  "What might such crystals do as a cracking catalyst?",
  "crack the oil many times faster than the clay does and give far more petrol from each barrel, with much less of it wasted",
  ["crack the oil far more slowly than clay, since the narrow openings let few oil molecules inside at a time",
   "fall to a powder in the heat of the cracker, as such crystals break down before oil begins to crack",
   "turn all the oil to gas, since acid this strong breaks every oil molecule into its smallest pieces"],
  "Charles Plank and Edward Rosinski introduced zeolite cracking catalysts at Mobil in the early 1960s.",
  ["zeolite", "Plank", "Rosinski", "faujasite", "molecular sieve"],
  ["crystalline aluminosilicate catalyst", "regular pores", "higher activity and selectivity"])

q("CHE-1963-METAL-TAKES-OXYGEN-AND-GIVES-IT-BACK", C, 1963, 1960,
  "Vaska's complex: trans-IrCl(CO)(PPh3)2 binds molecular oxygen reversibly, like haemoglobin.",
  "Vaska%27s_complex",
  "A yellow compound of iridium, holding one chlorine, one carbon monoxide and two triphenylphosphine groups, dissolves in benzene. When air is let in, the solution turns orange, and the orange solid that can be got from it analyses as the compound with one whole molecule of oxygen added. Oxygen joined to a metal usually forms an oxide.",
  "What might happen when nitrogen is bubbled through the orange solution?",
  "it gives up its oxygen and turns yellow again, and can take up and give back oxygen over and over, as blood does",
  ["it stays orange for good, since oxygen once joined to a metal is taken off by strong heat alone, which also breaks up the whole compound",
   "it turns black, the nitrogen taking the place of the oxygen and joining the iridium far more firmly than the oxygen did",
   "the iridium is driven out as a fine black powder of the metal, while the other groups stay behind dissolved in the benzene"],
  "Lauri Vaska reported in 1963 that his iridium complex binds oxygen reversibly.",
  ["Vaska", "Vaska's complex", "oxygen carrier", "reversible oxygen binding"],
  ["reversible binding of molecular oxygen", "synthetic oxygen carrier", "metal complex"])

q("CHE-1965-METAL-HOLDS-NITROGEN-WHOLE", C, 1965, 1962,
  "Allen and Senoff's pentaammine(dinitrogen)ruthenium(II), the first dinitrogen complex: an N2 molecule bound end-on to a metal.",
  "Transition_metal_dinitrogen_complex",
  "Nitrogen gas is so inert that it is thought to join no metal compound under ordinary conditions. A salt of ruthenium holding ammonia, treated with hydrazine in water, gives a new stable salt whose analysis shows two nitrogen atoms more than its five ammonias account for. Its infrared spectrum shows a strong band near the frequency at which the nitrogen molecule itself vibrates.",
  "What might the new salt contain?",
  "a whole nitrogen molecule bound by one end to the metal, its triple bond kept but weakened",
  ["two separate nitrogen atoms each bound to the metal by itself, the bond between the two atoms having broken when they joined it",
   "a molecule of hydrazine still bound to the metal, with all the hydrogen atoms it held at the start",
   "a nitride of ruthenium mixed into the crystal of the old salt, holding its nitrogen as atoms"],
  "Albert Allen and Caesar Senoff reported the first dinitrogen complex, [Ru(NH3)5N2]2+, in 1965.",
  ["Allen", "Senoff", "dinitrogen complex", "N2 complex"],
  ["molecular nitrogen bound to a metal", "end-on coordination", "nitrogen activation"])

q("CHE-1969-METAL-SPREADS-THE-LINES", C, 1969, 1966,
  "Hinckley's lanthanide shift reagent: a europium complex binding to an alcohol spreads out its proton NMR signals, most for protons nearest the binding site.",
  "Lanthanide_shift_reagents",
  "Magnetic resonance spectra of large molecules, such as the steroids, show many hydrogen lines crowded together in one region. Ions of some rare earth metals carry strong magnetism, yet relax so fast that they broaden such lines only a little. A europium compound that binds loosely to the oxygen of alcohols dissolves in the same solvents as the steroids.",
  "What might happen to the spectrum of a steroid alcohol when the europium compound is added?",
  "the lines spread apart, those of hydrogens nearest the oxygen moving furthest, so the crowd is opened out",
  ["every line broadens into a single blur, since any strongly magnetic metal in the solution wipes out the whole spectrum of the steroid",
   "the lines all move together, by the same amount, leaving the crowd of lines in the middle of the spectrum just as it was before",
   "the lines vanish one by one as the metal draws the hydrogen atoms away from the steroid and keeps them for itself"],
  "Conrad Hinckley introduced europium shift reagents for NMR in 1969.",
  ["Hinckley", "shift reagent", "Eu(dpm)3", "lanthanide"],
  ["paramagnetic shift", "distance-dependent shift", "spectral simplification"])
