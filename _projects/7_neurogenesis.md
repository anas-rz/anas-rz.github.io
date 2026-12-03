---
layout: page
title: "NeuroGenesis: Architecture Search Guided by LLMs"
description: "Neural architecture search that reasons instead of guessing: 4 data modalities, 20 candidate backbones, and results that match or beat AutoKeras and AutoTS in far less search time (IEEE QRS 2026)."
importance: 5
category: "Research"
related_publications: true
---

<!-- prettier-ignore-start -->
> **At a glance:** Neural architecture search that forms and tests hypotheses instead of sampling blindly. Across 8 real datasets, it **matches or beats hand-crafted models and AutoML tools** (AutoKeras, AutoTS) while cutting search time sharply.
{: .block-tip }
<!-- prettier-ignore-end -->

**Stack:** Python, PyTorch, LLMs, AutoML, Neural Architecture Search (NAS)  
**Venue:** IEEE International Conference on Software Quality, Reliability and Security (QRS 2026)  
**Authors:** **Muhammad Anas Raza**, Niful Islam, Mohammad Wardat

---

## The problem

Classic NAS relies on random search, reinforcement learning, or evolution. It burns compute evaluating candidates without any reason to expect them to work.

## What I built

**NeuroGenesis** replaces trial and error with a reasoning loop: an LLM forms a hypothesis about what architecture should work, justifies it, and refines the design iteratively.

- **4 data modalities:** audio, video, images, and multivariate time series.
- **Many task types:** classification, regression, and forecasting across **20 candidate backbones**.
- **Cheap prototyping:** synthetic and toy datasets let it explore designs at almost no cost before training on the full data.

## Results

- Evaluated on **8 large user datasets** and **22 toy datasets**.
- Matches or outperforms hand-crafted models and rigid AutoML frameworks (AutoKeras, AutoTS) while sharply reducing search time.
