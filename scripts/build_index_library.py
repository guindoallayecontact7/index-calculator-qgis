# -*- coding: utf-8 -*-
"""Builds INDEX_LIBRARY.md from indices_config.INDICES.

Run from the repository root:  python scripts/build_index_library.py
The plugin reads the same data, so the document and the Formula viewer stay
identical. Rebuild the document after any change to indices_config.py.
"""
import ast
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load():
    src = open(os.path.join(ROOT, "indices_config.py"), encoding="utf-8").read()
    tree = ast.parse(src)
    values = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and node.targets[0].id in ("INDICES", "CATEGORIES", "BAND_KEYS"):
            values[node.targets[0].id] = ast.literal_eval(node.value)
    return values["INDICES"], values["CATEGORIES"], values["BAND_KEYS"]


def anchor(key):
    return key.lower()


def fmt_range(r):
    return "%s to %s" % (r[0], r[1])


def interp_lines(interp):
    out = []
    for low, high, text in interp.values():
        text = text.strip()
        if low is None:
            out.append("below %s: %s" % (high, text))
        elif high is None:
            out.append("%s and above: %s" % (low, text))
        else:
            out.append("%s to %s: %s" % (low, high, text))
    return out


def build():
    indices, categories, band_keys = load()
    lines = [
        "# Index Calculator Pro: index library",
        "",
        "This library describes the %d spectral indices computed by the Index Calculator Pro plugin for QGIS. "
        "For each index it gives the formula for Sentinel-2 and Landsat, the expected value range, what the index "
        "is used for, its limits and the publication that defined it." % len(indices),
        "",
        "The plugin's Formula viewer (step 3, Indices) shows the same information inside QGIS.",
        "",
        "## Reading the sheets",
        "",
        "- Formulas use surface reflectance between 0 and 1. Sentinel-2 L2A digital numbers are divided by 10 000 "
        "and Landsat Collection 2 Level-2 values are converted with the USGS scale factors before any index is computed.",
        "- Sentinel-2 bands: Blue B2, Green B3, Red B4, Red edge B5, B6, B7, NIR B8, SWIR1 B11, SWIR2 B12. "
        "Landsat 8-9 bands: Blue B2, Green B3, Red B4, NIR B5, SWIR1 B6, SWIR2 B7 (Landsat 4-7 use B1 to B5 and B7).",
        "- Indices marked Sentinel-2 only need the red-edge bands, which Landsat does not have.",
        "- The interpretation classes are indicative and come from the general literature. Thresholds change with "
        "crop, growth stage, soil, sensor and date; calibrate them with field data before drawing conclusions.",
        "- Several indices were designed with narrow hyperspectral bands. With Sentinel-2 or Landsat they are broadband "
        "approximations; the Limits line says so when it applies.",
        "",
        "## Indices by category",
        "",
    ]
    order = list(categories)
    for cat in order:
        keys = [k for k, v in indices.items() if v["category"] == cat]
        if not keys:
            continue
        lines += ["### %s (%d)" % (categories[cat]["label"], len(keys)), "",
                  "| Index | Name | Sensors | Used for |", "|---|---|---|---|"]
        for k in keys:
            v = indices[k]
            sensors = "Sentinel-2" if v.get("sentinel_only") else "Sentinel-2, Landsat"
            lines.append("| [%s](#%s) | %s | %s | %s |" % (k, anchor(k), v["full_name"], sensors, v["use"]))
        lines.append("")
    lines += ["## Index sheets", ""]
    for cat in order:
        keys = [k for k, v in indices.items() if v["category"] == cat]
        for k in keys:
            v = indices[k]
            lines += ['<a id="%s"></a>' % anchor(k), "", "### %s: %s" % (k, v["full_name"]), ""]
            lines.append("Category: %s. Sensors: %s." % (
                categories[cat]["label"], "Sentinel-2 only" if v.get("sentinel_only") else "Sentinel-2 and Landsat"))
            lines += ["", v["description"], ""]
            lines.append("- Formula: `%s`" % v["formula"])
            if v.get("sentinel_formula"):
                lines.append("- Sentinel-2: `%s`" % v["sentinel_formula"])
            if v.get("landsat_formula") and not v.get("sentinel_only"):
                lines.append("- Landsat 8-9: `%s`" % v["landsat_formula"])
            lines.append("- Typical range: %s" % fmt_range(v["value_range"]))
            interp = interp_lines(v.get("interpretation", {}))
            if interp:
                lines.append("- Indicative reading: " + "; ".join(interp) + ".")
            lines.append("- Used for: " + v["use"])
            lines.append("- Limits: " + v["limits"])
            ref = v["reference"]
            if v.get("reference_url"):
                ref += " [%s](%s)" % ("Link", v["reference_url"])
            lines += ["- Source: " + ref, ""]
    lines += [
        "## Credits",
        "",
        "Formulas were checked against the original publications and against the Awesome Spectral Indices catalogue "
        "(Montero, D. et al. (2023). A standardized catalogue of spectral indices to advance the use of remote sensing "
        "in Earth system research. Scientific Data 10, 197. https://doi.org/10.1038/s41597-023-02096-0).",
        "",
    ]
    path = os.path.join(ROOT, "INDEX_LIBRARY.md")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join(lines))
    return path, len(indices)


if __name__ == "__main__":
    print("%s (%d indices)" % build())
