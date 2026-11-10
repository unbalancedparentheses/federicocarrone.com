"""Fourth pass: frame the degree as thinking and deciding when implementation is cheap."""
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])

C = {
    "es": {
        "lead_old": "Una carrera para comprender, decidir y construir en sistemas donde muchas partes se afectan entre sí: redes eléctricas, mercados, hospitales, ciudades, sistemas de inteligencia artificial. Une matemática, ciencias naturales y computación con economía, derecho, instituciones y ética, y está pensada para trabajar con inteligencia artificial desde el primer día.",
        "lead_new": "Una carrera para aprender a pensar y a decidir en un mundo donde implementar es cada vez más fácil. Estudia sistemas donde muchas partes se afectan entre sí, como redes eléctricas, mercados, hospitales, ciudades o sistemas de inteligencia artificial, y une matemática, ciencias y computación con economía, derecho, instituciones y ética.",
        "section": (
            '<section id="proposal"><p class="meta">Por qué ahora</p><h2>Una carrera para cuando implementar es fácil</h2>'
            "<p>Los modelos de lenguaje escriben código, resumen papers y arman un análisis en minutos. Lo que antes le llevaba meses a un equipo hoy lo hace una persona en una semana. Cuando implementar se abarata, el cuello de botella se mueve: elegir qué problema vale la pena, definir bien el objetivo, comprobar lo que devuelve la máquina y hacerse cargo de las consecuencias.</p>"
            "<p>Definir el objetivo es más difícil de lo que parece. Un sistema que optimiza una métrica la cumple aunque en el camino destruya lo que esa métrica intentaba medir. Un hospital que premia internaciones más cortas puede terminar dando altas antes de tiempo. Con herramientas más potentes, ese error se comete más rápido y a mayor escala. Por eso la carrera enseña a formular problemas, a medir lo que importa y a anticipar efectos que nadie buscó.</p>"
            "<p>La inteligencia artificial también vuelve más complejos los sistemas. Cada vez más decisiones las toman programas que interactúan entre sí: algoritmos que fijan precios, que otorgan créditos, que eligen qué ve cada persona. Hay estudios que muestran algoritmos de precios que aprendieron a coordinarse entre ellos sin que nadie lo programara. Entender ese comportamiento colectivo y diseñar las reglas que lo encauzan es exactamente el objeto de esta carrera.</p>"
            "<p>Y cuando implementar cuesta menos, equipos chicos pueden construir cosas grandes: un producto, una empresa, una organización o una institución nueva. Los talleres preparan para eso. Se trabaja con inteligencia artificial desde el primer año, con reglas de trazabilidad y verificación, y dos materias, Deep Learning y Sistemas de IA e IA, Juicio y Responsabilidad, estudian cómo funcionan estos sistemas y cuándo conviene delegarles una decisión.</p>"
            "</section>"),
    },
    "en": {
        "lead_old": "A degree in understanding, deciding and building in systems where many parts affect one another: power grids, markets, hospitals, cities, artificial intelligence systems. It joins mathematics, natural sciences and computing with economics, law, institutions and ethics, and is designed to work with artificial intelligence from day one.",
        "lead_new": "A degree in learning to think and decide in a world where implementation keeps getting easier. It studies systems where many parts affect one another, such as power grids, markets, hospitals, cities or artificial intelligence systems, and joins mathematics, science and computing with economics, law, institutions and ethics.",
        "section": (
            '<section id="proposal"><p class="meta">Why now</p><h2>A degree for when implementation is easy</h2>'
            "<p>Language models write code, summarize papers and put together an analysis in minutes. What used to take a team months now takes one person a week. When implementation gets cheap, the bottleneck moves: choosing which problem is worth solving, defining the objective well, checking what the machine returns and taking responsibility for the consequences.</p>"
            "<p>Defining the objective is harder than it looks. A system that optimizes a metric will meet it even if, along the way, it destroys what the metric was meant to measure. A hospital that rewards shorter stays can end up discharging patients too early. With more powerful tools, that mistake happens faster and at a larger scale. That is why the degree teaches you to frame problems, measure what matters and anticipate effects nobody intended.</p>"
            "<p>Artificial intelligence also makes systems more complex. More and more decisions are made by programs that interact with each other: algorithms that set prices, grant credit, choose what each person sees. Studies have shown pricing algorithms that learned to coordinate with each other without anyone programming them to. Understanding that collective behavior and designing the rules that channel it is exactly what this degree is about.</p>"
            "<p>And when implementation costs less, small teams can build big things: a product, a company, an organization or a new institution. The workshops prepare you for that. You work with artificial intelligence from the first year, with rules for traceability and verification, and two courses, Deep Learning and AI Systems and AI, Judgment and Responsibility, study how these systems work and when it makes sense to delegate a decision to them.</p>"
            "</section>"),
    },
}

for l, c in C.items():
    p = D / f"new-doc-{l}.html"
    s = p.read_text()
    assert s.count(c["lead_old"]) == 2, (l, s.count(c["lead_old"]))
    s = s.replace(c["lead_old"], c["lead_new"])
    m = re.search(r'<section id="proposal">.*?</section>', s, re.S)
    s = s[:m.start()] + c["section"] + s[m.end():]
    p.write_text(s)
print("ok")
