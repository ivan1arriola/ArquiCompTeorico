---
modulo: "03"
titulo: "Representación interna de datos"
edicion: "Aprender"
bajada: "Cómo se representan en bits los caracteres, los enteros, los decimales y los reales: ASCII y Unicode, VAS, Ca1, desplazamiento, Ca2, BCD, punto fijo, IEEE 754 y su aritmética."
---

# Capítulo 0 · Antes de empezar

## Para qué sirve este tema

Una computadora no guarda números, letras ni imágenes: guarda tiras de bits. Este tema responde una pregunta que parece simple y no lo es: dada una tira de bits, ¿qué representa? Y al revés: dado un dato, ¿qué tira de bits lo representa y qué pasa cuando no entra?

El docente avisa desde la primera clase que el tema cuesta:

> **El docente:** "es uno de los temas complejos que tiene este curso" — Clase 03 (2022)[^1]

La dificultad que señala es una sola, y atraviesa todo el módulo: no es lo mismo un número que la representación de ese número en la computadora.

> **El docente:** "lo que es un número y lo que es la representación de un número en la computadora" — Clase 03 (2022)[^2]

Las Notas lo plantean como el estudio de cómo se construyen las representaciones de los distintos tipos de datos a partir de códigos binarios, o sea, de estructuras de bits.[^3] Los errores de transmisión del módulo anterior no se tratan acá: el docente aclara que de ahora en más se piensa siempre en sistemas de distancia 1.[^4]

| Dónde | Qué se usa de este tema |
|---|---|
| Módulo 02, Códigos y errores | Es el puente: el módulo 02 agrega redundancia a un código; este módulo define los códigos de base (caracteres, enteros, reales).[^5] |
| Módulos siguientes de la CPU | El hardware calcula siempre las banderas carry y overflow, sin saber qué representación estás usando. Interpretarlas es tarea del programador (capítulo 5).[^6] |
| Programas en C | El Práctico 2 y el Taller 2 piden manipular la representación interna desde C, con `char`, `short`, `int` y operadores de bits (capítulo 11).[^7] |
| Módulo de Memorias | Hay problemas de ROM cuyo contenido es una representación (Examen julio 2025, problema 1; Parcial 2023, pregunta 1). Se nombran acá y se resuelven en ese módulo.[^8] |

## Qué tenés que lograr

El bloque "Representación interna de datos" de los objetivos oficiales es de nivel [Evaluación], y tiene siete objetivos. Dicho en llano, al terminar tenés que poder:[^9]

| N.º | Objetivo | Verbo | Capítulos |
|---|---|---|---|
| 1 | Reconocer ASCII y Unicode y saber para qué sirve cada uno | [Recordar] | 1 |
| 2 | Explicar los enteros BCD, valor absoluto y signo (VAS), desplazamiento, complemento a 1 (Ca1) y complemento a 2 (Ca2): su rango, si el cero es único y si conservan el orden | [Comprender] | 4, 5, 6 |
| 3 | Hacer aritmética con enteros: sumar, restar, multiplicar y detectar overflow | [Aplicar] | 3, 5 |
| 4 | Recordar los algoritmos de punto fijo y del estándar IEEE 754 | [Recordar] | 7, 8 |
| 5 | Calcular el error de representación en punto fijo y en punto flotante | [Aplicar] | 7, 9 |
| 6 | Sumar, restar, multiplicar y dividir en punto flotante | [Aplicar] | 9 |
| 7 | Convertir entre representaciones | [Aplicar] | 3, 4, 5, 7, 8, 12 |

Los objetivos [Aplicar] se practican: los capítulos de cálculo terminan con ejercicios reales del curso (los recuadros Probá vos), y todos tienen su solución en Practicar, capítulo 6.

## Qué se pregunta en los exámenes

El tema aparece en parciales y exámenes de muchos años, en preguntas y en problemas. Esta es la lista de ítems reales que se trabajan en este módulo; en Practicar están con su letra y su solución.[^10]

| Examen o parcial | Qué pide |
|---|---|
| Parcial 2026, pregunta 1 | Punto flotante de media precisión: 9,75 + 1,375. |
| Parcial 2026, pregunta 2 | Valor absoluto de un número de 3 bits en Ca2 (de este módulo, solo la tabla). |
| Parcial 2026, pregunta 3 | Banderas de un número de media precisión, en C. |
| Parcial 2025, pregunta 1 | Tiras de media precisión y su suma. |
| Parcial 2024, pregunta 1 | Rangos de VAS, Ca2 y desplazamiento. |
| Parcial 2024, ejercicio 1 | Suma de punto fijo en C con las banderas Z, V y N. |
| Parcial 2023, pregunta 4 | Representar −128 y 2⁻¹⁷ en media precisión. |
| Parcial 2022, pregunta 4 | Representar −126 en VAS, Ca2 y desplazamiento, y ver si −128 entra. |
| Parcial 2020, pregunta 1 | La fracción 1/3 en punto flotante y su error. |
| Parcial 2016, pregunta 1 | Interpretar la tira `1100100011000000` de varias maneras. |
| Examen febrero 2026, pregunta 2 | Suma en IEEE de simple precisión; desnormalizados. |
| Examen febrero 2025, pregunta 1 | La función `short2BCD`, en C. |
| Examen diciembre 2024, pregunta 3 | Rangos de Ca1, Ca2 y desplazamiento. |
| Examen diciembre 2023, pregunta 1 | Una suma de 16 bits como natural y como Ca2. |
| Examen febrero 2023, pregunta 1 | El mínimo 2ⁱ representable. |
| Examen diciembre 2022, pregunta 1 | Comparar números IEEE. |
| Examen diciembre 2017, pregunta 4 | Reordenar una suma en Ca2. |
| Examen febrero 2017, pregunta 2 | Los bits C y V con `ADD AL, BL`. |
| Examen julio 2015, pregunta 2 | Clasificar números de media precisión. |

Las instrucciones de los exámenes dicen que no se puede usar material ni calculadora.[^11] Por eso las cuentas de este módulo se hacen a mano.

## Qué tenés que saber de antes

| Lo que ya sabés | Para qué lo vas a usar |
|---|---|
| Pasar entre decimal, binario y hexadecimal (módulo 01) | Todas las representaciones son tiras de bits que se escriben en hexa. |
| Sumar y restar en base 2, con acarreo y préstamo (módulo 01) | Es el algoritmo que usa el hardware para todo. |
| Multiplicar por la base corre la coma (módulo 01) | Es la base del punto fijo y del punto flotante. |
| Pasar fracciones a binario con multiplicaciones sucesivas (módulo 01) | Sirve para escribir la mantisa. |
| AND, OR, XOR y NOT bit a bit | Se usan en el complemento y en los programas en C. |

## El mapa del módulo

> **Figura:** mapa conceptual del módulo

```mermaid
flowchart TD
    B["Tira de bits"] --> C["Caracteres:<br/>ASCII, tablas de 8 bits, Unicode"]
    C --> S["Strings"]
    B --> N["Naturales"]
    N --> E["Enteros con signo:<br/>VAS, Ca1, desplazamiento, Ca2"]
    E --> D["Decimal y BCD"]
    E --> F["Punto fijo"]
    E -->|"exponente"| P["Punto flotante IEEE 754"]
    F --> M["Moneda"]
    P --> O["Operaciones y pérdida de precisión"]
    E --> A["Aritmética y banderas<br/>C, V, Z, N"]
```

[^1]: Clase 03 (2022) p001 (`00:00:01 – 00:05:00`), `Material_Curso/OpenFING/Teorico_2022/2022_clase_03_representacion_interna_datos_1.md`.
[^2]: Clase 03 (2022) p001 (`00:00:01 – 00:05:00`), mismo archivo.
[^3]: `NOTAS03` pág. 2, sec. 3.1 (`Material_Curso/Temario/03_Representacion_interna_de_datos/Notas_03_Representacion_Interna_de_Datos_2026_v5.pdf`).
[^4]: Clase 03 (2022) p001 (`00:00:01 – 00:05:00`): "vamos siempre a considerar que son sistemas de distancia 1".
[^5]: `NOTAS03` pág. 2, sec. 3.1; módulo 02 de esta edición, capítulo 0.
[^6]: Clase 04 (2022) p006 (`00:25:14 – 00:30:14`), `Material_Curso/OpenFING/Teorico_2022/2022_clase_04_representacion_interna_datos_2.md`: "la CPU en particular que vamos a presentarles dentro de unas clases".
[^7]: `Practico02.pdf` y `2026-Taller02-punto-flotante-y-programas.pdf`, ambos en `Material_Curso/Temario/03_Representacion_interna_de_datos/`.
[^8]: `Proyecto/Verificaciones/03_Representacion_interna_de_datos/plan_edicion_03.md` §8: Examen julio 2025, problema 1, y Parcial 2023, pregunta 1.
[^9]: `Material_Curso/General/ObjetivosdeaprendizajeArquitectura2026.pdf`, pág. 1, bloque "Representación interna de datos [Evaluación]". La columna de capítulos es de esta edición.
[^10]: Letras y soluciones en `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/` y `.../Letras y soluciones - Exámenes Anteriores-20261125/`. Archivos y páginas exactos en Practicar, capítulo 4. El detalle de cada ítem está en `plan_edicion_03.md` §7.
[^11]: Por ejemplo `solExAC202602.pdf` (`Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2026/`), pág. 1: "No puede utilizar material ni calculadora".

# Capítulo 1 · Caracteres

## Un carácter también es un número

Las Notas llaman caracteres a los símbolos del lenguaje natural escrito: letras, números, signos de puntuación y símbolos especiales. Para guardarlos hace falta un acuerdo que asigne a cada símbolo una tira de bits. Ese acuerdo es un sistema de codificación de caracteres, y ha habido muchos, porque dependen de los idiomas y de las regiones donde se usan.[^12]

> **Idea clave:** un carácter se guarda como un número, su código. Qué letra se ve depende de la tabla que se use para leer ese número.

Las Notas cuentan la historia en tres etapas, que conviene tener ordenadas:[^13]

| Etapa | Código | Idea |
|---|---|---|
| Origen | ASCII, 7 bits | Inglés norteamericano, números y símbolos |
| Años 80 y 90 | Tablas de 8 bits: IBM437, ISO-8859-1 | Los primeros 128 valores son el ASCII; los otros 128 llevan los caracteres de cada región |
| Hoy | Unicode (ISO 10646), con UTF-8 y UTF-16 | Un solo código para todos los idiomas escritos |

## ASCII

El ASCII (*American Standard Code for Information Interchange*) es un código de 7 bits, o sea 128 valores posibles. Especifica las letras y los símbolos del inglés norteamericano, más los números.[^14]

> **Figura:** cómo se reparten los 128 valores del ASCII

| Grupo | Cantidad | Códigos |
|---|---|---|
| Caracteres de control | 32 (los primeros) | `00h` a `1Fh` |
| Símbolos especiales | 34 | espacio, `!`, `#`, `$`, `%`, `/`, `&`, `+`, `-`, `*`, etc. |
| Dígitos decimales | 10 | `30h` a `39h` |
| Letras mayúsculas | 26 | `41h` a `5Ah` |
| Letras minúsculas | 26 | `61h` a `7Ah` |

Los caracteres de control no se imprimen: se usan en la comunicación de datos y para dar formato a textos en impresoras y pantallas.[^15] Las Notas listan algunos:

| Código | Nombre | Para qué sirve |
|---|---|---|
| `00h` | NUL | Ausencia de información; carácter de relleno |
| `02h` / `03h` | STX / ETX | Comienzo y fin de un texto |
| `06h` / `15h` | ACK / NAK | Respuesta afirmativa o negativa en comunicaciones |
| `0Ah` | LF | Pasar a la línea siguiente |
| `0Ch` | FF | Pasar a la página siguiente |
| `0Dh` | CR | Volver a la primera posición de la línea |
| `11h` / `12h` | DC1 / DC2 | Dispositivo libre / ocupado |
| `1Bh` | ESC | Comienzo de una secuencia de escape |

Para leer la tabla del ASCII, las columnas son los 3 bits más significativos del código y las filas son los 4 bits menos significativos. El código de un carácter es entonces el número de su columna seguido del de su fila. Así se muestran, en general, todos los sistemas de codificación de caracteres.[^16]

> **Figura:** cómo se arma el código de un carácter con la tabla de las Notas

| Parte del código | Se lee en | Ejemplo con los dígitos |
|---|---|---|
| 3 bits más significativos | La columna | Los dígitos están en la columna `3` |
| 4 bits menos significativos | La fila | El `0` está en la fila `0` y el `9` en la fila `9` |
| Código completo | Columna y fila juntas | `30h` a `39h` |

Los dígitos tienen una regla útil: en 8 bits, el `0` se codifica `00110000`, el `1` se codifica `00110001` y así hasta el `9`, que se codifica `00111001`.[^17] Esto es lo que usa la representación decimal del capítulo 6.

> **El docente:** "Pero la gracia es que el ASCII es lo más universal que existe." — Clase 03 (2022)[^18]

Lo dice a propósito de los RFC de Internet, que por definición se escriben solo en ASCII.

> **Ojo:** el ASCII no tiene la Ñ, ni las letras acentuadas, ni los signos "¿" y "¡".[^19] Esa es la limitación que llevó a las tablas de 8 bits.

> **Ojo:** en la Tabla 1 de las Notas, la columna 7 empieza bien con `p` (`70h`), pero en las filas 1 a A muestra mayúsculas (`Q` a `Z`) donde van minúsculas. El texto de la misma página dice que las minúsculas van de `61h` a `7Ah`, así que de `71h` a `7Ah` son `q` a `z`.[^20]

## Las tablas de 8 bits

Para atacar el problema de los idiomas se propusieron dos mecanismos:[^21]

1. Modificar el ASCII de 7 bits adaptándolo a cada lengua, sustituyendo algunos símbolos por los que faltan. EPSON lo hizo en sus impresoras y se volvió un estándar de facto: hay un "ASCII español", uno "francés", uno "inglés de Inglaterra".
2. Usar un código de 8 bits cuyos primeros 128 valores coincidan con el ASCII y cuyos 128 restantes representen caracteres de varios idiomas.

Dos ejemplos de la segunda familia están en las Notas:

| Código | Qué agrega en los 128 valores más altos | Dónde se usó |
|---|---|---|
| IBM437 (CP437, *Code Page 437*) | Letras y símbolos de otros idiomas y caracteres gráficos para dibujar recuadros | Primeras computadoras personales de IBM; es la versión usada en la mayoría de los idiomas de Occidente[^22] |
| ISO-8859-1 | Caracteres de los idiomas de Europa Occidental; las filas `80` y `90` las agrega Windows-1252 (Windows Latin-1) | Forma más difundida en los 80 y los 90, adoptada por la IANA y usada en UNIX; Windows-1252 se usó en Windows hasta Windows 95[^23] |

