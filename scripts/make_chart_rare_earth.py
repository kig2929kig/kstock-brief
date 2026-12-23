#!/usr/bin/env python3
"""Generate the infographic for the 24 December 2026 K-Stock Brief.

Every figure below is one cited in the article or in a public primary
document. The article is written before the 09:00 KST open on 24 December
2026; the Seoul prices are the 23 December 15:30 KST close and the US
prices are the 23 December ET close (06:00 KST on 24 December).

  - What is reported and what is in force:
      In force: MOFCOM Announcement No. 18 of 2025 (April 2025), export
        licences for seven of the 17 rare earths. Reuters (23 Dec 2026)
        cites Chinese customs data showing exports of yttrium, dysprosium
        and terbium down about 50% since the curbs took effect.
      Suspended to 10 Jan 2027: MOFCOM and GACC Announcement No. 58 of
        2026 (9 Nov 2026) continues the suspension of six October 2025
        notices (Nos. 55-58 of 2025 and MOFCOM Nos. 61 and 62 of 2025),
        including the 0.1% foreign-origin rare-earth rule (No. 61).
      Reported, not decided: Reuters exclusive, 23 Dec 2026, 08:40 UTC
        (17:40 KST), two people familiar: China weighing broad new
        rare-earth export restrictions, including a possible outright
        ban, and whether to extend controls to foreign-made chipmaking
        equipment containing Chinese rare earths. Reuters could not
        determine whether Beijing had decided or which markets.
      Announced: Treasury Secretary Scott Bessent and USTR Jamieson
        Greer, joint statement on X at 3:50 p.m. ET on 23 Dec 2026
        (05:50 KST on 24 Dec): six-month extension of the Busan
        Agreement to 10 July 2027. No matching Chinese notice had been
        published as of early 24 December KST.

  - Seoul, 23 December 2026, 15:30 KST close (Korea Exchange):
      KOSPI 5,223.44 (+0.97%), KOSDAQ 740.53 (-0.50%).
      Union Materials (047400) 4,225 won (+30.00%, limit up),
      LS Eco Energy (229640) 51,400 won (+29.80%, limit up),
      JS Link (127120) 27,500 won (+24.72%),
      Union (000910) 3,440 won (+23.08%),
      Hyundai BNG Steel (004560) 13,390 won (+17.97%),
      Kangwon Energy +13.78%, POSCO International (047050) 54,700 won
      (+11.07%), Novatech +9.37%, Korea Zinc (010130) 1,070,000 won
      (+9.18%), Cenotec +7.64%, Dongkuk R&S +6.66%.
      Samsung Electronics 180,800 won (+1.06%), SK hynix 1,180,000 won
      (-0.42%).

  - New York, 23 December 2026 ET close (06:00 KST 24 Dec):
      S&P 500 7,378.44 (+0.82%), Dow 50,106.46 (+0.65%), Nasdaq
      Composite 25,028.96 (+1.14%). MP Materials closed $40.08
      (-1.84%) after a $45.39 intraday high (+11.2% vs the prior
      close of $40.83); USA Rare Earth $5.82 (+4.30%), intraday high
      +25.3%; Critical Metals $2.88 (+14.29%), intraday high +42.1%.
      On 22 Dec ET: MP Materials $40.83 (+13.95%), USA Rare Earth
      $5.58 (+7.31%).

  - Exposure facts (company releases and filings):
      POSCO International: 21 May 2026 agreement with ReElement
        Technologies; US$200m joint investment; 3,000 t/yr phase one
        to 6,000 t/yr; pilot in Q4 2027, production 2028. US unit's
        KRW 900bn magnet order for 2026-2031 (March 2024), produced by
        Sunglim Advanced Industry.
      Korea Zinc: January 2026 partnership with Alta Resource
        Technologies; US JV processing end-of-life permanent magnets
        into Nd, Pr, Dy and Tb oxides, 100 t/yr, commercial operation
        targeted 2027; Tennessee smelter US$7.4bn, 2029.
      LS Eco Energy: Vietnam (LSCV) samarium metal plant, KRW 11.6bn,
        240 t/yr, completion January 2027; Lynas feedstock; Nd, Dy, Tb
        to follow. LS Cable & System: Gumi magnet plant, commercial
        December 2028; Chesapeake, Virginia, 2,000 t/yr, production
        Q1 2029 (Bloomberg, Dec 2026).
      JS Link: sintered NdFeB magnets; Lynas feedstock; 1,000 t/yr
        plant; 22 December 2026 contract with a North American customer
        for about KRW 10bn of humanoid-robot magnets, 25 t by end-2027.
      Hyundai BNG Steel: 16.8% of unlisted Sunglim Advanced Industry
        (2025 revenue KRW 105.3bn, net loss KRW 34.0bn).
      Union Materials: ferrite magnets, a substitute without rare earth.

Run:  python3 scripts/make_chart_rare_earth.py
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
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
    ax.text(0.05, 1.17, title, transform=ax.transAxes, fontsize=12.0,
            color=INK, fontweight="bold", va="bottom")
    if note:
        ax.text(0.0, 1.06, note, transform=ax.transAxes, fontsize=8.3,
                color=MUTED, va="bottom")


def panel_status(ax) -> None:
    rows = [
        (NAVY, "IN FORCE", "April 2025: licences for 7 of the 17 rare earths; yttrium, dysprosium and terbium exports down about 50% since.",
         "MOFCOM Announcement 18 of 2025; Reuters, 23 Dec 2026"),
        (GREY, "SUSPENDED TO 10 JAN 2027", "Six October 2025 notices, including the 0.1% foreign-content rule and rare-earth technology.",
         "MOFCOM and GACC Announcement 58 of 2026, 9 Nov 2026"),
        (ACCENT, "REPORTED, NOT DECIDED", "Reuters, 23 Dec, 17:40 KST: possible outright ban; controls on foreign-made chip tools using Chinese rare earths.",
         "Two sources; no official notice; targets undetermined"),
        (TEAL, "ANNOUNCED 23 DEC, 15:50 ET", "US and China extend the Busan Agreement six months to 10 July 2027; no matching Chinese notice yet.",
         "Bessent and Greer joint statement, 05:50 KST 24 Dec"),
    ]
    x0, x1 = 0.0, 0.995
    top = 0.965
    height = 0.196
    gap = 0.026
    for i, (colour, tag, body, src) in enumerate(rows):
        y = top - (i + 1) * height - i * gap
        ax.add_patch(FancyBboxPatch((x0, y), x1 - x0, height,
                                    boxstyle="round,pad=0.0,rounding_size=0.014",
                                    linewidth=0.8, edgecolor=LINE,
                                    facecolor="#fbfaf6", zorder=1))
        ax.add_patch(Rectangle((x0 + 0.008, y), 0.010, height, facecolor=colour,
                               edgecolor="none", zorder=2))
        ax.text(0.034, y + height - 0.036, tag, fontsize=8.2, color=colour,
                fontweight="bold", va="center", ha="left")
        ax.text(0.034, y + height * 0.44, body, fontsize=7.2, color=INK,
                va="center", ha="left", linespacing=1.42)
        ax.text(0.034, y + 0.026, src, fontsize=6.9, color=MUTED, va="center",
                ha="left")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xticks([])
    ax.set_yticks([])
    bare(ax)
    panel_title(ax, "1", "What China is weighing, and what is already in force",
                "China's rare-earth export controls as of the morning of 24 December 2026 (KST).")


def panel_seoul(ax) -> None:
    rows = [
        ("Union Materials", 30.00, "limit up; ferrite magnets"),
        ("LS Eco Energy", 29.80, "limit up; Sm metal"),
        ("JS Link", 24.72, "NdFeB magnets"),
        ("Union", 23.08, "holds Union Materials"),
        ("Hyundai BNG Steel", 17.97, "16.8% of Sunglim"),
        ("Kangwon Energy", 13.78, "magnet recycling"),
        ("POSCO International", 11.07, "US separation JV"),
        ("Novatech", 9.37, "shielding magnets"),
        ("Korea Zinc", 9.18, "US recycling JV"),
        ("Cenotec", 7.64, "rare-earth theme"),
        ("Dongkuk R&S", 6.66, "rare-earth theme"),
    ]
    bench = [
        ("Samsung Electronics", 1.06),
        ("KOSPI", 0.97),
        ("SK hynix", -0.42),
        ("KOSDAQ", -0.50),
    ]
    n = len(rows) + len(bench)
    for i, (name, value, note) in enumerate(rows):
        y = n - 1 - i
        ax.barh(y, value, height=0.62, color=ACCENT, alpha=0.88,
                edgecolor=PAPER, linewidth=0.7, zorder=3)
        ax.text(value + 0.6, y, f"{PLUS}{value:.2f}%", va="center", ha="left",
                fontsize=7.8, color=ACCENT, fontweight="bold")
        ax.text(-1.0, y, name, va="center", ha="right", fontsize=8.0,
                color=INK, fontweight="bold")
        ax.text(37.0, y, note, va="center", ha="left", fontsize=6.8, color=MUTED)
    for j, (name, value) in enumerate(bench):
        y = len(bench) - 1 - j
        ax.barh(y, value, height=0.62, color=GREY, alpha=0.55,
                edgecolor=PAPER, linewidth=0.7, zorder=3)
        label = (f"{PLUS}{value:.2f}%" if value >= 0 else f"{MINUS}{abs(value):.2f}%")
        ax.text(0.8 if value < 0 else value + 0.6, y, label, va="center", ha="left",
                fontsize=7.6, color=INK_SOFT, fontweight="bold")
        ax.text(-1.0, y, name, va="center", ha="right", fontsize=8.0,
                color=INK_SOFT)
    ax.axvline(0, color=INK_SOFT, lw=0.9, zorder=4)
    ax.axhline(3.5, color=LINE, lw=0.9, zorder=1)
    ax.set_xlim(-8.0, 52.0)
    ax.set_ylim(-0.8, n - 0.2)
    ax.set_yticks([])
    ax.set_xticks([0, 10, 20, 30])
    ax.set_xticklabels(["0", "10", "20", "30%"], fontsize=8.0)
    ax.grid(axis="x", color=LINE, lw=0.6, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)
    ax.text(0.0, -0.085,
            "Close-to-close % moves, 23 Dec 2026, 15:30 KST. Micro-caps: Union Materials market value " + WON + "35.5bn, Union " + WON + "53.7bn.\n"
            "The Reuters report on China's options landed at 17:40 KST, after this close. Indices and benchmarks in grey.",
            transform=ax.transAxes, fontsize=6.9, color=INK_SOFT, va="top", ha="left",
            linespacing=1.45, bbox=dict(facecolor=PAPER, edgecolor="none", pad=1.0))
    panel_title(ax, "2", "Seoul's rare-earth names hit the limit on 23 December",
                "Closing moves at the Korea Exchange, sorted. Red: rare-earth, magnet or substitute names.")


def panel_exposure(ax) -> None:
    col_x = (0.0, 0.255, 0.815)
    header_y = 0.945
    ax.text(col_x[0] + 0.018, header_y, "Name", fontsize=8.2, color=MUTED,
            fontweight="bold", va="center")
    ax.text(col_x[1] + 0.006, header_y, "What actually exists today", fontsize=8.2,
            color=MUTED, fontweight="bold", va="center")
    ax.text(col_x[2] + 0.006, header_y, "First material date", fontsize=8.2,
            color=MUTED, fontweight="bold", va="center")

    rows = [
        (NAVY, "POSCO International",
         "US separation JV with ReElement: US$200m, 3,000 to 6,000 t/yr.\n"
         + WON + "900bn non-China magnet order 2026-31, produced by Sunglim.",
         "Pilot Q4 2027\nOutput 2028"),
        (NAVY, "Korea Zinc",
         "US JV with Alta: end-of-life magnets to NdPr, Dy, Tb oxide,\n"
         "100 t/yr. Tennessee smelter US$7.4bn, 2029.",
         "JV 2027\nSmelter 2029"),
        (ACCENT, "LS Eco Energy",
         "Vietnam samarium metal, 240 t/yr, Lynas feed; LS Cable magnets\n"
         "at Gumi (Dec 2028), then Virginia 2,000 t/yr (Q1 2029).",
         "Jan 2027\n2028 / 2029"),
        (ACCENT, "JS Link",
         "NdFeB magnets, 1,000 t/yr plant, Lynas feed. Dec 22 order:\n"
         + WON + "10bn, 25 t of humanoid-robot magnets to end-2027.",
         "Order Dec 2026\nDelivery 2027"),
        (AMBER, "Hyundai BNG Steel",
         "16.8% of unlisted Sunglim, Korea's NdFeB magnet maker:\n"
         "2025 revenue " + WON + "105.3bn, net loss " + WON + "34.0bn.",
         "Indirect stake"),
        (GREY, "Union Materials",
         "Ferrite magnets: a substitute that contains no rare earth.\n"
         "Market value " + WON + "35.5bn after the limit-up close.",
         "Theme trade"),
    ]
    top = 0.900
    height = 0.116
    gap = 0.010
    for i, (colour, name, body, date) in enumerate(rows):
        y = top - (i + 1) * height - i * gap
        ax.add_patch(FancyBboxPatch((0.0, y), 0.995, height,
                                    boxstyle="round,pad=0.0,rounding_size=0.012",
                                    linewidth=0.7, edgecolor=LINE,
                                    facecolor="#fbfaf6", zorder=1))
        ax.add_patch(Rectangle((0.0, y), 0.008, height, facecolor=colour,
                               edgecolor="none", zorder=2))
        ax.text(col_x[0] + 0.018, y + height / 2, name, fontsize=7.5, color=INK,
                fontweight="bold", va="center", ha="left")
        ax.text(col_x[1] + 0.006, y + height / 2, body, fontsize=6.3, color=INK,
                va="center", ha="left", linespacing=1.40)
        ax.text(col_x[2] + 0.006, y + height / 2, date, fontsize=6.3, color=colour,
                fontweight="bold", va="center", ha="left", linespacing=1.40)
    bottom_row = top - 6 * height - 5 * gap
    for x in (col_x[1], col_x[2]):
        ax.plot([x, x], [bottom_row, header_y - 0.032], color=LINE, lw=0.7, zorder=1)
    ax.text(0.0, bottom_row - 0.035,
            "None of the listed names produces separated rare-earth oxides at commercial scale in Korea today.\n"
            "The dates are company targets, not orders. Korea imported 99.3% of its permanent magnets from China in 2025\n"
            "(KITA, cited by Edaily, 24 Dec 2026).",
            fontsize=6.7, color=INK_SOFT, va="top", ha="left", linespacing=1.45)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xticks([])
    ax.set_yticks([])
    bare(ax)
    panel_title(ax, "3", "Who actually has rare-earth exposure",
                "Company releases and filings: what is built, what is only planned, and when the first revenue can arrive.")


def panel_48h(ax) -> None:
    events = [
        ("22 Dec, 16:00 ET", "New York closes after the House vote", NAVY,
         "MP Materials +13.95% ($40.83); USA Rare Earth +7.31% ($5.58); S&P 500 " + MINUS + "0.42%."),
        ("23 Dec, 09:00 KST", "Seoul opens; rare-earth names gap up", ACCENT,
         "Union Materials opens +26.46%, hits limit up; LS Eco Energy +29.80%; KOSPI +0.97%."),
        ("23 Dec, 17:40 KST", "Reuters: China weighing wider rare-earth curbs", AMBER,
         "Two sources; possible outright ban; foreign-made chip tools too. Seoul had closed at 15:30."),
        ("23 Dec, 09:30-15:50 ET", "US miners rally on the Reuters report", NAVY,
         "MP high $45.39 (+11.2%); Critical Metals high +42.1%; USA Rare Earth high +25.3%."),
        ("23 Dec, 15:50 ET\n(05:50 KST 24 Dec)", "Bessent and Greer: truce extended to 10 Jul 2027", TEAL,
         "Six-month extension of the Busan Agreement, posted 10 minutes before the US close."),
        ("23 Dec, 16:00 ET\n(06:00 KST 24 Dec)", "New York closes; the rare-earth spike fades", NAVY,
         "MP " + MINUS + "1.84% ($40.08); USA Rare Earth +4.30% ($5.82); Critical Metals +14.29%; Nvidia +4.4%."),
    ]
    ax.plot([0.045, 0.045], [0.06, 0.95], color=INK_SOFT, lw=1.3, zorder=1)
    ys = [0.905, 0.745, 0.585, 0.425, 0.265, 0.105]
    for (when, what, colour, detail), y in zip(events, ys):
        ax.plot([0.045], [y], "o", ms=6.0, color=colour, zorder=4,
                markeredgecolor=PAPER, markeredgewidth=1.0)
        ax.text(0.070, y + 0.040, when, fontsize=7.4, color=colour, fontweight="bold",
                va="center", ha="left", linespacing=1.25)
        ax.text(0.365, y + 0.040, what, fontsize=7.8, color=INK, fontweight="bold",
                va="center", ha="left")
        ax.text(0.070, y - 0.034, detail, fontsize=6.7, color=INK_SOFT, va="center",
                ha="left")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xticks([])
    ax.set_yticks([])
    bare(ax)
    panel_title(ax, "4", "The 48 hours: Seoul moved before the Reuters report",
                "Times in KST unless marked ET. The Korean rally preceded the report; the US rally reversed on the truce news.")


def main() -> Path:
    fig = plt.figure(figsize=(15.2, 12.8))
    gs = fig.add_gridspec(2, 2, left=0.060, right=0.955, top=0.775, bottom=0.185,
                          wspace=0.34, hspace=0.68, width_ratios=[1.0, 1.0])

    fig.text(0.060, 0.960,
             "China is weighing wider rare-earth curbs. Korea's rare-earth names hit the limit on 23 December",
             fontsize=16.5, color=INK, fontweight="bold", va="top")
    fig.text(0.060, 0.921,
             "Reuters reported after Seoul's close that Beijing is considering broad new rare-earth export restrictions, including a possible outright ban. "
             "Seoul's theme stocks had already jumped at the open.",
             fontsize=9.5, color=INK_SOFT, va="top")
    fig.text(0.060, 0.893,
             "Hours later the US and China announced a six-month truce extension to 10 July 2027, and the US rare-earth rally faded. "
             "The chip bill that set this off still awaits President Trump's signature.",
             fontsize=9.5, color=INK_SOFT, va="top")

    panel_status(fig.add_subplot(gs[0, 0]))
    panel_seoul(fig.add_subplot(gs[0, 1]))
    panel_exposure(fig.add_subplot(gs[1, 0]))
    panel_48h(fig.add_subplot(gs[1, 1]))

    fig.text(0.060, 0.136,
             "Seoul, 23 Dec close: KOSPI 5,223.44 (" + PLUS + "0.97%), KOSDAQ 740.53 (" + MINUS + "0.50%); Union Materials " + WON + "4,225 (" + PLUS + "30.00%), LS Eco Energy " + WON + "51,400 (" + PLUS + "29.80%), "
             "POSCO International " + WON + "54,700 (" + PLUS + "11.07%), Korea Zinc " + WON + "1,070,000 (" + PLUS + "9.18%).",
             fontsize=8.0, color=INK_SOFT, va="top")
    fig.text(0.060, 0.115,
             "New York, 23 Dec close: S&P 500 7,378.44 (" + PLUS + "0.82%), Nasdaq 25,028.96 (" + PLUS + "1.14%), Dow 50,106.46 (" + PLUS + "0.65%). MP Materials $40.08 (" + MINUS + "1.84%), USA Rare Earth $5.82 (" + PLUS + "4.30%), Critical Metals $2.88 (" + PLUS + "14.29%).",
             fontsize=8.0, color=INK_SOFT, va="top")
    fig.text(0.060, 0.094,
             "On 23 Dec the KOSPI closed before the Reuters report (17:40 KST = 08:40 UTC). The Busan extension was posted at 15:50 ET on 23 Dec (05:50 KST on 24 Dec). The US close is 16:00 ET on 23 Dec (06:00 KST on 24 Dec).",
             fontsize=8.0, color=INK_SOFT, va="top")

    fig.text(0.060, 0.050,
             "Sources: Reuters (23 Dec 2026); MOFCOM and GACC Announcement No. 58 of 2026; MOFCOM Announcements Nos. 18 and 61 of 2025; IEA; Korea Exchange; Yonhap; Maeil Business; Edaily; FNGuide; LS Cable & System; POSCO Group;",
             fontsize=6.9, color=MUTED, va="bottom")
    fig.text(0.060, 0.035,
             "Korea Zinc; JS Link; Treasury/USTR joint statement; CNBC; AP; The Company Chronicle; Bloomberg; Benzinga. As of 23 Dec 2026 KRX close; US close 23 Dec 2026 ET. Not investment advice.",
             fontsize=6.9, color=MUTED, va="bottom")
    fig.text(0.060, 0.012,
             "Written before the 09:00 KST open on 24 December 2026. No recommendation is made about any security named.",
             fontsize=6.9, color=MUTED, va="bottom")

    out = OUT / "korea-rare-earth-export-controls-2026.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    return out


if __name__ == "__main__":
    print(main())
