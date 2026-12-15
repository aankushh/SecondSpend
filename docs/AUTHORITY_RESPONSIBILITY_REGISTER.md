# Authority and Service Responsibility Register (Ward 70)

> **Status:** Research register (TSS-004B). **No Ward 70 asset-level responsibility is established by this register.** Every record below has routing eligibility `no`. Findings are research findings from official documents that were retrieved and read by an automated research assistant; **none has been independently reviewed by a human** and none is labelled human-verified. Nothing here may drive complaint routing (Q-015 remains open).

**Research dates:** 2026-12-11 to 2026-12-13. Source IDs refer to `GOVERNMENT_SOURCE_REGISTER.md` (SRC-031 onward were added in TSS-004B; see its section 2c).

## 1. How to read this register

Three claims are kept apart and **must never substitute for one another**:

| Layer | Question | Typical evidence | What it does not prove |
| --- | --- | --- | --- |
| **Mandate** | What is the body legally empowered or required to do in Delhi? | Statute, rule, notification | That it runs any particular asset in Ward 70 |
| **Area jurisdiction** | Which zone, division, subdivision or locality does a body's office cover? | Office jurisdiction order, notified area, licence area schedule | Which asset (road, drain, pole) the body owns or maintains inside that area |
| **Asset responsibility** | Who owns, operates or maintains this specific asset or location? | Asset register, handing-over record, notified-road list, work order | Anything about neighbouring assets |

Rules applied (from the task and `DEPARTMENT_DIRECTORY.md` section 3):

1. A general mandate is never read as ownership of an asset.
2. A city-wide portal is never read as local jurisdiction.
3. A billing office is never read as operational responsibility (DJB ZRO 14).
4. An authority is not assigned because its name appears next to an issue category.
5. Where authorities compete or the position is unclear, all are recorded and none is chosen.
6. Conflicts and outdated documents are preserved, not resolved by guesswork.

### Evidence status vocabulary

| Status | Meaning |
| --- | --- |
| `official_mandate_only` | A primary legal source for the body's function was read; no area or asset evidence |
| `area_jurisdiction_verified` | A primary source ties the body's office or licence to an area that demonstrably includes Ward 70 |
| `asset_owner_verified` | A primary record ties a named Ward 70 asset or location to the body |
| `partial` | Some layer is evidenced, with the gap stated in the record |
| `unresolved` | No usable primary evidence read for the layer |
| `conflicting` | Sources disagree |
| `expired_or_outdated` | The source is dated or superseded in a way that affects use |

**Result of this research:** no record reaches `area_jurisdiction_verified` or `asset_owner_verified` for Ward 70. This is stated plainly: the milestone establishes **mandate evidence and leads**, not routable responsibility.

### Evidence provenance tags

`Official assertion` (a primary document says it), `Research inference` (reasoned from documents; not asserted by any authority), `Unresolved`, `Human-verified` (no record carries this tag; no independent human review has occurred).

## 2. Ward 70 context

Ward 70 (Shastri Nagar) lies in AC 19 Sadar Bazar and in the MCD City S.P. Zone **by ward-name mapping only** (SRC-007, SRC-008; see `GEOGRAPHY_AND_JURISDICTION.md`). The zone association is not proof of who owns any asset. Ward 70 is much smaller than AC 19; AC-level evidence below therefore does not show coverage of Ward 70 specifically.

## 3. Records

Common fields for every record: **Routing eligibility: `no`**. **Human-verified: none.** Effective date means the date shown on the source document; "not stated" means none was found.

### AR-001: Roads and footpaths

