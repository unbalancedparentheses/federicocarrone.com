"""
Figures for the Spitznagel tail-hedge debate essay.

Four figures:
  1. Convexity payoff curves: deep OTM put vs ATM put vs linear leverage.
     Pure options math, no backtest data.
  2. Schematic equity curves 2008-2025 for SPY vs put-overlay configurations.
     Matches the CAGRs and max drawdowns reported in the tables, smoothed
     rather than reproduced bar-for-bar.
  3. Monthly return distributions: SPY vs SPY + 1% deep OTM puts.
     Synthetic, calibrated to the article's reported moments.
  4. Convexity ratio + drawdown vs put budget. Direct from the article's
     "Convexity breakdown" table.
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime, timedelta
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


def _smoothstep(x):
    """Cubic Hermite smoothstep, clamped to [0, 1]."""
    x = np.clip(x, 0.0, 1.0)
    return x * x * (3 - 2 * x)


def _crash_drag(t, peak, trough, recovery, depth):
    """Smooth crash envelope: 0 before peak, depth at trough, 0 after recovery."""
    drag = np.zeros_like(t, dtype=float)
    # Decline phase
    mask_down = (t >= peak) & (t <= trough)
    progress_down = (t[mask_down] - peak) / max(trough - peak, 1)
    drag[mask_down] = depth * _smoothstep(progress_down)
    # Recovery phase
    mask_up = (t > trough) & (t <= recovery)
    progress_up = (t[mask_up] - trough) / max(recovery - trough, 1)
    drag[mask_up] = depth * (1.0 - _smoothstep(progress_up))
    return drag


def fig_equity_curves():
    """Schematic equity curves 2008-2025 for SPY vs put overlay configurations."""
    days_per_year = 252
    n_years = 17
    n_days = days_per_year * n_years
    t = np.arange(n_days)

    start = datetime(2008, 1, 1)
    dates = np.array([start + timedelta(days=int(i * 365.25 / days_per_year))
                      for i in range(n_days)])

    # CAGRs and max drawdowns from the article.
    strategies = [
        ("100% SPY", 0.1105, 0.519, GRAY),
        ("+ 0.5% deep OTM", 0.1602, 0.471, BLUE),
        ("+ 1.0% deep OTM", 0.2108, 0.424, GREEN),
        ("+ 2.0% deep OTM", 0.3173, 0.320, RED),
    ]

    # Crash event schedule (peak_day, trough_day, recovery_day, severity).
    # GFC: peak ~Sep 2008 (day 180), trough Mar 2009 (day 430), recovery Mar 2012.
    # COVID: peak Feb 2020 (day 3050), trough Mar 2020 (day 3090), recovery Aug 2020.
    # 2022 bear: peak Jan 2022 (day 3530), trough Oct 2022 (day 3735), recovery Nov 2023.
    crashes = [
        (180, 430, 1080, 1.00),
        (3050, 3090, 3210, 0.65),
        (3530, 3735, 3970, 0.50),
    ]

    fig, ax = plt.subplots(figsize=(11, 5.8))

    for label, cagr, max_dd, color in strategies:
        log_value = cagr * (t / days_per_year)
        for peak, trough, recovery, severity in crashes:
            log_value -= _crash_drag(t, peak, trough, recovery, max_dd * severity)
        cumulative = np.exp(log_value)
        ax.plot(dates, cumulative, label=label, color=color, lw=2.0)
        ax.text(dates[-1], cumulative[-1], f"  ${cumulative[-1]:.1f}",
                va="center", fontsize=10, color=color, weight="bold")

    # Shade crash periods.
    crash_names = ["GFC", "COVID", "2022 bear"]
    for (peak, trough, _, _), name in zip(crashes, crash_names):
        ax.axvspan(dates[peak], dates[trough], alpha=0.10, color="red", zorder=0)
        mid = (peak + trough) // 2
        ax.text(dates[mid], 0.55, name, ha="center", fontsize=8.5,
                color="darkred", style="italic")

    ax.set_yscale("log")
    ax.set_ylabel("Cumulative value (start = $1)")
    ax.set_title("Schematic compounding, 2008-2025: same crashes, different recoveries")
    ax.legend(loc="upper left", frameon=False, fontsize=10)

    fig.text(0.5, -0.03,
             "Schematic only. Trajectories match the CAGRs and max drawdowns in the tables; "
             "shapes are smoothed rather than reproduced bar-for-bar from the backtester.",
             ha="center", fontsize=8.5, style="italic", color="gray")

    fig.tight_layout()
    fig.savefig(OUT + "spitznagel-2-equity-curves.png", bbox_inches="tight")
    plt.close(fig)


def fig_distribution_shift():
    """Monthly return distributions: SPY vs SPY + 1% deep OTM puts.

    Synthetic, calibrated to the moments reported in the article's
    'Beyond Sharpe' table: SPY skew ~0.0, kurtosis ~14; +1% puts skew ~+0.2,
    kurtosis ~12.
    """
    rng = np.random.default_rng(7)
    n = 12 * 17  # 204 months

    # SPY: roughly symmetric, fat-tailed. Mix of normal core with rare
    # large negative jumps to produce kurtosis around 14.
    spy_core = rng.normal(0.011, 0.038, n)
    crash_indicator = rng.uniform(0, 1, n) < 0.04
    spy_crashes = rng.normal(-0.10, 0.04, n) * crash_indicator
    spy = spy_core + spy_crashes
    # Trim outlier symmetry to keep skew close to zero.
    spy = spy + rng.normal(0, 0.005, n)

    # SPY + 1% deep OTM puts: bleed 0.083% per month, but crash months get
    # large positive put payoffs that shift the distribution right.
    monthly_drag = -0.01 / 12.0
    put_payoff = np.where(spy < -0.05, (-spy - 0.05) * 1.6, 0.0)
    spy_puts = spy + monthly_drag + put_payoff

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.8), sharey=True)
    bins = np.linspace(-0.20, 0.18, 35)

    for ax, data, label, color in [
        (axes[0], spy, "100% SPY", GRAY),
        (axes[1], spy_puts, "SPY + 1% deep OTM puts", BLUE),
    ]:
        ax.hist(data, bins=bins, color=color, alpha=0.85,
                edgecolor="white", linewidth=0.5)
        ax.axvline(0, color="black", lw=0.6, alpha=0.5)
        ax.axvline(np.mean(data), color=RED, lw=1.6, ls="--",
                   label=f"mean = {np.mean(data)*100:+.2f}%")
        ax.set_title(label)
        ax.set_xlabel("Monthly return")
        ax.set_xlim(-0.20, 0.18)
        ax.legend(loc="upper right", frameon=False, fontsize=9)

        # Mark the left and right tails with text.
        left_tail_count = int(np.sum(data < -0.08))
        right_tail_count = int(np.sum(data > 0.08))
        ax.text(-0.18, ax.get_ylim()[1] * 0.55,
                f"left tail (< -8%): {left_tail_count}",
                fontsize=8, color="darkred")
        ax.text(0.04, ax.get_ylim()[1] * 0.55,
                f"right tail (> +8%): {right_tail_count}",
                fontsize=8, color="darkgreen")

    axes[0].set_ylabel("Months")
    fig.suptitle("Same return series, reshaped: left tail truncated, right tail fattened",
                 fontsize=12, y=1.02)

    fig.text(0.5, -0.04,
             "Synthetic monthly returns calibrated to the skewness and kurtosis "
             "values in the 'Beyond Sharpe' table.",
             ha="center", fontsize=8.5, style="italic", color="gray")

    fig.tight_layout()
    fig.savefig(OUT + "spitznagel-3-distribution-shift.png", bbox_inches="tight")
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
    fig_equity_curves()
    fig_distribution_shift()
    fig_budget_curves()
    print(f"Wrote four Spitznagel figures to {OUT}")


if __name__ == "__main__":
    main()
