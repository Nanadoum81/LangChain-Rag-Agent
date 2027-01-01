# Lead Central — Vertical Scope: SOLAR INTERCONNECTION QUEUES

**Built:** 2026-12-29 · **Vertical:** Publicly published utility / ISO / state interconnection application queues — distributed-generation (DG) application queues, net-metering queues, and transmission interconnection queues — turned into market intelligence for solar installers and EPCs.
**Method (same standard as `EASTERN-SEABOARD-FEED-MAP.md`):** Every queue marked **VERIFIED** had its actual public page or document returned live on 2026-12-29 via `browser.search` page/document extraction (the CAISO Public Queue Report extract is stamped "Report Run Date: 12/29/2026"; the ERCOT, NY DPS, PJM, NYISO, ISO-NE and Berkeley Lab pages were all fetched in today's searches). The `browser.open` text-fetch endpoint failed with a local tool error on 2026-12-29 (worker error, not a source failure), so volumes that come from a named third-party parse of the publisher's own file — rather than from the publisher's page itself — are labeled **(secondary parse)** wherever they appear. Anything not opened today is tagged **UNVERIFIED**. No signups, no API keys, no outreach, nothing posted.

**Where this sits in Lead Central today (verified production facts):** Lead Central already runs 8 Arizona feeds + Hartford CT nightly. Dec 29, 2026 run: 2,657 permits, 13 subscribers, 13/13 digests sent, 0 errors, 42 leads. Solar already appears *inside* the permit system — solar permits are tagged, and Hartford solar averaged ~[amount]/project. **This vertical is not a replacement for that. It is the queue-intelligence layer on top of it:** permits show work already pulled; queues show work *proposed*, where it is stalling, and who is proposing it — months earlier.

**Pricing context:** Lead Feed [amount] · Lead System [amount]yr one · Revenue System [amount]yr one.

---

## 0. The honest nuance — this is NOT a homeowner-lead vertical

Interconnection queues name **developers** — project companies, EPCs, and installers acting as applicants — **not homeowners**. A queue row is a proposed power plant (or a DG project ≥ the utility's publication threshold), not a household that wants rooftop solar. Anyone selling queue data as "homeowner leads" is misrepresenting it.

The actual lead logic, stated plainly:

| Signal in the queue | What a buyer does with it |
|---|---|
| New applications clustering in a county / feeder / substation area | **Territory heat map** — aim sales crews, land scouts, and O&M offers where applications are flowing *before* permits are pulled |
| Projects whose status stops moving (no study progress, COD dates slipping year after year, IA never executed) | **Stalled-project acquisition / rescue targets** — developers buy, partner on, or take over stuck projects; EPCs offer to un-stick them |
| A competitor's projects entering, advancing, or withdrawing | **Competitive intelligence** — who is winning territory, who is quietly exiting it |
| Withdrawals spiking in a utility territory | Early warning that a market is seizing up (upgrade costs, group-study blocks) — reallocate before the permit data shows it |
| Utility-scale pipeline by county/technology | Market sizing for manufacturers, land, capital, and M&A — the Berkeley Lab use case |

**Residential angle (real, but narrower):** a small number of sources publish *residential-scale* interconnection activity in aggregate — see §1.3. None of them publish homeowner names. The residential value is ZIP-level demand heat (where rooftop applications are flowing), which pairs with the existing permit feed; it is not a contact list.

---

## 1. Verified queues

### 1.1 The table

| # | Queue (publisher) | Format / endpoint | Volume (as read 2026-12-29) | Cadence | Key fields published | Developer names? | Access | License / terms | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **NY DPS — SIR Inventory** (NY Dept. of Public Service; data submitted by Con Edison, National Grid, Central Hudson, Orange & Rockland, NYSEG/RG&E, PSEG LI) | Per-utility spreadsheet downloads from the DPS Distributed Generation page (`dps.ny.gov` → "SIR Inventory Information"; Con Edison and PSEG LI split into Part 1 / Part 2 files) | Project count **not counted today — UNVERIFIED**. Dated cross-check: a NYSERDA draft map counted **1,676 incomplete SIR requests ≥1 MW AC / 7,176 MW** (requests 2000–Jan 2024) — that is the ≥1 MW slice only, not the whole inventory | **Monthly** — each utility submits queue data to DPS monthly; DPS publishes the nonconfidential portions | Project name, location, nameplate capacity, fuel type (PSC's own description); per NYSEIA's filing describing the same inventory: queue status, feeder/substation, cost responsibility, whether interconnection payment was made, under construction / complete | **Partial** — project names published; DPS publishes only the *nonconfidential* portions, and NY's IEDR mirror withholds projects until they pass the SIR "Application Approved" milestone | Public download, no account, no key | No explicit reuse license found on the page — **UNVERIFIED terms** | **VERIFIED** (page + file list + monthly process opened today) |
| 2 | **NYISO — Interconnection Queue** (New York ISO) | Single XLSX workbook: `https://www.nyiso.com/documents/20142/1407078/NYISO-Interconnection-Queue.xlsx` (sheets: Interconnection Queue, Withdrawn, In Service, plus cluster sheets) | **2,245 queue records** in a third-party republication dated 22 Nov 2026 (secondary parse — Rare Context); live workbook itself not row-counted today | **Monthly** (per the same republication's source note) | Queue ID, project name, county/state, POI (interconnection location), transmission owner, generation type/fuel, capacity MW + summer capacity, queue date, study availability + per-study statuses, SGIA tender date, proposed in-service / initial-sync dates, withdrawn date, last-updated date, zone | **YES** — workbook carries an interconnecting-entity/developer field (shown as "Interconnecting Entity" in the open-source GridStatus schema built on this file) | Public download, no account, no key | Queue data described as "Free reuse" by the republishing source (facts, not PJM-style terms) — treat publisher terms as **not explicitly stated** | **VERIFIED** (file URL + schema + live download path confirmed today via GridStatus docs and National Grid's NYISO link) |
| 3 | **ISO-NE — Interconnection Request Queue / IRTT** (ISO New England) | Public web queue (IRTT reports portal, `irtt.iso-ne.com/reports/external`) with online view, printable PDF, and Excel (.xlsx) export — per ISO-NE's own Ask ISO guide. ⚠️ Post-Order-2023 cluster requests (first window Oct 5 – Nov 19, 2026) are listed in a **separate** "Public Queue (for the first Cluster Study and later)" listing, not in IRTT | **1,798 projects total: 102 active, 359 operational, 1,337 withdrawn** (secondary parse — interconnection.fyi's ISO-NE page, crawled today) | Updated as requests move; no fixed public cadence stated — **cadence UNVERIFIED** | Queue position, cluster, type, request date, project name, fuel, net / summer / winter MW, county, state, point of interconnection, proposed dates, status (active / withdrawn / commercial) | **Partial** — project names published; developer entity is not a headline column in the public view (per the field list above) | Public, no login for the public queue (study *documents* behind CEII) | ISO-NE Terms and Conditions; a data auditor notes the terms "do not allow republishing, or do not say that they do" — **republishing rights unclear, flag for counsel before resale** | **VERIFIED** (Ask ISO guide + IRTT portal + process guide opened today) |
| 4 | **PJM — New Services Queue: Cycle + Serial Service Request Status** (PJM Interconnection) | Web application at `pjm.com/planning` → Service Requests → Cycle Service Request Status (post-July 2023 cluster projects: TC1, TC2, Cycle 1+) and Serial Service Request Status (legacy/expedited); **Full Export and Filtered Export** on the page; historically XLS/XML files | Publisher's own numbers: **Cycle 1 = 715 projects / 201.5 GW** accepted for study (PJM news release, Aug 3, 2026; from 811 proposals); **TC2 = 270 projects** in study (PJM cycle update, Mar 30, 2026). Combined current file: **1,224 positions / 372.2 GW** (secondary parse — DC Hub, file loaded 2026-12-29) | Continuous web publication; cycle milestones on PJM's published schedule (TC2 close-out early 2027; Cycle 1 studies from Sept 2026) | PJM's own 43-column structure: queue/cycle ID, project name, state + POI county, point of interconnection, transmission owner, fuel, project type, requested MW (MFO / summer / winter), single as-reported status + per-stage study statuses, study-document URLs, lifecycle dates | **Partial** — project names published; interconnection customer is visible on project detail records, not a clean export column | Public pages + exports, no account for the public queue views | PJM website terms; no explicit data-reuse license found — **UNVERIFIED terms** | **VERIFIED** (Cycle Service Request Status page + PJM releases opened today) |
| 5 | **CAISO — Public Queue Report** (California ISO) | Single public PDF: `https://www.caiso.com/documents/publicqueuereport.pdf` — "The California ISO Controlled Grid Generation Queue," all statuses | Report run **12/29/2026** (today — stamped in the document itself). Active slice: **260 active requests / 72.9 GW** as of 28 Dec 2026 (secondary parse — Watt Street, from this same CAISO file; mix: 149 hybrid, 84 battery, 10 wind, 6 solar-only, 2 gas) | Report regenerated on CAISO's schedule; the file itself is the current snapshot (no API) | Project name, queue position, request date, application status, study process/cluster, technology, net MW to grid (multiple MW bases), deliverability status, county, state, utility / transmission region, point of interconnection, proposed + current online dates, Phase II / supplemental study status, interconnection agreement status | **NO developer column in the public report** — project names only (many project names are developer SPVs, which is a partial tell, not a field) | Public PDF download, no account, no key | CAISO website terms; report itself warns contents "are subject to change without notice" | **VERIFIED** (the actual PDF was extracted in today's search — fields and run date read directly from it) |
| 6 | **ERCOT — Generator Interconnection Status (GIS) Report** (ERCOT, via its Resource Adequacy page) | Monthly Excel workbook (XLSX) posted on `ercot.com/gridinfo/resource` → "Monthly Generator Interconnection Status Report"; sheets include Large Gen and Small Gen project detail + (from Mar 2026) a Transmission Interconnection Costs Report | **Nov 2026 report: 1,855 requests / 465.8 GW under study** (ERCOT's own summary figure, as of Nov 30, 2026). Large Gen sheet alone: **1,747 project rows / 449.7 GW**, of which 1,639 active + 108 synchronization-approved (secondary parse — ercotqueue.com). Technology mix (active, secondary parse): battery 825 req / 152.3 GW, solar 554 / 140.3 GW, gas 140 / 88.2 GW, wind 120 / 44.2 GW | **Monthly** (reports back to Dec 2018) | INR (interconnection request) number, project name, fuel, capacity, county, zone, point of interconnection, study + agreement milestones, projected commercial operation date | **Not consistently published in the public workbook — UNVERIFIED.** The public sheets key on INR + project name + county; resellers add developer resolution on top | Public download, no account, no key | No explicit reuse license found on the report page — **UNVERIFIED terms** | **VERIFIED** (ERCOT Resource Adequacy page opened today; workbook structure + Nov 2026 figures confirmed across three independent parses of ERCOT's file) |

