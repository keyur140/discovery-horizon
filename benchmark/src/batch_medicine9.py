# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Medicine and biology, batch 9 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md.
Draft: every item needs author audit and the modern-control screen."""
from common import q

M = "medicine_biology"

q("MED-1909-FIVE-CARBON-SUGAR-IN-NUCLEIN", M, 1909, 1899,
  "Levene and Jacobs's identification of D-ribose as the sugar of yeast nucleic acid.",
  "Phoebus_Levene",
  "The nuclein of cell nuclei yields phosphoric acid, nitrogen bases and a sugar when broken down. The nucleic acid from yeast gives a sugar that forms a red colour with orcin and hydrochloric acid, a test for sugars of five carbons, and that cannot be fermented by yeast, as the common six-carbon sugars can.",
  "What might the sugar of yeast nucleic acid be?",
  "a sugar of five carbons in place of the usual six, joined to the bases and to the phosphoric acid",
  ["common grape sugar of six carbons, the colour test being caused by a little of the bases carried along",
   "milk sugar of twelve carbons, which yeast leaves unfermented and which gives the colour on long boiling",
   "a mere trace of sugar, the colour coming from the phosphoric acid acting on orcin when heated with acid"],
  "Phoebus Levene and Walter Jacobs identified ribose as the sugar of yeast nucleic acid in 1909.",
  ["ribose", "Levene", "Jacobs", "pentose", "RNA"],
  ["ribose", "five-carbon sugar in nucleic acid", "nucleotide composition"])

q("MED-1926-FUNGUS-MAKES-RICE-GROW-TALL", M, 1926, 1920,
  "Kurosawa's demonstration that the 'foolish seedling' fungus of rice makes a growth-promoting substance (gibberellin).",
  "Gibberellin",
  "In Japanese rice fields some seedlings grow abnormally tall and thin, then fall over and die, and a fungus is always found on them. A plant pathologist grows the fungus in a broth, then filters off every trace of the fungus and applies the clear broth to healthy rice seedlings.",
  "What might the clear broth do?",
  "make healthy seedlings grow abnormally tall, the fungus giving out a substance that speeds shoot growth",
  ["nothing at all, since the disease is caused only by the living fungus feeding on the seedling, not by any substance",
   "kill the healthy seedlings at once, since the broth holds a poison of the fungus that stops all growth in rice",
   "make the healthy seedlings stunted and short, since the tallness of diseased plants comes from their efforts to escape"],
  "Eiichi Kurosawa showed in 1926 that a substance from the bakanae fungus causes rice overgrowth.",
  ["gibberellin", "gibberellic", "Kurosawa", "bakanae", "Gibberella"],
  ["fungal growth substance", "stem elongation", "plant growth hormone"])

q("MED-1934-FRUIT-GIVES-OFF-RIPENING-GAS", M, 1934, 1930,
  "Gane's demonstration that ripening fruit produces ethylene, which hastens ripening.",
  "Ethylene_as_a_plant_hormone",
  "Green fruit stored near ripe apples ripens faster, and some green bananas ripen quickly in rooms warmed by stoves burning kerosene, though not by steam heating. A simple gas of two carbons and four hydrogens, given off by imperfect burning, is known to cause leaves of plants near leaking gas mains to fall.",
  "What might the ripe apples give off?",
  "the same simple gas of carbon and hydrogen, made by the fruit itself, which hastens the ripening of other fruit",
  ["heat alone, ripe apples being warmer than green fruit, so that they warm and ripen all of the fruit placed beside them",
   "germs of rot, which spread from the ripe apples to the green fruit and soften it as though it had ripened",
   "nothing at all, the green fruit near ripe apples ripening only because it was picked at a later date"],
  "Richard Gane showed in 1934 that ripening fruit produces ethylene.",
  ["ethylene", "ethene", "Gane"],
  ["ethylene produced by fruit", "ripening hormone", "gaseous plant hormone"])

q("MED-1957-COLUMNS-IN-THE-CORTEX", M, 1957, 1950,
  "Mountcastle's discovery of the columnar organisation of the somatosensory cortex.",
  "Vernon_Benjamin_Mountcastle",
  "Fine electrodes can record from single nerve cells in the brain of an anaesthetised cat. The surface of the brain that receives touch is arranged as a map of the body. Cells in this region respond either to light touch of the skin or to movement of the joints beneath it. An electrode is pushed straight down through the depth of the region, and others slantwise.",
  "How might the cells be arranged in depth?",
  "in narrow vertical columns: cells met going straight down answer one spot and one kind of feeling, changing between columns",
  ["in horizontal layers: all cells of one layer answer light touch and all of the next answer joint movement, the kinds alternating with depth",
   "in no order at all: each cell met going straight down answers a different spot and kind of feeling, chosen at random through the depth",
   "in one single layer at the surface: below the surface no cell answers touch at all, the depth holding only cells that feed the surface"],
  "Vernon Mountcastle described the columnar organisation of the cerebral cortex in 1957.",
  ["Mountcastle", "cortical column", "columnar organization", "columnar organisation"],
  ["cortical columns", "vertical organisation by modality", "functional units of cortex"])
