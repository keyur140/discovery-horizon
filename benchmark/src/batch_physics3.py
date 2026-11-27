# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Physics (with astronomy and earth science), batch 3. Draft v0.2: needs author audit."""
from common import q

P = "physics"

# ---------------- 1875 vantage ----------------

q("PHY-1884-FOURTH-POWER-GLOW", P, 1884, 1875,
  "Stefan–Boltzmann law: total radiation rises as the fourth power of absolute temperature (Stefan 1879, Boltzmann 1884).",
  "Stefan%E2%80%93Boltzmann_law",
  "Hot bodies give out more heat by radiation the hotter they are, and an old rule says the radiation rises by a fixed share for each degree. It has been argued from electricity and magnetism that light presses on what it strikes, so that radiation shut in a box behaves somewhat like a gas.",
  "How might the total radiation of a perfectly black body rise with its absolute temperature?",
  "as the fourth power of the absolute temperature",
  ["in simple proportion to the absolute temperature",
   "as the square of the absolute temperature",
   "by a fixed share for each degree, as the old rule says"],
  "Josef Stefan found the T^4 law from data in 1879; Ludwig Boltzmann derived it from thermodynamics in 1884.",
  ["Stefan", "Boltzmann", "Stefan-Boltzmann"],
  ["T to the fourth", "radiation pressure", "thermodynamic derivation"])

q("PHY-1893-PEAK-SHIFTS-WITH-HEAT", P, 1893, 1875,
  "Wien's displacement law: the wavelength of peak emission falls inversely with absolute temperature.",
  "Wien%27s_displacement_law",
  "An iron bar glows first dull red, then orange, then white as it is heated. The heat given out by a hot body is spread over waves of many lengths, and most of the radiation of a bar just red-hot lies in the unseen rays beyond the red.",
  "How might the wavelength of brightest radiation change with temperature?",
  "it grows shorter in inverse proportion to absolute heat",
  ["it stays the same at all heats, only the brightness growing",
   "it grows longer the hotter the body, as the red glow deepens",
   "it jumps from one fixed colour to another at certain set temperatures"],
  "Wilhelm Wien derived his displacement law in 1893.",
  ["Wien", "displacement law"],
  ["lambda_max T constant", "spectral shift", "black-body radiation"])

q("PHY-1886-RAYS-THROUGH-HOLED-POLE", P, 1886, 1875,
  "Goldstein discovers canal rays (positive rays) passing through a perforated cathode.",
  "Anode_ray",
  "In tubes emptied almost wholly of air, rays leave the negative pole and travel to the far end, and are bent by a magnet as negative electricity would be. If the negative pole is a plate pierced with holes, something might also travel the other way.",
  "What might be seen behind such a pierced negative pole?",
  "rays of positive charge, much heavier and bent far less by a magnet, streaming out through the holes",
  ["light from the glowing gas alone, since every ray in the tube flows from the negative pole",
   "the same rays from the negative pole, bent back by the plate and then sent out again through the holes",
   "a faint glow of the gas behind the pole, lit by the same rays leaking round, through the holes"],
  "Eugen Goldstein discovered canal rays in 1886.",
  ["Goldstein", "canal rays", "Kanalstrahlen", "anode rays"],
  ["positive ions", "large mass", "weak magnetic deflection"])

q("PHY-1900-LIGHT-PUSHES", P, 1900, 1875,
  "Lebedev measures the pressure of light (Nichols and Hull 1901).",
  "Pyotr_Lebedev",
  "It has been argued from electricity and magnetism that light should press on any surface it strikes. Little vanes, black on one side and bright on the other, are seen to spin when lit in a partly emptied bulb, but this seems to be the work of the warmed gas left in it.",
  "Does light itself push on what it strikes?",
  "yes, with a very small pressure that can be measured on thin vanes in a good vacuum",
  ["no, the spinning of the vanes is due wholly to the gas, and light itself pushes nothing",
   "yes, with a large force that drives the vanes, the gas playing no part at all",
   "no, light pulls slightly on what it strikes, as the vanes would show if the gas were gone"],
  "Pyotr Lebedev (1900) and Nichols and Hull (1901) measured radiation pressure.",
  ["Lebedev", "Nichols", "Hull", "radiation pressure"],
  ["radiation pressure", "Maxwell's prediction", "radiometer effect separated"])

