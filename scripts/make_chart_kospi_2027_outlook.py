#!/usr/bin/env python3
"""Generate the infographic for K-Stock Brief #31 (31 December 2026).

2027 KOSPI outlook: eight Korean brokerages' 2027 trading-range forecasts
against five global investment banks' point targets and the 2026 year-end
close.

Sources (all December 2026):
  - Eight Korean brokerages, 2027 KOSPI band, Yonhap Infomax table as of
    23 December 2026, reported by Yonhap News on 31 December 2026
    (AKR20261230084300008) and 23 December 2026 (AKR20261222137600008),
    and by Hankyoreh on 21 December 2026:
      KB Securities         5,100 - 9,000
      Meritz Securities     4,500 - 8,700
      Samsung Securities    5,000 - 8,500
      Korea Investment      4,700 - 8,300
      Kiwoom Securities     4,300 - 8,100
      Shinhan Securities    5,000 - 8,000
      Hana Securities       4,300 - 8,000
      Daishin Securities    4,300 - 7,500
  - Global IB point targets (basic scenario):
      JPMorgan        7,200  (8 Dec 2026; from 12,500; bull 9,000, bear 5,000)
      Goldman Sachs   7,500  (Nov 2026; from 9,000 in Oct, 12,000 in Jun)
      Morgan Stanley  7,000  (Nov 2026; from 9,000; bull 9,000, bear 4,000)
      Citi            7,500  (9 Dec 2026; from 10,000)
      UBS             7,500  (Oct 2026; from 8,000)
  - 2026 year-end close: KOSPI 5,177.80 on 30 December 2026 (+22.9% on
    the year; record close 9,114.55 on 22 June 2026).
"""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Patch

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

MINUS = "\u2212"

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

CLOSE = 5177.80
XMAX = 11200

BROKERS = [
    ("KB Securities", 5100, 9000),
    ("Meritz Securities", 4500, 8700),
    ("Samsung Securities", 5000, 8500),
    ("Korea Investment", 4700, 8300),
    ("Kiwoom Securities", 4300, 8100),
    ("Shinhan Securities", 5000, 8000),
    ("Hana Securities", 4300, 8000),
    ("Daishin Securities", 4300, 7500),
]

GLOBAL_IBS = [
    ("JPMorgan", 7200, "8 Dec; cut from 12,500 (bull 9,000, bear 5,000)"),
    ("Goldman Sachs", 7500, "Nov; cut from 9,000 in Oct, 12,000 in Jun"),
    ("Morgan Stanley", 7000, "Nov; cut from 9,000 (bull 9,000, bear 4,000)"),
    ("Citi", 7500, "9 Dec; cut from 10,000"),
    ("UBS", 7500, "Oct; cut from 8,000"),
]


