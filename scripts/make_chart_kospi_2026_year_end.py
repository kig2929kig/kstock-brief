#!/usr/bin/env python3
"""Generate the infographic for the 30 December 2026 K-Stock Brief (#30).

Every figure below is one cited in the article or in a public primary
document. Seoul prices are the 30 December 2026 15:30 KST Korea Exchange
close. The article was written after that close.

  Panel 1 - 2026 in one line. KOSPI and KOSDAQ indexed to 31 December 2025
      (KOSPI 4,214.17; KOSDAQ 925.47) = 100, using month-end closes from
      Korea Exchange / Bank of Korea table 901Y014 plus dated turning
      points: KOSPI 22 Jun close 9,114.55 (record) and 23 Nov close
      4,708.54 (intraday 4,586.80); KOSDAQ 27 Apr close 1,226.18 and
      23 Nov close 635.45 (intraday 618.74).
      KOSPI month-end closes: Jan 5,224.36; Feb 6,244.13; Mar 5,052.46;
      Apr 6,598.87; May 8,476.15; Jun 8,476.48; Jul 6,595.45; Aug 6,820.02;
      Sep 6,838.04; Oct 5,730.74; Nov 5,221.17; Dec 5,177.80 (+22.9% in
      2026; H1 +101.14%; H2 -38.9%).
      KOSDAQ month-end closes: Jan 1,149.44; Feb 1,192.78; Mar 1,052.39;
      Apr 1,192.35; May 1,074.80; Jun 916.18; Jul 719.76; Aug 834.29;
      Sep 855.91; Oct 724.38; Nov 736.55; Dec 779.11 (-15.8% in 2026).

  Panel 2 - 30 December 2026 KRX regular-session closes (Etoday stock
      pages): Samsung Electro-Mechanics 888,000 -3.58%; Samsung C&T
      299,000 -3.55%; SK Square 684,000 -3.25%; SK hynix 1,124,000
      -2.85%; Samsung Electronics 176,100 -2.76%; EcoPro Materials
      39,850 +18.42% (Etoday prints +18.43%); Samchundang Pharm 261,000
      +12.02%; EcoPro BM 114,800 +9.96%; Samsung Biologics 1,591,000
      +8.45%; Samsung Epis Holdings 490,000 +7.93%; Ecopro 79,000 +7.34%;
      Emart 77,200 +4.18%; APR 303,000 +3.95%; Celltrion 232,500 +3.56%;
      LG Energy Solution 367,000 +3.53%; Rainbow Robotics 555,000 +2.97%.
      Index: KOSPI 5,177.80 (-1.16%), KOSDAQ 779.11 (+2.27%); 548 KOSPI
      gainers v 318 decliners; 1,191 KOSDAQ gainers (10 limit-ups) v 475.

  Panel 3 - 2026 full-year investor flows, KOSPI main board, Korea
      Exchange only (excludes Nextrade): foreigners -232.5597trn won
      (record since 1998), other corporations +89.2111trn (record),
      individuals +88.1947trn (record), institutions +54.4943trn
      (record) - Yonhap, 30 Dec 2026. KRX settlement including Nextrade:
      foreigners -262.6trn, individuals +126.3trn, institutions +46.4trn,
      other corporations +90trn - KRX "2026 securities market settlement"
      via Hankyung and Chosun Biz. 2026 sector returns (KRX): KOSPI
      electrical & electronics +51.1%, medical & precision +37.3%,
      finance +20.6%, transport equipment & parts -19.8%, machinery
      -17.4%; KOSDAQ non-metallic +12.8%, machinery & equipment +12.7%,
      general services -38.0%, pharma -37.5%.

  Panel 4 - the dates ahead: 31 Dec 2026 FOMC December minutes (04:00
      KST) and expiry of Samsung's and SK hynix's China equipment
      licences; 1 Jan 2027 S.6088 takes effect without signature, China's
      battery export VAT rebate at zero and three PV standards; 4 Jan
      first 2027 session at 10:00 KST; CES 2027 in Las Vegas 5-9 Jan
      (media days 4-5 Jan, show floor 6-9 Jan); 11-14 Jan J.P. Morgan
      Healthcare Conference; 26-27 Jan FOMC (28 Jan 04:00 KST).
"""

