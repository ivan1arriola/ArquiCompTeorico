---
modulo: "04"
titulo: "Álgebra de Boole"
edicion: "Practicar"
bajada: "Práctica guiada, autoevaluación, ejercicios del Práctico 3 y del Taller 3, y preguntas de parciales y exámenes con su solución."
barras: "si"
---

# Capítulo 1 · Cómo usar este cuadernillo

Este cuadernillo trae solo ejercicios y preguntas reales del curso, con su origen. Las letras van primero y las soluciones al final, separadas, para que se pueda practicar sin verlas. En el examen no se puede usar material ni calculadora, y para aprobar hay que contestar bien al menos un ejercicio entero y dos preguntas.[^1]

## Cómo trabajar

1. Intentar cada ejercicio antes de mirar la ayuda o la solución.
2. Comprobar el resultado antes de ir al capítulo 5. Una igualdad algebraica se controla con la tabla de verdad. Una expresión mínima se controla armando la lista de celdas que cubre cada término y comparándola con los unos de la función: en un mapa de `n` variables, un término con `k` variables fijas cubre `2^(n−k)` celdas.
3. Para recuperar de memoria (capítulo 3): cerrar el módulo, contestar por escrito cada pregunta sin mirar y recién después comparar con la respuesta, anotando qué faltó o qué estaba mal.
4. Practicar de manera intercalada: alternar una demostración algebraica, una minimización con mapas y un ejercicio de compuertas en lugar de agotar un tipo antes de pasar al siguiente.
5. Cada solución dice de qué tipo es: **(a) oficial** (está en un archivo del curso), **(b) OpenFING** (resuelta en video) o **(c) propia verificada** (elaborada para este material y comprobada con `boole.py` y `verif_04.py`).[^2]

## Convenciones de este módulo

- **Complemento.** La letra del Práctico 3 dice "a' representa el complemento de a".[^3] Acá se escribe con apóstrofo y en el PDF se imprime con barra, como en las Notas.
- **Producto y suma.** El producto se escribe sin signo (`ab` es `a·b`) y precede a la suma.[^4]
- **Notación Σ y Π.** `Σ` lista los puntos donde la función vale 1 y `Π` los puntos donde vale 0. El número de cada punto es el valor de las variables leídas como binario, con la primera variable de la letra como bit más significativo.[^5]
- **Mapas.** Las columnas y las filas van en orden de Gray (`00 01 11 10`) y el mapa es circular. Cada figura numera sus celdas con ese valor. Cuando la solución oficial usa una disposición (por ejemplo `ab\cd`), se respeta; si no, se usa la de las Notas (`cd\ab`).[^6]
- **Mínimo.** Es el que tiene menos términos y, a igualdad, menos literales. Cuando hay más de un mínimo, la solución lo dice y da el de la solución oficial; en las propias, el primero que lista la verificación.
- **Agrupar ceros.** Se marcan y se agrupan los ceros; cada rectángulo da una suma y la función es el producto de esas sumas. En las figuras, la leyenda de esos rectángulos se imprime como suma.

## Qué objetivos practica

Los objetivos oficiales de este módulo son estos.[^7]

| Objetivo (nivel) | Dónde se practica |
|---|---|
| Indicar las tablas de verdad de las conectivas booleanas elementales (not, and, or, xor, nand, nor, xnor) y expresar sus tablas de verdad [Recordar] | Sin ejercicio propio en el Práctico 3 ni en el Taller 3: falta material para este objetivo. Lo toca la tabla de verdad del circuito con OR, NOT y XOR del Examen julio 2013, Pregunta 2 |
| Calcular la expresión booleana de un circuito lógico combinatorio en función de sus entradas [Aplicar] | Práctico 3 (2025), Ej. 7; Examen febrero 2024, Pregunta 2; Examen julio 2017, Pregunta 1; Examen julio 2013, Pregunta 2 |
| Describir el método de Karnaugh y fundamentar por qué logra hallar un mínimo en dos niveles [Comprender] | Capítulo 3, preguntas 5 a 8 |
| Aplicar el método de Karnaugh para minimizar funciones booleanas en dos niveles [Aplicar] | Capítulo 2, niveles 1, 2, 4 y 5; Práctico 3 (2025), Ej. 4 a 6 y 14; Taller 3 (2026), Parte A; todos los parciales y exámenes de minimización |

## Qué hay en cada capítulo

> **Figura:** recorrido del cuadernillo, de la ayuda máxima a la práctica sin ayuda.

| Capítulo | Qué contiene |
|---|---|
| 2 · Práctica guiada | Cinco niveles con ayuda decreciente, sobre consignas reales |
| 3 · Autoevaluación | Ocho preguntas teóricas para contestar de memoria |
| 4 · Ejercicios | Solo la letra, agrupada por origen: Práctico 3 (2025), Taller 3 (2026), parciales y exámenes |
| 5 · Soluciones | Todas las soluciones, en el mismo orden que los ejercicios |

[^1]: Instrucciones del Examen de febrero de 2026: "No puede utilizar material ni calculadora" y "Para aprobar debe contestar correctamente al menos un ejercicio entero y dos preguntas" (EX `2026/solExAC202602.pdf`, pág. 1). Abreviaturas de rutas, todas bajo `Material_Curso/` salvo V04 y FIG: Notas = `Temario/04_Algebra_de_Bool/Notas_04_Algebra_de_Boole_2026_v4.4.pdf`; T05 = `Temario/05_Circuitos_Combinatorios/` (ahí están `Practico03.pdf`, Curso 2025, y `taller03.pdf`, Curso 2026); PA = `Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/`; EX = `Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/`; OF = `OpenFING/Practico_2020/`; TE22 = `OpenFING/Teorico_2022/`; TE14 = `OpenFING/Teorico_2014/`; V04 = `Proyecto/Verificaciones/04_Algebra_de_Boole/` y FIG = `PDF/ediciones/04_Algebra_de_Boole/figuras/` (las dos en la raíz del repositorio).
[^2]: Los resultados de las soluciones (c) y las comprobaciones de las soluciones oficiales están en `verif_04_salida.txt` y `verif_04_items_salida.txt` (V04); las transcripciones de las letras y de las soluciones oficiales, con las erratas, están en `items_04.md` (V04). El mínimo en dos niveles se calcula con `minimos` de `boole.py` (V04): primero menos términos y, a igualdad, menos literales.
[^3]: `Practico03.pdf`, pág. 1, "Notas" (T05): "a’ representa el complemento de a". Las Notas escriben el complemento con una barra encima. En este cuadernillo se escribe con apóstrofo en el texto y se imprime con barra encima.
[^4]: Notas, pág. 5: "En general notaremos a·b como ab, además la operación “·” tendrá mayor precedencia que la operación “+”".
[^5]: Notas, pág. 8, sec. 4.8: "indicar sólo los puntos en los cuales F vale 1 o sólo los puntos en los cuales vale 0 (representaciones Σ y Π respectivamente)". El ejemplo de la tabla de la pág. 8 es `f(a, b, c) = Σ(1, 4, 5, 7)` o `f(a, b, c) = Π(0, 2, 3, 6)`.
[^6]: Notas, pág. 12, sec. 4.10.3: plantillas de 3, 4 y 5 variables y nota "el diagrama es circular (los elementos de cada borde son adyacentes con los del borde simétrico)"; nota al pie 1, código de Gray.
[^7]: `ObjetivosdeaprendizajeArquitectura2026.pdf`, pág. 2 (`General/`), bloque "Álgebra de Boole y Circuitos Combinatorios [Familiaridad]". Los demás objetivos del bloque (C bit a bit, decodificador, multiplexor, ROM) son del módulo 05.


# Capítulo 2 · Práctica guiada

La idea es retirar las ayudas de a poco:

- **Nivel 1:** se ve cada paso con su razón.
- **Nivel 2:** se completa lo que falta.
- **Nivel 3:** hay solo pistas.
- **Nivel 4:** hay una pista por consigna.
- **Nivel 5:** se resuelve una consigna sola.

En cada nivel conviene intentar antes de mirar la ayuda y comprobar el resultado antes de ir al capítulo 5.

> **Figura:** escalera de ayudas de la práctica guiada, con la consigna real de cada nivel.

| Nivel | Ayuda | Consigna real (origen) | Solución completa (capítulo 5) |
|---|---|---|---|
| 1 | Resuelto completo, con el porqué de cada paso | Parcial 2024, Pregunta 2 | Parcial 2024, Pregunta 2 |
| 2 | Parcialmente resuelto: primeros pasos y pistas | Examen julio 2020, Pregunta 3 | Examen julio 2020, Pregunta 3 |
| 3 | Solo pistas | Práctico 3 (2025), Ej. 2 a) | Práctico 3 (2025), Ej. 2 |
| 4 | Una pista por consigna | Examen febrero 2025, Pregunta 4 | Examen febrero 2025, Pregunta 4 |
| 5 | Sin ayuda, con una pista mínima | Examen febrero 2026, Pregunta 1 | Examen febrero 2026, Pregunta 1 |

## Nivel 1 · Resuelto completo: Parcial 2024, Pregunta 2

> **Origen:** Parcial 2024, Pregunta 2 · PA `2024/solPrimerParcialAC2024.pdf`, pág. 1 (letra) y págs. 3–4 (solución oficial)

Consigna: dada la función `f(a, b, c) = ab + a'bc'`: a) dar la expresión booleana como suma de productos canónicos; b) dar la expresión mínima en dos niveles, aplicando Karnaugh; c) dar la expresión mínima en dos niveles, aplicando Karnaugh, pero agrupando ceros (producto de sumas).[^8]

Primero la idea. Una función se puede escribir de muchas maneras. La forma canónica es la larga: un producto por cada fila de la tabla de verdad donde la función vale 1, y cada producto nombra todas las variables.[^9] Para minimizar, el mapa de Karnaugh acomoda las filas de modo que las vecinas se puedan juntar con la propiedad `g·f + g'·f = f`, y cada rectángulo de unos pasa a ser un término.[^10] Agrupar ceros es lo mismo, pero sobre los ceros de la función, y da un producto de sumas.[^11]

**Parte a) Suma de productos canónicos.** Un producto canónico de tres variables tiene `a`, `b` y `c`. El término `ab` no tiene `c`, así que se lo completa multiplicando por `c + c'`, que vale 1 (axioma 6) y no cambia nada (axioma 3b); después se distribuye (axioma 5b). El término `a'bc'` ya es canónico.

> **Figura:** de los dos términos de `f` a sus productos canónicos.

| Término de `f` | Variable que falta | Se multiplica por 1 | Productos canónicos que salen |
|---|---|---|---|
| `ab` | `c` | `ab(c + c')` | `abc'` y `abc` |
| `a'bc'` | ninguna | no hace falta | `a'bc'` |

```bool
f = a'bc' + abc' + abc
```

La tabla de verdad confirma qué filas valen 1 y qué término las hace valer 1.

> **Figura:** tabla de verdad de `f`.

| Fila | a b c | f | Término que la hace valer 1 |
|---|---|---|---|
| 0 | 0 0 0 | 0 | |
| 1 | 0 0 1 | 0 | |
| 2 | 0 1 0 | 1 | `a'bc'` |
| 3 | 0 1 1 | 0 | |
| 4 | 1 0 0 | 0 | |
| 5 | 1 0 1 | 0 | |
| 6 | 1 1 0 | 1 | `ab` |
| 7 | 1 1 1 | 1 | `ab` |

Entonces `f = Σ(2, 6, 7)`: los mismos tres productos del resultado.

**Parte b) Mínimo en suma de productos con Karnaugh.** Se marca un 1 en cada celda donde `f` vale 1: las celdas 2, 6 y 7.

<!-- ilustracion: karnaugh vars=abc filas=c cols=ab m=2,6,7 g=ab;bc' -->

> **Figura:** mapa de `f` con sus dos rectángulos, agrupando unos

| c\ab | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 0 |  | 1 | 1 |  |
| 1 |  |  | 1 |  |


> **Paso a paso:** de los unos a la expresión mínima
>
> 1. Marcá los unos en las celdas 2, 6 y 7.
> 2. Las celdas 6 y 7 son vecinas (cambia `c`; `a = 1` y `b = 1` no cambian). El rectángulo da el término `ab`.
> 3. La celda 2 queda sin cubrir. Es vecina de la 6: las columnas `01` y `11` son adyacentes, y cambia `a`. No cambian `b = 1` ni `c = 0`: el término es `bc'`.
> 4. La celda 6 queda en los dos rectángulos: un uno puede estar en más de un rectángulo.
> 5. Sumá los términos: `f = ab + bc'`.

> **Control:** `ab` cubre las celdas 6 y 7, y `bc'` cubre las celdas 2 y 6. La unión es {2, 6, 7}, los unos de `f`. La verificación del módulo confirma que es el único mínimo.

**Parte c) Mínimo agrupando ceros.** Ahora se marcan los ceros de `f`: las celdas 0, 1, 3, 4 y 5, que son las que no están en la lista de unos. La regla de las sumas canónicas es la dual de la de los productos: la variable aparece simple si en el rectángulo vale 0 y complementada si vale 1.

<!-- ilustracion: karnaugh vars=abc filas=c cols=ab m=2,6,7 g=b';a'c ceros -->

> **Figura:** mapa de `f` con sus dos rectángulos, agrupando ceros

| c\ab | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 0 | 0 |  |  | 0 |
| 1 | 0 | 0 |  | 0 |


> **Paso a paso:** de los ceros a la expresión mínima en producto de sumas
>
> 1. Marcá los ceros en las celdas 0, 1, 3, 4 y 5.
> 2. El rectángulo de 4 celdas (0, 1, 4 y 5) tiene `b = 0` en todas. La suma correspondiente es `(b)`, con `b` simple porque vale 0.
> 3. Queda la celda 3. Con la 1 forma un rectángulo de 2 celdas: `a = 0` y `c = 1`. La suma es `(a + c')`: `a` simple porque vale 0 y `c` complementada porque vale 1.
> 4. La función es el producto de las sumas: `f = b(a + c')`.

Por qué funciona: los rectángulos de ceros describen dónde `f'` vale 1. Ahí `f' = b' + a'c`, y complementando con De Morgan sale la función.[^12]

```bool
f' = b' + a'c
f = (b' + a'c)' = b(a'c)' = b(a + c')
```

> **Control:** `b(a + c') = ab + bc'`, o sea la misma función de la parte b). Con las dos formas se comprueba que son equivalentes.

La solución oficial da lo mismo en las tres partes: a) `f = a'bc' + abc' + abc`, b) `f = ab + bc'` y c) `f = b(a + c')`.[^13] Solución completa en el capítulo 5, Parcial 2024, Pregunta 2.

## Nivel 2 · Parcialmente resuelto: Examen julio 2020, Pregunta 3

> **Origen:** Examen julio 2020, Pregunta 3 · EX `2020/solExAC202007.pdf`, pág. 1

Consigna: utilice el método de Karnaugh para minimizar la función de 4 variables definida por la expresión `f(a, b, c, d) = a'bc' + a'c + abcd + bc'`.[^14]

La función viene dada como expresión y no como tabla, así que el primer paso es averiguar qué celdas cubre cada término. Un término con `k` variables fijas cubre `2^(4−k)` celdas: las variables que no aparecen quedan libres. Este primer paso ya está hecho.

> **Figura:** celdas que cubre cada término de `f`.