| Field | Content |
| --- | --- |
| Issue category | Roads and footpaths |
| Candidate authorities | MCD (parent: local government under the DMC Act); Delhi PWD (Government of NCT of Delhi); other land owners (DDA, railways) not evidenced |
| Mandate | MCD: the single Municipal Corporation of Delhi was constituted from 22 May 2022 (SRC-039, SRC-040). The **principal DMC Act functions list was not retrieved** (India Code returned HTTP 403, SRC-018), so MCD's statutory road function is **unverified in this project**. PWD: no statute read. Status: `unresolved` |
| Area jurisdiction | MCD City S.P. Zone by ward name only (SRC-007/008). PWD zone/circle/division for Ward 70: PWD directory is a JavaScript page that returned no data (SRC-042). `unresolved` |
| Asset-level | Two lead sources exist: the PWD "roads maintained by PWD" inventory, an interactive table by zone/circle/division (SRC-041), and the MCD "List of Notified Roads" portal (SRC-044). **Neither was queried for Ward 70 roads** (doing so would need the interactive forms or an internal API; not done). No road in Ward 70 is attributed to any body |
| Applicable locality/zone/division | Not established |
| Evidence status | `unresolved` |
| Effective date | Not stated |
| Grievance mechanism | MCD zones page links a complaint facility on a third-party host (SRC-009; link and key not recorded). Mechanism existence only; not an assignment |
| Remaining uncertainty | Whether each Ward 70 road is MCD, PWD or other. Needs a human to query SRC-041 and SRC-044 for Ward 70 road names (GAP-004) |
| Provenance | Unresolved |

### AR-002: Stormwater drainage

| Field | Content |
| --- | --- |
| Issue category | Stormwater drains |
| Candidate authorities | MCD; PWD; DJB (conditional); others |
| Mandate | DJB Act 1998 s.9(1) (SRC-031, PDF p.11; the section opens "the Board may perform the following functions"). Official assertion, two separate parts. **(i) s.9(1)(d), conditional takeover:** if so directed by the Government or the Central Government, the Board may take over and carry out functions relating to the management and regulation of sewerage and ground water or the drains of any area, hitherto carried out by the Government, the Delhi Development Authority or any other agency. **(ii) Proviso to s.9(1)(d), separate:** the Board shall, as far as may be, take over the management of all drains fed wholly or in part by drains under the Board's management. Neither part is read as making DJB responsible for any particular Ward 70 drain: no Ward 70 drain-network evidence, no government direction and no list of DJB-managed drains has been found, so whether any Ward 70 drain is fed by a DJB-managed drain is unknown. MCD and PWD drain mandates: not read |
| Area jurisdiction | None evidenced |
| Asset-level | PWD site menus list "Drains at Map" and "PWD Road/Drain Map" (SRC-041 menu); not opened. No drain is attributed |
| Applicable locality/zone/division | Not established |
| Evidence status | `partial` (DJB statutory text read: conditional takeover power and the "fed by Board drains" proviso; responsible body for Ward 70 drains unresolved) |
| Effective date | DJB Act 1998; file Last-Modified 3 Apr 2025 (the date of the web file, not of the law) |
| Grievance mechanism | Not verified |
| Remaining uncertainty | Competing authorities MCD, PWD, DJB all remain. Any government direction under s.9(1)(d) not located; the Board's drain network (needed to apply the proviso) not located (GAP-005) |
| Provenance | Official assertion (conditional mandate); remainder unresolved |

### AR-003: Water supply

| Field | Content |
| --- | --- |
| Issue category | Water supply (treatment, distribution, mains) |
| Candidate authority | Delhi Jal Board (parent: Government of NCT of Delhi) |
| Mandate | DJB Act 1998 s.9(1)(a): to treat, supply and distribute water for household and other consumption, (through pipes or other means) to those parts of Delhi where there are houses. The proviso says the clause shall not be construed to require the Board (1) to do anything which is not, in the Board's opinion, practicable at a reasonable cost, or (2) to supply any premises constructed in contravention of any law, or (3) to supply premises in which adequate arrangement for internal water supply, including internal storage, as may be required by the Board, does not exist. s.9(1)(b)-(c) ground water and conservation; s.9(2) entrusting tasks (SRC-031, PDF p.11). Official assertion. Read from a scanned copy by OCR with visual check. This is mandate only: it does not say that any Ward 70 premises is or is not supplied, or by which office |
| Area jurisdiction | (a) **Billing**: ZRO 14 Pratap Nagar lists "Shastri Nagar" among localities **for water-bill issues only** (SRC-011). (b) **Operational**: the DJB engineering telephone directory lists an Executive Engineer (Civil) division "13" under Superintending Engineer (Circle)-5 against "AC-22 Balimaran, AC-19 Sadar Bazar" (SRC-032). It names constituencies only; it does not say whether the division handles water, sewers or both, and AC 19 is larger than Ward 70. Research inference: a Ward 70 water complaint *might* fall under that division. Not established |
| Asset-level | None. No main, pump or line is attributed |
| Applicable locality/zone/division | AC 19 Sadar Bazar (SE Circle-5, EE (Civil) 13), function scope unstated; billing ZRO 14 (billing only) |
| Evidence status | `partial` |
| Effective date | Directory page footer "Last Updated: 11/12/2026" (a site-wide timestamp); Act 1998 |
| Grievance mechanism | Customer care "1916" (SRC-011); DJB site links a citizen-login complaint system (SRC-022). Mechanism existence only |
| Remaining uncertainty | Billing zone and operational division are different things and must never be merged (GAP-006). DJB "revenue zone" PDFs (SRC-033, SRC-034) were read: they are election-office products (a CEO constituency map and an electoral-roll locality list, 2008-2011), **not** DJB operational jurisdiction, and are possibly outdated |
| Provenance | Official assertion (mandate; directory listing); Research inference (possible division) |

