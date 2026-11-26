---
modulo: "01"
titulo: "Sistemas de Numeración"
edicion: "Aprender"
bajada: "Cómo se escribe un número en cualquier base y cómo pasar de una base a otra a mano: polinomio, divisiones, multiplicaciones, agrupación de bits y aritmética en columnas."
---

# Capítulo 0 · Antes de empezar

## Para qué sirve este tema

Una computadora trabaja con números escritos en base 2 y las personas los escribimos en base 10. Todo el curso da por hecho que podés pasar de una escritura a la otra sin errores y sin pensarlo mucho.

> **El docente:** "es algo que lo van a tener que usar todo el curso" — Clase 02 (2022)[^1]

El docente advierte además que quien no domina la conversión entre bases va a "encontrar dificultades serias en el desarrollo del curso".[^2]

La buena noticia es que el tema tiene pocas ideas: un polinomio, dos algoritmos de conversión, una regla de agrupación y la aritmética de columnas en otra base. Lo difícil es aplicarlas a mano y con precisión, porque en los exámenes no se puede usar calculadora.[^3]

Estas son las ideas que vas a volver a usar más adelante en el curso.

| Dónde | Qué se usa de este tema |
|---|---|
| Módulo 02, Códigos y errores | Un código binario no es un número: los ceros a la izquierda de un código sí cuentan.[^4] |
| Módulo 03, Representación interna de datos | Pasar una fracción a binario es el primer paso de la codificación en punto flotante.[^5] |
| Módulos 05 y 06, Circuitos y Memorias | Las potencias de 2 aparecen en los circuitos y en la capacidad de las memorias.[^6] |
| Módulo 11, Intel x86 | Dirección física = segmento × 16 + desplazamiento; en hexadecimal, multiplicar por 16 agrega un cero a la derecha.[^7] |
| Laboratorio 1 | Constantes en hexadecimal y en decimal de `obligatorio.asm` (capítulo 10).[^8] |

## Qué tenés que lograr

Los tres objetivos oficiales del tema son de nivel [Uso] y de verbo [Aplicar]. Dicho en llano, al terminar tenés que poder:[^9]

1. Pasar un número de una base a otra con el polinomio característico, las divisiones sucesivas y las multiplicaciones sucesivas (capítulos 3 a 6).
2. Pasar entre una base y su potencia (por ejemplo 2 y 16, o 3 y 9) agrupando o expandiendo dígitos, sin hacer cuentas (capítulo 7).
3. Sumar, restar y operar con números en otras bases, en particular en base 2 y en base 16 (capítulo 8).

## Qué se pregunta en los exámenes

Estos son los exámenes recientes que tocan el tema. Los tres primeros dicen en sus instrucciones "No puede utilizar material ni calculadora", así que todo se hace a mano.[^10]

| Examen | Qué pide |
|---|---|
| Julio 2022, pregunta 4 | Base 64: pasar `z8B+Z` de base 64 a base 2 y `0x5ACFD` de base 16 a base 64. |
| Diciembre 2023, pregunta 1 a) | Sumar dos tiras de 16 bits como enteros sin signo e indicar si el resultado es representable. |
| Julio 2024, pregunta 3 | a) Explicar el algoritmo para convertir un entero de base b a base B con la aritmética de la base B; b) convertir `152₆` a base 10. |
| Primer parcial 2026, pregunta 1 a) | Codificar A = 9,75 y B = 1,375 en media precisión. Es punto flotante (módulo 03), pero su primer paso es pasar una fracción a binario. |

## Qué tenés que saber de antes

El módulo parte de cinco cosas de la escuela. Las clases las usan sin presentarlas: el docente da por sabido que "una división entera es el cociente por el divisor más el resto" y dice que el algoritmo de las divisiones es "el mismo algoritmo que aprendiste en la escuela".[^11]

| Lo que ya sabés | Para qué lo vas a usar |
|---|---|
| El sistema decimal posicional: `123` vale 100 + 20 + 3 | Es el modelo del que se generaliza a cualquier base. |
| Potencias: `b⁰ = 1`, `b¹`, `b²`, … y exponentes negativos | Son los pesos de cada posición. |
| División entera con resto | Es el motor de las divisiones sucesivas. |
| Parte entera y parte fraccionaria de un número con coma | Se convierten por separado. |
| Sumar, restar y multiplicar en columnas | Es el algoritmo de la aritmética en otra base. |

## El mapa del módulo

Este es el recorrido. Cada flecha va de una idea previa a la que depende de ella.

> **Figura:** mapa conceptual del módulo

```mermaid
flowchart TD
    V["Valor: la cantidad"] --> N["Numeral: la escritura en base b"]
    N --> P["Polinomio característico"]
    P --> C["Conversión entre bases"]
    C --> E["Parte entera:<br/>polinomio o divisiones"]
    C --> F["Parte fraccionaria:<br/>polinomio o multiplicaciones"]
    C --> G["Base y su potencia:<br/>agrupar o expandir dígitos"]
    F --> X["Exacta, periódica o aproximada:<br/>criterio de parada"]
    N --> A["Aritmética en base b:<br/>acarreo y préstamo"]
    N --> R["Patrón de bits de ancho fijo<br/>(módulo 03)"]
```

Una nota sobre las citas. Cada dato técnico lleva una nota al pie con su fuente exacta. Abreviaturas que usan las notas: `NOTAS` son las Notas de Teórico 2026 v4.6; `PRES25` y `PRES23` son las presentaciones del Práctico 0 de 2025 y 2023; `P26` es `Practico0-2026.pdf`; `OF20` es el Práctico 0, Ej. 4, resuelto en OpenFING en 2020; `EX22`, `EX23D` y `EX24` son las soluciones de los exámenes de julio 2022, diciembre 2023 y julio 2024; `ASM` es `obligatorio.asm` del Laboratorio 1.[^12]

[^1]: Clase 02 (2022) p001 `00:00:01`.
[^2]: Clase 02 (2022) p005 `00:20:11`.
[^3]: Instrucciones de los exámenes de julio 2022, diciembre 2023 y julio 2024: "No puede utilizar material ni calculadora" (`solExAC202207.pdf`, `solExAC202312-2.pdf` y `solExAC202407.pdf`, pág. 1 de cada uno).
[^4]: Clase 02 (2014) p008.
[^5]: Primer parcial 2026, P1 a) (`Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2026/solPrimerParcialAC2026.pdf`, pág. 1); Examen diciembre 2023, P1 (`EX23D`, pág. 1).
[^6]: `05_Circuitos_Combinatorios.md` y `06_Memorias.md`, sec. 1.1, del repositorio: decodificador `n : 2^n`, multiplexor `2^n : 1` y capacidad `2^m × n`.
[^7]: `11_Arquitectura_Intel_x86.md`, sec. 3, del repositorio.
[^8]: `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm`, líneas 10 y 13.
[^9]: `Material_Curso/General/ObjetivosdeaprendizajeArquitectura2026.md`, pág. PDF 1, bloque "Sistemas de numeración [Uso]". Texto oficial: "Realizar conversiones de números entre diferentes bases, aplicando los algoritmos de divisiones/multiplicaciones sucesivas y polinomio característico." "Utilizar el método de expansión de dígitos para realizar conversiones entre bases B^K y B." "Realizar operaciones aritméticas con números en diferentes bases (en particular en base 2 y 16)."
[^10]: Letras y respuestas en `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/` (2022: `solExAC202207.pdf`; 2023: `solExAC202312-2.pdf`; 2024: `solExAC202407.pdf`), pág. 1 de cada uno. Examen julio 2022: 22 de julio de 2022; diciembre 2023: 19 de diciembre de 2023; julio 2024: 27 de julio de 2024. Primer parcial 2026: 24 de setiembre de 2026, `solPrimerParcialAC2026.pdf`, pág. 1.
[^11]: Clase 02 (2022) p004 `00:15:07` y p005 `00:20:11`.
[^12]: Rutas completas en el módulo v4, Anexo B (`Material_Estudio_Personalizado/01_Sistemas_de_Numeracion.md`).

# Capítulo 1 · Qué es una base

## Valor, numeral y patrón de bits

Antes de convertir nada conviene separar tres ideas que se confunden fácil. El **valor** es la cantidad: cuántas manzanas hay. El **numeral** es la tira de dígitos con que escribís ese valor en una base. El **patrón de bits** es una tira de ceros y unos de largo fijo, guardada en una máquina.

Un ejemplo de la clase: 14 manzanas son lo mismo que `1110₂` manzanas o `E₁₆` manzanas. Es un solo valor con tres numerales distintos.[^13]

> **El docente:** "la expresión de un número no cambia su cualidad, no cambia su cantidad" — Clase 02 (2014)[^14]

| Término | Qué es | Ejemplo |
|---|---|---|
| Valor | La cantidad | 14 manzanas |
| Numeral | La escritura del valor en una base | `14`, `1110₂` y `E₁₆`: el mismo valor |
| Patrón de bits | Tira de bits de largo fijo en la máquina | `0x8000`: 16 bits con el bit 15 en 1 y los otros en 0 |

Hay una diferencia que vas a necesitar más adelante. En un numeral, los ceros a la izquierda no cambian el valor: `00001110₂` y `1110₂` valen 14. En un patrón de largo fijo no se pueden quitar, porque el largo es parte del dato.[^15]

> **Ojo:** creer que los ceros a la izquierda "cuentan" en un numeral. En numeración no son significativos; en representación de datos sí (módulo 03).[^16]

Todos los ejercicios de conversión de este módulo son sobre numerales.

## Cada posición tiene un peso

Empecemos por algo que ya sabés leer: el número `123`. Cada dígito pesa según el lugar que ocupa, y `123` vale `1·10² + 2·10¹ + 3·10⁰ = 100 + 20 + 3`. Lo único especial del 10 es que es la base elegida.

> **El docente:** "en función de la posición que ocupa cada uno de los dígitos va a tener un cierto peso en la conformación del número que expresa" — Clase 02 (2022)[^17]

Si cambiás la base 10 por la 2, el mecanismo es el mismo. Los pesos son potencias de la base, crecen hacia la izquierda y, pasada la coma, siguen con exponentes negativos: `2⁻¹ = 1/2`, `2⁻² = 1/4`.

Veámoslo con `1011,11₂`, el ejemplo de las Notas. La coma separa la posición 0 de la posición −1.

<!-- ilustracion: pesos 1011,11 2 -->

> **Figura:** pesos posicionales de `1011,11₂`, posición por posición

| Posición | 3 | 2 | 1 | 0 | −1 | −2 |
|---|---:|---:|---:|---:|---:|---:|
| Peso (`2^posición`) | 8 | 4 | 2 | 1 | 1/2 | 1/4 |
| Dígito | 1 | 0 | 1 | 1 | 1 | 1 |
| Aporte (dígito × peso) | 8 | 0 | 2 | 1 | 1/2 | 1/4 |

La suma de los aportes es `8 + 2 + 1 + 1/2 + 1/4 = 47/4 = 11,75`.[^18]

Esta propiedad distingue a los sistemas *con base* de otros sistemas posicionales. El sistema romano usa símbolos con valor propio y reglas de suma y de resta (`XIV` es 10 más (5 − 1) = 14), pero no es un sistema de base. En un sistema de base, `14` y `41` usan los mismos dos símbolos y significan cosas distintas solo porque el orden importa, y el valor de cada símbolo lo fija la potencia de la base de su posición.[^19]

> **Idea clave:** en un sistema con base, cada dígito es el coeficiente de una potencia de la base. Convertir de una base a otra es reescribir el mismo polinomio con otra base.

## El polinomio característico

Un número escrito en base `b` es un polinomio: los coeficientes son los dígitos y la variable es la base. El dígito de más a la derecha de la parte entera multiplica a `b⁰ = 1`, el siguiente a `b¹`, y así hacia la izquierda. A la derecha de la coma los exponentes son negativos.

