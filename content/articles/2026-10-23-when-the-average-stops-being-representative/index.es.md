+++
title = "Cuando el promedio deja de ser representativo"
slug = "when-the-average-stops-being-representative"
date = 2026-10-23
draft = true
description = "¿Qué sobrevive al promedio? Un modelo de volatilidad compartida conecta las colas pesadas, la no ergodicidad y la dependencia entre muchas dimensiones sin confundirlas."
[taxonomies]
keywords = ["ergodicity", "fat tails", "finance"]
[extra]
source_hash = "b699f1cee6592ccf"
math = true
machine_translated = true
header_image = "/images/photos/aleutian-vortices-2002.webp"
header_image_caption = "Vórtices de von Kármán sobre las islas Aleutianas de Alaska, 4 de julio de 2002. Imagen de Landsat 7, NASA/USGS, dominio público."
header_image_note = "El campo de nubes contiene muchos remolinos visibles, pero todos pertenecen a un flujo compartido. Contar estructuras no equivale a contar observaciones independientes. La imagen ilustra la dependencia; no demuestra que estas nubes sigan los modelos financieros del texto."
header_image_alt = "Imagen satelital de patrones de nubes en espiral, en tonos turquesa y ocre, sobre el océano cerca de las islas Aleutianas"
header_image_position = "center 50%"
+++

Mil activos. Cuarenta años de observaciones. Millones de transacciones. Cada cifra parece una razón para confiar en un promedio. Cada una deja una pregunta sin responder: ¿sobre qué promediamos, exactamente?

Mil activos pueden compartir una fuente de financiamiento. Cuarenta años pueden pertenecer a un régimen persistente. Millones de transacciones pueden decirnos mucho sobre las condiciones habituales y poco sobre los eventos que dominan las pérdidas.

Las colas pesadas, la no ergodicidad y la dependencia entre muchas dimensiones se encuentran en esta pregunta. Describen distintas formas en que más observaciones pueden no aportar la certeza que esperábamos. La conexión se vuelve precisa cuando preguntamos qué azar elimina el promedio, qué azar sobrevive y si los resultados extremos siguen bajo control.

<!-- more -->

## Una distribución, una dinámica y algo para medir

Una distribución de probabilidad asigna peso a los estados posibles. La dinámica determina qué estados visita una trayectoria. Un observable especifica qué medimos en cada estado: riqueza, retornos al cuadrado, temperatura o si se cruzó un umbral.

Son elecciones separadas. Una cola pertenece a la distribución de un observable. La ergodicidad pertenece a una dinámica junto con una medida de probabilidad invariante. La dimensión cuenta coordenadas; la dependencia determina cuánta variación independiente contienen.

Para un proceso estacionario y un observable integrable $f$, el teorema ergódico general establece

$$\frac1T\sum_{t=1}^{T}f(X_t)
\longrightarrow \mathbb{E}[f(X_0)\mid\mathcal I]
\qquad\text{casi seguramente}.$$

