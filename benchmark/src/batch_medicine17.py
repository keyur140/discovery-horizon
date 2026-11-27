# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Medicine and biology, batch 17 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

M = "medicine_biology"

q("MED-1961-UNFOLDED-ENZYME-FOLDS-BACK", M, 1961, 1958,
  "Anfinsen's refolding of ribonuclease: the reduced, unfolded enzyme regains its native disulphide bonds and full activity on its own, so the amino acid sequence determines the structure.",
  "Anfinsen%27s_dogma",
  "Ribonuclease, a small ferment, is a single chain of 124 amino acids held in its shape by four bridges of sulphur. In strong urea with a reducing agent the bridges are broken, and the chain loses its shape and all its power to act. Its eight sulphur atoms could be paired into four bridges in 105 different ways.",
  "What might happen when the urea and reducing agent are slowly taken away in air?",
  "the chain folds back by itself into its proper shape with the proper bridges, and nearly all its power returns",
  ["about one chain in a hundred folds back properly, the bridges joining at random among the 105 ways, so that very little of the power returns",
   "the chains join one another into long threads, as the white of an egg does when it is boiled, and stay so",
   "the chain stays loose and tangled, since the shape of a ferment is given only inside the living cell"],
  "Christian Anfinsen showed around 1961 that unfolded ribonuclease refolds spontaneously into its active form.",
  ["Anfinsen", "refolding", "protein folding"],
  ["sequence determines structure", "spontaneous refolding", "correct disulphide pairing"])

q("MED-1962-SECOND-HORMONE-LOWERS-CALCIUM", M, 1962, 1959,
  "Copp's discovery of calcitonin: perfusing the thyroid-parathyroid glands with high-calcium blood released a hormone that rapidly lowers blood calcium.",
  "Calcitonin",
  "The parathyroid glands, lying on the thyroid, make a hormone that raises the calcium of the blood, and their removal lets it fall slowly over many hours. In dogs, the thyroid and parathyroid glands were fed for a time with blood rich in calcium, through their own vessels. The calcium of the whole dog's blood then fell, faster than removing the parathyroids could have made it fall.",
  "What might explain the fast fall?",
  "faced with too much calcium the glands give out a second hormone that lowers the calcium of the blood",
  ["the parathyroid hormone itself lowers the calcium when made in large amounts, its action turning about when the calcium is high",
   "the rich blood clots in the vessels of the glands, and the calcium is held fast within the clots formed there",
   "the calcium is passed out at once by the kidneys, the glands playing their part only slowly"],
  "Harold Copp discovered calcitonin, a calcium-lowering hormone, in 1962.",
  ["Copp", "calcitonin", "thyrocalcitonin"],
  ["calcium-lowering hormone", "rapid fall of blood calcium", "second regulator opposing parathyroid hormone"])

q("MED-1963-COVERED-EYE-LOSES-THE-CELLS", M, 1963, 1960,
  "Wiesel and Hubel's monocular deprivation: in kittens with one eye closed early, cortical cells lose their responses to that eye, which stays functionally blind.",
  "Torsten_Wiesel",
  "Most cells in the seeing part of the cat's brain answer to light in either eye. A kitten has one eye kept closed from birth for its first three months. When the eye is opened, the eye itself and the nerve running from it to the brain look normal, and the pupil narrows to light.",
  "What might be found in the seeing part of its brain?",
  "nearly all the cells now answer to the eye that was open alone, and the eye that was closed stays almost blind long after it is opened",
  ["the cells answer to both eyes just as in other cats, and the closed eye sees well as soon as it has been opened",
   "the cells for the closed eye have grown more sensitive, to make up for the light that eye lacked",
   "the cells answer to neither eye at all, the closing of one eye spoiling both"],
  "Torsten Wiesel and David Hubel showed in 1963 that early monocular deprivation leaves cortical cells unresponsive to the closed eye.",
  ["Wiesel", "Hubel", "monocular deprivation", "critical period", "amblyopia"],
  ["critical period in development", "experience shapes cortical connections", "loss of input from deprived eye"])

