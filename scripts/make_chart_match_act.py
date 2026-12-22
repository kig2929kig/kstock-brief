#!/usr/bin/env python3
"""Generate the infographic for the 22 December 2026 K-Stock Brief.

Every figure below is one cited in the article. The article was first
published at 10:15 KST on intraday prints; this version uses the 15:30 close.

  - KOSPI, 22 December 2026, KST (Korea Exchange): previous close 5,290.34
    (21 December); opened 5,261.63 (-28.71, -0.54%) at 09:00; 5,288.04 at
    09:02 (Yonhap); 5,229.01 at 09:17 (Aju News); 5,238.86 at 09:20
    (NewsPim); 5,240.42 at 09:25 (Straight News); 5,232.11 (-58.23, -1.10%)
    at 09:28 (Yonhap); 5,197.02 (-93.32, -1.76%) at 10:00 after a 5,192.22
    low (Dailian); 5,211.67 at 11:00 (Yonhap, 11:29); 5,204.80 at 11:16
    (MoneyToday); 5,167.08 at 13:41 (News1); 5,176.42 at 14:00 (Financial
    News); 5,172.24 at 14:16 (NewsPim); 5,165.59 at 14:59 (Supply-demand
    Lab); close 5,173.41 (-116.93, -2.21%) at 15:30 with a day low of
    5,152.49 (-2.61%) and a day high of 5,289.79 (Yonhap; WikiTree).
    KOSDAQ closed 744.27 (-14.92, -1.97%), day range 741.34-759.99.
  - US close, 21 December 2026: S&P 500 7,349.16 (+0.66%), Dow 49,799.83
    (+0.45%), Nasdaq 25,017.28 (+0.52%), Russell 2000 2,695.66 (+0.32%);
    Philadelphia Semiconductor Index 10,125.62 (-0.67%), down as much as
    2.70% intraday; Broadcom +2.24%, Nvidia +0.16%, Micron -0.79%,
    SK hynix ADR -0.67%, AMD -1.54%, ASML ADR -1.80%, Lam Research -3.07%,
    Applied Materials -3.20%, KLA -3.78%.
  - Korea, 15:30 close, 22 December 2026: Samsung Electronics 178,900
    (-3.61%), SK hynix 1,182,000 (-5.21%), Samsung Electro-Mechanics
    -5.70%, SK Square -5.86%, LG Energy Solution -0.43%, Hyundai Motor
    316,000 (+0.64%), Kia 107,000 (+3.68%), KB Financial 140,100 (-0.07%),
    Samsung Biologics +2.93%; Jusung Engineering 143,500 (-8.48%),
    Wonik IPS 71,900 (-6.87%), EO Technics 301,000 (-5.49%), Hanmi
    Semiconductor 168,100 (-6.51%), Leeno Industrial 53,000 (-4.16%),
    Rainbow Robotics -4.74%.
  - Investor flows, Korea Exchange, 15:35 provisional (Yonhap table),
    in billions of won: KOSPI foreigners -1,135.9, institutions +6.3,
    individuals +1,004.5, other corporations +121.2; KOSDAQ foreigners
    -150.0, institutions -149.9, individuals +316.9. Nextrade is counted
    separately. KOSPI 200 futures closed 785.60 (-2.77%) with foreigners
    net sellers of 982 contracts (institutions +1,082, individuals -223),
    against net buying of 177.1bn won at 09:28 (Yonhap).

Run:  python3 scripts/make_chart_match_act.py
"""

from __future__ import annotations

