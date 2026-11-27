# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Medicine and biology, batch 27 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

M = "medicine_biology"



q("MED-1897-GERM-OF-CALF-CASTING", M, 1897, 1896,
  "Bang's discovery (1897) of the bacillus of contagious abortion of cattle (Brucella abortus), a small rod that grows only under reduced oxygen and reproduces the disease in pregnant cows.",
  "Bernhard_Bang",
  "Contagious casting of calves spreads through herds of cattle: the cows lose their calves before their time, and the trouble passes from cow to cow in the same byre. The membranes round the lost calves are thickened and covered with a yellowish matter. Germs can now be grown in pure culture on jellies, and some of them grow well only at a certain depth below the surface of the jelly, where less air reaches them.",
  "What might be found in the matter on the membranes?",
  "a small rod-shaped germ that grows only where the air is somewhat thinned, and gives the disease when put into healthy cows",
  ["a poison from mouldy fodder, carried to every cow that eats from the same rack, the yellowish matter being the poisoned tissue itself",
   "the germ of lockjaw, carried in from the soil of the byre on the straw, and growing in the membranes as it does in a dirty wound",
   "a minute worm, which bores through the membranes and lays its eggs in them"],
  "Bernhard Bang isolated in 1897 the bacillus of contagious bovine abortion (Brucella abortus).",
  ["Bang", "Brucella", "brucellosis", "abortus", "Bang's disease"],
  ["Brucella abortus", "bacterial cause of contagious abortion"])

q("MED-1940-MONKEY-CELLS-MATCH-MOST-PEOPLE", M, 1940, 1939,
  "Landsteiner and Wiener (1940): rabbit serum against rhesus monkey red cells agglutinates the cells of about 85% of white people, revealing the Rh factor, independent of the ABO groups.",
  "Rh_blood_group_system",
  "Human blood is sorted into four groups by the clumping of red cells in human sera, yet some transfusions between people of the same group still cause reactions. Rabbits injected with the red cells of rhesus monkeys make a serum that clumps the monkeys' cells. This rabbit serum, freed of any action common to all red cells, is tested on the red cells of a hundred white people.",
  "What might the serum do?",
  "clump the cells of about eighty-five in every hundred, a property found apart from the four groups",
  ["clump the cells of every person alike, since all human red cells share one common substance with those of the monkey",
   "clump the cells of people of group O alone, the property belonging to that one group among the four",
   "leave every human sample free of clumps, the property being peculiar to the monkey and its nearest kin among the apes"],
  "Karl Landsteiner and Alexander Wiener reported in 1940 that anti-rhesus serum agglutinates the red cells of about 85% of people (the Rh factor).",
  ["Landsteiner", "Wiener", "Rh factor", "Rhesus factor", "Rh-positive", "Rh-negative"],
  ["Rh factor", "rhesus antigen independent of ABO"])

q("MED-1952-ONLY-THE-INSIDE-ENTERS", M, 1952, 1951,
  "Hershey and Chase (1952): when phage infects bacteria, most of the 32P-labelled nucleic acid enters the cell, while most of the 35S-labelled protein coat stays outside and can be sheared off.",
  "Hershey–Chase_experiment",
  "Viruses that attack bacteria are made of protein and nucleic acid, about half of each. Their protein can be marked with radioactive sulphur, which their nucleic acid lacks, and their nucleic acid with radioactive phosphorus, which their protein lacks. Infected bacteria can be whirled in a kitchen mixer to strip off whatever is left clinging to their outside, and then spun down.",
  "Where might each marked part be found after infection?",
  "most of the phosphorus inside the bacteria that go on to make new viruses, and most of the sulphur in the stripped-off coats",
  ["most of each label inside the bacteria, the whole virus entering the cell and breaking down there before new viruses form from its parts",
   "most of the sulphur inside the bacteria and most of the phosphorus left outside, the protein going in",
   "both labels left outside, the virus acting from the surface through a poison that passes the wall"],
  "Alfred Hershey and Martha Chase showed in 1952 that phage DNA, not protein, enters the bacterium.",
  ["Hershey", "Chase", "blender", "Waring"],
  ["DNA as the genetic material of phage", "protein coat stays outside"])

