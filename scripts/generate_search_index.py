#!/usr/bin/env python3
"""Generate lean full-text search indexes for English and Spanish.

Zola's built-in elasticlunr JSON is ~1 MB per language (92% unused inverted
index) while truncating body content to 400 characters. This script writes
compact full-text JSON indexes (`static/search-index.en.json` and
`static/search-index.es.json`) covering articles, series, episodes, talks,
explore, data, about, and the Licenciatura pages.

Usage:
  python3 scripts/generate_search_index.py
"""

import json
import pathlib
import re
import tomllib

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
STATIC = ROOT / "static"
CONFIG = tomllib.loads((ROOT / "config.toml").read_text(encoding="utf-8"))
KW_EN = CONFIG.get("extra", {}).get("keyword_display", {})
KW_ES = CONFIG.get("extra", {}).get("keyword_display_es", {})


def parse_md(path: pathlib.Path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("+++"):
        return {}, text
    end = text.index("+++", 3)
    fm = tomllib.loads(text[3:end])
    return fm, text[end + 3 :]


def clean_body(md: str) -> str:
    # Strip shortcodes, HTML comments/tags, code fences, display math, image links, URLs.
    s = re.sub(r"<!--.*?-->", " ", md, flags=re.S)
    s = re.sub(r"\{[{%].*?[%}]\}", " ", s, flags=re.S)
    s = re.sub(r"(?ms)^\s*```.*?^\s*```", " ", s)
    s = re.sub(r"\$\$.*?\$\$", " ", s, flags=re.S)
    s = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r" \1 ", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"(?m)^#{1,6}\s+", "", s)
    s = re.sub(r"(?m)^>\s*", "", s)
    s = re.sub(r"[*_`~]", "", s)
    s = re.sub(r"\[\^[^\]]+\]:?", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def slug_for_dir(name: str, fm: dict) -> str:
    if fm.get("slug"):
        return str(fm["slug"])
    return re.sub(r"^\d{4}-\d{2}-\d{2}-", "", name)


def display_keywords(raw_kws, lang: str):
    out = []
    for k in raw_kws or []:
        if lang == "es":
            out.append(KW_ES.get(k, KW_EN.get(k, k)))
        else:
            out.append(KW_EN.get(k, k))
    return out


def build_index(lang: str):
    es = lang == "es"
    lp = "/es" if es else ""
    idx_name = "index.es.md" if es else "index.md"
    sec_name = "_index.es.md" if es else "_index.md"
    docs = []

    def add_doc(path_url: str, title: str, desc: str, body: str, section: str, date_str: str = "", keywords=None):
        if not title:
            return
        doc = {
            "p": path_url,
            "t": title,
            "d": desc or "",
            "s": section,
            "b": clean_body(body),
        }
        if date_str:
            doc["dt"] = str(date_str)[:10]
        if keywords:
            doc["k"] = keywords
        docs.append(doc)

    # Articles
    for d in sorted((CONTENT / "articles").iterdir()):
        f = d / idx_name
        if not d.is_dir() or not f.exists():
            continue
        fm, body = parse_md(f)
        if fm.get("draft") or fm.get("extra", {}).get("unlisted"):
            continue
        slug = slug_for_dir(d.name, fm)
        add_doc(
            f"{lp}/articles/{slug}/",
            fm.get("title", ""),
            fm.get("description", ""),
            body,
            "Ensayo" if es else "Essay",
            fm.get("date", ""),
            display_keywords(fm.get("taxonomies", {}).get("keywords", []), lang),
        )

    # Series & episodes
    for sdir in sorted((CONTENT / "series").iterdir()):
        sf = sdir / sec_name
        if not sdir.is_dir() or sdir.name.startswith("_") or not sf.exists():
            continue
        sfm, sbody = parse_md(sf)
        stitle = sfm.get("title", sdir.name)
        ep_count = 0
        for ed in sorted(sdir.iterdir()):
            ef = ed / idx_name
            if not ed.is_dir() or ed.name.startswith("_") or not ef.exists():
                continue
            efm, ebody = parse_md(ef)
            if efm.get("draft") or efm.get("extra", {}).get("unlisted"):
                continue
            ep_count += 1
            slug = slug_for_dir(ed.name, efm)
            add_doc(
                f"{lp}/series/{sdir.name}/{slug}/",
                efm.get("title", ""),
                efm.get("description", ""),
                ebody,
                stitle,
                efm.get("date", ""),
                display_keywords(efm.get("taxonomies", {}).get("keywords", []), lang),
            )
        if ep_count > 0:
            add_doc(
                f"{lp}/series/{sdir.name}/",
                stitle,
                sfm.get("description", ""),
                sbody,
                "Serie" if es else "Series",
            )

    # Talks
    for d in sorted((CONTENT / "talks").iterdir()):
        f = d / idx_name
        if not d.is_dir() or d.name.startswith("_") or not f.exists():
            continue
        fm, body = parse_md(f)
        if fm.get("draft"):
            continue
        slug = slug_for_dir(d.name, fm)
        add_doc(
            f"{lp}/talks/{slug}/",
            fm.get("title", ""),
            fm.get("description", ""),
            body,
            "Charla" if es else "Talk",
            fm.get("date", ""),
        )

    # Flat sections: explore, data
    for dirname, label_en, label_es in [
        ("explore", "Explore", "Explorar"),
        ("data", "Data", "Datos"),
    ]:
        sdir = CONTENT / dirname
        if not sdir.is_dir():
            continue
        for f in sorted(sdir.glob("*.md")):
            if f.name.startswith("_"):
                continue
            is_es_file = f.name.endswith(".es.md")
            if es != is_es_file:
                continue
            fm, body = parse_md(f)
            if fm.get("draft"):
                continue
            stem = f.name[:-6] if is_es_file else f.name[:-3]
            add_doc(
                f"{lp}/{dirname}/{stem}/",
                fm.get("title", ""),
                fm.get("description", ""),
                body,
                label_es if es else label_en,
            )

    # Licenciatura pages
    for rel_dir in ["licenciatura-sistemas-complejos", "licenciatura-sistemas-complejos/plan"]:
        f = CONTENT / rel_dir / sec_name
        if f.exists():
            fm, body = parse_md(f)
            if not fm.get("draft"):
                add_doc(
                    f"{lp}/{rel_dir}/",
                    fm.get("title", ""),
                    fm.get("description", ""),
                    body,
                    "Licenciatura" if es else "Complex Systems",
                )

    return docs


def main():
    for lang in ("en", "es"):
        docs = build_index(lang)
        out = STATIC / f"search-index.{lang}.json"
        payload = json.dumps(docs, ensure_ascii=False, separators=(",", ":"))
        out.write_text(payload, encoding="utf-8")
        print(f"wrote {out.relative_to(ROOT)}: {len(docs)} docs ({len(payload) // 1024} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
