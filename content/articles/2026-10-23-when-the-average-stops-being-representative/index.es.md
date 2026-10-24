+++
title = "Cuando el promedio deja de ser representativo"
slug = "when-the-average-stops-being-representative"
date = 2026-10-23
draft = true
description = "¿Qué sobrevive al promedio? Un modelo de volatilidad compartida conecta las colas pesadas, la no ergodicidad y la dependencia entre muchas dimensiones sin confundirlas."
[taxonomies]
keywords = ["ergodicity", "fat tails", "finance"]
[extra]
source_hash = "b1b5b67f3d199f42"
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

## Qué puede eliminar un promedio y qué no

Imaginá que observás muchos activos durante muchos años. Cada activo recibe sus propios shocks aleatorios, pero todos comparten un nivel de volatilidad subyacente. Para este experimento mental, ese nivel se elige una vez y nunca cambia. Otra realización del mismo modelo podría tener otro nivel. Voy a llamar mundo a cada realización, y **ensamble** al conjunto de mundos posibles.

En un mundo tranquilo, observás sobre todo movimientos chicos. En uno volátil, los movimientos grandes son habituales. Reunir más observaciones te permite estimar mejor la volatilidad de tu mundo. No te hace visitar los otros mundos.

Esa diferencia es el argumento de este ensayo: **más datos pueden eliminar la incertidumbre dentro de un mundo mientras dejan intacta la incertidumbre entre mundos.** Conecta tres conceptos que corresponden a distintas formas de mirar el mismo sistema.

**Mirá entre mundos posibles.** Supongamos que la mayoría tiene volatilidad moderada, pero unos pocos tienen una volatilidad enorme. Con una distribución adecuada de esas escalas, combinar sus observaciones produce colas de ley de potencia, aunque dentro de cada mundo fijo las observaciones sean gaussianas. Una observación extrema en los datos combinados puede ser una observación habitual de un mundo inusualmente volátil. Esa es la conexión con las colas pesadas.

**Seguí un mundo a lo largo del tiempo.** Su varianza observada se acerca a su propio nivel permanente de volatilidad, que en general difiere de la varianza promedio entre mundos. Esperar mejora la estimación del mundo que ocupás; nunca promedia sobre los mundos en los que no entraste. Esa es la conexión con la no ergodicidad.

**Agregá más activos dentro de ese mundo.** Sus shocks individuales empiezan a compensarse, pero la escala común permanece. Un millón de activos puede identificar la volatilidad compartida con mucha precisión sin eliminar el azar de esa volatilidad entre mundos. Es una falla del autopromediado para el promedio de retornos al cuadrado.

La aclaración sobre los cuadrados importa. En este modelo, los retornos positivos y negativos sí se compensan: su promedio con signo se acerca a cero. Sus cuadrados miden el tamaño de los movimientos, y ese promedio conserva la volatilidad compartida. Que un promedio se vuelva representativo depende de qué medís.

## Los mecanismos están conectados, pero se pueden separar

El modelo les da un origen común a los tres fenómenos, pero un cambio pequeño puede eliminar uno y dejar los demás.

Dejá que la volatilidad cambie de manera independiente cada día. Ahora una historia suficientemente larga muestrea distintos niveles de volatilidad, y su retorno cuadrático promedio recupera el valor del ensamble. La distribución de colas pesadas puede seguir siendo la misma. Las colas pesadas, por sí solas, no impiden que funcionen los promedios temporales.

En cambio, dale a cada activo su propia volatilidad independiente y permanente. Agregar activos ahora muestrea distintos mundos, mientras seguir un activo durante más tiempo todavía te deja dentro de su mundo particular. Lo que importa es si las nuevas observaciones exploran la incertidumbre que querés entender.

Por último, permití solo dos niveles posibles de volatilidad, ambos moderados, y mantené un nivel compartido fijo para siempre. Las diferencias persistentes entre mundos y la falla del autopromediado de los retornos al cuadrado permanecen. Las colas de ley de potencia desaparecen.

Los tres ingredientes cumplen funciones distintas. La distribución de la volatilidad determina las colas. Su persistencia determina qué puede eliminar el promedio temporal. Que sea compartida entre activos determina qué puede eliminar agregar dimensiones. No hay una implicación general de una propiedad hacia las otras dos.

## Los resultados raros crean un segundo obstáculo

Incluso cuando un proceso explora bien su distribución, un promedio puede exigir más de lo que los datos ofrecen. Un proceso ergódico puede tener una media indefinida. También puede tener una media finita cuya estimación sea especialmente sensible a observaciones raras.

El crecimiento compuesto ofrece otro ejemplo de esta sensibilidad. Empezá con cien dólares y repetí una apuesta justa que aumenta tu riqueza en la mitad o la reduce a la mitad. La riqueza esperada sigue siendo cien dólares. Tras cuarenta rondas, la mediana es de unos treinta y dos centavos. Historias ganadoras cada vez más raras sostienen la esperanza mientras casi toda historia termina acercándose a cero.

Acá las apuestas individuales están acotadas y sus incrementos logarítmicos son ergódicos. El problema es que promediar antes de tomar un límite de largo plazo da un resultado distinto de tomar el límite primero. La demostración que sigue identifica la condición faltante: la integrabilidad uniforme, que controla cuánta esperanza puede escapar hacia resultados cada vez más extremos.

Un promedio representativo necesita entonces dos tipos de justificación. Hay que establecer que las observaciones exploran las posibilidades relevantes, y que los extremos del observable están lo bastante controlados para la operación de promediar que queremos usar. Más tiempo y más componentes pueden ayudar con esas tareas, pero no reemplazan la necesidad de verificarlas.

El resto del ensayo vuelve preciso ese argumento. Primero definimos el teorema que permite promediar; después construimos el modelo de volatilidad compartida y derivamos sus colas, sus promedios temporales persistentes y su incertidumbre agregada. Tras el ejemplo del crecimiento compuesto, una extensión matemática separada muestra cómo la multiplicación con reposición conecta tasas de crecimiento con un exponente de cola estacionario.

## La matemática: a qué converge un promedio temporal

Una distribución de probabilidad asigna peso a los estados posibles. La dinámica determina qué estados visita una trayectoria. Un observable especifica qué medimos en cada estado: riqueza, retornos al cuadrado, temperatura o si se cruzó un umbral.

Son elecciones separadas. Una cola pertenece a la distribución de un observable. La ergodicidad pertenece a una dinámica junto con una medida de probabilidad invariante. La dimensión cuenta coordenadas; la dependencia determina cuánta variación independiente contienen.

Para enunciar la ergodicidad con precisión, escribamos una trayectoria como una sucesión $X_0,X_1,X_2,\dots$ y dejemos que el desplazamiento (shift) la mueva un paso hacia adelante en el tiempo, convirtiendo $(X_0,X_1,\dots)$ en $(X_1,X_2,\dots)$. El proceso es estacionario cuando la sucesión desplazada tiene la misma distribución conjunta que la original. Un evento es invariante cuando desplazar la trayectoria no puede cambiar si ocurrió o no. "El promedio de largo plazo de $X_t^2$ existe y es menor que uno" es un evento invariante: descartar la primera observación, o el primer millón, no cambia un límite. El proceso es ergódico cuando todo evento invariante tiene probabilidad cero o uno.

