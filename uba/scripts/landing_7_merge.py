"""Seventh pass: one page explains the degree, the other is the plan.

The plan tab ('Plan de estudios') becomes the formal document only: a short header with
the version and approval status, a nav of the plan's own sections, sections 1 to 12.
Its old editorial layer (pitch, principles, numbers, learning pathway, project table,
course map) goes. The landing page ('La carrera') takes the learning pathway, the course
map (with its CSS and script) and the three final-project modalities.
"""
import html
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
BASE = Path(__file__).resolve().parent.parent / "base" / "plan.html"
plan = (D / "new-plan.html").read_text()


def take(s, pattern, flags=re.S):
    m = re.search(pattern, s, flags)
    assert m, pattern[:80]
    return m


def once(s, a, b, n=1):
    assert s.count(a) == n, (a[:80], s.count(a))
    return s.replace(a, b)


# ------------------------------------------------------------------ plan tab
PLAN = {
    "es": {
        "eyebrow": "Universidad de Buenos Aires · Noviembre 2026",
        "subtitle": "Plan de estudios",
        "lede": "Versión de trabajo del 2 de noviembre de 2026. El plan prevé su entrada en vigencia a partir de la aprobación por el Consejo Superior de la Universidad de Buenos Aires.",
        "nav": [("plan-1", "Fundamentación"), ("plan-4", "Perfil del graduado"), ("plan-5", "Alcances del título"), ("plan-8", "Estructura curricular"),
                ("plan-22", "Caja curricular"), ("plan-32", "Requisitos del título"), ("plan-33", "Contenidos mínimos"), ("plan-86", "Equivalencias con el CBC")],
        "foot": "Diseño editorial y versión bilingüe.",
    },
    "en": {
        "eyebrow": "University of Buenos Aires · November 2026",
        "subtitle": "Curriculum",
        "lede": "Working version dated November 2, 2026. The curriculum is to take effect upon approval by the Superior Council of the University of Buenos Aires.",
        "nav": [("plan-1", "Rationale"), ("plan-4", "Graduate profile"), ("plan-5", "Scope of the degree"), ("plan-8", "Curriculum structure"),
                ("plan-22", "Curriculum tables"), ("plan-32", "Graduation requirements"), ("plan-33", "Syllabus content"), ("plan-86", "CBC equivalences")],
        "foot": "Editorial design and bilingual edition.",
    },
}
moved = {}
for l, c in PLAN.items():
    art = take(plan, rf'<article lang="{l}" id="version-{l}"[^>]*>.*?</article>')[0]
    new = art
    moved[(l, "map")] = take(new, rf'<section id="{l}-course-map" data-section="course-map">.*?</section>')[0]
    moved[(l, "path")] = take(new, rf'<section id="{l}-recorrido" data-section="recorrido">.*?</section>')[0]
    for sid in ("datos", "recorrido", "proyectos", "course-map"):
        new = new.replace(take(new, rf'<section id="{l}-{sid}" data-section="{sid}">.*?</section>')[0], "")
    new = new.replace(take(new, r'<div class="principles">.*?</div>')[0], "")
    hero = take(new, rf'<header class="hero" id="{l}-top">.*?</header>')[0]
    h1 = take(hero, r"<h1>.*?</h1>")[0]
    note = take(hero, r'<p class="translation-note">.*?</p>')[0]
    new = new.replace(hero, f'<header class="hero" id="{l}-top"><p class="eyebrow">{c["eyebrow"]}</p>{h1}'
                            f'<p class="subtitle">{c["subtitle"]}</p><p class="lede">{c["lede"]}</p>{note}</header>')
    nav = take(new, r'<aside class="index"><nav aria-label="([^"]*)">.*?</nav>')
    links = "".join(f'<a href="#{l}-{sid}"><span>{i:02d}</span>{label}</a>' for i, (sid, label) in enumerate(c["nav"], 1))
    new = new.replace(nav[0], f'<aside class="index"><nav aria-label="{nav[1]}">{links}</nav>')
    foot = take(new, r"<footer><p>.*?</p>")[0]
    new = new.replace(foot, f'<footer><p>{c["foot"]}</p>')
    plan = plan.replace(art, new)
