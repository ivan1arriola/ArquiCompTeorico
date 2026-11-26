---
modulo: "02"
titulo: "Códigos y Errores"
edicion: "Practicar"
bajada: "Ejercicios reales de distancia, paridad, Hamming y detección de errores, con ayudas decrecientes y soluciones al final."
---

# Capítulo 1 · Cómo usar este cuadernillo

Este cuadernillo trae solo ejercicios reales del curso, con su origen. Las letras van primero y las soluciones al final, separadas, para que se pueda practicar sin verlas. En el examen no se puede usar calculadora ni material.[^1]

## Cómo trabajar

1. Intentar cada ejercicio antes de mirar la ayuda o la solución.
2. Comprobar el resultado antes de ir a las soluciones: una palabra Hamming codificada se verifica recalculando los síndromes, que tienen que dar 0.
3. Para recuperar de memoria (capítulo 3): cerrar el módulo, contestar por escrito cada pregunta sin mirar y recién después comparar con la respuesta, anotando qué faltó o qué estaba mal.
4. Practicar de manera intercalada: alternar un ejercicio de teoría (distancia, detectar y corregir), uno de Hamming y uno de paridad en lugar de agotar un tipo antes de pasar al siguiente.
5. Cada solución dice de qué tipo es: **(a) oficial** (está en un archivo del curso), **(b) OpenFING** (resuelta en video) o **(c) propia verificada** (elaborada para este material y verificada con `verif_02.py`).

## Qué hay en cada capítulo

> **Figura:** recorrido del cuadernillo, de la ayuda máxima a la práctica sin ayuda.

| Capítulo | Qué contiene |
|---|---|
| 2 · Práctica guiada | Cinco niveles con ayuda decreciente, sobre consignas reales |
| 3 · Autoevaluación | Ocho preguntas teóricas para contestar de memoria |
| 4 · Ejercicios | Solo la letra, agrupada por origen: Práctico 1 (2026), Taller 1, exámenes y parciales |
| 5 · Simulacro | Tres preguntas reales de exámenes anteriores |
| 6 · Soluciones | Todas las soluciones, en el mismo orden que los ejercicios |
| 7 · Siglas | Siglas y variables |

[^1]: Instrucciones de los exámenes: "No puede utilizar material ni calculadora" (por ejemplo `solExAC202607.pdf`, pág. 1; `solExAC202507.pdf`, pág. 1; `solExAC201802.pdf`, pág. 1).

# Capítulo 2 · Práctica guiada

La idea es retirar las ayudas de a poco:

- **Nivel 1:** se ve cada paso con su razón.
- **Nivel 2:** se completa lo que falta.
- **Nivel 3:** hay solo pistas.
- **Nivel 4:** hay una pista por consigna.
- **Nivel 5:** se resuelve una consigna sola.

En cada nivel conviene intentar antes de mirar la ayuda y comprobar el resultado antes de ir al capítulo 6.

> **Figura:** escalera de ayudas de la práctica guiada, con la consigna real de cada nivel.

| Nivel | Ayuda | Consigna real (origen) | Solución completa (capítulo 6) |
|---|---|---|---|
| 1 | Resuelto completo, con el porqué de cada paso | Práctico 1 (2026), Ej. 1 (2.) | Ej. 1 |
| 2 | Parcialmente resuelto: primeros pasos y pistas | Parcial 2017, Pregunta 1 | Parcial 2017 |
| 3 | Solo pistas | Examen diciembre 2021, Pregunta 2 | Examen diciembre 2021 |
| 4 | Una pista por consigna | Práctico 1 (2026), Ej. 2 | Ej. 2 |
| 5 | Sin ayuda, con una pista mínima | Taller 1 (2026), Ej. 3 c) | Taller 1, Ej. 3 |

## Nivel 1 · Resuelto completo: codificar `1001`

> **Origen:** Práctico 1 (2026), Ej. 1, ítem 2 · misma letra que el Examen diciembre 2014, Pregunta 2.2

Consigna: codificar en el sistema de Hamming la tira `1001`.

Se usa Hamming de 4 bits de datos. Los datos se escriben `a4 a3 a2 a1`, los tres bits de paridad se calculan con XOR y la palabra se arma en el orden `a4 a3 a2 p3 a1 p2 p1`.

> **Figura:** codificación de `1001` en Hamming (7,4), paso a paso.

```text
Datos:  a4 = 1, a3 = 0, a2 = 0, a1 = 1

Paso 1 · paridad p1 (cubre a4, a2, a1):   p1 = 1 ⊕ 0 ⊕ 1 = 0
Paso 2 · paridad p2 (cubre a4, a3, a1):   p2 = 1 ⊕ 0 ⊕ 1 = 0
Paso 3 · paridad p3 (cubre a4, a3, a2):   p3 = 1 ⊕ 0 ⊕ 0 = 1

Paso 4 · armar la palabra  a4 a3 a2 p3 a1 p2 p1
                           1  0  0  1  1  0  0        ⇒   1001100

Control:  s0 = 0 ⊕ 1 ⊕ 0 ⊕ 1 = 0     s1 = 0 ⊕ 1 ⊕ 0 ⊕ 1 = 0     s2 = 1 ⊕ 1 ⊕ 0 ⊕ 0 = 0     ⇒  S = 000 ✔
```