Acá $\mathbb E$ denota esperanza, y $\mathbb E[Y\mid S]$ es el promedio de $Y$ manteniendo fijo el valor de $S$. Un observable es integrable cuando $\mathbb E|f(X_0)|<\infty$. “Casi seguramente” significa con probabilidad uno bajo el modelo; permite trayectorias excepcionales de probabilidad cero.

Para un proceso estacionario y un observable integrable $f$, el teorema ergódico general establece

$$\frac1T\sum_{t=1}^{T}f(X_t)
\longrightarrow \mathbb{E}[f(X_0)\mid\mathcal I]
\qquad\text{casi seguramente}.$$

Acá $\mathcal I$ es la colección de eventos invariantes, y $\mathbb{E}[f(X_0)\mid\mathcal I]$ es el promedio condicional de $f(X_0)$ dado lo que la trayectoria lleva consigo para siempre. Recoge distinciones que la dinámica nunca borra. En un proceso ergódico esa información es trivial, porque todo evento invariante es seguro o imposible, y el límite es la esperanza habitual $\mathbb{E}[f(X_0)]$. En uno no ergódico, el límite puede depender del componente que ocupa tu trayectoria. Algunos observables pueden tener el mismo promedio en todos los componentes. Las [notas de Shalizi](https://www.stat.cmu.edu/~cshalizi/754/2006/notes/lecture-25.pdf) explican el teorema y sus supuestos.

Tomar la esperanza del límite devuelve $\mathbb{E}[f(X_0)]$, porque el promedio de las esperanzas condicionales es la esperanza incondicional. Sobre muchas trayectorias independientes, los promedios temporales aciertan en promedio. El teorema trata de si aciertan para la única trayectoria que tenés.

Esto ya corrige sustancialmente la idea de que suficiente tiempo revela el promedio poblacional. Suficiente tiempo revela el promedio accesible a esa trayectoria. Que coincida con el poblacional es una pregunta matemática.

## Un modelo que conecta las tres cosas

Ahora podemos escribir como modelo el mundo descrito al principio. Cada observación es un shock individual multiplicado por la misma escala permanente de volatilidad:

$$X_{t,i}=S Z_{t,i}.$$

El índice $t$ identifica fechas y el índice $i$, activos. Más adelante, $T$ contará fechas y $N$ contará activos. Todos los $Z_{t,i}$ son gaussianos estándar independientes, cada uno con media cero y varianza uno. La variable aleatoria positiva $S$ es independiente de ellos, se elige una sola vez y se comparte entre todas las fechas y todos los activos. Representa la volatilidad del mundo que nos tocó.

Condicionado a $S$, todo es simple: observaciones gaussianas independientes con varianza $S^2$. Entre mundos posibles, la volatilidad cambia. El modelo congela esa escala para siempre a propósito. Sirve para aislar la persistencia y la exposición compartida; no afirma que la volatilidad real nunca cambie.

Elegimos la distribución de $S$ mediante

$$S=\sqrt{\frac{\nu}{U}},\qquad U\sim\chi^2_\nu,\qquad \nu>2.$$

Equivalentemente, $S^2$ tiene distribución gamma inversa con forma y escala $\nu/2$, porque $U$ es una variable gamma con forma $\nu/2$ y tasa $1/2$, y $\nu$ dividido por una variable así es gamma inversa. Cada $X_{t,i}$ tiene entonces distribución $t$ de Student con $\nu$ grados de libertad. Es la construcción habitual como mezcla de gaussianas con distintas escalas, descrita en la [documentación de Stan](https://mc-stan.org/docs/2_26/stan-users-guide/reparameterization-section.html).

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

La misma escala latente produce colas pesadas entre mundos, diferencias persistentes entre historias y azar agregado que sobrevive al aumento del número de componentes. Estas conclusiones surgen de condicionar a $S$ y aplicar la ley habitual de los grandes números. Las secciones siguientes derivan cada una, porque las derivaciones muestran exactamente dónde entra cada supuesto.

## De dónde sale la ley de potencia

Queremos establecer que mezclar mundos gaussianos puede producir una ley de potencia. Promediamos sus densidades condicionales sobre la distribución de la volatilidad y después examinamos cómo se comporta la densidad resultante lejos de cero.

Escribamos $V=S^2$ para la varianza del mundo. Acá $\Gamma(a)=\int_0^\infty u^{a-1}e^{-u}\,du$ es la función gamma, que extiende el factorial: $\Gamma(n)=(n-1)!$ para enteros positivos $n$. Abajo sirve para evaluar una integral. La densidad gamma inversa de $V$ es

$$p(v)=\frac{(\nu/2)^{\nu/2}}{\Gamma(\nu/2)}\,v^{-\nu/2-1}e^{-\nu/(2v)},\qquad v>0.$$

Dado $V=v$, una observación es gaussiana con varianza $v$. Su densidad incondicional es la densidad gaussiana promediada entre mundos:

$$f(x)=\int_0^\infty\frac{e^{-x^2/(2v)}}{\sqrt{2\pi v}}\,p(v)\,dv
=\frac{(\nu/2)^{\nu/2}}{\Gamma(\nu/2)\sqrt{2\pi}}\int_0^\infty v^{-\frac{\nu+1}{2}-1}\exp\!\left(-\frac{\nu+x^2}{2v}\right)dv.$$

Las dos exponenciales se combinan porque ambas tienen la forma $e^{-c/v}$, y las potencias de $v$ se suman. Lo que queda es una integral gamma disfrazada. La sustitución $w=c/v$ la convierte en la integral que define la función gamma, así que para cualquier $a,c>0$

$$\int_0^\infty v^{-a-1}e^{-c/v}\,dv=\Gamma(a)\,c^{-a}.$$

Con $a=(\nu+1)/2$ y $c=(\nu+x^2)/2$, y juntando constantes,

$$f(x)=\frac{\Gamma\!\left(\frac{\nu+1}{2}\right)}{\Gamma\!\left(\frac{\nu}{2}\right)\sqrt{\nu\pi}}\left(1+\frac{x^2}{\nu}\right)^{-(\nu+1)/2},$$

que es la densidad de Student con $\nu$ grados de libertad.

Ayuda preguntarse qué mundos producen un valor grande dado. Como función de $v$, el integrando alcanza su máximo en $v=(\nu+x^2)/(\nu+3)$, más o menos $x^2/(\nu+3)$. Lo más probable es que una observación de tamaño $x$ venga de un mundo cuyo desvío estándar es él mismo del orden de $x$, y no de un accidente de cinco sigmas en un mundo tranquilo. El factor gaussiano castiga un $x$ grande de manera exponencial. La densidad gamma inversa castiga un $v$ grande solo de manera polinomial, como $v^{-\nu/2-1}$. Al mezclar, gana el polinomio.

Para $|x|$ grande, el corchete se comporta como $(x^2/\nu)^{-(\nu+1)/2}$, así que

$$f(x)\sim C_\nu\,|x|^{-(\nu+1)},\qquad C_\nu=\frac{\Gamma\!\left(\frac{\nu+1}{2}\right)\nu^{\nu/2}}{\Gamma\!\left(\frac{\nu}{2}\right)\sqrt{\pi}},$$

donde $\sim$ significa que el cociente entre ambos lados tiende a uno. La probabilidad de superar $x$ en valor absoluto integra esa densidad sobre las dos colas:

$$\mathbb P(|X|>x)=2\int_x^\infty f(y)\,dy\sim\frac{2C_\nu}{\nu}\,x^{-\nu}.$$

La densidad decae con exponente $\nu+1$ y la probabilidad de supervivencia con exponente $\nu$, porque integrar una potencia desde $x$ hasta infinito le baja el exponente en uno. A los dos se los llama "el exponente de cola", así que conviene fijarse cuál usa cada fuente. Acá siempre es el de supervivencia, porque es el que decide qué momentos de orden no negativo existen: $\mathbb{E}|X|^p=\int|x|^pf(x)\,dx$ converge en el infinito exactamente cuando $p-(\nu+1)<-1$, es decir, cuando $p<\nu$. La mezcla da la misma respuesta. $\mathbb{E}|X|^p=\mathbb{E}[S^p]\,\mathbb{E}|Z|^p$, y la variable gamma inversa $S^2$ tiene momento finito de orden $p/2$ solo cuando $p/2<\nu/2$.

Dentro de un mundo fijo con $S=s$, la cola decae como $e^{-x^2/(2s^2)}$ y todos los momentos son finitos. La ley de potencia aparece recién después de promediar entre mundos.

## El evento invariante que el tiempo nunca resuelve

Fijemos un activo y escribamos $X_t=X_{t,1}=SZ_t$. El proceso es estacionario porque los $Z_t$ son independientes e idénticamente distribuidos y $S$ no depende de $t$. No es ergódico, y alcanza un solo evento invariante para demostrarlo.

Empecemos por la ley condicional de los grandes números. Dado $S=s$, los cuadrados $X_t^2=s^2Z_t^2$ son independientes con media $s^2$, porque $\mathbb{E}[Z_t^2]=1$. La ley fuerte, aplicada bajo esa distribución condicional, dice que el promedio temporal converge a $s^2$ con probabilidad condicional uno. Eso vale para todo $s$, así que promediar sobre $s$ mantiene la probabilidad en uno:

$$\mathbb P\!\left(\frac1T\sum_{t=1}^{T}X_t^2\to S^2\right)=\mathbb E\!\left[\mathbb P\!\left(\frac1T\sum_{t=1}^{T}X_t^2\to S^2\mid S\right)\right]=1.$$

Ahora fijemos $c>0$ y sea $A_c$ el evento de que ese promedio de largo plazo existe y es como mucho $c$. Desplazar la trayectoria un paso reemplaza $\sum_{t=1}^{T}X_t^2$ por $\sum_{t=2}^{T+1}X_t^2$. Después de dividir por $T$, las dos sumas difieren en $(X_{T+1}^2-X_1^2)/T$, que tiende a cero en toda trayectoria cuyo promedio converge. Entonces el desplazamiento no puede cambiar si $A_c$ ocurre. El evento es invariante, y por la fórmula anterior

$$\mathbb P(A_c)=\mathbb P(S^2\le c)=\mathbb P\!\left(U\ge\frac{\nu}{c}\right).$$

Como $U$ tiene densidad positiva en toda la semirrecta, esa probabilidad está estrictamente entre cero y uno para todo $c>0$. La ergodicidad exige que todo evento invariante sea seguro o imposible, así que el proceso no es ergódico.

Los números no son chicos. Tomemos $\nu=6$, de modo que la varianza del ensamble es $\mathbb{E}[S^2]=1.5$. Una variable chi cuadrado con seis grados de libertad supera $u$ con probabilidad $e^{-u/2}(1+u/2+u^2/8)$. Entonces cerca del 42% de los mundos tiene una varianza de largo plazo de como mucho uno, dos tercios del valor del ensamble, y cerca del 8% tiene una varianza de largo plazo mayor que tres, el doble del valor del ensamble. Una trayectoria en cualquiera de los dos grupos reporta su propio número con confianza creciente, para siempre.

El teorema ergódico también le pone nombre al límite. Condicionada a $S$, la sucesión es independiente e idénticamente distribuida, así que, salvo eventos de probabilidad cero, la información invariante es exactamente la información contenida en $S$. El promedio de largo plazo de los cuadrados es $\mathbb{E}[X_0^2\mid\mathcal I]=S^2$. Para el observable con signo,

$$\mathbb{E}[X_0\mid\mathcal I]=S\,\mathbb{E}[Z_0]=0,$$

porque la información invariante revela la escala y nada sobre el shock $Z_0$. El promedio temporal de los valores con signo converge a cero en todo mundo, que es también la media del ensamble. Un mismo proceso estacionario da un promedio temporal representativo para $X_t$ y uno no representativo para $X_t^2$. La no ergodicidad es una propiedad del proceso. Que importe o no depende del observable.

## La correlación cero puede ocultar un mundo compartido

La volatilidad compartida no obliga a que los retornos con signo se muevan en la misma dirección. Hace que sus magnitudes tiendan a ser grandes juntas. Comparar la covarianza de los retornos con la de sus cuadrados distingue esas dos formas de dependencia.

Para coordenadas distintas en la misma fecha, la independencia entre $S$, $Z_{t,i}$ y $Z_{t,j}$ permite factorizar la esperanza, y las dos medias son cero:

$$\operatorname{Cov}(X_{t,i},X_{t,j})=\mathbb E[S^2]\,\mathbb E[Z_{t,i}]\,\mathbb E[Z_{t,j}]=0.$$

Sus shocks gaussianos son independientes y centrados. Sin embargo, las coordenadas son dependientes: una escala compartida grande vuelve más probables las observaciones de gran magnitud en todo el sistema. Conocer una magnitud dice algo sobre la escala que afecta a las demás.

Para los cuadrados, la misma factorización da $\mathbb{E}[X_{t,i}^2X_{t,j}^2]=\mathbb{E}[S^4]$, mientras que $\mathbb{E}[X_{t,i}^2]=\mathbb{E}[S^2]$. Por lo tanto, para $\nu>4$,

$$\operatorname{Cov}(X_{t,i}^2,X_{t,j}^2)
=\mathbb E[S^4]-\mathbb E[S^2]^2=\operatorname{Var}(S^2)>0.$$

Los momentos de la escala salen de la misma integral gamma de antes: $\mathbb{E}[S^{2k}]=(\nu/2)^k\,\Gamma(\nu/2-k)/\Gamma(\nu/2)$ siempre que $k<\nu/2$. En particular,

$$\mathbb E[S^2]=\frac{\nu}{\nu-2},\qquad \mathbb E[S^4]=\frac{\nu^2}{(\nu-2)(\nu-4)},\qquad \operatorname{Var}(S^2)=\frac{2\nu^2}{(\nu-2)^2(\nu-4)}.$$

Una gaussiana tiene $\mathbb{E}[Z^4]=3$, así que un solo cuadrado tiene varianza $\operatorname{Var}(X^2)=3\,\mathbb{E}[S^4]-\mathbb{E}[S^2]^2$, y la correlación entre dos cuadrados se simplifica a

$$\operatorname{Corr}(X_{t,i}^2,X_{t,j}^2)=\frac{1}{\nu-1}.$$

Con $\nu=6$, los retornos no están correlacionados y sus cuadrados tienen correlación 0,2. Suena poco. La sección siguiente muestra lo que le hace a un promedio grande.

Para $2<\nu\leq4$, el cuarto momento es infinito, por lo que esa covarianza no es un diagnóstico finito. La dependencia permanece.

La distinción importa para una cartera o una red. Contar componentes y medir sus correlaciones lineales puede no revelar cuánto comparten sus magnitudes un entorno común. La distribución de Student multivariada y su cópula hacen explícita esa diferencia; véase [Demarta y McNeil](https://onlinelibrary.wiley.com/doi/10.1111/j.1751-5823.2005.tb00254.x).

## Cuánto promedia de verdad una sección transversal grande

Ahora cuantificamos qué logra agregar activos. El cálculo separa la incertidumbre de los shocks individuales, que se achica con la cantidad de activos, de la incertidumbre sobre el mundo compartido, que sobrevive.

Fijemos una fecha y sea

$$Q_N=\frac1N\sum_{i=1}^{N}X_{t,i}^2$$

el promedio transversal de cuadrados. Como los retornos condicionales tienen media cero, estima $S^2$, su varianza común dentro de un mundo. No es la varianza del retorno de una cartera de pesos iguales; eso corresponde al cálculo del promedio con signo que sigue. La ley de la varianza total parte su varianza en la varianza promedio dentro de un mundo más la varianza, entre mundos, de la media dentro de cada mundo:

$$\operatorname{Var}(Q_N)=\mathbb E[\operatorname{Var}(Q_N\mid S)]+\operatorname{Var}(\mathbb E[Q_N\mid S]).$$

Dado $S$, $Q_N$ es $S^2$ por el promedio de $N$ variables independientes $Z_{t,i}^2$, cada una con media uno y varianza dos. Así que $\mathbb{E}[Q_N\mid S]=S^2$ y $\operatorname{Var}(Q_N\mid S)=2S^4/N$. Reemplazando,

$$\operatorname{Var}(Q_N)=\frac{2\,\mathbb E[S^4]}{N}+\operatorname{Var}(S^2),\qquad\nu>4.$$

El primer término es el ruido de los shocks individuales, y baja como $1/N$. El segundo es la incertidumbre sobre en qué mundo estamos, y en él no aparece $N$. Contar pares da la misma respuesta: $N$ términos diagonales con varianza $\operatorname{Var}(X^2)$ y $N(N-1)$ términos fuera de la diagonal con covarianza $\operatorname{Var}(S^2)$, todo dividido por $N^2$.

Con $\nu=6$, los momentos de arriba dan $\mathbb{E}[S^4]=4.5$ y $\operatorname{Var}(S^2)=2.25$, así que

$$\operatorname{Var}(Q_N)=\frac{9}{N}+2.25.$$

Mil activos dan un desvío estándar de alrededor de 1,503 en torno a una media de 1,5. Un millón da alrededor de 1,500. Si los cuadrados fueran independientes con la misma varianza marginal $\operatorname{Var}(X^2)=11.25$, la varianza sería $11.25/N$. Igualar las dos expresiones define un número efectivo de activos independientes, $N_{\text{eff}}=11.25/(9/N+2.25)$, que sube hacia cinco a medida que crece $N$. En general, el límite es $\operatorname{Var}(X^2)/\operatorname{Var}(S^2)=\nu-1$, la inversa de la correlación entre cuadrados. Para estimar el segundo momento del ensamble con este estadístico, un millón de esos activos vale menos que cinco independientes en esta comparación de varianzas. No es una equivalencia general entre la información de ambos conjuntos de datos.

### Estimar este mundo o estimar el ensamble

El mismo $Q_N$ es una estimación excelente de otra cosa. Su varianza condicional $2S^4/N$ tiende a cero, así que determina con precisión $S^2$, la varianza del mundo en el que estamos. Promediar entre fechas y activos a la vez reemplaza $N$ por $TN$ en el primer término y deja el segundo intacto. Para $2<\nu\le4$ esas varianzas son infinitas, pero la ley condicional de los grandes números igual da $Q_N\to S^2$ casi seguramente, así que la conclusión no depende del cálculo de varianzas.

El observable también importa acá. Para el promedio con signo $M_N=\frac1N\sum_{i=1}^{N}X_{t,i}$, la media condicional es cero en todo mundo y la varianza condicional es $S^2/N$, así que el segundo término de la descomposición desaparece:

$$\operatorname{Var}(M_N)=\frac{\mathbb E[S^2]}{N}=\frac{\nu}{(\nu-2)N}\longrightarrow0.$$

El promedio con signo se autopromedia y el promedio de cuadrados no. Un sistema puede autopromediarse para una medición y no hacerlo para otra.

### Un error que se achica no tiene por qué volverse gaussiano

La forma del error guarda una sorpresa más. Dado $S$, $M_N$ es gaussiano con varianza $S^2/N$, así que $\sqrt N M_N$ tiene la distribución de $SZ'$ para una gaussiana estándar $Z'$ independiente de $S$:

$$\sqrt N\,M_N\overset{d}{=}S\,Z'\qquad\text{para todo }N.$$

El lado derecho es una sola variable de Student con $\nu$ grados de libertad. El error se achica al ritmo conocido de $1/\sqrt N$, pero su distribución nunca se vuelve gaussiana. Un promedio de mil activos tiene la misma cola de Student que un solo activo, reescalada. El teorema central del límite clásico para muestras independientes no se aplica: la correlación cero no garantiza independencia. Existen teoremas centrales del límite para datos dependientes, pero este modelo de escala compartida no tiene un límite gaussiano determinista.

## Cambiá un supuesto y la conexión se separa

Si sorteamos una escala independiente $S_t$ cada fecha, compartida entre los activos de ese día, la distribución marginal de Student no cambia. La escala y el vector de shocks de cada fecha son ahora independientes de los de cualquier otra fecha, y una sucesión independiente e idénticamente distribuida es ergódica: un evento invariante no puede depender de ningún tramo finito del registro, así que la ley cero-uno de Kolmogorov le da probabilidad cero o uno. Los promedios temporales de $X_{t,1}^2=S_t^2Z_{t,1}^2$ son promedios de términos independientes con media $\mathbb{E}[S^2]$, y convergen a ella. En cada fecha, una sección transversal creciente sigue convergiendo al $S_t^2$ aleatorio, porque todos los activos de esa fecha lo comparten.

Si, en cambio, cada activo recibe su propia escala independiente $S_i$, fija en el tiempo, entonces en una fecha fija los cuadrados $S_i^2Z_{t,i}^2$ son independientes entre activos con media $\mathbb{E}[S^2]$, y los promedios transversales de cuadrados convergen a esa esperanza determinista. El promedio temporal de cada activo sigue conservando su propia escala $S_i^2$.

Si el único $S$ compartido y permanente toma solo los valores uno y dos, cada uno con probabilidad un medio, entonces $\mathbb P(|X|>x)=\tfrac12\mathbb P(|Z|>x)+\tfrac12\mathbb P(|Z|>x/2)$, que decae como $e^{-x^2/8}$, y todos los momentos son finitos. El evento de que la varianza de largo plazo sea uno es invariante y tiene probabilidad un medio, y una sección transversal converge a uno o a cuatro. El régimen persistente y la falla del autopromediado permanecen, pero la distribución marginal es una mezcla de dos gaussianas con colas livianas. Desaparecen las colas de ley de potencia.

Estos cambios aíslan los mecanismos. La persistencia importa para promediar en el tiempo. Compartir factores importa para promediar entre componentes. La distribución de la escala importa para las colas. Ninguna de las tres propiedades implica las otras dos.

## Lo que sobrevive es el componente que ocupás

La escala compartida es un caso concreto de una estructura más general: una población estacionaria puede contener distintos componentes persistentes. El ensamble promedia entre ellos; una trayectoria puede permanecer dentro de uno.

Bajo supuestos habituales, una medida de probabilidad estacionaria se puede descomponer en componentes ergódicos:

$$\mu=\int\mu_\theta\,\pi(d\theta).$$

El ensamble promedia sobre la etiqueta del componente $\theta$. Una trayectoria dentro de un componente muestrea $\mu_\theta$. En nuestro modelo, la etiqueta es $S$; condicionado a ella, el proceso es independiente y ergódico. El proceso incondicional mezcla esas posibilidades permanentes. Es un ejemplo de [descomposición ergódica](https://www.mat.univie.ac.at/~kschmidt/Publications/decomposition.pdf).

Para un $f$ integrable, el promedio temporal a lo largo de una trayectoria en el componente $\theta$ converge a $\int f\,d\mu_\theta$, y el promedio del ensamble es el promedio de esos promedios por componente:

$$\int f\,d\mu=\int\left(\int f\,d\mu_\theta\right)\pi(d\theta).$$

Es la identidad $\mathbb{E}[f(X_0)]=\mathbb{E}\big[\mathbb{E}[f(X_0)\mid\mathcal I]\big]$ escrita componente por componente. El promedio temporal de $f$ coincide con el del ensamble en casi toda trayectoria exactamente cuando $\theta\mapsto\int f\,d\mu_\theta$ es constante para $\pi$-casi todo $\theta$. La varianza de esa función, $\operatorname{Var}(\mathbb{E}[f(X_0)\mid\mathcal I])$, mide cuánto importa la no ergodicidad para este $f$ en particular. Es el término $\operatorname{Var}(S^2)$ que sobrevivió en el cálculo transversal.

En el modelo, el componente con etiqueta $s$ es la ley de una sucesión gaussiana independiente con desvío estándar $s$. Para $f(x)=x$, el promedio del componente es cero para todo $s$. Para $f(x)=x^2$ es $s^2$. Para el indicador de un movimiento mayor que una unidad es $\mathbb P(|Z|>1/s)$, que también varía con $s$. La probabilidad de un movimiento grande, el número que le importa a quien gestiona riesgo, depende del componente tanto como la varianza.

Promediar elimina los shocks individuales mientras identifica el componente con mayor precisión. Nunca muestrea los otros componentes. Más datos dentro de un mundo y más mundos independientes son recursos distintos.

Los regímenes reales no tienen por qué ser permanentes. Un proceso de regímenes de estados finitos, estacionario, irreducible y aperiódico es ergódico. Si cambia muy despacio, un registro corto puede parecer un mundo congelado, y una cuenta corta dice qué tan corto es corto. Sea un régimen $R_t$ que vale $+1$ o $-1$ y cambia con probabilidad $p$ en cada fecha, con $0<p<1$, arrancando de su distribución estacionaria, que les da el mismo peso a los dos estados. Su correlación a rezago $k$ es $(1-2p)^k$. Sumando las correlaciones queda, para $T$ grande,

$$\operatorname{Var}\!\left(\frac1T\sum_{t=1}^{T}R_t\right)\approx\frac1T\left(1+2\sum_{k=1}^{\infty}(1-2p)^k\right)=\frac{1-p}{p\,T}.$$

Con observaciones independientes daría $1/T$, así que el registro vale unas $pT/(1-p)$ observaciones independientes, más o menos la cantidad de cambios de régimen que contiene. Con un cambio cada mil días en promedio, diez años de datos diarios valen dos o tres sorteos independientes del régimen. Esperar puede resolver un cambio lento; no puede resolver un componente fijo para siempre. Llamar no ergodicidad a ambos casos oculta esa diferencia.

## Hasta un proceso ergódico puede exigirle demasiado a un promedio

La exploración es solo una parte del problema. También necesitamos controlar los extremos del observable.

Tomemos observaciones de Pareto independientes con $\mathbb P(X>x)=x^{-3/2}$ para $x\ge1$, o sea, con exponente de cola 1,5. Para una variable positiva, la media es la integral de la función de supervivencia, lo que da $\mathbb{E}[X]=1+\int_1^\infty x^{-3/2}\,dx=3$. El segundo momento es $\int_0^\infty 2x\,\mathbb P(X>x)\,dx$, y ese integrando se comporta como $2x^{-1/2}$, que no es integrable. La sucesión es independiente e idénticamente distribuida, y por lo tanto ergódica, y la ley fuerte de Kolmogorov solo necesita una media finita, así que la media muestral converge casi seguramente a 3. La varianza infinita invalida la estimación habitual del error basada en varianzas, no la ley de los grandes números para la media. Lo que cambia es la velocidad. Por el teorema central del límite generalizado, el error de la media muestral se achica como $N^{-1/3}$ en lugar de $N^{-1/2}$. Para reducir a la mitad un error gaussiano hacen falta cuatro veces más datos; acá hacen falta ocho.

Observaciones de Cauchy independientes también son ergódicas, pero su media habitual está indefinida, y una sola cuenta muestra hasta qué punto falla el promedio. Una variable de Cauchy estándar tiene función característica $\mathbb{E}[e^{iuX}]=e^{-|u|}$, así que la media $M_N$ de $N$ copias independientes cumple

$$\mathbb E\!\left[e^{iuM_N}\right]=\left(e^{-|u|/N}\right)^{N}=e^{-|u|}.$$

El promedio de un millón de observaciones tiene exactamente la distribución de una sola. El teorema ergódico para observables integrables no puede aportar una media finita que no existe. Sigue aplicándose a mediciones acotadas, como el indicador de que una observación es positiva, cuyo promedio converge a un medio.

### La convergencia de distribuciones no controla todos los promedios

Más generalmente, la convergencia de distribuciones por sí sola no garantiza la convergencia de esperanzas de observables no acotados. Sea $Y_n$ igual a $n$ con probabilidad $1/n$ y cero en otro caso, de modo que su ley es

$$\mu_n=\left(1-\frac1n\right)\delta_0+\frac1n\delta_n.$$

Para toda función continua y acotada $g$,

$$\mathbb E[g(Y_n)]=\left(1-\frac1n\right)g(0)+\frac{g(n)}{n}\longrightarrow g(0),$$

porque $|g(n)/n|$ es como mucho $\sup|g|/n$. Eso es lo que significa que $\mu_n$ converja débilmente a una masa puntual en cero. Sin embargo, $\mathbb{E}[Y_n]=n\cdot\frac1n=1$ para todo $n$. La función $g(x)=x$ no es acotada, así que la convergencia débil no dice nada sobre ella. Una probabilidad que desaparece en una magnitud creciente sostiene toda la esperanza.

### La condición adicional que controla los extremos

La integrabilidad uniforme controla este escape hacia los extremos. Exige que la contribución de valores suficientemente grandes se vuelva pequeña de manera uniforme en la familia de variables considerada. Si escribimos $\mathbf 1(\cdot)$ para el indicador que vale uno cuando se cumple su condición y cero en otro caso, una familia $Y_\alpha$ es uniformemente integrable cuando

$$\lim_{K\to\infty}\,\sup_\alpha\,\mathbb E\!\left[|Y_\alpha|\,\mathbf 1(|Y_\alpha|>K)\right]=0.$$

Por ejemplo, el supremo exige controlar todos los horizontes a la vez, en lugar de elegir un umbral distinto para cada uno.

El teorema de convergencia de Vitali dice que si $Y_n\to Y$ en probabilidad y los $Y_n$ son uniformemente integrables, entonces $Y$ es integrable y $\mathbb{E}[Y_n]\to\mathbb{E}[Y]$. Para variables no negativas hay una recíproca: si $Y_n\to Y$ en probabilidad y $\mathbb{E}[Y_n]\to\mathbb{E}[Y]<\infty$, la familia es uniformemente integrable. En el ejemplo, $\mathbb{E}[Y_n\mathbf 1(Y_n>K)]=1$ para todo $n>K$, así que el supremo vale uno sea cual sea $K$. Las variables convergen a cero en probabilidad, porque $\mathbb P(Y_n\ne0)=1/n$, mientras sus medias se quedan en uno.

## El crecimiento compuesto vuelve concreta esta falla

Empezá con cien dólares. Independientemente en cada ronda, una moneda justa multiplica la riqueza por $1.5$ o por $0.5$:

$$W_T=100\prod_{t=1}^{T}M_t.$$

Cada multiplicador tiene media $\tfrac12(1.5)+\tfrac12(0.5)=1$, y la esperanza de un producto de factores independientes es el producto de sus esperanzas. Como $\mathbb{E}[M_t]=1$, la riqueza esperada sigue siendo cien dólares en todo horizonte finito. El logaritmo convierte el producto en una suma, $\ln(W_T/100)=\sum_{t}\ln M_t$, y a la suma se le aplica la ley fuerte:

$$\frac1T\ln\frac{W_T}{100}
\longrightarrow\frac12\ln(0.75)<0.$$

El límite es $\mathbb{E}[\ln M]=\tfrac12\ln1.5+\tfrac12\ln0.5$, alrededor de -0,144. Casi seguramente, la riqueza se acerca a cero y se achica más o menos como $100e^{-0.144T}$. Nunca llega a cero en una fecha finita.

Después de cuarenta rondas con $h$ caras, la riqueza es $100\cdot1.5^h\,0.5^{40-h}=100\cdot3^h/2^{40}$. La historia mediana tiene veinte caras y termina en $100\cdot0.75^{20}$, unos treinta y dos centavos. Las historias con treinta caras o más tienen apenas un 0,11% de probabilidad, pero aportan cerca del 58% de la riqueza esperada.

![Probabilidad exacta de cada cantidad de caras en cuarenta lanzamientos justos, comparada con su contribución a la riqueza esperada. La probabilidad alcanza su máximo en veinte caras; la contribución a la riqueza, en treinta.](/images/charts/average-histories-es.svg)

*Las dos curvas suman uno. La azul pondera historias por su probabilidad; la naranja, por su contribución a la riqueza esperada. Son cálculos binomiales exactos.*

La curva naranja es, ella misma, una distribución conocida. Multiplicar la probabilidad $\binom{40}{h}2^{-40}$ por la riqueza relativa $3^h/2^{40}$ da $\binom{40}{h}(3/4)^h(1/4)^{40-h}$, la distribución de caras de una moneda que sale cara tres de cada cuatro veces. Ponderar historias por riqueza equivale a reemplazar la moneda justa por esta moneda cargada. Con la moneda cargada, el multiplicador logarítmico esperado es $\tfrac34\ln1.5+\tfrac14\ln0.5$, alrededor de +0,131. Las historias que sostienen la esperanza son historias en las que la riqueza crece.

Acá

$$\mathbb{E}\!\left[\lim_{T\to\infty}W_T\right]=0,
\qquad\lim_{T\to\infty}\mathbb{E}[W_T]=100.$$

Las variables de riqueza no son uniformemente integrables, y la prueba entra en tres renglones. Fijemos $K>0$. Como $\mathbb{E}[W_T]=100$,

$$\mathbb E[W_T\,\mathbf 1(W_T>K)]=100-\mathbb E[W_T\,\mathbf 1(W_T\le K)].$$

La variable $W_T\mathbf 1(W_T\le K)$ está entre cero y $K$ y tiende a cero casi seguramente, porque $W_T$ también. El teorema de convergencia acotada lleva su esperanza a cero, así que

$$\lim_{T\to\infty}\mathbb E[W_T\,\mathbf 1(W_T>K)]=100\qquad\text{para todo }K>0.$$

Por alto que sea el umbral, en el límite toda la riqueza esperada queda por encima de él. Resultados cada vez más raros y más grandes sostienen la esperanza. En el lenguaje de la moneda cargada, $\mathbb{E}[W_T\mathbf 1(W_T>K)]$ es cien veces la probabilidad, bajo la moneda cargada, de que la riqueza supere $K$, y bajo esa moneda la riqueza crece sin límite.

Las apuestas individuales están acotadas. Sus incrementos logarítmicos son independientes, estacionarios y ergódicos. La riqueza acumulada es un proceso no estacionario construido a partir de una historia creciente. Su discrepancia entre resultados típicos y esperados no demuestra que esos incrementos hayan perdido ergodicidad. La [desigualdad de Jensen](@/series/leptokurtic/2026-03-01-at-the-core-of-finance-lies-geometry-in-the-end-its-all-jensens-inequality/index.es.md) explica la brecha entre el crecimiento logarítmico esperado y el logaritmo del multiplicador esperado; la integrabilidad uniforme explica por qué no se pueden intercambiar los límites anteriores.

## Las condiciones detrás de un promedio representativo

La conexión general tiene dos partes. Primero, ¿la distribución empírica se acerca a una medida reproducible, a través del tiempo o de los componentes? Segundo, ¿esa convergencia es lo bastante fuerte para controlar el observable que nos importa?

La información invariante persistente puede hacer que el primer límite dependa del mundo que ocupamos. Los factores compartidos pueden mantener vivo el azar agregado cuando crece la dimensión. Los extremos pueden hacer fallar el segundo paso, o volver poco orientativa una muestra finita, incluso cuando el proceso es ergódico.

Las cuentas de arriba ubican cada falla en un lugar concreto. La no ergodicidad apareció como un evento invariante con probabilidad estrictamente entre cero y uno. La falla del autopromediado apareció como un término de varianza, $\operatorname{Var}(S^2)$, en el que no figura $N$. El escape hacia los extremos apareció como una contribución de la cola, $\mathbb{E}[W_T\mathbf 1(W_T>K)]$, que no se achica cuando crece $K$. Cada una se puede verificar por separado, y cada una puede estar presente sin las otras.

No hay un teorema que diga que las colas pesadas, la no ergodicidad y las muchas dimensiones son el mismo fenómeno. Su lenguaje común útil es la relación entre una medida de probabilidad, la dinámica que la muestrea y los observables cuyos promedios queremos creer.

Antes de tratar un conjunto de datos más grande como mayor certeza, quiero saber qué incertidumbre elimina. Más observaciones pueden estimar un régimen compartido con una precisión extraordinaria sin acercarnos a saber qué pasa fuera de él.

## Extensión matemática: multiplicación y crecimiento de momentos

El modelo de escala compartida estableció el argumento principal. Esta extensión plantea una pregunta más acotada: ¿cómo puede la multiplicación repetida generar una cola estacionaria de ley de potencia incluso cuando el proceso es ergódico? Su objeto central es una función que registra el crecimiento de distintos momentos. Aporta otra conexión concreta sin volver equivalentes los tres conceptos.

Para multiplicadores positivos $A_t$ independientes e idénticamente distribuidos, escribamos $L=\ln A$ y definamos, donde sea finita,

$$\psi(q)=\ln\mathbb{E}[A^q].$$

Es la función generadora de cumulantes del multiplicador logarítmico, $\ln\mathbb{E}[e^{qL}]$, y vale $\psi(0)=0$. La independencia permite partir la esperanza de un producto en un producto de esperanzas:

$$\mathbb E\!\left[\left(\prod_{t=1}^{T}A_t\right)^{q}\right]=\prod_{t=1}^{T}\mathbb E[A_t^q]=e^{T\psi(q)}.$$

Así que, para el producto puro, $\psi(q)$ es la tasa de crecimiento exponencial de su momento de orden $q$. El crecimiento típico es otra cantidad. Suponiendo $\mathbb{E}|L|<\infty$, la ley fuerte da $\frac1T\ln\prod_tA_t\to\mathbb{E}[L]$ casi seguramente.

Derivar $\psi$, cosa que se puede hacer donde es finita en un entorno, introduce una distribución inclinada (tilted) $\mathbb P_q$ que repondera cada resultado por $A^q/\mathbb{E}[A^q]$. Si escribimos $\mathbb{E}_q$ y $\operatorname{Var}_q$ para su media y su varianza,

$$\psi'(q)=\frac{\mathbb E[L\,e^{qL}]}{\mathbb E[e^{qL}]}=\mathbb E_q[L],\qquad \psi''(q)=\mathbb E_q[L^2]-\mathbb E_q[L]^2=\operatorname{Var}_q(L)\ge0.$$

La pendiente de $\psi$ es el multiplicador logarítmico medio bajo la ley inclinada, y su curvatura es la varianza. Entonces $\psi$ es convexa, estrictamente salvo que $A$ sea constante. En $q=0$ la inclinación no hace nada y $\psi'(0)=\mathbb{E}[\ln A]$ es la tasa típica de crecimiento logarítmico, mientras $\psi(1)=\ln\mathbb{E}[A]$ controla el crecimiento esperado. Suponiendo que $\psi$ es finita en un intervalo abierto que contiene $[0,1]$, el teorema de Taylor con resto integral mide exactamente la brecha entre las dos:

$$\psi(1)-\psi'(0)=\int_0^1(1-r)\,\operatorname{Var}_r(L)\,dr.$$

La curvatura registra su separación. El logaritmo del multiplicador esperado supera al multiplicador logarítmico esperado en un promedio ponderado de varianzas inclinadas, que es la desigualdad de Jensen con la holgura escrita explícitamente.

Para la moneda, $\psi(q)=\ln\big((1.5^q+0.5^q)/2\big)$, así que $\psi(1)=0$ y $\psi'(0)$ vale alrededor de -0,144. La ley inclinada $\mathbb P_1$ multiplica la probabilidad de cara por 1,5 y la de ceca por 0,5, que es exactamente la moneda de tres a uno de la sección anterior, y $\psi'(1)$, alrededor de +0,131, es la tasa de crecimiento de las historias que sostienen la media. Para órdenes $q$ en el interior del dominio donde $\psi$ es finita, la inclinación exponencial extiende esta lectura: el momento de orden $q$ del producto está dominado por historias cuya tasa de crecimiento logarítmico está cerca de $\psi'(q)$. Los órdenes cercanos a cero enfatizan crecimientos casi típicos. Los órdenes positivos mayores enfatizan historias de mayor crecimiento.

## El exponente de Kesten, como heurística y como teorema

La sección anterior sigue un producto puro, que puede achicarse hacia cero. Un depósito positivo cambia la pregunta: ¿puede persistir una distribución estacionaria y qué tan pesada es su cola? Ahora agreguemos reposición:

$$Y_{t+1}=A_tY_t+B_t.$$

Desarmando la recursión hacia atrás queda

$$Y_t=B_{t-1}+A_{t-1}B_{t-2}+A_{t-1}A_{t-2}B_{t-3}+\cdots$$

Para pares independientes e idénticamente distribuidos con $A>0$, $\mathbb{E}|\ln A|<\infty$, $\mathbb{E}[\ln A]<0$ y $\mathbb{E}[\ln^+|B|]<\infty$, los productos se achican exponencialmente en casi toda historia mientras los términos $B$ crecen más despacio que cualquier exponencial, así que la serie converge. Su suma es la solución causal estacionaria. Es una función fija de una sucesión de entradas independientes e idénticamente distribuidas, desplazada junto con el tiempo, y hereda de esas entradas la ergodicidad. Las colas pesadas que siguen son colas de un proceso ergódico.

### Qué momentos siguen siendo finitos

En el caso más simple, los momentos se resuelven en pocos renglones. Tomemos $A_t>0$, una reposición constante $B_t=b>0$ y órdenes de momentos $q>0$. Todos los términos de la serie son positivos, así que $Y_t$ es por lo menos su término con $k$ factores, $b\,A_{t-1}\cdots A_{t-k}$, y por la factorización de antes

$$\mathbb E[Y_t^q]\ge b^q\,e^{k\psi(q)}\qquad\text{para todo }k.$$

Si $\psi(q)>0$, hacer crecer $k$ muestra que el momento de orden $q$ es infinito. Si $\psi(q)<0$, es finito. Para $0<q\le1$, la potencia $q$ de una suma de términos positivos es como mucho la suma de sus potencias $q$, así que $\mathbb{E}[Y_t^q]\le b^q\sum_k e^{k\psi(q)}$. Para $q>1$, la desigualdad de Minkowski da $\big(\mathbb{E}[Y_t^q]\big)^{1/q}\le b\sum_k e^{k\psi(q)/q}$. Las dos son series geométricas convergentes. Como $\psi$ es convexa, arranca en cero y ahí tiene pendiente negativa $\mathbb{E}[\ln A]$, es negativa entre cero y su raíz positiva $\kappa$, y positiva después. Esa raíz existe cuando la amplificación es posible, $\mathbb P(A>1)>0$, y $\mathbb{E}[A^q]$ es finita para todo $q$: entonces algún nivel $a>1$ cumple $\mathbb P(A>a)>0$, y $\mathbb{E}[A^q]\ge a^q\,\mathbb P(A>a)$ crece sin límite. Así que los momentos de $Y$ de orden menor que $\kappa$ son finitos y los de orden mayor son infinitos.

### Recuperar el exponente no demuestra la cola

El teorema dice más: la cola es asintótica a una ley de potencia con una constante positiva. Una heurística recupera el exponente, y vale la pena verla por lo que se saltea. Supongamos que $\mathbb P(Y>y)\approx c\,y^{-\kappa}$ para $y$ grande. En el estado estacionario, $Y$ tiene la misma distribución que $AY+B$, con $(A,B)$ independiente de $Y$. Para $y$ grande, ignoremos $B$ y condicionemos a $A$:

$$\mathbb P(AY>y)=\mathbb E\!\left[\mathbb P\!\left(Y>\frac yA\mid A\right)\right]\approx\mathbb E\!\left[c\left(\frac yA\right)^{-\kappa}\right]=c\,y^{-\kappa}\,\mathbb E[A^\kappa].$$

Igualar esto con $c\,y^{-\kappa}$ obliga a que $\mathbb{E}[A^\kappa]=1$, es decir, $\psi(\kappa)=0$. El argumento supone la ley de potencia que debería producir, descarta $B$ y mete una aproximación asintótica dentro de una esperanza, que es justo el tipo de intercambio que la integrabilidad uniforme está para vigilar. Los valores raros y muy grandes de $A$ son donde la aproximación es menos confiable. El exponente sale bien, pero el argumento no es una demostración.

El teorema de Kesten, en la forma escalar desarrollada por Goldie, aporta la justificación que falta.

Para el caso positivo que usamos acá, un conjunto suficiente de supuestos es $A>0$, $B>0$, $\mathbb{E}|\ln A|<\infty$, $\mathbb{E}[\ln A]<0$ y una raíz $\kappa>0$ con $\mathbb{E}[A^\kappa]=1$, $\mathbb{E}[A^\kappa\ln^+A]<\infty$ y $\mathbb{E}[B^\kappa]<\infty$. Acá $\ln^+x=\max(\ln x,0)$. También exigimos que $\ln A$ no esté soportado en $h\mathbb Z$ para ningún $h>0$, y que $\mathbb P(Ac+B=c)<1$ para todo $c$ real, lo que excluye un punto fijo determinista. Entonces $\mathbb P(Y>y)\sim C y^{-\kappa}$ para algún $C>0$. La condición no aritmética importa: si $\ln A$ toma solo múltiplos enteros de un mismo paso, $y^\kappa\mathbb P(Y>y)$ puede conservar oscilaciones en vez de converger a una constante. El [tratamiento de Kevei del caso aritmético](https://arxiv.org/abs/1609.07339) explica esta distinción.

La moneda encaja. Agreguemos un depósito fijo en cada ronda, $Y_{t+1}=M_tY_t+b$. El multiplicador tiene $\mathbb{E}[\ln M]<0$, el cociente $\ln1.5/\ln0.5$ es irracional así que no hay red, y $\mathbb{E}[M]=1$, así que $\kappa=1$. La riqueza estacionaria tiene una cola con exponente uno y media infinita, en línea con la identidad estacionaria $\mathbb{E}[Y]=\mathbb{E}[M]\,\mathbb{E}[Y]+b$, que ningún $\mathbb{E}[Y]$ finito puede cumplir.

Una función conecta así la contracción típica, el crecimiento de momentos y un exponente de cola estacionario. La solución causal estacionaria puede ser ergódica, y en el caso independiente de arriba lo es. Es una conexión entre multiplicación y colas pesadas, no una demostración de no ergodicidad. [Buraczewski y sus colegas](https://arxiv.org/abs/1307.6677) estudian estas recurrencias estacionarias y sus extremos.

### Un ejemplo numérico

Por ejemplo, si $\ln A$ es gaussiano con media $m<0$ y varianza $s^2>0$, entonces $\mathbb{E}[e^{qL}]=e^{qm+q^2s^2/2}$ y $\psi(q)=mq+s^2q^2/2$. Inclinar por $A^q$ corre la media de la gaussiana a $m+qs^2$ y deja su varianza en $s^2$, así que la curvatura es constante y la brecha $\psi(1)-\psi'(0)$ vale $s^2/2$, el conocido arrastre por volatilidad (volatility drag). Un multiplicador lognormal no vive en una red y tiene todos los momentos, así que con una reposición constante positiva se cumplen todas las condiciones y el exponente de cola es $\kappa=-2m/s^2$. Con $m=-0.03$ y $s=0.2$, $\kappa=1.5$, el mismo exponente del ejemplo de Pareto. Entonces $\psi(1)=-0.01<0$, así que la media es finita, y tomar esperanzas en la recursión estacionaria da $\mathbb{E}[Y]=b/(1-e^{-0.01})$, alrededor de $100.5\,b$. Pero $\psi(2)=0.02>0$, así que la varianza es infinita. Bajar la volatilidad a la mitad, $s=0.1$, sube $\kappa$ a seis. La contracción típica y la amplificación ocasional están codificadas en distintas partes de la misma curva: la pendiente en cero da la primera, la raíz positiva da la cola.

## Notas de cálculo

Los resultados de la escala compartida surgen de leyes condicionales de los grandes números. El supuesto $\nu>2$ asegura segundos momentos finitos; la covarianza de cuadrados y la varianza de $Q_N$ requieren además $\nu>4$. Los momentos de $S^2$ salen de multiplicar la densidad gamma inversa por $v^k$ y usar la integral gamma de la sección sobre la cola. Las probabilidades chi cuadrado para $\nu=6$ usan la forma cerrada que existe cuando la cantidad de grados de libertad es par.

La escala de fluctuación $N^{-1/3}$ para la media de Pareto es un resultado del teorema central del límite generalizado que se usa sin demostración; describe errores de cuantiles fijos asintóticamente, no una cota del error de cada trayectoria. Las asintóticas de cola de Kesten–Goldie son un resultado citado, no derivado acá. La frontera de momentos para reposición constante está demostrada completa más arriba, y la heurística de Kesten está señalada como heurística.

En el gráfico de la moneda, la probabilidad de $h$ caras es $\binom{40}{h}2^{-40}$. Su participación en la riqueza esperada es $\binom{40}{h}(3/4)^h(1/4)^{40-h}$. El script del gráfico evalúa esas expresiones directamente, sin simulación.
