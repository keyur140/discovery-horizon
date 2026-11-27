# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Invention and engineering, batch 24 (v0.5, D30), with seeded option-length ranks (D33).
Draft: every item needs author audit and the modern-control screen."""
from common import q

I = "invention_engineering"


q("INV-1899-WINGS-TWISTED-TO-ROLL", I, 1899, 1896,
  "The Wright brothers' wing warping (1899 kite): twisting the wing tips in opposite senses to control roll.",
  "Wing_warping",
  "Gliders are kept level by the pilot swinging his body to shift the weight, which serves for small machines in light winds but fails in gusts, and a gliding pioneer has just been killed when his glider stalled and fell. Soaring birds may be seen to twist the tips of their wings to recover their balance. A long open cardboard box held at its ends can be twisted so that its two ends slope in opposite senses.",
  "How might a larger machine be balanced from side to side?",
  "twist the wing tips in opposite senses with cords, raising the lift on one side and lowering it on the other",
  ["hang a heavy weight on a long pendulum below the machine, which swings to the low side and so always brings the wings back level again, in every gust",
   "set the wings tilted sharply upward from the middle, in so steep a V that the machine rights itself unaided at once, however strong the gust may be",
   "make the wings much shorter and stiffer, so that a gust finds less wing to push and leaves the whole machine level"],
  "Wilbur and Orville Wright controlled roll by warping (twisting) the wings in opposite senses, first on a kite in 1899.",
  ["Wright", "wing warping", "warping"],
  ["roll control by wing twist", "differential lift on the two wings", "active control rather than inherent stability"])

q("INV-1893-ALTERNATING-SUMS-BY-ROTATING-ARROWS", I, 1893, 1890,
  "Steinmetz's symbolic (complex-number) method for alternating-current circuits: each sinusoidal quantity is a complex number, and inductors and capacitors become complex impedances.",
  "Phasor",
  "Engineers working out alternating-current circuits with coils and condensers must trace the waves of current and voltage moment by moment or solve the equations of change, which is slow and easily goes wrong. At one steady frequency every current and voltage in the circuit is a wave of the same rate, differing only in its size and its lag behind the others. A pair of numbers combined by the rules of the imaginary quantities can stand for an arrow in a plane, giving its length and its angle.",
  "How might such circuits be worked out more simply?",
  "give each wave one such number for its height and delay, so that every coil and condenser behaves like a plain resistance and the network is solved as for direct currents",
  ["replace each coil and condenser by an ordinary resistance of the same size, since at one steady frequency the lag between current and voltage always cancels out over each full wave and can be left aside",
   "work only with the largest value each wave reaches, adding these peaks as plain numbers, whatever the lags between the waves may be",
   "build a small model of each circuit and measure it, since only a model can follow waves that lag one another"],
  "Charles Proteus Steinmetz introduced the complex-number (symbolic) method for alternating-current circuits in 1893.",
  ["Steinmetz", "phasor", "complex", "impedance"],
  ["sinusoids as complex numbers", "complex impedance", "AC circuits solved like DC"])

q("INV-1894-PRISMS-FOLD-THE-GLASS", I, 1894, 1890,
  "Abbe and Zeiss's prism binoculars (1894): Porro prisms erect the image and fold the light path, and objectives spaced wider than the eyes enhance stereoscopic depth.",
  "Binoculars",
  "Field glasses of the usual kind use a weak negative eyepiece that gives an upright image but a narrow field and low power, and a stronger telescope with a positive eyepiece needs either extra lenses to turn the upside-down image upright or a long tube. Two right-angled glass prisms can reflect light wholly inside themselves, turning an image over and reversing it, while sending the light back and forth along a short path. Rounded objects seen through glasses look flat, because the two eyes are only a few inches apart.",
  "How might a short, powerful field glass with a wide view be built?",
  "fold the light path through prisms that set the image upright, with the big lenses spaced wider than the eyes",
  ["use the stronger positive eyepiece with the image left upside down, since the eye and brain soon learn to set it the right way up again after a short time of use",
   "make the tube of light metal and very long, since only a long tube can give high power, and carry it on a stand, as sailors carry a spyglass",
   "grind the weak negative eyepiece much stronger, since its narrow field and low power come only from its being made too weak"],
  "Ernst Abbe and the Zeiss works produced prism binoculars in 1894, with erecting prisms and widely spaced objectives.",
  ["Abbe", "Zeiss", "Porro", "prism binoculars"],
  ["erecting prisms fold the light path", "positive eyepiece with wide field", "wider objective spacing enhances depth"])

q("INV-1897-PETROL-ON-TOP-BATTERY-BELOW", I, 1897, 1893,
  "Holland's submarine Holland VI: a petrol engine for surface running and for charging batteries, and an electric motor for running submerged.",
  "USS_Holland_(SS-1)",
  "Boats that travel under water have been driven by hand cranks, which are weak, or by steam, which leaves the boat hot and slow to dive, since a fire needs air. Storage batteries can drive an electric motor with no air and no fumes, but they run down within hours and must be charged by a dynamo. Small petrol engines are now light and strong for their size, though they need air and give off fumes.",
  "How might a practical boat for under water be driven?",
  "a petrol engine for running at the surface that also turns a dynamo to charge batteries for the motor used beneath",
  ["a petrol engine for running beneath the water as well, its fumes led out through a long hose to a float on the surface, so that one engine serves throughout",
   "a large storage battery alone, charged once at the harbour before each voyage, enough to carry the boat across an ocean and back without stopping",
   "a steam engine kept hot under water by burning the oxygen stored in the batteries, which hold it locked within their plates"],
  "John Philip Holland's Holland VI (1897) used a petrol engine on the surface to run and charge batteries, and an electric motor submerged.",
  ["Holland", "Holland VI"],
  ["dual propulsion", "engine charges batteries on the surface", "electric drive submerged"])

q("INV-1891-MERCURY-BACKED-PLATE-KEEPS-COLOUR", I, 1891, 1889,
  "Lippmann's interference colour photography: a fine-grained emulsion backed by a mercury mirror records standing waves as silver layers that reflect the original colours.",
  "Gabriel_Lippmann",
  "Photographic plates record only light and shade, and no way is known to fix the colours of a scene directly. Light falling on a mirror and reflected back on itself forms standing waves, with dark and bright layers spaced half a wavelength apart, closer for blue than for red. A very fine-grained, clear sensitive film can be laid on glass and backed with a pool of mercury.",
  "What might such a plate record when exposed to a coloured scene and developed?",
  "thin layers of silver spaced by each colour's waves, which reflect the same colour back when the plate is viewed",
  ["a uniform grey picture like any other plate, since the layers of light within the film are far too fine for silver grains to follow, so the colour is lost",
   "the colours of the scene reversed, red parts showing as green and blue as yellow, since the mercury gives back the opposite of each colour it receives",
   "the colours directly as coloured stains, the mercury dissolving into the film and dyeing it the hue of the light at each spot"],
  "Gabriel Lippmann made colour photographs by recording standing light waves in a mercury-backed emulsion in 1891.",
  ["Lippmann", "interference colour photography"],
  ["standing waves recorded in the emulsion", "colour by interference", "mercury mirror backing"])
