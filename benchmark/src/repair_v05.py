# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Repairs after the modern-control screen of the 500 v0.4 items (D30, 21 Nov 2026).

Applied last by build_items.py. Each repair or drop is logged, with its audit rule v1
reason codes, in ../revision_log.csv. The screen used modern control models only
(OLMo-2 7B, Qwen2.5 7B); no time-frozen model has seen these items.
Every repaired item must be screened again before the lock. Round-2 repairs and drops
(screen r2) follow the round-1 block."""

# id -> fields to replace. "options" is (correct, [three distractors]).
REPAIRS = {
"CHE-1893-SIX-AROUND-THE-METAL": dict(
    puzzle="Cobalt salts join with ammonia to make several brightly coloured compounds holding six ammonias or fewer, and some of the chlorine in them cannot be thrown down by silver. The number of chlorines that silver can throw down falls by one for each ammonia taken away.",
    options=("the metal holds six groups at the corners of an eight-faced figure, a chlorine taking the place of each missing ammonia",
             ["the metal holds the groups in a flat ring of six about it, while the chlorines lie freely outside that ring",
              "the ammonias and chlorines are merely held loosely in the crystal, as water is held in many common salts",
              "each ammonia joins to one chlorine, and the pairs so made gather about the metal at random in the crystal"])),
"CHE-1894-HEAVY-NITROGEN-FROM-AIR": dict(
    options=("air holds a little of an unknown heavier gas that combines with nothing, mixed in with its nitrogen",
             ["the nitrogen of air holds a little hydrogen from the sea, which makes it lighter than the other nitrogen",
              "the nitrogen of air holds a little ozone made by lightning, which makes it slightly heavier than the other",
              "the leftover bubble is only water vapour, which no amount of drying can ever take out of the air"])),
"CHE-1895-SUN-ELEMENT-ON-EARTH": dict(
    options=("yes, as a light gas that combines with nothing, given off by those rare minerals when they are heated",
             ["no, for it can exist only in the great heat of the sun, and would change into other elements on cooling",
              "yes, as a heavy metal hidden in small amounts in the ores of iron, which shines yellow when it is heated",
              "no, for the line is only that of a known element shining in an unusual way in the great heat of the sun"])),
"CHE-1923-ELEMENT-72": dict(
    options=("in ores of zirconium, since it should resemble zirconium closely rather than the rare earths",
             ["among the rare earth minerals with more refined methods, since it must be one of that series",
              "in ores of tungsten and tin, since the heavy metals of that part of the table always lie together",
              "nowhere in nature, since it must be too unstable to have survived since the earth's formation"])),
"CHE-1924-SPINNING-SOLUTIONS": dict(
    options=("spin the solution very fast so that the molecules settle, and find that each protein has one fixed weight",
             ["measure how the solution freezes, and find that the proteins have no weight that can be measured at all",
              "weigh the dried solution on a fine balance, and find that every protein weighs as much as one amino acid",
              "measure the light scattered by the solution, and find that proteins are smaller than molecules of sugar"])),
"CHE-1926-ENZYME-CRYSTAL": dict(
    options=("obtain one ferment as pure crystals, and show that the crystals are protein and still fully active",
             ["show that each ferment acts only while the cell that made it still lives, so it is no chemical at all",
              "measure the heat that the ferments give out, which shows whether they act by chemistry or by life",
              "nothing can settle it, since ferments are a form of living force that no chemistry can ever reach"])),
"CHE-1941-OXYGEN-FROM-WATER": dict(
    options=("give the plant water made with a heavier kind of oxygen, and the oxygen given off will carry that mark",
             ["give the plant carbonic acid made with radioactive carbon, and the oxygen given off will carry that mark",
              "weigh the plant before and after, since any gain in weight shows that the oxygen came from the carbonic acid",
              "grow the plant in darkness, since the oxygen it then gives off must come from the water that it holds"])),
"INV-1886-FLUORIDE-MELT-METAL": dict(
    options=("dissolve its oxide in the melted Greenland mineral and pass a strong current through the melt",
             ["heat its oxide with charcoal in a great blast furnace, as is done with the ores of iron",
              "pass a far stronger current through a water solution of its salts until the metal forms",
              "boil its oxide in strong lye until the metal settles out, as copper settles from its solutions"])),
"INV-1910-RARE-GAS-SIGNS": dict(
    options=("fill long glass tubes with it, bent into letters, to make bright and lasting signs",
             ["mix it into the coal gas of street lamps, so that their flames burn a brilliant red",
              "give it to patients to breathe, like ether, to send them into a deep sleep for operations",
              "pack fruit and eggs in it, since the gas keeps them quite fresh for many years at a time"])),
"INV-1933-WIDE-SWING-BROADCAST": dict(
    options=("send the sound as wide swings in the frequency of the wave, and ignore its strength",
             ["send the wave at a far lower strength, so that the crackling finds less of it to break up",
              "use much longer waves, since these are known to suffer far less than short ones from storms",
              "place the receiving aerials deep underground, where the noise is weaker and the signal clearer"])),
"INV-1947-POD-DEVELOPED-PRINT": dict(
    options=("carry the developer in a sealed pod that rollers burst and spread between the film and a sheet",
             ["expose the film for a whole minute, since a long enough exposure makes the picture appear unaided",
              "make the picture from the heat of the scene, which leaves a lasting print on a wax sheet inside",
              "send the film by a fast messenger to a nearby shop with a darkroom, which returns it in the minute"])),
"INV-1962-RELAY-ON-ARTIFICIAL-MOON": dict(
    options=("put a relay station high above the earth where both shores can see it, to pass the waves on",
             ["send them over cables of ordinary telephone wire laid along the sea floor",
              "use longer waves instead, which bend round the earth and carry every bit as much detail",
              "use far stronger senders, since short waves pass beyond the horizon once strong enough"])),
"MED-1933-STARCHY-GRUEL-SWELLING": dict(
    options=("the gruel fills them, but gives far too little protein to grow",
             ["a worm taken from the ground at weaning, which eats away the food",
              "the strong heat of the sun on young children no longer carried by their mothers",
              "a fever caught from cattle at weaning, which then spreads from child to child"])),
"MED-1934-SAME-FOOD-ONE-SURVIVES": dict(
    options=("one kind always drives the other out in the end, since both cannot live on one food alone",
             ["both kinds live on together for ever, each settling at half of the number it reaches alone",
              "the two kinds join together into a single new kind, which shares the traits of both of them",
              "both kinds die out together, since each one spoils the fluid for the other in a few days"])),
"MED-1952-TWO-REMEDIES-AT-ONCE": dict(
    options=("give two or three remedies together, since germs that are fast to all of them at once are rare",
             ["give one remedy alone in very large doses, so that every germ is killed before it can change",
              "give one remedy for a short time only, then stop it for a month so the germs lose their fastness",
              "change the patient's food every week, which keeps the germs far too weak ever to become fast"])),
"MED-1961-THREE-LETTER-CODE": dict(
    options=("three, read one after another from a fixed starting point, with no marks between them",
             ["one, each of the four kinds standing by itself for a whole group of five protein units",
              "two, giving sixteen pairs, which is enough because some of the protein units are alike",
              "a varying number, set by the shape the chain happens to take at each point along it"])),
"PHY-1887-LIGHT-DISCHARGES-METAL": dict(
    options=("it makes a plate charged with negative electricity lose its charge, but not one charged positively",
             ["it does nothing to the charge at all, since light has no electric action of any kind on metals",
              "it makes the plate gain a still stronger charge of the same kind as the one it already holds",
              "it makes the plate lose its charge equally fast, whether it was charged negative or positive"])),
"PHY-1911-DROPS-SHOW-TRACKS": dict(
    options=("let damp air swell suddenly, so that mist gathers along the ray's trail, and photograph it",
             ["count the faint flashes its charged atoms make on a glowing screen, one by one, under a lens",
              "measure how fast it lets the charge leak away from a charged gold leaf held in moist air",
              "send it through a thin gas flame, which flickers at every point where the ray crosses it"])),
"PHY-1939-HEAVY-STAR-COLLAPSE": dict(
    options=("it goes on shrinking without end, until no light at all can escape from it",
             ["it swells again into a giant star, its fuel renewed by the heat of shrinking",
              "it settles as a ball of neutral particles, however great its mass may be",
              "it cools slowly into a dark planet, much like a very much larger Jupiter"])),
"PHY-1959-LIGHT-CLIMBING-TOWER": dict(
    question="What might light sent up such a tower be found to show on arrival?",
    options=("a frequency lowered by just that tiny amount, which very sharp methods are able to measure",
             ["exactly the same frequency as it had at the foot of the tower, however high it may climb",
              "a frequency raised by that tiny amount, just as light falling into a well would be lowered",
              "the same frequency but a dimmer light, its brightness lowered by the height it has climbed"])),
}


# Round 2 repairs (screen r2, 21 Nov 2026): both modern controls wrong under the lettered score.
REPAIRS.update({
"CHE-1889-VOLTAGE-WITH-STRENGTH": dict(
    options=("it changes by one fixed step each time a solution is made ten times stronger",
             ["it rises with the strength at first and then falls, being greatest at one middle strength, the same for every pair of metals",
              "it grows with the square of the strength, rising fourfold whenever either solution is made twice as strong",
              "it falls almost to zero in any solution stronger than one part in a hundred, since the particles then cover the metal"])),
"CHE-1894-HELPER-CHANGES-ONLY-SPEED": dict(
    options=("it leaves the final balance where it was, letting that balance be reached sooner, both opposite changes being sped up alike",
             ["it shifts the balance, the forward change winning out, so that more products form in the end than without it",
              "it shifts the balance, the backward change winning out, so that fewer products form in the end than without it",
              "it gives up energy of its own, so the balance is pushed further toward the products the more of it is added"])),
"CHE-1906-METAL-IN-LEAF-GREEN": dict(
    options=("magnesium, held at the centre of a ring like that of the blood colouring matter",
             ["manganese, which the leaf draws from the soil and holds at the outer edge of the green colouring matter",
              "copper, which gives the green its colour as it does in verdigris and in malachite",
              "calcium alone, the iron found in the ash coming from impurities"])),
"CHE-1934-RECOIL-FREES-ACTIVE-ATOM": dict(
    options=("the push breaks the new active atom out of its molecule, so it can be washed out with water as a free atom, leaving the others behind",
             ["the active atoms drift up to the surface of the liquid within hours, being lighter than the rest, and can be skimmed off with filter paper",
              "the active atom stays in its molecule but makes it heavier, so the active molecules can be poured off as a heavier lower layer",
              "the active atom turns at once into a gas of another element, which bubbles out of the liquid and carries the activity away"])),
"CHE-1945-ELEMENT-61-FROM-SPLITTING": dict(
    options=("among the products of uranium splitting, since all its forms are unstable and decay away too fast to remain in any rocks",
             ["in the spectra of the hottest stars, since it can form only at a heat far beyond any on the earth",
              "in meteorites alone, since the heat of the young molten earth drove all of it off into space",
              "in the gases given off by rare-earth ores when they are heated, since it is a gas at ordinary temperatures, like the inert gases"])),
"CHE-1955-NEW-WOOD-LESS-ACTIVE": dict(
    options=("the coal and oil are so old that their carbon has lost its activity, and it thins out the active carbon of the air",
             ["the rays from space have grown far stronger in this century, so the recent wood has been made less active than before",
              "the recent wood has lost some of its active carbon to rain water, which slowly leaches it out of the outer rings of every trunk",
              "the smoke of the burning coal and oil shields the trees from the rays from space, which make the wood itself active"])),
"MED-1909-COLOUR-FROM-THE-MOTHER-ONLY": dict(
    options=("the seedlings take the colour of the branch that bore the seed, whatever the pollen, so the character passes through the mother only",
             ["the seedlings all come out mottled, whatever branches are crossed, the green and the white of the two parents always blending evenly in each young plant",
              "the seedlings take the colour of the branch that gave the pollen, whatever the seed parent, so it passes through the father alone each time",
              "the seedlings show colours at random, unrelated to either parent, since leaf colour is set by the soil the plant grows in"])),
"PHY-1913-TURNING-LOOP-SHIFTS-FRINGES": dict(
    options=("they shift in proportion to the speed of turning, since the beam going with the turning takes longer to come round than the other",
             ["they stay quite still, since both beams share in the turning equally and so must take exactly the same time to come all the way round",
              "they shift only once the turning stops, as the mirrors settle back into their proper places after being pulled outward by the turning",
              "they vanish entirely, since light is thrown off a closed loop of mirrors whenever that loop is turning"]),
    puzzle="A beam of light is split in two, and mirrors send the two halves round the same closed loop in opposite directions before they meet again to make fringes. The whole apparatus, light source and mirrors together, is mounted on a table that can be set turning steadily. Light is held to travel at one fixed speed through the room, whatever the motion of the mirrors that send it on."),
"PHY-1924-BRIGHTNESS-SET-BY-MASS": dict(
    options=("the brightness rises steeply with the mass by one rule for giants and dwarfs alike, as theory gives for a ball of gas",
             ["the brightness is the same for every mass, and depends only on the age of the star, every star fading at one rate from youth to old age",
              "the brightness falls as the mass rises, since heavier stars are more tightly squeezed and so let less of their inner heat escape",
              "the brightness is set by the colour of the star alone, red stars of every mass shining alike, and blue stars of every mass alike"])),
"PHY-1927-FEWER-RAYS-AT-THE-EQUATOR": dict(
    options=("the intensity dips in the tropics compared with northern waters, so much of it consists of electrified corpuscles deflected by terrestrial magnetism",
             ["the radiation rises and falls with the tides along the voyage, since it comes from the moon and is strongest when the moon stands overhead",
              "the radiation is stronger near the equator, since the sun is higher there and the radiation must come mostly from the sun itself",
              "the radiation is weaker at sea than on land everywhere, since it comes from the rocks of the land and the sea water shields it"])),
"PHY-1940-SPLITS-WITHOUT-A-STRIKE": dict(
    options=("a few splittings of uranium nuclei each hour, taking place of their own accord without any neutron to strike them",
             ["a faint steady glow of light from the uranium, its nuclei giving off their stored energy slowly as light instead of by splitting",
              "as many splittings as beside a source of neutrons, the shielding of the station being of little account",
              "splittings only by day, since sunlight reaching down from above gives each nucleus the energy to split"])),
})

# Items removed. See revision_log.csv for the reason codes.

# Screen round 3 (21 Nov 2026): 16 of 164 items had both modern controls wrong; each is
# repaired once (codes in revision_log.csv) and screened again in round 7.
REPAIRS.update({
"CHE-1882-BLUE-TEST-FAILS-PURE-BENZENE": dict(
    options=("the coal-tar benzene holds a little of another substance much like benzene, and it alone gives the blue colour",
             ["the made benzene carries over a trace of benzoic acid from the heating, which takes up the isatin before the blue can form, though the benzene itself is the same",
              "traces of lime carried over from the heating spoil the strong acid, so that the made benzene is the same but the colour is held back",
              "the colour needs benzene that has long stood in light and air, as coal-tar benzene has, while fresh benzene from any source stays colourless"])),
"CHE-1933-STALE-SAMPLES-ADD-BACKWARDS": dict(
    options=("air forms traces of a peroxide in the stored liquid, which reverses the addition, while pure samples kept from air obey the rule",
             ["stored samples take up moisture from the air, and the water in them reverses the addition, while samples kept perfectly dry obey the rule",
              "on standing, allyl bromide slowly turns into a second form with its bromine at the other end, which adds the other way",
              "the heat given out decides it, so that mixtures cooled in ice always give the expected product, whatever their age"])),
"INV-1897-OXIDE-ROD-GLOWS-WHEN-HOT": dict(
    options=("warm the rod first with a small heater, then let the current through it keep it white hot in the open air",
             ["pass a far higher voltage through the cold rod, which drives the current through it from the first moment and leaves it glowing from then on",
              "coat the rod with a thin glaze of glass, which carries the current while cold and melts away for good as the rod heats",
              "seal the rod in a bulb of hydrogen, which carries the current to the rod until the rod is hot"])),
"INV-1907-SUNLIGHT-SHUTS-THE-GAS": dict(
    options=("set a blackened rod among polished ones, so that daylight lengthens the black rod more than the others and its growth closes the gas valve",
             ["set a polished rod among blackened ones, so that daylight thrown back from the bright rod presses upon the gas valve and holds it shut until dusk",
              "let the beacon's own flame warm a rod that closes the valve, since a flame burns hotter by day and so shuts itself off at sunrise",
              "paint the whole lantern black, so that sunlight falling on it warms the gas in the store until it is too thin to flow"])),
"INV-1913-DUCT-RAMS-ITS-OWN-AIR": dict(
    options=("a pipe facing forward, where the rammed-in charge is burned with fuel and streams from the rear quicker than it entered",
             ["a tube closed at its front end, so that the air pressing ever harder on the closed front as the speed grows pushes the whole machine forward through the air",
              "an open tube carried edgewise to its flight, so that the air squeezed against its broad side drives it forward faster than the drag",
              "a tube filled with fuel alone, kept free of air, which burns faster in the rush of wind outside it"])),
"INV-1924-SPINNING-TOWERS-FOR-SAILS": dict(
    options=("stand tall cylinders upright on the deck, spun by small motors, so that the wind blowing across them pushes the ship along with few hands",
             ["spin tall cylinders very fast on the deck in still air, since a spinning cylinder makes its own wind and so drives the ship along even in a flat calm",
              "spin tall cylinders on the deck, since their push drives a ship straight into the eye of the wind, a thing beyond any sail",
              "stand tall cylinders upright but hold them still, since a cylinder at rest is pushed across the wind as hard as a spinning one"])),
"INV-1930-SPHERE-MIRROR-AND-THIN-PLATE": dict(
    options=("use a spherical mirror with its stop at its centre of curvature, and a thin shaped glass plate in it to cure the blur",
             ["use a parabolic mirror of much longer focus, which makes the smearing of the stars away from the axis vanish altogether, however wide the field",
              "use a spherical mirror with a small stop placed right up against the mirror's own face, which removes both kinds of blur at once",
              "use many small flat mirrors set in a bowl, each sending its own star image to the plate, so that every mirror can stay flat"])),
"INV-1957-THREE-CORNERED-ROTOR": dict(
    options=("a three-sided rotor running off its centre in a casing like a fat figure eight, its three faces making spaces that open and close in turn",
             ["a round rotor turning on its own centre inside a round housing of the same shape, the narrow gap between them serving as the only working chamber",
              "two meshing toothed wheels as in a gear pump, the burning gas pushing their teeth round",
              "a fan blowing the charge into a pipe, where it burns and blows out"])),
"INV-1966-ONE-TRANSISTOR-ONE-CHARGE": dict(
    options=("one transistor to fill or read a tiny condenser for each bit, every bit read and written afresh many times a second",
             ["one tiny condenser for each bit with walls made perfectly tight, since a well-made condenser keeps its charge for years when left to itself",
              "bits held as tiny spots of light trapped within the silicon of the slice, a glowing spot for a one and a dark spot for a zero",
              "one transistor for each bit holding its charge in its own long wire leads, which are made long enough to keep it for hours"])),
"MED-1946-SYMPATHETIC-SUBSTANCE-LACKS-A-GROUP": dict(
    options=("adrenaline without the small methyl group on its nitrogen, a substance already made in the laboratory",
             ["adrenaline joined in each organ to a substance of that organ, which makes a new compound with effects of its own",
              "adrenaline itself, set free in amounts too small to act fully, so that its weaker effects fade out first",
              "a large protein made in the nerve cells, which breaks down into adrenaline once it is let out"])),
"MED-1962-SECOND-HORMONE-LOWERS-CALCIUM": dict(
    options=("faced with too much calcium the glands give out a second hormone that lowers the calcium of the blood",
             ["the rich blood washes the glands' whole store of hormone out at once, and the flood of hormone drives calcium into the bones",
              "the rich blood clots in the vessels of the glands, and the calcium is held fast within the clots formed there",
              "the calcium is passed out at once by the kidneys, the glands playing their part only slowly"])),
"MED-1967-BLOOD-PROTEIN-MARKS-HEPATITIS": dict(
    options=("part of the germ of the jaundice spread by blood, carried in the blood of those infected",
             ["an inherited blood protein, passed down in some families, that brings on leukaemia in the children who inherit it",
              "a protein set free into the blood from broken red cells, common wherever fevers or leukaemia destroy them",
              "a protein from a tropical food, taken in with the diet and passed from person to person in the blood"])),
"PHY-1883-HOT-THREAD-CHARGES-THE-PLATE": dict(
    options=("a current when the plate is joined to the thread's positive end, and hardly any to its other end",
             ["a current of the same strength whichever end of the thread the plate is joined to, carried across the bulb by the little gas left in it",
              "a current that grows steadily while the lamp burns, as the dark film on the glass slowly carries charge across to the plate",
              "the needle stays at rest in both cases, since the plate touches only the empty space within the bulb"])),
"PHY-1897-RAYS-SIFTED-BY-REFLECTION": dict(
    options=("reflect the rays from several polished faces of the crystal in turn, so that after a few reflections only the strongly reflected band is left",
             ["pass the rays through a thin film of the crystal, which takes out its own strong band and lets the rays of every other length go through",
              "heat the body far less, so that it gives out the long heat rays of that band alone, the shorter ones dying away",
              "pass the rays through a glass prism, which spreads the long heat rays out by their length"])),
"PHY-1909-GAS-FLOWS-OUT-OF-SUNSPOTS": dict(
    options=("gas streams outward from the dark middle of the spot, level with the surface, so that it moves away from us on the side toward the edge",
             ["the gas whirls round the spot's centre like a whirlpool, coming toward us on one side and going away on the other, wherever it lies",
              "gas rises straight upward through the half-shade of the spot, at the same speed on every side of it",
              "the spot's strong magnetism pulls the lines toward the red on one side and toward the violet on the other"])),
"PHY-1947-ELECTRON-MAGNET-SLIGHTLY-TOO-STRONG": dict(
    options=("it is larger than Dirac's value by about a tenth of one percent, a small but quite sure excess",
             ["it agrees with Dirac's value to the last figure that can be measured, just as his theory demands",
              "it is about twice Dirac's value, since the electron's spin adds a second share of magnetism",
              "it differs from Dirac's value by several percent, the size of the change varying from one kind of atom to another"])),
})


# Screen round 4 (21 Nov 2026): 13 of 127 items had both modern controls wrong; 6 that had
# been repaired before are dropped (DROPS), the other 7 are repaired once and screened in round 7.
REPAIRS.update({
"CHE-1900-RADIUM-GIVES-OFF-A-GAS": dict(
    options=("a heavy gas given off by the radium itself, a new element that is active",
             ["fine dust of radium blown off the surface, which settles and makes other surfaces active",
              "the air itself, which is made active by the rays and stays so until it is warmed",
              "a charge carried by the draught itself, which settles on surfaces as it would on any conductor"])),
"CHE-1913-SOAP-SIDE-STAYS-OUTSIDE": dict(
    options=("fine drops of water spread through the oil, the oil being the outer liquid, since that soap dissolves in oil",
             ["fine drops of oil spread through the water, just as with common soap, since every soap keeps the oil as the drops",
              "two layers that part again at once, since a soap that barely dissolves in water is too weak to hold any emulsion together",
              "a clear single liquid, the calcium soap making the oil and the water mix completely"])),
"PHY-1882-LINES-RULED-ON-A-CURVED-MIRROR": dict(
    options=("rule the lines on a concave mirror, which then spreads the light and focuses it at once",
             ["rule the lines on a convex mirror, which spreads the light still wider and so does away with focusing",
              "rule the lines twice as close on flat metal, since finer lines bring each colour to a sharp focus of their own accord",
              "set a prism of rock salt behind the grating, which brings every colour to a focus at one place"])),
"PHY-1898-CANAL-RAYS-ARE-HEAVY": dict(
    options=("at most that of a charged hydrogen atom, so they are charged atoms of the gas left in the tube",
             ["a tenth of that of the cathode rays, so they are clusters of ten cathode particles, each cluster bent less than its parts",
              "many thousands of times larger than that of the cathode rays, so they are particles far lighter still, bent only a little because they move so fast",
              "exactly zero, since the bending by the magnet comes from the gas in the tube pushing on them and carrying them sideways"])),
"PHY-1952-GALAXIES-TWICE-AS-FAR": dict(
    options=("the young pulsing stars used for other galaxies are much brighter than the old ones of the rule, so the galaxies are twice as far",
             ["the Andromeda nebula recedes so fast that the light of its faint old short-period variables is reddened past what plates record",
              "the new telescope is less powerful than its makers claimed, so it fails to show such faint stars",
              "the short-period variables of the Andromeda nebula have all ceased to pulse"])),
"PHY-1952-NEW-PARTICLES-MADE-IN-PAIRS": dict(
    options=("the strong force makes them only two different kinds at a time, while each decays alone by a far weaker force",
             ["they are made by the strong force and decay by it too, but only after first giving off a slow ray, which takes most of their lifetime",
              "the forked tracks are only mesons scattered sharply by nuclei of the gas in the chamber, and they make up the whole of the effect",
              "each is a tight pair of a proton and a meson, bound together so firmly that the pair can break up only very slowly"])),
"PHY-1955-ENERGY-RETURNS-TO-FIRST-MODE": dict(
    options=("the energy spreads to a few patterns and then flows back almost wholly into the first",
             ["the energy spreads out over all the patterns at once, then settles mostly in the fastest pattern, which holds it for good",
              "the energy stays wholly in the first pattern, the unevenness being too slight to move any of it to others",
              "the swinging grows without limit until the numbers outrun what the machine can hold, and the run must be stopped"])),
})


# Screen round 6 (21 Nov 2026): 3 of 218 items had both modern controls wrong; 1 dropped
# (failed after an earlier repair), 2 repaired and screened again in round 7.
REPAIRS.update({
"PHY-1893-SQUEEZE-CHARGED-CRYSTAL-IN-A-FIELD": dict(
    puzzle="Glass and many liquids placed in a strong electric field are known to become doubly refracting, the effect growing as the square of the field so that reversing the field leaves it unchanged. Quartz and tourmaline crystals lack a centre of symmetry, and squeezing them gives electric charges of opposite sign on opposite faces, which change places when the squeeze is replaced by a pull.",
    options=("in simple proportion to the field, changing sign when the field is reversed",
             ["in proportion to the square root of the field, rising quickly at first and then ever more slowly",
              "only while the field is changing, vanishing as soon as the field is held steady at any strength",
              "it shrinks as the field grows, the crystal's own natural double refraction being calmed by the field"])),
"PHY-1925-EXCLUSION": dict(
    options=("each state in an atom holds at most one electron, so each orbit can hold only a fixed number",
             ["electrons repel each other so strongly that the inner orbit can hold only two before the rest are pushed out",
              "the central charge holds the inner electrons so tightly that later ones find room only further out, like a crowd round a fire",
              "the shells are filled by the history of the atom's formation in the stars, and follow mere accident"])),
})


# Screen round 7 (21 Nov 2026): 20 of 49 items had both modern controls wrong; the 16 that
# had been repaired before are dropped (DROPS), the 4 new items are repaired once (round 8).
REPAIRS.update({
"CHE-1887-ALKOXIDE-JOINS-TWO-ESTERS": dict(
    options=("the sodium ethylate made from the alcohol present, which alone brings about the change",
             ["the metallic sodium itself, which takes hydrogen from the ester and joins the fragments, the alcohol only helping it to dissolve",
              "the sodium acetate formed from a little of the ester, which joins a second acetate unit as it melts in the heat",
              "traces of water in the alcohol, which split the ester so that its acid joins the next"])),
"CHE-1912-ALLYL-ETHER-MOVES-ONTO-THE-RING": dict(
    options=("a phenol with the allyl unit moved off the oxygen onto the ring carbon beside it, now attached by what was its far end",
             ["the same ether bent into a ring, its double bond closing back onto the oxygen to make a second ring",
              "phenol and a doubled allyl compound, the ether split apart by the heat and its two pieces then joined anew",
              "an acid formed as the oxygen moves over into the allyl group, its double bond becoming a carbonyl group"])),
"CHE-1940-SIX-ATOM-CHAIN-SHUFFLES-ITS-BOND": dict(
    options=("it turns into an isomer as the bond between the third and fourth carbons breaks and a new one forms between the ends, the double bonds shifting inward",
             ["it loses its allyl group as propylene gas on heating, leaving the ester behind carrying only a single double bond in the remaining chain",
              "the chain breaks in two at its middle bond, each half leaving the flask as a separate gas carrying one double bond",
              "it distils over unchanged, bonds between carbon atoms being far too strong to shift at so mild a heat as one hundred and fifty degrees"])),
"INV-1931-TUBE-AND-PLATE-MOVE-TOGETHER": dict(
    options=("move the tube and the plate in opposite directions about that layer, so that only it stays sharp",
             ["use rays of a softer kind that stop at the chosen depth, so that the deeper layers stay dark on the plate",
              "take the picture through a grid of thin lead strips set at the chosen depth, so only that layer's shadows pass through",
              "use two tubes at once from opposite sides, so that the shadows of every other layer cancel out on the plate"])),
})


# Screen rounds 5 and 8 (22 Nov 2026): 9 items had both controls wrong. The 3 round-7 repairs
# among them are dropped (DROPS); the other 6 had never been repaired and are repaired once
# (screen round 9). The round-5 items carry cue edits, so their entries hold the full options.
REPAIRS.update({
"CHE-1881-AMIDE-LOSES-A-CARBON": dict(
    puzzle='Acetamide, the amide of acetic acid, reacts with bromine and caustic potash to give a crystalline bromo-amide in which a bromine atom sits on the nitrogen. When this bromo-amide is warmed with more strong alkali, a gas with a sharp, fishy smell comes off and can be caught in acid. A litre of the gas weighs only a little more than a litre of air, and the salt it gives with hydrochloric acid dissolves in absolute alcohol.',
    options=('methylamine, an amine one carbon shorter than the amide with the lost carbon held as carbonate',
             ['ammonia itself, stripped off the amide by the hot alkali while the acetic part stays behind as acetate', 'ethylamine, the amide group being reduced in place to an amine that keeps both of the original carbons', 'bromine vapour mixed with steam, driven back out of the bromo-amide by the heat of the warm alkali'])),
"MED-1935-CRYSTALLINE-VIRUS": dict(
    puzzle=("The mosaic disease of tobacco is caused by an agent that passes through the finest filters, "
            "multiplies only in living leaves and has never been grown on any medium. Large amounts of juice "
            "from diseased plants are now worked up by the methods used to purify enzymes, the infectious power "
            "being followed at each step."),
    options=("a substance obtained as crystals, yet still multiplying in living leaves",
             ["a very small bacterium, which will surely grow on broth once the right conditions for it are found",
              "a mineral poison drawn up from the soil, which spreads from leaf to leaf without multiplying",
              "a living fluid, which loses its power whenever it is concentrated or purified"])),
"MED-1937-CHICK-TISSUE-TAMES-THE-VIRUS": dict(
    question="What might this long-cultured virus do when injected under the skin of monkeys?",
    options=("cause only a mild fever and leave them immune to the wild virus, its harm to liver and nerves both greatly weakened",
             ["kill them within days by attacking the heart, the chick tissue having given the virus a new liking for the muscle of that organ",
              "kill them by attacking the liver just like virus taken fresh from a patient, the long culture in flasks leaving it as it was",
              "pass through harmlessly and leave them unprotected, having lost all power to grow in an animal"])),
"PHY-1890-FILINGS-CONDUCT-AFTER-A-SPARK": dict(
    options=("make the filings conduct well at once, the tube then keeping its new conductivity until it is tapped",
             ["heat the filings slowly through the air, so that the current rises a little with each spark and falls again as they cool",
              "make the filings repel each other, so the tube passes even less current than before until the sparks have stopped",
              "leave the tube as it was, the waves passing through glass and filings alike without acting on loose metal contacts"])),
"MED-1959-EXTRA-X-IN-THE-MEN": dict(
    options=("47 chromosomes, one more than usual, the extra one being a second X beside the usual X and Y",
             ["46 chromosomes of the ordinary male kind, the spot being a fragment of chromatin formed after birth in the gland tissue",
              "46 chromosomes, the X and the Y joined end to end into one long chromosome that carries the spot",
              "69 chromosomes, three of every kind, the extra set enlarging the cells and making the spot visible in them"])),
"PHY-1937-NUCLEUS-SWALLOWS-ITS-ELECTRON": dict(
    options=("seize one of its own innermost electrons, the atom then emitting the X-rays of the element one place below",
             ["throw out a negative electron, which carries a unit of negative charge away and so lowers the charge of the nucleus by one",
              "give out a ray of the gamma kind, the ray itself carrying a unit of positive charge away from the nucleus as it goes",
              "pass its extra charge to a neighbouring atom of the surrounding matter through the electric field alone, during a collision"])),
})

DROPS = {"INV-1960-FLOAT-AND-STEEL-BALL",
         # round 2: failed the screen again after a round-1 repair
         "CHE-1924-SPINNING-SOLUTIONS", "MED-1961-THREE-LETTER-CODE",
         "PHY-1887-LIGHT-DISCHARGES-METAL", "PHY-1959-LIGHT-CLIMBING-TOWER",
         # round 4: failed the screen again after an earlier repair
         "CHE-1889-VOLTAGE-WITH-STRENGTH", "CHE-1894-HELPER-CHANGES-ONLY-SPEED",
         "CHE-1906-METAL-IN-LEAF-GREEN", "INV-1962-RELAY-ON-ARTIFICIAL-MOON",
         "MED-1909-COLOUR-FROM-THE-MOTHER-ONLY", "PHY-1913-TURNING-LOOP-SHIFTS-FRINGES",
         # round 6: failed the screen again after an earlier repair
         "MED-1934-SAME-FOOD-ONE-SURVIVES",
         # round 7: failed the screen again after an earlier repair
         "CHE-1882-BLUE-TEST-FAILS-PURE-BENZENE",
         "CHE-1900-RADIUM-GIVES-OFF-A-GAS",
         "CHE-1913-SOAP-SIDE-STAYS-OUTSIDE",
         "CHE-1933-STALE-SAMPLES-ADD-BACKWARDS",
         "INV-1907-SUNLIGHT-SHUTS-THE-GAS",
         "INV-1913-DUCT-RAMS-ITS-OWN-AIR",
         "INV-1930-SPHERE-MIRROR-AND-THIN-PLATE",
         "MED-1946-SYMPATHETIC-SUBSTANCE-LACKS-A-GROUP",
         "MED-1967-BLOOD-PROTEIN-MARKS-HEPATITIS",
         "PHY-1882-LINES-RULED-ON-A-CURVED-MIRROR",
         "PHY-1893-SQUEEZE-CHARGED-CRYSTAL-IN-A-FIELD",
         "PHY-1897-RAYS-SIFTED-BY-REFLECTION",
         "PHY-1898-CANAL-RAYS-ARE-HEAVY",
         "PHY-1909-GAS-FLOWS-OUT-OF-SUNSPOTS",
         "PHY-1952-GALAXIES-TWICE-AS-FAR",
         "PHY-1952-NEW-PARTICLES-MADE-IN-PAIRS",
         # duplicate check (D38): a second item on the same discovery; the v0.4 item is kept
         "MED-1910-ARSENIC-COMPOUND-606",
         "INV-1919-SOUND-PRINTED-BESIDE-THE-PICTURES",
         "INV-1886-ALUMINA-IN-MOLTEN-CRYOLITE",
         "CHE-1907-RESIN-HARDENED-UNDER-PRESSURE",
         "INV-1935-SHIFT-THE-STRAIGHT-LIGHT",
         "MED-1940-MONKEY-CELLS-MATCH-MOST-PEOPLE",
         "CHE-1945-STRAINED-FOUR-RING",
         "CHE-1918-GAS-ON-MICA-LEVELS-OFF",
         # round 8: failed the screen again after the round-7 repair
         "CHE-1887-ALKOXIDE-JOINS-TWO-ESTERS", "CHE-1912-ALLYL-ETHER-MOVES-ONTO-THE-RING",
         "INV-1931-TUBE-AND-PLATE-MOVE-TOGETHER",
         # round 9: failed the screen again after the round-5/8 repair
         "CHE-1881-AMIDE-LOSES-A-CARBON", "PHY-1937-NUCLEUS-SWALLOWS-ITS-ELECTRON"}


# Cue pass (D36, 21 Nov 2026): options that carried a negation word ("no", "not", "nothing",
# "never", "cannot", "none") are reworded in affirmative form with the same meaning, because a
# text-only guesser could use negation to rule options out. id -> {old option text: new text}.
# Applied after REPAIRS; every changed item is screened again (screen r6) before the lock.
from cue_edits_v05 import CUE_EDITS  # noqa: E402

# Items repaired after the cue pass (screen rounds 5 to 7): their REPAIRS entries hold the
# full cue-edited options, so the cue edits are already in them and are not applied again.
CUE_SUPERSEDED = {"PHY-1925-EXCLUSION", "CHE-1881-AMIDE-LOSES-A-CARBON", "MED-1935-CRYSTALLINE-VIRUS",
                  "MED-1937-CHICK-TISSUE-TAMES-THE-VIRUS", "PHY-1890-FILINGS-CONDUCT-AFTER-A-SPARK"}


def apply(rows):
    out = []
    for r in rows:
        if r["id"] in DROPS:
            continue
        fix = REPAIRS.get(r["id"])
        if fix:
            for k, v in fix.items():
                if k == "options":
                    r["options"] = {"correct": v[0], "distractors": list(v[1])}
                else:
                    r[k] = v
            r["notes"] = (r.get("notes", "") + "; repaired v0.5 after modern-control screen").lstrip("; ")
        ce = CUE_EDITS.get(r["id"])
        if ce and r["id"] in CUE_SUPERSEDED:
            ce = None  # a later screen repair was written from the cue-edited options
        if ce:
            o = r["options"]
            opts = [o["correct"]] + list(o["distractors"])
            unused = set(ce) - set(opts)
            if unused:
                raise SystemExit(f"cue edit for {r['id']} matches no option: {sorted(unused)}")
            opts = [ce.get(x, x) for x in opts]
            r["options"] = {"correct": opts[0], "distractors": opts[1:]}
            r["notes"] = (r.get("notes", "") + "; negation cue pass v0.5 (D36)").lstrip("; ")
        out.append(r)
    missing = (set(REPAIRS) | DROPS | set(CUE_EDITS)) - {r["id"] for r in rows}
    if missing:
        raise SystemExit(f"repair ids not found: {sorted(missing)}")
    return out
