---
layout: page
title: "ForensiX: Media Forensics Platform"
description: "41 models for deepfake images, video, cloned voices, and forged KYC documents behind one API, with C2PA provenance, calibrated verdicts, fairness audits, and signed evidence reports."
importance: 2
category: "ML Systems"
related_publications: false
---

<!-- prettier-ignore-start -->
> **At a glance:** Detects deepfakes, voice clones, face swaps, and forged KYC documents, and turns the result into a decision a fraud team can act on: calibrated, audited for fairness, checked for provenance, and exported as a signed report.
{: .block-tip }
<!-- prettier-ignore-end -->

**Stack:** Python, PyTorch, Hugging Face Transformers, timm, OpenCV, MediaPipe, FastAPI, WebSockets, C2PA, AudioSeal, PEFT/LoRA, WebGPU/WASM, Redis, Prometheus, OpenTelemetry, Docker, Kubernetes, GitHub Actions, AWS, Google Cloud, Azure  
**Code:** [github.com/anas-rz/ForensiX](https://github.com/anas-rz/ForensiX) · **Docs:** [anas-rz.github.io/ForensiX](https://anas-rz.github.io/ForensiX/) · **Try it:** [Colab notebook](https://colab.research.google.com/github/anas-rz/ForensiX/blob/main/notebooks/ForensiX_Get_Started.ipynb) · MIT license  
**Dates:** Sep 2026 to present

---

## The problem

Fraud, KYC, and trust & safety teams face AI-generated images, cloned voices, face-swapped video, and forged documents every day. Commercial detection APIs are expensive and require sending biometric data to a third party. Open-source detectors are research code: each has its own API, many carry non-commercial weights, and almost none say how often they raise false alarms.

## What I built

An open-source forensics platform (~38K lines of Python) with **41 models in 10 families** behind one Python API, one REST endpoint, and live WebSocket streams:

```python
import forensix
forensix.load(name).predict(file)   # or POST /v1/detect, WS /v1/stream/audio
```

- **Image, video, audio, and audio-visual detectors:** parity-checked against their upstream implementations, including Kaggle DFDC winning solutions. Every bundled weight is cleared for commercial use.
- **Provenance:** verifies **C2PA Content Credentials** (with perceptual soft-binding that survives WhatsApp re-encoding), Meta AudioSeal and Stable Diffusion watermarks, and metadata.
- **Personal deepfake detectors:** **ForensiX Studio** trains a ~10 KB face, voice, or face-and-voice model for one person **in the browser** (WebGPU/WASM) from a 5-second webcam or microphone clip. Nothing is uploaded.
- **Calibrated decisions:** **split conformal prediction** sets a guaranteed false-alarm budget, and an explicit `unsure` verdict with a plain-English reason replaces guesses when evidence is weak or conflicting. There are 5 policy presets (`kyc_strict`, `newsroom_verify`, `trust_and_safety`, `contact_center_fraud`, and `default`).
- **Evidence that holds up:** pixel-level manipulation heatmaps, structural PDF forgery checks for KYC documents, and **HMAC-SHA256 signed reports** in JSON-LD, HTML, and Markdown.
- **Real-world robustness:** a test suite that re-encodes media the way WhatsApp, Instagram, X, and phone lines do, plus tracking that attributes results to individual faces in multi-face video.
- **Governance:** fairness reports by **skin tone, age, and gender**, a human review queue, role-based API keys, and JSONL audit logs.
- **Adaptation:** fine-tune image, audio, and face-video detectors on your own data, including **LoRA (PEFT)** adapters of a few megabytes.
- **Production deployment:** request batching, a Redis cache, Prometheus metrics, OpenTelemetry tracing, and a web console. One-command deploys to Docker, Kubernetes, **AWS (ECS/EKS), Google Cloud (Cloud Run/GKE), and Azure (Container Apps/AKS)**, on CPU or GPU.

## Results

All 41 models are measured on **12 public benchmarks (43 results)** with 95% confidence intervals, recomputed from raw per-item scores.

| Task                                            | Benchmark                        | Best result                                                        |
| ----------------------------------------------- | -------------------------------- | ------------------------------------------------------------------ |
| Video face swaps                                | SDFVD, 106 clips                 | **AUC 0.956** [0.919, 0.983]                                       |
| Cloned and synthetic speech                     | ASVspoof 2019 LA, 2,001 trials   | **EER 0.0%** [0.0, 0.2]                                            |
| Personal face model, trained on real media only | SDFVD, 53 people                 | **AUC 0.989**; catches 100% of face swaps at a 5% false-alarm rate |
| Spoofing-aware speaker verification             | ASVspoof 2019 LA, 102,579 trials | **SASV-EER 1.9%**                                                  |
| Pixel-level splice localization                 | ForensiX splice suite            | **0.973 pixel AUC**, 19 ms per image                               |
| Forged KYC PDFs                                 | ForensiX structural PDF suite    | **AUC 1.000**, 0.4 ms per PDF                                      |

The leaderboard also reports where detectors fall short, such as a high false-alarm rate before calibration. **250+ automated tests**, a documentation site, and a Colab notebook ship with the code.

## Why it matters

ForensiX builds on my peer-reviewed deepfake research ([RuleBoost, Multimodaltrace, and HolisticDFD](../9_ruleboost_deepfake/)). It takes that research to a system that a KYC, fraud, or trust & safety team can run on its own infrastructure.

This project is part of my work on [reliable machine learning](../../reliable-ml/): uncertainty quantification, calibration, testing, and debugging of ML systems.
