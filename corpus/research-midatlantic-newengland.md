# Permit Open-Data Feeds — Mid-Atlantic & New England (Lead Central Expansion)

**Scope:** NJ, MA, RI, PA, DE, MD, DC, ME, VT, NH — programmatic building-permit feeds for the Lead Central nightly pipeline (issued permits → filtered lead digests for roofing, HVAC, solar, plumbing contractors).
**Method:** Candidates found via web search, then the actual API/service pages were opened and read (Socrata resource endpoints, CKAN datastore API, ArcGIS REST `?f=pjson` and `returnCountOnly` queries). Live verifications were page crawls on **2026-12-29 (~17:02–17:05 UTC)**. Anything not opened is labeled **UNVERIFIED**. No accounts were created and no API keys were requested.
**Status key:** VERIFIED = the actual endpoint/service page was opened and its schema/count read. UNVERIFIED = secondary sources only.

## Executive summary

| State | Best verified feed(s) | Contractor names? | Verdict |
|---|---|---|---|
| NJ | NJ DCA state feed (Socrata) — municipal-level only | **NO** (no address/owner/contractor at all) | Weak — volume signal only |
| MA | Boston (CKAN), Cambridge (Socrata), Somerville (Socrata), Worcester (ArcGIS) | YES Cambridge/Worcester; applicant-only Boston/Somerville | Strong |
| RI | Providence (Socrata) — **dead since Jan 2020** | YES (in the dead feed) | No live feed |
| PA | Philadelphia (CARTO SQL), Pittsburgh (CKAN) | **YES** both | Flagship |
| DE | None found anywhere | — | No feed |
| MD | MD State HB1193 (Socrata), Baltimore (ArcGIS), Montgomery Co. (Socrata), Prince George's Co. (Socrata) | **NO** everywhere | Strong volume, no contractor names |
| DC | Building Permits (ArcGIS, FEEDS/DCRA, per-year layers) | PARTIAL (`PERMIT_APPLICANT`, `OWNER_NAME`) | Flagship |
| ME | None (LUPC land-use layer only, 278 records) | Applicant only (LUPC `Permittee`) | No feed |
| VT | None (Burlington Hub datasets UNVERIFIED) | Unknown | No verified feed |
| NH | None | — | No feed |

**Ingestion priority:** 1) Philadelphia CARTO · 2) DC FEEDS/DCRA · 3) Boston CKAN · 4) Cambridge Socrata · 5) Pittsburgh CKAN · 6) Baltimore ArcGIS · 7) MD HB1193 Socrata · 8) Montgomery Co. + Prince George's Co. Socrata · 9) Somerville Socrata · 10) Worcester ArcGIS.

---

## New Jersey

| Jurisdiction | Platform | Endpoint / service URL | API key | Volume / history | Cadence | Key fields | Contractor names | License | Status |
|---|---|---|---|---|---|---|---|---|---|
| NJ DCA (statewide) | Socrata (data.nj.gov) | Dataset `w9se-dmra` — "NJ Construction Permit Data" (`https://data.nj.gov/resource/w9se-dmra.json`) | No | **2,676,916** records (live count); from 2021-07-01; data purged after 60 months | Monthly collection (municipalities report monthly, N.J.A.C. 5:23-4.5(d)) | comu, muniname, county, block, lot, permitno, permitdate, certdate, permittype/permittypedesc (e.g. "Alteration"), fees (buildfee/plumbfee/electfee/firefee/totalfee), constcost, squarefeet, usegroup | **NO** — publisher states explicitly: "We do not get property address, geocoding, owner names, type of work." No street address, no contractor, no work description | See data.nj.gov dataset terms | VERIFIED (count + sample + dataset description) |