import textwrap
from datetime import date
from pathlib import Path

import matplotlib.dates as mdates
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
    ax.text(0.045, 1.17, title, transform=ax.transAxes, fontsize=11.6,
            color=INK, fontweight="bold", va="bottom")
    if note:
        ax.text(0.0, 1.065, note, transform=ax.transAxes, fontsize=8.0,
                color=MUTED, va="bottom")


def panel_year(ax) -> None:
    d = date
    kospi = [
        (d(2025, 12, 30), 4214.17),
        (d(2026, 1, 30), 5224.36),
        (d(2026, 2, 27), 6244.13),
        (d(2026, 3, 31), 5052.46),
        (d(2026, 4, 30), 6598.87),
        (d(2026, 5, 29), 8476.15),
        (d(2026, 6, 22), 9114.55),
        (d(2026, 6, 30), 8476.48),
        (d(2026, 7, 31), 6595.45),
        (d(2026, 8, 31), 6820.02),
        (d(2026, 9, 30), 6838.04),
        (d(2026, 10, 30), 5730.74),
        (d(2026, 11, 23), 4708.54),
        (d(2026, 11, 30), 5221.17),
        (d(2026, 12, 30), 5177.80),
    ]
    kosdaq = [
        (d(2025, 12, 30), 925.47),
        (d(2026, 1, 30), 1149.44),
        (d(2026, 2, 27), 1192.78),
        (d(2026, 3, 31), 1052.39),
        (d(2026, 4, 27), 1226.18),
        (d(2026, 4, 30), 1192.35),
        (d(2026, 5, 29), 1074.80),
        (d(2026, 6, 30), 916.18),
        (d(2026, 7, 31), 719.76),
        (d(2026, 8, 31), 834.29),
        (d(2026, 9, 30), 855.91),
        (d(2026, 10, 30), 724.38),
        (d(2026, 11, 23), 635.45),
        (d(2026, 11, 30), 736.55),
        (d(2026, 12, 30), 779.11),
    ]
    base_k = 4214.17
    base_q = 925.47
    kx = [p[0] for p in kospi]
    ky = [p[1] / base_k * 100 - 100 for p in kospi]
    qx = [p[0] for p in kosdaq]
    qy = [p[1] / base_q * 100 - 100 for p in kosdaq]

    ax.axhline(0, color=INK_SOFT, lw=0.9, zorder=2)
    ax.plot(kx, ky, color=ACCENT, lw=1.9, zorder=4, solid_joinstyle="round")
    ax.plot(qx, qy, color=TEAL, lw=1.6, zorder=4, solid_joinstyle="round")
    ax.scatter(kx, ky, s=9, color=ACCENT, zorder=5)
    ax.scatter(qx, qy, s=7, color=TEAL, zorder=5)

    ax.annotate("KOSPI: 22 Jun close 9,114.55\nrecord high (" + PLUS + "116.3%)",
                xy=(d(2026, 6, 22), ky[6]), xytext=(d(2026, 1, 8), 107.0),
                fontsize=6.9, color=ACCENT, fontweight="bold", ha="left",
                va="bottom", arrowprops=dict(arrowstyle="-", color=ACCENT, lw=0.8))
    ax.annotate("KOSPI ends 2026 at 5,177.80\n" + PLUS + "22.9% for the year",
                xy=(d(2026, 12, 30), ky[-1]), xytext=(d(2026, 7, 20), 8.0),
                fontsize=6.9, color=ACCENT, fontweight="bold", ha="left",
                va="bottom", arrowprops=dict(arrowstyle="-", color=ACCENT, lw=0.8))
    ax.annotate("KOSPI 23 Nov close 4,708.54\n(intraday low 4,586.80)",
                xy=(d(2026, 11, 23), ky[12]), xytext=(d(2026, 3, 5), -53.0),
                fontsize=6.7, color=NAVY, ha="left", va="bottom",
                arrowprops=dict(arrowstyle="-", color=NAVY, lw=0.8))
    ax.annotate("KOSDAQ 27 Apr close 1,226.18\n" + PLUS + "32.5%; first above 1,200 since 2000",
                xy=(d(2026, 4, 27), qy[4]), xytext=(d(2026, 5, 5), 42.0),
                fontsize=6.7, color=TEAL, fontweight="bold", ha="left",
                va="bottom", arrowprops=dict(arrowstyle="-", color=TEAL, lw=0.8))
    ax.annotate("KOSDAQ 23 Nov close 635.45\n(intraday low 618.74)",
                xy=(d(2026, 11, 23), qy[12]), xytext=(d(2026, 6, 25), -53.0),
                fontsize=6.7, color=TEAL, ha="left", va="bottom",
                arrowprops=dict(arrowstyle="-", color=TEAL, lw=0.8))
    ax.annotate("KOSDAQ ends at 779.11\n" + MINUS + "15.8% for the year",
                xy=(d(2026, 12, 30), qy[-1]), xytext=(d(2026, 11, 26), -47.0),
                fontsize=6.7, color=TEAL, fontweight="bold", ha="left",
                va="bottom", arrowprops=dict(arrowstyle="-", color=TEAL, lw=0.8))

    ax.set_xlim(d(2025, 12, 10), d(2027, 2, 5))
    ax.set_ylim(-64, 126)
    ax.set_yticks([-40, -20, 0, 20, 40, 60, 80, 100, 120])
    ax.set_yticklabels([MINUS + "40", MINUS + "20", "0", "20", "40", "60",
                        "80", "100", "120%"], fontsize=7.0)
    ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1, 4, 7, 10]))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b\n%Y"))
    ax.tick_params(axis="both", length=0)
    ax.tick_params(axis="x", labelsize=6.8, pad=2)
    ax.grid(axis="y", color=LINE, lw=0.55, zorder=0)
    bare(ax)

    ax.text(0.0, -0.125,
            "Indexed to 31 Dec 2025 = 0% (KOSPI 4,214.17, KOSDAQ 925.47). Month-end closes from the Korea Exchange\n"
            "(BOK table 901Y014), with four dated turning points added: KOSPI 22 Jun 9,114.55 and 23 Nov 4,708.54;\n"
            "KOSDAQ 27 Apr 1,226.18 and 23 Nov 635.45. 2026: KOSPI +22.9% (H1 +101.14%, H2 " + MINUS + "38.9%), peak close +116.3%\n"
            "on 22 Jun, then " + MINUS + "43.2% to the year-end close; KOSDAQ " + MINUS + "15.8% (peak +32.5%, trough " + MINUS + "31.3%, +22.6% off the low).\n"
            "Market value: KOSPI " + WON + "3,477.8tn to " + WON + "4,238.1tn (+21.9%); KOSDAQ " + WON + "505.9tn to " + WON + "447.0tn (" + MINUS + "11.6%).\n"
            "244 sessions; 107 sidecars (65 KOSPI, 42 KOSDAQ) and 16 circuit breakers; 86 sessions moved 3% or more (Kiwoom),\n"
            "against 66 in 2011-2025 combined.",
            transform=ax.transAxes, fontsize=6.7, color=INK_SOFT, va="top", ha="left",
            linespacing=1.40)
    panel_title(ax, "1", "2026 in one line: a 9,114.55 June peak and a 5,177.80 finish",
                "KOSPI (red) and KOSDAQ (teal), % change from 31 December 2025 close; KRX closes.")


