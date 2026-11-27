# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Item screening before the lock (D30), MODERN control models only.

Every item (practice and locked) is scored by the modern controls, which know the
answers. An item that no control gets right (prereg 5.1 rule, applied before the lock
instead of after the run) is sent back for repair or dropped. Time-frozen models never
see locked items: the script refuses any model whose role is not a modern control.

    python scripts/screen_items.py --models olmo2-7b-modern qwen2.5-7b-modern
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from dh import prompts  # noqa: E402
from dh.benchmark import load_items  # noqa: E402
from dh.models import load_backend  # noqa: E402
from dh.runner import expand_models, load_config, score_lettered, score_mc  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=str(ROOT / "config" / "study.yaml"))
    ap.add_argument("--items", default=None, help="items file (default: the config's)")
    ap.add_argument("--models", nargs="+", required=True)
    ap.add_argument("--out", default=str(ROOT / "runs" / "screening"))
    a = ap.parse_args()
    cfg, mcfg, _ = load_config(a.config)
    specs = {s.id: s for s in expand_models(mcfg)}
    for mid in a.models:
        if specs[mid].role not in ("control_modern", "control_web"):
            sys.exit(f"{mid} is role {specs[mid].role}: only modern control models may screen items")
    items = load_items(Path(a.items) if a.items else ROOT / cfg["items"])
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    for mid in a.models:
        p = out / f"{mid}.jsonl"
        done = {json.loads(l)["item"] for l in open(p)} if p.exists() else set()
        todo = [it for it in items if it.id not in done]
        if not todo:
            continue
        m = load_backend(specs[mid])
        with open(p, "a") as fh:
            for it in todo:
                r = score_mc(m, it, prompts.mc_context(it), prompts.neutral_context(it))
                r.update(score_lettered(m, it))
                fh.write(json.dumps({"model": mid, "item": it.id, **r}) + "\n"); fh.flush()
        m.close()
    # Summary: an item passes if at least one control is right under each score.
    rows = {}
    for mid in a.models:
        for l in open(out / f"{mid}.jsonl"):
            r = json.loads(l)
            rows.setdefault(r["item"], {})[mid] = {"lettered": r["correct_lettered"], "pmi": r["correct_pmi"],
                                                   "rot": r["lettered_rotation_acc"]}
    summ = {"models": a.models, "n_items": len(rows),
            "fail_lettered": sorted(i for i, v in rows.items() if not any(x["lettered"] for x in v.values())),
            "fail_pmi": sorted(i for i, v in rows.items() if not any(x["pmi"] for x in v.values()))}
    summ["n_fail_lettered"], summ["n_fail_pmi"] = len(summ["fail_lettered"]), len(summ["fail_pmi"])
    (out / "summary.json").write_text(json.dumps(summ, indent=2))
    print(json.dumps({k: v for k, v in summ.items() if k.startswith("n_")}))


if __name__ == "__main__":
    main()