| Término | Variables fijas | Variables libres | Celdas que cubre |
|---|---|---|---|
| `a'bc'` | `a = 0`, `b = 1`, `c = 0` | `d` | 4, 5 |
| `a'c` | `a = 0`, `c = 1` | `b`, `d` | 2, 3, 6, 7 |
| `abcd` | las cuatro | ninguna | 15 |
| `bc'` | `b = 1`, `c = 0` | `a`, `d` | 4, 5, 12, 13 |

La unión de las cuatro filas son los unos de `f`: 2, 3, 4, 5, 6, 7, 12, 13 y 15. En el mapa se usa la disposición `ab\cd` de la solución oficial.

<!-- ilustracion: karnaugh vars=abcd filas=ab cols=cd m=2,3,4,5,6,7,12,13,15 -->

> **Figura:** mapa de `f` con sus unos, sin rectángulos (para completar)

| ab\cd | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 |  |  | 1 | 1 |
| 01 | 1 | 1 | 1 | 1 |
| 11 | 1 | 1 | 1 |  |
| 10 |  |  |  |  |


Falta agrupar. El primer rectángulo ya está puesto; completá los otros dos.

> **Figura:** rectángulos para completar.

| Rectángulo | Celdas | Variables que no cambian | Término |
|---|---|---|---|
| 1 | 2, 3, 6, 7 | `a = 0` y `c = 1` | `a'c` |
| 2 | | | |
| 3 | | | |

Pistas:

- El segundo rectángulo también tiene 4 celdas y está en las filas `ab = 01` y `ab = 11`, en las columnas de la izquierda del mapa.
- La celda 15 es vecina de la 7 y de la 13. Mirá si junto con la 5 forman un cuadrado de 4 celdas.
- Con esos dos rectángulos más el primero ya quedan cubiertos todos los unos. Escribí `f` como suma de los tres términos.

Solución: capítulo 5, Examen julio 2020, Pregunta 3.

## Nivel 3 · Solo pistas: Práctico 3 (2025), Ej. 2 a)

> **Origen:** Práctico 3 (2025), Ej. 2 a) · `T05/Practico03.pdf`, pág. 1

Consigna: demostrar la siguiente propiedad del álgebra de Boole utilizando axiomas y teoremas: `ab' + a'b + a'b' = a' + b'`.[^15]

Pistas:

- Se parte del lado izquierdo y se lo transforma, un paso por vez, hasta llegar al derecho. Cada paso lleva el nombre del axioma o de la propiedad que lo justifica.
- Dos de los tres términos tienen en común el factor `a'`. La distributiva (axioma 5b), leída de derecha a izquierda, los junta.
- Lo que queda entre paréntesis vale algo que dice el axioma 6; después cierra el neutro del producto (axioma 3b).
- Te queda una suma de dos términos. En la pág. 5 de las Notas hay una propiedad de la forma `x + x'y = x + y`: pensá qué hay que poner en lugar de `x` y de `y`, y recordá que el complemento de un complemento es la variable.

Solución: capítulo 5, Práctico 3 (2025), Ej. 2.

## Nivel 4 · Una pista por consigna: Examen febrero 2025, Pregunta 4

> **Origen:** Examen febrero 2025, Pregunta 4 · EX `2025/solExAC202502.pdf`, pág. 1

Consigna: minimice utilizando Karnaugh la función de 4 variables `Σ(0, 1, 2, 7, 8, 9, 10, 13, 14, 15)`.[^16]

Pista: pasá los diez números a binario de 4 bits para ubicarlos en el mapa `cd\ab`. Hay dos rectángulos de 4 celdas que usan el borde circular del mapa, uno de ellos con las cuatro esquinas. Después cubrí lo que quede con rectángulos lo más grandes posible; si tu cobertura final no coincide con la oficial, revisá si es otro mínimo antes de dar por malo tu resultado.

Solución: capítulo 5, Examen febrero 2025, Pregunta 4.

## Nivel 5 · Práctica autónoma con pista mínima: Examen febrero 2026, Pregunta 1

> **Origen:** Examen febrero 2026, Pregunta 1 · EX `2026/solExAC202602.pdf`, pág. 1

Consigna: escriba la tabla de verdad y minimice utilizando Karnaugh la siguiente expresión booleana de cinco variables: `f(a, b, c, d, e) = (ab' + d)(a'e' + c) + c'e + c'ad + cad'e`.[^17]

Pista: antes del mapa hay que pasar la expresión a una tabla de 32 filas. Con 5 variables se usan dos mapas, uno para `a = 0` y otro para `a = 1`.

Solución: capítulo 5, Examen febrero 2026, Pregunta 1.

[^8]: PA `2024/solPrimerParcialAC2024.pdf`, pág. 1 (letra). Resultados comprobados en `verif_04_items_salida.txt` (V04): "f = ab + a'bc' vale 1 en 2, 6, 7", "a) a'bc' + abc' + abc", "b) mínimo en suma de productos: ab + bc' es mínimo" y "c) b(a + c') = ab + bc'".
[^9]: Notas, pág. 9, sec. 4.8.3: "producto canónico de n variables" es el producto de todas ellas, cada una "una y sólo una vez, en forma simple o complementada"; la función se expresa como suma de los productos canónicos de los puntos donde vale 1.
[^10]: Notas, págs. 11–13, secs. 4.10.2 y 4.10.3. Propiedad 3 de la pág. 11: "g·f + g'·f = f" (con la barra sobre `g`).
[^11]: Notas, pág. 10, sec. 4.8.4: "existe un método dual del anterior: el producto de sumas canónicas" con los puntos en los que la función vale 0.
[^12]: Notas, pág. 5, "Ley de De Morgan": `(a + b)' = a'b'` y `(ab)' = a' + b'`; y "Complemento de complemento": `a'' = a`. La suma `b' + a'c` se complementa como `(b' + a'c)' = b·(a'c)'`.
[^13]: Solución oficial: PA `2024/solPrimerParcialAC2024.pdf`, págs. 3–4 (transcripta en `items_04.md`, V04).
[^14]: EX `2020/solExAC202007.pdf`, pág. 1 (letra). Los unos de la tabla oficial (págs. 3–4) están comprobados en `verif_04_items_salida.txt`: "unos: 2,3,4,5,6,7,12,13,15 (tabla oficial)".
[^15]: `Practico03.pdf` (Curso 2025), pág. 1, Ejercicio 2: "Demostrar las siguientes propiedades del álgebra de Boole utilizando axiomas y teoremas". Los axiomas y las propiedades están en las Notas, págs. 2–5. La igualdad está comprobada con la tabla de verdad en `verif_04_salida.txt`: "Ej. 2 a: ab'+a'b+a'b' = a'+b'".
[^16]: EX `2025/solExAC202502.pdf`, pág. 1 (letra) y pág. 4 (solución, mapa `cd\ab`).
[^17]: EX `2026/solExAC202602.pdf`, pág. 1 (letra; los complementos están leídos de la imagen de la página y escritos con apóstrofo). El resultado oficial está en las págs. 3–4.


# Capítulo 3 · Autoevaluación

Contestá por escrito, sin mirar el módulo. Después compará con la respuesta del capítulo 5. Si una no sale, volvé al capítulo de Aprender que se indica y repetila más tarde.

## Pregunta 1

> **Origen:** Práctico 3 (2025), preguntas teóricas, inciso (a) · `T05/Practico03.pdf`, pág. 1

¿Qué es una compuerta básica?

Solución: capítulo 5, Práctico 3 (2025), pregunta teórica (a). Repasar el capítulo 4 de Aprender.

## Pregunta 2

> **Origen:** Práctico 3 (2025), preguntas teóricas, inciso (b) · `T05/Practico03.pdf`, pág. 1

Para una función de n variables, ¿cuántas filas tiene su tabla de verdad?

Solución: capítulo 5, Práctico 3 (2025), pregunta teórica (b). Repasar el capítulo 5 de Aprender.

## Pregunta 3

> **Origen:** Práctico 3 (2025), preguntas teóricas, inciso (c) · `T05/Practico03.pdf`, pág. 1

¿Qué es un conjunto de operadores lógicamente completos?

Solución: capítulo 5, Práctico 3 (2025), pregunta teórica (c). Repasar el capítulo 7 de Aprender.

## Pregunta 4

> **Origen:** Práctico 3 (2025), preguntas teóricas, inciso (d) · `T05/Practico03.pdf`, pág. 1

¿Existe alguna relación entre las representaciones Σ y Π, y la suma de productos canónicos y el producto de sumas canónicas de la función representada?

Solución: capítulo 5, Práctico 3 (2025), pregunta teórica (d). Repasar el capítulo 6 de Aprender.

## Pregunta 5

> **Origen:** Práctico 3 (2025), preguntas teóricas, inciso (e) · `T05/Practico03.pdf`, pág. 1

¿Es verdadera la siguiente afirmación? "El método de Karnaugh asegura que la función resultante tiene una cantidad mínima de compuertas básicas". Justifique.

Solución: capítulo 5, Práctico 3 (2025), pregunta teórica (e). Repasar el capítulo 9 de Aprender.

## Pregunta 6

> **Origen:** Taller 3 (2026), Parte A, Ejercicio 2 (a) · `T05/taller03.pdf`, pág. 1

Discuta una forma de simplificación análoga a Karnaugh, pero agrupando ceros: ¿qué criterio se propone para la formulación de la función resultante, considerando que se está aplicando la agrupación de ceros?

Solución: capítulo 5, Taller 3 (2026), Parte A, Ej. 2. Repasar el capítulo 9 de Aprender.

## Pregunta 7

> **Origen:** Examen julio 2019, Pregunta 2 a) · EX `2019/solExAC201907.pdf`, pág. 1. La misma pregunta, con otras palabras, está en el Examen julio 2013, Pregunta 2 · EX `2013/solExAC220130729.pdf`, pág. 1.

Explique para qué se utilizan los diagramas de Karnaugh en la construcción de circuitos. (En 2013: ¿cuál es el propósito de utilizar los diagramas de Karnaugh en la construcción de circuitos?)

Solución: capítulo 5, Examen julio 2019, Pregunta 2. La respuesta oficial de 2013 está en el capítulo 5, Examen julio 2013, Pregunta 2. Repasar el capítulo 9 de Aprender.

## Pregunta 8

> **Origen:** Parcial 2011, Pregunta 2 · PA `solParcial2011.pdf`, pág. 1

Describa el método de Karnaugh y ejemplifique minimizando la función mayoría de tres variables.

Solución: capítulo 5, Parcial 2011, Pregunta 2. Repasar el capítulo 9 de Aprender.




# Capítulo 4 · Ejercicios

Solo las letras. Cada una indica su origen exacto. Las soluciones están en el capítulo 5, en el mismo orden. Los ejercicios con la marca "(en OpenFING)" tienen su solución resuelta en video.

Las estrellas indican la dificultad:

- ★ un solo método o una sola propiedad;
- ★★ varios pasos, o una cobertura con rectángulos que se superponen;
- ★★★ razonamiento con circuitos, con 5 variables o con más de un mínimo posible.

**La dificultad es una estimación de este material**: no figura en las fuentes.

## Práctico 3 (2025)

Las preguntas teóricas (a) a (e) están en el capítulo 3 (preguntas 1 a 5). Los ejercicios 8, 9 y 11 a 13 del Práctico 3 son del módulo 05 (decodificadores, multiplexores, ROM y comparadores) y no están en este cuadernillo.

### Ejercicio 1 ★★

> **Origen:** Práctico 3 (2025), Ej. 1 · pág. 1

Dificultad: a) ★, b) ★, c) ★★, d) ★★, e) ★★.

Demostrar las siguientes propiedades del álgebra de Boole utilizando axiomas y teoremas:[^18]

- a) `a + 1 = 1`
- b) `a·0 = 0`
- c) `a + a·b = a`
- d) `a·(a + b) = a`
- e) `a + a'·b = a + b`

Solución: capítulo 5, Práctico 3 (2025), Ej. 1.

### Ejercicio 2 ★★★

> **Origen:** Práctico 3 (2025), Ej. 2 · pág. 1

Dificultad: a) ★★ (el ítem a) es el nivel 3 del capítulo 2), b) ★★★.

Demostrar las siguientes propiedades del álgebra de Boole utilizando axiomas y teoremas:[^19]

- a) `a·b' + a'·b + a'·b' = a' + b'`
- b) `(a + b' + a·b)·(a·b + b·c' + a'·c) = a·b + a'·b'·c`

Solución: capítulo 5, Práctico 3 (2025), Ej. 2.

### Ejercicio 3 ★★

> **Origen:** Práctico 3 (2025), Ej. 3 · pág. 1

Dificultad: a) ★, b) ★, c) ★★.

Exprese las siguientes funciones booleanas como suma de productos canónicos:[^20]

- a) `f(x, y, z) = Σ(1, 4, 5, 6)`
- b) `g(w, x, y, z) = Σ(0, 1, 4, 6, 8, 9, 12, 14)`
- c) `h(a, b, c) = Π(2, 3, 6, 7)`

Solución: capítulo 5, Práctico 3 (2025), Ej. 3.

### Ejercicio 4 ★★ (en OpenFING)

> **Origen:** Práctico 3 (2025), Ej. 4 · pág. 2 · video en `OF 2020_practico_03_ej04_ej07_ej11.md`

Dificultad: a) ★★, b) ★★, c) ★★.

Simplificar las siguientes expresiones booleanas utilizando mapas de Karnaugh:[^21]

- a) `ab'(a + b')c' + b`
- b) `a + b + (a' + b + c)'`
- c) `bc + da + c + dc(ab + dc)`

> **Ojo:** el video es de la edición 2020 del práctico. En esa letra, el ítem c) no tenía el término `dc(ab + dc)`; el que se pide acá es el de la letra 2025.[^22]

Solución: capítulo 5, Práctico 3 (2025), Ej. 4.

### Ejercicio 5 ★★★

> **Origen:** Práctico 3 (2025), Ej. 5 · pág. 2

A un corredor de seguros se le dan las siguientes instrucciones: se debe extender una póliza 22 toda vez que el solicitante sea una mujer casada de más de 25 años, un hombre casado de menos de 25 años que nunca ha solicitado una póliza 19, una mujer menor de 25 años, un hombre casado poseedor de una póliza 19, o un hombre casado de más de 25 años que no tiene póliza 19.[^23]

Utilizando las siguientes variables booleanas:

- `w` para indicar posesión de la póliza 19,
- `x` para indicar que el solicitante es casado,
- `y` para indicar que el solicitante es hombre,
- `z` para indicar que el solicitante es menor de 25 años.

Se pide:

- Construir la tabla de especificación para los casos en que debe extenderse una póliza 22. Reducir la expresión que se obtenga.
- Escribir las instrucciones al corredor de seguros de la forma más sencilla posible.

Solución: capítulo 5, Práctico 3 (2025), Ej. 5.

### Ejercicio 6 ★★

> **Origen:** Práctico 3 (2025), Ej. 6 · pág. 2

Mostrar con un ejemplo que el mínimo en dos niveles no es único. Sugerencia: utilizar mapas de Karnaugh.[^24]

Solución: capítulo 5, Práctico 3 (2025), Ej. 6.

### Ejercicio 7 ★★ (en OpenFING)

> **Origen:** Práctico 3 (2025), Ej. 7 · pág. 2 · video en `OF 2020_practico_03_ej04_ej07_ej11.md`

Probar que los dos circuitos en la figura siguiente implementan la misma función lógica:[^25]

![Dos circuitos con entradas a, b, c y d: el de la izquierda con compuertas NAND y un NOT en la entrada c; el de la derecha con AND, un NOT en la entrada b, una compuerta NOR de tres entradas y un NOT de salida](../ediciones/04_Algebra_de_Boole/figuras/practico3_ej7.png)