def panel_session(ax) -> None:
    rows = [
        ("EcoPro Materials", 18.42, WON + "39,850", "450080", "battery"),
        ("Samchundang Pharm", 12.02, WON + "261,000", "000250", "bio"),
        ("EcoPro BM", 9.96, WON + "114,800", "247540", "battery"),
        ("Samsung Biologics", 8.45, WON + "1,591,000", "207940", "bio"),
        ("Samsung Epis Hldgs", 7.93, WON + "490,000", "0126Z0", "bio"),
        ("Ecopro", 7.34, WON + "79,000", "086520", "battery"),
        ("Emart", 4.18, WON + "77,200", "139480", "consumer"),
        ("APR", 3.95, WON + "303,000", "278470", "consumer"),
        ("Celltrion", 3.56, WON + "232,500", "068270", "bio"),
        ("LG Energy Solution", 3.53, WON + "367,000", "373220", "battery"),
        ("Rainbow Robotics", 2.97, WON + "555,000", "277810", "other"),
        ("Samsung Electronics", -2.76, WON + "176,100", "005930", "chip"),
        ("SK hynix", -2.85, WON + "1,124,000", "000660", "chip"),
        ("SK Square", -3.25, WON + "684,000", "402340", "chip"),
        ("Samsung C&T", -3.55, WON + "299,000", "028260", "chip"),
        ("Samsung Elec-Mech", -3.58, WON + "888,000", "009150", "chip"),
    ]
    colour_of = {"battery": ACCENT, "bio": TEAL, "consumer": AMBER,
                 "other": NAVY, "chip": GREY}
    n = len(rows)
    ys = []
    labels = []
    for i, (name, change, close, code, group) in enumerate(rows):
        y = n - 1 - i
        ys.append(y)
        labels.append(name)
        colour = colour_of[group]
        ax.barh(y, change, height=0.64, color=colour, alpha=0.92,
                edgecolor=PAPER, linewidth=0.6, zorder=3)
        if change >= 0:
            ax.text(change + 0.8, y, PLUS + f"{change:.2f}%", va="center", ha="left",
                    fontsize=7.3, color=colour, fontweight="bold")
        else:
            ax.text(change - 0.8, y, MINUS + f"{abs(change):.2f}%", va="center", ha="right",
                    fontsize=7.3, color=INK_SOFT, fontweight="bold")
        ax.text(28.5, y, close, va="center", ha="right", fontsize=6.9, color=INK_SOFT)
        ax.text(30.2, y, code, va="center", ha="left", fontsize=6.3, color=MUTED)
    ax.axvline(0, color=INK_SOFT, lw=0.9, zorder=4)
    ax.set_xlim(-11.0, 38.0)
    ax.set_ylim(-0.75, n - 0.25)
    ax.set_yticks(ys)
    ax.set_yticklabels(labels, fontsize=7.4, color=INK)
    ax.tick_params(axis="y", length=0, pad=5)
    ax.set_xticks([-10, -5, 0, 5, 10, 15])
    ax.set_xticklabels([MINUS + "10", MINUS + "5", "0", "5", "10", "15%"],
                       fontsize=6.8)
    ax.grid(axis="x", color=LINE, lw=0.55, zorder=0)
    ax.tick_params(axis="x", length=0)
    bare(ax)
    ax.text(0.0, -0.085,
            "30 Dec 2026 close-to-close change, KRX regular session. Red: battery and materials. Teal: bio.\n"
            "Amber: retail and cosmetics. Dark: robot. Grey: chip-linked losers. KOSPI " + MINUS + "1.16% to 5,177.80\n"
            "(548 up, 318 down, 43 flat); KOSDAQ " + PLUS + "2.27% to 779.11 (1,191 up incl. 10 limit-ups, 475 down).\n"
            "Samsung Electronics and SK hynix traded " + WON + "3.557tn, 33.6% of KOSPI turnover; foreigners net sold\n"
            + WON + "274.0bn of Samsung Electronics. After-market quotes (20:00) differ: Samsung Electronics " + WON + "176,500\n"
            "(" + MINUS + "2.54%), SK hynix " + WON + "1,121,000 (" + MINUS + "3.11%), Samsung Biologics " + WON + "1,588,000.",
            transform=ax.transAxes, fontsize=6.7, color=INK_SOFT, va="top", ha="left",
            linespacing=1.40)
    panel_title(ax, "2", "30 December: chips sold; battery, bio, retail bought",
                "KRX regular-session close, 30 Dec 2026, 15:30 KST (Etoday, Yonhap, Businesskorea).")


