---
layout: page
title: "K3Node: Graph Neural Networks on Any Backend"
description: "Matches the full PyTorch Geometric public API on TensorFlow, PyTorch, and JAX: 65+ conv layers, 5 pretrained foundation models, and 700+ tests per backend."
importance: 4
category: "ML Systems"
related_publications: false
---

<!-- prettier-ignore-start -->
> **At a glance:** Write a graph neural network once and run it on TensorFlow, PyTorch, or JAX, with the same API as PyTorch Geometric and **700+ tests per backend**.
{: .block-tip }
<!-- prettier-ignore-end -->

**Stack:** Keras 3, PyTorch, TensorFlow, JAX, Python  
**Code:** [github.com/anas-rz/k3-node](https://github.com/anas-rz/k3-node)

---

## The problem

PyTorch Geometric is the standard graph learning library, but it only runs on PyTorch. Teams on TensorFlow or JAX either rewrite models or go without.

## What I built

**K3Node** matches **the full public API of PyTorch Geometric (PyG)** and runs on **TensorFlow, PyTorch, and JAX** with GPU and TPU acceleration through Keras 3.

- **65+ convolution layers**, including `GCNConv`, `GATv2Conv`, `TransformerConv`, `GPSConv`, `PNAConv`, `SchNet`, `DimeNetPlusPlus`, and `ViSNet`.
- **26 aggregation operators** (SetTransformer, GraphMultisetTransformer, Set2Set, DeepSets, LSTMAggregation), **31 pooling operators** (TopK, SAG, ASAP, and Edge coarsening; 3D voxel and k-NN pooling), and **11 normalization layers**.
- **5 pretrained foundation models with weight converters:** **GraphMAE2**, **Graphormer** (2D and 3D), **GraphGPS**, **GROVER**, and **Mole-BERT**.
- **5 knowledge-graph embedding models** (`TransE`, `RotatE`, `DistMult`, `ComplEx`, `KGTripletLoader`), 46 high-level GNN models, 19 data structures, and 26 mini-batch samplers (`NeighborLoader`, `ClusterLoader`, `GraphSAINTSampler`).

## Testing

- **700+ unit tests per backend**, plus weight-learning tests and numerical parity tests against PyG reference checkpoints.
- **90+ Colab example notebooks**, free to run.
