# Lead Central — Eastern Seaboard Targeting: Contractor Establishment Concentration

Built: 2026-12-29. Scope (Emmanuel, Dec 29): 18 jurisdictions — ME, NH, VT, MA, RI, CT, NY, NJ, PA, DE, MD, DC, VA, WV, NC, SC, GA, FL.

## Source (one source for every figure in both tables)

- **Dataset:** U.S. Census Bureau, County Business Patterns (CBP), reference year **2023** (latest vintage; released 2025-06-26), **2017 NAICS** basis.
- **State file:** cbp23st.zip — https://www2.census.gov/programs-surveys/cbp/datasets/2023/cbp23st.zip (directory listing verified at https://www2.census.gov/programs-surveys/cbp/datasets/2023 — files dated 2025-06-26). Filter: LFO = "-" (all legal forms of organization), EST column.
- **Metro file:** cbp23msa.zip — https://www2.census.gov/programs-surveys/cbp/datasets/2023/cbp23msa.zip (same directory). EST column, Metropolitan Statistical Areas only.
- **Metro names:** Census Bureau July 2023 CBSA delineation file list1_2023.xlsx — https://www2.census.gov/programs-surveys/metro-micro/geographies/reference-files/2023/delineation-files/list1_2023.xlsx
- **Cross-checks performed:** FL 238220 = 9,353 and NY 238220 = 7,061 match the data.census.gov table CBP2023.CB2300CBP pages for those states; US total for 238160 = 25,519 matches that table (https://data.census.gov/table/CBP2023.CB2300CBP?codeset=naics~238160&g=010XX00US).
- **US totals from the same state file (all 50 states + DC):** 238160 = 25,519; 238220 = 111,207; 238210 = 83,342.
- **What an "establishment" is here:** a single physical business location with paid employees (CBP methodology, data.census.gov table CBP2023.CB2300CBP). Solo operators / nonemployer firms are NOT counted — the true contractor universe is larger, especially in the trades.

## 1. State table — establishments by NAICS, ranked by total

| Rank | State | 238160 Roofing | 238220 Plumbing, heating & A/C | 238210 Electrical | Total (3 codes) |
|---|---|---|---|---|---|
| 1 | FL | 2,215 | 9,353 | 6,492 | 18,060 |
| 2 | NY | 838 | 7,061 | 5,232 | 13,131 |
| 3 | NC | 816 | 3,973 | 3,089 | 7,878 |
| 4 | PA | 876 | 4,154 | 2,750 | 7,780 |
| 5 | NJ | 374 | 3,454 | 2,641 | 6,469 |
| 6 | GA | 806 | 3,101 | 2,491 | 6,398 |
| 7 | MA | 433 | 3,069 | 2,640 | 6,142 |
| 8 | VA | 556 | 2,765 | 1,826 | 5,147 |
| 9 | MD | 341 | 1,986 | 1,444 | 3,771 |
| 10 | SC | 300 | 1,685 | 1,015 | 3,000 |
| 11 | CT | 176 | 1,318 | 1,204 | 2,698 |
| 12 | ME | 110 | 781 | 662 | 1,553 |
| 13 | NH | 75 | 776 | 682 | 1,533 |
| 14 | RI | 79 | 494 | 383 | 956 |
| 15 | WV | 98 | 406 | 281 | 785 |
| 16 | VT | 84 | 303 | 324 | 711 |
| 17 | DE | 67 | 344 | 283 | 694 |
| 18 | DC | 6 | 37 | 22 | 65 |
| | **18-jurisdiction total** | | | | **86,771** |

Source for every cell: CBP 2023 state file (cbp23st), 2017 NAICS, URL above.

## 2. Metro table — top 20 metropolitan statistical areas in the 18-state region, ranked by total

| Rank | Metro (CBSA, July 2023 delineation) | CBSA code | 238160 Roofing | 238220 Plumbing/HVAC | 238210 Electrical | Total |
|---|---|---|---|---|---|---|
| 1 | New York-Newark-Jersey City, NY-NJ | 35620 | 626 | 7,640 | 5,781 | 14,047 |
| 2 | Miami-Fort Lauderdale-West Palm Beach, FL | 33100 | 545 | 2,638 | 2,080 | 5,263 |
| 3 | Boston-Cambridge-Newton, MA-NH | 14460 | 292 | 2,169 | 1,813 | 4,274 |
| 4 | Philadelphia-Camden-Wilmington, PA-NJ-DE-MD | 37980 | 422 | 2,118 | 1,496 | 4,036 |
| 5 | Atlanta-Sandy Springs-Roswell, GA | 12060 | 565 | 1,821 | 1,446 | 3,832 |
| 6 | Washington-Arlington-Alexandria, DC-VA-MD-WV | 47900 | 370 | 1,639 | 1,070 | 3,079 |
| 7 | Tampa-St. Petersburg-Clearwater, FL | 45300 | 277 | 1,429 | 867 | 2,573 |
| 8 | Orlando-Kissimmee-Sanford, FL | 36740 | 316 | 967 | 690 | 1,973 |
| 9 | Charlotte-Concord-Gastonia, NC-SC | 16740 | 233 | 960 | 768 | 1,961 |
| 10 | Baltimore-Columbia-Towson, MD | 12580 | 156 | 982 | 710 | 1,848 |
| 11 | Pittsburgh, PA | 38300 | 145 | 843 | 542 | 1,530 |
| 12 | Providence-Warwick, RI-MA | 39300 | 106 | 772 | 612 | 1,490 |
| 13 | Jacksonville, FL | 27260 | 158 | 606 | 416 | 1,180 |
| 14 | Raleigh-Cary, NC | 39580 | 164 | 566 | 425 | 1,155 |
| 15 | Virginia Beach-Chesapeake-Norfolk, VA-NC | 47260 | 114 | 619 | 364 | 1,097 |
| 16 | Cape Coral-Fort Myers, FL | 15980 | 123 | 550 | 318 | 991 |
| 17 | Richmond, VA | 40060 | 98 | 465 | 364 | 927 |
| 18 | North Port-Bradenton-Sarasota, FL | 35840 | 103 | 506 | 289 | 898 |
| 19 | Hartford-West Hartford-East Hartford, CT | 25540 | 50 | 380 | 356 | 786 |
| 20 | Worcester, MA | 49340 | 58 | 328 | 334 | 720 |

Source for every cell: CBP 2023 metro file (cbp23msa), 2017 NAICS, URL above.

### Also tracked — metros named in the brief or home-market relevant (below the top-20 cut)

| Metro | CBSA code | 238160 | 238220 | 238210 | Total | Regional rank |
|---|---|---|---|---|---|---|
| Bridgeport-Stamford-Danbury, CT | 14860 | 48 | 361 | 304 | 713 | 21 |
| Portland-South Portland, ME | 38860 | 39 | 347 | 297 | 683 | 22 |
| Buffalo-Cheektowaga, NY | 15380 | 81 | 308 | 210 | 599 | 25 |
| Rochester, NY | 40380 | 72 | 286 | 224 | 582 | 26 |
| Charleston-North Charleston, SC | 16700 | 49 | 275 | 181 | 505 | 32 |
| Savannah, GA | 42340 | 27 | 127 | 95 | 249 | 61 |
| Durham-Chapel Hill, NC | 20500 | 34 | 179 | 144 | 357 | 45 |
| New Haven, CT | 35300 | 29 | 196 | 179 | 404 | 41 |
| Manchester-Nashua, NH | 31700 | 28 | 206 | 182 | 416 | 40 |
| Burlington-South Burlington, VT | 15540 | 29 | 91 | 99 | 219 | 63 |

Notes on named metros: Raleigh-Cary (39580) is #14 and Durham-Chapel Hill (20500) is separate at #45 — combined Raleigh-Durham would total 1,512. Savannah, GA (42340) and Charleston-North Charleston, SC (16700) fall below the top 20 (Charleston #32, 505). No VT or NH metro reaches the top 20: Manchester-Nashua, NH is #40 (416) and Burlington-South Burlington, VT totals 219 — the VT/NH state rows are the usable targeting layer there. New Haven, CT (35300) is #41 (404); Bridgeport-Stamford-Danbury, CT is #21 (713), just outside the cut.

## 3. Ranked narrative — where the lead-hungry contractors are densest

1. **Florida is the single biggest pool by a wide margin — 18,060 establishments across the three codes, ~21% of the 18-state region total (86,771).** It is #1 in roofing (2,215 — about 8.7% of all US roofing establishments in the same file) and #1 in plumbing/HVAC (9,353), and it stacks six metros in the regional top 20 (Miami #2, Tampa #7, Orlando #8, Jacksonville #13, Cape Coral-Fort Myers #16, North Port-Sarasota #18). Florida is a multi-metro expansion, not a single market.
2. **New York State is #2 (13,131), but it is really one mega-metro:** New York-Newark-Jersey City alone holds 14,047 establishments — more than every other regional metro, and more than all but two whole states in the region. Its 238220 count (7,640) exceeds the plumbing/HVAC total of any other state except Florida. Northern New Jersey is inside this metro, which is why NJ still ranks #5 as a state (6,469) on the strength of its suburbs plus Philadelphia spillover.
3. **The Mid-Atlantic corridor is the densest contiguous band:** NY metro (14,047) → Philadelphia-Camden-Wilmington (4,036) → Baltimore (1,848) → Washington-Arlington-Alexandria (3,079), with Boston (4,274) at the north end. Five of the top ten metros sit on the I-95 spine, so one sales motion can work a continuous corridor.
4. **The Southeast growth belt is the second cluster:** Atlanta (3,832, #5 metro; GA #6 state at 6,398), Charlotte (1,961), Raleigh-Cary (1,155; 1,512 with Durham), plus NC as the #3 state (7,878) — NC spreads across many mid-size metros (Greensboro, Winston-Salem, Asheville, Wilmington) rather than one giant, so NC is a volume-by-coverage play.
5. **Pennsylvania (7,780, #4 state) is two distinct markets:** Philadelphia (inside the #4 metro) and Pittsburgh (1,530, #11 metro), with Lancaster, Allentown and Harrisburg as secondary pools.
6. **New England is mid-weight but concentrated:** MA #7 state (6,142) is dominated by Boston (4,274) and Worcester (720). The home-market CT metros are small but real: Hartford 786 (#19), Bridgeport-Stamford-Danbury 713 (#21), New Haven 404 (#41), Waterbury-Shelton 384. CT state total 2,698; all of New England combined (ME+NH+VT+MA+RI+CT) = 13,593 — roughly one New York metro.
7. **Thinnest pools:** DC (65 — it is a city, its contractors sit in the Washington metro / MD / VA suburbs), DE (694), VT (711), WV (785), RI (956). These are add-ons to a neighboring metro motion (DC→Washington metro; DE→Philadelphia metro; RI→Providence/Boston), not standalone launches.
8. **Trade mix:** plumbing/HVAC (238220) is the biggest pool everywhere — roughly half of every state and metro total — followed by electrical (238210). Roofing (238160) is the smallest count but skews hardest to Florida and the Southeast (FL 2,215; GA 806; NC 816; PA 876 is the northern exception), consistent with storm/replacement demand.

## Data gaps and method notes

- **Census API key wall:** the CBP API endpoint (api.census.gov/data/2023/cbp) returned a "Missing Key" page on 2026-12-29 — a key is now required. No key was requested (per brief); the official downloadable CBP files from www2.census.gov were used instead, so every figure is still primary Census data.
- **BLS QCEW was not needed:** CBP returned complete state and metro data for all three NAICS codes, so no QCEW figures are mixed in. QCEW remains a fallback if a future refresh needs a different vintage.
- **Employer establishments only:** CBP excludes nonemployer businesses (solo operators with no paid staff). In these trades that excluded segment is large; treat these counts as the floor of the addressable market, and as a clean ranking signal rather than a total market size.
- **2023 is the newest CBP vintage** (released 2025-06-26; Census lists no 2024 release date yet). Counts will have drifted since 2023 — direction and ranking are the deliverable, not a live census.
- **Metro geography is July 2023 OMB delineation**, including the Connecticut redefinition (county equivalents = planning regions): titles such as Bridgeport-Stamford-Danbury, CT and New Haven, CT reflect that. Washington-Arlington-Alexandria includes WV counties; Philadelphia includes DE and MD counties — metro totals are market totals, not state slices.
- Nothing in this file is UNVERIFIED-by-source: every number was computed directly from the two Census files cited above and spot-checked against data.census.gov (see cross-checks). No figures were estimated.
