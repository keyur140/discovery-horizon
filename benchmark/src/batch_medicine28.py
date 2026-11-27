# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Medicine and biology, batch 28 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

M = "medicine_biology"


q("MED-1927-OPAQUE-SALT-SHOWS-THE-BRAIN-VESSELS", M, 1927, 1926,
  "Moniz's cerebral angiography: a radio-opaque solution (sodium iodide) injected into the carotid artery shows the brain's arteries on X-ray films, and tumours are located by the displacement of the vessels.",
  "Cerebral_angiography",
  "X-ray plates show the skull but not the brain, and a growth inside the head is located only by its effects on the patient or by letting air into the brain's cavities, a dangerous step. Solutions of salts of heavy elements such as iodine and bromine stop X-rays, and they have lately been injected into the arteries of the limbs to show these on plates. A strong solution of such a salt is now injected into the great artery of the neck of a living patient, and a plate of the head is exposed within a second or two.",
  "What might the plate show?",
  "the arteries of the brain, their branches pushed aside or crowded together around any tumour",
  ["the brain's soft substance itself, shadowed evenly throughout, so that a growth stands out as a clear patch against it",
   "only the bones as before, the salt diluted by the brain's blood too far to cast a shadow",
   "the brain's cavities filled with the salt, passed from the blood into their fluid in seconds"],
  "Egas Moniz introduced cerebral angiography in 1927, injecting contrast into the carotid artery to show brain vessels and locate tumours.",
  ["Moniz", "angiography", "angiogram", "arteriography"],
  ["contrast injection into the carotid artery", "brain vessels shown on X-ray"])

q("MED-1938-CURRENT-THROUGH-THE-TEMPLES-BRINGS-THE-FIT", M, 1938, 1937,
  "Cerletti and Bini's electroconvulsive therapy: a brief alternating current through electrodes on the temples produces an immediate convulsion, replacing drug-induced convulsions in treating psychoses.",
  "Electroconvulsive_therapy",
  "Fits brought on by injecting camphor or a related drug have lately been found to relieve some patients with dementia praecox, but the drug brings minutes of dread before the fit, and the fit often fails to come. In animals a brief electric current produces a fit; with electrodes in the mouth and at the other end of the body, however, the current often kills them. A current of about a hundred volts is now passed for a fraction of a second between electrodes placed on a patient's temples.",
  "What might follow?",
  "an immediate full fit like that of the drug, consciousness lost at once and regained soon after",
  ["death, as in the animals, the current passing down from the head through the heart and stopping it outright",
   "a lasting paralysis of the parts of the body governed by the regions of the brain lying beneath the electrodes",
   "a few seconds of twitching only, the current being too brief to bring on a true fit at any strength used"],
  "Ugo Cerletti and Lucio Bini introduced electroconvulsive therapy in 1938, inducing fits with current through the temples.",
  ["Cerletti", "Bini", "electroconvulsive", "ECT", "electroshock"],
  ["electrically induced convulsion", "convulsive therapy by current"])

q("MED-1959-EXTRA-X-IN-THE-MEN", M, 1959, 1958,
  "Jacobs and Strong's finding that men with Klinefelter's syndrome have 47 chromosomes with an XXY sex-chromosome constitution, showing that the Y chromosome determines maleness in man.",
  "Klinefelter_syndrome",
  "Cells of women show a small dark spot of chromatin in the nucleus, absent from the cells of normal men. Some tall men with small testes and enlarged breasts have been found to carry this spot in their cells. Their chromosomes are now counted in cells of the bone marrow, using the new methods that give a count of 46 in normal people.",
  "What might the count show?",
  "47 chromosomes, two of the X kind together with one Y, so the Y makes them male",
  ["46 chromosomes of the ordinary male kind, the spot being a fragment of chromatin formed after birth in the gland tissue",
   "45 chromosomes, a single X left alone, the missing partner explaining both the spot and the small testes",
   "69 chromosomes, three of every kind, the extra set enlarging the cells and making the spot visible in them"],
  "Patricia Jacobs and John Strong found in 1959 that Klinefelter's syndrome men have an XXY karyotype of 47 chromosomes.",
  ["Klinefelter", "XXY", "Jacobs", "karyotype"],
  ["XXY sex chromosomes", "Y chromosome determines maleness"])

