#!/usr/bin/env python3
"""Generate the infographic for K-Stock Brief #32 (2 January 2027).

Korea's 2026 exports top $1 trillion while December memory fixed prices fall.

  Panel 1 - 2026 annual exports $1,193.1bn (2024 $683.6bn; 2025 $709.3bn);
      imports $788.3bn; trade surplus $404.8bn (prior record $95.2bn in
      2017); trade $1,981.4bn. December exports $141.30bn (+103.3%),
      imports $79.72bn (+39.0%), surplus $61.58bn; December semiconductors
      $74.45bn (+258.5%, 52.7% of exports), computers $10.67bn (+421.9%).
      Source: MOTIR, 1 Jan 2027.
  Panel 2 - Monthly semiconductor exports: Sep $60.3bn, Nov $63.0bn,
      Dec $74.45bn (MOTIR top-3 months). Monthly memory fixed contract
      prices, Aug-Dec 2026 (DRAMeXchange via MOTIR): DDR5 16Gb 46.5, 48.0,
      50.0, 51.0, 46.0; NAND 128Gb 30.5, 30.6, 30.6, 28.2, 24.3.
  Panel 3 - December contract detail and the 1Q27 forecasts: DDR4 8Gb $28
      flat; DDR5 16Gb chip $46 (-9.8%); DDR4 8GB module $170 flat; DDR5
      16GB module $280 flat; 128Gb MLC NAND $24.25 (-13.92% from $28.17;
      -20.8% from $30.61 in October). PC DRAM inventory 7-10 weeks to
      12-15 weeks. TrendForce 29 Dec: 1Q27 conventional DRAM +3-8%, NAND
      -3-8%, enterprise SSD flat; 31 Dec: PC DRAM 0-5% (from 3-8%), 2Q27
      0-5%, 2H27 flat.
  Panel 4 - Dates: 30 Dec KOSPI 5,177.80 (-1.16%, +22.9% 2026), KOSDAQ
      779.11 (+2.27%, -15.8%); 31 Dec US S&P 500 7,265.61 (-0.90%, +6.1%
      2026), Nasdaq 24,493.17 (-0.96%), 10-year Treasury 5.21%; China fab
      annual tool licences expired 31 Dec with no 2027 approval public as
      of the morning of 2 Jan; S.6088 law without signature; 4 Jan first
      KRX session 10:00 KST; 8 Jan Samsung Electronics 4Q preliminary
      expected (consensus OP about KRW 127.8tn vs 3Q26's KRW 107.44tn).
"""

import textwrap
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

OUT = Path(__file__).resolve().parent.parent / "assets" / "images"
OUT.mkdir(parents=True, exist_ok=True)

INK = "#101c28"
INK_SOFT = "#33414f"
MUTED = "#66727e"
PAPER = "#f7f5f0"
LINE = "#e2dcd1"
NAVY = "#0f1d2e"
GREY = "#9aa7b5"
ACCENT = "#b3122f"
TEAL = "#1f5f6b"
AMBER = "#a5670a"
CARD = "#fbfaf6"

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "text.color": INK,
        "axes.edgecolor": LINE,
        "axes.labelcolor": INK_SOFT,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "figure.facecolor": PAPER,
        "savefig.facecolor": PAPER,
        "text.parse_math": False,
    }
)

MINUS = "\u2212"
WON = "\u20a9"
PLUS = "+"


def bare(ax) -> None:
    ax.set_facecolor("none")
    for side in ("top", "right", "left", "bottom"):
        ax.spines[side].set_visible(False)


def text_axis(fig, spec):
    ax = fig.add_subplot(spec)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xticks([])
    ax.set_yticks([])
    bare(ax)
    return ax


def panel_title(ax, number: str, title: str, note: str = "") -> None:
    ax.text(0.0, 1.15, number, transform=ax.transAxes, fontsize=11,
            color=ACCENT, fontweight="bold", va="bottom")
    ax.text(0.045, 1.15, title, transform=ax.transAxes, fontsize=11.4,
            color=INK, fontweight="bold", va="bottom")
    if note:
        ax.text(0.0, 1.045, note, transform=ax.transAxes, fontsize=8.1,
                color=MUTED, va="bottom")


