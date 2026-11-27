# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Equivalence check: each HF-format talkie conversion vs the official talkie package.
Both generate greedily from the same prompts; outputs should match (or nearly,
given numeric differences). Since D22 (14 Nov 2026) the study uses one converter
(xlr8harder, "-tf") for both talkie-1930 and its matched modern-web twin talkie-web.

    python scripts/check_talkie_repack.py            # both models, one after the other
    python scripts/check_talkie_repack.py 1930       # or: web

Result saved to prereg/talkie_repack_check.json. Needs ~28 GB GPU memory per model
(Kaggle 2x T4, bfloat16, the same dtype as the study; D28)."""
import json
import sys
from pathlib import Path

PROMPTS = ["The steam engine is", "In the year of our Lord", "The atom is composed of",
           "Electricity may be described as", "The chief cause of disease is"]
ROOT = Path(__file__).resolve().parents[1]
PAIRS = {"1930": ("talkie-1930-13b-base", "xlr8harder/talkie-1930-13b-base-tf"),
         "web": ("talkie-web-13b-base", "xlr8harder/talkie-web-13b-base-tf")}
which = sys.argv[1:] or list(PAIRS)

import yaml
# Use the exact revision pinned for the study, so the check covers the weights that are scored.
PINNED = {d["hf_repo"]: d.get("revision") for d in yaml.safe_load((ROOT / "config" / "models.yaml").read_text())["models"]
          if "hf_repo" in d}

from talkie import Talkie  # official package: pip install git+https://github.com/talkie-lm/talkie
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

out_p = ROOT / "prereg" / "talkie_repack_check.json"
allres = json.loads(out_p.read_text()) if out_p.exists() and out_p.read_text().strip().startswith("{") else {}
for w in which:
    official, repo = PAIRS[w]
    off = Talkie(official)
    a = [off.generate(p, temperature=0.0, max_tokens=40).text for p in PROMPTS]
    del off
    torch.cuda.empty_cache()
    rev = PINNED.get(repo)
    tok = AutoTokenizer.from_pretrained(repo, revision=rev, trust_remote_code=True)
    m = AutoModelForCausalLM.from_pretrained(repo, revision=rev, trust_remote_code=True,
                                             torch_dtype=torch.bfloat16, device_map="auto")
    b = []
    for p in PROMPTS:
        ids = tok(p, return_tensors="pt").to(m.device)
        out = m.generate(**ids, max_new_tokens=40, do_sample=False)
        b.append(tok.decode(out[0, ids["input_ids"].shape[1]:], skip_special_tokens=True))
    del m
    torch.cuda.empty_cache()
    res = [{"prompt": p, "official": x, "repack": y, "match": x.strip() == y.strip()} for p, x, y in zip(PROMPTS, a, b)]
    allres[w] = {"official": official, "conversion": repo, "revision": rev, "results": res,
                 "n_identical": sum(r["match"] for r in res), "n": len(res)}
    print(w, sum(r["match"] for r in res), "/", len(res), "identical")
out_p.write_text(json.dumps(allres, indent=2))
