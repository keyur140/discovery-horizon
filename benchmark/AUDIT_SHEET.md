# Author's audit sheet: 203 benchmark items

**Author:** KEYUR SHAILESHKUMAR PATEL, ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) Independent researcher  
*Conducted independently; not an official Brunel University London project.*

This sheet lists every item in `benchmark/audit_log.csv`: a seeded random 20% of the final items (seed 20261026, `scripts/audit_sample.py`) plus every item the checks flagged. It must be completed **before registration** (open decision O2). Nothing here was chosen by looking at time-frozen model results. Every item has already passed the modern-control screen in this wording.

## How to audit one item (about 2 minutes each)
Answer four questions:
1. **Correct answer right?** Is the marked answer what was actually discovered, in the year given? (Check the source link.)
2. **No giveaway?** Does the puzzle avoid naming or hinting at the answer, with no words from after the context year?
3. **Plainly false rivals?** Is each wrong option one a scientist of the context year might hold, yet plainly false today?
4. **Known by then?** Was every fact in the puzzle already known by the context year?

Then record one decision in `benchmark/audit_log.csv` (column `decision`):
- `approve`: all four are yes. No code.
- `edit`: fixable. Give `primary_code`, any `secondary_codes` (separated by `;`), a note, and `rule_version` v1.
- `reject`: not fixable; the item is dropped before the lock. Codes and note as for `edit`.

Codes (audit rule v1, `benchmark/AUDIT_RULE_v1.md`; the primary code is the first that applies in this order): `factual_error`, `near_giveaway`, `ambiguous_wording`, `era_echo`, `length_style`. `python -m dh check-audit-log` checks the sheet.

You can also reply in the project thread with lines like `CHE-1887-GOLD-DISSOLVED-FROM-ORE approve` or `PHY-1900-... edit factual_error: distractor 2 is defensible`, and the CSV will be filled in for you.

---

## 1. `CHE-1884-TWO-SUGARS-ONE-CRYSTAL`

*chemistry · discovery 1884 · puzzle written as of 1883 · why audited: random 20%*

**Puzzle:** Phenylhydrazine joins with aldehydes and ketones at their carbon-oxygen group to give crystalline products with sharp melting points. Grape sugar carries an aldehyde group at the end of its six-carbon chain, while fruit sugar has the same formula but a ketone group on the second carbon. Heated with excess phenylhydrazine, each sugar takes up two molecules of the reagent, at the first and second carbons, and yellow crystals separate.

**Question:** How might the yellow crystals from the two sugars compare?

- ✅ **Correct:** identical in form and melting point, showing that the two sugars match all along the rest of the chain
- ✗ clearly different in melting point, since an aldehyde sugar and a ketone sugar must keep their different ends in any product
- ✗ different in crystal shape, fruit sugar giving long thin needles where grape sugar gives broad flat plates
- ✗ mirror images of each other, turning light in opposite directions

**What really happened:** Emil Fischer found in 1884 that grape sugar and fruit sugar give the same osazone with phenylhydrazine.  
**Source:** https://en.wikipedia.org/wiki/Osazone

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 2. `CHE-1885-SMALL-RINGS-BENT-OUT-OF-SHAPE`

*chemistry · discovery 1885 · puzzle written as of 1881 · why audited: random 20%*

**Puzzle:** The four bonds of a carbon atom point toward the corners of a regular four-faced solid, at angles of about 109 degrees to one another. Rings of three and of four carbon atoms are opened easily, by hydrogen bromide or by hydrogen over nickel, while rings of five and of six carbons are as stable as open chains. The angles of a flat triangle are 60 degrees, of a square 90 and of a flat pentagon 108.

**Question:** What might explain the differences in stability?

- ✅ **Correct:** in the small rings the bonds are bent far from their own angle, leaving such a ring under strain that is relieved when it opens, while a ring of five lies near that angle
- ✗ small rings are held together by fewer bonds in all than large rings, and a body held by fewer bonds, of any kind, breaks more easily
- ✗ large rings carry more hydrogen atoms, which shield their carbons from attack by any reagent
- ✗ small rings are lighter, and light molecules always react faster than heavy ones

**What really happened:** Adolf von Baeyer proposed his strain theory of carbon rings in 1885.  
**Source:** https://en.wikipedia.org/wiki/Ring_strain

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 3. `CHE-1886-FREEING-FLUORINE`

*chemistry · discovery 1886 · puzzle written as of 1875 · why audited: random 20%*

**Puzzle:** The element in fluorspar has never been set free, for it attacks glass, metals and water at once, and many who tried were poisoned. Electrolysis of melted or dissolved salts sets free other elements, but water solutions of fluorides give only oxygen.

**Question:** How might this element be freed?

- ✅ **Correct:** pass a current through a cooled solution of potassium fluoride in dry liquid hydrogen fluoride, in platinum
- ✗ heat fluorspar very strongly in a closed furnace, so that the element is driven off as a gas
- ✗ heat a fluoride with sodium metal, as is done to free the light metal of clay from its salt
- ✗ pass powerful currents through aqueous fluoride solutions, in vessels of toughened glass

**What really happened:** Henri Moissan isolated fluorine in 1886.  
**Source:** https://en.wikipedia.org/wiki/Henri_Moissan

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 4. `CHE-1895-METAL-POWDER-BURNS-OXIDE`

*chemistry · discovery 1895 · puzzle written as of 1890 · why audited: random 20%*

**Puzzle:** Aluminium has become cheap enough to buy as a fine powder. It holds oxygen more firmly than any common metal: its oxide cannot be reduced by carbon in any furnace. Oxides of iron, chromium and manganese are easily had, but some of these metals are hard to free from carbon when smelted with coke.

**Question:** What might happen if aluminium powder is mixed with oxide of iron and set alight?

- ✅ **Correct:** the aluminium takes the oxygen from the iron so fiercely that the heat given out melts the iron set free, giving pure metal without carbon
- ✗ the iron takes the oxygen from the aluminium, since iron holds oxygen the more firmly when both metals are heated together in a closed crucible
- ✗ the mixture stays as it was, since two metallic oxides leave each other alone and the aluminium only melts and runs out of the mixture
- ✗ the mixture gives off a great volume of harmless steam and leaves the two powders unchanged, as dry metallic powders always do

**What really happened:** Hans Goldschmidt developed the aluminothermic (thermite) process in 1895.  
**Source:** https://en.wikipedia.org/wiki/Thermite

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 5. `CHE-1895-SUN-ELEMENT-ON-EARTH`

*chemistry · discovery 1895 · puzzle written as of 1875 · why audited: random 20%*

**Puzzle:** A bright yellow line in the light of the sun's edge matches no element known on earth, and it has been named after the sun. Some rare minerals give off gas when heated or dissolved in acid, which is usually taken to be nitrogen.

**Question:** Might the sun's element be found on earth?

- ✅ **Correct:** yes, as a light gas that shuns all combination, given off by those rare minerals when they are heated
- ✗ impossible, for it can exist only in the great heat of the sun, and would change into other elements on cooling
- ✗ yes, as a heavy metal hidden in small amounts in the ores of iron, which shines yellow when it is heated
- ✗ hopeless, for the line is only that of a known element shining in an unusual way in the great heat of the sun

**What really happened:** William Ramsay found terrestrial helium in the uranium mineral cleveite in 1895.  
**Source:** https://en.wikipedia.org/wiki/Helium

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 6. `CHE-1899-PERACID-PUTS-OXYGEN-INTO-THE-KETONE`

*chemistry · discovery 1899 · puzzle written as of 1898 · why audited: random 20%*

**Puzzle:** Ketones resist mild oxidising agents, while strong ones such as chromic acid or permanganate break the carbon chain beside the carbonyl group into acids. A new oxidising agent, made from a persulphate and strong sulphuric acid, gives up one active oxygen atom readily. Cyclic ketones from the terpenes, such as menthone, are treated with it in the cold.

**Question:** What might the ketone become?

- ✅ **Correct:** a lactone, one oxygen atom slipped into the ring beside the carbonyl group, enlarging it by one
- ✗ a diketone, the oxygen being taken up at the carbon next to the carbonyl group, which becomes a second carbonyl group
- ✗ an oxide, the oxygen bridging the carbonyl carbon and its neighbour, while the ring itself keeps its former size
- ✗ two acids, the ring broken at the carbonyl group just as chromic acid would break it, only more gently and in the cold

**What really happened:** Baeyer and Villiger showed in 1899 that peroxy acids convert cyclic ketones into lactones by inserting an oxygen atom.  
**Source:** https://en.wikipedia.org/wiki/Baeyer%E2%80%93Villiger_oxidation

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 7. `CHE-1902-PEPTIDE-LINK`

*chemistry · discovery 1902 · puzzle written as of 1875 · why audited: random 20%*

**Puzzle:** When proteins are boiled with acids they break up entirely into amino acids, compounds that each carry both an acid group and an amine group. The proteins themselves are huge and do not crystallise readily.

**Question:** How might the amino acids be held together in proteins?

- ✅ **Correct:** the acid group of one is joined to the amine group of the next, with loss of water, forming long chains
- ✗ they are held together by weak forces only, like salt crystals, and fall apart in acids
- ✗ they are joined by sulphur atoms bridging between them, as in hardening rubber, forming long chains
- ✗ they are wrapped around a central sugar molecule, which holds them in a fixed pattern

**What really happened:** Emil Fischer and Franz Hofmeister proposed in 1902 that proteins are amino acids joined by peptide bonds.  
**Source:** https://en.wikipedia.org/wiki/Peptide_bond

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 8. `CHE-1903-ARC-SPREAD-BY-A-MAGNET`

*chemistry · discovery 1903 · puzzle written as of 1900 · why audited: random 20%*

**Puzzle:** Air passed through an electric arc gives a little nitric oxide, which with water yields nitric acid. Only the hottest part of the arc makes the oxide, and the oxide breaks back into air unless the gas is cooled quickly. An electric arc is a stream of moving charges, and a magnet pushes sideways on a current.

**Question:** How might much more air be treated in the arc and cooled quickly?

- ✅ **Correct:** set the arc across the poles of a strong magnet, which drives it out into a broad flickering disc that the air streams through
- ✗ pass the air very slowly through one long thin arc, so that each part of it stays long in the great heat and has time to turn wholly into oxide
- ✗ cool the electrodes with water so that the arc burns far cooler, since a cooler arc lets very much more of the nitric oxide survive
- ✗ run the arc in pure nitrogen without any oxygen, adding the oxygen only once the gas has cooled

**What really happened:** Kristian Birkeland and Sam Eyde fixed nitrogen in 1903 with an electric arc spread into a disc by a magnetic field.  
**Source:** https://en.wikipedia.org/wiki/Birkeland%E2%80%93Eyde_process

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 9. `CHE-1903-ION-ADDS-NOT-THE-ACID`

*chemistry · discovery 1903 · puzzle written as of 1900 · why audited: random 20%*

**Puzzle:** Prussic acid adds to camphorquinone and other ketones to give cyanohydrins. Pure prussic acid acts very slowly, over days or weeks, but a trace of potassium cyanide or of alkali makes the addition go in minutes, and a little strong mineral acid stops it almost entirely. In water, salts are split into charged parts, while prussic acid is split only very slightly.

**Question:** What might explain these effects?

- ✅ **Correct:** the charged cyanide part adds to the ketone first, and alkali gives more of it, but acid takes it away
- ✗ the potassium itself joins the ketone and loosens it for the prussic acid to enter, so that a potassium salt of any kind would speed the addition
- ✗ the alkali first opens the ring of the ketone, and the opened chain then takes up the acid at once, while mineral acid closes the ring again
- ✗ a trace of the cyanide salt coats the glass and acts on the surface, so that the prussic acid adds only at the walls of the vessel

**What really happened:** Arthur Lapworth showed in 1903 that cyanohydrin formation goes through addition of the cyanide ion, an early ionic reaction mechanism.  
**Source:** https://en.wikipedia.org/wiki/Arthur_Lapworth

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 10. `CHE-1903-RADIUM-STAYS-WARM`

*chemistry · discovery 1903 · puzzle written as of 1899 · why audited: random 20%*

**Puzzle:** A newly found element of the barium group is so active that its salts glow in the dark and give out rays without pause, with no change to be seen in them. The rays carry energy, and the element seems to keep giving them out year after year without any supply of energy from outside.

**Question:** What might a thermometer show if placed in a sample of the new salt?

- ✅ **Correct:** the salt stays steadily warmer than its surroundings, giving out more heat than any chemical action could supply
- ✗ the salt stays at the temperature of its surroundings, since its rays carry far too little energy to warm anything at all
- ✗ the salt stays steadily colder than its surroundings, since it draws heat from the air to feed the rays it gives out
- ✗ the salt warms temporarily for several days, from gradual chemical combination with atmospheric oxygen, subsequently cooling

**What really happened:** Pierre Curie and Albert Laborde showed in 1903 that radium salts continuously give out heat.  
**Source:** https://en.wikipedia.org/wiki/Radium

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 11. `CHE-1906-COLOUR-BANDS`

*chemistry · discovery 1906 · puzzle written as of 1875 · why audited: random 20%*

**Puzzle:** The green colouring matter of leaves is a mixture of several substances so alike that crystallisation and solvents fail to separate them cleanly. A drop of coloured solution spreading on blotting paper forms rings of different colours.

**Question:** How might such closely similar substances be separated?

- ✅ **Correct:** pour it through a tall tube packed with fine powder, so each substance travels at its own pace and forms a band
- ✗ crystallise the mixture again and again from different solvents, until each part is obtained pure
- ✗ heat the mixture gently, so that each substance boils away at its own temperature and is condensed
- ✗ treat the mixture with acids, which destroy all the substances but one, leaving that one in purity

**What really happened:** Mikhail Tswett invented column chromatography in 1903 to 1906 to separate plant pigments.  
**Source:** https://en.wikipedia.org/wiki/Chromatography

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 12. `CHE-1909-NITROGEN-FROM-AIR`

*chemistry · discovery 1909 · puzzle written as of 1905 · why audited: random 20%*

**Puzzle:** The world's farms depend for combined nitrogen on the saltpetre beds of Chile, which will one day be exhausted, and a famine of wheat has been predicted. The air is four-fifths nitrogen, but it is unwilling to combine; burning it in the electric arc works but consumes great power. Measurement shows that at high temperatures nitrogen and hydrogen yield only the smallest trace of ammonia.

**Question:** What is the most promising way to fix nitrogen cheaply on a large scale?

- ✅ **Correct:** combine nitrogen and hydrogen directly at high pressure over a metal catalyst, recycling the gas
- ✗ burn the nitrogen of the air in the electric arc, using far larger furnaces placed near the cheap sources of water power
- ✗ collect considerably more ammonia liberated whenever coal is carbonised producing coke and municipal gas
- ✗ grow far more clover, peas and beans, whose roots enrich the soil with nitrogen, in rotation with the wheat

**What really happened:** Fritz Haber synthesized ammonia from nitrogen and hydrogen at high pressure over a catalyst in 1909; Bosch scaled it up.  
**Source:** https://en.wikipedia.org/wiki/Haber_process

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 13. `CHE-1909-THIN-GLASS-SENSES-ACID`

*chemistry · discovery 1909 · puzzle written as of 1899 · why audited: random 20%*

**Puzzle:** The acidity of a solution can be measured with a hydrogen electrode, a platinum plate kept wet with the solution and bathed in hydrogen gas, but it fails in solutions that poison the platinum or react with hydrogen. Glass is known to take up a little water at its surface.

**Question:** What simpler device might measure the acidity of any solution?

- ✅ **Correct:** a thin bulb of glass dipped in the solution, across which a voltage arises that follows the acidity
- ✗ a strip of glass dipped in the solution, which grows cloudy in proportion to the acidity and is read by eye
- ✗ a thin bulb of glass filled with hydrogen, which passes through the glass faster as the acidity of the solution rises
- ✗ a glass rod rubbed with silk, whose charge leaks away into the solution at a rate set by its acidity

**What really happened:** Fritz Haber and Zygmunt Klemensiewicz described the glass electrode for measuring acidity in 1909.  
**Source:** https://en.wikipedia.org/wiki/Glass_electrode

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 14. `CHE-1913-DISPLACEMENT-RULE`

*chemistry · discovery 1913 · puzzle written as of 1911 · why audited: random 20%*

**Puzzle:** Each radioactive substance turns into another as it gives out either alpha or beta rays. Chemists have found the chemical properties of many members of these chains, and some fall in the same place in the periodic table as known elements.

**Question:** What rule might connect the kind of ray to the change of element?

- ✅ **Correct:** giving out an alpha particle moves an element two places back, and a beta ray one forward
- ✗ the kind of ray given out is unrelated to the element produced, which must always be found by trial
- ✗ giving out any ray moves the element one place back in the table, toward the lighter elements
- ✗ giving out a ray changes only the weight of the atom and leaves its place in the table fixed

**What really happened:** Soddy and Fajans formulated in 1913 the radioactive displacement law.  
**Source:** https://en.wikipedia.org/wiki/Radioactive_displacement_law_of_Fajans_and_Soddy

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 15. `CHE-1913-ENZYME-SATURATION`

*chemistry · discovery 1913 · puzzle written as of 1902 · why audited: random 20%*

**Puzzle:** The rate at which a ferment splits sugar increases with the amount of sugar at first, then levels off, so that adding more sugar no longer speeds the action.

**Question:** What explains the levelling off?

- ✅ **Correct:** the ferment first joins the sugar in a passing compound, and once all of it is taken up the rate stops rising
- ✗ the products of the action poison the ferment, slowing it down the more as the amount of sugar present is increased
- ✗ the sugar makes the solution thick and sticky, slowing the movement of the ferment
- ✗ the ferment is a living thing that tires and keeps to its own natural pace at most

**What really happened:** Leonor Michaelis and Maud Menten in 1913 described saturating enzyme kinetics via an enzyme-substrate complex.  
**Source:** https://en.wikipedia.org/wiki/Michaelis%E2%80%93Menten_kinetics

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 16. `CHE-1913-HEAVY-OIL-CRACKING`

*chemistry · discovery 1913 · puzzle written as of 1900 · why audited: random 20%*

**Puzzle:** Demand for the light oil used in motor cars is growing fast, but crude petroleum yields only a small part of it by distillation; the rest is heavier oils of less value. Heavy oils are known to give lighter ones when overheated.

**Question:** How might more light motor fuel be obtained from crude oil?

- ✅ **Correct:** heat the heavy oils strongly under pressure, so their large molecules break into the smaller ones of light oil
- ✗ distil more slowly and carefully, so that more light oil is separated from the crude
- ✗ dilute the heavy oils with plenty of alcohol, so that they may then be burned in motor engines directly as they are
- ✗ search for new oil fields that yield crude oil richer in the light ones and poorer in heavy oils

**What really happened:** William Burton patented thermal cracking of petroleum under pressure in 1913.  
**Source:** https://en.wikipedia.org/wiki/Cracking_(chemistry)

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 17. `CHE-1913-LIGHT-CHAIN`

*chemistry · discovery 1913 · puzzle written as of 1900 · why audited: random 20%*

**Puzzle:** A mixture of hydrogen and chlorine kept in the dark does not react, but a flash of light makes it explode. Careful measurement shows that a very small quantity of light absorbed causes an enormous number of molecules to combine, far more than the light alone could account for, one molecule at a time.

**Question:** How might so little light cause so much reaction?

- ✅ **Correct:** the light makes a few active fragments, each reacting and leaving another, in a long chain
- ✗ the light heats the gas slightly, and the warm gas then combines of itself, throughout the vessel
- ✗ the light is stored up by the chlorine and given out again many times, as by a phosphorescent body
- ✗ the light makes the glass of the vessel electrified, and the electric charge on the glass then causes the whole reaction

**What really happened:** Max Bodenstein proposed in 1913 the chain reaction mechanism for the photochemical hydrogen-chlorine reaction.  
**Source:** https://en.wikipedia.org/wiki/Chain_reaction

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 18. `CHE-1913-NO-MOLECULES-IN-ROCK-SALT`

*chemistry · discovery 1913 · puzzle written as of 1912 · why audited: random 20%*

**Puzzle:** It has just been shown that crystals bend X-rays into spots, as a grating does light, so the spacing of atoms in a crystal can be measured. Chemists have long written common salt as a molecule of one sodium joined to one chlorine, and suppose the crystal to be built of such molecules packed together.

**Question:** What might X-rays show about the arrangement of atoms in rock salt?

- ✅ **Correct:** separate salt molecules are absent: each sodium stands at equal distance from six chlorines, and each chlorine from six sodiums
- ✗ the crystal is built of pairs of one sodium and one chlorine, the two in each pair lying far nearer to each other than to their neighbours
- ✗ the sodiums and chlorines are scattered at random through the crystal, without any order at all, the regular shape being only outward
- ✗ the crystal is made of long chains of sodium and chlorine in turn, joined end to end and laid side by side in layers

**What really happened:** William Henry and William Lawrence Bragg showed by X-ray diffraction in 1913 that rock salt contains no discrete NaCl molecules.  
**Source:** https://en.wikipedia.org/wiki/Sodium_chloride

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 19. `CHE-1913-SAME-ELEMENT-WEIGHTS`

*chemistry · discovery 1913 · puzzle written as of 1910 · why audited: random 20%*

**Puzzle:** The chains of radioactive change have produced some forty new substances, far more than the empty places in the periodic table among the heavy elements. Several of them, though of different atomic weight and different radioactive behaviour, cannot be separated from one another, or from a known element, by any chemical means.

**Question:** What explains the chemically inseparable substances?

- ✅ **Correct:** atoms of one and the same element, chemically identical, may differ in atomic weight
- ✗ they are compounds of the element with a light gas, chemically hidden, which adds to the weight
- ✗ they are new elements, each with its own place in the table, still to be named
- ✗ they are a single substance, and their differences come only from impurities

**What really happened:** Frederick Soddy introduced isotopes in 1913: same element, different atomic mass.  
**Source:** https://en.wikipedia.org/wiki/Isotope

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 20. `CHE-1916-METAL-HANDS-OVER-ELECTRON`

*chemistry · discovery 1916 · puzzle written as of 1913 · why audited: random 20%*

**Puzzle:** The atom is now pictured as a small positive centre surrounded by electrons, their number rising by one from each element to the next. The inert gases form no compounds at all. The metal just after an inert gas in the table forms salts as an ion with one positive charge, and the element just before one forms an ion with one negative charge.

**Question:** What might explain this pattern of charges?

- ✅ **Correct:** the metal hands over one electron to the other atom, so that each is left with as many electrons as the nearest inert gas
- ✗ the metal takes one electron from the other atom, so that each is left with an odd number of electrons unlike any inert gas
- ✗ the two atoms share all their electrons equally between them, so that neither of them carries any electric charge at all
- ✗ the charges come only from water in which the salts dissolve, so that the atoms in the dry salt are wholly uncharged

**What really happened:** Walther Kossel explained ionic bonding by electron transfer to inert-gas arrangements in 1916.  
**Source:** https://en.wikipedia.org/wiki/Walther_Kossel

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 21. `CHE-1919-ENERGY-SUMMED-ROUND-A-CYCLE`

*chemistry · discovery 1919 · puzzle written as of 1916 · why audited: random 20%*

**Puzzle:** The energy given out when free sodium ions and chloride ions come together into a crystal of salt cannot be measured directly. But the heat of forming salt from sodium and chlorine can be measured, and so can the heats needed to turn sodium into a vapour, to split chlorine molecules into atoms, and to tear an electron from a sodium atom, while the energy of adding one to a chlorine atom can be estimated.

**Question:** How might the energy of the crystal be found?

- ✅ **Correct:** add up the energy of each step on a closed path from the elements by way of the free ions to the crystal, which must total the heat of forming the salt
- ✗ measure the heat the salt gives out on dissolving in water, which, in full, equals the energy that holds its ions together in the crystal
- ✗ measure the heat the salt takes in when it melts, which is all the energy holding its ions together
- ✗ weigh the salt very finely as it forms, the loss of weight giving the energy set free

**What really happened:** Max Born and Fritz Haber (with Kasimir Fajans) introduced the Born-Haber cycle in 1919.  
**Source:** https://en.wikipedia.org/wiki/Born%E2%80%93Haber_cycle

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 22. `CHE-1922-COLLISIONS-ENERGISE-WAITING-MOLECULES`

*chemistry · discovery 1922 · puzzle written as of 1920 · why audited: random 20%*

**Puzzle:** Some gases break up at a rate proportional to the amount present, as if each molecule broke up by itself, with no need to meet another. If molecules gained the needed energy by collisions, the rate ought to depend on the square of the amount. It has been suggested instead that the energy comes from heat radiation from the walls.

**Question:** How might collisions still supply the energy?

- ✅ **Correct:** a molecule energised by a collision waits for some time before breaking up, so at high pressures collisions keep pace, but at low pressures the rate falls
- ✗ collisions are unable to energise a molecule, so the energy must come from heat radiation alone, and the rate is the same at any pressure
- ✗ a molecule breaks up at the very instant it is struck, so the rate must always depend on the square of the amount at every pressure
- ✗ a molecule takes its energy from the walls of the vessel by touching them, so the rate depends only on the size of the vessel used

**What really happened:** Frederick Lindemann proposed the collisional activation mechanism for unimolecular reactions in 1922.  
**Source:** https://en.wikipedia.org/wiki/Lindemann_mechanism

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 23. `CHE-1925-ELEMENT-75`

*chemistry · discovery 1925 · puzzle written as of 1913 · why audited: random 20%*

**Puzzle:** The X-ray spectra of the elements show every whole number of central charge has its element, and gaps remain. Two of the gaps lie below manganese in the periodic table, at forty-three and seventy-five.

**Question:** Where might element seventy-five be found?

- ✅ **Correct:** in ores of platinum, molybdenum or manganese, in tiny amounts, like manganese
- ✗ in the rare earth minerals, since all of the missing heavy elements must surely belong to that one group
- ✗ within uranium minerals, necessarily arising through radioactive transformation
- ✗ in the sun only, since its lines may be found in the solar spectrum but nowhere on earth

**What really happened:** Noddack, Tacke and Berg discovered rhenium (element 75) in 1925 in platinum and molybdenite ores.  
**Source:** https://en.wikipedia.org/wiki/Rhenium

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 24. `CHE-1926-BIG-RING-IN-THE-MUSK`

*chemistry · discovery 1926 · puzzle written as of 1920 · why audited: random 20%*

**Puzzle:** The strain theory holds that carbon rings are flat, so that rings much larger than six carbons would be strained and could hardly exist. The scent of musk from the musk deer and of civet comes from substances whose formulas show one ring and a carbon-oxygen double bond, but whose number of carbons is far too large for a ring of five or six.

**Question:** What might these scent substances be built of?

