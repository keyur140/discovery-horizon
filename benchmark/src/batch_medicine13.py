# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Medicine and biology, batch 13 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

M = "medicine_biology"

q("MED-1923-PANCREAS-EXTRACT-FIRST-RAISES-SUGAR", M, 1923, 1922,
  "Kimball and Murlin's identification of a hyperglycaemic factor in pancreatic extracts (glucagon), separate from insulin.",
  "Glucagon",
  "Extracts of the pancreas made by the new method lower the blood sugar and keep diabetic dogs alive. But some crude extracts, injected into a vein, first raise the blood sugar for some minutes before it falls. The liver holds a large store of sugar in the form of animal starch.",
  "What might explain the first rise of the blood sugar?",
  "a second substance in the pancreas, quite separate from the one that lowers the sugar, which sets free sugar from the liver's stores",
  ["the very same substance that lowers the sugar, which, in any pure form, raises it a little for some minutes before it lowers it",
   "the alcohol used in making the extracts, which the body turns straight into sugar in the blood",
   "salts in the crude extracts, which draw sugar out of the muscles and into the blood"],
  "Charles Kimball and John Murlin identified in 1923 a blood-sugar-raising factor in pancreatic extracts, which they named glucagon.",
  ["Kimball", "Murlin", "glucagon"],
  ["second pancreatic hormone", "raises blood sugar", "breakdown of liver glycogen"])

q("MED-1925-MUSCLE-BANDS-COME-AND-GO", M, 1925, 1922,
  "Keilin's rediscovery of the cytochromes: pigments in cells whose absorption bands appear on reduction and fade on oxidation during respiration.",
  "David_Keilin",
  "Through a small hand spectroscope, the flight muscles of a living bee or wax moth show four dark absorption bands. When the insect is kept without oxygen the bands grow sharp and dark, and when it breathes air again they fade; they return at once in the presence of cyanide, which stops the breathing of cells. Insects have no red colouring matter in their blood.",
  "What might the bands come from?",
  "pigments of the muscle cells, reduced as the cells burn food and oxidised again by oxygen, carrying on their breathing",
  ["breakdown products of the colouring matter of blood, stored in the muscle from the food, and idle in its life and in its breathing alike",
   "the green colouring matter of the plants the insect fed on, gathered in its muscles and darkened whenever oxygen is lacking",
   "a pigment that stores oxygen in the muscle as the red matter of blood does, giving it up whenever the insect flies hard"],
  "David Keilin rediscovered and named the cytochromes in 1925, pigments alternately reduced and oxidised in cellular respiration.",
  ["Keilin", "cytochrome", "MacMunn", "histohaematin"],
  ["cytochromes", "respiratory pigments reduced and oxidised", "respiration within cells"])

q("MED-1928-WAVE-RUNS-ALONG-THE-COCHLEA", M, 1928, 1925,
  "Békésy's travelling wave: sound sets up a wave that runs along the basilar membrane from the base and peaks at a place set by the pitch.",
  "Georg_von_B%C3%A9k%C3%A9sy",
  "The membrane running along the coiled inner ear is narrow and stiff near its base and wide and slack at its far end. In ears taken from bodies after death, the membrane can now be watched under a microscope through a small window cut in the bone, with fine grains of silver scattered on it, while pure tones are played into the ear.",
  "What might be seen?",
  "a wave runs along the membrane from the base and grows to a peak at a place set by the pitch, nearer the base for high tones, then dying away",
  ["each short piece of the membrane vibrates on its own, like a separate string tuned to its own pitch, apart from its neighbours",
   "the whole membrane moves up and down as one piece at every pitch, leaving the sorting of pitches to the nerves",
   "a wave runs from the far end toward the base, its peak lying nearest the far end for the highest tones"],
  "Georg von Békésy observed in 1928 the travelling wave on the basilar membrane, peaking at a place set by frequency.",
  ["Békésy", "Bekesy", "travelling wave", "traveling wave", "basilar"],
  ["travelling wave", "place of peak set by pitch", "high tones near the base"])

