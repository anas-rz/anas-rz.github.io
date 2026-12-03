---
layout: page
title: "DeepTrAnS: Anomaly Detection for Server Telemetry"
description: "Unsupervised anomaly detection for server telemetry with 99.81% F1, ahead of TranAD, DAGMM, and OmniAnomaly (ICSC 2025)."
importance: 6
category: "Research"
related_publications: true
---

<!-- prettier-ignore-start -->
> **At a glance:** Catches server anomalies without labelled incidents: **99.88% precision, 99.73% recall, and 99.81% F1** on real-world server telemetry.
{: .block-tip }
<!-- prettier-ignore-end -->

**Stack:** Python, PyTorch, MLP-Mixer, time-series processing, AIOps  
**Venue:** 5th Intelligent Cybersecurity Conference (ICSC 2025)  
**DOI:** [10.1109/ICSC65596.2025.11139978](https://doi.org/10.1109/ICSC65596.2025.11139978)  
**Authors:** **Muhammad Anas Raza**, Mohammad Wardat, Anyi Liu

---

## The problem

Server telemetry (CPU, memory, I/O, network) is high-dimensional and full of correlated signals. Labelled anomalies are rare, so supervised detectors have little to learn from.

## What I built

**DeepTrAnS** is an unsupervised anomaly detector based on MLP-Mixer. It uses a two-phase reconstruction strategy to learn what normal behaviour looks like, then flags anything that departs from it.

## Results (real-world server telemetry)

| Model                | F1-score   |
| -------------------- | ---------- |
| **DeepTrAnS (mine)** | **99.81%** |
| TranAD               | 96.04%     |
| DAGMM                | 93.99%     |
| OmniAnomaly          | 90.36%     |
| MERLIN               | 38.42%     |

DeepTrAnS also reached **99.88% precision**, **99.73% recall**, and **99.86% AUC**.