> **Idea clave:** en las tablas de 8 bits el ASCII queda adentro sin cambios: un texto solo en inglés se codifica igual. Lo que cambia es qué significan los códigos con el bit más significativo en 1.

## Unicode

Hoy la tendencia es el UCS (*Universal Character Set*), la parte de caracteres del proyecto Unicode, que la ISO adoptó como ISO 10646. Pretende codificar texto y toda clase de símbolos (matemáticas, lingüística, lenguajes de programación) y da soporte a casi todos los lenguajes escritos conocidos.[^24]

El UCS asocia a cada carácter un **punto de código** (*code point*), que es un valor numérico. Los primeros 127 coinciden con el ASCII original.[^25] El punto de código es una cosa y su codificación en bytes es otra: se codifica de varias formas, y las más usadas son UTF-16 y UTF-8.

| Codificación | Largo | Detalle |
|---|---|---|
| UTF-16 | Variable: 2 o 4 bytes (mínimo 16 bits) | Es la que usa Windows en sus versiones actuales |
| UTF-8 | Variable: de 1 a 6 bytes (en la práctica hasta 3); mínimo 8 bits | Compatible con ASCII; es obligatoria en sitios y navegadores de Internet |

El UTF-8 asigna bytes según el rango del punto de código. Los puntos de código del ASCII ocupan un solo byte, y por eso un texto que solo tenga caracteres ASCII tiene la misma representación en ASCII que en UTF-8.[^26]

> **Figura:** codificación UTF-8 de los puntos de código (`x` es un bit del punto de código)

| Rango de puntos de código | Bytes | Patrón de bits |
|---|---|---|
| `U-00000000` a `U-0000007F` | 1 | `0xxxxxxx` |
| `U-00000080` a `U-000007FF` | 2 | `110xxxxx 10xxxxxx` |
| `U-00000800` a `U-0000FFFF` | 3 | `1110xxxx 10xxxxxx 10xxxxxx` |
| `U-00010000` a `U-001FFFFF` | 4 | `11110xxx 10xxxxxx 10xxxxxx 10xxxxxx` |
| `U-00200000` a `U-03FFFFFF` | 5 | `111110xx 10xxxxxx 10xxxxxx 10xxxxxx 10xxxxxx` |
| `U-04000000` a `U-7FFFFFFF` | 6 | `1111110x 10xxxxxx 10xxxxxx 10xxxxxx 10xxxxxx 10xxxxxx` |

El primer byte dice cuántos bytes tiene el carácter: empieza con `0` si es uno, y con tantos unos seguidos como bytes tenga si son más. Los bytes siguientes siempre empiezan con `10`.

> **Ojo:** el ASCII y el UTF-8 coinciden solo para los caracteres del ASCII. Un carácter como la Ñ no es ASCII: en UTF-8 ocupa más de un byte.

> **Para profundizar:** las Notas muestran, a modo de ejemplo, la tabla de Unicode para la lengua tibetana (Tabla 4), con los dígitos más significativos del punto de código en las columnas. No hace falta memorizarla: es el mismo esquema de columnas y filas del ASCII.[^27]

> **Probá vos:** Presentación del Práctico 2, diapositiva "Asignaciones": ¿qué valor binario se guarda en `char num = 97;` y en `char letra = 'a';`? Solución en Practicar, capítulo 6.

> **Control:** sin mirar, ¿cuántos bits tiene el ASCII y cuántos valores distintos permite? ¿Qué parte del código dice que algo es un dígito, una mayúscula o una minúscula?

> **Preguntado en:** ninguno de los ítems de exámenes elegidos para este módulo pregunta ASCII o Unicode de forma directa. El objetivo oficial es [Recordar].

[^12]: `NOTAS03` pág. 2, sec. 3.2.1.
[^13]: `NOTAS03` pág. 2, sec. 3.2.1 (ISO-8859-1 en los 80 y 90; tendencia al UCS) y págs. 3–4, sec. 3.2.2 y 3.2.3.
[^14]: `NOTAS03` pág. 2, sec. 3.2.2.
[^15]: `NOTAS03` págs. 2–3, sec. 3.2.2: 10 dígitos (`30h` a `39h`), 26 mayúsculas (`41h` a `5Ah`), 26 minúsculas (`61h` a `7Ah`), 34 símbolos especiales y 32 caracteres de control.
[^16]: `NOTAS03` pág. 3, sec. 3.2.2 (Tabla 1 - Código ASCII).
[^17]: `NOTAS03` pág. 14, sec. 3.5.5.
[^18]: Clase 03 (2022) p007 (`00:30:12 – 00:35:12`), `Material_Curso/OpenFING/Teorico_2022/2022_clase_03_representacion_interna_datos_1.md`.
[^19]: `NOTAS03` pág. 3, sec. 3.2.2.
[^20]: `NOTAS03` pág. 3, Tabla 1 (columna 7) y texto de la misma página: "26 para letras minúsculas (del 61h al 7Ah)". La corrección es de esta edición, por comparación entre la tabla y el texto.
[^21]: `NOTAS03` págs. 3–4, sec. 3.2.2.
[^22]: `NOTAS03` pág. 4, sec. 3.2.3 (la Tabla 2, con el código Unicode asociado, está en las págs. 4–5).
[^23]: `NOTAS03` pág. 2, sec. 3.2.1, y pág. 6, sec. 3.2.4 (Tabla 3).
[^24]: `NOTAS03` págs. 2 y 6, sec. 3.2.1 y 3.2.5.
[^25]: `NOTAS03` pág. 6, sec. 3.2.5 ("punto de código"), y pág. 7 ("los primeros 127 caracteres coinciden con los definidos en el ASCII original").
[^26]: `NOTAS03` pág. 8, sec. 3.2.5: UTF-16, UTF-8, tabla de rangos y propiedad de compatibilidad con ASCII. La paginación es la del PDF, donde esta tabla está en la pág. 8.
[^27]: `NOTAS03` págs. 6–7, sec. 3.2.5 (Tabla 4).

# Capítulo 2 · Strings

## Una sucesión de caracteres, ¿y dónde termina?

El tipo string es una sucesión de caracteres. Hay varias formas de representarlo adentro de la computadora, y lo principal que hay que saber de cada una es dónde termina la sucesión.[^28]

> **Figura:** las tres formas de marcar el final de un string

| Forma | Cómo se sabe dónde termina | Comentario de las Notas |
|---|---|---|
| Largo fijo | Todos los strings miden lo mismo | Demasiado rígida |
| Código especial de fin | Un carácter reservado marca el final; no puede formar parte del string | C usa NULL; combinado con ASCII se llama ASCIIZ |
| Registro (largo + contenido) | El primer campo guarda el largo y el segundo el contenido | En BASIC hay ejemplos |

El docente agrega un detalle útil sobre el carácter NULL:

> **El docente:** "todos tienen el carácter null, el codificado de la misma manera. Es todos ceros." — Clase 03 (2022)[^29]

Se refiere a ASCII, IBM, ISO 8859 y UTF-8: en todos, el NULL son todos ceros. Por eso un string de C termina igual aunque los caracteres estén en otro código distinto del ASCII.

> **Idea clave:** en un string ASCIIZ la longitud no se guarda: se descubre recorriendo hasta encontrar el NULL. En el string tipo registro la longitud se guarda al principio.

> **Ojo:** el NULL del final ocupa un lugar. Un string de `n` caracteres en ASCIIZ necesita `n` más el NULL, y el NULL no puede aparecer en el medio del string.

> **Control:** ¿qué forma de representar un string permite que el contenido incluya el código cero? ¿Y cuál obliga a recorrerlo para saber el largo?

[^28]: `NOTAS03` pág. 8, sec. 3.3.
[^29]: Clase 03 (2022) p012 (`00:55:38 – 01:00:36`), `Material_Curso/OpenFING/Teorico_2022/2022_clase_03_representacion_interna_datos_1.md`. El docente también dice que C usa la cadena terminada en NULL y que Pascal usa el formato de pareja largo-cadena.

# Capítulo 3 · Números naturales

## La representación más simple

Los naturales, o enteros sin signo, son siempre positivos o cero. Su código es directamente su expresión en base 2, restringida a una cantidad fija de bits. Se usan para contadores, direcciones y punteros, y para derivar otros tipos.[^30]

Las operaciones elementales son las cuatro usuales (suma, resta, producto y división). Para la suma se aplica el algoritmo de siempre en binario, que ya conocés del módulo 01.[^31]

> **Figura:** rango de un natural de n bits y tamaños usuales

| Bits | Valores representables |
|---|---|
| n (en general) | `0 ≤ N ≤ 2ⁿ − 1` |
| 8 (byte) | 0 a 255 |
| 16 (palabra de 2 bytes) | 0 a `2¹⁶ − 1` |
| 32 (palabra de 4 bytes) | 0 a `2³² − 1` |
| 64 (palabra de 8 bytes) | 0 a `2⁶⁴ − 1` |

El problema de toda representación de tamaño fijo es que una operación puede dar un resultado que no entra. Si no entra, hay **desbordamiento**.

> **Idea clave:** en los naturales, el carry final de la suma dice por sí solo si el resultado es válido: carry 0 está bien, carry 1 está mal.

> **El docente:** "Si carry es 0, está bien. Si carry es 1, está mal." — Clase 03 (2022)[^32]

## Sumar naturales: dos ejemplos de las Notas

En los ejemplos se escribe arriba la fila de bits de acarreo. Tiene un dígito más que los operandos, y el dígito de más a la izquierda es el carry final de la operación.[^33]

Ejemplo 1, con 8 bits: `25 + 74`. En la letra de las Notas el 74 y el resultado están impresos con un error (ver el recuadro "Ojo"); acá va la versión corregida.

```text
acarreos:  000110000      carry final = 0
    25      00011001
  + 74      01001010
  ----------------------
    99      01100011      representación correcta
```

Ejemplo 2, con 8 bits: `25 + 234`.

```text
acarreos:  111110000      carry final = 1
    25      00011001
  + 234     11101010
  ----------------------
   259      00000011      la representación no es correcta
```

En el segundo ejemplo el resultado verdadero, 259, no entra en 8 bits. Lo que queda en el registro es `00000011`, que vale 3: el carry final en 1 avisa que hubo desbordamiento.[^34]

> **Ojo:** las Notas imprimen `74 = 01001000` y el resultado `99 = 01100001`. Está mal: 74 es `01001010` y 99 es `01100011`, que es lo que se muestra arriba. Lo mismo pasa en el ejemplo 1 de complemento a 2 (capítulo 5). Las filas de acarreos sí están bien.[^35]

> **Ojo:** el carry final en 1 no es lo mismo que "el resultado está mal" en cualquier representación. En complemento a 2 se mira otro bit, el overflow (capítulo 5).

## Cuando el natural no entra

La Presentación del Práctico 1 trae dos ejemplos de conversión a 16 bits: `1023` se escribe `0000 0011 1111 1111`, y `100.000` en binario es `11000011010100000`, que tiene 17 cifras. Como 16 bits solo llegan hasta `2¹⁶ − 1`, el segundo no se puede escribir en 16 bits.[^36]

> **Paso a paso:** representar un natural en n bits
> 1. Pasá el número a base 2, con el método de divisiones o con el polinomio característico (módulo 01).
> 2. Si tiene más de n cifras, no entra: el rango es `0 ≤ N ≤ 2ⁿ − 1`.
> 3. Si tiene menos, completá con ceros a la izquierda hasta n bits.

> **Probá vos:** Práctico 1, ejercicio 3: escribir 1023, 45216 y 71822 como enteros sin signo de 16 bits. ¿Alguno no entra? Solución en Practicar, capítulo 6.

> **Control:** en la suma de naturales de 8 bits, ¿qué indica un carry final en 1? ¿Qué número queda guardado en el ejemplo 2?

> **Preguntado en:** Examen diciembre 2023, pregunta 1 (la misma suma de 16 bits leída como natural y como Ca2).

[^30]: `NOTAS03` pág. 9, sec. 3.4.1.
[^31]: `NOTAS03` pág. 9, sec. 3.4.1.
[^32]: Clase 03 (2022) p016 (`01:15:49 – 01:20:50`), `Material_Curso/OpenFING/Teorico_2022/2022_clase_03_representacion_interna_datos_1.md`.
[^33]: `NOTAS03` pág. 9, sec. 3.4.1.
[^34]: `NOTAS03` pág. 9, sec. 3.4.1. Comprobado en `Proyecto/Verificaciones/03_Representacion_interna_de_datos/verif_03_salida.txt` (`VERIF03`): "Notas ej. 2 natural: 25 + 234 (8 bits)".
[^35]: `NOTAS03` págs. 9 y 12, ejemplo 1. Corrección comprobada en `VERIF03`: "ERRATA Notas págs. 9 y 12, ejemplo 1".
[^36]: `Presentacion-practico1.pdf` (`Material_Curso/Temario/03_Representacion_interna_de_datos/`), diapositiva "Tipo natural (enteros sin signo)".

# Capítulo 4 · Enteros con signo

## El problema de los negativos

Con n bits hay `2ⁿ` tiras. Para representar enteros con signo hay que decidir qué tira vale qué número, y las Notas presentan cuatro maneras de decidirlo: valor absoluto y signo (VAS), complemento a 1 (Ca1), desplazamiento y complemento a 2 (Ca2).[^37]

Para compararlas, el docente propone siempre las mismas preguntas sobre cada una:[^38]

1. ¿Qué rango tiene?
2. ¿Cuántas representaciones tiene el cero?
3. ¿Conserva el orden? Es decir, ¿comparar los códigos como si fueran naturales es lo mismo que comparar los números?
4. ¿Conserva las operaciones? Es decir, ¿sumar los códigos con la aritmética binaria da el código de la suma?

> **Idea clave:** a la pregunta 4 siempre hay que agregarle una condición implícita: el resultado tiene que ser representable. Si no entra, no se puede esperar que los códigos den el resultado.[^39]

## Valor absoluto y signo (VAS)

Se usa un bit para el signo y los n − 1 restantes para el valor absoluto del número en binario. Si el bit más significativo es 1, el número es negativo; si es 0, es positivo.[^40]

```text
Formato:   b(n-1)   b(n-2) ... b1 b0
           signo    valor absoluto

Ejemplo (4 bits):   0110  →   6
                    1110  →  -6
```

Rango para n bits: `−(2ⁿ⁻¹ − 1) ≤ N ≤ 2ⁿ⁻¹ − 1`. El cero tiene dos formas, `0000` y `1000` (para n = 4). Además las operaciones no trabajan directamente con la representación: hay que interpretar los signos relativos.[^41]

> **El docente:** "Dos representaciones de cero, no conserva el orden, no conserva las operaciones. Pero tiene la virtud de ser muy sencilla." — Clase 03 (2022)[^42]

