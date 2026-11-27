# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Chemistry, batch 22 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

C = "chemistry"

q("CHE-1884-COPPER-SALT-TRADES-FOR-NITROGEN", C, 1884, 1881,
  "The Sandmeyer reaction: aryl diazonium salts heated with copper(I) chloride, bromide or cyanide give the aryl chloride, bromide or nitrile.",
  "Sandmeyer_reaction",
  "Benzene diazonium chloride, made from aniline and nitrous acid in the cold, gives off its nitrogen readily when warmed, and in water it then gives phenol. Trying to join it with copper acetylide, a chemist obtained chlorobenzene instead, in good yield; the copper compound had been made in a solution of cuprous chloride in hydrochloric acid.",
  "What might the diazonium salt give when warmed with cuprous bromide in hydrobromic acid?",
  "bromobenzene in good yield, the nitrogen leaving and the bromine of the copper salt taking its place on the ring",
  ["chlorobenzene once more, since it is the copper itself, whatever its salt, that turns the diazonium salt into the chloride",
   "phenol alone, since in water it is always the water itself that takes the place of the nitrogen on the ring, whatever else is present",
   "a stable coloured compound of copper and the diazonium salt, which keeps all of its nitrogen"],
  "Traugott Sandmeyer discovered in 1884 that copper(I) salts convert diazonium salts into aryl halides and nitriles.",
  ["Sandmeyer", "Sandmeyer reaction"],
  ["copper(I) salt replaces the diazonium group", "aryl halides from diazonium salts", "general substitution"])

q("CHE-1885-SMALL-RINGS-BENT-OUT-OF-SHAPE", C, 1885, 1881,
  "Baeyer's strain theory: rings whose angles depart from the tetrahedral angle are strained, explaining the easy opening of three- and four-membered rings.",
  "Ring_strain",
  "The four bonds of a carbon atom point toward the corners of a regular four-faced solid, at angles of about 109 degrees to one another. Rings of three and of four carbon atoms are opened easily, by hydrogen bromide or by hydrogen over nickel, while rings of five and of six carbons are as stable as open chains. The angles of a flat triangle are 60 degrees, of a square 90 and of a flat pentagon 108.",
  "What might explain the differences in stability?",
  "in the small rings the bonds are bent far from their own angle, leaving such a ring under strain that is relieved when it opens, while a ring of five lies near that angle",
  ["small rings are held together by fewer bonds in all than large rings, and a body held by fewer bonds, of any kind, breaks more easily",
   "large rings carry more hydrogen atoms, which shield their carbons from attack by any reagent",
   "small rings are lighter, and light molecules always react faster than heavy ones"],
  "Adolf von Baeyer proposed his strain theory of carbon rings in 1885.",
  ["Baeyer", "strain theory", "ring strain", "angle strain"],
  ["angle strain", "deviation from tetrahedral angle", "small rings unstable"])

q("CHE-1913-SOAP-SIDE-STAYS-OUTSIDE", C, 1913, 1910,
  "Bancroft's rule: the phase in which the emulsifier is more soluble becomes the continuous phase (water-soluble soaps give oil-in-water, oil-soluble calcium soaps water-in-oil emulsions).",
  "Bancroft_rule",
  "Oil shaken with water separates again at once, but a little soap keeps it spread through the water as fine drops, giving a milky emulsion of oil in water. Common soaps of sodium dissolve in water but hardly in oil. Soaps of calcium hardly dissolve in water but dissolve well in oil. Such agents gather in the thin film between the two liquids.",
  "What might oil and water shaken with a calcium soap give?",
  "fine drops of water spread through the oil, the oil being the outer liquid, since that soap dissolves in oil",
  ["fine drops of oil spread through the water, just as with common soap, since every soap keeps the oil as the drops",
   "two layers that part again at once, since a soap that barely dissolves in water is too weak to hold any emulsion together",
   "a stiff white jelly in which neither liquid forms separate drops"],
  "Wilder Bancroft stated in 1913 that the liquid in which the emulsifier is more soluble forms the continuous phase.",
  ["Bancroft", "Bancroft rule", "water-in-oil"],
  ["emulsifier solubility decides the continuous phase", "water-in-oil emulsion", "interfacial film"])

q("CHE-1914-CARBON-FREE-MIRROR-FORMS", C, 1914, 1911,
  "Werner's resolution of the carbon-free cobalt complex 'hexol' into optical isomers, showing that optical activity does not require carbon.",
  "Alfred_Werner",
  "Optical activity has been found only in compounds of carbon. A chemist has resolved metal compounds into mirror-image forms, but critics say that their activity comes from the carbon atoms of the ethylenediamine groups bound to the metal. A compound of cobalt built from ammonia and hydroxide groups alone, holding no carbon at all, has a shape that should exist as two mirror images.",
  "What might happen when it is combined with an optically active acid and separated?",
  "it parts into two forms that turn light strongly in opposite directions",
  ["it gives one form only, turning light neither way, since activity of this kind needs at least one atom of carbon in the compound",
   "it parts into two forms that turn light the same way, since the acid alone gives both of them their activity",
   "it breaks up at once into cobalt oxide and ammonia, since compounds lacking carbon are too weak to hold such a shape"],
  "Alfred Werner resolved the carbon-free complex hexol into optical isomers in 1914.",
  ["Werner", "hexol", "optical isomers", "carbon-free"],
  ["optical activity without carbon", "octahedral cobalt complex", "resolution into enantiomers"])

q("CHE-1948-FOUR-ACETYLENES-MAKE-A-RING", C, 1948, 1940,
  "Reppe's nickel-catalysed tetramerisation of acetylene to cyclooctatetraene.",
  "Cyclooctatetraene",
  "Cyclooctatetraene, a ring of eight carbons with four double bonds, has been made only by a long route of many steps from a rare bark alkaloid. Acetylene can now be handled safely under pressure if it is diluted with nitrogen, and nickel compounds are known to join unsaturated molecules to one another. Acetylene is heated under pressure in a solvent with a little nickel cyanide.",
  "What might the acetylene give?",
  "rings of eight carbons each built from four of them, in good yield",
  ["a black powder of carbon that explodes on warming, since acetylene under pressure always breaks down into carbon and hydrogen",
   "long chains of carbon, setting into a dark rubbery solid that fills the whole vessel",
   "rings of four carbons, each made of two acetylene molecules joined end to end"],
  "Walter Reppe reported in 1948 the nickel-catalysed conversion of acetylene to cyclooctatetraene.",
  ["Reppe", "tetramerisation", "tetramerization"],
  ["metal-catalysed cyclisation", "four acetylenes to one ring", "nickel catalyst"])
