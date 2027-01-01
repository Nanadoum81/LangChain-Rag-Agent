# Permit Central — Connecticut Expansion Plan

**Written:** 2026-12-27 (research verified live 2026-12-27/28)
**Directed by:** Emmanuel, 2026-12-27 — keep gathering leads, do it more in Connecticut
(he now lives in Naugatuck, CT), then advertise on Facebook.
**Status:** Plan only. No signups, no purchases, no outreach made.

---

## 1. The Connecticut reality (read this first)

Connecticut is structurally the opposite of Arizona for this business:

- **There is no state permit database and no county government.** Every one of CT's
  169 towns issues its own permits through its own building official, on its own
  software. (Confirmed by the CT Record's permit guide and the state's own 2023
  DAS working-group survey: the common platforms are ViewPoint Cloud, Municity,
  OpenGov, and PermitLink — plus City Squared, iWorQ, Accela, and Tyler EnerGov.)
- **data.ct.gov has no usable permit feed.** Its only permit datasets are the DECD
  Annual Construction Report — town-level *counts* of new housing units, updated
  once a year. Useful for ranking towns by volume, useless as lead data.
  https://data.ct.gov/browse?tags=permits ·
  https://data.ct.gov/Housing-and-Development/DECD-Annual-Construction-Report-1997-2024/wmfh-25km
- **Exactly one CT city publishes a real, free, programmatic permit feed: Hartford.**
  Everything else is a search portal (built for residents looking up one address),
  not a data feed. That makes CT a "one feed + portal grind" market, not an
  "8 feeds in a weekend" market like Phoenix was.

**Consequence:** the CT digest has to aggregate several towns to reach the lead
volume one AZ city provides, and Phase 1 must be built on the one feed that exists.

---

## 2. Ranked source list

### Tier 1 — Buildable now (free, programmatic)

**1. City of Hartford — Accela → ArcGIS FeatureServer (RECOMMENDED FIRST BUILD)**
- Dataset: "Building Permits 20200101 to Current", City of Hartford open data,
  CC0 (public domain) license, synced **nightly** from the city's Accela system.
- Landing page: https://data.hartford.gov/maps/d595ae995fb049d3ac54919ebf24b1ac_0
- API endpoint (same ArcGIS REST shape as the AZ Phoenix/Tempe adapters):
  `https://utility.arcgis.com/usrsvcs/servers/d595ae995fb049d3ac54919ebf24b1ac/rest/services/HartfordOpenDataTables/FeatureServer/0`
