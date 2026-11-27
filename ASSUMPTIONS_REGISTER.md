# ASSUMPTIONS REGISTER — BC–India AI Grid Forecast

Source of truth: `SOURCES_VERIFIED.md` (verified, SHA256
`c945938e861585a73c0d26c0babb05d50f616c7d25fe7e3aeb4f8a109c13238f`, accessed
2026-11-27). "Row #N" = that file's verified-parameter table.
Rule: anything NOT in that file as verified is tagged **ASSUMPTION (derived)**
or **NOT FOUND** — never presented as verified.

## 1. VERIFIED inputs used (copied, not assumed)

| Input | Value | Research-file row | Official doc / URL |
|---|---|---|---|
| BC Hydro RS 1600 energy charge | 6.79 CAD cents/kWh | #12 | BC Hydro General service rates page — https://app.bchydro.com/accounts-billing/rates-energy-use/electricity-rates/non-residential-rates/general-service-rates.html |
| BC Hydro RS 1600 demand charge | $13.83/kW per billing period | #13 | Same as above |
| BC Hydro RS 1600 basic charge | 29.99 CAD cents/day; eligibility ≥150 kW peak or >550,000 kWh/yr | #14 | Same as above |
| BC demand growth | +20% by 2030; +50% by 2050 | #1, #2 | BC Hydro 2025 IRP summary — https://www.bchydro.com/toolbar/about/strategies-plans-regulatory/supply-operations/long-term-electricity-planning/integrated-resource-plan.html |
| BC peak demand growth | +44% by 2050 | #3 | Govt of BC news release 15 Jun 2026 — https://news.gov.bc.ca/releases/2026ECS0030-000705 |
| BC AI/data-centre allocation | up to 400 MW, first two years | #10 | Govt of BC news release 30 Jan 2026 — https://archive.news.gov.bc.ca/releases/news_releases_2024-2028/2026ECS0005-000095.htm |
| Site C | 1,100 MW / 5,100 GWh/yr | #4, #5 | BC Hydro Site C fact sheet — https://www.bchydro.com/news/press_centre/news_releases/2016/site-c-fact-sheet.html |
| BC clean/renewable share | 98% | #11 | Govt of BC Clean Energy Strategy 2024 — https://www2.gov.bc.ca/assets/gov/farming-natural-resources-and-industry/electricity-alternative-energy/community-energy-solutions/powering_our_future_-_bcs_clean_energy_strategy_2024.pdf |
| BC generation 2023 | 56.1 TWh; 97.2% renewable; 87.1% hydro | #47 | CER BC profile — https://www.cer-rec.gc.ca/en/data-analysis/energy-markets/renewable-energy-canada/provinces/renewable-power-canada-british-columbia.html |
| BC EEIF | 22.8 tCO2e/GWh (2025); 9.9 (2024); 11.3 (2023) | #48 | Govt of BC EEIF page — https://www2.gov.bc.ca/gov/content/environment/climate-change/data/electricity |
| India total capacity | 532,740 MW, 31 Mar 2026 | #19 | MoP Power Sector at a Glance — https://www.powermin.gov.in/static/uploads/2026/05/79a76e18613c2bfed12b37f426da5c39.pdf |
| India capacity by source | coal 221,940 MW (41.7%); solar 150,261 MW (28.2%); wind 56,095 MW (10.5%); hydro 51,165 MW (9.7%); nuclear 8,780 MW (1.6%); non-fossil 283,468 MW (53.2%) | #20–#25 | Same as above |
| India NEP 2031-32 | peak 366.4 GW (277.2 GW 2026-27); energy 2,473.8 BU (1,907.8 BU 2026-27); installed 900,422 MW; non-fossil 68.4% | #30–#33 | CEA NEP 2022-32 via PIB — https://www.pib.gov.in/PressReleaseIframePage.aspx?PRID=1928750&reg=3&lang=1 |
| India grid emission factor | 0.727 kgCO2/kWh FY23-24 (v20.0); 0.675 FY25-26 (v22.0) — SECONDARY-CITED | #49 | CEA CO2 Baseline Database — https://cea.nic.in (PDF not opened directly) |
| IEA data-centre electricity | 415 TWh (2024) → ~945 TWh (2030 Base Case); ~950 TWh (Apr 2026 update) | #36–#38 | IEA Energy and AI — https://www.iea.org/reports/energy-and-ai |
| IEA PUE | 1.41 → 1.29 by 2030 (Base Case) | #41 | IEA Energy and AI, as reported in IEA-based analyses (secondary-cited) |
| Uptime PUE | 1.54 industry average 2025 | #50 | Uptime Institute Global Data Center Survey 2025 (n=681), secondary-cited — https://datacenters.google/efficiency/ |
| Canada generation 2023 | 619,980 GWh; hydro 61.7% (2022) | #44, #45 | NRCan NEUD — https://oee.nrcan.gc.ca/corporate/statistics/neud/dpa/showTable.cfm?type=HB&sector=egen&juris=00&rn=1&page=0 |
| RS 1894 discount | ×0.80 years 1–5; ×0.87 yr 6; ×0.93 yr 7; 1,500 GWh/yr cap; FULLY SUBSCRIBED | #17 | B.C. Reg. 200/2024 App 1 — https://www.bclaws.gov.bc.ca/civix/document/id/lc/bcgaz2/200_2024_App1 |
| RS 1830 status | Default flat-rate transmission schedule; single energy charge from 1 Apr 2026 — QUALITATIVE ONLY, no verified numbers | #16 | BC Hydro Transmission rates page — https://app.bchydro.com/accounts-billing/rates-energy-use/electricity-rates/non-residential-rates/transmission-rates.html |