def panel_exports(fig, spec) -> None:
    wrap = text_axis(fig, spec)
    inner = spec.subgridspec(2, 1, height_ratios=[1.60, 1.00], hspace=0.60)
    ax = fig.add_subplot(inner[0])
    ax3 = text_axis(fig, inner[1])

    values = [683.6, 709.3, 1193.1]
    colours = [GREY, NAVY, ACCENT]
    for i, (val, col) in enumerate(zip(values, colours)):
        ax.bar(i, val, width=0.56, color=col, alpha=0.94, edgecolor=PAPER,
               linewidth=0.8, zorder=3)
        if i == 2:
            ax.text(i, val - 70, f"${val:,.1f}bn", ha="center", va="top",
                    fontsize=9.2, color="white", fontweight="bold")
        else:
            ax.text(i, val + 26, f"${val:,.1f}bn", ha="center", va="bottom",
                    fontsize=8.4, color=INK, fontweight="bold")
    ax.set_xticks(range(3))
    ax.set_xticklabels(["2024", "2025", "2026"], fontsize=8.4, color=INK)
    ax.set_xlim(-0.6, 2.95)
    ax.set_ylim(0, 1480)
    ax.set_yticks([0, 400, 800, 1200])
    ax.set_yticklabels(["0", "400", "800", "1,200"], fontsize=7.0)
    ax.tick_params(axis="both", length=0, pad=4)
    ax.grid(axis="y", color=LINE, lw=0.55, zorder=0)
    bare(ax)
    ax.set_title("Annual exports, $bn  (2026: $1,193.1bn, +68.2%)",
                 loc="left", fontsize=7.5, color=INK_SOFT, pad=5)
    ax.text(1.33, 1400, "first year above $1tn", ha="left", va="center",
            fontsize=7.2, color=ACCENT)
    ax.text(1.33, 1310, "+$483.8bn vs 2025", ha="left", va="center",
            fontsize=6.9, color=INK_SOFT)

    dec = ("December: exports $141.30bn (+103.3%), a monthly record. Semiconductors $74.45bn "
           "(+258.5%), 52.7% of the month; computers $10.67bn (+421.9%).")
    notes = [
        "Imports $788.3bn (+24.7%); trade surplus $404.8bn (2017 record: $95.2bn); trade $1,981.4bn.",
        "Daily exports $4.44bn (+67.9%). Fourth-largest exporter of 2026, after China, the US and Germany.",
        "19 straight months of growth since June 2025; $1tn passed on 19 November; 17 of 20 items rose, nine at records.",
        "2026 semiconductors $534.2bn (+208.1%): 44.8% of exports (24.4% in 2025) and 74.6% of the increase.",
    ]
    lines = textwrap.wrap(dec, width=92)
    for nt in notes:
        lines += textwrap.wrap(nt, width=98)
    ax3.text(0.0, 0.99, "\n".join(lines[:2]),
             transform=ax3.transAxes, fontsize=7.0, color=INK, va="top", ha="left",
             linespacing=1.42)
    ax3.text(0.0, 0.66, "\n".join(lines[2:]),
             transform=ax3.transAxes, fontsize=6.6, color=INK_SOFT, va="top", ha="left",
             linespacing=1.45)

    panel_title(wrap, "1", "2026 exports: $1.1931tn, first above $1 trillion",
                "Ministry of Trade, Industry and Resources (MOTIR), 'December and full-year 2026 trade trends', 1 January 2027.")


