# Lead Central — Vertical Scope: Trucking / New Motor Carriers

**Built:** 2026-12-29 · **Scope:** FMCSA new motor-carrier authorities, Licensing & Insurance (now Motus) public extracts, authority revocations/reinstatements, and insurance filings (BMC-91/91X BIPD, BMC-34 cargo, BMC-84/85 bond/trust) as lead signals.
**Buyers:** commercial truck insurance agents (primary), factoring companies, dispatch services, compliance/DOT services.
**Method:** Every feed marked VERIFIED had its actual official page or dataset-catalog entry surfaced live on 2026-12-29 via `browser.search` extracts of the official FMCSA / data.gov / data.transportation.gov pages (the `browser.open` tool itself failed with a tool-level error on this run, so verification is at page-extract level, not full-page open — stated here so the limit is on the record). Anything not surfaced from an official page is tagged UNVERIFIED, including dataset IDs that appear only in third-party developer guides. No signups, no API keys, no outreach, nothing posted.
**Baseline already live (production facts, provided verified):** Lead Central runs 8 Arizona feeds + Hartford CT nightly. Dec 29, 2026 run: 2,657 permits, 13 subscribers, 13/13 digests sent, 0 errors, 42 leads. Pricing: Lead Feed [amount] · Lead System [amount]/yr one · Revenue System [amount]/yr one.

> **The headline change since Emmanuel last ran this vertical:** FMCSA retired the legacy Licensing & Insurance (L&I) system in 2026. Registration functions in L&I, URS, and the FMCSA Portal **sunset permanently on May 14, 2026 at 8:00 PM ET**, and **Motus** — FMCSA's new USDOT Registration System — opened to all users **May 19, 2026** (FMCSA's own transition notice; Federal Register notice 2026-08334, Apr 29, 2026). The legacy L&I datasets on data.transportation.gov were **last refreshed 05/14/2026 and will no longer be updated** — they still return data, frozen in May, which makes them a silent-failure trap for any old script. The current data lives in a new family of **Motus datasets published 2026-06-03 on data.transportation.gov**, refreshed daily. Emmanuel's 2026-11-03 engine already runs on the Motus IDs (`yu5v-wbh6`, `c5y8-a4uz`, `az4n-8mr2`) — see §4 — so the prior build survived the migration; anything built on the legacy IDs (`9mw4-x3tu`, `qh9u-swkp`, `sa6p-acbp`, `6eyk-hxee`) did not.

---

## 1. The signal, and why it is the sharpest trigger in any Lead Central vertical

A for-hire interstate carrier cannot legally operate until two things are on file with FMCSA: (1) proof of insurance, filed **by the insurer** (not the carrier) as an electronic financial-responsibility filing, and (2) a BOC-3 process-agent designation. FMCSA's own AskFMCSA guidance states an operating-authority application is **dismissed if the applicant fails to provide evidence of financial responsibility (proof of insurance) and a BOC-3 approximately 90 days from the date of filing**. The authority sits **Pending** until the filing lands. That is a legally forced purchase, on a clock, by a brand-new business that has no incumbent agent yet — no other Lead Central feed (permits, licenses, formations) has a buyer trigger this hard.

The filings themselves (FMCSA Insurance Filing Requirements page, fmcsa.dot.gov, verified 2026-12-29):

| Form | What it proves | Who needs it | Filed by |
|---|---|---|---|
| **BMC-91 / BMC-91X** | Bodily injury & property damage (BIPD) liability — 91X when the limit is built from multiple insurers/layers | For-hire motor carriers (49 CFR 387.303 tables by entity/vehicle/cargo) | Insurer, electronically |
| **BMC-34** (and BMC-83) | Cargo liability | Household-goods carriers / freight forwarders of household goods | Insurer |
| **BMC-84** | [amount]surety bond | Brokers and freight forwarders of property/HHG (49 CFR 387.307) | Surety company |
| **BMC-85** | [amount]trust fund agreement | Brokers and freight forwarders (alternative to BMC-84) | Financial institution |
| **BMC-35** | 35-day notice of cancellation of BIPD/cargo filings | — (the cancellation signal; broker bonds BMC-84/85 carry a 30-day notice — secondary source, see §6) | Insurer/surety |

Secondary-source note: the commonly cited BIPD floor for general freight ≥10,001 lbs GVWR is [amount]under 49 CFR 387.9/387.303 (summarized by multiple 2026 filing guides read today; FMCSA's own page tabulates the requirements by entity type — the dollar figure itself is tagged **secondary, not read off FMCSA's page in this pass**).

**Four sellable moments fall out of this one data family:**

