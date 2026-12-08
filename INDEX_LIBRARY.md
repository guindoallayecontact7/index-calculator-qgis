# Index Calculator Pro: index library

This library describes the 80 spectral indices computed by the Index Calculator Pro plugin for QGIS. For each index it gives the formula for Sentinel-2 and Landsat, the expected value range, what the index is used for, its limits and the publication that defined it.

The plugin's Formula viewer (step 3, Indices) shows the same information inside QGIS.

## Reading the sheets

- Formulas use surface reflectance between 0 and 1. Sentinel-2 L2A digital numbers are divided by 10 000 and Landsat Collection 2 Level-2 values are converted with the USGS scale factors before any index is computed.
- Sentinel-2 bands: Blue B2, Green B3, Red B4, Red edge B5, B6, B7, NIR B8, SWIR1 B11, SWIR2 B12. Landsat 8-9 bands: Blue B2, Green B3, Red B4, NIR B5, SWIR1 B6, SWIR2 B7 (Landsat 4-7 use B1 to B5 and B7).
- Indices marked Sentinel-2 only need the red-edge bands, which Landsat does not have.
- The interpretation classes are indicative and come from the general literature. Thresholds change with crop, growth stage, soil, sensor and date; calibrate them with field data before drawing conclusions.
- Several indices were designed with narrow hyperspectral bands. With Sentinel-2 or Landsat they are broadband approximations; the Limits line says so when it applies.

## Indices by category

### Vegetation (28)

