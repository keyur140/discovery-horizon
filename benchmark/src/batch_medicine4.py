# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Medicine and biology, batch 4 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md:
one option true, three plainly false by today's knowledge, all definite claims.
Draft: every item needs author audit and the modern-control screen."""
from common import q

M = "medicine_biology"

# ---------------- 1875 vantage ----------------

q("MED-1883-BODY-CHANGES-NOT-PASSED-ON", M, 1883, 1880,
  "Weismann's germ-plasm theory: characters acquired by the body are not inherited; only changes in the germ cells pass on.",
  "Germ_plasm",
  "It is widely held that the effects of use, disuse and injury to the body are passed on in some degree to offspring. Yet the tails of mice cut off for many generations grow again in full in their young, and in many animals the cells that will form eggs or seed are set apart very early in the growth of the embryo.",
  "What might decide which characters pass to the next generation?",
  "only changes arising in the germ cells, set apart early from the body, pass to offspring; what the body gains or loses in its life does not",
  ["the effects of use and disuse on the body pass to offspring, while injuries do not, since only habits act on the body for long enough",
   "every part of the body sends small particles to the germ cells, so that each change of the body in its life is passed on to some degree at least",
   "the character of the offspring is decided by the health of the mother during pregnancy, and the germ cells play no part in it at all"],
  "August Weismann argued from 1883 that acquired characters are not inherited, only changes in the germ plasm.",
  ["Weismann", "germ plasm", "germ-plasm"],
  ["acquired characters are not inherited", "germ line separate from the body", "germ-plasm theory"])

q("MED-1884-TWO-KINDS-BY-ONE-STAIN", M, 1884, 1880,
  "Gram's stain: bacteria divide into those that keep crystal violet after iodine and alcohol and those that lose it.",
  "Gram_stain",
  "To see germs in tissue they are stained with aniline dyes, but the dye stains the tissue as much as the germs. A physician treating sections with gentian violet, then iodine solution, then alcohol, finds that the alcohol takes the colour from the tissue and from some kinds of germs, but other kinds keep it firmly.",
  "What might the different behaviour of the germs show?",
  "germs fall into two great classes by a lasting difference in their make, those keeping the violet and those losing it",
  ["the germs that keep the violet are all dead, and those that lose it are all living, so that the stain shows which germs are alive",
   "the difference shows only how thickly the smear was spread, so that any kind of germ may keep or lose the violet on any slide",
   "the germs that keep the violet are those of the patient's own body, and those that lose it are the germs that cause the disease"],
  "Hans Christian Gram described his differential staining method in 1884.",
  ["Gram", "Gram stain", "Gram-positive", "Gram-negative"],
  ["two classes of bacteria", "retention of crystal violet", "differential stain"])

q("MED-1897-PARASITE-CARRIED-BY-GNAT", M, 1897, 1880,
  "Ross's demonstration that malaria parasites develop in mosquitoes, which transmit them by biting.",
  "Ronald_Ross",
  "Tiny parasites have been seen inside the red blood cells of patients with marsh fever, and the fever is common where there are marshes and still water. A worm found in the blood of patients in the tropics has been shown to pass part of its life inside gnats that have sucked the blood of the sick.",
  "How might the fever be passed from one person to another?",
  "the parasite passes part of its life in a gnat that has bitten a sick person, and is carried to others by later bites",
  ["the fever rises from the bad air of the marshes at night, carrying a poison into the lungs of those sleeping near",
   "the parasite lives in the still water of the marshes and enters the body of those who drink that water unboiled",
   "the fever runs in families and is passed from parents to children, the marsh only bringing out the weakness"],
  "Ronald Ross showed in 1897 that malaria parasites develop in mosquitoes, which transmit them.",
  ["mosquito", "Ross", "Anopheles", "Plasmodium"],
  ["mosquito transmission", "parasite develops in the insect", "transmitted by bite"])

q("MED-1897-SOMETHING-IN-THE-BRAN", M, 1897, 1890,
  "Eijkman's finding that polished rice causes polyneuritis in fowls, cured by rice bran, the first step to thiamine.",
  "Christiaan_Eijkman",
  "In the prisons and barracks of the East Indies many men fed mostly on white, polished rice fall ill with weakness and numbness of the legs. Fowls in a military hospital fed on scraps of white rice fall ill in the same way, and recover when fed rice with its inner husk left on. No germ has been found that causes the illness.",
  "What might the husk do?",
  "it holds some substance needed for health that polishing removes, so white rice alone is lacking",
  ["it holds a remedy against a poison that forms in the white grain, so that the husk works only as an antidote",
   "it kills the germ of the illness in the bowel, which has not been found because it lives only in fowls",
   "it does nothing of itself, the fowls recovering because the husk makes them eat a larger amount of rice"],
  "Christiaan Eijkman showed in 1897 that polished rice causes polyneuritis in fowls, prevented by rice bran.",
  ["Eijkman", "vitamin", "thiamine", "beriberi"],
  ["dietary deficiency", "factor in rice bran", "nutrient removed by polishing"])

# ---------------- 1899 vantage ----------------

q("MED-1902-FACTORS-RIDE-THE-THREADS", M, 1902, 1900,
  "Sutton's (and Boveri's) chromosome theory of heredity: Mendel's factors are carried on chromosomes.",
  "Boveri%E2%80%93Sutton_chromosome_theory",
  "Experiments with peas, recently brought to notice again, show that each parent gives one of each pair of hereditary factors, and the two of a pair separate when germ cells are formed. Under the microscope, the threads in the nucleus are seen to come in pairs of like size, one from each parent, which separate at the division that forms the germ cells.",
  "Where might the hereditary factors be carried?",
  "on the paired threads of the nucleus, whose separation at that division matches the separation of the factors",
  ["in the fluid of the cell outside the nucleus, spread evenly all through it, so that each germ cell gets a share of them",
   "in the blood of the parents, from which they pass into the germ cells only a short time before these are formed",
   "in no one part of the cell, the factors being only a way of counting the results of crossing plants"],
  "Walter Sutton and Theodor Boveri proposed in 1902 that Mendelian factors are carried on chromosomes.",
  ["chromosome", "Sutton", "Boveri", "gene"],
  ["factors carried on chromosomes", "segregation at meiosis", "chromosome theory of heredity"])

q("MED-1908-PALSY-BY-FILTERED-AGENT", M, 1908, 1899,
  "Landsteiner and Popper's transmission of poliomyelitis to monkeys, showing it is caused by a filterable virus.",
  "Polio",
  "Infantile paralysis comes in summer outbreaks, mostly among young children. No germ has been seen in the spinal cords of those who die of it, nor grown from them. A disease of cattle has been passed from beast to beast with fluid that had gone through a porcelain filter fine enough to hold back all known germs.",
  "What might cause infantile paralysis?",
  "a living agent too small to be seen, which passes such filters and can give the disease to apes when injected",
  ["a poison taken in with bad milk in summer, which settles in the spinal cord of young children only",
   "a weakness of the spinal cord passed down in families, which the heat of summer brings to light",
   "a large germ of the bowel, which has not been seen because it dies soon after the patient dies"],
  "Karl Landsteiner and Erwin Popper transmitted poliomyelitis to monkeys with a filterable agent in 1908.",
  ["virus", "poliovirus", "Landsteiner", "Popper", "polio"],
  ["filterable virus", "transmission to monkeys", "infectious cause of paralysis"])

# ---------------- 1913 vantage ----------------

q("MED-1922-TEARS-DISSOLVE-GERMS", M, 1922, 1913,
  "Fleming's discovery of lysozyme, an enzyme in tears and other secretions that dissolves certain bacteria.",
  "Lysozyme",
  "A bacteriologist with a cold added a drop of his nasal mucus to a plate of germs, and around it the germs dissolved and vanished. Tears, saliva and egg white do the same to that kind of germ, even when diluted many times, but the effect is lost when they are boiled.",
  "What might dissolve the germs?",
  "a ferment-like substance in tears and other fluids of the body, which destroys certain germs and is spoiled by boiling",
  ["the salt of tears and other fluids, which draws the water out of the germs and dries them up even when much diluted",
   "the acid of tears and other fluids, which eats the germs away and is driven off as a vapour when the fluids are boiled hard",
   "white blood cells carried in the fluids, which eat the germs whole and are killed when the fluids are boiled"],
  "Alexander Fleming discovered lysozyme in 1922.",
  ["lysozyme", "Fleming"],
  ["antibacterial enzyme", "present in tears and saliva", "destroyed by heat"])

# ---------------- 1930 vantage and later ----------------

q("MED-1957-INFECTED-CELLS-WARN-OTHERS", M, 1957, 1950,
  "Isaacs and Lindenmann's discovery of interferon, released by virus-infected cells and protecting other cells against many viruses.",
  "Interferon",
  "Cells infected by one virus often resist infection by a second, quite unrelated virus. Pieces of chick membrane exposed to a heat-killed influenza virus, then washed and moved to fresh fluid, give off something into that fluid which protects fresh membranes against several kinds of virus. Antibodies act only against the one virus that called them out.",
  "What might the protective something be?",
  "a substance made by the cells themselves, distinct from both virus and antibody, that makes other cells resist many viruses",
  ["an antibody made by the membrane against influenza, which also happens to fit each one of the other viruses that it protects against",
   "a piece of the killed influenza virus left in the fluid, which coats the fresh cells, blocking any virus that comes near",
   "a lack of food in the used fluid, which starves the fresh cells so that viruses fail to grow in them for some time"],
  "Alick Isaacs and Jean Lindenmann described interferon in 1957.",
  ["interferon", "Isaacs", "Lindenmann"],
  ["interferon", "cell-produced antiviral substance", "broad protection against viruses"])

q("MED-1961-SWITCH-HELD-OFF-BY-BLOCKER", M, 1961, 1955,
  "Jacob and Monod's operon model: a repressor made by a regulator gene blocks the lactose genes, and the inducer releases it.",
  "Lac_operon",
  "Gut bacteria grown on glucose make almost none of the ferment that splits milk sugar, but within minutes of being given milk sugar they make it in large amounts. Some mutant bacteria make the ferment at all times, with or without milk sugar, and in crosses this mutant change acts on genes on both of the cell's copies of that region.",
  "How might milk sugar call forth the ferment?",
  "a gene makes a blocking substance that keeps the ferment's genes switched off, and milk sugar takes the blocker away",
  ["milk sugar acts as a mould on which the cell shapes a new ferment, each molecule of ferment folding itself around the sugar",
   "the ferment is always made in full, but lies idle in the cell until the milk sugar arrives and sets it working",
   "milk sugar itself is turned directly into the ferment inside the cell, so the more sugar there is the more ferment is made"],
  "François Jacob and Jacques Monod proposed the operon model of gene regulation in 1961.",
  ["operon", "repressor", "Jacob", "Monod", "lac"],
  ["repressor protein", "inducer releases repression", "regulatory gene"])