q("MED-1961-ONE-LETTER-CHAIN-ONE-BUILDING-BLOCK", M, 1961, 1960,
  "Nirenberg and Matthaei (1961): synthetic polyuridylic acid directs a cell-free E. coli extract to make polyphenylalanine, the first word of the genetic code (UUU = phenylalanine).",
  "Nirenberg_and_Matthaei_experiment",
  "Extracts of broken bacteria, given amino acids and a source of energy, join amino acids into protein chains for a time, guided by ribonucleic acid. A ribonucleic acid made artificially by an enzyme, holding only one of its four bases, uracil, repeated all along the chain, can be added to such an extract in place of the cell's own.",
  "What might the extract then make?",
  "a chain built of phenylalanine alone, repeated again and again, showing that a run of uracils spells that one amino acid",
  ["a chain holding all twenty amino acids in random order, since any ribonucleic acid will start the joining",
   "short chains of the uracil-bearing sugar only, the extract copying the added acid in place of making protein",
   "a chain built of glycine alone, repeated, since a single repeated base can spell only the simplest amino acid"],
  "Marshall Nirenberg and Heinrich Matthaei found in 1961 that poly-U directs the synthesis of polyphenylalanine.",
  ["Nirenberg", "Matthaei", "poly-U", "polyuridylic", "codon", "UUU", "genetic code", "messenger RNA"],
  ["poly-U codes for phenylalanine", "first codon assignment"])

q("MED-1957-CALMING-DRUG-LIFTS-THE-MOOD", M, 1957, 1956,
  "Kuhn's discovery (1957) that imipramine, tested as a chlorpromazine-like sedative, relieves endogenous depression after some weeks: the first tricyclic antidepressant.",
  "Imipramine",
  "A new drug, made by slightly changing the ring structure of chlorpromazine, which calms agitated patients in mental hospitals, is tried on hundreds of such patients. It calms the agitated ones poorly. Among those treated are a few patients sunk in deep and lasting melancholy.",
  "What might happen to the melancholic patients?",
  "after some weeks many of them lose their gloom, rising in mood and activity, so the drug relieves melancholy rather than calming",
  ["they sink deeper into gloom, since a drug that calms agitation must also dull every feeling, and so their treatment has to be stopped early",
   "they fall into a deep sleep within hours, the drug acting on them as a strong sleeping draught",
   "they become wildly excited within a day, the drug turning their stupor into mania in every case"],
  "Roland Kuhn reported in 1957 that imipramine relieves depression, the first tricyclic antidepressant.",
  ["Kuhn", "imipramine", "Tofranil", "antidepressant", "tricyclic", "G 22355"],
  ["first tricyclic antidepressant", "relief of depression"])

q("MED-1906-SERUM-TEST-FOR-THE-POX", M, 1906, 1905,
  "The Wassermann reaction (1906): a complement-fixation test for syphilis using the patient's serum and extract of syphilitic fetal liver as antigen.",
  "Wassermann_test",
  "When a germ meets serum from an animal or person who has had that germ, a protective substance in the serum binds it and uses up a ferment-like part of fresh serum, the complement; whether complement has been used up can be seen by then adding red cells coated with their own antibody, which burst only if complement is left. The germ of the great pox has just been found in the sores but has resisted every attempt to grow it. Liver from a stillborn child dead of the pox teems with the germ.",
  "How might the pox be detected in a patient?",
  "mix the patient's serum with an extract of such liver and complement, and see whether the complement is used up",
  ["look for the germ in a drop of the patient's blood under the microscope, since it swarms in the blood at every stage of the disease",
   "inject the patient's serum into a rabbit and watch for the sores of the pox to appear on its skin within a few days of the injection",
   "grow the germ from the patient's blood on a jelly enriched with liver extract, since the liver of the stillborn child shows that it thrives there"],
  "August von Wassermann introduced in 1906 a complement-fixation blood test for syphilis.",
  ["Wassermann", "Wassermann test", "Neisser", "Bruck", "reagin", "cardiolipin", "syphilis"],
  ["complement-fixation test for syphilis"])

q("MED-1953-WIRE-THROUGH-THE-NEEDLE", M, 1953, 1952,
  "The Seldinger technique (1953): puncture the artery with a needle, pass a flexible guide wire through it, withdraw the needle and thread the catheter over the wire into the vessel.",
  "Seldinger_technique",
  "To fill an artery with a substance that shows on X-ray plates, a catheter must be passed into it. A needle wide enough to carry the catheter makes a large hole in the artery, and cutting down to the artery through the skin is a surgical operation. A fine needle punctures an artery easily, and a flexible steel wire can pass through the bore of a fine needle.",
  "How might a catheter be put into an artery through the skin?",
  "pass a wire through a fine needle into the artery, draw out the needle, and slide the catheter in over the wire",
  ["push a catheter straight through the skin into the artery, its end cut to a sharp point so that it serves as its own needle",
   "lay the catheter along a fine needle, bind the two together with thread, and push them through the skin into the artery as one",
   "inject the substance through the skin with a fine needle at many points along the artery's course, making a catheter unnecessary"],
  "Sven-Ivar Seldinger described in 1953 percutaneous catheterisation over a guide wire.",
  ["Seldinger", "Seldinger technique", "guidewire", "guide wire", "guide-wire"],
  ["Seldinger technique", "catheter over a guide wire"])
