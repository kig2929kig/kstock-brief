#!/usr/bin/env python3
"""Generate the infographic for the 9 December 2026 Seoul session brief.

Every figure is the one cited in the article (checked 9 December 2026):
the KOSPI close and the two stocks' moves (Korea Exchange, via Yonhap),
their share of KOSPI market value at the 8 December close (KOSPULSE,
KRX data) and foreign net selling by stock over 4-9 December (KRX, via
Financial News).

Run:  python3 scripts/make_chart_dec9.py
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


def chart_dec9() -> Path:
    fig = plt.figure(figsize=(13.4, 7.2), dpi=200)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    ax.text(0.032, 0.988, "One day, two stocks", fontsize=29, fontweight="bold",
            color=INK, va="top")
    ax.text(0.032, 0.912,
            "The KOSPI fell 1.27% on 9 December 2026 while 475 listed companies rose. "
            "Here is the arithmetic, and where the selling went.",
            fontsize=12.8, color=MUTED, va="top")
    ax.text(0.968, 0.988, "Seoul close, 9 Dec 2026", fontsize=11.2, color=MUTED,
            ha="right", va="top")

    # ------------------------------------------------ left: contribution
    ax.plot([0.032, 0.490], [0.858, 0.858], color=LINE, linewidth=1)
    ax.text(0.032, 0.828, "Where the 1.27% came from", fontsize=15.5, fontweight="bold",
            color=INK, va="top")
    ax.text(0.032, 0.788,
            "Index contribution in percentage points: weight at the 8 Dec close × the day's move",
            fontsize=10.2, color=MUTED, va="top")

    rows = [
        ("SK hynix", "20.5% of the index  ·  −3.23%", -0.66, ACCENT),
        ("Samsung Electronics", "25.0% of the index  ·  −2.46%", -0.62, ACCENT),
        ("The other 823 companies", "in aggregate", 0.01, NAVY_SOFT),
    ]

    x_zero = 0.372
    bar_scale = 0.148  # axes units per percentage point
    top = 0.712
    row_h = 0.106

    ax.plot([x_zero, x_zero], [top + 0.040, top - 2 * row_h - 0.050], color=INK_SOFT,
            linewidth=1.0)

    for i, (name, note, value, color) in enumerate(rows):
        y = top - i * row_h
        width = abs(value) * bar_scale
        x0 = x_zero - width if value < 0 else x_zero
        ax.add_patch(Rectangle((x0, y - 0.040), width, 0.062, facecolor=color,
                               edgecolor="none"))
        ax.text(0.032, y - 0.004, name, fontsize=12.8, fontweight="bold", color=INK,
                va="center")
        ax.text(0.032, y - 0.038, note, fontsize=9.6, color=MUTED, va="center")
        label = f"{value:+.2f}"
        if value < 0:
            ax.text(x0 - 0.009, y - 0.008, label, fontsize=13, fontweight="bold",
                    color=color, va="center", ha="right")
        else:
            ax.text(x0 + width + 0.009, y - 0.008, label, fontsize=13, fontweight="bold",
                    color=color, va="center", ha="left")

    ax.plot([0.032, 0.490], [0.412, 0.412], color=LINE, linewidth=0.9)
    ax.text(0.032, 0.382, "KOSPI close", fontsize=12.2, fontweight="bold", color=INK,
            va="center")
    ax.text(0.032, 0.348, "5,260.88  ·  −67.53 points  ·  −1.27%", fontsize=10.6,
            color=INK_SOFT, va="center")
    ax.text(0.490, 0.365, "the two stocks: −1.28", fontsize=12.2, fontweight="bold",
            color=ACCENT, va="center", ha="right")

    ax.text(0.032, 0.286,
            "The two memory makers are 45.5% of the index by market value. Weighted by that,\n"
            "their fall is 1.28 points of the 1.27 the index lost — the rest of the market was flat.",
            fontsize=10.4, color=INK_SOFT, va="top", linespacing=1.7)

    # ---------------------------------------- right: where the money went
    ax.plot([0.520, 0.968], [0.858, 0.858], color=LINE, linewidth=1)
    ax.text(0.520, 0.828, "Where the foreign money went", fontsize=15.5, fontweight="bold",
            color=INK, va="top")
    ax.text(0.520, 0.788,
            "Foreign net selling on the KOSPI, 4–9 December, ₩ trillion (total ₩3.59tn)",
            fontsize=10.2, color=MUTED, va="top")

    total = 3.5852
    parts = [
        ("SK hynix", 2.2532, ACCENT),
        ("Samsung Electronics", 0.7231, NAVY),
        ("All other KOSPI stocks", 0.6089, GREY),
    ]
    x_start = 0.520
    span = 0.448
    y_bar = 0.668
    bar_h = 0.080
    x = x_start
    for name, value, color in parts:
        w = value / total * span
        ax.add_patch(Rectangle((x, y_bar), w, bar_h, facecolor=color, edgecolor="none"))
        ax.text(x + w / 2, y_bar + bar_h / 2, f"{value:.2f}", ha="center", va="center",
                fontsize=13, fontweight="bold", color="white")
        x += w

    y_leg = 0.626
    for name, value, color in parts:
        ax.add_patch(Rectangle((x_start, y_leg - 0.009), 0.008, 0.018, facecolor=color,
                               edgecolor="none"))
        ax.text(x_start + 0.016, y_leg, f"{name}  {value:.2f}", fontsize=10.0,
                color=INK_SOFT, va="center")
        y_leg -= 0.040

    ax.text(0.520, 0.500,
            "83% of the four-day selling was in two memory stocks.",
            fontsize=11.0, fontweight="bold", color=ACCENT, va="top")

    # breadth strip
    ax.text(0.520, 0.454, "Breadth on the day", fontsize=11.4, fontweight="bold",
            color=INK, va="top")
    ax.text(0.520, 0.426, "Companies listed on the KOSPI, by direction",
            fontsize=9.9, color=MUTED, va="top")
    breadth = [("Rose", 475, NAVY_SOFT), ("Fell", 390, ACCENT), ("Unchanged", 44, "#c9c2b4")]
    b_total = 909
    bx = 0.520
    bw_total = 0.448
    y_b = 0.336
    for label, count, color in breadth:
        w = count / b_total * bw_total
        ax.add_patch(Rectangle((bx, y_b), w, 0.058, facecolor=color, edgecolor="none"))
        ax.text(bx + w / 2, y_b + 0.029, f"{count}", ha="center", va="center",
                fontsize=11.0, fontweight="bold", color="white")
        ax.text(bx + w / 2, y_b - 0.014, label, ha="center", va="top", fontsize=9.4,
                color=MUTED)
        bx += w

    ax.text(0.520, 0.286,
            "Trading value was ₩12.07tn, the lowest of 2026 and 19.6% below the previous\n"
            "session. The won closed at 1,319.9 per dollar, 0.3 won stronger.",
            fontsize=10.4, color=INK_SOFT, va="top", linespacing=1.7)

    # ------------------------------------------------------------- footer
    ax.plot([0.032, 0.968], [0.212, 0.212], color=LINE, linewidth=1)
    ax.text(0.032, 0.190,
            "Contribution = each stock's share of KOSPI market value at the 8 December close multiplied by its 9 December price move; "
            "for a market-value-weighted index that is the move it contributed, to two decimals.",
            fontsize=9.0, color=MUTED, va="top")
    ax.text(0.032, 0.144,
            "Sources: Korea Exchange closing data via Yonhap News Agency (9 Dec 2026); KOSPULSE weights from Korea Exchange statistics "
            "(8 Dec 2026 close); foreign net selling by stock, Korea Exchange via Financial News (9 Dec 2026); trading value and breadth, "
            "Korea Exchange via Yonhap and News1 (9 Dec 2026).",
            fontsize=9.0, color=MUTED, va="top")
    ax.text(0.032, 0.092,
            "The 823 figure counts KOSPI constituents other than Samsung Electronics and SK hynix. The breadth figures are the exchange's "
            "own counts and include preferred shares, REITs and depositary receipts, which is why they sum to more than 825.",
            fontsize=9.0, color=MUTED, va="top")
    ax.text(0.032, 0.040,
            "For information only. Not investment advice.", fontsize=9.0, color=MUTED,
            va="top")

    path = OUT / "kospi-9-dec-2026-two-stocks.png"
    fig.savefig(path, bbox_inches="tight", pad_inches=0.18)
    plt.close(fig)
    return path


if __name__ == "__main__":
    print(chart_dec9())
