---
modulo: "04"
titulo: "Álgebra de Boole"
edicion: "Aprender"
bajada: "Las reglas del álgebra que usan los circuitos digitales: axiomas, propiedades, funciones y tablas de verdad, formas canónicas, operadores lógicamente completos y simplificación con mapas de Karnaugh."
barras: "si"
---

# Capítulo 9 · Mapas de Karnaugh

## Por qué un método gráfico

Simplificar con álgebra funciona, pero depende de la suerte. Las Notas lo muestran con `f2`: aplicando las propiedades en un orden se llega a `ab' + a'c + b'c`, y aplicándolas en otro orden se llega a `a'c + ab'`, que es más corta. La conclusión de las Notas es que el procedimiento algebraico no asegura llegar a un mínimo: depende de qué propiedades se elijan y sobre qué términos.[^1]

Los métodos sistemáticos se apoyan en una sola propiedad, la 3 de las Notas, y la vuelven mecánica. El de Karnaugh es el gráfico.[^2]

```bool
g·f + g'·f = f        (propiedad 3)
```

> **Idea clave:** el mapa de Karnaugh es una tabla de verdad acomodada de manera que las celdas que se pueden juntar con la propiedad 3 quedan una al lado de la otra. Simplificar pasa a ser encontrar rectángulos.

Una advertencia de notación. Las Notas escriben el complemento con una barra encima, y el Práctico 3 con apóstrofo: "a' representa el complemento de a".[^3] En este capítulo se usa la barra, que es la de las Notas. En las letras del Práctico 3 y de los talleres vas a ver el apóstrofo.

## La cuadrícula y el orden de Gray

Cada celda del mapa corresponde a un producto canónico, o sea a una fila de la tabla de verdad. Las celdas se ordenan de modo que al pasar a cualquiera de sus vecinas cambie el valor de una sola variable. Por eso las columnas de las plantillas de las Notas van `00 01 11 10` y no `00 01 10 11`: es el código de Gray, en el que dos valores sucesivos difieren en un solo bit.[^4]

Las Notas dan tres plantillas: 3, 4 y 5 variables. La de 3 variables tiene las columnas `ab` y las filas `c`.

<!-- ilustracion: karnaugh vars=abc filas=c cols=ab m= -->

> **Figura:** plantilla de 3 variables, filas `c` y columnas `ab`

| c\ab | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 0 | | | | |
| 1 | | | | |

La de 4 variables agrega la variable `d` a las filas.

<!-- ilustracion: karnaugh vars=abcd filas=cd cols=ab m= -->

> **Figura:** plantilla de 4 variables, filas `cd` y columnas `ab`

| cd\ab | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 | | | | |
| 01 | | | | |
| 11 | | | | |
| 10 | | | | |

La de 5 variables son dos mapas de 4 variables, uno para `e = 0` y otro para `e = 1`.[^5]

<!-- ilustracion: karnaugh vars=abcde filas=cd cols=ab mapa=e m= -->

> **Figura:** plantilla de 5 variables, dos mapas según el valor de `e`

| e = 0: cd\ab | 00 | 01 | 11 | 10 | e = 1: cd\ab | 00 | 01 | 11 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| 00 | | | | | 00 | | | | |
| 01 | | | | | 01 | | | | |
| 11 | | | | | 11 | | | | |
| 10 | | | | | 10 | | | | |

> **Ojo:** el mapa es circular. Las celdas de un borde son vecinas de las del borde opuesto, así que `00` y `10` son adyacentes aunque estén en puntas distintas del dibujo.[^6]

## Cómo se lee una celda

En los mapas de este capítulo cada celda lleva en la esquina su número. Es el valor de `abcd` leído como un número binario, con `a` como bit más significativo. Es la misma numeración de la notación Σ que usan las Notas para las tablas de verdad, por ejemplo `f = Σ(1,4,5,7)`.[^7]

<!-- ilustracion: karnaugh vars=abcd filas=cd cols=ab m= -->

> **Figura:** número de cada celda en el mapa de 4 variables (`abcd` en binario)

| cd\ab | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 | 0 | 4 | 12 | 8 |
| 01 | 1 | 5 | 13 | 9 |
| 11 | 3 | 7 | 15 | 11 |
| 10 | 2 | 6 | 14 | 10 |

Para ubicar, por ejemplo, la celda 13: `13 = 1101`, o sea `a=1, b=1, c=0, d=1`. La columna `ab = 11` y la fila `cd = 01` se cruzan en ese lugar. En un mapa de 5 variables se usa lo mismo, con `a` como bit más significativo y `e` como menos significativo.

