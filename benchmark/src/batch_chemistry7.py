# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Chemistry, batch 7 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md.
Draft: every item needs author audit and the modern-control screen."""
from common import q

C = "chemistry"

q("CHE-1891-HARD-CRYSTALS-FROM-THE-FURNACE", C, 1891, 1880,
  "Acheson's discovery of silicon carbide (carborundum) by heating clay and coke electrically.",
  "Silicon_carbide",
  "An inventor trying to make artificial diamonds passed a strong electric current through a mixture of clay and powdered coke in an iron bowl. Afterwards he found a few small, shining blue-black crystals that scratched glass and even ruby easily, and that no acid would dissolve.",
  "What might the crystals be?",
  "a new compound of silicon from the clay with carbon from the coke, almost as hard as diamond",
  ["small true diamonds, made from the coke by the great heat of the current, coloured by iron",
   "crystals of the ruby earth itself, set free from the clay by the heat, coloured by the coke",
   "a glass formed from the clay and iron of the bowl, made very hard by cooling it suddenly"],
  "Edward Acheson discovered silicon carbide (carborundum) in 1891.",
  ["carborundum", "silicon carbide", "Acheson"],
  ["silicon carbide", "compound of silicon and carbon", "very hard abrasive"])

q("CHE-1892-CELLULOSE-SYRUP-TO-THREAD", C, 1892, 1885,
  "Cross, Bevan and Beadle's viscose process: cellulose made soluble with alkali and carbon disulphide, then regenerated as threads in acid.",
  "Viscose",
  "Silk is costly, and threads have lately been made by dissolving a nitrated form of cotton and drawing the solution into threads, but these burn fiercely. Cellulose itself, the substance of cotton and wood, does not dissolve in water or in any common solvent, and it chars rather than melts when heated.",
  "How might safe threads be made from cellulose itself?",
  "treat it with caustic soda and carbon disulphide to make a thick syrup, then squirt this into acid to give back cellulose threads",
  ["heat it in a closed vessel until it melts like glass, then draw the molten cellulose into fine threads that harden as they cool in the air",
   "boil it in plain water under very high pressure until it dissolves, then let the water dry away from fine jets to leave the threads behind",
   "soak it in strong vinegar until it softens into a dough, then pull the dough into long threads that keep the strength of the first cotton"],
  "Charles Cross, Edward Bevan and Clayton Beadle patented the viscose process in 1892.",
  ["viscose", "rayon", "Cross", "Bevan", "Beadle", "xanthate"],
  ["cellulose xanthate", "regeneration in acid", "regenerated cellulose fibre"])

q("CHE-1906-SMALL-HELPER-OF-THE-FERMENT", C, 1906, 1899,
  "Harden and Young's discovery that cell-free yeast fermentation needs a heat-stable dialysable co-ferment (cozymase) and phosphate.",
  "Arthur_Harden",
  "Juice pressed from yeast, with no living cells in it, has been found to ferment sugar into alcohol and carbonic acid. When the juice is placed in a bag of parchment hung in water, the part left inside the bag no longer ferments sugar, and neither does the water outside, yet the two mixed together ferment it again.",
  "What might this show?",
  "fermentation needs two parts: a large ferment kept back by the parchment and killed by boiling, and a small one that passes and survives",
  ["fermentation needs only one ferment, which the parchment splits into two halves that each lose all their power until they are joined again",
   "fermentation needs only the salt of the juice, which passes through the parchment, the large part inside the bag doing nothing of its own",
   "fermentation needs only the living force of the yeast, which is weakened by standing in the bag and is restored by fresh water"],
  "Arthur Harden and William Young showed in 1906 that yeast juice fermentation requires a dialysable co-ferment.",
  ["cozymase", "coenzyme", "co-enzyme", "Harden", "Young", "NAD"],
  ["coenzyme", "dialysable heat-stable factor", "enzyme and cofactor both needed"])

q("CHE-1926-LIGHT-UNDOES-THE-GAS", C, 1926, 1920,
  "Warburg's respiratory enzyme (Atmungsferment): cell respiration inhibited by carbon monoxide is restored by light, showing an iron-haem catalyst.",
  "Otto_Heinrich_Warburg",
  "Carbon monoxide poisons by joining the iron of the blood pigment, and the compound it forms is split by strong light. Yeast cells, which have no blood, also stop using oxygen when carbon monoxide is added, and they start using it again when strong light is shone on them, most of all with light of the colours the blood pigment absorbs.",
  "What might this show about how cells use oxygen?",
  "breathing in each cell runs on an iron-bearing catalyst akin to the colouring part of haemoglobin, which the poison seizes and the rays release",
  ["cells use oxygen by means of light alone, so that carbon monoxide only darkens the cell and the light simply returns",
   "cells use oxygen by means of fats in their walls, which carbon monoxide dissolves in and light melts out again",
   "cells use oxygen with no special substance at all, carbon monoxide only crowding the oxygen out of the yeast"],
  "Otto Warburg showed in the 1920s, most clearly in 1926, that a haem-iron respiratory enzyme is blocked by CO and freed by light.",
  ["Warburg", "Atmungsferment", "cytochrome oxidase", "cytochrome"],
  ["iron-containing respiratory enzyme", "carbon monoxide inhibition reversed by light", "haem catalyst"])

q("CHE-1934-RECOIL-FREES-ACTIVE-ATOM", C, 1934, 1930,
  "The Szilard-Chalmers effect: an atom made radioactive by neutron capture recoils out of its molecule and can be separated chemically.",
  "Szilard%E2%80%93Chalmers_effect",
  "Slow neutrons can be caught by the nuclei of iodine, making them radioactive, but the active iodine is the same element as the rest and cannot be separated from it by ordinary chemistry. A nucleus that catches a neutron gives off a strong gamma ray, which pushes it back sharply, with far more energy than holds an atom in a molecule.",
  "How might the active iodine be separated from ethyl iodide made active in this way?",
  "the push breaks the new active atom out of its molecule, so it can be washed out with water as free iodine, leaving the rest behind",
  ["the active atom cannot ever be separated from the rest, since atoms of one element are alike in every chemical way whatever may happen",
   "the active atom stays in its molecule but makes it heavier, so the active molecules can be poured off as a heavier lower layer",
   "the active atom turns at once into a gas of another element, which bubbles out of the liquid and carries the activity away"],
  "Leo Szilard and Thomas Chalmers described the recoil separation of radioactive atoms in 1934.",
  ["Szilard", "Chalmers", "hot atom"],
  ["recoil breaks the chemical bond", "chemical separation of radioisotopes", "hot-atom chemistry"])

q("CHE-1942-POWDER-FLOWS-LIKE-A-LIQUID", C, 1942, 1938,
  "Fluid catalytic cracking: fine catalyst powder kept fluid by gas, circulated continuously between reactor and regenerator.",
  "Fluid_catalytic_cracking",
  "Heavy oil is cracked into motor spirit over clay catalysts, but in minutes the catalyst is coated with coke and must be burnt clean. Present plants use fixed beds in several vessels, switched in turn between cracking and burning, which is complex and costly. Fine powders blown through with gas from below swirl and pour like a boiling liquid.",
  "How might cracking be made continuous?",
  "use the catalyst as a fine powder made fluid by gas, flowing steadily from the cracking vessel to a burner and back again",
  ["use the catalyst as large solid bricks that never take up coke, since coke settles only on fine powders and never on bricks",
   "crack the oil without using any catalyst at all, since the clay only slows the cracking and the coke comes from the clay itself",
   "crack the oil at low heat for many days, since coke forms only at high heat and slow cracking gives the same spirit"],
  "Standard Oil engineers brought fluid catalytic cracking into operation in 1942.",
  ["fluid catalytic cracking", "FCC", "fluidized", "fluidised"],
  ["fluidised catalyst bed", "continuous regeneration", "circulating catalyst"])
