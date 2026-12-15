# Department and Authority Directory

> **Status:** Research register (TSS-002). **Responsibility mappings are not established** unless a row says "Verified". No responsibility is assigned from generic department descriptions. Asset ownership and jurisdiction for each issue type must be verified before any routing logic is designed (Q-015). No officials were contacted.

**TSS-004B (2026-12-13):** per-category findings with separate mandate, area and asset evidence are in `AUTHORITY_RESPONSIBILITY_REGISTER.md`. Nothing below was removed; unresolved authorities remain unresolved.

**Retrieval date:** 2026-12-11 (TSS-002); updates marked TSS-004B are from 2026-12-13. "Reachable" means an HTTP request to the URL returned 200 from the research environment; it does **not** confirm the site's content or that the authority covers Ward 70.

## 1. Register fields

Each authority below records: official name, parent, civic responsibilities (as **proposed research questions**, not findings), jurisdiction evidence, website, grievance mechanism, RTI information, public datasets, and the evidence for any Ward 70 mapping.

## 2. Authorities

### AUTH-001: Municipal Corporation of Delhi (MCD)

| Field | Content | Status |
| --- | --- | --- |
| Parent | Local self-government body in NCT of Delhi under the Delhi Municipal Corporation Act, 1957 | Act text unverified |
| Ward 70 mapping | Colonies in the ward named Shastri Nagar are in **City S.P. Zone** (SRC-007, matched by ward name) | Verified for the name-to-zone link |
| Possible civic responsibilities | Sanitation, local roads, drainage, parks, primary education, public health, licensing, property tax. **Which of these MCD actually holds for specific assets in Ward 70 is not verified** | Research needed |
| Website | `https://mcdonline.nic.in` (reachable) | Verified reachable |
| Grievance mechanism | Existence of an MCD complaint facility is not yet confirmed from a primary page | Unresolved |
| RTI information | `https://mcdonline.nic.in/portal/rti` (reachable; content not read) | Lead |
| Public datasets | Colony/ward/zone mapping PDF (retrieved, SRC-007); zone list (SRC-009) | Retrieved |
| Zone office / Deputy Commissioner, ward office, councillor | Not retrieved | Unresolved |
| TSS-004B: constitution | Single corporation constituted 22 May 2022 (SRC-039, SRC-040). Principal Act functions list not retrieved (India Code HTTP 403) | Partial; mandate unverified |
| TSS-004B: grievance | MCD zones page links a complaint submission/tracking service on a third-party host (SRC-009) | Existence only |
| TSS-004B: asset sources | Notified-roads portal (SRC-044) located | Lead |
| TSS-004C: queried roads | 2,244 notified stretches read; 242 carry names equal to printed Ward 70 locality rows (name match only). The portal does not state what its categories or coverage mean; ownership, construction and maintenance are not distinguished. Overlaps with PWD listings preserved (`AUTHORITY_RESPONSIBILITY_REGISTER.md` 6.3) | Listed; responsibility not stated |

Note: the councillor elected for the ward is a matter of election records and is not collected here (no personal data beyond what a task needs).

### AUTH-002: Delhi Jal Board (DJB)

