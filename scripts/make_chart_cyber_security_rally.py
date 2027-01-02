#!/usr/bin/env python3
"""Generate the infographic for K-Stock Brief #33 (2 January 2027).

Korea's cyber-security stocks: AhnLab 6x, Genians 5x in 2026, and the 94x
earnings test after Alphabet's 29 December 2026 8-K.

  Panel 1 - The trigger: 2026 share-price gains (Electronic Times, 29 Dec
      close: AhnLab 6.3x from KRW60,100 to KRW379,500; Genians 4.2x; AXGATE
      3.6x; PIOLINK 3.1x; RaonSecure 2.85x; IGLOO, Fasoo AI, Dream Security
      more than 2x; ENKI WhiteHat IPO 11 Dec at KRW16,500 to KRW109,500 on
      29 Dec, 6.6x, and KRW115,400 on 30 Dec). 30 December moves: Genians
      91,400 (+17.94%, intraday limit-up 100,700), AhnLab 383,000 (+0.92%),
      ENKI 115,400 (+5.39%), Fasoo AI 13,400 (+10.11%), RaonSecure 28,050
      (+8.09%), Dream Security 3,965 (+6.31%), AXGATE 26,850 (-1.10%),
      PIOLINK 25,600 (-6.06%). KOSDAQ 779.11 (+2.27%), KOSPI 5,177.80
      (-1.16%). Alphabet 8-K filed 29 Dec 2026, incident 24-25 Dec;
      Gemini 4 Hydrogen and Gemini 4 Carbon code copies.
  Panel 2 - The breach year: reports 307 (2024), 447 (2025), 1,508 (Jan-Nov
      2026); monthly Aug 112, Sep 175, Oct 233, Nov 487; private 1,153
      (970 hacking), public 355. Financial: 37 firms / 40 incidents /
      ~473,000 records (30 Sep-3 Nov); banks breached 10 by 18 Dec; Samsung
      Electronics 1,625 records (6-8 Dec, ~53h); December 29 finance and
      payment firms; financial hacks 80 vs 21 in 2025.
  Panel 3 - The rulebook from 1 January 2027: Privacy Act fine cap 10% of
      revenue (in force 11 Sep 2026; ISMS-P mandatory from 1 Jul 2027);
      information-security disclosure for every KOSPI and KOSDAQ listed
      company except SPACs (Enforcement Decree 36783, 1 Jan 2027; small
      enterprises 2029; annual filings by 30 June); NIS cyber evaluation
      153 -> 868 (2027) -> 2,160 (2028); five banks' budgets KRW331.7bn ->
      KRW515bn+; MSIT private security budget KRW526.5bn (+44.9%), with
      KRW175bn for three new AI-security projects.
  Panel 4 - The test: 3Q26 operating profit and 30 December market cap and
      2026 return for nine names; trailing P/E of AhnLab (94.3x on 29 Dec,
      95.2x on 30 Dec) and Genians (58.7x-69x) against US peers' forward
      P/E (PANW ~97-108x, CRWD ~144-181x, Cloudflare 181-214x, Fortinet
      44-50x, 10-stock median 54.4x); and the dates: CNSA 2.0 from 1 Jan;
      KRX first session 4 Jan 10:00 KST; Apple 15 Jan; Windows 23 Feb;
      browsers 15 Mar; first disclosure filings 30 June; ISMS-P 1 July;
      Q4 results and annual reports to 31 March.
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


def text_axis(fig, spec):
    ax = fig.add_subplot(spec)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xticks([])
    ax.set_yticks([])
    bare(ax)
    return ax


def panel_title(ax, number: str, title: str, note: str = "") -> None:
    ax.text(0.0, 1.15, number, transform=ax.transAxes, fontsize=11,
            color=ACCENT, fontweight="bold", va="bottom")
    ax.text(0.045, 1.15, title, transform=ax.transAxes, fontsize=11.4,
            color=INK, fontweight="bold", va="bottom")
    if note:
        ax.text(0.0, 1.045, note, transform=ax.transAxes, fontsize=8.1,
                color=MUTED, va="bottom")


def panel_trigger(fig, spec) -> None:
    wrap = text_axis(fig, spec)
    inner = spec.subgridspec(1, 2, width_ratios=[1.00, 1.24], wspace=0.46)
    left = inner[0].subgridspec(2, 1, height_ratios=[0.85, 0.15], hspace=0.06)
    ax = fig.add_subplot(left[0])
    ax_note = text_axis(fig, left[1])
    tx = text_axis(fig, inner[1])

    names = ["AhnLab", "Genians", "AXGATE", "PIOLINK", "RaonSecure"]
    mult = [6.3, 4.2, 3.6, 3.1, 2.85]
    cols = [ACCENT, ACCENT, NAVY, NAVY, NAVY]
    ys = list(range(len(names)))[::-1]
    for y, v, c, n in zip(ys, mult, cols, names):
        ax.barh(y, v, height=0.55, color=c, alpha=0.94, edgecolor=PAPER,
                linewidth=0.8, zorder=3)
        ax.text(v + 0.14, y, f"{v:.1f}x" if v != 2.85 else "2.85x",
                ha="left", va="center", fontsize=7.6,
                color=c if c == ACCENT else INK, fontweight="bold")
    ax.set_yticks(ys)
    ax.set_yticklabels(names, fontsize=7.3, color=INK)
    ax.set_xlim(0, 8.1)
    ax.set_xticks([0, 2, 4, 6])
    ax.set_xticklabels(["0", "2x", "4x", "6x"], fontsize=6.4)
    ax.tick_params(axis="both", length=0, pad=3)
    ax.grid(axis="x", color=LINE, lw=0.55, zorder=0)
    bare(ax)
    ax.set_title("2026 share-price gain, times (29 Dec close,\nvs end-2025)",
                 loc="left", fontsize=7.2, color=INK_SOFT, pad=5)
    ax_note.text(0.0, 0.98,
            "IGLOO, Fasoo AI and Dream Security also more\n"
            "than doubled. ENKI WhiteHat (IPO 11 Dec at\n"
            + WON + "16,500): " + WON + "109,500 on 29 Dec (6.6x),\n"
            + WON + "115,400 on 30 Dec (7.0x). 22 of 30 listed\n"
            "security firms rose in 2026; eight more than\n"
            "doubled (Electronic Times, 29 Dec 2026).",
            transform=ax_note.transAxes,
            fontsize=6.0, color=INK_SOFT, va="top", ha="left", linespacing=1.42)

    tx.text(0.0, 0.995, "30 December: the last session of 2026", transform=tx.transAxes,
            fontsize=7.3, color=INK_SOFT, va="top", ha="left")
    rows = [
        ("Genians", "91,400", PLUS + "17.94%", ACCENT),
        ("AhnLab", "383,000", PLUS + "0.92%", ACCENT),
        ("ENKI WhiteHat", "115,400", PLUS + "5.39%", TEAL),
        ("Fasoo AI", "13,400", PLUS + "10.11%", TEAL),
        ("RaonSecure", "28,050", PLUS + "8.09%", TEAL),
        ("Dream Security", "3,965", PLUS + "6.31%", TEAL),
        ("AXGATE", "26,850", MINUS + "1.10%", NAVY),
        ("PIOLINK", "25,600", MINUS + "6.06%", NAVY),
    ]
    y = 0.885
    for name, px, chg, col in rows:
        tx.text(0.0, y, name, fontsize=6.5, color=INK_SOFT, va="center", ha="left")
        tx.text(0.500, y, px, fontsize=6.9, color=INK, va="center", ha="right", fontweight="bold")
        tx.text(0.525, y, chg, fontsize=6.7, color=col, va="center", ha="left", fontweight="bold")
        y -= 0.074
    block = (
        "Genians touched the 29.94% limit-up at 100,700 before closing up 17.94%; "
        "AhnLab's market cap is " + WON + "4.26tn. Turnover: Genians " + WON + "478bn, AhnLab "
        + WON + "472bn, ENKI WhiteHat " + WON + "411bn. KOSDAQ 779.11 (+2.27%), KOSPI 5,177.80 ("
        + MINUS + "1.16%).\n"
        "The trigger: Alphabet's 8-K of 29 Dec (incident 24" + MINUS + "25 Dec): an employee "
        "credential opened a standalone cloud testing environment; copies of code from Gemini 4 "
        "Hydrogen and Gemini 4 Carbon were taken. Google: no tampering, no insider, no access to "
        "customer, user or training data. Carbon, released in late October, is a cyber-focused "
        "model withheld from the public."
    )
    lines = textwrap.wrap(block, width=74)
    tx.text(0.0, 0.300, "\n".join(lines), transform=tx.transAxes, fontsize=5.9,
            color=INK, va="top", ha="left", linespacing=1.42)

    panel_title(wrap, "1", "The trigger: Alphabet's 8-K, and one KOSDAQ session")


def panel_breaches(fig, spec) -> None:
    wrap = text_axis(fig, spec)
    inner = spec.subgridspec(2, 1, height_ratios=[1.02, 0.98], hspace=0.46)
    ax = fig.add_subplot(inner[0])
    tx2 = text_axis(fig, inner[1])

    years = ["2024", "2025", "2026\nJan" + MINUS + "Nov"]
    vals = [307, 447, 1508]
    cols = [GREY, NAVY, ACCENT]
    for i, (v, c) in enumerate(zip(vals, cols)):
        ax.bar(i, v, width=0.54, color=c, alpha=0.94, edgecolor=PAPER,
               linewidth=0.8, zorder=3)
        ax.text(i, v + 40, f"{v:,}", ha="center", va="bottom", fontsize=8.0,
                color=ACCENT if i == 2 else INK, fontweight="bold")
    ax.set_xticks(range(3))
    ax.set_xticklabels(years, fontsize=7.4, color=INK)
    ax.set_xlim(-0.62, 2.95)
    ax.set_ylim(0, 1820)
    ax.set_yticks([0, 500, 1000, 1500])
    ax.set_yticklabels(["0", "500", "1,000", "1,500"], fontsize=6.4)
    ax.tick_params(axis="both", length=0, pad=3)
    ax.grid(axis="y", color=LINE, lw=0.55, zorder=0)
    bare(ax)
    ax.set_title("Personal-data breach reports to the PIPC, cases", loc="left",
                 fontsize=7.4, color=INK_SOFT, pad=5)
    mask = dict(facecolor=PAPER, edgecolor="none", pad=1.0)
    ax.text(-0.52, 1735, "3.37x the whole of 2025", ha="left", va="center",
            fontsize=7.2, color=ACCENT, fontweight="bold", bbox=mask, zorder=5)
    ax.text(-0.52, 1580, "November alone: 487 cases", ha="left", va="center",
            fontsize=6.5, color=INK_SOFT, bbox=mask, zorder=5)
    ax.text(-0.52, 1430, "Aug 112, Sep 175, Oct 233, Nov 487;", ha="left", va="center",
            fontsize=6.1, color=MUTED, bbox=mask, zorder=5)
    ax.text(-0.52, 1290, "Jan" + MINUS + "Jul stayed in double digits", ha="left", va="center",
            fontsize=6.1, color=MUTED, bbox=mask, zorder=5)

    tx2.text(0.0, 0.99,
             "Split 2026 Jan" + MINUS + "Nov: private 1,153 (76.5%), of which 970 (84%) were hacking; public 355.\n"
             "Finance: 37 firms, 40 incidents, about 473,000 records in 30 Sep" + MINUS + "3 Nov alone (FSS).",
             transform=tx2.transAxes, fontsize=6.9, color=INK, va="top", ha="left",
             linespacing=1.40)

    items = [
        ("Late Sep", "Shinhan Bank: about 25,000 customers via a loan-broker service; the start of the chain."),
        ("Sep" + MINUS + "Dec", "Banks breached: 10 by 18 Dec. The big four (KB, Shinhan, Hana, Woori) total about 41,500 records."),
        ("6" + MINUS + "8 Dec", "Samsung Electronics DS supplier: certificate stolen from a code repository; 1,625 staff records (about 53 hours). Reported 11 Dec; PIPC probe 23 Dec."),
        ("28" + MINUS + "29 Dec", "Justice Ministry immigration sites: about 398,000 records (K-ETA, visa portal, Hi Korea)."),
        ("December", "29 finance and payment firms: NHN Payco 6.06m, Hyundai Card about 800,000, Samsung Securities 13,895, Toss 4,507."),
        ("2026 total", "Financial-sector hacking: 80 cases (21 in 2025); records about 7.59m (2.98m in 2025)."),
    ]
    y = 0.735
    for date, body in items:
        wrapped = textwrap.wrap(body, width=96)
        tx2.text(0.0, y, date, fontsize=6.3, color=ACCENT, fontweight="bold",
                 va="top", ha="left")
        tx2.text(0.165, y, "\n".join(wrapped), fontsize=6.1, color=INK, va="top",
                 ha="left", linespacing=1.36)
        y -= 0.098 + 0.074 * max(0, len(wrapped) - 1)

    panel_title(wrap, "2", "The breach year in Korea: 1,508 reports in eleven months",
                "PIPC (18, 22 Dec 2026); FSC; FSS; Ministry of Justice; company filings.")


def panel_rules(ax) -> None:
    rows = [
        (ACCENT, "PRIVACY ACT: FINE CAP FROM 3% TO 10% OF REVENUE",
         "Amended 10 Mar 2026, in force 11 Sep 2026. Up to 10% of total revenue for a repeat gross-negligence breach within 3 years, 10m+ victims, or a breach after ignoring a corrective order. Up to 40% mitigation for prior security investment. ISMS-P certification becomes mandatory for major processors on 1 Jul 2027.",
         "Personal Information Protection Act (Act 21445), law.go.kr; PIPC, 10 Sep 2026"),
        (ACCENT, "DISCLOSURE FOR EVERY LISTED COMPANY FROM 1 JANUARY 2027",
         "Enforcement Decree 36783 (in force 1 Jan 2027): every KOSPI and KOSDAQ listed company except SPACs, ISMS-mandated firms, and public institutions and financial firms that were excluded before. Small enterprises from 1 Jan 2029. Annual filing by 30 June (first: 30 June 2027 on 2026 figures): security spend against IT spend, security staff against IT staff.",
         "Ministry of Science and ICT, 20 Oct 2026; Enforcement Decree of the Information Security Industry Act, art. 8"),
        (NAVY, "PUBLIC-SECTOR EVALUATION: 153 -> 868 -> 2,160 AGENCIES",
         "The National Intelligence Service's cyber-security evaluation covers 153 agencies this year, adds 276 other public institutions, 423 local public enterprises and 16 provincial education offices in 2027 (868), and all 2,160 state and public agencies from 2028. Agency heads become accountable for serious breaches (plan of 1 Oct 2026).",
         "Joint government plan, 1 Oct 2026 (MOIS, NIS, PMO, PIPC); ZDNet, Yonhap"),
        (NAVY, "FIVE BANKS: SECURITY BUDGET " + WON + "331.7bn -> " + WON + "515bn+ (+55%)",
         "2026 -> 2027 plans (bn won): Shinhan 40.6 -> 115.0; Hana 63.6 -> 100.1; Woori 61.6 -> 100.1; KB 86.1 -> 100+; NH 80.1 -> 100+. Note the gap between plan and spend: the five banks plus three internet banks executed 69.0% of their 2025 security budget; KB expects 60.4% in 2026. Security staff were 8.8% of bank IT staff in June 2026.",
         "MK, 25 Nov 2026; Daily Hankooki, 18 Dec 2026; Bizwatch, 29 Dec 2026; FSS data via Rep. Lee Yang-soo"),
        (TEAL, "GOVERNMENT: PRIVATE-SECURITY BUDGET " + WON + "526.5bn (+44.9%)",
         "The Ministry of Science and ICT's 2027 private-sector information-security budget rises from " + WON + "363.4bn to " + WON + "526.5bn, including " + WON + "175bn for three new AI-security projects: AI training data for security (50), an AI cyber shield dome (55) and AI threat-response services for SMEs (70). The ministry's full AI budget is about " + WON + "9.4tn.",
         "MSIT budget passed 2 Dec 2026; MTN, 4 Dec 2026; Electronic Times, 9 Dec 2026"),
        (GREY, "WHAT THE RULES DO NOT GUARANTEE: REVENUE, TIMING AND EXECUTION",
         "Orders are annual and booked late in the year: Korean security firms book a median 36.6% of revenue in Q4 and 17 of 34 listed firms were loss-making through September 2026, as in 2025 when 12 of 18 recovered by December. Samsung Securities (Lim Eun-hye): PQC migration runs over years, so it is unlikely to bring an explosive near-term revenue jump.",
         "Sangclub/DART 3Q26 review, 22 Dec 2026; Asia Business Daily, 17 Dec 2026"),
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
        ax.text(0.030, y + height - 0.013, tag, fontsize=6.5, color=colour,
                fontweight="bold", va="top", ha="left")
        wrapped = "\n".join(textwrap.wrap(body, width=121))
        ax.text(0.030, y + height - 0.043, wrapped, fontsize=5.75, color=INK,
                va="top", ha="left", linespacing=1.24)
        ax.text(0.030, y + 0.012, src, fontsize=5.3, color=MUTED, va="center",
                ha="left")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xticks([])
    ax.set_yticks([])
    bare(ax)
    panel_title(ax, "3", "The rulebook changes on 1 January 2027, and the budget behind it",
                "Read down: the fine cap, disclosure, public-sector evaluation, bank budgets, government budget, and the caveats.")


def panel_test(fig, spec) -> None:
    wrap = text_axis(fig, spec)
    outer = spec.subgridspec(2, 1, height_ratios=[1.02, 0.98], hspace=0.42)
    ax_t = text_axis(fig, outer[0])
    bottom = outer[1].subgridspec(1, 2, width_ratios=[1.0, 1.0], wspace=0.30)
    left_b = bottom[0].subgridspec(2, 1, height_ratios=[0.68, 0.32], hspace=0.22)
    ax_p = fig.add_subplot(left_b[0])
    ax_pn = text_axis(fig, left_b[1])
    ax_b = text_axis(fig, bottom[1])

    # --- 3Q table (text columns, full panel width)
    ax_t.text(0.0, 0.995, "Third-quarter 2026, " + WON + "bn: revenue, operating profit, and the 30 December price",
              transform=ax_t.transAxes, fontsize=7.0, color=INK_SOFT, va="top", ha="left")
    cols = [0.0, 0.145, 0.300, 0.395, 0.500, 0.600, 0.760]
    heads = ["Company", "3Q revenue", "3Q OP", "YoY", "1-9M OP", "Mkt cap 30 Dec", "2026 gain"]
    hy = 0.895
    for x, h in zip(cols, heads):
        ax_t.text(x, hy, h, transform=ax_t.transAxes, fontsize=5.8, color=MUTED,
                  va="top", ha="left", fontweight="bold")
    data = [
        ("AhnLab", "79.5", "10.9", PLUS + "38.7%", "18.2", WON + "4.26tn", "6.3x", ACCENT),
        ("Genians", "13.8", "3.8", PLUS + "253%", "8.1", WON + "0.83tn", "4.2x", ACCENT),
        ("Dream Security", "103.2", "9.8", PLUS + "146%", "21.8", WON + "0.40tn", ">2x", INK),
        ("Fasoo AI", "13.5", "1.25", PLUS + "390%", "0.24", WON + "0.16tn", ">2x", INK),
        ("PIOLINK", "18.8", "2.6", "5.2->26.0", "0.99", WON + "0.16tn", "3.1x", INK),
        ("RaonSecure", "13.0", "0.96", MINUS + "39.9%", MINUS + "1.9", WON + "0.31tn", "2.85x", INK),
        ("AXGATE", "10.4", MINUS + "1.5", "loss", MINUS + "0.86", WON + "0.77tn", "3.6x", INK),
        ("IGLOO", "47.1", "1.7", PLUS + "16.5%", MINUS + "1.5", WON + "0.17tn", ">2x", INK),
        ("ENKI WhiteHat", "n/a", "n/a", "IPO 11 Dec", "n/a", WON + "1.22tn", "7.0x*", TEAL),
    ]
    y = 0.800
    for name, rev, op, yoy, cum, cap, ret, col in data:
        ax_t.text(cols[0], y, name, fontsize=6.3, color=INK, va="center", ha="left",
                  fontweight="bold" if name in ("AhnLab", "Genians") else "normal")
        ax_t.text(cols[1], y, rev, fontsize=6.2, color=INK_SOFT, va="center", ha="left")
        ax_t.text(cols[2], y, op, fontsize=6.2,
                  color=ACCENT if op.startswith(MINUS) else INK, va="center", ha="left")
        ax_t.text(cols[3], y, yoy, fontsize=6.1,
                  color=ACCENT if yoy.startswith(PLUS) else (TEAL if (yoy.startswith(MINUS) or yoy == "loss") else MUTED),
                  va="center", ha="left")
        ax_t.text(cols[4], y, cum, fontsize=6.2,
                  color=ACCENT if cum.startswith(MINUS) else INK_SOFT, va="center", ha="left")
        ax_t.text(cols[5], y, cap, fontsize=6.1, color=INK_SOFT, va="center", ha="left")
        ax_t.text(cols[6], y, ret, fontsize=6.2, color=col, va="center", ha="left",
                  fontweight="bold")
        y -= 0.074
    ax_t.text(0.0, 0.135,
              "3Q = Jul" + MINUS + "Sep 2026, consolidated; Dream Security includes Korea Rental (81.8% of group revenue), IGLOO includes PIOLINK.\n"
              "2026 gain = share-price rise to 29 Dec (Electronic Times); *ENKI WhiteHat vs its " + WON + "16,500 IPO price (11 Dec); AXGATE 3Q loss narrowed from " + WON + "1.9bn.",
              transform=ax_t.transAxes, fontsize=5.15, color=MUTED, va="top", ha="left",
              linespacing=1.40)

    # --- P/E comparison bars, labels inside the plot
    pe_rows = [
        ("AhnLab (t)", 94.3, 95.2, ACCENT),
        ("Genians (t)", 58.7, 69.0, ACCENT),
        ("US median (f)", 54.4, 54.4, GREY),
        ("Fortinet (f)", 44.0, 50.0, TEAL),
        ("Palo Alto (f)", 97.0, 108.0, NAVY),
        ("CrowdStrike (f)", 144.0, 181.0, NAVY),
        ("Cloudflare (f)", 181.0, 214.0, NAVY),
    ]
    ys = list(range(len(pe_rows)))[::-1]
    for yv, (name, lo, hi, c) in zip(ys, pe_rows):
        if hi - lo < 0.5:
            ax_p.plot([0, hi], [yv, yv], color=LINE, lw=0.8, zorder=1)
            ax_p.scatter([hi], [yv], s=22, color=c, zorder=4)
            val = f"{hi:.1f}x"
        else:
            ax_p.plot([lo, hi], [yv, yv], color=c, lw=5.0, solid_capstyle="butt",
                      alpha=0.92, zorder=3)
            val = f"{lo:.0f}-{hi:.0f}x" if hi - lo >= 3 else f"{lo:.1f}-{hi:.1f}x"
        ax_p.text(hi + 7, yv, val, va="center", ha="left", fontsize=6.2,
                  color=c if c != GREY else INK_SOFT, fontweight="bold")
        ax_p.text(-6, yv, name, va="center", ha="right", fontsize=6.1, color=INK)
    ax_p.set_yticks([])
    ax_p.set_xlim(-118, 300)
    ax_p.set_xticks([0, 50, 100, 150, 200])
    ax_p.set_xticklabels(["0", "50x", "100x", "150x", "200x"], fontsize=5.8)
    ax_p.tick_params(axis="both", length=0, pad=3)
    ax_p.grid(axis="x", color=LINE, lw=0.55, zorder=0)
    bare(ax_p)
    ax_p.set_title("P/E, December 2026: Korea trailing (t), US forward (f)", loc="left",
                   fontsize=6.9, color=INK_SOFT, pad=5)
    pe_note = (
        "AhnLab 94.3x on 29 Dec; 95.2x on 30 Dec on net profit " + WON + "44.8bn. Market cap is "
        "72.5x KIS's 2027 operating-profit forecast (" + WON + "58.8bn); 19.2% treasury shares. "
        "Genians 58.7x on 29 Dec, 69.2x on 30 Dec; 2026E operating profit " + WON + "11.9bn. "
        "S&P 500 16.7x, Nasdaq-100 17.6x. Sources: FactSet via CNBC (11 Dec); Gilaver (8 Dec); BigGo (14 Dec)."
    )
    ax_pn.text(0.0, 0.99, "\n".join(textwrap.wrap(pe_note, width=72)),
               transform=ax_pn.transAxes, fontsize=5.15, color=INK_SOFT, va="top", ha="left",
               linespacing=1.40)

    # --- dates
    ax_b.text(0.0, 0.995, "The dates that test it (KST unless stated)", transform=ax_b.transAxes,
              fontsize=7.0, color=INK_SOFT, va="top", ha="left")
    dates = [
        ("1 Jan", "CNSA 2.0 for new US national-security buys"),
        ("4 Jan 10:00", "First KRX session; Genians re-designation call"),
        ("12 Jan", "KRX begins AhnLab warning release rulings"),
        ("15 Jan", "Apple: P-256 CA keys cannot sign certificates"),
        ("23 Feb", "Windows drops trust in P-256 CA certs"),
        ("15 Mar", "Chrome, Edge, Safari, Firefox drop P-256 chains"),
        ("30 Jun", "First disclosure filings (2026 figures)"),
        ("1 Jul", "ISMS-P certification becomes mandatory"),
        ("Jan" + MINUS + "Feb", "Q4/FY2026 results; annual reports by 31 Mar"),
    ]
    yb = 0.860
    for date, body in dates:
        ax_b.text(0.0, yb, date, fontsize=5.7, color=ACCENT, fontweight="bold",
                  va="top", ha="left")
        ax_b.text(0.225, yb, body, fontsize=5.7, color=INK, va="top", ha="left")
        yb -= 0.097

    panel_title(wrap, "4", "The test: 3Q profits against the price, and the dates ahead",
                "DART 3Q26 reports; Korea Exchange; Electronic Times; KIS (23 Nov); FactSet via CNBC; KRX; MSIT.")


def main() -> Path:
    fig = plt.figure(figsize=(15.2, 15.8))
    gs = fig.add_gridspec(2, 2, left=0.070, right=0.952, top=0.800, bottom=0.178,
                          wspace=0.42, hspace=0.60, width_ratios=[1.0, 1.0],
                          height_ratios=[1.0, 1.12])

    fig.text(0.070, 0.968,
             "Korea's cyber-security stocks ran 6x in 2026 \u2014 and face a 94x earnings test",
             fontsize=16.2, color=INK, fontweight="bold", va="top")
    fig.text(0.070, 0.932,
             "AhnLab rose from " + WON + "60,100 to " + WON + "383,000 (6.4x) and Genians from " + WON + "18,650 to " + WON + "91,400 (4.9x) in 2026. On 30 December, the year's last session,",
             fontsize=9.3, color=INK_SOFT, va="top")
    fig.text(0.070, 0.908,
             "Genians jumped 17.94% after Alphabet's 29 December 8-K disclosed code theft from Gemini 4 Hydrogen and Gemini 4 Carbon. 3Q26 operating profit: AhnLab " + WON + "10.9bn, Genians " + WON + "3.8bn.",
             fontsize=9.3, color=INK_SOFT, va="top")

    panel_trigger(fig, gs[0, 0])
    panel_breaches(fig, gs[0, 1])
    panel_rules(fig.add_subplot(gs[1, 0]))
    panel_test(fig, gs[1, 1])

    fig.text(0.070, 0.133,
             "Seoul, 30 Dec 2026 close: KOSPI 5,177.80 (" + MINUS + "1.16%, +22.9% in 2026), KOSDAQ 779.11 (+2.27%, " + MINUS + "15.8% in 2026). Security names, 30 Dec: Genians 91,400 (+17.94%),",
             fontsize=7.7, color=INK_SOFT, va="top")
    fig.text(0.070, 0.114,
             "AhnLab 383,000 (+0.92%), ENKI WhiteHat 115,400 (+5.39%), Fasoo AI 13,400 (+10.11%), RaonSecure 28,050 (+8.09%), Dream Security 3,965 (+6.31%), AXGATE 26,850 (" + MINUS + "1.10%),",
             fontsize=7.7, color=INK_SOFT, va="top")
    fig.text(0.070, 0.095,
             "PIOLINK 25,600 (" + MINUS + "6.06%). Overseas revenue: AhnLab 8.8% of 9M26 revenue (" + WON + "18.5bn, +58.2%), Genians 3.4%, RaonSecure 1.8% (2025), PIOLINK about 19%.",
             fontsize=7.7, color=INK_SOFT, va="top")
    fig.text(0.070, 0.076,
             "Breach reports 1,508 (Jan" + MINUS + "Nov 2026) vs 447 (2025). 3Q26 operating profit: AhnLab " + WON + "10.9bn (+38.7%), Genians " + WON + "3.8bn (+253%), Dream " + WON + "9.8bn, Fasoo AI " + WON + "1.25bn,",
             fontsize=7.7, color=INK_SOFT, va="top")
    fig.text(0.070, 0.057,
             "PIOLINK " + WON + "2.6bn, RaonSecure " + WON + "0.96bn, AXGATE " + MINUS + WON + "1.5bn. 2026 share gains: AhnLab 6.4x, Genians 4.9x, ENKI WhiteHat 7.0x its offer price.",
             fontsize=7.7, color=INK_SOFT, va="top")

    fig.text(0.070, 0.040,
             "Sources: Alphabet Form 8-K filed 29 Dec 2026 (SEC accession 0001652044-26-000091); Google Security Blog (29 Dec); Electronic Times (29-30 Dec); Korea Exchange; PIPC briefings (18, 22 Dec);",
             fontsize=6.7, color=MUTED, va="bottom")
    fig.text(0.070, 0.026,
             "FSC, FSS; Hankyoreh, Yonhap, Edaily, NewsPim (27-29 Dec); MSIT (20 Oct, 2 Dec 2026); law.go.kr (Act 21445, Decree 36783); DART 3Q26 reports; KIS (23 Nov); FactSet via CNBC (11 Dec); BofA (18 Dec).",
             fontsize=6.7, color=MUTED, va="bottom")
    fig.text(0.070, 0.010,
             "Not investment advice. No recommendation is made about any security named. Prices are 30 December 2026 closes and can change. K-Stock Brief, 2 January 2027.",
             fontsize=6.7, color=MUTED, va="bottom")

    out = OUT / "korea-cybersecurity-rally-94x-per-2027.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    return out


if __name__ == "__main__":
    print(main())
