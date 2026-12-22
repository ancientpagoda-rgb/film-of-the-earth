#!/usr/bin/env python3
"""Convert NOAA ETOPO 2022 elevation data to a compact RGB height texture.

The RGB image stores a 24-bit integer encoding of elevation in metres.
The browser decodes it and displaces the globe mesh. This preserves far more
height precision than an ordinary 8-bit grayscale image.
"""
import sys
from pathlib import Path
import numpy as np
from osgeo import gdal
from PIL import Image

if len(sys.argv) != 3:
    raise SystemExit("usage: build_etopo_heightmap.py INPUT.tif OUTPUT.png")

source, output = sys.argv[1:]
dataset = gdal.Open(source, gdal.GA_ReadOnly)
if dataset is None:
    raise SystemExit(f"Cannot open elevation raster: {source}")
band = dataset.GetRasterBand(1)
elevation = band.ReadAsArray().astype(np.float32)
nodata = band.GetNoDataValue()
if nodata is not None:
    elevation[elevation == nodata] = 0.0

# ETOPO 2022 global surface elevations fit within this range.
minimum, maximum = -11000.0, 9000.0
normalized = np.clip((elevation - minimum) / (maximum - minimum), 0.0, 1.0)
encoded = np.rint(normalized * 16777215.0).astype(np.uint32)
rgb = np.empty((*encoded.shape, 3), dtype=np.uint8)
rgb[..., 0] = (encoded >> 16) & 255
rgb[..., 1] = (encoded >> 8) & 255
rgb[..., 2] = encoded & 255

Path(output).parent.mkdir(parents=True, exist_ok=True)
Image.fromarray(rgb, mode="RGB").save(output, optimize=True)
print(f"Wrote {output}: {rgb.shape[1]}x{rgb.shape[0]}, elevation {minimum:.0f}..{maximum:.0f} m")
