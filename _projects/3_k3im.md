---
layout: page
title: "K3IM: Keras 3 Image Models"
description: "50+ vision and spatiotemporal architectures for 1D, 2D, and 3D data, implemented from scratch for TensorFlow, PyTorch, and JAX."
img: assets/img/k3im.png
importance: 5
category: "ML Systems"
related_publications: false
---

<!-- prettier-ignore-start -->
> **At a glance:** **50+ vision architectures** for signals, images, volumes, and video. Pick a model and pick a backend; the code does not change.
{: .block-tip }
<!-- prettier-ignore-end -->

**Stack:** Keras 3, PyTorch, TensorFlow, JAX, Python  
**Code:** [github.com/anas-rz/k3im](https://github.com/anas-rz/k3im)

---

## What I built

**K3IM** is an open-source model library for **Keras 3** that covers **1D signals, 2D images, 3D volumes, and spatiotemporal video** on **TensorFlow, PyTorch, and JAX**. Every architecture below was implemented from scratch.

### Vision Transformers and attention

- **CaiT (Class-Attention in Image Transformers):** LayerScale and dedicated class-attention stages.
- **Compact Convolutional Transformer (CCT):** 1D, 2D, and 3D versions for small datasets.
- **CrossViT and DeepViT:** dual-branch multi-scale token fusion and re-attention.
- **SimpleViT:** with FFT, register tokens, and patch dropout.
- **Swin Transformer:** hierarchical shifted-window attention.
- **TokenLearner:** adaptive token reduction for high-resolution images and video.

### All-MLP and hybrid models

- **MLP-Mixer (1D, 2D, 3D)**, with pretrained weight downloaders.
- **gMLP (1D, 2D, 3D)** with Spatial Gating Units.
- **ConvMixer (1D, 2D, 3D)**.

### Fourier and modulation models

- **FNet:** replaces self-attention with a 2D FFT.
- **FocalNet:** focal modulation for local and global context.
- **External Attention Network (EA-Net, 1D/2D/3D):** attention with linear complexity.