Solución: capítulo 5, Práctico 3 (2025), Ej. 7.

### Ejercicio 10 ★

> **Origen:** Práctico 3 (2025), Ej. 10 · pág. 2

Dificultad: a) ★, b) ★★.

- a) Construir una compuerta AND utilizando compuertas NAND.
- b) Construir una compuerta OR con compuertas NAND.[^26]

Solución: capítulo 5, Práctico 3 (2025), Ej. 10.

### Ejercicio 14 ★★★

> **Origen:** Práctico 3 (2025), Ej. 14 · pág. 3

Dificultad: a) ★★, b) ★★★, c) ★★★, d) ★★★, e) ★★★.

Minimice las siguientes funciones de 5 variables utilizando el método de Karnaugh.[^27]

- a) `f(a, b, c, d, e) = Σ(0, 1, 4, 5, 16, 17, 20, 21)`
- b) `f(a, b, c, d, e) = Σ(4, 7, 10, 11, 15, 18, 22, 23, 25, 26, 27, 29, 30, 31)`
- c) `f(a, b, c, d, e) = Π(0, 2, 5, 7, 8, 10, 13, 24, 26, 29, 31)`
- d) `f(a, b, c, d, e) = Σ(0, 1, 3, 5, 10, 11, 14, 15, 16, 17, 18, 19, 21, 26, 27, 30, 31)`
- e) `f(a, b, c, d, e) = Σ(2, 3, 4, 5, 6, 8, 9, 12, 13, 14, 15, 18, 19, 22, 25, 27, 31)`

> **Ojo:** en el ítem c) la lista `Π` son los ceros de la función. Hay que pasar a los unos antes de armar el mapa, como en el Ej. 3 c).

Solución: capítulo 5, Práctico 3 (2025), Ej. 14.

## Taller 3 (2026)

De este taller solo la Parte A es de este módulo; la Parte B (circuitos combinatorios) es del módulo 05.

### Ejercicio 1 ★

> **Origen:** Taller 3 (2026), Parte A, Ejercicio 1 · `T05/taller03.pdf`, pág. 1

Indique el diagrama de Karnaugh correspondiente a la función `f(x, y, z) = x + z'`.[^28]

Solución: capítulo 5, Taller 3 (2026), Parte A, Ej. 1.

### Ejercicio 2 ★★★

> **Origen:** Taller 3 (2026), Parte A, Ejercicio 2 · pág. 1

Dificultad: (a) ★★ (es la pregunta 6 del capítulo 3), (b) ★★★.

Discuta una forma de simplificación análoga a Karnaugh, pero agrupando ceros.[^29]

- (a) ¿Qué criterio se propone para la formulación de la función resultante, considerando que se está aplicando la agrupación de ceros?
- (b) Verifique la correctitud de los criterios, aplicando ambos métodos (agrupando ceros y agrupando unos) para simplificar la función `f(x, y, z, w) = Π(6, 7, 14, 15)`, donde `Π` indica los términos para los cuales la función vale 0.

Solución: capítulo 5, Taller 3 (2026), Parte A, Ej. 2.

### Ejercicio 3 ★★★

> **Origen:** Taller 3 (2026), Parte A, Ejercicio 3 · pág. 1

Simplifique la función `f(x, y, z, w, t) = Σ(0, 2, 4, 6, 9, 11, 13, 15, 17, 21, 25, 27, 29, 30, 31)`, donde `Σ` indica los términos para los cuales la función vale 1.[^30]

Solución: capítulo 5, Taller 3 (2026), Parte A, Ej. 3.

## Parciales y exámenes

Los ítems de más abajo salen de los archivos de parciales y exámenes con solución oficial, del más reciente al más antiguo. Los que ya están en los capítulos 2 y 3 no se repiten: Parcial 2024, Pregunta 2; Examen julio 2020, Pregunta 3; Examen febrero 2025, Pregunta 4; Examen febrero 2026, Pregunta 1; Parcial 2011, Pregunta 2; y el inciso a) del Examen julio 2019, Pregunta 2. La lista sale de la búsqueda registrada en `items_04.md` (V04) y no se afirma que sea exhaustiva; los ítems con multiplexores, decodificadores, ROM o flip-flops son de otros módulos.

### Examen julio 2026, Pregunta 1 ★★★

> **Origen:** Examen julio 2026, Pregunta 1 · EX `2026/solExAC202607.pdf`, pág. 1

Dificultad: ★★★.

Utilizando mapas de Karnaugh, diseñe un circuito combinatorio que reciba como entrada un número de 5 bits en representación binaria y devuelva si el número es primo (1) o no (0).[^31]

Solución: capítulo 5, Examen julio 2026, Pregunta 1.

### Examen julio 2025, Pregunta 3 ★★

> **Origen:** Examen julio 2025, Pregunta 3 · EX `2025/solExAC202507.pdf`, pág. 1

Dificultad: ★★.

Construir las compuertas AND, OR y NOT únicamente con compuertas NAND.[^32]

Solución: capítulo 5, Examen julio 2025, Pregunta 3.

### Examen febrero 2024, Pregunta 2 ★★★

> **Origen:** Examen febrero 2024, Pregunta 2 · EX `2024/solExAC202402.pdf`, pág. 1

Dificultad: ★★★.

Calcule una expresión booleana mínima en dos niveles usando solamente compuertas OR, AND y NOT para la salida S dada por el siguiente circuito:[^33]

![Circuito con entradas a, b y c y salida S, hecho con compuertas NAND, NOR, AND, OR y un NOT](../ediciones/04_Algebra_de_Boole/figuras/examen_2024_02_preg2.png)

Solución: capítulo 5, Examen febrero 2024, Pregunta 2.

### Examen julio 2023, Pregunta 4 ★★

> **Origen:** Examen julio 2023, Pregunta 4 · EX `2023/solExAC202307.pdf`, pág. 2

Dificultad: ★★.

Escriba una expresión booleana de cuatro variables, que contenga ocho términos canónicos y que no sea minimizable.[^34]

Solución: capítulo 5, Examen julio 2023, Pregunta 4.

### Examen diciembre 2022, Pregunta 4 ★★

> **Origen:** Examen diciembre 2022, Pregunta 4 · EX `2022/solExAC202212.pdf`, pág. 1. La misma letra está en el Examen diciembre 2011, Pregunta 1 · EX `2011/solExArqComp20111223.pdf`, pág. 1.

Dificultad: ★★.

Partiendo de la expresión de suma de productos canónicos de una función booleana, explique por qué la compuerta NAND se considera un conjunto lógicamente completo. Justifique detalladamente.[^35]

Solución: capítulo 5, Examen diciembre 2022, Pregunta 4.

### Examen julio 2019, Pregunta 2 b) ★★

> **Origen:** Examen julio 2019, Pregunta 2 b) · EX `2019/solExAC201907.pdf`, pág. 1. El inciso a) es la pregunta 7 del capítulo 3.

Dificultad: ★★.

Minimice la siguiente función booleana: `f(a, b, c, d) = Σ(0, 1, 2, 4, 5, 6, 8, 10, 11, 12, 14, 15)`.[^36]

Solución: capítulo 5, Examen julio 2019, Pregunta 2.

### Examen julio 2018, Pregunta 1 ★★

> **Origen:** Examen julio 2018, Pregunta 1 · EX `2018/solExAC201807.pdf`, pág. 1

Dificultad: ★★.

Minimice las siguientes expresiones booleanas utilizando mapas de Karnaugh: `f(x, y, w, z) = Σ(0, 2, 6, 7, 10, 12, 14)` y `g(x, y, w, z) = Π(1, 3, 4, 5, 8, 9, 11, 13, 15)`.[^37]

Solución: capítulo 5, Examen julio 2018, Pregunta 1.

### Examen julio 2017, Pregunta 1 ★★

> **Origen:** Examen julio 2017, Pregunta 1 · EX `2017/solExAC201707.pdf`, pág. 1

Dificultad: ★★.

Demuestre que la expresión `f = bc + ab + ab'c + a'bc` y el siguiente circuito representan la misma función booleana.[^38]

![Circuito con entradas a, b y c: tres compuertas AND (a y b, a y c, b y c) cuyas salidas entran a una OR](../ediciones/04_Algebra_de_Boole/figuras/examen_2017_07_preg1.png)

Solución: capítulo 5, Examen julio 2017, Pregunta 1.

### Examen febrero 2017, Pregunta 1 ★

> **Origen:** Examen febrero 2017, Pregunta 1 · EX `2017/solExAC201702.pdf`, pág. 1

Dificultad: ★.

Expresar la función mayoría de tres variables en notación Σ (sigma = suma de productos canónicos) y minimizarla utilizando Karnaugh.[^39]

Solución: capítulo 5, Examen febrero 2017, Pregunta 1.

### Examen julio 2016, Pregunta 3 ★★

> **Origen:** Examen julio 2016, Pregunta 3 · EX `2016/solExAC201607.pdf`, pág. 1

Dificultad: ★★.

Minimice la siguiente expresión booleana utilizando mapas de Karnaugh: `F(A, B, C, D) = Σ(0, 2, 4, 7)`.[^40]

Solución: capítulo 5, Examen julio 2016, Pregunta 3.

### Parcial 2015 ★★

> **Origen:** Parcial 2015 · PA `solParcial2015.pdf`, pág. 1

Dificultad: ★★.

Demuestre que la minimización con mapas Karnaugh no es única.[^41]

Solución: capítulo 5, Parcial 2015.

### Examen julio 2013, Pregunta 2 ★★

> **Origen:** Examen julio 2013, Pregunta 2 · EX `2013/solExAC220130729.pdf`, pág. 1. La primera pregunta (el propósito de los diagramas de Karnaugh) es la pregunta 7 del capítulo 3.

Dificultad: ★★.

¿Cuál es la tabla de verdad para la función implementada por el siguiente circuito?[^42]

![Circuito con entradas A, B y C: A pasa por un NOT y entra con B a una OR; la salida de la OR y C negada entran a una XOR; la salida de esa XOR y A entran a una segunda XOR, que da la salida](../ediciones/04_Algebra_de_Boole/figuras/examen_2013_07_preg2.png)

Solución: capítulo 5, Examen julio 2013, Pregunta 2.

[^18]: `Practico03.pdf` (Curso 2025), pág. 1, Ejercicio 1 (T05).
[^19]: `Practico03.pdf` (Curso 2025), pág. 1, Ejercicio 2 (T05).
[^20]: `Practico03.pdf` (Curso 2025), pág. 1, Ejercicio 3 (T05).
[^21]: `Practico03.pdf` (Curso 2025), pág. 2, Ejercicio 4 "(en OpenFing)" (T05).
[^22]: `items_04.md` (V04), "Práctico 3 (2025), Ej. 4 c) y Ej. 7": "La letra 2025 agrega `dc(ab+dc)`, que no cambia el resultado". El docente lo lee como "BC más DA más C" en el video (`OF 2020_practico_03_ej04_ej07_ej11.md`, bloque `00:10:14 – 00:15:13`).
[^23]: `Practico03.pdf` (Curso 2025), pág. 2, Ejercicio 5 (T05).
[^24]: `Practico03.pdf` (Curso 2025), pág. 2, Ejercicio 6 (T05).
[^25]: `Practico03.pdf` (Curso 2025), pág. 2, Ejercicio 7 "(en OpenFing)" (T05). La figura está recortada de esa página: `practico3_ej7.png` (FIG).
[^26]: `Practico03.pdf` (Curso 2025), pág. 2, Ejercicio 10 (T05).
[^27]: `Practico03.pdf` (Curso 2025), pág. 3, Ejercicio 14 (T05).
[^28]: `taller03.pdf` (Curso 2026), pág. 1, Parte A, Ejercicio 1 (T05). El complemento de `z` está leído de la imagen de la página (en el texto extraído se pierde la barra).
[^29]: `taller03.pdf` (Curso 2026), pág. 1, Parte A, Ejercicio 2 (T05). En el texto extraído se pierden los símbolos Π y Σ; están leídos de la imagen de la página.
[^30]: `taller03.pdf` (Curso 2026), pág. 1, Parte A, Ejercicio 3 (T05).
[^31]: EX `2026/solExAC202607.pdf`, pág. 1 (letra).
[^32]: EX `2025/solExAC202507.pdf`, pág. 1 (letra).
[^33]: EX `2024/solExAC202402.pdf`, pág. 1 (letra). La figura está recortada de esa página: `examen_2024_02_preg2.png` (FIG).
[^34]: EX `2023/solExAC202307.pdf`, pág. 2 (letra).
[^35]: EX `2022/solExAC202212.pdf`, pág. 1 (letra); la de 2011 es la misma según `items_04.md` (V04).
[^36]: EX `2019/solExAC201907.pdf`, pág. 1 (letra; escrita con σ minúscula en el original).
[^37]: EX `2018/solExAC201807.pdf`, pág. 1 (letra).
[^38]: EX `2017/solExAC201707.pdf`, pág. 1 (letra). La figura está recortada de esa página: `examen_2017_07_preg1.png` (FIG).
[^39]: EX `2017/solExAC201702.pdf`, pág. 1 (letra).
[^40]: EX `2016/solExAC201607.pdf`, pág. 1 (letra).
[^41]: PA `solParcial2015.pdf`, pág. 1 (letra).
[^42]: EX `2013/solExAC220130729.pdf`, pág. 1 (letra). La figura está recortada de esa página: `examen_2013_07_preg2.png` (FIG).


# Capítulo 5 · Soluciones

Cada solución lleva su tipo:

- **(a) oficial**: del archivo de solución del curso, con su ruta y su página;
- **(b) OpenFING**: del video de la clase, con archivo, bloque y marca de tiempo;
- **(c) propia verificada**: elaborada y comprobada acá con `boole.py` y `verif_04.py` (los valores salen de `verif_04_salida.txt` y `verif_04_items_salida.txt`).

Cuando una solución oficial tiene un error, se conserva, se señala y se da la corrección. El material de estudiantes no se usó como solución, y tampoco las guías de `Guia_Segundo_Parcial_2026/`.

El orden es el de los capítulos anteriores: primero la práctica guiada (capítulo 2) y la autoevaluación (capítulo 3), después el Práctico 3, el Taller 3 y los parciales y exámenes. La solución del nivel 3 está en el Práctico 3, Ej. 2. Las respuestas de las preguntas 6, 7 y 8 del capítulo 3 están junto a los ejercicios del mismo origen: Taller 3 (2026), Parte A, Ej. 2; Examen julio 2019, Pregunta 2; y, al final, Parcial 2011, Pregunta 2.

En los mapas, el número de cada celda es el valor de las variables leídas como binario, con la primera variable de la letra como bit más significativo.

## Parcial 2024, Pregunta 2

### Partes a), b) y c) — **(a) oficial**

La solución oficial da la tabla de verdad de `f = ab + a'bc'` con unos en `010`, `110` y `111`, y estas tres respuestas:[^43]

| Parte | Pide | Respuesta oficial |
|---|---|---|
| a) | Suma de productos canónicos | `f = a'bc' + abc' + abc` |
| b) | Mínima en dos niveles (unos) | `f = ab + bc'` |
| c) | Mínima en dos niveles agrupando ceros (producto de sumas) | `f = b(a + c')` |

El desarrollo paso a paso, con los mapas de las partes b) y c), está en el capítulo 2, nivel 1.

## Examen julio 2020, Pregunta 3

### Karnaugh de `f(a, b, c, d)` — **(a) oficial**

La solución oficial parte de los unos 2, 3, 4, 5, 6, 7, 12, 13 y 15, arma el mapa `ab\cd` y da `f = bc' + bd + a'c`.[^44]

