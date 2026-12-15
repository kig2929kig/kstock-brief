#!/usr/bin/env python3
"""Generate the infographic for the 15 December 2026 K-Stock Brief.

Every figure is one cited in the article:
  - KOSPI investor-type net flows, 14 December 2026 (provisional KRX figures
    published at 15:45): foreigners -965.2bn won, individuals -391.5bn,
    institutions +418.5bn, other corporations +938.2bn; of that corporate line,
    887.0bn was SK hynix's own buyback (the stock-level residual published by
    Newsis from Korea Exchange data)
  - the same four lines on 15 December 2026: foreigners -2,802.9bn,
    individuals +1,690.5bn, institutions +301.5bn, other corporations +810.9bn
    (Korea Exchange investor-type data at the close)
  - SK hynix's remaining buyback quantity on 15 December: 120,000 shares of the
    14,920,000 declared on 28 October 2026, worth at most about 139bn won at the
    closing price of 1,155,000 won
  - the programme: 14,800,000 shares (99.2%) bought for 18.2723tn won by
    14 December, an average of 1,234,614 won a share; deadline 28 January 2027
  - 15 December closes: KOSPI 5,010.04 (-2.36%), KOSDAQ 740.52 (+0.86%), bank
    sector -6.71% with Hana -7.77%, Shinhan -7.40%, KB -7.14%, Woori -6.57%,
    IBK -4.32%; USD/KRW 1,344.4 (+22.1) at the 15:30 close

Run:  python3 scripts/make_chart_buyback_end.py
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

MONDAY = [("Foreigners", -965.2), ("Individuals", -391.5), ("Institutions", 418.5),
          ("Other corps", 938.2)]
TUESDAY = [("Foreigners", -2802.9), ("Individuals", 1690.5), ("Institutions", 301.5),
           ("Other corps", 810.9)]

BANKS = [("Hana Financial", -7.77), ("Shinhan", -7.40), ("KB Financial", -7.14),
         ("Woori Financial", -6.57), ("Industrial Bank", -4.32)]

KOSPI_CLOSE = "5,010.04"
KOSPI_PCT = MINUS + "2.36%"
KOSDAQ_CLOSE = "740.52"
FX_CLOSE = "\u20a91,344.4"


def make_chart() -> Path:
    fig = plt.figure(figsize=(13.6, 9.0), dpi=200)
    hax = fig.add_axes([0, 0, 1, 1])
    hax.set_xlim(0, 1)
    hax.set_ylim(0, 1)
    hax.axis("off")

    # ---------------------------------------------------------------- header
    hax.text(0.026, 0.978,
             "One treasury on Monday. A crowd of issuers on Tuesday.",
             fontsize=16.8, fontweight="bold", color=INK, va="top")
    hax.text(
        0.026, 0.932,
        "The KOSPI's \u201cother corporation\u201d line bought \u20a9938bn on 14 December and \u20a9811bn on 15 December.\n"
        "On Monday \u20a9887bn of it was SK hynix. On Tuesday the programme had 120,000 shares left: at most \u20a9139bn.",
        fontsize=11.4, color=MUTED, va="top", linespacing=1.62,
    )
    hax.text(0.974, 0.978, "As of 15 December 2026, close", fontsize=10.4, color=MUTED,
             ha="right", va="top")
    hax.plot([0.026, 0.974], [0.872, 0.872], color=LINE, linewidth=1)

    # ------------------------------------- left top: the four lines, two days
    hax.text(0.030, 0.848, "The same four lines, two sessions", fontsize=14.2,
             fontweight="bold")
    hax.text(0.030, 0.822,
             "KOSPI cash market, net buying, \u20a9bn. Monday 14 December against Tuesday 15 December.",
             fontsize=9.0, color=MUTED)

    ax = fig.add_axes([0.058, 0.655, 0.462, 0.150])
    ax.set_facecolor("none")
    ax.patch.set_visible(False)
    for side in ("top", "right", "left", "bottom"):
        ax.spines[side].set_visible(False)
    ax.set_xlim(-0.6, 3.6)
    ax.set_ylim(-3100, 2200)
    ax.set_yticks([-2000, -1000, 0, 1000, 2000])
    ax.set_yticklabels([MINUS + "2,000", MINUS + "1,000", "0", "1,000", "2,000"],
                       fontsize=7.4)
    ax.tick_params(axis="y", length=0, pad=1)
    ax.set_xticks([])
    ax.axhline(0, color=GREY, linewidth=1.0, zorder=2)

    width = 0.34
    for i, ((_l1, mon), (_l2, tue)) in enumerate(zip(MONDAY, TUESDAY)):
        ax.bar(i - width / 2 - 0.02, mon, width=width, color=GREY, zorder=3)
        colour = ACCENT if tue < 0 else NAVY
        ax.bar(i + width / 2 + 0.02, tue, width=width, color=colour, zorder=3)
        for value, offset, col, weight in (
            (mon, -width / 2 - 0.02, MUTED, "normal"),
            (tue, width / 2 + 0.02, colour, "bold"),
        ):
            sign = "+" if value > 0 else MINUS
            ax.text(i + offset, value + (110 if value > 0 else -110),
                    f"{sign}{abs(value):,.0f}", ha="center",
                    va="bottom" if value > 0 else "top",
                    fontsize=7.2, color=col, fontweight=weight, zorder=4)

    centres = [0.0935, 0.2029, 0.3123, 0.4217]
    for (label, _v), x in zip(MONDAY, centres):
        hax.text(x, 0.638, label, fontsize=8.6, color=INK_SOFT, ha="center", va="top")

    hax.add_patch(FancyBboxPatch((0.058, 0.598), 0.017, 0.008,
                                 boxstyle="square,pad=0", linewidth=0, facecolor=GREY))
    hax.text(0.081, 0.598, "Monday", fontsize=7.6, color=MUTED, va="bottom")
    hax.add_patch(FancyBboxPatch((0.160, 0.598), 0.017, 0.008,
                                 boxstyle="square,pad=0", linewidth=0, facecolor=NAVY))
    hax.text(0.183, 0.598, "Tuesday", fontsize=7.6, color=MUTED, va="bottom")
    hax.text(0.058, 0.578,
             "The four lines sum to zero each day. Tuesday's colours follow the sign of the bar.",
             fontsize=7.4, color=MUTED, va="bottom")

    # --------------------------------------- left middle: the two residuals
    for r, (day, total, hynix, note) in enumerate([
        ("14 December", "\u20a9938.2bn", "\u20a9887.0bn", "SK hynix bought 750,000 shares that session"),
        ("15 December", "\u20a9810.9bn", "\u2264\u20a9139bn", "the programme had 120,000 shares left to buy"),
    ]):
        y = 0.500 - r * 0.072
        hax.add_patch(FancyBboxPatch((0.030, y), 0.548, 0.062,
                                     boxstyle="round,pad=0.004,rounding_size=0.008",
                                     linewidth=1, edgecolor=LINE, facecolor=CARD))
        hax.text(0.044, y + 0.044, day, fontsize=9.8, fontweight="bold", va="center")
        hax.text(0.044, y + 0.017, note, fontsize=7.6, color=MUTED, va="center")
        hax.text(0.330, y + 0.042, f"line {total}", fontsize=8.6, color=INK_SOFT,
                 ha="left", va="center")
        hax.text(0.330, y + 0.015, f"of which SK hynix {hynix}", fontsize=8.6,
                 color=ACCENT if r == 1 else NAVY, fontweight="bold", ha="left", va="center")

    # --------------------------------------- right: the buyback's last mile
    hax.text(0.640, 0.848, "The last mile of the \u20a920tn programme", fontsize=14.2,
             fontweight="bold")
    hax.text(0.640, 0.822,
             "14,800,000 of 14,920,000 shares by 14 December, for \u20a918.2723tn.",
             fontsize=9.0, color=MUTED)

    nodes = [
        ("28 Oct", "Board approves 14.92m shares and \u20a920.00tn.", NAVY),
        ("29 Oct", "Buying begins, 350,000 shares a day.", NAVY),
        ("30 Nov", "Daily order doubles to 700,000 shares.", GOLD),
        ("11 Dec", "14.05m bought: 94.2% of the target.", INK_SOFT),
        ("14 Dec", "750,000 more. 14.80m: 99.2%.", INK_SOFT),
        ("15 Dec", "The order is the last 120,000 shares.", ACCENT),
        ("28 Jan", "The deadline the company set itself, unused.", GREY),
    ]
    top_y, step = 0.792, 0.0315
    x_line = 0.660
    hax.plot([x_line, x_line], [top_y + 0.008, top_y - step * (len(nodes) - 1) - 0.010],
             color=LINE, linewidth=2.0, zorder=1)
    for i, (date, note, colour) in enumerate(nodes):
        y = top_y - step * i
        key = colour in (ACCENT, NAVY)
        hax.scatter([x_line], [y], s=58 if key else 40, color=colour,
                    edgecolor=CARD, linewidth=1.6, zorder=3)
        hax.text(0.640, y, date, fontsize=8.6, fontweight="bold", color=INK,
                 ha="right", va="center")
        hax.text(0.674, y, note, fontsize=8.2,
                 color=INK_SOFT if colour != GREY else MUTED, va="center")

    # progress bar under the timeline
    pbar_x, pbar_y, pbar_w, pbar_h = 0.640, 0.506, 0.300, 0.026
    hax.text(0.640, 0.556, "Shares bought of the 14.92m declared", fontsize=8.8,
             color=INK_SOFT, va="bottom")
    hax.add_patch(FancyBboxPatch((pbar_x, pbar_y), pbar_w, pbar_h,
                                 boxstyle="round,pad=0.002,rounding_size=0.006",
                                 linewidth=0, facecolor="#e8e2d7"))
    hax.add_patch(FancyBboxPatch((pbar_x, pbar_y), pbar_w * 0.992, pbar_h,
                                 boxstyle="round,pad=0.002,rounding_size=0.006",
                                 linewidth=0, facecolor=NAVY))
    hax.text(pbar_x, pbar_y + pbar_h + 0.006, "99.20%", fontsize=10.2,
             fontweight="bold", color=NAVY, va="bottom")
    hax.text(pbar_x + pbar_w, pbar_y + pbar_h + 0.006, "120,000 shares left",
             fontsize=9.6, fontweight="bold", color=ACCENT, va="bottom", ha="right")
    hax.text(pbar_x, pbar_y - 0.014,
             "\u20a918.2723tn spent at an average of \u20a91,234,614 a share.",
             fontsize=7.6, color=MUTED, va="top")
    hax.text(pbar_x, pbar_y - 0.032,
             "What remains is 120,000 shares: \u2264\u20a9139bn at 15 December's close.",
             fontsize=7.6, color=MUTED, va="top")
    hax.text(pbar_x, pbar_y - 0.050,
             "Half the programme is for cancellation, half for employee shares.",
             fontsize=7.6, color=MUTED, va="top")

    # ---------------------------------------------- left bottom: the banks
    hax.text(0.030, 0.372, "What fell harder than the chips", fontsize=14.2,
             fontweight="bold")
    hax.text(0.030, 0.346,
             "Banks, closing prices on 15 December. The sector was down 6.71% with all eleven lower.",
             fontsize=8.8, color=MUTED)

    bar_x0, bar_w, max_drop = 0.150, 0.280, 12.0
    for i, (name, pct) in enumerate(BANKS):
        y = 0.308 - i * 0.038
        hax.text(0.140, y, name, fontsize=8.4, color=INK_SOFT, ha="right", va="center")
        length = bar_w * abs(pct) / max_drop
        hax.add_patch(FancyBboxPatch((bar_x0, y - 0.009), length, 0.018,
                                     boxstyle="square,pad=0", linewidth=0, facecolor=ACCENT,
                                     alpha=0.90 if i < 2 else 0.55))
        hax.text(bar_x0 + length + 0.008, y, f"{MINUS}{abs(pct):.2f}%", fontsize=8.4,
                 color=ACCENT, fontweight="bold", va="center")

    hax.text(0.030, 0.126,
             "A 10 December capital rule for high-risk mortgages, a rate cycle read as a growth risk,",
             fontsize=7.4, color=INK_SOFT, va="bottom")
    hax.text(0.030, 0.108,
             "and fourth-quarter earnings nobody has seen yet.",
             fontsize=7.4, color=INK_SOFT, va="bottom")

    # --------------------------------------------------------- right tiles
    tiles = [
        ("KOSPI close", KOSPI_CLOSE, f"{KOSPI_PCT} on the day, low 4,899.99", ACCENT),
        ("KOSDAQ close", KOSDAQ_CLOSE, "+0.86% on the day, at its high", TEAL),
        ("Foreigners, 8th session", MINUS + "\u20a92.80tn", "individuals bought \u20a91.69tn", ACCENT),
        ("USD/KRW", FX_CLOSE, "+\u20a922.1 on the day", GOLD),
    ]
    for i, (label, value, note, colour) in enumerate(tiles):
        x = 0.640 + (i % 2) * 0.172
        y = 0.292 - (i // 2) * 0.088
        hax.add_patch(FancyBboxPatch((x, y), 0.160, 0.078,
                                     boxstyle="round,pad=0.004,rounding_size=0.008",
                                     linewidth=1, edgecolor=LINE, facecolor=CARD))
        hax.plot([x + 0.009, x + 0.009], [y + 0.011, y + 0.074], color=colour,
                 linewidth=2.2, solid_capstyle="round")
        hax.text(x + 0.020, y + 0.068, label, fontsize=7.4, color=MUTED, va="top")
        hax.text(x + 0.030, y + 0.044, value, fontsize=12.4, fontweight="bold",
                 color=INK, va="top")
        hax.text(x + 0.020, y + 0.015, note, fontsize=7.2, color=INK_SOFT, va="top")

    # ------------------------------------------------------------- footer
    hax.text(
        0.026, 0.076,
        "Flows: Korea Exchange investor-type data, 14 December 2026 (provisional, 15:45) and 15 December 2026 (close). The SK hynix share of Monday's corporate line is the "
        "stock-level residual published by Newsis from exchange data.",
        fontsize=7.0, color=MUTED, va="bottom",
    )
    hax.text(
        0.026, 0.058,
        "Buyback: SK hynix disclosures of 28 October 2026 (14,920,000 shares, \u20a920,000.77bn, 29 October \u2013 28 January 2027) and exchange fill data to 14 December 2026. "
        "Sector and stock moves: Korea Exchange, 15 December 2026.",
        fontsize=7.0, color=MUTED, va="bottom",
    )
    hax.text(
        0.026, 0.040,
        "USD/KRW is the 15:30 Seoul close. Bank moves are closing prices. Figures checked against the 15 December close. Not investment advice.",
        fontsize=7.0, color=MUTED, va="bottom",
    )

    out = OUT / "korea-kospi-buyback-end-2026.png"
    fig.savefig(out, dpi=200, facecolor=PAPER)
    plt.close(fig)
    return out


if __name__ == "__main__":
    print(make_chart())
