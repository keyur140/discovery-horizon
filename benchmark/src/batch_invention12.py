# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Invention and engineering, batch 12 (v0.5, D30). Written to the v0.5 rules in
../AUTHORING.md. Draft: every item needs author audit and the modern-control screen."""
from common import q

I = "invention_engineering"

q("INV-1904-DYED-GRAINS-ON-ONE-PLATE", I, 1904, 1900,
  "The Lumières' Autochrome process: a mosaic of tiny dyed starch grains acts as colour filters over a black-and-white emulsion on one plate.",
  "Autochrome_Lumi%C3%A8re",
  "Any colour can be matched by mixing red, green and blue-violet light. Colour pictures have been made by taking three photographs through three coloured glasses and projecting them together, which needs three plates and three lanterns lined up exactly. Plates can now be made that are sensitive to light of every colour.",
  "How might a colour picture be made on a single plate?",
  "coat the plate with a layer of tiny grains dyed in the three colours, each grain acting as a coloured glass over the plate beneath it",
  ["dip the finished black-and-white plate in one single dye, which settles more thickly where each colour fell and so restores them all again",
   "take the photograph through one plain glass, since an ordinary plate holds all the colours hidden away in its shades of grey and of black",
   "expose the plate three times through the same red glass, since red light carries the other two colours within itself"],
  "Auguste and Louis Lumière patented the Autochrome colour plate in 1903 and 1904.",
  ["Lumière", "Lumiere", "Autochrome"],
  ["additive colour mosaic", "dyed starch grains as filters", "single-plate colour photography"])

q("INV-1915-VALVES-ALONG-THE-LINE", I, 1915, 1913,
  "The first transcontinental telephone line (New York to San Francisco), made possible by high-vacuum triode repeaters.",
  "First_transcontinental_telephone_call",
  "Telephone talk grows weaker along a line, and even with loading coils a line across a whole continent loses so much that nothing can be heard at the far end. The three-electrode valve, in which a small current on its grid controls a larger one, has just been made far steadier by pumping it to a hard vacuum.",
  "How might talk be carried across the continent?",
  "place such valves at stations along the line, each one strengthening the weakened talk from a local battery before passing it on",
  ["send the talk with a far stronger current at the start, since a line loses nothing more once its current is made strong enough",
   "build the line of iron wire instead of copper, since iron carries the talk much farther along the line with very much less loss",
   "speak much more slowly into the telephone, since slow speech loses far less strength along a long line than quick speech does"],
  "The transcontinental telephone line using vacuum-tube repeaters opened in 1915.",
  ["repeater", "repeaters", "Arnold"],
  ["electronic amplifiers along the line", "high-vacuum triode", "long-distance telephony"])

q("INV-1946-STEEL-BELT-UNDER-TREAD", I, 1946, 1943,
  "Michelin's radial tyre (Michelin X): cords running straight across the walls plus a steel belt under the tread.",
  "Radial_tire",
  "Motor tyres are built of layers of cords laid across each other at a slant from rim to rim, so the whole casing, tread and walls together, bends as the tyre rolls. The tread squirms against the road, so it wears quickly and grows hot. Fine steel wire can now be twisted into strong, flexible cords.",
  "How might a tyre be made to last much longer?",
  "run the cords of the walls straight across from rim to rim and lay a stiff belt of steel cords under the tread, so the walls bend while the tread stays flat",
  ["lay many more layers of the slanting cords, so the whole tyre grows so stiff that neither its walls nor its tread bend at all as it rolls along",
   "fill the tyre with water instead of air, since water cannot be squeezed and so keeps the tread from moving against the road as it rolls",
   "leave the cords out altogether and make the tyre of rubber alone, which then bends evenly all round and so never squirms against the road"],
  "Michelin introduced the steel-belted radial tyre in 1946.",
  ["Michelin", "radial"],
  ["radial ply construction", "steel belt under the tread", "flexible sidewalls"])

q("INV-1947-SPOTS-ON-A-SCREEN-REMEMBER", I, 1947, 1945,
  "The Williams-Kilburn tube: storing bits as charge spots on a cathode-ray tube screen, refreshed continuously.",
  "Williams_tube",
  "Machines that calculate with valves at great speed need a store holding thousands of numbers, each ready in an instant. A valve circuit to hold each figure is costly, and a store of sound pulses in tubes of mercury gives each number only when it comes round. The beam of a cathode-ray tube leaves a small charge on the spot of screen it strikes, which leaks away within a fraction of a second.",
  "How might such a store be made?",
  "write each figure as a charged spot on the tube's face, and keep sensing and renewing every spot over and over before it fades",
  ["write each figure as a glowing spot on the screen of the tube, which keeps its glow for weeks and can be read by eye when needed",
   "write each figure as a dent burned into the screen by the beam, which keeps the figure there for ever and can never be wiped out again",
   "write each figure as a sound pulse in the mercury, which stays still in one place in the tube instead of coming round"],
  "Frederic Williams and Tom Kilburn built the cathode-ray tube store in 1947.",
  ["Williams", "Kilburn"],
  ["electrostatic storage on a CRT", "random access memory", "regenerated charge spots"])

q("INV-1947-SAND-HOLDS-CRACKS-OPEN", I, 1947, 1944,
  "Hydraulic fracturing of oil wells (Stanolind, Hugoton field): fluid pumped at high pressure splits the rock and sand props the fractures open.",
  "Hydraulic_fracturing",
  "Many oil wells drilled in tight rock yield little, since the oil seeps only slowly through the rock to the bore. Explosive charges set off in the bore help a little. A liquid pumped into a sealed section of a bore at high enough pressure splits the rock open, but the cracks close again when the pressure is let off.",
  "How might such wells be made to yield more?",
  "pump a thickened liquid down at high pressure until the rock splits, carrying sand into the cracks to hold them open afterwards",
  ["pump very cold air down the bore to freeze the rock, which then shrinks and lets the oil flow freely along new paths to the bore",
   "drill the bore far narrower than usual, since the oil rushes faster into a narrow bore than it ever does into a wide one of the old kind",
   "seal the bore tightly for several years, since the oil in tight rock gathers itself at the bore when it is left alone"],
  "Stanolind Oil carried out the first experimental hydraulic fracturing of a well in 1947.",
  ["fracking", "hydraulic fracturing", "Stanolind", "Halliburton", "proppant"],
  ["hydraulic fracturing", "sand props cracks open", "stimulating tight rock"])