**Portal-only blockers (NJ):**
- **Newark** — no public online permit search; FastTrackGov portal is apply/pay/inspections only, login-gated. Fallback: state feed filtered `muniname=NEWARK` (block/lot only).
- **Jersey City** — customer portal at jcnj.org/permitportal (HEDC); public search without account, no open-data API. ⚠️ Anomaly: the state file reportedly held only 7 Jersey City permits for 2024 and none later (vs 5,939 in 2022) — Jersey City's reporting into the DCA feed appears broken/thin recently (secondary source, buildingpermithistory.com).
- **Hoboken** — SDL Portal (account required); no municipal permit file. State feed is the only programmatic route.
- **Princeton** — OpenGov/ViewPoint Cloud (princetonnj.viewpointcloud.com); building permits reportedly still paper/UCC forms. No API.

**NJ verdict:** The state feed is real and huge but has **no street address** — it cannot drive address-level lead digests. Useful only as a municipal volume/heat signal (block/lot + permit type + construction cost).

---

## Massachusetts

| Jurisdiction | Platform | Endpoint / service URL | API key | Volume / history | Cadence | Key fields | Contractor names | License | Status |
|---|---|---|---|---|---|---|---|---|---|
| Boston | CKAN (Analyze Boston, data.boston.gov) | Dataset "Approved Building Permits", package `cd1ec3ff-6ebf-4a65-af68-8329eceab740`, datastore resource `6ddcd912-32a0-43df-9908-63574f8c7e77` (datastore_search API) | No | **673,700** records (live datastore total); issued permits from 2009-01-09; excludes denied/void/revoked | Daily (R/P1D; resource modified 2026-12-29) | permitnumber, worktype, permittypedescr, description, comments, applicant, declared_valuation (text currency, e.g. "[amount]" — parse), total_fees, issued_date, expiration_date, status, occupancytype, sq_feet, address, city, zip, ward, property_id, parcel_id, lat/lon | **PARTIAL** — `applicant` only (sample was a personal name); no dedicated contractor-company field | ODC PDDL | VERIFIED |
| Cambridge — Addition/Alteration | Socrata (data.cambridgema.gov) | `qu2z-8suj` | No | **14,543** (live count) | Portal updated 2026-12-28 | full_address, issue_date, applicant_submit_date, status, applicant_name, licensed_name, firm_name, building_cost / electrical_cost / plumbing_cost / gas_cost / hvac_cost / total_cost (trade-level cost splits), detailed_description_of_work, permit_type, mbl, lat/lon | **YES** — `licensed_name`, `firm_name`, `applicant_name` | See portal terms | VERIFIED |
| Cambridge — New Building | Socrata | `9qm7-wbdc` | No | Count not taken (sample verified) | — | full_address, issue_date, licensed_name, license_number (e.g. "CS-098187"), licensed_class ("Construction Supervisor"), applicant_name, building_cost + trade costs, total_cost_of_construction, description_of_work, permit_type | **YES** — `licensed_name` + license number/class | See portal terms | VERIFIED (sample) |
| Somerville | Socrata (data.somervillema.gov) | "Applications for Permits and Licenses" `nneb-s3f7` | No | **106,608** (live count); applications since 2014 (~90% of city applications via CitizenServe) | Daily refresh | application_id/number, application_category/type/subtype, status, file_number, department, project_description_or_business_name, issue_date, expiration_date, application_amount, amount_paid, application_address, parcel_number, lat/lon, applicant_company_name | **PARTIAL** — `applicant_company_name` only; dataset is licensing-heavy — filter `application_category='Permitting'` / building types | See portal terms | VERIFIED |
| Worcester | ArcGIS Hub (opendata.worcesterma.gov) | Per-trade FeatureServices on `services1.arcgis.com/j8dqo2DJE7mVUBU1/arcgis/rest/services/`: `Building_Permits/FeatureServer`, `Electrical_Permits/FeatureServer`, `Gas_Permits/FeatureServer` (also Plumbing/Mechanical per secondary sources) | No | Per-layer counts **not obtained — do not estimate** | — | Per Hub metadata: Record #, Record Type, Permit For, Date Submitted, Record Status, Address, MBL, Permit/Licenses Issued Date, Occupancy Type, **Contractor Name**. No job value / no work description in building layer (secondary) | **YES** — "Contractor Name: Contractor assigned to the work" (Hub metadata) | Free distribution with attribution/metadata preserved (city disclaimer) | VERIFIED (service existence + metadata via Hub search API); counts not taken |

