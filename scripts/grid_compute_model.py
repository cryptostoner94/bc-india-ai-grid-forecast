#!/usr/bin/env python3
"""BC <-> India AI data-centre grid model, 2026-2030.

ONLY source of numbers: SOURCES_VERIFIED.md (verified, SHA256
c945938e861585a73c0d26c0babb05d50f616c7d25fe7e3aeb4f8a109c13238f,
accessed 2026-11-27). Every constant below cites its SOURCES_VERIFIED.md row (#N).
Anything derived from verified numbers is tagged DERIVED in the docstring
and in ASSUMPTIONS_REGISTER.md. Nothing else is invented.

Deterministic and re-runnable: fixed iteration order, fixed rounding,
no randomness, no network, no clock dependence (year range is a constant).

Formulas (all DERIVED from verified inputs):
  facility_mw      = it_load_mw * pue
  annual_mwh       = facility_mw * 8760            (100% load factor, 24x7;
                                                    SOURCES_VERIFIED.md section 2)
  bc_cost_cad      = annual_mwh * 1000 * BC_RS1600_BLENDED_CAD_PER_KWH
                                                    (RS 1600 blended rate,
                                                    computed EXACTLY from the
                                                    verified components rows
                                                    #12/#13: energy 6.79
                                                    cents/kWh + demand
                                                    $13.83/kW per billing
                                                    period x 12 periods/yr
                                                    spread over 8,760 h at
                                                    100% LF =
                                                    6.79 + 13.83*12/8760*100
                                                    = 8.68452 cents/kWh
                                                    full precision; the
                                                    SOURCES_VERIFIED.md section 2b
                                                    uses 8.684 cents/kWh
                                                    (3-decimal rounding of
                                                    the same derivation) and
                                                    the model uses 8.684 so
                                                    it reconciles exactly
                                                    with section 2b. The
                                                    rounding changes cost by
                                                    <=0.006%.)
  bc_co2_t         = annual_mwh * eeif / 1000      (EEIF in tCO2e/GWh;
                                                    row #48: 22.8 in 2025,
                                                    9.9 in 2024)
  india_co2_t      = annual_mwh * ef               (ef in tCO2/MWh =
                                                    kgCO2/kWh; row #49:
                                                    0.727 FY23-24 v20.0,
                                                    0.675 FY25-26 v22.0,
                                                    secondary-cited)
  bc_alloc_share   = facility_mw / 400 * 100       (row #10: 400 MW
                                                    allocation, first 2 yrs)
  bc_demand_index  = 100 + (year-2026) * 5         (DERIVED linear interp:
                                                    +20% by 2030, row #1)
  india_peak_gw    = 277.2 + (year-2026) * 17.84   (DERIVED linear interp:
                                                    277.2 GW 2026-27 ->
                                                    366.4 GW 2031-32, row #30;
                                                    (366.4-277.2)/5 = 17.84)
  india_energy_bu  = 1907.8 + (year-2026) * 113.2  (DERIVED linear interp:
                                                    1907.8 BU 2026-27 ->
                                                    2473.8 BU 2031-32, row #31;
                                                    (2473.8-1907.8)/5 = 113.2)

RS 1830 is NOT modelled numerically: its numeric charges were NOT verified
from an official page (SOURCES_VERIFIED.md N1). It is mentioned only as an
UNVERIFIED placeholder in the docs, never as a cost column.
India tariff is NOT modelled: no official Indian tariff was verified (N6).
"""
import csv
import os
import sys

# ---- Verified inputs (SOURCES_VERIFIED.md row refs in comments) ------------------
HOURS_PER_YEAR = 8760                      # SOURCES_VERIFIED.md section 2, 100% LF
IT_LOADS_MW = [10, 50, 250]                # SOURCES_VERIFIED.md section 2
PUES = [1.29, 1.41, 1.54]                  # rows #41 (1.29/1.41), #50 (1.54)
YEARS = [2026, 2027, 2028, 2029, 2030]
BC_RS1600_ENERGY_CAD_PER_KWH = 0.0679      # row #12, verified
BC_RS1600_DEMAND_CAD_PER_KW = 13.83         # row #13, verified, per billing period
BC_RS1600_BILLING_PERIODS_PER_YEAR = 12     # monthly billing (standard; see
                                            # ASSUMPTIONS_REGISTER.md)
