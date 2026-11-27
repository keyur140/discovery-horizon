# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Physics, batch 14 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

P = "physics"

q("PHY-1908-GAS-TURNS-MILKY-AT-CRITICAL-POINT", P, 1908, 1905,
  "Smoluchowski's explanation of critical opalescence: large density fluctuations near the critical point scatter light.",
  "Critical_opalescence",
  "Carbon dioxide in a sealed tube, brought very near its critical temperature and pressure, turns milky and scatters light strongly, although it is perfectly clean. Above and below that point it is clear. Near the critical point the gas is very easily squeezed.",
  "What might cause the milkiness?",
  "the density swells and thins from place to place by chance, and near that point these patches grow large and scatter the light",
  ["fine dust in the gas gathers near the critical point and scatters the light, as the motes do in a sunbeam that crosses a dark room",
   "the molecules themselves swell to many times their usual size near that point, and so scatter the light just as large bodies do",
   "warm and cool currents in the tube bend the light this way and that, as hot air above a road does"],
  "Marian Smoluchowski explained critical opalescence in 1908 as light scattering by large density fluctuations near the critical point.",
  ["Smoluchowski", "opalescence", "fluctuation"],
  ["density fluctuations", "fluctuations grow near the critical point", "light scattering by fluctuations"])

q("PHY-1915-SHARP-END-OF-THE-XRAY-SPECTRUM", P, 1915, 1912,
  "The Duane-Hunt law: the continuous X-ray spectrum ends sharply at a wavelength set by eV = h nu.",
  "Duane%E2%80%93Hunt_law",
  "The X-rays from a tube are spread over a range of wavelengths, besides the sharp lines of the target metal. The tube is run from a steady high voltage, and the X-rays are sorted by wavelength by reflection from a crystal. Light frees electrons from metals with energies set by its frequency, by Einstein's rule.",
  "What might be found at the short-wave end of the spread?",
  "a sharp end, at a wavelength whose quantum holds exactly the energy that one electron gains from the voltage",
  ["a slow and endless fading, the rays growing ever weaker toward the shorter waves however far one looks along them",
   "a sharp end at one wavelength set by the target metal, the same whatever voltage the tube is run at",
   "a sharp end at a wavelength whose quantum holds twice the energy that one electron gains from the voltage"],
  "William Duane and Franklin Hunt found in 1915 that the X-ray continuum ends sharply at the wavelength given by eV = h nu.",
  ["Duane", "Hunt", "bremsstrahlung"],
  ["short-wavelength limit", "eV equals h nu", "measure of Planck's constant"])

q("PHY-1927-NEBULA-LINES-FROM-COMMON-ATOMS", P, 1927, 1925,
  "Bowen's explanation of the 'nebulium' lines as forbidden transitions of ionised oxygen and nitrogen in very low-density gas.",
  "Nebulium",
  "Spectra of the glowing gaseous nebulae show bright green lines at wavelengths that match no line of any element measured on earth. The gas of the nebulae is extremely thin, so that an atom may go for minutes or longer between collisions. Some states of atoms are known from which a downward jump is so unlikely that, in any gas at ordinary pressure, a collision always knocks the atom out of it first.",
  "What might the green lines be?",
  "lines of common oxygen and nitrogen stripped of electrons, sent out in jumps too slow to show in laboratory gases",
  ["lines of a new light element found only in the nebulae, which still awaits discovery on earth by some chemist in some mineral",
   "lines of hydrogen moved far along the spectrum by the very great speed at which the nebulae are moving away from us",
   "lines of ordinary metals made under great pressure in the dense knots of the nebulae"],
  "Ira Bowen showed in 1927 that the nebulium lines are forbidden transitions of ionised oxygen and nitrogen in very thin gas.",
  ["Bowen", "nebulium", "forbidden line", "forbidden transition", "metastable"],
  ["forbidden transitions", "ionised oxygen and nitrogen", "very thin gas lets slow jumps happen"])

q("PHY-1936-MAGNETS-POINT-OPPOSITE-WAYS", P, 1936, 1932,
  "Néel's antiferromagnetism: below a critical temperature the atomic moments order on two interpenetrating sublattices with opposite directions.",
  "Antiferromagnetism",
  "In some salts and oxides of manganese and chromium, the magnetism falls off with heating as if neighbouring atomic magnets pushed one another to point opposite ways, much as in iron they pull one another to point alike. In iron, this pull makes all the atomic magnets line up below a certain temperature.",
  "What might such a substance do when cooled far enough?",
  "its atomic magnets settle into two interleaved sets pointing opposite ways, so that it shows hardly any magnetism of its own however cold it gets",
  ["its atomic magnets all turn to point alike, so that it becomes a strong magnet like iron once it is cold enough",
   "its atoms lose their magnetism entirely as their electrons pair off within each atom",
   "its magnetism grows without limit as it is cooled, as for any salt holding atomic magnets"],
  "Louis Néel proposed antiferromagnetism in 1936: atomic moments ordered on two interleaved sublattices pointing opposite ways.",
  ["Néel", "Neel", "antiferromagnet", "antiferromagnetism", "antiferromagnetic", "Landau"],
  ["antiferromagnetic order", "two opposed sublattices", "ordering temperature"])

