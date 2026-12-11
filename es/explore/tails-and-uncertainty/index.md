# Colas e incertidumbre

> Qué se puede y qué no se puede saber a partir de los datos: reconocer colas de ley de potencia, cuándo promediar muestras deja de converger, promedios temporales contra promedios de ensamble y ergodicidad, el estimador de Hill del índice de cola, la desaceleración crítica y la forma de burbuja más rápida que exponencial de LPPLS.

Author: Federico Carrone
URL: https://federicocarrone.com/es/explore/tails-and-uncertainty/

Nueve simulaciones sobre los límites de la inferencia. Las seis primeras muestran
qué les hacen las colas pesadas y la composición a las herramientas de siempre:
el promedio, la muestra, la esperanza, la tasa de crecimiento, el tamaño de una
apuesta y el precio de un seguro. Las tres últimas son intentos de detectar algo antes de
que pase, y cada una viene con una razón concreta por la que detectarlo es más
difícil de lo que parece.

Dos advertencias que valen especialmente para esta página. El estimador de colas
genera sus propias muestras sintéticas y no acepta tus datos. La última demo
dibuja una curva más rápida que exponencial a partir de parámetros que elegís
vos y no se ajusta a precios de mercado. Ninguna de las dos es un detector, y la
segunda es fácil de confundir con uno.

## Reconocer una cola pesada {#power-law}

**¿Cómo te darías cuenta, mirándola, de que una distribución tiene cola pesada?**

*[Figura interactiva (fixed_point_sim): ver la versión web.]*

*Probá esto.* Pasá de una a otra y mirá el extremo derecho. Ser recta en ejes
log-log es la firma; la curva hacia abajo es una cola liviana que se queda sin
eventos grandes.

*Supuestos y límites.* Recta en log-log es una pista, no una prueba. Las
lognormales se ven rectas en un rango, y la cola es justo donde tenés menos
observaciones, así que al ojo se le pide que juzgue la parte más ruidosa.

