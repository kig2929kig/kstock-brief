#!/usr/bin/env python3
"""Generate the infographic for the 22 December 2026 K-Stock Brief.

Every figure below is one cited in the article.

  - KOSPI intraday, 22 December 2026, KST (Korea Exchange): previous close
    5,290.34 (21 December); opened 5,261.63 (-28.71, -0.54%) at 09:00;
    5,288.04 (-0.04%) at 09:02 (Yonhap, 09:06); 5,229.01 (-1.16%) at 09:17
    (Aju News); 5,238.86 (-0.97%) at 09:20 (NewsPim); 5,240.42 (-0.94%) at
    09:25 (Straight News); 5,232.11 (-58.23, -1.10%) at 09:28 (Yonhap);
    5,197.02 (-93.32, -1.76%) at 10:00 after an intraday low of 5,192.22
    (Dailian). Reported prints joined by straight lines; not a
    minute-by-minute tape, and not a closing price.
  - US close, 21 December 2026: S&P 500 7,349.16 (+0.66%), Dow 49,799.83
    (+0.45%), Nasdaq 25,017.28 (+0.52%), Russell 2000 2,695.66 (+0.32%);
    Philadelphia Semiconductor Index 10,125.62 (-0.67%), down as much as
    2.70% intraday; Broadcom +2.24%, Nvidia +0.16%, Micron -0.79%,
    SK hynix ADR -0.67%, AMD -1.54%, ASML ADR -1.80%, Lam Research -3.07%,
    Applied Materials -3.20%, KLA -3.78%.
  - Korea, 09:28 KST, 22 December 2026 (Yonhap): KOSPI 5,232.11 (-1.10%),
    KOSDAQ 750.01 (-1.21%); Hyundai Motor +2.87%, Kia +2.71%, KB Financial
    +2.00%, AhnLab +1.52%, SK Square -1.36%, LG Energy Solution -2.13%,
    Samsung Electronics -2.16%, Samsung Electro-Mechanics -2.40%, SK hynix
    -2.57%, Samsung Life -2.64%, EO Technics -3.61%, Wonik IPS -4.02%,
    Jusung Engineering -4.78%, Rainbow Robotics -4.93%. Sectors: transport
    equipment and parts +2.14%, electrical and electronic -2.38%.
  - Investor flows, 09:28 KST, Korea Exchange main board (Yonhap), in
    billions of won: KOSPI foreigners -457.5, institutions -167.6,
    individuals +611.9; KOSPI 200 futures foreigners +177.1; KOSDAQ
    foreigners -318.9, institutions +116.9, individuals +238.5.
    Provisional intraday figures; Nextrade is counted separately.

Run:  python3 scripts/make_chart_match_act.py
"""

from __future__ import annotations

from datetime import time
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
GREY = "#9aa7b5"
ACCENT = "#b3122f"
TEAL = "#1f5f6b"
SAND = "#d9cbb3"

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


def minutes(t: time) -> float:
    return t.hour * 60 + t.minute


