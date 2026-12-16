---
layout: post
title: "Prithvi, FourCastNet and ClimaX in Keras 3: Climate and Satellite Deep Learning on TensorFlow, JAX or PyTorch"
date: 2026-12-14
seo_title: "Prithvi, FourCastNet & ClimaX in Keras 3 (TensorFlow, JAX)"
description: "Load NASA/IBM Prithvi, FourCastNet, ClimaX, Pangu-Weather and other climate and Earth-observation models in Keras 3 with real pretrained weights, and fine-tune them on Sentinel-2 using TensorFlow, JAX or PyTorch."
keywords: "Prithvi Keras, Prithvi TensorFlow, Prithvi JAX, FourCastNet Keras, ClimaX TensorFlow, Pangu-Weather Keras, TorchGeo TensorFlow, TorchGeo Keras, geospatial foundation model, satellite image segmentation Keras, Sentinel-2 deep learning, EuroSAT Keras, weather forecasting deep learning, precipitation nowcasting ConvLSTM, PatchTST Keras, keras-climate, Keras 3, Muhammad Anas Raza"
related_posts: false
toc:
  sidebar: left
---

The strongest climate and Earth-observation models of the last few years, from NASA/IBM's **Prithvi** to NVIDIA's **FourCastNet**, Microsoft's **ClimaX** and Huawei's **Pangu-Weather**, were released as PyTorch research code. If your team works in TensorFlow, JAX or Keras, using one has meant rewriting the architecture from the paper, converting the checkpoint by hand and hoping the numbers still match.

