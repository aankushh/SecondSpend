"""Negative and positive tests for .github/scripts/check-ward70-register.py (stdlib only).

Each negative case copies the committed CSVs to a temp directory, breaks one thing and
expects the checker to fail with a specific message.
"""
import csv
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / ".github" / "scripts" / "check-ward70-register.py"
DATA = ROOT / "docs" / "research-data" / "ward-70"
ROWS, XR = "ward70_locality_rows.csv", "ward70_eb_crossref.csv"


def read(path):
    with open(path, newline="", encoding="utf-8") as f:
        r = csv.reader(f)
        return next(r), list(r)


def write(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


class RegisterChecks(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        for n in (ROWS, XR):
            shutil.copy(DATA / n, self.tmp / n)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def run_check(self):
        p = subprocess.run([sys.executable, str(SCRIPT), str(self.tmp)], capture_output=True, text=True)
        return p.returncode, p.stdout

    def mutate(self, name, fn):
        h, rows = read(self.tmp / name)
        fn(h, rows)
        write(self.tmp / name, h, rows)

    def expect_fail(self, text, code=1):
        rc, out = self.run_check()
        self.assertEqual(rc, code, out)
        self.assertIn(text, out)

    def test_committed_data_passes(self):
        rc, out = self.run_check()
        self.assertEqual(rc, 0, out)

    def test_incorrect_row_mapping(self):
        # move a cross-reference line to a different locality row
        self.mutate(XR, lambda h, r: r[0].__setitem__(h.index("annexure2_row"), "4"))
        self.expect_fail("is not in row 4's EB list")

    def test_row_mapping_to_nonexistent_row(self):
        self.mutate(XR, lambda h, r: r[0].__setitem__(h.index("annexure2_row"), "99"))
        self.expect_fail("is not an existing locality row")

    def test_census_ward_mismatch(self):
        self.mutate(XR, lambda h, r: r[0].__setitem__(h.index("census_ward_no"), "74"))
        self.expect_fail("census ward 74 !=")

    def test_town_code_mismatch(self):
        self.mutate(XR, lambda h, r: r[0].__setitem__(h.index("census_town_code"), "800442"))
        self.expect_fail("town code 800442")

    def test_missing_eb(self):
        self.mutate(XR, lambda h, r: r.pop(5))
        self.expect_fail("is missing from the cross-reference")

    def test_duplicate_eb(self):
        self.mutate(XR, lambda h, r: r.append(list(r[0])))
        self.expect_fail("matched more than once")

    def test_unexpected_eb(self):
        def f(h, r):
            r[0][h.index("annexure3_eb_id_normalised")] = "999"
            r[0][h.index("annexure3_eb_code_as_printed")] = "099900"
            r[0][h.index("match_type")] = "sub_eb_split_of_token"
        self.mutate(XR, f)
        self.expect_fail("is not expected for token")

    def test_undocumented_suffix_split(self):
        # EB 77 (row 13, range 77-78) has no documented split; pretend it split
        def f(h, r):
            i = next(k for k, x in enumerate(r) if x[h.index("annexure2_row")] == "13" and x[h.index("annexure2_token")] == "77")
            r[i][h.index("annexure3_eb_id_normalised")] = "77_1"
            r[i][h.index("annexure3_eb_code_as_printed")] = "007701"
            r[i][h.index("match_type")] = "sub_eb_split_of_token"
        self.mutate(XR, f)
        self.expect_fail("is not expected for token '77'")

    def test_documented_split_incomplete(self):
        def f(h, r):
            i = next(k for k, x in enumerate(r) if x[h.index("annexure3_eb_id_normalised")] == "75_2" and x[h.index("annexure2_row")] == "15")
            r.pop(i)
        self.mutate(XR, f)
        self.expect_fail("expected EB '75_2'")

    def test_incorrect_locality_population(self):
        self.mutate(ROWS, lambda h, r: r[0].__setitem__(h.index("total_pop_as_printed"), "7476"))
        self.expect_fail("sum of row totals")

    def test_incorrect_eb_population(self):
        self.mutate(XR, lambda h, r: r[3].__setitem__(h.index("annexure3_sc_pop"), "9999"))
        self.expect_fail("Annexure-3 EB sums")

    def test_range_expansion_changed(self):
        # a range that no longer covers the cross-referenced EBs
        self.mutate(ROWS, lambda h, r: r[18].__setitem__(h.index("eb_list_as_printed"), "27-29"))
        self.expect_fail("is not in row 19's EB list")

    def test_range_reversed(self):
        self.mutate(ROWS, lambda h, r: r[18].__setitem__(h.index("eb_list_as_printed"), "30-27"))
        self.expect_fail("is reversed")

    def test_row_count(self):
        self.mutate(ROWS, lambda h, r: r.pop())
        self.expect_fail("expected 19 locality rows")

    def test_missing_column(self):
        def f(h, r):
            del h[h.index("annexure3_total_pop")]
            for x in r:
                del x[-4]
        self.mutate(XR, f)
        self.expect_fail("header mismatch", code=2)

    def test_ragged_row(self):
        self.mutate(XR, lambda h, r: r[2].pop())
        self.expect_fail("expected 15 fields", code=2)

    def test_non_integer_population(self):
        self.mutate(XR, lambda h, r: r[1].__setitem__(h.index("annexure3_total_pop"), "abc"))
        self.expect_fail("is not an integer")

    def test_empty_file(self):
        (self.tmp / XR).write_text("")
        self.expect_fail("file is empty", code=2)

    def test_missing_file(self):
        (self.tmp / ROWS).unlink()
        self.expect_fail("file not found", code=2)

    def test_verification_claim_rejected(self):
        self.mutate(XR, lambda h, r: r[0].__setitem__(h.index("review_status"), "human_verified"))
        self.expect_fail("human_verified")


if __name__ == "__main__":
    unittest.main()
