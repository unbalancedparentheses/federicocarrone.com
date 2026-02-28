#!/usr/bin/env python3
"""Generate collections.json, llms exports, and a full-site RSS feed from site content."""

import json
import os
import re
from datetime import date, datetime, timezone
from html import escape
from email.utils import format_datetime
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
                "body": body,
            })
    talks.sort(key=lambda x: x["date"], reverse=True)
    return talks


def get_page(path: Path, url: str) -> dict:
    meta, body = parse_frontmatter(path.read_text())
    return {
        "title": meta.get("title", ""),
        "description": meta.get("description", ""),
        "url": url,
        "body": body,
    }


def get_curated_collection(name: str, title: str) -> dict:
    data = load_toml(name)
    return {
        "name": name,
        "title": title,
        "description": data.get("description", ""),
        "url": f"{BASE_URL}/{name}/",
        "sections": data.get("sections", []),
    }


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


def format_collection_item(item: dict) -> str:
    parts = [item["title"]]
    if item.get("author"):
        parts.append(f"by {item['author']}")
    if item.get("date"):
        parts.append(item["date"])
    elif item.get("year"):
        parts.append(item["year"])
    if item.get("rating"):
        parts.append(f"rating {item['rating']}")
    return " | ".join(parts)


def format_rss_date(value: str) -> str:
    if not value:
        return ""
    for parser in (
        lambda v: datetime.fromisoformat(v),
        lambda v: datetime.strptime(v, "%b %Y"),
    ):
        try:
            dt = parser(value).replace(tzinfo=timezone.utc)
            return format_datetime(dt)
        except ValueError:
            continue
    return ""


def make_rss_item(title: str, link: str, description: str, guid: str = "", pub_date: str = "") -> str:
    parts = ["<item>"]
    parts.append(f"<title>{escape(title)}</title>")
    parts.append(f"<link>{escape(link)}</link>")
    parts.append(f"<guid>{escape(guid or link)}</guid>")
    rss_date = format_rss_date(pub_date)
    if rss_date:
        parts.append(f"<pubDate>{escape(rss_date)}</pubDate>")
    if description:
        parts.append(f"<description>{escape(description)}</description>")
    parts.append("</item>")
    return "\n".join(parts)


def generate_rss_xml(articles, series_list, talks, about, collections):
    items = []

    for article in articles:
        items.append({
            "sort_date": article.get("date", ""),
            "xml": make_rss_item(
                article["title"],
                article["url"],
                article.get("description", ""),
                pub_date=article.get("date", ""),
            ),
        })

    for series in series_list:
        if series.get("description"):
            items.append({
                "sort_date": series["episodes"][0]["date"] if series["episodes"] else "",
                "xml": make_rss_item(
                    series["title"],
                    series["url"],
                    series["description"],
                    guid=series["url"],
                ),
            })
        for episode in series["episodes"]:
            items.append({
                "sort_date": episode.get("date", ""),
                "xml": make_rss_item(
                    episode["title"],
                    episode["url"],
                    episode.get("description", ""),
                    pub_date=episode.get("date", ""),
                ),
            })

    for talk in talks:
        items.append({
            "sort_date": talk.get("date", ""),
            "xml": make_rss_item(
                talk["title"],
                talk["url"],
                talk.get("description", ""),
                pub_date=talk.get("date", ""),
            ),
        })

    items.append({
        "sort_date": "",
        "xml": make_rss_item(
            about["title"],
            about["url"],
            about.get("description", ""),
            guid=about["url"],
        ),
    })

    for collection in collections:
        items.append({
            "sort_date": "",
            "xml": make_rss_item(
                collection["title"],
                collection["url"],
                collection.get("description", ""),
                guid=collection["url"],
            ),
        })
        for section in collection["sections"]:
            base_link = collection["url"]
            for idx, item in enumerate(section.get("items", []), start=1):
                internal_guid = f"{base_link}#item-{idx}-{re.sub(r'[^a-z0-9]+', '-', item['title'].lower()).strip('-')}"
                description = item.get("description", "")
                if item.get("url"):
                    description = f"{description} External URL: {item['url']}".strip()
                items.append({
                    "sort_date": item.get("date", ""),
                    "xml": make_rss_item(
                        f"{collection['title']}: {section['title']} - {item['title']}",
                        base_link,
                        description,
                        guid=internal_guid,
                        pub_date=item.get("date", ""),
                    ),
                })

    items.sort(key=lambda x: x["sort_date"], reverse=True)

    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<rss version="2.0">',
        '<channel>',
        '<title>Federico Carrone</title>',
        f'<link>{escape(BASE_URL)}/</link>',
        '<description>Complete site feed for articles, series, talks, and curated lists.</description>',
        '<language>en-us</language>',
        f'<lastBuildDate>{escape(format_datetime(datetime.now(timezone.utc)))}</lastBuildDate>',
    ]
    lines.extend(item["xml"] for item in items)
    lines.extend(['</channel>', '</rss>'])
    return "\n".join(lines) + "\n"


