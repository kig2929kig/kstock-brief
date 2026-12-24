#!/usr/bin/env python3
"""Generate the infographic for the 24 December 2026 K-Stock Brief (#26).

Every figure below is one cited in the article or in a public primary
document. Prices are the 24 December 2026 15:30 KST Korea Exchange close.

  Panel 1 - 24 December close moves (Korea Exchange):
      BH (090460) 19,900 won (+22.76%), Hyundai AutoEver (307950) 500,000
      (+9.17%), LG Innotek (011070) 369,000 (+7.42%), LG CNS (064400)
      104,800 (+7.05%), LG Electronics (066570) 177,800 (+5.52%),
      Samsung SDS (018260) 306,000 (+5.52%), Hyundai Mobis (012330)
      460,500 (+3.60%), Hyundai Motor (005380) 326,500 (+3.16%),
      Rainbow Robotics (277810) 536,000 (+2.10%), Samsung Electronics
      (005930) 183,700 (+1.60%), Kia (000270) 111,500 (+1.46%).
      KOSPI 5,246.43 (+0.44%), KOSDAQ 737.23 (-0.45%).

  Panel 2 - December to date (1-23 Dec, Etoday, 23 Dec 2026) and the
      24 December close move (KRX):
      SL +29.46% / +0.76%; Hyundai Mobis +24.51% / +3.60%;
      HL Mando +19.45% / +1.65%; Hyundai AutoEver +17.89% / +9.17%;
      Hyundai Motor +12.23% / +3.16%; Kia +11.01% / +1.46%.
      KOSPI 24 Dec: open 5,293.32 (+1.34%), high 5,297.60, low 5,230.48,
      close 5,246.43 (+0.44%).

  Panel 3 - Exposure map:
      Motional (majority-owned by Hyundai Motor Group) and Uber launched
      fully driverless commercial robotaxi service in Las Vegas on
      2 Dec 2026; IONIQ 5 robotaxi; fewer than a dozen cars at launch
      (Reuters); not airport or highways (CEO to Reuters).
      Boston Dynamics, 16 Dec 2026: Atlas end-to-end sequencing pilot at
      HMGMA RMAC, 98% completion and 9.5% intervention (about one every
      20 minutes), most interventions by natural-language prompt.
      Hyundai Motor Group targets Atlas at HMGMA sequencing in 2028 and
      assembly from 2030.
      Hyundai Mobis: Atlas actuator prototypes from Nov 2026; about 4,000
      units / 23bn won for 90 Atlas units in 2027 (company, via Hankooki);
      2028 mass production target; hand gripper in development.
      BH EVS (BH's subsidiary): wireless charging module system for Atlas;
      PoC supply, no contract value disclosed (ETNews, Hankyung, Daishin).
      Daishin Securities, 24 Dec 2026: BH forecast to book 2027 robot
      revenue from Samsung Electronics and a North American humanoid maker;
      FPCB supply being pursued (sample stage). Samsung humanoids at
      CES 2027 are reported, not formally confirmed by Samsung.
      CES 2027: 6-9 Jan, Las Vegas. Kia media day 5 Jan (Atlas logistics,
      new robot); LG World Premiere 5 Jan (bipedal CLOiD); LG Innotek
      40-plus physical AI products; Samsung 'The First Look 2027' 4 Jan.

  Panel 4 - 24 December investor flows, KRX main board, 15:35 provisional
      table via Yonhap (in won 100m, converted to bn won):
      institutions +15,442.2 (= +1,544.2bn); foreigners -3,930.0
      (= -393.0bn); retail -11,823.8 (= -1,182.4bn); other corporations
      +449.0 (= +44.9bn). Institutions: financial investment +6,003.4,
      private funds +5,568.2, investment trust +2,717.1, pension funds
      and others +1,189.2, other financial +47.1, bank -16.4,
      insurance -66.4. KOSDAQ: institutions -506.8 (= -50.7bn),
      foreigners +338.4 (= +33.8bn), retail +587.5 (= +58.8bn),
      other corporations -423.4 (= -42.3bn). KOSPI 200 futures:
      foreigners -2,470 (= -247.0bn).
"""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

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
AMBER = "#a5670a"
CARD = "#fbfaf6"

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
PLUS = "+"


def bare(ax) -> None:
    ax.set_facecolor("none")
    for side in ("top", "right", "left", "bottom"):
        ax.spines[side].set_visible(False)


