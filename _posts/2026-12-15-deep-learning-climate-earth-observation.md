---
layout: post
title: "Deep Learning for Climate and Earth Observation: A Guide to the Problems, Models and Datasets"
date: 2026-12-15
seo_title: "Deep Learning for Climate & Earth Observation: A Guide"
description: "A practical map of deep learning for climate science and Earth observation: land cover, change detection, flood and wildfire mapping, crop monitoring, weather forecasting, nowcasting, downscaling and climate emulation, with the models, datasets and metrics for each."
keywords: "deep learning for climate, machine learning for climate change, AI for Earth observation, deep learning remote sensing, satellite image classification, land cover classification, change detection, flood mapping deep learning, wildfire burn scar mapping, crop type mapping, building damage assessment, AI weather forecasting, GraphCast, Pangu-Weather, FourCastNet, GenCast, Aurora, NeuralGCM, precipitation nowcasting, statistical downscaling deep learning, climate model emulation, ERA5, WeatherBench 2, EuroSAT, BigEarthNet, xBD, Prithvi, geospatial foundation models, Sentinel-2, SAR, Muhammad Anas Raza"
related_posts: false
toc:
  sidebar: left
---

"Deep learning for climate" covers two fields that look alike but work differently. **Earth observation (EO)** learns from satellite and aerial imagery: what is on the ground and how it changes. **Weather and climate modeling** learns from gridded physical fields such as temperature, wind and pressure: how the atmosphere and oceans evolve. Both use similar architectures, but the data, the evaluation and the ways things go wrong are different.