I built [keras-climate](https://github.com/anas-rz/keras-climate) to remove that step. It ports these models to **Keras 3** with their **real pretrained weights**, checks each port against the original PyTorch implementation, and gives you a plain `keras.Model` that runs on **TensorFlow, JAX or PyTorch**. This post shows how to load Prithvi in a few lines, fine-tune it, and use the rest of the library for weather forecasting, satellite segmentation and geospatial data. For an overview of the problems these models solve, see my [guide to deep learning for climate and Earth observation](/blog/2026/deep-learning-climate-earth-observation/).

## What keras-climate includes

- **Geospatial foundation models:** Prithvi (EO-1.0 100M and EO-2.0 300M), Clay, CROMA (SAR + optical) and AnySat.
- **Weather and climate models:** FourCastNet, ClimaX, Pangu-Weather, Earthformer, MetNet / MetNet-2 and a ConvLSTM nowcaster.
- **Remote sensing:** UNet, DeepLabV3+, SegFormer, SatMAE, Scale-MAE, RingMo, SSL4EO-S12 and SatCLIP.
- **Time-series forecasting:** PatchTST, TimesNet, TFT, DLinear, N-BEATS, Informer and Autoformer.
- **Neural operators:** AFNO, the token mixer behind FourCastNet.
- **A TorchGeo port for Keras:** 190+ geospatial datasets, tile samplers, spectral-index and SAR transforms, and losses.

In total there are 26 architectures and 15 one-line loaders for publicly hosted checkpoints.

## Install

```bash
pip install keras-climate
pip install tensorflow   # or "jax[cpu]", or torch
```

Pick the backend with the `KERAS_BACKEND` environment variable (`tensorflow`, `jax` or `torch`) before importing Keras. The loaders read the original PyTorch checkpoints, so `torch` must be installed when you download weights, even if you then train on JAX or TensorFlow.

## Load NASA/IBM Prithvi in Keras

Prithvi is a ViT masked autoencoder that NASA and IBM pretrained on Harmonized Landsat-Sentinel (HLS) imagery. It takes a short time series of 6-band multispectral images, typically 3 time steps, and is used for tasks such as flood mapping, burn-scar detection and crop classification.

```python
import os
os.environ["KERAS_BACKEND"] = "jax"   # or "tensorflow" / "torch"

import numpy as np
from keras_climate.weights.pretrained import prithvi_eo_100m

encoder, report = prithvi_eo_100m()
print(len(report["matched"]), "weights loaded")   # 150 weights loaded

# (batch, time steps, height, width, bands)
x = np.random.rand(1, 3, 224, 224, 6).astype("float32")
tokens = encoder(x)
print(tokens.shape)   # (1, 589, 768)
```

The output is one class token plus 196 patch tokens for each of the 3 time steps, each a 768-dimensional embedding. The checkpoint is downloaded once from IBM–NASA's Hugging Face release and cached.

Every loader returns a **report** alongside the model. It lists each weight that was matched, each weight missing from the checkpoint and each checkpoint key that went unused. A partly loaded model is never returned silently, which matters when a wrong mapping would otherwise give you plausible but meaningless features.

## Fine-tune Prithvi for your own task

Because the encoder is an ordinary Keras layer, adding a task head is standard Keras. This example freezes Prithvi and trains a small land-cover classifier on top:

```python
import keras
from keras import layers

encoder.trainable = False

inputs = keras.Input(shape=(3, 224, 224, 6))
x = encoder(inputs)
x = layers.GlobalAveragePooling1D()(x)
outputs = layers.Dense(4, activation="softmax")(x)
model = keras.Model(inputs, outputs)

model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"],
)
# model.fit(train_data, validation_data=val_data, epochs=10)
```

Train the head first, then set `encoder.trainable = True` and continue at a much lower learning rate (for example `1e-5`) so the pretrained features are adapted rather than overwritten. The same pattern works for the other encoder checkpoints, such as `prithvi_eo_v2_300m`, `croma_base` and `scalemae_vitlarge_fmow`.

For a full walkthrough with real data, the [fine-tuning notebook](https://colab.research.google.com/github/anas-rz/keras-climate/blob/master/examples/03_finetune_pretrained_model.ipynb) adapts a self-supervised **Sentinel-2** ResNet-50 (`ssl4eo_resnet50_moco`) to **EuroSAT** land-cover classification on a free Colab GPU.

## Weather forecasting models: FourCastNet, ClimaX and Pangu-Weather

The weather models load the same way:

```python
from keras_climate.weights.pretrained import (
    fourcastnet_backbone,   # NVIDIA's official release
    climax_1_40625deg,      # Microsoft's official ClimaX checkpoint
    pangu_weather_24,       # Huawei's 24-hour model
)
```

- **FourCastNet** uses AFNO, a Fourier-based token mixer, to forecast the next 6-hour ERA5 atmospheric state; longer forecasts come from rolling it forward.
- **ClimaX** is a foundation model for weather and climate trained on CMIP6 and ERA5, with a separate patch embedding per variable and a lead-time embedding for multiple forecast horizons.
- **Pangu-Weather** is a 3D Earth-Specific Transformer for global medium-range forecasting. Its weights are licensed **CC BY-NC-SA 4.0, for non-commercial use only**.

Check each checkpoint's licence before commercial use. The [coverage table](https://anas-rz.github.io/keras-climate/pretrained-weights/) lists, model by model, whether a loader is an exact match, a backbone only or a stand-in.

## Precipitation nowcasting with ConvLSTM

For short-range radar or precipitation forecasting, `ConvLSTMNowcaster` predicts the next frames from a sequence of past frames:

```python
from keras_climate.weather import ConvLSTMNowcaster

nowcaster = ConvLSTMNowcaster(input_shape=(10, 64, 64, 1), pred_steps=10)
# 10 past radar frames in, 10 future frames out: (batch, 10, 64, 64, 1)
```

## Satellite image segmentation and climate time series

You can also build any architecture from scratch and train it with `model.fit`:

```python
from keras_climate.remote_sensing import UNet
from keras_climate.forecasting import PatchTST

# Land-cover segmentation from RGB + near-infrared bands
seg = UNet(input_shape=(256, 256, 4), num_classes=5)

# 336 past steps of 7 climate variables in, 96 future steps out
forecaster = PatchTST(seq_len=336, pred_len=96, num_channels=7)
```

## A TorchGeo alternative for TensorFlow and JAX

[TorchGeo](https://github.com/microsoft/torchgeo) is the standard data library for geospatial deep learning, but it is tied to PyTorch. `keras_climate.datasets` and `keras_climate.samplers` port it to Keras: over 190 datasets (EuroSAT, xBD, Vaihingen, UC Merced and many more), geospatial samplers for cutting tiles from large rasters, and transforms for spectral indices and SAR. Each dataset returns samples as `{"image": ..., "label": ...}` dictionaries, the same convention TorchGeo uses.

## How the ports are checked

A ported model is only useful if it gives the same numbers as the original. In keras-climate:

- Real checkpoints are loaded and their outputs compared with the original PyTorch forward pass. The AnySat port, for example, matches to about 1e-6.
- Models with no public checkpoint are tested against a PyTorch reference implementation of the same architecture.
- About 1,090 tests run in CI on each of TensorFlow, JAX and PyTorch.
- The limits are written down. For example, Prithvi is encoder only, and the "-TL" (temporal and location) Prithvi variants are not yet supported.

You also avoid lock-in. The models are standard `keras.Model` objects saved as standard `.weights.h5` files, so they keep working if you stop using the library.

This kind of numerical parity testing is a large part of how I approach [reliable machine learning](/reliable-ml/).

## FAQ

### Can I use Prithvi with TensorFlow or JAX?

Yes. `prithvi_eo_100m()` and `prithvi_eo_v2_300m()` load IBM–NASA's official checkpoints into a Keras 3 model, which runs on TensorFlow, JAX or PyTorch. PyTorch is needed only to read the checkpoint file.

### Is there a TorchGeo equivalent for TensorFlow or Keras?

keras-climate includes a Keras port of TorchGeo's datasets, samplers and transforms, so the same geospatial data pipeline works with TensorFlow and JAX.

### Can I run FourCastNet or ClimaX outside PyTorch?

Yes. `fourcastnet_backbone()` and `climax_1_40625deg()` load the official released weights into Keras models that run on any Keras 3 backend.

### Is keras-climate affiliated with NASA, IBM, NVIDIA, Microsoft or Huawei?

No. It is an independent open-source project that ports their published weights. Each checkpoint keeps its original licence.

## Try it

- **Code:** [github.com/anas-rz/keras-climate](https://github.com/anas-rz/keras-climate)
- **Documentation:** [anas-rz.github.io/keras-climate](https://anas-rz.github.io/keras-climate/)
- **Colab notebooks:** [quick start](https://colab.research.google.com/github/anas-rz/keras-climate/blob/master/examples/01_quickstart.ipynb), [pretrained inference](https://colab.research.google.com/github/anas-rz/keras-climate/blob/master/examples/02_pretrained_inference.ipynb) and [Sentinel-2 fine-tuning](https://colab.research.google.com/github/anas-rz/keras-climate/blob/master/examples/03_finetune_pretrained_model.ipynb), with nothing to install

If a port gives you different numbers from the original, please [open an issue](https://github.com/anas-rz/keras-climate/issues). Reports of numerical mismatches are the most useful kind. To add uncertainty estimates to a forecaster built with keras-climate, see my post on [conformal prediction in Keras](/blog/2026/conformal-prediction-keras/).
