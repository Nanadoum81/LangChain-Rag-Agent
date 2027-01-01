# Lead Central — Eastern Seaboard Permit Feed Map (ME → FL)

**Built:** 2026-12-29 · **Scope:** 18 jurisdictions — ME, NH, VT, MA, RI, CT, NY, NJ, PA, DE, MD, DC, VA, WV, NC, SC, GA, FL.
**Purpose:** Map every programmatic municipal/county/state building-permit open-data feed on the Eastern Seaboard for the Lead Central expansion, crossed with contractor-business concentration, and rank the next 10 adapters to build.
**Method:** Every feed marked VERIFIED had its actual API/service page opened live on 2026-12-29 (ArcGIS layer `?f=pjson` / `returnCountOnly` queries, Socrata `columns.json` + `count(*)` + sample rows, CKAN datastore counts, CARTO SQL counts). Anything not opened is marked UNVERIFIED. No accounts created, no API keys requested — **no verified feed in this map requires a key** (Socrata works keyless at low rate; an app token only raises throttling).
**Baseline already live:** 8 Arizona feeds + Hartford CT (ArcGIS FeatureServer, 37,822 records, CC0, nightly from Accela, no contractor names).
**Detail files:** `research/ct.md` · `research/ny.md` · `research/midatlantic-newengland.md` · `research/southeast.md` · `research/concentration.md` (all in this folder).

---

## 1. Ranked shortlist — the next 10 adapters

Ranked by **feed availability × record volume × build ease (existing ArcGIS/Socrata patterns first) × contractor-name availability × contractor-business concentration** (CBP 2023 establishments, NAICS 238160+238220+238210 — see §2).