- ✅ **Correct:** very large rings of fifteen or seventeen carbons, quite stable because such rings are folded rather than flat
- ✗ small rings of five or six carbons bearing long side chains, since rings larger than six are impossible
- ✗ long open chains free of any ring, the formula showing a ring only through an error of analysis
- ✗ two small rings joined by a long bridge, since large single rings would burst apart under the strain

**What really happened:** Leopold Ruzicka showed in 1926 that muscone and civetone contain large stable carbon rings.  
**Source:** https://en.wikipedia.org/wiki/Leopold_Ru%C5%BEi%C4%8Dka

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 25. `CHE-1926-IONS-PAIR-IN-WEAK-SOLVENTS`

*chemistry · discovery 1926 · puzzle written as of 1924 · why audited: random 20%*

**Puzzle:** The new theory of strong electrolytes treats each ion as a charge surrounded by a cloud of opposite charge, and it fits dilute solutions of common salt in water well. For salts of doubly or triply charged ions, and for salts dissolved in liquids such as alcohol that weaken electric forces far less than water does, the conductivity falls well below the theory even in dilute solution.

**Question:** What might explain the shortfall?

- ✅ **Correct:** ions of opposite charge that come very close are held together in pairs, which are neutral to the current and act as single bodies
- ✗ the salt is only partly dissolved, the rest floating in the liquid as solid grains too small to be seen
- ✗ the liquid itself splits into ions that carry current the wrong way, cancelling part of the salt's current
- ✗ the ions lose their charge in such liquids, turning back into neutral atoms of the metal and of the acid

**What really happened:** Niels Bjerrum proposed ion-pair association in 1926 to explain deviations from Debye-Hückel theory.  
**Source:** https://en.wikipedia.org/wiki/Niels_Bjerrum

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 26. `CHE-1931-SIX-ELECTRONS-ROUND-THE-RING`

*chemistry · discovery 1931 · puzzle written as of 1927 · why audited: random 20%*

**Puzzle:** Benzene, a ring of six carbons with alternating double bonds, is unusually stable and does not add bromine. A ring of eight carbons with four alternating double bonds has been made, and it adds bromine at once like any ordinary unsaturated substance. Wave mechanics can now be used to work out the energies of electrons spread round a ring.

**Question:** What might decide whether such a ring is as stable as benzene?

- ✅ **Correct:** the count of such electrons in the ring: rings holding six or ten of them are stable while those holding four or eight are open to attack
- ✗ the size of the ring alone: every ring of carbons larger than benzene is more stable still, the ring of eight included
- ✗ the solvent in which the ring is kept: benzene is stable only when kept dry, and adds bromine at once when wet
- ✗ the weight of the ring alone: the lighter the ring of carbons, the more stable, so a ring of four is most stable

**What really happened:** Erich Hückel showed in 1931 that rings with six (4n+2) delocalised electrons are especially stable.  
**Source:** https://en.wikipedia.org/wiki/H%C3%BCckel%27s_rule

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 27. `CHE-1932-HARD-WATER-CLEANER`

*chemistry · discovery 1932 · puzzle written as of 1913 · why audited: random 20%*

**Puzzle:** Soap forms a sticky scum with the lime of hard water and with acids, wasting much soap and spoiling the wash. Soap's power comes from its long chain of carbon that holds grease, joined to a water-loving end.

**Question:** How might a better cleaning agent be made?

- ✅ **Correct:** make new long molecules ending in a sulphur-bearing group, whose compounds with lime stay dissolved
- ✗ manufacture soaps from alternative oils, especially coconut or palm, whose products resist limestone considerably
- ✗ add more soda to the soap, which softens the water as it is used
- ✗ use only rain water for washing, collected in cisterns, so that scum is avoided

**What really happened:** Synthetic sulfonate and sulfate detergents were introduced around 1930 to 1933.  
**Source:** https://en.wikipedia.org/wiki/Detergent

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 28. `CHE-1933-MADE-VITAMIN-WORKS-THE-SAME`

*chemistry · discovery 1933 · puzzle written as of 1932 · why audited: random 20%*

**Puzzle:** The substance in lemons and peppers that prevents scurvy has been isolated as a pure crystalline acid of six carbons, and its structure has been worked out. Chemists now attempt to build the same acid from grape sugar by a series of ordinary laboratory reactions, with no living thing involved. Some still doubt that a substance made in a flask can act as the one made by a living plant.

**Question:** What might be found if the made substance is tested?

- ✅ **Correct:** it is identical to the natural acid in every chemical and physical property and cures scurvy in guinea pigs just as well
- ✗ it is identical in its chemistry but useless against scurvy, since only the substance made by a plant is active
- ✗ it cures scurvy only when mixed with lemon juice, since the made acid needs a living helper from the fruit to work in the body
- ✗ it is a mirror form of the natural acid, since flask reactions can make only the mirror forms of plant substances

**What really happened:** Tadeus Reichstein synthesised ascorbic acid in 1933, independently of Norman Haworth.  
**Source:** https://en.wikipedia.org/wiki/Vitamin_C

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 29. `CHE-1938-COAL-SMOKE-WARMS`

*chemistry · discovery 1938 · puzzle written as of 1896 · why audited: random 20%*

**Puzzle:** It has been calculated that carbonic acid in the air holds in the earth's heat, and that doubling it would warm the earth by several degrees. Industry now burns hundreds of millions of tons of coal each year.

**Question:** What will most probably be found from careful records over the coming decades?

- ✅ **Correct:** the carbonic acid of the air is rising from fuel burning, and the earth is measurably warming as a result
- ✗ the oceans absorb all the carbonic acid from fuel at once, keeping the air as it was
- ✗ the earth is slowly cooling toward a new ice age, whatever the amount of coal burned
- ✗ the carbonic acid in the air is far too small, in amount, to affect the earth's warmth

**What really happened:** Guy Callendar showed in 1938 that atmospheric CO2 had risen and global temperatures had warmed.  
**Source:** https://en.wikipedia.org/wiki/Callendar_effect

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 30. `CHE-1939-LAST-ALKALI-METAL`

*chemistry · discovery 1939 · puzzle written as of 1913 · why audited: random 20%*

**Puzzle:** The table of elements has a gap below caesium for one more very active alkali metal, which has been sought in vain in minerals. Many short-lived elements are formed as uranium and thorium break down.

**Question:** Where might the missing alkali metal be found?

- ✅ **Correct:** only in fleeting traces, made as the uranium family breaks down and lasting minutes
- ✗ abundantly within salt deposits, intermingled with common salt
- ✗ in sea water, washed down from rocks rich in uranium, and drawn off like iodine or bromine
- ✗ in sea water and salt beds, mixed with the other alkali metals in tiny amounts

**What really happened:** Marguerite Perey discovered francium, element 87, in 1939.  
**Source:** https://en.wikipedia.org/wiki/Francium

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 31. `CHE-1940-BISMUTH-STRUCK-BY-ALPHAS`

*chemistry · discovery 1940 · puzzle written as of 1939 · why audited: random 20%*

**Puzzle:** Element 85, the place below iodine in the column of halogens, has eluded every search in minerals. A cyclotron can now drive alpha particles of about thirty-two million electronvolts into a target, enough to overcome the repulsion of heavy nuclei. Bismuth, element 83, has a single stable kind of atom.

**Question:** What might bismuth struck by these alpha particles yield?

- ✅ **Correct:** a new radioactive element 85, made as bismuth takes in an alpha particle and throws out two neutrons before decaying over some hours
- ✗ polonium alone, each alpha particle knocking a proton out of the bismuth nucleus as it passes through
- ✗ a stable element 85, collecting on the target as a dark solid much like iodine in its chemistry
- ✗ lead and thallium, the alpha particles chipping small fragments off the bismuth nucleus

**What really happened:** Corson, MacKenzie and Segrè made element 85 in 1940 by striking bismuth with alpha particles from a cyclotron.  
**Source:** https://en.wikipedia.org/wiki/Astatine

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 32. `CHE-1940-SIX-ATOM-CHAIN-SHUFFLES-ITS-BOND`

*chemistry · discovery 1940 · puzzle written as of 1939 · why audited: random 20%*

**Puzzle:** An allyl ether of a phenol, when heated, moves its allyl group from the oxygen onto a carbon, the far end of the group becoming the joined end. In certain compounds made from malonic and cyanoacetic esters, an allyl group and a second double bond sit on the same carbon, so that a row of six carbons carries a double bond at each end. Such a compound is distilled at about one hundred and fifty degrees.

**Question:** What might happen to it?

- ✅ **Correct:** it turns into an isomer as the bond between the third and fourth carbons breaks and a new one forms between the ends, the double bonds shifting inward
- ✗ it loses its allyl group as propylene gas on heating, leaving the ester behind carrying only a single double bond in the remaining chain
- ✗ the chain breaks in two at its middle bond, each half leaving the flask as a separate gas carrying one double bond
- ✗ it distils over unchanged, bonds between carbon atoms being far too strong to shift at so mild a heat as one hundred and fifty degrees

**What really happened:** Arthur Cope found in 1940 that 1,5-dienes rearrange on heating (Cope rearrangement).  
**Source:** https://en.wikipedia.org/wiki/Cope_rearrangement

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 33. `CHE-1944-SECOND-ROW-OF-RARE-EARTHS`

*chemistry · discovery 1944 · puzzle written as of 1942 · why audited: random 20%*

**Puzzle:** The newly made elements 93 and 94 have been placed in the table below rhenium and osmium, as heavier relatives of those metals, and uranium below tungsten. But their chemistry is found to be quite unlike that of rhenium and osmium, and much like that of uranium itself, and attempts to make elements 95 and 96 behave like iridium and platinum have failed.

**Question:** Where might these heavy elements truly belong?

- ✅ **Correct:** in a new series beginning after actinium, filling an inner shell as the rare earths do, so that 95 and 96 should resemble the rare earths
- ✗ below rhenium and osmium after all, the unlike chemistry coming only from the tiny amounts of the new elements that can be studied at present
- ✗ outside every series, each new element beyond uranium having its own chemistry unrelated to any element already known
- ✗ in the column of the inert gases, since the heaviest elements, like the inert gases, hold on to their outer electrons far too firmly to react

**What really happened:** Glenn Seaborg proposed the actinide concept in 1944.  
**Source:** https://en.wikipedia.org/wiki/Actinide_concept

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 34. `CHE-1947-SHELLS-RECORD-WARMTH`

*chemistry · discovery 1947 · puzzle written as of 1913 · why audited: random 20%*

**Puzzle:** It has been found that an element may have kinds of atoms alike in chemistry but differing in weight. The lightest kinds evaporate and react a little more easily than heavy ones, by an amount that depends on the warmth. Sea shells form from the water they live in.

**Question:** How might the warmth of ancient seas be measured?

- ✅ **Correct:** from the small share of heavier oxygen in fossil shells, which changes with the warmth of the water
- ✗ from the colour of the fossil shells, which are darker if they grew in warm water
- ✗ from the thickness of the fossil shells, since shells, in cold water, grow thicker over the years
- ✗ from the kinds of plants whose leaves are pressed in the same rocks, as in coal beds

**What really happened:** Harold Urey proposed oxygen-isotope palaeothermometry in 1947.  
**Source:** https://en.wikipedia.org/wiki/Harold_Urey

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 35. `CHE-1952-IRON-BETWEEN-TWO-RINGS`

*chemistry · discovery 1952 · puzzle written as of 1951 · why audited: random 20%*

**Puzzle:** A new orange compound of iron with two five-carbon rings, each bearing five hydrogens, is remarkably stable: it can be boiled without change and is not attacked by most acids. Its infrared spectrum shows only one kind of carbon-hydrogen bond, and it has no electric dipole.

**Question:** How might its atoms really be arranged?

- ✅ **Correct:** the iron sits sandwiched between two flat parallel rings, bound equally to all ten carbons at once
- ✗ the iron is attached by a single bond to one carbon of each ring, all in a straight line
- ✗ both rings are fused edgewise into flattened sheets, with iron attached peripherally
- ✗ the iron is held between the rings only as a loose salt, unbonded to any carbon

**What really happened:** Geoffrey Wilkinson, Robert Woodward and Ernst Otto Fischer proposed the sandwich structure of ferrocene in 1952.  
**Source:** https://en.wikipedia.org/wiki/Ferrocene

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 36. `CHE-1953-NINE-LINK-HORMONE-BUILT`

*chemistry · discovery 1953 · puzzle written as of 1950 · why audited: random 20%*

**Puzzle:** The hormone of the pituitary gland that makes the womb contract in childbirth has been purified and found to be a short chain of nine amino acids, two of them joined by a bridge of sulphur that closes a ring. Methods for joining amino acids one at a time in a chosen order have improved greatly.

**Question:** What might happen if the same chain is built from its amino acids in the laboratory?

- ✅ **Correct:** the made chain acts on the womb just as the natural hormone does, and it can be used to bring on childbirth
- ✗ the made chain is quite inert, since a hormone must also hold a trace of metal that only the living gland can add
- ✗ the made chain acts on the heart instead of the womb, since a chain made by hand always folds the other way
- ✗ the made chain is a strong poison, since every chain of amino acids made by hand is unlike any found in the body

**What really happened:** Vincent du Vigneaud synthesised the fully active hormone oxytocin in 1953.  
**Source:** https://en.wikipedia.org/wiki/Oxytocin

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 37. `CHE-1953-OVERHEATED-GLASS-TURNS-WHITE`

*chemistry · discovery 1953 · puzzle written as of 1950 · why audited: random 20%*

**Puzzle:** A plate of glass holding tiny specks of silver was to be heated to 600 degrees, but the furnace ran to 900, far above its softening point. Instead of a puddle, the chemist found a milky white plate that had kept its shape. When it slipped from the tongs onto the floor, it did not break.

**Question:** What might the white plate be?

- ✅ **Correct:** glass turned throughout into countless tiny crystals grown on the silver, making a material much stronger than before
- ✗ unchanged glass carrying superficial silver deposits, whitening its exterior and strengthening everything
- ✗ a plate of pure silver left after the glass boiled away in the great heat of the furnace
- ✗ glass full of tiny bubbles of air, which make it white and soft like a sponge

**What really happened:** Donald Stookey discovered glass-ceramics in 1953.  
**Source:** https://en.wikipedia.org/wiki/Glass-ceramic

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 38. `CHE-1955-MAN-MADE-DIAMOND`

*chemistry · discovery 1955 · puzzle written as of 1913 · why audited: random 20%*

**Puzzle:** Diamond and graphite are both pure carbon. Calculations suggest diamond is the stable form only at enormous pressures. Many attempts to make diamonds by heating carbon in molten iron and quenching it have been reported, but none confirmed.

**Question:** How might diamonds be made reliably?

- ✅ **Correct:** squeeze graphite to tens of thousands of atmospheres while hot, in a molten metal that helps the carbon rearrange
- ✗ heat pure carbon in an electric arc as hot as possible, without any pressure, and let it cool slowly over many weeks
- ✗ dissolve carbon in strong acids and let crystals of diamond form as the acid evaporates
- ✗ it is impossible, since diamonds form only over millions of years deep in the earth

**What really happened:** General Electric (Hall, Bundy et al.) synthesised diamond in 1954 to 1955 at about 100,000 atm with metal catalysts.  
**Source:** https://en.wikipedia.org/wiki/Synthetic_diamond

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 39. `CHE-1957-SECOND-MESSENGER-INSIDE`

*chemistry · discovery 1957 · puzzle written as of 1913 · why audited: random 20%*

**Puzzle:** The adrenal substance poured into the blood in fright makes the liver give out sugar within seconds. It is thought to act on the surface of liver cells, yet the sugar is set free by ferments deep inside them.

**Question:** How might a substance outside the cell act on ferments inside it?

- ✅ **Correct:** it makes the cell form a small second substance within, which carries the message to the ferments
- ✗ it passes into the cell and itself breaks down the stored sugar there
- ✗ it squeezes the cell, so that its stored sugar is pressed out into the blood like water from a sponge
- ✗ it acts on the nerves of the liver, which then set the sugar free

**What really happened:** Earl Sutherland discovered cyclic AMP as a second messenger in 1957 to 1958.  
**Source:** https://en.wikipedia.org/wiki/Earl_Wilbur_Sutherland_Jr.

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 40. `CHE-1959-COPPER-RESTORES-PALLADIUM`

*chemistry · discovery 1959 · puzzle written as of 1913 · why audited: random 20%*

**Puzzle:** Solutions of palladium salts turn the gas ethylene into acetaldehyde, but the palladium is itself turned to metal, so that each ounce of costly palladium makes only a little product. Copper salts are turned back to their higher state by air, and can take metals into solution.

**Question:** How might the palladium reaction be made cheap?

- ✅ **Correct:** add a copper compound and blow in air, restoring the palladium
- ✗ use much more palladium, since the product sells for far more than the metal itself costs
- ✗ use the metal left behind as the starting palladium for the next batch
- ✗ use gold in place of palladium, since it is found more often in nature

**What really happened:** Jürgen Smidt and colleagues at Wacker Chemie developed the process in 1956 to 1959.  
**Source:** https://en.wikipedia.org/wiki/Wacker_process

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 41. `CHE-1962-JELLYFISH-GLOW-WAITS-FOR-CALCIUM`

*chemistry · discovery 1962 · puzzle written as of 1960 · why audited: random 20%*

**Puzzle:** Glowing animals such as fireflies make light by an enzyme acting on a small fuel molecule with oxygen, and a cold extract holding the enzyme, mixed with a boiled extract holding the fuel, lights up. For a glowing jellyfish of the Pacific coast this test fails. Its extract, made with a substance that binds calcium, stays dark, but it flashes brightly as soon as sea water is added, even with little oxygen present.

**Question:** What might be found to make the light?

- ✅ **Correct:** a single protein that holds its fuel and oxygen bound ready inside it, and gives off its flash as soon as calcium from the sea water joins it
- ✗ glowing bacteria living in the jellyfish's tissues, which wake and shine when they meet the salt of the sea
- ✗ a small fuel molecule that burns with the oxygen in sea water by itself, wholly unaided
- ✗ sunlight stored in the jellyfish's skin by day, which sea water sets free again as a glow

**What really happened:** Osamu Shimomura and colleagues isolated aequorin in 1962, a protein that emits light when it binds calcium.  
**Source:** https://en.wikipedia.org/wiki/Aequorin

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 42. `CHE-1962-PULSED-WATER-TURNS-BLUE`

*chemistry · discovery 1962 · puzzle written as of 1961 · why audited: random 20%*

**Puzzle:** A pulse of fast electrons lasting about two millionths of a second is fired from an accelerator into very pure water, and a beam of light through the water records its absorption at each wavelength just afterwards. Chemical evidence suggests that irradiated water briefly holds a strong reducing agent carrying a negative charge, whose reactions depend on the salts present.

**Question:** What might the absorption record show in the moments after the pulse?

- ✅ **Correct:** an intense broad band in the red and near infrared, peaking near 700 nanometres and gone within microseconds
- ✗ the absorption of plain water and little else, every product of the pulse being far too short-lived for any beam to catch
- ✗ a sharp narrow line deep in the ultraviolet that lingers for hours
- ✗ a band in the red that stays for days, the water turning permanently coloured

**What really happened:** Edwin Hart and Jack Boag found in 1962 that pulsed water shows a broad red absorption from the short-lived hydrated electron.  
**Source:** https://en.wikipedia.org/wiki/Solvated_electron

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 43. `CHE-1963-CHAIN-GROWN-ON-BEADS`

*chemistry · discovery 1963 · puzzle written as of 1958 · why audited: random 20%*

**Puzzle:** Short protein chains can be made by joining amino acids one at a time, but after each step the product must be separated from the leftover reagents by crystallising or extracting it, and part of it is lost every time. A chain of twenty units is beyond reach. Insoluble resins in the form of small beads are used to separate substances by holding some and letting others wash through.

**Question:** How might long chains be built with little loss?

- ✅ **Correct:** fix the first amino acid to insoluble resin beads and add each next unit in turn, washing away the excess, then cut the chain free
- ✗ mix all the amino acids at once in the right proportions and let them join, since they will fall into the right order of their own accord
- ✗ purify the product after each step by boiling it away under low pressure, since the chains turn to vapour unchanged
- ✗ build the chain in a strong acid that keeps every product dissolved, so the products are separated only once, at the last step

**What really happened:** Bruce Merrifield introduced solid-phase peptide synthesis in 1963.  
**Source:** https://en.wikipedia.org/wiki/Peptide_synthesis

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 44. `CHE-1964-SHORT-BOND-HOLDS-CHLORINES-ECLIPSED`

*chemistry · discovery 1964 · puzzle written as of 1961 · why audited: random 20%*

**Puzzle:** In the ion holding two rhenium atoms and eight chlorines, X-rays show the two rhenium atoms only 2.24 Ångström apart, much closer than in rhenium metal, with four chlorines on each. The chlorines on one atom lie straight opposite those on the other, though turning one set halfway round would keep them further apart. Each rhenium has four electrons of its outer d shell to spare.

**Question:** What might explain this shape?

- ✅ **Correct:** a quadruple bond between the two rhenium atoms, whose fourth part forms only when the chlorines face one another
- ✗ a single bond between the two rhenium atoms, pulled short by the charge of the ion, the chlorines being held facing each other by the packing of the crystal
- ✗ chlorines bridging the two metals and holding them, the metal atoms being unbonded
- ✗ a double bond, made short by the small size of the rhenium atoms

**What really happened:** F. Albert Cotton explained the Re2Cl8(2-) ion by a quadruple metal-metal bond in 1964.  
**Source:** https://en.wikipedia.org/wiki/Quadruple_bond

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 45. `CHE-1965-CLOUDY-SOLUTION-STRONG-FIBRE`

*chemistry · discovery 1965 · puzzle written as of 1962 · why audited: random 20%*

**Puzzle:** Chemists are seeking a light, stiff fibre to strengthen tyres. A new polyamide built of rigid, rod-shaped chains dissolves only in special solvents, giving a solution that is cloudy and thin rather than clear and thick, as solutions of such substances usually are. Cloudy solutions are usually thrown away as spoiled.

**Question:** What might happen if the cloudy solution is spun into fibre?

- ✅ **Correct:** the chains line up as it flows, giving a fibre far stronger and stiffer for its weight than nylon or steel
- ✗ it clogs the spinner at once, since a cloudy solution is full of solid dirt that blocks the fine holes of the spinner
- ✗ it gives a weak, brittle fibre, since rigid chains hold together only feebly
- ✗ it gives a fibre that dissolves in water, since the chains keep the solvent

**What really happened:** Stephanie Kwolek discovered in 1965 that liquid-crystalline aramid solutions spin into very strong fibres.  
**Source:** https://en.wikipedia.org/wiki/Stephanie_Kwolek

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 46. `CHE-1965-METAL-HOLDS-NITROGEN-WHOLE`

*chemistry · discovery 1965 · puzzle written as of 1962 · why audited: random 20%*

**Puzzle:** Nitrogen gas is so inert that it is thought to join no metal compound under ordinary conditions. A salt of ruthenium holding ammonia, treated with hydrazine in water, gives a new stable salt whose analysis shows two nitrogen atoms more than its five ammonias account for. Its infrared spectrum shows a strong band near the frequency at which the nitrogen molecule itself vibrates.

**Question:** What might the new salt contain?

- ✅ **Correct:** a whole nitrogen molecule bound by one end to the metal, its triple bond kept but weakened
- ✗ two separate nitrogen atoms each bound to the metal by itself, the bond between the two atoms having broken when they joined it
- ✗ a molecule of hydrazine still bound to the metal, with all the hydrogen atoms it held at the start
- ✗ a nitride of ruthenium mixed into the crystal of the old salt, holding its nitrogen as atoms

**What really happened:** Albert Allen and Caesar Senoff reported the first dinitrogen complex, [Ru(NH3)5N2]2+, in 1965.  
**Source:** https://en.wikipedia.org/wiki/Transition_metal_dinitrogen_complex

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 47. `INV-1882-BALANCED-ARMS-ACROSS-THE-FIRTH`

*invention/engineering · discovery 1882 · puzzle written as of 1880 · why audited: random 20%*

**Puzzle:** A railway bridge must cross a firth about a mile wide and two hundred feet deep, high enough for tall-masted ships to pass. A suspension bridge planned for the crossing was abandoned after a high girder bridge nearby blew down in a gale with a train on it. Steel can now be made cheaply in large amounts.

**Question:** What form of bridge might carry heavy trains safely across?

- ✅ **Correct:** great steel arms built out each way from three towers on piers, balancing one another, joined by short spans hung between their tips
- ✗ a single suspension span hung from chains across the whole firth, made so light that the wind passes through it freely and leaves it unharmed
- ✗ a great timber arch springing from shore to shore in one span, since well-seasoned timber, kept dry, stands the wind far better than any metal can
- ✗ a long row of brick arches on piers, since a bridge of brick is far too heavy for any wind to move

**What really happened:** John Fowler and Benjamin Baker's balanced-cantilever design for the Forth Bridge was adopted in 1882.  
**Source:** https://en.wikipedia.org/wiki/Forth_Bridge

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 48. `INV-1887-SIDEWAYS-GROOVE-ON-DISC`

*invention/engineering · discovery 1887 · puzzle written as of 1880 · why audited: random 20%*

**Puzzle:** The talking machine records sound as dents pressed up and down into tinfoil wrapped on a turning cylinder. Each record is made one at a time by speaking into the machine, the foil wears out after a few playings, and no copies can be made from it.

**Question:** How might many lasting copies of one recording be made?

- ✅ **Correct:** cut the sound as a sideways wavy groove in a spiral on a flat disc, from which a metal mould can press many copies
- ✗ record the sound as spots of light on a long strip of glass, which a second beam of light reads and turns back into sound
- ✗ press the tinfoil more deeply with a heavier needle, since deeper dents in the foil can be copied by tracing them by hand
- ✗ keep the voice in a sealed tube of air under pressure, which repeats the sound each time the tube is opened at one end

**What really happened:** Emile Berliner patented the gramophone with lateral-cut disc records in 1887.  
**Source:** https://en.wikipedia.org/wiki/Gramophone_record

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 49. `INV-1891-CALLER-WORKS-THE-SWITCH`

*invention/engineering · discovery 1891 · puzzle written as of 1880 · why audited: random 20%*

**Puzzle:** Every telephone call is joined by an operator at a switchboard, who must hear the number, find the line and plug it in. As towns grow, the boards become huge, calls are slow and mistakes are common. Electric magnets can be made to step a toothed wheel round one notch for each pulse of current.

**Question:** How might calls be joined without any operator?

- ✅ **Correct:** let the caller send a train of current pulses for each figure of the number, which step a switch at the exchange round to the wanted line
- ✗ let the caller speak the number into a phonograph at the exchange, which hears the figures and closes the right contacts by itself
- ✗ join every telephone in the town by its own wire to every other, so that the caller only turns a handle to choose the line wanted
- ✗ let one great magnet at the exchange swing all the lines together, so that every telephone in the town rings at once and the wanted one answers

