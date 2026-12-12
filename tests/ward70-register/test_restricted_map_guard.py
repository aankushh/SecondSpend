"""Tests for .github/scripts/check-restricted-map-files.py: generic filenames must not bypass it."""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / ".github" / "scripts" / "check-restricted-map-files.py"


class Guard(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        subprocess.run(["git", "init", "-q"], cwd=self.tmp, check=True)
        (self.tmp / "README.md").write_text("hello\n")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def run_guard(self):
        env = dict(os.environ, RESTRICTED_GUARD_ROOT=str(self.tmp))
        p = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, env=env)
        return p.returncode, p.stdout

    def put(self, name, data):
        path = self.tmp / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)

    def test_clean_repo_passes(self):
        self.assertEqual(self.run_guard()[0], 0)

    def test_pdf_with_generic_name_is_blocked(self):
        self.put("docs/notes.pdf", b"x")
        rc, out = self.run_guard()
        self.assertEqual(rc, 1)
        self.assertIn("blocked file type", out)

    def test_pdf_disguised_as_text_is_blocked(self):
        self.put("docs/readme-extra.txt", b"%PDF-1.6\n...")
        rc, out = self.run_guard()
        self.assertEqual(rc, 1)
        self.assertIn("binary signature (PDF)", out)

    def test_image_disguised_as_markdown_is_blocked(self):
        self.put("docs/figure.md", b"\x89PNG\r\n\x1a\n")
        self.assertEqual(self.run_guard()[0], 1)

    def test_jpeg_without_extension_is_blocked(self):
        self.put("assets/data", b"\xff\xd8\xff\xe0abc")
        self.assertEqual(self.run_guard()[0], 1)

    def test_geojson_named_json_is_blocked(self):
        self.put("data/boundary.json", b'{"type": "Feature' + b'Collection", "features": []}')
        rc, out = self.run_guard()
        self.assertEqual(rc, 1)
        self.assertIn("geometry text", out)

    def test_wkt_in_csv_is_blocked(self):
        self.put("data/x.csv", b"id,wkt\n1,POLY" + b"GON((0 0,1 0,1 1,0 0))\n")
        self.assertEqual(self.run_guard()[0], 1)

    def test_geopackage_with_generic_name_is_blocked(self):
        self.put("data/store.bin", b"SQLite format 3\x00" + b"\x00" * 40)
        self.assertEqual(self.run_guard()[0], 1)

    def test_shapefile_ext_is_blocked(self):
        self.put("data/ward.shp", b"x")
        self.assertEqual(self.run_guard()[0], 1)

    def test_allowlisted_name_with_other_content_is_blocked(self):
        self.put("docs/screenshots/overview-desktop.png", b"\x89PNG\r\n\x1a\nnot the real screenshot")
        rc, out = self.run_guard()
        self.assertEqual(rc, 1)
        self.assertIn("hash mismatch", out)

    def test_zip_archive_is_blocked(self):
        self.put("data/bundle.dat", b"PK\x03\x04rest")
        self.assertEqual(self.run_guard()[0], 1)

    def test_webp_with_generic_name_is_blocked(self):
        self.put("assets/blob", b"RIFF\x24\x00\x00\x00WEBPVP8 " + b"\x00" * 20)
        rc, out = self.run_guard()
        self.assertEqual(rc, 1)
        self.assertIn("binary signature (WebP)", out)

    def test_bmp_with_generic_name_is_blocked(self):
        header = b"BM" + (70).to_bytes(4, "little") + b"\x00\x00\x00\x00" + (54).to_bytes(4, "little") + (40).to_bytes(4, "little")
        self.put("assets/blob2.dat", header + b"\x00" * 40)
        rc, out = self.run_guard()
        self.assertEqual(rc, 1)
        self.assertIn("binary signature (BMP)", out)

    def test_plain_text_starting_with_bm_is_not_flagged(self):
        self.put("docs/bm.txt", b"BM is an abbreviation used in this note.\n")
        self.assertEqual(self.run_guard()[0], 0)

    def test_riff_non_webp_is_not_flagged(self):
        self.put("docs/riff.txt", b"RIFF notes that are plain text\n")
        self.assertEqual(self.run_guard()[0], 0)

    def test_outside_git_repository_cannot_run(self):
        outside = Path(tempfile.mkdtemp())
        try:
            env = dict(os.environ, RESTRICTED_GUARD_ROOT=str(outside), GIT_CEILING_DIRECTORIES=str(outside.parent))
            p = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, env=env)
            self.assertEqual(p.returncode, 2)
        finally:
            shutil.rmtree(outside, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
