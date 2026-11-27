# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Physics, batch 19 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

P = "physics"

q("PHY-1895-RAYS-CARRY-NEGATIVE-CHARGE", P, 1895, 1892,
  "Perrin's experiment: cathode rays entering a closed metal cylinder (Faraday cup) charge it negatively, and when deflected away by a magnet they no longer do.",
  "Jean_Baptiste_Perrin",
  "Some hold that cathode rays are waves in the ether, others that they are streams of charged particles. Hertz found that an electric field across the rays seemed not to bend them. A closed metal cylinder with a small opening, joined to an electroscope, can collect any charge that enters it, and a magnet can turn the rays aside so that they miss the opening.",
  "What might the electroscope show when the rays enter the cylinder, and when they are turned aside?",
  "a negative charge gathering while the rays go in, which stops when the magnet bends them off course, so the rays themselves bring it",
  ["a steady leaf in either case, the rays being mere waves of the ether, free of electricity, whatever the magnet does to them",
   "a negative charge in both cases alike, the charge coming from the gas in the tube",
   "a positive charge while the rays enter, since they drive the charge out"],
  "Jean Perrin showed in 1895 that cathode rays carry negative charge into a collecting cylinder.",
  ["Perrin", "Faraday cup", "Faraday cylinder"],
  ["cathode rays carry negative charge", "charge collected in a closed cylinder", "magnetic deflection removes the charge"])

q("PHY-1897-CHARGED-AIR-SEEDS-DROPS", P, 1897, 1894,
  "C. T. R. Wilson's finding that ions act as condensation nuclei: in dust-free air, X-rays greatly increase the number of drops formed on moderate supersaturating expansion.",
  "Charles_Thomson_Rees_Wilson",
  "Damp air that is suddenly expanded cools and forms a cloud on specks of dust. In air freed of all dust, a few drops still form when the expansion is large enough, and a dense fog when it is larger still. Rays of the new kind found by Röntgen make air conduct electricity, as though they broke some of its molecules into charged parts.",
  "What might happen in dust-free air expanded by the moderate amount when the new rays pass through it?",
  "far more drops form than without the rays, so the charged parts that the rays make act as seeds for the drops",
  ["just as few drops form as without the rays, since only specks of dust or salt can ever serve as the seeds of drops in air",
   "fewer drops form than without the rays, since the rays warm the air and so stop the drops from forming",
   "a few drops form at first but then dry away at once"],
  "C. T. R. Wilson showed in 1896-97 that ions produced by X-rays act as nuclei for cloud droplets.",
  ["Wilson", "condensation nuclei", "cloud chamber", "ions as nuclei"],
  ["ions as condensation nuclei", "supersaturation", "basis of the cloud chamber"])

q("PHY-1941-FAST-PARTICLES-LIVE-LONGER", P, 1941, 1938,
  "Rossi and Hall's measurement of muon decay in the atmosphere: fast mesons survive far longer than their rest lifetime, as relativistic time dilation predicts.",
  "Bruno_Rossi",
  "The penetrating particles of the cosmic rays, made high in the air, are unstable and decay in about two millionths of a second when at rest. Moving at nearly the speed of light, they would cover only some six hundred metres in that time. Counts are made of such particles of known speed on a mountain top and some two kilometres lower down.",
  "What might the counts show?",
  "far more survive the descent than their lifetime at rest would allow, the faster ones longest as their clocks run slow",
  ["just as many decay on the way down as their lifetime at rest allows, so that hardly any of those counted on the mountain are found lower down",
   "every one of them survives the descent, so that the counts at the two heights are exactly equal",
   "more are counted lower down, since the air below makes new ones"],
  "Bruno Rossi and David Hall measured the time dilation of atmospheric mesons in 1941.",
  ["Rossi", "Hall", "time dilation", "muon", "mesotron"],
  ["relativistic time dilation", "muon lifetime", "survival depends on speed"])

