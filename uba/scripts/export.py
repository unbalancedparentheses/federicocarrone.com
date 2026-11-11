"""Write licenciatura.json, the data the site's Zola pages read (copied to data/ by run.py).

Usage: export.py WORKDIR VERSION. Reads model.json (parse.py) and en.json
(uba/source/translations-en.json, Spanish plain text to English) from WORKDIR and renders
the courses, plan sections 1 to 12 as plain HTML and the course-map layout in both languages.
"""
import html
import json
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
VERSION = sys.argv[2]
M = json.loads((D / "model.json").read_text())
EN = json.loads((D / "en.json").read_text())
courses = M["courses"]
order = list(courses)  # I-1..I-3, 1..39 in document order
esc = lambda x: html.escape(x, quote=False)


def plain(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", x))).strip()


def en(es):
    return EN[plain(es)]


def es_html(x):
    x = x.replace("<b>", "<strong>").replace("</b>", "</strong>")
    return x.replace("2272 (DOS MIL", "2.272 (DOS MIL")


# Interface text of the plan sections that the docx does not carry (headings, table headers).
SEC_TITLES = {
    "es": ["1. Fundamentación", "2. Denominación de la carrera y del título que se otorga", "3. Modalidad de enseñanza",
           "4. Perfil del/de la graduado/a", "5. Alcances del título", "6. Condiciones y requisitos de ingreso",
           "7. Duración de la carrera en años", "8. Estructura curricular", "9. Requisitos a cumplir para la obtención del título",
           "10. Contenidos mínimos", "11. Ciclo lectivo a partir del cual tendrá vigencia", "12. Equivalencias con el Ciclo Básico Común"],
    "en": ["1. Rationale", "2. Program and award title", "3. Mode of instruction", "4. Graduate profile", "5. Scope of the degree",
           "6. Admission requirements", "7. Program duration", "8. Curriculum structure", "9. Graduation requirements",
           "10. Required syllabus content", "11. Effective date", "12. Equivalences with the Ciclo Básico Común"],
}
UI = {
    "es": {"tables": "Caja curricular", "intro_course": "Curso Introductorio Intensivo", "intro": "Curso Introductorio",
           "compulsory": "Obligatorio",
           "intro_head": ["N.º", "Módulo", "Carácter", "Duración", "Carga horaria total"],
           "term_head": ["N.º", "Asignatura", "Duración", "Horas semanales", "Horas totales", "Correlativas"],
           "term_note": "Carga horaria de interacción pedagógica en horas reloj. Todas las asignaturas son obligatorias.",
           "contents_intro": "Contenidos del Curso Introductorio y de los 39 espacios curriculares, organizados por cuatrimestre."},
    "en": {"tables": "Curriculum tables", "intro_course": "Intensive Introductory Course", "intro": "Introductory Course",
           "compulsory": "Compulsory",
           "intro_head": ["No.", "Module", "Status", "Duration", "Total hours"],
           "term_head": ["No.", "Course", "Duration", "Weekly hours", "Total hours", "Prerequisites"],
           "term_note": "Instructional contact time is expressed in clock hours. All courses are compulsory.",
           "contents_intro": "Content of the Introductory Course and the 39 curricular units, organized by four-month term.",
           "cbc_head": ["Passed module of the Intensive Introductory Course", "Equivalent Ciclo Básico Común courses"]},
}
DUR = {
    "es": {"Intensivo": "Intensivo", "Cuatrimestral": "Cuatrimestral", "Bimestral": "Bimestral"},
    "en": {"Intensivo": "Intensive", "Cuatrimestral": "Full 4-month term", "Bimestral": "2 months"},
}
MAP_W, MAP_H = 2520, 1060

name = lambda c, l: c["name"] if l == "es" else en(c["name"])
term_hours = {}
for c in courses.values():
    term_hours[c["term"]] = term_hours.get(c["term"], 0) + int(c["hours"].split()[0])
assert sum(v for k, v in term_hours.items() if k) == 2128 and term_hours[0] == 144, term_hours


def term_title(t, l):
    return f"{t}.º cuatrimestre" if l == "es" else f"Term {t} · four months"


def render_blocks(blocks, l):
    out = []
    for b in blocks:
        t = b["t"]
        if t == "p":
            out.append(f"<p>{es_html(b['es']) if l == 'es' else esc(en(b['es']))}</p>")
        elif t in ("h3", "h4"):
            out.append(f"<h3>{esc(b['es'] if l == 'es' else en(b['es']))}</h3>")
        elif t in ("ul", "ol"):
            items = [es_html(i) if l == "es" else esc(en(i)) for i in b["items"]]
            out.append(f"<{t}>" + "".join(f"<li>{i}</li>" for i in items) + f"</{t}>")
        else:
            raise ValueError(t)
    return "".join(out)


def table(caption, head, rows, row_header=True):
    first = (lambda x: f'<th scope="row">{esc(x)}</th>') if row_header else (lambda x: f"<td>{esc(x)}</td>")
    thead = "<thead><tr>" + "".join(f'<th scope="col">{c}</th>' for c in head) + "</tr></thead>"
    body = "".join("<tr>" + first(r[0]) + "".join(f"<td>{esc(x)}</td>" for x in r[1:]) + "</tr>" for r in rows)
    return f"<table><caption>{caption}</caption>{thead}<tbody>{body}</tbody></table>"


def total(t):
    return f'<p class="total">Total: {term_hours[t]} h</p>'


def req_label(c, l):
    if c["requires"] == ["I-1", "I-2", "I-3"]:
        return UI[l]["intro"]
    return ", ".join(c["requires"])


def structure(blocks, l):
    """Section 8: the docx text up to 'Caja curricular', then the intro and term tables."""
    ui = UI[l]
    cut = next(i for i, b in enumerate(blocks) if b["t"] == "h3" and b["es"] == "Caja curricular")
    rest = blocks[cut + 1:]
    i = next(i for i, b in enumerate(rest) if b["t"] != "p")
    intro_rows = [[k, name(courses[k], l), ui["compulsory"], DUR[l]["Intensivo"], courses[k]["hours"]] for k in order if courses[k]["term"] == 0]
    out = (render_blocks(blocks[:cut], l) + f"<h3>{ui['tables']}</h3>" + render_blocks(rest[:i], l)
           + f"<h4>{ui['intro_course']}</h4>" + table(ui["tables"], ui["intro_head"], intro_rows) + total(0)
           + render_blocks([b for b in rest[i:] if b["t"] == "p"], l))
    for t in range(1, 9):
        rows = [[k, name(c, l), DUR[l][c["duration"]], c["weekly"], c["hours"], req_label(c, l)]
                for k, c in courses.items() if c["term"] == t]
        out += f"<h4>{term_title(t, l)}</h4><p>{ui['term_note']}</p>" + table(term_title(t, l), ui["term_head"], rows) + total(t)
    return out


def contents(k, l):
    return [es_html(p) if l == "es" else esc(en(p)) for p in M["contents"][k]]


def contents_html(l):
    """Section 10: the minimum contents of every course, by term."""
    out = f"<p>{UI[l]['contents_intro']}</p>"
    for t in range(9):
        out += f"<h3>{UI[l]['intro'] if t == 0 else term_title(t, l)}</h3>"
        for k, c in courses.items():
            if c["term"] == t:
                out += f"<h4>{esc(name(c, l) if t == 0 else f'{k}. {name(c, l)}')}</h4>" + "".join(f"<p>{p}</p>" for p in contents(k, l))
    return out


def equivalences(blocks, l):
    """Section 12: the CBC equivalence table between the docx paragraphs."""
    tb = next(b for b in blocks if b["t"] == "table")
    head, *rows = tb["rows"]
    if l == "es":
        rows = [[r[0], r[1]] for r in rows]
    else:
        head = UI[l]["cbc_head"]
        rows = [[en(r[0]), r[1]] for r in rows]
    ps = [b for b in blocks if b["t"] == "p"]
    return render_blocks(ps[:1], l) + table(SEC_TITLES[l][11], head, rows, row_header=False) + render_blocks(ps[1:], l)


def sections(l):
    secs = {s["num"]: s["blocks"] for s in M["sections"]}
    out = []
    for n in range(1, 13):
        body = {8: structure, 10: lambda b, l: contents_html(l), 12: equivalences}.get(n, render_blocks)(secs[n], l)
        out.append({"id": f"section-{n}", "title": SEC_TITLES[l][n - 1], "html": body})
    return out


def map_layout():
    """Node positions {id: (left, top)} and edges [(from, to, path d)] of the course map."""
    x = lambda t: 24 + 278 * t
    pos = {}
    for t in range(9):
        for i, k in enumerate(k for k in order if courses[k]["term"] == t):
            pos[k] = (x(t), 255 + 155 * i)
    edges = [(r, k) for k in order for r in courses[k]["requires"]]
    out = []
    for i, (a, b) in enumerate(edges):
        ax, ay = pos[a]
        bx, by = pos[b]
        lane = 65 + 2.5 * (i % 65)
        out.append((a, b, f"M{ax + 230} {ay + 64} H{ax + 244} V{lane:.1f} H{bx - 14} V{by + 64} H{bx}"))
    return pos, out


pos, edges = map_layout()
intro = term_hours[0]
regular = sum(v for k, v in term_hours.items() if k)
data = {
    "version": VERSION,
    "totals": {"intro_hours": intro, "regular_hours": regular, "total_hours": intro + regular},
    "terms": [{"term": t, "year": (t + 1) // 2, "hours": term_hours[t],
               "title_es": "Curso Introductorio Intensivo" if t == 0 else f"{t}.º cuatrimestre",
               "title_en": "Intensive Introductory Course" if t == 0 else f"Term {t}"} for t in range(9)],
    "courses": [{"id": k, "term": c["term"], "name_es": c["name"], "name_en": en(c["name"]),
                 "duration_es": DUR["es"][c["duration"]], "duration_en": DUR["en"][c["duration"]],
                 "weekly": c["weekly"], "hours": c["hours"], "requires": c["requires"],
                 "contents_es": contents(k, "es"), "contents_en": contents(k, "en")} for k, c in courses.items()],
    "plan": {"es": sections("es"), "en": sections("en")},
    "map": {"width": MAP_W, "height": MAP_H,
            "columns": [{"left": 24 + 278 * t, "label_es": f"Cuatrimestre {t}" if t else "Introductorio",
                         "label_en": f"Term {t}" if t else "Introductory", "year": (t + 1) // 2} for t in range(9)],
            "nodes": [{"id": k, "left": pos[k][0], "top": pos[k][1]} for k in order],
            "edges": [{"from": a, "to": b, "d": d} for a, b, d in edges]},
}
(D / "licenciatura.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
print("wrote licenciatura.json")
