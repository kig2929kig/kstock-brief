#!/usr/bin/env python3
"""Generate the infographic for the 28 December 2026 K-Stock Brief (#27).

Every figure below is one cited in the article or in a public primary
document. Seoul prices are the 28 December 2026 15:30 KST Korea Exchange
close. The article was written after that close.

  Panel 1 - 28 December close, KOSPI industry indices (KRX via FactStock
      and K-Value, 28 Dec 2026):
      Pharmaceuticals +2.89%, food & beverage +0.49%, insurance +0.09%,
      steel & metals -0.15%, chemicals -0.23%, finance -1.13%,
      transport & storage -2.05%, securities -2.71%, machinery -2.72%,
      transport equipment -2.73%, electrical & electronics -2.88%,
      construction -3.01%, medical & precision instruments -3.04%.
      KOSPI 5,139.09 (-107.34, -2.05%); KOSDAQ 737.70 (+0.47, +0.06%).
      Large caps (KRX via Yonhap, MoneyToday, Global Economic):
      Samsung Epis Holdings (0126Z0) 449,000 (+9.11%),
      Celltrion (068270) 222,000 (+4.72%),
      Samsung Biologics (207940) 1,464,000 (+2.66%),
      Samsung Electronics (005930) 178,700 (-2.72%),
      SK hynix (000660) 1,134,000 (-3.74%),
      Hyundai Motor (005380) 311,000 (-4.75%).

  Panel 2 - the genomics, CRO and organoid small caps (KRX close 28 Dec;
      K-Stock Hub / ORGO market data):
      Psomagen (950200) 5,230 (+29.78%, limit up), market cap KRW 100.6bn,
      turnover about KRW 11.9bn, 20-session gain +109.2% (27 Nov-28 Dec);
      Macrogen (038290) 24,800 (+27.44%), market cap KRW 268.9bn, 20-session
      +111.97%; Geninus (389030) 2,830 (+23.85%), market cap KRW 111.5bn,
      20-session +101.57%; Biotoxtech (086040) 4,235 (+29.91%, limit up),
      market cap KRW 67.6bn, 20-session +86.98%; MBD (498150) 9,000 (+27.30%),
      market cap KRW 129.1bn; DreamCIS (223250) 5,300 (+26.19%), market cap
      KRW 130.4bn.
      Korea Exchange market alerts: Geninus designated investment warning
      stock 23 Dec 2026; Psomagen and Macrogen designated investment warning
      stocks 29 Dec 2026 (after the 28 Dec close).

  Panel 3 - Merck and Moderna, intismeran autogene (V940, mRNA-4157):
      FDA accepted the BLA and granted priority review on 22 Dec 2026;
      PDUFA date 28 June 2027; not approved. Phase 3 INTerpath-001 data
      first presented at ESMO 2026 (23 Oct 2026) and published in NEJM:
      1,137 resected stage IIB-IV melanoma patients, 2:1; median follow-up
      24.6 months; RFS HR 0.58 (95% CI 0.45-0.75, p<0.0001) = 42% lower
      risk of recurrence or death; 24-month RFS 82.2% vs 70.0%; DMFS HR 0.62
      (0.45-0.85, p=0.0012) = 38% lower; 24-month DMFS 88.5% vs 80.2%;
      OS immature (HR 0.77, p=0.33). Trial: intismeran 1mg q3w up to 9 doses
      + pembrolizumab; median time to first intismeran dose 64 days.
      Up to 34 patient-specific neoantigens per dose, chosen from tumour and
      normal DNA sequencing.
      Psomagen: Moderna sequencing customer since April 2014, renewed in
      6- or 12-month terms, in place as of 30 Sept 2026; a company official
      told MoneyToday in Aug 2026 Moderna revenue is KRW 2-3bn a year (peak
      KRW 8-9bn) and that Psomagen cannot tell which programme its samples
      serve. Macrogen: 54.08% of Psomagen at 30 Sept 2026; names Moderna,
      AstraZeneca and NIH among major counterparties (Q3 report); 1-9M 2026
      revenue KRW 148.19bn, operating profit KRW 1.904bn. Biotoxtech:
      preclinical CRO, backlog KRW 59.9bn at end-Sept. No contract related to
      the vaccine was disclosed by any of them on 28 Dec.

  Panel 4 - 28 December investor flows, KRX main board 15:35 provisional
      table via Yonhap (in won 100m, converted to KRW bn):
      institutions +17,003.3 (= +1,700.3bn); foreigners +5,691.8
      (= +569.2bn); retail -21,698.6 (= -2,169.9bn); other corporations
      -807.9 (= -80.8bn). Institutions: financial investment +9,224.1,
      private funds +8,793.3, investment trust -696.2, pension funds etc.
      -72.3, insurance -111.2, bank -31.4, other financial -103.0.
      KOSDAQ: institutions +1,734.6 (= +173.5bn), foreigners +1,917.4
      (= +191.7bn), retail -3,500.8 (= -350.1bn), other corporations -131.3.
      Calendar: 29 Dec Macrogen online IR (10:00-12:00 KST, KIND
      20261228000250); 29 Dec ex-dividend day in Seoul; 1 Jan 2027 Export
      Controls Modernization Act of 2026 becomes law without signature (AP);
      11-14 Jan 2027 45th J.P. Morgan Healthcare Conference, San Francisco;
      28 Jun 2027 PDUFA date.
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
    rows = [
        ("Pharmaceuticals", 2.89, ACCENT),
        ("Food & beverage", 0.49, GREY),
        ("Insurance", 0.09, GREY),
        ("Steel & metals", -0.15, NAVY),
        ("Chemicals", -0.23, NAVY),
        ("Finance", -1.13, NAVY),
        ("Transport & storage", -2.05, NAVY),
        ("Securities", -2.71, NAVY),
        ("Machinery", -2.72, NAVY),
        ("Transport equipment", -2.73, NAVY),
        ("Electrical & electronics", -2.88, NAVY),
        ("Construction", -3.01, NAVY),
        ("Medical & precision", -3.04, NAVY),
    ]
    n = len(rows)
    for i, (name, value, colour) in enumerate(rows):
        y = n - 1 - i
        ax.barh(y, value, height=0.64, color=colour, alpha=0.90,
                edgecolor=PAPER, linewidth=0.6, zorder=3)
        if value >= 0:
            ax.text(value + 0.14, y, signed(value), va="center", ha="left",
                    fontsize=7.6, color=colour if colour == ACCENT else INK_SOFT,
                    fontweight="bold" if colour == ACCENT else "normal")
        else:
            ax.text(value - 0.14, y, signed(value), va="center", ha="right",
                    fontsize=7.4, color=INK_SOFT)
        ax.text(0.16 if value < 0 else -0.16, y, name, va="center",
                ha="left" if value < 0 else "right", fontsize=7.7,
                color=INK if colour == ACCENT else INK_SOFT,
                fontweight="bold" if colour == ACCENT else "normal")
    ax.axvline(0, color=INK_SOFT, lw=0.9, zorder=4)
    ax.set_xlim(-7.4, 6.2)
    ax.set_ylim(-0.75, n - 0.25)
    ax.set_yticks([])
    ax.set_xticks([-3, -2, -1, 0, 1, 2, 3])
    ax.set_xticklabels([MINUS + "3", MINUS + "2", MINUS + "1", "0",
                        "1", "2", "3%"], fontsize=7.6)
    ax.grid(axis="x", color=LINE, lw=0.55, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)
    ax.text(0.0, -0.085,
            "KOSPI sector indices, close-to-close, 28 Dec 2026. Pharmaceuticals was the only\n"
            "sector up more than 0.5% while the KOSPI fell 2.05% to 5,139.09. KOSDAQ closed\n"
            "737.70 (+0.06%). Big caps: Samsung Electronics " + MINUS + "2.72% (" + WON + "178,700),\n"
            "SK hynix " + MINUS + "3.74% (" + WON + "1,134,000), Hyundai Motor " + MINUS + "4.75% (" + WON + "311,000);\n"
            "Samsung Epis Holdings +9.11% (" + WON + "449,000), Celltrion +4.72% (" + WON + "222,000),\n"
            "Samsung Biologics +2.66% (" + WON + "1,464,000).",
            transform=ax.transAxes, fontsize=6.9, color=INK_SOFT, va="top", ha="left",
            linespacing=1.42)
    panel_title(ax, "1", "28 December: chips fell, pharmaceuticals stood alone",
                "Korea Exchange KOSPI industry indices, 28 December 2026, 15:30 KST close.")


def panel_theme(ax) -> None:
    rows = [
        ("Macrogen", 111.97, 27.44, WON + "24,800", WON + "268.9bn", "warning 29 Dec"),
        ("Psomagen", 109.20, 29.78, WON + "5,230", WON + "100.6bn", "warning 29 Dec"),
        ("Geninus", 101.57, 23.85, WON + "2,830", WON + "111.5bn", "warning 23 Dec"),
        ("Biotoxtech", 86.98, 29.91, WON + "4,235", WON + "67.6bn", "52-wk high"),
        ("MBD", None, 27.30, WON + "9,000", WON + "129.1bn", "organoids"),
        ("DreamCIS", None, 26.19, WON + "5,300", WON + "130.4bn", "clinical CRO"),
    ]
    n = len(rows)
    for i, (name, twenty, day, close, mcap, tag) in enumerate(rows):
        y = n - 1 - i
        if twenty is not None:
            ax.barh(y + 0.19, twenty, height=0.32, color=NAVY, alpha=0.88,
                    edgecolor=PAPER, linewidth=0.6, zorder=3)
            ax.text(twenty + 1.6, y + 0.19, PLUS + f"{twenty:.2f}%", va="center",
                    ha="left", fontsize=7.4, color=NAVY, fontweight="bold")
        ax.barh(y - 0.19, day, height=0.32, color=ACCENT, alpha=0.90,
                edgecolor=PAPER, linewidth=0.6, zorder=3)
        ax.text(day + 1.6, y - 0.19, PLUS + f"{day:.2f}%", va="center",
                ha="left", fontsize=7.4, color=ACCENT, fontweight="bold")
        ax.text(-2.0, y, name, va="center", ha="right", fontsize=8.0,
                color=INK, fontweight="bold")
        ax.text(142.0, y, close, va="center", ha="right",
                fontsize=7.0, color=INK_SOFT)
        ax.text(152.0, y, mcap, va="center", ha="left",
                fontsize=7.0, color=INK_SOFT)
        ax.text(228.0, y, tag, va="center", ha="left", fontsize=6.4,
                color=ACCENT if "warning" in tag else MUTED,
                fontweight="bold" if "warning" in tag else "normal")
    ax.set_xlim(-27.0, 300.0)
    ax.set_ylim(-0.75, n - 0.25)
    ax.set_yticks([])
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.set_xticklabels(["0", "25", "50", "75", "100%"], fontsize=7.6)
    ax.grid(axis="x", color=LINE, lw=0.55, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)
    ax.text(0.0, -0.085,
            "Dark: 20-session close-to-close change, 27 Nov-28 Dec 2026. Red: 28 Dec change.\n"
            "No 20-session figure is shown for MBD and DreamCIS. Close and market value are\n"
            "28 Dec. MBD rose to KRW 9,000, 1.1% below its 52-week high; DreamCIS is 38.7%\n"
            "below its high. KRX investment-warning designation: Geninus from 23 Dec;\n"
            "Psomagen and Macrogen from 29 Dec, after the 28 Dec close.",
            transform=ax.transAxes, fontsize=6.9, color=INK_SOFT, va="top", ha="left",
            linespacing=1.42)
    panel_title(ax, "2", "Six small caps: four up more than 80% in 20 sessions",
                "KOSDAQ close 28 December 2026; 20-session changes from K-Stock Hub.")


def panel_chain(ax) -> None:
    rows = [
        (ACCENT, "NOT APPROVED - FDA DECISION DUE 28 JUNE 2027",
         "FDA accepted the BLA for intismeran autogene plus KEYTRUDA and granted priority review on 22 Dec 2026. This is a filing, not an approval.",
         "Merck and Moderna release, 22 Dec 2026; PDUFA date 28 June 2027"),
        (NAVY, "THE 42% FIGURE IS FROM OCTOBER, NOT THIS WEEK",
         "Phase 3 INTerpath-001, ESMO 23 Oct 2026: 1,137 patients; recurrence or death 42% lower (HR 0.58); 24-month RFS 82.2% vs 70.0%; OS immature (HR 0.77).",
         "Merck release, 22 Dec 2026; ESMO 2026 / NEJM; Healio, 23 Oct 2026; OncLive, 22 Dec 2026"),
        (TEAL, "WHAT EVERY DOSE NEEDS FIRST: SEQUENCING",
         "Tumour and normal DNA are sequenced to pick up to 34 patient-specific neoantigens; one mRNA batch per patient. Median time to first dose in the trial: 64 days.",
         "Merck and Moderna release; OncLive, 22-23 Dec 2026"),
        (AMBER, "PSOMAGEN (950200): A REAL MODERNA SUPPLIER, SMALL INVOICE",
         "Moderna sequencing customer since Apr 2014. Company official, Aug 2026: Moderna revenue " + WON + "2-3bn a year, down from " + WON + "8-9bn; it cannot tell which programme its samples serve.",
         "MoneyToday, 23 Aug 2026; Psomagen Q3 report, 13 Nov 2026; DART contract filings"),
        (AMBER, "MACROGEN (038290): PARENT OF PSOMAGEN, ITS OWN NGS BUSINESS",
         "Holds 54.08% of Psomagen; names Moderna, AstraZeneca and NIH as major counterparties. 1-9M 2026 revenue " + WON + "148.2bn, operating profit " + WON + "1.9bn. IR 29 Dec.",
         "Asiae, 28 Dec 2026; Macrogen Q3 report; DART / KIND 20261228000250"),
        (GREY, "EVERYONE ELSE: SECTOR THEME, NO VACCINE CONTRACT DISCLOSED",
         "Biotoxtech: preclinical CRO, backlog " + WON + "59.9bn. Geninus: cancer genomics. MBD: organoids. DreamCIS: clinical CRO. None disclosed a vaccine contract on 28 Dec.",
         "MoneyToday, 24 Dec 2026; Asiae, 22 Dec 2026; K-Stock Hub, 28 Dec 2026"),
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
        wrapped = "\n".join(textwrap.wrap(body, width=108))
        ax.text(0.030, y + height - 0.048, wrapped, fontsize=5.9, color=INK,
                va="top", ha="left", linespacing=1.22)
        ax.text(0.030, y + 0.014, src, fontsize=5.5, color=MUTED, va="center",
                ha="left")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xticks([])
    ax.set_yticks([])
    bare(ax)
    panel_title(ax, "3", "The chain: a vaccine filing, sequencing, and Korean names",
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
            ax.text(value + xpos * 0.012, y, label, va="center", ha="left",
                    fontsize=7.2, color=INK, fontweight="bold")
        else:
            ax.text(value - xpos * 0.012, y, label, va="center", ha="right",
                    fontsize=7.2, color=INK_SOFT, fontweight="bold")
    ax.axvline(0, color=INK_SOFT, lw=0.8, zorder=4)
    ax.set_xlim(-xneg, xpos)
    ax.set_ylim(-0.7, n - 0.3)
    ax.set_yticks(ys)
    ax.set_yticklabels(labels, fontsize=7.5, color=INK)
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
                [("Institutions", 1700.3), ("Foreigners", 569.2),
                 ("Retail", -2169.9), ("Other corp.", -80.8)],
                xneg=2700, xpos=3200)
    ax_top.set_xticks([-2000, -1000, 0, 1000, 2000])
    ax_top.set_xticklabels([MINUS + "2,000", MINUS + "1,000", "0",
                            "1,000", "2,000"], fontsize=6.5)
    ax_top.set_yticklabels(["Institutions", "Foreigners", "Retail", "Other corp."],
                           fontsize=8.0, color=INK)
    ax_top.grid(axis="x", color=LINE, lw=0.5, zorder=0)
    ax_top.set_title("By investor, KOSPI cash market (" + WON + "bn)", loc="left",
                     fontsize=7.2, color=INK_SOFT, pad=4)
    ax_top.text(0.0, -0.42,
                "Institutions: financial investment " + PLUS + WON + "922.4bn, private funds " + PLUS + WON + "879.3bn. "
                "KOSDAQ: foreigners " + PLUS + WON + "191.7bn, institutions " + PLUS + WON + "173.5bn.",
                transform=ax_top.transAxes, fontsize=6.2, color=INK_SOFT, va="top", ha="left")

    ax_bot.set_xlim(0, 1)
    ax_bot.set_ylim(0, 1)
    ax_bot.set_xticks([])
    ax_bot.set_yticks([])
    bare(ax_bot)
    ax_bot.set_title("What comes next", loc="left", fontsize=7.2, color=INK_SOFT, pad=4)
    lines = [
        ("29 Dec", "Seoul ex-dividend day. Macrogen online IR 10:00-12:00 KST. KRX investment warnings for Psomagen and Macrogen take effect."),
        ("1 Jan 2027", "Export Controls Modernization Act of 2026 becomes law without Trump's signature (AP)."),
        ("11-14 Jan", "45th J.P. Morgan Healthcare Conference, San Francisco. 11 Jan: Greg Brockman (OpenAI) keynote; Moderna 2:15 pm PT."),
        ("12-14 Jan", "12 Jan: Samsung Biologics 3:00 pm PT and Celltrion, Grand Ballroom. 13 Jan: AI track; Nvidia, Google, Oracle. 14 Jan: Hanmi, SK Biopharm, Lotte Biologics."),
        ("28 Jun 2027", "FDA PDUFA date for intismeran autogene plus KEYTRUDA in resected stage IIB-IV melanoma."),
    ]
    y = 0.98
    for date, body in lines:
        wrapped = textwrap.wrap(body, width=68)
        ax_bot.text(0.0, y, date, fontsize=6.2, color=ACCENT, fontweight="bold",
                    va="top", ha="left")
        ax_bot.text(0.235, y, "\n".join(wrapped), fontsize=6.2, color=INK, va="top",
                    ha="left", linespacing=1.4)
        y -= 0.17 if len(wrapped) <= 1 else 0.235

    panel_title(wrap, "4", "Flows: retail sold, institutions bought, and the dates ahead",
                "Korea Exchange main board 15:35 provisional table via Yonhap. Red: net buying. Grey: net selling.")


def main() -> Path:
    fig = plt.figure(figsize=(15.2, 13.9))
    gs = fig.add_gridspec(2, 2, left=0.070, right=0.952, top=0.802, bottom=0.180,
                          wspace=0.40, hspace=0.58, width_ratios=[1.0, 1.0])

    fig.text(0.070, 0.963,
             "The KOSPI fell 2.05% on chip controls. Genome stocks hit limit up",
             fontsize=16.5, color=INK, fontweight="bold", va="top")
    fig.text(0.070, 0.925,
             "The KOSPI closed at 5,139.09 on 28 December, down 2.05%, as the US Export Controls Modernization Act of 2026 "
             "neared automatic enactment. Retail sold " + WON + "2.17tn;",
             fontsize=9.4, color=INK_SOFT, va="top")
    fig.text(0.070, 0.898,
             "institutions bought " + WON + "1.70tn. Pharmaceuticals rose 2.89%, and DNA-sequencing small caps rose 24-30% "
             "ahead of J.P. Morgan Healthcare Conference in January.",
             fontsize=9.4, color=INK_SOFT, va="top")

    panel_sectors(fig.add_subplot(gs[0, 0]))
    panel_theme(fig.add_subplot(gs[0, 1]))
    panel_chain(fig.add_subplot(gs[1, 0]))
    panel_flows(fig, gs[1, 1])

    fig.text(0.070, 0.128,
             "Seoul, 28 Dec close: KOSPI 5,139.09 (" + MINUS + "2.05%), KOSDAQ 737.70 (" + PLUS + "0.06%), won " + WON + "1,335.8 (" + PLUS + "1.7). "
             "Psomagen " + WON + "5,230 (" + PLUS + "29.78%, limit up), Macrogen " + WON + "24,800 (" + PLUS + "27.44%), "
             "Biotoxtech " + WON + "4,235 (" + PLUS + "29.91%, limit up), Geninus " + WON + "2,830 (" + PLUS + "23.85%).",
             fontsize=7.9, color=INK_SOFT, va="top")
    fig.text(0.070, 0.108,
             "Merck and Moderna said on 22 Dec the FDA accepted their BLA for intismeran autogene plus KEYTRUDA and granted priority review; "
             "decision due 28 June 2027. The 42% figure was first presented at ESMO on 23 Oct 2026.",
             fontsize=7.9, color=INK_SOFT, va="top")
    fig.text(0.070, 0.088,
             "KOSPI trading value " + WON + "12.96tn, KOSDAQ " + WON + "6.64tn, Nextrade " + WON + "6.81tn. "
             "No company in this chart disclosed a vaccine-related contract on 28 December.",
             fontsize=7.9, color=INK_SOFT, va="top")

    fig.text(0.070, 0.050,
             "Sources: Korea Exchange via Yonhap (28 Dec 2026, 15:35 and 15:45 tables), MoneyToday, FactStock, K-Value, AP, NBC News, CNBC, Merck & Co. (22 Dec 2026), "
             "Healio, OncLive, NEJM/ESMO 2026, MoneyToday (23 Aug and 24 Dec 2026), Asiae (22 and 28 Dec 2026),",
             fontsize=6.8, color=MUTED, va="bottom")
    fig.text(0.070, 0.034,
             "K-Stock Hub, ORGO, DART/KIND, J.P. Morgan (2027 conference page), DailyPharm, Yonhap. "
             "Not investment advice. No recommendation is made about any security named.",
             fontsize=6.8, color=MUTED, va="bottom")
    fig.text(0.070, 0.012,
             "Written after the 28 December 2026 Seoul close. Figures are the 28 December KRX close unless stated.",
             fontsize=6.8, color=MUTED, va="bottom")

    out = OUT / "korea-genome-cancer-vaccine-jpm-2026.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    return out


if __name__ == "__main__":
    print(main())