| Field | Content | Status |
| --- | --- | --- |
| Parent | Government of NCT of Delhi (a search excerpt of the DJB site mentions the Delhi Jal Board Act 1998; not confirmed from the primary page or Act text) | Lead |
| Ward 70 mapping | DJB's contact PDF (SRC-011) lists **ZRO 14 (Pratap Nagar)**, under JDR/DDR (Old Delhi), as covering "Shastri Nagar", "Inderlok", "Anand parvat", "West Moti Bagh" among others, with ACs Chandni Chowk and Sadar Bazar. The column is headed "FOR ONLY WATER BILL ISSUES". The PDF carries a footer date printed as "23/11/26" (format unclear) | Partial: billing office only |
| Possible civic responsibilities | Water supply, sewerage, related billing. Responsibility for specific sewer lines and water mains in Ward 70 **not verified** | Research needed |
| Website | `https://delhijalboard.delhi.gov.in` (reachable) | Verified reachable |
| TSS-004B: mandate | DJB Act 1998 s.9(1) read from a scanned copy (SRC-031): water supply (with a proviso on cost, unlawful premises and internal supply arrangements), sewage collection/treatment (bulk-only for NDMC, Cantonment Board and Military Engineering Services areas unless the Centre directs otherwise), ground water; drains: conditional takeover if directed, plus a separate proviso covering drains fed by Board-managed drains. Statutory mandate only; no Ward 70 drain, sewer or main is attributed. See `AUTHORITY_RESPONSIBILITY_REGISTER.md` AR-002 to AR-004 | Verified (mandate only) |
| TSS-004B: area | DJB engineering directory lists EE (Civil) 13 under SE Circle-5 for AC-22 and AC-19 (SRC-032); function scope unstated; AC 19 is larger than Ward 70 | Partial |
| Grievance mechanism | Customer care "1916" (Water/Sewer option 1; Billing option 3); billing grievance line printed in SRC-011 | Verified (as printed) |
| RTI information | Not retrieved | Unresolved |
| Public datasets | "Revenue zones according to assembly constituencies" page with map PDFs per AC, including Sadar Bazar (SRC-010); PDFs not read | Lead |

**Billing jurisdiction versus operational responsibility.** SRC-011 is headed "FOR ONLY WATER BILL ISSUES". It shows which office handles **bills** for listed localities. It does not show which DJB office operates or maintains the water mains, sewers or pumping for those localities, or who is responsible for a given leak or overflow. It also lists "Shastri Nagar" by name only; it does not prove that this is the Ward 70 locality (see the ambiguity table in `GEOGRAPHY_AND_JURISDICTION.md`). Do not use it for water or sewerage routing.

### AUTH-003: Public Works Department (PWD), Government of NCT of Delhi

| Field | Content | Status |
| --- | --- | --- |
| Ward 70 mapping | None. Which roads in Ward 70 (if any) are PWD roads vs MCD roads is **not established** | Unresolved |
| Website | `https://pwd.delhi.gov.in` (reachable; content not read) | Lead |
| TSS-004B: asset source | PWD maintenance inventory of PWD roads, an interactive table by zone/circle/division (SRC-041) | Lead |
| TSS-004C: queried roads | 1,326 roads read (SRC-050). Candidates near Shastri Nagar, Inderlok and Sarai Rohilla are listed under North West Road Division 1 (landmark references only; none matches a printed Ward 70 locality). `handed_over_to` and `constructed_by` are empty; `road_taken_by_pwd_year` is 2012 or 2013 on most | Listed; Ward 70 location not shown |
| TSS-004C: drains | PWD drain dataset (SRC-048, SRC-049): segments by road name with no owner, division or date field; five road-name groups near Ward 70 landmarks | Listed; responsibility not stated |
| Grievance, RTI, datasets | Not retrieved | Unresolved |

### AUTH-004: Delhi Police

| Field | Content | Status |
| --- | --- | --- |
| Ward 70 mapping | Police district and police station(s) covering Ward 70 **not established from an official source**. Only commercial directory pages appeared in search; they are not used | Unresolved |
| Website | `https://delhipolice.gov.in` (reachable; content not read) | Lead |
| TSS-004B: lookup | Official "Know Your Police Station" page exists (SRC-043); not driven | Lead |
| Grievance, RTI, datasets | Not retrieved | Unresolved |

### AUTH-005: Delhi Traffic Police

| Field | Content | Status |
| --- | --- | --- |
| Parent | Part of Delhi Police (to be confirmed) | Unverified |
| Website | `https://delhitrafficpolice.gov.in` did **not** respond. TSS-004B: the Delhi Police home page links `https://traffic.delhipolice.gov.in/` (reachable; content not read), which suggests Traffic Police is a Delhi Police unit | Partial |
| Everything else | Not researched | Unresolved |