<!-- ilustracion: karnaugh vars=abcd filas=ab cols=cd m=2,3,4,5,6,7,12,13,15 g=bc';bd;a'c -->

> **Figura:** mapa `ab\cd` de `f` con los tres rectángulos de la solución oficial

| ab\cd | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 |  |  | 1 | 1 |
| 01 | 1 | 1 | 1 | 1 |
| 11 | 1 | 1 | 1 |  |
| 10 |  |  |  |  |


Los tres rectángulos completan la tabla del capítulo 2, nivel 2.

| Rectángulo | Celdas | Variables que no cambian | Término |
|---|---|---|---|
| 1 | 2, 3, 6, 7 | `a = 0` y `c = 1` | `a'c` |
| 2 | 4, 5, 12, 13 | `b = 1` y `c = 0` | `bc'` |
| 3 | 5, 7, 13, 15 | `b = 1` y `d = 1` | `bd` |

> **Control:** la unión de las celdas es {2, 3, 4, 5, 6, 7, 12, 13, 15}, los unos de `f`. Las celdas 5, 7 y 13 están en dos rectángulos cada una: es lo esperable, porque los rectángulos se pueden superponer.

## Examen febrero 2025, Pregunta 4

### Karnaugh de `Σ(0, 1, 2, 7, 8, 9, 10, 13, 14, 15)` — **(a) oficial**

La solución oficial arma la tabla y el mapa `cd\ab` con cinco rectángulos y da `f = b'd' + b'c' + bcd + abd + abc`.[^45]

<!-- ilustracion: karnaugh vars=abcd filas=cd cols=ab m=0,1,2,7,8,9,10,13,14,15 g=b'd';b'c';bcd;abd;abc -->

> **Figura:** mapa `cd\ab` de la función, con los cinco rectángulos de la solución oficial

| cd\ab | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 | 1 |  |  | 1 |
| 01 | 1 |  | 1 | 1 |
| 11 |  | 1 | 1 |  |
| 10 | 1 |  | 1 | 1 |


| Rectángulo | Celdas | Término |
|---|---|---|
| Las cuatro esquinas | 0, 2, 8, 10 | `b'd'` |
| Borde izquierdo | 0, 1, 8, 9 | `b'c'` |
| Pareja | 7, 15 | `bcd` |
| Pareja | 13, 15 | `abd` |
| Pareja | 14, 15 | `abc` |

**Hay más de un mínimo.** La verificación del módulo encuentra cuatro sumas de productos con 5 términos y los mismos literales. Los tres primeros términos (`b'd'`, `b'c'` y `bcd`) son iguales en las cuatro; cambia cómo se cubren las celdas 13 y 14.

| Mínimo | Cubre la celda 13 con | Cubre la celda 14 con |
|---|---|---|
| 1 | `ac'd` | `acd'` |
| 2 | `ac'd` | `abc` |
| 3 | `abd` | `acd'` |
| 4 (el oficial) | `abd` | `abc` |

> **Ojo:** si tu resultado cambia `abd` por `ac'd` o `abc` por `acd'`, no está mal: es otro mínimo. Comprobalo viendo que sigue cubriendo los diez unos.

## Examen febrero 2026, Pregunta 1

### Tabla de verdad y Karnaugh de 5 variables — **(a) oficial**

La solución oficial escribe la tabla de 32 filas y la da por bloques de `abc`, con las columnas `de = 00, 01, 10, 11`.[^46]

> **Figura:** tabla de verdad de `f`, un bloque de `abc` por fila (cada fila reúne cuatro filas de la tabla, una por valor de `de`).

| Bloque `abc` | `de = 00` | `de = 01` | `de = 10` | `de = 11` |
|---|---|---|---|---|
| 000 | 0 | 1 | 1 | 1 |
| 001 | 0 | 0 | 1 | 1 |
| 010 | 0 | 1 | 1 | 1 |
| 011 | 0 | 0 | 1 | 1 |
| 100 | 0 | 1 | 1 | 1 |
| 101 | 1 | 1 | 1 | 1 |
| 110 | 0 | 1 | 1 | 1 |
| 111 | 0 | 1 | 1 | 1 |

Los unos son 23: 1, 2, 3, 6, 7, 9, 10, 11, 14, 15, 17, 18, 19, 20, 21, 22, 23, 25, 26, 27, 29, 30 y 31. Con ellos, los dos mapas (uno por valor de `a`) y los cuatro rectángulos de la solución oficial:

<!-- ilustracion: karnaugh vars=abcde filas=bc cols=de mapa=a m=1,2,3,6,7,9,10,11,14,15,17,18,19,20,21,22,23,25,26,27,29,30,31 g=d;c'e;ab'c;ae -->

> **Figura:** mapas de `f` (5 variables) con los cuatro rectángulos de la solución oficial

| a = 0: bc\de | 00 | 01 | 11 | 10 | a = 1: bc\de | 00 | 01 | 11 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| 00 |  | 1 | 1 | 1 | 00 |  | 1 | 1 | 1 |
| 01 |  |  | 1 | 1 | 01 | 1 | 1 | 1 | 1 |
| 11 |  |  | 1 | 1 | 11 |  | 1 | 1 | 1 |
| 10 |  | 1 | 1 | 1 | 10 |  | 1 | 1 | 1 |


| Término | Qué celdas cubre | Cuántas |
|---|---|---|
| `d` | todas las que tienen `d = 1`, en los dos mapas | 16 |
| `c'e` | `c = 0` y `e = 1`, en los dos mapas | 8 |
| `ab'c` | `a = 1`, `b = 0`, `c = 1`: las celdas 20, 21, 22 y 23 | 4 |
| `ae` | `a = 1` y `e = 1`: 17, 19, 21, 23, 25, 27, 29 y 31 | 8 |

El resultado es `f = d + c'e + ab'c + ae`.

> **Control:** `ab'c` es el único término que cubre la celda 20 (la única con `d = 0` y `e = 0` que vale 1). Las demás celdas con `d = 0` quedan cubiertas por `c'e` o por `ae`.

## Práctico 3 (2025), pregunta teórica (a)

### Pregunta (a): qué es una compuerta básica — **(c) propia verificada**

Una compuerta básica es un circuito que implementa una de las operaciones básicas del álgebra de Boole: AND, OR y NOT, y también NAND, NOR y XOR. En los esquemas se la dibuja con un símbolo que reemplaza al conjunto de transistores que la forman, de modo que se razona solo con ceros y unos y no con corrientes ni voltajes.

> **El docente:** "Esos circuitos que implementan las operaciones básicas del algebra de Boole se llaman compuertas básicas." — Clase 07 (2014)[^47]

> **El docente:** "Las compuertas lógicas son circuitos electrónicos hechos con transistores. que implementan las operaciones booleanas básicas AND, OR, NOT, EXOR, NAND, NOR y se usan para quedarnos con el comportamiento lógico y olvidarnos del comportamiento electrónico." — Clase 06 (2022)[^48]

Las Notas no definen "compuerta básica": en la pág. 6 muestran que la suma y el producto del álgebra se comportan como llaves en paralelo y en serie, que es el modelo circuital.[^49] Sin solución oficial de esta pregunta en los archivos: la respuesta se arma solo con esas fuentes.

## Práctico 3 (2025), pregunta teórica (b)

### Pregunta (b): filas de la tabla de verdad — **(c) propia verificada**

Una función de `n` variables tiene una tabla de verdad con `2^n` filas. Cada variable toma uno de dos valores, 0 o 1, y la tabla tiene una fila por cada combinación posible de valores de las `n` variables.[^50]

| Variables `n` | Filas `2^n` | Dónde se ve |
|---|---|---|
| 2 | 4 | Notas, pág. 8: "las combinaciones posibles son cuatro" |
| 3 | 8 | tabla de la pág. 8 de las Notas |
| 5 | 32 | tabla oficial del Examen febrero 2026, Pregunta 1 |

Como cada fila puede valer 0 o 1, hay `2^(2^n)` funciones de `n` variables. Para `n = 2` son 16, el número que dan las Notas en la pág. 8.[^51] Sin solución oficial de esta pregunta en los archivos.

## Práctico 3 (2025), pregunta teórica (c)

### Pregunta (c): operadores lógicamente completos — **(c) propia verificada**

Un conjunto de operadores es lógicamente completo si cualquier función booleana puede expresarse con ellos.[^52]

- El teorema de los productos canónicos muestra que toda función es una suma de productos de variables y complementos, así que `+`, `·` y `'` forman un conjunto lógicamente completo.
- Para probar que otro conjunto es completo "alcanza con probar que con ellos se pueden implementar el OR, el AND y el NOT".[^53]
- Ejemplo de las Notas: OR y NOT son completos, porque el AND se construye con De Morgan: `ab = (a' + b')'`.
- El NAND solo ya es completo: se implementan NOT, AND y OR con compuertas NAND (ver el Ej. 10 y el Examen julio 2025, Pregunta 3).

Control: `(a' + b')' = ab` está comprobado en `verif_04_salida.txt` ("AND con OR y NOT").[^54] Sin solución oficial de esta pregunta en los archivos.

## Práctico 3 (2025), pregunta teórica (d)

### Pregunta (d): relación entre Σ, Π y las formas canónicas — **(c) propia verificada**

Sí, es la misma información con otro nombre.

- `Σ` lista los puntos donde la función vale 1. Cada punto da un producto canónico, y la suma de esos productos es la suma de productos canónicos.
- `Π` lista los puntos donde la función vale 0. Cada punto da una suma canónica, y el producto de esas sumas es el producto de sumas canónicas: en la suma, la variable aparece simple si en el punto vale 0 y complementada si vale 1.
- Las dos listas son complementarias: entre las dos reúnen todos los puntos de la tabla, sin repetir ninguno.[^55]

Ejemplos: la función de la pág. 8 de las Notas es `Σ(1, 4, 5, 7)` y también `Π(0, 2, 3, 6)`. Y en el Ej. 3 c), `Π(2, 3, 6, 7) = Σ(0, 1, 4, 5)`.[^56] Sin solución oficial de esta pregunta en los archivos.

## Práctico 3 (2025), pregunta teórica (e)

### Pregunta (e): Karnaugh y la cantidad de compuertas — **(c) propia verificada**

La afirmación es falsa tal como está escrita. Karnaugh asegura que la expresión obtenida es mínima entre las expresiones en dos niveles (suma de productos): la menor cantidad de rectángulos y, con ellos, los términos más cortos. No asegura que el circuito tenga la cantidad mínima de compuertas entre todos los circuitos posibles, porque un circuito con más niveles puede necesitar menos.[^57]

> **El docente:** "En un rato vamos a ver que no siempre el circuito mínimo en dos niveles es mínimo, en el sentido de la cantidad de hardware que utiliza." — Clase 06 (2022)[^58]

El docente lo muestra con el sumador completo de un bit: la versión con XOR tiene tres niveles pero menos hardware que la de dos niveles.

> **El docente:** "este que acabamos de hacer tiene dos XOR de dos entradas, dos AND de dos entradas y un OR de dos entradas." — Clase 08 (2014)[^59]

> **Ojo:** la afirmación sería cierta si dijera "mínima entre los circuitos de dos niveles". La palabra que la vuelve falsa es "mínima" sin ese límite. Sin solución oficial de esta pregunta en los archivos: la respuesta se arma con las Notas y esas dos clases.

## Práctico 3 (2025), Ej. 1

Los pasos usan los axiomas y las propiedades de las Notas: neutros (axioma 3: `a + 0 = a` y `a·1 = a`), conmutativas (axioma 4), distributivas (axioma 5: `a + (b·c) = (a + b)(a + c)` y `a(b + c) = ab + ac`), complemento (axioma 6: `a·a' = 0` y `a + a' = 1`), asociativa, idempotencia (`a + a = a`), neutros cruzados, y las propiedades de la pág. 5.[^60] No hay solución oficial de este ejercicio en los archivos.

### Ej. 1 a) — **(c) propia verificada**

Es la demostración de los neutros cruzados de las Notas.[^61]

| Paso | Expresión | Por |
|---|---|---|
| 1 | `a + 1` | |
| 2 | `a + (a + a')` | axioma 6 (`1 = a + a'`) |
| 3 | `(a + a) + a'` | asociativa |
| 4 | `a + a'` | idempotencia (`a + a = a`) |
| 5 | `1` | axioma 6 |

### Ej. 1 b) — **(c) propia verificada**

Es la dual de a): se cambia `+` por `·` y `0` por `1` en cada paso (dualidad, Notas, pág. 4).

| Paso | Expresión | Por |
|---|---|---|
| 1 | `a·0` | |
| 2 | `a·(a·a')` | axioma 6 (`0 = a·a'`) |
| 3 | `(a·a)·a'` | asociativa |
| 4 | `a·a'` | idempotencia (`a·a = a`) |
| 5 | `0` | axioma 6 |

### Ej. 1 c) — **(c) propia verificada**

| Paso | Expresión | Por |
|---|---|---|
| 1 | `a + a·b` | |
| 2 | `a·1 + a·b` | axioma 3b (`a = a·1`) |
| 3 | `a·(1 + b)` | axioma 5b, leído de derecha a izquierda |
| 4 | `a·(b + 1)` | conmutativa (axioma 4a) |
| 5 | `a·1` | Ej. 1 a) (neutros cruzados: `b + 1 = 1`) |
| 6 | `a` | axioma 3b |

### Ej. 1 d) — **(c) propia verificada**

| Paso | Expresión | Por |
|---|---|---|
| 1 | `a·(a + b)` | |
| 2 | `(a + 0)·(a + b)` | axioma 3a (`a = a + 0`) |
| 3 | `a + 0·b` | axioma 5a, leído de derecha a izquierda |
| 4 | `a + b·0` | conmutativa (axioma 4b) |
| 5 | `a + 0` | Ej. 1 b) (neutros cruzados: `b·0 = 0`) |
| 6 | `a` | axioma 3a |

### Ej. 1 e) — **(c) propia verificada**

| Paso | Expresión | Por |
|---|---|---|
| 1 | `a + a'·b` | |
| 2 | `(a + a')·(a + b)` | axioma 5a, leído de derecha a izquierda |
| 3 | `1·(a + b)` | axioma 6 |
| 4 | `(a + b)·1` | conmutativa (axioma 4b) |
| 5 | `a + b` | axioma 3b |

> **Ojo:** la absorción de c) y d) y la igualdad de e) están enunciadas en la pág. 5 de las Notas sin demostración. El ejercicio pide justamente demostrarlas desde los axiomas, sin citarlas como si ya estuvieran probadas.

## Práctico 3 (2025), Ej. 2

### Ej. 2 a) — **(c) propia verificada**

Es el nivel 3 del capítulo 2. Se parte del lado izquierdo.

| Paso | Expresión | Por |
|---|---|---|
| 1 | `a·b' + a'·b + a'·b'` | |
| 2 | `a·b' + a'·(b + b')` | axioma 5b, leído de derecha a izquierda, en los dos últimos términos |
| 3 | `a·b' + a'·1` | axioma 6 (`b + b' = 1`) |
| 4 | `a·b' + a'` | axioma 3b |
| 5 | `a' + a·b'` | conmutativa (axioma 4a) |
| 6 | `a' + b'` | propiedad `x + x'y = x + y` (Notas, pág. 5) con `x = a'` e `y = b'`; usa `a'' = a` |

Control: la igualdad `a·b' + a'·b + a'·b' = a' + b'` está comprobada con la tabla de verdad en `verif_04_salida.txt`.[^62]

### Ej. 2 b) — **(c) propia verificada**

