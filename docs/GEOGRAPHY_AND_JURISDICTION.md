# Geography and Jurisdiction

> **Status:** Research record (TSS-002). Facts below were read from official documents on the retrieval date shown. Items marked **Unresolved** could not be established. Nothing here is an interpretation of law, and no boundary geometry has been created.

**Retrieval date for all entries:** 2026-12-11. **Retrieved by:** automated fetch plus manual reading of extracted text (PDF text extraction can mis-order rows; see limitations).

## 1. Verification status vocabulary

| Status | Meaning |
| --- | --- |
| Verified (primary) | Read in a retrieved official document; cited with section reference |
| Partial | Seen only in a search excerpt, or only part of the document read |
| Lead | Plausible, not confirmed by a primary source |
| Unresolved | Not established; do not use |

Human second-review of "Verified (primary)" entries is still pending (see `EVIDENCE_VERIFICATION_MODEL.md`).

## 2. Findings

| ID | Fact | Source (ID) and original URL | Publication date | Reference | Status |
| --- | --- | --- | --- | --- | --- |
| G-001 | MCD Ward **70** is named **Shastri Nagar**. | SRC-002 `https://sec.delhi.gov.in/sites/default/files/SCERT/circulars-orders/fdo_final.pdf`; SRC-004 | Order dated 17 Oct 2022 (Delhi Gazette Extraordinary); annexure date not stated | Annexure-2, "Final Delimitation-2022", Ward 70 block | Verified (primary) |
| G-002 | Ward 70 lies in Assembly Constituency **19 Sadar Bazar**. | SRC-002 | as above | Annexure-2, Ward 70 block, AC column | Verified (primary) |
| G-003 | Ward 70 total population **78,483**; SC population **7,232**, as printed in the order. | SRC-002; SRC-004; SRC-003 (excerpt) | as above | Annexure-2 "Total Population" row for Ward 70; order Note 1-2 | Verified (primary) for what is printed. The order's Note 2 says ward boundaries are drawn on tentative Census-2011 EB maps, and Note 1 says Census-2011 figures prevail if a clerical error is found. These are 2011 figures, not current population |
| G-004 | MCD's property-tax colony mapping places the 17 colonies whose post-delimitation ward is named SHASTRI NAGAR in **City S.P. Zone**. | SRC-007 `https://mcdonline.nic.in/ptrmcd/web/citizen/property/downloadPdfFile/New_colony_ward_zone_mapping` | PDF cites MHA notifications dated 17/10/2022 and 06/12/2022; PDF publication date not stated | Rows where "After Delimitation New Ward" = SHASTRI NAGAR | Verified (primary) for the ward **name** to zone link. The PDF does not print ward numbers, so the link to "Ward 70" is by name match; a number-to-zone statement was seen only in a search excerpt of SRC-008 (Partial) |
| G-005 | MCD's own zone names (exact spellings) are listed at the zones page; "City-SP Zone" is one of 12. | SRC-009 `https://mcdonline.nic.in/portal/zones` | not stated | Zones list | Verified (primary) |
| G-006 | Ward 70 has **19 locality rows** in the official enumeration-block (EB) list (table in section 3). | SRC-002; SRC-004 | as above | Annexure-2, S.No 1-19 | Verified (primary). Re-checked in the review: all 19 rows (locality, census ward, EB list, population, SC) are identical in SRC-002 and SRC-004, which are the **same order** (same origin, not independent corroboration). PDF extraction laid out rows 17-19 differently in the two files; the values agree. **TSS-004A update:** full EB lists, the Annexure-3 cross-reference and population reconciliation are in `WARD_70_EB_REGISTER.md` |
| G-007 | The delimitation order defines wards by EB lists and maps, not by a written boundary description. No "bounded by" text was found in the order text retrieved. | SRC-004 | 17 Oct 2022 | Whole text searched | Partial (text search of extracted PDF only) |
| G-008 | The SEC publishes an individual map sheet for Ward 70, retrievable by direct URL. It is **access-restricted**: footer text says restricted for departmental use only, not for export, reproduction in whole or part prohibited without written permission of Geospatial Delhi Limited, Government of Delhi copyright, print date 13-10-2022. | SRC-005 direct PDF `https://sec.delhi.gov.in/sites/default/files/SEC/universal-tab/ward_70_shastri_nagar.pdf`; listing SRC-030 | PDF created 13 Oct 2022; server Last-Modified 14 Nov 2022 (listing gives no per-file date) | Retrieved 2026-12-11 (HTTP 200, 1 page A3); footer text read; hash in `GOVERNMENT_SOURCE_REGISTER.md` section 2b | Verified (primary) for existence, identity and restriction notice. **Reuse not permitted**: the file is not stored in this repository and no boundary is traced from it. This **corrects** TSS-002 (G-008 previously said the file was not retrievable; the URL recorded then was outdated) |
| G-009 | A **reusable, authorised** boundary geometry (polygon) for Ward 70. | none: the only official map found (SRC-005) is restricted and no official machine-readable boundary with a reuse licence was found | n/a | `GOVERNMENT_SOURCE_REGISTER.md` section 2b | **Unresolved.** Blocked on written permission or published reuse terms (draft request in section 11; not sent) |
| G-010 | Whether **all of the locality commonly called Shastri Nagar** is inside Ward 70. | n/a | n/a | EB extents (SRC-029) describe Shastri Nagar blocks A, B, E, E2, F, FK, L, L2, M and Lalita block inside Ward 70, but say nothing about Shastri Nagar areas elsewhere | **Unresolved** (see section 4). Not answerable from textual EB extents alone |
| G-011 | Street and road names inside the ward. | n/a | n/a | SRC-029 gives block/house-number/gali (lane) numbers and some landmarks per EB, **not** a road list | **Unresolved**. EB extents are census descriptions; no street, road-ownership or service-responsibility statement is derived from them |
| G-012 | Neighbouring wards and exact adjacency. | n/a | n/a | requires boundary geometry (restricted, see G-009) | **Unresolved** |

