#!/usr/bin/env python3
"""Validate site content integrity: frontmatter, images, data files, and generated outputs."""

import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:
    import tomli as tomllib

from site_urls import slug_for_dir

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
        for section in ["## Talks", "## About", "## Library", "## Keywords", "llms-curated.txt"]:
            if section not in text:
                error(f"static/llms.txt: missing {section} section")

        # Compare with explicit front-matter slugs, including renamed posts.
        slugs = set()
        for index in (CONTENT / "articles").glob("*/index.md"):
            meta = check_frontmatter(index)
            if meta and not meta.get("draft") and not meta.get("extra", {}).get("unlisted"):
                slugs.add(slug_for_dir(index.parent.name, meta))
        for match in re.finditer(r"\[([^\]]+)\]\(https://federicocarrone\.com/articles/([^)]+)/\)", text):
            title, slug = match.groups()
            if slug not in slugs:
                error(f"static/llms.txt: article link references missing slug: {slug}")

    if llms_txt.exists() and well_known_llms_txt.exists():
        if llms_txt.read_text(encoding="utf-8") != well_known_llms_txt.read_text(encoding="utf-8"):
            error("static/.well-known/llms.txt: does not match static/llms.txt")

    if llms_full.exists() and well_known_llms_full.exists():
        if llms_full.read_text(encoding="utf-8") != well_known_llms_full.read_text(encoding="utf-8"):
            error("static/.well-known/llms-full.txt: does not match static/llms-full.txt")

    if rss_xml.exists():
        rss_text = rss_xml.read_text(encoding="utf-8")
        try:
            root = ET.fromstring(rss_text)
            if root.tag != "rss" or root.attrib.get("version") != "2.0":
                error("static/rss.xml: missing RSS 2.0 root element")
            if root.find("channel") is None:
                error("static/rss.xml: missing channel element")
        except ET.ParseError as e:
            error(f"static/rss.xml: invalid XML: {e}")
        for title in ["<title>Federico Carrone</title>", "<title>Next 10 Years of Ethereum</title>"]:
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


def check_unique_header_images():
    """Ensure every article, series overview, and series episode has a unique header_image."""
    seen = {}
    candidates = []
    articles_dir = CONTENT / "articles"
    if articles_dir.is_dir():
        candidates.extend(sorted(articles_dir.glob("*/index.md")))
    series_dir = CONTENT / "series"
    if series_dir.is_dir():
        for d in sorted(series_dir.iterdir()):
            if d.is_dir() and not d.name.startswith("_"):
                if (d / "_index.md").exists():
                    candidates.append(d / "_index.md")
                candidates.extend(sorted(d.glob("*/index.md")))

    for path in candidates:
        meta = check_frontmatter(path)
        if not meta or meta.get("draft"):
            continue
        img = meta.get("extra", {}).get("header_image")
        if img:
            seen.setdefault(img, []).append(str(path.relative_to(ROOT)))

    for img, paths in sorted(seen.items()):
        if len(paths) > 1:
            error(f"Duplicate header_image {img} used by: {', '.join(paths)}")



def image_size(path: Path):
    """Width and height of a PNG, GIF, JPEG or WebP file, or None."""
    d = path.read_bytes()
    if d[:8] == b"\x89PNG\r\n\x1a\n":
        return int.from_bytes(d[16:20], "big"), int.from_bytes(d[20:24], "big")
    if d[:6] in (b"GIF87a", b"GIF89a"):
        return int.from_bytes(d[6:8], "little"), int.from_bytes(d[8:10], "little")
    if d[:4] == b"RIFF" and d[8:12] == b"WEBP":
        kind = d[12:16]
        if kind == b"VP8X":
            return 1 + int.from_bytes(d[24:27], "little"), 1 + int.from_bytes(d[27:30], "little")
        if kind == b"VP8 ":
            return int.from_bytes(d[26:28], "little") & 0x3FFF, int.from_bytes(d[28:30], "little") & 0x3FFF
        if kind == b"VP8L":
            b = int.from_bytes(d[21:25], "little")
            return (b & 0x3FFF) + 1, ((b >> 14) & 0x3FFF) + 1
    if d[:2] == b"\xff\xd8":
        i = 2
        while i + 9 < len(d):
            if d[i] != 0xFF:
                return None
            marker = d[i + 1]
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                return int.from_bytes(d[i + 7:i + 9], "big"), int.from_bytes(d[i + 5:i + 7], "big")
            i += 2 + int.from_bytes(d[i + 2:i + 4], "big")
    return None


