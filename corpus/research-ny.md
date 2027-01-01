# Permit Central — New York State Programmatic Building-Permit Feeds

**Research date:** 2026-12-29 (America/New_York)
**Purpose:** Lead Central expansion — nightly pull of issued building permits from municipal APIs (ArcGIS FeatureServer / Socrata SODA / Accela / EnerGov), filtered lead digests to contractor subscribers (roofing, HVAC, solar, plumbing).
**Method:** `browser.search` to find candidate portals, then live verification against the actual API: Socrata `/api/views/<id>/columns.json` + `/resource/<id>.json?$select=count(*)` + `$limit=1` sample rows, and ArcGIS `…/query?where=1=1&returnCountOnly=true&f=json` + layer metadata (`?f=pjson`). Counts and field names below are from those live calls on 2026-12-29 unless marked otherwise. No accounts created, no API keys requested.
**Socrata key note (applies to every Socrata row):** SODA works **keyless at low rate**; an app token only raises throttling limits. No key is required to build the nightly pull.

---

## Bottom line

- **Only 3 jurisdictions in NY State are true nightly-pull feeds today: New York City, Buffalo, and Rochester** — and Rochester's feed is current but its city GIS host refused connections from this research VM (see note).
- **Syracuse is a real ArcGIS feed but STALLED** — newest record 2025-08-16, no contractor field.
- **Albany's only Socrata dataset is a dead 2009–2013 archive** (but it proves the pattern: it has an explicit `contractor` field). Current Albany permitting is portal-only (Tyler EnerGov Citizen Self-Service).
- **Everywhere else checked — Yonkers, Mount Vernon, New Rochelle, Utica, Binghamton, Schenectady, Troy, Niagara Falls — is portal-only or paper/PDF, no public API.**
- **No county in the target list publishes building permits, and there is no NY State-level building-permit feed.** Permitting in NY is municipal (city/town/village). `data.ny.gov` only mirrors NYC DOB datasets and the dead Albany archive.
- **Contractor-name flag — the good news:** NYC and Buffalo and Rochester all publish contractor/applicant names. Syracuse does not. Details in §4.

---

## 1. Verified feeds — master table