### AR-004: Sewerage

| Field | Content |
| --- | --- |
| Issue category | Sewer lines, sewage collection and treatment |
| Candidate authorities | DJB; MCD (for any sewers it retains); others |
| Mandate | DJB Act s.9(1)(e): to collect, treat and dispose of sewage from any part of Delhi and carry out works connected with sewerage, sewage treatment and sewage disposal, including the planning, design, construction, operation and maintenance of works relating thereto. Proviso: unless otherwise directed by the Central Government, the Board collects sewage only in bulk from areas within the jurisdiction of the New Delhi Municipal Council (NDMC), the Delhi Cantonment Board and the Military Engineering Services (SRC-031, PDF p.11). Official assertion. This is mandate only, and nothing in it attributes any Ward 70 sewer to DJB. MCD's own sewerage role: principal Act not retrieved |
| Area jurisdiction | Same AC-level directory listing as AR-003 (EE (Civil) 13, SE Circle-5), function scope unstated; billing ZRO 14 is not operational |
| Asset-level | None |
| Applicable locality/zone/division | AC 19 (see AR-003) |
| Evidence status | `partial` |
| Effective date | As AR-003 |
| Grievance mechanism | "1916" option for water/sewer (SRC-011) |
| Remaining uncertainty | Which body operates the sewer in a given Ward 70 lane; whether any sewers remain with MCD (GAP-006) |
| Provenance | Official assertion (mandate); Research inference (possible division) |

### AR-005: Garbage collection and sanitation

| Field | Content |
| --- | --- |
| Issue category | Solid waste collection, street sweeping, sanitation |
| Candidate authorities | MCD (parent); contractors or operators (not identified) |
| Mandate | Principal DMC Act functions not retrieved. Not evidenced |
| Area jurisdiction | MCD City S.P. Zone by ward name only. No sanitation circle, ward office or operator contract found |
| Asset-level | None; no operator identified |
| Evidence status | `unresolved` |
| Remaining uncertainty | Statutory text; ward office; who runs collection in Ward 70 (GAP-009, GAP-013) |
| Provenance | Unresolved |

### AR-006: Streetlights

| Field | Content |
| --- | --- |
| Issue category | Streetlight poles and lamps |
| Candidate authorities | MCD; PWD; the electricity distribution licensee (supply only); asset owners (not identified) |
| Mandate | Not read |
| Area jurisdiction | The MCD zones page (SRC-009) links external pages labelled for the City S.P. Zone (a GPS page and a lighting-management host). Their contents were **not read** and their function is not established. No jurisdiction inferred |
| Asset-level | None |
| Evidence status | `unresolved` |
| Remaining uncertainty | Who owns and maintains poles versus who supplies power (GAP-013) |
| Provenance | Unresolved |

### AR-007: Electricity distribution