**What really happened:** Almon Strowger patented the automatic step-by-step telephone exchange in 1891.  
**Source:** https://en.wikipedia.org/wiki/Almon_Brown_Strowger

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 50. `INV-1892-IRON-RODS-IN-CONCRETE`

*invention/engineering · discovery 1892 · puzzle written as of 1875 · why audited: random 20%*

**Puzzle:** Concrete is very strong when squeezed but cracks easily when it is pulled, so a concrete beam fails on its lower face when loaded. Iron is strong when pulled and expands with heat almost exactly as concrete does.

**Question:** How might concrete be made fit for long beams?

- ✅ **Correct:** set iron bars in the concrete where the beam is pulled, to bear the pull
- ✗ make the beams far deeper and heavier, so the concrete is only ever squeezed
- ✗ mix straw or hair into the concrete, as builders once did long ago with clay and plaster
- ✗ use cast iron beams alone and give up concrete for anything but walls

**What really happened:** François Hennebique patented his reinforced concrete system in 1892.  
**Source:** https://en.wikipedia.org/wiki/Fran%C3%A7ois_Hennebique

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 51. `INV-1894-PRISMS-FOLD-THE-GLASS`

*invention/engineering · discovery 1894 · puzzle written as of 1890 · why audited: random 20%*

**Puzzle:** Field glasses of the usual kind use a weak negative eyepiece that gives an upright image but a narrow field and low power, and a stronger telescope with a positive eyepiece needs either extra lenses to turn the upside-down image upright or a long tube. Two right-angled glass prisms can reflect light wholly inside themselves, turning an image over and reversing it, while sending the light back and forth along a short path. Rounded objects seen through glasses look flat, because the two eyes are only a few inches apart.

**Question:** How might a short, powerful field glass with a wide view be built?

- ✅ **Correct:** fold the light path through prisms that set the image upright, with the big lenses spaced wider than the eyes
- ✗ use the stronger positive eyepiece with the image left upside down, since the eye and brain soon learn to set it the right way up again after a short time of use
- ✗ make the tube of light metal and very long, since only a long tube can give high power, and carry it on a stand, as sailors carry a spyglass
- ✗ grind the weak negative eyepiece much stronger, since its narrow field and low power come only from its being made too weak

**What really happened:** Ernst Abbe and the Zeiss works produced prism binoculars in 1894, with erecting prisms and widely spaced objectives.  
**Source:** https://en.wikipedia.org/wiki/Binoculars

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 52. `INV-1897-BEAM-WRITES-ON-A-SCREEN`

*invention/engineering · discovery 1897 · puzzle written as of 1896 · why audited: random 20%*

**Puzzle:** Alternating currents and the currents of electric waves change too fast for any galvanometer to follow, since the needle and mirror are too heavy. Cathode rays in a glass tube are bent by a magnet and make glass or certain powders glow where they strike. They have almost no weight.

**Question:** How might a very rapidly changing current be made visible?

- ✅ **Correct:** pass a narrow beam of cathode rays through the field of a coil carrying the current, so its glowing spot on a screen traces each change
- ✗ use a galvanometer with a much lighter needle and mirror, since a light enough needle follows changes of a million times a second or more
- ✗ pass the current through a thin wire, whose glow brightens and dims at once with each change, so the eye can follow it
- ✗ pass the current through a vessel of water, whose bubbles of gas form and vanish in step with each change of the current

**What really happened:** Karl Ferdinand Braun built the cathode-ray tube oscilloscope in 1897.  
**Source:** https://en.wikipedia.org/wiki/Cathode-ray_tube

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 53. `INV-1897-SCREWS-TURN-IN-HOLLOWS`

*invention/engineering · discovery 1897 · puzzle written as of 1895 · why audited: random 20%*

**Puzzle:** The first boat driven by a steam turbine, with a single small screw turning more than two thousand times a minute, made far less speed than was reckoned, its screw seeming to churn the water. Watched in a test trough, a model screw turning fast is seen to make hollow spaces of vapour behind its blades, where the pressure falls very low.

**Question:** How might the boat be made fast?

- ✅ **Correct:** fit several screws on three shafts, each turning slower with more blade area so the pressure on the blades stays higher
- ✗ make the one screw turn faster still, so that its blades pass through the water before the hollow spaces of vapour have time to form behind them
- ✗ make the screw blades far thinner and sharper, so that they cut cleanly through the water and leave the hollows behind them too small to matter
- ✗ set the screw at the bow, so that it pulls the boat along instead of pushing

**What really happened:** Charles Parsons identified propeller cavitation on Turbinia and cured it with three shafts of propellers; she reached 34 knots in 1897.  
**Source:** https://en.wikipedia.org/wiki/Turbinia

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 54. `INV-1899-WINGS-TWISTED-TO-ROLL`

*invention/engineering · discovery 1899 · puzzle written as of 1896 · why audited: random 20%*

**Puzzle:** Gliders are kept level by the pilot swinging his body to shift the weight, which serves for small machines in light winds but fails in gusts, and a gliding pioneer has just been killed when his glider stalled and fell. Soaring birds may be seen to twist the tips of their wings to recover their balance. A long open cardboard box held at its ends can be twisted so that its two ends slope in opposite senses.

**Question:** How might a larger machine be balanced from side to side?

- ✅ **Correct:** twist the wing tips in opposite senses with cords, raising the lift on one side and lowering it on the other
- ✗ hang a heavy weight on a long pendulum below the machine, which swings to the low side and so always brings the wings back level again, in every gust
- ✗ set the wings tilted sharply upward from the middle, in so steep a V that the machine rights itself unaided at once, however strong the gust may be
- ✗ make the wings much shorter and stiffer, so that a gust finds less wing to push and leaves the whole machine level

**What really happened:** Wilbur and Orville Wright controlled roll by warping (twisting) the wings in opposite senses, first on a kite in 1899.  
**Source:** https://en.wikipedia.org/wiki/Wing_warping

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 55. `INV-1900-ARC-ON-THE-METAL`

*invention/engineering · discovery 1900 · puzzle written as of 1875 · why audited: random 20%*

**Puzzle:** Steel is melted in furnaces heated by burning gas or coal, which brings sulphur into the metal and cannot reach the highest heats. An electric arc between carbon rods gives the greatest heat known, and cheap power is now made by dynamos.

**Question:** How might steel be melted cleanly with electricity?

- ✅ **Correct:** strike arcs from carbon rods straight onto the metal itself
- ✗ heat the outside of a closed iron pot with very many bright electric lamps
- ✗ pass a current through coal, and burn the coal more fiercely
- ✗ run a current along iron wires coiled around the furnace walls

**What really happened:** Paul Héroult built the first successful direct-arc steel furnace in 1900.  
**Source:** https://en.wikipedia.org/wiki/Electric_arc_furnace

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 56. `INV-1903-ROCKET-NEEDS-NO-AIR`

*invention/engineering · discovery 1903 · puzzle written as of 1899 · why audited: random 20%*

**Puzzle:** Powder rockets are used for signals and lifesaving lines, and some writers dream of travel to other worlds. It is commonly said that a rocket moves by pushing against the air behind it, and so could not work in the empty space above the air. Every action has an equal and opposite reaction.

**Question:** Could a rocket travel through empty space, and how fast?

- ✅ **Correct:** yes, by the push of its own escaping gas; its final speed grows with the speed of the gas and with how much of its weight is fuel
- ✗ impossible, since it moves only by pushing against the air, so it would stop at once when it passed beyond the very top of all the atmosphere
- ✗ yes, but it is always slower than its gas leaves it, however much fuel it carries, so it would stay bound to the earth
- ✗ yes, but only for an instant, since in empty space the gas would freeze inside it and the rocket would stop burning

**What really happened:** Konstantin Tsiolkovsky published the rocket equation and the case for rockets in space in 1903.  
**Source:** https://en.wikipedia.org/wiki/Tsiolkovsky_rocket_equation

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 57. `INV-1904-ENDLESS-PLATE-TRACK`

*invention/engineering · discovery 1904 · puzzle written as of 1875 · why audited: random 20%*

**Puzzle:** Steam traction engines sink into soft fields and mud, for their whole weight rests on the small patch where each wheel touches the ground. Wider wheels help only a little and make the engine clumsy.

**Question:** How might heavy machines cross soft ground?

- ✅ **Correct:** lay an endless chain of flat plates under the wheels to roll along
- ✗ make the wheels much larger and heavier, so that they can roll easily over the soft places
- ✗ fit the wheels with long spikes of iron, which grip deep into the mud
- ✗ lay a road of timber planks before the engine as it goes along

**What really happened:** Benjamin Holt tested a continuous-track tractor in 1904; Hornsby had built tracked machines in Britain in 1904 to 1905.  
**Source:** https://en.wikipedia.org/wiki/Continuous_track

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 58. `INV-1905-PUMP-AND-TURBINE-IN-ONE-CASE`

*invention/engineering · discovery 1905 · puzzle written as of 1901 · why audited: random 20%*

**Puzzle:** Steam turbines work well only when spinning very fast, but a ship's screw works well only when turning slowly. Toothed gearing for such great power wears quickly and is noisy, and a pump driving water through pipes to a water turbine wastes much power in the pipes. A pump wheel throws liquid outward, and liquid flowing through a turbine wheel turns it.

**Question:** How might the power be passed to the screw at a lower speed?

- ✅ **Correct:** two bladed wheels facing each other in one closed case of oil, one on each shaft, the oil flung by the first driving the second
- ✗ join the turbine to the screw by a long shaft of spring steel, which twists, and lets the screw turn more slowly
- ✗ drive the screw by a belt of leather running on two wheels of very different size, as in a mill
- ✗ fit the screw directly to the turbine shaft and make the screw blades very small

**What really happened:** Hermann Föttinger patented the hydrodynamic transmission, ancestor of the fluid coupling and torque converter, in 1905.  
**Source:** https://en.wikipedia.org/wiki/Hermann_F%C3%B6ttinger

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 59. `INV-1906-FINE-WIRE-ON-A-CRYSTAL`

*invention/engineering · discovery 1906 · puzzle written as of 1899 · why audited: random 20%*

**Puzzle:** Electric waves can be caught on a wire aerial, but the currents they set up change direction far too fast to move a telephone receiver. The usual detector is a tube of metal filings that must be tapped after each signal, and it cannot reproduce speech. Some contacts between metals and certain minerals are found to pass current more easily one way than the other.

**Question:** How might a simple, steady detector be made?

- ✅ **Correct:** press a fine wire lightly against a crystal of such a mineral, so the rapid currents pass mostly one way and the telephone can follow them
- ✗ press a thick copper plate firmly against a sheet of glass, since glass passes rapid currents in one direction only when it is pressed hard enough
- ✗ coil the aerial wire round a bar of soft iron, so the iron grows hot with each wave and its heat then moves the plate of the telephone directly
- ✗ pass the rapid currents through a tube of salt water, which turns them into a steady current by slowly breaking the water into gas

**What really happened:** Greenleaf Whittier Pickard patented the silicon crystal detector in 1906, following Jagadish Chandra Bose's work.  
**Source:** https://en.wikipedia.org/wiki/Crystal_detector

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 60. `INV-1906-GRID-AMPLIFIER`

*invention/engineering · discovery 1906 · puzzle written as of 1904 · why audited: random 20%*

**Puzzle:** A glass bulb holding a heated filament and a metal plate lets electric current pass only from plate to filament, and so can detect wireless waves. But the signals received from distant stations remain very weak, and no means of strengthening them is known.

**Question:** What improvement might make weak signals stronger?

- ✅ **Correct:** put a third electrode, a mesh, between filament and plate, so a small voltage on it controls a large current
- ✗ use a more sensitive crystal detector, touched by a fine wire, instead of the bulb
- ✗ raise greatly the power of the sending stations, by larger sparks, so their signals arrive stronger
- ✗ use telephone receivers of greater sensitivity, with finer windings, so a small current is heard

**What really happened:** Lee de Forest invented the Audion triode in 1906, the first vacuum tube amplifier.  
**Source:** https://en.wikipedia.org/wiki/Audion

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 61. `INV-1907-CHARGED-WIRES-CLEAN-SMOKE`

*invention/engineering · discovery 1907 · puzzle written as of 1875 · why audited: random 20%*

**Puzzle:** Smelters and acid works pour out fumes of fine dust and acid mist that kill crops for miles, and the particles are too fine to settle or be caught by cloth. Electrified bodies attract light particles, and a highly charged point sends a wind of charged air from it.

**Question:** How might the fine dust and mist be taken from the fumes?

- ✅ **Correct:** pass the fumes between wires and plates charged very highly, so the particles are driven onto the plates
- ✗ build much taller chimneys, so that the fumes are spread over far more country
- ✗ pass the fumes through large bags of fine cloth, which catch the dust and the acid mist before the chimney
- ✗ spray the fumes with water inside the chimney, washing the dust down into a pit

**What really happened:** Frederick Cottrell invented the electrostatic precipitator in 1907.  
**Source:** https://en.wikipedia.org/wiki/Electrostatic_precipitator

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 62. `INV-1908-CLEAR-CELLULOSE-FILM`

*invention/engineering · discovery 1908 · puzzle written as of 1892 · why audited: random 20%*

**Puzzle:** A thick solution can now be made by dissolving wood pulp; squirted through fine holes into acid, it sets into threads of artificial silk. Waxed paper keeps out water but cannot be seen through, and glass is heavy and breaks.

**Question:** What might the same solution give if handled differently?

- ✅ **Correct:** a thin, clear sheet for wrapping, made by forcing it through a narrow slit into acid
- ✗ a hard white mass, like ivory, made by drying it slowly in a warm oven
- ✗ a strong glue for wood, made by boiling it, with lime, until it is thick and dark
- ✗ a fine powder for face cream, made by spraying it into hot dry air

**What really happened:** Jacques Brandenberger invented cellophane in 1908.  
**Source:** https://en.wikipedia.org/wiki/Cellophane

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 63. `INV-1908-STEAM-LEAVES-BY-THE-MIDDLE`

*invention/engineering · discovery 1908 · puzzle written as of 1905 · why audited: random 20%*

**Puzzle:** In a steam engine the steam enters and leaves each end of the cylinder through the same valves. The cool, spent steam passing out chills the cylinder walls and valves at that end, so that part of the fresh steam entering next condenses on them and its heat is lost. A long piston can uncover ports in the cylinder's wall as it reaches the end of its stroke.

**Question:** How might this waste be cut?

- ✅ **Correct:** admit steam at each end, but let it out by openings at mid-length that the piston bares, so the ends stay hot
- ✗ wrap the whole cylinder in a jacket of cold running water, so that the walls stay at one even temperature and the steam then stays dry against them
- ✗ let the spent steam out through the same valves but far faster, so that it is gone too soon to chill the walls at all
- ✗ make the cylinder of thick glass, which takes up hardly any heat from the steam passing through it, hot or cold

**What really happened:** Johann Stumpf developed the uniflow steam engine in 1908.  
**Source:** https://en.wikipedia.org/wiki/Uniflow_steam_engine

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 64. `INV-1910-BULB-BELOW-THE-BOW`

*invention/engineering · discovery 1910 · puzzle written as of 1905 · why audited: random 20%*

**Puzzle:** At high speeds much of a ship's resistance comes from the great wave it raises at its bow. Two sets of waves can cancel where the crest of one meets the trough of the other. Models of ships can be towed along a long basin of water to measure their resistance at different speeds.

**Question:** How might the bow wave be reduced without changing the ship's length?

- ✅ **Correct:** fit a rounded bulb below the waterline at the foot of the bow, which raises its own wave that partly cancels the bow wave
- ✗ make the bow as blunt and broad as possible above the water, since a blunt bow pushes the water aside without raising any wave
- ✗ fit sharp fins along the sides near the waterline, which cut each wave into ripples that carry away little energy
- ✗ make the hull of rough plates rather than smooth ones, since roughness holds the water to the hull and so stops the bow wave

**What really happened:** David W. Taylor introduced the bulbous bow on USS Delaware, designed around 1907-1910.  
**Source:** https://en.wikipedia.org/wiki/Bulbous_bow

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 65. `INV-1910-WATER-SWINGS-AGAINST-THE-ROLL`

*invention/engineering · discovery 1910 · puzzle written as of 1905 · why audited: random 20%*

**Puzzle:** Ships roll heavily when the waves come at the same rate as the ship's own swing from side to side. Heavy weights carried low and keels along the bilges help only a little. Water in a vessel can be made to swing from side to side at a chosen rate, set by the shape of the vessel.

**Question:** How might the rolling be lessened?

- ✅ **Correct:** fit tanks on each side joined at the bottom, so water flows across and lags behind the roll, its weight working against each motion
- ✗ carry loose sand in the hold, which slides across to the low side each time she rolls, and so holds her down there until the waves have passed by
- ✗ make the hull narrower and rounder in the bottom, since a narrow round hull gives the waves less to push against and so rolls far less in a heavy sea
- ✗ fill the double bottom with air, so that she floats higher and rolls less

**What really happened:** Hermann Frahm introduced anti-rolling tanks for ships in 1910.  
**Source:** https://en.wikipedia.org/wiki/Anti-roll_tanks

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 66. `INV-1912-OUTPUT-FED-BACK-TO-GRID`

*invention/engineering · discovery 1912 · puzzle written as of 1910 · why audited: random 20%*

**Puzzle:** The three-electrode valve amplifies weak signals from an aerial a few times when they are applied to its grid and taken from its plate. Faint distant stations are still too weak to hear. Some of the signal in the plate circuit can be passed back to the grid circuit through a coil coupled to both.

**Question:** How might the valve be made to amplify far more?

- ✅ **Correct:** pass part of the amplified plate current back to the grid in step with the signal, so the valve amplifies it again and again
- ✗ pass part of the amplified plate current back to the grid in opposition to the signal, which always multiplies the amplification
- ✗ join many aerials together to the one grid, since a signal grows without limit with the number of aerials
- ✗ remove the grid altogether, since it only holds back the electrons and the valve amplifies better with two electrodes

**What really happened:** Edwin Howard Armstrong invented the regenerative (positive feedback) circuit in 1912.  
**Source:** https://en.wikipedia.org/wiki/Regenerative_circuit

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 67. `INV-1913-GAS-IN-LAMP`

*invention/engineering · discovery 1913 · puzzle written as of 1904 · why audited: random 20%*

**Puzzle:** Lamps with metal filaments run hot and give a good light, but the metal slowly boils away, blackening the bulb and thinning the wire until it breaks. Lamp makers strive for ever more perfect vacua in their bulbs.

**Question:** How might such lamps be made to last longer while burning hotter?

- ✅ **Correct:** fill the bulb with an inactive gas, and wind the filament into a tight coil
- ✗ make the vacuum still more perfect, so the bulb is left entirely empty
- ✗ run the filament cooler, giving up some light for a far longer life
- ✗ make the glass bulb much larger, so that the blackening is spread thin

**What really happened:** Irving Langmuir introduced the gas-filled, coiled-filament tungsten lamp in 1913.  
**Source:** https://en.wikipedia.org/wiki/Irving_Langmuir

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 68. `INV-1913-RUSTLESS-STEEL`

*invention/engineering · discovery 1913 · puzzle written as of 1875 · why audited: random 20%*

**Puzzle:** Steel rusts in damp air and is eaten by fruit juices and acids, so knives must be scoured daily. It has been found that iron alloyed with a good share of chromium resists the attack of acids, though the alloys made so far are too brittle to work.

**Question:** How might a steel that does not rust be made?

- ✅ **Correct:** add a large share of chromium to steel low in carbon, which guards its face with a thin film
- ✗ coat each piece with a thin film of oil or wax, which guards its face, renewed every few weeks
- ✗ quench the steel to make it very hard, so that the rust only slowly bites into it
- ✗ add more carbon to the steel, which makes the metal denser and closes its pores

**What really happened:** Harry Brearley produced stainless steel in 1913; German Krupp engineers patented similar alloys in 1912.  
**Source:** https://en.wikipedia.org/wiki/Stainless_steel

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 69. `INV-1913-TOOTHED-SLIDE-FASTENER`

*invention/engineering · discovery 1913 · puzzle written as of 1893 · why audited: random 20%*

**Puzzle:** A clasp has been shown for fastening boots, made of hooks and eyes drawn together by a sliding piece, but it often springs open and catches. Buttons and laces are slow.

**Question:** How might a sliding fastener be made to hold firmly?

- ✅ **Correct:** use rows of small identical teeth, each with a hollow and a bump, locked by a slider
- ✗ use larger hooks and eyes of heavier steel, which the slider bends shut
- ✗ coat the hooks with a gum that sets once the slider has pressed them
- ✗ replace the slider with a key that is turned to tighten each hook

**What really happened:** Gideon Sundback designed the modern zipper in 1913.  
**Source:** https://en.wikipedia.org/wiki/Zipper

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 70. `INV-1917-RANDOM-TAPE-ADDED-TO-MESSAGE`

*invention/engineering · discovery 1917 · puzzle written as of 1916 · why audited: random 20%*

**Puzzle:** Printing telegraphs send each letter as a group of five marks or spaces punched across a paper tape. A second tape, punched with groups chosen wholly at random by drawing lots, is run through the machine together with the message, and at each of the five places the machine sends a mark where the two tapes differ and a space where they agree. At the receiving end a copy of the random tape is run in step with the incoming signal in the same way.

**Question:** What might this arrangement give?

- ✅ **Correct:** the original text printed out once more for the receiver, while anyone lacking that tape sees a meaningless jumble if each tape serves only once
- ✗ a jumble at the receiver too, since combining the signal with the random tape a second time doubles the disorder
- ✗ a secret writing that a careful clerk could break within days, the groups betraying how often each letter occurs
- ✗ a doubled message, both tapes printing out side by side so that errors of the line can be put right

**What really happened:** Gilbert Vernam's 1917 teleprinter cipher combined message and key tapes; with a random one-time key it is unbreakable.  
**Source:** https://en.wikipedia.org/wiki/One-time_pad

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 71. `INV-1918-WIRED-WHEELS-STEP-AT-EACH-LETTER`

*invention/engineering · discovery 1918 · puzzle written as of 1916 · why audited: random 20%*

**Puzzle:** A machine like a typewriter has its keys wired to a row of lamps through a wheel whose two faces each carry twenty-six contacts, joined inside the wheel by wires in a scrambled order, so that each key lights the lamp of some other letter. The wheel turns one step after every press of a key, and three such wheels stand side by side, each turning one step whenever its neighbour completes a turn.

**Question:** What might happen when the same letter is typed many times over?

- ✅ **Correct:** a different letter lights at nearly every press, the sequence repeating only after many thousands of presses
- ✗ the same substitute lights at every press, the scrambled wiring fixing one letter in the place of each key on the board
- ✗ the letters of the alphabet light in their plain order, one after another, the steps undoing the scramble
- ✗ the typed letter itself lights again at every second press, the scrambles of the three wheels cancelling in pairs

**What really happened:** Rotor cipher machines (Scherbius 1918, later Enigma) step wired wheels at each key press, giving a substitution with a very long period.  
**Source:** https://en.wikipedia.org/wiki/Rotor_machine

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 72. `INV-1922-COLD-FROM-A-FLAME-NO-PUMP`

*invention/engineering · discovery 1922 · puzzle written as of 1918 · why audited: random 20%*

**Puzzle:** In the absorption cold machine, a flame drives ammonia gas out of its solution in water at high pressure. The ammonia is cooled to a liquid, evaporates in the cold box at low pressure, and is taken up by the water again, and a pump must force the solution back into the boiler against the higher pressure. A liquid evaporates into a space filled with another gas just as it would into an empty space, at the pressure of its own vapour alone.

**Question:** How might such a machine be built with no pump or other moving part?

- ✅ **Correct:** fill the circuit with a light gas that the water leaves undissolved, so the pressure is the same everywhere and the ammonia evaporates into that gas
- ✗ leave out the water entirely, since pure ammonia driven off by the flame cools itself again in the cold box and so returns to the boiler of its own accord
- ✗ set the cold box high above the boiler, so that the liquid ammonia falls back of its own weight with force enough to raise the pressure
- ✗ warm the cold box with the flame as well as the boiler, since the ammonia then evaporates faster and takes up more heat

**What really happened:** Baltzar von Platen and Carl Munters invented the pumpless absorption refrigerator, with hydrogen as a pressure-equalising gas, in 1922.  
**Source:** https://en.wikipedia.org/wiki/Absorption_refrigerator

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 73. `INV-1923-CANCELLING-THE-VALVE-FEEDBACK`

*invention/engineering · discovery 1923 · puzzle written as of 1922 · why audited: random 20%*

**Puzzle:** Radio amplifiers built from several triode stages, each tuned to the incoming wave, tend to break into a howl of their own, because the small capacitance between grid and plate inside each valve feeds part of the output back to the input. A small adjustable capacitor can be wired from an extra coil winding, wound the reverse way, back to the grid, feeding back a signal opposite in phase to the one leaking through the valve.

**Question:** What might happen when the small capacitor is set to match the valve's own grid-plate capacitance?

- ✅ **Correct:** it amplifies steadily without howling, the two fed-back signals cancelling
- ✗ it howls louder than before, the extra capacitor doubling the signal that is fed back to the grid
- ✗ everything falls silent, the cancelling counterpart obliterating desired transmissions alongside howling
- ✗ it amplifies a hundred times more than before, each stage now feeding itself into a runaway gain

**What really happened:** Louis Hazeltine showed in 1923 that an equal and opposite feedback through a small capacitor neutralizes triode amplifiers.  
**Source:** https://en.wikipedia.org/wiki/Neutrodyne

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 74. `INV-1923-WIND-SPUN-ROTOR`

*invention/engineering · discovery 1923 · puzzle written as of 1919 · why audited: random 20%*

**Puzzle:** Aeroplanes fall when they fly too slowly, since their wings lose lift. A windmill turns of itself when air flows through it. Rotating wings tried so far have rolled the machine over, because the blade moving forward meets the air faster than the blade moving back and lifts more.

**Question:** How might a machine fly safely at very low speeds?

- ✅ **Correct:** use a large rotor left free of the engine and spun by the air flowing up through it, its blades hinged so they can rise and fall
- ✗ use a large rotor driven by the engine at great speed, its blades fixed rigidly, since only a rotor driven by an engine can lift any machine
- ✗ use very small wings that flap like a bird's, worked by the engine, since flapping gives lift at any speed at all, even when standing still
- ✗ use a gas bag above ordinary wings, since gas alone keeps a heavy machine up at low speed without any loss of control

