# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Physics, batch 16 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

P = "physics"

q("PHY-1897-RAYS-SIFTED-BY-REFLECTION", P, 1897, 1894,
  "Rubens and Nichols's residual rays (Reststrahlen): repeated reflection from rock salt, fluorite or quartz isolates nearly monochromatic long-wave infrared.",
  "Heinrich_Rubens",
  "A hot body gives out heat rays of every length at once. Rock salt and fluorspar each have a narrow band of long heat rays that they absorb very strongly, and in that same band their polished faces reflect the rays almost wholly, while rays of other lengths are mostly let through or only weakly reflected.",
  "How might nearly pure rays of one long wavelength be got from a hot body?",
  "reflect the rays from several polished faces of the crystal in turn, so that after a few reflections only the strongly reflected band is left",
  ["pass the rays through a thick block of the crystal, which lets the rays of its own strong band go through it while it holds back the rest",
   "heat the body far less, so that it gives out the long heat rays of that band alone, the shorter ones dying away",
   "pass the rays through a glass prism, which spreads the long heat rays out by their length"],
  "Heinrich Rubens and Ernest Nichols isolated long-wave infrared 'residual rays' by repeated crystal reflection in 1897.",
  ["Rubens", "Nichols", "Reststrahlen", "residual rays"],
  ["selective reflection at absorption band", "repeated reflection isolates a band", "long-wave infrared"])

q("PHY-1899-AIR-ITSELF-MAKES-SKY-BLUE", P, 1899, 1895,
  "Rayleigh's conclusion that scattering by the air molecules themselves, without dust, accounts for the blue of the sky.",
  "Rayleigh_scattering",
  "Fine particles far smaller than a wavelength of light scatter it in proportion to the inverse fourth power of the wavelength, so they scatter blue light much more than red, and the blue of the sky is put down to fine dust and droplets in the air. The number of molecules in a given volume of air is now known roughly, and the sky is a deep blue even high on mountains, where the air is clean.",
  "What might chiefly cause the blue of a clear sky?",
  "the air's own molecules, so many that they give the whole of the blue by themselves",
  ["fine dust and droplets alone, since a molecule is far too small to scatter enough light to be seen, however many there are",
   "the light of the sun bent within droplets of the upper air, as in a rainbow, the blue being bent furthest of all",
   "the blue of the sea, reflected back down to us from the high upper layers of the air far above it"],
  "Lord Rayleigh showed in 1899 that scattering by air molecules themselves accounts for the blue of the sky.",
  ["Rayleigh", "molecular scattering", "Rayleigh scattering"],
  ["scattering by molecules", "inverse fourth power of wavelength", "blue sky without dust"])

q("PHY-1961-RED-BEAM-GIVES-ULTRAVIOLET", P, 1961, 1960,
  "Franken's second-harmonic generation: a ruby laser beam focused into quartz produces a trace of ultraviolet light at twice the frequency.",
  "Second-harmonic_generation",
  "The new optical maser of ruby gives pulses of red light far brighter than any lamp, with an electric force approaching that within atoms. In ordinary optics a crystal answers light in strict proportion to its electric force, and so passes light of the same colour only. The answer of any crystal must depart from strict proportion if the force is great enough.",
  "What might come out when the red beam is focused through a quartz crystal?",
  "mostly red light, along with a faint trace of ultraviolet light at exactly twice the frequency of the red, made within the crystal",
  ["red light alone, its colour kept as it was, the crystal's answer staying in strict proportion at every brightness",
   "light of every colour at once, the crystal glowing white with the heat of the beam it has taken in",
   "deep red light beyond sight at half the frequency, the crystal halving every wave"],
  "Peter Franken and coworkers observed optical second-harmonic generation in quartz in 1961.",
  ["Franken", "second harmonic", "second-harmonic", "frequency doubling", "nonlinear optics"],
  ["nonlinear response of a crystal", "frequency doubling", "intense laser light"])

q("PHY-1964-LONG-LIVED-KAON-GIVES-TWO", P, 1964, 1961,
  "Christenson, Cronin, Fitch and Turlay's discovery of CP violation: long-lived neutral kaons decay to two pions about once in 500.",
  "CP_violation",
  "Neutral K particles come in two kinds: a short-lived kind that decays into two pions, and a long-lived kind that decays into three. A law of symmetry, combining the exchange of matter for antimatter with mirror reflection, is believed to forbid the long-lived kind from decaying into two. A beam is sent far enough down an empty pipe that every short-lived one has decayed.",
  "What might a careful count of the decays far down the beam show?",
  "about one decay in five hundred gives two pions, so the combined symmetry is broken by a small amount",
  ["every decay gives three pions, the long-lived kind keeping strictly to the law, as every test before has shown",
   "about half of the decays give two pions, the beam having turned back into short-lived particles as it travelled",
   "the long-lived particles decay into gamma rays alone, the pions being made only near the target"],
  "Christenson, Cronin, Fitch and Turlay found in 1964 that long-lived neutral kaons sometimes decay into two pions, violating CP symmetry.",
  ["CP violation", "Cronin", "Fitch", "kaon"],
  ["two-pion decay of long-lived kaon", "broken CP symmetry", "small violation"])

