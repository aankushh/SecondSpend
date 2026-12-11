# Government Source Register

> **Status:** Research register (TSS-002). A source being **identified** is different from a dataset being **retrieved**. Each row says which. No dataset has been ingested, no site was crawled, and no restricted site was scraped. Pages and PDFs were fetched individually and read.

**Last checked (all rows):** 2026-12-11.

## 1. Column notes

- **Retrieval:** `Retrieved and read` (file/page fetched and content read), `Excerpt only` (seen only in a search result excerpt), `Reachable only` (URL returned HTTP 200; content not read), `Not reachable` (no response from the research environment), `Listed, not retrievable`.
- **Verification:** `Verified` (authentic official host, content read), `Partial`, `Lead`.
- **Licence:** not assessed for any source. Terms of use and licences must be reviewed before ingestion (`LEGAL_FRAMEWORK.md` L-8).
- Access method for every row so far is manual HTTP download by a human or single-page fetch. No automated recurring collection is approved.

## 2. Sources

| ID | Organisation | Source name | Official URL | Data type | Coverage | Frequency | Retrieval | Verification | Modules |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SRC-001 | State Election Commission, NCT of Delhi | Delimitation Order 2022 (index page) | `https://sec.delhi.gov.in/sec/delimitation-order-2022` | Index of orders and annexures | 250 MCD wards | One-off (2022) | Retrieved and read | Verified | M1 |
| SRC-002 | State Election Commission, NCT of Delhi | Annexure-2: Ward wise EB localities | `https://sec.delhi.gov.in/sites/default/files/SCERT/circulars-orders/fdo_final.pdf` | PDF table: ward, AC, EB numbers, locality, population | All wards; Ward 70 extracted | One-off | Retrieved and read | Verified | M1 |
| SRC-003 | State Election Commission, NCT of Delhi | Annexure-1: Wards summary of population | `https://sec.delhi.gov.in/sites/default/files/SCERT/circulars-orders/wardwise_population_summary.pdf` | PDF table | All wards | One-off | Excerpt only (Ward 70 row seen) | Partial | M1 |
| SRC-004 | Ministry of Home Affairs, published in Delhi Gazette (Extraordinary), 17 Oct 2022, F. No. 53/34/2016/GAD/CN/1996 | Final Delimitation Order, 2022 for Wards of MCD (English, "Part 2") | `https://sec.delhi.gov.in/sites/default/files/SCERT/circulars-orders/delimitation_notification_english.pdf` | Gazette notification with EB tables | All wards | One-off | Retrieved and read (text-searched for Ward 70) | Verified | M1, M6 |
| SRC-005 | State Election Commission, NCT of Delhi | Final individual map, Ward 70 Shastri Nagar (Annexure-4, one sheet) | Direct PDF: `https://sec.delhi.gov.in/sites/default/files/SEC/universal-tab/ward_70_shastri_nagar.pdf`; listing: `https://sec.delhi.gov.in/sec/annexure-4-final-individual-maps-newly-delimited-wards-1-240-maps-0` (SRC-030). The older URL recorded in TSS-002 (`http://sec.delhi.gov.in/sites/default/files/Ward_70%20SHASTRI%20NAGAR.pdf`) was **not** retrievable then; it is superseded by the direct URL above | Map PDF (1 page, A3) | Ward 70 | One-off | **Retrieved 2026-12-11 (HTTP 200); metadata and printed footer text read. Content is access-restricted for reuse (see section 2b). The file is NOT stored in this repository** | Verified (identity and restriction notice) | M1 |
| SRC-006 | State Election Commission, NCT of Delhi | Annexure-5: Full map of 250 wards | `https://sec.delhi.gov.in/sites/default/files/SEC/circulars-orders/delhi_map.pdf` | Map PDF | All wards | One-off | Reachable only | Lead | M1 |
| SRC-007 | Municipal Corporation of Delhi | Details of zones/wards/colonies after Delimitation 2022 | `https://mcdonline.nic.in/ptrmcd/web/citizen/property/downloadPdfFile/New_colony_ward_zone_mapping` | PDF table: colony to ward to zone, before and after | All MCD colonies | Unknown | Retrieved and read | Verified | M1, M3 |
| SRC-008 | Municipal Corporation of Delhi | Zone and ward map of MCD | `https://mcdonline.nic.in/portal/downloadFile/mcd_map_full_zone_image_cd_23030712390030_230322122342342.pdf` | Map PDF | All MCD | Unknown | Retrieved 2026-12-11; text layer read (ward/zone table lists 70 SHASTRI NAGAR = City S.P.Zone); same Geospatial Delhi Limited restriction notice; not stored in repo | Verified (ward 70 to zone name link; restricted for reuse) | M1 |
| SRC-009 | Municipal Corporation of Delhi | Zones page | `https://mcdonline.nic.in/portal/zones` | List of 12 zones | MCD | Unknown | Retrieved and read | Verified | M1, M3 |
| SRC-010 | Delhi Jal Board | Revenue zones according to assembly constituencies | `https://delhijalboard.delhi.gov.in/jalboard/revenue-zones-according-assembly-constituencies` | Table of AC with map PDFs | Delhi | Unknown | Page retrieved; linked PDFs not read | Partial | M1, M3 |
| SRC-011 | Delhi Jal Board | Contact directory (ZRO offices, water-bill areas) | `https://djb.gov.in/StaticContent/ContactUs.pdf` | PDF directory | Delhi | Unknown | Retrieved and read | Verified (billing scope only) | M3 |
| SRC-012 | Municipal Corporation of Delhi | MCD portal | `https://mcdonline.nic.in` | Portal | MCD | Continuous | Reachable only | Lead | M2, M3, M5 |
| SRC-013 | Municipal Corporation of Delhi | RTI page | `https://mcdonline.nic.in/portal/rti` | Portal page | MCD | n/a | Reachable only | Lead | M6 |
| SRC-014 | Government of NCT of Delhi | Delhi RTI online | `https://rtionline.delhi.gov.in` | RTI filing portal | Delhi departments | n/a | Reachable only | Lead | M6 |
| SRC-015 | Government of India | RTI Online (central) | `https://rtionline.gov.in` | RTI filing portal | Central public authorities | n/a | Reachable only | Lead | M6 |
| SRC-016 | Government of India (DARPG) | Public grievance portal | `https://pgportal.gov.in` (reachable). `https://cpgrams.gov.in` did **not** respond | Grievance portal | Central and some state bodies | n/a | Reachable only / Not reachable | Lead | M2, M3 |
| SRC-017 | Government of India | Central Public Procurement Portal | `https://eprocure.gov.in/eprocure/app` | Tender portal | Central bodies | Continuous | Reachable only | Lead | M5 |
| SRC-018 | Government of India | India Code | `https://www.indiacode.nic.in` | Legislation repository | National and state | Continuous | Reachable only | Lead | M6 |
| SRC-019 | Government of India | Open Government Data Platform | `https://data.gov.in` | Datasets | National | Continuous | Reachable only | Lead | M5 |
| SRC-020 | Delhi Police | Website | `https://delhipolice.gov.in` | Portal | Delhi | Continuous | Reachable only | Lead | M3 |
| SRC-021 | PWD, Government of NCT of Delhi | Website | `https://pwd.delhi.gov.in` | Portal | Delhi | Continuous | Reachable only | Lead | M3, M5 |
| SRC-022 | Delhi Jal Board | Website | `https://delhijalboard.delhi.gov.in` | Portal | Delhi | Continuous | Reachable only | Lead | M3 |
| SRC-023 | Government of NCT of Delhi | Delhi government portal | `https://delhi.gov.in` | Portal | Delhi | Continuous | Reachable only | Lead | all |
| SRC-024 | Government of NCT of Delhi | Environment department | `https://environment.delhi.gov.in` | Portal | Delhi | Continuous | Reachable only | Lead | M3 |
| SRC-025 | Delhi Pollution Control Committee | Website | `https://dpcc.delhigovt.nic.in` | Portal | Delhi | n/a | Not reachable from research environment | Unresolved | M3 |
| SRC-026 | Delhi Traffic Police | Website | `https://delhitrafficpolice.gov.in` | Portal | Delhi | n/a | Not reachable; URL unconfirmed | Unresolved | M3 |
| SRC-027 | Delhi State Election Commission | Final individual maps index | `https://sec.delhi.gov.in/sec/final-individual-maps-newly-delimited-wards` | Index page | 240 wards listed | One-off | Retrieved and read | Verified | M1 |
| SRC-028 | State Election Commission, NCT of Delhi | Annexure-3 index: Detailed AC-wise EB extent and localities (Volumes 1-7) | `https://sec.delhi.gov.in/sec/detailed-ac-wise-eb-extent-and-localities-volume-1-7-0` | Index page listing one PDF per Assembly Constituency (`ac_1_0.pdf` ... `ac_70.pdf`) | 70 ACs | One-off (2022) | Retrieved 2026-12-11 (HTTP 200) | Verified | M1 |
| SRC-029 | State Election Commission, NCT of Delhi | Annexure-3, AC 19 Sadar Bazar: E.B. No. and extent | `https://sec.delhi.gov.in/sites/default/files/SEC/universal-tab/ac_19_0.pdf` | PDF, 36 pages, scanned images only (no text layer); columns: census ward, town code, EB No, EB extent, total pop, SC pop, EB locality | AC 19 | One-off (2022) | Retrieved 2026-12-11 (HTTP 200); pages 1-11 read by OCR plus visual check (see `WARD_70_EB_REGISTER.md`). File not stored in repo | Verified (primary) for pages used; machine-transcribed, pending human second review | M1 |
| SRC-030 | State Election Commission, NCT of Delhi | Annexure-4 index: final individual maps of newly delimited wards (1-240 maps) | `https://sec.delhi.gov.in/sec/annexure-4-final-individual-maps-newly-delimited-wards-1-240-maps-0` | Index page; exactly one link for Ward 70 (`ward_70_shastri_nagar.pdf`) | Wards 1-240 listed | One-off (2022) | Retrieved 2026-12-11 (HTTP 200) | Verified | M1 |

