---
title: "Jerarquía de memoria"
subtitle: "Notas de estudio: lo que se dijo en las clases de teórico, la Nota 19, los libros del programa y todo lo que preguntaron los exámenes sobre caché"
numero: "Notas"
ficha: "Material de estudio personalizado (no oficial) · Nota de Teórico 19 (v4.5, 2026) · Clases de teórico OpenFING 2022 (clase 20) y 2014 (clase 24) · Stallings 8.ª ed. cap. 4 · Mano 3.ª ed. cap. 12 · Bryant y O'Hallaron 3.ª ed. cap. 6 · Práctico y Taller 11 (2026) · Exámenes 2012–2026 · Revisión: 13/12/2026 · Examen: 15/12/2026"
lang: es
---

# Cómo usar estas notas

El tema entra en el examen como **una pregunta** (de las cuatro). De los 42 exámenes reunidos en el *Banco de preguntas teóricas* (2011–2026), **28** tuvieron una pregunta de caché o de jerarquía, incluidos los cinco últimos, y el segundo parcial de 2026 también (la 3). Son preguntas cortas de dos tipos:

| Tipo | Qué te piden | Dónde está |
|---|---|---|
| Teoría | definir hit, miss, tasas y tiempos; localidad; describir una función de correspondencia; algoritmos de sustitución; write-through y write-back; coherencia | capítulos 2 a 6 y 8 a 10 |
| Cuentas | partir la dirección en TAG, línea o conjunto y byte; ir al revés (de los campos a la caché); decir si una serie de accesos da hit o miss; hit rate de un recorrido de un arreglo | capítulo 7 |

Cada capítulo junta, en este orden: lo que dice la **Nota 19** (la columna vertebral, todo su contenido está acá), lo que agregó el **docente en clase** (recuadros verdes), lo que agregan los **libros** (recuadros "Aporte bibliográfico") y los **ojo** con errores típicos. Las cuentas de los ejemplos se verificaron con un simulador de caché (ver Fuentes).

::: clave
**El tema en cuatro frases.** (1) La memoria rápida es cara, así que se arma una pirámide: poca memoria rápida arriba, mucha memoria lenta abajo. (2) Funciona porque los programas tienen **localidad**: usan otra vez lo que usaron hace poco (temporal) y lo que está cerca de lo que usaron (espacial). (3) La **caché** guarda copias de **bloques** de memoria principal; si el dato está es un **hit**, si no es un **miss** y se trae el bloque entero. (4) Hay que decidir **dónde** va cada bloque (correspondencia), **a quién se saca** (sustitución), **cuándo se actualiza la memoria** (escritura) y cómo se evita leer copias viejas (**coherencia**).
:::

## Siglas de estas notas

| Sigla | En inglés | En español |
|---|---|---|
| SRAM | Static Random Access Memory | RAM estática (flip-flops) |
| DRAM | Dynamic Random Access Memory | RAM dinámica (capacitor) |
| CPU | Central Processing Unit | procesador |
| L1, L2, L3 | Level 1, 2, 3 cache | caché de nivel 1, 2, 3 |
| TPAM / AMAT | Average Memory Access Time | tiempo promedio de acceso a memoria |
| LRU | Least Recently Used | menos recientemente usado |
| LFU | Least Frequently Used | menos frecuentemente usado |
| FIFO | First In, First Out | el primero que entró es el primero que sale |
| DMA | Direct Memory Access | acceso directo a memoria |
| SO | — | sistema operativo |
| V, D | valid bit, dirty bit | bit de válido, bit de modificado ("sucio") |

## Lo que sí o sí tenés que poder contestar

Estas son **todas** las preguntas de caché y jerarquía de los exámenes 2012–2026 y de los segundos parciales recientes, agrupadas por lo que piden. La tercera columna dice en qué sección está lo necesario para contestarlas.

