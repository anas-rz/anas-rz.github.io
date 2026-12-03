---
layout: page
title: "RuleBoost & Multimodal Deepfake Forensics"
description: "Best Poster Award at IEEE IJCB 2024 and a 129-citation CVPRW paper: deepfake detectors benchmarked on 100K+ videos, with up to 96.19% AUC."
importance: 2
category: "Research"
related_publications: true
---

<!-- prettier-ignore-start -->
> **At a glance:** A **Best Poster Award** (IEEE IJCB 2024), a **129-citation** CVPR Workshops paper, and a Q1 journal paper. These detectors were benchmarked on **100K+ videos** across DFDC, FaceForensics++, FakeAVCeleb, Celeb-DF, and World Leaders.
{: .block-tip }
<!-- prettier-ignore-end -->

**Stack:** PyTorch, TensorFlow, Vision Transformers, MLP-Mixer, gMLP, FNet, audio-visual fusion, neuro-symbolic AI

---

## RuleBoost: Neuro-Symbolic Deepfake Detection (IEEE IJCB 2024, Best Poster Award)

- Fuses deep perceptual features (gMLP, ViT, TokenLearner) with geometric rules drawn from a vocabulary of facial landmarks.
- **96.19% AUC on the World Leaders dataset (WLDR)** and **95.44% AUC on FaceForensics++**.
- More robust under distorted facial poses and in cross-dataset evaluation.

## Multimodaltrace: Audio-Visual Detection (CVPR Workshops 2023, 129 citations)

- Learns joint facial and acoustic representations to detect manipulated video.
- **92.9% accuracy on FakeAVCeleb**, the state of the art at publication: **3.9% higher** than the previous multimodal ensembles and more than **16% higher** than single-modality baselines.

## HolisticDFD: Efficient Spatiotemporal Detection (Information Sciences 2023, Q1, 45 citations)

- A transformer that fuses spatial, temporal, and spatiotemporal representations at an intermediate stage.
- **92.6% AUC on DFDC** with **3% of the parameters** of competing detectors.

## Lightweight, Interpretable Detection (ICAETA 2021, 12 citations)

- Combines facial landmark dynamics with heart-rate signals (rPPG) to catch face swaps, lip syncs, and puppet-master fakes cheaply. [arXiv:2501.11927](https://arxiv.org/abs/2501.11927)

## Audio forensics and speaker verification (Sensors 2022, 18 citations)

- Showed that face masks drop speaker-verification accuracy from **99% to as low as 69%**, and recovered it to **92%** with PN filtering and acoustic feature fusion. [DOI: 10.3390/s22072638](https://doi.org/10.3390/s22072638)

## Research tooling

- **Deep Forgery Detector:** a modular in-house framework for benchmarking video deepfake detectors across spatial, temporal, and frequency domains.
- **Forensic Examiner:** a framework for evaluating audio spoofing and synthetic-voice detectors, with a Streamlit interface for real-time spectrogram analysis.

This research led to [ForensiX](../13_forensix/), an open-source media forensics platform built for production use.