## Complemento a 1 (Ca1)

Los positivos se representan en binario; los negativos como el valor absoluto complementado bit a bit. El rango es el mismo que en VAS.[^43]

Ejemplo de las Notas con n = 8: el 5 es `0000 0101` y el −5 es `1111 1010`. La Presentación del Práctico 1 lo hace con −13: el 13 es `0000 1101` y, complementado bit a bit, `1111 0010`.[^44]

> **Figura:** Ca1 con n = 4, tabla de las Notas

| N | Código | N | Código |
|---|---|---|---|
| −7 | `1000` | 0 | `0000` |
| −6 | `1001` | 1 | `0001` |
| −5 | `1010` | 2 | `0010` |
| −4 | `1011` | 3 | `0011` |
| −3 | `1100` | 4 | `0100` |
| −2 | `1101` | 5 | `0101` |
| −1 | `1110` | 6 | `0110` |
| 0 | `1111` | 7 | `0111` |

Leído en binario, el orden de los códigos no coincide con el orden de los números que representan, y hay dos representaciones del cero, `0000` y `1111`.[^45]

## Desplazamiento

Se corren todos los valores una cantidad fija d, el **desplazamiento**, y se representa en binario `N + d` con n bits. Como `N + d` tiene que valer entre 0 y `2ⁿ − 1`, se pueden representar los valores desde `−d` hasta `2ⁿ − d − 1`. Para representar `2ⁿ` números distintos se elige d igual a `2ⁿ⁻¹` o a `2ⁿ⁻¹ − 1`.[^46]

> **Figura:** desplazamiento con n = 4 y d = 8, tabla de las Notas

| N | Código (`N + 8`) |
|---|---|
| −8 | `0000` |
| −7 | `0001` |
| … | … |
| −1 | `0111` |
| 0 | `1000` |
| 1 | `1001` |
| … | … |
| 7 | `1111` |

La Presentación del Práctico 1 hace la cuenta de dos: `−7 + 8 = 1`, que es `0001`; y `1 + 8 = 9`, que es `1001`.[^47]

Es la única de las cuatro que conserva el orden: toda representación de un número negativo es menor que cualquiera de un número positivo, y el cero tiene una sola representación. El inconveniente es que los algoritmos de las operaciones son más complejos.[^48]

> **El docente:** "comparar las representaciones es lo mismo que comparar los números." — Clase 03 (2022)[^49]

Por qué no conserva la suma: sumar los códigos de n1 y n2 da `n1 + n2 + 2d`, y el código de la suma debería ser `n1 + n2 + d`.

> **El docente:** "Y me está dando n1 más n2 más 2d. Eso está mal." — Clase 03 (2022)[^50]

### Qué d elegir

Las dos elecciones de d mueven el cero. Con `d = 2ⁿ⁻¹`, el código del cero es un 1 seguido de todos ceros, y se parece a los positivos (que tienen el bit más significativo en 1). Con `d = 2ⁿ⁻¹ − 1`, el código del cero es un 0 seguido de todos unos, y se parece a los negativos.[^51]

> **El docente:** "Y la respuesta, debo elegir aquel que haga que el d tenga un 1 seguido de todos 0." — Clase 03 (2022)[^52]

> **Ojo:** la letra del Práctico 1, ejercicio 4, no da el desplazamiento. En esta edición se usan dos: `d = 2¹⁵`, el habitual (`2ⁿ⁻¹` con n = 16), y `d = 4096`, el que elige el docente en el video, que es la primera potencia de 2 mayor que 3264. En cualquier caso tiene que cumplirse que `N + d` sea positivo y entre en n bits.[^53]

## Complemento a 2 (Ca2)

Los positivos se representan directamente en binario. Para el código de un negativo se complementa el valor absoluto y se le suma uno.[^54]

```text
N ≥ 0:   código = N en base 2
N < 0:   código = not( |N| en base 2 ) + 1
```

Ejemplo de las Notas con 8 bits, el −70:

```text
 70   =  01000110
 not  =  10111001      (complemento a 1)
 + 1  =  10111010      (-70 en Ca2)
```

El rango, según la clase, es `−2ⁿ⁻¹ ≤ N ≤ 2ⁿ⁻¹ − 1`; con n = 4 va de −8 a 7. El código `1000` podría ser el 8 o el −8: por convención es el −8, y así todos los negativos tienen el bit más significativo en 1.[^55]

> **El docente:** "el menos 8 es menos 8 y no 8." — Clase 03 (2022)[^56]

El cero tiene una sola representación. Las propiedades y la aritmética de Ca2 se desarrollan en el capítulo 5.

## Las cuatro, lado a lado

> **Figura:** comparación de las cuatro representaciones de enteros con signo

| | VAS | Ca1 | Desplazamiento | Ca2 |
|---|---|---|---|---|
| Positivos | binario | binario | `N + d` | binario |
| Negativos | signo 1 y valor absoluto | valor absoluto complementado | `N + d` | complemento del valor absoluto, más uno |
| Rango (n bits) | `−(2ⁿ⁻¹ − 1)` a `2ⁿ⁻¹ − 1` | `−(2ⁿ⁻¹ − 1)` a `2ⁿ⁻¹ − 1` | `−d` a `2ⁿ − d − 1` | `−2ⁿ⁻¹` a `2ⁿ⁻¹ − 1` |
| Representaciones del cero | 2 | 2 | 1 | 1 |
| Los códigos conservan el orden | No | No | Sí | No |
| Operaciones con aritmética binaria | No | Las Notas no lo analizan | No (da `n1 + n2 + 2d`) | La suma sí |

Una misma tira cambia de valor según la representación. Con n = 4:

> **Figura:** cuatro códigos de 4 bits leídos como natural, como Ca2 y como desplazamiento con d = 8

| Código | Como natural | En Ca2 | En desplazamiento (d = 8) |
|---|---|---|---|
| `0000` | 0 | 0 | −8 |
| `0111` | 7 | 7 | −1 |
| `1000` | 8 | −8 | 0 |
| `1111` | 15 | −1 | 7 |

Las lecturas en Ca2 salen de la clase y de las Notas;[^57] las de desplazamiento, de la tabla de las Notas. Fijate qué bit cambia entre las dos últimas columnas.

## Un ejemplo completo: −126 y −128 en 8 bits

El Parcial 2022, pregunta 4, pide el −126 en VAS, Ca2 y desplazamiento 127, y pregunta si el −128 se puede representar en esas tres.[^58]

> **Paso a paso:**
> 1. VAS: `126` en 7 bits es `1111110`; con el bit de signo en 1 queda `11111110`.
> 2. Ca2: `126` es `01111110`; complementado es `10000001`; sumando uno es `10000010`.
> 3. Desplazamiento 127: `−126 + 127 = 1`, que en 8 bits es `00000001`.
> 4. El −128 en VAS no entra: el rango llega solo hasta −127. En desplazamiento 127 tampoco: el menor es `−d = −127`. En Ca2 sí entra y es `10000000`.

La verificación del módulo reproduce estos resultados: `11111110`, `10000010` y `00000001` para el −126, y para el −128 solo `10000000` en Ca2.[^59]

> **Ojo:** confundir el rango de VAS o Ca1 (`−(2ⁿ⁻¹ − 1)` a `2ⁿ⁻¹ − 1`) con el de Ca2 (`−2ⁿ⁻¹` a `2ⁿ⁻¹ − 1`). Ca2 tiene un negativo más, justamente el −128 en 8 bits.

> **Probá vos:** Taller 1, ejercicio 1 (a) y (b): para 4 bits, completar la tabla de menor número, representación del −3, del 0, del +2 y del mayor en VAS, Ca1, Ca2 y desplazamiento, y decir qué propiedades cumple cada una. Solución en Practicar, capítulo 6.

> **Probá vos:** Práctico 1, ejercicio 4 (en OpenFING): representar 524 y −3264 en 16 bits en VAS, desplazamiento, Ca1 y Ca2. El video de 2020 resuelve VAS, Ca1 y desplazamiento, y no resuelve Ca2. Solución en Practicar, capítulo 6.

> **Control:** sin mirar la tabla, ¿cuál de las cuatro representaciones tiene un solo cero y conserva el orden? ¿Cuál tiene un negativo más que positivos?

> **Preguntado en:** Parcial 2024, pregunta 1 (rangos de VAS, Ca2 y desplazamiento); Examen diciembre 2024, pregunta 3 (rangos de Ca1, Ca2 y desplazamiento); Parcial 2022, pregunta 4 (−126 y −128).

> **Para profundizar:** el video de 2020 del Práctico 1, ejercicio 4, repasa VAS, desplazamiento y Ca1 antes de resolver. Dice que en esa clase, cuando la letra no da d, "lo vamos a elegir nosotros".[^60]

[^37]: `NOTAS03` págs. 9–11, sec. 3.5.
[^38]: Clase 03 (2022) p015 a p018 (`01:10:45 – 01:30:50`), `Material_Curso/OpenFING/Teorico_2022/2022_clase_03_representacion_interna_datos_1.md`: el docente repasa rango, representaciones del cero, orden y operaciones en cada representación.
[^39]: Clase 03 (2022) p015 (`01:10:45 – 01:15:47`): "No es posible esperar que se conserve una operación si el resultado no es representable".
[^40]: `NOTAS03` págs. 9–10, sec. 3.5.1.
[^41]: `NOTAS03` pág. 10, sec. 3.5.1.
[^42]: Clase 03 (2022) p018 (`01:25:50 – 01:30:50`).
[^43]: `NOTAS03` pág. 10, sec. 3.5.2.
[^44]: `NOTAS03` pág. 10, sec. 3.5.2 (ejemplo con n = 8); `Presentacion-practico1.pdf`, diapositiva "Complemento a uno" (ejemplo −13). Comprobado en `VERIF03`: "Notas: 5 y -5 en Ca1 de 8 bits".
[^45]: `NOTAS03` págs. 10–11, sec. 3.5.2.
[^46]: `NOTAS03` pág. 11, sec. 3.5.3.
[^47]: `Presentacion-practico1.pdf`, diapositiva "Desplazamiento".
[^48]: `NOTAS03` pág. 11, sec. 3.5.3.
[^49]: Clase 03 (2022) p020 (`01:35:52 – 01:40:58`).
[^50]: Clase 03 (2022) p020 (`01:35:52 – 01:40:58`), y p021 (`01:40:58 – 01:45:58`) para la cuenta con `2d`.
[^51]: Clase 03 (2022) p019 (`01:30:51 – 01:35:51`) y p020 (`01:35:52 – 01:40:58`).
[^52]: Clase 03 (2022) p019 (`01:30:51 – 01:35:51`).
[^53]: `Practico01_2026.pdf`, ejercicio 4 (`Material_Curso/Temario/03_Representacion_interna_de_datos/`); `Material_Curso/OpenFING/Practico_2020/2020_practico_01_ej04.md` p003 y p004 (`00:10:10 – 00:20:12`): "elegir un desplazamiento" y "la primera potencia de 2 que sea superior a 3.264, que es 4.096"; `Presentacion-practico1.pdf`: "N+d siempre tiene que ser positivo". Convención fijada en `plan_edicion_03.md` §5.
[^54]: `NOTAS03` pág. 11, sec. 3.5.4.
[^55]: Clase 03 (2022) p024 (`01:56:04 – 02:01:08`).
[^56]: Clase 03 (2022) p024 (`01:56:04 – 02:01:08`).
[^57]: Clase 03 (2022) p023 y p024 (`01:51:04 – 02:01:08`): `1111` es el −1 y `1000` es el −8; `NOTAS03` pág. 10, sec. 3.5.2, para los positivos.
[^58]: `solPrimerParcial2022.pdf` pág. 1 (letra) y págs. 3–4 (solución) en `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/`. La letra está resumida según `plan_edicion_03.md` §7.
[^59]: `VERIF03`: "Parcial 2022 P4: -126 en VAS, Ca2, desp. 127" y "Parcial 2022 P4 b): -128 en VAS, Ca2, desp. 127".
[^60]: `Material_Curso/OpenFING/Practico_2020/2020_practico_01_ej04.md` p003 (`00:10:10 – 00:15:12`): "En la realidad del ejercicio no nos dan el desplazamiento, lo vamos a elegir nosotros".

# Capítulo 5 · Complemento a 2 a fondo

## Por qué es el estándar

El Ca2 tiene una propiedad que lo vuelve imbatible: el algoritmo para sumar es el mismo con signo que sin signo. La suma de las representaciones da la representación de la suma, sean los números positivos o negativos.[^61] Por eso lo usa todo el mundo.

> **El docente:** "En el 100% de los lenguajes de programación y en el 100% de las arquitecturas de hardware disponibles." — Clase 04 (2022)[^62]

Dicho sobre el complemento a 2 como forma de representar enteros con signo.

## Negar un número

Hay tres maneras de obtener el Ca2 de un código, y dan lo mismo:

| Método | Cómo se hace | Fuente |
|---|---|---|
| Definición | Complemento a 1 (cambiar unos por ceros y ceros por unos) y sumar 1 | Notas |
| Regla práctica | De derecha a izquierda, copiar hasta el primer 1 inclusive, y cambiar todo lo que sigue | Clase 03 |
| Resta del módulo | El Ca2 de N es lo que le falta a N para llegar a `2ⁿ` | Notas |

Siempre se trabaja con los n bits de la representación: un resultado que sobra de n bits se descarta.[^63]

> **El docente:** "comienzo de derecha a izquierda y copio hasta encontrar el primer uno, que lo copio. Y luego cambio unos por ceros y ceros por unos." — Clase 03 (2022)[^64]

Con la tercera forma, las Notas dan dos ejemplos de 8 bits: el Ca2 de 22 es 234 y el Ca2 de 117 es 139.[^65] Se comprueba con el complemento a 1: para n bits, `N + not N = 2ⁿ − 1`, y entonces `N + not N + 1 = 2ⁿ`.

> **Idea clave:** niego con "complemento y sumo uno", y negar dos veces devuelve el número original. Así se pasa de `70` a `−70` y de vuelta.[^66]

Así se hace en 4 bits el −4, que el docente corrige en clase: el 4 es `0100` y su Ca2 es `1100`.[^67]

## Sumar y restar

Sumar en Ca2 es sumar en binario y quedarse con los n bits. Restar también se reduce a sumar: se suma el negativo del sustraendo.[^68]

```text
A − B  =  A + (−B)  =  A + not B + 1
```

> **Idea clave:** el hardware no sabe si los números son naturales o Ca2. Suma bits y calcula siempre dos indicadores, el carry y el overflow. Cuál de los dos mirar lo decide quien programa.

> **El docente:** "La computadora no sabe si yo estoy sumando números representados en binario o números representados en complemento a 2." — Clase 04 (2022)[^69]

Si se trabaja con naturales en binario, interesa el carry. Si se trabaja con enteros en Ca2, interesa el overflow.[^70]