q("PHY-1941-GREEN-LINE-HOT-IRON", P, 1941, 1875,
  "Edlén identifies the coronal lines as highly ionised iron, showing the corona is at about a million degrees.",
  "Bengt_Edl%C3%A9n",
  "During total eclipses the faint crown of light around the sun shows a bright green line that matches no element known on earth, and it is thought to come from a new element of the sun. Lines change their places when atoms are excited strongly, by great heat or electricity.",
  "What might give the green line of the sun's crown?",
  "atoms of iron in a strange, highly excited state, brought about by a heat of about a million degrees",
  ["a new element found only in the sun, which will one day be found on earth as well",
   "sunlight reflected from fine dust and ice, in the space just around the sun, at a heat of a few degrees",
   "hydrogen glowing in its usual way, but bent to green by the sun's great pull"],
  "Bengt Edlén identified the coronal green line as highly ionised iron (Fe XIV) in 1939 to 1941.",
  ["Edlén", "Edlen", "Grotrian", "coronium"],
  ["highly ionised iron", "million-degree corona", "forbidden lines"])

q("PHY-1956-RIFTED-OCEAN-RANGE", P, 1956, 1875,
  "Ewing and Heezen (with Tharp's maps) show a world-girdling mid-ocean ridge with a central rift valley.",
  "Mid-ocean_ridge",
  "Soundings taken across the Atlantic for the telegraph cables show, to everyone's surprise, that the middle of the ocean is shallower than the parts on either side, as if a great rise ran down its length. Earthquakes far out at sea are felt by ships.",
  "What might a full mapping of the ocean floors show?",
  "a mountain range running the length of every ocean, split along its crest by a deep valley",
  ["a flat plain covered with thick grey mud, with only a few scattered small islands rising from it",
   "the drowned remains of a sunken continent, with its old valleys and rivers",
   "a smooth bowl, deepest in the middle, like the bed of a very large lake"],
  "Maurice Ewing and Bruce Heezen, with Marie Tharp's mapping, announced the global rifted mid-ocean ridge in 1956.",
  ["Heezen", "Tharp", "Ewing", "mid-ocean ridge", "Mid-Atlantic Ridge"],
  ["global ridge system", "central rift", "seismicity along crest"])

q("PHY-1944-SOUND-TRAPPED-AT-DEPTH", P, 1944, 1875,
  "Ewing and Worzel discover the SOFAR (deep sound) channel.",
  "SOFAR_channel",
  "Sound travels faster in warm water than in cold, and faster under great pressure. In the sea, the water grows colder with depth for some way, while the pressure rises steadily all the way down. Sound waves bend toward the water in which they travel more slowly.",
  "What might happen to sound made at middle depth in the ocean?",
  "a layer at middle depth bends sound back into itself, carrying it thousands of miles",
  ["it fades away within a few miles, for water swallows up the sound far faster than air does",
   "it rises at once to the surface, where it escapes into the air above",
   "it sinks to the floor of the sea and is lost in the soft mud there"],
  "Maurice Ewing and J. Lamar Worzel demonstrated the SOFAR channel in 1944.",
  ["Ewing", "Worzel", "SOFAR", "sound channel"],
  ["sound speed minimum", "acoustic waveguide", "long-range propagation"])

# ---------------- 1913 vantage ----------------

q("PHY-1917-LIGHT-TRIGGERS-LIGHT", P, 1917, 1913,
  "Einstein proposes stimulated emission in his quantum theory of radiation.",
  "Stimulated_emission",
  "Atoms take in light of certain colours and give it out again of their own accord, jumping between fixed states. When atoms and light are shut in a hot box, they must come into a balance that gives the known law of black-body radiation.",
  "To give the right balance, what further process might be needed?",
  "light passing an excited atom can make it give out like light, in the same direction",
  ["light passing an excited atom can make it take in still more light, holding it longer",
   "light passing an excited atom always destroys it, so that it can give out no more light at all afterwards",
   "atoms may give out light only when struck by other atoms, never by light passing by"],
  "Albert Einstein introduced stimulated emission in 1916 to 1917.",
  ["Einstein", "stimulated emission", "induced emission", "A and B coefficients"],
  ["stimulated emission", "detailed balance", "Planck law derivation"])

