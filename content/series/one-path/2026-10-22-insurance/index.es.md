+++
title = "¿Por qué pagar más de lo que esperás cobrar del seguro?"
slug = "insurance"
date = "2026-10-22"
weight = 4
description = "Un armador paga 55.000 dólares para cubrir una pérdida esperada de 50.000. La aseguradora gana 5.000 en promedio. ¿Qué gana el armador?"
[taxonomies]
keywords = ["ergodicity", "ergodicity economics", "volatility"]
[extra]
source_hash = "f8778af60a8f0881"
machine_translated = true
meta_description = "Por qué puede convenirte pagar más de lo que esperás cobrar del seguro. Un ejemplo con un barco, una simulación y una demostración en Lean."
author = "Federico Carrone"
pinned = false
math = true
header_image = "/images/photos/rogue-wave-tanker-1993.webp"
header_image_caption = "Una ola de más de 18 metros rompe sobre la cubierta de un petrolero que navegaba hacia el sur desde Valdez, Alaska, en febrero de 1993. Foto: capitán Roger Wilson, NOAA Photo Library, dominio público."
header_image_note = "Una sola ola puede arruinar al dueño de un barco. Para la compañía que asegura a toda una flota, esa misma pérdida puede ser uno de tantos siniestros del año."
header_image_alt = "Una ola cubre de espuma la cubierta y las tuberías de un petrolero."
+++

Sos dueño de un barco. Te ofrecen asegurar la carga por 55.000 dólares. Hacés las cuentas y, en promedio, la aseguradora te va a pagar 50.000.

Se entiende por qué la aseguradora quiere firmar el contrato. En promedio, gana 5.000 dólares por viaje.

**¿Por qué lo firmarías vos?**

<!-- more -->

## Un barco y una moneda

Tenés un capital de 200.000 dólares y estás por despachar una carga que vale 100.000. Para simplificar, dejemos de lado lo que cobrás por el flete y supongamos que la suerte de la carga se decide tirando una moneda. Si sale cara, llega a destino. Si sale ceca, la perdés entera.

Una compañía con un capital de un millón de dólares te ofrece asegurar la carga por 55.000. Si la perdés, te paga los 100.000.

¿Cuánta plata te queda al final del viaje?

| Resultado | Sin seguro | Con seguro |
| --- | ---: | ---: |
| La carga llega | 200.000 | 145.000 |
| La carga se pierde | 100.000 | 145.000 |
| **Promedio** | **150.000** | **145.000** |

En promedio, resignás 5.000 dólares. Son los mismos 5.000 que gana la aseguradora. Si la única pregunta es cuánto dinero espera ganar cada uno con el contrato, la cuenta da **suma cero**.

La explicación habitual es que sos adverso al riesgo. Preferís saber de antemano con cuánta plata vas a terminar y estás dispuesto a pagar por esa tranquilidad.

Puede ser. Pero aun si dormís igual de bien con la carga asegurada que sin asegurar, hay otro motivo para firmar. Mañana el barco vuelve a salir.

## El segundo viaje

Acá importa un detalle. ¿Qué hacés si perdés la mitad de tu capital en el primer viaje?

Supongamos que ajustás el tamaño de cada envío al capital que te queda. Siempre embarcás la mitad de lo que tenés. Si decidís asegurarte, la prima también se ajusta en la misma proporción.

Veamos qué pasa si en dos viajes perdés una carga y la otra llega a destino.

**Sin seguro**, arrancás con 200.000 dólares y terminás con 100.000. Da lo mismo en cuál de los dos viajes perdiste la carga.

**Con seguro**, después del primer viaje te quedan 145.000 dólares. En el segundo, la prima baja a 39.875. Terminás con **105.125 dólares**.

Ahí está lo curioso. En cada viaje contrataste un seguro que, en promedio, te costaba más de lo que ibas a cobrar. Y al cabo de dos viajes, con una carga perdida y una a salvo, te quedaron 5.125 dólares más por haberte asegurado.

Claro que si las dos cargas llegaban a destino, te convenía viajar sin seguro. ¿Qué pasa si hacés cientos de viajes?

## La cuenta que importa cuando repetís el viaje

A la larga, si la moneda es justa y las tiradas son independientes, la proporción de cargas perdidas se acerca a la mitad. Sin seguro, en los viajes buenos conservás todo tu capital. En los malos, te quedás con la mitad.

Para calcular cuánto conservás por viaje a lo largo del tiempo, hay que multiplicar esos factores. Para dos viajes, uno bueno y uno malo, buscamos el número que, multiplicado por sí mismo, da un medio. Es la **media geométrica**.

$$
\sqrt{1 \times 0{,}5} \approx 0{,}7071
$$

Sin seguro, el resultado a largo plazo equivale a conservar el **70,71 %** de tu capital por viaje. Con seguro, conservás el **72,5 %** en cada viaje.

En este ejemplo te vas empobreciendo en los dos casos porque dejamos afuera los ingresos por el flete. Lo que cambia es la velocidad a la que perdés plata. Cuando decimos que el seguro mejora tu tasa de crecimiento, acá significa que la vuelve menos negativa.

En el [primer artículo de la serie](/es/series/one-path/ergodicity-explained/) vimos por qué el promedio de lo que les pasa a muchos armadores en un viaje puede diferir de lo que le pasa a un mismo armador a lo largo de muchos viajes. En el [segundo](/es/series/one-path/volatility-drag/) vimos cuánto cuesta esa diferencia cuando los resultados se van acumulando.

## Del otro lado del contrato

La aseguradora empieza con un millón de dólares. Si la carga llega, cobra la prima y termina con 1.055.000. Si se pierde, cobra la prima, te indemniza y termina con 955.000.