q("PHY-1944-HEAT-TRAVELS-AS-A-WAVE", P, 1944, 1941,
  "Peshkov's observation of second sound in superfluid helium II: heat propagates as a temperature wave at about 20 m/s, as the two-fluid model predicts.",
  "Second_sound",
  "Below about two degrees absolute, liquid helium conducts heat far better than any metal. It is pictured as two fluids mixed together: a part that flows without friction and carries no heat, and a normal part that carries all of it. The two parts can move through each other in opposite directions. A short pulse of heat is given to one end of a column of the cold liquid.",
  "How might the heat travel along the column?",
  "as a wave at a definite speed of about twenty metres a second, the two parts swinging against each other, so that heat moves like sound",
  ["by slow spreading, as in any other liquid, only much faster, the warmth dying away steadily with distance as it passes",
   "all at once, the whole column warming at the same instant, since the frictionless part carries heat without delay",
   "as an ordinary sound wave, at the usual speed of sound in the liquid"],
  "Vasily Peshkov observed second sound in superfluid helium in 1944, as predicted by Tisza and Landau.",
  ["Peshkov", "second sound", "two-fluid", "Landau", "Tisza"],
  ["temperature wave", "two-fluid model", "superfluid helium"])

q("PHY-1947-MESON-IGNORES-THE-NUCLEUS", P, 1947, 1944,
  "Conversi, Pancini and Piccioni's experiment: negative cosmic-ray mesons stopped in carbon mostly decay instead of being captured, so they interact far too weakly to be Yukawa's nuclear-force particle.",
  "Conversi%E2%80%93Pancini%E2%80%93Piccioni_experiment",
  "A particle of middle mass is believed to carry the force that holds the nucleus together, and the cosmic-ray particles of that mass are thought to be it. If so, a negative one coming to rest in matter should be pulled into a nucleus and swallowed long before it can decay, while a positive one, pushed away by nuclei, decays. Slow negative particles are stopped in iron and in carbon, and their decays are counted.",
  "What might be found?",
  "in carbon most of them decay rather than vanish, so that their grip on matter is far too feeble for the particle of the nuclear force",
  ["in iron and in carbon alike the negative particles are all swallowed by nuclei before a single one of them can decay",
   "the negative particles decay at once on stopping, in every material alike, faster than positive ones",
   "the negative particles split carbon nuclei apart as they stop"],
  "Marcello Conversi, Ettore Pancini and Oreste Piccioni showed in 1947 that negative cosmic-ray mesons in carbon decay rather than being captured.",
  ["Conversi", "Pancini", "Piccioni", "muon", "mesotron"],
  ["weak interaction of the cosmic-ray meson", "decay versus nuclear capture", "not the Yukawa particle"])

q("PHY-1952-GALAXIES-TWICE-AS-FAR", P, 1952, 1949,
  "Baade's revision of the Cepheid distance scale: classical (population I) Cepheids are brighter than the population II variables used for calibration, doubling extragalactic distances.",
  "Walter_Baade",
  "Distances to other galaxies rest on pulsing stars whose brightness is read from their period, a rule calibrated with pulsing stars in clusters of our own galaxy. With the new 200-inch telescope, the faint short-period variables common in old star clusters should be visible in the Andromeda nebula at the reckoned distance, yet they cannot be seen. Stars of galaxies fall into two kinds, young and old, with different colours.",
  "What might explain this?",
  "the young pulsing stars used for other galaxies are much brighter than the old ones of the rule, so the galaxies are twice as far",
  ["the Andromeda nebula is much nearer than reckoned, its faint stars hidden by its dust, so all galaxies are closer than thought",
   "the new telescope is less powerful than its makers claimed, so it fails to show such faint stars",
   "the short-period variables of the Andromeda nebula have all ceased to pulse"],
  "Walter Baade showed in 1952 that the extragalactic distance scale must be roughly doubled.",
  ["Baade", "Cepheid", "population I", "population II", "distance scale"],
  ["two stellar populations", "Cepheid recalibration", "distance scale doubled"])
