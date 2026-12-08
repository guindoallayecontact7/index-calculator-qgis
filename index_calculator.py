"""
Index calculator.
Loads band arrays from raster files and computes selected indices.
"""

import numpy as np
import os

try:
    from osgeo import gdal
    gdal.UseExceptions()
    GDAL_AVAILABLE = True
except ImportError:
    GDAL_AVAILABLE = False

from .indices_config import INDICES


def read_band(source, band_ref, mode, nodata_val=None):
    """
    Reads a band as float32 numpy array.
    source: filepath (multiband) or dict of {key: filepath} (singleband)
    band_ref: int (band number) or str (filepath)
    """
    if not GDAL_AVAILABLE:
        raise ImportError("GDAL is not available. Please install python-gdal.")

    if mode == "multiband":
        ds = gdal.Open(source)
        band = ds.GetRasterBand(band_ref)
        arr = band.ReadAsArray().astype(np.float32)
        nd = band.GetNoDataValue()
        ds = None
    else:
        ds = gdal.Open(band_ref)
        band = ds.GetRasterBand(1)
        arr = band.ReadAsArray().astype(np.float32)
        nd = band.GetNoDataValue()
        ds = None

    if nd is not None:
        arr[arr == nd] = np.nan
    return arr


def get_raster_meta(source, band_ref, mode):
    """Returns (geotransform, projection, shape) from a raster."""
    if mode == "multiband":
        ds = gdal.Open(source)
    else:
        ds = gdal.Open(band_ref)
    gt = ds.GetGeoTransform()
    proj = ds.GetProjection()
    shape = (ds.RasterYSize, ds.RasterXSize)
    ds = None
    return gt, proj, shape


def safe_divide(a, b):
    """
    Stable division preventing huge values.
    Accepts scalars as well as arrays.
    """

    a = np.asarray(a, dtype=np.float32)
    b = np.asarray(b, dtype=np.float32)

    a, b = np.broadcast_arrays(a, b)

    return np.divide(
        a,
        b,
        out=np.full(a.shape, np.nan, dtype=np.float32),
        where=np.abs(b) > 1e-6
    )


