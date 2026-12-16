+++
title = "La irrazonable efectividad de los datos, y sus límites"
slug = "the-unreasonable-effectiveness-of-data-and-its-limits"
date = 2026-12-07
description = "Durante cuarenta años ganaron los datos. Pero la ciencia avanza cuando encuentra la regla, y la IA empieza a mostrar lo mismo."
[taxonomies]
keywords = ["ai", "llm", "category theory", "symmetry", "physics", "philosophy"]
[extra]
source_hash = "831be6666548fe5f"
meta_description = "Los datos alcanzan para predecir. Entender pide la regla. Cuarenta años de datos en la IA, y por qué la pregunta de Wigner sigue abierta."
author = "Federico Carrone"
pinned = false
header_image = "/images/photos/santucci-armillary-sphere.webp"
header_image_caption = "Esfera armilar de Antonio Santucci, Florencia, 1588 a 1593, Museo Galileo. Foto: Sailko, CC BY-SA 3.0, vía Wikimedia Commons."
header_image_note = "Anillos dentro de anillos que muestran el cielo como lo describía Ptolomeo, con la Tierra en el centro. El modelo detrás de esta esfera predijo bien el cielo durante siglos y estaba equivocado sobre cómo funciona."
header_image_alt = "Una gran esfera armilar dorada de anillos concéntricos sobre un pie tallado, en una sala de museo oscura con globos más chicos en vitrinas iluminadas detrás"
header_image_position = "center 40%"
+++

