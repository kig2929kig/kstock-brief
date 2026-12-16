#!/usr/bin/env python3
"""Generate the infographic for the Korean autonomous-driving / Tesla TAD brief (16 December 2026).

Every figure is one cited in the article. The closing prints are the regular-session
close of 15:30 KST on 16 December 2026, as carried by Naver Finance from the Korea
Exchange feed; the 10:25 column is the exchange quotation at that minute, and the
09:45 column is the Korea Exchange snapshot reported by Aju Economy at 09:54.

  - Indices at the close: KOSPI 5,039.69 (+29.65, +0.59%), previous close 5,010.04,
    opened 4,883.31 (-2.53%), session low 4,862.12 (-2.95%), high 5,079.62 (+1.39%),
    turned positive around 11:50; KOSDAQ 732.52 (-8.00, -1.08%), opened 731.76
    (-1.18%), high 736.87, low 723.65. Samsung Electronics 174,000 (+1.34%), market
    value 1,017.3tn won; SK hynix 1,176,000 (+1.82%), 831.2tn won; Hyundai Motor
    266,000 (-1.12%); Kia 96,100 (-2.83%); Hyundai Mobis 382,000 (-1.80%), 34.3tn won;
    LG Innotek 314,000 (-0.48%), 7.4tn won. KOSPI breadth at the close: 299 risers,
    562 decliners, 48 unchanged.
  - The eight names at the close (price / change / market value in bn won):
    Smart Radar System 424960 3,705 / +30.00% / 61.1 (ceiling 3,705; at it all day);
    FuronTeer 370090 6,070 / +29.98% / 51.9 (ceiling 6,071; held it from the open);
    Nextchip 396270 1,840 / +23.49% / 60.5 (high 1,937, its ceiling);
    Telechips 054450 9,030 / +14.74% / 136.8 (low 7,630, high 9,900);
    A-Tech Solution 071670 4,670 / +12.26% / 46.7;
    Motrex 118990 6,470 / +11.74% / 158.8;
    StradVision 475040 2,855 / +7.74% / 153.9 (high 3,310, +24.91%);
    Tinkware 084730 5,640 / +7.02% / 62.7 (high 6,640, +26.00%).
    The eight together are 732.3bn won at the close, against 640.2bn at Tuesday's
    close: a gain of 92.1bn. The average close is +17.12%, against +15.43% at 10:25
    and +19.40% at 09:45.
  - The 09:45 KST snapshot (Aju Economy, 09:54, from Korea Exchange data):
    Smart Radar System +30.00%, FuronTeer +29.98%, Tinkware +25.05%,
    Nextchip +19.53%, StradVision +15.66%, Motrex +13.47%, Telechips +13.21%,
    A-Tech Solution +8.29%. The 10:25 prints are in the article's close table note.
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
  - Price-to-book at 30 September 2026, against the closing price: Smart Radar
    System 2.55x on 1,453 won a share; FuronTeer 1.32x on 4,596 won; Nextchip
    4.50x on 409 won; StradVision 2.02x on 1,411 won; Telechips 0.94x on 9,562 won.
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
WON = "\u20a9"

# name, 09:45 change, 10:25 change, close change, market value (bn won)
NAMES = [
    ("Smart Radar System", 30.00, 30.00, 30.00, 61.1),
    ("FuronTeer", 29.98, 29.98, 29.98, 51.9),
    ("Nextchip", 19.53, 22.08, 23.49, 60.5),
    ("Telechips", 13.21, 9.53, 14.74, 136.8),
    ("A-Tech Solution", 8.29, 4.45, 12.26, 46.7),
    ("Motrex", 13.47, 8.29, 11.74, 158.8),
    ("StradVision", 15.66, 11.70, 7.74, 153.9),
    ("Tinkware", 25.05, 7.40, 7.02, 62.7),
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
        "Eight Korean micro-caps closed up 30% while the KOSPI reversed",
        fontsize=18.2,
        fontweight="bold",
        color=INK,
        va="top",
    )
    hax.text(
        0.026,
        0.930,
        "The KOSPI was down 2.95% by mid-morning and closed 0.59% higher, as institutions bought Samsung Electronics and SK hynix.\n"
        "Eight sensor and software names closed between 7.02% and 30.00% higher, two of them at the limit, on a European vote for a Tesla\n"
        "system that is Level 2, arrives in January, and has not produced a single order in Korea.",
        fontsize=11.0,
        color=MUTED,
        va="top",
        linespacing=1.58,
    )
    hax.text(0.974, 0.978, "At the close, 15:30 KST, 16 December 2026", fontsize=10.2, color=MUTED, ha="right", va="top")
    hax.plot([0.026, 0.974], [0.858, 0.858], color=LINE, linewidth=1)

    # --------------------------------------- panel A: three numbers
    hax.text(0.030, 0.834, "The market, and the eight", fontsize=13.6, fontweight="bold")
    hax.text(
        0.030,
        0.810,
        "Change from Tuesday's close to the 15:30 close.",
        fontsize=8.6,
        color=MUTED,
        va="top",
    )

    stats = [
        (0.032, "+0.59%", "KOSPI", "5,039.69, from a 4,862.12 low", TEAL),
        (0.212, MINUS + "1.08%", "KOSDAQ", "732.52", ACCENT),
        (0.352, "+17.12%", "The eight, average", "7.02% to 30.00%", TEAL),
    ]
    for x, value, label, sub, color in stats:
        hax.text(x, 0.762, value, fontsize=25.0, fontweight="bold", color=color, va="center")
        hax.text(x + 0.002, 0.722, label, fontsize=9.4, color=INK_SOFT, va="center")
        hax.text(x + 0.002, 0.700, sub, fontsize=8.2, color=MUTED, va="center")

    hax.text(
        0.032,
        0.668,
        "The reversal was chips: Samsung Electronics +1.34%, SK hynix +1.82%, together " + WON + "28.3tn of value.\n"
        "The theme's head fell: Hyundai Mobis " + MINUS + "1.80%, LG Innotek " + MINUS + "0.48%, Hyundai Motor " + MINUS + "1.12%.",
        fontsize=8.5,
        color=INK_SOFT,
        va="top",
        linespacing=1.6,
    )
    hax.text(
        0.032,
        0.612,
        "The eight are worth " + WON + "732bn together, and their whole gain on the day was " + WON + "92bn.\n"
        "The KOSPI closed with 299 risers and 562 decliners: the index rose on a few large caps.",
        fontsize=8.5,
        color=MUTED,
        va="top",
        linespacing=1.6,
    )

    # ---------------------------------------- panel B: the close, by company
    hax.text(0.560, 0.834, "The close, by company", fontsize=13.6, fontweight="bold")
    hax.text(
        0.560,
        0.810,
        "Teal: at the limit, or a tick under it. Grey: market value at the close.",
        fontsize=8.6,
        color=MUTED,
        va="top",
    )

    axb = fig.add_axes([0.628, 0.500, 0.322, 0.276])
    bare_axes(axb)
    axb.set_xlim(-1.8, 36)
    axb.set_ylim(-0.7, len(NAMES) - 0.3)
    axb.invert_yaxis()
    axb.set_yticks(range(len(NAMES)))
    axb.set_yticklabels([n[0] for n in NAMES], fontsize=8.4)
    axb.tick_params(axis="y", length=0, pad=4)
    axb.set_xticks([0, 10, 20, 30])
    axb.set_xticklabels(["0", "+10", "+20", "+30"], fontsize=7.6)
    axb.tick_params(axis="x", length=2)
    axb.grid(axis="x", color=LINE, linewidth=0.8, zorder=0)
    axb.set_axisbelow(True)
    for i, (name, early, mid, now, cap) in enumerate(NAMES):
        color = TEAL if now >= 29.9 else NAVY
        axb.barh(i, now, height=0.52, color=color, zorder=3)
        if now >= 18:
            axb.text(now - 0.7, i, pct(now), va="center", ha="right", fontsize=8.6,
                     fontweight="bold", color="#ffffff", zorder=4)
        else:
            axb.text(now + 0.5, i, pct(now), va="center", ha="left", fontsize=8.6,
                     fontweight="bold", color=color, zorder=4)
        axb.text(36, i, WON + f"{cap:.0f}bn", va="center", ha="right", fontsize=7.8, color=MUTED, zorder=4)

    # --------------------------- panel C: 09:45, 10:25 and the close
    hax.text(0.030, 0.462, "The path: 09:45, 10:25, and the close", fontsize=13.6, fontweight="bold")
    hax.text(
        0.030,
        0.438,
        "Grey dot: 09:45. Small dot: 10:25. Large dot: the close.",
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
    axc.set_yticklabels([n[0] for n in NAMES], fontsize=8.4)
    axc.tick_params(axis="y", length=0, pad=6)
    axc.set_xticks([0, 10, 20, 30])
    axc.set_xticklabels(["0", "+10", "+20", "+30"], fontsize=7.6)
    axc.tick_params(axis="x", length=2)
    axc.grid(axis="x", color=LINE, linewidth=0.8, zorder=0)
    axc.set_axisbelow(True)
    for i, (name, early, mid, now, cap) in enumerate(NAMES):
        axc.plot([early, mid, now], [i, i, i], color=LINE, linewidth=3.4, solid_capstyle="round", zorder=2)
        axc.scatter([early], [i], s=26, color=GREY, zorder=4)
        axc.scatter([mid], [i], s=20, facecolor=PAPER, edgecolor=GREY, linewidth=1.1, zorder=4)
        color = TEAL if now >= 29.9 else (ACCENT if now < mid - 0.01 else NAVY)
        axc.scatter([now], [i], s=42, color=color, zorder=5)
        if abs(now - early) >= 3:
            label = (f"{now - early:+.2f}pt vs 09:45").replace("-", MINUS)
            axc.text(max(early, mid, now) + 1.2, i, label, va="center", ha="left",
                     fontsize=7.3, color=color, fontweight="bold", zorder=6)

    hax.text(
        0.030,
        0.100,
        "Tinkware closed 18.03 points below its 09:45 print, StradVision 7.92; A-Tech gained 3.97 more.\n"
        "Nextchip touched its ceiling of " + WON + "1,937 in the afternoon and closed " + WON + "97 below it.",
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
        "First nine months of 2026, consolidated, from the quarterly filings. In " + WON + "bn.",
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
        ("Nextchip", 60.5, 38.2, -3.8),
        ("StradVision", 153.9, 19.0, -33.4),
        ("Telechips", 136.8, 188.6, 9.8),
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
        "Telechips is the only profit in the table " + MINUS + " " + WON + "9.8bn on " + WON + "188.6bn, a 5.2% margin " + MINUS + " and its net\n"
        "result was still a " + WON + "1.5bn loss. Nextchip's ADAS SoC, the product the theme trades, made\n"
        + WON + "183m of sales in nine months: 0.48% of revenue. Motrex and Tinkware report quarterly only,\n"
        "with third-quarter revenue of " + WON + "279.5bn and " + WON + "104.9bn and operating profit of " + WON + "10.0bn and " + MINUS + WON + "5.1bn.",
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
        "Sources: Korea Exchange closing quotations of 15:30 KST on 16 December 2026, carried by Naver Finance; the 09:45 column from Aju Economy at 09:54, citing the exchange.\n"
        "Company figures from the third-quarter reports filed with DART on 12-16 November 2026. Theme size and membership from Ant Wiki, 15 December. Prices are closing prints, not advice.",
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
