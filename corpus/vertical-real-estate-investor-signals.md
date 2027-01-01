# Lead Central — Vertical Scope: Real Estate Investor Signals

**Built:** 2026-12-29 · **Vertical:** distress / motivation signals sold to real estate investors, wholesalers, and fix-and-flip operators.
**Signals in scope:** foreclosure & pre-foreclosure filings · probate filings · tax liens / tax delinquencies · code enforcement violations · eviction filings (landlord-distress / turnover signal).
**Method (same standard as `EASTERN-SEABOARD-FEED-MAP.md`):** every feed below was checked live on 2026-12-29 via web search against the publisher's own portal / dataset page (dataset ID, volume, cadence read from the source or from a named mirror that quotes the source's own count). **Verification caveat, stated once and applied throughout:** the `browser.open` text-fetch service failed on every attempt in this session (service error, not a source failure), so Socrata `columns.json` / `count(*)` API URLs could not be opened directly today. Feeds are therefore tagged **VERIFIED (SEARCH)** where the official dataset page and its ID/volume/cadence were surfaced and read in live search results on 2026-12-29, and **UNVERIFIED** where only a third party describes them. Before any adapter is built, re-run the one-line API open (`/api/views/<id>/columns.json` + `$select=count(*)`) from a working browser session — that is a 10-minute confirmation, not a research redo. No signups, no API keys, no outreach, nothing posted.

**Production facts cited (given, verified upstream):** Lead Central already runs 8 Arizona feeds + Hartford CT nightly. Dec 29, 2026 run: 2,657 permits pulled, 13 subscribers, 13/13 digests sent, 0 errors, 42 leads. Pricing: **Lead Feed [amount] · Lead System [amount]year one · Revenue System [amount]year one.**

---

## 0. What already exists — the code-enforcement base (Emmanuel's original Lead Central feed)

From `~/workspace/lead-central/code-enforcement/` (`COVERAGE.md`, `FEED-REPORT.md`, `research-metro.md`, `research-nonmetro.md`, all verified live 2026-11-04):

- **5 verified live city feeds, 2 counties — cities publish code cases in Arizona, counties do not:**
  | City | County | Platform / endpoint | Total cases in source | 30-day test pull (Nov 4) |
  |---|---|---|---|---|
  | Glendale | Maricopa | ArcGIS `GlendaleOne_Code_Compliance_Cases/FeatureServer/0` | 58,170 | 957 |
  | Mesa | Maricopa | Socrata `citydata.mesaaz.gov/resource/hgf6-yenu.json` (65 cols) | 82,754 | 556 |
  | Scottsdale | Maricopa | ArcGIS `OpenData_Tabular/MapServer/10` | 18,824 | 478 |
  | Tempe (pilot) | Maricopa | ArcGIS `CodeViolationCase/FeatureServer` layers 1+3 | 932 active | 455 |
  | Tucson | Pima | ArcGIS `PermitsCode/MapServer/102` (`ENGOV_CodeCases`) | 25,863 | 365 |
  | **Total test pull** | | | | **2,811 deduped records** |
- **Phoenix is LIMITED, not live:** 31,438 real NSD property-maintenance cases on the city's ArcGIS layer, but the layer publishes **no case-date and no structured violation type**, so it cannot be freshness- or type-filtered. Not sold as coverage.
- **55+ other Arizona jurisdictions checked: no public source.** Their cases sit in Accela / EnerGov / CitizenServe per-record portals with no API. That negative result is the single most important fact in this vertical (see §3): even in one metro, in one state, most jurisdictions publish nothing machine-readable.
- Pull scripts exist (`pull_tempe.py`, `pull_tucson.py`, `pull_metro.py`) on a shared schema: city, county, case_date, violation_type, violation_detail, address, status, case_no, source. **Code enforcement is therefore the one signal in this vertical Lead Central already produces** — the other four signals are the expansion.

---

## 1. Verified feeds table

### 1A. Open-data portals (government-published, programmatic)