## 2. Formulas (all DERIVED from the verified inputs above)

| Formula | Derivation | Status |
|---|---|---|
| facility_mw = it_load_mw × pue | SOURCES_VERIFIED.md definition | DERIVED |
| annual_mwh = facility_mw × 8,760 | 100% load factor, 24×7 (SOURCES_VERIFIED.md) | DERIVED |
| bc_rs1600_blended = 6.79 + 13.83 × 12 / 8,760 × 100 = 8.68452 ¢/kWh; model uses 8.684 ¢/kWh (3-decimal rounding, as in SOURCES_VERIFIED.md) | Rows #12 + #13 | DERIVED |
| bc_annual_cost_cad = annual_mwh × 1,000 × 0.08684 | Blended rate above | DERIVED |
| bc_co2_t = annual_mwh × EEIF / 1,000 (EEIF in tCO2e/GWh) | Row #48 | DERIVED |
| india_co2_t = annual_mwh × EF (EF in kgCO2/kWh = tCO2/MWh) | Row #49 | DERIVED |
| co2_ratio = india_co2 (0.675) / bc_co2 (2025 EEIF) ≈ 29.61 | Rows #48 + #49 | DERIVED |
| bc_allocation_share_pct = facility_mw / 400 × 100 | Row #10 | DERIVED |
| bc_demand_index = 100 + (year − 2026) × 5 | Linear interpolation of row #1 (+20% by 2030) | DERIVED — NOT a verified annual series |
| india_peak_demand_gw = 277.2 + (year − 2026) × 17.84 | Linear interpolation of row #30 endpoints (277.2 → 366.4 GW over 5 yrs) | DERIVED — NOT a verified annual series |
| india_energy_req_bu = 1,907.8 + (year − 2026) × 113.2 | Linear interpolation of row #31 endpoints (1,907.8 → 2,473.8 BU over 5 yrs) | DERIVED — NOT a verified annual series |

## 3. Model assumptions (ASSUMPTION — stated, not verified)

