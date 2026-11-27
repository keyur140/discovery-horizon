# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Medicine and biology, batch 14 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

M = "medicine_biology"

q("MED-1909-CALCIUM-QUIETS-THE-CONVULSIONS", M, 1909, 1906,
  "MacCallum and Voegtlin's finding that parathyroid tetany comes with low blood calcium and is relieved by calcium salts.",
  "Parathyroid_gland",
  "Removing the thyroid together with the small bodies beside it causes fatal convulsions, called tetany, in dogs, while removing the thyroid alone and sparing the small bodies does not. The blood and tissues of dogs in tetany are found to hold less calcium than normal. Salts of calcium are known to steady the beating of the heart and the excitability of nerves.",
  "What might stop the convulsions?",
  "an injection of a salt of calcium, which quiets them within minutes, though they return as the salt is used up",
  ["a dose of sodium carbonate, which makes the blood more alkaline, and so calms the overexcited nerves within the hour",
   "a dose of salts of potassium, which calm the overexcited nerves and muscles and so stop the convulsions within minutes",
   "a diet rich in meat, since the convulsions come from a hunger of the body for protein"],
  "William MacCallum and Carl Voegtlin showed in 1909 that parathyroid tetany comes with low blood calcium and is relieved by calcium salts.",
  ["MacCallum", "Voegtlin", "parathormone", "parathyroid hormone", "hypocalcaemia"],
  ["calcium relieves tetany", "the small glands govern blood calcium", "low calcium causes convulsions"])

q("MED-1924-THICK-FIBRES-CONDUCT-FASTER", M, 1924, 1921,
  "Erlanger and Gasser's cathode-ray oscillograph study of the compound action potential: fibres of larger diameter conduct faster, giving separate elevations.",
  "Joseph_Erlanger",
  "A nerve trunk holds fibres of many thicknesses. Stimulating one end with a single shock and recording the electric wave at a distance with the new cathode-ray oscillograph shows not one wave but several separate crests. The crests lie further apart the longer the stretch of nerve between the shock and the recording point.",
  "What might explain the separate crests?",
  "fibres of different thickness carry their impulses at different speeds, the thickest the fastest, so their impulses arrive at different times",
  ["each fibre sends several impulses in quick succession after every shock, the crests being these repeated impulses",
   "the wave is reflected to and fro between the two ends of the nerve, each crest being one more echo",
   "the thinnest fibres carry their impulses fastest, since a thin fibre, being slight, offers less matter to be excited"],
  "Joseph Erlanger and Herbert Gasser showed in 1924 that nerve fibres conduct at speeds that increase with their diameter.",
  ["Erlanger", "Gasser", "compound action potential"],
  ["conduction speed rises with fibre diameter", "compound action potential", "fibre groups"])

q("MED-1930-PITUITARY-LOSS-EASES-DIABETES", M, 1930, 1927,
  "Houssay's finding that removing the pituitary greatly lessens the diabetes of pancreatectomised dogs (the Houssay dog).",
  "Bernardo_Houssay",
  "Removing the pancreas of a dog produces severe diabetes, fatal within weeks unless insulin is given. The pituitary at the base of the brain makes several hormones, one of which governs growth, and giant growth in man often comes with diabetes. A dog has both its pancreas and its pituitary removed.",
  "What might happen to the dog?",
  "its diabetes is much milder than when the pancreas alone is removed, and it lives on for long without insulin, though easily made short of sugar",
  ["its diabetes is far more severe than when the pancreas alone is removed, and it dies within days, even when insulin is given",
   "its diabetes is just as with the pancreas removed alone, the pituitary having nothing to do with sugar",
   "it is quite free of diabetes, its blood sugar staying entirely normal on any diet"],
  "Bernardo Houssay showed in 1930 that removing the pituitary greatly lessens pancreatic diabetes in dogs.",
  ["Houssay", "Houssay dog", "Biasotti"],
  ["pituitary hormones oppose insulin", "milder diabetes after hypophysectomy", "hormonal balance of blood sugar"])

q("MED-1930-PURE-HYDROCARBON-CAUSES-CANCER", M, 1930, 1928,
  "Kennaway and Hieger's finding that a pure synthetic polycyclic hydrocarbon, dibenzanthracene, causes skin cancer in mice.",
  "Ernest_Kennaway",
  "Coal tar painted on the skin of mice for months causes cancers. The fractions of tar that do so give off a characteristic blue-violet glow under ultraviolet light, much like that of certain hydrocarbons made in the laboratory, with several benzene rings fused together. One such hydrocarbon, pure and free of tar, is painted on the skin of mice for months.",
  "What might happen?",
  "it causes growths like those from tar, showing that one single substance can do so",
  ["the mice show only a passing redness that heals, since cancer from tar needs the joint action of many of its substances together",
   "the mice stay quite healthy, since cancer comes only from living germs carried in the tar",
   "the mice develop cancers only if arsenic is added, since tar cancers come from arsenic in the tar"],
  "Ernest Kennaway and Izrael Hieger showed in 1930 that pure dibenzanthracene causes skin cancer in mice.",
  ["Kennaway", "Hieger", "dibenzanthracene", "benzopyrene", "carcinogen"],
  ["pure chemical carcinogen", "polycyclic aromatic hydrocarbon", "skin cancer in mice"])

q("MED-1936-CANCER-AGENT-IN-THE-MILK", M, 1936, 1933,
  "Bittner's milk factor: high-cancer-strain mice fostered by low-cancer-strain mothers rarely develop breast cancer, so the agent passes in milk (mouse mammary tumour virus).",
  "Mouse_mammary_tumor_virus",
  "In one strain of mice most females develop cancer of the breast, and in another few do. In crosses between the strains, the tendency passes chiefly through the mother rather than the father. Newborn young of the high-cancer strain are taken from their mothers at birth and suckled by mothers of the low-cancer strain.",
  "What might happen to these young?",
  "they rarely develop breast cancer, the cause passing from mother to young in her milk",
  ["they develop it as often as their own strain, since the cause lies in the egg and passes from mother to young before birth",
   "they develop it more often, since a foreign mother's milk weakens their bodies",
   "they develop it as often as before, and pass it on to the mothers that suckle them"],
  "John Bittner showed in 1936 that a mammary tumour agent passes to mice through the mother's milk.",
  ["Bittner", "milk factor", "mammary tumour virus", "MMTV"],
  ["agent transmitted in milk", "foster nursing", "transmissible cancer agent"])

q("MED-1948-VITAMIN-BLOCKER-CHECKS-LEUKAEMIA", M, 1948, 1946,
  "Farber's temporary remissions of childhood acute leukaemia with the folic acid antagonist aminopterin.",
  "Sidney_Farber",
  "Children with acute leukaemia die within weeks. Folic acid, a vitamin newly made in the laboratory, given to some such children seemed to hasten the growth of their leukaemic cells. Chemists have made substances closely resembling folic acid that block its use by the body.",
  "What might one of these blocking substances do for such children?",
  "bring about a remission in some of them, the leukaemic cells dwindling in blood and marrow for weeks or months before returning",
  ["cure the leukaemia for good in most of them, since leukaemic cells cannot live even a single day without folic acid",
   "make the leukaemia grow faster, since anything so like folic acid must act as folic acid",
   "leave the leukaemia quite unchanged, since leukaemic cells live without any vitamins"],
  "Sidney Farber reported in 1948 temporary remissions of childhood leukaemia with the folic acid antagonist aminopterin.",
  ["Farber", "aminopterin", "methotrexate", "antifolate", "chemotherapy"],
  ["folic acid antagonist", "temporary remission", "cancer chemotherapy"])
