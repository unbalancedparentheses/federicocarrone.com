"""
Figures for the Spitznagel tail-hedge debate essay.

This script generates schematic and table-driven figures whose value is
pedagogical:

  1. Convexity payoff curves: deep OTM put vs ATM put vs linear leverage.
     Pure options math, no backtest data.
  2. Funding/selection matrix: why AQR and Spitznagel are not testing the
     same quadrant.
  3. Drawdown bars: max drawdown by annual put budget.
  4. Robustness heatmap: split-sample robustness for the working parameter
     family.
  5. Convexity ratio + drawdown vs put budget. Direct from the article's
     "Convexity breakdown" table.

The equity-curve, rolling-window, yearly-gap, and risk-metric PNGs come from
the real backtester output and are committed in static/images/charts/.
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import rcParams

# Site palette (matches the data-driven charts already in the article).
BG = "#f5f2e8"      # cream background
NAVY = "#1a2332"    # primary dark
TAN = "#a89478"     # warm secondary
CRIMSON = "#8b1538" # crash / emphasis
MUTED = "#7d7a73"   # quiet gray-brown for baselines

# Names kept for backwards-compat with the rest of the script. They are
# remapped onto the site palette so we get visual consistency without
# rewriting every call site.
BLUE = NAVY
RED = CRIMSON
GRAY = MUTED
GREEN = TAN
PURPLE = NAVY
ORANGE = TAN

rcParams.update({
    "figure.dpi": 350,
    "savefig.dpi": 350,
    "font.size": 11,
    "font.family": "serif",
    "font.serif": ["DejaVu Serif", "Georgia", "serif"],
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.alpha": 0.18,
    "grid.linestyle": "-",
    "grid.linewidth": 0.5,
    "axes.titlesize": 12,
    "axes.facecolor": BG,
    "figure.facecolor": BG,
    "savefig.facecolor": BG,
    "axes.edgecolor": "#666",
    "axes.labelcolor": "#222",
    "xtick.color": "#222",
    "ytick.color": "#222",
    "text.color": "#222",
})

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
    """Two-panel chart from real backtester output.

    Left: raw gap per 1% of premium declines as budget grows.
    Right: max drawdown improves then reverses — Sharpe overlay marks
    the sweet spot near 1.0%-3.3% budget.
    """
    budget = np.array([0.50, 1.00, 2.00, 3.30, 5.00, 7.00, 10.00])
    excess = np.array([1.39, 2.54, 4.36, 6.07, 7.59, 8.71, 9.50])
    ratio = excess / budget
    max_dd_spy = -51.9
    sharpe_spy = 0.534
    max_dd = np.array([-41.3, -31.2, -30.8, -30.2, -32.3, -38.4, -44.1])
    sharpe = np.array([0.613, 0.636, 0.597, 0.519, 0.442, 0.380, 0.317])

    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.8))

    # Left panel: convexity ratio declines
    ax = axes[0]
    ax.plot(budget, ratio, "o-", color=BLUE, lw=2, markersize=7,
            markerfacecolor="white", markeredgewidth=2)
    ax.set_xscale("log")
    ax.set_xlabel("Annual put premium budget (% of portfolio)")
    ax.set_ylabel("Raw gap per 1% of premium")
    ax.set_ylim(0.5, 3.0)
    ax.set_title("Each extra dollar of premium buys less convexity")
    ax.set_xticks(budget)
    ax.set_xticklabels(["0.5", "1.0", "2.0", "3.3", "5.0", "7.0", "10.0"])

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
    ax.set_ylim(-55, -25)
    ax.set_xticks(budget)
    ax.set_xticklabels(["0.5", "1.0", "2.0", "3.3", "5.0", "7.0", "10.0"])

    ax2 = ax.twinx()
    ax2.plot(budget, sharpe, "s-", color=GREEN, lw=2, markersize=6,
             markerfacecolor="white", markeredgewidth=2, label="Sharpe")
    ax2.axhline(sharpe_spy, color=GREEN, ls=":", lw=1, alpha=0.5)
    ax2.set_ylabel("Sharpe ratio", color=GREEN)
    ax2.tick_params(axis="y", labelcolor=GREEN)
    ax2.set_ylim(0.25, 0.70)
    ax2.spines["right"].set_visible(True)
    ax2.grid(False)

    ax.set_title("Drawdown improves through 3.3%; Sharpe peaks earlier")

    fig.suptitle("The practical budget depends on which risk metric you optimize",
                 fontsize=12, y=1.02)
    fig.tight_layout()
    fig.savefig(OUT + "spitznagel-4-budget-curves.png", bbox_inches="tight")
    plt.close(fig)


def fig_funding_selection_matrix():
    """Show the two dimensions in the AQR/Spitznagel disagreement."""
    fig, ax = plt.subplots(figsize=(12, 7))
    ax.set_xlim(0, 2)
    ax.set_ylim(0, 2)
    ax.set_xticks([0.5, 1.5])
    ax.set_xticklabels(["Near-ATM puts", "Deep OTM puts"], fontsize=12)
    ax.set_yticks([0.5, 1.5])
    ax.set_yticklabels(["Allocation-reducing\nsell SPY to fund puts",
                        "Externally funded overlay\n100% SPY + puts"], fontsize=12)
    ax.tick_params(length=0)
    ax.grid(False)

    # Pale tints of the site palette so the matrix reads at a glance.
    # Bad quadrants get a crimson wash, mixed quadrants get a tan wash,
    # the working Spitznagel quadrant gets a muted-green (navy with cream).
    CELL_BAD = "#ecd3d6"      # pale crimson
    CELL_MIXED_A = "#e7dcc7"  # pale tan
    CELL_MIXED_B = "#e9e3d1"  # paler tan
    CELL_GOOD = "#d6dccc"     # pale navy-cream
    cells = [
        (0, 0, CELL_BAD, "AQR / Israelov test\nfails", "expensive routine downside cushion\nplus equity premium given up"),
        (1, 0, CELL_MIXED_A, "better instrument,\nwrong funding", "deep puts help, but selling SPY\nto pay for them gives up too much"),
        (0, 1, CELL_MIXED_B, "wrong instrument,\nbetter funding", "overlay preserves equity exposure,\nbut near-ATM protection is costly"),
        (1, 1, CELL_GOOD, "Spitznagel quadrant\nworks in crash regimes", "deep OTM + externally funded\n+6.07pp raw gap vs plain SPY\nat 3.3% budget in this sample"),
    ]

    for x, y, color, title, body in cells:
        rect = plt.Rectangle((x, y), 1, 1, facecolor=color, edgecolor=NAVY, lw=1.4)
        ax.add_patch(rect)
        ax.text(x + 0.5, y + 0.63, title, ha="center", va="center",
                fontsize=14, fontweight="bold", color=NAVY)
        ax.text(x + 0.5, y + 0.30, body, ha="center", va="center",
                fontsize=10.5, color="#3a3a3a", linespacing=1.25)

    ax.set_title("The debate is two-dimensional: funding and put selection",
                 fontsize=15, pad=18, fontweight="bold")
    ax.set_xlabel("What kind of put is bought?", labelpad=16, fontsize=11)
    for spine in ax.spines.values():
        spine.set_visible(False)

    fig.tight_layout(pad=2.0)
    fig.savefig(OUT + "spitznagel-funding-selection-matrix.png", bbox_inches="tight")
    plt.close(fig)


def fig_drawdown_budget_bars():
    """Max drawdown comparison from the article's budget sweep."""
    labels = ["SPY", "0.5%", "1.0%", "2.0%", "3.3%", "5.0%", "7.0%", "10.0%"]
    max_dd = np.array([-51.9, -41.3, -31.2, -30.8, -30.2, -32.3, -38.4, -44.1])
    # SPY in muted gray; budget bars in navy where the strategy is improving
    # (>=  -33), tan where it is mid-pack, crimson where it has deteriorated.
    colors = [MUTED] + [NAVY if x >= -33 else TAN if x >= -42 else CRIMSON for x in max_dd[1:]]

    fig, ax = plt.subplots(figsize=(12, 6.4))
    bars = ax.bar(labels, max_dd, color=colors, edgecolor=NAVY, linewidth=0.7)
    ax.axhline(max_dd[0], color=MUTED, ls="--", lw=1.2, alpha=0.8)
    ax.text(0.15, max_dd[0] - 2.5, "SPY max drawdown: -51.9%", color=MUTED, fontsize=10)

    for bar, value in zip(bars, max_dd):
        ax.text(bar.get_x() + bar.get_width() / 2, value + 2.0, f"{value:.1f}%",
                ha="center", va="bottom", fontsize=10, color=NAVY)

    ax.set_ylim(-60, 0)
    ax.set_ylabel("Max drawdown (%)")
    ax.set_xlabel("Annual externally funded put budget")
    ax.set_title("The overlay truncates the left tail until the put budget becomes too large",
                 fontsize=14, fontweight="bold")
    ax.grid(axis="y", alpha=0.25)
    ax.grid(axis="x", visible=False)
    fig.tight_layout()
    fig.savefig(OUT + "spitznagel-drawdown-by-budget.png", bbox_inches="tight")
    plt.close(fig)