| # | Assumption | Why / consequence |
|---|---|---|
| A1 | 100% load factor (8,760 h/yr) for every year 2026–2030 | SOURCES_VERIFIED.md standard AI-training assumption; no official data-centre load factor was verified (N5). Energy, cost and CO2 scale linearly with load factor; sensitivity-test 85–95% if needed. |
| A2 | 12 billing periods per year for the RS 1600 demand charge | Monthly billing is the standard BC Hydro billing cadence; the SOURCES_VERIFIED.md does not state a period count. If billing were, e.g., 6 periods/yr, the blended rate would fall to ~7.74 ¢/kWh. The 12-period reading is what reproduces SOURCES_VERIFIED.md exactly. |
| A3 | RS 1600 blended rate held constant at 8.684 ¢/kWh for 2026–2030 | Tariffs are typically reset 1 April each year (SOURCES_VERIFIED.md caution). No verified future tariff path exists. Real costs will differ. |
| A4 | BC EEIF held at 2025 value (22.8) for all forecast years; 2024 value (9.9) shown as sensitivity | EEIF is volatile (9.9 → 22.8 in one year) and consumption-based incl. imports. No verified EEIF forecast exists. |
| A5 | India grid factor held at 0.675 kgCO2/kWh (FY25-26) for all forecast years; 0.727 shown as sensitivity | Factor falls each year as renewables grow (0.727 → 0.675). No verified forward factor exists. |
| A6 | Linear interpolation for BC demand index and India peak/energy between verified endpoints | No verified annual series exists (N12 for BC absolute baseline). Linear is the simplest neutral interpolation; real paths are not linear. |
| A7 | Grid-average (not marginal) emission factors | Only average factors were verified (N9). For a new load the marginal factor is the correct concept and would be higher in both grids. |
| A8 | PUE scenarios 1.29 / 1.41 / 1.54 applied identically in BC and India | PUE is a facility property, not a grid property; climate differs (BC cool climate favours lower PUE) but no verified BC-vs-India PUE split exists. A new liquid-cooled AI hall in BC should be 1.15–1.30 (SOURCES_VERIFIED.md §4) — the 1.54 case is a legacy-fleet upper bound, not a design value. |
| A9 | No transmission losses, no curtailment, no BESS round-trip losses in the headline energy numbers | "Solar+BESS/thermal grid" is the framing for India; no verified BESS efficiency, curtailment, or loss figures exist in the SOURCES_VERIFIED.md. Any BESS/thermal dispatch split would be invented — not modelled. |
| A10 | BC cost excludes basic charge (29.99 ¢/day), riders, taxes, power-factor surcharge | Per SOURCES_VERIFIED.md derivation note; negligible at MW scale but not zero. |

## 4. NOT FOUND — never presented as verified (SOURCES_VERIFIED.md §3, N1–N12)

| # | Item | Status |
|---|---|---|
| N1 | BC Hydro RS 1830 exact numeric energy + demand charges from an official page/tariff PDF | NOT FOUND. Secondary-reported 4.914 ¢/kWh + $12.178/kVA (blended 6.58 ¢/kWh) is an UNVERIFIED placeholder only. No RS 1830 column in the CSV. |
| N2 | BC Hydro interconnection queue total MW / data-centre share | NOT FOUND as an official published total. |
| N3 | BC Hydro data-centre/AI load forecast broken out separately in the 2025 IRP | NOT FOUND. |
| N4 | BC Hydro F2030 energy/capacity balance (surplus/deficit) | NOT FOUND. Secondary claims (1,711 GWh surplus → 989 GWh deficit) are NOT verified and are not quoted. |
| N5 | Official data-centre load factor / utilisation assumption | NOT FOUND. Model at 100%, sensitivity-test 85–95%. |
| N6 | India industrial / data-centre electricity tariff | NOT FOUND. No India cost column in the CSV. |
| N7 | India transmission/interconnection constraints, quantified | NOT FOUND in quantified official form. |
| N8 | IEA country-level data-centre electricity demand for Canada and India | NOT FOUND. |
| N9 | Marginal grid emission factor, BC and India | NOT FOUND. |
| N10 | CEA CO2 Baseline Database PDF — direct read of v20.0/v21.0/v22.0 | NOT FOUND (direct read). Row #49 values are secondary-cited. |
| N11 | India capacity factors by source (solar, wind, hydro, nuclear) | NOT FOUND except coal PLF 62.86% FY 2025-26. |
| N12 | BC Hydro 2026 Reference Load Forecast absolute baseline (TWh/MW) | NOT FOUND. Only percentage growth verified. |

## 5. Verified-with-caveat rows (secondary-cited, not directly read)

Rows #34 (India data-centre 17 GW by 2031-32), #41 (IEA PUE 1.41→1.29),
#49 (India grid factor), #50 (Uptime PUE 1.54): the underlying official
document was not opened directly in the research session. They are used
because the SOURCES_VERIFIED.md counts them as verified-with-caveat, and each is
labelled as such wherever it appears (CSV schema, SOURCES_VERIFIED.md,
knowledge graph node properties).