El ítem 1 (qué sistemas corrigen errores) se contesta con la tabla del capítulo 13 de Aprender y está resuelto en el capítulo 6, Ej. 1.

## Nivel 2 · Parcialmente resuelto: Parcial 2017, Pregunta 1

> **Origen:** Parcial 2017, Pregunta 1

Consigna: por un canal con ruido se envía un dígito (0 a 9) representado en BCD usando códigos de Hamming (7,4). Si se sabe que hubo a lo sumo un error y la tira recibida fue `0000101`, ¿qué dígito BCD fue enviado originalmente? Orden de los bits: `a4 a3 a2 p3 a1 p2 p1`. La letra da `p1 = a4 ⊕ a2 ⊕ a1`, `p2 = a4 ⊕ a3 ⊕ a1` y `p3 = a4 ⊕ a3 ⊕ a2`.

> **Figura:** decodificación de `0000101`, con lo que falta completar.

```text
Bits recibidos:   a4 = 0   a3 = 0   a2 = 0   p3 = 0   a1 = 1   p2 = 0   p1 = 1

s0 = p1 ⊕ a4 ⊕ a2 ⊕ a1 = 1 ⊕ 0 ⊕ 0 ⊕ 1 = 0
s1 = p2 ⊕ a4 ⊕ a3 ⊕ a1 = ...
s2 = p3 ⊕ a4 ⊕ a3 ⊕ a2 = ...

S = s2 s1 s0 = ...    →  posición del error: ...
Palabra corregida: ...      Datos a4 a3 a2 a1: ...      Dígito BCD: ...
```

Pista: si `S` da distinto de 0, el número en binario es la posición del bit errado, contando desde la derecha y empezando en 1. Si ese bit es de paridad, los datos no cambian.

## Nivel 3 · Solo pistas: Examen diciembre 2021, Pregunta 2

> **Origen:** Examen diciembre 2021, Pregunta 2

Consigna: decodificar el mensaje `0x12`, `0x3D`, `0x52`, codificado con Hamming de 4 bits de datos por paquete, indicando para cada paquete el dato recibido y la corrección si corresponde.

Pistas:

- Pasá cada byte a 7 bits (el bit más significativo no se usa) y numerá las posiciones de 7 a 1.
- Para cada paquete calculá `s2 s1 s0` y leelo como número.
- Si `S` es 0, el paquete llegó bien; si no, invertí el bit de esa posición y tomá `a4 a3 a2 a1` de la palabra corregida.

Solución en el capítulo 6 (Examen diciembre 2021).

## Nivel 4 · Una pista por consigna: Práctico 1 (2026), Ej. 2

> **Origen:** Práctico 1 (2026), Ej. 2

Consigna: decodificar `1001000 – 0000000 – 1110100 – 0001111` como cuatro dígitos BCD, asumiendo a lo sumo un error por palabra. Orden de los bits: `m4 m3 m2 p3 m1 p2 p1`; dígito BCD: `m4 m3 m2 m1`.

Pista: cada palabra se decodifica por separado. El orden de los bits de esta letra usa `m` para los datos, igual que `a` en el resto del módulo: `m4 m3 m2 m1` equivale a `a4 a3 a2 a1`. Solución en el capítulo 6 (Ej. 2).

## Nivel 5 · Práctica autónoma con pista mínima

> **Origen:** Taller 1 (2026), Ej. 3 c) · misma letra que el Examen julio 2025, Pregunta 2 c)

Consigna: codificar el mensaje `01101010` con Hamming de 4 bits de datos.

Pista: el mensaje tiene 8 bits, o sea dos paquetes de 4 bits. Solución en el capítulo 6 (Taller 1, Ej. 3).

# Capítulo 3 · Autoevaluación

Contestá por escrito, sin mirar el módulo. Después compará con la respuesta del capítulo 6. Si una no sale, volvé al capítulo de Aprender que se indica y repetila más tarde.

## Pregunta 1

> **Origen:** Práctico 1 (2026), pregunta teórica (a)

Explique (y ejemplifique) por qué agregar un único bit de paridad a un sistema de codificación binario permite detectar errores pero no corregirlos.

Solución: capítulo 6, Práctico 1 (2026), pregunta teórica (a). Repasar el capítulo 5 de Aprender.

## Pregunta 2

> **Origen:** Parcial 2013, Pregunta 1

