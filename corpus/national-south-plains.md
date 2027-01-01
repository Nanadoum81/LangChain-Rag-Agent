# Lead Central — South / Plains Permit Feed Scan (TN, AL, MS, AR, LA, KS, NE, SD, ND)

**Built:** 2026-12-29 · **Scope:** 9 states — Tennessee, Alabama, Mississippi, Arkansas, Louisiana, Kansas, Nebraska, South Dakota, North Dakota (survey depth).
**Purpose:** National feed scan for Lead Central. A feed is **LEAD-GRADE** only if it carries street addresses AND some contractor/applicant identity.
**Method:** Every feed marked VERIFIED LIVE had its actual API queried live on 2026-12-29 (Socrata `count(*)` + sample rows + field lists; ArcGIS `?f=pjson` + `returnCountOnly` + min/max statistics + newest-record samples; CKAN DataStore counts; one bulk CSV fully downloaded and row-counted). Search-only evidence is tagged **VERIFIED (SEARCH)**. Counts, spans and fill rates below are exactly as returned by the APIs on 2026-12-29 — nothing estimated.
**Key:** none for every VERIFIED feed (Socrata/ArcGIS/CKAN all keyless at survey rate).

**Lead-grade feeds found (VERIFIED LIVE):** New Orleans ×2 (Socrata) · Baton Rouge (Socrata) · Nashville (ArcGIS) · Knoxville/Knox County (ArcGIS) · Chattanooga (daily bulk CSV via ArcGIS Hub) · Montgomery AL (ArcGIS) · Bismarck ND (ArcGIS, full permit-system layer).

**Trap avoided:** the ArcGIS service `services.arcgis.com/v400IkDOw1ad7Yad/.../Building_Permits_Pending` that surfaces in Omaha, Wichita and Little Rock searches was queried live — it is **City of Raleigh, NC** data (`publisher: 'City of Raleigh'`, Wake County addresses). It is not a feed for any city in this scan and is excluded everywhere below.

---

## Tennessee — VERIFIED LIVE (lead-grade)

CBP 2023 contractor establishments: 9,924 (trade subset 3,637).

| Jurisdiction | Platform | Endpoint | Volume / history | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| Nashville / Metro Davidson | ArcGIS FeatureServer | `https://services2.arcgis.com/HdTo6HJqh92wn4D8/arcgis/rest/services/Building_Permits_Issued_2/FeatureServer/0` | **29,399** records · `Date_Issued` 2023-12-26 → **2026-12-28** (rolling ~3-yr window) · portal states updated daily | `Address, City, ZIP, Const_Cost, Permit_Type_Description, Purpose, Parcel` + `Contact` | **YES** — `Contact` carries business names (newest samples: "JADORE LUXURY HOMES LLC", 992 WINDROWE DR, [amount]demolition; "DURANTE COMPANIES INC", 3909 HILLSHIRE DR, [amount]addition). Caveat: field is labeled Contact, not Contractor | Metro Nashville Open Data Policy (Executive Order 18), per portal | **VERIFIED LIVE — LEAD-GRADE** |
| Knoxville / Knox County | ArcGIS FeatureServer | `https://services1.arcgis.com/QWaOgwdmpqI9HUzf/arcgis/rest/services/BuildingPermits_KNO/FeatureServer/0` | **31,836** records · `DATEISSUED` 2015-01-02 → **2026-10-01** (newest ≈3 months behind query date — monitor cadence) | `ADDRESS, CONTRACTOR, OWNER, PERMITVALUE, PERMITTYPE, DESCRIPTION, SQFEET` | **YES** — `CONTRACTOR` populated on **31,093 of 31,836 (97.7%)**; newest sample: "NORTHSHORE CONSTRUCTION INC", 1720 NATHANS COVE WAY, [amount]SFR | Not stated in service metadata | **VERIFIED LIVE — LEAD-GRADE** |
| Knoxville / Knox County (secondary) | ArcGIS FeatureServer | `https://services1.arcgis.com/QWaOgwdmpqI9HUzf/arcgis/rest/services/LDTM_Permits/FeatureServer/0` | **10,183** records · `DATEISSUED` 2024-01-02 → **2025-12-02** (stale — superseded by BuildingPermits_KNO above) | Same schema family: `ADDRESS, CONTRACTOR, OWNER, PERMITVALU, PERMITTYPE` | YES (samples: "SUMMIT CONTRACTING GROUP INC.") | Not stated | VERIFIED LIVE but **STALE** — use BuildingPermits_KNO |
| Chattanooga | ArcGIS Hub — bulk CSV (`All Permits`, file `public_all_permits_daily.csv`) | Item `9937e99e93de467eae5f592061c2672c` on data.chattanooga.gov · data URL `https://www.arcgis.com/sharing/rest/content/items/9937e99e93de467eae5f592061c2672c/data` | **219,649 data rows** (full 78,402,320-byte file downloaded and counted 2026-12-29) · max `issueddate` **2026-12-28** · AGOL item modified 2026-12-29 · filename/metadata say **daily** refresh | Full BLDS schema: `originaladdress1, originalcity/state/zip, contractorcompanyname, contractortrade, contractorlicnum, contractorphone, contractoremail, estprojectcost, permittype, workclass, statuscurrent, pin` | **YES** — `contractorcompanyname` populated on **46,593 of 219,649 rows (21%)**; newest sample: "Donovon Moore", 5053 HUNTER RD, issued 2026-12-28 | Not stated on the Hub item | **VERIFIED LIVE — LEAD-GRADE** (bulk-file pattern, not a query API) |
| Memphis / Shelby County | ArcGIS FeatureServer (DPD Building Permits) | `https://services2.arcgis.com/saWmpKJIUAjyyNVc/arcgis/rest/services/DPD_Building_Permits/FeatureServer/0` | **28,825** records · `Issued_Date` 2021-01-04 → **2026-11-30** | `Address, City, ZIP_Code, Valuation, Sub_Type, Construction_Type, Description` | **NO** — no contractor/applicant field exists in the layer | Not stated | **EXISTS NOT LEAD-GRADE** (address + valuation only; building permits only — no electrical/plumbing/mechanical) |

