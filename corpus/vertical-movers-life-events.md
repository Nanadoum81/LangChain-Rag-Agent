# Lead Central — Movers / Life Events Vertical

**Built:** 2026-12-29 · **Vertical:** Deed transfers / property sales + marriage licenses as buying signals
**Buyers:** Moving companies · house cleaners · residential remodelers · wedding venues / photographers / planners
**Production baseline (verified, given):** Lead Central runs 8 Arizona feeds + Hartford CT nightly. Dec 29, 2026 run: 2,657 permits, 13 subscribers, 13/13 digests sent, 0 errors, 42 leads. Pricing: Lead Feed [amount] · Lead System [amount]/yr one · Revenue System [amount]/yr one.

**Method — read this first.** Every feed marked **VERIFIED** had its actual portal / API / service page returned live on 2026-12-29 via `browser.search` (the portal pages, dataset descriptions, API endpoint listings and live-tested counts quoted below are from those returns). `browser.open` failed system-wide today (browser-service exit code 1 on every attempt, including retries of unrelated pages — a tool failure, not a source failure), so no feed is claimed verified on the basis of a `browser.open` fetch; where a count comes from a live-tested third-party fetcher that ran the source's own API on 2026-12-20 (natural.inc / Open Financial Data, which publishes its Socrata/CARTO `count(*)` runs), that provenance is stated next to the number. Anything not returned live today is **UNVERIFIED**. No signups, no API keys, no outreach, nothing posted.

**The one-sentence verdict:** Deed/property-sales data is a real, buildable signal — but only in a minority of jurisdictions that publish it programmatically; everywhere else it is ~3,000 separate county recorder/assessor systems, mostly portal-only. Marriage licenses are, programmatically, almost a dead signal (see §3).

---

## 1. The signal, precisely

| Signal | What it actually predicts | Window | Buyer |
|---|---|---|---|
| Recorded deed / property sale (owner-occupant) | A household is moving in (and another moved out): moving truck, first deep clean, move-in repairs, painting, locks, junk removal | Sale recorded → move usually already happened or is days away; services bought in the ~90 days after closing | Movers, cleaners, remodelers |
| Recorded deed / property sale (investor / flip) | A renovation is about to start — the buyer *is* a remodel customer or a remodeler | Weeks after closing | Remodelers, material-adjacent trades |
| Marriage license issued | Wedding spend is committed (venue, photo, planner, flowers, cake) — license is typically issued weeks-to-months before the ceremony, and in many states expires in 30–90 days if unused | License → ceremony, usually ≤90 days | Wedding venues, photographers, planners |

**Precision note on names — the most misunderstood fact in this vertical:** open *sales* datasets (assessor-derived) usually contain **address, sale date, sale price, property type/class, parcel ID — and NO buyer name.** The buyer's name lives in the recorded deed document at the recorder/clerk, which is a different system. The exceptions found in this survey are exactly that — exceptions, and they are flagged in the table: NYC ACRIS Parties and Philadelphia RTT publish grantor/grantee names; King County's bulk sales table and Maricopa's Sales Affidavits include grantor/grantee. A Lead Central deed lead is therefore, in most counties, an **address-level lead** (mail / door / CRM territory lead), not a named-person lead — unless it is joined to the recorder document or an assessor owner field. Do not sell it as a named lead where the source does not publish one.

---

## 2. Verified feeds — deed transfers / property sales

