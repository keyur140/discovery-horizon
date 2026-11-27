# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Physics, batch 25 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

P = "physics"



q("PHY-1880-FILTERED-AIR-STAYS-CLEAR", P, 1880, 1879,
  "Aitken's dust and fog experiments: water vapour condenses into fog on dust particles; air filtered of dust stays clear when cooled by expansion, though supersaturated.",
  "John_Aitken_(meteorologist)",
  "When damp air in a glass vessel is cooled suddenly by letting a little of it out, a fog of fine drops fills the vessel. Ordinary air carries countless fine motes of dust, visible in a sunbeam. Air can be drawn into the vessel through a thick plug of cotton wool, which holds back such motes, and then wetted and cooled by the same amount.",
  "What might appear in the filtered air when it is cooled?",
  "hardly a drop, the air staying clear though oversaturated until some dusty air is let back in",
  ["the same dense fog as before, since the drops form out of the water vapour itself whenever the air is cooled far enough",
   "a far denser fog, the cotton having freed the vapour of dust that soaks it up",
   "a shower of large drops at once, which fall to the floor of the vessel"],
  "John Aitken showed in 1880 that fog drops form on dust particles, so dust-free air stays clear when cooled.",
  ["Aitken", "condensation nuclei", "cloud condensation"],
  ["condensation nuclei", "supersaturation"])

q("PHY-1888-METAL-PRISM-BENDS-TO-THE-EDGE", P, 1888, 1887,
  "Kundt's metal prisms: thin electrolytic prisms of silver, gold and copper have refractive indices below one, deviating light toward the apex.",
  "August_Kundt",
  "Metals are so opaque that their refractive index has been inferred only indirectly, from light reflected at their surfaces. Silver, gold and copper can be deposited by electrolysis as wedge-shaped films on platinised glass, so thin at the edge that light passes through them. A narrow beam is sent through such a wedge, which forms a prism with a tiny angle.",
  "How might a silver wedge bend the transmitted beam?",
  "bend it toward the thin edge, the index of silver being well under one",
  ["bend it strongly away from the thin edge, the index of silver being several units like the densest glass",
   "let it pass straight through unbent, a metal layer that thin being far too slight to refract light at all",
   "spread it into colours far more widely than glass, while bending it away from the edge like any prism"],
  "August Kundt found in 1888 that thin prisms of silver, gold and copper have refractive indices below one.",
  ["Kundt"],
  ["refractive index below one", "optics of metals"])

q("PHY-1893-SQUEEZE-CHARGED-CRYSTAL-IN-A-FIELD", P, 1893, 1892,
  "Pockels effect: in crystals lacking a centre of symmetry (quartz, tourmaline) the field-induced birefringence is linear in the electric field, unlike the quadratic Kerr effect.",
  "Pockels_effect",
  "Kerr found that glass and many liquids placed in a strong electric field become doubly refracting, the effect growing as the square of the field so that reversing the field leaves it unchanged. Quartz and tourmaline crystals lack a centre of symmetry, and squeezing them gives electric charges of opposite sign on opposite faces, which change places when the squeeze is replaced by a pull.",
  "How might the field-induced double refraction of such crystals depend on the field?",
  "in simple proportion to the field, changing sign when the field is reversed",
  ["as the cube of the field, rising far faster than in glass because the ordered crystal magnifies it",
   "it appears only above a sharp threshold field and then jumps to one fixed value, whatever the field",
   "it shrinks as the field grows, the crystal's own natural double refraction being calmed by the field"],
  "Friedrich Pockels showed in 1893 that in crystals such as quartz the electrically induced double refraction is proportional to the field.",
  ["Pockels", "linear electro-optic"],
  ["linear electro-optic effect", "crystal symmetry"])