**Portal-only blockers (MA):**
- **Springfield** — OpenGov portal (springfieldma.portal.opengov.com), apply/lookup only; no open-data feed found.
- **Lowell** — Tyler Munis Citizen Self Service (registered user + Contractor/Customer ID required); new construction and remodel applications must be filed in person. No feed. (City council voted Oct 2026 to request a real-time permit search system — does not exist yet.)
- **Cambridge extras (UNVERIFIED IDs):** a "Building Permits Short Form" dataset (`ex75-8iwq`, from July 2026 per dataset notes) and separate demolition/electrical/roof/siding/solar datasets exist on the portal; not all IDs verified.
- **MA state:** no statewide permit database exists.

**MA verdict:** Strongest New England state. Cambridge is the standout for trade targeting — trade-level cost splits (hvac_cost, plumbing_cost) plus licensed contractor name/firm. Boston gives deep history (2009+) and daily updates but only an applicant name.

---

## Rhode Island

| Jurisdiction | Platform | Endpoint / service URL | API key | Volume / history | Cadence | Key fields | Contractor names | License | Status |
|---|---|---|---|---|---|---|---|---|---|
| Providence | Socrata (data.providenceri.gov) | `ufmm-rbej` — Dept. of Inspection and Standards Permits (BLDS / permitdata.org format) | No | **80,874** (live count) — **but data ends Jan 2020** (portal: data through 2018-09-18, last updated 2020-01-24) | **Dead** | permitnum, permittype, permittypemapped, pin, originaladdress1/city/state/zip, description, estprojectcost, applieddate, issueddate, statuscurrent, permitclass, workclass, totalsqft, contractorfullname, contractorcompanyname, contractorlicnum, contractorstatelic, geocoded_column | **YES** — `contractorfullname`, `contractorcompanyname`, `contractorlicnum` (in the dead feed) | See portal terms | VERIFIED (live count + sample; staleness confirmed) |

**Portal-only blockers (RI):**
- **Providence (current)** — permitting now runs on OpenGov/ViewPoint (providenceri.portal.opengov.com); no API. The rich Socrata schema is historical only.
- **RI state (data.ri.gov)** — no building-permit dataset found; data.ri.gov is a transparency/financial portal. A Socrata catalog query for the domain returned HTTP 404. Absence is UNVERIFIED (searched, not proven).

**RI verdict:** No live programmatic feed. Providence's dead dataset is still useful as a historical contractor roster for the city (contractor names + license numbers through 2019).

---

## Pennsylvania

| Jurisdiction | Platform | Endpoint / service URL | API key | Volume / history | Cadence | Key fields | Contractor names | License | Status |
|---|---|---|---|---|---|---|---|---|---|
| Philadelphia | CARTO SQL API (OpenDataPhilly / L&I) | `https://phl.carto.com/api/v2/sql?q=SELECT … FROM permits` | No | **947,432** (live count); 2007–present | Daily (R/P1D) | permitnumber, permittype, permitdescription, commercialorresidential, typeofwork, approvedscopeofwork, permitissuedate, status, applicanttype, contractorname, contractoraddress1/2/city/state/zip, opa_owner, address, zip, censustract, council_district, opa_account_num, parcel_id_num, geocode_x/y, mostrecentinsp, permitcompleteddate. **No declared valuation field** in the permits table | **YES** — `contractorname` + full contractor address | City of Philadelphia License | VERIFIED |
| Philadelphia — Permit Contractors (bonus) | ArcGIS FeatureServer | `https://services.arcgis.com/fLeGjb7u4uXqeF9q/arcgis/rest/services/PERMIT_CONTRACTORS/FeatureServer/0` | No | **396,556** (live returnCountOnly) | — | Contractor roster layer (companion to permits table) | **YES** (contractor roster) | City of Philadelphia License | VERIFIED |
| Pittsburgh | CKAN (WPRDC, data.wprdc.org) | Package `pli-permits`, datastore resource `f4d1177a-f597-4c32-8cbf-7885f56253f6` | No | **67,910** (live datastore total; ETL updated 2026-12-29); issued from 2019-06-01; 2012+ history in a separate archive dataset | Daily | permit_id, permit_type, owner_name (redacted for owner-occupied; currently partially missing), contractor_name, work_description, work_type, commercial_or_residential, total_project_value, issue_date, parcel_num, address, lat/lon, council_district, neighborhood, ward, zip_code, status | **YES** — `contractor_name` ("the business/entity performing the work"; individual names removed) | CC BY | VERIFIED |
| Allentown | ArcGIS Hub (city-rtk-allentownpa.hub.arcgis.com) | "Right-to-Know Data Hub" (launched Feb 2026) with a City Building Permits app; a secondary source describes an "EnerGov Building Permits Current" FeatureServer with Dec 2026 permits | No | Not counted | — | Not read | Unknown | — | **UNVERIFIED** — direct service URL not opened; promising lead |

