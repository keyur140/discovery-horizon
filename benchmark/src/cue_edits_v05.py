# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Negation cue pass (D36, 21 Nov 2026). Each option that carried "no", "not", "nothing",
"never", "cannot" or "none" is reworded in affirmative form with the same meaning, keeping
its comma count and roughly its length (a few options are lengthened or shortened only to
keep the seeded length rank of D33). Word-length pass (D36): in 60 items whose correct option
had the longest mean word length by the widest margin, one distractor is reworded with longer
words so that mean word length no longer points to the answer.
id -> {old option text: new option text}.
Applied by repair_v05.apply after the screen repairs. Every changed item is screened again
with the modern control models (screen r6) before the lock."""

CUE_EDITS = {
"PHY-1900-ENERGY-QUANTA": {
    "the radiation at long wavelengths is not in equilibrium with the walls and so has a temperature of its own":
        "the radiation at long wavelengths falls out of equilibrium with the walls and so has a temperature of its own",
},
"PHY-1905-LIGHT-QUANTA": {
    "the light waves resonate with the electrons, and resonance depends on colour and not on brightness, as with tuned strings of a piano":
        "the light waves resonate with the electrons, and resonance depends on colour rather than brightness, as with tuned strings of a piano",
},
"PHY-1905-RELATIVITY": {
    "the speed of light depends on the speed of the body that emits it, as with a stone thrown from a moving cart, so the ether is not needed":
        "the speed of light depends on the speed of the body that emits it, as with a stone thrown from a moving cart, so the ether is superfluous",
},
"PHY-1913-ATOM-ORBITS": {
    "the electron can move only in certain permitted orbits where it does not radiate, and light is given out only when it jumps between them":
        "the electron can move only in certain permitted orbits where it stays free of radiating, and light is given out only when it jumps between them",
},
"PHY-1915-CURVED-GRAVITY": {
    "gravitation is not a force acting at a distance but a curving of space and time by matter, which bodies follow freely":
        "gravitation is a curving of space and time by matter in place of a force acting at a distance, and bodies follow it freely",
},
"PHY-1925-ELECTRON-ROTATION": {
    "the core of the atom, not the outer electron, has a motion all of its own that splits each of the levels in two":
        "the core of the atom, rather than the outer electron, has a motion all of its own that splits each level in two",
},
"PHY-1931-ANTI-ELECTRON": {
    "the negative-energy solutions have no physical meaning and should be discarded":
        "the negative-energy solutions are mathematical artefacts and should be discarded",
},
"PHY-1956-MIRROR-ASYMMETRY": {
    "the weak forces causing these decays do not respect left and right symmetry, so one particle may decay both ways":
        "the weak forces causing these decays break the symmetry of left and right, so one particle may decay both ways",
    "the masses and lifetimes are not measured precisely enough, and the two particles in truth differ more than they seem":
        "the masses and lifetimes are measured too roughly, and the two particles in truth differ more than they seem",
},
"PHY-1957-ELECTRON-PAIRS": {
    "below that temperature the lattice ceases to vibrate entirely, so that the electrons are no longer scattered at all":
        "below that temperature the lattice ceases to vibrate entirely, so that the electrons pass along it unscattered",
},
"CHE-1916-SHARED-PAIR-BOND": {
    "atoms are held by special forces of valency that have nothing to do with their electrons, acting along fixed directions":
        "atoms are held by special forces of valency quite apart from their electrons, acting along fixed directions",
},
"CHE-1934-MADE-RADIOACTIVE": {
    "radioactivity belongs only to the heaviest elements found in nature, and can never be produced in any of the light elements":
        "radioactivity belongs only to the heaviest elements found in nature, and lies beyond reach in all of the light elements",
},
"CHE-1907-HARD-SYNTHETIC-RESIN": {
    "control the reaction with heat and pressure to give a hard resin that can be moulded and does not melt once set":
        "control the reaction with heat and pressure to give a hard resin that can be moulded and stays solid once set",
    "the tars are of no use, and a substitute for shellac must come instead from other natural gums and resins of the forest":
        "the tars are useless, and a substitute for shellac must come instead from other natural gums and resins of the forest",
},
"MED-1921-PANCREAS-EXTRACT": {
    "an extract of the island cells, made so the gland's digestive juice cannot destroy it, injected to control the disease":
        "an extract of the island cells, made so the gland's digestive juice leaves it intact, injected to control the disease",
},
"MED-1928-MOULD-KILLS-GERMS": {
    "the moulds only use up the food the bacteria need, and so the observation is of no use whatever to the practice of medicine":
        "the moulds only use up the food the bacteria need, and so the observation is useless to the practice of medicine",
},
"MED-1944-HEREDITY-SUBSTANCE": {
    "nothing, for the harmless strain was contaminated by living virulent germs":
        "it was an error, for the harmless strain was contaminated by living virulent germs",
},
"INV-1947-CRYSTAL-AMPLIFIER": {
    "a small crystal with added electrodes, in which a weak current controls a strong one, with no heated filament":
        "a small crystal with added electrodes, in which a weak current controls a strong one, and cold throughout",
    "valves of the usual kind but with longer-lived filaments made of new metals that do not burn out":
        "valves of the usual kind but with longer-lived filaments made of new metals that last for years",
    "amplifiers that use the saturation of iron cores by magnetism, in which no filament is needed":
        "amplifiers that use the saturation of iron cores by magnetism, in which a filament is needless",
},
"INV-1930-GAS-JET-PROPULSION": {
    "drive the aircraft directly by a jet of hot gas from a turbine-driven compressor and burner, with no propeller":
        "drive the aircraft directly by a jet of hot gas from a turbine-driven compressor and burner, in place of a propeller",
    "propellers with more blades that turn faster, made of new light metals that do not bend at speed":
        "propellers with more blades that turn faster, made of new light metals that stay rigid at speed",
},
"INV-1936-RULE-MACHINE": {
    "imagine an ideal machine writing symbols on a tape by fixed rules; one such machine can copy all, yet some questions none can settle":
        "imagine an ideal machine writing symbols on a tape by fixed rules; one such machine can copy all, yet some questions stay beyond every one",
    "admit that only the trained intuition of the mathematician decides truth, so no mechanical account of reasoning can ever exist at all":
        "admit that only the trained intuition of the mathematician decides truth, so any mechanical account of reasoning is impossible",
},
"CHE-1906-HEAT-THEOREM": {
    "the constant cannot be found from heat measurements, so equilibria must always be measured directly":
        "the constant lies beyond heat measurements, so equilibria must always be measured directly",
},
"CHE-1937-ELEMENT-43-ARTIFICIAL": {
    "it cannot exist at all, since the periodic table allows a gap at that place":
        "it is impossible, since the periodic table allows a gap at that place",
    "it is present but always hidden in manganese, since the two cannot be separated chemically":
        "it is present but always hidden in manganese, since the two are inseparable by chemistry",
},
"CHE-1923-ACID-GIVES-HYDROGEN": {
    "reactions in other solvents are not true acid-base reactions, and the old definition should be kept":
        "reactions in other solvents are false acid-base reactions, and the old definition should be kept",
},
"CHE-1933-HIGH-PRESSURE-WAX": {
    "nothing new, since the gas simply becomes denser and returns to its first state on release of the pressure":
        "the same gas, since it simply becomes denser and returns to its first state on release of the pressure",
},
"CHE-1931-OIL-RESISTANT-RUBBER": {
    "grow rubber trees in new lands, since no artificial product can equal the natural substance":
        "grow rubber trees in new lands, since every artificial product falls short of the natural substance",
},
"CHE-1921-ENGINE-KNOCK-CURE": {
    "cool the cylinders far more strongly with water, so that the fuel itself can never become hot enough":
        "cool the cylinders far more strongly with water, so that the fuel itself always stays too cool",
    "use fuel made from coal tar only, since petroleum fuels can never be kept from knocking":
        "use fuel made from coal tar only, since petroleum fuels always knock whatever is done",
},
"CHE-1938-SILICON-OXYGEN-CHAINS": {
    "nothing useful, since such gums are hopelessly ill-defined and decompose on standing":
        "only useless gums, since such gums are hopelessly ill-defined and decompose on standing",
},
"CHE-1913-RADIOACTIVE-LABEL": {
    "nothing can be done with it, since a substance that cannot be separated is merely an impurity":
        "it is of little use, since a substance that stays inseparable is merely a stubborn impurity",
},
"CHE-1931-BENZENE-SHARED-ELECTRONS": {
    "the double bonds flip back and forth so very fast between their positions that the two forms cannot be told apart":
        "the double bonds flip back and forth so very fast between their positions that the two forms look the same",
    "benzene is a mixture of two ring forms in which one form is so dominant the other cannot be found":
        "benzene is a mixture of two ring forms in which one form is so dominant the other escapes detection",
},
"CHE-1926-ENZYME-CRYSTAL": {
    "show that each ferment acts only while the cell that made it still lives, so it is no chemical at all":
        "show that each ferment acts only while the cell that made it still lives, so it is a living agent",
    "nothing can settle it, since ferments are a form of living force that no chemistry can ever reach":
        "it will stay unsettled, since ferments are a form of living force beyond the reach of chemistry",
},
"CHE-1913-ENZYME-SATURATION": {
    "the ferment first joins the sugar in a passing compound, and once all of it is taken up the rate can rise no more":
        "the ferment first joins the sugar in a passing compound, and once all of it is taken up the rate stops rising",
    "the ferment is a living thing that tires and cannot work faster than its own natural pace":
        "the ferment is a living thing that tires and keeps to its own natural pace at most",
},
"CHE-1923-ION-CLOUD": {
    "the salt is not wholly split, the unsplit part growing in a fixed proportion as more and more of the salt is added":
        "the salt is only partly split, the unsplit part growing in a fixed proportion as more and more of the salt is added",
},
"CHE-1953-PROTEIN-SEQUENCE": {
    "a pure protein is really a mixture of many chains of slightly different composition, with no fixed order of its parts at all":
        "a pure protein is really a mixture of many chains of slightly different composition, the order of its parts varying at random",
},
"CHE-1913-DISPLACEMENT-RULE": {
    "the kind of ray given out has no relation at all to the element produced, which must always be found by trial":
        "the kind of ray given out is unrelated to the element produced, which must always be found by trial",
    "giving out a ray changes only the weight of the atom and never its place in the table":
        "giving out a ray changes only the weight of the atom and leaves its place in the table fixed",
},
"CHE-1935-ACTIVATED-COMPLEX": {
    "molecules react by chance alone, and the rate cannot be calculated from their properties":
        "molecules react by chance alone, and the rate is beyond calculation from their properties",
},
"CHE-1955-MAN-MADE-DIAMOND": {
    "it cannot be done, since diamonds form only over millions of years deep in the earth":
        "it is impossible, since diamonds form only over millions of years deep in the earth",
},
"CHE-1932-HARD-WATER-CLEANER": {
    "make new long molecules ending in a sulphur-bearing group, whose compounds with lime do not curdle":
        "make new long molecules ending in a sulphur-bearing group, whose compounds with lime stay dissolved",
    "use only rain water for washing, collected in cisterns, so that no scum can form":
        "use only rain water for washing, collected in cisterns, so that scum is avoided",
    "make soap from different oils, such as coconut or palm oil, whose soaps are much less affected by lime":
        "manufacture soaps from alternative oils, especially coconut or palm, whose products resist limestone considerably",
},
"CHE-1927-QUANTUM-BOND": {
    "the new mechanics cannot explain the bond, which is a separate force of chemical affinity":
        "the new mechanics fails to explain the bond, which is a separate force of chemical affinity",
},
"CHE-1946-CARBON-CLOCK": {
    "none, since the amount of this carbon in living things is too small ever to be measured":
        "it is useless, since the amount of this carbon in living things is too small ever to be measured",
},
"CHE-1915-HEAT-PROOF-GLASS": {
    "window panes that do not let heat pass, keeping houses cool in summer":
        "window panes obstructing transmitted heat, keeping dwellings cool throughout summer",
    "nothing useful, since boric acid makes glass that dissolves slowly in water":
        "only a useless glass, since boric acid makes glass that dissolves slowly in water",
},
"CHE-1922-COLLISIONS-ENERGISE-WAITING-MOLECULES": {
    "a molecule can never be energised by collisions, so the energy must come from heat radiation alone, and the rate is the same at any pressure":
        "collisions are unable to energise a molecule, so the energy must come from heat radiation alone, and the rate is the same at any pressure",
},
"CHE-1933-MADE-VITAMIN-WORKS-THE-SAME": {
    "it is identical in its chemistry but does nothing against scurvy, since only the substance made by a plant is active":
        "it is identical in its chemistry but useless against scurvy, since only the substance made by a plant is active",
},
"CHE-1909-HEAVY-RAYS-GATHER-AS-GAS": {
    "pure electric charge without any matter, which leaves nothing at all behind when the rays are stopped inside a closed vessel":
        "pure electric charge without any matter, which vanishes entirely without trace when the rays are stopped inside a closed vessel",
},
"CHE-1913-COAL-PRESSED-WITH-HYDROGEN": {
    "heat the coal in a closed retort without any air, which drives all of it off as spirit and leaves no coke or tar behind":
        "heat the coal in a closed retort without any air, which drives all of it off as spirit and consumes the coke and tar",
},
"CHE-1916-METAL-HANDS-OVER-ELECTRON": {
    "the charges come only from water in which the salts dissolve, so that the atoms in the dry salt carry no charges at all":
        "the charges come only from water in which the salts dissolve, so that the atoms in the dry salt are wholly uncharged",
},
"CHE-1931-FOUR-MIXED-CARBON-STATES": {
    "the four bonds are made by electrons of the hydrogen atoms alone, so the states of the carbon play no part at all":
        "the four bonds are made by electrons of the hydrogen atoms alone, so the states of the carbon are irrelevant",
},
"CHE-1934-PROTEIN-CRYSTAL-KEPT-WET": {
    "seal each crystal in a thin glass tube with some of its own liquid, so that it never dries out while it lies in the beam":
        "seal each crystal in a thin glass tube with some of its own liquid, so that it stays wet all the while it lies in the beam",
    "nothing will do so, since these ferments are mixtures of many sizes of molecule and can form no true crystals at all":
        "it is hopeless, since these ferments are mixtures of many sizes of molecule and form only false crystals",
},
"CHE-1948-METAL-IN-THE-LIVER-FACTOR": {
    "no metal at all, the factor being a simple sugar the body cannot make":
        "a sugar free of any metal, the factor being one the body is unable to make",
},
"CHE-1953-NINE-LINK-HORMONE-BUILT": {
    "the made chain acts on the heart and not the womb, since a chain made by hand always folds the other way":
        "the made chain acts on the heart instead of the womb, since a chain made by hand always folds the other way",
},
"CHE-1912-WEIGHING-A-FEW-MILLIGRAMS": {
    "nothing will do, since a few milligrams always hold too few atoms for any measure of their make-up to be possible":
        "it is hopeless, since a few milligrams always hold too few atoms for any measure of their make-up to be possible",
},
"CHE-1947-RESIN-COLUMN-PARTS-RARE-EARTHS": {
    "nothing will do so, since metals that are so alike in their chemistry can never be separated by any chemical means":
        "it is hopeless, since metals that are so alike in their chemistry stay inseparable by every chemical means",
},
"CHE-1929-OXYGEN-HAS-LONE-SPINS": {
    "the molecule of oxygen is built of three atoms and not two, and the electrons of the odd third atom are left without partners":
        "the molecule of oxygen is built of three atoms in place of two, and the electrons of the odd third atom are left without partners",
},
"CHE-1905-SIMPLER-NUMBING-ESTER": {
    "no, since any ester that numbs as cocaine does must also be poisonous and habit forming":
        "hopeless, since any ester that numbs as cocaine does must also be poisonous and habit forming",
},
"CHE-1917-THREE-PARTS-JOIN-IN-WATER": {
    "they give only a brown tar, since three such parts mixed together join at random and never close the double ring":
        "they give only a brown tar, since three such parts mixed together join at random and leave the double ring open",
},
"CHE-1899-MIRROR-FORMS-AT-NITROGEN": {
    "it gives only one form, however it is crystallised, since an atom other than carbon can never hold its four groups fixed in space":
        "it gives only one form, however it is crystallised, since only a carbon atom can ever hold its four groups fixed firmly in space",
},
"CHE-1922-SOLVENT-SPEEDS-THE-REARRANGEMENT": {
    "the metal chlorides join the carbon ring, not as a chloride ion but whole, and carry part of it across":
        "the metal chlorides join the carbon ring, whole rather than as a chloride ion, and carry part of it across",
},
"CHE-1932-GLASS-AS-IRREGULAR-NETWORK": {
    "the same groups of four oxygens about each silicon, joined corner to corner as in quartz, but in a network with no repeating order":
        "the same groups of four oxygens about each silicon, joined corner to corner as in quartz, but in an irregular network lacking order",
},
"CHE-1926-IONS-PAIR-IN-WEAK-SOLVENTS": {
    "ions of opposite charge that come very close are held together in pairs, which carry no current and act as single bodies":
        "ions of opposite charge that come very close are held together in pairs, which are neutral to the current and act as single bodies",
},
"CHE-1935-ICE-KEEPS-DISORDER-AT-ZERO": {
    "the spectrum gives a false value, since water vapour holds many loosely joined pairs of molecules that the spectrum does not show":
        "the spectrum gives a false value, since water vapour holds many loosely joined pairs of molecules that the spectrum hides",
},
"CHE-1933-SALT-COOLED-BY-LOSING-ITS-FIELD": {
    "it falls to absolute zero exactly and stays there, since nothing is then left to warm it":
        "it falls to absolute zero exactly and stays there, since every source of warmth is then gone",
},
"CHE-1951-COLOUR-SWINGS-BACK-AND-FORTH": {
    "the yellow colour fades away steadily and evenly as the citric acid is used up, and once it is gone it never returns at all":
        "the yellow colour fades away steadily and evenly as the citric acid is used up, and once it is gone it is gone for good",
},
"CHE-1890-GAS-EATS-NICKEL-VALVES": {
    "nothing happens to it, since carbon monoxide combines with no metal at any warmth and the valves were eaten by some other gas":
        "it stays unchanged, since carbon monoxide leaves every metal alone at any warmth and the valves were eaten by some other gas",
},
"CHE-1896-BIG-CRYSTALS-EAT-SMALL": {
    "all of them slowly dissolve, until no solid is left in the vessel":
        "all of them slowly dissolve, until the vessel holds only clear liquid",
},
"CHE-1884-BALANCE-RESISTS-CHANGE": {
    "it does not shift at all, for a balance once reached is fixed by the nature of the substances":
        "it stays exactly where it was, for a balance once reached is fixed by the nature of the substances",
},
"CHE-1887-SALTS-SPLIT-IN-WATER": {
    "the salt splits into charged parts in the water of its own accord, even with no current flowing":
        "the salt splits into charged parts in the water of its own accord, even before any current flows",
},
"CHE-1894-HEAVY-NITROGEN-FROM-AIR": {
    "air holds a little of an unknown heavier gas that combines with nothing, mixed in with its nitrogen":
        "air holds a little of an unknown heavier gas that shuns all combination, mixed in with its nitrogen",
    "the leftover bubble is only water vapour, which no amount of drying can ever take out of the air":
        "the leftover bubble is only water vapour, which clings to the air through every amount of drying",
},
"CHE-1895-SUN-ELEMENT-ON-EARTH": {
    "yes, as a light gas that combines with nothing, given off by those rare minerals when they are heated":
        "yes, as a light gas that shuns all combination, given off by those rare minerals when they are heated",
    "no, for it can exist only in the great heat of the sun, and would change into other elements on cooling":
        "impossible, for it can exist only in the great heat of the sun, and would change into other elements on cooling",
    "no, for the line is only that of a known element shining in an unusual way in the great heat of the sun":
        "hopeless, for the line is only that of a known element shining in an unusual way in the great heat of the sun",
},
"CHE-1897-GENTLER-WILLOW-REMEDY": {
    "mix it with strong alcohol, which numbs the stomach so that no pain is felt":
        "mix it with strong alcohol, which numbs the stomach so that the pain goes unfelt",
},
"CHE-1962-INERT-GAS-COMPOUND": {
    "never, for their complete electrons forbid any compound whatever":
        "impossible, for their complete electrons forbid any compound whatever",
},
"CHE-1950-PUCKERED-RINGS": {
    "a loose ring that changes its shape at random, so that it has no shape of its own":
        "a loose ring that changes its shape at random, so that it lacks a shape of its own",
},
"CHE-1958-HEAVY-ATOM-PROTEIN-MAP": {
    "no, for no crystal holding many thousands of atoms could ever give a pattern sharp enough":
        "hopeless, for a crystal holding many thousands of atoms gives too blurred a pattern",
    "no, for proteins have no fixed shape, being loose tangles that change all the time":
        "hopeless, for proteins lack a fixed shape, being loose tangles that change all the time",
},
"CHE-1951-SPIRAL-PROTEIN-CHAIN": {
    "lie stretched out quite straight, side by side, with no bridges between its links at all":
        "lie stretched out quite straight, side by side, its links free of any bridges between them",
},
"CHE-1882-SAME-DROP-FOR-SAME-NUMBER": {
    "it follows no rule, each substance lowering it in its own way":
        "it follows its own course, each substance lowering it in its own way",
},
"CHE-1945-CRYSTAL-MAP-OF-MOLECULE": {
    "they cannot be settled, for the structure of a complex substance can never be seen":
        "they will stay unsettled, for the structure of a complex substance is hidden from view",
},
"CHE-1950-PAIRED-BASE-AMOUNTS": {
    "the amounts vary at random, with no rule found among them":
        "the amounts vary at random, without any rule among them",
},
"CHE-1888-ONE-CONSTANT-WEAK-ACID": {
    "the fraction split depends only on the temperature of the solution, and not at all on the amount of water added to the acid":
        "the fraction split depends only on the temperature of the solution, and is unaffected by the amount of water added to the acid",
},
"CHE-1898-MORE-GASES-IN-AIR": {
    "only in the sun and the stars, from which they cannot be had, so that no others will ever be held and weighed in a laboratory":
        "only in the sun and the stars, far out of reach, so that any others will stay beyond a laboratory's balance for ever",
},
"CHE-1895-METAL-POWDER-BURNS-OXIDE": {
    "nothing at all happens, since two metallic oxides cannot act on each other and the aluminium only melts and runs out of the mixture":
        "the mixture stays as it was, since two metallic oxides leave each other alone and the aluminium only melts and runs out of the mixture",
},
"CHE-1913-NO-MOLECULES-IN-ROCK-SALT": {
    "there are no separate salt molecules: each sodium stands at equal distance from six chlorines, and each chlorine from six sodiums":
        "separate salt molecules are absent: each sodium stands at equal distance from six chlorines, and each chlorine from six sodiums",
},
"CHE-1937-ONE-NUMBER-PER-SIDE-GROUP": {
    "each reaction has its own order of groups, unrelated to any other, so no single number for a group could ever be found":
        "each reaction has its own order of groups, unrelated to any other, so a single number for each group is a vain hope",
    "each group acts only when next to the reacting place, with no effect at all from the far side of the ring":
        "each group acts only when next to the reacting place, the far side of the ring being without any effect",
},
"CHE-1945-STRAINED-FOUR-RING": {
    "a long open chain with no rings at all, holding the sulphur at one end; settled by measuring the heat given out when it burns":
        "a long open chain free of any ring, holding the sulphur at one end; settled by measuring the heat given out when it burns",
    "two rings of six atoms joined by a sulphur bridge, with no nitrogen in any ring; settled by the colour that it gives with the salts of iron":
        "two rings of six atoms joined by a sulphur bridge, with all the nitrogen outside the rings; settled by the colour that it gives with the salts of iron",
},
"CHE-1906-SMALL-HELPER-OF-THE-FERMENT": {
    "fermentation needs only the salt of the juice, which passes through the parchment, the large part inside the bag doing nothing of its own":
        "fermentation needs only the salt of the juice, which passes through the parchment, the large part inside the bag being idle all on its own",
},
"CHE-1926-LIGHT-UNDOES-THE-GAS": {
    "cells use oxygen with no special substance at all, carbon monoxide only crowding the oxygen out of the yeast":
        "cells use oxygen directly without any special substance, carbon monoxide only crowding the oxygen out of the yeast",
},
"CHE-1942-POWDER-FLOWS-LIKE-A-LIQUID": {
    "use the catalyst as large solid bricks that never take up coke, since coke settles only on fine powders and never on bricks":
        "use the catalyst as large solid bricks that stay free of coke, since coke settles only on fine powders and spares the bricks",
},
"CHE-1925-FEW-ACTIVE-SPOTS": {
    "the surface does no work at all, the nickel acting by a vapour it gives off, which the poisons and heat both stop":
        "the surface itself is wholly idle, the nickel acting by a vapour it gives off, which the poisons and heat both stop",
    "the whole surface works equally, and the poisons act on the hydrogen in the gas, not on the surface of the nickel":
        "the whole surface works equally, and the poisons act on the hydrogen in the gas, rather than on the surface of the nickel",
},
"CHE-1952-NEW-ELEMENTS-IN-THE-BLAST-DUST": {
    "nothing new, since a nucleus can take up only one neutron at a time, so no element beyond the reactor-made ones can form":
        "only the familiar ones, since a nucleus can take up only one neutron at a time, so the reactor-made elements are the limit",
    "only lighter elements, since the great heat breaks every heavy nucleus apart and leaves nothing heavier than iron in the dust":
        "only lighter elements, since the great heat breaks every heavy nucleus apart and leaves iron as the heaviest element in the dust",
},
"CHE-1926-BIG-RING-IN-THE-MUSK": {
    "very large rings of fifteen or seventeen carbons, quite stable because such rings are not flat but folded":
        "very large rings of fifteen or seventeen carbons, quite stable because such rings are folded rather than flat",
    "small rings of five or six carbons bearing long side chains, since rings larger than six cannot exist":
        "small rings of five or six carbons bearing long side chains, since rings larger than six are impossible",
    "long open chains with no ring at all, the formula showing a ring only through an error of analysis":
        "long open chains free of any ring, the formula showing a ring only through an error of analysis",
},
"CHE-1944-SECOND-ROW-OF-RARE-EARTHS": {
    "in no series at all, each new element beyond uranium having its own chemistry unrelated to any element already known":
        "outside every series, each new element beyond uranium having its own chemistry unrelated to any element already known",
},
"CHE-1952-METAL-LEVELS-SPLIT": {
    "the surrounding groups alone absorb the light, the metal playing no part, so that water and ammonia carry the colour themselves":
        "the surrounding groups alone absorb the light, the metal standing idle, so that water and ammonia carry the colour themselves",
},
"CHE-1956-CHAINS-THAT-STAY-ALIVE": {
    "nothing happens, since every chain stops for good within a second of its start, and new ones form only":
        "the chains lie idle, since each chain stops for good a second after its start, and new ones form only",
},
"MED-1881-WARM-GROWN-WEAK-GERM": {
    "no: only cowpox protects, and only against smallpox alone, by a special and rare gift of nature":
        "impossible: only cowpox protects, and only against smallpox, by a special and rare gift of nature",
    "no: once an animal meets the germ, it will always fall ill, whatever is done":
        "impossible: once an animal meets the germ, it will always fall ill, whatever is done",
},
"MED-1882-THREADS-SPLIT-LENGTHWISE": {
    "the threads dissolve into the fluid of the cell and play no part at all":
        "the threads dissolve into the fluid of the cell and are of little account",
},
"MED-1889-GLAND-REMOVED-SUGAR": {
    "it cannot digest fat, and wastes away, though the sugar of its blood stays quite steady":
        "it fails to digest fat, and wastes away, though the sugar of its blood stays quite steady",
    "it dies at once of bleeding, for the gland, rich in vessels, cannot be removed safely":
        "it dies at once of bleeding, for the gland, rich in vessels, is too dangerous to remove",
},
"MED-1890-SERUM-AGAINST-POISON": {
    "cut out the small place where the germ lives, and nothing more":
        "cut out the small place where the germ lives, and leave it at that",
},
"MED-1964-HELPING-KIN-SPREADS-TRAITS": {
    "by chance alone, for natural selection cannot act on creatures that never breed":
        "by chance alone, for natural selection is powerless over creatures that stay childless",
},
"MED-1930-RARER-SEX-PAYS": {
    "because nature wastes nothing, and equal numbers, in every species, give the most young":
        "because nature is thrifty, and equal numbers, in every species, give the most young",
},
"MED-1940-PURIFIED-MOULD-JUICE-CURES": {
    "no: any juice that kills germs so strongly must also poison the body of the one who takes it":
        "hopeless: any juice that kills germs so strongly must also poison the body of the one who takes it",
    "yes, but only when rubbed on the skin, never when given by injection":
        "yes, but exclusively through external application, injections proving ineffective",
},
"MED-1951-RED-BELLY-RELEASES-ATTACK": {
    "a crude model with a red underside is attacked, while a true-shaped fish model without red is not":
        "a crude model with a red underside is attacked, while a true-shaped fish model without red is ignored",
    "only a perfect model, true in shape, colour and motion, sets off the attack, never a crude one at all":
        "only a perfect model, true in shape, colour and motion, sets off the attack, a crude one being ignored",
},
"MED-1958-WARBLERS-SPLIT-THE-TREE": {
    "they do not live together for long; four of the five are dying out in those forests, as the theory demands":
        "they live together only briefly; four of the five are dying out in those forests, as the theory demands",
    "insects are so many that the birds never compete, and nothing more is needed":
        "insects are so many that the birds share them freely, and that is the whole story",
},
"MED-1944-BLUE-BABY-SHUNT": {
    "nothing can be done, for the heart cannot be operated upon":
        "it is hopeless, for the heart is beyond the surgeon's reach",
},
"MED-1955-FERMENTS-SHUT-IN-BAGS": {
    "they are made only at the moment of death, never in the living cell":
        "they are made only at the moment of death, being absent in living cells",
    "they act only on food taken from outside, never on the cell's own matter":
        "they act only on food taken from outside, sparing the cell's own matter",
},
"MED-1955-BRAIN-SENDS-SUBSTANCES-DOWN": {
    "it cannot; the gland acts wholly by itself, whatever the brain does":
        "it is powerless; the gland acts wholly by itself, whatever the brain does",
},
"MED-1955-DUMMY-PILL-THIRD-IMPROVE": {
    "only those who are weak in mind, never sound patients":
        "only those who are weak in mind, sound ones staying unmoved",
},
"MED-1949-GLYCERINE-SAVES-FROZEN-CELLS": {
    "freeze them as slowly as possible, with no substance added, so that the ice forms gently":
        "freeze them as slowly as possible, in their own fluid alone, so that the ice forms gently",
},
"MED-1958-SURFACE-MARKERS-REJECTION": {
    "the surgeon's stitches are never quite fine enough when joining the flesh of strangers":
        "the surgeon's stitches are always a little too coarse when joining the flesh of strangers",
},
"INV-1880-VOICE-ON-A-SUNBEAM": {
    "no: light can carry pictures, but never sound of any kind":
        "impossible: light can carry pictures, but sound is beyond it",
},
"INV-1952-STRIPED-CODE-READER": {
    "weigh each article, since no two kinds of goods weigh the same":
        "weigh each article, since every kind of goods has a weight of its own",
},
"INV-1945-SHORT-WAVES-COOK-FOOD": {
    "no: such waves would make the food poisonous to eat":
        "dangerous: such waves would make the food poisonous to eat",
},
"PHY-1883-EDDIES-ONE-NUMBER": {
    "only when the pipe is rough inside, never in a perfectly smooth one":
        "only when the pipe is rough inside, a perfectly smooth one staying calm",
    "at random times, with no rule that can be given for it":
        "at random times, beyond the reach of any rule whatever",
},
"PHY-1891-EARTH-WOBBLE-LONGER": {
    "no swing at all, since the axis is fixed within the earth for ever":
        "a perfectly still axis, since it is fixed within the earth for ever",
},
"PHY-1926-HIGH-RIVER-OF-WIND": {
    "winds that blow straight up and down, never across":
        "winds that blow straight up and down, always vertical",
},
"PHY-1942-SUN-RADIO-BURSTS": {
    "only heat waves, far longer than light, which warm the air but carry no signal":
        "only heat waves, far longer than light, which warm the air but carry a blank signal",
},
"CHE-1916-ONE-LAYER-ON-SURFACE": {
    "in one layer a molecule thick, then no more":
        "in one layer a molecule thick, and there it stops",
},
"INV-1888-TURNING-FIELD-MOTOR": {
    "give the rotor a sharp electric shock at each turn, which kicks it round with no brushes":
        "give the rotor a sharp electric shock at each turn, which kicks it round brushless",
},
"INV-1957-STEP-ROCKET-MOON": {
    "it cannot be done, since no fuel holds enough power to give such speed":
        "it is impossible, since every fuel holds too little power to give such speed",
},
"INV-1904-ONE-WAY-BULB": {
    "act as a lamp to send signals by flashes of light over the sea at night, which a telephone cannot":
        "act as a lamp to send signals by flashes of light over the sea at night, beyond a telephone's power",
},
"INV-1906-VOICE-ON-STEADY-WAVE": {
    "it cannot be done, since sparks can never carry anything but dots and dashes":
        "it is impossible, since sparks are able to carry dots and dashes alone",
},
"INV-1913-GAS-IN-LAMP": {
    "fill the bulb with a gas that does not react, and wind the filament into a tight coil":
        "fill the bulb with an inactive gas, and wind the filament into a tight coil",
    "make the vacuum still more perfect, so nothing at all is left in the bulb":
        "make the vacuum still more perfect, so the bulb is left entirely empty",
},
"INV-1918-BEAT-DOWN-RECEIVER": {
    "use only crystal detectors, which need no tuning or tubes at all":
        "use only crystal detectors, which work free of tuning and tubes",
},
"INV-1922-SOUND-STRIP-ON-FILM": {
    "print the words on cards, between the scenes, so that no sound is needed":
        "print the words on cards, between the scenes, so that sound is needless",
},
"INV-1936-TWO-ROTOR-LIFT": {
    "make the lifting screw of cloth, on a light frame, which is so light it gives no twist":
        "make the lifting screw of cloth, on a light frame, which is so light it gives too little twist",
    "let the body turn slowly with the twist, since the pilot, turning too, will not notice":
        "let the body turn slowly with the twist, since the pilot, turning too, will be unaware",
},
"INV-1945-SET-BY-NUMBER-MACHINE": {
    "print each problem's answer table once in a book, so the machine need not be reset":
        "print each problem's answer table once in a book, so the machine is spared resetting",
},
"INV-1942-PILE-OF-URANIUM": {
    "pack pure uranium metal into a small ball, with no other matter of any kind mixed in among it at all":
        "pack pure uranium metal into a small ball, quite free of any other matter of any kind mixed in among it",
},
"INV-1948-TOP-RATE-OF-MESSAGES": {
    "the rate is set only by how fast the electricity runs along the wire itself, and noise does not matter to it at all":
        "the rate is set only by how fast the electricity runs along the wire itself, and noise is irrelevant to it",
},
"INV-1953-OUTSIDE-BODY-PUMP": {
    "replace the blood with salt water for the time of the operation, which then needs no pumping at all":
        "replace the blood with salt water for the time of the operation, which then can stand still in the vessels",
},
"INV-1958-SKIN-PULSE-HEART": {
    "nothing can be done, since the fault lies deep within the heart":
        "it is hopeless, since the fault lies deep within the heart",
},
"INV-1910-BULB-BELOW-THE-BOW": {
    "fit sharp fins along the sides near the waterline, which cut each wave into ripples that carry away no energy":
        "fit sharp fins along the sides near the waterline, which cut each wave into ripples that carry away little energy",
},
"INV-1926-ROW-OF-IDLE-RODS": {
    "surround the fed rod with a closed metal box, since a box lets the waves out only through its open end and so needs no other rods of any kind":
        "surround the fed rod with a closed metal box, since a box lets the waves out only through its open end and so makes other rods of any kind needless",
},
"INV-1893-FUEL-SPRAYED-INTO-AIR": {
    "let the engine draw pure petrol vapour with no air at all, since the air only thins the charge and so weakens every stroke of the piston":
        "let the engine draw pure petrol vapour free of air, since the air only thins the charge and so weakens every stroke of the piston",
},
"INV-1915-THICK-METAL-WING-NO-WIRES": {
    "make the wings as thin as paper with no frame inside them, since a wing needs no strength at all to lift the machine":
        "make the wings as thin as paper with empty insides, since a wing needs very little strength to lift the machine",
    "coat every wire with thick oil, which lets the air slip past it so that the wires then cause no drag at all in flight":
        "coat every wire with thick oil, which lets the air slip past it so that the wires then cause zero drag in flight",
},
"INV-1915-VALVES-ALONG-THE-LINE": {
    "send the talk with a far stronger current at the start, since a line loses nothing more once its current is made strong enough":
        "send the talk with a far stronger current at the start, since a line stops losing once its current is made strong enough",
},
"INV-1946-STEEL-BELT-UNDER-TREAD": {
    "fill the tyre with water instead of air, since water cannot be squeezed and so keeps the tread from moving against the road as it rolls":
        "fill the tyre with water instead of air, since water resists squeezing and so keeps the tread from moving against the road as it rolls",
    "leave the cords out altogether and make the tyre of rubber alone, which then bends evenly all round and so never squirms against the road":
        "leave the cords out altogether and make the tyre of rubber alone, which then bends evenly all round and so stays still against the road",
},
"INV-1947-SPOTS-ON-A-SCREEN-REMEMBER": {
    "write each figure as a dent burned into the screen by the beam, which keeps the figure there for ever and can never be wiped out again":
        "write each figure as a dent burned into the screen by the beam, which keeps the figure there for ever and is beyond any wiping out",
},
"INV-1902-SPARK-AT-A-FIXED-GAP": {
    "make the glowing tube white-hot with a larger flame, since a hotter tube in the cylinder can never fire the charge too early":
        "make the glowing tube white-hot with a larger flame, since a hotter tube in the cylinder always fires the charge at the right time",
},
"INV-1915-VAPOUR-JET-SWEEPS-THE-GAS": {
    "heat the tube white-hot for some hours, since great heat burns up every molecule of gas so that no gas at all remains":
        "heat the tube white-hot for some hours, since great heat burns up every molecule of gas so that the tube is left empty",
},
"INV-1922-COLD-FROM-A-FLAME-NO-PUMP": {
    "fill the circuit with a light gas that the water does not take up, so the pressure is the same everywhere and the ammonia evaporates into that gas":
        "fill the circuit with a light gas that the water leaves undissolved, so the pressure is the same everywhere and the ammonia evaporates into that gas",
},
"INV-1916-CRYSTAL-DRAWN-FROM-THE-MELT": {
    "a glass-like metal with no crystals in it at all, since the thread freezes too fast for any crystal to form":
        "a glass-like metal free of crystals, since the thread freezes too fast for any crystal to form",
},
"INV-1933-MOULD-SHAKEN-AS-METAL-FREEZES": {
    "heat the walls of the mould red hot, so that the metal never freezes against them at all, the strand freezing only after it has left the mould":
        "heat the walls of the mould red hot, so that the metal stays liquid against them, the strand freezing only after it has left the mould",
},
"INV-1915-SEND-ONE-SIDE-BAND-ONLY": {
    "send both waves beside the carrier at half power each, since either one alone holds none of the speech":
        "send both waves beside the carrier at half power each, since either one alone holds only noise",
},
"INV-1908-STEAM-LEAVES-BY-THE-MIDDLE": {
    "wrap the whole cylinder in a jacket of cold running water, so that the walls stay at one even temperature and the steam then cannot condense on them":
        "wrap the whole cylinder in a jacket of cold running water, so that the walls stay at one even temperature and the steam then stays dry against them",
},
"INV-1958-SHIP-FINDS-ITSELF-BY-SATELLITE": {
    "nothing beyond the satellite's speed, since the change of pitch depends only on how fast the satellite moves and not at all on where the listener stands":
        "only the satellite's speed, since the change of pitch depends only on how fast the satellite moves and is unaffected by where the listener stands",
},
"INV-1963-TWO-KINDS-IN-SERIES-IDLE": {
    "put one transistor of each kind in series between the supply and ground with their gates joined, so in either state one of them is off and no steady current flows":
        "put one transistor of each kind in series between the supply and ground with their gates joined, so in either state one of them is off and the steady current stops",
},
"INV-1899-NICKEL-AND-CADMIUM-IN-POTASH": {
    "plates of nickel oxide and of cadmium standing in potash, which only carries the charge between them and is not used up":
        "plates of nickel oxide and of cadmium standing in potash, which only carries the charge between them and stays unconsumed",
},
"INV-1960-BEST-GUESS-UPDATED-EACH-STEP": {
    "average the last few measurements with equal weights, since the laws of motion add nothing once there are several readings":
        "average the last few measurements with equal weights, since the laws of motion add little once there are several readings",
},
"INV-1892-IRON-RODS-IN-CONCRETE": {
    "make the beams far deeper and heavier, so the concrete is never pulled at all":
        "make the beams far deeper and heavier, so the concrete is only ever squeezed",
},
"INV-1924-QUICK-FROZEN-FOOD": {
    "keep it on ice just above freezing, never letting it freeze at all":
        "keep it on ice just above freezing, always short of freezing",
    "pack it in salt before freezing, so that the salt keeps the flesh firm when thawed":
        "pack it amongst salt before freezing, so that salting preserves firmness throughout thawing",
},
"INV-1937-SAMPLED-CODED-VOICE": {
    "send the speech on waves so long that they pick up no noise on the way":
        "send the speech on waves so long that they stay free of noise on the way",
},
"INV-1956-UNDERSEA-AMPLIFIED-CABLE": {
    "send the speech by wireless alone, since cables can never carry it so far":
        "send the speech by wireless alone, since cables fail to carry it so far",
},
"INV-1951-STEADY-PILE-STEAM": {
    "it cannot be done, since such a chain could never be held steady in a pile for any useful length of time":
        "it is impossible, since such a chain would run wild in a pile within any useful length of time",
},
"INV-1885-STEEL-FRAME-TALL-BUILDING": {
    "build of lighter bricks, which weigh less, so the walls need not be so thick":
        "build of lighter bricks, which weigh less, so the walls can be thinner",
},
"INV-1885-CHAIN-DRIVEN-SMALL-WHEELS": {
    "fix a small steam engine to the front wheel, so the rider need not pedal":
        "fix a small steam engine to the front wheel, so the rider is spared pedalling",
},
"INV-1886-PASTE-FILLED-CELL": {
    "use solid salts alone with no liquid, packed tightly between the zinc and the carbon rod":
        "use dry solid salts alone, packed tightly between the zinc and the carbon rod",
},
"INV-1909-GLASS-WITH-FILM-BETWEEN": {
    "cool the glass very slowly after making, so that it holds no strains":
        "cool the glass very slowly after making, so that it is free of strains",
},
"INV-1940-WIND-TWISTS-SLENDER-BRIDGE": {
    "none, since only great storms push hard enough to harm a strong bridge":
        "harmless, since only great storms push hard enough to harm a strong bridge",
    "none, since a steady wind pushes steadily and so cannot make the deck swing back and forth at all":
        "harmless, since a steady wind pushes steadily and so is unable to make the deck swing back and forth",
},
"INV-1947-FASTER-THAN-SOUND-FLIGHT": {
    "no, the steep rise of resistance forms a wall that no machine with a man can ever pass":
        "impossible, the steep rise of resistance forms a wall beyond any machine with a man",
    "yes, easily, for the air offers no more resistance at that speed than it does at any of the lower speeds":
        "yes, easily, for the air offers the same resistance at that speed as it does at any of the lower speeds",
},
"INV-1933-COLD-WATER-IN-THE-DAM": {
    "pour it all in one great body as fast as possible, since concrete poured at once cools evenly throughout and so it can never crack at all":
        "pour it all in one great body as fast as possible, since concrete poured at once cools evenly throughout and so it stays whole and sound",
    "leave out the cement and bind the sand and stone with pure lime alone, since lime gives off no heat at all when it sets hard":
        "leave out the cement and bind the sand and stone with pure lime alone, since lime stays cold when it sets hard",
},
"INV-1905-WASTE-GAS-PUMPS-AIR": {
    "nothing can be done with the exhaust gases, since spent gases have given up all their power and can do no more work":
        "the exhaust gases are useless, since spent gases have given up all their power and are spent for any further work",
},
"INV-1925-LIGHT-CONE-ON-A-COIL": {
    "use a larger stiff iron plate clamped firmly at its edge, which rings at no pitch of its own once it is made large enough to fill a room":
        "use a larger stiff iron plate clamped firmly at its edge, which loses any pitch of its own once it is made large enough to fill a large room",
},
"INV-1929-WIRE-INSIDE-A-TUBE": {
    "string a single bare copper wire high on poles with no return wire, since the high frequencies then return through the air itself":
        "string a single bare copper wire high on poles without a return wire, since the high frequencies then return through the air itself",
},
"INV-1948-PETROL-FLOAT-FOR-THE-DEEP": {
    "lower an open diving bell on a much longer steel cable, since a cable can never break under its own weight in deep sea water":
        "lower an open diving bell on a much longer steel cable, since a steel cable always holds under its own weight in deep sea water",
},
"INV-1903-ROCKET-NEEDS-NO-AIR": {
    "no, since it moves only by pushing against the air, so it would stop at once when it passed beyond the very top of all the atmosphere":
        "impossible, since it moves only by pushing against the air, so it would stop at once when it passed beyond the very top of all the atmosphere",
    "yes, but it can never move faster than its gas leaves it, however much fuel it carries, so it could never leave the earth":
        "yes, but it is always slower than its gas leaves it, however much fuel it carries, so it would stay bound to the earth",
    "yes, but only for an instant, since in empty space the gas would freeze inside it and the rocket could not burn further":
        "yes, but only for an instant, since in empty space the gas would freeze inside it and the rocket would stop burning",
},
"INV-1906-ALLOY-HARDENS-ON-THE-SHELF": {
    "the pieces were unchanged in every way, since an alloy cannot alter at room temperature once it has cooled to it":
        "the pieces were unchanged in every way, since an alloy stays fixed at room temperature once it has cooled to it",
},
"INV-1923-WIND-SPUN-ROTOR": {
    "use a large rotor that is not driven by the engine but spun by the air flowing up through it, its blades hinged so they can rise and fall":
        "use a large rotor left free of the engine and spun by the air flowing up through it, its blades hinged so they can rise and fall",
},
"INV-1913-HOT-WIRE-XRAY-TUBE": {
    "coat the target with radium, since radium gives the same rays always and needs no electrons striking the target":
        "coat the target with radium, since radium gives the same rays always and can spare the electrons striking the target",
},
"INV-1937-BUNCHED-BEAM-AMPLIFIER": {
    "use a large cavity instead of a small one, since a larger box rings at shorter waves and so needs no beam of electrons to amplify them":
        "use a large cavity instead of a small one, since a larger box rings at shorter waves and so can spare the beam of electrons to amplify them",
},
"INV-1962-GLOWING-CRYSTAL-JUNCTION": {
    "give out no light at all, since only a heated wire, never a cold crystal, can ever give visible light":
        "stay dark, since only a heated wire, unlike a cold crystal, can ever give visible light",
    "give out only more infra-red light, since the colour of light from a junction never depends on the crystal used":
        "give out only more infra-red light, since the colour of light from a junction is the same whatever the crystal used",
},
"INV-1910-START-AND-STOP-PULSES": {
    "send all five signals of a letter at once on five separate wires, since five wires need no machines to run in step with one another":
        "send all five signals of a letter at once on five separate wires, since five wires spare the machines from running in step with one another",
},
"INV-1959-FIELD-THROUGH-THE-OXIDE": {
    "control the current in the silicon beneath by its voltage alone, drawing almost no current itself, giving a new kind of amplifier":
        "control the current in the silicon beneath by its voltage alone, drawing a mere trickle itself, giving a new kind of amplifier",
    "do nothing to the current, since the oxide is an insulator and no electric field can pass through any insulator":
        "leave the current as it was, since the oxide is an insulator and every insulator blocks an electric field",
    "carry the whole current itself through the oxide, which conducts when heated, so the silicon carries none at all":
        "carry the whole current itself through the oxide, which conducts when heated, so the silicon stays idle",
    "only store charge like a condenser, since a plate laid on an insulator can never change the current that flows in the silicon beneath it":
        "only store charge like a condenser, since a plate laid on an insulator leaves unchanged the current that flows in the silicon beneath it",
},
"INV-1964-MESSAGE-IN-SMALL-BLOCKS": {
    "give every pair of users its own private line, laid separately, since separate lines cannot be cut off by damage to any other line":
        "give every pair of users its own private line, laid separately, since separate lines are safe from damage to any other line",
    "send each whole message by radio to every junction at once, since a message that reaches all junctions needs no route at all":
        "send each whole message by radio to every junction at once, since a message that reaches all junctions can do without a route",
},
"MED-1900-PARTICULATE-HEREDITY": {
    "characters are carried by separate units that do not blend but pass on unchanged, reappearing in fixed proportions":
        "characters are carried by separate units that stay distinct and pass on unchanged, reappearing in fixed proportions",
    "characters do blend, but new variations arise so often that blending never wholly removes them":
        "characters do blend, but new variations arise so often that blending always leaves some behind",
},
"MED-1905-SEX-CHROMOSOME": {
    "whether the fertilising sperm carries that special body or not, the father thus fixing the sex":
        "whether the fertilising sperm carries that special body or lacks it, the father thus fixing the sex",
},
"MED-1913-LINKAGE-MAP": {
    "the fractions are set by chance and differ in every experiment, so they reveal nothing at all":
        "the fractions are set by chance and differ in every experiment, so they are meaningless",
},
"MED-1908-STABLE-PROPORTIONS": {
    "the new theory of heredity must be wrong, since it predicts something that is not seen":
        "the new theory of heredity must be wrong, since it predicts something that is unseen in nature",
},
"MED-1914-IODINE-HORMONE": {
    "a ferment that acts in the gland itself, and so cannot pass into the blood":
        "a ferment that acts in the gland itself, and so stays out of the blood",
    "a protein of the gland that acts on the nerves and contains no iodine at all":
        "a protein of the gland that acts on the nerves and is entirely free of iodine",
},
"MED-1902-HARMFUL-SECOND-DOSE": {
    "the second dose will have no effect at all, the dogs being already fully protected by the first injection of the poison":
        "the second dose will be harmless, the dogs being already fully protected by the first injection of the poison",
    "the second dose will act exactly as the first did, since the toxin leaves no lasting trace":
        "the second dose will act exactly as the first did, since the toxin leaves the body unmarked",
},
"MED-1911-CANCER-BY-FILTRATE": {
    "nothing happens, since tumours are made of the body's own cells and so can never be passed on to another":
        "the birds stay well, since tumours are made of the body's own cells and so stay with the one body",
},
"MED-1940-CLOVER-BLOOD-THINNER": {
    "nothing of medical use, since a poison that causes bleeding is only ever a danger to farm animals":
        "only a farm hazard, since a poison that causes bleeding is only ever a danger to farm animals",
},
"MED-1937-BLOCK-ALLERGIC-AGENT": {
    "nothing can be done, since the reaction belongs to the nature of the patient":
        "it is hopeless, since the reaction belongs to the nature of the patient",
},
"MED-1903-HEART-CURRENT-RECORD": {
    "the currents are too weak ever to be detected outside the chest, and so are of no use whatever to the physician at the bedside":
        "the currents are too weak ever to be detected outside the chest, and so are useless to the physician at the bedside",
},
"MED-1954-TWIN-KIDNEY-GRAFT": {
    "between identical twins, whose bodies are so alike that the graft is not treated as foreign":
        "between identical twins, whose bodies are so alike that the graft is accepted as their own",
},
"MED-1941-ONE-FACTOR-ONE-FERMENT": {
    "hereditary factors control only the visible form of the body, such as colour and shape, and not its chemistry":
        "hereditary factors control only the visible form of the body, such as colour and shape, leaving its chemistry alone",
},
"MED-1943-RANDOM-RESISTANCE": {
    "treat the bacteria with heat before the virus; if resistance appears, the virus did not cause it, and the change must have some other cause":
        "treat the bacteria with heat before the virus; if resistance appears, the heat rather than the virus caused it, and the change has some other cause",
    "the question cannot be decided, since bacteria have no heredity like that of higher creatures":
        "the question is undecidable, since bacteria lack a heredity like that of higher creatures",
},
"MED-1935-CRYSTALLINE-VIRUS": {
    "a poison made by the leaf itself, which spreads like a ferment but is not alive":
        "a poison manufactured within leaves, propagating like ferments though lifeless",
    "a living fluid, which cannot be concentrated or purified without losing its power":
        "a living fluid, which loses its power whenever it is concentrated or purified",
},
"MED-1945-FLUORIDE-TEETH": {
    "nothing useful, since the mottling is a disease that should be removed from the water":
        "only harm, since the mottling is a disease that should be removed from the water",
},
"MED-1903-RAYS-SHRINK-TUMOURS": {
    "none, since any ray that burns the skin must be avoided entirely in medicine, whatever its other powers":
        "it is useless, since any ray that burns the skin must be avoided entirely in medicine, whatever its other powers",
    "they might kill all germs in the body, curing infections of every kind":
        "they might exterminate bacteria everywhere, eliminating infectious disorders",
},
"MED-1942-CURARE-RELAXATION": {
    "none, since any poison that stops breathing is far too dangerous for surgery":
        "it is useless, since any poison that stops breathing is far too dangerous for surgery",
    "it could be used instead of anaesthesia entirely, since paralysed patients feel nothing at all":
        "it could entirely supplant anaesthesia, paralysed patients being insensible to suffering",
},
"MED-1947-SHOCK-RESTARTS-HEART": {
    "nothing can be done, since such a disorder in man is always fatal":
        "it is hopeless, since such a disorder in man is always fatal",
},
"MED-1953-DREAMING-SLEEP": {
    "sleep deepens smoothly through the night with no change at all in the eyes, which stay still under the lids":
        "sleep deepens smoothly through the night with the eyes unchanged throughout, staying still under the lids",
},
"MED-1926-PREDATOR-PREY-CYCLES": {
    "the hunters and their prey drive each other's numbers up and down in cycles even with no change outside":
        "the hunters and their prey drive each other's numbers up and down in cycles even when all outside is steady",
},
"MED-1935-FIRST-SEEN-PARENT": {
    "the young merely follow warmth and would follow any warm object, living or not":
        "the young merely follow warmth and would follow any warm object, living or lifeless",
},
"MED-1925-UPRIGHT-APE-FOSSIL": {
    "creatures that walked upright but had brains no larger than those of apes":
        "creatures that walked upright but had brains only as large as those of apes",
    "no forebears at all, since man must have arisen first in Asia or in Europe":
        "only unrelated apes, since man must have arisen first in Asia or in Europe",
},
"MED-1918-STRETCHED-HEART-BEATS-HARDER": {
    "it cannot match its output at all without its nerves, the extra blood pooling in the veins until the heart fails":
        "it fails to match its output at all without nerves, the extra blood pooling in the veins until the heart fails",
},
"MED-1952-VIRUS-CARRIES-GENES-BETWEEN-GERMS": {
    "contact between the germs through the filter, which is not tight enough to stop the germs touching each other":
        "contact between the germs through the filter, which is too loose to stop the germs touching each other",
},
"MED-1954-CARRIERS-RESIST-MALARIA": {
    "the gene is caused by the malaria itself, the parasite changing the blood of each person it infects, so that it is not inherited at all":
        "the gene is caused by the malaria itself, the parasite changing the blood of each person it infects, so that it is acquired rather than inherited",
},
"MED-1904-CARBONIC-ACID-LOOSENS-OXYGEN": {
    "leave it unchanged, since carbonic acid and oxygen are held at separate places that never act on each other":
        "leave it unchanged, since carbonic acid and oxygen are held at separate places that stay independent",
},
"MED-1955-MUTATIONS-MAPPED-WITHIN-A-GENE": {
    "they never give normal phages at all, since every mutation in one gene lies at the same single point, which no exchange of parts can divide":
        "they always fail to give normal phages, since every mutation in one gene lies at the same single point, which every exchange of parts leaves whole",
},
"MED-1934-CLAMPED-KIDNEY-RAISES-PRESSURE": {
    "the blood pressure stays as it was, since high pressure is always the cause and never the result of kidney disease":
        "the blood pressure stays as it was, since high pressure is always the cause rather than the result of kidney disease",
},
"MED-1947-SALT-IN-BRAIN-STOPS-URINE": {
    "it is checked within minutes, as if the hormone had been let out, though the kidneys get no more salt":
        "it is checked within minutes, as if the hormone had been let out, though the kidneys get the same salt",
},
"MED-1949-BRAIN-STEM-WAKES-THE-CORTEX": {
    "the cortex at once shows the small fast waves of waking, just as when the cat is roused, though no message comes from its senses":
        "the cortex at once shows the small fast waves of waking, just as when the cat is roused, though its senses stay silent",
    "nothing changes in the cortex, since only the messages, arriving along the main paths from the senses, can rouse it from sleep":
        "the cortex stays as it was, since only the messages, arriving along the main paths from the senses, can rouse it",
},
"MED-1930-PITUITARY-LOSS-EASES-DIABETES": {
    "its diabetes is just as with the pancreas removed alone, the pituitary having nothing to do with sugar":
        "its diabetes is just as with the pancreas removed alone, the pituitary being unconnected with sugar",
},
"MED-1948-VITAMIN-BLOCKER-CHECKS-LEUKAEMIA": {
    "cure the leukaemia for good in most of them, since leukaemic cells cannot live even a single day without folic acid":
        "cure the leukaemia for good in most of them, since leukaemic cells die within a single day without folic acid",
},
"MED-1923-WORKING-MUSCLE-FREES-MORE-ENERGY": {
    "they are less, since a muscle that is allowed to shorten does not work as hard as one held fast":
        "they are less, since a muscle that is allowed to shorten works less hard than one held fast",
},
"MED-1933-GLAND-EXTRACT-FILLS-THE-CROP": {
    "their crops swell and begin to form the curd, as in birds rearing a brood, though no eggs or chicks are present":
        "their crops swell and begin to form the curd, as in birds rearing a brood, though eggs and chicks are absent",
    "nothing happens to the crop, since crop milk can be called forth only by the sight and warmth of eggs and young":
        "the crop stays as it was, since crop milk can be called forth only by the sight and warmth of eggs and young",
},
"MED-1899-SALT-STARTS-THE-EGG": {
    "many start to cleave and some grow into swimming larvae, though no sperm ever reached them":
        "many start to cleave and some grow into swimming larvae, though they were held well away from any male",
},
"MED-1932-ORNITHINE-CYCLE-UREA": {
    "the amino acid is itself broken down into urea, and nothing more than that is involved":
        "the amino acid is itself broken down into urea, and that is the whole of it",
},
"MED-1949-POLIO-IN-FLASK-CELLS": {
    "it cannot be grown at all, for it lives only in the nerves of the living body":
        "it is impossible, for it lives only in the nerves of the living body",
},
"MED-1960-DAILY-PILL-STOPS-OVULATION": {
    "give by mouth each day something that acts as in pregnancy, so that no egg ripens":
        "give by mouth each day something that acts as in pregnancy, so that the eggs stay unripe",
},
"MED-1934-SAME-FOOD-ONE-SURVIVES": {
    "one kind always drives the other out in the end, since both cannot live on one food alone":
        "one kind always drives the other out in the end, since two kinds are unable to share one food alone",
},
"MED-1946-MUSTARD-SHRINKS-LYMPH": {
    "none at all, since anything that harms the marrow must shorten life":
        "only harm, since anything that harms the marrow must shorten life",
},
"MED-1936-ONE-RESPONSE-TO-ALL-HARMS": {
    "each harm gives its own changes, and no change at all is shared among the different kinds of harm":
        "each harm gives its own changes, and every change is peculiar to one kind of harm alone",
    "every harm makes the adrenals shrink away, and the rats then soon die of the harm":
        "every injury shrinks adrenals completely, and animals subsequently perish rapidly",
},
"MED-1946-BACTERIA-MIX-HEREDITY": {
    "nothing new arises, since bacteria never mix their heredity in any way, being too simple":
        "only the two old kinds remain, since bacteria keep their heredity apart, being too simple",
},
"MED-1957-NO-NEW-MEMORIES": {
    "the patient can no longer form lasting new memories, though old ones remain":
        "the patient loses the power to form lasting new memories, though old ones remain",
    "nothing can be noticed, since those parts of the brain have no known use":
        "the patient seems unchanged, since those parts of the brain have an unknown use",
},
"MED-1959-SLANTED-EDGE-CELLS": {
    "the whole field lit evenly, with no edges or shapes in it at all":
        "the whole field lit evenly, a blank field free of edges or shapes",
    "the faces of other animals of their kind, and no other shapes":
        "the faces of other animals of their kind, and those shapes alone",
},
"MED-1953-BEFORE-BIRTH-TOLERANCE": {
    "nothing is changed, and grafts fall away just as they do in others":
        "the mice are unchanged, and grafts fall away just as they do in others",
},
"MED-1952-COOLED-BODY-HEART-SURGERY": {
    "work only on the outside of the heart, which never needs it stopped":
        "work only on the outside of the heart, which spares the need to have it stopped",
},
"MED-1960-CHEST-PRESSING-REVIVAL": {
    "nothing can be done unless the chest is opened at once and the heart squeezed by hand":
        "the only hope is to open the chest at once and squeeze the heart by hand with the fingers",
},
"MED-1953-SHORT-STIFF-WHEAT": {
    "give much less manure, so that the wheat stays short and so never falls over flat in the field":
        "give much less manure, so that the wheat stays short and so stands upright in the field",
    "breed taller kinds, whose longer stems bear more grain on each of the plants":
        "breed taller varieties, whose lengthened stems support abundant grain harvests",
},
"MED-1922-BREEDING-FOOD-FACTOR": {
    "rats kept in cages will never breed, whatever they are fed":
        "rats kept in cages will always stay barren, whatever they are fed",
},
"MED-1884-COCA-NUMBS-EYE": {
    "none, since any drug that numbs the tongue must also harm the delicate tissues of the eye":
        "it is useless, since any drug that numbs the tongue must also harm the delicate tissues of the eye",
},
"MED-1885-WEAKENED-NERVE-VACCINE": {
    "nothing can be done, since the disease is certain to follow every bite":
        "it is hopeless, since the disease is certain to follow every bite",
},
"MED-1888-SEPARATE-NERVE-CELLS": {
    "each nerve cell is a separate unit, its branches touching others but not joined":
        "each nerve cell is a separate unit, its branches touching others but unjoined",
    "each nerve fibre runs unbroken from the brain to its muscle, with no cells between":
        "each nerve fibre runs unbroken from the brain to its muscle, free of cells between",
},
"MED-1897-JUICE-WITHOUT-CELLS": {
    "nothing at all, since fermentation always needs the life of the yeast cell":
        "the sugar stays as it is, since fermentation always needs the life of the yeast cell",
},
"MED-1929-TUBE-UP-ARM-VEIN": {
    "it cannot be done, for any touch inside a man's heart must stop it":
        "it is impossible, for any touch inside a man's heart must stop it",
},
"MED-1952-CAGED-BALL-VALVE": {
    "nothing can be done, since the heart cannot be touched while it beats":
        "it is hopeless, since the heart is untouchable while it beats",
},
"MED-1955-DARK-MOTHS-SOOTY-TREES": {
    "the smoke poisons the pale moths, but not the black ones, whatever birds may do":
        "the smoke poisons the pale moths, but spares the black ones, whatever birds may do",
},
"MED-1941-MOTHERS-MEASLES-HARMS-CHILD": {
    "no, the mother's body shields the child completely and always from every infection that she catches":
        "it is impossible, the mother's body shields the child completely and always from every infection that she catches",
    "only grave fevers, such as typhoid, can harm the child, and a mild rash does not":
        "only grave fevers, such as typhoid, can harm the child, and a mild rash is harmless",
},
"MED-1961-SAFE-DRUG-HARMS-UNBORN": {
    "no: any drug harmless to the mother must be harmless to the child as well":
        "impossible: any drug harmless to the mother must be harmless to the child as well",
    "no: the child takes nothing from the mother's blood but plain food and the air it needs":
        "impossible: the child takes only plain food and the air it needs from the mother's blood",
},
"MED-1933-STARCHY-GRUEL-SWELLING": {
    "the strong heat of the sun on young children no longer carried by their mothers":
        "the strong heat of the sun on young children newly set down by their mothers",
},
"MED-1937-CROCUS-POISON-DOUBLES": {
    "it cannot be done, since doubling happens only by chance in nature":
        "it is impossible, since doubling happens only by chance in nature",
},
"MED-1953-LOW-FOOD-SUBSTANCE-DIET": {
    "feed from early infancy a diet very low in the substance that cannot be broken down":
        "feed from early infancy a diet very low in the substance that the body is unable to handle",
    "nothing can be done, for any inborn disorder runs its course whatever the diet":
        "it is hopeless, for any inborn disorder runs its course whatever the diet",
},
"MED-1928-DEAD-GERMS-PASS-TRAIT": {
    "the mice live, since the dead germs can do nothing and the living ones are harmless":
        "the mice live, since the dead germs are inert and the living ones are harmless",
    "the mice die, but only of the poison released by the dead germs, and no living deadly germs arise":
        "the mice die, but only of the poison released by the dead germs, and the living germs stay harmless",
},
"MED-1916-LIVER-ANTI-CLOTTING": {
    "only substances that speed clotting, such as lime salts, since the body has no need to hinder it":
        "only substances that speed clotting, such as lime salts, since the body has little need to hinder it",
},
"MED-1883-BODY-CHANGES-NOT-PASSED-ON": {
    "only changes arising in the germ cells, set apart early from the body, pass to offspring; what the body gains or loses in its life does not":
        "only changes arising in the germ cells, set apart early from the body, pass to offspring; what the body gains or loses in its life dies with it",
    "the effects of use and disuse on the body pass to offspring, while injuries do not, since only habits act on the body for long enough":
        "the effects of use and disuse on the body pass to offspring, while injuries die out, since only habits act on the body for long enough",
    "the character of the offspring is decided by the health of the mother during pregnancy, and the germ cells play no part in it at all":
        "the character of the offspring is decided by the health of the mother during pregnancy, and the germ cells are idle in it",
},
"MED-1897-SOMETHING-IN-THE-BRAN": {
    "it kills the germ of the illness in the bowel, which has not been found because it lives only in fowls":
        "it kills the germ of the illness in the bowel, which has escaped notice because it lives only in fowls",
    "it does nothing of itself, the fowls recovering because the husk makes them eat a larger amount of rice":
        "it is inherently inactive, the fowls recovering because husks stimulate greater consumption of rice",
},
"MED-1902-FACTORS-RIDE-THE-THREADS": {
    "in no one part of the cell, the factors being only a way of counting the results of crossing plants":
        "throughout cellular material uniformly, the factors representing bookkeeping for hybridisation outcomes",
},
"MED-1908-PALSY-BY-FILTERED-AGENT": {
    "a large germ of the bowel, which has not been seen because it dies soon after the patient dies":
        "a large germ of the bowel, which has escaped notice because it dies soon after the patient dies",
},
"MED-1903-SELECTION-FAILS-IN-PURE-LINES": {
    "nothing lasting, since heavy and light beans of one line give offspring of the same average weight":
        "a passing effect only, since heavy and light beans of one line give offspring of the same average weight",
},
"MED-1905-PALE-CORKSCREW-GERM": {
    "no germ at all, the disease being a poisoning of the blood passed on by contact":
        "solely a blood poison, the disease being contagious toxaemia transmitted through contact",
},
"MED-1886-ROOT-SWELLINGS-TAKE-NITROGEN": {
    "from the deeper sand, since their long roots reach the traces of nitrogen salts that wheat roots cannot reach":
        "from the deeper sand, since their long roots reach the traces of nitrogen salts beyond the reach of wheat roots",
},
"MED-1890-SOIL-GERMS-MAKE-NITRATE": {
    "living germs of the soil that draw their energy from this very change and need no food of the usual kind":
        "living germs of the soil that draw their energy from this very change and can forgo the usual food",
},
"MED-1894-GLAND-EXTRACT-RAISES-PRESSURE": {
    "it does nothing to the pressure, since the glands act only on the colour of the skin of the body":
        "it leaves the pressure as it was, since the glands act only on the colour of the skin of the body",
},
"MED-1952-CALM-WITHOUT-SLEEP": {
    "it cures their madness at once and for good after a single dose, so that no more is needed":
        "it cures their madness at once and for good after a single dose, so that one dose suffices",
},
"MED-1884-GERM-STAYS-POISON-SPREADS": {
    "it does no harm itself, the heart and nerves being damaged by the fever that goes with the disease":
        "it is harmless itself, the heart and nerves being damaged by the fever that goes with the disease",
},
"MED-1891-HALF-EGG-MAKES-WHOLE-LARVA": {
    "nothing at all, since a cell parted from its partner dies at once and can grow no further in any sea water":
        "it dies, since a cell parted from its partner dies at once and stops growing in any sea water",
},
"MED-1907-ACID-OF-TIRED-MUSCLE": {
    "the same small amount in every case, since lactic acid forms only after death and never at all in working muscle":
        "the same small amount in every case, since lactic acid forms only after death and is absent in working muscle",
},
"MED-1926-FUNGUS-MAKES-RICE-GROW-TALL": {
    "nothing at all, since the disease is caused only by the living fungus feeding on the seedling, not by any substance":
        "the seedlings are unaffected, since the disease is caused only by the living fungus feeding on the seedling, rather than by a toxin",
},
"MED-1934-FRUIT-GIVES-OFF-RIPENING-GAS": {
    "nothing at all, the green fruit near ripe apples ripening only because it was picked at a later date":
        "it is coincidence, the green fruit near ripe apples ripening only because it was picked at a later date",
},
"MED-1957-COLUMNS-IN-THE-CORTEX": {
    "in no order at all: each cell met going straight down answers a different spot and kind of feeling, chosen at random through the depth":
        "in random order: each cell met going straight down answers a different spot and kind of feeling, chosen at random through the depth",
    "in one single layer at the surface: below the surface no cell answers touch at all, the depth holding only cells that feed the surface":
        "in one single layer at the surface: below the surface every cell is deaf to touch, the depth holding only cells that feed the surface",
},
"PHY-1906-EARTH-CORE": {
    "the earth is a thin solid shell over a wholly molten interior, which no earthquake waves can pass through":
        "the earth is a thin solid shell over a wholly molten interior, which stops every earthquake wave",
},
"PHY-1913-ATOMIC-NUMBER": {
    "their frequencies fall into the same groups as the chemical families, but in no regular numerical order":
        "their frequencies fall into the same groups as the chemical families, but in an irregular numerical order",
},
"PHY-1919-NITROGEN-TRANSMUTED": {
    "the nitrogen atoms are set glowing by the collisions but give out no new particles of any kind":
        "the nitrogen atoms are set glowing by the collisions but give out only light and zero new particles",
},
"PHY-1919-WHOLE-NUMBER-MASSES": {
    "the weights depend on the speed of the atoms in the instrument, so no simple rule can be found for them":
        "the weights depend on the speed of the atoms in the instrument, so they follow an irregular pattern",
},
"PHY-1922-SPACE-QUANTIZATION": {
    "the beam would pass straight through unchanged, as neutral atoms feel no force from a magnet":
        "the beam would pass straight through unchanged, as neutral atoms are immune to a magnet's force",
},
"PHY-1925-EXCLUSION": {
    "no two electrons in an atom can occupy exactly the same state, so each orbit can hold only a fixed number":
        "each state in an atom holds at most one electron, so each orbit can hold only a fixed number",
    "the shells are filled by the history of the atom's formation in the stars, and follow no law of nature":
        "the shells are filled by the history of the atom's formation in the stars, and follow mere accident",
},
"PHY-1927-UNCERTAINTY": {
    "the place and the motion of an electron cannot both be known exactly at once; the sharper the one, the vaguer the other":
        "the place and the motion of an electron are known together only within limits; the sharper the one, the vaguer the other",
    "both can be known exactly, if light of a long enough wavelength is used, so as not to disturb the electron":
        "both can be known exactly, if light of a long enough wavelength is used, so as to leave the electron undisturbed",
    "the electron has no definite place at all but always has an exactly definite motion, which can be measured":
        "the electron lacks any definite place but always has an exactly definite motion, which can be measured",
},
"PHY-1928-SHIFTED-SCATTERED-LIGHT": {
    "light of lower colour only, by an amount that depends on the temperature of the liquid and not at all on its kind":
        "light of lower colour only, by an amount that depends on the temperature of the liquid and is the same for every kind",
    "a continuous band of all colours, since the molecules move with every possible speed in the liquid":
        "continuous spectral bands comprising every colour, since molecules possess innumerable velocities",
},
"PHY-1930-UNSEEN-PARTICLE": {
    "energy is conserved only on the average and not in each single event, so the law fails within the atom":
        "energy is conserved only on the average rather than in each single event, so the law fails within the atom",
    "the electrons lose varying amounts of energy as they collide with the other electrons on the way out":
        "the electrons forfeit varying energies through collisions with neighbouring electrons during emission",
},
"PHY-1938-FRICTIONLESS-HELIUM": {
    "it flows through the finest cracks with no viscosity at all, as if without any friction":
        "it flows through the finest cracks with zero viscosity, as if without any friction",
    "it sets into a glassy solid under its own vapour pressure, so that it no longer flows at all through any opening":
        "it sets into a glassy solid under its own vapour pressure, so that it stops flowing through any opening",
},
"PHY-1931-STAR-COLLAPSE-LIMIT": {
    "beyond a definite mass, a little above the sun's, the pressure cannot hold the star up and it must collapse":
        "beyond a definite mass, a little above the sun's, the pressure fails to hold the star up and it must collapse",
},
"PHY-1932-STATIC-FROM-STARS": {
    "it comes from beyond the solar system, from the Milky Way, since it repeats with the stars and not with the sun":
        "it comes from beyond the solar system, from the Milky Way, since it repeats with the stars rather than the sun",
},
"PHY-1907-VIBRATIONS-FREEZE": {
    "the vibrations of atoms in a solid take up heat only in steps, which the cold cannot supply":
        "the vibrations of atoms in a solid take up heat only in steps, which the cold is too feeble to supply",
},
"PHY-1927-ELECTRONS-IN-METALS": {
    "because no two can share a state, they fill levels up to a high energy, and only the few at the top can take up heat":
        "because each state holds one at most, they fill levels up to a high energy, and only the few at the top can take up heat",
    "the electrons give up any heat they gain at once to the atoms, so that they hold none of their own":
        "the electrons give up any heat they gain at once to the atoms, so that they keep zero heat of their own",
},
"PHY-1948-LEFTOVER-GLOW": {
    "nothing at all, since expansion would long ago have carried away every trace of the beginning":
        "a perfectly dark sky, since expansion would long ago have carried away every trace of the beginning",
},
"PHY-1955-NEGATIVE-PROTON": {
    "the proton has no partner, since it is the only stable positive particle and needs no twin":
        "the proton stands alone, since it is the only stable positive particle and needs a twin even less",
},
"PHY-1907-ROCK-CLOCK": {
    "the amount of helium gives the depth at which the rock formed, not its age":
        "the amount of helium gives the depth at which the rock formed, rather than its age",
},
"PHY-1958-RADIATION-BELTS": {
    "no radiation at all, since the earth's magnetism turns all the charged particles away well before they arrive":
        "a radiation-free sky, since the earth's magnetism turns all the charged particles away well before they arrive",
},
"PHY-1933-INVISIBLE-MASS": {
    "the clusters hold much unseen matter that does not shine but adds its pull":
        "the clusters hold much unseen matter that stays dark but adds its pull",
    "the spectral shifts of nebulae do not truly measure their speeds at all":
        "the spectral shifts of nebulae are false measures of their speeds",
},
"PHY-1947-TWO-MESONS": {
    "the predicted force-carrying particle does not exist, and the theory of the strong force must be abandoned":
        "the predicted force-carrying particle is a fiction, and the theory of the strong force must be abandoned",
},
"PHY-1907-FALLING-CHEST-NO-WEIGHT": {
    "gravity cannot be told apart from steady acceleration, so a beam of light must be bent as it passes a heavy body":
        "gravity is indistinguishable from steady acceleration, so a beam of light must be bent as it passes a heavy body",
    "gravity acts only on matter and never on light, so a beam passing a heavy body always runs in a perfectly straight line":
        "gravity acts only on matter and leaves light alone, so a beam passing a heavy body always runs in a perfectly straight line",
},
"PHY-1916-RIPPLES-OF-CURVED-SPACE": {
    "their pull changes at once everywhere in space, so that no waves of any kind can ever leave such masses":
        "their pull changes at once everywhere in space, so that such masses are unable to send out waves of any kind",
},
"PHY-1918-SAMENESS-GIVES-CONSERVATION": {
    "nothing connects them, since conservation of energy is a separate fact of experience that no property of the laws can ever explain":
        "they are unconnected, since conservation of energy is a separate fact of experience beyond explanation by any property of the laws",
},
"PHY-1959-SHIFT-WITHOUT-A-FIELD": {
    "they shift, since the potential outside the coil alters the waves even though the electrons meet no field at all":
        "they shift, since the potential outside the coil alters the waves even though the electrons travel through field-free space",
    "they stay quite still, since electrons that never meet a magnetic field cannot be affected by the coil at all":
        "they stay quite still, since electrons kept away from every magnetic field are untouched by the coil",
},
"PHY-1961-RING-HOLDS-HALF-STEPS": {
    "the flux takes any value at all, smoothly, since the flux held in a ring of metal can never come in fixed steps":
        "the flux takes any value at all, smoothly, since the flux held in a ring of metal always varies continuously",
    "the flux is always nothing at all, since a superconducting ring can never hold any magnetic flux within its hole":
        "the flux is always zero, since a superconducting ring expels every trace of magnetic flux from its hole",
},
"PHY-1963-STRIPES-MIRRORED-AT-RIDGE": {
    "stripes caused by bands of iron ore dropped by melting ice far out at sea, the pattern having nothing to do with the ridge itself":
        "stripes caused by bands of iron ore dropped by melting ice far out at sea, the pattern being unrelated to the ridge itself",
},
"PHY-1899-LONG-WAVES-BREAK-THE-FORMULA": {
    "at long wavelengths no energy at all is given off by the body, however hot it may be made to be":
        "at long wavelengths the body gives off zero energy, however hot it may be made to be",
},
"PHY-1926-CENTRE-WILL-NOT-SHAKE": {
    "liquid metal, which carries pressure waves but no shaking waves, the earth as a whole still being stiff":
        "liquid metal, which carries pressure waves but stops shaking waves, the earth as a whole still being stiff",
},
"PHY-1921-SLOW-ELECTRONS-PASS-ARGON": {
    "every slow electron is held fast by the first argon atom it meets, so that they cannot pass even a thin layer of the gas":
        "every slow electron is held fast by the first argon atom it meets, so that even a thin layer of the gas stops them all",
},
"PHY-1942-WAVES-ALONG-MAGNETIC-LINES": {
    "the field must leak out of the gas within a few moments, since a magnetic field can never stay for long inside any matter that conducts and moves":
        "the field must leak out of the gas within a few moments, since a magnetic field always escapes quickly from any matter that conducts and moves",
},
"PHY-1925-RAY-AND-ELECTRON-COUNTED-TOGETHER": {
    "the two counters fire together no more often than chance, since energy is kept only on the average over many scatterings and not in each one":
        "the two counters fire together only as often as chance, since energy is kept only on the average over many scatterings rather than in each one",
    "the ray counter never fires at all, since a scattered ray spreads as a wave in all directions and is too weak anywhere":
        "the ray counter stays silent, since a scattered ray spreads as a wave in all directions and is too weak anywhere",
},
"PHY-1932-HEAT-PEAK-IN-COLD-HELIUM": {
    "it climbs to a sharp peak at the point and drops abruptly above it, with no heat taken in at one fixed temperature":
        "it climbs to a sharp peak at the point and drops abruptly above it, the heat taken in over a range of temperature",
},
"PHY-1960-CURRENT-WAITS-FOR-THE-GAP": {
    "it flows with no voltage at all, since the lead film carries current without any resistance":
        "it flows at zero voltage, since the lead film carries current without any resistance",
},
"PHY-1950-SIGNAL-RETURNS-AFTER-SECOND-BURST": {
    "no signal ever returns, since nuclei that have drifted out of step in an uneven field can never come back into step with one another":
        "the signal stays lost, since nuclei that have drifted out of step in an uneven field are beyond bringing back into step with one another",
},
"PHY-1956-PROTON-HAS-A-SIZE": {
    "none at all beyond a small angle, since such fast electrons pass straight through the proton":
        "zero beyond a small angle, since such fast electrons pass straight through the proton",
},
"PHY-1911-ELECTRON-CLOUD-LIMITS-CURRENT": {
    "not at all, since the current is fixed by the wire alone once it is hot enough":
        "it is unaffected, since the current is fixed by the wire alone once it is hot enough",
},
"PHY-1964-MISSING-TENTH-PARTICLE": {
    "no further member at all, since the row of masses ends with the pair at 1530 and the pattern is a coincidence of a few numbers":
        "the multiplet is complete, since the mass sequence terminates with the 1530 pair and the pattern represents numerical coincidence",
},
"PHY-1968-CLOCKLIKE-RADIO-PULSES": {
    "a tiny dense star no bigger than a city, turning once for each pulse and sweeping a beam past us":
        "a tiny dense star about the size of a city, turning once for each pulse and sweeping a beam past us",
},
"PHY-1880-SQUEEZED-CRYSTAL-CHARGE": {
    "nothing at all, since only a change of heat can make a crystal electric in any way":
        "it stays neutral, since only a change of heat can make a crystal electric in any way",
    "the crystal becomes a magnet, its poles at the two squeezed faces":
        "the crystal becomes magnetised, developing poles at compressed faces",
},
"PHY-1887-NO-DRIFT-THROUGH-ETHER": {
    "no shift of the fringes at all, whatever the direction or season":
        "fringes that stay fixed in place, whatever the direction or season",
},
"PHY-1887-SPARK-MADE-WAVES": {
    "no: such waves can be made only by hot bodies, just as the light of a flame or of the sun itself is made":
        "impossible: such waves can be made only by hot bodies, just as the light of a flame or of the sun itself is made",
    "yes, but only waves so long that they stretch for many miles and could never be detected":
        "yes, but only waves so long that they stretch for many miles and lie beyond detection",
    "no: electric force acts at once at a distance, and does not travel in waves at all":
        "impossible: electric force acts at once at a distance, and travels in zero time",
},
"PHY-1895-PENETRATING-RAYS": {
    "unseen rays passing through paper, wood and flesh, not bone, that blacken plates":
        "unseen rays passing through paper, wood and flesh, stopped by bone, that blacken plates",
    "nothing but heat, since the glass is warmed by the rays that strike it from the pole":
        "only heat, since the glass is warmed by the rays that strike it from the pole",
    "a gas boiled from the glass, which escapes slowly through the walls of the tube":
        "vapour liberated from glass, which gradually penetrates surrounding tubing walls",
},
"PHY-1896-MAGNET-SPLITS-LINES": {
    "nothing, for light is a wave of the ether that no magnet can touch":
        "unchanged lines, for light is a wave of the ether beyond a magnet's touch",
},
"PHY-1930-SMALL-PLANET-BEYOND": {
    "nothing at all, since the known planets reach to the very edge of the sun's family":
        "only empty sky, since the known planets reach to the very edge of the sun's family",
},
"PHY-1908-LAST-GAS-LIQUEFIED": {
    "no, it is a truly permanent gas, which stays a gas at any cold whatever":
        "impossible, it is a truly permanent gas, which stays a gas at any cold whatever",
    "no, for it would turn straight into a solid without passing through a liquid":
        "impossible, for it would turn straight into a solid without passing through a liquid",
},
"PHY-1909-ONE-SMALLEST-CHARGE": {
    "any amount at all, since the charge on a drop, like a fluid, need be no whole multiple":
        "any amount at all, since the charge on a drop, like a fluid, may be any fraction",
},
"PHY-1913-FIELD-SPLITS-LINES": {
    "nothing, for an electric field cannot reach the charges inside an atom":
        "unchanged lines, for an electric field is unable to reach the charges inside an atom",
},
"PHY-1915-SMALL-DENSE-HOT-STAR": {
    "a planet shining by light reflected from its bright companion, and no star at all":
        "a planet shining by light reflected from its bright companion, rather than a star",
},
"PHY-1919-STARLIGHT-BENDS-AT-SUN": {
    "the stars stand exactly where they do at night, for light has no weight":
        "the stars stand exactly where they do at night, for light is weightless",
},
"PHY-1929-FLIPPING-EARTH-FIELD": {
    "the earth's field has never changed, and the readings are simply errors":
        "the earth's field has always stayed the same, and the readings are simply errors",
},
"PHY-1960-RISING-CARBONIC-ACID": {
    "no change at all, since the sea takes up all that is added each year":
        "a steady level, since the sea takes up all that is added each year",
    "wild changes from day to day, with no steady trend over the years":
        "wild changes from day to day, lacking a steady trend over the years",
},
"PHY-1930-DIMMING-DUST-IN-SPACE": {
    "space is not clear: fine dust dims distant stars, so they seem farther than they are":
        "space is hazy: fine dust dims distant stars, so they seem farther than they are",
},
"PHY-1936-SOLID-INNER-CORE": {
    "the core is not liquid at all, but uniform solid rock throughout":
        "the core is wholly solid, being uniform rock throughout",
},
"PHY-1939-HEAVY-STAR-COLLAPSE": {
    "it goes on shrinking without end, until no light at all can escape from it":
        "it goes on shrinking without end, until even light is unable to escape from it",
},
"PHY-1900-LIGHT-PUSHES": {
    "no, the spinning of the vanes is due wholly to the gas, and light itself pushes nothing":
        "impossible, the spinning of the vanes is due wholly to the gas, and light itself exerts zero push",
    "yes, with a large force that drives the vanes, the gas playing no part at all":
        "yes, with a large force that drives the vanes, the gas being irrelevant",
    "no, light pulls slightly on what it strikes, as the vanes would show if the gas were gone":
        "it pulls instead slightly on what it strikes, as the vanes would show if the gas were gone",
},
"PHY-1917-LIGHT-TRIGGERS-LIGHT": {
    "light passing an excited atom always destroys it, so that it can give out no more light at all afterwards":
        "light passing an excited atom always destroys it, so that it stays dark for ever afterwards",
    "atoms may give out light only when struck by other atoms, never by light passing by":
        "atoms may give out light only when struck by other atoms, and light passing by is powerless",
},
"PHY-1927-WHOLE-GALAXY-TURNS": {
    "they all move about at random, like the molecules of a gas, with no common motion at all":
        "they all move about at random, like the molecules of a gas, lacking any common motion",
},
"PHY-1963-TINY-ERRORS-GROW": {
    "no: tiny errors in the first measures grow, so forecasts fail after a week or two":
        "only briefly: tiny errors in the first measures grow, so forecasts fail after a week or two",
    "no: weather follows no laws at all, being wholly a matter of mere chance from one day to the next":
        "impossible: weather is lawless, being wholly a matter of mere chance from one day to the next",
},
"PHY-1950-WEATHER-BY-MACHINE": {
    "it cannot be done, since the laws of the air will never be known":
        "it is impossible, since the laws of the air will stay unknown",
},
"PHY-1957-ELEMENTS-BUILT-IN-STARS": {
    "nowhere: the elements have always existed and never changed at all":
        "in the beginning only: the elements have always existed unchanged",
},
"PHY-1899-TWO-KINDS-OF-URANIUM-RAYS": {
    "the rays are not given off by the uranium at all, but by the air between the foils, which the salt makes glow":
        "the rays come from the air between the foils, which the salt makes glow, rather than from the uranium",
},
"PHY-1904-THIN-LAYER-AT-THE-WALL": {
    "the resistance comes from the air or water being warmed by the body, and has nothing to do with the friction of the fluid at all":
        "the resistance comes from the air or water being warmed by the body, and is unrelated to the friction of the fluid",
},
"PHY-1936-PENETRATING-MIDDLE-WEIGHT": {
    "ordinary electrons, which at such high energies no longer lose energy in the way the theory of radiation says they should":
        "ordinary electrons, which at such high energies cease to lose energy in just the way the theory of radiation says they should",
    "uncharged particles that knock electrons loose as they go, so that the tracks seen are not their own at all":
        "uncharged particles that knock electrons loose as they go, so that the tracks seen belong to those electrons",
},
"PHY-1884-ENERGY-ENTERS-FROM-OUTSIDE": {
    "along the inside of the wire only, carried by the current itself, the space around the wires playing no part except to store some energy":
        "along the inside of the wire only, carried by the current itself, the space around the wires serving only to store some energy",
    "through the ground between the battery and the lamp, the wires serving only to guide the energy and not to carry it along the way":
        "through the ground between the battery and the lamp, the wires serving only to guide the energy rather than carry it along the way",
},
"PHY-1900-THIRD-KIND-OF-RAYS": {
    "a third kind of ray, far more penetrating than the other two and not bent by a magnet":
        "a third kind of ray, far more penetrating than the other two and quite unbent by a magnet",
    "no ray at all, but a chemical vapour from the radium that darkens the plate lying behind it":
        "a chemical vapour rather than a ray, coming from the radium and darkening the plate lying behind it",
    "the easily stopped rays, which pass through lead when it has been warmed by the radium":
        "the easily stopped rays, which pass through lead when it has been warmed by the radium itself",
},
"PHY-1901-MASS-GROWS-WITH-SPEED": {
    "the measurement is faulty, since the fields cannot act on particles that move so fast":
        "the measurement is faulty, since the fields are unable to act on particles that move so fast",
},
"PHY-1905-WIND-DRIFT-TURNED-ASIDE": {
    "the deep keels of the floes catch a steady current far below that flows at an angle to the wind, which the earth's turning plays no part in":
        "the deep keels of the floes catch a steady current far below that flows at an angle to the wind, quite apart from the earth's turning",
},
"PHY-1962-X-RAYS-FROM-BEYOND": {
    "a star quite like the sun, whose X-rays reach us because Scorpius has no dust":
        "a star quite like the sun, whose X-rays reach us because Scorpius is free of dust",
},
"PHY-1902-SPEED-SET-BY-COLOUR": {
    "the speed does not depend on the brightness at all; brighter light gives more particles, and only light of shorter wavelength gives faster ones":
        "the speed is independent of the brightness; brighter light gives more particles, and only light of shorter wavelength gives faster ones",
    "the speed grows with the time the light has been shining, the particles gathering energy slowly until they leave with a full charge":
        "the speed increases with illumination duration, the particles accumulating energy gradually until departing fully charged",
},
"PHY-1904-LINES-THAT-DO-NOT-MOVE": {
    "a thin gas spread through space between us and the star, which adds narrow lines that do not share the stars' motion":
        "a thin gas spread through space between us and the star, which adds narrow lines apart from the stars' motion",
    "a third star, too faint to see, which circles far from the pair and moves so slowly that its calcium lines seem not to move":
        "a third star, too faint to see, which circles far from the pair and moves so slowly that its calcium lines seem fixed",
},
"PHY-1914-SMEARED-BETA-SPEEDS": {
    "they come out with only a few fixed speeds, as the sharp lines show, and with no speeds at all in between them":
        "they come out with only a few fixed speeds, as the sharp lines show, and with empty gaps in between them",
},
"PHY-1902-AIR-STOPS-COOLING-ALOFT": {
    "the readings scatter at random above a few miles, since thermometers cannot work in air so thin and give no true reading there":
        "the readings scatter at random above a few miles, since thermometers fail in air so thin and give false readings up there",
},
"PHY-1895-WEAKER-AS-IT-WARMS": {
    "it stays exactly the same at every temperature, since weak magnetism belongs to the atoms and heat cannot touch it":
        "it stays exactly the same at every temperature, since weak magnetism belongs to the atoms and heat leaves it alone",
},
"PHY-1906-EACH-ELEMENT-ITS-OWN-RAYS": {
    "each metal sends out rays exactly like those that strike it, only weaker, the metal itself adding nothing at all of its own to them":
        "each metal sends out rays exactly like those that strike it, only weaker, the metal itself adding zero rays of its own to them",
    "each metal sends out rays whose hardness depends only on how hard the first rays were, not at all on the metal":
        "each metal sends out rays whose hardness depends only on how hard the first rays were, the metal being irrelevant",
    "each metal sends out only electric particles and no rays, the secondary radiation being only a stream of charge":
        "each metal sends out only electric particles in place of rays, the secondary radiation being only a stream of charge",
},
"PHY-1919-CRACKLING-IRON": {
    "a rustling of many small clicks, as the iron's magnetism changes in tiny sudden jumps, not smoothly":
        "a rustling of many small clicks, as the iron's magnetism changes in tiny sudden jumps",
    "perfect silence, since a slowly rising magnetism can make no sound at all in a telephone joined to the coil":
        "perfect silence, since a slowly rising magnetism is unable to make any sound in a telephone joined to the coil",
    "one loud click at the very start only, when the magnet first comes near, and nothing at all after that":
        "one loud click at the very start only, when the magnet first comes near, and silence after that",
},
"PHY-1948-EMPTY-GAP-PULLS-PLATES": {
    "nothing at all happens, since uncharged plates in empty space feel no force whatever but their own very feeble gravitation":
        "the plates stay quite still, since uncharged plates in empty space feel only the pull of their own very feeble gravitation",
},
"PHY-1962-CURRENT-THROUGH-THE-GAP": {
    "a steady current of pairs with no voltage at all, and with a steady voltage, a current alternating at a frequency fixed by it":
        "a steady current of pairs at zero voltage, and with a steady voltage, a current alternating at a frequency fixed by it",
    "no current at all, since pairs are far too large to leak through any barrier, only single electrons ever being able to pass through":
        "zero current, since pairs are far too large to leak through any barrier, only single electrons ever being able to pass through",
},
"PHY-1911-STAGGERED-EDDIES": {
    "in no order at all, since eddies behind a rod form and vanish at random and so cannot give the steady hum of a wire in the wind":
        "in random order, since eddies behind a rod form and vanish at random and so are unable to give the steady hum of a wire in the wind",
},
"PHY-1919-SPOT-POLES-FLIP": {
    "the signs become mixed at random in each half, since a new cycle has no memory of the last":
        "the signs become mixed at random in each half, since a new cycle is independent of the last",
    "the signs vanish, since the spots of a new cycle have no magnetism until it reaches its height":
        "the signs vanish, since the spots of a new cycle lack magnetism until it reaches its height",
},
"PHY-1920-ELECTRIC-TWIN-OF-IRON": {
    "exactly in step with the field and in strict proportion to it, as in glass, with no lag at all and no lasting charge left on the plates":
        "exactly in step with the field and in strict proportion to it, as in glass, with zero lag and the plates left wholly uncharged afterwards",
    "not at all, since a crystal that gives charge when squeezed cannot also take charge from a field without being squeezed":
        "it stays uncharged, since a crystal that gives charge when squeezed takes charge from a field only when squeezed",
    "only while the field is rising, losing all of its charge the instant the field stops rising, since salts cannot ever hold any charge":
        "only while the field is rising, losing all of its charge the instant the field stops rising, since salts are unable to hold any charge",
},
"PHY-1924-PRESSURE-SEESAW": {
    "no link at all between distant stations, since the weather of each region is wholly set by its own mountains and seas and cannot affect another":
        "distant stations stay unlinked, since the weather of each region is wholly set by its own mountains and seas and is unable to affect another",
},
"PHY-1964-PARTS-WITH-THIRD-CHARGES": {
    "the heavy particles are all truly elementary, the pattern being only a convenient way of listing them with no deeper cause":
        "the heavy particles are all truly elementary, the pattern being only a convenient way of listing them without a deeper cause",
},
"MED-1949-TOGETHER-ACTIVE-STRONGER": {
    "learning is stored in the blood, which carries it about the body":
        "learning is preserved chemically, circulating throughout the bloodstream",
},
"CHE-1953-OVERHEATED-GLASS-TURNS-WHITE": {
    "the same glass with a thin crust of silver on its surface, which turns it white and holds it together":
        "unchanged glass carrying superficial silver deposits, whitening its exterior and strengthening everything",
},
"INV-1946-PULSE-COUNTING-BULBS": {
    "employ many more human computers, each working on a small part of a table":
        "employ additional human computers, individually calculating separate tabulations",
},
"INV-1940-CRACKED-SILICON-GIVES-VOLTAGE": {
    "light knocking electrons right out of the silicon into the air at the crack, as it does from metals in a vacuum tube":
        "light expelling electrons completely outside the silicon into surrounding air at the crack, resembling emission within a vacuum tube",
},
"INV-1923-CANCELLING-THE-VALVE-FEEDBACK": {
    "it falls silent altogether, the cancelling signal wiping out the wanted signal along with the howl":
        "everything falls silent, the cancelling counterpart obliterating desired transmissions alongside howling",
},
"MED-1950-TRACING-CARBON-IN-LEAVES": {
    "grow plants in the dark and see which substances vanish from the leaves first":
        "cultivate plants in darkness and determine which substances disappear soonest",
},
"PHY-1927-FEWER-RAYS-AT-THE-EQUATOR": {
    "the radiation is stronger near the equator, since the sun is higher there and the radiation must come mostly from the sun itself":
        "the radiation strengthens approaching equatorial latitudes, since sunshine climbs higher there and the rays are predominantly solar",
},
"INV-1931-DISC-INTEGRATOR-MACHINE": {
    "use only one wheel-and-disc integrator at a time, writing down its result before the next turning":
        "employ solitary wheel-and-disc integrators successively, transcribing results before each turning",
},
"CHE-1912-SUGAR-PROTEIN-BROWNING": {
    "the drying of the food, in the heat, which leaves the food's own colour darker":
        "desiccation of foodstuffs, through heating, intensifying inherent pigmentation",
},
"CHE-1930-SAFE-COOLING-FLUID": {
    "among the hydrocarbons such as propane, which are cheap and easily handled, though they burn":
        "among hydrocarbons resembling propane, inexpensive and conveniently managed, although flammable",
},
"MED-1883-EATING-WANDERING-CELLS": {
    "they are dead cells, carried away from the wound as waste matter":
        "they are dying remnants, transported from injuries as discarded material",
},
"PHY-1885-HYDROGEN-LINE-FORMULA": {
    "the lines are tones of one string, the wavelengths falling as a plain series of halves":
        "lines represent harmonics, wavelengths diminishing through successive halvings",
},
"CHE-1956-METEORITE-LEAD-AGE": {
    "find the oldest rock on earth, in the deepest mines, and take its age from its uranium and lead":
        "locate the most ancient rocks on earth, in deepest mines, and calculate their antiquity from uranium and lead",
},
"MED-1912-ESSENTIAL-FOOD-FACTORS": {
    "the disease results from eating too much starch and too little protein, as happens with a diet of polished rice alone":
        "the disorder originates through excessive starch consumption alongside insufficient protein, characteristic of polished-rice diets",
},
"PHY-1947-FORKED-TRACKS-FROM-NOTHING": {
    "two ordinary particles passing by chance close to each other, the point of the V only seeming to be one common source of both":
        "coincidental passages of ordinary particles approaching closely, the junction merely appearing a common origin shared by both",
},
"PHY-1887-CONE-BEHIND-THE-BULLET": {
    "a round wave going out ahead of the bullet evenly in every direction, as from a bell":
        "spherical waves spreading forwards uniformly everywhere, resembling bell vibrations",
},
"INV-1911-ELECTRIC-STARTER": {
    "keep the engine running at all times, idling while the car stands":
        "maintain continuous running, idling whenever automobiles stand stationary",
},
"MED-1952-NERVE-SODIUM-INFLUX": {
    "it gives off a burst of heat that travels along the fibre and is the impulse itself":
        "it releases an explosive warmth travelling lengthwise and constituting the impulse itself",
},
"CHE-1952-IRON-BETWEEN-TWO-RINGS": {
    "the two rings are fused edge to edge into one flat sheet, with the iron attached at one corner":
        "both rings are fused edgewise into flattened sheets, with iron attached peripherally",
},
"MED-1941-VIRUS-CLUMPS-RED-CELLS": {
    "salts set free from the dying embryo, which clump red cells as strong brine does":
        "salts liberated from dying embryos, which agglutinate corpuscles as concentrated brine does",
},
"CHE-1886-FREEING-FLUORINE": {
    "pass a strong current through a water solution of a fluoride, in vessels of strong glass":
        "pass powerful currents through aqueous fluoride solutions, in vessels of toughened glass",
},
"PHY-1935-LOG-OF-SWING-SIZE": {
    "count the houses that fall, for this is the best sign of a quake's size":
        "count collapsed dwellings, considering destruction the surest measure of severity",
},
"CHE-1909-NITROGEN-FROM-AIR": {
    "collect much more of the ammonia that is given off when coal is heated to make coke and gas for the towns":
        "collect considerably more ammonia liberated whenever coal is carbonised producing coke and municipal gas",
},
"INV-1928-STRETCHED-WIRE-BEAMS": {
    "mix more lime into the concrete, so that it bends a little before it begins to crack":
        "incorporate additional lime throughout the concrete, permitting slight bending before cracking",
},
"PHY-1883-HEAVY-LAYER-ON-LIGHT-TOPPLES": {
    "they grow only if the two liquids mix, the long ripples growing fastest":
        "they amplify only when liquids intermingle, longer ripples growing fastest",
},
"CHE-1959-HOT-ALKALI-GAS-BATTERY": {
    "make the platinum strips longer and thinner, rolled up, to fit more of them in the acid":
        "elongate the platinum strips, coiled tightly, accommodating extra strips within the acid",
},
"PHY-1939-GREAT-WAVES-IN-THE-WESTERLIES": {
    "friction with the mountains below, which holds back every wave by the same amount whatever its length, so all waves move alike":
        "friction against underlying mountains, which retards every wave identically whatever its wavelength, so all waves travel uniformly",
},
"CHE-1903-RADIUM-STAYS-WARM": {
    "the salt grows warm for some days only, from slow chemical action with the air, and then cools as the action ends":
        "the salt warms temporarily for several days, from gradual chemical combination with atmospheric oxygen, subsequently cooling",
},
"CHE-1932-RUBBER-PULLS-BY-COILING": {
    "the sulphur bridges alone, each acting as a tiny coiled spring between the chains":
        "sulphur linkages exclusively, each behaving as miniature springs connecting chains",
},
"INV-1947-SAND-HOLDS-CRACKS-OPEN": {
    "seal the bore tightly for several years, since the oil in tight rock gathers itself at the bore when it is left alone":
        "seal the bore securely for several years, since oil within tight rock gathers spontaneously around the bore when undisturbed",
},
"CHE-1952-SUNLIT-EXHAUST-HAZE": {
    "the fumes would sink into the soil under strong sun, and spoil the water of the wells":
        "the fumes would penetrate the soil under strong sunshine, and contaminate neighbouring wells",
},
"CHE-1925-ELEMENT-75": {
    "in uranium minerals, since it must be a product of radioactive change":
        "within uranium minerals, necessarily arising through radioactive transformation",
},
"MED-1892-PROTECTION-SUCKLED-WITH-THE-MILK": {
    "the young of protected mothers die when suckled by ordinary mothers, whose milk poisons them":
        "offspring of protected mothers perish whenever suckled by ordinary mothers, whose milk poisons them",
},
"INV-1931-SEALED-GONDOLA-HEIGHTS": {
    "train them slowly to bear thin air, as the mountain peoples do":
        "accustom them gradually to rarefied air, as mountain peoples do",
},
"CHE-1939-LAST-ALKALI-METAL": {
    "in large amounts in salt beds, where it is mixed in with common salt":
        "abundantly within salt deposits, intermingled with common salt",
},
"PHY-1925-SUN-MADE-OF-HYDROGEN": {
    "mostly carbon, which burns slowly in the great heat of the star":
        "predominantly carbon, which combusts gradually amid stellar temperatures",
},
"CHE-1914-CARBON-FREE-MIRROR-FORMS": {
    "it parts into two forms that turn light the same way, since the acid alone gives both of them their activity":
        "it separates into two forms rotating light identically, since the acid alone confers their activity",
},
"PHY-1944-SOUND-TRAPPED-AT-DEPTH": {
    "it rises at once to the surface, where it escapes into the air above":
        "it ascends immediately towards the surface, escaping into overlying air",
},
"PHY-1947-LIGHT-FROM-CIRCLING-ELECTRONS": {
    "flashes of light from the gas left in the tube, struck by the beam":
        "luminous flashes from residual gas within the tube, excited by the beam",
},
"CHE-1907-RESIN-HARDENED-UNDER-PRESSURE": {
    "mix the gum with rubber and sulphur and vulcanise it, as hard rubber is made":
        "compound the gum with rubber and sulphur, vulcanising as ebonite is manufactured",
},
"INV-1928-CLICK-FOR-EACH-PARTICLE": {
    "join the wire to a battery of only a few volts, since a low voltage keeps the charge from spreading and so marks each particle cleanly":
        "connect the wire to batteries of merely several volts, since feeble voltages prevent charge spreading and register particles distinctly",
},
"PHY-1919-COLD-WARM-AIR-BOUNDARY": {
    "from the moon's pull on the air, as it pulls on the sea to make the tides":
        "from lunar attraction upon the atmosphere, as it raises oceanic tides",
},
}
