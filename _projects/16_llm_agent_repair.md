---
layout: page
title: "SelfHeal, RAGFix & TransBug: Repairing AI Code"
description: "Automated repair for LLM agents and deep learning code: 16.21% higher repair rate than SWE-Agent (EASE 2026), +11.0% for Llama 3-8B on HumanEvalFix (IEEE BigData 2024)."
importance: 4
category: "Research"
related_publications: true
---

<!-- prettier-ignore-start -->
> **At a glance:** Three papers on one question: when AI-built software breaks, can we find and fix the bug automatically? Each answer comes with a benchmark and a measured gain.
{: .block-tip }
<!-- prettier-ignore-end -->

**Stack:** Python, LLMs, RAG, Transformers, Knowledge Graphs  
**Venues:** EASE 2026 (CORE A) · IEEE BigData 2024 (×2)

---

## SelfHeal: repairing bugs in LLM agents (EASE 2026)

_N. Islam, **M. A. Raza**, M. Wardat. [arXiv:2604.17699](https://arxiv.org/abs/2604.17699)_

- The **first large-scale empirical study** of bug-fix patterns in LLM agents, drawn from Stack Overflow, GitHub, and the Hugging Face Forums.
- **AgentDefect**, the first benchmark of **37 executable runtime bugs** in LLM agents, each with a test suite.
- A dual-agent repair framework (a Fix Agent and a Critic Agent) that combines internal fix rules with external search.
- **Result:** repair rate **21.72% higher than the baseline** and **16.21% higher than SWE-Agent**, using Gemini 3 Pro.

## RAGFix: code repair with Stack Overflow knowledge (IEEE BigData 2024, 24 citations)

_E. Mansur, J. Chen, **M. A. Raza**, M. Wardat. [DOI: 10.1109/bigdata62323.2024.10825785](https://doi.org/10.1109/bigdata62323.2024.10825785)_

- Retrieval-augmented code repair over question-and-answer knowledge graphs built on the fly from Stack Overflow posts.
- **Result on HumanEvalFix (Python):** Llama 3-8B went from **53.6% to 64.6% (+11.0%)**, and Llama 3-70B from **72.5% to 78.0%**.

## TransBug: diagnosing bugs in neural networks (IEEE BigData 2024)

_A. H. Ayantayo, J. Chen, **M. A. Raza**, M. Wardat. [DOI: 10.1109/bigdata62323.2024.10825382](https://doi.org/10.1109/bigdata62323.2024.10825382)_

- Pairs pre-trained code transformers (PLBART, CodeBERT, GraphCodeBERT) with deep learning classifiers.
- **Result:** **81% accuracy** on binary bug detection and **91% accuracy** on multi-class bug diagnosis (PLBART + CNN-LSTM).

## Mentoring behind the papers

RAGFix and TransBug were led by undergraduates I mentored, and SelfHeal by a Ph.D. student I mentor. All three became peer-reviewed publications.

This project is part of my work on [reliable machine learning](../../reliable-ml/): uncertainty quantification, calibration, testing, and debugging of ML systems.
