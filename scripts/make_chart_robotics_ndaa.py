#!/usr/bin/env python3
"""Generate the infographic for the Korean robotics / FY2027 NDAA brief (15 December 2026).

Every figure is one cited in the article:

  - Indices, 15 December 2026 close (Korea Exchange): KOSPI 5,010.04 (-121.20,
    -2.36%), KOSDAQ 740.52 (+6.35, +0.86%) after a low of 715.98.
  - KOSPI investor flows at the close (Korea Exchange, via MarketOnOff and the
    15 December brief): foreigners -2,802.9bn won (eighth session, -10,552.8bn
    cumulative), individuals +1,690.5bn, institutions +301.5bn, other
    corporations +810.9bn (the residual, again mostly one issuer's buyback).
  - KOSDAQ investor flows: foreigners -1,482bn, institutions +1,114bn,
    individuals +412bn (Asia Economy, Seoul Shinmun, MarketOnOff, 15 December).
  - Closes on 15 December (Korea Exchange, via TodayStock, Yeouido News,
    Korea Economic Daily and StockAnalysis): Rainbow Robotics 609,000
    (+7.98%), market value 11.8tn won, second on KOSDAQ behind Alteogen's
    12.5tn; SPG 116,100 (+7.20%); Samhyun 85,900 (+4.76%); Wonik Holdings
    32,300 (+8.75%); Hyzen R&M 32,000 (+11.30%); AL Robot 23,600 (+15.69%);
    Korea PIMM 85,500 (+3.38%); Clobot 26,400 (+2.92%); Robotis 289,000
    (+1.40%); Doosan Robotics 57,500 (+0.52%); Samsung SDS 286,500 (+3.06%).
  - One-month returns by value chain, iM Securities' universe as of
    15 December (via Aju Economy): six component makers average +61.73%
    (Korea PIMM +92.64%, Samhyun +91.04%, SBB Tech +69.41%, Halla Cast
    +61.27%, SPG +38.15%, Robotis +17.86%); Rainbow and Doosan average
    +31.67%; KOSDAQ +0.4% over the same month.
  - Rainbow Robotics 20-session return +57.3% and 52-week range
    300,500-979,000 won (Yeouido News, TodayStock, 15 December); iM's
    199x 2026E price-to-sales on 11 December, when the shares closed at
    555,000 won.
  - FY2027 NDAA: compromise text H.R. 11244 published 8 December 2026,
    about 4,110 pages and $1.15tn; Section 852 bars the Department of
    Defense from procuring, leasing or otherwise obtaining ground robots
    made or assembled by covered-nation firms (China, Russia, Iran,
    North Korea) and defines the category to include humanoids, mobile
    robots, quadrupeds, AMRs, AGVs, remote surveillance vehicles and
    autonomous patrol systems; the House-passed July version covered
    humanoids only; Section 6809 orders a security determination within
    one year on the communications equipment of six Chinese robot and AI
    software firms including Unitree and DEEP Robotics; the ban applies one
    year after enactment, so December 2027 if signed this month (H.R. 11244;
    DS Investment & Securities, 10 December; The Robot Daily and 9DOF,
    8-12 December; Procurement Economy News, 12 December).
  - The bill's path: the House rejected the rule for H.R. 11244 on
    10 December, 197-224; the Rules Committee cleared a new rule on
    14 December, 8-3; a floor rule vote was due on 15 December (US time);
    the Senate released its own text on 8 December and its armed services
    committee has not taken it up (Defense Daily, 10 December; Newsis and
    Hanmi Ilbo, 15 December; AAMC, 11 December).
  - China's export-licence regime: Ministry of Commerce and Customs
    announcement No. 63 of 30 November, effective 29 December 2026, covering
    high-performance legged robots, integrated joint modules, robot
    operating systems and precision manipulation technology.
  - Rainbow Robotics' FCC conditional-approval application, filed in October
    and not yet cleared, and the FCC rule of 28 July 2026 requiring robots
    sold in the United States to carry at least 65% US-made parts, rising to
    75% from 1 January 2029 (Stockplus, 15 December; DS Investment, 10 December).

Run:  python3 scripts/make_chart_robotics_ndaa.py
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT = Path(__file__).resolve().parent.parent / "assets" / "images"
OUT.mkdir(parents=True, exist_ok=True)

INK = "#101c28"
INK_SOFT = "#33414f"
MUTED = "#66727e"
PAPER = "#f7f5f0"
CARD = "#fffdf8"
LINE = "#e2dcd1"
NAVY = "#0f1d2e"
GREY = "#9aa7b5"
ACCENT = "#b3122f"
GOLD = "#a8853a"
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


def pct(value: float, digits: int = 2) -> str:
    sign = "+" if value > 0 else MINUS
    return f"{sign}{abs(value):.{digits}f}%"


def make_chart() -> Path:
    fig = plt.figure(figsize=(13.6, 10.8), dpi=200)

    hax = fig.add_axes([0, 0, 1, 1])
    hax.set_xlim(0, 1)
    hax.set_ylim(0, 1)
    hax.axis("off")

    # --------------------------------------------------------------- header
    hax.text(
        0.026,
        0.980,
        "Two markets, one session: the KOSPI broke 5,000, the robots went up 8%",
        fontsize=18.4,
        fontweight="bold",
        color=INK,
        va="top",
    )
    hax.text(
        0.026,
        0.935,
        "On 15 December foreigners sold \u20a92.80tn of KOSPI shares and the index fell 2.36%. In KOSDAQ they sold\n"
        "\u20a91.48tn, institutions bought \u20a91.11tn, and eight robot names averaged +7.94%\u00a0\u2014\u00a0on a US defence bill\n"
        "whose text was published a week earlier and which had not passed either chamber.",
        fontsize=11.0,
        color=MUTED,
        va="top",
        linespacing=1.60,
    )
    hax.text(0.974, 0.980, "As of 15 December 2026", fontsize=10.2, color=MUTED, ha="right", va="top")
    hax.plot([0.026, 0.974], [0.868, 0.868], color=LINE, linewidth=1)

    # --------------------------------------------------- panel A: two markets
    hax.text(0.030, 0.842, "The two indices, 15 December", fontsize=13.6, fontweight="bold")
    hax.text(
        0.030,
        0.816,
        "KOSPI fell through 5,000 to 4,899.99 at 13:30 and closed at 5,010.04.\n"
        "KOSDAQ fell to 715.98 and closed at 740.52, its high of the day.",
        fontsize=8.6,
        color=MUTED,
        va="top",
        linespacing=1.5,
    )

    ax = fig.add_axes([0.045, 0.660, 0.190, 0.118])
    ax.set_facecolor("none")
    for side in ("top", "right", "left", "bottom"):
        ax.spines[side].set_visible(False)
    ax.set_xlim(-0.6, 1.6)
    ax.set_ylim(-3.0, 1.6)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.axhline(0, color=GREY, linewidth=1.0, zorder=2)
    for i, (label, value, color) in enumerate((("KOSPI", -2.36, ACCENT), ("KOSDAQ", 0.86, TEAL))):
        ax.bar(i, value, width=0.52, color=color, zorder=3)
        if value > 0:
            ax.text(i, value + 0.12, pct(value), ha="center", va="bottom", fontsize=11.0,
                    fontweight="bold", color=color, zorder=4)
        else:
            ax.text(i, value / 2, pct(value), ha="center", va="center", fontsize=8.6,
                    fontweight="bold", color=CARD, zorder=4)
    ax.text(0, -2.72, "5,010.04", ha="center", va="center", fontsize=9.2, color=INK_SOFT)
    ax.text(1, -2.72, "740.52", ha="center", va="center", fontsize=9.2, color=INK_SOFT)
    hax.text(0.0675, 0.648, "KOSPI", fontsize=9.0, color=INK_SOFT, ha="center", va="top")
    hax.text(0.2115, 0.648, "KOSDAQ", fontsize=9.0, color=INK_SOFT, ha="center", va="top")

    # flows table
    hax.text(0.030, 0.598, "Net buying by investor type, \u20a9tn", fontsize=9.0, color=INK_SOFT)
    rows = [
        ("KOSPI", -2.80, 0.30, 1.69),
        ("KOSDAQ", -0.148, 0.111, 0.041),
    ]
    cols = [("Foreigners", 0.250), ("Institutions", 0.330), ("Individuals", 0.412)]
    for label, x in cols:
        hax.text(x, 0.575, label, fontsize=7.6, color=MUTED, ha="center")
    for r, (market, foreign, inst, indiv) in enumerate(rows):
        y = 0.543 - r * 0.033
        hax.text(0.034, y, market, fontsize=8.4, color=INK_SOFT, va="center")
        for value, (_, x) in zip((foreign, inst, indiv), cols):
            color = ACCENT if value < 0 else TEAL
            hax.text(x, y, f"{value:+.3f}".replace("-", MINUS), fontsize=9.2,
                     fontweight="bold", color=color, ha="center", va="center")
    hax.text(
        0.030,
        0.470,
        "KOSPI: the eighth straight session of foreign selling, \u20a910.55tn in all.\n"
        "KOSDAQ: institutions were the day\u2019s buyer, and the robots are KOSDAQ.",
        fontsize=8.2,
        color=MUTED,
        va="top",
        linespacing=1.5,
    )

    # ------------------------------------ panel B: the day's tape, by stock
    hax.text(0.520, 0.842, "The same day, by company", fontsize=13.6, fontweight="bold")
    hax.text(
        0.520,
        0.816,
        "Change from the 14 December close. Navy: parts. Teal: complete robots. Gold: software.\n"
        "The dashed lines mark the KOSPI (-2.36%) and the KOSDAQ (+0.86%).",
        fontsize=8.4,
        color=MUTED,
        va="top",
        linespacing=1.5,
    )

    names = [
        ("AL Robot", 15.69, NAVY, "AMR / AGV"),
        ("Hyzen R&M", 11.30, NAVY, "geared motors"),
        ("Wonik Holdings", 8.75, NAVY, "automation group"),
        ("Rainbow Robotics", 7.98, TEAL, "humanoid, quadruped"),
        ("SPG", 7.20, NAVY, "reducers, motors"),
        ("Samhyun", 4.76, NAVY, "actuators"),
        ("Korea PIMM", 3.38, NAVY, "MIM micro-parts"),
        ("Samsung SDS", 3.06, GOLD, "robot data platform"),
        ("Clobot", 2.92, GOLD, "robot software"),
        ("Robotis", 1.40, NAVY, "actuator modules"),
        ("Doosan Robotics", 0.52, TEAL, "collaborative robots"),
    ]
    axb = fig.add_axes([0.548, 0.396, 0.426, 0.372])
    axb.set_facecolor("none")
    for side in ("top", "right", "left", "bottom"):
        axb.spines[side].set_visible(False)
    axb.set_xlim(-1.6, 18.4)
    axb.set_ylim(-0.7, len(names) - 0.3)
    axb.invert_yaxis()
    axb.set_yticks(range(len(names)))
    axb.set_yticklabels([n[0] for n in names], fontsize=8.6)
    axb.tick_params(axis="y", length=0, pad=4)
    axb.set_xticks([-2, 0, 5, 10, 15])
    axb.set_xticklabels(["", "0", "+5", "+10", "+15"], fontsize=7.6)
    axb.tick_params(axis="x", length=2)
    axb.grid(axis="x", color=LINE, linewidth=0.8, zorder=0)
    for i, (name, value, color, note) in enumerate(names):
        axb.barh(i, value, height=0.56, color=color, zorder=3)
        axb.text(value + 0.35, i, pct(value), va="center", ha="left", fontsize=8.4,
                 fontweight="bold", color=color, zorder=4)
    axb.axvline(-2.36, color=ACCENT, linewidth=1.1, linestyle=(0, (4, 2)), zorder=2)
    axb.axvline(0.86, color=TEAL, linewidth=1.1, linestyle=(0, (4, 2)), zorder=2)

    # ------------------------------------ panel C: one month, by value chain
    hax.text(0.030, 0.352, "One month: the parts beat the platforms", fontsize=13.6, fontweight="bold")
    hax.text(
        0.030,
        0.326,
        "iM Securities\u2019 universe, calendar month to 15 December. The KOSDAQ itself rose 0.4%.",
        fontsize=8.6,
        color=MUTED,
        va="top",
    )

    parts = [
        ("Korea PIMM", 92.64),
        ("Samhyun", 91.04),
        ("SBB Tech", 69.41),
        ("Halla Cast", 61.27),
        ("SPG", 38.15),
        ("Robotis", 17.86),
    ]
    axc = fig.add_axes([0.052, 0.140, 0.360, 0.155])
    axc.set_facecolor("none")
    for side in ("top", "right", "left", "bottom"):
        axc.spines[side].set_visible(False)
    axc.set_xlim(-0.6, len(parts) - 0.4)
    axc.set_ylim(0, 108)
    axc.set_yticks([])
    axc.set_xticks(range(len(parts)))
    axc.set_xticklabels([n for n, _ in parts], fontsize=7.2)
    axc.tick_params(axis="x", length=0, pad=3)
    for i, (name, value) in enumerate(parts):
        axc.bar(i, value, width=0.58, color=NAVY, zorder=3)
        axc.text(i, value + 3, pct(value, 1), ha="center", va="bottom", fontsize=8.6,
                 fontweight="bold", color=NAVY, zorder=4)

    axd = fig.add_axes([0.446, 0.140, 0.090, 0.155])
    axd.set_facecolor("none")
    for side in ("top", "right", "left", "bottom"):
        axd.spines[side].set_visible(False)
    axd.set_xlim(-0.6, 0.6)
    axd.set_ylim(0, 108)
    axd.set_xticks([0])
    axd.set_xticklabels(["Rainbow + Doosan"], fontsize=7.2)
    axd.tick_params(axis="x", length=0, pad=3)
    axd.set_yticks([])
    axd.bar(0, 31.67, width=0.62, color=TEAL, zorder=3)
    axd.text(0, 31.67 + 3, pct(31.67, 1), ha="center", va="bottom", fontsize=8.6,
             fontweight="bold", color=TEAL, zorder=4)
    axd.axhline(0.4, color=GREY, linewidth=1.0, zorder=2)

    hax.text(0.030, 0.086,
             "Six component makers: average +61.73%. Rainbow Robotics and Doosan Robotics: +31.67%.",
             fontsize=8.6, color=INK_SOFT, va="top")
    hax.text(0.030, 0.064,
             "Rainbow is up 57.3% in 20 sessions and is valued at 199x iM\u2019s 2026 sales estimate, on a 2026 loss.",
             fontsize=8.6, color=MUTED, va="top")

    # --------------------------------- right bottom: the bill's calendar
    hax.text(0.600, 0.352, "What the bill does, and when", fontsize=13.6, fontweight="bold")
    hax.text(
        0.600,
        0.326,
        "H.R. 11244, the FY2027 defence authorisation compromise text. It is not law.",
        fontsize=8.6,
        color=MUTED,
        va="top",
    )

    events = [
        ("8 Dec 2026", "Text published, 4,110 pages, $1.15tn.", "DoD ban widened from humanoids to quadrupeds, AMRs, AGVs, remote vehicles, patrol systems.", NAVY),
        ("10 Dec 2026", "House rejects the rule, 197\u2013224.", "Fourteen Republicans join 210 Democrats. The bill stalls a week after it is written.", ACCENT),
        ("14 Dec 2026", "Rules Committee clears a new rule, 8\u20133.", "One hour of floor debate; the text would then be attached to the Senate bill.", NAVY),
        ("15\u201316 Dec", "The floor rule, then the bill.", "The Senate has not taken up its own text. Enactment this year is not assured.", GOLD),
        ("Dec 2027", "The procurement ban would begin.", "One year after enactment. No Pentagon order exists, and no Korean contract is attached.", TEAL),
        ("29 Dec 2026", "China\u2019s export licences begin.", "Legged robots, joint modules, robot operating systems and manipulation tech.", GREY),
    ]
    for i, (date, head, body, color) in enumerate(events):
        y = 0.298 - i * 0.0425
        hax.add_patch(FancyBboxPatch((0.600, y - 0.0310), 0.374, 0.0330,
                                     boxstyle="round,pad=0.0010,rounding_size=0.0030",
                                     linewidth=0.8, edgecolor=LINE, facecolor="#ffffff"))
        hax.add_patch(plt.Rectangle((0.600, y - 0.0310), 0.0050, 0.0330, color=color, linewidth=0))
        hax.text(0.612, y - 0.0035, date, fontsize=7.6, color=MUTED, va="center")
        hax.text(0.672, y - 0.0035, head, fontsize=8.1, color=INK, va="center", fontweight="bold")
        hax.text(0.612, y - 0.0225, body, fontsize=7.0, color=INK_SOFT, va="center")

    # ------------------------------------------------------------- footer
    hax.plot([0.026, 0.974], [0.044, 0.044], color=LINE, linewidth=1)
    hax.text(
        0.026,
        0.032,
        "Sources: Korea Exchange closes and investor-type data, 15 December 2026, via MarketOnOff, Asia Economy, Seoul Shinmun and TodayStock. iM Securities\u2019 one-month returns and valuation table,\n"
        "11\u201315 December, via Aju Economy. H.R. 11244 as published on 8 December, with Defense Daily, Newsis, Hanmi Ilbo and DS Investment & Securities. China\u2019s customs announcement\n"
        "No. 63 of 30 November. Prices are the Korea Exchange close, not the Next Trade after-market price that some Korean data sites quote.",
        fontsize=6.4,
        color=MUTED,
        va="top",
        linespacing=1.55,
    )

    out = OUT / "korea-robotics-ndaa-2026.png"
    fig.savefig(out, facecolor=PAPER)
    plt.close(fig)
    return out


if __name__ == "__main__":
    path = make_chart()
    print(f"wrote {path}")
