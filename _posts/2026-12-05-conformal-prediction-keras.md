---
layout: post
title: "Conformal Prediction in Keras: Error Bars With a Guarantee"
date: 2026-12-05
description: "Add prediction intervals and prediction sets with guaranteed coverage to any trained Keras 3 model in a few lines, without retraining, using split conformal prediction and keras-proba."
related_posts: false
toc:
  sidebar: left
---

A trained regressor gives you one number per input. It doesn't tell you whether the number is reliable to within ±0.1 or ±10, and a classifier's softmax probabilities are often overconfident. **Conformal prediction** fixes both problems after training. It wraps any model and returns intervals or label sets that contain the truth with a probability you choose, such as 90%.

This post shows how it works and how to add it to a Keras 3 model with [keras-proba](https://github.com/anas-rz/keras-proba), my open-source uncertainty library for TensorFlow, JAX, and PyTorch.

## The idea in three steps

Split conformal prediction needs only a trained model and a **held-out calibration set** that the model never saw during training.

1. Compute a _nonconformity score_ for each of the $n$ calibration examples: how wrong the model was. For regression, this is the absolute residual $\lvert y - \hat{y} \rvert$.
2. Take $\hat{q}$, the $k$-th smallest score, where $k = \lceil (n + 1)(1 - \alpha) \rceil$.
3. For a new input, return every answer whose score is at most $\hat{q}$. For regression, that is the interval $\hat{y} \pm \hat{q}$.

If calibration and test data come from the same distribution, the result contains the true answer with probability **at least $1 - \alpha$, for any model**. That holds whether the model is a linear model, a CNN, or a transformer, with no assumptions about its accuracy.

## Regression: intervals in a few lines

```python
from keras_proba import postprocessing

conformal = postprocessing.SplitConformalRegressor(alpha=0.1)
conformal.fit(y_cal, model.predict(x_cal))
# The interval contains the truth at least 90% of the time.
lower, upper = conformal.predict_interval(model.predict(x_test))
```

You don't retrain or change the architecture. Fitting takes seconds on the calibration set. To check the guarantee on your own data:

```python
# One value per output dimension, each about 0.9.
coverage = postprocessing.interval_coverage(y_test, lower, upper)
```

### Adaptive intervals

Absolute residuals give every input the same width. If the model also predicts a noise level, for example with a `GaussianHead`, pass it as `scale`. The score becomes the normalized residual $\lvert y - \hat{y} \rvert / \sigma$, and the intervals become narrow where the data is clean and wide where it's noisy:

```python
conformal = postprocessing.SplitConformalRegressor(alpha=0.1)
conformal.fit(y_cal, mean_cal, scale=scale_cal)
lower, upper = conformal.predict_interval(mean_test, scale=scale_test)
```

## Classification: prediction sets

For a classifier, conformal prediction returns a **set** of plausible labels instead of a single guess. A confident prediction gives a set of one label. An ambiguous input gives a larger set, and that is the model saying "I'm not sure".

```python
conformal = postprocessing.SplitConformalClassifier(alpha=0.1, score="aps")
conformal.fit(y_cal, model.predict(x_cal))
# Boolean array of shape (n, num_classes): True marks labels in the set.
sets = conformal.predict_set(model.predict(x_test))
```

The `"aps"` score (adaptive prediction sets) makes set sizes grow with the model's uncertainty about each input. The default `"lac"` score gives the smallest sets on average.

## Things to get right

- **Keep the calibration set separate.** Scores computed on training data are too optimistic, and the guarantee no longer holds.
- **The guarantee is on average.** 90% coverage holds over all test inputs together, not separately for every subgroup. If you need coverage per group, calibrate per group.
- **Distribution shift breaks it.** The guarantee assumes calibration and test data are exchangeable. Recalibrate when your data changes.
- **Use the exact quantile.** keras-proba uses the exact $k$-th order statistic. The common shortcut `numpy.quantile(scores, k / n, method="higher")` picks a larger score and over-covers.

## Try it

```bash
pip install "keras-proba[jax]"   # Or [torch], [tensorflow].
```

The [documentation](https://anas-rz.github.io/keras-proba/) includes runnable Colab notebooks on real data. One adds calibrated forecast intervals to a pre-trained FourCastNet weather model without any training.

For more on how I make ML systems trustworthy in production, see [reliable ML]({{ '/reliable-ml/' | relative_url }}).
