#!/usr/bin/env python3
"""Generate the infographic for the 16 December 2026 K-Stock Brief.

Every figure below is one cited in the article.

  - KOSPI, 16 December 2026: previous close 5,010.04; opened 4,883.31 (-2.53%);
    session low 4,862.12 (-2.95%), early; 4,972.79 (-0.74%) at 11:05; turned
    positive 11:46-11:50 and 5,013.87 (+0.08%) at 11:49; Xinhua's English flash
    at 12:13:15 Beijing time = 13:13:15 KST; afternoon high 5,079.62 (+1.39%)
    (KOSPI Map timestamps it at about 14:25); close 5,039.69 (+29.65, +0.59%).
    The path drawn here joins the reported prints with straight lines; it is not
    a minute-by-minute tape.
  - Breadth at the close (Korea Exchange, as carried by Herald Business and
    others): KOSPI 299 up / 562 down / 48 unchanged; KOSDAQ 613 up / 1,055 down
    / 77 unchanged (Metro).
  - Investor flows, KOSPI cash market, in 100m won: 11:49 snapshot per Yonhap --
    foreigners -8,223, institutions -857, individuals +2,705; at the close per
    Korea Exchange -- foreigners -9,413, individuals -1,980, institutions
    +2,156, other corporations +9,242, of which SK hynix's own buyback about
    8,730 (News1).
  - EWY distribution: $16.081677 a share, ex-date and record date 15 December
    2026, payable 18 December 2026; $5.981802 classified as income and
    $10.099875 as short-term capital gains (iShares); previous December
    $2.037071. 145.9m shares outstanding at 14 December gives about $2.35bn,
    roughly 3.1tn won, or 11.5% of about 27tn won of assets (Kiwoom via
    Financial News). Korean-currency cash held: about 0.90tn won on 11 December
    -- 28% of the payout (Kiwoom); BlackRock's published holdings show about
    0.88tn won on 11 December and 1.07tn on 14 December (Yonhap Infomax).

Run:  python3 scripts/make_chart_index_ewy.py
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
    ax.text(0.0, 1.14, number, transform=ax.transAxes, fontsize=11,
            color=ACCENT, fontweight="bold", va="bottom")
    ax.text(0.048, 1.14, title, transform=ax.transAxes, fontsize=12.5,
            color=INK, fontweight="bold", va="bottom")
    if note:
        ax.text(0.0, 1.05, note, transform=ax.transAxes, fontsize=8.5,
                color=MUTED, va="bottom")


def minutes(t: time) -> float:
    return t.hour * 60 + t.minute


def panel_path(ax) -> None:
    prev = 5010.04
    pts = [
        ("09:00", time(9, 0), 4883.31),
        ("09:15", time(9, 15), 4862.12),
        ("11:05", time(11, 5), 4972.79),
        ("11:46", time(11, 46), prev),
        ("11:49", time(11, 49), 5013.87),
        ("13:13", time(13, 13), 5046.0),
        ("14:25", time(14, 25), 5079.62),
        ("15:30", time(15, 30), 5039.69),
    ]
    xs = [minutes(p[1]) for p in pts]
    ys = [p[2] for p in pts]

    ax.axhline(prev, color=GREY, lw=1.0, ls=(0, (4, 3)), zorder=1)
    ax.text(minutes(time(9, 3)), prev + 4, "Tuesday's close 5,010.04",
            fontsize=8.4, color=MUTED, ha="left", va="bottom")

    ax.plot(xs, ys, color=NAVY, lw=2.0, zorder=3, solid_joinstyle="round")
    for x, y in zip(xs, ys):
        ax.plot([x], [y], "o", ms=4.0, color=NAVY, zorder=4,
                markeredgecolor=PAPER, markeredgewidth=1.0)

    # the flash
    ax.axvline(minutes(time(13, 13)), color=ACCENT, lw=1.1, ls=(0, (2, 2)),
               zorder=2)
    ax.text(minutes(time(13, 8)), 5086.0,
            "13:13  Xinhua flash:\nchip cooperation agreed",
            fontsize=8.4, color=ACCENT, fontweight="bold", ha="right",
            va="top", linespacing=1.45)

    # the turn, which came first
    ax.text(minutes(time(11, 52)), 5004.0,
            "11:46 turns positive \u2014\n87 minutes before the flash",
            fontsize=8.7, color=TEAL, fontweight="bold", ha="left", va="top",
            linespacing=1.45)

    ax.text(minutes(time(9, 18)), 4855.0, "low 4,862.12   " + MINUS + "2.95%",
            fontsize=8.8, color=INK_SOFT, ha="left", va="bottom")

    ax.text(minutes(time(14, 33)), 5082.0, "high 5,079.62  (+1.39%)",
            fontsize=8.8, color=INK_SOFT, ha="left", va="bottom")

    ax.text(minutes(time(15, 35)), 5039.69, "5,039.69\n+0.59%",
            fontsize=9.4, color=INK, fontweight="bold", ha="left", va="center",
            linespacing=1.4)

    ax.set_xlim(minutes(time(8, 50)), minutes(time(16, 30)))
    ax.set_ylim(4848, 5088)
    ticks = [(9, 0), (10, 0), (11, 0), (12, 0), (13, 0), (14, 0), (15, 0)]
    ax.set_xticks([minutes(time(h, m)) for h, m in ticks])
    ax.set_xticklabels([f"{h:02d}:{m:02d}" for h, m in ticks], fontsize=9)
    yticks = [4870, 4920, 4970, 5020, 5070]
    ax.set_yticks(yticks)
    ax.set_yticklabels([f"{v:,}" for v in yticks], fontsize=8.6)
    ax.grid(axis="y", color=LINE, lw=0.6, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)

    panel_title(ax, "1", "The 217-point day, and when the news arrived",
                "KOSPI, 16 December 2026, KST. Reported prints joined by straight lines, not a minute-by-minute tape.")


def panel_breadth(ax) -> None:
    rows = [
        (1.0, "KOSPI", 299, 562, 48, "5,039.69   +0.59%"),
        (0.0, "KOSDAQ", 613, 1055, 77, "732.52   " + MINUS + "1.08%"),
    ]
    for y, name, up, down, flat, chg in rows:
        total = up + down + flat
        xs = 0.0
        for value, colour, fg in ((up, TEAL, "white"), (down, ACCENT, "white"),
                                  (flat, SAND, INK)):
            width = value / total
            ax.add_patch(Rectangle((xs, y - 0.13), width, 0.26, facecolor=colour,
                                   edgecolor=PAPER, linewidth=1.2, zorder=3))
            if width > 0.06:
                ax.text(xs + width / 2, y, f"{value:,}", ha="center",
                        va="center", fontsize=10.4, color=fg, fontweight="bold",
                        zorder=4)
            xs += width
        ax.text(0.0, y + 0.19, name, ha="left", va="bottom", fontsize=10.6,
                color=INK, fontweight="bold")
        ax.text(1.0, y + 0.19, chg, ha="right", va="bottom", fontsize=9.4,
                color=MUTED)

    ax.text(0.0, -0.36, "up", fontsize=9.2, color=TEAL, fontweight="bold")
    ax.text(0.052, -0.36, "down", fontsize=9.2, color=ACCENT, fontweight="bold")
    ax.text(0.14, -0.36, "unchanged", fontsize=9.2, color=MUTED)
    ax.text(0.0, -0.50,
            "On the main board 562 shares fell for 299 that rose, while the index rose on its\n"
            "two largest members \u2014 44.6% of its market value. The KOSDAQ, where 1,055 of\n"
            "1,745 shares fell, never traded above Tuesday's close at all.",
            fontsize=8.8, color=INK_SOFT, va="top", linespacing=1.6)
    ax.set_xlim(0.0, 1.0)
    ax.set_ylim(-0.78, 1.35)
    ax.axis("off")
    panel_title(ax, "2", "What the index said, and what the market did",
                "Shares up, down and unchanged at the 15:30 close.")


def panel_flows(ax) -> None:
    groups = [("Foreigners", -8223, -9413), ("Individuals", 2705, -1980),
              ("Institutions", -857, 2156)]
    w = 0.32
    for i, (_, early, close) in enumerate(groups):
        ax.add_patch(Rectangle((i - w - 0.02, 0), w, early / 10000,
                               facecolor=GREY, edgecolor=PAPER, linewidth=1.0,
                               zorder=3))
        ax.add_patch(Rectangle((i + 0.02, 0), w, close / 10000,
                               facecolor=NAVY, edgecolor=PAPER, linewidth=1.0,
                               zorder=3))
        for offset, value, colour, weight in ((i - w - 0.02, early, MUTED, "normal"),
                                              (i + 0.02, close, INK, "bold")):
            va = "bottom" if value > 0 else "top"
            pad = 0.05 if value > 0 else -0.05
            ax.text(offset + w / 2, value / 10000 + pad,
                    f"{value/10000:+.2f}", ha="center", va=va, fontsize=8.3,
                    color=colour, fontweight=weight)
    # other corporations: one bar, with the buyback written inside it
    ax.add_patch(Rectangle((3 - w / 2 - 0.02, 0), w, 9242 / 10000,
                           facecolor=NAVY, edgecolor=PAPER, linewidth=1.0,
                           zorder=3))
    ax.text(3, 9242 / 10000 + 0.05, f"+{WON}9.24tn", ha="center", va="bottom",
            fontsize=9.0, color=INK, fontweight="bold")
    ax.annotate(f"{WON}8.73tn of this:\nits own buyback,\nits last day",
                xy=(3 + w / 2 - 0.02, 0.74), xytext=(3 + w / 2 + 0.14, 0.74),
                fontsize=7.9, color=ACCENT, ha="left", va="center",
                linespacing=1.45,
                arrowprops=dict(arrowstyle="-", color=ACCENT, lw=0.9,
                                shrinkA=1, shrinkB=1))

    ax.axhline(0, color=INK_SOFT, lw=0.9, zorder=2)
    ax.set_xticks([0, 1, 2, 3])
    ax.set_xticklabels([g[0] for g in groups] + ["Other\ncorporations"],
                       fontsize=9.2)
    ax.set_xlim(-0.55, 3.95)
    ax.set_ylim(-1.25, 1.34)
    ax.set_yticks([-1.0, -0.5, 0.0, 0.5, 1.0])
    ax.set_yticklabels([MINUS + "1.0", MINUS + "0.5", "0", "+0.5", "+1.0"],
                       fontsize=8.6)
    ax.grid(axis="y", color=LINE, lw=0.6, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)
    ax.text(3.95, 1.22, "grey: 11:49 snapshot   \u00b7   navy: the close",
            fontsize=8.0, color=MUTED, va="bottom", ha="right")
    panel_title(ax, "3", "Who bought, and who had to sell",
                "KOSPI cash market, net buying in trillions of won.")


def panel_ewy(ax) -> None:
    total, cash = 3.10, 0.90
    ax.add_patch(Rectangle((0, 0.38), total, 0.24, facecolor=ACCENT, alpha=0.20,
                           edgecolor=ACCENT, linewidth=1.1, zorder=3))
    ax.add_patch(Rectangle((0, 0.38), cash, 0.24, facecolor=TEAL,
                           edgecolor=TEAL, linewidth=1.1, zorder=4))
    ax.text(cash / 2, 0.50, f"{WON}0.9tn", ha="center", va="center",
            fontsize=9.6, color="white", fontweight="bold", zorder=5)
    ax.text(cash + (total - cash) / 2, 0.50, f"{WON}2.2tn to raise", ha="center",
            va="center", fontsize=9.4, color=ACCENT, fontweight="bold", zorder=5)
    ax.text(0, 0.68, "Cash the fund held on 11 December: 28% of what it owes",
            fontsize=8.8, color=TEAL, va="bottom", fontweight="bold")
    ax.text(0, 0.26,
            f"Total distribution about {WON}3.1tn \u2014 11.5% of the fund's roughly {WON}27tn of assets",
            fontsize=8.6, color=INK_SOFT, va="top")

    ax.text(0, 0.05, "Per share  $16.0817  =  $5.98 income  +  $10.10 realised capital gains (63%)",
            fontsize=9.0, color=INK, va="top")
    ax.text(0, -0.10, "December 2025: $2.0371. This is 7.9 times as much.",
            fontsize=9.0, color=INK, va="top")
    ax.text(0, -0.24,
            "The first year-end payout in nine years to carry capital gains \u2014 the residue of a market\n"
            "that ran from 4,309 to 9,114 and back to 5,040 during 2026.",
            fontsize=8.7, color=INK_SOFT, va="top", linespacing=1.6)

    ax.set_xlim(0, total * 1.03)
    ax.set_ylim(-0.82, 0.85)
    ax.axis("off")
    panel_title(ax, "4", "Why the seller had a Friday deadline",
                "iShares MSCI South Korea ETF (EWY): the distribution payable on 18 December 2026.")


def main() -> Path:
    fig = plt.figure(figsize=(15.2, 12.4))
    gs = fig.add_gridspec(2, 2, left=0.065, right=0.955, top=0.805, bottom=0.175,
                          wspace=0.24, hspace=0.66)

    fig.text(0.065, 0.955, "The index rose on two shares, and a fund's payout set the price",
             fontsize=19, color=INK, fontweight="bold", va="top")
    fig.text(0.065, 0.912,
             "KOSPI, 16 December 2026. The 0.59% close came from Samsung Electronics and SK hynix while 562 shares fell.",
             fontsize=10.2, color=INK_SOFT, va="top")
    fig.text(0.065, 0.880,
             "Behind both sides of the tape: a " + WON + "20tn buyback on its last day, and a " + WON + "3.1tn distribution due on Friday.",
             fontsize=10.2, color=INK_SOFT, va="top")

    panel_path(fig.add_subplot(gs[0, 0]))
    panel_breadth(fig.add_subplot(gs[0, 1]))
    panel_flows(fig.add_subplot(gs[1, 0]))
    panel_ewy(fig.add_subplot(gs[1, 1]))

    fig.text(0.065, 0.088,
             "Individuals bought the morning dip and sold the afternoon rally; institutions did the reverse. The corporate bid that answered "
             + MINUS + WON + "9.41tn of foreign selling was almost entirely one issuer buying its own shares, for the last time.",
             fontsize=8.7, color=INK_SOFT, va="top")

    fig.text(0.065, 0.030,
             "Sources: Korea Exchange prints carried by Yonhap, Herald Business, Metro, Newspim and Naver Finance; investor tallies from KRX, Yonhap and News1; "
             "Xinhua English flash of 16 December 2026, 12:13:15 Beijing time (13:13 KST); iShares EWY distributions; Kiwoom Securities via Financial News; "
             "Yonhap Infomax. Exchange tallies are provisional and revised after the close.",
             fontsize=7.7, color=MUTED, va="bottom")

    out = OUT / "korea-kospi-index-ewy-payout-2026.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    return out


if __name__ == "__main__":
    print(main())