def compute_index(index_key, bands, satellite):

    """
    Computes a single index given a dict of band arrays.
    Returns float32 numpy array.

    Each branch below implements one entry of indices_config.INDICES. The
    entry holds the full name, the formula for Sentinel-2 and Landsat, the
    value range, what the index is used for, its limits and the original
    publication. INDEX_LIBRARY.md presents the same content as one document.
    """

    # --------------------------------------------------
    # PREPARE BANDS
    # --------------------------------------------------

    b = {}

    for k, arr in bands.items():

        arr = arr.astype(np.float32)

        # Auto-scale reflectance products
        if np.isfinite(arr).any() and np.nanmax(arr) > 100:
            if satellite == "landsat":
                arr = arr * 2.75e-5 - 0.2
            else:
                arr = arr / 10000.0

        b[k] = arr

    def B(key):

        arr = b.get(key)

        if arr is None:
            raise ValueError(f"Band '{key}' is required but not loaded.")

        return arr.astype(np.float32)

    # --------------------------------------------------
    # VEGETATION
    # --------------------------------------------------

    if index_key == "NDVI":
        # NDVI: Normalized Difference Vegetation Index. Source: Rouse (1974). See INDEX_LIBRARY.md.

        result = safe_divide(
            B("nir") - B("red"),
            B("nir") + B("red")
        )

    elif index_key == "EVI":
        # EVI: Enhanced Vegetation Index. Source: Huete (1997). See INDEX_LIBRARY.md.

        nir = B("nir")
        red = B("red")
        blue = B("blue")

        result = 2.5 * safe_divide(
            nir - red,
            nir + 6 * red - 7.5 * blue + 1
        )

    elif index_key == "SAVI":
        # SAVI: Soil Adjusted Vegetation Index. Source: Huete (1988). See INDEX_LIBRARY.md.

        nir = B("nir")
        red = B("red")

        result = 1.5 * safe_divide(
            nir - red,
            nir + red + 0.5
        )

    elif index_key == "GNDVI":
        # GNDVI: Green Normalized Difference Vegetation Index. Source: Gitelson (1996). See INDEX_LIBRARY.md.

        result = safe_divide(
            B("nir") - B("green"),
            B("nir") + B("green")
        )

    elif index_key == "NDRE":
        # NDRE: Normalized Difference Red Edge. Source: Gitelson (1994). See INDEX_LIBRARY.md.

        result = safe_divide(
            B("nir") - B("rededge1"),
            B("nir") + B("rededge1")
        )

    elif index_key == "MSAVI":
        # MSAVI: Modified Soil Adjusted Vegetation Index. Source: Qi (1994). See INDEX_LIBRARY.md.

        nir = B("nir")
        red = B("red")

        result = (
            2 * nir + 1 -
            np.sqrt(
                np.maximum(
                    (2 * nir + 1) ** 2 - 8 * (nir - red),
                    0
                )
            )
        ) / 2

    elif index_key == "OSAVI":
        # OSAVI: Optimized Soil Adjusted Vegetation Index. Source: Rondeaux (1996). See INDEX_LIBRARY.md.

        result = safe_divide(
            B("nir") - B("red"),
            B("nir") + B("red") + 0.16
        )

    elif index_key == "RDVI":
        # RDVI: Renormalized Difference Vegetation Index. Source: Roujean (1995). See INDEX_LIBRARY.md.

        nir = B("nir")
        red = B("red")

        result = safe_divide(
            nir - red,
            np.sqrt(np.maximum(nir + red, 1e-6))
        )

    elif index_key == "VARI":
        # VARI: Visible Atmospherically Resistant Index. Source: Gitelson (2002). See INDEX_LIBRARY.md.

        g = B("green")
        r = B("red")
        bl = B("blue")

        result = safe_divide(
            g - r,
            g + r - bl
        )

    elif index_key == "TGI":
        # TGI: Triangular Greenness Index. Source: Hunt (2013). See INDEX_LIBRARY.md.

        result = (
            B("green")
            - 0.39 * B("red")
            - 0.61 * B("blue")
        )

    elif index_key == "GLI":
        # GLI: Green Leaf Index. Source: Louhaichi (2001). See INDEX_LIBRARY.md.

        g = B("green")
        r = B("red")
        bl = B("blue")

        result = safe_divide(
            2 * g - r - bl,
            2 * g + r + bl
        )

    elif index_key == "MTVI2":
        # MTVI2: Modified Triangular Vegetation Index 2. Source: Haboudane (2004). See INDEX_LIBRARY.md.

        nir = B("nir")
        g = B("green")
        r = B("red")

        num = 1.5 * (1.2 * (nir - g) - 2.5 * (r - g))

        denom = np.sqrt(
            np.maximum(
                (2 * nir + 1) ** 2
                - (6 * nir - 5 * np.sqrt(np.maximum(r, 0)))
                - 0.5,
                1e-6
            )
        )

        result = safe_divide(num, denom)

    # --------------------------------------------------
    # WATER
    # --------------------------------------------------

    elif index_key == "NDWI":
        # NDWI: Normalized Difference Water Index. Source: McFeeters (1996). See INDEX_LIBRARY.md.

        result = safe_divide(
            B("green") - B("nir"),
            B("green") + B("nir")
        )

    elif index_key == "NDMI":
        # NDMI: Normalized Difference Moisture Index. Source: Wilson (2002). See INDEX_LIBRARY.md.

        result = safe_divide(
            B("nir") - B("swir1"),
            B("nir") + B("swir1")
        )

    elif index_key == "LSWI":
        # LSWI: Land Surface Water Index. Source: Xiao (2004). See INDEX_LIBRARY.md.

        result = safe_divide(
            B("nir") - B("swir1"),
            B("nir") + B("swir1")
        )

    elif index_key == "MSI":
        # MSI: Moisture Stress Index. Source: Hunt (1989). See INDEX_LIBRARY.md.

        result = safe_divide(
            B("swir1"),
            B("nir")
        )

    elif index_key == "MNDWI":
        # MNDWI: Modified Normalized Difference Water Index. Source: Xu (2006). See INDEX_LIBRARY.md.

        result = safe_divide(
            B("green") - B("swir1"),
            B("green") + B("swir1")
        )

    elif index_key == "WRI":
        # WRI: Water Ratio Index. Source: Shen (2010). See INDEX_LIBRARY.md.

        result = safe_divide(
            B("green") + B("red"),
            B("nir") + B("swir1")
        )

    elif index_key == "AWEI":
        # AWEI: Automated Water Extraction Index. Source: Feyisa (2014). See INDEX_LIBRARY.md.

        result = (
            4 * (B("green") - B("swir1"))
            - (0.25 * B("nir") + 2.75 * B("swir2"))
        )

    elif index_key == "S2WI":
        # S2WI: Sentinel-2 Water Index. Source: Jiang (2021). See INDEX_LIBRARY.md.

        result = safe_divide(B("rededge1") - B("swir2"), B("rededge1") + B("swir2"))

    # --------------------------------------------------
    # SOIL
    # --------------------------------------------------

    elif index_key == "BSI":
        # BSI: Bare Soil Index. Source: Rikimaru (2002). See INDEX_LIBRARY.md.

        swir1 = B("swir1")
        red = B("red")
        nir = B("nir")
        blue = B("blue")

        result = safe_divide(
            (swir1 + red) - (nir + blue),
            (swir1 + red) + (nir + blue)
        )

    elif index_key == "RI":
        # RI: Redness Index. Source: Mathieu (1998). See INDEX_LIBRARY.md.

        r = B("red")
        bl = B("blue")
        g = B("green")

        result = safe_divide(
            r ** 2,
            bl * (g ** 3 + 1e-6)
        )

    elif index_key == "NDTI":
        # NDTI: Normalized Difference Tillage Index. Source: Van Deventer (1997). See INDEX_LIBRARY.md.

        result = safe_divide(
            B("swir1") - B("swir2"),
            B("swir1") + B("swir2")
        )

    elif index_key == "CI":
        # CI: Clay Minerals Ratio. Source: Drury (1987). See INDEX_LIBRARY.md.

        result = safe_divide(B("swir1"), B("swir2"))

    elif index_key == "GSAVI":
        # GSAVI: Green Soil Adjusted Vegetation Index. Source: Sripada (2005). See INDEX_LIBRARY.md.

        nir = B("nir")
        g = B("green")

        result = 1.5 * safe_divide(
            nir - g,
            nir + g + 0.5
        )

    elif index_key == "TSAVI":
        # TSAVI: Transformed Soil Adjusted Vegetation Index. Source: Baret (1989). See INDEX_LIBRARY.md.

        s = 1.0
        a = 0.08

        nir = B("nir")
        red = B("red")

        num = s * (nir - s * red - a)

        denom = (
            a * nir
            + red
            - a * s
            + 0.08 * (1 + s ** 2)
        )

        result = safe_divide(num, denom)

    elif index_key == "NIRv":
        # NIRv: Near-Infrared Reflectance of Vegetation. Source: Badgley (2017). See INDEX_LIBRARY.md.

        nir = B("nir")
        red = B("red")
        result = safe_divide(nir - red, nir + red) * nir

    elif index_key == "DBSI":
        # DBSI: Dry Bareness Index. Source: Rasul (2018). See INDEX_LIBRARY.md.

        nir = B("nir")
        red = B("red")
        result = safe_divide(B("swir1") - B("green"), B("swir1") + B("green")) - safe_divide(nir - red, nir + red)

    # --------------------------------------------------
    # STRESS
    # --------------------------------------------------

    elif index_key == "TCARIOSAVI":
        # TCARIOSAVI: TCARI / OSAVI Ratio. Source: Haboudane (2002). See INDEX_LIBRARY.md.

        re1 = B("rededge1")
        red = B("red")
        g = B("green")
        nir = B("nir")
        tcari = 3 * ((re1 - red) - 0.2 * (re1 - g) * safe_divide(re1, red))
        osavi = 1.16 * safe_divide(nir - red, nir + red + 0.16)
        result = safe_divide(tcari, osavi)

    elif index_key == "NDYI":
        # NDYI: Normalized Difference Yellowness Index. Source: Sulik (2016). See INDEX_LIBRARY.md.

        result = safe_divide(B("green") - B("blue"), B("green") + B("blue"))

    elif index_key == "CRI":
        # CRI: Carotenoid Reflectance Index. Source: Gitelson (2002). See INDEX_LIBRARY.md.

        result = safe_divide(1, B("blue")) - safe_divide(1, B("rededge1"))

    elif index_key == "ARI":
        # ARI: Anthocyanin Reflectance Index. Source: Gitelson (2001). See INDEX_LIBRARY.md.

        result = (
            safe_divide(1, B("green") + 1e-6)
            - safe_divide(1, B("rededge1") + 1e-6)
        )

    elif index_key == "SIPI":
        # SIPI: Structure Insensitive Pigment Index. Source: Penuelas (1995). See INDEX_LIBRARY.md.

        nir = B("nir")
        blue = B("blue")
        red = B("red")

        result = safe_divide(
            nir - blue,
            nir - red
        )


    elif index_key == "PSRI":
        # PSRI: Plant Senescence Reflectance Index. Source: Merzlyak (1999). See INDEX_LIBRARY.md.

        result = safe_divide(B("red") - B("blue"), B("rededge2"))

    elif index_key == "DSWI":
        # DSWI: Disease Water Stress Index. Source: Apan (2004). See INDEX_LIBRARY.md.

        result = safe_divide(
            B("nir") + B("green"),
            B("swir1") + B("red")
        )

    elif index_key == "RVSI":
        # RVSI: Red Edge Vegetation Stress Index. Source: Merton (1999). See INDEX_LIBRARY.md.

        re1 = B("rededge1")
        re2 = B("rededge2")
        re3 = B("rededge3")

        result = ((re1 + re3) / 2) - re2

    # --------------------------------------------------
    # CROP
    # --------------------------------------------------

    elif index_key == "LAI":
        # LAI: Leaf Area Index. Source: Boegh (2002). See INDEX_LIBRARY.md.

        nir = B("nir")
        red = B("red")
        blue = B("blue")

        evi = 2.5 * safe_divide(
            nir - red,
            nir + 6 * red - 7.5 * blue + 1
        )

        result = 3.618 * evi - 0.118

        result = np.clip(result, 0, 8)

    elif index_key == "CCCI":
        # CCCI: Canopy Chlorophyll Content Index. Source: Fitzgerald (2010). See INDEX_LIBRARY.md.

        nir = B("nir")
        re1 = B("rededge1")
        red = B("red")

        ndre = safe_divide(
            nir - re1,
            nir + re1
        )

        ndvi = safe_divide(
            nir - red,
            nir + red
        )

        result = safe_divide(
            ndre,
            ndvi + 1e-6
        )

        # Remove unstable pixels
        result[np.abs(ndvi) < 0.05] = np.nan

        #Realistic agronomic range
        result = np.clip(result, -1, 5)

    elif index_key == "GCVI":
        # GCVI: Green Chlorophyll Vegetation Index. Source: Gitelson (2003). See INDEX_LIBRARY.md.

        result = safe_divide(
            B("nir"),
            B("green") + 1e-6
        ) - 1

    elif index_key == "WDRVI":
        # WDRVI: Wide Dynamic Range Vegetation Index. Source: Gitelson (2004). See INDEX_LIBRARY.md.

        nir = B("nir")
        red = B("red")

        result = safe_divide(
            0.1 * nir - red,
            0.1 * nir + red
        )

    elif index_key == "MCARI":
        # MCARI: Modified Chlorophyll Absorption in Reflectance Index. Source: Daughtry (2000). See INDEX_LIBRARY.md.

        re1 = B("rededge1")
        red = B("red")
        g = B("green")

        result = (
            (re1 - red)
            - 0.2 * (re1 - g)
        ) * safe_divide(re1, red + 1e-6)

    elif index_key == "TCARI":
        # TCARI: Transformed Chlorophyll Absorption in Reflectance Index. Source: Haboudane (2002). See INDEX_LIBRARY.md.

        re1 = B("rededge1")
        red = B("red")
        g = B("green")

        result = 3 * (
            (re1 - red)
            - 0.2 * (re1 - g)
            * safe_divide(re1, red + 1e-6)
        )

    elif index_key == "IRECI":
        # IRECI: Inverted Red Edge Chlorophyll Index. Source: Frampton (2013). See INDEX_LIBRARY.md.

        re3 = B("rededge3")
        red = B("red")
        re1 = B("rededge1")
        re2 = B("rededge2")

        result = safe_divide(
            (re3 - red) * re2,
            re1 + 1e-6
        )

    elif index_key == "S2REP":
        # S2REP: Sentinel-2 Red Edge Position. Source: Frampton (2013). See INDEX_LIBRARY.md.

        re1 = B("rededge1")
        re2 = B("rededge2")
        re3 = B("rededge3")
        red = B("red")
        result = 705 + 35 * safe_divide(((re3 + red) / 2) - re1, re2 - re1)
        result = np.clip(result, 680, 760)

    # --------------------------------------------------
    # BURN
    # --------------------------------------------------

    elif index_key == "NBR":
        # NBR: Normalized Burn Ratio. Source: Key (2002). See INDEX_LIBRARY.md.

        result = safe_divide(
            B("nir") - B("swir2"),
            B("nir") + B("swir2")
        )

    elif index_key == "NBR2":
        # NBR2: Normalized Burn Ratio 2. Source: U.S. Geological Survey. Landsat Normalized Burn Ratio 2 (NBR. See INDEX_LIBRARY.md.

        result = safe_divide(
            B("swir1") - B("swir2"),
            B("swir1") + B("swir2")
        )

    elif index_key == "BAI":
        # BAI: Burn Area Index. Source: Chuvieco (2002). See INDEX_LIBRARY.md.

        red = B("red")
        nir = B("nir")

        result = safe_divide(
            1,
            (0.1 - red) ** 2
            + (0.06 - nir) ** 2
        )

    elif index_key == "MIRBI":
        # MIRBI: Mid Infrared Burn Index. Source: Trigg (2001). See INDEX_LIBRARY.md.

        result = (
            10 * B("swir2")
            - 9.8 * B("swir1")
            + 2
        )

    # --------------------------------------------------
    # BUILT-UP
    # --------------------------------------------------

    elif index_key == "NDBI":
        # NDBI: Normalized Difference Built-up Index. Source: Zha (2003). See INDEX_LIBRARY.md.

        result = safe_divide(
            B("swir1") - B("nir"),
            B("swir1") + B("nir")
        )

    elif index_key == "UI":
        # UI: Urban Index. Source: Kawamura (1996). See INDEX_LIBRARY.md.

        result = safe_divide(
            B("swir2") - B("nir"),
            B("swir2") + B("nir")
        )

    elif index_key == "IBI":
        # IBI: Index Based Built-up Index. Source: Xu (2008). See INDEX_LIBRARY.md.

        nir = B("nir")
        red = B("red")
        g = B("green")
        swir1 = B("swir1")
        ndbi = safe_divide(swir1 - nir, swir1 + nir)
        savi = 1.5 * safe_divide(nir - red, nir + red + 0.5)
        mndwi = safe_divide(g - swir1, g + swir1)
        mean = (savi + mndwi) / 2
        result = safe_divide(ndbi - mean, ndbi + mean)

    elif index_key == "EBBI":
        # EBBI: Enhanced Built-up and Bareness Index. Source: As-syakur (2012). See INDEX_LIBRARY.md.

        swir1 = B("swir1")
        nir = B("nir")
        swir2 = B("swir2")

        denom = 10 * np.sqrt(
            np.maximum(swir1 + swir2, 1e-6)
        )

        result = safe_divide(
            swir1 - nir,
            denom
        )

    # --------------------------------------------------
    # ADDITIONAL INDICES
    # --------------------------------------------------

    elif index_key == "RVI":
        # RVI: Ratio Vegetation Index. Source: Jordan (1969). See INDEX_LIBRARY.md.

        result = safe_divide(B("nir"), B("red"))

    elif index_key == "DVI":
        # DVI: Difference Vegetation Index. Source: Roujean (1995). See INDEX_LIBRARY.md.

        result = B("nir") - B("red")

    elif index_key == "IPVI":
        # IPVI: Infrared Percentage Vegetation Index. Source: Crippen (1990). See INDEX_LIBRARY.md.

        nir = B("nir")
        red = B("red")

        result = safe_divide(nir, nir + red)

    elif index_key == "NGRDI":
        # NGRDI: Normalized Green-Red Difference Index. Source: Tucker (1979). See INDEX_LIBRARY.md.

        green = B("green")
        red = B("red")

        result = safe_divide(green - red, green + red)

    elif index_key == "GRVI":
        # GRVI: Green Ratio Vegetation Index. Source: Sripada (2005). See INDEX_LIBRARY.md.

        result = safe_divide(B("nir"), B("green"))

    elif index_key == "TVI":
        # TVI: Triangular Vegetation Index. Source: Broge (2001). See INDEX_LIBRARY.md.

        nir = B("nir")
        green = B("green")
        red = B("red")

        result = 0.5 * (120 * (nir - green) - 200 * (red - green))

    elif index_key == "MSAVI2":
        # MSAVI2: Modified Soil Adjusted Vegetation Index 2. Source: Qi (1994). See INDEX_LIBRARY.md.

        nir = B("nir")
        red = B("red")

        inner = (2 * nir + 1) ** 2 - 8 * (nir - red)

        result = (
            2 * nir + 1 - np.sqrt(np.maximum(inner, 0))
        ) / 2

    elif index_key == "ATSAVI":
        # ATSAVI: Adjusted Transformed Soil Adjusted Vegetation Index. Source: Baret (1991). See INDEX_LIBRARY.md.

        nir = B("nir")
        red = B("red")

        a = 1.22
        s = 0.03
        x = 0.08

        result = safe_divide(
            a * (nir - a * red - s),
            a * nir + red - a * s + x * (1 + a ** 2)
        )

    elif index_key == "TNDVI":
        # TNDVI: Transformed Normalized Difference Vegetation Index. Source: Rouse (1974). See INDEX_LIBRARY.md.

        nir = B("nir")
        red = B("red")

        ndvi = safe_divide(nir - red, nir + red)

        result = np.sqrt(np.maximum(ndvi + 0.5, 0))

    elif index_key == "GEMI":
        # GEMI: Global Environment Monitoring Index. Source: Pinty (1992). See INDEX_LIBRARY.md.

        nir = B("nir")
        red = B("red")

        eta = safe_divide(
            2 * (nir ** 2 - red ** 2) + 1.5 * nir + 0.5 * red,
            nir + red + 0.5
        )

        result = eta * (1 - 0.25 * eta) - safe_divide(
            red - 0.125,
            1 - red
        )

    elif index_key == "PVI":
        # PVI: Perpendicular Vegetation Index. Source: Richardson (1977). See INDEX_LIBRARY.md.

        nir = B("nir")
        red = B("red")

        result = (nir - 0.5 * red - 0.08) / np.sqrt(1.25)

    elif index_key == "MSR":
        # MSR: Modified Simple Ratio. Source: Chen (1996). See INDEX_LIBRARY.md.

        ratio = safe_divide(B("nir"), B("red"))
        result = safe_divide(ratio - 1, np.sqrt(np.maximum(ratio + 1, 0)))

    elif index_key == "EVI2":
        # EVI2: Two-Band Enhanced Vegetation Index. Source: Jiang (2008). See INDEX_LIBRARY.md.

        nir = B("nir")
        red = B("red")

        result = 2.5 * safe_divide(nir - red, nir + 2.4 * red + 1)

    elif index_key == "ARVI":
        # ARVI: Atmospherically Resistant Vegetation Index. Source: Kaufman (1992). See INDEX_LIBRARY.md.

        nir = B("nir")
        red = B("red")
        blue = B("blue")

        rb = 2 * red - blue

        result = safe_divide(nir - rb, nir + rb)

    elif index_key == "MCARI2":
        # MCARI2: Modified Chlorophyll Absorption in Reflectance Index 2. Source: Haboudane (2004). See INDEX_LIBRARY.md.

        nir = B("nir")
        red = B("red")
        green = B("green")

        numerator = 1.5 * (2.5 * (nir - red) - 1.3 * (nir - green))

        inner = (2 * nir + 1) ** 2 - (6 * nir - 5 * np.sqrt(red)) - 0.5

        result = safe_divide(numerator, np.sqrt(np.maximum(inner, 0)))

    elif index_key == "ClRE":
        # ClRE: Chlorophyll Index Red Edge. Source: Gitelson (2003). See INDEX_LIBRARY.md.

        result = safe_divide(B("nir"), B("rededge1")) - 1

    elif index_key == "MTCI":
        # MTCI: MERIS Terrestrial Chlorophyll Index. Source: Dash (2004). See INDEX_LIBRARY.md.

        result = safe_divide(B("rededge2") - B("rededge1"), B("rededge1") - B("red"))

    elif index_key == "RENDVI":
        # RENDVI: Red Edge Normalized Difference Vegetation Index. Source: Gitelson (1994). See INDEX_LIBRARY.md.

        re1 = B("rededge1")
        re2 = B("rededge2")

        result = safe_divide(re2 - re1, re2 + re1)

    elif index_key == "NDRE2":
        # NDRE2: Normalized Difference Red Edge 2. Source: Gitelson (1994). See INDEX_LIBRARY.md.

        nir = B("nir")
        re2 = B("rededge2")

        result = safe_divide(nir - re2, nir + re2)

    elif index_key == "CVI":
        # CVI: Chlorophyll Vegetation Index. Source: Vincini (2010). See INDEX_LIBRARY.md.

        nir = B("nir")
        red = B("red")
        green = B("green")

        result = safe_divide(nir * red, green * green)

    elif index_key == "LCI":
        # LCI: Leaf Chlorophyll Index. Source: Datt (1999). See INDEX_LIBRARY.md.

        result = safe_divide(B("nir") - B("rededge1"), B("nir") + B("red"))

    elif index_key == "NMDI":
        # NMDI: Normalized Multi-band Drought Index. Source: Wang (2007). See INDEX_LIBRARY.md.

        nir = B("nir")
        d = B("swir1") - B("swir2")

        result = safe_divide(nir - d, nir + d)

    elif index_key == "GVMI":
        # GVMI: Global Vegetation Moisture Index. Source: Ceccato (2002). See INDEX_LIBRARY.md.

        nir = B("nir") + 0.1
        swir = B("swir1") + 0.02

        result = safe_divide(nir - swir, nir + swir)

    elif index_key == "NWI":
        # NWI: New Water Index. Source: New Water Index (NWI). Remote Sensing Technology and Applica. See INDEX_LIBRARY.md.

        blue = B("blue")
        others = B("nir") + B("swir1") + B("swir2")

        result = safe_divide(blue - others, blue + others)

    elif index_key == "MBWI":
        # MBWI: Multi-Band Water Index. Source: Wang (2018). See INDEX_LIBRARY.md.

        result = 2 * B("green") - B("red") - B("nir") - B("swir1") - B("swir2")

    elif index_key == "SI":
        # SI: Salinity Index. Source: Douaoui (2006). See INDEX_LIBRARY.md.

        result = np.sqrt(np.maximum(B("green") * B("red"), 0))

    elif index_key == "BI":
        # BI: Brightness Index. Source: Mathieu (1998). See INDEX_LIBRARY.md.

        result = np.sqrt(
            np.maximum((B("red") ** 2 + B("green") ** 2) / 2, 0)
        )

    elif index_key == "ALBEDO":
        # ALBEDO: Shortwave Broadband Albedo. Source: Liang (2001). See INDEX_LIBRARY.md.

        result = (
            0.356 * B("blue") + 0.130 * B("red") + 0.373 * B("nir")
            + 0.085 * B("swir1") + 0.072 * B("swir2") - 0.0018
        )

    else:

        raise ValueError(f"Unknown index: {index_key}")

    # --------------------------------------------------
    # CLEAN OUTPUT
    # --------------------------------------------------

    result = np.nan_to_num(
        result,
        nan=np.nan,
        posinf=np.nan,
        neginf=np.nan
    )

    result[result > 1e4] = np.nan
    result[result < -1e4] = np.nan

    return result.astype(np.float32)