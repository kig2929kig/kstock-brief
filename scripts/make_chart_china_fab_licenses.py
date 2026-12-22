#!/usr/bin/env python3
"""Generate the infographic for the 23 December 2026 K-Stock Brief.

Every figure below is one cited in the article or in a public primary
document. The article is written before the 09:00 KST open on 23 December
2026; the Seoul prices are the 22 December 15:30 KST close and the US
prices are the 22 December ET close (06:00 KST on 23 December).

  - Regulatory timeline:
      7 Oct 2022  BIS interim final rule on advanced chips and tools
                  (87 FR 62186, published 13 Oct 2022).
      11 Oct 2022 one-year waiver notified to Samsung and SK hynix
                  (reported 12 Oct 2022 KST).
      13 Oct 2023 BIS press release; 17 Oct 2023 rule 88 FR 71478
                  (effective 17 Oct 2023) updating VEU authorizations
                  for Samsung China Semiconductor and SK hynix
                  Semiconductor (China); EUV excluded.
      29 Aug 2025 BIS announces revocation of VEU status; 90 FR 42321
                  (2 Sep 2025), effective 31 Dec 2025; 120-day grace.
      30 Dec 2025 BIS switches to annual approvals; 2026 licences
                  granted a day before VEU status lapsed (Reuters;
                  Yonhap), with quantity limits.
      20 Dec 2026 Senate passes S.6088 by unanimous consent; 21 Dec
                  2026 House passes it 331-0; MATCH Act keeps an
                  exemption for existing foreign-owned fabs.
      31 Dec 2026 2026 annual licences expire; 2027 terms undecided
                  as of 23 December 2026.

  - China share of company output, market-research estimates
    (TrendForce, cited December 2026): Samsung Xi'an NAND 30-35%,
    SK hynix Wuxi DRAM 30-35%, SK hynix Dalian NAND 40-45%.
    Korea JoongAng Daily (22 Dec 2026) puts them at around 40%, 40%
    and 30% respectively; Yonhap (22 Dec 2026) cites about 30-40%
    for each. All are estimates, shown as ranges and midpoints.

  - Close-to-close moves, 22 December 2026:
      Seoul, 15:30 KST close (Korea Exchange): KOSPI 5,173.41
      (-2.21%), Samsung Electronics 178,900 won (-3.61%), SK hynix
      1,182,000 won (-5.21%), Wonik IPS -6.87%, Jusung Engineering
      -8.48%.
      New York, 22 Dec ET close: S&P 500 7,318.07 (-0.42%),
      Nasdaq Composite 24,745.98 (-1.08%), Philadelphia
      Semiconductor Index 9,662.64 (-4.57%), Nvidia $134.93
      (-4.60%), AMD -5.8% (Reuters). S&P Global cut Nvidia's
      long-term credit rating to AA- from AA.

  - Scenarios: illustrative readings of Commerce's stated policy
    (licence tools to operate existing plants, not expansion or
    technology upgrades) and reporting. Not forecasts.

Run:  python3 scripts/make_chart_china_fab_licenses.py
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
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


def bare(ax) -> None:
    ax.set_facecolor("none")
    for side in ("top", "right", "left", "bottom"):
        ax.spines[side].set_visible(False)


def panel_title(ax, number: str, title: str, note: str = "") -> None:
    ax.text(0.0, 1.17, number, transform=ax.transAxes, fontsize=11,
            color=ACCENT, fontweight="bold", va="bottom")
    ax.text(0.05, 1.17, title, transform=ax.transAxes, fontsize=12.0,
            color=INK, fontweight="bold", va="bottom")
    if note:
        ax.text(0.0, 1.06, note, transform=ax.transAxes, fontsize=8.3,
                color=MUTED, va="bottom")


def panel_timeline(ax) -> None:
    # (x, date, body, above?, colour)
    events = [
        (0.55, "7\u201311 Oct 2022",
         "US China chip rule.\nSamsung and SK hynix\nget a one-year waiver\n(11 Oct 2022)",
         False, NAVY),
        (1.65, "13\u201317 Oct 2023",
         "VEU authorizations\nupdated (88 FR 71478):\nUS tools with no\nindividual licences,\nexcept EUV",
         True, NAVY),
        (2.75, "29 Aug 2025",
         "BIS revokes VEU status\n(90 FR 42321, effective\n31 Dec 2025); 120-day\ngrace period",
         False, ACCENT),
        (3.85, "30 Dec 2025",
         "2026 annual licences\ngranted a day before\nexpiry, with\nquantity limits",
         True, NAVY),
        (4.95, "20\u201321 Dec 2026",
         "Senate by unanimous\nconsent; House 331\u20130.\nMATCH Act exempts\nexisting foreign fabs",
         False, NAVY),
        (6.05, "31 Dec 2026  \u00b7  D-8",
         "2026 licences expire.\n2027 terms not yet\ndecided; Commerce\nreview under way",
         True, ACCENT),
    ]
    ax.plot([0.28, 6.3], [0.5, 0.5], color=INK_SOFT, lw=1.4, zorder=1)
    for x, date, body, above, colour in events:
        ax.plot([x], [0.5], "o", ms=6.2 if colour == ACCENT else 5.2,
                color=colour, zorder=4, markeredgecolor=PAPER,
                markeredgewidth=1.0)
        if above:
            ax.plot([x, x], [0.5, 0.585], color=colour, lw=1.0, zorder=2)
            ax.text(x, 0.60, date, fontsize=8.2, color=colour,
                    fontweight="bold", ha="left", va="bottom")
            ax.text(x, 0.655, body, fontsize=7.9, color=INK, ha="left",
                    va="bottom", linespacing=1.38)
        else:
            ax.plot([x, x], [0.5, 0.415], color=colour, lw=1.0, zorder=2)
            ax.text(x, 0.40, date, fontsize=8.2, color=colour,
                    fontweight="bold", ha="left", va="top")
            ax.text(x, 0.345, body, fontsize=7.9, color=INK, ha="left",
                    va="top", linespacing=1.38)
    ax.set_xlim(0.15, 6.95)
    ax.set_ylim(0.0, 1.02)
    ax.set_xticks([])
    ax.set_yticks([])
    bare(ax)

    panel_title(ax, "1", "From a one-year waiver to an annual licence",
                "US export-control and licence dates for Samsung's Xi'an and SK hynix's Wuxi and Dalian plants.")


def panel_share(ax) -> None:
    # name, product, TrendForce low, high, Korea JoongAng Daily point
    rows = [
        ("Samsung Xi'an", "NAND", 30.0, 35.0, 40.0),
        ("SK hynix Wuxi", "DRAM", 30.0, 35.0, 40.0),
        ("SK hynix Dalian", "NAND", 40.0, 45.0, 30.0),
    ]
    ys = [2.0, 1.0, 0.0]
    for (name, product, low, high, kjd), y in zip(rows, ys):
        mid = (low + high) / 2
        ax.barh(y, high - low, left=low, height=0.30, color=NAVY,
                alpha=0.82, edgecolor=PAPER, linewidth=0.8, zorder=3)
        ax.plot([low, low], [y - 0.19, y + 0.19], color=NAVY, lw=1.6, zorder=4)
        ax.plot([high, high], [y - 0.19, y + 0.19], color=NAVY, lw=1.6, zorder=4)
        ax.plot([mid], [y], "o", ms=5.0, color=NAVY, zorder=5,
                markeredgecolor=PAPER, markeredgewidth=0.9)
        ax.text(high + 1.4, y + 0.03,
                f"{low:.0f}\u2013{high:.0f}%  (mid {mid:.1f}%)",
                fontsize=8.4, color=NAVY, fontweight="bold", va="center",
                ha="left")
        ax.plot([kjd], [y], "D", ms=5.2, color="none", markeredgecolor=GREY,
                markeredgewidth=1.3, zorder=6)
        ax.text(-1.2, y + 0.10, name, fontsize=8.8, color=INK,
                fontweight="bold", ha="right", va="center")
        ax.text(-1.2, y - 0.17, product, fontsize=7.8, color=MUTED,
                ha="right", va="center")

    ax.set_xlim(0, 62)
    ax.set_ylim(-0.75, 2.72)
    ax.set_yticks([])
    ax.set_xticks([0, 10, 20, 30, 40, 50])
    ax.set_xticklabels(["0", "10", "20", "30", "40", "50%"], fontsize=8.3)
    ax.grid(axis="x", color=LINE, lw=0.6, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)

    # legend
    ax.plot([27], [2.52], "o", ms=5.0, color=NAVY)  # invisible anchor for alignment
    ax.text(29.2, 2.52, "TrendForce range (Dec 2026), dot at midpoint",
            fontsize=7.9, color=INK, va="center", ha="left")
    ax.plot([27], [2.28], "D", ms=5.0, color="none", markeredgecolor=GREY,
            markeredgewidth=1.3)
    ax.text(29.2, 2.28, "Korea JoongAng Daily (22 Dec): ~40 / ~40 / ~30%",
            fontsize=7.9, color=INK_SOFT, va="center", ha="left")

    ax.text(0, -0.55,
            "Estimates, not company disclosures. Yonhap (22 Dec) cites about 30\u201340% for each. "
            "Ranges differ by definition and survey date.",
            fontsize=7.4, color=INK_SOFT, va="top", ha="left",
            bbox=dict(facecolor=PAPER, edgecolor="none", pad=1.5))

    panel_title(ax, "2", "These fabs make 30\u201345% of each company's output",
                "China share of company production by product, market-research estimates.")


def panel_market(ax) -> None:
    seoul = [
        ("KOSPI", -2.21),
        ("Samsung Electronics", -3.61),
        ("SK hynix", -5.21),
        ("Wonik IPS", -6.87),
        ("Jusung Engineering", -8.48),
    ]
    ny = [
        ("S&P 500", -0.42),
        ("Nasdaq Composite", -1.08),
        ("Philadelphia Semi (SOX)", -4.57),
        ("Nvidia", -4.60),
        ("AMD", -5.80),
    ]
    ax.text(-11.3, 11.45, "SEOUL  \u00b7  15:30 KST close, 22 Dec",
            fontsize=8.6, color=ACCENT, fontweight="bold", ha="left", va="center")
    ax.text(-11.3, 4.90, "NEW YORK  \u00b7  22 Dec ET close (06:00 KST 23 Dec)",
            fontsize=8.6, color=NAVY, fontweight="bold", ha="left", va="center")

    for i, (name, value) in enumerate(seoul):
        y = 10 - i
        ax.barh(y, value, height=0.62, color=ACCENT, edgecolor=PAPER,
                linewidth=0.8, zorder=3)
        ax.text(value - 0.25, y, f"{value:.2f}%".replace("-", MINUS),
                va="center", ha="right", fontsize=8.2, color=ACCENT,
                fontweight="bold")
        ax.text(0.3, y, name, va="center", ha="left", fontsize=8.4, color=INK)

    for i, (name, value) in enumerate(ny):
        y = 4 - i
        ax.barh(y, value, height=0.62, color=NAVY, edgecolor=PAPER,
                linewidth=0.8, zorder=3)
        ax.text(value - 0.25, y, f"{value:.2f}%".replace("-", MINUS),
                va="center", ha="right", fontsize=8.2, color=NAVY,
                fontweight="bold")
        ax.text(0.3, y, name, va="center", ha="left", fontsize=8.4, color=INK)

    ax.axvline(0, color=INK_SOFT, lw=0.9, zorder=2)
    ax.axhline(5.42, color=LINE, lw=0.9, zorder=1)
    ax.set_xlim(-11.4, 8.0)
    ax.set_ylim(-2.8, 12.1)
    ax.set_yticks([])
    ax.set_xticks([-10, -8, -6, -4, -2, 0])
    ax.set_xticklabels([MINUS + "10", MINUS + "8", MINUS + "6",
                        MINUS + "4", MINUS + "2", "0"], fontsize=8.3)
    ax.grid(axis="x", color=LINE, lw=0.6, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)
    ax.text(-11.3, -0.9,
            "S&P Global cut Nvidia's rating to AA\u2212 from AA on 22 Dec.\n"
            "Seoul and New York sessions do not overlap; each close is dated.",
            fontsize=7.3, color=INK_SOFT, va="top", ha="left", linespacing=1.45,
            bbox=dict(facecolor=PAPER, edgecolor="none", pad=1.5))

    panel_title(ax, "3", "Seoul sold the chip chain; New York sold semis overnight",
                "Close-to-close % moves, 22 December 2026. Seoul is the 15:30 KST close; US is the 22 Dec ET close.")


def panel_scenarios(ax) -> None:
    scenarios = [
        (
            TEAL,
            "Renewal on 2026 terms",
            "Operating and maintenance tools,\nwith quantity limits; parts too",
            "Lines keep running at current nodes;\nconversion only as already approved.",
        ),
        (
            TEAL,
            "Wider: conversion tools",
            "Adds tools for Xi'an 286-layer V9\nand Dalian 240+ layer conversion",
            "Process conversions proceed; China\noutput holds its cost position.",
        ),
        (
            AMBER,
            "Narrower: maintenance only",
            "Repair, parts and calibration; no\ntools that raise layers or capacity",
            "Plants run but age; the cost gap\nagainst Korea and YMTC widens.",
        ),
        (
            ACCENT,
            "No batch licence by 31 Dec",
            "Batch or case-by-case filings only;\nno annual plan approved",
            "Not a shutdown: parts allowed,\nbut shipments slow, upgrades stall.",
        ),
    ]
    x0, x1 = 0.0, 0.985
    col1, col2 = 0.330, 0.655  # column start positions in axes fraction
    header_y = 0.935
    ax.text(0.015, header_y, "Scenario", fontsize=8.4, color=MUTED,
            fontweight="bold", va="center")
    ax.text(col1 + 0.006, header_y, "Scope of the 2027 licence",
            fontsize=8.4, color=MUTED, fontweight="bold", va="center")
    ax.text(col2 + 0.006, header_y, "Operational read-across",
            fontsize=8.4, color=MUTED, fontweight="bold", va="center")

    top = 0.865
    height = 0.172
    gap = 0.020
    for i, (colour, s1, s2, s3) in enumerate(scenarios):
        y = top - (i + 1) * height - i * gap
        box = FancyBboxPatch((x0, y), x1 - x0, height,
                             boxstyle="round,pad=0.0,rounding_size=0.012",
                             linewidth=0.8, edgecolor=LINE,
                             facecolor="#fbfaf6", zorder=1)
        ax.add_patch(box)
        ax.add_patch(Rectangle((x0, y), 0.010, height, facecolor=colour,
                               edgecolor="none", zorder=2))
        ax.text(0.022, y + height / 2, s1, fontsize=7.7, color=INK,
                fontweight="bold", va="center", ha="left")
        ax.text(col1 + 0.006, y + height / 2, s2, fontsize=7.0, color=INK,
                va="center", ha="left", linespacing=1.45)
        ax.text(col2 + 0.006, y + height / 2, s3, fontsize=7.0, color=INK,
                va="center", ha="left", linespacing=1.45)
    bottom_row = top - 4 * height - 3 * gap
    ax.plot([col1, col1], [bottom_row, header_y - 0.04],
            color=LINE, lw=0.7, zorder=1)
    ax.plot([col2, col2], [bottom_row, header_y - 0.04],
            color=LINE, lw=0.7, zorder=1)

    ax.text(0.0, 0.086,
            "Illustrative readings of Commerce's stated policy (licence tools to operate existing plants, not to expand or upgrade)\n"
            "and reporting. Not forecasts; the MATCH Act exemption does not replace the licence.",
            fontsize=6.9, color=INK_SOFT, va="top", ha="left", linespacing=1.45)

    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xticks([])
    ax.set_yticks([])
    bare(ax)

    panel_title(ax, "4", "What a 2027 licence could cover, and what follows",
                "Four renewal scenarios and their operational read-across; no 2027 terms were published as of 23 December.")


def main() -> Path:
    fig = plt.figure(figsize=(15.2, 12.4))
    gs = fig.add_gridspec(2, 2, left=0.065, right=0.955, top=0.775, bottom=0.185,
                          wspace=0.30, hspace=0.64, width_ratios=[1.0, 1.0])

    fig.text(0.065, 0.958,
             "Samsung's and SK hynix's China fabs run on US licences that expire on 31 December",
             fontsize=18.0, color=INK, fontweight="bold", va="top")
    fig.text(0.065, 0.916,
             "Xi'an NAND, Wuxi DRAM and Dalian NAND: TrendForce puts these plants at 30\u201345% of each company's output in those products. Eight days before expiry, the 2027 terms are undecided.",
             fontsize=10.0, color=INK_SOFT, va="top")
    fig.text(0.065, 0.885,
             "The MATCH Act exemption passed by the House 331\u20130 keeps existing plants outside the new countrywide controls. It does not replace the annual licence, which needs Commerce approval each year.",
             fontsize=10.0, color=INK_SOFT, va="top")

    panel_timeline(fig.add_subplot(gs[0, 0]))
    panel_share(fig.add_subplot(gs[0, 1]))
    panel_market(fig.add_subplot(gs[1, 0]))
    panel_scenarios(fig.add_subplot(gs[1, 1]))

    fig.text(0.065, 0.128,
             "The licence: Samsung China Semiconductor (Xi'an NAND), SK hynix Semiconductor (China) (Wuxi DRAM) and SK hynix's Dalian NAND plant submit annual equipment plans; the 2026 approvals were granted on 30 Dec 2025.",
             fontsize=8.3, color=INK_SOFT, va="top", linespacing=1.5)
    fig.text(0.065, 0.108,
             "Seoul, 22 Dec close: KOSPI 5,173.41 (" + MINUS + "2.21%), Samsung Electronics " + MINUS + "3.61% at " + WON + "178,900, SK hynix " + MINUS + "5.21% at " + WON + "1,182,000. New York, 22 Dec close: SOX 9,662.64 (" + MINUS + "4.57%), Nvidia $134.93 (" + MINUS + "4.60%).",
             fontsize=8.3, color=INK_SOFT, va="top", linespacing=1.5)
    fig.text(0.065, 0.083,
             "The MATCH Act (S.6088) passed the Senate by unanimous consent on 20 Dec and the House 331\u20130 on 21 Dec; it awaits President Trump's signature. Its exemption is for fabs existing on enactment, and the MATCH provisions sunset after five years.",
             fontsize=8.3, color=INK_SOFT, va="top", linespacing=1.5)

    fig.text(0.065, 0.024,
             "Sources: BIS rules 88 FR 71478 (17 Oct 2023) and 90 FR 42321 (2 Sep 2025); BIS; Yonhap; Reuters; Korea JoongAng Daily; The Korea Times; Herald Business; Edaily; TrendForce estimates; Korea Exchange; AP; CNBC.",
             fontsize=7.3, color=MUTED, va="bottom", linespacing=1.5)
    fig.text(0.065, 0.006,
             "Written before the 09:00 KST open on 23 December 2026. Output shares are estimates, not company disclosures. Not investment advice.",
             fontsize=7.3, color=MUTED, va="bottom", linespacing=1.5)

    out = OUT / "korea-chip-china-fab-licenses-2026.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    return out


if __name__ == "__main__":
    print(main())
