# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Chemistry, batch 11 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md.
Draft: every item needs author audit and the modern-control screen."""
from common import q

C = "chemistry"

q("CHE-1909-HEAVY-RAYS-GATHER-AS-GAS", C, 1909, 1906,
  "Rutherford and Royds's proof that the heavy positive rays of radium are helium atoms: stopped in a closed vessel they give the helium spectrum.",
  "Alpha_particle",
  "Radium gives off heavy rays carrying a positive charge, bent only a little by a magnet. Measured by electric and magnetic fields, the ratio of their charge to their mass is about half that of a charged hydrogen atom. The light gas found by the sun's spectrum is always present in minerals of uranium and thorium.",
  "What might the heavy positive rays be?",
  "atoms of the light sun-gas with a double charge, which gather as that gas when the rays are stopped in a closed vessel",
  ["molecules of hydrogen carrying a single charge, which gather as hydrogen gas when the rays are stopped inside a closed vessel",
   "atoms of radium itself carrying a charge, which settle as a fine film of the metal when the rays are stopped by a vessel wall",
   "pure electric charge without any matter, which leaves nothing at all behind when the rays are stopped inside a closed vessel"],
  "Ernest Rutherford and Thomas Royds showed in 1909 that the heavy positive rays are helium atoms.",
  ["Royds", "Rutherford", "alpha", "helium"],
  ["rays are charged helium atoms", "double positive charge", "gas collected after the rays are stopped"])

q("CHE-1913-COAL-PRESSED-WITH-HYDROGEN", C, 1913, 1910,
  "Bergius's direct hydrogenation of coal under high pressure to give liquid fuels.",
  "Bergius_process",
  "Motor spirit comes only from crude oil, which some countries lack, though they hold great stores of coal. For the same amount of carbon, coal holds much less hydrogen than oil does. Liquid fats can be hardened by forcing hydrogen into them in the presence of fine metal.",
  "How might coal be turned into motor fuel?",
  "heat finely ground coal with hydrogen gas at very high pressure, which adds hydrogen to the coal and turns most of it into oil",
  ["heat the coal in a closed retort without any air, which drives all of it off as spirit and leaves no coke or tar behind",
   "dissolve the coal in strong oil of vitriol, which takes away the carbon and leaves a pure liquid fuel ready for engines",
   "burn the coal with a little air and pass the smoke through cold water, which turns all of the smoke into motor spirit"],
  "Friedrich Bergius patented the high-pressure hydrogenation of coal to liquid fuel in 1913.",
  ["Bergius", "liquefaction"],
  ["hydrogenation of coal", "high pressure", "coal converted to oil"])

q("CHE-1916-METAL-HANDS-OVER-ELECTRON", C, 1916, 1913,
  "Kossel's theory of ionic bonding: atoms gain or lose electrons to reach the arrangement of the nearest inert gas.",
  "Walther_Kossel",
  "The atom is now pictured as a small positive centre surrounded by electrons, their number rising by one from each element to the next. The inert gases form no compounds at all. The metal just after an inert gas in the table forms salts as an ion with one positive charge, and the element just before one forms an ion with one negative charge.",
  "What might explain this pattern of charges?",
  "the metal hands over one electron to the other atom, so that each is left with as many electrons as the nearest inert gas",
  ["the metal takes one electron from the other atom, so that each is left with an odd number of electrons unlike any inert gas",
   "the two atoms share all their electrons equally between them, so that neither of them carries any electric charge at all",
   "the charges come only from water in which the salts dissolve, so that the atoms in the dry salt carry no charges at all"],
  "Walther Kossel explained ionic bonding by electron transfer to inert-gas arrangements in 1916.",
  ["Kossel", "ionic bond", "octet"],
  ["electron transfer", "inert-gas electron arrangement", "ions of opposite charge"])

q("CHE-1931-FOUR-MIXED-CARBON-STATES", C, 1931, 1927,
  "Pauling's (and Slater's) hybrid orbitals: carbon's s and p orbitals combine into four equivalent tetrahedral bonding orbitals.",
  "Orbital_hybridisation",
  "The new wave mechanics gives the carbon atom four electrons for bonding: one in a rounded state and three in states pointing along three lines at right angles to each other. Yet chemists have long known that the four bonds of carbon in marsh gas are all alike and point to the corners of a regular solid with four faces.",
  "How might the four alike bonds be explained?",
  "the rounded state and the three pointed states mix into four equal new states, which point to the corners of that solid",
  ["three bonds are made by the pointed states at right angles and one by the rounded state, and they only seem alike",
   "the four bonds are made by electrons of the hydrogen atoms alone, so the states of the carbon play no part at all",
   "the four bonds spin quickly about the carbon atom, so that only on average do they seem to point to the corners"],
  "Linus Pauling explained the tetrahedral carbon bonds by hybrid orbitals in 1931.",
  ["Pauling", "Slater", "hybrid", "sp3"],
  ["mixing of s and p states", "four equivalent bonds", "tetrahedral directions"])

q("CHE-1934-PROTEIN-CRYSTAL-KEPT-WET", C, 1934, 1930,
  "Bernal and Crowfoot's sharp X-ray photographs of pepsin crystals kept in their mother liquor.",
  "John_Desmond_Bernal",
  "Crystals of the digestive ferment of the stomach can now be grown. Dried in the air and put in a beam of X-rays, as other crystals are, they give only a few blurred rings. Such crystals are known to hold much of the liquid in which they grew.",
  "How might sharp X-ray pictures be got from such crystals?",
  "seal each crystal in a thin glass tube with some of its own liquid, so that it never dries out while it lies in the beam",
  ["heat the crystals strongly before placing them in the beam, which drives out the liquid and leaves a harder crystal",
   "grind the dried crystals to a fine powder, since a powder of such crystals gives a sharper picture than whole ones",
   "nothing will do so, since these ferments are mixtures of many sizes of molecule and can form no true crystals at all"],
  "J. D. Bernal and Dorothy Crowfoot obtained sharp X-ray patterns from wet pepsin crystals in 1934.",
  ["Bernal", "Crowfoot", "Hodgkin", "pepsin"],
  ["protein crystals must stay hydrated", "mother liquor", "sharp diffraction from proteins"])

q("CHE-1948-METAL-IN-THE-LIVER-FACTOR", C, 1948, 1945,
  "The isolation of vitamin B12 (Rickes, Folkers, Smith) and the finding that it contains cobalt.",
  "Vitamin_B12",
  "Raw liver cures the deadly anaemia in which the red cells of the blood grow large and few, and chemists have long tried to isolate the active substance. It works in amounts of a few millionths of a gram. Sheep on some pastures waste away with anaemia, which a few milligrams of a salt of a trace metal cures.",
  "What might the liver factor, once purified, be found to contain?",
  "a single atom of the metal cobalt bound within one large and complicated molecule",
  ["a single atom of the metal iron bound within one large molecule, like the pigment of blood",
   "no metal at all, the factor being a simple sugar the body cannot make",
   "a large share of copper, the factor being a mere salt of copper bound loosely to protein"],
  "Workers at Merck and Glaxo isolated vitamin B12 in 1948 and found that it contains cobalt.",
  ["B12", "cobalamin", "Rickes", "Folkers"],
  ["cobalt in the anti-anaemia factor", "large complex molecule", "trace metal essential"])

q("CHE-1953-NINE-LINK-HORMONE-BUILT", C, 1953, 1950,
  "Du Vigneaud's synthesis of oxytocin, the first polypeptide hormone made in the laboratory, fully active.",
  "Oxytocin",
  "The hormone of the pituitary gland that makes the womb contract in childbirth has been purified and found to be a short chain of nine amino acids, two of them joined by a bridge of sulphur that closes a ring. Methods for joining amino acids one at a time in a chosen order have improved greatly.",
  "What might happen if the same chain is built from its amino acids in the laboratory?",
  "the made chain acts on the womb just as the natural hormone does, and it can be used to bring on childbirth",
  ["the made chain is quite inert, since a hormone must also hold a trace of metal that only the living gland can add",
   "the made chain acts on the heart and not the womb, since a chain made by hand always folds the other way",
   "the made chain is a strong poison, since every chain of amino acids made by hand is unlike any found in the body"],
  "Vincent du Vigneaud synthesised the fully active hormone oxytocin in 1953.",
  ["oxytocin", "Vigneaud", "Pitocin"],
  ["synthetic peptide hormone", "identical biological activity", "sequence determines activity"])

q("CHE-1931-SIX-ELECTRONS-ROUND-THE-RING", C, 1931, 1927,
  "Hückel's rule: rings of alternating double bonds are especially stable when they hold 6 (generally 4n+2) shared electrons; the eight-membered ring is not.",
  "H%C3%BCckel%27s_rule",
  "Benzene, a ring of six carbons with alternating double bonds, is unusually stable and does not add bromine. A ring of eight carbons with four alternating double bonds has been made, and it adds bromine at once like any ordinary unsaturated substance. Wave mechanics can now be used to work out the energies of electrons spread round a ring.",
  "What might decide whether such a ring is as stable as benzene?",
  "the count of such electrons in the ring: rings holding six or ten of them are stable while those holding four or eight are open to attack",
  ["the size of the ring alone: every ring of carbons larger than benzene is more stable still, the ring of eight included",
   "the solvent in which the ring is kept: benzene is stable only when kept dry, and adds bromine at once when wet",
   "the weight of the ring alone: the lighter the ring of carbons, the more stable, so a ring of four is most stable"],
  "Erich Hückel showed in 1931 that rings with six (4n+2) delocalised electrons are especially stable.",
  ["Hückel", "Huckel", "aromatic", "4n+2"],
  ["electron count decides ring stability", "six delocalised electrons", "eight-membered ring not stabilised"])

q("CHE-1912-WEIGHING-A-FEW-MILLIGRAMS", C, 1912, 1908,
  "Pregl's quantitative organic microanalysis: elemental analysis on a few milligrams using a microbalance and scaled-down apparatus.",
  "Fritz_Pregl",
  "To find the make-up of an organic substance, chemists burn about half a gram of it and weigh the water and carbonic acid formed. Substances taken from glands and bile can often be had only a few milligrams at a time, far too little for this. Balances have been built that weigh a few milligrams to a thousandth of a milligram.",
  "How might such small amounts be analysed?",
  "scale the burning apparatus down to suit a few milligrams and weigh its products on such a fine balance, with great care",
  ["burn the few milligrams in the usual large apparatus but for many more hours, which makes up for the small amount",
   "dissolve the few milligrams in water and judge their make-up from the colour of the solution held up to the light",
   "nothing will do, since a few milligrams always hold too few atoms for any measure of their make-up to be possible"],
  "Fritz Pregl developed quantitative organic microanalysis on a few milligrams from 1911 to 1912.",
  ["Pregl", "microanalysis"],
  ["microanalysis", "microbalance", "scaled-down combustion analysis"])
