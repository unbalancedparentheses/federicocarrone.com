"""
Figures for the 'Faster Than Exponential' essay (Sornette).
Bubbles as finite-time singularities, the log-periodic signature, and the
dragon-king departure from a power-law tail.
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
BLUE = "#2b6cb0"; RED = "#c53030"; GRAY = "#718096"; GREEN = "#2f855a"
OUT = "static/images/charts/"


# -------- Figure 1: exponential vs faster-than-exponential growth
def fig1():
    tc = 1.0
    t = np.linspace(0, 0.965, 400)
    exp = np.exp(2.0 * t)                       # steady growth rate
    sup = (tc - t) ** (-1.0)                    # finite-time singularity
    exp = exp / exp[0]; sup = sup / sup[0]

    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.3))
    axes[0].plot(t, exp, color=BLUE, lw=2.5, label="exponential (steady growth rate)")
    axes[0].plot(t, sup, color=RED, lw=2.5, label="faster than exponential")
    axes[0].axvline(tc, color=GRAY, ls="--", lw=1.2)
    axes[0].text(tc - 0.02, axes[0].get_ylim()[1] * 0.5, "crash time", rotation=90,
                 ha="right", va="center", color=GRAY, fontsize=9)
    axes[0].set_ylim(0, 40)
    axes[0].set_title("Same start, different fate")
    axes[0].legend(fontsize=8.5, frameon=False, loc="upper left")

    axes[1].semilogy(t, exp, color=BLUE, lw=2.5)
    axes[1].semilogy(t, sup, color=RED, lw=2.5)
    axes[1].axvline(tc, color=GRAY, ls="--", lw=1.2)
    axes[1].set_title("On a log scale\nexponential is straight; the bubble still curves up")
    for ax in axes:
        ax.set_xlabel("time  (crash at the dashed line)")
    axes[0].set_ylabel("price")
    fig.tight_layout()
    fig.savefig(OUT + "fte-1-superexponential.png", bbox_inches="tight")
    plt.close(fig)


# -------- Figure 2: the log-periodic bubble signature
def fig2():
    tc = 1.0
    t = np.linspace(0.0, 0.992, 2000)
    dt = tc - t
    m, omega, phi = 0.5, 9.0, 0.5
    price = 10 - 7 * dt ** m * (1 + 0.10 * np.cos(omega * np.log(dt) + phi))

    fig, ax = plt.subplots(figsize=(8.4, 5))
    ax.plot(t, price, color=BLUE, lw=2)
    ax.axvline(tc, color=RED, ls="--", lw=1.4)
    ax.text(tc - 0.01, price.min() + 0.5, "predicted crash time",
            rotation=90, ha="right", va="bottom", color=RED, fontsize=9)
    ax.plot([tc, 1.04], [price[-1], price[-1] - 4], color=RED, lw=2, alpha=0.6)
    ax.set_xlim(0, 1.05)
    ax.set_xlabel("time")
    ax.set_ylabel("price")
    ax.set_title("A bubble that accelerates, with wobbles that speed up near the end\n"
                 "the faster-than-exponential climb plus log-periodic oscillations")
    fig.tight_layout()
    fig.savefig(OUT + "fte-2-logperiodic.png", bbox_inches="tight")
    plt.close(fig)


# -------- Figure 3: dragon kings depart from the power-law tail
def fig3():
    # power-law body: points sitting on a straight log-log line
    x = np.logspace(0, 3, 22)
    y = x ** (-1.5)
    y = y / y[0] * 0.4
    rng = np.random.default_rng(2)
    y_noisy = y * rng.lognormal(0, 0.12, size=x.size)

    fig, ax = plt.subplots(figsize=(8, 5.4))
    ax.loglog(x, y_noisy, "o", color=BLUE, ms=6, label="ordinary events (a power law)")
    ax.loglog(x, y, color=GRAY, ls="--", lw=1.5, label="the power-law line, extrapolated")

    # dragon kings: a few points sitting ABOVE the extrapolated line at large x
    xk = np.array([1500.0, 2600.0, 4200.0])
    yk = xk ** (-1.5) / x[0] ** (-1.5) * 0.4 * np.array([60, 120, 260])
    ax.loglog(xk, yk, "*", color=RED, ms=18, label="dragon kings (off the line)")

    ax.annotate("on the line:\njust a rare draw\n(a black swan)",
                xy=(x[-4], y_noisy[-4]), xytext=(20, 2e-4),
                fontsize=9, color=BLUE,
                arrowprops=dict(arrowstyle="->", color=BLUE))
    ax.annotate("above the line:\nits own mechanism\n(a dragon king)",
                xy=(xk[1], yk[1]), xytext=(120, 0.05),
                fontsize=9, color=RED,
                arrowprops=dict(arrowstyle="->", color=RED))

    ax.set_xlabel("event size")
    ax.set_ylabel("how often it happens")
    ax.set_title("Black swans sit on the line. Dragon kings sit above it.")
    ax.legend(fontsize=8.5, frameon=False, loc="lower left")
    fig.tight_layout()
    fig.savefig(OUT + "fte-3-dragon-king.png", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    import os
    os.makedirs(OUT, exist_ok=True)
    fig1(); fig2(); fig3()
    print("wrote 3 FTE figures to", OUT)
