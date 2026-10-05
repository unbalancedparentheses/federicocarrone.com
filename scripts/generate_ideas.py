#!/usr/bin/env python3
"""Build the Ideas constellation: the recurring ideas in the writing and how they connect.

Each idea is a list of phrases. A piece "uses" an idea when the phrases appear
in its text often enough to be a real thread rather than a passing mention.
Two ideas are linked when pieces use both; the more pieces, the stronger the
link. Positions come from a small deterministic force layout, so the picture
only changes when the writing does.

Titles count five times and descriptions twice, since what a piece says about
itself up front matters more than a passing line. When the automatic match is
wrong, a piece can correct it in its frontmatter:

  [extra]
  ideas_add = ["ergodicity"]      # idea ids from IDEAS below
  ideas_remove = ["crashes"]

Writes data/ideas.json for templates/explore.html (and the homepage band).

Usage:
  python3 scripts/generate_ideas.py          regenerate data/ideas.json
  python3 scripts/generate_ideas.py --check  fail if it is out of date
"""

import itertools
import json
import math
import pathlib
import random
import re
import sys
import tomllib

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
OUT = ROOT / "data" / "ideas.json"

# id, English label, Spanish label, side (systems / markets / culture), phrases.
# Phrases are matched case-insensitively as word starts, so "ergodic" also
# finds "ergodicity".
IDEAS = [
    ("ergodicity", "Ergodicity", "Ergodicidad", "markets", ["ergodic", "non-ergodic", "time average", "ensemble average"]),
    ("fat-tails", "Fat tails", "Colas pesadas", "markets", ["fat tail", "fat-tail", "heavy tail", "heavy-tail", "tail index", "extremistan"]),
    ("power-laws", "Power laws", "Leyes de potencias", "markets", ["power law", "power-law", "scale-free", "scale invariance"]),
    ("criticality", "Criticality", "Criticidad", "markets", ["critical point", "criticality", "phase transition", "tipping point", "self-organized"]),
    ("feedback", "Feedback loops", "Retroalimentación", "markets", ["feedback loop", "feedback", "self-reinforcing", "self-exciting"]),
    ("reflexivity", "Reflexivity", "Reflexividad", "markets", ["reflexiv"]),
    ("crashes", "Crashes", "Crashes", "markets", ["market crash", "crash", "crashes", "drawdown"]),
    ("leverage", "Leverage", "Apalancamiento", "markets", ["leverage", "margin call", "forced selling"]),
    ("convexity", "Convexity", "Convexidad", "markets", ["convex", "convexity", "jensen", "kelly"]),
    ("compounding", "Compounding", "Interés compuesto", "markets", ["compound", "compounding", "geometric mean", "growth rate"]),
    ("risk-models", "Risk models", "Modelos de riesgo", "markets", ["value at risk", "var ", "risk model", "risk management"]),
    ("companies", "Building companies", "Armar empresas", "markets", ["company", "companies", "founder", "startup", "entrepreneur", "lambdaclass"]),
    ("money", "Money", "Dinero", "markets", ["money", "currency", "inflation", "exchange rate", "stablecoin"]),
    ("fixed-points", "Fixed points", "Puntos fijos", "systems", ["fixed point", "fixed-point", "attractor"]),
    ("chaos", "Chaos", "Caos", "systems", ["chaos", "chaotic", "bifurcation", "logistic map"]),
    ("self-reference", "Self-reference", "Autorreferencia", "systems", ["self-reference", "self-referential", "gödel", "diagonal", "quine"]),
    ("proof", "Proof", "Demostración", "systems", ["proof", "theorem", "lean ", "formally verified", "formal verification", "formal method"]),
    ("types", "Types", "Tipos", "systems", ["type system", "type checker", "types", "typed", "type theory"]),
    ("capabilities", "Capabilities", "Capabilities", "systems", ["capabilit", "effect system", "effect handler", "ambient authority"]),
    ("compilers", "Compilers", "Compiladores", "systems", ["compiler", "compile"]),
    ("cryptography", "Cryptography", "Criptografía", "systems", ["cryptograph", "zero-knowledge", "commitment", "hash"]),
    ("ethereum", "Ethereum", "Ethereum", "systems", ["ethereum", "blockchain", "rollup", "validator", "crypto"]),
    ("ai", "AI", "IA", "systems", ["llm", "language model", "artificial intelligence", "ai ", "ai agent", "chatgpt", "claude"]),
    ("computation", "Computation", "Computación", "systems", ["turing", "computation", "computable", "lambda calculus"]),
    ("trust", "Trust", "Confianza", "systems", ["trust", "trusted", "trustless"]),
    ("institutions", "Institutions", "Instituciones", "culture", ["institution", "governance", "rule of law"]),
    ("coordination", "Coordination", "Coordinación", "culture", ["coordination", "cooperation", "collective action"]),
    ("legibility", "Legibility", "Legibilidad", "culture", ["legib", "goodhart", "seeing like a state"]),
    ("tacit-knowledge", "Tacit knowledge", "Conocimiento tácito", "culture", ["tacit", "craft", "judgment", "judgement"]),
    ("friction", "Friction", "Fricción", "culture", ["friction", "difficulty", "struggle"]),
    ("time", "The long run", "El largo plazo", "culture", ["long run", "long term", "long-term", "patience", "permanence", "durable", "endure"]),
    ("self", "The self", "El yo", "culture", ["consciousness", "inner self", "selfhood", "subjectiv", "interiority"]),
    ("culture", "Culture", "Cultura", "culture", ["culture", "cultural", "literature", "art and"]),
    ("meaning", "Meaning", "Sentido", "culture", ["nihilism", "telos", "meaningful", "a life worth", "sense of purpose"]),
    ("life", "Living systems", "Sistemas vivos", "culture", ["artificial life", "organism", "biolog", "natural selection", "self-replicat", "living system", "abiogenesis"]),
]

