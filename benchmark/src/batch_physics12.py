# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Physics, batch 12 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

P = "physics"

q("PHY-1916-POWDER-GIVES-SHARP-RINGS", P, 1916, 1913,
  "Debye and Scherrer's powder method: X-rays through a fine crystalline powder give sharp diffraction rings.",
  "Powder_diffraction",
  "A narrow beam of X-rays passed through a single crystal gives a pattern of sharp spots, each from a set of planes of atoms that meets the beam at just the right angle. Many substances can be had only as a fine powder of tiny crystals turned every which way.",
  "What might a narrow beam through such a powder give on a photographic film?",
  "sharp rings around the beam, each from those tiny crystals that happen to meet the beam at just the right angle for one set of planes",
  ["an even, patternless haze, since crystals turned every which way blur their many reflections together into one smooth glow over the film",
   "the same pattern of sharp spots as from one large crystal, only fainter, since every one of the tiny crystals gives the same spots on the film",
   "a single bright spot where the beam goes straight through, since such tiny crystals are too small to turn X-rays aside"],
  "Peter Debye and Paul Scherrer showed in 1916 that X-rays through a crystalline powder give sharp diffraction rings.",
  ["Debye", "Scherrer", "powder diffraction"],
  ["diffraction rings from a powder", "randomly turned crystallites", "some grains meet the reflecting angle"])

q("PHY-1921-SLOW-ELECTRONS-PASS-ARGON", P, 1921, 1919,
  "The Ramsauer(-Townsend) effect: very slow electrons pass through argon almost unscattered.",
  "Ramsauer%E2%80%93Townsend_effect",
  "Electrons shot through a gas are scattered by its atoms, and for fast electrons the atoms behave as if they had about the size found from the kinetic theory of gases. Little has been measured for very slow electrons, of a volt or less. Atoms of the inert gases hold their electrons in closed and very stable groups.",
  "What might be found for very slow electrons passing through argon?",
  "the atoms scatter them less and less as they slow, until near one volt the argon is almost as clear to them as empty space",
  ["the atoms scatter them more and more as they slow, since a slow electron lingers near each atom and so is always caught or turned aside by it",
   "the atoms scatter them just as they scatter fast ones, since the size of an atom is the same whatever the electron's speed",
   "every slow electron is held fast by the first argon atom it meets, so that they cannot pass even a thin layer of the gas"],
  "Carl Ramsauer found in 1921 that very slow electrons pass through argon almost unscattered (the Ramsauer-Townsend effect).",
  ["Ramsauer", "Townsend"],
  ["scattering minimum at low energy", "gas nearly transparent to slow electrons", "wave behaviour of electrons"])

q("PHY-1940-ELECTRONS-WHIRLED-BY-RISING-FIELD", P, 1940, 1937,
  "Kerst's betatron: electrons circling in a magnet whose field rises are both accelerated by the changing flux and held on a fixed orbit.",
  "Betatron",
  "A changing magnetic field drives a current round a closed loop of wire, as in a transformer. A charged particle moving across a magnetic field runs in a circle. Electrons are too light to be sped up well in the circling machines that use a voltage swung to and fro across a gap, since they soon near the speed of light and fall out of step.",
  "How might electrons be brought to very high energy?",
  "let them circle in a ring inside a magnet whose field is steadily raised, its growth both pushing them round and holding them on one circle",
  ["let them circle in a steady magnetic field of very great strength, which by itself goes on pushing them faster on every single turn that they make",
   "let them fall through a long straight tube in a strong steady field, which speeds them as gravity speeds a falling stone",
   "let them circle in a ring of iron wire, through which a current carries them along like water through a pipe"],
  "Donald Kerst built the first working betatron in 1940, accelerating electrons by a changing magnetic flux.",
  ["Kerst", "betatron", "Wideröe", "induction accelerator"],
  ["induction acceleration", "changing magnetic flux", "electrons held on a fixed orbit"])

q("PHY-1942-WAVES-ALONG-MAGNETIC-LINES", P, 1942, 1940,
  "Alfvén's magnetohydrodynamic waves: in a conducting fluid the magnetic lines behave like loaded strings and carry transverse waves.",
  "Alfv%C3%A9n_wave",
  "The gas of the sun is so hot that it conducts electricity very well, and the sun has magnetic fields, as sunspots show. A conductor moving across magnetic lines has currents driven in it, and the field pushes back on these currents. Stretched strings carry waves along them.",
  "What might follow for a body of such gas threaded by magnetic lines?",
  "the lines act like stretched strings loaded with the gas, so waves can run along them at a speed set by the field and the density",
  ["the field must leak out of the gas within a few moments, since a magnetic field can never stay for long inside any matter that conducts and moves",
   "the gas moves freely across the lines quite unhindered, since a magnetic field acts only on single charges and leaves a body of gas alone",
   "the gas is drawn in along the lines to the sunspots and held fast there, since a magnetic field draws any hot conducting gas toward itself"],
  "Hannes Alfvén predicted in 1942 that magnetised conducting fluids carry waves along the field lines (Alfvén waves).",
  ["Alfvén", "Alfven", "magnetohydrodynamic", "frozen-in"],
  ["magnetohydrodynamic waves", "field lines as tensioned strings", "magnetic field tied to conducting fluid"])

