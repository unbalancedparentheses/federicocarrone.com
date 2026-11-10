"""Rebuild the UBA plan page and landing pages from model.json + en.json.

Writes new-plan.html, new-doc-es.html, new-doc-en.html next to the inputs.
"""
import html
import json
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
M = json.loads((D / "model.json").read_text())
todo = json.loads((D / "todo.json").read_text())
en_new = json.loads((D / "en.json").read_text())
assert len(todo) == len(en_new)
plan = (D / "bundle-plan.html").read_text()
docs = {l: (D / f"bundle-doc-{l}.html").read_text() for l in ("es", "en")}


def plain(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", x))).strip()


TR = {plain(es): en for es, en in zip(todo, en_new)}
esc = lambda x: html.escape(x, quote=False)


def es_html(x):
    x = x.replace("<b>", "<strong>").replace("</b>", "</strong>")
    return x.replace("2272 (DOS MIL", "2.272 (DOS MIL")


def en_text(es, attached):
    return attached or TR[plain(es)]


def fix_en_name(x):
    return x.replace("Complex Systems and Decision-Making", "Complex Systems").replace("Complex Systems and<br>Decision-Making", "Complex Systems")


courses = M["courses"]
order = list(courses)  # I-1..I-3, 1..39 in document order
for cid, c in courses.items():
    if not c["name_en"]:
        c["name_en"] = TR[c["name"]]
    c["contents_en"] = [en_text(es, en) for es, en in zip(M["contents"][cid], M["contents_en"][cid])]

DUR = {
    "es": {"Intensivo": "Intensivo", "Cuatrimestral": "Cuatrimestral", "Bimestral": "Bimestral"},
    "en": {"Intensivo": "Intensive", "Cuatrimestral": "Full 4-month term", "Bimestral": "2 months"},
}
name = lambda c, l: c["name"] if l == "es" else c["name_en"]
term_hours = {}
for c in courses.values():
    term_hours[c["term"]] = term_hours.get(c["term"], 0) + int(c["hours"].split()[0])
assert sum(v for k, v in term_hours.items() if k) == 2128 and term_hours[0] == 144, term_hours

ORD = {1: "1.º", 2: "2.º", 3: "3.º", 4: "4.º", 5: "5.º", 6: "6.º", 7: "7.º", 8: "8.º"}


def term_title(t, l):
    return f"{ORD[t]} cuatrimestre" if l == "es" else f"Term {t} · four months"


# ---------------------------------------------------------------- plan page
def old_section(l, sid):
    m = re.search(rf'<section id="{l}-{sid}" data-section="{sid}">(.*?)</section>', plan, re.S)
    return m[1]


def section(l, sid, h2, inner):
    return f'<section id="{l}-{sid}" data-section="{sid}"><h2>{h2}</h2>{inner}</section>'


SEC_TITLES = {}
for l in ("es", "en"):
    for n in range(1, 12):
        sid = {9: "plan-32", 10: "plan-33", 11: "plan-85"}.get(n, f"plan-{n}")
        SEC_TITLES[(l, n)] = re.match(r"<h2>(.*?)</h2>", old_section(l, sid))[1]
SEC_TITLES[("es", 12)] = "12. Equivalencias con el Ciclo Básico Común"
SEC_TITLES[("en", 12)] = "12. Equivalences with the Ciclo Básico Común"


def render_blocks(blocks, l):
    out = []
    for b in blocks:
        t = b["t"]
        if t == "p":
            out.append(f"<p>{es_html(b['es']) if l == 'es' else esc(fix_en_name(en_text(b['es'], b['en'])))}</p>")
        elif t in ("h3", "h4"):
            txt = b["es"] if l == "es" else en_text(b["es"], b["en"])
            out.append(f"<h3>{esc(txt)}</h3>")
        elif t in ("ul", "ol"):
            items = b["items"] if l == "es" else [en_text(i, e) for i, e in zip(b["items"], b["en"])]
            items = [es_html(i) if l == "es" else esc(fix_en_name(i)) for i in items]
            out.append(f"<{t}>" + "".join(f"<li>{i}</li>" for i in items) + f"</{t}>")
        else:
            raise ValueError(t)
    return "".join(out)


def table(l, label, head_html, rows, row_header=True):
    hint = "Deslizá horizontalmente para ver todas las columnas." if l == "es" else "Scroll horizontally to see all columns."
    first = (lambda x: f'<th scope="row">{esc(x)}</th>') if row_header else (lambda x: f"<td>{esc(x)}</td>")
    body = "".join("<tr>" + first(r[0]) + "".join(f"<td>{esc(x)}</td>" for x in r[1:]) + "</tr>" for r in rows)
    return (f'<p class="table-hint">{hint}</p><div class="table-scroll" tabindex="0" role="region" aria-label="{label}">'
            f'<table><caption class="sr-only">{label}</caption>{head_html}<tbody>{body}</tbody></table></div>')


def thead(cols):
    return "<thead><tr>" + "".join(f'<th scope="col">{c}</th>' for c in cols) + "</tr></thead>"


def req_label(c, l):
    if c["requires"] == ["I-1", "I-2", "I-3"]:
        return "Curso Introductorio" if l == "es" else "Introductory Course"
    return ", ".join(c["requires"])


MAP_W, MAP_H = 2520, 1060


def map_layout():
    """Node positions {id: (left, top)} and edges [(from, to, path d)] of the course map."""
    x = lambda t: 24 + 278 * t
    pos = {}
    for t in range(9):
        ids = [k for k in order if courses[k]["term"] == t]
        for i, k in enumerate(ids):
            pos[k] = (x(t), 255 + 155 * i)
    edges = []
    for k in order:
        for r in courses[k]["requires"]:
            edges.append((r, k))
    out = []
    for i, (a, b) in enumerate(edges):
        ax, ay = pos[a]
        bx, by = pos[b]
        lane = 65 + 2.5 * (i % 65)
        out.append((a, b, f"M{ax + 230} {ay + 64} H{ax + 244} V{lane:.1f} H{bx - 14} V{by + 64} H{bx}"))
    return pos, out


def course_map(l):
    old = old_section(l, "course-map")
    head = old[:old.index('<div class="map-toolbar">')]
    labels = re.search(r'data-labels="([^"]*)"', old)[1]
    toolbar = old[old.index('<div class="map-toolbar">'):old.index('<select class="map-select">')]
    after_select = old[old.index("</select>"):old.index('<div class="map-canvas"')]
    columns = re.findall(r'<div class="map-column".*?</div>', old)
    pos, edges = map_layout()
    paths = [f'<path class="map-edge" data-from="{a}" data-to="{b}" d="{d}" marker-end="url(#map-arrow-{l})"/>' for a, b, d in edges]
    nodes = []
    for k in order:
        c = courses[k]
        left, top = pos[k]
        nodes.append(f'<button type="button" class="map-node" data-course="{k}" aria-pressed="false" style="left:{left}px;top:{top}px">'
                     f'<span class="map-id">{k}</span><span class="map-name">{esc(name(c, l))}</span>'
                     f'<span class="map-meta">{c["hours"]} · {DUR[l][c["duration"]]}</span></button>')
    options = '<option value="">' + ("Todas las materias" if l == "es" else "All courses") + "</option>"
    options += "".join(f'<option value="{k}">{k} · {esc(name(courses[k], l))}</option>' for k in order)
    data = [{"id": k, "name": name(courses[k], l), "term": courses[k]["term"], "duration": DUR[l][courses[k]["duration"]],
             "hours": courses[k]["hours"], "weekly": courses[k]["weekly"], "requires": courses[k]["requires"]} for k in order]
    initial = json.loads(html.unescape(labels))["initial"]
    svg_head = re.search(r'<svg viewBox.*?</defs>', old, re.S)[0]
    canvas = (f'<div class="map-canvas" style="width:{MAP_W}px;height:{MAP_H}px">{svg_head}{"".join(paths)}</svg>'
              + "".join(columns) + "".join(nodes) + "</div>")
    tail = (f'</div></div><div class="map-detail" aria-live="polite">{esc(initial)}</div>'
            f'<script type="application/json" class="map-data">{json.dumps(data, ensure_ascii=False)}</script></div>')
    inner = head + toolbar + f'<select class="map-select">{options}' + after_select + canvas + tail
    return f'<section id="{l}-course-map" data-section="course-map">{inner}</section>'


def plan_sections(l):
    secs = {s["num"]: s for s in M["sections"]}
    out = []
    for n in range(1, 8):
        out.append(section(l, f"plan-{n}", SEC_TITLES[(l, n)], render_blocks(secs[n]["blocks"], l)))
    b8 = secs[8]["blocks"]
    cut = next(i for i, b in enumerate(b8) if b["t"] == "h3" and b["es"] == "Caja curricular")
    out.append(section(l, "plan-8", SEC_TITLES[(l, 8)], render_blocks(b8[:cut], l)))
    out.append(course_map(l))
    # Caja curricular: intro paragraphs, intro table, then one section per term
    rest = b8[cut + 1:]
    intro_ps = []
    note = None
    i = 0
    while rest[i]["t"] == "p":
        intro_ps.append(rest[i]); i += 1
    old22 = old_section(l, "plan-22")
    cap = re.search(r'aria-label="([^"]+)"', old22)[1]
    h_intro = re.search(r"<thead>.*?</thead>", old22)[0]
    old24 = old_section(l, "plan-24")
    h_term = re.search(r"<thead>.*?</thead>", old24)[0]
    term_note = re.search(r"</h2><p>(.*?)</p>", old24)[1]
    intro_rows = [[k, name(courses[k], l), "Obligatorio" if l == "es" else "Compulsory", DUR[l]["Intensivo"], courses[k]["hours"]] for k in order if courses[k]["term"] == 0]
    after = [b for b in rest[i:] if b["t"] == "p"]
    note_html = render_blocks(after, l)
    title22 = re.match(r"<h2>(.*?)</h2>", old22)[1]
    sub = "Curso Introductorio Intensivo" if l == "es" else "Intensive Introductory Course"
    out.append(section(l, "plan-22", title22, render_blocks(intro_ps, l) + f"<h3>{sub}</h3>" + table(l, cap, h_intro, intro_rows)
                       + f'<p class="total">Total: {term_hours[0]} h</p>' + note_html))
    for t in range(1, 9):
        rows = [[k, name(courses[k], l), DUR[l][courses[k]["duration"]], courses[k]["weekly"], courses[k]["hours"], req_label(courses[k], l)]
                for k in order if courses[k]["term"] == t]
        out.append(section(l, f"plan-{23 + t}", term_title(t, l), f"<p>{term_note}</p>" + table(l, term_title(t, l), h_term, rows)
                           + f'<p class="total">Total: {term_hours[t]} h</p>'))
    out.append(section(l, "plan-32", SEC_TITLES[(l, 9)], render_blocks(secs[9]["blocks"], l)))
    old33 = old_section(l, "plan-33")
    out.append(section(l, "plan-33", SEC_TITLES[(l, 10)], re.search(r"</h2>(<p>.*?</p>)", old33)[1]))
    ids = {0: "plan-34", 1: "plan-38", 2: "plan-44", 3: "plan-50", 4: "plan-56", 5: "plan-62", 6: "plan-68", 7: "plan-74", 8: "plan-79"}
    for t, sid in ids.items():
        title = ("Curso Introductorio" if l == "es" else "Introductory Course") if t == 0 else term_title(t, l)
        inner = ""
        for k in order:
            c = courses[k]
            if c["term"] != t:
                continue
            h = name(c, l) if t == 0 else f"{k}. {name(c, l)}"
            ps = M["contents"][k] if l == "es" else c["contents_en"]
            inner += f"<h3>{esc(h)}</h3>" + "".join(f"<p>{es_html(p) if l == 'es' else esc(p)}</p>" for p in ps)
        out.append(section(l, sid, title, inner))
    out.append(section(l, "plan-85", SEC_TITLES[(l, 11)], render_blocks(secs[11]["blocks"], l)))
    b12 = secs[12]["blocks"]
    tb = next(b for b in b12 if b["t"] == "table")
    rows = tb["rows"][1:]
    if l == "es":
        h = thead(tb["rows"][0])
        rows = [[r[0], r[1]] for r in rows]
    else:
        h = thead(["Passed module of the Intensive Introductory Course", "Equivalent Ciclo Básico Común courses"])
        rows = [[next(c["name_en"] for c in courses.values() if c["name"] == r[0]), r[1]] for r in rows]
    ps = [b for b in b12 if b["t"] == "p"]
    lab = SEC_TITLES[(l, 12)]
    out.append(section(l, "plan-86", lab, render_blocks(ps[:1], l) + table(l, lab, h, rows, row_header=False) + render_blocks(ps[1:], l)))
    return "".join(out)


def replace_once(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:80])
    return s.replace(a, b)


