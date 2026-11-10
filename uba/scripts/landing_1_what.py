"""Landing pages: say what a complex system is, why the degree has that name, and what it is not."""
import sys
from pathlib import Path

D = Path(sys.argv[1])
GAP = ' style="margin-top:2.2em"'

T = {
    "es": {
        "lead": ("Una formación que integra matemática, ciencias naturales, computación, economía y humanidades para comprender problemas, tomar decisiones y construir sistemas.",
                 "Una carrera para comprender, decidir y construir en sistemas donde muchas partes se afectan entre sí: redes eléctricas, mercados, hospitales, ciudades, sistemas de inteligencia artificial. Integra matemática, ciencias naturales, computación, economía y humanidades."),
        "nav": ('<a href="#proposal">Presentación</a>', '<a href="#what">Qué estudia</a><a href="#proposal">Presentación</a>'),
        "case": ('<p class="meta">Las disciplinas en acción</p>', '<p class="meta">Un sistema complejo en acción</p>'),
        "section": (
            '<section id="what"><p class="meta">Qué estudia</p><h2>Qué es un sistema complejo</h2>'
            "<p>Un sistema complejo está formado por muchas partes que se afectan entre sí, de modo que lo que hace el conjunto no se puede explicar mirando cada parte por separado. Pensá en un embotellamiento. Nadie lo decide, cada conductor reacciona a los de adelante, y una frenada en la Panamericana termina demorando a miles de personas kilómetros atrás. Lo mismo pasa con una red eléctrica que se apaga en cadena, con una corrida bancaria o con una aplicación que cambia lo que leen millones de personas.</p>"
            "<p>Estos sistemas parecen muy distintos, pero se comportan de maneras parecidas. Forman redes, se adaptan, amplifican cambios chicos y producen efectos que nadie planeó. La física, la biología, la computación y la economía estudiaron esas dinámicas cada una por su cuenta. Acá las aprendés juntas, con la matemática y la computación que hacen falta, y por eso después podés pasar de un campo a otro sin empezar de cero.</p>"
            "<p>La carrera forma para trabajar sobre ellos en tres movimientos.</p>"
            '<div class="distinctive-grid">'
            "<div><h3>Comprender</h3><p>Modelizar el sistema con matemática, física, biología, datos y simulación, y saber qué deja afuera cada modelo.</p></div>"
            "<div><h3>Decidir</h3><p>Elegir qué hacer con información incompleta, comparar alternativas y anticipar cómo responden las personas y las instituciones.</p></div>"
            "<div><h3>Construir</h3><p>Diseñar, probar y operar tecnologías, productos, organizaciones e instituciones que funcionen dentro de esos sistemas.</p></div>"
            "</div>"
            f"<h3{GAP}>Por qué se llama así</h3>"
            "<p>Casi todos estos sistemas tienen personas, reglas e incentivos adentro. Un sistema de semáforos que ignora cómo reaccionan los conductores, o una regulación financiera que ignora cómo responden los bancos, falla aunque la matemática esté bien. Por eso el plan pone, al lado de ecuaciones diferenciales y aprendizaje automático, materias de derecho, finanzas, teoría de juegos, negociación y ética. El nombre describe ese objeto común, y eso explica por qué disciplinas tan distintas conviven en un mismo plan.</p>"
            "<p>El nombre retoma además varias tradiciones. Herbert Simon estudió cómo se organizan los sistemas complejos, cómo se decide dentro de ellos y cómo se diseñan los que hacen las personas. Rolando García, que fue decano de Ciencias Exactas en la UBA, desarrolló una forma de investigarlos con equipos de distintas disciplinas. Edgar Morin pensó cómo conocerlos sin partirlos en pedazos. El Santa Fe Institute impulsó buena parte de los modelos computacionales con que hoy se los estudia. La carrera reúne esas tradiciones con un objetivo práctico: que puedas entender un sistema así, decidir qué hacer en él y construir algo que funcione.</p>"
            f"<h3{GAP}>Qué no es</h3>"
            "<p>No es solo la ciencia de la complejidad al estilo del Santa Fe Institute, con sus redes, su emergencia y sus modelos basados en agentes. Esa tradición tiene su propia materia en el plan, pero es una parte. Tampoco es computación, economía o ingeniería con algunas materias agregadas. Cada disciplina aporta herramientas, y el trabajo propio de la carrera es combinarlas frente a un problema concreto hasta llegar a una decisión y a algo construido.</p>"
            "</section>"
        ),
        "faq": ("Porque estudia los sistemas en los que se toman decisiones y se construyen cosas en el mundo real: empresas, mercados, redes de transporte, hospitales, Estados, plataformas o sistemas de IA puestos a operar. Su comportamiento depende de la interacción entre componentes técnicos, personas, incentivos, reglas e instituciones, y ningún problema de ese tipo se resuelve desde una sola disciplina. La teoría matemática de los sistemas complejos es una de las herramientas de la carrera, pero el campo es más amplio. La fundamentación completa está en la propuesta académica.",
                'Porque estudia sistemas formados por muchas partes que se afectan entre sí, como una red eléctrica, un mercado o una ciudad, donde lo que pasa en el conjunto no se explica mirando cada parte. Esos sistemas se comportan de maneras parecidas, y la carrera enseña a entenderlos, a decidir dentro de ellos y a construir lo que funcione. Lo explicamos en detalle en <a href="#what">Qué estudia</a>, y la fundamentación completa está en la propuesta académica.'),
    },
    "en": {
        "lead": ("An education that brings together mathematics, natural sciences, computing, economics and the humanities to understand problems, make decisions and build systems.",
                 "A degree in understanding, deciding and building in systems where many parts affect one another: power grids, markets, hospitals, cities, artificial intelligence systems. It brings together mathematics, natural sciences, computing, economics and the humanities."),
        "nav": ('<a href="#proposal">Overview</a>', '<a href="#what">What it studies</a><a href="#proposal">Overview</a>'),
        "case": ('<p class="meta">Disciplines in action</p>', '<p class="meta">A complex system in action</p>'),
        "section": (
            '<section id="what"><p class="meta">What it studies</p><h2>What a complex system is</h2>'
            "<p>A complex system is made of many parts that affect one another, so that what the whole does cannot be explained by looking at each part on its own. Think of a traffic jam. Nobody decides it, each driver reacts to the cars ahead, and one car braking on a highway ends up delaying thousands of people miles behind. The same happens with a power grid that fails in a cascade, with a bank run, or with an app that changes what millions of people read.</p>"
            "<p>These systems look very different, but they behave in similar ways. They form networks, adapt, amplify small changes and produce effects nobody planned. Physics, biology, computing and economics each studied those dynamics on their own. Here you learn them together, with the mathematics and computing they require, so you can later move from one field to another without starting over.</p>"
            "<p>The degree prepares you to work on them in three moves.</p>"
            '<div class="distinctive-grid">'
            "<div><h3>Understand</h3><p>Model the system with mathematics, physics, biology, data and simulation, and know what each model leaves out.</p></div>"
            "<div><h3>Decide</h3><p>Choose what to do with incomplete information, compare alternatives and anticipate how people and institutions respond.</p></div>"
            "<div><h3>Build</h3><p>Design, test and operate technologies, products, organizations and institutions that work inside those systems.</p></div>"
            "</div>"
            f"<h3{GAP}>Why it has this name</h3>"
            "<p>Almost all of these systems have people, rules and incentives inside them. A traffic-light system that ignores how drivers react, or a financial regulation that ignores how banks respond, fails even when the mathematics is right. That is why the curriculum puts law, finance, game theory, negotiation and ethics next to differential equations and machine learning. The name describes that common object, which is why such different disciplines share one curriculum.</p>"
            "<p>The name also draws on several traditions. Herbert Simon studied how complex systems are organized, how decisions are made within them and how people design them. Rolando García, a former dean of Exact and Natural Sciences at the UBA, developed a way of researching them with teams from different disciplines. Edgar Morin worked on how to know them without breaking them into pieces. The Santa Fe Institute drove much of the computational modeling used to study them today. The degree brings these traditions together with a practical aim: that you can understand such a system, decide what to do in it and build something that works.</p>"
            f"<h3{GAP}>What it is not</h3>"
            "<p>It is not only complexity science in the Santa Fe Institute style, with its networks, emergence and agent-based models. That tradition has its own course in the curriculum, but it is one part. Nor is it computer science, economics or engineering with a few courses added. Each discipline contributes tools, and the degree's own work is to combine them on a concrete problem until it reaches a decision and something built.</p>"
            "</section>"
        ),
        "faq": ("Because it studies the systems in which decisions are made and things are built in the real world: companies, markets, transport networks, hospitals, states, platforms or AI systems put into operation. Their behavior depends on the interaction among technical components, people, incentives, rules and institutions, and no problem of that kind is solved from a single discipline. The mathematical theory of complex systems is one of the degree's tools, but the field is broader, which is why in English it is presented as Complex Systems. The full rationale is in the academic proposal.",
                'Because it studies systems made of many parts that affect one another, such as a power grid, a market or a city, where what happens to the whole cannot be explained by looking at each part. These systems behave in similar ways, and the degree teaches you to understand them, decide within them and build what works. We explain it in detail in <a href="#what">What it studies</a>, and the full rationale is in the academic proposal.'),
    },
}

for l, t in T.items():
    p = D / f"new-doc-{l}.html"
    s = p.read_text()
    assert 'id="what"' not in s
    for key in ("lead", "case", "faq"):
        a, b = t[key]
        assert s.count(a) == (2 if key == "lead" else 1), (l, key)
        s = s.replace(a, b)
    a, b = t["nav"]
    assert s.count(a) == 2, (l, "nav")
    s = s.replace(a, b)
    anchor = '<section id="proposal">'
    assert s.count(anchor) == 1
    s = s.replace(anchor, t["section"] + anchor)
    p.write_text(s)
print("ok")