## 3. Official locality list for Ward 70

Source: SRC-002, Annexure-2, Ward 70 block (also reproduced in SRC-004). Spellings are as printed. "Census ward" is the 2011 census ward number printed in the order. The EB number lists are omitted here for brevity; they are required when the geometry is built.

| S.No | Locality (as printed) | Census ward | Population | SC population |
| --- | --- | --- | --- | --- |
| 1 | Gulabi Bagh Delhi Admn. Flats | 73 | 7,475 | 1,566 |
| 2 | Nimri village House no. WZ, and shastri nagar block A,B | 73 | 3,129 | 206 |
| 3 | Shastri nagar block F | 73 | 1,721 | 226 |
| 4 | Shastri nagar block FK | 73 | 307 | 0 |
| 5 | Shastri nagar block L | 73 | 4,535 | 293 |
| 6 | Shastri nagar block L2 | 73 | 2,744 | 286 |
| 7 | Shastri nagar block A | 73 | 13,391 | 975 |
| 8 | Shastri nagar Block B | 73 | 12,986 | 1,010 |
| 9 | Shastri nagar block E | 73 | 3,186 | 250 |
| 10 | Shastri nagar block E2 | 73 | 4,129 | 147 |
| 11 | Shastri nagar Block no. M | 73 | 3,817 | 235 |
| 12 | Shastri nagar Lalita block | 73 | 1,057 | 169 |
| 13 | Anand Nagar | 74 | 1,443 | 11 |
| 14 | DDA Four Storey Flat Inderlok, BLOCK A, B, BLOCK 1 TO 12 | 74 | 3,781 | 751 |
| 15 | Inderlok Colony BLOCK - A1 TO A22, Chappal Mkt | 74 | 5,112 | 0 |
| 16 | Inderlok Colony BLOCK - A1 TO A22, Chappal Mkt, Tulsi Nagar | 74 | 3,443 | 173 |
| 17 | Sarai Rohilla Sarai Basti | 74 | 2,026 | 424 |
| 18 | Subhadra Colony Sarai Rohilla Block B, A | 74 | 2,041 | 18 |
| 19 | West Moti Bagh | 74 | 2,160 | 492 |

The row populations sum to the printed ward total of 78,483, and the SC column to 7,232 (recomputed in the review). Rows 15 and 16 both carry the text "Inderlok Colony BLOCK - A1 TO A22, Chappal Mkt" with different EB sets; this is as printed.

### Colony names in MCD's property-tax mapping (SRC-007)

For wards named SHASTRI NAGAR after delimitation, MCD lists: Anand Nagar; Harijan Basti New Rohtak Road; Inderlok A Block; Inderlok B Block; Motibagh Industrial Area (Karol Bagh); Nai Basti Anand Parbat; Neemri Village; Sadbora Khurd; Sarai Basti; Shahjadabag; Shahzadabagh Extension; Shastri Nagar; Shehzadabad Bagh Industrial Area; Shivaji Nagar; Shubhadra Colony; Tulsi Nagar; Vardhman Nagar. All are listed under City S.P. Zone.

### Cross-source observations (not resolved)