def fig_parameter_robustness_heatmap():
    """Split-sample robustness from the article's parameter table.

    Values are min(H1 raw gap, H2 raw gap), in percentage points per year.
    Blank cells are combinations not shown in the article table.
    """
    depths = [20, 25, 30, 35, 40]
    rebalances = ["monthly", "bi-monthly"]
    values = np.array([
        [np.nan, 1.06, 1.35, 1.51, 0.84],
        [1.26, 2.29, 2.96, 3.30, 3.32],
    ])

    fig, ax = plt.subplots(figsize=(12, 5.8))
    masked = np.ma.masked_invalid(values)
    # Continuous gradient from BG cream (low) through tan into navy (high)
    from matplotlib.colors import LinearSegmentedColormap
    cmap = LinearSegmentedColormap.from_list(
        "site", [BG, "#d8c9a4", TAN, "#5b4f3d", NAVY], N=256,
    )
    cmap.set_bad(BG)
    im = ax.imshow(masked, cmap=cmap, vmin=0, vmax=3.5, aspect="auto")

    ax.set_xticks(range(len(depths)))
    ax.set_xticklabels([f"{d}%" for d in depths])
    ax.set_yticks(range(len(rebalances)))
    ax.set_yticklabels(rebalances)
    ax.set_xlabel("OTM depth")
    ax.set_title("Robustness is a plateau, not a single magic parameter",
                 fontsize=14, fontweight="bold", pad=14)
    ax.grid(False)

    for i in range(values.shape[0]):
        for j in range(values.shape[1]):
            if np.isnan(values[i, j]):
                ax.text(j, i, "not in\ntable", ha="center", va="center",
                        color=MUTED, fontsize=9)
            else:
                # Pick text color for contrast: light text on the dark cells.
                txt_color = "#f5f2e8" if values[i, j] >= 2.0 else NAVY
                ax.text(j, i, f"+{values[i, j]:.2f}pp", ha="center", va="center",
                        color=txt_color, fontsize=11, fontweight="bold")

    cbar = fig.colorbar(im, ax=ax, fraction=0.035, pad=0.03)
    cbar.set_label("Worst half raw gap vs plain SPY (pp/yr)")
    fig.tight_layout()
    fig.savefig(OUT + "spitznagel-parameter-robustness.png", bbox_inches="tight")
    plt.close(fig)


def main():
    os.makedirs(OUT, exist_ok=True)
    fig_convexity_payoff()
    fig_funding_selection_matrix()
    fig_drawdown_budget_bars()
    fig_parameter_robustness_heatmap()
    fig_budget_curves()
    print(f"Wrote Spitznagel schematic/table-driven figures to {OUT}")


if __name__ == "__main__":
    main()