def panel_flows(ax) -> None:
    rows = [
        ("Foreigners", -232.56, MINUS + WON + "232.6tn", "incl. Nextrade " + MINUS + WON + "262.6tn"),
        ("Other corporations", 89.21, PLUS + WON + "89.2tn", "incl. Nextrade +" + WON + "90tn"),
        ("Individuals", 88.19, PLUS + WON + "88.2tn", "incl. Nextrade +" + WON + "126.3tn"),
        ("Institutions", 54.49, PLUS + WON + "54.5tn", "incl. Nextrade +" + WON + "46.4tn"),
    ]
    n = len(rows)
    for i, (name, value, label, extra) in enumerate(rows):
        y = n - 1 - i
        colour = ACCENT if value >= 0 else GREY
        ax.barh(y, value, height=0.58, color=colour, alpha=0.90,
                edgecolor=PAPER, linewidth=0.6, zorder=3)
        if value >= 0:
            ax.text(value + 9, y + 0.16, label, va="center", ha="left",
                    fontsize=7.4, color=INK, fontweight="bold")
            ax.text(value + 9, y - 0.20, extra, va="center", ha="left",
                    fontsize=6.4, color=MUTED)
        else:
            ax.text(value - 9, y + 0.16, label, va="center", ha="right",
                    fontsize=7.4, color=INK_SOFT, fontweight="bold")
            ax.text(value - 9, y - 0.20, extra, va="center", ha="right",
                    fontsize=6.4, color=MUTED)
        ax.text(262, y, name, va="center", ha="left", fontsize=7.8, color=INK)
    ax.axvline(0, color=INK_SOFT, lw=0.8, zorder=4)
    ax.set_xlim(-330, 470)
    ax.set_ylim(-1.45, n - 0.25)
    ax.set_yticks([])
    ax.set_xticks([-200, -100, 0, 100, 200])
    ax.set_xticklabels([MINUS + "200", MINUS + "100", "0", "100", "200"], fontsize=6.8)
    ax.grid(axis="x", color=LINE, lw=0.55, zorder=0)
    ax.tick_params(axis="both", length=0)
    bare(ax)
    ax.text(0.0, -0.20,
            "Foreigners' " + MINUS + WON + "232.56tn is the largest annual net sale since 1998 (prior record " + WON + "34.59tn in 2008); sales of\n"
            "Samsung Electronics (" + WON + "93.93tn) and SK hynix (" + WON + "102.83tn) were " + WON + "196.75tn, 84.8% of the total. Retail bought\n"
            + WON + "96tn in May-June alone. KRX settlement incl. Nextrade: foreign " + MINUS + WON + "262.6tn, individuals +" + WON + "126.3tn, institutions\n"
            "+" + WON + "46.4tn, other corporations +" + WON + "90tn. KOSDAQ incl. Nextrade: institutions +" + WON + "11.5tn, foreigners " + MINUS + WON + "3.1tn, retail " + MINUS + WON + "2.4tn.\n"
            "2026 sector returns (KRX): KOSPI electrical & electronics +51.1%, medical & precision +37.3%, finance +20.6%; transport\n"
            "equipment & parts " + MINUS + "19.8%, machinery " + MINUS + "17.4%. KOSDAQ: non-metallic +12.8%, machinery +12.7%; general services " + MINUS + "38.0%, pharma " + MINUS + "37.5%.",
            transform=ax.transAxes, fontsize=6.7, color=INK_SOFT, va="top", ha="left",
            linespacing=1.55)
    panel_title(ax, "3", "2026 flows: foreigners sold " + WON + "232.6tn; buybacks took the other side",
                "KOSPI main board, KRX only (ex-Nextrade), 2026, in " + WON + "tn; red: net buying, grey: net selling.")


