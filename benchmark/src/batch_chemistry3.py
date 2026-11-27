# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Chemistry, batch 3. Draft v0.2: every item needs author audit."""
from common import q

C = "chemistry"

# ---------------- 1875 vantage ----------------

q("CHE-1882-SAME-DROP-FOR-SAME-NUMBER", C, 1882, 1875,
  "Raoult's law of freezing-point depression.",
  "Fran%C3%A7ois-Marie_Raoult",
  "Dissolving a substance in water lowers its freezing point, and stronger solutions freeze lower. Chemists can now find the weights of molecules of many substances from the densities of their vapours, but many substances cannot be turned to vapour.",
  "What general rule might the lowering of the freezing point follow?",
  "it is the same for equal numbers of dissolved molecules, any kind",
  ["it is the same for equal weights of dissolved substance, whatever the kind of the substance",
   "it depends only on how sweet or salty the substance is to the taste",
   "it follows no rule, each substance lowering it in its own way"],
  "François-Marie Raoult established the law of freezing-point depression in 1882.",
  ["Raoult", "cryoscopy", "colligative"],
  ["colligative property", "molar freezing-point depression", "molecular weight determination"])

q("CHE-1886-DISSOLVED-AS-GAS", C, 1886, 1875,
  "Van 't Hoff's law of osmotic pressure: dilute solutions obey the gas laws.",
  "Jacobus_Henricus_van_%27t_Hoff",
  "Films of copper ferrocyanide let water pass but hold back sugar dissolved in it, so that water flows into the sugar solution and builds up a pressure behind the film. Gases press on their vessel in proportion to their amount and their absolute temperature.",
  "How might the pressure set up by a dissolved substance behind such a film behave?",
  "like a gas: in proportion to strength and absolute temperature, as if the substance were a gas in that space",
  ["it is fixed for each substance, whatever its strength or the temperature of the solution",
   "it falls as the temperature rises, since warm water passes through the film more easily",
   "it rises only with the weight of substance dissolved behind the film, whatever the size of its molecules"],
  "Jacobus van 't Hoff showed in 1886 that osmotic pressure follows the ideal gas law.",
  ["van 't Hoff", "Pfeffer", "osmotic pressure law"],
  ["osmotic pressure", "ideal solution", "pi equals cRT"])

q("CHE-1894-LOCK-AND-KEY-FERMENT", C, 1894, 1875,
  "Emil Fischer's lock-and-key model of enzyme specificity.",
  "Emil_Fischer",
  "It has been proposed that the four bonds of carbon point to the corners of a tetrahedron, so that some molecules come in two mirror forms. Ferments are very choosy: a ferment of yeast may act on one sugar but not on its mirror form.",
  "What might explain such choosiness?",
  "the ferment and the sugar fit together by shape, as a key fits a lock",
  ["the ferment tastes the sugar and acts only on the sweeter of the two forms",
   "one mirror form is poisonous to the ferment and destroys it at once",
   "the ferment acts only on sugars that turn light to the right, by a kind of electric pull"],
  "Emil Fischer proposed the lock-and-key analogy for enzyme specificity in 1894.",
  ["Fischer", "lock and key", "lock-and-key"],
  ["stereospecificity", "shape complementarity", "enzyme specificity"])

q("CHE-1895-LIQUEFIED-AIR-OXYGEN", C, 1895, 1875,
  "Linde's regenerative liquefaction of air and separation of oxygen.",
  "Carl_von_Linde",
  "It has been shown that every gas can be made liquid if cooled below a certain temperature and then squeezed. A squeezed gas allowed to expand through a small hole grows slightly colder. Nitrogen and oxygen boil at different temperatures.",
  "How might oxygen be got cheaply and in quantity from the air?",
  "let compressed air cool itself by expansion, each lot chilling the next, till it liquefies; then distil it",
  ["heat the air with metals that take up the oxygen, then drive it off again by stronger heat",
   "pass sparks through the air for long hours, which turn the nitrogen into a solid",
   "let the air stand in very tall towers, so the heavier oxygen settles to the bottom"],
  "Carl von Linde patented his regenerative air-liquefaction process in 1895 and later air separation.",
  ["Linde", "Hampson", "Joule-Thomson"],
  ["regenerative cooling", "Joule-Thomson expansion", "fractional distillation of liquid air"])

q("CHE-1940-CHLORIDE-WITH-MAGNESIUM", C, 1940, 1875,
  "Kroll's process for titanium: reduction of titanium tetrachloride with magnesium.",
  "Kroll_process",
  "The metal of rutile is common in rocks and should be light and strong, but heated with carbon it gives a brittle carbide, and when hot it seizes oxygen and nitrogen from the air. Its chloride is a liquid easily purified, and magnesium takes chlorine from many metals.",
  "How might the pure metal of rutile be made?",
  "heat its pure chloride with magnesium in a vessel free of air",
  ["heat the ore with charcoal in a blast furnace, as is done with iron",
   "pass a strong current through a water solution of its salts until the metal forms",
   "heat the ore in open air until the oxygen is driven off by the heat"],
  "William Kroll developed the magnesium reduction of titanium tetrachloride in 1940.",
  ["Kroll", "titanium sponge"],
  ["metallothermic reduction", "inert atmosphere", "TiCl4 intermediate"])