| # | Source | Platform / endpoint | Volume (live count, provenance) | Cadence | Fields (what the open data actually contains) | Access | License / terms | Status |
|---|---|---|---|---|---|---|---|---|
| 1 | **Cook County, IL — Assessor Parcel Sales** | Socrata — `datacatalog.cookcountyil.gov/resource/wvhk-k5uv.json` | **~2.72M sales rows** (Socrata `count(*)` run published by natural.inc, live-tested 2026-12-20); portal page returned today shows dataset last updated **Dec 21, 2026** | Semi-monthly upload per portal consumers; **sales arrive on a lag — a Dec 7, 2026 query found newest sale date Oct 22, 2026** | PIN (14-digit), sale_date (recorded), sale_price, doc_no (Clerk document #), deed_type, property class, township, neighborhood. **No buyer/seller names in this table** — names require a Clerk lookup by doc_no | No key (optional app token raises throttling) | No explicit licence on portal; Cook County website Terms of Use apply; redistribution **unknown** — confirm before reselling derived lists | **VERIFIED** |
| 2 | **NYC — ACRIS Real Property (Master / Legals / Parties)** | Socrata — Master `bnx9-e6tj`, Legals `8h5j-fqxa`, Parties `636b-3b5g` (+ References, Remarks) on `data.cityofnewyork.us` | Master **~17.1M document records** (NYC Open Data via propertydatalist, verified Nov 26, 2026); five ACRIS tables ~101.5M rows total (natural.inc live run 2026-12-20) | Portal metadata: **monthly** (Master last updated Nov 10, 2026 per propertydatalist); ACRIS web system itself is the live register — the open-data extract lags it | Master: document type (filter `DEED`), recorded date, doc amount, CRFN. Legals: borough-block-lot. **Parties: grantor AND grantee names + addresses — the major exception to the no-names rule.** Staten Island documents are in the register via RPTT but the classic ACRIS search covers Manhattan/Queens/Bronx/Brooklyn | No key | NYC Open Data Terms — no restrictions on use | **VERIFIED** |
| 3 | **NYC — DOF Rolling Calendar Sales** | Socrata — `data.cityofnewyork.us/resource/usep-8jbt.json`; annualized history `w2pb-icbu` | Rolling: **~82,803 rows** (Socrata column count, natural.inc); annualized file: **845,607 sales, 2016–2025** (data.co compile of the official files, loaded 2026-12-23) | **Monthly**, updated around the 15th with sales through end of prior month | Address, ZIP, neighborhood, building class category, tax class, units, sq ft, year built, **sale price, sale date**. **No names** (this is the clean movers/cleaners feed for NYC; ACRIS is the named-party join) | No key | NYC Open Data Terms — no restrictions | **VERIFIED** |
| 4 | **Philadelphia, PA — Real Estate Transfers (RTT Summary)** | CARTO SQL API (OpenDataPhilly) — `phl.carto.com/api/v2/sql?q=… FROM rtt_summary` | **5,196,699 rows** (CARTO SQL `count(*)` run published by natural.inc, live-tested 2026-12-20); city release describes documents recorded since **Dec 6, 1999** | Portal page says **daily**; metadata catalog says monthly — check newest `recording_date` at build (same discrepancy pattern as the permit feed map) | Document type, recording date, street address, ZIP, total consideration (price proxy), **grantor and grantee names by address**, OPA account #. Deeds, mortgages and sheriff deeds are all in the table — filter `document_type` to deeds | No key | City of Philadelphia open-data terms (OpenDataPhilly); redistribution open per portal terms. ⚠️ A Dec 24, 2026 read noted the city's general website terms bar commercial use without written permission — ask how that applies to these files before building a paid product on them | **VERIFIED** |
| 5 | **Connecticut (statewide) — OPM Real Estate Sales 2001–2024 GL** | Socrata — `data.ct.gov/resource/5mzw-sjtu.json` | **1,188,997 rows** (data.co compile of the official Socrata source, checked 2026-12-19); dataset page returned today, **updated Aug 12, 2026** | **ANNUAL** — one grand-list year at a time (Oct 1–Sep 30). Newest list year in the file is **2024** (sales through Sep 30, 2025). This is a backfill / market-sizing file, **not a nightly lead feed** | Town, property address, date recorded, sale amount (sales ≥ [amount]), assessed value, sales ratio, property type (Residential / Commercial / Apartments / Vacant Land…), residential type (Single Family / Condo / Two-Four…), non-use code (flags non-arm's-length sales), coordinates where geocoded. **No buyer/seller names.** Towns in a revaluation year are not required to report — expect holes (e.g. no Greenwich rows for its revaluation list year) | No key | State of Connecticut open data terms; public domain per dataset attribution | **VERIFIED — but annual-lag; see §5** |
| 6 | **Maricopa County, AZ — Assessor Sales Affidavits** (the home market) | Bulk ZIP download — Assessor Data Downloads page `mcassessor.maricopa.gov/page/data_sales/` | Volume **not counted today — UNVERIFIED** | File dates govern; Assessor states scheduled updates may change — check file date at build | Per the official page: **parcel number, grantor, grantee, sales date, sales price** — i.e. this Arizona feed *does* carry names, unlike most assessor sales files. Companion free ZIPs: Secured Master (owner, address, valuations), Residential/Commercial/Apartment Masters, Rental Registration | Free download, no form for published files. **Commercial use carries Arizona public-records duties** (A.R.S. §39-121.03: commercial-purpose statement; the Assessor provides a Commercial Purpose form) | Arizona public-records law; data provided "as is" | **VERIFIED (existence + fields, from the official Assessor page returned today); volume/cadence UNVERIFIED** |
| 7 | **Maricopa County, AZ — Recorder (contrast)** | Portal search only — Recorded Document Search, `recorder.maricopa.gov` | 52M+ searchable documents since 1871 (Recorder's own 2022 report); ~5,000 documents indexed/day, ~72-hour turnaround to searchable-by-name | Portal only — **no bulk API** | Search by name / document number; document images per document. Copies **[amount]/page, +[amount]certification**; recording fee [amount]/document | Web search free; copies per-page | — | **VERIFIED as portal-only** — this is the DIY reality for the deed *documents* even where the Assessor publishes a sales file |
| 8 | **King County, WA — Assessor Data Download (bulk)** | Bulk ZIP tables — `info.kingcounty.gov/assessor/DataDownload/default.aspx`; files under `aqua.kingcounty.gov/extranet/assessor/<Table>.zip` | Volume **not counted today — UNVERIFIED** (fetcher evidence: 18 ZIPs, ~1.2 GB total across all tables, natural.inc live run 2026-12-20) | Bulk file refresh — **not a Socrata API for sales** (data.kingcounty.gov carries other county datasets; the assessor sales table is a download, not a queryable endpoint) | Real Property Sales table with **buyer and seller names** (per the live-tested fetcher description), excise/sale date/price, parcel (Major+Minor), plus parcels, buildings, permits, appraisal history tables | No key, bulk download | King County open-data terms; redistribution **conditional** — county asks credit to Dept. of Assessments; contains personal names, handle accordingly | **VERIFIED (existence + form, official download page linked in live returns); volume UNVERIFIED** |
| 9 | **Washington, DC — CAMA Property Sales (Residential / Commercial)** | ArcGIS MapServer/FeatureServer — `maps2.dcgis.dc.gov/dcgis/rest/services/DCGIS_DATA/Property_and_Land_WebMercator` (CAMA sales tables; layer page for Commercial (CAMA) returned today) | Volume **not counted today — UNVERIFIED** | **Daily** snapshot from the OTR CAMA system (per the layer's own description) | SSL (Square/Suffix/Lot), **SALEDATE, PRICE, SALE_NUM**; sale history for active properties on the assessment roll. **No owner names in the sales tables** — owner comes from the separate ITS/tax-bill extract, joined on SSL | No key; maxRecordCount 2000 — page with resultOffset | **CC BY 4.0** (DC open data) | **VERIFIED (service + fields, from the layer page returned today); volume UNVERIFIED** |
| 10 | **San Francisco, CA — Assessor Historical Secured Property Tax Rolls** | Socrata — `data.sf.gov/resource/wv5m-vpq2.json` | **~3.93M parcel-year rows, 2007–2025** (~211k/yr; GitHub import issue + data.co, Dec 2026) | **Annual** (after roll closes, ~August) | Parcel, property location, use/class, characteristics, **`current_sales_date` = latest sale only**. **No owner names.** Deriving a sales *history* requires diffing successive annual rolls | No key | **ODC PDDL** (public domain) | **VERIFIED — but NOT lead-grade**: annual + last-sale-date-only makes it enrichment, not a mover feed. Listed so nobody builds on it by mistake |

### What the survey did NOT find (the normal case)

- **Connecticut deeds below the state sales file:** Connecticut abolished county government in 1960. There is **no county recorder and no statewide deed database**. Every deed is recorded with the **Town Clerk of one of 169 independent towns**, via a patchwork of vendor portals (Connecticut Town Clerks Portal — free guest index search, [amount]/day or [amount] for images per a 2026 guide; RECORDhub; US Land Records / IQS), each with different coverage and rules. The OPM annual file (feed #5) is the *only* programmatic statewide sales source, and it is a year-plus behind. A CT mover feed at deed speed does not exist in public data today — CT is a **portal-by-portal** market (see §5).
- **Most counties nationally:** no open-data sales dataset at all. The recorder offers a name/date portal search and charges per document/page (Maricopa Recorder and King County Recorder — [amount]/page uncertified copies — are typical, both verified above). King County additionally **restricts marriage license applications and marriage certificates from online viewing** entirely (Recorder FAQ, returned today).
- No verified programmatic deed feed was found today for Boston/Suffolk County, MA, or for any CT town clerk — tagged **UNVERIFIED / none found**, not "does not exist": absence was searched, not proven, for those two.

---

## 3. Marriage licenses — the honest verdict

**Verdict: programmatically thin to the point of being a secondary signal, not a buildable primary feed. Do not sell a marriage-license feed as a product today.**

What was actually found, live, on 2026-12-29:

| Source | Form | Currency | Usable as a lead feed? |
|---|---|---|---|
| **Miami-Dade County Clerk, FL — Marriage Public Access / Commercial Data Services** | **Weekly files** (`Marriage_wky_mlsapps.txt` = applications past week; `Marriage_wky_mlsmars.txt` = marriages past week; caret-delimited ASCII; layout PDF revised **Feb 24, 2026**, returned today) + bulk FTP / API via Commercial Data Services (**[amount]per folder per month** FTP in advance; Official Records Images [amount]; **API [amount]per unit**) — marriage licenses are explicitly listed among the data types | **Current — weekly** | **The one real exception found.** It is paid/FTP, not a free open API, and the layout includes sensitive fields (spouse DOB appears in the file definition) — a build must take the minimum fields (names, license/application date, license #) and drop the rest at ingest. One county does not make a national vertical |
| NYC — Historical Vital Records: Index to Digitized Marriage Licenses | Socrata `d8dr-nyhw` | **1908–1949 only** | No — genealogy |
| NYC — Historical marriage certificates index | Socrata (DORIS) | **1866–1937 only** | No — genealogy |
| Macoupin County, IL — Marriage Records index | Socrata `j5tt-hfna` | **Before 1916 only** | No — genealogy |
| Connecticut State Library — Marriage Records Index | Library index / partner access | **1897–1968** (index); library partnership covers marriage records **1897–2001** | No — historical, not a current dataset; no current marriage dataset was found on data.ct.gov |
| King County, WA — Recorder | Portal / copy order | Current records exist, but **marriage license applications and certificates are on the restricted list — not viewable online** (Recorder FAQ) | No |
| ICPSR — County-Level Marriage and Divorce Data, 2011–2019 | Research file (Bowling Green State Univ.) | **2011–2019, county × year COUNTS only, no names**; its own documentation states there is *no centralized location or agency* for local marriage/divorce administrative data and the file had to be hand-assembled state by state | No — market sizing at best, and stale |

**Why it is thin, structurally:** marriage licenses are issued by ~3,000 county/town clerks; most states treat the *license* as a clerk-portal or in-person record, publish nothing programmatically, and several restrict online access to the documents themselves. The programmatic datasets that do exist are overwhelmingly **historical/genealogical releases** (pre-1950), published precisely because the people in them are no longer a marketing target. Engagement signals are worse: there is no public record of an engagement at all.

**What this means for the vertical:** wedding buyers (venues/photographers/planners) cannot be served from marriage-license data at scale today. The honest wedding-adjacent routes are (a) Miami-Dade-style paid clerk files, county by county, where a clerk happens to sell them, and (b) the deed signal itself — a first-home purchase by a young owner-occupant is a life-event proxy, not a wedding signal, and should not be relabeled as one. **812990 buyer counts in §4 are a proxy with this caveat attached.**

---

## 4. Buyer concentration — CBP 2023

**Source & method (computed for this file, 2026-12-29):** U.S. Census Bureau, **County Business Patterns 2023** (2017 NAICS), employer establishments (`EST`). Files downloaded today from the URLs in the assignment — `cbp23st.zip` (11,115,845 bytes) and `cbp23msa.zip` (7,070,587 bytes) — unzipped and aggregated with Python (`csv` module): state file filtered to the four NAICS codes at legal-form-of-organization = all (`lfo = '-'`, i.e. totals, not a legal-form subset); metro file aggregated by CBSA code; metro names are the July 2023 CBSA delineation names, cross-checked for the Eastern metros against the feed map's concentration file. Codes: **484210** Used Household & Office Goods Moving · **561720** Janitorial Services (house-cleaning proxy — it also includes commercial janitorial, so it *overstates* house cleaners) · **236118** Residential Remodelers · **812990** All Other Personal Services (wedding-adjacent proxy — it also includes many non-wedding personal services, so it *overstates* wedding vendors; there is no clean wedding NAICS in this set).

**Floor warning (applies to every number below):** CBP counts **employer establishments only**. Nonemployers are excluded — and movers and house cleaners skew heavily solo / crew-of-the-owner. These counts are a **floor and a ranking signal, not the market size**. The true buyer pool in every geography below is materially larger, especially in 484210 and 561720.

**National totals (all four codes): 237,253 employer establishments** — 484210: **9,436** · 561720: **67,799** · 236118: **135,337** · 812990: **24,681**. Read: remodelers are the deepest buyer pool by an order of magnitude; movers are the scarcest and therefore the most territory-sensitive (see exclusivity, §5).

### Top states

| Rank | State | 484210 Movers | 561720 Janitorial | 236118 Remodelers | 812990 Other personal | Total |
|---|---|---|---|---|---|---|
| 1 | CA | 1,356 | 6,956 | 16,792 | 3,146 | **28,250** |
| 2 | FL | 832 | 6,675 | 10,287 | 3,055 | **20,849** |
| 3 | NY | 643 | 3,762 | 13,427 | 1,737 | **19,569** |
| 4 | TX | 735 | 3,858 | 6,224 | 1,789 | **12,606** |
| 5 | IL | 374 | 2,520 | 6,209 | 1,184 | **10,287** |
| 6 | PA | 252 | 2,456 | 5,935 | 662 | **9,305** |
| 7 | WA | 296 | 2,166 | 5,175 | 596 | **8,233** |
| 8 | MA | 251 | 1,757 | 4,989 | 588 | **7,585** |
| 9 | NJ | 352 | 2,068 | 4,300 | 691 | **7,411** |
| 10 | VA | 306 | 2,136 | 3,771 | 863 | **7,076** |
| 11 | NC | 318 | 2,277 | 3,646 | 750 | **6,991** |
| 12 | GA | 293 | 2,013 | 3,126 | 878 | **6,310** |
| 13 | MD | 181 | 1,436 | 3,183 | 512 | **5,312** |
| 14 | AZ | 199 | 1,312 | 2,256 | 630 | **4,397** |
| 15 | SC | 127 | 1,094 | 1,403 | 498 | **3,122** |
| 16 | **CT** | **111** | **663** | **1,312** | **237** | **2,323** |

CT is small in absolute terms (2,323) but it is the home market, and its remodeler pool (1,312) is the only CT buyer segment with four-figure employer depth. CT movers: 111 employer establishments statewide — a territory-exclusive CT mover product has, at most, ~111 employer buyers plus the nonemployer long tail CBP cannot see.

### Top metros (CBSA)

| Rank | Metro | 484210 | 561720 | 236118 | 812990 | Total |
|---|---|---|---|---|---|---|
| 1 | New York-Newark-Jersey City, NY-NJ (35620) | 755 | 3,918 | 12,751 | 2,005 | **19,429** |
| 2 | Los Angeles-Long Beach-Anaheim, CA (31080) | 482 | 2,096 | 5,124 | 1,399 | **9,101** |
| 3 | Chicago-Naperville-Elgin, IL-IN (16980) | 330 | 2,041 | 5,230 | 1,019 | **8,620** |
| 4 | Miami-Fort Lauderdale-West Palm Beach, FL (33100) | 302 | 1,885 | 2,827 | 1,279 | **6,293** |
| 5 | Washington-Arlington-Alexandria, DC-VA-MD-WV (47900) | 242 | 1,644 | 2,993 | 680 | **5,559** |
| 6 | Boston-Cambridge-Newton, MA-NH (14460) | 195 | 1,293 | 3,263 | 467 | **5,218** |
| 7 | Philadelphia-Camden-Wilmington, PA-NJ-DE-MD (37980) | 169 | 1,333 | 3,149 | 423 | **5,074** |
| 8 | Seattle-Tacoma-Bellevue, WA (42660) | 183 | 1,165 | 2,882 | 383 | **4,613** |
| 9 | Atlanta-Sandy Springs-Roswell, GA (12060) | 196 | 1,293 | 2,238 | 636 | **4,363** |
| 10 | Phoenix-Mesa-Chandler, AZ (38060) | 144 | 868 | 1,480 | 505 | **2,997** |
| 11 | Orlando-Kissimmee-Sanford, FL (36740) | 92 | 920 | 1,443 | 352 | **2,807** |
| 12 | Tampa-St. Petersburg-Clearwater, FL (45300) | 101 | 921 | 1,274 | 420 | **2,716** |
| 13 | Baltimore-Columbia-Towson, MD (12580) | 84 | 623 | 1,483 | 258 | **2,448** |

**Cross with §2 (where feed + buyers coincide):** the strongest overlaps are **NY metro** (ACRIS + DOF sales feeds × 19,429 buyers — the #1 metro by a factor of two), **Philadelphia** (RTT feed with names × 5,074), **Chicago/Cook** (Parcel Sales × 8,620), **Phoenix/Maricopa** (Sales Affidavits with names × 2,997, and Lead Central already runs Arizona), and **Miami** (the only marriage file found × 6,293 buyers, plus a permit feed already mapped). **DC** has a daily sales feed but a thin in-district buyer pool (337 establishments in DC proper) — sell it as part of the Washington metro (5,559). **CT** has the buyers for remodelers (1,312) but no timely feed — see §6 ranking.

---

## 5. Differentiation — "I can just get this online, what makes your company different?"

### (a) The DIY reality

- **The data is fragmented across ~3,000 county recorder/assessor systems.** There is no national deed API from any government. The programmatic counties in §2 (Cook, NYC, Philadelphia, CT-state-annual, Maricopa Assessor, King bulk, DC) are the **exception**; the normal county offers a web portal searchable by name or document number, document images at ~[amount]/page, and no bulk export. Connecticut is the extreme case: **169 separate town clerks**, no county layer at all.
- **Even in "open" counties, the feed is not the lead.** Cook County's sales table has no buyer names and lags months (newest sale Oct 22 in a Dec 7 query). NYC requires joining **three** ACRIS tables plus the DOF sales file to get a clean, named, priced sale. Philadelphia's table mixes deeds with mortgages and sheriff deeds. Every county uses a different parcel ID, property-class code, and date meaning (sale date vs recorded date vs affidavit date).
- **No tagging.** No county feed labels a sale owner-occupant vs investor, first-time vs repeat, or single-family vs condo in a buyer-ready way — those fields are inconsistent raw codes (or, in CT, a non-use code the buyer must know to filter on). A mover who downloads the raw file gets refinances, family transfers, and foreclosure deeds mixed into "sales" unless they build the filters.
- **No delivery, no monitoring.** DIY means a person remembering to hand-pull every county in their service area, every week, forever — and noticing when a county changes its portal, stalls its feed, or skips a revaluation year. Nobody's dispatcher does this. They do it twice, miss a month, and quit.
- **Marriage data is not DIY-able at all** in most places (§3) — there is nothing online to "just get."

### (b) What Lead Central adds

1. **Nightly automated pull across counties** — the same operating pattern already proven on permits (Dec 29, 2026: 8 AZ feeds + Hartford CT, 13/13 digests, 0 errors). The buyer never touches a portal.
2. **Normalization to one schema** — parcel/recording ID, address, sale/recorded date, price, property type, deed type — one format whether the sale happened in Cook, Queens, Philadelphia, or Maricopa.
3. **Dedupe by parcel / recording ID** — a sale is delivered **once**, ever. (DIY lists and resold broker lists re-deliver the same closing repeatedly; a deed that appears in both an assessor file and a recorder index is one lead, not two.)
4. **Life-event tagging and routing** — sale price band; single-family vs condo vs multi-family; **owner-occupant sale → movers + cleaners; investor/flip sale → remodelers**; non-arm's-length, refinance, and family-transfer records filtered out *before* the digest, using each source's own flags (e.g. CT non-use codes, Philadelphia document types, Cook deed types).
5. **7:00 AM digest + CRM, matched to the buyer's service area** — ZIP/town territory filtering, delivered the way the permit product already delivers, not a raw CSV dump.
6. **Fail-loud monitoring** — if a county feed stalls, lags, or changes schema, Lead Central knows and says so; the buyer is never silently working a dead list.
7. **Territory exclusivity** — the same new-homeowner list is **not resold to every mover in the ZIP**. Contrast with the incumbent shared-lead market (public pages, §5c): shared mover leads are routinely sold to multiple movers at once (e.g. MoveAdvisor's own terms summary: shared web leads to **up to 4 movers**; Angi/HomeAdvisor-style distribution to **3–5 contractors** is the industry norm described in mover-marketing sources). An exclusive territory means the buyer is the *only* mover working that street from this list.
8. **Speed-to-lead** — the first mover to welcome the new neighbor wins the job. A nightly pull + 7 AM digest compresses the county's recording lag to the minimum the source allows, instead of the weeks a hand-pull adds on top of it.

**Pricing frame for the pitch (existing, verified):** Lead Feed **[amount]** · Lead System **[amount]/yr** · Revenue System **[amount]/yr** — against a DIY cost that is not [amount]: it is staff hours every week, per-document fees in portal counties, and the jobs lost to the mover who got the list first.

### (c) HONEST WEAK POINT — where DIY / incumbents are close or ahead

**Say it plainly: in the open-data counties, the raw sales feed genuinely is easy to pull — a competent operator in Cook County or NYC can download the same file we download, free, this afternoon; our edge there is the tagging, dedupe, routing, and the 7 AM delivery, not the data itself. And on the change-of-address channel we are beaten outright: USPS NCOALink licensees and incumbent new-mover data sellers (e.g. Focus USA, which publicly describes 21+ feeds including deeds from 3,100+ courthouses, change-of-address, and utility/phone connects) see moves that never involve a home sale — renters, the largest mover segment — weeks before a deed records, through a channel we cannot replicate from public data. Deed lag compounds it: in slow counties our signal can arrive after the move is already booked.**

Supporting facts for that paragraph (all from public pages returned today):

- **USPS NCOA is not a product you can buy as a list.** PostalPro (USPS) describes NCOALink as a secure dataset of ~160M permanent change-of-address records, provided **only to licensed companies**, in six licence categories. Full Service Providers pay **[amount]/yr** (48 months of COA data, weekly); Limited Service Providers **[amount]/yr** (18 months, weekly); End User Mailers may use it **only on their own internal house files — third-party processing is prohibited**. The system is designed as a *matching* service (you submit your list; it returns updated addresses) — USPS does not sell a raw new-mover list to pull names from. Anyone claiming "USPS mover leads" is either a licensee's processed product or is misdescribing the source.
- **Incumbent new-mover compilers hold channels we do not:** deeds *plus* COA-derived, utility-connect, and phone-connect feeds (Focus USA's own source list). A deed-only product will always miss renter moves and pre-move households.
- **Shared-lead marketplaces set the price expectation:** mover lead sellers and booking marketplaces (Moving.com, 123Movers, HireAHelper at 29% of a booked order / 15% on direct orders, U-Haul Moving Help at 15% of the labor amount — figures from a Dec 2, 2026 read of the providers' own mover-facing pages) train buyers to pay per lead or per job, not per month. The [amount] flat feed has to be sold on exclusivity + system, not on lead count alone.

---

## 6. Honest gaps and dead ends

1. **Recorder-fee counties are the majority.** Outside the §2 exceptions, deed data is portal-search + per-page fees. Covering a new metro usually means a bulk-data agreement, a paid clerk file (Miami-Dade model), or not covering it. There is no scraping shortcut that survives the portals' session/robots restrictions (NYC's ACRIS web system itself caps daily bandwidth at 400 MB and restricts robots — the *open-data extract* is the sanctioned route, and it lags).
2. **Deed lag is real and varies by county.** Cook: months in the worst observed case. NYC DOF rolling sales: published mid-month for the prior month. CT OPM: **a year or more** (newest list year 2024, published Aug 2026). A deed feed is a *post-closing* signal — it wins the clean, the remodel, and the *next* move better than it wins the truck that was booked at listing time.
3. **Marriage licenses: near-dead programmatically** (§3). One paid weekly county file (Miami-Dade) plus historical genealogy indexes is the entire survey yield. Wedding buyers cannot be a launch segment.
4. **Names are the exception, not the rule.** Most sales feeds are address-only. Named leads require a recorder join (ACRIS Parties, Philadelphia RTT, Maricopa Affidavits, King bulk) or an assessor owner field, county by county — and names in public records still do not come with phone/email. Contact-append is a separate, paid problem this file does not solve.
5. **CT specifically:** the home state has the *worst* deed infrastructure in the survey — 169 town clerks, vendor portals with per-day/month image fees, and an annual state file. Hartford's permit feed is live; a Hartford-area *deed* feed at nightly cadence has no public source today.
6. **Terms risk in the two best feeds:** Cook County publishes **no explicit licence** for Parcel Sales (redistribution unknown), and Philadelphia's general city website terms raise a commercial-use question over its open files. Both need a written confirmation before a paid product ships on them.
7. **Browser verification gap for this file:** `browser.open` was down today, so volumes for King County, Maricopa Affidavits, and DC CAMA are **UNVERIFIED** (existence and fields verified via their official pages in live search returns; counts were not taken). Re-count before any of the three is quoted to a buyer.

---

## 7. Ranked first-3 build list

1. **NYC — DOF Rolling Sales (`usep-8jbt`) + ACRIS deed join (Master/Legals/Parties).** The largest buyer pool in the country (NY metro: 19,429 establishments across the four codes; 755 movers alone), a monthly Socrata feed in the exact pattern the pipeline already runs, *and* the one major market where grantee names are published — movers, cleaners, and remodelers all served from one adapter.
2. **Maricopa County, AZ — Assessor Sales Affidavits.** Home turf: Lead Central already runs 8 Arizona feeds nightly, the file is free, and it is one of the rare assessor feeds that carries **grantor + grantee names with sale date and price** — the fastest path to a named new-homeowner digest for the existing Arizona subscriber base (Phoenix metro: 2,997 buyers).
3. **Philadelphia, PA — RTT Summary (CARTO SQL).** 5.2M transfer records **with grantor/grantee names**, on the same CARTO SQL pattern the permit map already ranked #2 for Philadelphia L&I — one new pattern buys both permits and deeds in a 5,074-establishment metro. (Runner-up, build #4: Cook County Parcel Sales — bigger metro, but no names and an unresolved licence question put it behind Philadelphia.)

*Not ranked, deliberately:* Connecticut deeds (no timely public source — §6.5) and marriage licenses anywhere except a Miami-Dade paid-file pilot (§3). Both are follow-up research items, not builds.

---

### Sources (all retrieved 2026-12-29 unless dated otherwise)

Cook County Open Data portal & Parcel Sales dataset (`wvhk-k5uv`) · NYC Open Data ACRIS datasets (`bnx9-e6tj`, `8h5j-fqxa`, `636b-3b5g`) and DOF sales (`usep-8jbt`, `w2pb-icbu`); NYC DOF Rolling Sales page, nyc.gov · OpenDataPhilly Real Estate Transfers / RTT Summary (CARTO SQL), City of Philadelphia Dept. of Records release, phila.gov · data.ct.gov, OPM Real Estate Sales 2001–2024 GL (`5mzw-sjtu`) · Maricopa County Assessor Data Downloads page and Maricopa County Recorder public-records pages · King County Assessor Data Download page; King County Recorder Online Records Search FAQ · DC GIS CAMA sales layers (Property_and_Land_WebMercator), maps2.dcgis.dc.gov · DataSF Assessor Historical Secured Property Tax Rolls (`wv5m-vpq2`) · Miami-Dade Clerk of the Court and Comptroller — Marriage Public Access folder layout (rev. 2026-02-24) and Commercial Data Services page · PostalPro (USPS) NCOALink licensing page, postalpro.usps.com · ICPSR 39568, County-Level Marriage and Divorce Data 2011–2019 · U.S. Census Bureau, County Business Patterns 2023 (`cbp23st.zip`, `cbp23msa.zip`), computed in §4 · Mover lead-provider terms comparison (providers' own mover-facing pages, read 2026-12-02 by alltrucksout.com) · Focus USA new-mover data licence page · Lead Central production figures and pricing as given in the assignment (Dec 29, 2026 run).