new_plan = plan
for l in ("es", "en"):
    a = new_plan.index(f'<section id="{l}-plan-1"')
    b = new_plan.index(f'<section id="{l}-referencia"')
    new_plan = new_plan[:a] + plan_sections(l) + new_plan[b:]

RECORRIDO = [
    ("Probabilidad, dinámica, optimización, aprendizaje automático y teoría de la decisión.",
     "Física, probabilidad, sistemas dinámicos y complejos, optimización, sistemas computacionales, teoría de la decisión, epistemología y ética."),
    ("Inteligencia artificial, sistemas computacionales, control, verificación y economía política.",
     "Aprendizaje automático, inteligencia artificial, diseño de producto, control, verificación, economía política, diseño institucional y geopolítica."),
    ("Investigación, finanzas, producto, cultura y juicio.",
     "Inferencia causal y diseño experimental, teoría de juegos, negociación, finanzas, cultura, juicio y creación."),
    ("Probability, dynamics, optimization, machine learning and decision theory.",
     "Physics, probability, dynamical and complex systems, optimization, computational systems, decision theory, epistemology and ethics."),
    ("Artificial intelligence, computational systems, control, verification and political economy.",
     "Machine learning, artificial intelligence, product design, control, verification, political economy, institutional design and geopolitics."),
    ("Research, finance, product, culture and judgment.",
     "Causal inference and experimental design, game theory, negotiation, finance, culture, judgment and creation."),
    ("Plan de Estudios de Licenciatura en Sistemas Complejos. Versión de trabajo del 1 de noviembre de 2026, con fundamentación sobre estrategia, inteligencia artificial, ejecución y creación de empresas e instituciones.",
     "Plan de Estudios de Licenciatura en Sistemas Complejos. Versión de trabajo del 2 de noviembre de 2026, con fundamentación sobre complejidad, decisión, construcción y responsabilidad."),
    ("Curriculum for the Bachelor's in Complex Systems and Decision-Making. Working version dated November 1, 2026, with a rationale addressing strategy, artificial intelligence, execution and the creation of businesses and institutions.",
     "Curriculum for the Bachelor's in Complex Systems. Working version dated November 2, 2026, with a rationale addressing complexity, decision-making, construction and responsibility."),
]
PLAN_FIXES = [
    (" Las ventas no son una condición universal de aprobación.", ""),
    (" Sales are not a universal requirement for passing.", ""),
    ("Las modalidades tienen exigencias equivalentes", "Las tres modalidades tienen exigencias equivalentes"),
    ("The pathways require equivalent", "All three pathways require equivalent"),
    ("Iniciativa emprendedora o institucional</th>", "Iniciativa emprendedora e institucional</th>"),
    ("Entrepreneurial or institutional initiative</th>", "Entrepreneurial and institutional initiative</th>"),
    ("reproduce el contenido del documento vigente.", "reproduce el contenido de la versión de trabajo del 2 de noviembre de 2026."),
    ("presents an English translation of the current document.", "presents an English translation of the working version dated November 2, 2026."),
    ("Los módulos introductorios se identifican como I-1, I-2 e I-3.", "Los módulos introductorios se identifican como I-1, I-2 e I-3; en las tablas figuran juntos como Curso Introductorio."),
    ("Introductory modules are identified as I-1, I-2 and I-3.", "Introductory modules are identified as I-1, I-2 and I-3; the tables list them together as Introductory Course."),
]
for a, b in RECORRIDO + PLAN_FIXES:
    new_plan = replace_once(new_plan, a, b)