def panel_title(ax, number: str, title: str, note: str = "") -> None:
    ax.text(0.0, 1.17, number, transform=ax.transAxes, fontsize=11,
            color=ACCENT, fontweight="bold", va="bottom")
    ax.text(0.045, 1.17, title, transform=ax.transAxes, fontsize=12.0,
            color=INK, fontweight="bold", va="bottom")
    if note:
        ax.text(0.0, 1.06, note, transform=ax.transAxes, fontsize=8.3,
                color=MUTED, va="bottom")


def signed(value: float) -> str:
    return (PLUS if value >= 0 else MINUS) + f"{abs(value):.2f}%"


def panel_close(ax) -> None:
    rows = [
        ("BH", 22.76, "Daishin note: 2027 robot sales", ACCENT),
        ("Hyundai AutoEver", 9.17, "robot-factory integration", ACCENT),
        ("LG Innotek", 7.42, "CES: robot vision, hands, sensors", ACCENT),
        ("LG CNS", 7.05, "Gartner physical AI services", ACCENT),
        ("LG Electronics", 5.52, "CES: bipedal CLOiD humanoid", ACCENT),
        ("Samsung SDS", 5.52, "IT services, AI factories", ACCENT),
        ("Hyundai Mobis", 3.60, "Atlas actuators, gripper", ACCENT),
        ("Hyundai Motor", 3.16, "Motional robotaxi, Atlas", ACCENT),
        ("Rainbow Robotics", 2.10, "KOSDAQ No. 2 by market value", ACCENT),
        ("Samsung Electronics", 1.60, "memory; humanoid expected", INK_SOFT),
        ("Kia", 1.46, "CES media day 5 Jan", ACCENT),
    ]
    bench = [
        ("KOSPI", 0.44),
        ("KOSDAQ", -0.45),
    ]
    n = len(rows) + len(bench)
    for i, (name, value, note, colour) in enumerate(rows):
        y = n - 1 - i
        ax.barh(y, value, height=0.62, color=colour, alpha=0.90,
                edgecolor=PAPER, linewidth=0.7, zorder=3)
        ax.text(value + 0.55, y, signed(value), va="center", ha="left",
                fontsize=7.8, color=colour, fontweight="bold")
        ax.text(-0.9, y, name, va="center", ha="right", fontsize=8.0,
                color=INK if colour == ACCENT else INK_SOFT, fontweight="bold")
        ax.text(30.5, y, note, va="center", ha="left", fontsize=6.7, color=MUTED)
    for j, (name, value) in enumerate(bench):
        y = len(bench) - 1 - j
        ax.barh(y, value, height=0.62, color=GREY, alpha=0.55,
                edgecolor=PAPER, linewidth=0.7, zorder=3)
        ax.text(0.7 if value < 0 else value + 0.55, y, signed(value),
                va="center", ha="left", fontsize=7.6, color=INK_SOFT,
                fontweight="bold")
        ax.text(-0.9, y, name, va="center", ha="right", fontsize=8.0,
                color=INK_SOFT)
    ax.axvline(0, color=INK_SOFT, lw=0.9, zorder=4)
    ax.axhline(1.5, color=LINE, lw=0.9, zorder=1)
    ax.set_xlim(-9.5, 52.0)
    ax.set_ylim(-0.8, n - 0.2)
    ax.set_yticks([])
    ax.set_xticks([0, 5, 10, 15, 20, 25])
    ax.set_xticklabels(["0", "5", "10", "15", "20", "25%"], fontsize=8.0)
    ax.grid(axis="x", color=LINE, lw=0.6, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)
    ax.text(0.0, -0.095,
            "Close-to-close % moves, 24 Dec 2026, 15:30 KST. Red: Physical AI, robotics, auto and\n"
            "related names. Indices in grey. BH closed at " + WON + "19,900; the 22.76% move came on an analyst\n"
            "note, not on a disclosed order.",
            transform=ax.transAxes, fontsize=6.9, color=INK_SOFT, va="top", ha="left",
            linespacing=1.45)
    panel_title(ax, "1", "24 December close: Physical AI, robots and autos led",
                "Korea Exchange closing prices, 24 December 2026.")


