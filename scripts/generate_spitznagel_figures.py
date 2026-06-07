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
    """Two-panel chart from verified backtester output.

    Left: convexity ratio (excess return per 1% of premium) declines as
    budget grows. Right: max drawdown shrinks then reverses — Sharpe
    overlay marks the sweet spot near 0.5%-1.0% budget.
    """
    # Verified numbers from running verify_blog_numbers.py against the
    # current public backtester (DTE 90-180, delta -0.10 to -0.02,
    # exit DTE 14, monthly rebalance, 100% stocks + external put budget).
    budget = np.array([0.05, 0.10, 0.20, 0.50, 1.00, 2.00, 3.30])
    excess = np.array([0.42, 0.68, 1.17, 2.89, 5.64, 10.69, 16.57])
    ratio = excess / budget
    max_dd_spy = -51.9
    sharpe_spy = 0.533
    max_dd = np.array([-50.5, -50.2, -49.8, -46.4, -44.4, -64.1, -75.4])
    sharpe = np.array([0.571, 0.601, 0.644, 0.721, 0.708, 0.633, 0.591])

    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.8))

    # Left panel: convexity ratio declines
    ax = axes[0]
    ax.plot(budget, ratio, "o-", color=BLUE, lw=2, markersize=7,
            markerfacecolor="white", markeredgewidth=2)
    ax.axhline(10, color=GRAY, ls="--", lw=1, alpha=0.5)
    ax.text(0.06, 10.2, "article's claimed ~10x", fontsize=9, color=GRAY)
    ax.set_xscale("log")
    ax.set_xlabel("Annual put premium budget (% of portfolio)")
    ax.set_ylabel("Excess return per 1% of premium")
    ax.set_ylim(3.5, 11.5)
    ax.set_title("Convexity ratio declines with budget, not constant")
    ax.set_xticks([0.05, 0.10, 0.20, 0.50, 1.00, 2.00, 3.30])
    ax.set_xticklabels(["0.05", "0.10", "0.20", "0.50", "1.00", "2.00", "3.30"])

    # Right panel: Max DD has a U-shape; overlay Sharpe on second axis
    ax = axes[1]
    ax.plot(budget, max_dd, "o-", color=RED, lw=2, markersize=7,
            markerfacecolor="white", markeredgewidth=2, label="Max drawdown")
    ax.axhline(max_dd_spy, color=GRAY, ls="--", lw=1, alpha=0.5)
    ax.text(0.06, max_dd_spy + 1.2, f"SPY: {max_dd_spy}%", fontsize=9, color=GRAY)
    ax.set_xscale("log")
    ax.set_xlabel("Annual put premium budget (% of portfolio)")
    ax.set_ylabel("Max drawdown (%)", color=RED)
    ax.tick_params(axis="y", labelcolor=RED)
    ax.set_ylim(-80, -40)
    ax.set_xticks([0.05, 0.10, 0.20, 0.50, 1.00, 2.00, 3.30])
    ax.set_xticklabels(["0.05", "0.10", "0.20", "0.50", "1.00", "2.00", "3.30"])

    ax2 = ax.twinx()
    ax2.plot(budget, sharpe, "s-", color=GREEN, lw=2, markersize=6,
             markerfacecolor="white", markeredgewidth=2, label="Sharpe")
    ax2.axhline(sharpe_spy, color=GREEN, ls=":", lw=1, alpha=0.5)
    ax2.set_ylabel("Sharpe ratio", color=GREEN)
    ax2.tick_params(axis="y", labelcolor=GREEN)
    ax2.set_ylim(0.4, 0.85)
    ax2.spines["right"].set_visible(True)
    ax2.grid(False)

    ax.set_title("Max DD reverses past 1% budget; Sharpe peaks near 0.5%")

    fig.suptitle("Verified backtester output: the article's monotonic "
                 "claims do not survive — there is a sweet spot near "
                 "0.5%-1.0% budget",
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