# English course names: no article in Workshop V, and a comma that separates the two halves of course 31.
EN_NAMES = [("A Critical System under Constraints", "Critical System under Constraints"),
            ("Statistical and Causal Inference and Experimental Design", "Statistical and Causal Inference, and Experimental Design")]
for a, b in EN_NAMES:
    new_plan = new_plan.replace(a, b)
new_plan = fix_en_name(new_plan)
(D / "new-plan.html").write_text(new_plan)


# ------------------------------------------------------------- landing pages
def catalog(l, old):
    a = old.index('<div class="term-group">')
    b = old.index('<div class="document-actions">')
    i = old.index('id="subject-I-1"')
    dts = re.findall(r"<dt>([^<]*)</dt>", old[a:b])
    tot, req = dts[0], dts[1]
    weekly = next(d for d in dts if d not in (tot, req))
    h4 = re.search(r"<h4>([^<]*)</h4>", old[a:b])[1]
    none = re.search(r'<div class="requirements"><dt>[^<]*</dt><dd>([^<]*)</dd>', old[i:])[1]
    out = []
    for t in range(9):
        if t == 0:
            title = "Curso introductorio intensivo" if l == "es" else "Intensive introductory course"
            idattr = ""
        else:
            y = (t + 1) // 2
            title = f"Año {y} · {ORD[t]} cuatrimestre" if l == "es" else f"Year {y} · Term {t}"
            idattr = f' id="catalog-year-{y}"' if t % 2 else ""
        g = f'<div class="term-group"{idattr}><h3>{title}<small>{term_hours[t]} h</small></h3>'
        for k in order:
            c = courses[k]
            if c["term"] != t:
                continue
            reqs = "; ".join(esc(name(courses[r], l)) for r in c["requires"]) or none
            dl = f"<div><dt>{tot}</dt><dd>{c['hours']}</dd></div>"
            if c["weekly"]:
                dl += f"<div><dt>{weekly}</dt><dd>{c['weekly']}</dd></div>"
            dl += f'<div class="requirements"><dt>{req}</dt><dd>{reqs}</dd></div>'
            ps = M["contents"][k] if l == "es" else c["contents_en"]
            body = "".join(f"<p>{es_html(p) if l == 'es' else esc(p)}</p>" for p in ps)
            g += (f'<details class="subject" id="subject-{k}"><summary><span class="subject-name">{esc(name(c, l))}</span>'
                  f'<small>{DUR[l][c["duration"]]} · {c["hours"]}</small><b aria-hidden="true">+</b></summary>'
                  f'<div class="subject-body"><dl>{dl}</dl><h4>{h4}</h4>{body}</div></details>')
        out.append(g + "</div>")
    return old[:a] + "".join(out) + old[b:]