### AUTH-006: Electricity distribution company

| Field | Content | Status |
| --- | --- | --- |
| Ward 70 mapping | The licensee for Ward 70 is **not established**. Delhi has more than one distribution company; the area-to-company mapping must come from the regulator or the company | Unresolved |
| Possible source | DERC licence-area information. TSS-004B: DERC lists distribution licensees (Tata Power Delhi, BSES Rajdhani, BSES Yamuna; deemed: NDMC, MES; SRC-035). Schedules read for the first two predecessor/peer licences give zone codes only (SRC-036, SRC-037); BRPL unread (SRC-038) | Partial; Ward 70 licensee unresolved |
| Related sites | `https://www.bsesdelhi.com` reachable (a company site; not evidence of coverage of Ward 70) | Lead |

### AUTH-007: Delhi Government Directorate of Education / MCD Education Department

| Field | Content | Status |
| --- | --- | --- |
| Ward 70 mapping | Schools located in the ward and their managing authority (Delhi Government, MCD, aided, private) not established | Unresolved |
| Website, grievance, RTI | Not researched; no URLs recorded | Unresolved |

### AUTH-008: Health authorities

| Field | Content | Status |
| --- | --- | --- |
| Candidates | Delhi Government Department of Health and Family Welfare; MCD public health functions; Central or other government hospitals. Which apply to facilities serving Ward 70 is not established | Unresolved |

### AUTH-009: Delhi Pollution Control Committee (DPCC) and the Delhi environment department

| Field | Content | Status |
| --- | --- | --- |
| Website | `https://dpcc.delhigovt.nic.in` did **not** respond from the research environment. `https://environment.delhi.gov.in` reachable (content not read) | Unresolved / Lead |
| Ward 70 mapping | Pollution regulation is by source type rather than ward; no mapping applicable yet | Research needed |

### AUTH-010: State Election Commission, NCT of Delhi

| Field | Content | Status |
| --- | --- | --- |
| Role relevant here | Publisher of the delimitation annexures and maps (SRC-001 to SRC-005) | Verified |
| Website | `https://sec.delhi.gov.in` (reachable; content read) | Verified |

### AUTH-011: Delhi Development Authority (TSS-004B)

| Field | Content | Status |
| --- | --- | --- |
| Website | `https://dda.gov.in` (SRC-045); land management and adopt-a-park pages exist | Lead |
| Ward 70 mapping | None. Ownership or maintenance of any specific asset must be demonstrated, not assumed | Unresolved |

### AUTH-012: Delhi Urban Shelter Improvement Board (TSS-004B)

| Field | Content | Status |
| --- | --- | --- |
| Website | `https://dusib.delhi.gov.in` not reachable (SRC-047) | Unresolved |

### AUTH-013: Delhi Electricity Regulatory Commission (TSS-004B)

| Field | Content | Status |
| --- | --- | --- |
| Role | Regulator; publishes the list of licences issued (SRC-035) | Verified (page read) |
| Ward 70 mapping | None | Unresolved |

### Authorities still to identify

Delhi Development Authority (now AUTH-011; many areas in the locality list are "DDA flats", e.g. "DDA Four Storey Flat Inderlok"; DDA's role in maintenance is **not verified**), Delhi Fire Service, Delhi Transport/Metro-related bodies, Delhi Urban Shelter Improvement Board, Land and Building Department, revenue/sub-divisional magistrate, Delhi Cantonment or railway authorities where land is railway land (Sarai Rohilla is named in the locality list; land ownership is **not** established). Each requires a source before inclusion.

## 3. Rules for routing research

1. A department description on its website is not evidence that it controls a specific asset.
2. For each issue category, the owner of the asset (road, drain, sewer, streetlight, park, building) must be evidenced for the specific location.
3. Where two authorities plausibly apply, the register records both with the evidence gap rather than choosing one.
4. Mappings are versioned; changes in responsibility over time are preserved (`DATABASE_SCHEMA.md`).