(D / "new-plan.html").write_text(plan)

# -------------------------------------------------------------- map styles and script
base = BASE.read_text()
style = base[base.index("<style>") + 7:base.index("</style>")]
rules = [m[0] for m in re.finditer(r"@media[^{]*\{(?:[^{}]*\{[^}]*\})*\s*\}|[^{}@]+\{[^}]*\}", style)]
map_rules = [r.strip() for r in rules if not r.lstrip().startswith("@") and re.search(r"\.(map|course-map)", r.split("{")[0])]
map_rules = [r.replace(".languages button,button,.cta,dialog,.course-map,.map-node", ".course-map,.map-node") for r in map_rules]
MAP_CSS = (
    ".course-map,.map-dialog{--white:#fffefa;--ink:#172f43;--body:#263e4c;--teal:#166866;--mint:#e3eee8;--muted:#566973;"
    "--rule:#d1d9d4;--paper:#f8f6ef;--sans:ui-sans-serif,system-ui,-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif}"
    ".map-actions button,.map-node{cursor:pointer;color:var(--ink)}"
    ".map-actions button{font:500 12px/1.3 var(--sans);border:1px solid var(--rule);background:transparent;padding:9px}"
    ".map-actions button:hover{background:var(--mint)}"
    ".map-dialog{border:1px solid var(--rule);padding:0;background:var(--paper)}.map-dialog::backdrop{background:#112b3ac9}"
    "#course-map{margin-top:48px}#course-map h3{margin-bottom:8px}"
    + "".join(map_rules)
)
script = take(base, r"<script>\(\(\)=>\{'use strict';.*?</script>")[0]
MAP_JS = take(script, r"\(\(\)=>\{for\(const root of document\.querySelectorAll\('\.course-map'\)\).*?\}\}\)\(\);")[0]