## Carry no es overflow

En los naturales, un carry en 1 significa que el resultado no entra. En Ca2 eso ya no vale: el bit de carry no indica por sí solo el overflow.[^71] Las Notas muestran cuatro casos, de 8 bits, que cubren las cuatro combinaciones posibles.

Ejemplo 1: `25 + 74`, se mostró en el capítulo 3 y da `01100011` (99), representación correcta.

Ejemplo 2: `25 + (−22)`.

```text
acarreos:  111110000      carry final = 1
    25      00011001
 + -22      11101010
  -------------------
     3      00000011      representación correcta (overflow = 0)
```

Ejemplo 3: `25 + 114`.

```text
acarreos:  011100000      carry final = 0
    25      00011001
 + 114      01110010
  -------------------
   139      10001011      -117: representación incorrecta (overflow = 1)
```

Ejemplo 4: `−120 + (−22)`.

```text
acarreos:  100010000      carry final = 1
  -120      10001000
 + -22      11101010
  -------------------
  -142      01110010      114: representación incorrecta (overflow = 1)
```

> **Ojo:** la fila de acarreos del ejemplo 4 está mal impresa en las Notas: dice `100010100`. La correcta es `100010000`. El resultado `01110010` y el carry final en 1 sí son correctos. Es el ejemplo de la pág. 13.[^72]

Las Notas indican cómo saber si hubo overflow: hay que verificar el acarreo en los dos bits más significativos, y dejan al lector la expresión lógica.[^73] La expresión es la que sigue.

> **Figura:** carry y overflow en los cuatro ejemplos. `c8` es el carry final y `c7` el acarreo hacia el último bit

| Ejemplo | `c8` | `c7` | `c8 ⊕ c7` | Overflow según las Notas |
|---|---|---|---|---|
| 1. `25 + 74` | 0 | 0 | 0 | 0 |
| 2. `25 + (−22)` | 1 | 1 | 0 | 0 |
| 3. `25 + 114` | 0 | 1 | 1 | 1 |
| 4. `−120 + (−22)` | 1 | 0 | 1 | 1 |

> **Idea clave:** `V = cₙ ⊕ cₙ₋₁`. Hay overflow cuando el acarreo que sale del último bit es distinto del que entra al último bit.[^74]

Hay una forma equivalente de verlo con los signos. En los ejemplos que dan overflow (3 y 4) se suman dos números del mismo signo y el resultado cambia de signo. Si los sumandos tienen signos distintos, como en el ejemplo 2, no hay overflow.

> **Ojo:** el carry final en 1 del ejemplo 2 no es overflow, y el carry final en 0 del ejemplo 3 no quiere decir que esté bien. Nunca mires solo el carry para decidir si un Ca2 se salió de rango.

### La misma suma, dos lecturas

El Examen diciembre 2023, pregunta 1, pide una suma de 16 bits como natural y como Ca2. Como natural la suma de 16 bits da 17 bits, `10001110001111001`, o sea que hay carry y no entra. Como Ca2 los valores son −21139, 28428 y el resultado 7289, que es correcto.[^75] Los mismos bits, y una lectura dice "mal" y la otra "bien".

> **Probá vos:** Examen febrero 2017, pregunta 2: los bits C y V con `ADD AL, BL`. La verificación del módulo muestra que las cuatro combinaciones de (C, V) son posibles. Solución en Practicar, capítulo 6.

## Banderas Z, N, C y V

Las banderas son indicadores de un solo bit que registran características del resultado de la última operación de la ALU.[^76]

> **Figura:** las cuatro banderas de la letra del Práctico 1, ejercicio 6

| Bandera | Significado | Cuándo vale 1 |
|---|---|---|
| Z | Cero | El resultado es cero |
| N | Negativo | El bit más significativo del resultado es 1 |
| C | Acarreo (carry) | Salió un acarreo del último bit |
| V | Overflow | `cₙ ⊕ cₙ₋₁ = 1` |

Ejemplo del Práctico 1, ejercicio 6 a): `0x2977 + 0x5689` en 16 bits. El resultado es `0x8000`: no hay acarreo de salida y sí hay acarreo hacia el último bit, así que Z = 0, N = 1, C = 0 y V = 1. Se suman dos positivos y da negativo, lo que es un overflow. El resultado se comprueba en la verificación del módulo.[^77]

> **Ojo:** en la resta, C es el acarreo de la suma `A + not B + 1`. Es la convención con la que se verifica el ejercicio 6 d) en este material.[^78]

> **Probá vos:** Práctico 1, ejercicio 6 b), c) y d): `0xCAFE + 0xB007`, `0xF21C + 0x0DE4` y `0x5789 − 0x021F`, con las banderas Z, N, C y V. Solución en Practicar, capítulo 6.

> **Probá vos:** Taller 1, ejercicio 1 (c) y (d): operaciones en Ca2 de 4 bits con los carries `c4 c3` y deducir la regla del overflow. Solución en Practicar, capítulo 6.

## Extensión de signo

Al pasar un entero a más bits hay que conservar su valor. En C, si el resultado ocupa menos bits que la variable, se agregan bits según el signo del resultado: es la **extensión de signo**.[^79]

```text
char  var8bits  = -3;          1111 1101
short var16bits = var8bits;    1111 1111 1111 1101
```

Si sobran bits, pasa lo contrario: se guardan los n bits menos significativos. La Presentación del Práctico 2 muestra `char var8bits = 253 + 61;`, que vale 314, es decir `1 0011 1010`, y se guarda como `0011 1010`, o sea 58.[^80]

> **Idea clave:** en Ca2, extender es copiar el bit de signo hacia la izquierda. Para los naturales se completa con ceros.

> **Probá vos:** Taller 1, ejercicio 1 (e): pasar un entero de 8 a 16 bits si está en VAS y si está en Ca2, teniendo en cuenta que puede ser negativo. Solución en Practicar, capítulo 6.

## Multiplicar en Ca2

Para el producto las Notas plantean algo paradójico: la representación Ca2 mantiene la multiplicación, pero la forma usual de implementarla no lo hace.[^81]

Dos ejemplos de 8 bits, ambos con representación correcta:

| Operación | Resultado | Código |
|---|---|---|
| `25 × 3` | 75 | `01001011` |
| `−22 × 3` | −66 | `10111110` |

El problema es que la multiplicación binaria se implementa dando el resultado en el doble de bits que los operandos: de n bits a 2n. Al extender el resultado a 2n bits, el Ca2 deja de cumplir la propiedad. Por eso se dice, no del todo exactamente, que el Ca2 mantiene la suma pero no la multiplicación.[^82]

### El vínculo con el módulo

Si N es positivo, `N = 0·2ⁿ + N`; si es negativo, `−N = −1·2ⁿ + N`. En ambos casos la representación coincide con el resto de dividir el número entre `2ⁿ`. La aritmética del resto mantiene la suma y el producto siempre que se tome el módulo de la operación, o sea que se queden con los n bits menos significativos. En la práctica eso se hace con la suma, pero no con la multiplicación, que se extiende a 2n bits.[^83]

> **El docente:** "en la práctica no se conserva, aunque la teoría podría hacerse." — Clase 04 (2022)[^84]

> **Control:** ¿por qué se dice que el Ca2 "mantiene la suma pero no la multiplicación"? ¿Qué habría que hacer para que también conservara el producto?

> **Probá vos:** Práctico 1, ejercicio 5: reordenar la suma `0x7744 + 0x5499 + 0x6788 + 0xAB68 + 0x88BD + 0x9879` de 16 bits en Ca2 para que no haya overflow. Pista: pensá qué suma parcial puede salirse del rango según los signos de los sumandos. Solución en Practicar, capítulo 6.

> **Probá vos:** Examen diciembre 2017, pregunta 4: reordenar una suma de varios números en Ca2 para evitar el overflow. Solución en Practicar, capítulo 6.

> **Preguntado en:** Examen febrero 2017, pregunta 2; Examen diciembre 2017, pregunta 4; Examen diciembre 2023, pregunta 1; Parcial 2026, pregunta 2 (la tabla del valor absoluto en Ca2 de 3 bits).

[^61]: `NOTAS03` pág. 12, sec. 3.5.4.
[^62]: Clase 04 (2022) p002 (`00:05:04 – 00:10:06`), `Material_Curso/OpenFING/Teorico_2022/2022_clase_04_representacion_interna_datos_2.md`.
[^63]: Clase 03 (2022) p021 y p022 (`01:40:58 – 01:51:01`), `Material_Curso/OpenFING/Teorico_2022/2022_clase_03_representacion_interna_datos_1.md`: el Ca2 se define como el Ca1 más uno, "siempre me quedo con los n bits".
[^64]: Clase 03 (2022) p022 (`01:46:01 – 01:51:01`).
[^65]: `NOTAS03` pág. 14, sec. 3.5.4 ("el complemento a 2 de 22 es 234, el complemento a 2 de 117 es 139"). Comprobado en `VERIF03`: "complemento a 2 de 22 y de 117 en 8 bits (2^n - N)".
[^66]: `NOTAS03` págs. 11–12, sec. 3.5.4 (ejemplo −70, comprobado en `VERIF03`); Clase 03 (2022) p021: "el complemento a 2 del complemento a 2 da la identidad".
[^67]: Clase 04 (2022) p002 (`00:05:04 – 00:10:06`).
[^68]: `NOTAS03` pág. 12, sec. 3.5.4.
[^69]: Clase 04 (2022) p006 (`00:25:14 – 00:30:14`).
[^70]: Clase 04 (2022) p006 (`00:25:14 – 00:30:14`): "si estoy trabajando con enteros positivos y representando en binario, me va a interesar el carry [...] Me va a interesar el overflow".
[^71]: `NOTAS03` pág. 12, sec. 3.5.4.
[^72]: `NOTAS03` págs. 12–13, ejemplos 2 a 4. Cálculo comprobado en `VERIF03`: "Notas Ca2 ej. 2", "ej. 3" y "ej. 4", y "ERRATA Notas pág. 13, ejemplo 4".
[^73]: `NOTAS03` pág. 13, sec. 3.5.4: "hay que verificar la existencia de acarreo en los dos bits más significativos".
[^74]: Expresión comprobada en `VERIF03`: "T1 d) V = c4 XOR c3 coincide con el overflow real en las 256 sumas de 4 bits". Los valores de `c8` y `c7` de la tabla se leen de las filas de acarreos de las Notas, págs. 12–13 (con la fila corregida del ejemplo 4).
[^75]: `solExAC202312-2.pdf` pág. 1, en `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2023/`. Valores en `VERIF03`: "Examen dic. 2023 P1 a)" y "b)".
[^76]: `Practico01_2026.pdf`, ejercicio 6 (`Material_Curso/Temario/03_Representacion_interna_de_datos/`).
[^77]: `Practico01_2026.pdf`, ejercicio 6 a); `VERIF03`: "P1 Ej. 6 a) 0x2977 + 0x5689".
[^78]: `VERIF03`: "P1 Ej. 6 d) 0x5789 - 0x021F (como A + not B + 1)"; convención fijada en `plan_edicion_03.md` §5.
[^79]: `Presentacion-practico2-2026.pdf` (`Material_Curso/Temario/03_Representacion_interna_de_datos/`), diapositiva "Asignaciones (2)".
[^80]: `Presentacion-practico2-2026.pdf`, diapositiva "Asignaciones (2)".
[^81]: `NOTAS03` pág. 13, sec. 3.5.4.
[^82]: `NOTAS03` pág. 13, sec. 3.5.4. Productos comprobados en `VERIF03`: "Notas: 25·3 y -22·3 en 8 bits".
[^83]: `NOTAS03` págs. 13–14, sec. 3.5.4.
[^84]: Clase 04 (2022) p002 (`00:05:04 – 00:10:06`).

# Capítulo 6 · Decimal y BCD

## Cuando no se puede perder precisión

La representación decimal se usa para sumar cantidades de muchos dígitos donde no se puede perder precisión, como en las aplicaciones comerciales. Tiene el largo que se quiera: se guarda internamente como un string con los dígitos de la expresión en base 10, y con el signo "−" al comienzo si es negativo.[^85]

La codificación típica usa ASCII para los dígitos, el signo y el punto:

| Carácter | Código |
|---|---|
| `0` | `00110000` |
| `1` | `00110001` |
| … | … |
| `9` | `00111001` |

El defecto es obvio: para los dígitos se usan 10 de los 256 códigos de 8 bits. Es muy ineficiente.[^86]

> **Idea clave:** un dígito decimal necesita 4 bits, no 8. De ahí sale el decimal empaquetado.

## Sumar dígito a dígito

Los algoritmos son los de la suma a mano en decimal.[^87]

> **Paso a paso:** sumar dos números en representación decimal
> 1. Alineá los strings con los finales enfrentados, y rellená con `0` a la izquierda el más corto.
> 2. Recorré de derecha a izquierda. Obtené el valor de cada dígito a partir de su carácter: con ASCII, aplicá un AND con `0x0F` o restá el carácter `'0'`.
> 3. Hacé la operación con cada pareja, considerando los signos. Si el resultado de una suma pasa de 9, restá 10 y acarreá 1. Si el de una resta es menor que cero, sumá 10 y acarreá −1.
> 4. Al final, quitá los ceros a la izquierda del string resultado.

Cuando el número tiene parte fraccional (decimal con parte fraccional), se agrega el carácter "." y el algoritmo es análogo: se alinean los strings con los puntos decimales enfrentados y se rellena con `0` a la derecha y a la izquierda.[^88]

## Decimal empaquetado (BCD)

En la representación decimal se emplean 8 bits por lugar cuando alcanzan 4. El **decimal empaquetado**, o *Packed BCD* (*Binary Coded Decimal*), codifica cada dígito con 4 bits, un **nibble**. Un nibble es un conjunto de 4 bits.[^89]

Ejemplo de las Notas, el número 12345 positivo:

```text
12345  =>  0001 0010 0011 0100 0101 1100
            1    2    3    4    5    +
```

El nibble más a la derecha es una marca de fin que además da el signo:

> **Figura:** el último nibble del BCD empaquetado

| Código | Hexa | Significado |
|---|---|---|
| `1100` | `C` | Fin de un número positivo |
| `1101` | `D` | Fin de un número negativo |
| `1111` | `F` | A veces se usa para el fin; sería sin signo, o sea positivo |

Para operar se alinean los números y se suma dígito a dígito, teniendo en cuenta el signo. Los dígitos de un byte se obtienen con operaciones de máscara y desplazamiento, y se reconstruye el byte juntándolos.[^90]

> **Figura:** cómo se separan y se vuelven a juntar los dos dígitos de un byte BCD

| Qué se quiere | Operación |
|---|---|
| Dígito del nibble inferior | AND con `0x0F` |
| Dígito del nibble superior | Desplazar 4 bits a la derecha (SHIFT) |
| Armar el byte | Desplazar 4 bits a la izquierda el dígito alto y hacer OR con el dígito bajo |

