# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Chemistry, batch 16 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

C = "chemistry"

q("CHE-1898-CARBIDE-SWALLOWS-NITROGEN", C, 1898, 1895,
  "Frank and Caro's discovery that calcium carbide absorbs nitrogen at high temperature to form calcium cyanamide, a nitrogen fertiliser.",
  "Calcium_cyanamide",
  "Calcium carbide is now made cheaply in the electric furnace from lime and coke. Barium carbide heated in nitrogen gives some barium cyanide. Plants need compounds of nitrogen such as salts of ammonia, and the world's stores of nitrate are limited.",
  "What might happen when calcium carbide is heated to bright redness in a stream of nitrogen?",
  "it takes up the nitrogen, giving a compound of calcium, carbon and nitrogen that slowly yields ammonia in moist soil",
  ["the nitrogen passes over it quite unchanged, since that gas is far too inert to join calcium or carbon at any heat a furnace can reach",
   "the carbide burns in the nitrogen as it would in air, giving off great heat and leaving only quicklime behind it in the tube",
   "the carbide gives all its carbon to the nitrogen as a poisonous gas, cyanogen, and leaves pure calcium metal behind in the tube"],
  "Adolph Frank and Nikodem Caro found in 1898 that calcium carbide absorbs nitrogen to form calcium cyanamide, a nitrogen fertiliser.",
  ["Frank", "Caro", "cyanamide", "Kalkstickstoff"],
  ["nitrogen fixation by carbide", "calcium cyanamide", "fertiliser yielding ammonia"])

q("CHE-1899-MIRROR-FORMS-AT-NITROGEN", C, 1899, 1897,
  "Pope and Peachey's resolution of an ammonium salt with four different groups on nitrogen into optically active forms, the first with an asymmetric atom other than carbon.",
  "William_Jackson_Pope",
  "The optical activity of carbon compounds is explained by a carbon atom bearing four different groups at the corners of a tetrahedron, so that two mirror-image forms can exist. In salts of ammonium a nitrogen atom is joined to four groups. A salt is made in which the nitrogen bears four different groups and no carbon atom bears four different groups, and it is crystallised with an optically active acid.",
  "What might be found?",
  "it can be split into two forms, mirror images of each other, which then turn polarised light equally in opposite directions",
  ["it gives only one form, however it is crystallised, since an atom other than carbon can never hold its four groups fixed in space",
   "it gives four forms, one for each group, since any of the four groups may lie uppermost on the nitrogen",
   "it gives two forms that turn back into each other within moments, so that neither can be kept apart"],
  "William Pope and Stanley Peachey resolved an ammonium salt with an asymmetric nitrogen into optically active forms in 1899.",
  ["Pope", "Peachey", "chiral", "chirality", "enantiomer"],
  ["optical activity at nitrogen", "asymmetric quaternary nitrogen", "resolution into mirror-image forms"])

q("CHE-1903-ARC-SPREAD-BY-A-MAGNET", C, 1903, 1900,
  "Birkeland and Eyde's nitrogen fixation: an electric arc spread into a broad disc by a strong magnetic field oxidises air to nitric oxide, quickly quenched.",
  "Birkeland%E2%80%93Eyde_process",
  "Air passed through an electric arc gives a little nitric oxide, which with water yields nitric acid. Only the hottest part of the arc makes the oxide, and the oxide breaks back into air unless the gas is cooled quickly. An electric arc is a stream of moving charges, and a magnet pushes sideways on a current.",
  "How might much more air be treated in the arc and cooled quickly?",
  "set the arc across the poles of a strong magnet, which drives it out into a broad flickering disc that the air streams through",
  ["pass the air very slowly through one long thin arc, so that each part of it stays long in the great heat and has time to turn wholly into oxide",
   "cool the electrodes with water so that the arc burns far cooler, since a cooler arc lets very much more of the nitric oxide survive",
   "run the arc in pure nitrogen without any oxygen, adding the oxygen only once the gas has cooled"],
  "Kristian Birkeland and Sam Eyde fixed nitrogen in 1903 with an electric arc spread into a disc by a magnetic field.",
  ["Birkeland", "Eyde", "Norsk Hydro"],
  ["magnetically spread arc", "nitrogen fixed as nitric oxide", "rapid quenching of hot gas"])

q("CHE-1922-SOLVENT-SPEEDS-THE-REARRANGEMENT", C, 1922, 1919,
  "Meerwein's carbocation mechanism for the camphene hydrochloride to isobornyl chloride rearrangement, shown by its speeding in ionising solvents and with Lewis-acid metal chlorides.",
  "Wagner%E2%80%93Meerwein_rearrangement",
  "Camphene hydrochloride changes on standing in solution into its isomer isobornyl chloride, in which the carbon skeleton has been rearranged. The change goes many times faster in solvents that favour the splitting of salts into ions, such as nitromethane and liquid sulphur dioxide, than in those that do not, such as benzene. Metal chlorides that readily take up a chloride ion, such as stannic chloride, speed it greatly.",
  "What might explain the change?",
  "the chlorine first leaves as a chloride ion, and the charged carbon framework left behind rearranges before the chloride joins it again",
  ["the chlorine moves from one carbon to the other within the molecule while all of its bonds stay whole, the solvent only shaking the molecule harder",
   "the solvent joins the molecule for a time and leaves it again with its carbon skeleton turned round, the chlorine unchanged",
   "the metal chlorides join the carbon ring, not as a chloride ion but whole, and carry part of it across"],
  "Hans Meerwein proposed in 1922 that the camphene hydrochloride rearrangement goes through a positively charged carbon intermediate (carbocation).",
  ["Meerwein", "Wagner", "carbocation", "carbonium"],
  ["carbocation intermediate", "ionisation of the carbon-chlorine bond", "skeletal rearrangement through an ion"])

q("CHE-1932-GLASS-AS-IRREGULAR-NETWORK", C, 1932, 1929,
  "Zachariasen's random network theory of glass: the same SiO4 units as in the crystal, linked at corners, but with no long-range order.",
  "William_Houlder_Zachariasen",
  "In quartz each silicon atom sits among four oxygen atoms and each oxygen joins two silicons, and silica glass has nearly the same density and nearly the same energy as quartz. X-rays give sharp spots from quartz, but from the glass only a few broad, diffuse rings. Glass softens gradually over a range of temperature rather than melting at one point.",
  "What might the glass be like at the scale of atoms?",
  "the same groups of four oxygens about each silicon, joined corner to corner as in quartz, but in a network with no repeating order",
  ["single molecules of silica, each silicon with two oxygens only, packed loosely together like those of a liquid, free of any bonds to their neighbours",
   "a true liquid whose atoms still flow slowly past one another, so that an old window pane grows thicker at its bottom edge over the years",
   "long chains of silicon and oxygen lying side by side like the fibres of wood, held to their neighbours only by very weak forces of attraction"],
  "William Zachariasen proposed in 1932 that glass is a continuous random network of the same bonding units as the crystal, without long-range order.",
  ["Zachariasen", "random network", "continuous random network"],
  ["continuous random network", "same local units as the crystal", "no long-range order"])
