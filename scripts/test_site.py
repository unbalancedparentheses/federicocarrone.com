#!/usr/bin/env python3
"""Validate site content integrity: frontmatter, images, data files, and generated outputs."""

import os
import re
import sys
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:
    import tomli as tomllib

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
STATIC = ROOT / "static"
DATA = ROOT / "data"

errors = []
warnings = []


def error(msg):
    errors.append(msg)


def warn(msg):
    warnings.append(msg)


def check_frontmatter(path):
    """Parse frontmatter and return metadata dict, or None on failure."""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("+++"):
        error(f"{path.relative_to(ROOT)}: missing +++ frontmatter delimiter")
        return None
    try:
        end = text.index("+++", 3)
    except ValueError:
        error(f"{path.relative_to(ROOT)}: missing closing +++ delimiter")
        return None
    fm_text = text[3:end].strip()
    try:
        meta = tomllib.loads(fm_text)
    except Exception as e:
        error(f"{path.relative_to(ROOT)}: invalid TOML frontmatter: {e}")
        return None
    return meta


def check_articles():
    """Validate all articles have required fields and images exist."""
    articles_dir = CONTENT / "articles"
    if not articles_dir.exists():
        error("content/articles/ directory not found")
        return

    for d in sorted(articles_dir.iterdir()):
        if not d.is_dir():
            continue
        index = d / "index.md"
        if not index.exists():
            error(f"{d.relative_to(ROOT)}: missing index.md")
            continue

        meta = check_frontmatter(index)
        if meta is None:
            continue

        if not meta.get("title"):
            error(f"{index.relative_to(ROOT)}: missing title")
        if not meta.get("date"):
            error(f"{index.relative_to(ROOT)}: missing date")

        extra = meta.get("extra", {})
        header_image = extra.get("header_image")
        if not header_image:
            error(f"{index.relative_to(ROOT)}: missing [extra] header_image")
        else:
            img_path = STATIC / header_image.lstrip("/")
            if not img_path.exists():
                error(f"{index.relative_to(ROOT)}: header_image not found: {header_image}")


def check_series():
    """Validate all series and episodes."""
    series_dir = CONTENT / "series"
    if not series_dir.exists():
        error("content/series/ directory not found")
        return

    for d in sorted(series_dir.iterdir()):
        if d.name.startswith("_") or not d.is_dir():
            continue
        index = d / "_index.md"
        if not index.exists():
            error(f"{d.relative_to(ROOT)}: missing _index.md")
            continue

        meta = check_frontmatter(index)
        if meta is None:
            continue
        if not meta.get("title"):
            error(f"{index.relative_to(ROOT)}: missing title")

        # Check episodes
        for ep_dir in sorted(d.iterdir()):
            if not ep_dir.is_dir() or ep_dir.name.startswith("_"):
                continue
            ep_index = ep_dir / "index.md"
            if not ep_index.exists():
                continue

            ep_meta = check_frontmatter(ep_index)
            if ep_meta is None:
                continue
            if not ep_meta.get("title"):
                error(f"{ep_index.relative_to(ROOT)}: missing title")

            ep_extra = ep_meta.get("extra", {})
            header_image = ep_extra.get("header_image")
            if not header_image:
                error(f"{ep_index.relative_to(ROOT)}: missing [extra] header_image")
            else:
                img_path = STATIC / header_image.lstrip("/")
                if not img_path.exists():
                    error(f"{ep_index.relative_to(ROOT)}: header_image not found: {header_image}")


def check_talks():
    """Validate all talks have required fields."""
    talks_dir = CONTENT / "talks"
    if not talks_dir.exists():
        return

    for d in sorted(talks_dir.iterdir()):
        if d.name.startswith("_") or not d.is_dir():
            continue
        index = d / "index.md"
        if not index.exists():
            continue

        meta = check_frontmatter(index)
        if meta is None:
            continue
        if not meta.get("title"):
            error(f"{index.relative_to(ROOT)}: missing title")


