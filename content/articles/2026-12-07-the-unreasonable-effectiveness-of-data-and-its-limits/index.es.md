+++
title = "La irrazonable efectividad de los datos, y sus límites"
slug = "the-unreasonable-effectiveness-of-data-and-its-limits"
date = 2026-12-07
description = "En 1960 Wigner se asombró ante la irrazonable efectividad de la matemática. En 2009 Google le respondió con la irrazonable efectividad de los datos, y desde entonces la inteligencia artificial no hizo más que darle la razón a Google. La simetría, las leyes de conservación y la composición, de Klein y Noether a la teoría de categorías, apuntan a una IA que busca las reglas del mundo como lo hace la ciencia."
[taxonomies]
keywords = ["ai", "llm", "category theory", "symmetry", "physics", "philosophy"]
[extra]
source_hash = "f52967944580da91"
meta_description = "La matemática de Wigner contra los datos de Google. Qué dicen la simetría, las leyes de conservación y la teoría de categorías sobre una IA que encuentra reglas en vez de ajustar datos."
author = "Federico Carrone"
pinned = false
math = true
header_image = "/images/photos/santucci-armillary-sphere.webp"
header_image_caption = "Esfera armilar de Antonio Santucci, Florencia, 1588 a 1593, Museo Galileo. Foto: Sailko, CC BY-SA 3.0, vía Wikimedia Commons."
header_image_note = "Anillos dentro de anillos que muestran el cielo como lo describía Ptolomeo, con la Tierra en el centro. El modelo detrás de esta esfera predijo bien el cielo durante siglos y estaba equivocado sobre cómo funciona."
header_image_alt = "Una gran esfera armilar dorada de anillos concéntricos sobre un pie tallado, en una sala de museo oscura con globos más chicos en vitrinas iluminadas detrás"
header_image_position = "center 40%"
machine_translated = true
+++

