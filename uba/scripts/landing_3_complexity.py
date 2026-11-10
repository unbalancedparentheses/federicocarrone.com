"""Third pass: make 'more than complexity math' and 'designed after LLMs' unmissable."""
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])

C = {
    "es": {
        "lead": ("Integra matemática, ciencias naturales, computación, economía y humanidades.",
                 "Une matemática, ciencias naturales y computación con economía, derecho, instituciones y ética, y está pensada para trabajar con inteligencia artificial desde el primer día.", 2),
        "notis_old": r"<h3[^>]*>Qué no es</h3><p>.*?</p>",
        "notis_new": (
            '<h3 style="margin-top:2.2em">Más que la matemática de la complejidad</h3>'
            "<p>La matemática de los sistemas complejos, la que se asocia a la física estadística y al Santa Fe Institute, con sus redes, su emergencia y sus modelos basados en agentes, es una parte del plan. Tiene una materia propia de 64 horas y aparece como herramienta en otras. Más de la mitad de las 2.128 horas de cursada está en teoría de la decisión, economía, derecho, instituciones, ética, diseño de producto y los ocho talleres. Ahí se aprende cómo deciden las personas, cómo se diseñan reglas, cómo se construye y se opera algo real y quién responde por las consecuencias.</p>"
            "<p>Tampoco es computación, economía o ingeniería con algunas materias agregadas. Cada disciplina aporta herramientas, y el trabajo propio de la carrera es combinarlas frente a un problema concreto hasta llegar a una decisión y a algo construido.</p>"),
        "why": '<h3 style="margin-top:2.2em">Por qué se llama así</h3>',
        "prop_old": '<h2>Formarse en un contexto de inteligencia artificial</h2>',
        "prop_new": ('<h2>Una carrera pensada después de los modelos de lenguaje</h2>'
                     "<p>Este plan se diseñó cuando los grandes modelos de lenguaje ya existían, y parte de esa realidad. Un modelo escribe código, resume papers y arma un análisis en minutos. La carrera trabaja con estas herramientas desde el primer año, con reglas de trazabilidad y verificación, y pone el peso en lo que sigue siendo difícil: formular bien el problema, comprobar lo que el modelo devuelve, decidir con incertidumbre y responder por el resultado. Dos materias, Deep Learning y Sistemas de IA e IA, Juicio y Responsabilidad, estudian cómo funcionan estos sistemas y cuándo conviene delegarles una decisión.</p>"),
    },
    "en": {
        "lead": ("It brings together mathematics, natural sciences, computing, economics and the humanities.",
                 "It joins mathematics, natural sciences and computing with economics, law, institutions and ethics, and is designed to work with artificial intelligence from day one.", 2),
        "notis_old": r"<h3[^>]*>What it is not</h3><p>.*?</p>",
        "notis_new": (
            '<h3 style="margin-top:2.2em">More than the mathematics of complexity</h3>'
            "<p>The mathematics of complex systems, the kind associated with statistical physics and the Santa Fe Institute, with its networks, emergence and agent-based models, is one part of the curriculum. It has its own 64-hour course and appears as a tool in others. More than half of the 2,128 hours of coursework are in decision theory, economics, law, institutions, ethics, product design and the eight workshops. That is where you learn how people decide, how rules are designed, how something real is built and operated, and who answers for the consequences.</p>"
            "<p>Nor is it computer science, economics or engineering with a few courses added. Each discipline contributes tools, and the degree's own work is to combine them on a concrete problem until it reaches a decision and something built.</p>"),
        "why": '<h3 style="margin-top:2.2em">Why it has this name</h3>',
        "prop_old": None,
        "prop_new": ('<h2>A degree designed after large language models</h2>'
                     "<p>This curriculum was designed when large language models already existed, and it starts from that fact. A model writes code, summarizes papers and drafts an analysis in minutes. The degree works with these tools from the first year, with rules for traceability and verification, and puts the weight on what remains hard: framing the problem well, checking what the model returns, deciding under uncertainty and answering for the result. Two courses, Deep Learning and AI Systems and AI, Judgment and Responsibility, study how these systems work and when it makes sense to delegate a decision to them.</p>"),
    },
}

for l, c in C.items():
    p = D / f"new-doc-{l}.html"
    s = p.read_text()
    a, b, n = c["lead"]
    assert s.count(a) == n, (l, "lead", s.count(a))
    s = s.replace(a, b)
    m = re.search(c["notis_old"] + r"(<p>Tampoco|<p>Nor)?.*?</p>", s, re.S)
    # remove the old 'what it is not' block (heading + its paragraph)
    old = re.search(c["notis_old"], s, re.S)[0]
    assert s.count(old) == 1
    s = s.replace(old, "")
    assert s.count(c["why"]) == 1
    s = s.replace(c["why"], c["notis_new"] + c["why"])
    if l == "es":
        assert s.count(c["prop_old"]) == 1
        s = s.replace(c["prop_old"], c["prop_new"])
    else:
        h = re.search(r'(<section id="proposal"><p class="meta">[^<]*</p>)<h2>[^<]*</h2>', s)
        s = s.replace(h[0], h[1] + c["prop_new"])
    p.write_text(s)
print("ok")
