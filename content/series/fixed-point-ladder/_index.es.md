+++
title = "Cuando las reglas se repiten: la escalera del punto fijo"
sort_by = "date"
template = "series-overview.html"
page_template = "series-episode.html"
generate_feeds = true
weight = 6
draft = false
insert_anchor_links = "left"
description = "Una serie en siete partes sobre reglas repetidas, puntos fijos, atractores, caos, fractales, leyes de potencia, no ergodicidad, teoría de números, autorreferencia, la vida y los mercados."
[extra]
meta_description = "Siete partes sobre reglas que se repiten: puntos fijos, atractores, caos, fractales, leyes de potencia, ergodicidad, autorreferencia, la vida y los mercados."
subtitle = "Reglas repetidas, de la estabilidad al caos y la autorreferencia"
source_hash = "4398ec9d1d414c7d"
header_image = "/images/photos/romanesco-broccoli.webp"
header_image_caption = "Una cabeza de brócoli romanesco. Foto: Ivar Leidus, CC BY-SA 4.0, vía Wikimedia Commons."
header_image_note = "Cada florete es una copia más chica de la cabeza entera, y cada uno de sus floretes otra copia más chica. La planta es una sola regla de crecimiento aplicada a su propio resultado, que es la escalera que sube esta serie."
header_image_alt = "Una cabeza de brócoli romanesco verde lima hecha de conos en espiral, cada uno formado por conos en espiral más chicos"
complete = true
math = true
machine_translated = true
+++

Empezá con una regla y aplicala otra vez. A veces la regla se asienta. A veces cicla. A veces pliega el espacio de estados hasta que aparece el caos. A veces el objeto invariante ya no es un punto sino un conjunto, una ley de probabilidad, un tipo, un programa, una demostración, un linaje o un régimen de mercado.

Esta serie sigue esa forma a través de varios mundos matemáticos. No estoy tratando de probar que un mercado, una demostración, un fractal y un organismo sean en secreto la misma cosa. No lo son. El patrón útil es más chico y más raro: una y otra vez, te preguntás sobre qué espacio actúa una regla, qué hace la regla y qué sobrevive a que actúen sobre ello.

Leé los ensayos en orden. La expresión "punto fijo" (fixed point) cambia de nivel a medida que avanza la serie. Al principio significa un número que una función deja sin cambios. Después pasa a ser un punto, un ciclo o una cuenca en un espacio de estados. Después un conjunto fractal, una distribución de probabilidad, una ley de escala, un toro, una oración, un programa, un tipo, un linaje y, al final, un régimen de mercado. Los objetos cambian. La pregunta vuelve siempre:

> ¿qué transformación actúa acá, y qué objeto deja invariante?

No necesitás cada detalle de los teoremas en una primera lectura. Seguí tres cosas: el **espacio**, la **transformación** y el **objeto invariante**. Con eso alcanza para seguir el ascenso. Las demostraciones y las fórmulas están ahí para cuando quieras la versión más difícil.

En realidad hay dos tipos de repetición en la serie. El primero es la iteración común: aplicás una regla una y otra vez y mirás en qué se asienta. El segundo es la autorreferencia: un sistema se vuelve lo bastante rico como para representar algo sobre sí mismo, y después actúa sobre esa representación. Mantenerlos separados evita un montón de malas metáforas.

Dos ejemplos mantienen honesta la metáfora. La aritmética de Peano es lo bastante expresiva como para hablar de sus propias oraciones, pero no fluctúa; la autorreferencia le da oraciones de Gödel, no colas pesadas. Una pila de arena te da avalanchas libres de escala, pero no representa nada. La iteración da puntos fijos de estado. La autorreferencia da puntos fijos de descripción. La biología y los mercados se vuelven interesantes porque las dos cosas están presentes a la vez: el sistema tiene dinámica, y algunas de sus descripciones internas se realimentan en esa dinámica.

## El argumento completo {#the-whole-argument}

La serie es larga, así que acá está el recorrido antes de que empiecen los detalles. Cada ensayo elige un espacio, elige una transformación y pregunta qué deja invariante. La aritmética está en el medio porque pertenece a los dos lados: mide la recurrencia en la dinámica y le permite a la sintaxis codificarse a sí misma en la lógica.

**Motor A, iteración.**

> repetición → invariancia → puntos fijos de estado → atractores → bifurcaciones → caos → conjuntos invariantes → medidas invariantes → invariancia de escala → leyes de potencia → dominio de los extremos → no ergodicidad → recurrencia → aritmética