> **Ojo:** BCD no es lo mismo que binario. El número 12345 en binario puro no se parece a `0001 0010 0011 0100 0101`: BCD usa solo diez de las dieciséis combinaciones de cada nibble. A cambio, cada dígito decimal se lee a simple vista en la tira.

> **Para profundizar:** el docente habla de por qué algunos números fraccionarios se pueden expresar de forma exacta y otros no. Su ejemplo es 1/3, que no es exacto en base 10 y sí en base 3.[^91] Es el mismo problema que reaparece con el punto flotante (capítulo 9).

> **Probá vos:** Práctico 2, ejercicio 2: escribir `short sumaBCD(char num1, char num2)`, que suma dos enteros de hasta 2 dígitos, sin signo, en BCD empaquetado. Se resuelve con los operadores del capítulo 11. Solución en Practicar, capítulo 6.

> **Probá vos:** Examen febrero 2025, pregunta 1: la función `short2BCD`, en C. Solución en Practicar, capítulo 6.

> **Control:** ¿por qué en BCD empaquetado el 12345 ocupa 24 bits, y cuántos ocuparía en la representación decimal con ASCII?

> **Preguntado en:** Examen febrero 2025, pregunta 1 (`short2BCD`).

[^85]: `NOTAS03` pág. 14, sec. 3.5.5.
[^86]: `NOTAS03` pág. 14, sec. 3.5.5.
[^87]: `NOTAS03` págs. 14–15, sec. 3.5.5.
[^88]: `NOTAS03` pág. 15, sec. 3.6.1.
[^89]: `NOTAS03` pág. 15, sec. 3.5.6.
[^90]: `NOTAS03` pág. 15, sec. 3.5.6. Codificación de 12345 comprobada en `VERIF03`: "Notas BCD empaquetado: 12345 positivo".
[^91]: Clase 04 (2022) p015 (`01:10:42 – 01:15:43`), `Material_Curso/OpenFING/Teorico_2022/2022_clase_04_representacion_interna_datos_2.md`: "el fraccional 1 tercio no es representable en forma exacta en base 10. Pero 1 tercio en base 3 se puede representar en forma exacta".

# Capítulo 7 · Punto fijo

## La coma queda en un lugar fijo

Para representar números con parte fraccional se puede usar un número fijo de bits (por ejemplo 16, 32 o 64), asignando un cierto número de bits a la parte entera y el resto a la parte fraccional. La parte entera siempre ocupa los bits más significativos del código.[^92]

La idea es aprovechar lo que ya sabés de enteros: se guarda como entero el número multiplicado por `2ᶠ`, siendo f la cantidad de bits dedicados a la parte fraccional.

> **Idea clave:** la representación de punto fijo de N es la representación en Ca2 del número N multiplicado por `2ᶠ`. Multiplicar por `2ᶠ` en binario es "correr la coma" f lugares a la derecha.[^93]

> **El docente:** "yo opero con números fraccionales usando el mismo hardware del enteros." — Clase 04 (2022)[^94]

## Cómo se obtiene la representación

> **Paso a paso:** representar un número en punto fijo de n bits con f fraccionarios
> 1. Pasá el número a base 2 (parte entera y parte fraccional).
> 2. Multiplicá por `2ᶠ`: corré la coma f lugares a la derecha.
> 3. Quedate con la parte entera de lo que resulta.
> 4. Completá con ceros a la izquierda hasta n bits.
> 5. Si el número es negativo, hacé el Ca2 del resultado del paso 4.

Ejemplo de las Notas: pasar `15,25` a punto fijo de 10 bits, con 5 bits fraccionarios, o sea f = 5.[^95]

```text
15,25(10) = 1111,01(2)
1111,01 × 2^5  →  se corre la coma 5 lugares  →  111101000
se completa con ceros a la izquierda hasta 10 bits  →  0111101000
```

Para el −15,25 basta con hacer el complemento a 2 del resultado anterior, y da `1000011000`.[^96]

La Presentación del Práctico 1 resume el mismo procedimiento: convertir a base 2, multiplicar por `2ᶠ`, y completar con ceros a la izquierda hasta los bits que pide la letra.[^97]

> **Ojo:** `n` es el total de bits y `f` los fraccionarios. La parte entera tiene `n − f` bits. Confundir `f` con `n − f` es el error más común en estos ejercicios.

## Operar en punto fijo

Sumar y restar se hace directamente con las representaciones, y el resultado es consistente. La multiplicación necesita una corrección: el resultado hay que dividirlo entre `2ᶠ`. En la división se hace al revés: se multiplica el resultado por `2ᶠ`.[^98]

La razón de la corrección es la que sale de la definición: cada operando está multiplicado por `2ᶠ`. Al sumar, el resultado queda multiplicado por `2ᶠ`, que es lo que se quiere. Al multiplicar, queda multiplicado por `2ᶠ` dos veces.

> **Figura:** operaciones en punto fijo

| Operación | Qué se hace con las representaciones | Corrección |
|---|---|---|
| Suma y resta | Se operan directamente | Ninguna |
| Producto | Se multiplican | Dividir el resultado entre `2ᶠ` |
| División | Se dividen | Multiplicar el resultado por `2ᶠ` |

## Rango y error

Dos límites, que son los que preguntan los problemas:

1. **El rango se achica.** El docente lo dice así: ya hay un rango limitado por los n bits de Ca2, y "además ahora le saco Q" (la cantidad de bits fraccionarios). La parte entera pierde f bits de rango.[^99]
2. **Hay error de representación.** Para representar N se multiplica por `2ᶠ` y se toma la parte entera. Lo que sobra a la derecha se pierde: no entran fracciones más chicas que el último bit fraccionario.[^100]

> **El docente:** "Pero tiene la gran ventaja de usar aritmética entera, aritmética binaria entera." — Clase 04 (2022)[^101]

El docente destaca que esa ventaja es muy útil en aplicaciones embebidas y de control, con procesadores de poca potencia.

Los números que sí son exactos son los que tienen una parte fraccional que termina en la base 2 dentro de los f bits. Por ejemplo el `15,25` de las Notas es exacto con f = 5 porque `0,25` se escribe `0,01` en binario.

> **Probá vos:** Práctico 1, ejercicio 7: con 16 bits y 6 fraccionarios, el mayor número representable; representar 5,125 y −8,75; interpretar `1100100011000000` con 8 bits fraccionarios. Solución en Practicar, capítulo 6.

> **Control:** en el ejemplo de las Notas, ¿cuántos bits tiene la parte entera y cuántos la fraccional? ¿Por qué se multiplicó por `2⁵`?

> **Preguntado en:** Parcial 2024, ejercicio 1 (suma de punto fijo en C con Z, V y N); Parcial 2016, pregunta 1 (la tira `1100100011000000` leída como punto fijo con 8 fraccionarios).

[^92]: `NOTAS03` pág. 16, sec. 3.6.2.
[^93]: `NOTAS03` pág. 16, sec. 3.6.2; Clase 04 (2022) p015 y p016 (`01:10:42 – 01:20:50`), `Material_Curso/OpenFING/Teorico_2022/2022_clase_04_representacion_interna_datos_2.md`: el docente define la representación como la parte entera de `2ᶠ·N`, en Ca2. (El docente usa la letra Q para la cantidad de bits fraccionarios.)
[^94]: Clase 04 (2022) p016 (`01:15:43 – 01:20:50`).
[^95]: `NOTAS03` pág. 16, sec. 3.6.2. Comprobado en `VERIF03`: "Notas punto fijo: 15,25 en 10 bits con 5 fraccionarios = 0111101000".
[^96]: `NOTAS03` pág. 16, sec. 3.6.2. Comprobado en `VERIF03`: "Notas punto fijo: -15,25 (complemento a 2) = 1000011000".
[^97]: `Presentacion-practico1.pdf` (`Material_Curso/Temario/03_Representacion_interna_de_datos/`), diapositiva "Representación Punto fijo".
[^98]: `NOTAS03` pág. 16, sec. 3.6.2.1.
[^99]: Clase 04 (2022) p016 (`01:15:43 – 01:20:50`): "el inconveniente que tiene esta representación es que es limitada en rango".
[^100]: Clase 04 (2022) p016: "yo me voy a quedar solamente con la parte entera de esto"; la consecuencia sobre el error es de esta edición.
[^101]: Clase 04 (2022) p016 (`01:15:43 – 01:20:50`).

# Capítulo 8 · Punto flotante IEEE 754

## De la notación científica a la computadora

El punto flotante es la notación científica llevada a la computadora. Todas las arquitecturas usaron representaciones para números reales basadas en la misma fórmula:[^102]

```text
N = (−1)^s · b^e · M

s: signo     e: exponente     M: mantisa     b: base de representación
```

Las bases usadas fueron normalmente 10 y 2. Como esta forma es ambigua (un mismo número tiene varias representaciones), se usa una versión restringida, la **normalizada**: el bit más significativo de la mantisa es distinto de cero, o lo que es equivalente, la mantisa es máxima.[^103]

> **Idea clave:** el punto flotante guarda tres cosas, el signo, el exponente y la mantisa. La coma "flota" porque el exponente dice dónde está.

## El estándar IEEE 754

Para poder intercambiar números en punto flotante entre arquitecturas distintas se creó el estándar IEEE 754, que define el formato y las operaciones. Usa base 2 y mantisa normalizada de la forma `1,F`. Guarda tres campos:[^104]

| Campo | Qué guarda |
|---|---|
| `S` | El signo (0 es positivo, 1 es negativo) |
| `E` | El exponente, codificado en desplazamiento |
| `F` | La parte fraccional de la mantisa, lo que está después de la coma binaria, en binario |

> **Figura:** formatos del estándar y la media precisión que usa el curso

| Formato | S (bits) | E (bits) | F (bits) | Total (bytes) |
|---|---|---|---|---|
| Media (la del curso) | 1 | 5 | 10 | 2 |
| Simple | 1 | 8 | 23 | 4 |
| Doble | 1 | 11 | 52 | 8 |
| Extendida | 1 | 15 | 64 | 10 |

La precisión extendida se usa para resultados intermedios de las operaciones, no para almacenamiento permanente. La media precisión no se usa en la práctica: es del curso, y sirve para que las cuentas a mano sean más cortas.[^105]

> **El docente:** "Nosotros en el curso en su momento, desde el año 89 más o menos, agregamos la media que es 5 10 para un total de 16." — Clase 04 (2022)[^106]

El docente agrega que la versión de 2008 del estándar incorporó ese mismo formato (1, 5 y 10).

En el formato de doble precisión las Notas muestran la tira numerada de 63 a 0: el bit 63 es el signo, los bits 62 a 52 son el exponente (11 bits) y los bits 51 a 0 son la mantisa (52 bits).[^107]

## El 1 implícito y el exponente en desplazamiento

Todos los números normalizados tienen un 1 en el bit más significativo de la mantisa, así que no hace falta guardarlo. El estándar define una representación que omite ese bit: un 1 implícito, una coma implícita y después la parte fraccional.[^108]

El exponente se guarda en desplazamiento. Si `e` es el exponente real y `E` el campo guardado, entonces `E = e + d`.

> **Figura:** el desplazamiento de cada formato

| Formato | Desplazamiento `d` | Valor del número normalizado |
|---|---|---|
| Simple | 127 | `(−1)^S · 1,F · 2^(E − 127)` |
| Doble | 1023 | `(−1)^S · 1,F · 2^(E − 1023)` |
| Media | 15 | `(−1)^S · 1,F · 2^(E − 15)` |

El 127 y el 1023 están en las Notas. El 15 de la media sale de la regla `d = 2ⁿ⁻¹ − 1` con n = 5 bits de exponente, que usa el docente en el video del Práctico 1, ejercicio 10.[^109]

> **Ojo:** las Notas imprimen la fórmula como `N = (−1)^s · 2^(e+127) · (1,F)`. Hay que leerla con `E = e + 127`, el campo guardado, o sea `2^(E−127)` como en la tabla de arriba. El exponente real es `E − 127`.[^110]

### Por qué desplazamiento para el exponente

El desplazamiento conserva el orden de los códigos. Como en la tira el exponente va antes que la fracción, comparar dos números positivos se reduce a comparar sus códigos como naturales, sin hacer ningún algoritmo.

> **El docente:** "Mucho más sencillo, comparando directamente los códigos binarios sin el bit más significativo." — Clase 04 (2022)[^111]

> **Idea clave:** el desplazamiento conserva el orden (capítulo 4), y la parte fraccional, al ser `1,F`, también compara bien. Por eso un número IEEE se compara sin decodificarlo.

## Las cinco clases de valores

El conjunto de valores se divide en cero, normalizados, desnormalizados, infinitos y NaN (*Not a Number*: la raíz cuadrada de un número negativo, por ejemplo). Las clases se distinguen por el campo `E`, modificado por el campo `F`.[^112]

> **Figura:** clases de valores según `E` y `F`

| Clase | `E` (exponente) | `F` (fracción) |
|---|---|---|
| Normalizados | Entre `00…0` y `11…1`, sin incluirlos | Cualquier combinación |
| Desnormalizados | `00…0` | Distinta de 0 |
| Cero | `00…0` | 0 |
| Infinito | `11…1` | 0 |
| NaN | `11…1` | Distinta de 0 |

```mermaid
flowchart TD
    A["Mirar el campo E"] --> B{"E"}
    B -->|"todos ceros"| C{"F"}
    B -->|"todos unos"| D{"F"}
    B -->|"en el medio"| N["Normalizado:<br/>1,F · 2^(E − d)"]
    C -->|"F = 0"| Z["Cero"]
    C -->|"F ≠ 0"| DN["Desnormalizado:<br/>0,F · 2^(1 − d)"]
    D -->|"F = 0"| I["Infinito"]
    D -->|"F ≠ 0"| NA["NaN"]
```

### Desnormalizados

Sirven para operar con números menores que el menor normalizado representable. Asumen un 0 implícito en lugar del 1 implícito. En simple precisión representan:[^113]

```text
(−1)^S · 2^(−126) · (0,F)
```

El exponente coincide con el del normalizado más negativo. La Presentación del Práctico 1 lo escribe en general como `(−1)^s · 0,F · 2^(−desp + 1)`.[^114]

> **El docente:** "la idea no es trabajar con números desnormalizados. Pero sí admitir que una operación te pueda dar un número de este tipo." — Clase 04 (2022)[^115]

> **Ojo:** el campo `E` de un desnormalizado es `00…0`, pero su exponente real no es `0 − d`: es `1 − d` (en simple, −126). Si lo olvidás, los desnormalizados te dan la mitad del valor correcto.

## Codificar paso a paso: −118,625 en simple precisión

El ejemplo de las Notas pasa un decimal a punto flotante normalizado.[^116]