def check_toml_data():
    """Validate all TOML data files parse correctly and have no HTML entities."""
    html_entity_re = re.compile(r"&(?:amp|lt|gt|quot|#x[0-9a-fA-F]+|#\d+);")

    for toml_file in sorted(DATA.glob("*.toml")):
        text = toml_file.read_text(encoding="utf-8")
        try:
            tomllib.loads(text)
        except Exception as e:
            error(f"{toml_file.relative_to(ROOT)}: invalid TOML: {e}")
            continue

        # Check for HTML entities that should be plain text
        for i, line in enumerate(text.split("\n"), 1):
            if html_entity_re.search(line):
                warn(f"{toml_file.relative_to(ROOT)}:{i}: HTML entity found (should be plain text): {line.strip()[:80]}")


def check_data_images():
    """Validate that images referenced in data TOML files exist."""
    for toml_file in sorted(DATA.glob("*.toml")):
        text = toml_file.read_text(encoding="utf-8")
        try:
            data = tomllib.loads(text)
        except Exception:
            continue  # Already reported in check_toml_data

        for section in data.get("sections", []):
            for item in section.get("items", []):
                image = item.get("image")
                if image and image.startswith("/images/"):
                    img_path = STATIC / image.lstrip("/")
                    if not img_path.exists():
                        error(f"{toml_file.relative_to(ROOT)}: image not found: {image} (item: {item.get('title', '?')})")