def panel_mtd(ax) -> None:
    rows = [
        ("SL", 29.46, 0.76),
        ("Hyundai Mobis", 24.51, 3.60),
        ("HL Mando", 19.45, 1.65),
        ("Hyundai AutoEver", 17.89, 9.17),
        ("Hyundai Motor", 12.23, 3.16),
        ("Kia", 11.01, 1.46),
    ]
    n = len(rows)
    for i, (name, mtd, day) in enumerate(rows):
        y = n - 1 - i
        ax.barh(y + 0.19, mtd, height=0.34, color=NAVY, alpha=0.90,
                edgecolor=PAPER, linewidth=0.6, zorder=3)
        ax.text(mtd + 0.55, y + 0.19, PLUS + f"{mtd:.2f}%", va="center", ha="left",
                fontsize=7.6, color=NAVY, fontweight="bold")
        ax.barh(y - 0.19, day, height=0.34, color=ACCENT, alpha=0.88,
                edgecolor=PAPER, linewidth=0.6, zorder=3)
        ax.text(day + 0.55, y - 0.19, PLUS + f"{day:.2f}%", va="center", ha="left",
                fontsize=7.6, color=ACCENT, fontweight="bold")
        ax.text(-0.9, y, name, va="center", ha="right", fontsize=8.2,
                color=INK, fontweight="bold")
    ax.set_xlim(-13.0, 40.0)
    ax.set_ylim(-0.75, n - 0.25)
    ax.set_yticks([])
    ax.set_xticks([0, 10, 20, 30])
    ax.set_xticklabels(["0", "10", "20", "30%"], fontsize=8.0)
    ax.grid(axis="x", color=LINE, lw=0.6, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)
    ax.text(0.0, -0.105,
            "Dark: December 1-23 change (Etoday, 23 Dec 2026). Red: 24 Dec close change (KRX).\n"
            "KOSPI 24 Dec: opened 5,293.32 (" + PLUS + "1.34%), high 5,297.60 (" + PLUS + "1.42%), low 5,230.48\n"
            "(" + PLUS + "0.13%), closed 5,246.43 (" + PLUS + "0.44%). KOSDAQ closed 737.23 (" + MINUS + "0.45%).",
            transform=ax.transAxes, fontsize=6.9, color=INK_SOFT, va="top", ha="left",
            linespacing=1.45)
    panel_title(ax, "2", "December to date: the group was already running",
                "Hyundai Motor Group names and two suppliers, before and on 24 December.")


def panel_map(ax) -> None:
    rows = [
        (NAVY, "CONFIRMED - OPERATING TODAY",
         "Motional (HMG majority) and Uber: fully driverless robotaxi in Las Vegas since 2 Dec; fewer than a dozen cars.",
         "Motional and Uber release, 2 Dec 2026; Reuters, 2 Dec 2026"),
        (NAVY, "CONFIRMED - PILOT RESULT, NOT PRODUCTION",
         "Boston Dynamics Atlas at HMGMA, 16 Dec: 98% sequencing completion, 9.5% intervention; 2028 deployment target.",
         "Boston Dynamics blog and video, 16 Dec 2026; Hyundai Motor Group plan"),
        (TEAL, "COMPANY-STATED - COMPONENT SUPPLY",
         "Hyundai Mobis: Atlas actuator prototypes since Nov 2026; about 4,000 units / " + WON + "23bn in 2027; mass production target 2028.",
         "Hyundai Mobis, via Hankooki and Korea Economic Daily, Dec 2026"),
        (AMBER, "REPORTED SUPPLY - NO CONTRACT VALUE DISCLOSED",
         "BH EVS (a BH unit): Atlas wireless charging module, proof-of-concept supply; press reports, no contract value.",
         "ETNews, 26 Oct 2026; Korea Economic Daily, 27 Oct 2026; IBK note, Sep 2026"),
        (ACCENT, "ANALYST FORECAST - NOT AN ORDER",
         "Daishin forecast: BH 2027 robot revenue from Samsung and a North American humanoid; FPCB at sample stage.",
         "Daishin Securities note, 24 Dec 2026; Yonhap, 24 Dec 2026"),
        ("#4d5d6d", "EVENT CALENDAR - ANNOUNCED, PRODUCTS UNSEEN",
         "CES 2027, 6-9 Jan: Kia media day 5 Jan; LG CLOiD 5 Jan; LG Innotek 40+ products; Samsung First Look 4 Jan.",
         "Kia, LG, LG Innotek and HMG releases, Dec 2026; Yonhap, 29 Nov 2026"),
    ]
    x0, x1 = 0.0, 0.995
    top = 0.985
    height = 0.155
    gap = 0.010
    for i, (colour, tag, body, src) in enumerate(rows):
        y = top - (i + 1) * height - i * gap
        ax.add_patch(FancyBboxPatch((x0, y), x1 - x0, height,
                                    boxstyle="round,pad=0.0,rounding_size=0.010",
                                    linewidth=0.8, edgecolor=LINE,
                                    facecolor=CARD, zorder=1))
        ax.add_patch(Rectangle((x0 + 0.008, y), 0.010, height, facecolor=colour,
                               edgecolor="none", zorder=2))
        ax.text(0.030, y + height - 0.020, tag, fontsize=7.3, color=colour,
                fontweight="bold", va="top", ha="left")
        ax.text(0.030, y + height - 0.060, body, fontsize=6.4, color=INK,
                va="top", ha="left")
        ax.text(0.030, y + 0.020, src, fontsize=5.9, color=MUTED, va="center",
                ha="left")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xticks([])
    ax.set_yticks([])
    bare(ax)
    panel_title(ax, "3", "Exposure map: confirmed, disclosed, and forecast",
                "Read down the colour ladder: the further down, the less is disclosed.")