> **Control:** ¿dónde cae la celda 6 de un mapa de 4 variables? Tiene que quedar en la columna `01` y la fila `10`.

## Las reglas para agrupar

Se marca con un 1 cada celda donde la función vale 1 y se agrupan los unos. Las reglas, según las Notas, son estas:[^8]

- Cada rectángulo tiene que tener unos en todas sus celdas.
- La cantidad de celdas de un rectángulo es una potencia de 2: 1, 2, 4, 8, 16.
- Los rectángulos deben ser lo más grandes posible.
- Hay que cubrir todos los unos, con la menor cantidad de rectángulos.
- Un uno puede quedar en más de un rectángulo.

El docente lo resume en el mismo orden en que hay que trabajar: primero los más grandes, después los más chicos, y al final se cuenta cuántos hacen falta.

> **El docente:** "Los rectángulos más grandes y más pequeños. O sea, de más grandes a más pequeños. ¿Y qué cantidad? La mínima." — Clase 06 (2022)[^9]

La última regla de la lista (un uno en más de un rectángulo) no está dicha como regla en esa página de las Notas. Se ve en los ejemplos: en `f3` la celda 5 está en los dos rectángulos.

## Del rectángulo al término

Cada rectángulo se convierte en un producto: el de las variables que no cambian dentro de él, directas si valen 1 y complementadas si valen 0.[^10]

> **El docente:** "Cada rectángulo tiene asociado un término que consiste en las variables que no cambian en el rectángulo, porque las que cambian quedan eliminadas por la regla 3." — Clase 05 (2022)[^11]

Se ve con el primer ejemplo de las Notas, `f3`, que tiene unos en las celdas 0, 1, 4, 5 y 13.

<!-- ilustracion: karnaugh vars=abcd filas=cd cols=ab m=0,1,4,5,13 g=a'c';bc'd -->

> **Figura:** mapa de `f3`, con sus dos rectángulos

| cd\ab | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 | 1 | 1 | | |
| 01 | 1 | 1 | 1 | |
| 11 | | | | |
| 10 | | | | |

> **Paso a paso:** de los unos a la expresión mínima, con `f3`
>
> 1. Marcá un 1 en cada celda donde la función vale 1: 0, 1, 4, 5 y 13.
> 2. Buscá el rectángulo más grande de unos. Hay uno de 4 celdas: 0, 1, 4 y 5.
> 3. En ese rectángulo cambian `b` (columnas 00 y 01) y `d` (filas 00 y 01). No cambian `a` ni `c`: valen 0 en las cuatro celdas. El término es `a'c'`.
> 4. Queda sin cubrir la celda 13. Se agrupa con la 5, que es su vecina: rectángulo de 2 celdas.
> 5. En el rectángulo 5–13 no cambian `b = 1`, `c = 0` y `d = 1`. El término es `bc'd`.
> 6. Sumá los términos: `f3 = a'c' + bc'd`.

En el paso 3, las variables que cambian, `b` y `d`, son las que "quedan eliminadas por la regla 3". Las Notas dan este resultado, y la verificación del módulo confirma que `a'c' + bc'd` es una expresión mínima y que es la única.[^12]

> **Idea clave:** el rectángulo de 4 celdas da el término `a'c'`, con dos variables: se perdieron dos de las cuatro. Un rectángulo de `2ᵏ` celdas elimina `k` variables.

## Un segundo ejemplo: dos mínimos

`f4` tiene unos en las celdas 0, 1, 5, 8, 10, 12 y 14. Con la regla de los rectángulos más grandes salen tres, y las Notas dan `f4 = ad' + a'b'c' + a'c'd`.[^13]

<!-- ilustracion: karnaugh vars=abcd filas=cd cols=ab m=0,1,5,8,10,12,14 g=ad';a'b'c';a'c'd -->

> **Figura:** mapa de `f4` con la solución de las Notas

| cd\ab | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 | 1 | | 1 | 1 |
| 01 | 1 | 1 | | |
| 11 | | | | |
| 10 | | | 1 | 1 |

El rectángulo de 4 celdas `ad'` (celdas 8, 10, 12 y 14) usa el borde del mapa, que es circular: las celdas de la fila `cd = 10` y las de la fila `cd = 00` son vecinas. Los otros dos son de 2 celdas: `a'b'c'` (celdas 0 y 1) y `a'c'd` (celdas 1 y 5).

Pero la celda 0 también se puede agrupar con la 8, que es su vecina por el borde. Eso da otra cobertura, igual de corta.