MIN_HITS = 4      # mentions needed for a piece to count as using an idea
# Ideas whose phrases are everyday words need more mentions; rare, specific
# ones need fewer.
MIN_HITS_FOR = {"proof": 8, "crashes": 6, "chaos": 6, "money": 5, "trust": 5, "companies": 5,
                "legibility": 3, "reflexivity": 3, "tacit-knowledge": 3}
MIN_LINK = 3      # pieces two ideas must share to be drawn as linked
W, H = 1000, 720  # layout box


def body(path):
    text = path.read_text(encoding="utf-8")
    end = text.index("+++", 3)
    fm = tomllib.loads(text[3:end])
    text = text[end + 3:]
    text = re.sub(r"(?ms)^\s*```.*?^\s*```", " ", text)   # code
    text = re.sub(r"\$\$.*?\$\$", " ", text, flags=re.S)   # display maths
    text = re.sub(r"\{[{%].*?[%}]\}", " ", text, flags=re.S)  # shortcodes
    text = re.sub(r"\]\([^)]*\)", "]", text)               # link targets
    # What a piece says about itself up front counts more than a passing line.
    head = (fm.get("title", "") + " ") * 5 + (fm.get("description", "") + " ") * 2
    return fm, " " + (head + text).lower() + " "


def pieces():
    out = []
    for path in sorted((CONTENT / "articles").glob("*/index.md")):
        out.append((path, ""))
    for series in sorted(p for p in (CONTENT / "series").iterdir() if p.is_dir()):
        for path in sorted(series.glob("*/index.md")):
            out.append((path, series.name))
    return out


def layout(nodes, links):
    """Fruchterman-Reingold with a fixed seed; heavier links pull harder."""
    rnd = random.Random(7)
    side_anchor = {"systems": (0.2, 0.66), "markets": (0.66, 0.66), "culture": (0.42, 0.22)}
    pos = {}
    for n in nodes:
        ax, ay = side_anchor[n["side"]]
        pos[n["id"]] = [ax * W + rnd.uniform(-60, 60), ay * H + rnd.uniform(-60, 60)]
    k = math.sqrt(W * H / len(nodes)) * 0.95
    temp = W / 8
    for step in range(600):
        disp = {i: [0.0, 0.0] for i in pos}
        ids = list(pos)
        for a, b in itertools.combinations(ids, 2):
            dx, dy = pos[a][0] - pos[b][0], pos[a][1] - pos[b][1]
            d = math.hypot(dx, dy) or 0.01
            f = k * k / d
            disp[a][0] += dx / d * f; disp[a][1] += dy / d * f
            disp[b][0] -= dx / d * f; disp[b][1] -= dy / d * f
        for l in links:
            a, b, w = l["a"], l["b"], l["w"]
            dx, dy = pos[a][0] - pos[b][0], pos[a][1] - pos[b][1]
            d = math.hypot(dx, dy) or 0.01
            f = d * d / k * (0.25 + 0.12 * w)
            disp[a][0] -= dx / d * f; disp[a][1] -= dy / d * f
            disp[b][0] += dx / d * f; disp[b][1] += dy / d * f
        for n in nodes:  # a gentle pull toward the node's side keeps the three regions readable
            ax, ay = side_anchor[n["side"]]
            disp[n["id"]][0] += (ax * W - pos[n["id"]][0]) * 0.9
            disp[n["id"]][1] += (ay * H - pos[n["id"]][1]) * 0.9
        for i in ids:
            dx, dy = disp[i]
            d = math.hypot(dx, dy) or 0.01
            pos[i][0] += dx / d * min(d, temp)
            pos[i][1] += dy / d * min(d, temp)
            pos[i][0] = min(W - 70, max(70, pos[i][0]))
            pos[i][1] = min(H - 40, max(80, pos[i][1]))
        temp = max(1.0, temp * 0.985)
    return {i: (round(x, 1), round(y, 1)) for i, (x, y) in pos.items()}


