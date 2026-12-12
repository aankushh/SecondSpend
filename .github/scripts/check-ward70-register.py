#!/usr/bin/env python3
"""Consistency checks for the Ward 70 EB register (TSS-004A).

Standard library only. Validates the committed CSV transcriptions against each other
and against the totals printed in the source documents. It does NOT compare the CSVs
with the source PDFs (that needs the PDFs and a human reviewer).

Usage: check-ward70-register.py [DIRECTORY]   (default: docs/research-data/ward-70)
Exit status 0 = all checks passed, 1 = validation failures, 2 = unusable input.
"""
import csv
import re
import sys
from pathlib import Path

DEFAULT_DIR = Path(__file__).resolve().parents[2] / "docs" / "research-data" / "ward-70"
PRINTED_TOTAL, PRINTED_SC = 78483, 7232
TOWN_CODE = "800441"
ROWS_N = 19
XR_N = 146
IDENT_COUNTS = {"73": 110, "74": 33}  # after expanding printed ranges
# Documented suffixed splits: Annexure-2 prints a plain number inside a range, Annexure-3 splits
# it into suffixed parts (see WARD_70_EB_REGISTER.md section 4.2). Keys: (census ward, token).
DOCUMENTED_SPLITS = {
    ("74", "73"): ["73_1", "73_2"],
    ("74", "75"): ["75_1", "75_2"],
    ("74", "82"): ["82_1", "82_2"],
}
ROW_COLS = ["sno", "mcd_ward_no", "mcd_ward_name", "ac_no", "ac_name", "census_ward_no",
            "census_town_code", "eb_list_as_printed", "locality_as_printed",
            "total_pop_as_printed", "sc_pop_as_printed", "source", "annexure2_pdf_page",
            "extraction_status", "review_status"]
XR_COLS = ["annexure2_row", "census_ward_no", "census_town_code", "annexure2_token",
           "annexure2_token_form", "annexure3_eb_code_as_printed", "annexure3_eb_id_normalised",
           "match_type", "annexure3_pdf_page", "annexure3_extent_as_printed",
           "annexure3_total_pop", "annexure3_sc_pop", "annexure3_locality_as_printed",
           "extraction_status", "review_status"]
REVIEW = "pending_human_second_review"


class InputError(Exception):
    pass


def load(path, cols):
    try:
        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            header = next(reader, None)
            if header is None:
                raise InputError(f"{path.name}: file is empty")
            if header != cols:
                missing = [c for c in cols if c not in header]
                extra = [c for c in header if c not in cols]
                raise InputError(f"{path.name}: header mismatch (missing {missing}, unexpected {extra})"
                                 if (missing or extra) else f"{path.name}: columns are in the wrong order")
            out = []
            for n, rec in enumerate(reader, start=2):
                if len(rec) != len(cols):
                    raise InputError(f"{path.name} line {n}: expected {len(cols)} fields, found {len(rec)}")
                out.append(dict(zip(cols, rec)))
            return out
    except FileNotFoundError:
        raise InputError(f"{path}: file not found")
    except (UnicodeDecodeError, csv.Error) as e:
        raise InputError(f"{path.name}: unreadable CSV ({e})")


def to_int(value, where, errors):
    try:
        return int(value)
    except (TypeError, ValueError):
        errors.append(f"{where}: '{value}' is not an integer")
        return None


def expand(eb, where, errors):
    """Expand an Annexure-2 EB list: a bare range 'a-b' or a comma list. Returns [] on bad syntax."""
    eb = eb.strip()
    if re.fullmatch(r"\d+-\d+", eb):
        a, b = (int(x) for x in eb.split("-"))
        if a > b:
            errors.append(f"{where}: range '{eb}' is reversed")
            return []
        return [str(i) for i in range(a, b + 1)]
    toks = eb.split(",")
    if not eb or any(not re.fullmatch(r"\d+(_\d+)?", t) for t in toks):
        errors.append(f"{where}: EB list '{eb}' is not a comma list of numbers or one range")
        return []
    return toks


def is_range(eb):
    return bool(re.fullmatch(r"\d+-\d+", eb.strip()))


def normalise(code):
    n, s = int(code[:4]), int(code[4:])
    return str(n) if s == 0 else f"{n}_{s}"


