"""
Figures for the self-organized criticality essay (the Bak-Tang-Wiesenfeld
sandpile). Drop grains one at a time; a site with 4 or more grains topples,
giving one grain to each neighbour; grains fall off the edges. The pile
organises itself to a critical state where avalanches follow a power law,
with no characteristic size.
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
OUT = "static/images/charts/"


def relax(h):
    """Topple until stable. Returns (avalanche size, toppled-site mask)."""
    toppled = np.zeros_like(h, dtype=bool)
    size = 0
    while True:
        t = h >= 4
        n = int(t.sum())
        if n == 0:
            break
        size += n
        toppled |= t
        h[t] -= 4
        h[:-1, :] += t[1:, :]
        h[1:, :] += t[:-1, :]
        h[:, :-1] += t[:, 1:]
        h[:, 1:] += t[:, :-1]
    return size, toppled


def run_sandpile(N, grains, burn, rng):
    h = rng.integers(0, 4, size=(N, N)).astype(np.int64)
    sizes = []
    big_av = None
    for g in range(grains):
        i = rng.integers(0, N)
        j = rng.integers(0, N)
        h[i, j] += 1
        s, toppled = relax(h)
        if g >= burn:
            sizes.append(s)
            if big_av is None and 150 < s < N * N:
                big_av = toppled.copy()
    return h, np.array(sizes), big_av


# ---------------------------------------------------------------- Figure 1
# What the pile looks like, and the footprint of a single large avalanche.
def fig1(h, big_av):
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.6))
    im = axes[0].imshow(h, cmap="magma", vmin=0, vmax=3, interpolation="nearest")
    axes[0].set_title("The pile in its self-organised state\n"
                      "(grains per cell, 0 to 3)")
    fig.colorbar(im, ax=axes[0], fraction=0.046, pad=0.04, ticks=[0, 1, 2, 3])

    foot = np.zeros_like(h)
    if big_av is not None:
        foot = big_av.astype(int)
    axes[1].imshow(foot, cmap="Blues", vmin=0, vmax=1, interpolation="nearest")
    axes[1].set_title("One grain, one avalanche\n"
                      "every cell that toppled in a single cascade")

    for ax in axes:
        ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
    fig.tight_layout()
    fig.savefig(OUT + "soc-1-sandpile.png", bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------- Figure 2
# Avalanche-size distribution: a power law (straight line on log-log).
def fig2(sizes):
    s = sizes[sizes >= 1]
    # logarithmic bins
    bins = np.logspace(0, np.log10(s.max()), 28)
    counts, edges = np.histogram(s, bins=bins, density=True)
    centers = np.sqrt(edges[:-1] * edges[1:])
    ok = counts > 0

    fig, ax = plt.subplots(figsize=(7.6, 5.2))
    ax.loglog(centers[ok], counts[ok], "o", color=BLUE, ms=6,
              label="avalanche sizes (simulation)")

    # power-law guide line, slope about -1.2
    x = centers[ok]
    guide = x.astype(float) ** (-1.2)
    guide *= counts[ok][2] / guide[2]
    ax.loglog(x, guide, color=GRAY, lw=1.5, ls="--",
              label="power law, slope about -1.2")

    # what a "typical size" world would look like: an exponential
    xe = np.linspace(1, s.max(), 200)
    expo = np.exp(-xe / s.mean()) / s.mean()
    ax.loglog(xe, expo, color=RED, lw=2,
              label="if avalanches had a typical size")

    ax.set_ylim(5e-9, 2e-1)
    ax.set_xlabel("avalanche size  (number of topplings)")
    ax.set_ylabel("how often it happens")
    ax.set_title("Avalanches have no typical size\n"
                 "small ones are common, big ones are rare, all on one straight line")
    ax.legend(fontsize=9, frameon=False)
    fig.tight_layout()
    fig.savefig(OUT + "soc-2-powerlaw.png", bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------- Figure 3
# The pile is calm almost always, then occasionally lets go.
def fig3(sizes):
    window = sizes[:2000]
    fig, ax = plt.subplots(figsize=(10, 3.8))
    ax.vlines(np.arange(len(window)), 0, window, color=BLUE, lw=0.8)
    ax.set_ylim(0, window.max() * 1.05)
    ax.set_xlim(0, len(window))
    ax.set_xlabel("grains added, one at a time")
    ax.set_ylabel("avalanche size")
    ax.set_title("Almost always quiet, then a sudden cascade,\nfrom a steady drip of identical grains")
    fig.tight_layout()
    fig.savefig(OUT + "soc-3-punctuated.png", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    import os
    os.makedirs(OUT, exist_ok=True)
    rng = np.random.default_rng(5)
    h, sizes, big_av = run_sandpile(N=60, grains=120000, burn=40000, rng=rng)
    fig1(h, big_av)
    fig2(sizes)
    fig3(sizes)
    print("wrote 3 SOC figures to", OUT)
