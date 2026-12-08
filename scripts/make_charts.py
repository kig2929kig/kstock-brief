#!/usr/bin/env python3
"""Generate the three English infographics used in the K-Stock Brief launch articles.

All figures are the ones cited in the articles (checked 7-8 December 2026).
Run:  python3 scripts/make_charts.py
"""

from __future__ import annotations

import textwrap
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.ticker import FuncFormatter

OUT = Path(__file__).resolve().parent.parent / "assets" / "images"
OUT.mkdir(parents=True, exist_ok=True)

INK = "#101c28"
INK_SOFT = "#33414f"
MUTED = "#66727e"
PAPER = "#f7f5f0"
CARD = "#ffffff"
LINE = "#e2dcd1"
NAVY = "#0f1d2e"
NAVY_SOFT = "#1b3350"
ACCENT = "#b3122f"
ACCENT_SOFT = "#f3dfe3"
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


def chart_routes() -> Path:
    """A comparison matrix of the four practical ways to own Korean equities."""
    fig = plt.figure(figsize=(13.2, 7.6), dpi=200)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    ax.text(0.035, 0.945, "Four ways to own Korean equities", fontsize=31, fontweight="bold",
            color=INK, va="top")
    ax.text(0.035, 0.893,
            "What a non-Korean investor actually buys, what it costs, and how long it takes to start",
            fontsize=14, color=MUTED, va="top")
    ax.text(0.966, 0.945, "As of 8 Dec 2026", fontsize=12, color=MUTED, ha="right", va="top")

    cols = [
        ("Route", 0.035, 0.135),
        ("What you own", 0.215, 0.225),
        ("Annual cost", 0.455, 0.130),
        ("Setup", 0.605, 0.110),
        ("Best for", 0.735, 0.230),
    ]

    rows = [
        (
            "Korea ETF",
            "US-listed fund holding 75 Seoul shares, priced in USD",
            "0.09% – 0.59%",
            "Minutes",
            "One ticker, full index, no stock picking",
            "ETF",
        ),
        (
            "Korean ADR",
            "Depositary receipts on 9 Seoul companies (SKHY, KB, PKX…)",
            "Broker fee + FX",
            "Minutes",
            "Single names from a US account — but no Samsung",
            "ADR",
        ),
        (
            "Korean account",
            "The Seoul-listed shares themselves, in won",
            "0.20% sales tax + FX",
            "Days to weeks",
            "Full universe, local ETFs, real ownership",
            "DIRECT",
        ),
        (
            "Omnibus route",
            "Seoul shares held in your global broker's name",
            "Broker fee + FX",
            "Depends on broker",
            "One global login, Korean execution",
            "DIRECT",
        ),
    ]

    top = 0.845
    head_h = 0.052
    row_h = 0.150

    # header row
    ax.add_patch(Rectangle((0.035, top - head_h), 0.930, head_h, facecolor=NAVY, edgecolor="none"))
    for label, x, _ in cols:
        ax.text(x + 0.012, top - head_h / 2, label.upper(), fontsize=11.5, color="#e8e2d4",
                fontweight="bold", va="center", ha="left")

    for i, (route, own, cost, setup, best, kind) in enumerate(rows):
        y = top - head_h - (i + 1) * row_h
        face = CARD if i % 2 == 0 else "#fbf9f4"
        ax.add_patch(Rectangle((0.035, y), 0.930, row_h, facecolor=face, edgecolor=LINE, linewidth=0.8))

        # route name, with a coloured rule marking the type of access
        tag_color = ACCENT if kind == "DIRECT" else (NAVY_SOFT if kind == "ETF" else GOLD)
        kind_label = {"ETF": "Fund", "ADR": "Receipt", "DIRECT": "Direct"}[kind]
        ax.add_patch(Rectangle((cols[0][1] + 0.004, y + 0.020), 0.005, row_h - 0.040,
                               facecolor=tag_color, edgecolor="none"))
        ax.text(cols[0][1] + 0.020, y + row_h / 2 + 0.018, route, fontsize=15,
                fontweight="bold", color=INK, va="center")
        ax.text(cols[0][1] + 0.020, y + row_h / 2 - 0.030, kind_label, fontsize=9.5,
                color=tag_color, va="center", fontweight="bold")

        ax.text(cols[1][1], y + row_h / 2 + 0.006,
                textwrap.fill(own, 34), fontsize=12, color=INK_SOFT, va="center", linespacing=1.45)
        ax.text(cols[2][1], y + row_h / 2 + 0.006,
                textwrap.fill(cost, 15), fontsize=12.2, color=INK, va="center",
                fontweight="bold", linespacing=1.45)
        ax.text(cols[3][1], y + row_h / 2 + 0.006,
                textwrap.fill(setup, 13), fontsize=12, color=INK_SOFT, va="center", linespacing=1.45)
        ax.text(cols[4][1], y + row_h / 2 + 0.006,
                textwrap.fill(best, 30), fontsize=12, color=INK_SOFT, va="center", linespacing=1.45)

    ax.plot([0.035, 0.965], [0.205, 0.205], color=LINE, linewidth=1)

    ax.text(0.035, 0.170,
            "Key numbers behind the table",
            fontsize=10.8, fontweight="bold", color=INK, va="top")
    ax.text(0.035, 0.132,
            "EWY: $21.1bn, 0.59% fee, SK hynix 23.2% + Samsung 20.5% of the fund   ·   "
            "FLKR: $1.7bn, 0.09% fee   ·   KRX: 0.20% tax on sales   ·   Dividend withholding 22% (15% under a treaty)",
            fontsize=11.2, color=INK_SOFT, va="top")

    ax.text(0.035, 0.070,
            "Sources: iShares EWY holdings and product page (7 Dec 2026); Franklin FTSE South Korea ETF (30 Nov 2026); Korea Exchange; "
            "Korea Financial Services Commission; Income Tax Act and 2025 tax reform.",
            fontsize=9.4, color=MUTED, va="top")
    ax.text(0.035, 0.040,
            "For information only. Not investment advice. Fees are annual fund expenses; brokerage commissions and FX spreads are separate.",
            fontsize=9.4, color=MUTED, va="top")

    path = OUT / "korea-access-routes.png"
    fig.savefig(path, bbox_inches="tight", pad_inches=0.18)
    plt.close(fig)
    return path


