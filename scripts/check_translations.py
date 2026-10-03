#!/usr/bin/env python3
"""Check the Spanish translations against their English originals.

Every `index.es.md` / `_index.es.md` must sit next to an English file and stay
structurally in step with it. Runs in `make check`, so it runs on every push.

Errors (exit 1):
  - no English original next to the Spanish file
  - frontmatter that does not parse
  - slug, date, header image or keywords that differ from the English page
  - a different number of code fences or shortcodes, or a missing <!-- more -->
  - an em dash
  - "tú" verb forms or "vosotros": the site's Spanish is Argentine (voseo)
  - no source_hash recorded (run with --stamp after translating)
  - a Library data item with a `description` but no `description_es`
    (likewise title_es on group headings, category_es, label_es)

Warnings (exit 0):
  - the English page changed since it was translated (source_hash differs);
    re-translate, then run with --stamp
  - any page or section (articles, series, Library, everything under
    content/ except drafts) that has no Spanish version yet

Usage:
  python3 scripts/check_translations.py            check everything
  python3 scripts/check_translations.py --stamp    record the current English
                                                   hash in every Spanish page
  python3 scripts/check_translations.py --stamp FILE...
"""

import hashlib
import pathlib
import re
import sys
import tomllib

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"

FENCE = re.compile(r"^\s*(```|~~~)", re.M)
SHORTCODE = re.compile(r"\{\{|\{%")
# Second-person "tú" forms that Argentine Spanish (voseo) never uses, plus
# vosotros. Kept to unambiguous verb forms so ordinary text never trips it.
TU_FORMS = re.compile(
    r"\b(tienes|puedes|quieres|eres|sabes|haces|debes|necesitas|piensas|"
    r"crees|vienes|dices|vosotros|vosotras|os\s+(?:digo|cuento|dejo))\b",
    re.I,
)