En 1960 el físico Eugene Wigner publicó un ensayo llamado [*La irrazonable efectividad de la matemática en las ciencias naturales*](https://doi.org/10.1002/cpa.3160130102) (*The Unreasonable Effectiveness of Mathematics in the Natural Sciences*). Los matemáticos inventan estructuras por sus propias razones, y décadas después esas mismas estructuras resultan describir electrones, planetas y luz con una precisión absurda. Nadie sabe por qué el mundo se puede comprimir en unas pocas ecuaciones. Wigner lo llamó "un regalo maravilloso que no entendemos ni merecemos".

En 2009 tres investigadores de Google, Alon Halevy, Peter Norvig y Fernando Pereira, le respondieron con un paper cuyo título era un eco deliberado, [*The Unreasonable Effectiveness of Data*](https://doi.org/10.1109/MIS.2009.36). Argumentaban que para problemas como el lenguaje había que dejar de intentar escribir teorías elegantes. En sus palabras, "los modelos simples con muchos datos le ganan a modelos más elaborados basados en menos datos".

<!-- more -->

Desde entonces, la inteligencia artificial fue una larga demostración de que Google tenía razón. Uso modelos de lenguaje todos los días, armo empresas sobre ellos, y hace un año uno de ellos cambió mi forma de trabajar. No escribo esto como escéptico.

Aun así, creo que Wigner estaba haciendo la pregunta más profunda. Los datos siempre fueron necesarios, pero la ciencia avanzó cuando alguien encontró la regla que había debajo, y las reglas que perduraron tenían algunas cosas en común. Respetaban simetrías, implicaban leyes de conservación y se podían combinar con otras reglas. La matemática de esa búsqueda, que va de Felix Klein y Emmy Noether a la teoría de categorías, está apareciendo ahora dentro del aprendizaje automático. Quiero repasar qué muestra y dónde la evidencia es débil. También creo que las demostraciones verificadas por máquinas sobre las que escribí el mes pasado ya dan parte de la respuesta.

## Epiciclos

Durante unos catorce siglos, los astrónomos predijeron el movimiento de los planetas con el modelo de Ptolomeo. Cada planeta se movía sobre un círculo chico, el epiciclo, cuyo centro se movía sobre un círculo más grande alrededor de la Tierra. Ptolomeo agregó un centro desplazado y un punto llamado ecuante para que las velocidades dieran bien. Las tablas construidas con ese modelo predecían las posiciones de los planetas y los eclipses lo suficientemente bien como para hacer calendarios, astrología y navegación.

Copérnico no resolvió esto. Thomas Kuhn sostuvo en *La revolución copernicana* que poner al Sol en el centro no mejoró las predicciones, y que Copérnico seguía necesitando círculos montados sobre círculos para que el cielo diera bien. Los que se pasaron a su sistema lo hicieron porque cerraba mejor, no porque los datos los obligaran.

En términos modernos, círculos que giran sobre círculos son términos de una serie de Fourier. Con suficientes se puede aproximar casi cualquier trayectoria periódica. Ptolomeo no usaba más que unos pocos por planeta, pero la familia de modelos en la que trabajaba podía ajustar casi cualquier cosa. Lo que no podía era decirte por qué los planetas se movían como se movían.

Kepler pasó años intentando ajustar las observaciones de Marte de Tycho Brahe con círculos y falló por ocho minutos de arco. Probó con una elipse y funcionó. Después Newton mostró por qué las órbitas tenían que ser elipses, con una ley tan chica que entra en una servilleta. Esa ley explicaba Marte, la Luna, las mareas, la caída de las manzanas y las órbitas de los cometas. En el siglo XIX, las irregularidades en la órbita de Urano permitieron calcular dónde tenía que estar un planeta que nadie había visto, y Neptuno apareció casi exactamente ahí.

![Neptuno visto por la Voyager 2 en 1989, un disco azul profundo con una tormenta oval oscura y nubes blancas brillantes.](/images/photos/neptune-voyager-2.webp)

*Neptuno fotografiado por la Voyager 2, 1989. Se descubrió en 1846 con lápiz y papel, a partir de cómo se portaba mal Urano. NASA/JPL, dominio público.*

Sobre los datos que ya tenés, un buen ajuste y una ley de verdad se ven iguales. La diferencia aparece recién cuando salís de esos datos.

## Cuarenta años de victorias de los datos

La discusión entre leyes y datos es más vieja que el deep learning. En los años ochenta Frederick Jelinek, que dirigía la investigación en reconocimiento de voz en IBM, habría bromeado con que cada vez que un lingüista dejaba su grupo, el reconocedor mejoraba. Años después [escribió](https://doi.org/10.1007/s10579-005-2693-4) que esperaba que la frase fuera apócrifa, hasta que dos testigos lo convencieron de que la había dicho. Los modelos estadísticos les estaban ganando a las gramáticas escritas a mano.

En 2001 Michele Banko y Eric Brill entrenaron algoritmos de aprendizaje simples con hasta mil millones de palabras en [*Scaling to Very Very Large Corpora for Natural Language Disambiguation*](https://aclanthology.org/P01-1005/). La precisión seguía subiendo a medida que crecían los datos, y el orden entre los algoritmos cambiaba en el camino. Sugirieron que el campo repensara cuánto tiempo dedicaba a mejorar algoritmos en vez de juntar datos. La industria lo convirtió en un eslogan, más datos le ganan a mejores algoritmos.

Ese mismo año el estadístico Leo Breiman describió [*dos culturas*](https://doi.org/10.1214/ss/1009213726) del modelado estadístico. Una supone un modelo de cómo la naturaleza produce los datos y estima sus parámetros. La otra trata a la naturaleza como una caja negra y juzga a un algoritmo solo por lo bien que predice. Breiman estimaba que casi todos los estadísticos académicos pertenecían a la primera cultura, y argumentaba que tenían que acercarse a la segunda.

En 2008 Chris Anderson, entonces editor de Wired, fue más lejos en [*The End of Theory: The Data Deluge Makes the Scientific Method Obsolete*](https://www.wired.com/2008/06/pb-theory/). Con suficientes datos, escribió, la correlación alcanza. Al año siguiente llegó el paper de Google. En 2011, en un simposio por los 150 años del MIT, Noam Chomsky criticó a los modelos estadísticos del lenguaje por aproximar datos sin explicar nada. "Es una noción de éxito muy novedosa", dijo. "No conozco nada parecido en la historia de la ciencia". Norvig le respondió en [*On Chomsky and the Two Cultures of Statistical Learning*](https://norvig.com/chomsky.html). Vale la pena leer su respuesta porque no es anticientífica. A Norvig también le importa la explicación. Argumenta que los modelos probabilísticos suelen ser la mejor explicación que tenemos de algo tan desordenado como el lenguaje.

En 2013 Nassim Taleb [señaló el costo](https://www.wired.com/2013/02/big-data-means-big-errors-people/). Más datos suelen significar más variables, y la cantidad de correlaciones espurias crece mucho más rápido que la de correlaciones reales.

En 2019 Rich Sutton escribió [*The Bitter Lesson*](http://www.incompleteideas.net/IncIdeas/BitterLesson.html). En setenta años de investigación en IA, observó, los métodos generales que escalan con cómputo, la búsqueda y el aprendizaje, terminaron ganándoles a los métodos construidos sobre el conocimiento humano del dominio. Pasó en el ajedrez, en el Go, en el reconocimiento de voz y en la visión. Después llegaron las leyes de escala y los grandes modelos de lenguaje, la versión más fuerte del argumento de los datos que alguien haya construido.

Durante cuarenta años los datos ganaron todas las discusiones de ingeniería. Wigner preguntaba otra cosa. Quería saber por qué el mundo se puede comprimir, y cómo darnos cuenta de que encontramos la compresión correcta.

## Escalar como el epiciclo moderno

Un gran modelo de lenguaje se entrena para predecir el próximo token de texto humano. No aprende el mundo directamente. Aprende la estadística de cómo la gente describe el mundo, y tiene que aprenderla entera, los hechos junto con la forma de decirlos, el formato, los errores de tipeo y las mañas de cada autor. Las leyes de escala dicen que la pérdida cae como una ley de potencias en parámetros, datos y cómputo. En la práctica eso significa que cada nueva baja fija de la pérdida necesita un aumento multiplicativo de cómputo.

Estos modelos aprenden mucha más estructura de la que esperaban sus críticos, y voy a volver sobre eso. Pero la estructura que aprenden está repartida entre miles de millones de parámetros. No la podemos leer, se degrada fuera de la distribución de entrenamiento y los modelos muchas veces no logran combinar lo que saben.

Las leyes de escalamiento además miden lo que no importa para las fallas que nos preocupan. La pérdida es un promedio. Los errores que importan, una respuesta equivocada dicha con seguridad o un razonamiento que se rompe cuando reformulás la pregunta, son raros y grandes, y un promedio dice poco sobre ellos. La curva de pérdida puede seguir bajando mientras la cola queda donde estaba.

![Dos gabinetes negros de la supercomputadora Frontier en Oak Ridge con un largo pasillo de racks de servidores entre ellos, bajo luces brillantes y bandejas de cables amarillas.](/images/photos/frontier-supercomputer.webp)

*La supercomputadora Frontier del Oak Ridge National Laboratory. Foto: OLCF at ORNL, CC BY 2.0, vía Wikimedia Commons.*

Eso no hace que los modelos de lenguaje sean inútiles ni falsos. Las tablas de Ptolomeo tampoco eran inútiles. Fueron la mejor tecnología disponible durante siglos. Creo que escalar compró precisión más o menos como lo hizo Ptolomeo, con una familia flexible de modelos y mucho ajuste.

## El zoológico de arquitecturas es más chico de lo que parece

El campo produjo cientos de diseños, de redes convolucionales y recurrentes a redes sobre grafos, transformers y modelos de espacio de estados. En el papel se ven muy distintos, y cada vez más resultan ser variaciones de lo mismo.

Algunas equivalencias son exactas. [Katharopoulos y sus colegas](https://arxiv.org/abs/2006.16236) mostraron en 2020 que un transformer con atención lineal se puede correr de a un token por vez con un estado acumulado, exactamente como una red recurrente. En 2024 [Tri Dao y Albert Gu](https://arxiv.org/abs/2405.21060) mostraron que una clase amplia de variantes de atención y de modelos de espacio de estados como Mamba son dos caras del mismo objeto matemático.

Otra parte de la evidencia es empírica. Redes distintas entrenadas con los mismos datos aprenden representaciones que se pueden medir como parecidas ([Kornblith et al., 2019](https://arxiv.org/abs/1905.00414)). Podés tomar la primera mitad de una red entrenada, pegarla a la segunda mitad de otra con una capa simple, y sigue funcionando ([Bansal, Nakkiran y Barak, 2021](https://arxiv.org/abs/2106.07682)). En 2024 [Huh, Cheung, Wang e Isola](https://arxiv.org/abs/2405.07987) propusieron la Hipótesis de la Representación Platónica. A medida que los modelos crecen, la forma en que miden la distancia entre datos se vuelve más parecida, entre arquitecturas e incluso entre visión y lenguaje. En 2025 [Jha y sus colegas](https://arxiv.org/abs/2505.12540) tradujeron entre los espacios de embeddings de modelos de texto sin relación entre sí y sin ningún dato emparejado, algo que solo funciona si esos espacios comparten una geometría común.

Hay una explicación alternativa obvia. Modelos entrenados con la misma internet podrían converger porque vieron los mismos datos, y no porque el mundo tenga una sola estructura. No lo puedo descartar. Pero cuando arquitecturas distintas, entrenadas con porciones distintas de datos e incluso con modalidades distintas, siguen llegando a una geometría interna parecida, creo que están captando algo del mundo y no del conjunto de entrenamiento. Es un punto para Wigner.

## Klein: la estructura es lo que no cambia

En 1872 Felix Klein propuso lo que se conoció como el Programa de Erlangen. Una geometría, dijo, se define por sus simetrías. La geometría euclídea estudia las propiedades que no cambian cuando rotás, trasladás o reflejás una figura. Si cambiás el grupo de transformaciones permitidas obtenés otra geometría, donde en una importan las distancias, en otra solo los ángulos y en una tercera solo las incidencias.

![Una pared de azulejos nazaríes esmaltados en azul, verde, negro y ocre, con piezas en forma de estrella que se repiten encastradas en un patrón regular.](/images/photos/nasrid-tilework-granada.webp)

*Alicatado nazarí, Convento de San Francisco, Granada. Los artesanos de Al-Ándalus exploraron las simetrías del plano siglos antes de que los matemáticos demostraran que hay exactamente diecisiete maneras de repetir un patrón sobre él. Foto: José Luis Filpo Cabana, CC BY 4.0, vía Wikimedia Commons.*

En 2021 Michael Bronstein, Joan Bruna, Taco Cohen y Petar Veličković publicaron [*Geometric Deep Learning: Grids, Groups, Graphs, Geodesics, and Gauges*](https://arxiv.org/abs/2104.13478), que describen como un intento de llevar la mentalidad del Programa de Erlangen al deep learning. Su argumento es que las arquitecturas que funcionan no fueron inventos arbitrarios. Buena parte de su forma sale de las simetrías de los datos. Un gato sigue siendo un gato si se mueve unos píxeles a la derecha, así que la etiqueta tiene que ser invariante a los desplazamientos y los mapas de características que ubican sus orejas tienen que desplazarse con él. Incorporar eso te da las convoluciones. Un grafo sigue siendo el mismo grafo si renumerás sus nodos, así que las redes sobre grafos tienen que ser indiferentes a la numeración. La atención por sí sola trata a su entrada como un conjunto, y las codificaciones de posición y las máscaras causales son la forma de devolverle el orden.

La simetría no elige la arquitectura entera por vos. Descarta muchas malas opciones y te dice por dónde empezar. Te preguntás qué transformaciones dejan igual el significado de tus datos, y una buena parte de la red sale de ahí.

## Noether: la simetría da conservación

En 1918 Emmy Noether demostró lo que muchos físicos consideran el teorema más lindo de la física. Cada simetría continua de la acción de un sistema físico corresponde a una cantidad conservada. Si las leyes no cambian con el tiempo, se conserva la energía. Si no cambian de un lugar a otro, se conserva el momento. Si no cambian con las rotaciones, se conserva el momento angular. Leyes de conservación que los físicos habían encontrado de a una mediante experimentos resultaron ser consecuencias de la simetría.

El libro de geometric deep learning cita a Noether como ejemplo de hasta dónde puede llevar la simetría a una ciencia. Menos conocido es que un análogo cercano de su teorema aparece en el entrenamiento de redes neuronales.

Una red tiene simetrías en sus parámetros, formas de cambiar los pesos que no cambian la función que calcula. Si multiplicás los pesos de entrada de una neurona ReLU por una constante positiva y dividís sus pesos de salida por la misma constante, la salida es idéntica. Si intercambiás dos neuronas ocultas junto con sus conexiones, la salida es idéntica. Si modelás el entrenamiento como un flujo de gradiente, el límite continuo del descenso por gradiente, muchas simetrías continuas de este tipo te dan una cantidad que queda fija durante el entrenamiento. [Kunin y sus colegas](https://arxiv.org/abs/2012.04728) lo desarrollaron en *Neural Mechanics* en 2021. También mostraron que las tasas de aprendizaje finitas, el momentum y el weight decay rompen estas leyes de maneras que se pueden calcular, lo que explica cómo evolucionan de verdad las normas de los pesos durante el entrenamiento.

La atención tiene una simetría grande de este tipo. Una cabeza usa sus matrices de consulta y clave solo a través del producto $W_Q W_K^\top$. Si reemplazás $W_Q$ por $W_Q A$ y $W_K$ por $W_K A^{-\top}$ para cualquier matriz invertible $A$, la cabeza calcula lo mismo. Bajo flujo de gradiente, el mismo argumento que [Du, Hu y Lee](https://arxiv.org/abs/1806.00900) usaron para productos de capas dice que

$$W_Q^\top W_Q - W_K^\top W_K$$

se mantiene constante, y algo parecido vale para las matrices de valor y de salida. [Marcotte, Gribonval y Peyré](https://arxiv.org/abs/2506.06194) obtuvieron el conjunto completo de leyes de conservación para la atención y las redes residuales en 2025 y midieron cuánto se aparta de ellas el entrenamiento discreto. Los modelos de lenguaje reales complican el panorama. Los embeddings de posición rotatorios se meten entre la consulta y la clave y rompen parte de esta simetría, y optimizadores como Adam no son un flujo de gradiente. La simetría discreta de intercambiar neuronas, por su parte, explica por qué redes entrenadas por separado muchas veces se pueden fusionar una vez que se ponen sus neuronas en el mismo orden ([Ainsworth, Hayase y Srinivasa, 2023](https://arxiv.org/abs/2209.04836)).

Así que la simetría aparece dos veces, en la arquitectura que elegimos antes de entrenar y en lo que el entrenamiento deja intacto.

![Fotografía en blanco y negro de técnicos armando la cámara de burbujas Gargamelle en el CERN, un enorme cuerpo cilíndrico dentro de un anillo de bobinas magnéticas blancas.](/images/photos/gargamelle-bubble-chamber.webp)

*La cámara de burbujas Gargamelle durante su armado en el CERN, 1970. En 1973 encontró las corrientes neutras débiles, una de las primeras confirmaciones de la teoría electrodébil, una teoría construida a partir de un principio de simetría. Foto: CERN, CC BY 4.0, vía Wikimedia Commons.*

## Adentro de los modelos, el conocimiento tiene forma

Para darle al lado de los datos lo que le corresponde, los grandes modelos encuentran mucha geometría por su cuenta, sin que nada de esto venga incorporado.

Muchos conceptos se representan como direcciones en el espacio interno de un modelo, la [hipótesis de la representación lineal](https://arxiv.org/abs/2311.03658) que formalizaron Park, Choe y Veitch. En un trabajo posterior, [Park y sus colegas](https://arxiv.org/abs/2406.01506) encontraron que la jerarquía se codifica como ortogonalidad. Lo que separa a un mamífero de un ave es ortogonal a lo que separa a un animal de una planta. Las categorías de conceptos forman politopos, sólidos geométricos simples. Algunas características ni siquiera son líneas. Los días de la semana y los meses del año están dispuestos en círculos ([Engels et al., 2025](https://arxiv.org/abs/2405.14860)). Los modelos de lenguaje contienen mapas lineales del espacio y del tiempo, donde las coordenadas de las ciudades y las fechas de los eventos se pueden leer en sus activaciones ([Gurnee y Tegmark, 2024](https://arxiv.org/abs/2310.02207)). Un transformer entrenado solo con secuencias de jugadas legales del juego de mesa Othello construye una representación interna de un tablero que nunca ve ([Li et al., 2023](https://arxiv.org/abs/2210.13382)).

Así que escalar sí encuentra estructura, y Norvig tiene parte de razón. Lo que quiero saber es si esa estructura se comporta como la que encuentra la ciencia.

## Teoría de categorías: de la forma a la composición

La teoría de categorías la crearon en 1945 Samuel Eilenberg y Saunders Mac Lane. Mac Lane había hecho su doctorado en Gotinga a principios de los años treinta, y la forma axiomática de hacer álgebra de Noether, donde las estructuras se estudian a través de los mapas entre ellas, lo influyó mucho. Klein preguntaba qué queda igual bajo una transformación. La teoría de categorías hace una pregunta más general, cómo se componen las cosas y qué mapas entre estructuras respetan esa composición.

Uno de sus resultados centrales, el lema de Yoneda, dice que un objeto queda determinado, salvo isomorfismo, por sus relaciones con todos los demás objetos. No hace falta mirar adentro. Si sabés de qué manera se relaciona con todo lo demás, sabés qué es. En 1957 el lingüista J. R. Firth dijo algo parecido sobre el lenguaje, "conocerás una palabra por la compañía que tiene". Esa idea distribucional es la base sobre la que funcionan los modelos de lenguaje. [Tai-Danae Bradley, John Terilla y Yiannis Vlassopoulos](https://arxiv.org/abs/2106.07890) hicieron precisa la conexión, modelando el lenguaje como una categoría donde el significado de una expresión es la estructura de todas las formas en que puede continuar.

En 2024 [Bruno Gavranović, Petar Veličković y sus colegas](https://arxiv.org/abs/2402.15332) propusieron el Categorical Deep Learning, que generaliza el geometric deep learning. La simetría pasa a ser un caso particular de estructura algebraica, descripta con mónadas, y el mismo lenguaje cubre redes recurrentes y recursivas que la simetría sola no explica. Es un intento de algo parecido a una tabla periódica de las arquitecturas.

Estoy usando la palabra estructura para tres cosas relacionadas. Las simetrías de los datos le dan forma a la arquitectura, las simetrías de los parámetros le dan forma al entrenamiento y la composición le da forma a cómo se combina el conocimiento. Vienen de la misma tradición matemática, pero son preguntas separadas, y la tercera es donde creo que está el problema abierto más interesante. La geometría describe la forma de lo que guarda un modelo. La teoría de categorías pregunta si esas piezas se componen.

## Piezas reutilizables que no se componen

Los modelos de lenguaje claramente aprenden piezas reutilizables. Para un subconjunto de relaciones, como "es la capital de" o "toca el instrumento", un modelo decodifica la respuesta con un mapa aproximadamente lineal que funciona para muchos sujetos distintos ([Hernandez et al., 2024](https://arxiv.org/abs/2308.09124)). Para muchas otras relaciones no. Las tareas que se muestran en un prompt se comprimen en vectores de función que se pueden trasladar a otros contextos, y algunos incluso se pueden sumar ([Todd et al., 2024](https://arxiv.org/abs/2310.15213)). Las induction heads, un pequeño circuito que copia patrones, aparecen en transformers de muchos tamaños y parecen estar detrás de buena parte del aprendizaje en contexto ([Olsson et al., 2022](https://arxiv.org/abs/2209.11895)).

Pero los modelos muchas veces no logran combinar esas piezas. Un modelo puede saber que la Torre Eiffel está en París y que París está en Francia y aun así tener problemas para usar ambos hechos, dentro de una sola pasada, y concluir que la Torre Eiffel está en Francia. Los estudios sobre razonamiento latente de varios pasos encuentran que los modelos hacen el primer paso de forma confiable y el segundo mucho menos ([Yang et al., 2024](https://arxiv.org/abs/2402.16837)), muchas veces porque el segundo paso empieza demasiado tarde en la red como para terminar ([Biran et al., 2024](https://arxiv.org/abs/2406.12775)). [Khandelwal y Pavlick](https://arxiv.org/abs/2510.01685) midieron cuántas veces un modelo resuelve bien cada uno de dos pasos y aun así falla la combinación. En un Llama 3 de 3.000 millones de parámetros pasó entre el 20 y el 100% de las veces según la tarea. Los modelos más grandes andaban mejor, pero la brecha dejó de achicarse entre 70.000 y 405.000 millones de parámetros. Los modelos entrenados con "A es B" no aprenden automáticamente que "B es A", lo que se conoció como la [maldición de la inversión](https://arxiv.org/abs/2309.12288) (*reversal curse*).

Puede haber una razón matemática. [Chang, Mucsányi y Oh](https://arxiv.org/abs/2601.21601) estudiaron si aprender un hecho se propaga a sus consecuencias lógicas. Bajo sus supuestos, la composición se reduce a la conjunción, cualquier conjunción bien definida sobre características lineales tiene que ser bilineal, y la bilinealidad es incompatible con la negación. El resultado vale en un régimen local específico, así que no demuestra que las representaciones lineales no puedan componerse. Sí sugiere que la estructura lineal por sí sola choca contra una pared.

La respuesta obvia es la cadena de razonamiento (*chain of thought*). Los modelos de razonamiento escriben el paso intermedio, "la Torre Eiffel está en París, París está en Francia", y ahí lo resuelven bien. Un modelo que compone escribiendo cada paso hace lo mismo que un estudiante en un papel, y funciona. Pero entonces la composición vive en el texto que el modelo produce y no en sus pesos, y cada paso cuesta tokens y puede salir mal. Memorizar que la Torre Eiffel está en Francia no es lo mismo que poder deducirlo de dos hechos que ya sabés. Voy a volver sobre esto, porque escribir los pasos resulta ser donde empieza la respuesta más interesante.

## Métodos que buscan reglas

Algunos métodos de IA están construidos alrededor de encontrar reglas en vez de ajustar superficies.

El primero es JEPA, la Joint Embedding Predictive Architecture que Yann LeCun propuso en 2022 en [*A Path Towards Autonomous Machine Intelligence*](https://openreview.net/forum?id=BZ5a1r-kVsf). Un modelo de lenguaje predice datos crudos, el próximo token, y un generador de imágenes predice píxeles. JEPA en cambio predice en un espacio de representación abstracto. Gran parte de la realidad es detalle impredecible, como la posición exacta de cada hoja de un árbol o la redacción exacta de una oración. Un modelo que tiene que predecir datos crudos gasta capacidad en ese ruido. Un modelo que predice representaciones puede ignorarlo y gastar su capacidad en lo que sí se puede predecir, que es lo que hace una física cuando ignora el color de una pelota y escribe su ecuación de movimiento. Meta construyó versiones para imágenes y video, [I-JEPA](https://arxiv.org/abs/2301.08243) y [V-JEPA](https://arxiv.org/abs/2404.08471), y una versión de [V-JEPA 2](https://arxiv.org/abs/2506.09985) condicionada en acciones, entrenada con menos de 62 horas de video de robots, se usó para planificar los movimientos de brazos robóticos en laboratorios que nunca había visto. JEPA sigue siendo una red neuronal grande y no te entrega una ecuación. Lo que cambia es el objetivo, que empuja al modelo hacia la parte predecible del mundo.

El segundo va más lejos. El aprendizaje automático científico (*scientific machine learning*), y en particular el ecosistema construido en Julia alrededor de [SciML](https://sciml.ai/) con bibliotecas como DifferentialEquations.jl, ModelingToolkit.jl y DataDrivenDiffEq.jl, pone a la red neuronal adentro de la ciencia en vez de reemplazar la ciencia por una red neuronal. En [*Universal Differential Equations for Scientific Machine Learning*](https://arxiv.org/abs/2001.04385), Christopher Rackauckas y sus colegas escriben como ecuación diferencial la parte de la física de un sistema que ya conocen y dejan que una red neuronal chica aprenda solo la parte que falta. Después usan regresión rala, el método [SINDy](https://doi.org/10.1073/pnas.1517384113) de Brunton, Proctor y Kutz, para convertir lo que aprendió la red otra vez en una ecuación simbólica.

Su ejemplo de presas y predadores muestra el ciclo completo. Le dan al modelo las partes de las ecuaciones de Lotka-Volterra que describen cómo se reproducen los conejos y cómo mueren los zorros, y dejan afuera los términos de cómo interactúan. Una red chica aprende esos términos faltantes a partir de un tramo corto de datos con ruido. La regresión rala convierte la red en dos términos con la forma correcta y coeficientes cercanos a los verdaderos. Después corren las ecuaciones recuperadas más allá de la última observación, y la predicción sigue al sistema real mucho más allá de la ventana de entrenamiento. La regresión rala sola, sin la red, no logró recuperar las ecuaciones con los mismos datos.

Otros siguieron el mismo camino. [Cranmer y sus colegas](https://arxiv.org/abs/2006.11287) entrenaron redes sobre grafos con sesgos inductivos fuertes y después extrajeron expresiones simbólicas, recuperando leyes de fuerza conocidas y encontrando una fórmula nueva que predice la concentración de materia oscura en una simulación cosmológica. [AI Feynman](https://doi.org/10.1126/sciadv.aay2631), de Silviu-Marian Udrescu y Max Tegmark, redescubrió las cien ecuaciones de las Lecciones de Física de Feynman con las que se lo probó, aunque a partir de datos limpios donde las variables relevantes ya estaban elegidas, que suele ser la parte más difícil de la ciencia real.

![Imagen compuesta del Cúmulo Bala: galaxias sobre el espacio negro, con gas caliente en rosa en el medio y la masa medida por lentes gravitacionales en azul a ambos lados.](/images/photos/bullet-cluster.webp)

*El Cúmulo Bala, dos cúmulos de galaxias que chocaron. El rosa es gas caliente visto en rayos X. El azul es donde las lentes gravitacionales dicen que está la masa, en su mayoría materia oscura que pasó de largo. Rayos X: NASA/CXC/M. Markevitch et al. Óptico: NASA/STScI, Magellan/U. Arizona/D. Clowe et al. Mapa de lentes: NASA/STScI, ESO WFI, Magellan/U. Arizona/D. Clowe et al. Dominio público.*

Dejás que una red neuronal ajuste primero la parte desordenada, y después intentás destilar lo que encontró en una ecuación que puedas verificar.

## Qué significa haber encontrado una regla

El ejemplo de presas y predadores da una forma de distinguir si un sistema encontró una regla o solo ajustó datos.

El modelo recuperado es chico, dos términos en vez de miles de pesos. Sigue funcionando más allá de los datos de los que salió, como la gravitación siguió funcionando para Neptuno. Respeta la estructura del problema, porque la física conocida venía incorporada y la parte aprendida tenía que encajar adentro. Se compone, porque podés meter esas ecuaciones en un modelo más grande de un ecosistema y siguen significando lo mismo. Y se aprendió de una serie corta y con ruido, porque la estructura hizo parte del trabajo.

Los grandes modelos de lenguaje son extraordinarios en amplitud, pero son débiles en la mayoría de esas propiedades, y las fallas más visibles de la IA actual, desde los disparates dichos con seguridad hasta el razonamiento que se rompe cuando reformulás una pregunta, están justo en esos huecos.

No digo que estas propiedades hagan verdadera a una regla. Kuhn lo objetaría, y con razón, porque la ley de Newton las tenía todas y aun así no podía explicar un pequeño corrimiento en la órbita de Mercurio. En 1977 enumeró lo que los científicos usan de verdad para elegir entre teorías: precisión, consistencia, alcance, simplicidad y fecundidad. La lista de arriba se parece mucho a la suya. Un modelo ajustado ya tiene precisión, así que la afirmación es más modesta de lo que parece. La ciencia siempre prefirió las teorías que tienen las otras cuatro, y un sistema que las busca está haciendo lo que hacen los científicos.

## El punto débil del lado de la estructura

El bando de la estructura tiene un problema de credibilidad. Durante décadas publicó definiciones mientras el bando de los datos sacaba sistemas que funcionaban, y eso sigue siendo cierto en parte. En 2025 y 2026 hubo una ola de papers que aplican teoría de categorías a modelos de lenguaje. Sridhar Mahadevan propuso [transformers de extensiones de Kan](https://arxiv.org/abs/2605.27259) que unifican la atención y la difusión en un mismo lenguaje categórico, y otro grupo agregó una [función de pérdida que penaliza a la atención cuando rompe la estructura categórica](https://doi.org/10.1007/978-3-032-18162-6_3) y reportó mejoras en benchmarks chicos de composicionalidad. Muchos de estos papers me parecen interesantes. La mayoría define cosas y pocos las prueban. Los experimentos que existen están a la escala de GPT-2 o de benchmarks chicos como SCAN, y no encontré replicaciones independientes.

Kuhn diría que así se comportan los paradigmas. Anomalías como la maldición de la inversión no tiran abajo a uno. Se las rodea, y la cadena de razonamiento es una muy buena forma de rodearlas. Un paradigma se reemplaza cuando un rival parece capaz de resolver los problemas que el viejo no resuelve, y el lado de la estructura todavía no convenció a mucha gente de eso.

También hay una objeción más dura. La física tiene leyes de baja dimensión. El lenguaje y la historia están llenos de hechos contingentes que no entran en una servilleta, como quién ganó una elección o qué significa una palabra en Buenos Aires. Quizás no haya una ley compacta del lenguaje para encontrar, y un modelo enorme ajustado a los datos sea la herramienta correcta.

Creo que eso es cierto en parte. Pero mucho de lo que queremos de la IA no son datos sueltos. Es ciencia, ingeniería, matemática y planificación, y esos dominios sí tienen leyes compactas. Incluso dentro del lenguaje, las partes que más nos importan, como la lógica, la aritmética y la relación entre causa y efecto, son las partes donde importa la composición. Un modelo puede memorizar qué significa cada palabra en Buenos Aires. No debería tener que memorizar que si la torre está en París y París está en Francia, la torre está en Francia.

## Ya está pasando

Chomsky tenía razón en que predecir no es explicar, aunque escribir gramáticas a mano fracasó. Norvig tenía razón en que aprender le gana a las reglas escritas a mano, pero un sistema que solo predice se rompe donde salimos de los datos de entrenamiento, y muchas veces es justo ahí donde más lo necesitamos.

The Bitter Lesson habla del conocimiento codificado a mano, como las heurísticas de ajedrez escritas por grandes maestros. Métodos como SciML no codifican respuestas a mano. Lo que incorporan es la búsqueda de estructura, a través de la simetría, la conservación, la composición y la abstracción. Ninguno de los dos lados tenía en 2009 una tercera opción, usar el aprendizaje para descubrir la estructura en vez de reemplazarla.

El mes pasado [escribí](https://www.421.news/es/noviembre-de-2026-el-mes-en-que-se-acelero-la-historia/) sobre la semana en que las máquinas produjeron demostraciones de problemas que los matemáticos venían persiguiendo hacía más de un siglo. Levent Alpöge, trabajando con Claude, publicó una demostración de la hipótesis de Riemann escrita en unos 17 millones de líneas de Lean. Al día siguiente el Lean FRO y la Mathlib Initiative confirmaron que la habían verificado con verificadores desarrollados de forma independiente, y que el teorema coincidía con el enunciado de la hipótesis que ya estaba en Mathlib. En septiembre Claude había formalizado de la misma manera el último teorema de Fermat.

Cuando empecé a escribir este ensayo trataba a la cadena de razonamiento como una objeción que tenía que responder. Ahora creo que es la mejor evidencia a favor del argumento. Fijate cómo se hicieron esas demostraciones. Un modelo de lenguaje, la máquina más ptolemaica que se haya construido, generó millones de pasos candidatos mediante el tipo de ajuste flexible de patrones que vengo describiendo. Cada paso quedó escrito, y cada paso lo verificó el núcleo (*kernel*) de Lean, un programa chico que conoce un puñado de reglas de la lógica y nada más. El modelo no tuvo que componer hechos adentro de sus pesos, porque la composición pasó en la demostración, donde se podía verificar.

El núcleo tiene la mayoría de las propiedades de la lista de presas y predadores. Es chico. No le importa con qué datos se entrenó el modelo. Aplica las mismas reglas a cada paso, y un teorema demostrado una vez se puede usar dentro de cualquier demostración posterior. Mathlib es la composición convertida en infraestructura, una biblioteca donde cualquier resultado se puede enchufar en cualquier otro.

Así que la tercera opción ya está dando resultados, y se parece a Ptolomeo y Newton trabajando juntos. El modelo propone a una escala que ninguna persona puede igualar, y un sistema chico de reglas decide qué sobrevive. El mes pasado lo dije como que generar se volvió barato y verificar no. Es la misma división del trabajo vista desde el otro lado.

Taleb diría que es una estrategia de barra (*barbell*). De un lado hay un generador enorme y barato que se equivoca seguido. Del otro, un verificador chiquito que solo sabe decir que no, siguiendo reglas tan simples que entran en unas pocas páginas. No hace falta confiar en el generador, solo en el verificador, y el verificador es lo bastante chico como para auditarlo.

Taleb también diría que la tecnología sale de los que meten mano y prueban, y que la teoría llega después a llevarse el crédito. Creo que tiene bastante razón, y las demostraciones en Lean son justamente eso, prueba y error a una escala enorme, dentro de reglas que deciden qué cuenta.

También cambia dónde todavía hacen falta personas. En [A Proof Is Only as Good as Its Spec](@/articles/2026-06-06-formal-verification-moves-trust/index.es.md) argumenté que la verificación formal no elimina el riesgo. Lo mueve a la especificación. Acá pasa lo mismo. Lean puede confirmar que 17 millones de líneas demuestran un enunciado. No te puede decir si el enunciado es el que querías. Por eso importó que coincidiera con la formulación de la hipótesis de Riemann que estaba en Mathlib, y por eso las demostraciones de VP ≠ VNP hechas por máquinas todavía esperan que alguien confirme que demuestran la conjetura de Valiant y no algo parecido. Elegir el enunciado correcto es la parte de Newton del trabajo, y por ahora la siguen haciendo personas.

Hay algo más que estas demostraciones no nos dan, y es lo que le importaba a Wigner. Una demostración repartida en 17 millones de líneas establece que algo es cierto sin ayudar a nadie a entender por qué. Las computadoras verificaron la demostración de Riemann antes de que los matemáticos tuvieran tiempo de leerla. Obtuvimos una ley sin la comprensión que vino con la de Newton. Extraer las ideas de esas demostraciones es ahora un problema de investigación en sí mismo, y es justo el tipo de problema para el que sirven los métodos de este ensayo.

![Grabado de Kepler con la trayectoria de Marte vista desde la Tierra, una maraña de curvas con rulos dentro de un círculo marcado con los signos del zodíaco, con las inscripciones Initium 1580 y Finis 1596.](/images/photos/kepler-mars-astronomia-nova.webp)

*La trayectoria de Marte vista desde la Tierra, de 1580 a 1596, en* Astronomia Nova *de Kepler (1609). Estos son los rulos que los círculos de Ptolomeo tenían que reproducir. Vista desde el Sol, la misma trayectoria es una sola elipse. Dominio público, vía Wikimedia Commons.*

## Experimentos que podrían demostrar que estoy equivocado

Si la teoría de categorías y la geometría van a importar para la IA, tienen que hacer predicciones que puedan resultar falsas. Estos son dos experimentos que me gustaría ver. Hasta donde sé, ninguno de los dos se hizo de esta forma en grandes modelos de lenguaje.

El primero prueba la composición. Hernandez y sus colegas ajustan un mapa desde la representación de un sujeto en el medio de la red hasta la representación de la respuesta cerca del final. Esos mapas no se pueden multiplicar sin más, porque la salida de uno vive en otra capa y otra posición que la entrada del siguiente. La prueba tiene que pasar por el modelo. Tomás la respuesta a la primera relación, la volvés a insertar como sujeto en la capa correcta, aplicás la segunda relación y comparás el resultado con el mapa ajustado directamente para la relación compuesta. Lo controlás con relaciones mezcladas al azar y cadenas que no se usaron para ajustar, y verificás que la relación identidad se comporte como una identidad. En términos categóricos, esto pregunta si la forma en que el modelo maneja las relaciones es funtorial. Si lo es, hay estructura categórica real adentro de estos modelos. Si no, obtenemos un mapa preciso de dónde se rompe el razonamiento, y la propia medición nos dice si el problema es el modelo o la sonda.

El segundo agrega geometría. Antes de probar la composición, hay que averiguar qué forma tiene cada relación. Algunas son plausiblemente lineales, otras circulares y otras jerárquicas. Las jerarquías entran naturalmente en el espacio hiperbólico, que crece exponencialmente como un árbol ([Nickel y Kiela, 2017](https://arxiv.org/abs/1705.08039)), y entran mal en el espacio plano. Mi predicción es que las relaciones jerárquicas forzadas a representaciones lineales planas van a romper la composición en lugares específicos que se pueden nombrar de antemano.

## Qué me haría cambiar de opinión

Tres cosas me harían cambiar de opinión. Si los métodos que parten de la estructura siguen sin ganarles a modelos estándar bien ajustados a escala en los próximos años, me equivoco sobre cuánto importan. Si un modelo más grande, sin cambios en la arquitectura ni en el entrenamiento, encadena de forma confiable dos hechos que aprendió por separado sin escribir el paso intermedio, me equivoco sobre cuánta estructura hace falta incorporar. Y si la convergencia entre modelos resulta venir de datos de entrenamiento compartidos y no de una estructura compartida del mundo, me equivoco sobre Wigner.

Newton no le ganó a Ptolomeo agregando más círculos. Cambió el espacio de hipótesis para que se pudiera encontrar una ley simple. En 2009 la apuesta correcta eran más datos, y rindió durante diecisiete años. Nos dio una versión extraordinaria de la máquina de Ptolomeo. El mes pasado vimos qué pasa cuando esa máquina trabaja bajo reglas que tiene que obedecer. Lo que todavía falta es lo de Wigner, entender por qué funcionan las leyes que encuentra.
