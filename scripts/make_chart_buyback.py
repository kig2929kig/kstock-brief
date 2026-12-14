#!/usr/bin/env python3
"""Generate the infographic for the SK hynix buyback brief (14 December 2026).

Every figure is one cited in the article:
  - KOSPI investor-type net flows on 14 December 2026, provisional KRX figures
    published at 15:45: foreign -965.2bn won, individuals -391.5bn, institutions
    +418.5bn, other corporations (including companies buying their own shares)
    +938.2bn; the four lines sum to zero (Yonhap investor-type table, 14 December)
  - KOSPI 200 futures the same day: foreign +472.5bn, individuals +44.5bn,
    institutions -508.0bn (Yonhap)
  - stock-level flows (Newsis from Korea Exchange data, 14 December): Samsung
    Electronics foreign -959.8bn, individuals +590.1bn, institutions +357.3bn,
    leaving +12.4bn for other corporations; SK hynix foreign +103.6bn,
    individuals -654.7bn, institutions -335.9bn, leaving +887.0bn for other
    corporations
  - 750,000 shares applied for after the close on Friday 11 December and bought
    on Monday 14 December at the closing price of 1,191,000 won = 893.3bn won;
    the SK hynix residual is within 7bn won of that (Korea
    Exchange buyback application data, via MoneyToday, 14 December)
  - the electrical and electronics sector's other-corporation net buying of
    900.3bn won out of the market's 938.2bn (Yonhap, 14 December)
  - the programme: board decision 28 October 2026 for 14.92m shares and
    20,000.77bn won; buying from 29 October; 350,000 shares a day until
    30 November, then 700,000; 14.05m shares (94.17%) by 11 December; original
    deadline 28 January 2027; the first 40tn-won tranche ended on 21 October and
    the stock fell 5.49% the next day; that tranche's 23.69m shares were
    cancelled on 5 November; the regulator lifted the daily buyback cap on
    24 November 2026 for three months (Financial Services Commission, 23 November)
  - SK hynix bought 10.4tn won of the 11.5tn won of buybacks by all KOSPI and
    KOSDAQ companies between 24 November and 11 December; its daily purchases
    were 23.69% of its own volume in the week to 11 December (Financial News,
    Aju Economy and Digital Times, 13-14 December 2026)

Run:  python3 scripts/make_chart_buyback.py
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

MINUS = "\u2212"


def krw(value: float) -> str:
    sign = "+" if value > 0 else MINUS
    return f"{sign}{abs(value):,.1f}"


def make_chart() -> Path:
    fig = plt.figure(figsize=(13.6, 9.0), dpi=200)

    hax = fig.add_axes([0, 0, 1, 1])
    hax.set_xlim(0, 1)
    hax.set_ylim(0, 1)
    hax.axis("off")

    # --------------------------------------------------------------- header
    hax.text(0.026, 0.976,
             "A seventh day of foreign selling, met by one issuer's buyback",
             fontsize=19.0, fontweight="bold", color=INK, va="top")
    hax.text(
        0.026,
        0.924,
        "On 14 December the KOSPI's \u201cother corporation\u201d line bought \u20a9938bn, and \u20a9900bn of it came from\n"
        "electrical and electronics. SK hynix's \u20a920tn programme is expected to finish on 15 December.",
        fontsize=11.6,
        color=MUTED,
        va="top",
        linespacing=1.62,
    )
    hax.text(0.974, 0.976, "As of 14 December 2026", fontsize=10.4, color=MUTED,
             ha="right", va="top")
    hax.plot([0.026, 0.974], [0.856, 0.856], color=LINE, linewidth=1)

    # --------------------------------- left top: the four investor lines
    hax.text(0.030, 0.828, "The four lines on 14 December", fontsize=14.2,
             fontweight="bold")
    hax.text(0.030, 0.797,
             "KOSPI cash market, net buying, \u20a9bn. Provisional KRX figures, 15:45.",
             fontsize=9.2, color=MUTED)

    ax = fig.add_axes([0.052, 0.660, 0.500, 0.145])
    ax.set_facecolor("none")
    ax.patch.set_visible(False)
    for side in ("top", "right", "left", "bottom"):
        ax.spines[side].set_visible(False)
    ax.set_xlim(-0.6, 3.6)
    ax.set_ylim(-1150, 1150)
    ax.set_yticks([])
    ax.set_xticks([])
    ax.axhline(0, color=GREY, linewidth=1.0, zorder=2)

    series = [
        ("Foreigners", -965.2, ACCENT, "seven days"),
        ("Individuals", -391.5, ACCENT, "retail"),
        ("Institutions", 418.5, TEAL, "pension, funds"),
        ("Other corps", 938.2, NAVY, "incl. buybacks"),
    ]
    for i, (label, value, color, note) in enumerate(series):
        ax.bar(i, value, width=0.58, color=color, zorder=3)
        if value > 0:
            ax.text(i, value + 45, krw(value), ha="center", va="bottom", fontsize=10.0,
                    fontweight="bold", color=color, zorder=4)
        else:
            ax.text(i, value / 2, krw(value), ha="center", va="center", fontsize=10.0,
                    fontweight="bold", color=CARD, zorder=4)

    centres = [0.1234, 0.2429, 0.3619, 0.4806]
    for (label, _v, _c, note), x in zip(series, centres):
        hax.text(x, 0.652, label, fontsize=9.0, color=INK_SOFT, ha="center", va="top")
        hax.text(x, 0.635, note, fontsize=7.4, color=MUTED, ha="center", va="top")

    hax.text(0.030, 0.608,
             "The four lines sum to zero: \u20a9965.2bn and \u20a9391.5bn sold, \u20a9418.5bn and \u20a9938.2bn bought.",
             fontsize=8.8, color=INK_SOFT, va="top")
    hax.text(0.030, 0.586,
             "In KOSPI 200 futures that day, foreigners bought \u20a9472.5bn net and institutions sold \u20a9508.0bn.",
             fontsize=8.8, color=MUTED, va="top")

    # ---------------------------- left bottom: the same day, by stock
    hax.text(0.030, 0.548, "The same day, in the two stocks", fontsize=14.2,
             fontweight="bold")
    hax.text(0.030, 0.520,
             "\u20a9bn. \u201cOther corps\u201d is what is left after the three investor types.",
             fontsize=9.0, color=MUTED)

    cols = [("Foreign", 0.268), ("Institutions", 0.350), ("Individuals", 0.445),
            ("Other corps", 0.545)]
    for label, x in cols:
        hax.text(x, 0.492, label, fontsize=8.3, color=MUTED, ha="center")

    table = [
        ("Samsung Electronics", 175500, -0.23,
         [("B959.8", ACCENT), ("+357.3", TEAL), ("+590.1", TEAL), ("+12.4", GREY)]),
        ("SK hynix", 1191000, 2.23,
         [("+103.6", TEAL), ("C335.9", ACCENT), ("C654.7", ACCENT), ("+887.0", NAVY)]),
    ]
    for r, (name, price, pct, cells) in enumerate(table):
        y = 0.456 - r * 0.063
        hax.add_patch(FancyBboxPatch((0.030, y - 0.030), 0.578, 0.054,
                                     boxstyle="round,pad=0.003,rounding_size=0.006",
                                     linewidth=1, edgecolor=LINE, facecolor=CARD))
        hax.text(0.042, y + 0.008, name, fontsize=9.4, fontweight="bold", va="center")
        hax.text(0.042, y - 0.014,
                 f"\u20a9{price:,}  {pct:+.2f}%", fontsize=8.2, color=MUTED, va="center")
        for (value, color), (_, x) in zip(cells, cols):
            value = value.replace("B", MINUS).replace("C", MINUS)
            hax.text(x, y, value, fontsize=10.4, fontweight="bold", color=color,
                     ha="center", va="center")

    hax.add_patch(FancyBboxPatch((0.030, 0.309), 0.578, 0.056,
                                 boxstyle="round,pad=0.004,rounding_size=0.008",
                                 linewidth=1, edgecolor=LINE, facecolor=CARD))
    hax.text(0.044, 0.348, "750,000 shares \u00d7 \u20a91,191,000 = \u20a9893.3bn", fontsize=9.0,
             fontweight="bold", va="center")
    hax.text(0.044, 0.326,
             "SK hynix bought that many on 14 December. The residual is \u20a9887.0bn \u2014 within \u20a97bn of it.",
             fontsize=8.4, color=INK_SOFT, va="center")

    # ------------------------------------ right: the programme in dates
    hax.text(0.650, 0.828, "The \u20a920tn programme, in dates", fontsize=14.2,
             fontweight="bold")
    hax.text(0.650, 0.797, "14.05m shares bought by 11 December; 120,000 left on 14 December.",
             fontsize=9.0, color=MUTED)

    nodes = [
        ("21 Oct", "A \u20a940tn first tranche ends. The stock falls 5.49% next day.", GREY),
        ("28 Oct", "The board approves \u20a920.00tn for 14.92m shares.", NAVY),
        ("29 Oct", "Buying starts, 350,000 shares a day.", NAVY),
        ("5 Nov", "The first tranche's 23.69m shares are cancelled.", GREY),
        ("24 Nov", "The daily buyback cap is lifted, to 23 February.", GOLD),
        ("30 Nov", "The daily order doubles to 700,000 shares.", GOLD),
        ("11 Dec", "14.05m bought: 94.2%; 750,000 filed.", INK_SOFT),
        ("14 Dec", "750,000 bought. 120,000 left.", ACCENT),
        ("15 Dec", "Target expected to be met, 44 days early.", ACCENT),
        ("28 Jan", "The original deadline, left unused.", GREY),
    ]

    top_y = 0.762
    step_y = 0.0496
    x_line = 0.672
    hax.plot([x_line, x_line], [top_y + 0.008, top_y - step_y * (len(nodes) - 1) - 0.014],
             color=LINE, linewidth=2.0, zorder=1)

    for i, (date, note, color) in enumerate(nodes):
        y = top_y - step_y * i
        key = color in (ACCENT, NAVY)
        hax.scatter([x_line], [y], s=64 if key else 44, color=color,
                    edgecolor=CARD, linewidth=1.8, zorder=3)
        hax.text(0.648, y, date, fontsize=8.8, fontweight="bold", color=INK,
                 ha="right", va="center")
        hax.text(0.688, y, note, fontsize=8.5,
                 color=INK_SOFT if color != GREY else MUTED, va="center")

    # ------------------------------------------------- bottom: the tiles
    tiles = [
        ("Left to buy", "120,000", "0.8% of the 14.92m target", ACCENT),
        ("Bought on 14 Dec", "\u20a9893bn", "750,000 shares at the close", NAVY),
        ("Daily pace to 11 Dec", "\u20a9815bn", "23.7% of the stock's volume", TEAL),
        ("Share of all buybacks", "90.4%", "24 Nov\u201311 Dec, both markets", GOLD),
    ]
    tile_y = 0.176
    for i, (label, value, note, color) in enumerate(tiles):
        x = 0.030 + i * 0.2385
        hax.add_patch(FancyBboxPatch((x, tile_y), 0.2265, 0.086,
                                     boxstyle="round,pad=0.004,rounding_size=0.008",
                                     linewidth=1, edgecolor=LINE, facecolor=CARD))
        hax.plot([x + 0.010, x + 0.010], [tile_y + 0.012, tile_y + 0.082], color=color,
                 linewidth=2.4, solid_capstyle="round")
        hax.text(x + 0.022, tile_y + 0.080, label, fontsize=8.0, color=MUTED, va="top")
        hax.text(x + 0.022, tile_y + 0.054, value, fontsize=14.0, fontweight="bold",
                 color=INK, va="top")
        hax.text(x + 0.022, tile_y + 0.020, note, fontsize=7.8, color=INK_SOFT, va="top")

    hax.text(
        0.026,
        0.140,
        "Flows: Yonhap investor-type and stock tables, 14 December 2026, Korea Exchange provisional figures; Newsis from Korea Exchange data for the stock-level split. "
        "Buyback: SK hynix disclosures of 28 October",
        fontsize=7.4,
        color=MUTED,
        va="bottom",
    )
    hax.text(
        0.026,
        0.124,
        "(20,000.77bn won, 14.92m shares, 29 October \u2013 28 January 2027); Financial Services Commission, 23 November 2026 (daily cap lifted to 23 February 2027); "
        "Financial News, Aju Economy, MoneyToday,",
        fontsize=7.4,
        color=MUTED,
        va="bottom",
    )
    hax.text(
        0.026,
        0.108,
        "13\u201314 December 2026 (94.17% on 11 December; 750,000 applied for after the close on 11 December and bought on 14 December; 90.4% of all Korean buybacks). Figures checked 14 December 2026.",
        fontsize=7.4,
        color=MUTED,
        va="bottom",
    )

    out = OUT / "korea-sk-hynix-buyback-2026.png"
    fig.savefig(out, dpi=200, facecolor=PAPER)
    plt.close(fig)
    return out


if __name__ == "__main__":
    print(make_chart())