q("PHY-1939-EXTRA-ELECTRON-DARKENS-THE-SUN", P, 1939, 1936,
  "Wildt's identification of the negative hydrogen ion as the main source of continuous opacity in the solar photosphere.",
  "Rupert_Wildt",
  "The continuous light of the sun's surface is absorbed by its gases far more strongly than its few free electrons and its hydrogen atoms could account for, since hydrogen atoms in their lowest state absorb only far ultraviolet light. Wave mechanics shows that a hydrogen atom can hold a second electron, though only very weakly. Metals in the sun's gas give up free electrons readily.",
  "What might cause most of the absorption of the sun's visible light?",
  "hydrogen atoms holding a second, weakly bound electron, which light of almost any colour can knock free",
  ["free electrons scattering the light as they would in any hot gas, with the atoms playing only a small part, whatever the colour of the light",
   "fine dust of carbon floating in the sun's surface layers, blackening the light as soot does a flame",
   "hydrogen atoms in their lowest state, which absorb visible light strongly once heated enough"],
  "Rupert Wildt identified the negative hydrogen ion as the main source of the sun's continuous opacity in 1939.",
  ["Wildt", "negative hydrogen", "hydride ion", "negative ion"],
  ["negative hydrogen ion opacity", "weakly bound extra electron", "solar continuous absorption"])

q("PHY-1947-ELECTRON-MAGNET-SLIGHTLY-TOO-STRONG", P, 1947, 1946,
  "Kusch and Foley's measurement of the electron's anomalous magnetic moment, about 0.1 percent above the Dirac value.",
  "Polykarp_Kusch",
  "Dirac's theory gives the electron a magnetic moment of exactly one Bohr magneton. With beams of atoms passed through magnetic fields and radio waves, the magnetic behaviour of states of gallium, indium and sodium atoms can now be compared to about one part in ten thousand. From such comparisons the electron's own magnetism can be worked out.",
  "What might the comparisons show about the electron's own magnetism?",
  "it is larger than Dirac's value by about a tenth of one percent, a small but quite sure excess",
  ["it agrees with Dirac's value to the last figure that can be measured, just as his theory demands",
   "it is about twice Dirac's value, since the electron's spin adds a second share of magnetism",
   "it is smaller than Dirac's value by about a tenth of one percent, a small but quite sure shortfall"],
  "Polykarp Kusch and Henry Foley found in 1947 that the electron's magnetic moment exceeds the Dirac value by about 0.1 percent.",
  ["Kusch", "Foley", "anomalous magnetic moment", "Schwinger", "g-2"],
  ["anomalous magnetic moment", "excess over the Dirac value", "about 0.1 percent"])

q("PHY-1950-SIGNAL-RETURNS-AFTER-SECOND-BURST", P, 1950, 1948,
  "Hahn's spin echo: after two radio-frequency pulses the dephased nuclear precession refocuses and the signal reappears.",
  "Spin_echo",
  "Hydrogen nuclei in a liquid, held in a strong magnetic field, are tipped by a short burst of radio waves and then turn about the field, giving a signal that dies away quickly because the field differs slightly from place to place, so nuclei in different parts drift out of step. Some time later, a second, equal burst is given.",
  "What might be found after the second burst?",
  "the signal comes back by itself after a further wait equal to the gap between bursts, as the nuclei fall back in line",
  ["no signal ever returns, since nuclei that have drifted out of step in an uneven field can never come back into step with one another",
   "the signal returns at once at full strength the moment the second burst ends, however long the gap between the two bursts was",
   "the signal returns only if the field is first made perfectly even everywhere, and is lost for good otherwise"],
  "Erwin Hahn discovered the spin echo in 1950.",
  ["Hahn", "spin echo", "echo"],
  ["spin echo", "refocusing of dephased nuclei", "echo at twice the pulse spacing"])

q("PHY-1956-PROTON-HAS-A-SIZE", P, 1956, 1953,
  "Hofstadter's electron-scattering measurement of the proton's charge radius (about 0.8 fm) from the fall-off below point-charge scattering.",
  "Robert_Hofstadter",
  "Electrons of very high energy, whose wavelength is smaller than an atomic nucleus, are scattered from the protons of hydrogen, and the numbers going off at each angle are counted. Theory gives exactly how many would be scattered at each angle if the proton were a point charge.",
  "What might be found?",
  "fewer at large angles than a point would give, showing the proton's charge spread over a small but definite size",
  ["exactly the numbers for a point charge at every angle, since the proton is the simplest of all particles and is made of one piece",
   "far more at large angles than a point would give, since a spread-out charge turns fast electrons aside more sharply",
   "none at all beyond a small angle, since such fast electrons pass straight through the proton"],
  "Robert Hofstadter measured the proton's finite charge radius by high-energy electron scattering in 1956.",
  ["Hofstadter", "form factor", "charge radius"],
  ["finite proton size", "fall-off below point-charge scattering", "charge distribution of the proton"])