HINTS = {
    "es": ("Abrí una materia para consultar sus contenidos, horas y correlativas. Bimestral 1.º y 2.º indican el primer y segundo bimestre del cuatrimestre.",
           "Abrí una materia para consultar sus contenidos, horas y correlativas. Las materias bimestrales ocupan la mitad de un cuatrimestre."),
    "en": ("Open a course to see its syllabus, contact hours and prerequisites. Two-month courses occupy the first or second half of a four-month term.",
           "Open a course to see its syllabus, contact hours and prerequisites. Two-month courses take half of a four-month term."),
}
for l in ("es", "en"):
    s = catalog(l, docs[l])
    s = replace_once(s, *HINTS[l])
    if l == "en":
        s = fix_en_name(s)
        for a, b in EN_NAMES:
            s = s.replace(a, b)
    (D / f"new-doc-{l}.html").write_text(s)


# ------------------------------------------- resolved data for export.py (data/licenciatura.json)
def en_fix(x):
    for a, b in EN_NAMES:
        x = x.replace(a, b)
    return fix_en_name(x)


pos, edges = map_layout()
columns = {}
for l in ("es", "en"):
    old = old_section(l, "course-map")
    columns[l] = re.findall(r'<div class="map-column" style="left:(\d+)px">([^<]*)(?:<small>([^<]*)</small>)?</div>', old)
    assert len(columns[l]) == 9, columns[l]
