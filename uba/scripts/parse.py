"""Parse the new plan (pandoc HTML of the docx) into model.json.

Reuses the old English text wherever a Spanish block is unchanged, by aligning
old ES/EN blocks section by section in the bundled plan page.
"""
import html
import json
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
src = (D / "plan-new.html").read_text()
old = (D / "bundle-plan.html").read_text()


def clean(x):
    x = re.sub(r"\s+", " ", x).strip()
    x = x.replace("<strong>", "<b>").replace("</strong>", "</b>")
    return x


def plain(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", x))).strip()


# ---- old ES -> EN dictionary --------------------------------------------
es_part = old[old.index('id="version-es"'):old.index('id="version-en"')]
en_part = old[old.index('id="version-en"'):]


def blocks_by_section(part):
    out = {}
    for m in re.finditer(r'<section id="(?:es|en)-([^"]+)"[^>]*>(.*?)</section>', part, re.S):
        out[m[1]] = [plain(b) for b in re.findall(r"<(?:p|h3|li|td|th)\b[^>]*>(.*?)</(?:p|h3|li|td|th)>", m[2], re.S)]
    return out


E, N = blocks_by_section(es_part), blocks_by_section(en_part)
es2en = {}
for k in E:
    for a, b in zip(E[k], N[k]):
        es2en.setdefault(a, b)
        es2en.setdefault(a.rstrip("."), b.rstrip("."))

old_map = {}
for lang, part in (("es", es_part), ("en", en_part)):
    j = re.search(r'<script type="application/json" class="map-data">(.*?)</script>', part, re.S)[1]
    old_map[lang] = json.loads(j)
name_en = {a["name"]: b["name"] for a, b in zip(old_map["es"], old_map["en"])}

# ---- walk the docx blocks ------------------------------------------------
tokens = re.findall(r"<(p|ul|ol|table)\b[^>]*>(.*?)</\1>", src, re.S)
sections = []  # {num, title, blocks}
cur = None
courses = {}
contents = {}
mode = None
term = 0
contents_target = None

for tag, body in tokens:
    text = clean(body)
    pt = plain(body)
    m = re.fullmatch(r"(?:<b>\s*)?(\d+)\.\s*(?:</b>\s*<b>)?\s*([A-ZÁÉÍÓÚÑ ,/().-]{6,})\s*(?:</b>)?", text)
    if tag == "p" and m and pt.upper() == pt:
        cur = {"num": int(m[1]), "blocks": []}
        sections.append(cur)
        mode = "contents" if cur["num"] == 10 else None
        continue
    if cur is None:
        continue  # document title lines
    if tag == "table":
        rows = []
        for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", body, re.S):
            rows.append([plain(c) for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", tr, re.S)])
        cur["blocks"].append({"t": "table", "rows": rows, "term": term})
        if rows[0][0] == "N.º" and rows[0][1] == "Asignatura":
            for r in rows[1:]:
                if not r[0].isdigit():
                    continue
                req = r[6]
                requires = ["I-1", "I-2", "I-3"] if req == "Curso Introductorio" else [x.strip() for x in req.split(",") if x.strip() not in ("", "—")]
                courses[r[0]] = {"id": r[0], "name": r[1].replace("–", "-"), "term": term, "duration": r[3], "weekly": r[4], "hours": r[5], "requires": requires}
        elif rows[0][1] == "Módulo":
            for r in rows[1:]:
                if r[0].startswith("I-"):
                    courses[r[0]] = {"id": r[0], "name": r[1], "term": 0, "duration": r[3], "weekly": None, "hours": r[4], "requires": []}
        continue
    if tag in ("ul", "ol"):
        items = [clean(i) for i in re.findall(r"<li>(.*?)</li>", body, re.S)]
        items = [re.sub(r"^<p>|</p>$", "", i).strip() for i in items]
        cur["blocks"].append({"t": tag, "items": items})
        continue
    # paragraphs
    mt = re.fullmatch(r"<b>(\d)\.º cuatrimestre</b>", text) or re.fullmatch(r"<em>(\d)\.º cuatrimestre</em>", text)
    if mt:
        term = int(mt[1])
        cur["blocks"].append({"t": "term", "term": term})
        continue
    if re.fullmatch(r"<b>\d AÑO</b>", text):
        continue
    if text in ("<b>Curso Introductorio Intensivo</b>", "<em>Curso Introductorio</em>"):
        term = 0
        cur["blocks"].append({"t": "term", "term": 0})
        continue
    if mode == "contents":
        mc = re.fullmatch(r"<b>(?:(\d+)\. )?(.+?)</b>", text)
        if mc:
            name = plain(mc[2])
            cid = mc[1] or next(k for k, v in courses.items() if v["name"] == name)
            contents_target = cid
            continue
        if contents_target:
            contents.setdefault(contents_target, []).append(text)
            continue
    if re.fullmatch(r"<em>[^<]+</em>", text) and len(pt) < 60:
        cur["blocks"].append({"t": "h3", "es": pt})
        continue
    if re.fullmatch(r"<b>[^<]+</b>", text):
        cur["blocks"].append({"t": "h4", "es": pt.rstrip(".")})
        continue
    if re.fullmatch(r"<em>[^<]+</em>", text):
        text = pt
    cur["blocks"].append({"t": "p", "es": text})

# ---- attach English where unchanged --------------------------------------
todo = []


def en_for(es):
    p = plain(es)
    return es2en.get(p) or es2en.get(p.rstrip("."))


for s in sections:
    for b in s["blocks"]:
        if b["t"] in ("p", "h3", "h4"):
            b["en"] = en_for(b["es"])
            if not b["en"]:
                todo.append(b["es"])
        elif b["t"] in ("ul", "ol"):
            b["en"] = [en_for(i) for i in b["items"]]
            todo += [i for i, e in zip(b["items"], b["en"]) if not e]

for c in courses.values():
    c["name_en"] = name_en.get(c["name"])
    if not c["name_en"]:
        todo.append(c["name"])
contents_en = {}
for cid, ps in contents.items():
    contents_en[cid] = [en_for(p) for p in ps]
    todo += [p for p, e in zip(ps, contents_en[cid]) if not e]

model = {"sections": sections, "courses": courses, "contents": contents, "contents_en": contents_en}
(D / "model.json").write_text(json.dumps(model, ensure_ascii=False, indent=1))
seen = []
for t in todo:
    if t not in seen:
        seen.append(t)
(D / "todo.json").write_text(json.dumps(seen, ensure_ascii=False, indent=1))
print("sections", [s["num"] for s in sections], "courses", len(courses), "contents", len(contents))
print("to translate:", len(seen), "blocks,", sum(len(plain(t).split()) for t in seen), "words")
