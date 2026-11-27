# BC–India AI Grid Forecast 2026–2030

A deterministic forecast of AI data-centre electricity cost, energy use, and
CO₂ emissions for three IT loads (10 / 50 / 250 MW) across three PUE
scenarios (1.29 / 1.41 / 1.54), comparing British Columbia's clean hydro
grid with India's peak-load / solar-plus-storage / thermal grid.

Every number in the dataset traces to a verified official source. Nothing
here is modelled from an unverified figure.

## Headline findings (2026, 100% load factor)

| IT load | PUE | Facility draw | Annual energy | BC cost / yr (RS 1600) | BC CO₂ / yr | India CO₂ / yr | CO₂ ratio | Share of BC 400 MW allocation |
|---|---|---|---|---|---|---|---|---|
| 10 MW | 1.29 | 12.9 MW | 113,004 MWh | CAD 9,813,267 | 2,577 t | 76,278 t | 29.61× | 3.23% |
| 50 MW | 1.29 | 64.5 MW | 565,020 MWh | CAD 49,066,337 | 12,883 t | 381,389 t | 29.61× | 16.12% |
| 250 MW | 1.29 | 322.5 MW | 2,825,100 MWh | CAD 245,331,684 | 64,412 t | 1,906,943 t | 29.61× | **80.62%** |
| 250 MW | 1.54 | 385.0 MW | 3,372,600 MWh | CAD 292,876,584 | 76,895 t | 2,276,505 t | 29.61× | 96.25% |

- **CO₂ ratio 29.61×.** The same AI load emits about thirty times more CO₂
  on the India grid average (0.675 kgCO₂/kWh, CEA FY 2025-26) than on the
  BC grid average (22.8 tCO₂e/GWh in 2025).
- **BC allocation.** British Columbia has set aside up to **400 MW** for
  AI / data-centre demand in the first two years. A single 250 MW IT load
  at PUE 1.29 draws 322.5 MW — **80.62%** of that allocation. At PUE 1.54
  it draws 385.0 MW (96.25%).
- **BC tariff.** BC Hydro Rate Schedule 1600: **6.79 cents/kWh** energy
  charge plus **$13.83/kW** demand charge per billing period, a blended
  **8.684 cents/kWh** at 100% load factor. All BC costs in the dataset use
  this verified blended rate.

## The two grids

**British Columbia** — 56.1 TWh generated in 2023, 97.2% renewable and
87.1% hydro; 98% clean overall. Grid emission intensity 22.8 tCO₂e/GWh
(2025). Demand is forecast to rise 20% by 2030 and 50% by 2050, with peak
demand up 44% by 2050. Site C adds 1,100 MW / 5,100 GWh per year.

**India** — 532,740 MW total installed capacity at 31 March 2026: coal
41.7%, solar 28.2%, wind 10.5%, hydro 9.7%, nuclear 1.6%; non-fossil
53.2%. The National Electricity Plan projects peak demand of 366.4 GW
and energy requirement of 2,473.8 BU by 2031-32. Grid emission factor
0.675 kgCO₂/kWh (FY 2025-26).

**Global context (IEA).** Data-centre electricity use was 415 TWh in
2024 and is projected at roughly 945 TWh by 2030. Power usage
effectiveness is projected to improve from 1.41 to 1.29 by 2030; the
2025 industry average is 1.54 (Uptime Institute).

## Files

| File | Contents |
|---|---|
| `datasets/bc_india_ai_grid_forecast_2026_2030.csv` | 45 rows: 5 years (2026–2030) × 3 IT loads × 3 PUE scenarios |
| `datasets/SCHEMA.md` | Column definitions, formulas, and what is deliberately not modelled |
| `SOURCES_VERIFIED.md` | Every figure traced to its official source, with URLs |
| `ASSUMPTIONS_REGISTER.md` | Verified inputs, derived formulas, stated assumptions (A1–A10), and 12 items never presented as verified (N1–N12) |
| `scripts/grid_compute_model.py` | Deterministic model that generates the CSV (built-in self-check reconciles 14 values) |
| `scripts/make_visuals.py` | Generates the charts and the offline summary page from the CSV |
| `visuals/grid_bottleneck_forecast.png` / `.svg` | Facility grid draw vs the BC 400 MW allocation |
| `visuals/pue_tco_comparison.png` / `.svg` | BC annual cost by PUE at verified RS 1600 |
| `visuals/architecture.svg` | BC hydro vs India grid architecture diagram |
| `visuals/summary.html` | Single-file offline dashboard (no external resources) |

## Reproduce it

```bash
python3 scripts/grid_compute_model.py   # writes datasets/bc_india_ai_grid_forecast_2026_2030.csv
python3 scripts/make_visuals.py         # writes visuals/*.png, *.svg, summary.html
```

Both scripts are deterministic, use no network, and need only Python 3
with `matplotlib` for the visuals. The model's self-check reconciles
14 values against the verified source tables and fails loudly on any
mismatch.

## What is deliberately NOT in this dataset

- **BC Hydro RS 1830 numeric charges.** Not verified from an official
  page. A secondary-reported blended figure exists but is an unverified
  placeholder only, so no RS 1830 cost column is included.
- **India electricity cost.** No official Indian industrial or
  data-centre tariff was verified, so no India cost column exists. Do
  not use the BC tariff as a proxy.
- **Marginal emission factors.** Only grid-average factors were
  verified.
- **Load factors other than 100%.** No official data-centre load factor
  was verified. Energy, cost, and CO₂ scale linearly with load factor
  if a sensitivity is needed.

See `ASSUMPTIONS_REGISTER.md` (N1–N12) for the full list.

## Sources

All figures are from official primary documentation, cited in full in
`SOURCES_VERIFIED.md`: BC Hydro 2025 Integrated Resource Plan and
General Service rates page; Government of British Columbia (news
releases, Clean Energy Strategy, electricity emission intensity
factors); Central Electricity Authority of India and Ministry of Power;
International Energy Agency, *Energy and AI*; Natural Resources Canada
and the Canada Energy Regulator. A small number of figures are
verified-with-caveat (reported by a named secondary source citing the
official document, where the underlying document was not opened
directly) and are labelled as such wherever they appear.

## License

Scripts are MIT. Datasets and visuals are CC-BY-4.0. See `LICENSE`.
