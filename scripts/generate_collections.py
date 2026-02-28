#!/usr/bin/env python3
"""Generate collections.json, llms.txt, and llms-full.txt from site content."""

import json
import os
import re
from datetime import date
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:
    import tomli as tomllib

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
DATA = ROOT / "data"
STATIC = ROOT / "static"
BASE_URL = "https://federicocarrone.com"


def load_toml(name: str) -> dict:
    path = DATA / f"{name}.toml"
    return tomllib.loads(path.read_text(encoding="utf-8"))


def parse_frontmatter(text):
    """Extract TOML frontmatter and body from a markdown file."""
    if not text.startswith("+++"):
        return {}, text
    try:
        end = text.index("+++", 3)
    except ValueError:
        return {}, text
    fm_text = text[3:end].strip()
    body = text[end + 3:].strip()
    meta = {}
    for line in fm_text.split("\n"):
        line = line.strip()
        if "=" in line and not line.startswith("[") and not line.startswith("#"):
            key, val = line.split("=", 1)
            key = key.strip()
            val = val.strip().strip('"')
            meta[key] = val
    return meta, body


def get_articles():
    articles = []
    articles_dir = CONTENT / "articles"
    for d in sorted(articles_dir.iterdir()):
        index = d / "index.md"
        if not index.exists():
            continue
        meta, body = parse_frontmatter(index.read_text())
        if meta.get("title"):
            slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", d.name)
            articles.append({
                "title": meta["title"],
                "date": meta.get("date", ""),
                "description": meta.get("description", ""),
                "url": f"{BASE_URL}/articles/{slug}/",
                "body": body,
            })
    articles.sort(key=lambda x: x["date"], reverse=True)
    return articles


def get_series():
    series_list = []
    series_dir = CONTENT / "series"
    for d in sorted(series_dir.iterdir()):
        if d.name.startswith("_") or not d.is_dir():
            continue
        index = d / "_index.md"
        if not index.exists():
            continue
        meta, body = parse_frontmatter(index.read_text())
        episodes = []
        for ep_dir in sorted(d.iterdir()):
            ep_index = ep_dir / "index.md"
            if not ep_index.exists():
                continue
            ep_meta, ep_body = parse_frontmatter(ep_index.read_text())
            if ep_meta.get("title"):
                ep_slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", ep_dir.name)
                episodes.append({
                    "title": ep_meta["title"],
                    "date": ep_meta.get("date", ""),
                    "description": ep_meta.get("description", ""),
                    "url": f"{BASE_URL}/series/{d.name}/{ep_slug}/",
                    "body": ep_body,
                })
        episodes.sort(key=lambda x: x["date"], reverse=True)
        series_list.append({
            "title": meta["title"],
            "description": meta.get("description", ""),
            "url": f"{BASE_URL}/series/{d.name}/",
            "episodes": episodes,
        })
    return series_list


def get_talks():
    talks = []
    talks_dir = CONTENT / "talks"
    for d in sorted(talks_dir.iterdir()):
        if d.name.startswith("_") or not d.is_dir():
            continue
        index = d / "index.md"
        if not index.exists():
            continue
        meta, body = parse_frontmatter(index.read_text())
        if meta.get("title"):
            slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", d.name)
            talks.append({
                "title": meta["title"],
                "date": meta.get("date", ""),
                "description": meta.get("description", ""),
                "url": f"{BASE_URL}/talks/{slug}/",
            })
    talks.sort(key=lambda x: x["date"], reverse=True)
    return talks


def build_collections():
    collections = []
    for name, title, description in [
        ("reading", "Reading", "Book recommendations from Federico Carrone"),
        ("screens", "Screens", "Anime, animation, movies, series, and games recommendations from Federico Carrone"),
        ("listening", "Listening", "Podcasts and videos I recommend"),
        ("backlog", "Backlog", "Books, series, movies, anime, and podcasts I want to read, watch, or listen to"),
    ]:
        collections.append({
            "title": title,
            "url": f"{BASE_URL}/{name}/",
            "description": description,
        })
    return {
        "site": BASE_URL,
        "title": "Federico Carrone Collections",
        "updated": date.today().isoformat(),
        "items": collections,
    }


