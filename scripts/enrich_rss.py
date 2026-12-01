#!/usr/bin/env python3
"""Inject full rendered article HTML (<content:encoded>) into public/rss.xml.

Runs after `zola build` so static/rss.xml stays compact in git while RSS
readers receive full-text HTML with absolutized links and images.

Usage:
  python3 scripts/enrich_rss.py [public_dir]
"""

import pathlib
import re
import sys
from urllib.parse import urlparse

BASE_URL = "https://federicocarrone.com"

PROSE_START = re.compile(r'<div class="prose">')
END_MATTER = re.compile(r'<div class="end-matter">')
MT_NOTICE = re.compile(r'<p class="mt-notice">.*?</p>', re.S)
REL_ATTR = re.compile(r'((?:href|src)=")(/(?!/)[^"]*")')


def extract_prose(html_path: pathlib.Path) -> str:
    if not html_path.is_file():
        return ""
    text = html_path.read_text(encoding="utf-8", errors="ignore")
    m = PROSE_START.search(text)
    if not m:
        return ""
    start = m.end()
    em = END_MATTER.search(text, start)
    if em:
        chunk = text[start : em.start()]
    else:
        # Series overviews or talks without end-matter: stop before closing </article> or </section>
        end_idx = text.find("</article>", start)
        if end_idx == -1:
            end_idx = text.find("</section>", start)
        chunk = text[start:end_idx] if end_idx != -1 else ""
    chunk = MT_NOTICE.sub("", chunk).strip()
    # Absolutize root-relative href/src attributes for feed readers.
    chunk = REL_ATTR.sub(lambda m2: m2.group(1) + BASE_URL + m2.group(2), chunk)
    return chunk


def main():
    public = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
    rss_path = public / "rss.xml"
    if not rss_path.is_file():
        print(f"enrich_rss: {rss_path} not found, skipping")
        return 0

    xml = rss_path.read_text(encoding="utf-8")
    enriched = 0

    def enrich_item(m):
        nonlocal enriched
        item = m.group(0)
        if "<content:encoded>" in item:
            return item
        lm = re.search(r"<link>([^<]+)</link>", item)
        if not lm:
            return item
        parsed = urlparse(lm.group(1).strip())
        rel = parsed.path.strip("/")
        html_path = public / rel / "index.html" if rel else public / "index.html"
        prose = extract_prose(html_path)
        if not prose:
            return item
        safe_cdata = prose.replace("]]>", "]]]]><![CDATA[>")
        enriched += 1
        return item.replace("</item>", f"<content:encoded><![CDATA[{safe_cdata}]]></content:encoded>\n</item>")

    new_xml = re.sub(r"<item>.*?</item>", enrich_item, xml, flags=re.S)
    rss_path.write_text(new_xml, encoding="utf-8")
    print(f"enrich_rss: added full content to {enriched} RSS items")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