| Jurisdiction | Platform | Endpoint / service URL | Key? | Volume (live count, 2026-12-29) | History / freshness | Cadence | Key fields | Contractor / applicant names? | License | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| **NYC — DOB NOW: Build – Approved Permits** (`rbx6-tga4`) — **the current NYC feed** | Socrata SODA, data.cityofnewyork.us | `https://data.cityofnewyork.us/resource/rbx6-tga4.json` · dataset: `https://data.cityofnewyork.us/d/rbx6-tga4` | No (keyless, low rate) | **1,050,512** | 2016–present; `max(issued_date)` = **2026-12-24** | Daily (stated) | `house_no, street_name, borough, zip_code, work_type, job_description, estimated_job_costs, approved_date, issued_date, expired_date, permit_status, latitude/longitude, bbl/bin` | **YES** — `applicant_first_name, applicant_last_name, applicant_business_name, applicant_business_address, applicant_license, permittee_s_license_type`; also `owner_name, owner_business_name`, `filing_representative_*` | NYC Open Data Terms / Local Law 11 of 2012; no license field in metadata, attribution to DOB | **VERIFIED** (columns.json + count + sample opened) |
| **NYC — DOB Permit Issuance (BIS legacy)** (`ipu4-2q9a`) | Socrata SODA | `https://data.cityofnewyork.us/resource/ipu4-2q9a.json` · `https://data.cityofnewyork.us/d/ipu4-2q9a` | No | **3,991,979** (dataset page shows "1 to 50 of 3,991,979") | BIS era; **`max(issuance_date)` = 2020-06-05** — new BIS issuance effectively ended 2020; records still touched daily (`max(dobrundate)` = 2026-12-28, renewals/status) | Daily (stated) | `borough, house__, street_name, zip_code, job_type, work_type, permit_type, permit_status, filing_date, issuance_date, expiration_date, job_start_date, gis_latitude/longitude` — **no job value/cost field, no work description** | **YES — richest in NY** — `permittee_s_first_name, permittee_s_last_name, permittee_s_business_name, permittee_s_phone__, permittee_s_license_type, permittee_s_license__, hic_license, superintendent_first___last_name, superintendent_business_name, site_safety_mgr_*`; plus `owner_s_first_name/last_name/business_name` | NYC Open Data Terms / LL11 2012 | **VERIFIED** (endpoint opened in browser + count + sample) |
| **NYC — DOB NOW: Build – Job Application Filings** (`w9ak-ipjd`) | Socrata SODA | `https://data.cityofnewyork.us/resource/w9ak-ipjd.json` | No | **1,000,720** | `max(filing_date)` = 2026-12-28 | Daily | `job_filing_number, filing_status, filing_date, job_type, job_description, initial_cost, house_no, street_name, borough, postcode`, work-type flags incl. `solar_work_type_, plumbing_work_type, mechanical_systems_work_type_, boiler_equipment_work_type_` | **YES** — `applicant_first_name, applicant_last_name, applicant_business_name, applicant_license, applicant_professional_title`; `owner_first_name/last_name, owner_s_business_name`; `filing_representative_*` | NYC Open Data Terms | **VERIFIED** (columns + count + sample) |
| **NYC — DOB Job Application Filings (BIS legacy)** (`ic3t-wcy2`) | Socrata SODA | `https://data.cityofnewyork.us/resource/ic3t-wcy2.json` | No | **3,093,497** | Jobs with Latest Action Date since 2000-01-01; excludes DOB NOW | Daily | `job__, job_type, job_status, latest_action_date, job_description, initial_cost, total_est__fee, house__, street_name, borough, zip`, trade flags `plumbing, mechanical, boiler, sprinkler, fire_alarm…` | **YES** — `applicant_s_first_name, applicant_s_last_name, applicant_professional_title, applicant_license__`; `owner_s_first_name/last_name/business_name` | NYC Open Data Terms | **VERIFIED** (columns + count + sample) |
| **NYC — DOB NOW: Electrical Permit Applications** (`dm9a-ab7w`) | Socrata SODA | `https://data.cityofnewyork.us/resource/dm9a-ab7w.json` | No | **606,232** | DOB NOW era | Daily | `house_number, street_name, borough, zip_code, job_description, permit_issued_date, filing_fee/total_billable_work_fee` (fees, **no job cost**), work flags `hvac_wiring, boiler_burner_wiring, general_wiring…` | **YES** — `applicant_first_name, applicant_last_name, license_type, license_number, firm_name, firm_number, firm_address`; `owner_first_name/last_name, business_name` | NYC Open Data Terms | **VERIFIED** (columns + count + sample) |
| **NYC — DOB NOW: Build Elevator Permit Applications** (`kfp4-dz4h`) | Socrata SODA | `https://data.cityofnewyork.us/resource/kfp4-dz4h.json` | No | **72,978** | DOB NOW era; device-level rows (one job → many rows) | Daily | `house_number, street_name, zip, borough, filing_date, permit_entire_date, signedoff_date` | **YES** — `applicant_firstname, applicant_lastname, applicant_businessname, applicant_license_number`; `designprofessional_*`, `owner_firstname/lastname/businessname` | NYC Open Data Terms | **VERIFIED** (columns + count) |
| **Buffalo — Permits** (`9p2d-f3yt`) | Socrata SODA, data.buffalony.gov | `https://data.buffalony.gov/resource/9p2d-f3yt.json` · dataset `https://data.buffalony.gov/d/9p2d-f3yt` | No | **280,378** (portal shows "1 to 50 of 280,378") | Issued **2000-01-02 – present** (portal text says 1/2/2007 in places; metadata description says 1/2/2000); `max(issued)` = **2026-12-24** | Daily (third-party guide + freshness agree; dataset page does not state a formal cadence in metadata pulled) | `apno` (permit no.), `aptype` (HEATING, ELEVATOR, DEMOLITION, …), `issued, stname` (house no. + street combined), `city, state, zip, fees, value` (value of work), `descofwork, expdate, sbl, latitude/longitude, neighborhood, council_district` — **no status column** | **YES** — `applicant` (the permit applicant, in practice the contractor — e.g. sample rows "BISON ELEVATOR INC", "MICHAEL DOLLENDORF"), `licno` (contractor license number), `lictype` (e.g. HEATING CONTRACTOR). No separate owner field | Public Domain U.S. Government (shown on derived/filtered views of this dataset) | **VERIFIED** (endpoint opened in browser + count + samples) |
| **Rochester — Building Permits Table (BuildingBlocks, layer 30)** | ArcGIS FeatureServer (City of Rochester GIS, NBD) | `https://gis.cityofrochester.gov/arcgis/rest/services/NBD/Building_Blocks_Code_Enforcement/FeatureServer/30` · query: `…/30/query?where=1%3D1&returnCountOnly=true&f=json` | No | **Not obtained this session** — city GIS host closed/refused connections from the research VM and the browser fetcher (see §5 note). Third-party consumers reading this same layer report it current (newest issued 2026-12-15 as of 2026-12-24) | Current; sample records in search-indexed live query pages show `ExportDate` 12/9/2026 and 12/15/2026, `ImportDateTime` same-day — i.e. a **nightly export/import** pattern | Nightly (inferred from ExportDate/ExportTime 7:00 PM + ImportDateTime fields in live records) | `PermitNumber, PermitType` (Building / Plumbing / Electrical …), `BuildingPermitWorkTypes, FullAddress, StreetNumber, StreetName, ApplicationDate, IssuedDate, DeclaredValuation, PermitFee, PermitDesc, PermitStatus, PermitMilestone, LegalOwner, SBL` — **no ZIP field** (consumers confirm Rochester publishes no ZIPs in this layer) | **YES** — `ContractorName` (e.g. "Sparta Construction", "LeChase Construction LLC" in live records), `LegacyContractorName`; consumers report contractor field filled on ~93% of recent trade permits | Not stated on layer (city open data) | **VERIFIED-FIELDS / COUNT UNVERIFIED** — field list and sample records are from the city's own live query pages as indexed 12–19 days before this run; direct `returnCountOnly` could not be completed from this VM |
| **Syracuse — Permit Requests** | ArcGIS FeatureServer (City of Syracuse, ArcGIS Online org) | `https://services6.arcgis.com/bdPqSfflsdgFRVVM/ArcGIS/rest/services/Permit_Requests/FeatureServer/0` · portal: data.syr.gov / Open Data Syracuse (ArcGIS Hub) | No | **47,902** (live `returnCountOnly`) | **1980-07-31 – 2025-08-16 — STALLED.** Live max `Issue_Date` = 2025-08-16; almost no new rows since early 2025; electrical/HVAC/sprinkler/demolition permits dropped out of the file in 2021–2022 | Was periodic; **currently not updating** | Only 9 fields: `Permit_Number, Full_Address, Owner, Issue_Date, Permit_Type, Description_of_Work, LONG, LAT` — **no value, no status** | **NO contractor** — only `Owner`. No contractor/applicant field exists in the layer | ArcGIS Hub open data (no restriction stated) | **VERIFIED** (count + fields + max-date queried live) — **do not build on it until it resumes** |
| Syracuse — Building Permits (2013–2019) (historical) | ArcGIS FeatureServer | `https://services6.arcgis.com/bdPqSfflsdgFRVVM/ArcGIS/rest/services/Building_Permits/FeatureServer/0` | No | **23,603** (live count) | 2013–2019 only, superseded by Permit Requests | Frozen | `number, address, city, zip, permit_type_description, status_type_name, application_date, application_number, project_valuation, payment, Longitude/Latitude` | **NO** — no owner or contractor field | ArcGIS Hub open data | **VERIFIED** (count + fields live) — archive only |
| **Albany — City of Albany Building Permits Issued: 2009–2013** (`kb9s-4gzd`, on data.ny.gov) | Socrata SODA, data.ny.gov | `https://data.ny.gov/resource/kb9s-4gzd.json` · `https://data.ny.gov/d/kb9s-4gzd` | No | **11,837** (live count) | **2009–2013 only; data last updated 2014-03-27** (metadata-only touch 2025-06-10) | Frozen / dead | `date, application_number, permit_number, address, owner, contractor, estimated_cost, fee, description_of_work` (+ geolocation) | **YES** — explicit fields `contractor` (e.g. "Skyland Services, Inc.") and `owner` | data.ny.gov Terms of Use | **VERIFIED** (columns + count + sample) — archive only, **not a live feed** |
| Rochester — AllBuildingPermitsFinalV4 (services5.arcgis.com) | ArcGIS FeatureServer | `https://services5.arcgis.com/LhiFhNUVi3aan5qL/ArcGIS/rest/services/AllBuildingPermitsFinalV4/FeatureServer/0` | No | **2,198** (live count) | Time extent ends **2021-12-22**; last edit 2022-11-28 — stale snapshot, superseded by the BuildingBlocks layer 30 above | Frozen | `Issued_Dat, Location, Action, Permit_Num, Value_12, Builder, Project_De(scription), Year, Status` | Partial — `Builder` field exists | Not stated | **VERIFIED** (count + fields live) — do not use; listed to prevent confusion with the live Rochester layer |