q("CHE-1952-MOLTEN-BAND-PURIFIES", C, 1952, 1875,
  "Pfann's zone refining.",
  "Zone_melting",
  "When a melted metal or salt freezes slowly, the first solid that forms is purer than the melt, the impurities staying behind in the liquid. Chemists purify salts by crystallising them over and over, which is slow and wastes much.",
  "How might a bar of metal be made extremely pure?",
  "move a narrow melted band slowly along the bar many times, sweeping the impurities to one end",
  ["melt the whole bar and pour it into a mould, many times over",
   "dissolve the bar in acid and crystallise its salt many hundreds of times, then reduce it to metal",
   "hammer the bar while hot, which drives the impurities out at its surface"],
  "William Pfann invented zone refining in 1952, essential for transistor-grade germanium.",
  ["Pfann", "zone refining", "zone melting"],
  ["segregation coefficient", "moving molten zone", "repeated passes"])

# ---------------- 1913 vantage ----------------

q("CHE-1945-CRYSTAL-MAP-OF-MOLECULE", C, 1945, 1913,
  "Dorothy Hodgkin determines the structure of penicillin by X-ray crystallography.",
  "Dorothy_Hodgkin",
  "Chemists often argue for years over the structure of a complex natural substance, working from how it breaks down. It has just been shown that crystals scatter rays of very short wavelength in patterns that reveal how their atoms are arranged, at least for simple salts.",
  "How might such arguments over a complex substance be settled?",
  "work out the place of every atom from the way its crystals scatter such rays",
  ["break it down into ever smaller pieces and weigh each piece with great care",
   "build every possible structure by synthesis and compare each with the natural one",
   "they cannot be settled, for the structure of a complex substance can never be seen"],
  "Dorothy Hodgkin determined penicillin's structure by X-ray crystallography in 1945.",
  ["Hodgkin", "beta-lactam", "β-lactam"],
  ["X-ray crystal structure", "direct atomic positions", "natural product structure"])

q("CHE-1959-COPPER-RESTORES-PALLADIUM", C, 1959, 1913,
  "The Wacker process: palladium/copper-catalysed oxidation of ethylene to acetaldehyde.",
  "Wacker_process",
  "Solutions of palladium salts turn the gas ethylene into acetaldehyde, but the palladium is itself turned to metal, so that each ounce of costly palladium makes only a little product. Copper salts are turned back to their higher state by air, and can take metals into solution.",
  "How might the palladium reaction be made cheap?",
  "add a copper compound and blow in air, restoring the palladium",
  ["use much more palladium, since the product sells for far more than the metal itself costs",
   "use the metal left behind as the starting palladium for the next batch",
   "use gold in place of palladium, since it is found more often in nature"],
  "Jürgen Smidt and colleagues at Wacker Chemie developed the process in 1956 to 1959.",
  ["Wacker", "Smidt", "Hoechst"],
  ["catalytic cycle", "copper reoxidant", "homogeneous catalysis"])

q("CHE-1940-SUGAR-BREAKS-IN-STEPS", C, 1940, 1913,
  "The Embden–Meyerhof–Parnas pathway of glycolysis (complete by 1940).",
  "Glycolysis",
  "Muscle and yeast break sugar down without oxygen, to lactic acid or to alcohol. It has been found that juice of yeast ferments sugar faster when phosphate is added, and that sugar joined to phosphate builds up in it.",
  "How might sugar be broken down without oxygen?",
  "in a chain of small steps, each with its own ferment, the sugar first joined to phosphate",
  ["in a single step by one ferment, splitting it at once into two smaller halves of equal size",
   "by the heat of the muscle alone, in small steps, without any ferment taking part, as in boiling",
   "by burning with oxygen stored in the muscle from earlier breathing"],
  "Embden, Meyerhof, Parnas and others worked out the glycolytic pathway in the 1930s, complete by 1940.",
  ["Embden", "Meyerhof", "Parnas", "glycolysis", "Harden"],
  ["multi-step pathway", "phosphorylated intermediates", "specific enzymes"])

