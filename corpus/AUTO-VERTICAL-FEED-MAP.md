# Auto Vertical — Feed Map (Lead Central, second vertical)

**Date:** 2026-12-29 · **Status:** Research complete; nothing built, no signups, no API keys, no outreach.
**Purpose:** Scope the auto-industry vertical of the Lead Central system — the same playbook as permits (public data feed → normalized pipeline → CRM → leads for businesses that depend on them), applied to auto-service demand: *public data feed → pipeline → CRM → demand digests for dealership service departments and repair shops.*
**Method:** Every feed marked VERIFIED had its actual API/dataset page or file opened live on 2026-12-29 (live API calls, Socrata `count(*)`/sample-row queries, flat-file downloads with counts computed locally, HTTP header checks). Anything not opened is marked UNVERIFIED. Buyer concentration uses the identical method as the permit map: **U.S. Census Bureau, County Business Patterns 2023** (released 2025-06-26), 2017 NAICS, employer establishments (`EST`, total legal-form row only). Method cross-validated: recomputing the permit map's NY 238220 figure from the raw CBP file reproduced its published 7,061 exactly.
**Permit baseline for comparison:** 8 Arizona feeds + Hartford CT live; ranked seaboard expansion in `EASTERN-SEABOARD-FEED-MAP.md`.

---

## 1. Ranked shortlist — the first 3 builds

Ranked by **feed availability × buyer concentration × how directly the signal converts to a service visit**.

| # | Build | Why it ranks here |
|---|---|---|
| 1 | **NHTSA Recalls — flat file + API → franchise dealer service departments** | The closest analog to a permit feed in this vertical. National, keyless, refreshed daily (file `Last-Modified` was **today**, 2026-12-29 08:03 GMT; newest campaign report date in file 2026-12-22). Computed from the downloaded file: **250,329 rows · 15,535 campaigns all types · 13,865 vehicle campaigns**; in 2026 alone **820 new vehicle campaigns covering 39,281,998 vehicles** (per-campaign units, deduped). A recall is the most direct demand signal that exists in auto: the owner is formally notified, the remedy is **free to the owner and paid to the dealer by the manufacturer**, and it must be done at a franchise dealer of that brand. Campaign number is a natural identity key — the permit number of this vertical. Buyer pool is countable and concentrated (CBP: 441110 new-car dealers — CA 2,073 · TX 1,720 · FL 1,303 · NY 1,130). |
| 2 | **New York failed-inspection + inspection-expiration feed (data.ny.gov Socrata) → independent repair shops** | The only vehicle-level, programmatic, state inspection feed verified in this survey — and it is enormous: **65,196,015 inspection records**, newest inspection 2026-12-12. It carries the two signals independents live on: **failed safety inspections** (a vehicle that legally must be repaired and re-inspected — **12,110 FAIL results in November 2026 alone**, counted live) and **inspection expiration dates** (a recurring annual demand clock for every vehicle in the state). Fields include VIN, year/make/model, odometer, fuel type, result, and the inspecting facility's DMV number — which joins directly to build #3's roster. Socrata — the exact pattern the pipeline already runs. NY is the #4 buyer state (6,951 establishments) and the #1 metro (6,120). |
| 3 | **The buyer-roster build — NY DMV Licensed Facilities + CT Licensed Automobile Dealers/Repairers (both Socrata, both verified live)** | In the permit system, the feeds that published contractor names were the most valuable because they carried the buyer. This vertical's demand feeds carry **no buyer identity at all** (see §5), so the roster has to be built as its own adapter — and two are already verified: **NY DMV Facilities Licensed by DMV — 54,515 license rows** (repair shops `RS` 18,279 · used-car dealers `DLU` 10,753 · inspection stations `ISP` 10,440 · new-car dealers and more), with business name, street address, ZIP, county, owner name, and geocoordinates; renewals current to 2026-12-04, expirations running to 2028. **CT — 5,384 licensed dealers/repairers/leasing companies** with name, address, license type, expiration. Without this layer, builds #1–2 have no one to sell to outside AZ-style guesswork. Every future state expansion repeats this pattern (state DMV/dealer-board rosters) before it repeats the demand feed. |

**Explicitly NOT on the list:** used-car listing data (no genuinely public programmatic source exists — §3.4) · TX/PA/NC/VA vehicle-level inspection data (no open feed exists — §3.2) · NHTSA Safety Ratings (a consumer-shopping signal, not a service-demand signal; live probe also returned empty — UNVERIFIED).