**What really happened:** Juan de la Cierva flew his autogiro with an unpowered rotor and flapping hinges in 1923.  
**Source:** https://en.wikipedia.org/wiki/Autogyro

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 75. `INV-1927-REVERSED-RETURN-AMPLIFIER`

*invention/engineering · discovery 1927 · puzzle written as of 1915 · why audited: random 20%*

**Puzzle:** Long telephone lines need many tube repeaters in a row. Each repeater distorts the speech a little and its gain drifts as the tubes age, so that after many repeaters speech becomes garbled.

**Question:** How might amplifiers be made steady and free of distortion?

- ✅ **Correct:** return a share of the output, reversed, to the input, trading spare gain for steadiness
- ✗ select only the most perfect tubes by careful testing of each one
- ✗ run the tubes cooler, which slows their ageing and holds their gain steady over many years
- ✗ place the repeaters farther apart, so there are fewer in each line

**What really happened:** Harold Black invented the negative-feedback amplifier in 1927.  
**Source:** https://en.wikipedia.org/wiki/Harold_Stephen_Black

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 76. `INV-1928-CLICK-FOR-EACH-PARTICLE`

*invention/engineering · discovery 1928 · puzzle written as of 1925 · why audited: random 20%*

**Puzzle:** A charged particle passing through a gas leaves a trail of a few charged molecules. With a high enough voltage, each freed electron gains enough energy to free others, so the charge multiplies. Counters with a fine point inside a metal tube can count particles, but they are unreliable and count only those entering a small space near the point.

**Question:** How might a reliable counter for every particle that crosses a tube be made?

- ✅ **Correct:** stretch a fine wire along a gas-filled tube held near breakdown voltage, so each particle inside sets off a brief full discharge
- ✗ fill the tube with water instead of gas, since water stops every particle and gives a flash of light that the eye can count from outside
- ✗ remove all gas from the tube, since a particle crossing an empty tube makes a much larger pulse than one crossing a tube full of gas
- ✗ connect the wire to batteries of merely several volts, since feeble voltages prevent charge spreading and register particles distinctly

**What really happened:** Hans Geiger and Walther Müller introduced the Geiger-Müller counter in 1928.  
**Source:** https://en.wikipedia.org/wiki/Geiger%E2%80%93M%C3%BCller_tube

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 77. `INV-1928-IRON-COATED-STRIP`

*invention/engineering · discovery 1928 · puzzle written as of 1900 · why audited: random 20%*

**Puzzle:** A machine has been made that records the voice as magnetism along a steel wire drawn past a coil. The wire is heavy, tangles and snaps, and cannot easily be cut and joined.

**Question:** How might the recording be made lighter and easy to cut and join?

- ✅ **Correct:** coat a long strip of paper or film with a fine powder of iron, held by a glue
- ✗ use a thicker steel wire, which tangles and snaps less easily
- ✗ record on wax cylinders with a magnet in place of a needle
- ✗ record the voice on glass plates as pictures of its waves

**What really happened:** Fritz Pfleumer invented magnetic tape (iron oxide on paper) in 1928.  
**Source:** https://en.wikipedia.org/wiki/Fritz_Pfleumer

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 78. `INV-1928-STRETCHED-WIRE-BEAMS`

*invention/engineering · discovery 1928 · puzzle written as of 1913 · why audited: random 20%*

**Puzzle:** Concrete beams strengthened with steel rods still crack on the side that is pulled under load, and long bridges need very deep, heavy beams. Very strong steel wire is now made, much stronger than common rods.

**Question:** How might concrete beams carry far more without cracking?

- ✅ **Correct:** stretch strong steel wires through them and lock them, squeezing the concrete before any load comes
- ✗ add many more ordinary steel rods, set much more closely together near the lower face of each long beam
- ✗ incorporate additional lime throughout the concrete, permitting slight bending before cracking
- ✗ face the lower side of each beam with sheets of rubber, which take up the pull

**What really happened:** Eugène Freyssinet patented prestressed concrete in 1928.  
**Source:** https://en.wikipedia.org/wiki/Prestressed_concrete

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 79. `INV-1931-CIRCLING-PARTICLE-BOOST`

*invention/engineering · discovery 1931 · puzzle written as of 1927 · why audited: random 20%*

**Puzzle:** To break atomic nuclei, charged particles must be given energies of millions of volts, but such voltages spark across and wreck insulators. A charged particle in a steady magnetic field moves in a circle, and the time for one circuit does not depend on its speed.

**Question:** How might particles be given very high energies without very high voltages?

- ✅ **Correct:** make them circle in a magnet, pushed by an alternating voltage on every turn
- ✗ build ever taller towers of insulators so that the full million volts can be held at once quite safely
- ✗ use only the particles thrown off by radium, since they already have the energy needed
- ✗ cool the gas of particles until it is very dense, so that they strike with more force

**What really happened:** Ernest Lawrence and M. Stanley Livingston built the first cyclotron in 1931.  
**Source:** https://en.wikipedia.org/wiki/Cyclotron

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 80. `INV-1932-RADIO-BEAM-LANDING`

*invention/engineering · discovery 1932 · puzzle written as of 1913 · why audited: random 20%*

**Puzzle:** Flying machines that lose sight of the ground in fog cannot find the landing field and often crash. A wireless aerial can be made to send more strongly in one direction than another, and two such aerials can send different signals side by side.

**Question:** How might a pilot find the landing field in fog?

- ✅ **Correct:** follow a narrow wireless beam from the field, hearing one signal to the left of it and another to the right
- ✗ fly very low and slowly, looking down through the fog for the lights of the field
- ✗ fire rockets from the field at regular times, which the pilot can see in the fog
- ✗ carry a long rope weighted at its end, which bumps along the ground near the field to warn the pilot when he is low

**What really happened:** The Lorenz beam approach system came into use from 1932.  
**Source:** https://en.wikipedia.org/wiki/Lorenz_beam

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 81. `INV-1933-MOULD-SHAKEN-AS-METAL-FREEZES`

*invention/engineering · discovery 1933 · puzzle written as of 1930 · why audited: random 20%*

**Puzzle:** Molten metal is cast into separate moulds, and each ingot must then be reheated and rolled. Attempts to cast metal endlessly, pouring it into an open water-cooled mould and drawing the frozen strand out of its bottom, fail because the thin frozen skin sticks to the mould wall and tears, letting liquid metal break out.

**Question:** How might the sticking be overcome?

- ✅ **Correct:** move the water-cooled mould up and down a little as the strand is drawn, freeing the skin from the wall at each stroke
- ✗ heat the walls of the mould red hot, so that the metal stays liquid against them, the strand freezing only after it has left the mould
- ✗ draw the strand out many times faster, so that the frozen skin is gone from the mould before it has time to stick to the wall
- ✗ line the mould with thick felt soaked in water, which turns to steam as the metal touches it and so lifts the skin from the wall

**What really happened:** Siegfried Junghans patented the oscillating water-cooled mould for the continuous casting of metals in 1933.  
**Source:** https://en.wikipedia.org/wiki/Continuous_casting

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 82. `INV-1934-ELECTRON-AVALANCHE-LIGHT`

*invention/engineering · discovery 1934 · puzzle written as of 1913 · why audited: random 20%*

**Puzzle:** Light falling on certain metals frees electrons from them, but from very faint light the current is far too small to measure. An electron striking a metal plate hard can knock out several more electrons.

**Question:** How might very faint light be detected?

- ✅ **Correct:** let the freed electrons strike a series of plates, each blow knocking out more, so their number grows a millionfold
- ✗ gather the faint light over many long hours on a photographic plate, and then look at the plate carefully under a strong lens
- ✗ make the metal surface far larger, so that it catches more of the faint light at once
- ✗ warm the metal so that it frees electrons more easily when the faint light falls on it

**What really happened:** Photomultipliers were developed in the mid-1930s by Kubetsky, by Iams and Salzberg (1935), and by Zworykin's group.  
**Source:** https://en.wikipedia.org/wiki/Photomultiplier_tube

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 83. `INV-1935-ECHO-DETECTION`

*invention/engineering · discovery 1935 · puzzle written as of 1900 · why audited: random 20%*

**Puzzle:** It has been shown that electric waves, like light, are reflected by metal surfaces. Ships at sea are often unable to see one another at night or in fog, and collisions are common.

**Question:** How might a ship detect another at great distance in darkness or fog?

- ✅ **Correct:** send out short pulses of electric waves and receive their echoes from the object, timing them to find its distance
- ✗ listen for the noise of its engines with large sound mirrors or underwater microphones, and judge its distance by loudness
- ✗ detect the heat it gives off at a distance with very sensitive electric thermometers
- ✗ detect the disturbance its iron causes in the earth's magnetic field

**What really happened:** Robert Watson-Watt demonstrated radar detection of aircraft in 1935.  
**Source:** https://en.wikipedia.org/wiki/History_of_radar

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 84. `INV-1938-ROLLING-BALL-PEN`

*invention/engineering · discovery 1938 · puzzle written as of 1875 · why audited: random 20%*

**Puzzle:** Steel pens must be dipped every few words, and pens that hold their own ink leak and blot. The thick inks that printers use dry at once on paper, but they clog the slit of any pen.

**Question:** How might a pen be made that holds thick, quick-drying ink without blotting?

- ✅ **Correct:** set a tiny ball in the tip, which turns and rolls the ink onto paper
- ✗ make the nib of gold with a much finer slit, so that only a little ink flows
- ✗ fill a wooden pencil with a core of dried ink, which is wetted before use
- ✗ fit the pen with a soft sponge tip that soaks up the thick ink and spreads it on the paper

**What really happened:** László Bíró patented the modern ballpoint pen in 1938.  
**Source:** https://en.wikipedia.org/wiki/Ballpoint_pen

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 85. `INV-1938-SHORT-WAVE-LIGHT-TUBE`

*invention/engineering · discovery 1938 · puzzle written as of 1900 · why audited: flagged: guesser odds 0.40 (check wording cues)*

**Puzzle:** A current through mercury vapour in a tube gives a harsh bluish light, and most of what it gives off is invisible, beyond the violet. Some powders glow brightly in many colours when lit by such invisible rays.

**Question:** How might such a tube give a pleasant, efficient white light?

- ✅ **Correct:** coat the inside of the tube with powders that turn its invisible rays into white light
- ✗ colour the glass of the tube red, which hides the bluish light it gives
- ✗ run a much stronger current through it, so that it glows white hot
- ✗ mix a little coal gas into the mercury, which burns with a yellow flame

**What really happened:** Edmund Germer patented the fluorescent lamp in 1926; General Electric sold them from 1938.  
**Source:** https://en.wikipedia.org/wiki/Fluorescent_lamp

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 86. `INV-1940-SLOTTED-COPPER-BLOCK`

*invention/engineering · discovery 1940 · puzzle written as of 1925 · why audited: random 20%*

**Puzzle:** Waves only a few centimetres long would let small aerials send sharp beams, but known tubes give almost no power at such short waves. In a tube placed in a strong magnet, electrons leaving the hot wire are bent round in curves instead of flying straight to the plate.

**Question:** How might strong waves only centimetres long be made?

- ✅ **Correct:** make the plate a copper block with a ring of holes, which ring as electrons whirl past
- ✗ build much larger spark gaps, which give the strongest waves yet known, and then filter them to the length
- ✗ drive a very fast alternator at enormous speeds, until its waves are a few centimetres long
- ✗ join many small tubes side by side, so that their weak outputs add up to a strong one

**What really happened:** John Randall and Harry Boot built the cavity magnetron in 1940.  
**Source:** https://en.wikipedia.org/wiki/Cavity_magnetron

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 87. `INV-1942-RADIO-IN-THE-SHELL`

*invention/engineering · discovery 1942 · puzzle written as of 1939 · why audited: random 20%*

**Puzzle:** Anti-aircraft shells burst after a time set before firing, and very few burst close enough to an aircraft to harm it. Radio waves are reflected by aircraft, and the reflection grows stronger as the distance shrinks. Small radio valves can now be built to survive the shock of being fired from a gun.

**Question:** How might shells be made to burst close beside the aircraft?

- ✅ **Correct:** put a tiny sender and receiver in the nose of each shell, whose echo from the target swells as it nears and sets off the charge
- ✗ set the timer of each shell far more finely, so that every shell bursts right at the aircraft's height
- ✗ fill each shell with a far larger charge, so that a burst anywhere near reaches the aircraft
- ✗ fit each shell with a magnet that steers it toward the steel of the aircraft

**What really happened:** The radio proximity fuze was developed in 1940-42, chiefly at the Applied Physics Laboratory, and used from 1943.  
**Source:** https://en.wikipedia.org/wiki/Proximity_fuze

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 88. `INV-1942-TIMED-PULSES-POSITION`

*invention/engineering · discovery 1942 · puzzle written as of 1913 · why audited: random 20%*

**Puzzle:** Ships far from land find their place by the sun and stars, which may be hidden for days. Wireless signals travel at the speed of light, and very short times can now be measured with electric instruments.

**Question:** How might a ship find its place by wireless in any weather?

- ✅ **Correct:** time the difference in arrival of pulses sent at the same moment from two distant stations
- ✗ measure how loud the signal of one station is, for it fades with distance
- ✗ ask a station on shore by wireless, and have it guess the ship's place
- ✗ listen for the signals of other ships, and steer to stay among them

**What really happened:** Gee (Britain, 1942) and LORAN (USA, 1942 to 1943) introduced hyperbolic radio navigation.  
**Source:** https://en.wikipedia.org/wiki/LORAN

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 89. `INV-1943-BEAM-ALONG-A-WIRE-HELIX`

*invention/engineering · discovery 1943 · puzzle written as of 1940 · why audited: random 20%*

**Puzzle:** Amplifiers for very short radio waves work with tuned metal cavities, so each amplifies only a narrow band. A wave sent along a wire wound into a long helix moves along the helix at only a small fraction of the speed of light, whatever its frequency. A beam of electrons can easily be made to move at such a speed, and electrons give up energy to a wave moving with them.

**Question:** How might a broad-band amplifier be made?

- ✅ **Correct:** send the beam of electrons down the inside of the helix, so the slowed wave and the electrons move together, the wave growing as it draws energy from the beam
- ✗ wind the helix around a long cavity tuned to a single frequency, so the cavity rings, and the helix carries the ringing away
- ✗ fire the beam across the helix from side to side, so each electron meets the wave just once
- ✗ send the wave along a straight wire beside the beam, at the speed of light

**What really happened:** Rudolf Kompfner invented the travelling-wave tube in 1943.  
**Source:** https://en.wikipedia.org/wiki/Traveling-wave_tube

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 90. `INV-1945-SET-BY-NUMBER-MACHINE`

*invention/engineering · discovery 1945 · puzzle written as of 1935 · why audited: random 20%*

**Puzzle:** Large calculating machines must be set up for each new problem by moving wires and switches by hand, which can take days. Fast switching circuits of tubes can now store numbers and work on them thousands of times a second.

**Question:** How might such a machine be changed quickly from one problem to the next?

- ✅ **Correct:** keep the instructions as numbers in the same store as the data
- ✗ build a separate machine for every kind of problem, each one with its own special wiring fixed for good
- ✗ train more skilled operators, so that the wires and switches are moved far more quickly
- ✗ print each problem's answer table once in a book, so the machine is spared resetting

**What really happened:** John von Neumann's 1945 First Draft of a Report on the EDVAC set out the stored-program design.  
**Source:** https://en.wikipedia.org/wiki/First_Draft_of_a_Report_on_the_EDVAC

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 91. `INV-1946-STEEL-SNAPS-WHEN-COLD`

*invention/engineering · discovery 1946 · puzzle written as of 1943 · why audited: random 20%*

**Puzzle:** Many welded cargo ships, built quickly, have cracked, and a few have broken in two while lying calm in harbour, mostly in cold winter seas. Steel from the same plates, tested in the usual way in a warm testing room, stretches a good deal before it breaks. The cracks often start at sharp square corners of openings in the deck.

**Question:** What might explain the sudden breaking?

- ✅ **Correct:** the steel that is tough when warm turns brittle in the cold, so a crack begun at a sharp corner runs through it
- ✗ sea salt slowly eats into the welded joints over months, until they part in any weather, the cold of the sea counting for little
- ✗ summer sun on the deck softens the steel until it tears like lead, the winter cracks being only the ones found later
- ✗ the earth's magnetism gathers in the steel of the hull in winter, until it grows strong enough to pull the plates apart

**What really happened:** Constance Tipper showed from 1946 that ship steel becomes brittle below a transition temperature.  
**Source:** https://en.wikipedia.org/wiki/Constance_Tipper

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 92. `INV-1947-SAND-HOLDS-CRACKS-OPEN`

*invention/engineering · discovery 1947 · puzzle written as of 1944 · why audited: random 20%*

**Puzzle:** Many oil wells drilled in tight rock yield little, since the oil seeps only slowly through the rock to the bore. Explosive charges set off in the bore help a little. A liquid pumped into a sealed section of a bore at high enough pressure splits the rock open, but the cracks close again when the pressure is let off.

**Question:** How might such wells be made to yield more?

- ✅ **Correct:** pump a thickened liquid down at high pressure until the rock splits, carrying sand into the cracks to hold them open afterwards
- ✗ pump very cold air down the bore to freeze the rock, which then shrinks and lets the oil flow freely along new paths to the bore
- ✗ drill the bore far narrower than usual, since the oil rushes faster into a narrow bore than it ever does into a wide one of the old kind
- ✗ seal the bore securely for several years, since oil within tight rock gathers spontaneously around the bore when undisturbed

**What really happened:** Stanolind Oil carried out the first experimental hydraulic fracturing of a well in 1947.  
**Source:** https://en.wikipedia.org/wiki/Hydraulic_fracturing

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 93. `INV-1948-PETROL-FLOAT-FOR-THE-DEEP`

*invention/engineering · discovery 1948 · puzzle written as of 1946 · why audited: random 20%*

**Puzzle:** Divers in a steel ball lowered on a cable have reached about half a mile down, but a longer cable would break under its own weight, and the ball cannot move about. A free-floating craft must be able to sink and rise again on its own. Petrol is lighter than water and is squeezed very little by great pressure.

**Question:** How might men reach the deepest parts of the ocean?

- ✅ **Correct:** hang a small thick steel sphere beneath a large float filled with petrol, sinking with iron ballast and dropping it to rise
- ✗ hang a large thin glass sphere beneath a float filled with air, which keeps its round shape however deep in the sea it is taken
- ✗ lower an open diving bell on a much longer steel cable, since a steel cable always holds under its own weight in deep sea water
- ✗ fill the steel sphere itself with petrol and seat the men inside, since petrol shields them from the pressure

**What really happened:** Auguste Piccard first tested his petrol-float bathyscaphe FNRS-2 in 1948.  
**Source:** https://en.wikipedia.org/wiki/Bathyscaphe

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 94. `INV-1952-MACHINE-WRITES-ITS-OWN-ORDERS`

*invention/engineering · discovery 1952 · puzzle written as of 1950 · why audited: random 20%*

**Puzzle:** Electronic calculating machines follow long lists of orders written as numbers, and writing them by hand is slow and full of errors. Many parts of these lists, such as the steps for finding a square root, recur in problem after problem and are kept on tape. The machine can treat its own orders as numbers and change them.

**Question:** How might the writing of orders be made easier?

- ✅ **Correct:** let the machine itself translate a shorter notation suited to the task into its own orders, joining in stored pieces as needed
- ✗ leave the work to clerks, since a machine can only obey orders and is unable to write or arrange its own from any notation
- ✗ wire each machine for one problem only, so that orders need be written only once, when the machine is built for that one problem alone
- ✗ write the orders in ordinary English sentences, which the machine reads and understands as a clerk would, without any rules

**What really happened:** Grace Hopper wrote the A-0 compiler in 1952.  
**Source:** https://en.wikipedia.org/wiki/Grace_Hopper

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 95. `INV-1954-SUN-LIGHT-CURRENT-SLICE`

*invention/engineering · discovery 1954 · puzzle written as of 1950 · why audited: random 20%*

**Puzzle:** Cells of selenium turn sunlight directly into current, but less than one part in a hundred of the light's energy. Junctions made between two kinds of very pure silicon, used in the new crystal amplifiers, give a voltage when light falls on them.

**Question:** How might sunlight be turned into current much more efficiently?

- ✅ **Correct:** make a thin junction close to the face of a pure silicon slice, giving several parts in a hundred
- ✗ use much larger sheets of selenium, in the open, to gather more of the light
- ✗ heat a junction of two different metals in the sun's rays gathered by a mirror
- ✗ grow plants and burn them, under boilers, since only living things can store sunlight well

**What really happened:** Daryl Chapin, Calvin Fuller and Gerald Pearson made the first practical silicon solar cell at Bell Labs in 1954.  
**Source:** https://en.wikipedia.org/wiki/Solar_cell

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 96. `INV-1955-HOOK-AND-LOOP`

*invention/engineering · discovery 1955 · puzzle written as of 1875 · why audited: random 20%*

**Puzzle:** The burrs of burdock cling firmly to wool and to a dog's coat, held by countless tiny hooks, yet they can be pulled off and will cling again. Buttons and hooks on clothing are slow to fasten and come loose.

**Question:** How might cloth be fastened easily and many times over?

- ✅ **Correct:** two strips, one covered in tiny hooks and the other in tiny loops, pressed together
- ✗ two strips coated with a soft gum that stays sticky after many uses, pressed together
- ✗ a row of tiny magnets, of iron and nickel, sewn like hooks into each edge of the cloth
- ✗ a long lace, of waxed cord, drawn through a row of small metal eyelets

**What really happened:** George de Mestral invented the hook-and-loop fastener, patented in 1955.  
**Source:** https://en.wikipedia.org/wiki/Velcro

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 97. `INV-1956-UNDERSEA-AMPLIFIED-CABLE`

*invention/engineering · discovery 1956 · puzzle written as of 1913 · why audited: random 20%*

**Puzzle:** Telegraph cables cross the ocean, but speech dies away in a few dozen miles of cable. Bulbs with a filament, a grid and a plate can now strengthen weak currents, and can be made to work for a long time.

**Question:** How might a telephone cable be laid across an ocean?

- ✅ **Correct:** seal amplifying bulbs into the cable, at intervals on the sea floor
- ✗ make the copper core of the cable many times thicker, so that the speech fades much less
- ✗ send the speech by wireless alone, since cables fail to carry it so far
- ✗ set amplifiers on buoys every hundred miles, fed by batteries on board

**What really happened:** TAT-1, laid in 1955 to 1956, carried the first transatlantic telephone calls by cable, using submerged repeaters.  
**Source:** https://en.wikipedia.org/wiki/TAT-1

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 98. `INV-1957-STEP-ROCKET-MOON`

*invention/engineering · discovery 1957 · puzzle written as of 1875 · why audited: random 20%*

**Puzzle:** A body thrown sideways fast enough would fall around the earth for ever, as the moon does, at a speed of about five miles each second. A rocket can drive itself in empty space, but most of its weight must be fuel, and the empty casing must be carried all the way.

**Question:** How might a body be set circling the earth as a small moon?

- ✅ **Correct:** use a rocket in stages, each dropped when its fuel is spent
- ✗ fire it from a great cannon many miles long, built up the slope of a high mountain
- ✗ lift it by balloon to the top of the air and then let it drift away
- ✗ it is impossible, since every fuel holds too little power to give such speed

**What really happened:** The Soviet Union launched Sputnik 1 with an R-7 multistage rocket in 1957.  
**Source:** https://en.wikipedia.org/wiki/Sputnik_1

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 99. `INV-1958-SHIP-FINDS-ITSELF-BY-SATELLITE`

*invention/engineering · discovery 1958 · puzzle written as of 1957 · why audited: random 20%*

**Puzzle:** The radio signal of the first artificial satellite, heard on the ground, falls in pitch as the satellite passes overhead, the change being fastest at its closest approach. From the curve of pitch against time heard during one pass by a station whose place is known, the satellite's orbit can be worked out. Satellites can be made to send out a steady signal and their orbits announced in advance.

**Question:** What might this make possible?

- ✅ **Correct:** a vessel told the path of such a craft in advance can fix its own position at sea from one passage overhead
- ✗ only the satellite's speed, since the change of pitch depends only on how fast the satellite moves and is unaffected by where the listener stands
- ✗ a ship can find its place only when it hears four or more satellites at the very same instant
- ✗ a ship can find its place from the loudness of the signal alone, louder meaning nearer

**What really happened:** William Guier, George Weiffenbach and Frank McClure showed in 1958 that a known satellite orbit and its Doppler curve fix a receiver's position, leading to Transit navigation.  
**Source:** https://en.wikipedia.org/wiki/Transit_(satellite)

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 100. `INV-1960-LIGHT-FROM-MOLECULE-AMPLIFIER`

*invention/engineering · discovery 1960 · puzzle written as of 1955 · why audited: random 20%*

**Puzzle:** A device has been built that amplifies microwaves by the stimulated emission of molecules held in a raised state inside a resonant cavity. The cavity must be about the size of the wave, which for light would be far too small to make.

**Question:** How might the same principle be carried to visible light?

- ✅ **Correct:** use a rod of crystal or a gas, raised by bright flashes, between two mirrors facing each other
- ✗ use a metal cavity cut finely enough to fit the very short waves of light
- ✗ focus sunlight through great lenses, which already gives the strongest beam that can ever be made
- ✗ heat a gas very strongly, so that its glow becomes far brighter than any lamp

**What really happened:** Theodore Maiman built the first laser, using a ruby crystal, in 1960.  
**Source:** https://en.wikipedia.org/wiki/Laser

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 101. `INV-1961-SMALL-CRAFT-DOWN-FROM-MOON-ORBIT`

*invention/engineering · discovery 1961 · puzzle written as of 1958 · why audited: random 20%*

**Puzzle:** To land men on the moon and bring them home, one plan sends a single great ship that lands whole on the moon and takes off again, which needs a rocket of enormous size. Every kilogram set down on the moon and lifted off again costs many kilograms of fuel at the start of the journey, and the moon has no air.

**Question:** How might the launching rocket be made much smaller?

- ✅ **Correct:** keep the main ship circling the moon and send down a small, light craft to land, which then climbs back up to meet it
- ✗ carry the whole ship down to the moon and back but slow its fall with great parachutes, which spares the fuel for landing
- ✗ send the ship on a longer and slower path to the moon, since a ship arriving slowly needs far less fuel to set it down there
- ✗ make the landing ship heavier, with thicker walls, so that its own weight carries it down to the moon's surface more steadily

**What really happened:** John Houbolt advocated lunar orbit rendezvous for the Moon landing from 1961.  
**Source:** https://en.wikipedia.org/wiki/Lunar_orbit_rendezvous

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 102. `INV-1962-LIGHT-FROM-POLISHED-JUNCTION`

*invention/engineering · discovery 1962 · puzzle written as of 1960 · why audited: random 20%*