1. **Pending + no filing** — new carrier, no BIPD on record. Buyer: truck insurance agent. (This is Emmanuel's existing product, §4.)
2. **Newly filed / newly granted** — carrier just got insured and activated *somewhere*; still a new business with no factoring, no dispatch, no compliance stack. Buyers: factoring, dispatch, DOT compliance.
3. **Cancellation / revocation pending** — InsHist shows a BMC-35 cancellation or RevokeSuspend shows a pending involuntary revocation for non-payment/no filing: a carrier about to lose authority who must re-file to survive. Buyer: insurance agent (rescue sale), compliance services.
4. **Reinstatement** — authority reinstated after revocation: the carrier just bought insurance from someone and is operating again. Buyers: factoring, dispatch (a live, funded, operating carrier).

---

## 2. Verified feeds

All data below is **free, public, no key required** for the Socrata route (data.transportation.gov serves keyless at low rate; a free app token only raises throttling — same posture as the Eastern Seaboard map). Formats: Socrata JSON/CSV/XML via SODA API + full export CSV.

### 2.1 The current (Motus) dataset family — data.transportation.gov

| Dataset | Socrata ID | What it holds | Cadence (as published) | Key fields | Status |
|---|---|---|---|---|---|
| **Motus Carrier — All With History** | `inys-ebih` | One row per operating authority (MC/MX/FF docket): authority type + status, entity census, address, insurance on file | Published 2026-06-03; catalog updated 2026-12-24 | `docket_number`, `usdot_number`, `op_auth_type`, `op_auth_status`, `legal_name`, `dba_name`, business address, **phone (no email — secondary field guide)**, `min_cov_amount`, `bipd_file`, cargo/bond-on-file flags (28 columns per the dataset page) | **VERIFIED** — catalog.data.gov entry read 2026-12-29 (FMCSA publisher, modified 2026-12-04; dataset page updated 2026-12-24) |
| **Motus AuthHist — All With History** | `yu5v-wbh6` | Every authority action: granted, revoked, reinstated, suspended, **Initial Status**, with dates | Catalog updated **2026-12-28** | `docket_number`, `usdot_number`, `op_auth_type`, `op_auth_status`, `reason`, `status_change_date` (text, YYYYMMDD) | **VERIFIED** — catalog.data.gov entry read 2026-12-29 |
| **Motus Insur — All With History** | `c5y8-a4uz` | Active/pending individual insurance policies: insurer name, policy number, form/type, coverage caps, receipt date | Catalog modified 2026-12-05 (catalog last checked 2026-12-05) | `docket_number`, `usdot_number`, `ins_form_code` (82 = BIPD; 91/91X = BIPD; 34/83 = cargo; 84 = bond; 85 = trust), `ins_type_code` (1 = BIPD, 2 = cargo, 3 = bond, 4 = trust), insurer, policy #, `max_cov_amount`, `underl_lim_amount`, `trans_date`, effective date | **VERIFIED** — catalog.data.gov entry read 2026-12-29; form-code table read on the Motus InsHist dataset page |
| **Motus InsHist — All With History** | `3uet-3z4i` | Previous policies: cancelled, replaced, name change, transferred — with cancellation effective dates | Published 2026-06-03; dataset updated 2026-12-10; catalog updated **2026-12-27** | `docket_number`, `usdot_number`, `ins_form_code`, `filing_status_reason` (cancelled/replaced/name change/transferred), policy #, `effective_date`, `cancl_effective_date`, insurer | **VERIFIED** — catalog.data.gov + DOT DataHub page read 2026-12-29 |
| **Company Census File** | `az4n-8mr2` | Every FMCSA-registered entity (active, inactive, pending): identity, business operations, equipment/driver, review data | Catalog updated **2026-12-27** | `dot_number`, `legal_name`, `dba_name`, physical + mailing address, **`phone`, `email_address`**, `power_units`, drivers, `add_date`, `status_code` (A/I/P), `carrier_operation`, `hm_ind`, safety rating, prior-revoke flag | **VERIFIED** — catalog.data.gov entry read 2026-12-29. This is the **only** Motus-family source of phone + email |
| **Motus RevokeSuspend — All With History** | `wb4f-neki` | Authorities suspended or revoked by FMCSA, with serve/effective dates | Daily (per DOT portal listings; ~70,345 rows as loaded by an independent consumer on 2026-12-27 — secondary count) | docket, USDOT, revocation/suspension type and dates | **VERIFIED as a live dataset** — listed on data.transportation.gov via the DOT catalog harvest read 2026-12-29 and corroborated by multiple independent live consumers; its individual catalog.data.gov page was not separately extracted in this pass |
| **Motus BOC3 — All With History** | `6snj-ed7q` | BOC-3 process-agent filing on record per docket | Daily (per DOT portal listings; ~255,379 rows, secondary count as above) | docket, USDOT, blanket company | **VERIFIED as a live dataset** — same basis as RevokeSuspend above |
| Motus **daily-difference** companions (Carrier, Insur, InsHist, AuthHist, RevokeSuspend, BOC3) | IDs reported by third-party guides as `nakq-58th`, `x96h-evps`, `xe5s-wca7`, `dm5j-zc6c`, `e67p-xyd5`, `mhr5-hjyc` | One day of changes per family | Daily | Same schemas as the All-With-History files | **UNVERIFIED** — IDs appear only in third-party developer guides (dev.to, newtruckingcompanies.com) read today; no official catalog page for a DIFF ID was extracted. Confirm each ID against the dataset's own portal page at build time before wiring a nightly pull to it |
| **"Motus Complete"** family | IDs reported by third-party guides as `b7hi-urve`, `6w58-hmdi`, `8smm-x75n`, `nnvr-vhtn`, `p9yb-q9bt`, `ppqi-37w4` (+ DIFFs) | Claimed (by those guides) to be a fuller set covering carriers that have had no Motus-era activity — the regular Motus files allegedly cover only carriers that have transacted since the migration | Claimed daily | — | **UNVERIFIED** — third-party only (lapseledger.com, carrierledger, both read 2026-12-29); **the ID family conflicts with the catalog-verified family above**. This is a build-time trap, not a footnote: two incompatible ID maps for "the Motus data" are in circulation. Build #1 (§7) must resolve which family FMCSA's own portal actually publishes before any new code is written |

### 2.2 Lookup surfaces (verification, not bulk)

| Surface | What it is | Bulk? | Status |
|---|---|---|---|
| **SAFER Company Snapshot** (safer.fmcsa.dot.gov) | FMCSA's own description, read today: "a concise electronic record of a company's identification, size, commodity information, and safety record, including the safety rating (if any), a roadside out-of-service inspection summary, and crash information. The Company Snapshot is **available via an ad-hoc query (one carrier at a time) free of charge**," searchable by USDOT, MC/MX, or name | **No.** One carrier at a time, by design. No official bulk SAFER API exists | **VERIFIED** — FMCSA Online Safety Data Resources page + SAFER snapshot page read 2026-12-29. Note: the snapshot does **not** show insurance policy/insurer detail |
| **Motus Public Company Search** (motus.dot.gov) | FMCSA's "Move into Motus" page (updated May 18, 2026): public users can "search for an entity's registration record in Motus" and "access Data.Transportation.Gov to download public data" — no account needed for public search; managing a registration requires Login.gov + identity verification | No — one record at a time; the bulk route is the Socrata family in §2.1 | **VERIFIED** — FMCSA page read 2026-12-29 |
| **Licensing & Insurance public site** (li-public.fmcsa.dot.gov) | The old L&I query site. Still loads; per FMCSA's transition notice, registration/filing functions **sunset permanently May 14, 2026** and historical records remain viewable | No | **VERIFIED — HISTORICAL ONLY.** Any lead logic reading current status from L&I is reading a record frozen at May 14, 2026 |
| **QCMobile API** (mobile.fmcsa.dot.gov) | FMCSA's official developer API: carrier lookup by name, USDOT number, or docket number; endpoints for basics, cargo, operation classification, docket numbers, authority. All calls return JSON | **No** — per-carrier lookup only; name queries capped at the first 50 carriers per call (per FMCSA's own API doc) | **VERIFIED** — FMCSA Developer pages read 2026-12-29. Requires a free **WebKey** (Login.gov account → My WebKeys). Per the task's no-signup rule, no key was requested in this pass; the API is a spot-verification tool for a rebuild, never the nightly bulk source |
| **FMCSA Register** | Daily registration decisions/notices, viewable by public users per "Move into Motus" | Daily publication, not a dataset | **VERIFIED** (existence, FMCSA page) — not scoped as a build source; AuthHist covers the same events in structured form |
| **SMS downloads** (ai.fmcsa.dot.gov) | Monthly census/inspection/crash files for the Safety Measurement System | Monthly bulk, safety data | **VERIFIED** (FMCSA SMS Tools page) — not a lead signal for this vertical; noted so nobody rebuilds the census pull from SMS by mistake |
| **Company Safety Profile / MCMIS dissemination** | FMCSA FAQ: since June 14, 2023 FMCSA no longer fulfills CSP requests for a fee; authorized company officials get it free via FMCSA Portal; everyone else goes through FOIA | No | **VERIFIED** (FMCSA FAQ) — dead end for lead purposes; the Socrata census carries the public subset |