Explique cómo funciona el mecanismo de codificación con bit de paridad y su utilidad. ¿Es apropiada su aplicación en discos magnéticos? ¿Por qué?

Solución: capítulo 6, Parcial 2013, Pregunta 1. Repasar el capítulo 5 de Aprender.

## Pregunta 3

> **Origen:** Examen febrero 2016, Pregunta 1

¿Qué se entiende por distancia entre dos representaciones binarias? ¿Qué es el Código de Hamming? Explique con un ejemplo cómo se construyen las representaciones válidas en dicho código. Indicar si es capaz de detectar y corregir errores. En caso que sea posible, especifique la cantidad de bits que puede corregir.

Solución: capítulo 6, Examen febrero 2016, Pregunta 1. Repasar los capítulos 3, 4 y 9 de Aprender.

## Pregunta 4

> **Origen:** Examen diciembre 2014, Pregunta 2, ítem 1

Indique para cada uno de los siguientes sistemas si son capaces de corregir errores: Código de Hamming, Paridad, Entrelazado 2 de 5, Paridad horizontal+vertical.

Solución: capítulo 6, Examen diciembre 2014, Pregunta 2. Repasar los capítulos 5 a 9 de Aprender.

## Pregunta 5

> **Origen:** Examen febrero 2018, Pregunta 3

Un código de paridad horizontal+vertical de 6×6 bits de datos, ¿puede corregir errores de 1 bit? Justifique su respuesta.

Solución: capítulo 6, Examen febrero 2018, Pregunta 3. Repasar el capítulo 6 de Aprender.

## Pregunta 6

> **Origen:** Taller 1 (2026), Ejercicio 2

Considerando un método de paridad simple indicar: (a) ¿Cuántos errores puede detectar la paridad simple? Explique su argumentación. (b) ¿Cuántos errores puede corregir la paridad simple? Explique su argumentación. (c) ¿Cuál es la distancia de este sistema de codificación?

Solución: capítulo 6, Taller 1, Ej. 2. Repasar los capítulos 4 y 5 de Aprender.

## Pregunta 7

> **Origen:** Examen febrero 2024, Pregunta 1

(a) Describa los pasos necesarios para codificar una palabra arbitraria de 4 bits de datos `a4 a3 a2 a1` mediante códigos de Hamming de 4 bits de datos suponiendo que luego será transmitida por un canal con ruido. (b) Suponga ahora que recibe una palabra transmitida de acuerdo a la parte a). Describa los pasos necesarios para decodificar la palabra y determinar si es válida y si no lo es describa los pasos para determinar cuál sería la palabra corregida.

Solución: capítulo 6, Examen febrero 2024, Pregunta 1. Repasar el capítulo 9 de Aprender.

## Pregunta 8

> **Origen:** Primer parcial 2026, Pregunta 4

Considere el sistema de codificación binario Hamming (7,4): (a) ¿Cuál es la distancia de este sistema de codificación? Justifique. (b) Suponga que se agrega un nuevo bit de paridad calculado como el xor de los 7 bits resultantes de Hamming (7,4). ¿Cuál es la distancia de este nuevo sistema de codificación? Justifique. (c) Si se usa este nuevo sistema de codificación únicamente para detectar errores, ¿cuántos errores puede detectar? Justifique.

Solución: capítulo 6, Primer parcial 2026, Pregunta 4. Repasar el capítulo 10 de Aprender.

# Capítulo 4 · Ejercicios

Solo las letras. Cada una indica su origen exacto. Las soluciones están en el capítulo 6, en el mismo orden.

## Práctico 1 (2026)

### Pregunta teórica (a) ★★

> **Origen:** Práctico 1 (2026), pág. 1, "Preguntas teóricas" (a)

La letra completa está en el capítulo 3, pregunta 1. Las preguntas (b), (c) y (d) del Práctico son de punto flotante y no son de este módulo.

### Ejercicio 1 ★

> **Origen:** Práctico 1 (2026), Ej. 1 · pág. 1

1. Explicar si los siguientes sistemas son capaces de corregir errores:
   - Código de Hamming
   - Paridad
   - Entrelazado 2 de 5
   - Paridad horizontal+vertical
2. Codificar en el sistema de Hamming la tira `1001`.

### Ejercicio 2 ★★

> **Origen:** Práctico 1 (2026), Ej. 2 · pág. 1

Se desea transmitir dígitos decimales en código BCD a través de un canal con ruido. Con ese objetivo se genera a partir del código BCD un código de Hamming de 7 bits. Decodificar el siguiente mensaje asumiendo que a lo sumo ha ocurrido un único error en cada palabra del código. Considere que en esta codificación no se incluyen la marca de fin ni la codificación del signo.

`1001000 – 0000000 – 1110100 – 0001111`

- Orden de los bits: `m4 m3 m2 p3 m1 p2 p1`
- Dígito BCD: `m4 m3 m2 m1`