| Index | Name | Sensors | Used for |
|---|---|---|---|
| [NDVI](#ndvi) | Normalized Difference Vegetation Index | Sentinel-2, Landsat | General vegetation mapping, crop growth monitoring over a season, comparing fields or dates. |
| [EVI](#evi) | Enhanced Vegetation Index | Sentinel-2, Landsat | Dense vegetation and forests where NDVI saturates, multi-date comparisons with varying haze. |
| [SAVI](#savi) | Soil Adjusted Vegetation Index | Sentinel-2, Landsat | Sparse crops, early growth stages, arid and semi-arid areas with visible soil. |
| [GNDVI](#gndvi) | Green Normalized Difference Vegetation Index | Sentinel-2, Landsat | Chlorophyll and nitrogen status in moderate to dense canopies. |
| [NDRE](#ndre) | Normalized Difference Red Edge | Sentinel-2 | Nitrogen and chlorophyll monitoring in mid to late season crops. |
| [MSAVI](#msavi) | Modified Soil Adjusted Vegetation Index | Sentinel-2, Landsat | Crops with partial cover, rangelands, early season. |
| [OSAVI](#osavi) | Optimized Soil Adjusted Vegetation Index | Sentinel-2, Landsat | Agricultural monitoring when cover varies from sparse to dense; denominator of TCARI/OSAVI. |
| [RDVI](#rdvi) | Renormalized Difference Vegetation Index | Sentinel-2, Landsat | Biophysical variables such as fAPAR over low to moderate cover. |
| [VARI](#vari) | Visible Atmospherically Resistant Index | Sentinel-2, Landsat | Vegetation fraction when no NIR band is available, RGB drone imagery. |
| [TGI](#tgi) | Triangular Greenness Index | Sentinel-2, Landsat | Chlorophyll and nitrogen in crops with RGB or multispectral data. |
| [GLI](#gli) | Green Leaf Index | Sentinel-2, Landsat | Green leaf cover from RGB imagery, including drone photos. |
| [MTVI2](#mtvi2) | Modified Triangular Vegetation Index 2 | Sentinel-2, Landsat | Leaf area index estimation across crop types. |
| [NIRv](#nirv) | Near-Infrared Reflectance of Vegetation | Sentinel-2, Landsat | Proxy for photosynthesis and gross primary production, crop productivity mapping. |
| [RVI](#rvi) | Ratio Vegetation Index | Sentinel-2, Landsat | Biomass and LAI in dense vegetation, where the ratio keeps rising after NDVI saturates. |
| [DVI](#dvi) | Difference Vegetation Index | Sentinel-2, Landsat | Vegetation amount over bright soils, where the difference is less affected than a ratio. |
| [IPVI](#ipvi) | Infrared Percentage Vegetation Index | Sentinel-2, Landsat | Same uses as NDVI when a positive 0..1 scale is preferred. |
| [NGRDI](#ngrdi) | Normalized Green-Red Difference Index | Sentinel-2, Landsat | Vegetation and biomass from visible bands only, crop vigour with RGB cameras. |
| [GRVI](#grvi) | Green Ratio Vegetation Index | Sentinel-2, Landsat | Leaf chlorophyll and nitrogen estimation in crops. |
| [TVI](#tvi) | Triangular Vegetation Index | Sentinel-2, Landsat | Green LAI and canopy chlorophyll estimation. |
| [MSAVI2](#msavi2) | Modified Soil Adjusted Vegetation Index 2 | Sentinel-2, Landsat | Partial cover, rangelands, early season. |
| [ATSAVI](#atsavi) | Adjusted Transformed Soil Adjusted Vegetation Index | Sentinel-2, Landsat | Vegetation cover over soils whose soil line is close to the default one. |
| [TNDVI](#tndvi) | Transformed Normalized Difference Vegetation Index | Sentinel-2, Landsat | Older vegetation studies; spreads the values of sparse cover. |
| [GEMI](#gemi) | Global Environment Monitoring Index | Sentinel-2, Landsat | Global or regional vegetation monitoring with uncorrected or partly corrected data. |
| [PVI](#pvi) | Perpendicular Vegetation Index | Sentinel-2, Landsat | Vegetation cover over soils of varying brightness. |
| [MSR](#msr) | Modified Simple Ratio | Sentinel-2, Landsat | LAI estimation, especially in forests and dense crops. |
| [EVI2](#evi2) | Two-Band Enhanced Vegetation Index | Sentinel-2, Landsat | EVI-like monitoring for sensors without blue or when the blue band is noisy. |
| [ARVI](#arvi) | Atmospherically Resistant Vegetation Index | Sentinel-2, Landsat | Vegetation monitoring under haze, smoke or dust. |
| [MCARI2](#mcari2) | Modified Chlorophyll Absorption in Reflectance Index 2 | Sentinel-2, Landsat | LAI estimation, little affected by chlorophyll variations. |

### Chlorophyll and Red Edge (6)

| Index | Name | Sensors | Used for |
|---|---|---|---|
| [ClRE](#clre) | Chlorophyll Index Red Edge | Sentinel-2 | Canopy chlorophyll and nitrogen content. |
| [MTCI](#mtci) | MERIS Terrestrial Chlorophyll Index | Sentinel-2 | Canopy chlorophyll content, nitrogen status. |
| [RENDVI](#rendvi) | Red Edge Normalized Difference Vegetation Index | Sentinel-2 | Chlorophyll content and early stress detection. |
| [NDRE2](#ndre2) | Normalized Difference Red Edge 2 | Sentinel-2 | Chlorophyll in dense canopies; compare with NDRE to see the band effect. |
| [CVI](#cvi) | Chlorophyll Vegetation Index | Sentinel-2, Landsat | Leaf chlorophyll estimation in crops at field level. |
| [LCI](#lci) | Leaf Chlorophyll Index | Sentinel-2 | Chlorophyll content with reduced sensitivity to leaf structure. |

### Water and Moisture (12)

| Index | Name | Sensors | Used for |
|---|---|---|---|
| [NDWI](#ndwi) | Normalized Difference Water Index | Sentinel-2, Landsat | Open water mapping, flooded fields, ponds and reservoirs. |
| [NDMI](#ndmi) | Normalized Difference Moisture Index | Sentinel-2, Landsat | Vegetation water stress, irrigation monitoring, fuel moisture. |
| [LSWI](#lswi) | Land Surface Water Index | Sentinel-2, Landsat | Flooding and transplanting detection in paddy rice, surface wetness. |
| [MSI](#msi) | Moisture Stress Index | Sentinel-2, Landsat | Water stress and drought monitoring in vegetation. |
| [MNDWI](#mndwi) | Modified Normalized Difference Water Index | Sentinel-2, Landsat | Water mapping near towns and in mixed landscapes. |
| [WRI](#wri) | Water Ratio Index | Sentinel-2, Landsat | Open water and very wet surfaces. |
| [AWEI](#awei) | Automated Water Extraction Index | Sentinel-2, Landsat | Water extraction with a threshold near zero, in areas without strong shadows. |
| [S2WI](#s2wi) | Sentinel-2 Water Index | Sentinel-2 | Surface water mapping with Sentinel-2. |
| [NMDI](#nmdi) | Normalized Multi-band Drought Index | Sentinel-2, Landsat | Soil and vegetation moisture, drought monitoring, fire risk. |
| [GVMI](#gvmi) | Global Vegetation Moisture Index | Sentinel-2, Landsat | Vegetation water content at regional scale. |
| [NWI](#nwi) | New Water Index | Sentinel-2, Landsat | Open water extraction, including small water bodies. |
| [MBWI](#mbwi) | Multi-Band Water Index | Sentinel-2, Landsat | Water mapping in urban and mountainous areas with shadows. |

### Soil (10)

| Index | Name | Sensors | Used for |
|---|---|---|---|
| [BSI](#bsi) | Bare Soil Index | Sentinel-2, Landsat | Mapping bare or ploughed soil, separating soil from vegetation. |
| [RI](#ri) | Redness Index | Sentinel-2, Landsat | Iron oxide content and soil colour in bare, dry soils. |
| [NDTI](#ndti) | Normalized Difference Tillage Index | Sentinel-2, Landsat | Crop residue cover and tillage practice mapping after harvest. |
| [CI](#ci) | Clay Minerals Ratio | Sentinel-2, Landsat | Exploratory clay and alteration mapping on bare soil and rock. |
| [GSAVI](#gsavi) | Green Soil Adjusted Vegetation Index | Sentinel-2, Landsat | Chlorophyll-related vegetation signal over sparse cover. |
| [TSAVI](#tsavi) | Transformed Soil Adjusted Vegetation Index | Sentinel-2, Landsat | Vegetation cover where a local soil line is known. |
| [DBSI](#dbsi) | Dry Bareness Index | Sentinel-2, Landsat | Bare soil mapping in dry climates, separating bare land from built-up areas. |
| [SI](#si) | Salinity Index | Sentinel-2, Landsat | Exploratory soil salinity mapping in arid and semi-arid areas. |
| [BI](#bi) | Brightness Index | Sentinel-2, Landsat | Soil brightness, crusting and degradation mapping on bare soil. |
| [ALBEDO](#albedo) | Shortwave Broadband Albedo | Sentinel-2, Landsat | Surface energy balance, land degradation, comparing surface brightness over time. |

### Stress and Disease (8)

| Index | Name | Sensors | Used for |
|---|---|---|---|
| [TCARIOSAVI](#tcariosavi) | TCARI / OSAVI Ratio | Sentinel-2 | Chlorophyll and nitrogen deficiency mapping, largely independent of LAI. |
| [NDYI](#ndyi) | Normalized Difference Yellowness Index | Sentinel-2, Landsat | Yellow flowering (canola, rapeseed), leaf yellowing and senescence. |
| [CRI](#cri) | Carotenoid Reflectance Index | Sentinel-2 | Carotenoid content, signs of stress and senescence. |
| [ARI](#ari) | Anthocyanin Reflectance Index | Sentinel-2 | Anthocyanin accumulation linked to stress, frost or senescence. |
| [SIPI](#sipi) | Structure Insensitive Pigment Index | Sentinel-2, Landsat | Plant stress and senescence, pigment changes. |
| [PSRI](#psri) | Plant Senescence Reflectance Index | Sentinel-2 | Leaf senescence, fruit ripening and crop maturity. |
| [DSWI](#dswi) | Disease Water Stress Index | Sentinel-2, Landsat | Combined disease and water stress in crops and plantations. |
| [RVSI](#rvsi) | Red Edge Vegetation Stress Index | Sentinel-2 | Early stress detection from the shape of the red edge. |

### Crop Specific (8)

| Index | Name | Sensors | Used for |
|---|---|---|---|
| [LAI](#lai) | Leaf Area Index | Sentinel-2, Landsat | Rough leaf area mapping when no local calibration exists. |
| [CCCI](#ccci) | Canopy Chlorophyll Content Index | Sentinel-2 | Nitrogen status of cereals at canopy level, independent of cover. |
| [GCVI](#gcvi) | Green Chlorophyll Vegetation Index | Sentinel-2, Landsat | Canopy chlorophyll, nitrogen and yield models in maize and soybean. |
| [WDRVI](#wdrvi) | Wide Dynamic Range Vegetation Index | Sentinel-2, Landsat | High-biomass crops (maize, sugarcane) where NDVI saturates. |
| [MCARI](#mcari) | Modified Chlorophyll Absorption in Reflectance Index | Sentinel-2 | Leaf chlorophyll in crops, usually combined with OSAVI. |
| [TCARI](#tcari) | Transformed Chlorophyll Absorption in Reflectance Index | Sentinel-2 | Chlorophyll mapping, numerator of TCARI/OSAVI. |
| [IRECI](#ireci) | Inverted Red Edge Chlorophyll Index | Sentinel-2 | Canopy chlorophyll content with Sentinel-2. |
| [S2REP](#s2rep) | Sentinel-2 Red Edge Position | Sentinel-2 | Chlorophyll and nitrogen status; position shifts to longer wavelengths with more chlorophyll. |

### Burn (4)

| Index | Name | Sensors | Used for |
|---|---|---|---|
| [NBR](#nbr) | Normalized Burn Ratio | Sentinel-2, Landsat | Burned area mapping; the pre/post-fire difference (dNBR) measures burn severity. |
| [NBR2](#nbr2) | Normalized Burn Ratio 2 | Sentinel-2, Landsat | Post-fire recovery and residual burn signal. |
| [BAI](#bai) | Burn Area Index | Sentinel-2, Landsat | Recently burned areas, charcoal detection. |
| [MIRBI](#mirbi) | Mid Infrared Burn Index | Sentinel-2, Landsat | Burned area mapping in savannas. |

### Built-up (4)

| Index | Name | Sensors | Used for |
|---|---|---|---|
| [NDBI](#ndbi) | Normalized Difference Built-up Index | Sentinel-2, Landsat | Built-up and impervious surface mapping. |
| [UI](#ui) | Urban Index | Sentinel-2, Landsat | Urban extent and density. |
| [IBI](#ibi) | Index Based Built-up Index | Sentinel-2, Landsat | Built-up land mapping with reduced confusion with vegetation and water. |
| [EBBI](#ebbi) | Enhanced Built-up and Bareness Index | Sentinel-2, Landsat | Exploratory separation of built-up land and bare soil. |

## Index sheets

<a id="ndvi"></a>

### NDVI: Normalized Difference Vegetation Index

Category: Vegetation. Sensors: Sentinel-2 and Landsat.

Normalized contrast between near-infrared and red reflectance. Green leaves reflect NIR strongly and absorb red light, so values rise with green vegetation cover.

- Formula: `(NIR - Red) / (NIR + Red)`
- Sentinel-2: `(B8 - B4) / (B8 + B4)`
- Landsat 8-9: `(B5 - B4) / (B5 + B4)`
- Typical range: -1 to 1
- Indicative reading: below 0.2: Bare soil or water; 0.2 to 0.5: Sparse to moderate vegetation; 0.5 and above: Dense healthy vegetation.
- Used for: General vegetation mapping, crop growth monitoring over a season, comparing fields or dates.
- Limits: Saturates in dense canopies (LAI above about 3). Bare soil brightness and atmosphere shift the values. A high NDVI says there is green vegetation, not that the crop is healthy.
- Source: Rouse, J.W., Haas, R.H., Schell, J.A., Deering, D.W. (1974). Monitoring vegetation systems in the Great Plains with ERTS. NASA Goddard Space Flight Center, Third ERTS Symposium. [Link](https://ntrs.nasa.gov/citations/19740022614)

<a id="evi"></a>

### EVI: Enhanced Vegetation Index

Category: Vegetation. Sensors: Sentinel-2 and Landsat.

NDVI-like index with a soil adjustment term and a blue-band correction for aerosols.

- Formula: `2.5 × (NIR - Red) / (NIR + 6×Red - 7.5×Blue + 1)`
- Sentinel-2: `2.5 × (B8 - B4) / (B8 + 6×B4 - 7.5×B2 + 1)`
- Landsat 8-9: `2.5 × (B5 - B4) / (B5 + 6×B4 - 7.5×B2 + 1)`
- Typical range: -1 to 1
- Indicative reading: below 0.2: Low vegetation; 0.2 to 0.5: Moderate vegetation; 0.5 and above: Dense vegetation.
- Used for: Dense vegetation and forests where NDVI saturates, multi-date comparisons with varying haze.
- Limits: Needs well-corrected surface reflectance; the blue band is noisy over dark targets. Coefficients were tuned for MODIS.
- Source: Huete, A. (1997). A comparison of vegetation indices over a global set of TM images for EOS-MODIS. Remote Sensing of Environment 59, 440-451. [Link](https://doi.org/10.1016/s0034-4257(96)00112-5)

<a id="savi"></a>

### SAVI: Soil Adjusted Vegetation Index

Category: Vegetation. Sensors: Sentinel-2 and Landsat.

NDVI with a soil brightness factor L (0.5 here) that reduces the influence of bare soil between plants.

- Formula: `((NIR - Red) / (NIR + Red + 0.5)) × 1.5`
- Sentinel-2: `((B8 - B4) / (B8 + B4 + 0.5)) × 1.5`
- Landsat 8-9: `((B5 - B4) / (B5 + B4 + 0.5)) × 1.5`
- Typical range: -1.5 to 1.5
- Indicative reading: below 0.2: Bare soil dominant; 0.2 to 0.5: Some vegetation; 0.5 and above: Good vegetation cover.
- Used for: Sparse crops, early growth stages, arid and semi-arid areas with visible soil.
- Limits: L = 0.5 is a compromise; very sparse or very dense cover may need another value.
- Source: Huete, A. (1988). A soil-adjusted vegetation index (SAVI). Remote Sensing of Environment 25, 295-309. [Link](https://doi.org/10.1016/0034-4257(88)90106-x)

<a id="gndvi"></a>

### GNDVI: Green Normalized Difference Vegetation Index

Category: Vegetation. Sensors: Sentinel-2 and Landsat.

NDVI computed with the green band instead of red. Green reflectance follows chlorophyll content more closely than red.

- Formula: `(NIR - Green) / (NIR + Green)`
- Sentinel-2: `(B8 - B3) / (B8 + B3)`
- Landsat 8-9: `(B5 - B3) / (B5 + B3)`
- Typical range: -1 to 1
- Indicative reading: below 0.3: Low chlorophyll; 0.3 to 0.6: Moderate chlorophyll; 0.6 and above: High chlorophyll.
- Used for: Chlorophyll and nitrogen status in moderate to dense canopies.
- Limits: More sensitive to atmosphere than NDVI; still saturates at high cover.
- Source: Gitelson, A.A., Kaufman, Y.J., Merzlyak, M.N. (1996). Use of a green channel in remote sensing of global vegetation from EOS-MODIS. Remote Sensing of Environment 58, 289-298. [Link](https://doi.org/10.1016/s0034-4257(96)00072-7)

<a id="ndre"></a>

### NDRE: Normalized Difference Red Edge

Category: Vegetation. Sensors: Sentinel-2 only.

Normalized difference between NIR and the first red-edge band (Sentinel-2 B5, 705 nm). The red edge follows chlorophyll in canopies where NDVI is saturated.

- Formula: `(NIR - RedEdge) / (NIR + RedEdge)`
- Sentinel-2: `(B8 - B5) / (B8 + B5)`
- Typical range: -1 to 1
- Indicative reading: below 0.2: Stressed crops; 0.2 to 0.4: Moderate health; 0.4 and above: Healthy crops.
- Used for: Nitrogen and chlorophyll monitoring in mid to late season crops.
- Limits: Sentinel-2 only. B5 is a 20 m band, resampled to the target grid.
- Source: Gitelson, A., Merzlyak, M.N. (1994). Quantitative estimation of chlorophyll-a using reflectance spectra: Experiments with autumn chestnut and maple leaves. Journal of Photochemistry and Photobiology B: Biology 22, 247-252. [Link](https://doi.org/10.1016/1011-1344(93)06963-4)

<a id="msavi"></a>

### MSAVI: Modified Soil Adjusted Vegetation Index

Category: Vegetation. Sensors: Sentinel-2 and Landsat.

Soil-adjusted vegetation index whose soil factor adapts to each pixel, so no L value has to be chosen.

- Formula: `(2×NIR + 1 - √((2×NIR+1)² - 8(NIR-Red))) / 2`
- Sentinel-2: `(2×B8 + 1 - √((2×B8+1)² - 8(B8-B4))) / 2`
- Landsat 8-9: `(2×B5 + 1 - √((2×B5+1)² - 8(B5-B4))) / 2`
- Typical range: -1 to 1
- Indicative reading: below 0.2: Bare/sparse; 0.2 to 0.5: Moderate; 0.5 and above: Healthy.
- Used for: Crops with partial cover, rangelands, early season.
- Limits: Close to SAVI in practice; still affected by soil colour and moisture.
- Source: Qi, J., Chehbouni, A., Huete, A., et al. (1994). A modified soil adjusted vegetation index. Remote Sensing of Environment 48, 119-126. [Link](https://doi.org/10.1016/0034-4257(94)90134-1)

<a id="osavi"></a>

### OSAVI: Optimized Soil Adjusted Vegetation Index

Category: Vegetation. Sensors: Sentinel-2 and Landsat.

SAVI variant with a fixed soil factor of 0.16, chosen to work over a wide range of covers.

- Formula: `(NIR - Red) / (NIR + Red + 0.16)`
- Sentinel-2: `(B8 - B4) / (B8 + B4 + 0.16)`
- Landsat 8-9: `(B5 - B4) / (B5 + B4 + 0.16)`
- Typical range: -1 to 1
- Indicative reading: below 0.2: Poor; 0.2 to 0.5: Moderate; 0.5 and above: Good.
- Used for: Agricultural monitoring when cover varies from sparse to dense; denominator of TCARI/OSAVI.
- Limits: Fixed factor, so not optimal for every soil.
- Source: Rondeaux, G., Steven, M., Baret, F. (1996). Optimization of soil-adjusted vegetation indices. Remote Sensing of Environment 55, 95-107. [Link](https://doi.org/10.1016/0034-4257(95)00186-7)

<a id="rdvi"></a>

### RDVI: Renormalized Difference Vegetation Index

Category: Vegetation. Sensors: Sentinel-2 and Landsat.

NIR minus red divided by the square root of their sum, between DVI and NDVI in behaviour.

- Formula: `(NIR - Red) / √(NIR + Red)`
- Sentinel-2: `(B8 - B4) / √(B8 + B4)`
- Landsat 8-9: `(B5 - B4) / √(B5 + B4)`
- Typical range: 0 to 1
- Indicative reading: below 0.3: Sparse; 0.3 to 0.6: Moderate; 0.6 and above: Dense.
- Used for: Biophysical variables such as fAPAR over low to moderate cover.
- Limits: Not bounded to -1..1; depends on reflectance scaling.
- Source: Roujean, J.L., Breon, F.M. (1995). Estimating PAR absorbed by vegetation from bidirectional reflectance measurements. Remote Sensing of Environment 51, 375-384. [Link](https://doi.org/10.1016/0034-4257(94)00114-3)

<a id="vari"></a>

### VARI: Visible Atmospherically Resistant Index

Category: Vegetation. Sensors: Sentinel-2 and Landsat.

Visible-band index (green, red, blue) built to reduce atmospheric effects.

- Formula: `(Green - Red) / (Green + Red - Blue)`
- Sentinel-2: `(B3 - B4) / (B3 + B4 - B2)`
- Landsat 8-9: `(B3 - B4) / (B3 + B4 - B2)`
- Typical range: -1 to 1
- Indicative reading: below 0.0: No vegetation; 0.0 to 0.3: Some vegetation; 0.3 and above: Vegetation present.
- Used for: Vegetation fraction when no NIR band is available, RGB drone imagery.
- Limits: Less sensitive than NIR-based indices; unstable where green + red - blue is close to zero.
- Source: Gitelson, A.A., Kaufman, Y.J., Stark, R., Rundquist, D. (2002). Novel algorithms for remote estimation of vegetation fraction. Remote Sensing of Environment 80, 76-87. [Link](https://doi.org/10.1016/s0034-4257(01)00289-9)

<a id="tgi"></a>

### TGI: Triangular Greenness Index

Category: Vegetation. Sensors: Sentinel-2 and Landsat.

Triangular Greenness Index in its normalized broadband form (Green - 0.39 Red - 0.61 Blue), sensitive to leaf chlorophyll.

- Formula: `Green - 0.39×Red - 0.61×Blue`
- Sentinel-2: `B3 - 0.39×B4 - 0.61×B2`
- Landsat 8-9: `B3 - 0.39×B4 - 0.61×B2`
- Typical range: -0.5 to 0.5
- Indicative reading: below 0.0: Low chlorophyll; 0.0 to 0.2: Moderate; 0.2 and above: High chlorophyll.
- Used for: Chlorophyll and nitrogen in crops with RGB or multispectral data.
- Limits: The 0.39 and 0.61 weights assume broadband sensor wavelengths; values are small reflectance differences.
- Source: Hunt, E.R., Doraiswamy, P.C., McMurtrey, J.E., et al. (2013). A visible band index for remote sensing leaf chlorophyll content at the canopy scale. International Journal of Applied Earth Observation and Geoinformation 21, 103-112. [Link](https://doi.org/10.1016/j.jag.2012.07.020)

<a id="gli"></a>

### GLI: Green Leaf Index

Category: Vegetation. Sensors: Sentinel-2 and Landsat.

Visible-band greenness index comparing green with red and blue.

- Formula: `(2×Green - Red - Blue) / (2×Green + Red + Blue)`
- Sentinel-2: `(2×B3 - B4 - B2) / (2×B3 + B4 + B2)`
- Landsat 8-9: `(2×B3 - B4 - B2) / (2×B3 + B4 + B2)`
- Typical range: -1 to 1
- Indicative reading: below 0.1: Little green cover; 0.1 to 0.4: Moderate; 0.4 and above: Dense green cover.
- Used for: Green leaf cover from RGB imagery, including drone photos.
- Limits: Low sensitivity at high cover; sensitive to illumination.
- Source: Louhaichi, M., Borman, M.M., Johnson, D.E. (2001). Spatially Located Platform and Aerial Photography for Documentation of Grazing Impacts on Wheat. Geocarto International 16, 65-70. [Link](https://doi.org/10.1080/10106040108542184)

<a id="mtvi2"></a>

### MTVI2: Modified Triangular Vegetation Index 2

Category: Vegetation. Sensors: Sentinel-2 and Landsat.

Modified triangular index with a soil correction, designed to estimate green LAI.

- Formula: `1.5×(1.2×(NIR-Green)-2.5×(Red-Green)) / √((2×NIR+1)²-(6×NIR-5×√Red)-0.5)`
- Sentinel-2: `1.5×(1.2×(B8-B3)-2.5×(B4-B3)) / √((2×B8+1)²-(6×B8-5×√B4)-0.5)`
- Landsat 8-9: `1.5×(1.2×(B5-B3)-2.5×(B4-B3)) / √((2×B5+1)²-(6×B5-5×√B4)-0.5)`
- Typical range: 0 to 1
- Indicative reading: below 0.3: Low; 0.3 to 0.6: Moderate; 0.6 and above: High.
- Used for: Leaf area index estimation across crop types.
- Limits: Formula from hyperspectral bands, applied here to broadband green, red and NIR.
- Source: Haboudane, D. (2004). Hyperspectral vegetation indices and novel algorithms for predicting green LAI of crop canopies: Modeling and validation in the context of precision agriculture. Remote Sensing of Environment 90, 337-352. [Link](https://doi.org/10.1016/j.rse.2003.12.013)

<a id="nirv"></a>

### NIRv: Near-Infrared Reflectance of Vegetation

Category: Vegetation. Sensors: Sentinel-2 and Landsat.

Near-infrared reflectance of vegetation: NDVI multiplied by NIR reflectance.

- Formula: `NDVI x NIR`
- Sentinel-2: `((B8 - B4) / (B8 + B4)) x B8`
- Landsat 8-9: `((B5 - B4) / (B5 + B4)) x B5`
- Typical range: 0 to 0.6
- Indicative reading: below 0.1: Little photosynthetic vegetation; 0.1 to 0.3: Moderate; 0.3 and above: High (relative).
- Used for: Proxy for photosynthesis and gross primary production, crop productivity mapping.
- Limits: Relationship with photosynthesis must be calibrated for quantitative use; affected by canopy structure.
- Source: Badgley, G., Field, C.B., Berry, J.A. (2017). Canopy near-infrared reflectance and terrestrial photosynthesis. Science Advances 3. [Link](https://doi.org/10.1126/sciadv.1602244)

<a id="rvi"></a>

### RVI: Ratio Vegetation Index

Category: Vegetation. Sensors: Sentinel-2 and Landsat.

Simple ratio NIR / Red.

- Formula: `NIR / Red`
- Sentinel-2: `B8 / B4`
- Landsat 8-9: `B5 / B4`
- Typical range: 0 to 10
- Indicative reading: below 2.0: Sparse or no vegetation; 2.0 to 5.0: Moderate vegetation; 5.0 and above: Dense vegetation.
- Used for: Biomass and LAI in dense vegetation, where the ratio keeps rising after NDVI saturates.
- Limits: Unbounded; very large values over dark red pixels.
- Source: Jordan, C.F. (1969). Derivation of Leaf-Area Index from Quality of Light on the Forest Floor. Ecology 50, 663-666. [Link](https://doi.org/10.2307/1936256)

<a id="dvi"></a>

### DVI: Difference Vegetation Index

Category: Vegetation. Sensors: Sentinel-2 and Landsat.

Difference NIR - Red, without normalization.

- Formula: `NIR - Red`
- Sentinel-2: `B8 - B4`
- Landsat 8-9: `B5 - B4`
- Typical range: -1 to 1
- Indicative reading: below 0.1: Sparse or no vegetation; 0.1 to 0.3: Moderate vegetation; 0.3 and above: Dense vegetation.
- Used for: Vegetation amount over bright soils, where the difference is less affected than a ratio.
- Limits: Depends on illumination and reflectance scaling; compare only within one image.
- Source: Roujean, J.L., Breon, F.M. (1995). Estimating PAR absorbed by vegetation from bidirectional reflectance measurements. Remote Sensing of Environment 51, 375-384. [Link](https://doi.org/10.1016/0034-4257(94)00114-3)

<a id="ipvi"></a>

### IPVI: Infrared Percentage Vegetation Index

Category: Vegetation. Sensors: Sentinel-2 and Landsat.

NIR / (NIR + Red). Equal to (NDVI + 1) / 2, so it always stays between 0 and 1.

- Formula: `NIR / (NIR + Red)`
- Sentinel-2: `B8 / (B8 + B4)`
- Landsat 8-9: `B5 / (B5 + B4)`
- Typical range: 0 to 1
- Indicative reading: below 0.4: Sparse or no vegetation; 0.4 to 0.6: Moderate vegetation; 0.6 and above: Dense vegetation.
- Used for: Same uses as NDVI when a positive 0..1 scale is preferred.
- Limits: Carries the same limits as NDVI.
- Source: Crippen, R.E. (1990). Calculating the vegetation index faster. Remote Sensing of Environment 34, 71-73. [Link](https://doi.org/10.1016/0034-4257(90)90085-z)

<a id="ngrdi"></a>

### NGRDI: Normalized Green-Red Difference Index

Category: Vegetation. Sensors: Sentinel-2 and Landsat.

Normalized difference of green and red reflectance.

- Formula: `(Green - Red) / (Green + Red)`
- Sentinel-2: `(B3 - B4) / (B3 + B4)`
- Landsat 8-9: `(B3 - B4) / (B3 + B4)`
- Typical range: -1 to 1
- Indicative reading: below 0.0: Bare soil or water; 0.0 and above: Green vegetation.
- Used for: Vegetation and biomass from visible bands only, crop vigour with RGB cameras.
- Limits: Weaker signal than NIR indices; sensitive to soil colour.
- Source: Tucker, C.J. (1979). Red and photographic infrared linear combinations for monitoring vegetation. Remote Sensing of Environment 8, 127-150. [Link](https://doi.org/10.1016/0034-4257(79)90013-0)

<a id="grvi"></a>

### GRVI: Green Ratio Vegetation Index

Category: Vegetation. Sensors: Sentinel-2 and Landsat.

Green Ratio Vegetation Index: NIR / Green.

- Formula: `NIR / Green`
- Sentinel-2: `B8 / B3`
- Landsat 8-9: `B5 / B3`
- Typical range: 0 to 20
- Indicative reading: below 2: Sparse or stressed vegetation; 2 to 6: Moderate vegetation; 6 and above: Dense green vegetation.
- Used for: Leaf chlorophyll and nitrogen estimation in crops.
- Limits: Unbounded ratio; noisy where green reflectance is very low.
- Source: Sripada, R.P., Heiniger, R.W., White, J.G., Weisz, R. (2005). Aerial Color Infrared Photography for Determining Late-Season Nitrogen Requirements in Corn. Agronomy Journal 97, 1443-1451. [Link](https://doi.org/10.2134/agronj2004.0314)

<a id="tvi"></a>

### TVI: Triangular Vegetation Index

Category: Vegetation. Sensors: Sentinel-2 and Landsat.

Triangular Vegetation Index: area of the triangle formed by green, red and NIR reflectance.

- Formula: `0.5 x (120 x (NIR - Green) - 200 x (Red - Green))`
- Sentinel-2: `0.5 x (120 x (B8 - B3) - 200 x (B4 - B3))`
- Landsat 8-9: `0.5 x (120 x (B5 - B3) - 200 x (B4 - B3))`
- Typical range: -200 to 200
- Indicative reading: below 0: Low vegetation cover; 0 and above: Vegetated surfaces.
- Used for: Green LAI and canopy chlorophyll estimation.
- Limits: Reflectance-scaled values in the tens; not comparable to normalized indices.
- Source: Broge, N., Leblanc, E. (2001). Comparing prediction power and stability of broadband and hyperspectral vegetation indices for estimation of green leaf area index and canopy chlorophyll density. Remote Sensing of Environment 76, 156-172. [Link](https://doi.org/10.1016/s0034-4257(00)00197-8)

<a id="msavi2"></a>

### MSAVI2: Modified Soil Adjusted Vegetation Index 2

Category: Vegetation. Sensors: Sentinel-2 and Landsat.

Closed-form version of MSAVI. Same formula and results as MSAVI in this plugin; kept for users who know it under this name.

- Formula: `(2 x NIR + 1 - sqrt((2 x NIR + 1)^2 - 8 x (NIR - Red))) / 2`
- Sentinel-2: `(2 x B8 + 1 - sqrt((2 x B8 + 1)^2 - 8 x (B8 - B4))) / 2`
- Landsat 8-9: `(2 x B5 + 1 - sqrt((2 x B5 + 1)^2 - 8 x (B5 - B4))) / 2`
- Typical range: -1 to 1
- Indicative reading: below 0.2: Sparse or no vegetation; 0.2 to 0.5: Moderate vegetation; 0.5 and above: Dense vegetation.
- Used for: Partial cover, rangelands, early season.
- Limits: Identical to MSAVI.
- Source: Qi, J., Chehbouni, A., Huete, A., et al. (1994). A modified soil adjusted vegetation index. Remote Sensing of Environment 48, 119-126. [Link](https://doi.org/10.1016/0034-4257(94)90134-1)

<a id="atsavi"></a>

### ATSAVI: Adjusted Transformed Soil Adjusted Vegetation Index

Category: Vegetation. Sensors: Sentinel-2 and Landsat.

Transformed soil-adjusted index using a soil line (slope 1.22, intercept 0.03) and an adjustment of 0.08.

- Formula: `1.22 x (NIR - 1.22 x Red - 0.03) / (1.22 x NIR + Red - 1.22 x 0.03 + 0.08 x (1 + 1.22^2))`
- Sentinel-2: `1.22 x (B8 - 1.22 x B4 - 0.03) / (1.22 x B8 + B4 - 1.22 x 0.03 + 0.08 x (1 + 1.22^2))`
- Landsat 8-9: `1.22 x (B5 - 1.22 x B4 - 0.03) / (1.22 x B5 + B4 - 1.22 x 0.03 + 0.08 x (1 + 1.22^2))`
- Typical range: -1 to 1
- Indicative reading: below 0.2: Sparse or no vegetation; 0.2 to 0.5: Moderate vegetation; 0.5 and above: Dense vegetation.
- Used for: Vegetation cover over soils whose soil line is close to the default one.
- Limits: The soil line should ideally be fitted on bare soil pixels of the scene.
- Source: Baret, F., Guyot, G. (1991). Potentials and limits of vegetation indices for LAI and APAR assessment. Remote Sensing of Environment 35, 161-173. [Link](https://doi.org/10.1016/0034-4257(91)90009-u)

<a id="tndvi"></a>

### TNDVI: Transformed Normalized Difference Vegetation Index

Category: Vegetation. Sensors: Sentinel-2 and Landsat.

Transformed NDVI: square root of (NDVI + 0.5).

- Formula: `sqrt((NIR - Red) / (NIR + Red) + 0.5)`
- Sentinel-2: `sqrt((B8 - B4) / (B8 + B4) + 0.5)`
- Landsat 8-9: `sqrt((B5 - B4) / (B5 + B4) + 0.5)`
- Typical range: 0 to 1.5
- Indicative reading: below 0.6: Sparse or no vegetation; 0.6 to 1.0: Moderate vegetation; 1.0 and above: Dense vegetation.
- Used for: Older vegetation studies; spreads the values of sparse cover.
- Limits: Same information as NDVI; undefined where NDVI is below -0.5.
- Source: Rouse, J.W., Haas, R.H., Schell, J.A., Deering, D.W. (1974). Monitoring vegetation systems in the Great Plains with ERTS. NASA Goddard Space Flight Center, Third ERTS Symposium. [Link](https://ntrs.nasa.gov/citations/19740022614)

<a id="gemi"></a>

### GEMI: Global Environment Monitoring Index

Category: Vegetation. Sensors: Sentinel-2 and Landsat.

Non-linear index built to reduce atmospheric effects while keeping sensitivity to vegetation.

- Formula: `eta x (1 - 0.25 x eta) - (Red - 0.125) / (1 - Red), with eta formed from NIR and Red`
- Sentinel-2: `eta x (1 - 0.25 x eta) - (B4 - 0.125) / (1 - B4)`
- Landsat 8-9: `eta x (1 - 0.25 x eta) - (B4 - 0.125) / (1 - B4)`
- Typical range: -1 to 1
- Indicative reading: below 0.2: Sparse or no vegetation; 0.2 to 0.5: Moderate vegetation; 0.5 and above: Dense vegetation.
- Used for: Global or regional vegetation monitoring with uncorrected or partly corrected data.
- Limits: Sensitive to soil brightness; non-linear, so differences are hard to interpret.
- Source: Pinty, B., Verstraete, M.M. (1992). GEMI: a non-linear index to monitor global vegetation from satellites. Vegetatio 101, 15-20. [Link](https://doi.org/10.1007/bf00031911)

<a id="pvi"></a>

### PVI: Perpendicular Vegetation Index

Category: Vegetation. Sensors: Sentinel-2 and Landsat.

Perpendicular distance of a pixel from the soil line in red/NIR space. This plugin uses a generic soil line (slope 0.5, intercept 0.08).

- Formula: `(NIR - 0.5 x Red - 0.08) / sqrt(1.25)`
- Sentinel-2: `(B8 - 0.5 x B4 - 0.08) / sqrt(1.25)`
- Landsat 8-9: `(B5 - 0.5 x B4 - 0.08) / sqrt(1.25)`
- Typical range: -1 to 1
- Indicative reading: below 0.1: Bare soil or water; 0.1 to 0.3: Moderate vegetation; 0.3 and above: Dense vegetation.
- Used for: Vegetation cover over soils of varying brightness.
- Limits: Results depend on the soil line; fit it on local bare soil for quantitative work.
- Source: Richardson, A.J., Wiegand, C.L. (1977). Distinguishing vegetation from soil background information. Photogrammetric Engineering and Remote Sensing 43(12), 1541-1552.

<a id="msr"></a>

### MSR: Modified Simple Ratio

Category: Vegetation. Sensors: Sentinel-2 and Landsat.

Modified Simple Ratio: (NIR/Red - 1) / sqrt(NIR/Red + 1). More linear with biophysical variables than the simple ratio.

- Formula: `(NIR / Red - 1) / sqrt(NIR / Red + 1)`
- Sentinel-2: `(B8 / B4 - 1) / sqrt(B8 / B4 + 1)`
- Landsat 8-9: `(B5 / B4 - 1) / sqrt(B5 / B4 + 1)`
- Typical range: 0 to 10
- Indicative reading: below 1.0: Sparse or no vegetation; 1.0 to 3.0: Moderate vegetation; 3.0 and above: Dense vegetation.
- Used for: LAI estimation, especially in forests and dense crops.
- Limits: Unbounded; depends on reflectance scaling.
- Source: Chen, J.M. (1996). Evaluation of Vegetation Indices and a Modified Simple Ratio for Boreal Applications. Canadian Journal of Remote Sensing 22, 229-242. [Link](https://doi.org/10.1080/07038992.1996.10855178)

<a id="evi2"></a>

### EVI2: Two-Band Enhanced Vegetation Index

Category: Vegetation. Sensors: Sentinel-2 and Landsat.

Two-band EVI without the blue band.

- Formula: `2.5 x (NIR - Red) / (NIR + 2.4 x Red + 1)`
- Sentinel-2: `2.5 x (B8 - B4) / (B8 + 2.4 x B4 + 1)`
- Landsat 8-9: `2.5 x (B5 - B4) / (B5 + 2.4 x B4 + 1)`
- Typical range: -1 to 1
- Indicative reading: below 0.2: Low vegetation; 0.2 to 0.5: Moderate vegetation; 0.5 and above: Dense vegetation.
- Used for: EVI-like monitoring for sensors without blue or when the blue band is noisy.
- Limits: Less aerosol correction than EVI.
- Source: Jiang, Z., Huete, A.R., Didan, K., Miura, T. (2008). Development of a two-band enhanced vegetation index without a blue band. Remote Sensing of Environment 112, 3833-3845. [Link](https://doi.org/10.1016/j.rse.2008.06.006)

<a id="arvi"></a>

### ARVI: Atmospherically Resistant Vegetation Index

Category: Vegetation. Sensors: Sentinel-2 and Landsat.

NDVI where red is replaced by a red-blue combination (2 Red - Blue) to reduce aerosol scattering.

- Formula: `(NIR - (2 x Red - Blue)) / (NIR + (2 x Red - Blue))`
- Sentinel-2: `(B8 - (2 x B4 - B2)) / (B8 + (2 x B4 - B2))`
- Landsat 8-9: `(B5 - (2 x B4 - B2)) / (B5 + (2 x B4 - B2))`
- Typical range: -1 to 1
- Indicative reading: below 0.2: Sparse or no vegetation; 0.2 to 0.5: Moderate vegetation; 0.5 and above: Dense vegetation.
- Used for: Vegetation monitoring under haze, smoke or dust.
- Limits: Gamma = 1 is a default; correction quality depends on aerosol type.
- Source: Kaufman, Y., Tanre, D. (1992). Atmospherically resistant vegetation index (ARVI) for EOS-MODIS. IEEE Transactions on Geoscience and Remote Sensing 30, 261-270. [Link](https://doi.org/10.1109/36.134076)

<a id="mcari2"></a>

### MCARI2: Modified Chlorophyll Absorption in Reflectance Index 2

Category: Vegetation. Sensors: Sentinel-2 and Landsat.

Modified chlorophyll absorption index with a soil correction, designed to estimate green LAI.

- Formula: `1.5 x (2.5 x (NIR - Red) - 1.3 x (NIR - Green)) / sqrt((2 x NIR + 1)^2 - (6 x NIR - 5 x sqrt(Red)) - 0.5)`
- Sentinel-2: `1.5 x (2.5 x (B8 - B4) - 1.3 x (B8 - B3)) / sqrt((2 x B8 + 1)^2 - (6 x B8 - 5 x sqrt(B4)) - 0.5)`
- Landsat 8-9: `1.5 x (2.5 x (B5 - B4) - 1.3 x (B5 - B3)) / sqrt((2 x B5 + 1)^2 - (6 x B5 - 5 x sqrt(B4)) - 0.5)`
- Typical range: -1 to 5
- Indicative reading: below 1.0: Low chlorophyll content; 1.0 to 3.0: Moderate chlorophyll content; 3.0 and above: High chlorophyll content.
- Used for: LAI estimation, little affected by chlorophyll variations.
- Limits: Formula from hyperspectral bands, applied here to broadband green, red and NIR.
- Source: Haboudane, D. (2004). Hyperspectral vegetation indices and novel algorithms for predicting green LAI of crop canopies: Modeling and validation in the context of precision agriculture. Remote Sensing of Environment 90, 337-352. [Link](https://doi.org/10.1016/j.rse.2003.12.013)

<a id="clre"></a>

### ClRE: Chlorophyll Index Red Edge

Category: Chlorophyll and Red Edge. Sensors: Sentinel-2 only.

Red-edge chlorophyll index: NIR / RedEdge1 - 1. Linear with canopy chlorophyll over a wide range.

- Formula: `NIR / RedEdge1 - 1`
- Sentinel-2: `B8 / B5 - 1`
- Typical range: 0 to 10
- Indicative reading: below 1.0: Low chlorophyll content; 1.0 to 3.0: Moderate chlorophyll content; 3.0 and above: High chlorophyll content.
- Used for: Canopy chlorophyll and nitrogen content.
- Limits: Sentinel-2 only; empirical relation needs local calibration.
- Source: Gitelson, A.A., Gritz, Y., Merzlyak, M.N. (2003). Relationships between leaf chlorophyll content and spectral reflectance and algorithms for non-destructive chlorophyll assessment in higher plant leaves. Journal of Plant Physiology 160, 271-282. [Link](https://doi.org/10.1078/0176-1617-00887)

<a id="mtci"></a>

### MTCI: MERIS Terrestrial Chlorophyll Index

Category: Chlorophyll and Red Edge. Sensors: Sentinel-2 only.

MERIS Terrestrial Chlorophyll Index adapted to Sentinel-2: (B6 - B5) / (B5 - B4).

- Formula: `(RedEdge2 - RedEdge1) / (RedEdge1 - Red)`
- Sentinel-2: `(B6 - B5) / (B5 - B4)`
- Typical range: 0 to 10
- Indicative reading: below 1.0: Low chlorophyll content; 1.0 to 3.0: Moderate chlorophyll content; 3.0 and above: High chlorophyll content.
- Used for: Canopy chlorophyll content, nitrogen status.
- Limits: Sentinel-2 only; unstable where B5 is close to B4 (bare soil, water).
- Source: Dash, J., Curran, P.J. (2004). The MERIS terrestrial chlorophyll index. International Journal of Remote Sensing 25, 5403-5413. [Link](https://doi.org/10.1080/0143116042000274015)

<a id="rendvi"></a>

### RENDVI: Red Edge Normalized Difference Vegetation Index

Category: Chlorophyll and Red Edge. Sensors: Sentinel-2 only.

Red-edge NDVI between the two red-edge bands (B6 740 nm and B5 705 nm).

- Formula: `(RedEdge2 - RedEdge1) / (RedEdge2 + RedEdge1)`
- Sentinel-2: `(B6 - B5) / (B6 + B5)`
- Typical range: -1 to 1
- Indicative reading: below 0.05: Low chlorophyll content; 0.05 to 0.2: Moderate chlorophyll content; 0.2 and above: High chlorophyll content.
- Used for: Chlorophyll content and early stress detection.
- Limits: Sentinel-2 only; small reflectance differences, sensitive to noise.
- Source: Gitelson, A., Merzlyak, M.N. (1994). Spectral Reflectance Changes Associated with Autumn Senescence of Aesculus hippocastanum L. and Acer platanoides L. Leaves. Spectral Features and Relation to Chlorophyll Estimation. Journal of Plant Physiology 143, 286-292. [Link](https://doi.org/10.1016/s0176-1617(11)81633-0)

<a id="ndre2"></a>

### NDRE2: Normalized Difference Red Edge 2

Category: Chlorophyll and Red Edge. Sensors: Sentinel-2 only.

Normalized difference between NIR and the second red-edge band (B6, 740 nm). A band variant of NDRE.

- Formula: `(NIR - RedEdge2) / (NIR + RedEdge2)`
- Sentinel-2: `(B8 - B6) / (B8 + B6)`
- Typical range: -1 to 1
- Indicative reading: below 0.2: Low chlorophyll content; 0.2 to 0.4: Moderate chlorophyll content; 0.4 and above: High chlorophyll content.
- Used for: Chlorophyll in dense canopies; compare with NDRE to see the band effect.
- Limits: Sentinel-2 only. B6 is close to the NIR plateau, so values stay low.
- Source: Gitelson, A., Merzlyak, M.N. (1994). Quantitative estimation of chlorophyll-a using reflectance spectra: Experiments with autumn chestnut and maple leaves. Journal of Photochemistry and Photobiology B: Biology 22, 247-252. [Link](https://doi.org/10.1016/1011-1344(93)06963-4)

<a id="cvi"></a>

### CVI: Chlorophyll Vegetation Index

Category: Chlorophyll and Red Edge. Sensors: Sentinel-2 and Landsat.

Chlorophyll Vegetation Index: NIR x Red / Green squared.

- Formula: `(NIR x Red) / Green^2`
- Sentinel-2: `(B8 x B4) / B3^2`
- Landsat 8-9: `(B5 x B4) / B3^2`
- Typical range: 0 to 10
- Indicative reading: below 1.0: Low chlorophyll content; 1.0 to 3.0: Moderate chlorophyll content; 3.0 and above: High chlorophyll content.
- Used for: Leaf chlorophyll estimation in crops at field level.
- Limits: Unbounded ratio; sensitive to soil background at low cover.
- Source: Vincini, M., Frazzi, E. (2010). Comparing narrow and broad-band vegetation indices to estimate leaf chlorophyll content in planophile crop canopies. Precision Agriculture 12, 334-344. [Link](https://doi.org/10.1007/s11119-010-9204-3)

<a id="lci"></a>

### LCI: Leaf Chlorophyll Index

Category: Chlorophyll and Red Edge. Sensors: Sentinel-2 only.

Leaf Chlorophyll Index: (NIR - RedEdge1) / (NIR + Red).

- Formula: `(NIR - RedEdge1) / (NIR + Red)`
- Sentinel-2: `(B8 - B5) / (B8 + B4)`
- Typical range: -1 to 1
- Indicative reading: below 0.0: Low chlorophyll content; 0.0 to 0.2: Moderate chlorophyll content; 0.2 and above: High chlorophyll content.
- Used for: Chlorophyll content with reduced sensitivity to leaf structure.
- Limits: Developed on leaves (Eucalyptus); canopy use needs calibration. Sentinel-2 only.
- Source: Datt, B. (1999). Visible/near infrared reflectance and chlorophyll content in Eucalyptus leaves. International Journal of Remote Sensing 20, 2741-2759. [Link](https://doi.org/10.1080/014311699211778)

<a id="ndwi"></a>

### NDWI: Normalized Difference Water Index

Category: Water and Moisture. Sensors: Sentinel-2 and Landsat.

McFeeters NDWI: (Green - NIR) / (Green + NIR). Positive over open water.

- Formula: `(Green - NIR) / (Green + NIR)`
- Sentinel-2: `(B3 - B8) / (B3 + B8)`
- Landsat 8-9: `(B3 - B5) / (B3 + B5)`
- Typical range: -1 to 1
- Indicative reading: below -0.1: Dry; -0.1 to 0.2: Moderate moisture; 0.2 and above: Water / Very wet.
- Used for: Open water mapping, flooded fields, ponds and reservoirs.
- Limits: Built-up areas can also give positive values. Not a measure of leaf water (see NDMI).
- Source: McFeeters, S.K. (1996). The use of the Normalized Difference Water Index (NDWI) in the delineation of open water features. International Journal of Remote Sensing 17, 1425-1432. [Link](https://doi.org/10.1080/01431169608948714)

<a id="ndmi"></a>

### NDMI: Normalized Difference Moisture Index

Category: Water and Moisture. Sensors: Sentinel-2 and Landsat.

Normalized difference of NIR and SWIR1, sensitive to leaf and canopy water content.

- Formula: `(NIR - SWIR1) / (NIR + SWIR1)`
- Sentinel-2: `(B8 - B11) / (B8 + B11)`
- Landsat 8-9: `(B5 - B6) / (B5 + B6)`
- Typical range: -1 to 1
- Indicative reading: below -0.2: Water stressed; -0.2 to 0.2: Normal moisture; 0.2 and above: Well hydrated.
- Used for: Vegetation water stress, irrigation monitoring, fuel moisture.
- Limits: Also affected by canopy structure and soil moisture at low cover. Same formula as LSWI.
- Source: Wilson, E.H., Sader, S.A. (2002). Detection of forest harvest type using multiple dates of Landsat TM imagery. Remote Sensing of Environment 80, 385-396. [Link](https://doi.org/10.1016/s0034-4257(01)00318-2)

<a id="lswi"></a>

### LSWI: Land Surface Water Index

Category: Water and Moisture. Sensors: Sentinel-2 and Landsat.

Land Surface Water Index, same formula as NDMI. Kept under this name for paddy rice and wetland work.

- Formula: `(NIR - SWIR1) / (NIR + SWIR1)`
- Sentinel-2: `(B8 - B11) / (B8 + B11)`
- Landsat 8-9: `(B5 - B6) / (B5 + B6)`
- Typical range: -1 to 1
- Indicative reading: below 0.0: Dry surface; 0.0 to 0.3: Moderate water; 0.3 and above: High water content.
- Used for: Flooding and transplanting detection in paddy rice, surface wetness.
- Limits: Identical to NDMI.
- Source: Xiao, X., Hollinger, D., Aber, J., et al. (2004). Satellite-based modeling of gross primary production in an evergreen needleleaf forest. Remote Sensing of Environment 89, 519-534. [Link](https://doi.org/10.1016/j.rse.2003.11.008)

<a id="msi"></a>

### MSI: Moisture Stress Index

Category: Water and Moisture. Sensors: Sentinel-2 and Landsat.

Moisture Stress Index: SWIR1 / NIR. Rises when leaf water content falls.

- Formula: `SWIR1 / NIR`
- Sentinel-2: `B11 / B8`
- Landsat 8-9: `B6 / B5`
- Typical range: 0 to 3
- Indicative reading: below 1.0: Low stress / Good water; 1.0 to 2.0: Moderate stress; 2.0 and above: High water stress.
- Used for: Water stress and drought monitoring in vegetation.
- Limits: Inverse scale (higher = drier); affected by leaf area.
- Source: Hunt, E.R., Rock, B.N. (1989). Detection of changes in leaf water content using near- and middle-infrared reflectances. Remote Sensing of Environment 30, 43-54. [Link](https://doi.org/10.1016/0034-4257(89)90046-1)

<a id="mndwi"></a>

### MNDWI: Modified Normalized Difference Water Index

Category: Water and Moisture. Sensors: Sentinel-2 and Landsat.

Modified NDWI using SWIR1 instead of NIR, which separates water from built-up land better.

- Formula: `(Green - SWIR1) / (Green + SWIR1)`
- Sentinel-2: `(B3 - B11) / (B3 + B11)`
- Landsat 8-9: `(B3 - B6) / (B3 + B6)`
- Typical range: -1 to 1
- Indicative reading: below 0.0: No water; 0.0 to 0.3: Possible water; 0.3 and above: Water detected.
- Used for: Water mapping near towns and in mixed landscapes.
- Limits: Snow and some dark surfaces can be confused with water.
- Source: Xu, H. (2006). Modification of normalised difference water index (NDWI) to enhance open water features in remotely sensed imagery. International Journal of Remote Sensing 27, 3025-3033. [Link](https://doi.org/10.1080/01431160600589179)

<a id="wri"></a>

### WRI: Water Ratio Index

Category: Water and Moisture. Sensors: Sentinel-2 and Landsat.

Water Ratio Index: (Green + Red) / (NIR + SWIR1). Values above 1 usually mean water.

- Formula: `(Green + Red) / (NIR + SWIR1)`
- Sentinel-2: `(B3 + B4) / (B8 + B11)`
- Landsat 8-9: `(B3 + B4) / (B5 + B6)`
- Typical range: 0 to 3
- Indicative reading: below 0.5: Dry land; 0.5 to 1.0: Moist; 1.0 and above: Water.
- Used for: Open water and very wet surfaces.
- Limits: Threshold varies with turbidity and sensor.
- Source: Shen, L., Li, C. (2010). Water body extraction from Landsat ETM+ imagery using adaboost algorithm. 18th International Conference on Geoinformatics, 1-4. [Link](https://doi.org/10.1109/geoinformatics.2010.5567762)

<a id="awei"></a>

### AWEI: Automated Water Extraction Index

Category: Water and Moisture. Sensors: Sentinel-2 and Landsat.

Automated Water Extraction Index (no-shadow version): 4 (Green - SWIR1) - (0.25 NIR + 2.75 SWIR2).

- Formula: `4×(Green - SWIR1) - (0.25×NIR + 2.75×SWIR2)`
- Sentinel-2: `4×(B3 - B11) - (0.25×B8 + 2.75×B12)`
- Landsat 8-9: `4×(B3 - B6) - (0.25×B5 + 2.75×B7)`
- Typical range: -3 to 3
- Indicative reading: below 0.0: No water; 0.0 and above: Water.
- Used for: Water extraction with a threshold near zero, in areas without strong shadows.
- Limits: Terrain and building shadows can be classed as water; the shadow version (AWEIsh) handles them better.
- Source: Feyisa, G.L., Meilby, H., Fensholt, R., Proud, S.R. (2014). Automated Water Extraction Index: A new technique for surface water mapping using Landsat imagery. Remote Sensing of Environment 140, 23-35. [Link](https://doi.org/10.1016/j.rse.2013.08.029)

<a id="s2wi"></a>

### S2WI: Sentinel-2 Water Index

Category: Water and Moisture. Sensors: Sentinel-2 only.

Sentinel-2 Water Index: (RedEdge1 - SWIR2) / (RedEdge1 + SWIR2).

- Formula: `(RedEdge1 - SWIR2) / (RedEdge1 + SWIR2)`
- Sentinel-2: `(B5 - B12) / (B5 + B12)`
- Typical range: -1 to 1
- Indicative reading: below 0: Land; 0 and above: Likely water.
- Used for: Surface water mapping with Sentinel-2.
- Limits: Sentinel-2 only.
- Source: Jiang, W., Ni, Y., Pang, Z., et al. (2021). An Effective Water Body Extraction Method with New Water Index for Sentinel-2 Imagery. Water 13, 1647. [Link](https://doi.org/10.3390/w13121647)

<a id="nmdi"></a>

### NMDI: Normalized Multi-band Drought Index

Category: Water and Moisture. Sensors: Sentinel-2 and Landsat.

Normalized Multi-band Drought Index using NIR and the SWIR1 - SWIR2 difference.

- Formula: `(NIR - (SWIR1 - SWIR2)) / (NIR + (SWIR1 - SWIR2))`
- Sentinel-2: `(B8 - (B11 - B12)) / (B8 + (B11 - B12))`
- Landsat 8-9: `(B5 - (B6 - B7)) / (B5 + (B6 - B7))`
- Typical range: -1 to 1
- Indicative reading: below 0.0: Dry canopy; 0.0 to 0.4: Moderate moisture; 0.4 and above: High canopy moisture.
- Used for: Soil and vegetation moisture, drought monitoring, fire risk.
- Limits: Behaviour differs between bare soil and vegetation; read with a land cover mask.
- Source: Wang, L., Qu, J.J. (2007). NMDI: A normalized multi-band drought index for monitoring soil and vegetation moisture with satellite remote sensing. Geophysical Research Letters 34. [Link](https://doi.org/10.1029/2007gl031021)

<a id="gvmi"></a>

### GVMI: Global Vegetation Moisture Index

Category: Water and Moisture. Sensors: Sentinel-2 and Landsat.

Global Vegetation Moisture Index, NIR and SWIR with small offsets that limit atmospheric effects.

- Formula: `((NIR + 0.1) - (SWIR1 + 0.02)) / ((NIR + 0.1) + (SWIR1 + 0.02))`
- Sentinel-2: `((B8 + 0.1) - (B11 + 0.02)) / ((B8 + 0.1) + (B11 + 0.02))`
- Landsat 8-9: `((B5 + 0.1) - (B6 + 0.02)) / ((B5 + 0.1) + (B6 + 0.02))`
- Typical range: -1 to 1
- Indicative reading: below 0.2: Dry vegetation; 0.2 to 0.5: Moderate moisture; 0.5 and above: High vegetation moisture.
- Used for: Vegetation water content at regional scale.
- Limits: Designed for SPOT VEGETATION bands; values with Sentinel-2 and Landsat are approximate.
- Source: Ceccato, P., Gobron, N., Flasse, S., et al. (2002). Designing a spectral index to estimate vegetation water content from remote sensing data: Part 1. Remote Sensing of Environment 82, 188-197. [Link](https://doi.org/10.1016/s0034-4257(02)00037-8)

<a id="nwi"></a>

### NWI: New Water Index

Category: Water and Moisture. Sensors: Sentinel-2 and Landsat.

New Water Index comparing blue with the sum of NIR and both SWIR bands.

- Formula: `(Blue - (NIR + SWIR1 + SWIR2)) / (Blue + (NIR + SWIR1 + SWIR2))`
- Sentinel-2: `(B2 - (B8 + B11 + B12)) / (B2 + (B8 + B11 + B12))`
- Landsat 8-9: `(B2 - (B5 + B6 + B7)) / (B2 + (B5 + B6 + B7))`
- Typical range: -1 to 1
- Indicative reading: below 0.0: Land surfaces; 0.0 and above: Water surfaces.
- Used for: Open water extraction, including small water bodies.
- Limits: Turbid water and shadows can reduce contrast.
- Source: New Water Index (NWI). Remote Sensing Technology and Application, 2009, issue 2, 167. doi:10.11873/j.issn.1004-0323.2009.2.167 (reference as listed in the Awesome Spectral Indices catalogue). [Link](https://doi.org/10.11873/j.issn.1004-0323.2009.2.167)

<a id="mbwi"></a>

### MBWI: Multi-Band Water Index

Category: Water and Moisture. Sensors: Sentinel-2 and Landsat.

Multi-Band Water Index: 2 Green - Red - NIR - SWIR1 - SWIR2.

- Formula: `2 x Green - Red - NIR - SWIR1 - SWIR2`
- Sentinel-2: `2 x B3 - B4 - B8 - B11 - B12`
- Landsat 8-9: `2 x B3 - B4 - B5 - B6 - B7`
- Typical range: -2 to 1
- Indicative reading: below 0: Land; 0 and above: Likely water.
- Used for: Water mapping in urban and mountainous areas with shadows.
- Limits: Threshold must be set per scene (often near zero).
- Source: Wang, X., Xie, S., Zhang, X., et al. (2018). A robust Multi-Band Water Index (MBWI) for automated extraction of surface water from Landsat 8 OLI imagery. International Journal of Applied Earth Observation and Geoinformation 68, 73-91. [Link](https://doi.org/10.1016/j.jag.2018.01.018)

<a id="bsi"></a>

### BSI: Bare Soil Index

Category: Soil. Sensors: Sentinel-2 and Landsat.

Bare Soil Index: ((SWIR1 + Red) - (NIR + Blue)) / ((SWIR1 + Red) + (NIR + Blue)).

- Formula: `((SWIR1+Red)-(NIR+Blue)) / ((SWIR1+Red)+(NIR+Blue))`
- Sentinel-2: `((B11+B4)-(B8+B2)) / ((B11+B4)+(B8+B2))`
- Landsat 8-9: `((B6+B4)-(B5+B2)) / ((B6+B4)+(B5+B2))`
- Typical range: -1 to 1
- Indicative reading: below 0.0: Vegetated; 0.0 to 0.3: Partially bare; 0.3 and above: Bare soil.
- Used for: Mapping bare or ploughed soil, separating soil from vegetation.
- Limits: Built-up areas can look like bare soil.
- Source: Rikimaru, A., Roy, P.S., Miyatake, S. (2002). Tropical forest cover density mapping. Tropical Ecology 43(1), 39-47. [Link](http://citeseerx.ist.psu.edu/viewdoc/download?doi=10.1.1.465.8749&rep=rep1&type=pdf)

<a id="ri"></a>

### RI: Redness Index

Category: Soil. Sensors: Sentinel-2 and Landsat.

Redness Index: Red squared / (Blue x Green cubed). Responds to hematite (iron oxide) in soils.

- Formula: `Red² / (Blue × Green³)`
- Sentinel-2: `B4² / (B2 × B3³)`
- Landsat 8-9: `B4² / (B2 × B3³)`
- Typical range: 0 to 10
- Indicative reading: below 2.0: Low redness; 2.0 to 5.0: Moderate; 5.0 and above: High iron / Erosion risk.
- Used for: Iron oxide content and soil colour in bare, dry soils.
- Limits: Only meaningful on bare soil; very sensitive to low blue and green values.
- Source: Mathieu, R., Pouget, M., Cervelle, B., Escadafal, R. (1998). Relationships between Satellite-Based Radiometric Indices Simulated Using Laboratory Reflectance Data and Typic Soil Color of an Arid Environment. Remote Sensing of Environment 66, 17-28. [Link](https://doi.org/10.1016/s0034-4257(98)00030-3)

<a id="ndti"></a>

### NDTI: Normalized Difference Tillage Index

Category: Soil. Sensors: Sentinel-2 and Landsat.

Normalized Difference Tillage Index: (SWIR1 - SWIR2) / (SWIR1 + SWIR2). Crop residue raises the value.

- Formula: `(SWIR1 - SWIR2) / (SWIR1 + SWIR2)`
- Sentinel-2: `(B11 - B12) / (B11 + B12)`
- Landsat 8-9: `(B6 - B7) / (B6 + B7)`
- Typical range: -1 to 1
- Indicative reading: below 0.0: No residue / tilled; 0.0 and above: Crop residue present.
- Used for: Crop residue cover and tillage practice mapping after harvest.
- Limits: Soil and residue moisture strongly affect the values; green vegetation must be masked.
- Source: Van Deventer, A.P., Ward, A.D., Gowda, P.H., Lyon, J.G. (1997). Using Thematic Mapper data to identify contrasting soil plains and tillage practices. Photogrammetric Engineering and Remote Sensing 63(1), 87-93. [Link](https://www.asprs.org/wp-content/uploads/pers/1997journal/jan/1997_jan_87-93.pdf)

<a id="ci"></a>

### CI: Clay Minerals Ratio

Category: Soil. Sensors: Sentinel-2 and Landsat.

Clay minerals ratio: SWIR1 / SWIR2. Clay minerals absorb near 2.2 micrometres (SWIR2), so clay-rich surfaces give higher ratios.

- Formula: `SWIR1 / SWIR2`
- Sentinel-2: `B11 / B12`
- Landsat 8-9: `B6 / B7`
- Typical range: 0 to 3
- Indicative reading: below 1.0: Weak clay signal (relative); 1.0 and above: Stronger clay signal (relative).
- Used for: Exploratory clay and alteration mapping on bare soil and rock.
- Limits: Broadband approximation of a narrow absorption feature; vegetation and moisture interfere.
- Source: Drury, S.A. (1987). Image Interpretation in Geology. Allen and Unwin, London.

<a id="gsavi"></a>

### GSAVI: Green Soil Adjusted Vegetation Index

Category: Soil. Sensors: Sentinel-2 and Landsat.

SAVI computed with the green band instead of red.

- Formula: `((NIR - Green) / (NIR + Green + 0.5)) × 1.5`
- Sentinel-2: `((B8 - B3) / (B8 + B3 + 0.5)) × 1.5`
- Landsat 8-9: `((B5 - B3) / (B5 + B3 + 0.5)) × 1.5`
- Typical range: -1.5 to 1.5
- Indicative reading: below 0.2: Bare; 0.2 to 0.5: Some vegetation; 0.5 and above: Good cover.
- Used for: Chlorophyll-related vegetation signal over sparse cover.
- Limits: Same soil factor caveats as SAVI.
- Source: Sripada, R.P., Heiniger, R.W., White, J.G., Weisz, R. (2005). Aerial Color Infrared Photography for Determining Late-Season Nitrogen Requirements in Corn. Agronomy Journal 97, 1443-1451. [Link](https://doi.org/10.2134/agronj2004.0314)

<a id="tsavi"></a>

### TSAVI: Transformed Soil Adjusted Vegetation Index

Category: Soil. Sensors: Sentinel-2 and Landsat.

Transformed soil-adjusted index based on a soil line (slope and intercept).

- Formula: `(s×(NIR - s×Red - a)) / (a×NIR + Red - a×s + 0.08×(1+s²))`
- Sentinel-2: `s=1.0, a=0.08 applied to (B8, B4)`
- Landsat 8-9: `s=1.0, a=0.08 applied to (B5, B4)`
- Typical range: -1 to 1
- Indicative reading: below 0.2: Bare soil; 0.2 and above: Vegetation.
- Used for: Vegetation cover where a local soil line is known.
- Limits: This plugin uses generic soil line values; fit them on local bare soil for quantitative work.
- Source: Baret, F., Guyot, G., Major, D. (1989). TSAVI: a vegetation index which minimizes soil brightness effects on LAI and APAR estimation. 12th Canadian Symposium on Remote Sensing / IGARSS 1989, vol. 3, 1355-1358. [Link](https://doi.org/10.1109/igarss.1989.576128)

<a id="dbsi"></a>

### DBSI: Dry Bareness Index

Category: Soil. Sensors: Sentinel-2 and Landsat.

Dry Bareness Index: ((SWIR1 - Green) / (SWIR1 + Green)) - NDVI.

- Formula: `(SWIR1 - Green) / (SWIR1 + Green) - NDVI`
- Sentinel-2: `(B11 - B3) / (B11 + B3) - (B8 - B4) / (B8 + B4)`
- Landsat 8-9: `(B6 - B3) / (B6 + B3) - (B5 - B4) / (B5 + B4)`
- Typical range: -1 to 1
- Indicative reading: below 0: Vegetated or wet surface; 0 and above: Bare, dry surface.
- Used for: Bare soil mapping in dry climates, separating bare land from built-up areas.
- Limits: Developed for arid cities; humid soils give lower values.
- Source: Rasul, A., Balzter, H., Ibrahim, G.R.F., et al. (2018). Applying Built-Up and Bare-Soil Indices from Landsat 8 to Cities in Dry Climates. Land 7, 81. [Link](https://doi.org/10.3390/land7030081)

<a id="si"></a>

### SI: Salinity Index

Category: Soil. Sensors: Sentinel-2 and Landsat.

Salinity index SI = sqrt(Green x Red), linked to the brightness of salt crusts.

- Formula: `sqrt(Green x Red)`
- Sentinel-2: `sqrt(B3 x B4)`
- Landsat 8-9: `sqrt(B3 x B4)`
- Typical range: 0 to 1
- Indicative reading: below 0.15: Low salinity signal; 0.15 and above: High salinity signal.
- Used for: Exploratory soil salinity mapping in arid and semi-arid areas.
- Limits: Bright non-saline soils also give high values; needs field samples to calibrate.
- Source: Douaoui, A.E.K., Nicolas, H., Walter, C. (2006). Detecting salinity hazards within a semiarid context by means of combining soil and remote-sensing data. Geoderma 134, 217-230. [Link](https://doi.org/10.1016/j.geoderma.2005.10.009)

<a id="bi"></a>

### BI: Brightness Index

Category: Soil. Sensors: Sentinel-2 and Landsat.

Brightness Index: sqrt((Red squared + Green squared) / 2), the mean brightness of soil in the visible.

- Formula: `sqrt((Red^2 + Green^2) / 2)`
- Sentinel-2: `sqrt((B4^2 + B3^2) / 2)`
- Landsat 8-9: `sqrt((B4^2 + B3^2) / 2)`
- Typical range: 0 to 2
- Indicative reading: below 0.2: Dark surfaces; 0.2 to 0.5: Mixed surfaces; 0.5 and above: Bright surfaces.
- Used for: Soil brightness, crusting and degradation mapping on bare soil.
- Limits: Not specific to any soil property; moisture darkens soils.
- Source: Mathieu, R., Pouget, M., Cervelle, B., Escadafal, R. (1998). Relationships between Satellite-Based Radiometric Indices Simulated Using Laboratory Reflectance Data and Typic Soil Color of an Arid Environment. Remote Sensing of Environment 66, 17-28. [Link](https://doi.org/10.1016/s0034-4257(98)00030-3)

<a id="albedo"></a>

### ALBEDO: Shortwave Broadband Albedo

Category: Soil. Sensors: Sentinel-2 and Landsat.

Shortwave broadband albedo from Landsat-type bands with Liang's coefficients.

- Formula: `0.356 x Blue + 0.130 x Red + 0.373 x NIR + 0.085 x SWIR1 + 0.072 x SWIR2 - 0.0018`
- Sentinel-2: `0.356 x B2 + 0.130 x B4 + 0.373 x B8 + 0.085 x B11 + 0.072 x B12 - 0.0018`
- Landsat 8-9: `0.356 x B2 + 0.130 x B4 + 0.373 x B5 + 0.085 x B6 + 0.072 x B7 - 0.0018`
- Typical range: 0 to 1
- Indicative reading: below 0.15: Dark surfaces; 0.15 to 0.35: Mixed surfaces; 0.35 and above: Bright surfaces.
- Used for: Surface energy balance, land degradation, comparing surface brightness over time.
- Limits: Coefficients were derived for Landsat TM/ETM+; with Sentinel-2 the result is an approximation.
- Source: Liang, S. (2001). Narrowband to broadband conversions of land surface albedo I. Remote Sensing of Environment 76, 213-238. [Link](https://doi.org/10.1016/s0034-4257(00)00205-4)

<a id="tcariosavi"></a>

### TCARIOSAVI: TCARI / OSAVI Ratio

Category: Stress and Disease. Sensors: Sentinel-2 only.

TCARI / OSAVI ratio. TCARI responds to chlorophyll, OSAVI to canopy cover; the ratio reduces the effect of leaf area.

- Formula: `TCARI / OSAVI`
- Sentinel-2: `3 x ((B5 - B4) - 0.2 x (B5 - B3) x (B5 / B4)) / (1.16 x (B8 - B4) / (B8 + B4 + 0.16))`
- Typical range: 0 to 1.5
- Indicative reading: below 0.3: Higher chlorophyll (relative); 0.3 and above: Lower chlorophyll (relative).
- Used for: Chlorophyll and nitrogen deficiency mapping, largely independent of LAI.
- Limits: Sentinel-2 only; empirical relation with chlorophyll needs calibration.
- Source: Haboudane, D., Miller, J.R., Tremblay, N., et al. (2002). Integrated narrow-band vegetation indices for prediction of crop chlorophyll content for application to precision agriculture. Remote Sensing of Environment 81, 416-426. [Link](https://doi.org/10.1016/s0034-4257(02)00018-4)

<a id="ndyi"></a>

### NDYI: Normalized Difference Yellowness Index

Category: Stress and Disease. Sensors: Sentinel-2 and Landsat.

Normalized Difference Yellowness Index: (Green - Blue) / (Green + Blue).

- Formula: `(Green - Blue) / (Green + Blue)`
- Sentinel-2: `(B3 - B2) / (B3 + B2)`
- Landsat 8-9: `(B3 - B2) / (B3 + B2)`
- Typical range: -1 to 1
- Indicative reading: below 0: Little yellow signal; 0 and above: Yellow flowers or yellowing leaves.
- Used for: Yellow flowering (canola, rapeseed), leaf yellowing and senescence.
- Limits: Visible bands only; soil and atmosphere affect blue reflectance.
- Source: Sulik, J.J., Long, D.S. (2016). Spectral considerations for modeling yield of canola. Remote Sensing of Environment 184, 161-174. [Link](https://doi.org/10.1016/j.rse.2016.06.016)

<a id="cri"></a>

### CRI: Carotenoid Reflectance Index

Category: Stress and Disease. Sensors: Sentinel-2 only.

Carotenoid Reflectance Index (CRI700): 1/Blue - 1/RedEdge1.

- Formula: `(1 / Blue) - (1 / RedEdge1)`
- Sentinel-2: `(1 / B2) - (1 / B5)`
- Typical range: 0 to 30
- Indicative reading: below 3.0: Healthy; 3.0 and above: Possible disease.
- Used for: Carotenoid content, signs of stress and senescence.
- Limits: Broadband approximation of 510 nm and 700 nm; Sentinel-2 only; sensitive to noise in dark pixels.
- Source: Gitelson, A.A., Zur, Y., Chivkunova, O.B., Merzlyak, M.N. (2002). Assessing carotenoid content in plant leaves with reflectance spectroscopy. Photochemistry and Photobiology 75, 272-281. [Link](https://doi.org/10.1562/0031-8655(2002)0750272accipl2.0.co2)

<a id="ari"></a>

### ARI: Anthocyanin Reflectance Index

Category: Stress and Disease. Sensors: Sentinel-2 only.

Anthocyanin Reflectance Index: 1/Green - 1/RedEdge1.

- Formula: `(1/Green) - (1/RedEdge1)`
- Sentinel-2: `(1/B3) - (1/B5)`
- Typical range: 0 to 10
- Indicative reading: below 2.0: No stress; 2.0 and above: Frost/nutrient stress.
- Used for: Anthocyanin accumulation linked to stress, frost or senescence.
- Limits: Broadband approximation of 550 nm and 700 nm; Sentinel-2 only.
- Source: Gitelson, A.A., Merzlyak, M.N., Chivkunova, O.B. (2001). Optical properties and nondestructive estimation of anthocyanin content in plant leaves. Photochemistry and Photobiology 74, 38-45. [Link](https://doi.org/10.1562/0031-8655(2001)074<0038:opaneo>2.0.co;2)

<a id="sipi"></a>

### SIPI: Structure Insensitive Pigment Index

Category: Stress and Disease. Sensors: Sentinel-2 and Landsat.

Structure Insensitive Pigment Index: (NIR - Blue) / (NIR - Red). Tracks the carotenoid to chlorophyll ratio.

- Formula: `(NIR - Blue) / (NIR - Red)`
- Sentinel-2: `(B8 - B2) / (B8 - B4)`
- Landsat 8-9: `(B5 - B2) / (B5 - B4)`
- Typical range: 0 to 2
- Indicative reading: below 1.0: Healthy pigments; 1.0 and above: Pigment stress.
- Used for: Plant stress and senescence, pigment changes.
- Limits: Original uses 445 nm; blue band is an approximation. Unstable where NIR is close to red.
- Source: Penuelas, J., Baret, F., Filella, I. (1995). Semi-empirical indices to assess carotenoids/chlorophyll a ratio from leaf spectral reflectance. Photosynthetica 31(2), 221-230. [Link](https://eurekamag.com/research/009/395/009395053.php)

<a id="psri"></a>

### PSRI: Plant Senescence Reflectance Index

Category: Stress and Disease. Sensors: Sentinel-2 only.

Plant Senescence Reflectance Index: (Red - Blue) / RedEdge2.

- Formula: `(Red - Blue) / RedEdge2`
- Sentinel-2: `(B4 - B2) / B6`
- Typical range: -1 to 1
- Indicative reading: below 0.0: Young/healthy; 0.0 and above: Senescent/aging.
- Used for: Leaf senescence, fruit ripening and crop maturity.
- Limits: Sentinel-2 only (B6 at 740 nm stands for the original 750 nm).
- Source: Merzlyak, M.N., Gitelson, A.A., Chivkunova, O.B., Rakitin, V.Y. (1999). Non-destructive optical detection of pigment changes during leaf senescence and fruit ripening. Physiologia Plantarum 106, 135-141. [Link](https://doi.org/10.1034/j.1399-3054.1999.106119.x)

<a id="dswi"></a>

### DSWI: Disease Water Stress Index

Category: Stress and Disease. Sensors: Sentinel-2 and Landsat.

Disease-Water Stress Index: (NIR + Green) / (SWIR1 + Red).

- Formula: `(NIR + Green) / (SWIR1 + Red)`
- Sentinel-2: `(B8 + B3) / (B11 + B4)`
- Landsat 8-9: `(B5 + B3) / (B6 + B4)`
- Typical range: 0 to 5
- Indicative reading: below 1.0: Stressed; 1.0 and above: Healthy.
- Used for: Combined disease and water stress in crops and plantations.
- Limits: Does not separate disease from drought; field checks needed.
- Source: Apan, A., Held, A., Phinn, S., Markley, J. (2004). Detecting sugarcane 'orange rust' disease using EO-1 Hyperion hyperspectral imagery. International Journal of Remote Sensing 25, 489-498. [Link](https://doi.org/10.1080/01431160310001618031)

<a id="rvsi"></a>

### RVSI: Red Edge Vegetation Stress Index

Category: Stress and Disease. Sensors: Sentinel-2 only.

Red-edge Vegetation Stress Index: mean of RedEdge1 and RedEdge3 minus RedEdge2.

- Formula: `((RedEdge1 + RedEdge3) / 2) - RedEdge2`
- Sentinel-2: `((B5 + B7) / 2) - B6`
- Typical range: -0.1 to 0.1
- Indicative reading: below 0.0: No stress; 0.0 and above: Stressed.
- Used for: Early stress detection from the shape of the red edge.
- Limits: Sentinel-2 approximation of the original 714, 733 and 752 nm bands; small values sensitive to noise.
- Source: Merton, R., Huntington, J. (1999). Early simulation results of the ARIES-1 satellite sensor for multi-temporal vegetation research derived from AVIRIS. Proceedings of the Eighth Annual JPL Airborne Earth Science Workshop, Pasadena.

<a id="lai"></a>

### LAI: Leaf Area Index

Category: Crop Specific. Sensors: Sentinel-2 and Landsat.

Leaf area index estimated from EVI with an empirical equation (3.618 EVI - 0.118).

- Formula: `3.618 × EVI - 0.118`
- Sentinel-2: `3.618 × EVI(B8,B4,B2) - 0.118`
- Landsat 8-9: `3.618 × EVI(B5,B4,B2) - 0.118`
- Typical range: 0 to 8
- Indicative reading: below 1.0: Low biomass; 1.0 to 4.0: Moderate biomass; 4.0 and above: High biomass.
- Used for: Rough leaf area mapping when no local calibration exists.
- Limits: The equation was fitted on one agricultural site in Denmark; treat values as relative.
- Source: Boegh, E., Soegaard, H., Broge, N., et al. (2002). Airborne multispectral data for quantifying leaf area index, nitrogen concentration, and photosynthetic efficiency in agriculture. Remote Sensing of Environment 81, 179-193. [Link](https://doi.org/10.1016/s0034-4257(01)00342-x)

<a id="ccci"></a>

### CCCI: Canopy Chlorophyll Content Index

Category: Crop Specific. Sensors: Sentinel-2 only.

Canopy Chlorophyll Content Index, simplified here as NDRE / NDVI.

- Formula: `NDRE / NDVI`
- Sentinel-2: `((B8-B5)/(B8+B5)) / ((B8-B4)/(B8+B4))`
- Typical range: 0 to 2
- Indicative reading: below 0.5: Low nitrogen; 0.5 to 1.0: Moderate; 1.0 and above: Good nitrogen.
- Used for: Nitrogen status of cereals at canopy level, independent of cover.
- Limits: Simplified version of the original two-dimensional index; Sentinel-2 only.
- Source: Fitzgerald, G., Rodriguez, D., O'Leary, G. (2010). Measuring and predicting canopy nitrogen nutrition in wheat using a spectral index—The canopy chlorophyll content index (CCCI). Field Crops Research 116, 318-324. [Link](https://doi.org/10.1016/j.fcr.2010.01.010)

<a id="gcvi"></a>

### GCVI: Green Chlorophyll Vegetation Index

Category: Crop Specific. Sensors: Sentinel-2 and Landsat.

Green chlorophyll index: NIR / Green - 1.

- Formula: `(NIR / Green) - 1`
- Sentinel-2: `(B8 / B3) - 1`
- Landsat 8-9: `(B5 / B3) - 1`
- Typical range: 0 to 20
- Indicative reading: below 3.0: Low chlorophyll; 3.0 to 8.0: Moderate; 8.0 and above: High yield potential.
- Used for: Canopy chlorophyll, nitrogen and yield models in maize and soybean.
- Limits: Empirical; relation with chlorophyll depends on crop and stage.
- Source: Gitelson, A.A., Gritz, Y., Merzlyak, M.N. (2003). Relationships between leaf chlorophyll content and spectral reflectance and algorithms for non-destructive chlorophyll assessment in higher plant leaves. Journal of Plant Physiology 160, 271-282. [Link](https://doi.org/10.1078/0176-1617-00887)

<a id="wdrvi"></a>

### WDRVI: Wide Dynamic Range Vegetation Index

Category: Crop Specific. Sensors: Sentinel-2 and Landsat.

Wide Dynamic Range Vegetation Index: NDVI with NIR weighted by 0.1.

- Formula: `(0.1×NIR - Red) / (0.1×NIR + Red)`
- Sentinel-2: `(0.1×B8 - B4) / (0.1×B8 + B4)`
- Landsat 8-9: `(0.1×B5 - B4) / (0.1×B5 + B4)`
- Typical range: -1 to 1
- Indicative reading: below 0.0: Low biomass; 0.0 and above: High biomass.
- Used for: High-biomass crops (maize, sugarcane) where NDVI saturates.
- Limits: Weight 0.1 is a default; values are mostly negative.
- Source: Gitelson, A.A. (2004). Wide Dynamic Range Vegetation Index for Remote Quantification of Biophysical Characteristics of Vegetation. Journal of Plant Physiology 161, 165-173. [Link](https://doi.org/10.1078/0176-1617-01176)

<a id="mcari"></a>

### MCARI: Modified Chlorophyll Absorption in Reflectance Index

Category: Crop Specific. Sensors: Sentinel-2 only.

Modified Chlorophyll Absorption in Reflectance Index, based on the depth of chlorophyll absorption around 670 nm.

- Formula: `((RedEdge1 - Red) - 0.2×(RedEdge1 - Green)) × (RedEdge1 / Red)`
- Sentinel-2: `((B5-B4) - 0.2×(B5-B3)) × (B5/B4)`
- Typical range: 0 to 1
- Indicative reading: below 0.2: Low chlorophyll; 0.2 and above: Good chlorophyll.
- Used for: Leaf chlorophyll in crops, usually combined with OSAVI.
- Limits: Strongly influenced by LAI and soil when used alone; Sentinel-2 only.
- Source: Daughtry, C. (2000). Estimating Corn Leaf Chlorophyll Concentration from Leaf and Canopy Reflectance. Remote Sensing of Environment 74, 229-239. [Link](https://doi.org/10.1016/s0034-4257(00)00113-9)

<a id="tcari"></a>

### TCARI: Transformed Chlorophyll Absorption in Reflectance Index

Category: Crop Specific. Sensors: Sentinel-2 only.

Transformed CARI, a chlorophyll absorption index with reduced background effects.

- Formula: `3×((RedEdge1-Red) - 0.2×(RedEdge1-Green) × (RedEdge1/Red))`
- Sentinel-2: `3×((B5-B4) - 0.2×(B5-B3)×(B5/B4))`
- Typical range: 0 to 3
- Indicative reading: below 0.5: Low chlorophyll; 0.5 and above: Good chlorophyll.
- Used for: Chlorophyll mapping, numerator of TCARI/OSAVI.
- Limits: Still sensitive to LAI when used alone; Sentinel-2 only.
- Source: Haboudane, D., Miller, J.R., Tremblay, N., et al. (2002). Integrated narrow-band vegetation indices for prediction of crop chlorophyll content for application to precision agriculture. Remote Sensing of Environment 81, 416-426. [Link](https://doi.org/10.1016/s0034-4257(02)00018-4)

<a id="ireci"></a>

### IRECI: Inverted Red Edge Chlorophyll Index

Category: Crop Specific. Sensors: Sentinel-2 only.

Inverted Red-Edge Chlorophyll Index using B7, B4, B5 and B6.

- Formula: `(RedEdge3 - Red) / (RedEdge1 / RedEdge2)`
- Sentinel-2: `(B7 - B4) / (B5 / B6)`
- Typical range: 0 to 5
- Indicative reading: below 1.0: Low chlorophyll; 1.0 and above: High chlorophyll.
- Used for: Canopy chlorophyll content with Sentinel-2.
- Limits: Sentinel-2 only.
- Source: Frampton, W.J., Dash, J., Watmough, G., Milton, E.J. (2013). Evaluating the capabilities of Sentinel-2 for quantitative estimation of biophysical variables in vegetation. ISPRS Journal of Photogrammetry and Remote Sensing 82, 83-92. [Link](https://doi.org/10.1016/j.isprsjprs.2013.04.007)

<a id="s2rep"></a>

### S2REP: Sentinel-2 Red Edge Position

Category: Crop Specific. Sensors: Sentinel-2 only.

Sentinel-2 red-edge position in nanometres, by linear interpolation between B4, B5, B6 and B7.

- Formula: `705 + 35 x ((RedEdge3 + Red) / 2 - RedEdge1) / (RedEdge2 - RedEdge1)`
- Sentinel-2: `705 + 35 x ((B7 + B4) / 2 - B5) / (B6 - B5)`
- Typical range: 700 to 750
- Indicative reading: below 718: Low chlorophyll; 718 and above: High chlorophyll.
- Used for: Chlorophyll and nitrogen status; position shifts to longer wavelengths with more chlorophyll.
- Limits: Sentinel-2 only; values outside about 690-760 nm indicate non-vegetated pixels.
- Source: Frampton, W.J., Dash, J., Watmough, G., Milton, E.J. (2013). Evaluating the capabilities of Sentinel-2 for quantitative estimation of biophysical variables in vegetation. ISPRS Journal of Photogrammetry and Remote Sensing 82, 83-92. [Link](https://doi.org/10.1016/j.isprsjprs.2013.04.007)

<a id="nbr"></a>

### NBR: Normalized Burn Ratio

Category: Burn. Sensors: Sentinel-2 and Landsat.

Normalized Burn Ratio: (NIR - SWIR2) / (NIR + SWIR2).

- Formula: `(NIR - SWIR2) / (NIR + SWIR2)`
- Sentinel-2: `(B8 - B12) / (B8 + B12)`
- Landsat 8-9: `(B5 - B7) / (B5 + B7)`
- Typical range: -1 to 1
- Indicative reading: below -0.1: Burned area; -0.1 to 0.2: Moderate burn; 0.2 and above: Unburned / Healthy.
- Used for: Burned area mapping; the pre/post-fire difference (dNBR) measures burn severity.
- Limits: A single date gives burned area, not severity; vegetation dryness also lowers NBR.
- Source: Key, C.H., Benson, N.C. (2002). Measuring and remote sensing of burn severity. In: Coffelt, J., Livingston, R.K. (eds), Second U.S. Geological Survey Wildland Fire Workshop, Los Alamos, New Mexico, October 31 - November 3, 2000. USGS Open-File Report 02-11. [Link](https://doi.org/10.3133/ofr0211)

<a id="nbr2"></a>

### NBR2: Normalized Burn Ratio 2

Category: Burn. Sensors: Sentinel-2 and Landsat.

Normalized Burn Ratio 2: (SWIR1 - SWIR2) / (SWIR1 + SWIR2).

- Formula: `(SWIR1 - SWIR2) / (SWIR1 + SWIR2)`
- Sentinel-2: `(B11 - B12) / (B11 + B12)`
- Landsat 8-9: `(B6 - B7) / (B6 + B7)`
- Typical range: -1 to 1
- Indicative reading: below 0.0: Burned; 0.0 and above: Unburned.
- Used for: Post-fire recovery and residual burn signal.
- Limits: Same formula as NDTI; soil and residue moisture affect it.
- Source: U.S. Geological Survey. Landsat Normalized Burn Ratio 2 (NBR2). Landsat product guide. [Link](https://www.usgs.gov/core-science-systems/nli/landsat/landsat-normalized-burn-ratio-2)

<a id="bai"></a>

### BAI: Burn Area Index

Category: Burn. Sensors: Sentinel-2 and Landsat.

Burned Area Index: inverse distance to a charcoal reference point in red/NIR space.

- Formula: `1 / ((0.1 - Red)² + (0.06 - NIR)²)`
- Sentinel-2: `1 / ((0.1-B4)² + (0.06-B8)²)`
- Landsat 8-9: `1 / ((0.1-B4)² + (0.06-B5)²)`
- Typical range: 0 to 500
- Indicative reading: below 50: Unburned; 50 and above: Burned area.
- Used for: Recently burned areas, charcoal detection.
- Limits: Works best just after the fire; dark soils and water can give high values.
- Source: Chuvieco, E., Martín, M.P., Palacios, A. (2002). Assessment of different spectral indices in the red-near-infrared spectral domain for burned land discrimination. International Journal of Remote Sensing 23, 5103-5110. [Link](https://doi.org/10.1080/01431160210153129)

<a id="mirbi"></a>

### MIRBI: Mid Infrared Burn Index

Category: Burn. Sensors: Sentinel-2 and Landsat.

Mid-Infrared Burn Index: 10 SWIR2 - 9.8 SWIR1 + 2.

- Formula: `10×SWIR2 - 9.8×SWIR1 + 2`
- Sentinel-2: `10×B12 - 9.8×B11 + 2`
- Landsat 8-9: `10×B7 - 9.8×B6 + 2`
- Typical range: -5 to 15
- Indicative reading: below 0.0: Unburned; 0.0 and above: Burned.
- Used for: Burned area mapping in savannas.
- Limits: Designed for savanna; other vegetation types may need other thresholds.
- Source: Trigg, S., Flasse, S. (2001). An evaluation of different bi-spectral spaces for discriminating burned shrub-savannah. International Journal of Remote Sensing 22, 2641-2647. [Link](https://doi.org/10.1080/01431160110053185)

<a id="ndbi"></a>

### NDBI: Normalized Difference Built-up Index

Category: Built-up. Sensors: Sentinel-2 and Landsat.

Normalized Difference Built-up Index: (SWIR1 - NIR) / (SWIR1 + NIR).

- Formula: `(SWIR1 - NIR) / (SWIR1 + NIR)`
- Sentinel-2: `(B11 - B8) / (B11 + B8)`
- Landsat 8-9: `(B6 - B5) / (B6 + B5)`
- Typical range: -1 to 1
- Indicative reading: below 0.0: Vegetation / Water; 0.0 and above: Urban / Built-up.
- Used for: Built-up and impervious surface mapping.
- Limits: Bare soil also gives positive values; combine with a vegetation or water index.
- Source: Zha, Y., Gao, J., Ni, S. (2003). Use of normalized difference built-up index in automatically mapping urban areas from TM imagery. International Journal of Remote Sensing 24, 583-594. [Link](https://doi.org/10.1080/01431160304987)

<a id="ui"></a>

### UI: Urban Index

Category: Built-up. Sensors: Sentinel-2 and Landsat.

Urban Index: (SWIR2 - NIR) / (SWIR2 + NIR).

- Formula: `(SWIR2 - NIR) / (SWIR2 + NIR)`
- Sentinel-2: `(B12 - B8) / (B12 + B8)`
- Landsat 8-9: `(B7 - B5) / (B7 + B5)`
- Typical range: -1 to 1
- Indicative reading: below 0.0: Natural land; 0.0 and above: Urban area.
- Used for: Urban extent and density.
- Limits: Confusion with bare soil, as for NDBI.
- Source: Kawamura, M., Jayamanna, S., Tsujiko, Y. (1996). Relation between social and environmental conditions in Colombo, Sri Lanka and the urban index estimated by satellite remote sensing data. International Archives of Photogrammetry and Remote Sensing 31(B7), 321-326. [Link](https://www.isprs.org/proceedings/XXXI/congress/part7/321_XXXI-part7.pdf)

<a id="ibi"></a>

### IBI: Index Based Built-up Index

Category: Built-up. Sensors: Sentinel-2 and Landsat.

Index-based Built-up Index combining NDBI, SAVI and MNDWI, as in the original paper.

- Formula: `(NDBI - (SAVI + MNDWI) / 2) / (NDBI + (SAVI + MNDWI) / 2)`
- Sentinel-2: `NDBI(B11, B8), SAVI(B8, B4, L = 0.5), MNDWI(B3, B11)`
- Landsat 8-9: `NDBI(B6, B5), SAVI(B5, B4, L = 0.5), MNDWI(B3, B6)`
- Typical range: -1 to 1
- Indicative reading: below 0.0: Non-urban; 0.0 and above: Urban.
- Used for: Built-up land mapping with reduced confusion with vegetation and water.
- Limits: Bare soil can still be confused with built-up land. Over dense vegetation the denominator can change sign, giving values above 1; mask vegetation (NDVI) before reading IBI.
- Source: Xu, H. (2008). A new index for delineating built-up land features in satellite imagery. International Journal of Remote Sensing 29, 4269-4276. [Link](https://doi.org/10.1080/01431160802039957)

<a id="ebbi"></a>

### EBBI: Enhanced Built-up and Bareness Index

Category: Built-up. Sensors: Sentinel-2 and Landsat.

Enhanced Built-up and Bareness Index, adapted: the original thermal band is replaced by SWIR2 because the downloaded bands have no thermal channel.

- Formula: `(SWIR1 - NIR) / (10 × √(SWIR1 + SWIR2))`
- Sentinel-2: `(B11 - B8) / (10 × √(B11 + B12))`
- Landsat 8-9: `(B6 - B5) / (10 × √(B6 + B7))`
- Typical range: -1 to 1
- Indicative reading: below 0.0: Vegetation; 0.0 to 0.3: Bare soil; 0.3 and above: Built-up.
- Used for: Exploratory separation of built-up land and bare soil.
- Limits: Not the published EBBI, which needs a thermal band; compare results with NDBI.
- Source: As-syakur, A.R., Adnyana, I.W.S., Arthana, I.W., Nuarsa, I.W. (2012). Enhanced Built-Up and Bareness Index (EBBI) for Mapping Built-Up and Bare Land in an Urban Area. Remote Sensing 4, 2957-2970. [Link](https://doi.org/10.3390/rs4102957)

## Credits

Formulas were checked against the original publications and against the Awesome Spectral Indices catalogue (Montero, D. et al. (2023). A standardized catalogue of spectral indices to advance the use of remote sensing in Earth system research. Scientific Data 10, 197. https://doi.org/10.1038/s41597-023-02096-0).
