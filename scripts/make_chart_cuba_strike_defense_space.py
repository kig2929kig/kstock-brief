#!/usr/bin/env python3
"""Generate the infographic for the 29 December 2026 K-Stock Brief (#28).

Every figure below is one cited in the article or in a public primary
document. Seoul prices are the 29 December 2026 15:30 KST Korea Exchange
close. The article was written after that close.

  Panel 1 - 29 December close, KOSPI industry indices (KRX via WAISOD,
      etomato and Yonhap, 29 Dec 2026). All 23 sectors: construction +4.67%,
      machinery & equipment +3.96%, chemicals +3.19%, transport equipment
      +3.18%, securities +2.42%, electrical & electronics +2.14%, finance
      +1.54%, general services +1.07%, metals +1.00%, entertainment +1.00%,
      real estate +0.85%, transport & storage +0.78%, pharmaceuticals +0.71%,
      telecom +0.57%, utilities +0.50%, IT services +0.43%, food & tobacco
      +0.32%, retail -0.15%, insurance -0.25%, textiles -0.25%, paper & wood
      -0.65%, medical & precision -1.59%, non-metallic -1.98%.
      KOSPI 5,238.44 (+99.35, +1.93%); KOSDAQ 761.80 (+24.10, +3.27%).

  Panel 2 - 29 December moves in defense and aerospace/rocket-material names
      (KRX close via Yonhap, MoneyToday, Etoday, K-Stock Hub, WhyStock):
      Almech (354320) 68,800 +22.64%, market value KRW 0.44tn;
      Spear (347700) 31,250 +22.07%, KRW 1.61tn;
      HVM (295310) 88,400 +17.87%, KRW 1.14tn;
      Nara Space Technology (478340) 10,320 +16.87%, KRW 0.12tn;
      Deoksan Nepcores (266690) 6,760 +14.77%, KRW 0.13tn;
      Hanwha Systems (272210) 79,300 +13.12%, KRW 14.98tn;
      Sensorview (321370) 1,353 +11.82%, KRW 0.10tn;
      Satrec Initiative (099320) 105,400 +7.99%, KRW 1.20tn;
      Korea Aerospace Industries (047810) 113,500 +6.67%, KRW 11.06tn;
      Hyundai Rotem (064350) 75,500 +6.49%, KRW 8.24tn;
      LIG Defense & Aerospace (079550) 455,500 +6.18%, KRW 10.02tn;
      Hanwha Aerospace (012450) 777,000 +5.71%, KRW 40.06tn.

  Panel 3 - the facts behind the moves:
      US strike, 02:00 EST Monday 28 Dec 2026 (07:00 GMT; 16:00 KST, after
      the Seoul cash close): US Southern Command F-35s, from outside Cuban
      airspace, hit four warehouse units at the naval shipyard in Havana's
      port (CBS, US officials); Trump told Fox News 32 guided bombs were
      dropped; officials said no further strikes were planned; White House
      fact sheet of 28 Dec 2026.
      Cuba: Diaz-Canel, one person injured, "limited but completely
      unjustified", "do everything possible to prevent a military
      escalation"; Cuba severed diplomatic ties; AP reported no evidence was
      presented for the "direct threat" claim.
      Markets: Brent -0.7% to $90.15, WTI -1.3% to $79.89; Dow -0.11%,
      S&P 500 -0.16%, Nasdaq -0.38%; won closed 1,330.3 (-5.5). Kpler: Cuba
      imported about 35,000 bpd of crude last year, none since March.
      Defense: Hanwha Systems 23.3bn won project (incl. VAT) with the
      Korea Research Institute for Defense Technology Planning and Advancement (KRIT), Hanwha Aerospace and
      KAIST to May 2030; 0.6% of 2025 revenue of 3.664tn won. Hyundai Rotem
      372.9bn won K2 Marine Corps contract filed 28 Dec 2026 (DART
      20261228800027), 6.4% of 2025 revenue.
      Space: cabinet passed the KDB Act enforcement decree on 29 Dec 2026
      adding aerospace and quantum to the National Growth Fund's industries
      (12 to 14; effective early Jan 2027; fund 40tn won in 2027). SpaceX
      USSF-494: Falcon 9, US Space Force classified mission, window opens
      5:20 p.m. PT 29 Dec = 01:20 UTC / 10:20 KST 30 Dec, four hours.
      Disclosures: Spear two corrections of existing supply contracts at
      16:20 KST on 29 Dec (end dates extended to 22 Feb and 2 Mar 2027); no
      new order. HVM fair-disclosure correction of 28 Dec raised 2026
      revenue forecast to 125.0bn won from 119.1bn won. Nara Space 10.0bn
      won K-SSA satellite contract with Hanwha Systems, 75.55% of 2025
      revenue, to 23 Nov 2030.

  Panel 4 - 29 December investor flows, KRX main board 15:35 provisional
      table via Yonhap (in won 100m, converted to KRW bn):
      retail +5,247.9 (+524.8bn); foreigners -4,195.3 (-419.5bn);
      institutions -918.1 (-91.8bn): investment trust +2,694.9, pension
      funds etc. +2,460.4, private funds -3,784.0, financial investment
      -1,886.6, insurance -370.6, bank -59.7, other financial +27.4; other
      corporations -179.9. KOSDAQ: foreigners +1,799.7 (+180.0bn),
      institutions +445.1 (+44.5bn), retail -1,921.2 (-192.1bn), other
      corporations -268.6 (-26.9bn).
      Calendar: 30 Dec last Seoul session of 2026 (31 Dec holiday); 31 Dec
      Samsung/SK hynix China equipment licences expire; 1 Jan 2027 S.6088
      becomes law; early Jan KDB decree effective; 4 Jan 2027 first session
      opens 10:00 KST.
"""