## Taller 1 (2026)

### Ejercicio 2 ★

> **Origen:** Taller 1 (2026), Ejercicio 2 · pág. 1

Considerando un método de paridad simple indicar:

- (a) ¿Cuántos errores puede detectar la paridad simple? Explique su argumentación.
- (b) ¿Cuántos errores puede corregir la paridad simple? Explique su argumentación.
- (c) ¿Cuál es la distancia de este sistema de codificación?

### Ejercicio 3 ★★

> **Origen:** Taller 1 (2026), Ejercicio 3 · pág. 2 · misma letra que el Examen julio 2025, Pregunta 2

- (a) Describa en qué consiste el sistema de codificación de Hamming de 4 bits de datos.
- (b) Explique si es capaz de corregir errores de 1 bit.
- (c) Codificar el siguiente mensaje: `01101010`.

## Taller de preparación del primer parcial (2024)

### Problema 2 ★★★

> **Origen:** Taller 110,1, Preparación del Primer Parcial (2024), Problema 2 · pág. 2 · sin solución en los archivos

La paridad vertical y horizontal es un método para detectar errores, el cual permite corregir errores de hasta un bit. Dada una matriz de bits, se calcula la paridad de cada fila y cada columna. Para este ejercicio se considerarán solo matrices de 8×8. La letra muestra una matriz de ocho filas con su paridad horizontal a la derecha y su paridad vertical abajo.

Escriba una función que dada una matriz de 8×8 bits, representada como un arreglo de caracteres, su paridad horizontal y su paridad vertical, indique si hay algún error en la matriz o no y dónde. La respuesta se codifica en 8 bits, donde el bit más significativo indique si hubo o no error en la transmisión, los bits [2..0] indiquen la columna del error y los bits [5..3] indiquen la fila del error.

```c
char hayError(char matriz[8], char horizontal, char vertical);
```

La matriz de ejemplo está en la letra del Taller (`Taller_Preparacion_Primer_Parcial.pdf`, pág. 2). Este ejercicio usa lenguaje C y se conecta con el módulo de programación en C; no tiene solución en los archivos del curso.

## Parciales

### Parcial 2013, Pregunta 1 ★★

> **Origen:** Parcial 2013, Pregunta 1

La letra completa está en el capítulo 3, pregunta 2.

### Parcial 2017, Pregunta 1 ★★

> **Origen:** Parcial 2017, Pregunta 1

La letra completa está en el capítulo 2, Nivel 2.

### Primer parcial 2026, Pregunta 4 ★★★

> **Origen:** Primer parcial 2026, Pregunta 4

La letra completa está en el capítulo 3, pregunta 8.

## Exámenes

### Examen diciembre 2014, Pregunta 2 ★

> **Origen:** Examen diciembre 2014, Pregunta 2

Es la misma letra que el Ej. 1 del Práctico 1 (2026): ítem 1 (qué sistemas corrigen) e ítem 2 (codificar `1001`).

### Examen febrero 2016, Pregunta 1 ★★

> **Origen:** Examen febrero 2016, Pregunta 1

La letra completa está en el capítulo 3, pregunta 3.

### Examen febrero 2018, Pregunta 3 ★★

> **Origen:** Examen febrero 2018, Pregunta 3

La letra completa está en el capítulo 3, pregunta 5.

### Examen diciembre 2021, Pregunta 2 ★★

> **Origen:** Examen diciembre 2021, Pregunta 2

Decodifique el siguiente mensaje codificado con Hamming de 4 bits de datos por paquete, indicando para cada paquete el dato recibido y la corrección que deba realizarse si corresponde:

- `0x12`
- `0x3D`
- `0x52`

### Examen febrero 2024, Pregunta 1 ★★

> **Origen:** Examen febrero 2024, Pregunta 1

La letra completa está en el capítulo 3, pregunta 7.

### Examen julio 2025, Pregunta 2 ★★

> **Origen:** Examen julio 2025, Pregunta 2

Es la misma letra que el Ej. 3 del Taller 1.

### Examen julio 2026, Pregunta 4 ★★

> **Origen:** Examen julio 2026, Pregunta 4

- (a) Se recibe la palabra Hamming (7,4) `1011110`. Determine si hubo error, corrija si corresponde e indique los bits de datos.
- (b) Si se utiliza el código de Hamming (7,4) para detectar errores en lugar de corregir, ¿cuántos bits de error puede detectar? Justifique.

# Capítulo 5 · Simulacro

Tres preguntas reales de exámenes anteriores. Las instrucciones de esos exámenes dicen "No puede utilizar material ni calculadora"; hacelas sin mirar el módulo. Las fuentes no fijan un tiempo para estas tres preguntas, así que no se inventa uno.[^2]

