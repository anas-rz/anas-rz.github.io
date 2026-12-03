---
layout: page
title: "Keras-SciML: Scientific Machine Learning"
description: "Fourier Neural Operators, DeepONet, PINN, and PINO with differentiable PDE operators and physics losses, tested on 3 backends and 3 Python versions."
importance: 8
category: "ML Systems"
related_publications: false
---

<!-- prettier-ignore-start -->
> **At a glance:** Neural operators and physics-informed networks for Keras 3, so a scientific ML model is written once and runs on TensorFlow, PyTorch, or JAX.
{: .block-tip }
<!-- prettier-ignore-end -->

**Stack:** Python, Keras 3, TensorFlow, PyTorch, JAX, NumPy  
**Code:** [github.com/anas-rz/keras-sciml](https://github.com/anas-rz/keras-sciml)

---

## What I built

- **4 model families:** **Fourier Neural Operators (FNO1D/FNO2D), DeepONet, PINN, and PINO** for operator learning and physics-informed modeling.
- **Differentiable physics:** reusable spectral convolution and Fourier feature layers, plus finite-difference **gradient, Laplacian, divergence, and curl** operators with boundary handling.
- **Physics losses:** residual, boundary, and conservation losses.
- **Scientific data workflows:** **Burgers, Poisson, Darcy flow, and sea-surface temperature**.

## Engineering quality

- Reference parity tests, API and serialization smoke tests, and synthetic learning tests.
- CI across **3 backends × 3 Python versions (9 combinations)**.

## Related work

Pairs with [Keras-Climate](../4_keras_climate/) for Earth-observation models and with [DeepTrAnS](../10_deeptrans/) for time-series modeling.