| # | Lo que preguntaron | De dónde | Dónde está |
|---:|---|---|---|
| 1 | Principio de localidad (temporal y espacial) y cómo lo aprovecha la jerarquía | Ex. 02/2012 P3a, 02/2013 P2, 07/2014 P4, 12/2015 P1, 12/2023 P3a | §[Localidad](#localidad) |
| 2 | Qué es una caché y cómo usa la localidad espacial (bloques) | Ex. 02/2013 P2 | §[La caché](#la-cache) |
| 3 | Definir hit, miss, hit rate, miss rate, hit time, miss penalty | Ex. 12/2012 P4, 02/2020 P4 | §[Términos](#terminos) |
| 4 | Tiempo promedio de acceso, con uno y con **dos niveles** de caché | Ex. 02/2020 P4; Taller 11 Ej. 2d | §[Tiempo promedio](#tpam) y §[Varios niveles](#niveles) |
| 5 | ¿Un **hit** puede provocar un reemplazo? ¿Y un miss? | Ex. 02/2024 P3a | §[Hit, miss y reemplazo](#hit-miss-reemplazo) |
| 6 | Describir directa, totalmente asociativa y asociativa por conjuntos; cómo se determina un hit en cada una | Ex. 07/2012 P4, 07/2014 P4, 07/2020 P4, 02/2026 P4a; Taller 11 Ej. 1; Práctico 11 (a), (b) | §[Correspondencia](#correspondencia) |
| 7 | Qué valor de N convierte la de N vías en directa y en totalmente asociativa | Ex. 12/2015 P1 | §[N vías](#nvias) |
| 8 | Partir la dirección en campos (bits de cada uno) | Ex. 07/2016 P4, 12/2017 P3, 07/2019 P4, 07/2025 P4, 02/2026 P4b, 07/2026 P3; Parcial 2026 P3b | §[Método 1](#metodo-campos) |
| 9 | Ir al revés: de los campos al tamaño y la organización de la caché | Ex. 12/2022 P3; Parcial 2022 P1; Parcial 2026 P3a | §[Método 2](#metodo-reves) |
| 10 | Dar una dirección que dé hit y otra que reemplace un bloque | Ex. 12/2016 P3; Taller 11 Ej. 2b | §[Método 3](#metodo-traza) |
| 11 | Hit o miss de una lista de accesos y hit rate | Ex. 02/2018 P4, 02/2022 P1 | §[Método 3](#metodo-traza) |
| 12 | Hit rate al recorrer un arreglo o una matriz (por filas o columnas) y qué caché conviene | Ex. 07/2017 P4, 12/2023 P3b, 12/2024 P4b; Parcial 2021 P2; Práctico 11 Ej. 5 | §[Método 4](#metodo-arreglos) |
| 13 | Algoritmos de sustitución, cuándo se usan y para qué correspondencias | Ex. 07/2015 P3, 12/2019 P3, 02/2024 P3b; Práctico 11 (a), (b) | §[Sustitución](#sustitucion) |
| 14 | Write-through y write-back; compararlas en uso del bus y consistencia | Ex. 12/2025 P1; Práctico 11 (c) | §[Escritura](#escritura) |
| 15 | Proceso completo de una lectura en una caché de 2 vías con write-back | Parcial 2024 P3 | §[Lectura completa](#lectura-completa) |
| 16 | Problema de coherencia: qué es, tres situaciones, DMA con write-back, multiprocesador | Ex. 02/2019 P1, 07/2022 P3, 12/2013 P2; Práctico 11 (d) | §[Coherencia](#coherencia) |
| 17 | Cómo el espacio virtual puede ser mayor que el físico | Ex. 02/2012 P3b | §[Memoria virtual](#memoria-virtual) |

: En "De dónde", "Ex." es examen y "P" es pregunta. Las respuestas de los exámenes están en el *Banco de preguntas teóricas*; acá está la teoría y el método, con ejemplos de otros números. Al final hay una lista para practicar con los resultados verificados.

# Por qué una jerarquía {#por-que}

## El compromiso de siempre: rápida o barata

Las memorias rápidas son más caras que las lentas. Un diseño equilibrado combina "en su justa medida" memorias de los dos tipos, buscando la mejor relación entre el costo del sistema y su rendimiento [N19 p. 2]. La solución es la **jerarquía de memoria**: ordenar las memorias por velocidad y capacidad. Arriba va la más rápida (y por eso la más chica, para que el costo no se dispare); abajo, la más lenta, más barata y más abundante.

![La jerarquía de memoria con los órdenes de magnitud de la Nota 19 [N19 p. 2]. A la derecha de cada nivel, quién mueve la información entre ese nivel y el de abajo.](figuras/piramide.svg)

| Nivel | Tiempo de acceso | Tamaño | Tecnología |
|---|---|---|---|
| Registros | ≈ 1 ns | cientos de bytes | flip-flops, dentro de la CPU |
| Caché L1 | ≈ 1 ns | KB | SRAM, en el chip de la CPU |
| Caché L2 | ≈ 10 ns | MB | SRAM |
| Memoria principal | ≈ 100 ns | GB | DRAM |
| Memoria secundaria (disco) | ≈ 10 ms | cientos de GB | magnética o flash |
| Memoria terciaria (cinta) | ≈ 10 s | TB | cinta |

: Niveles de la jerarquía [N19 p. 2]. Cuanto más abajo, más barato el byte: la Nota compara una DRAM de 8 GB por unos US\$ 20 (2,5 US\$/GB) con un disco de 1 TB por US\$ 100 (0,1 US\$/GB). El disco gana 25 a 1 en precio por capacidad, pero es unas 100 000 veces más lento.

::: docente
**¿Por qué la DRAM es más barata y más lenta que la SRAM?** En clase el docente lo preguntó así y corrigió la respuesta "porque tiene refresh": la SRAM guarda cada bit en un flip-flop, que en el mejor diseño electrónico usa **6 transistores**; la DRAM guarda el bit como carga en un capacitor, con **1 transistor**. Con la misma tecnología de fabricación, la DRAM almacena 6 veces más por superficie: por eso el byte es más barato. Es más lenta porque se accede en dos partes (RAS y CAS, fila y columna de la matriz) y porque el transistor tiene que tener mucha capacidad parásita para guardar carga, lo que lo hace más lento. El refresh es un problema del diseñador, no la razón del precio. [C22 00:05:05–00:10:08]
:::

## SRAM, DRAM y la brecha procesador–memoria

- La SRAM es miles de veces más cara que la DRAM por unidad de volumen. Por eso se usa solo en la caché (típicamente dentro de la CPU) y en sistemas especiales; hacer la memoria principal con SRAM es económicamente inviable [N19 p. 3].
- En los años 90 la lógica del procesador y la memoria trabajaban a frecuencias parecidas. Después la lógica empezó a acelerarse mucho más rápido que la memoria principal. En la última década la memoria "no siguió perdiendo terreno" solo porque el procesador dejó de acelerar, por barreras físicas [N19 p. 3].
- Esa brecha llevó a ampliar las cachés: de una sola a dos (L1, L2) y a tres niveles (L1, L2, L3), para mejorar el rendimiento sin subir mucho el costo [N19 p. 3].

::: docente
**La caché tapa un hueco de la pirámide.** El docente dibujó la pirámide dejando "un huequito" entre los registros y la memoria principal: ese salto de órdenes de magnitud es el que cubre la caché. También remarcó que la memoria principal se pierde al apagar, y por eso existen las memorias secundarias (discos, hoy muchas veces flash), que son mucho más lentas pero permanentes. [C22 00:10:09–00:20:06]
:::

::: ojo
**Cifras que no coinciden.** En la clase de 2022 el docente dijo que los registros andan "en el orden de los 10 nanosegundos" y que la L3 está "fuera, en la motherboard". La Nota 2026 da ≈1 ns para registros y L1, y describe la L3 como compartida entre los núcleos, dentro del chip [N19 pp. 2 y 10]; Stallings también dice que la mayoría de los procesadores recientes tienen la L3 en el chip [Stallings §4.3, p. 140]. Se adopta lo de la Nota: las cifras de la clase son órdenes de magnitud dichos al pasar.
:::

## Quién mueve la información entre niveles

La jerarquía aprovecha la localidad (capítulo siguiente), pero no la aplica siempre el mismo actor [N19 p. 4]:

| Entre | Lo hace | Cómo |
|---|---|---|
| registros ↔ memoria | el **compilador** o el programador de bajo nivel | decide qué variables quedan en registros |
| caché ↔ memoria | el **hardware** (el controlador de caché) | automático, invisible para el programa |
| memoria ↔ disco | el **sistema operativo** (memoria virtual) o el programador (archivos) | páginas que suben y bajan del disco |

::: docente
**La caché es transparente.** "Nosotros como programadores, aún de bajo nivel, no tenemos ni idea de que eso existe. No tengo que hacer nada." Solo quien escribe el sistema operativo tiene que programar el controlador de caché. La caché es un subsistema formado por un **controlador** y un banco de memoria rápida. [C22 00:45:20–00:50:26]
:::

# Principio de localidad {#localidad}

## Las dos variantes

La jerarquía se basa en una propiedad que tienen la mayoría de los programas: **los programas acceden a una porción relativamente reducida del espacio de direcciones en un determinado lapso de tiempo** [N19 p. 4].

| Variante | Qué dice | Cómo la aprovecha la jerarquía |
|---|---|---|
| **Localidad temporal** | si un ítem es referenciado, es común que **vuelva a ser referenciado** poco después | se mantienen los datos **recientemente accedidos** en los niveles altos, cerca de la CPU |
| **Localidad espacial** | si un ítem es referenciado, es común que los ítems con **direcciones cercanas** se accedan poco después | se mueven **bloques de memoria contiguos** hacia los niveles altos, no palabras sueltas |

: Las dos variantes del principio de localidad y cómo se aprovechan [N19 p. 4]. Esta tabla contesta entera la pregunta "describa el principio de localidad y de qué forma se aprovecha".

**Ejemplo de la Nota** [N19 p. 4]. En un `for` que recorre un arreglo:

- las **instrucciones** del cuerpo del bucle se ejecutan una y otra vez (localidad **temporal** del código) y van una detrás de otra en memoria (localidad **espacial** del código);
- el **elemento siguiente** del arreglo se usa enseguida (localidad **espacial** de los datos).

::: docente
**Por qué los programas cumplen la localidad.** Porque los escribimos en lenguajes **estructurados** (C, Pascal, Python): las estructuras típicas son bucles (`for`, `while`), que repiten las mismas instrucciones (temporal) que están una tras otra (espacial), y los datos típicos son arreglos y matrices, que se recorren en orden (espacial). Se puede escribir un programa que no la cumpla (por ejemplo, desenrollar un `for` copiando el código: sigue habiendo localidad espacial pero se pierde la temporal), pero "normalmente no se hace". La caché mejora **el promedio** de los programas. [C22 00:25:11–00:35:12]
:::

## Cómo reconocerla en un código

Para el Práctico 11 Ej. 1, con `for (i…20) for (j…10) a[i] = a[i] * a[j];`:

| Localidad | Ejemplo en ese código | Por qué |
|---|---|---|
| Temporal | `a[i]` se lee y escribe en las 10 vueltas del `for` interno; también `i`, `j` y las instrucciones del bucle | el mismo ítem se usa muchas veces en poco tiempo |
| Espacial | `a[j]` recorre `a[0]`, `a[1]`, … , `a[9]` | elementos contiguos en memoria |

: Ejemplo resuelto (resolución propia; el práctico no tiene solución oficial en el repositorio).

Un programa con **mucha localidad espacial y poca temporal** (Práctico 11 Ej. 2) es uno que recorre una vez, en orden, una estructura grande y no vuelve a ella. Por ejemplo, sumar un arreglo enorme: `for (i = 0; i < N; i++) s += v[i];`. Cada `v[i]` se usa una sola vez (no hay reutilización del dato), pero los accesos van a direcciones consecutivas.

::: libro
**Paso (stride) del recorrido.** Bryant y O'Hallaron llaman *stride-k* a visitar uno de cada k elementos contiguos. Cuanto **menor el paso, mejor la localidad espacial**; el paso 1 (recorrido secuencial) es el mejor. Como C guarda las matrices **por filas** (*row-major*), recorrer una matriz por filas es paso 1 y recorrerla por columnas es paso N: misma cantidad de accesos, localidad espacial mucho peor. Además, los bucles tienen buena localidad temporal y espacial **de instrucciones**. [CSAPP §6.2, pp. 640–645]
:::

::: docente
**La "cercanía" es relativa al tamaño de la caché.** La solución oficial del Parcial 2021 (P2) lo explica así: si toda la estructura cupiera en la caché, todos los elementos estarían "cerca" y no importaría cómo se recorre. Con una matriz de 200 KB y una caché de 1 KB sí importa: recorrerla **en el orden en que está guardada** (por filas) da 1 miss y después hits en el resto del bloque; recorrerla por columnas trae un bloque por cada fila, la caché se llena antes de volver a la columna siguiente, los bloques ya fueron reemplazados y **todos los accesos son miss**. [Parcial 2021, solución P2]
:::

::: docente
**Un caso real.** En la clase de 2014 el docente contó que, cuando se armaban las baterías de pruebas de rendimiento, una máquina mejoró mucho su resultado en un test con matrices **sin cambiar un solo circuito**: solo se cambió el compilador para que guardara las matrices en el mismo orden en que el programa las recorría. Su conclusión: comparar rendimientos es difícil, porque influyen la caché y el compilador, no solo el reloj. [C14 00:45:26–00:50:29; la transcripción automática de ese tramo es de baja calidad, por eso no se citan las cifras]
:::

# Términos y tiempo promedio de acceso {#terminos}

## Las seis definiciones

| Término | Definición (Nota 19) | Cómo decirlo en una línea |
|---|---|---|
| **Hit** | el objeto de información se encuentra en el nivel de la jerarquía donde se lo está buscando | "estaba donde lo busqué" |
| **Miss** | el elemento no se encuentra en ese nivel; hay que ir a buscarlo a un nivel inferior | "no estaba, bajo un nivel" |
| **Hit rate** | tasa de acierto de encontrar el elemento en el nivel donde se lo busca | hits / accesos totales |
| **Miss rate** | tasa de fallos; coincide con **1 − hit rate** | misses / accesos totales |
| **Hit time** | tiempo de acceso promedio en el nivel considerado (donde se da el hit) | lo que tarda un acierto |
| **Miss penalty** | tiempo de acceso promedio **adicional** para acceder al elemento en el nivel inferior | lo que se paga **de más** por fallar |

: Términos de jerarquía de memoria [N19 pp. 4–5]. Típicamente **hit time ≪ miss penalty**.

::: docente
**Detalles que se preguntaron en clase.** Miss rate no es "inversamente proporcional" al hit rate: **suman 1** ("entre no encontrarlo y encontrarlo está el universo"). Un hit rate de 1 es imposible en la práctica: significaría que todo el programa entra en la caché. El miss penalty es un tiempo **adicional** al hit time. Una diferencia de 10 o más veces entre los dos es normal. [C22 00:30:12–00:40:17]
:::

## Tiempo promedio de acceso a memoria {#tpam}

Para el nivel caché, el tiempo promedio de acceso a la memoria principal cumple [N19 p. 5]:

```text
TPAM = hit time + miss rate × miss penalty
```

Se lee así: **siempre** se paga el hit time (siempre se mira primero la caché) y, en la fracción de accesos que fallan, se paga además el miss penalty.

::: libro
**Dos formas de escribir lo mismo.** Stallings (Ejemplo 4.1) lo calcula separando aciertos y fallos: con nivel 1 de 0,01 ms, nivel 2 de 0,1 ms y 95 % de aciertos, (0,95)(0,01) + (0,05)(0,01 + 0,1) = 0,015 ms. Con la fórmula de la Nota da lo mismo: 0,01 + 0,05 × 0,1 = 0,015 ms, porque H·T1 + (1−H)(T1+T2) = T1 + (1−H)·T2. Mano da otro ejemplo: caché de 100 ns, memoria de 1000 ns y hit ratio 0,9 dan **200 ns** de promedio, frente a 1000 ns sin caché (100 + 0,1 × 1000 = 200). [Stallings §4.1, Ej. 4.1, p. 116; Mano §12-5, p. 465]
:::

::: docente
**Las tres palancas para bajar el TPAM.** Se puede bajar el **miss penalty** (memoria de abajo más rápida) o el **hit time** (caché más rápida), pero las dos cosas cuestan plata. La que queda es el **miss rate**: los parámetros de diseño de la caché (tamaño, línea, correspondencia, sustitución) fijan el miss rate promedio para un programa promedio. Y la mejora **no es lineal**: pasar de 96 % a 97 % de hit rate puede costar el doble que llegar al 96 %. [C22 00:40:17–00:45:18; C14 00:35:24–00:40:25]
:::

## Hit, miss y reemplazo {#hit-miss-reemplazo}

| Pregunta | Respuesta | Por qué |
|---|---|---|
| ¿Un **hit** puede provocar un reemplazo? | **No, nunca** | el dato ya está en la caché: solo se entrega a la CPU |
| ¿Un **miss** puede provocar un reemplazo? | **Sí** | hay que traer el bloque; si todas las líneas posibles están ocupadas, hay que sacar una |
| ¿Todo miss provoca un reemplazo? | No | si hay una línea posible libre (inválida), se usa esa. Con la caché vacía, los primeros accesos fallan sin reemplazar nada |

: El reemplazo es consecuencia del miss (Examen 02/2024 P3a).

::: libro
**Tres clases de miss** (útil para justificar un hit rate). Bryant y O'Hallaron distinguen: **obligatorio o en frío** (*cold/compulsory*: la caché está vacía y el bloque nunca vino), **por conflicto** (hay lugar en la caché, pero los bloques que se usan caen en la misma línea o conjunto y se pisan) y **por capacidad** (el conjunto de bloques que el programa usa en una fase no entra en la caché). La directa sufre más los de conflicto; agrandar la caché ataca los de capacidad. [CSAPP §6.3.1, pp. 648–649]
:::

# Rendimiento de la memoria principal {#rendimiento}

Antes de la caché, la Nota repasa cómo mejorar la memoria en sí [N19 pp. 5–7].

| Parámetro | Qué es |
|---|---|
| **Tiempo de acceso** | desde que la dirección está estable hasta que los datos se pueden usar en forma confiable (puede ser distinto en lectura y escritura) |
| **Tiempo de ciclo** | tiempo **mínimo entre un acceso y el siguiente** = tiempo de acceso + **tiempo de recuperación** |
| **Tasa de transferencia** | velocidad de movimiento de datos (palabras por segundo); la limitan el tiempo de acceso y el de ciclo |

: Parámetros de un sistema de memoria [N19 p. 5].

Dos formas de subir la tasa de transferencia [N19 pp. 6–7]:

1. **Palabra más ancha.** Transferir más bits en cada acceso: con el mismo tiempo de ciclo, más bits por segundo.
2. **Entrelazado (*interleaved*).** Separar la memoria en **bancos** independientes, de modo que **dos unidades de transferencia contiguas estén en bancos distintos**. Mientras un banco se recupera, se accede al otro: el tiempo de recuperación se **solapa** con el acceso al banco siguiente.

![Entrelazado con los tres casos de la Nota 19 [N19 pp. 6–7]. a) Con TR = TA, dos bancos alcanzan. b) Con TR = 3·TA, dos bancos no alcanzan y hay esperas. c) Con cuatro bancos se vuelve a leer una palabra cada TA.](figuras/entrelazado.svg)

::: metodo
**Cuántos bancos hacen falta.** Para leer una palabra cada TA sin esperas, cuando se vuelve a un banco ese banco tiene que haber terminado su ciclo: bancos ≥ (TA + TR) / TA = tiempo de ciclo / tiempo de acceso. Con TR = TA: 2 bancos. Con TR = 3·TA (segundo ejemplo de la Nota): 4 bancos, que es el óptimo que da la Nota [N19 p. 7]. Solo sirve si se accede a direcciones **contiguas** (localidad espacial).
:::

::: docente
**Para qué sirve y para qué no.** El entrelazado optimiza **un nivel** de la jerarquía (es complementario a la caché). Importa sobre todo en la memoria **dinámica** (la principal), que tiene un tiempo de recuperación grande; en la estática casi no hay recuperación y se gana muy poco. [C14 00:55:31–01:00:38; C22 00:40:17–00:50:26]
:::

# La caché {#la-cache}

## Qué es y cómo funciona una lectura

La **memoria caché** es una memoria **pequeña y rápida** que se coloca **entre la memoria principal y la CPU**. Usando el principio de localidad, mantiene **copias de los bloques** de memoria principal más accedidos; cuando la CPU pide una palabra que está en uno de esos bloques, se la entrega la caché, mucho más rápido que la memoria principal [N19 p. 8].

| Entre | Se transfieren | Por qué |
|---|---|---|
| CPU ↔ caché | **palabras** (lo que pide la instrucción) | es el ancho del bus de datos de la CPU |
| caché ↔ memoria principal | **bloques** de k palabras (normalmente k > 1) | localidad espacial: se trae también lo de alrededor |

: Unidades de transferencia [N19 p. 8]. Un bloque leído de memoria se guarda en una **línea** de la caché: "línea" es el lugar en la caché, "bloque" es el contenido que vino de memoria; tienen el mismo tamaño.

![Lectura en una caché. Es el diagrama de flujo de la Nota 19 [N19 p. 9], completado con la elección de la víctima y la escritura del bloque modificado cuando la política es write-back [N19 p. 9; Stallings §4.3, p. 136].](figuras/flujo_lectura.svg)

- **Hit:** la palabra se entrega desde la caché, con el tiempo de acceso de la caché.
- **Miss:** se trae de memoria **el bloque que contiene la palabra**; a la vez se escribe en la línea que corresponde y se entrega la palabra a la CPU [N19 p. 9].
- Al elegir la línea para el bloque nuevo puede hacer falta **escribir en memoria** lo que tenía esa línea, según la política de escritura [N19 p. 9].
- Después de un miss **lo más probable es un hit**: el próximo acceso suele ser a una palabra cercana, que vino en el mismo bloque. Por eso se mueven bloques y no palabras [N19 pp. 9–10].

::: docente
**Por qué el bus entre caché y memoria es ancho.** La gracia es que el bus de datos entre la memoria principal y la caché tenga **el tamaño de la línea**, para traer la línea entera de una vez. La CPU, en cambio, tiene su bus del tamaño de su palabra (8086: 16 bits). Las líneas suelen ser de unas pocas palabras de la CPU, siempre una potencia de 2 (por ejemplo, 16 bytes en una CPU de 16 bits). Con líneas de 4 palabras, un miss da después 3 hits si se recorre en orden; con 8, 7 hits. [C22 00:50:26–01:00:27; C14 01:00:38–01:10:43]
:::

## Lo que guarda cada línea

Además del bloque, cada línea guarda información de control. Con eso se decide hit o miss.

| Campo | Para qué | Fuente |
|---|---|---|
| **TAG** | identifica **cuál** de todos los bloques que pueden ir en esa línea es el que está | [N19 p. 11] |
| **Bit de válido (V)** | dice si la línea tiene datos válidos. Al encender o reiniciar se ponen todos en 0: así se fuerzan misses hasta que la caché se llena | [Mano §12-5, p. 471] |
| **Bit de modificado (D, *dirty*)** | solo con write-back: dice si el bloque se escribió desde que vino. Si D = 1, al reemplazarlo hay que copiarlo a memoria | [Stallings §4.3, p. 137] |
| Bits del algoritmo de sustitución | bit de uso (LRU), contadores (LFU), puntero (FIFO) | [N19 p. 17] |

: Contenido de una línea. La Nota no nombra el bit de válido, pero la solución oficial del Examen 02/2026 (P4a) lo exige para el hit: "si la línea es **válida** y el TAG **coincide**, hay hit".

::: docente
**La memoria de tags.** La caché tiene, además de la memoria de las líneas, una **memoria de tags** "paralela", que se direcciona con el mismo índice que la línea. En un miss, el controlador escribe ahí el tag de la región de memoria de donde trajo la línea. Para saber si hay hit **no se "busca"**: en un mismo flanco de reloj se lee el tag de esa fila y un **comparador** lo compara con los bits altos de la dirección. [C22 01:25:42–01:30:43]
:::

## Elementos de diseño

En el diseño de una caché hay que decidir varios aspectos que afectan su rendimiento, entendido como el porcentaje de hits [N19 pp. 10–11].

| Elemento | Qué se decide | Compromiso |
|---|---|---|
| **Tamaño** | cuántos bytes de caché | más grande → más hit rate, pero más cara y compite por transistores dentro del chip; a partir de cierto tamaño la mejora no compensa el costo |
| **Función de correspondencia** (*mapping*) | en qué líneas puede ir cada bloque | de "una sola línea" (directa) a "cualquier línea" (totalmente asociativa) |
| **Algoritmo de sustitución** | a qué línea se saca en un miss | solo si hay más de un lugar posible |
| **Política de escritura** | cuándo se actualiza la memoria principal | write-through o write-back |
| **Tamaño del bloque** (de la línea) | pocas líneas grandes o muchas chicas | más grande aprovecha la localidad espacial, pero entran menos bloques |
| Cantidad de cachés (Stallings) | uno, dos o tres niveles; unificada o separada (instrucciones / datos) | ver §[Varios niveles](#niveles) |

: Elementos de diseño de la Nota 19 [N19 pp. 10–11]; la última fila es de [Stallings §4.3, Tabla 4.2, p. 122 y pp. 138–140].

Estado del arte que cita la Nota [N19 p. 10]: **L1** de 32 KB a 64 KB por núcleo, **L2** de 256 KB a 2 MB por núcleo y **L3** compartida entre núcleos de 4 MB a 36 MB (hasta 96 MB en algunos modelos). Con 16 GB de memoria principal, la relación con la L3 es de unas 1000 a 1.

::: docente
**El tamaño tiene rendimientos decrecientes.** Con 4 GB de memoria, una caché de 128 KB da un hit rate malo; 256 KB mejora "notoriamente"; 512 KB mejora menos; 1 MB, poquito. Cuando duplicar la caché da poca mejora, desde el punto de vista ingenieril no tiene sentido seguir: es una **solución de compromiso entre costo y rendimiento**. [C22 00:55:27–01:00:27]
:::

::: docente
**El tamaño de línea también es un compromiso.** "Uno tendería a pensar que cuanto más grande es la línea, mejor." No: cuanto más grande, más lejos del dato pedido está lo que se trae, y la localidad espacial deja de cumplirse; además, se encarece el bus. Lo clásico son líneas de 4 u 8 palabras de la CPU. [C22 01:00:27–01:05:25]
:::

::: libro
**Por qué el hit rate baja con bloques muy grandes.** Stallings da dos efectos: (1) bloques más grandes → **menos bloques** entran en la caché, y cada bloque nuevo pisa uno viejo enseguida; (2) cada palabra extra está **más lejos** de la pedida y es menos probable que se use. Entre 8 y 64 bytes parece cerca del óptimo; en computación de alto rendimiento se usan 64 y 128. [Stallings §4.3, p. 138] La Nota agrega que con líneas grandes "se puede sufrir ante cambios de contexto en ambientes de multiprogramación" [N19 p. 11].
:::


# Funciones de correspondencia {#correspondencia}

La función de correspondencia dice, para cada bloque de memoria, **en qué líneas de la caché puede guardarse** [N19 p. 10]. Las tres que se ven en el curso son casos de una misma idea.

## La idea común: conjuntos de N líneas

| Correspondencia | Líneas por conjunto (N) | Un bloque puede ir en… | Campos de la dirección |
|---|---|---|---|
| **Directa** | N = 1 | **una sola** línea | TAG \| LÍNEA \| BYTE |
| **Asociativa por conjuntos de N vías** | 1 < N < L | cualquiera de las **N líneas de su conjunto** | TAG \| CONJUNTO \| BYTE |
| **Totalmente asociativa** | N = L (un solo conjunto) | **cualquier** línea | TAG \| BYTE |

: L = cantidad total de líneas de la caché. Es la forma de verlo de la presentación del Práctico 11 [PP11, diapositiva "Función de correspondencia"] y de la solución oficial del Examen 07/2014.

Las cuentas son siempre las mismas. Todo es potencia de 2, así que se trabaja con exponentes:

```text
líneas      L = tamaño de caché / tamaño de línea
conjuntos   C = L / N                        (directa: C = L; totalmente asociativa: C = 1)
BYTE        = log2(tamaño de línea)  bits    (identifica el byte dentro del bloque)
LÍNEA o CONJUNTO = log2(C)           bits    (totalmente asociativa: 0 bits)
TAG         = bits de dirección − los otros dos
```

Y para ubicar una dirección D [N19 p. 12]:

```text
bloque   = D / tamaño de línea        (es D sin los bits de BYTE)
conjunto = bloque mod C               (los bits del medio)
TAG      = bloque / C                 (los bits de arriba)
```

![Cómo se parte la dirección en el ejemplo que usa la Nota 19 para las tres correspondencias [N19 pp. 11, 14 y 16]: dirección de 24 bits (16 MB), caché de 64 KB, bloques de 4 bytes. Son 2²² bloques de memoria y 2¹⁴ líneas.](figuras/campos.svg)

::: docente
**¿Por qué no se usan los bits bajos para elegir la línea?** La presentación del práctico lo pregunta: la caché no se indexa como un arreglo con la dirección entera. Los bits **más bajos** dicen el byte dentro del bloque (todos los bytes de un bloque van juntos); los **del medio** eligen la línea o el conjunto, para que bloques **consecutivos** caigan en líneas **distintas** (si se usaran los bits altos, toda una zona contigua de memoria competiría por la misma línea y se perdería la localidad espacial); los **altos** (TAG) dicen cuál de los bloques posibles está. [PP11, diapositivas "Cómo direccionar a tu caché"]
:::

## Directa {#directa}

A cada bloque de memoria le corresponde **una única línea** de la caché [N19 p. 11].

| Campo | Ejemplo de la Nota (24 bits, 64 KB, bloques de 4 B) | Qué hace |
|---|---|---|
| TAG | bits 23–16 (**8 bits**) | identifica cuál de los posibles bloques está en la línea |
| LÍNEA (*slot*, r bits) | bits 15–2 (**14 bits**, 16 K líneas) | elige la única línea posible |
| BYTE (w bits) | bits 1–0 (**2 bits**) | elige el byte dentro del bloque |

: Campos en correspondencia directa [N19 p. 11]. Hay 2²² bloques y 2¹⁴ líneas: 2⁸ bloques comparten cada línea, de ahí los 8 bits de TAG.

**Qué bloques van en cada línea** (m = cantidad de líneas, B = cantidad de bloques) [N19 p. 12]:

| Línea | Bloques que pueden ir ahí |
|---|---|
| 0 | 0, m, 2m, 3m, … , B − m |
| 1 | 1, m + 1, 2m + 1, … , B − m + 1 |
| … | … |
| m − 1 | m − 1, 2m − 1, 3m − 1, … , B − 1 |

![Otra forma de verla: la memoria se divide en regiones del tamaño de la caché; cada región entra entera en la caché, pero los bloques que están a la misma distancia del comienzo de su región compiten por la misma línea [N19 p. 13; C22 01:10:34–01:15:32].](figuras/mapeo_directa.svg)

**Cómo se determina el hit** [N19 p. 12]: con los bits de LÍNEA se elige la única línea posible; se compara el **tag guardado** con los bits de TAG de la dirección. Si coinciden (y la línea es válida) es **hit** y con los bits de BYTE se elige el byte. Si no, es **miss** y hay que ir a memoria principal.

![Hardware de la directa: alcanza con una memoria de tags y un comparador [C22 01:25:42–01:30:43].](figuras/hw_directa.svg)

| Ventaja | Desventaja |
|---|---|
| **simple y barata**: una memoria de tags y un comparador | un programa que salta entre zonas de memoria **separadas por un múltiplo del tamaño de la caché** genera muchos misses, aunque la caché esté casi vacía |

: [N19 p. 13]

::: docente
**El caso patológico.** El docente lo contó así: un bucle de 2 KB en total, pero con una mitad del código a 64 KB de la otra (por el compilador o por cómo se organizaron los datos). Con una caché directa de 64 KB, las dos mitades caen en las mismas líneas: "reemplazo, reemplazo, reemplazo… vuelvo acá, reemplazo, reemplazo". Se usa 1 KB de los 64 y "tengo memoria caché vacía e igual estoy reemplazando". [C22 01:28:00–01:35:45]
:::

::: docente
**El mismo ejemplo con un 8086.** Con 20 bits de dirección (1 MB), la misma caché de 64 KB con líneas de 4 bytes da **TAG 4 | LÍNEA 14 | BYTE 2**. Y los tres parámetros "tamaño de caché, cantidad de líneas, tamaño de línea" están atados: con dos se saca el tercero (tamaño = líneas × tamaño de línea; 32 K líneas de 8 bytes son 256 KB). [C22 01:20:41–01:25:40 y 01:30:44–01:35:45]
:::

## Totalmente asociativa {#totalmente-asociativa}

Un bloque puede ir en **cualquier línea** [N19 p. 13]. La dirección tiene solo **TAG | BYTE** (en el ejemplo, 22 | 2): no hay campo de línea porque no hay nada que elegir.

**Cómo se determina el hit** [N19 p. 14]: hay que comparar el TAG con **los tags de todas las líneas**, y en el mismo ciclo de reloj del acceso (no tendría sentido una caché rápida que pierde varios ciclos buscando). Para eso se usan **memorias asociativas**: se les presenta un dato y devuelven **dónde está guardado** (o un dato asociado), si está.

![Totalmente asociativa: un comparador por línea, todos a la vez [N19 p. 14; C22 01:40:53–01:45:53].](figuras/hw_ta.svg)

| Ventaja | Desventaja |
|---|---|
| ningún conflicto: un bloque solo sale si la caché está **llena** | **alto costo** de la memoria asociativa: tantos comparadores en paralelo como líneas |

: [N19 p. 14]

::: docente
**La memoria asociativa "funciona al revés".** Una memoria normal recibe una dirección y devuelve el dato; una asociativa recibe un dato y devuelve la dirección donde está. Recorrer el vector de tags no sirve (hay que resolver en un ciclo): tiene "un conjunto de comparadores igual a la cantidad de líneas" que comparan todos al mismo tiempo. "Es cara y difícil de implementar." [C22 01:35:45–01:45:53]
:::

::: libro
**Mano** explica la memoria asociativa (o direccionable por contenido) con su registro argumento, registro de máscara y lógica de coincidencia por palabra, y la usa para la caché asociativa [Mano §12-4, pp. 458–463, y §12-5, p. 466].
:::

## Asociativa por conjuntos de N vías {#nvias}

Cada bloque tiene asociado un **conjunto** de líneas y puede estar en **cualquiera de las líneas de ese conjunto**. La cantidad de **vías** es la cantidad de líneas de un conjunto: en una de 4 vías, un bloque puede estar en cualquiera de las 4 líneas de su conjunto [N19 p. 15].

| Campo | Ejemplo de la Nota con 2 vías | Qué hace |
|---|---|---|
| TAG | **9 bits** (23–15) | cuál de los bloques posibles está |
| CONJUNTO (d bits) | **13 bits** (14–2): 16 K líneas / 2 = 8 K conjuntos | elige el conjunto |
| BYTE | **2 bits** | byte dentro del bloque |

: Campos en asociativa por conjuntos [N19 pp. 15–16]. Comparado con la directa, la cantidad total de líneas es la misma, pero los conjuntos son la mitad: el índice pierde un bit y el TAG gana uno.

**Cómo se determina el hit** [N19 p. 17]: con los bits de CONJUNTO se elige el conjunto; se comparan **al unísono** los tags de **todas las líneas del conjunto** con el TAG de la dirección (con una memoria asociativa o un circuito de comparación múltiple). Si alguno coincide (en una línea válida), es hit y se lee de esa línea.

![Una de 2 vías es como dos cachés directas que se miran a la vez; las N comparaciones se juntan con un OR [C22 01:41:00–01:50:55; Stallings §4.3, Fig. 4.14, p. 133].](figuras/hw_vias.svg)

::: docente
**Es la forma general.** De las tres, la de N vías es la más general: **N = 1** es la directa y **N = cantidad de líneas** es la totalmente asociativa (en el ejemplo de clase, N = 16 384). "En definitiva, ¿el N qué es? La cantidad de comparaciones simultáneas en paralelo que tengo que hacer para saber si el tag está." [C22 01:51:12–01:56:11] En el ejemplo de clase con el 8086 y 2 vías queda **TAG 5 | CONJUNTO 13 | BYTE 2** [C22 01:45:54–01:50:55].
:::

::: docente
**¿Por qué no más de 8 vías?** Cada vía más es otra comparación en paralelo, y el hit rate casi no mejora: "capaz que conviene 4 respecto a 2; de 4 a 8 hay que tener muchas ganas; y de 8 para arriba es casi despreciable" [C14 02:01:10–02:06:13]. En la clase de 2022: se hacen de 2, 4, 6 ("la única vez que se rompe con la potencia de 2") y 8 vías [C22 01:45:54–01:50:55].
:::

::: libro
**Lo mismo en los libros.** Stallings: pasar de directa a 2 vías mejora mucho el hit ratio; 4 vías mejora un poco más con poco costo extra; más vías por conjunto tienen poco efecto [Stallings §4.3, pp. 134–135]. Bryant y O'Hallaron: la asociatividad reduce los misses por conflicto (*thrashing*) de la directa [CSAPP §6.4.3, p. 660].
:::

## Las tres lado a lado

| | Directa | N vías | Totalmente asociativa |
|---|---|---|---|
| Lugares posibles de un bloque | 1 | N | L (todas) |
| Comparaciones por acceso | 1 | N | L |
| Campos | TAG \| LÍNEA \| BYTE | TAG \| CONJUNTO \| BYTE | TAG \| BYTE |
| ¿Algoritmo de sustitución? | **no** (no hay qué elegir) | sí | sí |
| Costo del hardware | bajo | medio | alto (memoria asociativa) |
| Misses por conflicto | muchos | pocos | ninguno |

: Comparación de las tres correspondencias. "Ventajas de la asociativa por conjuntos frente a la directa" (Examen 07/2012): más de un lugar por bloque, menos conflictos, mejor hit rate y se puede elegir a quién reemplazar.

# Métodos para las preguntas con cuentas

## Método 1 · Partir la dirección en campos {#metodo-campos}

::: metodo

1. **Bits de dirección.** Si te dan el tamaño de memoria direccionable de a byte: log2(tamaño). Si te dan "CPU de n bits" sin más, la dirección es de n bits. Ojo con el 8086: **20 bits** (1 MB).
2. **BYTE** = log2(tamaño de línea). Si te dan la línea en palabras, pasala a bytes (4 palabras de 32 bits = 16 B).
3. **Líneas** L = caché / línea. Si te dan L y el tamaño, sacá la línea.
4. **Conjuntos** C = L / N. Índice = log2(C) bits. Directa: N = 1. Totalmente asociativa: no hay índice.
5. **TAG** = bits de dirección − índice − BYTE.
6. Dibujá la caja con los números de bit (por ejemplo, TAG 23–16 | LÍNEA 15–2 | BYTE 1–0) y **justificá** cada número.
:::

**Ejemplo resuelto 1 (Práctico 11 Ej. 3).** Direcciones de 20 bits, caché de 4 KB, 256 líneas.

```text
línea   = 4 KB / 256 = 2^12 / 2^8 = 2^4 = 16 B   →  BYTE = 4 bits
a) directa:        256 líneas = 2^8              →  TAG 8 | LÍNEA 8 | BYTE 4
b) total. asoc.:   sin índice                    →  TAG 16 | BYTE 4
c) 2 vías:         256 / 2 = 128 = 2^7 conjuntos →  TAG 9 | CONJUNTO 7 | BYTE 4
```

**Ejemplo resuelto 2 (Práctico 11 Ej. 4).** Direcciones de 32 bits, caché de 32 KB de 4 vías, líneas de 4 palabras de 32 bits. ¿Dónde va la palabra de la dirección `0xABCDE8F8`?

```text
línea      = 4 × 4 B = 16 B = 2^4          →  BYTE = 4 bits (2 de palabra + 2 de byte)
líneas     = 32 KB / 16 B = 2^15 / 2^4 = 2^11 = 2048
conjuntos  = 2048 / 4 = 512 = 2^9          →  CONJUNTO = 9 bits
TAG        = 32 − 9 − 4 = 19 bits          →  TAG 31–13 | CONJUNTO 12–4 | BYTE 3–0

0xABCDE8F8 = …1110 1000 1111 1000
BYTE      = 0x8   → la palabra 2 de la línea (bytes 8 a 11)
CONJUNTO  = (0xABCDE8F8 >> 4) & 0x1FF = 0x8F = 143
TAG       = 0xABCDE8F8 >> 13 = 0x55E6F
```

La palabra va en el **conjunto 143**, en **cualquiera de sus 4 líneas** (la elige el algoritmo de sustitución), con tag `0x55E6F`, como palabra 2 de la línea.

::: ojo
**Errores típicos.** (1) Usar el tamaño de la **caché** para el BYTE: el BYTE depende solo del tamaño de **línea**. (2) En N vías, usar la cantidad de **líneas** para el índice en vez de la de **conjuntos**. (3) "Procesador de 32 bits que accede a nivel de palabras" (Examen 07/2025): el campo de abajo es **palabra**, no byte; con líneas de 128 B y palabras de 4 B son 32 palabras, 5 bits. (4) Con memoria de 2 GB la dirección es de **31 bits**, aunque la CPU sea de 32 (Examen 07/2026).
:::

## Método 2 · Al revés: de los campos a la caché {#metodo-reves}

::: metodo

1. BYTE de b bits → línea de 2^b bytes.
2. Índice de i bits → 2^i conjuntos (o líneas, en directa).
3. Vías: te las dan, o se deducen ("cada línea del conjunto tiene 25 % de probabilidad de ser reemplazada" = 4 líneas por conjunto).
4. Líneas = conjuntos × vías. Capacidad = líneas × tamaño de línea.
5. Bits de dirección = TAG + índice + BYTE.
:::

**Ejemplo resuelto 3 (Segundo parcial 2022, P1).** Caché de 4 vías con dirección TAG (16) | SET (10) | BYTE (10).

```text
BYTE 10 bits   →  líneas de 2^10 B = 1 KB
SET 10 bits    →  2^10 conjuntos
4 vías         →  2^10 × 2^2 = 2^12 = 4096 líneas
capacidad      =  2^12 × 2^10 = 2^22 B = 4 MB        (dirección de 16 + 10 + 10 = 36 bits)
```

## Método 3 · Seguir una lista de accesos {#metodo-traza}

::: metodo

1. Partí cada dirección en TAG | índice | BYTE (en hexadecimal suele alcanzar con mirar los últimos dígitos).
2. Armá una tabla: dirección, TAG, índice, resultado, estado del conjunto después.
3. Para cada acceso: ¿en ese conjunto hay una línea válida con ese TAG? Sí → **hit**. No → **miss**: el bloque entra en una línea libre o, si no hay, en la que diga el algoritmo de sustitución.
4. Acordate: dos direcciones del **mismo bloque** (mismo TAG y mismo índice, distinto BYTE) dan hit la segunda vez. Las instrucciones que no acceden a memoria (por ejemplo `MUL R1,R2`) no cuentan.
5. Hit rate = hits / accesos.
:::

**Ejemplo resuelto 4 (presentación del Práctico 11).** CPU con direcciones de 24 bits, caché directa de 128 KB con líneas de 64 B, inicialmente vacía. Lecturas: `0xA52512`, `0xA52516`, `0xA52552`, `0xA52562`, `0xA52512`.

```text
BYTE  = log2(64) = 6 bits
LÍNEA = 128 KB / 64 B = 2^17 / 2^6 = 2^11 líneas → 11 bits
TAG   = 24 − 11 − 6 = 7 bits
```

| Dirección | TAG | LÍNEA | BYTE | Resultado |
|---|---|---|---|---|
| `0xA52512` | `0x52` | `0x494` | `0x12` | **miss** (caché vacía): entra el bloque `0xA52500–0xA5253F` |
| `0xA52516` | `0x52` | `0x494` | `0x16` | **hit** (mismo bloque) |
| `0xA52552` | `0x52` | `0x495` | `0x12` | **miss** (otra línea, vacía) |
| `0xA52562` | `0x52` | `0x495` | `0x22` | **hit** |
| `0xA52512` | `0x52` | `0x494` | `0x12` | **hit** (nadie la reemplazó) |

: Hit rate = **3/5**. Con totalmente asociativa da lo mismo: no hubo ningún reemplazo, todos los misses fueron "en frío", y esos no dependen de la correspondencia. (Verificado con el simulador.)

**Ejemplo resuelto 5 (Taller 11 Ej. 2b): accesos que reemplazan un bloque.** CPU de 26 bits, caché de 32 KB con 512 líneas, 4 vías, FIFO. Se accedió a `0x1234567`. ¿Qué accesos hacen que el último reemplace ese bloque?

```text
línea = 32 KB / 512 = 64 B → BYTE 6 bits;  512 / 4 = 128 conjuntos → CONJUNTO 7 bits;  TAG = 26 − 7 − 6 = 13
0x1234567 → TAG 0x91A, CONJUNTO 0x15, BYTE 0x27
mismo conjunto, otro TAG: sumar múltiplos de 128 × 64 B = 8 KB = 0x2000
```

Con 4 vías, el conjunto 0x15 tiene lugar para 4 bloques. Hacen falta **4 bloques nuevos** de ese conjunto: `0x1236567`, `0x1238567`, `0x123A567`, `0x123C567`. Los tres primeros ocupan las vías libres y el cuarto **reemplaza** a `0x1234567`, el primero que entró (FIFO). Con FIFO esto pasa **aunque** se vuelva a leer `0x1234567` en el medio; con LRU no, porque ese acceso lo vuelve el más reciente. (Resolución propia, verificada con el simulador; el taller no tiene solución oficial en el repositorio.)

## Método 4 · Hit rate de un recorrido de arreglos {#metodo-arreglos}

::: metodo

1. ¿Cuántos **elementos entran en una línea**? = tamaño de línea / tamaño del elemento (`short` 2 B, `int` 4 B en el curso salvo que digan otra cosa).
2. ¿El recorrido va **en el orden de memoria** (por filas en C) o salta?
3. Recorrido en orden, y nada pisa la línea antes de terminarla: **1 miss por línea**, hit rate = 1 − 1 / (accesos por línea). Si cada elemento se lee y se escribe (`a[i] = a[i] * 2`), son 2 accesos por elemento.
4. Si hay **varios arreglos** a la vez, fijate si sus bloques **caen en la misma línea o conjunto** (direcciones separadas por un múltiplo del tamaño de la caché en directa, o de C × línea en N vías). Si se pisan, cada acceso puede ser miss.
5. Si salta (por columnas), mirá si la caché puede guardar todas las líneas que se usan antes de volver a ellas.
:::

**Ejemplo resuelto 6 (Taller 11 Ej. 2c).** Misma caché que el ejemplo 5. `int a[2048]` desde la dirección 0 y `for (i = 0; i < 2048; i++) a[i] = a[i] * 2;` con `int` de 32 bits.

```text
elementos por línea = 64 B / 4 B = 16 ints → 32 accesos por línea (16 lecturas + 16 escrituras)
por línea: 1 miss (la lectura de su primer elemento) y 31 hits
hit rate = 31/32 ≈ 96,9 %
el arreglo ocupa 2048 × 4 B = 8 KB = 128 líneas < 512 → con la caché vacía, 0 reemplazos
```

(Resolución propia, verificada con el simulador.)

**Ejemplo resuelto 7 (Práctico 11 Ej. 5, el de OpenFING).** Computador de 32 bits, caché **directa** de 128 KB con líneas de 32 B. Matrices `a`, `b`, `c` de 512 × 512 enteros de **16 bits**, guardadas por filas, una a continuación de la otra, `a` desde `0x00100000`. Código: `for i, for j: c[i][j] = a[i][j] + b[i][j];`.

a) **Campos.** BYTE = log2(32) = 5 bits; líneas = 2^17 / 2^5 = 2^12 → LÍNEA 12 bits; TAG = 32 − 12 − 5 = **15 bits**.

b) **Hit rate.** Cada matriz ocupa 512 × 512 × 2 B = 512 KB = **4 veces la caché**. Entonces `a[i][j]`, `b[i][j]` y `c[i][j]` están separados por un múltiplo de 128 KB: caen en **la misma línea** con distinto TAG. Orden de accesos en cada vuelta: leer `a[i][j]`, leer `b[i][j]`, escribir `c[i][j]` (la escritura también es un acceso). Cada uno saca al anterior de la línea: **todos son miss, hit rate = 0**.

c) **Por columnas, o guardando por columnas.** Sigue en 0: el problema no es el orden del recorrido sino que los tres bloques se pisan en la misma línea. (Recorrer por columnas con las matrices guardadas por filas además rompe la localidad espacial.)

d) **Diseño que lo arregla sin encarecer mucho la búsqueda:** asociativa por conjuntos de **4 vías** (alcanzarían 3 vías: un lugar para cada matriz; con 2 vías y LRU sigue en 0). Con 4 vías, el conjunto guarda los tres bloques a la vez. En cada línea entran 32 / 2 = 16 enteros: por cada bloque, 1 miss y 15 hits, **hit rate = 15/16 ≈ 93,8 %**.

::: docente
**El mismo ejercicio en OpenFING (2020).** El docente lo resolvió con enteros de **4 bytes** (la letra de 2020 no decía el tamaño): ahí entran 8 enteros por línea y el resultado de la parte d) es **7/8 = 87,5 %**. La letra de 2026 dice "enteros de 16 bits": 16 por línea, 15/16. El razonamiento es el mismo: "por cada miss se carga un bloque con 8 enteros, propiciando 7 hits posteriores". [OF-P11 2020, 01:10:40–01:17:58]
:::

# Algoritmos de sustitución {#sustitucion}

Cuando hay un miss y hay que traer un bloque, **si existe más de una línea posible** hay que elegir cuál ocupar (y, si están todas ocupadas, a quién sacar) [N19 p. 17].

- En **directa no existe** el problema: hay una sola línea posible.
- En **totalmente asociativa** y **asociativa por conjuntos** sí: hay que definir cómo se elige.
- Tienen que poder implementarse **en hardware**: no pueden empeorar el rendimiento [N19 p. 17].

| Algoritmo | Saca a… | Implementación en hardware |
|---|---|---|
| **LRU** (*Least Recently Used*) | la línea cuyo bloque fue **accedido hace más tiempo** | en 2 vías, un **bit de uso** por línea que marca cuál se usó último; en cada acceso al conjunto se actualizan los bits de las dos líneas |
| **FIFO** (*First In First Out*) | la línea con el bloque que **entró primero**, sin importar si se usó ni cuántas veces | **buffer circular**: un puntero por conjunto que señala la próxima víctima y avanza en cada reemplazo |
| **LFU** (*Least Frequently Used*) | la línea cuyo bloque fue **accedido menos veces** | un **contador** por línea |
| **Random** | una línea **al azar** | en realidad **pseudoaleatoria** |

: Algoritmos de sustitución [N19 p. 17].

**Ejemplo (LRU frente a FIFO).** Conjunto de 2 vías, vacío, accesos a los bloques A, B, A, C (los tres del mismo conjunto):

| Acceso | Resultado | Con LRU queda | Con FIFO queda |
|---|---|---|---|
| A | miss | A | A |
| B | miss | A, B | A, B |
| A | hit | A (más reciente), B | A, B (el orden de llegada no cambia) |
| C | miss, reemplaza | **sale B** → A, C | **sale A** → B, C |

: Verificado con el simulador.

::: docente
**Cómo se hace un "random" en hardware.** No se genera un número aleatorio: se usan contadores que se incrementan o resetean con condiciones "medio inesperadas" de la CPU o de los buses, y se toma el valor módulo N (la cantidad de vías). Por eso es pseudoaleatorio. [C22 01:56:13–02:01:14]
:::

::: libro
**Cuál conviene.** Stallings: LRU es "probablemente el más efectivo" y el más popular por lo simple de implementar; en totalmente asociativa se puede llevar una lista de índices donde la línea usada pasa al frente y la víctima es la del fondo. Estudios de simulación muestran que **random** rinde **apenas peor** que los basados en uso. [Stallings §4.3, p. 136]
:::

::: ojo
**Respuesta completa a "¿cuándo se usa un algoritmo de sustitución?"** (Examen 12/2019): cuando ocurre un **miss** y el conjunto que le corresponde al bloque tiene **todas sus líneas ocupadas**. Es necesario en **N vías** y en **totalmente asociativa** (que es un único conjunto con todas las líneas). En **directa** no se usa. Y en el Práctico 11 (a): para la directa la respuesta a "¿qué políticas de reemplazo son aplicables?" es **ninguna**.
:::

# Política de escritura {#escritura}

Hasta acá todo fue lectura. Cuando la CPU **escribe** y el dato **está en la caché** (hit de escritura), hay dos estrategias [N19 p. 11]:

| | **Write-through** | **Write-back** |
|---|---|---|
| Qué hace en un hit de escritura | escribe **en la caché y en la memoria principal** | escribe **solo en la caché** |
| Cuándo se actualiza la memoria | siempre, en cada escritura | cuando el bloque se **reemplaza**, si fue modificado |
| Qué necesita | nada extra | un **bit de modificado (*dirty*)** por línea: solo se escribe en memoria el bloque con D = 1 |
| Tiempo de escritura | el de la memoria principal: "no me sirvió de mucho haber tenido el hit" | el de la caché |
| Uso del bus | se usa en **cada** escritura, pero se manda **solo el dato** escrito | se usa solo al reemplazar un bloque modificado, pero se manda el **bloque entero** |
| Consistencia memoria–caché | **mayor**: la memoria siempre está al día | la caché puede tener la versión nueva por mucho tiempo y la memoria una vieja |
| Coherencia | más simple | más compleja (capítulo siguiente) |

: Write-through y write-back [N19 pp. 11 y 18; C22 01:05:29–01:15:32; C14 02:06:13–02:11:16; Stallings §4.3, pp. 136–137]. Las filas "uso del bus" y "consistencia" son la comparación que pidió el Examen 12/2025.

La Nota resume: write-back **rinde mejor** en escritura, pero tiene que resolver si hay que actualizar la memoria al reemplazar una línea (si el bloque cambió desde que vino) y tiene más trabajo para mantener la **coherencia** [N19 p. 11].

::: docente
**El dirty bit, en la clase de 2014.** "Hay una técnica de write-back mejorado que usa el *dirty bit*, o bit de suciedad: un bit adicional que indica si esa línea fue modificada. Si voy a reemplazar una línea no modificada, no la escribo." Cualquier escritura en la línea prende el bit, para forzar la escritura en memoria cuando sea reemplazada. [C14 02:06:13–02:11:16]
:::

::: libro
**¿Cuántas escrituras hacen que convenga write-back?** Stallings (Ejemplo 4.3): líneas de 32 B y memoria que tarda 30 ns por palabra de 4 B. Write-back escribe cada línea sucia una vez, al reemplazarla: 8 × 30 = 240 ns. Write-through paga 30 ns por cada escritura. Si una línea se escribe **más de 8 veces** antes de salir, conviene write-back. También dice que alrededor del **15 %** de las referencias a memoria son escrituras (Mano: entre 10 y 30 %). [Stallings §4.3, p. 137; Mano §12-5, p. 471]
:::

::: libro
**¿Y si la escritura da miss?** (complementario: la Nota no lo trata). Bryant y O'Hallaron: con **write-allocate** se trae el bloque a la caché y después se escribe (aprovecha la localidad de las escrituras); con **no-write-allocate** se escribe directo en el nivel de abajo sin traer el bloque. Lo típico es write-back con write-allocate y write-through con no-write-allocate. [CSAPP §6.4.5, pp. 666–667] En los ejercicios del curso se toma la escritura como un acceso más que trae el bloque si falla (Práctico 11, nota: "la escritura de una variable en memoria es un acceso a memoria").
:::

## Lectura completa con write-back {#lectura-completa}

Es la pregunta 3 del segundo parcial 2024: "caché asociativa de dos vías con write-back; describa el proceso completo y todos los casos, desde que se inicia una lectura hasta que el dato queda disponible para la CPU". La solución oficial tiene estos pasos:

1. Se inicia la lectura de una dirección.
2. Se separan **TAG**, **conjunto** y **byte** (desplazamiento).
3. Se va al conjunto y se comparan los **tags de sus dos líneas** con el TAG de la dirección.
4. **Hit:** se extrae el dato de la línea que coincidió, usando el desplazamiento.
5. **Miss:** se lee de memoria el **bloque** que tiene el dato y se aplica la **política de reemplazo** para elegir en cuál de las dos líneas del conjunto se guarda. **Como es write-back, si la línea elegida fue modificada, primero se copia su contenido a memoria principal.** Después se guarda el bloque nuevo.
6. Con el desplazamiento se obtiene el dato y se entrega a la CPU.

[Parcial 11/2024, solución oficial P3] Para que quede completa, conviene nombrar los bits: la línea tiene que ser **válida** para que haya hit; si alguna de las dos está libre (V = 0) no hace falta reemplazar; el bit **dirty** dice si hay que copiar a memoria; el bloque nuevo queda con V = 1 y D = 0. El diagrama de flujo del capítulo de la caché tiene todos los casos.

# Varios niveles y tipos de caché {#niveles}

Con dos niveles de caché, el miss penalty de L1 es el tiempo promedio de acceso de **lo que está abajo**, que a su vez tiene su propia fórmula:

```text
TPAM = HitTime_L1 + MissRate_L1 × (HitTime_L2 + MissRate_L2 × MissPenalty_RAM)
```

Es la respuesta oficial del Examen 02/2020 (P4). MissRate_L2 es la tasa de fallos **de los accesos que llegan a L2** (los que fallaron en L1).

**Ejemplo con números redondos** (propio): hit time L1 = 1 ns, miss rate L1 = 10 %, hit time L2 = 10 ns, miss rate L2 = 20 %, memoria = 100 ns.

```text
TPAM = 1 + 0,1 × (10 + 0,2 × 100) = 1 + 0,1 × 30 = 4 ns
```

**Ejemplo resuelto 8 (Práctico 11 Ej. 6).** CPU de 16 bits con direcciones de 24 bits. L1 de 1 KB, 16 líneas, totalmente asociativa. Después se agrega una L2 de 32 KB, 128 líneas, 4 vías. Buses de 16 bits entre todos los niveles, a la misma frecuencia; cada nivel le pide **bloques** al de abajo.

```text
L1: línea = 1 KB / 16 = 64 B → TAG 18 | BYTE 6.      Un miss en L1 trae 64 B.
L2: línea = 32 KB / 128 = 256 B → BYTE 8;  128 / 4 = 32 conjuntos → CONJUNTO 5;  TAG = 24 − 5 − 8 = 11
```

![Lo que viaja entre niveles en el Práctico 11 Ej. 6. Con buses de 2 bytes, cada ciclo de bus mueve 2 bytes.](figuras/dos_niveles.svg)

| Caso | Bytes que viajan | Ciclos de bus |
|---|---|---|
| d) hit en L1 | 2 B (una palabra) entre CPU y L1 | 1 |
| e) miss en L1, hit en L2 | 64 B (una línea de L1) entre L2 y L1 | 32 |
| f) miss en L1 y en L2 | 256 B (una línea de L2) entre RAM y L2 | 128 (y después los 32 de L2 a L1) |

: Resolución propia; el práctico no tiene solución oficial en el repositorio.

**Ejemplo resuelto 9 (Taller 11 Ej. 2d): AMAT.** Para el recorrido del ejemplo 6 (31 hits de cada 32 accesos), con hit time 10 ns, traer un bloque 1 µs y escribir un bloque 2 µs:

```text
i)  write-back, todas las líneas empiezan sucias: cada miss escribe un bloque y trae otro = 2 + 1 = 3 µs
    AMAT = 10 ns + (1/32) × 3000 ns = 10 + 93,75 = 103,75 ns
ii) write-through, cada escritura tarda 100 ns (va a memoria). Por cada línea hay
    16 lecturas de 10 ns, una de ellas con 1 µs extra por el miss, y 16 escrituras de 100 ns:
    AMAT = (16 × 10 + 1000 + 16 × 100) / 32 = 2760 / 32 = 86,25 ns
```

(Resolución propia con los supuestos escritos arriba; el taller no tiene solución oficial en el repositorio. Si en el examen te dan otros supuestos, cambian los números pero no el método: promediar el tiempo de **todos** los accesos.)

::: libro
**Por qué más niveles, y caché unificada o separada.** Stallings: una caché en el mismo chip evita el bus externo y es mucho más rápida; si L1 falla y no hay L2, hay que ir a la DRAM por el bus lento. Hoy L2 y L3 suelen estar en el chip. La L2 casi no aumenta los hits totales hasta que es por lo menos el doble que L1. **Unificada** (instrucciones y datos juntos): mejor hit rate para un mismo tamaño y un solo diseño. **Separada** (L1 de instrucciones y L1 de datos): elimina la competencia entre la búsqueda de instrucciones y la ejecución, clave con **pipeline** y en superescalares; es la tendencia. [Stallings §4.3, pp. 138–140]
:::

# Coherencia de la caché {#coherencia}

## El problema

El contenido de la caché y el de la memoria principal tienen que estar **sincronizados en todo momento**. Cuando alguna situación puede hacer **perder ese sincronismo**, aparece el **problema de la coherencia** [N19 p. 18].

::: docente
**Por qué con una sola CPU no hay problema.** Mientras **solo la CPU** accede a la memoria, aunque haya dos copias (con write-back, la de memoria vieja), no hay inconsistencia lógica: se arregla sola al reemplazar. El problema aparece cuando **otro agente** accede a la memoria: el **DMA** y los **multiprocesadores**, "dos situaciones muy comunes en las computadoras modernas". [C22 01:56:13–02:06:17]
:::

![El agente que escribe en memoria por fuera de la CPU deja vieja la copia de la caché. El controlador de caché mira el bus (bus snooping) para enterarse [N19 p. 18].](figuras/coherencia.svg)

## Las tres situaciones y sus soluciones

| Situación | Qué pasa | Solución |
|---|---|---|
| **DMA con write-through** | la memoria siempre está al día respecto a la CPU, pero si el **DMA escribe** en memoria un bloque que también está en la caché, la caché queda **vieja** | **invalidar** la línea: el próximo acceso de la CPU da miss y trae el bloque nuevo. La caché se entera mirando el bus: **bus snooping** |
| **DMA con write-back** | la caché está des-sincronizada **a propósito** (la CPU escribe solo en la caché). Hay problema si el DMA **lee o escribe** un bloque cacheado | **DMA lee**: se **detiene el DMA**, se actualiza la memoria con la línea (si cambió) y sigue. **DMA escribe**: se **invalida** la línea, como en write-through |
| **Multiprocesador** con memoria compartida | los mismos problemas que con el DMA (una CPU lee o escribe bloques que están en la caché de otra) y se resuelven igual. **Además**, con write-back el **mismo bloque puede estar en varias cachés**: si una CPU lo modifica en su caché, las copias de las otras quedan viejas | más compleja: no alcanza con mirar el bus de memoria; hace falta un **monitoreo cruzado** entre las cachés de todos los procesadores |

: Coherencia [N19 p. 18]. Es la respuesta a "defina el problema de coherencia e indique tres situaciones" (Examen 02/2019) y a "¿cómo se resuelve con DMA y write-back?".

::: docente
**DMA en dos líneas.** El DMA mueve grandes volúmenes entre la E/S y la memoria **sin la CPU**: toma el control del bus y lee el registro del controlador de E/S mientras escribe en memoria, en un solo ciclo. Sin DMA, la CPU tendría que hacer un `IN` y un `MOV` por cada byte de un sector de disco. [C22 02:01:15–02:06:17]
:::

::: docente
**Por qué el multiprocesador con write-back no escala.** Si la CPU 1 escribe en su caché (write-back) un bloque que también está en la caché de la CPU 2, **por el bus de memoria no pasa nada**: el snooping de la CPU 2 no ve la escritura. Habría que mirar el bus entre la CPU 1 y **su** caché. Con n CPUs, cada una tiene que mirar n − 1 buses: la complejidad crece con la cantidad de núcleos, y por eso los multinúcleo no tienen muchos núcleos. Con write-through alcanza con mirar siempre un solo bus, el de memoria. [C22 02:11:20–02:19:34]
:::

::: ojo
**¿Persiste el problema con write-through en un multiprocesador?** (Examen 12/2013). **Sí.** La memoria queda al día, pero si la CPU B ya tenía el bloque en su caché, da **hit** y lee el dato viejo. La diferencia es que ahora el problema es igual al del DMA, y se resuelve igual: B ve la escritura en el bus de memoria e invalida su línea. Con write-back es peor: B lee mal tanto si da hit (su copia está vieja) como si da miss (la memoria también está vieja).
:::

::: ojo
**"Poner en 1 el dirty bit" no es invalidar.** En la clase de 2022 el docente dijo que, al detectar una escritura del DMA, el controlador de caché "pone en 1 el dirty bit" para marcar la línea desactualizada [C22 02:06:20]. La Nota dice **invalidar** la entrada [N19 p. 18] y en la clase de 2014 el docente dijo "inhabilita la línea" [C14 02:11:16]. El bit que dice si la línea vale es el **bit de válido** (se pone en **0**); el dirty bit dice si la caché tiene una versión **más nueva** que la memoria, que es justo lo contrario. En el examen: **"se invalida la línea"**.
:::

::: libro
**Otras soluciones que nombra Stallings.** (1) *Bus watching* con write-through: cada controlador mira las líneas de dirección y, si otro maestro del bus escribe una posición que tiene cacheada, **invalida** esa entrada (es el snooping de la Nota). (2) **Transparencia por hardware**: hardware extra que propaga cada escritura a la memoria y a todas las cachés que tengan esa palabra. (3) **Memoria no cacheable**: la parte compartida nunca se copia en caché, todos sus accesos son miss. El protocolo MESI se ve en el cap. 17. [Stallings §4.3, p. 137; §17.3, p. 640]
:::

# Memoria virtual (lo justo) {#memoria-virtual}

La Nota 19 solo la nombra: entre la memoria principal y el disco, la localidad la aplica **el sistema operativo** con la **memoria virtual** [N19 p. 4]. Pero el Examen 02/2012 (P3b) preguntó "¿de qué forma se logra que el espacio de direccionamiento virtual sea mayor al físico?".

| Idea | Qué decir |
|---|---|
| Qué es | el programa usa **direcciones virtuales** como si tuviera una memoria enorme; el hardware las traduce dinámicamente a **direcciones físicas** de la memoria principal con una tabla de correspondencia |
| Cómo el virtual puede ser mayor | **parte** del espacio virtual se guarda en el **disco** (memoria secundaria) y se lleva a memoria principal solo lo que se necesita; el sistema gestiona qué partes están en el espacio físico en cada momento |
| Con qué se hace | **paginado**: el espacio se divide en páginas que suben y bajan entre el disco y la memoria |
| Relación con la caché | es la misma idea un nivel más abajo: la memoria principal hace de "caché" del disco |

: [Solución oficial del Examen 02/2012 P3b; Mano §12-6, pp. 471–473; C22 00:20:10–00:30:08]

::: docente
**Se ve en Sistemas Operativos.** "Los sistemas operativos, ustedes van a ver el año que viene, implementan el concepto de memoria virtual, por lo cual las computadoras hoy están ejecutando programas que, si uno suma la ocupación de memoria de cada uno, supera la memoria física disponible. Y eso lo hace con un sistema que se llama paginado." Paginado y caché buscan el mismo compromiso entre costo y velocidad, y se basan en el mismo principio de localidad. [C22 00:20:10–00:30:08]
:::

::: libro
**En los libros.** Mano (§12-6): espacio de direcciones (virtual) frente a espacio de memoria (físico), traducción por tabla de páginas. Bryant y O'Hallaron dedican el capítulo 9 entero (p. 837) y recomiendan pensar las cachés como write-back con write-allocate; dicen que la memoria virtual usa **write-back siempre**, por lo lento del disco [CSAPP §6.4.5, p. 667]. Para el examen alcanza con la tabla de arriba.
:::


# Resumen en una página {#resumen}

| Tema | Lo que tenés que poder decir |
|---|---|
| Jerarquía | rápida = cara = chica arriba; lenta = barata = grande abajo. Registros, L1, L2, (L3), RAM, disco, cinta. Busca la mejor relación costo / rendimiento |
| Localidad | los programas usan una porción chica del espacio de direcciones en un lapso. **Temporal**: lo usado se vuelve a usar → guardar lo reciente arriba. **Espacial**: se usa lo cercano → traer **bloques** |
| Términos | hit / miss; hit rate = hits / accesos; miss rate = 1 − hit rate; hit time = acceso en ese nivel; miss penalty = tiempo **adicional** de ir abajo; hit time ≪ miss penalty |
| TPAM | `hit time + miss rate × miss penalty`. Dos niveles: `HT1 + MR1 × (HT2 + MR2 × MP_RAM)` |
| Reemplazo | lo causa un **miss**, nunca un hit (y solo si no hay línea libre) |
| Memoria principal | ciclo = acceso + recuperación. **Entrelazado**: bancos para direcciones contiguas; bancos ≥ ciclo / acceso |
| Caché | entre CPU y RAM; CPU↔caché palabras, caché↔RAM **bloques**; línea = lugar, bloque = contenido; cada línea: TAG, válido, (dirty) |
| Campos | BYTE = log2(línea); L = caché / línea; C = L / N; índice = log2(C); TAG = resto. Bloque = D / línea; conjunto = bloque mod C; TAG = bloque / C |
| Directa (N = 1) | TAG \| LÍNEA \| BYTE; un comparador; barata; conflictos entre bloques a distancia múltiplo del tamaño de la caché |
| Totalmente asociativa (N = L) | TAG \| BYTE; memoria asociativa, L comparadores; cara; sin conflictos |
| N vías | TAG \| CONJUNTO \| BYTE; N comparadores; compromiso; más de 8 vías casi no mejora |
| Hit | elegir línea o conjunto con el índice → comparar TAG con el/los tag(s) guardados → coincide y válida = hit |
| Sustitución | solo N vías y totalmente asociativa. LRU (bit de uso), FIFO (puntero circular), LFU (contadores), random (pseudoaleatorio) |
| Write-through | escribe caché **y** memoria; memoria siempre al día; bus en cada escritura (solo el dato) |
| Write-back | escribe solo caché; dirty bit; al reemplazar un bloque sucio se escribe el **bloque entero**; más rápido, coherencia más difícil |
| Coherencia | pérdida de sincronismo caché–memoria. DMA + WT: invalidar (bus snooping). DMA + WB: si lee, frenar DMA y volcar la línea; si escribe, invalidar. Multiprocesador + WB: el bloque en varias cachés; no alcanza con mirar el bus de memoria |
| Memoria virtual | parte del espacio virtual en disco; el SO pagina; el hardware traduce virtual → física |

# Para practicar {#practica}

Primero intentá cada una sola, después mirá el resultado. Todos los resultados numéricos se comprobaron con el simulador (ver Fuentes). Las respuestas de teoría completas están en el *Banco de preguntas teóricas*.

| # | Consigna (resumida) | Origen | Resultado |
|---:|---|---|---|
| 1 | CPU de 16 bits, memoria de 64 KB, caché de 32 KB de 2 vías, bloques de 16 B: campos | Examen 07/2016 P4 | TAG 2 \| CONJ 10 \| BYTE 4 |
| 2 | Direcciones de 20 bits, caché de 4 KB, líneas de 256 B, 4 vías | Examen 12/2017 P3 | TAG 10 \| CONJ 2 \| BYTE 8 |
| 3 | 8086, caché de 64 KB, 1024 conjuntos, 4 vías | Examen 07/2019 P4 | línea 16 B; TAG 6 \| CONJ 10 \| BYTE 4 |
| 4 | Memoria de 64 KB, caché directa de 4 KB, líneas de 16 B | Examen 02/2026 P4b | TAG 4 \| LÍNEA 8 \| BYTE 4 |
| 5 | RAM de 2 GB, caché de 256 KB, líneas de 32 B: directa, totalmente asociativa, 2 vías | Examen 07/2026 P3 | 31 bits: 13\|13\|5; 26\|5; 14\|12\|5 |
| 6 | Caché de 64 KB, CPU de 32 bits que accede a nivel de **palabras**, bloques de 128 B: directa, 8 vías, totalmente asociativa | Examen 07/2025 P4 | 18\|9\|5; 21\|6\|5; 27\|5 (campo de palabra de 5 bits) |
| 7 | 512 conjuntos, TAG de 16 bits, 128 B por miss, cada línea del conjunto con 25 % de ser reemplazada: dirección, capacidad, correspondencia | Examen 12/2022 P3 | 4 vías; 32 bits; 256 KB |
| 8 | Direcciones de 36 bits, 4 vías, TAG de 21 bits, 2048 conjuntos: capacidad, línea; conjunto, tag y byte de `0xCA1BB827F` | Segundo parcial 25/11/2026 P3 | línea 16 B, 128 KB; conjunto `0x27`, tag `0x194377`, byte `0xF` (resultado propio) |
| 9 | Caché directa de 16 KB, líneas de 32 B, CPU de 32 bits; tiene `0x4C3D2E1F`: una dirección que dé hit y otra que lo reemplace | Examen 12/2016 P3 | 18\|9\|5. Hit: cualquiera de `0x4C3D2E00`–`0x4C3D2E1F`. Reemplazo: misma línea y otro TAG, p. ej. `0x5C3D2E1F` |
| 10 | 32 líneas de 64 B, 2 vías, memoria de 1 MB: hit rate de `0xC34A6`, `0xC38AB`, `0xC3480` | Examen 02/2018 P4 | miss, miss, hit → **1/3** |
| 11 | 16 MB, 32 líneas de 128 B, 4 vías, vacía: `LOAD 0xA64CDE`, `LOAD 0xA64CFE`, `MUL`, `LOAD 0xA646FE`, `MUL` | Examen 02/2022 P1 | miss, hit, miss → **1/3** (las MUL no acceden a memoria) |
| 12 | Caché totalmente asociativa de 16 líneas de 8 B; `short B[8][8]` por columnas y por filas | Examen 07/2017 P4 | **75 %** en los dos casos (la matriz entera entra en la caché) |
| 13 | `short mem[1024]` recorrido en orden; caché 1 totalmente asociativa de 2048 líneas de 8 B; caché 2 directa de 32 líneas de 128 B | Examen 12/2023 P3b | 75 % frente a 63/64 ≈ 98,4 %: gana la **2** (línea más larga) |
| 14 | Caché de 1 KB, 16 líneas, N vías, FIFO, direcciones de 16 bits; arreglo de shorts desde 0: campos y primer índice que reemplaza | Examen 12/2024 P4 | BYTE 6, CONJ 4 − log2 N, TAG 6 + log2 N; primer reemplazo en **i = 512** (cualquier N) |
| 15 | Matriz de 1024 × 100 shorts, caché de 1 KB: ¿qué recorrido aprovecha mejor la localidad espacial? | Segundo parcial 2021 P2 | por **filas** (el orden en que está guardada) |
| 16 | Proceso completo de una lectura en una caché de 2 vías con write-back | Segundo parcial 2024 P3 | §[Lectura completa](#lectura-completa) |
| 17 | Teoría: localidad, términos, tres correspondencias, sustitución, escritura, coherencia | Práctico 11, preguntas (a)–(d); Taller 11 Ej. 1 | capítulos 2 a 10 |

: Lista para practicar. Las filas 1 a 7 y 9 a 14 son de exámenes con solución oficial y el resultado coincide con ella (en la 7 y la 14 la solución oficial tiene erratas menores, señaladas en el Banco de preguntas).

# Fuentes {#fuentes}

## Fuentes citadas

| Clave | Fuente | Dónde está |
|---|---|---|
| N19 | Notas de Teórico, *Jerarquía de Memoria*, versión 4.5 (2026), 18 págs. Se cita la página del PDF | `Material_Curso/Temario/13_Jerarquia_de_Memoria/Notas_19_Jerarquia_de_Memoria_2026_v4.5.pdf` |
| C22 | Teórico 2022, clase 20, *Rendimiento y optimización II (Jerarquía de memoria)*, OpenFING; transcripción automática. Se cita la marca de tiempo | `Material_Curso/OpenFING/Teorico_2022/2022_clase_20_jerarquia_de_memoria.md` |
| C14 | Teórico 2014, clase 24, *Jerarquía de memoria*, OpenFING; transcripción automática de baja calidad (se usó solo donde se entiende) | `Material_Curso/OpenFING/Teorico_2014/2014_clase_24_jerarquia_de_memoria.md` |
| OF-P11 2020 | Práctico 2020, Práctico 11 Ej. 5, OpenFING | `Material_Curso/OpenFING/Practico_2020/2020_practico_11_ej05.md` |
| PP11 | Presentación del Práctico 11 (diapositivas) | `Material_Curso/Temario/13_Jerarquia_de_Memoria/presentacion-practico11.pdf` |
| — | Práctico 11 (edición 2026) y Taller 11 (curso 2026) | misma carpeta: `Practico11_2026.pdf`, `taller11.pdf` |
| Stallings | W. Stallings, *Computer Organization and Architecture*, 8.ª ed., 2010, cap. 4 *Cache Memory* (§4.1 y §4.3) y §17.3. Páginas impresas | `Material_Curso/Bibliografia/` |
| Mano | M. Morris Mano, *Computer System Architecture*, 3.ª ed., cap. 12 *Memory Organization* (§12-4 a §12-6). Páginas impresas | `Material_Curso/Bibliografia/` |
| CSAPP | R. Bryant y D. O'Hallaron, *Computer Systems: A Programmer's Perspective*, 3.ª ed., 2016, cap. 6 (§6.2 a §6.4). Páginas impresas | `Material_Curso/Bibliografia/` |
| Exámenes y parciales | letras y soluciones oficiales 2012–2026 | `Material_Curso/Pruebas_anteriores/`; preguntas reunidas en el *Banco de preguntas teóricas* (`Material_Estudio_Preguntas/`) |

: Hennessy y Patterson no se usó: es apoyo complementario fuera de la bibliografía básica del programa.

## Discrepancias registradas

| Tema | Una fuente dice | Otra dice | Se adopta |
|---|---|---|---|
| Invalidar una línea por snooping | C22 02:06: "pone en 1 el dirty bit" | N19 p. 18: "invalidando la entrada"; C14: "inhabilita la línea" | **invalidar** (bit de válido en 0) |
| Tiempo de acceso de los registros | C22 00:10: "del orden de los 10 ns" | N19 p. 2: ≈ 1 ns | N19 |
| Ubicación de la L3 | C22 00:20: "fuera, en la motherboard" | N19 p. 10: compartida entre núcleos; Stallings p. 140: la mayoría la tienen en el chip | N19 |
| Bit de LRU en 2 vías | N19 p. 17: un bit **por línea** | solución oficial Ex. 07/2015: un bit **por conjunto** | equivalentes: con 2 vías, un bit por conjunto alcanza para saber cuál se usó último; los bits por línea de la Nota (y el USE bit de Stallings) se actualizan de a pares |
| Tamaño del entero en el Práctico 11 Ej. 5 | OF-P11 2020: 4 bytes → 7/8 | letra 2026: 16 bits → 15/16 | la letra 2026 |
| Bit de válido | N19 no lo nombra | Mano §12-5; solución oficial Ex. 02/2026 P4a | se incluye: el hit exige línea válida |

## Cómo se verificó

- Todas las particiones de dirección, trazas de hit/miss, hit rates de recorridos, primer reemplazo y tiempos promedio de estas notas se comprobaron con un simulador de caché propio (directa, N vías y totalmente asociativa; LRU y FIFO; las escrituras traen el bloque si fallan): `Material_Estudio_Guias/Jerarquia_de_Memoria/verificacion/verificar.py`, 66 comprobaciones sin fallos.
- Las respuestas de teoría siguen la Nota 19 y las soluciones oficiales; lo que agregan las clases y los libros está marcado en recuadros con su fuente.
- "Resolución propia" marca los ejercicios sin solución oficial en el repositorio (Práctico 11, Taller 11, Segundo parcial 2026).