1. Examen diciembre 2021, Pregunta 2 (capítulo 4): decodificar `0x12`, `0x3D` y `0x52`.
2. Examen febrero 2018, Pregunta 3 (capítulo 3, pregunta 5): paridad horizontal+vertical de 6×6.
3. Primer parcial 2026, Pregunta 4 (capítulo 3, pregunta 8): distancia de Hamming (7,4) y de Hamming con paridad global.

Las soluciones están en el capítulo 6. Después de resolverlas, revisá cada respuesta con la comprobación del capítulo 2 (síndromes que dan 0) y repetí las que no salieron.

[^2]: `solExAC202112.pdf`, `solExAC201802.pdf` y `solPrimerParcialAC2026.pdf`, pág. 1 de cada uno ("No puede utilizar material ni calculadora").

# Capítulo 6 · Soluciones

Cada solución lleva su tipo:

- **(a) oficial**: del archivo de solución del curso;
- **(b) OpenFING**: del video de la clase;
- **(c) propia verificada**: elaborada y verificada acá con `verif_02.py`.

No hay soluciones de tipo (b) en este módulo: los videos de OpenFING no resuelven ejercicios de códigos y errores. El material de estudiantes no se usó como solución.

## Práctico 1 (2026), pregunta teórica (a)

### Pregunta (a): un único bit de paridad — **(c) propia verificada**

La paridad convierte un código de distancia 1 en uno de distancia 2. Con distancia 2 se detecta un error de un bit, porque ninguna alteración de un bit da otra palabra válida (`e < d` con `e = 1`). No se corrige, porque para corregir hace falta `e < d/2`, o sea distancia 3 por lo menos.[^3]

Ejemplo: `11010101` tiene cinco unos, así que su bit de paridad par es 1 y el código es `110101011`.[^4] Si se altera cualquiera de los nueve bits, la cantidad de unos pasa a ser impar y se detecta el error. Pero las nueve alteraciones dan el mismo aviso, así que el receptor no puede saber cuál bit cambió y no puede corregirlo.

Control: `verif_02.py` comprueba que las 9 alteraciones de un bit se detectan, que dan el mismo resultado y que dos bits alterados a la vez no se detectan.

[^3]: `NOTAS02` págs. 4 y 6, sec. 2.3 y 2.5.
[^4]: Fila de la letra del Taller 110,1 (preparación del primer parcial, 2024), problema 2, pág. 2.

## Práctico 1 (2026), Ej. 1

### Ej. 1, ítem 1 — **(a) oficial**

Solución oficial del Examen diciembre 2014, Pregunta 2 (misma letra):[^5]

| Sistema | ¿Corrige errores? |
|---|---|
| Código de Hamming | Sí |
| Paridad | No |
| Entrelazado 2 de 5 | No |
| Paridad horizontal+vertical | Sí |

### Ej. 1, ítem 2 — **(a) oficial**

Utilizando código de Hamming, `1001` queda `1001100`.[^5] El desarrollo con las tres ecuaciones de paridad está en el capítulo 2 (Nivel 1) y en `verif_02.py`.

[^5]: `solExAC201412.pdf` pág. 3, solución de la pregunta 2 (`Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2014/`).

## Práctico 1 (2026), Ej. 2

### Ej. 2 — **(c) propia verificada**

No hay una solución oficial de este ejercicio en los archivos del curso. Esta solución se elaboró acá con el método de las Notas y se verificó con `verif_02.py`.[^6]

> **Figura:** decodificación de las cuatro palabras, con orden `m4 m3 m2 p3 m1 p2 p1`.

| Palabra recibida | s0 | s1 | s2 | S (posición del error) | Palabra corregida | Datos `m4 m3 m2 m1` | Dígito |
|---|---|---|---|---|---|---|---|
| `1001000` | 1 | 1 | 0 | 3 (bit `m1`) | `1001100` | `1001` | 9 |
| `0000000` | 0 | 0 | 0 | 0 (sin error) | `0000000` | `0000` | 0 |
| `1110100` | 1 | 1 | 1 | 7 (bit `m4`) | `0110100` | `0111` | 7 |
| `0001111` | 0 | 0 | 1 | 4 (bit `p3`) | `0000111` | `0001` | 1 |

El mensaje decodificado es **9 0 7 1**. En la primera palabra, por ejemplo: `s0 = p1 ⊕ m4 ⊕ m2 ⊕ m1 = 0 ⊕ 1 ⊕ 0 ⊕ 0 = 1`, `s1 = p2 ⊕ m4 ⊕ m3 ⊕ m1 = 0 ⊕ 1 ⊕ 0 ⊕ 0 = 1` y `s2 = p3 ⊕ m4 ⊕ m3 ⊕ m2 = 1 ⊕ 1 ⊕ 0 ⊕ 0 = 0`, o sea `S = 011 = 3`: se invierte el bit de la posición 3 (`m1`) y la palabra queda `1001100`.

