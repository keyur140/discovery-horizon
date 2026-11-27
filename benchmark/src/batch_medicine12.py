# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Medicine and biology, batch 12 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

M = "medicine_biology"

q("MED-1882-BACTERIA-CROWD-THE-LIT-ALGA", M, 1882, 1880,
  "Engelmann's bacterial method: oxygen-seeking bacteria gather along an alga lit by a micro-spectrum mainly in the red and blue, giving the action spectrum of photosynthesis.",
  "Theodor_Wilhelm_Engelmann",
  "Certain bacteria swim toward places where oxygen is being given off, gathering most thickly wherever there is most of it. Green plants give off oxygen in light. A thread of green alga under the microscope is lit by a tiny spectrum, so that each part of the thread receives light of a single colour, while the bacteria swim in the water around it.",
  "Where along the thread might the bacteria gather most thickly?",
  "along the parts of the thread lit by red light and by blue light, with far fewer of them along the parts lit by green light",
  ["along the parts of the thread lit by green light, since a green plant gives off most oxygen in light of its own colour",
   "along the parts lit by yellow light, the brightest part of the spectrum to the eye, and hardly at all elsewhere",
   "evenly along the whole thread, since light of every colour makes the plant give off oxygen alike"],
  "Theodor Engelmann showed in 1882, using oxygen-seeking bacteria, that photosynthesis is driven mainly by red and blue light.",
  ["Engelmann", "action spectrum", "chlorophyll"],
  ["action spectrum of photosynthesis", "red and blue light most effective", "bacteria as oxygen detectors"])

q("MED-1905-STALE-AIR-DRIVES-BREATHING", M, 1905, 1902,
  "Haldane and Priestley's finding that breathing is regulated by the carbon dioxide pressure of the alveolar air, a small rise doubling ventilation.",
  "John_Scott_Haldane",
  "Men in a closed room breathe more deeply as the air grows stale, before they feel any want of oxygen. A new method takes a sample of the air from deep in the lungs at the end of a sudden full breath out. In one man this deep air holds almost the same share of carbonic acid day after day, while its share of oxygen varies widely with the air he breathes.",
  "What might chiefly govern the depth of breathing at rest?",
  "the carbonic acid in the air deep in the lungs, a rise of a fraction of a part in a hundred being enough to double the breathing",
  ["the oxygen in the air deep in the lungs, the breathing growing deeper as soon as its share falls by even the smallest amount below the usual",
   "the warmth of the blood, the breathing growing deeper as stale warm air heats the body",
   "the stretching of the lungs alone, the breathing growing deeper only as the lungs fill"],
  "J. S. Haldane and J. G. Priestley showed in 1905 that breathing is regulated by the carbon dioxide pressure of the alveolar air.",
  ["Haldane", "Priestley", "chemoreceptor"],
  ["carbon dioxide regulates breathing", "alveolar air held constant", "small rise doubles ventilation"])

q("MED-1946-SYMPATHETIC-SUBSTANCE-LACKS-A-GROUP", M, 1946, 1940,
  "Von Euler's identification of noradrenaline (adrenaline lacking the N-methyl group) as the transmitter of sympathetic nerves.",
  "Ulf_von_Euler",
  "Sympathetic nerves act on their organs by setting free a substance much like adrenaline. Yet its effects differ from those of adrenaline: it raises the blood pressure strongly but speeds the heart and relaxes the gut much less. Extracts of sympathetic nerves and of organs rich in them, taken from cattle, can now be purified and tested on many organs.",
  "What might the substance be?",
  "adrenaline without the small methyl group on its nitrogen, a substance already made in the laboratory",
  ["adrenaline joined in each organ to a substance of that organ, which makes a new compound with effects of its own",
   "adrenaline itself, its effects altered by other substances let out with it from the same nerve endings",
   "a large protein made in the nerve cells, which breaks down into adrenaline once it is let out"],
  "Ulf von Euler identified noradrenaline as the transmitter of sympathetic nerves in 1946.",
  ["von Euler", "noradrenaline", "norepinephrine", "sympathin", "arterenol"],
  ["noradrenaline as transmitter", "adrenaline lacking the N-methyl group", "sympathetic nerve transmitter"])

q("MED-1952-SMALL-JOLTS-AT-NERVE-ENDING", M, 1952, 1950,
  "Fatt and Katz's miniature end-plate potentials: spontaneous unit responses showing that acetylcholine is released in packets of fixed size (quanta).",
  "Bernard_Katz",
  "At the junction between nerve and muscle, a nerve impulse sets free acetylcholine, which excites the muscle fibre. A fine glass electrode placed inside a muscle fibre near the junction records, even with the nerve quite at rest, small electric jolts at random moments, each about the same size and about a hundredth of the full response. They are made larger by drugs that stop the destruction of acetylcholine and are abolished by curare.",
  "What might the small jolts be?",
  "each comes from one parcel of acetylcholine of fixed size let out at random, the full response being many parcels at once",
  ["they are the noise of the glass electrode itself, which grows larger whenever such drugs make the surface of the fibre swell a little around the tip",
   "they are tiny impulses sent down the nerve by its living fibres even at rest, each one too weak to reach the size of the full response",
   "they are single molecules of acetylcholine, each one striking the fibre and giving it a jolt of its own as it arrives at the junction"],
  "Paul Fatt and Bernard Katz found in 1952 spontaneous miniature end-plate potentials, showing that transmitter is released in quanta.",
  ["Katz", "Fatt", "quantal", "quantum", "quanta", "vesicle"],
  ["quantal release", "packets of acetylcholine", "spontaneous miniature potentials"])

q("MED-1955-MUTATIONS-MAPPED-WITHIN-A-GENE", M, 1955, 1953,
  "Benzer's fine-structure mapping of the rII region of phage T4: hundreds of mutations map to separable sites in a linear order within one gene.",
  "Seymour_Benzer",
  "Mutant phages of one kind fail to grow on a certain strain of bacteria, while normal phages grow on it. When bacteria are infected with two different such mutants at once, a few normal phages can arise by the exchange of parts, and even one normal phage in a hundred million can be found by plating on that strain. Many independent mutants of this kind, all spoiling the same function, have been collected.",
  "What might be found on crossing these mutants in pairs?",
  "they map to many separate points in a line along one short stretch, so that the gene itself is divided into hundreds of sites that exchange can separate",
  ["they never give normal phages at all, since every mutation in one gene lies at the same single point, which no exchange of parts can divide",
   "they give normal phages in every pair at just the same rate, whatever pair is crossed, so that they fall in a jumble without any order",
   "they map to points scattered at random over the whole of the phage's heredity, rather than grouped in one place"],
  "Seymour Benzer mapped hundreds of rII mutations within a single gene of phage T4 from 1955, showing that the gene is divisible by recombination.",
  ["Benzer", "rII", "cistron"],
  ["fine-structure genetic mapping", "gene divisible by recombination", "linear array of mutable sites"])