q("PHY-1927-WHOLE-GALAXY-TURNS", P, 1927, 1913,
  "Oort shows the Milky Way rotates differentially about a distant centre.",
  "Jan_Oort",
  "Nearby stars show small motions that seem to follow two great streams in opposite directions. It has been suggested that our system of stars is a flat disc, and that the sun may lie well away from its centre.",
  "How might the stars of our system be moving?",
  "the whole disc turns about a distant centre, inner stars going faster",
  ["they all move about at random, like the molecules of a gas, with no common motion at all",
   "they all fall slowly toward the sun, which lies at the centre of the system",
   "they stand still, and only the sun moves among them through space"],
  "Jan Oort demonstrated the differential rotation of the galaxy in 1927 (after Lindblad, 1926).",
  ["Oort", "Lindblad", "differential rotation", "Oort constants"],
  ["galactic rotation", "differential rotation", "distant centre"])

q("PHY-1949-SLOPING-DEEP-QUAKE-ZONE", P, 1949, 1913,
  "Wadati (1928) and Benioff (1949) map deep earthquake zones sloping beneath ocean trenches.",
  "Wadati%E2%80%93Benioff_zone",
  "Most earthquakes start within a few miles of the surface, and the deepest ocean trenches lie close beside chains of volcanic islands, such as those of Japan. Some reports suggest that a few earthquakes start much deeper.",
  "Where might the deep earthquakes lie?",
  "on a slanting zone that dips from the trenches under the island chains, far down",
  ["in a flat layer at one depth everywhere, where the crust meets the deeper rock",
   "directly under the volcanoes themselves, in a narrow upright column of molten rock",
   "only under the middle of the great oceans, far from any land or trench"],
  "Kiyoo Wadati (1928) and Hugo Benioff (1949) described dipping zones of deep earthquakes.",
  ["Wadati", "Benioff", "subduction"],
  ["dipping seismic zone", "deep-focus earthquakes", "trench and arc"])

q("PHY-1948-STRONG-WESTERN-CURRENTS", P, 1948, 1913,
  "Stommel explains westward intensification of ocean currents by the latitude change of the Coriolis effect.",
  "Henry_Stommel",
  "The great ocean currents turn in vast circles, and the currents along the western side of each ocean, such as the Gulf Stream, are narrow, swift and deep, while the return flow on the eastern side is broad and slow. The turning effect of the earth on moving water grows stronger toward the poles.",
  "What might explain why the swift currents lie on the western side?",
  "the earth's spin acts more strongly nearer the poles, which crowds the return flow to the west",
  ["the winds are simply much stronger over the western parts of every ocean, driving the water harder",
   "the western oceans are deeper, so their water can flow much faster",
   "the moon's pull draws the water westward as the earth turns beneath it"],
  "Henry Stommel explained the westward intensification of wind-driven currents in 1948.",
  ["Stommel", "Munk", "westward intensification", "beta effect"],
  ["variation of Coriolis with latitude", "western boundary currents", "wind-driven gyres"])

q("PHY-1963-TINY-ERRORS-GROW", P, 1963, 1913,
  "Edward Lorenz shows sensitive dependence on initial conditions in a simple weather model (chaos).",
  "Edward_Norton_Lorenz",
  "It has been proposed that weather could be foretold by solving the laws of the air from careful measures of its present state. It has also been shown that in the motion of three bodies under gravity, very small changes at the start may lead to very different paths later.",
  "Could weather be foretold far ahead if the laws were solved exactly?",
  "no: tiny errors in the first measures grow, so forecasts fail after a week or two",
  ["yes: with exact laws and good enough measures, weather could be foretold for years",
   "yes, but only by watching the sun's spots, which set the weather far in advance",
   "no: weather follows no laws at all, being wholly a matter of mere chance from one day to the next"],
  "Edward Lorenz published 'Deterministic Nonperiodic Flow' in 1963.",
  ["Lorenz", "chaos", "butterfly effect", "strange attractor"],
  ["sensitive dependence on initial conditions", "limited predictability", "deterministic chaos"])

q("PHY-1950-WEATHER-BY-MACHINE", P, 1950, 1913,
  "Charney, Fjørtoft and von Neumann make the first numerical weather forecast on ENIAC.",
  "Numerical_weather_prediction",
  "It has been argued that weather follows from the laws of motion and heat applied to the air, given its state now. But solving these laws by hand for even one day ahead would take far longer than the day itself.",
  "How might weather be forecast from the laws of physics in time to be useful?",
  "solve simplified equations of the air step by step on fast machines",
  ["employ thousands of clerks to work the full equations by hand for each day",
   "match today's weather charts with past charts and expect the same weather to follow again",
   "it cannot be done, since the laws of the air will never be known"],
  "Jule Charney, Ragnar Fjørtoft and John von Neumann made the first computer weather forecast in 1950.",
  ["Charney", "Fjørtoft", "von Neumann", "ENIAC", "numerical weather"],
  ["numerical integration", "filtered equations", "electronic computing"])