| Field | Content |
| --- | --- |
| Issue category | Electricity supply and distribution faults |
| Candidate authorities | Distribution licensees listed by the Delhi Electricity Regulatory Commission (DERC, the regulator): Tata Power Delhi Distribution Limited; BSES Rajdhani Power Limited; BSES Yamuna Power Limited; deemed licensees New Delhi Municipal Council and Military Engineering Services (SRC-035). Transmission: Delhi Transco Limited (SRC-046; bulk transmission, not local distribution) |
| Mandate | DERC licence documents exist for each licensee (SRC-035). The regulatory statute itself was not read. Status for mandate: licence documents read in part (below) |
| Area jurisdiction | Licence Schedule I "Area of Supply" for the predecessor of Tata Power Delhi (SRC-036, PDF p.67) and BYPL (SRC-037, PDF p.69) lists "Districts" with numeric zone codes **and no locality names**. The Ward 70 localities are not named in either schedule. BRPL's licence download was truncated and unusable (SRC-038), so it was **not read**. NDMC and MES have no downloadable document. Zone codes cannot be mapped to Ward 70 from these documents. Research inference: the North Delhi/Central Delhi areas make Tata Power Delhi and BYPL plausible candidates; **this is not evidenced and no candidate is chosen**. The licences are dated 2003-2004 and their currency against later delimitation is unverified |
| Asset-level | None (poles, transformers, feeders) |
| Evidence status | `unresolved` for area; `expired_or_outdated` risk noted |
| Grievance mechanism | Not verified from primary pages |
| Remaining uncertainty | Licensee for each Ward 70 locality (GAP-007) |
| Provenance | Official assertion (licensee list; schedules print zone codes only); Unresolved (area) |

### AR-008: Parks and public spaces

| Field | Content |
| --- | --- |
| Issue category | Parks, gardens, open spaces |
| Candidate authorities | MCD; DDA; others |
| Mandate | Not read |
| Area jurisdiction | DDA site pages "Land Management", "Adopt a Park" exist (SRC-045); no Ward 70 listing read |
| Asset-level | None. DDA ownership or maintenance of any specific park must be demonstrated, not assumed |
| Evidence status | `unresolved` |
| Remaining uncertainty | Parks present in Ward 70 and owner of each (GAP-013, GAP-014) |
| Provenance | Unresolved |

### AR-009: Public toilets

| Field | Content |
| --- | --- |
| Issue category | Public toilets |
| Candidate authorities | MCD; DDA; DUSIB (site unreachable, SRC-047); private operators under agreement (not evidenced) |
| Mandate | Not read |
| Area jurisdiction / asset-level | None. The SEC enumeration block text mentions "MCD toilet" and "Sulabh Shochalya" in descriptors (SRC-029). These are census block descriptors, **not** ownership evidence |
| Evidence status | `unresolved` |
| Provenance | Unresolved |

### AR-010: Education

| Field | Content |
| --- | --- |
| Issue category | Schools |
| Candidate authorities | MCD Education Department; Delhi Government Directorate of Education; others |
| Mandate / area / asset | None read. SEC block descriptors mention "MCD primary school" and "govt. hr. sec school" (SRC-029); these are descriptors of enumeration blocks, not a school register, and not ownership evidence |
| Evidence status | `unresolved` |
| Provenance | Unresolved |

### AR-011: Healthcare

| Field | Content |
| --- | --- |
| Issue category | Dispensaries, hospitals |
| Candidate authorities | MCD; Delhi Government health department; ESI; central bodies |
| Mandate / area / asset | None read. SEC block descriptors mention "ESI Dispensary & MCD Dispensary" (SRC-029): descriptors only |
| Evidence status | `unresolved` |
| Provenance | Unresolved |

### AR-012: Encroachment and public land

| Field | Content |
| --- | --- |
| Issue category | Encroachment on roads, footpaths, public land |
| Candidate authorities | MCD; DDA; PWD; DUSIB (unreachable); Railways (Sarai Rohilla area named in locality lists; land ownership not established) |
| Mandate | Not read |
| Area / asset | None. DDA flats named in SEC descriptors (outside Ward 70 in the rows seen) are not evidence of present maintenance responsibility |
| Evidence status | `unresolved` |
| Remaining uncertainty | Land and building ownership for specific parcels (GAP-014) |
| Provenance | Unresolved |

### AR-013: Pollution

| Field | Content |
| --- | --- |
| Issue category | Air, water and noise pollution; waste burning |
| Candidate authorities | Delhi Pollution Control Committee (DPCC); Delhi environment department; MCD; others |
| Mandate | The environment department site lists "Act and Rules - DPCC" and water/noise pollution pages (SRC-024); not read. DPCC's own site did not respond (SRC-025) |
| Area | Regulation is by source type and not by ward |
| Evidence status | `unresolved` (`official_mandate_only` not reached because no statute text was read) |
| Provenance | Unresolved |

### AR-014: Public safety (police)

