---
layout: page
title: "attention-rs: Attention Mechanisms in Rust"
description: "38+ attention mechanisms in pure Rust on candle, matching PyTorch on all 124 parity tests, with serving KV caches, FlashAttention-2, and a zero-copy PyTorch-to-Rust bridge."
importance: 3
category: "ML Systems"
related_publications: false
---

<!-- prettier-ignore-start -->
> **At a glance:** Implementations of 38+ attention mechanisms in Rust, from Llama-style GQA to DeepSeek's multi-latent attention and AlphaFold2's Evoformer. All of them match PyTorch on **124 of 124 parity tests** (differences around 1e-7), and causal linear attention runs **13.9× faster than PyTorch on CPU**.
{: .block-tip }
<!-- prettier-ignore-end -->

**Stack:** Rust (2024 edition), candle, CUDA FlashAttention-2, Apple Metal, safetensors, Python, PyTorch  
**Code:** [github.com/anas-rz/attention-rs](https://github.com/anas-rz/attention-rs) · **Docs:** [anas-rz.github.io/attention-rs](https://anas-rz.github.io/attention-rs/)  
**Dates:** Nov 2026 to present

---

## The problem

Rust is attractive for serving models as a single fast binary, but its ML ecosystem has few of the attention variants that modern models use. Porting them by hand risks small numerical differences that break pretrained weights.

## What I built

A Rust crate (~17K lines) on Hugging Face's [candle](https://github.com/huggingface/candle) with one `SelfAttention` interface for every mechanism:

- **38+ mechanisms from the literature:** multi-head, multi-query, and grouped-query attention with RoPE scaling (YaRN, NTK, Llama-3); DeepSeek multi-latent and Native Sparse Attention; Gated DeltaNet; Differential Attention; MMDiT joint attention (SD3 and Flux); FlexAttention-style programmable masks; AlphaFold2's Evoformer and Invariant Point Attention; and 25+ classics such as Performer, Linformer, Reformer, and Perceiver.
- **Serving:** 5 KV caches (standard, sliding window with attention sinks, compressed multi-latent, INT8 quantized, and recurrent), a vLLM-style paged KV pool with copy-on-write prefix sharing, and ragged batches.
- **Hardware:** CUDA FlashAttention-2, Apple Metal fused attention, and split-K FlashDecoding.
- **PyTorch-to-Rust bridge:** train any of 23 sequence modules in PyTorch, save one `.safetensors` file, and load it in Rust with zero-copy memory mapping in two lines.
- **AutoTransformer Studio:** a drag-and-drop model builder that exports Google Colab notebooks, plus an interactive explorer of 42 attention mechanisms.

## Results

- **Parity with PyTorch:** 124 of 124 test cases pass against the reference PyTorch packages, with typical differences of about 1e-7 relative to the output.
- **Speed:** at 4,096 tokens on CPU, causal linear attention runs in **160.9 ms**, compared with 2,237.2 ms in PyTorch (**13.9× faster**). Exact grouped-query attention matches PyTorch with MKL (97.2 ms vs. 93.6 ms at 1,024 tokens).
- **Testing:** 170 tests, including causality, mask invariance, SE(3) equivariance, mixed precision (F16/BF16), and finite-difference gradient checks. None of them need Python.

## Related work

[timm.cpp](../1_timm_cpp/) does the same for vision models in C++.