## 2a. Verification scope notes (review)

- "Verified" in this register means: the document came from an official host and the content was read within the scope stated in the row. It does not mean that a human has second-reviewed it, and it does not mean the document's claims are true beyond what it records.
- SRC-004 and SRC-002 are the same order (same origin). SRC-004 is reproduced on the SEC site; its identity with the Gazette text was not independently checked against the printed Gazette.
- SRC-007 links wards to zones by ward name; SRC-009 lists zone names only.
- SRC-011 is a billing-office directory; its footer date is unclear.

## 2b. TSS-004A retrieval record and reuse restrictions (2026-12-11)

All files were downloaded once by manual HTTP GET (no crawling, no automation) into a scratch area outside the repository. **No source PDF, map image, screenshot or derivative is committed.** Hashes allow a reviewer to confirm they are examining the same bytes.

| Source | Bytes | Pages | PDF creator / dates | SHA-256 |
| --- | --- | --- | --- | --- |
| SRC-002 `fdo_final.pdf` | 743,239 | 429 | Crystal Reports; Last-Modified 14 Nov 2022 07:45 GMT | `b129570bf11de383a6e2f014a72d5680c9610548414110e24f587b33951948d4` |
| SRC-005 `ward_70_shastri_nagar.pdf` | 1,201,448 | 1 (A3) | Esri ArcMap 10.2.2; PDF created 13 Oct 2022; Last-Modified 14 Nov 2022 07:31 GMT | `6af390d5f259b27caf909c98310e8170c139682aaf87c9e64a85d771e452951e` |
| SRC-029 `ac_19_0.pdf` | 2,552,167 | 36 | Title "Carton Generation Report"; PDF created 19 Oct 2022; Last-Modified 14 Nov 2022 07:30 GMT | `f558f8294b5cfa495b84c9ff62b9f62521d01851d70dec52d8ad24da7990718f` |
| SRC-008 MCD zone/ward map PDF | 8,297,640 | 1 (A0) | Esri ArcMap 10.2.2; created 16 Jan 2023 | `5d0c78ca47aef29fda6c00a221d3d5586bf86c38e4ad462d178dbbc3ec04c8d5` |