### 1.2 The benchmark that already aggregates the transmission queues — Berkeley Lab "Queued Up"

Not a feed; the yardstick every buyer will compare us against, so it gets its own row in the analysis:

| Source | Format | Volume | Cadence | License |
|---|---|---|---|---|
| **Lawrence Berkeley National Laboratory — "Queued Up: 2026 Edition"** (data through end of 2025; published May 2026; with GridTracker) | PDF slide deck + full project-level **Excel data file** (project dataset + codebook + 36 summary tabs) at `emp.lbl.gov/queues` | **~8,200 projects actively seeking interconnection at end of 2025; 2,061 GW total** (1,312 GW generation + 749 GW storage), compiled from **>50 transmission operators** (7 ISO/RTOs + 50 non-ISO balancing areas, ~98% of installed US capacity) | **Annual** | **CC BY 4.0** — explicitly stated on the publication page |

Critical scope limit, in Berkeley Lab's own description: Queued Up covers requests seeking to connect to the **transmission** grid only — it **does not include distribution-connected or behind-the-meter projects**. That exclusion is exactly where the DG queues (row 1, and utility DG lists generally) live. See §3(c).

### 1.3 The residential / DG-granularity angle — what actually exists

- **NY SIR Inventory (row 1) is the closest thing to a true DG queue product in the country:** it covers systems **≤5 MW** on *distribution* systems — community solar, commercial rooftop, small ground-mount — with feeder/substation location, status, and cost responsibility, updated monthly. This is installer/EPC territory intelligence, not utility-scale noise. NY's IEDR (Integrated Energy Data Resource) republishes the same SIR data monthly as "Installed and Planned DERs," but only for projects past the Application Approved milestone — early-stage applications are withheld for sensitivity.
- **California DG Stats — UNVERIFIED (not opened directly today).** A secondary source (a Dec 2026 ZIP-level analysis built on it) describes California DG Stats as publishing *interconnected* DG applications for PG&E, SCE, and SDG&E territory **with ZIP code** and battery flags — e.g., SCE-territory residential approvals counted by ZIP and month. If confirmed on a direct pass, this is the one real **residential demand-heat** source in the queue world: ZIP × month × technology counts. It is completions-side (interconnected), not pending applications, and it carries no names.
- **Hosting-capacity maps are the feeder-level companion, not a queue:** Eversource CT publishes an enhanced, parcel-based hosting-capacity map aimed at DG contractors; FirstEnergy publishes hosting-capacity maps for JCP&L (NJ), its Ohio companies, and Potomac Edison (MD) whose feeder records include an explicit **"In-Queue Generation (MW)"** field, refreshed quarterly. These tell an installer *where the grid still has room and how much is already queued ahead of them* — by feeder, not by named project.
- **What does NOT exist:** no utility found publishes a public, named, residential rooftop application queue. Residential applications live inside login-walled portals (e.g., Eversource/UI CT applications run through PowerClerk, login required). Any vendor claiming a public residential interconnection *lead list* is selling permit data or modeled data under a queue label.