def generate_llms_txt(articles, series_list, talks):
    lines = []
    lines.append("# Federico Carrone")
    lines.append("")
    lines.append("> Personal website of Federico Carrone. Building Ethereum infrastructure, programming languages, and formally verified systems through LambdaClass. Holding companies in distributed systems, AI, gaming, wine, and culture through Ergodic Group.")
    lines.append("")
    lines.append("Federico Carrone writes about distributed systems, cryptography, formal verification, programming language design, institutional design, and what compounds over time.")
    lines.append("")

    lines.append("## Articles")
    lines.append("")
    for a in articles:
        desc = f": {a['description']}" if a["description"] else ""
        lines.append(f"- [{a['title']}]({a['url']}){desc}")
    lines.append("")

    lines.append("## Series")
    lines.append("")
    for s in series_list:
        lines.append(f"### {s['title']}")
        lines.append("")
        if s["description"]:
            lines.append(s["description"])
            lines.append("")
        for ep in s["episodes"]:
            desc = f": {ep['description']}" if ep["description"] else ""
            lines.append(f"- [{ep['title']}]({ep['url']}){desc}")
        lines.append("")

    lines.append("## Talks")
    lines.append("")
    for t in talks:
        desc = f": {t['description']}" if t["description"] else ""
        lines.append(f"- [{t['title']}]({t['url']}){desc}")
    lines.append("")

    lines.append("## About")
    lines.append("")
    lines.append(f"- [About Federico Carrone]({BASE_URL}/about/): Background, philosophy, and approach to building technology companies")
    lines.append("")

    lines.append("## Optional")
    lines.append("")
    lines.append(f"- [All Articles]({BASE_URL}/articles/): Complete list of articles")
    lines.append(f"- [All Series]({BASE_URL}/series/): Complete list of article series")
    lines.append(f"- [Topics]({BASE_URL}/keywords/): Browse articles by keyword")
    lines.append(f"- [Reading List]({BASE_URL}/reading/): Book recommendations")
    lines.append(f"- [Screens]({BASE_URL}/screens/): Anime, animation, movies, series, and games")
    lines.append(f"- [Listening]({BASE_URL}/listening/): Podcasts and videos")
    lines.append(f"- [Backlog]({BASE_URL}/backlog/): What I plan to read, watch, and listen to")
    lines.append(f"- [RSS Feed]({BASE_URL}/atom.xml): Subscribe via Atom feed")
    lines.append(f"- [Full content for LLMs]({BASE_URL}/llms-full.txt): Complete article text for LLM context windows")
    lines.append("")

    return "\n".join(lines)


def generate_llms_full_txt(articles, series_list):
    lines = []
    lines.append("# Federico Carrone: Complete Content")
    lines.append("")
    lines.append("> Full text of all articles and series episodes. See llms.txt for navigation.")
    lines.append("")

    lines.append("## Articles")
    lines.append("")
    for a in articles:
        lines.append(f"### {a['title']}")
        lines.append("")
        if a["date"]:
            lines.append(f"*Published: {a['date']}*")
            lines.append("")
        if a["description"]:
            lines.append(f"> {a['description']}")
            lines.append("")
        lines.append(f"URL: {a['url']}")
        lines.append("")
        lines.append(a["body"])
        lines.append("")
        lines.append("---")
        lines.append("")

    for s in series_list:
        lines.append(f"## Series: {s['title']}")
        lines.append("")
        if s["description"]:
            lines.append(s["description"])
            lines.append("")
        for ep in s["episodes"]:
            lines.append(f"### {ep['title']}")
            lines.append("")
            if ep["date"]:
                lines.append(f"*Published: {ep['date']}*")
                lines.append("")
            if ep["description"]:
                lines.append(f"> {ep['description']}")
                lines.append("")
            lines.append(f"URL: {ep['url']}")
            lines.append("")
            lines.append(ep["body"])
            lines.append("")
            lines.append("---")
            lines.append("")

    return "\n".join(lines)


def main():
    articles = get_articles()
    series_list = get_series()
    talks = get_talks()

    # collections.json
    collections = build_collections()
    (STATIC / "collections.json").write_text(
        json.dumps(collections, indent=2) + "\n", encoding="utf-8"
    )

    # llms.txt
    llms_txt = generate_llms_txt(articles, series_list, talks)
    (STATIC / "llms.txt").write_text(llms_txt, encoding="utf-8")

    # llms-full.txt
    llms_full = generate_llms_full_txt(articles, series_list)
    (STATIC / "llms-full.txt").write_text(llms_full, encoding="utf-8")

    total_episodes = sum(len(s["episodes"]) for s in series_list)
    print(f"Generated collections.json, llms.txt ({len(articles)} articles, {total_episodes} episodes, {len(talks)} talks), llms-full.txt ({len(llms_full) // 1024}KB)")


if __name__ == "__main__":
    main()