q("MED-1965-CURRENT-STOPS-GERMS-DIVIDING", M, 1965, 1962,
  "Rosenberg's discovery that platinum complexes formed from the electrodes (later cis-diamminedichloroplatinum) stop bacterial cell division, leading to cisplatin.",
  "Cisplatin",
  "To see whether an electric field affects how germs divide, the gut germ of the colon is grown in a salt solution between two platinum plates carrying an alternating current. The germs stop dividing, though they go on growing, into long threads up to three hundred times their usual length. Platinum, thought quite inert, slowly passes into such a solution as compounds holding chlorine and ammonia.",
  "What might cause the threads?",
  "traces of platinum compounds from the plates, which halt the splitting of the cells but let them lengthen",
  ["the electric field itself, which pulls the two halves of each germ apart along the field before they can part fully",
   "the heat of the current passing through the solution, which warms the germs far too much for them to divide",
   "a lack of food in the solution, since germs that are short of food always grow out into long threads in time"],
  "Barnett Rosenberg reported in 1965 that platinum compounds from the electrodes inhibit bacterial division, leading to cisplatin.",
  ["Rosenberg", "cisplatin", "platinum complex"],
  ["platinum compounds inhibit cell division", "electrolysis products", "filamentous growth"])

q("MED-1965-RUBBING-SHUTS-A-GATE", M, 1965, 1962,
  "Melzack and Wall's gate control theory of pain: large touch fibres inhibit transmission of small pain-fibre signals in the dorsal horn.",
  "Gate_control_theory",
  "Rubbing a knock eases its pain. Nerve fibres carrying pain are thin and slow, while those carrying touch are thick and fast, and both run into the same part of the spinal cord. Cutting the pain paths in the cord seldom relieves lasting pain for good, and the mind can change how much pain is felt.",
  "What might explain why rubbing eases the pain?",
  "signals in the thick touch fibres work in the cord to shut a kind of gate, holding back the pain signals from passing up to the brain",
  ["rubbing warms the skin, which makes the thin fibres themselves carry their signals more slowly, so less pain reaches the cord",
   "rubbing drives the blood out of the knocked place, carrying off the substance there that causes the pain",
   "rubbing only turns the mind elsewhere, the pain signals reaching the brain just as before"],
  "Ronald Melzack and Patrick Wall proposed the gate control theory of pain in 1965.",
  ["Melzack", "Wall", "gate control", "gate theory"],
  ["spinal gate", "touch fibres inhibit pain transmission", "modulation in the dorsal horn"])

q("MED-1966-BRAIN-WASTING-PASSED-TO-APES", M, 1966, 1963,
  "Gajdusek, Gibbs and Alpers's transmission of kuru to chimpanzees by intracerebral inoculation, with incubation of over a year.",
  "Kuru_(disease)",
  "A slow, fatal wasting of the brain, with trembling, strikes the Fore people of New Guinea, mostly women and children. In mourning they eat the bodies of dead kin, the women and children taking the brain. A disease of sheep, scrapie, much like it under the microscope, passes to healthy sheep when brain from sick ones is injected, appearing a year or two later.",
  "What might happen when brain from a dead patient is injected into the brains of chimpanzees?",
  "after a long wait the chimpanzees fall ill with the same disease, so that it is carried by some agent",
  ["the chimpanzees remain well for life, the disease being inherited within Fore families alone and staying within the human kind",
   "the chimpanzees fall ill within days with a fever and then recover, as they would from any common germ of the throat",
   "the chimpanzees fall ill only if they also eat the brain, the disease passing by the gut alone"],
  "Carleton Gajdusek, Joe Gibbs and Michael Alpers transmitted kuru to chimpanzees in 1966.",
  ["Gajdusek", "kuru", "Gibbs", "prion", "slow virus"],
  ["transmissible brain disease", "long incubation", "infectious agent in brain tissue"])

q("MED-1968-SHORT-PIECES-AT-THE-FORK", M, 1968, 1965,
  "Okazaki's discontinuous DNA replication: one new strand is made as short fragments later joined (Okazaki fragments).",
  "Okazaki_fragments",
  "The two strands of DNA run in opposite directions, and the known enzyme that builds DNA can add units at only one end of a growing strand. Yet both new strands seem to grow together at the moving fork where the old strands part. Growing bacteria are given marked units for only a few seconds, and the new DNA is then separated by size.",
  "Where might the marked units be found?",
  "partly in short new pieces, about a thousand units long, which are later joined into long strands",
  ["all in long unbroken new strands, both of them growing smoothly in the same direction along with the fork",
   "all in a single new strand, the other old strand being copied later on, from its far end backward to the fork",
   "in short pieces that stay apart for good, the copied DNA being a string of many separate bits"],
  "Reiji and Tsuneko Okazaki showed in 1968 that one DNA strand is synthesised as short fragments.",
  ["Okazaki", "lagging strand", "discontinuous replication"],
  ["short fragments on one strand", "later joining", "discontinuous synthesis"])