def panel_paradox(fig, spec) -> None:
    wrap = text_axis(fig, spec)
    inner = spec.subgridspec(2, 1, height_ratios=[1.62, 0.88], hspace=0.52)
    charts = inner[0].subgridspec(1, 2, width_ratios=[0.88, 1.22], wspace=0.36)
    ax_l = fig.add_subplot(charts[0])
    ax_r = fig.add_subplot(charts[1])
    ax_t = text_axis(fig, inner[1])

    months = ["Sep", "Nov", "Dec"]
    vals = [60.3, 63.0, 74.45]
    cols = [NAVY, NAVY, ACCENT]
    for i, (m, v, c) in enumerate(zip(months, vals, cols)):
        ax_l.bar(i, v, width=0.58, color=c, alpha=0.94, edgecolor=PAPER,
                 linewidth=0.8, zorder=3)
        ax_l.text(i, v + 1.8, f"${v:.2f}bn" if m == "Dec" else f"${v:.1f}bn",
                  ha="center", va="bottom", fontsize=7.7,
                  color=ACCENT if m == "Dec" else INK, fontweight="bold")
    ax_l.set_xticks(range(3))
    ax_l.set_xticklabels(months, fontsize=8.0, color=INK)
    ax_l.set_ylim(0, 98)
    ax_l.set_yticks([0, 30, 60])
    ax_l.set_yticklabels(["0", "30", "60"], fontsize=6.6)
    ax_l.tick_params(axis="both", length=0, pad=3)
    ax_l.grid(axis="y", color=LINE, lw=0.55, zorder=0)
    bare(ax_l)
    ax_l.set_title("Semiconductor exports, $bn (top 3 months of 2026)",
                   loc="left", fontsize=7.4, color=INK_SOFT, pad=5)
    ax_l.text(2, 86, "+258.5% YoY", ha="center", va="bottom", fontsize=7.0,
              color=ACCENT, fontweight="bold")

    xs = list(range(5))
    ddr5 = [46.5, 48.0, 50.0, 51.0, 46.0]
    nand = [30.5, 30.6, 30.6, 28.2, 24.3]
    ax_r.plot(xs, ddr5, color=ACCENT, lw=2.0, marker="o", markersize=4.0,
              zorder=4, label="DDR5 16Gb chip")
    ax_r.plot(xs, nand, color=TEAL, lw=2.0, marker="s", markersize=3.6,
              zorder=4, label="NAND 128Gb MLC")
    for i in range(4):
        ax_r.text(i, ddr5[i] + 2.3, f"${ddr5[i]:.1f}", ha="center", va="bottom",
                  fontsize=6.4, color=INK_SOFT)
    for i in range(4):
        ax_r.text(i, nand[i] - 2.5, f"${nand[i]:.1f}", ha="center", va="top",
                  fontsize=6.4, color=INK_SOFT)
    ax_r.text(4.13, 46.6, "DDR5 16Gb", ha="left", va="center", fontsize=6.4,
              color=ACCENT, fontweight="bold")
    ax_r.text(4.13, 44.8, "$46.0", ha="left", va="center", fontsize=6.4,
              color=ACCENT)
    ax_r.text(4.13, 24.9, "NAND 128Gb", ha="left", va="center", fontsize=6.4,
              color=TEAL, fontweight="bold")
    ax_r.text(4.13, 23.1, "$24.3", ha="left", va="center", fontsize=6.4,
              color=TEAL)
    ax_r.annotate(MINUS + "9.8%", xy=(3.94, 47.2), xytext=(3.10, 41.0),
                  fontsize=7.0, color=ACCENT, fontweight="bold",
                  arrowprops=dict(arrowstyle="->", color=ACCENT, lw=0.9))
    ax_r.annotate(MINUS + "13.8%", xy=(3.94, 24.9), xytext=(2.70, 17.6),
                  fontsize=7.0, color=TEAL, fontweight="bold",
                  arrowprops=dict(arrowstyle="->", color=TEAL, lw=0.9))
    ax_r.set_xticks(xs)
    ax_r.set_xticklabels(["Aug", "Sep", "Oct", "Nov", "Dec"], fontsize=7.6, color=INK)
    ax_r.set_xlim(-0.35, 5.25)
    ax_r.set_ylim(15, 60)
    ax_r.set_yticks([20, 30, 40, 50])
    ax_r.set_yticklabels(["$20", "$30", "$40", "$50"], fontsize=6.4)
    ax_r.tick_params(axis="both", length=0, pad=3)
    ax_r.grid(axis="y", color=LINE, lw=0.55, zorder=0)
    bare(ax_r)
    ax_r.set_title("Memory fixed contract price, $ per unit (MOTIR series)",
                   loc="left", fontsize=7.4, color=INK_SOFT, pad=5)

    ax_t.text(0.0, 0.99,
              "\n".join(textwrap.wrap("Chip exports rose on year-end shipment concentration and AI demand; the fixed-price footnote in the same release fell:", width=90)),
              transform=ax_t.transAxes, fontsize=6.9, color=INK, va="top", ha="left",
              linespacing=1.38)
    bullets = [
        "·  DDR5 16Gb chip: $51.0 (Nov) to $46.0 (Dec), " + MINUS + "9.8%; up from $4.6 in April 2025 (11x).",
        "·  NAND 128Gb MLC: $28.2 to $24.3, " + MINUS + "13.8% (DRAMeXchange: $28.17 to $24.25, " + MINUS + "13.92%).",
        "·  DDR4 8Gb $28 flat; 16GB DDR5 module $280 flat (Q4 talks closed in Oct-Nov).",
        "·  4Q26 averages (MOTIR): DDR5 16Gb $49.0, NAND 128Gb $27.7 (peak months included).",
    ]
    ax_t.text(0.0, 0.60, "\n".join(bullets),
              transform=ax_t.transAxes, fontsize=6.4, color=INK_SOFT, va="top", ha="left",
              linespacing=1.50)

    panel_title(wrap, "2", "The same release: chip exports at a record, fixed prices down",
                "MOTIR (1 Jan 2027) and DRAMeXchange via Yonhap (31 Dec 2026).")


