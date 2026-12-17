---
layout: post
title: "Sentinel-2 Bands Explained for Machine Learning: Band Table, NDVI, Composites and Preprocessing in Python"
date: 2026-12-16
seo_title: "Sentinel-2 Bands, NDVI & Preprocessing for Deep Learning"
description: "Every Sentinel-2 band with its wavelength, resolution and use, the band combinations and spectral indices (NDVI, NDWI, NBR) that matter, and how to download and preprocess Sentinel-2 L2A data in Python for deep learning, including the 2022 reflectance offset."
keywords: "Sentinel-2 bands, Sentinel-2 band combinations, Sentinel-2 NDVI, Sentinel-2 bands resolution, Sentinel-2 band wavelengths, Sentinel-2 L1C vs L2A, Sentinel-2 scene classification layer, Sentinel-2 cloud mask, Sentinel-2 reflectance scale factor, BOA_ADD_OFFSET, processing baseline 04.00, download Sentinel-2 Python, pystac-client Sentinel-2, NDWI, NBR, spectral indices, Sentinel-2 deep learning, satellite imagery machine learning, Muhammad Anas Raza"
related_posts: false
toc:
  sidebar: left
---

Sentinel-2 is the most widely used free satellite imagery for machine learning. It images all land on Earth every five days at up to 10 m resolution in 13 spectral bands, and most Earth-observation benchmarks, from EuroSAT to BigEarthNet, are built on it.

This guide covers what each band measures, which band combinations and indices are worth knowing, and how to get Sentinel-2 data into a model correctly. The last part includes a reflectance-scaling mistake that silently corrupts many datasets, which I ran into in public data while writing this post.

## Sentinel-2 at a glance

- **Satellites:** Sentinel-2A (launched 2015), 2B (2017) and 2C (2024), run by the European Space Agency for the EU's Copernicus programme.
- **Sensor:** the MultiSpectral Instrument (MSI), with 13 bands from visible to short-wave infrared.
- **Resolution:** 10 m, 20 m or 60 m depending on the band.
- **Revisit:** every 5 days at the equator with two satellites in orbit, more often at higher latitudes.
- **Swath:** 290 km.
- **Cost:** free and open, including for commercial use.

## Sentinel-2 bands: wavelengths, resolution and uses

<div class="table-responsive" markdown="1">

| Band | Name            | Central wavelength | Resolution | Main uses                                           |
| ---- | --------------- | ------------------ | ---------- | --------------------------------------------------- |
| B1   | Coastal aerosol | 443 nm             | 60 m       | Aerosols, atmospheric correction                    |
| B2   | Blue            | 492 nm             | 10 m       | True colour, water, soil                            |
| B3   | Green           | 560 nm             | 10 m       | True colour, water (NDWI), vegetation vigour        |
| B4   | Red             | 665 nm             | 10 m       | True colour, chlorophyll absorption (NDVI)          |
| B5   | Red edge 1      | 704 nm             | 20 m       | Vegetation stress, chlorophyll content              |
| B6   | Red edge 2      | 740 nm             | 20 m       | Vegetation type and health                          |
| B7   | Red edge 3      | 783 nm             | 20 m       | Leaf area, canopy structure                         |
| B8   | NIR             | 833 nm             | 10 m       | Vegetation, biomass, water boundaries (NDVI)        |
| B8A  | Narrow NIR      | 865 nm             | 20 m       | Vegetation, a cleaner NIR for red-edge indices      |
| B9   | Water vapour    | 945 nm             | 60 m       | Atmospheric water vapour                            |
| B10  | Cirrus          | 1374 nm            | 60 m       | Cirrus cloud detection only (L1C only)              |
| B11  | SWIR 1          | 1614 nm            | 20 m       | Moisture, snow vs cloud, built-up areas, burn scars |
| B12  | SWIR 2          | 2202 nm            | 20 m       | Burn scars (NBR), geology, soil moisture            |

</div>

Wavelengths are Sentinel-2A central wavelengths from ESA and NASA's MSI documentation. They differ by a few nanometres between satellites (and about 17 nm in B12).

