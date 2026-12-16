#!/usr/bin/env python3
"""Generate the infographic for the Korean autonomous-driving / Tesla TAD brief (16 December 2026).

Every figure is one cited in the article. The stock and index prints are the
Korea Exchange quotations as of 10:25 KST on 16 December 2026 (Naver Finance,
which carries the exchange feed); the 09:45 column is the Korea Exchange snapshot
reported by Aju Economy at 09:54.

  - Indices, 10:25 KST: KOSPI 4,893.04 (-117.00, -2.34%), opened 4,883.31
    (-2.53%), low 4,866.86 at 09:02 (-2.86%); KOSDAQ 724.76 (-15.76, -2.13%),
    opened 731.76 (-1.18%). Samsung Electronics 168,000 (-2.15%), SK hynix
    1,121,500 (-2.90%), LG Innotek 301,500 (-4.44%), Hyundai Mobis 388,500
    (-0.13%), HL Mando 39,800 (-0.38%). KOSPI market value 3,994tn won at 09:20
    (Yonhap).
  - The eight names, 10:25 KST (price / change / previous close / market value):
    Smart Radar System 424960 3,705 / +30.00% / 2,850 / 61.1bn won;
    FuronTeer 370090 6,070 / +29.98% / 4,670 / 51.9bn;
    Nextchip 396270 1,819 / +22.08% / 1,490 / 59.8bn;
    StradVision 475040 2,960 / +11.70% / 2,650 / 159.6bn;
    Telechips 054450 8,620 / +9.53% / 7,870 / 131.1bn;
    Motrex 118990 6,270 / +8.29% / 5,790 / 153.8bn;
    Tinkware 084730 5,660 / +7.40% / 5,270 / 62.9bn;
    A-Tech Solution 071670 4,345 / +4.45% / 4,160 / 43.5bn.
    Smart Radar System's ceiling on a 2,850 won close is 3,705; FuronTeer's is
    6,071, so 6,070 is one tick below it. The eight together are 723.7bn won.
  - The 09:45 KST snapshot (Aju Economy, 09:54, from Korea Exchange data):
    Smart Radar System +30.00%, FuronTeer +29.98%, Tinkware +25.05%,
    Nextchip +19.53%, StradVision +15.66%, Motrex +13.47%, Telechips +13.21%,
    A-Tech Solution +8.29%.
  - First nine months of 2026, consolidated, from the quarterly filings:
    Smart Radar System revenue 4.34bn won, operating loss 5.13bn, net loss
    9.49bn, R&D 59.61% of revenue (quarterly report, 13 November 2026);
    FuronTeer revenue 18.2bn, operating loss 2.2bn (quarterly report, and the
    Rezy Economics analysis of 28 November 2026); Nextchip revenue 38.2bn,
    operating loss 3.8bn, of which ADAS SoC sales 183m won, 0.48% of revenue
    (quarterly report, 16 November 2026); StradVision revenue 19.0bn, operating
    loss 33.4bn (12 November 2026); Telechips revenue 188.6bn, operating profit
    9.8bn, net loss 1.5bn (16 November 2026). Motrex third-quarter revenue
    279.5bn and operating profit 10.0bn; Tinkware third-quarter revenue 104.9bn
    and operating loss 5.1bn.
  - Price-to-book at 30 September 2026: Smart Radar System 2.55x on 1,453 won a
    share; FuronTeer 1.32x on 4,596 won; Nextchip 4.45x on 409 won; StradVision
    2.10x on 1,411 won (Naver Finance).
  - The theme: 26 listed Korean autonomous-driving names, 46tn won of combined
    market value on 15 December, of which Hyundai Mobis is 34.9tn (Ant Wiki
    theme table, 15 December 2026).
  - EU: Technical Committee on Motor Vehicles, Brussels, 15 December 2026;
    22 member states in favour, one abstention, none against (Agence Europe,
    Yonhap); Commission decision expected in January (CNBC, Reuters).

Run:  python3 scripts/make_chart_autonomous_tad.py
"""