def main() -> Path:
    fig = plt.figure(figsize=(14.4, 9.4))
    ax = fig.add_axes([0.176, 0.238, 0.784, 0.668])

    ax.set_facecolor("none")
    for side in ("top", "right", "left", "bottom"):
        ax.spines[side].set_visible(False)

    # ------------------------------------------------------------ broker rows
    y_broker = [12.5 - i * 1.0 for i in range(len(BROKERS))]  # 12.5 .. 5.5
    for y, (name, low, high) in zip(y_broker, BROKERS):
        ax.barh(y, high - low, left=low, height=0.60, color=NAVY, alpha=0.90,
                edgecolor=PAPER, linewidth=0.8, zorder=3)
        ax.text(low - 45, y, f"{low:,}", ha="right", va="center",
                fontsize=8.8, color=INK_SOFT)
        ax.text(high + 45, y, f"{high:,}", ha="left", va="center",
                fontsize=9.0, color=INK, fontweight="bold")
        ax.text(9800, y, f"{high - low:,} pts", ha="left", va="center",
                fontsize=7.9, color=MUTED)
        lo_pct = (low / CLOSE - 1) * 100
        hi_pct = (high / CLOSE - 1) * 100
        ax.text(XMAX - 50, y, f"{MINUS}{abs(lo_pct):.1f}%  /  +{hi_pct:.1f}%",
                ha="right", va="center", fontsize=7.7, color=MUTED)

    # -------------------------------------------------------------- IB rows
    y_ib = [3.90 - j * 0.92 for j in range(len(GLOBAL_IBS))]  # 3.90 .. 0.22
    for y, (name, target, note) in zip(y_ib, GLOBAL_IBS):
        ax.plot([target], [y], marker="D", markersize=8.4, color=TEAL,
                markeredgecolor=PAPER, markeredgewidth=0.9, zorder=6,
                linestyle="none")
        ax.text(target + 95, y, f"{target:,}", ha="left", va="center",
                fontsize=9.0, color=TEAL, fontweight="bold")
        ax.text(target + 560, y, note, ha="left", va="center",
                fontsize=7.6, color=INK_SOFT)
        pct = (target / CLOSE - 1) * 100
        ax.text(XMAX - 50, y, f"+{pct:.1f}%", ha="right", va="center",
                fontsize=7.7, color=MUTED)

    # ------------------------------------------------------- reference lines
    ax.axvline(CLOSE, color=ACCENT, lw=1.7, ls=(0, (5, 3)), zorder=5)
    ib_avg = sum(t for _, t, _ in GLOBAL_IBS) / len(GLOBAL_IBS)
    ax.plot([ib_avg, ib_avg], [-0.28, y_ib[0] + 0.42], color=TEAL, lw=1.0,
            ls=(0, (1.5, 2.2)), zorder=4)

    # separator between the two groups
    ax.axhline(4.68, color=LINE, lw=0.9, zorder=1)

    # ------------------------------------------------------- top annotations
    ax.text(XMAX - 50, 13.06, "ceiling 9,000  (+73.8% vs 2026 close)",
            ha="right", va="center", fontsize=8.2, color=INK, fontweight="bold")
    ax.text(9800, 13.42, "band width", ha="left", va="center", fontsize=7.4,
            color=MUTED)
    ax.text(XMAX - 50, 13.42, "vs 2026 close: floor / ceiling", ha="right",
            va="center", fontsize=7.4, color=MUTED)

    ax.text(-0.002, 13.42, "KOREAN BROKERAGES  —  2027 trading-range forecasts (low to high)",
            transform=ax.get_yaxis_transform(), ha="left", va="center",
            fontsize=8.8, color=NAVY, fontweight="bold", zorder=7,
            bbox=dict(facecolor=PAPER, edgecolor="none", pad=1.6))
    ax.text(-0.002, 4.46, "GLOBAL INVESTMENT BANKS  —  2027 point targets (basic scenario)",
            transform=ax.get_yaxis_transform(), ha="left", va="center",
            fontsize=8.8, color=TEAL, fontweight="bold", zorder=7,
            bbox=dict(facecolor=PAPER, edgecolor="none", pad=1.6))

    # ------------------------------------------------------- bottom labels
    ax.text(ib_avg + 70, -0.52,
            f"Five-IB average {ib_avg:,.0f}  (+{(ib_avg / CLOSE - 1) * 100:.1f}%)",
            ha="left", va="center", fontsize=7.6, color=TEAL)
    ax.text(CLOSE + 70, -0.52,
            f"dashed line: 2026 close {CLOSE:,.2f} (+22.9% in 2026)",
            ha="left", va="center", fontsize=7.6, color=ACCENT)

    # ------------------------------------------------------------ axis setup
    labels = [b[0] for b in BROKERS] + [g[0] for g in GLOBAL_IBS]
    ys = y_broker + y_ib
    ax.set_yticks(ys)
    ax.set_yticklabels(labels, fontsize=9.2, color=INK)
    for tick, is_ib in zip(ax.yaxis.get_major_ticks(), [False] * 8 + [True] * 5):
        tick.label1.set_color(TEAL if is_ib else INK)
        tick.label1.set_fontweight("bold" if is_ib else "normal")
    ax.tick_params(axis="y", length=0, pad=6)

    ax.set_xlim(4000, XMAX)
    ax.set_ylim(-0.80, 13.85)
    ax.set_xticks([4000, 4500, 5000, 5500, 6000, 6500, 7000, 7500, 8000, 8500, 9000, 9500])
    ax.set_xticklabels([f"{v:,}" for v in range(4000, 9501, 500)], fontsize=8.0)
    ax.tick_params(axis="x", length=0, pad=4)
    ax.grid(axis="x", color=LINE, lw=0.55, zorder=0)

    # ------------------------------------------------------------- headline
    fig.text(0.052, 0.975,
             "2027 KOSPI outlook: eight Korean brokerages see a 4,300–9,000 band, global IBs 7,000–7,500",
             fontsize=16.8, color=INK, fontweight="bold", va="top")
    fig.text(0.052, 0.943,
             "2027 range forecasts (low to high) from the eight major Korean brokerages and point targets from five global investment banks,",
             fontsize=9.0, color=INK_SOFT, va="top")
    fig.text(0.052, 0.921,
             "against the KOSPI's 2026 close of 5,177.80 on 30 December 2026. Highest ceiling (9,000) minus lowest floor (4,300): 4,700 points.",
             fontsize=9.0, color=INK_SOFT, va="top")

    # ------------------------------------------------------------- footnotes
    foot = [
        "How to read it. A band is a brokerage's estimate of the range the KOSPI will trade in during 2027, not a year-end target. Global IB rows show each bank's basic-scenario 2027 target.",
        "Sources for the eight bands: Yonhap News, 31 December 2026 (Yonhap Infomax 8-firm table as of 23 December 2026; 23 December 2026 report), and Hankyoreh, 21 December 2026. Sources for the global IBs:",
        "JPMorgan (8 Dec 2026), Goldman Sachs (Nov 2026), Morgan Stanley (Nov 2026), Citi (9 Dec 2026) and UBS (Oct 2026), as reported by Yonhap, Hankyoreh, Financial News, Maeil Business and Edaily in December 2026.",
        "Averages across the eight brokerages: floor 4,650 (" + MINUS + "10.2% vs the 2026 close), ceiling 8,262.5 (+59.6%), midpoint 6,456 (+24.7%), average band width 3,612.5 points.",
        "Also published: Hanwha Investment 5,000–9,300; NH Investment 4,500–7,000; Yuanta 4,000–7,300; Daol 4,710–6,850; LS 4,300–6,500; Macquarie 5,000–10,000; Nomura 7,500–8,000 by end-H1 2027.",
        "Kiwoom's floor was 5,100 in its October report and 4,300 in the Infomax table (4,200 in a 22 December interview). A year ago brokers gave the 2026 band as 3,500–5,500; the KOSPI peaked at 9,114.55 on 22 June 2026 and closed the year at 5,177.80.",
        "Estimates, not predictions. Not investment advice.",
    ]
    y = 0.212
    for i, line in enumerate(foot):
        fig.text(0.052, y, line, fontsize=6.9,
                 color=INK_SOFT if i < 4 else MUTED, va="top")
        y -= 0.0205

    fig.text(0.052, 0.028,
             "K-Stock Brief  ·  31 December 2026  ·  Sources: Yonhap News / Hankyoreh (Dec 2026); company and press reports on the global IB targets (Dec 2026).",
             fontsize=6.9, color=MUTED, va="bottom")
    fig.text(0.948, 0.028, "Not investment advice", fontsize=6.9, color=MUTED,
             va="bottom", ha="right")

    out = OUT / "korea-kospi-2027-outlook-jeongmi.png"
    fig.savefig(out, dpi=200)
    plt.close(fig)
    return out


if __name__ == "__main__":
    print(main())