q("PHY-1950-ICY-COMET-CORE", P, 1950, 1913,
  "Whipple's icy conglomerate ('dirty snowball') model of comet nuclei.",
  "Fred_Lawrence_Whipple",
  "Comets grow great tails of gas and dust as they near the sun, and some come back again and again, losing matter each time. Meteor showers follow the paths of comets. Most astronomers picture a comet's head as a loose swarm of grains and pebbles.",
  "What might a comet's head truly be?",
  "a solid lump of ices mixed with dust, a few miles across, boiling off as it nears the sun",
  ["a loose swarm of gravel and grains, held together only by their own weak pull",
   "a loose swarm of small stones and sand, lit by the sun's light",
   "a burning rock that gives off smoke as it falls toward the sun"],
  "Fred Whipple proposed the icy conglomerate model of the cometary nucleus in 1950.",
  ["Whipple", "dirty snowball", "icy conglomerate"],
  ["icy nucleus", "sublimation", "dust mixed with ices"])

q("PHY-1952-BUBBLES-ALONG-PATHS", P, 1952, 1913,
  "Glaser's bubble chamber.",
  "Bubble_chamber",
  "In moist air expanded suddenly, drops form along the paths of charged particles, showing their tracks. But gas is so thin that very fast particles pass through it leaving short tracks. A liquid heated above its boiling point under pressure can stay quiet, then boils at once where it is disturbed.",
  "How might the paths of very fast particles be seen in dense matter?",
  "send them through a liquid kept past its boiling point under pressure, then release it so bubbles form",
  ["make the moist-air chamber many times larger, so that particles passing through it leave much longer paths",
   "let them strike a thick photographic plate, and study the blackened grains under a lens",
   "freeze a block of clear ice around the paths of the particles, and look for the marks"],
  "Donald Glaser invented the bubble chamber in 1952.",
  ["Glaser", "bubble chamber"],
  ["superheated liquid", "bubble nucleation on ions", "dense target"])

q("PHY-1959-LIGHT-CLIMBING-TOWER", P, 1959, 1913,
  "The Pound–Rebka experiment measures gravitational redshift in a tower.",
  "Pound%E2%80%93Rebka_experiment",
  "It has been argued that clocks run slower where gravity is stronger, so that light rising from the sun should arrive slightly reddened. The effect on earth, over the height of a tower, would be only a few parts in a thousand million million.",
  "Would light sent up a tower arrive changed?",
  "yes, lowered in frequency by that tiny amount, which very sharp methods could measure",
  ["no, light keeps the same frequency however high it climbs",
   "yes, raised in frequency, as light falling into a well would be lowered",
   "yes, but only dimmed in brightness, its frequency staying the same"],
  "Robert Pound and Glen Rebka measured gravitational redshift over a 22.5 m tower in 1959 to 1960.",
  ["Pound", "Rebka", "Mössbauer", "gravitational redshift"],
  ["gravitational redshift", "equivalence principle", "Mössbauer spectroscopy"])

# ---------------- 1920 vantage ----------------

q("PHY-1957-ELEMENTS-BUILT-IN-STARS", P, 1957, 1920,
  "Burbidge, Burbidge, Fowler and Hoyle (B2FH) explain the origin of the elements in stars.",
  "B2FH_paper",
  "It has been suggested that stars shine by turning hydrogen into helium, for four hydrogen atoms weigh slightly more than one of helium. The elements are found in much the same proportions in the sun, the stars and meteorites, with iron unusually common.",
  "Where might the elements heavier than helium have been made?",
  "inside stars, built up step by step in their cores and scattered when stars explode",
  ["all at once at the beginning of the world, in just the same proportions that are seen today",
   "nowhere: the elements have always existed and never changed at all",
   "in the earth's hot core, from which volcanoes have thrown them out"],
  "The B2FH paper of 1957 set out stellar nucleosynthesis of the elements.",
  ["Burbidge", "Fowler", "Hoyle", "B2FH", "nucleosynthesis"],
  ["stellar nucleosynthesis", "iron peak", "supernova enrichment"])
