"""
Figures for the Edge of Chaos essays on inelastic markets and endogenous risk.

The figures are deliberately schematic: they show the mechanisms in the text
without pretending to add data beyond the cited papers.
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import rcParams
from matplotlib.patches import FancyArrowPatch

rcParams.update({
    "figure.dpi": 130,
    "savefig.dpi": 130,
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
OUT = "static/images/charts/"


def fig_flow_multiplier():
    """The Gabaix-Koijen multiplier and Bouchaud-style price impact."""
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.6))

    ax = axes[0]
    labels = ["deep-market\nintuition", "inelastic-market\nestimate"]
    vals = [1, 5]
    colors = [GRAY, BLUE]
    ax.bar(labels, vals, color=colors, width=0.55)
    ax.set_ylim(0, 6)
    ax.set_ylabel("market value created by one dollar of flow")
    ax.set_title("Aggregate flow has a multiplier")
    for i, v in enumerate(vals):
        ax.text(i, v + 0.18, f"${v}", ha="center", va="bottom", fontsize=13, weight="bold")
    ax.text(1, 3.1, "Gabaix-Koijen:\nabout five dollars\nof market value\nper one dollar of flow",
            ha="center", va="center", fontsize=9, color="white",
            bbox=dict(boxstyle="round,pad=0.4", fc=BLUE, ec="none", alpha=0.9))

    ax = axes[1]
    x = np.linspace(0, 1, 300)
    y_linear = x
    y_sqrt = np.sqrt(x)
    ax.plot(x, y_linear, color=GRAY, lw=2, ls="--", label="linear impact")
    ax.plot(x, y_sqrt, color=RED, lw=2.5, label="square-root impact")
    ax.fill_between(x, y_linear, y_sqrt, color=RED, alpha=0.12)
    ax.set_xlabel("order size as share of market volume")
    ax.set_ylabel("price impact")
    ax.set_title("At the trade level, liquidity is latent")
    ax.legend(frameon=False, loc="lower right", fontsize=9)
    ax.annotate("impact rises quickly",
                xy=(0.14, np.sqrt(0.14)), xytext=(0.36, 0.76),
                color=RED, fontsize=9,
                arrowprops=dict(arrowstyle="->", color=RED))

    fig.suptitle("The same inelasticity at two scales", fontsize=13, y=1.02)
    fig.tight_layout()
    fig.savefig(OUT + "inelastic-1-flow-impact.png", bbox_inches="tight")
    plt.close(fig)


def fig_demand_curve():
    """Inelasticity drawn as a steep demand curve: a given flow, a large price move."""
    fig, ax = plt.subplots(figsize=(8.6, 5.2))
    q = np.linspace(0, 1, 200)
    elastic = 0.45 * q
    inelastic = 2.6 * q
    ax.plot(q, elastic, color=GRAY, lw=2.2, ls="--",
            label="elastic market (old intuition)")
    ax.plot(q, inelastic, color=BLUE, lw=2.8,
            label="inelastic market (the estimate)")

    qstar = 0.55
    p_el = 0.45 * qstar
    p_in = 2.6 * qstar

    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1.7)

    ax.axvline(qstar, color=GRAY, ls=":", lw=1.3)
    ax.text(qstar + 0.015, 0.05, "the same flow\nenters the market",
            ha="left", va="bottom", fontsize=9, color=GRAY)

    for p, c in [(p_in, BLUE), (p_el, GRAY)]:
        ax.plot([0, qstar], [p, p], color=c, ls=":", lw=1.2)
    ax.scatter([qstar, qstar], [p_in, p_el], color=[BLUE, GRAY], zorder=5, s=40)

    ax.annotate("", xy=(0.05, p_in), xytext=(0.05, p_el),
                arrowprops=dict(arrowstyle="<->", color=BLUE, lw=1.8))
    ax.text(0.075, (p_in + p_el) / 2, "the price move\nthe steepness adds",
            ha="left", va="center", fontsize=9, color=BLUE)

    ax.set_xlabel("net buying flow")
    ax.set_ylabel("price level")
    ax.set_title("Inelasticity is a steep demand curve: small flow, large move")
    ax.legend(frameon=False, loc="lower right", fontsize=9)
    fig.tight_layout()
    fig.savefig(OUT + "inelastic-2-demand-curve.png", bbox_inches="tight")
    plt.close(fig)


def fig_risk_feedback():
    """Risk model feedback loop: measured risk changes behavior."""
    fig, ax = plt.subplots(figsize=(8.8, 5.4))
    ax.axis("off")

    nodes = {
        "price": (0.50, 0.86, "price\nfalls"),
        "risk": (0.82, 0.58, "measured\nrisk rises"),
        "limits": (0.68, 0.20, "risk limits\nbind"),
        "sales": (0.32, 0.20, "forced\nsales"),
        "liquidity": (0.18, 0.58, "liquidity\nthins"),
    }
    for _, (x, y, label) in nodes.items():
        ax.text(x, y, label, ha="center", va="center", color="white", fontsize=11,
                bbox=dict(boxstyle="round,pad=0.5", fc=RED, ec="none", alpha=0.92))

    edges = [("price", "risk"), ("risk", "limits"), ("limits", "sales"),
             ("sales", "liquidity"), ("liquidity", "price")]
    for a, b in edges:
        x1, y1, _ = nodes[a]
        x2, y2, _ = nodes[b]
        ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2),
                                     arrowstyle="-|>", mutation_scale=16,
                                     lw=2.0, color=GRAY,
                                     connectionstyle="arc3,rad=0.08"))

    ax.text(0.5, 0.50,
            "the risk number\nenters the system",
            ha="center", va="center", fontsize=14, weight="bold", color=BLUE)
    ax.set_title("A risk model can become a feedback loop")
    fig.tight_layout()
    fig.savefig(OUT + "risk-1-model-feedback.png", bbox_inches="tight")
    plt.close(fig)


def fig_monoculture():
    """Monoculture synchronizes selling; heterogeneity spreads it out."""
    t = np.linspace(0, 10, 500)
    shock = np.exp(-0.5 * ((t - 5.0) / 0.35) ** 2)

    monoculture = 1.25 * np.exp(-0.5 * ((t - 5.0) / 0.35) ** 2)
    centers = [3.8, 4.4, 5.1, 5.9, 6.6]
    weights = [0.30, 0.45, 0.55, 0.42, 0.28]
    diversity = sum(w * np.exp(-0.5 * ((t - c) / 0.45) ** 2)
                    for w, c in zip(weights, centers))

    fig, ax = plt.subplots(figsize=(9, 4.8))
    ax.plot(t, shock, color=GRAY, lw=1.8, ls="--", label="same initial shock")
    ax.plot(t, monoculture, color=RED, lw=2.5, label="monoculture: everyone sells together")
    ax.plot(t, diversity, color=GREEN, lw=2.5, label="diversity: responses spread out")
    ax.fill_between(t, 0, monoculture, color=RED, alpha=0.12)
    ax.fill_between(t, 0, diversity, color=GREEN, alpha=0.12)
    ax.set_xlabel("time")
    ax.set_ylabel("system-wide selling pressure")
    ax.set_ylim(0, 1.55)
    ax.set_title("Uniform risk models synchronize behavior", pad=12)
    ax.legend(frameon=False, fontsize=9, loc="upper right")
    ax.text(3.7, 0.98, "same rule,\nsame moment", ha="right", color=RED, fontsize=9)
    ax.text(6.75, 0.55, "different rules,\ndifferent moments", ha="center", color=GREEN, fontsize=9)
    fig.tight_layout()
    fig.savefig(OUT + "risk-2-monoculture.png", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    fig_flow_multiplier()
    fig_demand_curve()
    fig_risk_feedback()
    fig_monoculture()
    print("wrote 4 inelastic/risk figures to", OUT)