<!-- ilustracion: karnaugh vars=abcd filas=cd cols=ab m=0,1,5,8,10,12,14 g=ad';b'c'd';a'c'd -->

> **Figura:** el mismo mapa de `f4` con otra cobertura

| cd\ab | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 | 1 | | 1 | 1 |
| 01 | 1 | 1 | | |
| 11 | | | | |
| 10 | | | 1 | 1 |

```bool
f4 = ad' + a'b'c' + a'c'd      (la de las Notas)
f4 = ad' + b'c'd' + a'c'd      (la otra)
```

> **Ojo:** el mínimo en dos niveles no es único. Para `f4` hay dos sumas de productos con tres términos y la misma cantidad de literales, y las Notas muestran una sola.[^14] Si tu resultado no es igual al de la solución, comparalo antes de pensar que está mal: puede ser el otro mínimo. Eso es justo lo que pide el Práctico 3, ejercicio 6: "Mostrar con un ejemplo que el mínimo en dos niveles no es único", con la sugerencia de usar mapas de Karnaugh.[^15]

## Álgebra contra mapa: `f2`

`f2` es la función que en el álgebra dio dos resultados distintos. Escrita como suma de productos canónicos es `a'b'c + ab'c + ab'c' + a'bc`, o sea los unos en 1, 3, 4 y 5.

<!-- ilustracion: karnaugh vars=abc filas=c cols=ab m=1,3,4,5 g=a'c;ab' -->

> **Figura:** mapa de `f2` con los rectángulos `a'c` y `ab'`

| c\ab | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 0 | | | | 1 |
| 1 | 1 | 1 | | 1 |

Los dos rectángulos son `a'c` (celdas 1 y 3) y `ab'` (celdas 4 y 5), y dan `f2 = a'c + ab'`. Coincide con la expresión más reducida del método algebraico.[^16]

El término `b'c` que había aparecido en el álgebra correspondería al rectángulo de las celdas 1 y 5, los dos extremos de la fila `c = 1`, unidos por el borde. Con el mapa se ve que sobra: las otras dos agrupaciones ya cubren todos los unos.[^16]

> **Idea clave:** el álgebra puede dejar términos de más sin que te des cuenta. En el mapa se ve a simple vista: un rectángulo que cubre solo unos ya cubiertos por otros es innecesario.

## Cinco variables

Con 5 variables hay dos mapas. En la figura de las Notas se separan por el valor de `a` y cada uno lleva las filas `bc` y las columnas `de`.[^17] Dos celdas en la misma posición de los dos mapas son vecinas: difieren solo en `a`. Es como si un mapa estuviera apilado sobre el otro.

<!-- ilustracion: karnaugh vars=abcde filas=bc cols=de mapa=a m=2,3,5,7,11,13,17,19,23,29,31 g=b'de;ab'c'e;abce;a'c'de;a'cd'e;a'b'c'd -->

> **Figura:** mapa de 5 variables de las Notas, con sus 6 rectángulos

| a = 0: bc\de | 00 | 01 | 11 | 10 | a = 1: bc\de | 00 | 01 | 11 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| 00 | | | 1 | 1 | 00 | | 1 | 1 | |
| 01 | | 1 | 1 | | 01 | | | 1 | |
| 11 | | 1 | | | 11 | | 1 | 1 | |
| 10 | | | 1 | | 10 | | | | |

Un caso que muestra la adyacencia entre mapas es `b'de`. Cubre las celdas 3 y 7 del mapa `a = 0` y las celdas 19 y 23 del mapa `a = 1`: ocupa las mismas posiciones en los dos, así que `a` cambia y queda eliminada. También se elimina `c`, que cambia entre las filas `bc = 00` y `bc = 01`.

La expresión de las Notas es:

```bool
f = b'de + ab'c'e + abce + a'c'de + a'cd'e + a'b'c'd
```

La verificación del módulo confirma que cubre exactamente los unos del mapa y que es un mínimo: 6 términos y 23 literales, igual que el mínimo calculado.[^18]

> **Ojo:** en 5 variables es fácil olvidarse de mirar el otro mapa. Antes de dar un rectángulo por terminado, fijate si las mismas celdas del otro mapa también tienen unos.

## Por qué da un mínimo en dos niveles

Esto es lo que piden los objetivos del curso: "Describir el método de Karnaugh y fundamentar por qué logra hallar un mínimo en dos niveles" [Comprender].[^19] Las Notas no la escriben como demostración; esta es la explicación de este material, armada con lo que dicen las Notas en las págs. 11 a 13. Son tres pasos encadenados.

