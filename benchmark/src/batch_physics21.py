# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Physics, batch 21 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

P = "physics"


q("PHY-1950-LIGHT-SORTS-THE-ATOMS-INTO-ONE-STATE", P, 1950, 1948,
  "Kastler's optical pumping: circularly polarised resonance light transfers angular momentum to atoms and accumulates them in one magnetic sublevel, creating large population differences that make radio-frequency resonances easy to detect.",
  "Optical_pumping",
  "In a vapour of atoms held in a weak magnetic field, the lowest energy level is split into a few closely spaced sublevels, which in a warm vapour are almost equally filled, so that radio waves tuned to the gaps between them are hardly absorbed at all. Light that is circularly polarised carries a fixed twist, and an atom that absorbs it must change its sublevel in one direction only, before falling back to any sublevel at random.",
  "What might steady shining of such light on the vapour do?",
  "pile the atoms up in the end sublevel of the row, leaving the sublevels very unequally filled, an order the tuned radio waves can then undo",
  ["heat the vapour evenly, the twist of the light being spread at random among the atoms by their collisions, so that the sublevels stay almost equally filled as before",
   "drive every atom up into the highest energy level of all and hold it there, since an atom that has once absorbed twisted light stays up there for good",
   "turn the twist of the light the other way, the vapour acting as a mirror for it"],
  "Alfred Kastler proposed optical pumping in 1950: polarised light concentrates atoms in one sublevel.",
  ["Kastler", "optical pumping", "Brossel"],
  ["optical pumping", "transfer of angular momentum from light", "population imbalance among sublevels"])

q("PHY-1952-NEW-PARTICLES-MADE-IN-PAIRS", P, 1952, 1950,
  "Pais's associated production: the new V particles are produced in pairs by the strong interaction but decay singly by the weak interaction, explaining copious production with long lifetimes.",
  "Strangeness",
  "New heavy unstable particles, seen as forked tracks in cloud chambers, are produced in large numbers when fast particles strike nuclei, which shows a strong force at work in making them. Yet each lives about a ten-thousand-millionth of a second, some ten million million times longer than a particle made by so strong a force would be expected to last.",
  "What might resolve the puzzle?",
  "the strong force makes them only two different kinds at a time, while each decays alone by a far weaker force",
  ["they are made by the strong force and decay by it too, but are kept from decaying for a while by the high speed at which they move, which slows their inner clocks greatly",
   "the forked tracks are only mesons scattered sharply by nuclei of the gas in the chamber, and they make up the whole of the effect",
   "each is a tight pair of a proton and a meson, bound together so firmly that the pair can break up only very slowly"],
  "Abraham Pais proposed associated production in 1952: the new particles are made in pairs by the strong force and decay singly by the weak force.",
  ["Pais", "associated production", "strangeness", "kaon", "hyperon", "Gell-Mann", "Nishijima"],
  ["associated production", "strong production, weak decay", "a conserved quantity forbids single production"])

q("PHY-1949-PARTICLES-SPED-BY-MOVING-CLOUDS", P, 1949, 1947,
  "Fermi's mechanism for cosmic-ray acceleration: charged particles gain energy statistically by repeated reflection from moving interstellar magnetic clouds, giving a power-law spectrum.",
  "Fermi_acceleration",
  "The cosmic rays arriving at the earth are chiefly protons, some of them with energies far beyond any that a nuclear process could give, and their numbers fall off steadily with energy. Space between the stars is thought to hold wandering clouds of thin gas carrying magnetic fields, moving at random at some kilometres a second. A charged particle meeting a moving magnetic field is turned back, as a ball is by a moving bat.",
  "How might such energies be reached?",
  "the particles are bounced to and fro among the moving clouds, gaining a little more energy on average at each meeting, over very long times",
  ["the particles are flung out at full energy all at once by the explosions of stars, and they lose energy steadily, a little with every cloud they meet on their way to the earth",
   "the particles fall freely toward the earth from far away, gaining their energy from its pull alone",
   "the particles take their energy from starlight, which pushes on them more and more over the ages"],
  "Enrico Fermi proposed in 1949 that cosmic rays gain energy by repeated reflection from moving magnetic clouds.",
  ["Fermi", "Fermi acceleration"],
  ["stochastic acceleration", "reflection from moving magnetic fields", "power-law energy spectrum"])