def validate(rows, xr):
    errors = []
    if len(rows) != ROWS_N:
        errors.append(f"expected {ROWS_N} locality rows, found {len(rows)}")
    by_sno, expected = {}, {}
    seen_tokens = {}
    for r in rows:
        where = f"locality row {r['sno']}"
        sno = r["sno"]
        if sno in by_sno:
            errors.append(f"{where}: duplicate S.No")
            continue
        by_sno[sno] = r
        if r["mcd_ward_no"] != "70" or r["ac_no"] != "19":
            errors.append(f"{where}: MCD ward/AC must be 70/19")
        if r["census_ward_no"] not in IDENT_COUNTS:
            errors.append(f"{where}: unexpected census ward '{r['census_ward_no']}'")
        if r["census_town_code"] != TOWN_CODE:
            errors.append(f"{where}: town code '{r['census_town_code']}' != {TOWN_CODE}")
        for c in ("total_pop_as_printed", "sc_pop_as_printed"):
            to_int(r[c], f"{where} {c}", errors)
        if r["review_status"] != REVIEW:
            errors.append(f"{where}: review_status must be '{REVIEW}'")
        toks = expand(r["eb_list_as_printed"], where, errors)
        exp = {}
        for t in toks:
            key = (r["census_ward_no"], t)
            if key in seen_tokens:
                errors.append(f"{where}: Annexure-2 identifier {key} also appears in row {seen_tokens[key]}")
            seen_tokens[key] = sno
            splits = DOCUMENTED_SPLITS.get(key) if is_range(r["eb_list_as_printed"]) else None
            exp[t] = splits if splits else [t]
        expected[sno] = exp
    per_ward = {}
    for (w, _t) in seen_tokens:
        per_ward[w] = per_ward.get(w, 0) + 1
    if per_ward != IDENT_COUNTS:
        errors.append(f"identifier counts per census ward {per_ward} != {IDENT_COUNTS}")
    tot = sum(v for v in (to_int(r["total_pop_as_printed"], "x", []) for r in rows) if v is not None)
    sc = sum(v for v in (to_int(r["sc_pop_as_printed"], "x", []) for r in rows) if v is not None)
    if tot != PRINTED_TOTAL:
        errors.append(f"sum of row totals {tot} != printed {PRINTED_TOTAL}")
    if sc != PRINTED_SC:
        errors.append(f"sum of row SC totals {sc} != printed {PRINTED_SC}")

    found = {}   # (sno, token) -> list of normalised ids
    global_ids = {}
    sums = {}
    for i, x in enumerate(xr, start=2):
        where = f"cross-reference line {i}"
        sno = x["annexure2_row"]
        row = by_sno.get(sno)
        if row is None:
            errors.append(f"{where}: annexure2_row '{sno}' is not an existing locality row")
            continue
        if x["census_ward_no"] != row["census_ward_no"]:
            errors.append(f"{where}: census ward {x['census_ward_no']} != row {sno} ward {row['census_ward_no']}")
        if x["census_town_code"] != row["census_town_code"]:
            errors.append(f"{where}: town code {x['census_town_code']} != row {sno} town code")
        if x["match_type"] == "NO_MATCH":
            errors.append(f"{where}: unmatched Annexure-2 token '{x['annexure2_token']}'")
            continue
        token, eid = x["annexure2_token"], x["annexure3_eb_id_normalised"]
        if token not in expected[sno]:
            errors.append(f"{where}: token '{token}' is not in row {sno}'s EB list")
            continue
        if eid not in expected[sno][token]:
            errors.append(f"{where}: EB '{eid}' is not expected for token '{token}' of row {sno}"
                          f" (expected {expected[sno][token]})")
        want_form = "range_expanded" if is_range(row["eb_list_as_printed"]) else "listed"
        if x["annexure2_token_form"] != want_form:
            errors.append(f"{where}: token form '{x['annexure2_token_form']}' != '{want_form}'")
        want_mt = "exact" if eid == token else "sub_eb_split_of_token"
        if x["match_type"] != want_mt:
            errors.append(f"{where}: match_type '{x['match_type']}' != '{want_mt}'")
        code = x["annexure3_eb_code_as_printed"]
        if not re.fullmatch(r"\d{6}", code):
            errors.append(f"{where}: EB code '{code}' is not 6 digits")
        elif normalise(code) != eid:
            errors.append(f"{where}: code {code} does not normalise to '{eid}'")
        pg = to_int(x["annexure3_pdf_page"], f"{where} page", errors)
        if pg is not None and not 1 <= pg <= 36:
            errors.append(f"{where}: Annexure-3 page {pg} outside 1-36")
        gk = (x["census_ward_no"], eid)
        if gk in global_ids:
            errors.append(f"{where}: Annexure-3 EB {gk} matched more than once (first at line {global_ids[gk]})")
        global_ids[gk] = i
        found.setdefault((sno, token), []).append(eid)
        t_ = to_int(x["annexure3_total_pop"], f"{where} total pop", errors)
        s_ = to_int(x["annexure3_sc_pop"], f"{where} SC pop", errors)
        if t_ is not None and s_ is not None:
            a = sums.setdefault(sno, [0, 0])
            a[0] += t_
            a[1] += s_
        if x["review_status"] != REVIEW:
            errors.append(f"{where}: review_status must be '{REVIEW}'")
    for sno, exp in expected.items():
        for token, ids in exp.items():
            got = found.get((sno, token), [])
            for miss in sorted(set(ids) - set(got)):
                errors.append(f"row {sno}: expected EB '{miss}' (token '{token}') is missing from the cross-reference")
            for d in sorted({g for g in got if got.count(g) > 1}):
                errors.append(f"row {sno}: EB '{d}' is duplicated in the cross-reference")
    if len(xr) != XR_N:
        errors.append(f"expected {XR_N} cross-reference rows, found {len(xr)}")
    for sno, r in by_sno.items():
        want = [to_int(r["total_pop_as_printed"], "x", []), to_int(r["sc_pop_as_printed"], "x", [])]
        if sums.get(sno) != want:
            errors.append(f"row {sno}: Annexure-3 EB sums {sums.get(sno)} != printed {want}")
    return errors


def scan_claims(directory):
    errors = []
    for name in ("ward70_locality_rows.csv", "ward70_eb_crossref.csv"):
        path = directory / name
        if path.exists() and re.search(r"human_verified|physically_verified", path.read_text(encoding="utf-8")):
            errors.append(f"{name} must not contain human_verified/physically_verified")
    return errors


def main(argv):
    directory = Path(argv[1]) if len(argv) > 1 else DEFAULT_DIR
    try:
        rows = load(directory / "ward70_locality_rows.csv", ROW_COLS)
        xr = load(directory / "ward70_eb_crossref.csv", XR_COLS)
    except InputError as e:
        print(f"Ward 70 register check FAILED (invalid input): {e}")
        return 2
    errors = validate(rows, xr) + scan_claims(directory)
    if errors:
        print("Ward 70 register check FAILED:")
        for e in errors:
            print(" -", e)
        return 1
    print("Ward 70 register check passed: 19 rows, 78,483 / 7,232 reconcile, 146 EB rows matched, "
          "every row's EB set and populations agree.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
