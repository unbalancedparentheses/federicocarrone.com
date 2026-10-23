"""Exact binomial probabilities and contributions to expected compounded wealth."""
from pathlib import Path
from math import comb

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parents[1] / "static/images/charts"
OUT.mkdir(parents=True, exist_ok=True)
N = 40
h = list(range(N + 1))
probability = [comb(N, k) * 0.5**N for k in h]
contribution = [comb(N, k) * 0.75**k * 0.25**(N-k) for k in h]
assert abs(sum(probability) - 1) < 1e-12
assert abs(sum(contribution) - 1) < 1e-12

labels = {
    "en": ("The histories you see and the histories that carry the mean",
           "Number of heads in 40 fair coin tosses", "Probability / share of expectation",
           "Probability of this many heads", "Share of expected wealth",
           "30+ heads: 0.11% of histories, 58.4% of expected wealth"),
    "es": ("Las historias que ves y las que sostienen el promedio",
           "Cantidad de caras en 40 lanzamientos de una moneda justa", "Probabilidad / parte de la esperanza",
           "Probabilidad de esta cantidad de caras", "Parte de la riqueza esperada",
           "30+ caras: 0,11% de las historias, 58,4% de la riqueza esperada"),
}
plt.rcParams.update({"font.size": 11, "svg.fonttype": "none", "svg.hashsalt": "average-histories"})
for lang, (title, xlabel, ylabel, first, second, note) in labels.items():
    fig, ax = plt.subplots(figsize=(10, 5.6), layout="constrained")
    fig.set_facecolor("#faf9f6")
    ax.set_facecolor("#faf9f6")
    ax.axvspan(29.5, 40.5, color="#a96720", alpha=0.08)
    ax.plot(h, probability, "o-", color="#24658a", ms=3, lw=2, label=first)
    ax.plot(h, contribution, "o-", color="#a96720", ms=3, lw=2, label=second)
    ax.set(xlim=(0, 40), ylim=(0, 0.18), xlabel=xlabel, ylabel=ylabel)
    ax.set_title(title, loc="left", pad=18, fontsize=14)
    ax.set_xticks(range(0, 41, 5))
    ax.set_yticks([0, .04, .08, .12, .16], ["0%", "4%", "8%", "12%", "16%"])
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", alpha=.16)
    ax.legend(loc="upper left", frameon=False, fontsize=10)
    fig.supxlabel(note, fontsize=10, color="#5b534b")
    svg_path = OUT / f"average-histories-{lang}.svg"
    fig.savefig(svg_path, metadata={"Date": None})
    svg_path.write_text("\n".join(line.rstrip() for line in svg_path.read_text().splitlines()) + "\n")
    if lang == "en":
        fig.savefig("/private/tmp/average-histories-preview.png", dpi=150)
    plt.close(fig)
print(f"P(H >= 30) = {sum(probability[30:]):.12f}")
print(f"Share of expected wealth = {sum(contribution[30:]):.12f}")
print(f"Median wealth from $100 = ${100*.75**20:.12f}")
