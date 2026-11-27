# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Medicine and biology, batch 18 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

M = "medicine_biology"

q("MED-1883-LIME-IN-THE-TAP-WATER", M, 1883, 1880,
  "Ringer's discovery that calcium (with potassium) in the perfusing saline is needed to keep the isolated frog heart beating (Ringer's solution).",
  "Sydney_Ringer",
  "A frog's heart, cut out and fed through its vessels with a weak solution of common salt, goes on beating for a time. In one set of trials the salt was dissolved in London tap water, and the heart beat strongly for hours. Made up again in distilled water, the same solution let the beats weaken and stop within half an hour. London tap water holds small amounts of lime and potash salts.",
  "What might the heart need in the solution?",
  "small amounts of calcium and of potassium besides the sodium chloride, since the still has taken those metals out of the water",
  ["more common salt, since distilled water dissolves less of it than tap water does, leaving the solution weaker",
   "the warmth of tap water from the pipes, distilled water being always colder and so slowing the heart",
   "the air dissolved in tap water, which distilled water lacks"],
  "Sydney Ringer showed in 1882-83 that calcium and potassium salts are needed to keep the isolated heart beating.",
  ["Ringer", "Ringer's solution"],
  ["calcium needed for heart contraction", "balanced salt solution", "ions in perfusion fluid"])

q("MED-1883-WHOLE-GLAND-REMOVED-DULLS", M, 1883, 1880,
  "Kocher's report that total thyroidectomy causes 'cachexia strumipriva' (hypothyroidism resembling cretinism), while partial removal does not.",
  "Emil_Theodor_Kocher",
  "Surgeons can now remove large goitres from the neck safely. Some patients from whom the whole thyroid was taken grow, over the following months, slow, dull and cold, with puffy skin and coarse features, like children with cretinism. Patients left with part of the gland stay well, though the operation is otherwise just the same.",
  "What might explain the change in these patients?",
  "the gland makes some substance needed by the body, and its total loss brings on a cretin-like state",
  ["injury during the operation to the nerves of the neck, which run close to the gland and govern the whole body's warmth and vigour",
   "the chloroform of the long operation, which lingers in the body and slowly dulls the brain over the months after",
   "the shock of a great operation on the neck, which in weak patients is felt for months"],
  "Theodor Kocher reported in 1883 that total thyroid removal leads to a cretin-like state.",
  ["Kocher", "cachexia strumipriva", "hypothyroidism", "myxoedema", "myxedema"],
  ["thyroid essential to health", "deficiency after total removal", "resemblance to cretinism"])

q("MED-1886-FEVER-RETURNS-WITH-EACH-BROOD", M, 1886, 1882,
  "Golgi's discovery that the fever paroxysms of tertian and quartan malaria coincide with the synchronous segmentation of a generation of parasites in the red cells.",
  "Camillo_Golgi",
  "In one kind of malaria, fits of fever come every 48 hours, and in another every 72 hours. The parasites seen within the red cells of the blood grow inside them and then break up into many small bodies, which are freed into the blood. Blood is taken from patients at many times between the fits and studied under the microscope.",
  "What might link the parasites to the fits?",
  "each fit comes as one brood of parasites, all in step, bursts its red cells together",
  ["the fits come when the patient's own body grows tired of the parasites every second or third day, the parasites growing on unchanged",
   "each fit follows a fresh infection, the patient being bitten again by gnats every second or third day",
   "the fits come when the spleen, which stores the parasites, empties itself into the blood"],
  "Camillo Golgi showed in 1885-86 that malaria fever paroxysms coincide with the segmentation of a synchronous brood of parasites.",
  ["Golgi", "Golgi cycle", "tertian", "quartan"],
  ["synchronous parasite cycle", "fever at segmentation", "periodicity of malaria"])

q("MED-1889-NICOTINE-ON-THE-NERVE-KNOT", M, 1889, 1885,
  "Langley and Dickinson's nicotine method: painting a sympathetic ganglion with nicotine blocks transmission from preganglionic fibres but not stimulation of postganglionic fibres, locating the synapse in the ganglion.",
  "John_Newport_Langley",
  "Nerves to the glands and blood vessels pass from the spinal cord through small knots of nerve cells on their way. It is not known whether the fibres from the cord run straight through such a knot or end there on its cells. Stimulating the nerve before the knot makes the pupil widen and the vessels of the ear narrow. A weak solution of nicotine is painted on the knot.",
  "What might stimulating the nerves then show?",
  "the first nerve fails while fibres leaving the cells still act, so the incoming fibres stop there and hand on their message",
  ["the nerve before the knot works as before, since nicotine acts on the endings in the eye and ear and spares the knot",
   "neither nerve has any effect, since nicotine kills every nerve fibre that it touches",
   "the nerve before the knot works more strongly, nicotine being a stimulant"],
  "John Langley and William Dickinson showed in 1889 that nicotine blocks transmission in sympathetic ganglia.",
  ["Langley", "Dickinson", "ganglion", "synapse", "preganglionic"],
  ["relay in the ganglion", "nicotine block", "preganglionic and postganglionic fibres"])

q("MED-1913-BLOOD-WASHED-OUTSIDE-THE-BODY", M, 1913, 1910,
  "Abel, Rowntree and Turner's vividiffusion apparatus: blood led through collodion tubes in saline, with hirudin as anticoagulant, and returned to the animal (the first artificial kidney).",
  "John_Jacob_Abel",
  "Substances dissolved in the blood pass through thin membranes of collodion into salt solution, while the cells and proteins of the blood stay behind. Extract of the leech keeps blood from clotting. In poisoning and in failure of the kidneys, harmful substances build up in the blood.",
  "How might such substances be taken from the blood of a living animal?",
  "run it out through thin tubes of that membrane in a bath of saline and back into a vein, with the anticlotting extract added",
  ["draw off its blood and let it stand until the harmful substances settle to the bottom, then give the clear blood back to it",
   "shake its blood with ether, which takes up every dissolved poison and leaves the blood unharmed",
   "pass its blood through a fine sieve of metal gauze to hold back the poisons"],
  "John Abel, Leonard Rowntree and Benjamin Turner described vividiffusion, the first artificial kidney, in 1913.",
  ["Abel", "Rowntree", "vividiffusion", "dialysis", "artificial kidney"],
  ["dialysis across a membrane", "extracorporeal circulation", "anticoagulation"])

q("MED-1919-HIDDEN-VESSELS-OPEN-IN-WORK", M, 1919, 1916,
  "Krogh's finding that most muscle capillaries are closed at rest and open in large numbers during activity.",
  "August_Krogh",
  "Muscle takes up many times more oxygen when it works than when it rests. Oxygen reaches it from the blood in its finest vessels, by diffusion over short distances. Ink is injected into the blood of frogs and guinea pigs, and the filled finest vessels are counted under the microscope in thin pieces of resting muscle and of muscle that had been made to work.",
  "What might the counts show?",
  "several times as many of them open in muscle at work as in muscle at rest",
  ["the same number in both, since every fine vessel in a muscle stays open at all times and the blood merely runs faster through them in work",
   "fewer fine vessels open in the working muscle, its swelling fibres pressing them shut",
   "the same number in both, with the vessels themselves swollen far wider in the working muscle"],
  "August Krogh showed in 1919 that capillaries in resting muscle are mostly closed and open in large numbers in work.",
  ["Krogh", "capillary recruitment", "capillaries"],
  ["capillary recruitment", "closed capillaries at rest", "oxygen supply matched to demand"])