Se simplifica primero el primer factor y después se distribuye.

| Paso | Expresión | Por |
|---|---|---|
| 1 | `(a + b' + a·b)·(a·b + b·c' + a'·c)` | |
| 2 | `((a + a·b) + b')·(a·b + b·c' + a'·c)` | conmutativa y asociativa de la suma |
| 3 | `(a + b')·(a·b + b·c' + a'·c)` | absorción `a + ab = a` (Notas, pág. 5) |
| 4 | `a·a·b + a·b·c' + a·a'·c + b'·a·b + b'·b·c' + b'·a'·c` | axioma 5b, aplicado varias veces, y conmutativa |
| 5 | `a·b + a·b·c' + 0 + 0 + 0 + a'·b'·c` | `a·a = a` (idempotencia); `a·a' = 0` y `b'·b = 0` (axioma 6) con `x·0 = 0` (neutros cruzados); conmutativa |
| 6 | `a·b + a·b·c' + a'·b'·c` | axioma 3a (`x + 0 = x`) |
| 7 | `a·b + a'·b'·c` | absorción `x + x·y = x` con `x = a·b` e `y = c'` (Notas, pág. 5) |

Control: la igualdad de la letra está comprobada con la tabla de verdad en `verif_04_salida.txt`; los dos lados valen 1 solo en las filas 1, 6 y 7 (con el orden `a b c`).[^63] No hay solución oficial de este ejercicio en los archivos.

## Práctico 3 (2025), Ej. 3

### Ej. 3 a) — **(c) propia verificada**

Cada número de la lista `Σ(1, 4, 5, 6)` se pasa a binario con el orden `x y z`, y cada fila que vale 1 da un producto canónico: la variable simple si vale 1 y complementada si vale 0.[^64]

| Punto | `x y z` | Producto canónico |
|---|---|---|
| 1 | 0 0 1 | `x'y'z` |
| 4 | 1 0 0 | `xy'z'` |
| 5 | 1 0 1 | `xy'z` |
| 6 | 1 1 0 | `xyz'` |

```bool
f = x'y'z + xy'z' + xy'z + xyz'
```

### Ej. 3 b) — **(c) propia verificada**

Con el orden `w x y z`, los ocho puntos de `Σ(0, 1, 4, 6, 8, 9, 12, 14)` dan ocho productos canónicos.[^65]

| Punto | `w x y z` | Producto canónico |
|---|---|---|
| 0 | 0 0 0 0 | `w'x'y'z'` |
| 1 | 0 0 0 1 | `w'x'y'z` |
| 4 | 0 1 0 0 | `w'xy'z'` |
| 6 | 0 1 1 0 | `w'xyz'` |
| 8 | 1 0 0 0 | `wx'y'z'` |
| 9 | 1 0 0 1 | `wx'y'z` |
| 12 | 1 1 0 0 | `wxy'z'` |
| 14 | 1 1 1 0 | `wxyz'` |

### Ej. 3 c) — **(c) propia verificada**

`Π(2, 3, 6, 7)` lista los ceros. Los unos son los demás puntos de la tabla de 3 variables: 0, 1, 4 y 5. Entonces `h = Σ(0, 1, 4, 5)`, y con el orden `a b c`:

```bool
h = a'b'c' + a'b'c + ab'c' + ab'c
```

> **Control:** los cuatro puntos son justo los que tienen `b = 0`, así que `h = b'`. La igualdad `Π(2,3,6,7) = Σ(0,1,4,5)` está comprobada.[^66]

## Práctico 3 (2025), Ej. 4

### Ej. 4 a) — **(c) propia verificada**

Primero se escribe la expresión como suma de productos: `ab'(a + b')c'`. Como `a(a + b') = a` (absorción, Notas, pág. 5), ese término queda `ab'c'`. Entonces `f = ab'c' + b`. Sus unos son la celda 4 (`ab'c' = 100`) y las celdas con `b = 1`: 2, 3, 6 y 7.[^67]

<!-- ilustracion: karnaugh vars=abc filas=c cols=ab m=2,3,4,6,7 g=b;ac' -->

> **Figura:** mapa `c\ab` de la expresión del ítem a)

| c\ab | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 0 |  | 1 | 1 | 1 |
| 1 |  | 1 | 1 |  |


- El rectángulo de 4 celdas (2, 3, 6, 7) tiene `b = 1` y es el término `b`.
- La celda 4 es vecina de la 6 (cambia `b`; `a = 1` y `c = 0` no cambian): término `ac'`.

```bool
f = b + ac'
```

### Ej. 4 b) — **(c) propia verificada**

Por De Morgan para tres variables, `(a' + b + c)' = a·b'·c'`. Entonces `f = a + b + ab'c'`. El término `ab'c'` queda absorbido por `a` (`a + ab'c' = a`), y sobra `a + b`. Los unos son todas las celdas con `a = 1` o con `b = 1`: 2, 3, 4, 5, 6 y 7.[^68]

<!-- ilustracion: karnaugh vars=abc filas=c cols=ab m=2,3,4,5,6,7 g=a;b -->

> **Figura:** mapa `c\ab` de la expresión del ítem b)

| c\ab | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 0 |  | 1 | 1 | 1 |
| 1 |  | 1 | 1 | 1 |


```bool
f = a + b
```

### Ej. 4 c) — **(b) OpenFING**

En el video, el docente lee la expresión como "BC más DA más C", marca los unos en el mapa de 4 variables y concluye `F = AD + C`.[^69] Después lo comprueba con la tabla de verdad.[^70]

<!-- ilustracion: karnaugh vars=abcd filas=cd cols=ab m=2,3,6,7,9,10,11,13,14,15 g=c;ad -->

> **Figura:** mapa `cd\ab` de la expresión del ítem c), con los dos rectángulos

| cd\ab | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 |  |  |  |  |
| 01 |  |  | 1 | 1 |
| 11 | 1 | 1 | 1 | 1 |
| 10 | 1 | 1 | 1 | 1 |


| Término | Celdas que cubre | Variables que no cambian |
|---|---|---|
| `c` | 2, 3, 6, 7, 10, 11, 14, 15 | `c = 1` |
| `ad` | 9, 11, 13, 15 | `a = 1`, `d = 1` |

Verificación con álgebra (propia): `c` absorbe a `bc` (`c + bc = c`) y a `dc(ab + dc)` (que es `abcd + cd`, y los dos tienen `c`), y queda `c + da`.

```bool
bc + da + c + dc(ab + dc) = c + ad
```

> **Control:** la igualdad está comprobada con la tabla de verdad en `verif_04_salida.txt`.[^71]

## Práctico 3 (2025), Ej. 5

### Ej. 5 — **(c) propia verificada**

El orden de las variables es `w x y z`: póliza 19, casado, hombre, menor de 25. La tabla de especificación sale de las cinco cláusulas de la letra. Se lee "más de 25" como "no menor de 25", o sea `z = 0` (interpretación de este material: la letra solo define `z` como "menor de 25 años").[^72]

> **Figura:** tabla de especificación: cláusulas de la letra y puntos que cada una cubre.

| Cláusula de la letra | Condición | Puntos (`w x y z`) |
|---|---|---|
| mujer casada de más de 25 años | `x = 1`, `y = 0`, `z = 0` | 4 (0100) y 12 (1100) |
| hombre casado de menos de 25 años que nunca ha solicitado una póliza 19 | `w = 0`, `x = 1`, `y = 1`, `z = 1` | 7 (0111) |
| mujer menor de 25 años | `y = 0`, `z = 1` | 1 (0001), 5 (0101), 9 (1001) y 13 (1101) |
| hombre casado poseedor de una póliza 19 | `w = 1`, `x = 1`, `y = 1` | 14 (1110) y 15 (1111) |
| hombre casado de más de 25 años que no tiene póliza 19 | `w = 0`, `x = 1`, `y = 1`, `z = 0` | 6 (0110) |

La póliza 22 se extiende en los puntos 1, 4, 5, 6, 7, 9, 12, 13, 14 y 15; en los otros seis (0, 2, 3, 8, 10 y 11) no. O sea `f = Σ(1, 4, 5, 6, 7, 9, 12, 13, 14, 15)`.

<!-- ilustracion: karnaugh vars=wxyz filas=yz cols=wx m=1,4,5,6,7,9,12,13,14,15 g=x;y'z -->

> **Figura:** mapa `yz\wx` de la póliza 22 con los dos rectángulos

| yz\wx | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 |  | 1 | 1 |  |
| 01 | 1 | 1 | 1 | 1 |
| 11 |  | 1 | 1 |  |
| 10 |  | 1 | 1 |  |


- El rectángulo de 8 celdas (4, 5, 6, 7, 12, 13, 14, 15) tiene `x = 1`: el término `x`.
- El rectángulo de 4 celdas (1, 5, 9, 13) tiene `y = 0` y `z = 1`: el término `y'z`.

```bool
f = x + y'z
```

**Instrucción al corredor, en palabras:** extender la póliza 22 a todo solicitante casado y a toda mujer menor de 25 años. Se ve en el mapa: con las cinco cláusulas juntas quedan cubiertos todos los casados (las mujeres casadas menores de 25 entran por la cláusula de la mujer menor de 25) y además las mujeres menores de 25 que no son casadas.

## Práctico 3 (2025), Ej. 6

### Ej. 6 — **(c) propia verificada**

El ejemplo es la función `f4` de las Notas, con unos en las celdas 0, 1, 5, 8, 10, 12 y 14. Tiene dos mínimos con 3 términos y 8 literales cada uno: difieren en cómo se cubre la celda 0, que puede juntarse con la 1 (rectángulo `a'b'c'`) o con la 8 (rectángulo `b'c'd'`).[^73]

<!-- ilustracion: karnaugh vars=abcd filas=cd cols=ab m=0,1,5,8,10,12,14 g=ad';a'b'c';a'c'd -->

> **Figura:** primer mínimo de `f4`: el de las Notas

| cd\ab | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 | 1 |  | 1 | 1 |
| 01 | 1 | 1 |  |  |
| 11 |  |  |  |  |
| 10 |  |  | 1 | 1 |


<!-- ilustracion: karnaugh vars=abcd filas=cd cols=ab m=0,1,5,8,10,12,14 g=ad';b'c'd';a'c'd -->

> **Figura:** segundo mínimo de `f4`: la celda 0 se agrupa con la 8

| cd\ab | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 | 1 |  | 1 | 1 |
| 01 | 1 | 1 |  |  |
| 11 |  |  |  |  |
| 10 |  |  | 1 | 1 |


```bool
f4 = ad' + a'b'c' + a'c'd
f4 = ad' + b'c'd' + a'c'd
```

Las dos expresiones valen 1 en los mismos puntos y tienen la misma cantidad de términos y de literales, así que las dos son mínimas: el mínimo en dos niveles no es único. El Parcial 2015 trae otro ejemplo con solución oficial: ver más abajo, Parcial 2015.

## Práctico 3 (2025), Ej. 7

### Ej. 7 — **(b) OpenFING**

En el video, el docente empieza este ejercicio en el bloque `00:15:14 – 00:20:14` y en el bloque `00:20:16 – 00:25:18` los dos circuitos llegan a `AB + B'D + CD`.[^74] La demostración consiste en calcular la expresión de cada circuito y ver que son iguales.

**Circuito izquierdo.** La salida es un NAND de dos señales: `P = (ab)'` y `Q = ((bc')'·d)'`.

```bool
salida = (P·Q)' = P' + Q'                (De Morgan)
       = ab + (bc')'d                    (P' = ab, Q' = (bc')'d)
       = ab + (b' + c)d                  (De Morgan: (bc')' = b' + c)
       = ab + b'd + cd                   (distributiva)
```

**Circuito derecho.** Las tres AND dan `ab`, `b'd` y `cd`; la NOR las complementa y el NOT final las deja otra vez como estaban.

```bool
salida = ((ab + b'd + cd)')' = ab + b'd + cd
```

Los dos circuitos implementan `ab + b'd + cd`, que es también `ab + d(b' + c)`: la misma función.

> **Control:** las tres expresiones están comprobadas con la tabla de verdad en `verif_04_salida.txt`.[^75]

## Práctico 3 (2025), Ej. 10

### Ej. 10 a) y b) — **(c) propia verificada**

Se escribe `#` para el NAND, como las Notas: `a#b = (ab)'`. Las dos construcciones son las de la pág. 10 de las Notas, y la solución oficial del Examen julio 2025, Pregunta 3, las repite.[^76]

| Parte | Compuerta | Con NAND | Desarrollo |
|---|---|---|---|
| a) | AND | `(a#b)#(a#b)` | `(a#b)#(a#b) = ((ab)'·(ab)')' = ((ab)')' = ab` (idempotencia y `x'' = x`) |
| b) | OR | `(a#a)#(b#b)` | `(a#a)#(b#b) = (a'·b')' = a'' + b'' = a + b` (`a#a = (aa)' = a'`; De Morgan) |

> **Ojo:** en a) la compuerta `a#b` se construye una sola vez y su salida va a las dos entradas del segundo NAND. Un NAND con las dos entradas unidas hace de NOT, y por eso no hace falta un NOT aparte.

## Práctico 3 (2025), Ej. 14

Las cinco funciones son de 5 variables y se resuelven con dos mapas, uno para `a = 0` y otro para `a = 1`, con las filas `bc` y las columnas `de` como en las Notas. Los resultados salen de la verificación del módulo.[^77]

### Ej. 14 a) — **(c) propia verificada**

Los ocho unos ocupan las mismas posiciones en los dos mapas: forman un único rectángulo de 8 celdas con `b = 0` y `d = 0`.

<!-- ilustracion: karnaugh vars=abcde filas=bc cols=de mapa=a m=0,1,4,5,16,17,20,21 g=b'd' -->

> **Figura:** mapas de 5 variables del ítem a), con su único rectángulo

| a = 0: bc\de | 00 | 01 | 11 | 10 | a = 1: bc\de | 00 | 01 | 11 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| 00 | 1 | 1 |  |  | 00 | 1 | 1 |  |  |
| 01 | 1 | 1 |  |  | 01 | 1 | 1 |  |  |
| 11 |  |  |  |  | 11 |  |  |  |  |
| 10 |  |  |  |  | 10 |  |  |  |  |


```bool
f = b'd'
```

Único mínimo.

### Ej. 14 b) — **(c) propia verificada**

<!-- ilustracion: karnaugh vars=abcde filas=bc cols=de mapa=a m=4,7,10,11,15,18,22,23,25,26,27,29,30,31 g=cde;bc'd;a'b'cd'e';ade';abe -->

> **Figura:** mapas del ítem b), con los cinco rectángulos

| a = 0: bc\de | 00 | 01 | 11 | 10 | a = 1: bc\de | 00 | 01 | 11 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| 00 |  |  |  |  | 00 |  |  |  | 1 |
| 01 | 1 |  | 1 |  | 01 |  |  | 1 | 1 |
| 11 |  |  | 1 |  | 11 |  | 1 | 1 | 1 |
| 10 |  |  | 1 | 1 | 10 |  | 1 | 1 | 1 |


```bool
f = cde + bc'd + a'b'cd'e' + ade' + abe
```

Único mínimo, con 5 términos. La celda 4 no tiene ninguna vecina con 1, así que queda sola como el producto canónico `a'b'cd'e'`.

### Ej. 14 c) — **(c) propia verificada**

La letra da `Π(0, 2, 5, 7, 8, 10, 13, 24, 26, 29, 31)`: son los ceros. Los unos son los otros 21 puntos de la tabla de 32: 1, 3, 4, 6, 9, 11, 12, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 25, 27, 28 y 30.

