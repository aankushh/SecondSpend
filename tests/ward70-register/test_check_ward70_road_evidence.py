"""Tests for the Ward 70 road/drain evidence validator (standard library only)."""
import csv
import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("road_ev", ROOT / ".github/scripts/check-ward70-road-evidence.py")
road_ev = importlib.util.module_from_spec(spec)
spec.loader.exec_module(road_ev)


class RoadEvidenceTests(unittest.TestCase):
    def load(self):
        with open(road_ev.DEFAULT_CSV, newline="") as f:
            reader = csv.reader(f)
            header = next(reader)
            return header, list(reader)

    def run_mutated(self, mutate, header_fn=None):
        header, rows = self.load()
        mutate(header, rows)
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "x.csv"
            with open(p, "w", newline="") as f:
                w = csv.writer(f)
                w.writerow(header_fn(header) if header_fn else header)
                w.writerows(rows)
            return road_ev.validate(p)

    def col(self, header, name):
        return header.index(name)

    def test_real_file_passes(self):
        self.assertEqual(road_ev.validate(), [])

    def test_has_291_records_and_expected_header(self):
        header, rows = self.load()
        self.assertEqual(header, road_ev.COLUMNS)
        self.assertEqual(len(rows), 291)

    def test_eb_reference_blank_everywhere(self):
        header, rows = self.load()
        i = self.col(header, "eb_reference")
        self.assertTrue(all(r[i] == "" for r in rows))

    def test_rejects_row_serial_copied_into_eb_reference(self):
        def m(h, rows):
            r = next(x for x in rows if x[self.col(h, "locality_reference")].startswith("West Moti Bagh"))
            r[self.col(h, "eb_reference")] = "19"
        self.assertTrue(any("eb_reference must be blank" in e for e in self.run_mutated(m)))

    def test_rejects_actual_eb_list_invented_for_mcd_record(self):
        def m(h, rows):
            r = next(x for x in rows if x[0].startswith("MCDROAD-"))
            r[self.col(h, "eb_reference")] = "27-30"
        self.assertTrue(any("eb_reference must be blank" in e for e in self.run_mutated(m)))

    def test_rejects_old_single_column_schema(self):
        def hf(h):
            return [("EB_reference" if c == "ward70_locality_row_sno" else c) for c in h]
        self.assertTrue(self.run_mutated(lambda h, r: None, hf))

    def test_rejects_duplicate_record_id(self):
        def m(h, rows):
            rows[1][0] = rows[0][0]
        self.assertTrue(any("duplicate record_id" in e for e in self.run_mutated(m)))

    def test_rejects_bad_source_id(self):
        def m(h, rows):
            rows[0][self.col(h, "source_id")] = "SRC-999"
        self.assertTrue(any("invalid source_id" in e for e in self.run_mutated(m)))

    def test_rejects_human_verified(self):
        def m(h, rows):
            rows[0][self.col(h, "human_review_status")] = "human_verified"
        self.assertTrue(any("human_review_status" in e for e in self.run_mutated(m)))

    def test_rejects_unknown_match_and_evidence_status(self):
        def m(h, rows):
            rows[0][self.col(h, "location_match_status")] = "verified_in_ward_70"
            rows[1][self.col(h, "evidence_status")] = "responsibility_verified"
        errs = self.run_mutated(m)
        self.assertTrue(any("location_match_status" in e for e in errs))
        self.assertTrue(any("evidence_status" in e for e in errs))

    def test_rejects_out_of_range_locality_row(self):
        def m(h, rows):
            r = next(x for x in rows if x[self.col(h, "ward70_locality_row_sno")])
            r[self.col(h, "ward70_locality_row_sno")] = "20"
        self.assertTrue(any("invalid ward70_locality_row_sno" in e for e in self.run_mutated(m)))

    def test_rejects_altered_pwd_road_reference(self):
        def m(h, rows):
            r = next(x for x in rows if x[0].startswith("PWDROAD-"))
            r[self.col(h, "source_page_or_record_id")] = "asset_code RD-99999; record id 1; SRC-050 feed /api/maintenance/roads/1; listed on page SRC-041"
        self.assertTrue(any("does not match its record_id" in e for e in self.run_mutated(m)))

    def test_rejects_pwd_road_missing_feed_source(self):
        def m(h, rows):
            r = next(x for x in rows if x[0].startswith("PWDROAD-"))
            r[self.col(h, "source_id")] = "SRC-041"
        self.assertTrue(any("SRC-041 and SRC-050" in e for e in self.run_mutated(m)))

    def test_rejects_drain_count_mismatch(self):
        def m(h, rows):
            r = next(x for x in rows if x[0].startswith("PWDDRAIN-"))
            r[self.col(h, "source_page_or_record_id")] = "9 segment ids as printed: 1, 2"
        self.assertTrue(any("count mismatch" in e for e in self.run_mutated(m)))

    def test_rejects_wrong_row_count(self):
        self.assertTrue(any("expected 291" in e for e in self.run_mutated(lambda h, r: r.pop())))


if __name__ == "__main__":
    unittest.main()