> **Paso a paso:**
> 1. Signo: el número es negativo, así que `S = 1`.
> 2. Pasá el número sin signo a base 2: `118,625` es `1110110,101`.
> 3. Normalizá, moviendo la coma hasta dejar un solo dígito a la izquierda: `1110110,101 = 1,110110101 × 2⁶`.
> 4. `F` es la parte a la derecha de la coma, rellenada con ceros a la derecha hasta los 23 bits: `11011010100000000000000`.
> 5. Exponente: `e = 6`, y `E = 6 + 127 = 133`, que en binario es `10000101`.

```text
S   E          F
1   10000101   11011010100000000000000
```

> **Ojo:** si la fracción tiene más bits de los que entran en `F`, en este curso se corta (se descartan los bits que sobran). Es la convención del docente. El estándar IEEE usa por defecto el redondeo al más cercano, y a veces el resultado difiere en el último bit (capítulo 9).

## Otro ejemplo: −128 y 2⁻¹⁷ en media precisión

El Parcial 2023, pregunta 4, pide −128 y 2⁻¹⁷ en media precisión, con 1 bit de signo, 5 de exponente y 10 de fracción.[^117]

| Número | Pasos | Representación `S E F` |
|---|---|---|
| −128 | `S = 1`; `128 = 1,0 × 2⁷`; `E = 7 + 15 = 22 = 10110`; `F = 0000000000` | `1 10110 0000000000` (normalizado) |
| 2⁻¹⁷ | Es menor que el menor normalizado, que es `2⁻¹⁴`. Se escribe `0,001 × 2⁻¹⁴`; `E = 00000`; `F = 0010000000` | `0 00000 0010000000` (desnormalizado) |

El menor normalizado de la media es `2⁻¹⁴` por la fórmula de la Presentación, `2^(−desp + 1)` con `desp = 15`. Los dos resultados coinciden con los de la verificación del módulo.[^118]

> **Probá vos:** Taller 2, ejercicio 1 a): pasar 8, 10,5625, −17,125 y 0,03125 × 2⁻¹²¹ a IEEE de simple precisión. Solución en Practicar, capítulo 6.

> **Probá vos:** Taller 2, ejercicio 1 c) y d), y Práctico 1, ejercicio 11: el mayor y el menor normalizado y desnormalizado de simple precisión; qué se gana al agregar bits al exponente o a la mantisa. Solución en Practicar, capítulo 6.

> **Probá vos:** Práctico 1, ejercicio 9: representar `23 × 2²⁴`, `23 × 2⁻²⁴`, `1049318` y `104891` con 4 bits de exponente y 20 de mantisa, y con 8 bits de exponente y 10 de mantisa. Hay números que no entran, otros que quedan desnormalizados y otros inexactos. Solución en Practicar, capítulo 6.

> **Probá vos:** Práctico 1, teóricas (b) y (c): por qué se usa desplazamiento para el exponente, y ventajas y desventajas de los desnormalizados. Solución en Practicar, capítulo 6.

> **Control:** ¿qué valor tiene `E` en un número normalizado de simple precisión con exponente real 6? ¿Y en un infinito? ¿Y en un desnormalizado?

> **Preguntado en:** Parcial 2023, pregunta 4; Parcial 2025, pregunta 1; Examen julio 2015, pregunta 2 (clasificar números de media precisión); Examen febrero 2023, pregunta 1 (el mínimo 2ⁱ); Examen diciembre 2022, pregunta 1 (comparar números IEEE).

[^102]: `NOTAS03` pág. 16, sec. 3.6.3.
[^103]: `NOTAS03` pág. 16, sec. 3.6.3.
[^104]: `NOTAS03` págs. 16–17, sec. 3.6.3.1.
[^105]: `NOTAS03` pág. 17, sec. 3.6.3.1 (tabla de formatos, "Precisión Extendida" y "Media Precisión").
[^106]: Clase 04 (2022) p019 (`01:30:55 – 01:35:57`), `Material_Curso/OpenFING/Teorico_2022/2022_clase_04_representacion_interna_datos_2.md`. La versión de 2008 se menciona en el mismo bloque.
[^107]: `NOTAS03` pág. 17, figura "Los números se almacenan de la siguiente forma" (formato de 64 bits).
[^108]: `NOTAS03` pág. 17, sec. 3.6.3.1.
[^109]: `NOTAS03` pág. 17 (127 y 1023); `Material_Curso/OpenFING/Practico_2020/2020_practico_01_ej10.md` p002 (`00:05:02 – 00:10:05`): "el valor utilizado para el desplazamiento es D igual 2 a la n-1 menos 1. Siendo n el número de dígitos para el exponente"; la cuenta con n = 5 da 15 en el mismo bloque.
[^110]: `NOTAS03` pág. 17, sec. 3.6.3.1. Corrección fijada en `plan_edicion_03.md` §4. El mismo cálculo con E = e + 127 se ve en el ejemplo de la pág. 19 (6 + 127 = 133).
[^111]: Clase 04 (2022) p028 (`02:16:29 – 02:21:33`).
[^112]: `NOTAS03` págs. 17–18, sec. 3.6.3.1 (tabla de clases en la pág. 18; en la tabla impresa la columna `F` lleva "≠ 0" en desnormalizados y NaN).
[^113]: `NOTAS03` pág. 18, sec. 3.6.3.1.
[^114]: `Presentacion-practico1.pdf`, diapositiva "IEEE 754 de punto flotante".
[^115]: Clase 04 (2022) p020 (`01:35:57 – 01:40:50`).
[^116]: `NOTAS03` págs. 18–19, sec. 3.6.3.3. Comprobado en `VERIF03`: "Notas IEEE: -118,625 en simple".
[^117]: `solParcial2023.pdf` págs. 1 (letra) y 4 (solución), en `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/`. Letra resumida según `plan_edicion_03.md` §7.
[^118]: `VERIF03`: "Parcial 2023 P4: -128 en media" y "Parcial 2023 P4: 2^-17 en media". Fórmula del desnormalizado: `Presentacion-practico1.pdf`.

# Capítulo 9 · Operaciones en flotante y pérdida de precisión

## Los algoritmos

Las operaciones en punto flotante se realizan con algoritmos especializados para la representación.[^119]

> **Figura:** los algoritmos de las Notas

| Suma | Multiplicación |
|---|---|
| 1. Alinear los exponentes, llevando el menor al mayor y adecuando la mantisa (con el 1 omitido en cuenta) | 1. Determinar el signo según los signos de los operandos |
| 2. Sumar las mantisas teniendo en cuenta los signos | 2. Sumar los exponentes |
| 3. Normalizar, acomodando mantisa y exponente si corresponde | 3. Multiplicar las mantisas |
| | 4. Normalizar, acomodando mantisa y exponente si corresponde |

En el video del Práctico 1, ejercicio 10, el docente explica la división con la misma lógica: al dividir se restan los exponentes y se dividen las mantisas. Con la suma, conviene llevar el número de exponente menor al exponente mayor, porque así el resultado queda ya normalizado.[^120]

> **Idea clave:** en la suma lo que se alinea son los exponentes y lo que se corre es la mantisa del número menor. En el producto no se alinea nada: los exponentes se suman. En la división se restan.

Los resultados finales de una operación se deben normalizar siempre que se pueda.[^121]

## Sumar: Práctico 1, ejercicio 8

La letra pide sumar `3EE00000h` y `3D800000h`, en IEEE de simple precisión, y expresar el resultado normalizado en hexadecimal.[^122]

> **Paso a paso:**
> 1. Decodificá cada tira en `S`, `E` y `F`.
> 2. Alineá: llevá el menor exponente al mayor, corriendo la mantisa a la derecha.
> 3. Sumá las mantisas (con el 1 implícito escrito).
> 4. Normalizá y recalculá `E`.

> **Figura:** los dos sumandos del ejercicio 8 en simple precisión

| Tira | `S` | `E` | `F` | Valor |
|---|---|---|---|---|
| `3EE00000` | 0 | `01111101` (125) | `11` seguido de ceros | `1,11 × 2⁻²` = 7/16 |
| `3D800000` | 0 | `01111011` (123) | todo ceros | `1,0 × 2⁻⁴` = 1/16 |

El exponente menor es −4, y hay que llevarlo a −2: la mantisa se corre 2 lugares a la derecha, y `1,0` pasa a `0,01`.

```text
   1,11  × 2^-2
+  0,01  × 2^-2          (el segundo, corrido dos lugares)
  -------------
  10,00  × 2^-2          →  normalizado:  1,0 × 2^-1
```

El exponente real es −1, así que `E = −1 + 127 = 126 = 01111110`, y `F` es todo ceros. La tira `0 01111110 00…0` en hexa es `3F000000`, que vale 1/2: justo 7/16 + 1/16.[^123]

## Multiplicar y dividir: Práctico 1, ejercicio 10

El ejercicio pide representar `67 × 2⁻⁷` y `37 × 2⁷` en punto flotante de 16 bits (1 de signo, 5 de exponente y 10 de mantisa), sumarlos y dividir el primero entre el segundo. El video de 2020 lo resuelve. La primera parte es codificar.[^124]

> **Figura:** codificación de los dos números del ejercicio 10 (media precisión, `d = 15`)

| Número | Binario normalizado | Exponente `e` | `E = e + 15` | `S E F` |
|---|---|---|---|---|
| `67 × 2⁻⁷` | `1,000011 × 2⁶ × 2⁻⁷` | −1 | 14 = `01110` | `0 01110 0000110000` |
| `37 × 2⁷` | `1,00101 × 2⁵ × 2⁷` | 12 | 27 = `11011` | `0 11011 0010100000` |

Para la **división** el docente resta los exponentes y divide las mantisas: el signo es positivo porque ambos lo son, el exponente da `−1 − 12 = −13`, que en el campo es `−13 + 15 = 2`. Después divide `1,000011` entre `1,00101` en binario, calculando solo los dígitos que entran en la mantisa. El cociente es menor que 1, así que hay que normalizarlo corriendo la coma un lugar, y el exponente baja en uno: el campo `E` queda en `1`.[^125]

> **El docente:** "la detención se realiza cuando tengo todos los dígitos correspondientes para la representación en la mantiza." — Práctico 1, ej. 10 (OpenFING 2020)[^126]

El resultado es `0 00001 1100111110`.[^127]

> **Ojo:** al dividir, mirá cuántos dígitos pide la mantisa y calculá uno más para poder normalizar. Es el criterio de parada que ya viste en el módulo 01.

## La pérdida de precisión

El conjunto de números que se pueden representar no es continuo: tiene "huecos" importantes. Por eso, en una suma puede pasar que el resultado coincida con el mayor de los operandos. Es fácil de ver: si hay que correr tantos bits a la derecha para alinear los exponentes que el bit más significativo de la mantisa menor pasa a ser menos significativo que el último bit de la otra, al sumar y tomar los bits más significativos solo se consideran los bits de la mantisa del número mayor.[^128]

Es lo que pasa en la suma del ejercicio 10: los exponentes son −1 y 12, y la distancia entre ellos es 13. La mantisa del primer número tendría que correrse 13 lugares, pero la representación solo tiene 10 bits para la mantisa. Se pierden todos sus dígitos y el resultado de la suma es igual al segundo número.

> **Figura:** la suma del ejercicio 10

| | `S E F` |
|---|---|
| n1 = `67 × 2⁻⁷` | `0 01110 0000110000` |
| n2 = `37 × 2⁷` | `0 11011 0010100000` |
| n1 + n2 | `0 11011 0010100000` (igual a n2) |

> **El docente:** "la representación de punto flotante de x más y es igual a la representación de punto flotante de X siempre que X sea mucho menor que Y." — Práctico 1, ej. 10 (OpenFING 2020)[^129]

El docente le pone nombre al fenómeno, *shift out*, aclara que su formalización (con el épsilon de la máquina) no es parte del curso, y agrega que ocurre cuando se suma un número muy grande con uno muy pequeño: la operación queda fuera de la precisión del sistema de representación.

> **Idea clave:** la suma de punto flotante no es una suma "exacta con redondeo al final". Si los órdenes de magnitud son muy distintos, el sumando chico desaparece.

## Error de representación

Cuando un número no entra exacto en los bits de `F`, se pierde información y aparece un error de representación. Con la mantisa `1,F`, los números normalizados entre `2ᵏ` y `2ᵏ⁺¹` están separados por pasos iguales, de tamaño `2^(k−23)` en simple precisión, por los 23 bits de `F`. Ese paso es lo máximo que se puede equivocar al cortar.[^130]

> **Idea clave:** el error absoluto máximo crece con la magnitud del número: cerca de 0 los "huecos" son diminutos y para números grandes son enormes.

Con la convención del curso, que corta la mantisa, el error es menor que un paso. Con el redondeo al más cercano, que es el valor por defecto del estándar, es a lo sumo medio paso.[^131]

### Un ejemplo con su error: 1/3 en simple precisión

El Parcial 2020, pregunta 1, pide la fracción 1/3 en IEEE de simple precisión y su error de representación. Como `1/3 = 0,010101… = 1,0101… × 2⁻²`, resulta:[^132]

```text
S = 0
E = −2 + 127 = 125 = 01111101
F = 01010101010101010101010          (23 bits, cortando)
```

> **Figura:** el error de 1/3 según se corte o se redondee

| Cómo se pasa a 23 bits | `F` | Error |
|---|---|---|
| Cortando (convención del curso) | `01010101010101010101010` | `⅔ · 2⁻²⁵` |
| Redondeando al más cercano | `01010101010101010101011` | `⅓ · 2⁻²⁵` |

En los dos casos el error es menor que `2⁻²⁵`, y esa es la cota que pide la pregunta.

> **Ojo:** la solución oficial escribe la mantisa cortada (`…10`) pero da como error exacto `⅓ · 2⁻²⁵`, que es el error de la mantisa redondeada (`…11`). Con la mantisa cortada el error es `⅔ · 2⁻²⁵`. La cota `< 2⁻²⁵` vale en ambos casos.[^133]

### Cuando cortar o redondear cambia el resultado

El Examen febrero 2026, pregunta 2, suma en IEEE de simple precisión dos números: `1,0000001b × 2⁻¹²⁶` (un normalizado en el límite inferior) y `−1,1111111b × 2⁻¹`. Los codifica así: el primero es `0 00000001 00000010000000000000000` y el segundo `1 01111110 11111110000000000000000`. En la suma, si el resultado exacto se corta, la mantisa queda `11111101111111111111111`; si se redondea, queda `11111110000000000000000`, o sea el segundo sumando.[^134]

> **Ojo:** la solución oficial redondea ("Redondear y truncar") y llega al segundo sumando. Si se corta sin redondear, la mantisa es `11111101111111111111111`. Además, omite el signo menos en "1,1111111·2⁻¹", aunque su codificación sí tiene `S = 1`. En el examen, justificá qué convención usás.

