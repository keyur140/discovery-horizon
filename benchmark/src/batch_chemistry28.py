# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Chemistry, batch 28 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

C = "chemistry"



q("CHE-1886-OXIME-BECOMES-AMIDE", C, 1886, 1885,
  "Beckmann rearrangement: benzophenone oxime treated with phosphorus pentachloride (then water) rearranges to benzanilide, an aryl group migrating from carbon to nitrogen.",
  "Beckmann_rearrangement",
  "Ketones react with hydroxylamine to give oximes, in which the oxygen of the ketone is replaced by a nitrogen carrying an OH group. The oxime of benzophenone, which has two benzene rings on its central carbon, is dissolved in ether and treated with phosphorus pentachloride, and water is then added.",
  "What might the product be?",
  "benzanilide, an amide in which one ring has moved from the carbon onto the nitrogen",
  ["benzophenone again, the chloride stripping the nitrogen group away and the water then restoring the ketone",
   "a stable chloride of the oxime, the chlorine simply taking the place of the OH group and surviving the water",
   "benzene and benzonitrile, the oxime falling apart into two pieces as soon as the chloride attacks it"],
  "Ernst Otto Beckmann found in 1886 that benzophenone oxime rearranges to benzanilide under phosphorus pentachloride.",
  ["Beckmann"],
  ["oxime to amide rearrangement", "group migration to nitrogen"])

q("CHE-1881-AMIDE-LOSES-A-CARBON", C, 1881, 1880,
  "Hofmann rearrangement: an amide treated with bromine and alkali gives a primary amine with one fewer carbon (acetamide to methylamine), the carbonyl carbon leaving as carbonate.",
  "Hofmann_rearrangement",
  "Acetamide, the amide of acetic acid, reacts with bromine and caustic potash to give a crystalline bromo-amide in which a bromine atom sits on the nitrogen. When this bromo-amide is warmed with more strong alkali, a gas with a sharp smell like that of ammonia comes off and can be caught in acid.",
  "What might the gas be?",
  "methylamine, an amine one carbon shorter than the amide with the lost carbon held as carbonate",
  ["ammonia itself, stripped off the amide by the hot alkali while the acetic part stays behind as acetate",
   "ethylamine, the amide group being reduced in place to an amine that keeps both of the original carbons",
   "bromine vapour mixed with steam, driven back out of the bromo-amide by the heat of the warm alkali"],
  "August Wilhelm von Hofmann found in 1881 that amides with bromine and alkali give amines with one carbon fewer.",
  ["Hofmann"],
  ["amide degradation to amine", "loss of one carbon"])

q("CHE-1940-BISMUTH-STRUCK-BY-ALPHAS", C, 1940, 1939,
  "Corson, MacKenzie and Segrè made astatine (element 85) by bombarding bismuth-209 with 32 MeV alpha particles: 209Bi(alpha,2n)211At, half-life about 7.5 hours.",
  "Astatine",
  "Element 85, the place below iodine in the column of halogens, has eluded every search in minerals. A cyclotron can now drive alpha particles of about thirty-two million electronvolts into a target, enough to overcome the repulsion of heavy nuclei. Bismuth, element 83, has a single stable kind of atom.",
  "What might bismuth struck by these alpha particles yield?",
  "a new radioactive element 85, made as bismuth takes in an alpha particle and throws out two neutrons before decaying over some hours",
  ["polonium alone, each alpha particle knocking a proton out of the bismuth nucleus as it passes through",
   "a stable element 85, collecting on the target as a dark solid much like iodine in its chemistry",
   "lead and thallium, the alpha particles chipping small fragments off the bismuth nucleus"],
  "Corson, MacKenzie and Segrè made element 85 in 1940 by striking bismuth with alpha particles from a cyclotron.",
  ["astatine", "Segrè", "Corson", "MacKenzie"],
  ["synthesis of element 85", "alpha-induced nuclear reactions"])

q("CHE-1964-DARK-REAGENT-MATCHES-LIGHT", C, 1964, 1963,
  "Foote and Wexler: hypochlorite plus hydrogen peroxide (which makes singlet oxygen chemically) gives the same products and ratios as dye-sensitized photooxygenation, implicating singlet oxygen.",
  "Singlet_oxygen",
  "With a dye, light and oxygen, alkenes such as tetramethylethylene take up oxygen to give hydroperoxides with the double bond shifted, and dienes give ring peroxides, in a characteristic pattern. Some chemists hold that the excited dye binds oxygen and hands it on, while others hold that the dye passes its energy to oxygen, giving an energetic form of oxygen that does the attacking. Hypochlorite and hydrogen peroxide react to release oxygen with a red glow, and the mixture needs neither dye nor light.",
  "What might this mixture give with the same alkenes?",
  "the same products in the same proportions as with dye and light",
  ["plain combustion, the energetic oxygen burning the alkenes to carbon dioxide and water instead",
   "chlorohydrins alone, the hypochlorite adding chlorine and hydroxyl across each double bond",
   "a different set of peroxides, with the oxygen added to the opposite ends from the dye reaction"],
  "Christopher Foote and Sol Wexler showed in 1964 that hypochlorite and peroxide reproduce the products of dye-sensitized oxygenation.",
  ["Foote", "Wexler", "singlet oxygen", "singlet"],
  ["singlet oxygen", "photosensitized oxygenation mechanism"])

q("CHE-1962-PULSED-WATER-TURNS-BLUE", C, 1962, 1961,
  "Hart and Boag: pulse radiolysis of water shows a broad intense absorption peaking near 700 nm (the hydrated electron), decaying in microseconds.",
  "Solvated_electron",
  "A pulse of fast electrons lasting about two millionths of a second is fired from an accelerator into very pure water, and a beam of light through the water records its absorption at each wavelength just afterwards. Chemical evidence suggests that irradiated water briefly holds a strong reducing agent carrying a negative charge, whose reactions depend on the salts present.",
  "What might the absorption record show in the moments after the pulse?",
  "an intense broad band in the red and near infrared, peaking near 700 nanometres and gone within microseconds",
  ["the absorption of plain water and little else, every product of the pulse being far too short-lived for any beam to catch",
   "a sharp narrow line deep in the ultraviolet that lingers for hours",
   "a band in the red that stays for days, the water turning permanently coloured"],
  "Edwin Hart and Jack Boag found in 1962 that pulsed water shows a broad red absorption from the short-lived hydrated electron.",
  ["Hart", "Boag", "hydrated electron", "solvated electron"],
  ["hydrated electron", "pulse radiolysis"])