---

## 2. NYC deep dive

### 2.1 Which dataset is which
- **`ipu4-2q9a` is confirmed** as "DOB Permit Issuance" (BIS legacy), 60 columns, 3,991,979 rows. The task's premise about separate borough-level datasets did **not** verify: no separate per-borough Socrata datasets were found. There is **one combined dataset** with a `borough` field (values MANHATTAN / BRONX / BROOKLYN / QUEENS / STATEN ISLAND); borough splits are filtered views/queries (`?$where=borough='BROOKLYN'`), not distinct dataset IDs.
- **Critical operational finding:** `ipu4-2q9a` is *not* where new NYC permits live any more. Live query: `max(issuance_date)` = **2020-06-05**, and only 400 rows have `issuance_date` in 2020-01-01 → 2026-12-31. The dataset is still refreshed daily (`dobrundate` max 2026-12-28) because BIS records get status/renewal updates, and its own description says: *"most current permits are now issued in DOB NOW — see the DOB NOW: Build – Approved Permits dataset."*
- **For nightly new-permit leads, NYC = `rbx6-tga4` first** (max `issued_date` 2026-12-24, ~13.7k permits issued in the 30 days to 2026-12-27 per a third-party tracker reading the same API), **plus `dm9a-ab7w` for electrical** (excluded from rbx6), **plus `kfp4-dz4h` for elevator** if wanted. LAA (limited alteration / plumbing-type) jobs are published separately per DOB's own dataset notes — not individually verified in this run.
- Filings datasets (`w9ak-ipjd` DOB NOW, `ic3t-wcy2` BIS) are *applications*, not issued permits — useful as an earlier-stage signal (they carry `job_description` + `initial_cost` and solar/plumbing/mechanical work-type flags), but filter on filing/approval status before treating them as leads.
- Work-type coverage in `rbx6-tga4` includes General Construction, Plumbing, Mechanical Systems, Boiler, Sprinkler, Standpipe, Solar, Sidewalk Shed, Facade — i.e. the HVAC / solar / plumbing lanes map to `work_type` values there. There is **no dedicated roofing work type**; roofing surfaces inside General Construction / Alteration filings and `job_description` text — keyword filtering on `job_description` is required for the roofing lane.
- **No phone/email in `rbx6-tga4`** (46 columns, none is phone/email — confirmed against the live column list). The legacy BIS dataset is the exception: `ipu4-2q9a` *does* publish `permittee_s_phone__`.
- Also present on NYC Open Data (not permit-issuance, noted for completeness): DOB Job Application Filings, DOB NOW Safety / Certificates of Occupancy, Housing Maintenance Code violations/complaints (HPD) — not mapped in depth here; the permit pipeline above is the lead source.

