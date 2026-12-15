# Government Source Register

> **Status:** Research register (TSS-002). A source being **identified** is different from a dataset being **retrieved**. Each row says which. No dataset has been ingested, no site was crawled, and no restricted site was scraped. Pages and PDFs were fetched individually and read.

**Last checked:** SRC-001 to SRC-030 on 2026-12-11; SRC-031 to SRC-047 on 2026-12-13; SRC-048 to SRC-050 and the re-queries of SRC-041 and SRC-044 on 2026-12-15.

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
| SRC-010 | Delhi Jal Board | Revenue zones according to assembly constituencies | `https://delhijalboard.delhi.gov.in/jalboard/revenue-zones-according-assembly-constituencies` | Table of AC with map PDFs | Delhi | Unknown | Page retrieved; two AC 19 PDFs read in TSS-004B (SRC-033, SRC-034): election-office products, not DJB jurisdiction | Partial | M1, M3 |
| SRC-011 | Delhi Jal Board | Contact directory (ZRO offices, water-bill areas) | `https://djb.gov.in/StaticContent/ContactUs.pdf` | PDF directory | Delhi | Unknown | Retrieved and read | Verified (billing scope only) | M3 |
| SRC-012 | Municipal Corporation of Delhi | MCD portal | `https://mcdonline.nic.in` | Portal | MCD | Continuous | Reachable only | Lead | M2, M3, M5 |
| SRC-013 | Municipal Corporation of Delhi | RTI page | `https://mcdonline.nic.in/portal/rti` | Portal page | MCD | n/a | Reachable only | Lead | M6 |
| SRC-014 | Government of NCT of Delhi | Delhi RTI online | `https://rtionline.delhi.gov.in` | RTI filing portal | Delhi departments | n/a | Reachable only | Lead | M6 |
| SRC-015 | Government of India | RTI Online (central) | `https://rtionline.gov.in` | RTI filing portal | Central public authorities | n/a | Reachable only | Lead | M6 |
| SRC-016 | Government of India (DARPG) | Public grievance portal | `https://pgportal.gov.in` (reachable). `https://cpgrams.gov.in` did **not** respond | Grievance portal | Central and some state bodies | n/a | Reachable only / Not reachable | Lead | M2, M3 |
| SRC-017 | Government of India | Central Public Procurement Portal | `https://eprocure.gov.in/eprocure/app` | Tender portal | Central bodies | Continuous | Reachable only | Lead | M5 |
| SRC-018 | Government of India | India Code | `https://www.indiacode.nic.in` | Legislation repository | National and state | Continuous | Reachable only; **TSS-004B: principal DMC Act pages returned HTTP 403, access control not bypassed. TSS-004C (2026-12-15): the same URLs now return HTTP 200 but only a JavaScript application shell with no statute text; no hidden or internal API was probed; text not retrieved** | Lead | M6 |
| SRC-019 | Government of India | Open Government Data Platform | `https://data.gov.in` | Datasets | National | Continuous | Reachable only | Lead | M5 |
| SRC-020 | Delhi Police | Website | `https://delhipolice.gov.in` | Portal | Delhi | Continuous | Reachable only | Lead | M3 |
| SRC-021 | PWD, Government of NCT of Delhi | Website | `https://pwd.delhi.gov.in` | Portal | Delhi | Continuous | Reachable only | Lead | M3, M5 |
| SRC-022 | Delhi Jal Board | Website | `https://delhijalboard.delhi.gov.in` | Portal | Delhi | Continuous | Reachable only | Lead | M3 |
| SRC-023 | Government of NCT of Delhi | Delhi government portal | `https://delhi.gov.in` | Portal | Delhi | Continuous | Reachable only | Lead | all |
| SRC-024 | Government of NCT of Delhi | Environment department | `https://environment.delhi.gov.in` | Portal | Delhi | Continuous | Reachable only | Lead | M3 |
| SRC-025 | Delhi Pollution Control Committee | Website | `https://dpcc.delhigovt.nic.in` | Portal | Delhi | n/a | Not reachable from research environment | Unresolved | M3 |
| SRC-026 | Delhi Traffic Police | Website | `https://delhitrafficpolice.gov.in` | Portal | Delhi | n/a | Not reachable; URL unconfirmed. TSS-004B: the Delhi Police home page links a Traffic Unit site at `https://traffic.delhipolice.gov.in/` (reachable, HTTP 200; content not read) | Unresolved | M3 |
| SRC-027 | Delhi State Election Commission | Final individual maps index | `https://sec.delhi.gov.in/sec/final-individual-maps-newly-delimited-wards` | Index page | 240 wards listed | One-off | Retrieved and read | Verified | M1 |
| SRC-028 | State Election Commission, NCT of Delhi | Annexure-3 index: Detailed AC-wise EB extent and localities (Volumes 1-7) | `https://sec.delhi.gov.in/sec/detailed-ac-wise-eb-extent-and-localities-volume-1-7-0` | Index page listing one PDF per Assembly Constituency (`ac_1_0.pdf` ... `ac_70.pdf`) | 70 ACs | One-off (2022) | Retrieved 2026-12-11 (HTTP 200) | Verified | M1 |
| SRC-029 | State Election Commission, NCT of Delhi | Annexure-3, AC 19 Sadar Bazar: E.B. No. and extent | `https://sec.delhi.gov.in/sites/default/files/SEC/universal-tab/ac_19_0.pdf` | PDF, 36 pages, scanned images only (no text layer); columns: census ward, town code, EB No, EB extent, total pop, SC pop, EB locality | AC 19 | One-off (2022) | Retrieved 2026-12-11 (HTTP 200); pages 1-11 read by OCR plus visual check (see `WARD_70_EB_REGISTER.md`). File not stored in repo | Verified (primary) for pages used; machine-transcribed, pending human second review | M1 |
| SRC-030 | State Election Commission, NCT of Delhi | Annexure-4 index: final individual maps of newly delimited wards (1-240 maps) | `https://sec.delhi.gov.in/sec/annexure-4-final-individual-maps-newly-delimited-wards-1-240-maps-0` | Index page; exactly one link for Ward 70 (`ward_70_shastri_nagar.pdf`) | Wards 1-240 listed | One-off (2022) | Retrieved 2026-12-11 (HTTP 200) | Verified | M1 |
| SRC-031 | Delhi Jal Board | Delhi Jal Board Act, 1998 (scanned PDF) | `https://delhijalboard.delhi.gov.in/sites/default/files/Jalboard/generic_multiple_files/djb_act_1998.pdf` | Statute (50 pages, scanned images) | NCT of Delhi | One-off | Retrieved 2026-12-13; Chapter III, s.9(1)-(2) (PDF p.11) read by OCR plus visual check | Verified (primary; mandate only) | M3 |
| SRC-032 | Delhi Jal Board | Engineering Department telephone directory page | `https://delhijalboard.delhi.gov.in/jalboard/engineering-department` | HTML table of SE/EE designations with assembly-constituency assignments | Delhi | Unknown | Retrieved 2026-12-13; read (EE (Civil) rows for AC-19 located). Footer "Last Updated: 11/12/2026" | Partial (AC-level only; function scope not stated) | M3 |
| SRC-033 | Delhi Jal Board (hosting); content is a Chief Electoral Officer map | `19_SADAR+BAZAR+Model+(1).pdf` linked from SRC-010 | `https://delhijalboard.delhi.gov.in/jalboard/revenue-zones-according-assembly-constituencies` (linked file) | Map PDF, 1 page A0 | AC 19 | One-off (Last-Modified 8 Jan 2019) | Retrieved 2026-12-13; viewed at low resolution; not stored | Verified as an election-office constituency map; **not** DJB jurisdiction | M1 |
| SRC-034 | Delhi Jal Board (hosting); content is Election Commission of India roll data | `19_C-II+Sadar+Bazar.pdf` linked from SRC-010 | As SRC-033 (linked file) | PDF, 26 pages, AC/locality list | AC 19 | One-off (PDF 2011) | Retrieved 2026-12-13; read; not stored | Verified as electoral-roll locality list; **not** DJB jurisdiction | M1 |
| SRC-035 | Delhi Electricity Regulatory Commission | Licences issued to utilities | `https://www.derc.gov.in/license-issued-to-utilities` | HTML list of licensees with licence PDFs | Delhi | Unknown | Retrieved 2026-12-13; read | Verified (licensee list) | M3 |
| SRC-036 | Delhi Electricity Regulatory Commission | Distribution licence, North Delhi Power Limited (predecessor of Tata Power Delhi Distribution Limited) | `https://www.derc.gov.in/sites/default/files/NDPL.pdf` | Licence, 69 pages, scanned | North Delhi licence area | Licence terms refer to 2004 | Retrieved 2026-12-13; Schedule I "Area of Supply" (PDF p.67) read by OCR plus visual check | Verified (primary; zone codes only, no locality names) | M3 |
| SRC-037 | Delhi Electricity Regulatory Commission | Distribution licence, BSES Yamuna Power Limited | `https://www.derc.gov.in/sites/default/files/BYPL.pdf` | Licence, 71 pages, scanned | East/Central licence area | Licence terms refer to 2004 | Retrieved 2026-12-13; Schedule I (PDF p.69) read by visual check | Verified (primary; zone codes only, no locality names) | M3 |
| SRC-038 | Delhi Electricity Regulatory Commission | Distribution licence, BSES Rajdhani Power Limited | `https://www.derc.gov.in/sites/default/files/BRPL_7.pdf` | Licence PDF | South/West licence area | Unknown | **Retrieval incomplete**: server returned a truncated, corrupt file on two attempts. **Not read** | Unresolved | M3 |
| SRC-039 | Government of India (Delhi Municipal Corporation (Amendment) Act, 2022, Act No. 10 of 2022), via SEC | DMC (Amendment) Act, 2022 | `https://sec.delhi.gov.in/sites/default/files/2023-10/amendment_in_dmc_act_1957.pdf` | Act amending the DMC Act (4 pages, text) | MCD | One-off (18 Apr 2022) | Retrieved 2026-12-13; read | Verified (primary; does not reproduce the s.42 functions list) | M6 |
| SRC-040 | Ministry of Home Affairs (notifications S.O. 2303(E) and 2304(E)), via SEC | Notification bringing the 2022 Amendment into force | `https://sec.delhi.gov.in/sites/default/files/2023-10/enforcement_of_dmc_amendment_act.pdf` | Gazette notification (2 pages, text) | MCD | One-off (18 May 2022) | Retrieved 2026-12-13; read. Appoints 22 May 2022 as the date of the single corporation | Verified (primary) | M6 |
| SRC-041 | PWD, Government of NCT of Delhi | Maintenance inventory: roads with PWD | `https://pwddelhi.gov.in/maintenance-inventory/roads-with-pwd` | Interactive table (JavaScript) filtered by zone/circle/division; menu also lists drains, flyovers, maps | PWD roads | Unknown | Page retrieved 2026-12-13; **queried 2026-12-15 (TSS-004C)** through its data feed (SRC-050) | Verified as published inventory; matches to Ward 70 by name/landmark only | M3, M5 |
| SRC-042 | PWD, Government of NCT of Delhi | PWD telephone directory / office locations page | `https://pwddelhi.gov.in/Home/OfficeLocation` | Interactive zone/circle/division directory | PWD | Unknown | Page retrieved 2026-12-13; no directory data in the static page | Lead | M3 |
| SRC-043 | Delhi Police | Know Your Police Station page | `https://delhipolice.gov.in/kyps` | Interactive district-selection form | Delhi | Unknown | Page retrieved 2026-12-13; read; **form not driven** | Lead (Ward 70 station not established) | M3 |
| SRC-044 | Municipal Corporation of Delhi | List of Notified Roads portal | `https://info.mcd.gov.in/road` | Interactive form (road type: MLU/Commercial/PSS); results table columns S.No, Road Status, Road name, Row, Stretch | MCD | Unknown | Page retrieved 2026-12-13; **queried 2026-12-15 (TSS-004C)** by submitting each of the three road types, as the page does; 2,244 rows | Verified as published list; what the list covers is not stated; Ward 70 matches by name only | M3, M5 |
| SRC-045 | Delhi Development Authority | DDA website | `https://dda.gov.in` | Portal; pages on land management, adopt a park | Delhi | Continuous | Retrieved 2026-12-13; home page read; no Ward 70 asset data | Lead | M3 |
| SRC-046 | Delhi Electricity Regulatory Commission | Transmission licence, Delhi Transco Limited | `https://www.derc.gov.in/sites/default/files/DTL_License.pdf` | Licence, 51 pages, text | Delhi (transmission) | Unknown | Retrieved 2026-12-13; identified as transmission only, not read for Ward 70 | Partial (not relevant to local distribution) | M3 |
| SRC-047 | Delhi Urban Shelter Improvement Board | DUSIB website | `https://dusib.delhi.gov.in` | Portal | Delhi | n/a | Not reachable from the research environment (2026-12-13) | Unresolved | M3 |
| SRC-048 | PWD, Government of NCT of Delhi | PWD drain dataset behind the "Drains at Map" page (GeoJSON file) | `https://pwddelhi.gov.in/assets/data/pwd-drain.geojson` | Line features with attributes: id, type, material, block, width, length, road (3,558 features; geometry present but **not extracted, not stored, not digitised**) | Blocks labelled Najafgarh (2,384), Alipur (976), Kanjhawala (198) | Unknown (file Last-Modified 11 Dec 2026) | Retrieved 2026-12-15; attribute fields read only | Verified (attributes); responsibility not stated | M3 |
| SRC-049 | PWD, Government of NCT of Delhi | PWD Drain Map page | `https://pwddelhi.gov.in/pwd-drain-map` | Interactive map and table page; block filter lists only Alipur, Kanjhawala and Najafgarh blocks | PWD drains | Unknown | Retrieved 2026-12-15; read | Verified (page); coverage of Ward 70 not established | M3 |
| SRC-050 | PWD, Government of NCT of Delhi | Roads-with-PWD data feed used by SRC-041 (`/api/maintenance/roads/search` and `/api/maintenance/roads/<id>`) | `https://pwddelhi.gov.in/maintenance-inventory/roads-with-pwd` (page that calls the feed) | JSON: 1,326 road records (asset code, name, start, end, via, length, lanes, right of way, status, zone/circle/division/subdivision); detail records add fields such as road_taken_by_pwd_year, constructed_by, handed_over_to | PWD roads | Unknown (records created 2026-02-23) | Retrieved 2026-12-15 through the same calls the public page makes (14 paged requests plus 14 detail requests; `robots.txt` allows all; no authentication) | Verified (inventory content); responsibility beyond "listed as PWD road" not stated | M3, M5 |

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

