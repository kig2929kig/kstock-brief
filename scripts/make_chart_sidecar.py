#!/usr/bin/env python3
"""Generate the infographic for the sidecar and circuit-breaker brief (11 December 2026).

Every figure is the one cited in the article:
  - the 11 December session: previous close 5,351.09, open 5,139.76 (-3.95%),
    morning high 5,192.66, low 5,064.08, close 5,064.32 (-5.36%)
  - the sidecar disclosure at 09:07:06: the KOSPI 200 futures contract with the
    highest volume on 10 December (the mini contract) at 777.42 against a
    reference price of 820.26, -42.84 points or -5.22% (KIND disclosure 99405)
  - program trading -1.8525tn won (arbitrage -465bn, non-arbitrage -1.8060tn)
    and foreign net selling -2.6918tn won, both regular session
  - the thresholds: sidecar 5% of the futures reference price, circuit breaker
    stages at 8%, 15% and 20% of the previous close of the index
  - 2026 counts: 65 KOSPI sidecars (35 sell, 30 buy) against 26 in all of 2008;
    ten KOSPI circuit breakers by 17 October against six in 1998-2024

Run:  python3 scripts/make_chart_sidecar.py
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
    hax.text(0.026, 0.972, "A five-minute brake in a 5.36% fall", fontsize=23,
             fontweight="bold", color=INK, va="top")
    hax.text(
        0.026,
        0.905,
        "Korea's sidecar and its circuit breakers watch different prices and stop different things.\n"
        "On Friday 11 December the sidecar froze program selling at 9:07, and the market still closed 5.36% lower.",
        fontsize=12.2,
        color=MUTED,
        va="top",
        linespacing=1.62,
    )
    hax.text(0.974, 0.972, "As of 11 December 2026", fontsize=10.6, color=MUTED,
             ha="right", va="top")
    hax.plot([0.026, 0.974], [0.838, 0.838], color=LINE, linewidth=1)

    # ------------------------------------------------ left: the session
    hax.text(0.052, 0.800, "The KOSPI on 11 December", fontsize=14.5, fontweight="bold")
    hax.text(0.052, 0.762, "Session markers, not the full intraday path. Index points.",
             fontsize=9.8, color=MUTED)

    ax1 = fig.add_axes([0.052, 0.445, 0.395, 0.285])
    ax1.set_facecolor(PAPER)
    for side in ("top", "right", "left"):
        ax1.spines[side].set_visible(False)
    ax1.spines["bottom"].set_color(LINE)
    ax1.grid(axis="y", color=LINE, linewidth=0.9)
    ax1.set_axisbelow(True)
    ax1.tick_params(axis="y", length=0, labelsize=9.5)
    ax1.tick_params(axis="x", length=0, labelsize=9.5)

    values = [5351.09, 5139.76, 5192.66, 5064.32]
    labels = ["Thursday\nclose", "Open", "Morning\nhigh", "Close"]
    ax1.axhline(5351.09, color=GREY, linewidth=0.9, linestyle=(0, (4, 3)), zorder=1)
    ax1.plot(range(len(values)), values, color=NAVY, linewidth=2.2, marker="o",
             markersize=6, markerfacecolor=PAPER, markeredgewidth=2, zorder=3)
    ax1.scatter([0], [5351.09], color=GREY, s=46, zorder=4)
    ax1.scatter([3], [5064.32], color=ACCENT, s=62, zorder=4)
    ax1.set_xlim(-0.42, 3.78)
    ax1.set_ylim(4980, 5470)
    ax1.set_yticks([5000, 5100, 5200, 5300, 5400])
    ax1.set_yticklabels(["5,000", "5,100", "5,200", "5,300", "5,400"])
    ax1.set_xticks(range(len(labels)))
    ax1.set_xticklabels(labels)

    notes = [
        ("5,351.09", (10, 6), "left", "bottom", INK, "bold"),
        ("5,139.76\n-3.95%", (-8, -10), "right", "top", INK_SOFT, "normal"),
        ("5,192.66", (0, 12), "center", "bottom", INK_SOFT, "normal"),
        ("5,064.32\n-5.36%", (12, 0), "left", "center", ACCENT, "bold"),
    ]
    for i, (note, offset, ha, va, color, weight) in enumerate(notes):
        ax1.annotate(note, xy=(i, values[i]), xytext=offset, textcoords="offset points",
                     ha=ha, va=va, fontsize=9.8, color=color, fontweight=weight,
                     linespacing=1.5)

    # ---------------------------------------- right: the mechanism ladder
    hax.text(0.505, 0.800, "Two valves, two yardsticks", fontsize=14.5, fontweight="bold")
    hax.text(0.505, 0.762,
             "Sidecar: futures vs reference price. Circuit breaker: index vs previous close.",
             fontsize=9.8, color=MUTED)

    rows = [
        ("Sidecar  |  KOSPI 200 futures", "5%",
         "One minute below the reference price:\nsell-side program quotes frozen 5 minutes",
         GOLD),
        ("Circuit breaker, stage 1  |  KOSPI", "8%",
         "One minute below the previous close:\nevery stock halted for 20 minutes",
         ACCENT),
        ("Circuit breaker, stage 2  |  KOSPI", "15%",
         "A further 1% below the stage-1 level:\nanother 20-minute halt", ACCENT),
        ("Circuit breaker, stage 3  |  KOSPI", "20%",
         "A further 1% below the stage-2 level:\nmarket closes for the day", ACCENT),
    ]
    top = 0.735
    height = 0.059
    gap = 0.012
    for i, (label, pct, detail, color) in enumerate(rows):
        y = top - i * (height + gap) - height
        hax.add_patch(FancyBboxPatch((0.505, y), 0.469, height,
                                     boxstyle="round,pad=0.002,rounding_size=0.006",
                                     linewidth=0, facecolor=CARD))
        hax.plot([0.505, 0.505], [y + 0.005, y + height - 0.005], color=color, linewidth=2.6,
                 solid_capstyle="round")
        hax.text(0.518, y + height - 0.011, label, fontsize=9.6, color=MUTED, va="top")
        hax.text(0.686, y + height / 2 - 0.002, pct, fontsize=16, fontweight="bold",
                 color=color, va="center")
        hax.text(0.728, y + height / 2 + 0.001, detail, fontsize=9.3, color=INK_SOFT,
                 va="center", linespacing=1.5)

    # ------------------------------------------------- bottom: the numbers
    tiles = [
        ("KOSPI 200 futures at 9:07:06", "777.42", "reference 820.26, -5.22%"),
        ("Foreign net selling, KOSPI", "-2.6918tn", "sixth straight session"),
        ("Program trading, KOSPI", "-1.8525tn", "arbitrage -465bn"),
        ("USD/KRW at 15:30", "1,327.7", "+6.5 won on the day"),
    ]
    for i, (label, value, note) in enumerate(tiles):
        x = 0.026 + i * 0.243
        hax.add_patch(FancyBboxPatch((x, 0.118), 0.226, 0.190,
                                     boxstyle="round,pad=0.004,rounding_size=0.008",
                                     linewidth=1, edgecolor=LINE, facecolor=CARD))
        hax.text(x + 0.014, 0.292, label, fontsize=9.4, color=MUTED, va="top")
        hax.text(x + 0.014, 0.244, value, fontsize=19, fontweight="bold", color=INK, va="top")
        hax.text(x + 0.014, 0.182, note, fontsize=9.4, color=INK_SOFT, va="top")

    hax.text(
        0.026,
        0.068,
        "Sidecars in 2026: 65 on the KOSPI (35 sell, 30 buy) against 26 in all of 2008.    "
        "Circuit breakers on the KOSPI: 10 by 17 October 2026 against 6 in 1998-2024.",
        fontsize=9.6,
        color=INK_SOFT,
        va="bottom",
    )
    hax.text(
        0.026,
        0.022,
        "Sources: Korea Exchange sidecar disclosure 99405 and market data; Yonhap, Seoul Shinmun, MoneyToday; "
        "Korea Herald; Digital Daily. Figures checked 12 December 2026.",
        fontsize=8.4,
        color=MUTED,
        va="bottom",
    )

    out = OUT / "korea-sidecar-circuit-breakers.png"
    fig.savefig(out, dpi=200, facecolor=PAPER)
    plt.close(fig)
    return out


if __name__ == "__main__":
    print(make_chart())