resolved = {
    "term_hours": {str(k): v for k, v in sorted(term_hours.items())},
    "courses": [{"id": k, "term": courses[k]["term"], "name_es": courses[k]["name"], "name_en": en_fix(courses[k]["name_en"]),
                 "duration_es": DUR["es"][courses[k]["duration"]], "duration_en": DUR["en"][courses[k]["duration"]],
                 "weekly": courses[k]["weekly"], "hours": courses[k]["hours"], "requires": courses[k]["requires"],
                 "contents_es": [es_html(p) for p in M["contents"][k]], "contents_en": [en_fix(esc(p)) for p in courses[k]["contents_en"]]}
                for k in order],
    "map": {"width": MAP_W, "height": MAP_H,
            "columns": [{"left": int(a[0]), "label_es": a[1], "label_en": b[1], "small_es": a[2], "small_en": b[2]}
                        for a, b in zip(columns["es"], columns["en"])],
            "nodes": [{"id": k, "left": pos[k][0], "top": pos[k][1]} for k in order],
            "edges": [{"from": a, "to": b, "d": d} for a, b, d in edges]},
}
(D / "resolved.json").write_text(json.dumps(resolved, ensure_ascii=False, indent=1))
print("ok",{k: v for k, v in sorted(term_hours.items())})
