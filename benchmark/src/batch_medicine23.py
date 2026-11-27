# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Medicine and biology, batch 23 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

M = "medicine_biology"


q("MED-1964-BLOCKING-THE-HEART-ADRENALINE-SITE", M, 1964, 1960,
  "James Black's beta-adrenergic blockers (pronethalol 1962, propranolol 1964): blocking the heart's adrenaline receptors lowers its rate and force and its oxygen demand, relieving angina.",
  "Propranolol",
  "Adrenaline acts on the body through two kinds of receptor, one tightening blood vessels and one quickening and strengthening the heart. In angina the narrowed coronary arteries cannot supply the oxygen a working heart demands, and drugs so far aim to widen those arteries. Compounds have been made that occupy the second kind of receptor without stimulating it.",
  "How might such a compound help in angina?",
  "by shielding the heart from adrenaline so that it beats more slowly and gently, needing less oxygen during effort",
  ["by widening the narrowed coronary arteries directly, since blocking the heart's adrenaline receptor relaxes the walls of every artery in the body and so lets more blood through",
   "by making the heart beat harder, so it pumps blood through the narrow arteries",
   "by thinning the blood, so that it slips through the narrowed arteries more easily"],
  "James Black developed beta-receptor blockers (pronethalol 1962, propranolol 1964) to cut the heart's oxygen demand in angina.",
  ["Black", "propranolol", "pronethalol", "beta blocker", "beta-blocker", "beta-adrenergic"],
  ["receptor blockade", "reduced cardiac oxygen demand", "rational drug design"])

q("MED-1962-PLASTIC-CUP-SMALL-STEEL-BALL", M, 1962, 1960,
  "Charnley's low-friction hip arthroplasty: a small-diameter steel head in a high-density polyethylene socket, both fixed with acrylic bone cement.",
  "John_Charnley",
  "Artificial hips with metal balls in metal cups, or metal in Teflon, often squeak, loosen and fail within a year or two, the Teflon wearing away quickly. Friction in a joint grows with the radius of the ball, and a hard ball running in a tough, slippery plastic wears it only slowly. High-density polyethylene has just become available, and bone can be held fast with a cold-setting acrylic cement used by dentists.",
  "How might a lasting artificial hip be built?",
  "a little steel head turning in a cup of the new polymer, the two set firmly in the skeleton with the dentists' glue",
  ["a ball as large as the natural head, to spread the load, running in a Teflon cup made thicker so that it lasts longer, held in place by screws alone",
   "a ball and cup both of polished glass, which wear far less than any metal",
   "a cup of soft rubber, which cushions the ball as cartilage does"],
  "John Charnley introduced in 1962 the low-friction hip with a small steel head in a polyethylene socket, fixed with acrylic cement.",
  ["Charnley", "low-friction arthroplasty"],
  ["small head lowers friction", "polyethylene socket", "cemented fixation"])

q("MED-1967-CELL-PARTS-WERE-FREE-MICROBES", M, 1967, 1964,
  "Margulis's (Sagan's) endosymbiotic theory: mitochondria and chloroplasts descend from free-living bacteria engulfed by ancestral cells.",
  "Symbiogenesis",
  "The power-houses of animal and plant cells, and the green bodies of plant cells, have lately been found to hold their own DNA and their own small ribosomes, more like those of bacteria than those of the rest of the cell. They divide on their own by splitting in two, and a cell cannot make new ones from scratch if all are lost. Some single-celled animals carry live green algae inside them.",
  "What might explain these bodies?",
  "they descend from free-living bacteria that came to live inside larger cells long ago",
  ["they are made fresh by the nucleus of each cell from its own DNA, the likeness to bacteria being a mere accident of their small size",
   "they are bacteria that infect each new cell afresh from outside in every generation, as germs infect the body of an animal",
   "they are droplets of fat that happen to take up a little DNA from the nucleus when the cell divides"],
  "Lynn Margulis (then Sagan) argued in 1967 that mitochondria and chloroplasts descend from engulfed free-living bacteria.",
  ["Margulis", "Sagan", "endosymbiosis", "endosymbiotic", "symbiogenesis"],
  ["organelles from bacteria", "own DNA and ribosomes", "ancient symbiosis"])

