# Ward 70 Enumeration-Block (EB) Register

> **Status:** TSS-004A research evidence. Every value below is **machine-transcribed from official State Election Commission (SEC) PDFs and is pending human second review**. Nothing here is `human_verified` or `physically_verified`. No field inspection was done. This register does not approve any decision: Q-001, Q-013, Q-014 and Q-021 stay open, and **no owner approval of the pilot scope (Q-014) is recorded**; the scope text in `GEOGRAPHY_AND_JURISDICTION.md` section 10 is a recommendation only.

**Scope:** the 19 locality rows for MCD Ward 70 "Shastri Nagar" (AC 19 Sadar Bazar) in the SEC Delimitation 2022 annexures, their enumeration-block (EB) lists, and the matching detailed EB extents in the AC 19 annexure. **Retrieved:** 2026-12-11. Source IDs and file hashes are in `GOVERNMENT_SOURCE_REGISTER.md` (SRC-002, SRC-028, SRC-029).

**Populations are Census-2011-derived historical figures** (the order says ward boundaries are drawn on tentative Census-2011 EB maps). They are not current populations.

Machine-readable files (CSV, UTF-8):

- `docs/research-data/ward-70/ward70_locality_rows.csv` - the 19 rows with complete EB lists.
- `docs/research-data/ward-70/ward70_eb_crossref.csv` - 146 Annexure-3 EB rows matched to the 19 rows, with the extent text exactly as printed, populations, locality and Annexure-3 PDF page.
- `.github/scripts/check-ward70-register.py` - consistency check run by `check-structure.sh` (it checks the CSVs against each other and against the printed totals; it does not read the PDFs).

## 1. Provenance and what each statement rests on

| Statement | Basis |
| --- | --- |
| The 19 rows, EB lists, localities and populations | **Recorded by an official source** (SRC-002, Annexure-2, PDF pages 115-116). Text layer read with two extraction methods that agree (both are the same source, not independent corroboration) |
| EB extent descriptions, EB populations | **Recorded by an official source** (SRC-029, Annexure-3, AC 19, PDF pages 1-5, 7, 9, 10). The PDF is scanned images with no text layer, so values are OCR output corrected by reading each rendered page. Pending human second review |
| Agreement between Annexure-2 and Annexure-3 | Both are SEC records of the same delimitation. This is an **internal consistency check, not independent corroboration** |
| EB code convention (below) | **Inferred** from agreement of the data, not stated in either document |
| Anything about physical streets, road ownership, neighbours or service responsibility | **Unknown** - not derived from these records |
| The Ward 70 boundary polygon | **Cannot be reused** - the only official map is restricted (see `GOVERNMENT_SOURCE_REGISTER.md` section 2b); G-009 stays unresolved |

## 2. The 19 locality rows (SRC-002, Annexure-2)

All 19 rows read: MCD Ward `70 SHASTRI NAGAR`, AC `19 SADAR BAZAR`, census town code `800441`. Locality names are copied as printed (including capitalisation and spacing). Where the PDF wrapped a long EB list across lines the wrapped fragments were rejoined; the cell extraction of the PDF confirms the rejoined lists. Ranges such as `15-16` are **printed as ranges** in Annexure-2; they are shown unexpanded here.