Calculemos la media geométrica de esos dos resultados.

$$
\sqrt{1.055.000 \times 955.000} \approx 1.003.755
$$

Si rechaza el contrato, conserva su millón. Si lo acepta, la media geométrica de su capital al final del viaje supera el millón. **A los dos les conviene firmar.**

La clave está en lo que representan los mismos 100.000 dólares para cada uno. Vos te jugás la mitad de tu capital. La aseguradora se juega una décima parte del suyo.

Pensá en lo que cuesta recuperarse. Si perdés la mitad de lo que tenés, para volver al punto de partida necesitás ganar un 100 %. Si perdés un 10 %, te alcanza con ganar un poco más del 11 %.

Por eso hay margen para negociar. A vos te conviene pagar para sacarte de encima una pérdida que te costaría mucho remontar. La aseguradora puede cobrarte lo suficiente para que le convenga asumir ese riesgo y, aun así, pedirte menos de lo que vos estarías dispuesto a pagar.

## ¿Cuánto vale el seguro?

Sin seguro, la media geométrica de tu capital al final del primer viaje es de unos 141.421 dólares. Para que te convenga firmar, la prima tiene que dejarte más que eso. Tu límite está en **58.579 dólares**, aproximadamente.

La aseguradora hace la cuenta al revés. Busca la prima mínima que le permita superar el millón de dólares en la media geométrica. Su límite está en **51.249 dólares**, aproximadamente.

Entre esos dos valores hay más de 7.000 dólares de margen. La prima de 55.000 dólares que te ofrecieron al principio cae dentro de ese intervalo.

Probá cambiar el capital de la aseguradora en la simulación. La curva azul muestra cuánto cambia tu tasa de crecimiento al contratar el seguro. La roja muestra cuánto cambia la de la aseguradora al venderlo.

{{ fixed_point_sim(name="insurance", caption="La franja verde marca las primas que les convienen a los dos. Cuanto más capital tiene la aseguradora, más se acerca su prima mínima a los 50.000 dólares de pérdida esperada.") }}

Ahora bajá el capital de la aseguradora a 200.000 dólares, lo mismo que tenés vos. Todavía hay un margen para acordar un precio. ¿Por qué? Porque antes de firmar el contrato vos ya corrías el riesgo de perder la carga. La aseguradora podía quedarse al margen. Aunque los dos tengan el mismo capital, parten de situaciones distintas.

## La demostración en Lean

En [lean-ergodicity](https://github.com/unbalancedparentheses/lean-ergodicity) el ejemplo está formalizado en unidades de 100.000 dólares. El armador tiene 2, puede perder 1 y la aseguradora tiene 10.

El siguiente teorema demuestra que cualquier prima entre 51.300 y 58.500 dólares mejora la tasa de crecimiento de ambos. Son dos números redondos que quedan apenas por dentro de los límites que acabamos de calcular.

```lean
theorem insurance_win_win {F : ℝ} (hlo : 513 / 1000 ≤ F) (hhi : F ≤ 585 / 1000) :
    ownerUninsured < ownerInsured F ∧ insurerUninsured < insurerInsured F
```

En el mismo archivo se demuestran las condiciones exactas bajo las cuales a cada parte le conviene firmar y se verifica que, para cualquier prima, lo que una gana en valor esperado la otra lo pierde.

## Qué dejamos afuera

En este ejemplo, el armador y la aseguradora evalúan una póliza para un viaje. Para ver qué pasa con el capital del armador a lo largo del tiempo, supusimos que siempre consigue la misma tarifa por cada dólar de carga. Si cada vez embarcara una suma fija, o si la aseguradora cambiara la tarifa después de un siniestro, habría que rehacer las cuentas.

Una aseguradora real cubre muchos barcos. Con las primas que cobra por toda la flota puede cubrir las pérdidas de unos pocos barcos. Cuando los riesgos son independientes, cuantos más barcos asegura, más previsible se vuelve la proporción de siniestros. Es la misma lógica que estudian Ole Peters y Alexander Adamou al analizar qué pasa cuando varias personas ponen en común sus recursos y se reparten las pérdidas.

Pero una tormenta puede alcanzar a varios barcos a la vez. Y un armador que tiene toda la carga asegurada quizá tome precauciones distintas de las que tomaría si tuviera que hacerse cargo de la pérdida. Ninguna de esas dos cosas aparece en nuestra moneda.

También se puede llegar al mismo resultado con la teoría clásica de la utilidad esperada si se elige el logaritmo como función de utilidad. ¿Por qué, entonces, dar toda esta vuelta?

Porque para hacer la cuenta del segundo viaje no tuvimos que preguntarte cuánto te preocupa perder la carga. Nos alcanzó con saber **cuánta plata te queda para el próximo viaje**.

## Para seguir leyendo

- [La ergodicidad, explicada](/es/series/one-path/ergodicity-explained/) explica por qué el promedio de muchos resultados posibles puede decirte poco sobre tu propia trayectoria.
- [El arrastre de la volatilidad](/es/series/one-path/volatility-drag/) muestra cómo afectan las fluctuaciones al crecimiento compuesto.
- [El criterio de Kelly](/es/series/one-path/kelly-criterion/) aborda una pregunta parecida. Si las probabilidades están a tu favor, ¿cuánto te conviene apostar?
- Ole Peters y Alexander Adamou (2015). [Insurance makes wealth grow faster](https://arxiv.org/abs/1507.04655). Es el trabajo en el que se basa este artículo.
- Ole Peters y Alexander Adamou (2015). [An evolutionary advantage of cooperation](https://arxiv.org/abs/1506.03414).
