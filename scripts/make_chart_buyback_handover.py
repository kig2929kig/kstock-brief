#!/usr/bin/env python3
"""Generate the infographic for the 17 December 2026 K-Stock Brief.

Every figure below is one cited in the article.

  - KOSPI, 17 December 2026 (Korea Exchange, 15:30 close): previous close
    5,039.69; opened 5,192.30 (+3.03%), which was also the session high; low
    5,103.24 (+1.26%) shortly after 10:15; 5,144.37 (+2.08%) at 11:11; close
    5,153.66 (+113.97, +2.26%). The path joins reported prints with straight
    lines; it is not a minute-by-minute tape.
  - Investor flows, KOSPI cash market, in 100m won: 16 December -- foreigners
    -9,413, individuals -1,980, institutions +2,156, other corporations +9,242;
    17 December -- foreigners -4,820, individuals -3,761, institutions +8,367,
    other corporations +215 (Yonhap, from the exchange's provisional tally).
  - Index attribution: Samsung Electronics' market value 1,017.253tn won on
    16 December (article of that date) to 1,046.5tn on 17 December, SK hynix
    831.196tn to 865.1tn (Koscom). At the 16 December combined weight of
    44.62% of KOSPI market value (Yonhap Infomax), the two contribute about
    76.8 of the 113.97 points.
  - Calendar: Lutnick before the Senate Banking Committee 17 December, 9:00 ET
    (23:00 KST); Micron's fiscal Q1 release after the US close on 17 December
    with the call at 06:30 KST on 18 December; EWY's distribution payable
    18 December; the Lee-Trump summit at Mar-a-Lago 18 December, 16:00 ET
    (06:00 KST on 19 December); the $7.6bn US investment payment due 22 December;
    the year-end ex-dividend date 29 December (buy by 28 December); the last
    trading day 30 December (KRX notice of 17 December).

Run:  python3 scripts/make_chart_buyback_handover.py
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
    ax.text(0.05, 1.17, title, transform=ax.transAxes, fontsize=12.5,
            color=INK, fontweight="bold", va="bottom")
    if note:
        ax.text(0.0, 1.06, note, transform=ax.transAxes, fontsize=8.5,
                color=MUTED, va="bottom")


def minutes(t: time) -> float:
    return t.hour * 60 + t.minute


def panel_path(ax) -> None:
    prev = 5039.69
    pts = [
        (time(9, 0), 5192.30),
        (time(10, 17), 5103.24),
        (time(11, 11), 5144.37),
        (time(15, 30), 5153.66),
    ]
    xs = [minutes(p[0]) for p in pts]
    ys = [p[1] for p in pts]

    ax.axhline(prev, color=GREY, lw=1.0, ls=(0, (4, 3)), zorder=1)
    ax.text(minutes(time(12, 40)), prev + 4,
            "Wednesday's close 5,039.69", fontsize=8.4, color=MUTED,
            ha="left", va="bottom")

    ax.plot(xs, ys, color=NAVY, lw=2.0, zorder=3, solid_joinstyle="round")
    for x, y in zip(xs, ys):
        ax.plot([x], [y], "o", ms=4.2, color=NAVY, zorder=4,
                markeredgecolor=PAPER, markeredgewidth=1.0)

    ax.text(minutes(time(9, 5)), 5214.0,
            "The open was the high: 5,192.30, +3.03%",
            fontsize=9.0, color=INK, fontweight="bold", ha="left", va="bottom")
    ax.text(minutes(time(9, 5)), 5202.0,
            "The whole 152.61-point gap was priced in that one print.",
            fontsize=8.6, color=ACCENT, fontweight="bold", ha="left",
            va="bottom")

    ax.annotate("10:17 low 5,103.24: 89 of the 152 points gone",
                xy=(minutes(time(10, 17)), 5103.24),
                xytext=(minutes(time(9, 8)), 5076.0),
                fontsize=8.7, color=TEAL, fontweight="bold", ha="left",
                va="top", linespacing=1.6,
                arrowprops=dict(arrowstyle="-", color=TEAL, lw=0.9,
                                shrinkA=2, shrinkB=3))

    ax.text(minutes(time(10, 50)), 5124.0,
            "11:11  5,144.37  (+2.08%)",
            fontsize=8.4, color=INK_SOFT, ha="left", va="top")

    ax.annotate("close 5,153.66   +113.97   +2.26%\n"
                "38.64 points below the open",
                xy=(minutes(time(15, 30)), 5153.66),
                xytext=(minutes(time(11, 55)), 5118.0),
                fontsize=8.9, color=INK, fontweight="bold", ha="left", va="top",
                linespacing=1.6,
                arrowprops=dict(arrowstyle="-", color=INK_SOFT, lw=0.8,
                                shrinkA=3, shrinkB=4))

    ax.set_xlim(minutes(time(8, 50)), minutes(time(16, 30)))
    ax.set_ylim(5025, 5228)
    ticks = [(9, 0), (10, 0), (11, 0), (12, 0), (13, 0), (14, 0), (15, 0)]
    ax.set_xticks([minutes(time(h, m)) for h, m in ticks])
    ax.set_xticklabels([f"{h:02d}:{m:02d}" for h, m in ticks], fontsize=9)
    yticks = [5040, 5080, 5120, 5160, 5200]
    ax.set_yticks(yticks)
    ax.set_yticks(yticks)
    ax.set_yticklabels([f"{v:,}" for v in yticks], fontsize=8.6)
    ax.grid(axis="y", color=LINE, lw=0.6, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)

    panel_title(ax, "1", "The gap was the gain, and it was given back",
                "KOSPI, 17 December 2026, KST. Reported prints joined by straight lines, not a minute-by-minute tape.")


def panel_attribution(ax) -> None:
    prev = 5039.69
    parts = [
        ("Samsung\nElectronics", 35.48, TEAL),
        ("SK hynix", 41.29, NAVY),
        ("Everything\nelse", 37.20, GREY),
    ]
    floor = 4980.0
    ax.add_patch(Rectangle((0.15, floor), 0.85, prev - floor, facecolor=SAND,
                           alpha=0.65, edgecolor=SAND, linewidth=1.0, zorder=3))
    ax.text(0.575, prev + 5, f"{prev:,.2f}", ha="center", va="bottom",
            fontsize=8.8, color=INK_SOFT, fontweight="bold")
    ax.text(0.575, floor - 8, "Wednesday's\nclose", ha="center", va="top",
            fontsize=8.2, color=INK_SOFT, linespacing=1.45)

    base = prev
    x = 1.35
    for name, value, colour in parts:
        ax.add_patch(Rectangle((x, base), 0.85, value, facecolor=colour,
                               edgecolor=PAPER, linewidth=1.0, zorder=3))
        ax.text(x + 0.425, base + value + 5, f"+{value:.1f}", ha="center",
                va="bottom", fontsize=9.0, color=colour, fontweight="bold")
        ax.text(x + 0.425, floor - 8, name, ha="center", va="top", fontsize=8.2,
                color=INK_SOFT, linespacing=1.45)
        base += value
        x += 1.05

    ax.add_patch(Rectangle((x, floor), 0.9, base - floor, facecolor=ACCENT,
                           alpha=0.15, edgecolor=ACCENT, linewidth=1.0, zorder=3))
    ax.text(x + 0.45, base + 5, f"{base:,.2f}", ha="center", va="bottom",
            fontsize=8.8, color=ACCENT, fontweight="bold")
    ax.text(x + 0.45, floor - 8, "Thursday's\nclose", ha="center", va="top",
            fontsize=8.2, color=ACCENT, linespacing=1.45)

    ax.set_xlim(0.0, x + 1.05)
    ax.set_ylim(4952, 5180)
    ax.set_yticks([4980, 5020, 5060, 5100, 5140])
    ax.set_yticklabels(["4,980", "5,020", "5,060", "5,100", "5,140"],
                       fontsize=8.4)
    ax.set_xticks([])
    ax.grid(axis="y", color=LINE, lw=0.6, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)

    panel_title(ax, "2", "Where the 113.97 points came from",
                "KOSPI points contributed, 17 December 2026. Two shares did two-thirds of it; 574 shares rose and 286 fell.")


def panel_flows(ax) -> None:
    groups = [
        ("Foreigners", -0.94, -0.48),
        ("Individuals", -0.20, -0.38),
        ("Institutions", +0.22, 0.84),
        ("Other\ncorporations", 0.92, 0.02),
    ]
    w = 0.30
    for i, (_, wed, thu) in enumerate(groups):
        for offset, value, colour in ((i - w / 2 - 0.02, wed, GREY),
                                      (i + w / 2 + 0.02, thu, NAVY)):
            ax.add_patch(Rectangle((offset, 0), w, value, facecolor=colour,
                                   edgecolor=PAPER, linewidth=1.0, zorder=3))
        for offset, value, colour, weight in (
            (i - w / 2 - 0.02, wed, MUTED, "normal"),
            (i + w / 2 + 0.02, thu, INK, "bold"),
        ):
            va = "bottom" if value > 0 else "top"
            pad = 0.035 if value > 0 else -0.035
            label = f"{value:+.2f}".replace("-", MINUS)
            ax.text(offset + w / 2, value + pad,
                    label, ha="center", va=va, fontsize=8.6,
                    color=colour, fontweight=weight)

    ax.axhline(0, color=INK_SOFT, lw=0.9, zorder=2)
    ax.set_xticks([0, 1, 2, 3])
    ax.set_xticklabels([g[0] for g in groups], fontsize=9.2)
    ax.set_xlim(-0.45, 3.55)
    ax.set_ylim(-1.22, 1.34)
    ax.set_yticks([-1.0, -0.5, 0.0, 0.5, 1.0])
    ax.set_yticklabels([MINUS + "1.0", MINUS + "0.5", "0", "+0.5", "+1.0"],
                       fontsize=8.6)
    ax.grid(axis="y", color=LINE, lw=0.6, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)
    ax.text(3.5, 1.28, "grey: 16 Dec   \u00b7   navy: 17 Dec",
            fontsize=8.0, color=MUTED, va="top", ha="right")
    ax.text(3.5, -0.55,
            "The corporate line fell from " + WON + "0.94tn to "
            + WON + "0.02tn;\ninstitutions made up the difference.",
            fontsize=8.4, color=INK_SOFT, va="top", ha="right",
            linespacing=1.55)

    panel_title(ax, "3", "The handover, in one chart",
                "KOSPI cash market, net buying in trillions of won.")


def panel_calendar(ax) -> None:
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis("off")

    rows = [
        ("17 Dec  23:00", "Lutnick before the Senate Banking Committee",
         "chip export controls, on the Nvidia case"),
        ("18 Dec  06:30", "Micron's fiscal first quarter",
         "guide $61.5bn, EPS $38.15, an 86.25% margin"),
        ("18 Dec", "EWY pays $16.08 a share",
         "Wednesday's Korean sales settle the same day"),
        ("19 Dec  06:00", "Lee\u2013Trump summit, Mar-a-Lago",
         "shipbuilding, the $7.6bn payment, the 15% tariff"),
        ("22 Dec", "$7.6bn US investment payment due",
         "the first project's second instalment"),
        ("29\u201330 Dec", "Ex-dividend, then the last trading day",
         "buy by 28 December to keep the year-end dividend"),
        ("Late January", "SK hynix's fourth quarter, next tranche",
         "and a Fed meeting markets price for a rise"),
    ]

    top = 9.4
    step = 1.28
    for i, (when, what, note) in enumerate(rows):
        y = top - i * step
        ax.plot([0.35], [y], "o", ms=4.6, color=ACCENT, zorder=4,
                markeredgecolor=PAPER, markeredgewidth=0.8)
        if i < len(rows) - 1:
            ax.plot([0.35, 0.35], [y - 0.12, y - step + 0.12], color=LINE,
                    lw=1.2, zorder=2)
        ax.text(0.75, y + 0.09, when, fontsize=8.6, color=ACCENT,
                fontweight="bold", va="center")
        ax.text(2.55, y + 0.09, what, fontsize=9.3, color=INK, va="center")
        ax.text(2.55, y - 0.30, note, fontsize=8.2, color=MUTED, va="center")

    ax.text(0.35, 0.35,
            "Two of Friday's largest inputs arrive after its close; the third lands tonight.",
            fontsize=8.5, color=INK_SOFT, va="bottom")

    panel_title(ax, "4", "The calendar that now sets the price",
                "All times KST unless stated.")


def main() -> Path:
    fig = plt.figure(figsize=(15.2, 12.4))
    gs = fig.add_gridspec(2, 2, left=0.065, right=0.955, top=0.805, bottom=0.185,
                          wspace=0.24, hspace=0.66)

    fig.text(0.065, 0.955, "The bid disappeared. Institutions caught the tape, for a day",
             fontsize=19, color=INK, fontweight="bold", va="top")
    fig.text(0.065, 0.912,
             "KOSPI, 17 December 2026. The index rose 2.26% to 5,153.66 in the first session without SK hynix's "
             + WON + "800bn-a-day buyback.",
             fontsize=10.2, color=INK_SOFT, va="top")
    fig.text(0.065, 0.880,
             "It opened at its high, gave back 89 points of a 153-point gap and closed 38.64 points below the open. "
             "Institutions bought " + WON + "836.7bn; foreigners sold a tenth straight session.",
             fontsize=10.2, color=INK_SOFT, va="top")

    panel_path(fig.add_subplot(gs[0, 0]))
    panel_attribution(fig.add_subplot(gs[0, 1]))
    panel_flows(fig.add_subplot(gs[1, 0]))
    panel_calendar(fig.add_subplot(gs[1, 1]))

    fig.text(0.065, 0.092,
             "The corporate bid that answered " + MINUS + WON + "9.41tn of foreign selling on Wednesday was "
             + WON + "0.02tn on Thursday,\nand the exchange's electrical and electronic line for company accounts turned negative.",
             fontsize=8.7, color=INK_SOFT, va="top", linespacing=1.5)

    fig.text(0.065, 0.032,
             "Sources: Korea Exchange prints via Yonhap, MoneyToday, Financial News, Etoday, Herald Business and Seoul Economic Daily; investor tallies from KRX via Yonhap; "
             "buyback filings from KRX KIND;\nmarket values from Koscom; iShares EWY distributions; Micron investor relations; Korea Exchange year-end notice of 17 December 2026. "
             "Exchange tallies are provisional and revised after the close.",
             fontsize=7.6, color=MUTED, va="bottom", linespacing=1.5)

    out = OUT / "korea-kospi-buyback-handover-2026.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    return out


if __name__ == "__main__":
    print(main())
