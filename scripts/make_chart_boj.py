#!/usr/bin/env python3
"""Generate the infographic for the BOJ / yen carry-trade brief (13 December 2026).

Every figure is one cited in the article:
  - the BOJ's uncollateralized overnight call rate path: 0.10% after the March 2024
    exit from negative rates, 0.25% on 31 July 2024, 0.50% on 24 January 2025,
    0.75% on 19 December 2025, 1.00% on 16 June 2026, 1.25% on 18 September 2026
    (held at 1.25% on 30 October by an 8-1 vote), 1.50% expected on 18 December 2026
    (Bank of Japan, Monetary Policy Releases 2024-2026)
  - reference levels: the Federal Reserve's 4.00-4.25% target range set on 9 December
    2026, and the Bank of Korea's 3.25% set on 26 November 2026
  - JPY/KRW, won per 100 yen, on a bank quote basis: 922.23 at the end of 2025,
    817.67 on 7 December 2026 (the lowest since 9 November 2007), 820.83 on
    10 December 2026 (Bank of Korea ECOS via Hana Bank quotes; Newsis)
  - the spreads: US 2-year 4.74% on 11 December 2026 against the JGB 2-year 1.823% on
    10 December 2026 (US Treasury daily yield curve; Ministry of Finance Japan)
  - KOSPI foreign ownership 38.36% of market value on 2 December 2026, against
    41.40% at the 22 June 2026 peak (Korea Exchange via Etoday and Chosun Biz)
  - foreign net selling on the KOSPI: about 6.8tn won over six sessions from
    4 to 11 December 2026 (JoongAng Ilbo, Yonhap)

Run:  python3 scripts/make_chart_boj.py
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
    hax.text(0.026, 0.972, "The yen costs more from Friday. The exchange rate is the other leg.",
             fontsize=19.6, fontweight="bold", color=INK, va="top")
    hax.text(
        0.026,
        0.906,
        "The Bank of Japan is expected to lift its policy rate to 1.50% on 18 December, the third increase this year\n"
        "and the highest since 1995. For a yen-funded position, the borrowing cost is the smaller half of the trade.",
        fontsize=12.0,
        color=MUTED,
        va="top",
        linespacing=1.62,
    )
    hax.text(0.974, 0.972, "As of 13 December 2026", fontsize=10.6, color=MUTED,
             ha="right", va="top")
    hax.plot([0.026, 0.974], [0.838, 0.838], color=LINE, linewidth=1)

    # ------------------------------------------------ left: the policy path
    hax.text(0.046, 0.802, "Japan's policy rate, and the gaps that remain", fontsize=14.5, fontweight="bold")
    hax.text(0.046, 0.766,
             "Uncollateralized overnight call rate, %. Expected move dashed.",
             fontsize=9.8, color=MUTED)

    ax1 = fig.add_axes([0.046, 0.425, 0.425, 0.300])
    ax1.set_facecolor(PAPER)
    for side in ("top", "right"):
        ax1.spines[side].set_visible(False)
    ax1.spines["left"].set_color(LINE)
    ax1.spines["bottom"].set_color(LINE)
    ax1.grid(axis="y", color=LINE, linewidth=0.9)
    ax1.set_axisbelow(True)
    ax1.tick_params(length=0, labelsize=9.4)

    xs = [2024.32, 2024.58, 2025.06, 2025.97, 2026.46, 2026.71]
    ys = [0.10, 0.25, 0.50, 0.75, 1.00, 1.25]
    ax1.plot(xs, ys, color=NAVY, linewidth=2.3, drawstyle="steps-post", zorder=4)
    ax1.plot([2026.71, 2026.97], [1.25, 1.50], color=ACCENT, linewidth=2.3, linestyle=(0, (4, 2.4)), zorder=4)

    # reference levels: Korea and the United States
    ax1.axhline(3.25, color=TEAL, linewidth=1.2, linestyle=(0, (2, 2)), zorder=2)
    ax1.text(2027.03, 3.36, "Korea 3.25%", fontsize=8.6, color=TEAL, va="center", ha="left")
    ax1.axhspan(4.00, 4.25, color=GOLD, alpha=0.16, zorder=1)
    ax1.axhline(4.125, color=GOLD, linewidth=1.2, linestyle=(0, (2, 2)), zorder=2)
    ax1.text(2027.03, 4.16, "US 4.00–4.25%", fontsize=8.6, color="#8a6a24", va="center", ha="left")

    ax1.set_xlim(2024.25, 2027.55)
    ax1.set_ylim(0, 4.6)
    ax1.set_yticks([0, 1, 2, 3, 4])
    ax1.set_yticklabels(["0%", "1%", "2%", "3%", "4%"])
    ax1.set_xticks([2024.5, 2025.0, 2025.5, 2026.0, 2026.5])
    ax1.set_xticklabels(["mid\n2024", "2025", "mid\n2025", "2026", "mid\n2026"])

    marks = [
        (2024.58, 0.25, "0.25", (-4, 11), "right", "bottom"),
        (2025.97, 0.75, "0.75", (-4, 11), "right", "bottom"),
        (2026.46, 1.00, "1.00", (-4, 11), "right", "bottom"),
        (2026.71, 1.25, "1.25", (-10, 7), "right", "bottom"),
    ]
    for x, y, note, offset, ha, va in marks:
        ax1.annotate(note, xy=(x, y), xytext=offset, textcoords="offset points", ha=ha, va=va,
                     fontsize=9.2, color=INK_SOFT)
    ax1.scatter([2026.97], [1.50], s=54, color=ACCENT, zorder=5)
    ax1.annotate("1.50 expected\n18 December", xy=(2026.97, 1.50), xytext=(-10, 30),
                 textcoords="offset points", ha="right", va="bottom",
                 fontsize=9.4, color=ACCENT, fontweight="bold", linespacing=1.5)

    # ------------------------------------------------ right: JPY/KRW quotes
    hax.text(0.545, 0.802, "The price side: ¥100 in won", fontsize=14.5, fontweight="bold")
    hax.text(0.545, 0.766,
             "Won per 100 yen. 7 December was a 19-year low.",
             fontsize=9.8, color=MUTED)

    ax2 = fig.add_axes([0.565, 0.425, 0.375, 0.300])
    ax2.set_facecolor(PAPER)
    for side in ("top", "right", "left"):
        ax2.spines[side].set_visible(False)
    ax2.spines["bottom"].set_color(LINE)
    ax2.grid(axis="y", color=LINE, linewidth=0.9)
    ax2.set_axisbelow(True)
    ax2.tick_params(length=0, labelsize=9.4)

    labels = ["End-2025", "7 Dec 2026", "10 Dec 2026"]
    values = [922.23, 817.67, 820.83]
    colors = [GREY, ACCENT, NAVY]
    bars = ax2.bar(range(3), values, width=0.52, color=colors, zorder=3)
    ax2.set_xticks(range(3))
    ax2.set_xticklabels(labels)
    ax2.set_ylim(760, 975)
    ax2.set_yticks([800, 850, 900, 950])
    ax2.set_yticklabels(["800", "850", "900", "950"])
    for i, (bar, value) in enumerate(zip(bars, values)):
        ax2.text(i, value + 6, f"{value:,.2f}", ha="center", va="bottom",
                 fontsize=10.4, fontweight="bold", color=INK)
    ax2.annotate("lowest since November 2007\n-11.3% on the year", xy=(1, 820), xytext=(1.42, 884),
                 textcoords="data", ha="left", va="center", fontsize=9.2, color=INK_SOFT,
                 linespacing=1.6,
                 arrowprops=dict(arrowstyle="-", color=MUTED, linewidth=0.9))

    # ------------------------------------------------- bottom: the numbers
    tiles = [
        ("BOJ policy rate, 18 December", "1.25 → 1.50%", "expected; third hike in 2026", ACCENT),
        ("US–Japan, 2-year spread", "2.92pp", "UST 4.74% vs JGB 1.823%", GOLD),
        ("Foreign share of KOSPI", "38.36%", "2 Dec; 41.40% at the June peak", TEAL),
        ("Foreign net selling, KOSPI", "-6.8tn", "six sessions, 4-11 December", NAVY),
    ]
    for i, (label, value, note, color) in enumerate(tiles):
        x = 0.046 + i * 0.2325
        hax.add_patch(FancyBboxPatch((x, 0.122), 0.217, 0.196,
                                     boxstyle="round,pad=0.004,rounding_size=0.008",
                                     linewidth=1, edgecolor=LINE, facecolor=CARD))
        hax.plot([x + 0.012, x + 0.012], [0.148, 0.292], color=color, linewidth=2.6,
                 solid_capstyle="round")
        hax.text(x + 0.026, 0.294, label, fontsize=9.3, color=MUTED, va="top")
        hax.text(x + 0.026, 0.248, value, fontsize=17, fontweight="bold", color=INK, va="top")
        hax.text(x + 0.026, 0.180, note, fontsize=9.1, color=INK_SOFT, va="top")

    hax.text(
        0.026,
        0.078,
        "KOSPI on 11 December: 5,064.32, -5.36%. Foreign net selling over the six sessions to 11 December: about 6.8tn won.",
        fontsize=9.4,
        color=INK_SOFT,
        va="bottom",
    )
    hax.text(
        0.026,
        0.046,
        "Sources: Bank of Japan policy statements 2024-2026 and the December release calendar; Federal Reserve, 9 December 2026; Bank of Korea, 3.25%, 26 November 2026;",
        fontsize=8.0,
        color=MUTED,
        va="bottom",
    )
    hax.text(
        0.026,
        0.020,
        "Bank of Korea ECOS and Hana Bank quotes via Newsis and SBS; Korea Exchange foreign holdings via Etoday and Chosun Biz. Figures checked 13 December 2026.",
        fontsize=8.0,
        color=MUTED,
        va="bottom",
    )

    out = OUT / "korea-boj-yen-carry-trade.png"
    fig.savefig(out, dpi=200, facecolor=PAPER)
    plt.close(fig)
    return out


if __name__ == "__main__":
    print(make_chart())