def generate_llms_txt(articles, series_list, talks, about, collections):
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
    about_desc = about["description"] or "Background, philosophy, and approach to building technology companies"
    lines.append(f"- [{about['title']}]({about['url']}): {about_desc}")
    lines.append("")

    for collection in collections:
        lines.append(f"## {collection['title']}")
        lines.append("")
        if collection["description"]:
            lines.append(collection["description"])
            lines.append("")
        for section in collection["sections"]:
            lines.append(f"### {section['title']}")
            lines.append("")
            for item in section.get("items", []):
                meta = format_collection_item(item)
                desc = f": {item['description']}" if item.get("description") else ""
                if item.get("url"):
                    lines.append(f"- [{meta}]({item['url']}){desc}")
                else:
                    lines.append(f"- {meta}{desc}")
            lines.append("")

    lines.append("## Navigation")
    lines.append("")
    lines.append(f"- [All Articles]({BASE_URL}/articles/): Complete list of articles")
    lines.append(f"- [All Series]({BASE_URL}/series/): Complete list of article series")
    lines.append(f"- [Topics]({BASE_URL}/keywords/): Browse articles by keyword")
    lines.append(f"- [RSS Feed]({BASE_URL}/atom.xml): Subscribe via Atom feed")
    lines.append(f"- [Full content for LLMs]({BASE_URL}/llms-full.txt): Complete text export for articles, series, talks, about, and curated lists")
    lines.append("")

    return "\n".join(lines)


def generate_llms_full_txt(articles, series_list, talks, about, collections):
    lines = []
    lines.append("# Federico Carrone: Complete Content")
    lines.append("")
    lines.append("> Full text export for articles, series episodes, talks, about, and curated recommendations. See llms.txt for navigation.")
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

    lines.append("## Talks")
    lines.append("")
    for t in talks:
        lines.append(f"### {t['title']}")
        lines.append("")
        if t["date"]:
            lines.append(f"*Published: {t['date']}*")
            lines.append("")
        if t["description"]:
            lines.append(f"> {t['description']}")
            lines.append("")
        lines.append(f"URL: {t['url']}")
        lines.append("")
        if t["body"]:
            lines.append(t["body"])
            lines.append("")
        lines.append("---")
        lines.append("")

    lines.append("## About")
    lines.append("")
    lines.append(f"### {about['title']}")
    lines.append("")
    if about["description"]:
        lines.append(f"> {about['description']}")
        lines.append("")
    lines.append(f"URL: {about['url']}")
    lines.append("")
    if about["body"]:
        lines.append(about["body"])
        lines.append("")
    lines.append("---")
    lines.append("")

    for collection in collections:
        lines.append(f"## {collection['title']}")
        lines.append("")
        if collection["description"]:
            lines.append(collection["description"])
            lines.append("")
        lines.append(f"URL: {collection['url']}")
        lines.append("")
        for section in collection["sections"]:
            lines.append(f"### {section['title']}")
            lines.append("")
            for item in section.get("items", []):
                lines.append(f"- {format_collection_item(item)}")
                if item.get("url"):
                    lines.append(f"  URL: {item['url']}")
                if item.get("description"):
                    lines.append(f"  {item['description']}")
                lines.append("")
        lines.append("---")
        lines.append("")

    return "\n".join(lines)


def main():
    articles = get_articles()
    series_list = get_series()
    talks = get_talks()
    about = get_page(CONTENT / "about" / "_index.md", f"{BASE_URL}/about/")
    curated_collections = [
        get_curated_collection("reading", "Reading"),
        get_curated_collection("screens", "Screens"),
        get_curated_collection("listening", "Listening"),
        get_curated_collection("backlog", "Backlog"),
    ]

    # collections.json
    collections_index = build_collections()
    (STATIC / "collections.json").write_text(
        json.dumps(collections_index, indent=2) + "\n", encoding="utf-8"
    )

    # llms.txt
    llms_txt = generate_llms_txt(articles, series_list, talks, about, curated_collections)
    (STATIC / "llms.txt").write_text(llms_txt, encoding="utf-8")

    # llms-full.txt
    llms_full = generate_llms_full_txt(articles, series_list, talks, about, curated_collections)
    (STATIC / "llms-full.txt").write_text(llms_full, encoding="utf-8")

    # rss.xml
    rss_xml = generate_rss_xml(articles, series_list, talks, about, curated_collections)
    (STATIC / "rss.xml").write_text(rss_xml, encoding="utf-8")

    total_episodes = sum(len(s["episodes"]) for s in series_list)
    print(
        f"Generated collections.json, llms.txt ({len(articles)} articles, {total_episodes} episodes, {len(talks)} talks), "
        f"llms-full.txt ({len(llms_full) // 1024}KB), rss.xml"
    )


if __name__ == "__main__":
    main()
