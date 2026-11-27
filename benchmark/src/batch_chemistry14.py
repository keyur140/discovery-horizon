# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Chemistry, batch 14 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

C = "chemistry"

q("CHE-1905-SIMPLER-NUMBING-ESTER", C, 1905, 1900,
  "Einhorn's synthesis of procaine (Novocain), a simple amino ester local anaesthetic far less toxic than cocaine.",
  "Procaine",
  "Cocaine numbs the eye and skin for operations, but it is poisonous and habit forming. Its numbing power has been traced to its being an ester of benzoic acid joined to an alcohol that holds nitrogen. Some simpler esters of this kind have already been made in the laboratory.",
  "Might a simple made substance take the place of cocaine?",
  "yes, a made ester of aminobenzoic acid numbs well when injected, and is far less toxic than cocaine is",
  ["yes, but only esters built on the ring of the coca leaf, which alone carries the numbing power",
   "yes, but only common alcohol numbs as well, when injected under the skin in strong doses",
   "no, since any ester that numbs as cocaine does must also be poisonous and habit forming"],
  "Alfred Einhorn synthesised procaine (Novocain) in 1905.",
  ["Einhorn", "procaine", "Novocain", "novocaine"],
  ["synthetic local anaesthetic", "amino ester", "less toxic than cocaine"])

q("CHE-1906-AMINE-HASTENS-THE-CURE", C, 1906, 1900,
  "Oenslager's discovery of organic accelerators (aniline, then thiocarbanilide) that greatly speed the vulcanisation of rubber.",
  "George_Oenslager",
  "Rubber is hardened by heating it with sulphur for some hours, and long heating weakens it. Oxides of zinc and lead shorten the time a little. Certain organic bases holding nitrogen, such as those made from coal tar for dyes, can now be had cheaply.",
  "What might a little of such a base do when added to the rubber and sulphur?",
  "shorten the heating greatly, giving rubber as strong or stronger in a fraction of the time",
  ["stop the rubber from hardening at all, since organic bases dissolve the sulphur and carry it out of the rubber",
   "leave the curing time just as it was, since only metal oxides can ever hasten the joining of sulphur to rubber",
   "turn the rubber into a sticky liquid, since bases attack rubber as they attack fats"],
  "George Oenslager discovered organic accelerators of vulcanisation in 1906.",
  ["Oenslager", "accelerator", "thiocarbanilide"],
  ["vulcanisation accelerator", "organic nitrogen bases speed curing", "shorter cure time"])

q("CHE-1953-OVERHEATED-GLASS-TURNS-WHITE", C, 1953, 1950,
  "Stookey's discovery of glass-ceramics: an overheated photosensitive glass crystallised throughout on silver nuclei into a strong ceramic.",
  "Glass-ceramic",
  "A plate of glass holding tiny specks of silver was to be heated to 600 degrees, but the furnace ran to 900, far above its softening point. Instead of a puddle, the chemist found a milky white plate that had kept its shape. When it slipped from the tongs onto the floor, it did not break.",
  "What might the white plate be?",
  "glass turned throughout into countless tiny crystals grown on the silver, making a material much stronger than before",
  ["the same glass with a thin crust of silver on its surface, which turns it white and holds it together",
   "a plate of pure silver left after the glass boiled away in the great heat of the furnace",
   "glass full of tiny bubbles of air, which make it white and soft like a sponge"],
  "Donald Stookey discovered glass-ceramics in 1953.",
  ["Stookey", "glass-ceramic", "Pyroceram", "CorningWare"],
  ["controlled crystallisation of glass", "nucleation on metal particles", "glass-ceramic"])

q("CHE-1960-POISON-GROWS-UP-THE-CHAIN", C, 1960, 1957,
  "Hunt and Bischoff's finding at Clear Lake that DDD applied at very low strength was concentrated up the food chain to lethal levels in grebes (biomagnification).",
  "Biomagnification",
  "A lake was treated several times with a long-lasting insect poison at a strength of one part in fifty million of water, to kill the larvae of gnats. Some years later, many of the diving birds that live on the lake's fish were found dead, and their fat held the poison at more than a thousand parts in a million.",
  "What might explain such high amounts in the birds?",
  "each animal stores the poison in its fat and passes it more concentrated to whatever eats it, so the birds at the top hold the most",
  ["the sunlight on the lake made the poison far stronger, turning it into a new substance that gathers in the birds alone over the passing years",
   "the birds took up the poison only from the air above the lake, breathing in the spray, which is why their fat holds so very much of it",
   "the strength in the water was measured wrongly, since such poisons dissolve fully and spread evenly"],
  "Eric Hunt and Arthur Bischoff reported in 1960 that DDD at Clear Lake was concentrated up the food chain.",
  ["biomagnification", "bioaccumulation", "DDD", "DDT", "Clear Lake"],
  ["concentration up the food chain", "fat-soluble persistent poison", "top predators most affected"])

q("CHE-1965-CLOUDY-SOLUTION-STRONG-FIBRE", C, 1965, 1962,
  "Kwolek's discovery that liquid-crystalline solutions of rigid aromatic polyamides spin into very strong, stiff fibres (leading to Kevlar).",
  "Stephanie_Kwolek",
  "Chemists are seeking a light, stiff fibre to strengthen tyres. A new polyamide built of rigid, rod-shaped chains dissolves only in special solvents, giving a solution that is cloudy and thin rather than clear and thick, as solutions of such substances usually are. Cloudy solutions are usually thrown away as spoiled.",
  "What might happen if the cloudy solution is spun into fibre?",
  "the chains line up as it flows, giving a fibre far stronger and stiffer for its weight than nylon or steel",
  ["it clogs the spinner at once, since a cloudy solution is full of solid dirt that blocks the fine holes of the spinner",
   "it gives a weak, brittle fibre, since rigid chains hold together only feebly",
   "it gives a fibre that dissolves in water, since the chains keep the solvent"],
  "Stephanie Kwolek discovered in 1965 that liquid-crystalline aramid solutions spin into very strong fibres.",
  ["Kwolek", "Kevlar", "aramid", "liquid crystal"],
  ["liquid-crystalline polymer solution", "chain alignment in spinning", "high-strength fibre"])
