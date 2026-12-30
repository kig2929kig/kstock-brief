#!/usr/bin/env python3
"""Generate the infographic for the 22 December 2026 K-Stock Brief (Post #23).

Topic: Samsung Epis Holdings (+14.16%) and the US biosimilar bill H.R. 2290.
Every figure below is one cited in the article.

  - Korea Exchange closes, 22 December 2026 (15:30 KST):
      KOSPI 5,173.41 (-116.93, -2.21%), KOSDAQ 744.27 (-14.92, -1.97%),
      KOSPI 200 792.02 (-21.93, -2.69%); won 1,339.3 per dollar (+6.9).
      Samsung Epis Holdings (0126Z0): prior close 353,000; open 361,500;
      high 404,500; low 353,500; close 403,000 (+50,000, +14.16%); volume
      235,811 shares; turnover 91.956bn won (about 5.3x its 20-day average);
      market value 10.028tn won (100,279 x 100m won); 52-week range
      297,500-773,000 (intraday high 2 January 2026; intraday low November
      2026). Foreigners +17.35bn won (2nd-largest foreign net buy on the
      KOSPI, after Celltrion 32.0bn), institutions +12.2bn won, individuals
      -27.85bn won; short selling 3.2% of volume (KRX basis, provisional).
      Peers: Samsung Biologics 1,405,000 (+2.93%); Celltrion 213,500
      (+2.89%); Daewoong Pharmaceutical 99,800 (+2.89%); SK Biopharm 37,500
      (+1.90%); Celltrion Pharm 40,900 (+1.11%); Yuhan 75,700 (+0.66%);
      Alteogen -0.99%; Samchundang Pharm 190,400 (-5.98%); Samsung
      Electronics 178,900 (-3.61%); SK hynix 1,182,000 (-5.21%).
      Sectors: pharmaceuticals +2.43%; electrical and electronic equipment
      -4.06%. Foreigners net sold 1,135.9bn won on the KRX main board
      (13th consecutive session).
  - H.R. 2290, Health Care Extenders and Improvement Act: House passed
    358-6 on 14 December 2026 (Roll Call 356, H. Res. 1697); Senate agreed
    to the House amendments by voice vote at 3:16 a.m. on 20 December 2026.
    Division A, Title VI, Secs. 601-603 sit at Congressional Record pages
    H7092-H7094. Sec. 601: a licensed biosimilar is deemed interchangeable;
    transition date 60 days after enactment for products already licensed;
    unexpired first-interchangeable exclusivity preserved. Sec. 602:
    pharmacokinetics and immunogenicity assessment is the base; FDA may
    require an additional clinical study (efficacy or PD) only if necessary
    and with written notice. Sec. 603: citizen petition within 60 days of
    the facts becoming known; FDA may deny delay-motivated or facially
    invalid petitions; 150-day deadline removed. Signed into law by
    President Trump on 29 December 2026; Public Law number pending
    (Congress.gov still shows 12/22/2026 Presented to President as of
    30 December 2026 KST). Sec. 601 transition date 29 December 2026 +
    60 days = Saturday 27 February 2027.
  - FDA analysis reported with the October 2025 draft guidance: comparative
    efficacy studies take 1-3 years and cost an average of $24 million.
  - CBO cost estimate of 15 December 2026 (publication 63031), as reported
    by Electronic Times: $644 million less direct federal spending over
    2027-2036, of which $502 million from automatic interchangeability.
  - KoreaBIO, "Measures to Promote Biosimilar Use" (October 2026), Q3 2025
    average biosimilar penetration: New Zealand 83.6% (4 of 13 molecules),
    United Kingdom 80.1%, Italy 74.1%, Japan 58.2%, Canada 57.9%, Norway
    57.2%, Germany 57.0%, Switzerland 55.5%, France 54.7%, Australia 52.2%,
    United States 44.9%, South Korea 33.1% (12-molecule average, tocilizumab
    excluded; all 13 launched). Four quarters after launch, Korea averaged
    11.4% (10th of 12).
  - Samsung Bioepis (100% subsidiary of Samsung Epis Holdings), Q3 2026
    (DART provisional, 28 October 2026): revenue 442.211bn won (+0.3% YoY,
    +12.8% QoQ), operating profit 132.645bn won (+2.8% YoY, +53.2% QoQ);
    Q2 2026 revenue 392.154bn and OP 86.564bn; Q3 2025 revenue 440.954bn
    and OP 128.997bn. Excluding milestone income, Q3 2026 revenue 416.5bn
    (+4.1% YoY) and OP 106.9bn (+21.3% YoY). 9M 2026: revenue 1,289.3bn,
    OP 363.3bn (96.6% of FY2025 OP of 375.9bn). Listing parent's Q3
    consolidated OP: 105.1bn won (PPA amortisation).

Run:  python3 scripts/make_chart_samsung_epis.py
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
TEAL = "#1f5f6b"
GOLD = "#a8853a"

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
TIMES = "\u00d7"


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


def pct(value: float) -> str:
    if value > 0:
        return f"+{value:.2f}%"
    if value < 0:
        return f"{MINUS}{abs(value):.2f}%"
    return "0.00%"


# ---------------------------------------------------------------- panel 1
def panel_movers(ax) -> None:
    rows = [
        ("Samsung Epis Holdings", 14.16, TEAL),
        ("Samsung Biologics", 2.93, TEAL),
        ("Celltrion", 2.89, TEAL),
        ("Daewoong Pharmaceutical", 2.89, TEAL),
        ("KOSPI pharma sector", 2.43, GOLD),
        ("SK Biopharm", 1.90, TEAL),
        ("Celltrion Pharm", 1.11, TEAL),
        ("Yuhan", 0.66, TEAL),
        ("Alteogen", -0.99, ACCENT),
        ("KOSDAQ", -1.97, NAVY),
        ("KOSPI", -2.21, NAVY),
        ("Samsung Electronics", -3.61, ACCENT),
        ("SK hynix", -5.21, ACCENT),
        ("Samchundang Pharm", -5.98, ACCENT),
    ]
    y = len(rows) - 1
    for name, value, colour in rows:
        ax.barh(y, value, height=0.62, color=colour, edgecolor=PAPER,
                linewidth=0.8, zorder=3)
        if value >= 0:
            ax.text(value + 0.25, y, pct(value), va="center", ha="left",
                    fontsize=8.3, color=colour, fontweight="bold")
            ax.text(-0.25, y, name, va="center", ha="right", fontsize=8.4,
                    color=INK)
        else:
            ax.text(value - 0.25, y, pct(value), va="center", ha="right",
                    fontsize=8.3, color=colour, fontweight="bold")
            ax.text(0.25, y, name, va="center", ha="left", fontsize=8.4,
                    color=INK)
        y -= 1
    ax.axvline(0, color=INK_SOFT, lw=0.9, zorder=2)
    ax.set_xlim(-16.4, 19.6)
    ax.set_ylim(-3.7, len(rows) - 0.1)
    ax.set_yticks([])
    ax.set_xticks([-10, -5, 0, 5, 10, 15])
    ax.set_xticklabels([MINUS + "10", MINUS + "5", "0", "+5", "+10", "+15"],
                       fontsize=8.2)
    ax.grid(axis="x", color=LINE, lw=0.6, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)
    ax.text(-16.3, -1.35,
            f"Turnover {WON}92.0bn ({TIMES}5.3 its 20-day average). Foreigners +{WON}17.35bn "
            f"(2nd-largest KOSPI foreign net buy);\ninstitutions +{WON}12.2bn; individuals {MINUS}{WON}27.8bn.",
            fontsize=7.5, color=INK_SOFT, va="top", ha="left", linespacing=1.45,
            bbox=dict(facecolor=PAPER, edgecolor="none", pad=1.5))
    panel_title(ax, "1", "Seoul sold chips and bought biosimilars",
                "Close-to-close, 22 December 2026, Korea Exchange. Gold bar: KOSPI pharmaceuticals sector.")


# ---------------------------------------------------------------- panel 2
def panel_bill(ax) -> None:
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    cards = [
        (0.995, "601", "Interchangeable on licensure",
         "A licensed biosimilar is deemed interchangeable with its reference product;\n"
         "prior licences gain it 60 days after enactment; existing first-interchangeable\n"
         "exclusivity is preserved."),
        (0.785, "602", "Efficacy trials no longer the default",
         "Pharmacokinetics and immunogenicity assessment is the base; FDA may require\n"
         "efficacy or PD studies only if necessary and with written notice (minutes,\n"
         "or 60 days after filing)."),
        (0.575, "603", "Citizen petitions curbed",
         "Petition within 60 days of learning the facts; FDA may deny delay-motivated\n"
         "or baseless petitions; the 150-day deadline is removed; a timely petition\n"
         "must precede a court challenge."),
    ]
    h = 0.185
    for y_top, sec, head, body in cards:
        ax.add_patch(FancyBboxPatch((0.0, y_top - h), 1.0, h,
                                    boxstyle="round,pad=0.003,rounding_size=0.012",
                                    facecolor=CARD, edgecolor=LINE, lw=0.9,
                                    transform=ax.transAxes, zorder=1))
        ax.add_patch(FancyBboxPatch((0.0, y_top - h), 0.072, h,
                                    boxstyle="round,pad=0.003,rounding_size=0.012",
                                    facecolor=NAVY, edgecolor="none",
                                    transform=ax.transAxes, zorder=2))
        ax.text(0.036, y_top - h / 2, "SEC.\n" + sec, transform=ax.transAxes,
                fontsize=8.2, color=PAPER, fontweight="bold", ha="center",
                va="center", linespacing=1.35, zorder=3)
        ax.text(0.10, y_top - 0.043, head, transform=ax.transAxes,
                fontsize=9.5, color=INK, fontweight="bold", va="center", zorder=3)
        ax.text(0.10, y_top - 0.128, body, transform=ax.transAxes,
                fontsize=7.7, color=INK_SOFT, va="center", linespacing=1.42,
                zorder=3)

    # stat band (two cards)
    ax.add_patch(FancyBboxPatch((0.0, 0.0), 0.475, 0.325,
                                boxstyle="round,pad=0.003,rounding_size=0.012",
                                facecolor=CARD, edgecolor=LINE, lw=0.9,
                                transform=ax.transAxes, zorder=1))
    ax.text(0.03, 0.235, f"$24M,  1{MINUS}3 years", transform=ax.transAxes,
            fontsize=13.5, color=TEAL, fontweight="bold", va="center")
    ax.text(0.03, 0.100,
            "FDA (October 2025): average cost and duration\nof one comparative efficacy trial for a biosimilar.",
            transform=ax.transAxes, fontsize=7.6, color=INK_SOFT, va="center",
            linespacing=1.45)

    ax.add_patch(FancyBboxPatch((0.525, 0.0), 0.475, 0.325,
                                boxstyle="round,pad=0.003,rounding_size=0.012",
                                facecolor=CARD, edgecolor=LINE, lw=0.9,
                                transform=ax.transAxes, zorder=1))
    ax.text(0.555, 0.250, "$644M", transform=ax.transAxes,
            fontsize=13.5, color=ACCENT, fontweight="bold", va="center")
    ax.text(0.678, 0.250,
            "CBO: 2027" + MINUS + "2036 direct federal\nspending cut, House-passed bill",
            transform=ax.transAxes, fontsize=6.8, color=INK_SOFT, va="center",
            linespacing=1.35)
    bx, by, bw, bh = 0.555, 0.095, 0.415, 0.048
    w1 = bw * 502 / 644
    ax.add_patch(FancyBboxPatch((bx, by), w1, bh,
                                boxstyle="round,pad=0,rounding_size=0.005",
                                facecolor=ACCENT, edgecolor=PAPER, lw=0.6,
                                transform=ax.transAxes, zorder=2))
    ax.add_patch(FancyBboxPatch((bx + w1, by), bw - w1, bh,
                                boxstyle="round,pad=0,rounding_size=0.005",
                                facecolor=GREY, edgecolor=PAPER, lw=0.6,
                                transform=ax.transAxes, zorder=2))
    ax.text(bx + w1 / 2, by + bh / 2, "$502M", transform=ax.transAxes,
            fontsize=7.0, color=PAPER, fontweight="bold", ha="center", va="center",
            zorder=3)
    ax.text(0.555, 0.030,
            "red: $502M interchangeability; grey: $142M other",
            transform=ax.transAxes, fontsize=6.6, color=MUTED, va="center")

    panel_title(ax, "2", "Three pillars of H.R. 2290, Title VI",
                "Secs. 601" + MINUS + "603, Health Care Extenders and Improvement Act, signed into law 29 December 2026.")


# ---------------------------------------------------------------- panel 3
def panel_penetration(ax) -> None:
    rows = [
        ("New Zealand", 83.6, " (4 of 13 molecules)"),
        ("United Kingdom", 80.1, ""),
        ("Italy", 74.1, ""),
        ("Japan", 58.2, ""),
        ("Canada", 57.9, ""),
        ("Norway", 57.2, ""),
        ("Germany", 57.0, ""),
        ("Switzerland", 55.5, ""),
        ("France", 54.7, ""),
        ("Australia", 52.2, ""),
        ("United States", 44.9, ""),
        ("South Korea", 33.1, "  (12-molecule avg)"),
    ]
    y = len(rows) - 1
    for name, value, suffix in rows:
        colour = ACCENT if name == "South Korea" else TEAL
        ax.barh(y, value, height=0.66, color=colour, edgecolor=PAPER,
                linewidth=0.8, zorder=3)
        ax.text(1.3, y, name, va="center", ha="left", fontsize=8.4,
                color=PAPER, fontweight="bold" if name == "South Korea" else "normal",
                zorder=4)
        ax.text(value + 1.2, y, f"{value:.1f}%{suffix}", va="center", ha="left",
                fontsize=8.3, color=colour, fontweight="bold")
        y -= 1
    ax.set_xlim(0, 120)
    ax.set_ylim(-2.9, len(rows) - 0.3)
    ax.set_yticks([])
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.set_xticklabels(["0", "25", "50", "75", "100%"], fontsize=8.2)
    ax.grid(axis="x", color=LINE, lw=0.6, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)
    ax.text(0.0, -0.72,
            "Korea launched all 13 molecules studied - the most of the 12 countries - and ranks last in use.\n"
            "Four quarters after launch its average was 11.4% (10th of 12); no molecule crossed 50% within four quarters.",
            fontsize=7.5, color=INK_SOFT, va="top", ha="left", linespacing=1.45,
            bbox=dict(facecolor=PAPER, edgecolor="none", pad=1.5))
    panel_title(ax, "3", "Korea launches the most biosimilars and uses the fewest",
                "Share of volume by country, Q3 2025. KoreaBIO report, October 2026 (13 molecules).")


# ---------------------------------------------------------------- panel 4
def panel_bioepis(ax, ax_range) -> None:
    quarters = ["Q3 2025", "Q2 2026", "Q3 2026"]
    revenue = [441.0, 392.2, 442.2]
    op = [129.0, 86.6, 132.6]
    xs = [0, 1, 2]
    w = 0.34
    for i, x in enumerate(xs):
        ax.bar(x - w / 2, revenue[i], width=w, color=NAVY, edgecolor=PAPER,
               linewidth=0.8, zorder=3)
        ax.bar(x + w / 2, op[i], width=w, color=TEAL, edgecolor=PAPER,
               linewidth=0.8, zorder=3)
        ax.text(x - w / 2, revenue[i] + 9, f"{revenue[i]:,.1f}", ha="center",
                va="bottom", fontsize=8.2, color=NAVY, fontweight="bold")
        ax.text(x + w / 2, op[i] + 9, f"{op[i]:,.1f}", ha="center",
                va="bottom", fontsize=8.2, color=TEAL, fontweight="bold")
    ax.set_xticks(xs)
    ax.set_xticklabels(quarters, fontsize=8.5)
    ax.set_xlim(-0.55, 2.55)
    ax.set_ylim(0, 870)
    ax.set_yticks([0, 200, 400])
    ax.set_yticklabels(["0", "200", "400"], fontsize=8.2)
    ax.grid(axis="y", color=LINE, lw=0.6, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)
    # legend
    ax.add_patch(plt.Rectangle((0.0, 0.935), 0.030, 0.042, transform=ax.transAxes,
                               facecolor=NAVY, edgecolor="none", zorder=4))
    ax.text(0.038, 0.956, "Revenue", transform=ax.transAxes, fontsize=8.0,
            color=INK, va="center")
    ax.add_patch(plt.Rectangle((0.20, 0.935), 0.030, 0.042, transform=ax.transAxes,
                               facecolor=TEAL, edgecolor="none", zorder=4))
    ax.text(0.238, 0.956, "Operating profit (billions of won)", transform=ax.transAxes,
            fontsize=8.0, color=INK, va="center")
    ax.text(-0.50, 745,
            "Excl. milestones: Q3 2026 revenue " + WON + "416.5bn (+4.1% YoY), OP " + WON + "106.9bn (+21.3% YoY).\n"
            "9M 2026 OP " + WON + "363.3bn = 96.6% of FY2025's " + WON + "375.9bn; listed parent's Q3 consolidated\n"
            "OP " + WON + "105.1bn (acquisition-accounting amortisation). Drivers: Epysqli (SB12), Pyzchiva (SB17).",
            fontsize=7.2, color=INK_SOFT, va="top", ha="left", linespacing=1.45)

    # 52-week range strip
    lo, hi, prev, close = 297500, 773000, 353000, 403000
    ax_range.hlines(0.1, lo, hi, color=GREY, lw=2.2, zorder=2)
    ax_range.plot([lo, hi], [0.1, 0.1], "|", ms=10, color=INK_SOFT, zorder=3)
    ax_range.plot([prev], [0.1], "o", ms=5, color=GREY, zorder=4)
    ax_range.plot([close], [0.1], "o", ms=7, color=ACCENT, zorder=5,
                  markeredgecolor=PAPER, markeredgewidth=0.9)
    ax_range.annotate(f"21 Dec {WON}353,000", xy=(prev, 0.1), xytext=(prev - 4000, 0.52),
                      fontsize=7.5, color=MUTED, ha="right", va="bottom",
                      arrowprops=dict(arrowstyle="-", color=GREY, lw=0.7))
    ax_range.annotate(f"22 Dec {WON}403,000 (+14.16%)", xy=(close, 0.1),
                      xytext=(close + 14000, 0.52), fontsize=7.7, color=ACCENT,
                      fontweight="bold", ha="left", va="bottom",
                      arrowprops=dict(arrowstyle="-", color=ACCENT, lw=0.8))
    ax_range.text(lo, -0.42, f"52-week low {WON}297,500", fontsize=7.4,
                  color=INK_SOFT, ha="left", va="top")
    ax_range.text(hi, -0.42,
                  f"52-week high {WON}773,000 (2 Jan 2026): close is 47.9% below it",
                  fontsize=7.4, color=INK_SOFT, ha="right", va="top")
    ax_range.set_xlim(270000, 800000)
    ax_range.set_ylim(-1.35, 1.35)
    ax_range.axis("off")

    panel_title(ax, "4", "Samsung Bioepis Q3 2026, and the share's 52-week range",
                "Samsung Bioepis (100% subsidiary), " + WON + "bn; DART provisional, 28 October 2026.")


def main() -> Path:
    fig = plt.figure(figsize=(15.2, 12.4))
    gs = fig.add_gridspec(2, 2, left=0.065, right=0.955, top=0.775, bottom=0.195,
                          wspace=0.30, hspace=0.42, width_ratios=[1.0, 1.0],
                          height_ratios=[1.0, 1.0])
    gs4 = gs[1, 1].subgridspec(2, 1, height_ratios=[3.3, 1.0], hspace=0.45)

    fig.text(0.065, 0.958,
             "The KOSPI fell 2.21%. Samsung Epis Holdings rose 14.16% on a US biosimilar bill, now law",
             fontsize=18.5, color=INK, fontweight="bold", va="top")
    fig.text(0.065, 0.916,
             "Samsung Epis Holdings (0126Z0) closed " + WON + "403,000 (+" + WON + "50,000, +14.16%) against a " + WON + "353,000 prior close; Samsung Biologics +2.93%; Celltrion +2.89%; KOSPI " + MINUS + "2.21%.",
             fontsize=10.0, color=INK_SOFT, va="top")
    fig.text(0.065, 0.885,
             "H.R. 2290 (Health Care Extenders and Improvement Act) cleared Congress on 20 December and was signed into law on 29 December 2026; Public Law number pending.",
             fontsize=10.0, color=INK_SOFT, va="top")

    panel_movers(fig.add_subplot(gs[0, 0]))
    panel_bill(fig.add_subplot(gs[0, 1]))
    panel_penetration(fig.add_subplot(gs[1, 0]))
    ax4 = fig.add_subplot(gs4[0, 0])
    axr = fig.add_subplot(gs4[1, 0])
    panel_bioepis(ax4, axr)

    fig.text(0.065, 0.148,
             "Seoul prices are 15:30 KST closes on 22 December 2026. Flows are Korea Exchange main-board provisional tallies (15:35-15:45), excluding Nextrade; individual stock flows are KIS provisional.",
             fontsize=8.1, color=INK_SOFT, va="top", linespacing=1.5)
    fig.text(0.065, 0.127,
             "Bill: House 358-6 on 14 December, Senate voice vote 3:16 a.m. on 20 December; signed 29 December 2026. Sec. 601 transition date is 60 days after enactment (27 February 2027); Sec. 602 applies to filings on or after enactment.",
             fontsize=8.1, color=INK_SOFT, va="top", linespacing=1.5)
    fig.text(0.065, 0.106,
             "CBO score of 15 December 2026 (publication 63031) as reported by Electronic Times. The bill does not change state pharmacy substitution laws or PBM formularies, and it makes no recommendation about any security.",
             fontsize=8.1, color=INK_SOFT, va="top", linespacing=1.5)

    fig.text(0.065, 0.036,
             "Sources: KRX closes via Yonhap, Seoul Shinmun, ETnews, Hankyung Market and Maedong; bill text at Congressional Record H7092-H7094, clerk.house.gov Roll Call 356 and Cogent Law; Center for Biosimilars; E&C Committee release, 29 December 2026;",
             fontsize=7.2, color=MUTED, va="bottom", linespacing=1.5)
    fig.text(0.065, 0.018,
             "CBO publication 63031; KoreaBIO report (October 2026) via Yonhap and Health Chosun; Samsung Bioepis Q3 2026 DART disclosure via StockPlus; Samsung Epis Holdings semi-annual report (August 2026). Not investment advice.",
             fontsize=7.2, color=MUTED, va="bottom", linespacing=1.5)

    out = OUT / "korea-samsung-epis-biosimilar-2026.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    return out


if __name__ == "__main__":
    print(main())