**Portal-only blockers (PA):**
- **Erie** — no open-data permit feed surfaced in searches.
- **Pittsburgh caveat:** plumbing permits are **not** in the WPRDC file (Allegheny County Health Dept. issues them). From June 2024, building permits also appear as permit_type "Building & Development Application" (BDA) — include both types in filters.

**PA verdict:** Philadelphia is the flagship feed of the whole survey — ~950k permits since 2007, daily, contractor name + address, free SQL API. Pittsburgh is a clean second (CC BY, contractor company names, project values).

---

## Delaware

| Jurisdiction | Platform | Endpoint / service URL | API key | Volume / history | Cadence | Key fields | Contractor names | License | Status |
|---|---|---|---|---|---|---|---|---|---|
| DE state | Socrata (data.delaware.gov) | Catalog query `domains=data.delaware.gov&q=building permit` → **resultSetSize: 0** | — | None | — | — | — | — | VERIFIED EMPTY |

**Portal-only blockers (DE):**
- **Wilmington** — permits via Dept. of Land Use and Planning; tested trade licenses; no open-data feed found.
- **New Castle County** — eServices/eApply + ePlans (ProjectDox, eplans.nccde.org); status lookup at inspections.newcastlede.gov; "Permit Endorsed Contractor License" required. No API/feed.
- **Dover** — none found (UNVERIFIED absence).
- Structural note: Delaware has no statewide building code; each county/town adopts its own — permitting is fragmented by design.

**DE verdict:** The sparsest state in scope. **No programmatic permit feed verified anywhere in Delaware.**

---

## Maryland