---

## 2. Concentration — where the buyers are

**Source for every figure in this section:** U.S. Census Bureau, **County Business Patterns 2023**, 2017 NAICS, employer establishments (`EST`). State file: https://www2.census.gov/programs-surveys/cbp/datasets/2023/cbp23st.zip · Metro file: https://www2.census.gov/programs-surveys/cbp/datasets/2023/cbp23msa.zip · Metro names: July 2023 CBSA delineation (same file/method as the permit map; shared metros cross-check — e.g. 35620, 33100, 37980 names match). CBP counts **employer establishments only** — nonemployer solo operators are excluded, so these are a floor and a ranking signal. Codes: **441110** new car dealers · **811111** general automotive repair · **811122** automotive electrical & electronic repair · **811191** oil change & lubrication shops. Computed locally from the raw files on 2026-12-29; working files in `research-auto/` (`cbp_states.json`, `cbp_metros.json`).

### Top states, ranked by total establishments (4 NAICS codes)

| Rank | State | 441110 Dealers | 811111 General repair | 811122 Electrical | 811191 Oil/lube | Total |
|---|---|---|---|---|---|---|
| 1 | CA | 2,073 | 9,799 | 828 | 812 | **13,512** |
| 2 | TX | 1,720 | 6,340 | 586 | 1,143 | **9,789** |
| 3 | FL | 1,303 | 5,203 | 561 | 524 | **7,591** |
| 4 | NY | 1,130 | 5,298 | 269 | 254 | **6,951** |
| 5 | PA | 1,046 | 4,533 | 208 | 210 | **5,997** |
| 6 | IL | 889 | 3,891 | 229 | 364 | **5,373** |
| 7 | OH | 873 | 2,921 | 145 | 306 | **4,245** |
| 8 | NC | 705 | 2,793 | 217 | 330 | **4,045** |
| 9 | MI | 717 | 2,549 | 254 | 521 | **4,041** |
| 10 | GA | 618 | 2,265 | 208 | 347 | **3,438** |
| | **US total (50 states + DC + PR)** | | | | | **123,053** |

### Top metros (CBSA), ranked by total establishments

| Rank | Metro | 441110 | 811111 | 811122 | 811191 | Total |
|---|---|---|---|---|---|---|
| 1 | New York-Newark-Jersey City, NY-NJ | 910 | 4,773 | 233 | 204 | **6,120** |
| 2 | Los Angeles-Long Beach-Anaheim, CA | 702 | 3,076 | 220 | 218 | **4,216** |
| 3 | Chicago-Naperville-Elgin, IL-IN | 553 | 2,886 | 153 | 255 | **3,847** |
| 4 | Dallas-Fort Worth-Arlington, TX | 381 | 1,725 | 107 | 306 | **2,519** |
| 5 | Philadelphia-Camden-Wilmington, PA-NJ-DE-MD | 381 | 1,906 | 78 | 77 | **2,442** |
| 6 | Miami-Fort Lauderdale-West Palm Beach, FL | 366 | 1,525 | 149 | 125 | **2,165** |
| 7 | Houston-The Woodlands-Sugar Land, TX | 317 | 1,485 | 122 | 189 | **2,113** |
| 8 | Atlanta-Sandy Springs-Roswell, GA | 298 | 1,345 | 122 | 201 | **1,966** |
| 9 | Washington-Arlington-Alexandria, DC-VA-MD-WV | 318 | 1,313 | 87 | 119 | **1,837** |
| 10 | Boston-Cambridge-Newton, MA-NH | 336 | 1,236 | 109 | 129 | **1,810** |

### Eastern Seaboard states (the permit system's home turf)