| # | Feed | Why it ranks here |
|---|---|---|
| 1 | **NYC — DOB NOW Approved Permits** (`rbx6-tga4`) + Electrical (`dm9a-ab7w`) | Largest live feed in the region: 1,050,512 records, daily, newest issued 2026-12-24. Contractor/applicant business names + license numbers YES. Sits in the #1 metro by a mile (NY–Newark–Jersey City: 14,047 contractor establishments). Socrata — same query shape as existing adapters. Note: no dedicated roofing work type — filter `job_description` keywords; electrical is a separate dataset, hence the pair. |
| 2 | **Philadelphia — L&I Permits** (CARTO SQL API) | 947,432 permits, 2007–present, daily. **Contractor name + full contractor address** (`contractorname`, `contractoraddress1…`), plus a companion 396,556-row Permit Contractors layer. Metro #4 (4,036 establishments); PA is the #4 state (7,780). One new pattern (CARTO SQL) buys the best contractor data in the survey. No declared-valuation field. |
| 3 | **Miami-Dade County, FL** (ArcGIS) | 498,497 records, ArcGIS — the exact pattern the pipeline already runs. **Contractor name, number, phone, and address** published. FL is the #1 state (18,060 establishments, #1 in roofing at 2,215); Miami metro is #2 (5,263). ~819 roofing permits/30 days. Caveat: county feed covers unincorporated Miami-Dade + served municipalities, not the City of Miami; no ZIP/coords (join on Folio). |
| 4 | **Washington, DC — Building Permits** (ArcGIS FEEDS/DCRA) | Flagship ArcGIS feed: one layer per year back to 2009 + a rolling Last-30-Days layer (3,303 records; 2025 layer alone 50,086). CC BY 4.0. `PERMIT_APPLICANT` + `OWNER_NAME` published (applicant is often the contractor/expediter of record; no valuation — fees only). Washington metro #6 (3,079 establishments). ⚠️ Do NOT ingest DC "Construction Permits" — those are DDOT public-space permits. |
| 5 | **Boston — Approved Building Permits** (CKAN) | 673,700 records, daily, history to 2009, PDDL license. Address, description, valuation, dates all present. Weakness: applicant name only (`applicant`), no contractor-company field. Boston metro is #3 (4,274 establishments); MA is the #7 state (6,142). CKAN datastore API is a simple new pattern. |
| 6 | **Buffalo, NY — Permits** (Socrata `9p2d-f3yt`) | 280,378 permits, 2000–present, daily, newest 2026-12-24. Contractor YES (`applicant` + license #/type), job `value` and work description included. Trivial build (Socrata). Buffalo metro is small (599 establishments, regional #25) — it ranks on ease + contractor data + NY State's #2 pool (13,131), not local density. |
| 7 | **Orlando, FL — Permit Applications** (Socrata `ryhf-m453`) | Contractor YES (`contractor_name` + address, plus owner names), estimated cost, daily, updated 2026-12-28. Orlando metro #8 (1,973 establishments) and deepens the FL position (state #1). Filter applications → issued via `issue_permit_date`/`application_status`. |
| 8 | **Cary, NC — Permit Applications** (OpenDataSoft) | The trade-richest schema in the survey: `contractorcompanyname`, `contractortrade` (+ mapped trade), `contractorphone`, contractor address, owner name — CC0. 89,538 records, daily. Raleigh-Cary metro 1,155 establishments (1,512 with Durham); NC is the #3 state (7,878). New but simple API pattern. |
| 9 | **Raleigh, NC — Building Permits** (ArcGIS) | 166,889 records, daily 5:30 pm refresh, `CONTRACTOR` field ~93% populated, full BLDS-style schema. Existing ArcGIS pattern. Caveat: feed excludes plumbing/electrical/mechanical permits — roofing/building lane only; Cary (#8) covers the trades in the same metro. |
| 10 | **Pittsburgh, PA — PLI Permits** (WPRDC CKAN) | 67,910 permits, daily, CC BY. `contractor_name` (company/entity) + `total_project_value` + work description. Pittsburgh metro #11 (1,530 establishments); pairs with Philadelphia to cover PA's two markets. Caveat: plumbing permits are NOT in this file (Allegheny County Health Dept. issues them). |

**First alternates (build 11–15):** Baltimore City ArcGIS (300,393 records, existing pattern, metro #10 at 1,848 — but no contractor names, no status field) · Hillsborough County FL (112k–176k across two live layers, Tampa metro #7 at 2,573, no contractor) · Prince George's County MD Socrata (461,634 — validate post-2023 Momentum-era recency first) · Mecklenburg County NC (482,300, owner names only, ⚠️ county terms restrict live-service commercial use — bulk-download-and-host pattern) · Fairfax County VA (147,088, nightly, trade record types, Washington metro — but no contractor, no value).

**Explicitly NOT on the list despite size:** NJ DCA state feed (2.68M records but **no street address** — block/lot only; volume signal, not leads) · Syracuse NY (feed stalled 2025-08-16, no contractor field) · Providence RI (rich schema, dead since Jan 2020) · Atlanta GA (feed disrupted by the Accela → ATL OPAL transition; recheck) · NYC BIS legacy `ipu4-2q9a` (3.99M rows but new issuance ended 2020 — backfill/enrichment only; it does uniquely publish permittee **phone**).

---

## 2. Concentration — where the lead-hungry contractors are

**Source for every figure in this section:** U.S. Census Bureau, **County Business Patterns 2023** (latest vintage, released 2025-06-26), **2017 NAICS**, employer establishments (`EST`, all legal forms). State file: https://www2.census.gov/programs-surveys/cbp/datasets/2023/cbp23st.zip · Metro file: https://www2.census.gov/programs-surveys/cbp/datasets/2023/cbp23msa.zip · Metro names: July 2023 CBSA delineation file. Spot-checked against data.census.gov (FL 238220 = 9,353 ✓; NY 238220 = 7,061 ✓). CBP counts **employer establishments only** — solo/nonemployer operators are excluded, so these are a floor and a ranking signal, not total market size. Codes: **238160** roofing · **238220** plumbing/HVAC · **238210** electrical.

### States, ranked by total establishments (3 NAICS codes)

| Rank | State | 238160 Roofing | 238220 Plumbing/HVAC | 238210 Electrical | Total |
|---|---|---|---|---|---|
| 1 | FL | 2,215 | 9,353 | 6,492 | **18,060** |
| 2 | NY | 838 | 7,061 | 5,232 | **13,131** |
| 3 | NC | 816 | 3,973 | 3,089 | **7,878** |
| 4 | PA | 876 | 4,154 | 2,750 | **7,780** |
| 5 | NJ | 374 | 3,454 | 2,641 | **6,469** |
| 6 | GA | 806 | 3,101 | 2,491 | **6,398** |
| 7 | MA | 433 | 3,069 | 2,640 | **6,142** |
| 8 | VA | 556 | 2,765 | 1,826 | **5,147** |
| 9 | MD | 341 | 1,986 | 1,444 | **3,771** |
| 10 | SC | 300 | 1,685 | 1,015 | **3,000** |
| 11 | CT | 176 | 1,318 | 1,204 | **2,698** |
| 12 | ME | 110 | 781 | 662 | 1,553 |
| 13 | NH | 75 | 776 | 682 | 1,533 |
| 14 | RI | 79 | 494 | 383 | 956 |
| 15 | WV | 98 | 406 | 281 | 785 |
| 16 | VT | 84 | 303 | 324 | 711 |
| 17 | DE | 67 | 344 | 283 | 694 |
| 18 | DC | 6 | 37 | 22 | 65 |
| | **Region total** | | | | **86,771** |

### Top metros (CBSA), ranked by total establishments

| Rank | Metro | 238160 | 238220 | 238210 | Total | Feed situation (see §3) |
|---|---|---|---|---|---|---|
| 1 | New York-Newark-Jersey City, NY-NJ | 626 | 7,640 | 5,781 | **14,047** | NYC Socrata ✔ (shortlist #1); NJ side has no address-level feed |
| 2 | Miami-Fort Lauderdale-West Palm Beach, FL | 545 | 2,638 | 2,080 | **5,263** | Miami-Dade ✔ (#3); Fort Lauderdale partial; Broward/Palm Beach blocked |
| 3 | Boston-Cambridge-Newton, MA-NH | 292 | 2,169 | 1,813 | **4,274** | Boston ✔ (#5) + Cambridge ✔ + Somerville ✔ |
| 4 | Philadelphia-Camden-Wilmington, PA-NJ-DE-MD | 422 | 2,118 | 1,496 | **4,036** | Philadelphia ✔ (#2) |
| 5 | Atlanta-Sandy Springs-Roswell, GA | 565 | 1,821 | 1,446 | **3,832** | ⚠️ Atlanta feed stalled (OPAL transition); DeKalb Co. ✔ is the working GA feed |
| 6 | Washington-Arlington-Alexandria, DC-VA-MD-WV | 370 | 1,639 | 1,070 | **3,079** | DC ✔ (#4) + Fairfax ✔ + PG County ✔ + Montgomery ✔ |
| 7 | Tampa-St. Petersburg-Clearwater, FL | 277 | 1,429 | 867 | **2,573** | Hillsborough ✔ (alternate); Tampa city narrow; Pinellas file download |
| 8 | Orlando-Kissimmee-Sanford, FL | 316 | 967 | 690 | **1,973** | Orlando ✔ (#7) + Orange Co. ✔ |
| 9 | Charlotte-Concord-Gastonia, NC-SC | 233 | 960 | 768 | **1,961** | Mecklenburg ✔ (terms caveat) |
| 10 | Baltimore-Columbia-Towson, MD | 156 | 982 | 710 | **1,848** | Baltimore ✔ (alternate) + MD HB1193 |
| 11 | Pittsburgh, PA | 145 | 843 | 542 | 1,530 | Pittsburgh ✔ (#10) |
| 12 | Providence-Warwick, RI-MA | 106 | 772 | 612 | 1,490 | ✘ only feed is dead (2020) |
| 13 | Jacksonville, FL | 158 | 606 | 416 | 1,180 | ✘ blocked (no public feed) |
| 14 | Raleigh-Cary, NC | 164 | 566 | 425 | 1,155 | Raleigh ✔ (#9) + Cary ✔ (#8); +Durham = 1,512 |
| 15 | Virginia Beach-Chesapeake-Norfolk, VA-NC | 114 | 619 | 364 | 1,097 | Virginia Beach ✔ + Norfolk ✔ (no contractor names) |
| 16 | Cape Coral-Fort Myers, FL | 123 | 550 | 318 | 991 | Cape Coral UNVERIFIED; Lee Co. PDF fallback |
| 17 | Richmond, VA | 98 | 465 | 364 | 927 | ✘ city blocked (portal only) |
| 18 | North Port-Bradenton-Sarasota, FL | 103 | 506 | 289 | 898 | ✘ Sarasota blocked |
| 19 | Hartford-West Hartford-East Hartford, CT | 50 | 380 | 356 | 786 | Hartford ✔ — **already live** |
| 20 | Worcester, MA | 58 | 328 | 334 | 720 | Worcester ✔ (contractor names; counts not taken) |

Also tracked: Bridgeport-Stamford-Danbury CT 713 (#21, no feed) · Portland ME 683 (#22, no feed) · Buffalo NY 599 (#25, feed ✔ #6) · Rochester NY 582 (#26, feed ✔ fields verified) · Charleston SC 505 (#32, feed ✔ no contractor) · Manchester-Nashua NH 416 (#40, no feed) · New Haven CT 404 (#41, no feed) · Durham-Chapel Hill NC 357 (#45, partial feed) · Savannah GA 249 (#61, UNVERIFIED) · Burlington VT 219 (no verified feed).

**Read of the cross:** the I-95 corridor (NY metro → Philadelphia → Baltimore → Washington, with Boston at the north end) holds 5 of the top 10 metros **and** has a verified feed in every one — the corridor is buildable end-to-end today. Florida is the biggest state pool and is feed-rich in Miami/Orlando/Tampa but blocked in Jacksonville/Broward/Palm Beach. Atlanta is the biggest concentration with a broken feed — a recheck item, not a build. Northern New England (ME/VT/NH) and WV/DE have concentration too small to matter yet and no feeds at all.

---

## 3. Feed tables by state

Columns: Jurisdiction · Platform · Endpoint · Volume/history · Key fields · Contractor names? · License · Status. "Volume" is the live count read on 2026-12-29 unless noted. Key = none for every VERIFIED feed.

### Maine — no feed

| Jurisdiction | Platform | Endpoint | Volume | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| ME LUPC (unorganized territories only) | ArcGIS MapServer | `https://gis.maine.gov/mapservices/rest/services/lupc/LUPC_Permit_Report/MapServer/0` | 278 | Application #, Town, County, Description, Decision Date, Status | PARTIAL — `Permittee` (applicant, not contractor) | gis.maine.gov terms | VERIFIED — land-use permits only, **not municipal building permits** |

**Blockers:** Portland — Tyler EnerGov CSS portal only, no API · Bangor — paper/PDF only, no portal at all · Lewiston — forms by mail/email (a secondary claim of EnerGov is UNVERIFIED/conflicting) · Auburn — SmartGov portal; its only ArcGIS layer is a dead Aug-2017 snapshot (43 records). ME state Socrata portal is defunct; the GeoLibrary has no permit layer; the 2025 Statewide Housing Data Collection is an annual aggregate survey. ⚠️ An ArcGIS "Building Permits" BLDS layer surfacing in Maine searches is actually **Raleigh, NC** data — excluded.

### New Hampshire — no feed

| Jurisdiction | Platform | Endpoint | Volume | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| NH GRANIT / NH Geodata Portal | ArcGIS Hub | nhgeodata.unh.edu | — | GIS clearinghouse (boundaries, parcels, environment) — **no building-permit layer found** | — | — | Searched; absence UNVERIFIED |

**Blockers:** Manchester (largest city) — **no portal at all**; trade applications must be printed, signed, mailed · Nashua — paper/PDF-email only · Concord — Tyler EnerGov CSS portal only · Portsmouth — OpenGov/ViewPoint portal only. Only 31 of 234 NH towns have any online portal. NHDES publishes an ArcGIS MapServer for Alteration of Terrain (environmental) permits — not building permits.

### Vermont — no verified feed

| Jurisdiction | Platform | Endpoint | Volume | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| VT state (data.vermont.gov) | Socrata catalog | catalog query `q=permit` → 0 results | None | — | — | — | VERIFIED EMPTY |
| Burlington | ArcGIS Hub (BTVstat) + OpenGov | Hub datasets "OpenGov Fire Building and Trades Applications and Permits" + "OpenGov Zoning… Permits" (updated Apr 2026 per mirror) | Not counted | Not read | Unknown | — | **UNVERIFIED** — seen only via a third-party Hub mirror; the one follow-up lead in VT |

**Blockers:** Burlington permitting runs on OpenGov (the Hub datasets above are the only possible programmatic route) · Montpelier — SmartGov search-only portal · Rutland — GovPilot forms; county has no online search. VT has no statewide building code for most private construction and no county permit offices; the Geodata Portal has no permit layer.

### Massachusetts — strong

| Jurisdiction | Platform | Endpoint | Volume | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| Boston — Approved Building Permits | CKAN (data.boston.gov) | package `cd1ec3ff-6ebf-4a65-af68-8329eceab740`, datastore resource `6ddcd912-32a0-43df-9908-63574f8c7e77` | **673,700**; 2009–present; daily | permitnumber, worktype, description, comments, declared_valuation (text currency — parse), issued_date, status, address, zip, lat/lon | PARTIAL — `applicant` only | ODC PDDL | VERIFIED |
| Cambridge — Addition/Alteration | Socrata | `https://data.cambridgema.gov/resource/qu2z-8suj.json` | **14,543** | full_address, issue_date, status, detailed_description_of_work, **building/electrical/plumbing/gas/hvac/total cost splits** | **YES** — `licensed_name`, `firm_name`, `applicant_name` | Portal terms | VERIFIED |
| Cambridge — New Building | Socrata | `https://data.cambridgema.gov/resource/9qm7-wbdc.json` | Count not taken (sample verified) | full_address, issue_date, description_of_work, building + trade costs, total_cost_of_construction | **YES** — `licensed_name` + license number/class (e.g. "CS-098187", Construction Supervisor) | Portal terms | VERIFIED (sample) |
| Somerville — Applications for Permits and Licenses | Socrata | `https://data.somervillema.gov/resource/nneb-s3f7.json` | **106,608**; since 2014; daily | application type/subtype, status, project_description, issue_date, application_amount, address, parcel | PARTIAL — `applicant_company_name` only; licensing-heavy — filter `application_category='Permitting'` | Portal terms | VERIFIED |
| Worcester — per-trade permits | ArcGIS Hub / FeatureServer | `https://services1.arcgis.com/j8dqo2DJE7mVUBU1/arcgis/rest/services/Building_Permits/FeatureServer` (+ `Electrical_Permits`, `Gas_Permits`; Plumbing/Mechanical per secondary sources) | Per-layer counts **not obtained** | Per Hub metadata: Record #, Record Type, Permit For, Address, Record Status, Issued Date, **Contractor Name**; no job value/description in building layer (secondary) | **YES** — "Contractor Name" per Hub metadata | Free distribution w/ attribution | VERIFIED (existence + metadata); counts UNVERIFIED |

**Blockers:** Springfield — OpenGov portal only · Lowell — Tyler Munis CSS (registration + in-person filing for new construction); no feed. MA has no statewide permit database. Cambridge extras (short-form `ex75-8iwq`, demolition/electrical/roof/siding/solar datasets) have UNVERIFIED IDs.

### Rhode Island — no live feed

| Jurisdiction | Platform | Endpoint | Volume | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| Providence — DIS Permits (BLDS) | Socrata | `https://data.providenceri.gov/resource/ufmm-rbej.json` | **80,874** — **data ends Jan 2020** | permitnum, permittype, address, description, estprojectcost, applied/issued dates, status | **YES** — `contractorfullname`, `contractorcompanyname`, `contractorlicnum` | Portal terms | VERIFIED but **DEAD** — historical contractor roster only |

**Blockers:** Providence current permitting is OpenGov/ViewPoint portal only. data.ri.gov has no building-permit dataset (absence UNVERIFIED — searched, not proven).

### Connecticut — Hartford only (already live)

| Jurisdiction | Platform | Endpoint | Volume | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| **Hartford — Building Permits 2020→Current** | ArcGIS FeatureServer (ex-Accela) | `https://utility.arcgis.com/usrsvcs/servers/d595ae995fb049d3ac54919ebf24b1ac/rest/services/HartfordOpenDataTables/FeatureServer/0` | **37,822**; 2020–present; nightly | Record ID, property address, ZIP, applied/issued dates, permit type, work description, est. cost, status | **NO** | **CC0** | VERIFIED — **LIVE in the pipeline** |
| CT eLicense — all credentials (adjacent, not permits) | Socrata | `https://data.ct.gov/resource/ngch-56tr.json` | **2,693,501** credentials | name (person/business), credential (HIC, electrical, plumbing, HVAC…), license #, status, issue dates, mailing city/ZIP | **YES — licensee names** | Not confirmed for this dataset | VERIFIED — enrichment/new-licensee feed, not permits |
| DECD Annual Construction Report (statewide) | Socrata | `https://data.ct.gov/resource/wmfh-25km.json` | 6,120 rows; town × year 1990–2025; annual | town, county, unit counts, demolitions | NO | Public Domain | VERIFIED — market sizing only, not leads |
| CT Housing Data Hub — Permitting DECD | ArcGIS FeatureServer | `https://services3.arcgis.com/3FL1kr7L4LvwA2Kb/arcgis/rest/services/HousingDashboardDECD_Permits/FeatureServer/0` | 4,732 features; annual | Town polygons + annual unit counts | NO | CC0 | VERIFIED — same DECD counts, spatialized |
| CHFA Monthly Building Permits | Socrata | `https://data.ct.gov/resource/5vjm-esav.json` | 373 rows | Statewide monthly unit totals | NO | Public Domain | VERIFIED — **dead since 2022** |
| **Milford — Monthly Building Report** (not an API) | CivicPlus archive (HTML/PDF) | City archive (e.g. `https://ct-milford.civicplus.com/Archive.aspx?ADID=118`) | Monthly reports | PIN, **Owner Name**, Permit For, Date Issued, Address, Work Description, **Contractor Name**, Project Cost, Fee | **YES — Contractor Name column** | — | Format VERIFIED (Feb 2021 report read in full); **current cadence UNVERIFIED** — monthly scrape pilot candidate |

**Blockers (no API anywhere):** New Haven — CitySquared/Municity; GIS is parcels/zoning only · Bridgeport — Tyler EnerGov "Park City Portal" · Stamford — ViewPoint Cloud (+ Municipal Search pre-2013); ⚠️ migrating to Oracle OPAL · **Waterbury — no online portal at all, paper/fax only** · **Norwalk — no online permit database** (appointment/email); its ArcGIS Hub is parcels/zoning/FEMA only · Danbury, New Britain, Meriden, Bristol — OpenGov · Torrington — OpenGov, public search only for permits filed since 2024-03-18 · Middletown — city web form + paper · West Hartford — CityView portal · Manchester — Tyler EnerGov CSS (human search inside portal) · Greenwich — CitySquared for status only, most applications in person · Fairfield — CitySquared/Municity · Hamden — ViewPoint Cloud · Plus ~50 towns on CRCOG's viewmypermitct.org (ViewPermit/OpenGov) — human reports only; the one inquiry worth making to CRCOG. Even paid aggregators list exactly 1 CT city (Hartford). Trap: `pqrn-qghw` on data.ct.gov is **parcels/CAMA, not permits**.

### New York — NYC + Buffalo + Rochester

| Jurisdiction | Platform | Endpoint | Volume | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| **NYC — DOB NOW Approved Permits** | Socrata | `https://data.cityofnewyork.us/resource/rbx6-tga4.json` | **1,050,512**; 2016–present; max issued 2026-12-24; daily | house_no, street_name, borough, zip, work_type, job_description, estimated_job_costs, issued_date, permit_status, lat/lon | **YES** — `applicant_business_name`, `applicant_first/last_name`, `applicant_license`, `permittee_s_license_type`; + `owner_name/business_name`. No phone/email | NYC Open Data Terms (LL 11 of 2012) | VERIFIED |
| NYC — DOB NOW Electrical Permits | Socrata | `https://data.cityofnewyork.us/resource/dm9a-ab7w.json` | **606,232** | address, borough, zip, job_description, permit_issued_date, fees (no job cost), work flags (hvac_wiring, boiler_burner_wiring…) | **YES** — `firm_name`, `applicant_*`, `license_number` | NYC Open Data Terms | VERIFIED |
| NYC — DOB Permit Issuance (BIS legacy) | Socrata | `https://data.cityofnewyork.us/resource/ipu4-2q9a.json` | **3,991,979** — **new issuance ended 2020-06-05** | borough, address, zip, job/work/permit type, status, filing/issuance dates; **no value, no description** | **YES, richest — incl. phone** — `permittee_s_business_name`, `permittee_s_phone__`, license, `hic_license`, superintendent + site-safety names | NYC Open Data Terms | VERIFIED — backfill/enrichment only |
| NYC — DOB NOW Job Filings | Socrata | `https://data.cityofnewyork.us/resource/w9ak-ipjd.json` | **1,000,720**; max filing 2026-12-28; daily | job_description, initial_cost, address, work-type flags (solar, plumbing, mechanical, boiler) | **YES** — `applicant_business_name` etc. | NYC Open Data Terms | VERIFIED — applications, earlier-stage signal |
| NYC — BIS Job Filings | Socrata | `https://data.cityofnewyork.us/resource/ic3t-wcy2.json` | **3,093,497**; since 2000 | job_description, initial_cost, trade flags | **YES** | NYC Open Data Terms | VERIFIED — legacy filings |
| NYC — DOB NOW Elevator Permits | Socrata | `https://data.cityofnewyork.us/resource/kfp4-dz4h.json` | **72,978** | address, zip, filing/permit dates (device-level rows) | **YES** — `applicant_businessname`, license # | NYC Open Data Terms | VERIFIED |
| **Buffalo — Permits** | Socrata | `https://data.buffalony.gov/resource/9p2d-f3yt.json` | **280,378**; 2000–present; max issued 2026-12-24; daily | apno, aptype (HEATING, ELEVATOR…), issued, address, zip, fees, **value**, descofwork; **no status column** | **YES** — `applicant` (contractor in practice), `licno`, `lictype` | Public Domain (US Govt) | VERIFIED |
| Rochester — BuildingBlocks layer 30 | ArcGIS FeatureServer | `https://gis.cityofrochester.gov/arcgis/rest/services/NBD/Building_Blocks_Code_Enforcement/FeatureServer/30` | Count **UNVERIFIED** — host refused connections from the research VM; city query pages indexed in search show records current to 2026-12-15, nightly export/import pattern | PermitNumber, PermitType, FullAddress, IssuedDate, DeclaredValuation, PermitDesc, PermitStatus, LegalOwner; **no ZIP** | **YES** — `ContractorName`, `LegacyContractorName` (~93% filled per consumers) | Not stated | VERIFIED-FIELDS / COUNT UNVERIFIED — re-test from production host before build |
| Syracuse — Permit Requests | ArcGIS FeatureServer | `https://services6.arcgis.com/bdPqSfflsdgFRVVM/ArcGIS/rest/services/Permit_Requests/FeatureServer/0` | **47,902** — **STALLED, newest 2025-08-16** | Only 9 fields: Permit_Number, Full_Address, Owner, Issue_Date, Permit_Type, Description; no value/status | **NO** | Hub terms | VERIFIED — do not build; monthly re-probe |
| Albany — Building Permits 2009–2013 (archive) | Socrata (data.ny.gov) | `https://data.ny.gov/resource/kb9s-4gzd.json` | **11,837** — 2009–2013 only, dead since 2014 | date, address, estimated_cost, description_of_work | **YES** — explicit `contractor`, `owner` | data.ny.gov Terms | VERIFIED — archive only |

**Corrections to common assumptions:** there are **no separate borough-level NYC datasets** — `ipu4-2q9a` is one combined dataset with a `borough` field. **No NY county publishes building permits** (Westchester, Nassau, Suffolk, Erie, Monroe, Onondaga publish GIS/parcels only; permitting is municipal — Nassau alone is 3 towns + 2 cities + ~64 villages). **data.ny.gov has no state-level permit feed** — it federates the NYC datasets and hosts the dead Albany archive.
**Blockers:** Albany (current) — Tyler EnerGov CSS; the city's Socrata portal (data.albanyny.gov) is offline/NXDOMAIN · Yonkers — CitySquared · Mount Vernon — OpenGov/ViewPoint · New Rochelle — CitySquared · Utica — GovWell portal (2026), no documented API (watchlist) · Binghamton — counter/FOIL only · Schenectady — application forms only · Troy — PDF applications only · Niagara Falls — no online permit database.

### New Jersey — state feed is not lead-grade

| Jurisdiction | Platform | Endpoint | Volume | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| NJ DCA — NJ Construction Permit Data (statewide) | Socrata | `https://data.nj.gov/resource/w9se-dmra.json` | **2,676,916**; from 2021-07-01; monthly collection; purged after 60 months | municipality, county, **block/lot only**, permit #, permit/cert dates, permit type, fees by trade, constcost, sqft, use group | **NO — publisher explicitly collects no street address, owner name, or work type** | data.nj.gov terms | VERIFIED — municipal volume/heat signal only, **cannot drive address-level digests** |

**Blockers:** Newark — FastTrackGov, login-gated, no public search · Jersey City — customer portal, no API (⚠️ its reporting into the state feed also appears broken: reportedly 7 permits for 2024 vs 5,939 in 2022 — secondary source) · Hoboken — SDL Portal (account) · Princeton — OpenGov/ViewPoint; building permits reportedly still paper.

### Pennsylvania — flagship

| Jurisdiction | Platform | Endpoint | Volume | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| **Philadelphia — L&I Permits** | CARTO SQL API (OpenDataPhilly) | `https://phl.carto.com/api/v2/sql?q=SELECT … FROM permits` | **947,432**; 2007–present; daily | permitnumber, permittype, typeofwork, approvedscopeofwork, permitissuedate, status, address, zip, parcel; **no declared valuation** | **YES** — `contractorname` + `contractoraddress1/2/city/state/zip`; + `opa_owner` | City of Philadelphia License | VERIFIED |
| Philadelphia — Permit Contractors | ArcGIS FeatureServer | `https://services.arcgis.com/fLeGjb7u4uXqeF9q/arcgis/rest/services/PERMIT_CONTRACTORS/FeatureServer/0` | **396,556** | Contractor roster layer (companion to permits table) | **YES** (roster) | City of Philadelphia License | VERIFIED |
| **Pittsburgh — PLI Permits** | CKAN (WPRDC) | package `pli-permits`, datastore resource `f4d1177a-f597-4c32-8cbf-7885f56253f6` (data.wprdc.org) | **67,910**; issued from 2019-06-01; daily (ETL updated 2026-12-29) | permit_type, contractor_name, work_description, work_type, total_project_value, issue_date, address, zip, status | **YES** — `contractor_name` (company/entity; individual names removed); owner_name partially redacted/missing | CC BY | VERIFIED — ⚠️ plumbing permits NOT included (county health dept); include "Building & Development Application" permit_type (from Jun 2024) |
| Allentown — Building Permits | ArcGIS Hub ("Right-to-Know Data Hub", Feb 2026) | Service URL not opened; secondary source describes an "EnerGov Building Permits Current" FeatureServer with Dec 2026 permits | Not counted | Not read | Unknown | — | **UNVERIFIED** — promising lead, needs a direct pass |

**Blockers:** Erie — no feed surfaced. (PA permitting is municipal; Philadelphia and Pittsburgh are the two that publish.)

### Delaware — no feed anywhere

| Jurisdiction | Platform | Endpoint | Volume | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| DE state (data.delaware.gov) | Socrata catalog | catalog query `q=building permit` → **resultSetSize 0** | None | — | — | — | VERIFIED EMPTY |

**Blockers:** Wilmington — Dept. of Land Use & Planning, no feed · New Castle County — ePlans/ProjectDox + status lookup, no API · Dover — none found (absence UNVERIFIED). Delaware has no statewide building code; permitting is fragmented by design. Sparsest state in scope.

### Maryland — strong volume, zero contractor names

| Jurisdiction | Platform | Endpoint | Volume | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| MD State — HB1193 Statewide Building Permit Data | Socrata (opendata.maryland.gov) | `https://opendata.maryland.gov/resource/bjy7-trsw.json` | **113,313**; permits from **2025-01-01 only**; 13 reporting jurisdictions; monthly | county, jurisdiction, parcel acctid, permit_no, issue_date, status, type, class, building_use, **job_cost_amt**, desc_work, sqft, **full site_address** | **NO** | Public Domain | VERIFIED — strategic backbone; jurisdiction list still growing |
| Baltimore City — Building Permits | ArcGIS FeatureServer | `https://baltegis.baltimorecity.gov/mapping/rest/services/Housing/DHCD_Open_Baltimore_Datasets/FeatureServer/3` | **300,393**; 2019–present | CaseNumber, Description, IssuedDate, Address, Cost, ExistingUse/ProposedUse, Neighborhood; **no status field** | **NO** | Open Baltimore terms | VERIFIED |
| Montgomery Co. — Residential Permits | Socrata | `https://data.montgomerycountymd.gov/resource/m88u-pqki.json` | **55,274**; issued since 2000; daily | permitno, status, address, issueddate, declaredvaluation, work type, description | **NO** (names not published) | Public Domain | VERIFIED |
| Montgomery Co. — Commercial Permits | Socrata | `https://data.montgomerycountymd.gov/resource/i26v-w6bd.json` | **15,866**; daily | Same schema family | **NO** | Public Domain | VERIFIED |
| Prince George's Co. — Residential & Commercial Permits | Socrata | `https://data.princegeorgescountymd.gov/resource/weik-ttee.json` | **461,634** | permit_type, case_name, street_address, city, zip, issuance_date, expected_construction_cost | **NO** | Portal terms | VERIFIED (count + sample) — ⚠️ legacy file strongest through Apr 2023; post-May-2023 permits live in the portal-only Momentum system; validate recency before nightly use |

**Blockers:** Annapolis — eTRAKiT portal (area permits surface indirectly via HB1193/Anne Arundel) · Frederick city — OpenGov portal; Frederick County — lookup portal only (both report into HB1193) · Baltimore's system of record is Accela Citizen Access — the ArcGIS layer above is the programmatic route. **Design note: MD digests must be built on address + work type + job cost — there is no "who" anywhere in Maryland data.**

### District of Columbia — flagship

| Jurisdiction | Platform | Endpoint | Volume | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| **DC — Building Permits** (Dept. of Buildings, ex-DCRA) | ArcGIS FeatureServer | `https://maps2.dcgis.dc.gov/dcgis/rest/services/FEEDS/DCRA/FeatureServer` — layer 4 = Last 30 Days; layers 18/17/16… = 2026/2025/2024… back to 2009 | Last-30-Days **3,303**; 2025 layer **50,086**; rolling | ISSUE_DATE, PERMIT_TYPE/SUBTYPE/CATEGORY, FULL_ADDRESS, DESC_OF_WORK, SSL, ZONING, FEES_PAID; **no construction value**; some records geocode to 0,0 | PARTIAL — `PERMIT_APPLICANT` + `OWNER_NAME`; no field literally named "contractor" | CC BY 4.0 | VERIFIED — poll layer 4 nightly, backfill per-year layers (maxRecordCount 2000, page with resultOffset) |

**⚠️ Trap:** DC "Construction Permits" (`FEEDS/DDOT`) are public-space permits (moving trucks, dumpsters, cranes) — exclude.

### Virginia

| Jurisdiction | Platform | Endpoint | Volume | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| Fairfax County — Building Records PLUS | ArcGIS | `https://services1.arcgis.com/ioennV6PpG5Xodq0/arcgis/rest/services/Building_Records_PLUS/FeatureServer/0` | **147,088**; system of record since Oct 2022; **nightly** (county-stated) | RECORDID, APPTYPEALIAS (incl. Mechanical/Plumbing/Electrical/Solar record types), RECORD_STATUS + date, ADDRESS, district | **NO**; no value either | Not stated | VERIFIED — rows are applications; filter RECORD_STATUS for issued |
| Virginia Beach — Building Permits/Applications | ArcGIS | `https://services2.arcgis.com/CyVvlIiUfRBmMQuu/arcgis/rest/services/Building_Permits_Applications_view/FeatureServer/0` | **115,393**; every permit since 2023-01-01 | PermitNumber, PermitType, WorkType, Application/Issue/Final dates (strings — parse defensively), Status, WorkDesc, StreetAddress, Zip | **NO**; no job value either | Not stated | VERIFIED — permit-number codes encode trade (ELER/PLBR/MECR…) |
| Loudoun County — LandMARC Permits Issued | ArcGIS MapServer (table) | `https://logis.loudoun.gov/gis/rest/services/LMARC/LandMARC_Permits/MapServer/1` (table /2 = Submitted) | **571,213** issued; coverage reportedly back to 2015 | APPLY/ISSUE/FINALIZE dates, PermitType, WorkClass, DESCRIPTION, ADDRESS, **VALUE**, NAME | No dedicated field — `NAME` (permit holder) present, semantics undocumented; verify population at build | Not stated | VERIFIED |
| Norfolk — Permits | Socrata | `https://data.norfolk.gov/resource/fahm-yuh4.json` (companion permits×inspections: `bnrb-u445`) | Published 2018; updated 2026-12-24; daily | permit_number, address, type, status, application/issue dates, permit_description, **permit_project_cost**, sqft, fees | **NO** | Not stated | VERIFIED |
| Arlington County | ArcGIS Hub (claimed) | `gisdata-arlgis.opendata.arcgis.com` — dataset endpoint not extracted | Third-party claims CPHD records Sep 2019–present, daily | — | Unknown | — | **UNVERIFIED** — top VA follow-up |

**Blockers:** Alexandria — Tyler EnerGov/APEX portal only · Richmond city — portal search only; data.richmondgov.com has no permit dataset (⚠️ Socrata `wvki-3zu9` "Richmond" is Richmond, **California**) · Chesapeake — Accela Citizen Access only.

### West Virginia — nothing

| Jurisdiction | Platform | Endpoint | Volume | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| Charleston | — | — | — | **No online portal at all** — paper/in-person only | — | — | BLOCKER |
| Huntington | Tyler eSuite | — | — | Login / licensed-contractor portal only | — | — | BLOCKER |
| WV state | — | — | — | Only Census BPS aggregates (3,962 housing units authorized 2025) — counts, not records | — | — | None found |

**Verdict:** skip WV in the nightly pipeline; revisit only if a city launches open data.

### North Carolina

| Jurisdiction | Platform | Endpoint | Volume | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| **Raleigh — Building Permits** | ArcGIS | `https://services1.arcgis.com/a7CWfuGP5ZnLYE7I/arcgis/rest/services/BuildingPermits/FeatureServer/0` | **166,889**; **daily 5:30 pm** | PERMIT_NUMBER, DESCRIPTION, APPLICATION/ISSUE/FINALED dates, PERMIT_STATUS, PERMIT_TYPE, WORK_CLASS, mailing address | **YES** — `CONTRACTOR` (~93% populated, third-party stat) | Not stated | VERIFIED — ⚠️ excludes plumbing/electrical/mechanical permits |
| Charlotte / Mecklenburg Co. | ArcGIS (county-hosted) | `https://meckgis.mecklenburgcountync.gov/server/rest/services/BuildingPermits/FeatureServer/0` | **482,300**; history from 1990 | permitnum, permitdesc/stat/type, projadd, zipcode, issuedate, bldgcost, ownername + owner city/state/ZIP | **NO** — owner only | ⚠️ County policy restricts live-service commercial use — bulk-download-and-host is the compliant pattern | VERIFIED |
| **Cary — Permit Applications** | OpenDataSoft | `https://data.townofcary.org/api/explore/v2.1/catalog/datasets/permit-applications/records` | **89,538**; daily (updated 2026-12-28) | BLDS schema: permitnum, description, issue/applied/completed dates, status, address, permit/work class mapped, totalsqft, projectcost | **YES** — `contractorcompanyname`, `contractortrade`, `contractortrademapped`, `contractorphone`, contractor address; + `ownername` | **CC0** | VERIFIED — applications; filter status for issued |
| Durham — Permits (trade-split layers) | ArcGIS | `https://services2.arcgis.com/G5vR3cOjh6g2Ed8E/arcgis/rest/services/Permits/FeatureServer` — /10 Demolition (2,944), /13 Active Building (6,789), /14 Plumbing, /15 Mechanical, /16 Electrical, /20 All Dev Cases | Small active counts | Layer /13 schema is inspector-centric (inspector names, activity, status) — not a clean issued-permits schema | Not confirmed | Not stated | **PARTIAL** — probe before build; the older unified layer is stale (2022) |

**Blockers:** Greensboro — BIScheduler lookup only · Winston-Salem/Forsyth — BuildIT portal · Cumberland Co. — EnerGov (from Jul 2026) · Fayetteville — weekly CSV reports only (crude fallback). Note: Charlotte permits are issued by **Mecklenburg County**, not the city — the county feed is the right source.

### South Carolina

| Jurisdiction | Platform | Endpoint | Volume | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| Greenville (city) — Building Permits, prior 2 years | ArcGIS | `https://citygis.greenvillesc.gov/arcgis/rest/services/InfoHUB/BuildingPermits_PriorTwoYears/MapServer/0` | **4,331** (rolling 2-yr window); **updated every evening Mon–Fri** | PERMIT_NUM/TYPE, APPLICDATE, NewIssueDate, BP_STATUS, STREETADDRESS, PERMIT_VALUATION, comments | **YES** — `CONTRACTOR_NAME`, `CONT_ADDR…`; + `OWNER_NAME/ADDR` | Not stated | VERIFIED — building + demolition only, no trade permits |
| Charleston (city) — Active Permits | ArcGIS | `https://gis.charleston-sc.gov/arcgis2/rest/services/External/Applications/MapServer/20` | **18,232** | BLDS-like: PERMIT_NUMBER, DESCRIPTION, PERMIT_TYPE, WORK_CLASS, APPLICATION/ISSUE dates, VALUATION, address, ZIP | **NO** | Not stated | VERIFIED — Permits Viewer layer; a separate Hub new-construction layer (~15k) has conflicting freshness reports |
| Columbia | Socrata | `https://columbiasc.data.socrata.com/resource/cetj-imqb.json` | Endpoint real — **feed dead since Jul 2022** | permitid/number/type/workclass, dates; sample rows lack address | NO | Not stated | VERIFIED endpoint, **STALE** — do not build; live system is Tyler portal |
| Horry County (Myrtle Beach area) | ArcGIS Hub (claimed) | `gis-hcg.opendata.arcgis.com` — dataset "permits-rezoning-rolling-permits", FeatureServer URL not extracted | Mirror shows 9,745 records, newest issue **2026-12-17** | Per mirror: permit #, value, work class, description, PIN, address; HVAC replacements prominent | Unknown | — | **UNVERIFIED** — promising; extract endpoint as follow-up |

**Blockers:** Greenville County — eTrakit portal · Columbia live permitting — Tyler Access Portal.

### Georgia

| Jurisdiction | Platform | Endpoint | Volume | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| DeKalb County — Hansen Building Applications | ArcGIS | `https://dcgis.dekalbcountyga.gov/mapping/rest/services/Building_Permit_Applications/FeatureServer/0` | **97,226**; ~12k permits issued/yr; pipeline refreshes ~every 30 min | applicationNumber/Type, workType, status, application/issued/finalized dates, declared + calculated valuation, sqft, location | **Applicant contact only** — `primaryContactName/Phone/EMailAddress` (often an expediter); **no contractor-of-record** | Not stated | VERIFIED — applications; filter status/issuedDateTime; dedupe rows |
| Atlanta | ArcGIS Hub CSV / Accela | Hub dataset "All Building Permits 2019–2024" (`dpcd-coaplangis.opendata.arcgis.com`) | Static CSV through 2024 | Permit files carry **no contractor or owner field** | **NO** | "No License Provided" | **DISRUPTED** — live layer stalled in the Accela → ATL OPAL transition (newest records Jan–Nov 2026 depending on source); recheck after OPAL settles |
| Savannah | Unconfirmed | Permit Tracker map exists; third-party index: 3,743 permits, newest 2026-12-16 | ~656/30 days | Value blank on displayed records | NO (no reliable field) | — | **UNVERIFIED** — source platform/endpoint not confirmed |
| Gwinnett County — weekly PDF reports (not an API) | County website PDFs | gwinnettcounty.com "Building Permits Issued" | ~210 permits in a sample week | PDF tables | **YES (in PDFs)** | — | FALLBACK — parseable, weekly |

**Blockers:** Augusta — CityView portal · Columbus — Tyler EnerGov (CCG map-layer lead UNVERIFIED) · Athens-Clarke — Clariti, account-only, **no public search** · Fulton Co. — Accela/SAGES, little machine-readable data (permitting is by its cities) · Cobb Co. — Accela, site-plan records only.

### Florida

| Jurisdiction | Platform | Endpoint | Volume | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| **Miami-Dade County — Permit Data** | ArcGIS (table) | `https://services.arcgis.com/8Pc9XBTAsYuxx9Ny/arcgis/rest/services/miamidade_permit_data/FeatureServer/0` | **498,497**; prior 2 years → present; updated 2026-12-17 | PermitNumber, PermitType, PermitIssuedDate, ApplicationDate, EstimatedValue (string), use descriptions, FolioNumber, OwnerName | **YES** — `ContractorName`, `ContractorNumber`, `ContractorPhone`, `ContractorAddress/City/State/Zip` | Custom License (Hub) | VERIFIED — flagship. Unincorporated county + served municipalities; **not** City of Miami; no ZIP/coords (join on Folio) |
| **Orlando — Permit Applications** | Socrata | `https://data.cityoforlando.net/resource/ryhf-m453.json` | ~59,102 building permits Dec 2024–Dec 2026 (third-party compile); daily; updated 2026-12-28 | permit_number, application_type, worktype, permit_address, processed/issue dates, estimated_cost, project_name, status, sqft, parcel | **YES** — `contractor`, `contractor_name`, `contractor_address`; + owner names | Not stated | VERIFIED |
| Orange County — Building Permits | ArcGIS (table) | `https://services1.arcgis.com/j8dqo2DJE7mVUBU1/arcgis/rest/services/Building_Permits/FeatureServer/0` | **54,589** | Record #, Record_Type, Permit_For, Date_Submitted (string), Record_Status, Address, Issued Date (string) | **YES** — `Contractor_Name` | Not stated | VERIFIED endpoint + schema — ⚠️ `hasStaticData: true` (snapshot-style); **confirm refresh cadence at build** |
| Hillsborough County — Issued Permits | ArcGIS (two services) | County: `https://maps.hillsboroughcounty.org/arcgis1a/rest/services/SDEMapServices/RegulatoryZoning/FeatureServer/3` · AGOL dashboard: `https://services.arcgis.com/apTfC6SUmnNfnxuF/ArcGIS/rest/services/AccelaDashBoard_MapService20211019/FeatureServer/0` | **175,619** (county layer) / **112,024** (AGOL layer, updated 2026-10-30) | PERMIT #, COMP_TYPE, STATUS, Issued, PARCEL_NO, ADDRESS, VAL_TOTAL, PERMIT_TYPE, JOB_TITLE; trades/yr (3rd-party): Mechanical 12,326 · Roofing 11,103 · Plumbing 7,013 · Solar 2,229 | **NO** | Not stated | VERIFIED (both counts) — pick one source at build; AGOL layer is the actively-pulled one |
| Tampa (city) — Permits | ArcGIS | `https://arcgis.tampagov.net/arcgis/rest/services/Planning/PermitsAll/FeatureServer/0` (+ `…/Planning/SingleFamilyPermits/FeatureServer/0`) | **2,531** active only / 1,061 single-family | APPLICATION_TYPE/STATUS, OPENED_DATE, RECORD_ID | **NO** | Not stated | VERIFIED but **narrow** — active permits only, no history; full search is Accela portal |
| Fort Lauderdale — Building/Land Use Permits | ArcGIS MapServer | `https://gis.fortlauderdale.gov/arcgis/rest/services/GeneralPurpose/gisdata/MapServer/27` | **91,027** (count verified) | Schema **not inspected** (general-purpose layer); city GIS FAQ says permit data may update daily | Unknown | Not stated | **PARTIAL** — inspect fields at build |
| Cape Coral — Building Permits | ArcGIS Hub + EnerGov | `capecoral-capegis.opendata.arcgis.com/datasets/building-permits` — FeatureServer URL not extracted | Third-party indexes conflict (newest permit Oct 2026 vs collected Dec 2026) | Issue/expiration dates, address, type, description (per OKFN census) | Unknown | City open-data policy | **UNVERIFIED** — extract endpoint as follow-up; AGOL "March 2025 snapshot" services are NOT the live feed |
| Lee County — monthly PDF reports (not an API) | County PDFs | leegov.com "Building Permits Issued" | Monthly, by type (Roofing, Pool…) | Issue Date, Case #, Value, **Owner, Contractor**, Site Address, Description | **YES (in PDFs)** | — | BLOCKER for API (Accela eConnect portal) — contractor-rich PDF fallback |
| St. Petersburg / Pinellas Co. | File download | Pinellas Property Appraiser **RP_PERMITS** countywide file (refreshed daily per guides) | Countywide | Appraiser permit table (not inspected) | Unknown | — | PARTIAL — daily file, not an API; city = Click2Gov search-only, county = Accela |

**Blockers:** Jacksonville — no public feed found · Broward County — ePermits search-only (municipalities permit separately) · Palm Beach County — ePZB portal; county charges [amount]/search for certified open-permit searches · Sarasota — portal only.

---

## 4. State-level datasets (consolidated)

| State | Dataset | Verdict |
|---|---|---|
| CT | DECD Annual Construction Report (`wmfh-25km`) + Housing Data Hub layer (`cudc-kvkv`) | Town × year unit counts — market sizing only. CHFA monthly file dead since 2022. **eLicense `ngch-56tr` is the one state-level asset with contractor names** (2.69M credentials) |
| NY | data.ny.gov | **No state permit feed.** Federates NYC DOB datasets (same IDs) + dead Albany archive only |
| NJ | DCA Construction Permit Data (`w9se-dmra`) | 2.68M records but **no street address/owner/work type** — volume signal only |
| MD | HB1193 Statewide Building Permit Data (`bjy7-trsw`) | **The one genuinely lead-grade state feed**: address-level, job cost, work description, 2025+, monthly, Public Domain — but no contractor names, and only 13 jurisdictions so far |
| MA, RI, PA, DE, VA, WV, NC, SC, GA, FL, ME, VT, NH, DC | — | No state-level building-permit dataset found in any of them (DE and VT state catalogs verified empty for permits; ME's state Socrata portal is defunct; NH GRANIT and VT Geodata are GIS clearinghouses with no permit layer) |

## 5. Portal-only blockers — the pattern

Across 18 jurisdictions the same five vendor portals account for nearly every blocked market, none with a public bulk API: **Tyler EnerGov Citizen Self Service** (Bridgeport CT, Manchester CT, Albany NY, Columbus GA, Concord NH, Portland ME, Cumberland Co. NC…), **OpenGov / ViewPoint Cloud** (Stamford, Danbury, New Britain, Meriden, Bristol, Torrington CT; Mount Vernon NY; Portsmouth NH; Providence RI current; Springfield MA; Frederick MD…), **CitySquared/Municity** (New Haven, Greenwich, Fairfield CT; Yonkers, New Rochelle NY), **Accela Citizen Access** (Chesapeake VA, Cobb/Fulton GA, Lee Co. FL, Tampa full records…), and **paper/PDF-only** towns (Waterbury CT, Manchester + Nashua NH, Bangor ME, Troy + Binghamton NY, Charleston WV). Coverage of these markets would require a vendor data agreement, FOIA/records arrangements, or an explicit scraping decision — none is a nightly-API build. The single largest potential unlock is **CRCOG's viewmypermitct.org** (~50 CT towns) if CRCOG ever exposes data.

## 6. Traps documented (do not re-chase)

1. **Raleigh, NC's** BLDS ArcGIS layer (with full contractor fields) surfaces in CT *and* ME searches — it is not a New England feed.
2. **DC "Construction Permits"** = DDOT public-space permits. The building feed is `FEEDS/DCRA`.
3. **Richmond, VA vs Richmond, CA** — Socrata `wvki-3zu9` is California.
4. **data.ct.gov `pqrn-qghw`** is parcels/CAMA, not "permits for all 169 towns" as a circulating doc claims.
5. **Stale-feed traps:** Providence RI (ends Jan 2020), Syracuse NY (stalled Aug 2025), Columbia SC Socrata (dead Jul 2022), Auburn ME (Aug 2017 snapshot), Rochester's old `AllBuildingPermitsFinalV4` (frozen 2021), Durham's unified layer (stale 2022), PG County MD legacy file (Momentum-era fragmentation), Atlanta (OPAL transition).
6. **Applications ≠ issued permits** in Fairfax, DeKalb, Cary, Orlando, Tampa — always filter on status/issue-date fields before digesting.

## 7. Follow-up verification queue (UNVERIFIED leads worth one direct pass each)

Rochester layer 30 record count (re-test from production host) · Worcester per-layer counts · Burlington VT BTVstat Hub datasets (the only VT lead) · Allentown PA "EnerGov Building Permits Current" FeatureServer · Arlington VA dataset endpoint · Horry County SC Hub FeatureServer URL · Cape Coral Hub FeatureServer URL · Savannah GA source platform · Atlanta post-ATL OPAL feed (recheck) · Columbus GA CCG map layers · Durham layer /13 schema probe · Fort Lauderdale layer /27 schema · Orange County FL refresh cadence · Loudoun `NAME` field semantics · Milford CT current-month report (cadence check before the scrape pilot) · Utica NY GovWell (watch for a public API) · Syracuse monthly re-probe.

---

*Research files with full verification logs: `research/ct.md`, `research/ny.md`, `research/midatlantic-newengland.md`, `research/southeast.md`, `research/concentration.md`. All verification was read-only against public endpoints on 2026-12-29; no accounts, signups, or API keys were created.*
