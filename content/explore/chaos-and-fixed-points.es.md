+++
title = "Caos y puntos fijos"
weight = 2
description = "Qué hace la iteración: contracción hacia un punto fijo, diagramas de telaraña, pérdida de estabilidad, el mapa logístico, la constante de Feigenbaum, el mapa tienda, el conjunto de Cantor, el paisaje de Waddington, el mapa de Gauss y las fracciones continuas, los divisores pequeños, los tipos de datos recursivos, el argumento diagonal y el teorema del punto fijo de Lawvere."
[extra]
meta_description = "Simulaciones interactivas de iteración: puntos fijos, diagramas de telaraña, el mapa logístico, Feigenbaum, el conjunto de Cantor y el teorema de Lawvere."
source_hash = "3a0e7824230e242a"
machine_translated = true
demos = [
  "contraction|Contracción hacia un punto fijo",
  "cobweb|Leer la iteración en un gráfico",
  "stability|Perder la estabilidad",
  "logistic|El mapa logístico",
  "feigenbaum|La constante de Feigenbaum",
  "tent|Estirar y plegar",
  "cantor|El conjunto de Cantor",
  "waddington-landscape|Una cuenca se vuelve dos",
  "gauss-map|Las fracciones continuas como dinámica",
  "small-divisors|Divisores pequeños",
  "recursive|Los tipos de datos como puntos fijos",
  "diagonal|El argumento diagonal",
  "lawvere|El teorema del punto fijo de Lawvere",
]
+++

Trece simulaciones sobre qué pasa cuando aplicás la misma regla una y otra vez.
Las primeras convergen. Después la convergencia falla de manera ordenada, y esa
falla ordenada resulta tener una estructura universal. Las últimas cuatro son la
misma idea en lógica y teoría de tipos, donde un punto fijo de la autoaplicación
es el eje sobre el que giran Gödel, Turing y Cantor. Todo acá es determinista:
no hay azar en ninguna parte de esta página.

## Contracción hacia un punto fijo {#contraction}

**¿Qué hace que un proceso repetido se estabilice?**

{{ fixed_point_sim(name="contraction", caption="Varios valores iniciales colapsan hacia el mismo punto fijo. La distancia a x* = 1 se reduce a la mitad en cada paso.") }}

*Probá esto.* Arrancá las corridas desde lugares muy distintos. Llegan al mismo
punto, y la distancia cae en el mismo factor en cada paso, sin importar dónde
empezaste.

*Supuestos y límites.* Esto es el teorema del punto fijo de Banach con un mapa
particular, y funciona porque ese mapa es una contracción. La mayoría de las
iteraciones no lo son, y nada de lo que hay acá te dice si una en particular lo
es.