## 2c. TSS-004B retrieval record (2026-12-13)

Single-page plain HTTP GETs only; no crawling, proxies, paid services or access-control bypass. Files are held in a scratch area outside the repository; **none is committed**. Hashes let a reviewer confirm they are reading the same bytes.

| Source | Bytes | Pages | Dates | SHA-256 |
| --- | --- | --- | --- | --- |
| SRC-031 DJB Act | 5,627,324 | 50 (scanned) | Last-Modified 3 Apr 2025 | `4761afb12ea28dff7dd3f14c6fe207057ed29645bcf83fdfde0d3e4d9632cbd6` |
| SRC-032 DJB engineering page | 102,476 | HTML | Footer 11/12/2026 | `393044e3c17028360e952159a0ed811aad5c1b46dbbb958f101f2b247847a071` |
| SRC-033 AC 19 map | 1,676,223 | 1 | Last-Modified 8 Jan 2019 | `c5314b5a8940e1b3dacb8ce919bc2d7e4dd5b07a8c0d44f37e21de5fcdd47ec9` |
| SRC-034 AC 19 locality list | 79,413 | 26 | Last-Modified 8 Jan 2019 | `a5adaaa55927f2e5998a465b0bec4c52f2012da163e506c95836ecd7c8e0cc9e` |
| SRC-035 DERC licences page | 40,309 | HTML | n/a | `2cc3755dd045af486de7d78e581b5b18630f7aafe6fa0aa0cb71b592b5e1da50` |
| SRC-036 NDPL licence | 8,751,916 | 69 (scanned) | Last-Modified 21 Nov 2019 | `461d6b1587372177a0d86f18abde87f76c14da99c0109a7b1e058ccad0eccd3e` |
| SRC-037 BYPL licence | 4,187,798 | 71 (scanned) | Last-Modified 21 Nov 2019 | `5b230d86e6bfb5ceb86e83c325245033503b65b19496b33e8c864b05b95c6cb7` |
| SRC-046 DTL licence | 233,151 | 51 | n/a | `feff60dc8189945414b4ed5cfb258e947d79147a16ade65fc736dc7157b8abca` |
| SRC-039 DMC (Amendment) Act 2022 | 310,142 | 4 | 18 Apr 2022 | `d725b319159c499867b6278001a99c53254485fabd5b162fd2e57fcd2216416f` |
| SRC-040 MHA notification | 1,208,267 | 2 | 18 May 2022 | `e9df4802fa822dd18ab21cc06e6d95af73be4d66796ff7b178e6714eaa6786f6` |
| SRC-009 MCD zones page (re-read) | 943,083 | HTML | n/a | `891478c07dc424fa1c8887d2e684143bbeac9798be3ccaafac450b771b697f2f` |
| SRC-041 PWD roads-with-PWD page | 106,523 | HTML | n/a | `dc8d523f0e9ec49f089803c85dec6ecfee9cab5dd3e7bef01f0ed3831653a70b` |
| SRC-043 Delhi Police KYPS page | n/a | HTML | n/a | `aab85503ccec696fe37b32eaace6b1518a1eb0cbe260aa6a2a754a4060036d75` |
| SRC-044 MCD notified-roads page | 7,173 | HTML | n/a | `93361e644b53ede2ded06de5e765283091c0c80ea8824d67f7da5d1787e1cb48` |

