# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Chemistry, batch 29 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

C = "chemistry"



q("CHE-1915-STARCH-BACTERIUM-MAKES-SOLVENT", C, 1915, 1914,
  "Weizmann's acetone-butanol fermentation: a Clostridium (acetobutylicum) strain ferments maize starch to acetone and butanol (about 1:2), with hydrogen and carbon dioxide.",
  "Chaim_Weizmann",
  "Acetone is needed in bulk to make smokeless powder, and it has been made by heating wood. Some bacteria from soil and grain ferment starch where air is shut out, and one such strain grown on a maize mash gives off much gas, hydrogen and carbonic acid, while the mash takes on a strong smell of solvent.",
  "What might be distilled from the fermented mash?",
  "acetone and butyl alcohol in quantity, roughly one part of acetone to two of the alcohol",
  ["ordinary ethyl alcohol alone, as from a yeast fermentation, with the solvent smell coming from traces of fusel oil",
   "lactic acid and a little vinegar, the mash souring as milk does and yielding little of use for powder",
   "pure methyl alcohol, the same spirit as comes from wood"],
  "Chaim Weizmann showed by 1915 that a starch-fermenting bacterium yields acetone and butyl alcohol in quantity.",
  ["Weizmann", "Clostridium", "acetobutylicum"],
  ["acetone-butanol fermentation", "industrial microbiology"])

q("CHE-1918-GAS-ON-MICA-LEVELS-OFF", C, 1918, 1917,
  "Langmuir's adsorption on plane surfaces (mica, glass, platinum): adsorbed amount rises linearly at low pressure and saturates at about a monolayer (Langmuir isotherm).",
  "Langmuir_adsorption_model",
  "Gases such as nitrogen, carbon monoxide and methane are taken up on clean surfaces of mica, glass and platinum foil, the amount being measured from the fall in pressure in a closed vessel at the temperature of liquid air. The total surface of the sheets and foils is known. The pressure is raised step by step from very low values.",
  "How might the amount taken up change as the pressure is raised?",
  "it rises in proportion at first and then levels off at a limit near a single layer of molecules",
  ["it rises without limit, the gas piling up layer upon layer and finally condensing as a liquid film on the surface",
   "it rises in strict proportion to the pressure throughout, the surface acting like a solvent that dissolves the gas",
   "it stays the same at every pressure, the surface filling at the first trace of gas"],
  "Irving Langmuir found in 1918 that gas taken up on mica, glass and platinum levels off near a single molecular layer.",
  ["Langmuir", "monolayer", "isotherm"],
  ["adsorption saturation", "single molecular layer"])