import textwrap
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


def panel_sectors(ax) -> None:
    top = [
        ("Construction", 4.67, ACCENT),
        ("Machinery & equipment", 3.96, NAVY),
        ("Chemicals", 3.19, NAVY),
        ("Transport equipment", 3.18, NAVY),
        ("Securities", 2.42, NAVY),
        ("Electrical & electronics", 2.14, NAVY),
    ]
    bottom = [
        ("Paper & wood", -0.65, NAVY),
        ("Insurance", -0.25, NAVY),
        ("Textiles & apparel", -0.25, NAVY),
        ("Medical & precision", -1.59, NAVY),
        ("Non-metallic minerals", -1.98, NAVY),
    ]
    rows = []
    y = 12.0
    for name, value, colour in top:
        rows.append((y, name, value, colour))
        y -= 1.0
    y = 3.8
    for name, value, colour in bottom:
        rows.append((y, name, value, colour))
        y -= 1.0

    for y, name, value, colour in rows:
        ax.barh(y, value, height=0.64, color=colour, alpha=0.90,
                edgecolor=PAPER, linewidth=0.6, zorder=3)
        if value >= 0:
            ax.text(value + 0.14, y, signed(value), va="center", ha="left",
                    fontsize=7.6, color=colour if colour == ACCENT else INK_SOFT,
                    fontweight="bold" if colour == ACCENT else "normal")
            ax.text(-0.16, y, name, va="center", ha="right", fontsize=7.7,
                    color=INK if colour == ACCENT else INK_SOFT,
                    fontweight="bold" if colour == ACCENT else "normal")
        else:
            ax.text(value - 0.14, y, signed(value), va="center", ha="right",
                    fontsize=7.4, color=INK_SOFT)
            ax.text(0.16, y, name, va="center", ha="left", fontsize=7.7,
                    color=INK_SOFT)
    ax.axvline(0, color=INK_SOFT, lw=0.9, zorder=4)
    gap_lines = [
        "12 other sectors: finance +1.54%, general services +1.07%, metals +1.00%,",
        "entertainment +1.00%, real estate +0.85%, transport & storage +0.78%, pharma +0.71%,",
        "telecom +0.57%, utilities +0.50%, IT services +0.43%, food +0.32%, retail -0.15%",
    ]
    for k, line in enumerate(gap_lines):
        ax.text(-6.4, 5.72 - 0.40 * k, line, va="center", ha="left", fontsize=6.4,
                color=MUTED, style="italic",
                bbox=dict(facecolor=PAPER, edgecolor="none", pad=1.2), zorder=5)
    ax.set_xlim(-6.6, 5.9)
    ax.set_ylim(-1.2, 12.8)
    ax.set_yticks([])
    ax.set_xticks([-3, -2, -1, 0, 1, 2, 3])
    ax.set_xticklabels([MINUS + "3", MINUS + "2", MINUS + "1", "0",
                        "1", "2", "3%"], fontsize=7.6)
    ax.grid(axis="x", color=LINE, lw=0.55, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)
    ax.text(0.0, -0.075,
            "KOSPI sector indices, close-to-close, 29 Dec 2026. 17 of 23 sectors rose; the KOSPI\n"
            "gained 1.93% to 5,238.44 on ex-dividend day and the KOSDAQ 3.27% to 761.80. Big caps:\n"
            "Samsung Electronics +1.34% (" + WON + "181,100), SK hynix +2.03% (" + WON + "1,157,000),\n"
            "LG Energy Solution +3.65%, Samsung SDI +11.89%, Hyundai Motor +2.25%, Samsung Electronics\n"
            "preferred -1.63% (the only top-10 name down). Solar and batteries led on policy and\n"
            "China supply news; defense and aerospace names are shown in panel 2.",
            transform=ax.transAxes, fontsize=6.9, color=INK_SOFT, va="top", ha="left",
            linespacing=1.42)
    panel_title(ax, "1", "Construction, machinery and chemicals led the KOSPI",
                "Korea Exchange KOSPI industry indices, 29 December 2026, 15:30 KST close (via WAISOD, etomato, Yonhap).")