Control: las cuatro palabras corregidas tienen síndrome 0, y la primera coincide con la codificación de `1001` (Ej. 1).

[^6]: `Proyecto/Verificaciones/02_Codigos_y_errores/verif_02.py` (síndromes `[3, 0, 7, 4]` y dígitos `[9, 0, 7, 1]`).

## Taller 1 (2026)

### Ej. 2 — **(c) propia verificada**

No hay solución oficial del Taller en los archivos. Se contesta con la teoría de las Notas.[^7]

- **(a) Detecta 1 error.** La paridad simple tiene distancia 2 y un código de distancia d detecta hasta `d − 1` errores. Además detecta cualquier cantidad impar de errores, pero no una cantidad par.
- **(b) Corrige 0 errores.** Corregir `e` errores exige `e < d/2`, o sea `d ≥ 3`; con `d = 2` no alcanza. Además, el receptor sabe que algo falló pero no cuál bit.
- **(c) Distancia 2.** Dos palabras válidas difieren en al menos dos bits: si cambia un bit de datos, también cambia el bit de paridad.

Control: `verif_02.py` calcula la distancia mínima de la paridad simple sobre todas las palabras de 4 bits y da 2.

[^7]: `NOTAS02` págs. 4–6, sec. 2.3 y 2.5; Clase 03 (2014) p002 `00:05:19`.

### Ej. 3 — **(a) oficial**

Misma letra que el Examen julio 2025, Pregunta 2. Solución oficial:[^8]

- **(a)** El sistema Hamming (7,4) toma 4 bits de datos y agrega tres bits de redundancia `p3`, `p2`, `p1`: `p1 = a4 ⊕ a2 ⊕ a1`, `p2 = a4 ⊕ a3 ⊕ a1` y `p3 = a4 ⊕ a3 ⊕ a2`. La palabra codificada se forma como `a4 a3 a2 p3 a1 p2 p1`.
- **(b)** Sí, es capaz de corregir errores de 1 bit, pues tiene distancia 3.
- **(c)** El mensaje `01101010` son dos paquetes de 4 bits, `0110` y `1010`:

```text
0110:  p1 = 0 ⊕ 1 ⊕ 0 = 1     p2 = 0 ⊕ 1 ⊕ 0 = 1     p3 = 0 ⊕ 1 ⊕ 1 = 0     →  0110011
1010:  p1 = 1 ⊕ 1 ⊕ 0 = 0     p2 = 1 ⊕ 0 ⊕ 0 = 1     p3 = 1 ⊕ 0 ⊕ 1 = 0     →  1010010
```

El mensaje codificado es `0110011 1010010`.

> **Ojo:** la solución oficial rotula la segunda codificación como `H7,4 (0110) = 1010010`, pero corresponde a la entrada `1010`. El resultado es el correcto y está verificado en `verif_02.py`.

[^8]: `solExAC202507.pdf` pág. 4, "Solución Pregunta 2" (`Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2025/`).

## Taller de preparación del primer parcial (2024), Problema 2

Sin solución en los archivos del curso. Por eso no se ofrece una acá: quedaría como solución propia sin verificar contra un criterio oficial. Se practica con la teoría del capítulo 6 de Aprender.

## Parcial 2013, Pregunta 1

### Pregunta 1 — **(a) oficial**

Solución oficial:[^9]

1. El sistema de codificación con bit de paridad tiene como propósito principal la detección de errores en un código binario. El bit de paridad se calcula como el XOR de los n bits originales. Para verificar su correctitud se vuelve a calcular el bit de paridad y se lo compara con el calculado anteriormente; si no coincide se puede afirmar que hubo cambio en un número impar de bits (o sea hay error). Una forma alternativa es calcular el XOR de los n+1 bits (incluyendo el de paridad): si da 1 hubo error.
2. No es apropiada, porque no se cumple la segunda de las hipótesis necesarias para su efectividad: (1) la probabilidad de que falle un bit es baja y (2) las fallas de bits son sucesos independientes.

[^9]: `solParcial2013.pdf` pág. 1 (`Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/`).

## Parcial 2017, Pregunta 1

### Pregunta 1 — **(a) oficial**

Solución oficial:[^10]

```text
s0 = p1 ⊕ a4 ⊕ a2 ⊕ a1 = 1 ⊕ 0 ⊕ 0 ⊕ 1 = 0
s1 = p2 ⊕ a4 ⊕ a3 ⊕ a1 = 0 ⊕ 0 ⊕ 0 ⊕ 1 = 1
s2 = p3 ⊕ a4 ⊕ a3 ⊕ a2 = 0 ⊕ 0 ⊕ 0 ⊕ 0 = 0
```

El bit de error es `010b = 2`, es decir el bit `p2`. Por lo tanto el código BCD enviado no cambió: es `0001`, y el dígito enviado es el **1**.