def panel_why(ax) -> None:
    rows = [
        (ACCENT, "PC MAKERS' DRAM INVENTORY: 7-10 WEEKS TO 12-15 WEEKS",
         "Weak notebook shipments left PC makers with 12-15 weeks of DRAM in December (7-10 weeks at the start of 4Q26). OEMs are negotiating 2027 purchase cuts.",
         "TrendForce via Yonhap and Seoul Economic Daily, 31 Dec 2026 - 1 Jan 2027"),
        (NAVY, "CHIP vs MODULE: THE Q4 PRICE WAS ALREADY FIXED",
         "The 16GB DDR5 module held at $280: Q4 talks closed in Oct-Nov and December had few new deals. The DDR5 16Gb chip sold to module makers fell 9.8%.",
         "TrendForce / DRAMeXchange via Yonhap, 31 December 2026"),
        (NAVY, "BUYERS SWITCH TO CHEAPER MEMORY; SPOT FALLS BELOW CONTRACT",
         "TrendForce sees 20-25m PCs in 2027 using reballed DDR4; some Chinese ODMs propose phone LPDDR for PCs ($1.5-1.6/Gb vs $2.1-2.2). DDR5 spot: $59.43 (1 Dec) to $47.73 (31 Dec).",
         "TrendForce; Seoul Economic Daily, 1 January 2027; DRAMeXchange spot series"),
        (AMBER, "NAND: MLC CUSTOMERS HAVE ALREADY LEFT",
         "128Gb MLC fell 7.97% in November and 13.92% in December (-20.8% from October), after 21 months of gains, as buyers moved to SLC/TLC and network-equipment orders were cut.",
         "TrendForce via Yonhap, Edaily and BigGo, 31 December 2026"),
        (AMBER, "FORECASTS CUT FOR 1Q27 - BUT ONLY THE COMMODITY CORNER SO FAR",
         "TrendForce, 29 Dec: 1Q27 conventional DRAM +3-8% (from +10-15%), NAND -3-8%, enterprise SSD flat. On 31 Dec it cut PC DRAM to 0-5% for 1Q27 and 2Q27, flat in 2H27.",
         "TrendForce press releases, 29 and 31 December 2026"),
        (GREY, "NOT IN THE TABLE: HBM, SERVER DRAM AND LPDDR",
         "HBM stays short and DRAM makers are shifting wafers to it; server DRAM and phone LPDDR still rise. Goldman Sachs AM cut memory exposure for 2027, expecting capacity to nearly double in 2-3 years.",
         "TrendForce, 29 and 31 December 2026; Goldman Sachs AM 2027 outlook, 2 December 2026"),
    ]
    x0, x1 = 0.0, 0.995
    top = 0.992
    height = 0.158
    gap = 0.008
    for i, (colour, tag, body, src) in enumerate(rows):
        y = top - (i + 1) * height - i * gap
        ax.add_patch(FancyBboxPatch((x0, y), x1 - x0, height,
                                    boxstyle="round,pad=0.0,rounding_size=0.010",
                                    linewidth=0.8, edgecolor=LINE, facecolor=CARD, zorder=1))
        ax.add_patch(Rectangle((x0 + 0.008, y), 0.010, height, facecolor=colour,
                               edgecolor="none", zorder=2))
        ax.text(0.030, y + height - 0.013, tag, fontsize=6.6, color=colour,
                fontweight="bold", va="top", ha="left")
        wrapped = "\n".join(textwrap.wrap(body, width=120))
        ax.text(0.030, y + height - 0.044, wrapped, fontsize=5.8, color=INK,
                va="top", ha="left", linespacing=1.25)
        ax.text(0.030, y + 0.012, src, fontsize=5.4, color=MUTED, va="center",
                ha="left")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xticks([])
    ax.set_yticks([])
    bare(ax)
    panel_title(ax, "3", "Why the price fell: PC inventory and cheaper substitutes",
                "Read down: inventory, then contracts, then substitution, then forecasts. Red is the immediate cause.")