```text
N = aₙ·bⁿ + … + a₁·b¹ + a₀·b⁰ + a₋₁·b⁻¹ + a₋₂·b⁻² + …

  aᵢ = símbolo del sistema, llamado dígito       0 ≤ aᵢ < b
  b  = base = cantidad de símbolos del sistema

Forma habitual (se omiten las potencias y se separa con coma o punto):
N = aₙ aₙ₋₁ … a₀ , a₋₁ a₋₂ … a₋ₚ
```

Escribir `1101` en vez de `1·2³ + 1·2² + 0·2¹ + 1·2⁰` es una abreviatura: lo que realmente se escribe es la lista de coeficientes, y por eso la posición lo es todo.[^20]

La condición `0 ≤ aᵢ < b` sale de que el sistema tiene exactamente `b` símbolos y cada uno representa un entero menor que la base. Dicho con las palabras del Práctico 0 de 2020, los `aᵢ` "son los dígitos del sistema y se cumple que los dígitos siempre son menores que la base y siempre son mayor o igual que cero".[^21]

> **Para profundizar:** si un coeficiente pudiera valer `b` o más, ese exceso se podría reescribir como una unidad de la potencia siguiente, y la representación dejaría de ser única.[^22]

## La base se escribe 10

En cualquier sistema, la base misma se escribe `10`. La razón es el polinomio: `10` es "1 por la base elevado a la 1 más 0 por la base elevado a 0". En hexadecimal, `16 = 1·16¹ + 0·16⁰ = 10₁₆`.

> **El docente:** "la expresión de la base en cualquier sistema de numeración es 10" — Práctico 0, Ej. 4, OpenFING (2020)[^23]

Esto tiene una consecuencia práctica que se usa en el capítulo 8. Multiplicar por la base agrega un cero a la derecha, igual que multiplicar por `10` agrega un cero en decimal. Con una coma, la corre un lugar a la derecha.[^24]

## Los cuatro sistemas del curso

El curso trabaja con cuatro bases. La decimal es la de la vida cotidiana. La binaria es la que usa la máquina. La octal y la hexadecimal existen para escribir números binarios de forma compacta (capítulo 7).

Como un texto como `101` puede ser un número en cualquiera de las cuatro, la base se indica con un subíndice. Para las bases 2, 8 y 16 hay además sufijos y prefijos habituales. Si no se aclara nada, se asume base 10.[^25]

| Sistema | Base | Símbolos | Notación |
|---|---|---|---|
| Decimal | 10 | 0 a 9 | Sin indicación se asume base 10 |
| Binario | 2 | 0 y 1 (**bit**) | Subíndice, o sufijo `b` (`1101b`) |
| Octal | 8 | 0 a 7 | Subíndice, o sufijo `o` o `q` |
| Hexadecimal | 16 | 0 a 9 y A, B, C, D, E, F | Subíndice, sufijo `h` (`A2Fh`) o prefijo `0x` (`0xA2F`) |

Para ver cómo se llenan los símbolos de una base, nada mejor que contar. Al agotar los dígitos se agrega una posición: por eso después del `7` en octal viene el `10`, después del `1` en binario viene el `10`, y después del `2` en base 3 también.[^26]

| Base 10 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Base 8 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 10 | 11 | 12 |
| Base 3 | 0 | 1 | 2 | 10 | 11 | 12 | 20 | 21 | 22 | 100 | 101 |
| Base 2 | 0 | 1 | 10 | 11 | 100 | 101 | 110 | 111 | 1000 | 1001 | 1010 |

En hexadecimal, `A` vale 10 y `F` vale 15. Antes de evaluar un polinomio con letras, hay que pasar cada letra a su valor.

## Por qué las computadoras son binarias

La razón no es matemática sino física. Para construir una máquina hay que asociar cada símbolo con una magnitud física, una corriente o un voltaje. Con dígitos decimales habría que distinguir diez niveles de esa magnitud; con dígitos binarios, solo dos.

Como el mundo físico "no es perfecto", hay ruido, inducciones y atenuaciones que deforman la señal. Confundir dos de diez niveles cercanos es mucho más fácil que confundir "prendido" con "apagado". Las máquinas decimales, como la ENIAC, eran más difíciles de construir de forma confiable. Las binarias que las sucedieron resultaron más robustas y más fáciles de diseñar.[^27]

```mermaid
flowchart LR
    A["Dígito = magnitud física"] --> B["Decimal: 10 niveles"]
    A --> C["Binario: 2 niveles"]
    B --> D["El ruido confunde niveles cercanos"]
    C --> E["Dos estados fáciles de distinguir"]
```

La contracara es que la máquina no usa el sistema al que estamos acostumbrados. De ahí la necesidad de moverse entre bases, que es el tema de los próximos capítulos.

> **Control:** ¿podés explicar con tus palabras la diferencia entre valor, numeral y patrón de bits, y decir por qué `10` es la base en cualquier sistema?

[^13]: Clase 02 (2014) p005 `00:20:24`.
[^14]: Clase 02 (2014) p005 `00:20:24`.
[^15]: Clase 02 (2014) p006 `00:25:26` y p008 `00:35:28`; `ASM`, línea 10 (`0x8000`).
[^16]: Clase 02 (2014) p006 `00:25:26`: "los sistemas de numeración, los ceros a la izquierda, son no significativos"; p008 `00:35:28`: "No vale para los códigos binarios".
[^17]: Clase 02 (2022) p001 `00:00:01`. La suma `100 + 20 + 3 = 123` se cierra en p002 `00:05:02`.
[^18]: `NOTAS` pág. 3 (`1011,11₂ = 11,75`); Clase 02 (2022) p001–p002 (`123`).
[^19]: `NOTAS` págs. 2–3; Clase 02 (2014) p003 `00:10:21`, donde el docente dice que el romano "como base no funciona".
[^20]: `NOTAS` pág. 2 (secciones 1.2 y 1.3). La fuente escribe la condición como "b > aᵢ ≥ 0".
[^21]: Práctico 0, Ej. 4, OpenFING (2020), `OF20` p001 `00:00:01`.
[^22]: Interpretación del módulo a partir del polinomio de `NOTAS` pág. 2; no es una frase de las fuentes.
[^23]: `OF20` p008 `00:35:14`.
[^24]: `OF20` p008 `00:35:14`; `NOTAS` pág. 3.
[^25]: `NOTAS` pág. 3; `PRES25` págs. 3–7; Clase 02 (2022) p003 `00:10:05` ("asumimos siempre que es la base 10").
[^26]: `PRES25` págs. 4–7, una fila por diapositiva.
[^27]: Clase 02 (2014) p001–p003 (`00:00:19–00:15:20`) y p002 `00:05:20`; Clase 02 (2022) p002 `00:05:02`. Stallings 8e, sec. 19.4 (PDF 767) dice lo mismo en una línea.

# Capítulo 2 · Potencias de 2

## La tabla que conviene saber de memoria

Pasar de binario a decimal es evaluar un polinomio de potencias de 2. Si te sabés esas potencias de memoria, la cuenta sale casi sola. Las dos clases lo piden de forma explícita: en 2022 el docente dice que conviene memorizar "hasta la potencia de 2 a la 8, que es típicamente 8 bits, que es un byte". En 2014 la llama "la tabla del 2 de potencia de 2" y aclara que no es la tabla de multiplicar.[^28]

> **El docente:** "Esta lista va a ser muy útil a lo largo de todo el curso. Después la vamos a terminar memorizando." — Práctico 0, Ej. 4, OpenFING (2020)[^29]

Esta es la tabla, de `2⁰` a `2¹⁶`. Con las nueve primeras alcanza para empezar; el resto se puede reconstruir con los atajos de más abajo.[^30]

| n | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| 2ⁿ | 1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 |

| n | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|
| 2ⁿ | 512 | 1024 | 2048 | 4096 | 8192 | 16384 | 32768 | 65536 |

El docente asocia `2¹⁰ = 1024` con la "K": es la potencia de 2 más cercana a mil. También reconoce que desde `2¹⁴` en adelante ya no se acuerda de memoria y mira la hoja.[^31]

## Atajos para no memorizar de más

La idea común es escribir la potencia que falta como producto de dos que ya sabés.[^32]

```text
2¹⁴ = 16 · 1024 = 16384
2¹⁶ = 256 · 256 = 65536
2²⁰ = (2¹⁰)² = 1048576
```

La potencia `2⁸ = 256` tiene otro uso: un número de 16 bits se puede partir en una parte alta y una parte baja de 8 bits, convertir cada una y combinar.

```text
número de 16 bits = parte alta · 256 + parte baja
```

Las potencias también sirven para descomponer un decimal. El docente del Práctico 0 (2020) lo hace con `1536`:

```text
1536 = 1024 + 512 = 2¹⁰ + 2⁹
```

Si reconocés esas dos potencias, el binario correspondiente es un `1` en esos dos lugares y ceros en los demás.[^33]

> **Idea clave:** sabé las potencias de 2 como mínimo hasta `2⁸ = 256`, y mejor hasta `2¹⁶ = 65536`. Las demás salen de multiplicar dos que ya conocés.

> **Ojo:** en las clases, las transcripciones automáticas escriben mal algunos valores de `2¹²`, `2¹⁴` y `2¹⁶`. Los valores de la tabla de arriba son aritmética verificada, no lo que figura en esas transcripciones.[^34]

> **Control:** tapá la tabla y escribí de memoria las potencias de `2⁰` a `2⁸`. Después verificá con los atajos que `2¹⁴ = 16 · 1024` da 16384.

[^28]: Clase 02 (2022) p003 `00:10:05` ("lo que uno tiene que memorizar [...] son las potencias de 2") y p004; Clase 02 (2014) p004 `00:15:22`.
[^29]: Práctico 0, Ej. 4, OpenFING (2020), `OF20` p005 `00:20:06`.
[^30]: Los valores de la tabla se dicen en Clase 02 (2022) p003–p004, Clase 02 (2014) p004 y `OF20` p005 (`00:20:06–00:25:07`); los valores son aritmética verificada con `verif_01_v4.py`.
[^31]: `OF20` p005 `00:20:06`.
[^32]: Clase 02 (2022) p004 ("16 por 1.024" y la parte alta de 8 bits); Clase 02 (2014) p004 ("dos a la ocho a la dos" y "mil veinticuatro a la dos es dos a la veinte").
[^33]: `OF20` p005.
[^34]: `verif_01_v4_salida.txt` (`Proyecto/Verificaciones/01_Sistemas_de_Numeracion/`) y módulo v4, "Profundización de la sección 2".

# Capítulo 3 · De cualquier base a decimal

## Dos caminos para convertir un entero

Convertir un entero de una base a otra es reescribir el mismo número. Lo único que cambia es en qué aritmética hacés las cuentas. Las Notas plantean el problema así: tenés `N` escrito en base B y querés sus dígitos en base b.[^35]

Hay dos caminos, y cada uno usa la aritmética de una de las dos bases.

| | Caso A | Caso B |
|---|---|---|
| Aritmética que se usa | La de la base **b** (destino) | La de la base **B** (origen) |
| Método | Polinomio característico | Divisiones sucesivas entre b |
| Cuándo es útil | "Muy útil para pasar de cualquier base a la base 10" | "Muy útil para pasar de base 10 a cualquier base" |
| Resultado | El valor del polinomio | Los restos, leídos del último al primero |

Como las personas sabemos operar en decimal, el Caso A es el natural cuando el destino es 10, y el Caso B cuando el origen es 10. En este capítulo vemos el Caso A; el B es el capítulo 4.

> **Ojo:** las fuentes nombran distinto a las bases. Las Notas llaman B al origen y b al destino. El Taller 0 usa b para el origen y p para el destino. El examen de julio 2024, P3, dice "de una base b a una base B" (aquí b es el origen y B el destino). Antes de contestar una letra, fijá cuál base es origen y cuál es destino.[^36]

## El polinomio con aritmética decimal

El polinomio característico funciona siempre, pero es práctico cuando podés multiplicar y sumar sin esfuerzo, o sea, cuando el destino es decimal. Hay que expresar en el destino tres cosas: cada símbolo `Aᵢ`, la base de origen y, en consecuencia, todas sus potencias. Después es aritmética decimal corriente.[^37]

