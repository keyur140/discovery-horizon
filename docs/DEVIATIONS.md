# Deviations from the preregistration

**Author:** KEYUR SHAILESHKUMAR PATEL, ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) Independent researcher  
*Conducted independently; not an official Brunel University London project.*

**AI-use statement.** This project was built with help from Claude (Anthropic), an AI assistant, used through Claude Code. Claude wrote most of the code, drafted the benchmark questions, the preregistration and the documentation, and ran the checks and tests. KEYUR SHAILESHKUMAR PATEL made every research decision (marked as the author's decision in the preregistration), approved the automated audit of the questions (D41; the author did not read the items one by one), and takes full responsibility for the work. Claude is a tool, not an author.

The preregistration was registered on OSF on 28 Nov 2026 ([aevj8](https://osf.io/aevj8/)).
Every change after that is listed here with the date, what changed, why,
and which results it affects. Each run also writes its own deviations into
`run.json` (for example: a lock mismatch run with `--allow-deviation`, a model
that failed to load, or a real model without a pinned revision).

| # | Date | What changed | Why | Results affected |
|---|---|---|---|---|
| 1 | 15 Dec 2026 | The talkie repack check (prereg 5.3) runs as `scripts/check_talkie_repack_2gpu.py` instead of `scripts/check_talkie_repack.py`. It uses the official package's own model code, checkpoint and tokenizer (talkie commit `35317ba`), with the 40 blocks split over the two GPUs and the checkpoint memory-mapped. Greedy decoding is the argmax of the official logits. It also compares every weight tensor of the conversion with the official one (cast to bfloat16) and the first-step logits on each prompt. | The registered script was killed (out of host memory) in the first session of run `study1`. The official package builds the 13B model in float32 on the CPU (about 53 GB) and puts all of it on one GPU (26 GB), and a T4 has 15 GB. Its `generate(temperature=0.0)` also divides the logits by zero, so it is not greedy. A toy-size test showed the split model gives the same tokens as the package's own forward pass. | None of the scored rows. The check only decides whether talkie generation uses the conversion, as registered. talkie-1930's direct condition (scoring, no generation) was completed before the check. Its reasoning-aid conditions (generation) wait for the check. **Result (15 Dec):** 441 of 442 conversion tensors are bit-identical to the official ones in bfloat16 (the conversion stores the output layer already multiplied by its gain); greedy texts identical for 4 of 5 prompts (talkie-1930) and 5 of 5 (talkie-web), the fifth diverging at token 13 in a near-tie; first-step logits within 0.06 with the same top 5. Judged numeric noise, so the conversion is used for generation as registered. Record: `runs/study1_sessions/talkie_repack_check.json`. |

## Notes on how the run is carried out

These change nothing in the registered plan. They are listed so that the record is complete.

| # | Date | What | Check |
|---|---|---|---|
| N1 | Decided 24 Dec 2026, used from the first GPU session after it | Models of up to 7.6B parameters are scored two at a time, one on each of the two T4 GPUs. Before, one model was split over both GPUs. `kaggle/study1/one_gpu.py` starts the frozen `python -m dh run` and lets the model library fill 98% of a GPU instead of 90%, so that a whole 7B model fits. Same frozen code, lock, precision (bfloat16), GPU type and software. It saves about 18 of the free GPU hours. | Before the first such session, four questions already scored with two GPUs are scored again on one GPU, and every saved number must be the same. If one differs, the job goes on with both GPUs for one model, as before. **Result (26 Dec 2026): the same.** On all four questions the largest difference was exactly 0.0, every pick was the same, and no layer left the GPU. The first session scored two models at a time after that, with both GPUs at 97 to 100%. The check is saved in the session record (`one_gpu_check`). |