def split(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("+++"):
        return {}, text, None
    end = text.index("+++", 3)
    raw = text[3:end]
    try:
        front = tomllib.loads(raw)
        err = None
    except tomllib.TOMLDecodeError as exc:
        front, err = {}, str(exc)
    return front, text[end + 3:], err


def body_hash(path):
    _, body, _ = split(path)
    return hashlib.sha256(body.encode("utf-8")).hexdigest()[:16]


def english_for(es_path):
    return es_path.with_name(es_path.name.replace(".es.md", ".md"))


def stamp(paths):
    for es in paths:
        en = english_for(es)
        if not en.exists():
            print(f"skip {es}: no English original")
            continue
        text = es.read_text(encoding="utf-8")
        h = body_hash(en)
        if re.search(r'(?m)^source_hash\s*=', text):
            text = re.sub(r'(?m)^source_hash\s*=.*$', f'source_hash = "{h}"', text)
        elif re.search(r"(?m)^\[extra\]\s*$", text):
            text = re.sub(r"(?m)^\[extra\]\s*$", f'[extra]\nsource_hash = "{h}"', text, count=1)
        else:
            end = text.index("+++", 3)
            text = text[:end].rstrip("\n") + f'\n\n[extra]\nsource_hash = "{h}"\n' + text[end:]
        es.write_text(text, encoding="utf-8")
        print(f"stamped {es.relative_to(ROOT)} ({h})")


DATA = ROOT / "data"
# Human-readable fields in data/*.toml and the Spanish sibling each one needs.
# `title` only counts on group headings and at the top level: item titles are
# names of works and stay in the original.
DATA_FIELDS = ("description", "category", "label")


def check_keywords():
    """Every keyword used in English needs a Spanish name for the topic pages."""
    cfg = tomllib.loads((ROOT / "config.toml").read_text(encoding="utf-8"))
    names = cfg.get("extra", {}).get("keyword_display_es", {})
    errors = []
    for p in sorted(CONTENT.rglob("*.md")):
        if p.name.endswith(".es.md") or "drafts" in p.relative_to(CONTENT).parts:
            continue
        front, _, err = split(p)
        for kw in ([] if err else front.get("taxonomies", {}).get("keywords", [])):
            if kw not in names and not kw[:1].isupper():  # proper names read the same
                errors.append(f"{p.relative_to(ROOT)}: keyword {kw!r} has no Spanish name in [extra.keyword_display_es]")
    return errors


def check_data():
    errors = []
    for path in sorted(DATA.glob("*.toml")):
        rel = path.relative_to(ROOT)
        try:
            data = tomllib.loads(path.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError as exc:
            errors.append(f"{rel}: does not parse: {exc}")
            continue

        def need(table, where, keys):
            for key in keys:
                if key in table and isinstance(table[key], str) and table[key].strip():
                    es = table.get(key + "_es")
                    if not es:
                        errors.append(f"{rel}: {where} has {key} but no {key}_es")
                    elif "—" in es:
                        errors.append(f"{rel}: {where} {key}_es contains an em dash")
                    elif TU_FORMS.search(es):
                        errors.append(f"{rel}: {where} {key}_es is not Argentine Spanish (use voseo)")

        need(data, "top level", ("title",) + DATA_FIELDS)
        for i, group in enumerate(data.get("sections", [])):
            need(group, f"section {group.get('title', i)!r}", ("title",) + DATA_FIELDS)
            for item in group.get("items", []):
                need(item, f"item {item.get('title', '?')!r}", DATA_FIELDS)
        for item in data.get("sim", []):
            need(item, f"sim {item.get('title', '?')!r}", DATA_FIELDS)
    return errors


def check():
    errors, warnings = [], []
    files = sorted(CONTENT.rglob("*.es.md"))
    for es in files:
        rel = es.relative_to(ROOT)
        en = english_for(es)
        if not en.exists():
            errors.append(f"{rel}: no English original ({en.name})")
            continue
        es_front, es_body, es_err = split(es)
        en_front, en_body, en_err = split(en)
        if es_err:
            errors.append(f"{rel}: frontmatter does not parse: {es_err}")
            continue
        if en_err:
            continue  # the English file's own problem; zola check reports it

        for key in ("slug", "date"):
            if key in en_front and str(es_front.get(key)) != str(en_front.get(key)):
                errors.append(f"{rel}: {key} differs from the English page")
        en_kw = en_front.get("taxonomies", {}).get("keywords", [])
        if en_kw != es_front.get("taxonomies", {}).get("keywords", []):
            errors.append(f"{rel}: keywords differ from the English page (copy [taxonomies] as is)")
        en_x, es_x = en_front.get("extra", {}), es_front.get("extra", {})
        if en_x.get("header_image") != es_x.get("header_image"):
            errors.append(f"{rel}: header_image differs from the English page")

        if len(FENCE.findall(es_body)) != len(FENCE.findall(en_body)):
            errors.append(f"{rel}: code fence count differs from the English page")
        if len(SHORTCODE.findall(es_body)) != len(SHORTCODE.findall(en_body)):
            errors.append(f"{rel}: shortcode count differs from the English page")
        if ("<!-- more -->" in en_body) != ("<!-- more -->" in es_body):
            errors.append(f"{rel}: <!-- more --> missing or extra")

        prose = FENCE.split(es_body)[0::3]  # outside code fences only
        prose = "".join(prose) + " ".join(str(v) for v in (es_front.get("title"), es_front.get("description")) if v)
        if "—" in prose:
            errors.append(f"{rel}: contains an em dash")
        m = TU_FORMS.search(prose)
        if m:
            errors.append(f"{rel}: '{m.group(0)}' is not Argentine Spanish (use voseo)")

        recorded = es_x.get("source_hash")
        if not recorded:
            errors.append(f"{rel}: no source_hash; run scripts/check_translations.py --stamp {rel}")
        elif recorded != body_hash(en):
            warnings.append(f"{rel}: English original changed since translation; re-translate, then --stamp")

    untranslated = [
        p for p in sorted(CONTENT.rglob("*.md"))
        if not p.name.endswith(".es.md")
        and "drafts" not in p.relative_to(CONTENT).parts
        and not p.with_name(p.name.replace(".md", ".es.md")).exists()
        and "translation_url" not in p.read_text(encoding="utf-8")
    ]
    for p in untranslated:
        warnings.append(f"{p.relative_to(ROOT)}: no Spanish version")

    errors += check_data()
    errors += check_keywords()

    for w in warnings:
        print(f"warning: {w}")
    for e in errors:
        print(f"error: {e}")
    print(f"{len(files)} Spanish files checked; {len(untranslated)} pages without a Spanish version")
    return 1 if errors else 0


if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "--stamp":
        targets = [pathlib.Path(a).resolve() for a in args[1:]] or sorted(CONTENT.rglob("*.es.md"))
        stamp(targets)
        sys.exit(0)
    sys.exit(check())