def panel_theme(ax) -> None:
    rows = [
        ("Almech", 22.64, WON + "68,800", WON + "0.44tn", "354320", "space"),
        ("Spear", 22.07, WON + "31,250", WON + "1.61tn", "347700", "space"),
        ("HVM", 17.87, WON + "88,400", WON + "1.14tn", "295310", "space"),
        ("Nara Space", 16.87, WON + "10,320", WON + "0.12tn", "478340", "space"),
        ("Deoksan Nepcores", 14.77, WON + "6,760", WON + "0.13tn", "266690", "space"),
        ("Hanwha Systems", 13.12, WON + "79,300", WON + "14.98tn", "272210", "defense"),
        ("Sensorview", 11.82, WON + "1,353", WON + "0.10tn", "321370", "space"),
        ("Satrec Initiative", 7.99, WON + "105,400", WON + "1.20tn", "099320", "space"),
        ("KAI", 6.67, WON + "113,500", WON + "11.06tn", "047810", "defense"),
        ("Hyundai Rotem", 6.49, WON + "75,500", WON + "8.24tn", "064350", "defense"),
        ("LIG Defense & Aerospace", 6.18, WON + "455,500", WON + "10.02tn", "079550", "defense"),
        ("Hanwha Aerospace", 5.71, WON + "777,000", WON + "40.06tn", "012450", "defense"),
    ]
    n = len(rows)
    for i, (name, change, close, mcap, code, group) in enumerate(rows):
        y = n - 1 - i
        colour = ACCENT if group == "space" else NAVY
        ax.barh(y, change, height=0.64, color=colour, alpha=0.90,
                edgecolor=PAPER, linewidth=0.6, zorder=3)
        ax.text(change + 0.7, y, PLUS + f"{change:.2f}%", va="center", ha="left",
                fontsize=7.4, color=colour, fontweight="bold")
        ax.text(-1.2, y, name, va="center", ha="right", fontsize=7.8,
                color=INK, fontweight="bold")
        ty = ax.get_yaxis_transform()
        ax.text(0.715, y, close, transform=ty, va="center", ha="right", fontsize=7.0,
                color=INK_SOFT)
        ax.text(0.735, y, mcap, transform=ty, va="center", ha="left", fontsize=7.0,
                color=INK_SOFT)
        ax.text(0.905, y, code, transform=ty, va="center", ha="left", fontsize=6.4,
                color=MUTED)
    ax.axvline(0, color=INK_SOFT, lw=0.9, zorder=4)
    ax.set_xlim(-25.0, 72.0)
    ax.set_ylim(-0.75, n - 0.25)
    ax.set_yticks([])
    ax.set_xticks([0, 5, 10, 15, 20])
    ax.set_xticklabels(["0", "5", "10", "15", "20%"], fontsize=7.6)
    ax.grid(axis="x", color=LINE, lw=0.55, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)
    ax.text(0.0, -0.075,
            "29 Dec 2026 close-to-close change. Dark: defense. Red: aerospace and rocket-material\n"
            "names (Hanwha Systems is tagged defense but is also a satellite-communications and\n"
            "space supplier). Market value and close are 29 Dec. Turnover: Hanwha Systems " + WON + "109.6bn\n"
            "(3.0x its 20-day average), Hyundai Rotem " + WON + "28.7bn (1.0x), Spear " + WON + "127.3bn (3.3x),\n"
            "HVM " + WON + "42.6bn (3.3x), Almech " + WON + "41.4bn (3.9x), Nara Space " + WON + "6.0bn. The WAISOD aerospace\n"
            "& defense industry rose 7.16% on the day, second only to renewable energy (+15.60%).",
            transform=ax.transAxes, fontsize=6.9, color=INK_SOFT, va="top", ha="left",
            linespacing=1.42)
    panel_title(ax, "2", "Defense and space: twelve names far ahead of the index",
                "KOSPI and KOSDAQ close, 29 December 2026, 15:30 KST (KRX via Yonhap, Etoday, K-Stock Hub).")