from datetime import time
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
GREY = "#9aa7b5"
ACCENT = "#b3122f"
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
        (time(11, 0), 5211.67),
        (time(11, 16), 5204.80),
        (time(13, 41), 5167.08),
        (time(14, 0), 5176.42),
        (time(14, 16), 5172.24),
        (time(14, 59), 5165.59),
        (time(15, 30), 5173.41),
    ]
    xs = [minutes(p[0]) for p in pts]
    ys = [p[1] for p in pts]

    ax.axhline(prev, color=GREY, lw=1.0, ls=(0, (4, 3)), zorder=1)
    ax.text(minutes(time(15, 27)), prev + 4,
            "dashed: 21 Dec close 5,290.34", fontsize=7.8, color=MUTED,
            ha="right", va="bottom")

    ax.axhline(5152.49, color=ACCENT, lw=0.8, ls=(0, (2, 3)), zorder=1)
    ax.text(minutes(time(10, 5)), 5141,
            "day low 5,152.49 (" + MINUS + "2.61%)", fontsize=7.8,
            color=ACCENT, ha="left", va="bottom")

    ax.axvline(minutes(time(9, 28)), color=ACCENT, lw=0.9,
               ls=(0, (2, 3)), zorder=1)
    ax.annotate("09:28 5,232.11 (" + MINUS + "1.10%)",
                xy=(minutes(time(9, 28)), 5232.11),
                xytext=(minutes(time(9, 40)), 5258.0),
                fontsize=8.0, color=ACCENT, fontweight="bold", ha="left",
                va="bottom",
                arrowprops=dict(arrowstyle="-", color=ACCENT, lw=0.8,
                                shrinkA=2, shrinkB=3))

    ax.plot(xs, ys, color=NAVY, lw=1.8, zorder=3, solid_joinstyle="round")
    for x, y in zip(xs, ys):
        ax.plot([x], [y], "o", ms=3.0, color=NAVY, zorder=4,
                markeredgecolor=PAPER, markeredgewidth=0.7)

    ax.plot([minutes(time(15, 30))], [5173.41], "o", ms=6.0, color=ACCENT,
            zorder=5, markeredgecolor=PAPER, markeredgewidth=1.0)
    ax.annotate("close 5,173.41 (" + MINUS + "2.21%)",
                xy=(minutes(time(15, 30)), 5173.41),
                xytext=(minutes(time(13, 57)), 5138.0),
                fontsize=8.6, color=ACCENT, fontweight="bold", ha="left",
                va="bottom",
                arrowprops=dict(arrowstyle="-", color=ACCENT, lw=0.9,
                                shrinkA=2, shrinkB=4))

    ax.annotate("09:02 5,288.04", xy=(minutes(time(9, 2)), 5288.04),
                xytext=(minutes(time(9, 12)), 5301.5),
                fontsize=8.2, color=INK, fontweight="bold", ha="left",
                va="bottom",
                arrowprops=dict(arrowstyle="-", color=INK_SOFT, lw=0.8,
                                shrinkA=2, shrinkB=3))

    ax.annotate("10:00 5,197.02\nlow print 5,192.22",
                xy=(minutes(time(10, 0)), 5197.02),
                xytext=(minutes(time(10, 12)), 5228.0),
                fontsize=8.0, color=INK, ha="left", va="bottom",
                linespacing=1.4,
                arrowprops=dict(arrowstyle="-", color=INK_SOFT, lw=0.8,
                                shrinkA=2, shrinkB=3))

    ax.set_xlim(minutes(time(8, 55)), minutes(time(15, 45)))
    ax.set_ylim(5130, 5312)
    ticks = [(9, 0), (10, 0), (11, 0), (12, 0), (13, 0), (14, 0), (15, 0), (15, 30)]
    ax.set_xticks([minutes(time(h, m)) for h, m in ticks])
    ax.set_xticklabels(["09:00", "10:00", "11:00", "12:00", "13:00", "14:00",
                        "15:00", "15:30"], fontsize=8.0)
    yticks = [5150, 5180, 5210, 5240, 5270, 5300]
    ax.set_yticks(yticks)
    ax.set_yticklabels([f"{v:,}" for v in yticks], fontsize=8.4)
    ax.grid(axis="y", color=LINE, lw=0.6, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)

    panel_title(ax, "1", "Closed down 2.21%, after a 1.10% morning fall",
                "KOSPI, 22 December 2026, KST. Dots are reported prints joined by straight lines; close is 15:30.")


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
        ("Kia", 3.68, TEAL),
        ("Samsung Biologics", 2.93, TEAL),
        ("Hyundai Motor", 0.64, TEAL),
        ("KB Financial", -0.07, GREY),
        ("KOSDAQ", -1.97, NAVY),
        ("KOSPI", -2.21, NAVY),
        ("Samsung Electronics", -3.61, ACCENT),
        ("Leeno Industrial", -4.16, ACCENT),
        ("SK hynix", -5.21, ACCENT),
        ("EO Technics", -5.49, ACCENT),
        ("Samsung Electro-Mechanics", -5.70, ACCENT),
        ("Hanmi Semiconductor", -6.51, ACCENT),
        ("Wonik IPS", -6.87, ACCENT),
        ("Jusung Engineering", -8.48, ACCENT),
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
    ax.set_xlim(-12.2, 6.8)
    ax.set_ylim(-2.6, len(rows) - 0.1)
    ax.set_yticks([])
    ax.set_xticks([-10, -5, 0, 5])
    ax.set_xticklabels([MINUS + "10", MINUS + "5", "0", "+5"], fontsize=8.3)
    ax.grid(axis="x", color=LINE, lw=0.6, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)
    ax.text(-12.1, -1.62,
            "15:30 close, 22 December. Samsung Electronics " + MINUS + "3.61% at " + WON + "178,900; SK hynix " + MINUS + "5.21% at " + WON + "1,182,000; KOSPI 200 " + MINUS + "2.69%.",
            fontsize=7.7, color=INK_SOFT, va="top", ha="left",
            bbox=dict(facecolor=PAPER, edgecolor="none", pad=1.5))

    panel_title(ax, "3", "The chip chain closed lower; autos and biotech rose",
                "Closing moves, 22 December 2026, Korea Exchange. Percent against the 21 December close.")