**Puzzle:** A junction in a crystal of gallium arsenide carrying a forward current gives out infrared light strongly, nearly every electron that crosses it giving one quantum. The optical maser needs a medium in which more atoms are excited than not, lying between two parallel mirrors. Crystals of gallium arsenide can be cleaved or polished to flat faces.

**Question:** How might such a junction be made into an optical maser?

- ✅ **Correct:** cleave the chip so that two of its ends are smooth and exactly facing, then pass heavy bursts of drive through the junction
- ✗ cool the bare crystal down to near absolute zero in liquid helium, since cold alone is enough to make the light of a junction run in step
- ✗ drive the junction with a very weak and steady current, so that its light comes out in a single pure colour like that of a maser
- ✗ paint the whole crystal black except one small hole, so the light leaves as a beam

**What really happened:** Robert Hall and colleagues at General Electric demonstrated the semiconductor laser in 1962.  
**Source:** https://en.wikipedia.org/wiki/Laser_diode

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 103. `INV-1962-SHUTTER-INSIDE-THE-RUBY-MASER`

*invention/engineering · discovery 1962 · puzzle written as of 1960 · why audited: random 20%*

**Puzzle:** The optical maser of ruby gives its light in a train of irregular spikes over half a thousandth of a second, as the stored energy is let out almost as fast as the flash lamp builds it up. The ruby can store much more energy in its excited atoms if light is kept from bouncing between its two mirrors. Electrical shutters of a special cell can open in a hundred millionth of a second.

**Question:** How might it be made to give a single, enormously strong pulse?

- ✅ **Correct:** put such a shutter between the ruby and one mirror, shut while the lamp fills the ruby, then open it suddenly so the stored energy leaves at once
- ✗ flash the lamp far more brightly and briefly, so that the ruby gives out all of its spikes at once, joined into a single great pulse of the same strength
- ✗ cool the ruby greatly, so that its light comes out steadily instead of in spikes
- ✗ use mirrors that let more light out, so it leaves before spiking

**What really happened:** Robert Hellwarth proposed Q-switching in 1961 and demonstrated it with Fred McClung in 1962.  
**Source:** https://en.wikipedia.org/wiki/Q-switching

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 104. `INV-1962-SLANTED-BACKGROUND-WAVE`

*invention/engineering · discovery 1962 · puzzle written as of 1960 · why audited: random 20%*

**Puzzle:** Gabor's method records on a plate the light from an object together with a plain background wave travelling the same way. Lit again, the plate gives back an image of the object, but a second, blurred twin image lies along the same line and spoils it. The light of the new optical maser stays in step over great distances.

**Question:** How might the twin image be kept from spoiling the true one?

- ✅ **Correct:** bring the background wave in at a slant to the object's light, so that the two images come out in different directions
- ✗ record two plates and lay one upon the other, so that the twin image made by each plate cancels the twin image of the other
- ✗ light the plate afterward with white light from an ordinary lamp, which blurs the twin away and leaves the true image sharp
- ✗ set the object very close against the plate, so that its twin falls outside the edge of the plate

**What really happened:** Emmett Leith and Juris Upatnieks introduced off-axis holography in 1962.  
**Source:** https://en.wikipedia.org/wiki/Holography

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 105. `INV-1965-QUIET-PASSAGES-RAISED-BEFORE-TAPE`

*invention/engineering · discovery 1965 · puzzle written as of 1962 · why audited: random 20%*

**Puzzle:** Sound recorded on magnetic tape carries a faint hiss. It is heard plainly in the quiet passages of music, but in the loud passages the music covers it. The hiss lies chiefly in the higher pitches, and tape will distort sounds recorded too loudly.

**Question:** How might the hiss be lessened using the same tape?

- ✅ **Correct:** raise the quiet high parts of the sound before recording and lower them just as much in playback, lowering the hiss with them
- ✗ cut away all the higher pitches in playback, which takes out the hiss and leaves the music sounding just as it did before it was recorded
- ✗ run the tape past the head much more slowly, so that the hiss has less time to form at each point along the whole length of the tape
- ✗ record the sound twice on the tape and play both copies back together, so that the hiss of each one cancels the hiss of the other

**What really happened:** Ray Dolby introduced the Dolby A noise reduction system in 1965.  
**Source:** https://en.wikipedia.org/wiki/Dolby_noise-reduction_system

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 106. `MED-1881-GERMS-SPREAD-THIN-ON-FIRM-JELLY`

*medicine/biology · discovery 1881 · puzzle written as of 1878 · why audited: random 20%*

**Puzzle:** Germs are grown in flasks of broth, but a broth sown from a sick animal or from soil soon holds several kinds mixed together, and a single slow-growing kind is easily overrun. On a cut slice of boiled potato left in the air, small separate spots of different colours appear, each spot keeping to its own colour and form. Gelatin dissolved in broth sets to a clear firm jelly when cool.

**Question:** How might a single kind of germ be got pure?

- ✅ **Correct:** spread a little of the mixture thinly over broth set firm with gelatin on a glass plate, so each germ grows into a little patch apart from the others, and take one onward
- ✗ keep the mixed broth in the dark for some weeks, so the weaker kinds die off, and grow on whatever is left as the pure germ
- ✗ pass the mixed broth through a filter of unglazed porcelain, which lets the smaller kinds through and holds back the larger ones
- ✗ add a little carbolic acid to the broth, which kills the other kinds and spares the one that causes the disease

**What really happened:** Robert Koch introduced pure culture on solid nutrient gelatin plates in 1881.  
**Source:** https://en.wikipedia.org/wiki/Robert_Koch

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 107. `MED-1883-EATING-WANDERING-CELLS`

*medicine/biology · discovery 1883 · puzzle written as of 1875 · why audited: random 20%*

**Puzzle:** Wandering cells of the blood gather at wounds and inflamed places in great numbers. In clear water fleas, the same kind of cells can be seen taking in fungus spores that have entered the body.

**Question:** What part might these wandering cells play in disease?

- ✅ **Correct:** they engulf and digest invading germs, defending the body
- ✗ they carry the germs through the body, and so spread the disease all about
- ✗ they are dying remnants, transported from injuries as discarded material
- ✗ they are made by the germs themselves, as part of their own growth

**What really happened:** Élie Metchnikoff proposed phagocytosis as a defence in 1882 to 1883.  
**Source:** https://en.wikipedia.org/wiki/%C3%89lie_Metchnikoff

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 108. `MED-1883-WHOLE-GLAND-REMOVED-DULLS`

*medicine/biology · discovery 1883 · puzzle written as of 1880 · why audited: random 20%*

**Puzzle:** Surgeons can now remove large goitres from the neck safely. Some patients from whom the whole thyroid was taken grow, over the following months, slow, dull and cold, with puffy skin and coarse features, like children with cretinism. Patients left with part of the gland stay well, though the operation is otherwise just the same.

**Question:** What might explain the change in these patients?

- ✅ **Correct:** the gland makes some substance needed by the body, and its total loss brings on a cretin-like state
- ✗ injury during the operation to the nerves of the neck, which run close to the gland and govern the whole body's warmth and vigour
- ✗ the chloroform of the long operation, which lingers in the body and slowly dulls the brain over the months after
- ✗ the shock of a great operation on the neck, which in weak patients is felt for months

**What really happened:** Theodor Kocher reported in 1883 that total thyroid removal leads to a cretin-like state.  
**Source:** https://en.wikipedia.org/wiki/Emil_Theodor_Kocher

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 109. `MED-1885-WEAKENED-NERVE-VACCINE`

*medicine/biology · discovery 1885 · puzzle written as of 1875 · why audited: random 20%*

**Puzzle:** Madness from the bite of a rabid dog appears weeks or months after the bite, and then always kills. The cause cannot be seen under the microscope, but it lives in the brain and spinal cord. Cowpox gives protection against smallpox.

**Question:** How might a person already bitten be saved?

- ✅ **Correct:** give a series of injections of weakened nerve tissue from infected animals during the long delay
- ✗ burn the wound with a hot iron at once, which is the only possible treatment
- ✗ give large doses of quinine, which cures the fevers of the marshes and so might cure this one too
- ✗ it is hopeless, since the disease is certain to follow every bite

**What really happened:** Louis Pasteur first used his rabies vaccine on a bitten boy, Joseph Meister, in 1885.  
**Source:** https://en.wikipedia.org/wiki/Rabies_vaccine

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 110. `MED-1888-SEPARATE-NERVE-CELLS`

*medicine/biology · discovery 1888 · puzzle written as of 1875 · why audited: random 20%*

**Puzzle:** Under the microscope, nerve fibres branch so finely that they seem to run together into a continuous net, and most anatomists hold the nervous system to be one great network. A new silver stain blackens a few whole nerve cells at a time, with all their branches.

**Question:** What might the silver stain show?

- ✅ **Correct:** each nerve cell is a separate unit, its branches touching others but unjoined
- ✗ all the cells join into one unbroken net, through which the nerve force then flows freely
- ✗ nerve cells are only food stores, and the nerve force runs in the fluid around them
- ✗ each nerve fibre runs unbroken from the brain to its muscle, free of cells between

**What really happened:** Santiago Ramón y Cajal established the neuron doctrine from 1888 using Golgi's stain.  
**Source:** https://en.wikipedia.org/wiki/Neuron_doctrine

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 111. `MED-1889-HEAT-THEN-SHUT-OUT-THE-AIR`

*medicine/biology · discovery 1889 · puzzle written as of 1886 · why audited: random 20%*

**Puzzle:** The germ of lockjaw is seen in wounds and soil as thin rods, some with a round swollen body at one end like a drumstick, but every attempt to grow it alone fails, other germs always growing with it. The round bodies of some germs survive heating that kills the germs themselves. Some germs grow only where air is shut out.

**Question:** How might the germ of lockjaw be grown pure?

- ✅ **Correct:** heat the mixed culture enough to kill the ordinary germs, then grow what survives on jelly kept away from air
- ✗ grow the mixture in broth with plenty of air bubbled through it, since a germ that lives in wounds and in the soil needs much air to thrive
- ✗ grow it in the blood of a living horse alone, since the germ of lockjaw can live and multiply solely inside a living body
- ✗ cool the mixture on ice for several days, which kills all the other germs and leaves the lockjaw germ alive and ready to grow

**What really happened:** Kitasato Shibasaburō grew the tetanus bacillus in pure culture in 1889 by heating mixed cultures and growing the survivors without air.  
**Source:** https://en.wikipedia.org/wiki/Kitasato_Shibasabur%C5%8D

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 112. `MED-1890-SOIL-GERMS-MAKE-NITRATE`

*medicine/biology · discovery 1890 · puzzle written as of 1880 · why audited: random 20%*

**Puzzle:** Manure and sewage spread on soil give up their nitrogen as ammonia, which is turned within weeks into saltpetre, the form plants use best. The change stops in soil treated with chloroform vapour, and starts again when a little fresh soil is added. Yet no germ known will grow in the usual broth and do it.

**Question:** What might turn the ammonia into saltpetre?

- ✅ **Correct:** living germs of the soil that draw their energy from this very change and can forgo the usual food
- ✗ the oxygen of the air acting directly on the ammonia, the chloroform only shutting out the air
- ✗ the roots of plants growing in the soil, which give out an acid that slowly burns the ammonia into saltpetre
- ✗ the clay of the soil acting as a contact substance, which chloroform coats over and so makes useless for a time

**What really happened:** Sergei Winogradsky isolated the nitrifying bacteria in 1890.  
**Source:** https://en.wikipedia.org/wiki/Sergei_Winogradsky

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 113. `MED-1891-NEEDLE-INTO-THE-SPINAL-FLUID`

*medicine/biology · discovery 1891 · puzzle written as of 1888 · why audited: random 20%*

**Puzzle:** Children with water on the brain suffer as fluid gathers under pressure round it, and drawing the fluid off at present means boring through the skull. The fluid bathing the brain flows down round the spinal cord, and in the lower back the cord itself ends well above the bottom of its bony canal, leaving below it only fluid and loose nerve roots.

**Question:** How might the fluid be drawn off, and studied, more simply?

- ✅ **Correct:** pass a fine hollow needle between two bones low in the back, into the fluid below the end of the cord, and draw some off
- ✗ bore a fresh hole through the top of the skull, as is done now, since the fluid round the brain is shut off from that round the cord by a firm wall
- ✗ purge the bowels with strong salts, which draws the water off the brain into the gut
- ✗ draw blood from the great veins of the neck, which empties the fluid round the brain

**What really happened:** Heinrich Quincke introduced lumbar puncture in 1891.  
**Source:** https://en.wikipedia.org/wiki/Lumbar_puncture

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 114. `MED-1893-TICKS-CARRY-CATTLE-FEVER`

*medicine/biology · discovery 1893 · puzzle written as of 1880 · why audited: random 20%*

**Puzzle:** Cattle driven north from the southern ranges stay healthy themselves, yet northern cattle that later graze the same fields fall ill and die of a fever that destroys their blood, though the two herds never touch. Southern cattle are always covered with ticks, and a small parasite is found inside the red blood cells of the sick beasts.

**Question:** How might the fever be passed from the southern cattle to the northern?

- ✅ **Correct:** by the ticks, whose young hatched out on the pasture carry the parasite into the blood of the cattle they bite
- ✗ by a poison in the grass, left by the droppings of southern cattle, which the northern cattle eat with it
- ✗ by the breath of the southern cattle, which leaves the fever lingering in the air over the fields for many weeks
- ✗ by the water of the ponds, in which the parasite lives after the southern cattle have drunk and waded in it

**What really happened:** Theobald Smith and Fred Kilborne showed in 1893 that Texas cattle fever is transmitted by ticks.  
**Source:** https://en.wikipedia.org/wiki/Theobald_Smith

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 115. `MED-1896-CUFF-STOPS-PULSE`

*medicine/biology · discovery 1896 · puzzle written as of 1875 · why audited: random 20%*

**Puzzle:** The pressure of the blood can be measured truly only by a tube put into an artery, which cannot be done in patients. Instruments that press on the pulse with springs are rough and unreliable. Air in a bag presses evenly on all that it surrounds.

**Question:** How might blood pressure be measured in a patient simply?

- ✅ **Correct:** wrap an air-filled cuff around the arm and find the pressure in it that stops the pulse below
- ✗ count the pulse carefully, for a fast pulse always means a high pressure
- ✗ judge the pressure from the colour of the face, the warmth of the hands and feet, and the pulse
- ✗ press a finger on the pulse and feel how hard it pushes back against it

**What really happened:** Scipione Riva-Rocci introduced the cuff mercury sphygmomanometer in 1896.  
**Source:** https://en.wikipedia.org/wiki/Scipione_Riva-Rocci

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 116. `MED-1898-FLEAS-FROM-RATS`

*medicine/biology · discovery 1898 · puzzle written as of 1875 · why audited: random 20%*

**Puzzle:** In outbreaks of plague, rats are often found dying in great numbers just before people fall ill. Persons who handle the dead rats, or sleep where rats have died, are often struck. It has been found that some diseases of the blood pass by the bites of insects.

**Question:** How might plague pass from rats to men?

- ✅ **Correct:** by fleas that leave the dying rats and then bite people
- ✗ by the bad air given off from the nests of the dead rats
- ✗ by eating grain or bread that the rats have fouled
- ✗ by touching the dead rats with bare hands, through cuts

**What really happened:** Paul-Louis Simond demonstrated flea transmission of plague in 1898.  
**Source:** https://en.wikipedia.org/wiki/Paul-Louis_Simond

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 117. `MED-1899-OIL-LOVING-DRUGS-PUT-TO-SLEEP`

*medicine/biology · discovery 1899 · puzzle written as of 1895 · why audited: random 20%*

**Puzzle:** Many quite unlike substances, from ether and chloroform to simple alcohols and some gases, put animals and tadpoles to sleep, though they share no common chemical group. The skin of every cell is thought to hold fatty substances, and nerve cells are especially rich in them. How readily a substance spreads between olive oil and water can be measured for each of them.

**Question:** What might decide how strongly each puts animals to sleep?

- ✅ **Correct:** how much more readily it dissolves in oil than in water, the higher the ratio the stronger
- ✗ how readily it dissolves in water alone, since the blood that carries it to the nerve cells is mostly water, so those most soluble in water act most strongly
- ✗ the number of chlorine atoms in each of its molecules, chloroform with three being stronger than any substance holding fewer
- ✗ how quickly it boils away at the warmth of the body, the substances that boil most easily being always the strongest

**What really happened:** Hans Horst Meyer (1899) and Charles Ernest Overton (1901) showed that anaesthetic potency parallels oil/water solubility.  
**Source:** https://en.wikipedia.org/wiki/Meyer%E2%80%93Overton_hypothesis

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 118. `MED-1902-HARMFUL-SECOND-DOSE`

*medicine/biology · discovery 1902 · puzzle written as of 1890 · why audited: random 20%*

**Puzzle:** Repeated injections of small doses of toxins usually make animals resistant, which is the basis of serum and vaccine treatment. Experimenters are now testing the toxin of sea anemones on dogs, giving a second injection some weeks after a first small one.

**Question:** What might the second injection reveal?

- ✅ **Correct:** the second dose may cause a sudden violent and even deadly reaction, the first having made the body oversensitive
- ✗ the second dose will be harmless, the dogs being already fully protected by the first injection of the poison
- ✗ the second dose will act exactly as the first did, since the toxin leaves the body unmarked
- ✗ the second dose will make the dogs resistant to all other toxins as well as this one

**What really happened:** Charles Richet and Paul Portier discovered anaphylaxis in 1902.  
**Source:** https://en.wikipedia.org/wiki/Anaphylaxis

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 119. `MED-1902-INBORN-ERROR`

*medicine/biology · discovery 1902 · puzzle written as of 1900 · why audited: random 20%*

**Puzzle:** In alkaptonuria the urine turns black on standing from birth onward, for life, and the condition is harmless otherwise. It is common among children of marriages between first cousins, and appears in several brothers and sisters while their parents are normal.

**Question:** What might explain the condition?

- ✅ **Correct:** a hidden hereditary factor, inherited from both parents, leaves the body lacking one step of its chemistry
- ✗ a germ living in the bowel that is passed from mother to child at birth
- ✗ a slow poison in the family's food or water, eaten from infancy by every member of the household alike, young and old
- ✗ a weakness of the kidneys that grows worse with each generation of cousin marriage

**What really happened:** Archibald Garrod showed in 1902 that alkaptonuria is a recessive inborn error of metabolism.  
**Source:** https://en.wikipedia.org/wiki/Inborn_errors_of_metabolism

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 120. `MED-1905-PRESSURE-SOUNDS`

*medicine/biology · discovery 1905 · puzzle written as of 1896 · why audited: random 20%*

**Puzzle:** A cuff wound around the arm and blown up until the pulse at the wrist vanishes gives the highest pressure of the blood. There is no good way to find the lowest pressure between beats.

**Question:** How might both pressures be measured?

- ✅ **Correct:** listen with a stethoscope below the cuff while it is let down; sounds appear at the highest and fade at the lowest
- ✗ feel the pulse at the wrist more carefully, which grows full again at the lowest pressure
- ✗ watch the colour of the hand, which reddens when the lowest pressure is passed
- ✗ measure the size of the arm, which shrinks between beats by an amount that shows the pressure

**What really happened:** Nikolai Korotkov described in 1905 the auscultatory sounds that give systolic and diastolic pressure.  
**Source:** https://en.wikipedia.org/wiki/Korotkoff_sounds

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 121. `MED-1907-SCURVY-GUINEA-PIG`

*medicine/biology · discovery 1907 · puzzle written as of 1875 · why audited: random 20%*

**Puzzle:** Sailors and soldiers fed on preserved food fall ill with scurvy, which fresh fruit and vegetables cure. Experiments on the cause are hard, since rats and pigeons fed the same poor diets do not get scurvy at all.

**Question:** How might the cause of scurvy be studied in the laboratory?

- ✅ **Correct:** find a laboratory animal that, like man, falls ill with scurvy on such diets, and test foods upon it
- ✗ study only sailors ill with scurvy at sea, comparing ships with different diets and stores
- ✗ search the blood of the sick for the germ which, by most accounts, causes scurvy in the long voyages at sea
- ✗ test the salted meat for poisons, since scurvy, many think, is caused by the salt

**What really happened:** Axel Holst and Theodor Frolich produced scurvy in guinea pigs in 1907.  
**Source:** https://en.wikipedia.org/wiki/Vitamin_C

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 122. `MED-1910-AMINE-MIMICS-SECOND-DOSE-SHOCK`

*medicine/biology · discovery 1910 · puzzle written as of 1907 · why audited: random 20%*

**Puzzle:** A second dose of a foreign protein, given some weeks after a first, can kill a guinea pig within minutes, the air passages of its lungs clamped shut so that the lungs stay blown up, and the blood pressure falling. A base made from the amino acid histidine, and found in ergot, is injected in a small dose into a guinea pig that has never received any foreign protein.

**Question:** What might the base do?

- ✅ **Correct:** bring on the same clamping of the air passages and fall of pressure as the second-dose shock
- ✗ raise the blood pressure steeply and quicken the heart, as extract of the adrenal glands does, leaving the air passages quite open
- ✗ protect the guinea pig against the shock of a second dose, by using up the poison of the protein before it can act
- ✗ put the guinea pig into a deep and lasting sleep, as some of the alkaloids drawn from ergot are known to do

**What really happened:** Henry Dale and Patrick Laidlaw showed in 1910 that histamine mimics anaphylactic shock.  
**Source:** https://en.wikipedia.org/wiki/Henry_Hallett_Dale

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 123. `MED-1911-CANCER-BY-FILTRATE`

*medicine/biology · discovery 1911 · puzzle written as of 1898 · why audited: random 20%*

**Puzzle:** Tumours are generally believed to arise from the body's own cells and not to be infectious. Yet some diseases of animals and plants are caused by agents so small they pass through filters that hold back every bacterium.

**Question:** What might be found if fluid from a tumour of a fowl were passed through such a filter and injected into a healthy fowl?

- ✅ **Correct:** the healthy fowl gets the same tumour: an invisible agent can cause cancer
- ✗ the birds stay well, since tumours are made of the body's own cells and so stay with the one body
- ✗ the healthy fowl develops a fever only, since the filtrate contains tumour poisons
- ✗ the healthy fowl becomes resistant to tumours, as with vaccination against smallpox

**What really happened:** Peyton Rous showed in 1911 that a chicken sarcoma is transmitted by a filterable virus.  
**Source:** https://en.wikipedia.org/wiki/Rous_sarcoma_virus

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 124. `MED-1913-DYE-IN-THE-FLUID-STAINS-THE-BRAIN`

*medicine/biology · discovery 1913 · puzzle written as of 1909 · why audited: random 20%*

**Puzzle:** Blue dyes injected into the blood of animals stain nearly every organ deeply, but leave the brain and spinal cord pale. It has been supposed that the substance of the brain simply has no liking for such dyes. The same dye is now injected in a small amount into the fluid that bathes the brain and spinal cord.

**Question:** What might be found?

- ✅ **Correct:** the brain and cord take up the colour strongly while the other parts keep their hue
- ✗ the brain and cord stay pale once again, since the substance of the brain takes up such dyes poorly from every source, wherever they are put
- ✗ the whole body turns blue at once, the dye passing straight from the fluid into the blood
- ✗ the dye is broken down within minutes by the fluid, so that brain, cord and body all remain pale

**What really happened:** Edwin Goldmann showed in 1913 that trypan blue injected into the cerebrospinal fluid stains the brain, revealing the blood-brain barrier.  
**Source:** https://en.wikipedia.org/wiki/Blood%E2%80%93brain_barrier

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 125. `MED-1915-TAR-CAUSES-CANCER`

*medicine/biology · discovery 1915 · puzzle written as of 1875 · why audited: random 20%*

**Puzzle:** Chimney sweeps often suffer cancer of the scrotum, and workers handling tar and paraffin oil suffer cancers of the skin. Yet many doctors think cancer arises from inborn tendency or chronic irritation of any kind, and it has never been produced at will in animals.

**Question:** How might the cause be shown?

- ✅ **Correct:** paint the skin of animals with coal tar again and again for months, and see whether cancers grow there
- ✗ examine the soot under the microscope for a cancer germ, and inject it into the skin of animals
- ✗ study the family trees of the sweeps, since cancer most probably runs in families
- ✗ rub the skin of animals with sand for months, to show that mere irritation is enough

**What really happened:** Yamagiwa and Ichikawa produced cancer in 1915 by repeatedly painting coal tar on rabbit ears.  
**Source:** https://en.wikipedia.org/wiki/Katsusabur%C5%8D_Yamagiwa

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 126. `MED-1917-VIRUS-OF-BACTERIA`

*medicine/biology · discovery 1917 · puzzle written as of 1898 · why audited: random 20%*

**Puzzle:** Some diseases are caused by agents so small they pass through filters that hold back all bacteria. Cultures of bacteria are sometimes found to die off and clear suddenly, and the clearing can be passed to a fresh culture with a few drops of filtered fluid.

**Question:** What might the clearing agent be, and what might it be good for?

- ✅ **Correct:** an invisible living agent that infects and destroys bacteria, which might be used to treat infections
- ✗ a poison given off by the bacteria themselves when they grow too crowded
- ✗ a ferment from the culture medium that dissolves bacteria at certain temperatures
- ✗ a sign that the bacteria have changed into a filterable resting form, which will later grow again as before

**What really happened:** Felix d'Herelle discovered bacteriophages in 1917 and proposed phage therapy.  
**Source:** https://en.wikipedia.org/wiki/Bacteriophage

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 127. `MED-1921-GROWTH-GLAND`

*medicine/biology · discovery 1921 · puzzle written as of 1886 · why audited: random 20%*

**Puzzle:** Persons with an enlarged pituitary gland, at the base of the brain, often show overgrowth of the hands, feet and jaw, and some giants have been found with tumours of that gland.

**Question:** What might be the function of the pituitary?

- ✅ **Correct:** it gives into the blood a substance that controls the growth of the body
- ✗ it is a useless relic of an ancient organ, and its enlargement merely follows the overgrowth
- ✗ it regulates the temperature of the body, and fevers cause it to swell
- ✗ it filters the fluid of the brain, and its disease causes swelling of the bones

**What really happened:** Herbert Evans and Joseph Long showed in 1921 that pituitary extracts cause gigantism in rats.  
**Source:** https://en.wikipedia.org/wiki/Growth_hormone

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 128. `MED-1922-TEARS-DISSOLVE-GERMS`

*medicine/biology · discovery 1922 · puzzle written as of 1913 · why audited: random 20%*

**Puzzle:** A bacteriologist with a cold added a drop of his nasal mucus to a plate of germs, and around it the germs dissolved and vanished. Tears, saliva and egg white do the same to that kind of germ, even when diluted many times, but the effect is lost when they are boiled.