def panel_dates(fig, spec) -> None:
    wrap = text_axis(fig, spec)
    outer = spec.subgridspec(2, 1, height_ratios=[0.88, 1.18], hspace=0.50)
    ax_top = text_axis(fig, outer[0])
    ax_bot = text_axis(fig, outer[1])

    ax_top.text(0.0, 0.99, "The last closes before the New Year", transform=ax_top.transAxes,
                fontsize=7.4, color=INK_SOFT, va="top", ha="left")
    rows = [
        ("KOSPI (30 Dec)", "5,177.80", MINUS + "1.16%", "+22.9% in 2026", ACCENT),
        ("KOSDAQ (30 Dec)", "779.11", "+2.27%", MINUS + "15.8% in 2026", TEAL),
        ("S&P 500 (31 Dec)", "7,265.61", MINUS + "0.90%", "+6.1% in 2026", NAVY),
        ("US 10-year (31 Dec)", "5.21%", "+15bp", "highest since 14 Oct", AMBER),
    ]
    y = 0.78
    for name, value, day, note, col in rows:
        ax_top.text(0.0, y, name, fontsize=6.8, color=INK_SOFT, va="center", ha="left")
        ax_top.text(0.435, y, value, fontsize=7.4, color=INK, va="center", ha="right",
                    fontweight="bold")
        ax_top.text(0.46, y, day, fontsize=6.8, color=col, va="center", ha="left",
                    fontweight="bold")
        ax_top.text(0.63, y, note, fontsize=6.3, color=MUTED, va="center", ha="left")
        y -= 0.142
    ax_top.text(0.0, 0.0,
                "30 Dec: Samsung Electronics " + WON + "176,100 (" + MINUS + "2.76%), SK hynix " + WON + "1,124,000 (" + MINUS + "2.85%); won " + WON + "1,333.0 (+2.7).\n"
                "31 Dec US: Dow 49,520.78 (" + MINUS + "0.88%), Nasdaq 24,493.17 (" + MINUS + "0.96%), a fourth straight loss; Brent +7% on a report that\n"
                "Washington is weighing strikes on Iran (CNBC). Korea's market was shut 31 Dec and 1 Jan.",
                transform=ax_top.transAxes, fontsize=6.0, color=INK_SOFT, va="bottom",
                ha="left", linespacing=1.38)

    ax_bot.text(0.0, 0.99, "What comes next (KST unless stated)", transform=ax_bot.transAxes,
                fontsize=7.4, color=INK_SOFT, va="top", ha="left")
    lines = [
        ("31 Dec", "Samsung Xi'an and SK hynix Wuxi/Dalian annual US tool licences expire. No 2027 approval was public by the morning of 2 Jan; each controlled shipment now needs its own licence. Installed tools keep running."),
        ("1 Jan", "S.6088, the Export Controls Modernization Act, becomes law without signature (Federal Register practice may date it 2 Jan; 2 Jan 14:00 KST). China warned of countermeasures; rare-earth truce to 10 July 2027."),
        ("4 Jan (Mon) 10:00", "First 2027 Korea Exchange session after the opening ceremony; close 15:30. Pre-market 09:30-09:40; Nextrade opens 10:00:30."),
        ("5-9 Jan", "CES 2027, Las Vegas (show floor 6-9 Jan). Memory and physical-AI suppliers meet customers."),
        ("8 Jan (Fri)", "Samsung Electronics 4Q26 preliminary results expected (not company-confirmed). Consensus operating profit about " + WON + "127.8tn (FnGuide, 30 Dec) vs record " + WON + "107.44tn in 3Q26; US payrolls same day."),
        ("13 / 14 Jan", "US December CPI (13 Jan); Bank of Korea first rate decision of 2027 (14 Jan). FOMC 26-27 Jan (result 28 Jan 04:00 KST)."),
    ]
    y = 0.88
    for date, body in lines:
        wrapped = textwrap.wrap(body, width=70)
        ax_bot.text(0.0, y, date, fontsize=6.1, color=ACCENT, fontweight="bold",
                    va="top", ha="left")
        ax_bot.text(0.255, y, "\n".join(wrapped), fontsize=6.0, color=INK, va="top",
                    ha="left", linespacing=1.38)
        y -= 0.098 + 0.066 * max(0, len(wrapped) - 1)

    panel_title(wrap, "4", "The dates ahead: 4 January open, 8 January Samsung",
                "Korea Exchange; US Treasury; AP, Reuters, CNBC; MOTIR; FnGuide; Bank of Korea; CME FedWatch.")