**Blockers / negatives:** Clarksville — City Self-Service Portal only; no open-data permit dataset found (RefPages: "does not currently list an online permit database") — **NO PROGRAMMATIC FEED**. Chattanooga's old Socrata portal is dead (Socrata catalog API returns `Domain not found: chattadata.chattanooga.gov`); the city relaunched at data.chattanooga.gov (ArcGIS Hub) in Dec 2025. Sibling Knoxville services checked live and rejected: `AllPermits_2024` (3 rows — summary counts only), `CountyPermits_LDTM` (8 rows — summary), `NonResPermit` (18 rows — summary), `ResPermits` (15 rows — summary).

**State verdict: VERIFIED LIVE (lead-grade)** — Nashville, Knoxville, Chattanooga.

---

## Louisiana — VERIFIED LIVE (lead-grade)

CBP 2023 contractor establishments: 6,710 (trade subset 2,936).

| Jurisdiction | Platform | Endpoint | Volume / history | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| New Orleans — Permits - BLDS | Socrata | `https://data.nola.gov/resource/72f9-bi28.json` · meta `https://data.nola.gov/api/views/72f9-bi28` | **472,880** records · `issuedate` 2001-11-16 → **2026-12-23** | `originaladdress1, originalcity/state/zip, contractorcompanyname, contractortrade, contractorlicnum, contractorstatelic, estprojectcost, permittype, workclass, statuscurrent, pin, fee` | **YES — best schema in this scan** — `contractorcompanyname` populated on **298,367 of 472,880 (63%)**, with license # and trade (samples: "Roofing Solutions, LLC", trade "Contractor - LA Resident", 2110 Cypress Acres Dr; "Ronald Francis Jouandot, II", Electrical, lic 07LEL-00369, 833 Dauphine St) | **CC0 1.0** | **VERIFIED LIVE — LEAD-GRADE** |
| New Orleans — Permits | Socrata | `https://data.nola.gov/resource/rcm3-fn58.json` · meta `https://data.nola.gov/api/views/rcm3-fn58` | **352,104** records · city data from 2012-01-01, metadata says updated nightly · newest sampled `issuedate` **2026-12-28** | `address, owner, applicant, contractors, constrval, type, code, filingdate, issuedate, pin, landuse, zoning` | **YES** — `applicant` + `contractors` (samples: 1628 Dufossat St, applicant "William Floyd Schell III", issued 2026-12-28; 5218 Elysian Fields Ave, contractors "Michael J Saia", [amount]) | **CC0 1.0** | **VERIFIED LIVE — LEAD-GRADE** |
| Baton Rouge / East Baton Rouge Parish — EBR Building Permits | Socrata | `https://data.brla.gov/resource/7fq7-8j7r.json` · meta `https://data.brla.gov/api/views/7fq7-8j7r` | **145,863** records · `issueddate` 2011-10-10 → **2026-12-24** (an earlier same-day count read 146,837; the dataset appears to have been reloaded between queries — 145,863 is the stable repeated value) | `address, streetaddress, city1, zip, ownername, applicantname, contractorname, contractoraddress, projectvalue, permittype, projectdescription, permitfee, lat/long` | **YES** — `contractorname` populated (non-null, not 'N/A') on **81,840 of 145,863 (56%)**; note newest samples (2026-12-24) show contractorname "N/A" on small/occupancy permits | **PUBLIC_DOMAIN** (dataset metadata) | **VERIFIED LIVE — LEAD-GRADE** |

