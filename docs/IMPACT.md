# What this study extends, and what it changes

**Author:** KEYUR SHAILESHKUMAR PATEL, ORCID https://orcid.org/0009-0008-5261-043X  
**Affiliations:** (1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; (2) Independent researcher  
*Conducted independently; not an official Brunel University London project.*

**AI-use statement.** This project was built with help from Claude (Anthropic), an AI assistant, used through Claude Code. Claude wrote most of the code, drafted the benchmark questions, the preregistration and the documentation, and ran the checks and tests. KEYUR SHAILESHKUMAR PATEL made every research decision (marked as the author's decision in the preregistration), approved the automated audit of the questions (D41; the author did not read the items one by one), and takes full responsibility for the work. Claude is a tool, not an author.

## In one sentence
Today we can say "this one 1930 model can or cannot rediscover X". After this
study we can say "frozen models see about N years ahead, this is how N changes
with model size and date, and these reasoning methods stretch it". That turns a
set of one-off demonstrations into a measurement.

## 1. What already exists, and the gap
| Existing work | What it asks | What it cannot tell us |
|---|---|---|
| talkie-1930 (13B, 2026) | Can a 1930 model derive later ideas, such as Turing's theory of computation? | One model, one date, so there is no curve. |
| TypewriterLM (7B, 1913) + HISTORY-EVENT benchmark | Does the model know events, and how surprised is it by later ones? | It measures *knowledge* and *surprise*, not *anticipation*: the model is never asked to reason toward the next step. |
| TimeCapsule (1.2B, 1800 to 1875) | Can it make plausible period analogies for modern ideas? | Qualitative only, with no scoring against what actually happened. |
| StoriesLM (0.1B, one model per year) | Used for economics and text measurement. | Never used to study foresight. |
| Ranke-4B (4B, five dates, announced) | Historical analysis. | Weights not yet public. |
| Forecasting benchmarks for modern LLMs (event prediction) | Can a model predict near-term news? | The future is unknown, so you must wait months for answers, and question sets are small and noisy. |

**The gap:** nobody has put several frozen models on the *same* scoreboard of
discoveries, scored the *same* way, with leak controls. Without that, "how far ahead
can an AI see?" has no number.

## 2. What this study adds (the extensions)
1. **A new measurement unit, the discovery horizon (H50).** It is the lead time at which
   a model is halfway between guessing and knowing. It is borrowed from psychometric
   thresholds, and works like METR's "50% time horizon" for agent tasks, so it can be
   compared across models and tracked over time.
2. **The first ladder comparison.** Three generative frozen models at 1875, 1913 and 1930,
   plus a same-size yearly ladder (StoriesLM-v2, 1900 to 1958). That lets us separate
   two effects that all earlier work mixes up: *a later cutoff date* and *a bigger
   model*.
3. **A reusable open benchmark.** 1012 discoveries, mostly from 1900 to 1960, each written as the
   puzzle that existed before it, with period-plausible wrong answers (often the actual
   rival theories of the day). Released with hashes, so anyone can test new frozen
   models on exactly the same items.
4. **A leak-control toolkit for vintage models.** Static checks (names, coined words,
   future years), a temporal knowledge probe (does the model know events after its
   cutoff?), a memorisation probe (Min-K%), and modern-model validity checks. Every
   vintage-model project needs these, and none publishes a standard set.
5. **A causal test of reasoning scaffolds.** Does debate, thought experiment, or
   combining fields stretch the horizon? There is a placebo control, so "combining
   ideas" is separated from "just reading more text".
6. **Open science by construction.** OSF preregistration, SHA-256 lock of every input
   before any model runs, a hash manifest for every output, a simulation check that the
   analysis recovers known answers, and zero cost.

## 3. Who it affects, and how
### AI forecasting and AI safety
- *How much can models anticipate what they were never told?* That is the core
  question behind worries about models inferring things beyond their training. The
  horizon gives it a number, measured where we know the answer (history), instead of
  speculation about the future.
- **If H50 grows with size**, the ladder gives a first, rough extrapolation of how far
  today's models might see past their own cutoff. This matters for evaluations,
  for "unknown capability" risks, and for deciding which capabilities to monitor.
- **If H50 stays near zero at every size**, that is just as important: today's
  "discovery" claims for AI would then come mostly from leakage or human prompting,
  not foresight. Our leak checks make this result credible either way.

### Science of science and science funding
- The study tells us *which kinds* of discovery were foreseeable from the text of
  their time (for example, ones built from combining existing ideas) and which were not
  (for example, accidents or new instruments). That is an empirical handle on
  "adjacent possible" and recombination theories of discovery.
- For funders: if certain kinds of breakthroughs were readable in the literature
  years earlier, AI could help flag ripe areas, and the horizon says how far ahead
  such flags can be trusted.

### Machine learning research
- It is a clean test bed for **contamination-free evaluation**: the future of a 1930 model is
  our past, so answers are known and certain, yet unseen by the model.
- It tests whether **scaffolding** (debate, thought experiments) creates new
  inferences or only rearranges known ones.
- It tests whether **date effects are separable from scale effects**, a question that
  normally cannot be studied because modern models change both at once.

### History and philosophy of science
- It is a computational way to ask "was relativity in the air in 1904?". If models of
  that time rank the true idea above the real rival theories, the idea was
  inferable from the written record. If not, it was a real leap.

## 4. What it does not claim (limits stated up front)
- Three generative models cannot prove a scaling law. They show direction and size of
  effect, and the StoriesLM ladder isolates date. A full ladder needs training, which
  is the PhD-level follow-up.
- Picking the right option out of 4 is easier than inventing it. That is why the study
  also scores open-ended answers, and why distractors are real rival theories.
- Vintage corpora differ in genre, not only in date. Talkie's web-trained twin (same
  size, modern text) is the planned control once an HF-format conversion exists.

## 5. Where it leads
1. **Paper 1 (this study)**: benchmark, horizon metric, first numbers, leak toolkit.
2. **Partnership**: offer the benchmark to the talkie, TypewriterLM, Ranke and StoriesLM
   teams as a common scoreboard. Each new frozen model adds a point to the curve.
3. **PhD**: train the full ladder (the same small architecture every 10 years from
   public-domain text), giving the first controlled curve of foresight against date
   and size, and a real estimate of how far ahead today's models see.
4. **Charter link**: ask talkie-1930 the charter's ethical dilemmas, to separate
   moral judgments that come from training data from those that come from the charter.