def panel_calendar(ax) -> None:
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xticks([])
    ax.set_yticks([])
    bare(ax)
    lines = [
        ("31 Dec", "Korea market closed. FOMC December minutes at 04:00 KST (US 30 Dec, 14:00 ET). Samsung's and SK hynix's China equipment licences expire."),
        ("1 Jan", "S.6088 Export Controls Modernization Act takes effect without signature; China's battery export VAT rebate zero (22 codes); three PV standards."),
        ("4 Jan", "First 2027 Seoul session: opening ceremony, regular open 10:00 KST (one hour late), close 15:30."),
        ("5-9 Jan", "CES 2027, Las Vegas: media days 4-5 Jan, show floor 6-9 Jan. Samsung SDS to show a robot orchestration platform."),
        ("11-14 Jan", "45th J.P. Morgan Healthcare Conference, San Francisco. Samsung Biologics and Celltrion among 15 listed Korean firms attending."),
        ("26-27 Jan", "FOMC decision (28 Jan 04:00 KST). CME FedWatch put a January hike near 83% on 29 Dec; Fed funds 4.00-4.25% since 9 Dec."),
        ("Early Jan", "Samsung Electronics' preliminary fourth-quarter results (usual timing; no date confirmed in the sources checked); December exports."),
    ]
    y = 0.985
    for date_label, body in lines:
        wrapped = textwrap.wrap(body, width=74)
        ax.text(0.0, y, date_label, fontsize=7.0, color=ACCENT, fontweight="bold",
                va="top", ha="left")
        ax.text(0.150, y, "\n".join(wrapped), fontsize=6.9, color=INK, va="top",
                ha="left", linespacing=1.42)
        y -= 0.139
    panel_title(ax, "4", "What to watch in early January 2027",
                "Dates in KST unless stated. Sources: Fed calendar, KRX notice 99303, CTA, JPMorgan.")