def panel_flows(ax) -> None:
    rows = [
        ("KOSPI individuals", 1004.5, TEAL),
        ("KOSPI other corporations", 121.2, TEAL),
        ("KOSPI institutions", 6.3, GREY),
        ("KOSPI foreigners (13th day)", -1135.9, ACCENT),
        ("KOSDAQ individuals", 316.9, TEAL),
        ("KOSDAQ institutions", -149.9, ACCENT),
        ("KOSDAQ foreigners", -150.0, ACCENT),
    ]
    y = len(rows) - 1
    for name, value, colour in rows:
        ax.barh(y, value, height=0.60, color=colour, edgecolor=PAPER,
                linewidth=0.8, zorder=3)
        if value >= 0:
            ax.text(value + 30, y, f"+{value:,.1f}", va="center", ha="left",
                    fontsize=8.2, color=colour, fontweight="bold")
            ax.text(-30, y, name, va="center", ha="right", fontsize=8.4,
                    color=INK)
        else:
            ax.text(value - 30, y, f"{value:,.1f}".replace("-", MINUS),
                    va="center", ha="right", fontsize=8.2, color=colour,
                    fontweight="bold")
            ax.text(30, y, name, va="center", ha="left", fontsize=8.4,
                    color=INK)
        y -= 1
    ax.axvline(0, color=INK_SOFT, lw=0.9, zorder=2)
    ax.set_xlim(-2150, 2150)
    ax.set_ylim(-2.3, len(rows) - 0.1)
    ax.set_yticks([])
    ax.set_xticks([-1500, -500, 0, 500, 1500])
    ax.set_xticklabels([MINUS + "1,500", MINUS + "500", "0", "+500", "+1,500"],
                       fontsize=8.3)
    ax.grid(axis="x", color=LINE, lw=0.6, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)
    ax.text(-2120, -1.25,
            "Billions of won. KRX main board and KOSDAQ, 15:35 provisional; excludes Nextrade.\nKOSPI 200 futures: foreigners " + MINUS + "982 contracts at the close.",
            fontsize=7.4, color=INK_SOFT, va="top", ha="left", linespacing=1.45,
            bbox=dict(facecolor=PAPER, edgecolor="none", pad=1.5))

    panel_title(ax, "4", "Foreigners sold a 13th day, " + WON + "1.14tn, and sold futures",
                "Net buying by investor at the 15:30 close, 22 December 2026 (Korea Exchange, provisional).")


def main() -> Path:
    fig = plt.figure(figsize=(15.2, 12.4))
    gs = fig.add_gridspec(2, 2, left=0.065, right=0.955, top=0.780, bottom=0.185,
                          wspace=0.30, hspace=0.72, width_ratios=[1.0, 1.0])

    fig.text(0.065, 0.958,
             "The House voted 331" + MINUS + "0 on chip export controls. Seoul's chip chain closed lower.",
             fontsize=18.5, color=INK, fontweight="bold", va="top")
    fig.text(0.065, 0.916,
             "KOSPI close 5,173.41 (" + MINUS + "116.93, " + MINUS + "2.21%) after a 5,152.49 low; KOSDAQ 744.27 (" + MINUS + "1.97%); won 1,339.3 (+6.9).",
             fontsize=10.0, color=INK_SOFT, va="top")
    fig.text(0.065, 0.885,
             "Foreigners sold " + WON + "1.14tn on the KRX main board, a 13th straight session, and were net sellers of 982 KOSPI 200 futures contracts by the close. The bill awaits signature.",
             fontsize=10.0, color=INK_SOFT, va="top")

    panel_path(fig.add_subplot(gs[0, 0]))
    panel_us(fig.add_subplot(gs[0, 1]))
    panel_korea(fig.add_subplot(gs[1, 0]))
    panel_flows(fig.add_subplot(gs[1, 1]))

    fig.text(0.065, 0.128,
             "The session: open 5,261.63, high 5,289.79, 09:28 5,232.11 (" + MINUS + "1.10%), 10:00 5,197.02, low 5,152.49, close 5,173.41.",
             fontsize=8.3, color=INK_SOFT, va="top", linespacing=1.5)
    fig.text(0.065, 0.108,
             "Samsung Electronics " + MINUS + "3.61% at " + WON + "178,900; SK hynix " + MINUS + "5.21% at " + WON + "1,182,000. The US 10-year yield was 5.008% at the 21 December close.",
             fontsize=8.3, color=INK_SOFT, va="top", linespacing=1.5)
    fig.text(0.065, 0.083,
             "The US House roll call 382 was taken at 16:33 ET on 21 December: 331 yes, 0 no, 101 not voting. The Senate passed the same text by unanimous consent on 20 December.",
             fontsize=8.3, color=INK_SOFT, va="top", linespacing=1.5)

    fig.text(0.065, 0.024,
             "Sources: closing prints via Yonhap, MoneyToday, WikiTree, Daum Finance and StockPlus (KRX); US closes via AP, MarketWatch, HoundCreek and FinancialMarkets; House roll call at clerk.house.gov.",
             fontsize=7.3, color=MUTED, va="bottom", linespacing=1.5)
    fig.text(0.065, 0.006,
             "Closing exchange tallies are provisional and revised after the close; Nextrade reports separately from the Korea Exchange. Not investment advice.",
             fontsize=7.3, color=MUTED, va="bottom", linespacing=1.5)

    out = OUT / "korea-kospi-match-act-2026.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    return out


if __name__ == "__main__":
    print(main())