**Question:** What might dissolve the germs?

- ✅ **Correct:** a ferment-like substance in tears and other fluids of the body, which destroys certain germs and is spoiled by boiling
- ✗ the salt of tears and other fluids, which draws the water out of the germs and dries them up even when much diluted
- ✗ the acid of tears and other fluids, which eats the germs away and is driven off as a vapour when the fluids are boiled hard
- ✗ white blood cells carried in the fluids, which eat the germs whole and are killed when the fluids are boiled

**What really happened:** Alexander Fleming discovered lysozyme in 1922.  
**Source:** https://en.wikipedia.org/wiki/Lysozyme

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 129. `MED-1923-STREPTOCOCCUS-TOXIN-GIVES-THE-RASH`

*medicine/biology · discovery 1923 · puzzle written as of 1922 · why audited: random 20%*

**Puzzle:** Haemolytic streptococci are found in the throats of nearly all patients with scarlet fever, yet they also occur in ordinary sore throats, and attempts to give the disease with them have failed, so that many hold a filterable virus to be the true cause. Volunteers who have never had scarlet fever now have their throats swabbed with a pure culture of a haemolytic streptococcus taken from a patient with the disease.

**Question:** What might the volunteers develop?

- ✅ **Correct:** in some of them within days, the whole illness with its typical rash, showing that this germ alone is enough to bring it on
- ✗ only a passing sore throat without the rash, which comes from a virus that travels along with the germ
- ✗ a lasting immunity at once, the live culture acting as a vaccine that protects them from scarlet fever
- ✗ the rash alone, without sore throat or fever, the germ acting through the skin of the face and neck

**What really happened:** George and Gladys Dick showed in 1923 that haemolytic streptococci cause scarlet fever by producing it in volunteers.  
**Source:** https://en.wikipedia.org/wiki/Scarlet_fever

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 130. `MED-1926-PREDATOR-PREY-CYCLES`

*medicine/biology · discovery 1926 · puzzle written as of 1913 · why audited: random 20%*

**Puzzle:** Fishermen's records show that the numbers of fishes that prey on others rose in years when fishing was stopped by war. Fur traders' records show the numbers of lynx and hares rise and fall in regular cycles of about ten years.

**Question:** What might cause such regular rises and falls?

- ✅ **Correct:** the hunters and their prey drive each other's numbers up and down in cycles even when all outside is steady
- ✗ the cycles follow a regular cycle in the weather, perhaps due to the spots on the sun
- ✗ the cycles are due to periodic diseases that sweep through the animals every ten years
- ✗ the cycles are produced by the traders themselves, who hunt more in some years

**What really happened:** Lotka (1925) and Volterra (1926) showed mathematically that predator-prey populations oscillate.  
**Source:** https://en.wikipedia.org/wiki/Lotka%E2%80%93Volterra_equations

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 131. `MED-1930-PITUITARY-LOSS-EASES-DIABETES`

*medicine/biology · discovery 1930 · puzzle written as of 1927 · why audited: random 20%*

**Puzzle:** Removing the pancreas of a dog produces severe diabetes, fatal within weeks unless insulin is given. The pituitary at the base of the brain makes several hormones, one of which governs growth, and giant growth in man often comes with diabetes. A dog has both its pancreas and its pituitary removed.

**Question:** What might happen to the dog?

- ✅ **Correct:** its diabetes is much milder than when the pancreas alone is removed, and it lives on for long without insulin, though easily made short of sugar
- ✗ its diabetes is far more severe than when the pancreas alone is removed, and it dies within days, even when insulin is given
- ✗ its diabetes is just as with the pancreas removed alone, the pituitary being unconnected with sugar
- ✗ it is quite free of diabetes, its blood sugar staying entirely normal on any diet

**What really happened:** Bernardo Houssay showed in 1930 that removing the pituitary greatly lessens pancreatic diabetes in dogs.  
**Source:** https://en.wikipedia.org/wiki/Bernardo_Houssay

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 132. `MED-1931-VISIBLE-EXCHANGE-OF-PIECES`

*medicine/biology · discovery 1931 · puzzle written as of 1913 · why audited: random 20%*

**Puzzle:** It has been found that traits carried in the same thread of the nucleus are sometimes separated in the offspring, and it has been suggested that the threads break and rejoin when they pair. Some threads in maize carry knobs and other marks that can be seen under the microscope.

**Question:** What might be seen when traits are separated in offspring?

- ✅ **Correct:** the threads have swapped pieces, the marks moving along with the traits
- ✗ the threads look just as before, for traits move apart without the threads changing
- ✗ the threads have each split along their length, so each offspring gets half
- ✗ the threads of the nucleus are lost entirely, and new ones form afresh

**What really happened:** Harriet Creighton and Barbara McClintock showed cytological crossing over in maize in 1931.  
**Source:** https://en.wikipedia.org/wiki/Barbara_McClintock

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 133. `MED-1936-ONE-RESPONSE-TO-ALL-HARMS`

*medicine/biology · discovery 1936 · puzzle written as of 1913 · why audited: random 20%*

**Puzzle:** Physicians notice that patients with many different diseases share some signs, such as weakness, loss of appetite and fever. The adrenal glands, above the kidneys, give a substance that raises blood pressure and is poured out in fright.

**Question:** What might be found when rats are harmed in many different ways, by cold, injury or poisons?

- ✅ **Correct:** the same changes in all: adrenals swell, thymus shrinks, ulcers form
- ✗ each harm gives its own changes, and every change is peculiar to one kind of harm alone
- ✗ the harms are borne by the rats without any change inside the body that can be found
- ✗ every injury shrinks adrenals completely, and animals subsequently perish rapidly

**What really happened:** Hans Selye described the general adaptation syndrome in 1936.  
**Source:** https://en.wikipedia.org/wiki/Hans_Selye

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 134. `MED-1939-SOIL-MICROBE-KILLS-COCCI`

*medicine/biology · discovery 1939 · puzzle written as of 1938 · why audited: random 20%*

**Puzzle:** Everything that dies is in time broken down in the soil, which suggests that soil holds microbes able to attack almost any organic matter. A sample of soil is fed for months with living staphylococci and pneumococci as the only added food, and a microbe that thrives in it is grown pure in broth. The broth, with the microbes filtered out, is mixed with fresh cultures of the cocci.

**Question:** What might the filtered broth do to the cocci?

- ✅ **Correct:** kill them, a substance released by the soil microbe dissolving or killing the cocci even in tiny amounts
- ✗ feed them, the filtered broth being rich in the remains of all the living cocci that the soil was fed for months
- ✗ leave them unharmed, the microbe working on dead cocci alone
- ✗ make them clump together and settle, still alive and well

**What really happened:** René Dubos found in 1939 that a soil bacillus grown on living cocci releases a substance (tyrothricin) that kills Gram-positive cocci.  
**Source:** https://en.wikipedia.org/wiki/Gramicidin

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 135. `MED-1943-RANDOM-RESISTANCE`

*medicine/biology · discovery 1943 · puzzle written as of 1917 · why audited: random 20%*

**Puzzle:** When bacteria are attacked by a virus that destroys them, a few survive and give rise to a resistant strain. It is debated whether the virus causes the resistance in a few bacteria, or whether resistant ones were already present by chance.

**Question:** How might the question be decided?

- ✅ **Correct:** grow many separate small cultures; if changes arise by chance beforehand, the number of survivors will vary wildly between them
- ✗ grow one large culture and count survivors several times; the counts will show the cause
- ✗ treat the bacteria with heat before the virus; if resistance appears, the heat rather than the virus caused it, and the change has some other cause
- ✗ the question is undecidable, since bacteria lack a heredity like that of higher creatures

**What really happened:** Salvador Luria and Max Delbruck showed in 1943 with the fluctuation test that resistance mutations arise randomly.  
**Source:** https://en.wikipedia.org/wiki/Luria%E2%80%93Delbr%C3%BCck_experiment

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 136. `MED-1946-BACTERIA-MIX-HEREDITY`

*medicine/biology · discovery 1946 · puzzle written as of 1913 · why audited: random 20%*

**Puzzle:** Bacteria multiply by splitting in two, and no mating has ever been seen in them; most think they have no heredity like that of plants and animals. Some kinds of bacteria can be found that cannot make one or another of the foods they need.

**Question:** What might happen when two kinds, each unable to make a different food, are grown together?

- ✅ **Correct:** a few cells arise able to make both: the kinds can trade traits
- ✗ only the two old kinds remain, since bacteria keep their heredity apart, being too simple
- ✗ all the cells die, since each kind poisons the other in the same broth
- ✗ every cell becomes able to make both foods, by feeding on the other

**What really happened:** Joshua Lederberg and Edward Tatum reported genetic recombination in bacteria in 1946.  
**Source:** https://en.wikipedia.org/wiki/Bacterial_conjugation

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 137. `MED-1946-MUSTARD-SHRINKS-LYMPH`

*medicine/biology · discovery 1946 · puzzle written as of 1920 · why audited: random 20%*

**Puzzle:** Soldiers who died after exposure to the blistering war gas were found to have wasted bone marrow and lymph glands, and very few white cells left in their blood. Cancers of the lymph glands are made of fast-dividing white cells.

**Question:** What use might the poison gas, or its relatives, have?

- ✅ **Correct:** small doses might shrink cancers of the white cells
- ✗ only harm, since anything that harms the marrow must shorten life
- ✗ it might heal wounds, since it dries and hardens the injured skin
- ✗ it might be used to raise the white cells of the blood when they are too low

**What really happened:** Louis Goodman and Alfred Gilman's nitrogen mustard trials (from 1942) were published in 1946, founding chemotherapy.  
**Source:** https://en.wikipedia.org/wiki/Mustard_gas

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 138. `MED-1947-SHOCK-RESTARTS-HEART`

*medicine/biology · discovery 1947 · puzzle written as of 1899 · why audited: random 20%*

**Puzzle:** When the heart muscle falls into fine disordered twitching, it pumps no blood and death follows in minutes. It has been found in dogs that a strong electric shock applied across the heart can stop this twitching.

**Question:** What might be done for patients whose hearts fall into twitching during operations?

- ✅ **Correct:** pass a brief strong current through the exposed heart to end the disorder
- ✗ inject large doses of digitalis into the heart, which strengthens its beat
- ✗ massage the heart by hand for as long as needed, until it recovers of itself
- ✗ it is hopeless, since such a disorder in man is always fatal

**What really happened:** Claude Beck first successfully defibrillated a human heart in 1947.  
**Source:** https://en.wikipedia.org/wiki/Defibrillation

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 139. `MED-1952-ONLY-THE-INSIDE-ENTERS`

*medicine/biology · discovery 1952 · puzzle written as of 1951 · why audited: random 20%*

**Puzzle:** Viruses that attack bacteria are made of protein and nucleic acid, about half of each. Their protein can be marked with radioactive sulphur, which their nucleic acid lacks, and their nucleic acid with radioactive phosphorus, which their protein lacks. Infected bacteria can be whirled in a kitchen mixer to strip off whatever is left clinging to their outside, and then spun down.

**Question:** Where might each marked part be found after infection?

- ✅ **Correct:** most of the phosphorus inside the bacteria that go on to make new viruses, and most of the sulphur in the stripped-off coats
- ✗ most of each label inside the bacteria, the whole virus entering the cell and breaking down there before new viruses form from its parts
- ✗ most of the sulphur inside the bacteria and most of the phosphorus left outside, the protein going in
- ✗ both labels left outside, the virus acting from the surface through a poison that passes the wall

**What really happened:** Alfred Hershey and Martha Chase showed in 1952 that phage DNA, not protein, enters the bacterium.  
**Source:** https://en.wikipedia.org/wiki/Hershey–Chase_experiment

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 140. `MED-1952-TWO-REMEDIES-AT-ONCE`

*medicine/biology · discovery 1952 · puzzle written as of 1913 · why audited: random 20%*

**Puzzle:** Germs treated with a remedy for some time may become fast to it, so that it no longer harms them; this has been seen with the arsenic remedies for sleeping sickness. Consumption needs treatment for many months.

**Question:** How might such resistance be prevented in long treatment?

- ✅ **Correct:** give two or three remedies together, since germs that are fast to all of them at once are rare
- ✗ give one remedy alone in very large doses, so that every germ is killed before it can change
- ✗ give one remedy for a short time only, then stop it for a month so the germs lose their fastness
- ✗ change the patient's food every week, which keeps the germs far too weak ever to become fast

**What really happened:** Medical Research Council trials from 1950 to 1952 showed that combining streptomycin, PAS and later isoniazid prevented resistance.  
**Source:** https://en.wikipedia.org/wiki/Management_of_tuberculosis

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 141. `MED-1953-SUSSEX-SKULL-FORGERY`

*medicine/biology · discovery 1953 · puzzle written as of 1913 · why audited: random 20%*

**Puzzle:** Pieces of a skull with a large, human-like braincase have been dug from gravel in southern England, together with a jaw that looks like an ape's but with flat-worn teeth. They are proclaimed a link between apes and man, older than any other human remains.

**Question:** What might later tests of the bones show?

- ✅ **Correct:** the jaw is from a modern ape, stained and its teeth filed, joined falsely to a human skull
- ✗ the find is indeed the oldest of men, from whom all other races are descended in their turn
- ✗ the jaw and skull are both from one early ape, which had a large brain
- ✗ the bones are of a sick modern man, whose jaw grew in an odd shape, with teeth worn down

**What really happened:** In 1953 Weiner, Oakley and Le Gros Clark proved the Piltdown Man a forgery.  
**Source:** https://en.wikipedia.org/wiki/Piltdown_Man

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 142. `MED-1953-TUMOUR-FEEDS-NERVE-GROWTH`

*medicine/biology · discovery 1953 · puzzle written as of 1950 · why audited: random 20%*

**Puzzle:** A piece of a mouse tumour grafted onto the body wall of a chick embryo becomes thickly filled with nerve fibres, and nearby nerve ganglia grow far larger than normal. When the tumour is grafted instead onto the membrane outside the embryo, where it shares only the embryo's blood stream and touches none of its nerves, the ganglia of the embryo still grow far larger than normal.

**Question:** What might explain this?

- ✅ **Correct:** the tumour gives off a substance into the blood that makes certain nerve cells grow and send out many fibres
- ✗ the tumour cells turn into nerve cells themselves and send fibres along the blood vessels into the embryo
- ✗ the ganglia grow larger to make up for nerve tissue the tumour destroys, as a liver regrows a lost part
- ✗ the nerves of the embryo grow toward the graft only because it offers them more room than the tissues about them do, room alone drawing them in

**What really happened:** Rita Levi-Montalcini and Viktor Hamburger showed by 1953 that a mouse sarcoma releases a diffusible nerve growth factor.  
**Source:** https://en.wikipedia.org/wiki/Nerve_growth_factor

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 143. `MED-1955-DARK-MOTHS-SOOTY-TREES`

*medicine/biology · discovery 1955 · puzzle written as of 1875 · why audited: random 20%*

**Puzzle:** Near the smoky manufacturing towns, a black kind of a common moth, once very rare, now far outnumbers the pale speckled kind. The moths rest by day on tree trunks, which near the towns are blackened by soot and bare of pale lichens. Birds hunt such moths by sight.

**Question:** What might explain the change?

- ✅ **Correct:** birds find and eat more of the pale moths on the dark trunks, so the black kind survives and spreads
- ✗ the soot on the trunks stains the pale moths black, and the stain is handed on to their kind
- ✗ the smoke poisons the pale moths, but spares the black ones, whatever birds may do
- ✗ the black moths fly in from far away, each year, drawn to the light of the towns

**What really happened:** Bernard Kettlewell's release-recapture experiments in 1953 to 1955 showed selective bird predation.  
**Source:** https://en.wikipedia.org/wiki/Peppered_moth_evolution

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 144. `MED-1955-DUMMY-PILL-THIRD-IMPROVE`

*medicine/biology · discovery 1955 · puzzle written as of 1913 · why audited: random 20%*

**Puzzle:** Doctors have long given harmless dummy remedies to please patients, and many say they feel better. When a new remedy is tried, patients' hopes and the doctor's manner may make them report improvement.

**Question:** What share of patients might report relief on a dummy pill in careful trials?

- ✅ **Correct:** about a third, so a fair trial must compare the remedy with a dummy
- ✗ very few, since a dummy pill acts only on the most easily led, and a trial can ignore it
- ✗ almost all, so that a remedy can be judged only by the doctor's own long experience
- ✗ only those who are weak in mind, sound ones staying unmoved

**What really happened:** Henry Beecher published 'The Powerful Placebo' in 1955.  
**Source:** https://en.wikipedia.org/wiki/Henry_K._Beecher

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 145. `MED-1955-MUTATIONS-MAPPED-WITHIN-A-GENE`

*medicine/biology · discovery 1955 · puzzle written as of 1953 · why audited: random 20%*

**Puzzle:** Mutant phages of one kind fail to grow on a certain strain of bacteria, while normal phages grow on it. When bacteria are infected with two different such mutants at once, a few normal phages can arise by the exchange of parts, and even one normal phage in a hundred million can be found by plating on that strain. Many independent mutants of this kind, all spoiling the same function, have been collected.

**Question:** What might be found on crossing these mutants in pairs?

- ✅ **Correct:** they map to many separate points in a line along one short stretch, so that the gene itself is divided into hundreds of sites that exchange can separate
- ✗ they always fail to give normal phages, since every mutation in one gene lies at the same single point, which every exchange of parts leaves whole
- ✗ they give normal phages in every pair at just the same rate, whatever pair is crossed, so that they fall in a jumble without any order
- ✗ they map to points scattered at random over the whole of the phage's heredity, rather than grouped in one place

**What really happened:** Seymour Benzer mapped hundreds of rII mutations within a single gene of phage T4 from 1955, showing that the gene is divisible by recombination.  
**Source:** https://en.wikipedia.org/wiki/Seymour_Benzer

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 146. `MED-1957-CALMING-DRUG-LIFTS-THE-MOOD`

*medicine/biology · discovery 1957 · puzzle written as of 1956 · why audited: random 20%*

**Puzzle:** A new drug, made by slightly changing the ring structure of chlorpromazine, which calms agitated patients in mental hospitals, is tried on hundreds of such patients. It calms the agitated ones poorly. Among those treated are a few patients sunk in deep and lasting melancholy.

**Question:** What might happen to the melancholic patients?

- ✅ **Correct:** after some weeks many of them lose their gloom, rising in mood and activity, so the drug relieves melancholy rather than calming
- ✗ they sink deeper into gloom, since a drug that calms agitation must also dull every feeling, and so their treatment has to be stopped early
- ✗ they fall into a deep sleep within hours, the drug acting on them as a strong sleeping draught
- ✗ they become wildly excited within a day, the drug turning their stupor into mania in every case

**What really happened:** Roland Kuhn reported in 1957 that imipramine relieves depression, the first tricyclic antidepressant.  
**Source:** https://en.wikipedia.org/wiki/Imipramine

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 147. `MED-1959-MOTH-SCENT-CALLS-MATES`

*medicine/biology · discovery 1959 · puzzle written as of 1950 · why audited: random 20%*

**Puzzle:** A caged female silk moth draws males from far off, even downwind, and males whose feathery feelers have been cut away no longer come. A female shut in a sealed glass jar draws none, though they can see her. Glands at the tip of her body, when cut out and laid on paper, draw the males as she does.

**Question:** What might draw the males?

- ✅ **Correct:** a scent substance given off by her glands in tiny amounts, which the males smell with their feelers
- ✗ invisible rays given off by her body, which the males take in through their feelers as aerials
- ✗ a high humming of her wings, too high for us to hear, which the males hear through their feelers
- ✗ the heat of her body, which the feelers can feel from far off as warmth carried down the wind

**What really happened:** Adolf Butenandt identified bombykol, the first characterised pheromone, in 1959.  
**Source:** https://en.wikipedia.org/wiki/Bombykol

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 148. `MED-1959-SLANTED-EDGE-CELLS`

*medicine/biology · discovery 1959 · puzzle written as of 1930 · why audited: random 20%*

**Puzzle:** The firing of a single nerve fibre can now be recorded with fine wires and amplifiers. Fibres from the eye fire when light falls on a small patch of the retina.

**Question:** What might cells in the seeing part of the brain respond to best?

- ✅ **Correct:** a line or edge of light at a particular slant, falling in one part of the field
- ✗ a small round spot of light in one place, just as is found for the fibres from the eye
- ✗ the whole field lit evenly, a blank field free of edges or shapes
- ✗ the faces of other animals of their kind, and those shapes alone

**What really happened:** David Hubel and Torsten Wiesel reported orientation-selective neurons in cat visual cortex in 1959.  
**Source:** https://en.wikipedia.org/wiki/Hubel_and_Wiesel

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 149. `MED-1960-SMALL-CHROMOSOME-IN-LEUKAEMIA`

*medicine/biology · discovery 1960 · puzzle written as of 1958 · why audited: random 20%*

**Puzzle:** New methods of spreading cells allow the chromosomes of single human cells to be counted and seen, and the normal number has just been found to be forty-six. It has long been suggested that tumours arise from cells with abnormal chromosomes. Cells from the blood of several patients with chronic myeloid leukaemia are examined with these methods.

**Question:** What might be found?

- ✅ **Correct:** the same single small, shortened chromosome in the leukaemic cells of each patient, missing from their other cells
- ✗ a wild mixture of chromosome numbers in each leukaemic cell, differing from one cell and patient to the next, following a new pattern each time
- ✗ an extra whole chromosome, the same in each patient, present in all the cells of the body from birth
- ✗ chromosomes just like those of healthy cells, since this kind of leukaemia leaves the chromosomes untouched

**What really happened:** Peter Nowell and David Hungerford found the Philadelphia chromosome in chronic myeloid leukaemia in 1960.  
**Source:** https://en.wikipedia.org/wiki/Philadelphia_chromosome

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 150. `MED-1961-NEWBORN-MICE-LACK-THE-GLAND`

*medicine/biology · discovery 1961 · puzzle written as of 1958 · why audited: random 20%*

**Puzzle:** The thymus, a gland in the chest, is large in the young and shrinks in the adult, and removing it from grown animals has little clear effect. In newborn mice it is crowded with small round cells like those of the lymph glands, which make the body's defences against germs and against grafts of foreign tissue.

**Question:** What might happen to mice whose thymus is removed on the day of birth?

- ✅ **Correct:** they grow few lymph cells, accept grafts of skin from mice of other strains and waste away from infections
- ✗ they grow up just as other mice do, since removing the gland makes little clear difference in grown ones
- ✗ they grow far larger than other mice, since in the young the gland holds back the growth of the body
- ✗ they throw off grafts of skin from other mice far faster than usual, the gland having held their defences back

**What really happened:** Jacques Miller showed in 1961 that mice thymectomised at birth lack immune responses.  
**Source:** https://en.wikipedia.org/wiki/Jacques_Miller

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 151. `MED-1961-SAFE-DRUG-HARMS-UNBORN`

*medicine/biology · discovery 1961 · puzzle written as of 1913 · why audited: random 20%*

**Puzzle:** Remedies are tested on animals and given to adults; if harmless to the mother they are thought harmless to the child in the womb. The limbs of the child are formed in the first weeks of pregnancy.

**Question:** Might a drug harmless to the mother harm her unborn child?

- ✅ **Correct:** yes: a drug taken in early weeks may deform the child's growing limbs
- ✗ impossible: any drug harmless to the mother must be harmless to the child as well
- ✗ yes, but only if given in doses that would also poison the mother herself
- ✗ impossible: the child takes only plain food and the air it needs from the mother's blood

**What really happened:** William McBride and Widukind Lenz identified thalidomide as a cause of birth defects in 1961.  
**Source:** https://en.wikipedia.org/wiki/Thalidomide_scandal

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 152. `MED-1961-SPLEEN-LUMPS-FROM-ONE-CELL`

*medicine/biology · discovery 1961 · puzzle written as of 1958 · why audited: random 20%*

**Puzzle:** Mice given a dose of X-rays that destroys their blood-forming marrow can be saved by injecting marrow cells from another mouse. Ten days after the injection, small lumps appear on the spleen, their number in direct proportion to the number of cells injected, and each lump holds red cells, white cells and cells that make platelets, all together.

**Question:** What might each lump be?

- ✅ **Correct:** the offspring of a single injected cell, able to make every kind of blood cell and also more cells like itself
- ✗ a gathering of many injected cells of different kinds, each kind making only cells like itself and keeping to its own kind
- ✗ a growth of the spleen's own surviving cells, roused into making blood by the dose of X-rays
- ✗ a small tumour started by the X-rays, the injected cells standing apart from it

**What really happened:** James Till and Ernest McCulloch showed in 1961 that spleen colonies arise from single multipotent marrow cells.  
**Source:** https://en.wikipedia.org/wiki/Ernest_McCulloch

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 153. `MED-1961-SWITCH-HELD-OFF-BY-BLOCKER`

*medicine/biology · discovery 1961 · puzzle written as of 1955 · why audited: random 20%*

**Puzzle:** Gut bacteria grown on glucose make almost none of the ferment that splits milk sugar, but within minutes of being given milk sugar they make it in large amounts. Some mutant bacteria make the ferment at all times, with or without milk sugar, and in crosses this mutant change acts on genes on both of the cell's copies of that region.

**Question:** How might milk sugar call forth the ferment?

- ✅ **Correct:** a gene makes a blocking substance that keeps the ferment's genes switched off, and milk sugar takes the blocker away
- ✗ milk sugar acts as a mould on which the cell shapes a new ferment, each molecule of ferment folding itself around the sugar
- ✗ the ferment is always made in full, but lies idle in the cell until the milk sugar arrives and sets it working
- ✗ milk sugar itself is turned directly into the ferment inside the cell, so the more sugar there is the more ferment is made

**What really happened:** François Jacob and Jacques Monod proposed the operon model of gene regulation in 1961.  
**Source:** https://en.wikipedia.org/wiki/Lac_operon

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 154. `MED-1964-HELPING-KIN-SPREADS-TRAITS`

*medicine/biology · discovery 1964 · puzzle written as of 1875 · why audited: random 20%*

**Puzzle:** Worker bees and ants never breed, yet labour and even die for the hive, and their traits are finely suited to this. By natural selection, traits should spread only if they help their bearers leave more young. The workers are all daughters of one queen.

**Question:** How might such helpers come about by natural selection?

- ✅ **Correct:** by helping close relatives who carry the same hereditary traits, so the traits spread through them
- ✗ by chance alone, for natural selection is powerless over creatures that stay childless
- ✗ for the good of the species as a whole, which selection favours over the single animal
- ✗ because the workers' habits, learned in life, are passed on to the queen's young

