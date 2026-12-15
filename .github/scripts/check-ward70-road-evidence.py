#!/usr/bin/env python3
"""Validate docs/research-data/ward-70/ward70_road_evidence.csv (standard library only).

Rules (TSS-004C review): the evidence file records name-based research matches only.
`ward70_locality_row_sno` holds Annexure-2 locality row serial numbers (1-19);
`eb_reference` must stay blank because no actual enumeration-block identifier is
established by any source for these records, and an EB must never be derived from a
row serial number, block letter, house number or locality name.
"""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CSV = ROOT / "docs/research-data/ward-70/ward70_road_evidence.csv"
LOCALITY_CSV = ROOT / "docs/research-data/ward-70/ward70_locality_rows.csv"

COLUMNS = ["record_id", "asset_name_as_printed", "asset_type", "authority", "authority_role",
           "source_id", "source_page_or_record_id", "locality_reference",
           "ward70_locality_row_sno", "eb_reference", "location_match_status", "effective_date",
           "retrieval_date", "evidence_status", "human_review_status", "notes"]
EXPECTED_ROWS = 291
VALID_SOURCES = {"SRC-041", "SRC-044", "SRC-048", "SRC-049", "SRC-050"}
ASSET_TYPES = {"road (stretch)", "road", "drain segments (grouped by printed road name)"}
AUTHORITIES = {"MCD", "PWD (Government of NCT of Delhi)"}
MATCH_STATUSES = {"name_match_ward70_locality_row", "name_match_shastri_nagar_unspecified_block",
                  "name_ambiguous_locality", "landmark_reference_only",
                  "not_matched_other_locality_or_unestablished"}
EVIDENCE_STATUSES = {"listed_by_authority_responsibility_not_stated",
                     "listed_in_authority_inventory_maintenance_stated_by_inventory_scope",
                     "listed_in_authority_dataset_responsibility_not_stated"}
REVIEW_STATUS = "pending_human_review"
ROW_RE = re.compile(r"^\d{1,2}(;\d{1,2})*$")


def locality_rows(path=LOCALITY_CSV):
    with open(path, newline="") as f:
        return {r["sno"]: r["eb_list_as_printed"] for r in csv.DictReader(f)}


def validate(path=DEFAULT_CSV, expected_rows=EXPECTED_ROWS, locality_path=LOCALITY_CSV):
    errors = []
    with open(path, newline="") as f:
        reader = csv.reader(f)
        header = next(reader, None)
        if header != COLUMNS:
            return [f"columns differ from the required schema: {header}"]
        rows = []
        for n, r in enumerate(reader, start=2):
            if len(r) != len(COLUMNS):
                errors.append(f"line {n}: {len(r)} fields, expected {len(COLUMNS)}")
                continue
            rows.append((n, dict(zip(COLUMNS, r))))
    if expected_rows is not None and len(rows) != expected_rows:
        errors.append(f"expected {expected_rows} records, found {len(rows)}")
    loc = locality_rows(locality_path)
    seen = set()
    for n, r in rows:
        rid = r["record_id"]
        where = f"line {n} ({rid})"
        if not rid:
            errors.append(f"{where}: empty record_id")
        if rid in seen:
            errors.append(f"{where}: duplicate record_id")
        seen.add(rid)
        if r["asset_type"] not in ASSET_TYPES:
            errors.append(f"{where}: invalid asset_type {r['asset_type']!r}")
        if r["authority"] not in AUTHORITIES:
            errors.append(f"{where}: invalid authority {r['authority']!r}")
        srcs = [s.strip() for s in r["source_id"].split(";")]
        if not srcs or any(s not in VALID_SOURCES for s in srcs):
            errors.append(f"{where}: invalid source_id {r['source_id']!r}")
        if r["human_review_status"] != REVIEW_STATUS:
            errors.append(f"{where}: human_review_status must be {REVIEW_STATUS}")
        if r["location_match_status"] not in MATCH_STATUSES:
            errors.append(f"{where}: invalid location_match_status {r['location_match_status']!r}")
        if r["evidence_status"] not in EVIDENCE_STATUSES:
            errors.append(f"{where}: invalid evidence_status {r['evidence_status']!r}")
        if not re.match(r"^\d{4}-\d{2}-\d{2}$", r["retrieval_date"]):
            errors.append(f"{where}: invalid retrieval_date")
        sno = r["ward70_locality_row_sno"]
        if sno:
            if not ROW_RE.match(sno) or any(not 1 <= int(x) <= len(loc) for x in sno.split(";")):
                errors.append(f"{where}: invalid ward70_locality_row_sno {sno!r}")
        # EB identifiers: none is established, so blank is the only accepted value.
        if r["eb_reference"].strip():
            errors.append(f"{where}: eb_reference must be blank (no EB identifier is established by "
                          f"source evidence; locality row serials are not EB numbers)")
        if r["location_match_status"] == "name_match_ward70_locality_row" and not sno:
            errors.append(f"{where}: name match without a locality row reference")
        if r["location_match_status"] != "name_match_ward70_locality_row" and r["location_match_status"] in (
                "landmark_reference_only", "not_matched_other_locality_or_unestablished") and sno:
            errors.append(f"{where}: {r['location_match_status']} must not carry a locality row reference")
        auth = r["authority"]
        if rid.startswith("MCDROAD-"):
            if auth != "MCD" or srcs != ["SRC-044"]:
                errors.append(f"{where}: MCD record must cite SRC-044 only")
            if not re.match(r"^POST road_type=(MLU|Commercial|PSS); S\.No \d+$", r["source_page_or_record_id"]):
                errors.append(f"{where}: MCD source reference malformed")
        elif rid.startswith("PWDROAD-"):
            code = rid[len("PWDROAD-"):]
            if srcs != ["SRC-041", "SRC-050"]:
                errors.append(f"{where}: PWD road must cite SRC-041 and SRC-050")
            m = re.match(r"^asset_code (RD-\d+); record id (\d+); SRC-050 feed /api/maintenance/roads/(\d+); "
                         r"listed on page SRC-041$", r["source_page_or_record_id"])
            if not m or m.group(1) != code or m.group(2) != m.group(3):
                errors.append(f"{where}: PWD road source reference does not match its record_id")
        elif rid.startswith("PWDDRAIN-"):
            if srcs != ["SRC-048", "SRC-049"]:
                errors.append(f"{where}: PWD drain must cite SRC-048 and SRC-049")
            m = re.match(r"^(\d+) segment ids as printed: (\d+(, \d+)*)$", r["source_page_or_record_id"])
            if not m or int(m.group(1)) != len(m.group(2).split(", ")):
                errors.append(f"{where}: drain segment id list malformed or count mismatch")
        else:
            errors.append(f"{where}: unknown record_id prefix")
    return errors


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_CSV
    errors = validate(path)
    if errors:
        print("Ward 70 road evidence check FAILED:")
        for e in errors:
            print("  -", e)
        return 1
    print(f"Ward 70 road evidence check passed: {EXPECTED_ROWS} records, EB references blank, "
          "all pending human review.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
