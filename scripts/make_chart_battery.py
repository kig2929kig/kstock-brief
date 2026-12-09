#!/usr/bin/env python3
"""Generate the infographic for the K-battery and ESS brief (9 December 2026).

Every figure is the one cited in the article:
  - global energy-storage installations, BloombergNEF H2 2026 outlook
  - third-quarter 2026 operating profit and the US production credit inside it,
    from the companies' own results releases (LG Energy Solution 3 Nov 2026,
    Samsung SDI 29 Oct 2026, SK Innovation 29 Oct 2026)
  - Hyundai Motor Group battery purchases by supplier, January-September 2025
    against January-September 2026, Samsung Securities data via Chosun Biz

Run:  python3 scripts/make_chart_battery.py
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

OUT = Path(__file__).resolve().parent.parent / "assets" / "images"
OUT.mkdir(parents=True, exist_ok=True)

INK = "#101c28"
INK_SOFT = "#33414f"
MUTED = "#66727e"
PAPER = "#f7f5f0"
LINE = "#e2dcd1"
NAVY = "#0f1d2e"
NAVY_SOFT = "#1b3350"
GREY = "#9aa7b5"
ACCENT = "#b3122f"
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


def chart_battery() -> Path:
    fig = plt.figure(figsize=(13.6, 7.4), dpi=200)

    # --------------------------------------------------------------- header
    hax = fig.add_axes([0, 0, 1, 1])
    hax.set_xlim(0, 1)
    hax.set_ylim(0, 1)
    hax.axis("off")
    hax.text(0.026, 0.978, "The new customer is a data centre", fontsize=27,
             fontweight="bold", color=INK, va="top")
    hax.text(0.026, 0.912,
             "Storage demand sets a record every year, almost half of the two majors' profit is a US\n"
             "production credit, and their largest customer is shifting to Chinese LFP cells.",
             fontsize=12.2, color=MUTED, va="top", linespacing=1.6)
    hax.text(0.974, 0.978, "As of 9 December 2026", fontsize=10.6, color=MUTED,
             ha="right", va="top")
    hax.plot([0.026, 0.974], [0.842, 0.842], color=LINE, linewidth=1)

    # ------------------------------------- panel 1: storage installations
    ax1 = fig.add_axes([0.062, 0.30, 0.245, 0.45])
    ax1.set_facecolor(PAPER)
    for side in ("top", "right"):
        ax1.spines[side].set_visible(False)
    years = ["2025", "2026F", "2027F"]
    values = [307, 535, 638]
    colors = [GREY, NAVY_SOFT, NAVY]
    bars = ax1.bar(years, values, color=colors, width=0.58)
    for bar, value in zip(bars, values):
        ax1.text(bar.get_x() + bar.get_width() / 2, value + 16, f"{value}",
                 ha="center", va="bottom", fontsize=13, fontweight="bold", color=INK)
    ax1.set_ylim(0, 740)
    ax1.set_yticks([0, 200, 400, 600])
    ax1.set_ylabel("GWh installed per year", fontsize=9.6, labelpad=6)
    ax1.tick_params(axis="both", labelsize=10.4, length=0)
    ax1.grid(axis="y", color=LINE, linewidth=0.8)
    ax1.set_axisbelow(True)
    ax1.text(0, 1.135, "1. Storage installations", transform=ax1.transAxes,
             fontsize=14.4, fontweight="bold", color=INK, va="bottom")
    ax1.text(0, 1.055, "Global, all energy-storage systems, excluding pumped hydro",
             transform=ax1.transAxes, fontsize=9.4, color=MUTED, va="bottom")
    ax1.set_xlim(-0.62, 3.02)
    ax1.annotate("", xy=(2.46, 638), xytext=(2.46, 307),
                 arrowprops=dict(arrowstyle="<->", color=MUTED, linewidth=0.9))
    ax1.text(2.54, 472, "+108%", fontsize=9.6, fontweight="bold", color=MUTED,
             ha="left", va="center")

    # --------------------------- panel 2: profit and the US credit in it
    ax2 = fig.add_axes([0.395, 0.30, 0.245, 0.45])
    ax2.set_facecolor(PAPER)
    for side in ("top", "right"):
        ax2.spines[side].set_visible(False)
    names = ["SK On", "Samsung SDI", "LG Energy\nSolution"]
    total = [-80.5, 407.8, 756.0]
    credit = [0.0, 122.5, 416.9]
    positions = [0, 1, 2]
    width = 0.34
    b1 = ax2.bar([p - width / 2 for p in positions], total, width=width,
                 color=[GREY, NAVY, NAVY], edgecolor="none", label="Operating profit")
    b2 = ax2.bar([p + width / 2 for p in positions], credit, width=width,
                 color=GOLD, edgecolor="none", label="of which US production credit")
    for pos, value, cred in zip(positions, total, credit):
        va = "bottom" if value >= 0 else "top"
        ax2.text(pos - width / 2, value + (16 if value >= 0 else -16),
                 f"{value:,.1f}", ha="center", va=va, fontsize=10.6,
                 fontweight="bold", color=INK)
        if cred:
            ax2.text(pos + width / 2, cred + 16, f"{cred:,.1f}", ha="center",
                     va="bottom", fontsize=10.6, fontweight="bold", color=GOLD)
        else:
            ax2.text(pos + width / 2, 8, "none", ha="center", va="bottom",
                     fontsize=9.4, color=MUTED)
    ax2.axhline(0, color=INK_SOFT, linewidth=1.0)
    ax2.set_xticks(positions)
    ax2.set_xticklabels(names, fontsize=10.0)
    ax2.set_ylim(-190, 900)
    ax2.set_yticks([-100, 0, 300, 600, 900])
    ax2.set_ylabel("KRW bn", fontsize=9.6, labelpad=6)
    ax2.tick_params(axis="both", labelsize=10.0, length=0)
    ax2.grid(axis="y", color=LINE, linewidth=0.8)
    ax2.set_axisbelow(True)
    ax2.text(0, 1.135, "2. The quarter behind it", transform=ax2.transAxes,
             fontsize=14.4, fontweight="bold", color=INK, va="bottom")
    ax2.text(0, 1.055, "Third quarter 2026 operating profit; gold is the US credit inside it",
             transform=ax2.transAxes, fontsize=9.4, color=MUTED, va="bottom")
    # ------------------------------ panel 3: Hyundai purchases by supplier
    ax3 = fig.add_axes([0.728, 0.30, 0.245, 0.45])
    ax3.set_facecolor(PAPER)
    for side in ("top", "right"):
        ax3.spines[side].set_visible(False)
    suppliers = ["SK On", "LG Energy\nSolution", "CATL"]
    prev = [52, 32, 13]
    now = [38, 30, 29]
    positions = [0, 1, 2]
    w = 0.34
    ax3.bar([p - w / 2 for p in positions], prev, width=w, color=GREY,
            edgecolor="none", label="Jan-Sep 2025")
    ax3.bar([p + w / 2 for p in positions], now, width=w, color=ACCENT,
            edgecolor="none", label="Jan-Sep 2026")
    for pos, a, b in zip(positions, prev, now):
        ax3.text(pos - w / 2, a + 1.4, f"{a}%", ha="center", va="bottom",
                 fontsize=10.2, color=INK_SOFT)
        ax3.text(pos + w / 2, b + 1.4, f"{b}%", ha="center", va="bottom",
                 fontsize=10.2, fontweight="bold", color=ACCENT)
    ax3.set_xticks(positions)
    ax3.set_xticklabels(suppliers, fontsize=10.0)
    ax3.set_ylim(0, 66)
    ax3.set_yticks([0, 20, 40, 60])
    ax3.set_ylabel("% of group purchases", fontsize=9.6, labelpad=6)
    ax3.tick_params(axis="both", labelsize=10.0, length=0)
    ax3.grid(axis="y", color=LINE, linewidth=0.8)
    ax3.set_axisbelow(True)
    ax3.text(0, 1.135, "3. The customer moves", transform=ax3.transAxes,
             fontsize=14.4, fontweight="bold", color=INK, va="bottom")
    ax3.text(0, 1.055, "Hyundai Motor Group's battery purchases by supplier",
             transform=ax3.transAxes, fontsize=9.4, color=MUTED, va="bottom")

    # legend for panel 3
    ax3.add_patch(Rectangle((0.60, 0.862), 0.050, 0.030, transform=ax3.transAxes,
                            facecolor=GREY, edgecolor="none", clip_on=False))
    ax3.text(0.675, 0.877, "2025", transform=ax3.transAxes, fontsize=9.2,
             color=INK_SOFT, va="center")
    ax3.add_patch(Rectangle((0.60, 0.792), 0.050, 0.030, transform=ax3.transAxes,
                            facecolor=ACCENT, edgecolor="none", clip_on=False))
    ax3.text(0.675, 0.807, "2026", transform=ax3.transAxes, fontsize=9.2,
             color=INK_SOFT, va="center")

    # --------------------------------------------------------------- notes
    hax.plot([0.026, 0.974], [0.212, 0.212], color=LINE, linewidth=1)
    hax.text(0.026, 0.188,
             "1. Installed capacity, not cell shipments; 2026 and 2027 are BloombergNEF's forecasts. "
             "Its United States series runs from 51 GWh in 2023 to 485 GWh in 2030 and 976 GWh in 2035.",
             fontsize=9.0, color=MUTED, va="top")
    hax.text(0.026, 0.148,
             "2. Consolidated operating profit. The credit is the US Inflation Reduction Act section 45X "
             "advanced manufacturing production credit, which the companies now report inside revenue.\n"
             "SK On does not disclose it separately. It is 55% of LGES operating profit and 30% of Samsung "
             "SDI's; excluding it, LGES earned 339.1 and Samsung SDI 285.3.",
             fontsize=8.8, color=MUTED, va="top", linespacing=1.5)
    hax.text(0.026, 0.090,
             "3. Share of the group's battery purchase volume; Samsung Securities estimates, not company "
             "disclosures. In Europe over the same period SK On fell from 36% to 22%, LGES from 47% to 40% "
             "and CATL rose from 18% to 35%.",
             fontsize=9.0, color=MUTED, va="top")
    hax.text(0.026, 0.050,
             "Sources: BloombergNEF Energy Storage Market Outlook H2 2026 (22 Oct 2026); LG Energy Solution "
             "results release (3 Nov 2026) and review report; Samsung SDI results release (29 Oct 2026); "
             "SK Innovation results release (29 Oct 2026); Chosun Biz (8 Dec 2026) citing Samsung Securities.",
             fontsize=9.0, color=MUTED, va="top")
    hax.text(0.026, 0.016,
             "For information only. Not investment advice. Forecasts are estimates and can change.",
             fontsize=9.0, color=MUTED, va="top")

    path = OUT / "korea-battery-ess-data-centres.png"
    fig.savefig(path, bbox_inches="tight", pad_inches=0.16)
    plt.close(fig)
    return path


if __name__ == "__main__":
    print(chart_battery())