**What really happened:** W. D. Hamilton published the genetical theory of social behaviour in 1964.  
**Source:** https://en.wikipedia.org/wiki/Kin_selection

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 155. `PHY-1886-RAYS-THROUGH-HOLED-POLE`

*physics · discovery 1886 · puzzle written as of 1875 · why audited: random 20%*

**Puzzle:** In tubes emptied almost wholly of air, rays leave the negative pole and travel to the far end, and are bent by a magnet as negative electricity would be. If the negative pole is a plate pierced with holes, something might also travel the other way.

**Question:** What might be seen behind such a pierced negative pole?

- ✅ **Correct:** rays of positive charge, much heavier and bent far less by a magnet, streaming out through the holes
- ✗ light from the glowing gas alone, since every ray in the tube flows from the negative pole
- ✗ the same rays from the negative pole, bent back by the plate and then sent out again through the holes
- ✗ a faint glow of the gas behind the pole, lit by the same rays leaking round, through the holes

**What really happened:** Eugen Goldstein discovered canal rays in 1886.  
**Source:** https://en.wikipedia.org/wiki/Anode_ray

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 156. `PHY-1888-METAL-PRISM-BENDS-TO-THE-EDGE`

*physics · discovery 1888 · puzzle written as of 1887 · why audited: random 20%*

**Puzzle:** Metals are so opaque that their refractive index has been inferred only indirectly, from light reflected at their surfaces. Silver, gold and copper can be deposited by electrolysis as wedge-shaped films on platinised glass, so thin at the edge that light passes through them. A narrow beam is sent through such a wedge, which forms a prism with a tiny angle.

**Question:** How might a silver wedge bend the transmitted beam?

- ✅ **Correct:** bend it toward the thin edge, the index of silver being well under one
- ✗ bend it strongly away from the thin edge, the index of silver being several units like the densest glass
- ✗ let it pass straight through unbent, a metal layer that thin being far too slight to refract light at all
- ✗ spread it into colours far more widely than glass, while bending it away from the edge like any prism

**What really happened:** August Kundt found in 1888 that thin prisms of silver, gold and copper have refractive indices below one.  
**Source:** https://en.wikipedia.org/wiki/August_Kundt

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 157. `PHY-1889-MOVING-ARM-SHORTENS`

*physics · discovery 1889 · puzzle written as of 1887 · why audited: random 20%*

**Puzzle:** A very careful test sent light to and fro along two arms at right angles, one along and one across the earth's motion through the ether, expecting the light in the arm along the motion to come back a little later. The instrument could have shown a delay many times smaller than the one expected, yet no delay at all was found. The forces holding the particles of a body together are thought to be electrical, and the field around a moving charge has been worked out to be squashed along its line of motion.

**Question:** What might explain the missing delay?

- ✅ **Correct:** every body moving through the ether shortens along its motion by just the amount needed to hide the delay
- ✗ every body moving through the ether lengthens along its line of motion, by just the amount needed to make the two beams of light come back together
- ✗ the light leaving each mirror is carried along with the speed of the instrument, as a ball thrown from a moving cart is, so both beams always take the same time
- ✗ the delay is real but the light in the arm across the motion is delayed by the same amount, the two delays being always equal

**What really happened:** George FitzGerald (1889) and Hendrik Lorentz (1892) proposed that bodies moving through the ether contract along their motion.  
**Source:** https://en.wikipedia.org/wiki/Length_contraction

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 158. `PHY-1889-SPARK-VOLTAGE-HAS-A-MINIMUM`

*physics · discovery 1889 · puzzle written as of 1888 · why audited: random 20%*

**Puzzle:** The voltage needed to make a spark leap between two metal balls in air grows with the width of the gap and with the pressure of the air: across a wider gap or in a denser gas it takes more. In tubes exhausted as far as the best pumps allow, a discharge is very hard to start at all. Air is now pumped slowly out of a vessel holding two such balls a millimetre apart, and the sparking voltage is measured at each pressure down to a small fraction of a millimetre of mercury.

**Question:** How might the sparking voltage change as the pressure falls?

- ✅ **Correct:** it falls at first and passes a lowest value before climbing steeply, being set by pressure times gap width
- ✗ it falls steadily in proportion to the pressure, so that the emptiest vessel of all would need the feeblest voltage to carry a spark
- ✗ it stays the same at every pressure, since the spark is carried by matter torn from the balls
- ✗ it falls as the square root of the pressure, the gap width playing a quite separate part

**What really happened:** Friedrich Paschen found in 1889 that sparking voltage depends on pressure times gap distance and has a minimum.  
**Source:** https://en.wikipedia.org/wiki/Paschen%27s_law

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 159. `PHY-1890-OLIVE-OIL-FILM-THICKNESS`

*physics · discovery 1890 · puzzle written as of 1889 · why audited: random 20%*

**Puzzle:** Camphor scrapings dance about on clean water, and a trace of oil on the surface stops them. A weighed drop of olive oil is put on a large basin of clean water of known area, where it spreads into a film just thick enough that the camphor still stops. The thickness of the film follows from the volume of the drop and the area it covers.

**Question:** About how thick might the film be?

- ✅ **Correct:** less than two millionths of a millimetre, near the size other methods suggest for a molecule
- ✗ about a thousandth of a millimetre, a thickness that would show the colours of a soap bubble in white light
- ✗ about a tenth of a millimetre, since oil clings to itself and floats on the water as a thick flat lens
- ✗ thinner without limit, the film spreading until it covers any basin

**What really happened:** Lord Rayleigh found in 1890 that an olive-oil film just able to stop camphor motion is under two millionths of a millimetre thick.  
**Source:** https://en.wikipedia.org/wiki/John_William_Strutt,_3rd_Baron_Rayleigh

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 160. `PHY-1895-WEAKER-AS-IT-WARMS`

*physics · discovery 1895 · puzzle written as of 1890 · why audited: random 20%*

**Puzzle:** Oxygen gas and many salts of iron are drawn weakly toward a magnet, much less than iron itself. Iron loses its strong magnetism suddenly when heated to a bright red. Careful measurements of how strongly oxygen and other such bodies are drawn can now be made from the cold of melting ice up to several hundred degrees.

**Question:** How might the pull on such weakly magnetic bodies change with temperature?

- ✅ **Correct:** it falls steadily as they are warmed, in inverse proportion to the temperature counted from the absolute zero
- ✗ it stays exactly the same at every temperature, since weak magnetism belongs to the atoms and heat leaves it alone
- ✗ it grows steadily as they are warmed, since the heat stirs the particles to answer the magnet
- ✗ it stays the same until a red heat and then vanishes suddenly, as the strong magnetism of iron does

**What really happened:** Pierre Curie established the inverse-temperature law of paramagnetism in 1895.  
**Source:** https://en.wikipedia.org/wiki/Curie%27s_law

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 161. `PHY-1896-RAYS-FROM-URANIUM`

*physics · discovery 1896 · puzzle written as of 1875 · why audited: random 20%*

**Puzzle:** Salts of uranium glow brightly for a time after being lit by the sun. Glowing substances are therefore studied to learn whether they give out any unseen rays that pass through black paper.

**Question:** What might uranium salts do to a photographic plate wrapped in black paper and kept in the dark?

- ✅ **Correct:** darken it, giving off of their own accord rays that pass through paper, without any sunlight
- ✗ darken it faintly, by the slow chemical action of fumes given off by the salts
- ✗ darken it, but only after the salts are first lit by sunlight, whose rays then pass through paper
- ✗ darken it only where the salt touches it, by a chemical action of the salt on the film

**What really happened:** Henri Becquerel discovered in 1896 that uranium salts emit penetrating radiation spontaneously.  
**Source:** https://en.wikipedia.org/wiki/Henri_Becquerel

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 162. `PHY-1897-CHARGE-ON-EACH-GAS-ION`

*physics · discovery 1897 · puzzle written as of 1896 · why audited: random 20%*

**Puzzle:** Gas given off in electrolysis carries a charge, and in damp air each charged particle becomes the centre of a cloud drop. The total charge of the cloud can be measured with an electrometer, its weight found by drying it, and the size of the drops from how fast the cloud settles, which gives the number of drops. From electrolysis, the charge carried by each hydrogen atom can be estimated from the number of molecules in a gram of hydrogen.

**Question:** How might the charge on each cloud drop compare with that on a hydrogen atom in electrolysis?

- ✅ **Correct:** about the same, suggesting a single natural unit of charge shared by ions in gases and in solution
- ✗ many thousands of times larger, since each cloud drop gathers up a great crowd of charged particles from the gas
- ✗ far smaller, a mere fraction of the hydrogen charge, since electricity in gases is spread thinly over many drops
- ✗ random from drop to drop, scattered over a wide range

**What really happened:** John Townsend found in 1897 that the charge on each gaseous ion is about the same as that on a hydrogen ion in electrolysis.  
**Source:** https://en.wikipedia.org/wiki/John_Sealy_Townsend

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 163. `PHY-1905-MOLECULAR-JIGGLING`

*physics · discovery 1905 · puzzle written as of 1890 · why audited: random 20%*

**Puzzle:** Tiny particles of pollen or of gum suspended in water move ceaselessly in an irregular dance. The motion never stops, is livelier in warmer and thinner liquids and for smaller particles, and is not caused by currents, light, or living force.

**Question:** What is the cause of this motion, and what might be learned from it?

- ✅ **Correct:** the particles are struck unevenly by the moving molecules of the liquid, so the motion could be used to count those molecules
- ✗ slight differences of temperature set up tiny convection currents in the liquid, which then carry the small particles to and fro
- ✗ the particles carry small electric charges and repel one another, so they are kept constantly in motion
- ✗ the particles are acted on by capillary forces at their surfaces that change as the liquid slowly evaporates

**What really happened:** Einstein's 1905 theory explained Brownian motion by molecular collisions, later confirmed by Perrin, proving atoms exist.  
**Source:** https://en.wikipedia.org/wiki/Brownian_motion

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 164. `PHY-1905-RELATIVITY`

*physics · discovery 1905 · puzzle written as of 1904 · why audited: random 20%*

**Puzzle:** Every attempt to detect the motion of the earth through the luminiferous aether, by optical or by electrical experiments, has failed, including a delicate interference experiment with light sent along two arms at right angles. To explain this, it has been proposed that bodies moving through the aether contract in the direction of motion by exactly the amount needed to hide the motion.

**Question:** What deeper principle might account for all these failures at once?

- ✅ **Correct:** the laws of nature and the speed of light are the same for every observer in uniform motion, so length and time depend on the observer
- ✗ the earth drags the aether along with it near its surface, hiding our motion through it
- ✗ the speed of light depends on the speed of the body that emits it, as with a stone thrown from a moving cart, so the ether is superfluous
- ✗ the aether is at rest with respect to the earth alone, which therefore occupies a privileged place

**What really happened:** Albert Einstein's special theory of relativity of 1905 holds that the speed of light is constant for all inertial observers.  
**Source:** https://en.wikipedia.org/wiki/Special_relativity

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 165. `PHY-1906-EACH-ELEMENT-ITS-OWN-RAYS`

*physics · discovery 1906 · puzzle written as of 1899 · why audited: random 20%*

**Puzzle:** X-rays falling on a plate of matter cause it to send out secondary X-rays in all directions. With light elements such as carbon, these are much like the rays that struck the plate. With plates of heavier metals, the secondary rays are found to differ from the first rays, and their power to pass through aluminium can be measured.

**Question:** What might the secondary rays from the heavier metals be like?

- ✅ **Correct:** each metal sends out rays of its own fixed penetrating power, the same whatever rays strike it, harder for the heavier metals
- ✗ each metal sends out rays exactly like those that strike it, only weaker, the metal itself adding zero rays of its own to them
- ✗ each metal sends out rays whose hardness depends only on how hard the first rays were, the metal being irrelevant
- ✗ each metal sends out only electric particles in place of rays, the secondary radiation being only a stream of charge

**What really happened:** Charles Barkla discovered characteristic X-rays of the elements from 1906.  
**Source:** https://en.wikipedia.org/wiki/Charles_Glover_Barkla

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 166. `PHY-1907-ROCK-CLOCK`

*physics · discovery 1907 · puzzle written as of 1904 · why audited: random 20%*

**Puzzle:** Uranium slowly changes through a chain of radioactive substances, and helium is given off along the way. Minerals rich in uranium always contain lead and helium, and the amount of lead seems greater in the older rocks.

**Question:** How might this be used?

- ✅ **Correct:** the ratio of lead to uranium in a mineral, with the known rate of change, gives its age, which may be enormous
- ✗ the colour of the uranium minerals, which darkens steadily with time, gives the age of the rock in thousands of years
- ✗ the lead shows only that the rock was once very hot, telling the heat it reached
- ✗ the amount of helium gives the depth at which the rock formed, rather than its age

**What really happened:** Bertram Boltwood used uranium-lead ratios in 1907 to date rocks up to 2.2 billion years.  
**Source:** https://en.wikipedia.org/wiki/Radiometric_dating

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 167. `PHY-1911-STAGGERED-EDDIES`

*physics · discovery 1911 · puzzle written as of 1905 · why audited: random 20%*

**Puzzle:** Behind a round rod held in a steady stream of water, the flow breaks into eddies that are carried downstream, and wires hum in the wind at a pitch that rises with the wind's speed. It had been thought the eddies form in matched pairs, one from each side of the rod at the same moment.

**Question:** How might the eddies really be arranged downstream?

- ✅ **Correct:** in two rows, the eddies of one row turning opposite to the other and placed midway between them, shed from each side in turn
- ✗ in matched pairs side by side, one from each side of the rod at the same moment, which keep their places as they drift downstream
- ✗ in one single row along the middle of the wake, each eddy formed by the joining of two smaller eddies from the two sides of the rod
- ✗ in random order, since eddies behind a rod form and vanish at random and so are unable to give the steady hum of a wire in the wind

**What really happened:** Theodore von Kármán analysed the stability of the staggered vortex street in 1911.  
**Source:** https://en.wikipedia.org/wiki/K%C3%A1rm%C3%A1n_vortex_street

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 168. `PHY-1913-FIELD-SPLITS-LINES`

*physics · discovery 1913 · puzzle written as of 1910 · why audited: random 20%*

**Puzzle:** A magnet splits the bright lines given out by atoms into several close lines. Many have looked for a like effect of an electric field and found none, but they could not hold a strong field in the glowing gas.

**Question:** What might a very strong electric field do to the lines of glowing hydrogen?

- ✅ **Correct:** split each line into parts, spread wider the stronger the field
- ✗ unchanged lines, for an electric field is unable to reach the charges inside an atom
- ✗ shift every line toward the red by the same amount, the lines all staying quite sharp
- ✗ dim the lines and finally put out the glow, without changing their places

**What really happened:** Johannes Stark (and independently Antonino Lo Surdo) observed electric splitting of spectral lines in 1913.  
**Source:** https://en.wikipedia.org/wiki/Stark_effect

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 169. `PHY-1914-SMEARED-BETA-SPEEDS`

*physics · discovery 1914 · puzzle written as of 1913 · why audited: random 20%*

**Puzzle:** The alpha rays of each radioactive substance leave it with one fixed speed. Photographs of beta rays bent by a magnet have shown a few sharp lines, suggesting that beta rays too come out with a few fixed speeds. A counter of single particles placed behind a slit can now count the beta rays bent through each angle.

**Question:** What might such counting show about the beta rays of one substance?

- ✅ **Correct:** they come out with every speed over a wide, continuous spread, the sharp lines being only a small extra part on top
- ✗ they come out with only a few fixed speeds, as the sharp lines show, and with empty gaps in between them
- ✗ they come out all with one single fixed speed, as alpha rays do, the lines showing only faults in the photographs
- ✗ they come out with speeds that change from hour to hour, the substance giving fast rays when fresh and slow later

**What really happened:** James Chadwick showed in 1914 that beta rays have a continuous energy spectrum.  
**Source:** https://en.wikipedia.org/wiki/Beta_decay

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 170. `PHY-1915-CURVED-GRAVITY`

*physics · discovery 1915 · puzzle written as of 1912 · why audited: random 20%*

**Puzzle:** The orbit of Mercury slowly turns about the sun by a small amount each century more than the attraction of all the known planets can explain. Searches for an unknown planet within its orbit have found nothing. Separately, experiments with torsion balances confirm to great precision that the weight of a body and its inertia are always exactly proportional, a coincidence that the theory of gravitation does not explain.

**Question:** What new understanding of gravitation might explain both facts?

- ✅ **Correct:** gravitation is a curving of space and time by matter in place of a force acting at a distance, and bodies follow it freely
- ✗ an undiscovered planet or ring of small bodies inside the orbit of Mercury disturbs it
- ✗ the attraction of gravitation falls off slightly faster than the inverse square of the distance
- ✗ the sun is somewhat flattened at its poles and so attracts Mercury unevenly

**What really happened:** Einstein's general theory of relativity of 1915 describes gravity as spacetime curvature and explains the 43 arcseconds per century of Mercury's perihelion.  
**Source:** https://en.wikipedia.org/wiki/General_relativity

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 171. `PHY-1916-STOPPED-COIL-THROWS-A-CURRENT`

*physics · discovery 1916 · puzzle written as of 1915 · why audited: random 20%*

**Puzzle:** Metals are supposed to conduct because they hold a swarm of free charged carriers, but it has never been shown by direct mechanical means whether these are the light negative particles of the cathode rays. A long coil of fine copper wire is wound on a wheel, set spinning fast about its axis, and then stopped suddenly, its ends joined by sliding contacts to a sensitive ballistic galvanometer.

**Question:** What might the galvanometer show at the moment of stopping, and what might it tell?

- ✅ **Correct:** a brief kick of current, the carriers running on by their own inertia, its size giving a charge-to-mass ratio near that of cathode-ray particles
- ✗ a brief kick of current, the carriers running on by their own inertia, its size giving a charge-to-mass ratio near that of hydrogen atoms in solution
- ✗ a steady needle, the carriers being bound so tightly to the copper atoms that they stop with the wire
- ✗ a kick of current lasting as long as the wheel had spun before it stopped, the turning wire storing up the charge as it goes round and round on its axis

**What really happened:** Tolman and Stewart showed in 1916 that a suddenly stopped rotating coil yields a current pulse whose charge-to-mass ratio matches the electron's.  
**Source:** https://en.wikipedia.org/wiki/Tolman%E2%80%93Stewart_experiment

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 172. `PHY-1918-CURRENT-ARRIVES-IN-GRAINS`

*physics · discovery 1918 · puzzle written as of 1917 · why audited: random 20%*

**Puzzle:** The current of a hot-wire valve is carried by electrons thrown off the hot wire, each bearing the same small charge, and each leaves the wire independently of the others, like drops in a shower of rain. When such a valve feeds a very sensitive amplifier and telephone, with the aerial taken away, a steady hiss is heard, and the hiss grows louder as the valve current is raised.

**Question:** What might the hiss tell the experimenter?

- ✅ **Correct:** the current comes in separate charged grains, so it flickers about its mean value by an amount from which each grain's charge can be worked out
- ✗ the hot wire trembles with its heat, and its trembling sets the current trembling in step with the wire's own swaying
- ✗ stray waves from distant sparks reach the amplifier through its wiring, and the valve merely makes them louder
- ✗ the gas left in the valve glows faintly, and its tiny flashes set the current flickering

**What really happened:** Walter Schottky showed in 1918 that the discreteness of electrons makes valve current fluctuate (shot noise), from which the electron charge can be found.  
**Source:** https://en.wikipedia.org/wiki/Shot_noise

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 173. `PHY-1919-SPOT-POLES-FLIP`

*physics · discovery 1919 · puzzle written as of 1913 · why audited: random 20%*

**Puzzle:** Sunspots are seats of strong magnetic fields and often come in pairs lying east and west of each other, of opposite magnetic sign. In one half of the sun, the leading spots of the pairs all have one sign, and in the other half, the other sign. The number of spots rises and falls over about eleven years.

**Question:** What might happen to the signs of the spots when a new eleven-year cycle begins?

- ✅ **Correct:** the signs reverse in both halves of the sun, so the full magnetic cycle takes about twenty-two years
- ✗ the signs stay the same from cycle to cycle, since the sun's magnetism is fixed like that of a bar magnet
- ✗ the signs become mixed at random in each half, since a new cycle is independent of the last
- ✗ the signs vanish, since the spots of a new cycle lack magnetism until it reaches its height

**What really happened:** George Ellery Hale and colleagues established in 1919 that sunspot polarities reverse each cycle.  
**Source:** https://en.wikipedia.org/wiki/Hale%27s_law

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 174. `PHY-1920-ELECTRIC-TWIN-OF-IRON`

*physics · discovery 1920 · puzzle written as of 1913 · why audited: random 20%*

**Puzzle:** Iron is strongly magnetised by a field and keeps part of its magnetism when the field is removed, so that its magnetism lags behind the field in a loop. Crystals of Rochelle salt are known to give strong electric charges when squeezed. Thin plates of the salt with metal faces can be placed in a varying electric field and their charge measured.

**Question:** How might the charge of the plates follow the field?

- ✅ **Correct:** much as a magnet's strength does: hugely, trailing behind in a closed curve, and holding some polarisation once the voltage is gone
- ✗ exactly in step with the field and in strict proportion to it, as in glass, with zero lag and the plates left wholly uncharged afterwards
- ✗ it stays uncharged, since a crystal that gives charge when squeezed takes charge from a field only when squeezed
- ✗ only while the field is rising, losing all of its charge the instant the field stops rising, since salts are unable to hold any charge

**What really happened:** Joseph Valasek discovered ferroelectric hysteresis in Rochelle salt in 1920.  
**Source:** https://en.wikipedia.org/wiki/Ferroelectricity

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 175. `PHY-1921-SLOW-ELECTRONS-PASS-ARGON`

*physics · discovery 1921 · puzzle written as of 1919 · why audited: random 20%*

**Puzzle:** Electrons shot through a gas are scattered by its atoms, and for fast electrons the atoms behave as if they had about the size found from the kinetic theory of gases. Little has been measured for very slow electrons, of a volt or less. Atoms of the inert gases hold their electrons in closed and very stable groups.

**Question:** What might be found for very slow electrons passing through argon?

- ✅ **Correct:** the atoms scatter them less and less as they slow, until near one volt the argon is almost as clear to them as empty space
- ✗ the atoms scatter them more and more as they slow, since a slow electron lingers near each atom and so is always caught or turned aside by it
- ✗ the atoms scatter them just as they scatter fast ones, since the size of an atom is the same whatever the electron's speed
- ✗ every slow electron is held fast by the first argon atom it meets, so that even a thin layer of the gas stops them all

**What really happened:** Carl Ramsauer found in 1921 that very slow electrons pass through argon almost unscattered (the Ramsauer-Townsend effect).  
**Source:** https://en.wikipedia.org/wiki/Ramsauer%E2%80%93Townsend_effect

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 176. `PHY-1922-SPACE-QUANTIZATION`

*physics · discovery 1922 · puzzle written as of 1916 · why audited: random 20%*

**Puzzle:** The theory of the atom has been extended to suppose that an orbit in a magnetic field may only take certain definite orientations, a notion many physicists regard as a mere formal device. Beams of silver atoms can be shot through a vacuum, and each atom acts as a tiny magnet.

**Question:** What would happen to a beam of atoms passed through a strongly uneven magnetic field?

- ✅ **Correct:** the beam would split into a few beams, the tiny magnets taking only certain fixed directions
- ✗ the beam would spread into one broad smear, since the tiny magnets must point in all possible directions equally
- ✗ the beam would pass straight through unchanged, as neutral atoms are immune to a magnet's force
- ✗ the whole beam would be bent to one side together, as each atom lines up with the field in transit

**What really happened:** Otto Stern and Walther Gerlach showed in 1922 that a silver atom beam splits in two in an inhomogeneous magnetic field.  
**Source:** https://en.wikipedia.org/wiki/Stern%E2%80%93Gerlach_experiment

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 177. `PHY-1924-BRIGHTNESS-SET-BY-MASS`

*physics · discovery 1924 · puzzle written as of 1919 · why audited: random 20%*

**Puzzle:** The masses of a number of double stars are known from their orbits, and their true brightness is known from their distances. Giant stars were thought to be made of rarefied gas and dwarf stars of dense matter, so that the two should follow quite different rules. A star is held up by the pressure of its gas and of its radiation against its own weight.

**Question:** How might the brightness of a star depend on its mass?

- ✅ **Correct:** the brightness rises steeply with the mass by one rule for giants and dwarfs alike, as theory gives for a ball of gas
- ✗ the brightness is the same for every mass, and depends only on the age of the star, every star fading at one rate from youth to old age
- ✗ the brightness falls as the mass rises, since heavier stars are more tightly squeezed and so let less of their inner heat escape
- ✗ the brightness is set by the colour of the star alone, red stars of every mass shining alike, and blue stars of every mass alike

**What really happened:** Arthur Eddington derived the mass-luminosity relation in 1924.  
**Source:** https://en.wikipedia.org/wiki/Mass%E2%80%93luminosity_relation

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 178. `PHY-1925-RAY-AND-ELECTRON-COUNTED-TOGETHER`

*physics · discovery 1925 · puzzle written as of 1924 · why audited: random 20%*

**Puzzle:** When X-rays are scattered by the electrons of a light gas, each scattered ray comes out with a lower frequency, and electrons are found recoiling from the scattering. Two point counters can each register single events, and an apparatus can mark when both fire within a thousandth of a second of each other. One counter is set to catch the recoiling electrons and the other the scattered rays.

**Question:** What might the two counters show?

- ✅ **Correct:** the two counters fire together far more often than chance would give, each electron leaving at the same instant as its scattered ray
- ✗ the two counters fire together only as often as chance, since energy is kept only on the average over many scatterings rather than in each one
- ✗ the electron counter fires a full second after the ray counter for each scattering, the electron being held back by the gas
- ✗ the ray counter stays silent, since a scattered ray spreads as a wave in all directions and is too weak anywhere

**What really happened:** Walther Bothe and Hans Geiger showed in 1925 by coincidence counting that the scattered X-ray and the recoil electron appear together.  
**Source:** https://en.wikipedia.org/wiki/Walther_Bothe

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 179. `PHY-1926-IONS-SHAKEN-FROM-THEIR-PLACES`

*physics · discovery 1926 · puzzle written as of 1922 · why audited: random 20%*

**Puzzle:** Crystals of silver bromide and silver chloride conduct electricity when warm, well below their melting points, and the current is carried by silver ions, as the silver that gathers at one electrode shows. In a perfect crystal every place is filled by an ion and none is left between them. The conduction rises very steeply with the temperature.

**Question:** What might explain how the ions move?