def check_generate_collections():
    """Validate that generate_collections.py produces consistent output."""
    llms_txt = STATIC / "llms.txt"
    llms_full = STATIC / "llms-full.txt"
    well_known_llms_txt = STATIC / ".well-known" / "llms.txt"
    well_known_llms_full = STATIC / ".well-known" / "llms-full.txt"
    llms_keywords = STATIC / "llms-keywords.txt"
    llms_sources = STATIC / "llms-sources.txt"
    llms_articles = STATIC / "llms-articles.txt"
    llms_series = STATIC / "llms-series.txt"
    llms_curated = STATIC / "llms-curated.txt"
    collections_json = STATIC / "collections.json"
    rss_xml = STATIC / "rss.xml"

    for f in [
        llms_txt,
        llms_full,
        well_known_llms_txt,
        well_known_llms_full,
        llms_keywords,
        llms_sources,
        llms_articles,
        llms_series,
        llms_curated,
        collections_json,
        rss_xml,
    ]:
        if not f.exists():
            error(f"static/{f.name}: missing (run: python3 scripts/generate_collections.py)")
            continue
        if f.stat().st_size == 0:
            error(f"static/{f.name}: file is empty")

    # Validate llms.txt structure
    if llms_txt.exists():
        text = llms_txt.read_text(encoding="utf-8")
        if not text.startswith("# Federico Carrone"):
            error("static/llms.txt: missing expected header")
        if "## Articles" not in text:
            error("static/llms.txt: missing ## Articles section")
        if "## Series" not in text:
            error("static/llms.txt: missing ## Series section")
        for section in ["## Talks", "## About", "## Reading", "## Anime & Animation", "## Movies", "## Games", "## Music", "## YouTube & Podcasts", "## Sources", "## Keywords"]:
            if section not in text:
                error(f"static/llms.txt: missing {section} section")

        # Check that all article links resolve
        for match in re.finditer(r"\[([^\]]+)\]\(https://federicocarrone\.com/articles/([^)]+)/\)", text):
            title, slug = match.groups()
            # Verify slug exists in content
            found = False
            for d in (CONTENT / "articles").iterdir():
                if d.is_dir() and d.name.endswith(slug):
                    found = True
                    break
            if not found:
                error(f"static/llms.txt: article link references missing slug: {slug}")

    if llms_txt.exists() and well_known_llms_txt.exists():
        if llms_txt.read_text(encoding="utf-8") != well_known_llms_txt.read_text(encoding="utf-8"):
            error("static/.well-known/llms.txt: does not match static/llms.txt")

    if llms_full.exists() and well_known_llms_full.exists():
        if llms_full.read_text(encoding="utf-8") != well_known_llms_full.read_text(encoding="utf-8"):
            error("static/.well-known/llms-full.txt: does not match static/llms-full.txt")

    if rss_xml.exists():
        rss_text = rss_xml.read_text(encoding="utf-8")
        if "<rss version=\"2.0\">" not in rss_text:
            error("static/rss.xml: missing RSS root element")
        if "<channel>" not in rss_text:
            error("static/rss.xml: missing channel element")
        for title in ["<title>Federico Carrone</title>", "<title>Reading</title>", "<title>Next 10 Years of Ethereum</title>"]:
            if title not in rss_text:
                error(f"static/rss.xml: missing expected content marker {title}")

    if llms_keywords.exists() and "# Federico Carrone: Keywords" not in llms_keywords.read_text(encoding="utf-8"):
        error("static/llms-keywords.txt: missing expected header")

    if llms_sources.exists():
        sources_text = llms_sources.read_text(encoding="utf-8")
        if "# Federico Carrone: Sources" not in sources_text:
            error("static/llms-sources.txt: missing expected header")
        if "## Sources" not in sources_text:
            error("static/llms-sources.txt: missing ## Sources section")

    # Validate collections.json
    if collections_json.exists():
        import json
        try:
            data = json.loads(collections_json.read_text(encoding="utf-8"))
            if "items" not in data:
                error("static/collections.json: missing 'items' key")
        except json.JSONDecodeError as e:
            error(f"static/collections.json: invalid JSON: {e}")

    stale_embedded_backlog_routes = [
        "https://federicocarrone.com/anime-backlog/",
        "https://federicocarrone.com/movies-backlog/",
        "https://federicocarrone.com/tv-series-backlog/",
        "https://federicocarrone.com/games-backlog/",
        "https://federicocarrone.com/music-backlog/",
        "https://federicocarrone.com/book-backlog/",
    ]
    generated_files = [
        ("static/collections.json", collections_json),
        ("static/llms.txt", llms_txt),
        ("static/.well-known/llms.txt", well_known_llms_txt),
        ("static/llms-full.txt", llms_full),
        ("static/.well-known/llms-full.txt", well_known_llms_full),
        ("static/llms-curated.txt", llms_curated),
        ("static/rss.xml", rss_xml),
    ]
    for label, path in generated_files:
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        for route in stale_embedded_backlog_routes:
            if route in text:
                error(f"{label}: references stale embedded backlog route {route}")


def check_no_orphan_images():
    """Warn about painting images not referenced by any content."""
    paintings_dir = STATIC / "images" / "paintings"
    if not paintings_dir.exists():
        return

    # Collect all header_image references
    referenced = set()
    for md in CONTENT.rglob("*.md"):
        text = md.read_text(encoding="utf-8")
        for match in re.finditer(r'header_image\s*=\s*"([^"]+)"', text):
            referenced.add(match.group(1))

    for img in sorted(paintings_dir.iterdir()):
        rel = f"/images/paintings/{img.name}"
        if rel not in referenced:
            warn(f"Potentially unused painting: {rel}")


def main():
    print("Running site validation...")
    print()

    check_articles()
    check_series()
    check_talks()
    check_toml_data()
    check_data_images()
    check_generate_collections()
    check_no_orphan_images()

    if warnings:
        print(f"Warnings ({len(warnings)}):")
        for w in warnings:
            print(f"  WARN: {w}")
        print()

    if errors:
        print(f"Errors ({len(errors)}):")
        for e in errors:
            print(f"  ERROR: {e}")
        print()
        print(f"FAILED: {len(errors)} error(s), {len(warnings)} warning(s)")
        sys.exit(1)
    else:
        print(f"PASSED: 0 errors, {len(warnings)} warning(s)")
        sys.exit(0)


if __name__ == "__main__":
    main()
