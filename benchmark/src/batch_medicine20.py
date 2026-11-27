# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Medicine and biology, batch 20 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

M = "medicine_biology"

q("MED-1910-AMINE-MIMICS-SECOND-DOSE-SHOCK", M, 1910, 1907,
  "Dale and Laidlaw's finding that beta-iminazolylethylamine (histamine) reproduces the signs of anaphylactic shock, including bronchial constriction in the guinea pig.",
  "Henry_Hallett_Dale",
  "A second dose of a foreign protein, given some weeks after a first, can kill a guinea pig within minutes, the air passages of its lungs clamped shut so that the lungs stay blown up, and the blood pressure falling. A base made from the amino acid histidine, and found in ergot, is injected in a small dose into a guinea pig that has never received any foreign protein.",
  "What might the base do?",
  "bring on the same clamping of the air passages and fall of pressure as the second-dose shock",
  ["raise the blood pressure steeply and quicken the heart, as extract of the adrenal glands does, leaving the air passages quite open",
   "protect the guinea pig against the shock of a second dose, by using up the poison of the protein before it can act",
   "put the guinea pig into a deep and lasting sleep, as some of the alkaloids drawn from ergot are known to do"],
  "Henry Dale and Patrick Laidlaw showed in 1910 that histamine mimics anaphylactic shock.",
  ["Dale", "Laidlaw", "histamine", "anaphylaxis", "anaphylactic"],
  ["histamine mimics anaphylaxis", "bronchoconstriction", "chemical mediator of shock"])

q("MED-1913-BUTTER-FAT-RESTARTS-GROWTH", M, 1913, 1910,
  "McCollum and Davis's discovery of 'fat-soluble A': rats on diets with lard as the only fat stop growing, and an ether extract of butterfat or egg yolk restores growth.",
  "Elmer_McCollum",
  "Young rats fed purified protein, sugar, starch, salts and lard as the only fat stop growing after a few weeks, though they eat well. Rats given the same food with butter in place of lard grow on normally. Fats and substances that dissolve in fats can be drawn out of butter and of egg yolk with ether.",
  "What might the ether extract of butter do for the stunted rats?",
  "start them growing again although the fat it adds is little, so a growth substance comes with the fat",
  ["leave them stunted just as before, since any fat serves the body only as fuel and lard is as good a fuel as butter fat is",
   "make them grow fat while staying short, adding only stores of fat to their bodies",
   "poison them, since ether leaves traces in the extract that harm the young"],
  "Elmer McCollum and Marguerite Davis reported a fat-soluble growth factor ('fat-soluble A') in butterfat in 1913.",
  ["McCollum", "Davis", "fat-soluble A", "vitamin A", "retinol"],
  ["fat-soluble growth factor", "butterfat versus lard", "ether extract restores growth"])

q("MED-1913-DYE-IN-THE-FLUID-STAINS-THE-BRAIN", M, 1913, 1909,
  "Goldmann's experiment: trypan blue injected into the cerebrospinal fluid stains the brain and spinal cord but not the rest of the body, showing a barrier between blood and brain.",
  "Blood%E2%80%93brain_barrier",
  "Blue dyes injected into the blood of animals stain nearly every organ deeply, but leave the brain and spinal cord pale. It has been supposed that the substance of the brain simply has no liking for such dyes. The same dye is now injected in a small amount into the fluid that bathes the brain and spinal cord.",
  "What might be found?",
  "the brain and cord take up the colour strongly while the other parts keep their hue",
  ["the brain and cord stay pale once again, since the substance of the brain takes up such dyes poorly from every source, wherever they are put",
   "the whole body turns blue at once, the dye passing straight from the fluid into the blood",
   "the dye is broken down within minutes by the fluid, so that brain, cord and body all remain pale"],
  "Edwin Goldmann showed in 1913 that trypan blue injected into the cerebrospinal fluid stains the brain, revealing the blood-brain barrier.",
  ["Goldmann", "blood-brain barrier", "trypan blue"],
  ["barrier between blood and brain", "dye distribution depends on route", "cerebrospinal fluid"])

q("MED-1913-SKIN-TEST-FOR-SAFE-CHILDREN", M, 1913, 1910,
  "The Schick test: a minute dose of diphtheria toxin injected into the skin causes a red reaction only in people lacking antitoxin, identifying those susceptible to diphtheria.",
  "Schick_test",
  "Diphtheria toxin injected under the skin of guinea pigs causes local redness and swelling, and serum holding antitoxin neutralises it. Many children carry antitoxin in their blood from a past mild infection, while others have none, and only these are at risk. Testing the blood of every child for antitoxin is slow and needs much blood.",
  "How might the children at risk be found quickly?",
  "inject a tiny measured dose of the toxin into the skin of the arm, so that a red patch after a few days marks those who lack antitoxin and may take the disease",
  ["inject a little antitoxin into the skin of the arm, a red patch after a few days marking those who already carry antitoxin and are safe",
   "swab the throats of all the children, since only those who carry the germ there are at risk",
   "take the temperature of each child, those with fever being at risk"],
  "Béla Schick introduced the skin test for diphtheria susceptibility in 1913.",
  ["Schick", "Schick test"],
  ["intradermal toxin test", "local reaction shows lack of antitoxin", "susceptibility screening"])
