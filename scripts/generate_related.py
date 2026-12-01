#!/usr/bin/env python3
"""Precompute relevance-ranked 'Read next' recommendations into data/related.json.

Scores pairs of published articles and series episodes by:
  - IDF-weighted shared ideas from data/ideas.json
  - IDF-weighted shared frontmatter keywords
  - Mild diversity adjustment so a series episode doesn't only recommend its own series

Outputs both English and Spanish lookup maps (Spanish entries only link to pages
that have a local .es.md translation).

Usage:
  python3 scripts/generate_related.py          regenerate data/related.json
  python3 scripts/generate_related.py --check  fail if data/related.json is stale
"""

import json
import math
import pathlib
import sys
import tomllib

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
IDEAS_PATH = ROOT / "data" / "ideas.json"
OUT = ROOT / "data" / "related.json"

TOP_K = 3


def parse_frontmatter(path: pathlib.Path) -> dict:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("+++"):
        return {}
    end = text.index("+++", 3)
    return tomllib.loads(text[3:end])


def collect_pieces():
    pieces = []
    for path in sorted((CONTENT / "articles").glob("*/index.md")):
        fm = parse_frontmatter(path)
        if fm.get("draft") or fm.get("extra", {}).get("unlisted"):
            continue
        rel = str(path.relative_to(CONTENT))
        es_path = path.with_name("index.es.md")
        pieces.append({
            "path": rel,
            "es_path": str(es_path.relative_to(CONTENT)) if es_path.exists() else None,
            "series": "",
            "date": str(fm.get("date", "")),
            "keywords": set(k.lower() for k in fm.get("taxonomies", {}).get("keywords", [])),
            "ideas": set(),
        })
    for series_dir in sorted(p for p in (CONTENT / "series").iterdir() if p.is_dir()):
        for path in sorted(series_dir.glob("*/index.md")):
            fm = parse_frontmatter(path)
            if fm.get("draft") or fm.get("extra", {}).get("unlisted"):
                continue
            rel = str(path.relative_to(CONTENT))
            es_path = path.with_name("index.es.md")
            pieces.append({
                "path": rel,
                "es_path": str(es_path.relative_to(CONTENT)) if es_path.exists() else None,
                "series": series_dir.name,
                "date": str(fm.get("date", "")),
                "keywords": set(k.lower() for k in fm.get("taxonomies", {}).get("keywords", [])),
                "ideas": set(),
            })
    return pieces


def build():
    pieces = collect_pieces()
    by_path = {p["path"]: p for p in pieces}

    if IDEAS_PATH.exists():
        ideas_data = json.loads(IDEAS_PATH.read_text(encoding="utf-8"))
        for node in ideas_data.get("nodes", []):
            iid = node["id"]
            for u in node.get("pieces", []):
                if u["path"] in by_path:
                    by_path[u["path"]]["ideas"].add(iid)

    n_docs = max(1, len(pieces))
    kw_df = {}
    idea_df = {}
    for p in pieces:
        for k in p["keywords"]:
            kw_df[k] = kw_df.get(k, 0) + 1
        for i in p["ideas"]:
            idea_df[i] = idea_df.get(i, 0) + 1

    kw_idf = {k: math.log(1.0 + n_docs / df) for k, df in kw_df.items()}
    idea_idf = {i: math.log(1.0 + n_docs / df) for i, df in idea_df.items()}

    def score(a, b):
        shared_kw = a["keywords"] & b["keywords"]
        shared_id = a["ideas"] & b["ideas"]
        if not shared_kw and not shared_id:
            return 0.0
        s = sum(idea_idf[i] for i in shared_id) * 2.5 + sum(kw_idf[k] for k in shared_kw) * 1.5
        # Normalize slightly by union size so overly tagged pieces don't dominate everything.
        denom = math.sqrt(max(1, len(a["keywords"]) + len(a["ideas"]))) * math.sqrt(max(1, len(b["keywords"]) + len(b["ideas"])))
        s = s / max(1.0, math.sqrt(denom))
        # Mild downweight for episodes in the exact same series (already linked via prev/next).
        if a["series"] and a["series"] == b["series"]:
            s *= 0.65
        return s

    def pick_top(src, candidates):
        ranked = []
        for cand in candidates:
            if cand["path"] == src["path"]:
                continue
            sc = score(src, cand)
            if sc > 0:
                ranked.append((sc, cand["date"], cand))
        ranked.sort(key=lambda x: (-round(x[0], 6), x[1]), reverse=False)
        # Sort by score desc, then date desc, then path asc for full determinism.
        ranked.sort(key=lambda x: (-round(x[0], 6), -int(x[1].replace("-", "")[:8] or 0), x[2]["path"]))

        chosen = []
        same_series_count = 0
        for _, _, cand in ranked:
            if len(chosen) >= TOP_K:
                break
            if src["series"] and cand["series"] == src["series"]:
                if same_series_count >= 1:
                    continue
                same_series_count += 1
            chosen.append(cand)
        return chosen

    en_map = {}
    es_map = {}
    es_candidates = [p for p in pieces if p["es_path"]]
    for p in sorted(pieces, key=lambda x: x["path"]):
        en_top = pick_top(p, pieces)
        en_map[p["path"]] = [c["path"] for c in en_top]
        if p["es_path"]:
            es_top = pick_top(p, es_candidates)
            es_map[p["path"]] = [c["es_path"] for c in es_top]

    return {"en": en_map, "es": es_map}


def main():
    data = build()
    out = json.dumps(data, indent=1, ensure_ascii=False) + "\n"
    if "--check" in sys.argv:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != out:
            print("data/related.json is stale; run: make generate-related")
            return 1
        return 0
    OUT.write_text(out, encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}: {len(data['en'])} EN entries, {len(data['es'])} ES entries")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