> **Paso a paso:**
> 1. Escribí las posiciones de derecha a izquierda: la primera cifra a la izquierda de la coma es la posición 0.
> 2. Pasá cada símbolo a decimal (`A = 10`, `B = 11`, …, `F = 15`) y la base también (`10₁₆ = 16₁₀`).
> 3. Multiplicá cada dígito por la potencia de la base de su posición y sumá, con aritmética decimal.

Veamos el ejemplo de las Notas: `A2Fh` a decimal.

| Posición | 2 | 1 | 0 |
|---|---|---|---|
| Dígito | A | 2 | F |
| Dígito (10) | 10 | 2 | 15 |

```text
A2Fh = 10·16² + 2·16¹ + 15·16⁰ = 10·256 + 2·16 + 15 = 2560 + 32 + 15 = 2607
```

Los símbolos y la base pasan al destino así: `A₁₆ → 10₁₀`, `2₁₆ → 2₁₀`, `F₁₆ → 15₁₀` y `10₁₆ → 16₁₀`.[^38]

Con binario, la cuenta es la misma. Estos son los ejemplos de las Notas y de la Clase 02 (2022):

```text
1101₂    = 1·2³ + 1·2² + 0·2¹ + 1·2⁰                     = 13
1011,11₂ = 1·2³ + 0·2² + 1·2¹ + 1·2⁰ + 1·2⁻¹ + 1·2⁻²     = 11,75
101₂     = 1·2² + 0·2¹ + 1·2⁰                            = 5
```

Para el decimal, el docente muestra que es el caso `b = 10` del mismo polinomio: `123 = 1·10² + 2·10¹ + 3·10⁰ = 100 + 20 + 3`.[^39]

> **El docente:** "Lo más sencillo es pasar un número expresado en una base distinta de 10 a la base 10" — Clase 02 (2022)[^40]

> **Idea clave:** de cualquier base a decimal, evaluá el polinomio con aritmética decimal. Lo que más se falla es el exponente: la primera cifra a la izquierda de la coma lleva exponente 0, no 1.[^41]

> **Preguntado en:** Examen julio 2024, pregunta 3 a): "explique un algoritmo para convertir un número entero de una base b a una base B utilizando la aritmética de la base B". La respuesta es este Caso A: evaluar el polinomio característico con la aritmética de la base de destino.[^42]

> **Probá vos:** convertí a base 10 los números `101001₂`, `DB₁₆` y `BEFA₁₆` (Práctico 0 (2026), Ej. 2 a), d) y f)). Pista para f): de derecha a izquierda las posiciones pesan 1, 16, 256 y 4096, y `B`, `E`, `F` y `A` valen 11, 14, 15 y 10. Solución del Ej. 2 f) en Practicar, Práctica guiada nivel 4; el resto en Practicar, Soluciones — Práctico 0 Ej. 2.[^43]

> **Control:** el polinomio es el control natural de las divisiones sucesivas (capítulo 4). Si convertís a base b y volvés a decimal por polinomio, tenés que recuperar el número de partida.[^44]

[^35]: `NOTAS` págs. 3–5 (sección 1.4); `PRES25` págs. 9–12.
[^36]: `NOTAS` pág. 3; Taller 0 pág. 1 ("División por p usando aritmética de base b"); `EX24` pág. 1.
[^37]: `NOTAS` pág. 4; `PRES25` pág. 10.
[^38]: `NOTAS` pág. 4 (`A2Fh = 2607`); anotación de símbolos y base en `PRES25` pág. 10.
[^39]: `NOTAS` pág. 3 (`1101₂` y `1011,11₂`, `A2F₁₆`); Clase 02 (2022) p001–p003 (`123` y `101₂`). Los valores son aritmética verificada con `verif_01_v4.py`.
[^40]: Clase 02 (2022) p003 `00:10:05`. Allí hace `11101₂ = 1·2⁴ + 1·2³ + 1·2² + 0·2¹ + 1·2⁰`.
[^41]: `PRES25` pág. 12 muestra la posición de cada bit con `11001101₂ = 1·2⁷ + 1·2⁶ + 0·2⁵ + 0·2⁴ + 1·2³ + 1·2² + 0·2¹ + 1·2⁰`.
[^42]: `solExAC202407.pdf` (`EX24`), pág. 1.
[^43]: Letra: `Practico0-2026.pdf` (`P26`), pág. 1, Ej. 2. Pista del Ej. 2 f): ayuda didáctica del módulo v4, II.7 nivel 4.
[^44]: `OF20` p004 sugiere el polinomio como verificación del método.

# Capítulo 4 · De decimal a otra base: divisiones sucesivas

## Por qué dividir entrega los dígitos

Para ir de decimal a otra base se hace al revés que en el capítulo 3: se divide entre la base de destino. La pregunta de fondo es por qué esa división entrega los dígitos, y por qué empieza por el menos significativo.

La respuesta sale del polinomio. Si `N = aₙbⁿ + … + a₁b + a₀`, todos los términos menos el último tienen el factor `b`. Entonces `N = b·(aₙbⁿ⁻¹ + … + a₁) + a₀`, y eso es una división entera.

```text
N = b·N₁ + a₀        el resto a₀ es menor que b porque es un dígito
```

El resto de dividir `N` entre `b` es, sin vueltas, el dígito de la posición 0. El cociente `N₁` es un polinomio del mismo tipo con un grado menos, así que repetir la división entrega `a₁`, luego `a₂`, y así hasta que el cociente es menor que `b`: ese último cociente es el dígito más significativo.[^45]

> **El docente:** "hago todas las divisiones una tras otra. Y después tengo que armar el número al revés." — Clase 02 (2022)[^46]

Por eso los restos salen en el orden inverso al que se escriben. El primero que aparece es el que va más a la derecha, y hay que leer el resultado de abajo hacia arriba.

## El método

> **Paso a paso:**
> 1. Dividí `N` entre `b`. Anotá el resto (es `a₀`) y el cociente.
> 2. Dividí el cociente entre `b`. Anotá el resto (es `a₁`).
> 3. Repetí hasta que el cociente sea menor que `b`: ese último cociente es el dígito más significativo.
> 4. Leé los restos de abajo hacia arriba.
> 5. Controlá evaluando el polinomio con el resultado.

Así se escribe en el pizarrón la forma general:[^47]

```text
N | b
a₀   N₁ | b
     a₁   N₂ | b
          …     Nₙ | b
                aₙ   0
```

## Ejemplo: 653 a base 2

El primer ejemplo de las Notas pasa 653 a binario. Hay diez divisiones y diez dígitos. El primer resto (1) es el bit menos significativo y el último cociente (1) es el más significativo.

<!-- ilustracion: divisiones 653 2 -->

> **Figura:** 653 a base 2 por divisiones sucesivas

```text
653 | 2
  1   326 | 2
      0   163 | 2
          1    81 | 2
               1    40 | 2
                    0    20 | 2
                         0    10 | 2
                              0     5 | 2
                                    1    2 | 2
                                         0   1 | 2
                                             1   0
Restos de abajo hacia arriba: 1 0 1 0 0 0 1 1 0 1      →   653 = 1010001101₂
```

Los cocientes sucesivos son `326, 163, 81, 40, 20, 10, 5, 2, 1`.[^48]

## Ejemplo: 653 a base 5

El segundo ejemplo, de la pág. 5 de las Notas, pasa el mismo 653 a base 5. Como la base es mayor, hay menos pasos.

<!-- ilustracion: divisiones 653 5 -->

> **Figura:** 653 a base 5 por divisiones sucesivas

```text
653 | 5
  3   130 | 5
      0    26 | 5
           1    5 | 5
                0   1
                    1         →   653 = 10103₅
```

La misma escalera se puede leer como tabla, un paso por fila. Se ve la relación `dividendo = 5·cociente + resto` que sostiene todo el método.[^49]

| Paso | División | Cociente | Resto = dígito | Posición del dígito |
|---:|---|---:|---:|---|
| 1 | `653 = 5·130 + 3` | 130 | 3 | `a₀` (menos significativo) |
| 2 | `130 = 5·26 + 0` | 26 | 0 | `a₁` |
| 3 | `26 = 5·5 + 1` | 5 | 1 | `a₂` |
| 4 | `5 = 5·1 + 0` | 1 | 0 | `a₃` |
| 5 | `1 < 5`: se corta | 0 | 1 | `a₄` (más significativo) |

Control con el polinomio:

```text
1·5⁴ + 0·5³ + 1·5² + 0·5¹ + 3·5⁰ = 625 + 0 + 25 + 0 + 3 = 653
```

> **Control:** evaluá el polinomio con el resultado y verificá que da el número de partida, como en la cuenta de arriba.[^50]

## Cuándo cortar, y el caso N = 0

Las fuentes cortan las divisiones de dos maneras que dan el mismo resultado. Las Notas y `PRES25` paran cuando aparece un cociente menor que `b` ("cociente < b") y lo toman como el dígito más significativo. La Clase 02 (2022) y el Práctico 0 (2020) siguen dividiendo "hasta que me dé 0".[^51]

Dan lo mismo porque, si el último cociente `Nₙ` es menor que `b`, una división más da `Nₙ = b·0 + Nₙ`: cociente 0 y resto `Nₙ`, que es el mismo dígito. Es lo que muestra la última fila de la tabla anterior.

```text
653 a base 5: el último cociente es 1, y 1 < 5.
  Criterio de las Notas ("cociente < b"):  a₄ = 1, el último cociente.
  Criterio "hasta cociente 0":             1 = 5·0 + 1  →  cociente 0, resto 1  →  a₄ = 1.
  Los dos dan 10103₅.

N = 0 (cualquier base b):  0 = b·0 + 0  →  resto 0  →  el numeral es 0.
```

El caso límite es `N = 0`: no hay cociente menor que `b` al que llegar, pero la división `0 = b·0 + 0` da resto 0 y el numeral es `0`.[^52]

## Una alternativa: restar potencias

Hay otra forma de armar el resultado, que las clases también muestran: restar la mayor potencia de la base que entra. Para 29 en binario, `29 = 16 + 8 + 4 + 1`, o sea `11101₂`. Es la misma descomposición en potencias de 2, hecha restando en vez de dividiendo.

Sirve cuando sabés la tabla de potencias del capítulo 2. Un alumno propuso esta forma en la Clase 02 (2022) y el docente la aceptó: "se puede hacer así también".[^53]

> **Ojo:** leer los restos en el orden en que salen. El primer resto es el dígito menos significativo: hay que "armar el número al revés".[^54]

> **Idea clave:** de decimal a otra base, dividí entre la base destino hasta que el cociente sea menor que la base (o llegue a 0) y leé los restos de abajo hacia arriba.

> **Para profundizar:** Stallings 8e, sec. 19.3, resuelve `11₁₀ = 1011₂` y `21₁₀ = 10101₂` con este mismo método.[^55]

> **Probá vos:** pasá `722₁₀` a base 16 (Práctico 0 (2026), Ej. 1 d)). Pista: dividí entre 16, volvé a dividir el cociente y repetí hasta que sea menor que 16. Alcanzan dos divisiones, y uno de los restos es 13, que se escribe `D`. Solución en Practicar, Práctica guiada nivel 4.[^56]