| # | Signal | Jurisdiction / platform | Endpoint / dataset ID | Volume (live-read 2026-12-29) | Cadence | Key fields | Key / signup | License / terms | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Code violations | **Chicago, IL — Building Violations** (Socrata) | `data.cityofchicago.org/resource/22u3-xenr` | **2,041,208** violations since 2006 (count as of 2026-12-20 via the dataset's published mirror of the Socrata source) | Daily | violation id/date/code, ordinance sections, status + status date, inspection #, inspection category, department bureau, property address, coordinates | None (Socrata keyless; app token only raises throttling) | City of Chicago Data Terms of Use; attribution required, redistribution permitted | **VERIFIED (SEARCH)** |
| 2 | Code violations | **New York City — HPD Housing Maintenance Code Violations** (Socrata) | `data.cityofnewyork.us/resource/wvxf-dwi5` (`/api/views/wvxf-dwi5/columns.json` is the schema route) | **11,534,478** rows upstream (open violations of any age + all violations inspected since 2025-01-01 = 3,905,430 in the current published view); portal updated 2026-12-28 | Daily | ViolationID, BuildingID, BBL, address + apartment, class A/B/C/I, NOV description, inspection/approval/status dates, current status, rent-impairing flag | None | NYC Open Data terms (Admin Code §23-502 — no licence restriction stated) | **VERIFIED (SEARCH)** |
| 3 | Code violations | **Philadelphia, PA — L&I Violations** (CARTO SQL) | `phl.carto.com/api/v2/sql?q=SELECT … FROM li_violations` (table `violations` in the city's CARTO explorer) | **1,451,562** rows (SQL `count(*)` read by a named open-data mirror, tested 2026-12-20) | Daily mirror of L&I eCLIPSE (city notes the mirror can lag the live system days–weeks on individual records) | case/violation number, violation date, code section + title, status (OPEN / COMPLIED), address, OPA parcel number, lat/lng | None | City of Philadelphia open-data terms (OpenDataPhilly) — free public use | **VERIFIED (SEARCH)** |
| 4 | Code enforcement | **Arizona — 5 cities** (ArcGIS + Socrata) | See §0 table (Tempe, Mesa, Glendale, Scottsdale, Tucson) | 186,565 cases across the 5 sources; 2,811 in the Nov 4 30-day deduped pull | Per-city (Mesa dataset refreshed daily; ArcGIS layers current to within days at verification) | case no., open date, violation type + detail text, address, status, parcel (Mesa) | None | City portal terms | **VERIFIED 2026-11-04** (prior pass, live queries; not re-opened today) |
| 5 | Evictions (executed) | **New York City — Evictions** (Socrata, Dept. of Investigation / City Marshals) | `data.cityofnewyork.us/resource/6z8x-wfk4` | **139,130** rows shown on the official dataset page (2017–present) | Daily | Court Index Number, Docket Number, eviction address + apartment, executed date, marshal name, residential/commercial, BBL, ZIP | None | NYC Open Data terms | **VERIFIED (SEARCH)** — ⚠️ **executed evictions only**: filings, judgments that never reach a marshal, and settlements never appear. This is a *lagging* turnover signal, not a filing feed |
| 6 | Tax liens | **New York City — Tax Lien Sale Lists** (Socrata, Dept. of Finance) | `data.cityofnewyork.us/resource/9rz4-mjek` | **264,142** rows; last publisher update **2025-12-01**. 2025 cycle: 29,972 properties on the 90-day notice list → 4,545 on the final sale list | **Sale-cycle only** (90/60/30/10-day notice lists, then final) — no lists exist for 2022–2024; latest cycle is 2025 | borough/block/lot (BBL), house number + street, ZIP, tax class, building class, notice cycle stage, water-debt-only flag. **No dollar amount, no owner name** | None | NYC Open Data terms | **VERIFIED (SEARCH)** — real but episodic: useful in a sale year, silent between sales |
| 7 | Foreclosure sales (court) | **Connecticut — Judicial Branch Pending Foreclosure Sales** (state court web list, **not an API**) | `sso.eservices.jud.ct.gov/foreclosures/Public/PendPostbyTownList.aspx` → per-town → per-sale detail pages | Live per-town counts read 2026-12-29, e.g. Bridgeport 19, Waterbury 14, Meriden 11, Stamford 10, Hartford 8, New Haven 8 pending sales (full list runs to dozens of towns) | Updated by the court as sales are scheduled | docket number, property address, sale date/time, committee (attorney) name, deposit amount, property description on the detail page | None — public web pages | CT Judicial Branch site terms | **VERIFIED (SEARCH) as a web list; NO API** — buildable only as an HTML scrape of a state court site; fragile, and it is the *end* of the foreclosure pipeline (judgment already entered), not pre-foreclosure |
| 8 | Eviction filings (aggregate) | **Connecticut — Weekly Evictions by Census Tract** (Socrata, data.ct.gov; Eviction Lab / CT Fair Housing Center) | data.ct.gov dataset "Connecticut Weekly Evictions by Census Tract" | Tract × week filing counts; portal record updated 2026-08-17 | Weekly (as published) | GEOID (census tract), week, eviction filings, pre-pandemic baseline average. **No addresses, no case numbers, no parties** | None | data.ct.gov terms | **VERIFIED (SEARCH)** — a *heat map*, not a lead feed: tells you which tracts are churning, never which property |
| 9 | Foreclosures (aggregate) | **Connecticut — CHFA Monthly Foreclosures by County** (Socrata, data.ct.gov) | data.ct.gov (CHFA housing dashboard datasets) | Monthly county counts, 2008–present as described | **DEAD — CHFA stopped maintaining the dashboard and datasets; no updates as of 2022** (publisher's own note) | county, month, foreclosure count. Aggregate only | None | data.ct.gov terms | **VERIFIED (SEARCH) — DEAD END**, do not build |
| 10 | Eviction filings (aggregate) | **Eviction Lab — Eviction Tracking System** (Princeton; research aggregator, not a vendor) | evictionlab.org/eviction-tracking — downloadable weekly/monthly CSVs by tract/ZIP | **1,251,076 filings in the past 12 months across the 43 cities / 11 states it tracks** (its own front page, updated Dec 1, 2026); CT statewide 16,562 filings past 12 months | Monthly updates | census tract / ZIP, week/month, filing count, filing rate vs. baseline. **Aggregate only — no property-level rows** | None (CSV download) | Eviction Lab terms (research use) | **VERIFIED (SEARCH)** — market-sizing / territory heat signal only |
| 11 | Tax delinquency | **Maricopa County, AZ — Treasurer research files** (county fee files, **not an API**) | Treasurer's Research Material guide (Rev. 08/2025): file **CD055** Tax Sale Advertising List · **CD035** Unpaid Current & Back Tax · **CD051** CP Expiration List — ordered by form + check, delivered by FTP | CD055 = every parcel advertised for the February tax-lien sale (January availability); the county's 2025 sale advertised 17,276 parcels (third-party summary of county history — treat as context, not a live count) | Annual (CD055, January) / on order (CD035, CD051) | CD055: parcel #, owner name, legal description, tax year(s), tax amount, full cash value. CD035: parcel #, amount due, tax status, valuations, **mailing address** (no owner-name field named in the guide) | **Paid files: CD055 [amount]· CD035 [amount]· CD051 [amount]**; mail-in order. The Treasurer's free delinquent-parcel map **prohibits commercial download without a sublicensing agreement** — do not build on the map | County research-material terms; commercial-purpose disclosure rules apply to records requests | **VERIFIED (SEARCH)** from the Treasurer's own guide PDF — the honest shape of tax data in our home county: cheap, annual, manual |
| 12 | Code violations / vacant + foreclosure registry | **Baltimore, MD** — Environmental Citations (ECB), Open Notices (housing code), Vacant Building Notices (ArcGIS, Open Baltimore) | Dataset IDs **not read** in this pass | Third-party pull dated 2026-12-28 reports 1,939 ECB citations and 427 open housing notices in 30 days, newest records 2026-12-22 / 2026-12-27 | Daily (per the same third-party pull) | address; vacant notices carry owner | None (expected — ArcGIS) | Open Baltimore terms (expected) | **UNVERIFIED** — promising (Baltimore also publishes a Tax Lien Certificate Sale Properties dataset per secondary sources), needs one direct pass to read layer IDs and counts before any claim |

**Dead / stale on purpose (checked, do not chase):** Cook County, IL recorder foreclosure datasets on Socrata are tagged **inactive — data covers 2013 through March 27, 2015** and the annual/scavenger tax-sale files are 2009–2011 era. Chicago's *violations* feed (#1) is alive; its county *foreclosure* feed is a museum piece. That split — city alive, county dead — is typical.

### 1B. The county-court / county-recorder reality for the other three signals

This is the core story of the vertical: **foreclosure, probate, and (in most places) tax delinquency are county records, and counties mostly do not publish APIs.**

| Signal | Where the record actually lives | What "getting it" usually means |
|---|---|---|
| Pre-foreclosure (NOD / lis pendens) | **County recorder / clerk of court** — the notice is *recorded* per county (judicial states: lis pendens filed with the court; non-judicial: Notice of Default / Notice of Trustee Sale recorded with the recorder) | Per-county recorder portals (search by name/date, often paid per document), bulk-data agreements that vary county by county, or a licensed aggregator (§1C). ATTOM's own documentation describes collecting pre-foreclosure data with "a team of aggregators… online, by monitoring newspapers, or by physically visiting places where notices are posted" — that sentence is the market admitting there is no clean national feed |
| Foreclosure (post-judgment / auction) | **County court + sheriff / court-appointed committee** (CT: Judicial Branch sale list, §1A #7; elsewhere: sheriff-sale lists, often PDFs or per-county web pages) | Per-county lists, each with its own format and update rhythm; the CT list is one of the better ones and it is still HTML-by-town with no API |
| Probate | **County probate court** (AZ: Superior Court probate; CT: **probate districts**, not counties — CT probate courts are organized by district, which is its own fragmentation layer) | Clerk dockets, per-court portals, or in-person / records-request pulls. **No state or county open-data probate API was found anywhere in this pass.** One probate-data vendor's own documentation states its probate list is **not available in CT, DE, ME, MD, MA, NH, NJ, RI, VT, DC, AK, or ND** — i.e., an incumbent literally cannot sell probate coverage in our CT expansion state |
| Tax liens / delinquency | **County treasurer / tax collector** (Maricopa: §1A #11) or city finance dept. where the city runs its own sale (NYC: §1A #6; Baltimore: tax-lien certificate sale list) | Annual sale lists, fee files by mail/FTP, or portal lookups. Cadence is set by the sale calendar (often **once a year**), not by when the owner fell behind |
| Eviction filings | **County / municipal court** (housing court, justice court) | Almost never published at property level. What exists publicly is (a) *executed* evictions in a few big cities (NYC #5), or (b) **aggregates** from the Eviction Lab / state portals (CT #8, #10) with no addresses. Filing-level, address-level eviction data is a court-records purchase, not an open-data pull |

**Scale of the fragmentation:** ~3,000 counties nationally (3,144 county-equivalents in Census geography), each with its own recorder/court/treasurer stack — multiplied in CT-style systems where the relevant unit is 169 towns and separate probate districts on top. The Eastern Seaboard feed map documented the same pattern for permits: five vendor portals (EnerGov, OpenGov, CitySquared, Accela, paper) account for nearly every blocked market, none with a public bulk API.

### 1C. Incumbent aggregators — competitor context (public pages only)

| Vendor | What it sells (from its own public pages) | Price (only where publicly listed on the vendor's own pages) | Access | Status |
|---|---|---|---|---|
| **ATTOM** | National property database (160M+ U.S. properties per its pricing page): ownership, mortgage, assessor/tax, sales history; **Premium adds pre-foreclosure data**, AVM, expanded profiles, building permits as add-on. Its Cloud help documents a Preforeclosure dataset — `ForeclosureDetails`, **26 million rows, 68 columns**, sourced from documents recorded by each County Recorder (NOD / lis pendens → Notice of Foreclosure Sale / Trustee Sale), updated daily Mon–Fri | **Basic Property API from [amount]** (its own pricing page); **Premium: contact us** — no public price | API key required; bulk files and Cloud delivery also offered | **VERIFIED (SEARCH)** — competitor context |
| **PropStream** | Investor platform: nationwide property search with filters and pre-built lead lists (incl. pre-foreclosure / foreclosure categories), comps, skip tracing (per-contact or via Connect add-on), direct mail, lead automation on higher tiers | From its own published cost guide: **Essentials [amount]** ([amount] annual), **Pro [amount]** ([amount] annual), **Elite [amount]** ([amount] annual); Connect add-on [amount] on Essentials | Subscription account; no public API on the listed plans | **VERIFIED (SEARCH)** — competitor context |
| **BatchLeads** | Wholesaler list platform: property database, list building/stacking, owner phone + email included on saved leads, BatchRankAI lead scoring, driving-for-dollars, direct mail, dialer add-on | From its own pages: **Growth [amount]** (3 users, 10,000 leads/mo, 20,000 exports), **Professional [amount]** (8 users, 35,000 leads — one vendor page says 30,000; its pricing table says 35,000, noted as an inconsistency on the vendor's own pages), **Scale [amount]** (26 users, 75,000 leads), Enterprise custom/annual | Subscription account | **VERIFIED (SEARCH)** — competitor context |

---

## 2. Buyer concentration — where the investors / wholesalers / flippers are

**Source:** U.S. Census Bureau, **County Business Patterns 2023** (latest vintage), **2017 NAICS**, employer establishments (`EST`, all legal forms of organization, `lfo = '-'`).
**Files (downloaded and computed 2026-12-29):** https://www2.census.gov/programs-surveys/cbp/datasets/2023/cbp23st.zip (`cbp23st.txt`) and https://www2.census.gov/programs-surveys/cbp/datasets/2023/cbp23msa.zip (`cbp23msa.txt`); CBSA names from the July 2023 delineation file (`list1_2023.xlsx`), the same method as the Eastern Seaboard feed map.
**Method:** filtered `naics ∈ {531390, 531210, 236118}`, summed `est` by state (FIPS) and by CBSA. Reproduction script + output: `.scratch-cbp/cbp2.py`, `.scratch-cbp/cbp_out2.json` in this folder.
**Codes:** **531390** Other activities related to real estate (the closest CBP home for investor/wholesaler operations) · **531210** Offices of real estate agents and brokers · **236118** Residential remodelers (the fix-and-flip / rehab-operator proxy).

**National floor: 322,390 employer establishments** — 531390: 23,159 · 531210: 163,894 · 236118: 135,337.
⚠️ **CBP counts employer establishments only.** Solo wholesalers and one-person flipping operations with no paid employees are **nonemployers and are excluded** — for this buyer pool especially, these numbers are a **floor and a ranking signal, not the market size**. The real buyer universe is materially larger and more dispersed than any table here.

### Top states

| Rank | State | 531390 | 531210 | 236118 | Total |
|---|---|---|---|---|---|
| 1 | CA | 4,062 | 22,558 | 16,792 | **43,412** |
| 2 | FL | 3,099 | 21,144 | 10,287 | **34,530** |
| 3 | NY | 1,377 | 6,584 | 13,427 | **21,388** |
| 4 | TX | 1,785 | 11,405 | 6,224 | **19,414** |
| 5 | IL | 901 | 4,933 | 6,209 | **12,043** |
| 6 | WA | 470 | 5,670 | 5,175 | **11,315** |
| 7 | CO | 652 | 7,456 | 3,026 | **11,134** |
| 8 | NC | 410 | 6,880 | 3,646 | **10,936** |
| 9 | GA | 709 | 6,227 | 3,126 | **10,062** |
| 10 | PA | 733 | 3,092 | 5,935 | **9,760** |
| 11 | AZ | 645 | 6,269 | 2,256 | **9,170** |

### Top metros (CBSA)

| Rank | Metro | 531390 | 531210 | 236118 | Total |
|---|---|---|---|---|---|
| 1 | New York-Newark-Jersey City, NY-NJ | 1,617 | 6,944 | 12,751 | **21,312** |
| 2 | Los Angeles-Long Beach-Anaheim, CA | 2,200 | 8,931 | 5,124 | **16,255** |
| 3 | Miami-Fort Lauderdale-West Palm Beach, FL | 1,314 | 6,493 | 2,827 | **10,634** |
| 4 | Chicago-Naperville-Elgin, IL-IN | 791 | 4,252 | 5,230 | **10,273** |
| 5 | Atlanta-Sandy Springs-Roswell, GA | 550 | 4,483 | 2,238 | **7,271** |
| 6 | **Phoenix-Mesa-Chandler, AZ** | 531 | 4,760 | 1,480 | **6,771** |
| 7 | Seattle-Tacoma-Bellevue, WA | 317 | 3,449 | 2,882 | **6,648** |
| 8 | Washington-Arlington-Alexandria, DC-VA-MD-WV | 641 | 2,873 | 2,993 | **6,507** |
| 9 | San Francisco-Oakland-Fremont, CA | 462 | 2,990 | 2,924 | **6,376** |
| 10 | Dallas-Fort Worth-Arlington, TX | 576 | 3,666 | 1,851 | **6,093** |
| 11 | Philadelphia-Camden-Wilmington, PA-NJ-DE-MD | 450 | 1,940 | 3,149 | **5,539** |
| 13 | Boston-Cambridge-Newton, MA-NH | 298 | 1,704 | 3,263 | **5,265** |

**Read:** the buyer pool and the verified-feed pool overlap unusually well in this vertical — NY metro (#1 buyers) has NYC HPD violations + evictions + tax-lien lists; Chicago metro (#4) has the largest single code-violation feed; Philadelphia (#11) has L&I violations; Phoenix (#6) is home turf where the code-enforcement pipeline already runs. FL (#2 state) and TX (#4) are buyer-rich but had **no feed verified in this pass** — that is a research gap, not a finding that none exist (see §4).

---

## 3. Differentiation — "I can just get this online, what makes your company different?"

### (a) What raw public data actually gives a DIY investor — and its real frictions

The honest answer starts with: **yes, much of the raw data is public, and some of it is free.** A determined investor can, today, download Chicago's 2M building violations, NYC's HPD violations and executed evictions, Philadelphia's L&I violations, and their own county's tax-sale list. What they cannot get is a *working system* out of it. The frictions, each grounded in a feed above:

1. **Fragmentation is the product's whole problem.** ~3,000 counties nationally; code cases are published **city by city** (in Arizona, 5 of 60 checked jurisdictions publish anything — §0); foreclosure/probate/tax live in **county** recorder/court/treasurer systems, and in CT probate isn't even county-level, it's district-level. There is no "the data" — there are hundreds of unrelated endpoints, portals, PDFs, and fee files.
2. **Most jurisdictions publish nothing programmatic at all.** Accela / EnerGov / CitizenServe / OpenGov portals with per-address lookups and no API are the norm (documented across both the AZ code-enforcement sweep and the Eastern Seaboard permit map). DIY means clicking property by property.
3. **Per-county fees and mail-order workflows.** Maricopa County — one of the more open counties in America — sells its tax-delinquency file for [amount]and its sale list for [amount]ordered by form and check, delivered by FTP, on an **annual** cycle (§1A #11). Its free map prohibits commercial download. Multiply that posture by every county in a territory.
4. **Inconsistent schemas, on purpose or not.** Mesa's ordinance field is literally misspelled in its API (`voilation_ordinance`); Scottsdale splits an address across five fields; NYC tax-lien rows carry no amount and no owner; every city's violation taxonomy is its own. Nothing joins to anything else without a normalization layer and a parcel/case key.
5. **Stale and silent feeds.** Cook County's foreclosure datasets have been frozen since 2015; CT's state foreclosure series died in 2022; NYC's tax-lien dataset has no 2022–2024 cycles at all. A DIY puller finds out a feed died when their list quietly gets old. Nothing alerts them.
6. **Aggregates where you need addresses.** The best free eviction data in the country (Eviction Lab, CT's tract file) is deliberately address-free. It tells you a neighborhood is hot; it will never give you a door to knock on.
7. **No intent tagging, no dedupe, no delivery, no monitoring.** Raw rows don't say *this owner has a code case + a tax lien + a pending foreclosure sale* (three signals stacking on one parcel is the actual buy signal), don't dedupe the same property across feeds, don't arrive in a CRM at 7 AM, and don't tell you when they stopped arriving.

### (b) What the Lead Central system adds

Built on the pipeline that already runs permits + code enforcement nightly (Dec 29 run: 2,657 permits, 13/13 digests, 0 errors):

1. **Nightly automated pull across jurisdictions** — every verified feed in the territory, pulled on schedule, not when someone remembers to download a CSV.
2. **Normalization to one schema** — the existing code-enforcement pull already uses a shared record shape (city, county, case_date, violation_type, violation_detail, address, status, case_no, source); this vertical extends the same discipline to foreclosure stage, lien amount, probate status, and eviction events so all five signals land in one table a buyer can filter.
3. **Dedupe by parcel / case identity — a property is never delivered twice.** The same house appearing in a code case, a tax list, and a foreclosure-sale list is **one lead with three signals**, not three leads billed three times. Incumbent list-sellers (§1C) sell rows; stacking signals on one parcel is what makes a lead worth calling first.
4. **Intent tagging → motivation scoring inputs.** Violation type and severity, lien amount and notice stage (90-day vs. final sale list is a motivation gradient, §1A #6), filing age, foreclosure stage (NOD → sale date set → auction), probate stage (petition → letters issued = someone finally has authority to sell). These are the fields a raw download doesn't compute.
5. **7:00 AM digest + CRM delivery** — the lead arrives where the buyer's day starts, in the system they already work, the morning after the filing hits the source. Speed-to-lead is the whole game in wholesaling: the first credible offer usually wins the conversation.
6. **Fail-loud monitoring.** A feed that goes dark surfaces as an explicit zero in the run report — the failure mode that killed Cook County's and CHFA's datasets for their DIY users (silent staleness) is the failure mode this system is built to announce.
7. **Territory exclusivity.** A lead is sold **once per territory**, not resold to five wholesalers the way incumbent lists are (the same PropStream/BatchLeads list is available to every subscriber in the market, at [amount]–[amount], forever). Exclusivity is the difference between a head start and a bidding war against everyone else who downloaded the same list.
8. **Local depth over national breadth** — in covered territories, coverage is built jurisdiction by jurisdiction from the primary source (including the unglamorous ones: court sale lists, treasurer files), not licensed as a national blur.

**Pricing frame for the conversation:** Lead Feed **[amount]** (vs. [amount] PropStream Essentials / [amount] BatchLeads Growth — the premium is the exclusivity + delivery + monitoring, and §3c says plainly what it is *not*), Lead System **[amount]year one**, Revenue System **[amount]year one**.

### (c) HONEST WEAK POINT — where DIY or an incumbent is genuinely close or ahead

**Say it plainly: on raw national coverage of foreclosure, probate, and tax-delinquency records, the incumbents are ahead of us today, and it is not close.** ATTOM already aggregates pre-foreclosure records from county recorders nationally (26M documented pre-foreclosure rows, daily updates, API/bulk/cloud delivery) and PropStream/BatchLeads already put filterable pre-foreclosure, tax-delinquent, and probate lists in a [amount]–[amount] self-serve product in markets where **we have no adapter built yet**. A Phoenix or Hartford investor who only wants a pre-foreclosure list tomorrow morning can buy one before we could build the county pipeline. Our code-enforcement feeds are genuinely differentiated (city-level, fresh, deduped, delivered); our other four signals are, today, a build plan plus a handful of verified big-city feeds — not a national dataset. **Our edge is freshness, signal stacking, territory exclusivity, and local depth in the territories we actually cover — not raw coverage, and we should never sell it as coverage we don't have.**

---

## 4. Honest gaps and dead ends

1. **browser.open API confirmation is still owed.** Every Socrata/ArcGIS/CARTO count in §1A rests on the publisher's dataset page / named mirrors surfaced in live search on 2026-12-29, because the text-fetch tool failed all session. The `columns.json` + `count(*)` opens must be re-run before any of these is called production-verified. Tagged accordingly (VERIFIED (SEARCH), not VERIFIED).
2. **Probate has no open-data route — anywhere found.** No state/county probate API surfaced in this pass; the record lives in county (or CT district) court dockets. At least one probate-list vendor explicitly excludes CT and most of New England. Probate is a scrape/records-request/aggregator-license decision, not an adapter build. **Do not sell probate coverage until a route is chosen and tested.**
3. **Pre-foreclosure at property level has no free national or AZ/CT route.** CT offers only the *end-stage* court sale list (HTML, no API). Maricopa pre-foreclosure means recorder documents (Notice of Trustee Sale) with no county API found in this pass. ATTOM licensing is the known shortcut; building county-by-county is the known grind.
4. **Eviction *filings* at property level are essentially unpublished.** NYC publishes executions only (a lagging indicator); everywhere else checked, filings exist only as Eviction Lab / state aggregates with no addresses. Any vendor claiming fresh filing-level eviction leads should be asked which court system they pull from, county by county.
5. **Tax data cadence is annual in the places that publish it.** NYC's lien-sale dataset has multi-year gaps; Maricopa's sale list is a January file. Tax delinquency is a slow-burn signal — valuable for stacking (§3b.3), weak as a standalone "fresh leads" promise.
6. **FL and TX are unverified, not empty.** #2 and #4 buyer states had no feed pass in this session (time-boxed to the signals above). Miami-Dade / other FL county clerk foreclosure and tax-deed sales and TX county foreclosure postings (TX foreclosure notices are posted at county level by law) are the obvious next research pass — **UNVERIFIED, no claims made here.**
7. **Baltimore is UNVERIFIED** (§1A #12) — dataset IDs and counts not yet read from the source.
8. **Buyer concentration understates this market specifically.** CBP excludes nonemployers; wholesaling is disproportionately a solo-operator business, so the true buyer count in every metro in §2 is higher than shown, by an amount this data cannot measure. Nonemployer Statistics (NES) would be the complement and was not pulled in this pass.
9. **Legal/terms exposure differs by signal.** Court and recorder records are public, but some publishers restrict commercial reuse (Maricopa's free map does; Mecklenburg County's permit terms in the feed map did). Each adapter needs its own terms read before commercial delivery — "public record" ≠ "free to resell in bulk" everywhere.

---

## 5. Ranked first-3 builds

1. **Chicago Building Violations adapter (Socrata `22u3-xenr`)** — largest verified code-violation feed in the country (2,041,208 rows, daily, keyless, same Socrata pattern the pipeline already runs for Mesa), landing in the #4 buyer metro (10,273 establishments); it extends the one signal we already sell into a top-5 market with near-zero new engineering.
2. **NYC investor-signal stack — HPD violations (`wvxf-dwi5`) + Evictions (`6z8x-wfk4`) + Tax Lien Sale Lists (`9rz4-mjek`)** — three keyless Socrata feeds in the #1 buyer metro (21,312 establishments) that share one join key (BBL), making NYC the first territory where **signal stacking** (§3b.3) is demonstrable end-to-end: violation + executed eviction + lien-sale stage on a single parcel.
3. **CT Judicial foreclosure-sales scrape (state court pending-sales list)** — the only verified foreclosure route in our live CT territory: small volume (dozens of pending sales statewide at any time) but zero competition from list incumbents, it pairs with the already-live Hartford feed, and it forces the court-HTML adapter pattern that every other foreclosure/probate county will need anyway.

---

*Sources read 2026-12-29: NYC Open Data dataset pages for `wvxf-dwi5`, `6z8x-wfk4`, `9rz4-mjek` and their published mirrors; City of Chicago Data Portal `22u3-xenr` via its published mirror; OpenDataPhilly / City of Philadelphia CARTO (`li_violations` count via named open-data mirror, tested 2026-12-20); CT Judicial Branch pending foreclosure sales list (jud.ct.gov); data.ct.gov catalog (CT Weekly Evictions by Census Tract; CHFA foreclosure datasets incl. the publisher's stopped-maintenance note); Eviction Lab Eviction Tracking System front page (updated Dec 1, 2026); Maricopa County Treasurer Research Material guide (Rev. 08/2025); Cook County Socrata catalog (inactive foreclosure/tax-sale datasets); ATTOM pricing page + ATTOM Cloud Preforeclosure dataset documentation; PropStream published cost guide (propstream.com); BatchLeads published pricing pages (batchleads.io); U.S. Census Bureau CBP 2023 state + metro files (computed, §2). Existing-work summary from `~/workspace/lead-central/code-enforcement/` (verified 2026-11-04). Nothing was signed up for, purchased, or contacted.*
