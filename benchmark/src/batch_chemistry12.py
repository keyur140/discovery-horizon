# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Chemistry, batch 12 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md.
Draft: every item needs author audit and the modern-control screen."""
from common import q

C = "chemistry"

q("CHE-1894-HELPER-CHANGES-ONLY-SPEED", C, 1894, 1890,
  "Ostwald's definition of catalysis: a catalyst changes the rate of a reaction but not the position of its equilibrium.",
  "Catalysis",
  "Small amounts of some substances, such as fine platinum or certain acids, hasten chemical changes greatly without being used up themselves. Many reactions run both ways and come to a balance, in which the forward and backward changes go on at equal rates. The new science of energy holds that no process can give out work for nothing.",
  "What might such a hastening substance do to the final balance of a two-way reaction?",
  "nothing at all: it only lets the same balance be reached sooner, both of the opposite changes being sped up alike",
  ["it shifts the balance, the forward change winning out, so that more products form in the end than without it",
   "it shifts the balance, the backward change winning out, so that fewer products form in the end than without it",
   "it gives up energy of its own, so the balance is pushed further toward the products the more of it is added"],
  "Wilhelm Ostwald defined a catalyst in 1894 as a substance that changes the rate but not the equilibrium.",
  ["Ostwald", "catalyst", "catalysis"],
  ["catalyst does not shift equilibrium", "speeds forward and reverse alike", "rate not position"])

q("CHE-1889-VOLTAGE-WITH-STRENGTH", C, 1889, 1887,
  "The Nernst equation: electrode potential varies with the logarithm of ion concentration.",
  "Nernst_equation",
  "A metal dipped in a solution of one of its salts seems to have a tendency to send its atoms into the solution as charged particles, the salts being split into such particles in water. The dissolved particles exert a pressure like that of a gas, in proportion to their strength, which resists the metal's tendency. Cells can be made from two such metals in two solutions.",
  "How might the voltage of such a cell depend on the strength of the solutions?",
  "it changes by a fixed amount each time a solution is made ten times stronger, not in proportion to it",
  ["it does not depend on the strength at all, but only on which two metals are used in the cell and how warm they are",
   "it grows in strict proportion to the strength, doubling when either of the solutions is made twice as strong",
   "it falls to nothing in any solution stronger than one part in a hundred, since the particles then cover the metal"],
  "Walther Nernst derived the logarithmic dependence of electrode potential on ion concentration in 1889.",
  ["Nernst"],
  ["logarithmic dependence on concentration", "electrode potential", "osmotic theory of the cell"])

q("CHE-1955-NEW-WOOD-LESS-ACTIVE", C, 1955, 1950,
  "The Suess effect: recent wood has less radiocarbon than older wood because fossil-fuel carbon dioxide contains none.",
  "Suess_effect",
  "Living things take up a little radioactive carbon from the air, made there by the rays from space, and the amount in old wood is used to date it. Careful measurement shows that wood grown in the last fifty years holds slightly less of the active carbon, for its age, than wood grown in the last century. Great amounts of coal and oil are now burned each year.",
  "What might explain the lower activity of the recent wood?",
  "the coal and oil are so old that their carbon has lost its activity, and it thins out the active carbon of the air",
  ["the rays from space have grown far stronger in this century, so the recent wood has been made less active than before",
   "the recent wood has not yet had time to take up its full share of the active carbon, which it gains slowly as it ages",
   "the smoke of the burning coal and oil shields the trees from the rays from space, which make the wood itself active"],
  "Hans Suess showed in 1955 that fossil-fuel carbon was diluting atmospheric radiocarbon.",
  ["Suess", "radiocarbon", "carbon-14", "fossil fuel"],
  ["dilution by fossil carbon", "fossil carbon has no radiocarbon", "human effect on atmospheric carbon"])

q("CHE-1947-RESIN-COLUMN-PARTS-RARE-EARTHS", C, 1947, 1944,
  "Ion-exchange chromatography separates rare earths in quantity (Spedding; Tompkins, Mayer and Boyd), using complexing eluants.",
  "Ion_chromatography",
  "The rare earth metals are so alike in their chemistry that pure samples can be made only by thousands of repeated crystallisations, taking years. Man-made resins can take up metal ions from solution in exchange for others, the more highly charged and the smaller the ion, the more firmly it is held. Citric acid binds some of these metals a little more firmly than others.",
  "How might the rare earths be separated more quickly?",
  "pour their solution slowly down a long column of the resin and wash it with citric acid, so that each metal comes out in its turn",
  ["pour their solution through a single thin layer of the resin, which takes up one of the metals entirely and lets all the rest pass",
   "boil their solution with citric acid until the metals of lower weight are driven off in the steam, one after another",
   "nothing will do so, since metals that are so alike in their chemistry can never be separated by any chemical means"],
  "Spedding and colleagues, and Tompkins, Mayer and Boyd, separated rare earths by ion-exchange columns in 1947.",
  ["Spedding", "ion exchange", "ion-exchange", "chromatography"],
  ["ion-exchange separation", "complexing eluant", "column separation of rare earths"])