### 1.4 Also checked — useful, but not queue products

- **Massachusetts:** the DPU's interconnection pages are dockets, tariffs, and working-group material — **no public project-level DG queue list** from Eversource/National Grid was found in today's pass (National Grid stated in a Dec 2023 ESMP session, per DPU minutes, "over 2 GW of DG currently in queue" in MA — an aggregate quote, not a list). MA's Capital Investment Project (CIP) dockets *are* public and quantify queued-DG relief by area (9 approved CIPs enabling 1,400+ MW of DG; 5 more filed; 1,707 MW total, per the Commonwealth's Oct 20, 2026 update as summarized by a MA installer source) — useful territory context, not a queue feed. **MA DG queue list: UNVERIFIED / not found.**
- **Connecticut:** Eversource and United Illuminating run interconnection applications through PowerClerk (login-walled); no public project-level CT DG queue was found. CT's queue signal today comes through ISO-NE (transmission) and the permit feed Lead Central already runs. **CT DG queue: UNVERIFIED / not found.**

---

## 2. Buyer concentration — where the solar installers and EPCs are

**Source:** U.S. Census Bureau, **County Business Patterns 2023** (latest vintage), **2017 NAICS**, employer establishments (`EST`, all legal forms, `lfo = '-'`). Files downloaded and computed 2026-12-29: state file https://www2.census.gov/programs-surveys/cbp/datasets/2023/cbp23st.zip · metro file https://www2.census.gov/programs-surveys/cbp/datasets/2023/cbp23msa.zip · CBSA names from Census's July 2023 delineation file (List 1, 2023). **Method:** filtered both files to the three NAICS codes below, summed `EST`. **CBP counts employer establishments only — nonemployer/solo operators are excluded, so every figure here is a floor**, and a ranking signal, not total market size. (Cross-check: this run reproduces the feed map's published 238210/238160 figures exactly — e.g., FL 238210 = 6,492, NY metro 238210 = 5,781 / 238160 = 626.)

