# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Invention and engineering, batch 4 (v0.5, D30). Written to the v0.5 rules in
../AUTHORING.md: one option true, three plainly false by today's knowledge, all
definite claims. Draft: every item needs author audit and the modern-control screen."""
from common import q

I = "invention_engineering"

# ---------------- 1875 vantage ----------------

q("INV-1884-SPIRAL-HOLES-DISC", I, 1884, 1880,
  "Nipkow's scanning disc: a spinning disc with holes in a spiral breaks an image into lines for transmission over one wire.",
  "Nipkow_disk",
  "Selenium conducts electricity better in light than in darkness, so a current through it can follow the brightness of light falling on it. Proposals to send pictures by wire have needed one wire and one selenium cell for each point of the picture, so that a fair picture would need thousands of wires.",
  "How might a picture be sent over a single wire?",
  "spin a disc with holes in a spiral, so each hole sweeps one line of the picture past a selenium cell, and rebuild it with a like disc",
  ["coat a single wire with silver, which carries the light of the picture along it like water in a pipe, to be shown on a screen at the far end",
   "let one large selenium cell take in the whole picture at once, since it keeps the picture within it and gives it out again point by point",
   "send the whole picture at once along the wire as a single strong current, which a selenium cell at the far end turns back into the image"],
  "Paul Nipkow patented the spiral-hole scanning disc for sending pictures in 1884.",
  ["Nipkow", "television", "scanning disc"],
  ["mechanical scanning", "image broken into lines", "synchronised discs at both ends"])

q("INV-1887-SIDEWAYS-GROOVE-ON-DISC", I, 1887, 1880,
  "Berliner's gramophone: lateral-cut spiral groove on a flat disc, from which many copies can be pressed.",
  "Gramophone_record",
  "The talking machine records sound as dents pressed up and down into tinfoil wrapped on a turning cylinder. Each record is made one at a time by speaking into the machine, the foil wears out after a few playings, and no copies can be made from it.",
  "How might many lasting copies of one recording be made?",
  "cut the sound as a sideways wavy groove in a spiral on a flat disc, from which a metal mould can press many copies",
  ["record the sound as spots of light on a long strip of glass, which a second beam of light reads and turns back into sound",
   "press the tinfoil more deeply with a heavier needle, since deeper dents in the foil can be copied by tracing them by hand",
   "keep the voice in a sealed tube of air under pressure, which repeats the sound each time the tube is opened at one end"],
  "Emile Berliner patented the gramophone with lateral-cut disc records in 1887.",
  ["Berliner", "gramophone"],
  ["flat disc record", "lateral groove", "mass copying by pressing"])

q("INV-1891-GLOWING-EARTH-MANTLE", I, 1891, 1880,
  "The Welsbach gas mantle (thoria with 1 percent ceria), which glows brilliantly in a non-luminous gas flame.",
  "Gas_mantle",
  "Coal gas burned with air in a Bunsen burner gives a very hot flame but almost no light, while the open gas flame used for lighting is yellow, smoky and dim. A stick of lime heated in a very hot flame glows brilliantly, which is used for stage lighting. Some rare earths glow even more strongly than lime when heated.",
  "How might coal gas give a bright light?",
  "soak a fine cotton web in salts of rare earths and burn the cotton away, leaving a frail skeleton of the earths that glows white in a hot gas flame",
  ["coat the burner with fine platinum, which turns the gas itself into light by chemical action without any flame or heat being needed",
   "wash the gas through water before burning it, since the water takes out the impurities that make the ordinary flame dim and yellow",
   "burn the gas in pure oxygen inside a sealed glass bulb, since a flame shut off from the air gives out several times as much light"],
  "Carl Auer von Welsbach perfected the incandescent gas mantle (thoria with ceria) in 1891.",
  ["Welsbach", "gas mantle", "thoria", "ceria"],
  ["incandescent mantle", "rare earth oxides glow", "non-luminous flame heats the mantle"])

# ---------------- 1930 vantage ----------------

q("INV-1933-COLD-WATER-IN-THE-DAM", I, 1933, 1930,
  "Cooling the Hoover Dam concrete: build in blocks with embedded pipes carrying refrigerated water.",
  "Hoover_Dam",
  "A dam far larger than any yet built is to be made of concrete. Cement gives off heat as it sets, and a block of concrete so large would stay hot inside for more than a century, cracking as its surface cooled and shrank. The dam must be finished within a few years.",
  "How might the concrete be made to cool in time?",
  "pour it in separate blocks with pipes set inside, and pump cold water through them to carry off the heat before the blocks are joined",
  ["pour it all in one great body as fast as possible, since concrete poured at once cools evenly throughout and so it can never crack at all",
   "mix the concrete with plenty of extra water, which boils away as the cement sets and so carries all of the heat off into the air",
   "leave out the cement and bind the sand and stone with pure lime alone, since lime gives off no heat at all when it sets hard"],
  "Engineers of the Hoover Dam built it from 1933 in blocks cooled by water pumped through embedded pipes.",
  ["Hoover", "Boulder Dam"],
  ["embedded cooling pipes", "heat of cement hydration", "building in blocks"])