def panel_chain(ax) -> None:
    rows = [
        (ACCENT, "THE STRIKE: 02:00 EST MONDAY 28 DEC - 16:00 KST, AFTER SEOUL'S CLOSE",
         "US Southern Command F-35s, flying from outside Cuban airspace, hit four warehouse units at the naval shipyard in Havana's port. Trump told Fox News 32 guided bombs were dropped; no further strikes were planned.",
         "White House fact sheet (28 Dec 2026); CBS; BBC; AP; NPR"),
        (NAVY, "HAVANA: 'LIMITED BUT COMPLETELY UNJUSTIFIED'",
         "Diaz-Canel: one person injured; Cuba 'has neither acquired nor developed offensive weapons to attack U.S. territory' and would 'do everything possible to prevent a military escalation'. Cuba cut ties.",
         "BBC; AP; NPR; CBS, 28 Dec 2026"),
        (TEAL, "MARKETS SHRUGGED: OIL FELL, THE WON ROSE 5.5",
         "Brent fell 0.7% to $90.15 and WTI 1.3% to $79.89 after an early spike; Dow -0.11%, S&P 500 -0.16%, Nasdaq -0.38%. The won closed at 1,330.3. Kpler: Cuba imports about 35,000 bpd of crude, none since March.",
         "Reuters / CNBC; Yonhap; FNNews, 28-29 Dec 2026"),
        (AMBER, "DEFENSE: THE FILINGS WERE NOT ABOUT CUBA",
         "Hanwha Systems: a " + WON + "23.3bn LLM autonomous-combat AI project with KRIT, Hanwha Aerospace and KAIST, to May 2030 - 0.6% of 2025 revenue. Hyundai Rotem: a " + WON + "372.9bn K2 Marine Corps contract filed on 28 Dec.",
         "Hanwha newsroom; Hanwha Systems; DART 20261228800027, 29 Dec 2026"),
        (AMBER, "SPACE: A DECREE AND A LAUNCH DATE",
         "The cabinet added aerospace and quantum to the National Growth Fund's 14 industries (effective early Jan 2027; " + WON + "40tn fund in 2027). SpaceX USSF-494, a classified US Space Force Falcon 9, opens at 10:20 KST on 30 Dec.",
         "FSC / korea.kr; SpaceX; KEYT, 29 Dec 2026"),
        (GREY, "WHAT THE COMPANIES THEMSELVES DISCLOSED",
         "Spear: two corrections of existing supply contracts at 16:20, after the close - no new order. HVM: 28 Dec raised its 2026 revenue forecast to " + WON + "125.0bn. Nara Space: " + WON + "10.0bn K-SSA satellite contract with Hanwha Systems.",
         "DART; K-Stock Hub; Yonhap, 29 Dec 2026"),
    ]
    x0, x1 = 0.0, 0.995
    top = 0.992
    height = 0.158
    gap = 0.008
    for i, (colour, tag, body, src) in enumerate(rows):
        y = top - (i + 1) * height - i * gap
        ax.add_patch(FancyBboxPatch((x0, y), x1 - x0, height,
                                    boxstyle="round,pad=0.0,rounding_size=0.010",
                                    linewidth=0.8, edgecolor=LINE, facecolor=CARD, zorder=1))
        ax.add_patch(Rectangle((x0 + 0.008, y), 0.010, height, facecolor=colour,
                               edgecolor="none", zorder=2))
        ax.text(0.030, y + height - 0.015, tag, fontsize=6.8, color=colour,
                fontweight="bold", va="top", ha="left")
        wrapped = "\n".join(textwrap.wrap(body, width=112))
        ax.text(0.030, y + height - 0.050, wrapped, fontsize=5.8, color=INK,
                va="top", ha="left", linespacing=1.22)
        ax.text(0.030, y + 0.012, src, fontsize=5.5, color=MUTED, va="center",
                ha="left")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xticks([])
    ax.set_yticks([])
    bare(ax)
    panel_title(ax, "3", "What moved them: the strike, the decree, and the filings",
                "Read down the colour ladder: the further down, the less the company itself disclosed.")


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
            ax.text(value + xpos * 0.012, y, label, va="center", ha="left",
                    fontsize=7.2, color=INK, fontweight="bold")
        else:
            ax.text(value - xpos * 0.012, y, label, va="center", ha="right",
                    fontsize=7.2, color=INK_SOFT, fontweight="bold")
    ax.axvline(0, color=INK_SOFT, lw=0.8, zorder=4)
    ax.set_xlim(-xneg, xpos)
    ax.set_ylim(-0.7, n - 0.3)
    ax.set_yticks(ys)
    ax.set_yticklabels(labels, fontsize=7.8, color=INK)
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

    outer = spec.subgridspec(2, 1, height_ratios=[0.78, 1.22], hspace=0.62)
    ax_top = fig.add_subplot(outer[0])
    ax_bot = fig.add_subplot(outer[1])

    _flows_axis(ax_top,
                [("Retail", 5247.9), ("Foreigners", -4195.3),
                 ("Institutions", -918.1), ("Other corp.", -179.9)],
                xneg=6200, xpos=7400)
    ax_top.set_xticks([-5000, -2500, 0, 2500, 5000])
    ax_top.set_xticklabels([MINUS + "5,000", MINUS + "2,500", "0",
                            "2,500", "5,000"], fontsize=6.5)
    ax_top.set_yticklabels(["Retail", "Foreigners", "Institutions", "Other corp."],
                           fontsize=8.0, color=INK)
    ax_top.grid(axis="x", color=LINE, lw=0.5, zorder=0)
    ax_top.set_title("By investor, KOSPI cash market (" + WON + "bn)", loc="left",
                     fontsize=7.2, color=INK_SOFT, pad=4)
    ax_top.text(0.0, -0.42,
                "Institutions: investment trust " + PLUS + WON + "269.5bn, pension funds " + PLUS + WON + "246.0bn, private funds " + MINUS + WON + "378.4bn, financial investment " + MINUS + WON + "188.7bn.",
                transform=ax_top.transAxes, fontsize=6.2, color=INK_SOFT, va="top", ha="left")

    ax_bot.set_xlim(0, 1)
    ax_bot.set_ylim(0, 1)
    ax_bot.set_xticks([])
    ax_bot.set_yticks([])
    bare(ax_bot)
    ax_bot.set_title("What comes next", loc="left", fontsize=7.2, color=INK_SOFT, pad=4)
    lines = [
        ("30 Dec", "Final Seoul session of 2026 (KRX; 31 Dec holiday). SpaceX USSF-494 window opens 10:20 KST and runs four hours."),
        ("31 Dec", "Annual US equipment licences for Samsung's Xi'an, SK hynix's Wuxi and Dalian plants expire; no 2027 renewal public as of 29 Dec."),
        ("1 Jan 2027", "Export Controls Modernization Act of 2026 (S.6088) becomes law without Trump's signature (AP)."),
        ("Early Jan", "KDB Act enforcement decree takes effect: aerospace and quantum join the National Growth Fund."),
        ("4 Jan 2027", "First 2027 session; regular open at 10:00 KST (one hour late); Nextrade has no pre-market."),
    ]
    y = 0.98
    for date, body in lines:
        wrapped = textwrap.wrap(body, width=68)
        ax_bot.text(0.0, y, date, fontsize=6.2, color=ACCENT, fontweight="bold",
                    va="top", ha="left")
        ax_bot.text(0.235, y, "\n".join(wrapped), fontsize=6.2, color=INK, va="top",
                    ha="left", linespacing=1.4)
        y -= 0.17 if len(wrapped) <= 1 else 0.235

    panel_title(wrap, "4", "Flows: retail bought back " + WON + "5.25tn, and the dates ahead",
                "Korea Exchange main board 15:35 provisional table via Yonhap. Red: net buying. Grey: net selling.")


