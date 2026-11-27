# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Chemistry, batch 27 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

C = "chemistry"



q("CHE-1884-TWO-SUGARS-ONE-CRYSTAL", C, 1884, 1883,
  "Fischer's osazones: grape sugar (glucose) and fruit sugar (fructose) give the identical phenylosazone with excess phenylhydrazine, showing they share the rest of the chain.",
  "Osazone",
  "Phenylhydrazine joins with aldehydes and ketones at their carbon-oxygen group to give crystalline products with sharp melting points. Grape sugar carries an aldehyde group at the end of its six-carbon chain, while fruit sugar has the same formula but a ketone group on the second carbon. Heated with excess phenylhydrazine, each sugar takes up two molecules of the reagent, at the first and second carbons, and yellow crystals separate.",
  "How might the yellow crystals from the two sugars compare?",
  "identical in form and melting point, showing that the two sugars match all along the rest of the chain",
  ["clearly different in melting point, since an aldehyde sugar and a ketone sugar must keep their different ends in any product",
   "different in crystal shape, fruit sugar giving long thin needles where grape sugar gives broad flat plates",
   "mirror images of each other, turning light in opposite directions"],
  "Emil Fischer found in 1884 that grape sugar and fruit sugar give the same osazone with phenylhydrazine.",
  ["Fischer", "osazone", "glucosazone"],
  ["osazone formation", "glucose and fructose share configuration"])

q("CHE-1941-ABSORPTION-PEAK-BY-COUNTING-GROUPS", C, 1941, 1940,
  "Woodward's rules: the ultraviolet absorption maximum of alpha,beta-unsaturated ketones rises by a nearly fixed increment for each alkyl substituent on the double bond (and for exocyclic double bonds).",
  "Woodward's_rules",
  "Many natural products, steroids among them, carry a carbon-carbon double bond next to a ketone group, and their ultraviolet absorption peak is easily measured. Collected values for dozens of such compounds scatter between about 220 and 260 millionths of a millimetre. The compounds differ in how many carbon side chains are attached to the two carbons of the double bond.",
  "How might the peak position relate to their structure?",
  "it shifts to longer waves by a nearly constant step for each added branch, so that simple counting of branches predicts it",
  ["it is set mainly by the size of the whole molecule, the largest steroids absorbing at the longest waves",
   "it follows the number of rings in the molecule, each extra ring moving the peak to shorter waves",
   "it scatters at random from sample to sample, set by traces of impurity rather than structure"],
  "R. B. Woodward showed in 1941 that the absorption peak of unsaturated ketones can be predicted by adding fixed increments for each substituent.",
  ["Woodward", "Fieser"],
  ["structure from ultraviolet spectra", "additive substituent increments"])

q("CHE-1962-BIG-RING-INNER-HYDROGENS-SHIELDED", C, 1962, 1961,
  "Jackman and Sondheimer's NMR of [18]annulene: outer protons far downfield (~9.3 ppm), inner protons strongly upfield (~-3 ppm), confirming the aromatic ring current.",
  "Annulene",
  "In benzene the ring of electrons, driven round by the magnetic field of a proton resonance instrument, sets up a field of its own that adds to the applied field just outside the ring, so benzene's hydrogens appear well downfield of ordinary alkene hydrogens. A large flat ring of eighteen carbons with alternating double bonds has been made, with twelve hydrogens pointing outward and six pointing into the hole at its centre.",
  "What might its proton spectrum show when cooled?",
  "two signals, the outer hydrogens far downfield and the inner ones shifted upfield beyond any ordinary hydrogen",
  ["one signal for all eighteen hydrogens, far downfield like benzene, since every hydrogen sits beside the same ring of moving electrons",
   "two signals, the inner hydrogens far downfield and the outer ones near ordinary alkene values",
   "signals like those of a plain open-chain alkene, a ring this large carrying too little current"],
  "Jackman and Sondheimer showed in 1962 that [18]annulene's outer protons lie far downfield and its inner protons far upfield, proving a ring current.",
  ["Sondheimer", "Jackman", "annulene"],
  ["aromatic ring current", "NMR shielding inside rings"])

q("CHE-1964-INNER-ELECTRON-ENERGY-SHIFTS", C, 1964, 1963,
  "Siegbahn's group (Hagström, Nordling, Siegbahn): inner-shell electron binding energies measured by X-ray photoelectron spectroscopy shift by several eV with the chemical state of the atom (ESCA chemical shift).",
  "X-ray_photoelectron_spectroscopy",
  "X-rays of one sharp energy knock electrons out of the innermost shells of atoms in a solid, and a magnetic spectrometer measures the energy of each freed electron to a fraction of an electronvolt. Inner-shell electrons lie deep beneath the outer electrons that form chemical bonds. Sulphur occurs in compounds ranging from sulphides, where it carries extra electrons, to sulphates, where it gives electrons up to four oxygens.",
  "How might the sulphur inner-shell electron energies compare across such compounds?",
  "they shift by several electronvolts from compound to compound, the more oxidised sulphur holding its inner electrons tighter",
  ["they are identical in every compound, since inner electrons lie far too deep to feel how the outer electrons are shared in bonds",
   "they differ by thousands of electronvolts, as much as between neighbouring elements",
   "they spread into a broad smear in every compound, each line far too wide to read"],
  "Kai Siegbahn's group found in 1964 that inner-shell electron energies shift by several electronvolts with an atom's chemical state.",
  ["Siegbahn", "ESCA", "chemical shift", "photoelectron spectroscopy"],
  ["core-level chemical shift", "electron spectroscopy for chemical analysis"])
