---
layout: page
title: "timm.cpp: Vision Model Inference in C++"
description: "106 PyTorch/timm vision models running in pure C++ with up to 25.8× faster cold start and 3.4–5.8× smaller weights. No Python at runtime."
importance: 1
category: "ML Systems"
related_publications: false
---

<!-- prettier-ignore-start -->
> **At a glance:** Up to **25.8× faster cold start** than PyTorch, **3.4–5.8× smaller** weights, and **106 architectures** verified to cosine similarity ≥ 0.999997, with no Python at runtime.
{: .block-tip }
<!-- prettier-ignore-end -->

**Stack:** C++17, ggml, GGUF, PyTorch, Python, timm, CMake, Docker, CUDA, Metal, Vulkan  
**Status:** In active development; a tool paper on serverless vision inference is in preparation.

---

## The problem

Serverless functions and edge devices pay for every millisecond of start-up and every megabyte of model. A PyTorch vision model has to start an interpreter, import a framework, and build Python objects before it can classify a single image. For a small model, that can take seconds.

## What I built

`timm.cpp` (`libtimm_cpp`) is a C++ inference engine that runs PyTorch/timm vision models from GGUF files through ggml, with **no Python dependency** at runtime.

- **106 vision architectures ported by hand:** ConvNeXt, ViT/DeiT3, Swin, ResNet, LeViT, EfficientNet, CaiT, HRNet, CrossViT, MobileNetV3/V5, MetaFormer, MLP-Mixer, and more. Each takes 118–258 lines of C++, about **15.5× fewer lines** than the Python reference.
- **`timm-quantize`:** sensitivity-aware mixed-precision quantization (`f16`, `q8_0`, `q4_0`, `q4_k`) that uses Pearson drift calibration on unlabelled data.
- **`timm-server`:** an HTTP inference server in the style of `llama-server`, with a built-in web UI, REST endpoints (`/v1/classify`, `/v1/embeddings`, `/v1/features`), Prometheus `/metrics`, LRU eviction across models (`--max-memory-mb`), and bucketed graph batching (`ggml_gallocr`).
- **Runs on most hardware:** CPU (AVX2, AVX-512, ARM NEON with llamafile sgemm kernels), NVIDIA CUDA (cuBLAS), Vulkan, Apple Metal, Intel SYCL, AMD HIP/ROCm, OpenCL, and Huawei CANN.

## Results

| Metric                                | Result                                                                |
| ------------------------------------- | --------------------------------------------------------------------- |
| Cold start, LeViT                     | **95 ms** vs. 2,453 ms in PyTorch                                     |
| Cold start, ResNet-18                 | **99 ms** vs. 1,667 ms in PyTorch                                     |
| Best cold-start speedup               | **25.8×** (zero-copy POSIX `mmap`)                                    |
| Weight compression                    | **3.4× (Q8_0) to 5.8× (Q4_0)**; ResNet-50 goes from 97 MB to 14–24 MB |
| Agreement with F32 after quantization | **98%+**                                                              |
| Numerical parity with PyTorch         | mean cosine similarity **≥ 0.999997**                                 |

## Who it's for

Teams that serve vision models on serverless platforms, on edge devices, or anywhere the Python start-up cost and footprint are the bottleneck.
