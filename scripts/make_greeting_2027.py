#!/usr/bin/env python3
"""Generate the New Year greeting card that closes K-Stock Brief #31.

The site's validator keeps every text file English-only, so the Korean
New Year greeting (and the year's hanja name) is drawn into this image
with a Korean-capable font; the article text carries the romanised
greeting and the English wish.
"""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyBboxPatch

OUT = Path(__file__).resolve().parent.parent / "assets" / "images"
OUT.mkdir(parents=True, exist_ok=True)

PAPER = "#f7f5f0"
INK = "#101c28"
INK_SOFT = "#33414f"
MUTED = "#66727e"
ACCENT = "#b3122f"
LINE = "#ddd5c7"

KR_SERIF = "/usr/share/fonts/pickle-hwp/NotoSerifCJKkr-Regular.ttf"
KR_SANS = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"


def main() -> Path:
    serif = font_manager.FontProperties(fname=KR_SERIF)
    sans = font_manager.FontProperties(fname=KR_SANS, size=11)

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "text.color": INK,
        "figure.facecolor": PAPER,
        "savefig.facecolor": PAPER,
        "text.parse_math": False,
    })

    fig = plt.figure(figsize=(12.0, 4.3))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    # outer card frame
    ax.add_patch(FancyBboxPatch((0.025, 0.055), 0.95, 0.89,
                                boxstyle="round,pad=0,rounding_size=0.012",
                                linewidth=1.1, edgecolor=LINE, facecolor="none"))
    ax.add_patch(FancyBboxPatch((0.034, 0.09), 0.932, 0.82,
                                boxstyle="round,pad=0,rounding_size=0.01",
                                linewidth=0.6, edgecolor=LINE, facecolor="none"))

    # small red seal with the year's two characters
    ax.add_patch(FancyBboxPatch((0.838, 0.365), 0.088, 0.27,
                                boxstyle="round,pad=0,rounding_size=0.012",
                                linewidth=0, facecolor=ACCENT))
    ax.text(0.882, 0.50, "\u4e01\u672a", fontproperties=serif, fontsize=31,
            color=PAPER, ha="center", va="center")

    ax.text(0.075, 0.865, "K - S T O C K   B R I E F   ·   3 1   D E C E M B E R   2 0 2 6",
            fontsize=8.4, color=MUTED, ha="left", va="center")
    ax.text(0.075, 0.775, "2027  ·  YEAR OF THE RED SHEEP  ·  JEONGMI (JEONG-MI)",
            fontsize=8.4, color=ACCENT, ha="left", va="center", fontweight="bold")

    ax.text(0.075, 0.585, "\uc0c8\ud574 \ubcf5 \ub9ce\uc774 \ubc1b\uc73c\uc138\uc694!",
            fontproperties=serif, fontsize=44, color=INK, ha="left", va="center")

    ax.text(0.075, 0.405,
            "Sae-hae bok ma-ni ba-deu-se-yo  —  Happy New Year: may you receive many new-year blessings.",
            fontsize=10.6, color=INK_SOFT, ha="left", va="center")

    ax.text(0.075, 0.305,
            "To every reader of K-Stock Brief: thank you for reading through a wild 2026 with us. May 2027 bring you",
            fontsize=9.6, color=INK_SOFT, ha="left", va="center")
    ax.text(0.075, 0.235,
            "health, steady hands, calm judgment in a noisy market, and a year worth remembering.",
            fontsize=9.6, color=INK_SOFT, ha="left", va="center")

    ax.text(0.075, 0.145,
            "\ub0b4\ub144\uc5d0\ub3c4 \uc88b\uc740 \ub274\uc2a4\uc640 \ud568\uaed8 \ub2e4\uc2dc \ucc3e\uc544\ub650\uaca0\uc2b5\ub2c8\ub2e4.",
            fontproperties=sans, fontsize=10.0, color=MUTED, ha="left", va="center")

    out = OUT / "korea-2027-new-year-greeting.png"
    fig.savefig(out, dpi=200)
    plt.close(fig)
    return out


if __name__ == "__main__":
    print(main())