Listing pages (SRC-001, SRC-028, SRC-030) state only a site-wide "Last Updated: 07/12/2026"; no per-document publication date, corrigendum or "revised" marker was found on them. The Ward 70 map is the only Ward 70 link on the Annexure-4 listing, so no alternate or newer version was found there. A newer version could still exist elsewhere; this is not proven absent.

**SRC-005 map restrictions (footer text read from the PDF text layer):**

- Marked "RESTRICTED - FOR DEPARTMENTAL USE ONLY" and "NOT FOR EXPORT" (printed in English and Hindi).
- Disclaimer: reproduction in whole or part by any means is prohibited without written permission of Geospatial Delhi Limited; responsibility for data validation lies with the department concerned.
- "Government of Delhi Copyright, 2012"; "Municipal Wards Delimitation 2022"; map print date 13-10-2022.
- The same notice appears on SRC-008 (MCD zone/ward map; copyright "2012-19", reference GSDL/MCD/16.01.2023/01).
- The PDF contains embedded georeferencing metadata structures. They were **not** extracted or used.

**Permitted-use status: not granted.** A publicly reachable URL does not grant republication rights. Until written permission and permitted-use terms exist, the project must not commit the map or screenshots, republish or redistribute it, or digitise or trace the boundary into GeoJSON, GeoPackage, PostGIS or any other derivative. Reading the map to confirm that it exists and to read its printed text is the only use made in TSS-004A.

