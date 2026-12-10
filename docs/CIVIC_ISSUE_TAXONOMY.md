# Civic Issue Taxonomy

> **Status:** Proposal for architecture and owner review (TSS-002). It is a classification vocabulary, **not** a responsibility map. "Candidate authorities" are research candidates drawn from the category name; none is verified for Ward 70 (see `DEPARTMENT_DIRECTORY.md`). **No automatic jurisdiction assignment is implemented or proposed here.** Legal areas are research topics, not interpretations (`LEGAL_FRAMEWORK.md`).

## 1. Design rules

- Two levels: top-level category (`CAT-nn`) and sub-category (`CAT-nn.mm`). Parent of every top-level category is `ROOT`.
- IDs are stable; names may change. Retired categories are kept with an end date.
- A complaint has exactly one primary category and may have secondary categories (for example a blocked drain causing waterlogging on a road).
- Every sub-category inherits the parent's evidence and inspection guidance unless overridden.
- Sub-categories below are initial examples for review; the owner should confirm the list.

## 2. Categories

| ID | Name | Parent | Description |
| --- | --- | --- | --- |
| CAT-01 | Roads and footpaths | ROOT | Condition of carriageways, footpaths, medians, signage markings |
| CAT-02 | Drainage and waterlogging | ROOT | Stormwater drains, blocked drains, flooding after rain |
| CAT-03 | Sanitation and garbage | ROOT | Solid waste collection, dumping, public toilets, street sweeping |
| CAT-04 | Water supply | ROOT | Availability, pressure, quality, leaks in supply lines |
| CAT-05 | Sewerage | ROOT | Sewer lines, overflow, manholes |
| CAT-06 | Streetlights | ROOT | Non-functional or missing street lighting |
| CAT-07 | Electricity | ROOT | Supply interruptions, hanging wires, transformers |
| CAT-08 | Public safety | ROOT | Hazards to safety in public spaces (not criminal investigation) |
| CAT-09 | Parks and public spaces | ROOT | Maintenance and use of parks, playgrounds, community spaces |
| CAT-10 | Education | ROOT | School infrastructure and facilities |
| CAT-11 | Healthcare | ROOT | Public health facilities and services |
| CAT-12 | Encroachment | ROOT | Unauthorised occupation of public land, roads, footpaths |
| CAT-13 | Pollution | ROOT | Air, noise, water, waste burning |
| CAT-14 | Other civic infrastructure | ROOT | Anything not covered above; triage for new categories |

Initial sub-categories (examples, for review): CAT-01.01 Potholes; CAT-01.02 Broken footpath; CAT-02.01 Blocked drain; CAT-02.02 Waterlogging; CAT-03.01 Uncollected garbage; CAT-03.02 Illegal dumping; CAT-04.01 No supply; CAT-04.02 Contaminated water; CAT-04.03 Leakage; CAT-05.01 Sewer overflow; CAT-05.02 Open or broken manhole; CAT-06.01 Light not working; CAT-07.01 Hanging or exposed wires; CAT-08.01 Unsafe structure; CAT-09.01 Park maintenance; CAT-12.01 Footpath encroachment; CAT-13.01 Waste burning; CAT-13.02 Noise.

## 3. Category guidance

"Candidate authorities" are for research only. "Legal research areas" map to the backlog IDs in `LEGAL_FRAMEWORK.md`. "Duplicate attributes" support future duplicate detection (not implemented).

| ID | Candidate authorities (unverified) | Required evidence | Suggested field inspection | Legal research areas | Duplicate-detection attributes |
| --- | --- | --- | --- | --- | --- |
| CAT-01 | MCD; PWD (road ownership varies by road) | Geotagged dated photos with a visible reference; road name or landmark; road ownership record if available | Measure defect size; photograph with scale; note traffic hazard; note road signage board naming the owning agency | L-2, L-3 | Location within radius, sub-category, defect description, date window |
| CAT-02 | MCD; DJB; PWD (depends on drain type and road) | Photos in dry and wet conditions; date and rainfall context; drain location | Inspect inlet and outfall; note blockage cause; revisit after rain | L-2, L-3, L-6 | Location, drain identifier if any, date window |
| CAT-03 | MCD; contracted operators (identity unverified) | Photos with date; collection-point location; duration of problem | Observe collection schedule; photograph at multiple times | L-2, L-3, L-6 | Collection point, date window, waste type |
| CAT-04 | DJB | Date and duration; supply timings; water test result if quality is alleged | Check pressure and timings; sample only by a qualified person | L-6 | Location, connection or lane, date window |
| CAT-05 | DJB; MCD (depends on line type) | Photos; location; duration; manhole identifier if visible | Inspect from a safe distance; never enter a manhole | L-6 | Location, manhole identifier, date window |
| CAT-06 | MCD; other (pole ownership unverified) | Pole number if present; night photo; date | Night inspection; record pole numbers | L-3 | Pole number, location |
| CAT-07 | Distribution licensee (unverified); regulator | Date, duration of outage or hazard photo; consumer reference only if the complainant chooses | Photograph hazard from a safe distance; never touch | L-3 | Location, equipment identifier, date window |
| CAT-08 | Delhi Police; MCD; others depending on hazard | Photos; description of hazard; incident log reference only if voluntarily given | Safety-first inspection; no confrontation | L-3, L-7 | Location, hazard type, date window |
| CAT-09 | MCD; DDA (depends on park ownership) | Photos; park name; ownership signage | Check facilities against listed sanctioned facilities | L-2, L-3 | Park name, location |
| CAT-10 | Delhi Government education department; MCD; other managing body | Official school record; photos of facility; no children's images | Visit with permission; no photographing minors | L-3, L-4 | School code, facility |
| CAT-11 | Delhi Government health department; MCD; others | Facility name; service record; no patient data | Observe public areas only | L-3, L-4 | Facility, service |
| CAT-12 | MCD; DDA; PWD; railway or others depending on land ownership | Land ownership record; photos over time; location | Measure obstruction; photograph repeatedly | L-2, L-3 | Location, parcel or frontage, date window |
| CAT-13 | DPCC; MCD; police for enforcement (depends on source) | Dated photos or video; source description; measurement if available | Use calibrated instruments only if a qualified person does so | L-6 | Location, source type, date window |
| CAT-14 | To be determined during triage | As for nearest category | Triage by a human reviewer | L-3 | Free text similarity (future) |

## 4. Rules

1. A category never carries an authority in the database; authority mapping lives in `authority_responsibility` with its own evidence (`DATABASE_SCHEMA.md`).
2. Public-safety and criminal matters are routed to a human reviewer and are not investigated by the platform.
3. Complaint text must not name private individuals as wrongdoers; see `DATA_GOVERNANCE.md`.
4. Evidence listed above is a minimum request to the reporter, not a precondition to record a complaint.