q("MED-1934-CLAMPED-KIDNEY-RAISES-PRESSURE", M, 1934, 1931,
  "Goldblatt's experimental renal hypertension: constricting the renal arteries of dogs produces lasting high blood pressure.",
  "Harry_Goldblatt",
  "Many people with long-standing high blood pressure are found at death to have narrowed arteries in their kidneys, and it is disputed whether the kidney disease causes the high pressure or the pressure damages the kidneys. In dogs, an adjustable silver clamp can be placed on the main artery of a kidney, narrowing it by a chosen amount without closing it.",
  "What might happen when the arteries of both kidneys are narrowed?",
  "the blood pressure throughout the body rises and stays high for as long as the clamps remain, while the kidneys go on making urine",
  ["the blood pressure falls, since less blood passes through the kidneys and so the heart has a smaller load to push against",
   "the blood pressure stays as it was, since high pressure is always the cause and never the result of kidney disease",
   "the kidneys die within days and the dog dies of uraemia, its blood pressure unchanged to the end"],
  "Harry Goldblatt produced lasting hypertension in dogs by constricting the renal arteries in 1934.",
  ["Goldblatt", "renin", "angiotensin", "renovascular"],
  ["reduced kidney blood flow causes hypertension", "constricted renal artery", "kidney-driven rise of blood pressure"])

q("MED-1947-SALT-IN-BRAIN-STOPS-URINE", M, 1947, 1944,
  "Verney's osmoreceptors: a small injection of hypertonic saline into the carotid artery stops water diuresis by releasing the posterior pituitary hormone.",
  "Ernest_Basil_Verney",
  "A dog that drinks much water pours out dilute urine within the hour until the extra water is gone, and a hormone of the back part of the pituitary checks this flow. Nerves run down to that part of the pituitary from a region of the brain just above it. A small amount of strong salt solution can be injected into the artery of the neck that supplies the brain, too little to change the blood of the whole body.",
  "What might happen to the flow of urine after such an injection?",
  "it is checked within minutes, as if the hormone had been let out, though the kidneys get no more salt",
  ["it grows still greater, since salt in the blood always carries more water out of the body through the kidneys, wherever it is injected",
   "it is unchanged until the salt reaches the kidneys themselves, since they alone can sense the saltiness of the blood",
   "it stops entirely and for good, since the strong salt solution damages the nerves running to the pituitary"],
  "Ernest Verney showed in 1947 that osmoreceptors in the brain, sensing blood saltiness, control the release of antidiuretic hormone.",
  ["Verney", "osmoreceptor", "vasopressin", "antidiuretic"],
  ["osmoreceptors in the brain", "saltiness of the blood controls the hormone", "check of urine flow"])

q("MED-1949-BRAIN-STEM-WAKES-THE-CORTEX", M, 1949, 1946,
  "Moruzzi and Magoun's reticular activating system: stimulating the brainstem reticular formation turns the sleeping EEG into the waking pattern.",
  "Reticular_formation",
  "In a sleeping or lightly drugged cat, the electric waves of the brain's cortex are slow and large, and when the animal is woken by a sound or a touch they become small and fast. A core of scattered nerve cells runs up through the brain stem, apart from the main paths that carry messages from the senses. Fine electrodes can be placed in it and a weak current passed.",
  "What might happen when this core is stimulated in the sleeping cat?",
  "the cortex at once shows the small fast waves of waking, just as when the cat is roused, though no message comes from its senses",
  ["nothing changes in the cortex, since only the messages, arriving along the main paths from the senses, can rouse it from sleep",
   "the cat's muscles lose all their tone and the cortex goes silent, as when its blood supply is cut",
   "the slow and large waves stop at once, and the cortex stays silent until the weak current is turned off"],
  "Giuseppe Moruzzi and Horace Magoun showed in 1949 that stimulating the brainstem reticular formation produces cortical arousal.",
  ["Moruzzi", "Magoun", "reticular", "activating system"],
  ["brainstem arousal system", "cortical desynchronisation", "wakefulness kept by the reticular core"])
