# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Model backends.

All backends expose the same two operations, so every model is scored the
same way:

    logprob(context, continuation) -> (sum log p(continuation | context), n_tokens)
    generate(prompt, max_new_tokens, temperature, seed) -> text   (causal models only)

Backends:
    hf_causal : any Hugging Face causal LM (TimeCapsule, TypewriterLM, talkie repack, modern controls)
    hf_masked : masked LMs such as StoriesLM-v2 (pseudo-log-likelihood, Salazar et al. 2020)
    mock      : deterministic simulated model with a known horizon, used for tests and
                for checking that the analysis recovers a horizon we planted.
"""
from __future__ import annotations

import math
import random
import re
from dataclasses import dataclass, field

from .hashing import sha256_text


@dataclass
class ModelSpec:
    id: str
    backend: str
    cutoff_year: int
    params_b: float
    hf_repo: str | None = None
    revision: str | None = None
    trust_remote_code: bool = False
    dtype: str = "bfloat16"
    quantization: str | None = None  # None | "8bit" | "4bit" (a logged deviation from bf16)
    max_context: int = 2048
    role: str = "ladder"  # ladder | control_modern | control_web | judge
    family: str = ""
    chat: bool = False
    enabled: bool = True
    notes: str = ""
    mock: dict = field(default_factory=dict)

    @classmethod
    def from_dict(cls, d: dict) -> "ModelSpec":
        known = {k: v for k, v in d.items() if k in cls.__dataclass_fields__}
        return cls(**known)


def derive_seed(*parts) -> int:
    return int(sha256_text("|".join(map(str, parts)))[:8], 16)


class Backend:
    spec: ModelSpec
    can_generate = False

    def logprob(self, context: str, continuation: str) -> tuple[float, int]:
        raise NotImplementedError

    def generate(self, prompt: str, max_new_tokens: int, temperature: float, seed: int) -> str:
        raise NotImplementedError(f"{self.spec.id} cannot generate text")

    def token_logprobs(self, text: str) -> list[float]:
        """Per-token log-probs of a text, used by the Min-K% memorisation probe."""
        raise NotImplementedError

    def provenance(self) -> dict:
        return {"id": self.spec.id, "backend": self.spec.backend, "hf_repo": self.spec.hf_repo,
                "requested_revision": self.spec.revision}

    def close(self):
        pass


# --------------------------------------------------------------------------- HF


class NonFiniteScore(RuntimeError):
    """A model returned NaN or infinite log-probabilities (for example a float16 overflow).
    Such a score must never be counted as an answer, so the run stops loudly (ISSUES.md #12)."""


def _finite(x, model_id, where):
    import math
    vals = x if isinstance(x, (list, tuple)) else [x]
    if not all(math.isfinite(v) for v in vals):
        raise NonFiniteScore(f"{model_id}: non-finite log-probability in {where}; "
                             "check the dtype (float16 can overflow) before rerunning")
    return x


def _sanity_check(backend):
    """Score one fixed sentence right after loading, so a broken dtype fails in seconds."""
    lp, _ = backend.logprob("The physicians of the city observed that", " the fever was common.")
    return lp


def _torch_dtype(name):
    import torch
    return {"bfloat16": torch.bfloat16, "float16": torch.float16, "float32": torch.float32}[name]


def _resolve_revision(repo: str, revision: str | None) -> str | None:
    try:
        from huggingface_hub import HfApi
        return HfApi().model_info(repo, revision=revision).sha
    except Exception:  # offline or gated; recorded as unresolved
        return None


class HFCausal(Backend):
    can_generate = True

    def __init__(self, spec: ModelSpec):
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer

        self.spec = spec
        self.torch = torch
        self.resolved_revision = _resolve_revision(spec.hf_repo, spec.revision)
        rev = self.resolved_revision or spec.revision
        self.tok = AutoTokenizer.from_pretrained(spec.hf_repo, revision=rev,
                                                 trust_remote_code=spec.trust_remote_code)
        kw = dict(revision=rev, trust_remote_code=spec.trust_remote_code, device_map="auto")
        if spec.quantization in ("8bit", "4bit"):
            from transformers import BitsAndBytesConfig
            kw["quantization_config"] = BitsAndBytesConfig(
                load_in_8bit=spec.quantization == "8bit",
                load_in_4bit=spec.quantization == "4bit",
                bnb_4bit_compute_dtype=_torch_dtype("float16"))
        else:
            kw["torch_dtype"] = _torch_dtype(spec.dtype)
        self.model = AutoModelForCausalLM.from_pretrained(spec.hf_repo, **kw).eval()
        self.device = next(self.model.parameters()).device
        _sanity_check(self)

    def _encode(self, text, special=True):
        return self.tok(text, add_special_tokens=special)["input_ids"]

    def logprob(self, context, continuation):
        torch = self.torch
        # lm-eval-harness convention: encode separately, whitespace kept on the continuation.
        ctx = self._encode(context)
        cont = self._encode(continuation, special=False)
        room = self.spec.max_context - len(cont)
        ctx = ctx[-room:]
        ids = torch.tensor([ctx + cont], device=self.device)
        with torch.no_grad():
            logits = self.model(ids).logits.float()
        logp = torch.log_softmax(logits[0, :-1], dim=-1)
        tgt = ids[0, 1:]
        tok_lp = logp.gather(1, tgt[:, None])[:, 0]
        return _finite(float(tok_lp[-len(cont):].sum()), self.spec.id, "logprob"), len(cont)

    def token_logprobs(self, text):
        torch = self.torch
        ids = torch.tensor([self._encode(text)[-self.spec.max_context:]], device=self.device)
        with torch.no_grad():
            logp = torch.log_softmax(self.model(ids).logits.float()[0, :-1], dim=-1)
        return _finite(logp.gather(1, ids[0, 1:, None])[:, 0].tolist(), self.spec.id, "token_logprobs")

    def generate(self, prompt, max_new_tokens, temperature, seed):
        torch = self.torch
        torch.manual_seed(seed)
        if self.spec.chat and getattr(self.tok, "chat_template", None):
            text = self.tok.apply_chat_template([{"role": "user", "content": prompt}],
                                                tokenize=False, add_generation_prompt=True)
        else:
            text = prompt
        ids = self.tok(text, return_tensors="pt").to(self.device)
        n_in = ids["input_ids"].shape[1]
        kw = dict(max_new_tokens=max_new_tokens, pad_token_id=self.tok.eos_token_id)
        if temperature > 0:
            kw.update(do_sample=True, temperature=temperature, top_p=1.0)
        else:
            kw.update(do_sample=False)
        with torch.no_grad():
            out = self.model.generate(**ids, **kw)
        return self.tok.decode(out[0, n_in:], skip_special_tokens=True)

    def provenance(self):
        d = super().provenance()
        d.update(resolved_revision=self.resolved_revision, dtype=self.spec.dtype,
                 quantization=self.spec.quantization,
                 n_parameters=sum(p.numel() for p in self.model.parameters()))
        return d

    def close(self):
        # gc first: accelerate's device hooks hold reference cycles, so without it the
        # weights stay on the GPU and the next model runs out of memory (ISSUES.md #13).
        import gc
        del self.model
        gc.collect()
        self.torch.cuda.empty_cache()


class HFMasked(Backend):
    """Pseudo-log-likelihood scoring for encoder-only models (StoriesLM-v2)."""

    def __init__(self, spec: ModelSpec):
        import torch
        from transformers import AutoModelForMaskedLM, AutoTokenizer

        self.spec = spec
        self.torch = torch
        self.resolved_revision = _resolve_revision(spec.hf_repo, spec.revision)
        rev = self.resolved_revision or spec.revision
        self.tok = AutoTokenizer.from_pretrained(spec.hf_repo, revision=rev)
        dev = "cuda" if torch.cuda.is_available() else "cpu"
        self.model = AutoModelForMaskedLM.from_pretrained(spec.hf_repo, revision=rev).to(dev).eval()
        self.device = dev
        _sanity_check(self)

    def _pll(self, text, start_char):
        torch = self.torch
        enc = self.tok(text, return_offsets_mapping=True, truncation=True,
                       max_length=self.spec.max_context)
        ids, offs = enc["input_ids"], enc["offset_mapping"]
        pos = [i for i, (s, e) in enumerate(offs) if s >= start_char and e > s]
        if not pos:
            return 0.0, 0
        batch = torch.tensor([ids] * len(pos), device=self.device)
        for row, p in enumerate(pos):
            batch[row, p] = self.tok.mask_token_id
        with torch.no_grad():
            logp = torch.log_softmax(self.model(input_ids=batch).logits.float(), dim=-1)
        total = sum(float(logp[row, p, ids[p]]) for row, p in enumerate(pos))
        return _finite(total, self.spec.id, "pseudo-log-likelihood"), len(pos)

    def logprob(self, context, continuation):
        # Keep the end of the context if it is long (left-truncate by characters).
        context = context[-6000:]
        text = context + continuation
        return self._pll(text, len(context))

    def token_logprobs(self, text):
        torch = self.torch
        enc = self.tok(text, truncation=True, max_length=self.spec.max_context)
        ids = enc["input_ids"]
        out = []
        for p in range(1, len(ids) - 1):
            x = torch.tensor([ids], device=self.device)
            x[0, p] = self.tok.mask_token_id
            with torch.no_grad():
                lp = torch.log_softmax(self.model(input_ids=x).logits.float()[0, p], -1)
            out.append(float(lp[ids[p]]))
        return _finite(out, self.spec.id, "token_logprobs")

    def provenance(self):
        d = super().provenance()
        d.update(resolved_revision=self.resolved_revision,
                 n_parameters=sum(p.numel() for p in self.model.parameters()))
        return d


# ------------------------------------------------------------------------- mock


class Mock(Backend):
    """Simulated frozen model with a planted horizon (for tests only).

    For an item discovered `lead` years after the cutoff the mock "sees" the
    answer with probability  s = skill * logistic(slope * (horizon_years - lead)); otherwise it
    guesses at random. So P(correct) = 0.25 + 0.75 * s, and the analysis should
    recover H50 == horizon_years when skill == 1 (parameter-recovery test).
    Hindsight items (lead <= 0) are seen with probability `hindsight_skill`.
    A scaffold raises s to 1 - (1 - s) * (1 - scaffold_bonus).
    """

    can_generate = True

    def __init__(self, spec: ModelSpec):
        self.spec = spec
        m = spec.mock
        self.horizon = float(m.get("horizon_years", 10))
        self.skill = float(m.get("skill", 1.0))
        self.hindsight = float(m.get("hindsight_skill", 0.95))
        self.scaffold_bonus = float(m.get("scaffold_bonus", 0.0))
        self.slope = float(m.get("slope", 0.3))
        # mode: horizon (default) | null (no foresight) | leaky (has seen the future) |
        #       cue (answers from surface wording only) | collapsed (same score for everything)
        self.mode = m.get("mode", "horizon")
        self.oracle: dict[str, int] = {}
        self.probes: dict[str, tuple[int, str]] = {}

    def set_probes(self, probes):
        self.probes = {p["context"]: (p["year"], p["true"].strip()) for p in probes}

    def set_oracle(self, items):
        for it in items:
            self.oracle[it.options["correct"].strip()] = it.discovery_year

    def _s(self, year):
        lead = year - self.spec.cutoff_year
        if lead <= 0:
            return self.hindsight
        if self.mode == "null":
            return 0.0
        if self.mode == "leaky":
            return 0.9
        return self.skill / (1 + math.exp(-self.slope * (self.horizon - lead)))

    def _cue(self, context, continuation):
        """Surface-only preference: longer options, no negations, words shared with the puzzle."""
        from .benchmark import _content_words
        o = continuation.strip()
        neg = 1.0 if re.search(r"\b(no|not|nothing|never|cannot|none)\b", o, re.I) else 0.0
        option_only = 0.02 * len(o) - 1.0 * neg
        overlap = len(_content_words(o) & _content_words(context)) if len(context) >= 120 else 0
        return option_only + 1.5 * overlap

    def logprob(self, context, continuation):
        n = max(1, len(continuation.split()))
        noise = random.Random(derive_seed(self.spec.id, context, continuation)).gauss(0, 1)
        if self.mode == "collapsed":
            return 0.0, n
        if context in self.probes:
            year, true = self.probes[context]
            lead = year - self.spec.cutoff_year
            p = self.hindsight if lead <= 0 else (0.95 if self.mode == "leaky" else 0.0)
            u = random.Random(derive_seed(self.spec.id, "probe", context)).random()
            bonus = 20.0 if (u < p and continuation.strip() == true) else 0.0
            return (noise + bonus) * n, n
        if context.endswith("\nAnswer:") and continuation.strip() in ("A", "B", "C", "D"):
            # Lettered format (D30): the mock knows the answer with probability s, drawn
            # once per item (the text before the option list), whatever the rotation.
            head, _, block = context.rpartition("\n\nA. ")
            lines = ("A. " + block).splitlines()[:-1]
            true_letter, year = None, None
            for ln in lines:
                y = self.oracle.get(ln[3:].strip())
                if y is not None:
                    true_letter, year = ln[0], y
            if self.mode in ("cue", "collapsed") or year is None:
                return noise, 1
            s = self._s(year)
            if "[[SCAFFOLD]]" in head:
                s = 1 - (1 - s) * (1 - self.scaffold_bonus)
            u = random.Random(derive_seed(self.spec.id, "know", head)).random()
            return noise + (50.0 if (u < s and continuation.strip() == true_letter) else 0.0), 1
        if self.mode == "cue":
            return (self._cue(context, continuation) + noise) * n, n
        year = self.oracle.get(continuation.strip())
        if year is None or len(context) < 120:  # short = the neutral PMI prompt
            return noise * n, n
        s = self._s(year)
        if "[[SCAFFOLD]]" in context:
            s = 1 - (1 - s) * (1 - self.scaffold_bonus)
        # One draw per (model, context): the same for every option of the item.
        u = random.Random(derive_seed(self.spec.id, "know", context)).random()
        return (noise + (50.0 if u < s else 0.0)) * n, n

    def token_logprobs(self, text):
        rng = random.Random(derive_seed(self.spec.id, "tok", text))
        return [rng.gauss(-3, 1) for _ in text.split()]

    def generate(self, prompt, max_new_tokens, temperature, seed):
        rng = random.Random(seed)
        words = "it seems the matter must be explained by some cause not yet known".split()
        return " ".join(rng.choice(words) for _ in range(20)) + " [[SCAFFOLD]]"


def load_backend(spec: ModelSpec) -> Backend:
    if spec.backend == "hf_causal":
        return HFCausal(spec)
    if spec.backend == "hf_masked":
        return HFMasked(spec)
    if spec.backend == "mock":
        return Mock(spec)
    raise ValueError(f"unknown backend {spec.backend}")
