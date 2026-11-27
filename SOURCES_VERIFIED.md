# SOURCES VERIFIED — bc_india_ai_grid_forecast_2026_2030.csv

Every figure in the CSV traces to the official sources listed below
(verified, SHA256 `c945938e861585a73c0d26c0babb05d50f616c7d25fe7e3aeb4f8a109c13238f`,
accessed 2026-11-27). "Row #N" = the verified-parameter numbering used below.
URLs are copied verbatim from the official source pages.

## Column → source row mapping

| CSV column | Research-file row(s) | Source document | URL |
|---|---|---|---|
| year | Model dimension | — | — |
| it_load_mw | §2 (10 / 50 / 250 MW) | SOURCES_VERIFIED.md | — |
| pue | #41 (1.29, 1.41), #50 (1.54) | IEA, Energy and AI (2025); Uptime Institute Global Data Center Survey 2025 (secondary-cited) | https://www.iea.org/reports/energy-and-ai ; https://datacenters.google/efficiency/ |
| facility_mw | §2 formula (IT × PUE) | SOURCES_VERIFIED.md | — |
| annual_mwh | §2 formula (× 8,760 h); §2a table | SOURCES_VERIFIED.md | — |
| bc_annual_cost_cad_rs1600 | #12 (6.79 ¢/kWh), #13 ($13.83/kW per billing period); blended 8.684 ¢/kWh as used in §2b | BC Hydro — General service rates page | https://app.bchydro.com/accounts-billing/rates-energy-use/electricity-rates/non-residential-rates/general-service-rates.html |
| bc_co2_t_eeif2025 | #48 (22.8 tCO2e/GWh, 2025) | Government of BC — Electricity emission intensity factors for grid-connected entities (updated 26 May 2026) | https://www2.gov.bc.ca/gov/content/environment/climate-change/data/electricity |
| bc_co2_t_eeif2024 | #48 (9.9 tCO2e/GWh, 2024) | Same as above | https://www2.gov.bc.ca/gov/content/environment/climate-change/data/electricity |
| india_co2_t_ef0675 | #49 (0.675 kgCO2/kWh, FY 2025-26, v22.0) — secondary-cited, CEA PDF not opened directly | CEA CO2 Baseline Database, via secondary summaries | https://cea.nic.in |
| india_co2_t_ef0727 | #49 (0.727 kgCO2/kWh, FY 2023-24, v20.0) — secondary-cited | CEA CO2 Baseline Database, via secondary summaries | https://cea.nic.in |
| co2_ratio_india_bc_eeif2025 | Derived from #48 + #49 | — | — |
| bc_allocation_share_pct | #10 (up to 400 MW, first two years) | Government of BC news release, 30 Jan 2026 (Bill 31; 2026 Call for Demand for Emerging Industries) | https://archive.news.gov.bc.ca/releases/news_releases_2024-2028/2026ECS0005-000095.htm |
| bc_demand_index_2026eq100 | #1 (+20% by 2030) — DERIVED linear interpolation | BC Hydro — 2025 Integrated Resource Plan summary page | https://www.bchydro.com/toolbar/about/strategies-plans-regulatory/supply-operations/long-term-electricity-planning/integrated-resource-plan.html |
| india_peak_demand_gw_derived | #30 (277.2 GW 2026-27; 366.4 GW 2031-32) — DERIVED linear interpolation | CEA National Electricity Plan (Vol-I Generation) 2022-32, via PIB release 31 May 2023 | https://www.pib.gov.in/PressReleaseIframePage.aspx?PRID=1928750&reg=3&lang=1 |
| india_energy_req_bu_derived | #31 (1,907.8 BU 2026-27; 2,473.8 BU 2031-32) — DERIVED linear interpolation | CEA NEP 2022-32, via PIB release 31 May 2023 | https://www.pib.gov.in/PressReleaseIframePage.aspx?PRID=1928750&reg=3&lang=1 |

## Context figures used in visuals / memory (also verified in the SOURCES_VERIFIED.md)

