# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: CC-BY-4.0
"""Invention and engineering, batch 14 (v0.5, D30), with seeded option-length ranks (D33).
Draft: every item needs author audit and the modern-control screen."""
from common import q

I = "invention_engineering"

q("INV-1882-BALANCED-ARMS-ACROSS-THE-FIRTH", I, 1882, 1880,
  "Fowler and Baker's balanced-cantilever steel design for the Forth Bridge, adopted in 1882.",
  "Forth_Bridge",
  "A railway bridge must cross a firth about a mile wide and two hundred feet deep, high enough for tall-masted ships to pass. A suspension bridge planned for the crossing was abandoned after a high girder bridge nearby blew down in a gale with a train on it. Steel can now be made cheaply in large amounts.",
  "What form of bridge might carry heavy trains safely across?",
  "great steel arms built out each way from three towers on piers, balancing one another, joined by short spans hung between their tips",
  ["a single suspension span hung from chains across the whole firth, made so light that the wind passes through it freely and leaves it unharmed",
   "a great timber arch springing from shore to shore in one span, since well-seasoned timber, kept dry, stands the wind far better than any metal can",
   "a long row of brick arches on piers, since a bridge of brick is far too heavy for any wind to move"],
  "John Fowler and Benjamin Baker's balanced-cantilever design for the Forth Bridge was adopted in 1882.",
  ["Forth Bridge", "Fowler", "Baker", "cantilever"],
  ["balanced cantilever", "steel construction", "wind-resistant long-span bridge"])

q("INV-1906-WINGS-BENEATH-THE-HULL", I, 1906, 1900,
  "Forlanini's hydrofoil boat: underwater wings lift the hull clear of the water at speed.",
  "Hydrofoil",
  "A fast boat is slowed chiefly by the drag of the water on its hull, which rises steeply with speed. A wing moving through a fluid gives a lift that grows with the square of the speed, and water is some eight hundred times denser than air.",
  "How might a boat be made to go much faster on the same engine?",
  "fit small wings beneath the hull, which at speed lift the hull clear of the water so that only the wings stay in it",
  ["make the hull much heavier and longer, since a hull that sits deeper in the water cuts through it with less drag at every speed",
   "drive the boat with a screw far larger than the hull, since the drag of the water on a hull stays just the same at every speed",
   "coat the hull with oil, so the water slides off it and its drag vanishes entirely"],
  "Enrico Forlanini tested his hydrofoil boat on Lake Maggiore in 1906.",
  ["hydrofoil", "Forlanini"],
  ["underwater lifting wings", "hull lifted clear of the water", "reduced drag at speed"])

q("INV-1910-WATER-SWINGS-AGAINST-THE-ROLL", I, 1910, 1905,
  "Frahm's anti-rolling tanks: U-shaped side tanks in which water flows across out of phase with the roll and damps it.",
  "Anti-roll_tanks",
  "Ships roll heavily when the waves come at the same rate as the ship's own swing from side to side. Heavy weights carried low and keels along the bilges help only a little. Water in a vessel can be made to swing from side to side at a chosen rate, set by the shape of the vessel.",
  "How might the rolling be lessened?",
  "fit tanks on each side joined at the bottom, so water flows across and lags behind the roll, its weight working against each motion",
  ["carry loose sand in the hold, which slides across to the low side each time she rolls, and so holds her down there until the waves have passed by",
   "make the hull narrower and rounder in the bottom, since a narrow round hull gives the waves less to push against and so rolls far less in a heavy sea",
   "fill the double bottom with air, so that she floats higher and rolls less"],
  "Hermann Frahm introduced anti-rolling tanks for ships in 1910.",
  ["Frahm", "anti-roll", "anti-rolling"],
  ["anti-roll tanks", "water lagging the roll", "damping ship motion"])