- The SEC EB list and the MCD colony list use **different naming schemes** (for example "Gulabi Bagh Delhi Admn. Flats" appears only in the SEC list; "Shahzadabagh", "Sadbora Khurd", "Vardhman Nagar", "Shivaji Nagar" appear only in the MCD list). Whether these are different names for the same places or different areas is **unresolved**. They must not be merged without the maps.
- MCD's list is a property-tax colony list; the SEC's is a census/electoral enumeration list. Neither is, by itself, a statement of who is responsible for a road or asset.

## 4. "Shastri Nagar" is ambiguous

Official sources contain several places with similar names. These must not be conflated:

| Name in source | Ward and zone per source | Source |
| --- | --- | --- |
| Ward 70 SHASTRI NAGAR | AC 19 Sadar Bazar; City S.P. Zone | SRC-002, SRC-007 |
| Colonies "New Lahore ... Shastri Nagar", "Sarojani Park, Shastri Nagar", "Sunder Park, Shastri Nagar", "Rani Garden Extn. Shastri Nagar Delhi-31" | Ward GEETA COLONY (ward 210); Shahdara South Zone | SRC-007; SRC-002 (Ward 210 row "NEW LAHORE SHASTRI NAGAR", AC 60 Krishna Nagar) |
| Ward 213 SHASTRI PARK | AC 61 Gandhi Nagar (SRC-002); Shahdara South Zone (SRC-007) | SRC-002, SRC-007 |

Consequence: any complaint or record naming "Shastri Nagar" needs its location checked against the Ward 70 locality list before it is treated as Ward 70. Whether the ward's name was assigned by the Commission to the whole of what residents call Shastri Nagar is not stated in any source read.

## 5. Administrative jurisdictions identified so far

| Level | Value | Status |
| --- | --- | --- |
| State/UT | NCT of Delhi | Verified (SRC-004 is a Delhi Gazette notification) |
| Local body | Municipal Corporation of Delhi | Verified |
| MCD zone | City S.P. Zone | Verified by ward name (SRC-007); see G-004 |
| Ward | 70 Shastri Nagar (250-ward scheme of 2022) | Verified |
| Assembly constituency | 19 Sadar Bazar | Verified |
| Parliamentary constituency | not retrieved | Unresolved |
| Revenue district / sub-division | not retrieved | Unresolved |
| Delhi Police district and police station(s) | not established from an official source | Unresolved |
| DJB zone | ZRO 14 (Pratap Nagar) lists Shastri Nagar for **water-bill issues only** (SRC-011) | Partial; operational jurisdiction unresolved |
| Electricity distribution company | not established | Unresolved |

## 6. Delimitation context

The 2022 delimitation set 250 wards (42 reserved for Scheduled Castes) under the Delhi Municipal Corporation Act, 1957 as amended in 2022, per the recitals of SRC-004. The Act's text and amendment have **not** been verified by this project (see `LEGAL_FRAMEWORK.md`). Pre-2022 ward names (for example "Anand Parvat" for some colonies now in Ward 70) appear in SRC-007; historic records published under old ward names need mapping before use.

## 7. SEC enumeration localities versus MCD property-tax colonies

These are two different lists made for different purposes and **must not be treated as one list**:

| Aspect | SEC Annexure-2 (SRC-002/004) | MCD colony mapping (SRC-007) |
| --- | --- | --- |
| Purpose | Defining ward membership by census enumeration blocks | Property-tax colony to ward and zone mapping |
| Unit | Locality text for sets of EBs, with population | Colony name |
| Ward key | Ward number and name | Ward **name** only |
| Count for Ward 70 / "Shastri Nagar" | 19 rows | 17 colonies |
| Overlap by name | Anand Nagar, Tulsi Nagar, Inderlok, Shastri Nagar, Sarai Basti, Subhadra Colony and Nimri/Neemri village appear in both, with different spellings and granularity | |
| Only in SEC list | Gulabi Bagh flats, West Moti Bagh, Shastri Nagar blocks as separate rows | |
| Only in MCD list | Sadbora Khurd, Shahzadabagh, Shahzadabagh Extension, Shehzadabad Bagh Industrial Area, Vardhman Nagar, Shivaji Nagar, Harijan Basti New Rohtak Road, Nai Basti Anand Parbat, Motibagh Industrial Area | |

Whether an MCD-only colony lies inside the SEC enumeration blocks is **unresolved**. Overlap by name is not proof of the same area.

## 8. Review corrections (post-PR review)