q("CHE-1950-PAIRED-BASE-AMOUNTS", C, 1950, 1913,
  "Chargaff's rules: A equals T and G equals C in DNA, with ratios varying between species.",
  "Chargaff%27s_rules",
  "The acid of the cell nucleus is built of a sugar, phosphate and four kinds of nitrogen bases. It is widely believed that the four bases are present in equal amounts, repeating in a simple unit, so that the acid is the same in all living things.",
  "What might careful measures of the four bases in many species show?",
  "two pairs of bases always equal each other, but the share between the pairs differs by species",
  ["all four bases in exactly equal amounts in every species, as is widely believed",
   "one base far outweighs the rest, the same base in every living thing",
   "the amounts vary at random, with no rule found among them"],
  "Erwin Chargaff reported the base-pairing ratios in 1950.",
  ["Chargaff", "base pairing", "tetranucleotide"],
  ["A=T and G=C", "species-specific composition", "against tetranucleotide hypothesis"])

q("CHE-1933-NIGHT-SIGHT-FOOD-FACTOR", C, 1933, 1913,
  "Wald finds vitamin A in the retina, linking the visual pigment to diet.",
  "George_Wald",
  "The purple pigment of the eye's rods is bleached by light and slowly formed again in the dark. Night blindness is cured by eating liver, and a food factor soluble in fat, needed for growth, has just been found in butter and egg yolk.",
  "How might the purple pigment relate to food?",
  "it is built from that factor found in butter, whose lack leads to poor sight in dim light",
  ["it is made from the iron in the blood, and so a lack of iron is what causes night blindness",
   "it is made from the iron of the blood, being renewed fresh by the eye itself",
   "it is made from sugar, so that sweet foods, eaten at night, sharpen the sight in dim light"],
  "George Wald found vitamin A in the retina in 1933, linking rhodopsin to vitamin A.",
  ["Wald", "retinal", "retinol", "rhodopsin", "vitamin A"],
  ["visual cycle", "vitamin A as chromophore", "night blindness"])

q("CHE-1957-SECOND-MESSENGER-INSIDE", C, 1957, 1913,
  "Sutherland discovers cyclic AMP as the second messenger for adrenaline.",
  "Earl_Wilbur_Sutherland_Jr.",
  "The adrenal substance poured into the blood in fright makes the liver give out sugar within seconds. It is thought to act on the surface of liver cells, yet the sugar is set free by ferments deep inside them.",
  "How might a substance outside the cell act on ferments inside it?",
  "it makes the cell form a small second substance within, which carries the message to the ferments",
  ["it passes into the cell and itself breaks down the stored sugar there",
   "it squeezes the cell, so that its stored sugar is pressed out into the blood like water from a sponge",
   "it acts on the nerves of the liver, which then set the sugar free"],
  "Earl Sutherland discovered cyclic AMP as a second messenger in 1957 to 1958.",
  ["Sutherland", "cyclic AMP", "cAMP", "second messenger"],
  ["second messenger", "signal transduction", "hormone action inside cells"])

# ---------------- 1930 vantage ----------------

q("CHE-1965-LEAD-FROM-MOTOR-FUEL", C, 1965, 1930,
  "Clair Patterson shows lead in the environment and in people is many times natural levels, mostly from leaded petrol.",
  "Clair_Cameron_Patterson",
  "Lead is now added to motor petrol to stop knocking, and is blown out of exhaust pipes in great amounts. Lead is a slow poison that builds up in the body. Most chemists hold that the lead found in people is natural and harmless.",
  "What might very careful measures of lead in air, snow and people show some decades on?",
  "many times the natural amount, most of it from the fuel of motors",
  ["only the natural amount, since the lead falls to the ground and stays there",
   "less than before, as the lead in water pipes is gradually replaced",
   "only a little more than natural, too small to matter to anyone"],
  "Clair Patterson's 1965 paper 'Contaminated and Natural Lead Environments of Man' showed industrial lead pollution.",
  ["Patterson", "leaded petrol", "tetraethyl lead"],
  ["anthropogenic lead", "clean-laboratory methods", "environmental contamination"])

q("CHE-1961-FLOW-OF-CHARGED-HYDROGEN", C, 1961, 1930,
  "Mitchell's chemiosmotic hypothesis.",
  "Chemiosmosis",
  "In living cells, the burning of food is joined to the making of a phosphate compound that serves as the energy store for work. The burning happens on membranes, and the joining stops if the membranes are damaged. Most chemists seek a high-energy compound made directly by the burning.",
  "How might the burning be joined to making the energy store?",
  "burning pumps charged hydrogen across a membrane, and its flow back drives the making of the store",
  ["a high-energy compound is made directly by the burning itself and hands its energy straight on to the store",
   "the heat of the burning is used directly to drive the making of the energy store",
   "the energy store is made by light within the cell, the burning only warming it"],
  "Peter Mitchell proposed the chemiosmotic hypothesis in 1961.",
  ["Mitchell", "chemiosmotic", "ATP synthase", "proton gradient"],
  ["proton-motive force", "membrane coupling", "oxidative phosphorylation"])