1. Dos celdas vecinas difieren en una sola variable, `x`. La propiedad 3 las junta: `g·x + g·x' = g`. La variable `x` desaparece.
2. Un rectángulo de `2ᵏ` celdas se obtiene aplicando eso `k` veces y elimina `k` variables. Cuanto más grande el rectángulo, menos literales tiene su término.
3. Pedir los rectángulos más grandes y la menor cantidad de ellos busca la suma de productos con menos términos y menos literales.

"Dos niveles" quiere decir que una entrada atraviesa a lo sumo dos compuertas: una AND y una OR. Es lo que da una suma de productos.

> **El docente:** "Dos niveles significa... Son las compuertas que cualquier entrada debe recorrer para llegar a incidir en la salida." — Clase 06 (2022)[^20]

Sobre qué es mínimo, el docente es cuidadoso: Karnaugh y Quine-McCluskey encuentran expresiones mínimas en dos niveles, como suma de productos.[^21] Eso no dice nada sobre la cantidad total de compuertas de un circuito.

> **Preguntado en:** Práctico 3, pregunta teórica (e): "¿Es verdadera la siguiente afirmación? 'El método de Karnaugh asegura que la función resultante tiene una cantidad mínima de compuertas básicas'. Justifique."[^22]

> **Control:** ¿qué dice la frase del docente sobre el circuito mínimo en dos niveles y la cantidad de hardware? Usala para armar la justificación de (e).

> **El docente:** "En un rato vamos a ver que no siempre el circuito mínimo en dos niveles es mínimo, en el sentido de la cantidad de hardware que utiliza." — Clase 06 (2022)[^23]

## Agrupar ceros

Las Notas trabajan siempre agrupando unos. El Taller 3 (2026), Parte A, ejercicio 2, pide discutir una forma análoga que agrupe ceros, qué criterio se usa para armar la función resultante, y verificar los criterios con una función dada.[^24] En este capítulo no se desarrolla: la teoría de ese método no está en las Notas. Se trabaja en Practicar.

## Probá vos

> **Probá vos:** Taller 3 (2026), Parte A, ejercicio 1: "Indique el diagrama de Karnaugh correspondiente a la función `f(x, y, z) = x + z`." Usá el orden de variables `x y z`. Solución en Practicar.[^25]

> **Control:** los unos están en las celdas 1, 3, 4, 5, 6 y 7. Solución (c) propia, verificada: la función vale 1 siempre que `x = 1` o `z = 1`, o sea en todas las celdas salvo 0 y 2.

> **Probá vos:** Práctico 3 (2025), ejercicio 14 a): minimizá `f(a, b, c, d, e) = Σ(0, 1, 4, 5, 16, 17, 20, 21)` con Karnaugh. Pista: ubicá los 8 unos en los dos mapas y fijate si ocupan las mismas posiciones. Solución en Practicar.[^26]

> **Control:** un único rectángulo de 8 celdas con `b = 0` y `d = 0`. Solución (c) propia, verificada: `f = b'd'`.

> **Para profundizar:** los ejercicios 14 b) a e) del Práctico 3 son del mismo tipo y llegan hasta 17 minterms. El ejercicio 14 c) está dado como `Π(...)`: pasalo a los unos de la función antes de armar el mapa, como en el ejercicio 3 c).

