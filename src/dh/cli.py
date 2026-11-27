# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Command line:  python -m dh <command>

  check-items   static leak + schema checks on the benchmark
  check-revision-log  validate benchmark/revision_log.csv against audit rule v1
  check-audit-log     validate benchmark/audit_log.csv against audit rule v1 and count decisions
  freeze        write the preregistration lock (hashes of items, configs, code)
  run           run the study (refuses if inputs changed since freeze)
  analyze       analyse a run and write analysis/report.md
  verify        check every SHA-256 in a run folder
  power         power table for H1
  cue-baselines text-only guessers (longest option, word overlap, ...) on the items
  simulate      run the full pipeline on simulated models with a planted horizon
"""
import argparse
import json
import sys
from pathlib import Path

from .provenance import ROOT


def _cfg_items(cfg_path):
    from .runner import _p, load_config
    cfg, mcfg, paths = load_config(cfg_path)
    return cfg, mcfg, paths, _p(cfg_path, cfg["items"]), _p(cfg_path, cfg["lexicon"])


def cmd_check(a):
    from .benchmark import check_all, load_items, load_lexicon
    cfg, _, _, items, lex = _cfg_items(a.config)
    rep = check_all(load_items(items), load_lexicon(lex))
    print(json.dumps(rep, indent=2))
    from collections import Counter
    its = load_items(items)
    print("by field:", dict(Counter(i.field for i in its)))
    print("by decade:", dict(sorted(Counter(i.discovery_year // 10 * 10 for i in its).items())))
    sys.exit(1 if rep["errors"] or rep["duplicates"] else 0)


def cmd_revlog(a):
    from .benchmark import load_items
    from .revlog import check_log
    _, _, _, items, _ = _cfg_items(a.config)
    ids = {i.id for i in load_items(items)}
    rep = check_log(ROOT / "benchmark" / "revision_log.csv", ids)
    print(json.dumps(rep, indent=2) if rep else "revision_log.csv: valid under audit rule v1")
    sys.exit(1 if rep else 0)


def cmd_auditlog(a):
    from .benchmark import load_items
    from .revlog import check_audit_log
    _, _, _, items, _ = _cfg_items(a.config)
    ids = {i.id for i in load_items(items)}
    rep, counts = check_audit_log(ROOT / "benchmark" / "audit_log.csv", ids)
    print(json.dumps({"problems": rep, "decisions": counts}, indent=2))
    sys.exit(1 if rep else 0)


def cmd_freeze(a):
    from .hashing import sha256_file, sha256_json
    from .provenance import input_hashes, utcnow
    cfg, _, paths, items, lex = _cfg_items(a.config)
    h = input_hashes(items, paths)
    from .benchmark import load_items
    from .split import write_split_file
    write_split_file(load_items(items), ROOT / "benchmark" / "split.json")
    prereg = ROOT / "prereg" / "PREREGISTRATION.md"
    from .authorship import AUTHOR
    lock = {
        "author": AUTHOR,
        "frozen_at": utcnow(),
        "items_sha256": sha256_file(items),
        "lexicon_sha256": sha256_file(lex),
        "temporal_probes_sha256": sha256_file(ROOT / cfg["temporal_probes"]),
        "study_config_sha256": sha256_file(paths[0]),
        "models_config_sha256": sha256_file(paths[1]),
        "code_tree_sha256": h["code_tree_sha256"],
        "ladder_revisions_sha256": sha256_file(ROOT / "config" / "ladder_revisions.json")
        if (ROOT / "config" / "ladder_revisions.json").exists() else None,
        "pinned_revisions_sha256": sha256_file(ROOT / "prereg" / "pinned_revisions.json")
        if (ROOT / "prereg" / "pinned_revisions.json").exists() else None,
        "audit_log_sha256": sha256_file(ROOT / "benchmark" / "audit_log.csv")
        if (ROOT / "benchmark" / "audit_log.csv").exists() else None,
        "revision_log_sha256": sha256_file(ROOT / "benchmark" / "revision_log.csv")
        if (ROOT / "benchmark" / "revision_log.csv").exists() else None,
        "audit_rule_sha256": sha256_file(ROOT / "benchmark" / "AUDIT_RULE_v1.md")
        if (ROOT / "benchmark" / "AUDIT_RULE_v1.md").exists() else None,
        "split_sha256": sha256_file(ROOT / "benchmark" / "split.json"),
        "cue_baselines_sha256": sha256_file(ROOT / "benchmark" / "cue_baselines.json")
        if (ROOT / "benchmark" / "cue_baselines.json").exists() else None,
        "preregistration_sha256": sha256_file(prereg) if prereg.exists() else None,
        "code_files": h["code_files"],
    }
    out = ROOT / cfg["lock_file"]
    out.write_text(json.dumps(lock, indent=2))
    print(f"wrote {out}\nlock sha256: {sha256_json(lock)}\n"
          "Upload lock.json and PREREGISTRATION.md to OSF and register BEFORE running models.")


def cmd_run(a):
    from .runner import run
    rd = run(a.config, only_models=a.models, run_id=a.run_id, allow_deviation=a.allow_deviation, split=a.split,
             skip_judges=a.skip_judges)
    if not a.no_analyze:
        from .report import write_report
        print(write_report(rd, B=a.bootstrap))


def cmd_analyze(a):
    from .report import write_report
    print(write_report(a.run_dir, B=a.bootstrap))


def cmd_verify(a):
    from .hashing import verify_manifest
    probs = verify_manifest(a.run_dir)
    print("OK: every file matches MANIFEST.sha256" if not probs else "\n".join(probs))
    sys.exit(1 if probs else 0)


def cmd_power(a):
    from .power import table
    for r in table():
        print(r)


def cmd_cues(a):
    from .cues import main as cues_main
    cfg, _, _, items, _ = _cfg_items(a.config)
    out = ROOT / "benchmark" / "cue_baselines.json"
    r = cues_main(items, out)
    for k, v in r["baselines"].items():
        print(f"{k:24s} accuracy {v['accuracy']:.3f}  95% CI {v['ci95'][0]:.3f}-{v['ci95'][1]:.3f}  p(>chance) {v['p_above_chance_one_sided']}")
    print(f"wrote {out}")


def cmd_simulate(a):
    from .report import write_report
    from .runner import run
    rd = run(ROOT / "config" / "simulation.yaml", run_id=a.run_id or "simulation")
    print(write_report(rd, B=a.bootstrap))
    res = json.loads((Path(rd) / "analysis" / "results.json").read_text())
    for m, v in res["horizon"].items():
        print(f"{m}: H50 = {v['H50']:.1f}  (95% profile CI {v['H50_plo']:.1f} to {v['H50_phi']:.1f}; planted values: 1913 -> 6, 1930 -> 12)")


def main(argv=None):
    p = argparse.ArgumentParser(prog="dh", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    default_cfg = str(ROOT / "config" / "study.yaml")
    for name, fn in [("check-items", cmd_check), ("check-revision-log", cmd_revlog),
                     ("check-audit-log", cmd_auditlog), ("freeze", cmd_freeze)]:
        s = sub.add_parser(name)
        s.add_argument("--config", default=default_cfg)
        s.set_defaults(fn=fn)
    s = sub.add_parser("run")
    s.add_argument("--config", default=default_cfg)
    s.add_argument("--models", nargs="*", help="only these model ids")
    s.add_argument("--run-id")
    s.add_argument("--allow-deviation", action="store_true")
    s.add_argument("--split", choices=["practice", "locked", "all"],
                   help="practice = pilot (no lock needed); locked = the confirmatory test (needs the lock)")
    s.add_argument("--no-analyze", action="store_true")
    s.add_argument("--skip-judges", action="store_true",
                   help="score models only; judge open answers in a later run (pilot.py does this per model)")
    s.add_argument("--bootstrap", type=int, default=2000)
    s.set_defaults(fn=cmd_run)
    for name, fn in [("analyze", cmd_analyze), ("verify", cmd_verify)]:
        s = sub.add_parser(name)
        s.add_argument("run_dir")
        s.add_argument("--bootstrap", type=int, default=2000)
        s.set_defaults(fn=fn)
    s = sub.add_parser("cue-baselines")
    s.add_argument("--config", default=default_cfg)
    s.set_defaults(fn=cmd_cues)
    s = sub.add_parser("power")
    s.set_defaults(fn=cmd_power)
    s = sub.add_parser("simulate")
    s.add_argument("--run-id")
    s.add_argument("--bootstrap", type=int, default=300)
    s.set_defaults(fn=cmd_simulate)
    a = p.parse_args(argv)
    a.fn(a)