q("PHY-1946-TUNED-CIRCUIT-HASTENS-EMISSION", P, 1946, 1945,
  "Purcell's prediction that the spontaneous emission rate of a system is enhanced when it is coupled to a small resonant circuit or cavity (the Purcell effect).",
  "Purcell_effect",
  "An atomic nucleus whose spin can flip in a magnetic field gives off radio waves of its own accord only very rarely, the expected waiting time in free space being many millions of years, since radiation at such long wavelengths is so feeble. A sample holding such nuclei is placed inside a small tuned circuit, resonant at the flipping frequency and far smaller than the wavelength of the radio waves.",
  "What might the circuit do to the rate at which the nuclei radiate of their own accord?",
  "raise it greatly, by a factor that grows with the sharpness of the tuning and the smallness of the circuit",
  ["leave it exactly as in free space, since the rate at which a nucleus radiates of its own accord is a fixed property of the nucleus alone, whatever surrounds it",
   "stop the radiation altogether, since the metal of the circuit absorbs every wave the nuclei give off, before it can leave the sample",
   "lower it slightly, since the circuit draws energy from the magnetic field that flips the spins and so steadies them"],
  "Edward Purcell predicted in 1946 that coupling to a resonant circuit greatly enhances spontaneous emission.",
  ["Purcell", "Purcell effect", "Purcell factor"],
  ["spontaneous emission depends on environment", "enhancement by a resonator", "density of modes"])

q("PHY-1958-DISORDER-HOLDS-THE-WAVE-IN-PLACE", P, 1958, 1955,
  "Anderson localization: in a lattice with sufficiently strong random disorder, a wave (electron or spin excitation) does not diffuse but stays localised.",
  "Anderson_localization",
  "In a perfect crystal the wave of an electron, or of a flipped spin, spreads freely from site to site, and a little disorder in the energies of the sites is thought only to scatter it, turning its spread into a slow random drift. Experiments on spins in doped silicon show the flipped spins staying put far longer than such a drift allows. A model is set up in which the wave can hop between neighbouring sites whose energies are scattered at random over a range.",
  "What might the model show when the range of site energies is large compared with the hopping?",
  "the wave stays held near where it began, its spread ceasing altogether, so it is trapped by the disorder alone",
  ["the wave still spreads through the whole crystal by a slow random drift, however great the disorder, since a wave scattered at random always wanders off in the end",
   "the wave spreads faster than in the perfect crystal, helped along by the disorder",
   "the wave splits into two waves running in opposite directions forever"],
  "Philip Anderson showed in 1958 that strong disorder stops diffusion and localises waves.",
  ["Anderson", "Anderson localization", "localization", "localisation"],
  ["absence of diffusion", "localisation by disorder", "trapped wavefunctions"])

q("PHY-1944-EXACT-SOLUTION-SHARP-CHANGE", P, 1944, 1941,
  "Onsager's exact solution of the two-dimensional Ising model: a true phase transition at a definite critical temperature, with a logarithmically divergent specific heat.",
  "Ising_model",
  "A flat square grid of tiny magnets, each pointing only up or down and tending to line up with its four neighbours, has long served as a toy model of iron. In a single row of such magnets there is no sudden change at any temperature, and some doubt whether the model's rules can give a sharp change at all, since every sum over a finite grid varies smoothly with temperature. A way has been found to work out the flat grid exactly, for a grid without end.",
  "What might the exact working show?",
  "a sharp change at one definite temperature, below which the grid holds a lasting alignment, with the specific heat there rising beyond all bounds",
  ["a smooth change over a broad range of warmth, just as in a single row, the grid merely growing gradually less aligned",
   "a sudden change at the temperature where all the magnets turn to point sideways, half-way between up and down",
   "a sharp change at a temperature that depends on the size of each tiny magnet alone, the grid's form being of little account"],
  "Lars Onsager solved the two-dimensional Ising model exactly in 1944, showing a sharp phase transition with a divergent specific heat.",
  ["Onsager", "Ising"],
  ["exact phase transition", "critical temperature", "divergent specific heat"])
