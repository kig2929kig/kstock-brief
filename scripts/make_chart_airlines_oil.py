#!/usr/bin/env python3
"""Generate the infographic for the 14 December 2026 airline brief.

Every figure is the one cited in the article (checked 14 December 2026):
the four airlines' regular-session close and intraday high on 14 December
(Korea Exchange, via Yonhap, Seoul Economic Daily and MoneyToday), the
Singapore jet kerosene and Brent assessments at 16:30 Singapore time from
1 to 11 December (Reuters series via Shikyo), and Korean Air's disclosed
fuel sensitivity, fuel cost and operating profit (2025 business report and
the third-quarter 2026 provisional results).

Run:  python3 scripts/make_chart_airlines_oil.py
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

OUT = Path(__file__).resolve().parent.parent / "assets" / "images"
OUT.mkdir(parents=True, exist_ok=True)

INK = "#101c28"
INK_SOFT = "#33414f"
MUTED = "#66727e"
PAPER = "#f7f5f0"
LINE = "#e2dcd1"
NAVY = "#0f1d2e"
NAVY_SOFT = "#1b3350"
ACCENT = "#b3122f"
GREY = "#9aa7b5"
SAND = "#e3d3ba"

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


def chart() -> Path:
    fig = plt.figure(figsize=(13.6, 7.9), dpi=200)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    ax.text(0.028, 0.978, "Crude fell 6%. Jet fuel fell 3.4%.",
            fontsize=27, fontweight="bold", color=INK, va="top")
    ax.text(0.028, 0.910,
            "Four Korean airlines traded at 52-week highs on 14 December, and all four closed below their high of the day. The barrel they buy is not the one the headline quotes.",
            fontsize=12.2, color=MUTED, va="top")
    ax.text(0.972, 0.978, "Seoul close, 14 Dec 2026\nSingapore, 16:30, 1–11 Dec",
            fontsize=10.2, color=MUTED, ha="right", va="top", linespacing=1.5)

    # ------------------------------------------------------- left: session
    L = 0.028
    bar_x = 0.120
    val_x = 0.312
    ax.plot([L, val_x], [0.848, 0.848], color=LINE, linewidth=1)
    ax.text(L, 0.816, "Monday's session", fontsize=14.8, fontweight="bold",
            color=INK, va="top")
    ax.text(L, 0.778, "Change against the previous close", fontsize=9.6,
            color=MUTED, va="top")

    rows = [
        ("Korean Air", "₩32,900", 5.11, 8.31),
        ("Jeju Air", "₩10,610", 8.38, 19.00),
        ("Jin Air", "₩9,610", 10.84, 17.53),
        ("Air Busan", "₩2,430", 16.55, 19.18),
    ]
    scale = 0.0052  # axes units per percentage point
    top = 0.690
    row_h = 0.100

    for i, (name, price, close, high) in enumerate(rows):
        y = top - i * row_h
        ax.text(L, y + 0.013, name, fontsize=11.8, fontweight="bold", color=INK,
                va="center")
        ax.text(L, y - 0.021, price, fontsize=9.2, color=MUTED, va="center")
        ax.add_patch(Rectangle((bar_x, y - 0.034), high * scale, 0.026,
                               facecolor=SAND, edgecolor="none"))
        ax.add_patch(Rectangle((bar_x, y - 0.034), close * scale, 0.026,
                               facecolor=NAVY_SOFT, edgecolor="none"))
        ax.plot([bar_x + high * scale, bar_x + high * scale],
                [y - 0.040, y - 0.002], color=ACCENT, linewidth=2.0)
        ax.text(val_x, y + 0.013, f"+{close:.2f}%", fontsize=10.2,
                fontweight="bold", color=NAVY_SOFT, va="center", ha="right")
        ax.text(val_x, y - 0.021, f"high +{high:.2f}%", fontsize=8.8,
                color=ACCENT, va="center", ha="right")

    ax.add_patch(Rectangle((L, 0.322), 0.014, 0.012, facecolor=NAVY_SOFT,
                           edgecolor="none"))
    ax.text(L + 0.020, 0.328, "close", fontsize=9.0, color=INK_SOFT, va="center")
    ax.add_patch(Rectangle((L + 0.070, 0.322), 0.014, 0.012, facecolor=SAND,
                           edgecolor="none"))
    ax.text(L + 0.090, 0.328, "given back from the high of the day", fontsize=9.0,
            color=INK_SOFT, va="center")

    ax.text(L, 0.282,
            "Trinity Airways, the former T'way Air, closed +17.41%\n"
            "at ₩3,170. Korean Air traded ₩181.1bn, seventh on the KOSPI.",
            fontsize=9.0, color=INK_SOFT, va="top", linespacing=1.6)

    # ---------------------------------------------- middle: crude vs jet
    M = 0.338
    ax.plot([M, 0.648], [0.848, 0.848], color=LINE, linewidth=1)
    ax.text(M, 0.816, "The product, not the crude", fontsize=14.8,
            fontweight="bold", color=INK, va="top")
    ax.text(M, 0.778, "US$ a barrel, assessed at 16:30 Singapore",
            fontsize=9.6, color=MUTED, va="top")

    days = ["1", "2", "3", "4", "7", "8", "9", "10", "11"]
    jet = [135.73, 140.07, 137.51, 131.78, 130.92, 125.95, 126.37, 125.32, 121.07]
    brent = [91.76, 95.92, 94.49, 91.51, 93.18, 90.12, 91.07, 89.80, 85.84]

    pax = fig.add_axes([0.372, 0.360, 0.248, 0.392])
    xs = list(range(len(days)))
    pax.fill_between(xs, brent, jet, color=SAND, alpha=0.9, zorder=1)
    pax.plot(xs, jet, color=NAVY, linewidth=2.5, zorder=3, solid_capstyle="round")
    pax.plot(xs, brent, color=GREY, linewidth=2.1, linestyle=(0, (4, 2)), zorder=3)
    pax.set_ylim(74, 150)
    pax.set_xlim(-0.3, len(days) - 0.35)
    pax.set_yticks([80, 100, 120, 140])
    pax.set_xticks(xs)
    pax.set_xticklabels(days, fontsize=8.4)
    pax.tick_params(axis="y", labelsize=8.4, length=0)
    pax.tick_params(axis="x", length=0, pad=3)
    for spine in ("top", "right", "left"):
        pax.spines[spine].set_visible(False)
    pax.spines["bottom"].set_color(LINE)
    pax.grid(axis="y", color=LINE, linewidth=0.7, alpha=0.8, zorder=0)

    pax.text(2.35, 112.5, "refining margin\n$44.15 → $35.23", fontsize=8.8,
             color="#7d6033", fontweight="bold", linespacing=1.5, zorder=4)
    pax.text(7.55, 126.5, "jet kerosene\n$121.07", fontsize=8.8, color=NAVY,
             fontweight="bold", linespacing=1.5, ha="right", zorder=4)
    pax.text(7.55, 79.0, "Brent $85.84", fontsize=8.8, color=MUTED,
             fontweight="bold", ha="right", zorder=4)

    ax.text(M, 0.330,
            "Brent fell 4.4% on 11 December and jet kerosene 3.4%:\n"
            "the refining margin absorbed the difference. The vote in\n"
            "the US House and Israel's new prime minister moved the\n"
            "crude, not the refineries.",
            fontsize=9.0, color=INK_SOFT, va="top", linespacing=1.6)

    # ------------------------------------ right: what a barrel is worth
    R = 0.676
    ax.plot([R, 0.972], [0.848, 0.848], color=LINE, linewidth=1)
    ax.text(R, 0.816, "What a barrel is worth", fontsize=14.8,
            fontweight="bold", color=INK, va="top")
    ax.text(R, 0.778, "Korean Air, from its own disclosures", fontsize=9.6,
            color=MUTED, va="top")

    items = [
        ("30.5m", "barrels of jet fuel a year"),
        ("$1", "a barrel is $30.5m, about ₩40bn"),
        ("−$25.3", "a barrel since the November\naverage: ₩1.02tn a year"),
        ("₩6.74tn", "fuel cost in 2025, 28% of total cost"),
        ("37%", "fuel's share of Q3 2026 operating cost"),
    ]
    y = 0.690
    for big, small in items:
        ax.text(R, y, big, fontsize=15.2, fontweight="bold", color=ACCENT,
                va="center")
        ax.text(R + 0.112, y, small, fontsize=9.4, color=INK_SOFT, va="center",
                linespacing=1.45)
        y -= 0.080

    ax.plot([R, 0.972], [0.306, 0.306], color=LINE, linewidth=0.9)
    ax.text(R, 0.280,
            "2025 operating profit, the whole year: ₩1.54tn.\n"
            "The fuel fall since November is worth two thirds\n"
            "of it, and none of it has reached the accounts yet.",
            fontsize=9.4, color=INK, va="top", linespacing=1.7)

    # ------------------------------------------------------------ footer
    ax.plot([0.028, 0.972], [0.196, 0.196], color=LINE, linewidth=1)
    ax.text(0.028, 0.170,
            "Bars are the Korea Exchange regular-session close and the day's high against the previous close; quotes from the alternative trading system's after-hours "
            "session differ. Korean Air's\nsensitivity is from its 2025 business report (annual consumption about 30.5m barrels; $1 a barrel about $30.5m), converted at "
            "₩1,322.3 to the dollar; the 28% is on 2025 consolidated cost and the\noperating profit is the airline's separate accounts.",
            fontsize=8.2, color=MUTED, va="top", linespacing=1.6)
    ax.text(0.028, 0.092,
            "Sources: Korea Exchange via Yonhap, Seoul Economic Daily and MoneyToday (14 Dec 2026); Singapore jet kerosene and Brent front-month assessments at 16:30 Singapore, "
            "Reuters series via Shikyo (1–11 Dec 2026;\nICE settlement of Brent February was $84.77); Korean Air 2025 business report and third-quarter 2026 provisional results. "
            "For information only. Not investment advice.",
            fontsize=8.2, color=MUTED, va="top", linespacing=1.6)

    path = OUT / "korea-airlines-oil-crack-2026.png"
    fig.savefig(path, bbox_inches="tight", pad_inches=0.16)
    plt.close(fig)
    return path


if __name__ == "__main__":
    print(chart())