def chart_memory() -> Path:
    """KOSPI's 2026 round trip next to the HBM revenue split."""
    fig = plt.figure(figsize=(13.2, 5.9), dpi=200)
    gs = fig.add_gridspec(1, 2, width_ratios=[1.55, 1], wspace=0.28,
                          left=0.065, right=0.965, top=0.80, bottom=0.16)

    # ---- left: KOSPI monthly closes -------------------------------------
    ax = fig.add_subplot(gs[0])
    months = ["Dec\n2025", "Jan", "Feb", "Mar", "Apr", "May", "Jun",
              "Jul", "Aug", "Sep", "Oct", "Nov", "Dec 8"]
    levels = [4214.17, 5224.36, 6244.13, 5052.46, 6598.87, 8476.15, 8476.48,
              6595.45, 6820.02, 6838.04, 5730.74, 5221.17, 5328.41]
    x = list(range(len(levels)))

    ax.fill_between(x, levels, min(levels) - 300, color=ACCENT, alpha=0.06)
    ax.plot(x, levels, color=ACCENT, linewidth=2.4, zorder=3)
    ax.scatter(x, levels, s=22, color=ACCENT, zorder=4)

    # record close, 22 June 2026
    ax.scatter([5 + 0.72], [9114.55], s=70, color=NAVY, zorder=5, marker="o")
    ax.plot([5 + 0.72, 5 + 0.72], [9114.55, 8476.48], color=NAVY, linewidth=1, linestyle=(0, (2, 2)))
    ax.annotate("Record close 9,114.55\n22 Jun 2026", xy=(5 + 0.72, 9114.55),
                xytext=(6.55, 9300), fontsize=10.8, color=NAVY, fontweight="bold",
                va="center", ha="left",
                arrowprops=dict(arrowstyle="-", color=NAVY, linewidth=0.8))
    ax.annotate("8 Dec: 5,328.41\n(+26.4% YTD)", xy=(12, 5328.41), xytext=(9.55, 4350),
                fontsize=10.8, color=INK_SOFT, va="center", ha="left",
                arrowprops=dict(arrowstyle="-", color=MUTED, linewidth=0.8))

    ax.set_title("KOSPI in 2026: to 9,114 and back", fontsize=19, fontweight="bold",
                 loc="left", color=INK, pad=34)
    ax.text(0, 1.055, "Month-end closes, index points; the June peak is the record intraday-month close",
            transform=ax.transAxes, fontsize=10.8, color=MUTED)
    ax.set_xticks(x)
    ax.set_xticklabels(months, fontsize=10)
    ax.set_ylim(3800, 9800)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:,.0f}"))
    ax.grid(axis="y", color=LINE, linewidth=0.8)
    ax.set_axisbelow(True)
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)

    # ---- right: HBM revenue share ---------------------------------------
    ax2 = fig.add_subplot(gs[1])
    names = ["SK hynix", "Samsung", "Micron"]
    shares = [50, 33, 18]
    colors = [ACCENT, NAVY, "#9aa7b5"]
    y = [2, 1, 0]
    ax2.barh(y, shares, height=0.52, color=colors, zorder=3)
    for yi, value in zip(y, shares):
        ax2.text(value + 1.6, yi, f"{value}%", va="center", fontsize=15, fontweight="bold", color=INK)
    ax2.set_yticks(y)
    ax2.set_yticklabels(names, fontsize=12.5, color=INK)
    ax2.tick_params(axis="y", pad=10)
    ax2.set_xlim(0, 60)
    ax2.set_xticks([0, 20, 40, 60])
    ax2.set_xticklabels(["0", "20", "40", "60%"], fontsize=10)
    ax2.set_title("HBM revenue share, Q2 2026", fontsize=19, fontweight="bold",
                  loc="left", color=INK, pad=34)
    ax2.text(0, 1.055, "Counterpoint Research; shares may not sum to 100% after rounding",
             transform=ax2.transAxes, fontsize=10.8, color=MUTED)
    ax2.grid(axis="x", color=LINE, linewidth=0.8)
    ax2.set_axisbelow(True)
    for spine in ("top", "right", "left"):
        ax2.spines[spine].set_visible(False)

    fig.text(0.065, 0.035,
             "Sources: Korea Exchange and Bank of Korea ECOS month-end closes; TickerStat (8 Dec 2026) for the year-to-date level; "
             "Counterpoint Research via Seoul Economic Daily (3 Sep 2026).",
             fontsize=9.2, color=MUTED)
    fig.text(0.065, 0.012, "For information only. Not investment advice.",
             fontsize=9.2, color=MUTED)

    path = OUT / "korea-memory-duopoly.png"
    fig.savefig(path, bbox_inches="tight", pad_inches=0.18)
    plt.close(fig)
    return path