q("MED-1881-SILVER-DROPS-SAVE-NEWBORN-EYES", M, 1881, 1880,
  "Credé's prophylaxis: a drop of 2% silver nitrate in each eye of every newborn reduced ophthalmia neonatorum in the Leipzig lying-in hospital from about 10% to about 0.2%.",
  "Carl_Siegmund_Franz_Cred%C3%A9",
  "Purulent inflammation of the eyes of newborn infants, by which a great share of the blind in the asylums lost their sight, begins in the first days of life and seems to come from the mother's discharges entering the eyes during birth; a minute organism has lately been seen in such discharges. Strong solutions of silver nitrate are used to treat the disease once it has broken out. In a lying-in hospital every infant now receives a single drop of a weak solution of silver nitrate in each eye just after birth.",
  "What might happen to the number of cases?",
  "it drops from about one infant in ten to a few in a thousand, the drop doing little harm",
  ["it stays about the same, the disease beginning days later, after tears have long since washed the drop out of the eyes",
   "it rises, the silver salt irritating the tender eyes and opening the way for the very inflammation it was meant to prevent",
   "it falls a little, but most of the treated infants lose some of their sight as the silver darkens the clear front of the eye"],
  "Carl Credé showed in 1881 that silver nitrate drops at birth nearly abolish ophthalmia neonatorum.",
  ["Credé", "Crede", "ophthalmia neonatorum"],
  ["silver nitrate prophylaxis at birth", "prevention of newborn eye infection"])

q("MED-1923-STREPTOCOCCUS-TOXIN-GIVES-THE-RASH", M, 1923, 1922,
  "George and Gladys Dick's experimental scarlet fever: throat inoculation of volunteers with a pure culture of haemolytic streptococcus produced typical scarlet fever, proving the streptococcus the cause (1923), followed by the toxin skin test (1924).",
  "Scarlet_fever",
  "Haemolytic streptococci are found in the throats of nearly all patients with scarlet fever, yet they also occur in ordinary sore throats, and attempts to give the disease with them have failed, so that many hold a filterable virus to be the true cause. Volunteers who have never had scarlet fever now have their throats swabbed with a pure culture of a haemolytic streptococcus taken from a patient with the disease.",
  "What might the volunteers develop?",
  "in some of them within days, the whole illness with its typical rash, showing that this germ alone is enough to bring it on",
  ["only a passing sore throat without the rash, which comes from a virus that travels along with the germ",
   "a lasting immunity at once, the live culture acting as a vaccine that protects them from scarlet fever",
   "the rash alone, without sore throat or fever, the germ acting through the skin of the face and neck"],
  "George and Gladys Dick showed in 1923 that haemolytic streptococci cause scarlet fever by producing it in volunteers.",
  ["Dick", "Dick test", "Streptococcus pyogenes", "erythrogenic"],
  ["streptococcus causes scarlet fever", "experimental scarlet fever in volunteers"])

q("MED-1885-WART-MATTER-GIVES-THE-FEVER", M, 1885, 1884,
  "Carrión's self-inoculation: blood from a verruga peruana nodule gave him Oroya fever, of which he died, showing that the two are stages of one disease (Carrion's disease, later Bartonella bacilliformis).",
  "Carrion%27s_disease",
  "In certain deep valleys of the Andes two diseases are found: a fever with rapid, often fatal wasting of the blood, which killed thousands of labourers building a railway there, and a harmless eruption of bleeding wart-like nodules on the skin. Both occur only in the same narrow valleys, and most physicians hold them to be distinct. A medical student inoculates himself with blood from a nodule of a girl with the eruption.",
  "What might follow?",
  "the fever with its wasting of the blood, so that the two are stages of a single disease",
  ["the eruption only, without fever, so the nodules carry their own disease and the fever is a separate malady of the valleys",
   "a lasting protection from the fever, the mild eruption guarding against it as cowpox guards against smallpox",
   "a fever of the marsh kind, coming in regular bouts, so that both diseases are forms of the malaria of hot valleys"],
  "Daniel Carrión showed in 1885, by fatal self-inoculation, that Oroya fever and verruga peruana are one disease.",
  ["Carrión", "Carrion", "Oroya", "verruga", "Bartonella"],
  ["Oroya fever and verruga are one disease", "self-inoculation proves a single disease"])
