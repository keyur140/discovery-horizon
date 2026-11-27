# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Physics, batch 4 (v0.5, D30). Written to the v0.5 rules in ../AUTHORING.md:
one option true, three plainly false by today's knowledge, all definite claims.
Draft: every item needs author audit and the modern-control screen."""
from common import q

P = "physics"

# ---------------- 1899 vantage ----------------

q("PHY-1899-TWO-KINDS-OF-URANIUM-RAYS", P, 1899, 1897,
  "Rutherford's discovery that uranium radiation contains at least two kinds of rays, alpha (easily absorbed) and beta (penetrating).",
  "Alpha_particle",
  "Salts of uranium give off rays that pass through black paper and make the air conduct electricity. When thin sheets of aluminium foil are laid one on another over the salt, the first few sheets cut the effect down sharply, but after that each further sheet cuts it down only a little.",
  "What might this pattern of absorption show?",
  "the rays are of at least two different kinds, one stopped by a few thin foils and another that passes through many",
  ["the rays are of one kind only, which the first foils weaken and then strengthen again by giving off rays of their own",
   "the rays are of one kind only, and the effect falls off evenly with each foil, the first readings being simply in error",
   "the rays are not given off by the uranium at all, but by the air between the foils, which the salt makes glow"],
  "Ernest Rutherford showed in 1899 that uranium radiation contains alpha and beta rays.",
  ["alpha", "beta", "Rutherford"],
  ["two kinds of radiation", "different penetrating power", "absorption in foils"])

q("PHY-1904-THIN-LAYER-AT-THE-WALL", P, 1904, 1899,
  "Prandtl's boundary layer: viscosity matters only in a thin layer next to the surface, which can separate and form a wake.",
  "Boundary_layer",
  "The theory of a perfect fluid without friction proves that a body moving steadily through it feels no resistance at all, yet in water and air every body is resisted, and blunt bodies leave a broad wake of eddies. The friction of air and water is so very small that it seems it cannot matter except at the slowest speeds.",
  "How might the small friction of the fluid nevertheless explain the resistance?",
  "the fluid clings to the surface, so friction acts strongly in a very thin layer next to the body, and this layer can break away and form the wake",
  ["the fluid slips freely along the whole surface, and the resistance comes only from the fluid piled up and squeezed in front of the body",
   "the friction acts evenly through all the fluid around the body, and the wake is formed far behind it, where the stirred fluid at last comes to rest",
   "the resistance comes from the air or water being warmed by the body, and has nothing to do with the friction of the fluid at all"],
  "Ludwig Prandtl introduced the boundary layer in 1904.",
  ["Prandtl", "boundary layer"],
  ["boundary layer", "no-slip at the surface", "flow separation"])

q("PHY-1908-MAGNETIC-SUNSPOTS", P, 1908, 1899,
  "Hale's discovery of strong magnetic fields in sunspots from Zeeman splitting of their spectral lines.",
  "George_Ellery_Hale",
  "It was recently found that a strong magnet splits each line of a glowing gas into several lines, polarised in a particular way. Photographs of the spectrum of sunspots show many of their lines widened or doubled, while the same lines from the rest of the sun's face are single. The spots also seem to be whirling.",
  "What might cause the doubled lines of the spots?",
  "each spot is the seat of a strong magnetic field, which splits the lines as a magnet does in the laboratory",
  ["each spot is two layers of gas moving apart, one toward us and one away, which shifts each line two ways",
   "each spot holds an unknown element whose lines fall close beside those of the common elements of the sun",
   "each spot is a hole in the sun's surface, through which we see the same lines twice, from two depths"],
  "George Ellery Hale detected magnetic fields in sunspots from the Zeeman effect in 1908.",
  ["Hale", "Zeeman effect"],
  ["magnetic field in sunspots", "Zeeman splitting", "polarised split lines"])

# ---------------- 1913 vantage ----------------

q("PHY-1920-SPECTRA-SET-BY-HEAT", P, 1920, 1913,
  "Saha's ionisation equation: stellar spectral classes reflect temperature (degree of ionisation), not composition.",
  "Saha_ionization_equation",
  "The stars have been sorted by their spectra into a single sequence of classes: in some the hydrogen lines are strongest, in others the lines of metals, in others the bands of compounds. The order agrees with their colour. Atoms are now thought to have electrons in orbits, and strong heat can tear electrons from atoms.",
  "What might chiefly cause the differences between the classes?",
  "chiefly each star's surface heat, which sets how far its atoms are torn apart in stars of much the same make-up",
  ["chiefly the elements each star is made of, some stars being made mostly of hydrogen and others mostly of the metals",
   "chiefly the age of each star, the young ones having burned their metals away and kept only the hydrogen of their youth",
   "chiefly the distance of each star, since light from far stars loses its metal lines on the way through space to us"],
  "Meghnad Saha published his ionisation equation explaining stellar spectral classes in 1920.",
  ["Saha", "ionisation equation", "ionization equation"],
  ["temperature sets ionisation", "spectral class reflects temperature", "stars of similar composition"])

q("PHY-1924-BRIGHTNESS-SET-BY-MASS", P, 1924, 1919,
  "Eddington's mass-luminosity relation: a star's luminosity is set mainly by its mass, giants and dwarfs alike.",
  "Mass%E2%80%93luminosity_relation",
  "The masses of a number of double stars are known from their orbits, and their true brightness is known from their distances. Giant stars were thought to be made of rarefied gas and dwarf stars of dense matter, so that the two should follow quite different rules. A star is held up by the pressure of its gas and of its radiation against its own weight.",
  "How might the brightness of a star depend on its mass?",
  "the brightness rises steeply with the mass by one rule for giants and dwarfs alike, as theory gives for a ball of gas",
  ["the brightness is the same for every mass, and depends only on the age of the star, every star fading at one rate from youth to old age",
   "the brightness falls as the mass rises, since heavier stars are more tightly squeezed and so let less of their inner heat escape",
   "the brightness follows one rule for the giants and quite another for the dwarfs, since only the giants behave like balls of gas"],
  "Arthur Eddington derived the mass-luminosity relation in 1924.",
  ["Eddington", "mass-luminosity"],
  ["mass-luminosity relation", "luminosity rises steeply with mass", "same rule for giants and dwarfs"])

# ---------------- 1930 vantage ----------------

q("PHY-1936-PENETRATING-MIDDLE-WEIGHT", P, 1936, 1935,
  "Anderson and Neddermeyer's discovery of the muon, a charged particle of intermediate mass in cosmic rays.",
  "Muon",
  "Most of the charged particles of the cosmic rays at sea level pass through many inches of lead with little loss, while electrons of the same energy are stopped in a short distance with showers. The tracks curve in a magnetic field by about as much as electron tracks of the same energy, and do not look like proton tracks.",
  "What might these penetrating particles be?",
  "particles of a new kind, carrying the electron's charge but much heavier than an electron and much lighter than a proton",
  ["ordinary electrons, which at such high energies no longer lose energy in the way the theory of radiation says they should",
   "ordinary protons, whose tracks only look lighter in the magnetic field because the protons are moving faster than light itself",
   "uncharged particles that knock electrons loose as they go, so that the tracks seen are not their own at all"],
  "Carl Anderson and Seth Neddermeyer identified the muon in cosmic rays in 1936.",
  ["muon", "mesotron", "meson", "Anderson", "Neddermeyer"],
  ["new particle of intermediate mass", "heavier than the electron", "penetrating cosmic-ray particle"])

q("PHY-1958-RECOIL-FREE-GAMMA-RAYS", P, 1958, 1955,
  "The Mössbauer effect: nuclei bound in a crystal emit and absorb gamma rays without recoil, allowing sharp resonance.",
  "M%C3%B6ssbauer_effect",
  "A free nucleus that gives off a gamma ray recoils, so the ray carries a little less energy than the change in the nucleus, and another nucleus of the same kind cannot take it up again. Atoms in a crystal are bound to their neighbours, and at low temperatures the vibrations of the crystal can take up energy only in fixed steps.",
  "What might happen to gamma rays given off and taken up by nuclei held in a cold crystal?",
  "a part of them are given off with the single nucleus left unmoved as the whole crystal takes the push, so like nuclei can take them up sharply",
  ["all of them are given off with a larger recoil than in a free atom, since the crystal throws the nucleus back hard",
   "all of them lose their energy to the crystal at once and are held within it, since cold crystals stop every gamma ray inside them",
   "all of them are taken up by like nuclei only when the crystal is made hotter, since more heat gives the rays a wider spread of energy"],
  "Rudolf Mössbauer discovered recoil-free emission and absorption of gamma rays in 1958.",
  ["Mössbauer", "Mossbauer"],
  ["recoil-free emission", "crystal lattice takes the recoil", "sharp nuclear resonance absorption"])

q("PHY-1963-FAMILIAR-LINES-FAR-SHIFTED", P, 1963, 1960,
  "Schmidt's identification of the quasar 3C 273's emission lines as hydrogen lines redshifted by 16 percent, implying great distance and luminosity.",
  "Quasar",
  "Several strong radio sources have been matched with faint objects that look like stars. Their light varies within months, and their spectra show broad bright lines at wavelengths that match no known element. Distant galaxies are known to show their lines moved toward the red, the farther the galaxy the more.",
  "What might these objects and their lines be?",
  "the lines are familiar ones of hydrogen moved far toward the red, so the objects are distant and outshine galaxies",
  ["the lines belong to an unknown element, so the objects are nearby stars of our own galaxy made of matter unlike any known on earth",
   "the lines are made by strong magnetic fields, so the objects are nearby stars whose fields have split their lines beyond recognition",
   "the lines come from dust between us and the objects, so the objects are ordinary stars whose own lines are hidden behind the dust"],
  "Maarten Schmidt identified the redshifted hydrogen lines of the quasar 3C 273 in 1963.",
  ["quasar", "quasi-stellar", "Schmidt", "3C 273"],
  ["large redshift", "very distant object", "extremely luminous"])
