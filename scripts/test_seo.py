#!/usr/bin/env python3
"""Check the generated site without network access. Run after make build."""
from collections import defaultdict
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
import tomllib
from urllib.parse import urljoin, urlsplit
from urllib.robotparser import RobotFileParser
import xml.etree.ElementTree as ET

from site_urls import slug_for_dir

BASE = "https://federicocarrone.com"


def syndicated():
    expected = {}
    folder = Path(__file__).resolve().parents[1] / "content" / "articles"
    for f in folder.glob("*/index.md"):
        meta = tomllib.loads(f.read_text(encoding="utf-8").split("+++", 2)[1])
        target = meta.get("extra", {}).get("canonical_url")
        if target and not meta.get("draft"):
            expected[BASE + "/articles/" + slug_for_dir(f.parent.name, meta) + "/"] = target
    return expected


class Page(HTMLParser):
    def __init__(self, file):
        super().__init__()
        self.head = False
        self.lang = ""
        self.canon, self.og, self.alts, self.links, self.copy = [], [], [], [], []
        self.noindex = False
        self.redirect = ""
        self.schema = []
        self.text = defaultdict(str)
        self.capture = self.end = None
        self.feed(file.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "head":
            self.head = True
        if tag == "meta":
            if a.get("name") in ("robots", "googlebot"):
                self.noindex |= "noindex" in a.get("content", "").lower()
            if a.get("property") == "og:url":
                self.og.append(a["content"])
            if a.get("http-equiv", "").lower() == "refresh":
                self.redirect = a["content"].split("url=")[-1]
        if tag == "link":
            rel = a.get("rel", "").lower().split()
            if "canonical" in rel:
                self.canon.append(a["href"] if self.head else "outside head")
            if "alternate" in rel and "hreflang" in a and self.head:
                self.alts.append((a["hreflang"], a["href"]))
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])
        if "share-copy" in a.get("class", "").split():
            self.copy.append(a.get("data-url"))
        for key in ("cite-plain", "cite-bibtex"):
            if key in a.get("class", "").split():
                self.capture, self.end = key, tag
        if tag == "script" and a.get("type") == "application/ld+json":
            self.capture, self.end = "json", tag
            self.text["json"] = ""

    def handle_data(self, data):
        if self.capture:
            self.text[self.capture] += data

    def handle_endtag(self, tag):
        if tag == "head":
            self.head = False
        if tag == self.end:
            if self.capture == "json":
                self.schema.append(json.loads(self.text["json"]))
            self.capture = self.end = None


def main(root):
    errors = []

    def check(ok, url, reason):
        if not ok:
            errors.append(f"{url}: {reason}")

    locs = [e.text for e in ET.parse(root / "sitemap.xml").findall("{*}url/{*}loc")]
    live = set(locs)
    check(locs and len(live) == len(locs), "sitemap", "empty or duplicate entries")
    robots = RobotFileParser()
    robots.parse((root / "robots.txt").read_text().splitlines())
    check(BASE + "/sitemap.xml" in (robots.site_maps() or []), "robots", "missing sitemap")
    pages = {BASE + "/" + f.relative_to(root).as_posix().removesuffix("index.html"): Page(f)
             for f in root.rglob("*.html")}
    originals = syndicated()
    check(originals.keys() <= pages.keys(), "cross-posts", "missing source URL")
    for u in live:
        check(u in pages and u.endswith("/") and robots.can_fetch("Googlebot", u),
              u, "missing, nonstandard or blocked sitemap URL")
    outgoing = defaultdict(set)
    for u, p in pages.items():
        if p.redirect:
            check(u not in live and p.redirect.split("#")[0] in live, u, "invalid alias")
            continue
        if u == BASE + "/404.html":
            check(p.noindex and not p.canon and u not in live, u, "error page identity")
            continue
        external = u in originals
        check(p.canon == [originals.get(u, u)], u, f"unexpected canonical {p.canon}")
        check((u in live) == (not p.noindex and not external), u, "sitemap conflict")
        check(p.og == p.canon, u, "og:url mismatch")
        en = u.replace(BASE + "/es/", BASE + "/", 1)
        es = BASE + "/es" + en[len(BASE):]
        check(p.lang == ("es" if u == es else "en"), u, "wrong lang")
        expected = {"en": en, "es": es, "x-default": en} if {en, es} <= live else {}
        check(sorted(p.alts) == sorted(expected.items()), u, "hreflang cluster mismatch")
        if p.copy or p.text.get("cite-plain"):
            check(sum(obj.get("@type") == "BlogPosting" for obj in p.schema) == 1,
                  u, "missing or duplicate BlogPosting")
        for obj in p.schema:
            if obj.get("@type") == "VideoObject":
                check(obj.get("url") == u and obj.get("contentUrl") in p.links,
                      u, "missing video link or wrong VideoObject URL")
            if obj.get("@type") == "BlogPosting":
                check([obj.get("url")] == p.canon == [obj.get("mainEntityOfPage", {}).get("@id")]
                      and obj.get("inLanguage") == p.lang, u, "BlogPosting identity")
                check(u in p.text["cite-plain"] and "{" + u + "}" in p.text["cite-bibtex"]
                      and p.copy == [u], u, "citation or copy URL")
        for href in p.links:
            target = urlsplit(urljoin(u, href))
            if target.hostname not in ("federicocarrone.com", "www.federicocarrone.com"):
                continue
            path = target.path or "/"
            addr = BASE + path
            if addr in pages and not pages[addr].redirect:
                outgoing[u].add(addr)
            if addr in pages or addr + "/" in pages or not Path(path).suffix:
                check(target.scheme == "https" and target.netloc == "federicocarrone.com"
                      and addr in pages and not pages[addr].redirect,
                      u, f"indirect or missing internal link {href}")
    # A translation pair can link only to itself. Follow anchors from home
    # to detect entire clusters that navigation never reaches.
    reachable = set()
    pending = [BASE + "/"]
    while pending:
        u = pending.pop()
        if u not in reachable:
            reachable.add(u)
            pending.extend(outgoing[u] - reachable)
    for u in sorted(live - reachable):
        check(False, u, "sitemap URL unreachable from home via internal links")
    for prefix in ("", "es/"):
        rss = ET.parse(root / (prefix + "rss.xml"))
        atom = ET.parse(root / (prefix + "atom.xml"))
        for item in rss.findall("channel/item"):
            link, guid = item.findtext("link"), item.findtext("guid")
            check(link in pages and not pages[link].redirect, link, "bad RSS link")
            if guid != link:
                check(guid in pages and pages[guid].redirect == link, guid, "stale RSS GUID")
        for a in atom.findall("{*}entry/{*}link"):
            if a.get("rel", "alternate") == "alternate":
                u = a.get("href")
                check(u in pages and not pages[u].redirect, u, "bad Atom URL")
    for f in root.rglob("llms*.txt"):
        for u in re.findall(r'\]\((https://federicocarrone\.com/(?:articles|series|talks)/[^)#?]*)', f.read_text()):
            check(u in pages and not pages[u].redirect, f.name, f"bad exported link {u}")
    print(f"{len(pages)} HTML pages, {len(live)} sitemap entries, {len(errors)} failures")
    for error in errors[:20]:
        print(error)
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1] if len(sys.argv) > 1 else "public")))
