#!/usr/bin/env python3
"""Generate the infographic for the 2026 year-end dividend brief (13 December 2026).

Every figure is one cited in the article:
  - the 2026 year-end calendar: 25 December closed (Christmas), 28 December the last
    session whose trade still settles before the 31 December record date, 29 December
    the ex-dividend date, 30 December the last trading day, 31 December closed (and
    excluded from settlement), 4 January 2027 the first session (Korea Exchange 2026
    KOSDAQ disclosure calendar; Korea Exchange year-end notice of 18 December 2025 for
    the settlement rule)
  - T+2 settlement: a 28 December trade settles 30 December; a 29 December trade
    settles 4 January 2027 because 31 December, 1 January and the weekend are not
    settlement days (Korea Exchange, Securities Market Business Regulation)
  - the record-date split for dividends paid on the 2025 fiscal year: 1,339 stocks in
    total, 863 (64%) with a 31 December record date, 304 in March, 89 in February,
    63 in April and 20 in other months; the 2024 fiscal year was 949 of 1,283 (74%)
    (Korea Securities Depository dividend schedule via Korea Investment Securities,
    retrieved 22 October 2026)
  - the top-30 split: 24 of the KOSPI's 30 largest companies paid a 2025 fiscal-year
    dividend, and 16 of those 24 (66.7%) used a record date after 31 December
    (Etoday analysis of Korea Securities Depository data, 10 December 2026)
  - 1,137 listed companies (46.4%) had amended their articles for the dividend
    procedure by April 2025 (Korea Listed Companies Association and KOSDAQ
    Association, via Seoul Economic Daily, 15 December 2025)

Run:  python3 scripts/make_chart_year_end.py
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT = Path(__file__).resolve().parent.parent / "assets" / "images"
OUT.mkdir(parents=True, exist_ok=True)

INK = "#101c28"
INK_SOFT = "#33414f"
MUTED = "#66727e"
PAPER = "#f7f5f0"
CARD = "#fffdf8"
LINE = "#e2dcd1"
NAVY = "#0f1d2e"
GREY = "#9aa7b5"
ACCENT = "#b3122f"
GOLD = "#a8853a"
TEAL = "#1f5f6b"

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


def make_chart() -> Path:
    fig = plt.figure(figsize=(13.6, 7.6), dpi=200)

    hax = fig.add_axes([0, 0, 1, 1])
    hax.set_xlim(0, 1)
    hax.set_ylim(0, 1)
    hax.axis("off")

    # --------------------------------------------------------------- header
    hax.text(0.026, 0.972, "Three sessions and one filing decide a Korean dividend",
             fontsize=19.6, fontweight="bold", color=INK, va="top")
    hax.text(
        0.026,
        0.912,
        "For a 31 December record date, the last session that still settles in time is 28 December.\n"
        "Most large caps no longer use 31 December at all.",
        fontsize=12.0,
        color=MUTED,
        va="top",
        linespacing=1.62,
    )
    hax.text(0.974, 0.972, "As of 13 December 2026", fontsize=10.6, color=MUTED,
             ha="right", va="top")
    hax.plot([0.026, 0.974], [0.842, 0.842], color=LINE, linewidth=1)

    # ------------------------------------------- left: the December timeline
    hax.text(0.046, 0.806, "The 2026 year-end calendar", fontsize=14.5, fontweight="bold")
    hax.text(0.046, 0.772, "Korea Standard Time. Record date assumed to be 31 December.",
             fontsize=9.8, color=MUTED)

    nodes = [
        ("25 Dec", "Fri", "Christmas. Market closed.", GREY, False, None),
        ("28 Dec", "Mon", "Last session whose trade settles on 30 December.\nBuy here and you are on the register.", ACCENT, True, None),
        ("29 Dec", "Tue", "Ex-dividend date. A trade here settles 4 January 2027.", ACCENT, False, None),
        ("30 Dec", "Wed", "Last trading day of 2026. Settlement for 28 December.", NAVY, False, None),
        ("31 Dec", "Thu", "Record date. Market closed, and the day is\nexcluded from settlement.", GOLD, False, None),
        ("1 Jan", "Fri", "New Year's Day. Market closed.", GREY, False, None),
        ("4 Jan", "Mon", "First session of 2027. Opening ceremony, 10:00.", TEAL, False, None),
    ]

    top = 0.742
    step = 0.0545
    x_line = 0.098
    hax.plot([x_line, x_line], [top + 0.004, top - step * (len(nodes) - 1) - 0.012],
             color=LINE, linewidth=2.2, zorder=1)

    for i, (date, day, note, color, bold, _) in enumerate(nodes):
        y = top - step * i
        hax.scatter([x_line], [y], s=86 if bold else 54, color=color,
                    edgecolor=CARD, linewidth=2.2, zorder=3)
        hax.text(0.046, y + 0.008, date, fontsize=11.0, fontweight="bold",
                 color=INK if color != GREY else MUTED, va="center")
        hax.text(0.046, y - 0.011, day, fontsize=8.6, color=MUTED, va="center")
        hax.text(0.128, y + 0.001, note, fontsize=9.3,
                 color=INK_SOFT if color != GREY else MUTED, va="center",
                 linespacing=1.45)

    # settlement chain, boxed
    box_y = 0.246
    hax.add_patch(FancyBboxPatch((0.046, box_y), 0.472, 0.126,
                                 boxstyle="round,pad=0.004,rounding_size=0.008",
                                 linewidth=1, edgecolor=LINE, facecolor=CARD))
    hax.text(0.060, box_y + 0.104, "Why 28 December and not 30 December", fontsize=9.8,
             fontweight="bold", color=INK, va="top")
    hax.text(0.060, box_y + 0.076, "Buy 24 Dec  →  settles 29 Dec   on the register",
             fontsize=8.9, color=INK_SOFT, va="top")
    hax.text(0.060, box_y + 0.052, "Buy 28 Dec  →  settles 30 Dec   on the register",
             fontsize=8.9, color=ACCENT, va="top", fontweight="bold")
    hax.text(0.060, box_y + 0.028, "Buy 29 or 30 Dec  →  settles 4 or 5 Jan 2027   too late",
             fontsize=8.9, color=INK_SOFT, va="top")

    # --------------------------------- right: record dates actually used
    hax.text(0.565, 0.806, "The record date is no longer 31 December", fontsize=14.5,
             fontweight="bold")
    hax.text(0.565, 0.772,
             "1,339 stocks paid a 2025 fiscal-year dividend, by record month.\nIn 2024 the figure was 74%.",
             fontsize=9.4, color=MUTED, va="top", linespacing=1.5)

    ax = fig.add_axes([0.560, 0.430, 0.395, 0.285])
    ax.set_facecolor(PAPER)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(LINE)
    ax.grid(axis="y", color=LINE, linewidth=0.9)
    ax.set_axisbelow(True)
    ax.tick_params(length=0, labelsize=9.4)

    labels = ["Dec 31\n64%", "Feb\n7%", "Mar\n23%", "Apr\n5%", "Other\n1%"]
    values = [863, 89, 304, 63, 20]
    colors = [ACCENT, NAVY, TEAL, GREY, GREY]
    bars = ax.bar(range(5), values, width=0.56, color=colors, zorder=3)
    ax.set_xticks(range(5))
    ax.set_xticklabels(labels, linespacing=1.5)
    ax.set_ylim(0, 1000)
    ax.set_yticks([0, 250, 500, 750, 1000])
    ax.set_yticklabels(["0", "250", "500", "750", "1,000"])
    for bar, value in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width() / 2, value + 18, f"{value:,}",
                ha="center", va="bottom", fontsize=9.8, fontweight="bold", color=INK)

    # ------------------------------------------------- bottom: the numbers
    tiles = [
        ("Paid a 2025 dividend", "1,339", "863 used 31 December", ACCENT),
        ("KOSPI's 30 largest", "16 of 24", "record date after year-end", NAVY),
        ("Articles amended", "1,137", "46.4% of listed companies", TEAL),
        ("Sessions left in 2026", "3", "28, 29 and 30 December", GOLD),
    ]
    tile_y = 0.080
    for i, (label, value, note, color) in enumerate(tiles):
        x = 0.046 + i * 0.2315
        hax.add_patch(FancyBboxPatch((x, tile_y), 0.224, 0.134,
                                     boxstyle="round,pad=0.004,rounding_size=0.008",
                                     linewidth=1, edgecolor=LINE, facecolor=CARD))
        hax.plot([x + 0.010, x + 0.010], [tile_y + 0.016, tile_y + 0.118], color=color,
                 linewidth=2.4, solid_capstyle="round")
        hax.text(x + 0.022, tile_y + 0.116, label, fontsize=8.6, color=MUTED, va="top")
        hax.text(x + 0.022, tile_y + 0.086, value, fontsize=15.0, fontweight="bold",
                 color=INK, va="top")
        hax.text(x + 0.022, tile_y + 0.042, note, fontsize=8.4, color=INK_SOFT, va="top")

    hax.text(
        0.026,
        0.062,
        "Korea Exchange 2026 KOSDAQ disclosure calendar (December) and year-end notice of 18 December 2025; Korea Exchange Securities Market Business Regulation, settlement (T+2).",
        fontsize=7.9,
        color=MUTED,
        va="bottom",
    )
    hax.text(
        0.026,
        0.040,
        "Record dates: Korea Securities Depository dividend schedule via Korea Investment Securities, retrieved 22 October 2026; top-30 split from Etoday's analysis of the same data, 10 December 2026.",
        fontsize=7.9,
        color=MUTED,
        va="bottom",
    )
    hax.text(
        0.026,
        0.018,
        "Article amendments: Korea Listed Companies Association and KOSDAQ Association via Seoul Economic Daily, 15 December 2025. Figures checked 13 December 2026.",
        fontsize=7.9,
        color=MUTED,
        va="bottom",
    )

    out = OUT / "korea-year-end-dividend-calendar-2026.png"
    fig.savefig(out, dpi=200, facecolor=PAPER)
    plt.close(fig)
    return out


if __name__ == "__main__":
    print(make_chart())
