"""
Figures for the 'Why the Calm Is Dangerous' essay.
The ball-in-a-well picture of a tipping point, and the slowing recovery
(rising variance and autocorrelation) as the well flattens.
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


def right_min(c):
    """Right local minimum of V(x) = x^4/4 - x^2/2 + c x; it flattens and
    vanishes as c grows toward the fold at c = 2/(3*sqrt(3)) ~ 0.385."""
    roots = np.roots([1, 0, -1, c])           # V'(x) = x^3 - x + c
    real = roots[np.abs(roots.imag) < 1e-9].real
    cand = real[real > 0]
    return cand.max() if cand.size else None


# -------- Figure 1: ball in a well, three stages
def fig1():
    x = np.linspace(-1.8, 1.8, 400)
    stages = [
        (0.0, "deep well\nit snaps back fast"),
        (0.30, "shallow well\nit drifts back slowly"),
        (0.375, "well almost gone\nit is about to tip"),
    ]
    fig, axes = plt.subplots(1, 3, figsize=(11, 3.9))
    for ax, (c, title) in zip(axes, stages):
        V = x ** 4 / 4 - x ** 2 / 2 + c * x
        ax.plot(x, V, color=GRAY, lw=2.5)
        xm = right_min(c)
        if xm is not None:
            ax.plot([xm], [xm ** 4 / 4 - xm ** 2 / 2 + c * xm], "o",
                    color=BLUE, ms=15)
        ax.set_title(title)
        ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
        ax.set_ylim(-0.6, 0.7)
    fig.suptitle("A ball in a valley: how a system sits in a stable state, "
                 "and how that valley flattens before a tip", y=1.04, fontsize=12.5)
    fig.tight_layout()
    fig.savefig(OUT + "warn-1-ball-in-well.png", bbox_inches="tight")
    plt.close(fig)


# -------- Figure 2: slower recovery, rising variance and autocorrelation
def fig2():
    rng = np.random.default_rng(4)
    dt, sigma, steps = 0.05, 0.15, 1600

    def ou(k):
        x = np.zeros(steps)
        for t in range(1, steps):
            x[t] = x[t - 1] - k * x[t - 1] * dt + sigma * np.sqrt(dt) * rng.standard_normal()
        return x

    stiff = ou(4.0)   # far from the edge
    soft = ou(0.4)    # near the edge

    ks = np.linspace(4.0, 0.25, 14)
    var, ar1 = [], []
    for k in ks:
        x = ou(k)[400:]
        var.append(x.var())
        d = x - x.mean()
        ar1.append(np.sum(d[1:] * d[:-1]) / np.sum(d * d))

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.3))
    axes[0].plot(stiff, color=BLUE, lw=0.9, label="far from the edge")
    axes[0].plot(soft, color=RED, lw=0.9, label="near the edge")
    axes[0].set_title("Same size of random knocks,\nbut near the edge the wandering is wider and slower")
    axes[0].set_xlabel("time"); axes[0].set_ylabel("state")
    axes[0].legend(fontsize=8.5, frameon=False, loc="upper right")

    ax1 = axes[1]
    ax1.plot(ks, var, color=BLUE, lw=2.5, marker="o", ms=4)
    ax1.set_xlim(4.0, 0.2)
    ax1.set_xlabel("stiffness of the valley  →  approaching the edge")
    ax1.set_ylabel("variance (size of swings)", color=BLUE)
    ax1.tick_params(axis="y", labelcolor=BLUE)
    ax2 = ax1.twinx()
    ax2.spines.top.set_visible(False)
    ax2.plot(ks, ar1, color=RED, lw=2.5, marker="s", ms=4)
    ax2.set_ylabel("autocorrelation (slowness of recovery)", color=RED)
    ax2.tick_params(axis="y", labelcolor=RED)
    ax2.grid(False)
    ax1.set_title("Both warning signs climb together\nas the valley flattens toward the edge")
    fig.tight_layout()
    fig.savefig(OUT + "warn-2-recovery.png", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    import os
    os.makedirs(OUT, exist_ok=True)
    fig1(); fig2()
    print("wrote 2 warning figures to", OUT)