def main() -> Path:
    fig = plt.figure(figsize=(15.2, 15.8))
    gs = fig.add_gridspec(2, 2, left=0.070, right=0.952, top=0.805, bottom=0.175,
                          wspace=0.42, hspace=0.62, width_ratios=[1.0, 1.0],
                          height_ratios=[1.0, 1.12])

    fig.text(0.070, 0.968,
             "Korea exports top $1 trillion in 2026 \u2014 while December memory prices turned down",
             fontsize=16.2, color=INK, fontweight="bold", va="top")
    fig.text(0.070, 0.932,
             "2026 exports $1.1931tn (+68.2%), imports $788.3bn (+24.7%) and a record $404.8bn trade surplus. December exports $141.30bn (+103.3%);",
             fontsize=9.3, color=INK_SOFT, va="top")
    fig.text(0.070, 0.908,
             "semiconductors $74.45bn (+258.5%), 52.7% of the month. In the same release, the DDR5 16Gb fixed price fell 9.8% to $46.00 and 128Gb MLC NAND 13.8% to $24.30.",
             fontsize=9.3, color=INK_SOFT, va="top")

    panel_exports(fig, gs[0, 0])
    panel_paradox(fig, gs[0, 1])
    panel_why(fig.add_subplot(gs[1, 0]))
    panel_dates(fig, gs[1, 1])

    fig.text(0.070, 0.128,
             "Seoul, 30 Dec 2026 close: KOSPI 5,177.80 (" + MINUS + "1.16%), KOSDAQ 779.11 (+2.27%); 31 Dec: S&P 500 7,265.61 (" + MINUS + "0.90%), Nasdaq 24,493.17 (" + MINUS + "0.96%),",
             fontsize=7.8, color=INK_SOFT, va="top")
    fig.text(0.070, 0.108,
             "10-year Treasury 5.21%. 2026: exports $1,193.1bn, semiconductors $534.2bn (+208.1%, 44.8% of exports), computers $62.9bn (+357.7%), autos $71.1bn (" + MINUS + "1%);",
             fontsize=7.8, color=INK_SOFT, va="top")
    fig.text(0.070, 0.088,
             "exports to China $261.1bn (+100%) and to the US $235.4bn (+92%). December memory fixed prices: DDR5 16Gb $46.00 (" + MINUS + "9.8%), DDR4 8Gb $28.00 (flat), 128Gb MLC NAND $24.25 (" + MINUS + "13.92%).",
             fontsize=7.8, color=INK_SOFT, va="top")

    fig.text(0.070, 0.052,
             "Sources: MOTIR, 'December and full-year 2026 trade trends', 1 January 2027 (release and attachment table; memory fixed-price series); Korea Customs Service; DRAMeXchange / TrendForce, 29 and 31 December 2026, via Yonhap (31 Dec),",
             fontsize=6.8, color=MUTED, va="bottom")
    fig.text(0.070, 0.036,
             "Seoul Economic Daily (1 Jan), Edaily (31 Dec); Korea Exchange via Yonhap; AP, Reuters, CNBC (31 Dec 2026); US Treasury; Federal Reserve; Samsung Electronics IR; FnGuide via FinancialPost (30 Dec); Goldman Sachs AM, 2027 outlook (2 Dec 2026).",
             fontsize=6.8, color=MUTED, va="bottom")
    fig.text(0.070, 0.012,
             "Preliminary customs-clearance figures; export and import values are not split into price and volume. Not investment advice. No recommendation is made about any security named. K-Stock Brief, 2 January 2027.",
             fontsize=6.8, color=MUTED, va="bottom")

    out = OUT / "korea-exports-1-trillion-memory-paradox-2027.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    return out


if __name__ == "__main__":
    print(main())