[^45]: `NOTAS` pág. 4 (`N = b·N₁ + a₀`, `N₁ = b·N₂ + a₁`, …). La explicación de por qué el resto es el dígito es una lectura del módulo v4 de ese planteo.
[^46]: Clase 02 (2022) p004 `00:15:07`; la frase termina en p005 `00:20:11`.
[^47]: `NOTAS` págs. 4–5.
[^48]: `NOTAS` pág. 4. Cocientes y restos verificados con `verif_01_v4.py`: restos `1,0,1,1,0,0,0,1,0,1` (de a₀ a aₙ).
[^49]: `NOTAS` pág. 5; `PRES25` pág. 11. La tabla está verificada con `verif_01_v4.py`: cocientes `130, 26, 5, 1` y restos `3,0,1,0,1`.
[^50]: El control por polinomio lo sugiere `OF20` p004; la cuenta con `653` está en el módulo v4, II.2.
[^51]: `NOTAS` págs. 4–5; `PRES25` pág. 11; Clase 02 (2022) p004 `00:15:07`; `OF20` p001–p002.
[^52]: La equivalencia de los dos criterios y el caso `N = 0` son una lectura del módulo v4, verificada para `b` de 2 a 16 y `N` de 0 a 4999 (Anexo C.1 del módulo v4).
[^53]: Clase 02 (2022) p004 (planteo) y p005 `00:20:11`.
[^54]: Clase 02 (2022) p004; `OF20` p002.
[^55]: Stallings 8e, sec. 19.3 "Integers", PDF 765–766 (impresa 19-3 y 19-4), Fig. 19.1.
[^56]: Letra: `P26` pág. 1, Ej. 1 d). Pista: ayuda didáctica del módulo v4, II.7 nivel 4.

# Capítulo 5 · Fracciones: multiplicaciones sucesivas

## La parte entera y la fraccionaria se convierten por separado

Un número con coma es la suma de una parte entera y una parte fraccionaria: `N = Ne + Nf`. Se convierten por separado. `Ne` se convierte como en los capítulos 3 y 4. `Nf` necesita un procedimiento propio, porque sus dígitos son coeficientes de potencias negativas de la base y no se pueden obtener con divisiones.[^57]

Los dos casos tienen la misma lógica que en los enteros.

| | Caso A | Caso B |
|---|---|---|
| Aritmética | La de la base **b** (destino) | La de la base **B** (origen) |
| Útil para | Pasar de cualquier base a base 10 | Pasar de base 10 a cualquier base |
| Método | Polinomio auxiliar `P(x)` evaluado en `x = B⁻¹` | Multiplicar por b, tomar la parte entera como dígito, restar y repetir |

## Caso A: polinomio auxiliar

Es el mismo polinomio característico, ahora con exponentes negativos. Las Notas lo escriben como `P(x) = A₋₁x + A₋₂x² + … + A₋ₘxᵐ`, que se evalúa en `x = B⁻¹`. De esa manera la parte fraccionaria queda como un polinomio común en `x`. En el ejemplo, la base de origen es 8, así que `x = 1/8 = 0.125`.[^58]

```text
0.213₈:  N    = 2·8⁻¹ + 1·8⁻² + 3·8⁻³      →   P(x) = 3·x³ + x² + 2·x
                                                con x = 8⁻¹ = 1/8 = 0.125

P(x) = 3·0.125³ + 0.125² + 2·0.125 = 0.005859375 + 0.015625 + 0.25 = 0.27148…
```

Las Notas escriben `0.27148…`; el valor completo es `0.271484375`.[^59]

## Caso B: multiplicaciones sucesivas

El Caso B es el espejo de las divisiones. Si `Nf = a₋₁b⁻¹ + a₋₂b⁻² + …`, al multiplicar por `b` el primer sumando queda `a₋₁`, que es un entero. Todo lo demás queda como una fracción menor que 1. Por eso la parte entera del producto es exactamente el primer dígito.[^60]

Se resta ese dígito, se queda la parte fraccionaria y se multiplica otra vez: sale el segundo dígito, y así hasta tener "tantos coeficientes como se deseen". Los dígitos salen de izquierda a derecha, empezando por el de `b⁻¹`, así que se anotan en el orden en que salen, sin invertir.

> **El docente:** "los componentes del polinomio característico que tienen exponente negativo" — Práctico 0, Ej. 4, OpenFING (2020)[^61]

> **Paso a paso:**
> 1. Convertí la parte entera por separado.
> 2. Multiplicá la parte fraccionaria por la nueva base y anotá como dígito la parte entera del producto.
> 3. Restá ese dígito: queda el residuo fraccionario.
> 4. Repetí con el residuo hasta que un criterio de parada permita parar (capítulo 6).[^62]

## Ejemplo: la fracción de 653,61 a base 2

Las Notas toman `653,61`. La parte entera ya la tenemos del capítulo 4: `653 = 1010001101₂`. Falta la fracción `0,61`, con cinco multiplicaciones por 2.

<!-- ilustracion: multiplicaciones 0,61 2 5 -->

> **Figura:** multiplicaciones sucesivas de 0,61 por 2, un paso por fila

| Paso | Fracción | × 2 | Dígito (parte entera) | Fracción que sigue |
|---:|---:|---:|---:|---:|
| 1 | 0,61 | 1,22 | `a₋₁ = 1` | 0,22 |
| 2 | 0,22 | 0,44 | `a₋₂ = 0` | 0,44 |
| 3 | 0,44 | 0,88 | `a₋₃ = 0` | 0,88 |
| 4 | 0,88 | 1,76 | `a₋₄ = 1` | 0,76 |
| 5 | 0,76 | 1,52 | `a₋₅ = 1` | 0,52 |

Con la notación de las Notas:

```text
2·(0.61) = 1.22  ⇒  a₋₁ = 1
2·(0.22) = 0.44  ⇒  a₋₂ = 0
2·(0.44) = 0.88  ⇒  a₋₃ = 0
2·(0.88) = 1.76  ⇒  a₋₄ = 1
2·(0.76) = 1.52  ⇒  a₋₅ = 1

653 = 1010001101b    ⇒    653.61 = 1010001101.10011…b
```

Los puntos suspensivos dicen que el proceso no terminó. Las Notas lo advierten: en este procedimiento puede ocurrir que el proceso no termine.[^63]

> **Para profundizar:** el desarrollo binario de `0,61` no termina. Después de dos bits (`10`) se repite un período de 20 cifras (`01110000101000111101`). Es lo que indican los puntos suspensivos de las Notas.[^64]

## Otro ejemplo: 0,25 termina

El docente del Práctico 0 (2020) resuelve `11,25`. Para la fracción hace `0,25 × 2 = 0,50`, resta el dígito, y sigue con `0,50 × 2 = 1,00`. El resultado es `0,01₂`, que se verifica con el polinomio: `0·2⁻¹ + 1·2⁻² = 1/4`.[^65]

```text
0,25 × 2 = 0,50   → dígito 0      residuo 0,50
0,50 × 2 = 1,00   → dígito 1      residuo 0      ⇒ termina
                                                 ⇒   0,25 = 0,01₂
Control:  0·2⁻¹ + 1·2⁻² = 1/4 = 0,25
```

Fijate en el segundo paso: el producto vale 1 (ese 1 es el dígito) y el residuo, una vez restado el dígito, vale 0. Por eso el docente aclara que "el siguiente sería 0,00 porque recuerden que tengo que restar el dígito".[^66]

> **Ojo:** olvidar restar el dígito entero antes de multiplicar de nuevo. Las Notas lo dicen: "a continuación se resta a₋₁ y se vuelve a multiplicar".[^67]

> **Ojo:** parar "porque el producto da 0". En `0,50 × 2 = 1,00` el producto vale 1. Lo que vale 0 es el residuo fraccionario, una vez restado el dígito.[^68]

> **Idea clave:** las divisiones dan los dígitos de derecha a izquierda; las multiplicaciones, de izquierda a derecha. El dígito es la parte entera del producto, y lo que se multiplica de nuevo es el residuo fraccionario.

> **Preguntado en:** Primer parcial 2026, pregunta 1 a): codificar A = 9,75 y B = 1,375 en media precisión. Es de punto flotante (módulo 03), pero su primer paso es esta conversión de fracción a binario.[^69]

> **Probá vos:** convertí `0,0001` a base 2 y a base 16 y decidí si se puede representar de forma exacta (Práctico 0 (2026), Ej. 4 c)). Tenés una tabla guiada con los primeros pasos hechos en Practicar, Práctica guiada nivel 2, donde también está la solución.[^70]

> **Control:** pasá lo que obtuviste otra vez a decimal con el polinomio. En `0,01₂`, `0·2⁻¹ + 1·2⁻² = 1/4` vuelve a dar `0,25`.

[^57]: `NOTAS` págs. 5–6 (sección 1.5); `PRES25` págs. 13–15; `OF20` p002–p003.
[^58]: `NOTAS` págs. 5–6.
[^59]: `0.213₈ = 139/512 = 0.271484375`, verificado con `verif_01_v4.py`.
[^60]: `NOTAS` pág. 6 (la frase "tantos coeficientes como se deseen" es de las Notas). La explicación de por qué la parte entera del producto es el dígito es una lectura del módulo v4.
[^61]: `OF20` p002 `00:05:01`: la parte fraccionaria es "los componentes del polinomio característico que tienen exponente negativo".
[^62]: `NOTAS` pág. 6; `OF20` p002–p003.
[^63]: `NOTAS` pág. 6 (cinco productos `1.22, 0.44, 0.88, 1.76, 1.52`). Los cinco primeros bits `10011` están verificados con `verif_01_v4.py`.
[^64]: Verificación del módulo v4 (`verif_01_v4_salida.txt`), no es dato de las Notas.
[^65]: `OF20` p002 `00:05:01` y p003 `00:10:02` y `00:15:03`; Stallings 8e, Fig. 19.2, también resuelve `0.25₁₀ = 0.01₂`.
[^66]: `OF20` p003 `00:10:02`.
[^67]: `OF20` p003; `NOTAS` pág. 6.
[^68]: `OF20` p003.
[^69]: `solPrimerParcialAC2026.pdf`, pág. 1 (Primer parcial, 24 de setiembre de 2026).
[^70]: Letra: `P26` pág. 1, Ej. 4 c).

# Capítulo 6 · ¿Cuándo parar? Exacta, periódica o aproximada

## Por qué a veces no termina

Cada base escribe en forma finita solo los números cuyo denominador, una vez simplificado, está hecho con factores primos de esa base. Una fracción con finitos dígitos en base `b` es de la forma `k / bᵐ`, porque el último dígito pesa `b⁻ᵐ`.

Un ejemplo: `0,25 = 1/4` es finito en base 2 porque `4 = 2²`. En cambio `0,16 = 4/25` no lo es, porque `25 = 5²` y el 5 no divide a 2.

Cuando no es finito, es periódico. Cada paso del método deja un residuo que es múltiplo de `1/q`, y hay solo `q` posibles. Tarde o temprano un residuo se repite y desde ahí se repiten los dígitos.[^71]

## Cómo saber de antemano si es exacto

Escribí la fracción irreducible `p/q`. Es finita en base `b` si y solo si todo factor primo de `q` divide a `b`.

```text
0,25 = 1/4   (q = 2²)  →  finita en base 2 y en base 16
0,16 = 4/25  (q = 5²)  →  no es finita en base 2 ni en base 16
```

> **Idea clave:** `p/q` irreducible es finita en base `b` si y solo si todo factor primo de `q` divide a `b`. Si no, es periódica.[^72]

## Los criterios de parada

La diapositiva oficial enumera tres criterios: alcanzar un número definido de decimales (precisión), determinar la parte periódica, o un máximo de iteraciones. La diapositiva pregunta cuál de ellos da una representación exacta, pero no responde.[^73]

La respuesta sale del Práctico 0 (2020) y de Stallings. El docente enumera cuándo detener el método.

> **El docente:** "otra opción es lo que diga la letra. Esto es muy importante, siempre hay que leer la letra" — Práctico 0, Ej. 4, OpenFING (2020)[^74]

Estos son los criterios, en orden:

1. Si el residuo fraccionario se anula: es el caso trivial, el número es exacto.
2. Si se identifica periodicidad: se identifica el período y se deja expresado.
3. Lo que diga la letra, por ejemplo un máximo de cifras decimales.
4. El límite del sistema de representación (la mantisa del punto flotante, módulo 03).
5. Si no hay 0, ni período, ni indicación en la letra, un número "razonable" de cifras: "no hagan dos cifras nada más, tampoco hagan 50 cifras".[^75]