def main() -> Path:
    fig = plt.figure(figsize=(15.2, 13.9))
    gs = fig.add_gridspec(2, 2, left=0.070, right=0.952, top=0.802, bottom=0.180,
                          wspace=0.40, hspace=0.58, width_ratios=[1.0, 1.0])

    fig.text(0.070, 0.963,
             "The KOSPI rose 1.93% as a Cuba strike lifted defense and space stocks",
             fontsize=16.5, color=INK, fontweight="bold", va="top")
    fig.text(0.070, 0.925,
             "The KOSPI closed at 5,238.44 on 29 December, up 1.93%, on ex-dividend day. Retail bought " + WON + "5.25tn after Monday's tax selling;",
             fontsize=9.4, color=INK_SOFT, va="top")
    fig.text(0.070, 0.898,
             "foreigners sold " + WON + "4.20tn and institutions " + WON + "0.92tn. A US strike on Havana and a National Growth Fund decree lifted defense and space stocks.",
             fontsize=9.4, color=INK_SOFT, va="top")

    panel_sectors(fig.add_subplot(gs[0, 0]))
    panel_theme(fig.add_subplot(gs[0, 1]))
    panel_chain(fig.add_subplot(gs[1, 0]))
    panel_flows(fig, gs[1, 1])

    fig.text(0.070, 0.128,
             "Seoul, 29 Dec close: KOSPI 5,238.44 (" + PLUS + "1.93%), KOSDAQ 761.80 (" + PLUS + "3.27%), KOSPI 200 800.17 (" + PLUS + "1.94%), won " + WON + "1,330.3 (" + MINUS + "5.5). Hanwha Systems " + WON + "79,300 (" + PLUS + "13.12%),",
             fontsize=7.9, color=INK_SOFT, va="top")
    fig.text(0.070, 0.108,
             "Hanwha Aerospace " + WON + "777,000 (" + PLUS + "5.71%), Hyundai Rotem " + WON + "75,500 (" + PLUS + "6.49%), LIG D&A " + WON + "455,500 (" + PLUS + "6.18%), KAI " + WON + "113,500 (" + PLUS + "6.67%), Spear " + WON + "31,250 (" + PLUS + "22.07%), HVM " + WON + "88,400 (" + PLUS + "17.87%).",
             fontsize=7.9, color=INK_SOFT, va="top")
    fig.text(0.070, 0.088,
             "KOSPI trading value " + WON + "12.44tn, KOSDAQ " + WON + "8.29tn, Nextrade " + WON + "6.84tn. The strike was at 02:00 EST 28 Dec (16:00 KST, after Seoul's close). No Korean company disclosed a Cuba-related order.",
             fontsize=7.9, color=INK_SOFT, va="top")

    fig.text(0.070, 0.050,
             "Sources: Korea Exchange via Yonhap (29 Dec 2026, 15:34 and 15:35 KST), Daum Finance, MoneyToday, IT Chosun, WAISOD/WAEDGE, Hanwha Group and Hanwha Systems newsrooms, Hyundai Rotem, DART/KIND,",
             fontsize=6.8, color=MUTED, va="bottom")
    fig.text(0.070, 0.034,
             "Yonhap (defense, FX, National Growth Fund), FSC/korea.kr, SpaceX, KEYT, NextSpaceflight, White House (28 Dec 2026), CBS, BBC, AP, NPR, CNBC/Reuters, FNNews, K-Stock Hub, WhyStock. Not investment advice.",
             fontsize=6.8, color=MUTED, va="bottom")
    fig.text(0.070, 0.012,
             "Written after the 29 December 2026 Seoul close. Figures are the 29 December KRX close unless stated. No recommendation is made about any security named.",
             fontsize=6.8, color=MUTED, va="bottom")

    out = OUT / "korea-cuba-strike-defense-space-2026.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    return out


if __name__ == "__main__":
    print(main())
