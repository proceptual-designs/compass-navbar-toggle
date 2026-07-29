#!/usr/bin/env python3
"""Zip the extension's runtime files into dist/ for Chrome Web Store upload.

Usage:
    python scripts/build-dist.py
"""

import json
import os
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST_DIR = os.path.join(ROOT, "dist")

# Only files Chrome actually needs at runtime -- keep docs (PRIVACY.md,
# STORE_LISTING.md) and this scripts/ folder out of the upload.
RUNTIME_ENTRIES = ["manifest.json", "background.js", "icons"]


def collect_files():
    files = []
    for entry in RUNTIME_ENTRIES:
        path = os.path.join(ROOT, entry)
        if os.path.isdir(path):
            for dirpath, _, filenames in os.walk(path):
                for filename in filenames:
                    full = os.path.join(dirpath, filename)
                    files.append(os.path.relpath(full, ROOT))
        elif os.path.isfile(path):
            files.append(entry)
        else:
            raise FileNotFoundError(f"Expected runtime file/dir not found: {entry}")
    return files


def main():
    with open(os.path.join(ROOT, "manifest.json"), encoding="utf-8") as f:
        manifest = json.load(f)

    name_slug = manifest["name"].replace(" ", "")
    version = manifest["version"]
    zip_name = f"{name_slug}-{version}.zip"

    os.makedirs(DIST_DIR, exist_ok=True)
    zip_path = os.path.join(DIST_DIR, zip_name)
    if os.path.exists(zip_path):
        os.remove(zip_path)

    files = collect_files()
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for rel_path in files:
            arcname = rel_path.replace(os.sep, "/")
            z.write(os.path.join(ROOT, rel_path), arcname)

    print(f"Built {os.path.relpath(zip_path, ROOT)} ({len(files)} files):")
    for rel_path in sorted(files):
        print(f"  {rel_path.replace(os.sep, '/')}")


if __name__ == "__main__":
    main()