FL 7,591 · NY 6,951 · PA 5,997 · NC 4,045 · GA 3,438 · NJ 3,319 · VA 3,276 · MA 2,615 · MD 2,237 · SC 1,711 · CT 1,332 · NH 904 · ME 823 · WV 697 · VT 447 · RI 425 · DE 354 · DC 31 (DC's dealers physically sit in the MD/VA suburbs — the Washington metro total of 1,837 is the real market).

**Read of the cross:** the buyer pool is ~1.4× the permit vertical's seaboard contractor pool and it is *less* feed-dependent — the #1 demand feed (recalls) is national, so buyer concentration alone sets the sales order: NY metro, South Florida, Philadelphia, and Boston are all top-10 buyer markets that also sit inside the permit system's existing footprint. The structural difference from permits: **811111 independents are the volume (roughly 4–5× the dealer count in every state), but the recall signal can only be sold to the 441110 slice** — franchise dealers are fewer, richer per location, and the only businesses that can perform most recall remedies (§5.2).

---

## 3. Feed tables

Columns: Source · Platform · Endpoint · Volume/cadence · Key fields · Buyer or owner identity? · License/terms · Status. "Volume" is the live count read on 2026-12-29 unless noted. Key = none for every VERIFIED feed.

### 3.1 Federal — NHTSA (the demand-signal core)

| Source | Platform | Endpoint | Volume / cadence | Key fields | Identity? | License | Status |
|---|---|---|---|---|---|---|---|
| Recalls — flat file (post-2010) | Bulk download (ODI) | `https://static.nhtsa.gov/odi/ffdd/rcl/FLAT_RCL_POST_2010.zip` | **250,329 rows · 15,535 campaigns (13,865 vehicle)**; file refreshed **2026-12-29** (Last-Modified header checked today); newest campaign report 2026-12-22; 2026 YTD: 820 vehicle campaigns / 39,281,998 vehicles affected (computed from the file) | Campaign #, make, model, year range, component, manufacturer, units affected, report date, defect summary, consequence, remedy text, park-it / park-outside flags | **NO owner data. NO geography.** Vehicle cohorts only | US Gov't work — public domain | **VERIFIED** (downloaded + counted today) |
| Recalls — API | REST (api.nhtsa.gov) | `https://api.nhtsa.gov/recalls/recallsByVehicle?make=&model=&modelYear=` | Per-vehicle lookup; live-tested today (2020 F-150 → 11 campaigns; 2022 Tesla Model 3 → 18) | Same as flat file **plus `overTheAirUpdate` flag** — separates "must visit a dealer" campaigns from software-only fixes | NO | Public domain | **VERIFIED** (live calls today) |
| Complaints — API | REST (api.nhtsa.gov) | `https://api.nhtsa.gov/complaints/complaintsByVehicle?...` | Per-vehicle lookup; live-tested today (2020 F-150 → 77 complaints) | Component, incident date, crash/fire/injury flags, redacted narrative, partial VIN | NO (narratives redacted by NHTSA) | Public domain | **VERIFIED** (live call today) |
| Complaints — flat files | Bulk download (ODI) | `https://www.nhtsa.gov/file-downloads?p=odi/ffdd/cmpl/` → `FLAT_CMPL.zip` + 5-year chunks 1995–2026 | Full file refreshed **2026-12-27** per the NHTSA downloads index opened today; header check today confirms current | Same as API, bulk | NO | Public domain | **VERIFIED** (index page + file headers today) |
| Manufacturer communications (TSBs) | Bulk download (ODI) | `https://static.nhtsa.gov/odi/ffdd/tsbs/TSBS_RECEIVED_2025-2026.zip` (+ earlier chunks) | Current chunk Last-Modified **2026-12-29** (header checked today) | Service bulletins / manufacturer communications by make-model-year — known-failure patterns shops can market against | NO | Public domain | **VERIFIED** (header today; contents not parsed) |
| vPIC (VIN decoder) | REST | `vpic.nhtsa.gov/api/` | Would normalize VIN → year/make/model/plant for the NY inspection feed | — | — | Public domain | **UNVERIFIED** — endpoint returned empty responses through today's access route; retest before relying on it |
| Safety Ratings (NCAP) | REST (api.nhtsa.gov) | `https://api.nhtsa.gov/SafetyRatings/...` | Live probe today returned `Count: 0` for a known vehicle — treat as not confirmed | Star ratings by year/make/model | NO | Public domain | **UNVERIFIED** — and not a service-demand signal in any case; excluded from the shortlist |

**Owner/dealer-actionable segmentation (recalls):** the API's `overTheAirUpdate`, `parkIt`, and `parkOutSide` flags are the segmentation layer — a campaign is dealer-actionable when the remedy requires a physical visit (not OTA) — and the flat file's remedy text + component field carry the same distinction in text form. There is **no owner-level segment**: NHTSA publishes campaigns against vehicle cohorts (year/make/model), never against owners, VINs, or ZIPs. Any geography must come from a state feed (§3.2) or from the buyer's own market knowledge.

### 3.2 State inspection / emissions datasets

| State | Platform | Endpoint | Volume | Key fields | Identity? | Status |
|---|---|---|---|---|---|---|
| **NY — DMV Vehicle Inspections** | Socrata (data.ny.gov) | `vezn-fmmk` | **65,196,015 records**; newest inspection **2026-12-12**; **12,110 FAIL safety results in Nov 2026** (live counts today) | VIN, year/make/model, registration class, inspection date + **expiration date**, **result (PASS/FAIL)**, odometer, fuel/hybrid, OBD check, inspecting **facility #**, certificate # | Vehicle-level (VIN) but **no owner name/address** | **VERIFIED** — the standout state feed of this vertical |
| MA — Vehicle Census (MassDOT) | ArcGIS Hub | `geo-massdot.opendata.arcgis.com` (Massachusetts Vehicle Census) | Vehicle-level records **anonymized/aggregated by municipality & ZIP**; built from RMV registrations + inspection odometer readings; **quarterly** updates per MassDOT | Garaging town/ZIP, vehicle type/use, fuel class, model year, mileage accrual (VMT) | NO — aggregate by design (statutorily anonymized) | **PARTIAL** — existence, contents, and cadence VERIFIED from Mass.gov's launch announcement + MassDOT materials opened today; **live service endpoint/record count UNVERIFIED** (Hub API did not return it today). A territory-planning signal (fleet age/fuel mix by town), not an event feed |
| TX | — | — | — | — | — | **NO OPEN FEED FOUND.** Socrata catalog search of data.texas.gov returned no vehicle-inspection dataset. Per the Texas TRCC data-resources page (opened today), TxDMV motor-vehicle data is **fee-based and DPPA-protected**, request-only. Dead end for the programmatic playbook |
| PA | Socrata (data.pa.gov) | — | — | — | — | **NO DATASET FOUND.** Catalog searches for "inspection"/"emissions" on data.pa.gov return only industrial air-quality datasets (EIS/CEMS) — no vehicle inspection or station-level vehicle dataset. PennDOT station lists are web/PDF lookups, not a feed |
| NC | — | — | — | — | — | **NO OPEN FEED.** Program exists (annual safety statewide; emissions in 19 counties, per NC DEQ pages opened today) but there is **no public vehicle-level database**; the DMV inspection-station locator on ncdot.gov is a web lookup, not a dataset. ⚠️ Program risk: NC law already passed removes emissions inspections from 18 of 19 counties, and a 2026 law removes Mecklenburg too (per DEQ program materials) — the NC inspection signal is legislatively shrinking |
| VA | — | — | — | — | — | **UNVERIFIED / none located.** Socrata catalog queries against data.virginia.gov returned no parseable results today; no vehicle-level inspection dataset was located. Do not assume one exists — VA safety inspections are run by State Police-licensed stations with no known open-data publication |

### 3.3 Dealer / facility rosters — the BUYER list (analog of contractor names)

| Roster | Platform | Endpoint | Volume | Key fields | Status |
|---|---|---|---|---|---|
| **NY — Facilities Licensed by the DMV** | Socrata (data.ny.gov) | `nhjr-rpi2` | **54,515 license rows** (one row per facility × license type); by type: Repair Shop 18,279 · Used-Car Dealer 10,753 · Inspection Station 10,440 · Repair Shop Branch 3,429 · Transmission 1,762 · New-Car Dealer (DLN 1,340 + DLW 1,443 + DLB 895 + DLS 199) · + ATV/boat/salvage etc. | Facility name, street, city, ZIP, county, **owner name**, business type, issuance/renewal/**expiration**, **lat/lon** | **VERIFIED** (live counts + samples today). Freshness: max renewal 2026-12-04, expirations to 2028 — current. ⚠️ Rows include lapsed licenses (a sampled facility's license expired 2021) — **filter on expiration date before use** |
| **CT — Licensed Automobile Dealers, Repairers, Leasing Companies & Manufacturers** | Socrata (data.ct.gov) | `apne-w8c6` | **5,384** | Business name, address, city, ZIP, license #, license type (e.g. USED DEALER), expiration | **VERIFIED** (live count + sample today) |
| Other states (pattern, not yet verified) | State DMV / dealer board / AG licensing portals | — | — | — | **UNVERIFIED** — two further Socrata-catalog hits surfaced in search ("On Highway Motor Vehicle Dealers" `pnst-7xy7`, "Vehicle Inspection Facility Locations" `t6tk-mr48`) whose home portals could not be confirmed today; every other state is an individual portal research task, exactly as municipal permits were. FL/TX dealer lists are known to be lookup-style or fee-based — treat as UNVERIFIED until opened |

### 3.4 Used-car listing / market data

**Plainly: there is no genuinely public programmatic source.** Cars.com, AutoTrader, CarGurus, Edmunds, and Cars & Bids expose inventory only through commercial/partner APIs and dealer feeds; Craigslist and Facebook Marketplace have no public API at all. The nearest public artifacts are aggregate price indices (e.g. Manheim Used Vehicle Value Index — published report, not a feed) — **UNVERIFIED as a programmatic source** and not opened today. The used-car lane is a dead end for this playbook and should not be promised. (One adjacent verified exception: Maryland MVA vehicle-sales counts by month surfaced in the Socrata catalog — an aggregate market stat, not listings; not pursued.)

---

## 4. The product shape — what carries over, what changes

The six-stage pipeline and the unified CRM carry over almost intact. The discipline is the product; only the signal and the buyer change.

| Stage | Permits (today) | Auto vertical | Changes? |
|---|---|---|---|
| **Ingest** | Nightly Socrata/ArcGIS pulls per municipality | Nightly: NHTSA flat-file freshness check (HEAD `Last-Modified` → download on change) + recalls API deltas; Socrata pull for NY inspections (new rows since last run) and roster snapshots (NY/CT) | Pattern identical; one new source type (federal bulk file). The flat file's daily refresh makes the Monitor freshness check trivial — the Hartford pattern, but the file itself carries its timestamp |
| **Normalize** | One canonical permit schema | Two record families in one schema discipline: **(a) demand events** — {source, signal type, campaign #/certificate #, year-make-model cohort, component, geography (where the source has it), signal date, action window/expiry, units affected}; **(b) buyer records** — {business name, type, address, ZIP/county, license #, expiration, lat/lon} | Schema discipline unchanged; the demand record is a **cohort**, not a job at an address — the one real schema change |
| **Tag** | Keyword trade tagging (roofing/HVAC/…) | Signal tagging: recall-brakes / recall-airbag / recall-electrical / failed-inspection / inspection-due-window / TSB-known-failure; vehicle tagging: brand (for dealer matching), fuel/EV, age band | Tagging logic pattern unchanged; vocabulary changes; **brand tagging is new and load-bearing** — a Ford campaign is only sellable to Ford dealers |
| **Render** | Per-subscriber digest from their trade × territory | Per-subscriber digest from their **brand/franchise × territory** (dealers) or **signal × radius** (independents): "New this week: 3 campaigns on vehicles you service, ≈X vehicles in your metro cohort; 214 inspections expire next month in your ZIPs; 31 failed inspections at stations within 10 miles" | Render is the same engine; the subscription key changes from trade×city to brand×territory / signal×radius |
| **Deliver** | Email digest, logged per subscriber | Identical — email digest to service managers / shop owners, logged per subscriber | **Unchanged** |
| **Monitor** | Feed freshness + fail-loud | Identical, plus two new checks: roster license-expiration filtering (never deliver a lapsed buyer as a prospect) and campaign dedupe integrity | Pattern unchanged; checks extend |

**Identity & dedupe (carries over, new keys):** permit number → **campaign number** for recalls (a campaign is delivered to a subscriber once, ever; later rows for the same campaign are updates, not new leads) and **inspection certificate number** for NY inspections. The NY feed publishes full VINs — VIN is used only as an internal dedupe key, never as a marketing key and never enriched (§5.4).

**CRM:** the unified CRM's views map 1:1 — Dashboard (feeds reporting), Pipeline Runs (nightly ingest log), Subscribers (shops/dealers on digest plans), Client View (the digest + lead file the buyer sees), System (the six stages), Coverage Map (states × feed status — this map is its data source). What the CRM sells changes from "permits in your city" to "demand in your brand and territory" — the [amount]–[amount] system-sale framing survives intact.

---

## 5. Honest gaps — where the auto analogy breaks

1. **THE structural break: no owner contact data exists in any public feed.** Permits (in the best states) publish the contractor's name and sometimes phone — the lead *is* a reachable business. Auto demand data publishes **vehicle cohorts, never people**: recalls have no owner, no VIN, no geography; NY inspections have VINs but no owner name or address; MA census is anonymized by statute. **This product cannot sell "leads with phone numbers."** What it sells is *demand intelligence with a delivery clock* — which campaigns/cohorts/failures are active in a buyer's territory this week — and the buyer reaches owners through their own channels (dealer CRM and OEM recall-notification lists, their existing customer file, direct mail they source themselves). Price and pitch must be built on that truth, not on the permit analogy.
2. **The recall signal routes to dealers only.** Recall remedies are performed free to the owner and reimbursed by the manufacturer, in practice at franchise dealers of that brand — the 811111 independent majority **cannot capture most recall remedy work** (their play is the failed-inspection and out-of-warranty/TSB signals, plus maintenance the recall visit shakes loose at dealers, not at their shop). Selling recall digests to independents would be selling a signal they can't act on — the vertical therefore has *two* sub-products with different buyers, not one.
3. **Geography is the weak layer.** The richest feed (recalls) is national with zero location. Localization comes only from state inspection/registration data — verified in exactly **one** state at vehicle level (NY) and one at aggregate level (MA). Everywhere else, a "territory digest" is really a *national cohort digest filtered by the buyer's brand* — still useful to a dealer (their OEM area is brand-defined), but it is not the address-level precision the permit product leads with.
4. **Compliance flags (flagged, not solved — needs counsel before any owner-facing use):** (a) **DPPA** (18 U.S.C. §2721) restricts use/disclosure of DMV personal data — the reason TX sells its data under permissible-purpose rules; nothing in this design touches DMV personal data, and the line must stay there. (b) The demand *data* is public-domain federal safety data and public state data — using it is not the regulated act; **contacting vehicle owners would be** (TCPA, state telemarketing and dealer-advertising rules), and this product as scoped sells to businesses, not owners. (c) NY publishes full VINs: treat VIN strictly as an internal dedupe key; never join it to any owner dataset — that join is exactly what DPPA exists to prevent.
5. **Inspection programs are a shrinking substrate.** TX has no open feed and a request-only regime; NC's legislature has already voted to strip emissions inspections from 18 of 19 counties plus Mecklenburg (per NC DEQ program materials opened today); other states periodically narrow or repeal programs. NY's feed is strong *today* — build on it, but the Monitor stage must watch program status, not just feed freshness.
6. **Rosters decay.** State license rosters include lapsed and expired facilities (verified in NY samples). The roster build needs expiration filtering and renewal-date monitoring from day one, or the buyer list quietly fills with closed shops — the exact failure the permit system's fail-loud rule exists to prevent.
7. **Dead ends, plainly:** used-car listing data (no public API — §3.4) · TX/PA/NC/VA vehicle-level inspection data (no open feed — §3.2) · Safety Ratings as a demand signal (wrong signal; also UNVERIFIED live) · vPIC (could not be opened today — UNVERIFIED; the NY adapter will need it or an equivalent decoder, retest first).

---

## 6. Verification log (2026-12-29)

Live-opened today: NHTSA recalls API (2 test vehicles) · NHTSA complaints API (1 test vehicle) · NHTSA flat-file downloads index + `FLAT_RCL_POST_2010.zip` (downloaded; 250,329 rows / 15,535 campaigns / 2026 units computed locally) + `FLAT_CMPL.zip` and `TSBS_RECEIVED_2025-2026.zip` header checks · data.ny.gov `vezn-fmmk` (count 65,196,015; sample rows; max inspection date 2026-12-12; Nov-2026 FAIL count 12,110) and `nhjr-rpi2` (count 54,515; business-type breakdown; samples; renewal/expiration maxima) · data.ct.gov `apne-w8c6` (count 5,384; sample) · Socrata catalog searches (data.texas.gov, data.pa.gov, data.nc.gov, data.virginia.gov — no vehicle-inspection datasets found) · Mass.gov MassDOT Vehicle Census announcement + MassDOT/UMass materials (existence/contents/cadence) · Texas TRCC data-resources page (TxDMV fee/DPPA) · NC DEQ emissions-program pages (program scope; no public database; legislative shrink) · Census CBP 2023 state + MSA files (downloaded; all §2 figures computed locally; method validated against the permit map's NY 238220 = 7,061).
Marked UNVERIFIED rather than asserted: vPIC endpoint · Safety Ratings endpoint behavior · MA Vehicle Census live service endpoint/count · `pnst-7xy7` / `t6tk-mr48` roster portals · VA inspection data (none located) · Manheim index as a feed.
*All research was read-only against public endpoints on 2026-12-29; no accounts, signups, or API keys were created.*