**Blockers / negatives:** Shreveport — MyGovernmentOnline (MGO Connect) portal only, no open-data portal found — **NO PROGRAMMATIC FEED**. Jefferson Parish — MGO Connect only (RefPages: "No online permit database on file") — **NO PROGRAMMATIC FEED**.

**State verdict: VERIFIED LIVE (lead-grade)** — New Orleans (two datasets) and Baton Rouge; strongest state in this scan.

---

## Alabama — VERIFIED LIVE (lead-grade, Montgomery)

CBP 2023 contractor establishments: 6,876 (trade subset 2,965).

| Jurisdiction | Platform | Endpoint | Volume / history | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| Montgomery — Construction Permit Data | ArcGIS FeatureServer | `https://gis.montgomeryal.gov/server/rest/services/HostedDatasets/Construction_Permits/FeatureServer/0` | **48,279** records · `IssuedDate` 2021-01-04 → **2026-11-10** (newest record ≈7 weeks behind query date) | `PhysicalAddress, ContractorName, OwnerName, OwnerAddress, EstimatedCost, FinalValue, PermitDescription, ProjectType, JobDescription, PermitNo, ParcelNo` | **YES** — `ContractorName` (mostly license holders' personal names; samples: "CURTIS HOWARD", 10620 CHANTILLY PKWY, FinalValue [amount]; "ERIC DOUGLAS", 3423 KNOTTS DR) | Not recorded in service metadata | **VERIFIED LIVE — LEAD-GRADE** |
| Huntsville — BuildingPermits / OccupancyCerts | ArcGIS MapServer (Licenses/BuildingPermits, layers 0 + 1) | `https://maps.huntsvilleal.gov/server/rest/services/Licenses/BuildingPermits/MapServer/0` | Not countable from here — see Status | Per third-party read of the live layer: Address, PermitID, work type, occupancy, Contract Amount / Actual Cost, Permit Issue Date; building permits since Nov 2020; building permits only (no electrical/plumbing/mechanical/gas/roofing), no ZIP | **NO** (per contractorrecords' 2026-10-19 read of the layer; their slice: 5,398 issued Oct 2024–Sep 2026) | — | **EXISTS NOT LEAD-GRADE — VERIFIED (SEARCH)**. Live query attempted 2026-12-29: the server accepts the TLS handshake then closes the connection ("Empty reply from server") from this network, so no count was taken |
| Birmingham — Building Permits and Valuations | CKAN DataStore (data.birminghamal.gov) | Dataset `building-permits-and-valuations-2017` · API `https://data.birminghamal.gov/api/3/action/package_show?id=building-permits-and-valuations-2017` | DataStore CSV resources queried live: **920 rows (2017)**, **3,061 (2016)**, **1,431 (2015)** — nothing newer; dataset metadata last modified 2017-06-29 | DataStore fields are only `Case No, Address, Issued` (samples: BLD2017-00465, 612 HAGOOD ST) | **NO** | **CC-BY** (dataset license) | **EXISTS NOT LEAD-GRADE** — stale (2015–2017) and minimal fields; the city's current permitting is Accela Online Permit Center (search-only, no bulk API found) |

**Blockers / negatives:** Mobile — no city open-data feed found; third-party PermitGrab tracks 8,212 permits (newest 2026-12-20) and states contractor names are not available for Mobile — **NO PROGRAMMATIC FEED** found.

**State verdict: VERIFIED LIVE (lead-grade)** via Montgomery only; Huntsville exists but is not lead-grade; Birmingham's open data is a dead 2015–2017 snapshot.

---

## Mississippi — NO PROGRAMMATIC FEED

CBP 2023 contractor establishments: 3,062 (trade subset 1,302). As expected, thin — verified honestly: no Socrata, ArcGIS, or CKAN permit feed was found for any Mississippi city checked.

| Jurisdiction | What was checked | Result |
|---|---|---|
| Jackson | OpenGov portal `jacksonms.portal.opengov.com` (applications/status search) | No bulk dataset or API — **NO PROGRAMMATIC FEED** |
| Gulfport | City permitting pages (usbuildingdepartment listing) | No online permit portal at all — PDF applications via SharePoint drop box / in person — **NO PROGRAMMATIC FEED** |
| Hattiesburg | City site (hattiesburgms.com) | Minor routine repairs online only; all other applications in person; no portal/feed — **NO PROGRAMMATIC FEED** |

**State verdict: NO PROGRAMMATIC FEED** (portal checks documented above; all search-level evidence).

---

## Arkansas — NO VERIFIED LIVE lead-grade feed (one search-evidenced lead)

CBP 2023 contractor establishments: 4,864 (trade subset 2,138).

| Jurisdiction | Platform | Endpoint | Volume / history | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| Fayetteville — Permit layer | ArcGIS MapServer | `https://maps.fayetteville-ar.gov/server/rest/services/Permits/MapServer/0` | **61,874** records · `ISSUEDATE` 2003-11-19 → **2026-12-28** (live) · each record links to the city's EnerGov portal (`egov.fayetteville-ar.gov`) | `FULLADD, PERMITNUMBER, PM_TYPE, PM_WCLASS, DESCRIPTION, VALUE, PM_STATUS, ISSUEDATE, FINALIZEDATE` | **NO** — no contractor/applicant field in the layer | Not stated | **EXISTS NOT LEAD-GRADE — VERIFIED LIVE** |
| Little Rock | City open-data page export + GIS (claimed) | No API endpoint located | Third parties claim: full permit export 2019–present + weekly Building Report with permit #, issue date, address, work class, declared value, sq ft and **contractor** (buildpermitsignal); PermitMint claims 43,704 permits / 2,352 contractors sourced from "City GIS Portal (ArcGIS)" | Claimed: address + contractor + value | **YES (claimed)** | — | **UNVERIFIED** — the City of Little Rock ArcGIS org (`services.arcgis.com/ae4pGnJE2BadeaiV`) was enumerated live on 2026-12-29 and contains **no permits service**; `gis.littlerock.gov` closes connections from this network. The claimed export was not located or queried. Follow-up lead, not a build target yet |

**Blockers / negatives:** Fort Smith — CityView portal (launched 2025) + a weekly permit detail report emailed Mondays (buildpermitsignal); no bulk API found — **NO PROGRAMMATIC FEED**. Springdale — monthly building permit report (MyGov) posted early each month; no API — **NO PROGRAMMATIC FEED**.

**State verdict: NO VERIFIED LIVE lead-grade feed.** Fayetteville is live but names no contractor; Little Rock is the one follow-up (locate the claimed export/Building Report source).

---

## Kansas — EXISTS NOT LEAD-GRADE

CBP 2023 contractor establishments: 5,990 (trade subset 1,999).

| Jurisdiction | Platform | Endpoint | Volume / history | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| Overland Park — Building Permits | ArcGIS FeatureServer | `https://services1.arcgis.com/YQsWDBr0DjMtoTQo/arcgis/rest/services/Building_Permits/FeatureServer/0` | **14,878** records · `IssueDate` 2024-01-02 → **2026-12-28** (live) | `MainAddressLine1/2, CaseNumber, PermitType, WorkClass, Description, Valuation, SquareFeet, ApplyDate, IssueDate, TotalFeeAmount, WARD` | **NO** — no contractor field (newest samples: 9549 W 116TH TER, [amount]EP; 10701 W 91ST TER, [amount]EP). Corroborated by third-party reads: "Overland Park doesn't publish contractors" | Not stated | **EXISTS NOT LEAD-GRADE — VERIFIED LIVE** |
| Wichita — MABCD Permits | ArcGIS MapServer (city GIS) | `https://gismaps.wichita.gov/ageweb2/rest/services/MISC/MABCD/MapServer` (also at `.../rest/services/MABCD/MapServer`) | Not countable — see Status | Per contractorrecords' read of the underlying SDE layer: 54,579 issued Oct 2024–Sep 2026 in their slice (Roofing 34%, Plumbing 21%, Electrical 15%); dated by application date, no issue date | **NO** (per the same read: names no contractor; too few addresses/owners) | — | **EXISTS NOT LEAD-GRADE — access blocked**: both service paths return ArcGIS error **499 "Token Required"** when queried live 2026-12-29; the older `gis.wichita.gov` host returns HTTP 500. Not publicly queryable |

**Blockers / negatives:** Kansas City, KS (Unified Government of Wyandotte County) — Accela Citizen Access search only (by address/permit #/contractor), no bulk feed — **NO PROGRAMMATIC FEED**. ⚠️ Do not substitute Kansas City, **MO**'s Socrata dataset (`data.kcmo.org` `w8jz-wjgn`) — that is the Missouri city. Topeka — the city ArcGIS server (`maps.topeka.gov`) was enumerated live (OpenData base layers + Hosted, LandUsePlanning, CityProcesses, Metrics folders): **no building-permit service exists there**; the city's monthly PDF Permit Catalog does name contractors in text (e.g. "CONTRACTOR: KBS CONSTRUCTORS") but a PDF is not a programmatic feed; a new Tyler EnerGov portal launched Sep 2026 (search-only) — **NO PROGRAMMATIC FEED**.

**State verdict: EXISTS NOT LEAD-GRADE** — Overland Park is live and current but publishes no contractor identity; Wichita is token-locked and (per third-party read) also names no contractor.

---

## Nebraska — NO PROGRAMMATIC FEED (verified checks below)

CBP 2023 contractor establishments: 5,668 (trade subset 1,772).

| Jurisdiction | What was checked (live, 2026-12-29) | Result |
|---|---|---|
| Omaha | AGOL searches ("Omaha building permits", "City of Omaha permits") → no permit feature service; Douglas-Omaha GIS (DOGIS, org `pDAi2YK0L0QxVJHj`) service list enumerated — its only permit-named service, `ETJ_Permit_Query`, was queried live: **9 records, a directory of which town issues ETJ permits** (fields: TOWN, PERMITS_ISSUED_BY, PHONE_NUM…), not permit data. City permit search runs through the Omaha Planning online applications portal (Accela-type, search-only). Third-party aggregators (e.g. physical-layer.com) resell Omaha permit filings, which implies a non-public source | **NO PROGRAMMATIC FEED** |
| Lincoln | Lancaster County Assessor's "Permits" layer is cited by contractorrecords (7,020 permits on Lincoln addresses, Oct 2024–Sep 2026 slice; **names no contractor**; building permits only — stand-alone electrical/plumbing/HVAC excluded; status is appraiser review, not permit status). Live query attempted: `maps.lincoln.ne.gov` returns **HTTP 403**, `gis.lancaster.ne.gov` closes the connection — layer unreachable from this network. City's own search is Accela Citizen Access (`permits.lincoln.ne.gov`) | **EXISTS NOT LEAD-GRADE — VERIFIED (SEARCH)**; live verification blocked (403 / connection closed) |

**State verdict: NO PROGRAMMATIC FEED** for lead purposes — Omaha has no public feed at all; Lincoln's assessor layer exists per third-party read but names no contractor and could not be queried live from here.

---

## South Dakota — EXISTS NOT LEAD-GRADE

CBP 2023 contractor establishments: 2,829 (trade subset 847).

| Jurisdiction | Platform | Endpoint | Volume / history | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| Sioux Falls — Building Permits | ArcGIS MapServer | `https://gis.siouxfalls.gov/arcgis/rest/services/Data/Community/MapServer/3` | **184,454** records · `ISSUEDATE` 2015-01-02 → **2026-12-23** (live) | `MAINADDRESS, PERMITNUMBER, PERMITTYPE, WORKCLASS, VALUATION, APPLYDATE, ISSUEDATE, FINALIZEDATE` + `contractor_name` | **NO — field exists but is empty**: live count of `contractor_name IS NOT NULL` = **0 of 184,454**; newest samples (3317 N Yukon Ave, Permit-RB-420056-2026, Electrical, [amount]) have contractor_name null | Not stated | **EXISTS NOT LEAD-GRADE — VERIFIED LIVE** (address + valuation + work class are good; contractor identity is published nowhere in the layer) |

**Blockers / negatives:** Rapid City — eTRAKiT search portal (`permits.rcgov.org/etrakit`) + monthly PDF permit/valuation reports on rcgov.org; no bulk API found — **NO PROGRAMMATIC FEED**.

**State verdict: EXISTS NOT LEAD-GRADE** — Sioux Falls is a large, current feed with a contractor field the city does not populate.

---

## North Dakota — VERIFIED LIVE (lead-grade, Bismarck)

CBP 2023 contractor establishments: 2,277 (trade subset 776).

| Jurisdiction | Platform | Endpoint | Volume / history | Key fields | Contractor? | License | Status |
|---|---|---|---|---|---|---|---|
| Bismarck — Building Permit Activity (full permit-system layer) | ArcGIS FeatureServer (service `Map1`, layer 0) | `https://services1.arcgis.com/XxHmL09eFqJWI0gE/arcgis/rest/services/Map1/FeatureServer/0` | **22,817** records · `ISSUED` 2008-11-28 → **2026-12-23** (live) | Full Accela-style schema: `SITE_ADDR, SITE_CITY/ZIP, CONTRACTOR_NAME, APPLICANT_NAME, OWNER_NAME, JOBVALUE, PermitType, PermitSubType, STATUS, PERMIT_NO, APPLIED/APPROVED/ISSUED/FINALED dates, BLDG_SF, NO_UNITS` | **YES** — `CONTRACTOR_NAME` populated in newest samples (issued 2026-12-23: 3100 RAILROAD AVE, contractor/applicant "ND DEPT OF CORRECTIONS"; 5313 COBALT DR, [amount]contractor "TBD" — some records are owner/self or TBD, fill rate not measured) | Not stated | **VERIFIED LIVE — LEAD-GRADE** |
| Bismarck / Bismarck-Mandan MPO — MPO Building Permits | ArcGIS FeatureServer | `https://services1.arcgis.com/XxHmL09eFqJWI0gE/arcgis/rest/services/MPO_Building_Permits/FeatureServer/0` | **12,049** records · `ISSUE_DATE` stored as text (e.g. '9/9/2025'); reliable span not derivable | `STREET_ADD, SUBDIVISIO, TYPE, DESCRIPTIO, SQ_FT, DWELLING_U, YEAR` | **NO** — no contractor, no valuation | Not stated | **EXISTS NOT LEAD-GRADE** — superseded by the Map1 layer above for the same city |

**Blockers / negatives:** Fargo — City Permitting & Licensing portal is search-only (address/permit #/name; advanced search needs sign-in). The city publishes periodic permit lists in news posts (a Dec 29, 2026 post listed 50+ permits with contractor names in prose) but no ArcGIS/Socrata feed was found — **NO PROGRAMMATIC FEED**.

**State verdict: VERIFIED LIVE (lead-grade)** via Bismarck's full permit-system layer — the surprise of this scan: the smallest state checked has a complete contractor-name feed.

---

## Cross-scan notes

- **Pattern reuse:** Socrata (NOLA ×2, Baton Rouge) and ArcGIS FeatureServer (Nashville, Knoxville, Montgomery, Bismarck, Overland Park, Sioux Falls, Memphis, Fayetteville) match the two adapter patterns Lead Central already runs. Chattanooga is a third pattern (daily bulk CSV, BLDS schema — same column family as NOLA BLDS, so the BLDS field mapping largely transfers).
- **Richest schemas:** NOLA BLDS and Chattanooga (contractor company + trade + license # + phone/email + cost). Bismarck Map1 is a full permit-system export (applicant + contractor + owner + job value).
- **Contractor fill rates measured live:** Knoxville 97.7% · NOLA BLDS 63% · Baton Rouge 56% · Chattanooga 21% · Sioux Falls 0% (field present, never populated).
- **Stale/lagging feeds to monitor before building:** Knoxville BuildingPermits_KNO (newest 2026-10-01), Montgomery (newest 2026-11-10), Memphis (newest 2026-11-30 — and no contractor field anyway).
- **Access blocks hit from this network (documented, not worked around):** Wichita ArcGIS token-required (499); Huntsville and Little Rock city servers close connections; Lincoln/Lancaster 403/closed. These may be reachable from other networks — worth one recheck from the build environment before final adapter decisions on Huntsville (moot for leads: no contractor field) and Little Rock (the only one that matters — claimed contractor data).