q("PHY-1964-RESISTANCE-RISES-AS-IT-COOLS", P, 1964, 1960,
  "Kondo's explanation of the resistance minimum in metals with magnetic impurities: spin-flip scattering of conduction electrons grows logarithmically at low temperature.",
  "Kondo_effect",
  "The electrical resistance of a pure metal falls as it is cooled and levels off at a small value. Gold holding a trace of iron behaves otherwise: cooled, its resistance falls to a least value at some ten degrees above absolute zero and then rises again as it is cooled further. Each iron atom in the gold carries a small magnet of its own, and the effect grows with the amount of iron.",
  "What might cause the rise in the cold?",
  "conduction electrons scattering off the iron atoms while flipping their magnets, which grows stronger the colder it gets",
  ["the iron atoms gather into small lumps as the metal cools, which block the electrons more and more the colder the gold grows",
   "the gold begins to turn superconducting, and its resistance always rises a little just before it vanishes",
   "the gold shrinks as it is cooled, squeezing the electrons closer together until they block one another"],
  "Jun Kondo explained the resistance minimum of dilute magnetic alloys by spin-flip scattering in 1964.",
  ["Kondo", "resistance minimum", "s-d exchange"],
  ["magnetic impurity scattering", "spin-flip of the impurity", "scattering grows as temperature falls"])

q("PHY-1965-HUMPS-PASS-THROUGH-UNCHANGED", P, 1965, 1962,
  "Zabusky and Kruskal's numerical discovery of solitons in the Korteweg-de Vries equation: solitary waves collide and emerge unchanged apart from a phase shift.",
  "Soliton",
  "A computing machine follows waves in a shallow channel by an equation in which long humps steepen and short ripples spread out, the two effects balancing in a single lone hump that moves without change of shape. Begun with a smooth wave, the computed wave breaks up into a train of separate humps, the taller ones moving faster than the smaller.",
  "What might happen when a taller hump overtakes a smaller one?",
  "they pass through one another and come out with their shapes and speeds as before, only shifted a little in place",
  ["they merge into one hump for good, which carries on at a speed halfway between the two speeds that the humps had before",
   "the smaller hump is broken up into small ripples that spread out and die away, while the taller hump goes on alone down the channel",
   "the taller hump slows to the speed of the smaller, and the two go on side by side together"],
  "Norman Zabusky and Martin Kruskal found in 1965 that solitary waves of the KdV equation collide and emerge unchanged; they named them solitons.",
  ["soliton", "Zabusky", "Kruskal", "Korteweg", "KdV"],
  ["solitary waves keep identity after collision", "nonlinearity balances dispersion", "phase shift"])

q("PHY-1968-CLOCKLIKE-RADIO-PULSES", P, 1968, 1965,
  "Pulsars (Bell and Hewish, 1967), explained by Gold in 1968 as rapidly rotating neutron stars sweeping a beam past the Earth.",
  "Pulsar",
  "A radio telescope built to study the twinkling of radio sources records, from one spot in the sky, sharp pulses arriving every 1.337 seconds, kept to better than one part in ten million, each lasting a few hundredths of a second. The spot keeps its place among the stars. A body cannot send out a pulse much shorter than the time light takes to cross it.",
  "What might be sending the pulses?",
  "a tiny dense star no bigger than a city, turning once for each pulse and sweeping a beam past us",
  ["signals sent by beings on a planet of another star, since only a made clock could keep time as steady as this one",
   "a large ordinary star swelling and shrinking once every 1.337 seconds, giving out a burst at its smallest",
   "a radio station on the earth, its pulses sent back down to the telescope from the upper air at a fixed and steady rate"],
  "Jocelyn Bell and Antony Hewish discovered pulsars in 1967; Thomas Gold explained them as rotating neutron stars in 1968.",
  ["pulsar", "Hewish", "Bell", "neutron star", "Gold"],
  ["rapidly rotating neutron star", "lighthouse beam", "pulse width limits source size"])