En 1960 el físico Eugene Wigner publicó un ensayo, [*The Unreasonable Effectiveness of Mathematics in the Natural Sciences*](https://doi.org/10.1002/cpa.3160130102), sobre la irrazonable efectividad de la matemática en las ciencias naturales. Los matemáticos inventan estructuras por sus propias razones, y décadas después esas mismas estructuras terminan describiendo electrones, planetas y luz con una precisión absurda. Nadie sabe por qué el mundo se puede comprimir en unas pocas ecuaciones. Wigner lo llamó "un regalo maravilloso que ni entendemos ni merecemos".

En 2009 tres investigadores de Google, Alon Halevy, Peter Norvig y Fernando Pereira, le contestaron con un paper cuyo título era un eco deliberado, [*The Unreasonable Effectiveness of Data*](https://doi.org/10.1109/MIS.2009.36). Para problemas como el lenguaje, decían, había que dejar de escribir teorías elegantes. En sus palabras, "los modelos simples y un montón de datos le ganan a modelos más elaborados basados en menos datos".

<!-- more -->

En la ingeniería, los años que siguieron fueron una larga demostración de que Google tenía razón. Uso modelos de lenguaje todos los días, armo empresas arriba de ellos, y a fines de 2025 uno me cambió la forma de trabajar. No escribo esto como escéptico.

Los datos alcanzan para predecir. Entender exige encontrar la regla.

Wigner estaba haciendo la pregunta más profunda. Los datos siempre hicieron falta, pero la ciencia avanzó cuando alguien encontró la regla debajo de las observaciones. Ptolomeo podía decir dónde iba a estar un planeta. Newton podía decir por qué. La matemática de buscar reglas como la de él, simetrías, conservación y piezas que se combinan, está apareciendo ahora dentro del aprendizaje automático, y la evidencia es despareja.

## Epiciclos

Durante unos catorce siglos, los astrónomos predijeron el movimiento de los planetas con el modelo de Ptolomeo. Cada planeta se movía en un círculo chico, el epiciclo, cuyo centro se movía en un círculo más grande alrededor de la Tierra. Ptolomeo agregó un centro desplazado y un punto, el ecuante, para que las velocidades dieran bien. Las tablas armadas con ese modelo predecían posiciones y eclipses lo bastante bien como para hacer calendarios, astrología y navegación.

Copérnico no arregló esto. Thomas Kuhn sostuvo en *La revolución copernicana* que poner el Sol en el centro no mejoró las predicciones, y que Copérnico seguía necesitando círculos montados sobre círculos para que el cielo cerrara. Quienes se pasaron a su sistema lo hicieron porque el conjunto se sostenía mejor, no porque los datos los obligaran.

Círculos que giran sobre círculos son una forma flexible de aproximar una trayectoria que se repite. Apilás suficientes y podés seguir casi cualquier movimiento periódico. Ptolomeo no usaba más que unos pocos por planeta, pero la familia de modelos en la que trabajaba podía ajustar casi cualquier cosa. Lo que no podía era decirte por qué los planetas se movían así.

Kepler pasó años intentando ajustar con círculos las observaciones de Marte de Tycho Brahe, y le erró por ocho minutos de arco. Probó una elipse y funcionó. Newton mostró después por qué las órbitas tenían que ser elipses, con una ley tan chica que entra en una servilleta. Esa ley explicaba Marte, la Luna, las mareas, la caída de las manzanas y las órbitas de los cometas. En el siglo XIX, las irregularidades de la órbita de Urano permitieron calcular dónde tenía que estar un planeta que nadie había visto, y Neptuno apareció casi exactamente ahí.

![Neptuno visto por la Voyager 2 en 1989, un disco azul profundo con una tormenta oval oscura y nubes blancas brillantes.](/images/photos/neptune-voyager-2.webp)

*Neptuno fotografiado por la Voyager 2, 1989. Se lo encontró en 1846 con lápiz y papel, a partir de cómo se portaba mal Urano. NASA/JPL, dominio público.*

Sobre los datos que ya tenés, un buen ajuste y una ley de verdad se ven iguales. La diferencia aparece cuando salís de esos datos.

## Cuarenta años en los que ganaron los datos

En los años ochenta, Frederick Jelinek, que dirigía la investigación en reconocimiento de voz en IBM, habría bromeado con que cada vez que un lingüista se iba de su grupo, el reconocedor mejoraba. Años después [escribió](https://doi.org/10.1007/s10579-005-2693-4) que esperaba que la frase fuera apócrifa, hasta que dos testigos lo convencieron de que la había dicho. Los modelos estadísticos les estaban ganando a las gramáticas escritas a mano.

En 2001 Michele Banko y Eric Brill entrenaron algoritmos simples con hasta mil millones de palabras ([*Scaling to Very Very Large Corpora for Natural Language Disambiguation*](https://aclanthology.org/P01-1005/)). La precisión siguió subiendo a medida que crecían los datos, y cuál algoritmo ganaba fue cambiando en el camino. Propusieron dedicarle menos tiempo a mejorar los algoritmos y más a juntar datos. Más datos le ganan a mejores algoritmos.

En 2008 Chris Anderson, por entonces editor de Wired, anunció [*The End of Theory*](https://www.wired.com/2008/06/pb-theory/): con suficientes datos, la correlación alcanza. En 2011, en un simposio por los 150 años del MIT, Noam Chomsky criticó a los modelos estadísticos del lenguaje por aproximar datos sin explicar nada. "Esa es una noción de éxito muy novedosa", dijo. "No conozco nada parecido en la historia de la ciencia." Norvig le contestó en [*On Chomsky and the Two Cultures of Statistical Learning*](https://norvig.com/chomsky.html). Un modelo probabilístico, sostiene, puede ser la explicación.

En 2013 Nassim Taleb [marcó el costo](https://www.wired.com/2013/02/big-data-means-big-errors-people/). Más datos suelen querer decir más variables, y las correlaciones espurias crecen mucho más rápido que las de verdad. En 2019 Rich Sutton escribió [*The Bitter Lesson*](http://www.incompleteideas.net/IncIdeas/BitterLesson.html). A lo largo de setenta años de investigación en IA, los métodos generales que escalan con la computación les ganaron a los métodos armados con lo que la gente ya sabía del dominio, en el ajedrez, en el Go, en la voz y en la visión.

En los problemas que los ingenieros tenían que entregar, los datos ganaron durante cuarenta años. Wigner preguntaba cómo distinguir una compresión de verdad de un ajuste.

## Escalar como el epiciclo moderno

Un modelo de lenguaje grande se entrena para predecir el próximo pedazo de texto. No aprende el mundo directamente. Aprende cómo la gente describe el mundo, hechos, frases y errores de tipeo juntos. El error baja de una forma regular cuando agregás parámetros, datos y cómputo, y cada nueva baja fija de ese error pide un aumento multiplicativo del cómputo.

La estructura que aprende, la que sea, queda repartida en miles de millones de parámetros. No la podemos leer, empeora lejos de los datos que vio, y a menudo no logra combinar lo que sabe. Lo que el escalado mira es un error promedio. Una respuesta equivocada dicha con seguridad, o un razonamiento que se rompe cuando reformulás la pregunta, es raro y grande, y el promedio puede seguir bajando mientras esas fallas se quedan donde estaban.

Eso no vuelve inútiles a los modelos. Las tablas de Ptolomeo tampoco eran inútiles. La escala compró precisión como la compró él, con una familia flexible de modelos y mucho ajuste.

Los modelos sí aprenden piezas que vale la pena reusar. Para una relación como "es la capital de", más o menos el mismo paso sirve para muchos sujetos ([Hernandez y otros, 2024](https://arxiv.org/abs/2308.09124)). Un circuito chico que copia patrones aparece en modelos de muchos tamaños y hace gran parte del trabajo de aprender con unos pocos ejemplos en el prompt ([Olsson y otros, 2022](https://arxiv.org/abs/2209.11895)). Algo de lo que pide un prompt se puede llevar a otro contexto y sumar a otra tarea ([Todd y otros, 2024](https://arxiv.org/abs/2310.15213)).

Donde fallan es al juntar las piezas. Un modelo puede saber que la torre Eiffel está en París y que París está en Francia y aun así no llegar, en una sola pasada, a que la torre está en Francia. El primer paso sale bien y el segundo mucho menos, a menudo porque arranca demasiado tarde en la red como para terminar ([Yang y otros, 2024](https://arxiv.org/abs/2402.16837); [Biran y otros, 2024](https://arxiv.org/abs/2406.12775)). Entrenados con "A es B", los modelos no aprenden "B es A", lo que se llamó la [maldición de la inversión](https://arxiv.org/abs/2309.12288). Bajo ciertos supuestos, combinar esas piezas lineales tampoco puede expresar una negación ([Chang, Mucsányi y Oh](https://arxiv.org/abs/2601.21601)).

Hacer que el modelo escriba el paso del medio arregla muchas de estas fallas. Escribe los dos hechos y después contesta. La combinación queda en el texto, cada paso extra cuesta cómputo y se puede equivocar, y acordarse de la conclusión no es lo mismo que poder derivarla. El paso escrito consigue la respuesta sin meter la regla en el modelo.

## La estructura que busca la ciencia

Hay cientos de diseños de redes que en el papel parecen distintos, y cada vez más resultan ser el mismo objeto visto dos veces. En 2020 [Katharopoulos y sus colegas](https://arxiv.org/abs/2006.16236) mostraron que un transformer con un tipo más simple de atención se puede correr de a un pedazo de texto por vez, guardando un estado, exactamente como una red más vieja lee una secuencia paso a paso. En 2024 [Tri Dao y Albert Gu](https://arxiv.org/abs/2405.21060) mostraron que una familia amplia de diseños de atención, y otra familia de modelos de secuencias que incluye a Mamba, son dos vistas del mismo objeto matemático.

El parecido se puede medir. Pegás la primera mitad de una red entrenada a la segunda mitad de otra y, con una capa simple en el medio, sigue funcionando ([Bansal, Nakkiran y Barak, 2021](https://arxiv.org/abs/2106.07682)). A medida que los modelos crecen, las distancias entre ejemplos se parecen más entre diseños distintos, y entre imágenes y texto ([Huh, Cheung, Wang e Isola, 2024](https://arxiv.org/abs/2405.07987)). En 2025 [Jha y sus colegas](https://arxiv.org/abs/2505.12540) tradujeron entre los espacios internos de modelos de texto que no tenían nada que ver, sin ejemplos emparejados, y eso solo funciona si esos espacios comparten una geometría.

Los datos de entrenamiento compartidos son la explicación obvia siempre que dos modelos hayan leído la misma internet, así que no quiero anotar esto como un punto para Wigner. Diseños distintos, porciones distintas de datos, y un modelo de imágenes al lado de uno de texto, le cuestan más a esa explicación. Los datos compartidos siguen en juego.

En 1872 Felix Klein propuso el Programa de Erlangen. Una geometría, dijo, es lo que no cambia cuando rotás, desplazás o reflejás una figura.

En 2021 Bronstein, Bruna, Cohen y Veličković intentaron llevar ese hábito al aprendizaje profundo, en [*Geometric Deep Learning*](https://arxiv.org/abs/2104.13478). Un gato corrido unos píxeles sigue siendo un gato, así que la etiqueta tiene que quedarse quieta y lo que le encuentra las orejas tiene que moverse con él. Si metés eso en el diseño, te queda el reconocimiento por capas que se usa con las imágenes. Un grafo es el mismo grafo si le renumerás los nodos, así que una red para grafos tiene que ignorar los números. La atención, sola, ve una bolsa sin orden, hasta que unas marcas de posición y una prohibición de mirar adelante devuelven la secuencia.

En 1918 Emmy Noether demostró que una simetría continua de una ley física viene con una cantidad que se conserva. Si las leyes no cambian con el tiempo, se conserva la energía. Si no cambian de un lugar a otro, se conserva el momento. Si no cambian al rotar, se conserva el momento angular. La simetría también aparece en los pesos de una red, y fija cantidades durante el entrenamiento. Intercambiar dos neuronas junto con sus conexiones deja la salida igual, y eso es parte de por qué dos redes entrenadas por separado a menudo se pueden fusionar una vez que las neuronas quedan alineadas ([Ainsworth, Hayase y Srinivasa, 2023](https://arxiv.org/abs/2209.04836)).

Los modelos grandes encuentran geometría por su cuenta, sin que nadie se la instale. Muchos conceptos se alinean en direcciones ([Park, Choe y Veitch](https://arxiv.org/abs/2311.03658)). Lo que separa mamífero de ave puede quedar en ángulo recto con lo que separa animal de planta ([Park y sus colegas](https://arxiv.org/abs/2406.01506)). Los días de la semana se apoyan en un círculo, y las ciudades y las fechas se pueden leer de las activaciones internas ([Engels y otros, 2025](https://arxiv.org/abs/2405.14860); [Gurnee y Tegmark, 2024](https://arxiv.org/abs/2310.02207)). Un transformer que solo vio jugadas legales de Otelo arma un tablero que nunca le mostraron ([Li y otros, 2023](https://arxiv.org/abs/2210.13382)). La escala encuentra estructura, como decía Norvig.

La teoría de categorías, de Samuel Eilenberg y Saunders Mac Lane en 1945, pregunta cómo se componen las cosas. A una cosa se la puede conocer por sus relaciones, que es lo que J. R. Firth dijo de las palabras en 1957: "a una palabra hay que conocerla por la compañía que frecuenta". Esa es la apuesta de un modelo de lenguaje, y [Bradley, Terilla y Vlassopoulos](https://arxiv.org/abs/2106.07890) la volvieron precisa. En 2024 [Gavranović, Veličković y sus colegas](https://arxiv.org/abs/2402.15332) trataron la simetría como un caso de un patrón algebraico más amplio, que también cubre redes que repiten un paso o parten un trabajo en partes.

Las simetrías de los datos le dan forma al diseño, y las simetrías de los pesos mantienen cantidades fijas durante el entrenamiento. La composición, si las piezas guardadas se pueden usar juntas, es la que sigue abierta.

## Métodos que buscan reglas

En 2022 Yann LeCun propuso JEPA, en [*A Path Towards Autonomous Machine Intelligence*](https://openreview.net/forum?id=BZ5a1r-kVsf). Donde un modelo de lenguaje predice el próximo pedazo de texto y un modelo de imágenes predice píxeles, JEPA predice adentro de una representación comprimida e ignora el detalle que no se puede predecir, la posición de cada hoja, la redacción exacta de una oración. Una física hace lo mismo cuando ignora el color de una pelota y escribe la ecuación de movimiento. [V-JEPA 2](https://arxiv.org/abs/2506.09985), una versión de video entrenada con menos de 62 horas de filmación de robots y con las acciones del robot, planificó movimientos de brazos en laboratorios que no había visto. De ahí no sale una ecuación.

El paso siguiente mete la red adentro de una teoría. En [*Universal Differential Equations for Scientific Machine Learning*](https://arxiv.org/abs/2001.04385), Christopher Rackauckas y sus colegas escriben la física conocida como una ecuación diferencial, dejan que una red chica aprenda solo el pedazo que falta, y después buscan una ecuación corta, con unos pocos términos que se quedan y el resto que se tira. Es el método de Brunton, Proctor y Kutz ([2016](https://doi.org/10.1073/pnas.1517384113)).

Los zorros y los conejos son el ciclo completo. Al modelo le dan las partes de las ecuaciones de Lotka-Volterra que dicen cómo se reproducen los conejos y cómo se mueren los zorros, y no los términos de cómo las dos especies se modifican entre sí. Una red chica aprende esos términos que faltan a partir de un tramo corto y ruidoso de datos. La búsqueda convierte la red en dos términos de la forma correcta, con coeficientes cercanos a los verdaderos. Si corrés las ecuaciones recuperadas más allá de la última observación, siguen el sistema real bien después de los datos de los que salieron. La misma búsqueda, sin la red, no recuperó las ecuaciones con esos datos.

[Cranmer y sus colegas](https://arxiv.org/abs/2006.11287) recuperaron leyes de fuerza conocidas a partir de redes sobre grafos armadas alrededor de la forma del problema, y encontraron una fórmula nueva para la concentración de materia oscura en una simulación. [AI Feynman](https://doi.org/10.1126/sciadv.aay2631), de Udrescu y Tegmark, redescubrió las cien ecuaciones de su prueba, sacadas de las *Feynman Lectures*, con datos limpios y las variables ya elegidas. Elegir las variables suele ser la parte difícil.

Así se ve haber encontrado una regla. Dos términos en vez de miles de pesos, que siguen sirviendo más allá de los datos, como la gravitación sirvió para Neptuno, y que siguen siendo las mismas ecuaciones adentro de un modelo más grande de un ecosistema, a partir de una serie corta y ruidosa, porque la estructura hizo parte del trabajo.

Los modelos de lenguaje cubren un terreno enorme y fallan esa lista justo donde se nota, en el disparate dicho con seguridad y en el razonamiento que se rompe si reformulás la pregunta. La lista no vuelve verdadera a una regla. La ley de Newton la cumplía y aun así no dio cuenta de un desvío en la órbita de Mercurio. Lo que Kuhn anotó en 1977, precisión más consistencia, alcance, simplicidad y fecundidad, es lo que los científicos usaron para elegir, y un ajuste solo aporta lo primero.

El lado de la estructura se ganó la desconfianza publicando definiciones mientras el otro lado entregaba sistemas que funcionaban. Los papers de teoría de categorías de 2025 y 2026 en general siguen por ahí. Mahadevan da una sola descripción de la atención y de los modelos que generan imágenes refinando ruido ([2026](https://arxiv.org/abs/2605.27259)). Otro grupo penaliza a la atención cuando rompe el patrón y [reporta mejoras](https://doi.org/10.1007/978-3-032-18162-6_3) en pruebas chicas, cerca de la escala de GPT-2 o en un benchmark chico de composición, y no encontré una replicación independiente. Escribir los pasos alcanzó para rodear la maldición de la inversión. Un programa cede cuando un rival parece capaz de hacer lo que él no puede, y eso no se mostró.

Los hechos contingentes, quién ganó una elección o qué quiere decir una palabra en Buenos Aires, sí piden un modelo enorme ajustado a los datos, y puede no haber una ley compacta del lenguaje entero. La ciencia, la ingeniería, la matemática y la planificación tienen leyes compactas, y también la lógica, la aritmética y la causa y el efecto. Un modelo puede memorizar un uso de Buenos Aires. No debería tener que memorizar que una torre que está en París está en Francia.

## Ya está pasando

El 20 de noviembre de 2026, Levent Alpöge, trabajando con Claude, publicó una demostración de la hipótesis de Riemann escrita en unos 17 millones de líneas de Lean. Conté esa semana en [*Noviembre de 2026: el mes en que se aceleró la historia*](https://www.421.news/es/noviembre-de-2026-el-mes-en-que-se-acelero-la-historia/). Al día siguiente, el Lean FRO y la Mathlib Initiative confirmaron que habían revisado la prueba con verificadores desarrollados por separado, y que el teorema coincidía con el enunciado de la hipótesis que ya estaba en Mathlib, la biblioteca de matemática formalizada y revisada por personas. En septiembre de 2026 Claude [formalizó el último teorema de Fermat](https://www.anthropic.com/research/formalizing-fermats-last-theorem) de la misma manera.

Yo había tomado los pasos escritos como la objeción. Son la evidencia. El modelo produjo millones de pasos candidatos con el mismo ajuste flexible, cada uno escrito y cada uno revisado por un programa chico en el núcleo de Lean, que conoce un puñado de reglas de la lógica y nada más. Los hechos se combinaron en la demostración, donde un verificador podía ver la combinación, no adentro de los pesos.

El verificador es chico y no le importa con qué datos se entrenó el modelo, y un teorema demostrado una vez se puede reusar después. Mathlib es esa reutilización hecha biblioteca. Chomsky tenía razón en que predecir no es explicar, y Norvig tenía razón en que aprender les gana a las reglas escritas a mano, que es también la lección amarga de Sutton, incluidos los consejos de ajedrez de los grandes maestros. Lo que estos métodos incorporan es la búsqueda de simetría, conservación y composición. Ninguno de los dos lados ofrecía eso en 2009. Las demostraciones son esa búsqueda a escala. El modelo propone más pasos de los que podría producir una persona, un conjunto chico de reglas decide cuáles quedan en pie, y para noviembre de 2026 generar era barato y verificar no. No hace falta confiar en el generador, solo en el verificador, y el verificador es lo bastante chico como para auditarlo.

En [*Una prueba vale lo que vale su spec*](@/articles/2026-06-06-formal-verification-moves-trust/index.es.md) argumenté que la verificación formal pone el riesgo en el enunciado que pediste que se demostrara. Lean puede certificar 17 millones de líneas y no te puede decir que demuestran el enunciado que querías. Por eso importó que coincidiera con la formulación de la hipótesis de Riemann que está en Mathlib. Las pruebas apuntadas a la conjetura de Valiant todavía necesitan que alguien diga que son esa conjetura y no una vecina.

El largo de la demostración no le contesta a Wigner. Diecisiete millones de líneas pueden mostrar que un enunciado es verdadero y dejar la razón opaca, y las máquinas terminaron antes de que los matemáticos tuvieran tiempo de leer. Tenemos un enunciado verificado, y no la comprensión que vino con la ley de Newton. Sacar las ideas de ese texto formal es ahora un problema de investigación, y es el tipo de problema para el que sirven estos métodos.

![Grabado de Kepler con la trayectoria de Marte vista desde la Tierra, una maraña de curvas con rulos dentro de un círculo marcado con los signos del zodíaco, con las inscripciones Initium 1580 y Finis 1596.](/images/photos/kepler-mars-astronomia-nova.webp)

*La trayectoria de Marte vista desde la Tierra, de 1580 a 1596, en* Astronomia Nova *de Kepler (1609). Vista desde el Sol, los rulos son una sola elipse. Dominio público, vía Wikimedia Commons.*

Dos pruebas permitirían que este cuadro falle, y ninguna de las dos se corrió en modelos de lenguaje grandes. Tomá la respuesta de una relación, volvela a meter como sujeto de la siguiente, y comparala con una relación ajustada directo al par. Las relaciones con forma de árbol, forzadas a una representación plana, tendrían que romperse en lugares que se pueden nombrar de antemano. Abandonaría la posición si los métodos que arrancan por la estructura siguen perdiendo a escala, si un modelo más grande encadena dos hechos que aprendió por separado sin escribir el paso del medio, o si el parecido entre modelos es solo que entrenaron con los mismos datos.

Newton no le ganó a Ptolomeo agregando más círculos. Cambió el espacio de hipótesis para que se pudiera encontrar una ley simple. En 2009 la apuesta correcta era más datos, y pagó durante diecisiete años. Nos dio una versión extraordinaria de la máquina de Ptolomeo. En noviembre de 2026 vimos qué pasa cuando esa máquina trabaja bajo reglas que tiene que obedecer. Lo que todavía falta es lo de Wigner, entender por qué funcionan las leyes que encuentra.
