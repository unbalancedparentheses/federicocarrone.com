"""
Figures for the Spitznagel tail-hedge debate essay.

This script generates only the two schematic figures whose value is purely
pedagogical:

  1. Convexity payoff curves: deep OTM put vs ATM put vs linear leverage.
     Pure options math, no backtest data.
  4. Convexity ratio + drawdown vs put budget. Direct from the article's
     "Convexity breakdown" table.

The other two figures referenced in the article (spitznagel-2-equity-curves
and spitznagel-3-distribution-shift) come from the real backtester output
in lambdaclass/finance_research, specifically
research/spitznagel_spy/run.py. They are committed PNGs in
static/images/charts/ and should not be regenerated here.
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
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
PURPLE = "#6b46c1"
ORANGE = "#dd6b20"
OUT = "static/images/charts/"


def fig_convexity_payoff():
    """Payoff per 1% of capital deployed across three strategies."""
    market = np.linspace(-0.50, 0.20, 701)

    # 1% extra equity exposure via borrowing.
    leverage = 0.01 * market

    # 1% premium spent on near-ATM puts (5% OTM).
    # Realistic annual cost on near-ATM is ~6% of notional, so 1% premium
    # buys ~0.16 notional. Strike = -5%.
    atm_strike = -0.05
    atm_notional = 1.0 / 6.0
    atm = np.maximum(atm_strike - market, 0.0) * atm_notional - 0.01

    # 1% premium spent on deep OTM puts (20% OTM, delta ~ -0.05).
    # Cheaper per notional, so 1% buys ~1.0 notional. Strike = -20%.
    deep_strike = -0.20
    deep_notional = 1.0
    deep = np.maximum(deep_strike - market, 0.0) * deep_notional - 0.01

    fig, ax = plt.subplots(figsize=(10.5, 5.6))
    ax.axhline(0, color="black", lw=0.6, alpha=0.5)
    ax.axvline(0, color="black", lw=0.6, alpha=0.5)

    ax.plot(market * 100, leverage * 100, color=GRAY, lw=2.0,
            label="1% extra equity (linear leverage)")
    ax.plot(market * 100, atm * 100, color=ORANGE, lw=2.2,
            label="1% premium in 5%-OTM puts (AQR-style)")
    ax.plot(market * 100, deep * 100, color=RED, lw=2.6,
            label="1% premium in 20%-OTM puts (Spitznagel-style)")

    ax.set_xlim(-50, 20)
    ax.set_ylim(-3, 35)
    ax.set_xlabel("Market return (%)")
    ax.set_ylabel("Strategy P&L contribution to portfolio (%)")
    ax.set_title("Same 1% of capital, three very different payoff shapes")

    ax.annotate("near zero cost on the way up,\nexplodes in a crash",
                xy=(-40, 19), xytext=(-45, 28),
                color=RED, fontsize=9,
                arrowprops=dict(arrowstyle="->", color=RED, lw=1.2))
    ax.annotate("linear cushion below strike,\nbut higher premium drag",
                xy=(-30, 3), xytext=(-15, 14),
                color=ORANGE, fontsize=9,
                arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.2))
    ax.annotate("symmetric: helps when up,\nhurts proportionally when down",
                xy=(-25, -0.25), xytext=(-22, -2.6),
                color=GRAY, fontsize=9,
                arrowprops=dict(arrowstyle="->", color=GRAY, lw=1.2))

    ax.legend(loc="upper right", frameon=False, fontsize=9.5)
    fig.tight_layout()
    fig.savefig(OUT + "spitznagel-1-convexity-payoff.png", bbox_inches="tight")
    plt.close(fig)


def fig_budget_curves():
    """Two-panel chart: convexity ratio stays constant, max drawdown shrinks."""
    # From the 'Convexity breakdown' table in the article.
    budget = np.array([0.05, 0.10, 0.20, 0.50, 1.00, 2.00, 3.30])
    excess = np.array([0.49, 1.00, 1.98, 4.97, 10.03, 20.69, 35.55])
    ratio = excess / budget
    max_dd_spy = -51.9
    max_dd = np.array([-51.8, -51.2, -50.0, -47.1, -42.4, -32.0, -29.2])

    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.6))

    ax = axes[0]
    ax.plot(budget, ratio, "o-", color=BLUE, lw=2, markersize=7,
            markerfacecolor="white", markeredgewidth=2)
    ax.axhline(10, color=GRAY, ls="--", lw=1, alpha=0.7)
    ax.text(0.10, 10.6, "ratio ~ 10x", fontsize=10, color=GRAY)
    ax.set_xscale("log")
    ax.set_xlabel("Annual put premium budget (% of portfolio)")
    ax.set_ylabel("Excess return per 1% of premium")
    ax.set_ylim(8.5, 11.5)
    ax.set_title("Convexity ratio is roughly constant")
    ax.set_xticks([0.05, 0.10, 0.20, 0.50, 1.00, 2.00, 3.30])
    ax.set_xticklabels(["0.05", "0.10", "0.20", "0.50", "1.00", "2.00", "3.30"])

    ax = axes[1]
    ax.plot(budget, max_dd, "o-", color=RED, lw=2, markersize=7,
            markerfacecolor="white", markeredgewidth=2)
    ax.axhline(max_dd_spy, color=GRAY, ls="--", lw=1, alpha=0.7)
    ax.text(0.07, max_dd_spy + 0.6, f"SPY: {max_dd_spy}%", fontsize=10, color=GRAY)
    ax.set_xscale("log")
    ax.set_xlabel("Annual put premium budget (% of portfolio)")
    ax.set_ylabel("Max drawdown (%)")
    ax.set_title("More budget, shallower crashes")
    ax.set_xticks([0.05, 0.10, 0.20, 0.50, 1.00, 2.00, 3.30])
    ax.set_xticklabels(["0.05", "0.10", "0.20", "0.50", "1.00", "2.00", "3.30"])

    fig.suptitle("Each extra dollar of premium buys the same convexity, "
                 "and shaves the worst-case drawdown",
                 fontsize=12, y=1.02)
    fig.tight_layout()
    fig.savefig(OUT + "spitznagel-4-budget-curves.png", bbox_inches="tight")
    plt.close(fig)


def main():
    os.makedirs(OUT, exist_ok=True)
    fig_convexity_payoff()
    fig_budget_curves()
    print(f"Wrote two schematic Spitznagel figures to {OUT}")
    print("(spitznagel-2 and spitznagel-3 are real-backtester outputs "
          "checked in directly; they are not regenerated here.)")


if __name__ == "__main__":
    main()