[^10]: `solParcial2017.pdf` pág. 1 (`Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/`).

## Examen diciembre 2014, Pregunta 2

Está resuelta arriba, en el Práctico 1 (2026), Ej. 1 (**(a) oficial**).

## Examen febrero 2016, Pregunta 1

### Pregunta 1 — **(a) oficial**

Solución oficial:[^11]

- Distancia entre dos representaciones binarias es la cantidad de bits distintos entre ambos.
- El código de Hamming es una forma de generar códigos de distancia 3. Si tenemos 16 objetos binarios `a4 a3 a2 a1` se agregan bits de redundancia, en este caso 3. Se calculan `p1 = a4 ⊕ a2 ⊕ a1`, `p2 = a4 ⊕ a3 ⊕ a1` y `p3 = a4 ⊕ a3 ⊕ a2`. Las representaciones válidas son las que cumplen esas ecuaciones.
- El código de Hamming es capaz de detectar errores de dos bits y corregir errores de un bit.

[^11]: `solExAC201602.pdf` pág. 4, "Solución Pregunta 1" (`Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2016/`).

## Examen febrero 2018, Pregunta 3

### Pregunta 3 — **(a) oficial**

Solución oficial: **sí**. Supongamos que ocurre un error en un bit de datos al azar. Por construcción, el bit de paridad de la fila y de la columna asociadas con el bit errado darán un valor distinto del calculado originalmente, o sea se detectará como un error de paridad en la fila y columna respectivas. Luego se deduce que el bit erróneo se encuentra en la intersección de la fila y la columna indicadas por los bits de paridad que difieren de su re-cálculo. Como el bit con error se eligió al azar, queda demostrado que el código corrige cualquier error de un bit.[^12]

[^12]: `solExAC201802.pdf` pág. 3, "Respuesta Pregunta 3" (`Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2018/`).

## Examen diciembre 2021, Pregunta 2

### Pregunta 2 — **(a) oficial**

Con el orden `a4 a3 a2 p3 a1 p2 p1`, la solución oficial calcula `s2 = p3 ⊕ a4 ⊕ a3 ⊕ a2`, `s1 = p2 ⊕ a4 ⊕ a3 ⊕ a1` y `s0 = p1 ⊕ a4 ⊕ a2 ⊕ a1` para cada paquete:[^13]

> **Figura:** los tres paquetes del Examen diciembre 2021, Pregunta 2.

| Byte | Palabra (7 bits) | `s2 s1 s0` | Posición con error | Palabra corregida | Paquete de datos |
|---|---|---|---|---|---|
| `0x12` | `0010010` | `111` | 7 | `1010010` = `0x52` | `1010` |
| `0x3D` | `0111101` | `101` | 5 | `0101101` = `0x2D` | `0101` |
| `0x52` | `1010010` | `000` | sin error | `1010010` | `1010` |

La solución oficial aclara que `0x52` no tiene error porque corresponde al primer paquete ya corregido. Los tres síndromes están verificados en `verif_02.py`.

[^13]: `solExAC202112.pdf` pág. 5, "Respuesta Pregunta 2" (`Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2021/`).

## Examen febrero 2024, Pregunta 1

### Pregunta 1 — **(a) oficial**

Solución oficial:[^14]

- **(a) Codificar.** El código de Hamming de 4 bits de datos utiliza 3 bits de paridad (`p3`, `p2`, `p1`) para detectar y corregir errores de un solo bit. Se calculan de forma que la distancia resultante del código sea 3: `p1 = a4 ⊕ a2 ⊕ a1`, `p2 = a4 ⊕ a3 ⊕ a1` y `p3 = a4 ⊕ a3 ⊕ a2`. Puede verificarse que para dos palabras del código original de distancia 1 al menos 2 bits de paridad cambiarán, y para dos de distancia 2 al menos 1 bit de paridad cambiará. Se codifica la palabra en el orden `a4 a3 a2 p3 a1 p2 p1`.
- **(b) Decodificar.** Se calculan primero los síndromes `s3`, `s2`, `s1` de la palabra codificada: `s1 = p1 ⊕ a4 ⊕ a2 ⊕ a1`, `s2 = p2 ⊕ a4 ⊕ a3 ⊕ a1` y `s3 = p3 ⊕ a4 ⊕ a3 ⊕ a2`; es decir, se aplica XOR entre la paridad recibida y la paridad recalculada para los bits de dato recibidos. Cuando no hay errores los tres síndromes valen 0 y la palabra recibida es `a4 a3 a2 a1`. Si algún síndrome no es 0 se considera que hubo un único error, y `S = s3 s2 s1` representa en binario la posición de la palabra recibida donde hay un error; para corregirla basta con invertir ese bit.

> **Figura:** palabra decodificada según el síndrome, tal como la da la solución oficial.

