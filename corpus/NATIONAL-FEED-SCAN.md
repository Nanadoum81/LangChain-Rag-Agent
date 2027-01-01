# Lead Central — National Permit Feed Scan (the 31 not-yet-researched states)

**Built:** 2026-12-29 · **Scope:** WA, OR, CA, NV, ID, MT, WY, UT, CO, AK, HI, ND, SD, NE, KS, OK, TX, MN, IA, MO, AR, LA, WI, IL, MS, MI, IN, KY, TN, AL, OH — every state not covered by the Eastern Seaboard map (`EASTERN-SEABOARD-FEED-MAP.md`) or already in production (AZ, CT).
**Rule applied (Emmanuel, Dec 29, 2026):** a state goes on the coverage map ONLY when its feed is verified live and mapped. States proven to have no programmatic feed are documented here and stay off. Everything else stays in the background until live.
**Method:** Every VERIFIED claim had its actual API queried live on 2026-12-29 (Socrata `count(*)` + sample rows + metadata, ArcGIS `?f=pjson` + `returnCountOnly` + samples/statistics, CKAN package/datastore reads, bulk-file row counts). Claims resting on search extracts or third-party reads only are tagged **VERIFIED (SEARCH)**. No accounts created, no API keys requested, no purchases. **No verified feed in this scan requires a key** (Wichita's is the one token-locked exception — see KS).
**Headline:** **15 of 31 states have a verified-live, lead-grade feed today** — including the two biggest contractor markets in the country (CA #1, TX #2). 8 states have feeds that exist but fail the lead test (no contractor identity, empty contractor fields, token-locked, or a closed snapshot). 8 states have no programmatic feed at all.
**Detail files:** `research-national/texas-oklahoma.md` · `research-national/california.md` · `research-national/pacific-northwest.md` · `research-national/mountain.md` · `research-national/great-lakes.md` · `research-national/midwest.md` · `research-national/south-plains.md` · `research-national/hawaii.md` · CBP working data in `research-national/cbp-national.json`.

---

## 1. Ranked build order — verified-live, lead-grade feeds

Ranked by **feed volume × contractor-identity quality (fill rate, license/phone presence) × state contractor concentration (CBP 2023) × build ease (existing Socrata/ArcGIS patterns first)**. Counts are live reads on 2026-12-29.

| # | Feed | Records | Contractor identity | Why it ranks here |
|---|---|---|---|---|
| 1 | **Austin, TX** — Socrata `3syk-w9eu` | **2,391,635** | YES — company name on 1,201,814 rows + full name, phone, trade, applicant | Largest lead-grade feed in the national scan, in the #2 state (41,709 establishments). Same-day issuance (max issue_date 2026-12-29). Socrata — the pattern the pipeline already runs. Public Domain. |
| 2 | **San Francisco, CA** — Socrata pre-joined view `cw8k-gwb7` (contacts `3pee-9qhc`) | **861,582** (contacts table 1,044,908; full permit-contacts view 1,738,523) | YES — firm_name + license #s, role="contractor", via join on permit_number | #1 state (70,626 establishments). Nightly, newest data 2026-12-29. PDDL. The join is one extra step; the pre-joined view removes even that. |
| 3 | **Chicago, IL** — Socrata `ydr8-5enu` | **856,246** | YES — contractor contact slots; 679,376 rows with a contractor in slots 1–2 | IL is the #3 state in this scan (24,894). Daily, issued through 2026-12-28, reported_cost present. Caveat: no property ZIP field. |
| 4 | **San Diego County, CA** — Socrata `red2-qccu` (+ contractors `4ju2-mf55`) | **468,776** (contractor table 311,121) | YES — name, address, **phone** on the permit row; companion table adds license #, trade, phone, email | Richest schema in CA. County feed — covers the unincorporated + contract-city sprawl the city feed misses. |
| 5 | **Columbus, OH** — ArcGIS FeatureServer | **694,689** | YES — `APPLICANT_BUS_NAME` | OH #5 state (17,772); CC0; value present; issued through 2026-12-27. ArcGIS — existing pattern. |
| 6 | **New Orleans, LA** — Socrata BLDS `72f9-bi28` | **472,880** | YES — 63% populated + trade + license # | Best schema in the scan (full BLDS with license numbers), CC0, issued through 2026-12-23. LA concentration is mid-pack (6,710); schema quality earns the rank. Second NOLA table (`rcm3-fn58`, 352,104) + Baton Rouge (145,863) make LA a three-feed state. |
| 7 | **Bellevue, WA** — ArcGIS FeatureServer | **448,405** | YES — `CONTRACTOR` + applicant + owner | WA #4 state (21,587). Issued 1999→2026-12-28, daily. Anchors a four-feed WA cluster (with #13/#15/#16). |
| 8 | **Las Vegas, NV (city)** — ArcGIS table | **3,097,651 rows** | YES — `APPLICANT` = contractor business | Biggest raw row count in the scan — but rows are fee lines (multiple per permit #; dedupe on APNO before any volume claim) and NV is a small market (4,930). Rank reflects usable volume, not raw rows. Clark County (the suburbs) is Accela-only — the gap. |
| 9 | **Minneapolis, MN** — ArcGIS FeatureServer | **405,276** | YES — `applicantName` + permit value + trade types | MN 14,434 establishments. Issued through 2026-12-27. Carries the state alone — St. Paul's richer feed froze 2025-06-30 (PAULIE migration). |
| 10 | **Dallas, TX** — Socrata `e7gq-4sah` | **403,178** | YES — `contractor` on 278,272 rows (69%) | Daily (metadata updated 2026-12-29; rows issued 12/29 confirmed — the "Dallas feed died after 2020" claim is disproven live; `issued_date` is TEXT MM/DD/YY). Caveat (SEARCH): contractor/value blank on most *recent* permits — fill-rate check owed at build time. |
| 11 | **Boulder, CO** — ArcGIS table | **339,190** | YES — `ContractorCompanyName` + `ContractorTrade` (trade-coded, e.g. "Contractor: Roofing") | CC0, history to 1986, newest 2026-12-28. Trade field is pre-mapped — the cheapest tagging build in the scan. Pairs with Denver (#17). CO 16,963. |
| 12 | **Cleveland, OH** — ArcGIS FeatureServer | **204,548** | YES — contractor name + business name + license ID (richest OH schema) | Issued through 2026-12-24, JOB_VALUE present. ODbL. Third flagship in OH. |
| 13 | **Everett, WA** — Socrata `3w3u-656c` | **194,421** | YES — 76.5% populated (best fill rate in the scan) | Max issued 2026-12-28. Small city, exemplary feed. |
| 14 | **Anaheim, CA** — ArcGIS FeatureServer | **202,625** | YES — `CONTRACTORSNAME` + `CONTRACTORSPHONE` (196,758 non-null) | Same-day issuance (max 2026-12-29), job valuation + work type. Orange County's only programmatic feed — the county itself and Irvine/Santa Ana are portal-only. |
| 15 | **Seattle, WA** — Socrata `76t5-zqzr` | **195,088** | YES but thin — `contractorcompanyname` on 32,182 rows (16.5%) | Max issued 2026-12-27, Public Domain. Build it, but set expectations: 5 of 6 Seattle permits name no contractor. |
| 16 | **Tacoma, WA** — ArcGIS FeatureServer (`_DEV` service) | **178,730** | Applicant only (`applicant_name`) | Nightly, max issued 2026-12-24. Lead-grade on applicant identity; note the clean-named service 400s — the `_DEV` endpoint is the live one. |
| 17 | **Denver, CO** — ArcGIS (Residential + Commercial + Demolition) | **134,063 combined** (80,414 + 43,710 + 9,939) | YES — `CONTRACTOR_NAME` | All three issued through 2026-12-28. Aurora (161,778) is the not-lead-grade companion — address/value/trade, no contractor. |
| 18 | **Cincinnati, OH** — Socrata `uhjb-xac9` | **183,120** | YES — `companyname`; companion Contacts table (444,305) joins on permit # | Updated 2026-12-29, est. cost present. (Sequenced after Cleveland on schema richness; interchangeable with #12.) |
| 19 | **San Antonio, TX** — CKAN | **161,049** current (2025→2026-12-11) + 368,297 (2020–2024) + 73,931 applications | YES — `PRIMARY CONTACT` on 159,456/161,049 (99%) | Best contractor fill in TX. Caveat: batch load, ~18-day lag (CKAN last_modified 2026-12-27). CC-BY. New CKAN pattern, simple. |
| 20 | **Detroit, MI** — ArcGIS (Trades + Demolition) | **125,430 + 16,352** | YES — business name + contact name (trades); demolition contractor (demo) | Both issued through Dec 2026. MI 17,182 establishments — but Detroit is the ONLY programmatic city in MI; the Building Permits layer alone (48,496) has no contractor field and is not lead-grade. |
| 21 | **Bend, OR** — ArcGIS Permits & Contractors Table | **101,365** | YES — general + electrical + mechanical + plumbing contractor names; 74.7% of rows carry ≥1 | OR's flagship — nightly, max issue 2026-12-28. Portland (1,480,932) is bigger but names nobody. OR 10,647. |
| 22 | **Collin County, TX** — Socrata (via data.texas.gov) `82ee-gbj5` | **119,762** | YES — `permitbuildername` on 108,496 | County assessor feed covering the north Dallas suburbs (Plano/McKinney/Frisco growth corridor). Updated 2026-12-29. Trap: raw max date is a corrupt 2206 row — cap queries. |
| 23 | **Chattanooga, TN** — ArcGIS Hub bulk CSV | **219,649 rows** (file downloaded & counted) | YES — 21% populated, BLDS schema incl. license #/phone | Max issued 2026-12-28. Bulk-download pattern (like Mecklenburg in the seaboard map), not a query API — build cost is the pattern, not the data. With Nashville (29,399, `Contact` names) + Knoxville (31,836, 97.7% contractor) TN is a three-feed state (9,924). |
| 24 | **Bismarck, ND** — ArcGIS full permit-system layer | **22,817** | YES — `CONTRACTOR_NAME` + applicant + owner + `JOBVALUE` + site address | The scan's surprise: a complete permit system published as one layer, issued through 2026-12-23. ND is tiny (2,277) — it ranks on zero build friction, not market size. |
| 25 | **Louisville, KY** — ArcGIS `active_construction_permits` | **22,117** | PARTIAL — `CONTRACTOR` non-blank on 7,959 (36%) | Issued through 2026-12-29, address + project costs. ⚠️ The two similarly-named Louisville layers are 2019 traps (static/historical) — build only on `active_construction_permits`. KY 6,684. |
| 26 | **San Jose, CA** — CKAN datastore | **17,099 active** (+ 1,756 last-30-days, 76,810 expired, 10,568 under inspection) | YES — CONTRACTOR + APPLICANT + OWNERNAME | CC0, daily (metadata_modified 2026-12-29). Small active table by design — the last-30-days resource is the natural nightly poll. Contractor fill varies by folder type. |
| 27 | **Sacramento, CA (city)** — ArcGIS | **19,420 current-year issued** (17,453 with contractor) + 200,914 archive | YES — `Contractor`, address, valuation, work desc | Dates are TEXT MM/DD/YYYY — parse, don't sort. County is portal-only. |
| 28 | **Montgomery, AL** — ArcGIS | **48,279** | YES — `ContractorName` (mostly license-holder personal names) + address + values | Issued through 2026-11-10. AL's only feed (6,876 establishments); Birmingham's CKAN files are 2015–2017 and contractor-free. |
| 29 | **Riverside, CA (city)** — custom portal JSON/CSV export | Count NOT TAKEN (page 1 read live 2026-12-29; weekly Friday updates) | YES — contractor name + phone, owner, site address, valuation | Lead-grade and live, ranked last only because the export needs a total-count read and a pagination build. Riverside County's ArcGIS layer is APN-only — not lead-grade. |

**Also verified live & lead-grade, smaller or niche:** Rockford, IL (21,330, monthly, via IL state portal) · Cook County IL Demolition/Asbestos (40,276) · Urbana, IL (49,605) · Knoxville, TN (31,836) · Nashville, TN (29,399) · Baton Rouge, LA (145,863 — belongs in the #6 cluster) · San Diego **city** permits (1,094,625 rows, lead-grade **only via bulk CSV host** — no query API; same bulk pattern as Chattanooga).

**The map consequence (for Emmanuel's call — the map itself is untouched):** CA, TX, IL, WA, OH, CO, NV, MN, MI, LA, TN, OR, KY, AL, ND have verified-live feeds and qualify to go on the map once adapters are mapped. The 16 remaining states stay in the background per the rule — 8 documented not-lead-grade, 8 documented no-feed.

---

## 2. Concentration — CBP 2023 contractor establishments, the 31 states

**Source:** U.S. Census Bureau, **County Business Patterns 2023** (released 2025-06-26), 2017 NAICS, employer establishments, all legal forms. State file: https://www2.census.gov/programs-surveys/cbp/datasets/2023/cbp23st.zip (downloaded and parsed 2026-12-29; working data `research-national/cbp-national.json`). "Total" = NAICS **236118** (Residential Remodelers) + **238** (Specialty Trade Contractors, all). Trade subset = 238160 roofing + 238220 plumbing/HVAC + 238210 electrical — the same subset the seaboard map ranked by, kept for cross-map comparability. CBP counts employer establishments only — a floor, not total market size.

| Rank (of 31) | State | 236118 | 238 total | **Total** | Trade subset (3-code) | Best-feed status |
|---|---|---|---|---|---|---|
| 1 | CA | 16,792 | 53,834 | **70,626** | 24,774 | VERIFIED LIVE |
| 2 | TX | 6,224 | 35,485 | **41,709** | 17,532 | VERIFIED LIVE |
| 3 | IL | 6,209 | 18,685 | **24,894** | 7,785 | VERIFIED LIVE |
| 4 | WA | 5,175 | 16,412 | **21,587** | 5,374 | VERIFIED LIVE |
| 5 | OH | 3,362 | 14,410 | **17,772** | 5,856 | VERIFIED LIVE |
| 6 | MI | 3,959 | 13,223 | **17,182** | 5,130 | VERIFIED LIVE (Detroit only) |
| 7 | CO | 3,026 | 13,937 | **16,963** | 5,771 | VERIFIED LIVE |
| 8 | MN | 2,988 | 11,446 | **14,434** | 3,880 | VERIFIED LIVE |
| 9 | WI | 2,142 | 10,100 | **12,242** | 3,902 | EXISTS NOT LEAD-GRADE |
| 10 | IN | 2,456 | 9,691 | **12,147** | 3,888 | NO PROGRAMMATIC FEED |
| 11 | MO | 2,138 | 9,617 | **11,755** | 3,700 | EXISTS NOT LEAD-GRADE |
| 12 | OR | 2,263 | 8,384 | **10,647** | 2,840 | VERIFIED LIVE (Bend only) |
| 13 | UT | 1,315 | 8,854 | **10,169** | 2,933 | NO PROGRAMMATIC FEED |
| 14 | TN | 1,669 | 8,255 | **9,924** | 3,637 | VERIFIED LIVE |
| 15 | ID | 1,148 | 6,623 | **7,771** | 1,945 | EXISTS NOT LEAD-GRADE |
| 16 | IA | 1,156 | 6,007 | **7,163** | 2,299 | NO PROGRAMMATIC FEED |
| 17 | AL | 1,005 | 5,871 | **6,876** | 2,965 | VERIFIED LIVE (Montgomery only) |
| 18 | OK | 700 | 6,128 | **6,828** | 3,161 | NO PROGRAMMATIC FEED |
| 19 | LA | 990 | 5,720 | **6,710** | 2,936 | VERIFIED LIVE |
| 20 | KY | 1,152 | 5,532 | **6,684** | 2,532 | VERIFIED LIVE (partial contractor) |
| 21 | KS | 1,068 | 4,922 | **5,990** | 1,999 | EXISTS NOT LEAD-GRADE |
| 22 | NE | 997 | 4,671 | **5,668** | 1,772 | NO PROGRAMMATIC FEED |
| 23 | MT | 840 | 4,106 | **4,946** | 1,413 | EXISTS NOT LEAD-GRADE |
| 24 | NV | 839 | 4,091 | **4,930** | 1,740 | VERIFIED LIVE (Las Vegas city only) |
| 25 | AR | 634 | 4,230 | **4,864** | 2,138 | EXISTS NOT LEAD-GRADE |
| 26 | MS | 382 | 2,680 | **3,062** | 1,302 | NO PROGRAMMATIC FEED |
| 27 | SD | 495 | 2,334 | **2,829** | 847 | EXISTS NOT LEAD-GRADE |
| 28 | WY | 503 | 1,832 | **2,335** | 706 | NO PROGRAMMATIC FEED |
| 29 | HI | 498 | 1,797 | **2,295** | 861 | EXISTS NOT LEAD-GRADE (stale snapshot) |
| 30 | ND | 311 | 1,966 | **2,277** | 776 | VERIFIED LIVE (Bismarck) |
| 31 | AK | 407 | 1,497 | **1,904** | 577 | NO PROGRAMMATIC FEED |

**Read of the cross:** the top 8 concentration states in this scan are ALL verified-live except none — CA, TX, IL, WA, OH, MI, CO, MN all have at least one lead-grade feed today. The painful gaps are mid-tier: WI (12,242, feed names nobody), IN (12,147, Accela-only), UT (10,169, no feed at all). The two biggest metros with NO usable feed are Houston (portal/sales model) and Indianapolis (Accela-only).

---

## 3. Per-state status table

Status key: **VERIFIED LIVE** = programmatic feed queried live 2026-12-29, carries street address + contractor/applicant identity, currently updating · **EXISTS NOT LEAD-GRADE** = a programmatic feed exists but fails the identity/live test (reason stated) · **NO PROGRAMMATIC FEED** = portals/paper only, checked and documented · **UNVERIFIED** = could not be settled (city-level items only — no whole state is left unverified).

| State | Status | Best feed / blocker | Records | Contractor? | Evidence (live query) |
|---|---|---|---|---|---|
| AL | **VERIFIED LIVE** | Montgomery — ArcGIS Construction Permits | 48,279 | YES | `gis.montgomeryal.gov/server/rest/services/HostedDatasets/Construction_Permits/FeatureServer/0` |
| AK | **NO PROGRAMMATIC FEED** | Anchorage Hub catalog = 0 permit datasets (VERIFIED); Juneau EnerGov portal only | — | — | ArcGIS Hub catalog query; detail in pacific-northwest.md |
| AR | **EXISTS NOT LEAD-GRADE** | Fayetteville — ArcGIS Permits (live, no contractor field); Little Rock **UNVERIFIED** follow-up | 61,874 | NO | `maps.fayetteville-ar.gov/server/rest/services/Permits/MapServer/0` |
| CA | **VERIFIED LIVE** | SF / San Diego Co. / San Jose / Sacramento / Anaheim / Riverside (see §1) | 861,582+ SF view; 468,776 SD Co. | YES | `data.sfgov.org/resource/cw8k-gwb7.json` · `data.sandiegocounty.gov/resource/red2-qccu.json` |
| CO | **VERIFIED LIVE** | Boulder — ArcGIS; Denver — ArcGIS ×3 | 339,190; 134,063 | YES | `services.arcgis.com/ePKBjXrBZ2vEEgWd/arcgis/rest/services/Construction_Permits/FeatureServer/0` |
| HI | **EXISTS NOT LEAD-GRADE** (stale) | Honolulu — Socrata snapshot closed 2025-06-30; lead-grade fields, not live | 432,021 | YES | `data.honolulu.gov/resource/4vab-c87q.json` |
| ID | **EXISTS NOT LEAD-GRADE** | Boise — ArcGIS permit layers name no contractor/applicant/owner | 11,154 + 1,055 + 193 | NO | `services1.arcgis.com/WHM6qC35aMtyAAlN/arcgis/rest/services/Housing_OpenData/FeatureServer/0` |
| IL | **VERIFIED LIVE** | Chicago — Socrata; Rockford + Urbana via state portal; Cook Co. demo | 856,246 | YES | `data.cityofchicago.org/resource/ydr8-5enu.json` |
| IN | **NO PROGRAMMATIC FEED** | Indianapolis/Fort Wayne Accela-only; Evansville = static archive (30,691, 1999-era samples) | — | — | data.indy.gov Hub search; detail in midwest.md |
| IA | **NO PROGRAMMATIC FEED** | Des Moines Tyler CSS; Cedar Rapids Accela + Excel (no contractor even in files) | — | — | VERIFIED (SEARCH) + Hub checks; detail in midwest.md |
| KS | **EXISTS NOT LEAD-GRADE** | Overland Park — ArcGIS (live, no contractor); Wichita token-locked (error 499) | 14,878 | NO | `services1.arcgis.com/YQsWDBr0DjMtoTQo/arcgis/rest/services/Building_Permits/FeatureServer/0` |
| KY | **VERIFIED LIVE** | Louisville — ArcGIS `active_construction_permits` (contractor on 36%) | 22,117 | PARTIAL | `services1.arcgis.com/79kfd2K6fskCAkyg/arcgis/rest/services/active_construction_permits/FeatureServer/0` |
| LA | **VERIFIED LIVE** | New Orleans BLDS + Permits — Socrata; Baton Rouge — Socrata | 472,880; 352,104; 145,863 | YES | `data.nola.gov/resource/72f9-bi28.json` · `data.brla.gov/resource/7fq7-8j7r.json` |
| MI | **VERIFIED LIVE** | Detroit Trades + Demolition — ArcGIS (Building layer alone NOT lead-grade) | 125,430 + 16,352 | YES | `services2.arcgis.com/qvkbeam7Wirps6zC/arcgis/rest/services/bseed_trades_permits/FeatureServer/0` |
| MN | **VERIFIED LIVE** | Minneapolis — ArcGIS CCS Permits (St. Paul frozen 2025-06-30) | 405,276 | YES | `services.arcgis.com/afSMGVsC7QlRK1kZ/arcgis/rest/services/CCS_Permits/FeatureServer/0` |
| MS | **NO PROGRAMMATIC FEED** | Jackson OpenGov portal; Gulfport none; Hattiesburg in-person | — | — | Detail in south-plains.md |
| MO | **EXISTS NOT LEAD-GRADE** | Kansas City live Socrata view has address/value/type but NO contractor; contractor twin (BLDS) stale since 2025-05-09; St. Louis has fields, no API | 1,543,194 live / 681,036 stale | NO (live) | `data.kcmo.org/resource/w8jz-wjgn.json` · `data.kcmo.org/resource/ntw8-aacc.json` |
| MT | **EXISTS NOT LEAD-GRADE** | Missoula — ArcGIS (address + work desc, no identity/value); Bozeman — ArcGIS (tenant only) | 124,472; 25,416 | NO | `services.arcgis.com/HfwHS0BxZBQ1E5DY/arcgis/rest/services/AddressesWithPermits_mso/FeatureServer/0` |
| NE | **NO PROGRAMMATIC FEED** | Omaha none found (AGOL + DOGIS enumerated); Lincoln assessor layer VERIFIED (SEARCH), no contractor, host unreachable from VM | — | NO | Detail in south-plains.md |
| NV | **VERIFIED LIVE** | Las Vegas (city) — ArcGIS table (dedupe on APNO); Clark County Accela-only | 3,097,651 rows | YES | `services1.arcgis.com/F1v0ufATbBQScMtY/arcgis/rest/services/OpenData_Building_Permits_/FeatureServer/0` |
| ND | **VERIFIED LIVE** | Bismarck — ArcGIS full permit-system layer | 22,817 | YES | `services1.arcgis.com/XxHmL09eFqJWI0gE/arcgis/rest/services/Map1/FeatureServer/0` |
| OH | **VERIFIED LIVE** | Columbus + Cincinnati + Cleveland — ArcGIS/Socrata flagships | 694,689; 183,120; 204,548 | YES | `services1.arcgis.com/9yy6msODkIBzkUXU/arcgis/rest/services/Building_Permits/FeatureServer/0` · `data.cincinnati-oh.gov/resource/uhjb-xac9.json` |
| OK | **NO PROGRAMMATIC FEED** | OKC Accela, Tulsa Tyler (legacy service 404), Norman portal; only data = Norman's dead 2017 snapshots | — | — | AGOL org searches; detail in texas-oklahoma.md |
| OR | **VERIFIED LIVE** | Bend — ArcGIS Permits & Contractors (Portland 1,480,932 names nobody) | 101,365 | YES | `services5.arcgis.com/JisFYcK2mIVg9ueP/arcgis/rest/services/Permits_and_Contractors_Table/FeatureServer/0` |
| SD | **EXISTS NOT LEAD-GRADE** | Sioux Falls — ArcGIS; `contractor_name` field published but **0% populated** (live count) | 184,454 | NO (empty) | `gis.siouxfalls.gov/arcgis/rest/services/Data/Community/MapServer/3` |
| TN | **VERIFIED LIVE** | Chattanooga bulk CSV; Knoxville; Nashville | 219,649; 31,836; 29,399 | YES | `services1.arcgis.com/QWaOgwdmpqI9HUzf/arcgis/rest/services/BuildingPermits_KNO/FeatureServer/0` |
| TX | **VERIFIED LIVE** | Austin; Dallas; San Antonio; Collin County (Houston: NO feed) | 2,391,635; 403,178; 161,049; 119,762 | YES | `data.austintexas.gov/resource/3syk-w9eu.json` |
| UT | **NO PROGRAMMATIC FEED** | SLC Accela-only (city GIS org: 1,351 services, 0 permit services; legacy Socrata dead since 2014); Provo **UNVERIFIED** follow-up | — | — | Detail in mountain.md |
| WA | **VERIFIED LIVE** | Bellevue; Everett; Seattle; Tacoma | 448,405; 194,421; 195,088; 178,730 | YES | `data.seattle.gov/resource/76t5-zqzr.json` · `data.everettwa.gov/resource/3w3u-656c.json` |
| WI | **EXISTS NOT LEAD-GRADE** | Milwaukee — CKAN (address/cost/type, no contractor field) | 16,685 | NO | data.milwaukee.gov resource `828e9630-d7cb-42e4-960e-964eae916397` |
| WY | **NO PROGRAMMATIC FEED** | Cheyenne OpenGov portal; Casper Tyler CSS; no state portal | — | — | VERIFIED (SEARCH); detail in mountain.md |

---

## 4. State notes — what else was found, and the traps

**AL** — Montgomery carries the state (contractor = mostly license-holder personal names — usable, note the person/company mix). Huntsville's ArcGIS layers exist but name no contractor and the server refused connections from the research VM (VERIFIED (SEARCH)). Birmingham CKAN = 2015–2017 files, no contractor. Mobile: nothing.
**AK** — Nothing buildable. Anchorage Hub catalog returns 0 permit datasets (VERIFIED). ⚠️ Trap: an ArcGIS "Building Permits" service surfacing under Anchorage searches is **Calgary, Canada** data — excluded. Correctly last in queue (1,904 establishments).
**AR** — Fayetteville is live and current (through 2026-12-28) but publishes no contractor field. Little Rock is the one open follow-up: third parties claim a city export/weekly report WITH contractor names, but the city's ArcGIS org (enumerated live) has no permits service and the endpoint could not be located — UNVERIFIED, do not promise. Fort Smith/Springdale: portal/PDF only.
**CA** — Six lead-grade jurisdictions, and the state's biggest city is the exception: **Los Angeles city publishes address + valuation + work description and zero "who"** (430,523 building permits 2020→present, plus 375,937 electrical + 310,351 mechanical, all contractor-free) — the NJ pattern at scale; do not promise contractor-named LA leads. LA County EPIC-LA (942,440 cases) likewise names no contractor. San Diego **city** is lead-grade only via bulk CSV (1,094,625 rows, permit holder on 97.7%) — bulk-host pattern, no query API. Oakland/Fresno/Santa Ana/Long Beach/Irvine/Orange County/Sacramento County: verified no programmatic feed (Accela/document portals). State level: no feed (data.ca.gov returns only HCD housing reporting).
**CO** — Denver + Boulder are clean builds. Aurora (161,778) has address/valuation/trade but no contractor — volume signal, not leads. Colorado Springs is a hard no (PPRBD portal; the city's own GIS directory was enumerated live — no permit-record service). Fort Collins' layer is a stale 2022 snapshot. State Socrata dataset = county×year aggregate counts only.
**HI** — See §3: Honolulu's file is a complete lead-grade schema frozen at June 30, 2025. Recheck if DPP ever publishes a rolling successor; until then HI stays off the map.
**ID** — Boise publishes three permit layers and names nobody on any record (no contractor, applicant, or owner). Meridian/Idaho Falls portal-only. ID stays background despite mid-tier concentration (7,771).
**IL** — Chicago is the anchor; the IL state portal quietly hosts two more lead-grade municipal feeds (Rockford 21,330 monthly; Urbana 49,605). Cook County Assessor's 791,909-row file is a trap — `property_address` populated on only 8,232 rows and applicant is a person, not a company; the Cook DES demolition/asbestos file (40,276, contractor named) is the usable county feed. Aurora/Springfield: no feed.
**IN** — The Accela wall: Indianapolis and Fort Wayne publish nothing programmatic. Evansville's ArcGIS layer is a static archive (samples from 1999). South Bend UNVERIFIED (Experience app, no service URL extracted; map self-dates to June 2025). IN (12,147 establishments) is the largest no-feed state in the scan.
**IA** — Portals (Tyler CSS / Accela) + monthly Excel in Cedar Rapids that doesn't name contractors even in file form. Nothing to build.
**KS** — Overland Park is live/current but contractor-free. Wichita's MABCD service exists but returns error 499 "Token Required" — the scan's only token-locked feed; a public-token request to the city is the unblock, not a signup. Kansas City KS: Accela search only. (KCMO's Socrata data is Missouri — not counted here.)
**KY** — Louisville works, with two traps disarmed: `Louisville_Metro_KY_Active_Permits` (17,650) is stale since 2019 and the "All Permits (Historical)" layer (437,035) is 2015–2019 — build ONLY on `active_construction_permits` (22,117, contractor on 36%). Lexington publishes no building permits as open data (its ROW view has no street address); Bowling Green: electrical-only portal.
**LA** — Strongest schema state in the scan: New Orleans BLDS (license #s, trade, CC0) + a second NOLA table + Baton Rouge (56% contractor). Shreveport/Jefferson Parish: MGO Connect portals only. Note: Baton Rouge's count moved between queries (146,837 → 145,863) — the dataset reloads; 145,863 is the stable repeated read.
**MI** — Detroit only, and only two of its three layers: Trades (125,430) + Demolition (16,352) name contractors; Building (48,496) does not. ⚠️ Detroit's old Socrata dataset IDs are dead — the portal migrated to ArcGIS Hub; build on the FeatureServers. Grand Rapids/Ann Arbor/Lansing/Warren: verified portal-only (GR Hub search = 0 permit datasets; a "Grand Rapids" BLDS layer in search results is another state's service — excluded).
**MN** — Minneapolis carries it (405,276, current). St. Paul is the heartbreak: richer schema (contractor name + address, 317,968) **frozen 2025-06-30** in the PAULIE migration — recheck quarterly; if it unfreezes it jumps the build queue. Rochester: Accela + monthly spreadsheets. Duluth: portal.
**MS** — Nothing: Jackson (OpenGov portal), Gulfport (no online portal), Hattiesburg (in-person). Smallest verified-empty state.
**MO** — A split feed: Kansas City's LIVE Socrata view (1,543,194) has address/valuation/type but no contractor; its BLDS twin with contractor names (681,036) went stale 2025-05-09 — the live pair is a backfill/enrichment play, not a lead feed, until KCMO restores contractor fields to the live view. St. Louis publishes contractor fields in a file but offers no machine-readable row-level API (VERIFIED (SEARCH)). Springfield/Columbia: portals. ⚠️ KCMO's raw max issue_date is a corrupt year-3036 row — cap queries.
**MT** — Missoula (124,472) and Bozeman (25,416) are live address feeds that name nobody. Billings' contractor-named layer froze at a March 2026 system switch (VERIFIED (SEARCH); host unreachable from the VM for a direct count).
**NE** — Omaha: nothing (AGOL + county GIS org enumerated; the one "permit" layer found is a 9-record town directory). Lincoln's assessor layer exists per third-party read (no contractor) but the host blocks/closes connections from the VM — VERIFIED (SEARCH).
**NV** — Las Vegas city is a giant with a bookkeeping warning: 3,097,651 rows are fee lines — dedupe on APNO before quoting any volume; and `APL_ADDRESS` is the *applicant's* address, the job address is the street-number/name components. Henderson's dashboard layer publishes Name/Address/Contact fields that are 0% populated (live null-counts) — its older MapServer permits are the partial fallback (owner = production builder). Clark County/Reno/North Las Vegas: Accela/EnerGov portals.
**ND** — Bismarck's `Map1` layer is a full permit system in one FeatureServer (contractor + applicant + owner + value + address). The MPO layer beside it (12,049) names nobody — build on Map1 only. Fargo: portal search only.
**OH** — The deepest bench in the scan: three flagship feeds (Columbus CC0 694,689; Cleveland's schema is the richest — contractor + business + license ID; Cincinnati + a 444,305-row contacts join table). ⚠️ Columbus's city MapServer copy (134,520) is a stale subset — build on the Hub FeatureServer. Toledo/Akron/Dayton: portal-only.
**OK** — The emptiest big-ish state: OKC (Accela), Tulsa (Tyler; its legacy ArcGIS service 404s; a Tulsa County AGOL "Building Permits" item points at an unresolvable placeholder URL), Norman (portal; its only programmatic data is dead 2015–2017 snapshots that DO name contractors — history only). State CKAN verified empty for permits. OK coverage needs a portal/records arrangement, not an API build.
**OR** — Bend is the flagship (contractor names by trade, 74.7% fill, nightly). Portland is the volume trap: 1,480,932 records, and `CUSTOMER` is a numeric ID — zero identity. Salem's layer is 2026-YTD only (623). Eugene + the state ePermitting system (Accela) are human-search only — ePermitting is the structural blocker for most of Oregon.
**SD** — Sioux Falls publishes a `contractor_name` field that is populated on **0 of 184,454 rows** (live count) — the emptiest contractor field in the scan. Rapid City: eTRAKiT + PDFs.
**TN** — Three working feeds with three different shapes: Nashville ArcGIS (29,399, `Contact` business names, 2023→present only), Knoxville (31,836, contractor on 97.7% — best fill in the scan; its sibling LDTM layer is stale), Chattanooga bulk CSV (219,649, BLDS w/ license+phone, 21% contractor). Memphis (28,825) names nobody. Clarksville: portal.
**TX** — Three build-ready cities + a county bonus, one giant hole. Austin is the best feed in the scan. San Antonio's 99% PRIMARY CONTACT fill comes with an ~18-day batch lag. Dallas is alive (see §1 #10). Fort Worth (1,630,334) is owner-only with `Full_Street_Address` null on every row (address assembled from components) — not lead-grade. Arlington (18,369) and El Paso (54,200 combined, stale since 2026-10-30, new-construction only, JOBVALUE 0) likewise fail. **Houston has no programmatic feed** — CKAN holds only monthly aggregates; the historical ILMS dataset 404s; weekly eReport links were discontinued 2025-12-01 (SEARCH). Corpus Christi: portal only. State level: verified no statewide feed.
**UT** — No feed. Salt Lake City's GIS org was enumerated live: 1,351 services, zero building-permit services; permitting is Accela-only; the legacy Socrata dataset died in Feb 2014. Provo is the follow-up: a "Building Pipeline" map (weekly, contractor-searchable per third parties) is claimed but its GIS host closed connections from the VM — UNVERIFIED. UT (10,169 establishments) joins IN as a top no-feed gap.
**WA** — Four lead-grade feeds (Bellevue/Everett/Seattle/Tacoma) + three honest failures: Pierce County (685,962, address+value, no identity), Spokane city (76,562, no contractor/value), Spokane County (stale May 2025), Clark County (638,056 but no street-address field and corrupted `issued` dates — max year 4222). King County unincorporated: no feed (monthly XLSX + human search). State: no feed.
**WI** — Milwaukee's CKAN file (16,685) has address/cost/type and no contractor field — and note its rows run to 2026-06-15 despite a 2026-12-29 metadata refresh. Madison: Accela + CSV reports (files name contractors; no API). Green Bay: forms only.
**WY** — Nothing programmatic (Cheyenne OpenGov, Casper Tyler CSS, no state portal — `data.wyo.gov` is not a Socrata domain, verified error).

---

## 5. Follow-up queue (one-line re-checks, in priority order)

1. **Provo, UT** — reach gispublicweb.provo.org from another network; if the Building Pipeline map is real and contractor-searchable, UT gets its first feed.
2. **Little Rock, AR** — locate the claimed city permit export (weekly Building Report w/ contractor); the AR verdict upgrades if a real endpoint exists.
3. **St. Paul, MN** — quarterly recheck: if the PAULIE migration unfreezes `Approved_Building_Permits` (317,968, contractor name+address), it enters the build order near the top.
4. **Riverside, CA (city)** — take the total count from the export; needed before any volume claim.
5. **Dallas, TX** — at build time, measure contractor fill on the most recent 90 days specifically (the all-time 69% may overstate current fill).
6. **Wichita, KS** — ask the city for the public token for the MABCD service; only token-locked feed in the scan.
7. **KCMO, MO** — watch whether the live view regains contractor fields or the BLDS twin resumes updating; either event makes MO lead-grade at 1.5M+ scale.
8. **Honolulu, HI** — watch for a rolling successor to the closed 2025-06-30 snapshot.
9. **South Bend, IN** — extract the Experience app's service URL and count it.
10. **Houston, TX** — no technical follow-up; any Houston coverage is a commercial/records decision for Emmanuel (the city sells permit data), not an adapter build.

**Coverage-map note:** this scan changes no map state by itself. Per Emmanuel's rule, the 15 VERIFIED LIVE states above are the candidates to add when their adapters are mapped; the other 16 stay in the background — 8 with a documented not-lead-grade feed, 8 with a documented absence — until a feed goes live.