### 2.2 NYC contractor-name answer (explicit)
YES, in every NYC permit/filing dataset checked. Exact fields:
- `ipu4-2q9a`: `permittee_s_first_name`, `permittee_s_last_name`, `permittee_s_business_name`, `permittee_s_phone__`, `permittee_s_license_type`, `permittee_s_license__`, `hic_license`, `superintendent_first___last_name`, `superintendent_business_name`, `site_safety_mgr_s_first_name/last_name/business_name`, `owner_s_*`.
- `rbx6-tga4`: `applicant_first_name`, `applicant_last_name`, `applicant_business_name`, `applicant_business_address`, `applicant_license`, `permittee_s_license_type`, `owner_name`, `owner_business_name`, `filing_representative_first_name/last_name/business_name`.
- `w9ak-ipjd`: `applicant_first_name/last_name`, `applicant_business_name`, `applicant_license`, `applicant_professional_title`.
- `ic3t-wcy2`: `applicant_s_first_name/last_name`, `applicant_license__`, `applicant_professional_title`.
- `dm9a-ab7w`: `applicant_first_name/last_name`, `license_type`, `license_number`, `firm_name`, `firm_address`.
- `kfp4-dz4h`: `applicant_firstname/lastname/businessname`, `applicant_license_number`.

Caveat: in DOB NOW the "applicant" is the filing professional (PE/RA/licensee) or the permittee's licensee depending on work type — for trade work types (Plumbing, Mechanical, Boiler) the applicant business is in practice the trade firm. Treat `applicant_business_name` as the contractor-equivalent field, not a guaranteed GC name.