def _flows_axis(ax, rows, xneg, xpos) -> None:
    n = len(rows)
    ys = []
    labels = []
    for i, (name, value) in enumerate(rows):
        y = n - 1 - i
        ys.append(y)
        labels.append(name)
        colour = ACCENT if value >= 0 else GREY
        ax.barh(y, value, height=0.62, color=colour, alpha=0.88,
                edgecolor=PAPER, linewidth=0.6, zorder=3)
        label = (PLUS if value >= 0 else MINUS) + f"{abs(value):,.1f}"
        if value >= 0:
            ax.text(value + xpos * 0.015, y, label, va="center", ha="left",
                    fontsize=7.3, color=INK, fontweight="bold")
        else:
            ax.text(xpos * 0.035, y, label, va="center", ha="left",
                    fontsize=7.3, color=INK_SOFT, fontweight="bold")
    ax.axvline(0, color=INK_SOFT, lw=0.8, zorder=4)
    ax.set_xlim(-xneg, xpos)
    ax.set_ylim(-0.7, n - 0.3)
    ax.set_yticks(ys)
    ax.set_yticklabels(labels, fontsize=7.6, color=INK)
    ax.tick_params(axis="y", length=0, pad=5)
    ax.tick_params(axis="x", length=0)
    bare(ax)


def panel_flows(fig, spec) -> None:
    wrap = fig.add_subplot(spec)
    wrap.set_xlim(0, 1)
    wrap.set_ylim(0, 1)
    wrap.set_xticks([])
    wrap.set_yticks([])
    bare(wrap)

    sub = spec.subgridspec(2, 1, height_ratios=[1.0, 1.55], hspace=0.66)
    ax_top = fig.add_subplot(sub[0])
    ax_bot = fig.add_subplot(sub[1])

    _flows_axis(ax_top,
                [("Institutions", 1544.2), ("Foreigners", -393.0),
                 ("Retail", -1182.4), ("Other corporations", 44.9)],
                xneg=1300, xpos=2300)
    ax_top.set_xticks([-1000, -500, 0, 500, 1000, 1500])
    ax_top.set_xticklabels([MINUS + "1,000", MINUS + "500", "0",
                            "500", "1,000", "1,500"], fontsize=6.8)
    ax_top.grid(axis="x", color=LINE, lw=0.5, zorder=0)
    ax_top.set_title("By investor, KOSPI cash market (" + WON + "bn)", loc="left",
                     fontsize=7.2, color=INK_SOFT, pad=4)

    _flows_axis(ax_bot,
                [("Financial investment", 600.3), ("Private funds", 556.8),
                 ("Investment trust", 271.7), ("Pension funds etc.", 118.9),
                 ("Other financial", 4.7), ("Bank", -1.6), ("Insurance", -6.6)],
                xneg=100, xpos=1100)
    ax_bot.set_xticks([0, 500, 1000])
    ax_bot.set_xticklabels(["0", "500", "1,000"], fontsize=6.8)
    ax_bot.grid(axis="x", color=LINE, lw=0.5, zorder=0)
    ax_bot.set_title("Institutions, by type (" + WON + "bn)", loc="left",
                     fontsize=7.2, color=INK_SOFT, pad=4)
    ax_bot.text(0.0, -0.36,
                "KOSDAQ: institutions " + MINUS + WON + "50.7bn, foreigners " + PLUS + WON + "33.8bn, retail " + PLUS + WON + "58.8bn.\n"
                "KOSPI 200 futures: foreigners net sold " + WON + "247.0bn.",
                transform=ax_bot.transAxes, fontsize=6.8, color=INK_SOFT, va="top", ha="left",
                linespacing=1.42)

    panel_title(wrap, "4", "Flows: institutions bought, foreigners sold again",
                "Korea Exchange main board, 15:35 provisional table. Red: net buying. Grey: net selling.")


