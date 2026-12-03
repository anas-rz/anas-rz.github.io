---
layout: page
title: "Keras-Climate & keras-geo"
description: "Earth observation, climate forecasting, and weather nowcasting on any backend, including the NASA/IBM Prithvi geospatial foundation model in Keras 3."
importance: 9
category: "ML Systems"
related_publications: false
---

<!-- prettier-ignore-start -->
> **At a glance:** Satellite segmentation, long-range climate forecasting, radar nowcasting, and the NASA/IBM Prithvi foundation model, all in one Keras 3 library that runs on PyTorch, TensorFlow, or JAX.
{: .block-tip }
<!-- prettier-ignore-end -->

**Stack:** Keras 3, PyTorch, TensorFlow, JAX, Python  
**Code:** [github.com/anas-rz/keras-climate](https://github.com/anas-rz/keras-climate) · **Docs:** [anas-rz.github.io/keras-climate](https://anas-rz.github.io/keras-climate/)

---

## What I built

- **Multispectral remote sensing:** `UNet` and `SegFormer` for 4-band satellite input (RGB + near-infrared).
- **Long-range climate forecasting:** `PatchTST` for multivariate climate variables (for example, a 336-step input and a 96-step forecast across 7 channels).
- **Precipitation nowcasting:** `ConvLSTMNowcaster` for radar and weather data.
- **Geospatial foundation model:** `PrithviClassifier`, which brings the NASA/IBM foundation model into Keras 3.
- **Weight porting:** automated pipelines that move pretrained PyTorch weights into Keras 3 and verify numerical parity.
- **keras-geo:** a multi-backend Keras port of TorchGeo, with ViT weight-conversion tools.

## Related work

[Keras-SciML](../15_keras_sciml/) adds neural operators and physics-informed models, including sea-surface temperature workflows.