---

## 3. Other cities — portal-only / no API (blockers)

| Jurisdiction | What exists | API? | Evidence / notes |
|---|---|---|---|
| **Albany (current)** | Tyler **EnerGov Citizen Self-Service** portal ("Citizen's Self-Service Portal", Buildings & Regulatory Compliance) — search by address, record attachments | **No public API** | City open-data portal **openAlbany (data.albanyny.gov, Socrata) is offline / NXDOMAIN** (BetaNYC audit, checked 2026-11-05; reported offline since ~mid-Jan 2026). Only live permit source is the EnerGov portal. Historical Socrata archive `kb9s-4gzd` is in §1. |
| **Yonkers** | Dept. of Housing & Buildings filings via **CitySquared** (online filing; one directory also lists Yonkers under Accela — conflicting third-party claims, city pages point to CitySquared) | **No public API found** | No open-data portal found. Portal-only blocker. |
| **Mount Vernon** | **OpenGov / ViewPoint Cloud** portal (`mountvernonny.portal.opengov.com`, `mountvernonny.viewpointcloud.com`) — applications must be submitted electronically through OpenGov; paper not accepted for initial filing | **No public API** | Portal-only blocker (OpenGov public record search is account/web UI, not a bulk API). |
| **New Rochelle** | **CitySquared** — building, plumbing and electrical applications filed online in CitySquared | **No public API found** | No open-data permit feed found. Portal-only blocker. |
| **Utica** | **GovWell** Public Service Portal (`app.govwell.com/utica`, launched 2026) — Building Permits tile + a "Public Dashboards" search for Building Permits / Contractor Registration Licenses | **No documented public API** | New portal; dashboard search is web UI. Re-check GovWell for an underlying API later — UNVERIFIED as a feed. |
| **Binghamton** | Office of Building Construction & Code Enforcement, City Hall counter; records held at the office / via FOIL | **No portal API, no open data found** | No online permit search identified in this run. FOIL/paper blocker. |
| **Schenectady** | Online *application forms* (building + electrical permit online forms, inspection-request forms) on city site; applications also by mail/fax; no emailed applications | **No permit database / API** | Forms-only. County explicitly runs no building department and no online permit portal. FOIL for records. |
| **Troy** | PDF applications only (Building Permit Application PDF, Fence, Unified Solar Permit PDF, Demolition) via Bureau of Code Enforcement; "There is no online filing" | **No** | Paper/PDF blocker. |
| **Niagara Falls** | Code Enforcement Dept., City Hall; no online permit database on file (directory verified 2026-09-17: "does not currently list an online permit database — contact the department directly"); online payment only | **No** | Portal-less blocker. (Third-party SEO pages claiming an "online permit portal" for Niagara Falls could not be tied to a real city system — do not rely on them.) |
| **Buffalo suburbs / Erie Co. towns** | Each town/village permits separately (e.g. Amherst, Tonawanda, Cheektowaga) | No feeds found | Buffalo's Socrata feed covers **City of Buffalo only**. |

