#!/usr/bin/env python3
"""Generate the infographic for the 21 December 2026 K-Stock Brief.

Every figure below is one cited in the article.

  - KOSPI, 21 December 2026 (Korea Exchange, 15:30 close): previous close
    5,150.48; opened 5,212.94 (+1.21%); 5,156.03 low at about 10:05;
    crossed 5,300 at about 14:27 (first time since 10 December);
    5,305.79 high at about 15:03; close 5,290.34 (+139.86, +2.72%).
    Reported prints joined by straight lines; it is not a minute-by-minute
    tape.
  - Investor flows, KOSPI cash market, in billions of won: Korea Exchange
    main board only (Yonhap, NewsPim, Focus Times, Seoul Shinmun) --
    institutions +1,296.2, foreigners -413.7 (other publications printed
    -421.0 to -424.0 for the same 15:30 tally), individuals -907.6; and
    the later KRX + Nextrade tally (MoneyToday) -- institutions +1,438.4,
    foreigners -143.7, individuals -1,308.5.
  - Foreign net selling on the KOSPI main board over the 12 sessions of
    4-21 December 2026, in trillions of won: 12.544 total, of which
    SK hynix 4.778 and Samsung Electronics 4.258 (72.03%), other KOSPI
    stocks 3.508 (E-today, 21 December 2026). Day 12 was -0.41tn against
    an average of about -1.1tn over the prior 11 sessions (Yonhap).
    Foreign ownership on 18 December: Samsung Electronics 45.6% (lowest
    since 2008-09, about 17 years; Maeil Business puts 17 December at
    45.61%) and SK hynix 49.1% (E-today; 49.07% on 17 December).
  - Close-to-close moves, 21 December 2026, Korea Exchange: Hyundai Motor
    +15.23%, Hyundai AutoEver +13.69%, Hanwha Aerospace +11.48%, Hyundai
    Mobis +8.50%, Samsung Life +7.37%, Kia +7.17%, Samsung C&T +6.94%,
    Samsung Electronics pref +5.84%, Samsung Electronics +4.21%, SK
    Square +3.09%, KOSPI +2.72%, Samsung Electro-Mechanics +2.35%, SK
    hynix +1.80%, Samsung Biologics -0.87%, Celltrion -1.89%.

Run:  python3 scripts/make_chart_inst_hyundai.py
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
    prev = 5150.48
    pts = [
        (time(9, 0), 5212.94),
        (time(10, 5), 5156.03),
        (time(14, 27), 5300.00),
        (time(15, 3), 5305.79),
        (time(15, 30), 5290.34),
    ]
    xs = [minutes(p[0]) for p in pts]
    ys = [p[1] for p in pts]

    ax.axhline(prev, color=GREY, lw=1.0, ls=(0, (4, 3)), zorder=1)
    ax.text(minutes(time(16, 14)), 5126,
            "dashed: Friday's close 5,150.48", fontsize=8.2, color=MUTED,
            ha="right", va="bottom")

    ax.axvline(minutes(time(10, 5)), color=ACCENT, lw=0.9,
               ls=(0, (2, 3)), zorder=1)
    ax.text(minutes(time(10, 1)), 5134,
            "10:05 low 5,156.03", fontsize=8.4, color=ACCENT, fontweight="bold",
            ha="right", va="bottom")

    ax.axvline(minutes(time(14, 27)), color=TEAL, lw=0.9,
               ls=(0, (2, 3)), zorder=1)

    ax.plot(xs, ys, color=NAVY, lw=2.0, zorder=3, solid_joinstyle="round")
    for x, y in zip(xs, ys):
        ax.plot([x], [y], "o", ms=3.8, color=NAVY, zorder=4,
                markeredgecolor=PAPER, markeredgewidth=0.9)

    ax.annotate("09:00 open 5,212.94   +1.21%",
                xy=(minutes(time(9, 0)), 5212.94),
                xytext=(minutes(time(9, 12)), 5252.0),
                fontsize=8.5, color=INK, fontweight="bold", ha="left",
                va="bottom",
                arrowprops=dict(arrowstyle="-", color=INK_SOFT, lw=0.8,
                                shrinkA=2, shrinkB=3))

    ax.annotate("15:03 high 5,305.79   +3.02%",
                xy=(minutes(time(15, 3)), 5305.79),
                xytext=(minutes(time(11, 5)), 5318.0),
                fontsize=8.5, color=ACCENT, fontweight="bold", ha="left",
                va="bottom",
                arrowprops=dict(arrowstyle="-", color=ACCENT, lw=0.9,
                                shrinkA=2, shrinkB=3))

    ax.annotate("close 5,290.34\n+139.86   +2.72%",
                xy=(minutes(time(15, 30)), 5290.34),
                xytext=(minutes(time(16, 14)), 5282.0),
                fontsize=8.8, color=INK, fontweight="bold", ha="right",
                va="top", linespacing=1.5)

    ax.set_xlim(minutes(time(8, 50)), minutes(time(16, 20)))
    ax.set_ylim(5110, 5340)
    ticks = [(9, 0), (10, 0), (11, 0), (12, 0), (13, 0), (14, 0), (15, 0)]
    ax.set_xticks([minutes(time(h, m)) for h, m in ticks])
    ax.set_xticklabels([f"{h:02d}:{m:02d}" for h, m in ticks], fontsize=8.6)
    yticks = [5150, 5200, 5250, 5300]
    ax.set_yticks(yticks)
    ax.set_yticklabels([f"{v:,}" for v in yticks], fontsize=8.4)
    ax.grid(axis="y", color=LINE, lw=0.6, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)

    panel_title(ax, "1", "Down first, then up 149.76 points",
                "KOSPI, 21 December 2026, KST. The teal line marks 14:27, the first move above 5,300 since 10 December.")


def panel_tallies(ax) -> None:
    groups = [
        ("Institutions", 1296.2, 1438.4),
        ("Foreigners", -413.7, -143.7),
        ("Individuals", -907.6, -1308.5),
    ]
    w = 0.32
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
            pad = 26 if value > 0 else -26
            label = f"{value:+,.1f}".replace("-", MINUS)
            ax.text(offset + w / 2, value + pad, label, ha="center", va=va,
                    fontsize=8.4, color=colour, fontweight=weight)

    ax.axhline(0, color=INK_SOFT, lw=0.9, zorder=2)
    ax.set_xticks([0, 1, 2])
    ax.set_xticklabels([g[0] for g in groups], fontsize=9.0)
    ax.set_xlim(-0.5, 2.5)
    ax.set_ylim(-2040, 1980)
    ax.set_yticks([-1500, -1000, -500, 0, 500, 1000, 1500])
    ax.set_yticklabels([MINUS + "1,500", MINUS + "1,000", MINUS + "500", "0",
                        "+500", "+1,000", "+1,500"], fontsize=8.4)
    ax.grid(axis="y", color=LINE, lw=0.6, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)
    ax.text(-0.48, -420, "grey: KRX main board at 15:30", fontsize=7.9,
            color=MUTED, va="top", ha="left",
            bbox=dict(facecolor=PAPER, edgecolor="none", pad=1.5))
    ax.text(-0.48, -660, "navy: KRX + Nextrade, published later", fontsize=7.9,
            color=NAVY, va="top", ha="left",
            bbox=dict(facecolor=PAPER, edgecolor="none", pad=1.5))
    ax.text(-0.48, -1950,
            "Foreigners' main-board print ranged " + MINUS + WON + "413.7bn to " + MINUS + WON
            + "424.0bn across publications;\nYonhap's figure is used here. Institutions' net buying ran from +"
            + WON + "475.6bn at 11:00 to +" + WON + "1,388.8bn at 14:00.",
            fontsize=7.9, color=INK_SOFT, va="bottom", ha="left", linespacing=1.5,
            bbox=dict(facecolor=PAPER, edgecolor="none", pad=1.5))

    panel_title(ax, "2", "Two tallies, one session",
                "KOSPI cash net buying, billions of won. Grey: main board at 15:30; navy: with Nextrade.")


def panel_twelve_days(ax) -> None:
    total = 12.544
    parts = [
        ("SK hynix", 4.778, NAVY),
        ("Samsung Electronics", 4.258, TEAL),
        ("other KOSPI stocks", 3.508, SAND),
    ]
    left = 0.0
    y = 3.30
    for name, value, colour in parts:
        ax.add_patch(Rectangle((left - value, y), value, 0.66, facecolor=colour,
                               edgecolor=PAPER, linewidth=1.2, zorder=3))
        mid = left - value / 2
        share = value / total * 100
        label_colour = INK if colour == SAND else PAPER
        ax.text(mid, y + 0.33, f"{name}\n{value:.3f}tn \u00b7 {share:.1f}%",
                ha="center", va="center", fontsize=7.9, color=label_colour,
                fontweight="bold", linespacing=1.6)
        left -= value

    ax.text(-13.3, 4.65,
            "Foreign net selling, 4 " + MINUS + " 21 December: " + WON + "12.544tn over 12 sessions, "
            + WON + "9.036tn (72.03%) in two stocks.",
            fontsize=8.2, color=INK_SOFT, va="top", ha="left")

    # Day 12 against the prior 11-session daily average
    bars = [
        ("Prior 11 sessions,\ndaily average", -1.10, GREY, 2.10),
        ("Day 12 (21 December),\nmain board only", -0.4137, NAVY, 1.35),
    ]
    for name, value, colour, yy in bars:
        ax.barh(yy, value, height=0.42, color=colour, edgecolor=PAPER,
                linewidth=0.8, zorder=3)
        ax.text(value - 0.15, yy, f"{value:.3f}".replace("-", MINUS),
                va="center", ha="right", fontsize=8.4, color=colour,
                fontweight="bold")
        ax.text(0.25, yy, name, va="center", ha="left", fontsize=8.3,
                color=INK, linespacing=1.4)

    ax.axvline(0, color=INK_SOFT, lw=0.9, zorder=2)
    ax.set_xlim(-13.5, 4.6)
    ax.set_ylim(-0.55, 4.85)
    ax.set_yticks([])
    ax.set_xticks([-12, -9, -6, -3, 0])
    ax.set_xticklabels([MINUS + "12", MINUS + "9", MINUS + "6", MINUS + "3", "0"], fontsize=8.3)
    ax.grid(axis="x", color=LINE, lw=0.6, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)
    ax.text(-13.3, -0.42,
            "Trillions of won. Foreign ownership on 18 December: Samsung Electronics 45.6%\n(lowest in about 17 years, since 2008" + MINUS + "09) and SK hynix 49.1%.",
            fontsize=7.8, color=INK_SOFT, va="top", ha="left", linespacing=1.5,
            bbox=dict(facecolor=PAPER, edgecolor="none", pad=1.5))

    panel_title(ax, "3", "Twelve days of selling, concentrated in two stocks",
                "Foreign net selling on the KOSPI main board. On day 12 the pace slowed to well under half the streak's average.")


def panel_movers(ax) -> None:
    rows = [
        ("Hyundai Motor", 15.23, TEAL),
        ("Hyundai AutoEver", 13.69, TEAL),
        ("Hanwha Aerospace", 11.48, TEAL),
        ("Hyundai Mobis", 8.50, TEAL),
        ("Samsung Life", 7.37, TEAL),
        ("Kia", 7.17, TEAL),
        ("Samsung C&T", 6.94, TEAL),
        ("Samsung Electronics pref", 5.84, TEAL),
        ("Samsung Electronics", 4.21, TEAL),
        ("SK Square", 3.09, TEAL),
        ("KOSPI", 2.72, NAVY),
        ("Samsung Electro-Mechanics", 2.35, TEAL),
        ("SK hynix", 1.80, TEAL),
        ("Samsung Biologics", -0.87, ACCENT),
        ("Celltrion", -1.89, ACCENT),
    ]
    y = len(rows) - 1
    for name, value, colour in rows:
        ax.barh(y, value, height=0.62, color=colour, edgecolor=PAPER,
                linewidth=0.8, zorder=3)
        if value >= 0:
            ax.text(value + 0.25, y, f"+{value:.2f}%", va="center", ha="left",
                    fontsize=8.2, color=colour, fontweight="bold")
            ax.text(-0.25, y, name, va="center", ha="right", fontsize=8.4,
                    color=INK)
        else:
            ax.text(value - 0.25, y, f"{value:.2f}%".replace("-", MINUS),
                    va="center", ha="right", fontsize=8.2, color=colour,
                    fontweight="bold")
            ax.text(0.25, y, name, va="center", ha="left", fontsize=8.4,
                    color=INK)
        y -= 1
    ax.axvline(0, color=INK_SOFT, lw=0.9, zorder=2)
    ax.set_xlim(-6.0, 21.0)
    ax.set_ylim(-2.2, len(rows) - 0.1)
    ax.set_yticks([])
    ax.set_xticks([-2, 0, 5, 10, 15])
    ax.set_xticklabels([MINUS + "2", "0", "+5", "+10", "+15"], fontsize=8.3)
    ax.grid(axis="x", color=LINE, lw=0.6, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)
    ax.text(-5.85, -1.35,
            "KOSDAQ +1.64% to 759.19. Breadth: 578 shares rose, 286 fell, 45 were unchanged.",
            fontsize=7.9, color=INK_SOFT, va="top",
            bbox=dict(facecolor=PAPER, edgecolor="none", pad=1.5))

    panel_title(ax, "4", "Hyundai's 15% day pulled the group up",
                "Close-to-close moves on 21 December 2026, Korea Exchange.")


def main() -> Path:
    fig = plt.figure(figsize=(15.2, 12.4))
    gs = fig.add_gridspec(2, 2, left=0.065, right=0.955, top=0.795, bottom=0.175,
                          wspace=0.26, hspace=0.66, width_ratios=[1.0, 1.0])

    fig.text(0.065, 0.958,
             "Institutions bought " + WON + "1.3tn, Hyundai rose 15%, and the KOSPI touched 5,300",
             fontsize=19, color=INK, fontweight="bold", va="top")
    fig.text(0.065, 0.916,
             "KOSPI, 21 December 2026. The index closed at 5,290.34 (+2.72%) after dipping to 5,156.03 at 10:05 and "
             "reaching 5,305.79 at 15:03.",
             fontsize=10.0, color=INK_SOFT, va="top")
    fig.text(0.065, 0.883,
             "Record December exports lifted the chipmakers, and CES 2027 robotics expectations sent Hyundai Motor up 15.23%. "
             "Foreigners sold a 12th straight day — but only " + MINUS + WON + "0.41tn on the main board.",
             fontsize=10.0, color=INK_SOFT, va="top")

    panel_path(fig.add_subplot(gs[0, 0]))
    panel_tallies(fig.add_subplot(gs[0, 1]))
    panel_twelve_days(fig.add_subplot(gs[1, 0]))
    panel_movers(fig.add_subplot(gs[1, 1]))

    fig.text(0.065, 0.100,
             "Turnover: " + WON + "14.525tn on the Korea Exchange main board (193.47m shares) and " + WON + "8.691tn on the KOSDAQ; "
             "Nextrade's pre-market and main session added " + WON + "8.8015tn across both boards. Won: " + WON + "1,332.4 a dollar, "
             + WON + "5.7 stronger.",
             fontsize=8.4, color=INK_SOFT, va="top", linespacing=1.5)
    fig.text(0.065, 0.068,
             "Foreigners also bought " + WON + "137.9bn of KOSPI 200 futures. Nextrade trades and reports separately from the Korea Exchange investor statistics, "
             "so the two flow tallies are not comparable line by line; neither is final until after the evening session.",
             fontsize=8.4, color=INK_SOFT, va="top", linespacing=1.5)

    fig.text(0.065, 0.010,
             "Sources: Korea Exchange prints via Yonhap, Maeil Business, NewsPim, Focus Times, Seoul Shinmun, Businesskorea and MoneyToday; "
             "investor tallies from KRX via Yonhap, Yonhap Infomax and E-today; customs data via the Korea Customs Service; company filings.\\n"
             "Exchange tallies are provisional and revised after the close; the two flow tallies cover different markets.",
             fontsize=7.4, color=MUTED, va="bottom", linespacing=1.5)

    out = OUT / "korea-kospi-inst-hyundai-2026.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    return out


if __name__ == "__main__":
    print(main())
