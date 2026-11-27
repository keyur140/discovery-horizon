# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Medicine and biology, batch 15 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

M = "medicine_biology"

q("MED-1916-TYPHUS-SERUM-CLUMPS-A-BACILLUS", M, 1916, 1914,
  "The Weil-Felix reaction: typhus patients' serum agglutinates a Proteus strain (OX19) because it shares antigens with the true typhus agent.",
  "Weil%E2%80%93Felix_test",
  "From the urine of a patient with typhus fever a bacillus of the Proteus kind has been grown. The serum of typhus patients clumps this bacillus strongly, from about the second week of the illness, while the serum of healthy people and of patients with other fevers does not. Other workers find this bacillus in only a few typhus patients, and the disease is carried by lice.",
  "What might explain the clumping?",
  "the true cause of typhus is a different germ that shares some surface substance with this bacillus, so the patients' serum clumps it too",
  ["the bacillus is itself the true cause of typhus, carried by lice from patient to patient, and is just hard to grow",
   "the serum of any patient with a high fever clumps every kind of bacillus, as a result of the heat of the blood",
   "the bacillus came from a passing infection of the bladder, which itself made the serum clump it"],
  "Edmund Weil and Arthur Felix found in 1916 that typhus patients' serum agglutinates a Proteus strain, owing to antigens shared with the typhus agent.",
  ["Weil", "Felix", "Weil-Felix", "rickettsia", "OX19"],
  ["cross-reacting antigens", "agglutination test for typhus", "shared surface substance"])

q("MED-1923-TYPE-SUBSTANCE-IS-A-SUGAR", M, 1923, 1920,
  "Heidelberger and Avery's finding that the type-specific soluble substance of pneumococcus is a polysaccharide.",
  "Michael_Heidelberger",
  "Pneumococci fall into types that immune sera tell apart, and each type gives off a soluble specific substance, found in the blood and urine of patients, which reacts with the serum for its own type even in amounts of a few millionths of a gram. The substance is not destroyed by the ferment of the pancreas that digests proteins, and it can now be purified.",
  "What might the purified substance prove to be?",
  "a long chain of sugar units, which by itself marks out each kind of germ to its matching serum",
  ["a protein of a special and hardy kind, since only a protein can call out and meet the immune substances of the blood",
   "a fatty substance from the coat of the germ, which takes up the immune serum as an oil takes up a dye",
   "a salt of phosphoric acid joined to the nuclear matter of the germ, much alike in every type of the germ"],
  "Michael Heidelberger and Oswald Avery showed in 1923 that the type-specific substance of pneumococcus is a polysaccharide.",
  ["Heidelberger", "Avery", "polysaccharide", "capsular"],
  ["polysaccharide antigen", "type-specific capsular substance", "non-protein antigen"])

q("MED-1923-WORKING-MUSCLE-FREES-MORE-ENERGY", M, 1923, 1920,
  "The Fenn effect: a muscle that shortens and does work liberates extra energy, roughly equal to the work done, compared with an isometric contraction.",
  "Fenn_effect",
  "A frog muscle is stimulated in two ways: once held fast at a fixed length, and once allowed to shorten and lift a weight. The heat it gives off can be measured in each case with a thermopile laid along it, and the work done in lifting the weight is known.",
  "How might the heat and the work together, when it lifts the weight, compare with the heat when it is held fast?",
  "they are greater, the muscle setting free extra energy roughly equal to the work it does",
  ["they are just the same, the energy being fixed at the moment of stimulation and only shared out between heat and work",
   "they are less, since a muscle that is allowed to shorten does not work as hard as one held fast",
   "they are the same, since a working muscle turns all of its energy into work while it lifts the weight"],
  "Wallace Fenn showed in 1923 that a muscle doing work liberates extra energy (the Fenn effect).",
  ["Fenn", "Fenn effect"],
  ["extra energy with work", "energy release depends on load", "muscle energetics"])

q("MED-1930-NECK-ARTERY-FORKS-SENSE-OXYGEN", M, 1930, 1926,
  "Heymans's discovery that the carotid (and aortic) bodies sense blood oxygen and carbon dioxide and reflexly drive breathing.",
  "Corneille_Heymans",
  "The head of a dog is kept alive with blood from a second dog, joined to it only by its nerves. Small bodies lie at the forks of the great arteries of the neck, with nerves running from them to the brain. The blood reaching these forks can be made poor in oxygen while the blood reaching the brain itself stays normal.",
  "What might happen to the dog's breathing when only the blood at the forks is made poor in oxygen?",
  "it deepens and quickens at once, the small bodies at the forks sending word along their nerves to the centre of breathing in the brain",
  ["it stays just as it was, since only blood reaching the centre of breathing in the brain itself can change the breathing",
   "it slows and then stops, since the brain takes the lack of oxygen at the forks as a signal to rest",
   "it changes only some minutes later, when that blood at last reaches the brain"],
  "Corneille Heymans showed in 1930 that the carotid bodies sense blood oxygen and carbon dioxide and reflexly control breathing.",
  ["Heymans", "carotid body", "chemoreceptor", "glomus"],
  ["peripheral chemoreceptors", "reflex control of breathing", "carotid body senses oxygen"])

q("MED-1933-GLAND-EXTRACT-FILLS-THE-CROP", M, 1933, 1927,
  "Riddle's identification of prolactin by its stimulation of the pigeon crop gland to form crop milk.",
  "Prolactin",
  "Pigeons of both sexes feed their young on a curd-like 'milk' formed by the lining of the crop, which thickens greatly while they sit on eggs and rear young. The front part of the pituitary gland is known to make substances that act on other glands of the body, such as those of growth and of the sex organs. An extract of this part of the pituitary is injected into pigeons that are not nesting.",
  "What might happen to these pigeons?",
  "their crops swell and begin to form the curd, as in birds rearing a brood, though no eggs or chicks are present",
  ["nothing happens to the crop, since crop milk can be called forth only by the sight and warmth of eggs and young",
   "they begin to lay eggs at once, since the extract acts only on the organs of sex, and on those alone",
   "they grow larger in body over the following weeks, since the extract acts only on growth"],
  "Oscar Riddle and co-workers identified prolactin in 1933 by its stimulation of the pigeon crop gland.",
  ["Riddle", "prolactin", "lactogenic"],
  ["pituitary hormone stimulates crop milk", "prolactin", "bioassay on the crop gland"])

q("MED-1941-VIRUS-CLUMPS-RED-CELLS", M, 1941, 1940,
  "Hirst's discovery that influenza virus agglutinates red blood cells, giving the haemagglutination assay.",
  "Hemagglutination",
  "Influenza virus is grown in the fluid of chick embryos within the egg. When an infected embryo is opened, red cells from its torn blood vessels are seen clumping together in the fluid. Red cells of fowl added to fluid from infected eggs clump at once, while those added to fluid from uninfected eggs do not.",
  "What might the clumping be due to?",
  "the virus particles themselves sticking to the red cells and bridging them",
  ["immune substances made by the embryo against the virus, which clump any red cells that happen to come near them in the fluid",
   "a poison given off by bacteria that have got into the infected eggs along with the virus",
   "salts set free from the dying embryo, which clump red cells as strong brine does"],
  "George Hirst discovered in 1941 that influenza virus agglutinates red blood cells, the basis of the haemagglutination assay.",
  ["Hirst", "haemagglutinin", "hemagglutinin", "haemagglutination", "hemagglutination"],
  ["virus binds red cells", "haemagglutination", "assay of virus and antibody"])