**For machine learning,** the useful set is usually the 10 m and 20 m bands: B2–B8, B8A, B11 and B12. B1, B9 and B10 describe the atmosphere rather than the surface, and they are coarse at 60 m. Some benchmarks still include them; EuroSAT, for example, ships all 13 bands.

## L1C vs L2A: which product to use

- **Level-1C (L1C):** top-of-atmosphere reflectance. The light reaching the satellite, including haze and atmospheric scattering. 13 bands.
- **Level-2A (L2A):** bottom-of-atmosphere (surface) reflectance, corrected for the atmosphere with ESA's Sen2Cor processor. 12 bands (B10 is dropped) plus a **Scene Classification Layer (SCL)** with a cloud and land-cover class for each pixel.

Use **L2A** for most work. Surface reflectance is comparable across dates and places, which matters when a model is trained on one season or region and used on another. One exception: if you fine-tune a pretrained model, use the same product level it was pretrained on. Several self-supervised Sentinel-2 backbones were pretrained on L1C.

## Band combinations (composites)

A composite maps three bands to the red, green and blue channels of an image. They are for people, not models, but they are the quickest way to check your data.

<div class="table-responsive" markdown="1">

| Composite           | Bands (R, G, B) | What it shows                                         |
| ------------------- | --------------- | ----------------------------------------------------- |
| Natural colour      | B4, B3, B2      | What the eye would see                                |
| Colour infrared     | B8, B4, B3      | Vegetation in bright red; the classic vegetation view |
| Short-wave infrared | B12, B8A, B4    | Vegetation in green, moisture and burn scars          |
| Agriculture         | B11, B8, B2     | Healthy crops in bright green                         |
| Geology             | B12, B11, B2    | Rock and mineral differences                          |
| Burn scars          | B12, B8, B4     | Fresh burn scars in dark red                          |

</div>

## Spectral indices: NDVI, NDWI, NBR and more

A spectral index combines bands into one number per pixel that highlights a property such as vegetation or water. Most are **normalised differences**, $(A - B) / (A + B)$, which range from −1 to 1.

<div class="table-responsive" markdown="1">

| Index | Formula (Sentinel-2 bands)               | Highlights                                           |
| ----- | ---------------------------------------- | ---------------------------------------------------- |
| NDVI  | (B8 − B4) / (B8 + B4)                    | Green vegetation                                     |
| NDWI  | (B3 − B8) / (B3 + B8)                    | Open water                                           |
| MNDWI | (B3 − B11) / (B3 + B11)                  | Water, including in built-up areas                   |
| NDBI  | (B11 − B8) / (B11 + B8)                  | Built-up areas                                       |
| NBR   | (B8 − B12) / (B8 + B12)                  | Burn severity, when compared before and after a fire |
| NDRE  | (B8A − B5) / (B8A + B5)                  | Chlorophyll in dense crops, where NDVI saturates     |
| NDSI  | (B3 − B11) / (B3 + B11)                  | Snow and ice                                         |
| EVI   | 2.5 (B8 − B4) / (B8 + 6 B4 − 7.5 B2 + 1) | Vegetation, less saturated than NDVI                 |

</div>

NDSI and MNDWI share a formula; snow and water are separated by context and thresholds. EVI is only correct on reflectance values between 0 and 1, so scale the data first (see below).

**Do indices help deep learning models?** A deep network can in principle learn any band ratio itself. In practice, adding NDVI or NDWI as extra input channels often helps when training data is small, and it rarely hurts. With large datasets or a pretrained backbone, the benefit usually disappears. Try it on a validation set rather than assuming either way.

## Download Sentinel-2 data in Python

Sentinel-2 L2A is hosted as cloud-optimised GeoTIFFs by several free services, including the Copernicus Data Space Ecosystem, Microsoft's Planetary Computer and Element 84's Earth Search on AWS. All of them expose a **STAC** catalogue, a standard search API. This example uses Earth Search, which needs no account:

