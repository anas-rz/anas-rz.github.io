---
layout: page
title: "Keras-Proba: Uncertainty for Keras 3"
description: "Calibrated probabilities, error bars, and conformal prediction sets with a provable coverage guarantee for any Keras 3 model, on TensorFlow, JAX, and PyTorch. 200+ tests per backend."
importance: 6
category: "ML Systems"
related_publications: false
---

<!-- prettier-ignore-start -->
> **At a glance:** Lets a Keras 3 model say **"I'm not sure"**. Conformal intervals that contain the truth **at least 90% of the time** can be added to an already-trained model in **three lines**, with no retraining. Checked for numerical parity against Google's TensorFlow Model Garden and TensorFlow Probability with **200+ tests on each backend**.
{: .block-tip }
<!-- prettier-ignore-end -->

**Stack:** Python, Keras 3, TensorFlow, PyTorch, JAX, NumPy  
**Code:** [github.com/anas-rz/keras-proba](https://github.com/anas-rz/keras-proba) · **Docs:** [anas-rz.github.io/keras-proba](https://anas-rz.github.io/keras-proba/) · **Install:** `pip install keras-proba` ([PyPI](https://pypi.org/project/keras-proba/))

---

## The problem

A standard neural network answers every input with the same confidence, including inputs unlike anything it was trained on. In medicine, finance, or forecasting, a confident wrong answer costs more than an honest "I don't know".

## What I built

```python
conformal = keras_proba.postprocessing.SplitConformalRegressor(alpha=0.1)
conformal.fit(y_cal, model.predict(x_cal))
lower, upper = conformal.predict_interval(model.predict(x_test))  # contains the truth >= 90% of the time
```

A drop-in library of Keras layers, losses, metrics, and callbacks. You keep using `compile`, `fit`, and `save`. Adoption is gradual: each step adds more uncertainty awareness.

| Step                              | Effort                    | What you get                                                      | Tools                                                                                                                                 |
| --------------------------------- | ------------------------- | ----------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| **1. Measure**                    | Minutes                   | How over- or under-confident the model is                         | `ExpectedCalibrationError`, `BrierScore`, Brier decomposition                                                                         |
| **2. Fix after training**         | Minutes, no retraining    | Calibrated probabilities; intervals and sets with proven coverage | `TemperatureScaling`, `SplitConformalRegressor`, `SplitConformalClassifier` (adaptive sets)                                           |
| **3. Predict a distribution**     | Swap the output layer     | A noise level per input; multi-modal targets                      | `GaussianHead`, `MixtureGaussianHead` with negative log-likelihood losses                                                             |
| **4. Uncertainty-aware networks** | Swap or wrap a few layers | Uncertainty that grows away from the training data                | SNGP (spectral normalization + random-feature Gaussian process); Bayesian Dense and Conv1D/2D/3D layers (Flipout, reparameterization) |

## Engineering quality

- **200+ tests on each backend** (TensorFlow, JAX, PyTorch), in three groups:
  - **Parity:** the same weights and random draws are fed to the reference implementations (Model Garden, TensorFlow Probability, PyTorch, SciPy), and outputs must match.
  - **Training:** on real fits, each method has to deliver what it promises: higher uncertainty out of distribution, better calibration, and the theoretical conformal coverage.
  - **Serialization:** every layer, loss, and metric survives `model.save` and `load_model`.
- **Found and fixed bugs in the references:** TFP's Brier decomposition can be off by up to 0.39, its local reparameterization layer returns NaN gradients on all-zero inputs, and Model Garden's GP layer crashes on some output combinations. Each fix has its own test.
- **Exact conformal quantiles:** uses the exact order statistic, so coverage is neither under- nor over-stated.
- **Research-grounded:** SNGP (NeurIPS 2020), Flipout (ICLR 2018), temperature scaling (ICML 2017), adaptive prediction sets (NeurIPS 2020).

## Real-data examples

End-to-end Colab notebooks on **Jena climate, ERA5, California housing, Fashion-MNIST, and MNIST**, covering:

- probabilistic and Bayesian forecasting;
- mixture density networks;
- SNGP out-of-distribution detection;
- a Bayesian CNN;
- temperature scaling;
- conformal prediction sets and intervals.

One notebook adds probabilistic forecasts to a **pre-trained FourCastNet** global weather model from [Keras-Climate](../4_keras_climate/) without any training.

## Related work

Part of my multi-backend Keras 3 ecosystem with [K3Node](../2_k3node/), [K3IM](../3_k3im/), [Keras-Bio](../14_keras_bio/), and [Keras-SciML](../15_keras_sciml/). [ForensiX](../13_forensix/) uses conformal calibration for its detectors too.

This project is part of my work on [reliable machine learning](../../reliable-ml/): uncertainty quantification, calibration, testing, and debugging of ML systems.
