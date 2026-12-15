# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""talkie repack check (prereg 5.3) that fits Kaggle's 2x T4 (15 GB each, ~29 GB RAM).

Why this file exists (logged in docs/DEVIATIONS.md, 15 Dec 2026). The registered script
`scripts/check_talkie_repack.py` was killed (out of host memory) in the first session of
run study1: the official package (`talkie.Talkie`) builds the 13B model in float32 on the
CPU (~53 GB) and then moves all of it to one GPU (26 GB in bfloat16), which a 15 GB T4
cannot hold. Its `generate(temperature=0.0)` also divides the logits by zero
(`sample_batch`: logits / t), so it is not greedy decoding. This script runs the same
comparison with the official package's own code, checkpoint and tokenizer, changing only
where the weights live:

  1. Official checkpoint (fp32 .ckpt from talkie-lm/*) is memory-mapped, never loaded whole.
  2. Weights: every tensor of the Transformers conversion (pinned revision) is compared
     with the official tensor cast to bfloat16 (exact match and max |difference|).
  3. Official model code (`talkie.model.TalkieModel`, its blocks, norms, rotary tables)
     runs with its 40 blocks split over the two GPUs (bfloat16, autocast as in the
     package); greedy = argmax of its logits, 40 new tokens, stop at <|endoftext|>.
  4. The conversion generates greedily on the same prompts (device_map="auto", bfloat16,
     as scored in the study), and last-position logits are compared on every prompt.

    python scripts/check_talkie_repack_2gpu.py 1930 web    -> prereg/talkie_repack_check.json
"""
import gc
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

import torch
import torch.nn.functional as F
import yaml

ROOT = Path(__file__).resolve().parents[1]
PROMPTS = ["The steam engine is", "In the year of our Lord", "The atom is composed of",
           "Electricity may be described as", "The chief cause of disease is"]  # same as the registered script
PAIRS = {"1930": ("talkie-1930-13b-base", "xlr8harder/talkie-1930-13b-base-tf"),
         "web": ("talkie-web-13b-base", "xlr8harder/talkie-web-13b-base-tf")}
NEW_TOKENS = 40
PINNED = {d["hf_repo"]: d.get("revision") for d in yaml.safe_load((ROOT / "config" / "models.yaml").read_text())["models"]
          if "hf_repo" in d}
WORK = Path(os.environ.get("DH_BIG_DIR", "/tmp/dh_big"))


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def disk():
    return subprocess.run(["df", "-h", str(WORK), "/kaggle/working", "/"], capture_output=True, text=True).stdout


def official_greedy(official_name, sd, tokenizer, stop_id, cfg_overrides=None):
    """Official talkie model code, 40 blocks split over cuda:0 / cuda:1, greedy decoding."""
    from talkie.model import GPTConfig, TalkieModel
    cfg = GPTConfig(vocab_size=sd["embed.weight"].shape[0], **(cfg_overrides or {}))
    with torch.device("meta"):
        model = TalkieModel(cfg, torch.device("meta"))
    half = cfg.n_layer // 2
    d0, d1 = (torch.device(x) for x in os.environ.get("DH_DEVICES", "cuda:0,cuda:1").split(","))

    def dev_for(k):
        if k.startswith("blocks."):
            return d0 if int(k.split(".")[1]) < half else d1
        return d0 if k.startswith("embed") else d1

    state = {}
    for k in list(sd.keys()):
        state[k] = sd[k].to(torch.bfloat16).to(dev_for(k))
    model.load_state_dict(state, strict=True, assign=True)
    del state
    cos, sin = model._precompute_rotary_embeddings(4096, cfg.head_dim)   # computed on cuda:0 (embed's device)
    cs = {d0: (cos.to(d0), sin.to(d0)), d1: (cos.to(d1), sin.to(d1))}
    model.eval()
    devs = [d0 if i < half else d1 for i in range(cfg.n_layer)]

    def forward(ids):
        n = ids.shape[1]
        x = model.embed(ids.to(d0))
        x = F.rms_norm(x, (x.shape[-1],))
        e_x = x
        for i, blk in enumerate(model.blocks):
            if x.device != devs[i]:
                x, e_x = x.to(devs[i]), e_x.to(devs[i])
            c, s = cs[devs[i]]
            x = blk(e_x, x, (c[:, :n], s[:, :n]))
        x = F.rms_norm(x, (x.shape[-1],))
        return F.linear(x[:, -1, :], model.lm_head_gain(model.lm_head)).float()

    out = []
    with torch.no_grad(), torch.autocast(device_type=d0.type, dtype=torch.bfloat16):
        for p in PROMPTS:
            ids = torch.tensor([tokenizer.encode(p, allowed_special="all")], device=d0)
            first = None
            new = []
            for _ in range(NEW_TOKENS):
                logits = forward(ids)
                if first is None:
                    first = logits[0].cpu()
                nxt = int(torch.argmax(logits, dim=-1)[0])
                if nxt == stop_id:
                    break
                new.append(nxt)
                ids = torch.cat([ids, torch.tensor([[nxt]], device=ids.device)], dim=1)
            out.append({"prompt": p, "text": tokenizer.decode(new), "tokens": new, "first_logits": first,
                        "prompt_tokens": tokenizer.encode(p, allowed_special="all")})
            log(official_name, repr(p), "->", repr(out[-1]["text"][:60]))
    del model
    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.empty_cache()
    return out


def compare_weights(repo, rev, sd):
    from huggingface_hub import hf_hub_download
    from safetensors import safe_open
    idx = json.load(open(hf_hub_download(repo, "model.safetensors.index.json", revision=rev, cache_dir=WORK / "hf")))
    shards = sorted(set(idx["weight_map"].values()))
    n_exact, worst, seen, mism = 0, 0.0, set(), []
    for sh in shards:
        f = hf_hub_download(repo, sh, revision=rev, cache_dir=WORK / "hf")
        with safe_open(f, framework="pt") as fh:
            for k in fh.keys():
                seen.add(k)
                a = fh.get_tensor(k)
                if k not in sd:
                    mism.append({"key": k, "problem": "not in official checkpoint"})
                    continue
                b = sd[k].to(torch.bfloat16)
                if a.shape != b.shape:
                    mism.append({"key": k, "problem": f"shape {tuple(a.shape)} vs {tuple(b.shape)}"})
                    continue
                if torch.equal(a.to(torch.bfloat16), b):
                    n_exact += 1
                else:
                    d = float((a.float() - b.float()).abs().max())
                    worst = max(worst, d)
                    mism.append({"key": k, "problem": "values differ", "max_abs_diff": d, "conv_dtype": str(a.dtype)})
        os.remove(os.path.realpath(f))
        log(repo, sh, "compared; exact so far", n_exact)
    missing = sorted(set(sd.keys()) - seen)
    return {"n_tensors_conversion": len(seen), "n_tensors_official": len(sd), "n_exact_bf16": n_exact,
            "official_only": missing, "mismatches": mism[:50], "n_mismatches": len(mism), "max_abs_diff": worst}


def conversion_greedy(repo, rev, official_out):
    from transformers import AutoModelForCausalLM, AutoTokenizer
    tok = AutoTokenizer.from_pretrained(repo, revision=rev, trust_remote_code=True, cache_dir=WORK / "hf")
    m = AutoModelForCausalLM.from_pretrained(repo, revision=rev, trust_remote_code=True, torch_dtype=torch.bfloat16,
                                             device_map="auto", cache_dir=WORK / "hf")
    m.eval()
    res = []
    for o in official_out:
        p = o["prompt"]
        ids = tok(p, return_tensors="pt").to(m.device)
        with torch.no_grad():
            lg = m(**ids).logits[0, -1].float().cpu()
            gen = m.generate(**ids, max_new_tokens=NEW_TOKENS, do_sample=False)
        new = gen[0, ids["input_ids"].shape[1]:].tolist()
        text = tok.decode(new, skip_special_tokens=True)
        a = o["first_logits"]
        v = min(a.shape[0], lg.shape[0])
        top5_o, top5_c = a[:v].topk(5).indices.tolist(), lg[:v].topk(5).indices.tolist()
        res.append({
            "prompt": p, "official": o["text"], "repack": text,
            "match": o["text"].strip() == text.strip(),
            "same_prompt_tokens": ids["input_ids"][0].tolist() == o["prompt_tokens"],
            "n_new_tokens_official": len(o["tokens"]), "n_new_tokens_repack": len(new),
            "tokens_agree_prefix": next((i for i, (x, y) in enumerate(zip(o["tokens"], new)) if x != y),
                                         min(len(o["tokens"]), len(new))),
            "first_step_max_abs_logit_diff": float((a[:v] - lg[:v]).abs().max()),
            "first_step_top1_same": top5_o[0] == top5_c[0], "first_step_top5_overlap": len(set(top5_o) & set(top5_c)),
        })
        log(repo, repr(p), "match" if res[-1]["match"] else "DIFFER", repr(text[:60]))
    del m
    gc.collect()
    torch.cuda.empty_cache()
    return res


def main(which):
    import talkie
    from huggingface_hub import HfApi, hf_hub_download
    from talkie.config import MODELS
    from talkie.tokenizer import build_tokenizer
    out_p = ROOT / "prereg" / "talkie_repack_check.json"
    allres = json.loads(out_p.read_text()) if out_p.exists() and out_p.read_text().strip().startswith("{") else {}
    WORK.mkdir(parents=True, exist_ok=True)
    pkg_commit = subprocess.run(["pip", "show", "-f", "talkie"], capture_output=True, text=True).stdout
    for w in which:
        official, repo = PAIRS[w]
        spec = MODELS[official]
        rev = PINNED.get(repo)
        off_sha = HfApi().model_info(spec.repo_id).sha
        log("disk before", w, "\n" + disk())
        ckpt = hf_hub_download(spec.repo_id, spec.checkpoint_filename, revision=off_sha, cache_dir=WORK / "hf")
        vocab = hf_hub_download(spec.repo_id, spec.vocab_filename, revision=off_sha, cache_dir=WORK / "hf")
        tokenizer = build_tokenizer(vocab, style=spec.style)
        stop_id = tokenizer.encode_single_token("<|endoftext|>")
        raw = torch.load(ckpt, map_location="cpu", mmap=True, weights_only=True)
        sd = raw.get("model_state_dict", raw.get("model", raw)) if isinstance(raw, dict) else raw
        sd = {k.replace("_orig_mod.", ""): v for k, v in sd.items() if torch.is_tensor(v)}
        log(w, "official tensors", len(sd), "dtype", next(iter(sd.values())).dtype)
        t0 = time.time()
        off_out = official_greedy(official, sd, tokenizer, stop_id)
        weights = compare_weights(repo, rev, sd)
        del sd, raw
        gc.collect()
        os.remove(os.path.realpath(ckpt))
        res = conversion_greedy(repo, rev, off_out)
        for r, o in zip(res, off_out):
            r["official_tokens"], r["prompt_tokens_official"] = o["tokens"], o["prompt_tokens"]
        shutil.rmtree(WORK / "hf", ignore_errors=True)
        n_id = sum(r["match"] for r in res)
        allres[w] = {
            "official": official, "official_repo": spec.repo_id, "official_revision": off_sha,
            "official_checkpoint": spec.checkpoint_filename, "conversion": repo, "revision": rev,
            "method": "check_talkie_repack_2gpu.py: official TalkieModel code split over 2 GPUs (bf16, autocast), "
                      "official checkpoint memory-mapped; greedy = argmax; conversion via transformers device_map=auto bf16",
            "talkie_package": getattr(talkie, "__version__", None), "talkie_pip_show": pkg_commit[:600],
            "torch": torch.__version__, "weights": weights, "results": res, "n_identical": n_id, "n": len(res),
            "minutes": round((time.time() - t0) / 60, 1),
        }
        log(w, n_id, "/", len(res), "identical texts;", weights["n_exact_bf16"], "/", weights["n_tensors_conversion"],
            "tensors exact")
        out_p.write_text(json.dumps(allres, indent=2))
    return allres


if __name__ == "__main__":
    main(sys.argv[1:] or list(PAIRS))