Notes:

- SRC-038 (BRPL licence): two attempts returned truncated, corrupt files (about 2.5 MB, then 32 KB). Not read; no content is claimed. The first NDPL download was also truncated and was re-fetched in full before use.
- SRC-031, SRC-036 and SRC-037 are scanned images without a text layer. They were read by OCR and by viewing the relevant page images. Quoted section content should be human-checked against the PDF.
- The MCD zones page links a complaint facility whose URL carries an access key. The key is deliberately not recorded here.
- Officer names, phone numbers and e-mail addresses appear in SRC-032. They are deliberately not recorded in this repository.

## 2d. TSS-004C retrieval record (2026-12-15)

Plain HTTP requests, one at a time, with the same calls the public pages make. No authentication, no CAPTCHA, no proxies, no paid tools. Files stay in a scratch area; **only the derived CSV `docs/research-data/ward-70/ward70_road_evidence.csv` is committed** (PWD road rows cite SRC-041 and SRC-050; MCD rows SRC-044; drain rows SRC-048 and SRC-049; `eb_reference` is blank and `ward70_locality_row_sno` holds locality row serials only). The drain GeoJSON geometry was neither stored nor extracted.

| Query | Result | SHA-256 of response body |
| --- | --- | --- |
| SRC-044 form POST `road_type=MLU` | 775 rows; columns S.No, Road Status, Road name, Row, Stretch | `7dd7e91dc30b64828aa7922aa12478016305d8e4f51ef1ebae2b63c6887d6dfd` |
| SRC-044 form POST `road_type=Commercial` | 924 rows | `0dfe8c41375f081bf4f2236d03b2047dae9829274e2d4dbcde34cc44f9a7270e` |
| SRC-044 form POST `road_type=PSS` | 545 rows | `80509751f19718c065fc7ff6ba627dc72929756b029612156110f4dd30bfa702` |
| SRC-050 roads feed, 14 pages of 100, no filter | 1,326 road records, all status "active" (merged JSON file) | `f6dfc614b9860ce8381ebbc0bb0a2daee504fe261a8476df84c1169a6fe01a37` |
| SRC-050 detail feed for 14 candidate road ids | detail fields (merged JSON file) | `c2b0f6dceeee47bd542e0220387e94127348a899d1b90edad62aa2b0f0aa7ce9` |
| SRC-048 `pwd-drain.geojson` | 3,558 features, 2,007,245 bytes | `129f87af79b0d47c75052b04be9d4c4157c33e6b398e3ec47977c94832fc1f68` |
| SRC-049 PWD drain map page | 157,825 bytes | `1f7c97b83f702d0d52d4b767f52a67a385a2086313dd90b07e071405965771d3` |

Notes:

- The MCD portal does not define "MLU", "Commercial" or "PSS", does not define "Row" (no unit printed), and carries no ward, zone or date field.
- The PWD inventory page says the listed roads are those maintained by PWD, with the division in charge. Per-record "created" dates are 2026-02-23. Fields `constructed_by` and `handed_over_to` are empty on every record examined; `road_taken_by_pwd_year` is printed as 0, 2012 or 2013.
- India Code was re-tried once (TSS-004C): HTTP 200, JavaScript shell only. A search-engine request received a challenge response (HTTP 202) and was not pursued. No Act text was obtained.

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

Budget documents, MCD tender and expenditure data, MCD complaint portal terms, Delhi Police station jurisdiction for Ward 70 localities, DERC licence-area-to-locality mapping, the principal DMC Act text, school and health facility registers, MCD ward committee records. Each is a research task, not an existing dataset in this project.
