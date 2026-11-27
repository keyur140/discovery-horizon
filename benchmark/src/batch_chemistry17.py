# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Chemistry, batch 17 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

C = "chemistry"

q("CHE-1926-IONS-PAIR-IN-WEAK-SOLVENTS", C, 1926, 1924,
  "Bjerrum's ion association: oppositely charged ions that come close form ion pairs, explaining deviations from Debye-Hückel theory for highly charged ions and low-dielectric solvents.",
  "Niels_Bjerrum",
  "The new theory of strong electrolytes treats each ion as a charge surrounded by a cloud of opposite charge, and it fits dilute solutions of common salt in water well. For salts of doubly or triply charged ions, and for salts dissolved in liquids such as alcohol that weaken electric forces far less than water does, the conductivity falls well below the theory even in dilute solution.",
  "What might explain the shortfall?",
  "ions of opposite charge that come very close are held together in pairs, which carry no current and act as single bodies",
  ["the salt is only partly dissolved, the rest floating in the liquid as solid grains too small to be seen",
   "the liquid itself splits into ions that carry current the wrong way, cancelling part of the salt's current",
   "the ions lose their charge in such liquids, turning back into neutral atoms of the metal and of the acid"],
  "Niels Bjerrum proposed ion-pair association in 1926 to explain deviations from Debye-Hückel theory.",
  ["Bjerrum", "ion pair", "ion-pair", "ion association"],
  ["ion pairs", "association of oppositely charged ions", "weakly screening solvents favour pairing"])

q("CHE-1932-RUBBER-PULLS-BY-COILING", C, 1932, 1929,
  "Meyer, von Susich and Valkó's kinetic (entropic) theory of rubber elasticity: the retractive force comes from the tendency of flexible chains to return to random coiled shapes.",
  "Rubber_elasticity",
  "A stretched band of rubber warms, and a weight hanging from a stretched band rises when the band is heated, while a steel wire under load lengthens when heated. Rubber is made of very long, flexible chain molecules that can twist freely about their bonds.",
  "What might give stretched rubber its pull?",
  "the chains' drift into countless crumpled shapes, so that their heat motion undoes any stretching into fewer straight shapes",
  ["the pull of the atoms of the chains on one another, the bonds being stretched like the springs of a steel wire under its load",
   "air held in tiny pores all through the rubber, which is thinned out when the band is stretched and so pulls the band back again",
   "the sulphur bridges alone, each acting as a tiny coiled spring between the chains"],
  "Kurt Meyer, G. von Susich and E. Valkó proposed in 1932 that rubber elasticity arises from the entropy of coiling chains.",
  ["entropic", "entropy", "Kuhn", "Meyer", "Valkó", "Susich"],
  ["entropic elasticity", "random coiling of chains", "retraction driven by thermal motion"])

q("CHE-1935-ICE-KEEPS-DISORDER-AT-ZERO", C, 1935, 1934,
  "Pauling's explanation of the residual entropy of ice: proton disorder obeying the ice rules gives R ln(3/2) per mole.",
  "Residual_entropy",
  "The entropy of water vapour found from its spectrum is larger, by about 0.8 calorie per degree per mole, than that found by measuring the heats of ice and water from the lowest temperatures reached, taking the crystal's entropy at absolute zero as nothing. In ice each oxygen atom has four others around it, with a hydrogen nucleus on each line joining two oxygens, nearer to one of them. Each molecule keeps its own two hydrogens.",
  "What might explain the difference?",
  "ice keeps a frozen disorder, since the hydrogens can be set near one oxygen or the other in a vast number of ways that all keep the molecules whole",
  ["the spectrum gives a false value, since water vapour holds many loosely joined pairs of molecules that the spectrum does not show",
   "the law that crystals lose all entropy at absolute zero is wrong for all crystals, which all keep some of it",
   "the spinning of the hydrogen nuclei adds entropy to the vapour that the ice somehow lacks"],
  "Linus Pauling explained in 1935 the residual entropy of ice as proton disorder obeying the ice rules.",
  ["Pauling", "residual entropy", "ice rules", "Giauque"],
  ["residual entropy", "proton disorder", "ice rules"])

q("CHE-1944-SODIUM-IN-AMMONIA-HALF-REDUCES", C, 1944, 1936,
  "Birch reduction: sodium in liquid ammonia with an alcohol reduces aromatic rings to non-conjugated 1,4-cyclohexadienes.",
  "Birch_reduction",
  "Sodium dissolves in liquid ammonia to give a deep blue solution that holds free electrons. Benzene rings resist reduction by most means short of hydrogen with metal catalysts under pressure, which reduce them fully. In the presence of an alcohol, which gives up hydrogen ions, such blue solutions reduce many unsaturated substances.",
  "What might happen when methoxybenzene is treated with sodium in liquid ammonia and alcohol?",
  "the ring takes up two hydrogen atoms at opposite corners, giving a ring with two separated double bonds",
  ["the ring takes up six hydrogen atoms, giving a fully saturated ring, just as with hydrogen and a metal catalyst under pressure",
   "the ring is left untouched, since a benzene ring can take up hydrogen only under pressure with a catalyst",
   "the ring is broken open into a straight chain of six carbons"],
  "Arthur Birch reduced aromatic rings to 1,4-cyclohexadienes with sodium in liquid ammonia and alcohol in 1944.",
  ["Birch", "cyclohexadiene", "dissolving metal"],
  ["partial reduction of the aromatic ring", "1,4-diene product", "electrons dissolved in ammonia"])

q("CHE-1956-BORON-HYDRIDE-ADDS-AT-THE-END", C, 1956, 1953,
  "H. C. Brown's hydroboration: diborane adds rapidly to alkenes in ether at room temperature, and oxidation gives the anti-Markovnikov alcohol.",
  "Hydroboration%E2%80%93oxidation_reaction",
  "Diborane can be made in ether solution from sodium borohydride and boron fluoride. In a boron-hydrogen bond the hydrogen carries the more negative share of the charge. Compounds with a carbon-boron bond are oxidised by alkaline hydrogen peroxide, each boron being replaced by a hydroxyl group.",
  "When diborane is made in ether together with 1-hexene at room temperature and the product oxidised, what alcohol might result?",
  "chiefly 1-hexanol, with the hydroxyl on the end carbon, formed within an hour at room temperature",
  ["chiefly 2-hexanol, with the hydroxyl on the inner carbon of the double bond, just as when an acid adds water to the olefin",
   "only the hexene back unchanged, since diborane joins olefins only when heated strongly with them for many hours, even in ether",
   "chiefly a hexanediol, with a hydroxyl group on each of the two carbon atoms that held the double bond"],
  "Herbert C. Brown discovered in 1956 the rapid hydroboration of alkenes in ether, giving anti-Markovnikov alcohols after oxidation.",
  ["Brown", "hydroboration", "anti-Markovnikov", "organoborane"],
  ["hydroboration", "anti-Markovnikov alcohol", "rapid addition in ether"])
