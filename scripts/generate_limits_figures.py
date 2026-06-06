"""
Figures for the 'Limits of Knowing' essay (Taleb).
For fat tails the running average never settles, and putting uncertainty on
a parameter turns a thin tail into a fat one.
"""
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import rcParams

rcParams.update({
    "figure.dpi": 130, "savefig.dpi": 130, "font.size": 11,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.alpha": 0.25, "axes.titlesize": 12,
    "figure.facecolor": "white",
})
BLUE = "#2b6cb0"; RED = "#c53030"; GRAY = "#718096"
OUT = "static/images/charts/"


# -------- Figure 1: the running average settles for thin tails, not for fat
def fig1():
    N = 6000
    rng = np.random.default_rng(12)
    thin = rng.standard_normal(N)
    run_thin = np.cumsum(thin) / np.arange(1, N + 1)

    # fat tail: Pareto with infinite variance (and near-infinite mean), alpha = 1.15
    fat = (rng.pareto(1.15, size=N) + 1.0)
    run_fat = np.cumsum(fat) / np.arange(1, N + 1)

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.3))
    axes[0].plot(run_thin, color=BLUE, lw=1.2)
    axes[0].axhline(0, color=GRAY, lw=1)
    axes[0].set_title("Thin tails (a bell curve)\nthe average settles down quickly")
    axes[0].set_xlabel("number of observations"); axes[0].set_ylabel("running average")

    axes[1].plot(run_fat, color=RED, lw=1.2)
    axes[1].set_title("Fat tails\nthe average keeps jumping with each new extreme")
    axes[1].set_xlabel("number of observations"); axes[1].set_ylabel("running average")
    fig.tight_layout()
    fig.savefig(OUT + "limits-1-running-average.png", bbox_inches="tight")
    plt.close(fig)


# -------- Figure 2: uncertainty about the parameter fattens the tail
def fig2():
    x = np.linspace(-7, 7, 600)
    gauss = np.exp(-x ** 2 / 2) / np.sqrt(2 * np.pi)

    nu = 3.0   # Student-t = Gaussian with an uncertain variance
    c = math.gamma((nu + 1) / 2) / (math.sqrt(nu * math.pi) * math.gamma(nu / 2))
    student = c * (1 + x ** 2 / nu) ** (-(nu + 1) / 2)

    fig, ax = plt.subplots(figsize=(8, 5.2))
    ax.semilogy(x, gauss, color=BLUE, lw=2.5, label="sure of the spread (a bell curve)")
    ax.semilogy(x, student, color=RED, lw=2.5,
                label="unsure of the spread (errors on the error)")
    ax.set_ylim(1e-5, 1)
    ax.set_xlabel("outcome")
    ax.set_ylabel("how likely (log scale)")
    ax.set_title("Admit you are unsure of the spread,\nand the rare extremes get far more likely")
    ax.legend(fontsize=9, frameon=False, loc="lower center")
    fig.tight_layout()
    fig.savefig(OUT + "limits-2-errors-on-errors.png", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    import os
    os.makedirs(OUT, exist_ok=True)
    fig1(); fig2()
    print("wrote 2 limits figures to", OUT)