---

## 4. Counties — verified: no county building-permit feeds

Permitting in New York is municipal. For every county below, the check found GIS/parcel/assessment data only — **no building-permit dataset or API at county level**:

| County | What the county actually publishes | Building permits? |
|---|---|---|
| Westchester | Westchester GeoHub v2 (ArcGIS Hub, `gis.westchestercountyny.gov`, REST at `giswww.westchestergov.com/arcgis/rest/services`) — 91 GIS datasets: parcels, zoning (composite of 43 municipalities), environment. County DPW "Building and Road Permits" = permits for work on/adjacent to **county property only** | **NO** — county itself states most building permits are municipal |
| Nassau | No county permit portal; county website lists the cities/towns/villages that offer local permit info online and tells residents to call their municipality | **NO** — 3 towns (Hempstead, North Hempstead, Oyster Bay), 2 cities, ~64 villages each permit separately (Hempstead & Huntington etc. run OpenGov/eTRAKiT-type portals — portal-only, no bulk API verified) |
| Suffolk | No county permit feed | **NO** — 10 towns + villages permit separately (e.g. Smithtown via CitySquared, Brookhaven Digital Services) — portal-only |
| Erie | Erie County GIS (`erie.gov/gis`) — map-and-download page, not a structured catalog; no county open-data catalog confirmed | **NO** — Buffalo (city) feed is the only Erie County permit feed |
| Monroe | MCGIS Hub (ArcGIS Enterprise Sites, `maps.monroecounty.gov`) — ~77 public feature services, parcels/GIS | **NO** — permits are town/city level ("no single Monroe County permit lookup… handled by the town, not the county"); Rochester city layer is the exception |
| Onondaga | MapSyracuse (county GIS, 90+ layers, parcels) | **NO county feed** — Syracuse city feed (§1, stalled) is the only one; note the exception that **plumbing permits for City of Syracuse properties are issued by Onondaga County**, not the city — and no county plumbing-permit feed was found |

---

## 5. NY State level — data.ny.gov

- **No statewide building-permit dataset exists.** Building permits are kept by each city/town/village; there is no statewide permit search (confirmed by multiple sources in this run).
- What `data.ny.gov` (Socrata) *does* hold under "building permits":
  1. **NYC DOB datasets, federated/mirrored under the same dataset IDs** — e.g. DOB Permit Issuance appears at `https://data.ny.gov/Housing-Development/DOB-Permit-Issuance/ipu4-2q9a/about_data` with the same `ipu4-2q9a` ID and the same SODA endpoint on data.cityofnewyork.us. Same data, not a separate state feed.
  2. **City of Albany Building Permits Issued: 2009–2013 (`kb9s-4gzd`)** — the dead archive in §1, hosted natively on data.ny.gov.
  3. Buffalo's Permits dataset description also surfaces in data.ny.gov browse results (federation), but the canonical endpoint is data.buffalony.gov `9p2d-f3yt`.
- Everything else tagged "permit" on data.ny.gov is environmental / DEC / DOT / film / cannabis etc. — not building permits. **Do not budget a state-level integration; there is nothing to integrate.**

---

## 6. Contractor-name findings (summary flag table)

