"""
Figures for the Jensen's inequality essay.

Two figures, matching the visual style of the other chart generators:
  1. jensen-concavity.svg  -- the concave logarithm and the Jensen gap:
     averaging first (then taking the log) sits above taking the log first
     (then averaging). This is the geometric reason volatility costs growth.
  2. jensen-payoff.svg     -- the barbell payoff: SPY (growth engine), a deep
     out-of-the-money put (convex overlay), and the combined overlay whose
     left tail is truncated.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import rcParams

rcParams.update({
    "figure.dpi": 350,
    "savefig.dpi": 350,
    "font.size": 11,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.alpha": 0.25,
    "axes.titlesize": 12,
    "figure.facecolor": "white",
})

BLUE = "#2b6cb0"
RED = "#c53030"
GRAY = "#718096"
GREEN = "#2f855a"
OUT = "static/images/articles/"


def concavity():
    xa, xb = 0.5, 1.5                 # lose 50% / gain 50%
    ya, yb = np.log(xa), np.log(xb)
    xm = (xa + xb) / 2                # mean wealth factor = 1.0
    y_curve = np.log(xm)              # ln(E[X])  = 0
    y_chord = (ya + yb) / 2           # E[ln X]   ~= -0.144

    x = np.linspace(0.35, 2.1, 400)
    fig, ax = plt.subplots(figsize=(6.4, 4.3))
    ax.axhline(0, color="#cbd5e0", lw=0.8, zorder=0)
    ax.plot(x, np.log(x), color=BLUE, lw=2, label=r"$\ln(x)$")
    ax.plot([xa, xb], [ya, yb], color=GRAY, ls="--", lw=1.5,
            label="average of the two outcomes")

    ax.scatter([xa, xb], [ya, yb], color=BLUE, zorder=5)
    ax.scatter([xm], [y_curve], color=GREEN, zorder=6)
    ax.scatter([xm], [y_chord], color=RED, zorder=6)

    # the Jensen gap
    ax.annotate("", xy=(xm, y_curve), xytext=(xm, y_chord),
                arrowprops=dict(arrowstyle="<->", color="black", lw=1.2))
    ax.text(xm + 0.06, (y_curve + y_chord) / 2, "Jensen gap\n(the cost of variance)",
            va="center", ha="left", fontsize=9)

    ax.text(xa, ya - 0.10, "lose 50%", ha="center", va="top", fontsize=9, color=BLUE)
    ax.text(xb, yb + 0.05, "gain 50%", ha="center", va="bottom", fontsize=9, color=BLUE)
    ax.text(xm - 0.05, y_curve + 0.07, "ln(E[X]) = 0\naverage first, then take the log",
            ha="right", va="bottom", fontsize=9, color=GREEN)
    ax.text(xm - 0.05, y_chord - 0.05, "E[ln X] ≈ −0.14\ntake the log first, then average",
            ha="right", va="top", fontsize=9, color=RED)

    ax.set_xlabel("wealth factor  x")
    ax.set_ylabel("ln(x)")
    ax.set_title("Why volatility costs growth: the logarithm is concave")
    ax.set_xlim(0.3, 2.15)
    ax.set_ylim(-0.95, 0.65)
    ax.legend(loc="lower right", frameon=False, fontsize=9)
    fig.tight_layout()
    fig.savefig(OUT + "jensen-concavity.svg")
    plt.close(fig)


def payoff():
    r = np.linspace(-40, 40, 500)
    strike, premium = -20.0, 1.5
    spy = r
    put = np.maximum(strike - r, 0.0) - premium
    overlay = spy + put               # floors at strike - premium = -21.5

    fig, ax = plt.subplots(figsize=(9.2, 5.4))
    ax.axhline(0, color="#cbd5e0", lw=0.9, zorder=0)
    ax.axvline(0, color="#cbd5e0", lw=0.9, zorder=0)
    ax.axvline(strike, color=GRAY, lw=1.0, ls=":", zorder=0)
    ax.axhline(strike - premium, color=GREEN, lw=1.0, ls=":", alpha=0.7, zorder=0)
    ax.axvspan(-40, strike, color=RED, alpha=0.07, zorder=0)

    protection = r <= strike
    ax.fill_between(r[protection], spy[protection], overlay[protection],
                    color=GREEN, alpha=0.14, zorder=1)

    ax.plot(r, spy, color=BLUE, lw=2.2, ls="--",
            label="SPY alone: linear growth engine")
    ax.plot(r, put, color=RED, lw=2.0,
            label="deep OTM put: small premium, large crash payoff")
    ax.plot(r, overlay, color=GREEN, lw=3.0,
            label="SPY + put: upside kept, disaster floored")

    ax.annotate("crash region\nput starts paying",
                xy=(strike, -6), xytext=(-33, 13),
                arrowprops=dict(arrowstyle="->", color=RED, lw=1.2),
                fontsize=10, ha="left", color=RED)
    ax.annotate("floor: worst states are truncated",
                xy=(-35, strike - premium), xytext=(-29, -30),
                arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.3),
                fontsize=10, ha="left", color=GREEN)
    ax.annotate("premium drag in normal markets",
                xy=(18, 18 - premium), xytext=(10, 29),
                arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.2),
                fontsize=10, ha="left", color=GREEN)
    ax.annotate("put payoff is bounded below\nbut convex to the left",
                xy=(-32, put[np.searchsorted(r, -32)]), xytext=(-12, 24),
                arrowprops=dict(arrowstyle="->", color=RED, lw=1.2),
                fontsize=10, ha="left", color=RED)

    ax.text(strike + 0.8, -38, "strike", color=GRAY, fontsize=9, va="bottom")
    ax.text(24, strike - premium + 1.3, "portfolio floor", color=GREEN, fontsize=9)

    ax.set_xlabel("market return (%)")
    ax.set_ylabel("portfolio P&L contribution (%)")
    ax.set_title("Tail-hedge geometry: linear upside, floored catastrophe")
    ax.set_xlim(-40, 40)
    ax.set_ylim(-40, 40)
    ax.legend(loc="upper left", frameon=False, fontsize=9.5)
    fig.tight_layout()
    fig.savefig(OUT + "jensen-payoff.svg")
    plt.close(fig)


def recovery():
    loss = np.linspace(0, 90, 500)
    gain = loss / (100 - loss) * 100

    fig, ax = plt.subplots(figsize=(6.4, 4.3))
    ax.plot([0, 90], [0, 90], color=GRAY, ls="--", lw=1.3,
            label="symmetric (gain = loss)")
    ax.plot(loss, gain, color=RED, lw=2.2, label="gain needed to break even")

    marks = [(10, "−10% → +11%", (10, -10), "left"),
             (20, "−20% → +25%", (10, 8), "left"),
             (50, "−50% → +100%", (12, -2), "left"),
             (80, "−80% → +400%", (-10, -4), "right")]
    for L, label, off, ha in marks:
        G = L / (100 - L) * 100
        ax.scatter([L], [G], color=RED, zorder=5)
        ax.annotate(label, xy=(L, G), xytext=off, textcoords="offset points",
                    fontsize=9, ha=ha, color=RED)

    ax.set_xlabel("loss (%)")
    ax.set_ylabel("gain needed to recover (%)")
    ax.set_title("The recovery asymmetry is convex")
    ax.set_xlim(0, 90)
    ax.set_ylim(0, 440)
    ax.legend(loc="upper left", frameon=False, fontsize=9)
    fig.tight_layout()
    fig.savefig(OUT + "jensen-recovery.svg")
    plt.close(fig)


if __name__ == "__main__":
    concavity()
    payoff()
    recovery()
    print("wrote", OUT + "jensen-concavity.svg")
    print("wrote", OUT + "jensen-payoff.svg")
    print("wrote", OUT + "jensen-recovery.svg")
