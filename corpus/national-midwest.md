# Lead Central — Midwest Permit Feed Map (MN · WI · IA · MO · IN · KY)

**Built:** 2026-12-29 · **Scope:** MN (deep), WI, IA, MO, IN, KY (survey+).
**Method:** Same standard as the Eastern Seaboard map — every VERIFIED claim had its actual API queried live on 2026-12-29 (Socrata `count(*)` + sample rows, ArcGIS `?f=pjson` / `returnCountOnly` / min-max statistics, CKAN `datastore_search` / SQL counts). Claims resting only on search extracts are tagged **VERIFIED (SEARCH)**. No accounts, no API keys — no verified feed below requires a key.
**Lead-grade test:** street address **AND** some contractor/applicant identity in the same feed.
**Concentration (CBP 2023, NAICS 236118+238 total; trade subset 238160/238220/238210):** MN 14,434 (trade 3,880) · WI 12,242 (3,902) · IN 12,147 (3,888) · MO 11,755 (3,700) · IA 7,163 (2,299) · KY 6,684 (2,532).

---

## 1. Ranked shortlist — what to build first

| # | Feed | Why |
|---|---|---|
| 1 | **Minneapolis, MN — CCS_Permits** (ArcGIS) | 405,276 records, live (newest issueDate 2026-12-27), `applicantName` = contractor on trade rows, `permit_Value`, full trade split (Plumbing/Mechanical/Building/Wrecking). Existing ArcGIS pattern. CC0 per portal. The flagship Midwest feed. |
| 2 | **Louisville, KY — active_construction_permits** (ArcGIS) | 22,117 active permits, live (max ISSUE_DATE 2026-12-29), `CONTRACTOR` populated on 7,959 rows, address + ZIP + `PROJECT_COSTS` + permit/work type. ⚠️ Use THIS service — the better-known `Louisville_Metro_KY_Active_Permits` / `All_Permits_(Historical)` layers are static snapshots ending 2019 (see traps). |
| 3 | **Kansas City, MO — City Issued Permits `w8jz-wjgn`** (Socrata) | 1,543,194 records, live (rows updated 2026-12-29; newest sane issue_date 2026-12-29), address + valuation + permit_type/work_class. **No contractor field** — address/trade/value digests only, or pair with the stale BLDS file (#4) for contractor enrichment. |
| 4 | **Kansas City, MO — Permits CPD `ntw8-aacc`** (Socrata, BLDS) | 681,036 records with `contractorcompanyname` + license # + trade (159,091 rows carry a real contractor name) — but **STALE: max issueddate 2025-05-09**. Backfill/enrichment only until/unless it resumes. |
| 5 | **St. Paul, MN — Approved Building Permits** (ArcGIS) | 317,968 records, richest MN schema (`CONTRACTORNAME` + `CONTRACTORADDRESS` + `EST_VALUE_OF_WORK`) — but **FROZEN 2025-06-30** (PAULIE migration / city security incident). Historical roster + re-probe candidate, not a live feed today. |
| 6 | **Milwaukee, WI — Permit Work Data** (CKAN) | 16,685 records, address + type + cost, CC BY — but **no contractor field** and newest issued date in the datastore is 2026-06-15 despite a 2026-12-29 metadata refresh. Address-only lane; validate cadence at build. |

**Explicitly NOT lead-grade despite appearances:** Louisville Historical (ends 2019) · St. Louis (rich fields, no machine-readable row-level distribution) · Evansville Permit Archives (static, 1999-era sample) · Madison WI / Rochester MN / Cedar Rapids (contractor data exists only in periodic file reports, no API).

---

## 2. Feed tables by state

Columns: Jurisdiction · Platform · Endpoint · Volume/history · Key fields · Contractor names? · License · Status. "Volume" is the live count read on 2026-12-29 unless noted. Key = none for every VERIFIED feed.

### Minnesota — one flagship live, one flagship frozen (CBP 14,434 / trade 3,880)

| Jurisdiction | Platform | Endpoint | Volume | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| **Minneapolis — CCS Permits** | ArcGIS FeatureServer (opendata.minneapolismn.gov) | `https://services.arcgis.com/afSMGVsC7QlRK1kZ/arcgis/rest/services/CCS_Permits/FeatureServer/0` | **405,276**; issueDate **2016-12-01 → 2026-12-27** (live min/max statistics); daily | `Display` (street address, no ZIP — coords present), APN, `permitType` (Res/Commercial/Wrecking/Plumbing/Mechanical/Site), `workType`, status, `permit_Value`, totalFees, comments, issueDate/completeDate | **YES** — `applicantName` (contractor or homeowner; newest rows e.g. "Johnson Plumbing and Heating Co", "Dean's Professional Plumbing Inc") | CC0 (portal-stated, via secondary indexes) | **VERIFIED — LIVE, lead-grade** |
| **St. Paul — Approved Building Permits** | ArcGIS FeatureServer (information.stpaul.gov, owner CityofSaintPaul) | `https://services1.arcgis.com/9meaaHE3uiba0zr8/arcgis/rest/services/Approved_Building_Permits/FeatureServer/0` | **317,968**; ISSUEDATE **2015-06-30 → 2025-06-30**; layer lastEditDate **2025-07-01** — **FROZEN** | ADDRESS, STATUS, ISSUEDATE/EXPIRATIONDATE/FINALDATE, FOLDER_TYPE/SUB_TYPE/WORK_TYPE, FOLDERDESCRIPTION, PIN, lat/lon, PERMITNUMBER, `EST_VALUE_OF_WORK`, STATE_VALUATION | **YES** — `CONTRACTORNAME` + `CONTRACTORADDRESS` (e.g. "SCOTT SPIESS SPIESS PLBG", 493 Bear Ave S) | Not stated on layer | **VERIFIED but STALE** — publishing stopped 2025-06-30; city moved to PAULIE (launched 2025-09-17 after the AMANDA/ECLIPS security incident). Re-probe quarterly |
| St. Paul — Building Permits (subset view) | ArcGIS FeatureServer | `https://services1.arcgis.com/9meaaHE3uiba0zr8/arcgis/rest/services/Building_Permits_/FeatureServer/0` | **86,593**; same 2015-06-30 → 2025-06-30 span, same freeze date | Same schema as Approved (building-permit folder types only) | **YES** — same CONTRACTORNAME/ADDRESS | Not stated | VERIFIED — STALE, subset of the row above; do not double-count |
| St. Paul — Demolition Permits | ArcGIS FeatureServer | `https://services1.arcgis.com/9meaaHE3uiba0zr8/arcgis/rest/services/Permit_Tppe_Demolition_Permit/FeatureServer/0` | **1,086**; to 2025-06-30 | Same schema family, WORK_TYPE Residential/Commercial Demo | YES (same fields) | Not stated | VERIFIED — STALE |
| Rochester | Accela Citizen Access + city file reports (no API) | Citizen Access portal; Building Permit Reports Archive (monthly Detail Report Spreadsheets) | No API count. Secondary count: 30,193 permits issued Oct 2024–Sep 2026 in the city's own reports | Reports list each issued permit and **name a contractor on most permits** (secondary); printed Detail Reports stopped Apr 2026 per city via secondary source | YES (in files only) | — | **VERIFIED (SEARCH)** — NO PROGRAMMATIC FEED; monthly-spreadsheet fallback |
| Duluth | Tyler ePlace portal (ex-eTRAKiT, replaced May 2024) | duluthmn.gov/eplace | — | Portal search by address only; electrical permitting is MN DLI (state), not the city | — | — | **VERIFIED (SEARCH)** — NO PROGRAMMATIC FEED |
| MN state | — | data.mn.gov is not a Socrata domain (catalog query 404); MN Geospatial Commons is a GIS clearinghouse | — | No state-level building-permit dataset found. MN DLI issues electrical permits statewide — its data was not queried in this pass | — | — | NO STATE FEED FOUND (absence UNVERIFIED for DLI) |

**MN verdict: VERIFIED LIVE (lead-grade)** — Minneapolis alone carries the state today. St. Paul is the best frozen feed in the Midwest: build the adapter, run it as backfill, re-probe for a PAULIE-era successor.

### Wisconsin — thin (CBP 12,242 / trade 3,902)

| Jurisdiction | Platform | Endpoint | Volume | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| **Milwaukee — Residential and Commercial Permit Work Data** (`buildingpermits`) | CKAN (data.milwaukee.gov) | package `9bada2e0-fad5-4545-8674-1b2c8c4e9f2f`, datastore resource `828e9630-d7cb-42e4-960e-964eae916397` — `https://data.milwaukee.gov/api/3/action/datastore_search?resource_id=828e9630-d7cb-42e4-960e-964eae916397` | **16,685** (live datastore count); Date Issued **2015-06-10 → 2026-06-15** (live SQL min/max); CKAN metadata_modified **2026-12-29**, stated cadence Monthly | Address (full, with ZIP in string), Record ID, Permit Type (Residential/Commercial Alteration, New Construction…), Status, Date Opened/Issued, Construction Total Cost, Use of Building | **NO** — no contractor/applicant field in the datastore schema | **CC BY** | **VERIFIED — EXISTS, NOT LEAD-GRADE** (no contractor; also a ~6-month issue-date lag behind the metadata refresh — validate cadence at build) |
| Madison | Accela Citizen Access + city Permit Reports (CSV exports, no API) | aca-prod.accela.com/madison; cityofmadison.com Permit Reports page | No API count. Secondary count: permits issued/filed Oct 2024–Sep 2026 in city reports | Reports: permit number, address, job value (building), **contractor**; separate Electrical/Plumbing/HVAC report files; no status column | YES (in files only) | — | **VERIFIED (SEARCH)** — NO PROGRAMMATIC FEED; CSV-report fallback with contractor names |
| Green Bay | City forms + WI DSPS Act 211 eSLA for new homes; online permitting portal for applications | greenbaywi.gov | — | No open-data portal or dataset found; AGOL search returned no city permit service | — | — | **VERIFIED (SEARCH)** — NO PROGRAMMATIC FEED |
| WI state | — | data.wi.gov is not a Socrata domain (catalog query 404); WI DSPS runs credential/license systems, not a permit feed | — | No state-level building-permit dataset found | — | — | NO STATE FEED FOUND |

**WI verdict: EXISTS NOT LEAD-GRADE** — Milwaukee is a live, licensed, address-level feed with no contractor identity. Madison's contractor-bearing reports are files, not an API.

### Iowa — no programmatic feed found (CBP 7,163 / trade 2,299)

| Jurisdiction | Platform | Endpoint | Volume | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| Des Moines | Tyler Customer Self-Service portal | dsm.city Permit and Development Center | — | Secondary research (2026-03): "Des Moines' ArcGIS hub has no permit dataset. Permits are available only through the city's Customer Self Service search portal." AGOL search for a Des Moines permit service returned 0 | — | — | **VERIFIED (SEARCH)** — NO PROGRAMMATIC FEED |
| Cedar Rapids | Accela CSS + Permit Viewer + monthly Excel Permit Reports | cedar-rapids.org Building Services; reports Jan 2013–Sep 2026 | No API count. Secondary count: 15,190 permits Oct 2024–Sep 2026 from the monthly reports | Reports: permit type, number, work class, issue date, status (frozen at report date), address, project, valuation | **NO** — reports explicitly name no contractor (secondary) | — | **VERIFIED (SEARCH)** — NO PROGRAMMATIC FEED; monthly-Excel fallback, not lead-grade |
| Davenport | City electronic permit application system (2024) + E-Plan | davenportiowa.com/build | — | Secondary: "does not currently list an online permit database" (Sep 2026 check); one third-party claims a city "open data permit feed" exists — conflicting, endpoint never surfaced | Unknown | — | **VERIFIED (SEARCH)** — NO PROGRAMMATIC FEED FOUND; third-party feed claim UNVERIFIED |
| IA state | — | data.iowa.gov is not a Socrata domain (catalog query 404); Iowa DIAL Building Code Bureau does state plan review only | — | "Iowa doesn't keep a state file of home permits" (secondary, Dec 2026) | — | — | NO STATE FEED |

**IA verdict: NO PROGRAMMATIC FEED** — blockers: Des Moines CSS portal only · Cedar Rapids Accela + monthly Excel (no contractor) · Davenport application system with no public database. Weakest state in this pass alongside IN.

### Missouri — Kansas City is two feeds, one live one stale (CBP 11,755 / trade 3,700)

| Jurisdiction | Platform | Endpoint | Volume | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| **Kansas City — City Issued Permits** (`w8jz-wjgn`, filtered view of the citywide issued-permits table) | Socrata (data.kcmo.org) | `https://data.kcmo.org/resource/w8jz-wjgn.json` | **1,543,194** (live `count(*)`); rowsUpdatedAt **2026-12-29**; newest sane issue_date **2026-12-29** (⚠️ the raw max(issue_date) is a bad future-dated row, 3036-03-04 — filter at build) | permit_number, application/issue/expiration/finaled dates, square_feet, **valuation**, permit_type (e.g. "CPPU - Plumbing (Residential)"), work_class, permit_status, **main_address_line1/2 (street + city/state/ZIP)**, parcel, zone | **NO** — no contractor/applicant column in the view's field list | SEE_TERMS_OF_USE | **VERIFIED — LIVE, NOT LEAD-GRADE alone** (address + trade + value; no "who") |
| **Kansas City — Permits, CPD Dataset** (`ntw8-aacc`, BLDS) | Socrata | `https://data.kcmo.org/resource/ntw8-aacc.json` | **681,036** (live `count(*)`); issueddate **1991-12-20 → 2025-05-09**; rowsUpdatedAt 2025-05-09 — **STALE** | BLDS: originaladdress1/city/state/zip, description, **estprojectcost**, permitclass/type/workclass (+mapped), status, applied/issued/completed dates | **YES** — `contractorcompanyname`, `contractorlicnum`, `contractorstatelic`, `contractortrade` (+mapped); **159,091 rows** carry a contractor name other than "NULL"/"Needs Contact" (live count) | Portal terms (companion dataset is Public Domain) | **VERIFIED but STALE** — contractor-rich backfill/enrichment for the live view above; do not run as a nightly feed until it resumes |
| Kansas City — CPD Permit Status Changes (`6h9j-mu65`, BLDS companion) | Socrata | `https://data.kcmo.org/resource/6h9j-mu65.json` | **125,199** (live `count(*)`); rowsUpdatedAt **2024-10-11** — **STALE** | permitnum, applied/issued dates, status current/previous (+mapped), comments. No address/contractor in sample rows | NO | Public Domain | VERIFIED — STALE companion; status-history enrichment only |
| St. Louis — Building Permits | City open-data portal (stlouis-mo.gov, custom catalog, dataset id 1) | `https://www.stlouis-mo.gov/data/datasets/dataset.cfm?id=1` | No API count taken — **no machine-readable row-level distribution exists** (see note) | Portal field definitions + secondary reads: AddrNum/address fields, AppDate, IssueDate, **ContrName, ContrNum**, EstProjectCost, description; sibling datasets for Electrical/Mechanical/Plumbing/Demolition/Occupancy permits. Distributions are pre-sliced files (by neighborhood / project type / ward / year / last 30 days) | **YES (in the underlying file)** — ContrName + ContrNum | City terms | **VERIFIED (SEARCH) — EXISTS, NOT PROGRAMMATICALLY LEAD-GRADE**: a portal mirror that fetched the dataset page directly (2026-12-12) records it as the one dataset on the portal with no machine-readable distribution; row-level data is not API-served. browser.open failed at tool level in this pass, so the distribution list itself is UNVERIFIED by direct read |
| Springfield | eCity portal + Avolve ProjectDox ePlans | springfieldmo.gov / eCity | — | Portal lookup by record only; no open-data permit dataset found; AGOL search returned no city permit service | — | — | **VERIFIED (SEARCH)** — NO PROGRAMMATIC FEED |
| Columbia | Tyler EnerGov CSS + city GIS layer | energov.como.gov CSS; "Building Permit Application Status" GIS layer behind the Development Permits Viewer | No count — the city GIS host did not answer queries from the research VM and no AGOL item matched | Secondary: GIS layer updated nightly, queryable by address/parcel; CSS search by address/permit/parcel without login | **NO** — "the city's permit layer names no contractor on permits issued since its 2018 system change" (secondary) | — | **VERIFIED (SEARCH)** for the portal/blocker; the GIS layer itself is **UNVERIFIED** (endpoint not extracted) — top MO follow-up |
| MO state | Socrata (data.mo.gov) | catalog query `q=building permit` → **0 results** for state-issued permits | — | data.mo.gov federates the Kansas City datasets above; no state-level building-permit dataset | — | — | VERIFIED EMPTY (catalog) |

**MO verdict: EXISTS NOT LEAD-GRADE (live)** — Kansas City's live feed has everything except the contractor; its contractor-bearing twin has been frozen since May 2025. The pair together (live view for recency + BLDS for historical contractor match) is the build. St. Louis is the state's near-miss: right fields, no API.

### Indiana — no live feed (CBP 12,147 / trade 3,888)

| Jurisdiction | Platform | Endpoint | Volume | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| Indianapolis / Marion County | Accela Citizen Access (ACA) only | indy.gov ACA; data.indy.gov is an ArcGIS Hub | — | Secondary research verified 2026-03-22: "NO PUBLIC BUILDING PERMIT DATASET — data.indy.gov uses ArcGIS Hub but publishes only ordinance PDFs; no building permit FeatureServer." AGOL search in this pass likewise returned no permit service | — | — | **VERIFIED (SEARCH)** — NO PROGRAMMATIC FEED |
| Fort Wayne / Allen County | Accela Citizen Access (ACFW) only | aca-prod.accela.com/ACFW (citizenaccess.acfw.net) | — | Shared city/county Accela portal: apply, search records, inspections. No open-data dataset found | — | — | **VERIFIED (SEARCH)** — NO PROGRAMMATIC FEED |
| Evansville / Vanderburgh County — Permit Archives | ArcGIS FeatureServer (owner AreaPlan) | `https://services1.arcgis.com/1vlgiUCSf9FiT4I0/arcgis/rest/services/Permit_Archives_shp/FeatureServer/0` | **30,691** (live count); `hasStaticData: true`; sample row PERMIT_DAT **1999-09-17** | PERMIT_NUM, PERMIT_ADD (street address), PERMIT_TYP, PERMIT_DAT, `APPLICANT_`, PERMIT_DOC (link to scanned permit PDF); the rest of the schema is geocoder match fields | PARTIAL — `APPLICANT_` (applicant, not confirmed contractor) | Not stated | **VERIFIED — EXISTS, NOT LEAD-GRADE**: static archive shapefile, not a current feed. The separate "Building Commission Permits" Web Experience (owner EVC_ComputerServices) was not reduced to a service URL in this pass — UNVERIFIED |
| South Bend / St. Joseph County — Active Building Permits | ArcGIS Web Map / Experience (owner SJCGIS) | Experience `https://experience.arcgis.com/experience/4d23f231fbc74514968b7d833739a4b9` | Not counted — no FeatureServer URL extracted; the Web Map's own description says **"The lasted update is June 2025"** | Per the map description: all permits issued by the St. Joseph County / City of South Bend Building Department, lookup by address | Unknown | Not stated | **UNVERIFIED** — app exists, endpoint + fields + current cadence unproven |
| IN state | — | data.in.gov is not a Socrata domain (catalog query 404) | — | No state-level building-permit dataset found | — | — | NO STATE FEED FOUND |

**IN verdict: NO PROGRAMMATIC FEED** — blockers: Indianapolis Accela-only with an explicitly empty Hub · Fort Wayne Accela-only · Evansville static archive · South Bend app with a June 2025 update note and no extracted service. Highest-concentration state in this pass (12,147) with the least data — a records-request / vendor-agreement market, not an API build.

### Kentucky — Louisville is live if you pick the right service (CBP 6,684 / trade 2,532)

| Jurisdiction | Platform | Endpoint | Volume | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| **Louisville Metro — active_construction_permits** | ArcGIS FeatureServer (LOJIC org) | `https://services1.arcgis.com/79kfd2K6fskCAkyg/arcgis/rest/services/active_construction_permits/FeatureServer/0` | **22,117** (live count); ISSUE_DATE **2014-02-24 → 2026-12-29** (live min/max statistics) | PERMIT_NUMBER, PERMIT_TYPE, PERMIT_STATUS, **CONTRACTOR**, CATEGORY_NAME, WORK_TYPE, zoning, SQFT, PERMIT_FEE, **PROJECT_COSTS**, **ADDRESS/CITY/STATE/ZIPCODE**, lat/lon, ISSUE_DATE | **YES** — `CONTRACTOR` non-blank on **7,959 of 22,117** rows (live count; ~36% — many active rows are blank, incl. the two newest) | LOJIC Hub terms-of-use/license page | **VERIFIED — LIVE, lead-grade (partial contractor coverage)** |
| Louisville Metro — Active Permits (named layer) | ArcGIS FeatureServer | `https://services1.arcgis.com/79kfd2K6fskCAkyg/arcgis/rest/services/Louisville_Metro_KY_Active_Permits/FeatureServer/0` | **17,650** (live count); ISSUEDATE (text) contains **no rows after 2019** (live LIKE counts: 2019 = 2,161; 2020–2026 = 0); layer lastEditDate **2022-06-19**, `hasStaticData: true` | Same schema family as above incl. CONTRACTOR + ADDRESS + PROJECTCOSTS (sample: "A SCISNEY ELECTRIC", 1712 Kennedy Rd) | YES | LOJIC Hub terms | **VERIFIED but STALE** — superseded snapshot; use active_construction_permits |
| Louisville Metro — All Permits (Historical) | ArcGIS FeatureServer | `https://services1.arcgis.com/79kfd2K6fskCAkyg/arcgis/rest/services/Louisville_Metro_KY_All_Permits_(Historical)/FeatureServer/0` | **437,035** (live count); ISSUEDATE years **2015–2019 only** (live LIKE counts; 2020–2026 = 0); static, lastEdit 2022-06-19 | Same schema; CONTRACTOR non-null on **all 437,035** rows | **YES** | LOJIC Hub terms | **VERIFIED — HISTORICAL ONLY**: a complete 2015–2019 contractor roster for enrichment, not a feed |
| Louisville Metro — ROW Construction Permits | ArcGIS FeatureServer | `https://services1.arcgis.com/79kfd2K6fskCAkyg/arcgis/rest/services/Louisville_KY_ROW_Construction_Permits_new/FeatureServer/0` | **222** (live count); publisher-updated 2026-12-28 per data.gov | PERMIT_NO, **APPLICANT_NAME**, FROM/TO_DATE, WORK_DESCRIPTION/TYPE, STREET_ADDRESS, ZIP | YES — applicant | LOJIC Hub terms | VERIFIED — LIVE but right-of-way only; exclude from building/trade digests |
| Lexington-Fayette (LFUCG) | Accela Citizen Access only for building permits; ArcGIS Hub for GIS | data.lexingtonky.gov (Hub); Accela portal via lexingtonky.gov/permits | — | Secondary, explicit: "The city does not publish permits as open data" — a third party obtained Jan 2025–Oct 2026 permits only via open-records request ORR-2026-1658. LFUCG's one permit-ish live layer is ROW-only: `row_permits_open_view` (`https://services1.arcgis.com/Mg7DLdfYcSWIaDnu/arcgis/rest/services/row_permits_open_view/FeatureServer/0`) — **1,512** records, fields ApplicantCompany/DescriptionOfWork/PermitType/Status, **no street-address field** (live query) | ROW layer: applicant company YES, address NO | LFUCG Hub terms | **VERIFIED (building: SEARCH / ROW layer: live)** — NO PROGRAMMATIC BUILDING-PERMIT FEED |
| Bowling Green | Tyler ePermits (eSuite) — electrical permits + fee payment only; other types by email/counter | bgky.org/ncs/building | — | No open-data dataset found | — | — | **VERIFIED (SEARCH)** — NO PROGRAMMATIC FEED |
| KY state | — | data.ky.gov is not a Socrata domain (catalog query 404); opendata.ky.gov is a GIS/CKAN-style portal with no building-permit dataset found | — | No state-level building-permit dataset found | — | — | NO STATE FEED FOUND |

**KY verdict: VERIFIED LIVE (lead-grade)** — on Louisville's `active_construction_permits` service alone, with the caveat that contractor coverage is ~36% and the two better-known Louisville layers are 2019-frozen traps. Lexington and Bowling Green are portal-only.

---

## 3. State verdicts

| State | CBP total / trade | Verdict | One-line reason |
|---|---|---|---|
| MN | 14,434 / 3,880 | **VERIFIED LIVE (lead-grade)** | Minneapolis CCS_Permits: 405,276, live to 2026-12-27, applicant/contractor names + value + trades. St. Paul frozen 2025-06-30. |
| WI | 12,242 / 3,902 | **EXISTS NOT LEAD-GRADE** | Milwaukee CKAN is live and licensed (CC BY) with address/cost/type but no contractor field anywhere in the schema. |
| IA | 7,163 / 2,299 | **NO PROGRAMMATIC FEED** | Des Moines CSS-only, Cedar Rapids monthly Excel with no contractor, Davenport no public database, no state feed. |
| MO | 11,755 / 3,700 | **EXISTS NOT LEAD-GRADE (live)** | KC's live Socrata view (1.54M) has address/trade/value but no contractor; the contractor-bearing BLDS twin froze 2025-05-09. St. Louis has the fields but no machine-readable distribution. |
| IN | 12,147 / 3,888 | **NO PROGRAMMATIC FEED** | Indianapolis + Fort Wayne are Accela-only; Evansville is a static archive; South Bend's app endpoint is unextracted and self-dated June 2025. |
| KY | 6,684 / 2,532 | **VERIFIED LIVE (lead-grade)** | Louisville active_construction_permits: 22,117, live to 2026-12-29, CONTRACTOR on 7,959 rows, address + project cost. |

## 4. Portal-only blockers — the pattern

The Midwest blocker set is the same vendor wall as the Seaboard, plus file-report cities: **Accela Citizen Access** (Indianapolis, Fort Wayne/Allen Co., Rochester MN, Madison WI, Cedar Rapids CSS, Lexington KY) · **Tyler EnerGov / ePlace / eCity / ePermits** (Duluth ePlace, Columbia MO CSS, Springfield MO eCity, Bowling Green ePermits) · **paper/forms + state DSPS** (Green Bay) · **monthly file reports instead of APIs** (Rochester MN Detail Report spreadsheets — contractor-bearing; Cedar Rapids Excel — no contractor; Madison WI CSV Permit Reports — contractor-bearing). Madison and Rochester are the two file-fallbacks worth a scraper pilot; both publish contractor names in files while exposing no API.

## 5. Traps documented (do not re-chase)

1. **Louisville's named layers are the stale ones.** `Louisville_Metro_KY_Active_Permits` (17,650) and `All_Permits_(Historical)` (437,035) both end at 2019 ISSUEDATEs and were last edited 2022-06-19. The live service is the unglamorous `active_construction_permits` (22,117, to 2026-12-29).
2. **Kansas City max(issue_date) = 3036-03-04** on `w8jz-wjgn` — a corrupt future-dated row. Filter issue_date to a sane window at build; do not report the raw max.
3. **Kansas City has three datasets that look alike:** live issued-permits view `w8jz-wjgn` (no contractor), BLDS permits `ntw8-aacc` (contractor, frozen May 2025), BLDS status-changes `6h9j-mu65` (no address/contractor, frozen Oct 2024). Only the first is live.
4. **St. Paul's two big layers overlap** — Approved Building Permits (317,968) ⊃ Building Permits (86,593). Same freeze date (2025-06-30), same schema. Count once.
5. **Milwaukee's metadata date lies by omission:** CKAN says modified 2026-12-29, but the newest Date Issued inside the data is 2026-06-15. Always read the in-data max, not the catalog date.
6. **St. Louis permit types are separate datasets** (Building / Electrical / Mechanical / Plumbing / Demolition / Occupancy) — and the flagship Building Permits dataset is the one with no machine-readable distribution.

## 6. Follow-up verification queue

Columbia MO GIS "Building Permit Application Status" layer URL (extract from the Development Permits Viewer; host did not answer from the research VM) · South Bend Active Building Permits underlying FeatureServer (via the Experience app config) · Evansville "Building Commission Permits" Experience underlying service · St. Louis distribution files (direct read of dataset id 1 — browser.open failed at tool level in this pass) · St. Paul PAULIE-era successor feed (re-probe) · KC `ntw8-aacc` resumption (monthly re-probe) · Davenport third-party "open data permit feed" claim · MN DLI statewide electrical-permit data · Milwaukee cadence check (is the Jun 2026 max a window or a stall?).

*Scratch evidence (raw API responses): `q1.txt`–`q8.txt`, `m1.txt` in this folder.*