def check_variant_shapes(public_dir: Path, rel, text, seen):
    """Every srcset variant must keep the shape the <img> declares.

    Zola names a variant after the source path and the resize settings, not
    the image contents, so a picture replaced under the same name can keep
    serving an old variant of a different shape; browsers then draw it
    squashed (this happened to the Force of Will card in December 2026).
    """
    for tag in re.findall(r"<img\b[^>]*>", text):
        w = re.search(r'\swidth="(\d+)"', tag)
        h = re.search(r'\sheight="(\d+)"', tag)
        srcset = re.search(r'\ssrcset="([^"]*)"', tag)
        if not (w and h and srcset) or int(w.group(1)) == 0:
            continue
        ratio = int(h.group(1)) / int(w.group(1))
        for name in re.findall(r"processed_images/([A-Za-z0-9._-]+)", srcset.group(1)):
            if name in seen:
                continue
            seen.add(name)
            f = public_dir / "processed_images" / name
            size = image_size(f) if f.is_file() else None
            if size and abs(size[1] - size[0] * ratio) > 2:
                error(f"public/{rel}: processed_images/{name} is {size[0]}x{size[1]}, "
                      f"but the <img> says {w.group(1)}x{h.group(1)}: a stale variant "
                      "of a replaced image (delete it from static/processed_images and the deploy cache)")


def check_built_site(public_dir: Path):
    """Validate built HTML, JSON-LD, srcset, BibTeX keys, search indexes, and RSS feeds."""
    if not public_dir.is_dir():
        error(f"{public_dir}: directory not found (run make build first)")
        return

    bibtex_keys = {"en": {}, "es": {}}
    seen_variants = set()
    for html in sorted(public_dir.rglob("*.html")):
        rel = html.relative_to(public_dir)
        text = html.read_text(encoding="utf-8", errors="ignore")

        if 'srcset=""' in text:
            error(f"public/{rel}: contains invalid empty srcset=\"\"")

        check_variant_shapes(public_dir, rel, text, seen_variants)

        for idx, m in enumerate(re.finditer(r'<script type="application/ld\+json">(.*?)</script>', text, re.S), 1):
            try:
                json.loads(m.group(1))
            except json.JSONDecodeError as e:
                error(f"public/{rel}: invalid JSON-LD block #{idx}: {e}")

        bm = re.search(r"@misc\{([^,]+),", text)
        if bm:
            lang = "es" if rel.parts and rel.parts[0] == "es" else "en"
            bibtex_keys[lang].setdefault(bm.group(1), []).append(str(rel))

    for lang, keys in bibtex_keys.items():
        for k, pages in sorted(keys.items()):
            if len(pages) > 1:
                error(f"Duplicate BibTeX key ({lang}) '{k}': {', '.join(pages)}")

    for lang in ("en", "es"):
        idx_path = public_dir / f"search-index.{lang}.json"
        if not idx_path.is_file():
            error(f"public/{idx_path.name}: missing")
        else:
            try:
                docs = json.loads(idx_path.read_text(encoding="utf-8"))
                if not isinstance(docs, list) or len(docs) == 0:
                    error(f"public/{idx_path.name}: expected non-empty JSON array")
            except json.JSONDecodeError as e:
                error(f"public/{idx_path.name}: invalid JSON: {e}")

    content_tag = "{http://purl.org/rss/1.0/modules/content/}encoded"
    for rel_rss in ("rss.xml", "es/rss.xml"):
        rss_path = public_dir / rel_rss
        if not rss_path.is_file():
            error(f"public/{rel_rss}: missing")
            continue
        try:
            root = ET.fromstring(rss_path.read_text(encoding="utf-8"))
            items = root.findall("./channel/item")
            if not items:
                error(f"public/{rel_rss}: no <item> entries found")
            elif not any(it.find(content_tag) is not None for it in items):
                error(f"public/{rel_rss}: missing full-text <content:encoded> elements")
        except ET.ParseError as e:
            error(f"public/{rel_rss}: invalid XML: {e}")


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

    if "--public" in sys.argv:
        idx = sys.argv.index("--public")
        pub = Path(sys.argv[idx + 1]) if idx + 1 < len(sys.argv) and not sys.argv[idx + 1].startswith("-") else ROOT / "public"
        check_built_site(pub)
    else:
        check_articles()
        check_series()
        check_talks()
        check_unique_header_images()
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
