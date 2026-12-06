---
layout: post
title: "Reliable Machine Learning: How I Make ML Systems Trustworthy in Production"
date: 2026-12-05
permalink: /reliable-ml/
seo_title: "Reliable ML & Uncertainty Quantification | Muhammad Anas Raza"
description: "How I make machine learning reliable in production: uncertainty quantification, calibration, conformal prediction, numerical parity testing, ML bug localization and repair, robustness and fairness audits."
related_posts: false
toc:
  sidebar: left
---

A model that scores well on a benchmark can still fail in production. It answers confidently on inputs it has never seen, silently disagrees with the implementation it was ported from, or hides a bug that never crashes. My work makes ML systems **reliable**: they say when they are unsure, they are tested against reference implementations, and when they break, the bug can be found and fixed.

## How I add reliability to an ML product

1. **Measure calibration.** Check whether the model's confidence matches its accuracy, with expected calibration error (ECE) and the Brier score.
2. **Add uncertainty without retraining.** Use temperature scaling for calibrated probabilities, and conformal prediction for intervals and prediction sets with a coverage guarantee.
3. **Build uncertainty into the model** where it matters. Spectral-normalized Gaussian processes (SNGP), Bayesian layers, and distribution-predicting output heads make uncertainty grow away from the training data.
4. **Test against a reference.** Numerical parity tests compare every layer with the original implementation on identical weights and inputs, alongside serialization and real-training tests.
5. **Stress-test for the real world.** Check robustness to compression, re-encoding, and dataset shift, and audit performance across demographic groups.
6. **Monitor and debug.** Detect anomalies in production telemetry, localize faults in model code, and repair them automatically.

## Uncertainty quantification and calibration

- **[Keras-Proba](../projects/19_keras_proba/):** uncertainty quantification for any Keras 3 model on TensorFlow, JAX, and PyTorch.
  - **Conformal prediction:** conformal regression intervals and adaptive prediction sets with provable coverage, added to an already-trained model in three lines.
  - **Calibration:** temperature scaling, expected calibration error, and Brier score decomposition.
  - **Uncertainty-aware models:** SNGP, Bayesian Flipout and reparameterization layers, and Gaussian and mixture density heads.
  - **Open source:** `pip install keras-proba`.
- **[ForensiX](../projects/13_forensix/):** deepfake detection with calibrated decisions.
  - **Split conformal prediction** sets a guaranteed false-alarm budget.
  - An explicit **"unsure" verdict**, with a plain-English reason, replaces a guess when the evidence is weak.

## Testing ML systems: numerical parity and test suites

- **Keras-Proba:** 200+ tests on each backend check parity with TensorFlow Probability and Google's TensorFlow Model Garden. They found real bugs in both references:
  - TensorFlow Probability's Brier decomposition can be off by up to 0.39.
  - Its local reparameterization layer returns NaN gradients on all-zero inputs.
  - Model Garden's Gaussian process layer crashes on some output combinations.
- **[timm.cpp](../projects/1_timm_cpp/):** 106 vision architectures ported from PyTorch to C++. Their outputs match PyTorch with a mean cosine similarity of at least **0.999997**, and quantization is calibrated against output drift.
- **[attention-rs](../projects/18_attention_rs/):** 38+ attention mechanisms in Rust that match PyTorch on **124 of 124** parity tests. A further 170 tests cover causality, mask invariance, equivariance, mixed precision, and gradients.
- **[K3Node](../projects/2_k3node/):** matches the PyTorch Geometric API on three backends, with 700+ tests per backend.

## Finding and fixing bugs in ML and AI code

- **[LocatorGraph](../projects/8_locatorgraph/)** (_Empirical Software Engineering_, Q1): a graph neural network that finds the exact faulty node in deep learning code.
  - **81.54% accuracy** at locating the fault, better than every baseline method tested.
  - **89.46% AUC** at deciding whether a model is buggy, across 152 sequence models.
- **[SelfHeal](../projects/16_llm_agent_repair/)** (EASE 2026):
  - **AgentDefect**, the first benchmark of executable runtime bugs in LLM agents, with 37 bugs.
  - A repair framework with a **16.21% higher repair rate than SWE-Agent**.
- **TransBug** (IEEE BigData 2024): diagnoses bugs in neural networks, with **91% accuracy** on multi-class diagnosis.
- **RAGFix** (IEEE BigData 2024): retrieval-augmented code repair over Stack Overflow knowledge. It raised Llama 3-8B repair accuracy from **53.6% to 64.6%**.

## Robustness, fairness, and monitoring

- **ForensiX:**
  - **Robustness:** a test suite re-encodes media the way WhatsApp, Instagram, X, and phone lines do.
  - **Fairness:** reports by skin tone, age, and gender.
  - **Oversight:** a human review queue and audit logs.
- **[RuleBoost](../projects/9_ruleboost_deepfake/)** (IEEE IJCB 2024, Best Poster Award): neuro-symbolic deepfake detection that stays robust under distorted facial poses and across datasets, with up to **96.19% AUC**.
- **[DeepTrAnS](../projects/10_deeptrans/)** (ICSC 2025): unsupervised anomaly detection for server telemetry with **99.81% F1**.

## Work with me

If your team needs ML that it can trust in production, through calibrated confidence, uncertainty estimates, tested ports, or automated debugging, [email me](mailto:{{ site.data.socials.email }}?subject=Reliable%20ML) or read my [publications](../publications/).
