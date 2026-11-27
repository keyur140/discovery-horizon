# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Medicine and biology, batch 22 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

M = "medicine_biology"


q("MED-1881-GERMS-SPREAD-THIN-ON-FIRM-JELLY", M, 1881, 1878,
  "Koch's solid-medium plate method: a mixture spread thinly on nutrient gelatin gives separate colonies, each from a single germ, yielding pure cultures.",
  "Robert_Koch",
  "Germs are grown in flasks of broth, but a broth sown from a sick animal or from soil soon holds several kinds mixed together, and a single slow-growing kind is easily overrun. On a cut slice of boiled potato left in the air, small separate spots of different colours appear, each spot keeping to its own colour and form. Gelatin dissolved in broth sets to a clear firm jelly when cool.",
  "How might a single kind of germ be got pure?",
  "spread a little of the mixture thinly over broth set firm with gelatin on a glass plate, so each germ grows into a little patch apart from the others, and take one onward",
  ["keep the mixed broth in the dark for some weeks, so the weaker kinds die off, and grow on whatever is left as the pure germ",
   "pass the mixed broth through a filter of unglazed porcelain, which lets the smaller kinds through and holds back the larger ones",
   "add a little carbolic acid to the broth, which kills the other kinds and spares the one that causes the disease"],
  "Robert Koch introduced pure culture on solid nutrient gelatin plates in 1881.",
  ["Koch", "pure culture", "plate culture", "Petri", "colony", "colonies"],
  ["solid culture medium", "separate colonies from single cells", "pure culture"])

q("MED-1889-HEAT-THEN-SHUT-OUT-THE-AIR", M, 1889, 1886,
  "Kitasato's pure culture of the tetanus bacillus: heating the mixed culture killed the other bacteria but not the tetanus spores, which were then grown without air.",
  "Kitasato_Shibasabur%C5%8D",
  "The germ of lockjaw is seen in wounds and soil as thin rods, some with a round swollen body at one end like a drumstick, but every attempt to grow it alone fails, other germs always growing with it. The round bodies of some germs survive heating that kills the germs themselves. Some germs grow only where air is shut out.",
  "How might the germ of lockjaw be grown pure?",
  "heat the mixed culture enough to kill the ordinary germs, then grow what survives on jelly kept away from air",
  ["grow the mixture in broth with plenty of air bubbled through it, since a germ that lives in wounds and in the soil needs much air to thrive",
   "grow it in the blood of a living horse alone, since the germ of lockjaw can live and multiply solely inside a living body",
   "cool the mixture on ice for several days, which kills all the other germs and leaves the lockjaw germ alive and ready to grow"],
  "Kitasato Shibasaburō grew the tetanus bacillus in pure culture in 1889 by heating mixed cultures and growing the survivors without air.",
  ["Kitasato", "anaerobic", "anaerobe"],
  ["heat-resistant spores", "growth without air", "pure culture of the tetanus germ"])

q("MED-1887-HEART-CURRENT-FROM-THE-LIMBS", M, 1887, 1885,
  "Waller's first human electrocardiogram: the heart's electrical activity recorded from the body surface with a capillary electrometer.",
  "Augustus_Desir%C3%A9_Waller",
  "Each beat of an exposed animal heart is accompanied by a small electric current in its muscle, which can be shown by laying a nerve-muscle preparation on it. A capillary electrometer, a fine glass tube of mercury and acid whose meniscus moves with the faintest voltage, can be watched through a microscope and photographed on a moving plate. The heart lies within the body, surrounded by salty fluids and tissues that conduct electricity.",
  "What might be recorded from a man's body without opening it?",
  "a small varying voltage with each heartbeat, picked up by leads from the hands or feet dipped in salt water",
  ["the rhythm of his breathing alone, since the chest wall and the lungs block every current of the heart from reaching the surface of the body",
   "the beat of his pulse as it shakes the meniscus, quite apart from any current",
   "a steady current flowing from head to foot, the same at every moment"],
  "Augustus Waller recorded the human heart's electrical activity from the body surface in 1887.",
  ["Waller", "electrocardiogram", "ECG", "EKG", "Einthoven"],
  ["heart currents at the body surface", "volume conduction", "first human electrocardiogram"])

q("MED-1884-SAILORS-GIVEN-MORE-MEAT", M, 1884, 1882,
  "Takaki's dietary experiment on the training ship Tsukuba: replacing much of the polished rice with meat, milk and barley nearly eliminated beriberi.",
  "Takaki_Kanehiro",
  "Beriberi, with swollen legs, numbness and failing hearts, strikes a large share of the sailors of the Japanese navy, who live mostly on polished white rice, while British sailors on a diet richer in meat and bread rarely suffer from it. Officers, who eat more meat and vegetables, fall ill less often than the men. A training ship is to sail the same long voyage on which, a year before, many of its crew fell ill.",
  "What might happen if the crew is given more meat, milk and barley in place of much of the rice?",
  "beriberi almost vanishes on the voyage, with only a handful of cases among men who refused the new food",
  ["beriberi strikes just as before, since the disease is carried by a germ in the damp air of the lower decks, whatever the men are given to eat",
   "beriberi grows worse, the rich new food overloading the sailors' stomachs in the heat",
   "the men fall ill with scurvy instead, the rice having kept them free of it"],
  "Takaki Kanehiro showed in 1884 that changing the naval diet from polished rice to one with more meat, milk and barley nearly eliminated beriberi.",
  ["Takaki", "vitamin", "thiamine"],
  ["dietary cause of beriberi", "controlled voyage comparison", "polished rice diet"])

