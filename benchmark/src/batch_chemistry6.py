# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Chemistry, batch 6 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md.
Draft: every item needs author audit and the modern-control screen."""
from common import q

C = "chemistry"

q("CHE-1937-ONE-NUMBER-PER-SIDE-GROUP", C, 1937, 1935,
  "The Hammett equation: substituent effects on reaction rates and equilibria of benzene derivatives follow one constant per substituent.",
  "Hammett_equation",
  "Groups placed on a benzene ring, such as nitro or methyl groups, change how strong benzoic acid is, and they also change how fast many other reactions of benzene compounds go. Each reaction has been studied separately, and the effects seem to follow no common rule.",
  "What rule might connect the effects of one group on different reactions?",
  "each group can be given one number for its pull on electrons, and the logarithm of each rate moves in step with it",
  ["each group acts only by its bulk, so the heaviest group always slows every reaction most, whatever reaction is studied",
   "each reaction has its own order of groups, unrelated to any other, so no single number for a group could ever be found",
   "each group acts only when next to the reacting place, with no effect at all from the far side of the ring"],
  "Louis Hammett published his linear free-energy relation for substituted benzene derivatives in 1937.",
  ["Hammett", "sigma constant", "linear free energy"],
  ["substituent constant", "linear free-energy relationship", "electronic effect of substituents"])

q("CHE-1945-STRAINED-FOUR-RING", C, 1945, 1943,
  "Hodgkin's X-ray determination of the beta-lactam structure of penicillin.",
  "Penicillin",
  "The mould remedy against germs has been obtained pure as crystalline salts. Its formula is known, it contains sulphur and nitrogen, and it is destroyed by mild acid, alkali and an enzyme of some germs. Chemists are split between two proposed arrangements, and the remedy is so unstable that it cannot be built up from simple parts to settle the question.",
  "What might the arrangement of its atoms be, and how might it be settled?",
  "a strained ring of four atoms holding a nitrogen, joined to a ring of five holding the sulphur; settled by the X-ray map of its crystal",
  ["a ring of five atoms holding oxygen and nitrogen, joined to a ring of five holding sulphur; settled by building it up in the flask from simple parts",
   "a long open chain with no rings at all, holding the sulphur at one end; settled by measuring the heat given out when it burns",
   "two rings of six atoms joined by a sulphur bridge, with no nitrogen in any ring; settled by the colour that it gives with the salts of iron"],
  "Dorothy Hodgkin and Barbara Low determined the beta-lactam structure of penicillin by X-ray crystallography in 1945.",
  ["beta-lactam", "β-lactam", "Hodgkin", "lactam"],
  ["four-membered ring", "fused to a sulphur-containing ring", "X-ray crystallography"])

q("CHE-1957-SEA-TAKES-CARBON-SLOWLY", C, 1957, 1955,
  "Revelle and Suess's finding that the ocean's chemistry (buffer factor) limits how fast it takes up added carbon dioxide.",
  "Revelle_factor",
  "Burning coal and oil adds large amounts of carbonic acid gas to the air each year. The sea holds about fifty times as much carbon as the air, mostly as dissolved carbonate and bicarbonate, and carbon dating shows that carbon atoms pass between air and sea in about ten years. It has been widely supposed that the sea will take up nearly all the added gas.",
  "What might happen to the carbonic acid added by burning?",
  "the chemistry of sea water lets the surface take up only a small part of it quickly, so most stays in the air for a long time",
  ["the sea takes up nearly all of it within a few years, since it holds far more carbon than the air and mixes with it quickly",
   "green plants on land take up all of it within a season, since they grow faster the more carbonic acid there is in the air",
   "it falls out of the air as rain within weeks, since carbonic acid dissolves in rain drops as easily as salt does in water"],
  "Roger Revelle and Hans Suess showed in 1957 that ocean chemistry limits the uptake of fossil carbon dioxide.",
  ["Revelle", "Suess", "buffer factor", "Revelle factor"],
  ["ocean buffer chemistry", "limited uptake of carbon dioxide", "carbon dioxide accumulates in the atmosphere"])
