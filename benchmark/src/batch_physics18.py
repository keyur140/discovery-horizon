# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Physics, batch 18 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md, with
seeded option-length ranks (D33). Draft: every item needs author audit and the modern-control screen."""
from common import q

P = "physics"

q("PHY-1882-LINES-RULED-ON-A-CURVED-MIRROR", P, 1882, 1879,
  "Rowland's concave diffraction grating: lines ruled on a concave spherical speculum mirror both disperse and focus the spectrum, with no lenses.",
  "Henry_Augustus_Rowland",
  "Gratings of fine lines ruled on flat glass or metal spread light into spectra, but lenses or mirrors are then needed to bring the spectrum to a focus. Glass lenses absorb the far violet and focus each colour at a different place. A new ruling engine can rule very fine and regular lines over a wide surface of speculum metal, which can be ground to any curve.",
  "How might a sharp spectrum be had with no lenses at all?",
  "rule the lines on a concave mirror, which then spreads the light and focuses it at once",
  ["use a far wider flat grating, since a wider grating gives sharper lines of the spectrum at any distance from it, all by itself",
   "rule the lines twice as close on flat metal, since finer lines bring each colour to a sharp focus of their own accord",
   "set a prism of rock salt behind the grating, which brings every colour to a focus at one place"],
  "Henry Rowland introduced the concave diffraction grating in 1882.",
  ["Rowland", "concave grating", "Rowland circle"],
  ["concave grating", "dispersion and focusing together", "no lenses needed"])

q("PHY-1890-STANDING-LIGHT-WAVES-PHOTOGRAPHED", P, 1890, 1887,
  "Wiener's photograph of standing light waves: a very thin photographic film inclined to a mirror shows dark bands half a wavelength apart, the mirror surface itself being a node of the electric field.",
  "Wiener_experiment",
  "Light falling straight onto a silvered mirror is sent back on itself, and the two trains of waves should form standing waves, with places of strong and of no vibration fixed in space, too close together to be seen by eye. A photographic film far thinner than a wavelength of light is laid on glass at a very slight slant to the mirror, so that it cuts across many such places.",
  "What might the developed film show?",
  "a row of evenly spaced dark bands half a wavelength apart, one where it crosses each place of strong vibration",
  ["an even greyness all over, since the falling light and the light sent back add up to the same steady brightness at every point in space",
   "dark bands spaced a whole wavelength apart, one for each full wave of light along the beam",
   "a single dark band where the film touches the mirror, the rest of it staying clear"],
  "Otto Wiener photographed standing light waves in 1890.",
  ["Wiener", "standing light waves"],
  ["standing light waves", "nodes and antinodes", "half-wavelength spacing"])

q("PHY-1897-HEAVY-IRON-HEART-OF-EARTH", P, 1897, 1894,
  "Wiechert's model of the Earth with a dense iron core surrounded by a rocky mantle, inferred from the mean density and moment of inertia.",
  "Emil_Wiechert",
  "The mean density of the earth, found by weighing it against lead balls with a torsion balance, is about five and a half times that of water, while the rocks at its surface are less than three. The slow wobble of its axis in space shows that its mass is gathered toward the centre more than in a body of even density. Many of the stones that fall from the sky are almost pure iron.",
  "What might lie deep within the earth?",
  "a great core of iron, with a thick shell of rock round it",
  ["molten rock all through, the earth being one great drop of liquid rock with only a thin cooled crust upon it",
   "a great hollow filled with hot gas, the crust of rock about it carrying nearly all the mass",
   "a core of gold and the heaviest metals, sunk there when the earth was molten"],
  "Emil Wiechert proposed in 1896-97 that the Earth has a dense iron core within a rocky mantle.",
  ["Wiechert", "iron core"],
  ["dense metallic core", "rocky mantle", "mass concentrated toward centre"])

q("PHY-1944-SALT-ABSORBS-IN-A-MAGNET", P, 1944, 1941,
  "Zavoisky's discovery of electron paramagnetic resonance: a paramagnetic salt in a steady field absorbs radio-frequency power sharply at a field set by the frequency.",
  "Electron_paramagnetic_resonance",
  "Atoms with an unpaired electron carry a small magnet. In a steady magnetic field each such magnet may point only in certain ways, which differ in energy by an amount set by the strength of the field. Radio waves are taken up by matter when the energy of their quantum matches such a step. A salt of copper is placed in a steady field and exposed to radio waves of fixed frequency while the field is slowly raised.",
  "What might be found?",
  "the salt sharply absorbs the waves at one field alone, whose value depends on the frequency",
  ["the salt absorbs the waves evenly at every field strength, since its little magnets are turned about at random by the heat of the crystal",
   "the salt absorbs the waves more and more as the field rises, without any sharp step anywhere along the way",
   "the salt sends out radio waves of its own each time the field is changed, as a struck bell gives out sound"],
  "Yevgeny Zavoisky discovered electron paramagnetic resonance in 1944.",
  ["Zavoisky", "paramagnetic resonance", "EPR", "ESR", "electron spin resonance"],
  ["resonant absorption by electron spins", "resonance field set by frequency", "unpaired electrons"])

q("PHY-1947-LIGHT-FROM-CIRCLING-ELECTRONS", P, 1947, 1944,
  "Elder, Gurewitsch, Langmuir and Pollock's observation of synchrotron radiation: visible light emitted tangentially by relativistic electrons in a synchrotron.",
  "Synchrotron_radiation",
  "In a new machine, electrons are whirled round a circle a few feet across, held by a magnetic field, until they move at very nearly the speed of light. Theory says that a charge moving in a circle radiates, far more strongly the nearer its speed comes to that of light, and mostly forward along its path. Part of the machine's glass tube is clear.",
  "What might be seen through the clear part as the energy rises?",
  "a small spot of brilliant bluish-white light given off by the electrons along the line of their flight, growing brighter and bluer as the energy is raised",
  ["a faint red glow from the whole of the glass tube, warmed by the stray electrons that strike its walls as they circle",
   "a dim violet light only where the electrons strike the target at the end, as in a ray tube",
   "flashes of light from the gas left in the tube, struck by the beam"],
  "General Electric researchers saw synchrotron radiation from a 70 MeV synchrotron in 1947.",
  ["synchrotron radiation", "synchrotron light", "Elder", "Pollock"],
  ["radiation from accelerated relativistic charges", "forward-beamed light", "rises steeply with energy"])

q("PHY-1953-CARBON-NEEDS-A-LEVEL", P, 1953, 1950,
  "Hoyle's prediction of an excited state of carbon-12 near 7.65 MeV, resonant with beryllium-8 plus helium-4, needed for the triple-alpha process to make enough carbon.",
  "Triple-alpha_process",
  "Stars that have used up their hydrogen are thought to join helium nuclei into carbon. But two helium nuclei form a nucleus of beryllium that falls apart almost at once, and a third must strike in that brief time. Worked out with the known levels of carbon, this makes far too little carbon to account for its abundance in the universe.",
  "What might a physicist predict from this?",
  "that carbon has an excited level at just the energy of beryllium and helium together, which greatly speeds the joining",
  ["that most carbon was made in the first minutes of the universe, before any stars had formed and while the whole of it was hot",
   "that carbon is made from lithium and helium, which join far more easily and far more often inside the stars than beryllium and helium do",
   "that carbon is made when four helium nuclei strike one another at the same instant"],
  "Fred Hoyle predicted the 7.65 MeV excited state of carbon-12 in 1953, and Fowler's group soon found it.",
  ["Hoyle", "Hoyle state", "triple-alpha", "7.65"],
  ["resonant excited state", "anthropic-style prediction from abundance", "nucleosynthesis of carbon"])

q("PHY-1955-ENERGY-RETURNS-TO-FIRST-MODE", P, 1955, 1952,
  "Fermi, Pasta, Ulam and Tsingou's numerical experiment: energy in a nonlinear chain did not thermalise but returned almost entirely to the initial mode (FPU recurrence).",
  "Fermi%E2%80%93Pasta%E2%80%93Ulam%E2%80%93Tsingou_problem",
  "A chain of masses joined by springs, with a slight unevenness in the springs' pull, is studied on one of the first computing machines. Begun with all its energy in the slowest pattern of swinging, the chain is followed to see how the energy spreads to the other patterns. Statistical mechanics says it should in time be shared out evenly among them all.",
  "What might the machine show?",
  "the energy spreads to a few patterns and then flows back almost wholly into the first",
  ["the energy spreads out over all the patterns in time and stays shared evenly among them, just as statistical mechanics says it must",
   "the energy stays wholly in the first pattern, the unevenness being too slight to move any of it to others",
   "the swinging grows without limit until the numbers outrun what the machine can hold, and the run must be stopped"],
  "Fermi, Pasta, Ulam and Tsingou found in 1955 that energy in a nonlinear chain returns to its initial mode.",
  ["Fermi", "Pasta", "Ulam", "Tsingou", "FPU", "recurrence"],
  ["no thermalisation", "recurrence to initial state", "nonlinear lattice"])

q("PHY-1957-THREADS-OF-FIELD-IN-A-LATTICE", P, 1957, 1954,
  "Abrikosov's vortex lattice: in type-II superconductors the magnetic field enters as a regular lattice of flux tubes, each carrying one flux quantum.",
  "Abrikosov_vortex",
  "A superconductor drives a magnetic field out of itself, until the field is strong enough to destroy the superconductivity. Some alloys stay partly superconducting up to much stronger fields. In the theory of Ginzburg and Landau, for such materials the energy of a boundary between superconducting and normal regions is negative, and magnetic flux in a ring comes in fixed units.",
  "In what form might the field enter such an alloy?",
  "as a regular lattice of fine threads, each carrying one unit of flux",
  ["spread evenly through the whole of the alloy, so that the field inside rises smoothly and the superconductivity weakens everywhere at once",
   "in thick layers of normal metal alternating with superconducting layers, like the pages of a book",
   "only along the outer surface of the alloy, to a depth of a few atoms, leaving the inside free of field"],
  "Alexei Abrikosov predicted the vortex lattice in type-II superconductors in 1957.",
  ["Abrikosov", "vortex lattice", "type-II", "type II", "flux line"],
  ["quantised flux tubes", "vortex lattice", "type-II superconductivity"])