[Ensayo: Puntos fijos y atractores](/es/series/fixed-point-ladder/fixed-points-and-attractors/) · [Código](https://federicocarrone.com/js/fixed-point-sims.js)

## Leer la iteración en un gráfico {#cobweb}

**¿Cómo ves el futuro de una iteración sin calcularlo?**

{{ fixed_point_sim(name="cobweb", caption="Un diagrama de telaraña dibuja la iteración directamente: te movés en vertical hasta y = f(x), en horizontal hasta y = x, y repetís.") }}

*Probá esto.* Seguí un paso por vez y mirá cómo se forma la escalera. Donde la
curva cruza la diagonal con poca pendiente, el camino entra en espiral; donde la
cruza con mucha pendiente, sale en espiral. La pendiente en el cruce es toda la
historia.

*Supuestos y límites.* Solo funciona para mapas deterministas de una dimensión.
Los sistemas de más dimensiones no tienen un dibujo equivalente, y eso es parte
de por qué cuesta más razonar sobre ellos.

[Ensayo: Puntos fijos y atractores](/es/series/fixed-point-ladder/fixed-points-and-attractors/) · [Código](https://federicocarrone.com/js/fixed-point-sims.js)

## Perder la estabilidad {#stability}

**¿Puede un punto fijo seguir existiendo después de que deja de importar?**

{{ fixed_point_sim(name="stability", caption="Mové r. El punto fijo sigue existiendo después de r = 3, pero |f'(x*)| cruza 1 y el punto deja de atraer a los estados cercanos.") }}

*Probá esto.* Pasá r por 3 despacio. El punto fijo no desaparece, sigue siendo
una solución, pero los estados cercanos dejan de ir hacia él, y eso lo vuelve
inobservable en la práctica.

*Supuestos y límites.* El test de la derivada es local. Te dice qué les pasa a
los estados que ya están cerca del punto fijo y nada sobre el comportamiento que
arranca lejos.

[Ensayo: Puntos fijos y atractores](/es/series/fixed-point-ladder/fixed-points-and-attractors/) · [Código](https://federicocarrone.com/js/fixed-point-sims.js)

## El mapa logístico {#logistic}

**¿Cómo una regla sin nada de azar produce algo que parece aleatorio?**

{{ fixed_point_sim(name="logistic", caption="Los estados de largo plazo del mapa logístico se dividen de una rama en dos, cuatro, ocho, y después en una nube caótica con ventanas periódicas.") }}

*Probá esto.* Subí r de a poco y contá las ramas: una, dos, cuatro, ocho, y
después una nube. Después buscá adentro de la nube las ventanas periódicas,
donde el orden vuelve sin aviso.

*Supuestos y límites.* Es completamente determinista. La irregularidad es
sensibilidad a las condiciones iniciales, no ruido: el mismo punto de partida da
siempre el mismo camino. Esa diferencia importa, porque los datos reales tienen
las dos cosas.

[Ensayo: Caos, fractales y renormalización](/es/series/fixed-point-ladder/chaos-fractals-and-renormalization/) · [Código](https://federicocarrone.com/js/fixed-point-sims.js)

## La constante de Feigenbaum {#feigenbaum}

**¿El camino hacia el caos es el mismo en sistemas que no tienen nada que ver entre sí?**

{{ fixed_point_sim(name="feigenbaum", caption="Los intervalos sucesivos de duplicación de período se achican hacia la constante universal de Feigenbaum, delta ≈ 4,669.") }}

*Probá esto.* Medí la distancia entre duplicaciones sucesivas y sacá los
cocientes. Se acercan a 4,669, un número que aparece en canillas que gotean y
en fluidos con convección tanto como en este mapa.

*Supuestos y límites.* La universalidad vale para una clase: mapas unimodales
con un máximo cuadrático. Es un teorema real sobre una clase real, no la
afirmación de que todo sistema que se acerca al caos hace esto.

[Ensayo: Caos, fractales y renormalización](/es/series/fixed-point-ladder/chaos-fractals-and-renormalization/) · [Código](https://federicocarrone.com/js/fixed-point-sims.js)

## Estirar y plegar {#tent}

**¿Qué es el caos, geométricamente?**

{{ fixed_point_sim(name="tent", caption="El mapa tienda separa puntos cercanos y los vuelve a plegar dentro del intervalo. Esa es la geometría básica del caos acotado.") }}

*Probá esto.* Arrancá dos puntos separados por un pelo y avanzá. Estirar los
separa; plegar los mantiene dentro del intervalo. Divergir sin escaparse es todo
el mecanismo.

*Supuestos y límites.* Es lineal a trozos e idealizado, y eso es lo que hace
visible el mecanismo. Los sistemas suaves hacen lo mismo de forma menos legible.

[Ensayo: Caos, fractales y renormalización](/es/series/fixed-point-ladder/chaos-fractals-and-renormalization/) · [Código](https://federicocarrone.com/js/fixed-point-sims.js)

## El conjunto de Cantor {#cantor}

**¿Cómo se ve, de verdad, una estructura en todas las escalas?**

{{ fixed_point_sim(name="cantor", caption="Mové la cantidad de etapas. El conjunto de Cantor se arma repitiendo la misma regla de quitar, y deja dos copias a escala en cada etapa.") }}

*Probá esto.* Avanzá las etapas de a una. Cada etapa son dos copias achicadas de
la anterior: el conjunto es un punto fijo de su propia regla de construcción.

*Supuestos y límites.* El conjunto de Cantor real es el límite de infinitas
etapas. La pantalla muestra una aproximación finita, y los píxeles ponen un piso
a qué tan lejos se puede dibujar la autosimilitud.

[Ensayo: Caos, fractales y renormalización](/es/series/fixed-point-ladder/chaos-fractals-and-renormalization/) · [Código](https://federicocarrone.com/js/fixed-point-sims.js)

## Una cuenca se vuelve dos {#waddington-landscape}

**¿Cómo un sistema con un solo estado estable termina con dos?**

{{ fixed_point_sim(name="waddington-landscape", caption="Mové el parámetro de desarrollo. Una cuenca se vuelve dos, que es la imagen matemática más simple de un estado progenitor que se divide en destinos comprometidos.") }}

*Probá esto.* Pasá el parámetro por la división. Antes hay un solo lugar donde
terminar y la elección no existe. Después, el estado viejo es una cresta y el
resultado depende de para qué lado cae un empujoncito.

*Supuestos y límites.* El paisaje de Waddington era una metáfora; esto lo vuelve
concreto como una bifurcación de horquilla en una variable. La diferenciación
real involucra muchos genes que interactúan y no es unidimensional.

[Ensayo: La vida como doble punto fijo](/es/series/fixed-point-ladder/life-as-a-double-fixed-point/) · [Código](https://federicocarrone.com/js/fixed-point-sims.js)

## Las fracciones continuas como dinámica {#gauss-map}

**¿Qué tiene que ver aproximar un número con el caos?**

{{ fixed_point_sim(name="gauss-map", caption="Mové el número inicial y repetí la órbita. El mapa de Gauss G(x) = {1/x} genera los dígitos de la fracción continua, y muestra que la aproximación racional la maneja un sistema dinámico caótico.") }}

*Probá esto.* Cambiá apenas el número inicial y compará las secuencias de
dígitos. Divergen, y ese es el punto: la aritmética de la aproximación es una
órbita caótica.

*Supuestos y límites.* Punto flotante. Después de suficientes pasos, la órbita
calculada se fue por completo de la verdadera: una demostración honesta de
sensibilidad, y una razón para no leer los últimos dígitos como exactos.

[Ensayo: Teoría de números y la aritmética de la recurrencia](/es/series/fixed-point-ladder/number-theory-and-recurrence/) · [Código](https://federicocarrone.com/js/fixed-point-sims.js)

## Divisores pequeños {#small-divisors}

**¿Qué números son los más difíciles de aproximar con fracciones, y por qué importa?**

{{ fixed_point_sim(name="small-divisors", caption="Los valores chicos de |qω - p| son casi resonancias. La razón áurea evita denominadores excepcionalmente chicos mejor que muchos otros irracionales.") }}

*Probá esto.* Compará la razón áurea con un número que tenga un coeficiente
grande en su fracción continua. Las casi resonancias que toca el segundo son los
divisores pequeños que arruinan las series de perturbaciones.

*Supuestos y límites.* Es una ilustración de la aproximación diofántica sobre
un rango finito de denominadores, no la prueba de ningún resultado sobre ella.

[Ensayo: Teoría de números y la aritmética de la recurrencia](/es/series/fixed-point-ladder/number-theory-and-recurrence/) · [Código](https://federicocarrone.com/js/fixed-point-sims.js)

## Los tipos de datos como puntos fijos {#recursive}

**¿En qué sentido una lista es la solución de una ecuación?**

{{ fixed_point_sim(name="recursive", caption="Una lista finita se arma desplegando una y otra vez List(A) = 1 + A x List(A) hasta que el caso vacío corta la recursión.") }}

*Probá esto.* Desplegá paso a paso. Cada despliegue mete la definición dentro de
sí misma; el caso vacío es lo que hace que el proceso termine en vez de seguir
para siempre.

*Supuestos y límites.* Es un esquema de un álgebra inicial. Ignora la evaluación
estricta, la evaluación perezosa y la pregunta de qué ecuaciones de este tipo
tienen solución, y un type system real tiene que responder todo eso.

[Ensayo: Lógica, autorreferencia y teoría de categorías](/es/series/fixed-point-ladder/logic-self-reference-and-category-theory/) · [Código](https://federicocarrone.com/js/fixed-point-sims.js)

## El argumento diagonal {#diagonal}

**¿De dónde sale la autorreferencia?**

{{ fixed_point_sim(name="diagonal", caption="Un punto fijo autorreferencial aparece cuando una representación se le vuelve a dar a la regla que la interpreta.") }}

*Probá esto.* Seguí la construcción: una representación entra en la regla que
interpreta representaciones, y el resultado se refiere a sí mismo. No se mete
nada de contrabando: la autorreferencia la produce la retroalimentación.

*Supuestos y límites.* Es el esqueleto del argumento, no una prueba formal. La
versión de Gödel necesita aritmetización, que es la parte difícil y acá no se
muestra.

[Ensayo: Lógica, autorreferencia y teoría de categorías](/es/series/fixed-point-ladder/logic-self-reference-and-category-theory/) · [Código](https://federicocarrone.com/js/fixed-point-sims.js)

## El teorema del punto fijo de Lawvere {#lawvere}

**¿Hay un solo teorema debajo de Gödel, Turing y Cantor?**

{{ fixed_point_sim(name="lawvere", caption="Repetí el esqueleto categórico: la representación da la evaluación, la evaluación da la diagonal, y la diagonal o fuerza un punto fijo o prueba que la autorrepresentación completa era imposible.") }}

*Probá esto.* Repetí la cadena y fijate dónde se bifurca. O todo endomapa tiene
un punto fijo, o la representación que supusiste no puede existir. Los famosos
resultados de imposibilidad son la segunda rama.

*Supuestos y límites.* Supone una categoría cartesiana cerrada. Pasar del
enunciado abstracto a cualquier teorema de incompletitud concreto lleva un
trabajo real que esta repetición se saltea.

[Ensayo: Lógica, autorreferencia y teoría de categorías](/es/series/fixed-point-ladder/logic-self-reference-and-category-theory/) · [Código](https://federicocarrone.com/js/fixed-point-sims.js)
