# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Physics, batch 27 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

P = "physics"



q("PHY-1915-SPIRAL-NEBULAE-RUSH-AWAY", P, 1915, 1912,
  "Slipher's radial velocities of spiral nebulae: by 1915 most of the measured spirals showed large redshifts, recession at hundreds of kilometres per second, far beyond any stellar velocity.",
  "Vesto_Slipher",
  "Stars of our own system move toward or away from us at a few tens of kilometres a second, read from small shifts of the lines in their spectra. The faint white spiral nebulae give spectra much like those of stars, but so weak that until now their lines could hardly be measured. With exposures lasting many nights on one plate, the lines of a dozen spirals can now be measured.",
  "What might the shifts of their lines show?",
  "large shifts toward the red in most of them, as if they were flying away from us at hundreds of kilometres a second, far faster than any star",
  ["shifts as small as those of the stars, only a few tens of kilometres a second, the spirals sharing the motions of the stars that surround them",
   "shifts of hundreds of kilometres a second, as many toward the violet as toward the red, the spirals moving at random",
   "shifts too small to measure at all, the spirals resting as still as distant clouds of gas"],
  "Vesto Slipher found from 1912 to 1915 that most spiral nebulae have large redshifts, receding at hundreds of km/s.",
  ["Slipher", "redshift", "red-shift", "expanding universe", "Hubble", "recession velocity"],
  ["large recession velocities of spiral nebulae", "redshift of the nebulae"])

q("PHY-1918-CURRENT-ARRIVES-IN-GRAINS", P, 1918, 1917,
  "Schottky's shot effect: the current of a thermionic valve fluctuates because it is carried by discrete electrons emitted independently, and the size of the fluctuation gives the electronic charge.",
  "Shot_noise",
  "The current of a hot-wire valve is carried by electrons thrown off the hot wire, each bearing the same small charge, and each leaves the wire independently of the others, like drops in a shower of rain. When such a valve feeds a very sensitive amplifier and telephone, with the aerial taken away, a steady hiss is heard, and the hiss grows louder as the valve current is raised.",
  "What might the hiss tell the experimenter?",
  "the current comes in separate charged grains, so it flickers about its mean value by an amount from which each grain's charge can be worked out",
  ["the hot wire trembles with its heat, and its trembling sets the current trembling in step with the wire's own swaying",
   "stray waves from distant sparks reach the amplifier through its wiring, and the valve merely makes them louder",
   "the gas left in the valve glows faintly, and its tiny flashes set the current flickering"],
  "Walter Schottky showed in 1918 that the discreteness of electrons makes valve current fluctuate (shot noise), from which the electron charge can be found.",
  ["Schottky", "shot noise", "shot effect", "Schrotrauschen", "Schroteffekt"],
  ["shot noise", "discrete charge of the electron"])

q("PHY-1932-SOUND-WAVES-RULE-A-GRATING", P, 1932, 1931,
  "Diffraction of light by ultrasonic waves (Debye and Sears; Lucas and Biquard, 1932): a liquid carrying high-frequency sound acts as a phase grating with the sound wavelength as its spacing.",
  "Acousto-optics",
  "A quartz plate made to vibrate electrically sends sound waves, far too high in pitch to hear, through a tank of liquid; the waves are only a fraction of a millimetre long, so the liquid becomes a row of thin layers alternately squeezed and thinned. Squeezed liquid bends light a little more than thinned liquid does. A narrow beam of light is sent through the tank across the path of the sound.",
  "What might be seen on a screen beyond the tank?",
  "a row of spots on each side of the beam, spaced as if it had crossed a ruled grating with the wavelength of the sound for its spacing",
  ["a single spot moved sideways from its place, the whole beam bent away by the sound as by a prism",
   "the spot shaking to and fro at the pitch of the sound, too fast to follow, so that it merely looks broadened",
   "the spot dimmed evenly, the sound scattering the light out of the beam in every direction"],
  "Debye and Sears, and Lucas and Biquard, showed in 1932 that ultrasonic waves in a liquid diffract light like a grating.",
  ["Debye", "Sears", "Lucas", "Biquard", "acousto-optic", "Bragg", "Brillouin"],
  ["diffraction of light by ultrasound", "acoustic phase grating"])

q("PHY-1920-COOL-SUMMERS-GROW-THE-ICE", P, 1920, 1919,
  "Milankovitch's astronomical theory of the ice ages (1920): slow cycles of eccentricity, precession and obliquity change summer sunshine at high northern latitudes, and weak summers let ice sheets grow.",
  "Milankovitch_cycles",
  "Ice sheets have covered much of northern Europe and America several times, with warm spells between. Over tens of thousands of years the shape of the earth's path round the sun slowly changes, the season at which the earth passes nearest the sun moves round the year, and the tilt of the earth's axis rocks a little, while the total sunshine the earth receives in a year changes only by a trifle. Snow lies from year to year only where the summer fails to melt the winter's fall.",
  "What might drive the coming and going of the ice?",
  "periods when these slow changes give weak summer sunshine in high northern lands, so the winter snow outlasts the summers and builds up",
  ["periods when these slow changes make northern winters coldest, so more snow falls than the summer sunshine can melt",
   "changes in the sun's own brightness, which waxes and wanes over long ages apart from the earth's motions, the orbit's changes being far too slight to matter",
   "the slow rise and fall of the continents, high land gathering ice and then sinking under its weight until it melts"],
  "Milutin Milankovitch proposed in 1920 that ice ages follow orbital cycles that reduce summer insolation at high northern latitudes.",
  ["Milankovitch", "Milanković", "Croll", "orbital forcing", "insolation"],
  ["summer insolation at high northern latitudes", "orbital cycles"])

q("PHY-1963-STEADY-FIELD-GIVES-RAPID-PULSES", P, 1963, 1962,
  "The Gunn effect: a short bar of n-type gallium arsenide under a steady field above threshold produces microwave current oscillations, with a period set by the electrons' transit time across the bar.",
  "Gunn_diode",
  "In some crystals made of two elements, such as gallium arsenide, electrons driven by a strong electric field can be thrown into a second, more sluggish band of states, so that above a certain field the current falls as the field is raised. A short bar of such a crystal, a few hundredths of a millimetre long, is given a steady voltage that sets up a field just above that value.",
  "What might the current through the bar do?",
  "break into a train of rapid regular pulses at a rate set by the time electrons take to cross the bar, thousands of millions each second",
  ["settle to a steady value lower than before, the bar behaving merely as a poorer conductor once the field passes that value",
   "rise without limit until the bar melts, since each further rise in the field then lowers the resistance of the crystal",
   "flicker irregularly like the hiss of a valve, the electrons jumping between the two bands at random moments"],
  "J. B. Gunn found in 1963 that GaAs bars under a steady field above threshold give microwave current oscillations at the transit-time frequency.",
  ["Gunn", "Gunn effect", "Gunn diode", "transferred electron", "Ridley", "Hilsum", "Watkins"],
  ["Gunn oscillation", "negative differential resistance", "transit-time frequency"])