from __future__ import annotations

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

NAMES = [
    ("Smart Radar System", 30.00, 30.00, 61.1),
    ("FuronTeer", 29.98, 29.98, 51.9),
    ("Nextchip", 19.53, 22.08, 59.8),
    ("StradVision", 15.66, 11.70, 159.6),
    ("Telechips", 13.21, 9.53, 131.1),
    ("Motrex", 13.47, 8.29, 153.8),
    ("Tinkware", 25.05, 7.40, 62.9),
    ("A-Tech Solution", 8.29, 4.45, 43.5),
]


def pct(value: float, digits: int = 2) -> str:
    sign = "+" if value > 0 else MINUS
    return f"{sign}{abs(value):.{digits}f}%"


def bare_axes(ax) -> None:
    ax.set_facecolor("none")
    for side in ("top", "right", "left", "bottom"):
        ax.spines[side].set_visible(False)


def make_chart() -> Path:
    fig = plt.figure(figsize=(13.6, 10.8), dpi=200)

    hax = fig.add_axes([0, 0, 1, 1])
    hax.set_xlim(0, 1)
    hax.set_ylim(0, 1)
    hax.axis("off")

    # --------------------------------------------------------------- header
    hax.text(
        0.026,
        0.978,
        "Europe let go of the wheel, and eight Korean micro-caps went up 30%",
        fontsize=18.2,
        fontweight="bold",
        color=INK,
        va="top",
    )
    hax.text(
        0.026,
        0.930,
        "At 10:25 on 16 December the KOSPI was down 2.34% and the KOSDAQ 2.13%, with foreigners selling a ninth session.\n"
        "Eight sensor and software names were up between 4.45% and 30.00%, on a European vote for a Tesla system that\n"
        "levels at 2, arrives in January, and has not been ordered by anyone in Korea.",
        fontsize=11.0,
        color=MUTED,
        va="top",
        linespacing=1.58,
    )
    hax.text(0.974, 0.978, "As of 10:25 KST, 16 December 2026", fontsize=10.2, color=MUTED, ha="right", va="top")
    hax.plot([0.026, 0.974], [0.858, 0.858], color=LINE, linewidth=1)

    # --------------------------------------- panel A: three numbers
    hax.text(0.030, 0.834, "The market, and the eight", fontsize=13.6, fontweight="bold")
    hax.text(
        0.030,
        0.810,
        "Change from Tuesday\u2019s close, 10:25 KST.",
        fontsize=8.6,
        color=MUTED,
        va="top",
    )

    stats = [
        (0.032, MINUS + "2.34%", "KOSPI", "4,893.04", ACCENT),
        (0.185, MINUS + "2.13%", "KOSDAQ", "724.76", ACCENT),
        (0.338, "+15.43%", "The eight, average", "4.45% to 30.00%", TEAL),
    ]
    for x, value, label, sub, color in stats:
        hax.text(x, 0.762, value, fontsize=25.0, fontweight="bold", color=color, va="center")
        hax.text(x + 0.002, 0.722, label, fontsize=9.4, color=INK_SOFT, va="center")
        hax.text(x + 0.002, 0.700, sub, fontsize=8.2, color=MUTED, va="center")

    hax.text(
        0.032,
        0.666,
        "The two largest members of the theme fell: Hyundai Mobis \u22120.13%, LG Innotek \u22124.44%, HL Mando \u22120.38%.\n"
        "The theme has 26 members worth \u20a946tn; Hyundai Mobis alone is \u20a934.7tn.",
        fontsize=8.5,
        color=INK_SOFT,
        va="top",
        linespacing=1.6,
    )
    hax.text(
        0.032,
        0.610,
        "The eight that rose are worth \u20a9724bn together \u2014 less than one day of SK hynix\u2019s \u20a9850bn\n"
        "buyback, in a market whose whole value fell to \u20a93,994tn at 09:20 this morning.",
        fontsize=8.5,
        color=MUTED,
        va="top",
        linespacing=1.6,
    )

    # ---------------------------------------- panel B: the day, by company
    hax.text(0.560, 0.834, "The same minutes, by company", fontsize=13.6, fontweight="bold")
    hax.text(
        0.560,
        0.810,
        "Teal: at the ceiling, or a tick under it. Grey: market value at 10:25.",
        fontsize=8.6,
        color=MUTED,
        va="top",
    )

    axb = fig.add_axes([0.598, 0.500, 0.352, 0.276])
    bare_axes(axb)
    axb.set_xlim(-1.8, 34)
    axb.set_ylim(-0.7, len(NAMES) - 0.3)
    axb.invert_yaxis()
    axb.set_yticks(range(len(NAMES)))
    axb.set_yticklabels([n[0] for n in NAMES], fontsize=8.6)
    axb.tick_params(axis="y", length=0, pad=4)
    axb.set_xticks([0, 10, 20, 30])
    axb.set_xticklabels(["0", "+10", "+20", "+30"], fontsize=7.6)
    axb.tick_params(axis="x", length=2)
    axb.grid(axis="x", color=LINE, linewidth=0.8, zorder=0)
    axb.set_axisbelow(True)
    for i, (name, early, now, cap) in enumerate(NAMES):
        color = TEAL if now >= 29.9 else NAVY
        axb.barh(i, now, height=0.52, color=color, zorder=3)
        if now >= 18:
            axb.text(now - 0.7, i, pct(now), va="center", ha="right", fontsize=8.6,
                     fontweight="bold", color="#ffffff", zorder=4)
        else:
            axb.text(now + 0.5, i, pct(now), va="center", ha="left", fontsize=8.6,
                     fontweight="bold", color=color, zorder=4)
        axb.text(34, i, f"\u20a9{cap:.0f}bn", va="center", ha="right", fontsize=7.8, color=MUTED, zorder=4)
    axb.axvline(-2.34, color=ACCENT, linewidth=1.1, linestyle=(0, (4, 2)), zorder=2)

    # ------------------------------------ panel C: 09:45 against 10:25
    hax.text(0.030, 0.462, "An hour later, the same eight", fontsize=13.6, fontweight="bold")
    hax.text(
        0.030,
        0.438,
        "Grey dot: the 09:45 print, from the exchange. Colour dot: 10:25.",
        fontsize=8.6,
        color=MUTED,
        va="top",
    )

    axc = fig.add_axes([0.212, 0.120, 0.238, 0.268])
    bare_axes(axc)
    axc.set_xlim(-1.8, 40)
    axc.set_ylim(-0.7, len(NAMES) - 0.3)
    axc.invert_yaxis()
    axc.set_yticks(range(len(NAMES)))
    axc.set_yticklabels([n[0] for n in NAMES], fontsize=8.6)
    axc.tick_params(axis="y", length=0, pad=6)
    axc.set_xticks([0, 10, 20, 30])
    axc.set_xticklabels(["0", "+10", "+20", "+30"], fontsize=7.6)
    axc.tick_params(axis="x", length=2)
    axc.grid(axis="x", color=LINE, linewidth=0.8, zorder=0)
    axc.set_axisbelow(True)
    for i, (name, early, now, cap) in enumerate(NAMES):
        axc.plot([early, now], [i, i], color=LINE, linewidth=3.4, solid_capstyle="round", zorder=2)
        axc.scatter([early], [i], s=24, color=GREY, zorder=4)
        color = TEAL if now >= 29.9 else (ACCENT if now < early - 0.01 else NAVY)
        axc.scatter([now], [i], s=38, color=color, zorder=5)
        if abs(now - early) >= 0.05:
            label = f"{now - early:+.2f}pt".replace("-", MINUS)
            axc.text(max(early, now) + 1.0, i, label, va="center", ha="left", fontsize=7.6,
                     color=color, fontweight="bold", zorder=6)

    hax.text(
        0.030,
        0.100,
        "Tinkware gave back 17.65 points in forty minutes; Motrex 5.18, StradVision 3.96, Telechips 3.68.\n"
        "Nextchip was the only one still rising. Smart Radar System and FuronTeer had nowhere to go.",
        fontsize=8.3,
        color=INK_SOFT,
        va="top",
        linespacing=1.55,
    )

    # --------------------------------- panel D: what they sell and what it earned
    hax.text(0.560, 0.462, "What they sell, and what it earned", fontsize=13.6, fontweight="bold")
    hax.text(
        0.560,
        0.438,
        "First nine months of 2026, consolidated, from the quarterly filings. In \u20a9bn.",
        fontsize=8.6,
        color=MUTED,
        va="top",
    )

    header = [("Company", 0.564, "left"), ("Market value", 0.772, "center"),
              ("9M revenue", 0.856, "center"), ("9M op. profit", 0.942, "center")]
    for label, x, align in header:
        hax.text(x, 0.404, label, fontsize=7.4, color=MUTED, ha=align, va="top")
    hax.plot([0.560, 0.972], [0.390, 0.390], color=LINE, linewidth=1)

    table = [
        ("Smart Radar System", 61.1, 4.3, -5.1),
        ("FuronTeer", 51.9, 18.2, -2.2),
        ("Nextchip", 59.8, 38.2, -3.8),
        ("StradVision", 159.6, 19.0, -33.4),
        ("Telechips", 131.1, 188.6, 9.8),
    ]
    for i, (name, cap, rev, op) in enumerate(table):
        y = 0.370 - i * 0.036
        hax.text(0.564, y, name, fontsize=8.4, color=INK, va="center")
        hax.text(0.772, y, f"{cap:,.1f}", fontsize=8.4, color=INK_SOFT, ha="center", va="center")
        hax.text(0.856, y, f"{rev:,.1f}", fontsize=8.4, color=INK_SOFT, ha="center", va="center")
        hax.text(0.942, y, f"{op:,.1f}".replace("-", MINUS), fontsize=8.4,
                 color=(TEAL if op > 0 else ACCENT), ha="center", va="center", fontweight="bold")

    hax.plot([0.560, 0.972], [0.196, 0.196], color=LINE, linewidth=1)
    hax.text(
        0.560,
        0.184,
        "Telechips is the only profit in the table \u2014 \u20a99.8bn on \u20a9188.6bn, a 5.2% margin \u2014 and its net\n"
        "result was still a \u20a91.5bn loss. Nextchip\u2019s ADAS SoC, the product the theme trades, made\n"
        "\u20a9183m of sales in nine months: 0.48% of revenue. Motrex and Tinkware report quarterly only,\n"
        "with third-quarter revenue of \u20a9279.5bn and \u20a9104.9bn and operating profit of \u20a910.0bn and \u2212\u20a95.1bn.",
        fontsize=7.2,
        color=MUTED,
        va="top",
        linespacing=1.6,
    )

    # ------------------------------------------------------------- footer
    hax.plot([0.026, 0.974], [0.050, 0.050], color=LINE, linewidth=1)
    hax.text(
        0.026,
        0.040,
        "Sources: Korea Exchange quotations at 10:25 KST on 16 December 2026, carried by Naver Finance; the 09:45 column from Aju Economy at 09:54, citing the exchange. Company\n"
        "figures from the third-quarter reports filed with DART on 12\u201316 November 2026. Theme size and membership from Ant Wiki, 15 December. Intraday prices move: these are prints, not closes.",
        fontsize=6.4,
        color=MUTED,
        va="top",
        linespacing=1.55,
    )

    out = OUT / "korea-autonomous-driving-tad-2026.png"
    fig.savefig(out, facecolor=PAPER)
    plt.close(fig)
    return out


if __name__ == "__main__":
    path = make_chart()
    print(f"wrote {path}")
