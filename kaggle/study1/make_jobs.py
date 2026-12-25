# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Write one Kaggle kernel folder per job of the confirmatory run `study1`.

    python kaggle/study1/make_jobs.py OUT_DIR [--resume JOB ...]

--resume attaches the job's own earlier output, so the next session continues it.
Push a folder with:  kaggle kernels push -p OUT_DIR/<job> [--accelerator NvidiaTeslaT4]
"""
import json, sys
from pathlib import Path

USER = "keyurpatel26"
DATASET = f"{USER}/discovery-horizon-study1"
HERE = Path(__file__).resolve().parent
YEARS = list(range(1900, 1959))
S = [f"storieslm-{y}" for y in YEARS]

# GPU jobs (Kaggle 2x T4, bfloat16 per D28). Order inside a job = scoring order. With lanes=True two
# models are scored at the same time, one per GPU (one_gpu.py); the 13B models need both GPUs.
GPU = {
    "g0-repack": dict(group=[], talkie=True),   # talkie repack check only (prereg 5.3), two-GPU version
    "g1-talkie1930": dict(group=["talkie-1930-13b-base"]),
    "g2-tw-base": dict(lanes=True, group=[
        "typewriter-1913-7b-base", "typewriter-1913-7b-sft", "olmo2-7b-modern", "qwen2.5-7b-modern",
        "timecapsule-1875-1.2b", "chatterbox-1899-2.7b", "chatterbox-1899-1.2b", "chatterbox-1899-500m",
        "chatterbox-1899-345m"]),
    "g3-talkie-web": dict(group=["talkie-web-13b-base"]),
}
# CPU jobs: StoriesLM-v2 fixed-size yearly ladder, float32 on CPU as in the pilot. Five years per job
# up to 1949, then one year per job, so that all five CPU slots stay in use until the end.
CPU = {f"c{i+1:02d}-{g[0]}": dict(group=g) for i, g in enumerate([S[k:k + 5] for k in range(0, 50, 5)] + [[m] for m in S[50:]])}
FINISH = {"z-finish": dict(group=[], finish=True)}
# Scripts written after the freeze that a job needs (embedded in the job, hash recorded per session)
TOOLS = {"g0-repack": ["scripts/check_talkie_repack_2gpu.py"], "g2-tw-base": ["kaggle/study1/one_gpu.py"],
         "z-finish": ["kaggle/study1/merge_runs.py"]}
JOBS = {**{k: {**v, "gpu": True} for k, v in GPU.items()},
        **{k: {**v, "gpu": False} for k, v in CPU.items()},
        **{k: {**v, "gpu": True} for k, v in FINISH.items()}}


def write(out, job, resume=False, extra_sources=(), budget=11.3, min_rows=None):
    spec = JOBS[job]
    slug = f"dh-study1-{job}"
    d = Path(out) / job
    d.mkdir(parents=True, exist_ok=True)
    code = (HERE / "job_template.py").read_text()
    code = (code.replace("@@JOB@@", job).replace("@@GROUP@@", json.dumps(spec["group"]))
            .replace("@@LANES@@", str(bool(spec.get("lanes"))))
            .replace("@@TALKIE@@", str(bool(spec.get("talkie")))).replace("@@FINISH@@", str(bool(spec.get("finish"))))
            .replace("@@BUDGET@@", repr(round(float(budget), 2))).replace("@@MIN_ROWS@@", repr(dict(min_rows or {})))
            .replace("@@TOOLS@@", repr({rel: (HERE.parents[1] / rel).read_text() for rel in TOOLS.get(job, [])})))
    (d / f"{slug}.py").write_text(code)
    meta = {"id": f"{USER}/{slug}", "title": slug, "code_file": f"{slug}.py", "language": "python",
            "kernel_type": "script", "is_private": True, "enable_gpu": spec["gpu"], "enable_tpu": False,
            "enable_internet": True, "dataset_sources": [DATASET],
            "kernel_sources": ([f"{USER}/{slug}"] if resume else []) + list(extra_sources),
            "competition_sources": [], "model_sources": []}
    if spec["gpu"]:
        meta["machine_shape"] = "NvidiaTeslaT4"
    (d / "kernel-metadata.json").write_text(json.dumps(meta, indent=2))
    return d


if __name__ == "__main__":
    out, args = sys.argv[1], sys.argv[2:]
    resume = set(args[args.index("--resume") + 1:]) if "--resume" in args else set()
    for j in JOBS:
        write(out, j, resume=j in resume)
    print(f"{len(JOBS)} jobs written to {out}")
