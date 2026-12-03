---
layout: page
title: "Keras-Bio: Biological Foundation Models"
description: "Protein and DNA foundation models (ESM-2, ProtT5, DNABERT, HyenaDNA, ESMFold) on TensorFlow, PyTorch, and JAX through Keras 3."
importance: 6
category: "ML Systems"
related_publications: false
---

<!-- prettier-ignore-start -->
> **At a glance:** Biology's best foundation models are written for one framework. Keras-Bio runs them on TensorFlow, PyTorch, and JAX through a single Keras 3 API, with pretrained checkpoints and parity tests.
{: .block-tip }
<!-- prettier-ignore-end -->

**Stack:** Python, Keras 3, TensorFlow, PyTorch, JAX, Hugging Face  
**Code:** [github.com/anas-rz/keras-bio](https://github.com/anas-rz/keras-bio)

---

## What I built

- **5 model families:** **ProtT5** and **ESM-2** for proteins, **DNABERT** and **HyenaDNA** for DNA, and **ESMFold** for 3D protein structure.
- **Sequence tooling:** biological sequence tokenizers, per-residue and pooled protein embeddings, sequence and token classification heads, masked language modeling, and ESM-2 contact prediction.
- **ESMFold from the ground up:** **SE(3) rigid-frame geometry, Invariant Point Attention, triangular attention**, atom14/atom37 coordinate reconstruction, confidence heads (pLDDT, pTM, PAE), and PDB export.
- **Pretrained weights:** checkpoint converters and Hugging Face loading utilities.

## Engineering quality

- Reference numerical parity tests and serialization tests.
- A **3-backend CI matrix** that runs the tests and the quickstart examples on every change.

## Who it's for

BioML and computational biology teams who want protein and genomics models in the same stack as the rest of their ML, on whichever backend they deploy.
