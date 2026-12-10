#!/usr/bin/env python3
"""Generate the infographic for the won and exporters brief (11 December 2026).

Every figure is the one cited in the article:
  - quarterly average USD/KRW, from the exchange-rate rows of iM Securities'
    Korea Electric Power model (13 November 2026): 1Q25 1,452, 2Q25 1,399,
    3Q25 1,387, 4Q25 1,449, 1Q26 1,466, 2Q26 1,501, 3Q26 1,418, 4Q26F 1,350
  - the KOSPI's 2026 return in won (4,214.17 to 5,351.09) and in dollars
    (the same index translated at the Bank of Korea's end-2025 rate of
    ₩1,434.9 and the 10 December close of ₩1,321.2)
  - company sensitivities: Hyundai Motor (5% move, ₩169.8bn pre-tax, Maeil
    Business News), Korean Air (₩55bn per ₩10 and about ₩16bn of cash cost,
    Newsis), Samsung Electronics and SK hynix export shares (about 90% and
    98%, Newsis)

Run:  python3 scripts/make_chart_won.py
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent.parent / "assets" / "images"
OUT.mkdir(parents=True, exist_ok=True)

INK = "#101c28"
INK_SOFT = "#33414f"
MUTED = "#66727e"
PAPER = "#f7f5f0"
LINE = "#e2dcd1"
NAVY = "#0f1d2e"
NAVY_SOFT = "#1b3350"
GREY = "#9aa7b5"
ACCENT = "#b3122f"
GOLD = "#a8853a"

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
    fig = plt.figure(figsize=(13.6, 7.4), dpi=200)

    # --------------------------------------------------------------- header
    hax = fig.add_axes([0, 0, 1, 1])
    hax.set_xlim(0, 1)
    hax.set_ylim(0, 1)
    hax.axis("off")
    hax.text(
        0.026,
        0.978,
        "A 21-month-high dollar, and a won still 8.6% stronger",
        fontsize=23,
        fontweight="bold",
        color=INK,
        va="top",
    )
    hax.text(
        0.026,
        0.918,
        "Korean exporters lost their currency tailwind in the second half of 2026.\n"
        "The dollar's jump on 10 December recovers a fraction of it.",
        fontsize=12.2,
        color=MUTED,
        va="top",
        linespacing=1.6,
    )
    hax.text(0.974, 0.978, "As of 11 December 2026", fontsize=10.6, color=MUTED, ha="right", va="top")
    hax.plot([0.026, 0.974], [0.852, 0.852], color=LINE, linewidth=1)

    # ------------------------------------- panel 1: quarterly average rate
    ax1 = fig.add_axes([0.052, 0.30, 0.395, 0.435])
    ax1.set_facecolor(PAPER)
    for side in ("top", "right", "left"):
        ax1.spines[side].set_visible(False)
    ax1.grid(axis="y", color=LINE, linewidth=0.9)
    ax1.set_axisbelow(True)
    ax1.tick_params(axis="y", length=0, labelsize=9.5)
    ax1.tick_params(axis="x", length=0, labelsize=9.5)

    labels = ["1Q25", "2Q25", "3Q25", "4Q25", "1Q26", "2Q26", "3Q26", "4Q26*"]
    values = [1452, 1399, 1387, 1449, 1466, 1501, 1418, 1350]
    colors = [GREY, GREY, GREY, GREY, NAVY_SOFT, NAVY, NAVY_SOFT, ACCENT]
    bars = ax1.bar(labels, values, color=colors, width=0.6)
    for bar, value in zip(bars, values):
        ax1.text(
            bar.get_x() + bar.get_width() / 2,
            value + 12,
            f"{value:,}",
            ha="center",
            va="bottom",
            fontsize=10,
            color=INK_SOFT,
            fontweight="bold",
        )
    ax1.set_ylim(1300, 1560)
    ax1.set_yticks([1300, 1350, 1400, 1450, 1500, 1550])
    ax1.text(
        0.0,
        1.10,
        "What a dollar of exports converts to",
        transform=ax1.transAxes,
        fontsize=14.5,
        fontweight="bold",
        color=INK,
        va="bottom",
    )
    ax1.text(
        0.0,
        1.035,
        "Quarterly average USD/KRW, won per dollar",
        transform=ax1.transAxes,
        fontsize=10.4,
        color=MUTED,
        va="bottom",
    )

    # ------------------------------------- panel 2: two-currency return
    ax2 = fig.add_axes([0.505, 0.30, 0.185, 0.435])
    ax2.set_facecolor(PAPER)
    for side in ("top", "right", "left"):
        ax2.spines[side].set_visible(False)
    ax2.grid(axis="y", color=LINE, linewidth=0.9)
    ax2.set_axisbelow(True)
    ax2.tick_params(axis="y", length=0, labelsize=9.5)
    ax2.tick_params(axis="x", length=0, labelsize=9.8)
    bars2 = ax2.bar(["In won", "In dollars"], [27.0, 37.9], color=[NAVY_SOFT, GOLD], width=0.56)
    for bar, value, extra in zip(bars2, [27.0, 37.9], ["+27.0%", "+37.9%"]):
        ax2.text(
            bar.get_x() + bar.get_width() / 2,
            value + 1.1,
            extra,
            ha="center",
            va="bottom",
            fontsize=13,
            fontweight="bold",
            color=INK,
        )
    ax2.set_ylim(0, 45)
    ax2.set_yticks([0, 10, 20, 30, 40])
    ax2.set_yticklabels(["0", "10", "20", "30", "40%"])
    ax2.text(
        0.0,
        1.10,
        "Two currencies, one index",
        transform=ax2.transAxes,
        fontsize=14.5,
        fontweight="bold",
        color=INK,
        va="bottom",
    )
    ax2.text(
        0.0,
        1.035,
        "KOSPI, 1 Jan - 10 Dec 2026",
        transform=ax2.transAxes,
        fontsize=10.4,
        color=MUTED,
        va="bottom",
    )

    # ------------------------------------- panel 3: where the currency lands
    ax3 = fig.add_axes([0.748, 0.28, 0.228, 0.47])
    ax3.set_facecolor(PAPER)
    ax3.set_xlim(0, 1)
    ax3.set_ylim(0, 1)
    ax3.axis("off")
    ax3.text(
        0.0,
        1.02,
        "Where the currency lands",
        fontsize=14.5,
        fontweight="bold",
        color=INK,
        va="bottom",
    )
    ax3.text(
        0.0,
        0.962,
        "Disclosed sensitivities",
        fontsize=10.4,
        color=MUTED,
        va="bottom",
    )

    rows = [
        ("Hyundai Motor", "+₩34bn", "pre-tax a year, per 1% a weaker won\n(the company's own 5% sensitivity)"),
        ("Korean Air", "₩55bn", "of translation per ₩10 of the rate,\nplus about ₩16bn of cash cost"),
        ("Samsung / SK hynix", "90% / 98%", "of sales are made abroad, in dollars,\nso the index earns in dollars"),
    ]
    y = 0.88
    for name, number, note in rows:
        ax3.text(0.0, y, name, fontsize=10.6, color=INK, fontweight="bold", va="top")
        ax3.text(0.0, y - 0.075, number, fontsize=17, color=ACCENT, fontweight="bold", va="top")
        ax3.text(0.0, y - 0.165, note, fontsize=9.2, color=INK_SOFT, va="top", linespacing=1.45)
        y -= 0.315

    # --------------------------------------------------------------- footing
    hax.plot([0.026, 0.974], [0.205, 0.205], color=LINE, linewidth=1)
    hax.text(
        0.026,
        0.152,
        "Quarterly averages are the exchange-rate rows of iM Securities' Korea Electric Power model (13 November 2026); *4Q26 is its assumption. The dollar return is the KOSPI's won return",
        fontsize=8.8,
        color=MUTED,
        va="top",
    )
    hax.text(
        0.026,
        0.108,
        "compounded with the won's move from the Bank of Korea's end-2025 rate of ₩1,434.9 to the 10 December close of ₩1,321.2. Company figures: Maeil Business News, 7 June 2026; Newsis, 5 June 2026.",
        fontsize=8.8,
        color=MUTED,
        va="top",
    )
    hax.text(
        0.026,
        0.040,
        "Sources and links are listed at the foot of the article.",
        fontsize=8.8,
        color=GOLD,
        va="top",
    )

    path = OUT / "korea-won-exporters-two-currencies.png"
    fig.savefig(path, dpi=200, facecolor=PAPER)
    plt.close(fig)
    return path


if __name__ == "__main__":
    print(make_chart())
