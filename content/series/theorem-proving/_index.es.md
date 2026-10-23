+++
title = "Demostración de teoremas"
sort_by = "date"
template = "series-overview.html"
page_template = "series-episode.html"
generate_feeds = true
weight = 1
insert_anchor_links = "left"
description = "Una demostración es un programa y un teorema es un tipo. Esta serie construye esa idea desde Curry-Howard hasta un pequeño demostrador en Python, un mini-Lean en Julia y demostraciones reales en Lean 4."
[extra]
subtitle = "De tipos y programas a pruebas verificadas por máquinas"
meta_description = "Una prueba es un programa y un teorema es un tipo. La serie va de Curry-Howard a un prover en Python, un mini-Lean en Julia y pruebas en Lean 4."
source_hash = "0c88700a922a3ad0"
complete = true
header_image = "/images/photos/bombe-rebuild-bletchley.webp"
header_image_caption = "La Bombe de Turing y Welchman reconstruida en Bletchley Park, Inglaterra. Foto: Mike Peel, CC BY-SA 4.0, vía Wikimedia Commons."
header_image_note = "La Bombe recorría configuraciones de Enigma y descartaba cada una que contradijera un fragmento de texto supuesto. Es un caso temprano de la idea detrás de esta serie: un razonamiento escrito con la precisión suficiente para que una máquina lo verifique."
header_image_alt = "La parte trasera abierta de una gran máquina electromecánica: filas de tambores de rotores metálicos a la izquierda y bastidores de relés con cableado rojo a la derecha"
machine_translated = true
+++

Una demostración es un programa. Un teorema es un tipo. Una vez que lo ves no lo podés dejar de ver, y mucho de lo que parecen dos campos separados resulta ser un solo campo fotografiado desde dos lados.

La mayoría de la gente que escucha hablar de la correspondencia de Curry-Howard la archiva como una curiosidad. Es la razón por la que un demostrador de teoremas (theorem prover) moderno tiene estructuralmente la misma forma que un pequeño compilador funcional. Un núcleo confiable chiquito. Un puñado de axiomas. Un type checker haciendo aritmética sobre proposiciones. Todo lo demás es azúcar encima.

La serie construye la idea de cuatro maneras:

1. **Las proposiciones son tipos.** Qué dice realmente Curry-Howard, y por qué cambia cómo leés tanto programas como demostraciones.
2. **Un pequeño demostrador en Python.** Un lenguaje de términos, un verificador y un kernel de confianza, escritos de forma explícita para que la arquitectura no se pueda esconder.
3. **Un mini-Lean en Julia.** Guillermo Angeris mete un demostrador que funciona en 61 líneas de Julia apoyándose en el sistema de tipos. Seis axiomas, y el compilador hace el resto.
4. **Escribir demostraciones en Lean.** Los mismos tres teoremas del demostrador en Python, ahora en Lean 4. La versión que realmente usás.

Curry y Howard notaron el patrón. Martin-Löf construyó una lógica a partir de él. Lean es donde vive hoy. Empezá por el principio si querés la idea primero; empezá por el episodio dos si preferís ver la construcción y dejar que la idea salga sola.
