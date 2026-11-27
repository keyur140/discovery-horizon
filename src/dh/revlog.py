# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Validators for benchmark/revision_log.csv and benchmark/audit_log.csv under audit rule v1
(benchmark/AUDIT_RULE_v1.md)."""
import csv
import re

RULE_VERSION = "v1"
# Fixed tie-break order: the primary code is the first of these that applies.
CODES = ["factual_error", "near_giveaway", "ambiguous_wording", "era_echo", "length_style"]
COLUMNS = ["id", "action", "primary_code", "secondary_codes", "note", "evidence", "rule_version", "date"]
ACTIONS = {"repair", "drop", "drop_duplicate"}
# drop_duplicate: a set-level drop (two items test the same discovery, so they are not
# independent and one could leak the other's answer across the split). It carries no reason
# code, since the dropped item has no flaw of its own; evidence names the item kept.
_DUP_RE = re.compile(r"duplicate of ([A-Z]{3}-\d{4}-[A-Z0-9-]+)")


AUDIT_COLUMNS = ["id", "reason", "decision", "primary_code", "secondary_codes", "notes", "rule_version"]
# auto_approve (author's decision D41, 27 Nov 2026): the item is covered by the author's
# approval of the whole set on the basis of the automated checks and the modern-control
# screen, and was NOT read item by item. It carries no code and its note must cite D41.
DECISIONS = {"approve", "edit", "reject", "auto_approve"}


def _check_codes(r):
    """Primary/secondary code rules shared by both logs."""
    errs = []
    p = r.get("primary_code", "")
    if p not in CODES:
        errs.append(f"unknown primary_code {p!r}")
    sec = [s.strip() for s in (r.get("secondary_codes") or "").split(";") if s.strip()]
    bad = [s for s in sec if s not in CODES]
    if bad:
        errs.append(f"unknown secondary codes {bad}")
    if p in sec:
        errs.append("primary_code repeated among secondary_codes")
    if len(set(sec)) != len(sec):
        errs.append("duplicate secondary codes")
    if p in CODES and not bad:
        first = min([p] + sec, key=CODES.index)
        if first != p:
            errs.append(f"tie-break: primary must be {first!r}, the first applicable code in the fixed order")
    return errs


def check_row(r):
    errs = []
    if r.get("action") not in ACTIONS:
        errs.append(f"action must be one of {sorted(ACTIONS)}")
    if r.get("action") == "drop_duplicate":
        if r.get("primary_code") or r.get("secondary_codes"):
            errs.append("drop_duplicate carries no reason codes")
        if not _DUP_RE.fullmatch(r.get("evidence") or ""):
            errs.append("drop_duplicate evidence must read 'duplicate of <kept id>'")
    else:
        errs += _check_codes(r)
    if not (r.get("note") or "").strip():
        errs.append("note is empty")
    if r.get("rule_version") != RULE_VERSION:
        errs.append(f"rule_version must be {RULE_VERSION}")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", r.get("date") or ""):
        errs.append("date must be YYYY-MM-DD")
    return errs


def check_log(path, item_ids=None):
    """Returns {row label: [errors]}; empty dict means the log is valid."""
    out = {}
    with open(path, newline="", encoding="utf-8") as f:
        rd = csv.DictReader(f)
        if rd.fieldnames != COLUMNS:
            return {"header": [f"columns must be exactly {COLUMNS}"]}
        rows = list(rd)
    # An item may be repaired in one screening round and dropped in a later one; a repair row
    # is then history, and the item's final state is the drop.
    dropped = {r["id"] for r in rows if r["action"] in ("drop", "drop_duplicate")}
    seen = set()
    for n, r in enumerate(rows, start=2):
        errs = check_row(r)
        key = (r["id"], r["action"], r["evidence"])
        if key in seen:
            errs.append("duplicate row for this id, action and evidence")
        seen.add(key)
        if item_ids is not None:
            present = r["id"] in item_ids
            if r["action"] == "repair" and not present and r["id"] not in dropped:
                errs.append("repaired id is not in items.jsonl")
            if r["action"] in ("drop", "drop_duplicate") and present:
                errs.append("dropped id is still in items.jsonl")
            m = _DUP_RE.fullmatch(r.get("evidence") or "")
            if r["action"] == "drop_duplicate" and m and m.group(1) not in item_ids:
                errs.append("the kept duplicate is not in items.jsonl")
        if errs:
            out[f"line {n} {r['id']}"] = errs
    return out


def check_audit_log(path, item_ids=None):
    """Audit sheet: approve needs no code; edit and reject need codes under rule v1 and a
    note. Returns (problems {row label: [errors]}, counts by decision, "" = not yet audited)."""
    out, counts = {}, {}
    with open(path, newline="", encoding="utf-8") as f:
        rd = csv.DictReader(f)
        if rd.fieldnames != AUDIT_COLUMNS:
            return {"header": [f"columns must be exactly {AUDIT_COLUMNS}"]}, counts
        rows = list(rd)
    seen = set()
    for n, r in enumerate(rows, start=2):
        errs, d = [], (r.get("decision") or "").strip()
        counts[d] = counts.get(d, 0) + 1
        if r["id"] in seen:
            errs.append("duplicate id")
        seen.add(r["id"])
        if item_ids is not None and r["id"] not in item_ids:
            errs.append("id is not in items.jsonl")
        if d and d not in DECISIONS:
            errs.append(f"decision must be empty or one of {sorted(DECISIONS)}")
        elif d in ("edit", "reject"):
            errs += _check_codes(r)
            if not (r.get("notes") or "").strip():
                errs.append("notes are empty")
            if r.get("rule_version") != RULE_VERSION:
                errs.append(f"rule_version must be {RULE_VERSION}")
        elif r.get("primary_code") or r.get("secondary_codes"):
            errs.append("codes are given only for edit or reject")
        if d == "auto_approve" and "D41" not in (r.get("notes") or ""):
            errs.append("auto_approve needs a note that cites D41")
        if errs:
            out[f"line {n} {r['id']}"] = errs
    return out, counts
