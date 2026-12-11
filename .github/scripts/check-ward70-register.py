#!/usr/bin/env python3
"""Consistency checks for the Ward 70 EB register (TSS-004A).

Standard library only. Verifies the committed CSV transcriptions against the totals
printed in the source documents and against each other. It does NOT verify the
CSVs against the PDFs (that needs the source files and a human reviewer).
"""
import csv
import re
import sys
from pathlib import Path

D = Path(__file__).resolve().parents[2] / "docs" / "research-data" / "ward-70"
PRINTED_TOTAL, PRINTED_SC = 78483, 7232
errors = []


def fail(msg):
    errors.append(msg)


def expand(eb):
    if "-" in eb and "," not in eb:
        a, b = (int(x) for x in eb.split("-"))
        return [str(i) for i in range(a, b + 1)]
    return eb.split(",")


rows = list(csv.DictReader(open(D / "ward70_locality_rows.csv", newline="")))
xr = list(csv.DictReader(open(D / "ward70_eb_crossref.csv", newline="")))

if len(rows) != 19:
    fail(f"expected 19 locality rows, found {len(rows)}")
if sum(int(r["total_pop_as_printed"]) for r in rows) != PRINTED_TOTAL:
    fail("sum of row totals != printed 78,483")
if sum(int(r["sc_pop_as_printed"]) for r in rows) != PRINTED_SC:
    fail("sum of row SC totals != printed 7,232")

tokens = {}
for r in rows:
    for tok in expand(r["eb_list_as_printed"]):
        key = (r["census_ward_no"], tok)
        if key in tokens:
            fail(f"duplicate Annexure-2 identifier {key}")
        tokens[key] = r["sno"]
per_ward = {}
for (w, _t) in tokens:
    per_ward[w] = per_ward.get(w, 0) + 1
if per_ward != {"73": 110, "74": 33}:
    fail(f"Annexure-2 identifier counts per census ward unexpected: {per_ward}")

seen = set()
sums = {}
for x in xr:
    if x["match_type"] == "NO_MATCH":
        fail(f"unmatched Annexure-2 token {x['census_ward_no']}|{x['annexure2_token']}")
        continue
    key = (x["census_ward_no"], x["annexure3_eb_id_normalised"])
    if key in seen:
        fail(f"Annexure-3 EB matched twice: {key}")
    seen.add(key)
    code = x["annexure3_eb_code_as_printed"]
    if not re.fullmatch(r"\d{6}", code):
        fail(f"bad EB code {code}")
    n, s = int(code[:4]), int(code[4:])
    norm = str(n) if s == 0 else f"{n}_{s}"
    if norm != x["annexure3_eb_id_normalised"]:
        fail(f"code {code} does not normalise to {x['annexure3_eb_id_normalised']}")
    a = sums.setdefault(x["annexure2_row"], [0, 0])
    a[0] += int(x["annexure3_total_pop"])
    a[1] += int(x["annexure3_sc_pop"])
if len(xr) != 146:
    fail(f"expected 146 cross-reference rows, found {len(xr)}")
for r in rows:
    got = sums.get(r["sno"])
    if got != [int(r["total_pop_as_printed"]), int(r["sc_pop_as_printed"])]:
        fail(f"row {r['sno']}: Annexure-3 EB sums {got} differ from printed")
for name in ("ward70_locality_rows.csv", "ward70_eb_crossref.csv"):
    text = (D / name).read_text()
    if re.search(r"human_verified|physically_verified", text):
        fail(f"{name} must not contain verification claims")
    if not re.search(r"pending_human_second_review", text):
        fail(f"{name} lacks review_status")

if errors:
    print("Ward 70 register check FAILED:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print("Ward 70 register check passed: 19 rows, 78,483 / 7,232 reconcile, 146 EB rows matched, row sums agree.")