> **Probá vos:** Parcial 2026, pregunta 1: media precisión, `9,75 + 1,375`. Solución en Practicar, capítulo 6.

> **Probá vos:** Taller 2, ejercicio 1 b): sumar y multiplicar en punto flotante `10,5625` y `−17,125`. Solución en Practicar, capítulo 6.

> **Probá vos:** Práctico 1, teórica (d): indicar cotas superiores del error de representación en simple precisión en los rangos `[0, 1]`, `[2, 4]`, `[128, 256]` y `[2²⁰, 2²¹]`. Solución en Practicar, capítulo 6.

> **Control:** ¿por qué desaparece un sumando cuando los exponentes son muy distintos? ¿Qué pasa con la mantisa del número menor si hay que correrla 13 lugares y la representación solo guarda 10 bits?

> **Preguntado en:** Parcial 2026, pregunta 1; Parcial 2025, pregunta 1; Parcial 2020, pregunta 1; Examen febrero 2026, pregunta 2.

[^119]: `NOTAS03` pág. 18, sec. 3.6.3.2.
[^120]: `Material_Curso/OpenFING/Practico_2020/2020_practico_01_ej10.md` p004 y p005 (`00:15:09 – 00:25:20`): "La opción más conveniente es llevar al exponente mayor porque el número ya me quedará normalizado"; en p005, "División de potencias de igual base se restan los exponentes".
[^121]: `NOTAS03` pág. 18, sec. 3.6.3.3.
[^122]: `Practico01_2026.pdf`, ejercicio 8 (`Material_Curso/Temario/03_Representacion_interna_de_datos/`).
[^123]: Valores 7/16, 1/16 y `3F000000` en `VERIF03`: "P1 Ej. 8: 3EE00000h y 3D800000h" y "suma = 3F000000". Los campos `S`, `E` y `F` y la alineación se decodificaron a mano a partir de las tiras hexa y coinciden con esos valores.
[^124]: `Practico01_2026.pdf`, ejercicio 10; `Material_Curso/OpenFING/Practico_2020/2020_practico_01_ej10.md` p001 a p003 (`00:00:00 – 00:15:05`). En el video el ejercicio se anuncia como "ejercicio 1 del práctico 2", numeración de 2020.
[^125]: `Material_Curso/OpenFING/Practico_2020/2020_practico_01_ej10.md` p006 a p008 (`00:25:20 – 00:40:29`).
[^126]: `2020_practico_01_ej10.md` p008 (`00:35:25 – 00:40:29`).
[^127]: `VERIF03`: "P1 Ej. 10: 67×2^-7", "37×2^7" y "n1 / n2 (cortando)", este último coincide con el video; el redondeo al más cercano da la misma tira.
[^128]: `NOTAS03` pág. 19, sec. 3.6.3.4.
[^129]: `2020_practico_01_ej10.md` p005 (`00:20:14 – 00:25:20`). La suma comprobada en `VERIF03`: "P1 Ej. 10: suma (shift out, cortando)" y "n1 + n2 da la representación de n2".
[^130]: `NOTAS03` pág. 19, sec. 3.6.3.4 ("huecos" importantes). La fórmula del paso es de esta edición y está comprobada en `VERIF03` ("P1 (d): ulp en …"); sale de los 23 bits de `F`.
[^131]: Convención del curso: la del docente en el video del ejercicio 10 (`2020_practico_01_ej10.md` p008), fijada en `plan_edicion_03.md` §5. El redondeo al más cercano como valor por defecto del estándar IEEE 754 no está en las Notas; es un dato general.
[^132]: `solParcial2020.pdf` pág. 1 (`Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/`). Valores comprobados en `VERIF03`: "Parcial 2020 P1: 1/3 en simple (cortando)", "error al cortar" y "con redondeo al más cercano".
[^133]: `solParcial2020.pdf` pág. 1; nota en `VERIF03` ("NOTA Parcial 2020 P1") y `plan_edicion_03.md` §4.
[^134]: `solExAC202602.pdf` págs. 4–5 (`Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2026/`). Valores en `VERIF03`: "Examen feb. 2026 P2" (los dos sumandos y la suma cortando y redondeando) y su NOTA.

# Capítulo 10 · Tipo moneda

## Punto fijo, pero en base 10

Para representar cantidades monetarias se suele usar una representación de punto fijo, con un número suficiente de dígitos luego del punto fraccional para tener precisión en las operaciones financieras hasta el nivel de los centavos.[^135]

Una forma alternativa de verlo: lo que se almacena es la parte entera de la cantidad multiplicada por una potencia de 10. El ejemplo de las Notas es el tipo `currency` del BASIC de Microsoft, un entero de 64 bits que resulta de multiplicar la cantidad original por 10.000.[^136]

> **Figura:** la misma idea, en base 2 y en base 10

| | Punto fijo del capítulo 7 | Tipo moneda |
|---|---|---|
| Qué se guarda | Parte entera de `N × 2ᶠ`, en Ca2 | Parte entera de `M × 10.000`, como entero de 64 bits |
| La coma "se corre" | f lugares en binario | 4 lugares en decimal |

El docente lo resume así: a diferencia del punto fijo binario que se vio antes, el de la moneda es un punto fijo decimal.[^137]

> **Idea clave:** el dinero se guarda como un entero de unidades chicas (centavos o menos), no como un real. Así se conserva la precisión hasta el nivel de los centavos.

## Por qué no punto flotante

Las Notas lo dicen sin vueltas: las representaciones con precisión variable, como el punto flotante, no son buenas para este tipo de información.[^138]

> **El docente:** "No se les ocurra usar punto flotante. Implementen un punto fijo a mano, aunque sea." — Clase 04 (2022)[^139]

El argumento del docente es el de la pérdida de precisión (capítulo 9): para cantidades muy grandes de dinero, los huecos entre números representables son enormes y un sumando chico puede no alterar el resultado. También aclara que no conoce ningún hardware con soporte para el tipo moneda: lo dan algunos lenguajes de programación, sobre todo orientados a los negocios.[^140]

> **Ojo:** "punto fijo" y "moneda" no son lo mismo. El punto fijo del capítulo 7 es binario (`2ᶠ`) y el de la moneda es decimal (una potencia de 10).

> **Control:** según las Notas, ¿por qué es mala idea guardar dinero en punto flotante? ¿Qué se guarda en el tipo `currency` del BASIC de Microsoft?

> **Preguntado en:** ninguno de los ítems de pruebas elegidos para este módulo pregunta el tipo moneda de forma directa. Tampoco hay un ejercicio sobre este tema en los Prácticos ni en los Talleres del módulo.

[^135]: `NOTAS03` pág. 19, sec. 3.7.
[^136]: `NOTAS03` pág. 19, sec. 3.7.
[^137]: Clase 04 (2022) p028 (`02:16:29 – 02:21:33`), `Material_Curso/OpenFING/Teorico_2022/2022_clase_04_representacion_interna_datos_2.md`: "esto da una razonable precisión cuando opero con cantidades monetarias".
[^138]: `NOTAS03` pág. 19, sec. 3.7.
[^139]: Clase 04 (2022) p029 (`02:21:33 – 02:22:50`).
[^140]: Clase 04 (2022) p028 (`02:16:29 – 02:21:33`): "No conozco ningún hardware que tenga soporte por hardware del tipo moneda"; y p029: "si encima me suman algún millón y ni siquiera se aumenta, sería horrible".

# Capítulo 11 · Representación en C

## Lo que el compilador hace con los bits

El Práctico 2 y el Taller 2 piden escribir programas en C para manipular la representación interna. El objetivo es favorecer la comprensión de cómo se almacenan los distintos tipos y cómo la computadora los manipula.[^141]

Las convenciones de la Presentación del Práctico 2 son estas:[^142]

> **Figura:** tipos de C que se usan en el curso

| Tipo | Tamaño | Representación |
|---|---|---|
| `char` | 8 bits | Entero con signo, Ca2 |
| `short` | 16 bits | Entero con signo, Ca2 |
| `int` | 32 bits | Entero con signo, Ca2 |
| `long` | 64 bits | Entero con signo, Ca2 |
| `float` | 32 bits | IEEE 754 de simple precisión |
| `double` | 64 bits | IEEE 754 de doble precisión |

El tipo `bool` no está permitido en el curso: en los tipos enteros, cualquier valor positivo vale como verdadero. Los `float` y `double` en general no se usan, salvo en los ejercicios 8 y 9 del Práctico 2, que piden interpretar variables `int` como si fueran `float`.[^143]

## Asignar a una variable más chica o más grande

Los resultados se ajustan al tamaño de la variable, y hay dos casos:[^144]

> **Figura:** qué pasa al asignar

| Caso | Regla | Ejemplo de la Presentación |
|---|---|---|
| Sobran bits | Se guardan los n bits menos significativos | `char var8bits = 253 + 61;` (314) es `1 0011 1010` y queda `0011 1010`, o sea 58 |
| Faltan bits | Se agregan bits según el signo (extensión de signo) | `char var8bits = -3;` es `1111 1101`; en un `short` queda `1111 1111 1111 1101` |

## Con signo y sin signo

Los tipos `unsigned char`, `unsigned short`, `unsigned int` y `unsigned long` almacenan enteros sin signo. Lo que cambia son las operaciones y los operadores que exigen interpretar los datos, como las comparaciones.[^145]

> **El docente:** "se va a fijar en el bit que corresponda al tipo que ustedes declararon." — Clase 04 (2022)[^146]

Es la idea del capítulo 5: la computadora siempre suma igual y genera carry y overflow; el compilador elige cuál mirar según el tipo declarado.

La Presentación propone esta pregunta, que es una forma de responder la teórica (c) del Práctico 2:

```c
char num1 = 128;
char num2 = 120;
char val = num1 > num2 ? 100 : 120;
```

¿Qué guarda `val`? ¿Qué pasaría si las variables fueran `unsigned`? Pensala con el rango de `char` en Ca2 (capítulo 4).

## Operaciones

- El operador menos entre enteros hace el complemento a dos: con `char num = 18;` (`0001 0010`), `char neg = -num;` guarda `1110 1110`, que es −18.[^147]
- La suma y la resta se implementan con el algoritmo clásico de Ca2.
- La división es **entera**: con `short dividendo = 4; short divisor = 5;` el resultado de `dividendo / divisor` es 0.[^148]
- Si se opera con variables de distinta precisión, los operandos de menor precisión se promueven al tipo de mayor precisión (`char → short → int → long`, `float → double`), y lo hace el compilador.[^149]

> **Figura:** los operadores de bits de C

| Operador | Operación |
|---|---|
| `&` | AND bit a bit |
| `\|` | OR bit a bit |
| `^` | XOR bit a bit |
| `~` | Negación bit a bit |
| `>>` | Desplazamiento a la derecha |
| `<<` | Desplazamiento a la izquierda |

## Extraer bits de una tira

El Práctico 2, ejercicio 4, pide `int extraerBits(int palabra, int bitAlto, int bitBajo)`, que devuelve los bits desde `bitAlto` hasta `bitBajo`. El ejemplo de la letra: con `palabra = ...000111001101`, `bitBajo = 2` y `bitAlto = 6`, devuelve los bits 6..2, que son `10011`.[^150]

> **Paso a paso:** extraer los bits `bitAlto..bitBajo`
> 1. Desplazá la palabra a la derecha `bitBajo` lugares, con `>>`: el bit `bitBajo` pasa a ser el bit 0.
> 2. Armá una máscara con tantos unos como bits se extraen (`bitAlto − bitBajo + 1`).
> 3. Hacé un AND, `&`, entre lo desplazado y la máscara.

Con la división entera es lo mismo. Dividir entre `2ᵏ` corre los bits k lugares a la derecha, y el resto de dividir entre `2ᵏ` es quedarse con los k bits menos significativos. Esa es la equivalencia entre `>>` y `/`, y entre `&` y `%`, para números sin signo, que pregunta la teórica (b).[^151]

## Un ejemplo: Práctico 2, ejercicio 1 c)

```c
char a = -3;
char b = 0x80;
short res = a + b;
```

> **Paso a paso:**
> 1. `a = −3` en 8 bits es `FD`.
> 2. `b = 0x80` en `char` es `10000000`, que en Ca2 vale −128.
> 3. La suma se hace con promoción a un tipo más grande: `−3 + (−128) = −131`.
> 4. En el `short` queda `FF7D`, la representación de −131 en 16 bits.

Los valores `FD`, `80`, `FF7D` y −131 son los de la verificación del módulo.[^152]

> **Ojo:** el signo se propaga en las promociones. Si `b` no fuera un `char` con signo, el `0x80` no valdría −128 y el resultado cambiaría.

## Banderas en C: el Parcial 2024, ejercicio 1

El ejercicio pide sumar números de punto fijo en C y devolver las banderas Z, V y N. La solución oficial tiene errores, y vale la pena conocerlos porque son fáciles de cometer al escribir C a mano:[^153]

1. Sobra un `)` al final del `return`: no compila tal cual.
2. `resultado & 0xFFFF == 0` se evalúa como `resultado & (0xFFFF == 0)` por la precedencia de los operadores: la comparación se hace antes que el `&`. Z nunca vale 1. Lo mismo pasa con `resultado & 0x8000 != 0`, que es `resultado & 1`, y N copia el bit 0.
3. Como `resultado` es `int`, la suma `num1 + num2` no desborda, y la prueba de V nunca se cumple.

> **Idea clave:** en C, poné paréntesis siempre que mezcles `&` con `==` o `!=`. Y calculá el overflow con un tipo del tamaño de los operandos, no con uno más grande.

> **Figura:** los ejercicios de C del módulo y el capítulo que los prepara

| Ejercicio | Qué pide | Capítulo |
|---|---|---|
| Práctico 2, ej. 1 | Valor de variables tras asignaciones | 5 y 11 |
| Práctico 2, ej. 2 | `sumaBCD` | 6 |
| Práctico 2, ej. 3 | Ca1 a VAS, y Ca2 a desplazamiento con D = 128 | 4 |
| Práctico 2, ej. 4 | `extraerBits` | 11 |
| Práctico 2, ej. 5 | Paridad de una palabra de 32 bits | 11 (y módulo 02) |
| Práctico 2, ej. 6 | Suma de 16 bits con banderas Z, V y C | 5 |
| Práctico 2, ej. 7 | `rotar` | 11 |
| Práctico 2, ej. 8 | `mediaASimple` | 8 |
| Práctico 2, ej. 9 | `multiplicarPuntoFlotante` sin usar `float` | 9 |
| Taller 2, ej. 2 | Ca2 y VAS de 8 a 16 bits; checksum | 5 (y módulo 02) |

> **Probá vos:** Práctico 2, ejercicio 1 a) y b): valor binario de cada variable luego de cada asignación. Solución en Practicar, capítulo 6.