def panel_path(ax) -> None:
    prev = 5290.34
    pts = [
        (time(9, 0), 5261.63),
        (time(9, 2), 5288.04),
        (time(9, 17), 5229.01),
        (time(9, 20), 5238.86),
        (time(9, 25), 5240.42),
        (time(9, 28), 5232.11),
        (time(10, 0), 5197.02),
    ]
    xs = [minutes(p[0]) for p in pts]
    ys = [p[1] for p in pts]

    ax.axhline(prev, color=GREY, lw=1.0, ls=(0, (4, 3)), zorder=1)
    ax.text(minutes(time(10, 22)), prev + 4,
            "dashed: 21 Dec close 5,290.34", fontsize=8.0, color=MUTED,
            ha="right", va="bottom")

    ax.axvline(minutes(time(9, 28)), color=ACCENT, lw=0.9,
               ls=(0, (2, 3)), zorder=1)
    ax.text(minutes(time(9, 27)), 5174,
            "09:28 snapshot: 5,232.11", fontsize=8.2, color=ACCENT,
            fontweight="bold", ha="right", va="bottom")

    ax.plot(xs, ys, color=NAVY, lw=1.9, zorder=3, solid_joinstyle="round")
    for x, y in zip(xs, ys):
        ax.plot([x], [y], "o", ms=3.4, color=NAVY, zorder=4,
                markeredgecolor=PAPER, markeredgewidth=0.8)

    ax.annotate("09:00 open 5,261.63", xy=(minutes(time(9, 0)), 5261.63),
                xytext=(minutes(time(8, 51)), 5240.0),
                fontsize=8.0, color=INK, fontweight="bold", ha="left",
                va="top",
                arrowprops=dict(arrowstyle="-", color=INK_SOFT, lw=0.8,
                                shrinkA=2, shrinkB=3))

    ax.annotate("09:02 5,288.04 (about flat)", xy=(minutes(time(9, 2)), 5288.04),
                xytext=(minutes(time(9, 12)), 5304.0),
                fontsize=8.2, color=INK, fontweight="bold", ha="left",
                va="bottom",
                arrowprops=dict(arrowstyle="-", color=INK_SOFT, lw=0.8,
                                shrinkA=2, shrinkB=3))

    ax.annotate("10:00 5,197.02\n" + MINUS + "1.76%; low 5,192.22",
                xy=(minutes(time(10, 0)), 5197.02),
                xytext=(minutes(time(10, 3)), 5207.0),
                fontsize=8.2, color=ACCENT, fontweight="bold", ha="left",
                va="bottom", linespacing=1.4,
                arrowprops=dict(arrowstyle="-", color=ACCENT, lw=0.9,
                                shrinkA=2, shrinkB=3))

    ax.set_xlim(minutes(time(8, 50)), minutes(time(10, 25)))
    ax.set_ylim(5170, 5312)
    ticks = [(9, 0), (9, 15), (9, 30), (9, 45), (10, 0), (10, 15)]
    ax.set_xticks([minutes(time(h, m)) for h, m in ticks])
    ax.set_xticklabels([f"{h:02d}:{m:02d}" for h, m in ticks], fontsize=8.6)
    yticks = [5180, 5210, 5240, 5270, 5300]
    ax.set_yticks(yticks)
    ax.set_yticklabels([f"{v:,}" for v in yticks], fontsize=8.4)
    ax.grid(axis="y", color=LINE, lw=0.6, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)

    panel_title(ax, "1", "Down 1.10% by 09:28 KST",
                "KOSPI, 22 December 2026, KST intraday prints. Not a closing price; dots are reported prints joined by straight lines.")


def panel_us(ax) -> None:
    rows = [
        ("Broadcom", 2.24, TEAL),
        ("S&P 500", 0.66, NAVY),
        ("Nasdaq Composite", 0.52, NAVY),
        ("Dow Jones", 0.45, NAVY),
        ("Russell 2000", 0.32, NAVY),
        ("Nvidia", 0.16, TEAL),
        ("Micron", -0.79, ACCENT),
        ("SK hynix ADR", -0.67, ACCENT),
        ("Philadelphia Semiconductor (SOX)", -0.67, ACCENT),
        ("AMD", -1.54, ACCENT),
        ("ASML ADR", -1.80, ACCENT),
        ("Lam Research", -3.07, ACCENT),
        ("Applied Materials", -3.20, ACCENT),
        ("KLA", -3.78, ACCENT),
    ]
    y = len(rows) - 1
    for name, value, colour in rows:
        ax.barh(y, value, height=0.62, color=colour, edgecolor=PAPER,
                linewidth=0.8, zorder=3)
        if value >= 0:
            ax.text(value + 0.18, y, f"+{value:.2f}%", va="center", ha="left",
                    fontsize=8.2, color=colour, fontweight="bold")
            ax.text(-0.18, y, name, va="center", ha="right", fontsize=8.4,
                    color=INK)
        else:
            ax.text(value - 0.18, y, f"{value:.2f}%".replace("-", MINUS),
                    va="center", ha="right", fontsize=8.2, color=colour,
                    fontweight="bold")
            ax.text(0.18, y, name, va="center", ha="left", fontsize=8.4,
                    color=INK)
        y -= 1
    ax.axvline(0, color=INK_SOFT, lw=0.9, zorder=2)
    ax.set_xlim(-6.4, 5.4)
    ax.set_ylim(-1.9, len(rows) - 0.1)
    ax.set_yticks([])
    ax.set_xticks([-4, -2, 0, 2])
    ax.set_xticklabels([MINUS + "4", MINUS + "2", "0", "+2"], fontsize=8.3)
    ax.grid(axis="x", color=LINE, lw=0.6, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)
    ax.text(-6.3, -1.25,
            "SOX 10,125.62 (" + MINUS + "0.67%), down as much as 2.70% intraday.\nUS 10-year yield 5.01% (5.008% close; 5.02% Treasury curve).",
            fontsize=7.7, color=INK_SOFT, va="top", ha="left",
            bbox=dict(facecolor=PAPER, edgecolor="none", pad=1.5))

    panel_title(ax, "2", "Wall Street rose a fourth day; the toolmakers fell",
                "Close-to-close, 21 December 2026 (US). Three major indices +0.3% to +0.7%; chip equipment -3% to -4%.")


