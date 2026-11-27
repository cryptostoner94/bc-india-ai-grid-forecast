#!/usr/bin/env python3
"""Offline visuals for the BC–India AI grid forecast.

Reads ONLY datasets/bc_india_ai_grid_forecast_2026_2030.csv (45 rows, verified
numbers) plus the verified context figures hard-coded below with their
SOURCES_VERIFIED.md row refs. No network, no CDNs, no external assets.
Outputs: grid_bottleneck_forecast.png/.svg, pue_tco_comparison.png/.svg,
architecture.svg, summary.html (inline CSS/SVG only, zero external links;
source URLs appear ONLY as plain-text citations, never as hrefs).
"""
import csv
import os
import xml.etree.ElementTree as ET

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.abspath(__file__))
VIS = os.path.join(BASE, "..", "visuals")
CSV = os.path.join(BASE, "..", "datasets", "bc_india_ai_grid_forecast_2026_2030.csv")

# Verified context figures (SOURCES_VERIFIED.md rows in comments)
BC_ALLOCATION_MW = 400          # row #10
BC_DEMAND_2030_PCT = 20         # row #1
SITE_C_MW = 1100                # row #4
IEA_TWH_2024 = 415              # row #36
IEA_TWH_2030 = 945              # row #37
INDIA_TOTAL_MW = 532740         # row #19
BC_EEIF_2025 = 22.8             # row #48
INDIA_EF = 0.675                # row #49 (secondary-cited)

plt.rcParams.update({"font.size": 10, "axes.grid": True,
                     "grid.alpha": 0.3, "figure.dpi": 150})


def load():
    with open(CSV, newline="") as f:
        return list(csv.DictReader(f))


def chart_bottleneck(rows):
    r2026 = [r for r in rows if r["year"] == "2026"]
    it_loads = [10, 50, 250]
    pues = [1.29, 1.41, 1.54]
    colors = {"1.29": "#2e7d32", "1.41": "#f9a825", "1.54": "#c62828"}
    fig, ax = plt.subplots(figsize=(9, 5))
    x = range(len(it_loads))
    w = 0.25
    for i, pue in enumerate(pues):
        vals = [float(next(r for r in r2026 if int(r["it_load_mw"]) == it and float(r["pue"]) == pue)["facility_mw"]) for it in it_loads]
        bars = ax.bar([xi + (i - 1) * w for xi in x], vals, w, label=f"PUE {pue}", color=colors[str(pue)])
        for b, v in zip(bars, vals):
            ax.text(b.get_x() + b.get_width() / 2, v + 8, f"{v:.1f}", ha="center", fontsize=8)
    ax.axhline(BC_ALLOCATION_MW, color="#1565c0", linestyle="--", linewidth=1.5,
               label=f"BC AI/data-centre allocation: {BC_ALLOCATION_MW} MW (first 2 yrs)")
    ax.set_xticks(list(x))
    ax.set_xticklabels([f"{it} MW IT" for it in it_loads])
    ax.set_ylabel("Facility grid draw (MW)")
    ax.set_title("Facility grid draw vs BC 400 MW AI/data-centre allocation (2026, 100% load factor)")
    ax.legend(fontsize=8)
    ax.set_ylim(0, 460)
    fig.tight_layout()
    for ext in ("png", "svg"):
        fig.savefig(os.path.join(VIS, f"grid_bottleneck_forecast.{ext}"))
    plt.close(fig)


