#!/usr/bin/env python3
"""Fail if restricted map material or any geodata/binary could be committed (TSS-004A).

The SEC Ward 70 map (SRC-005) is restricted: it must not be committed, screenshotted or
digitised until written permission exists (GOVERNMENT_SOURCE_REGISTER.md section 2b).
Because a map can be given any filename, this guard does NOT rely on file names. It checks
every tracked file and every untracked-but-not-ignored file for:
  1. blocked extensions (images, PDFs, geodata, archives, databases),
  2. binary signatures (PDF, PNG, JPEG, GIF, WebP, BMP, TIFF, ZIP, gzip, SQLite/GeoPackage, shapefile),
  3. geometry text in any text file (GeoJSON markers, WKT polygons, KML coordinates).
The only exceptions are the exact files and SHA-256 hashes in ALLOWED (existing application
screenshots from TSS-003). To add or change an allowed file, review it by eye and update ALLOWED.
Standard library only. Exit 0 = clean, 1 = violation, 2 = cannot run.
"""
import hashlib
import os
import re
import subprocess
import sys
from pathlib import Path

SELF = Path(__file__).resolve()
# RESTRICTED_GUARD_ROOT lets the tests point the guard at a throwaway git repository.
ROOT = Path(os.environ.get("RESTRICTED_GUARD_ROOT") or SELF.parents[2]).resolve()
ALLOWED = {
    "docs/screenshots/module-placeholder-desktop.png": "39d13deb20b6394a9c1c2e59bd39d229288677017c6e9a015192a88d1ea8f82d",
    "docs/screenshots/overview-database-down.png": "ceaf556129c900c56dfb8f8187d0d015c30d3244009b79544916c5fc8b214f17",
    "docs/screenshots/overview-desktop.png": "59d490a2908c2e6787721a693415e16cf7c85eb79d8028ae194439ec56a18067",
    "docs/screenshots/overview-mobile.png": "d34f301094a4e50f09cff232b6fab04401705444cfb0c7b51ba4be537a7d0e2d",
}
BLOCKED_EXT = {
    ".pdf", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp", ".tif", ".tiff", ".svg", ".heic", ".ico",
    ".geojson", ".topojson", ".gpkg", ".shp", ".shx", ".dbf", ".prj", ".cpg", ".kml", ".kmz", ".gml",
    ".mbtiles", ".pbf", ".fgb", ".gdb", ".mif", ".mid", ".tab", ".dwg", ".dxf",
    ".zip", ".tar", ".gz", ".tgz", ".bz2", ".xz", ".7z", ".rar", ".sqlite", ".sqlite3", ".db",
}
SIGNATURES = [
    (b"%PDF", "PDF"), (b"\x89PNG", "PNG"), (b"\xff\xd8\xff", "JPEG"), (b"GIF8", "GIF"),
    (b"II*\x00", "TIFF"), (b"MM\x00*", "TIFF"), (b"PK\x03\x04", "ZIP"), (b"\x1f\x8b", "gzip"),
    (b"SQLite format 3", "SQLite/GeoPackage"), (b"\x00\x00\x27\x0a", "shapefile"),
]


def binary_label(data):
    """Name a binary signature, or None. WebP (RIFF....WEBP) and BMP need more than a prefix check."""
    for sig, label in SIGNATURES:
        if data.startswith(sig):
            return label
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        return "WebP"
    # BMP: 'BM' + file size + reserved + data offset, then a known DIB header size (avoids text starting with BM).
    if data[:2] == b"BM" and len(data) >= 18 and int.from_bytes(data[14:18], "little") in (12, 40, 52, 56, 64, 108, 124):
        return "BMP"
    return None
GEOMETRY_TEXT = re.compile(
    rb'"FeatureCollection"|"MultiPolygon"|"type"\s*:\s*"Polygon"|\b(MULTI)?POLYGON\s*(Z\s*)?\(\(|<coordinates>',
    re.I,
)
MAX_TEXT = 20 * 1024 * 1024


def files():
    try:
        out = subprocess.run(
            ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
            cwd=ROOT, capture_output=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError) as e:
        print(f"Restricted-map guard cannot run (git unavailable or not a repository): {e}")
        sys.exit(2)
    return [p for p in out.decode("utf-8", "surrogateescape").split("\0") if p]


def main():
    problems = []
    for rel in files():
        path = ROOT / rel
        if not path.is_file() or path.resolve() == SELF:
            continue
        data = path.read_bytes()
        if rel in ALLOWED:
            if hashlib.sha256(data).hexdigest() != ALLOWED[rel]:
                problems.append(f"{rel}: allowed screenshot content changed (hash mismatch)")
            continue
        ext = path.suffix.lower()
        if ext in BLOCKED_EXT:
            problems.append(f"{rel}: blocked file type '{ext}'")
            continue
        label = binary_label(data)
        if label:
            problems.append(f"{rel}: binary signature ({label}) regardless of file name")
        else:
            if len(data) <= MAX_TEXT and GEOMETRY_TEXT.search(data):
                problems.append(f"{rel}: contains boundary geometry text (GeoJSON/WKT/KML)")
    if problems:
        print("Restricted-map guard FAILED (see GOVERNMENT_SOURCE_REGISTER.md section 2b):")
        for p in problems:
            print(" -", p)
        return 1
    print("Restricted-map guard passed: no map, image, geodata or archive files outside the allowlist.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
