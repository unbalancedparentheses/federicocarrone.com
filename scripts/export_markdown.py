#!/usr/bin/env python3
"""Publish a Markdown copy of every page next to its HTML.

Each page at /articles/foo/ also gets /articles/foo/index.md, so an LLM or
agent that fetches one piece reads its text instead of the rendered HTML.
base.html links it with <link rel="alternate" type="text/markdown">. This
runs after `zola build` and writes into public/ only; the copies are built
from content/ and never committed.

The copy keeps the Markdown as written, with three changes so it stands on
its own: internal @/ links and root-relative links become absolute URLs,
interactive shortcodes become a one-line note pointing to the web page, and
block shortcodes keep their inner text.

Usage:
  python3 scripts/export_markdown.py [public_dir]
"""

import pathlib
import re
import sys
import tomllib

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
BASE_URL = "https://federicocarrone.com"

DATE_PREFIX = re.compile(r"^\d{4}-\d{2}-\d{2}[-_]")
INTERNAL_LINK = re.compile(r"\]\(@/([^)#\s]+)(#[^)\s]*)?\)")
ROOT_LINK = re.compile(r"\]\((/[^)\s]*)\)")
INLINE_SHORTCODE = re.compile(r"\{\{\s*([a-z_]+)\((.*?)\)\s*\}\}", re.S)
BLOCK_OPEN = re.compile(r"\{%\s*([a-z_]+)\((.*?)\)\s*%\}", re.S)
BLOCK_CLOSE = re.compile(r"\{%\s*end\s*%\}")


def split(text):
    if not text.startswith("+++"):
        return {}, text
    end = text.index("+++", 3)
    return tomllib.loads(text[3:end]), text[end + 3:].strip()


def page_url(path):
    """The URL Zola gives a page file, as a path starting and ending in /."""
    rel = path.relative_to(CONTENT)
    meta, _ = split(path.read_text(encoding="utf-8"))
    lang = "es" if path.name.endswith(".es.md") else ""
    if path.name.startswith("index"):
        parts = list(rel.parts[:-1])
    else:
        parts = list(rel.parts[:-1]) + [path.name.split(".")[0]]
    if parts:
        parts[-1] = meta.get("slug") or DATE_PREFIX.sub("", parts[-1])
    url = "/" + "/".join(parts) + "/"
    return f"/{lang}{url}" if lang else url


def target_url(ref):
    """Resolve an @/ reference such as series/x/_index.es.md to a URL."""
    path = CONTENT / ref
    if path.name.startswith("_index"):
        lang = "/es" if path.name.endswith(".es.md") else ""
        parent = path.parent.relative_to(CONTENT).as_posix()
        return BASE_URL + lang + ("/" + parent + "/" if parent != "." else "/")
    if path.exists():
        return BASE_URL + page_url(path)
    return None


def note_for(name, lang):
    if lang == "es":
        return f"*[Figura interactiva ({name}): ver la versión web.]*"
    return f"*[Interactive figure ({name}): see the web version.]*"


def clean(body, url, lang):
    def internal(m):
        target = target_url(m.group(1))
        return f"]({target or BASE_URL + url}{m.group(2) or ''})"

    body = INTERNAL_LINK.sub(internal, body)
    body = ROOT_LINK.sub(lambda m: f"]({BASE_URL}{m.group(1)})", body)
    body = INLINE_SHORTCODE.sub(lambda m: note_for(m.group(1), lang), body)
    body = BLOCK_OPEN.sub("", body)
    body = BLOCK_CLOSE.sub("", body)
    body = body.replace("<!-- more -->", "")
    return re.sub(r"\n{3,}", "\n\n", body).strip()


def render(path, url):
    meta, body = split(path.read_text(encoding="utf-8"))
    extra = meta.get("extra", {})
    lang = "es" if path.name.endswith(".es.md") else "en"
    lines = [f"# {meta['title']}", ""]
    if meta.get("description"):
        lines += [f"> {meta['description']}", ""]
    facts = ["Author: Federico Carrone", f"URL: {BASE_URL}{url}"]
    if meta.get("date"):
        facts.append(f"Published: {meta['date']}")
    if extra.get("canonical_url"):
        facts.append(f"Original: {extra['canonical_url']}")
    lines += facts + ["", clean(body, url, lang), ""]
    return "\n".join(lines)


def main():
    public = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "public")
    written = 0
    for path in sorted(CONTENT.rglob("*.md")):
        if path.name.startswith("_index"):
            continue
        meta, _ = split(path.read_text(encoding="utf-8"))
        if meta.get("draft") or meta.get("extra", {}).get("unlisted") or not meta.get("title"):
            continue
        url = page_url(path)
        out_dir = public / url.strip("/")
        html = out_dir / "index.html"
        if not html.exists():
            sys.exit(f"export_markdown: {path.relative_to(ROOT)} maps to {url}, which was not built")
        if 'http-equiv="refresh"' in html.read_text(encoding="utf-8"):
            continue
        (out_dir / "index.md").write_text(render(path, url), encoding="utf-8")
        written += 1
    print(f"export_markdown: wrote {written} Markdown copies")


if __name__ == "__main__":
    main()