```mermaid
flowchart TD
    M["Multiplicar el residuo,<br/>anotar el dígito y restarlo"] --> Z{"¿residuo = 0?"}
    Z -- sí --> E["Parar: finita y exacta"]
    Z -- no --> R{"¿ese residuo ya apareció?"}
    R -- sí --> P["Parar: hay período.<br/>Marcar las cifras que se repiten"]
    R -- no --> L{"¿la letra fija<br/>cantidad de cifras?"}
    L -- sí --> A["Parar al llegar a esa cantidad:<br/>aproximación"]
    L -- no --> N["Seguir un número razonable<br/>de cifras"]
    N --> M
```

## Tres tipos de resultado

Al terminar una conversión conviene decir qué tipo de resultado tenés, porque de eso depende si lo escrito vale exactamente el número.

| Tipo | Cómo se reconoce | ¿Vale exactamente el número? | Ejemplo |
|---|---|---|---|
| **Finita** | El residuo fraccionario llega a 0 | Sí | `0,25 = 0,01₂` |
| **Periódica exacta** | No termina, pero se identifica el período y se lo marca | Sí | `16,16 = 10,28F5C̄₁₆` |
| **Aproximada** | Se corta con residuo no nulo y sin marcar el período | No: hay error | `16,16 ≈ 10000,001010001₂` (9 cifras) |

Un mismo número puede dar tipos distintos según cómo lo cortes. Cortar no vuelve aproximado un resultado por sí solo: si al llegar al corte el residuo ya era 0, la expresión es finita.[^76]

## Ejemplo completo: 16,16 a base 2 y a base 16

Es el Ej. 4 b) del Práctico 0, resuelto en OpenFING (2020). La parte entera: `16 = 2⁴ = 10000₂` y `16 = 1·16¹ + 0·16⁰ = 10₁₆`. Falta convertir `0,16`.

En base 2, el docente multiplica y para en 9 cifras, un "número razonable":

| Paso | Cuenta | Dígito |
|---|---|---|
| 1 | 0,16 × 2 = 0,32 | 0 |
| 2 | 0,32 × 2 = 0,64 | 0 |
| 3 | 0,64 × 2 = 1,28 | 1 |
| 4 | 0,28 × 2 = 0,56 | 0 |
| 5 | 0,56 × 2 = 1,12 | 1 |
| 6 | 0,12 × 2 = 0,24 | 0 |
| 7 | 0,24 × 2 = 0,48 | 0 |
| 8 | 0,48 × 2 = 0,96 | 0 |
| 9 | 0,96 × 2 = 1,92 | 1 |

Resultado: `16,16 ≈ 10000,001010001₂`.

En base 16 el método se corta solo: después de cinco productos reaparece el residuo `0,16`.

| Paso | Cuenta | Dígito |
|---|---|---|
| 1 | 0,16 × 16 = 2,56 | 2 |
| 2 | 0,56 × 16 = 8,96 | 8 |
| 3 | 0,96 × 16 = 15,36 | F (15) |
| 4 | 0,36 × 16 = 5,76 | 5 |
| 5 | 0,76 × 16 = 12,16 | C (12) |
| 6 | 0,16 × 16 … | ← el residuo 0,16 ya apareció: el período es 28F5C |

Resultado: `16,16 = 10,28F5C̄₁₆` (rayita sobre 28F5C).

En base 16, el resultado es **periódica exacta**: el período está marcado y la fracción `0,28F5C̄₁₆` vale exactamente `4/25`. En base 2, el video corta a las 9 cifras sin marcar el período, así que esa expresión es **aproximada**. Con el período de 20 cifras marcado (`00101000111101011100`, que empieza en la primera cifra) sería periódica exacta.[^77]

Cuando la letra pide **truncar** a `k` bits, los bits descartados suman a lo sumo `2⁻ᵏ`. El error es positivo o cero y menor que `2⁻ᵏ`.[^78]

> **Ojo:** seguir multiplicando sin criterio, o cortar a las 2 cifras. "No hagan dos cifras nada más, tampoco hagan 50 cifras." Con 0 o con período el método termina solo.[^79]

> **Ojo:** no leer la letra, y no marcar el período. Si la letra pide un máximo de cifras, hay que parar ahí. Si hay período, hay que identificarlo bien: "el conjunto de cifras que se repiten en el mismo orden".[^80]

> **Probá vos:** convertí `-10,25` a base 2 y a base 16 y determiná si se puede representar de forma exacta (Práctico 0 (2026), Ej. 4 d)). Pista: el signo se escribe delante del resultado, así que convertís `10,25` y anteponés el `−`. Solución en Practicar, Práctica guiada nivel 3.[^81]

> **Control:** antes de dar la respuesta, decidí con el criterio de `p/q` si tiene que ser exacta, y verificá que tu resultado lo confirma.

[^71]: Razonamiento del módulo v4 (sec. 5), apoyado en `OF20` p003 y p007 y en los criterios de `PRES25` págs. 16–17.
[^72]: Regla derivada en el módulo v4 (secciones 5.2 y II.3); las fuentes del curso no la enuncian. Ejemplos verificados con `verif_01_v4.py`.
[^73]: `PRES25` págs. 16–17 (la pág. 16 es igual a `PRES23` pág. 9). La diapositiva escribe "Cuál de estas opciones da una presentación exacta?".
[^74]: `OF20` p007 `00:30:11`.
[^75]: `OF20` p007 `00:30:11–00:35:14`. En el ejemplo, el docente paró en nueve cifras.
[^76]: Clasificación del módulo v4 (sec. 5.3), con ejemplos de `OF20` p003 (`0,25`) y p008–p009 (`16,16`); `0,28F5C̄₁₆ = 4/25` y los errores de corte verificados con `verif_01_v4.py`.
[^77]: `OF20` base 2 en p005–p008 (`00:20:06–00:40:12`) y base 16 en p008–p009 (`00:35:14–00:45:17`). Productos verificados. El período de 20 cifras de `0,16` en base 2 es verificación del módulo v4; el video paró antes de verlo.
[^78]: Taller 0 pág. 2, "Cambio de base" 2 e); cota derivada en el módulo v4 (sec. 5.3).
[^79]: `OF20` p007.
[^80]: `OF20` p007 y p008–p009; `0,16` vuelve a aparecer como residuo.
[^81]: Letra: `P26` pág. 1, Ej. 4 d). Pista: `OF20` p011.

# Capítulo 7 · El atajo: agrupar bits

## Por qué existe el hexadecimal

El binario es el sistema de la máquina, pero escribir números largos en binario es incómodo y propenso a errores de copia: una dirección de 32 bits son 32 ceros y unos. La solución del curso no es abandonar el binario sino escribirlo de manera abreviada, y para eso sirve una base que sea potencia de 2.

Con base 16, cada dígito reemplaza exactamente 4 bits. El número se escribe cuatro veces más corto, sin cuentas y sin perder información: es solo una notación. Una dirección de 32 bits se escribe con 8 dígitos hexadecimales.[^82]

> **El docente:** "Antes se usaba bastante la base 8, pero ahora se usa básicamente la base 16, que viene en nuestro auxilio porque tiene una propiedad muy interesante, que es muy fácil pasar de base 2 a base 16." — Clase 02 (2022)[^83]

## Por qué agrupar funciona

Agrupar bits no es un truco: es el polinomio característico con los términos reordenados. Sea `B = 2ᴷ`. Un grupo de K bits consecutivos que empieza en la posición `K·j` aporta lo siguiente, y sacando factor común queda:

```text
a_{Kj+K-1}·2^{Kj+K-1} + … + a_{Kj}·2^{Kj}
  = Bʲ · ( a_{Kj+K-1}·2^{K-1} + … + a_{Kj} )        porque 2^{Kj} = (2ᴷ)ʲ = Bʲ
```

El paréntesis es un número entre 0 y `2ᴷ − 1 = B − 1`: exactamente un dígito de la base B. Y `Bʲ` es el peso de la posición `j` en base B. Por lo tanto, cada grupo de K bits es un dígito de base `2ᴷ`, sin cuentas intermedias. Para base 8 es `K = 3` y para base 16 es `K = 4`.[^84]

De acá salen dos reglas prácticas. Los grupos se arman **desde la coma hacia afuera**, para que los pesos coincidan con los de la base grande en la parte entera (hacia la izquierda) y en la fraccionaria (hacia la derecha). Y un grupo incompleto se completa con ceros del lado que no cambia el valor: a la izquierda en la parte entera, a la derecha en la fraccionaria.

El docente del Práctico 0 (2020) lo dice con otras palabras. Cuando la base de destino es un exponente de la base de origen, "simplemente puedo agrupar los valores, los dígitos". Agrupa de a cuatro "porque 16 es 2 a la 4", y en la parte fraccionaria completa con ceros a la derecha de la coma: `1011,01₂ = 1011,0100₂` ("eso no afecta al valor del número").[^85]

## Base 8: grupos de 3 bits

La regla es la misma con `K = 3`. De binario a octal, dividís en grupos de 3 bits a partir del punto binario y le asignás a cada grupo su dígito octal. De octal a binario, convertís cada dígito a 3 bits, sin olvidar los ceros a la izquierda: cada dígito ocupa siempre 3 bits, aunque el primero sea 0.[^86]

```text
11001010011.111110011₂ a base 8 (Notas, pág. 6)

Parte entera (desde el punto hacia la izquierda):   011 | 001 | 010 | 011   →   3 1 2 3
Parte fraccionaria (desde el punto hacia la derecha): 111 | 110 | 011        →   7 6 3

La fuente escribe 3123.7630₈; el 0 final no es de ningún grupo ni cambia el valor.
Resultado: 3123.763₈
```

El camino inverso, de las Notas, pág. 7:

```text
732₈ a binario

  7₈ = 111b
  3₈ = 011b      ⇒   732₈ = 111011010b
  2₈ = 010b
```

## Base 16: grupos de 4 bits y Tabla 1

Para pasar de binario a hexadecimal, dividís en grupos de 4 bits rellenando con ceros a la izquierda en la parte entera y a la derecha en la fraccionaria. Para pasar de hexadecimal a binario, hacés lo inverso. Para que sea ágil, hay que saber de memoria la tabla de 16 correspondencias. Las ocho primeras se deducen contando en binario; las otras ocho siguen con las letras `A` a `F`.[^87]

**Tabla 1** (binario ↔ hexadecimal)

| Binario | Hex | Binario | Hex | Binario | Hex | Binario | Hex |
|---|---|---|---|---|---|---|---|
| 0000 | 0 | 0100 | 4 | 1000 | 8 | 1100 | C |
| 0001 | 1 | 0101 | 5 | 1001 | 9 | 1101 | D |
| 0010 | 2 | 0110 | 6 | 1010 | A | 1110 | E |
| 0011 | 3 | 0111 | 7 | 1011 | B | 1111 | F |

> **El docente:** "Esa tablita es la otra tablita que ustedes se tienen que aprender de memoria. Tampoco es tan difícil, ¿no? Porque los primeros se pueden hasta sacar." — Clase 02 (2022)[^88]

El ejemplo de las Notas, en los dos sentidos:

<!-- ilustracion: agrupacion 1101101110000110,10100011 4 -->

> **Figura:** agrupación de a 4 bits: `1101101110000110,10100011` es `DB86,A3h`

```text
Entera:       1101 | 1011 | 1000 | 0110   →   D  B  8  6
Fraccionaria: 1010 | 0011                  →   A  3

Inverso:   DB86.A3h  →  D=1101  B=1011  8=1000  6=0110 . A=1010  3=0011
                      =  1101101110000110.10100011b
```

> **Paso a paso:**
> 1. Separá en grupos de K dígitos a partir de la coma: hacia la izquierda en la parte entera, hacia la derecha en la fraccionaria.
> 2. Completá el grupo incompleto con ceros: a la izquierda en la entera, a la derecha en la fraccionaria.
> 3. Reemplazá cada grupo por su dígito (Tabla 1).
> 4. Al volver, reemplazá cada dígito por sus K dígitos completos, conservando los ceros a la izquierda de cada grupo.[^89]

## Qué ceros se conservan

