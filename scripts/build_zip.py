# -*- coding: utf-8 -*-
"""Builds the plugin zip for plugins.qgis.org.

Run from the repository root:  python scripts/build_zip.py
The zip holds the tracked files under the AGROGEO_AI folder, minus what only
the GitHub page needs (the README logo, the index library, these scripts).
An existing zip of the same version is never overwritten.
"""
import configparser
import os
import subprocess
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACKAGE = "AGROGEO_AI"
EXCLUDED_FILES = {".gitignore", "logo.png", "INDEX_LIBRARY.md"}
EXCLUDED_DIRS = ("scripts/",)


REQUIRED = ("name", "qgisMinimumVersion", "description", "about", "version", "author", "email", "repository")


def version():
    """Reads metadata.txt the way plugins.qgis.org does (interpolation on),
    so a stray '%' or a missing field stops the build instead of the upload."""
    parser = configparser.ConfigParser()
    parser.optionxform = str
    parser.read(os.path.join(ROOT, "metadata.txt"), encoding="utf-8")
    try:
        values = {key: parser.get("general", key) for key in parser.options("general")}
    except configparser.Error as exc:
        sys.exit("metadata.txt cannot be read by plugins.qgis.org: %s" % exc)
    missing = [key for key in REQUIRED if not values.get(key, "").strip()]
    if missing:
        sys.exit("metadata.txt is missing: " + ", ".join(missing))
    return values["version"]


def tracked_files():
    out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return sorted(f for f in out.split("\n") if f)


def main():
    files = [f for f in tracked_files()
             if f not in EXCLUDED_FILES and not f.startswith(EXCLUDED_DIRS)
             and not f.endswith((".pyc", ".pyo")) and "__pycache__" not in f]
    target = os.path.join(os.path.dirname(ROOT), "Index_Calculator_Pro_V%s.zip" % version())
    if os.path.exists(target):
        sys.exit("Already exists, not overwritten: " + target)
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name in files:
            archive.write(os.path.join(ROOT, name), PACKAGE + "/" + name)
    print("%s (%d files, %d KB)" % (target, len(files), os.path.getsize(target) // 1024))


if __name__ == "__main__":
    main()