# ------------------------------------------------------------------ landing page
L = {
    "es": {
        "tab": (">Propuesta académica</button>", ">Plan de estudios</button>"),
        "rail": ('<a class="rail-document" href="#academic">Propuesta académica →</a>', '<a class="rail-document" href="#academic">Plan de estudios →</a>'),
        "nav_all": '<a href="#curriculum">Todas las materias</a>',
        "nav_path": '<a href="#pathway">Recorrido</a>',
        "nav_proj": ('<a href="#projects">Proyectos</a>', '<a href="#projects">Proyecto final</a>'),
        "faq": ("la fundamentación completa está en la propuesta académica.", "la fundamentación completa está en el plan de estudios."),
        "maplink": ('<a href="#academic-course-map">Ver mapa de correlatividades →</a>', ''),
        "path_meta": "Recorrido",
        "proj_old": '<p class="meta">Investigación y creación</p><h2>Preguntas que atraviesan disciplinas</h2>',
        "proj_new": ('<p class="meta">Proyecto final</p><h2>Tres maneras de hacer el proyecto final</h2>'
                     "<p>Los talleres VI, VII y VIII forman el Proyecto Integrador Final, que termina con una producción documentada y su defensa pública ante un jurado. El proyecto puede tomar una de tres modalidades, con la misma exigencia de rigor, autonomía y documentación.</p>"
                     "<ul><li><strong>Investigación.</strong> Produce conocimiento y resultados originales. Se evalúan el método, los resultados y su reproducibilidad.</li>"
                     "<li><strong>Desarrollo de un sistema tecnológico.</strong> Construye un sistema que funciona. Se evalúan las especificaciones, las pruebas y el desempeño.</li>"
                     "<li><strong>Iniciativa emprendedora e institucional.</strong> Crea una empresa, una organización o una intervención. Se evalúan la validación, la operación y la adopción o el impacto.</li></ul>"),
        "labels": ("Qué aprendés", "Qué construís", "Para qué te prepara"),
    },
    "en": {
        "tab": (">Academic proposal</button>", ">Curriculum</button>"),
        "rail": ('<a class="rail-document" href="#academic">Academic proposal →</a>', '<a class="rail-document" href="#academic">Curriculum →</a>'),
        "nav_all": '<a href="#curriculum">All courses</a>',
        "nav_path": '<a href="#pathway">Learning pathway</a>',
        "nav_proj": ('<a href="#projects">Projects</a>', '<a href="#projects">Final project</a>'),
        "faq": ("the full rationale is in the academic proposal.", "the full rationale is in the curriculum."),
        "maplink": ('<a href="#academic-course-map">View prerequisites map →</a>', ''),
        "path_meta": "Learning pathway",
        "proj_old": '<p class="meta">Research and creation</p><h2>Questions across disciplines</h2>',
        "proj_new": ('<p class="meta">Final project</p><h2>Three ways to do the final project</h2>'
                     "<p>Workshops VI, VII and VIII make up the Final Integrative Project, which ends with a documented final output and its public defense before a panel. The project can take one of three pathways, with the same demands of rigor, autonomy and documentation.</p>"
                     "<ul><li><strong>Research.</strong> Produces original knowledge and results. Method, results and reproducibility are assessed.</li>"
                     "<li><strong>Development of a technological system.</strong> Builds a system that works. Specifications, tests and performance are assessed.</li>"
                     "<li><strong>Entrepreneurial and institutional initiative.</strong> Creates a company, an organization or an intervention. Validation, operation and adoption or impact are assessed.</li></ul>"),
        "labels": ("What you learn", "What you build", "What it prepares you for"),
    },
}
for l, c in L.items():
    p = D / f"new-doc-{l}.html"
    s = p.read_text()
    s = once(s, *c["tab"])
    s = once(s, *c["rail"])
    s = once(s, c["nav_all"], c["nav_path"] + c["nav_all"], 2)
    s = once(s, *c["nav_proj"], 2)
    s = once(s, *c["faq"])
    s = once(s, *c["maplink"])
    s = once(s, c["proj_old"], c["proj_new"])

    # learning pathway, rebuilt with the landing page's own card grid
    path = moved[(l, "path")]
    h2 = take(path, r"<h2>(.*?)</h2>")[1]
    intro = take(path, r"</h2><p>(.*?)</p>")[1]
    cards = ""
    for li in re.findall(r"<li>(.*?)</li>", take(path, r'<ol class="learning-path">(.*?)</ol>')[1], re.S):
        year = take(li, r'<div class="path-year">(.*?)</div>')[1]
        title = take(li, r"<h3>(.*?)</h3>")[1]
        dds = re.findall(r"<dd>(.*?)</dd>", li)
        assert len(dds) == 3
        body = "".join(f"<p><strong>{lab}.</strong> {dd}</p>" for lab, dd in zip(c["labels"], dds))
        cards += f"<div><h3>{year} · {title}</h3>{body}</div>"
    section = (f'<section id="pathway"><p class="meta">{c["path_meta"]}</p><h2>{h2}</h2><p>{intro}</p>'
               f'<div class="distinctive-grid">{cards}</div></section>')
    s = once(s, '<section id="curriculum">', section + '<section id="curriculum">')

    # course map, after the catalogue
    mp = moved[(l, "map")]
    title = take(mp, r"<h2>(.*?)</h2>")[1]
    hint = take(mp, r"</h2><p>(.*?)</p>")[1]
    widget = take(mp, r'<div class="course-map".*</div>(?=</section>)')[0]
    block = f'<div id="course-map"><h3>{title}</h3><p class="note">{hint}</p>{widget}</div>'
    cur = s.index('<section id="curriculum">')
    actions = s.index('<div class="document-actions">', cur)
    s = s[:actions] + block + s[actions:]

    s = once(s, "</style>", MAP_CSS + "</style>")
    s = s.replace("</body>", f"<script>{MAP_JS}</script></body>", 1) if "</body>" in s else s + f"<script>{MAP_JS}</script>"
    p.write_text(s)
print("ok")