def panel_korea(ax) -> None:
    rows = [
        ("Hyundai Motor", 2.87, TEAL),
        ("Kia", 2.71, TEAL),
        ("KB Financial", 2.00, TEAL),
        ("AhnLab (KOSDAQ)", 1.52, TEAL),
        ("KOSPI", -1.10, NAVY),
        ("KOSDAQ", -1.21, NAVY),
        ("SK Square", -1.36, ACCENT),
        ("LG Energy Solution", -2.13, ACCENT),
        ("Samsung Electronics", -2.16, ACCENT),
        ("Samsung Electro-Mechanics", -2.40, ACCENT),
        ("SK hynix", -2.57, ACCENT),
        ("Samsung Life", -2.64, ACCENT),
        ("EO Technics", -3.61, ACCENT),
        ("Wonik IPS", -4.02, ACCENT),
        ("Jusung Engineering", -4.78, ACCENT),
        ("Rainbow Robotics", -4.93, ACCENT),
    ]
    y = len(rows) - 1
    for name, value, colour in rows:
        ax.barh(y, value, height=0.62, color=colour, edgecolor=PAPER,
                linewidth=0.8, zorder=3)
        if value >= 0:
            ax.text(value + 0.18, y, f"+{value:.2f}%", va="center", ha="left",
                    fontsize=8.2, color=colour, fontweight="bold")
            ax.text(-0.18, y, name, va="center", ha="right", fontsize=8.4,
                    color=INK)
        else:
            ax.text(value - 0.18, y, f"{value:.2f}%".replace("-", MINUS),
                    va="center", ha="right", fontsize=8.2, color=colour,
                    fontweight="bold")
            ax.text(0.18, y, name, va="center", ha="left", fontsize=8.4,
                    color=INK)
        y -= 1
    ax.axvline(0, color=INK_SOFT, lw=0.9, zorder=2)
    ax.set_xlim(-8.4, 6.2)
    ax.set_ylim(-2.1, len(rows) - 0.1)
    ax.set_yticks([])
    ax.set_xticks([-5, -2.5, 0, 2.5, 5])
    ax.set_xticklabels([MINUS + "5", MINUS + "2.5", "0", "+2.5", "+5"], fontsize=8.3)
    ax.grid(axis="x", color=LINE, lw=0.6, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)
    ax.text(-8.3, -1.45,
            "09:28 KST, 22 December. Sectors: transport equipment and parts +2.14%, electrical and electronic " + MINUS + "2.38%.",
            fontsize=7.7, color=INK_SOFT, va="top", ha="left",
            bbox=dict(facecolor=PAPER, edgecolor="none", pad=1.5))

    panel_title(ax, "3", "Chipmakers and toolmakers fell; autos and banks rose",
                "Intraday moves at 09:28 KST, 22 December 2026, Korea Exchange. Not closing prices.")