def chart_industries() -> Path:
    """Order backlogs and 2026 order intake for Korea's big three shipyards."""
    fig = plt.figure(figsize=(13.2, 5.8), dpi=200)
    gs = fig.add_gridspec(1, 2, width_ratios=[1, 1], wspace=0.46,
                          left=0.19, right=0.965, top=0.80, bottom=0.17)

    names = ["HD Korea Shipbuilding\n& Offshore Engineering", "Samsung Heavy\nIndustries", "Hanwha Ocean"]
    backlog = [72.36, 34.90, 31.71]
    orders = [19.1, 12.4, 7.72]
    colors = [ACCENT, NAVY, GOLD]

    ax = fig.add_subplot(gs[0])
    y = [2, 1, 0]
    ax.barh(y, backlog, height=0.5, color=colors, zorder=3)
    for yi, value in zip(y, backlog):
        ax.text(value + 1.6, yi, f"KRW {value:,.1f}tn", va="center", fontsize=13.5,
                fontweight="bold", color=INK)
    ax.set_yticks(y)
    ax.set_yticklabels(names, fontsize=11.5, color=INK)
    ax.tick_params(axis="y", pad=8)
    ax.set_xlim(0, 112)
    ax.set_xticks([0, 20, 40, 60, 80, 100])
    ax.set_title("Order backlog, 30 Sep 2026", fontsize=19, fontweight="bold", loc="left", pad=34)
    ax.text(0, 1.06, "Shipbuilding and offshore order value not yet recognised as revenue",
            transform=ax.transAxes, fontsize=10.8, color=MUTED)
    ax.grid(axis="x", color=LINE, linewidth=0.8)
    ax.set_axisbelow(True)
    for spine in ("top", "right", "left"):
        ax.spines[spine].set_visible(False)

    ax2 = fig.add_subplot(gs[1])
    ax2.barh(y, orders, height=0.5, color=colors, zorder=3)
    for yi, value in zip(y, orders):
        ax2.text(value + 0.35, yi, f"${value:,.2f}bn", va="center", fontsize=13.5,
                 fontweight="bold", color=INK)
    ax2.set_yticks(y)
    ax2.set_yticklabels(["HD Hyundai\n(shipbuilding)", "Samsung Heavy\nIndustries", "Hanwha Ocean"],
                        fontsize=11.5, color=INK)
    ax2.set_xlim(0, 23)
    ax2.set_title("New orders won, Jan–Sep 2026", fontsize=19, fontweight="bold", loc="left", pad=34)
    ax2.text(0, 1.06, "HD Hyundai took 176 vessels, above its full-year target",
             transform=ax2.transAxes, fontsize=10.8, color=MUTED)
    ax2.grid(axis="x", color=LINE, linewidth=0.8)
    ax2.set_axisbelow(True)
    for spine in ("top", "right", "left"):
        ax2.spines[spine].set_visible(False)

    fig.text(0.035, 0.075,
             "Defense is lumpier: Korea's arms export orders reached $10.1bn in the first eleven months of 2026,",
             fontsize=10.5, color=INK_SOFT)
    fig.text(0.035, 0.048,
             "about 66% of the $15.4bn booked in all of 2025 — while the big four's Q3 operating profit fell 33% year on year.",
             fontsize=10.5, color=INK_SOFT)
    fig.text(0.035, 0.012,
             "Sources: company Q3 2026 filings (DART); MoneyToday and Financial News (Oct–Nov 2026); Kukmin Daily (3 Dec 2026). "
             "For information only. Not investment advice.",
             fontsize=9, color=MUTED)

    path = OUT / "korea-defense-shipbuilding.png"
    fig.savefig(path, bbox_inches="tight", pad_inches=0.18)
    plt.close(fig)
    return path


if __name__ == "__main__":
    for p in (chart_routes(), chart_memory(), chart_industries()):
        print(p)