### 2.3 The frozen legacy archive (history only — do not build on it)

FMCSA's own Operating Authority Data Dictionary, read 2026-12-29, states of the eight legacy datasets: *"All datasets in this document are historical data for public reference with data as of 05/14/2026 and will no longer be updated."* The family: Carrier (`6eyk-hxee`), AuthHist (`9mw4-x3tu`), ActPendInsur (`qh9u-swkp`), InsHist (legacy), Revocation (`sa6p-acbp`), BOC3 (`2emp-mxtb`), Rejected, Insur (legacy). **VERIFIED as a frozen archive.** Its one legitimate use in a rebuild: pre-May-2026 history (e.g., a carrier's older revocation/cancellation pattern) joined *under* the live Motus record — never as the source of current status.

### 2.4 Fields available for a lead record (joined view)

| Field | Source | Notes |
|---|---|---|
| Legal name, DBA | Census / Motus Carrier | Both publish it |
| Physical + mailing address, city/state/ZIP | Census / Motus Carrier | Lead territory = physical-address state (the prior build's rule) |
| **Phone** | Census (and Motus Carrier per secondary field guide) | As filed by the carrier; see limits in §6 |
| **Email** | **Census only** | Motus Carrier carries no email (secondary field guide). A third-party analysis read today estimates ~1.5M of ~4.5M census rows have no `email_address` key at all — treat email as a bonus field, never a promise (secondary figure) |
| USDOT number, MC/FF/MX docket number | All families | The join keys. Motus randomizes newly issued USDOT/docket numbers (Federal Register notice, per secondary summaries) — never infer age or sequence from the number itself |
| Authority type + status, first-filed date | AuthHist (`reason` = "Initial Status", `status_change_date`) | Authority age in days is computable from this |
| Insurance: form, insurer, policy #, coverage, effective/receipt dates | Insur | The "has insurance / has none / filed X days ago" test |
| Insurance history: cancellations + reasons + dates | InsHist | The rescue-sale signal |
| Revocation/suspension orders + dates | RevokeSuspend / AuthHist | Signal #3 |
| Fleet proxy: power units, driver count | Census (`power_units`, drivers) | Self-reported at registration; text-typed in Socrata (cast before comparing) |
| BOC-3 on file | BOC3 | Second half of the activation test (authority needs insurance **and** BOC-3) |

### 2.5 New-authority volume — what can and cannot be claimed

- **An official FMCSA-published "new carriers per month" figure: UNVERIFIED.** No FMCSA page surfaced in this pass states a monthly new-authority count. Do not quote one as FMCSA's.
- **Secondary compilation #1 (grants):** an independent tracker compiled from the legacy AuthHist + Revocation files (pulled Oct 28, 2026) counts **113,761 new for-hire motor-carrier authorities granted May 2024–Apr 2026 — 57,537 in the most recent 12 months (≈4,795/month)**, busiest month April 2025 (5,581), quietest December 2024 (3,776); involuntary revocations over the same 24 months: 147,347. Source: myfullcoverage.com Trucking Authority Tracker, read 2026-12-29. Grants trail applications by weeks.
- **Secondary compilation #2 (registrations):** new **USDOT registrations** (a wider funnel than authority grants — includes private/intrastate registrants) ran **11,593–17,495 per month across Dec 2025–Nov 2026** by census `add_date` (dotsearch.us census pass of Dec 29, 2026, read today). Registrations ≠ authorities; never mix the two series in a pitch.
- **Emmanuel's own measured sample (internal, §4):** 1,808 new property-carrier authorities at Initial Status nationwide in the 7 days Oct 27–Nov 2, 2026 — a *filings* pace, not grants, measured directly from `yu5v-wbh6`. One week is not a monthly statistic; it is proof the funnel is thousands-wide nationally every week.

---

## 3. Buyer concentration — Census County Business Patterns 2023

**Source for every figure in this section:** U.S. Census Bureau, **County Business Patterns 2023** (latest vintage, released 2025-06-26), **2017 NAICS**, employer establishments (`EST`, all legal forms of organization, `lfo = '-'`).
**Files (downloaded and computed 2026-12-29):** https://www2.census.gov/programs-surveys/cbp/datasets/2023/cbp23st.zip · https://www2.census.gov/programs-surveys/cbp/datasets/2023/cbp23msa.zip
**Method:** Python/`csv` over the unzipped `cbp23st.txt` / `cbp23msa.txt`; state totals are the sum of the 50 states + DC (the state file carries no national row; PR excluded from the totals below except where the file's own rows sum it in — state sums here cover the 51 state/DC rows returned per code). Metro names are the July 2023 CBSA delineation names for the CBSA codes in the metro file, following the Eastern Seaboard map's method. Scratch + results JSON: `~/workspace/permit-central-ct/hidden_files/cbp-trucking-scratch/`.

### 3.1 The buyers

| NAICS | Who | U.S. employer establishments (EST) | Top states | Top metros (CBSA) |
|---|---|---|---|---|
| **524210** Insurance agencies & brokerages | The primary buyer — every agency that *could* write truck; the trucking-writing subset is far smaller (see §3.3) | **133,728** | CA 13,919 · TX 12,210 · FL 10,837 · NY 6,336 · IL 5,679 · PA 4,773 · GA 4,637 · OH 4,382 | New York-Newark-Jersey City 5,995 · Los Angeles-Long Beach-Anaheim 5,786 · Miami-Fort Lauderdale-West Palm Beach 4,075 · Chicago-Naperville-Elgin 3,944 · Dallas-Fort Worth-Arlington 3,500 |
| **522298** All other nondepository credit intermediation | **Factoring proxy — caveat:** this code also holds pawn-adjacent and other nondepository lenders; it is *not* a clean factoring count. Treat as an upper-bound proxy only | **9,373** | TX 1,641 · FL 802 · GA 701 · CA 495 · NC 369 | Houston 402 · Dallas-Fort Worth 367 · Atlanta 337 · Miami 289 · New York 244 |
| **488510** Freight transportation arrangement | **Dispatch proxy — caveat:** this code is freight forwarders/brokers arranging transport; independent dispatch services land here only when they classify this way. Upper-bound proxy | **21,873** | CA 3,580 · TX 2,861 · FL 2,216 · NY 1,491 · IL 1,274 | Los Angeles 2,131 · New York 1,971 · Miami 1,430 · Chicago 1,165 · Houston 785 (note: Laredo, TX at 663 — a border-freight cluster) |
| **Buyer total (3 codes)** | | **164,974** | CA 17,994 · TX 16,712 · FL 13,855 · NY 8,060 · IL 7,209 | New York 8,210 · Los Angeles 8,132 · Miami 5,794 · Chicago 5,297 · Dallas-Fort Worth 4,457 |

Arizona (the prior build's launch state): 524210 = **2,845** · 522298 = **293** · 488510 = **360** → 3,498 buyer establishments. Connecticut (Lead Central's expansion base): 524210 = **1,229** · 522298 = **48** · 488510 = **137** → 1,414. Phoenix-Mesa-Chandler metro alone holds 2,076 insurance-agency establishments (524210).

### 3.2 The lead subjects

| NAICS | Segment | U.S. employer establishments (EST) | Top states |
|---|---|---|---|
| 484110 | General freight trucking, local | 46,302 | CA 9,580 · IL 4,635 · FL 3,073 · TX 2,837 |
| 484121 | General freight trucking, long-distance, truckload | 60,137 | CA 7,792 · IL 6,973 · TX 6,318 · FL 3,866 |
| 484122 | General freight trucking, long-distance, LTL | 10,741 | CA 1,059 · NJ 998 · TX 737 · IL 691 |
| **484110+484121+484122** | **The authority-buying core** | **117,180** | **CA 18,431 · IL 12,299 · TX 9,892 · FL 7,449 · PA 4,431 · MI 4,045 · GA 3,937 · NY 3,887** |

Top subject metros: Chicago 11,080 · Los Angeles 6,754 · New York 5,613 · Riverside-San Bernardino-Ontario 3,362 · Detroit-Warren-Dearborn 2,563 · Dallas-Fort Worth 2,552. (Metro sums cover metro areas only and so total less than the state sums: 108,924 of 117,180.)

**Read of the cross:** CA/TX/FL are simultaneously the top-3 subject states and top-3 buyer states — supply and buyers sit in the same three states, with IL as the subject-heavy outlier (Chicago is the #1 subject metro). AZ's subject pool (484110+484121+484122 = 1,449 employer establishments) is small next to its 2,845 insurance agencies — one reason the AZ-first launch produced a tight 20-lead week against 25 hand-picked agency prospects rather than a deep buyer bench.

### 3.3 The CBP caveat — say it plainly

**CBP counts employer establishments only, and in trucking that misses most of the market.** Census **Nonemployer Statistics 2023** counts **879,215 nonemployer firms in NAICS 484 (Truck Transportation)** — businesses with no paid employees, i.e., the owner-operator mass of the industry — against CBP's ~117k–170k employer-side trucking establishments (the 2023 NES-vs-CBP pairing as reported by Census-derived summaries read 2026-12-29; NES 2024 rises to 900,931 nonemployer NAICS-484 firms per the Census table NS00NONEMP). In plain terms: **roughly five of every six trucking businesses have no employees and are invisible to CBP.** Consequences:

- CBP is a **ranking signal for where buyer offices cluster**, never a count of carriers. The carrier universe comes from FMCSA's census (millions of records), not from Census.
- The *buyers* (agencies, factors, arrangers) are mostly real employer businesses, so CBP is fair for the buyer side — except that the 133,728 in NAICS 524210 counts **every** insurance agency (life, health, personal lines included). The commercial-truck-writing subset is a small fraction; Emmanuel's hand-verified AZ list found 25 credible trucking agencies in a state CBP credits with 2,845 insurance agencies. Buyer concentration ≠ buyer count for this vertical — qualification is manual, as the prior build already learned.

---

## 4. What Emmanuel already built — prior work, honestly stated

Sources: `~/workspace/trucking-leads/README.md`, `~/workspace/trucking-leads/ASSETS.md`, `~/workspace/trucking-leads/engine/README.md` + `config.json`, `~/workspace/trucking-leads/ops/OPS-PACK.md`, the three outreach send logs, `~/workspace/trucking-leads-sample/SAMPLE-SUMMARY.md` + the sample CSV, `~/workspace/goals/trucking-authority-insurance-leads/GOAL.md` + `ASSETS.md`, and `~/workspace/lead-central/INSURANCE-VERTICAL-SCOPE.md`. All read 2026-12-29.

### 4.1 What was built (2026-11-03 → 11-06)

- **Product definition:** brand-new carriers whose FMCSA authority is **Pending with no BMC-91/BIPD filing** — the §1 trigger, in its purest form. Buyers: commercial trucking insurance agents. **Price: [amount], exclusive** (Emmanuel-set; the internal market anchors recorded at the time: LeadsLockedIn [amount]–[amount] exclusive, Carrier IQ [amount]/state shared — vendor figures from the Nov 2026 internal brief, not re-verified in this pass).
- **Engine (validated):** `engine/run_nightly.py` pulls the three Socrata datasets — AuthHist `yu5v-wbh6`, Company Census `az4n-8mr2`, Insurance `c5y8-a4uz` — finds property-carrier authorities first appearing ("Initial Status") in the window, joins census by USDOT, keeps configured states (AZ only; expansion is a config line), re-checks latest authority status + BIPD filings, and emits leads = **Pending + zero BIPD filings**. Dedupes against `state/store.json`; a lead marked sold is never re-emitted (exclusivity enforced in code). Outputs: internal master CSV, masked free-sample digest, full buyer digest. **Sender: OFF in config, by design, pending Emmanuel's approval. Nightly cron: specced, never installed.**
- **The sample (the proof):** week of Oct 27–Nov 2, 2026 — **1,808 new property-carrier authorities nationwide → 27 AZ-based → 5 already had a BIPD filing, 2 withdrawn → 20 leads.** The sample CSV (`az-trucking-authority-leads-2026-10-27_to_2026-11-02.csv`) has **20 data rows** and 14 columns: `legal_name, dba_name, city, state, phone, email_address, email_in_data, usdot_number, docket_number, authority_type, authority_first_filed, power_units, current_authority_status, bipd_bmc91_on_file`. **Phone 20/20, email 20/20** — measured on that week's fresh filers, not a standing rate. Gross-if-every-lead-sold: 20 × [amount]= **[amount]for the week**. The engine reproduced the hand-built sample docket-for-docket.
- **Sales assets:** landing page built locally (visual QA passed; **standalone site never deployed** — Emmanuel chose hub-first and the product was deployed **inside the Lead Central hub** on Vercel 2026-11-04 with the locked "Green Light" logo and the [amount]Stripe checkout wired in); Stripe product + payment link created and load-verified; ops pack written (exclusivity ledger, replacement policy for the ~5.5% public-export filing-omission rate found by a July 2026 FleetFax audit — internal record, not re-verified here — buyer TCPA terms, daily checklist); **25 AZ agency prospects** hand-verified on their own websites (`prospects/az-trucking-insurance-agents-25.csv`).
- **Outreach actually happened** (this corrects the earliest status notes, which say "nobody contacted"): Round 1 (2026-11-04, 12 agencies) + Round 2 (2026-11-05, 6 more) + a follow-up to all 18 (2026-11-06), all from Emmanuel's Gmail with approved copy offering the 20-lead sample at [amount]exclusive. Five prospects were never emailed — no published email existed and none was guessed.

### 4.2 What it proved, and what stalled

**Proved:**
1. The Permit Central pattern transfers 1:1 to a federal feed: free public data → nightly diff → one forced-buyer filter → exclusive sale. The filter is real, the join works, the volume is real (20 sellable AZ leads in a single ordinary week; ~1,800 new filings/week nationally).
2. Fresh Motus-era applicants supply phone *and* email at rates no aged list matches (20/20 and 20/20 in the sample week, vs. the file-wide email gaps noted in §2.4).
3. The data stack survived the 2026 L&I→Motus migration because the engine was built on the Motus Socrata IDs from day one.

**Stalled (from the files themselves):**
1. **Zero recorded sales.** The exclusivity ledger (`ops/exclusivity-ledger.csv`) contains only its header row. No reply, call, or sale is recorded in any send log or ops file after the Nov 6 follow-up. The bottleneck was never supply — it was buyer conversion from a single 18-agency cold-email push in one state.
2. **The machine was never turned on.** `sender_enabled: false` forever; the nightly cron was never installed; the engine has run only as a one-off validation. There is no monitoring, no fail-loud alerting, no CRM, no digest cadence — none of the Lead Central production apparatus (which, on the permit side, ran 2,657 permits / 13 digests / 0 errors on Dec 29, 2026).
3. **AZ-only, one signal, one buyer type.** The config supports 50 states and the datasets support four signals (§1); the product shipped one state, one signal, one buyer lane.
4. **Payment rail is stale.** The [amount]checkout is a Stripe link; per Emmanuel's standing record he stopped Stripe in favor of Zelle (Nov 5, 2026) — a rebuild must re-decide the rail before any sale is attempted. (Flagged from memory, not from the trucking files.)

### 4.3 Overlap with the Insurance Vertical Scope (2026-11-03)

`~/workspace/lead-central/INSURANCE-VERTICAL-SCOPE.md` already places this product: its Play 2 table lists "FMCSA trucking authorities, [amount] exclusive → commercial trucking insurance agents — **LIVE (Authority Leads)**" as the first buyer lane of the insurance vertical, and its compliance section (§20-281 / §20-298 analysis: flat data fees fine, commission/rev-share never, no coverage advice to consumers) governs this vertical unchanged. This document does not duplicate that legal analysis — it scopes the *data and product* side the insurance scope treated as already-built. The two documents agree on price and positioning; where they differ in status language ("LIVE" there vs. "built, validated, never switched on" here), **this document's reading of the engine config and ledger is the accurate one.**

### 4.4 What a Lead Central-grade rebuild adds

1. **Production apparatus:** nightly automated pull on the existing Lead Central pattern — scheduled, monitored, fail-loud (a zero-lead day is treated as a data failure until proven otherwise, per the prior ops pack's own checklist), with the Dec 29 permit-run standard (digests sent, errors counted) applied to trucking.
2. **All four signals** (§1), not one: pending-no-filing, newly granted, cancellation/revocation-pending, reinstatement — each routed to the buyer type that pays for it.
3. **Territory subscription packaging** alongside per-lead exclusive: the Lead Central price ladder (Lead Feed [amount]) fits an agent who wants *every* new carrier in their state each morning better than [amount]one-offs — packaging is Emmanuel's decision; the data supports both from the same pull.
4. **CRM + speed-to-lead delivery:** 7:00 AM digest in the buyer's timezone with the carrier's phone/email as filed, authority age in days, and a SAFER/Motus verification link per lead — instead of a CSV emailed after a manual run.
5. **Multi-state from day one:** the pull is national by nature; states are a filter, not a build. TX/CA/FL first (§3), not AZ-only.
6. **Motus Complete resolution + legacy-history join** (§2.1, §2.3): close the coverage gap for carriers with no Motus-era activity, and attach pre-May-2026 cancellation history as a risk/quality tag.

---

## 5. Differentiation — "I can just get this online. What makes your company different?"

### 5.1 The DIY reality (what "getting it online" actually takes)

The data *is* online, free, and public — that part of the objection is true, and §5.3 says so again. What the objector is picturing — a clean spreadsheet of new trucking companies with phone numbers — does not exist anywhere on fmcsa.dot.gov. What exists is:

- **Split files that must be joined.** Licensing/authority events live in AuthHist, insurance filings in Insur, identity/contact in the Company Census, cancellations in InsHist, revocations in RevokeSuspend. No single FMCSA file contains "new carrier + phone + insurance status." The join keys differ in format across generations of the data (USDOT appears zero-padded in legacy files, unpadded in Motus; dates are text `YYYYMMDD`; `power_units` is text and must be cast before any comparison — all observed in the prior build and in developer guides read today).
- **Docket-number identity.** Insurance attaches to the *docket* (MC number), identity attaches to the *USDOT number*, and one USDOT can hold several dockets. Join on the wrong key and a carrier with insurance on one docket reads as uninsured on another — a false lead an agent burns a call on.
- **A frozen archive that looks alive.** The legacy L&I datasets still download and still answer queries — with data frozen at May 14, 2026. A DIY office that built its pull before the migration, or that copies an older tutorial, is today reading seven-month-old "current" status and cannot tell from the file itself. (FMCSA's data dictionary discloses the freeze; the datasets' own pages carry the note — but the rows look identical to live rows.)
- **Conflicting maps of the new system.** Two incompatible Socrata ID families for "the Motus data" circulate in current guides (§2.1). A DIYer following the wrong one gets empty or partial results with no error.
- **A moving, lagging target.** FMCSA publishes on its own schedule (third-party observers read today noted Motus files landing mid-morning ET, the census lagging a day or more and occasionally skipping a day, and the All-With-History insurance file trailing the daily-difference file by ~2 hours). A hand-run pull is stale the day it's run; the census lag alone made 281 of 1,808 national filers invisible in the prior build's first sample snapshot.
- **No tagging, no dedupe, no delivery.** Nothing in the raw files says "this carrier is 3 days old, in your state, 1 truck, no filing yet." No file remembers that yesterday's list already contained this carrier. And the one-at-a-time lookups (SAFER, Motus public search) are verification tools — an agent checking 20 carriers by hand is doing data entry, not selling.

An agent's office either hand-joins this every morning (nobody does, for long), or buys from an incumbent (§5.3), or buys it done.

### 5.2 What Lead Central adds

1. **The join, done nightly, on the current system.** AuthHist × Insur × Census (× InsHist × RevokeSuspend for the other signals), normalized to one schema — the 14-column sample schema the prior build already proved — keyed correctly on docket *and* USDOT.
2. **Dedupe by DOT/MC, forever.** A carrier is delivered once. The prior engine already enforces this (`store.json` + sold-ledger); Lead Central-grade means the same discipline across every signal and state, so a buyer never pays twice for a carrier and never gets last week's carrier as "new."
3. **Tagging an agent can act on:** authority age in days, insurance-filing recency (none / filed today / filed N days ago), state + metro, fleet proxy (power units), household-goods vs. general freight, prior-revocation and cancellation-history flags.
4. **Speed-to-lead, which is the whole game in this vertical.** The application dies in ~90 days without a filing (FMCSA's own guidance), and the carrier typically buys from the first competent agent who reaches them while they're shopping to activate. A **7:00 AM digest of this morning's newly-filed / still-unfiled carriers in the buyer's state**, in the CRM, with phone and email as filed — that is a different product from a list bought Friday of last week's carriers. The policy that results renews for years; the first call is worth more than the tenth.
5. **Territory exclusivity.** An exclusive lead is sold to one agent, ledger-enforced (the prior build's ops pack already specifies the ledger, the weekly self-audit, and the replacement policy). The same new-carrier list is **not** resold to every agent in the state — the contrast with shared-list incumbents is the pitch. (Incumbent contrast stated at the level the internal record supports: Carrier IQ's recorded model is [amount] **per state, shared**; LeadsLockedIn's recorded band is per-lead exclusive — see §5.3 for the honest limit of this claim.)
6. **Fail-loud monitoring.** The permit pipeline's standard — run counts, digest confirmations, error counts, zero-day treated as failure — applied to a federal feed that demonstrably lags, skips, and once froze solid for everyone who wasn't watching.

### 5.3 The honest weak point

**The data edge is zero, and the incumbents are already here.** FMCSA data is famously, deliberately public — FMCSA's Open Data Program page says the agency shares it "at no charge to the public" to "create opportunities for economic development." Incumbent trucking-lead services already work this exact data (the internal record names LeadsLockedIn and Carrier IQ selling this same signal), third-party trackers publish the same counts free, and as of December 2026 there are even free public tutorials with working code for pulling new-carrier lists from these very endpoints — a motivated agent's nephew can replicate the *pull* in a weekend. Worse for the pure "pending, no insurance" wedge: LeadsLockedIn's recorded band ([amount]–[amount] **exclusive**) means even exclusivity is not unique to us at the per-lead level. **Lead Central's edge is not exclusive data and not a secret filter. It is only: the join done correctly on the post-Motus system (while legacy-built competitors risk reading frozen files), freshness at 7:00 AM in the buyer's CRM instead of a spreadsheet, dedupe discipline, and territory exclusivity enforced by ledger — execution, not information.** And Emmanuel's own prior run proves the uncomfortable half of this: the product, the sample, and the price were all real in November 2026, 18 agencies were emailed three times, and the ledger still shows zero sales — the data was never the hard part; buyer acquisition and a switched-on delivery machine are. A rebuild that doesn't fix those two things will reproduce the same result with better plumbing.

---

## 6. Honest gaps and dead ends

1. **Phone numbers are as-filed, and that is all they are.** FMCSA publishes the phone the carrier typed into its registration. Quality in the fresh-filer sample was perfect on paper (20/20 present) — presence is not accuracy: numbers can be personal cells, Google Voice lines, a filing service's number, or dead on arrival. The prior ops policy already treats a bad number as a courtesy-replacement matter, not a guarantee. There is no FMCSA field for "best contact" and no public source in this pass that verifies carrier phones.
2. **Email is thinner than the sample suggests.** Census-only, absent entirely from roughly a third of the file by the secondary estimate in §2.4, and skewed to Gmail/personal addresses for owner-operators (visible in the sample CSV itself). Any digest design must work phone-first.
3. **TCPA / robocall caution — flagged, not solved.** These are business contact details published in federal records, but owner-operators answer on personal cell phones. Autodialed/prerecorded/AI-voice marketing calls or texts to those numbers without prior express written consent carry TCPA exposure ([amount]–[amount]per violation per the insurance scope's compliance section), and the National Do Not Call Registry does not cleanly exempt B2B calls to sole proprietors. The prior product handled this by contract (buyer TCPA terms + indemnity + suppression flow in the ops pack). That allocates the risk; it does not remove it, and Lead Central must never market these leads as "consented." Any future AI-voice outreach to carriers themselves (as opposed to selling data to agents) is a separate, higher-risk decision requiring its own review — nothing in this scope authorizes it.
4. **Insurance-status truth has a known error rate.** The prior build's record: a July 2026 FleetFax audit found the public insurance export omits some filings (~5.5% of apparently-uninsured carriers in that audit actually had one). "No filing" always means "no filing in the public export." The replacement policy exists because of this; it stays in the rebuild. (FleetFax figure is an internal record, not re-verified in this pass.)
5. **Motus-era coverage gap (alleged, unresolved).** Third-party analyses read today claim the regular Motus files cover only carriers that have transacted since the migration, with a separate "Complete" family covering the rest — and the two ID maps conflict (§2.1). Until build #1 resolves this against FMCSA's own portal, any claim of full-market coverage is UNVERIFIED. For the *new-carrier* signal specifically the gap matters least (new carriers are by definition Motus-era), which is one more reason new authorities are the right first signal.
6. **SAFER is a dead end for data collection.** One carrier at a time, free, no bulk API — useful only as the per-lead verification link in a digest. QCMobile is the same shape with a key. Anyone proposing to "scrape SAFER nightly" is proposing the fragile route the Socrata family exists to replace.
7. **No official volume statistic.** FMCSA publishes no monthly new-authority count that this pass could find (§2.5). All market-size math in a pitch must carry its secondary source or be measured from our own pull, labeled as such.
8. **Buyer qualification doesn't scale from CBP.** §3.3: 133,728 "insurance agencies" nationally, a small trucking-writing minority. The prior build's 25-agency AZ list was hand-verified one site at a time. A national rebuild needs a qualification method (trucking-specific pages, filing services offered, new-authority programs) or territory sales stay artisanal.
9. **Brokers are a thinner lane than carriers.** BMC-84/85 bond signals exist in the same Insur file, but the prior product excluded brokers entirely and no buyer validation for a broker-bond lane exists in the record. Scope it as untested, not as revenue.

---

## 7. Ranked first-3 builds

1. **Re-verify and harden the Motus join on the current dataset family, then turn the nightly pull ON with fail-loud monitoring.** Reasoning: the engine logic is already validated, but the 2026 migration left two conflicting ID maps and a frozen-archive trap in circulation — one live verification pass against FMCSA's own portal (catalog IDs in §2.1, DIFF IDs, and the "Complete" question) plus the existing Lead Central scheduler/monitor turns a dormant script into the 7:00 AM product; every other build depends on this feed being trustworthy.
2. **Add the InsHist + RevokeSuspend signals (cancellation-pending and revocation-pending rescue leads) to the same pull.** Reasoning: same datasets family, same join keys, near-zero marginal data cost — and it doubles the buyer story from "new carriers monthly" to "carriers who will lose authority in 30 days unless someone files for them," the second-sharpest trigger in the data, sellable to the same agent list.
3. **Build the territory-exclusive digest + CRM delivery for TX/CA/FL (in that order) with the Lead Feed subscription packaging.** Reasoning: §3 puts supply and buyers in the same three states (TX 9,892 + CA 18,431 + FL 7,449 subject establishments; 16,712 / 17,994 / 13,855 buyer establishments) — the prior run proved AZ alone yields a thin weekly list and zero conversions from cold email, so the rebuild goes where weekly volume supports a subscription and lets exclusivity be a territory, not a one-off.

---

## Sources (all read 2026-12-29 unless noted)

**Official — FMCSA / DOT**
- FMCSA, "Transition to Motus Begins May 14" (USDOT Mail, May 12, 2026): https://www.fmcsa.dot.gov/sites/fmcsa.dot.gov/files/2026-05/USDOT%20Mail%20-%20Transition%20to%20Motus%20Begins%20May%2014.pdf
- Federal Register, "Availability of Motus, FMCSA's New Registration System" (Apr 29, 2026): https://www.govinfo.gov/content/pkg/FR-2026-04-29/html/2026-08334.htm
- FMCSA, Move into Motus (updated May 18, 2026): https://www.fmcsa.dot.gov/registration/move-motus
- FMCSA, Insurance Filing Requirements: https://www.fmcsa.dot.gov/registration/insurance-filing-requirements
- FMCSA, FMCSA Open Data Program / Data Dissemination: https://www.fmcsa.dot.gov/registration/fmcsa-data-dissemination-program
- FMCSA, Online Safety Data Resources (SAFER description): https://www.fmcsa.dot.gov/safety/research-and-analysis/online-safety-data-resources
- FMCSA, Licensing & Insurance Introduction Page (historical): https://li-public.fmcsa.dot.gov/lihtml/liintro.html
- SAFER Company Snapshot: https://safer.fmcsa.dot.gov/CompanySnapshot.aspx
- FMCSA Developer (QCMobile get-started + API docs): https://mobile.fmcsa.dot.gov/QCDevsite/docs/getStarted · https://mobile.fmcsa.dot.gov/QCDevsite/docs/qcApi
- FMCSA Operating Authority Data Dictionary (legacy freeze note): https://data.transportation.gov/api/views/9mw4-x3tu/files/3f1036d7-1595-4d3d-a6a1-55f2481de132?download=true&filename=FMCSA Operating Authority Data Dictionary_V2.pdf

**Official — dataset catalogs (data.gov / data.transportation.gov)**
- Motus Carrier — All With History (`inys-ebih`): https://catalog.data.gov/dataset/motus-carrier-all-with-history · https://data.transportation.gov/Trucking-and-Motorcoaches/Motus-Carrier-All-With-History/inys-ebih
- Motus AuthHist — All With History (`yu5v-wbh6`): https://catalog.data.gov/dataset/motus-authhist-all-with-history
- Motus Insur — All With History (`c5y8-a4uz`): https://catalog.data.gov/dataset/motus-insur-all-with-history
- Motus InsHist — All With History (`3uet-3z4i`): https://catalog.data.gov/dataset/motus-inshist-all-with-history · https://datahub.transportation.gov/Trucking-and-Motorcoaches/Motus-InsHist-All-With-History/3uet-3z4i
- Company Census File (`az4n-8mr2`): https://catalog.data.gov/dataset/company-census-file

**Official — Census**
- County Business Patterns 2023, state + metro files: https://www2.census.gov/programs-surveys/cbp/datasets/2023/cbp23st.zip · https://www2.census.gov/programs-surveys/cbp/datasets/2023/cbp23msa.zip (downloaded, computed)
- Nonemployer Statistics table NS00NONEMP (NAICS 484): https://data.census.gov/table/NONEMP2024.NS00NONEMP?codeset=naics~484

**Secondary (labeled as such in the text)**
- MyFullCoverage, Trucking Authority Tracker (grants/revocations compiled from FMCSA files, pulled Oct 28, 2026): https://myfullcoverage.com/trucking-authority-tracker
- DotSearch, US Motor Carrier Statistics (census registration series, Dec 29, 2026): https://dotsearch.us/motor-carrier-statistics
- Native Base, "FMCSA L&I to MOTUS: where the data went": https://www.nativebase.ai/guides/fmcsa-li-to-motus/
- LapseLedger, FMCSA Motus Complete Migration Guide (the UNVERIFIED "Complete" ID family): https://lapseledger.com/guides/fmcsa-motus-complete-migration
- NewTruckingCompanies, FMCSA Motus and Census Data Files developer guide (field-level observations): https://newtruckingcompanies.com/guides/fmcsa-motus-data-files/
- LookupUSDOT, Data Status / Methodology (live-consumer dataset counts): https://lookupusdot.com/data-status/

**Internal**
- `~/workspace/trucking-leads/` (README, ASSETS, engine/, ops/, outreach/ send logs, prospects/) · `~/workspace/trucking-leads-sample/` (SAMPLE-SUMMARY.md, sample CSV, raw/stats.json) · `~/workspace/goals/trucking-authority-insurance-leads/` (GOAL.md, ASSETS.md) · `~/workspace/lead-central/INSURANCE-VERTICAL-SCOPE.md` · `~/workspace/permit-central-ct/EASTERN-SEABOARD-FEED-MAP.md` (method standard)
