#!/usr/bin/env python3
"""Generate the infographic for the 29 December 2026 K-Stock Brief (#29).

Every figure below is one cited in the article or in a public primary
document. Seoul prices are the 29 December 2026 15:30 KST Korea Exchange
close. The article was written after that close.

  Panel 1 - 29 December close, WAISOD 39-industry returns (market-cap
      weighted, dividends excluded): renewable energy +15.60% (14 of 15
      names), aerospace & defence +7.16% (24/25), chemicals +4.95%
      (150/152), machinery/heavy equipment/rail/ships +4.92% (250/254),
      telecom & networking +4.63% (60/61); bottom: other education
      services -2.30%, beverages -2.08%, leisure goods -1.37%, household
      goods -1.09%, building materials -0.65%. 33 of 39 industries rose.
      KOSPI sector indices: construction +4.67% (SK Eternix and Kumyang
      Green Power sit in construction), machinery & equipment +3.96%,
      chemicals +3.19%, transport equipment +3.18%, securities +2.42%,
      electrical & electronics +2.14%; non-metallic minerals -1.98%,
      medical & precision -1.59%. KOSPI 5,238.44 (+1.93%), KOSDAQ 761.80
      (+3.27%). Themes: battery +4.27% (139 up, 21 down), renewables
      +3.39% (102 up, 21 down).

  Panel 2 - 29 December solar and ESS/battery names (KRX regular close
      via Etoday, WhyStock, Yonhap):
      Seojin System (178320) 35,150 +29.94%, market value KRW 2.24tn;
      HD Hyundai Energy Solutions (322000) 109,200 +26.98%, 1.22tn;
      Hanwha Solutions (009830) 27,200 +19.82%, 6.12tn;
      OCI Holdings (010060) 234,000 +17.82%, 4.35tn;
      Ecopro Materials (450080) 33,650 +13.49%, 2.38tn;
      SK Eternix (475150) 37,300 +13.20%, 1.27tn;
      Samsung SDI (006400) 470,500 +11.89%, 36.35tn;
      L&F (066970) 73,800 +10.31%, 3.00tn;
      Kumyang Green Power (282720) 9,460 +8.49%, 0.11tn;
      Ecopro BM (247540) 104,400 +7.85%, 11.25tn;
      Ecopro (086520) 73,600 +7.60%, 9.99tn;
      LG Energy Solution (373220) 354,500 +3.65%, 82.95tn.

  Panel 3 - the dated facts behind the moves:
      MIIT national industry and informatisation work conference,
      Beijing, 25-26 Dec 2026; readout 26 Dec (Yonhap 27 Dec): ten tasks
      for 2027; task 9 "comprehensively rectify disorderly and irrational
      competition; do a good job in the capacity regulation of solar PV
      and lithium batteries". No quota, target or timetable.
      MOF/SAT Announcement No. 2 of 2026 (8 Jan 2026): PV export VAT
      rebate cancelled 1 Apr 2026; battery rebates 9% -> 6% from 1 Apr
      2026 and zero for exports declared from 1 Jan 2027 (22 codes,
      lithium-ion accumulators included).
      Mandatory national standards from 1 Jan 2027 (polysilicon energy
      use; module and inverter efficiency); SMM sees about half of
      polysilicon capacity phased out.
      NEA: Jan-Oct 2026 solar additions 123.69GW, -51.09% YoY (252.87GW);
      19 of 22 mainland-listed PV-chain companies loss-making Jan-Sep
      2026 (Yicai); polysilicon spot RMB 36.0/kg (Mysteel, 28 Dec) vs a
      RMB 42.8/kg production cost (Mysteel, 18 Dec).
      Korea, 29 Dec: climate ministry and KEPCO +113 154kV substations by
      2030 (20 planned, 59 accelerated, 34 new) for about 12.2GW more
      renewables; 6.8GW of 7.9GW early-connection requests brought
      forward; cabinet passed a 25-staff solar deployment task force,
      effective 31 Dec.
      Filings on 29 Dec: none from HD Hyundai Energy, OCI, SK Eternix,
      Samsung SDI, LG Energy Solution or Ecopro BM; Hanwha Solutions an
      asset-sale clarification; Seojin a guarantee correction; Kumyang a
      contract correction.

  Panel 4 - 29 December investor flows, KRX main board 15:35 provisional
      table via Yonhap (KRW bn): retail +5,247.9; foreigners -4,195.3;
      institutions -918.1; other corporations -179.9. Dates ahead:
      30 Dec final 2026 session; 31 Dec ministry reorganisation takes
      effect and the Fed's December minutes are due; 1 Jan 2027 China's
      battery export VAT rebate zero, three PV standards, Korea's
      renewable contract market and connection reform, S.6088; late
      January fourth-quarter results; 1 Apr 2027 China's 2% solar-cell
      consumption tax.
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


def panel_industries(ax) -> None:
    rows = [
        ("Renewable energy", 15.60, ACCENT),
        ("Aerospace & defence", 7.16, NAVY),
        ("Chemicals", 4.95, NAVY),
        ("Machinery, heavy equip., rail, ships", 4.92, NAVY),
        ("Telecom & networking", 4.63, NAVY),
        ("Household goods", -1.09, GREY),
        ("Leisure goods", -1.37, GREY),
        ("Beverages", -2.08, GREY),
        ("Other education services", -2.30, GREY),
    ]
    n = len(rows)
    for i, (name, value, colour) in enumerate(rows):
        y = n - 1 - i
        ax.barh(y, value, height=0.66, color=colour, alpha=0.92,
                edgecolor=PAPER, linewidth=0.6, zorder=3)
        if value >= 0:
            ax.text(-0.35, y, name, va="center", ha="right", fontsize=7.7,
                    color=INK if colour == ACCENT else INK_SOFT,
                    fontweight="bold" if colour == ACCENT else "normal")
            ax.text(value + 0.25, y, signed(value), va="center", ha="left",
                    fontsize=7.8, color=colour if colour == ACCENT else INK_SOFT,
                    fontweight="bold" if colour == ACCENT else "normal")
        else:
            ax.text(value - 0.3, y, signed(value), va="center", ha="right",
                    fontsize=7.6, color=INK_SOFT)
            ax.text(0.3, y, name, va="center", ha="left", fontsize=7.7,
                    color=INK_SOFT)
    ax.axvline(0, color=INK_SOFT, lw=0.9, zorder=4)
    ax.tick_params(axis="both", length=0)
    ax.set_xlim(-13.0, 20.8)
    ax.set_ylim(-0.7, n - 0.3)
    ax.set_yticks([])
    ax.set_xticks([-2, 0, 2, 4, 6, 8, 10, 12, 14, 16])
    ax.set_xticklabels([MINUS + "2", "0", "2", "4", "6", "8", "10", "12", "14", "16%"],
                       fontsize=7.2)
    ax.grid(axis="x", color=LINE, lw=0.55, zorder=0)
    bare(ax)
    ax.text(0.0, -0.075,
            "WAISOD 39-industry returns, 29 Dec 2026 close, market-cap weighted, dividends excluded. 33 of 39\n"
            "industries rose; building materials (-0.65%) and the four worst above are the six that fell.\n"
            "KOSPI sector indices: construction +4.67% (SK Eternix and Kumyang Green Power are classified\n"
            "there), machinery +3.96%, chemicals +3.19%, transport equipment +3.18%, electrical & electronics\n"
            "+2.14%; non-metallic minerals -1.98%. KOSPI 5,238.44 (+1.93%), KOSDAQ 761.80 (+3.27%).\n"
            "Themes: battery +4.27% (139 up, 21 down), renewables +3.39% (102 up, 21 down).",
            transform=ax.transAxes, fontsize=6.9, color=INK_SOFT, va="top", ha="left",
            linespacing=1.42)
    panel_title(ax, "1", "Renewable energy was the day's top industry: +15.60%",
                "WAISOD (WAEDGE) industry returns, 29 December 2026 close; KOSPI and KOSDAQ via the Korea Exchange.")


def panel_theme(ax) -> None:
    rows = [
        ("Seojin System", 29.94, WON + "35,150", WON + "2.24tn", "178320", "battery"),
        ("HD Hyundai Energy", 26.98, WON + "109,200", WON + "1.22tn", "322000", "solar"),
        ("Hanwha Solutions", 19.82, WON + "27,200", WON + "6.12tn", "009830", "solar"),
        ("OCI Holdings", 17.82, WON + "234,000", WON + "4.35tn", "010060", "solar"),
        ("Ecopro Materials", 13.49, WON + "33,650", WON + "2.38tn", "450080", "battery"),
        ("SK Eternix", 13.20, WON + "37,300", WON + "1.27tn", "475150", "solar"),
        ("Samsung SDI", 11.89, WON + "470,500", WON + "36.35tn", "006400", "battery"),
        ("L&F", 10.31, WON + "73,800", WON + "3.00tn", "066970", "battery"),
        ("Kumyang Green Power", 8.49, WON + "9,460", WON + "0.11tn", "282720", "solar"),
        ("Ecopro BM", 7.85, WON + "104,400", WON + "11.25tn", "247540", "battery"),
        ("Ecopro", 7.60, WON + "73,600", WON + "9.99tn", "086520", "battery"),
        ("LG Energy Solution", 3.65, WON + "354,500", WON + "82.95tn", "373220", "battery"),
    ]
    n = len(rows)
    for i, (name, change, close, mcap, code, group) in enumerate(rows):
        y = n - 1 - i
        colour = ACCENT if group == "solar" else NAVY
        ax.barh(y, change, height=0.64, color=colour, alpha=0.90,
                edgecolor=PAPER, linewidth=0.6, zorder=3)
        ax.text(change + 0.8, y, PLUS + f"{change:.2f}%", va="center", ha="left",
                fontsize=7.4, color=colour, fontweight="bold")
        ax.text(-1.5, y, name, va="center", ha="right", fontsize=7.8,
                color=INK, fontweight="bold")
        ax.text(60.0, y, close, va="center", ha="right", fontsize=7.0,
                color=INK_SOFT)
        ax.text(62.0, y, mcap, va="center", ha="left", fontsize=7.0,
                color=INK_SOFT)
        ax.text(79.0, y, code, va="center", ha="left", fontsize=6.4,
                color=MUTED)
    ax.axvline(0, color=INK_SOFT, lw=0.9, zorder=4)
    ax.set_xlim(-38.0, 95.0)
    ax.set_ylim(-0.75, n - 0.25)
    ax.set_yticks([])
    ax.set_xticks([0, 10, 20, 30])
    ax.set_xticklabels(["0", "10", "20", "30%"], fontsize=7.6)
    ax.set_xticks(range(0, 31, 5), minor=True)
    ax.grid(axis="x", which="major", color=LINE, lw=0.55, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)
    ax.text(0.0, -0.075,
            "29 Dec 2026 close-to-close change. Red: solar and renewable developers. Dark: battery and ESS.\n"
            "Close, market value and code at 29 Dec. Turnover (KRX): Seojin " + WON + "234.6bn (7.3x its 20-day average),\n"
            "HD Hyundai Energy " + WON + "108.5bn (8.8x), Hanwha Solutions " + WON + "291.5bn (8.0x on a KIS count),\n"
            "OCI " + WON + "115.2bn, Samsung SDI " + WON + "393.2bn, LG Energy Solution " + WON + "70.8bn. Dailian printed\n"
            "SK Eternix +16.39% and Kumyang +14.45%, which were not the regular-session closes (KRX: +13.20%,\n"
            "+8.49%); after-market quotes of " + WON + "37,400 and " + WON + "9,680 are not KRX closes either.",
            transform=ax.transAxes, fontsize=6.9, color=INK_SOFT, va="top", ha="left",
            linespacing=1.42)
    panel_title(ax, "2", "Solar and ESS names: twelve stocks from +3.65% to +29.94%",
                "KOSPI and KOSDAQ regular-session close, 29 December 2026, 15:30 KST (KRX via Etoday, WhyStock, Yonhap).")


def panel_chain(ax) -> None:
    rows = [
        (ACCENT, "CHINA'S MIIT: A 2027 PRIORITY, NOT A QUOTA",
         "MIIT's 25-26 Dec conference set ten tasks for 2027. Task 9: rectify 'disorderly and irrational competition' and regulate solar PV and lithium-battery capacity. No quota, target or date was published.",
         "MIIT; Bloomberg; Yicai; SMM; IBTimes, 26-28 Dec 2026"),
        (NAVY, "THE HARD RULES: BATTERY REBATE TO ZERO FROM 1 JANUARY 2027",
         "MOF/SAT Announcement No. 2 of 2026 (8 Jan): PV export VAT rebate ended 1 Apr 2026; battery rebates went 9% to 6% in April and to zero for exports declared from 1 Jan 2027. 22 codes.",
         "MOF/SAT; Xinhua; Caixin; SMM; CITIC Securities, 9-12 Jan 2026"),
        (NAVY, "ALSO FROM 1 JAN 2027: THREE MANDATORY ENERGY STANDARDS",
         "From 1 Jan 2027, mandatory standards limit polysilicon energy use and module and inverter efficiency; sub-level-3 capacity may not produce or sell. SMM sees about half of polysilicon capacity out.",
         "MIIT standards; SMM, 29 Dec 2026; MoneyToday, 28 Dec 2026"),
        (AMBER, "CHINA'S DEMAND: SOLAR ADDITIONS DOWN 51%",
         "NEA: 123.69GW of solar added in Jan-Oct, down 51.09% from 252.87GW. 19 of 22 listed PV-chain companies lost money in Jan-Sep. Polysilicon spot RMB 36.0/kg vs a cost of RMB 42.8/kg.",
         "NEA, 25 Nov 2026; Yicai, 28 Dec 2026; Mysteel, 18 and 29 Dec 2026"),
        (AMBER, "KOREA: 113 SUBSTATIONS AND A SOLAR TASK FORCE",
         "Ministry and KEPCO, 29 Dec: +113 154kV substations by 2030, adding about 12.2GW of renewable capacity; 6.8GW of queued projects connect sooner. A 25-staff solar task force starts 31 Dec.",
         "Ministry of Climate, Energy and Environment; KEPCO; MOIS, 29 Dec 2026"),
        (GREY, "WHAT THE COMPANIES FILED ON 29 DECEMBER",
         "No filing from HD Hyundai Energy, OCI, SK Eternix, Samsung SDI, LGES or Ecopro BM. Hanwha Solutions filed an asset-sale clarification; Seojin a guarantee correction; Kumyang a contract correction.",
         "DART company search (dart.fss.or.kr), 29 Dec 2026"),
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
        ax.text(0.030, y + height - 0.015, tag, fontsize=6.7, color=colour,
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
    panel_title(ax, "3", "What moved them: a 2027 priority, two hard rules, a grid plan",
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
        ("30 Dec", "Final Seoul session of 2026 (KRX; 31 Dec holiday); year-end window-dressing and tax flows."),
        ("31 Dec", "Ministry reorganisation takes effect: solar task force live. The Fed's December minutes are due (US 30 Dec)."),
        ("1 Jan 2027", "China's battery export VAT rebate is zero by export date; three PV standards; Korea's renewable contract market starts."),
        ("Late Jan", "Fourth-quarter results: Samsung SDI (iM: OP " + WON + "227bn, ESS " + WON + "191.7bn), LGES, Hanwha, OCI, HD."),
        ("1 Apr 2027", "China's 2% consumption tax on solar cells begins; battery consumption tax rises to 4% in Sep 2027."),
    ]
    y = 0.98
    for date, body in lines:
        wrapped = textwrap.wrap(body, width=68)
        ax_bot.text(0.0, y, date, fontsize=6.2, color=ACCENT, fontweight="bold",
                    va="top", ha="left")
        ax_bot.text(0.235, y, "\n".join(wrapped), fontsize=6.2, color=INK, va="top",
                    ha="left", linespacing=1.4)
        y -= 0.17 if len(wrapped) <= 1 else 0.235

    panel_title(wrap, "4", "Flows: the same ex-dividend session, and the dates ahead",
                "Korea Exchange main board 15:35 provisional table via Yonhap. Red: net buying. Grey: net selling.")


def main() -> Path:
    fig = plt.figure(figsize=(15.2, 13.9))
    gs = fig.add_gridspec(2, 2, left=0.070, right=0.952, top=0.802, bottom=0.180,
                          wspace=0.40, hspace=0.58, width_ratios=[1.0, 1.0])

    fig.text(0.070, 0.963,
             "China vows to control solar capacity. Seoul's solar and ESS names jump 30%",
             fontsize=16.5, color=INK, fontweight="bold", va="top")
    fig.text(0.070, 0.925,
             "HD Hyundai Energy Solutions closed at " + WON + "109,200 (+26.98%) and Hanwha Solutions at " + WON + "27,200 (+19.82%) on 29 December;",
             fontsize=9.4, color=INK_SOFT, va="top")
    fig.text(0.070, 0.898,
             "Seojin System hit the 30% limit. The climate ministry and KEPCO set out 113 new 154kV substations by 2030; China named solar and battery capacity control a 2027 task.",
             fontsize=9.4, color=INK_SOFT, va="top")

    panel_industries(fig.add_subplot(gs[0, 0]))
    panel_theme(fig.add_subplot(gs[0, 1]))
    panel_chain(fig.add_subplot(gs[1, 0]))
    panel_flows(fig, gs[1, 1])

    fig.text(0.070, 0.128,
             "Seoul, 29 Dec close: KOSPI 5,238.44 (" + PLUS + "1.93%), KOSDAQ 761.80 (" + PLUS + "3.27%), KOSPI 200 800.17 (" + PLUS + "1.94%), won " + WON + "1,330.3 (" + MINUS + "5.5). Seojin System " + WON + "35,150 (" + PLUS + "29.94%),",
             fontsize=7.9, color=INK_SOFT, va="top")
    fig.text(0.070, 0.108,
             "HD Hyundai Energy Solutions " + WON + "109,200 (" + PLUS + "26.98%), Hanwha Solutions " + WON + "27,200 (" + PLUS + "19.82%), OCI Holdings " + WON + "234,000 (" + PLUS + "17.82%), SK Eternix " + WON + "37,300 (" + PLUS + "13.20%), Samsung SDI " + WON + "470,500 (" + PLUS + "11.89%).",
             fontsize=7.9, color=INK_SOFT, va="top")
    fig.text(0.070, 0.088,
             "Hanwha Solutions' only filing on 29 Dec was an asset-sale clarification, not a solar order. MIIT named capacity control of solar PV and lithium batteries as a 2027 task on 26 Dec, with no numerical target or timetable.",
             fontsize=7.9, color=INK_SOFT, va="top")

    fig.text(0.070, 0.050,
             "Sources: Korea Exchange via Yonhap/Etoday, Daum Finance, WAISOD/WAEDGE, Whystock, K-Stock Hub, MIIT, MOF/SAT (Announcement 2026 No. 2), NEA, Yicai, SMM, Mysteel,",
             fontsize=6.8, color=MUTED, va="bottom")
    fig.text(0.070, 0.034,
             "Ministry of Climate, Energy and Environment, KEPCO, MOIS, DART, TheElec, iM Securities via FNNews, SK Securities via Etoday, Yonhap, MoneyToday, Bloomberg. Not investment advice.",
             fontsize=6.8, color=MUTED, va="bottom")
    fig.text(0.070, 0.012,
             "Written after the 29 December 2026 Seoul close. Figures are the 29 December KRX close unless stated. No recommendation is made about any security named.",
             fontsize=6.8, color=MUTED, va="bottom")

    out = OUT / "korea-solar-ess-china-capacity-2026.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    return out


if __name__ == "__main__":
    print(main())