| S.No | Census ward | EB list as printed in Annexure-2 | Locality as printed | Total pop | SC pop | Annexure-2 PDF page |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 73 | `77,78,79,80,81,82,83,84,85,86,87,88,89` | Gulabi Bagh Delhi Admn. Flats | 7,475 | 1,566 | 115 |
| 2 | 73 | `19,75_1,75_2,76,90,91,92` | Nimri village House no. WZ, and shastri nagar block A,B | 3,129 | 206 | 115 |
| 3 | 73 | `10,7,8,9` | Shastri nagar block F | 1,721 | 226 | 115 |
| 4 | 73 | `94` | Shastri nagar block FK | 307 | 0 | 115 |
| 5 | 73 | `17,18,20,21,22,23,24` | Shastri nagar block L | 4,535 | 293 | 115 |
| 6 | 73 | `11,12,13,14_1,14_2` | Shastri nagar block L2 | 2,744 | 286 | 115 |
| 7 | 73 | `55_1,55_2,56,57_1,57_2,58,59,60,61,62,63,64,65,66_1,66_2,67,68_1,68_2,69_1,69_2,70,71,72,73_1,73_2,74` | Shastri nagar block A | 13,391 | 975 | 115 |
| 8 | 73 | `35,37_1,37_2,38,39_1,39_2,40_1,40_2,41,42,43,44,45,46,47,48,49_1,49_2,50,51,52_1,52_2,53,54` | Shastri nagar Block B | 12,986 | 1,010 | 115 |
| 9 | 73 | `25,26,27,28,36` | Shastri nagar block E | 3,186 | 250 | 115 |
| 10 | 73 | `29,30,31,32_1,32_2,33,34_1,34_2,93` | Shastri nagar block E2 | 4,129 | 147 | 115 |
| 11 | 73 | `1,2_1,2_2,3,4,5,6` | Shastri nagar Block no. M | 3,817 | 235 | 115 |
| 12 | 73 | `15-16` | Shastri nagar Lalita block | 1,057 | 169 | 115 |
| 13 | 74 | `77-78` | Anand Nagar | 1,443 | 11 | 115 |
| 14 | 74 | `39,40,85,86,87,88` | DDA Four Storey Flat Inderlok, BLOCK A, B, BLOCK 1 TO 12 | 3,781 | 751 | 115 |
| 15 | 74 | `70-76` | Inderlok Colony BLOCK - A1 TO A22 , Chappal Mkt | 5,112 | 0 | 115 |
| 16 | 74 | `79-84` | Inderlok Colony BLOCK - A1 TO A22 , Chappal Mkt, Tulsi Nagar | 3,443 | 173 | 116 |
| 17 | 74 | `35-38` | Sarai Rohilla Sarai Basti | 2,026 | 424 | 116 |
| 18 | 74 | `31,32,33,34` | Subhadra Colony Sarai Rohilla Block B, A | 2,041 | 18 | 116 |
| 19 | 74 | `27-30` | West Moti Bagh | 2,160 | 492 | 116 |
| | | | **Printed total (Annexure-2 p.116)** | **78,483** | **7,232** | |

## 3. Validation results

| Check | Result |
| --- | --- |
| Exactly 19 locality rows | Pass |
| Sum of the 19 total populations = printed 78,483 | Pass (12 census-ward-73 rows = 58,477; 7 census-ward-74 rows = 20,006) |
| Sum of the 19 SC populations = printed 7,232 | Pass (5,363 + 1,869) |
| Duplicate EB identifiers within a census ward in Annexure-2 | None |
| Identifier count after expanding printed ranges (interpretation, see 4.2) | 110 for census ward 73 (base numbers 1-94, no gaps) and 33 for census ward 74 |
| Every Annexure-2 identifier matched to Annexure-3 | Pass: 0 unmatched. 146 Annexure-3 EB rows matched (110 + 36) |
| Annexure-3 EB rows matched more than once | None |
| For each of the 19 rows: sum of matched Annexure-3 EB total and SC populations = the row's printed values | Pass for all 19 rows (exact, no residual) |
| Annexure-2 row locality equals the Annexure-3 locality of its EBs | Pass except row 16, whose printed locality combines two Annexure-3 localities (`Inderlok Colony BLOCK - A1 TO A22 , Chappal Mkt` and `Tulsi Nagar`) |

The exact population agreement is also a check on the transcription: an OCR digit error would have broken a row sum. It does not replace a human re-read.

## 4. Cross-reference method and findings

**Composite key:** census ward number + census town code (`800441` for every row) + EB identifier. A bare EB number is **not** unique: census ward 73 and census ward 74 each contain an EB 1, 2, 3 and so on, and census ward 74 is split between Ward 70 and other wards (only 36 of its EBs in AC 19 belong to Ward 70).

### 4.1 EB code convention (inferred)

Annexure-3 prints a 6-digit EB code, for example `000100`, `000201`, `001401`. Annexure-2 prints suffixed identifiers such as `2_1`, `2_2`, `14_1`. The data agree on this reading: **4-digit EB number followed by a 2-digit suffix, with `00` meaning "no suffix"** (`000201` = `2_1`, `001402` = `14_2`, `007301` = `73_1`). Evidence: for every census-ward-73 row, matching on this convention reproduces the row's printed total and SC populations exactly. Neither document states the convention, so it is **inferred and not verified**. Numeric equivalence was not assumed: each identifier was matched by the composite key and then checked by population.

### 4.2 Range notation versus suffixed EBs (ambiguity reported, not repaired)

