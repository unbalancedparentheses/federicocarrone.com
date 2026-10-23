+++
title = "Leptocúrtico"
sort_by = "date"
template = "series-overview.html"
page_template = "series-episode.html"
generate_feeds = true
weight = 3
insert_anchor_links = "left"
description = "Los retornos financieros tienen colas pesadas. Crashes que los modelos gaussianos llaman imposibles pasan con regularidad. Esta serie reúne veinte siglos de datos financieros, arma un conjunto de herramientas de detección de crashes con 17 métodos, pone a prueba la cobertura de colas con datos reales de opciones y después explica la lógica geométrica que une todo el panorama."
[extra]
subtitle = "Colas pesadas, convexidad y riesgo financiero"
meta_description = "Colas pesadas en los retornos financieros: veinte siglos de datos, un toolkit para detectar crashes, un backtest de cobertura de colas y su geometría."
source_hash = "a6fe5b4e47700ad8"
complete = false
header_image = "/images/photos/galton-board-matemateca.webp"
header_image_caption = "Dos tableros de Galton, antes y después de una corrida, en la colección Matemateca del Instituto de Matemática y Estadística de la Universidad de San Pablo, 2017. Muestra de Estes Objethos Atelier. Foto: Rodrigo Tetsuo Argenton, CC BY-SA 4.0, vía Wikimedia Commons."
header_image_note = "Cada bolita rebota a la izquierda o a la derecha en cada clavo, cada rebote independiente del anterior, y la suma de esas pequeñas tiradas de moneda se apila en una campana. Esa independencia es el supuesto que las finanzas tomaron prestado y el que los mercados rompen: cuando los shocks se agrupan y se alimentan unos de otros, las colas se vuelven mucho más pesadas de lo que el tablero permite."
header_image_alt = "Dos tableros de Galton con marco de madera sobre un fondo negro: en el de la izquierda las bolitas de metal descansan en el depósito, en el de la derecha cayeron a través de filas de clavos en columnas angostas que suben hasta un pico en forma de campana en el medio"
header_image_uncropped = true
machine_translated = true
+++

El Lunes Negro no debería haber pasado. Bajo el modelo gaussiano sobre el que se construyeron las finanzas, un día de veintipico sigmas está más cerca de nunca que de una vez por universo. Pasó igual. También pasaron 2008, el flash crash de 2010, marzo de 2020 y un largo catálogo de otros que la curva de los libros de texto insiste en que no existen.

El libro de texto está equivocado. Los retornos son leptocúrticos (de colas pesadas), y los eventos raros que la distribución normal quiere redondear a cero son donde en realidad se hace o se destruye la mayor parte de la riqueza de largo plazo. La serie primero arma el caso empírico y cierra con la geometría que lo une todo.

1. **Veinte siglos de datos.** Forex, oro, plata, deuda y PBI de 240 países, reunidos hasta el año 1 d. C. Las colas pesadas son universales. Las monedas con tipo de cambio fijo son el peor lugar para estar. Toda moneda termina perdiendo contra el oro.
2. **Detectar crashes.** Un conjunto de herramientas en Rust y Python que corre quince métodos (LPPLS, DFA, Hill, GSADF, momentum y otros) contra 96 drawdowns históricos, evaluados con precisión y recall honestos. Los métodos que sobreviven se trasladan a datos de ingresos y ganancias, que es donde esto se vuelve práctico.
3. **El debate sobre la cobertura de colas.** Spitznagel y AQR discuten sin escucharse. Con diecisiete años de datos reales de opciones sobre SPY, los puts muy fuera del dinero le ganan al índice. Un overlay financiado externamente gana por el margen más amplio. Las señales macro no sirven para elegir el momento.
4. **La desigualdad de Jensen.** Los logaritmos, Kelly, la ergodicidad y el riesgo de cola son todos la misma pieza de geometría. La riqueza se capitaliza de forma multiplicativa. El logaritmo es cóncavo. La variabilidad tiene un costo que se puede escribir.

Mandelbrot, Taleb, Spitznagel y Bouchaud le dan vueltas a la misma observación desde lados distintos. El objetivo de la serie es ponerle comprobantes: las colas pesadas no son una nota al pie de las finanzas, son la mayor parte de lo que las finanzas realmente son.