**The codes, and the trap in them:**
- **221114 — Solar Electric Power Generation: only 764 establishments in the entire U.S.** This code captures generation-asset owners, not the companies that *sell and install* solar. A buyer list built on 221114 alone would miss the market.
- **238210 — Electrical Contractors and Other Wiring Installation Contractors: 83,342 establishments.** This is where most solar installers and EPCs actually sit.
- **238160 — Roofing Contractors: 25,519 establishments.** The solar-adjacent roofing channel (roof+solar bundles, re-roof before array).
- **Combined buyer pool (3 codes): 109,625 employer establishments nationally.**

### Top states (combined 221114 + 238210 + 238160, EST)

| Rank | State | 221114 Solar gen | 238210 Electrical | 238160 Roofing | Combined |
|---|---|---|---|---|---|
| 1 | CA | 203 | 10,162 | 2,926 | **13,291** |
| 2 | FL | 84 | 6,492 | 2,215 | **8,791** |
| 3 | TX | 52 | 6,124 | 2,442 | **8,618** |
| 4 | NY | 38 | 5,232 | 838 | **6,108** |
| 5 | NC | 29 | 3,089 | 816 | **3,934** |
| 6 | IL | 24 | 2,689 | 1,026 | **3,739** |
| 7 | PA | 3 | 2,750 | 876 | **3,629** |
| 8 | GA | 23 | 2,491 | 806 | **3,320** |
| 9 | CO | 32 | 2,231 | 920 | **3,183** |
| 10 | WA | 4 | 2,142 | 990 | **3,136** |
| 11 | MA | 19 | 2,640 | 433 | **3,092** |
| 12 | NJ | 26 | 2,641 | 374 | **3,041** |
| 13 | OH | 10 | 1,978 | 908 | **2,896** |
| 14 | AZ | 25 | 1,718 | 542 | **2,285** |
| — | CT | 9 | 1,204 | 176 | **1,389** |