> **Probá vos:** Práctico 2, ejercicio 6: suma de dos enteros de 16 bits en Ca2 que devuelve una palabra de 19 bits con Z, V, C y el resultado. Solución en Practicar, capítulo 6.

> **Probá vos:** Práctico 2, teóricas (a), (b) y (c). Solución en Practicar, capítulo 6.

> **Control:** ¿qué relación hay entre `>> 4` y `/ 16` al extraer un nibble? ¿Para qué números se planteó esa equivalencia?

> **Preguntado en:** Parcial 2024, ejercicio 1; Parcial 2026, pregunta 3 (banderas de media precisión, en C); Examen febrero 2025, pregunta 1 (`short2BCD`).

[^141]: `Practico02.pdf`, objetivos (`Material_Curso/Temario/03_Representacion_interna_de_datos/`).
[^142]: `Practico02.pdf`, guía; `Presentacion-practico2-2026.pdf`, diapositivas "Tipos de datos enteros" y "Punto Flotante".
[^143]: `Presentacion-practico2-2026.pdf`, diapositivas "Tipos de datos enteros" y "Punto Flotante".
[^144]: `Presentacion-practico2-2026.pdf`, diapositiva "Asignaciones (2)".
[^145]: `Presentacion-practico2-2026.pdf`, diapositiva "Tipos entero sin signo".
[^146]: Clase 04 (2022) p006 (`00:25:14 – 00:30:14`), `Material_Curso/OpenFING/Teorico_2022/2022_clase_04_representacion_interna_datos_2.md`.
[^147]: `Presentacion-practico2-2026.pdf`, diapositiva "Operaciones (1)".
[^148]: `Presentacion-practico2-2026.pdf`, diapositiva "Operaciones (2)".
[^149]: `Presentacion-practico2-2026.pdf`, diapositivas "Coerción implícita (Promoción de tipos)" y "Operadores binarios".
[^150]: `Practico02.pdf`, ejercicio 4. Ejemplo comprobado en `VERIF03`: "[C] P2 Ej. 4: ejemplo de la letra".
[^151]: `Practico02.pdf`, teórica (a) y (b). La equivalencia entre el resto y quedarse con los n bits menos significativos está en `NOTAS03` pág. 14, sec. 3.5.4; el desplazamiento para obtener el nibble superior, en `NOTAS03` pág. 15, sec. 3.5.6. El cociente y el resto con potencias de 2, aplicado a la extracción, es el razonamiento de esta edición.
[^152]: `Practico02.pdf`, ejercicio 1 c); `VERIF03`: "P2 Ej. 1 c) a, b, res = a + b = FD 80 FF7D -131".
[^153]: `solPrimerParcialAC2024.pdf` págs. 2 (letra) y 6 (solución), en `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2024/`. Los tres errores en `VERIF03`: "ERRATA Parcial 2024 Ej. 1 (solución oficial)"; la versión corregida (c) está en Practicar.

# Capítulo 12 · ¿Qué representación uso?

## El código no dice qué es

Una tira de bits no trae escrito qué representa. El docente lo dice sin vueltas: la computadora no sabe si está sumando naturales o Ca2, y decidir qué significa un código no es un problema de la máquina.

> **El docente:** "Es una responsabilidad de quien la programa." — Clase 04 (2022)[^154]

La decisión la toma el programador. Cuando en un lenguaje se define una variable `int` o `unsigned int`, se está eligiendo la representación y condicionando qué hará el compilador para detectar un desborde.[^155]

> **Idea clave:** antes de calcular nada, preguntate qué representación pide la letra. La misma tira da valores distintos según cómo se lea.

## Elegir según el dato

```mermaid
flowchart TD
    Q["¿Qué dato hay que guardar?"] --> T{"Texto"}
    Q --> E{"Entero"}
    Q --> R{"Número fraccionario"}
    T --> C["Caracteres: ASCII, UTF-8<br/>String: ASCIIZ o largo + contenido"]
    E -->|"Sin signo:<br/>contador, dirección, puntero"| N["Natural"]
    E -->|"Con signo"| CA2["Ca2"]
    E -->|"Dígitos decimales<br/>sin perder precisión"| BCD["Decimal o BCD"]
    R -->|"Dinero"| M["Punto fijo decimal<br/>(tipo moneda)"]
    R -->|"Rango chico,<br/>hardware simple"| PF["Punto fijo"]
    R -->|"Rango grande"| FL["Punto flotante IEEE 754"]
```

> **Figura:** la letra dice… y qué representación corresponde

| La letra dice | Representación | Capítulo |
|---|---|---|
| "Texto", "letras", "carácter" | ASCII o UTF-8 | 1 |
| "Cadena", "string" | ASCIIZ o largo más contenido | 2 |
| "Contador", "dirección", "sin signo" | Natural | 3 |
| "Entero con signo", "Ca2", "complemento a 2" | Ca2 (la que usan los lenguajes y el hardware) | 4 y 5 |
| "Desplazamiento", "exponente" | Desplazamiento (exponente de IEEE) | 4 y 8 |
| "Decimal", "BCD", "empaquetado" | Un dígito por nibble | 6 |
| "n bits y f fraccionarios" | Punto fijo | 7 |
| "Precisión simple, doble, media", "IEEE" | Punto flotante | 8 y 9 |
| "Cantidad monetaria" | Punto fijo decimal | 10 |

Las razones que dan las Notas y las clases, resumidas:[^156]

| Representación | Para qué conviene | Su inconveniente |
|---|---|---|
| Natural | Contadores, direcciones, punteros; es la más simple | No hay negativos; el carry avisa el desborde |
| VAS | Es muy sencilla | Dos ceros; no conserva orden ni operaciones |
| Ca1 | Los negativos se arman complementando bit a bit | Dos ceros; el orden de los códigos no coincide |
| Desplazamiento | Conserva el orden; un solo cero; sirve para el exponente | Los algoritmos de las operaciones son más complejos |
| Ca2 | Suma con el mismo algoritmo con y sin signo; un solo cero; es el estándar | No conserva el orden; hay un negativo más que positivos |
| Decimal y BCD | No se pierde precisión con dígitos decimales | El decimal con ASCII usa 10 de 256 códigos; BCD usa 4 bits por dígito |
| Punto fijo | Usa el mismo hardware que los enteros | Rango limitado |
| Punto flotante | Rango muy grande; estándar de intercambio | Huecos y pérdida de precisión |
| Moneda (punto fijo decimal) | Precisión hasta el centavo | No hay soporte de hardware; lo dan algunos lenguajes |

## La misma tira, tres lecturas

El Parcial 2016, pregunta 1, es el mejor ejemplo del capítulo. Da la tira `1100100011000000` y pide su valor leída como tres cosas distintas.[^157]

> **Figura:** `1100100011000000` leída de tres maneras

| Lectura | Cómo se llega | Valor |
|---|---|---|
| Media precisión (`S E F`) | `1 10010 0011000000`: `S = 1`; `E = 18`, o sea `e = 18 − 15 = 3`; `1,0011 × 2³ = 1001,1` | −19/2 |
| Punto fijo, 16 bits y 8 fraccionarios | Es negativo (bit de signo en 1): el Ca2 da `0011011101000000`, que vale 55,25 | −221/4 |
| Desplazamiento `d = 2¹⁵`, como entero | El valor es el código menos `2¹⁵`: queda `0100100011000000`, es decir `48C0` | 18624 |

Los tres valores, −19/2, −221/4 y 18624, son los de la verificación del módulo, y la lectura como punto fijo es la del Práctico 1, ejercicio 7 c).[^158]

> **Ojo:** el bit más significativo vale 1 en las tres lecturas y significa cosas distintas. En la media precisión y en el punto fijo es el signo negativo. En el desplazamiento no es un signo: indica que el código es mayor o igual que `d`, o sea que el número es positivo o cero.

> **Probá vos:** Parcial 2016, pregunta 1: la tira `1100100011000000` en media precisión, en punto fijo con 8 fraccionarios y en desplazamiento. Solución en Practicar, capítulo 6.

> **Probá vos:** Examen julio 2015, pregunta 2: clasificar números de media precisión (normalizado, desnormalizado, infinito, etc.). Solución en Practicar, capítulo 6.

> **Control:** para cada fila de la tabla de razones, ¿en qué situación elegirías esa representación y cuál es su inconveniente principal?

> **Preguntado en:** Parcial 2016, pregunta 1; Parcial 2024, pregunta 1; Examen diciembre 2024, pregunta 3; Examen julio 2015, pregunta 2.

[^154]: Clase 04 (2022) p006 (`00:25:14 – 00:30:14`), `Material_Curso/OpenFING/Teorico_2022/2022_clase_04_representacion_interna_datos_2.md`.
[^155]: Clase 04 (2022) p006: "Como ustedes en un lenguaje de programación definen variables enteras, las int, o definen las unsigned int, están tomando una decisión".
[^156]: Resumen de este cuadernillo a partir de `NOTAS03` págs. 9–19 y de Clase 03 (2022) p018 a p020 y Clase 04 (2022) p002, p016 y p029.
[^157]: `solParcial2016.pdf` pág. 1 (`Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/`). El enunciado se resume según `plan_edicion_03.md` §7.
[^158]: `VERIF03`: "Parcial 2016 P1 A) media = -19/2", "B) punto fijo 8 frac. = -221/4" y "C) desplazamiento 2^15 = 18624"; "P1 Ej. 7 c) 1100100011000000 con 8 fraccionarios". Los pasos intermedios (`E = 18`, `0011011101000000`, `48C0`) se hicieron a mano y coinciden con esos valores.

# Capítulo 13 · Ficha de repaso

## Todo en una página

Esta ficha resume los capítulos 1 a 12; el origen de cada dato está en las notas de esos capítulos.[^159]

> **Figura:** rango y propiedades de los enteros

| Representación | Rango (n bits) | Ceros | Conserva el orden | Suma con aritmética binaria |
|---|---|---|---|---|
| Natural | `0` a `2ⁿ − 1` | 1 | Sí | Sí (carry en 1: no entra) |
| VAS | `−(2ⁿ⁻¹ − 1)` a `2ⁿ⁻¹ − 1` | 2 | No | No |
| Ca1 | `−(2ⁿ⁻¹ − 1)` a `2ⁿ⁻¹ − 1` | 2 | No | Las Notas no lo analizan |
| Desplazamiento | `−d` a `2ⁿ − d − 1` | 1 | Sí | No (da `n1 + n2 + 2d`) |
| Ca2 | `−2ⁿ⁻¹` a `2ⁿ⁻¹ − 1` | 1 | No | Sí |

> **Figura:** fórmulas y reglas para el examen

| Tema | Qué recordar |
|---|---|
| Natural | `0 ≤ N ≤ 2ⁿ − 1`; carry final en 1 es desbordamiento |
| Ca2, negar | Complemento a 1 más 1; copiar hasta el primer 1 y cambiar el resto; `2ⁿ − N` |
| Ca2, resta | `A − B = A + not B + 1` |
| Overflow en Ca2 | `V = cₙ ⊕ cₙ₋₁`; dos sumandos del mismo signo con resultado de signo distinto |
| Banderas | Z (resultado cero), N (bit más significativo), C (carry), V (overflow) |
| Extensión de signo | En Ca2, copiar el bit de signo a la izquierda |
| Multiplicación en Ca2 | Resultado en `2n` bits; se pierde la propiedad de conservar el producto |
| BCD | 4 bits por dígito; último nibble: `C` positivo, `D` negativo, `F` sin signo |
| Punto fijo | Parte entera de `N × 2ᶠ`, en Ca2; producto: dividir entre `2ᶠ` |
| UTF-8 | 1 a 6 bytes; ASCII en 1 byte `0xxxxxxx` |

> **Figura:** punto flotante IEEE 754

| Formato | `S` | `E` | `F` | `d` |
|---|---|---|---|---|
| Media (curso) | 1 | 5 | 10 | 15 |
| Simple | 1 | 8 | 23 | 127 |
| Doble | 1 | 11 | 52 | 1023 |

| Clase | `E` | `F` | Valor |
|---|---|---|---|
| Normalizado | ni todo 0 ni todo 1 | cualquiera | `(−1)^S · 1,F · 2^(E − d)` |
| Desnormalizado | todo 0 | distinta de 0 | `(−1)^S · 0,F · 2^(1 − d)` |
| Cero | todo 0 | 0 | ±0 |
| Infinito | todo 1 | 0 | ±∞ |
| NaN | todo 1 | distinta de 0 | no es un número |

Para codificar un real: signo, pasar a binario, normalizar a `1,F × 2ᵉ`, completar `F` (cortando, en el curso) y calcular `E = e + d`. Para sumar: alinear al exponente mayor, sumar mantisas, normalizar. Para multiplicar: sumar exponentes, multiplicar mantisas, normalizar.

## Errores críticos

> **Figura:** los errores que más cuestan y cómo evitarlos

| Error | Cómo evitarlo |
|---|---|
| Mirar solo el carry en Ca2 | El overflow es `cₙ ⊕ cₙ₋₁`; en naturales, el carry. |
| Dar el rango de Ca2 como el de VAS | Ca2 llega a `−2ⁿ⁻¹`; VAS y Ca1, solo a `−(2ⁿ⁻¹ − 1)`. |
| Creer que desplazamiento y Ca2 son lo mismo | Desplazamiento conserva el orden y suma mal; Ca2 suma bien y no conserva el orden. |
| Olvidar que `1000…0` es el negativo en Ca2 | Por convención es `−2ⁿ⁻¹`, no `+2ⁿ⁻¹`. |
| Leer la fórmula de las Notas `2^(e+127)` | Es `2^(E − 127)`, con `E = e + 127` guardado. |
| Usar `E − d` para los desnormalizados | Su exponente es `1 − d`, no `0 − d`. |
| Sumar números muy distintos y esperar el resultado exacto | Hay *shift out*: el chico desaparece. |
| Confundir `f` con `n − f` en punto fijo | `f` es la cantidad de bits fraccionarios; la parte entera tiene `n − f`. |
| Cortar o redondear sin decirlo | En el curso se corta; el estándar redondea. Si cambia el resultado, aclararlo. |
| `a & b == 0` en C | `==` va antes que `&`: poner paréntesis. |
| Guardar dinero en flotante | Usar punto fijo decimal. |

> **Control:** cerrá este cuadernillo, contestá por escrito las preguntas de autoevaluación de Practicar (capítulo 3) sin mirar, y recién después compará con las respuestas. Si una no sale, volvé al capítulo que corresponde y repetila más tarde.

[^159]: Capítulos 1 a 12 de este cuadernillo, con sus fuentes (`NOTAS03`, Clase 03 y Clase 04 de 2022, Prácticos, Talleres y pruebas anteriores) y `Proyecto/Verificaciones/03_Representacion_interna_de_datos/verif_03_salida.txt`.