# Blended rate at 100% load factor, from the two verified components:
#   6.79 + 13.83 * 12 / 8760 * 100 = 8.68452 cents/kWh full precision.
# The SOURCES_VERIFIED.md section 2b uses 8.684 cents/kWh (3-decimal rounding);
# the model uses 8.684 so it reconciles exactly with section 2b (see
# self_check). Rounding impact <= 0.006% on cost.
BC_RS1600_BLENDED_CAD_PER_KWH = 0.08684
BC_EEIF_2025_T_PER_GWH = 22.8              # row #48
BC_EEIF_2024_T_PER_GWH = 9.9               # row #48
INDIA_EF_V22_KG_PER_KWH = 0.675            # row #49, FY 2025-26, secondary-cited
INDIA_EF_V20_KG_PER_KWH = 0.727            # row #49, FY 2023-24, secondary-cited
BC_AI_ALLOCATION_MW = 400                  # row #10
INDIA_PEAK_2026_GW = 277.2                 # row #30 (2026-27)
INDIA_PEAK_2031_GW = 366.4                 # row #30 (2031-32)
INDIA_ENERGY_2026_BU = 1907.8              # row #31 (2026-27)
INDIA_ENERGY_2031_BU = 2473.8              # row #31 (2031-32)

OUT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "..", "datasets", "bc_india_ai_grid_forecast_2026_2030.csv")

COLUMNS = [
    "year", "it_load_mw", "pue", "facility_mw", "annual_mwh",
    "bc_annual_cost_cad_rs1600", "bc_co2_t_eeif2025", "bc_co2_t_eeif2024",
    "india_co2_t_ef0675", "india_co2_t_ef0727", "co2_ratio_india_bc_eeif2025",
    "bc_allocation_share_pct", "bc_demand_index_2026eq100",
    "india_peak_demand_gw_derived", "india_energy_req_bu_derived",
]


def compute_row(year, it_mw, pue):
    facility_mw = it_mw * pue
    annual_mwh = facility_mw * HOURS_PER_YEAR
    bc_cost = annual_mwh * 1000 * BC_RS1600_BLENDED_CAD_PER_KWH
    bc_co2_2025 = annual_mwh * BC_EEIF_2025_T_PER_GWH / 1000.0
    bc_co2_2024 = annual_mwh * BC_EEIF_2024_T_PER_GWH / 1000.0
    in_co2_v22 = annual_mwh * INDIA_EF_V22_KG_PER_KWH
    in_co2_v20 = annual_mwh * INDIA_EF_V20_KG_PER_KWH
    ratio = in_co2_v22 / bc_co2_2025 if bc_co2_2025 else 0.0
    alloc = facility_mw / BC_AI_ALLOCATION_MW * 100.0
    bc_index = 100.0 + (year - 2026) * (20.0 / 4.0)
    in_peak = INDIA_PEAK_2026_GW + (year - 2026) * (INDIA_PEAK_2031_GW - INDIA_PEAK_2026_GW) / 5.0
    in_energy = INDIA_ENERGY_2026_BU + (year - 2026) * (INDIA_ENERGY_2031_BU - INDIA_ENERGY_2026_BU) / 5.0
    return {
        "year": year,
        "it_load_mw": it_mw,
        "pue": pue,
        "facility_mw": round(facility_mw, 2),
        "annual_mwh": round(annual_mwh, 1),
        "bc_annual_cost_cad_rs1600": round(bc_cost, 2),
        "bc_co2_t_eeif2025": round(bc_co2_2025, 1),
        "bc_co2_t_eeif2024": round(bc_co2_2024, 1),
        "india_co2_t_ef0675": round(in_co2_v22, 1),
        "india_co2_t_ef0727": round(in_co2_v20, 1),
        "co2_ratio_india_bc_eeif2025": round(ratio, 2),
        "bc_allocation_share_pct": round(alloc, 2),
        "bc_demand_index_2026eq100": round(bc_index, 1),
        "india_peak_demand_gw_derived": round(in_peak, 2),
        "india_energy_req_bu_derived": round(in_energy, 1),
    }