q("PHY-1944-STRAYING-PARTICLES-SELF-CORRECT", P, 1944, 1940,
  "Veksler's (and McMillan's) phase stability: particles out of step are pulled back, so the accelerating frequency can be slowly changed (synchrocyclotron, synchrotron).",
  "Vladimir_Veksler",
  "In the circling machine, charged particles gain energy each time they cross a gap where the voltage swings to and fro. As they near the speed of light they grow heavier, take longer for each turn, and fall out of step with the swing. Particles never arrive at the gap all at the same moment.",
  "What might happen if the swing of the voltage is slowed gradually as the particles gain energy?",
  "those that drift out of step are pulled back, since one that gains too much grows heavy and lags and then gains less, so all stay in step",
  ["the particles scatter at once over every part of the swing, since any slowing of it breaks the step of all of them and so ends their gain at once",
   "the particles stop growing heavier, since mass rises with speed only while the voltage swings at its first steady rate",
   "only the one particle exactly in step is kept, so the beam shrinks to a few particles, far too weak to be of any use"],
  "Vladimir Veksler (1944) and Edwin McMillan (1945) discovered phase stability, which allows frequency-modulated and synchrotron accelerators.",
  ["Veksler", "McMillan", "synchrotron", "synchrocyclotron", "phase stability"],
  ["phase stability", "self-correcting bunching", "frequency-modulated accelerating voltage"])

q("PHY-1956-PHOTONS-ARRIVE-TOGETHER", P, 1956, 1952,
  "The Hanbury Brown and Twiss effect: intensity fluctuations of light at two separated detectors are correlated (photon bunching), allowing stellar sizes to be measured.",
  "Hanbury_Brown_and_Twiss_effect",
  "Radio astronomers have measured the size of radio sources by recording the rise and fall of the signal strength at two separate aerials and comparing them, with no need to join the waves themselves. Now the light of a star, or of a lamp, is made to fall on two photocells some distance apart, and the tiny ripples in the current of each are compared.",
  "What might the comparison of the two cells show?",
  "the ripples of the two cells rise and fall together a little more often than by chance, more so the closer the cells, so the star's size can be found",
  ["the ripples of the two cells rise and fall unrelated at any spacing, since each grain of light, as it arrives, is caught by one cell or the other",
   "the ripples always match exactly at any spacing, since both cells see light from the same star at the same instant",
   "the ripples rise and fall in opposite senses, since a grain of light caught by one cell is lost to the other"],
  "Robert Hanbury Brown and Richard Twiss showed in 1956 that intensity fluctuations of light at two detectors are correlated (photon bunching).",
  ["Hanbury", "Twiss", "photon bunching", "intensity interferometer"],
  ["intensity correlation", "photon bunching", "intensity interferometry"])

q("PHY-1949-STARLIGHT-ALIGNED-BY-DUST", P, 1949, 1946,
  "Hiltner and Hall's discovery of interstellar polarisation: starlight is polarised by elongated, aligned dust grains between the stars.",
  "Polarization_in_astronomy",
  "Light from distant stars is dimmed and reddened by dust in the space between them, the more so the farther the star. An observer seeking a slight polarisation expected from certain hot stars finds instead that many distant stars show polarisation of a few parts in a hundred, its direction much the same over large patches of sky and roughly along the Milky Way. The most reddened stars show the most.",
  "What might cause the polarisation?",
  "the dust between the stars, its grains long rather than round and lined up over large regions, dims light vibrating one way more than the other",
  ["the earth's own air polarises the light of distant stars, which are seen low in the sky and so through much more of the air",
   "each star sends out polarised light from its own surface, the farthest stars being the youngest and so the most polarised",
   "free electrons in hot gas between the distant stars, scattering their light, polarise it over large patches of sky, as the blue sky does"],
  "William Hiltner and John Hall discovered in 1949 that starlight is polarised by aligned interstellar dust grains.",
  ["Hiltner", "Hall", "interstellar polarization", "interstellar polarisation", "Davis-Greenstein"],
  ["interstellar polarisation", "aligned elongated dust grains", "correlation with reddening"])
