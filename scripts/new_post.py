#!/usr/bin/env python3
"""Scaffold a new article or series episode (English + Spanish pair).

Usage:
  python3 scripts/new_post.py article <slug> "<Title>"
  python3 scripts/new_post.py episode <series> <slug> "<Title>"
"""

import datetime
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def main():
    if len(sys.argv) < 4:
        print("Usage:")
        print('  python3 scripts/new_post.py article <slug> "<Title>"')
        print('  python3 scripts/new_post.py episode <series> <slug> "<Title>"')
        return 1

    kind = sys.argv[1]
    today = datetime.date.today().isoformat()

    if kind == "article":
        slug = slugify(sys.argv[2])
        title = sys.argv[3]
        target_dir = CONTENT / "articles" / f"{today}-{slug}"
    elif kind == "episode" and len(sys.argv) >= 5:
        series = sys.argv[2]
        slug = slugify(sys.argv[3])
        title = sys.argv[4]
        series_dir = CONTENT / "series" / series
        if not series_dir.is_dir():
            print(f"error: series directory not found: {series_dir.relative_to(ROOT)}", file=sys.stderr)
            return 1
        target_dir = series_dir / f"{today}-{slug}"
    else:
        print("error: invalid arguments", file=sys.stderr)
        return 1

    if target_dir.exists():
        print(f"error: directory already exists: {target_dir.relative_to(ROOT)}", file=sys.stderr)
        return 1

    target_dir.mkdir(parents=True)
    en_body = "\nWrite here.\n"
    src_hash = hashlib.sha256(en_body.encode("utf-8")).hexdigest()[:16]

    en_content = f'''+++
title = "{title}"
slug = "{slug}"
date = "{today}"
draft = true
description = ""

[taxonomies]
keywords = []

[extra]
header_image = "/images/photos/TODO.webp"
header_image_caption = ""
header_image_note = ""
header_image_alt = ""
+++{en_body}'''

    es_content = f'''+++
title = "{title}"
slug = "{slug}"
date = "{today}"
draft = true
description = ""

[taxonomies]
keywords = []

[extra]
machine_translated = true
source_hash = "{src_hash}"
header_image = "/images/photos/TODO.webp"
header_image_caption = ""
header_image_note = ""
header_image_alt = ""
+++

Escribí acá.
'''

    (target_dir / "index.md").write_text(en_content, encoding="utf-8")
    (target_dir / "index.es.md").write_text(es_content, encoding="utf-8")
    print(f"Created {target_dir.relative_to(ROOT)}/index.md and index.es.md (draft = true)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
