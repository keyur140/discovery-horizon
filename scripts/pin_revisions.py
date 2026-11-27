# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Replace every `revision: main` in config/models.yaml with the exact commit sha
on Hugging Face, and check that every enabled repo exists. Run once, before
`python -m dh freeze`. Writes config/models.yaml in place and a log to
prereg/pinned_revisions.json."""
import json
import re
import sys
from pathlib import Path

import yaml
from huggingface_hub import HfApi

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from dh.runner import expand_models  # noqa: E402

path = ROOT / "config" / "models.yaml"
text = path.read_text()
cfg = yaml.safe_load(text)
api = HfApi()
log, missing = {}, []
for spec in expand_models(cfg):
    if not spec.enabled or not spec.hf_repo:
        continue
    try:
        info = api.model_info(spec.hf_repo, revision=spec.revision or "main")
        log[spec.hf_repo] = {"sha": info.sha, "license": (info.card_data or {}).get("license") if info.card_data else None,
                             "gated": getattr(info, "gated", None)}
        print(f"OK  {spec.hf_repo} @ {info.sha}")
    except Exception as e:
        missing.append(spec.hf_repo)
        print(f"!!  {spec.hf_repo}: {e}")

# Pin single models in place. Work block by block (one "- id:" entry at a time) and
# match the repo name exactly: an earlier prefix regex gave Qwen2.5-7B-Instruct the
# sha of Qwen2.5-7B (ISSUES.md #11).
blocks = re.split(r"(?m)^(?=[ \t]*- (?:id:|\{id:))", text)
for i, b in enumerate(blocks):
    # Works for both block style (one key per line) and flow style ({id: ..., hf_repo: ...}).
    m = re.search(r"hf_repo:[ \t]*([^\s,}#]+)", b)
    if m and m.group(1) in log:
        blocks[i] = re.sub(r"(revision:[ \t]*)[^\s,}#]+", rf"\g<1>{log[m.group(1)]['sha']}", b, count=1)
text = "".join(blocks)
# Check: every pinned single model now carries exactly its own sha.
for d in yaml.safe_load(text).get("models", []):
    if d.get("hf_repo") in log and d.get("revision") != log[d["hf_repo"]]["sha"]:
        sys.exit(f"pinning check failed for {d['id']}: {d.get('revision')} != {log[d['hf_repo']]['sha']}")
# Ladder repos share one entry; record their shas in a map the runner reads
ladder_shas = {r: d["sha"] for r, d in log.items() if "StoriesLM" in r}
if ladder_shas:
    (ROOT / "config" / "ladder_revisions.json").write_text(json.dumps(ladder_shas, indent=2))
path.write_text(text)
(ROOT / "prereg" / "pinned_revisions.json").write_text(json.dumps({"pinned": log, "missing": missing}, indent=2))
if missing:
    print(f"\n{len(missing)} repos missing. Disable them in models.yaml (and note it in the preregistration).")
    sys.exit(1)
