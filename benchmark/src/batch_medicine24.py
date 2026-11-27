# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Medicine and biology, batch 24 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

M = "medicine_biology"



q("MED-1939-NERVE-INSIDE-TURNS-POSITIVE", M, 1939, 1938,
  "Hodgkin and Huxley's (and Curtis and Cole's) intracellular recording from the squid giant axon: the action potential overshoots zero, the inside briefly becoming positive by about 40 mV.",
  "Alan_Hodgkin",
  "The giant nerve fibre of the squid is wide enough for a fine glass tube filled with sea water to be pushed down its middle, so that the voltage between the inside and the outside of the fibre's membrane can be recorded directly. At rest the inside sits about fifty millivolts negative to the outside. Impulses can be started by a shock at one end.",
  "What might the inside voltage do as an impulse passes the tube?",
  "swing past zero, the inside becoming positive by some forty millivolts for a moment",
  ["fall to zero and stay there briefly, the membrane opening to every ion alike so that the voltage across it vanishes",
   "grow more negative, the impulse driving charge outward",
   "stay level, the impulse running along the outer surface"],
  "Hodgkin and Huxley found in 1939, recording inside the squid giant axon, that the action potential overshoots zero and the inside briefly turns positive.",
  ["Hodgkin", "Huxley", "overshoot"],
  ["action potential overshoot", "intracellular recording"])

q("MED-1939-MUSCLE-PROTEIN-SPLITS-ATP", M, 1939, 1938,
  "Engelhardt and Lyubimova: purified myosin itself has ATP-splitting (ATPase) activity, so the contractile protein is the enzyme that releases energy from ATP.",
  "Vladimir_Engelhardt",
  "Muscle draws its energy for work from splitting adenosine triphosphate, and an enzyme in muscle extracts frees phosphate from it. Myosin, the long protein making up most of the contractile threads of muscle, can be extracted with strong salt solution and purified by repeated precipitation, which usually strips away the many enzymes that come out of muscle with it.",
  "What might happen when adenosine triphosphate is added to the purified myosin?",
  "phosphate is split off rapidly, the splitting power staying with the myosin through every purification",
  ["the myosin binds the compound tightly and holds it unchanged, the splitting enzyme having been washed away in purification",
   "the myosin turns into a jelly that sets solid, with phosphate split only after a crude muscle extract is added back",
   "the myosin breaks down into its separate amino acids"],
  "Engelhardt and Lyubimova showed in 1939 that purified myosin itself splits ATP, the contractile protein being the enzyme.",
  ["Engelhardt", "Lyubimova", "ATPase"],
  ["myosin ATPase", "contractile protein as enzyme"])

q("MED-1939-SOIL-MICROBE-KILLS-COCCI", M, 1939, 1938,
  "Dubos's tyrothricin (gramicidin): a soil bacillus selected by enriching soil with living Gram-positive cocci releases a substance that kills those cocci in culture and protects mice.",
  "Gramicidin",
  "Everything that dies is in time broken down in the soil, which suggests that soil holds microbes able to attack almost any organic matter. A sample of soil is fed for months with living staphylococci and pneumococci as the only added food, and a microbe that thrives in it is grown pure in broth. The broth, with the microbes filtered out, is mixed with fresh cultures of the cocci.",
  "What might the filtered broth do to the cocci?",
  "kill them, a substance released by the soil microbe dissolving or killing the cocci even in tiny amounts",
  ["feed them, the filtered broth being rich in the remains of all the living cocci that the soil was fed for months",
   "leave them unharmed, the microbe working on dead cocci alone",
   "make them clump together and settle, still alive and well"],
  "René Dubos found in 1939 that a soil bacillus grown on living cocci releases a substance (tyrothricin) that kills Gram-positive cocci.",
  ["Dubos", "gramicidin", "tyrothricin", "brevis"],
  ["antibiotic from soil bacteria", "selective enrichment"])
