#!/usr/bin/env python3
"""Generate the infographic for the 18 December 2026 K-Stock Brief.

Every figure below is one cited in the article.

  - KOSPI, 18 December 2026 (Korea Exchange, 15:30 close): previous close
    5,153.66; opened 5,145.57 (-0.16%); 5,125.33 at 09:04; 5,236.44 high
    shortly before 10:00 (+1.61%); 5,176.71 at 10:23; 5,167.58 at 11:00;
    5,160.22 at 12:38; 5,159.09 at 13:00; 5,160.92 at 14:00; 5,118.23 at
    15:00; 5,113.76 low at about 15:10 (-0.77%); close 5,150.48
    (-3.18, -0.06%). Reported prints joined by straight lines; it is not
    a minute-by-minute tape.
  - Investor flows, KOSPI cash market, in 100m won: Korea Exchange main
    board only at the 15:30 close (Yonhap, News1, Korea Economic Daily
    TV, Yonhap Infomax at 15:35) -- foreigners -2,909, individuals
    -2,008, institutions +4,228, other corporations +718; and the later
    KRX + Nextrade tally (Financial News, Newspim, Chosun Biz, Aju
    Press) -- foreigners -6,043, individuals -679, institutions +5,718,
    other corporations +1,037 (Korea Economic Daily).
  - Foreigners' net buying and selling by stock, Korea Exchange main
    board at 15:30, in 100m won (Yonhap table of 15:47): buys -- SK
    hynix +351.2, Samsung E&A +208.0, SK telecom +181.1, LS Electric
    +150.4, Doosan Enerbility +116.9, Hyundai Motor +93.5; sells --
    Samsung Electronics pref -1,361.8, Samsung Electronics -798.5,
    Hyundai Mobis -483.1, SK Inc. -202.5, LG Electronics -192.0, KEPCO
    -189.7.
  - Close-to-close moves, 18 December 2026, Korea Exchange: HD Hyundai
    Heavy Industries +6.18%, Hyundai Mobis +5.64%, Hyundai Engineering
    & Construction +5.48%, Samsung E&A +4.97%, BHI +4.97%, HD Korea
    Shipbuilding & Offshore Engineering +4.55%, Samsung Heavy
    Industries +3.65%, Doosan Enerbility +3.28%, Hyundai Motor +2.83%,
    Hanwha Ocean +2.71%, Kia +1.16%, SK hynix +0.08%, KOSPI -0.06%,
    Samsung Electronics -0.50%, KEPCO -4.91%.

Run:  python3 scripts/make_chart_micron_sellon.py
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
    prev = 5153.66
    pts = [
        (time(9, 0), 5145.57),
        (time(9, 4), 5125.33),
        (time(9, 58), 5236.44),
        (time(10, 23), 5176.71),
        (time(11, 0), 5167.58),
        (time(12, 38), 5160.22),
        (time(13, 0), 5159.09),
        (time(14, 0), 5160.92),
        (time(15, 0), 5118.23),
        (time(15, 10), 5113.76),
        (time(15, 30), 5150.48),
    ]
    xs = [minutes(p[0]) for p in pts]
    ys = [p[1] for p in pts]

    ax.axhline(prev, color=GREY, lw=1.0, ls=(0, (4, 3)), zorder=1)
    ax.text(minutes(time(8, 56)), 5101,
            "dashed: Thursday's close 5,153.66", fontsize=8.2, color=MUTED,
            ha="left", va="bottom")

    ax.axvline(minutes(time(12, 0)), color=TEAL, lw=0.9,
               ls=(0, (2, 3)), zorder=1)
    ax.text(minutes(time(12, 0)) + 5, 5226,
            "Around noon: BOJ raises its rate to 1.50%", fontsize=8.2, color=TEAL,
            ha="left", va="top", fontweight="bold")

    ax.plot(xs, ys, color=NAVY, lw=2.0, zorder=3, solid_joinstyle="round")
    for x, y in zip(xs, ys):
        ax.plot([x], [y], "o", ms=3.8, color=NAVY, zorder=4,
                markeredgecolor=PAPER, markeredgewidth=0.9)

    ax.annotate("09:58 high 5,236.44   +1.61%\nfirst move above 5,200 in six sessions",
                xy=(minutes(time(9, 58)), 5236.44),
                xytext=(minutes(time(10, 25)), 5243.0),
                fontsize=8.5, color=ACCENT, fontweight="bold", ha="left",
                va="bottom", linespacing=1.5,
                arrowprops=dict(arrowstyle="-", color=ACCENT, lw=0.9,
                                shrinkA=2, shrinkB=3))

    ax.annotate("15:10 low 5,113.76   " + MINUS + "0.77%\n85.96 points below the high",
                xy=(minutes(time(15, 10)), 5113.76),
                xytext=(minutes(time(11, 5)), 5141.0),
                fontsize=8.4, color=TEAL, fontweight="bold", ha="left",
                va="top", linespacing=1.5,
                arrowprops=dict(arrowstyle="-", color=TEAL, lw=0.9,
                                shrinkA=2, shrinkB=3))

    ax.annotate("close 5,150.48   " + MINUS + "3.18   " + MINUS + "0.06%",
                xy=(minutes(time(15, 30)), 5150.48),
                xytext=(minutes(time(14, 2)), 5172.5),
                fontsize=8.8, color=INK, fontweight="bold", ha="left",
                va="bottom",
                arrowprops=dict(arrowstyle="-", color=INK_SOFT, lw=0.8,
                                shrinkA=3, shrinkB=4))

    ax.set_xlim(minutes(time(8, 50)), minutes(time(16, 30)))
    ax.set_ylim(5100, 5262)
    ticks = [(9, 0), (10, 0), (11, 0), (12, 0), (13, 0), (14, 0), (15, 0)]
    ax.set_xticks([minutes(time(h, m)) for h, m in ticks])
    ax.set_xticklabels([f"{h:02d}:{m:02d}" for h, m in ticks], fontsize=8.6)
    yticks = [5120, 5160, 5200, 5240]
    ax.set_yticks(yticks)
    ax.set_yticklabels([f"{v:,}" for v in yticks], fontsize=8.4)
    ax.grid(axis="y", color=LINE, lw=0.6, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)

    panel_title(ax, "1", "The morning high was given back",
                "KOSPI, 18 December 2026, KST. Reported prints joined by straight lines, not a minute-by-minute tape.")


def panel_tallies(ax) -> None:
    groups = [
        ("Foreigners", -290.9, -604.3),
        ("Individuals", -200.8, -67.9),
        ("Institutions", 422.8, 571.8),
        ("Other\ncorporations", 71.8, 103.7),
    ]
    w = 0.30
    for i, (_, krx, both) in enumerate(groups):
        for offset, value, colour in ((i - w / 2 - 0.02, krx, GREY),
                                      (i + w / 2 + 0.02, both, NAVY)):
            ax.add_patch(Rectangle((offset, 0), w, value, facecolor=colour,
                                   edgecolor=PAPER, linewidth=1.0, zorder=3))
        for offset, value, colour, weight in (
            (i - w / 2 - 0.02, krx, MUTED, "normal"),
            (i + w / 2 + 0.02, both, INK, "bold"),
        ):
            va = "bottom" if value > 0 else "top"
            pad = 14 if value > 0 else -14
            label = f"{value:+.1f}".replace("-", MINUS)
            ax.text(offset + w / 2, value + pad, label, ha="center", va=va,
                    fontsize=8.4, color=colour, fontweight=weight)

    ax.axhline(0, color=INK_SOFT, lw=0.9, zorder=2)
    ax.set_xticks([0, 1, 2, 3])
    ax.set_xticklabels([g[0] for g in groups], fontsize=9.0)
    ax.set_xlim(-0.45, 3.55)
    ax.set_ylim(-720, 760)
    ax.set_yticks([-600, -300, 0, 300, 600])
    ax.set_yticklabels([MINUS + "600", MINUS + "300", "0", "+300", "+600"],
                       fontsize=8.4)
    ax.grid(axis="y", color=LINE, lw=0.6, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)
    ax.text(-0.42, 742, "grey: KRX main board at 15:30", fontsize=7.9,
            color=MUTED, va="top", ha="left")
    ax.text(-0.42, 687, "navy: KRX + Nextrade, published later", fontsize=7.9,
            color=NAVY, va="top", ha="left")

    panel_title(ax, "2", "Two tallies, one session",
                "KOSPI cash market net buying. The gap between the bars is the alternative exchange.")


def panel_foreign(ax) -> None:
    buys = [
        ("SK hynix", 35.1),
        ("Samsung E&A", 20.8),
        ("SK telecom", 18.1),
        ("LS Electric", 15.0),
        ("Doosan Enerbility", 11.7),
        ("Hyundai Motor", 9.4),
    ]
    sells = [
        ("Samsung Elec. pref", -136.2),
        ("Samsung Electronics", -79.9),
        ("Hyundai Mobis", -48.3),
        ("SK Inc.", -20.3),
        ("LG Electronics", -19.2),
        ("KEPCO", -19.0),
    ]
    rows = [("buy", n, v) for n, v in buys] + [("sell", n, v) for n, v in sells]
    y = len(rows) - 1
    for kind, name, value in rows:
        colour = TEAL if kind == "buy" else ACCENT
        ax.barh(y, value, height=0.62, color=colour, edgecolor=PAPER,
                linewidth=0.8, zorder=3)
        if value > 0:
            ax.text(value + 3, y, f"+{value:.1f}", va="center", ha="left",
                    fontsize=8.3, color=colour, fontweight="bold")
            ax.text(-4, y, name, va="center", ha="right", fontsize=8.5,
                    color=INK)
        else:
            ax.text(value - 3, y, f"{value:.1f}".replace("-", MINUS),
                    va="center", ha="right", fontsize=8.3, color=colour,
                    fontweight="bold")
            ax.text(4, y, name, va="center", ha="left", fontsize=8.5,
                    color=INK)
        y -= 1
    ax.axvline(0, color=INK_SOFT, lw=0.9, zorder=2)
    ax.set_xlim(-215, 95)
    ax.set_ylim(-1.9, len(rows) - 0.2)
    ax.set_yticks([])
    ax.set_xticks([-150, -100, -50, 0, 50])
    ax.set_xticklabels([MINUS + "150", MINUS + "100", MINUS + "50", "0", "+50"],
                       fontsize=8.3)
    ax.grid(axis="x", color=LINE, lw=0.6, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)
    ax.text(-212, len(rows) - 0.5,
            "SOLD  " + MINUS + "bn won",
            fontsize=8.0, color=ACCENT, fontweight="bold", va="bottom")
    ax.text(92, len(rows) - 0.5, "BOUGHT  +bn won", fontsize=8.0,
            color=TEAL, fontweight="bold", va="bottom", ha="right")
    ax.text(-212, -1.75,
            "11th consecutive selling day: " + MINUS + WON + "290.9bn on the main board, about "
            + WON + "12.2tn over the streak. Summarised from the 20-stock table at left.",
            fontsize=8.0, color=INK_SOFT, va="bottom")

    panel_title(ax, "3", "Foreigners sold Samsung and bought SK hynix",
                "Korea Exchange main-board net buying by stock, 15:30 tally, in billions of won.")


def panel_rotation(ax) -> None:
    rows = [
        ("HD Hyundai Heavy", 6.18, TEAL),
        ("Hyundai Mobis", 5.64, TEAL),
        ("Hyundai E&C", 5.48, TEAL),
        ("Samsung E&A", 4.97, TEAL),
        ("BHI", 4.97, TEAL),
        ("HD KSOE", 4.55, TEAL),
        ("Samsung Heavy", 3.65, TEAL),
        ("Doosan Enerbility", 3.28, TEAL),
        ("Hyundai Motor", 2.83, TEAL),
        ("Hanwha Ocean", 2.71, TEAL),
        ("Kia", 1.16, TEAL),
        ("SK hynix", 0.08, NAVY),
        ("KOSPI", -0.06, NAVY),
        ("Samsung Electronics", -0.50, NAVY),
        ("KEPCO", -4.91, ACCENT),
    ]
    y = len(rows) - 1
    for name, value, colour in rows:
        ax.barh(y, value, height=0.62, color=colour, edgecolor=PAPER,
                linewidth=0.8, zorder=3)
        if value >= 0:
            ax.text(value + 0.12, y, f"+{value:.2f}%", va="center", ha="left",
                    fontsize=8.2, color=colour, fontweight="bold")
            ax.text(-0.12, y, name, va="center", ha="right", fontsize=8.4,
                    color=INK)
        else:
            ax.text(value - 0.12, y, f"{value:.2f}%".replace("-", MINUS),
                    va="center", ha="right", fontsize=8.2, color=colour,
                    fontweight="bold")
            ax.text(0.12, y, name, va="center", ha="left", fontsize=8.4,
                    color=INK)
        y -= 1
    ax.axvline(0, color=INK_SOFT, lw=0.9, zorder=2)
    ax.set_xlim(-7.2, 8.9)
    ax.set_ylim(-0.8, len(rows) - 0.2)
    ax.set_yticks([])
    ax.set_xticks([-4, -2, 0, 2, 4, 6])
    ax.set_xticklabels([MINUS + "4", MINUS + "2", "0", "+2", "+4", "+6"],
                       fontsize=8.3)
    ax.grid(axis="x", color=LINE, lw=0.6, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)
    ax.text(-7.15, len(rows) - 0.5, "DOWN", fontsize=8.0, color=ACCENT,
            fontweight="bold", va="bottom")
    ax.text(8.85, len(rows) - 0.5, "UP", fontsize=8.0, color=TEAL,
            fontweight="bold", va="bottom", ha="right")

    panel_title(ax, "4", "The rotation: Peru, the summit, a buyback",
                "Close-to-close moves on 18 December 2026. 389 shares rose and 468 fell.")


def main() -> Path:
    fig = plt.figure(figsize=(15.2, 12.4))
    gs = fig.add_gridspec(2, 2, left=0.065, right=0.955, top=0.795, bottom=0.175,
                          wspace=0.26, hspace=0.66, width_ratios=[1.0, 1.0])

    fig.text(0.065, 0.958,
             "Micron's sell-on met a rotation, and the KOSPI held 5,150",
             fontsize=19, color=INK, fontweight="bold", va="top")
    fig.text(0.065, 0.916,
             "KOSPI, 18 December 2026. The index closed at 5,150.48 ("
             + MINUS + "0.06%) after a 5,236.44 morning high: Micron's sell-on and the BOJ's 1.50% hike "
             "capped the two chipmakers.",
             fontsize=10.0, color=INK_SOFT, va="top")
    fig.text(0.065, 0.883,
             "Foreigners sold an 11th straight day — " + MINUS + WON + "290.9bn on the main board, "
             + MINUS + WON + "604.3bn with Nextrade — and inside that sold Samsung Electronics while "
             "buying SK hynix.",
             fontsize=10.0, color=INK_SOFT, va="top")

    panel_path(fig.add_subplot(gs[0, 0]))
    panel_tallies(fig.add_subplot(gs[0, 1]))
    panel_foreign(fig.add_subplot(gs[1, 0]))
    panel_rotation(fig.add_subplot(gs[1, 1]))

    fig.text(0.065, 0.100,
             "Volume: " + WON + "15.63tn on the Korea Exchange main board and " + WON + "8.10tn more on Nextrade across both markets. "
             "Breadth: 389 up, 51 flat, 468 down on the KOSPI; the KOSDAQ rose 0.47% to 746.92.",
             fontsize=8.4, color=INK_SOFT, va="top", linespacing=1.5)
    fig.text(0.065, 0.068,
             "Nextrade trades separately and is published separately from the Korea Exchange investor statistics, so the two flow tallies are not comparable line by line; "
             "neither is final until after 20:30.",
             fontsize=8.4, color=INK_SOFT, va="top", linespacing=1.5)

    fig.text(0.065, 0.010,
             "Sources: Korea Exchange prints via Yonhap, News1, Seoul Shinmun, Financial News, Newspim, Chosun Biz, Korea Times and Seoul Economic Daily; "
             "investor tallies from KRX via Yonhap and Yonhap Infomax; Nextrade intraday turnover; Micron investor relations; Bank of Japan.\n"
             "Exchange tallies are provisional and revised after the close; the two flow tallies cover different markets.",
             fontsize=7.4, color=MUTED, va="bottom", linespacing=1.5)

    out = OUT / "korea-kospi-micron-sellon-2026.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    return out


if __name__ == "__main__":
    print(main())