q("MED-1883-BEAT-BLOCKED-BETWEEN-CHAMBERS", M, 1883, 1880,
  "Gaskell's demonstration of heart block in the tortoise heart: clamping the junction between atria and ventricle progressively blocks conduction (2:1, 3:1, then complete block), showing the beat is conducted through muscle.",
  "Walter_Holbrook_Gaskell",
  "In the heart of the tortoise the beat starts in the great veins, passes to the upper chambers and then to the lower. The muscle of the heart is joined from part to part by narrow bridges of muscle. A clamp can be tightened step by step on the narrow band of muscle between the upper and lower chambers.",
  "What might the tightening clamp do to the beats?",
  "first let only every second or third beat pass to the lower chambers, then stop them all, the upper chambers beating on",
  ["slow the upper and lower chambers alike, the two always keeping exactly the same rate, however tightly the narrow band is squeezed in the clamp",
   "make the lower chambers beat faster than the upper ones, since the squeezed band then sends them a stream of extra beats of its own, one after another",
   "stop the upper chambers at once, while the lower ones go on beating at the old rate, since the beat in truth starts low in the heart and runs upward"],
  "Walter Gaskell showed in 1883 that clamping the junction between the chambers of the tortoise heart blocks the beat step by step.",
  ["Gaskell", "heart block", "atrioventricular"],
  ["conduction through heart muscle", "partial then complete block", "myogenic conduction"])

q("MED-1890-BUSY-BRAIN-DRAWS-MORE-BLOOD", M, 1890, 1888,
  "Roy and Sherrington's proposal that the brain regulates its own blood supply locally, the products of its metabolism dilating its vessels in proportion to its activity.",
  "Haemodynamic_response",
  "The brain's blood supply is thought by many to follow passively the general blood pressure of the body. When the brain works, its cells use up materials and leave behind products of their chemical change. Extracts of brain tissue and some of these products, injected into the blood, make the brain's own volume swell, measured in an animal whose skull is opened, while the general blood pressure stays the same.",
  "What might this suggest about the blood supply of the brain?",
  "the brain has its own means of matching its blood to its work, the products of its activity widening its vessels so that busy parts get more blood",
  ["the brain's vessels narrow whenever it works, to shield the busy cells from the strong pulse of the blood",
   "the swelling comes from the brain cells themselves growing larger while they work, the blood in them staying just the same",
   "the injected matter thickens the blood so that it flows slowly and gathers in the skull, the brain's work making little difference"],
  "Charles Roy and Charles Sherrington proposed in 1890 that the brain's own metabolic products adjust its local blood supply to its activity.",
  ["Roy", "Sherrington", "neurovascular coupling", "functional hyperaemia"],
  ["local regulation of brain blood flow", "metabolic products dilate vessels", "activity matched by blood supply"])

q("MED-1910-ARSENIC-COMPOUND-606", M, 1910, 1907,
  "Ehrlich and Hata's systematic screening of arsenic compounds that found arsphenamine (Salvarsan, compound 606), the first effective chemotherapy for syphilis.",
  "Arsphenamine",
  "Certain dyes stain some germs and leave the cells of the body unstained, and a few dyes given to infected mice kill the germs in their blood. The corkscrew germ of syphilis has lately been found, and an arsenic-bearing drug has been found to act on related germs in animals, though it damages the eyes. Chemists can now make hundreds of related arsenic compounds, each changed a little from the last.",
  "How might a cure for syphilis be found?",
  "prepare the variants in turn and try each on sick beasts in the laboratory, until one clears the infection at doses the beasts bear well",
  ["give the arsenic drug in far larger doses, since a germ is killed only by a dose close to the one that would harm the patient too, the eyes being a small price",
   "make a serum from horses given the corkscrew germ, since every disease of germs is cured by the serum of an animal made immune, as diphtheria is",
   "give the patient large doses of iodide alone, which dissolves the germ in the blood within days"],
  "Paul Ehrlich and Sahachiro Hata found arsphenamine (Salvarsan) in 1910 by systematically testing arsenic compounds.",
  ["Ehrlich", "Hata", "Salvarsan", "arsphenamine", "606", "magic bullet"],
  ["systematic screening of compounds", "selective toxicity", "chemotherapy"])

q("MED-1916-SUGAR-KEEPS-STORED-BLOOD", M, 1916, 1915,
  "Rous and Turner's citrate-glucose solution, which preserved red cells in cold-stored blood for weeks, making blood depots possible.",
  "Peyton_Rous",
  "Blood mixed with a salt of citric acid no longer clots and can be given to a patient some hours after it is drawn, but kept longer in the cold its red cells break up and it becomes useless within a few days. Red cells, like other living cells, use sugar as food.",
  "What might keep such blood fit for use far longer?",
  "add a measured amount of sugar along with the citrate, so that kept cold the red cells last for weeks in good order",
  ["keep the blood frozen solid, without anything added, since cold stops all decay and the red cells come back whole when it thaws",
   "add more citrate, since a stronger dose stops the slow clotting that breaks the cells",
   "keep the blood warm at body heat, as it is kept in the living body"],
  "Peyton Rous and Joseph Turner showed in 1916 that adding glucose to citrated blood preserves the red cells in cold storage for weeks.",
  ["Rous", "Turner", "blood bank", "glucose"],
  ["sugar preserves stored red cells", "cold storage of blood", "citrate-glucose solution"])