**Search for reusable boundary data (official sources only):** the SEC listings, the MCD zone map, `data.gov.in` and the Survey of India administrative-boundary portal (state/district/sub-district level only) were checked. No official source was found that publishes a machine-readable Ward 70 boundary with an explicit reuse licence. Third-party copies (community GitHub, Kaggle and ArcGIS-user datasets of Delhi wards) appeared in web search; they were **not** downloaded or adopted: their provenance, delimitation vintage (pre- or post-2022) and the right to redistribute the underlying official geometry are unverified. This absence is a research gap (GAP-001), not proof that no such data exists.

## 3. Datasets actually retrieved

| Dataset | Source | What was extracted | Stored in repo? |
| --- | --- | --- | --- |
| Ward 70 locality rows | SRC-002 / SRC-004 | 19 rows, populations | Transcribed into `GEOGRAPHY_AND_JURISDICTION.md` and, with full EB lists, `docs/research-data/ward-70/ward70_locality_rows.csv` (original files **not** committed) |
| Ward 70 EB cross-reference | SRC-002 and SRC-029 | 146 Annexure-3 EB rows (extent text, populations) matched to the 19 rows | `docs/research-data/ward-70/ward70_eb_crossref.csv`; method and results in `WARD_70_EB_REGISTER.md` (source PDFs **not** committed) |
| Ward 70 map footer text | SRC-005 | restriction notice, print date | Summarised in section 2b only; no map content stored |
| Ward 70 colony list | SRC-007 | 17 colonies | Transcribed into the same file |
| DJB ZRO entries | SRC-011 | Pratap Nagar ZRO entry | Summarised in `DEPARTMENT_DIRECTORY.md` |

Original PDFs were not saved into the repository. Before any are, the provenance rules in `DATA_GOVERNANCE.md` apply (hash, retrieval date, licence). Retrieval hashes for these PDFs were not recorded (gap; Q-016).

## 4. Sources deliberately not used

Commercial directories, election-results aggregators, population aggregators and map aggregators appeared in search results. They are not official, may be wrong, and were not used as evidence.

## 5. Not yet identified

Budget documents, MCD tender and expenditure data, MCD complaint portal terms, Delhi Police station jurisdiction lists, DERC licence-area information, school and health facility registers, MCD ward committee records. Each is a research task, not an existing dataset in this project.
