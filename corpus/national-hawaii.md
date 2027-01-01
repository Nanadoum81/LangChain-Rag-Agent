# Hawaii — permit feed scan (compiled by coordinator, live queries 2026-12-29)

CBP 2023: 2,295 contractor establishments (NAICS 236118 + 238); trade subset 238160/238220/238210 = 861.

| Jurisdiction | Platform | Endpoint | Volume | Key fields | Contractor? | Status |
|---|---|---|---|---|---|---|
| Honolulu (City & County, DPP) — Building Permits 2005-01-01→2025-06-30 | Socrata | `https://data.honolulu.gov/resource/4vab-c87q.json` | **432,021** (issued 1999-09-23 → 2025-07-01) | `address` (425,483 non-null), `estimatedvalueofwork`, trade flags (`solar`, `electricalwork`, `plumbingwork`, demolition, pool…), `applicant`, TMK | **YES** — `contractor` 397,686 non-null, embeds name + state license # + phone (sample: "HALEAKALA SERVICES LLC / State Lic: CT37504 / PH: (808) 380-5493"); plus `contractorelectrical`, `contractorplumbing` | **VERIFIED — lead-grade schema but CLOSED SNAPSHOT**: dataset title ends 2025-06-30, rows last updated 2025-08-12, and it is the only building-permit dataset on data.honolulu.gov (catalog q=building → 1 result). Not a live feed. |
| HI state | — | data.hawaii.gov is not a Socrata domain (catalog API: "Domain not found") | — | — | — | No state feed found |

**HI verdict: EXISTS NOT LEAD-GRADE (stale)** — the Honolulu file has everything a lead feed needs except a present tense. Under the live-only rule it stays off the map until a current-year feed appears; recheck if DPP publishes a rolling dataset.
