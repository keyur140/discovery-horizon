# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Run the frozen package with a whole 7B model on one T4 GPU.

    python kaggle/study1/one_gpu.py run ...           the frozen `python -m dh run ...`
    python kaggle/study1/one_gpu.py check MODEL N OUT  re-score N saved questions and compare

A 7B model takes 14.5 GB and a Kaggle T4 has 15.6 GB. The model library keeps 10% of a single
GPU free, so it would leave the last two layers in the computer's own memory and copy them over
for every question. This file lets the library fill 98% instead. It changes where the weights
are stored and nothing else: same frozen code, precision, GPU type and software. With two models
running at the same time, one per GPU, the study needs far fewer hours of the free quota.

`check` proves it: it scores a few questions again that were already scored with the model
split over two GPUs, compares every saved number and writes the largest difference to OUT.
It never prints an answer or whether one is right.
"""
import json, runpy, sys

SHARE = 0.98


def use_whole_gpu():
    import transformers.integrations.accelerate as placement
    free_memory = placement.get_max_memory

    def get_max_memory(max_memory=None):
        limits = free_memory(max_memory)
        if max_memory is None:      # the library will take 90% of these numbers for a single GPU
            limits = {d: int(n * SHARE / 0.9) if isinstance(d, int) else n for d, n in limits.items()}
        return limits

    placement.get_max_memory = get_max_memory


def check(model_id, n, out):
    from dh import prompts
    from dh.benchmark import load_items
    from dh.models import load_backend
    from dh.runner import _p, expand_models, load_config, score_lettered, score_mc
    cfgp = "config/study.yaml"
    cfg, mcfg, _ = load_config(cfgp)
    items = {i.id: i for i in load_items(_p(cfgp, cfg["items"]))}
    spec = next(s for s in expand_models(mcfg) if s.id == model_id)
    saved = []
    with open(f"runs/study1/raw/mc_{model_id}.jsonl", encoding="utf-8") as fh:
        for line in fh:
            row = json.loads(line)
            if row["condition"] == "direct":
                saved.append(row)
            if len(saved) == n:
                break
    model = load_backend(spec)
    worst, same = 0.0, 0
    for row in saved:
        it = items[row["item"]]
        new = {**score_mc(model, it, prompts.mc_context(it, "", wording="direct"), prompts.neutral_context(it)),
               **score_lettered(model, it, "", wording="direct")}
        gap = max(abs(a - b) for k in ("lp_cond", "lp_uncond", "lettered_probs") for a, b in zip(row[k], new[k], strict=True))
        worst = max(worst, gap)
        same += all(row[k] == new[k] for k in new if k.startswith("pred_"))
    result = {"model": model_id, "questions": len(saved), "same_picks": same, "largest_difference": worst,
              "gpu_layers_only": all(p.device.type == "cuda" for p in model.model.parameters())}
    with open(out, "w") as fh:
        json.dump(result, fh)
    print("one GPU against two:", json.dumps(result), flush=True)


if __name__ == "__main__":
    use_whole_gpu()
    if sys.argv[1] == "check":
        check(sys.argv[2], int(sys.argv[3]), sys.argv[4])
    else:
        runpy.run_module("dh", run_name="__main__", alter_sys=True)
