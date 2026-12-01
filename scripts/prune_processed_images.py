#!/usr/bin/env python3
"""Remove orphaned Zola processed_images not referenced by the built site.

Zola caches resized variants in static/processed_images/ and copies the entire
directory to public/processed_images/. Pruning unreferenced files after a build
keeps valid variants cached across builds while preventing stale variants from
accumulating locally or shipping to gh-pages.

Usage:
  python3 scripts/prune_processed_images.py [public_dir]
"""

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
REF_RE = re.compile(r"processed_images/([A-Za-z0-9._-]+)")


def main():
    public = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "public")
    if not public.is_dir():
        return 0

    referenced = set()
    for ext in ("*.html", "*.xml", "*.css"):
        for path in public.rglob(ext):
            text = path.read_text(encoding="utf-8", errors="ignore")
            for m in REF_RE.finditer(text):
                referenced.add(m.group(1))

    if not referenced:
        return 0

    removed = 0
    for folder in (ROOT / "static" / "processed_images", public / "processed_images"):
        if not folder.is_dir():
            continue
        for f in folder.iterdir():
            if f.is_file() and f.name not in referenced:
                f.unlink()
                removed += 1

    if removed:
        print(f"prune_processed_images: removed {removed} orphaned variant file(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
