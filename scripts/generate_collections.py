#!/usr/bin/env python3
"""Generate collections.json, llms exports, and a full-site RSS feed from site content."""

import argparse
import json
import re
import sys
from datetime import date, datetime, timezone
from email.utils import format_datetime
from html import escape
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:
    import tomli as tomllib

from site_urls import slug_for_dir

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
DATA = ROOT / "data"
STATIC = ROOT / "static"
WELL_KNOWN = STATIC / ".well-known"
BASE_URL = "https://federicocarrone.com"
CURATED_COLLECTION_SPECS = [
    {"name": "anime", "title": "Anime & Animation", "page": "anime"},
    {"name": "anime-backlog", "title": "Anime & Animation Backlog", "page": "anime", "anchor": "backlog"},
    {"name": "movies", "title": "Movies", "page": "movies"},
    {"name": "movies-backlog", "title": "Movies Backlog", "page": "movies", "anchor": "backlog"},
    {"name": "tv-series", "title": "Series", "page": "tv-series"},
    {"name": "tv-series-backlog", "title": "Series Backlog", "page": "tv-series", "anchor": "backlog"},
    {"name": "games", "title": "Games", "page": "games"},
    {"name": "games-backlog", "title": "Games Backlog", "page": "games", "anchor": "backlog"},
    {"name": "music", "title": "Music", "page": "music"},
    {"name": "music-backlog", "title": "Music Backlog", "page": "music", "anchor": "backlog"},
    {"name": "listening", "title": "YouTube & Podcasts", "page": "listening"},
    {"name": "reading", "title": "Reading", "page": "reading"},
    {"name": "book-backlog", "title": "Book Backlog", "page": "reading", "anchor": "want-to-read"},
    {"name": "sources", "title": "Sources", "page": "sources"},
]
LLM_EXPORT_DESCRIPTIONS = [
    ("llms-full.txt", "Full content for LLMs", "Complete text export for articles, series, talks, about, keywords, and curated lists"),
    ("llms-keywords.txt", "Keyword index for LLMs", "Taxonomy map of keywords to pages"),
    ("llms-sources.txt", "Sources index for LLMs", "Sources page and followed references"),
    ("llms-articles.txt", "Article corpus for LLMs", "Articles only"),
    ("llms-series.txt", "Series corpus for LLMs", "Series episodes only"),
    ("llms-curated.txt", "Curated lists for LLMs", "Anime, movies, series, games, listening, reading, and sources"),
]


def load_toml(name: str) -> dict:
    path = DATA / f"{name}.toml"
    return tomllib.loads(path.read_text(encoding="utf-8"))


