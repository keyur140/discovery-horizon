# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Option rewrites so the correct answer is not given away by length or wording.
Applied on top of seed_items.py (run seed_items.py then this file)."""
import json
from pathlib import Path

P = {
"PHY-1924-MATTER-WAVES": ("all matter, the electron included, behaves as a wave whose length is set by its momentum", [
 "light is truly made of particles alone, and the bands of interference arise from the collisions of those particles with each other",
 "the permitted orbits are selected by magnetic forces between the moving electron and the central charge, which forbid all others",
 "the orbits are selected by resonance between the electron and the natural vibrations of the aether that fills the atom"]),
"PHY-1929-RECEDING-NEBULAE": ("the nebulae are moving away at speeds that grow in proportion to their distance, as if the whole were expanding", [
 "the light of the distant nebulae is reddened by passing through great clouds of fine dust and gas lying between the stars",
 "the nebulae are all falling toward some great centre of attraction that lies far beyond them in space",
 "the light of the nebulae slowly loses its energy on the long journey to us, so that the farthest appear the reddest"]),
"PHY-1956-MIRROR-ASYMMETRY": ("the weak forces causing these decays do not respect left and right symmetry, so one particle may decay both ways", [
 "there really are two distinct particles that happen by coincidence to have equal masses and equal lifetimes",
 "one of the two decays involves an unseen third particle, which carries off the difference and so neatly disguises the true parity",
 "the masses and lifetimes are not measured precisely enough, and the two particles in truth differ more than they seem"]),
"PHY-1957-ELECTRON-PAIRS": ("electrons are bound into pairs by an attraction through lattice vibrations, and pairs move freely", [
 "the electrons freeze into a regular crystal of their own, which then slides through the metal as one single body without hindrance",
 "magnetic forces between the electrons align them into a single great current loop which runs through the whole metal",
 "below that temperature the lattice ceases to vibrate entirely, so that the electrons are no longer scattered at all"]),
"CHE-1916-SHARED-PAIR-BOND": ("two atoms may hold a pair of electrons jointly between them, and each tends toward a complete outer group of eight", [
 "atoms are held by special forces of valency that have nothing to do with their electrons, acting along fixed directions",
 "an electron passes wholly from one atom to the other even in these compounds, though the polarity is somehow hidden",
 "the atoms are joined by the magnetic attraction that arises when they rotate rapidly about their own axes"]),
"CHE-1909-NITROGEN-FROM-AIR": ("combine nitrogen and hydrogen directly at high pressure over a metal catalyst, recycling the gas", [
 "burn the nitrogen of the air in the electric arc, using far larger furnaces placed near the cheap sources of water power",
 "collect much more of the ammonia that is given off when coal is heated to make coke and gas for the towns",
 "grow far more clover, peas and beans, whose roots enrich the soil with nitrogen, in rotation with the wheat"]),
"CHE-1934-MADE-RADIOACTIVE": ("the bombardment turns a light stable element into a new radioactive form of another, which decays later", [
 "radioactivity belongs only to the heaviest elements found in nature, and can never be produced in any of the light elements",
 "the bombarded atoms are only excited, and glow for a moment afterward, without any lasting change in their nature",
 "any radiation seen after the bombardment comes from minute traces of radium present as impurities in the target"]),
"CHE-1931-HEAVY-HYDROGEN": ("ordinary hydrogen holds a small share of a heavier kind of hydrogen atom, of about twice the weight", [
 "the mass-spectrograph has a small error of calibration for the very lightest atoms, which further work will remove",
 "hydrogen atoms bind loosely to the oxygen in the compounds weighed, slightly altering the chemical figures",
 "the chemical measurements of the weight were spoiled by traces of moisture or air left in the purified gas"]),
"CHE-1935-DRAWN-SYNTHETIC-FIBRE": ("join two simple chemicals end to end into long chains, and draw the melt into threads", [
 "dissolve more cellulose from wood pulp and spin it more finely through much smaller holes to make a stronger thread",
 "breed silkworms by careful selection over many generations so that they yield thicker and stronger threads",
 "harden gelatin and other animal proteins with formaldehyde, and draw them into threads while still soft"]),
"CHE-1953-LIFE-CHEMICALS-SPARK": ("pass electric sparks for days through those gases over water, and then look for amino acids", [
 "search the stones that fall from the sky for living germs carried here from other worlds",
 "boil solutions of sugar and salts for long periods in sealed flasks and watch them for signs of life",
 "grind very ancient rocks in sterile water and wait for living cells to appear in the mixture"]),
"MED-1901-BLOOD-KINDS": ("blood falls into a few inborn types, and the fluid of one may burst the red cells of another", [
 "air bubbles or small clots enter the vein during the operation, and these alone cause the fatal harm",
 "the blood of the donor spoils within minutes of leaving the body, and so becomes poisonous when it is injected",
 "the transfusion fails whenever the donor is weaker or sicker than the patient who receives the blood"]),
"MED-1912-ESSENTIAL-FOOD-FACTORS": ("foods hold tiny amounts of substances essential to health beyond the known nutrients", [
 "polished rice contains a poison of some kind, which a substance present in the bran is able to neutralise",
 "beriberi is caused by a germ that grows in stored polished rice and is destroyed by something in the husk",
 "the disease results from eating too much starch and too little protein, as happens with a diet of polished rice alone"]),
"MED-1921-PANCREAS-EXTRACT": ("an extract of the island cells, made so the gland's digestive juice cannot destroy it, injected to control the disease", [
 "a strict diet almost free of sugar and starch, kept up for the whole of life, which alone can control or cure the disease",
 "a serum prepared against a germ that attacks the pancreas, which is the true cause of the disease",
 "grafting a healthy pancreas from an animal into the patient, with its duct joined to the patient's bowel"]),
"MED-1928-MOULD-KILLS-GERMS": ("some moulds make a substance that kills bacteria without harming the body, to be purified as a medicine", [
 "the moulds only use up the food the bacteria need, and so the observation is of no use whatever to the practice of medicine",
 "wounds should be treated with ever stronger and purer antiseptics, such as carbolic acid in larger amounts",
 "harmless bacteria should be put into wounds and the body so that they crowd out the harmful ones"]),
"MED-1953-TWO-CHAIN-STRUCTURE": ("two chains wound round each other, their bases facing in matched couples, so each chain can serve as a mould for its partner", [
 "three chains twisted together in a spiral, with their phosphate groups packed tightly together at the centre",
 "a single chain folded back upon itself like a ladder, its bases facing in couples, held by bonds along its length",
 "a short repeating unit of the four bases, which serves only as a frame for the protein that carries heredity"]),
"MED-1909-ARSENIC-REMEDY": ("make and test many arsenic compounds in turn until one kills the organism but spares the patient", [
 "prepare a vaccine from the killed organisms, which would both cure the disease and prevent it in others too",
 "give the mercury already in use for this disease, but in larger and more frequent doses than before",
 "raise the patient's temperature by inducing fever, since the organism is thought unable to bear heat"]),
"MED-1953-KILLED-VIRUS-VACCINE": ("grow the three virus types in tissue culture, kill them with formalin, and inject them", [
 "give serum from children who have recovered to all other children at the start of every summer",
 "keep children apart from one another during the summer months until the yearly epidemics have passed and gone",
 "use virus taken from the spinal cords of monkeys as before, but in much smaller and safer doses"]),
"INV-1903-CONTROLLED-FLIGHT": ("a means for the pilot to control balance in the air, as by twisting the wings", [
 "a much larger and stronger steam engine, giving enough power to lift any weight into the air",
 "wings that flap up and down in the manner of a bird, which is nature's own solution to flight",
 "a large bag of light gas fixed above the machine to carry a good part of its weight while it is driven along"]),
"INV-1906-GRID-AMPLIFIER": ("put a third electrode, a mesh, between filament and plate, so a small voltage on it controls a large current", [
 "use a more sensitive crystal detector, touched by a fine wire, instead of the bulb",
 "raise greatly the power of the sending stations, by larger sparks, so their signals arrive stronger",
 "use telephone receivers of greater sensitivity, with finer windings, so a small current is heard"]),
"INV-1926-PICTURE-BY-WIRE": ("scan the scene point by point and line by line into a varying current, and rebuild it at the far end in step", [
 "use hundreds of separate wires, one for each point of the picture, all of them carrying their currents at once",
 "send photographs very swiftly by pneumatic tube or by express train from one city to another",
 "trace the outlines of the picture with a pen whose movements are copied at a distant telegraph"]),
"INV-1947-CRYSTAL-AMPLIFIER": ("a small crystal with added electrodes, in which a weak current controls a strong one, with no heated filament", [
 "valves of the usual kind but with longer-lived filaments made of new metals that do not burn out",
 "very small and very fast electromagnetic relays, which open and close a circuit at each signal",
 "amplifiers that use the saturation of iron cores by magnetism, in which no filament is needed"]),
"INV-1930-GAS-JET-PROPULSION": ("drive the aircraft directly by a jet of hot gas from a turbine-driven compressor and burner, with no propeller", [
 "larger piston engines fitted with superchargers, so that they keep their power high up, driving bigger propellers",
 "propellers with more blades that turn faster, made of new light metals that do not bend at speed",
 "light steam turbines with flash boilers, driving the propeller through a reduction gearing"]),
"INV-1936-RULE-MACHINE": ("imagine an ideal machine writing symbols on a tape by fixed rules; one such machine can copy all, yet some questions none can settle", [
 "build a large enough calculating engine, which could in time decide every statement by fixed rules",
 "show that all of mathematics reduces to logic, so that every statement may be decided by syllogism",
 "admit that only the trained intuition of the mathematician decides truth, so no mechanical account of reasoning can ever exist at all"]),
"INV-1954-MOLECULAR-AMPLIFIER": ("crowd more molecules into the raised level than the low one, in a tuned box, so that waves going by are reinforced", [
 "make ever smaller valves and smaller resonant cavities, so as to reach shorter and shorter waves",
 "heat a gas strongly until its molecules give out intense radiation at their own natural frequencies",
 "multiply the frequency of a long-wave valve oscillator many times over by means of crystal rectifiers"]),
}
path = Path(__file__).resolve().parents[1] / "items.jsonl"
rows = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
for r in rows:
    if r["id"] in P:
        c, d = P[r["id"]]
        r["options"] = {"correct": c, "distractors": d}
path.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
print("patched", sum(r["id"] in P for r in rows))