<!-- ilustracion: karnaugh vars=abcde filas=bc cols=de mapa=a m=1,3,4,6,9,11,12,14,15,16,17,18,19,20,21,22,23,25,27,28,30 g=c'e;ce';a'bde;ab' -->

> **Figura:** mapas del ítem c) agrupando unos, con los cuatro rectángulos del primer mínimo

| a = 0: bc\de | 00 | 01 | 11 | 10 | a = 1: bc\de | 00 | 01 | 11 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| 00 |  | 1 | 1 |  | 00 | 1 | 1 | 1 | 1 |
| 01 | 1 |  |  | 1 | 01 | 1 | 1 | 1 | 1 |
| 11 | 1 |  | 1 | 1 | 11 | 1 |  |  | 1 |
| 10 |  | 1 | 1 |  | 10 |  | 1 | 1 |  |


```bool
f = c'e + ce' + a'bde + ab'
```

Hay **dos** mínimos en suma de productos: el segundo cambia `a'bde` por `a'bcd`. La verificación lista también el producto de sumas mínimo (agrupando ceros), que tiene 5 sumas y también tiene dos versiones.

### Ej. 14 d) — **(c) propia verificada**

<!-- ilustracion: karnaugh vars=abcde filas=bc cols=de mapa=a m=0,1,3,5,10,11,14,15,16,17,18,19,21,26,27,30,31 g=c'de;b'd'e;b'c'd';bd;ac'd -->

> **Figura:** mapas del ítem d), con los cinco rectángulos del primer mínimo

| a = 0: bc\de | 00 | 01 | 11 | 10 | a = 1: bc\de | 00 | 01 | 11 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| 00 | 1 | 1 | 1 |  | 00 | 1 | 1 | 1 | 1 |
| 01 |  | 1 |  |  | 01 |  | 1 |  |  |
| 11 |  |  | 1 | 1 | 11 |  |  | 1 | 1 |
| 10 |  |  | 1 | 1 | 10 |  |  | 1 | 1 |


```bool
f = c'de + b'd'e + b'c'd' + bd + ac'd
```

Hay **cuatro** mínimos, todos con 5 términos; se da el primero que lista la verificación.

### Ej. 14 e) — **(c) propia verificada**

<!-- ilustracion: karnaugh vars=abcde filas=bc cols=de mapa=a m=2,3,4,5,6,8,9,12,13,14,15,18,19,22,25,27,31 g=b'de';b'c'd;bc'd'e;a'cd';a'bd';a'bc;abde -->

> **Figura:** mapas del ítem e), con los siete rectángulos del primer mínimo

| a = 0: bc\de | 00 | 01 | 11 | 10 | a = 1: bc\de | 00 | 01 | 11 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| 00 |  |  | 1 | 1 | 00 |  |  | 1 | 1 |
| 01 | 1 | 1 |  | 1 | 01 |  |  |  | 1 |
| 11 | 1 | 1 | 1 | 1 | 11 |  |  | 1 |  |
| 10 | 1 | 1 |  |  | 10 |  | 1 | 1 |  |


```bool
f = b'de' + b'c'd + bc'd'e + a'cd' + a'bd' + a'bc + abde
```

Hay **cuatro** mínimos, todos con 7 términos; se da el primero que lista la verificación.

> **Ojo:** en un ejercicio con varios mínimos, el tuyo puede no coincidir con este y estar bien. Comprobá que cubre los mismos unos y que tiene la misma cantidad de términos y de literales.

## Taller 3 (2026), Parte A, Ej. 1

### Ej. 1 — **(c) propia verificada**

La función `f(x, y, z) = x + z'` vale 1 cuando `x = 1` o cuando `z = 0`. Con el orden `x y z`, los unos están en las celdas 0, 2, 4, 5, 6 y 7; los ceros, en la 1 y la 3.[^78]

<!-- ilustracion: karnaugh vars=xyz filas=z cols=xy m=0,2,4,5,6,7 g=x;z' -->

> **Figura:** diagrama de Karnaugh de `f(x, y, z) = x + z'`, con los rectángulos `x` y `z'`

| z\xy | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 0 | 1 | 1 | 1 | 1 |
| 1 |  |  | 1 | 1 |


- La fila `z = 0` tiene unos en las cuatro columnas: es el rectángulo `z'` (celdas 0, 2, 4 y 6).
- Las columnas `xy = 11` y `xy = 10` (las de `x = 1`) tienen unos en las dos filas: es el rectángulo `x` (celdas 4, 5, 6 y 7).

> **Control:** agrupando ceros, las celdas 1 y 3 forman un rectángulo con `x = 0` y `z = 1`, que da la suma `(x + z')`: la misma función.

## Taller 3 (2026), Parte A, Ej. 2

### Ej. 2 a): criterio al agrupar ceros — **(c) propia verificada**

Se marcan los ceros de la función y se los agrupa con las mismas reglas que los unos: rectángulos de 2, 4, 8… celdas, lo más grandes posible y la menor cantidad. Cada rectángulo da una **suma** de las variables que no cambian en él, y la función es el **producto** de esas sumas. En cada suma, la variable aparece simple si en el rectángulo vale 0 y complementada si vale 1.[^79]

Por qué: los rectángulos de ceros describen dónde `f` vale 0, o sea dónde `f'` vale 1. Escribiendo `f'` como suma de productos y complementando con De Morgan se obtiene el producto de sumas. Es lo que se hizo en el capítulo 2, nivel 1, parte c), y lo que da la solución oficial del Parcial 2024, Pregunta 2 c): `f = b(a + c')`.[^80]

### Ej. 2 b): comprobar con `Π(6, 7, 14, 15)` — **(c) propia verificada**

Con el orden `x y z w`, los ceros son las celdas 6 (0110), 7 (0111), 14 (1110) y 15 (1111). Los unos son las otras 12 celdas.

**Agrupando unos.** Hay dos rectángulos de 8 celdas: `y = 0` (celdas 0, 1, 2, 3, 8, 9, 10 y 11) y `z = 0` (celdas 0, 1, 4, 5, 8, 9, 12 y 13). Juntos cubren las 12 celdas con 1.

<!-- ilustracion: karnaugh vars=xyzw filas=zw cols=xy m=0,1,2,3,4,5,8,9,10,11,12,13 g=y';z' -->

> **Figura:** mapa `zw\xy` de `f`, agrupando unos

| zw\xy | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 | 1 | 1 | 1 | 1 |
| 01 | 1 | 1 | 1 | 1 |
| 11 | 1 |  |  | 1 |
| 10 | 1 |  |  | 1 |


**Agrupando ceros.** Las cuatro celdas con 0 forman un único rectángulo, con `y = 1` y `z = 1`. La suma es `(y' + z')`: cada variable aparece complementada porque en el rectángulo vale 1.

<!-- ilustracion: karnaugh vars=xyzw filas=zw cols=xy m=0,1,2,3,4,5,8,9,10,11,12,13 g=yz ceros -->

> **Figura:** mapa `zw\xy` de `f`, agrupando ceros

| zw\xy | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 |  |  |  |  |
| 01 |  |  |  |  |
| 11 |  | 0 | 0 |  |
| 10 |  | 0 | 0 |  |


```bool
agrupando unos:  f = y' + z'
agrupando ceros: f = (y' + z')
```

Los dos métodos dan la misma función, y es lo que pedía verificar el inciso b): el criterio de las sumas con la variable simple si vale 0 y complementada si vale 1 es correcto.[^81]

## Taller 3 (2026), Parte A, Ej. 3

### Ej. 3 — **(c) propia verificada**

La función tiene 15 unos de 32 y la letra la da en orden `x y z w t`. Se usan dos mapas, uno por valor de `x`, con las filas `yz` y las columnas `wt`.

<!-- ilustracion: karnaugh vars=xyzwt filas=yz cols=wt mapa=x m=0,2,4,6,9,11,13,15,17,21,25,27,29,30,31 g=yt;x'y't';xw't;xyzw -->

> **Figura:** mapas de 5 variables de la función del ejercicio 3, con los cuatro rectángulos

| x = 0: yz\wt | 00 | 01 | 11 | 10 | x = 1: yz\wt | 00 | 01 | 11 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| 00 | 1 |  |  | 1 | 00 |  | 1 |  |  |
| 01 | 1 |  |  | 1 | 01 |  | 1 |  |  |
| 11 |  | 1 | 1 |  | 11 |  | 1 | 1 | 1 |
| 10 |  | 1 | 1 |  | 10 |  | 1 | 1 |  |


| Término | Celdas que cubre | Variables que no cambian |
|---|---|---|
| `yt` | 9, 11, 13, 15, 25, 27, 29, 31 | `y = 1`, `t = 1` (en los dos mapas) |
| `x'y't'` | 0, 2, 4, 6 | `x = 0`, `y = 0`, `t = 0` |
| `xw't` | 17, 21, 25, 29 | `x = 1`, `w = 0`, `t = 1` |
| `xyzw` | 30, 31 | `x = 1`, `y = 1`, `z = 1`, `w = 1` |

```bool
f = yt + x'y't' + xw't + xyzw
```

Único mínimo, con 4 términos.[^82]

> **Ojo:** las celdas 25, 29 y 31 están cada una en dos rectángulos. Hay que mirar los dos mapas: `yt` ocupa las mismas posiciones en ambos (`x` cambia y se elimina), mientras que `xw't` y `xyzw` están solo en el mapa de `x = 1`.

## Examen julio 2026, Pregunta 1

### Detector de números primos de 5 bits — **(a) oficial**

La solución oficial parte de los primos que se pueden escribir con 5 bits: "Los números primos representables en 5 bits son 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31". Con ellos arma la tabla de verdad en las variables `abcde` (con `a` como bit más significativo), los mapas para `a = 0` y `a = 1`, y la expresión mínima.[^83]

<!-- ilustracion: karnaugh vars=abcde filas=bc cols=de mapa=a m=2,3,5,7,11,13,17,19,23,29,31 g=b'de;ab'c'e;abce;a'c'de;a'cd'e;a'b'c'd -->

> **Figura:** mapas de `f` (es primo), con los seis rectángulos de la solución oficial

| a = 0: bc\de | 00 | 01 | 11 | 10 | a = 1: bc\de | 00 | 01 | 11 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| 00 |  |  | 1 | 1 | 00 |  | 1 | 1 |  |
| 01 |  | 1 | 1 |  | 01 |  |  | 1 |  |
| 11 |  | 1 |  |  | 11 |  | 1 | 1 |  |
| 10 |  |  | 1 |  | 10 |  |  |  |  |


```bool
f = b'de + ab'c'e + abce + a'c'de + a'cd'e + a'b'c'd
```

> **Figura:** qué primos cubre cada término.

| Término | Celdas que cubre | Primos que cubre |
|---|---|---|
| `b'de` | 3, 7, 19, 23 | 3, 7, 19, 23 |
| `ab'c'e` | 17, 19 | 17, 19 |
| `abce` | 29, 31 | 29, 31 |
| `a'c'de` | 3, 11 | 3, 11 |
| `a'cd'e` | 5, 13 | 5, 13 |
| `a'b'c'd` | 2, 3 | 2, 3 |

El circuito de la solución oficial tiene seis AND (una por término) y una OR que las junta. Es el mismo mapa y la misma expresión que el ejemplo de 5 variables de las Notas, pág. 14.

> **Control:** la unión de las celdas de la tabla es {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31}, que son los once primos de 5 bits. Los números 0 y 1 no son primos, así que la función vale 0 ahí.[^84]

## Examen julio 2025, Pregunta 3

### Compuertas AND, OR y NOT solo con NAND — **(a) oficial**

La solución oficial escribe `#` para el NAND y desarrolla las tres compuertas:[^85]

| Compuerta | Con NAND | Desarrollo oficial |
|---|---|---|
| NOT | `a#a` | `a#a = (a·a)' = a'` |
| AND | `(a#b)#(a#b)` | `(a#b)#(a#b) = (a#b)' = ((a·b)')' = a·b` |
| OR | `(a#a)#(b#b)` | `(a#a)#(b#b) = ((a#a)·(b#b))' = (a#a)' + (b#b)' = a·a + b·b` y el último paso del original dice `= a·b` |

> **Error de la solución oficial:** en el OR, el último paso del original dice `= a.b`. Debe decir `= a + b`: por idempotencia, `a·a + b·b = a + b`. La figura de la misma solución está rotulada `a + b`, así que es un error de tipeo en la cuenta.

En palabras: el NOT es un NAND con las dos entradas unidas; el AND es un NAND seguido de un NOT hecho con otro NAND; el OR niega cada entrada con un NAND y las junta con otro NAND (De Morgan).

## Examen febrero 2024, Pregunta 2

### Expresión mínima de un circuito — **(a) oficial**

La solución oficial arma la tabla de verdad del circuito y encuentra que `S` vale 1 en las ocho filas. Concluye que "la expresión booleana mínima en dos niveles no incluye conectivas binarias y es f(a,b,c)=1".[^86]

La clave es la rama de abajo del circuito, `NAND(NOR(a, b), AND(b, c))`. Se desarrolla con De Morgan:

```bool
((a + b)'·bc)' = (a + b)'' + (bc)'     (De Morgan)
               = a + b + b' + c'        (a'' = a; De Morgan)
               = 1                       (b + b' = 1, y x + 1 = 1)
```

Como una de las dos entradas de la OR final vale siempre 1, `S = (lo que sea) + 1 = 1`.

> **Error de la solución oficial:** la solución justifica el último paso con "neutro del OR". En las Notas el neutro de la suma es el 0 (axioma 3a). Lo que se usa es `b + b' = 1` (axioma 6) y después `x + 1 = 1` (neutros cruzados, pág. 4). El resultado es correcto; solo el nombre de la propiedad está mal.

## Examen julio 2023, Pregunta 4

### Una expresión de ocho canónicos que no se minimiza — **(a) oficial**

La solución oficial usa el mapa `xy\zw` con unos en las celdas 0, 3, 5, 6, 9, 10, 12 y 15, dispuestos en damero. En el mapa "no hay agrupamientos de 2 o más celdas posibles", así que la expresión mínima son los ocho canónicos.[^87]

<!-- ilustracion: karnaugh vars=xyzw filas=xy cols=zw m=0,3,5,6,9,10,12,15 -->

> **Figura:** mapa `xy\zw` de la función: ocho unos en damero, sin ningún rectángulo posible

| xy\zw | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 | 1 |  | 1 |  |
| 01 |  | 1 |  | 1 |
| 11 | 1 |  | 1 |  |
| 10 |  | 1 |  | 1 |


```bool
f = x'y'z'w' + x'y'zw + x'yz'w + x'yzw' + xyz'w' + xyzw + xy'z'w + xy'zw'
```

Dos celdas son vecinas si difieren en un solo bit. Los ocho puntos tienen una cantidad par de unos en su binario, así que dos de ellos difieren al menos en dos bits y ninguno es vecino de otro: por eso no se junta nada. Esa observación es de este material (la verificación del módulo la confirma: es la paridad par de 4 bits).[^88]

## Examen diciembre 2022, Pregunta 4

### Por qué NAND es lógicamente completo — **(a) oficial**

Hay dos ideas encadenadas. Primero, la suma de productos canónicos usa solo AND, OR y NOT. Segundo, para probar que un conjunto de operadores es lógicamente completo "alcanza con probar que con ellos se pueden implementar el OR, el AND y el NOT".[^89] La solución oficial muestra que el NAND implementa los tres:[^90]