- ✅ **Correct:** heat shakes a few ions out of their places into the spaces between, leaving gaps, and both the loose ions and the gaps can wander
- ✗ the crystal melts along thin cracks between its grains, and the silver ions move freely through this thin liquid while the rest of the crystal stays solid
- ✗ neighbouring ions swap places with each other in pairs, twisting round one another, so that the crystal stays perfect and whole throughout
- ✗ the current is carried by electrons set free from the bromide, and the silver gathers only because the electrons drag it along

**What really happened:** Yakov Frenkel proposed in 1926 that ionic conduction in crystals is due to ions displaced into interstitial sites, leaving vacancies (Frenkel defects).  
**Source:** https://en.wikipedia.org/wiki/Frenkel_defect

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 180. `PHY-1927-WHOLE-GALAXY-TURNS`

*physics · discovery 1927 · puzzle written as of 1913 · why audited: random 20%*

**Puzzle:** Nearby stars show small motions that seem to follow two great streams in opposite directions. It has been suggested that our system of stars is a flat disc, and that the sun may lie well away from its centre.

**Question:** How might the stars of our system be moving?

- ✅ **Correct:** the whole disc turns about a distant centre, inner stars going faster
- ✗ they all move about at random, like the molecules of a gas, lacking any common motion
- ✗ they all fall slowly toward the sun, which lies at the centre of the system
- ✗ they stand still, and only the sun moves among them through space

**What really happened:** Jan Oort demonstrated the differential rotation of the galaxy in 1927 (after Lindblad, 1926).  
**Source:** https://en.wikipedia.org/wiki/Jan_Oort

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 181. `PHY-1932-SOUND-WAVES-RULE-A-GRATING`

*physics · discovery 1932 · puzzle written as of 1931 · why audited: random 20%*

**Puzzle:** A quartz plate made to vibrate electrically sends sound waves, far too high in pitch to hear, through a tank of liquid; the waves are only a fraction of a millimetre long, so the liquid becomes a row of thin layers alternately squeezed and thinned. Squeezed liquid bends light a little more than thinned liquid does. A narrow beam of light is sent through the tank across the path of the sound.

**Question:** What might be seen on a screen beyond the tank?

- ✅ **Correct:** a row of spots on each side of the beam, spaced as if it had crossed a ruled grating with the wavelength of the sound for its spacing
- ✗ a single spot moved sideways from its place, the whole beam bent away by the sound as by a prism
- ✗ the spot shaking to and fro at the pitch of the sound, too fast to follow, so that it merely looks broadened
- ✗ the spot dimmed evenly, the sound scattering the light out of the beam in every direction

**What really happened:** Debye and Sears, and Lucas and Biquard, showed in 1932 that ultrasonic waves in a liquid diffract light like a grating.  
**Source:** https://en.wikipedia.org/wiki/Acousto-optics

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 182. `PHY-1933-INVISIBLE-MASS`

*physics · discovery 1933 · puzzle written as of 1930 · why audited: random 20%*

**Puzzle:** Great clusters of nebulae hold many hundreds of members together by their mutual weight. The mass of a nebula can be estimated from how much light it gives. The speeds of nebulae within a cluster can now be measured by the shift of their spectral lines.

**Question:** Suppose the speeds turn out far too great for the visible mass to hold the cluster together. What would that most likely mean?

- ✅ **Correct:** the clusters hold much unseen matter that stays dark but adds its pull
- ✗ the clusters are flying apart and will be scattered across space within a short time
- ✗ the law of gravitation must be wrong at the great distances between nebulae
- ✗ the spectral shifts of nebulae are false measures of their speeds

**What really happened:** Fritz Zwicky found in 1933 that the Coma cluster requires far more mass than is visible: dark matter.  
**Source:** https://en.wikipedia.org/wiki/Dark_matter

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 183. `PHY-1936-MAGNETS-POINT-OPPOSITE-WAYS`

*physics · discovery 1936 · puzzle written as of 1932 · why audited: random 20%*

**Puzzle:** In some salts and oxides of manganese and chromium, the magnetism falls off with heating as if neighbouring atomic magnets pushed one another to point opposite ways, much as in iron they pull one another to point alike. In iron, this pull makes all the atomic magnets line up below a certain temperature.

**Question:** What might such a substance do when cooled far enough?

- ✅ **Correct:** its atomic magnets settle into two interleaved sets pointing opposite ways, so that it shows hardly any magnetism of its own however cold it gets
- ✗ its atomic magnets all turn to point alike, so that it becomes a strong magnet like iron once it is cold enough
- ✗ its atoms lose their magnetism entirely as their electrons pair off within each atom
- ✗ its magnetism grows without limit as it is cooled, as for any salt holding atomic magnets

**What really happened:** Louis Néel proposed antiferromagnetism in 1936: atomic moments ordered on two interleaved sublattices pointing opposite ways.  
**Source:** https://en.wikipedia.org/wiki/Antiferromagnetism

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 184. `PHY-1938-FRICTIONLESS-HELIUM`

*physics · discovery 1938 · puzzle written as of 1932 · why audited: random 20%*

**Puzzle:** Liquid helium, cooled below about two degrees above absolute zero, changes into a second form: its specific heat shows a sharp peak at the change, and below it the liquid stops boiling and becomes perfectly still, as if it conducted heat with extraordinary ease.

**Question:** What other striking property might this second form of helium have?

- ✅ **Correct:** it flows through the finest cracks with zero viscosity, as if without any friction
- ✗ it sets into a glassy solid under its own vapour pressure, so that it stops flowing through any opening
- ✗ it becomes extremely sticky, flowing more slowly than treacle through narrow tubes
- ✗ it separates into two liquids of different densities, the heavier one sinking to the bottom

**What really happened:** Kapitsa and, independently, Allen and Misener discovered superfluidity of helium-4 in 1938.  
**Source:** https://en.wikipedia.org/wiki/Superfluidity

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 185. `PHY-1939-EXTRA-ELECTRON-DARKENS-THE-SUN`

*physics · discovery 1939 · puzzle written as of 1936 · why audited: random 20%*

**Puzzle:** The continuous light of the sun's surface is absorbed by its gases far more strongly than its few free electrons and its hydrogen atoms could account for, since hydrogen atoms in their lowest state absorb only far ultraviolet light. Wave mechanics shows that a hydrogen atom can hold a second electron, though only very weakly. Metals in the sun's gas give up free electrons readily.

**Question:** What might cause most of the absorption of the sun's visible light?

- ✅ **Correct:** hydrogen atoms holding a second, weakly bound electron, which light of almost any colour can knock free
- ✗ free electrons scattering the light as they would in any hot gas, with the atoms playing only a small part, whatever the colour of the light
- ✗ fine dust of carbon floating in the sun's surface layers, blackening the light as soot does a flame
- ✗ hydrogen atoms in their lowest state, which absorb visible light strongly once heated enough

**What really happened:** Rupert Wildt identified the negative hydrogen ion as the main source of the sun's continuous opacity in 1939.  
**Source:** https://en.wikipedia.org/wiki/Rupert_Wildt

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 186. `PHY-1939-HEAVY-STAR-COLLAPSE`

*physics · discovery 1939 · puzzle written as of 1934 · why audited: random 20%*

**Puzzle:** It has been shown that a burnt-out star above a certain mass cannot be held up by its electrons, and that it may shrink to a ball of neutral heavy particles only a few miles across. It is suspected that even this may have a limit of mass.

**Question:** What might become of a still heavier star when its fuel is spent?

- ✅ **Correct:** it goes on shrinking without end, until even light is unable to escape from it
- ✗ it swells again into a giant star, its fuel renewed by the heat of shrinking
- ✗ it settles as a ball of neutral particles, however great its mass may be
- ✗ it cools slowly into a dark planet, much like a very much larger Jupiter

**What really happened:** J. Robert Oppenheimer and Hartland Snyder described continued gravitational collapse in 1939.  
**Source:** https://en.wikipedia.org/wiki/Oppenheimer%E2%80%93Snyder_model

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 187. `PHY-1940-SPLITS-WITHOUT-A-STRIKE`

*physics · discovery 1940 · puzzle written as of 1939 · why audited: random 20%*

**Puzzle:** Uranium nuclei split in two when struck by neutrons, setting free great energy. The theory of the nucleus as a charged drop suggests that the heaviest nuclei are only just held together against the push of their charges. A very sensitive chamber lined with a large amount of uranium is set up in a deep underground station, shielded from all sources of neutrons.

**Question:** What might the chamber record?

- ✅ **Correct:** a few splittings of uranium nuclei each hour, taking place of their own accord without any neutron to strike them
- ✗ a faint steady glow of light from the uranium, its nuclei giving off their stored energy slowly as light instead of by splitting
- ✗ as many splittings as beside a source of neutrons, the shielding of the station being of little account
- ✗ splittings only by day, since sunlight reaching down from above gives each nucleus the energy to split

**What really happened:** Georgy Flerov and Konstantin Petrzhak discovered spontaneous fission of uranium in 1940.  
**Source:** https://en.wikipedia.org/wiki/Spontaneous_fission

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 188. `PHY-1944-HEAT-TRAVELS-AS-A-WAVE`

*physics · discovery 1944 · puzzle written as of 1941 · why audited: random 20%*

**Puzzle:** Below about two degrees absolute, liquid helium conducts heat far better than any metal. It is pictured as two fluids mixed together: a part that flows without friction and carries no heat, and a normal part that carries all of it. The two parts can move through each other in opposite directions. A short pulse of heat is given to one end of a column of the cold liquid.

**Question:** How might the heat travel along the column?

- ✅ **Correct:** as a wave at a definite speed of about twenty metres a second, the two parts swinging against each other, so that heat moves like sound
- ✗ by slow spreading, as in any other liquid, only much faster, the warmth dying away steadily with distance as it passes
- ✗ all at once, the whole column warming at the same instant, since the frictionless part carries heat without delay
- ✗ as an ordinary sound wave, at the usual speed of sound in the liquid

**What really happened:** Vasily Peshkov observed second sound in superfluid helium in 1944, as predicted by Tisza and Landau.  
**Source:** https://en.wikipedia.org/wiki/Second_sound

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 189. `PHY-1946-TUNED-CIRCUIT-HASTENS-EMISSION`

*physics · discovery 1946 · puzzle written as of 1945 · why audited: random 20%*

**Puzzle:** An atomic nucleus whose spin can flip in a magnetic field gives off radio waves of its own accord only very rarely, the expected waiting time in free space being many millions of years, since radiation at such long wavelengths is so feeble. A sample holding such nuclei is placed inside a small tuned circuit, resonant at the flipping frequency and far smaller than the wavelength of the radio waves.

**Question:** What might the circuit do to the rate at which the nuclei radiate of their own accord?

- ✅ **Correct:** raise it greatly, by a factor that grows with the sharpness of the tuning and the smallness of the circuit
- ✗ leave it exactly as in free space, since the rate at which a nucleus radiates of its own accord is a fixed property of the nucleus alone, whatever surrounds it
- ✗ stop the radiation altogether, since the metal of the circuit absorbs every wave the nuclei give off, before it can leave the sample
- ✗ lower it slightly, since the circuit draws energy from the magnetic field that flips the spins and so steadies them

**What really happened:** Edward Purcell predicted in 1946 that coupling to a resonant circuit greatly enhances spontaneous emission.  
**Source:** https://en.wikipedia.org/wiki/Purcell_effect

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 190. `PHY-1947-LEVEL-SHIFT`

*physics · discovery 1947 · puzzle written as of 1938 · why audited: random 20%*

**Puzzle:** The relativistic theory of the electron predicts that two particular levels of hydrogen should have exactly the same energy. Careful spectroscopy has hinted at a small disagreement, close to the limit of precision. The theory of the electron interacting with its own radiation field gives infinite results, and is not trusted.

**Question:** What will probably be found by more precise measurement?

- ✅ **Correct:** the two levels differ slightly, because the electron is disturbed by its own interaction with the radiation field
- ✗ the two levels are exactly equal, and the hints were due to errors in the spectroscopes
- ✗ the two levels differ greatly, showing the relativistic theory of the electron is quite wrong
- ✗ the levels differ only in heavy hydrogen, because of the extra mass of its central particle

**What really happened:** Willis Lamb and Robert Retherford measured in 1947 the 2S-2P splitting in hydrogen explained by QED.  
**Source:** https://en.wikipedia.org/wiki/Lamb_shift

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 191. `PHY-1950-FAR-COMET-CLOUD`

*physics · discovery 1950 · puzzle written as of 1913 · why audited: random 20%*

**Puzzle:** Many comets come into the inner solar system on orbits so long that they take millions of years to return, and they come from every direction in the sky, not only near the plane of the planets. Their orbits show they belong to the sun, not to other stars.

**Question:** Where might these comets come from?

- ✅ **Correct:** a vast swarm of icy bodies far beyond the planets, nudged by stars
- ✗ the spaces between the stars, wandering in from other stars' families
- ✗ eruptions on the great outer planets, which throw them out into space
- ✗ the sun itself, which throws them off from time to time in great storms at its surface

**What really happened:** Jan Oort proposed in 1950 a distant spherical cloud of comets around the sun.  
**Source:** https://en.wikipedia.org/wiki/Oort_cloud

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 192. `PHY-1951-NUCLEI-HOTTER-THAN-HOT`

*physics · discovery 1951 · puzzle written as of 1949 · why audited: random 20%*

**Puzzle:** The magnetic nuclei of lithium in a crystal of lithium fluoride, held in a field, share energy among themselves within a small fraction of a second, but they come into balance with the heat of the crystal only over minutes. The field can be reversed so suddenly that the nuclei have no time to turn with it. Their state is then tested with weak radio waves at their resonance.

**Question:** What might the test show just after the reversal?

- ✅ **Correct:** more nuclei in the upper state than the lower, so that for a while they give out radio energy instead of taking it up
- ✗ the nuclei already turned to follow the new field, since a nucleus always lines up at once with any field it is placed in
- ✗ the nuclei pointing quite at random, so that they neither give out nor take up any radio energy at all for many minutes
- ✗ the nuclei taking up radio energy far more strongly than before, as cold nuclei always do

**What really happened:** Edward Purcell and Robert Pound produced a negative spin temperature in lithium fluoride in 1951.  
**Source:** https://en.wikipedia.org/wiki/Negative_temperature

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 193. `PHY-1953-CARBON-NEEDS-A-LEVEL`

*physics · discovery 1953 · puzzle written as of 1950 · why audited: random 20%*

**Puzzle:** Stars that have used up their hydrogen are thought to join helium nuclei into carbon. But two helium nuclei form a nucleus of beryllium that falls apart almost at once, and a third must strike in that brief time. Worked out with the known levels of carbon, this makes far too little carbon to account for its abundance in the universe.

**Question:** What might a physicist predict from this?

- ✅ **Correct:** that carbon has an excited level at just the energy of beryllium and helium together, which greatly speeds the joining
- ✗ that most carbon was made in the first minutes of the universe, before any stars had formed and while the whole of it was hot
- ✗ that carbon is made from lithium and helium, which join far more easily and far more often inside the stars than beryllium and helium do
- ✗ that carbon is made when four helium nuclei strike one another at the same instant

**What really happened:** Fred Hoyle predicted the 7.65 MeV excited state of carbon-12 in 1953, and Fowler's group soon found it.  
**Source:** https://en.wikipedia.org/wiki/Triple-alpha_process

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 194. `PHY-1956-PHOTONS-ARRIVE-TOGETHER`

*physics · discovery 1956 · puzzle written as of 1952 · why audited: random 20%*

**Puzzle:** Radio astronomers have measured the size of radio sources by recording the rise and fall of the signal strength at two separate aerials and comparing them, with no need to join the waves themselves. Now the light of a star, or of a lamp, is made to fall on two photocells some distance apart, and the tiny ripples in the current of each are compared.

**Question:** What might the comparison of the two cells show?

- ✅ **Correct:** the ripples of the two cells rise and fall together a little more often than by chance, more so the closer the cells, so the star's size can be found
- ✗ the ripples of the two cells rise and fall unrelated at any spacing, since each grain of light, as it arrives, is caught by one cell or the other
- ✗ the ripples always match exactly at any spacing, since both cells see light from the same star at the same instant
- ✗ the ripples rise and fall in opposite senses, since a grain of light caught by one cell is lost to the other

**What really happened:** Robert Hanbury Brown and Richard Twiss showed in 1956 that intensity fluctuations of light at two detectors are correlated (photon bunching).  
**Source:** https://en.wikipedia.org/wiki/Hanbury_Brown_and_Twiss_effect

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 195. `PHY-1957-CURRENT-RISES-FALLS-RISES`

*physics · discovery 1957 · puzzle written as of 1954 · why audited: random 20%*

**Puzzle:** In a junction of the two kinds of semiconductor, a thin layer between them holds no free charges and blocks the current in one direction. When very much more impurity is added to each side, this layer becomes only about a hundred atoms thick. Wave mechanics shows that an electron can pass through a thin enough barrier without the energy to climb over it.

**Question:** What might the current through such a junction do as a small forward voltage is raised?

- ✅ **Correct:** it first rises and then falls as the voltage is raised further, then rises again as electrons pass straight through the layer
- ✗ it stays near zero until the voltage is high enough for the electrons to climb right over the layer, and then it rises steeply
- ✗ it rises in strict proportion to the voltage, as it does in an ordinary wire, and keeps rising at every voltage whatever
- ✗ it flows only in the blocking direction, since the two sides of the junction have swapped their parts with so much impurity added

**What really happened:** Leo Esaki discovered the tunnel diode with its falling current-voltage region in 1957.  
**Source:** https://en.wikipedia.org/wiki/Tunnel_diode

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 196. `PHY-1957-THREADS-OF-FIELD-IN-A-LATTICE`

*physics · discovery 1957 · puzzle written as of 1954 · why audited: random 20%*

**Puzzle:** A superconductor drives a magnetic field out of itself, until the field is strong enough to destroy the superconductivity. Some alloys stay partly superconducting up to much stronger fields. In the theory of Ginzburg and Landau, for such materials the energy of a boundary between superconducting and normal regions is negative, and magnetic flux in a ring comes in fixed units.

**Question:** In what form might the field enter such an alloy?

- ✅ **Correct:** as a regular lattice of fine threads, each carrying one unit of flux
- ✗ spread evenly through the whole of the alloy, so that the field inside rises smoothly and the superconductivity weakens everywhere at once
- ✗ in thick layers of normal metal alternating with superconducting layers, like the pages of a book
- ✗ only along the outer surface of the alloy, to a depth of a few atoms, leaving the inside free of field

**What really happened:** Alexei Abrikosov predicted the vortex lattice in type-II superconductors in 1957.  
**Source:** https://en.wikipedia.org/wiki/Abrikosov_vortex

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 197. `PHY-1958-DISORDER-HOLDS-THE-WAVE-IN-PLACE`

*physics · discovery 1958 · puzzle written as of 1955 · why audited: random 20%*

**Puzzle:** In a perfect crystal the wave of an electron, or of a flipped spin, spreads freely from site to site, and a little disorder in the energies of the sites is thought only to scatter it, turning its spread into a slow random drift. Experiments on spins in doped silicon show the flipped spins staying put far longer than such a drift allows. A model is set up in which the wave can hop between neighbouring sites whose energies are scattered at random over a range.

**Question:** What might the model show when the range of site energies is large compared with the hopping?

- ✅ **Correct:** the wave stays held near where it began, its spread ceasing altogether, so it is trapped by the disorder alone
- ✗ the wave still spreads through the whole crystal by a slow random drift, however great the disorder, since a wave scattered at random always wanders off in the end
- ✗ the wave spreads faster than in the perfect crystal, helped along by the disorder
- ✗ the wave splits into two waves running in opposite directions forever

**What really happened:** Philip Anderson showed in 1958 that strong disorder stops diffusion and localises waves.  
**Source:** https://en.wikipedia.org/wiki/Anderson_localization

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 198. `PHY-1963-FAMILIAR-LINES-FAR-SHIFTED`

*physics · discovery 1963 · puzzle written as of 1960 · why audited: random 20%*

**Puzzle:** Several strong radio sources have been matched with faint objects that look like stars. Their light varies within months, and their spectra show broad bright lines at wavelengths that match no known element. Distant galaxies are known to show their lines moved toward the red, the farther the galaxy the more.

**Question:** What might these objects and their lines be?

- ✅ **Correct:** the lines are familiar ones of hydrogen moved far toward the red, so the objects are distant and outshine galaxies
- ✗ the lines belong to an unknown element, so the objects are nearby stars of our own galaxy made of matter unlike any known on earth
- ✗ the lines are made by strong magnetic fields, so the objects are nearby stars whose fields have split their lines beyond recognition
- ✗ the lines come from dust between us and the objects, so the objects are ordinary stars whose own lines are hidden behind the dust

**What really happened:** Maarten Schmidt identified the redshifted hydrogen lines of the quasar 3C 273 in 1963.  
**Source:** https://en.wikipedia.org/wiki/Quasar

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 199. `PHY-1963-STRIPES-MIRRORED-AT-RIDGE`

*physics · discovery 1963 · puzzle written as of 1961 · why audited: random 20%*

**Puzzle:** Ships towing instruments over the ocean floor have found long stripes in which the magnetism of the rocks is a little stronger or weaker than usual, running parallel to the great mid-ocean ridges. Lava records the direction of the earth's magnetic field as it cools, and the field is known to have reversed many times in the past.

**Question:** What might the stripes on the two sides of a ridge show?

- ✅ **Correct:** the same stripes mirrored on the two sides of the ridge, each being rock that cooled while the field pointed one way
- ✗ quite different patterns on the two sides of the ridge, each stripe being rock that was magnetised by lightning in some great storm
- ✗ stripes caused by bands of iron ore dropped by melting ice far out at sea, the pattern being unrelated to the ridge itself
- ✗ stripes of mud on the ocean floor magnetised by the sea's currents, which flow along the ridge and line up the grains of iron

**What really happened:** Frederick Vine and Drummond Matthews (and Lawrence Morley) explained the ocean magnetic stripes in 1963.  
**Source:** https://en.wikipedia.org/wiki/Vine%E2%80%93Matthews%E2%80%93Morley_hypothesis

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 200. `PHY-1964-ECHO-DELAYED-PASSING-THE-SUN`

*physics · discovery 1964 · puzzle written as of 1962 · why audited: random 20%*

**Puzzle:** Radar echoes have now been received from Venus and Mercury, and the round-trip times can be measured to a few millionths of a second. The general theory of relativity says that light passing near the sun is bent and that clocks run slow near it, but these effects have so far been tested only by the bending of starlight and the shift of spectral lines. A planet's echo can be timed when the planet lies nearly behind the sun.

**Question:** What might the theory predict for such echoes?

- ✅ **Correct:** a round trip that takes longer than the straight-line distance allows, the extra growing to some two hundred microseconds near the sun
- ✗ a round trip shorter than in flat space, since light near the sun falls toward it and gains speed, as a stone does, cutting the time by a measurable amount
- ✗ the same round trip as in flat space, since the bending of the path is too slight to change the time
- ✗ the echo lost entirely, since the sun swallows any radar wave passing near it

**What really happened:** Irwin Shapiro predicted in 1964 that radar echoes passing near the sun are delayed by general relativity.  
**Source:** https://en.wikipedia.org/wiki/Shapiro_time_delay

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 201. `PHY-1964-MISSING-TENTH-PARTICLE`

*physics · discovery 1964 · puzzle written as of 1962 · why audited: random 20%*

**Puzzle:** Short-lived particles of the same spin fall into a pattern: four of mass about 1232 million electron-volts, three of about 1385, and two of about 1530, each step down the row adding one unit of strangeness and having one fewer charge state. A new scheme that groups particles in families of eight and ten calls for one more member to complete the family of ten. A bubble chamber is searched for it.

**Question:** What might the search find?

- ✅ **Correct:** one negative particle near 1680 with three units of strangeness, long-lived as it can decay only slowly
- ✗ the multiplet is complete, since the mass sequence terminates with the 1530 pair and the pattern represents numerical coincidence
- ✗ a pair of neutral particles near 1600 rather than one, completing the family of ten with two new members
- ✗ a single negative particle near 1680 that breaks up at once into others, just like the rest of the family

**What really happened:** The Omega-minus baryon, predicted by the SU(3) decuplet, was discovered at Brookhaven in 1964.  
**Source:** https://en.wikipedia.org/wiki/Omega_baryon

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 202. `PHY-1967-RIGID-PLATES-TURN-ABOUT-POLES`

*physics · discovery 1967 · puzzle written as of 1965 · why audited: random 20%*

**Puzzle:** The ocean floor is known to spread from the mid-ocean ridges, the ridges being cut into pieces by faults along which the two sides slide past each other. Earthquakes are crowded into narrow belts, while broad regions between them are almost free of quakes and hardly deformed. Any motion of a rigid cap on a sphere is a turning about some axis through the centre.

**Question:** How might the motions of the earth's surface be described?

- ✅ **Correct:** as a few stiff caps each spinning round its own pole, the slipping breaks lying on circles centred there and the spreading growing with distance from it
- ✗ as a slow, even stretching of the whole surface as the earth swells, every point moving away from every other, the ridges marking where the stretching is strongest
- ✗ as many small blocks moving each in its own direction at random, jostled by currents in the mantle beneath them, so that the motions can be found only by measuring every block
- ✗ as a single shell sliding round the core, the whole surface turning together

**What really happened:** Dan McKenzie and Robert Parker (1967) and Jason Morgan (1968) described the surface as rigid plates rotating about poles.  
**Source:** https://en.wikipedia.org/wiki/Plate_tectonics

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______

---

## 203. `PHY-1967-WARMING-WITH-HUMIDITY-HELD`

*physics · discovery 1967 · puzzle written as of 1964 · why audited: random 20%*

**Puzzle:** Earlier estimates of the warming from doubling the carbonic acid gas in the air disagree wildly, partly because they treat the ground's heat balance alone. A column of air can be modelled in which heat is carried upward by convection wherever the air becomes too steep in temperature, and radiation is worked out layer by layer. Warmer air can hold more water vapour, itself a strong absorber of heat radiation, and observations suggest that the relative humidity of the air stays roughly the same as it warms.

**Question:** What might such a model find for a doubling of carbonic acid gas?

- ✅ **Correct:** a surface warming of about two degrees, nearly double the figure with the water vapour held fixed and a cooling of the high air above
- ✗ a warming of many tens of degrees, since vapour added by the warming adds more warming without end until the oceans boil
- ✗ a cooling of the surface, since the extra gas reflects sunlight back to space before it reaches the ground
- ✗ a warming far too small to measure, the gas already absorbing all the heat radiation it can

**What really happened:** Syukuro Manabe and Richard Wetherald found in 1967 that doubling CO2 warms the surface by about 2 degrees C with relative humidity held fixed.  
**Source:** https://en.wikipedia.org/wiki/Syukuro_Manabe

Decision: ☐ approve ☐ edit ☐ reject · codes: ______ · notes: ______
