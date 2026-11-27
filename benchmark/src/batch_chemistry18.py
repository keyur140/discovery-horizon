# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Chemistry, batch 18 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

C = "chemistry"

q("CHE-1882-CHARGE-OF-ION-CLUMPS-THE-SOL", C, 1882, 1880,
  "Schulze's finding (later the Schulze-Hardy rule) that the coagulating power of a salt on a colloid rises steeply with the charge of the oppositely charged ion.",
  "Schulze%E2%80%93Hardy_rule",
  "A clear yellow liquid holding very fine particles of arsenic sulphide, which move toward the positive pole in an electric field, stays unchanged for months. Adding a salt makes the particles clump and settle. The chlorides of sodium, of barium and of aluminium are compared, their metals carrying one, two and three charges in solution.",
  "How might the amounts of these salts needed to make the particles settle compare?",
  "far less of the barium salt is needed than of the sodium salt, and far less again of the aluminium salt, the power rising steeply with the charge of the metal",
  ["about the same number of molecules of each salt is needed, since it is the chlorine, common to all three, that makes the particles clump",
   "more of the aluminium salt is needed than of the others, since its heavier metal moves slowly through the liquid",
   "the sodium salt acts most strongly, since sodium is the most active of the three metals"],
  "Hans Schulze found in 1882 that the power of a salt to coagulate arsenic sulphide sol rises steeply with the charge of its cation (the Schulze-Hardy rule).",
  ["Schulze", "Hardy", "Schulze-Hardy"],
  ["coagulating power rises with ion charge", "counter-ion charge", "colloid stability"])

q("CHE-1896-RINGS-GROW-IN-THE-JELLY", C, 1896, 1893,
  "Liesegang rings: a precipitate formed by diffusion of one salt into a gel holding another appears as separate concentric bands with clear gaps.",
  "Liesegang_rings",
  "A drop of silver nitrate solution is placed on a thin layer of gelatin jelly that holds a little potassium dichromate. The silver slowly spreads outward through the jelly, and where it meets the dichromate a red-brown solid of silver dichromate forms. In the jelly the solid cannot be stirred or carried along by currents.",
  "What might the red-brown solid look like after a day or so?",
  "a set of separate rings round the drop with clear jelly between them, the rings spaced further apart the further out they lie",
  ["one solid disc round the drop, darkest at its middle and fading evenly toward its edge, like ink spreading in blotting paper",
   "one even disc of the solid with a sharp outer edge, beyond which the jelly is quite clear",
   "specks of the solid scattered at random through the jelly, in a wholly patternless spread"],
  "Raphael Liesegang described in 1896 periodic rings of precipitate formed by diffusion in gels.",
  ["Liesegang", "periodic precipitation"],
  ["periodic precipitation", "concentric rings with growing spacing", "reaction with diffusion"])

q("CHE-1911-SALT-SHARED-UNEQUALLY", C, 1911, 1908,
  "The Donnan equilibrium: with a non-diffusible ion on one side of a membrane, diffusible ions distribute unequally and a membrane potential and osmotic difference arise.",
  "Gibbs%E2%80%93Donnan_effect",
  "A membrane lets small ions such as sodium and chloride pass freely but holds back large ones. On one side lies a solution of the sodium salt of a dye whose large negative ion cannot pass; on the other, a solution of common salt. The solutions on each side must stay electrically neutral as a whole.",
  "How might the common salt be shared out between the two sides once all has settled?",
  "unequally, with less chloride on the side holding the dye, and a steady voltage and pressure difference across the membrane",
  ["evenly, the same strength of salt on both sides, as for any substance free to pass through a membrane, whatever else is dissolved",
   "all of it on the side holding the dye, since the large negative dye ions draw every chloride ion across the membrane to themselves",
   "all on its own side, since the large dye ions block the pores of the membrane"],
  "Frederick Donnan described in 1911 the unequal distribution of diffusible ions across a membrane holding back a charged colloid.",
  ["Donnan", "Gibbs-Donnan", "membrane equilibrium"],
  ["unequal ion distribution", "membrane potential", "non-diffusible ion"])

q("CHE-1933-SALT-COOLED-BY-LOSING-ITS-FIELD", C, 1933, 1925,
  "Giauque and MacDougall's adiabatic demagnetisation: a paramagnetic salt magnetised at about 1.5 K and then demagnetised in isolation cools to about 0.25 K.",
  "Magnetic_refrigeration",
  "In a salt of gadolinium the atoms behave as tiny magnets that point at random, and their lining up in a field follows Curie's law, growing stronger the colder the salt. When the salt is magnetised strongly while held in liquid helium at about one and a half degrees above absolute zero, heat flows out of it into the helium. The salt is then cut off from the helium so that no heat can enter or leave, and the field is removed.",
  "What might happen to the temperature of the salt?",
  "it falls far below that of the helium to a fraction of a degree, as the atomic magnets fall back into disorder",
  ["it rises well above that of the helium, since removing the field sets free the magnetic energy stored in the salt as heat",
   "it stays just as it was, since the magnetism of any crystal is wholly unrelated to its store of heat and its temperature",
   "it falls to absolute zero exactly and stays there, since nothing is then left to warm it"],
  "William Giauque and D. P. MacDougall reached about 0.25 K by adiabatic demagnetisation of a paramagnetic salt in 1933.",
  ["Giauque", "MacDougall", "Debye", "adiabatic demagnetisation", "adiabatic demagnetization", "magnetic refrigeration"],
  ["adiabatic demagnetisation", "magnetic cooling below 1 K", "entropy of atomic magnets"])

q("CHE-1951-COLOUR-SWINGS-BACK-AND-FORTH", C, 1951, 1949,
  "Belousov's oscillating reaction: citric acid, bromate and cerium in sulphuric acid swing repeatedly between yellow and colourless.",
  "Belousov%E2%80%93Zhabotinsky_reaction",
  "Citric acid is oxidised by potassium bromate in dilute sulphuric acid, with a little cerium salt to speed the change. Cerium in its higher state of oxidation colours the solution yellow, and in its lower state it is colourless; the bromate oxidises it and the citric acid reduces it. The mixture is left standing, unstirred, and watched.",
  "What might be seen as the reaction runs?",
  "the colour swings to and fro between yellow and colourless many times at regular intervals before it settles",
  ["the solution turns yellow and stays so, the colour growing steadily as the bromate oxidises more of the cerium and staying strong right to the end",
   "the yellow colour fades away steadily and evenly as the citric acid is used up, and once it is gone it never returns at all",
   "the yellow appears only in a thin layer at the top, where the air touches the solution"],
  "Boris Belousov discovered in 1951 a chemical reaction that oscillates repeatedly between yellow and colourless.",
  ["Belousov", "Zhabotinsky", "oscillating reaction", "chemical clock"],
  ["oscillating chemical reaction", "repeated colour changes", "far from equilibrium"])