def panel_flows(ax) -> None:
    rows = [
        ("KOSPI individuals", 611.9, TEAL),
        ("KOSPI 200 futures, foreigners", 177.1, TEAL),
        ("KOSPI institutions", -167.6, GREY),
        ("KOSPI foreigners (13th day)", -457.5, ACCENT),
        ("KOSDAQ individuals", 238.5, TEAL),
        ("KOSDAQ institutions", 116.9, TEAL),
        ("KOSDAQ foreigners", -318.9, ACCENT),
    ]
    y = len(rows) - 1
    for name, value, colour in rows:
        ax.barh(y, value, height=0.60, color=colour, edgecolor=PAPER,
                linewidth=0.8, zorder=3)
        if value >= 0:
            ax.text(value + 18, y, f"+{value:,.1f}", va="center", ha="left",
                    fontsize=8.2, color=colour, fontweight="bold")
            ax.text(-18, y, name, va="center", ha="right", fontsize=8.4,
                    color=INK)
        else:
            ax.text(value - 18, y, f"{value:,.1f}".replace("-", MINUS),
                    va="center", ha="right", fontsize=8.2, color=colour,
                    fontweight="bold")
            ax.text(18, y, name, va="center", ha="left", fontsize=8.4,
                    color=INK)
        y -= 1
    ax.axvline(0, color=INK_SOFT, lw=0.9, zorder=2)
    ax.set_xlim(-980, 980)
    ax.set_ylim(-1.6, len(rows) - 0.1)
    ax.set_yticks([])
    ax.set_xticks([-500, 0, 500])
    ax.set_xticklabels([MINUS + "500", "0", "+500"], fontsize=8.3)
    ax.grid(axis="x", color=LINE, lw=0.6, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)
    ax.text(-965, -1.05,
            "Billions of won. Korea Exchange main board, intraday at 09:28 KST: provisional, excludes Nextrade.",
            fontsize=7.7, color=INK_SOFT, va="top", ha="left",
            bbox=dict(facecolor=PAPER, edgecolor="none", pad=1.5))

    panel_title(ax, "4", "Foreigners sold a 13th straight day, and bought futures",
                "Net buying by investor, 09:28 KST, 22 December 2026 (Korea Exchange main board, provisional).")


def main() -> Path:
    fig = plt.figure(figsize=(15.2, 12.4))
    gs = fig.add_gridspec(2, 2, left=0.065, right=0.955, top=0.790, bottom=0.185,
                          wspace=0.28, hspace=0.70, width_ratios=[1.0, 1.0])

    fig.text(0.065, 0.958,
             "The House voted 331" + MINUS + "0 on chip export controls. Seoul sold the chipmakers.",
             fontsize=19, color=INK, fontweight="bold", va="top")
    fig.text(0.065, 0.916,
             "KOSPI, 22 December 2026, 09:28 KST intraday: 5,232.11 (" + MINUS + "1.10%) after opening at 5,261.63; KOSDAQ 750.01 (" + MINUS + "1.21%).",
             fontsize=10.0, color=INK_SOFT, va="top")
    fig.text(0.065, 0.883,
             "These are intraday prints, not closing prices. The US House passed the Export Controls Modernization Act 331" + MINUS + "0 on 21 December; it awaits the President's signature.",
             fontsize=10.0, color=INK_SOFT, va="top")

    panel_path(fig.add_subplot(gs[0, 0]))
    panel_us(fig.add_subplot(gs[0, 1]))
    panel_korea(fig.add_subplot(gs[1, 0]))
    panel_flows(fig.add_subplot(gs[1, 1]))

    fig.text(0.065, 0.118,
             "By 10:00 KST the KOSPI was 5,197.02 (" + MINUS + "1.76%) after an intraday low of 5,192.22; Samsung Electronics " + MINUS + "3.23%, SK hynix " + MINUS + "4.01%. "
             "The 09:28 snapshot is used for the tables above.",
             fontsize=8.4, color=INK_SOFT, va="top", linespacing=1.5)
    fig.text(0.065, 0.086,
             "The US House roll call 382 was taken at 16:33 ET on 21 December: 331 yes, 0 no, 101 not voting. The Senate passed the same text by unanimous consent on 20 December.",
             fontsize=8.4, color=INK_SOFT, va="top", linespacing=1.5)

    fig.text(0.065, 0.024,
             "Sources: Korea Exchange prints via Yonhap, NewsPim, Aju News, Straight News and Dailian; US closes via AP, MarketWatch, HoundCreek and FinancialMarkets; House roll call at clerk.house.gov.",
             fontsize=7.4, color=MUTED, va="bottom", linespacing=1.5)
    fig.text(0.065, 0.006,
             "Intraday exchange tallies are provisional and revised through the session; Nextrade reports separately from the Korea Exchange. Not investment advice.",
             fontsize=7.4, color=MUTED, va="bottom", linespacing=1.5)

    out = OUT / "korea-kospi-match-act-2026.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    return out


if __name__ == "__main__":
    print(main())
