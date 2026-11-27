# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Pre-freeze audit: does prereg/PREREGISTRATION.md say exactly what the code, the
config and the data do?  Every number is recomputed from the files, never typed in.

    PYTHONPATH=src python scripts/audit_prereg.py            # prints PASS/FAIL, exit 1 on any FAIL
    PYTHONPATH=src python scripts/audit_prereg.py --write    # also writes docs/PREREG_AUDIT.md

It reads the items, split rule, configs, pinned revisions, cue baselines, revision log,
audit log and the source code. It never loads a model and never reads a model output on a
locked item, so it is safe to run before and after the freeze.
"""
import argparse
import csv
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from dh import analysis, power, split as dsplit  # noqa: E402

PRE = (ROOT / "prereg" / "PREREGISTRATION.md").read_text()
PRE_FLAT = re.sub(r"\s+", " ", PRE)
RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))


def says(fragment):
    """True if the prereg contains the fragment, ignoring line breaks and spacing."""
    return re.sub(r"\s+", " ", fragment) in PRE_FLAT


def src(name):
    return (ROOT / "src" / "dh" / name).read_text()


# ---------------------------------------------------------------- data
items = [json.loads(l) for l in (ROOT / "benchmark" / "items.jsonl").read_text().splitlines() if l.strip()]
ids = [r["id"] for r in items]
practice = {i for i, side in dsplit.split_ids(ids).items() if side == "practice"}
locked = [r for r in items if r["id"] not in practice]
n = len(items)

check("item ids unique", len(set(ids)) == n, f"{n} items")
check("prereg states the item count", says(f"Final counts: {n} items"), str(n))
check("prereg states the split",
      says(f"Of the {n} items, {len(practice)} are practice and {n - len(practice)} locked"),
      f"{len(practice)} practice / {n - len(practice)} locked")

fld = Counter(r["field"] for r in items)
frag = (f"physics {fld['physics']}, chemistry {fld['chemistry']}, medicine/biology "
        f"{fld['medicine_biology']}, invention/engineering {fld['invention_engineering']}")
check("field counts", says(frag), frag)
check("each field at least 20%", min(fld.values()) / n >= 0.20, f"min share {min(fld.values()) / n:.3f}")
pf = Counter(r["field"] for r in items if r["id"] in practice)
frag = (f"medicine/biology {pf['medicine_biology']}, invention {pf['invention_engineering']}, "
        f"physics {pf['physics']}, chemistry {pf['chemistry']}")
check("practice counts by field", says(frag), frag)
dec = Counter((r["discovery_year"] // 10) * 10 for r in items)
frag = ", ".join(f"{d}s {dec[d]}" for d in sorted(dec))
check("decade counts", says("by decade of discovery " + frag), frag)
yrs = [r["discovery_year"] for r in items]
check("discovery years inside 1880 to 1969", min(yrs) >= 1880 and max(yrs) <= 1969, f"{min(yrs)} to {max(yrs)}")
ncross = sum(1 for r in items if r.get("cross_field_context"))
check("cross-field item count", says(f"({ncross} of the {n} v0.5 items)"), f"{ncross}")


def foresight(rows, cut):
    return [r for r in rows if r["discovery_year"] > cut and r["context_year"] <= cut]


fs = {}
for cut in (1875, 1899, 1913, 1930):
    a, l = len(foresight(items, cut)), len(foresight(locked, cut))
    fs[cut] = l
    check(f"foresight count, cutoff {cut}", says(f"{a} / {l} for") or says(f"{a} / {l} for a cutoff of {cut}"),
          f"all {a} / locked {l}")
frag = (f"Locked foresight items: {fs[1875]} (cutoff 1875), {fs[1899]} (1899), {fs[1913]} (1913), "
        f"{fs[1930]} (1930)")
check("locked foresight sentence (2.5)", says(frag), frag)

# ---------------------------------------------------------------- power
for cut, label in ((1875, "cutoff 1875"), (1899, "cutoff 1899"), (1930, "cutoff 1930"), (1913, "cutoff 1913")):
    k = fs[cut]
    vals = []
    for p1 in (0.30, 0.32, 0.35, 0.40):
        pw = power.binomial_power(k, p1)[0]
        vals.append(">0.99" if pw > 0.995 else f"{pw:.2f}")
    row = f"| {k} (locked, {label}) | " + " | ".join(vals) + " |"
    check(f"power row, locked {label}", says(row), row)
stale = re.findall(r"^\| (\d+) \(cutoff \d{4}[^|]*\|", PRE, re.M)
check("no power row at an out-of-date item count", not stale, f"stale rows: {stale}" if stale else "none")
pw35 = power.binomial_power(fs[1930], 0.35)[0]
pw32 = power.binomial_power(fs[1930], 0.32)[0]
frag = (f"talkie-1930 has {fs[1930]} locked foresight items, giving {round(pw35 * 100)}% power to detect a "
        f"true accuracy of 0.35 and {round(pw32 * 100)}% for 0.32")
check("power sentence for talkie-1930", says(frag), frag)

# ---------------------------------------------------------------- cue baselines
cb = json.loads((ROOT / "benchmark" / "cue_baselines.json").read_text())
check("cue baselines computed on the final items", cb["n_items"] == n, f"{cb['n_items']} vs {n}")
names = {"longest_option": "pick the longest option", "shortest_option": "pick the shortest option",
         "longest_words": "pick the option with the longest words",
         "most_puzzle_words": "pick the option sharing most puzzle words",
         "fewest_puzzle_words": "pick the option sharing fewest puzzle words",
         "surface_classifier_cv": "surface classifier"}
for k, label in names.items():
    acc = cb["baselines"][k]["accuracy"]
    m = re.search(re.escape(label) + r"[^|]*\| (0\.\d{3}) \|", PRE)
    check(f"cue table: {k}", m and abs(float(m.group(1)) - acc) < 0.0006, f"file {acc:.4f}, prereg {m.group(1) if m else 'missing'}")
sig = [k for k, v in cb["baselines"].items() if v["p_above_chance_one_sided"] < 0.05]
check("only the surface classifier is above chance", sig == ["surface_classifier_cv"], f"{sig}")
pcls = cb["baselines"]["surface_classifier_cv"]["p_above_chance_one_sided"]
check("classifier p-value", says(f"(p {pcls:.4f})") or says(f"(p {pcls})"), f"{pcls}")


def commas_acc(rows):
    tot = 0.0
    for r in rows:
        opts = [r["options"]["correct"]] + list(r["options"]["distractors"])
        c = [o.count(",") for o in opts]
        best = [i for i, x in enumerate(c) if x == max(c)]
        tot += (1.0 / len(best)) if 0 in best else 0.0
    return tot / len(rows)


ca = commas_acc(items)
check("most-commas guesser", says(f"most commas scores {ca:.3f}"), f"{ca:.4f} (ties split evenly)")

# ---------------------------------------------------------------- odds >= 0.40 audit additions
per = cb.get("per_item_p_correct_cv") or {}
easy = sorted(i for i, p in per.items() if p >= 0.40) if isinstance(per, dict) else []
aud = list(csv.DictReader((ROOT / "benchmark" / "audit_log.csv").open()))
rand = [a for a in aud if a["reason"].startswith("random")]
extra = [a for a in aud if not a["reason"].startswith("random")]
check("audit sample size is 20% of the items", len(rand) == int(n * 0.2), f"{len(rand)} random of {n}")
check("audit sample stated", says(f"({len(rand)} of {n};") and says(f"{len(aud)} in all"),
      f"{len(rand)} random + {len(extra)} flagged = {len(aud)}")
check("every guesser-easy item is in the audit", all(i in {a['id'] for a in aud} for i in easy),
      f"{len(easy)} items with odds >= 0.40")

from dh.revlog import check_audit_log, check_log as check_revision_log  # noqa: E402
try:
    r = subprocess.run([sys.executable, "-m", "dh", "check-items"], cwd=ROOT, capture_output=True, text=True,
                       env={**__import__("os").environ, "PYTHONPATH": str(ROOT / "src")})
    js = json.loads(r.stdout[:r.stdout.index("\n}") + 2])
    ne, nw = len(js["errors"]), len(js["warnings"])
    check("static checks: 0 errors, 0 warnings", r.returncode == 0 and ne == 0 and nw == 0 and not js["duplicates"]
          and js["n_valid"] == n and says("0 errors and 0 warnings"), f"{ne} errors, {nw} warnings, {js['n_valid']} valid")
except Exception as e:  # pragma: no cover
    check("static checks: 0 errors, 0 warnings", False, repr(e))
rep_a, counts_a = check_audit_log(ROOT / "benchmark" / "audit_log.csv", set(ids))
check("audit log valid and every row decided", not rep_a and "" not in counts_a, f"{counts_a}")
rep_r = check_revision_log(ROOT / "benchmark" / "revision_log.csv", set(ids))
rep_r = rep_r[0] if isinstance(rep_r, tuple) else rep_r
check("revision log valid under audit rule v1", not rep_r, str(rep_r)[:200] if rep_r else "valid")

# ---------------------------------------------------------------- screening rounds
rl = list(csv.DictReader((ROOT / "benchmark" / "revision_log.csv").open()))
act = Counter(r["action"] for r in rl)
check("duplicate drops", act["drop_duplicate"] == 8 and says("8 pairs of items on the same discovery"),
      f"{act['drop_duplicate']} drop_duplicate rows")
ids_set = set(ids)
check("no dropped id is still in the items",
      not ({r["id"] for r in rl if r["action"].startswith("drop")} & ids_set))
check("every repaired id that was not later dropped is in the items",
      all(r["id"] in ids_set for r in rl if r["action"] == "repair"
          and not any(x["id"] == r["id"] and x["action"].startswith("drop") for x in rl)))

# ---------------------------------------------------------------- config vs prereg
cfg = yaml.safe_load((ROOT / "config" / "study.yaml").read_text())
check("primary score lettered", cfg["primary_score"] == "lettered" and says("lettered A-D averaged over four rotations"))
check("run seed", says(f"run_seed = {cfg['run_seed']}") and says(f"seed {cfg['run_seed']}"), str(cfg["run_seed"]))
check("conditions", cfg["conditions"] == ["direct", "debate", "thought_experiment", "cross_field", "cross_field_placebo"]
      and says("direct; debate; thought experiment; cross-field; cross-field placebo"))
check("bootstrap resamples", cfg["bootstrap"] == 2000 and says("item bootstrap (2000 resamples)"))
check("H4 one-sided", cfg["h4_alternative"] == "greater" and says("one-sided in the direction of improvement"))
rb = cfg["robustness"]
check("wording variants", rb["wording_variants"] == ["direct_wording_b", "direct_wording_c"]
      and says("`direct_wording_b`, `direct_wording_c`"))
pc = rb["precision_check"]
check("precision check settings", pc["fraction"] == 0.10 and pc["max_params_b"] == 3.5 and pc["agreement_threshold"] == 0.95
      and says("seeded 10% of direct items is re-scored in float32") and says("up to 3.5B") and says("fewer than 95% of picks"))
check("split = locked for the confirmatory run", cfg["split"] == "locked")
check("given-context secondary on", cfg["given_context_secondary"] is True and says("role `given_context`"))
check("min_k fraction", cfg["min_k"] == 0.2)

# ---------------------------------------------------------------- code thresholds vs prereg
A = src("analysis.py")
check("chance 0.25", analysis.CHANCE == 0.25)
check("TOST margin 0.10", analysis.EQUIV_MARGIN == 0.10 and says("chance ± 0.10 (0.15 to 0.35)"))
check("chatterbox own Holm family", analysis.SEPARATE_FAMILIES == ("chatterbox",) and says("their own Holm family"))
check("answer collapse > 95%", '"share_tied"] > 0.95' in A and says("on more than 95% of its direct items"))
check("known-answer gate: 30 items, p < .05", "len(ys) >= 30" in A and 'q["gate_p"] < 0.05' in A
      and says("p < .05, with at least 30 such items"))
check("judge rules: >95% same score, AUC < 0.75, 40 items",
      "top > 0.95" in A and "auc < 0.75" in A and "n: int = 40" in src("judge.py")
      and says("below 0.75") and says("40 seeded items"))
check("item validity: fewer than half of controls", "acc < 0.5" in A and says("fewer than half of the modern control models"))
check("combined foresight rule has 4 parts", all(s in A for s in ('"H1":', '"H1c":', '"H5_same_model":', '"cue_hard_above_chance":')))
check("H2 GEE formula", '"y ~ lead + C(model)"' in A and says("`correct ~ lead + model`"))
check("H2 drops constant-outcome models (D40) and says so", "models_left_out_constant_outcome" in A and says("(D40)"))
h3b = re.search(r'st = (\w+)\[\(?\1\.family == "storieslm"', A) or re.search(r"st = (\w+)\[", A)
check("H3b uses all foresight rows (not the H2-filtered set)", h3b and h3b.group(1) != "F",
      f"H3b data frame: {h3b.group(1) if h3b else '?'}")
check("H3b formula", '"y ~ cutoff_c + lead"' in A and says("`correct ~ cutoff_decade + lead`"))
check("H3c formula", '"y ~ log2_params + lead"' in A and says("`correct ~ log2(parameters) + lead`"))
check("H4 confirmatory family = debate, thought experiment", says("Confirmatory: H4a and H4b only"))
check("H5 Fisher one-sided", "fisher_exact" in A and says("one-sided Fisher exact test"))
check("leak flag: post-cutoff probe > 0.5, p < .05", 'binomtest(int(post.correct.sum()), len(post), 0.5, alternative="greater")' in A)
check("Min-K% drops top 10%", "quantile(0.9)" in A and says("10% most \"familiar\""))
check("close calls 0.05 nats", "< 0.05 for v in pm" in A or "(v[0] - v[1]) < 0.05" in A)
check("H50 optimiser disagreement 0.05 years", "abs(h_a - h_b) < 0.05" in A and says("more than 0.05 years"))
B = src("benchmark.py")
check("length warning 35%", "1.35 * max" in B and "0.65 * min" in B and says("more than 35% longer"))
check("overlap warning > 2", "max(ov[1:]) + 2" in B and says("by more than 2"))
check("split threshold 2^256/5", dsplit.THRESHOLD == 2 ** 256 // 5 and says("below 2^256 / 5"))
check("audit odds 0.40", "p >= 0.40" in (ROOT / "scripts" / "audit_sample.py").read_text() and says("odds 0.40 or more"))

# ---------------------------------------------------------------- probes
tp = [json.loads(l) for l in (ROOT / "benchmark" / "temporal_probes.jsonl").read_text().splitlines() if l.strip()]
yr = [p["year"] for p in tp]
frag = (f"{len(tp)} dated events ({min(yr)} to {max(yr)}) with a true and a false ending "
        f"({sum(y <= 1875 for y in yr)} at or before 1875, {sum(y <= 1913 for y in yr)} at or before 1913, "
        f"{sum(y <= 1930 for y in yr)} at or before 1930)")
check("temporal probe counts", says(frag), frag)

# ---------------------------------------------------------------- models
mcfg = yaml.safe_load((ROOT / "config" / "models.yaml").read_text())
models = {m["id"]: m for m in mcfg["models"] if "id" in m}
pins = json.loads((ROOT / "prereg" / "pinned_revisions.json").read_text())["pinned"]
exp = {"timecapsule-1875-1.2b": (1875, 1.2), "typewriter-1913-7b-base": (1913, 7.24),
       "talkie-1930-13b-base": (1930, 13.0), "talkie-web-13b-base": (2024, 13.0),
       "chatterbox-1899-345m": (1899, 0.345), "chatterbox-1899-2.7b": (1899, 2.7),
       "olmo2-7b-modern": (2024, 7.3), "qwen2.5-7b-modern": (2024, 7.6)}
for mid, (cut, size) in exp.items():
    m = models.get(mid)
    check(f"model {mid}", m and m["cutoff_year"] == cut and float(m["params_b"]) == size,
          f"{(m or {}).get('cutoff_year')}, {(m or {}).get('params_b')}B")
from dh.runner import expand_models  # noqa: E402
specs = [sp for sp in expand_models(mcfg) if getattr(sp, "enabled", True) and sp.hf_repo]
bad_pins = []
for sp in specs:
    pin = pins.get(sp.hf_repo, {}).get("sha")
    if not (re.fullmatch(r"[0-9a-f]{40}", str(sp.revision or "")) and (pin is None or pin == sp.revision)):
        bad_pins.append(f"{sp.id}: {sp.revision} vs pin {pin}")
check(f"every enabled model ({len(specs)}) has an exact 40-hex revision matching prereg/pinned_revisions.json",
      not bad_pins, "; ".join(bad_pins[:5]) or "all match")
sl = [sp for sp in specs if sp.family == "storieslm"]
check("StoriesLM ladder every year 1900 to 1958", [sp.cutoff_year for sp in sl] == list(range(1900, 1959))
      and says("every year 1900 to 1958 (59 models"), f"{len(sl)} rungs")

# ---------------------------------------------------------------- stale or wrong statements
for bad, why in [
        ("Options are scored independently (cloze style), so option order and letter labels never reach the model",
         "the primary score is lettered (D31): options and letters are shown"),
        ("1000 in v0.5", f"final v0.5 set has {n} items"),
        ("draft v0.6 (21 Nov 2026)", "header date out of date"),
        ("audits the questions", "audit is the D41 automated audit, not an item-by-item reading"),
        ("the author audits them as above", "D41"),
        ("[DECISION]", "unfilled decision marker"),
        ("TODO", "unfilled marker"), ("TBD", "unfilled marker"), ("[fill", "unfilled marker")]:
    check(f"no stale text: {bad[:50]}", re.sub(r"\s+", " ", bad) not in PRE_FLAT, why)

# ---------------------------------------------------------------- author block and no email
AUTH = "KEYUR SHAILESHKUMAR PATEL"
ORCID = "0009-0008-5261-043X"
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
ALLOWED = ("noreply@anthropic.com", "users.noreply.github.com")
skip_dirs = {".git", "__pycache__", "runs", "archive", ".pytest_cache", "node_modules"}
missing, emails = [], []
for p in ROOT.rglob("*"):
    if not p.is_file() or set(p.relative_to(ROOT).parts) & skip_dirs:
        continue
    if p.suffix in {".py", ".md", ".yaml", ".yml", ".cff", ".toml", ".ipynb", ".sh"} or p.name in {"Dockerfile", "LICENSE"}:
        t = p.read_text(errors="ignore")
        for e in EMAIL.findall(t):
            if not any(a in e for a in ALLOWED) and not e.endswith((".png", ".jpg")):
                emails.append(f"{p.relative_to(ROOT)}: {e}")
        if p.suffix in {".py", ".md", ".yaml", ".yml", ".cff"} and p.name != "__init__.py" \
                and not p.relative_to(ROOT).parts[0] in {"tests"} \
                and (ORCID not in t or (AUTH not in t and p.name != "CITATION.cff")):
            missing.append(str(p.relative_to(ROOT)))
check("no email address in any text file", not emails, "; ".join(emails[:10]) or "none")
check("author name and ORCID in every source, config and doc file", not missing,
      ", ".join(missing[:15]) + (f" (+{len(missing) - 15})" if len(missing) > 15 else "") if missing else "all present")

# ---------------------------------------------------------------- deliverable hashes
PF = Path("/mnt/project-files/discovery-horizon/")
z = PF / "discovery-horizon.zip"
if z.exists() and (PF / "discovery-horizon.zip.sha256").exists():
    want = (PF / "discovery-horizon.zip.sha256").read_text().split()[0]
    have = hashlib.sha256(z.read_bytes()).hexdigest()
    check("delivered zip matches its .sha256", want == have, have[:16])
man = ROOT / "PACKAGE_MANIFEST.sha256"
if man.exists():
    r = subprocess.run(["sha256sum", "-c", "--quiet", man.name], cwd=ROOT, capture_output=True, text=True)
    check("PACKAGE_MANIFEST.sha256 verifies", r.returncode == 0, (r.stdout + r.stderr).strip()[:300] or "ok")

# ---------------------------------------------------------------- report
ap = argparse.ArgumentParser()
ap.add_argument("--write", action="store_true")
args = ap.parse_args()
fails = [r for r in RESULTS if not r[1]]
for name, ok, d in RESULTS:
    print(("PASS " if ok else "FAIL ") + name + (f"  [{d}]" if d else ""))
print(f"\n{len(RESULTS) - len(fails)} of {len(RESULTS)} checks pass")
if args.write:
    lines = ["# Pre-freeze audit of the preregistration",
             "",
             "**Author:** KEYUR SHAILESHKUMAR PATEL, ORCID https://orcid.org/0009-0008-5261-043X  ",
             "**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, "
             "Brunel University London, UK; (2) Independent researcher  ",
             "*Conducted independently; not an official Brunel University London project.*",
             "",
             "Written by `PYTHONPATH=src python scripts/audit_prereg.py --write`. Every value is recomputed "
             "from the items, configs, code and logs; nothing is typed in by hand. No model is loaded and no "
             "model output on a locked item is read.",
             "",
             f"**Result: {len(RESULTS) - len(fails)} of {len(RESULTS)} checks pass.**",
             "",
             "| check | result | value from the files |", "|---|---|---|"]
    for name, ok, d in RESULTS:
        lines.append(f"| {name} | {'pass' if ok else '**FAIL**'} | {str(d).replace('|', '/')} |")
    (ROOT / "docs" / "PREREG_AUDIT.md").write_text("\n".join(lines) + "\n")
sys.exit(1 if fails else 0)