| Compuerta | Con NAND | Desarrollo oficial |
|---|---|---|
| NOT | `a NAND a` | `NOT(a AND a) = NOT(a)` |
| AND | `NOT(NAND(a, b))` | `NOT(NOT(a AND b)) = a AND b` |
| OR | `NAND(NOT(a), NOT(b))` | `NOT(NOT(a) AND NOT(b)) = a OR b` (De Morgan) |

Entonces cualquier función, escrita como suma de productos canónicos, se puede construir solo con NAND: cada NOT, cada AND y la OR final se reemplazan por la construcción de la tabla.

## Examen julio 2019, Pregunta 2

### Pregunta a): para qué sirven los diagramas de Karnaugh — **(a) oficial**

La solución oficial de 2019 dice: "Los diagramas de Karnaugh se utilizan para minimizar expresiones lógicas mediante un método sistemático. En la construcción de circuitos es una herramienta utilizada, ya que al modelar circuitos con funciones lógicas es posible minimizarlas para construir un circuito equivalente (que ante las mismas entradas presente las mismas salidas), lo cual permite ahorrar compuertas para su construcción."[^91]

> **Ojo:** la respuesta dice "ahorrar compuertas" y "mínimos en dos niveles", no "la cantidad mínima de compuertas": es la distinción de la pregunta 5 de este capítulo.

### Pregunta b): minimizar `Σ(0, 1, 2, 4, 5, 6, 8, 10, 11, 12, 14, 15)` — **(a) oficial**

La solución oficial arma la tabla de 16 filas y el mapa `ab\cd` y da `F = a'c' + ac + d'`.[^92]

<!-- ilustracion: karnaugh vars=abcd filas=ab cols=cd m=0,1,2,4,5,6,8,10,11,12,14,15 g=a'c';ac;d' -->

> **Figura:** mapa `ab\cd` de `F` con los tres rectángulos de la solución oficial

| ab\cd | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 | 1 | 1 |  | 1 |
| 01 | 1 | 1 |  | 1 |
| 11 | 1 |  | 1 | 1 |
| 10 | 1 |  | 1 | 1 |


| Término | Celdas que cubre | Variables que no cambian |
|---|---|---|
| `a'c'` | 0, 1, 4, 5 | `a = 0`, `c = 0` |
| `ac` | 10, 11, 14, 15 | `a = 1`, `c = 1` |
| `d'` | 0, 2, 4, 6, 8, 10, 12, 14 | `d = 0` |

## Examen julio 2018, Pregunta 1

### Minimizar `f = Σ(0, 2, 6, 7, 10, 12, 14)` y `g = Π(1, 3, 4, 5, 8, 9, 11, 13, 15)` — **(a) oficial**

La solución oficial da `f = wz' + x'y'z' + xyz' + x'yw` y observa que `g = f`: los ceros de `g` son justo los puntos donde `f` vale 0.[^93]

El orden de las variables es `x y w z`, el de la letra. Los puntos de `Π` de `g` son los ceros; los unos de `g` son los otros siete: 0, 2, 6, 7, 10, 12 y 14, que son los de `f`.

<!-- ilustracion: karnaugh vars=xywz filas=wz cols=xy m=0,2,6,7,10,12,14 g=wz';x'y'z';xyz';x'yw -->

> **Figura:** mapa `wz\xy` de `f` (y de `g`), con los cuatro rectángulos de la solución oficial

| wz\xy | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 | 1 |  | 1 |  |
| 01 |  |  |  |  |
| 11 |  | 1 |  |  |
| 10 | 1 | 1 | 1 | 1 |


| Término | Celdas que cubre | Variables que no cambian |
|---|---|---|
| `wz'` | 2, 6, 10, 14 | `w = 1`, `z = 0` |
| `x'y'z'` | 0, 2 | `x = 0`, `y = 0`, `z = 0` |
| `xyz'` | 12, 14 | `x = 1`, `y = 1`, `z = 0` |
| `x'yw` | 6, 7 | `x = 0`, `y = 1`, `w = 1` |

## Examen julio 2017, Pregunta 1

### Una expresión y un circuito son la misma función — **(a) oficial**

La solución oficial identifica el circuito como `g = ab + bc + ac` (tres AND y una OR) y muestra que las tablas de verdad de `f` y de `g` son iguales: las dos valen 1 en `011`, `101`, `110` y `111`.[^94]

> **Figura:** tabla de verdad de `f` y de `g`, con los términos que valen 1 en cada fila.

| Fila | a b c | Términos de `f` que valen 1 | Términos de `g` que valen 1 | f | g |
|---|---|---|---|---|---|
| 0 | 0 0 0 | | | 0 | 0 |
| 1 | 0 0 1 | | | 0 | 0 |
| 2 | 0 1 0 | | | 0 | 0 |
| 3 | 0 1 1 | `bc`, `a'bc` | `bc` | 1 | 1 |
| 4 | 1 0 0 | | | 0 | 0 |
| 5 | 1 0 1 | `ab'c` | `ac` | 1 | 1 |
| 6 | 1 1 0 | `ab` | `ab` | 1 | 1 |
| 7 | 1 1 1 | `bc`, `ab` | `ab`, `bc`, `ac` | 1 | 1 |

Las dos columnas de resultado coinciden en las ocho filas: es la misma función.

## Examen febrero 2017, Pregunta 1

### Función mayoría de tres variables — **(a) oficial**

La solución oficial escribe la mayoría como `M = Σ(3, 5, 6, 7)`, dibuja el mapa y da `M = ab + ac + bc`.[^95]

La mayoría vale 1 cuando al menos dos de las tres entradas valen 1: las filas `011`, `101`, `110` y `111`.

<!-- ilustracion: karnaugh vars=abc filas=c cols=ab m=3,5,6,7 g=ab;ac;bc -->

> **Figura:** mapa `c\ab` de la mayoría con sus tres rectángulos

| c\ab | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 0 |  |  | 1 |  |
| 1 |  | 1 | 1 | 1 |


| Término | Celdas que cubre | Variables que no cambian |
|---|---|---|
| `ab` | 6, 7 | `a = 1`, `b = 1` |
| `ac` | 5, 7 | `a = 1`, `c = 1` |
| `bc` | 3, 7 | `b = 1`, `c = 1` |

La celda 7 está en los tres rectángulos. El mismo resultado es el del Parcial 2011, Pregunta 2.

## Examen julio 2016, Pregunta 3

### Karnaugh de `F = Σ(0, 2, 4, 7)` — **(a) oficial**

La solución oficial arma la tabla y el mapa `ab\cd` y da `F = a'c'd' + a'b'd' + a'bcd`. La letra usa mayúsculas (`A`, `B`, `C`, `D`); acá se escriben en minúscula como en la solución.[^96]

<!-- ilustracion: karnaugh vars=abcd filas=ab cols=cd m=0,2,4,7 g=a'c'd';a'b'd';a'bcd -->

> **Figura:** mapa `ab\cd` de `F` con los tres rectángulos de la solución oficial

| ab\cd | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 | 1 |  |  | 1 |
| 01 | 1 |  | 1 |  |
| 11 |  |  |  |  |
| 10 |  |  |  |  |


| Término | Celdas que cubre | Variables que no cambian |
|---|---|---|
| `a'c'd'` | 0, 4 | `a = 0`, `c = 0`, `d = 0` |
| `a'b'd'` | 0, 2 | `a = 0`, `b = 0`, `d = 0` |
| `a'bcd` | 7 | las cuatro: la celda 7 queda sola |

## Parcial 2015

### El mínimo de Karnaugh no es único — **(a) oficial**

La solución oficial usa el mapa `a\bc` con unos en las celdas 0, 1, 3, 4 y 7, y dice: "se puede minimizar como f = b'c' + bc + a'b' o como f = b'c' + bc + a'c".[^97]

<!-- ilustracion: karnaugh vars=abc filas=a cols=bc m=0,1,3,4,7 g=b'c';bc;a'b' -->

> **Figura:** primera cobertura del Parcial 2015: `a'b'` junta las celdas 0 y 1

| a\bc | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 0 | 1 | 1 | 1 |  |
| 1 | 1 |  | 1 |  |


<!-- ilustracion: karnaugh vars=abc filas=a cols=bc m=0,1,3,4,7 g=b'c';bc;a'c -->

> **Figura:** segunda cobertura del Parcial 2015: `a'c` junta las celdas 1 y 3

| a\bc | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 0 | 1 | 1 | 1 |  |
| 1 | 1 |  | 1 |  |


```bool
f = b'c' + bc + a'b'
f = b'c' + bc + a'c
```

Los dos rectángulos `b'c'` (celdas 0 y 4) y `bc` (celdas 3 y 7) son iguales en las dos coberturas. Queda sin cubrir la celda 1, y se la puede juntar con la 0 (`a'b'`) o con la 3 (`a'c`). Las dos sumas tienen 3 términos y 6 literales, así que las dos son mínimas: la minimización no es única. Es un ejemplo, con solución oficial, de lo que pide el Práctico 3, Ej. 6.

## Examen julio 2013, Pregunta 2

### Propósito de Karnaugh y tabla de verdad del circuito — **(a) oficial**

**Primera pregunta.** La solución oficial dice: "Los diagramas de Karnaugh permiten expresar en forma mínima una función en dos niveles de compuertas. Se utiliza en el proceso de síntesis de un circuito justamente por su capacidad de lograr circuitos mínimos en dos niveles."[^98]

**Segunda pregunta.** El circuito de la figura calcula `F = ((A' + B) ⊕ C') ⊕ A`. La solución oficial da la tabla con `F = 1` en las filas `001`, `011`, `101` y `110`, o sea `F = Σ(1, 3, 5, 6)` con el orden `A B C`.[^99]

> **Figura:** tabla de verdad de `F`, con las salidas intermedias de las tres compuertas.

| Fila | A B C | `A' + B` | `C'` | `(A' + B) ⊕ C'` | F |
|---|---|---|---|---|---|
| 0 | 0 0 0 | 1 | 1 | 0 | 0 |
| 1 | 0 0 1 | 1 | 0 | 1 | 1 |
| 2 | 0 1 0 | 1 | 1 | 0 | 0 |
| 3 | 0 1 1 | 1 | 0 | 1 | 1 |
| 4 | 1 0 0 | 0 | 1 | 1 | 0 |
| 5 | 1 0 1 | 0 | 0 | 0 | 1 |
| 6 | 1 1 0 | 1 | 1 | 0 | 1 |
| 7 | 1 1 1 | 1 | 0 | 1 | 0 |

La última columna es `F = A ⊕ ((A' + B) ⊕ C')`: la XOR vale 1 cuando sus dos entradas difieren.

## Parcial 2011, Pregunta 2

### Describir Karnaugh y ejemplificar con la mayoría — **(a) oficial**

La solución oficial describe el método así (se transcribe tal cual):[^100]

> "El método de Karnaugh es un método gráfico de simplificación en dos niveles de la expresión algebraica de una función booleana, mediante la aplicación sistemática de la propiedad algebraica f g + f 'g = g. El método parte de la tabla de verdad y consiste en construir un diagrama de forma matricial, donde cada elemento de la matriz corresponde a un producto canónico de las variables de la función. Las variables se distribuyen equilibradamente entre columnas y filas, y las columnas y filas se ordenan de modo que entre dos casilleros adyacentes solo cambie una de las variables en juego. El diagrama se considera circular (los bordes son lógicamente adyacentes). Una vez ubicados en el diagrama todos los "1" de la función [...], se procede a agrupar los 1s en grupos tales que formen un rectángulo que cubra solo casilleros con 1s y que tengan un número de elementos potencia de 2. Estos rectángulos deben elegirse del mayor tamaño posible y se debe cubrir todos los 1s con la menor cantidad de ellos. Luego a cada rectángulo le corresponde un término de la expresión simplificada formado por el AND de las variables que cambian en el rectángulo (directas si las variables valen 1 y negadas si valen 0 en el casillero). Finalmente la expresión simplificada se obtiene por el OR de todos los ANDs."

> **Error de la solución oficial:** el término de cada rectángulo lo forman las variables que **no** cambian en él, no las que cambian. Lo dicen las Notas (pág. 13: "el producto de las variables (simples o complementadas) cuyo valor no cambia en él") y es lo que se hizo en todos los ejemplos de este cuadernillo.[^101]

La parte del ejemplo: la función mayoría de tres variables `M` vale 1 en las filas `011`, `101`, `110` y `111`, o sea `M = Σ(3, 5, 6, 7)`, y la solución oficial da `M = ab + ac + bc`.[^102]

<!-- ilustracion: karnaugh vars=abc filas=c cols=ab m=3,5,6,7 g=ab;ac;bc -->

> **Figura:** mapa `c\ab` de la función mayoría con los tres rectángulos

| c\ab | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 0 |  |  | 1 |  |
| 1 |  | 1 | 1 | 1 |

