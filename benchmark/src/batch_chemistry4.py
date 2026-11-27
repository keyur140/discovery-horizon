# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Chemistry, batch 4 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md:
one option true, three plainly false by today's knowledge, all definite claims.
Draft: every item needs author audit and the modern-control screen."""
from common import q

C = "chemistry"

# ---------------- 1875 vantage ----------------

q("CHE-1883-NITROGEN-AS-AMMONIA", C, 1883, 1875,
  "Kjeldahl's method: digest organic matter in hot sulphuric acid, convert its nitrogen to ammonia, distil and titrate.",
  "Kjeldahl_method",
  "Brewers and farmers wish to know how much nitrogen is in grain, fodder and manure, since this measures their value. The usual method burns each sample with copper oxide and measures the nitrogen gas set free, which is slow, needs skill and suits only a few samples a day.",
  "What simpler way might give the nitrogen of many samples at once?",
  "boil each sample in strong oil of vitriol till clear, which turns its nitrogen into ammonia to be distilled and measured",
  ["burn each sample in an open dish and weigh the ash, since the nitrogen stays behind in the ash in a fixed proportion to the rest",
   "soak each sample in cold water for a day and weigh what dissolves, since all the nitrogen of plants is held in their soluble sugars",
   "warm each sample with iodine and judge the depth of the blue colour, since it deepens in proportion to the nitrogen present"],
  "Johan Kjeldahl introduced his sulphuric-acid digestion method for nitrogen in 1883.",
  ["Kjeldahl"],
  ["acid digestion", "nitrogen converted to ammonia", "distillation and titration of ammonia"])

q("CHE-1886-MISSING-SEVEN-PARTS", C, 1886, 1875,
  "Winkler's discovery of germanium in argyrodite, matching Mendeleev's predicted eka-silicon.",
  "Germanium",
  "A new silver ore from Saxony has been analysed with great care, but silver, sulphur and the small amounts of other known elements add up to only about ninety-three parts in a hundred, however often the analysis is repeated. It has been proposed that the table of the elements arranged by atomic weight has gaps for elements not yet found, one of them just below silicon.",
  "What might account for the missing parts of the ore?",
  "the ore holds an unknown element, very likely the one foretold to sit under silicon with just the mass and nature expected of it",
  ["the silver of the ore is partly lost as vapour during the analysis, so that the true silver content is always found to be far too low",
   "the ore holds a good deal of combined water and air, which escape unweighed when it is heated and dissolved in acids",
   "the sulphur in the ore is of a heavier kind than common sulphur, so the usual factors for weighing it give too low a figure"],
  "Clemens Winkler discovered germanium in argyrodite in 1886; it matched Mendeleev's eka-silicon.",
  ["germanium", "Winkler", "argyrodite", "eka-silicon"],
  ["new element", "predicted by the periodic table", "element below silicon"])

q("CHE-1888-ONE-CONSTANT-WEAK-ACID", C, 1888, 1887,
  "Ostwald's dilution law: weak electrolytes obey the law of mass action, so one dissociation constant fixes them at every dilution.",
  "Ostwald%27s_dilution_law",
  "It has been proposed that salts, acids and bases dissolved in water are partly split into charged parts, and the conductivity of a solution measures how far the splitting has gone. Vinegar acid conducts poorly when strong, and better per unit of acid the more it is diluted. Guldberg and Waage showed that the balance of a reversible change depends on the amounts of the reacting substances.",
  "What rule might the splitting of a weak acid follow as it is diluted?",
  "the split and unsplit parts stay in balance by the law of mass action, so one constant for each weak acid fixes its splitting at every dilution",
  ["the fraction split is the same at every dilution, and the better conductivity comes only from the greater freedom of the charged parts in the water",
   "the fraction split grows in direct proportion to the water added, so that doubling the water always doubles the fraction split",
   "the fraction split depends only on the temperature of the solution, and not at all on the amount of water added to the acid"],
  "Wilhelm Ostwald formulated his dilution law for weak electrolytes in 1888.",
  ["Ostwald", "dilution law", "dissociation constant"],
  ["law of mass action applied to ions", "dissociation constant", "weak electrolyte"])

q("CHE-1888-ALUMINA-BY-HOT-ALKALI", C, 1888, 1875,
  "The Bayer process: dissolve alumina from bauxite in hot caustic soda, leaving iron oxide behind, and precipitate pure alumina.",
  "Bayer_process",
  "A red earth from southern France is rich in alumina but holds much oxide of iron and some silica. Pure alumina is wanted in quantity for dyeing and for making the light metal. Alumina dissolves both in acids and in strong alkalis; oxide of iron dissolves in acids but not in alkalis.",
  "How might pure alumina be got cheaply from this earth?",
  "heat the ground earth under pressure with strong caustic soda, which dissolves the alumina alone so that pure alumina settles out as it cools",
  ["wash the ground earth with plenty of hot water, which carries off all the alumina in solution and leaves the oxide of iron and the silica behind in the vessel",
   "pass the ground earth slowly beneath a strong electric magnet, which lifts out every particle of iron and of silica and leaves the alumina behind quite pure",
   "dissolve the ground earth in strong spirits of salt, which takes up the alumina alone and leaves all the oxide of iron undissolved"],
  "Carl Josef Bayer patented the caustic-soda process for alumina from bauxite in 1888.",
  ["Bayer", "bauxite", "Bayer process"],
  ["caustic soda digestion", "alumina dissolves but iron oxide does not", "precipitation of pure alumina"])

q("CHE-1883-SULPHUR-FROM-STINKING-GAS", C, 1883, 1875,
  "The Claus process: burn part of the hydrogen sulphide, and react the sulphur dioxide with the rest over a catalyst to give elemental sulphur.",
  "Claus_process",
  "The soda works leave great heaps of waste that give off sulphuretted hydrogen, a stinking poisonous gas. Sulphur is valuable for making oil of vitriol. When sulphuretted hydrogen burns fully in air it gives water and sulphurous acid gas, and the two gases, sulphuretted hydrogen and sulphurous acid, are known to react together.",
  "How might the sulphur of this gas be recovered?",
  "burn a part of the gas over a heated contact substance, so the rest reacts with the sulphurous gas and lays down sulphur",
  ["pass the gas through lime water, which takes it up and turns it at once into free sulphur and chalk that settle to the bottom",
   "let the gas stand for some days in glass vessels in bright sunlight, which splits it fully into free sulphur and hydrogen",
   "bubble the gas through cold fresh water, in which it soon settles out as fine flowers of sulphur without any other change"],
  "Carl Friedrich Claus patented the partial-oxidation process for recovering sulphur from hydrogen sulphide in 1883.",
  ["Claus"],
  ["partial combustion", "hydrogen sulphide reacts with sulphur dioxide", "catalyst gives elemental sulphur"])

q("CHE-1894-MELT-SULPHUR-UNDERGROUND", C, 1894, 1875,
  "The Frasch process: pump superheated water down to melt underground sulphur and force it to the surface.",
  "Frasch_process",
  "Thick beds of almost pure sulphur lie several hundred feet down beneath layers of quicksand on the Gulf coast. Every shaft sunk to reach them has flooded or filled with poisonous gas. Sulphur melts at a little above the boiling point of water, and water kept under pressure can be heated well above its usual boiling point.",
  "How might this sulphur be brought up?",
  "send very hot water down a pipe to melt the beds where they lie, and drive the liquid up to the surface through an inner pipe",
  ["break up the beds with charges of dynamite and dredge the loose sulphur up through the quicksand like gravel",
   "pump cold water down under great pressure to dissolve the sulphur, then boil the water away at the surface to leave the sulphur",
   "set fire to the beds through a borehole and collect the sulphur that is drawn up as a vapour with the smoke"],
  "Herman Frasch developed the superheated-water method of mining sulphur in 1894.",
  ["Frasch"],
  ["superheated water", "melting sulphur underground", "pumping molten sulphur to the surface"])

# ---------------- 1899 vantage ----------------

q("CHE-1898-MORE-GASES-IN-AIR", C, 1898, 1896,
  "Ramsay and Travers's discovery of neon, krypton and xenon by fractional distillation of liquid air.",
  "Neon",
  "A heavy inert gas was recently found in the nitrogen of the air, and a light inert gas has been found in a uranium mineral, matching a line in the solar spectrum. Neither forms compounds, and in the table of elements they seem to need a column of their own, with spaces left above and below them. Air can now be liquefied in quantity.",
  "Where else might such gases be found?",
  "in the air itself, as small amounts of further inert gases, separated when liquefied air is boiled away in portions",
  ["nowhere on the earth, since the two found already are the only members of their group and the spaces in the table must stay empty",
   "only in the sun and the stars, from which they cannot be had, so that no others will ever be held and weighed in a laboratory",
   "by sparking the heavy inert gas for long hours with metals, which slowly change it into lighter and heavier gases of its kind"],
  "William Ramsay and Morris Travers discovered neon, krypton and xenon in liquefied air in 1898.",
  ["neon", "krypton", "xenon", "Ramsay", "Travers", "noble gas"],
  ["further inert gases in air", "fractional distillation of liquid air", "new group of the periodic table"])

q("CHE-1892-ARC-LIME-AND-COKE", C, 1892, 1891,
  "Willson's (and Moissan's) electric-furnace production of calcium carbide, which water turns into acetylene.",
  "Calcium_carbide",
  "In an electric arc furnace, a mixture of lime and coke heated far beyond the heat of any fire fuses into a hard grey mass. When this mass is dropped into water it bubbles strongly, giving off a gas that burns with a very bright, smoky flame, and slaked lime is left behind.",
  "What might the grey mass be?",
  "a compound of the metal of lime with carbon, which water turns into slaked lime and a gas of carbon and hydrogen",
  ["the pure metal of lime set free by the arc, which water turns into slaked lime and ordinary hydrogen gas",
   "coke that has soaked up the coal gas of the furnace, which water then drives out again along with the dust of the lime",
   "a glass of lime and silica from the furnace walls, which water attacks and turns into a burning marsh gas"],
  "Thomas Willson made calcium carbide in an electric arc furnace in 1892, and showed it gives acetylene with water.",
  ["calcium carbide", "carbide", "acetylene", "Willson"],
  ["compound of calcium and carbon", "water gives a hydrocarbon gas", "electric furnace"])

q("CHE-1906-METAL-IN-LEAF-GREEN", C, 1906, 1899,
  "Willstätter's finding that chlorophyll contains magnesium bound at the centre of a ring like that of haem.",
  "Chlorophyll",
  "The red colouring matter of blood holds iron, and its iron-free part is related to the green colouring matter of leaves. The green matter can be extracted in alcohol, but every preparation so far is impure. Some chemists find iron in its ash, others find none.",
  "What metal, if any, might belong to the green colouring matter itself?",
  "magnesium, held at the centre of a ring like that of the blood colouring matter",
  ["iron, the same metal as in the blood, held at the very centre of a closely similar ring",
   "copper, which gives the green its colour as it does in verdigris and in malachite",
   "no metal at all, the iron in the ash coming from impurities"],
  "Richard Willstätter showed from 1906 that chlorophyll contains magnesium, bound like the iron of haem.",
  ["Willstätter", "porphyrin"],
  ["magnesium in chlorophyll", "ring structure like haem", "metal at the centre"])

q("CHE-1909-THIN-GLASS-SENSES-ACID", C, 1909, 1899,
  "The glass electrode (Cremer 1906; Haber and Klemensiewicz 1909): a thin glass membrane gives a voltage set by acidity.",
  "Glass_electrode",
  "The acidity of a solution can be measured with a hydrogen electrode, a platinum plate kept wet with the solution and bathed in hydrogen gas, but it fails in solutions that poison the platinum or react with hydrogen. Glass is known to take up a little water at its surface.",
  "What simpler device might measure the acidity of any solution?",
  "a thin bulb of glass dipped in the solution, across which a voltage arises that follows the acidity",
  ["a strip of glass dipped in the solution, which grows cloudy in proportion to the acidity and is read by eye",
   "a thin bulb of glass filled with hydrogen, which passes through the glass faster as the acidity of the solution rises",
   "a glass rod rubbed with silk, whose charge leaks away into the solution at a rate set by its acidity"],
  "Fritz Haber and Zygmunt Klemensiewicz described the glass electrode for measuring acidity in 1909.",
  ["Haber", "Klemensiewicz", "glass electrode", "pH"],
  ["glass membrane potential", "voltage depends on acidity", "electrode for acidity"])

# ---------------- 1930 vantage ----------------

q("CHE-1928-RING-FROM-TWO-PARTS", C, 1928, 1925,
  "The Diels-Alder reaction: a conjugated diene adds across an alkene in one step to form a six-membered ring.",
  "Diels%E2%80%93Alder_reaction",
  "A hydrocarbon with two double bonds separated by one single bond, such as the one made from cracked oil gas, combines readily when warmed with an acid anhydride that has one double bond. They combine in equal proportions by molecules, nothing is given off, and the product holds no conjugated pair of double bonds.",
  "How might the two molecules have joined?",
  "the two ends of the first molecule bond to the two carbons of the second's double bond, closing a ring of six carbons in one step",
  ["the anhydride takes two hydrogens from the hydrocarbon and passes them to its own double bond, leaving a triple bond in the first molecule",
   "the hydrocarbon splits at its single bond into two halves, each of which then joins one end of the anhydride molecule",
   "the two are held only by residual affinity, as a loose molecular compound with every bond of both left as it was"],
  "Otto Diels and Kurt Alder described the diene synthesis in 1928.",
  ["Diels", "Alder", "diene synthesis", "cycloaddition"],
  ["six-membered ring formed", "diene adds to a double bond", "one-step addition"])

q("CHE-1932-ONE-NUMBER-PER-ELEMENT", C, 1932, 1930,
  "Pauling's electronegativity scale from the extra bond energy of bonds between unlike atoms.",
  "Electronegativity",
  "Heats of formation give the energy of bonds between atoms. The bond between two unlike atoms, such as hydrogen and chlorine, is found to be stronger than the mean of the bonds between like atoms, hydrogen with hydrogen and chlorine with chlorine. The extra strength is large for some pairs of elements and small for others.",
  "What might the extra strength reveal?",
  "each element can be given one number for its pull on shared electrons, and the extra strength grows with the square of their difference",
  ["the extra strength is nearly the same for every pair of unlike atoms, and comes from the general attraction of any two different kinds of atom",
   "the extra strength grows with the difference of the two atomic weights, and is largest for the lightest atom joined to the heaviest",
   "the extra strength comes from heat held in the walls of the vessel, and vanishes once the measurements are made more carefully"],
  "Linus Pauling introduced the electronegativity scale in 1932.",
  ["Pauling", "electronegativity"],
  ["electronegativity", "ionic character of bonds", "bond energy excess"])

q("CHE-1938-GAS-TURNS-TO-WHITE-SOLID", C, 1938, 1937,
  "Plunkett's discovery of polytetrafluoroethylene in a cylinder of tetrafluoroethylene gas.",
  "Polytetrafluoroethylene",
  "A steel cylinder filled with a gas made of carbon and fluorine stopped giving off any gas when its valve was opened, yet it weighed as much as when it was filled. Sawn open, it held a white waxy powder, very slippery to the touch, that no acid, alkali or solvent tried would attack. Other gases with a double bond between carbons are known to join into long chains under pressure.",
  "What might the white powder be?",
  "the gas molecules themselves, joined end to end into very long chains of carbon sheathed in fluorine",
  ["rust from the steel walls of the cylinder, made white and slippery by the fluorine that had soaked into the metal",
   "the gas frozen solid by the cold of its own escape, which would return to gas once it was warmed",
   "a salt formed from the gas and from moisture in the cylinder, which would dissolve if water were added"],
  "Roy Plunkett discovered polytetrafluoroethylene (PTFE) by accident in 1938.",
  ["Teflon", "PTFE", "polytetrafluoroethylene", "Plunkett"],
  ["polymerisation of a fluorine-carbon gas", "long chains", "inert slippery polymer"])

q("CHE-1945-ELEMENT-61-FROM-SPLITTING", C, 1945, 1940,
  "Element 61 (promethium) identified among uranium fission products by Marinsky, Glendenin and Coryell.",
  "Promethium",
  "Element 61, between neodymium and samarium among the rare earths, has been sought in their ores for decades. Several groups have announced finding it, but none of the claims has been confirmed. Nuclei of uranium struck by slow neutrons are now known to split into two lighter nuclei of middle weight.",
  "Where might element 61 be found?",
  "among the products of uranium splitting, since all its forms are unstable and decay away too fast to remain in ordinary ores",
  ["in rare-earth ores after finer separation, since it is there in small but steady amounts that older methods missed",
   "nowhere, since the table of the elements has no true place for it and the gap between neodymium and samarium is not real",
   "in the gases given off by rare-earth ores when they are heated, since it is a gas at ordinary temperatures, like the inert gases"],
  "Jacob Marinsky, Lawrence Glendenin and Charles Coryell identified element 61 among uranium fission products in 1945.",
  ["promethium", "Marinsky", "Glendenin", "Coryell", "illinium", "florentium"],
  ["element 61 has no stable isotope", "found among fission products", "radioactive rare earth"])

q("CHE-1952-IRON-BETWEEN-TWO-RINGS", C, 1952, 1951,
  "The sandwich structure of ferrocene (Wilkinson, Woodward, Fischer).",
  "Ferrocene",
  "A new orange compound of iron with two five-carbon rings, each bearing five hydrogens, is remarkably stable: it can be boiled without change and is not attacked by most acids. Its infrared spectrum shows only one kind of carbon-hydrogen bond, and it has no electric dipole.",
  "How might its atoms really be arranged?",
  "the iron sits sandwiched between two flat parallel rings, bound equally to all ten carbons at once",
  ["the iron is attached by a single bond to one carbon of each ring, all in a straight line",
   "the two rings are fused edge to edge into one flat sheet, with the iron attached at one corner",
   "the iron is held between the rings only as a loose salt, unbonded to any carbon"],
  "Geoffrey Wilkinson, Robert Woodward and Ernst Otto Fischer proposed the sandwich structure of ferrocene in 1952.",
  ["ferrocene", "sandwich", "metallocene", "Wilkinson", "Woodward", "Fischer"],
  ["sandwich structure", "metal bound to all ring carbons", "parallel rings"])

q("CHE-1963-CHAIN-GROWN-ON-BEADS", C, 1963, 1958,
  "Merrifield's solid-phase peptide synthesis.",
  "Peptide_synthesis",
  "Short protein chains can be made by joining amino acids one at a time, but after each step the product must be separated from the leftover reagents by crystallising or extracting it, and part of it is lost every time. A chain of twenty units is beyond reach. Insoluble resins in the form of small beads are used to separate substances by holding some and letting others wash through.",
  "How might long chains be built with little loss?",
  "fix the first amino acid to insoluble resin beads and add each next unit in turn, washing away the excess, then cut the chain free",
  ["mix all the amino acids at once in the right proportions and let them join, since they will fall into the right order of their own accord",
   "purify the product after each step by boiling it away under low pressure, since the chains turn to vapour unchanged",
   "build the chain in a strong acid that keeps every product dissolved, so the products are separated only once, at the last step"],
  "Bruce Merrifield introduced solid-phase peptide synthesis in 1963.",
  ["Merrifield", "solid-phase", "solid phase"],
  ["solid support", "stepwise addition with washing", "cleavage from the resin"])