Al pasar de hexadecimal a binario, cada dígito se reemplaza por sus 4 bits completos. Los ceros de adentro de cada grupo no se tocan: el dígito `1` es `0001`, no `1`.

Los únicos ceros que se pueden descartar son los de la izquierda de todo el número, porque en un numeral no cambian el valor. Así, `0x1A3 = 0001 1010 0011` se escribe `110100011₂` quitando los tres ceros de la izquierda.

En sentido contrario, de binario a hexadecimal, el relleno de un grupo incompleto va del lado que no cambia el valor.[^90]

| Ejemplo | Resultado |
|---|---|
| `0x1A3` a binario | `0001 1010 0011` → `110100011` |
| `1101 0111 1110` a hexadecimal | `D7E` |
| `0x173A4C` a binario | `0001 0111 0011 1010 0100 1100` |
| `1111001010110110110011` a hexadecimal | `11 1100 1010 1101 1011 0011` → `3CADB3` (el grupo incompleto es el de más a la izquierda) |
| `110111100001` a hexadecimal | `1101 1110 0001` → `DE1₁₆` |

Para completar un grupo, el docente dice: "Siempre estamos asumiendo que podemos rellenar con cero para completar los cuatro dígitos binarios".[^91]

> **Ojo:** omitir los ceros de relleno al agrupar, o poner el relleno del lado equivocado. En octal y en hexadecimal "es importante notar los ceros a la izquierda"; en la parte fraccionaria se rellena a la derecha. El grupo con menos bits es el de más a la izquierda, en la parte entera.[^92]

> **Idea clave:** agrupar de a 3 bits da octal y de a 4 bits da hexadecimal, desde la coma hacia afuera. No hay cuentas: es una traducción de a bloques.

> **Probá vos:** hacé las conversiones del Práctico 0 (2026), Ej. 5: a) `100110111011₂` a hexadecimal; b) `B2CD₁₆` a binario; c) `38726₉` a base 3; d) `1101101001011₂` a octal. Solución en Practicar, Soluciones — Práctico 0 Ej. 5.[^93]

## Una base y su potencia: el caso general

La demostración de arriba no usa nada propio del 2: vale para cualquier base `g` y su potencia `gᵏ`. Cada grupo de K dígitos de base `g` es un dígito de base `gᵏ`. Las Notas desarrollan solo `8 = 2³` y `16 = 2⁴`, pero la formulación general se pide como pregunta en el Taller 0 y en Stallings 19.15.[^94]

Estos son los pares que aparecen en el curso.

```text
base 8  = 2³  →  3 bits por dígito       base 16 = 2⁴  →  4 bits por dígito
base 64 = 2⁶  →  6 bits por dígito       base 9  = 3²  →  2 dígitos de base 3 por dígito
base 16 = 4²  →  2 dígitos de base 4 por dígito
```

La base 64 se suele usar para imprimir contenido binario, porque todos los símbolos que representan dígitos son caracteres imprimibles. Para pasar de base 64 a base 2 o de hexadecimal a base 64 hace falta una tabla de símbolos, que viene en la letra del ejercicio. La idea es la de este capítulo con K = 6.[^95]

> **Preguntado en:** Examen julio 2022, pregunta 4: base 64 (`64 = 2⁶`, grupos de 6 bits), pasar `z8B+Z` de base 64 a base 2 y `0x5ACFD` de base 16 a base 64.[^96]

> **Probá vos:** resolvé la pregunta 4 del Examen julio 2022 (es la misma letra que el Ej. 8 del Práctico 0 (2026)), con `K = 6`. La letra del Ej. 8 incluye la tabla de símbolos. Solución en Practicar, Soluciones — Exámenes.[^97]

> **Para profundizar:** Stallings 8e (sec. 19.4) da tres razones para usar hexadecimal: es más compacto que el binario, en la mayoría de las computadoras los datos binarios ocupan un múltiplo de 4 bits, y la conversión es "extremely easy". Su Tabla 19.1 impresa trae mal el binario de 31 y de 255; la fe de erratas dice que 255 es `1111 1111` y 31 es `0001 1111`.[^98]

> **Control:** volvé en el sentido inverso. Si pasaste de binario a hexadecimal, expandí cada dígito a sus 4 bits y verificá que recuperás el binario de partida (menos los ceros de relleno).

[^82]: Clase 02 (2022) p005 `00:20:11`; Clase 02 (2014) p005 `00:20:24` ("te alcanza con escribir 8 dígitos hexadecimales"); Stallings 8e, sec. 19.4 (PDF 769). `32 / 4 = 8` verificado.
[^83]: Clase 02 (2022) p005 `00:20:11`.
[^84]: Demostración del módulo v4 (sec. 6.2), una lectura de la propiedad que las Notas enuncian sin demostrar; comprobada con Python para posiciones 0 a 5. Fuentes: `NOTAS` págs. 6–7; Clase 02 (2022) p006 `00:25:14`.
[^85]: `OF20` p004 `00:15:03`.
[^86]: `NOTAS` págs. 6–7; Clase 02 (2022) p007.
[^87]: `NOTAS` pág. 7; Clase 02 (2022) p006–p007; Clase 02 (2014) p005–p006.
[^88]: Clase 02 (2022) p006 `00:25:14`. La Tabla 1 es de `NOTAS` pág. 7.
[^89]: `NOTAS` pág. 7 ("Es importante notar los ceros a la izquierda en este proceso"). Ejemplo `DB86.A3h` de `NOTAS` pág. 7; las cuentas del octal, de `NOTAS` págs. 6–7, verificadas (`3123,763₈ = 829427/512`; `732₈ = 474`).
[^90]: Clase 02 (2022) p007; Clase 02 (2014) p006.
[^91]: `0x1A3` y `D7E`: Clase 02 (2022) p007 (la cita sobre rellenar con cero también). `0x173A4C` y `3CADB3`: Bryant 3e, sec. 2.1.1, impresa 72–73 (PDF 65–66). `DE1₁₆`: Stallings 8e, sec. 19.4, PDF 768–769 (impresa 19-6 y 19-7).
[^92]: `NOTAS` págs. 6–7; Clase 02 (2022) p007; `OF20` p004; Bryant 3e, sec. 2.1.1, impresa 72.
[^93]: Letra: `P26` pág. 1, Ej. 5.
[^94]: `NOTAS` págs. 6–7; Taller 0 pág. 2, "Cambio de base" 4 a); Stallings 8e, Problem 19.15 (PDF 770). Los pares son los del módulo v4 (R.3).
[^95]: `P26` pág. 2, Ej. 8 (la letra incluye la tabla de símbolos); `solExAC202207.pdf` (`EX22`), pág. 1.
[^96]: `EX22`, pág. 1 (Examen julio 2022, 22 de julio de 2022).
[^97]: Letras: `EX22` pág. 1, pregunta 4; `P26` pág. 2, Ej. 8 (idéntica).
[^98]: Stallings 8e, sec. 19.4, PDF 768–769 (impresa 19-6 y 19-7); `Material_Curso/Bibliografia/COA-Errata/Errata-COA8e-0911.pdf`, pág. 1, entrada "19-7 T19.1".

# Capítulo 8 · Aritmética en base b

## El mismo algoritmo de la escuela, con otro umbral

Sumar, restar o multiplicar en otra base se hace con el algoritmo de la escuela: columna por columna, de derecha a izquierda, llevando lo que no entra. Lo único que cambia es el umbral. En decimal se lleva 1 cuando la suma de una columna llega a 10; en base `b` se lleva 1 cuando llega a `b`, y se escribe lo que sobra.

En la resta, el préstamo es una unidad de la columna siguiente, que vale `b` en la columna actual: 16 en hexadecimal, 10 en decimal. La razón es la de siempre: `b` unidades de una posición equivalen a una unidad de la posición siguiente.[^99]

Para operar en una base distinta de la decimal hay dos formas. Una es usar una tabla de adición y otra de multiplicación de esa base, escritas en la misma base. La otra es trabajar directamente con el valor decimal de cada dígito, como pide Bryant, sin pasar por el decimal del número completo.[^100]

## Suma y resta en hexadecimal

Bryant plantea sumas y restas de hexadecimales "sin convertir a decimal ni a binario", y la solución del libro muestra cómo se lleva y cómo se toma prestado. Estos son dos de los cuatro ítems.[^101]

```text
A.  0x605C + 0x5  = 0x6061     C (12) + 5 = 17 = 1·16 + 1: se escribe 1 y se lleva 1.

D.  0x60FA − 0x605C = 0x9E     C (12) no cabe en A (10): se toma prestado 16 del segundo
                               dígito (F, 15, queda E, 14).
                               Dígito menos significativo: 16 + 10 − 12 = 14 = E.
                               Segundo dígito: E − 5 = 9.
```

> **Paso a paso:**
> 1. Sumá o restá dígito a dígito desde la derecha, con el valor decimal de cada dígito.
> 2. En una suma: si el resultado llega a la base, escribí el resto y llevá el cociente al dígito siguiente.
> 3. En una resta: si el dígito de arriba es menor, tomá prestada una base (16 en hexadecimal) del dígito siguiente.
> 4. Escribí el resultado en la misma base, sin pasar por decimal ni por binario.[^102]

## Suma en base 2 y "representable"

En base 2 es el mismo algoritmo, y es el que pide el examen. En cada columna sumás los dos bits y el acarreo que llega de la columna de la derecha. Una columna suma entre 0 y 3: si el total vale 2 o 3, escribís el resto de dividir entre 2 y llevás el cociente; si no, escribís el total y no llevás nada.

Cuando de la columna más significativa sale un acarreo 1, el resultado tiene un bit más que los sumandos. Eso decide si entra en el ancho que dice la letra: con enteros sin signo de `n` bits, un resultado de `n + 1` bits no es representable en `n` bits.[^103]

> **Paso a paso:**
> 1. Alineá los dos sumandos a la derecha. Si son tiras de 16 bits ya están alineadas; conviene agrupar de a 4 bits para no perder la cuenta.
> 2. Sumá de derecha a izquierda: bit + bit + acarreo que entra. Si el total es 0 o 1, se escribe y sale acarreo 0; si es 2 o 3, se escribe el resto de dividir entre 2 y sale acarreo 1.
> 3. Anotá el acarreo que sale de cada columna en una fila aparte.
> 4. Mirá el acarreo de la columna más significativa: si es 1, el resultado tiene un bit más.
> 5. Contestá lo que pide la letra: con enteros sin signo de `n` bits, un resultado de `n + 1` bits no es representable en `n` bits.
> 6. Controlá agrupando de a 4 bits y sumando en hexadecimal, o pasando los sumandos a decimal con potencias de 2. Los tres caminos tienen que coincidir.[^104]

La interpretación con signo (complemento a 2) cambia el criterio y es del módulo 03.

> **Ojo:** ignorar el acarreo que sale de la última columna. En una suma de tiras de largo fijo, ese acarreo agrega un bit al resultado y decide si entra en el ancho pedido.[^105]

> **Preguntado en:** Examen diciembre 2023, pregunta 1 a): sumar dos tiras de 16 bits como enteros sin signo e indicar si el resultado es representable.[^106]

> **Probá vos:** considerá las tiras `1010 1101 0110 1101` y `0110 1111 0000 1100`. Calculá su suma interpretándolas como enteros sin signo de 16 bits e indicá si el resultado es representable (Examen diciembre 2023, pregunta 1 a)). Solución en Practicar, Práctica guiada nivel 5, y la oficial en Practicar, Soluciones — Exámenes.[^107]

## Multiplicar y dividir por la base: la coma se corre

Como la base se escribe `10` en su propio sistema, multiplicar por `10` en base `b` corre la coma un lugar a la derecha, y dividir por `10` la corre un lugar a la izquierda. Con un entero equivale a agregar un cero a la derecha, o quitarlo.[^108]

```text
Base 2 (sobre el ejemplo de las Notas, pág. 3):
  1011,11₂ × 10₂ = 10111,1₂      (la coma corre un lugar a la derecha)
  1011,11₂ ÷ 10₂ = 101,111₂      (la coma corre un lugar a la izquierda)

Base 16 (obligatorio.asm, línea 13):
  7000h × 10h = 70000h           (se agrega un cero a la derecha)

Base 3 (paso 1 del método del Ej. 7):
  10₃ · 12₃ = 120₃        10₃ · 200,2₃ = 2002₃
```

