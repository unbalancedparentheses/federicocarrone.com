#!/usr/bin/env python3
"""Give every public/sitemap.xml entry a <lastmod>.

Zola only writes <lastmod> for pages with a date. Sections, topic pages and
the Library pages get none, so crawlers cannot tell which of them changed.
Runs after `zola build` and adds one to each entry that lacks it: the newest
of

- the last commit touching the page's content folder and the data files it
  renders (skipped in a shallow clone, where every date would be the tip's),
- the newest <time datetime="YYYY-MM-DD"> in the built page, which is what
  moves a listing or topic page when a new piece appears on it.

Usage:
  python3 scripts/sitemap_lastmod.py [public_dir]
"""

import pathlib
import re
import subprocess
import sys

BASE_URL = "https://federicocarrone.com"
ROOT = pathlib.Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
DATA = ROOT / "data"

# Data files a section renders, beyond those named after its folder.
EXTRA_DATA = {
    "reading": ["book-backlog.toml"],
    "explore": ["ideas.json", "explore-map.toml"],
    "licenciatura-sistemas-complejos": ["licenciatura.json"],
    "library": ["*.toml"],
}

URL_BLOCK = re.compile(r"<url>(.*?)</url>", re.S)
LOC = re.compile(r"<loc>([^<]+)</loc>")
TIME = re.compile(r'<time[^>]*\bdatetime="(\d{4}-\d{2}-\d{2})')


def git(*args: str) -> str:
    try:
        return subprocess.run(
            ["git", *args], cwd=ROOT, capture_output=True, text=True, check=True
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return ""


def source_paths(path: str) -> list[pathlib.Path]:
    """Content folder and data files behind a URL path such as /es/library/movies/."""
    parts = [p for p in path.strip("/").split("/") if p]
    if parts and parts[0] == "es":
        parts = parts[1:]
    if not parts:
        return [CONTENT / "_index.md", CONTENT / "_index.es.md"]
    folder = CONTENT.joinpath(*parts)
    if not folder.is_dir():
        # A page written as a single file, e.g. content/explore/x.md.
        stem = folder.parent / folder.name
        return [f for f in (stem.with_suffix(".md"), stem.with_suffix(".es.md")) if f.is_file()]
    paths = [folder]
    # Collections live under /library/<name>/; their data files share the name.
    name = parts[1] if parts[0] == "library" and len(parts) == 2 else (parts[0] if len(parts) == 1 else "")
    if name:
        paths += sorted(DATA.glob(f"{name}.*")) + sorted(DATA.glob(f"{name}-*"))
        for pattern in EXTRA_DATA.get(name, []):
            paths += sorted(DATA.glob(pattern))
    return paths


def git_date(paths: list[pathlib.Path]) -> str:
    if not paths:
        return ""
    return git("log", "-1", "--format=%cs", "--", *(str(p) for p in paths))


def html_date(public: pathlib.Path, path: str) -> str:
    page = public / path.lstrip("/") / "index.html"
    if not page.is_file():
        return ""
    dates = TIME.findall(page.read_text(encoding="utf-8", errors="ignore"))
    return max(dates, default="")


def main() -> int:
    public = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "public")
    sitemap = public / "sitemap.xml"
    text = sitemap.read_text(encoding="utf-8")
    use_git = git("rev-parse", "--is-shallow-repository") == "false"
    added = 0

    def fill(match: re.Match) -> str:
        nonlocal added
        block = match.group(1)
        if "<lastmod>" in block:
            return match.group(0)
        loc = LOC.search(block)
        if not loc or not loc.group(1).startswith(BASE_URL):
            return match.group(0)
        path = loc.group(1)[len(BASE_URL):] or "/"
        candidates = [html_date(public, path)]
        if use_git:
            candidates.append(git_date(source_paths(path)))
        date = max(candidates)
        if not date:
            return match.group(0)
        added += 1
        indent = re.search(r"\n(\s*)<loc>", block)
        pad = indent.group(1) if indent else "        "
        new = block.replace(
            loc.group(0), f"{loc.group(0)}\n{pad}<lastmod>{date}</lastmod>", 1
        )
        return f"<url>{new}</url>"

    text = URL_BLOCK.sub(fill, text)

    # The topic index lists every topic: it changes when any of them does.
    newest_topic = max(re.findall(
        r"/keywords/[^<]+/</loc>\s*<lastmod>([^<]+)</lastmod>", text), default="")
    if newest_topic:
        for index in (f"{BASE_URL}/keywords/", f"{BASE_URL}/es/keywords/"):
            before = f"<loc>{index}</loc>"
            if before in text and f"{before}\n" in text:
                pad = re.search(r"\n(\s*)" + re.escape(before), text).group(1)
                new = f"{before}\n{pad}<lastmod>{newest_topic}</lastmod>"
                if new not in text:
                    text = text.replace(before, new, 1)
                    added += 1
    sitemap.write_text(text, encoding="utf-8")
    total = len(URL_BLOCK.findall(text))
    missing = text.count("<url>") - text.count("<lastmod>")
    print(f"sitemap_lastmod: added {added}, {missing} of {total} still without lastmod"
          + ("" if use_git else " (shallow clone: dates from pages only)"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