| `S = s3 s2 s1` | Palabra decodificada |
|---|---|
| `011` | `a4 a3 a2 ¬a1` |
| `101` | `a4 a3 ¬a2 a1` |
| `110` | `a4 ¬a3 a2 a1` |
| `111` | `¬a4 a3 a2 a1` |
| demás casos | `a4 a3 a2 a1` |

> **Ojo:** la solución oficial nombra los síndromes `s1`, `s2` y `s3`, mientras que las Notas los llaman `s0`, `s1` y `s2`. Son los mismos tres bits en el mismo orden; solo cambia el nombre.

[^14]: `solExAC202402.pdf` pág. 3, "Respuesta Pregunta 1" (`Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2024/`).

## Examen julio 2025, Pregunta 2

Está resuelto arriba, en el Taller 1, Ej. 3 (**(a) oficial**).

## Examen julio 2026, Pregunta 4

### Pregunta 4 — **(a) oficial**

Solución oficial:[^15]

- **(a)** `r = 1011110`, o sea `a4 a3 a2 p3 a1 p2 p1 = 1 0 1 1 1 1 0`. Los síndromes son `S0 = 0 ⊕ 1 ⊕ 1 ⊕ 1 = 1`, `S1 = 1 ⊕ 1 ⊕ 0 ⊕ 1 = 1` y `S2 = 1 ⊕ 1 ⊕ 0 ⊕ 1 = 1`. Entonces `S = 111`, que indica en binario la posición del error: hay un error en el bit 7, siendo el bit 1 el de más a la derecha. El mensaje corregido es `0011110` y el dato original era `a4 a3 a2 a1 = 0011`.
- **(b)** La condición para detectar errores es que la cantidad de errores sea menor a la distancia (`e < d`). Dado que Hamming (7,4) tiene distancia 3, es capaz de detectar 2 errores.

[^15]: `solExAC202607.pdf` pág. 7, "Solución Pregunta 4" (`Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2026/`).

## Primer parcial 2026, Pregunta 4

### Pregunta 4 — **(a) oficial**

Solución oficial:[^16]

- **(a) Distancia 3.** En el código de Hamming (7,4) cada uno de los bits del mensaje original forma parte del cálculo de al menos dos de los bits de paridad que se agregan al mensaje final. Por lo tanto, si se cambia un bit del mensaje original, cambiarán al menos tres bits en el código: el bit que se cambió del mensaje original y al menos dos bits de paridad.
- **(b) Distancia 4.** Si se cambia un bit del mensaje original, por el mismo razonamiento cambian al menos cuatro bits: el bit del mensaje original cambiado, los dos bits de paridad del código Hamming (7,4) y el bit de paridad adicional, ya que al modificarse un número impar de bits el bit de paridad se invierte. Incluso, aunque cambiaran cuatro bits del código Hamming (7,4) (caso en el que se invierte el bit `a4`), la distancia seguiría siendo cuatro porque, al modificarse un número par de bits, no cambia la paridad agregada al final.
- **(c) Detecta hasta 3 errores.** Un código de distancia d puede detectar hasta `d − 1` errores. Al tener el nuevo código distancia cuatro, puede detectar hasta tres errores.

Control: `verif_02.py` calcula por fuerza bruta la distancia mínima de las 16 palabras de Hamming (7,4), que da 3, y la del código con paridad global, que da 4.

[^16]: `solPrimerParcialAC2026.pdf` pág. 6, "Solución Pregunta 4" (`Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2026/`).

# Capítulo 7 · Siglas

> **Figura:** siglas y variables usadas en el cuadernillo.

| Sigla / variable | Significado |
|---|---|
| **bit** | *binary digit*: dígito binario (0 o 1) |
| **BCD** | *Binary Coded Decimal*: decimal codificado en binario (4 bits por dígito) |
| **CRC** | *Cyclic Redundancy Check*: código de redundancia cíclica |
| **ECC** | *Error Correcting Code*: código corrector de errores |
| **SECDED** | *Single Error Correction, Double Error Detection*: corrección de un error y detección de dos |
| **XOR (⊕)** | O exclusivo: da 1 solo cuando sus entradas difieren |
| **d** | Distancia de un código |
| **e** | Cantidad de errores de bit |
| **k** | Cantidad de bits de datos |
| **p** | Cantidad de bits de paridad |
| **a4 a3 a2 a1** | Bits de datos de Hamming (7,4) |
| **p3 p2 p1** | Bits de paridad de Hamming (7,4) |
| **s0, s1, s2** | Bits de verificación; `S = s2 s1 s0` es el síndrome |
| **m4 m3 m2 m1** | Los bits de datos en la letra del Práctico 1 (equivalen a `a4 a3 a2 a1`) |
| **NOTAS02** | `Material_Curso/Temario/02_Codigos_y_errores/Notas_02_Codigos_y_Errores_2026_v4.5.pdf` |
