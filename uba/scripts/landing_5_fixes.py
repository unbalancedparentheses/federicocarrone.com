"""Fifth pass: fixes from the English review and the agy/Codex reviews of the whole page.

Claims made precise (CBC equivalence, AI productivity, pricing algorithms, hours by area,
Santa Fe, Morin), requirements added, teaching arrangements attributed to the proposal
rather than the plan, colon reveals and slogans removed, English wording fixed.
"""
import sys
from pathlib import Path

D = Path(sys.argv[1])

R = {
    "es": [
        ("Lo que antes le llevaba meses a un equipo hoy lo hace una persona en una semana. Cuando implementar se abarata, el cuello de botella se mueve: elegir",
         "Un prototipo o un primer análisis que antes le llevaba semanas a un equipo hoy puede armarlo una persona en pocos días. Cuando implementar se abarata, lo difícil pasa a ser elegir", 1),
        ("Hay estudios que muestran algoritmos de precios que aprendieron a coordinarse entre ellos sin que nadie lo programara. Entender ese comportamiento colectivo y diseñar las reglas que lo encauzan es exactamente el objeto de esta carrera.",
         "En simulaciones, y también en algunos mercados reales, algoritmos de precios aprendieron a sostener precios altos sin comunicarse entre sí ni recibir la instrucción de hacerlo. Entender ese comportamiento colectivo y diseñar las reglas que lo ordenan es el objeto de esta carrera.", 1),
        ("Y cuando implementar cuesta menos, equipos chicos pueden construir cosas grandes: un producto, una empresa, una organización o una institución nueva. Los talleres preparan para eso. Se trabaja con inteligencia artificial desde el primer año, con reglas de trazabilidad y verificación, y dos materias, Deep Learning y Sistemas de IA e IA, Juicio y Responsabilidad, estudian",
         "Y cuando implementar cuesta menos, un equipo chico puede crear un producto, una empresa, una organización o una institución nueva. Los talleres preparan para eso. La propuesta prevé trabajar con inteligencia artificial desde el primer año, verificando lo que produce, y tres materias, <em>Machine Learning e Ingeniería de Modelos</em>, <em>Deep Learning y Sistemas de IA</em> e <em>IA, Juicio y Responsabilidad</em>, estudian", 1),
        ("La matemática de los sistemas complejos, la que se asocia a la física estadística y al Santa Fe Institute, con sus redes, su emergencia y sus modelos basados en agentes, es una parte del plan. Tiene una materia propia de 64 horas y aparece como herramienta en otras. Más de la mitad de las 2.128 horas de cursada está en teoría de la decisión, economía, derecho, instituciones, ética, diseño de producto y los ocho talleres.",
         "El estudio de redes, emergencia y modelos basados en agentes, la tradición que suele asociarse al Santa Fe Institute, tiene una materia propia de 64 horas, Sistemas Complejos, y se apoya en la física, la biología, los sistemas dinámicos y la probabilidad del plan. Es una parte. De las 2.128 horas de cursada, 640 son de teoría de la decisión y de juegos, economía, finanzas, derecho, instituciones, historia, geopolítica, negociación, diseño de producto, cultura y ética, y otras 480 son los ocho talleres, donde todo eso se combina con el trabajo técnico.", 1),
        ("Edgar Morin pensó cómo conocerlos sin partirlos en pedazos. El Santa Fe Institute impulsó buena parte de los modelos computacionales con que hoy se los estudia. La carrera reúne esas tradiciones con un objetivo práctico: que puedas entender",
         "Edgar Morin planteó cómo relacionar lo que la especialización separa sin perder de vista las partes ni el conjunto. El Santa Fe Institute impulsó el estudio de los sistemas adaptativos complejos y de los modelos basados en agentes. La carrera reúne esas tradiciones para que puedas entender", 1),
        ("<h3>Reconocida dentro de la UBA</h3><p>Aprobar el curso introductorio equivale a seis materias del Ciclo Básico Común.</p>",
         "<h3>Equivalencias con el CBC</h3><p>La propuesta prevé que aprobar los tres módulos del curso introductorio dé por aprobadas seis materias del Ciclo Básico Común. Funciona en un solo sentido, así que haber aprobado esas materias del CBC no reemplaza el curso introductorio.</p>", 1),
        ("<p>Su singularidad está en cómo combina y ordena estos componentes: una base científica para comprender, herramientas para decidir y talleres para construir y poner a prueba lo aprendido.</p>",
         "<p>La carrera combina una base científica para comprender, herramientas para decidir y talleres para construir y poner a prueba lo aprendido.</p>", 1),
        ("<h2>Un problema. Varias disciplinas. Una decisión.</h2>", "<h2>Cómo se combinan las disciplinas frente a un problema concreto</h2>", 1),
        ("<p>Los talleres son el espacio donde estas perspectivas se encuentran: el desafío es justificar una decisión y construir algo que pueda ponerse a prueba.</p>",
         "<p>En los talleres estas perspectivas se juntan para justificar una decisión y construir algo que pueda ponerse a prueba.</p>", 1),
        ("El uso de IA requiere trazabilidad y verificación de resultados.", "La propuesta prevé que el uso de IA quede registrado y que sus resultados se verifiquen.", 1),
        ("<p>El plan combina instancias de comprensión autónoma con actividades asistidas por IA.", "<p>La propuesta de enseñanza combina instancias de comprensión autónoma con actividades asistidas por IA.", 1),
        ("<p>La propuesta está dirigida a estudiantes interesados en combinar formación científica, desarrollo tecnológico y comprensión de problemas sociales e institucionales.</p>",
         "<p>Esta carrera es para vos si querés combinar formación científica, desarrollo tecnológico y comprensión de problemas sociales e institucionales.</p>", 1),
        ('<div class="admissions-status"><strong>Estado de la propuesta</strong><p>Esta página presenta una propuesta académica. El plan prevé su entrada en vigencia a partir de la aprobación por el Consejo Superior de la Universidad de Buenos Aires. Aquí no se anuncia una aprobación ni una inscripción abierta.</p></div>',
         '<div class="admissions-status"><strong>Requisitos</strong><p>Para entrar necesitás el secundario completo. Excepcionalmente, las personas mayores de 25 años que no lo tengan pueden ingresar aprobando las evaluaciones que fije la normativa. Para recibirte tenés que aprobar el curso introductorio, las 39 materias y talleres y el Proyecto Integrador Final, y acreditar un nivel avanzado de inglés.</p></div>', 1),
        ("o armar tu propia empresa. Los alcances propuestos", "o armar tu propia empresa. Cuando una tarea está reservada por ley a otro título, se hace en equipo con esos profesionales. Los alcances propuestos", 1),
    ],
    "en": [
        ("A degree in learning to think and decide in a world", "A degree that teaches you to think and decide in a world", 2),
        ("thousands of people miles behind", "thousands of people kilometers behind", 1),
        ("neighbourhoods", "neighborhoods", 1),
        ("What used to take a team months now takes one person a week. When implementation gets cheap, the bottleneck moves: choosing",
         "A prototype or first analysis that used to take a team weeks can now be put together by one person in a few days. When implementation gets cheap, the hard part becomes choosing", 1),
        ("Studies have shown pricing algorithms that learned to coordinate with each other without anyone programming them to. Understanding that collective behavior and designing the rules that channel it is exactly what this degree is about.",
         "In simulations, and in some real markets too, pricing algorithms have learned to sustain high prices without communicating with each other or being told to. Understanding that collective behavior and designing the rules that shape it is what this degree is about.", 1),
        ("And when implementation costs less, small teams can build big things: a product, a company, an organization or a new institution. The workshops prepare you for that. You work with artificial intelligence from the first year, with rules for traceability and verification, and two courses, Deep Learning and AI Systems and AI, Judgment and Responsibility, study",
         "And when implementation costs less, a small team can create a product, a company, an organization or a new institution. The workshops prepare you for that. The proposal is to work with artificial intelligence from the first year, verifying what it produces, and three courses, <em>Machine Learning and Model Engineering</em>, <em>Deep Learning and AI Systems</em> and <em>AI, Judgment and Responsibility</em>, study", 1),
        ("The mathematics of complex systems, the kind associated with statistical physics and the Santa Fe Institute, with its networks, emergence and agent-based models, is one part of the curriculum. It has its own 64-hour course and appears as a tool in others. More than half of the 2,128 hours of coursework are in decision theory, economics, law, institutions, ethics, product design and the eight workshops.",
         "The study of networks, emergence and agent-based models, the tradition often associated with the Santa Fe Institute, has its own 64-hour course, Complex Systems, and builds on the physics, biology, dynamical systems and probability in the curriculum. It is one part. Of the 2,128 hours of coursework, 640 are in decision and game theory, economics, finance, law, institutions, history, geopolitics, negotiation, product design, culture and ethics, and another 480 are the eight workshops, where all of that is combined with technical work.", 1),
        ("and the degree's own work is to combine them on a concrete problem until it reaches a decision and something built.",
         "and the degree's own work is to combine them on a concrete problem and carry it through to a decision and something that gets built.", 1),
        ("The name describes that common object, which is why such different disciplines share one curriculum.",
         "The name refers to that shared subject, and it explains why such different disciplines belong in one curriculum.", 1),
        ("how decisions are made within them and how people design them.", "how decisions are made within them and how human-made systems are designed.", 1),
        ("Edgar Morin worked on how to know them without breaking them into pieces. The Santa Fe Institute drove much of the computational modeling used to study them today. The degree brings these traditions together with a practical aim: that you can understand",
         "Edgar Morin asked how to connect what specialization separates without losing sight of the parts or the whole. The Santa Fe Institute advanced the study of complex adaptive systems and agent-based models. The degree brings these traditions together so that you can understand", 1),
        ("<h3>Recognized within the UBA</h3><p>Passing the introductory course counts for six courses of the Ciclo Básico Común, the university's common first-year cycle.</p>",
         "<h3>Credit toward the CBC</h3><p>The proposal provides that passing the three introductory modules counts for six courses of the Ciclo Básico Común, the university's common first-year cycle. It works one way only, so having passed those CBC courses does not replace the introductory course.</p>", 1),
        ("<p>Its distinctive character lies in how it combines and sequences these components: scientific foundations for understanding, tools for deciding and workshops for building and testing what you learn.</p>",
         "<p>The degree combines scientific foundations for understanding, tools for deciding and workshops for building and testing what you learn.</p>", 1),
        ("<h2>One problem. Several disciplines. One decision.</h2>", "<h2>How disciplines come together on a concrete problem</h2>", 1),
        ("<p>The workshops bring these perspectives together: the challenge is to justify a decision and build something that can be tested.</p>",
         "<p>In the workshops these perspectives come together to justify a decision and build something that can be tested.</p>", 1),
        ("AI-assisted work requires traceability and verification of results.", "The proposal is that AI use is recorded and its results verified.", 1),
        ("<p>The curriculum combines independent demonstrations of understanding with AI-assisted activities.", "<p>The proposed teaching combines independent demonstrations of understanding with AI-assisted activities.", 1),
        ("<p>The proposal is intended for students interested in combining scientific education, technological development and an understanding of social and institutional problems.</p>",
         "<p>This degree is for you if you want to combine scientific education, technological development and an understanding of social and institutional problems.</p>", 1),
        ('<div class="admissions-status"><strong>Proposal status</strong><p>This website presents an academic proposal. The curriculum is to take effect upon approval by the Superior Council of the University of Buenos Aires. This page does not announce approval or open enrollment.</p></div>',
         '<div class="admissions-status"><strong>Requirements</strong><p>To enter you need a completed secondary education. Exceptionally, people over 25 without it can enter by passing the assessments set by the regulations. To graduate you must pass the introductory course, the 39 courses and workshops and the Final Integrative Project, and demonstrate an advanced level of English.</p></div>', 1),
        ("or starting your own company. Proposed professional scope", "or starting your own company. When a task is legally reserved for another degree, it is done in a team with those professionals. Proposed professional scope", 1),
    ],
}
for l, reps in R.items():
    p = D / f"new-doc-{l}.html"
    s = p.read_text()
    for a, b, n in reps:
        assert s.count(a) == n, (l, a[:70], s.count(a))
        s = s.replace(a, b)
    p.write_text(s)
print("ok")