def slugify(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def collection_page_url(spec: dict) -> str:
    return f"{BASE_URL}/library/{spec['page']}/"


def collection_public_url(spec: dict) -> str:
    url = collection_page_url(spec)
    if spec["name"] == "music-backlog" and not load_toml("music-backlog").get("sections"):
        return url
    if spec.get("anchor"):
        return f"{url}#{spec['anchor']}"
    return url


def collection_item_url(collection: dict, section_title: str, item_title: str) -> str:
    anchor = f"item-{slugify(section_title)}-{slugify(item_title)}"
    return f"{collection['page_url']}#{anchor}"


def write_text(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def normalize_value(value):
    if isinstance(value, (date, datetime)):
        return value.isoformat()
    if isinstance(value, dict):
        return {k: normalize_value(v) for k, v in value.items()}
    if isinstance(value, list):
        return [normalize_value(v) for v in value]
    return value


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
    try:
        meta = normalize_value(tomllib.loads(fm_text))
    except Exception:
        meta = {}
    return meta, body


def get_articles():
    articles = []
    articles_dir = CONTENT / "articles"
    for d in sorted(articles_dir.iterdir()):
        index = d / "index.md"
        if not index.exists():
            continue
        meta, body = parse_frontmatter(index.read_text())
        if meta.get("draft"):
            continue
        if meta.get("extra", {}).get("unlisted"):
            continue
        if meta.get("title"):
            slug = slug_for_dir(d.name, meta)
            articles.append({
                "title": meta["title"],
                "date": meta.get("date", ""),
                "description": meta.get("description", ""),
                "rss_guid": meta.get("extra", {}).get("rss_guid", ""),
                "url": f"{BASE_URL}/articles/{slug}/",
                "body": body,
                "keywords": meta.get("taxonomies", {}).get("keywords", []),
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
            if ep_meta.get("draft"):
                continue
            if ep_meta.get("extra", {}).get("unlisted"):
                continue
            if ep_meta.get("title"):
                ep_slug = slug_for_dir(ep_dir.name, ep_meta)
                episodes.append({
                    "title": ep_meta["title"],
                    "date": ep_meta.get("date", ""),
                    "description": ep_meta.get("description", ""),
                    "rss_guid": ep_meta.get("extra", {}).get("rss_guid", ""),
                    "url": f"{BASE_URL}/series/{d.name}/{ep_slug}/",
                    "body": ep_body,
                    "keywords": ep_meta.get("taxonomies", {}).get("keywords", []),
                })
        # A series whose episodes are all still drafts is not published yet.
        if not episodes:
            continue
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
        if meta.get("draft"):
            continue
        if meta.get("title"):
            slug = slug_for_dir(d.name, meta)
            talks.append({
                "title": meta["title"],
                "date": meta.get("date", ""),
                "description": meta.get("description", ""),
                "rss_guid": meta.get("extra", {}).get("rss_guid", ""),
                "url": f"{BASE_URL}/talks/{slug}/",
                "body": body,
            })
    talks.sort(key=lambda x: x["date"], reverse=True)
    return talks


def get_flat_section(dirname: str) -> list:
    """Pages of a weight-ordered section (explore, data).

    Unlike articles and talks these are not dated and not one-directory-per-page,
    and `extra.demos` carries the anchors that make individual simulations
    addressable, so they are read here rather than inferred from the body.
    """
    section_dir = CONTENT / dirname
    if not section_dir.is_dir():
        return []
    pages = []
    for f in sorted(section_dir.glob("*.md")):
        if f.name.startswith("_") or f.name.endswith(".es.md"):
            continue
        meta, body = parse_frontmatter(f.read_text())
        if meta.get("draft") or not meta.get("title"):
            continue
        extra = meta.get("extra") or {}
        demos = []
        for entry in extra.get("demos") or []:
            anchor, _, label = str(entry).partition("|")
            if anchor and label:
                demos.append({"anchor": anchor, "title": label})
        pages.append({
            "title": meta["title"],
            "description": meta.get("description", ""),
            "url": f"{BASE_URL}/{dirname}/{f.stem}/",
            "weight": meta.get("weight", 0),
            "demos": demos,
            "body": body,
        })
    pages.sort(key=lambda x: x["weight"])
    return pages


def get_page(path: Path, url: str) -> dict:
    meta, body = parse_frontmatter(path.read_text())
    return {
        "title": meta.get("title", ""),
        "description": meta.get("description", ""),
        "url": url,
        "body": body,
    }


def get_curated_collection(spec: dict) -> dict:
    data = load_toml(spec["name"])
    return {
        "name": spec["name"],
        "title": spec["title"],
        "description": data.get("description", ""),
        "url": collection_public_url(spec),
        "page_url": collection_page_url(spec),
        "sections": data.get("sections", []),
    }


def parse_content_date(value: str):
    if not value:
        return None
    for parser in (
        lambda v: datetime.fromisoformat(v),
        lambda v: datetime.strptime(v, "%b %Y"),
    ):
        try:
            return parser(value)
        except ValueError:
            continue
    return None


def compute_updated_date(articles, series_list, talks, collections) -> str:
    candidates = []

    for article in articles:
        if dt := parse_content_date(article.get("date", "")):
            candidates.append(dt.date())

    for series in series_list:
        for episode in series["episodes"]:
            if dt := parse_content_date(episode.get("date", "")):
                candidates.append(dt.date())

    for talk in talks:
        if dt := parse_content_date(talk.get("date", "")):
            candidates.append(dt.date())

    for collection in collections:
        for section in collection.get("sections", []):
            for item in section.get("items", []):
                if dt := parse_content_date(item.get("date", "")):
                    candidates.append(dt.date())

    return max(candidates).isoformat() if candidates else "1970-01-01"


def build_collections(updated_date: str):
    collections = []
    for spec in CURATED_COLLECTION_SPECS:
        data = load_toml(spec["name"])
        collections.append({
            "title": spec["title"],
            "url": collection_public_url(spec),
            "description": data.get("description", ""),
        })
    return {
        "site": BASE_URL,
        "title": "Federico Carrone Collections",
        "updated": updated_date,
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


def append_metadata(lines, title: str, scope: str, updated_date: str):
    lines.append(title)
    lines.append("")
    lines.append(f"site: {BASE_URL}")
    lines.append(f"updated: {updated_date}")
    lines.append(f"scope: {scope}")
    lines.append("")


def append_text_block(lines, text: str):
    if text:
        lines.append(text)
        lines.append("")


def append_named_link(lines, label: str, url: str, description: str = ""):
    suffix = f": {description}" if description else ""
    lines.append(f"- [{label}]({url}){suffix}")


def append_content_entry(lines, entry: dict, include_body: bool = False):
    lines.append(f"### {entry['title']}")
    lines.append("")
    if entry.get("date"):
        lines.append(f"*Published: {entry['date']}*")
        lines.append("")
    if entry.get("description"):
        lines.append(f"> {entry['description']}")
        lines.append("")
    lines.append(f"URL: {entry['url']}")
    lines.append("")
    if include_body and entry.get("body"):
        lines.append(entry["body"])
        lines.append("")
    lines.append("---")
    lines.append("")


def append_collection_index(lines, collection: dict):
    lines.append(f"## {collection['title']}")
    lines.append("")
    append_text_block(lines, collection.get("description", ""))
    for section in collection["sections"]:
        lines.append(f"### {section['title']}")
        lines.append("")
        for item in section.get("items", []):
            meta = format_collection_item(item)
            desc = item.get("description", "")
            if item.get("url"):
                append_named_link(lines, meta, item["url"], desc)
            else:
                suffix = f": {desc}" if desc else ""
                lines.append(f"- {meta}{suffix}")
        lines.append("")


def append_collection_corpus(lines, collection: dict):
    lines.append(f"## {collection['title']}")
    lines.append("")
    append_text_block(lines, collection.get("description", ""))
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


def build_navigation_lines():
    lines = []
    lines.append("## Navigation")
    lines.append("")
    append_named_link(lines, "All Articles", f"{BASE_URL}/articles/", "Complete list of articles")
    append_named_link(lines, "All Series", f"{BASE_URL}/series/", "Complete list of article series")
    append_named_link(lines, "Topics", f"{BASE_URL}/keywords/", "Browse articles by keyword")
    if (CONTENT / "explore").is_dir():
        append_named_link(lines, "Explore", f"{BASE_URL}/explore/", "Interactive simulations from the essays")
    if (CONTENT / "data").is_dir():
        append_named_link(lines, "Data", f"{BASE_URL}/explore/#data", "Open datasets with coverage, provenance, and citable snapshots")
    append_named_link(lines, "RSS Feed", f"{BASE_URL}/rss.xml", "Full-site RSS export")
    append_named_link(lines, "Atom Feed", f"{BASE_URL}/atom.xml", "Zola-generated article/section feed")
    for filename, label, description in LLM_EXPORT_DESCRIPTIONS:
        append_named_link(lines, label, f"{BASE_URL}/{filename}", description)
    lines.append("")
    return lines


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
    parts.append("<author>mail@fcarrone.com (Federico Carrone)</author>")
    rss_date = format_rss_date(pub_date)
    if rss_date:
        parts.append(f"<pubDate>{escape(rss_date)}</pubDate>")
    if description:
        parts.append(f"<description>{escape(description)}</description>")
    parts.append("</item>")
    return "\n".join(parts)


def generate_rss_xml(articles, series_list, talks, updated_date: str):
    # The feed is the writing. Library recommendations live in collections.json and llms.txt.
    items = []

    for article in articles:
        items.append({
            "sort_date": article.get("date", ""),
            "xml": make_rss_item(
                article["title"],
                article["url"],
                article.get("description", ""),
                guid=article.get("rss_guid", ""),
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
                    guid=episode.get("rss_guid", ""),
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
                guid=talk.get("rss_guid", ""),
                pub_date=talk.get("date", ""),
            ),
        })

    items.sort(key=lambda x: x["sort_date"], reverse=True)

    build_dt = datetime.combine(parse_content_date(updated_date).date(), datetime.min.time(), tzinfo=timezone.utc)

    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<rss xmlns:atom="http://www.w3.org/2005/Atom" xmlns:content="http://purl.org/rss/1.0/modules/content/" version="2.0">',
        '<channel>',
        '<title>Federico Carrone</title>',
        f'<link>{escape(BASE_URL)}/</link>',
        '<description>Articles, series, and talks by Federico Carrone.</description>',
        '<language>en-us</language>',
        f'<atom:link href="{escape(BASE_URL)}/rss.xml" rel="self" type="application/rss+xml"/>',
        f'<lastBuildDate>{escape(format_datetime(build_dt))}</lastBuildDate>',
    ]
    lines.extend(item["xml"] for item in items)
    lines.extend(['</channel>', '</rss>'])
    return "\n".join(lines) + "\n"


def generate_llms_txt(articles, series_list, talks, about, collections):
    lines = []
    lines.append("## Articles")
    lines.append("")
    for a in articles:
        append_named_link(lines, a["title"], a["url"], a.get("description", ""))
    lines.append("")

    lines.append("## Series")
    lines.append("")
    for s in series_list:
        lines.append(f"### {s['title']}")
        lines.append("")
        append_text_block(lines, s.get("description", ""))
        for ep in s["episodes"]:
            append_named_link(lines, ep["title"], ep["url"], ep.get("description", ""))
        lines.append("")

    lines.append("## Talks")
    lines.append("")
    for t in talks:
        append_named_link(lines, t["title"], t["url"], t.get("description", ""))
    lines.append("")

    explore_pages = get_flat_section("explore")
    if explore_pages:
        lines.append("## Explore")
        lines.append("")
        append_text_block(lines, "Interactive simulations from the essays, each addressable on its own anchor.")
        for page in explore_pages:
            lines.append(f"### {page['title']}")
            lines.append("")
            append_text_block(lines, page.get("description", ""))
            for demo in page["demos"]:
                append_named_link(lines, demo["title"], f"{page['url']}#{demo['anchor']}")
            lines.append("")

    data_pages = get_flat_section("data")
    if data_pages:
        lines.append("## Data")
        lines.append("")
        for page in data_pages:
            append_named_link(lines, page["title"], page["url"], page.get("description", ""))
        lines.append("")

    lines.append("## About")
    lines.append("")
    about_desc = about["description"] or "Background, philosophy, and approach to building technology companies"
    append_named_link(lines, about["title"], about["url"], about_desc)
    lines.append("")

    # The library lists ran to ~110 KB, most of llms.txt. Link them here and
    # keep the full lists in llms-curated.txt so the index stays small.
    lines.append("## Library")
    lines.append("")
    append_text_block(
        lines,
        f"Curated recommendations and backlogs. Every item with its note is in {BASE_URL}/llms-curated.txt.",
    )
    for collection in collections:
        append_named_link(lines, collection["title"], collection["url"], collection.get("description", ""))
    lines.append("")

    return "\n".join(lines)


def generate_keywords_index(articles, series_list):
    keywords = {}
    for article in articles:
        for keyword in article.get("keywords", []):
            keywords.setdefault(keyword, []).append({
                "title": article["title"],
                "url": article["url"],
                "kind": "Article",
            })
    for series in series_list:
        for episode in series["episodes"]:
            for keyword in episode.get("keywords", []):
                keywords.setdefault(keyword, []).append({
                    "title": episode["title"],
                    "url": episode["url"],
                    "kind": f"Series ({series['title']})",
                })
    return dict(sorted(keywords.items(), key=lambda item: item[0].lower()))


def generate_llms_index_txt(articles, series_list, talks, about, collections, keywords, updated_date: str):
    lines = []
    append_metadata(
        lines,
        "# Federico Carrone",
        "index of articles, series, talks, about, keywords, and curated collections",
        updated_date,
    )
    append_text_block(
        lines,
        "> Personal website of Federico Carrone, who builds and writes at the intersection of technology and culture. Ethereum infrastructure, cryptography, and programming languages through LambdaClass; 421, a magazine about culture and technology; companies in distributed systems, AI, gaming, wine, and culture through Ergodic Group.",
    )
    append_text_block(
        lines,
        "Federico Carrone writes about distributed systems, cryptography, formal verification, programming language design, institutional design, and what compounds over time. He writes mostly for himself: fast, messy drafts with bad grammar that an LLM, mostly Claude, organizes and improves. The ideas, positions, and mistakes are his own.",
    )
    append_text_block(
        lines,
        "Every article, series episode and talk is also published as Markdown: add index.md to its URL, as in https://federicocarrone.com/articles/commitllm/index.md.",
    )
    lines.append(generate_llms_txt(articles, series_list, talks, about, collections))
    lines.append("")
    lines.append("## Keywords")
    lines.append("")
    append_named_link(
        lines,
        "Keywords index",
        f"{BASE_URL}/keywords/",
        f"{len(keywords)} tags connecting related articles and series episodes",
    )
    lines.append("")
    lines.extend(build_navigation_lines())
    return "\n".join(lines)


def generate_llms_full_txt(articles, series_list, talks, about, collections, updated_date: str):
    lines = []
    append_metadata(
        lines,
        "# Federico Carrone: Complete Content",
        "full text export for articles, series episodes, talks, about, keywords, and curated recommendations",
        updated_date,
    )
    append_text_block(
        lines,
        "> Full text export for articles, series episodes, talks, about, keywords, and curated recommendations. See llms.txt for navigation.",
    )

    lines.append("## Articles")
    lines.append("")
    for a in articles:
        append_content_entry(lines, a, include_body=True)

    for s in series_list:
        lines.append(f"## Series: {s['title']}")
        lines.append("")
        append_text_block(lines, s.get("description", ""))
        for ep in s["episodes"]:
            append_content_entry(lines, ep, include_body=True)

    lines.append("## Talks")
    lines.append("")
    for t in talks:
        append_content_entry(lines, t, include_body=True)

    lines.append("## About")
    lines.append("")
    append_content_entry(lines, about, include_body=True)

    keywords = generate_keywords_index(articles, series_list)
    lines.append("## Keywords")
    lines.append("")
    for keyword, entries in keywords.items():
        lines.append(f"### {keyword}")
        lines.append("")
        for entry in entries:
            lines.append(f"- [{entry['title']}]({entry['url']}): {entry['kind']}")
        lines.append("")
    lines.append("---")
    lines.append("")

    for collection in collections:
        append_collection_corpus(lines, collection)

    return "\n".join(lines)


def generate_llms_keywords_txt(keywords, updated_date: str):
    lines = []
    append_metadata(lines, "# Federico Carrone: Keywords", "keyword taxonomy mapping tags to pages", updated_date)
    for keyword, entries in keywords.items():
        lines.append(f"## {keyword}")
        lines.append("")
        for entry in entries:
            lines.append(f"- [{entry['title']}]({entry['url']}): {entry['kind']}")
        lines.append("")
    return "\n".join(lines)


def generate_llms_sources_txt(sources, sources_page, updated_date: str):
    lines = []
    append_metadata(lines, "# Federico Carrone: Sources", "sources page and followed references", updated_date)
    append_named_link(lines, sources_page["title"], sources_page["url"], sources_page.get("description", ""))
    lines.append("")
    append_collection_index(lines, sources)
    return "\n".join(lines)


def generate_llms_articles_txt(articles, updated_date: str):
    lines = []
    append_metadata(lines, "# Federico Carrone: Articles", "articles only", updated_date)
    lines.append("## Articles")
    lines.append("")
    for article in articles:
        append_content_entry(lines, article, include_body=True)
    return "\n".join(lines)


def generate_llms_series_txt(series_list, updated_date: str):
    lines = []
    append_metadata(lines, "# Federico Carrone: Series", "series overviews and episode text", updated_date)
    for series in series_list:
        lines.append(f"## {series['title']}")
        lines.append("")
        append_text_block(lines, series.get("description", ""))
        lines.append(f"URL: {series['url']}")
        lines.append("")
        for episode in series["episodes"]:
            append_content_entry(lines, episode, include_body=True)
    return "\n".join(lines)


def generate_llms_curated_txt(collections, updated_date: str):
    lines = []
    append_metadata(lines, "# Federico Carrone: Curated Lists", "anime, movies, series, games, listening, reading, and sources", updated_date)
    for collection in collections:
        append_collection_corpus(lines, collection)
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Fail if generated outputs are out of date")
    args = parser.parse_args()

    articles = get_articles()
    series_list = get_series()
    talks = get_talks()
    about = get_page(CONTENT / "about" / "_index.md", f"{BASE_URL}/about/")
    sources_page = get_page(CONTENT / "library" / "sources" / "_index.md", f"{BASE_URL}/library/sources/")
    curated_collections = [get_curated_collection(spec) for spec in CURATED_COLLECTION_SPECS]
    keywords = generate_keywords_index(articles, series_list)
    updated_date = compute_updated_date(articles, series_list, talks, curated_collections)

    llms_txt = generate_llms_index_txt(articles, series_list, talks, about, curated_collections, keywords, updated_date)
    llms_full = generate_llms_full_txt(articles, series_list, talks, about, curated_collections, updated_date)
    rss_xml = generate_rss_xml(articles, series_list, talks, updated_date)
    outputs = {
        STATIC / "collections.json": json.dumps(build_collections(updated_date), indent=2) + "\n",
        STATIC / "llms.txt": llms_txt,
        WELL_KNOWN / "llms.txt": llms_txt,
        STATIC / "llms-full.txt": llms_full,
        WELL_KNOWN / "llms-full.txt": llms_full,
        STATIC / "llms-keywords.txt": generate_llms_keywords_txt(keywords, updated_date),
        STATIC / "llms-sources.txt": generate_llms_sources_txt(curated_collections[-1], sources_page, updated_date),
        STATIC / "llms-articles.txt": generate_llms_articles_txt(articles, updated_date),
        STATIC / "llms-series.txt": generate_llms_series_txt(series_list, updated_date),
        STATIC / "llms-curated.txt": generate_llms_curated_txt(curated_collections, updated_date),
        STATIC / "rss.xml": rss_xml,
    }

    if args.check:
        stale = []
        for path, expected in outputs.items():
            if not path.exists():
                stale.append(f"missing {path.relative_to(ROOT)}")
                continue
            current = path.read_text(encoding="utf-8")
            if current != expected:
                stale.append(f"out of date {path.relative_to(ROOT)}")
        if stale:
            print("Generated outputs are stale:", file=sys.stderr)
            for item in stale:
                print(f"  - {item}", file=sys.stderr)
            print("Run: make generate-collections", file=sys.stderr)
            return 1
        print("Generated outputs are up to date.")
        return 0

    for path, text in outputs.items():
        write_text(path, text)

    total_episodes = sum(len(s["episodes"]) for s in series_list)
    print(
        f"Generated collections.json, llms.txt ({len(articles)} articles, {total_episodes} episodes, {len(talks)} talks), "
        f"llms-full.txt ({len(llms_full) // 1024}KB), rss.xml"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