This guide maps the main problems in both fields. For each one it lists what goes in and comes out, the models people use, the standard datasets and how results are measured. I wrote it while building [keras-climate](https://github.com/anas-rz/keras-climate), a Keras 3 library of climate and Earth-observation models, so I mention where a model or dataset is available there.

## The problems at a glance

<div class="table-responsive" markdown="1">

| Problem                         | Input                    | Output                     | Example models                        | Datasets                       |
| ------------------------------- | ------------------------ | -------------------------- | ------------------------------------- | ------------------------------ |
| Scene classification            | Image patch              | One or more labels         | ResNet, ViT, SatMAE                   | EuroSAT, BigEarthNet, RESISC45 |
| Land cover segmentation         | Image tile               | A class per pixel          | UNet, DeepLabV3+, SegFormer           | LoveDA, DeepGlobe, Potsdam     |
| Change detection                | Two images, same place   | Changed pixels             | Siamese UNet, transformers            | LEVIR-CD, OSCD                 |
| Disaster mapping                | Pre/post images, SAR     | Flood, burn or damage maps | UNet, Prithvi                         | xBD, Sen1Floods11, MMFlood     |
| Object detection                | High-resolution image    | Rotated boxes              | Oriented R-CNN, YOLO                  | DOTA, xView, FAIR1M            |
| Crop mapping                    | Satellite time series    | Crop type per field        | U-TAE, TempCNN, transformers          | PASTIS, EuroCrops              |
| Biomass and regression          | Multi-sensor imagery     | A number per pixel         | UNet, gradient boosting               | BioMassters                    |
| Super-resolution, cloud removal | Low-res or cloudy image  | Sharper or clear image     | GANs, diffusion                       | WorldStrat, SEN12MS-CR         |
| Medium-range forecasting        | Global atmospheric state | State 6 h to 15 days ahead | GraphCast, Pangu-Weather, FourCastNet | ERA5, WeatherBench 2           |
| Nowcasting                      | Recent radar frames      | Rain in the next hours     | ConvLSTM, MetNet, DGMR                | Radar archives                 |
| Downscaling                     | Coarse climate fields    | Fine-scale fields          | UNet, CorrDiff                        | ERA5, CMIP6                    |
| Climate emulation               | Emissions scenario       | Future climate             | ClimaX, ClimateBench baselines        | CMIP6, ClimateBench            |

</div>

## Part 1: Earth observation problems

Earth-observation data comes from optical satellites such as **Sentinel-2** (13 spectral bands, 10–60 m pixels) and **Landsat**, from **synthetic-aperture radar (SAR)** such as Sentinel-1, which sees through clouds and at night, and from high-resolution aerial and commercial imagery. Three things make it different from ordinary photos: images have many more bands than RGB, pixels have a physical size on the ground, and the same place is imaged again every few days.

### Scene classification

The simplest task: give one label to a whole image patch, such as "forest", "industrial" or "river". Multi-label versions allow several labels per patch.

- **Models:** CNNs such as ResNet, vision transformers, and pretrained EO backbones such as SatMAE, SSL4EO-S12 and Prithvi.
- **Datasets:** EuroSAT (27,000 Sentinel-2 patches, 10 classes), BigEarthNet (about 590,000 multi-label Sentinel-2 patches), RESISC45, UC Merced, So2Sat LCZ42 (local climate zones).
- **Metrics:** accuracy, macro F1, and mean average precision for multi-label.

It is the standard first benchmark. In my [keras-climate tutorial](/blog/2026/climate-earth-observation-models-keras/), a self-supervised Sentinel-2 backbone is fine-tuned on EuroSAT in a free Colab notebook.

### Land cover and land use segmentation

Label every pixel: water, built-up, cropland, forest and so on. Land cover maps feed carbon accounting, urban planning and biodiversity studies.

- **Models:** UNet, DeepLabV3+, SegFormer, and foundation-model encoders with a segmentation decoder.
- **Datasets:** LoveDA, DeepGlobe Land Cover, ISPRS Potsdam and Vaihingen, Chesapeake Land Cover, and NLCD in the US.
- **Metrics:** mean intersection over union (mIoU) and per-class F1. Classes are usually imbalanced, so look at rare classes, not only the average.

### Change detection

Given two images of the same place at different times, find what changed: new buildings, cleared forest, shrinking glaciers. Deforestation monitoring and urban growth tracking both reduce to this.

- **Models:** Siamese networks that encode both images with shared weights and compare the features, and transformer variants.
- **Datasets:** LEVIR-CD (building changes in high-resolution imagery), OSCD (Onera Satellite Change Detection, Sentinel-2).
- **Metrics:** F1 and IoU on the "changed" class.
- **The hard part:** separating real change from seasonal change, different sun angles, and misregistration between the two images.

### Disaster mapping: floods, wildfires and building damage

Map flooded areas, burn scars or damaged buildings quickly after an event. Responders need maps within hours, so speed and reliability matter as much as accuracy.

- **Floods:** SAR is the key input because floods come with clouds. Datasets include Sen1Floods11, MMFlood and ETCI 2021.
- **Wildfires:** burn scars are visible in short-wave infrared bands. NASA and IBM demonstrated **Prithvi** on burn-scar and flood segmentation.
- **Building damage:** **xBD** pairs pre- and post-disaster imagery with damage levels from "no damage" to "destroyed" for many disaster types.
- **Models:** UNet variants, Siamese networks for pre/post pairs, and fine-tuned foundation models.

### Object detection in satellite and aerial imagery

Find and count objects such as ships, aircraft, vehicles, storage tanks or solar panels. Objects in overhead images appear at any rotation, so detectors usually predict **oriented** bounding boxes.

- **Models:** Oriented R-CNN and rotated YOLO variants.
- **Datasets:** DOTA, xView, FAIR1M, DIOR, NWPU VHR-10.
- **Metrics:** mean average precision (mAP).

### Crop type mapping and agricultural monitoring

Crops are easiest to tell apart by how they change over a season, so these models read a **time series** of images rather than one image. Related tasks are field boundary delineation and crop yield prediction.

- **Models:** temporal CNNs (TempCNN), temporal attention models such as U-TAE, and transformers over pixel time series.
- **Datasets:** PASTIS (panoptic crop segmentation from Sentinel-2 time series), EuroCrops, ZueriCrop, CropHarvest, and crop-type datasets for Kenya, South Africa and Rwanda.
- **The hard part:** clouds leave gaps at irregular dates, and models trained in one country often fail in another.

### Biomass, canopy height and other regression tasks

Predict a continuous value per pixel: above-ground biomass, canopy height, soil moisture, air quality. These maps are central to carbon accounting.

- **Datasets:** BioMassters (Sentinel-1 and -2 to biomass), GlobBiomass, Meta's canopy height map.
- **Metrics:** RMSE and MAE. Prediction intervals matter here, because a biomass map without error bars is hard to use for carbon credits (see [uncertainty](#uncertainty-and-reliability) below).

### Super-resolution, cloud removal and data fusion

Make imagery more usable: sharpen 10 m Sentinel-2 images using high-resolution references, fill cloud-covered pixels using SAR or other dates, or fuse optical and radar data.

- **Models:** GANs, diffusion models, and multi-image super-resolution networks.
- **Datasets:** WorldStrat (paired low- and high-resolution imagery), SEN12MS and SEN12MS-CR (SAR, optical and cloudy optical), cloud-mask datasets such as L8 Biome and L7 Irish.
- **The caution:** generative models can invent plausible details that are not on the ground. For scientific use, report how outputs were checked.

## Part 2: Weather and climate modeling problems

Weather and climate models learn from gridded fields on a latitude–longitude grid: temperature, wind, humidity and geopotential at many pressure levels. The most common training data is **ERA5**, ECMWF's hourly global reanalysis at 0.25° (about 31 km) going back to 1940. Climate work also uses **CMIP6**, the archive of climate model simulations behind IPCC reports.

### Medium-range weather forecasting

Predict the global atmosphere from 6 hours to about 15 days ahead. This is where machine learning changed the field fastest: ML models now match or beat traditional numerical weather prediction on many standard scores, at a tiny fraction of the compute.

- **FourCastNet** (NVIDIA, 2022): a vision transformer that mixes information with Fourier transforms (AFNO).
- **Pangu-Weather** (Huawei, published in _Nature_, 2023): a 3D Earth-specific transformer.
- **GraphCast** (Google DeepMind, _Science_, 2023): a graph neural network on a mesh around the globe.
- **FuXi** and **FengWu** (2023): transformer models from Chinese research groups.
- **GenCast** (Google DeepMind, _Nature_, 2024): a diffusion model that produces ensembles of forecasts, not one forecast.
- **Aurora** (Microsoft, _Nature_, 2025): a foundation model for the atmosphere that is fine-tuned for weather, air quality and ocean waves.
- **AIFS** (ECMWF): the European centre's own ML forecast model, run operationally alongside its physics-based model since 2025.

Training and evaluation use **ERA5** and **WeatherBench 2**, Google's public benchmark. The usual metrics are **RMSE** and the **anomaly correlation coefficient (ACC)** for single forecasts, and the **continuous ranked probability score (CRPS)** for ensembles. Models predict 6 hours ahead and are rolled forward for longer forecasts, so errors accumulate, and many deterministic models produce forecasts that get blurrier with lead time.

FourCastNet, Pangu-Weather and ClimaX can be loaded with their released weights in keras-climate.

### Precipitation nowcasting

Predict rain for the next few minutes to a few hours, usually from radar. It matters for flash floods, aviation and outdoor events.

- **Models:** **ConvLSTM** (2015), an early and influential deep learning approach; **DGMR** (DeepMind, _Nature_, 2021), a generative model that forecasters preferred in a blind study; and Google's **MetNet** family.
- **Metrics:** critical success index (CSI) at rain-rate thresholds, plus CRPS for probabilistic forecasts.
- **The trap:** models trained with plain MSE learn to predict blurry, averaged rain fields. They score well on MSE and miss the heavy local rain that matters most.

### Downscaling

Global climate models run at 50–100 km, but impacts happen at the scale of a city or watershed. **Downscaling** maps coarse fields to fine ones, which is super-resolution for physical variables.

- **Models:** UNet-based super-resolution and, increasingly, diffusion models such as NVIDIA's **CorrDiff**, which generates kilometre-scale weather from coarser inputs.
- **The hard part:** the high-resolution output should stay physically consistent, and extreme values, the ones that matter for planning, are the hardest to get right.

### Climate model emulation and projection

Full climate simulations are very expensive. An **emulator** learns to reproduce a climate model's output, for example the temperature and rainfall response to an emissions scenario, at a fraction of the cost, so many scenarios can be explored.

- **Benchmarks:** **ClimateBench** asks models to predict climate under future emissions from training simulations.
- **Models:** **ClimaX** (Microsoft, 2023) pretrains on CMIP6 and fine-tunes for forecasting, projection and downscaling. **NeuralGCM** (Google, _Nature_, 2024) is a hybrid that combines a physics-based dynamical core with learned components and can run stable multi-decade simulations.
- **The hard part:** the future climate is outside the training data by definition, which is exactly where pure ML models are least trustworthy.

### Extreme events, cyclones and sea surface temperature

Detect and predict tropical cyclones, heatwaves, atmospheric rivers and marine heatwaves. Typical tasks include estimating cyclone wind speed from satellite images, tracking storms, and forecasting sea surface temperature.

- **Datasets:** NASA's tropical cyclone wind estimation dataset, Digital Typhoon, and ERA5 and satellite sea-surface temperature products.
- **The hard part:** extremes are rare by definition, so there are few training examples, and they are exactly the cases users care about.

### Time-series forecasting of climate variables

Many applications need forecasts at a point or a station rather than on a global grid: temperature, solar irradiance for power plants, river flow, air quality.

- **Models:** PatchTST, TimesNet, the Temporal Fusion Transformer (TFT), N-BEATS, DLinear, Informer and Autoformer, all available in keras-climate.
- **Tip:** compare with simple baselines. On many climate series, a linear model such as DLinear or a seasonal average is surprisingly hard to beat.

## Part 3: Ideas that cut across both fields

### Geospatial foundation models

Labels are scarce in Earth observation, but unlabelled imagery is almost unlimited. **Foundation models** are pretrained on huge unlabelled archives, usually with masked autoencoding or contrastive learning, and then fine-tuned with a small labelled set.

- **For imagery:** **Prithvi** (NASA and IBM, trained on Harmonized Landsat-Sentinel time series), SatMAE, Scale-MAE (handles different ground resolutions), **CROMA** (joint SAR and optical), **Clay** (works across sensors with different bands), SSL4EO-S12, AnySat and SatCLIP (location embeddings).
- **For weather and climate:** ClimaX, Aurora and Prithvi WxC.

In practice, fine-tuning a foundation model usually beats training from scratch when you have few labels. Check that the model was pretrained on bands and resolutions similar to yours.

### Physics-informed machine learning and neural operators

Physical systems obey conservation laws. **Physics-informed neural networks (PINNs)** add the governing equations to the loss. **Neural operators** such as the Fourier Neural Operator learn mappings between whole fields and can be evaluated at different resolutions. AFNO, the Fourier mixer in FourCastNet, comes from this line of work. My library [Keras-SciML](/projects/15_keras_sciml/) implements FNO, DeepONet, PINNs and PINO for Keras 3.

### Uncertainty and reliability

A forecast or map is only useful if users know how much to trust it. Weather centres have long issued ensembles for this reason, and ML has followed with diffusion ensembles such as GenCast. For Earth-observation maps, **conformal prediction** can add error bars with a coverage guarantee to an already trained model; I show how in [Conformal Prediction in Keras](/blog/2026/conformal-prediction-keras/).

Two more reliability problems are common in this field:

- **Distribution shift:** a model trained on European farms or one satellite sensor often fails elsewhere. Evaluate on regions and years held out from training, not on random patches.
- **Spatial leakage:** neighbouring patches are almost identical, so a random train/test split overstates accuracy. Split by region or tile.

I write more about this in [Reliable Machine Learning](/reliable-ml/).

## How to get started

1. **Start with a small benchmark.** EuroSAT for imagery, or a single variable from ERA5 or WeatherBench 2 for weather, is enough to learn the data formats.
2. **Use a pretrained backbone.** Fine-tune Prithvi, SSL4EO-S12 or CROMA rather than training from scratch.
3. **Use a geospatial data library.** TorchGeo for PyTorch, or the Keras port of it in keras-climate, handles projections, tiling and band stacking that are tedious to write yourself.
4. **Split by space and time,** and compare with simple baselines before claiming a win.
5. **Report uncertainty** alongside accuracy.

To try the models in this guide on TensorFlow, JAX or PyTorch, see my tutorial: [Prithvi, FourCastNet and ClimaX in Keras 3](/blog/2026/climate-earth-observation-models-keras/).

## FAQ

### How is deep learning used in climate science?

Mainly in four ways: forecasting weather faster than physics-based models (GraphCast, Pangu-Weather, FourCastNet), emulating expensive climate models to explore many scenarios (ClimaX, NeuralGCM), downscaling coarse climate projections to local scales, and mapping the Earth from satellites to measure forests, crops, floods and emissions.

### What is the difference between Earth observation and climate modeling?

Earth observation learns from satellite and aerial images to describe the surface as it is: land cover, damage, crops. Climate and weather modeling learns from physical fields to predict how the atmosphere and oceans will evolve. Earth observation provides much of the evidence that climate models are checked against.

### Which AI weather model is the best?

It depends on the variable, the lead time and whether you need a single forecast or an ensemble. GraphCast, Pangu-Weather, FuXi and GenCast all score well on WeatherBench 2, whose public scorecards are the fairest place to compare them. Probabilistic models such as GenCast are better when the uncertainty of the forecast matters.

### What datasets are used for deep learning in Earth observation?

Common starting points are EuroSAT and BigEarthNet for classification, LoveDA and DeepGlobe for segmentation, LEVIR-CD and OSCD for change detection, xBD and Sen1Floods11 for disasters, DOTA and xView for object detection, and PASTIS for crop mapping.

### What is ERA5?

ERA5 is ECMWF's global atmospheric reanalysis: a best estimate of past weather, made by combining observations with a weather model. It is hourly, at about 31 km resolution, from 1940 to the present. Most ML weather models are trained on it.

### Can I use these models without PyTorch?

Most were released in PyTorch or JAX. [keras-climate](https://github.com/anas-rz/keras-climate) ports Prithvi, FourCastNet, ClimaX, Pangu-Weather, CROMA, SegFormer and others to Keras 3 with their released weights, so they run on TensorFlow, JAX or PyTorch.