| Field | Content |
| --- | --- |
| Issue category | Policing, public order |
| Candidate authorities | Delhi Police; Delhi Traffic Police (a Delhi Police unit whose site address `traffic.delhipolice.gov.in` is linked from the Delhi Police home page) |
| Mandate | Not read |
| Area jurisdiction | Delhi Police "Know Your Police Station" page lets a user select a district to find the station (SRC-043). It is an interactive postback form; **it was not driven**. The police station covering Ward 70 is not established |
| Asset-level | Not applicable |
| Evidence status | `unresolved` |
| Remaining uncertainty | Police station(s) for each Ward 70 locality (GAP-008) |
| Provenance | Unresolved |

### AR-015: Grievance mechanisms (cross-cutting)

| Field | Content |
| --- | --- |
| Observed | MCD zones page links a complaint submission and tracking service hosted on a third-party host (SRC-009); DJB helpline 1916 and a citizen-login system (SRC-011, SRC-022); central pgportal.gov.in (SRC-016) |
| What this shows | That a mechanism exists. **It does not show who is responsible for any Ward 70 asset**, and complaint platforms may route internally on rules this project has not seen |
| Evidence status | `partial` (existence only) |
| Provenance | Official assertion (existence) |

## 4. Summary table

| Record | Category | Mandate evidence | Area evidence | Asset evidence | Status | Routing |
| --- | --- | --- | --- | --- | --- | --- |
| AR-001 | Roads | Not read (MCD principal Act unretrieved) | Zone by name only | Lead sources, not queried | `unresolved` | no |
| AR-002 | Stormwater | DJB s.9(1)(d) conditional takeover and separate "fed by Board drains" proviso (no Ward 70 drain evidence) | None | None | `partial` | no |
| AR-003 | Water | DJB s.9(1)(a) with its three-part proviso (cost, unlawful premises, internal supply/storage) | AC-level division (scope unstated); billing ZRO only | None | `partial` | no |
| AR-004 | Sewerage | DJB s.9(1)(e); bulk-only proviso for NDMC, Cantonment Board and MES areas | As AR-003 | None | `partial` | no |
| AR-005 | Garbage | Not read | Zone by name only | None | `unresolved` | no |
| AR-006 | Streetlights | Not read | None | None | `unresolved` | no |
| AR-007 | Electricity | Licensee list; schedules by zone code | Not mappable | None | `unresolved` | no |
| AR-008 | Parks | Not read | None | None | `unresolved` | no |
| AR-009 | Toilets | Not read | None | None | `unresolved` | no |
| AR-010 | Education | Not read | None | None | `unresolved` | no |
| AR-011 | Health | Not read | None | None | `unresolved` | no |
| AR-012 | Encroachment | Not read | None | None | `unresolved` | no |
| AR-013 | Pollution | Not read | n/a | None | `unresolved` | no |
| AR-014 | Police | Not read | Lookup exists, not run | n/a | `unresolved` | no |
| AR-015 | Grievance | n/a | n/a | n/a | `partial` | no |

## 5. Conflicts, outdated items and caveats preserved

- **MCD City S.P. Zone** is a ward-name mapping (SRC-007/008), not asset ownership.
- **DJB ZRO 14 Pratap Nagar** is billing-only and unchanged. Its footer date "23/11/26" remains unclear (GAP-017); the DJB engineering page footer shows 11/12/2026, a different page.
- **DJB revenue-zone PDFs** (SRC-010) link election-office products dated 2008-2011; not DJB operational jurisdiction (SRC-033, SRC-034).
- **PWD vs MCD** for individual roads: unresolved.
- **Electricity**: licence schedules use zone codes without locality names and date from 2003-2004; BRPL licence unread.
- **Police-station jurisdiction**: not established.
- **DDA ownership/maintenance** of any asset: not demonstrated.
- The DJB Act copy is a scanned file whose web Last-Modified date (3 Apr 2025) is not the date of enactment. Whether amendments after 1998 apply was not checked.
- `India Code` returned HTTP 403 to a plain request; access control was not bypassed.

## 6. Human review status

No record has been reviewed by a human. A reviewer should open each cited source and confirm (a) that the quoted section says what is recorded, (b) that no record states more than its source supports, and (c) that the OCR-read scanned documents (SRC-031, SRC-036, SRC-037) were read correctly. Until then every record stays an unreviewed research finding.
