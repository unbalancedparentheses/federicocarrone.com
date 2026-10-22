+++
title = "Una sola trayectoria"
sort_by = "date"
template = "series-overview.html"
page_template = "series-episode.html"
generate_feeds = false
in_search_index = false
weight = 1
insert_anchor_links = "left"
# Unpublished until the episodes leave draft: then remove render and in_search_index, and set generate_feeds = true.
render = false
description = "Vivís una sola trayectoria en el tiempo, no el promedio de todas. Textos cortos sobre ergodicidad, el arrastre de la volatilidad y el criterio de Kelly, con la matemática demostrada en Lean."
[extra]
source_hash = "ee2d24cda88ef408"
machine_translated = true
complete = false
header_image = "/images/photos/wilson-cloud-chamber-1912.webp"
header_image_caption = "Trazas de electrones arrancados por rayos X en la cámara de niebla de C. T. R. Wilson, publicadas en los Proceedings of the Royal Society, 1912. Dominio público, vía Wikimedia Commons."
header_image_note = "Cada traza es la trayectoria de una partícula, visible por las gotitas que fue dejando. La cámara nunca te muestra la partícula promedio, solo las trayectorias, y de eso se trata esta serie."
header_image_alt = "Trazas blancas, sinuosas y punteadas sobre un fondo negro, algunas largas y finas, otras cortas y amontonadas"
header_image_uncropped = true
+++

Casi todos los errores que veo en cómo la gente piensa la plata, el riesgo y las empresas vienen de una sola confusión. El resultado promedio entre muchas personas se trata como si fuera el resultado que una persona debería esperar. Cuando las cosas se suman, funciona. Cuando se componen, no, y casi todo lo que importa se compone.

Estos textos explican esa idea en piezas cortas, cada una con un ejemplo trabajado y una simulación para jugar:

1. **La ergodicidad, explicada.** Por qué el jugador promedio de un juego de monedas se hace rico mientras casi todos los jugadores se funden.
2. **El arrastre de la volatilidad.** Por qué tu retorno promedio exagera tu riqueza, y más o menos por cuánto.

La matemática detrás está demostrada en Lean 4, en [lean-ergodicity](https://github.com/unbalancedparentheses/lean-ergodicity): la desigualdad de Jensen para el logaritmo, el promedio temporal a lo largo de una trayectoria, el arrastre de la volatilidad con una cota de error explícita y el criterio de Kelly.

Las versiones largas están en [Leptokurtic](/es/series/leptokurtic/), sobre todo en [Las finanzas son geometría](/es/series/leptokurtic/at-the-core-of-finance-lies-geometry-in-the-end-its-all-jensens-inequality/).