[Ensayo: Leyes de potencia, Extremistán y no ergodicidad](https://federicocarrone.com/es/series/fixed-point-ladder/power-laws-extremistan-and-non-ergodicity/) · [Código](https://federicocarrone.com/js/fixed-point-sims.js)

## Cuando promediar deja de funcionar {#sampling}

**¿Cuántas observaciones hacen falta para que la media signifique algo?**

*[Figura interactiva (fixed_point_sim): ver la versión web.]*

*Probá esto.* Corré las dos el tiempo suficiente como para que la media
gaussiana se vea plana. La media de Pareto va a seguir saltando, y cada salto es
una sola observación nueva que reescribe toda la historia.

*Supuestos y límites.* Con un índice de cola menor que dos, la varianza es
infinita y la media muestral no tiene un objetivo fijo al que converger. Eso es
una propiedad del generador de acá; establecerlo para datos reales es el
problema difícil del que trata la demo siguiente.

[Ensayo: Leyes de potencia, Extremistán y no ergodicidad](https://federicocarrone.com/es/series/fixed-point-ladder/power-laws-extremistan-and-non-ergodicity/) · [Código](https://federicocarrone.com/js/fixed-point-sims.js)

## Promedios temporales contra promedios de ensamble {#ergodicity}

**¿El resultado promedio es el resultado que tenés que esperar?**

*[Figura interactiva (fixed_point_sim): ver la versión web.]*

*Probá esto.* Mirá cómo se separan las dos líneas. La media del ensamble sube
gracias a unas pocas trayectorias, mientras que el camino que vive de verdad un
participante típico no va a ningún lado. Los dos números son correctos;
responden preguntas distintas.

*Supuestos y límites.* Es un proceso multiplicativo específico, sin barrera de
ruina. La brecha entre promedios temporales y de ensamble es una propiedad de la
dinámica multiplicativa, no un hecho universal sobre los promedios.

[Ensayo: Leyes de potencia, Extremistán y no ergodicidad](https://federicocarrone.com/es/series/fixed-point-ladder/power-laws-extremistan-and-non-ergodicity/) · [Código](https://federicocarrone.com/js/fixed-point-sims.js)

## El arrastre de la volatilidad {#volatility-drag}

**¿Por qué una inversión que promedia 10% anual se compone a menos?**

*[Figura interactiva (fixed_point_sim): ver la versión web.]*

*Probá esto.* Dejá el retorno promedio en 10% y mové la volatilidad de 0% a 40%. Con 0% todas las trayectorias son la línea roja. Con 20% el inversor mediano se compone cerca del 8%, con 40% cerca del 2%. El retorno promedio no cambió nunca.

*Supuestos y límites.* Los retornos anuales salen de una distribución normal con un piso de −95%, independientes cada año. Los retornos reales tienen colas pesadas y asimetría, que alejan el arrastre de σ²/2 en las dos direcciones; el ensayo contrasta la fórmula con cuarenta monedas reales.

[Ensayo: El arrastre de la volatilidad](https://federicocarrone.com/es/series/one-path/volatility-drag/) · [Código](https://federicocarrone.com/js/fixed-point-sims.js)

## El criterio de Kelly {#kelly-growth}

**¿Qué parte de tu riqueza conviene apostar cuando las probabilidades están a tu favor?**

*[Figura interactiva (fixed_point_sim): ver la versión web.]*

*Probá esto.* Empezá en 25% y contá los jugadores que quedan arriba después de cien rondas. Pasá a 50%: la tasa de crecimiento es exactamente cero, y las trayectorias se abren mucho sin nada que mostrar. Con 100%, casi todos los jugadores terminan muy por debajo de donde empezaron, en una apuesta con valor esperado positivo.

*Supuestos y límites.* Una sola moneda conocida, tiradas justas, rondas independientes y ningún otro ingreso. Kelly es óptimo solo si conocés las probabilidades; con una ventaja estimada, apostar una fracción de Kelly es más seguro que apostar más.

[Ensayo: El criterio de Kelly](https://federicocarrone.com/es/series/one-path/kelly-criterion/) · [Código](https://federicocarrone.com/js/fixed-point-sims.js)

## El seguro como trato donde ganan los dos {#insurance}

**¿Un contrato que una de las partes pierde en promedio puede hacer más ricas a las dos?**

*[Figura interactiva (fixed_point_sim): ver la versión web.]*

*Probá esto.* Empezá con la aseguradora en 10. Todas las primas de la franja verde están por encima de la pérdida esperada de 0,5, así que la aseguradora gana en promedio, y el armador igual crece más rápido. Subí la riqueza de la aseguradora y la franja se corre hacia 0,5. Bajala por debajo de alrededor de 1,5 y la franja desaparece.

*Supuestos y límites.* Un armador con riqueza 2 que enfrenta una pérdida de 1 con probabilidad un medio, una aseguradora, una póliza, un período. Las aseguradoras reales juntan muchas pólizas independientes, lo que solo ensancha la franja.

[Ensayo: Por qué el seguro hace más ricas a las dos partes](https://federicocarrone.com/es/series/one-path/insurance/) · [Código](https://federicocarrone.com/js/fixed-point-sims.js)

## Estimar el índice de cola {#tail-estimator}

**¿Con cuánta precisión podés determinar qué tan pesada es una cola?**

*[Figura interactiva (tail_estimator): ver la versión web.]*

*Probá esto.* Mové el umbral por todo su rango y mirá cómo la estimación se mueve
con él. No hay ningún umbral a partir del cual la respuesta deje de depender del
umbral: ese es el hallazgo, no una falla de la demo.

*Supuestos y límites.* **Esto genera 500 muestras sintéticas de Pareto con un
índice de cola conocido; no lee datos que vos le des.** El estimador de Hill
supone que la cola es exactamente Pareto por encima del corte, y negocia sesgo
contra varianza: un umbral bajo contamina la estimación con el cuerpo de la
distribución, uno alto deja muy pocos puntos. Acá la respuesta verdadera se
conoce, que es el único lujo que los datos reales nunca te dan.

[Ensayo: Los límites del conocimiento](https://federicocarrone.com/es/series/edge-of-chaos/the-limits-of-knowing/) · [Código](https://federicocarrone.com/js/tail-estimator.js)

## Desaceleración crítica {#slowing}

**¿Un sistema te avisa antes de volcarse?**

*[Figura interactiva (slowing): ver la versión web.]*

*Probá esto.* Aplaná el valle por etapas. Las perturbaciones no cambian en ningún
momento; lo que cambia es cuánto tarda la recuperación, cuánto deambula el
estado y cuánto se parece cada momento al anterior.

*Supuestos y límites.* La desaceleración crítica es una firma real de que se
acerca una bifurcación, y en la práctica es un detector débil. También aparece
sin que después venga ninguna transición, necesita registros largos y limpios
para medirse, y un sistema puede volcarse por un shock tan grande que no le
importa qué tan estable era el valle.

[Ensayo: Por qué la calma es peligrosa](https://federicocarrone.com/es/series/edge-of-chaos/why-the-calm-is-dangerous/) · [Código](https://federicocarrone.com/js/slowing.js)

## Una forma más rápida que exponencial {#lppls}

**¿Cómo se ve una burbuja, y alcanza la forma para actuar?**

*[Figura interactiva (lppls): ver la versión web.]*

*Probá esto.* Subí el exponente de retroalimentación hasta que el crecimiento le
gane al exponencial, y mirá cómo las oscilaciones se comprimen hacia el tiempo
crítico. Ahora mové el tiempo crítico: la curva se acomoda a casi cualquier
valor que elijas, y esa es la debilidad de todo el enfoque.

*Supuestos y límites.* **Esto dibuja una curva a partir de parámetros que elegís
vos. No se ajusta a datos de mercado.** En palabras del archivo de código: el
marcador del tiempo crítico es un parámetro frágil del modelo, no la afirmación
de que los crashes reales se puedan predecir con la curva. Ajustados sobre
precios reales, los tiempos críticos de LPPLS son famosos por su inestabilidad
entre ventanas: cada reajuste mueve la fecha predicha, y una predicción que se
mueve no es una predicción.

[Ensayo: Más rápido que exponencial](https://federicocarrone.com/es/series/edge-of-chaos/faster-than-exponential-can-you-see-a-crash-coming/) · [Código](https://federicocarrone.com/js/lppls.js)