| # | Correction or clarification |
| --- | --- |
| 1 | G-003 scope narrowed: the figures are 2011-census-based as the order itself states in its Notes; they are not current population. |
| 2 | G-004 scope narrowed: the MCD PDF links ward **name** to zone; it does not print ward numbers. Ward 70 is tied to it by name only. |
| 3 | G-006: confirmed against two retrievals of the same order; recorded that they are same-origin. |
| 4 | Added section 7 separating SEC EB localities from MCD property-tax colonies. |
| 5 | G-007 remains Partial: only the phrases "bounded by" and "boundary of ward" were searched in extracted text. |
| 6 | The DJB entry is a billing-office mapping (see `DEPARTMENT_DIRECTORY.md`); it was not changed to an operational mapping. |
| 7 | No claim was upgraded to verified in this review. Human second review is still pending for all entries. |

## 9. Required next steps

1. ~~Obtain the Ward 70 map~~ Done in TSS-004A for reading only (hash recorded); reuse needs written permission (section 11).
2. ~~Obtain Annexure-3 for EB extents~~ Done for AC 19 (`WARD_70_EB_REGISTER.md`); human second review of the transcription is still required.
3. Decide how boundary geometry will be created (digitising official maps is an interpretation step requiring review; Q-013).
4. Ask the owner what area "Shastri Nagar" should mean for the pilot (Ward 70 as an administrative unit, or the colloquial locality) (Q-014).

## 10. TSS-004A: pilot scope recommendation (recommendation only, not a decision)

**Recommendation to the architect and owner:** define the pilot area as the **official MCD Ward 70 (Shastri Nagar) administrative unit under the 2022 delimitation**, documented through its 19 SEC locality rows and enumeration-block (EB) list (`WARD_70_EB_REGISTER.md`), rather than the colloquial locality "Shastri Nagar".

Reasons: it is the only definition with an official identifier (ward number 70, AC 19, City S.P. Zone), an official EB list and official map; the colloquial name is ambiguous (several "Shastri Nagar" places exist in official sources, G-010, section 4).

**Proposed handling of records (if the owner approves):**

- A record that mentions only "Shastri Nagar" must **not** be assigned to Ward 70 automatically.
- Assignment to Ward 70 needs a sufficiently precise match: a street address or house/block reference that matches an EB extent, an EB reference, or equivalent official evidence.
- Records with an uncertain or out-of-scope result are **preserved** with an explicit scope status (for example `in_scope_confirmed`, `scope_uncertain`, `outside_ward_70`); no grievance is discarded solely because boundary matching is unknown.
- The EB extents are census descriptions of 2011 enumeration areas. Matching a house number to an EB extent is a human-reviewed interpretation, not an automated routing rule.

**Open and not closed by this milestone:** Q-001 (boundary verification process: map found but restricted), Q-013 (how geometry may be created: blocked on permission), **Q-014** (what "Shastri Nagar" means for the pilot: needs the owner's explicit approval; this recommendation does not close it), Q-021 (SRID). No product, database or routing behaviour changes.

## 11. DRAFT permission and data request (for owner review only - NOT SENT)

> **Status:** Draft text only. It has not been sent, no RTI has been filed and no official has been contacted. The owner decides whether, to whom and by what route to send anything. Legal review of the wording is recommended (Q-020).

*To: the appropriate public authority (to be chosen by the owner: State Election Commission, NCT of Delhi, and/or Geospatial Delhi Limited, and/or Municipal Corporation of Delhi).*

Subject line: Request for authorised Ward 70 (Shastri Nagar) boundary data and written reuse permission - non-commercial civic transparency project

1. The final individual map of MCD Ward 70 (Shastri Nagar) under the Municipal Wards Delimitation 2022 (SEC Annexure-4) is published on the SEC website with the notice "Restricted for departmental use only - not for export" and a statement that reproduction in whole or part requires written permission of Geospatial Delhi Limited.
2. Please provide, or confirm the correct route to obtain, an authorised copy of the Ward 70 boundary in a machine-readable form (for example shapefile, GeoJSON or KML), with its coordinate reference system, and with any applicable licence.
3. Please state the licence or written permission that applies to this boundary data, in particular whether it may be (a) digitised or traced from the published map, (b) transformed and stored in a database, (c) displayed on a public civic-information website, and (d) redistributed in a public civic platform, with or without attribution.
4. If permission is not available, please state the reason and any alternative lawful route.
5. Please also confirm whether a corrected or later version of the Ward 70 map or of the Annexure-2/Annexure-3 enumeration-block lists has been issued.

The project is non-commercial, uses no paid services, and will not publish the data until permitted terms are confirmed. (Wording on whether this is an ordinary request or an RTI application is for the owner and legal review.)