def chart_pue_tco(rows):
    r2026 = [r for r in rows if r["year"] == "2026"]
    it_loads = [10, 50, 250]
    pues = [1.29, 1.41, 1.54]
    colors = {"1.29": "#2e7d32", "1.41": "#f9a825", "1.54": "#c62828"}
    fig, ax = plt.subplots(figsize=(9, 5))
    x = range(len(it_loads))
    w = 0.25
    for i, pue in enumerate(pues):
        vals = [float(next(r for r in r2026 if int(r["it_load_mw"]) == it and float(r["pue"]) == pue)["bc_annual_cost_cad_rs1600"]) / 1e6 for it in it_loads]
        bars = ax.bar([xi + (i - 1) * w for xi in x], vals, w, label=f"PUE {pue}", color=colors[str(pue)])
        for b, v in zip(bars, vals):
            ax.text(b.get_x() + b.get_width() / 2, v * 1.08, f"${v:,.0f}M", ha="center", fontsize=8)
    ax.set_yscale("log")
    ax.set_xticks(list(x))
    ax.set_xticklabels([f"{it} MW IT" for it in it_loads])
    ax.set_ylabel("BC annual electricity cost (CAD million, log scale)")
    ax.set_title("BC annual cost at verified RS 1600 (8.684 cents/kWh blended) by PUE — 2026")
    ax.legend(fontsize=8)
    fig.tight_layout()
    for ext in ("png", "svg"):
        fig.savefig(os.path.join(VIS, f"pue_tco_comparison.{ext}"))
    plt.close(fig)


def architecture_svg():
    svg = """<svg xmlns="http://www.w3.org/2000/svg" width="960" height="560" viewBox="0 0 960 560">
<rect width="960" height="560" fill="#ffffff"/>
<text x="480" y="30" text-anchor="middle" font-family="sans-serif" font-size="20" font-weight="bold">BC clean hydro vs India peak-load / solar+BESS / thermal grid — AI data-centre architecture</text>
<rect x="40" y="70" width="380" height="200" fill="#e8f5e9" stroke="#2e7d32" stroke-width="2"/>
<text x="230" y="95" text-anchor="middle" font-family="sans-serif" font-size="15" font-weight="bold">BC HYDRO GRID — clean hydro baseload</text>
<text x="60" y="125" font-family="sans-serif" font-size="13">Hydro 87.1% of generation (48.8 TWh, 2023)</text>
<text x="60" y="148" font-family="sans-serif" font-size="13">97.2% renewable; 98% clean overall</text>
<text x="60" y="171" font-family="sans-serif" font-size="13">Site C: 1,100 MW / 5,100 GWh per year</text>
<text x="60" y="194" font-family="sans-serif" font-size="13">Grid factor 2025: 22.8 tCO2e/GWh</text>
<text x="60" y="217" font-family="sans-serif" font-size="13">Demand +20% by 2030; peak +44% by 2050</text>
<text x="60" y="240" font-family="sans-serif" font-size="13" font-weight="bold">AI allocation: up to 400 MW, first 2 years</text>
<rect x="540" y="70" width="380" height="200" fill="#fff3e0" stroke="#e65100" stroke-width="2"/>
<text x="730" y="95" text-anchor="middle" font-family="sans-serif" font-size="15" font-weight="bold">INDIA GRID — peak-load / solar+BESS / thermal</text>
<text x="560" y="125" font-family="sans-serif" font-size="13">Total capacity 532,740 MW (31 Mar 2026)</text>
<text x="560" y="148" font-family="sans-serif" font-size="13">Coal 41.7% · Solar 28.2% · Wind 10.5% · Hydro 9.7%</text>
<text x="560" y="171" font-family="sans-serif" font-size="13">Non-fossil 53.2%; 68.4% by 2031-32 (NEP)</text>
<text x="560" y="194" font-family="sans-serif" font-size="13">Peak 366.4 GW by 2031-32; energy 2,473.8 BU</text>
<text x="560" y="217" font-family="sans-serif" font-size="13">Grid factor FY25-26: 0.675 kgCO2/kWh</text>
<text x="560" y="240" font-family="sans-serif" font-size="13">Data-centre demand ~17 GW by 2031-32 (CEA, secondary)</text>
<rect x="330" y="320" width="300" height="90" fill="#e3f2fd" stroke="#1565c0" stroke-width="2"/>
<text x="480" y="348" text-anchor="middle" font-family="sans-serif" font-size="15" font-weight="bold">AI DATA CENTRE</text>
<text x="480" y="372" text-anchor="middle" font-family="sans-serif" font-size="13">IT load 10 / 50 / 250 MW · PUE 1.29 / 1.41 / 1.54</text>
<text x="480" y="396" text-anchor="middle" font-family="sans-serif" font-size="13">250 MW IT at PUE 1.29 = 322.5 MW grid draw</text>
<line x1="230" y1="270" x2="400" y2="320" stroke="#2e7d32" stroke-width="2"/>
<line x1="730" y1="270" x2="560" y2="320" stroke="#e65100" stroke-width="2"/>
<rect x="40" y="450" width="880" height="80" fill="#fce4ec" stroke="#c62828" stroke-width="2"/>
<text x="480" y="475" text-anchor="middle" font-family="sans-serif" font-size="14" font-weight="bold">Bottlenecks: interconnection queues · transformers · cooling water · BC allocation rationed (400 MW)</text>
<text x="480" y="500" text-anchor="middle" font-family="sans-serif" font-size="13">Same AI load emits ~30x more CO2 on the India grid average than on the BC grid average (0.675 vs 0.0228 kg/kWh)</text>
<text x="480" y="545" text-anchor="middle" font-family="sans-serif" font-size="11">All figures verified in SOURCES_VERIFIED.md (accessed 2026-11-27). RS 1830 numeric charges NOT verified — not shown as cost.</text>
</svg>
"""
    path = os.path.join(VIS, "architecture.svg")
    with open(path, "w") as f:
        f.write(svg)
    ET.parse(path)  # validate well-formed XML
    return path