> **Idea clave:** multiplicar o dividir por la base solo corre la coma. Por eso en hexadecimal `× 10h` agrega un cero a la derecha.

## Otras bases: tablas de adición y multiplicación

El Taller 0 propone trabajar "en otras bases sin pasar por la base decimal". Dice que "las operaciones entre números de base b se llevan a cabo conforme con las tablas de adición y multiplicación correspondientes a dicha base". Pide construir esas tablas para la base 5, y después sumar, multiplicar y dividir (hasta una cifra decimal) con aritmética de base 5.[^109]

La regla del umbral vale igual: en base 5 se lleva cuando una columna llega a 5. La multiplicación y la división se practican solo en base 5; no hay en las fuentes ejercicios reales de resta, multiplicación ni división directas en base 2.[^110]

> **Probá vos:** construí las tablas de adición y multiplicación de la base 5 y calculá `143₅ + 124₅` (Taller 0, "Aritmética de base b" 1 y 2 a)). Para la multiplicación y la división están los ítems b) y c). Solución en Practicar, Soluciones — Taller 0.[^111]

## Hallar la base de una igualdad (Ej. 6)

Hay ejercicios en los que la base es la incógnita. Cada número es un polinomio en la base desconocida `b`. La restricción de dígitos manda: `b` tiene que ser mayor que el dígito más grande de toda la igualdad.[^112]

> **Paso a paso:**
> 1. Escribí cada número como polinomio en `b`: `1234 = 1·b³ + 2·b² + 3·b + 4`; `13 = 1·b + 3`.
> 2. Aplicá la restricción: `b` es mayor que el dígito más grande de toda la igualdad.
> 3. Igualá los dos lados como polinomios y despejá `b`.
> 4. Quedate con las soluciones que cumplan el paso 2 y que estén entre las bases que admite la letra (8, 10 o 16).
> 5. Comprobá convirtiendo a decimal cada número con la base hallada.

Un ejemplo, el ítem b) del Ej. 6, `41 / 3 = 13`:

```text
Dígitos usados: 4, 1, 3        ⇒   b > 4
41ᵦ = 4b + 1      13ᵦ = b + 3      3 vale 3 en cualquier base

(4b + 1) / 3 = b + 3   ⇒   4b + 1 = 3b + 9   ⇒   b = 8

Comprobación: 41₈ = 33 ; 33 / 3 = 11 ; 13₈ = 8 + 3 = 11   ✔   y 8 está entre {8, 10, 16}.
```

> **Probá vos:** determiná las bases posibles en `1234 + 5432 = 6666` (Práctico 0 (2026), Ej. 6 a)). Solución en Practicar, Soluciones — Práctico 0 Ej. 6.[^113]

## Un sistema de ecuaciones en base 3 (Ej. 7)

El Ej. 7 pide resolver un sistema "trabajando en base 3": las cuentas se hacen con la aritmética de base 3 (sumar, restar, multiplicar y dividir en columnas con umbral 3), y el decimal queda solo como control al final.

> **Paso a paso:**
> 1. Recordá que en base 3 el `10` es la base (`10₃ = 3`) y elegí qué incógnita eliminar: conviene `y`.
> 2. Igualá los coeficientes de `y`: multiplicá una ecuación por `10₃` (corre la coma un lugar) y la otra por `2₃`, con la tabla de multiplicar de base 3 (`2·2 = 11`, `2·20 = 110`, `2·10 = 20`).
> 3. Restá las dos ecuaciones nuevas, en columnas y con préstamos de base 3.
> 4. Despejá `x` dividiendo y controlá multiplicando.
> 5. Sustituí `x` en la segunda ecuación original y despejá `y` (dividir por la base corre la coma un lugar a la izquierda).
> 6. Comprobá en las dos ecuaciones originales, siempre en base 3.[^114]

> **Probá vos:** resolvé el sistema `12·x = 2·y + 200,2` y `2·x − 20 = 10·y`, trabajando en base 3 (Práctico 0 (2026), Ej. 7). Solución en Practicar, Soluciones — Práctico 0 Ej. 7.[^115]

> **Control:** sumá en hexadecimal los grupos de 4 bits de una suma binaria, o pasá los sumandos a decimal con potencias de 2: los resultados tienen que coincidir.

[^99]: Taller 0 pág. 1; Bryant 3e, sec. 2.1.1, Practice Problem 2.4 (letra en impresa 75, PDF 68; solución en impresa 180, PDF 173). La explicación del umbral es una lectura del módulo v4 apoyada en `NOTAS` pág. 2.
[^100]: Taller 0 pág. 1 (objetivo "Trabajar en aritmética en una base distinta a la decimal"); Bryant 2.4, letra.
[^101]: Bryant 3e, Practice Problem 2.4, solución en impresa 180 (PDF 173). Los otros ítems son B (`0x605C − 0x20`) y C (`0x605C + 32`). Cuentas verificadas con `verif_01_v4.py`; el libro no desarrolla `16 + 10 − 12 = 14`, es cuenta del módulo v4.
[^102]: Taller 0 ("sin pasar por la base decimal"); Bryant 2.4, letra.
[^103]: `EX23D` pág. 1, pregunta 1 a); la redacción del método es del módulo v4.
[^104]: Método del módulo v4, II.5; control con Bryant 2.4.
[^105]: `EX23D`, letra de P1 a): "Indique si el resultado es representable".
[^106]: `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2023/solExAC202312-2.pdf`, pág. 1 (Examen diciembre 2023, 19 de diciembre de 2023). Las instrucciones dicen "DEBEN justificarse todas las respuestas." El ítem b) (complemento a 2) es del módulo 03.
[^107]: Letra: `EX23D` pág. 1.
[^108]: `NOTAS` pág. 3 (ejemplo `1011,11₂`); `OF20` p008 `00:35:14`; `ASM`, línea 13. Las cuentas con coma están verificadas con `verif_01_v4.py`; la presentación en estos términos es del módulo v4.
[^109]: Taller 0 pág. 1, "Aritmética de base b" 1) y 2).
[^110]: Anexo C.5 del módulo v4.
[^111]: Letra: `Taller0.pdf`, pág. 1.
[^112]: `NOTAS` págs. 2–3 (`b > aᵢ ≥ 0`). El método y el ejemplo son resolución del módulo v4, II.6 (el material no trae solución oficial del Ej. 6). En base 8 vale; en base 10 y 16 no, verificado.
[^113]: Letra: `P26` pág. 2, Ej. 6 a).
[^114]: Método del módulo v4, II.6; letra en `P26` pág. 2 (en `PRES25` pág. 21 aparece solo la letra).
[^115]: Letra: `P26` pág. 2, Ej. 7.

# Capítulo 9 · ¿Qué método uso?

## Cuatro preguntas, en este orden

Antes de calcular hay que decidir qué método usar. Se mira, en este orden: qué pide la letra, si una base es potencia de la otra, si hay parte fraccionaria y cuál de las dos bases es la decimal.

La agrupación de dígitos se mira primero porque es la que menos trabajo da: no hay cuentas. Entre el polinomio y las divisiones o multiplicaciones, la regla de las Notas es usar la aritmética que dominás: el polinomio para ir a base 10, y las divisiones o multiplicaciones sucesivas para salir de base 10.[^116]

```mermaid
flowchart TD
    T["Qué pide la letra"] --> Q0{"¿Hay que operar con<br/>los números?"}
    Q0 -- sí --> OP["Cap. 8: aritmética en base b<br/>(columnas, acarreo, préstamo)"]
    Q0 -- no --> QB{"¿Hay que hallar la base?"}
    QB -- sí --> II6["Cap. 8: polinomio con la base<br/>como incógnita (Ej. 6)"]
    QB -- no --> QC{"¿Una base es potencia de la otra?<br/>2-8, 2-16, 3-9, 4-16, 2-64"}
    QC -- sí --> AG["Cap. 7: agrupar o expandir<br/>dígitos (sin cuentas)"]
    QC -- no --> SP["Separar parte entera<br/>y parte fraccionaria"]
    SP --> QE{"Parte entera:<br/>¿el destino es la base 10?"}
    QE -- sí --> PE["Cap. 3: polinomio característico"]
    QE -- "no, el origen es 10" --> DV["Cap. 4: divisiones sucesivas"]
    QE -- "ninguna es 10" --> NN["Operar en la base elegida<br/>o pasar por base 10"]
    SP --> QF{"Parte fraccionaria:<br/>¿el destino es la base 10?"}
    QF -- sí --> PF["Cap. 5: polinomio auxiliar"]
    QF -- "no, origen 10" --> MS["Cap. 5 y 6: multiplicar<br/>y criterio de parada"]
```

Cuando ninguna de las bases es decimal, las Notas ofrecen operar directamente en la base elegida o, "por simplicidad", pasar primero por decimal y después a la base final. Para la parte fraccionaria, las Notas desarrollan solo los casos en que una de las bases es la decimal: con ninguna base decimal no hay un ejemplo en las fuentes.[^117]

## La letra dice, entonces uso

Esta tabla traduce la redacción de consignas reales al método.[^118]

| La letra dice | Método | Capítulo |
|---|---|---|
| "Convertir a base 10 los siguientes números" (Práctico 0 (2026), Ej. 2 y 3) | Polinomio característico con aritmética decimal | 3 |
| Pasar de decimal a base 2 o 16 (Práctico 0 (2026), Ej. 1 a), b), c), d), e), g), h)) | Divisiones sucesivas | 4 |
| "determinar si se pueden representar de forma exacta" (Práctico 0 (2026), Ej. 4) | Enteros por divisiones, fracción por multiplicaciones con criterio de parada, base 16 por agrupación | 4, 5, 6 y 7 |
| "100110111011₂ a hexadecimal", "38726₉ a base 3", base 64 (Práctico 0 (2026), Ej. 1 f), i), j), k); Ej. 5; Ej. 8) | Agrupar o expandir dígitos | 7 |
| "Utilizando aritmética de base 5 realizar las siguientes operaciones" (Taller 0); "Calcule la suma de ambos números interpretándolos como entero sin signo de 16 bits" (Examen diciembre 2023, P1 a)) | Aritmética de columnas en la base | 8 |
| "Determine las posibles bases de los números en cada operación" (Práctico 0 (2026), Ej. 6) | Polinomio con la base como incógnita | 8 |
| "Resuelva el siguiente sistema de ecuaciones trabajando en base 3" (Práctico 0 (2026), Ej. 7) | Eliminación con aritmética de base 3 | 8 |
| "Justifique qué procedimiento utilizaría", "Explique un algoritmo para convertir..." (preguntas teóricas) | Teoría de los capítulos 3 y 6 | 3 y 6 |

> **Idea clave:** primero mirá si una base es potencia de la otra (agrupar). Si no, usá el polinomio para ir a decimal y las divisiones o multiplicaciones para salir de decimal.

> **Control:** en todos los casos se comprueba volviendo con el método inverso. El polinomio sirve de control de las divisiones.[^119]

> **Probá vos:** antes de calcular, decidí el método para cada ítem del Práctico 0 (2026), Ej. 1 a) a k): `64₁₀` a base 2, `63₁₀` a base 2, `56₁₀` a base 16, `722₁₀` a base 16, `90₁₀` a base 2, `1011₂` a base 16, `90₁₀` a base 16, `65535₁₀` a base 16, `101₁₆` a base 2, `CAFE₁₆` a base 2 y `10000₂` a base 16. Después resolvelos. Solución en Practicar, Soluciones — Práctico 0 Ej. 1.[^120]