| Feed | Contractor/applicant names published? | Exact field(s) |
|---|---|---|
| NYC `rbx6-tga4` (current) | **YES** | `applicant_business_name`, `applicant_first_name/last_name`, `applicant_license`, `permittee_s_license_type`; `owner_name`, `owner_business_name` |
| NYC `ipu4-2q9a` (BIS legacy) | **YES — incl. phone** | `permittee_s_business_name`, `permittee_s_first_name/last_name`, `permittee_s_phone__`, `permittee_s_license__`, `superintendent_business_name`, `site_safety_mgr_business_name` |
| NYC `w9ak-ipjd` / `ic3t-wcy2` filings | **YES** | `applicant_business_name` / `applicant_s_first_name/last_name`, license fields |
| NYC `dm9a-ab7w` electrical | **YES** | `firm_name`, `applicant_first_name/last_name`, `license_number` |
| NYC `kfp4-dz4h` elevator | **YES** | `applicant_businessname`, `applicant_license_number` |
| Buffalo `9p2d-f3yt` | **YES** | `applicant` (= contractor in practice), `licno`, `lictype` |
| Rochester layer 30 | **YES** | `ContractorName`, `LegacyContractorName` (+ `LegalOwner`) |
| Syracuse Permit Requests | **NO** | Only `Owner`; no contractor/applicant field in the 9-field layer |
| Albany archive `kb9s-4gzd` | **YES** (historical) | `contractor`, `owner` |
| All portal-only cities (§3) | N/A — no data access | — |

---

## 7. Build recommendations for the nightly pipeline

1. **Phase 1 (build now):** NYC `rbx6-tga4` + `dm9a-ab7w` (incremental on `issued_date` / `permit_issued_date`), Buffalo `9p2d-f3yt` (incremental on `issued`). Both Socrata, keyless, daily, with contractor names and job value (`estimated_job_costs` / `value`). Filter NYC roofing via `job_description` keywords; HVAC/solar/plumbing via `work_type`.
2. **Phase 1b:** Rochester layer 30 — best upstate schema after Buffalo (valuation + description + `ContractorName` + status), but first re-test connectivity from the production host (this VM was refused by `gis.cityofrochester.gov`; search-indexed live query pages prove the service itself is up and current to 2026-12-15). Use `IssuedDate` + `OBJECTID` paging, maxRecordCount-style ArcGIS pagination.
3. **Backfill/enrichment only:** NYC `ipu4-2q9a` (permittee phone + license history pre-2021), `ic3t-wcy2`/`w9ak-ipjd` filings as an early-signal layer.
4. **Watchlist, do not build:** Syracuse Permit Requests (re-probe monthly; wire only if `Issue_Date` resumes past 2025-08-16 — and note it has no contractor field and lost trade permits in 2021–22, so value is limited even if it resumes). Utica GovWell (watch for a public API).
5. **Skip:** all counties, data.ny.gov as a separate source, Albany/Schenectady/Troy/Niagara Falls/Binghamton/Yonkers/Mount Vernon/New Rochelle until/unless they publish an API — these are FOIL/manual markets, not feed markets.

## 8. Verification log & caveats

- Live Socrata calls made 2026-12-29 for: `ipu4-2q9a`, `rbx6-tga4`, `w9ak-ipjd`, `ic3t-wcy2`, `dm9a-ab7w`, `kfp4-dz4h` (NYC), `9p2d-f3yt` (Buffalo), `kb9s-4gzd` (Albany/data.ny.gov) — columns.json, `count(*)`, `$limit=1` samples, and `max()` date probes as noted.
- Live ArcGIS calls made 2026-12-29 for: Syracuse `Permit_Requests` (count 47,902; max Issue_Date 2025-08-16), Syracuse `Building_Permits` (23,603), Rochester `AllBuildingPermitsFinalV4` (2,198).
- Rochester BuildingBlocks layer 30: direct query from this VM failed (host closed connection; browser fetch failed) — **not retried** per run policy. Fields/samples are from the City of Rochester's own query-result pages indexed by search (records dated Dec 2026). Its total count is therefore UNVERIFIED in this run.
- Buffalo dataset description gives conflicting start dates (1/2/2000 in the current metadata description vs 1/2/2007 in older portal text) — reported as-is.
- License terms: Socrata dataset metadata for NYC datasets carries no explicit license field; NYC Open Data is published under the NYC Open Data Law (Local Law 11 of 2012) / NYC Open Data Terms of Use. Buffalo views show "Public Domain U.S. Government". Verify terms before commercial redistribution.
- No accounts were created and no API keys were requested for this research.
