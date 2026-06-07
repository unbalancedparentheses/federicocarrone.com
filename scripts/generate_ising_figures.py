"""
Figures for an essay on Ising-style phase transitions in markets.
Mean-field (Curie-Weiss) model of imitating agents:

    m = tanh( beta * (J*m + h) )

  s_i in {-1,+1} : agent i bearish/bullish
  m              : average opinion ~ net demand ~ price pressure
  J              : strength of imitation (herding)
  beta = 1/T     : inverse noise (T = idiosyncratic trading)
  h              : external field (news / fundamentals)

Critical point at beta*J = 1.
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

OUT = "static/images/charts/"

def solve_m(beta, J, h, m0):
    """Fixed point of m = tanh(beta*(J*m+h)) from start m0 (tracks local branch)."""
    m = m0
    for _ in range(2000):
        m_new = np.tanh(beta * (J * m + h))
        if abs(m_new - m) < 1e-12:
            break
        m = m_new
    return m

def metropolis(N, T, sweeps, rng, start=None):
    """Vectorised checkerboard Metropolis for the 2D Ising model (J=1, no field)."""
    s = start if start is not None else rng.choice([-1, 1], size=(N, N))
    s = s.astype(np.int8)
    ix, iy = np.indices((N, N))
    even = (ix + iy) % 2 == 0
    masks = (even, ~even)
    for _ in range(sweeps):
        for mask in masks:
            nb = (np.roll(s, 1, 0) + np.roll(s, -1, 0)
                  + np.roll(s, 1, 1) + np.roll(s, -1, 1))
            dE = 2.0 * s * nb
            accept = (rng.random((N, N)) < np.exp(-dE / T)) & mask
            s[accept] *= -1
    return s

# ---------------------------------------------------------------- Figure 0
# What the model IS: snapshots of a 2D Ising lattice below, at, and above Tc.
def fig0():
    rng = np.random.default_rng(3)
    N = 160
    Tc = 2.0 / np.log(1.0 + np.sqrt(2.0))   # ~2.269
    panels = [
        (1.6,  "cold: strong copying\none opinion wins", np.ones((N, N), np.int8)),
        (Tc,   "critical point\nclusters at every size", None),
        (3.4,  "hot: much noise\nopinions stay mixed", None),
    ]
    fig, axes = plt.subplots(1, 3, figsize=(11, 4.1))
    for ax, (T, title, start) in zip(axes, panels):
        sweeps = 800 if abs(T - Tc) < 1e-9 else 300
        s = metropolis(N, T, sweeps, rng, start=start)
        ax.imshow(s, cmap="RdBu", vmin=-1, vmax=1, interpolation="nearest")
        ax.set_title(title)
        ax.set_xticks([]); ax.set_yticks([])
        ax.grid(False)
    fig.suptitle("The Ising model: a grid of agents, each copying its four neighbours",
                 y=1.02, fontsize=13)
    fig.tight_layout()
    fig.savefig(OUT + "ising-0-lattice.png", bbox_inches="tight")
    plt.close(fig)

# ---------------------------------------------------------------- Figure 1
# Equilibrium opinion vs external field: smooth (weak herding) vs S-fold (strong herding)
def fig1():
    J = 1.0
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))

    # Plot the equilibrium curve parametrically. Inverting m = tanh(beta*(J*m+h))
    # gives  h(m) = arctanh(m)/beta - J*m, which traces the *full* curve including
    # the unstable middle branch (where dh/dm < 0).
    m = np.linspace(-0.999, 0.999, 800)

    # subcritical: beta*J < 1  (much noise / weak imitation) -> single-valued
    beta = 0.8
    h_sub = np.arctanh(m) / beta - J * m
    axes[0].plot(h_sub, m, color=BLUE, lw=2.5)
    axes[0].set_xlim(-1.5, 1.5)
    axes[0].set_title("Weak herding  (βJ < 1)\nopinion tracks the news smoothly")

    # supercritical: beta*J > 1 -> folded S-curve, three equilibria in the fold
    beta = 1.6
    h_sup = np.arctanh(m) / beta - J * m
    dh = np.gradient(h_sup, m)
    stable = dh > 0
    unstable = ~stable
    # split stable part into the two outer branches for coloring
    hi = stable & (m > 0)
    lo = stable & (m < 0)
    axes[1].plot(h_sup[hi], m[hi], color=BLUE, lw=2.5, label="stable (optimistic)")
    axes[1].plot(h_sup[lo], m[lo], color=RED, lw=2.5, label="stable (pessimistic)")
    axes[1].plot(h_sup[unstable], m[unstable], color=GRAY, lw=2.0, ls="--",
                 label="unstable (tipping threshold)")
    axes[1].set_xlim(-0.6, 0.6)
    axes[1].set_title("Strong herding  (βJ > 1)\nthree equilibria, a hidden fold")
    axes[1].legend(loc="lower right", fontsize=9, frameon=False)

    for ax in axes:
        ax.axhline(0, color=GRAY, lw=0.8)
        ax.axvline(0, color=GRAY, lw=0.8)
        ax.set_xlabel("external field  h   (news / fundamentals)")
        ax.set_ylabel("average opinion  m")
        ax.set_ylim(-1.05, 1.05)
    fig.tight_layout()
    fig.savefig(OUT + "ising-1-tipping.png", bbox_inches="tight")
    plt.close(fig)

# ---------------------------------------------------------------- Figure 2
# Hysteresis: slow climb then crash. Sweep h up then down, tracking local equilibrium.
def fig2():
    beta, J = 1.6, 1.0
    h_up = np.linspace(-0.6, 0.6, 300)
    h_dn = h_up[::-1]

    m = -0.95
    path_up = []
    for h in h_up:
        m = solve_m(beta, J, h, m)
        path_up.append(m)
    path_dn = []
    for h in h_dn:
        m = solve_m(beta, J, h, m)
        path_dn.append(m)

    fig, ax = plt.subplots(figsize=(7.5, 5))
    ax.plot(h_up, path_up, color=BLUE, lw=2.5, label="news improving →  (the bubble)")
    ax.plot(h_dn, path_dn, color=RED, lw=2.5, label="news deteriorating ←  (the crash)")

    # mark the jumps
    up = np.array(path_up); dn = np.array(path_dn)
    j_up = np.argmax(np.abs(np.diff(up)))
    j_dn = np.argmax(np.abs(np.diff(dn)))
    ax.annotate("crash:\nsmall news,\nhuge move",
                xy=(h_dn[j_dn], dn[j_dn]), xytext=(-0.52, 0.35),
                fontsize=9, color=RED,
                arrowprops=dict(arrowstyle="->", color=RED))
    ax.annotate("melt-up", xy=(h_up[j_up], up[j_up]), xytext=(0.18, -0.45),
                fontsize=9, color=BLUE,
                arrowprops=dict(arrowstyle="->", color=BLUE))

    ax.axhline(0, color=GRAY, lw=0.8)
    ax.axvline(0, color=GRAY, lw=0.8)
    ax.set_xlabel("external field  h   (news / fundamentals)")
    ax.set_ylabel("average opinion  m   (net demand)")
    ax.set_title("Hysteresis: the same news gives a different market\n"
                 "depending on which regime you are in")
    ax.legend(loc="lower right", fontsize=9, frameon=False)
    ax.set_ylim(-1.05, 1.05)
    fig.tight_layout()
    fig.savefig(OUT + "ising-2-hysteresis.png", bbox_inches="tight")
    plt.close(fig)

# ---------------------------------------------------------------- Figure 3
# Order parameter and susceptibility vs temperature (criticality / volatility blow-up)
def fig3():
    J = 1.0
    Ts = np.linspace(0.3, 2.0, 400)
    Tc = J  # beta*J = 1  => T = J

    m_spont = []
    for T in Ts:
        beta = 1.0 / T
        m = solve_m(beta, J, 1e-6, 0.9)  # nudge to pick non-zero branch if it exists
        m_spont.append(abs(m))
    m_spont = np.array(m_spont)

    # susceptibility chi = dm/dh at h=0  (numerical)
    chi = []
    dh = 1e-4
    for T in Ts:
        beta = 1.0 / T
        m0 = solve_m(beta, J, 0.0, 0.9 if T < Tc else 0.0)
        mp = solve_m(beta, J, dh, m0)
        mm = solve_m(beta, J, -dh, m0)
        chi.append((mp - mm) / (2 * dh))
    chi = np.array(chi)

    fig, ax1 = plt.subplots(figsize=(7.5, 5))
    ax1.plot(Ts, m_spont, color=BLUE, lw=2.5, label="spontaneous opinion |m|  (trend)")
    ax1.set_xlabel("noise temperature  T   (idiosyncratic trading) →")
    ax1.set_ylabel("order parameter  |m|", color=BLUE)
    ax1.tick_params(axis="y", labelcolor=BLUE)
    ax1.set_ylim(-0.03, 1.05)

    ax2 = ax1.twinx()
    ax2.spines.top.set_visible(False)
    ax2.plot(Ts, chi, color=RED, lw=2.5, label="susceptibility χ  (volatility)")
    ax2.set_ylabel("susceptibility  χ = dm/dh   (sensitivity to news)", color=RED)
    ax2.tick_params(axis="y", labelcolor=RED)
    ax2.grid(False)

    ax1.axvline(Tc, color=GRAY, ls="--", lw=1.2)
    ax1.text(Tc + 0.03, 0.5, "critical point\n(self-organized\nedge)", fontsize=9, color=GRAY)
    ax1.set_title("Near the critical point, sensitivity to news diverges\n"
                  "tiny shocks → large moves (Bouchaud's excess volatility)")
    fig.tight_layout()
    fig.savefig(OUT + "ising-3-criticality.png", bbox_inches="tight")
    plt.close(fig)

# ---------------------------------------------------------------- Figure 4
# Agent-based simulation near criticality: metastable regimes, sudden avalanche, fat tails
def fig4():
    rng = np.random.default_rng(7)
    N = 2000
    J = 1.0
    T = 0.92          # just below critical -> metastable, avalanche-prone
    beta = 1.0 / T
    steps = 4000
    s = rng.choice([-1, 1], size=N)
    h = 0.0
    m_series = np.empty(steps)
    # slowly drifting tiny news, no big shock
    h_series = 0.04 * np.sin(np.linspace(0, 3 * np.pi, steps))
    for t in range(steps):
        h = h_series[t]
        # Glauber update of a random subset
        idx = rng.integers(0, N, size=200)
        m = s.mean()
        field = J * m + h
        p_up = 1.0 / (1.0 + np.exp(-2.0 * beta * field))
        s[idx] = np.where(rng.random(200) < p_up, 1, -1)
        m_series[t] = s.mean()

    rets = np.diff(m_series)

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.3))
    axes[0].plot(m_series, color=BLUE, lw=1.0)
    axes[0].plot(h_series * 5, color=GRAY, lw=1.0, alpha=0.7,
                 label="news h (×5, for scale)")
    axes[0].set_title("Simulated market sentiment\nlong calm, then sudden flips, no big news")
    axes[0].set_xlabel("time"); axes[0].set_ylabel("net sentiment  m")
    axes[0].legend(loc="upper right", fontsize=8, frameon=False)
    axes[0].set_ylim(-1.05, 1.05)

    # returns histogram vs Gaussian
    r = rets[np.abs(rets) > 0]
    std = r.std()
    axes[1].hist(r, bins=60, density=True, color=BLUE, alpha=0.55,
                 label="simulated moves")
    xs = np.linspace(r.min(), r.max(), 300)
    axes[1].plot(xs, np.exp(-xs**2 / (2 * std**2)) / (std * np.sqrt(2 * np.pi)),
                 color=RED, lw=2, label="Gaussian, same σ")
    axes[1].set_yscale("log")
    axes[1].set_title("Distribution of moves\nfat tails emerge endogenously")
    axes[1].set_xlabel("change in sentiment  Δm"); axes[1].set_ylabel("density (log)")
    axes[1].legend(fontsize=8, frameon=False)

    fig.tight_layout()
    fig.savefig(OUT + "ising-4-simulation.png", bbox_inches="tight")
    plt.close(fig)

# ---------------------------------------------------------------- Figure 5
# Critical slowing down: variance and lag-1 autocorrelation rise near the edge.
def fig5():
    rng = np.random.default_rng(11)
    J, N, Tc = 1.0, 800, 1.0   # mean-field critical temperature is T = J = 1

    def run(T, steps, burn):
        beta = 1.0 / T
        s = rng.choice([-1, 1], size=N).astype(np.int8)
        rec = np.empty(steps)
        for t in range(steps + burn):
            m = s.mean()
            p_up = 1.0 / (1.0 + np.exp(-2.0 * beta * J * m))
            idx = rng.integers(0, N, size=40)
            s[idx] = np.where(rng.random(40) < p_up, 1, -1)
            if t >= burn:
                rec[t - burn] = s.mean()
        return rec

    far = run(1.5, 3000, 3000)    # far from the edge: small, quick wiggles
    near = run(1.05, 3000, 3000)  # near the edge: slow, wide excursions

    Ts = np.linspace(1.5, 1.03, 12)
    var, ar1 = [], []
    for T in Ts:
        m = run(T, 8000, 4000)
        var.append(m.var())
        d = m - m.mean()
        ar1.append(np.sum(d[1:] * d[:-1]) / np.sum(d * d))
    var = np.array(var); ar1 = np.array(ar1)

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.3))
    axes[0].plot(far, color=BLUE, lw=0.9, label="far from the edge")
    axes[0].plot(near, color=RED, lw=0.9, label="near the edge")
    axes[0].set_title("The same crowd, two distances from the edge\n"
                      "near the tipping point the calm turns slow and wide")
    axes[0].set_xlabel("time"); axes[0].set_ylabel("mood  m")
    axes[0].set_ylim(-1.05, 1.05)
    axes[0].legend(loc="upper right", fontsize=8, frameon=False)

    ax1 = axes[1]
    ax1.plot(Ts, var, color=BLUE, lw=2.5, marker="o", ms=4)
    ax1.set_xlim(1.5, 1.0)   # approaching the edge to the right
    ax1.set_xlabel("temperature  T   (less independent trading) →  approaching the edge")
    ax1.set_ylabel("variance of the mood", color=BLUE)
    ax1.tick_params(axis="y", labelcolor=BLUE)
    ax2 = ax1.twinx()
    ax2.spines.top.set_visible(False)
    ax2.plot(Ts, ar1, color=RED, lw=2.5, marker="s", ms=4)
    ax2.set_ylabel("one-step autocorrelation", color=RED)
    ax2.tick_params(axis="y", labelcolor=RED)
    ax2.grid(False)
    ax1.set_title("Two early-warning signs climb together\n"
                  "wider swings (variance) and slower recovery (autocorrelation)")
    fig.tight_layout()
    fig.savefig(OUT + "ising-5-warning.png", bbox_inches="tight")
    plt.close(fig)

if __name__ == "__main__":
    import os
    os.makedirs(OUT, exist_ok=True)
    fig0(); fig1(); fig2(); fig3(); fig4(); fig5()
    print("wrote 6 figures to", OUT)