def main() -> Path:
    fig = plt.figure(figsize=(15.2, 12.4))
    gs = fig.add_gridspec(2, 2, left=0.068, right=0.955, top=0.790, bottom=0.212,
                          wspace=0.34, hspace=0.68, width_ratios=[1.0, 1.0])

    fig.text(0.068, 0.963,
             "Hyundai's robotaxi teaser lifts the group. BH jumps 22.8% on a forecast",
             fontsize=16.5, color=INK, fontweight="bold", va="top")
    fig.text(0.068, 0.925,
             "The KOSPI closed at 5,246.43 on 24 December, up 0.44%, after opening 1.34% higher. Institutions bought "
             + WON + "1.54tn; foreigners sold " + WON + "393bn.",
             fontsize=9.5, color=INK_SOFT, va="top")
    fig.text(0.068, 0.898,
             "Hyundai Motor rose 3.16% and Hyundai AutoEver 9.17% ahead of CES 2027. Motional's driverless robotaxi "
             "already runs in Las Vegas; Atlas and most of the supply chain are still pilots or forecasts.",
             fontsize=9.5, color=INK_SOFT, va="top")

    panel_close(fig.add_subplot(gs[0, 0]))
    panel_mtd(fig.add_subplot(gs[0, 1]))
    panel_map(fig.add_subplot(gs[1, 0]))
    panel_flows(fig, gs[1, 1])

    fig.text(0.068, 0.130,
             "Seoul, 24 Dec close: KOSPI 5,246.43 (" + PLUS + "0.44%), KOSDAQ 737.23 (" + MINUS + "0.45%), won " + WON + "1,335.4 ("
             + MINUS + "3.5). Hyundai Motor " + WON + "326,500 (" + PLUS + "3.16%), Hyundai Mobis " + WON + "460,500 (" + PLUS + "3.60%), "
             "Hyundai AutoEver " + WON + "500,000 (" + PLUS + "9.17%), BH " + WON + "19,900 (" + PLUS + "22.76%).",
             fontsize=8.0, color=INK_SOFT, va="top")
    fig.text(0.068, 0.110,
             "Also on 24 Dec: LS Eco Energy " + MINUS + "12.45% to " + WON + "45,000, Korea Zinc " + MINUS + "8.32% to " + WON + "981,000, "
             "Union Materials " + MINUS + "15.74%, JS Link " + MINUS + "12.55% as the previous day's rare-earth rally reversed. "
             "KOSPI trading value " + WON + "10.38tn.",
             fontsize=8.0, color=INK_SOFT, va="top")
    fig.text(0.068, 0.090,
             "Motional and Uber began fully driverless commercial service on 2 Dec 2026. Atlas pilot results: 16 Dec. Teaser: 23 Dec. "
             "CES 2027: 6-9 Jan, Las Vegas. Figures are the 24 Dec KRX close unless stated.",
             fontsize=8.0, color=INK_SOFT, va="top")

    fig.text(0.068, 0.050,
             "Sources: Korea Exchange via Yonhap (24 Dec 2026, 15:35 table); Etoday (23 Dec 2026); Hyundai Motor Group (23 Dec 2026); Motional and Uber (2 Dec 2026); "
             "Reuters; Boston Dynamics (16 Dec 2026); Kia; LG Electronics; LG Innotek; LG CNS;",
             fontsize=6.9, color=MUTED, va="bottom")
    fig.text(0.068, 0.034,
             "Daishin Securities (24 Dec 2026); Shinhan Investment & Securities (24 Dec 2026); ETNews; Hankyung; Hankooki; Yonhap; TechCrunch. "
             "Not investment advice. No recommendation is made about any security named.",
             fontsize=6.9, color=MUTED, va="bottom")
    fig.text(0.068, 0.012,
             "Written after the 24 December 2026 Seoul close. Analyst targets are published research, not facts about the shares.",
             fontsize=6.9, color=MUTED, va="bottom")

    out = OUT / "korea-physical-ai-hyundai-robotics-2026.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    return out


if __name__ == "__main__":
    print(main())
