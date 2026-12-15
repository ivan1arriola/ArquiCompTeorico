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