**Motor B, autorreferencia.**

> aritmética → codificación → autorreferencia → puntos fijos representacionales o imposibilidad → recursión e indecidibilidad

**Aplicaciones.**

> la vida y los mercados, los sistemas donde interactúan los dos motores.

La expresión "punto fijo" aparece dos veces a propósito. La primera vez significa un **punto fijo de estado**: un punto $x^\star$ que una regla dinámica deja sin cambios, $f(x^\star)=x^\star$. La segunda vez significa un **punto fijo representacional**: una oración, un programa, una demostración, un tipo o una construcción que se pliega sobre su propia descripción. La misma ecuación abstracta, $T(x)=x$, en otro nivel. La primera pertenece al Motor A, la iteración. La segunda pertenece al Motor B, la autorreferencia.

> La escalera empieza con puntos fijos de la dinámica y termina con puntos fijos de la autorreferencia. La misma forma abstracta, un nivel más arriba.

Leído de izquierda a derecha, ese es el ascenso. Las reglas repetidas crean objetos invariantes. El más simple es un punto fijo; una vez que los estados cercanos caen en él, se vuelve un atractor (attractor). Variá un parámetro y los atractores nacen, se mueven, se dividen o desaparecen. Llevá eso lo bastante lejos y obtenés caos. El caos no elimina la invariancia; deja atrás invariantes más raros: conjuntos fractales en el espacio de estados y medidas invariantes en el espacio de probabilidad. Esas medidas llevan a la invariancia de escala y a las leyes de potencia. Las leyes de potencia mueven la importancia hacia los extremos. Los extremos a lo largo del tiempo rompen la comodidad de los promedios de conjunto (ensemble averages). Una sola trayectoria te obliga entonces a prestarle atención a la recurrencia, y la recurrencia trae la aritmética a la historia. La misma aritmética puede codificar sintaxis, y una vez que la sintaxis puede hablar de sí misma toda la serie sube un nivel: oraciones de Gödel, quines, tipos recursivos y programas indecidibles. La vida y los mercados son donde los dos tipos de repetición corren juntos.

Una advertencia antes del ascenso. **Estas flechas son el camino que toma esta serie, no un conjunto de leyes causales universales.** Dichas con cuidado, las afirmaciones reales son más débiles, y más útiles:

- la iteración no lineal *puede* crear caos;
- la invariancia de escala *crea* formas de ley de potencia;
- las leyes de potencia *pueden* volver inestables los promedios a lo largo del tiempo;
- la recurrencia *trae* la aritmética;
- codificar la sintaxis *habilita* la autorreferencia;
- la autorreferencia *fuerza* un punto fijo, o prueba que uno es imposible.

Así que leé la cadena como una ruta por el terreno, no como un teorema. Cada flecha se construye, y se matiza, en el ensayo que le corresponde.

## Glosario breve {#short-glossary}

**Punto fijo.** Un objeto que una transformación deja sin cambios: $T(x)=x$.

**Atractor.** Un estado, ciclo, conjunto o distribución al que se acercan con el tiempo las trayectorias cercanas.

**Medida invariante.** Una distribución de probabilidad que la dinámica deja sin cambios.

**Bifurcación.** Un cambio cualitativo en la estructura de atractores a medida que cambia un parámetro.

**Renormalización.** Una transformación que vuelve más grueso (coarse-grains) un sistema y lo reescala, y que a menudo revela puntos fijos en un espacio de funciones o de distribuciones.

**Ley de potencia.** Una relación invariante de escala como $P(X>x)\sim x^{-\alpha}$.

**Ergodicidad.** La condición bajo la cual los promedios temporales y los promedios de conjunto coinciden.

**Resonancia.** Una relación casi entera entre frecuencias que puede amplificar perturbaciones.

**Diagonalización.** Un movimiento de autoaplicación: construir un objeto alimentando una regla con su propio código o índice.

**Clausura representacional.** El momento en que un sistema puede representar lo suficiente de sus propias expresiones, reglas o mapas como para que la autorreferencia se vuelva posible.

## Lo que esto no está diciendo {#what-this-is-not-saying}

No todo punto fijo es estable. Algunos puntos fijos existen algebraicamente pero repelen a las trayectorias cercanas.