Acá $\mathcal I$ es la información invariante: eventos que no cambian cuando desplazamos la trayectoria en el tiempo. Recoge distinciones que la dinámica nunca borra. En un proceso ergódico esa información es trivial, y el límite es la esperanza habitual. En uno no ergódico, el límite puede depender del componente que ocupa tu trayectoria. Algunos observables pueden tener el mismo promedio en todos los componentes. Las [notas de Shalizi](https://www.stat.cmu.edu/~cshalizi/754/2006/notes/lecture-25.pdf) explican el teorema y sus supuestos.

Esto ya corrige sustancialmente la idea de que suficiente tiempo revela el promedio poblacional. Suficiente tiempo revela el promedio accesible a esa trayectoria. Que coincida con el poblacional es una pregunta matemática.

## Un modelo que conecta las tres cosas

Imaginemos muchos activos observados en muchas fechas. Sea

$$X_{t,i}=S Z_{t,i},$$

donde todos los $Z_{t,i}$ son gaussianos estándar independientes. La variable aleatoria positiva $S$ es independiente de ellos, se elige una sola vez y se comparte entre todas las fechas y todos los activos. Representa la volatilidad del mundo que nos tocó.

Condicionado a $S$, todo es simple: observaciones gaussianas independientes con varianza $S^2$. Entre mundos posibles, la volatilidad cambia.

Elegimos la distribución de $S$ mediante

$$S=\sqrt{\frac{\nu}{U}},\qquad U\sim\chi^2_\nu,\qquad \nu>2.$$

Equivalentemente, $S^2$ tiene distribución gamma inversa con forma y escala $\nu/2$. Cada $X_{t,i}$ tiene entonces distribución $t$ de Student con $\nu$ grados de libertad. La probabilidad de su cola bilateral decrece como una constante multiplicada por $x^{-\nu}$. Es la construcción habitual como mezcla de gaussianas con distintas escalas, descrita en la [documentación de Stan](https://mc-stan.org/docs/2_26/stan-users-guide/reparameterization-section.html).

La elección $\nu>2$ da un segundo momento finito. La comparación siguiente no surge de una varianza indefinida.

Entre mundos aparecen **colas pesadas**. La mayoría tiene volatilidad moderada; unos pocos tienen volatilidad muy grande. Mezclar sus distribuciones gaussianas produce colas de ley de potencia. Dentro de un mundo fijo, la distribución condicional es gaussiana.

A lo largo del tiempo aparece **no ergodicidad**. Condicionado al $S$ elegido, la ley de los grandes números da

$$\frac1T\sum_{t=1}^{T}X_{t,1}^2\longrightarrow S^2.$$

Pero entre mundos,

$$\mathbb{E}[X_{t,1}^2]=\mathbb{E}[S^2]=\frac{\nu}{\nu-2}.$$

La varianza observada a largo plazo conserva la escala elegida al azar. Este proceso estacionario no olvida qué mundo ocupa. Su media muestral sí converge a cero: mirar únicamente ese observable ocultaría la no ergodicidad.

Entre dimensiones aparece una **falla del autopromediado** (self-averaging). En una fecha fija,

$$\frac1N\sum_{i=1}^{N}X_{t,i}^2\longrightarrow S^2.$$

Una sección transversal arbitrariamente grande estima con mucha precisión la volatilidad de su propio mundo. No convierte esa volatilidad en el promedio entre mundos. Incluso promediar cuadrados entre fechas y activos deja $S^2$ en el límite.

La misma escala latente produce colas pesadas entre mundos, diferencias persistentes entre historias y azar agregado que sobrevive al aumento del número de componentes. Estas conclusiones surgen de condicionar a $S$ y aplicar la ley habitual de los grandes números.

## La correlación cero puede ocultar un mundo compartido

Para coordenadas distintas en este modelo,

$$\operatorname{Cov}(X_{t,i},X_{t,j})=0.$$

Sus shocks gaussianos son independientes y centrados. Sin embargo, las coordenadas son dependientes: una escala compartida grande vuelve más probables las observaciones de gran magnitud en todo el sistema. Conocer una magnitud dice algo sobre la escala que afecta a las demás.

Para $\nu>4$, esto se ve en una covarianza finita entre observaciones al cuadrado:

$$\operatorname{Cov}(X_{t,i}^2,X_{t,j}^2)
=\operatorname{Var}(S^2)>0.$$

Para $2<\nu\leq4$, el cuarto momento es infinito, por lo que esa covarianza no es un diagnóstico finito. La dependencia permanece.

La distinción importa para una cartera o una red. Contar componentes y medir sus correlaciones lineales puede no revelar cuánto comparten sus magnitudes un entorno común. La distribución de Student multivariada y su cópula hacen explícita esa diferencia; véase [Demarta y McNeil](https://onlinelibrary.wiley.com/doi/10.1111/j.1751-5823.2005.tb00254.x).

El observable también importa. El promedio de los $X_{t,i}$ con su signo converge a cero entre dimensiones. El promedio de sus cuadrados conserva la escala aleatoria. Un sistema puede autopromediarse para una medición y no hacerlo para otra.

## Cambiá un supuesto y la conexión se separa

Si sorteamos una escala independiente $S_t$ cada fecha, compartida entre los activos de ese día, la distribución marginal de Student no cambia. Los vectores ahora son independientes en el tiempo, y los promedios temporales de cuadrados convergen a $\mathbb{E}[S^2]$. El proceso es ergódico. En cada fecha, una sección transversal creciente sigue convergiendo al $S_t^2$ aleatorio.

Si, en cambio, cada activo recibe su propia escala independiente $S_i$, fija en el tiempo, los promedios transversales de cuadrados convergen a la esperanza determinista. El promedio temporal de cada activo sigue conservando su propia escala.

Si el único $S$ compartido y permanente toma solo los valores uno y dos, el régimen persistente y la falla del autopromediado permanecen, pero la distribución marginal es una mezcla de dos gaussianas con colas livianas. Desaparecen las colas de ley de potencia.

Estos cambios aíslan los mecanismos. La persistencia importa para promediar en el tiempo. Compartir factores importa para promediar entre componentes. La distribución de la escala importa para las colas. Ninguna de las tres propiedades implica las otras dos.

## Lo que sobrevive es el componente que ocupás

Bajo supuestos habituales, una medida de probabilidad estacionaria se puede descomponer en componentes ergódicos:

$$\mu=\int\mu_\theta\,\pi(d\theta).$$

El ensamble promedia sobre la etiqueta del componente $\theta$. Una trayectoria dentro de un componente muestrea $\mu_\theta$. En nuestro modelo, la etiqueta es $S$; condicionado a ella, el proceso es independiente y ergódico. El proceso incondicional mezcla esas posibilidades permanentes. Es un ejemplo de [descomposición ergódica](https://www.mat.univie.ac.at/~kschmidt/Publications/decomposition.pdf).

Promediar elimina los shocks individuales mientras identifica el componente con mayor precisión. Nunca muestrea los otros componentes. Más datos dentro de un mundo y más mundos independientes son recursos distintos.

Los regímenes reales no tienen por qué ser permanentes. Un proceso de regímenes de estados finitos, estacionario, irreducible y aperiódico es ergódico. Si cambia muy despacio, un registro corto puede parecer un mundo congelado. Esperar puede resolver un cambio lento; no puede resolver un componente fijo para siempre. Llamar no ergodicidad a ambos casos oculta esa diferencia.

## Hasta un proceso ergódico puede exigirle demasiado a un promedio

La exploración es solo una parte del problema. También necesitamos controlar los extremos del observable.

Observaciones de Pareto independientes con exponente de cola $1.5$ son ergódicas. Tienen media finita y varianza infinita, y su media muestral converge casi seguramente a la poblacional. La varianza infinita invalida la estimación habitual del error basada en varianzas, no la ley de los grandes números para la media.

Observaciones de Cauchy independientes también son ergódicas, pero su media habitual está indefinida. El teorema ergódico para observables integrables no puede aportar una media finita que no existe. Sigue aplicándose a mediciones acotadas, como el indicador de que una observación es positiva.

Más generalmente, la convergencia de distribuciones por sí sola no garantiza la convergencia de esperanzas de observables no acotados. Por ejemplo,

$$\mu_n=\left(1-\frac1n\right)\delta_0+\frac1n\delta_n$$

converge débilmente a una masa puntual en cero, mientras su media permanece en uno. Una probabilidad que desaparece en una magnitud creciente sostiene toda la esperanza.

La integrabilidad uniforme controla este escape hacia los extremos. Exige que la contribución de valores suficientemente grandes se vuelva pequeña de manera uniforme en la familia de variables considerada. Junto con una convergencia apropiada, permite intercambiar límites y esperanzas.

## El crecimiento compuesto vuelve concreta esta falla

Empezá con cien dólares. Independientemente en cada ronda, una moneda justa multiplica la riqueza por $1.5$ o por $0.5$:

$$W_T=100\prod_{t=1}^{T}M_t.$$

Como $\mathbb{E}[M_t]=1$, la riqueza esperada sigue siendo cien dólares en todo horizonte finito. Pero

$$\frac1T\ln\frac{W_T}{100}
\longrightarrow\frac12\ln(0.75)<0.$$

Casi seguramente, la riqueza se acerca a cero. Nunca llega a cero en una fecha finita. Tras cuarenta rondas, la mediana es de unos treinta y dos centavos. Las historias con treinta caras o más tienen apenas un 0,11% de probabilidad, pero aportan cerca del 58% de la riqueza esperada.

![Probabilidad exacta de cada cantidad de caras en cuarenta lanzamientos justos, comparada con su contribución a la riqueza esperada. La probabilidad alcanza su máximo en veinte caras; la contribución a la riqueza, en treinta.](/images/charts/average-histories-es.svg)

*Las dos curvas suman uno. La azul pondera historias por su probabilidad; la naranja, por su contribución a la riqueza esperada. Son cálculos binomiales exactos.*

Acá

$$\mathbb{E}\!\left[\lim_{T\to\infty}W_T\right]=0,
\qquad\lim_{T\to\infty}\mathbb{E}[W_T]=100.$$

Las variables de riqueza no son uniformemente integrables. Resultados cada vez más raros y más grandes sostienen su esperanza.

Las apuestas individuales están acotadas. Sus incrementos logarítmicos son independientes, estacionarios y ergódicos. La riqueza acumulada es un proceso no estacionario construido a partir de una historia creciente. Su discrepancia entre resultados típicos y esperados no demuestra que esos incrementos hayan perdido ergodicidad. La [desigualdad de Jensen](@/series/leptokurtic/2026-03-01-at-the-core-of-finance-lies-geometry-in-the-end-its-all-jensens-inequality/index.es.md) explica la brecha entre el crecimiento logarítmico esperado y el logaritmo del multiplicador esperado; la integrabilidad uniforme explica por qué no se pueden intercambiar los límites anteriores.

## Un segundo puente: la multiplicación y el espectro de momentos

Las escalas compartidas son un mecanismo, no una explicación universal. Las dinámicas multiplicativas aportan otra conexión precisa.

Para multiplicadores positivos $A_t$ independientes e idénticamente distribuidos, definamos, donde sea finita,

$$\psi(q)=\ln\mathbb{E}[A^q].$$

Para el producto puro, $\psi(q)$ es la tasa de crecimiento exponencial de su momento de orden $q$. Bajo los supuestos correspondientes de integrabilidad y diferenciabilidad, $\psi'(0)=\mathbb{E}[\ln A]$ es la tasa típica de crecimiento logarítmico, mientras $\psi(1)=\ln\mathbb{E}[A]$ controla el crecimiento esperado. La curvatura registra su separación.

Ahora agreguemos reposición:

$$Y_{t+1}=A_tY_t+B_t.$$

Para pares $(A_t,B_t)$ independientes e idénticamente distribuidos, bajo las condiciones de Kesten–Goldie, que incluyen contracción en escala logarítmica esperada, una probabilidad positiva de amplificación $\mathbb{P}(A>1)>0$ y supuestos adecuados de momentos, regularidad y no degeneración, una solución estacionaria tiene un exponente positivo de cola de ley de potencia $\kappa>0$ que satisface

$$\psi(\kappa)=0.$$

Una función conecta así la contracción típica, el crecimiento de momentos y un exponente de cola estacionario. La solución causal estacionaria puede ser ergódica. Es una conexión entre multiplicación y colas pesadas, no una demostración de no ergodicidad. [Buraczewski y sus colegas](https://arxiv.org/abs/1307.6677) estudian estas recurrencias estacionarias y sus extremos.

Por ejemplo, si $\ln A$ es gaussiano con media $m<0$ y varianza $s^2>0$, entonces $\psi(q)=mq+s^2q^2/2$. Con una reposición constante positiva, el exponente de cola es $\kappa=-2m/s^2$. La contracción típica y la amplificación ocasional están codificadas en distintas partes de la misma curva.

## Las condiciones detrás de un promedio representativo

La conexión general tiene dos partes. Primero, ¿la distribución empírica se acerca a una medida reproducible, a través del tiempo o de los componentes? Segundo, ¿esa convergencia es lo bastante fuerte para controlar el observable que nos importa?

La información invariante persistente puede hacer que el primer límite dependa del mundo que ocupamos. Los factores compartidos pueden mantener vivo el azar agregado cuando crece la dimensión. Los extremos pueden hacer fallar el segundo paso, o volver poco orientativa una muestra finita, incluso cuando el proceso es ergódico.

No hay un teorema que diga que las colas pesadas, la no ergodicidad y las muchas dimensiones son el mismo fenómeno. Su lenguaje común útil es la relación entre una medida de probabilidad, la dinámica que la muestrea y los observables cuyos promedios queremos creer.

Antes de tratar un conjunto de datos más grande como mayor certeza, quiero saber qué incertidumbre elimina. Más observaciones pueden estimar un régimen compartido con una precisión extraordinaria sin acercarnos a saber qué pasa fuera de él.

## Notas de cálculo

Los resultados de la escala compartida surgen de leyes condicionales de los grandes números. El supuesto $\nu>2$ asegura segundos momentos finitos; la covarianza de cuadrados requiere además $\nu>4$.

En el gráfico de la moneda, la probabilidad de $h$ caras es $\binom{40}{h}2^{-40}$. Su participación en la riqueza esperada es $\binom{40}{h}(3/4)^h(1/4)^{40-h}$. El script del gráfico evalúa esas expresiones directamente, sin simulación.