- **Verified live 2026-12-28 by direct API query:**
  - 37,794 records (2020 → current), maxRecordCount 2000 (standard paging).
  - **281 permits with status "Issued" in December 2026 alone** (through Dec 23);
    819 issued Oct–Dec 2026 ≈ **~275 issued/month**.
  - Fields: `RECORD_ID` (permit #), `B1_APP_TYPE_ALIAS` (permit type),
    `DESCRIPTION` (full work description), `PROPERTY_ADDRESS`, `PROPERTY_ZIP`
    (native ZIP — no geocoding needed), `PARCEL_ID`, `Total_Construction_Cost`
    (estimated value), `DateIssued` (real date field), `DATE_OPENED`,
    `RECORD_STATUS`.
  - **Missing: contractor, applicant, and property-owner names.** Same gap class
    as the AZ Phoenix feed — the digest sells the job (address + scope + value),
    not who already won it. Workable; Tempe-style contractor data is a nice-to-have,
    not a requirement.
  - Hartford trade mix, issued Oct–Dec 2026 (from the live feed):
    Electrical 197 · Commercial Alteration 182 ([amount] total value) ·
    Residential Alteration 136 · Mechanical/HVAC 120 · Plumbing 115 ·
    Solar/PV 30 (~[amount] average value) · New Construction 9 permits but ~[amount] value.
- Access: none required. No key, no signup, no rate limit documented.

### Tier 2 — Public search portals (real data, no API — access method TBD per town)

These towns run portals where a human can search issued permits by address, but
none publishes an API or bulk export. Wiring any of them means either (a) testing
whether the portal's public search can be queried programmatically without
violating its terms, in a live browser session, or (b) a manual/assisted pull.
**Do not assume scraping is allowed — verify per portal before building.**

| Town | Platform | Notes |
|---|---|---|
| **Naugatuck** (home base) | OpenGov ViewPoint Cloud — https://naugatuckct.viewpointcloud.com/ | All permit types run through it. Public record search exists in ViewPoint portals; whether Naugatuck's exposes issued-permit search without an account is unverified. |
| **Stamford** | ViewPoint Cloud (post-Oct 2013) + legacy Municipal Search | Largest Fairfield County volume; high job values. |
| **Danbury** | OpenGov — danburyct.portal.opengov.com | Portal includes permit record search. |
| **East Hartford, Avon, Torrington, Glastonbury** | ViewPoint Cloud (e.g. https://easthartfordct.viewpointcloud.com/) | Same platform as Naugatuck — if one ViewPoint access method works, it likely ports to all of them. This is the leverage point for Tier 2. |
| **New Haven** | City Squared (applications via Municity) — citysquared.com | "View Permit Information Online" is public-facing; older records still being scanned. |
| **Watertown, Greenwich** | City Squared | Greenwich's portal refused automated requests in a Dec 2026 third-party check — expect bot protection on this platform. |
| **Bridgeport** | Tyler EnerGov ("Park City Portal") via bridgeportct.gov | EnerGov self-service usually offers public record search; verify. |
| **Wolcott** | iWorQ | Small platform; verify public search exists. |

### Tier 3 — No online permit data

- **Waterbury** (the biggest Naugatuck Valley city, ~116K people): **no online
  permit portal at all** — applications are paper/fax to the Department of
  Inspections (https://www.waterburyct.org/services/department-of-inspections).
  The only digital trace is per-parcel permit rows inside the city's GIS property
  search (nightly refresh, one address at a time) — not a feed. Options are a
  FOIA request (CT FOIA requires a response within 4 business days; copies ≤
  [amount]/page) or an aggregator. Excluded from v1.
- **Norwalk** and most smaller towns: appointment/email intake or portals with
  no confirmed public search. Revisit only if a specific town's volume justifies it.

### Tier 4 — Paid aggregators (the shortcut for Tier 2/3 towns)

| Vendor | Published pricing (checked 2026-12-27) | Fit |
|---|---|---|
| **Shovels.ai** | Free [amount](500 credits/mo, 1 yr history) · Basic **[amount]** (25K credits) · Pro [amount]. 1 credit = 1 record. Claims 3,600+ jurisdictions, all 50 states; REST API on every plan. https://www.shovels.ai/pricing | The only realistic way to cover Naugatuck Valley towns (incl. Waterbury) without portal work. **But [amount] only pencils with paying subscribers already in hand** — at [amount] that's 7 subscribers just to cover data. Free tier is enough to *verify CT coverage* before any commitment (signup is Emmanuel's call — none was made). |
| **BuildZoom** | No published self-serve data pricing (quote/licensing) | Provably holds deep CT permit data (its contractor profiles show Waterbury, Prospect, West Hartford permits with values) — but it sells a marketplace, not a digest feed. Not a v1 source. |
| **Dodge Construction Network** | Quote-only, no public prices | Commercial project leads, not residential trade permits. Wrong product. |
| **MuniMCP** | Free preview (10 calls/day, 3 rows) · Daily Alerts Pro [amount] | A thin reseller sitting on top of the *same free Hartford feed* above. Proof the Hartford digest product has demand — and proof we don't need it: pulling the feed direct is free and richer. |

---

## 3. Recommended build sequence

**Phase 1 — Hartford feed (days, same as one AZ city)**
1. Add a `pull_hartford()` adapter to the existing puller pattern (new file
   `~/workspace/permit-central-ct/pull_permits_ct.py`, cloning the AZ ArcGIS
   adapter — including the known ArcGIS quirk: date filters need
   `DATE 'YYYY-MM-DD'` literals).
2. Field map: `PROPERTY_ADDRESS→address`, `PROPERTY_ZIP→zip`,
   `DateIssued→issue_date`, `B1_APP_TYPE_ALIAS→permit_type`,
   `DESCRIPTION→work_description`, `Total_Construction_Cost→estimated_value`,
   `RECORD_ID→permit_number`, city = "Hartford", source = "hartford_arcgis_accela".
   `applicant`/`contractor` = null (feed doesn't publish them).
3. Test pull, 30 days → expect ~275 records/month run-rate.
4. Build a Hartford sample digest with `make_digest.py` (unchanged engine).

**Phase 2 — Naugatuck Valley (the home-turf play)**
5. In a live browser session, test ViewPoint Cloud public search on Naugatuck:
   can issued permits be listed/searched without an account, and on what terms?
   If yes, wire Naugatuck + the other ViewPoint towns (Stamford, Danbury,
   East Hartford…) with one adapter pattern.
6. In parallel, use Shovels' free tier (with Emmanuel's go) to check their actual
   record depth for Naugatuck, Waterbury, Watertown, Wolcott, Prospect, Cheshire.
   If Phase 2 portal access fails and Shovels coverage is real, the buy decision
   goes to Emmanuel with subscriber math attached (see Blockers).

**Phase 3 — Fairfield County** (Stamford first — highest values in the state)
once a ViewPoint method exists.

## 4. What the CT digest contains

Same product shape as AZ, same [amount] offer (founding-market price held; any CT
price test is Emmanuel's decision):

- **Clusters, not single towns** (CT towns are small): "Hartford Metro" at launch;
  "Naugatuck Valley" (Naugatuck, Watertown, Wolcott, Prospect, Beacon Falls,
  Seymour, Waterbury if sourced) and "Fairfield County" as sources come online.
- Per lead: address, town, ZIP, permit type, plain-English work description,
  estimated job value, issue date, permit number — filtered to the subscriber's
  trade and cluster, delivered as the 7 AM email digest via the existing Resend
  pipeline.
- **CT trade vocabulary additions** to `tag_trades()`: `generator` (standby
  generators are a major CT category), `septic`, `oil tank`, `boiler`, `siding`,
  `windows`, `deck`, `chimney`, `heat pump` (already present). Hartford's own
  type names (Electrical / Mechanical / Plumbing / Solar-PV / Alteration) map
  directly onto the existing trades.
- **The AZ fence derivation rule does NOT transfer** (it rests on AZ pool-barrier
  law + block-wall construction). CT replacement derivation: new-construction and
  addition permits also tag `concrete/foundation`, `excavation`, and `septic`
  where the description mentions it — CT suburbs run heavily on septic systems.

**Best CT trades by lead value (grounded in the Hartford feed + CT housing stock):**
1. **Remodel/GC (alterations)** — the volume leader: 318 alteration permits in
   one quarter in Hartford alone, [amount] combined value.
2. **Electrical** — highest count (197/quarter): panel upgrades, generators, EV.
3. **HVAC** — heat-pump conversions (state rebate-driven) + boiler/furnace swaps
   in CT's old housing stock; 120 mechanical permits/quarter in Hartford.
4. **Plumbing** — 115/quarter, steady.
5. **Solar** — low count, high ticket (~[amount] avg) and CT's electricity rates keep
   demand durable; solar + roofing + electrical bundle naturally.
6. **Roofing** — mostly hides inside alteration descriptions in CT data (no
   standalone roofing type in Hartford's feed); the description keyword rules
   from AZ already catch it.

## 5. Reuse vs. new (against the AZ pipeline)

**Reused as-is:**
- Normalized schema (identical field set — Hartford maps cleanly).
- `tag_trades()` engine + AZ keyword rules (plus CT additions above).
- `make_digest.py` digest builder; Resend transport + DNS pattern
  (`build/automation/resend_transport.py`, `send_outbox.py`).
- Nightly-render + morning-send cron pattern; Stripe per-metro product structure;
  prospect-list + free-sample outreach method (`build/outreach/`).

**New:**
- Hartford adapter (one function; the only genuinely new code in Phase 1).
- CT trade vocabulary + derivation rules (above).
- Town-cluster geography model (AZ digests are per-city; CT digests are per-cluster).
- A ViewPoint Cloud access method (Phase 2 — the one real unknown).
- Brand decision: AZ is "Permit Central Arizona." CT needs its own name
  ("Permit Central Connecticut") or a move to a parent brand — **Emmanuel's call**,
  needed before any Facebook ad runs.
- CT contractor prospect list (build with the existing method once Phase 1
  sample digest exists).

## 6. Open blockers

1. **Only one free feed in the state.** Hartford alone (~275/mo) supports a
   Hartford-metro product, but the Naugatuck Valley — where Emmanuel actually
   lives and can sell in person — has no API source. Phase 2 hinges on the
   ViewPoint Cloud test.
2. **ViewPoint Cloud / City Squared programmatic access is unverified.** These
   are resident-facing JS portals; at least one City Squared portal (Greenwich)
   already refuses automated requests. Any pull method must respect each
   portal's terms — if the answer is "account + manual export only," the Valley
   plan becomes a Shovels purchase decision instead of a build.
3. **No contractor names in the Hartford feed** (same as Phoenix AZ). Acceptable
   for the digest; it does mean no "who's already working your street" feature.
4. **Waterbury has no online permit data at all** — FOIA or aggregator only.
5. **Shovels math:** [amount] needs ~7 CT subscribers at [amount]to break even on
   data alone. Do not buy ahead of subscribers.
6. **Brand + price decisions** (above) gate the Facebook launch.

## 7. Facebook advertising

**Offer:** the AZ playbook, unchanged — a **free sample digest** ("Every permit
issued in [cluster] this week, filtered to your trade") as the lead magnet,
converting to the **[amount]** daily 7 AM digest. Contractors don't buy data
blind; the free week of real permits is the pitch.

**Audience (Ads Manager, B2B lead generation):**
- Geography: 25–40 mile radius around Naugatuck (covers the Valley + Waterbury +
  New Haven edge) for the Valley launch; Hartford metro as the Phase 1 cluster
  actually being advertised first, since that's the data that exists.
- Targeting: business owners in roofing, HVAC, solar, electrical, plumbing, and
  remodeling — job titles (owner, contractor), employer/category targeting for
  local trade businesses, and interest stacks (Angi, HomeAdvisor, BuildZoom,
  trade suppliers). Layer: men 30–65+ skew is typical for trade owners, but let
  the test data decide — don't over-narrow a cold audience in a small geo.
- Format: lead ads or a simple landing page with the sample-digest signup;
  every lead gets the real current digest for their trade within a day
  (fulfilled by the existing pipeline).

**What Emmanuel must decide (nothing here is assumed):**
1. **Ad budget.** A realistic test is **[amount]–20/day for 14 days ([amount]–[amount])**
   against the Hartford cluster. No spend happens without his explicit number.
2. **Brand name for CT** (Blocker 6) — the ad account, page, and creative all
   carry it.
3. **Creative approval.** Per Emmanuel's standing rule, **ad creative direction
   belongs to ChatGPT** — Muse supplies the offer, the audience, and the real
   permit facts; ChatGPT produces the creative; Emmanuel approves the final
   creative before anything runs. No creative was made for this plan.

**Sequencing:** ads start only after the Phase 1 Hartford sample digest exists —
advertising a digest we can't yet fulfill burns the exact contractors we need
as first subscribers.
