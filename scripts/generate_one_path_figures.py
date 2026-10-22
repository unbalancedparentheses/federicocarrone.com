"""
One Path figures, from real data.

volatility drag across currencies: for each of the 40 currencies in
forex-centuries, the measured gap between the average annual change and the
compound annual change, against the gap σ²/2 predicts. Calm currencies sit on
the diagonal. Violent ones leave it, mostly below: σ²/2 is the second-order
term, and the third, +E[R³]/3, is large and positive when the big moves are
devaluations (jumps up in the exchange rate).

Data: data/forex-centuries/yearly_log_returns.csv, copied from
https://github.com/unbalancedparentheses/forex-centuries at commit
f79a85bf6ae0dbad8d79ea56902caef43c7bd947 (data/derived/analysis/yearly_log_returns.csv, MeasuringWorth rates).
"""
import csv
import math
import statistics as st

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import rcParams

rcParams.update({
    "figure.dpi": 300, "savefig.dpi": 300, "font.size": 11,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.alpha": 0.25, "figure.facecolor": "white",
})
BLUE = "#2b6cb0"; RED = "#c53030"; GRAY = "#718096"
OUT = "static/images/charts/"
DATA = "data/forex-centuries/yearly_log_returns.csv"

LABELS = {
    "en": {
        "x": "drag predicted by σ²/2 (per year)",
        "y": "measured gap: average minus compound change (per year)",
        "line": "measured = predicted",
        "calm": "calm currencies sit on the line",
        "wild": "violent currencies leave the line:\nbig jumps make the skew term matter",
        "off": "Germany (1923) and Venezuela are far off the chart",
        "title": "Volatility drag in 40 currencies, 1791 to 2025",
    },
    "es": {
        "x": "arrastre que predice σ²/2 (por año)",
        "y": "brecha medida: cambio promedio menos compuesto (por año)",
        "line": "medido = predicho",
        "calm": "las monedas tranquilas caen sobre la línea",
        "wild": "las monedas violentas se salen de la línea:\nlos saltos grandes hacen pesar la asimetría",
        "off": "Alemania (1923) y Venezuela quedan muy fuera del gráfico",
        "title": "Arrastre de la volatilidad en 40 monedas, 1791 a 2025",
    },
}
NAMES_ES = {"Netherlands": "Países Bajos", "Singapore": "Singapur", "Mexico": "México",
            "Brazil": "Brasil", "Argentina": "Argentina", "Chile": "Chile", "Japan": "Japón"}
ANNOTATE = ["Singapore", "Netherlands", "Japan", "Mexico", "Chile", "Brazil", "Argentina"]


def load():
    rows = list(csv.reader(open(DATA)))
    header, data = rows[0], rows[1:]
    points = []
    for j, country in enumerate(header[1:], 1):
        logs = [float(r[j]) for r in data if r[j] != ""]
        if len(logs) < 30:
            continue
        simple = [math.exp(x) - 1 for x in logs]
        measured = st.mean(simple) - (math.exp(st.mean(logs)) - 1)
        predicted = st.pvariance(simple) / 2
        points.append((country, predicted, measured))
    return points


def figure(points, lang):
    t = LABELS[lang]
    lo, hi = 5e-4, 20
    fig, ax = plt.subplots(figsize=(8.5, 6.2))
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.plot([lo, hi], [lo, hi], color=GRAY, lw=1.5, ls="--", label=t["line"])
    shown = [p for p in points if lo <= p[1] <= hi and lo <= p[2] <= hi]
    for country, x, y in shown:
        off = not (0.8 * x <= y <= 1.25 * x)
        ax.scatter(x, y, s=34, color=RED if off else BLUE, zorder=3, alpha=0.85)
        if country in ANNOTATE:
            name = NAMES_ES.get(country, country) if lang == "es" else country
            ax.annotate(name, (x, y), xytext=(6, -4), textcoords="offset points", fontsize=9)
    ax.set_xlim(lo, hi); ax.set_ylim(lo, hi)
    pct = lambda v, _: f"{v * 100:g}%".replace(".", "," if lang == "es" else ".")
    ax.xaxis.set_major_formatter(plt.FuncFormatter(pct))
    ax.yaxis.set_major_formatter(plt.FuncFormatter(pct))
    ax.set_xlabel(t["x"]); ax.set_ylabel(t["y"])
    ax.set_title(t["title"], loc="left", fontsize=12)
    ax.text(1.2e-3, 1.1e-2, t["calm"], color=BLUE, fontsize=9.5)
    ax.text(1.2e-1, 3e-2, t["wild"], color=RED, fontsize=9.5)
    ax.text(lo * 1.15, hi / 1.6, t["off"], color=GRAY, fontsize=8.5)
    ax.legend(loc="lower right", frameon=False, fontsize=9)
    fig.tight_layout()
    suffix = "" if lang == "en" else "-es"
    fig.savefig(f"{OUT}one-path-currency-drag{suffix}.png")
    plt.close(fig)


if __name__ == "__main__":
    pts = load()
    for lang in ("en", "es"):
        figure(pts, lang)
    print(f"{len(pts)} currencies; wrote {OUT}one-path-currency-drag(.png, -es.png)")