[^116]: `NOTAS` págs. 3–7 (Casos A y B, agrupación); Taller 0 págs. 1–2 (métodos de cambio de base y aritmética); letras del Práctico 0 (2026), `P26` págs. 1–2. El diagrama es del módulo v4 (II.0).
[^117]: `NOTAS` pág. 5.
[^118]: Módulo v4, II.0. Cada fila cita la letra: `P26` págs. 1–2; Taller 0; `EX23D` pág. 1.
[^119]: `OF20` p004.
[^120]: Letra: `P26` pág. 1, Ej. 1 a) a k).

# Capítulo 10 · Del papel al Laboratorio 1

## Las constantes de `obligatorio.asm`

El laboratorio es el lugar donde ves las bases en un programa real. Las constantes del ensamblador están en hexadecimal porque son patrones de bits y direcciones, y escribirlas en decimal ocultaría su estructura.

El archivo usa las dos notaciones hexadecimales del capítulo 1: el prefijo `0x` (línea 10) y el sufijo `h` (línea 13).[^121]

Estas son líneas del archivo, con su número de línea:[^122]

```asm
10: VACIO equ 0x8000
13: #define ES 7000h
49: AREA_MEMORIA equ 4096; 4096 bytes de memoria (2048 palabras de 16 bits)
58:     mov ax, VACIO         ; Valor a inicializar en la memoria
148:     cmp CX, VACIO  ; Compara si el valor es VACIO
```

## Convertir las constantes

Con las herramientas de este módulo, estas constantes se leen sin calculadora.[^123]

| Constante | Conversión |
|---|---|
| `VACIO equ 0x8000` (línea 10) | Dígitos `8 0 0 0` → con la Tabla 1, `1000 0000 0000 0000₂`. Como entero sin signo de 16 bits vale `8·16³ = 32768 = 2¹⁵`. |
| `AREA_MEMORIA equ 4096` (línea 49) | `4096 = 2¹²`. Para `x = 2ⁿ` con `n = i + 4j` se escribe un dígito inicial (1, 2, 4 u 8 según `i`) seguido de `j` ceros hexadecimales. Acá `n = 12 = 0 + 4·3`, entonces `0x1000`. El comentario dice "2048 palabras de 16 bits" (4096 / 2). |
| `#define ES 7000h` (línea 13) | `7000h = 0111 0000 0000 0000₂`. Multiplicar por `10h` agrega un cero a la derecha: `7000h × 10h = 70000h`. |

Esto último es el capítulo 8: `10` es la base escrita en su propio sistema, y multiplicar por la base agrega un cero. En el módulo 11, esa cuenta es la de la dirección física, segmento × 16.[^124]

> **Ojo:** `0x8000` es un patrón de 16 bits con el bit más significativo en 1. Como entero sin signo vale 32768, pero su lectura con signo (complemento a 2) no es esa y es del módulo 03.[^125]

> **Idea clave:** en el ensamblador, el hexadecimal es la forma de escribir patrones de bits: cada dígito son 4 bits, y la Tabla 1 los traduce.

## Cómo se escriben las constantes en C

Los lenguajes de programación permiten escribir constantes en distintas bases, y como el mismo texto `10` puede significar 10, 16, 8 o 2, hace falta un prefijo. El curso adopta el de C para el hexadecimal. Los ensambladores antiguos escribían el hexadecimal empezando con un dígito y terminando en `H` (por ejemplo `0FA5H`), y "más modernamente se adoptó la anotación que usa el lenguaje C": `0x`.[^126]

| Base | Prefijo en C | Ejemplo de la diapositiva |
|---|---|---|
| Hexadecimal | `0x` | `0x10` |
| Decimal | no requiere prefijo | `10000` |
| Octal | `0` | `020` |
| Binario | `0b` o `0B` | `0b10000` |

Las letras A a F pueden ir en mayúsculas o minúsculas (`0xFA1D37B`, `0xfa1d37b`).[^127]

> **Ojo:** escribir un cero a la izquierda en una constante de C. El prefijo `0` indica octal: `020` es `2·8 = 16` en decimal.[^128]

> **Control:** para cualquier constante, convertila a binario con la Tabla 1 y volvé. `0x8000` tiene que dar `1000 0000 0000 0000₂` y `32768`.

[^121]: `NOTAS` pág. 3; Clase 02 (2022) p006 `00:25:14`: "si no hay ninguna indicación, el número está representado en decimal".
[^122]: `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm`, líneas 10, 13, 49, 58 y 148, cotejadas con el archivo real el 2026-11-25. En el módulo v4 se agregaron comentarios propios a algunas líneas; acá se muestran sin ellos.
[^123]: Conversiones del módulo v4 (sec. 8), verificadas con `verif_01_v4.py`; regla de las potencias de 2 en hexadecimal: Bryant 3e, sec. 2.1.1 (impresa 73).
[^124]: `Laboratorio1/Documentacion/CONCEPTOS_DE_8086.md`, sec. 2 (documentación propia del proyecto, no del curso): `ES:0000h` corresponde a la dirección física `0x70000`. Se desarrolla en `11_Arquitectura_Intel_x86.md`.
[^125]: Módulo v4, sec. 8 y 1.6.
[^126]: `PRES25` pág. 18 (= `PRES23` pág. 10); Clase 02 (2022) p006 `00:25:14–00:30:13`.
[^127]: Bryant 3e, sec. 2.1.1, impresa 72.
[^128]: `PRES25` pág. 18 (`020` es octal); la cuenta `2·8 = 16` es del módulo v4.

# Capítulo 11 · Ficha de repaso

## Qué entender y qué automatizar

**Para poder explicarlo, no solo aplicarlo:**

- Un numeral en base `b` es el polinomio característico escrito sin las potencias, y la base se escribe `10` en cualquier sistema.
- Las divisiones sucesivas entregan los dígitos de derecha a izquierda, porque el resto es el dígito de peso `b⁰`. Las multiplicaciones sucesivas los entregan de izquierda a derecha, porque la parte entera del producto es el dígito de peso `b⁻¹`.
- Agrupar dígitos funciona porque cada grupo de `K` dígitos es un dígito de base `bᴷ`.
- Una fracción irreducible termina en base `b` solo si los factores primos de su denominador dividen a `b`; si no termina, es periódica.
- Valor, numeral y patrón de bits de largo fijo son cosas distintas.[^129]

**Para hacerlo a mano sin pensar:**

- Las potencias de 2, como mínimo hasta `2⁸` y mejor hasta `2¹⁶`.
- La Tabla 1, binario y hexadecimal.
- La división entera con resto y la lectura de los restos de abajo hacia arriba.
- Restar el dígito entero antes de volver a multiplicar, y decidir el corte mirando el residuo fraccionario.
- Sumar en columnas con acarreo y restar con préstamo en la base que pida la letra.[^130]

## Tabla de métodos

| Situación | Método | Aritmética | Se corta cuando | Capítulo |
|---|---|---|---|---|
| Entero, de cualquier base a base 10 | Polinomio característico | La del destino (decimal) | Se evaluaron todos los términos | 3 |
| Entero, de base 10 a otra base | Divisiones sucesivas entre la base destino | La del origen (decimal) | El cociente es menor que la base (o es 0 con una división más); los restos se leen de abajo hacia arriba | 4 |
| Fracción, de cualquier base a base 10 | Polinomio auxiliar `P(x)` con `x = B⁻¹` | La del destino (decimal) | Se evaluaron todos los términos | 5 |
| Fracción, de base 10 a otra base | Multiplicaciones sucesivas por la base destino | La del origen (decimal) | El residuo fraccionario vale 0, aparece un período, lo fija la letra o se llegó a un número razonable de cifras | 5 y 6 |
| De base `b` a base `bᴷ` y al revés | Agrupar o expandir dígitos | Ninguna (traducción de a bloques) | Se agotan los dígitos; relleno a la izquierda en la parte entera y a la derecha en la fraccionaria | 7 |
| Sumar o restar en base `b` | Columnas con acarreo (suma) y préstamo de una base (resta) | La de la base `b` | Se agotan las columnas; mirar el acarreo de la última | 8 |
| Multiplicar o dividir por la base | La coma se corre un lugar | La de la base `b` | — | 8 |
| Hallar las bases que cumplen una igualdad | Polinomio con la base como incógnita, con la restricción de dígitos | — | Se comprueba con la base hallada | 8 |

## Potencias de 2 y Tabla 1

| n | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| 2ⁿ | 1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 |

| n | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|
| 2ⁿ | 512 | 1024 | 2048 | 4096 | 8192 | 16384 | 32768 | 65536 |

| Atajo | Cuenta |
|---|---|
| `2¹⁴` | `16 · 1024` |
| `2¹⁶` | `256 · 256` |
| `2²⁰` | `(2¹⁰)²` |
| `2¹⁰` | `1024` ("K") |

**Tabla 1** (binario ↔ hexadecimal)

| Binario | Hex | Binario | Hex | Binario | Hex | Binario | Hex |
|---|---|---|---|---|---|---|---|
| 0000 | 0 | 0100 | 4 | 1000 | 8 | 1100 | C |
| 0001 | 1 | 0101 | 5 | 1001 | 9 | 1101 | D |
| 0010 | 2 | 0110 | 6 | 1010 | A | 1110 | E |
| 0011 | 3 | 0111 | 7 | 1011 | B | 1111 | F |

| Base | Es una potencia de… | Cada dígito equivale a |
|---|---|---|
| 8 | `2³` | 3 bits |
| 16 | `2⁴` | 4 bits |
| 64 | `2⁶` | 6 bits |
| 9 | `3²` | 2 dígitos de base 3 |
| 16 | `4²` | 2 dígitos de base 4 |

## Criterios de parada y tipo de resultado

Al convertir una fracción, se para cuando el residuo fraccionario vale 0, cuando se identifica el período, cuando lo fija la letra ("siempre hay que leer la letra") o cuando se llegó a un número razonable de cifras: ni 2 ni 50.[^131]

| Tipo | Cuándo | ¿Vale exactamente el número? | Ejemplo |
|---|---|---|---|
| Finita | El residuo fraccionario llega a 0 | Sí | `0,25 = 0,01₂` |
| Periódica exacta | No termina, pero se marcó el período | Sí | `16,16 = 10,28F5C̄₁₆` |
| Aproximada | Se cortó con residuo no nulo y sin marcar el período | No | `16,16 ≈ 10000,001010001₂` (9 cifras) |

Para saber de antemano si termina: la fracción irreducible `p/q` es finita en base `b` si y solo si todo factor primo de `q` divide a `b`.

## Errores críticos

Los que más cuestan:[^132]

1. Leer los restos de las divisiones en el orden en que salen: hay que leerlos de abajo hacia arriba.
2. Olvidar restar el dígito entero antes de volver a multiplicar.
3. Cortar "porque el producto da 0" en lugar de mirar el residuo fraccionario.
4. No marcar el período, o presentar como exacta una expresión cortada con residuo no nulo.
5. Perder los ceros de relleno al agrupar, o rellenar del lado equivocado un grupo incompleto.
6. Confundir base de origen y de destino: las Notas, el Taller 0 y el examen de julio 2024 las nombran distinto.
7. Ignorar el acarreo que sale de la última columna al sumar tiras de largo fijo.
8. Controlar el ítem B de Bryant 2.1 con la solución del libro: no es el mismo número que la letra.
9. Escribir un cero a la izquierda en una constante de C: indica octal.

> **Control:** cerrá este cuadernillo, contestá por escrito las preguntas de autoevaluación de Practicar sin mirar, y recién después compará con las respuestas. Si una no sale, volvé al capítulo que corresponde y repetila más tarde.

[^129]: Cierre R.1 del módulo v4 (`Material_Estudio_Personalizado/01_Sistemas_de_Numeracion.md`), con las secciones de los capítulos 1, 4, 5, 6 y 7 que lo sustentan.
[^130]: Clase 02 (2022) p003 pide memorizar las potencias de 2 "hasta la potencia de 2 a la 8".
[^131]: `OF20` p007 `00:30:11`; clasificación del módulo v4 (sec. 5.3).
[^132]: Módulo v4, II.8 y R.5. Bryant 2.1: letra en impresa 73; la solución del libro, en impresa 179, no corresponde al mismo número que la letra B (ver Practicar).