Eastern Seaboard (the 18 jurisdictions in the feed map), same 3 codes: **42,009 establishments** — FL 8,791 · NY 6,108 · NC 3,934 · PA 3,629 · GA 3,320 · MA 3,092 · NJ 3,041 · VA 2,409 · MD 1,797 · CT 1,389 · SC 1,325 · ME 772 · NH 757 · RI 465 · VT 408 · WV 379 · DE 359 · DC 34. (Different code set from the feed map's §2, which used 238220 plumbing/HVAC instead of 221114 — do not mix the two totals.)

### Top metros (CBSA, combined 3 codes, EST)

| Rank | Metro | Combined | | Rank | Metro | Combined |
|---|---|---|---|---|---|---|
| 1 | New York-Newark-Jersey City, NY-NJ | **6,452** | | 11 | Seattle-Tacoma-Bellevue, WA | 1,559 |
| 2 | Los Angeles-Long Beach-Anaheim, CA | **4,027** | | 12 | Phoenix-Mesa-Chandler, AZ | 1,555 |
| 3 | Chicago-Naperville-Elgin, IL-IN | **2,861** | | 13 | San Francisco-Oakland-Fremont, CA | 1,545 |
| 4 | Miami-Fort Lauderdale-West Palm Beach, FL | **2,646** | | 14 | Denver-Aurora-Centennial, CO | 1,520 |
| 5 | Dallas-Fort Worth-Arlington, TX | **2,552** | | 15 | Washington-Arlington-Alexandria, DC-VA-MD-WV | 1,456 |
| 6 | Boston-Cambridge-Newton, MA-NH | **2,122** | | 16 | San Diego-Chula Vista-Carlsbad, CA | 1,235 |
| 7 | Atlanta-Sandy Springs-Roswell, GA | **2,016** | | 17 | Minneapolis-St. Paul-Bloomington, MN-WI | 1,199 |
| 8 | Philadelphia-Camden-Wilmington, PA-NJ-DE-MD | **1,931** | | 18 | Tampa-St. Petersburg-Clearwater, FL | 1,154 |
| 9 | Houston-Pasadena-The Woodlands, TX | **1,808** | | 19 | Orlando-Kissimmee-Sanford, FL | 1,032 |
| 10 | Riverside-San Bernardino-Ontario, CA | **1,608** | | 20 | Charlotte-Concord-Gastonia, NC-SC | 1,007 |

**Read of the cross:** the queue supply and the buyer pool line up unusually well on the Eastern Seaboard — NY is the #4 state and #1 metro *and* has the country's best DG queue (SIR) plus NYISO; FL is the #2 state with three top-20 metros; CA (#1 state) and TX (#3) are covered by CAISO and ERCOT respectively. The installer buyer is an electrical contractor first (238210 is 76% of the combined pool) — sell this vertical as an add-on to the contractor base Lead Central already serves, priced against the Lead Feed / Lead System tiers, not as a standalone exotic product.

---

## 3. Differentiation — "I can just get this online. What makes your company different?"

### (a) The DIY reality, honestly

Everything in §1 is public. That part of the objection is true. What DIY actually looks like for an EPC's analyst:

- **Scattered, one format per publisher.** CAISO is a single PDF. ERCOT is a monthly Excel workbook. NYISO is a different Excel workbook with different columns. NY SIR is *eight separate per-utility spreadsheet downloads*. PJM is a web app with exports. ISO-NE is a web portal — and since the 2026 cluster window, ISO-NE's queue is **split across two listings** (IRTT for legacy, a separate public queue for cluster projects), so even one ISO no longer fits in one pull.
- **Inconsistent columns, inconsistent status vocabularies.** Every publisher names statuses, study stages, and capacity bases differently (CAISO alone reports three MW bases per project). There is no shared schema; a "withdrawn" in one file is a silent disappearance in another.
- **Lag.** Berkeley Lab's national file is annual. SIR is monthly. Hosting-capacity maps refresh quarterly (and their own publishers warn the figures can be months stale). Statuses change *between* publications with no notice.
- **Duplicates and ghosts across versions.** The same project appears across queue versions, across cluster re-studies, and across neighboring ISOs (IPSAC exists precisely because ISO-NE/NYISO/PJM projects affect each other). Historical completion reality, from the two-queue PJM+CAISO file history: **77.5% of projects that ever entered withdrew; 12.9% reached service.** A raw list without version-over-version tracking is mostly a list of projects that will never exist.
- **No alerting.** Nothing emails the analyst when a project in their territory changes status, slips its COD by three years, or vanishes. The workflow is: download everything again next month, rebuild the Excel, diff it by eye.

### (b) What Lead Central adds

1. **Scheduled automated pull of every queue** — the same nightly discipline the permit pipeline already runs (Dec 29, 2026: 13/13 digests, 0 errors), applied to each publisher's format, PDF and portal extractions included.
2. **Normalization to one schema** — one row per project: queue ID, publisher, project, developer (where published), technology, capacity (one declared MW basis), county, feeder/substation/POI, status, study stage, key dates.
3. **Dedupe by project/queue ID across versions → status-change detection.** This is the core product: withdrawn, stalled (no movement across N cycles), COD-slipped, and newly-appearing projects are *flagged*, not buried. The digest line is not a list; it is: **"these 14 projects in your territory changed status this week."**
4. **Tagging** by capacity band, technology, county, feeder/POI, and developer — joinable against the permit feed (queue project → permits pulled → work started) and against the contractor CRM Lead Central already maintains.
5. **Digest + CRM delivery with change alerts**, fail-loud monitoring (a publisher changing format or a feed going stale raises an error instead of silently shipping last month's file — the failure mode that kills every DIY spreadsheet eventually).
6. **Territory exclusivity for the intelligence product** — the same territory logic as the lead feed: a subscriber's change-alert territory is theirs.

### (c) The honest weak point — say it plainly

**For utility-scale transmission queues, the free incumbent is already excellent, and paid incumbents are deep.** Berkeley Lab's *Queued Up* aggregates all 7 ISO/RTOs plus ~50 non-ISO areas nationally, project-level, cleaned, **free, CC BY 4.0** — and interconnection.fyi / GridStatus / GridTracker already republish live-ish ISO queue views for free. Wood Mackenzie / SEIA sell deep, analyst-written solar market intelligence on top. If a buyer's need is "show me the national utility-scale pipeline once a year," Lead Central has no edge and should not pretend otherwise.

**Our edge is specifically:** (1) **distributed-generation / utility-level granularity** — the ≤5 MW SIR-class queues and utility DG lists that Queued Up explicitly excludes (transmission only, no distribution, no behind-the-meter); (2) **status-change alerting** — version-over-version diffing delivered as alerts, which neither the annual Lab file nor the raw publisher files do; (3) **CRM delivery joined to the permit feed** — queue signal and permit signal in one digest to the same contractor base. Where a queue is transmission-only and well-served by free tools, this vertical is a feature of the system, not the headline.

---

## 4. Honest gaps and dead ends

- **PDF-only nightmare (real):** CAISO's entire public queue is one PDF. It is parseable, but every format wobble is a parser incident; there is no CAISO public API for the queue.
- **Split-brain queue (real):** ISO-NE post-Order-2023 — legacy projects in IRTT, cluster projects in a separate public listing, applications themselves in GridUnity GIC-T. Any single-source ISO-NE pull is incomplete by construction.
- **Anonymization / redaction:** NY SIR publishes only "nonconfidential portions," and NY's IEDR withholds projects until Application Approved — the earliest-stage DG signal is deliberately not public. CAISO publishes no developer column at all. ERCOT's public workbook does not consistently name developers. Developer identity often has to be inferred from project SPV names — inference, labeled as such, never presented as a published field.
- **No public DG queue found** for MA or CT utilities in today's pass (§1.4) — applications sit in login-walled portals (PowerClerk). The two states Lead Central knows best have the *least* public DG queue data; their coverage comes from ISO-NE + permits.
- **Queues that shrink or stall:** PJM's pre-reform serial backlog was cleared by force into transition cycles — historical serial-queue series simply end. Berkeley Lab's headline itself moved from ~10,300 active projects (end-2024) to ~8,200 (end-2025): queue volume is policy-sensitive (FERC Order 2023 cluster reforms, tax-credit deadlines — NY's Jan 2026 SIR queue-management order exists to rush tax-credit-eligible projects), and any product built on queue counts must expect step-changes, not smooth trends.
- **Terms risk:** ISO-NE's republishing rights are unclear on the face of its terms; PJM, ERCOT, CAISO, and DPS state no explicit data license. Selling *derived alerts and analysis* is a different posture from reselling raw files, but the distinction should be confirmed before this vertical is sold as a data product.
- **Residential ceiling:** no named residential queue exists anywhere found (§1.3). The residential play is ZIP-level heat from CA DG Stats (UNVERIFIED pending a direct pass) plus hosting-capacity queue-depth by feeder — aggregate only.

---

## 5. Ranked first-3 builds

1. **NY SIR Inventory adapter (all 8 per-utility files → one schema).** The only true DG queue in the country at monthly cadence with feeder-level location — it is the differentiation (§3c) in feed form, and NY is the #1 metro / #4 state buyer pool.
2. **ERCOT GIS monthly workbook adapter with version-diffing.** Cleanest structured file, monthly for 7+ years of history to backfill the diff engine, solar is 554 active requests / 140.3 GW — and it proves the status-change alert product on the easiest possible source.
3. **ISO-NE dual-source adapter (IRTT + cluster public queue, unified).** Home territory (CT/MA buyers, Lead Central's existing base), and the split-source problem is exactly the DIY pain competitors leave unsolved — solving it visibly demonstrates the normalization claim.

*Next after those:* CAISO PDF parser (biggest single-PDF risk, CA is the #1 buyer state) · PJM Cycle/Serial exports · CA DG Stats verification pass for the residential ZIP layer.

---

*Verification log, 2026-12-29: NY DPS Distributed Generation / SIR Inventory page; NYISO queue workbook URL + schema (via GridStatus documentation and National Grid's NYISO link); ISO-NE Ask ISO queue guide, Interconnection Process Guide, and IRTT portal reference; PJM Cycle Service Request Status page, Aug 3 2026 Cycle 1 release, Mar 30 2026 cycle update; CAISO Public Queue Report PDF (run date 12/29/2026, extracted today); ERCOT Resource Adequacy / GIS report page; Berkeley Lab Queued Up 2026 publication page; NYSERDA IEDR SIR-data documentation; FirstEnergy hosting-capacity pages (NJ/OH/MD); Eversource CT interconnection + hosting-capacity pages; MA DPU interconnection pages. CBP 2023 computed locally from Census files (method in §2). Items marked UNVERIFIED were not opened directly and are labeled as such in place.*
