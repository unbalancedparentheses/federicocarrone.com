+++
title = "Concrete"
sort_by = "date"
template = "series-overview.html"
page_template = "series-episode.html"
generate_feeds = true
weight = 1
insert_anchor_links = "left"
description = "Concrete es un lenguaje de sistemas hecho para que el compilador pueda decir algo más que compila o no compila. Tipos lineales, capabilities (capacidades) explícitas, limpieza visible, contratos en el código fuente y evidencia de prueba verificada en Lean convierten el comportamiento oculto de un programa en hechos que el compilador puede exponer."
[extra]
meta_description = "Concrete es un lenguaje de sistemas cuyo compilador reporta hechos, no solo pasa o falla: tipos lineales, capabilities, contratos y pruebas en Lean."
source_hash = "695fc6f5e9ad7e37"
complete = false
core_problem = "Los lenguajes de sistemas pueden garantizar seguridad y aun así ocultar demasiado de lo que el código realmente hace. La asignación de memoria (allocation), la autoridad, la limpieza (cleanup) y las fronteras de confianza (trust boundaries) suelen quedar desparramadas entre detalles de implementación, convenciones y herramientas."
existing_failures = "Los lenguajes mainstream suelen resolver esto agregando más maquinaria o apoyándose en las normas del ecosistema. Eso ayuda en algunas dimensiones y perjudica en otras: más comportamiento oculto, más interacción entre features y menos estructura legible para el compilador."
our_approach = "Concrete toma el camino opuesto: un lenguaje más chico con capabilities explícitas, ownership lineal, limpieza visible y un compilador diseñado para exponer hechos semánticos de forma lo bastante directa como para servir a la auditoría, a la prueba y a la mejora automatizada."
header_image = "/images/photos/hoover-dam-concrete-pour.webp"
header_image_caption = "Colado de hormigón en un bloque de la sección central de la represa Hoover, Black Canyon, Nevada-Arizona, julio de 1933. Foto: fotógrafo desconocido del U.S. Bureau of Reclamation, dominio público, vía Wikimedia Commons (National Archives 293921)."
header_image_note = "La represa Hoover se coló de a un bloque acotado por vez, cada encofrado dimensionado para que los ingenieros pudieran saber cómo iba a fraguar y a soportar carga cada sección. Concrete, el lenguaje, encara el código de la misma manera: unidades chicas y explícitas cuyo comportamiento el compilador puede enunciar."
header_image_alt = "Obreros con casco esparcen hormigón fresco dentro de un encofrado de madera mientras un balde de ocho yardas cúbicas cuelga de un cablecarril arriba, con la pared de roca del cañón detrás"
machine_translated = true
+++

Los lenguajes de sistemas mainstream se volvieron enormes, pero el compilador sigue diciendo casi siempre una de dos cosas: compila o no compila. Los caminos de asignación de memoria (allocation), la autoridad, la limpieza (cleanup), los lifetimes, las fronteras de confianza (trust boundaries): la mayor parte de lo que el programa realmente hace queda justo afuera de lo que el compilador tiene permitido decirte.

Concrete está construido al revés. Un lenguaje de superficie más chico. Tipos lineales. Borrowing acotado por regiones. Capabilities (capacidades) explícitas. Limpieza visible. Contratos en el código fuente (source contracts) y evidencia verificada en Lean. Cada restricción está ahí para hacer visible algo, de modo que el compilador pueda responder preguntas que otros compiladores suelen dejarle a la revisión de código.

La serie es el argumento a favor de esa apuesta. Ocho ensayos, cada uno encarándola desde un ángulo distinto:

1. [**Por qué existe Concrete.**](@/series/concrete/2025-12-26-the-concrete-programming-language-systems-programming-for-formal-reasoning/index.es.md) Qué les falta a los lenguajes que ya tenemos, y por qué hacer uno más chico es la jugada.
2. [**La gran visión de Rust, la respuesta de Concrete.**](@/series/concrete/2026-03-09-rusts-grand-vision-and-concretes-answer/index.es.md) En qué acierta el debate sobre efectos en Rust, y dónde un lenguaje más chico termina con respuestas más limpias.
3. [**La trampa de los datos de entrenamiento de la IA.**](@/series/concrete/2026-03-11-ai-wont-save-your-language-unless-you-design-for-it/index.es.md) Por qué los ecosistemas de lenguajes están quedando atrapados por los datos que dejan atrás, y cómo Concrete está diseñado para escapar de eso.
4. [**Probar programas de Concrete en Lean.**](@/series/concrete/2026-03-12-proving-systems-code-in-lean/index.es.md) La entrada original de la hoja de ruta de pruebas, ahora actualizada con lo que se concretó: contratos en el código fuente, estado de prueba, detección de pruebas desactualizadas (stale) y ejemplos verificados en Lean.
5. [**Cuando el compilador es el oráculo.**](@/series/concrete/2026-03-20-when-the-compiler-is-the-oracle/index.es.md) La demostración más directa de la serie: un compilador que responde preguntas semánticas, no solo sintácticas.
6. [**Lo que Concrete empeora.**](@/series/concrete/2026-03-24-what-concrete-makes-worse/index.es.md) La lista honesta de concesiones (trade-offs). Los lenguajes más chicos cuestan algo.
7. [**Un compilador que produce hechos.**](@/series/concrete/2026-04-09-a-fact-producing-compiler/index.es.md) Hacia dónde va esto: compiladores que emiten hechos legibles por máquina sobre autoridad, evidencia de prueba, confianza y riesgo en tiempo de ejecución, no solo binarios.
8. [**Etiquetas nutricionales para la confianza.**](@/series/concrete/2026-06-13-nutrition-labels-for-trust/index.es.md) Vitalik Buterin quiere que el software venga con una lista de sus dependencias de confianza; así es como un compilador que produce hechos ya arma la mitad de esa etiqueta que corresponde a la máquina y a la matemática.

Si querés la tesis, empezá por el uno. Si querés ver la apuesta en concreto, saltá al cinco y después volvé: el ensayo del compilador como oráculo es donde todo se vuelve legible de una sola vez.