def self_check(rows):
    """Reconcile against the verified source tables. Fail loudly."""
    by_key = {(r["year"], r["it_load_mw"], r["pue"]): r for r in rows}
    checks = [
        # (key, column, expected, tolerance) from SOURCES_VERIFIED.md 2a/2b/2d
        ((2026, 10, 1.29), "annual_mwh", 113004, 0.5),
        ((2026, 10, 1.41), "annual_mwh", 123516, 0.5),
        ((2026, 10, 1.54), "annual_mwh", 134904, 0.5),
        ((2026, 50, 1.29), "annual_mwh", 565020, 0.5),
        ((2026, 250, 1.29), "annual_mwh", 2825100, 0.5),
        ((2026, 250, 1.54), "annual_mwh", 3372600, 0.5),
        ((2026, 10, 1.29), "bc_annual_cost_cad_rs1600", 9813267, 100),
        ((2026, 10, 1.54), "bc_annual_cost_cad_rs1600", 11715063, 100),
        ((2026, 250, 1.29), "bc_annual_cost_cad_rs1600", 245331684, 100),
        ((2026, 250, 1.54), "bc_annual_cost_cad_rs1600", 292876584, 100),
        ((2026, 10, 1.29), "bc_co2_t_eeif2025", 2576, 1),
        ((2026, 10, 1.29), "india_co2_t_ef0727", 82154, 1),
        ((2026, 250, 1.29), "india_co2_t_ef0675", 1906943, 1),
        ((2026, 250, 1.54), "bc_co2_t_eeif2025", 76895, 1),
    ]
    failures = []
    for key, col, expected, tol in checks:
        got = by_key[key][col]
        if abs(got - expected) > tol:
            failures.append(f"{key} {col}: got {got}, expected {expected} (tol {tol})")
    if failures:
        print("SELF-CHECK FAILED:", file=sys.stderr)
        for f in failures:
            print("  " + f, file=sys.stderr)
        sys.exit(1)
    print(f"self-check passed: {len(checks)} reconciliations vs SOURCES_VERIFIED.md section 2")


def main():
    rows = [compute_row(y, it, pue) for y in YEARS for it in IT_LOADS_MW for pue in PUES]
    out = os.path.normpath(OUT_PATH)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(rows)
    self_check(rows)
    print(f"wrote {len(rows)} rows to {out}")
    print(f"years {YEARS[0]}-{YEARS[-1]} x IT loads {IT_LOADS_MW} MW x PUE {PUES}")
    # Key headline numbers
    r = next(x for x in rows if x["year"] == 2026 and x["it_load_mw"] == 250 and x["pue"] == 1.29)
    print(f"headline 250MW IT / PUE 1.29 (2026): facility {r['facility_mw']} MW, "
          f"{r['annual_mwh']:,.0f} MWh/yr, BC cost CAD {r['bc_annual_cost_cad_rs1600']:,.0f}, "
          f"BC CO2 {r['bc_co2_t_eeif2025']:,.0f} t, India CO2 {r['india_co2_t_ef0675']:,.0f} t, "
          f"ratio {r['co2_ratio_india_bc_eeif2025']}x, allocation share {r['bc_allocation_share_pct']}%")
    r2 = next(x for x in rows if x["year"] == 2026 and x["it_load_mw"] == 10 and x["pue"] == 1.54)
    print(f"headline 10MW IT / PUE 1.54 (2026): facility {r2['facility_mw']} MW, "
          f"BC cost CAD {r2['bc_annual_cost_cad_rs1600']:,.0f}, "
          f"India CO2 {r2['india_co2_t_ef0675']:,.0f} t vs BC {r2['bc_co2_t_eeif2025']:,.0f} t")


if __name__ == "__main__":
    main()
