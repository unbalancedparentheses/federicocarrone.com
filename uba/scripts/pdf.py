"""Write plan.typ (Spanish plan de estudios) from model.json, styled like the old plan.pdf."""
import html
import json
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
M = json.loads((D / "model.json").read_text())
courses = M["courses"]
order = list(courses)


def t(x):
    """Typst-escape inline HTML text (b/em kept)."""
    x = x.replace("2272 (DOS MIL", "2.272 (DOS MIL")
    parts = re.split(r"(<b>|</b>|<em>|</em>)", x)
    out = []
    for p in parts:
        if p in ("<b>", "</b>"):
            out.append("*")
        elif p in ("<em>", "</em>"):
            out.append("_")
        else:
            p = html.unescape(re.sub(r"<[^>]+>", "", p))
            out.append(re.sub(r"([\\#*_`$<>@\[\]~/])", r"\\\1", p).replace("//", "\\/\\/"))
    return "".join(out)


TITLES = {1: "1. FUNDAMENTACIÓN", 2: "2. DENOMINACIÓN DE LA CARRERA Y DEL TÍTULO QUE SE OTORGA", 3: "3. MODALIDAD DE ENSEÑANZA",
          4: "4. PERFIL DEL/DE LA GRADUADO/A", 5: "5. ALCANCES DEL TÍTULO", 6: "6. CONDICIONES Y REQUISITOS DE INGRESO",
          7: "7. DURACIÓN DE LA CARRERA EN AÑOS", 8: "8. ESTRUCTURA CURRICULAR", 9: "9. REQUISITOS A CUMPLIR PARA LA OBTENCIÓN DEL TÍTULO",
          10: "10. CONTENIDOS MÍNIMOS", 11: "11. CICLO LECTIVO A PARTIR DEL CUAL TENDRÁ VIGENCIA", 12: "12. EQUIVALENCIAS CON EL CICLO BÁSICO COMÚN"}
ORD = {1: "1.º", 2: "2.º", 3: "3.º", 4: "4.º", 5: "5.º", 6: "6.º", 7: "7.º", 8: "8.º"}

out = [r'''#set document(title: "Plan de Estudios de Licenciatura en Sistemas Complejos")
#set page(paper: "a4", margin: (x: 2.4cm, top: 2.4cm, bottom: 2.6cm), numbering: "1")
#set text(font: "Charter", size: 10.5pt, lang: "es", hyphenate: true)
#set par(justify: true, leading: 0.62em, spacing: 0.9em)
#show heading.where(level: 1): it => block(above: 1.6em, below: 0.9em, text(size: 11pt, weight: "bold", it.body))
#show heading.where(level: 2): it => block(above: 1.3em, below: 0.7em, text(size: 12pt, weight: "bold", it.body))
#show heading.where(level: 3): it => block(above: 1.1em, below: 0.5em, text(size: 10.5pt, weight: "bold", it.body))
#show table: set par(justify: false)
#show table: set text(hyphenate: false)
#let hd(x) = table.cell(fill: luma(232), text(size: 8.5pt, weight: "bold", x))
#let c(x) = text(size: 8.5pt, x)
#align(center)[#text(size: 13pt)[Plan de estudios de licenciatura] #v(-0.3em) #text(size: 24pt, weight: "bold")[Sistemas Complejos]]
#v(0.6em)
''']


def blocks(bs):
    for b in bs:
        if b["t"] == "p":
            out.append(t(b["es"]) + "\n")
        elif b["t"] == "h3":
            out.append(f"== {t(b['es'])}\n")
        elif b["t"] == "h4":
            out.append(f"=== {t(b['es'])}\n")
        elif b["t"] in ("ul", "ol"):
            mark = "-" if b["t"] == "ul" else "+"
            out.append("\n".join(f"{mark} {t(i)}" for i in b["items"]) + "\n")


def term_table(term):
    rows = [k for k in order if courses[k]["term"] == term]
    total = sum(int(courses[k]["hours"].split()[0]) for k in rows)
    if term == 0:
        out.append("#table(columns: (auto, 1fr, auto, auto, auto), align: (center, left, center, center, center), stroke: 0.4pt + luma(170), inset: 5pt,")
        out.append("  hd[N.º], hd[Módulo], hd[Carácter], hd[Duración], hd[Carga horaria total],")
        for k in rows:
            out.append(f"  c[{k}], c[{t(courses[k]['name'])}], c[Obligatorio], c[Intensivo], c[{courses[k]['hours']}],")
        out.append(f"  table.cell(colspan: 4, c[*Total*]), c[*{total} h*],")
    else:
        out.append("#table(columns: (auto, 1fr, auto, auto, auto, auto), align: (center, left, center, center, center, center), stroke: 0.4pt + luma(170), inset: 5pt,")
        out.append("  hd[N.º], hd[Asignatura], hd[Duración], hd[Horas semanales], hd[Horas totales], hd[Correlativas],")
        for k in rows:
            r = courses[k]
            req = "Curso Introductorio" if r["requires"] == ["I-1", "I-2", "I-3"] else ", ".join(r["requires"])
            out.append(f"  c[{k}], c[{t(r['name'])}], c[{r['duration']}], c[{r['weekly']}], c[{r['hours']}], c[{req}],")
        out.append(f"  table.cell(colspan: 4, c[*Total*]), c[*{total} h*], [],")
    out.append(")\n")


for s in M["sections"]:
    n = s["num"]
    out.append(f"= {t(TITLES[n])}\n")
    bs = s["blocks"]
    if n == 8:
        cut = next(i for i, b in enumerate(bs) if b["t"] == "h3" and b["es"] == "Caja curricular")
        blocks(bs[:cut])
        out.append("== Caja curricular\n")
        rest = bs[cut + 1:]
        for b in rest:
            if b["t"] == "p":
                blocks([b])
            elif b["t"] == "term":
                out.append("=== Curso Introductorio Intensivo\n" if b["term"] == 0 else f"=== {ORD[b['term']]} cuatrimestre\n")
                if b["term"]:
                    out.append("Carga horaria de interacción pedagógica expresada en horas reloj. Todas las asignaturas son obligatorias.\n")
            elif b["t"] == "table":
                term_table(b["term"])
    elif n == 10:
        for term in range(9):
            out.append("== Curso Introductorio\n" if term == 0 else f"== {ORD[term]} cuatrimestre\n")
            for k in order:
                if courses[k]["term"] != term:
                    continue
                h = courses[k]["name"] if term == 0 else f"{k}. {courses[k]['name']}"
                out.append(f"=== {t(h)}\n")
                for p in M["contents"][k]:
                    out.append(t(p) + "\n")
    elif n == 12:
        for b in bs:
            if b["t"] == "table":
                h, *rows = b["rows"]
                out.append("#table(columns: (1fr, 1.4fr), align: left, stroke: 0.4pt + luma(170), inset: 5pt,")
                out.append(f"  hd[{t(h[0])}], hd[{t(h[1])}],")
                for r in rows:
                    out.append(f"  c[{t(r[0])}], c[{t(r[1])}],")
                out.append(")\n")
            else:
                blocks([b])
    else:
        blocks(bs)

(D / "plan.typ").write_text("\n".join(out))
print("wrote plan.typ")
