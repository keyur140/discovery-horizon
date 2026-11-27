# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Physics, batch 22 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

P = "physics"


q("PHY-1883-HEAVY-LAYER-ON-LIGHT-TOPPLES", P, 1883, 1880,
  "Rayleigh's analysis of the instability of a heavy fluid resting on a lighter one: small disturbances of the interface grow exponentially, short waves fastest unless limited by surface tension (later the Rayleigh-Taylor instability).",
  "Rayleigh%E2%80%93Taylor_instability",
  "A layer of heavy liquid rests on a layer of lighter liquid in a tall vessel, the surface between them perfectly flat, so that in that state every part is balanced. Ripples on the surface between two liquids are known to run to and fro when the heavier liquid lies below, gravity pulling each crest back down.",
  "What might happen to small ripples on the surface between them when the heavier liquid lies above?",
  "they grow instead of running, the heavy liquid falling through in fingers, the short ripples growing fastest unless held back by surface tension",
  ["they run to and fro just as when the heavy liquid lies below, but more slowly, since gravity acts on both liquids equally whichever lies on top, and the layers stay in place",
   "they die away at once, the weight of the upper layer pressing every crest flat again, so the heavy layer rests on the light one for as long as the vessel is kept still",
   "they grow only if the two liquids mix, the long ripples growing fastest"],
  "Lord Rayleigh showed in 1883 that small disturbances grow when a heavy fluid rests on a lighter one.",
  ["Rayleigh", "Taylor", "Rayleigh-Taylor"],
  ["interface instability", "exponential growth of ripples", "short waves grow fastest"])

q("PHY-1889-PENDULUM-FEELS-A-FAR-QUAKE", P, 1889, 1887,
  "Rebeur-Paschwitz's recording at Potsdam and Wilhelmshaven of seismic waves from a Japanese earthquake: the first recorded teleseism.",
  "Ernst_von_Rebeur-Paschwitz",
  "Very delicate horizontal pendulums in Potsdam and Wilhelmshaven, built to record tiny tilts of the ground from the pull of the moon, show on a certain April morning a sudden train of swings lasting more than an hour, the same at both places, though no earthquake is felt anywhere in Germany. About an hour earlier a strong earthquake shook Tokyo.",
  "What might the swings be?",
  "waves from the Tokyo earthquake, carried through and around the whole earth and recorded far away",
  ["a local slip of the ground beneath northern Germany, too slight to be felt but strong enough to set both pendulums swinging together",
   "a storm of the earth's magnetism, which pulls on the steel of the pendulums, as such storms move compass needles all over the world",
   "the pull of the moon itself, which tilts the ground in a sudden jerk once a month as it crosses the meridian"],
  "Ernst von Rebeur-Paschwitz recorded in 1889 the waves of a Japanese earthquake on pendulums in Germany, the first distant earthquake record.",
  ["Rebeur-Paschwitz", "Rebeur", "teleseism", "teleseismic"],
  ["seismic waves cross the whole earth", "distant earthquake recorded", "sensitive pendulum instruments"])

q("PHY-1890-FILINGS-CONDUCT-AFTER-A-SPARK", P, 1890, 1888,
  "Branly's discovery that loose metal filings, normally poorly conducting, become conducting when electric sparks (electromagnetic waves) occur nearby, and are restored by tapping (the coherer).",
  "Coherer",
  "A glass tube loosely filled with metal filings between two plugs passes almost no current from a battery, the filings touching only at a few poor contacts. Electric sparks from an induction coil are made some distance away across the room, with no wire joining the coil to the tube. Such sparks are known to send out electric waves.",
  "What might the sparks do to the tube?",
  "make the filings conduct well at once, the tube staying conductive until it is tapped",
  ["heat the filings slowly through the air, so that the current through them rises steadily by a little with each spark and falls again in the cold",
   "make the filings repel each other, so the tube passes even less current than before, until the sparks have stopped for some minutes",
   "charge the glass tube itself, making a faint glow among the filings that lasts as long as each spark and vanishes with it"],
  "Édouard Branly found in 1890 that metal filings become conducting when sparks occur nearby, and are reset by tapping.",
  ["Branly", "coherer"],
  ["filings cohere under electric waves", "detector of electric waves", "reset by tapping"])

q("PHY-1896-CURRENT-IN-RAYED-AIR-LEVELS-OFF", P, 1896, 1895,
  "Thomson and Rutherford's ion theory of conduction in gases exposed to X-rays: the current rises with voltage and then saturates, because the rays produce ions at a fixed rate.",
  "J._J._Thomson",
  "Air exposed to the new rays from a discharge tube conducts electricity between two charged plates, and keeps conducting for a short while after the rays are cut off. The voltage between the plates can be raised step by step while the strength of the rays is kept the same.",
  "How might the current change as the voltage is raised?",
  "rise at first with the voltage, then level off at a value fixed by the strength of the rays",
  ["rise in strict proportion to the voltage without any limit, as it does in a metal wire, the rays simply making the air a weak conductor like a metal",
   "fall as the voltage rises, since a strong field drives the rays out of the space between the plates and so stops the air from conducting",
   "stay the same at every voltage, since the current is carried by the rays themselves rather than by the air"],
  "J. J. Thomson and Ernest Rutherford showed in 1896 that the current through X-rayed gas saturates, as the rays make ions at a fixed rate.",
  ["Thomson", "Rutherford", "saturation current"],
  ["saturation current", "ions produced at a fixed rate", "recombination at low fields"])