[^1]: `NOTAS04` pág. 11, sec. 4.10.1 (`Material_Curso/Temario/04_Algebra_de_Bool/Notas_04_Algebra_de_Boole_2026_v4.4.pdf`): "el procedimiento descrito no asegura reducir la expresión a un mínimo". Pasos de `f2` comprobados en `VERIF04` (`Proyecto/Verificaciones/04_Algebra_de_Boole/verif_04_salida.txt`): "f2 paso 1" a "f2 paso 6" y "f2 tiene un único mínimo; b'c sobra (es el consenso)".
[^2]: `NOTAS04` pág. 11, sec. 4.10.2: "Los modelos sistemáticos se basan en la propiedad 3". Propiedad 3 comprobada en `VERIF04`: "propiedad 3: g f+g' f = f".
[^3]: `Practico03.pdf` pág. 1, "Notas" (`Material_Curso/Temario/05_Circuitos_Combinatorios/`): "a’ representa el complemento de a". `NOTAS04`: complemento con barra encima.
[^4]: `NOTAS04` pág. 12, sec. 4.10.3 y nota al pie 1 (código de Gray).
[^5]: `NOTAS04` pág. 12, sec. 4.10.3, plantillas de 3, 4 y 5 variables.
[^6]: `NOTAS04` pág. 12, nota sobre el diagrama circular.
[^7]: `NOTAS04` pág. 8, tabla con `f = Σ(1,4,5,7)`, comprobada en `VERIF04` ("tabla pág. 8"). La correspondencia entre número de celda y `abcd` en binario es la de la notación Σ; la numeración de las figuras la calcula el generador de mapas del repo.
[^8]: `NOTAS04` pág. 12, sec. 4.10.3: rectángulos "con todos 1 en su interior", la cantidad total de rectángulos "la menor posible" y "la cantidad de elementos agrupados debe ser una potencia de 2". La regla de que un uno puede quedar en más de un rectángulo no está dicha en el texto: se ve en los ejemplos de la pág. 13 (celda 5 de `f3`, celda 1 de `f4`).
[^9]: Clase 06 (2022) p018 (`01:25:46 – 01:30:42`), `Material_Curso/OpenFING/Teorico_2022/2022_clase_06_circuitos_combinatorios_1.md`.
[^10]: `NOTAS04` pág. 13: "el producto de las variables (simples o complementadas) cuyo valor no cambia en él".
[^11]: Clase 05 (2022) p024 (`01:56:42 – 02:01:40`), `Material_Curso/OpenFING/Teorico_2022/2022_clase_05_algebra_de_boole.md`.
[^12]: `NOTAS04` pág. 13, ejemplo 1 (`f3 = a'c' + bc'd`). `VERIF04`: "f3: celdas marcadas = {0,1,4,5,13}" y "f3: a'c' + bc'd es mínimo · mínimos: bc'd + a'c'".
[^13]: `NOTAS04` pág. 13, ejemplo 2 (`f4 = ad' + a'b'c' + a'c'd`).
[^14]: `VERIF04`: "f4: ad' + a'b'c' + a'c'd es mínimo · mínimos: b'c'd' + a'c'd + ad' | a'c'd + a'b'c' + ad'". La segunda cobertura no figura en las Notas.
[^15]: `Practico03.pdf` pág. 2, ejercicio 6. Acá se usa `f4` solo como ejemplo de que hay dos mínimos; el ejercicio es del Práctico y su solución está en Practicar, no en este capítulo.
[^16]: `NOTAS04` pág. 11 (`f2 = ab' + a'c + b'c` y luego `f2 = a'c + ab'` como "la expresión más reducida") y pág. 13 (mapa de `f2`; el término `b'c` "corresponde al rectángulo formado por los dos extremos inferiores del diagrama"). `VERIF04`: "f2 = Σ(1,3,4,5) (coincide con el mapa de la pág. 13)" y "f2 tiene un único mínimo".
[^17]: `NOTAS04` pág. 14, mapa de 5 variables. Disposición dividida por `a`, filas `bc` y columnas `de`, tal como están en la fuente.
[^18]: `VERIF04`: "5 variables: la expresión de las Notas cubre el mapa", "el mínimo tiene 6 términos, como el de las Notas" y "mismo número de literales (23)".
[^19]: `ObjetivosdeaprendizajeArquitectura2026.pdf` pág. 2 (`Material_Curso/General/`), bloque "Álgebra de Boole y Circuitos Combinatorios", nivel Familiaridad.
[^20]: Clase 06 (2022) p016 (`01:15:44 – 01:20:44`), `2022_clase_06_circuitos_combinatorios_1.md`.
[^21]: Clase 05 (2022) p024 (`01:56:42 – 02:01:40`): "El método de Carnot, así como el de Quinn McCloskey, encuentran expresiones mínimas en lo que se llama dos niveles".
[^22]: `Practico03.pdf` pág. 1, preguntas teóricas, inciso (e). En este capítulo no se da la respuesta: queda para Practicar.
[^23]: Clase 06 (2022) p016 (`01:15:44 – 01:20:44`).
[^24]: `taller03.pdf` (Curso 2026), Parte A, ejercicio 2 (`Material_Curso/Temario/05_Circuitos_Combinatorios/`).
[^25]: `taller03.pdf` (Curso 2026), Parte A, ejercicio 1. Solución (c) propia, verificada en `VERIF04`: "Ej. 1: x + z vale 1 en 1,3,4,5,6,7 (orden x y z)".
[^26]: `Practico03.pdf` (Curso 2025) pág. 3, ejercicio 14 a). Solución (c) propia, verificada en `VERIF04`: "Ej. 14 a): b'd' es mínimo · mínimos: b'd'".
