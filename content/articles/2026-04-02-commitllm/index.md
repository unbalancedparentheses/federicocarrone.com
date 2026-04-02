+++
title = "CommitLLM"
slug = "commitllm"
date = "2026-04-02"
draft = false
description = "You have no proof your LLM provider ran the model they claim. We built a cryptographic protocol that fixes this without zero-knowledge proofs."
[taxonomies]
keywords=["cryptography", "llm", "verification", "inference"]
[extra]
author = "Federico Carrone"
pinned = false
header_image = "/images/paintings/anatomy-lesson.webp"
header_image_caption = "<em>The Anatomy Lesson of Dr. Nicolaes Tulp</em>, Rembrandt, 1632"
header_image_alt = "A group of surgeons gathered around a corpse on a table while Dr. Tulp demonstrates the musculature of the forearm"
+++

You call an LLM API. The provider says it ran Llama 70B. Maybe it did. Maybe it ran a smaller model, or a quantized version it did not disclose, or it swapped the decode policy, or it patched the output before delivering it. You have no way to tell. The dashboard says Llama 70B and you believe it or you do not.

For casual use, this does not matter. For enterprise procurement, regulated systems, benchmark evaluation, or autonomous agents making consequential decisions, it matters a lot.

<!-- more -->

Two approaches exist and neither is satisfying. Statistical fingerprinting can give you evidence but not per-response verification. Zero-knowledge proofs can give you verification but the prover cost is still too high for production serving. You either get weak signals or strong proofs you cannot afford.

We built [CommitLLM](https://github.com/lambdaclass/commitllm) to sit in the gap. The provider keeps the normal GPU serving path. No proving circuit. No per-response proof generation. The provider serves a response normally, returns a compact receipt, and opens trace data only when challenged. A verifier checks the opening on CPU against committed model weights, deployment configuration, transcript state, and decode policy.

## Transformers are mostly matrix multiplication

The trick that makes this practical is old. Freivalds published it in 1977.

Suppose a provider claims they computed `z = W @ x` for some public weight matrix `W`. Recomputing `W @ x` directly is expensive. But if the verifier has a secret random vector `r` and has precomputed `v = r^T @ W` during setup, then checking whether `v . x == r^T . z` costs one dot product. If the provider used the wrong weights or the wrong output, this fails with overwhelming probability.

Transformers are stacks of matrix multiplies with some nonlinear operations in between. Freivalds handles the expensive parts (`W_q`, `W_k`, `W_v`, `W_o`, `W_gate`, `W_up`, `W_down`, `LM_head`). The rest (RMSNorm, RoPE, SiLU, quantization bridges) is small enough to replay exactly.

## What the receipt binds

The receipt does not just bind "some model ran." It binds everything that affects what comes out:

- Model identity: a Merkle root over the checkpoint
- Quantization scheme and configuration
- Tokenizer, chat template, preprocessing
- Decode policy: temperature, top-k, top-p, penalties, stop conditions
- Output post-processing

Change any of these and the receipt changes. The provider commits before learning which tokens and layers the verifier will challenge.

## Where the guarantees are exact and where they are not

We are honest about what the protocol can and cannot do.

**Exact.** Shell matmuls (Freivalds), quantization bridges, embedding lookup, the final-token tail from a captured boundary state, LM-head binding, logits, decode replay, output-policy replay. Algebraic verification or canonical recomputation. If it is wrong, the check fails.

**Approximate.** The attention interior. Native FP16/BF16 attention is not bit-reproducible across GPUs. We constrain attention from both sides (shell-verified Q/K/V going in, committed post-attention output coming out) but we do not pretend it is exact.

**Statistical.** Prefix/KV provenance in routine audit mode. The commitment binding is exact, but unopened positions are covered by challenge sampling. Deep audit upgrades this to exact.

**Fail-closed.** Anything the verifier does not know how to replay is rejected. No silent best-effort fallbacks.

## Numbers

12-14% overhead during generation. For Llama 70B, about 1.3 ms per challenged token under routine audit, about 10 ms for a full single-token audit. Verification runs on CPU. No GPU needed on the client side.

On the corrected replay path for Qwen2.5-7B-W8A8 and Llama-3.1-8B-W8A8, the attention mismatch beyond 1k tokens is small: worst-case `L_inf` of 8 and 9, more than 99.8% of elements within one quantization bucket.

## Why not ZK

ZK proofs give you a transferable proof object that anyone can verify. That is a stronger property than what CommitLLM provides. The cost is that ZK prover overhead is still orders of magnitude too high for production LLM serving.

CommitLLM makes a different bet: interactive audit, client-held verifier key, small normal-path overhead. A fully disclosed audit transcript can be re-checked by third parties, but the receipt itself is not a succinct proof. For enterprise, regulated deployments, and decentralized compute, the interactive model is enough and the economics work today.

## Open work

We need more model families beyond Qwen and Llama, tighter analysis of adversarial freedom after the attention corridor, stronger KV provenance, and Lean formalization of the core protocol properties.

The [paper](https://github.com/lambdaclass/commitllm/blob/main/paper/main.pdf), [code](https://github.com/lambdaclass/commitllm), and [roadmap](https://github.com/lambdaclass/commitllm/blob/main/roadmap.md) are public.