| Figure | Row | Source | URL |
|---|---|---|---|
| BC demand +20% by 2030; +50% by 2050 | #1, #2 | BC Hydro 2025 IRP summary | https://www.bchydro.com/toolbar/about/strategies-plans-regulatory/supply-operations/long-term-electricity-planning/integrated-resource-plan.html |
| BC peak demand +44% by 2050 | #3 | Government of BC news release, 15 Jun 2026 | https://news.gov.bc.ca/releases/2026ECS0030-000705 |
| Site C 1,100 MW / 5,100 GWh/yr | #4, #5 | BC Hydro Site C fact sheet | https://www.bchydro.com/news/press_centre/news_releases/2016/site-c-fact-sheet.html |
| BC 2024 Call for Power ~5,000 GWh/yr; 2025 target up to 5,000 GWh/yr by 2034 | #6, #7 | BC Hydro 2025 IRP summary | https://www.bchydro.com/toolbar/about/strategies-plans-regulatory/supply-operations/long-term-electricity-planning/integrated-resource-plan.html |
| BC clean/renewable 98% | #11 | Government of BC — Powering Our Future: BC's Clean Energy Strategy (2024) | https://www2.gov.bc.ca/assets/gov/farming-natural-resources-and-industry/electricity-alternative-energy/community-energy-solutions/powering_our_future_-_bcs_clean_energy_strategy_2024.pdf |
| RS 1830 status (qualitative only; no verified numbers) | #16 | BC Hydro — Transmission rates page | https://app.bchydro.com/accounts-billing/rates-energy-use/electricity-rates/non-residential-rates/transmission-rates.html |
| RS 1894 discount ×0.80 years 1–5; 1,500 GWh/yr cap | #17 | B.C. Reg. 200/2024, Appendix 1 — Rate Schedule 1894 | https://www.bclaws.gov.bc.ca/civix/document/id/lc/bcgaz2/200_2024_App1 |
| India total capacity 532,740 MW (31 Mar 2026); coal 221,940 MW (41.7%); solar 150,261 MW (28.2%); wind 56,095 MW (10.5%); hydro 51,165 MW (9.7%); nuclear 8,780 MW (1.6%); non-fossil 283,468 MW (53.2%) | #19–#25 | Ministry of Power (India) — Power Sector at a Glance "All India", CEA, as on 31.03.2026 | https://www.powermin.gov.in/static/uploads/2026/05/79a76e18613c2bfed12b37f426da5c39.pdf |
| India NEP 2031-32: installed 900,422 MW; non-fossil 68.4% | #32, #33 | CEA NEP 2022-32, via PIB | https://www.pib.gov.in/PressReleaseIframePage.aspx?PRID=1928750&reg=3&lang=1 |
| IEA data-centre electricity 415 TWh (2024) → ~945–950 TWh (2030) | #36, #37, #38 | IEA, Energy and AI (10 Apr 2025); IEA Key Questions on Energy and AI (Apr 2026) | https://www.iea.org/news/ai-is-set-to-drive-surging-electricity-demand-from-data-centres-while-offering-the-potential-to-transform-how-the-energy-sector-works ; https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary |
| Canada 619,980 GWh (2023); hydro 61.7% (2022) | #44, #45 | NRCan National Energy Use Database; NRCan About renewable energy in Canada | https://oee.nrcan.gc.ca/corporate/statistics/neud/dpa/showTable.cfm?type=HB&sector=egen&juris=00&rn=1&page=0 ; http://www.nrcan.gc.ca/energy/renewable-electricity/7295 |
| BC 56.1 TWh (2023); 97.2% renewable; 87.1% hydro | #47 | Canada Energy Regulator — Renewable Energy in Canada, BC profile | https://www.cer-rec.gc.ca/en/data-analysis/energy-markets/renewable-energy-canada/provinces/renewable-power-canada-british-columbia.html |

## Caveats carried over from the SOURCES_VERIFIED.md

- Rows #34, #41, #49, #50 are **verified-with-caveat**: the underlying official
  document was not opened directly; the figure is reported by a named secondary
  source citing that official document.
- RS 1830 numeric charges: NOT FOUND in official text (N1). Never presented
  as verified anywhere in this programme.
- 12 NOT FOUND items (N1–N12) in the SOURCES_VERIFIED.md §3 are NOT modelled.
  See `ASSUMPTIONS_REGISTER.md` for the full list.
