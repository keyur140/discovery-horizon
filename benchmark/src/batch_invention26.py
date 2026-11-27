# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Invention and engineering, batch 26 (v0.5, D30), with seeded option-length ranks (D33).
Draft: every item needs author audit and the modern-control screen."""
from common import q

I = "invention_engineering"



q("INV-1921-MAGNET-CUTS-OFF-THE-DIODE", I, 1921, 1920,
  "Hull's magnetron: in a cylindrical diode with an axial magnetic field, the anode current stays nearly constant and then cuts off sharply at a critical field, as electrons curl back before reaching the anode.",
  "Albert_W._Hull",
  "In a valve with a straight heated filament along the axis of a metal cylinder, electrons are pulled outward to the cylinder by its positive voltage. A coil around the valve can set up a magnetic field along the axis, which bends moving electrons into curves at right angles to the field, and stronger fields bend them into tighter curves.",
  "What might happen to the current reaching the cylinder as the field is raised steadily?",
  "it holds nearly steady and then falls almost to zero at one critical field, as the electrons curl back before they reach the cylinder",
  ["it falls smoothly in proportion to the field, as the electrons on their curved paths slowly lose speed before the cylinder",
   "it rises steadily, since the curved paths are longer and so give each electron more time to gain speed",
   "it stays exactly the same throughout, the field turning the paths sideways while every electron still arrives"],
  "Albert Hull found in 1921 that in his magnetron the current to the cylinder cuts off sharply above a critical magnetic field.",
  ["Hull", "magnetron", "cutoff"],
  ["magnetic cutoff of a diode", "magnetron"])

q("INV-1887-THREAD-SHOT-FROM-A-CROSSBOW", I, 1887, 1886,
  "Boys's quartz fibres: fused quartz drawn into extremely fine threads (by a crossbow bolt) gives torsion suspensions far more perfectly elastic, with far less creep, than silk or glass.",
  "Charles_Vernon_Boys",
  "Delicate torsion balances hang their beams on silk or glass threads. Silk creeps and twists back slowly after it is turned, so the zero drifts, while glass threads fine enough to be sensitive are hard to draw. Quartz can be melted in an oxyhydrogen flame, and a drop of it fixed to an arrow shot from a crossbow pulls out a thread of glassy quartz finer than a ten-thousandth of an inch.",
  "How might such a quartz thread serve as a torsion suspension?",
  "very well, twisting back exactly to its old zero after each turn, with far less creep than silk",
  ["poorly, since a thread drawn from melted quartz sets stiff and keeps whatever twist it is given, like a bent wire",
   "about as well as silk, since every thread this fine creeps and drifts in the same way whatever it is made of",
   "poorly, the thread being so brittle that it snaps under any beam"],
  "C. V. Boys showed in 1887 that fused-quartz threads drawn with a crossbow make extremely fine torsion suspensions nearly free of creep.",
  ["Boys", "quartz fibre", "quartz fiber"],
  ["fused quartz fibres", "torsion suspension"])

q("INV-1886-ALUMINA-IN-MOLTEN-CRYOLITE", I, 1886, 1885,
  "Hall–Héroult process: alumina dissolved in molten cryolite at about 1000 C is electrolysed in a carbon-lined cell, giving molten aluminium at the cathode and oxygen that burns the carbon anode.",
  "Hall–Héroult_process",
  "Aluminium is costly because it is made by heating its chloride with sodium. Passing a current through a water solution of an aluminium salt gives hydrogen at the cathode and leaves the aluminium in solution, while pure alumina melts at over two thousand degrees, too hot for any cell. The mineral cryolite, a fluoride of sodium and aluminium, melts near a thousand degrees.",
  "What might happen if alumina is stirred into molten cryolite in a carbon-lined pot and a strong current is passed?",
  "the alumina dissolves and is broken up, liquid metal pooling at the bottom of the vessel as oxygen eats away the carbon rod",
  ["the cryolite itself is split, giving sodium and fluorine, while the alumina floats unchanged on top of the bath",
   "the alumina sinks to the floor undissolved, and the current merely heats the bath until the pot cracks",
   "aluminium forms but at once burns back to alumina in the hot bath, leaving a crust of oxide"],
  "Charles Martin Hall and Paul Héroult found in 1886 that alumina dissolved in molten cryolite can be electrolysed to give aluminium cheaply.",
  ["Héroult", "Heroult", "Charles Martin Hall"],
  ["aluminium electrolysis", "molten salt solvent"])
