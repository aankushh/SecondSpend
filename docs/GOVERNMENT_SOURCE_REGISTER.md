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
| SRC-005 | State Election Commission, NCT of Delhi | Final individual map, Ward 70 Shastri Nagar | `http://sec.delhi.gov.in/sites/default/files/Ward_70%20SHASTRI%20NAGAR.pdf` (as linked at `https://sec.delhi.gov.in/sec/final-individual-maps-newly-delimited-wards`) | Map PDF | Ward 70 | One-off | **Listed, not retrievable** (https: HTTP 404; http: no response) | Lead | M1 |
| SRC-006 | State Election Commission, NCT of Delhi | Annexure-5: Full map of 250 wards | `https://sec.delhi.gov.in/sites/default/files/SEC/circulars-orders/delhi_map.pdf` | Map PDF | All wards | One-off | Reachable only | Lead | M1 |
| SRC-007 | Municipal Corporation of Delhi | Details of zones/wards/colonies after Delimitation 2022 | `https://mcdonline.nic.in/ptrmcd/web/citizen/property/downloadPdfFile/New_colony_ward_zone_mapping` | PDF table: colony to ward to zone, before and after | All MCD colonies | Unknown | Retrieved and read | Verified | M1, M3 |
| SRC-008 | Municipal Corporation of Delhi | Zone and ward map of MCD | `https://mcdonline.nic.in/portal/downloadFile/mcd_map_full_zone_image_cd_23030712390030_230322122342342.pdf` | Map PDF | All MCD | Unknown | Excerpt only | Partial | M1 |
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

## 2a. Verification scope notes (review)

- "Verified" in this register means: the document came from an official host and the content was read within the scope stated in the row. It does not mean that a human has second-reviewed it, and it does not mean the document's claims are true beyond what it records.
- SRC-004 and SRC-002 are the same order (same origin). SRC-004 is reproduced on the SEC site; its identity with the Gazette text was not independently checked against the printed Gazette.
- SRC-007 links wards to zones by ward name; SRC-009 lists zone names only.
- SRC-011 is a billing-office directory; its footer date is unclear.

## 3. Datasets actually retrieved

| Dataset | Source | What was extracted | Stored in repo? |
| --- | --- | --- | --- |
| Ward 70 locality rows | SRC-002 / SRC-004 | 19 rows, populations | Transcribed into `GEOGRAPHY_AND_JURISDICTION.md` (original files **not** committed) |
| Ward 70 colony list | SRC-007 | 17 colonies | Transcribed into the same file |
| DJB ZRO entries | SRC-011 | Pratap Nagar ZRO entry | Summarised in `DEPARTMENT_DIRECTORY.md` |

Original PDFs were not saved into the repository. Before any are, the provenance rules in `DATA_GOVERNANCE.md` apply (hash, retrieval date, licence). Retrieval hashes for these PDFs were not recorded (gap; Q-016).

## 4. Sources deliberately not used

Commercial directories, election-results aggregators, population aggregators and map aggregators appeared in search results. They are not official, may be wrong, and were not used as evidence.

## 5. Not yet identified

Budget documents, MCD tender and expenditure data, MCD complaint portal terms, Delhi Police station jurisdiction lists, DERC licence-area information, school and health facility registers, MCD ward committee records. Each is a research task, not an existing dataset in this project.