```python
import numpy as np
import rasterio
from rasterio.enums import Resampling
from rasterio.windows import Window
from pystac_client import Client

catalog = Client.open("https://earth-search.aws.element84.com/v1")
search = catalog.search(
    collections=["sentinel-2-l2a"],
    bbox=[-83.25, 42.65, -83.15, 42.70],      # lon/lat box
    datetime="2025-06-01/2025-08-31",
    query={"eo:cloud_cover": {"lt": 10}},
)
item = next(search.items())

BANDS = ["blue", "green", "red", "nir", "rededge1", "swir16", "swir22", "scl"]

def read(asset, size=256):
    # Read a fixed 2.56 km crop in the tile (not the bbox); 20 m bands are upsampled.
    with rasterio.open(item.assets[asset].href) as src:
        f = 10 / src.res[0]                   # 1 for 10 m bands, 0.5 for 20 m
        win = Window(5000 * f, 5000 * f, size * f, size * f)
        return src.read(1, window=win, out_shape=(size, size),
                        resampling=Resampling.nearest)

dn = np.stack([read(b) for b in BANDS], axis=-1).astype("float32")
print(dn.shape)                               # (256, 256, 8)
```

Install the dependencies with `pip install pystac-client rasterio`. Only the requested window is downloaded, not the whole 110 km tile. Nearest-neighbour resampling keeps the example short. For reflectance bands, bilinear resampling gives smoother results, but always use nearest for the SCL layer, because its values are class labels.

## Convert to reflectance, and the 2022 offset trap

Sentinel-2 pixels are stored as integers ("digital numbers"). To get reflectance between 0 and 1 you divide by 10,000. Since **processing baseline 04.00 (25 January 2022)**, ESA also adds an offset of 1,000 to L1C and L2A values (`RADIO_ADD_OFFSET` and `BOA_ADD_OFFSET`), so that very dark pixels are not clipped at zero. For those products the conversion is:

$$
\text{reflectance} = \frac{\text{DN} - 1000}{10000}
$$

Older products have no offset. If you mix scenes from before and after 2022 and divide everything by 10,000, every newer image is brighter by 0.1 reflectance. A model trained on such data learns a difference that has nothing to do with the ground.

The trap goes further: **some data providers have already removed the offset for you.** Earth Search marks this with the property `earthsearch:boa_offset_applied`. In the scenes I checked, that flag was `True`, but the band metadata still listed an offset of −0.1. Following the band metadata gave a red reflectance of **−0.08** and an NDVI of **1.6**, both physically impossible. Dividing by 10,000 alone gave red at 0.02 and an NDVI of 0.88, normal for summer vegetation. So:

```python
baseline = float(item.properties.get("s2:processing_baseline", "0"))
offset_done = item.properties.get("earthsearch:boa_offset_applied", False)
offset = 1000 if (baseline >= 4.0 and not offset_done) else 0
reflectance = (dn[..., :-1] - offset) / 10000
scl = dn[..., -1]
```

**The rule:** read the documentation for your data source, then check the values. Over vegetation, red reflectance should be a few hundredths and NIR around 0.3–0.5. With ESA's own post-2022 products, DN 0 is reserved for no-data and almost no valid surface pixel falls below a DN of 1,000. Negative reflectance or NDVI outside −1 to 1 means the scaling is wrong.

## Mask clouds with the Scene Classification Layer

The SCL band labels every L2A pixel:

<div class="table-responsive" markdown="1">

| Value | Class                                  | Keep?               |
| ----- | -------------------------------------- | ------------------- |
| 0     | No data                                | No                  |
| 1     | Saturated or defective                 | No                  |
| 2     | Dark area pixels / topographic shadows | Usually no          |
| 3     | Cloud shadows                          | No                  |
| 4     | Vegetation                             | Yes                 |
| 5     | Not vegetated                          | Yes                 |
| 6     | Water                                  | Yes                 |
| 7     | Unclassified                           | Usually yes         |
| 8     | Cloud, medium probability              | No                  |
| 9     | Cloud, high probability                | No                  |
| 10    | Thin cirrus                            | No                  |
| 11    | Snow or ice                            | Depends on the task |