def summary_html(rows):
    r2026 = sorted([r for r in rows if r["year"] == "2026"], key=lambda r: (int(r["it_load_mw"]), float(r["pue"])))
    rows_html = "".join(
        f"<tr><td>{r['it_load_mw']}</td><td>{r['pue']}</td><td>{float(r['facility_mw']):.1f}</td>"
        f"<td>{float(r['annual_mwh']):,.0f}</td><td>${float(r['bc_annual_cost_cad_rs1600']):,.0f}</td>"
        f"<td>{float(r['bc_co2_t_eeif2025']):,.0f}</td><td>{float(r['india_co2_t_ef0675']):,.0f}</td>"
        f"<td>{float(r['co2_ratio_india_bc_eeif2025']):.2f}x</td><td>{float(r['bc_allocation_share_pct']):.2f}%</td></tr>"
        for r in r2026)
    html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>BC-India AI Grid Forecast 2026-2030 — Summary</title>
<style>body{{font-family:sans-serif;max-width:1000px;margin:2em auto;padding:0 1em;color:#111}}
table{{border-collapse:collapse;width:100%}}th,td{{border:1px solid #999;padding:4px 8px;text-align:right}}
th{{background:#e3f2fd}}td:first-child,th:first-child{{text-align:left}}
h1{{font-size:1.4em}}h2{{font-size:1.1em;margin-top:1.5em}}.note{{background:#fff8e1;border:1px solid #f9a825;padding:0.8em}}
code{{background:#f5f5f5;padding:0 3px}}ul{{line-height:1.5}}</style></head>
<body>
<h1>BC &lt;-&gt; India AI-Compute Grid Forecast 2026-2030 — Summary</h1>
<p>Offline dashboard. All numbers from <code>datasets/bc_india_ai_grid_forecast_2026_2030.csv</code>
(45 rows: 5 years x 3 IT loads x 3 PUE scenarios), sourced only from verified official figures in
<code>SOURCES_VERIFIED.md</code> (accessed 2026-11-27). No external resources are loaded by this page.</p>
<h2>Key facts (verified)</h2>
<ul>
<li>BC Hydro RS 1600: 6.79 cents/kWh + $13.83/kW per billing period; blended 8.684 cents/kWh at 100% load factor.</li>
<li>BC AI / data-centre allocation: up to {BC_ALLOCATION_MW} MW in the first two years. A 250 MW IT load at PUE 1.29 draws 322.5 MW — 80.62% of it.</li>
<li>BC demand +{BC_DEMAND_2030_PCT}% by 2030, +50% by 2050; peak +44% by 2050. Site C: {SITE_C_MW} MW / 5,100 GWh per year.</li>
<li>India total capacity {INDIA_TOTAL_MW:,} MW (31 Mar 2026); coal 41.7%, solar 28.2%, wind 10.5%, hydro 9.7%, nuclear 1.6%; non-fossil 53.2%.</li>
<li>IEA: global data-centre electricity {IEA_TWH_2024} TWh (2024) to ~{IEA_TWH_2030} TWh (2030); PUE 1.41 to 1.29.</li>
<li>Same AI load emits ~30x more CO2 on the India grid average (0.675 kg/kWh) than on the BC grid average (22.8 tCO2e/GWh = 0.0228 kg/kWh).</li>
</ul>
<h2>2026 results (100% load factor)</h2>
<table><tr><th>IT load (MW)</th><th>PUE</th><th>Facility (MW)</th><th>Annual (MWh)</th><th>BC cost CAD/yr (RS 1600)</th><th>BC CO2 (t/yr, 2025 EEIF)</th><th>India CO2 (t/yr, 0.675)</th><th>CO2 ratio</th><th>% of 400 MW allocation</th></tr>
{rows_html}</table>
<div class="note"><strong>Not verified — not modelled:</strong> BC Hydro RS 1830 numeric charges (secondary-reported 6.58 cents/kWh blended is an unverified placeholder only); India electricity tariff (no official schedule found); marginal emission factors; interconnection-queue totals; data-centre load factor other than 100%. See <code>ASSUMPTIONS_REGISTER.md</code> (items N1-N12).</div>
<h2>Source citations (plain text — no links)</h2>
<ul>
<li>BC Hydro General service rates page: app.bchydro.com/accounts-billing/rates-energy-use/electricity-rates/non-residential-rates/general-service-rates.html</li>
<li>BC Hydro 2025 IRP summary: bchydro.com/toolbar/about/strategies-plans-regulatory/supply-operations/long-term-electricity-planning/integrated-resource-plan.html</li>
<li>Government of BC news release 30 Jan 2026: archive.news.gov.bc.ca/releases/news_releases_2024-2028/2026ECS0005-000095.htm</li>
<li>Government of BC EEIF page: www2.gov.bc.ca/gov/content/environment/climate-change/data/electricity</li>
<li>Ministry of Power (India) Power Sector at a Glance: powermin.gov.in/static/uploads/2026/05/79a76e18613c2bfed12b37f426da5c39.pdf</li>
<li>CEA NEP 2022-32 via PIB: pib.gov.in/PressReleaseIframePage.aspx?PRID=1928750&amp;reg=3&amp;lang=1</li>
<li>IEA Energy and AI: iea.org/reports/energy-and-ai</li>
<li>CEA CO2 Baseline Database: cea.nic.in (secondary-cited)</li>
</ul>
<p>Generated 2026-11-27 by scripts/make_visuals.py from the verified CSV. Chart files: grid_bottleneck_forecast.png/.svg, pue_tco_comparison.png/.svg, architecture.svg.</p>
</body></html>
"""
    path = os.path.join(VIS, "summary.html")
    with open(path, "w") as f:
        f.write(html)
    return path


def main():
    os.makedirs(VIS, exist_ok=True)
    rows = load()
    assert len(rows) == 45, f"expected 45 rows, got {len(rows)}"
    chart_bottleneck(rows)
    chart_pue_tco(rows)
    arch = architecture_svg()
    summ = summary_html(rows)
    print(f"wrote visuals from {len(rows)} CSV rows")
    for name in ("grid_bottleneck_forecast.png", "grid_bottleneck_forecast.svg",
                 "pue_tco_comparison.png", "pue_tco_comparison.svg",
                 "architecture.svg", "summary.html"):
        p = os.path.join(VIS, name)
        print(f"{name}: {os.path.getsize(p)} bytes")


if __name__ == "__main__":
    main()