| Jurisdiction | Platform | Endpoint / service URL | API key | Volume / history | Cadence | Key fields | Contractor names | License | Status |
|---|---|---|---|---|---|---|---|---|---|
| MD State — HB1193 Statewide Building Permit Data | Socrata (opendata.maryland.gov) | `bjy7-trsw` (MD Dept. of Planning, SBPRS) | No | **113,313** (live count); permits from **2025-01-01 only**; 13 reporting jurisdictions in the Dec 2026 release (mandated counties >150k pop.: Anne Arundel, Baltimore City, Baltimore, Charles, Frederick, Harford, Howard, Montgomery, Prince George's + municipalities incl. Gaithersburg) | Monthly (published 2026-11-23, updated 2026-11-24) | county, full_jurisdiction, acctid (SDAT parcel), permit_no, permit_issue_date, permit_status, permit_type (New Construction / AAR), permit_class (Residential/Nonresidential), building_use, job_cost_amt, job_cost_range, desc_work, unit_count, total_sqft, bedrooms/bathrooms, water/sewer, site_address (full street address) | **NO** — no contractor/applicant field | Public Domain | VERIFIED |
| Baltimore City | ArcGIS FeatureServer (Open Baltimore) | `https://baltegis.baltimorecity.gov/mapping/rest/services/Housing/DHCD_Open_Baltimore_Datasets/FeatureServer/3` ("Building Permits", Housing and Building Permits 2019–Present, Hub item `189e6d1c65df4e13b38c0027cee574f6_0`) | No | **300,393** (live count); 2019–present | Daily (secondary sources) | CaseNumber, Description, ExpirationDate, IssuedDate, Address, BLOCKLOT, ExistingUse, ProposedUse, csm_projname, prc_block_no, prc_lot, Neighborhood, Cost, Council_District, HousingMarketTypology2017, IsPermitModification, PermitName | **NO** — no contractor/applicant field; also no status field | See Open Baltimore terms | VERIFIED (full field list read from `?f=pjson`) |
| Montgomery County — Residential | Socrata (data.montgomerycountymd.gov) | `m88u-pqki` | No | **55,274** (live count); issued since 2000 per portal text | Daily | permitno, status, street address parts (stno/street), city, zip, addeddate, issueddate, finaleddate, building area, declaredvaluation, work type/use, description (20 cols) | **NO** — county does not publish applicant/owner/contractor names | Public Domain | VERIFIED |
| Montgomery County — Commercial | Socrata | `i26v-w6bd` | No | **15,866** (live count) | Daily | Same schema family as residential | **NO** | Public Domain | VERIFIED |
| Prince George's County | Socrata (data.princegeorgescountymd.gov) | "Residential and Commercial Permits" `weik-ttee` | No | **461,634** (live count) | See caveat | permit_category, county_agency, permit_case_id, permit_case_year, permit_type (e.g. "SGU - (New Single Family)"), case_name, street_address, city, zip_code, permit_issuance_date, expected_construction_cost, location | **NO** — no contractor field | See portal terms | VERIFIED (count + sample) |

**Portal-only blockers / caveats (MD):**
- **Prince George's County currency caveat:** the legacy Socrata file is strongest through Apr 2023. Post-2023-05-01 permits live in the Momentum system (Permit LookSee / Property Explorer — portal-only); a separate "site road permits since May 1, 2023" dataset exists (updated 2025-07-29). Aggregators claim rows through Dec 2026, but the county's Momentum-era open coverage is fragmented — validate recency before relying on it nightly.
- **Baltimore City** permitting system is Accela Citizen Access (since early 2025; new prefixes BRCM/BCCM) — the ArcGIS open layer above is the programmatic route.
- **Annapolis** — eTRAKiT portal (etrakit.annapolis.gov), no API. Annapolis-area permits surface indirectly in the HB1193 state feed via Anne Arundel reporting.
- **Frederick (city)** — OpenGov portal (frederickmd.portal.opengov.com) for post-2023-12-11 permits; historical data via OpenGov Reporting & Transparency. No API. **Frederick County** — lookup-record portal only. Both report into HB1193.
- Montgomery County also publishes separate electrical, mechanical, demolition, fence and sign permit datasets (IDs not all verified).

**MD verdict:** Excellent address-level volume with job costs and work descriptions — but **no contractor names anywhere in Maryland**. Lead Central gets the *where/what/when* in MD, never the *who*. The HB1193 state feed (2025+, monthly, growing jurisdiction list) is the strategic backbone; Baltimore + the two county Socrata feeds give daily cadence.

---

## District of Columbia

| Jurisdiction | Platform | Endpoint / service URL | API key | Volume / history | Cadence | Key fields | Contractor names | License | Status |
|---|---|---|---|---|---|---|---|---|---|
| DC Building Permits (Dept. of Buildings, ex-DCRA) | ArcGIS FeatureServer (Open Data DC) | `https://maps2.dcgis.dc.gov/dcgis/rest/services/FEEDS/DCRA/FeatureServer` — **one layer per year + rolling layer**: layer 4 = Last 30 Days, 18 = 2026, 17 = 2025, 16 = 2024, 15 = 2023, 14 = 2022, 3 = 2021, 2 = 2020, layers back to 2009 | No | Layer 4 (Last 30 Days): **3,303** (live count); Layer 17 (2025): **50,086** (live count); history to 2009. MaxRecordCount 2000 — page with resultOffset | Rolling (last-30-days layer) | DCRAINTERNALNUMBER, ISSUE_DATE, PERMIT_ID, PERMIT_TYPE_NAME, PERMIT_SUBTYPE_NAME, PERMIT_CATEGORY_NAME, APPLICATION_STATUS_NAME, FULL_ADDRESS, DESC_OF_WORK, SSL, ZONING, PERMIT_APPLICANT, FEE_TYPE, FEES_PAID, OWNER_NAME, CITY, STATE, ZIPCODE, LATITUDE/LONGITUDE, XCOORD/YCOORD, MARADDRESSREPOSITORYID | **PARTIAL** — `PERMIT_APPLICANT` is published (often the contractor/expediter of record) + `OWNER_NAME`; **no field literally named "contractor"**, and **no estimated construction value** (fees only, `FEES_PAID`). Some records geocode to 0,0 | CC BY 4.0 | VERIFIED (layer schema + counts) |

**⚠️ Trap — "Construction Permits" ≠ building permits in DC:** DC's "Construction Permits" datasets are **DDOT public-space permits** (service `FEEDS/DDOT` — moving trucks, roll-off containers, staging, cranes, reserved parking). Do **not** ingest them as building permits. The correct feed is "Building Permits" under `FEEDS/DCRA`.

**DC verdict:** Flagship feed. Poll layer 4 (Last 30 Days) nightly; backfill from the per-year layers. Applicant names are usable for contractor targeting with the caveat that they are often expediters.

---

## Maine

| Jurisdiction | Platform | Endpoint / service URL | API key | Volume / history | Cadence | Key fields | Contractor names | License | Status |
|---|---|---|---|---|---|---|---|---|---|
| ME LUPC (unorganized territories only) | ArcGIS MapServer (gis.maine.gov) | `https://gis.maine.gov/mapservices/rest/services/lupc/LUPC_Permit_Report/MapServer/0` | No | **278** (live count) | — | Application_Number, Tracking_Number, Town, County, Waterbody, Permittee, Staff, Description, Decision_Date, Logged_Date, Status | **PARTIAL** — `Permittee` = applicant, not contractor | See gis.maine.gov terms | VERIFIED — but land-use permits for unorganized territories only; **not municipal building permits** |

**Portal-only blockers (ME):**
- **Portland** — Tyler EnerGov Citizen Self Service (css.portlandmaine.gov) since 2018; applications only through CSS; public "Search Public Records" by address (Mar 2018–present; 2000–Feb 2018 via Parcels Website by Chart-Block-Lot; pre-2000 microfiche). From 2026-01-12, CSS accounts must link a Tyler Community Access ID. **No open-data API/FeatureServer for Portland permits found.** Portland's ArcGIS presence is parcels/site-plan maps only.
- **Bangor** — paper/PDF only. Code Enforcement Division, City Hall, 73 Harlow Street; official Applications & Forms pages list PDF forms only; independent directories concur: no online permit portal, no online permit database.
- **Lewiston** — per the city's own permits page: downloadable forms submitted by mail or email ([email]), fee quoted after review, paid by mail or card by phone. **Conflicting secondary claim (UNVERIFIED):** MuniMCP lists Lewiston as "Tyler EnerGov, HEALTHY Dec 23, 2026" with recent electrical permits — no EnerGov endpoint was opened; the city's own site still describes form-by-email intake. Do not assert the EnerGov feed exists.
- **Auburn** — Granicus SmartGov portal (no public API). The only ArcGIS permit layer found is a single-month snapshot: `https://services1.arcgis.com/4nU7cbKqLfftauX2/arcgis/rest/services/BuildingPermitsAugust2017/FeatureServer/0` — **43 records, August 2017 only**, dead as a feed.
- **ME state** — data.maine.gov (Socrata) was taken down/dormant years ago; a Socrata catalog query for the domain returned HTTP 404 on 2026-12-29. The **Maine GeoLibrary** (mainegeolibrary-maine.hub.arcgis.com, restored Oct 2026) is a GIS catalog (parcels, boundaries, imagery, structures) — no building-permit layer found. The **2025 Statewide Housing Data Collection** (LD 1184/LD 2079) is an annual survey publishing aggregate unit counts only (7,499 units permitted statewide in 2025) — not address-level, not an API.
- Structural note: no Maine county issues building permits; every city/town code office does, on a patchwork of systems (Vision, iWorq, EnerGov, paper).

**⚠️ False lead excluded:** an ArcGIS org (`services.arcgis.com/v400IkDOw1ad7Yad`) hosts "Building Permits" layers with a full BLDS schema (contractorcompanyname, estprojectcost, …) that surfaces in Maine searches — its schema contains `jurisdiction_inout_ral` ("Jurisdiction In Raleigh"). **That is Raleigh, NC data, not Portland, ME.** Do not ingest it as Maine.

**ME verdict:** No nightly-programmable permit feed verified anywhere in Maine. Portland's EnerGov CSS record search is the only web-searchable current source, and it has no API.

---

## Vermont

| Jurisdiction | Platform | Endpoint / service URL | API key | Volume / history | Cadence | Key fields | Contractor names | License | Status |
|---|---|---|---|---|---|---|---|---|---|
| VT state | Socrata (data.vermont.gov) | Catalog query `domains=data.vermont.gov&q=permit` → **resultSetSize: 0** | — | None | — | — | — | — | VERIFIED EMPTY for "permit" |
| Burlington | ArcGIS Hub (BTVstat Data Hub) + OpenGov | Hub lists "OpenGov Fire Building and Trades Applications and Permits" and "OpenGov Zoning and Zoning Certificates of Occupancy Application & Permits" datasets (updated 2026-04-28 per a Hub mirror listing) | No | Not counted | — | Not read | Unknown | — | **UNVERIFIED** — datasets seen only via a third-party Hub mirror (getmainbase.com); the actual Hub service pages were not opened |

**Portal-only blockers (VT):**
- **Burlington** — permitting runs on **OpenGov** (burlingtonvt.gov/dpi: "The City of Burlington utilizes OpenGov for its permitting and inspections records"; account required to apply). A public web listing of zoning permit applications exists on the city site (Record No., Application Date, Type, Street Address, Description, Status — HTML listing, not an API). If the BTVstat Hub datasets above verify, they would be the programmatic route — **verify before building on them**.
- **Montpelier** — **SmartGov** public portal (ci-montpelier-vt.smartgovcommunity.com): past permits searchable by parcel number, address, or owner (secondary source). No online application portal; applications via the city's Development Application form. A secondary source also mentions a city spreadsheet of the prior week's issued permits — UNVERIFIED.
- **Rutland (city)** — **GovPilot** online forms (eforms-main.govpilot.com/VT/rutlandcityvt) since 2023; no paper applications; no public API. **Rutland County** has no county permit office and **no online permit search** — records held by VT Dept. of Public Safety, Division of Fire Safety (Rutland Regional Office).
- **VT state structure** — Vermont has **no statewide building code for most private construction** and no county permit offices. The Division of Fire Safety issues construction/electrical/plumbing permits for **public buildings** via fillable PDF forms mailed to regional offices (cooperative inspection agreements exist with ~11 municipalities incl. Burlington, Montpelier, Barre, Brattleboro). **Act 250** (act250.vermont.gov) is a searchable land-use permit database for larger developments — web search UI, not a building-permit API.
- **VT Open Geodata Portal** (geodata.vermont.gov, VCGI, ArcGIS-based) — parcels, imagery, lidar, boundaries; **no building-permit layer found**.

**VT verdict:** No verified programmatic building-permit feed. Burlington's Hub datasets are the only lead worth a follow-up verification; everything else is OpenGov/SmartGov/GovPilot portal-only or paper/PDF.

---

## New Hampshire

| Jurisdiction | Platform | Endpoint / service URL | API key | Volume / history | Cadence | Key fields | Contractor names | License | Status |
|---|---|---|---|---|---|---|---|---|---|
| NH state / NH GRANIT | ArcGIS Hub (NH Geodata Portal, nhgeodata.unh.edu) | GIS clearinghouse — boundaries, environment, transportation, parcels | — | No building-permit layer found | — | — | — | — | Searched — no permit dataset (absence UNVERIFIED) |

**Portal-only / paper blockers (NH):**
- **Manchester** (largest NH city) — **no online permit portal at all.** Building Regulations division of Planning & Community Development, One City Hall Plaza. Applications are PDF forms on manchesternh.gov; per the city's own Permit Applications page, electrical, heating, plumbing, elevator and sign applications "must be printed, signed and submitted … by mail … We do not currently accept applications electronically." Permit records via the department or an RSA 91-A records request. No public permit search.
- **Nashua** — **no portal.** Building Safety Department, 229 Main Street. Applications on paper (one paper + one electronic plan set) by post, drop box, or in person; commercial submittals may be emailed to [email] with a paper set delivered. No online permit search.
- **Concord** — **Tyler EnerGov Citizen Self Service** (egselfservice.concordnh.gov). Paper applications no longer accepted; public permit search exists inside the portal. Portal-only, no API.
- **Portsmouth** — **OpenGov / ViewPoint Cloud** (portsmouthnh.portal.opengov.com) for all Inspection Department permits since 2019; applications accepted only online. Portal-only, no API.
- **NH state structure** — no statewide building-permit database and no county permit issuance; each municipality enforces (or not) under RSA 155-A. Only **31 of 234** NH cities/towns list any online permit portal at all (Sept 2026 directory count); the rest are email/mail/counter. NHDES publishes an ArcGIS MapServer for **Alteration of Terrain** permits (`gis.des.nh.gov` Projects_LRM service) — environmental land-disturbance permits for large projects, **not building permits** (niche signal only, analogous to ME LUPC).

**NH verdict:** No programmatic building-permit feed verified anywhere in New Hampshire. The two largest cities (Manchester, Nashua) are paper-based; Concord and Portsmouth are portal-only.

---

## Contractor-name findings (critical flag — summary)

| Finding | Jurisdictions |
|---|---|
| **YES — dedicated contractor fields** | Philadelphia (`contractorname`, `contractoraddress1…` + a 396,556-row Permit Contractors layer) · Pittsburgh (`contractor_name`, company/entity) · Cambridge (`licensed_name`, `firm_name`, `applicant_name`, + license number/class) · Worcester ("Contractor Name" per Hub metadata) · Providence (`contractorfullname`, `contractorcompanyname`, `contractorlicnum`) — **feed dead since Jan 2020** |
| **PARTIAL — applicant only** | Boston (`applicant`) · DC (`PERMIT_APPLICANT` + `OWNER_NAME`; no "contractor" field, no valuation) · Somerville (`applicant_company_name`) · ME LUPC (`Permittee`, land-use only) |
| **NO contractor/applicant names** | NJ DCA state feed (explicitly: no address, owner, or work type either) · Baltimore City (no contractor/applicant/status field) · Montgomery Co. MD (names not published) · Prince George's Co. MD · MD State HB1193 · VT (nothing verified) · NH (nothing) · DE (nothing) |

## Cross-cutting notes for the pipeline

1. **Two flagship feeds** (Philadelphia CARTO, DC ArcGIS) cover the southern end with daily/rolling cadence and applicant/contractor data. **New England's value concentrates in MA** (Boston/Cambridge/Somerville/Worcester).
2. **Maryland is high-volume, zero-contractor**: design MD digests around address + work type + job cost, not contractor identity.
3. **Dead/stale traps:** Providence Socrata (ends Jan 2020), Auburn ME ArcGIS (Aug 2017 snapshot), PG County MD legacy file (Momentum-era fragmentation), Jersey City's thin reporting into the NJ state feed.
4. **Mislabel traps:** DC "Construction Permits" = DDOT public-space permits (exclude); the "Maine" BLDS ArcGIS layers in search results are Raleigh, NC.
5. **Northern New England (ME/VT/NH) has no nightly feed at all** — coverage there would require portal scraping (Portland ME EnerGov CSS, Portsmouth NH OpenGov, Burlington VT OpenGov — all ToS/account-sensitive) or records requests. Recommend deprioritizing ME/VT/NH for the API pipeline and revisiting Burlington's Hub datasets with a direct verification pass.
6. **No API keys were needed** for any verified feed above; all endpoints answered anonymously. (Socrata app tokens would only raise rate limits if Lead Central later chooses to register one — not done here.)