q("MED-1883-EACH-PARENT-GIVES-HALF-THE-THREADS", M, 1883, 1880,
  "Van Beneden's observation in Ascaris that the egg and sperm nuclei each contribute half the chromosome number (two each), restoring the full number at fertilisation.",
  "Edouard_Van_Beneden",
  "In the fertilised egg of the horse roundworm, the nuclei of the egg and the sperm can be seen side by side before they join, and the stainable threads of each can be counted, there being very few. The body cells of this worm show four such threads at each division.",
  "What might the count of threads in the two nuclei show?",
  "each nucleus brings two threads, half the number of a body cell, so father and mother give equal shares and the full number is restored",
  ["the egg's nucleus brings all four threads, the sperm merely giving a spark that starts growth",
   "each nucleus brings four threads, so the fertilised egg holds eight, the count doubling in every generation",
   "the egg brings three threads and the sperm one, the mother giving the greater share in every character"],
  "Edouard van Beneden showed in 1883 that egg and sperm nuclei each bring half the chromosome number.",
  ["van Beneden", "Beneden", "chromosome", "meiosis", "reduction division"],
  ["equal parental contribution", "halved chromosome number in gametes", "number restored at fertilisation"])

q("MED-1885-FORGETTING-FASTEST-AT-FIRST", M, 1885, 1880,
  "Ebbinghaus's experimental study of memory with nonsense syllables and the savings method: forgetting is rapid at first and then slows (the forgetting curve).",
  "Forgetting_curve",
  "Memory has been studied only by asking people what they recall, which is coloured by the meaning of the material. A man learns lists of meaningless syllables until he can repeat them once without error, and after a set interval relearns them, counting the time saved compared with the first learning. Intervals from twenty minutes to a month are tested.",
  "How might the saving fall with the length of the interval?",
  "fast at first and then ever more slowly, more than half being lost within a day but some saving left after a month",
  ["evenly with time, the same share of the saving being lost every day from the first hour until the saving is gone after about a month",
   "hardly at all for the first week, the syllables being held whole in the mind, and then suddenly, all of the saving vanishing in a single day",
   "it stays the same, a list once learned without error being kept for life"],
  "Hermann Ebbinghaus showed in 1885 that forgetting is fastest at first and then slows.",
  ["Ebbinghaus", "forgetting curve", "savings"],
  ["experimental study of memory", "rapid early forgetting", "savings method"])

q("MED-1961-SHORT-LIVED-COPY-CARRIES-THE-ORDER", M, 1961, 1959,
  "Brenner, Jacob and Meselson's demonstration of messenger RNA: after phage infection, phage proteins are made on pre-existing ribosomes programmed by a short-lived RNA copied from phage DNA.",
  "Messenger_RNA",
  "Proteins are made on small particles in the cell, the ribosomes, which hold a stable kind of RNA, and the order of units in a protein is set by the DNA of a gene. When a virus infects a bacterium, the cell soon stops making its own proteins and makes only the virus's, yet no new ribosomes are made after infection. Heavy isotopes can label ribosomes made before infection, and a radioactive label can mark RNA made after it.",
  "What might the labels show?",
  "the virus proteins are made on the old ribosomes, guided by a short-lived new RNA copied from the virus genes that attaches to them",
  ["new ribosomes carrying the virus's own instructions are built after all, too quickly for the heavy label to show, and they make the virus proteins in place of the old",
   "the virus DNA itself attaches to the old ribosomes and is read there directly, without any RNA passing between, the label marking only waste RNA",
   "the virus proteins are made in the cell's sap, away from any ribosome, by the virus's own enzymes"],
  "Sydney Brenner, François Jacob and Matthew Meselson showed in 1961 that a short-lived messenger RNA programs existing ribosomes.",
  ["Brenner", "Jacob", "Meselson", "messenger RNA", "mRNA", "messenger"],
  ["unstable messenger RNA", "ribosomes are non-specific", "information carried from gene to ribosome"])
