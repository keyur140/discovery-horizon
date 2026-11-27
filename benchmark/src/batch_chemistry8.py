# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Chemistry, batch 8 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md.
Draft: every item needs author audit and the modern-control screen."""
from common import q

C = "chemistry"

q("CHE-1882-CELL-VOLTAGE-IS-NOT-THE-HEAT", C, 1882, 1875,
  "Helmholtz's free energy: a cell's EMF is set by the free energy of its reaction, differing from the heat of reaction by a term in dE/dT.",
  "Gibbs%E2%80%93Helmholtz_equation",
  "It is widely held that the electromotive force of a galvanic cell is fixed by the heat its chemical reaction would give if carried out in a calorimeter, all of that heat turning into electrical work. For some cells the measured force agrees with this rule, but for others it is clearly larger or smaller, and these are the cells whose force changes most with temperature.",
  "What might really fix the force of a cell?",
  "only the share of the chemical energy that is free to do work, which falls short of or exceeds the whole heat by an amount set by its thermal coefficient",
  ["the full heat of the reaction in every case, the cells that disagree being faulty ones whose zinc or copper is impure or partly dissolved",
   "the weight of metal dissolved alone, so that the same weight of any metal gives the same force whatever chemical change takes place",
   "the size of the plates alone, so that a cell with plates of twice the area gives twice the force whatever the reaction inside it is"],
  "Hermann von Helmholtz showed in 1882 that the EMF of a cell is fixed by the free energy of its reaction.",
  ["Helmholtz", "free energy", "Gibbs"],
  ["free energy sets the EMF", "temperature coefficient of EMF", "heat of reaction not fully convertible"])

q("CHE-1925-FEW-ACTIVE-SPOTS", C, 1925, 1920,
  "H. S. Taylor's theory of active centres: only a small fraction of a catalyst's surface (peaks, edges, corners) is catalytically active.",
  "Hugh_Stott_Taylor",
  "Finely divided nickel speeds the joining of hydrogen to oils. Very small traces of certain poisons, far too little to cover the whole metal surface even one molecule deep, stop its action entirely. Heating the nickel strongly, which smooths its surface, weakens its action much more than it reduces the surface area.",
  "What might these facts show about the surface of the catalyst?",
  "only a small part of the surface does the work, at spots such as peaks and edges, which the poison covers first",
  ["the whole surface works equally, and the poisons act by spreading through the bulk of the metal and changing it all",
   "the surface does no work at all, the nickel acting by a vapour it gives off, which the poisons and heat both stop",
   "the whole surface works equally, and the poisons act on the hydrogen in the gas, not on the surface of the nickel"],
  "Hugh Stott Taylor proposed active centres on catalyst surfaces in 1925.",
  ["Taylor", "active site", "active centre", "active center"],
  ["active sites", "small fraction of surface active", "catalyst poisoning"])

q("CHE-1952-NEW-ELEMENTS-IN-THE-BLAST-DUST", C, 1952, 1950,
  "Ghiorso and colleagues' discovery of einsteinium and fermium in the debris of the first hydrogen-bomb test.",
  "Einsteinium",
  "Elements beyond uranium have been made one step at a time in reactors, each new nucleus taking up one neutron and then changing into the next element. A very great flood of neutrons for a millionth of a second is given off by a large thermonuclear explosion. Coral dust collected from the site of such a test, rich in uranium from the device, has been examined.",
  "What might be found in the dust?",
  "new elements heavier than any yet made, built up when uranium nuclei took up many neutrons at once and then changed by beta decay",
  ["nothing new, since a nucleus can take up only one neutron at a time, so no element beyond the reactor-made ones can form",
   "only lighter elements, since the great heat breaks every heavy nucleus apart and leaves nothing heavier than iron in the dust",
   "only gold and lead, since the flood of neutrons turns uranium back into the stable heavy metals from which it once formed"],
  "Albert Ghiorso and colleagues identified einsteinium and fermium in the debris of the 1952 Ivy Mike test.",
  ["einsteinium", "fermium", "Ghiorso", "Ivy Mike"],
  ["rapid multiple neutron capture", "new heavy elements", "transuranium elements in bomb debris"])
