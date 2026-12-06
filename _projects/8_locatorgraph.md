---
layout: page
title: "LocatorGraph: Finding Bugs in Deep Learning Code"
description: "Graph neural networks that pinpoint the exact faulty node in a model's computation graph: 89.46% AUC on bug identification across 152 sequence models (Empirical Software Engineering 2025)."
importance: 3
category: "Research"
related_publications: true
---

<!-- prettier-ignore-start -->
> **At a glance:** Points to **the exact node** that causes a deep learning bug, with **81.54% accuracy**, better than every baseline fault-localization method tested. Published in a Q1 journal.
{: .block-tip }
<!-- prettier-ignore-end -->

**Stack:** Python, Graph Neural Networks, PyTorch Geometric, AST analysis  
**Journal:** Empirical Software Engineering (Q1), 30(5):119, 2025  
**DOI:** [10.1007/s10664-025-10666-6](https://doi.org/10.1007/s10664-025-10666-6)  
**Authors:** **Muhammad Anas Raza**, Mohammad Wardat

---

## The problem

Bugs in deep learning code rarely crash. They show up as shape mismatches, silent wrong outputs, or models that never converge, and the cause is buried in the dataflow.

## What I built

**LocatorGraph (LG)** converts the code of sequence models (RNNs, LSTMs, GRUs, Transformers, gMLP) into **TraceGraphs**. It then uses a graph neural network to decide whether the model is buggy and to point to the node responsible.

## Results (152 sequence models, buggy and patched)

| Task                           | Result                                                                                  |
| ------------------------------ | --------------------------------------------------------------------------------------- |
| Bug identification             | **89.46% AUC**, **81.34% F1**                                                           |
| Graph-based feature inspection | **91.19% accuracy**, **89.68% F1**                                                      |
| Finding the faulty node        | **81.54% accuracy**, **79.98% F1**; better than all baseline fault-localization methods |

This project is part of my work on [reliable machine learning](../../reliable-ml/): uncertainty quantification, calibration, testing, and debugging of ML systems.
