#!/usr/bin/env python3
"""Tell IndexNow (Bing, Yandex, Seznam, Naver...) which pages a deploy changed.

Compares the new build with the previous deploy and submits the sitemap URLs
whose HTML is new or different. Cache-busting hashes (?h=...) are ignored,
so a CSS or JS change alone does not resubmit every page.

The key is the 32-hex file in static/ (static/<key>.txt), served at
https://federicocarrone.com/<key>.txt, which is how the search engines check
that the submission comes from the site's owner.

Usage:
  python3 scripts/indexnow.py OLD_DIR NEW_DIR [--dry-run]

OLD_DIR is the previously deployed site (e.g. the gh-pages tree), NEW_DIR the
fresh build (public/). Never fails the deploy: errors are printed, exit 0.
"""

import json
import pathlib
import re
import sys
import urllib.error
import urllib.request

BASE_URL = "https://federicocarrone.com"
HOST = "federicocarrone.com"
ENDPOINT = "https://api.indexnow.org/indexnow"
ROOT = pathlib.Path(__file__).resolve().parent.parent
MAX_URLS = 10000

CACHEBUST = re.compile(r"\?h=[0-9a-f]+")


def find_key() -> str:
    for f in sorted((ROOT / "static").glob("*.txt")):
        if re.fullmatch(r"[0-9a-f]{32}", f.stem) and f.read_text().strip() == f.stem:
            return f.stem
    return ""


def page_file(site: pathlib.Path, url: str) -> pathlib.Path:
    path = url[len(BASE_URL):].lstrip("/")
    return site / path / "index.html" if not path or path.endswith("/") else site / path


def normalized(f: pathlib.Path) -> str | None:
    if not f.is_file():
        return None
    return CACHEBUST.sub("", f.read_text(encoding="utf-8", errors="ignore"))


def changed_urls(old: pathlib.Path, new: pathlib.Path) -> list[str]:
    sitemap = (new / "sitemap.xml").read_text(encoding="utf-8")
    urls = re.findall(r"<loc>([^<]+)</loc>", sitemap)
    return [
        u for u in urls
        if u.startswith(BASE_URL)
        and normalized(page_file(old, u)) != normalized(page_file(new, u))
    ]


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    dry = "--dry-run" in sys.argv
    if len(args) != 2:
        print(__doc__)
        return 0
    old, new = (pathlib.Path(a) for a in args)
    key = find_key()
    if not key:
        print("indexnow: no key file in static/, skipping")
        return 0
    urls = changed_urls(old, new)[:MAX_URLS]
    if not urls:
        print("indexnow: no changed pages")
        return 0
    print(f"indexnow: {len(urls)} changed page(s)")
    for u in urls[:50]:
        print("  ", u)
    if dry:
        return 0
    body = json.dumps({
        "host": HOST,
        "key": key,
        "keyLocation": f"{BASE_URL}/{key}.txt",
        "urlList": urls,
    }).encode()
    req = urllib.request.Request(
        ENDPOINT, data=body, method="POST",
        headers={"Content-Type": "application/json; charset=utf-8"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f"indexnow: HTTP {r.status}")
    except urllib.error.HTTPError as e:
        print(f"indexnow: HTTP {e.code} {e.read()[:200]!r}")
    except OSError as e:
        print(f"indexnow: {e}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
