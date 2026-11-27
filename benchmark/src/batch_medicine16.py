# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Medicine and biology, batch 16 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

M = "medicine_biology"

q("MED-1897-OPPOSING-MUSCLE-LET-GO", M, 1897, 1890,
  "Sherrington's reciprocal innervation: when a reflex excites the muscle bending a joint, the opposing (extensor) muscle is simultaneously inhibited and relaxes.",
  "Charles_Scott_Sherrington",
  "Muscles at a joint work in opposing pairs, one bending the joint and the other straightening it. Pinching the foot of a cat whose brain has been cut away makes the muscle that bends the knee contract by a reflex through the spinal cord. The nerves of both muscles of the pair run into the cord side by side.",
  "What might happen to the straightening muscle at that moment?",
  "it relaxes at the same instant, the reflex holding back its nerve in the cord",
  ["it contracts by just as much at the same moment, so that the knee is held stiff and is kept from bending too far",
   "it keeps exactly the pull it had before, each muscle having its own reflex that works apart from the other's",
   "it contracts a moment later, the reflex passing on in the cord from one muscle to the next"],
  "Charles Sherrington described reciprocal innervation of opposing muscles in the 1890s.",
  ["Sherrington", "reciprocal innervation", "reciprocal inhibition"],
  ["reciprocal innervation", "inhibition of the antagonist", "coordination in the spinal cord"])

q("MED-1961-NEWBORN-MICE-LACK-THE-GLAND", M, 1961, 1958,
  "Miller's neonatal thymectomy: mice thymectomised at birth have few lymphocytes, accept foreign skin grafts and die of wasting infections, showing the thymus is essential for immunity.",
  "Jacques_Miller",
  "The thymus, a gland in the chest, is large in the young and shrinks in the adult, and removing it from grown animals has little clear effect. In newborn mice it is crowded with small round cells like those of the lymph glands, which make the body's defences against germs and against grafts of foreign tissue.",
  "What might happen to mice whose thymus is removed on the day of birth?",
  "they grow few lymph cells, accept grafts of skin from mice of other strains and waste away from infections",
  ["they grow up just as other mice do, since removing the gland makes little clear difference in grown ones",
   "they grow far larger than other mice, since in the young the gland holds back the growth of the body",
   "they throw off grafts of skin from other mice far faster than usual, the gland having held their defences back"],
  "Jacques Miller showed in 1961 that mice thymectomised at birth lack immune responses.",
  ["Miller", "thymectomy", "T cell", "T-cell"],
  ["thymus essential for immunity in early life", "lymphocyte depletion", "graft acceptance"])

q("MED-1961-ONE-X-SILENCED-IN-EACH-CELL", M, 1961, 1958,
  "Lyon's hypothesis: in each cell of the early female embryo one X chromosome, chosen at random, is inactivated, and the choice is inherited by its descendants.",
  "X-inactivation",
  "Female mammals carry two X chromosomes and males one, yet the products of genes on the X are made in the same amounts in both sexes. In many cells of females, a small dense body lies at the edge of the nucleus, which male cells lack. Female mice with one coat colour gene on one X and a different one on the other X have mottled coats, with patches of each colour.",
  "What might explain these facts together?",
  "early in the embryo one X in each cell is shut down at random for good, and all the cells it gives rise to form a patch",
  ["both X chromosomes in every cell work at half their strength, so that the two of them together match the single X of a male",
   "the X from the father is shut down in every cell of the female, so that she lives on her mother's X alone",
   "the mottled coat comes from two embryos grown together into one mouse, each of them making its own patches"],
  "Mary Lyon proposed in 1961 that one X chromosome is randomly inactivated in each female cell.",
  ["Lyon", "X-inactivation", "X inactivation", "lyonization", "Barr body"],
  ["random inactivation of one X", "dosage compensation", "clonal patches"])

q("MED-1961-SPLEEN-LUMPS-FROM-ONE-CELL", M, 1961, 1958,
  "Till and McCulloch's spleen colony assay: each colony arises from a single marrow cell able to form all blood cell types (evidence for blood stem cells).",
  "Ernest_McCulloch",
  "Mice given a dose of X-rays that destroys their blood-forming marrow can be saved by injecting marrow cells from another mouse. Ten days after the injection, small lumps appear on the spleen, their number in direct proportion to the number of cells injected, and each lump holds red cells, white cells and cells that make platelets, all together.",
  "What might each lump be?",
  "the offspring of a single injected cell, able to make every kind of blood cell and also more cells like itself",
  ["a gathering of many injected cells of different kinds, each kind making only cells like itself and keeping to its own kind",
   "a growth of the spleen's own surviving cells, roused into making blood by the dose of X-rays",
   "a small tumour started by the X-rays, the injected cells standing apart from it"],
  "James Till and Ernest McCulloch showed in 1961 that spleen colonies arise from single multipotent marrow cells.",
  ["Till", "McCulloch", "stem cell", "spleen colony"],
  ["colony from a single cell", "multipotent blood-forming cell", "self-renewal"])

q("MED-1964-VIRUS-IN-THE-JAW-TUMOUR", M, 1964, 1961,
  "Epstein, Achong and Barr's discovery of a new herpes-type virus in cultured Burkitt lymphoma cells.",
  "Epstein%E2%80%93Barr_virus",
  "A tumour of the jaw, common in children in a belt across tropical Africa, is found only where the climate is hot and wet, as diseases carried by insects are, which suggests that some living agent is at work. Cells from the tumour have now been grown in glass, and thin slices of them are examined under the electron microscope.",
  "What might the microscope show in the grown cells?",
  "particles of a new virus of the herpes family unlike any known kind, in some of the cells",
  ["parasites of malaria lying inside the tumour cells, carried to the jaw by the gnats of that same belt",
   "bacteria of a new kind growing within the cells, small enough to pass through the finest filters",
   "the usual parts of a cell alone, since the tumour comes from the climate itself"],
  "Anthony Epstein, Bert Achong and Yvonne Barr found a herpes-type virus in Burkitt lymphoma cells in 1964.",
  ["Epstein", "Barr", "Achong", "EBV", "Burkitt"],
  ["virus in tumour cells", "herpes-type virus", "viral cause of human cancer"])

q("MED-1967-BLOOD-PROTEIN-MARKS-HEPATITIS", M, 1967, 1964,
  "Blumberg's Australia antigen, found to be associated with serum hepatitis (it is the hepatitis B surface antigen).",
  "Baruch_Samuel_Blumberg",
  "A protein first found in the blood of an Australian Aborigine, which reacts with serum from patients given many transfusions, is common in some tropical peoples, in children with leukaemia and in mental homes, and rare in healthy Americans. A worker in the laboratory, whose blood had lacked it, was found to carry it some weeks later, and soon after fell ill with jaundice.",
  "What might the protein turn out to be?",
  "part of the germ of the jaundice spread by blood, carried in the blood of those infected",
  ["an inherited blood protein, passed down in some families, that brings on leukaemia in the children who inherit it",
   "a protein made by the body in answer to many transfusions, which harms the liver in those with too much of it",
   "a protein from a tropical food, taken in with the diet and passed from person to person in the blood"],
  "Baruch Blumberg and colleagues linked the Australia antigen to serum hepatitis in 1967.",
  ["Blumberg", "Australia antigen", "hepatitis B", "HBsAg"],
  ["viral antigen in blood", "serum hepatitis", "transmission by blood"])
