"""Parse the plan (pandoc HTML of the docx) into model.json and todo.json.

model.json holds the Spanish plan: sections with their blocks, the courses of the
curricular tables and the contents of each course. todo.json lists, in document order,
every Spanish passage that has no entry in translations-en.json (en.json in the work dir).
"""
import html
import json
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
src = (D / "plan-new.html").read_text()
EN = json.loads((D / "en.json").read_text())


def clean(x):
    x = re.sub(r"\s+", " ", x).strip()
    x = x.replace("<strong>", "<b>").replace("</strong>", "</b>")
    return x


def plain(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", x))).strip()


tokens = re.findall(r"<(p|ul|ol|table)\b[^>]*>(.*?)</\1>", src, re.S)
sections = []  # {num, blocks}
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


def passages():
    """Every Spanish passage that needs English, as plain text, in document order."""
    for s in sections:
        for b in s["blocks"]:
            if b["t"] in ("p", "h3", "h4"):
                yield plain(b["es"])
            elif b["t"] in ("ul", "ol"):
                yield from (plain(i) for i in b["items"])
            elif b["t"] == "table":
                yield from (courses[r[0]]["name"] for r in b["rows"][1:] if r[0] in courses)
        if s["num"] == 10:
            for ps in contents.values():
                yield from (plain(p) for p in ps)


found = list(dict.fromkeys(passages()))
todo = [p for p in found if p not in EN]
unused = set(EN) - set(found)
if unused:
    print(f"translations-en.json: {len(unused)} entries no longer in the docx:", *sorted(unused), sep="\n  ")
(D / "model.json").write_text(json.dumps({"sections": sections, "courses": courses, "contents": contents}, ensure_ascii=False, indent=1))
(D / "todo.json").write_text(json.dumps(todo, ensure_ascii=False, indent=1))
print("sections", [s["num"] for s in sections], "courses", len(courses), "contents", len(contents))
print("to translate:", len(todo), "passages,", sum(len(t.split()) for t in todo), "words")