</div>

```python
valid = np.isin(scl, [4, 5, 6, 7, 11])
red, nir = reflectance[..., 2], reflectance[..., 3]
ndvi = (nir - red) / (nir + red + 1e-6)
print(np.median(ndvi[valid]))                 # 0.882 for the scene above
```

SCL is good enough for filtering training tiles, but it misses thin clouds and haze, and it sometimes marks bright surfaces such as sand or buildings as cloud. For a production cloud mask, consider a dedicated detector such as s2cloudless, or a deep learning model trained on a cloud dataset such as CloudSEN12.

## Prepare Sentinel-2 data for deep learning

1. **Choose the bands** your model needs, and keep the order fixed. Pretrained models expect a specific band order. **Prithvi**, for example, takes six bands from Harmonized Landsat-Sentinel data: blue, green, red, narrow NIR, SWIR 1 and SWIR 2.
2. **Resample to one grid,** usually 10 m. Bilinear for reflectance, nearest for masks.
3. **Scale to reflectance** with the right offset, as above.
4. **Normalise each band** with its mean and standard deviation, computed on your training set, or use the statistics the pretrained model was trained with. Clip extreme values first, because saturated pixels and specular reflections produce outliers.
5. **Mask or drop cloudy tiles** using SCL.
6. **Cut tiles** of a fixed size, such as 224 or 256 pixels.
7. **Split by location, not at random.** Neighbouring tiles are nearly identical, so a random split leaks information and overstates accuracy. Hold out whole regions or tiles for validation.

To add indices as extra channels in a Keras pipeline, [keras-climate](https://github.com/anas-rz/keras-climate) includes index transforms that work on TensorFlow, JAX and PyTorch:

```python
from keras_climate.transforms import AppendNDVI, AppendNDWI, AppendNBR

# Band order: blue, green, red, nir, rededge1, swir16, swir22
x = AppendNDVI(index_nir=3, index_red=2)(x)
x = AppendNDWI(index_green=1, index_nir=3)(x)
x = AppendNBR(index_nir=3, index_swir=6)(x)   # 7 bands in, 10 channels out
```

From here, a pretrained Sentinel-2 backbone fine-tuned on your tiles is usually the strongest starting point. My [keras-climate tutorial](/blog/2026/climate-earth-observation-models-keras/) shows how to fine-tune a Sentinel-2 model on EuroSAT, and my [guide to deep learning for Earth observation](/blog/2026/deep-learning-climate-earth-observation/) covers which models and datasets fit which task.

## FAQ

### How many bands does Sentinel-2 have?

13: four at 10 m (blue, green, red, NIR), six at 20 m (three red-edge bands, narrow NIR and two SWIR bands) and three at 60 m (coastal aerosol, water vapour and cirrus). L2A products contain 12 of them, without the B10 cirrus band.

### Which Sentinel-2 bands are used for NDVI?

B8 (near-infrared) and B4 (red): NDVI = (B8 − B4) / (B8 + B4). Both are 10 m bands, so NDVI is available at 10 m.

### What is the scale factor for Sentinel-2 reflectance?

Divide by 10,000. For ESA L1C and L2A products from processing baseline 04.00 onwards (from 25 January 2022), subtract 1,000 first. Check whether your data provider has already removed that offset.

### What is the difference between Sentinel-2 L1C and L2A?

L1C is top-of-atmosphere reflectance, before atmospheric correction. L2A is surface reflectance after atmospheric correction, with a scene classification layer for clouds. Use L2A unless a pretrained model or benchmark requires L1C.

### How often does Sentinel-2 image the same place?

Every 5 days at the equator with two satellites operating, and more often at higher latitudes where orbits overlap. Clouds reduce the number of usable images.

### Is Sentinel-2 data free?

Yes. Sentinel-2 data is free and open under the Copernicus data policy, including for commercial use.
