"""
Cloud masking.
Returns a boolean mask array: True = clear pixel, False = cloudy/masked.
"""

import numpy as np

try:
    from osgeo import gdal
    gdal.UseExceptions()
    GDAL_AVAILABLE = True
except ImportError:
    GDAL_AVAILABLE = False


# Sentinel-2 L2A Scene Classification (SCL) classes removed from the indices:
# 0 no data, 1 saturated or defective, 2 dark area / topographic shadow,
# 3 cloud shadow, 7 unclassified, 8 cloud medium probability,
# 9 cloud high probability, 10 thin cirrus. Class 11 (snow or ice) is optional.
SCL_MASK_VALUES = {0, 1, 2, 3, 7, 8, 9, 10}
SCL_SNOW = 11

# Landsat Collection 2 Level-2 QA_PIXEL bits (USGS product guide):
# bit 0 fill, 1 dilated cloud, 2 cirrus (Landsat 8-9 only), 3 cloud,
# 4 cloud shadow, 5 snow.
LANDSAT_FILL_BIT = 0
LANDSAT_DILATED_CLOUD_BIT = 1
LANDSAT_CIRRUS_BIT = 2
LANDSAT_CLOUD_BITS = [3, 4]  # cloud, cloud shadow
LANDSAT_SNOW_BIT = 5


def read_mask_band(filepath):
    """Reads a mask band file and returns numpy array."""
    if not GDAL_AVAILABLE:
        return None
    ds = gdal.Open(filepath)
    if ds is None:
        return None
    arr = ds.GetRasterBand(1).ReadAsArray()
    ds = None
    return arr


def build_sentinel_cloud_mask(scl_array, include_snow=True):
    """
    Builds cloud mask from Sentinel-2 SCL band.
    Returns boolean array: True = valid / clear pixel.
    """
    mask_vals = set(SCL_MASK_VALUES)
    if include_snow:
        mask_vals.add(SCL_SNOW)
    return ~np.isin(scl_array, list(mask_vals))


def build_landsat_cloud_mask(qa_array, mask_cirrus=True, mask_snow=True):
    """
    Builds cloud mask from Landsat QA_PIXEL band.
    Returns boolean array: True = valid / clear pixel.
    """
    qa = qa_array.astype(np.int64)
    bits = [LANDSAT_FILL_BIT, LANDSAT_DILATED_CLOUD_BIT] + LANDSAT_CLOUD_BITS
    if mask_cirrus:
        bits.append(LANDSAT_CIRRUS_BIT)
    if mask_snow:
        bits.append(LANDSAT_SNOW_BIT)
    flags = 0
    for bit in bits:
        flags |= 1 << bit
    return (qa & flags) == 0  # True = clear


def buffer_mask(valid_mask, pixels):
    """Grows the masked (False) area by `pixels` in every direction.

    Thin cirrus and shadow edges are often left unclassified next to a
    masked cloud; growing the mask removes that fringe. Uses an 8-neighbour
    dilation repeated `pixels` times, so it needs NumPy only.
    """
    pixels = int(pixels or 0)
    if pixels <= 0:
        return valid_mask
    masked = ~valid_mask
    for _ in range(pixels):
        grown = masked.copy()
        grown[1:, :] |= masked[:-1, :]
        grown[:-1, :] |= masked[1:, :]
        grown[:, 1:] |= masked[:, :-1]
        grown[:, :-1] |= masked[:, 1:]
        grown[1:, 1:] |= masked[:-1, :-1]
        grown[:-1, :-1] |= masked[1:, 1:]
        grown[1:, :-1] |= masked[:-1, 1:]
        grown[:-1, 1:] |= masked[1:, :-1]
        masked = grown
    return ~masked


def get_cloud_coverage_percent(valid_mask):
    """Returns percentage of cloudy/masked pixels."""
    total = valid_mask.size
    valid = np.sum(valid_mask)
    cloudy = total - valid
    return round((cloudy / total) * 100, 1) if total > 0 else 0.0


def apply_mask_to_array(data_array, valid_mask):
    """Sets masked pixels to NaN in data array."""
    result = data_array.astype(np.float32).copy()
    result[~valid_mask] = np.nan
    return result


def run_cloud_masking(band_mapping, mode, satellite, image_path,
                      mask_cirrus=True, mask_snow=True, buffer_pixels=0):
    """
    Main function. Reads cloud/SCL band and returns valid pixel mask.
    buffer_pixels grows the masked area around clouds and shadows.

    Returns:
        valid_mask (bool array) or None if no mask band available
        cloud_pct (float) percentage of cloudy pixels
    """
    if not GDAL_AVAILABLE:
        return None, 0.0

    if satellite == "sentinel2":
        scl_ref = band_mapping.get("scl")
        if scl_ref is None:
            return None, 0.0
        if mode == "multiband":
            from osgeo import gdal
            ds = gdal.Open(image_path)
            if scl_ref > ds.RasterCount:
                ds = None
                return None, 0.0
            scl_arr = ds.GetRasterBand(scl_ref).ReadAsArray()
            ds = None
        else:
            scl_arr = read_mask_band(scl_ref)
        if scl_arr is None:
            return None, 0.0
        valid_mask = build_sentinel_cloud_mask(scl_arr, include_snow=mask_snow)

    else: # landsat
        qa_ref = band_mapping.get("qa")
        if qa_ref is None:
            return None, 0.0
        if mode == "multiband":
            from osgeo import gdal
            ds = gdal.Open(image_path)
            if qa_ref > ds.RasterCount:
                ds = None
                return None, 0.0
            qa_arr = ds.GetRasterBand(qa_ref).ReadAsArray()
            ds = None
        else:
            qa_arr = read_mask_band(qa_ref)
        if qa_arr is None:
            return None, 0.0
        valid_mask = build_landsat_cloud_mask(qa_arr, mask_cirrus=mask_cirrus,
                                              mask_snow=mask_snow)

    valid_mask = buffer_mask(valid_mask, buffer_pixels)
    cloud_pct = get_cloud_coverage_percent(valid_mask)
    return valid_mask, cloud_pct