Annexure-2 prints census-ward-74 identifiers (and census-ward-73 row 12) as ranges: `15-16`, `77-78`, `70-76`, `79-84`, `35-38`, `27-30`. Annexure-3 splits some EBs inside those ranges into suffixed parts. The following were found, and **each is a reading of the range, not something Annexure-2 prints**:

| Annexure-2 row | Printed | Annexure-3 EBs found inside the range |
| --- | --- | --- |
| 15 | `70-76` | 70, 71, 72, **73_1, 73_2**, 74, **75_1, 75_2**, 76 (9 EBs for 7 numbers) |
| 16 | `79-84` | 79, 80, 81, **82_1, 82_2**, 83, 84 (7 EBs for 6 numbers) |

The inclusive-range reading reproduces rows 13-19 populations exactly (rows 15 and 16 only balance if the suffixed parts are included), which supports it, but it remains an interpretation. In census ward 73 the same suffixed numbers (`73_1`, `73_2`, `75_1`, `75_2`) are listed explicitly in rows 7 and 2; those are different EBs from the census-ward-74 `73_x`/`75_x`, which is why the census ward must be part of the key.

### 4.3 Other observations

- Census ward 73: all 110 census-ward-73 EB entries on Annexure-3 pages 1-5 are on the Ward 70 list (census ward 73 EBs in any other part of the PDF were not looked for). Census ward 74: only the 36 EBs listed above are; the other census-ward-74 EBs in AC 19 (pages 5-11) are not on the Ward 70 list.
- Annexure-3 lists census ward 74 EB `000100` ("Industrial area New Rohtak Road Anand Parbat") on page 5; it is **not** in Ward 70 and is not in the cross-reference file.
- Annexure-2 row 2 lists EB `19`, whose Annexure-3 extent is printed as a Shastri Nagar block B house-number range under the locality `Nimri village House no. WZ, and shastri nagar block A,B`. The locality name and the extent text do not describe the same area. Reported as printed.

### 4.4 Source text anomalies kept as printed

These are in the Annexure-3 text and were **not corrected**:

| EB code | Printed text | Note |
| --- | --- | --- |
| `000201` | `house no. 51 to7 5 gali no. 1 to 3` | probably `51 to 75`; stray space |
| `001900` | `block B house no.1781,1752 to 1757 ... all sub to nos.` | block B reference under a locality named Nimri/block A,B; wording `all sub to nos.` |
| `004600`, `004700`, `004800` | `Shastri nagar block B` | no house-number range printed |
| `008900` (census ward 73) | `Gulabi Bagh Delhi Admn. Flats` | no number range printed |
| `009100` | `Shastri nagar block A house no.845 to 885 ... .` | locality column says Nimri village / block A,B |
| `007302` | `Shaheed udham singh market 800/1to 800/42 ...` | no `including all sub nos.` wording; run-together text as printed |
| `003900` (census ward 74) | `Police Bogh` | likely `Police Booth`; kept as printed |
| `008800` (census ward 74) | `Milk Both` | likely `Milk Booth`; kept as printed |

## 5. What this register does not establish

- Where Ward 70 lies on the ground. EB extents are house-number and block descriptions, not coordinates.
- Any street name, road ownership, neighbouring ward or service responsibility. Block names such as `Shastri nagar block A` and house-number ranges are **EB census descriptions**, and are a different list from MCD's property-tax colony names (`GEOGRAPHY_AND_JURISDICTION.md` section 7).
- Whether the whole colloquial Shastri Nagar is inside Ward 70 (G-010 stays unresolved).
- That the transcription is error-free. A human reviewer must re-read the PDF pages against the CSV before any value is relied on.

## 6. Method and limits of the extraction

1. Annexure-2 (SRC-002): `pdftotext -layout` and a table extraction of PDF pages 115-116; both agree.
2. Annexure-3 (SRC-029): the PDF has no text layer. Pages were rendered to images and read by OCR, then **each page used was read visually and transcribed** into the CSV; digit confusions that OCR made (for example `8` read as `6`, `0082` read as `0063`) were resolved this way, not silently: where the OCR text and the page image disagree, the page image was followed and the row sums were used as a check. The rendered page images are **not** committed.
3. Annexure-3 pages 6 and 8 and the rest of pages 7, 9-11 (census-ward-74 EBs outside the Ward 70 list) were not transcribed.
4. The rendering and transcription were done by an AI assistant. That is machine transcription. It is not a human verification.