[^43]: PA `2024/solPrimerParcialAC2024.pdf`, págs. 3–4 (transcripta en `items_04.md`, V04). Comprobada en `verif_04_items_salida.txt`: "a) a'bc' + abc' + abc", "b) mínimo en suma de productos: ab + bc' es mínimo" y "c) b(a + c') = ab + bc'".
[^44]: EX `2020/solExAC202007.pdf`, págs. 3–4 (transcripta en `items_04.md`, V04). Comprobada en `verif_04_items_salida.txt`: "unos: 2,3,4,5,6,7,12,13,15 (tabla oficial)" y "bc' + bd + a'c es mínimo · mínimos: bd + bc' + a'c" (un único mínimo).
[^45]: EX `2025/solExAC202502.pdf`, pág. 4 (transcripta en `items_04.md`, V04). `verif_04_items_salida.txt`: "b'd' + b'c' + bcd + abd + abc es mínimo" con cuatro mínimos listados.
[^46]: EX `2026/solExAC202602.pdf`, págs. 3–4 (transcripta en `items_04.md`, V04). `verif_04_items_salida.txt`: "la tabla oficial (pág. 3) coincide con la letra" y "d + c'e + ab'c + ae es mínimo · mínimos: d + c'e + ae + ab'c" (un único mínimo).
[^47]: Clase 07 (2014) p014 (`01:06:07 – 01:11:06`), `TE14/2014_clase_07_circuitos_combinatorios_1.md`.
[^48]: Clase 06 (2022) p014 (`01:05:37 – 01:10:38`), `TE22/2022_clase_06_circuitos_combinatorios_1.md`. El punto antes de "que" es de la transcripción automática.
[^49]: Notas, pág. 6, sec. 4.6: "la combinación de llaves en paralelo o en serie cumplen las mismas reglas definidas en el modelo aritmético para "+" y "." respectivamente".
[^50]: Notas, pág. 7, sec. 4.8: la tabla de verdad "que indican el resultado de F para cada valor posible de la n-upla", y el conjunto es `{0, 1}` (pág. 3, modelo binario).
[^51]: Notas, pág. 8, sec. 4.8.1: "por ser dos variables las combinaciones posibles son cuatro" y "existen 16 funciones booleanas de dos variables posibles"; comprobado en `verif_04_salida.txt`: "hay 16 funciones de dos variables". El caso general `2^(2^n)` es consecuencia de este material, no está en las Notas.
[^52]: Notas, pág. 10, sec. 4.9: "Un conjunto de operadores se llama lógicamente completo si cualquier función booleana puede expresarse mediante los mismos."
[^53]: Notas, pág. 10, sec. 4.9: "Otra consecuencia es que para probar que un cierto conjunto de operadores es lógicamente completo, alcanza con probar que con ellos se pueden implementar el OR, el AND y el NOT (complemento)."
[^54]: `verif_04_salida.txt` (V04), sección "Notas pág. 10: operadores lógicamente completos": "AND con OR y NOT: (a'+b')' = ab".
[^55]: Notas, pág. 8: "indicar sólo los puntos en los cuales F vale 1 o sólo los puntos en los cuales vale 0 (representaciones Σ y Π respectivamente)"; pág. 9, sec. 4.8.3 (suma de productos canónicos); pág. 10, sec. 4.8.4: "deben considerarse los puntos en los que la función vale 0 y buscar las sumas canónicas asociadas que son aquellas en las que la variable aparece simple si tiene valor 0 y complementada si tiene valor 1".
[^56]: Notas, pág. 8, tabla de `f(a, b, c)`: "f(a, b, c) = Σ(1, 4, 5, 7) o f(a, b, c) = Π(0, 2, 3, 6)", comprobado en `verif_04_salida.txt` ("tabla pág. 8: f = Σ(1,4,5,7)" y "tabla pág. 8: f = Π(0,2,3,6)"). Ej. 3 c): "Π(2,3,6,7) = Σ(0,1,4,5)" en la misma verificación.
[^57]: Notas, pág. 12, sec. 4.10.3: se agrupan los unos en los rectángulos más grandes posibles, "siendo la cantidad total de rectángulos utilizados la menor posible"; pág. 13: "la mínima expresión de la función se obtiene sumando los términos asociados a cada rectángulo". La conclusión sobre "dos niveles" es de la clase: ver las citas siguientes.
[^58]: Clase 06 (2022) p016 (`01:15:44 – 01:20:44`), `TE22/2022_clase_06_circuitos_combinatorios_1.md`.
[^59]: Clase 08 (2014) p009 (`00:41:50 – 00:46:49`), `TE14/2014_clase_08_circuitos_combinatorios_2.md`. Ahí mismo: "Porque hay un requisito en las hipótesis de construcción mínima de Carnot, que es mínimo en dos niveles". La transcripción escribe "Carnot" por Karnaugh.
[^60]: Notas, págs. 2–5: axiomas 3 a 6 (págs. 2–3); dualidad, asociativa, idempotencia y neutros cruzados (pág. 4); complemento de complemento, absorción, `a + a'b = a + b` y De Morgan (pág. 5). Las igualdades de este ejercicio están comprobadas con la tabla de verdad en `verif_04_salida.txt` (V04): "Ej. 1 a: a+1 = 1", "Ej. 1 b: a 0 = 0", "Ej. 1 c: a+ab = a", "Ej. 1 d: a(a+b) = a" y "Ej. 1 e: a+a'b = a+b".
[^61]: Notas, pág. 4, "Neutros cruzados": los pasos son los de la demostración de las Notas.
[^62]: `verif_04_salida.txt` (V04): "Ej. 2 a: ab'+a'b+a'b' = a'+b'". Los pasos usan los axiomas y las propiedades de las Notas, págs. 2–5. No hay solución oficial de este ejercicio en los archivos.
[^63]: `verif_04_salida.txt` (V04): "Ej. 2 b: (a+b'+ab)(ab+bc'+a'c) = ab+a'b'c". Los unos en 1, 6 y 7 (orden `a b c`) se calcularon con `unos` de `boole.py` (V04) al redactar esta solución.
[^64]: Notas, pág. 9, sec. 4.8.3: "la variable aparece simple si en el punto vale 1 o complementada si vale 0". `verif_04_salida.txt` (V04): "Ej. 3 a): f = x'y'z + xy'z' + xy'z + xyz'". No hay solución oficial de este ejercicio en los archivos.
[^65]: `verif_04_salida.txt` (V04): "Ej. 3 b): ocho productos canónicos". Los productos de la tabla se comprobaron con `unos` de `boole.py` (V04) al redactar esta solución: su suma vale 1 exactamente en {0, 1, 4, 6, 8, 9, 12, 14}.
[^66]: `verif_04_salida.txt` (V04): "Ej. 3 c): Π(2,3,6,7) = Σ(0,1,4,5) = a'b'c' + a'b'c + ab'c' + ab'c". No hay solución oficial de este ejercicio en los archivos.
[^67]: `verif_04_salida.txt` (V04): "Ej. 4 a): b + ac' es mínimo · mínimos: b + ac'" (único mínimo). Las celdas se calcularon con `unos` de `boole.py` (V04) al redactar esta solución. No hay solución oficial de este ejercicio en los archivos.
[^68]: `verif_04_salida.txt` (V04): "De Morgan 3 variables: (a+b+c)' = a'b'c'" y "Ej. 4 b): a + b es mínimo · mínimos: b + a" (único mínimo). Las celdas se calcularon con `unos` de `boole.py` (V04) al redactar esta solución. No hay solución oficial de este ejercicio en los archivos.
[^69]: OF `2020_practico_03_ej04_ej07_ej11.md`, bloque `00:10:14 – 00:15:13` (Práctico 3, ejercicio 4 c; práctico de 2020). La letra 2025 agrega el término `dc(ab + dc)`; el resultado no cambia.
[^70]: OF `2020_practico_03_ej04_ej07_ej11.md`, bloque `00:15:14 – 00:20:14`.
[^71]: `verif_04_salida.txt` (V04): "Ej. 4 c): c + ad es mínimo · mínimos: c + ad" (único mínimo) y `items_04.md` (V04): "`bc + da + c + dc(ab+dc) = c + ad` (verif_04)". Las celdas se calcularon con `unos` de `boole.py` (V04) al redactar esta solución.
[^72]: Letra: `Practico03.pdf`, pág. 2, Ejercicio 5 (T05). `verif_04_salida.txt` (V04): "Ej. 5: póliza 22 = Σ(1,4,5,6,7,9,12,13,14,15) con orden w x y z" y "Ej. 5: x + y'z es mínimo · mínimos: y'z + x". No hay solución oficial de este ejercicio en los archivos.
[^73]: `f4` en Notas, pág. 13 (mapa y `f4 = ad' + a'b'c' + a'c'd`). `verif_04_salida.txt` (V04): "f4: ad' + a'b'c' + a'c'd es mínimo · mínimos: b'c'd' + a'c'd + ad' | a'c'd + a'b'c' + ad'" y "Ej. 6: f4 de las Notas tiene dos mínimos (sirve de ejemplo)". La segunda cobertura no figura en las Notas. No hay solución oficial de este ejercicio en los archivos.
[^74]: OF `2020_practico_03_ej04_ej07_ej11.md`, bloques `00:15:14 – 00:20:14` y `00:20:16 – 00:25:18` (Práctico 3, ejercicio 7; práctico de 2020). Lectura de la figura (`items_04.md`, V04): el circuito izquierdo es NAND(NAND(a,b), NAND(NAND(b,c'), d)) y el derecho es NOT(NOR(AND(a,b), AND(b',d), AND(c,d))). Figura de la letra: `practico3_ej7.png` (FIG), recortada de `Practico03.pdf`, pág. 2.
[^75]: `verif_04_salida.txt` (V04): "Ej. 7: circuito izquierdo: (((ab)')((((bc')')d)'))' = ab+b'd+cd", "Ej. 7: circuito derecho: ((ab+b'd+cd)')' = ab+b'd+cd" y "Ej. 7: forma factorizada: ab+d(b'+c) = ab+b'd+cd".
[^76]: Notas, pág. 10, sec. 4.9 (se representa con `#` el NAND). `verif_04_salida.txt` (V04): "NAND: (a#b)#(a#b) = ab" y "NAND: (a#a)#(b#b) = a+b". No hay solución oficial del Práctico 3.
[^77]: `verif_04_salida.txt` (V04), sección "Práctico 3 (2025)": "Ej. 14 a)" a "Ej. 14 e)". Los rectángulos de las figuras se comprobaron con `boole.py` y con el generador de mapas (`Herramientas/pdf/ilustraciones.py`), que rechaza un rectángulo que cubra un 0. No hay solución oficial de este ejercicio en los archivos.
[^78]: Letra: `taller03.pdf` (Curso 2026), pág. 1, Parte A, Ejercicio 1 (T05), con el complemento de `z` leído de la imagen. Comprobado con `unos` y `minimos` de `boole.py` (V04) al redactar esta solución: `x + z'` vale 1 en 0, 2, 4, 5, 6 y 7 y su único mínimo es `x + z'`. Verificado en `verif_04_salida.txt` (V04): "Ej. 1: x + z' vale 1 en 0,2,4,5,6,7". No hay solución oficial del taller en los archivos.
[^79]: Reglas de agrupación: Notas, pág. 12, sec. 4.10.3. Sumas canónicas de los ceros: Notas, pág. 10, sec. 4.8.4: "la variable aparece simple si tiene valor 0 y complementada si tiene valor 1". No hay solución oficial del taller en los archivos.
[^80]: PA `2024/solPrimerParcialAC2024.pdf`, págs. 3–4. Comprobado en `verif_04_items_salida.txt` (V04): "c) agrupando ceros: b(a + c')".
[^81]: `verif_04_salida.txt` (V04): "Ej. 2 b) agrupando unos: y' + z' es mínimo · mínimos: z' + y'" y "Ej. 2 b) agrupando ceros: (y'+z'), igual que y' + z' por De Morgan". No hay solución oficial del taller en los archivos.
[^82]: `verif_04_salida.txt` (V04): "Ej. 3: yt + x'y't' + xw't + xyzw es mínimo · mínimos: yt + x'y't' + xw't + xyzw". Letra: `taller03.pdf`, pág. 1, Parte A, Ejercicio 3 (T05). Las celdas de cada término se calcularon con `unos` de `boole.py` (V04) al redactar esta solución. No hay solución oficial del taller en los archivos.
[^83]: EX `2026/solExAC202607.pdf`, págs. 4–5 (transcripta en `items_04.md`, V04). `verif_04_items_salida.txt`: "primos representables en 5 bits: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31" y "b'de + ab'c'e + abce + a'c'de + a'cd'e + a'b'c'd es mínimo" (único mínimo; es el mapa de 5 variables de las Notas, pág. 14).
[^84]: Las celdas de cada término se calcularon con `unos` de `boole.py` (V04) al redactar esta solución.
[^85]: EX `2025/solExAC202507.pdf`, págs. 4–5 (transcripta en `items_04.md`, V04). Comprobado en `verif_04_items_salida.txt`: "NOT: a#a = a'", "AND: (a#b)#(a#b) = ab", "OR: (a#a)#(b#b) = a+b" y "errata: el último paso escrito '= a.b' es falso; vale a + b". Los circuitos de la figura de la solución, descritos en `items_04.md`.
[^86]: EX `2024/solExAC202402.pdf`, pág. 3 (transcripta en `items_04.md`, V04). Lectura de la figura (`items_04.md`): S = NOR(NOT(NAND(a,b)), NAND(a,c)) + NAND(NOR(a,b), AND(b,c)). Comprobado en `verif_04_items_salida.txt`: "((a+b)'·bc)' = 1 para toda entrada", "De Morgan: (a+b) + (bc)' = a + b + b' + c'" y "S completa (lectura de la figura) = 1".
[^87]: EX `2023/solExAC202307.pdf`, pág. 2 (transcripta en `items_04.md`, V04). `verif_04_items_salida.txt`: "los ocho canónicos son 0,3,5,6,9,10,12,15", "ninguno es vecino de otro: no hay grupos de 2" y "el mínimo son los ocho canónicos".
[^88]: `verif_04_items_salida.txt` (V04): "es la paridad par de 4 bits (observación propia)".
[^89]: Notas, pág. 9, sec. 4.8.3 (teorema de la suma de productos canónicos) y pág. 10, sec. 4.9: "Otra consecuencia es que para probar que un cierto conjunto de operadores es lógicamente completo, alcanza con probar que con ellos se pueden implementar el OR, el AND y el NOT (complemento)."
[^90]: EX `2022/solExAC202212.pdf`, pág. 4 (transcripta en `items_04.md`, V04). La solución de 2011 (EX `2011/solExArqComp20111223.pdf`, págs. 1–2) usa la notación `#` de las Notas. Comprobado en `verif_04_items_salida.txt`: "OR: NOT(NOT a AND NOT b) = a OR b".
[^91]: EX `2019/solExAC201907.pdf`, págs. 4–5, Solución Pregunta 2 a) (el original corta "mismas" con un guion de fin de línea).
[^92]: EX `2019/solExAC201907.pdf`, pág. 5 (transcripta en `items_04.md`, V04; el original escribe `F = a c + ac + d` con las barras perdidas en el texto y leídas de la imagen). `verif_04_items_salida.txt`: "a'c' + ac + d' es mínimo · mínimos: d' + a'c' + ac" (un único mínimo).
[^93]: EX `2018/solExAC201807.pdf`, pág. 4 (transcripta en `items_04.md`, V04). `verif_04_items_salida.txt`: "f (pág. 4): wz' + x'y'z' + xyz' + x'yw es mínimo" (un único mínimo) y "g = Π(1,3,4,5,8,9,11,13,15) vale 1 en los mismos puntos que f: g = f". La disposición del mapa de la figura (`wz\xy`) es de este material: `items_04.md` no registra la de la solución oficial.
[^94]: EX `2017/solExAC201707.pdf`, pág. 4 (transcripta en `items_04.md`, V04). `verif_04_items_salida.txt`: "circuito (figura): AND(a,b), AND(a,c), AND(b,c) y OR: g = ab + ac + bc" y "f = bc + ab + ab'c + a'bc es igual a g = ab + bc + ac". Las columnas por término de la tabla se calcularon con `unos` de `boole.py` (V04) al redactar esta solución.
[^95]: EX `2017/solExAC201702.pdf`, pág. 3 (transcripta en `items_04.md`, V04). `verif_04_items_salida.txt`: "M = Σ(3,5,6,7)" y "ab + ac + bc es mínimo · mínimos: bc + ac + ab" (un único mínimo). La disposición `c\ab` del mapa es la de la solución oficial del Parcial 2011, que pide la misma función; `items_04.md` no registra la del Examen febrero 2017.
[^96]: EX `2016/solExAC201607.pdf`, págs. 3–4 (transcripta en `items_04.md`, V04). `verif_04_items_salida.txt`: "a'c'd' + a'b'd' + a'bcd es mínimo · mínimos: a'c'd' + a'b'd' + a'bcd" (un único mínimo).
[^97]: PA `solParcial2015.pdf`, pág. 1 (transcripta en `items_04.md`, V04). `verif_04_items_salida.txt`: "b'c' + bc + a'b' es mínimo · mínimos: b'c' + bc + a'c | b'c' + bc + a'b'" (dos mínimos).
[^98]: EX `2013/solExAC220130729.pdf`, pág. 2, Solución Pregunta 2.
[^99]: EX `2013/solExAC220130729.pdf`, pág. 2 (transcripta en `items_04.md`, V04). `verif_04_items_salida.txt`: "tabla oficial: F = Σ(1,3,5,6)". Las columnas intermedias de la tabla se calcularon con las operaciones de la expresión al redactar esta solución y su última columna coincide con la tabla oficial.
[^100]: PA `solParcial2011.pdf`, pág. 3, "Respuesta Pregunta 2". Se corrigió "casillleros".
[^101]: Notas, pág. 13: "los cuales son el producto de las variables (simples o complementadas) cuyo valor no cambia en él". La propiedad que cita la solución oficial, `f g + f'g = g`, es la propiedad 3 de las Notas (pág. 11) con los nombres de las funciones intercambiados.
[^102]: PA `solParcial2011.pdf`, pág. 3. `verif_04_items_salida.txt`: "M = Σ(3,5,6,7)" y "ab + ac + bc es mínimo · mínimos: bc + ac + ab".
