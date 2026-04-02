+++
title = "CommitLLM: Cryptographic Provenance for LLM Inference"
slug = "commitllm"
date = "2026-04-02"
draft = false
description = "When you call an LLM provider, you have no proof they ran the model they claim. CommitLLM is a commit-and-audit protocol that closes that gap without zero-knowledge proofs."
[taxonomies]
keywords=["cryptography", "llm", "verification", "inference"]
[extra]
author = "Federico Carrone"
pinned = false
header_image = "/images/paintings/anatomy-lesson.webp"
header_image_caption = "<em>The Anatomy Lesson of Dr. Nicolaes Tulp</em>, Rembrandt, 1632"
header_image_alt = "A group of surgeons gathered around a corpse on a table while Dr. Tulp demonstrates the musculature of the forearm"
+++

When you call an LLM provider, you have no proof they ran the model they claim, with the configuration they advertise, or that the output was not tampered with. The provider says "Llama 70B" and you take their word for it. That is fine for casual use. It is not fine for enterprise procurement, regulated deployments, benchmark evaluation, or agent systems where the model behind a decision is a liability question.

There are two existing approaches to this problem, and neither works well. Fingerprinting and statistical heuristics can provide signals but not exact per-response verification. Zero-knowledge proof systems provide stronger guarantees but at prover costs that remain impractical for production serving.

[CommitLLM](https://github.com/lambdaclass/commitllm) is a cryptographic commit-and-audit protocol that targets the gap between these two extremes. The provider keeps the normal GPU serving path. No proving circuit, no per-response proof generation. Instead, the provider serves a response normally, returns a compact receipt, and only opens trace data when challenged.

<!-- more -->

## The core idea

A transformer is mostly matrix multiplication. CommitLLM exploits this with Freivalds' algorithm: during setup, the verifier samples a secret random vector `r` and precomputes `v = r^T @ W` for each weight matrix family. At audit time, checking `v . x == r^T . z` costs a dot product instead of a full matrix multiply. If the provider used wrong weights or wrong outputs, the check fails with overwhelming probability.

This gives cheap verification of the expensive parts: `W_q`, `W_k`, `W_v`, `W_o`, `W_gate`, `W_up`, `W_down`, and `LM_head`. The remaining operations (RMSNorm, RoPE, SiLU, quantization bridges) are small enough to replay exactly.

## What gets committed

CommitLLM does not only bind "some model ran." It binds the entire deployment surface that affects outputs:

- Model identity (a Merkle root over the checkpoint)
- Quantization scheme and configuration
- Tokenizer, chat template, preprocessing policy
- Decode policy (temperature, top-k, top-p, penalties, stop conditions)
- Output post-processing

If any of these change, the committed receipt changes. The provider commits before learning the audit challenge.

## The guarantee boundary

Not everything is exact, and the protocol is honest about that:

- **Exact.** Shell matmuls (via Freivalds), bridge operations, embedding lookup, final-token tail from a captured boundary state, LM-head binding, logits, decode replay, output-policy replay. All checked by information-theoretically sound algebraic verification or canonical recomputation.
- **Approximate.** The attention interior only. Native GPU FP16/BF16 attention is not bit-reproducible across hardware. CommitLLM constrains it from both sides (shell-verified Q/K/V in, committed post-attention output out) but does not pretend it is exact.
- **Statistical.** Prefix/KV provenance in routine audit mode. Commitment binding is exact, but correctness of unopened positions depends on challenge sampling. Deep audit upgrades this to exact.
- **Fail-closed.** Unsupported features are rejected, never silently accepted.

## Current measurements

The prototype adds roughly 12-14% overhead during generation. For Llama 70B, verifier cost is about 1.3 ms per challenged token under routine audit and about 10 ms for a full single-token audit. Verification is CPU-only on the client side.

On the corrected replay path for Qwen2.5-7B-W8A8 and Llama-3.1-8B-W8A8, the attention corridor is already small: worst-case INT8 mismatch beyond 1k tokens is single-digit (`L_inf` of 8 and 9), with more than 99.8% of elements staying within one quantization bucket.

## Why not ZK?

Zero-knowledge proofs give full third-party verifiability but impose large prover overhead. CommitLLM makes a different tradeoff: interactive audit with a client-held verifier key, very small normal-path overhead, and strong model-provenance guarantees. A fully disclosed audit transcript can be re-checked by third parties, but the receipt alone is not a succinct transferable proof. For the use cases that matter most (enterprise, regulated, decentralized compute), the interactive model is sufficient and the cost is orders of magnitude lower.

## What remains

The main open work is additional model family validation beyond Qwen and Llama, analysis of residual adversarial freedom after the attention corridor, stronger KV provenance, and Lean formalization of the protocol's core properties.

The [paper](https://github.com/lambdaclass/commitllm/blob/main/paper/main.pdf), [code](https://github.com/lambdaclass/commitllm), and [roadmap](https://github.com/lambdaclass/commitllm/blob/main/roadmap.md) are all public.