def radius(n):
    return 5 + n["n"] * 0.9


def unclutter(nodes, pos):
    """Push apart nodes whose label boxes would overlap.

    Labels sit to the right of their dot, so each node occupies a box from the
    left edge of the dot to the end of its (longest-language) label.
    """
    pos = {k: list(v) for k, v in pos.items()}
    info = {n["id"]: (radius(n), 8.4 * max(len(n["en"]), len(n["es"]))) for n in nodes}
    ids = [n["id"] for n in nodes]
    gap_y = 26

    def box(i):
        r, w = info[i]
        x, y = pos[i]
        return x - r - 4, x + r + 8 + w

    for _ in range(400):
        moved = False
        for a, b in itertools.combinations(ids, 2):
            dy = pos[b][1] - pos[a][1]
            if abs(dy) >= gap_y:
                continue
            la, ra = box(a)
            lb, rb = box(b)
            overlap = min(ra, rb) - max(la, lb)
            if overlap <= 0:
                continue
            # move vertically: cheaper than sliding labels sideways, keeps the clusters
            push = (gap_y - abs(dy)) / 2 + 0.5
            sgn = 1 if dy >= 0 else -1
            pos[a][1] -= push * sgn
            pos[b][1] += push * sgn
            moved = True
        for i in ids:
            r, w = info[i]
            pos[i][0] = min(W - r - 8 - w, max(r + 4, pos[i][0]))
            pos[i][1] = min(H - 20, max(20, pos[i][1]))
        if not moved:
            break
    return {i: (round(x, 1), round(y, 1)) for i, (x, y) in pos.items()}


def build():
    uses = {i[0]: [] for i in IDEAS}
    for path, series in pieces():
        fm, text = body(path)
        if fm.get("draft") or fm.get("extra", {}).get("unlisted"):
            continue
        rel = str(path.relative_to(CONTENT))
        # Manual corrections in [extra]: ideas_add / ideas_remove (idea ids).
        extra = fm.get("extra", {})
        manual = {i: 1000 for i in extra.get("ideas_add", [])}
        manual.update({i: -100000 for i in extra.get("ideas_remove", [])})
        unknown = set(manual) - {i[0] for i in IDEAS}
        if unknown:
            sys.exit(f"{rel}: unknown idea ids in ideas_add/ideas_remove: {sorted(unknown)}")
        for iid, _, _, _, phrases in IDEAS:
            hits = sum(len(re.findall(r"(?<![a-z])" + re.escape(p), text)) for p in phrases)
            hits += manual.get(iid, 0)
            if hits >= MIN_HITS_FOR.get(iid, MIN_HITS):
                uses[iid].append({"path": rel, "has_es": path.with_name("index.es.md").exists(),
                                  "series": series, "hits": hits})
    nodes = []
    for iid, en, es, side, _ in IDEAS:
        ps = sorted(uses[iid], key=lambda u: -u["hits"])
        if len(ps) < 2:
            continue
        nodes.append({"id": iid, "en": en, "es": es, "side": side, "n": len(ps),
                      "pieces": [{k: v for k, v in u.items() if k != "hits"} for u in ps]})
    keep = {n["id"] for n in nodes}
    # Strong links (MIN_LINK shared pieces) always; and every idea keeps its two
    # strongest links, so an idea that lives in only a few pieces still shows
    # where it connects instead of floating alone.
    shared = {}
    for a, b in itertools.combinations([n["id"] for n in nodes], 2):
        w = len({u["path"] for u in uses[a]} & {u["path"] for u in uses[b]})
        if w:
            shared[(a, b)] = w
    chosen = {pair for pair, w in shared.items() if w >= MIN_LINK}
    for n in nodes:
        mine = sorted(((w, pair) for pair, w in shared.items() if n["id"] in pair), reverse=True)
        chosen.update(pair for _, pair in mine[:2])
    links = [{"a": a, "b": b, "w": shared[(a, b)]} for a, b in sorted(chosen)]
    pos = layout(nodes, links)
    pos = unclutter(nodes, pos)
    for n in nodes:
        n["x"], n["y"] = pos[n["id"]]
    for l in links:
        l["x1"], l["y1"] = pos[l["a"]]
        l["x2"], l["y2"] = pos[l["b"]]
    return {"nodes": nodes, "links": links}


def main():
    data = build()
    out = json.dumps(data, indent=1, ensure_ascii=False) + "\n"
    if "--check" in sys.argv:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != out:
            print("data/ideas.json is stale; run: make generate-ideas")
            sys.exit(1)
        return
    OUT.write_text(out, encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}: {len(data['nodes'])} ideas, {len(data['links'])} links")
    for n in sorted(data["nodes"], key=lambda n: -n["n"]):
        print(f"  {n['en']:<18} {n['n']:>3} pieces")


if __name__ == "__main__":
    main()
