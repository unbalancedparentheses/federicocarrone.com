"""
Real-data figures (verified numbers only, sourced in captions).

ep1: the largest one-day S&P 500 moves against a bell curve calibrated to the
     index's ordinary daily volatility. Black Monday (1987-10-19, -20.47%) is
     the verified anchor; a bell curve calls a move that size effectively
     impossible.
ep3: the dot-com bubble in the Nasdaq Composite, plotted from a few verified,
     mutually-consistent closes (1998 and 1999 year-end, the 2000-03-10 peak,
     and the 2002 trough).
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import rcParams

rcParams.update({
    "figure.dpi": 350, "savefig.dpi": 350, "font.size": 11,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.alpha": 0.25, "axes.titlesize": 12,
    "figure.facecolor": "white",
})
BLUE = "#2b6cb0"; RED = "#c53030"; GRAY = "#718096"
OUT = "static/images/charts/"


# ---- ep1: real crash days vs a bell curve
def fig_crashes():
    sigma = 1.0  # S&P 500 ordinary daily move, about 1 percent (~16% annualized)
    x = np.linspace(-22, 22, 2000)
    pdf = np.exp(-x ** 2 / (2 * sigma ** 2)) / (sigma * np.sqrt(2 * np.pi))

    fig, ax = plt.subplots(figsize=(9, 5.2))
    ax.semilogy(x, pdf, color=BLUE, lw=2.5,
                label="bell curve set to the S&P's everyday swing (~1% a day)")
    ax.set_ylim(1e-90, 1)

    # Black Monday: verified -20.47%
    ax.axvline(-20.47, color=RED, lw=2)
    ax.annotate("Black Monday\n19 Oct 1987\nS&P 500  -20.47%\n(about 20 sigma)",
                xy=(-20.47, 1e-40), xytext=(-19, 1e-25),
                fontsize=9, color=RED,
                arrowprops=dict(arrowstyle="->", color=RED))

    # 2008 / 2020 worst days: a labeled band, not exact single values
    ax.axvspan(-12, -9, color=GRAY, alpha=0.18)
    ax.annotate("worst days of\n2008 and 2020\n(roughly -9% to -12%)",
                xy=(-10.5, 1e-55), xytext=(2, 1e-60),
                fontsize=9, color=GRAY,
                arrowprops=dict(arrowstyle="->", color=GRAY))

    ax.text(-21.5, 1e-83,
            "A bell curve says a 20% day should wait\n"
            "far longer than the universe has existed.\n"
            "It has happened.",
            fontsize=9, color="black")

    ax.set_xlabel("one-day move in the S&P 500 (%)")
    ax.set_ylabel("how likely the bell curve says it is (log scale)")
    ax.set_title("The bell curve cannot see the crashes")
    ax.legend(fontsize=8.5, frameon=False, loc="upper right")
    fig.tight_layout()
    fig.savefig(OUT + "realdata-1-crashes-vs-gaussian.png", bbox_inches="tight")
    plt.close(fig)


# ---- ep3: the dot-com bubble (verified anchor closes)
def fig_dotcom():
    # (decimal year, level, label, text-x, text-y, ha)
    pts = [
        (1998.99, 2192.69, "end 1998\n2,192.69", 1998.95, 2650, "center"),
        (1999.99, 4069.31, "end 1999\n4,069.31\n(+85.6% in 1999)", 1999.42, 3250, "center"),
        (2000.19, 5048.62, "peak 10 Mar 2000\n5,048.62", 2000.35, 5450, "left"),
        (2002.76, 1114.90, "Oct 2002\n1,114.90\n(-78% from peak)", 2002.55, 1950, "center"),
    ]
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]

    fig, ax = plt.subplots(figsize=(9, 5.2))
    ax.plot(xs, ys, color=BLUE, lw=2.5, marker="o", ms=8)
    for x, y, lab, tx, ty, ha in pts:
        ax.annotate(lab, xy=(x, y), xytext=(tx, ty), fontsize=9, ha=ha,
                    color=GRAY, arrowprops=dict(arrowstyle="->", color=GRAY, lw=0.8))
    ax.set_xlim(1998.5, 2003.2)
    ax.set_ylim(0, 6000)
    ax.set_xlabel("year")
    ax.set_ylabel("Nasdaq Composite")
    ax.set_title("A real bubble: the Nasdaq Composite, 1998 to 2002\n"
                 "doubling in a year, then giving it all back")
    fig.tight_layout()
    fig.savefig(OUT + "realdata-2-nasdaq-dotcom.png", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    import os
    os.makedirs(OUT, exist_ok=True)
    fig_crashes()
    fig_dotcom()
    print("wrote 2 real-data figures to", OUT)