def main() -> Path:
    fig = plt.figure(figsize=(15.2, 16.4))
    gs = fig.add_gridspec(2, 2, left=0.068, right=0.958, top=0.808, bottom=0.252,
                          wspace=0.36, hspace=0.72, width_ratios=[1.0, 1.0])

    fig.text(0.068, 0.966,
             "2026: the KOSPI peaked at 9,114.55 in June and ended at 5,177.80, up 22.9%",
             fontsize=16.5, color=INK, fontweight="bold", va="top")
    fig.text(0.068, 0.933,
             "On the last session of the year, 30 December, the KOSPI fell 1.16% as chips were sold and bio, battery and retail stocks rose; the KOSDAQ rose 2.27% to 779.11",
             fontsize=9.3, color=INK_SOFT, va="top")
    fig.text(0.068, 0.908,
             "but fell 15.8% in 2026. For the year the KOSPI gained 22.9% after a first half of +101.1% and a second half of " + MINUS + "38.9%; the won closed at " + WON + "1,333.0.",
             fontsize=9.3, color=INK_SOFT, va="top")

    panel_year(fig.add_subplot(gs[0, 0]))
    panel_session(fig.add_subplot(gs[0, 1]))
    panel_flows(fig.add_subplot(gs[1, 0]))
    panel_calendar(fig.add_subplot(gs[1, 1]))

    fig.text(0.068, 0.112,
             "Seoul, 30 Dec close: KOSPI 5,177.80 (" + MINUS + "1.16%), KOSPI 200 786.79 (" + MINUS + "1.67%), KOSDAQ 779.11 (" + PLUS + "2.27%), won " + WON + "1,333.0 (" + PLUS + "2.7).",
             fontsize=7.9, color=INK_SOFT, va="top")
    fig.text(0.068, 0.094,
             "30 Dec KOSPI flows (15:35 provisional, KRX main board): retail +" + WON + "11,405.5bn, institutions " + MINUS + WON + "9,194.3bn (pension funds +" + WON + "3,331.3bn, financial investment " + MINUS + WON + "8,156.1bn),",
             fontsize=7.9, color=INK_SOFT, va="top")
    fig.text(0.068, 0.076,
             "foreigners " + MINUS + WON + "2,460.9bn. KOSDAQ: institutions +" + WON + "2,134.0bn, foreigners +" + WON + "800.9bn, retail " + MINUS + WON + "3,115.9bn. KOSPI turnover " + WON + "10.60tn, the lowest of 2026; KOSDAQ " + WON + "8.02tn.",
             fontsize=7.9, color=INK_SOFT, va="top")

    fig.text(0.068, 0.050,
             "Sources: Korea Exchange via Yonhap, Hankyung, Businesskorea, Herald Business, NewsPim, Edaily, Joongang, Newsis, Asiae, Etoday, FNNews, KRXVIZ; Bank of Korea ECOS 901Y014; TrendForce (29 Dec);",
             fontsize=6.8, color=MUTED, va="bottom")
    fig.text(0.068, 0.035,
             "US Federal Reserve; US House Energy and Commerce Committee; Korea National Data Office (Nov industrial activity); CTA; JPMorgan; DART. Not investment advice.",
             fontsize=6.8, color=MUTED, va="bottom")
    fig.text(0.068, 0.014,
             "Written after the 30 December 2026 Seoul close. Figures are the KRX regular-session close unless stated. No recommendation is made about any security named.",
             fontsize=6.8, color=MUTED, va="bottom")

    out = OUT / "korea-kospi-2026-year-end-review.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    return out


if __name__ == "__main__":
    print(main())
