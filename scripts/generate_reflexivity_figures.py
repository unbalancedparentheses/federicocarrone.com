"""
Figures for the 'Reflexivity by the Numbers' essay.
A self-exciting (Hawkes) process clusters its events, unlike a Poisson
process; and the average family size 1/(1-n) blows up as the branching
ratio n approaches one.
"""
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


def sim_hawkes(mu, alpha, beta, T, rng):
    """Ogata thinning for a univariate Hawkes process with exponential kernel."""
    t = 0.0
    events = []
    ev = np.array([])
    while t < T:
        M = mu + alpha * np.sum(np.exp(-beta * (t - ev))) if ev.size else mu
        if M <= 0:
            M = mu
        t += rng.exponential(1.0 / M)
        if t >= T:
            break
        lam = mu + alpha * np.sum(np.exp(-beta * (t - ev))) if ev.size else mu
        if rng.random() <= lam / M:
            events.append(t)
            ev = np.array(events)
    return np.array(events)


def intensity(events, mu, alpha, beta, grid):
    lam = np.full_like(grid, mu)
    for ti in events:
        m = grid >= ti
        lam[m] += alpha * np.exp(-beta * (grid[m] - ti))
    return lam


# -------- Figure 1: Hawkes clustering vs Poisson scatter
def fig1():
    rng = np.random.default_rng(7)
    T = 120.0
    beta, alpha = 1.0, 0.85          # branching ratio n = 0.85
    mu = 0.085
    hawkes = sim_hawkes(mu, alpha, beta, T, rng)
    rate = len(hawkes) / T
    pois = np.sort(rng.uniform(0, T, size=np.random.default_rng(1).poisson(rate * T)))
    grid = np.linspace(0, T, 2000)
    lam = intensity(hawkes, mu, alpha, beta, grid)

    fig, axes = plt.subplots(2, 1, figsize=(10.5, 5.2), sharex=True)
    axes[0].vlines(pois, 0, 1, color=GRAY, lw=0.8)
    axes[0].set_yticks([])
    axes[0].set_title("Independent events (Poisson): evenly scattered, no clustering")

    axes[1].vlines(hawkes, 0, 1, color=BLUE, lw=0.8)
    axes[1].plot(grid, lam / lam.max(), color=RED, lw=1.4, alpha=0.8,
                 label="how likely the next event is")
    axes[1].set_yticks([])
    axes[1].set_title("Self-exciting events (Hawkes): each one makes the next more likely, so they bunch")
    axes[1].set_xlabel("time")
    axes[1].legend(fontsize=8.5, frameon=False, loc="upper right")
    fig.tight_layout()
    fig.savefig(OUT + "refl-1-hawkes-vs-poisson.png", bbox_inches="tight")
    plt.close(fig)


# -------- Figure 2: family size blows up as n -> 1, plus the endogenous share
def fig2():
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.4))

    n = np.linspace(0, 0.97, 300)
    size = 1.0 / (1.0 - n)
    axes[0].plot(n, size, color=BLUE, lw=2.5)
    axes[0].axvspan(0.85, 0.97, color=RED, alpha=0.12)
    axes[0].text(0.86, 25, "where markets\nare measured", color=RED, fontsize=9)
    axes[0].axvline(1.0, color=GRAY, ls="--", lw=1.2)
    axes[0].set_ylim(0, 40)
    axes[0].set_xlim(0, 1.02)
    axes[0].set_xlabel("branching ratio  n   (chance an event triggers another)")
    axes[0].set_ylabel("events set off by one trigger")
    axes[0].set_title("One trigger, how big a chain\naverage family size = 1 / (1 - n)")

    n0 = 0.9
    axes[1].bar(["a typical market move"], [1 - n0], color=GRAY, label="from outside news")
    axes[1].bar(["a typical market move"], [n0], bottom=[1 - n0], color=BLUE,
                label="set off by other trades")
    axes[1].set_ylim(0, 1)
    axes[1].set_ylabel("share of activity")
    axes[1].set_title("At n = 0.9, about nine in ten moves\nare the market reacting to itself")
    axes[1].legend(fontsize=8.5, frameon=False, loc="center")
    fig.tight_layout()
    fig.savefig(OUT + "refl-2-branching.png", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    import os
    os.makedirs(OUT, exist_ok=True)
    fig1(); fig2()
    print("wrote 2 reflexivity figures to", OUT)