No todo atractor es un punto. Ciclos, atractores extraños, medidas invariantes y regímenes pueden ser el objeto invariante.

No todo fractal produce una ley de potencia, y no toda ley de potencia viene de un fractal.

No toda ley de potencia prueba criticidad. El escalamiento puede venir de varios mecanismos.

No toda autorreferencia es paradoja. Algunas autorreferencias producen recursión, quines y puntos fijos útiles.

Los mercados no son literalmente categorías de Lawvere, y los organismos no son puntos matemáticos estáticos. La serie usa el lenguaje de los puntos fijos para identificar transformaciones e invariantes, no para borrar los mecanismos propios de cada dominio.

Son siete ensayos:

1. **Puntos fijos y atractores.** Reglas repetidas, contracciones de Banach, familias de puntos fijos, iteración de Newton, atractores, cuencas, bifurcaciones, diagramas de telaraña (cobweb) y el mapa logístico.
2. **Caos, fractales y renormalización.** Duplicación de período, universalidad de Feigenbaum, atractores extraños, geometría fractal, sistemas de funciones iteradas y puntos fijos de renormalización.
3. **Leyes de potencia, Extremistán y no ergodicidad.** Invariancia de escala, colas pesadas (fat tails), promedios inestables, el TCL y los puntos fijos estables de Lévy, criticidad autoorganizada, Kelly y promedios temporales.
4. **Teoría de números y la aritmética de la recurrencia.** Recurrencia, resonancia, fracciones continuas, el mapa de Gauss, la teoría KAM, aproximación diofántica y toros invariantes. La aritmética como la bisagra entre los dos motores.
5. **Lógica, autorreferencia y teoría de categorías.** Numeración de Gödel, el lema diagonal, Turing, quines, el combinador Y, tipos recursivos, coálgebras y el teorema del punto fijo de Lawvere.
6. **La vida como doble punto fijo.** Homeostasis, desarrollo, evolución, ADN, autorreproducción, y por qué la biología está donde los atractores dinámicos se encuentran con la autodescripción.
7. **Los mercados como puntos fijos reflexivos.** Reflexividad, ecosistemas de estrategias, estadísticas de retornos libres de escala, no ergodicidad, histéresis y las crisis como cambios de régimen.

Esta es la columna vertebral antes de los detalles:

| Ensayo | Espacio | Transformación | Objeto invariante | Modo de falla |
| --- | --- | --- | --- | --- |
| Puntos fijos y atractores | Espacio de estados | Mapa repetido $x_{n+1}=f(x_n)$ | Punto fijo, ciclo, cuenca, atractor | Inestabilidad, bifurcación, cuenca equivocada |
| Caos y fractales | Espacio de estados o de mapas | Dinámica de estirar y plegar, renormalización | Atractor extraño, conjunto fractal, función de escala universal | Dependencia sensible, horizonte de predicción |
| Leyes de potencia y no ergodicidad | Distribuciones y trayectorias de riqueza | Reescalamiento, multiplicación a lo largo del tiempo | Exponente de cola, tasa de crecimiento del promedio temporal | Extremos, ruina, desajuste entre conjunto y tiempo |
| Teoría de números y autorreferencia | Frecuencias, sintaxis, programas, tipos | Recurrencia, codificación, diagonalización | Toro que sobrevive, oración autorreferencial, quine, tipo recursivo | Resonancia, indecidibilidad, paradoja |
| La vida | Estado del organismo más genoma | Realimentación disipativa más autorreproducción | Doble punto fijo: atractor más autodescripción | Muerte, pérdida de canalización, inestabilidad desbocada |
| Los mercados | Precios más ecosistema de estrategias | Creencias que se vuelven operaciones que se vuelven precios | Punto fijo reflexivo de modelos, flujos y precios | Crashes, histéresis, liquidación forzada, ruina |

La lección práctica es incómoda: los sistemas que actúan sobre sí mismos rara vez se comportan como promedios independientes. Se organizan alrededor de estructuras invariantes, y esas estructuras determinan qué se puede predecir, qué puede sobrevivir y qué se puede romper.

Las veinte simulaciones construidas para esta serie están reunidas en [Explore](/es/explore/), cada una con la pregunta que responde y lo que supone: [caos y puntos fijos](/es/explore/chaos-and-fixed-points/), los [modelos de realimentación y cascadas](/es/explore/feedback-and-cascades/) y [colas e incertidumbre](/es/explore/tails-and-uncertainty/).
