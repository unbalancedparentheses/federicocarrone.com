"""Second pass on the landing pages: 'why now' section, a non-repeating distinctive card, concrete career paths."""
import sys
from pathlib import Path

D = Path(sys.argv[1])

R = {
    "es": [
        ('<a href="#proposal">Presentación</a>', '<a href="#proposal">Por qué ahora</a>', 2),
        ('<section id="proposal"><p class="meta">Presentación</p><h2>Formarse en un contexto de inteligencia artificial</h2>',
         '<section id="proposal"><p class="meta">Por qué ahora</p><h2>Formarse en un contexto de inteligencia artificial</h2>', 1),
        ("<div><h3>Decidir y construir</h3><p>Elegir qué vale la pena hacer, implementarlo y evaluar sus resultados.</p></div>",
         "<div><h3>Reconocida dentro de la UBA</h3><p>Aprobar el curso introductorio equivale a seis materias del Ciclo Básico Común.</p></div>", 1),
        ("<summary>¿Hay una salida profesional única?",
         "<summary>¿De qué voy a poder trabajar?", 1),
        ("<p>La formación se orienta a investigación, desarrollo tecnológico y creación o gestión de iniciativas empresariales e institucionales. Los alcances propuestos del título están detallados en el documento académico; no se garantiza un puesto de trabajo específico.</p>",
         "<p>No hay una sola salida. La formación apunta a investigación, desarrollo tecnológico y creación o gestión de iniciativas empresariales e institucionales. Algunos ejemplos: planificar y operar redes de energía o de transporte, gestionar riesgo en un banco o una aseguradora, evaluar políticas públicas, trabajar en equipos de producto o de inteligencia artificial, hacer consultoría estratégica, investigar o armar tu propia empresa. Los alcances propuestos del título están detallados en el documento académico; no se garantiza un puesto de trabajo específico.</p>", 1),
    ],
    "en": [
        ('<a href="#proposal">Overview</a>', '<a href="#proposal">Why now</a>', 2),
        ('<section id="proposal"><p class="meta">Overview</p>', '<section id="proposal"><p class="meta">Why now</p>', 1),
        ("<div><h3>Decide and build</h3><p>Choose what is worth doing, implement it and evaluate the results.</p></div>",
         "<div><h3>Recognized within the UBA</h3><p>Passing the introductory course counts for six courses of the Ciclo Básico Común, the university's common first-year cycle.</p></div>", 1),
        ("<summary>Is there a single career path?", "<summary>What work will it prepare me for?", 1),
        ("<p>The program is oriented toward research, technological development and creating or managing business and institutional initiatives. Proposed professional scope is detailed in the academic document; no specific job is guaranteed.</p>",
         "<p>There is no single path. The program is oriented toward research, technological development and creating or managing business and institutional initiatives. Some examples: planning and operating energy or transport networks, managing risk at a bank or an insurer, evaluating public policy, working on product or artificial intelligence teams, strategy consulting, research, or starting your own company. Proposed professional scope is detailed in the academic document; no specific job is guaranteed.</p>", 1),
    ],
}
for l, reps in R.items():
    p = D / f"new-doc-{l}.html"
    s = p.read_text()
    for a, b, n in reps:
        assert s.count(a) == n, (l, a[:60], s.count(a))
        s = s.replace(a, b)
    p.write_text(s)
print("ok")
