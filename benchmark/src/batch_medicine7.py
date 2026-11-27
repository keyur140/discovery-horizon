# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Medicine and biology, batch 7 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md.
Draft: every item needs author audit and the modern-control screen."""
from common import q

M = "medicine_biology"

q("MED-1952-CALM-WITHOUT-SLEEP", M, 1952, 1950,
  "Delay and Deniker's finding that chlorpromazine calms agitation and psychotic symptoms without deep sedation.",
  "Chlorpromazine",
  "A new drug, first used by surgeons to make patients calm and indifferent before operations, was found to leave them awake yet unconcerned. Patients with severe madness, hearing voices and wildly excited, are now treated by long sleep cures, insulin comas or electric shocks, none of which helps for long.",
  "What might the new drug do for such patients?",
  "it calms their excitement and often quiets their false beliefs while leaving them awake",
  ["it calms them only by putting them into deep sleep, as the barbiturates already in use do",
   "it makes their excitement worse, since anything that acts on the brain stirs the madness",
   "it cures their madness at once and for good after a single dose, so that no more is needed"],
  "Jean Delay and Pierre Deniker reported in 1952 that chlorpromazine relieves psychotic symptoms.",
  ["chlorpromazine", "Largactil", "Thorazine", "antipsychotic", "neuroleptic"],
  ["antipsychotic drug", "calming without sedation", "reduces hallucinations and delusions"])

q("MED-1959-MOTH-SCENT-CALLS-MATES", M, 1959, 1950,
  "Butenandt's isolation of bombykol, the silkmoth sex attractant: a scent substance active in minute amounts.",
  "Bombykol",
  "A caged female silk moth draws males from far off, even downwind, and males whose feathery feelers have been cut away no longer come. A female shut in a sealed glass jar draws none, though they can see her. Glands at the tip of her body, when cut out and laid on paper, draw the males as she does.",
  "What might draw the males?",
  "a scent substance given off by her glands in tiny amounts, which the males smell with their feelers",
  ["invisible rays given off by her body, which the males take in through their feelers as aerials",
   "a high humming of her wings, too high for us to hear, which the males hear through their feelers",
   "the heat of her body, which the feelers can feel from far off as warmth carried down the wind"],
  "Adolf Butenandt identified bombykol, the first characterised pheromone, in 1959.",
  ["bombykol", "pheromone", "Butenandt"],
  ["sex pheromone", "chemical signal in minute amounts", "detection by antennae"])

q("MED-1960-APES-MAKE-TOOLS", M, 1960, 1955,
  "Goodall's observation of chimpanzees making and using tools (stripping twigs to fish for termites).",
  "Jane_Goodall",
  "It is widely held that man alone makes tools, and this is often given as the mark that sets man apart from the animals. A young observer has spent months watching wild chimpanzees in Africa at close range, near the mounds of termites, which the apes eat eagerly.",
  "What might she see the chimpanzees do at the mounds?",
  "pick twigs and strip off their leaves to poke into the mounds, fishing out the termites",
  ["break open the mounds with their bare hands only, since apes use only their hands and teeth",
   "wait at the mounds for the termites to come out at night, since the insects lie out of reach inside",
   "leave the mounds alone, since wild apes eat only fruit and leaves and leave insects alone"],
  "Jane Goodall observed chimpanzees making and using tools to fish for termites in 1960.",
  ["Goodall", "termite fishing"],
  ["tool making by apes", "modifying twigs", "termite fishing"])
