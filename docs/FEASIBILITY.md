# Feasibility check (26 Oct 2026)

**Author:** KEYUR SHAILESHKUMAR PATEL, ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) Independent researcher  
*Conducted independently; not an official Brunel University London project.*

**AI-use statement.** This project was built with help from Claude (Anthropic), an AI assistant, used through Claude Code. Claude wrote most of the code, drafted the benchmark questions, the preregistration and the documentation, and ran the checks and tests. KEYUR SHAILESHKUMAR PATEL made every research decision (marked as the author's decision in the preregistration), approved the automated audit of the questions (D41; the author did not read the items one by one), and takes full responsibility for the work. Claude is a tool, not an author.

Checked from public pages. Hugging Face could not be reached directly from the
build machine, so `scripts/pin_revisions.py` re-checks every repo and pins
exact versions on your machine before the study is frozen.

| Model | Cutoff | Size | Type | Access | Use in study |
|---|---|---|---|---|---|
| TimeCapsule LLM London v2 (`haykgrigorian/TimeCapsuleLLM-London-1800-1875-v2-1.2B`) | 1875 | 1.2B | causal | public HF; license not stated on the collection page, so check the card | ladder |
| TypewriterLM base v2 (`typewriter-ai/typewriter-1913-7B-base-v2`) and SFT v2 | 1913 | 7.24B | causal | public HF (paper arXiv:2606.02991); license not stated in paper | ladder |
| talkie-1930-13b-base (official `talkie-lm/…`; Transformers conversion `xlr8harder/talkie-1930-13b-base-tf`, used since D22) | 1930 | 13B | causal | Apache-2.0 | ladder |
| talkie-web-13b-base (conversion `xlr8harder/talkie-web-13b-base-tf`) | modern | 13B | causal | Apache-2.0 | matched modern control (D22) |
| Mr. Chatterbox 345M / 500M / 1.2B / 2.7B (`tventurella/Mr.Chatterbox-*`) | 1899 | 0.345B to 2.7B | causal | CC BY-NC-SA 4.0 (non-commercial) | fixed-date size ladder, H3c (D22) |
| StoriesLM-v2 (`suproteem/StoriesLM-v2-{year}`), 125 models | one per year | 0.1B | masked (ModernBERT) | public HF | fixed-size yearly ladder; every year 1900 to 1958 used (59 models, D25) |
| Ranke-4B (History-LLMs) | 1913, 1929, 1933, 1939, 1946 | 4B | causal | announced, "release pending" | slot ready, disabled |
| OLMo-2-1124-7B / Qwen2.5-7B | modern | 7B | causal | Apache-2.0 | modern controls |
| Qwen2.5-7B-Instruct / OLMo-2-1124-7B-Instruct | modern | 7B | chat | Apache-2.0 | blind judges |

## Risks and how the design handles them
- **Size and date are confounded in the big three.** This is handled by the StoriesLM fixed-size ladder (H3b).
- **TypewriterLM authors report a residual leak.** This is handled by the temporal probe and Min-K% sensitivity analysis.
- **The talkie conversions are third-party.** This is handled by `scripts/check_talkie_repack.py 1930` and `... web`, which compare each with the official package.
- **Chatterbox is licensed for non-commercial use only.** This study is non-commercial research and does not redistribute the weights.

**Update, 14 Nov 2026.** A new search of Hugging Face and the web for time-frozen
models (D21) added talkie-web and the Mr. Chatterbox sizes (D22). Not added:
TypeWriter-1938 (no model card), GPT-1900/1905 (nanochat format), GPT-1964 (its
author calls it mostly not usable). Every enabled model is now pinned to an exact
commit (`prereg/pinned_revisions.json`, 72 models).
- **StoriesLM is a small encoder model.** It gets only the direct condition, scored by pseudo-log-likelihood (Salazar et al. 2020).
- **Few items are eligible for the 1875 model** under the strict vantage rule (puzzles must use only facts known by 1875). It is reported with its n; this is a design decision (see the MCQ).

## Compute (zero cost)
| Model | Memory (bf16) | Free option |
|---|---|---|
| StoriesLM ×59 | <1 GB each | any CPU or Colab |
| Mr. Chatterbox 0.345B to 2.7B | 1 to 6 GB (bf16) | Kaggle T4; float32 re-check of 10% fits for all four |
| TimeCapsule 1.2B | ~3 GB | Colab T4 |
| TypewriterLM 7B | ~15 GB | Kaggle T4 ×2 or Colab T4 (bf16) |
| talkie 13B | ~28 GB | Kaggle T4 ×2 (bf16, split across both GPUs) |
| judges / controls 7B | ~15 GB | Kaggle T4 ×2 |

Kaggle gives about 30 free GPU hours a week. The runner saves after every scored item
(since v0.3.1, D18) and resumes with the same `--run-id`, so a long run can span sessions.

**Measured on CPU (pilot `pilot-cpu`, 4 cores, 15 GB, float32, 100 practice items).**
StoriesLM-v2: 12 to 16 minutes per model including leak probes (30 models: about 7 hours).
TimeCapsule-1875: plain mode and probes 7.6 minutes; debate 2.5 to 10 minutes per item,
so its reasoning aids and open answers belong on a GPU. The 29 added StoriesLM years
take about 7 more CPU hours, or much less on a GPU. Details: `docs/PILOT_RESULTS.md`.
T4 GPUs have no native bf16, but PyTorch runs bf16 on them by emulation. The GPU pilot
found that float16 overflows to NaN for talkie-1930, so every GPU model runs in bfloat16
(D28; talkie-1930 in bf16 on T4: finite scores, 32 tokens in 4.3 s). This is a logged
setting decided before freezing, not a deviation.

**Measured in the merged pilot (`pilot-all`, 22 Nov 2026, 100 practice items).** On Kaggle
T4s: talkie-1930 13B 156 minutes, TypewriterLM-1913 base and SFT 84 minutes each,
talkie-web 21, Mr. Chatterbox 17 to 32, modern controls 11 to 13; 9.3 GPU-hours in all.
On Kaggle CPUs: 29 StoriesLM years and TimeCapsule-1875, 43 CPU-hours. Judges and analysis:
67 minutes on GPU. Scaled to the 806 locked items (about 8 times the pilot), the GPU models
need about 75 GPU-hours (talkie-1930 about 21), that is about three weeks of Kaggle's free
quota, run one model per session and resumed across sessions. The StoriesLM models can
run on CPU kernels in parallel with the GPU queue. This scaling is an upper bound: the
reasoning aids and re-worded prompts run on foresight items only.

**Measured in the confirmatory run (`study1`, Dec 2026).** The lettered scoring asks every
question in four orders, so the plain mode is slower than in the pilot. On Kaggle's 2× T4:
talkie-1930 13B took 28 GPU-hours for all of its 1,631 rows, about 49 seconds per question in
the plain mode; TypewriterLM 7B takes about 31 seconds per question in the plain mode and 100
with the debate. On a Kaggle CPU (4 cores) one StoriesLM year takes about 15 hours. Models of up
to 7B are scored two at a time, one per GPU (`kaggle/study1/README.md`).
