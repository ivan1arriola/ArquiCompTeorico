---
modulo: "03"
titulo: "Representación interna de datos"
edicion: "Practicar"
bajada: "Ejercicios reales de enteros, punto fijo, punto flotante y programas en C, con ayudas decrecientes y soluciones al final."
---

# Capítulo 1 · Cómo usar este cuadernillo

Este cuadernillo trae solo ejercicios reales del curso, con su origen. Las letras van primero y las soluciones al final, separadas, para que se pueda practicar sin verlas. En el examen no se puede usar calculadora ni material, y para aprobar hay que contestar correctamente un ejercicio entero y dos preguntas.[^1]

## Cómo trabajar

1. Intentar cada ejercicio antes de mirar la ayuda o la solución.
2. Comprobar el resultado antes de ir a las soluciones: una suma se controla con la operación inversa, una conversión se lee al revés (de la tira al número) y un punto flotante se decodifica de nuevo con `(-1)^S · 1,F · 2^(E − d)`.
3. Para recuperar de memoria (capítulo 3): cerrar el módulo, contestar por escrito cada pregunta sin mirar y recién después comparar con la respuesta, anotando qué faltó o qué estaba mal.
4. Practicar de manera intercalada: alternar un ejercicio de enteros (complemento a 2, banderas), uno de punto flotante y uno de programas en C en lugar de agotar un tipo antes de pasar al siguiente.
5. Cada solución dice de qué tipo es: **(a) oficial** (está en un archivo del curso), **(b) OpenFING** (resuelta en video) o **(c) propia verificada** (elaborada para este material y verificada con `verif_03.py`).[^2]

## Convenciones de este módulo

- En punto flotante, la mantisa se **corta** (se descartan los bits que no entran), como hace el docente en el video de OpenFING del Práctico 1, Ej. 10. Cuando el redondeo daría otra cosa, la solución lo dice.[^3]
- El desplazamiento del exponente es `d = 2^(n−1) − 1` (n = bits del exponente): 127 en simple precisión y 15 en media precisión.[^4]
- En las banderas, `Z` es cero, `N` es negativo, `C` es acarreo (carry) y `V` es overflow en complemento a 2. En una resta `A − B`, `C` es el acarreo de la suma `A + not B + 1`.[^5]

## Qué hay en cada capítulo

> **Figura:** recorrido del cuadernillo, de la ayuda máxima a la práctica sin ayuda.

| Capítulo | Qué contiene |
|---|---|
| 2 · Práctica guiada | Cinco niveles con ayuda decreciente, sobre consignas reales |
| 3 · Autoevaluación | Ocho preguntas teóricas para contestar de memoria |
| 4 · Ejercicios | Solo la letra, agrupada por origen: Práctico 1, Taller 1, Taller 2, Práctico 2, parciales y exámenes |
| 5 · Simulacro | Cinco consignas reales: dos de desarrollo y tres preguntas |
| 6 · Soluciones | Todas las soluciones, en el mismo orden que los ejercicios |
| 7 · Siglas | Siglas, variables y abreviaturas de rutas |

[^1]: Instrucciones de los exámenes: "No puede utilizar material ni calculadora" y "Para aprobar debe contestar correctamente un ejercicio entero y dos preguntas" (EX `2026/solExAC202602.pdf`, pág. 1; EX `2024/solExAC202412.pdf`, pág. 1). Abreviaturas de rutas, todas bajo `Material_Curso/` salvo V03: T03 = `Temario/03_Representacion_interna_de_datos/`; PA = `Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/`; EX = `Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/`; OF = `OpenFING/Practico_2020/`; V03 = `Proyecto/Verificaciones/03_Representacion_interna_de_datos/` (en la raíz del repositorio).
[^2]: Los valores de las soluciones (c) están en `verif_03_salida.txt` (todas las comprobaciones sin fallas) y los programas en C en `soluciones_c_03.c`, ambos en V03.
[^3]: OF `2020_practico_01_ej10.md`; criterio de parada "cuando tengo todos los dígitos correspondientes para la representación en la mantiza", bloque `00:35:25 – 00:40:29`.
[^4]: Notas, pág. 17 (simple y media precisión); Parcial 2023, Pregunta 4, solución oficial: "d = 2^(5−1) − 1 = 15" (PA `solParcial2023.pdf`, pág. 4).
[^5]: Notas, pág. 12: "A − B = A + (−B) = A + not B + 1".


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
| 1 | Resuelto completo, con el porqué de cada paso | Notas de Teórico, ejemplo −118,625 (págs. 18–19) | Se ve en el propio nivel |
| 2 | Parcialmente resuelto: primeros pasos y pistas | Parcial 2025, Pregunta 1 | Parcial 2025, Pregunta 1 |
| 3 | Solo pistas | Práctico 1 (2026), Ej. 6 | Práctico 1, Ej. 6 |
| 4 | Una pista por consigna | Práctico 1 (2026), Ej. 7 | Práctico 1, Ej. 7 |
| 5 | Sin ayuda, con una pista mínima | Parcial 2023, Pregunta 4 | Parcial 2023, Pregunta 4 |

## Nivel 1 · Resuelto completo: −118,625 en IEEE 754 simple

> **Origen:** Notas de Teórico, sec. 3.6.3.3, ejemplo "−118,625" (págs. 18–19). Es el ejemplo del propio curso.

Consigna: codificar el número decimal −118,625 en el formato IEEE 754 de simple precisión (1 bit de signo, 8 de exponente, 23 de fracción).[^6]

Primero la idea: un flotante guarda tres cosas, el signo, el exponente (en desplazamiento) y lo que viene después de la coma de la mantisa normalizada `1,F`. Entonces hay que escribir el número como `1,F × 2^e` y leer de ahí los tres campos.

> **Figura:** conversión de −118,625 a simple precisión, paso a paso.

```text
Paso 1 · signo:            el número es negativo                          S = 1
Paso 2 · valor absoluto:   118,625 en base 2                              1110110,101
Paso 3 · normalizar:       mover la coma hasta dejar un solo 1 a la       1,110110101 × 2^6
                           izquierda (6 lugares)
Paso 4 · fracción F:       lo que está a la derecha de la coma,           F = 11011010100000000000000
                           completado con ceros hasta 23 bits
Paso 5 · exponente:        e = 6 y en simple d = 127, entonces            E = 6 + 127 = 133 = 10000101
Paso 6 · armar S | E | F:  1 | 10000101 | 11011010100000000000000

Control: E − 127 = 6;  1,110110101 × 2^6 = 1110110,101;  signo 1 → −118,625 ✔
```

> **Ojo:** la fórmula impresa en la pág. 17 de las Notas, `2^(e+127)`, hay que leerla con `E = e + 127`, o sea que el exponente real es `E − 127`.

## Nivel 2 · Parcialmente resuelto: Parcial 2025, Pregunta 1

> **Origen:** Parcial 2025, Pregunta 1

Consigna: sean las siguientes tiras de bits que representan dos números en punto flotante de media precisión: A = `1100 0000 0100 0000` y B = `0011 1111 1000 0000`. Indique qué números representan en decimal. Realice la suma C = A + B utilizando el algoritmo de suma de punto flotante. Muestre los cálculos realizados.[^7]

> **Figura:** decodificación de A y B en media precisión (1/5/10, d = 15), con lo que falta completar.

```text
A = 1100 0000 0100 0000   →   S = 1     E = 10000     F = 0001000000
    exponente real e = E − 15 = ...              A = −1,0001 × 2^... = ...

B = 0011 1111 1000 0000   →   S = 0     E = ...       F = ...
    exponente real e = ... − 15 = ...            B = 1,... × 2^... = ...
```

Después hay que seguir el algoritmo de las Notas: alinear los exponentes llevando el menor al mayor (con el 1 omitido), sumar las mantisas teniendo en cuenta los signos y normalizar.[^8]

> **Figura:** esqueleto de la suma, para completar.

```text
Los signos son distintos  →  se resta el módulo menor del mayor y el signo es el del mayor módulo.
Alinear:       el exponente de A es ...  y el de B es ...  →  B se corre ... lugar(es) a la derecha.
Restar:        ...,... − ...,... = ...,...
Normalizar:    ... = 1,... × 2^...        →   E = ... + 15 = ...
Resultado:     C = S | E | F = ... | ... | ...      (en 16 bits, agrupados de a 4: ...)
```

Pista: si dos números de signo opuesto se restan, el resultado puede quedar con ceros a la izquierda y entonces hay que correr la coma hacia la derecha y **restar** del exponente. Solución en el capítulo 6 (Parcial 2025, Pregunta 1).

## Nivel 3 · Solo pistas: Práctico 1 (2026), Ej. 6

> **Origen:** Práctico 1 (2026), Ej. 6 · `T03/Practico01_2026.pdf`, pág. 2

Consigna: realizar las siguientes operaciones en complemento a 2, indicando el valor de las banderas (o bits de condición) Z (cero), N (negativo), C (acarreo) y V (overflow). Las banderas son indicadores de un solo bit (0 o 1) que registran características del resultado de la última operación matemática de la ALU. a) `0x2977 + 0x5689`; b) `0xCAFE + 0xB007`; c) `0xF21C + 0x0DE4`; d) `0x5789 − 0x021F`.

Pistas:

- Pasá cada número hexadecimal a binario de a 4 bits y sumá en columnas, de derecha a izquierda, anotando los acarreos.
- `Z` se mira en el resultado (¿son todos ceros?) y `N` es el bit más significativo del resultado.
- `C` es el acarreo que sale del bit 15; `V` vale `c16 xor c15` (el acarreo que sale del bit 15 contra el acarreo que entra a él), o dicho con los signos: los sumandos tienen el mismo signo y el resultado tiene otro.[^9]
- En la resta `A − B` calculá `A + not B + 1` y tomá `C` de **esa** suma.

Solución en el capítulo 6 (Práctico 1, Ej. 6).

## Nivel 4 · Una pista por consigna: Práctico 1 (2026), Ej. 7

> **Origen:** Práctico 1 (2026), Ej. 7 · `T03/Practico01_2026.pdf`, pág. 2

Consigna: se tiene un número fraccional expresado en punto fijo, asumiendo que se disponen de 16 bits en total y 6 bits para la parte fraccional.

- a) Indique el mayor número representable. Pista: es el mayor entero en complemento a 2 de 16 bits, dividido por `2^6`.
- b) Represente 5,125 y −8,75. Pista: multiplicá por `2^6` (o sea, corré la coma 6 lugares), pasá a binario con 16 bits y, para el negativo, complementá a 2.
- c) Dada la siguiente tira de bits: `1100100011000000`, provea el resultado numérico resultante de interpretar la tira provista como punto fijo (8 bits para la parte fraccionaria en este caso). Pista: la tira es un complemento a 2; el módulo se saca complementando de nuevo y la coma queda 8 lugares desde la derecha.

Las pistas se apoyan en la regla de las Notas: la representación sale de multiplicar N por `2^f` y representar el resultado en complemento a 2.[^10] Solución en el capítulo 6 (Práctico 1, Ej. 7).

## Nivel 5 · Práctica autónoma con pista mínima

> **Origen:** Parcial 2023, Pregunta 4

Consigna: convierta −128 y 2^−17 a punto flotante de media precisión (1 bit de signo, 5 de exponente, 10 de mantisa).[^11]

Pista: uno de los dos números cae por debajo del menor exponente que se puede guardar en un normalizado de media precisión. Solución en el capítulo 6 (Parcial 2023, Pregunta 4).

[^6]: Notas, pág. 18 (letra y primeros pasos) y pág. 19 (fracción, exponente y resultado). Verificado en `verif_03_salida.txt`: "Notas IEEE: −118,625 en simple = (1, '10000101', '11011010100000000000000')".
[^7]: PA `2025/solPrimerParcialAC2025.pdf`, pág. 1 (letra). Valores comprobados en `verif_03_salida.txt`: "Parcial 2025 P1: A y B = (−17/8, 15/8)".
[^8]: Notas, pág. 18, sec. 3.6.3.2: "Para la suma se debe:" [...] "alinear los exponentes (llevando el menor al mayor), adecuando concordamentemente [sic] la mantisa (teniendo en cuenta el 1 omitido)" [...] "sumar las mantisas teniendo en cuenta los signos" [...] "normalizar, acomodando la mantisa y el exponente, si corresponde".
[^9]: Regla deducida en Taller 1, Ej. 1 (d); Notas, pág. 13: "hay que verificar la existencia de acarreo en los dos bits más significativos". Comprobada en las 256 sumas de 4 bits (`verif_03_salida.txt`, "T1 d)").
[^10]: Notas, pág. 16, sec. 3.6.2 (ejemplo 15,25 en 10 bits con 5 fraccionarios).
[^11]: PA `solParcial2023.pdf`, pág. 1 (letra).


# Capítulo 3 · Autoevaluación

Contestá por escrito, sin mirar el módulo. Después compará con la respuesta del capítulo 6. Si una no sale, volvé al capítulo de Aprender que se indica y repetila más tarde.

## Pregunta 1

> **Origen:** Práctico 1 (2026), pregunta teórica (b) · `T03/Practico01_2026.pdf`, pág. 1

¿Por qué en punto flotante IEEE 754 se utiliza la representación con desplazamiento para el exponente?

Solución: capítulo 6, Práctico 1 (2026), pregunta teórica (b). Repasar el capítulo 8 de Aprender.

## Pregunta 2

> **Origen:** Práctico 1 (2026), pregunta teórica (c) · `T03/Practico01_2026.pdf`, pág. 1

Discuta sobre las ventajas y desventajas de disponer de números desnormalizados.

Solución: capítulo 6, Práctico 1 (2026), pregunta teórica (c). Repasar el capítulo 8 de Aprender.

## Pregunta 3

> **Origen:** Examen diciembre 2022, Pregunta 1 · EX `2022/solExAC202212.pdf`, pág. 1

Describa el algoritmo para comparar dos números utilizando sus representaciones en Punto Flotante IEEE 754 (normalizados). Justifique el porqué de cada paso del algoritmo.

Solución: capítulo 6, Examen diciembre 2022, Pregunta 1. Repasar los capítulos 4 y 8 de Aprender.

## Pregunta 4

> **Origen:** Taller 1 (2026), Ejercicio 1 (b) · `T03/taller01-letra.pdf`, pág. 1

Indicar qué propiedades cumple cada representación (valor absoluto y signo, complemento a 1, complemento a 2, desplazamiento 2^(n−1)): ¿preserva el orden relativo?, ¿tiene única representación para el 0?, ¿preserva la suma?, ¿preserva la multiplicación?

Solución: capítulo 6, Taller 1 (2026), Ej. 1. Repasar el capítulo 4 de Aprender.

## Pregunta 5

> **Origen:** Taller 1 (2026), Ejercicio 1 (d) · `T03/taller01-letra.pdf`, pág. 1

Deduzca la regla que determina cuándo existe overflow en la suma de números representados en complemento a 2, a partir de los bits de carry. Reflexione sobre los signos de los operandos y su relación con el overflow.

Solución: capítulo 6, Taller 1 (2026), Ej. 1. Repasar el capítulo 5 de Aprender.

## Pregunta 6

> **Origen:** Práctico 2, preguntas teóricas (a) y (b) · `T03/Practico02.pdf`, pág. 1

(a) Explique cómo se pueden utilizar los operadores `&` y `>>` para extraer un conjunto de bits dentro de una tira. (b) Explique cómo se pueden utilizar las operaciones `/` (división entera) y `%` (módulo) para extraer un conjunto de bits dentro de una tira.

Solución: capítulo 6, Práctico 2, preguntas teóricas (a) y (b). Repasar el capítulo 11 de Aprender.

## Pregunta 7

> **Origen:** Práctico 2, pregunta teórica (c) · `T03/Practico02.pdf`, pág. 1

Explique qué puede cambiar en un programa al definir una variable como `unsigned char` en lugar de `char`.

Solución: capítulo 6, Práctico 2, pregunta teórica (c). Repasar el capítulo 11 de Aprender.

## Pregunta 8

> **Origen:** Taller 2 (2026), Ejercicio 1 (d) · `T03/2026-Taller02-punto-flotante-y-programas.pdf`, pág. 1

Dejando los otros campos sin modificar: (i) ¿qué se gana al agregar bits al exponente? (ii) ¿Qué se gana al agregar bits de la mantisa? (iii) Si el estándar IEEE hubiera definido para precisión sencilla 1 bit para el signo, 15 bits para el exponente y los restantes 16 para la mantisa, analice qué se hubiera ganado y/o perdido con respecto a la definición actual.

Solución: capítulo 6, Taller 2 (2026), Ej. 1. Repasar el capítulo 8 de Aprender.


# Capítulo 4 · Ejercicios

Solo las letras. Cada una indica su origen exacto. Las soluciones están en el capítulo 6, en el mismo orden. Los ejercicios con la marca "(en OpenFING)" tienen su solución resuelta en video.

## Práctico 1 (2026)

Las preguntas teóricas (b) y (c) están en el capítulo 3 (preguntas 1 y 2). La (a) y los Ej. 1 y 2 son del módulo 02.

### Pregunta teórica (d) ★★★

> **Origen:** Práctico 1 (2026), pág. 1, "Preguntas teóricas" (d) · `T03/Practico01_2026.pdf`

En punto flotante IEEE 754 de simple precisión, indique cotas superiores en el error de representación de números en los rangos [0,1], [2,4], [128,256] y [2^20, 2^21].

Solución: capítulo 6, Práctico 1 (2026), pregunta teórica (d).

### Ejercicio 3 ★

> **Origen:** Práctico 1 (2026), Ej. 3 · pág. 1

Escribir los números (decimales) 1023, 45216 y 71822 en representación de enteros sin signo binario de 16 bits.

Solución: capítulo 6, Práctico 1 (2026), Ej. 3.

### Ejercicio 4 ★★ (en OpenFING)

> **Origen:** Práctico 1 (2026), Ej. 4 · págs. 1–2 · video en `OF 2020_practico_01_ej04.md`

Representar los números (decimales) 524 y −3264 en los siguientes formatos de enteros con signo de 16 bits:

- a) Valor y signo
- b) Desplazamiento
- c) Complemento a 1
- d) Complemento a 2

> **Ojo:** la letra no da el desplazamiento `d`. Hay que elegirlo y decirlo. Se usan dos en la solución: `d = 2^15` y `d = 4096`.

Solución: capítulo 6, Práctico 1 (2026), Ej. 4.

### Ejercicio 5 ★★

> **Origen:** Práctico 1 (2026), Ej. 5 · pág. 2

Considere la suma de los siguientes números hexadecimales que representan números en notación complemento a 2 de 16 bits. Reordénelos de forma de que la suma no produzca overflow. Nota: recuerde que el bit más significativo en complemento a 2 coincide con el signo.

`0x7744 + 0x5499 + 0x6788 + 0xAB68 + 0x88BD + 0x9879 = 0003`

Solución: capítulo 6, Práctico 1 (2026), Ej. 5.

### Ejercicio 6 ★★

> **Origen:** Práctico 1 (2026), Ej. 6 · pág. 2

Realizar las siguientes operaciones en complemento a 2, indicando el valor de las banderas (o bits de condición) Z (cero), N (negativo), C (acarreo) y V (overflow). Nota: recuerde que las banderas son indicadores de un solo bit (0 o 1) que registran características del resultado de la última operación matemática de la ALU.

- a) `0x2977 + 0x5689`
- b) `0xCAFE + 0xB007`
- c) `0xF21C + 0x0DE4`
- d) `0x5789 − 0x021F`

Solución: capítulo 6, Práctico 1 (2026), Ej. 6.

### Ejercicio 7 ★★

> **Origen:** Práctico 1 (2026), Ej. 7 · pág. 2

La letra completa está en el capítulo 2, Nivel 4.

Solución: capítulo 6, Práctico 1 (2026), Ej. 7.

### Ejercicio 8 ★★

> **Origen:** Práctico 1 (2026), Ej. 8 · pág. 2

Sumar los números `3EE00000h` y `3D800000h`, representados en punto flotante, formato IEEE de precisión simple (1 bit para el signo, 8 bits para el exponente y 23 bits para la mantisa) y expresar el resultado normalizado en hexadecimal.

Solución: capítulo 6, Práctico 1 (2026), Ej. 8.

### Ejercicio 9 ★★★

> **Origen:** Práctico 1 (2026), Ej. 9 · pág. 2

Representar los números 23×2^24, 23×2^−24, 1049318 y 104891 en los siguientes formatos de punto flotante:

- a) 4 bits para el exponente y 20 para la mantisa
- b) 8 bits para el exponente y 10 para la mantisa

Solución: capítulo 6, Práctico 1 (2026), Ej. 9.

### Ejercicio 10 ★★★ (en OpenFING)

> **Origen:** Práctico 1 (2026), Ej. 10 · pág. 2 · video en `OF 2020_practico_01_ej10.md`

Representar los números 67×2^−7 y 37×2^7 en punto flotante de 16 bits (signo, exponente de 5 bits y mantisa de 10 bits). Sumar ambos números. Dividir el primer número entre el segundo.

Solución: capítulo 6, Práctico 1 (2026), Ej. 10.

### Ejercicio 11 ★★★

> **Origen:** Práctico 1 (2026), Ej. 11 · pág. 3

Se desea hacer una modificación a los números de punto flotante de precisión simple del estándar de IEEE (un bit de signo, 8 bits de exponente y 23 de mantisa) para transformarlos a números de punto flotante sin signo.

1. Indicar cuál es el número más grande y el menor número mayor que cero en la representación de precisión simple de IEEE.
2. Plantear dos posibles formas de modificar el estándar para representar números sin signo (y seguir usando 32 bits), aprovechando el bit que queda disponible. Para cada una de ellas indique el mayor número y el menor número mayor que cero que se puede representar.

Solución: capítulo 6, Práctico 1 (2026), Ej. 11.

## Taller 1 (2026)

Los Ej. 2 y 3 del Taller 1 son del módulo 02.

### Ejercicio 1 ★★

> **Origen:** Taller 1 (2026), Ejercicio 1 · `T03/taller01-letra.pdf`, pág. 1. La letra trae las tablas de los ítems (a) y (b) para completar; acá van con las casillas vacías.

Representación interna de enteros.

(a) Para las siguientes representaciones en cuatro bits, contestar las siguientes preguntas:

| | Valor abs. y signo | Complemento a 1 | Complemento a 2 | Desplazamiento (2^(n−1)) |
|---|---|---|---|---|
| Menor número representable | | | | |
| Representación de −3 | | | | |
| Representación de 0 | | | | |
| Representación de +2 | | | | |
| Mayor número representable | | | | |

(b) Indicar qué propiedades cumple cada representación:

| | Preserva el orden relativo | Única representación para el 0 | Preserva la suma | Preserva la multiplicación |
|---|---|---|---|---|
| Valor absoluto y signo | | | | |
| Complemento a 1 | | | | |
| Complemento a 2 | | | | |
| Desplazamiento (2^(n−1)) | | | | |

(c) Realizar las siguientes operaciones en complemento a 2 de 4 bits, indicando overflow y los 2 bits de carry más significativos (`c4 c3`, siendo `c4 c3 c2 c1 c0` los bits de carry): `0 + 5`, `5 + 3`, `−1 − 3`, `−5 − 4`.

(d) Deduzca la regla que determina cuándo existe overflow en la suma de números representados en complemento a 2, a partir de los bits de carry. Reflexione sobre los signos de los operandos y su relación con el overflow.

(e) Se desea tomar un entero de 8 bits y almacenarlo en 16 bits. ¿Cómo lo resolvería si el número se representa: 1. en valor absoluto y signo?, 2. en complemento a dos? Tenga en cuenta que el número puede ser positivo o negativo.

Solución: capítulo 6, Taller 1 (2026), Ej. 1.

## Taller 2 (2026)

### Ejercicio 1 ★★

> **Origen:** Taller 2 (2026), Ejercicio 1 · `T03/2026-Taller02-punto-flotante-y-programas.pdf`, pág. 1

Representación interna de reales.

a. Convertir los siguientes números a su representación en punto flotante IEEE de precisión sencilla: i. 8; ii. 10,5625; iii. −17,125; iv. 0,03125 × 2^−121.

b. Sumar y multiplicar en punto flotante 10,5625 y −17,125.

c. Indicar los siguientes números en representación punto flotante IEEE de precisión sencilla: i. el número normalizado más grande representable; ii. el número desnormalizado más grande representable; iii. el número normalizado más pequeño representable en valor absoluto, distinto de cero; iv. el número desnormalizado más pequeño representable en valor absoluto, distinto de cero.

d. La letra completa de este ítem está en el capítulo 3, pregunta 8.

Solución: capítulo 6, Taller 2 (2026), Ej. 1.

### Ejercicio 2 ★★★

> **Origen:** Taller 2 (2026), Ejercicio 2 · págs. 1–2. Sin solución oficial en los archivos.

Representación interna de datos en programas.

a. Para cada una de las siguientes representaciones, escriba un programa en C que convierta un número en dicha representación, en 8 bits, a la misma representación pero utilizando 16 bits: i. complemento a dos; ii. valor absoluto y signo.

b. La suma de comprobación (checksum) es una técnica simple para detectar errores en bloques de información. El método consiste en agrupar el mensaje a transmitir en tiras de n bits, luego se suma cada una de las tiras de n bits y se toma el resultado módulo 2^n. Finalmente se agrega el complemento a dos de ese número al final del mensaje. Para decodificar se vuelve a sumar todo incluyendo el checksum y si el resultado no es 0 hubo un error.

Implemente en C un algoritmo de codificación y decodificación de mensajes utilizando un checksum. La función de codificación deberá calcular el checksum y almacenarlo en la última posición del arreglo, que se encuentra reservada para este fin. La función de decodificación deberá devolver 0 si no contiene errores y 1 si se detectó un error, dejando el mensaje sin modificar. En ambos casos, la función recibe una cadena de `char` y un entero largo que indica el largo total del arreglo, incluyendo la posición reservada para el checksum.

```c
void codificar(char* mensaje, int largo)
char decodificar(char* mensaje, int largo)
```

Considere los siguientes valores de n: i. para n = 8; ii. para n = 4.

Solución: capítulo 6, Taller 2 (2026), Ej. 2.

## Práctico 2

Las preguntas teóricas (a), (b) y (c) están en el capítulo 3 (preguntas 6 y 7). Los programas se escriben en C y se puede asumir que `char` es de 8 bits, `short` de 16, `int` de 32 y `long` de 64.[^12]

### Ejercicio 1 ★

> **Origen:** Práctico 2, Ej. 1 · pág. 2

Dados los siguientes programas en C, indique el valor binario que se almacena en cada variable luego de cada asignación:

(a)

```c
short a = 0xA87B;
short b = 0x771C;
short c = a | b;
char d = c >> 4;
```

(b)

```c
char a = 7;
char b = 0xF3;
char c = 5;
short d = a << 12 | b << 4 | c;
```

(c)

```c
char a = -3;
char b = 0x80;
short res = a + b;
```

Solución: capítulo 6, Práctico 2, Ej. 1.

### Ejercicio 2 ★★

> **Origen:** Práctico 2, Ej. 2 · pág. 2

Escribir un algoritmo que permita sumar dos enteros de hasta 2 dígitos, representados como enteros sin signo empaquetado (BCD). El resultado se expresa también en BCD empaquetado. La función tiene el siguiente encabezado:

```c
short sumaBCD(char num1, char num2);
```

Solución: capítulo 6, Práctico 2, Ej. 2.

### Ejercicio 3 ★★

> **Origen:** Práctico 2, Ej. 3 · pág. 2

Escriba funciones que realicen las siguientes conversiones de enteros de 16 bits: (a) de complemento a 1 a magnitud y signo; (b) de complemento a 2 a desplazamiento, con D = 128.

Solución: capítulo 6, Práctico 2, Ej. 3.

### Ejercicio 4 ★★

> **Origen:** Práctico 2, Ej. 4 · pág. 2

Escribir una función con el siguiente encabezado:

```c
int extraerBits(int palabra, int bitAlto, int bitBajo);
```

que dada una palabra devuelve la tira de bits de la palabra que inicia en el número `bitAlto` y termina en `bitBajo`. Por ejemplo, si los parámetros son `palabra = ...000111001101`, `bitBajo = 2`, `bitAlto = 6`, entonces la función debe devolver los bits 6..2 → `10011` (`...000111001 101`).

Solución: capítulo 6, Práctico 2, Ej. 4.

### Ejercicio 5 ★

> **Origen:** Práctico 2, Ej. 5 · pág. 2

Escribir un programa que calcule la paridad de una palabra de 32 bits.

Solución: capítulo 6, Práctico 2, Ej. 5.

### Ejercicio 6 ★★★

> **Origen:** Práctico 2, Ej. 6 · pág. 3

Escribir un programa que realice la suma entre dos enteros de 16 bits representados en complemento a 2 y devuelva una palabra de 19 bits con el siguiente formato: bit 0: bandera Z; bit 1: bandera V; bit 2: bandera C; bits 18..3: resultado de la suma (16 bits).

Solución: capítulo 6, Práctico 2, Ej. 6.

### Ejercicio 7 ★★

> **Origen:** Práctico 2, Ej. 7 · pág. 3

Escribir una función con el siguiente encabezado:

```c
short rotar(short numero, int cantidad, char sentido);
```

donde `cantidad` indica la cantidad de rotaciones de 1 bit a realizar sobre `numero`, y `sentido` indica el sentido de la rotación (0 = hacia la derecha, otro valor = hacia la izquierda).

Solución: capítulo 6, Práctico 2, Ej. 7.

### Ejercicio 8 ★★★

> **Origen:** Práctico 2, Ej. 8 · pág. 3

Escriba una función que reciba una tira de 16 bits, representando un número en punto flotante de precisión media (1 bit signo, 5 bits exponente, 10 bits parte fraccional), y devuelva el mismo número representado en punto flotante de precisión simple (1 bit signo, 8 bits exponente, 23 parte fraccional). La función tiene el siguiente encabezado:

```c
int mediaASimple(short num);
```

Solución: capítulo 6, Práctico 2, Ej. 8.

### Ejercicio 9 ★★★

> **Origen:** Práctico 2, Ej. 9 · pág. 3

Sin utilizar variables `float`, escriba una función que multiplique dos números de 32 bits, que representan números normalizados en punto flotante de simple precisión. La función tiene el siguiente encabezado:

```c
int multiplicarPuntoFlotante(int num1, int num2);
```

Solución: capítulo 6, Práctico 2, Ej. 9.

## Parciales

### Primer parcial 2026, Pregunta 1 ★★

> **Origen:** Primer parcial 2026, Pregunta 1 [4 puntos] · PA `2026/solPrimerParcialAC2026.pdf`, pág. 1

Sean los siguientes números decimales: A = 9,75 y B = 1,375.

a) Codifique A y B en punto flotante de media precisión.
b) Calcule C = A + B aplicando el algoritmo de suma de punto flotante a las representaciones (es decir, no sumando los decimales).

Solución: capítulo 6, Parcial 2026, Pregunta 1.

### Primer parcial 2026, Pregunta 2 a) ★

> **Origen:** Primer parcial 2026, Pregunta 2 [3 puntos] · PA `2026/solPrimerParcialAC2026.pdf`, pág. 1. De esta pregunta solo el ítem a) es de este módulo; el b) pide un circuito con decodificadores y es de otro módulo.

Sea x un número entero con signo representado en complemento a dos de 3 bits y la función f(x) = |x| (valor absoluto). Teniendo en cuenta que la salida está expresada en binario natural de 3 bits: a) Dar la tabla de verdad.

Solución: capítulo 6, Parcial 2026, Pregunta 2.

### Primer parcial 2026, Pregunta 3 ★★

> **Origen:** Primer parcial 2026, Pregunta 3 [4 puntos] · PA `2026/solPrimerParcialAC2026.pdf`, pág. 1

Implementar un programa que recibe un número en punto flotante de precisión media y devuelve las banderas de salida. Las banderas a considerar son Z (1 si es cero), N (1 si es negativo), Inf (1 si es infinito), NaN (1 si es NaN), Norm (1 si es normalizado). La bandera Z se almacena en el bit menos significativo del resultado, luego las otras banderas una a continuación de la otra hacia los bits más significativos en el orden presentado antes.

Solución: capítulo 6, Parcial 2026, Pregunta 3.

### Primer parcial 2025, Pregunta 1 ★★

> **Origen:** Primer parcial 2025, Pregunta 1 (4 puntos)

La letra completa está en el capítulo 2, Nivel 2.

Solución: capítulo 6, Parcial 2025, Pregunta 1.

### Primer parcial 2024, Pregunta 1 ★★

> **Origen:** Primer parcial 2024, Pregunta 1 (3 puntos) · PA `2024/solPrimerParcialAC2024.pdf`, pág. 1

Para las representaciones valor absoluto y signo, complemento a 2 y desplazamiento (d = 2^(n−1)) de n bits: a) Indicar el rango de representación. b) Codificar el cero. Incluir todas las representaciones en caso de tener varias. c) Codificar el menor y el mayor número representable.

Solución: capítulo 6, Parcial 2024, Pregunta 1.

### Primer parcial 2024, Ejercicio 1 ★★★

> **Origen:** Primer parcial 2024, Ejercicio 1 (12 puntos) · PA `2024/solPrimerParcialAC2024.pdf`, pág. 2

Se desea extender las funcionalidades del lenguaje C para números racionales. Los números racionales son expresados en punto fijo de 16 bits en total y 6 bits para la parte fraccional. Escribir una función que realice la suma entre dos números racionales y devuelva una palabra de 19 bits con el siguiente formato:

- bit 0: bandera Z (cero)
- bit 1: bandera V (overflow)
- bit 2: bandera N (negativo)
- bits 18..3: resultado de la suma (16 bits)

Solución: capítulo 6, Parcial 2024, Ejercicio 1.

### Parcial 2023, Pregunta 4 ★★

> **Origen:** Parcial 2023, Pregunta 4

La letra completa está en el capítulo 2, Nivel 5.

Solución: capítulo 6, Parcial 2023, Pregunta 4.

### Primer parcial 2022, Pregunta 4 ★

> **Origen:** Primer parcial 2022, Pregunta 4 · PA `solPrimerParcial2022.pdf`, pág. 1

a) Representar el número decimal −126 en los siguientes formatos de 8 bits: valor absoluto y signo; complemento a 2; desplazamiento (d = 127).
b) Para las representaciones indicadas en la parte anterior, indique si el número −128 es representable o justifique por qué no lo es.

Solución: capítulo 6, Parcial 2022, Pregunta 4.

### Parcial 2020, Pregunta 1 ★★

> **Origen:** Parcial 2020 (12/12/2020), Pregunta 1 · PA `solParcial2020.pdf`, pág. 1

Represente ⅓ (un tercio) en punto flotante de precisión simple y acote el error en la representación.

Solución: capítulo 6, Parcial 2020, Pregunta 1.

### Parcial 2016, Pregunta 1 ★★

> **Origen:** Parcial 2016, Pregunta 1 · PA `solParcial2016.pdf`, pág. 1

Dada la siguiente tira de bits: `1100100011000000`. Para todas las representaciones enumeradas a continuación, provea el resultado numérico resultante de interpretar la tira provista como: A) punto flotante de media precisión; B) punto fijo (8 bits para la parte fraccionaria); C) desplazamiento d = 2^15.

Solución: capítulo 6, Parcial 2016, Pregunta 1.

## Exámenes

### Examen febrero 2026, Pregunta 2 ★★

> **Origen:** Examen febrero 2026 (11/02/2026), Pregunta 2 · EX `2026/solExAC202602.pdf`, pág. 1

a) Dados los siguientes números reales: 1,0000001₂ · 2^−126 y −1,1111111₂ · 2^−1. Representar en IEEE 754 simple precisión y calcular la suma de los mismos usando el algoritmo visto en el curso.
b) Explique cuál es la utilidad de los números desnormalizados.

Solución: capítulo 6, Examen febrero 2026, Pregunta 2.

### Examen febrero 2025, Pregunta 1 ★★★

> **Origen:** Examen febrero 2025 (13/02/2025), Pregunta 1 · EX `2025/solExAC202502.pdf`, pág. 1

Implementar una función que transforme un `short` a BCD. El encabezado de la función es: `int short2bcd(short number)`. Nota: el código 1100 (C hexadecimal) indica el fin de un positivo, mientras que el 1101 (D) indica el fin de un negativo, y se ubica en la parte menos significativa del resultado.

Solución: capítulo 6, Examen febrero 2025, Pregunta 1.

### Examen diciembre 2024, Pregunta 3 ★★

> **Origen:** Examen diciembre 2024 (13/12/2024), Pregunta 3 · EX `2024/solExAC202412.pdf`, pág. 1

Para las representaciones en complemento a 1, complemento a 2 y desplazamiento (d = 2^(n−1)) de n bits: a) Indicar el rango de representación. b) Codificar el cero. c) Codificar el menor y el mayor número representable.

Solución: capítulo 6, Examen diciembre 2024, Pregunta 3.

### Examen diciembre 2023, Pregunta 1 ★★

> **Origen:** Examen diciembre 2023 (19/12/2023), Pregunta 1 · EX `2023/solExAC202312-2.pdf`, pág. 1. Este examen pide justificar todas las respuestas.

Considere las siguientes tiras de bits: `1010 1101 0110 1101` y `0110 1111 0000 1100`.

a) Calcule la suma de ambos números interpretándolos como entero sin signo de 16 bits. Indique si el resultado es representable.
b) Calcule la suma de ambos números interpretándolos como enteros en complemento a 2 de 16 bits. Indique si el resultado es representable.

Solución: capítulo 6, Examen diciembre 2023, Pregunta 1.

### Examen febrero 2023, Pregunta 1 ★★

> **Origen:** Examen febrero 2023 (22/02/2023), Pregunta 1 · EX `2023/solExAC202302.pdf`, pág. 1

a) Calcular el mínimo entero i tal que 2^i es representable como número normalizado en punto flotante IEEE 754 de simple precisión. Justifique.
b) Calcular el mínimo entero i tal que 2^i es representable como número desnormalizado en punto flotante IEEE 754 de simple precisión. Justifique.

Solución: capítulo 6, Examen febrero 2023, Pregunta 1.

### Examen diciembre 2022, Pregunta 1 ★★

> **Origen:** Examen diciembre 2022, Pregunta 1

La letra completa está en el capítulo 3, pregunta 3.

Solución: capítulo 6, Examen diciembre 2022, Pregunta 1.

### Examen diciembre 2017, Pregunta 4 ★★

> **Origen:** Examen diciembre 2017, Pregunta 4 · EX `2017/solExAC201712.pdf`, pág. 3. Es la misma idea que el Ej. 5 del Práctico 1.

Interpretando los hexadecimales como números representados en notación complemento a 2 de 16 bits, la siguiente secuencia de operaciones produce overflow intermedio. ¿Cómo reordenaría los términos para que en ningún momento se produzca overflow? Justifique.

`0x7744 + 0x5499 + 0x88BD + 0x9879`

Solución: capítulo 6, Examen diciembre 2017, Pregunta 4.

### Examen febrero 2017, Pregunta 2 ★★

> **Origen:** Examen febrero 2017 (16/02/2017), Pregunta 2 · EX `2017/solExAC201702.pdf`, pág. 1

Dada la instrucción de Intel 8086 `ADD AL, BL`, indique parejas de valores para AL y BL de forma de lograr las cuatro combinaciones de Carry y Overflow posibles, señalando a cuál corresponde cada una.

Solución: capítulo 6, Examen febrero 2017, Pregunta 2.

### Examen julio 2015, Pregunta 2 ★

> **Origen:** Examen julio 2015 (24/07/2015), Pregunta 2 · EX `2015/solExAC201507.pdf`, pág. 1

Clasifique las siguientes representaciones IEEE 754 de media precisión en normalizado, desnormalizado, infinito, cero o NaN: `0xFC00`, `0x4140`, `0x8080` y `0x8480`.

Solución: capítulo 6, Examen julio 2015, Pregunta 2.

[^12]: `T03/Practico02.pdf`, pág. 1, sec. "Guía": operadores `& | ~ ^ >> <<` y "Se puede asumir que los programas ejecutan en un contexto donde: las variables char se compilan a 8 bits… short a 16… int a 32… long a 64".


# Capítulo 5 · Simulacro

Cinco consignas reales de parciales y exámenes anteriores, armadas como un examen: dos ejercicios de desarrollo y tres preguntas. Las instrucciones de esos exámenes dicen "No puede utilizar material ni calculadora"; hacelas sin mirar el módulo. Las fuentes no fijan un tiempo para este conjunto, así que no se inventa uno.[^13]

Ejercicios de desarrollo:

1. Primer parcial 2024, Ejercicio 1 (capítulo 4): suma de punto fijo en C con las banderas Z, V y N.
2. Práctico 1 (2026), Ej. 10 (capítulo 4): 67×2^−7 y 37×2^7 en media precisión, suma y división.

Preguntas:

3. Primer parcial 2026, Pregunta 1 (capítulo 4): 9,75 y 1,375 en media precisión y su suma.
4. Examen diciembre 2023, Pregunta 1 (capítulo 4): suma de dos tiras de 16 bits como natural y como complemento a 2.
5. Examen diciembre 2024, Pregunta 3 (capítulo 4): rangos, cero y extremos en complemento a 1, complemento a 2 y desplazamiento.

Las soluciones están en el capítulo 6. Después de resolverlas, revisá cada respuesta con la comprobación del capítulo 1 (decodificar de nuevo, operación inversa) y repetí las que no salieron.

[^13]: Parcial 2026, `solPrimerParcialAC2026.pdf`, pág. 1; Examen febrero 2026, `solExAC202602.pdf`, pág. 1 (formato: "al menos un ejercicio entero y dos preguntas"); Examen diciembre 2023, `solExAC202312-2.pdf`, pág. 1 ("DEBEN justificarse todas las respuestas").


# Capítulo 6 · Soluciones

Cada solución lleva su tipo:

- **(a) oficial**: del archivo de solución del curso;
- **(b) OpenFING**: del video de la clase, con archivo, bloque y marca de tiempo;
- **(c) propia verificada**: elaborada y verificada acá con `verif_03.py` (los valores salen de `verif_03_salida.txt`).

Cuando una solución oficial tiene un error, se conserva, se señala y se da la corrección. El material de estudiantes no se usó como solución.

## Práctico 1 (2026), pregunta teórica (b)

### Pregunta (b): el exponente en desplazamiento — **(c) propia verificada**

El desplazamiento conserva el orden de los números: "los códigos conservan el orden de los números, con o sin signo", y además tiene una sola representación para el cero.[^14] Eso permite guardar exponentes negativos sin bit de signo propio ("N + d siempre tiene que ser positivo")[^15] y, sobre todo, comparar dos flotantes positivos con un comparador de binario natural sobre la tira `exponente | mantisa`: la solución oficial del Examen diciembre 2022 justifica que "el exponente está representado en desplazamiento (el cual conserva el orden y por tanto es válido compararlos con un comparador binario)".[^16]

Sin solución oficial de esta pregunta en los archivos: la respuesta se arma solo con esas dos fuentes.

## Práctico 1 (2026), pregunta teórica (c)

### Pregunta (c): ventajas y desventajas de los desnormalizados — **(c) propia verificada**

- **Ventaja:** "sirven para operar con números menores que el menor número normalizado representable".[^17] Permiten representar exponentes más chicos que los normalizados al eliminar el 1 implícito.[^18] En simple precisión el menor positivo pasa a ser 2^−149 en lugar de 2^−126.[^19]
- **Desventaja:** los desnormalizados asumen un 0 implícito en vez del 1 (valen `(−1)^s · 2^−126 · 0,F`), así que los primeros bits de la mantisa son ceros y quedan menos cifras significativas.[^20]

Sin solución oficial en los archivos: lo escrito sale de esas fuentes y las Notas no enumeran desventajas.

## Práctico 1 (2026), pregunta teórica (d)

### Pregunta (d): cotas del error — **(c) propia verificada**

Con la mantisa cortada, el error de representación es menor que el peso del último bit de la mantisa, `2^−23`, multiplicado por `2^e`, siendo `e` el exponente del número: es el mismo razonamiento de la solución oficial del Parcial 2020, Pregunta 1.[^21]

| Rango | Exponente `e` | Cota superior del error |
|---|---|---|
| [0, 1] | el mayor `e` es −1 (números en [1/2, 1)) | menor que 2^−24; para el resto del rango la cota es menor |
| [2, 4] | 1 | menor que 2^−22 |
| [128, 256] | 7 | menor que 2^−16 |
| [2^20, 2^21] | 20 | menor que 2^−3 |

Control: `verif_03.py` comprueba el peso del último bit por rango, `2^(e−23)`: −24, −22, −16 y −3.[^22]

> **Ojo:** la cota crece con la magnitud del número: cuanto más grande es el número, mayor es el error absoluto.

## Práctico 1 (2026), Ej. 3

### Ej. 3 — **(c) propia verificada**

No hay solución oficial de este ejercicio en los archivos. Se usan los 16 bits del binario natural (rango `0 ≤ N ≤ 2^n − 1`).[^23]

| Número | Tira de 16 bits |
|---|---|
| 1023 | `0000 0011 1111 1111` |
| 45216 | `1011 0000 1010 0000` |
| 71822 | no entra: es mayor que 65535 |

Control: 1023 coincide con el ejemplo de la presentación del práctico.[^24]

## Práctico 1 (2026), Ej. 4

### Valor y signo — **(b) OpenFING**

El video resuelve valor y signo con 16 bits: un bit para el signo (0 positivo, 1 negativo) y 15 para el valor absoluto en binario. Descompone 3264 en potencias de 2 (2^11, 2^10, 2^7 y 2^6).[^25]

### Desplazamiento con d = 4096 — **(b) OpenFING**

La letra no da `d`; el docente lo elige como "la primera potencia de 2 que sea superior a 3264", es decir 4096. El rango representable queda de −4096 a 2^16 − 1 − 4096 = 61439. Entonces: 524 + 4096 = 4620 y −3264 + 4096 = 832, y esos enteros se pasan a binario de 16 bits.[^26]

### Complemento a 1 — **(b) OpenFING**

El positivo se representa en binario y el negativo como el complemento bit a bit del valor absoluto. El docente toma el binario de 3264 de la parte de valor y signo y lo complementa.[^27]

### Complemento a 2 — **(c) propia verificada**

El video no resuelve el complemento a 2: el docente cierra diciendo que se hicieron valor y signo, complemento a 1 y desplazamiento. Se resuelve con la regla de las Notas: el positivo va en binario y el negativo es el complemento del valor absoluto más uno.[^28] Para −3264: el complemento a 1 es `1111 0011 0011 1111` y sumándole 1 queda `1111 0011 0100 0000`.

### Desplazamiento con d = 2^15 — **(c) propia verificada**

El `d` habitual es `2^(n−1)`, acá 2^15 = 32768.[^29] Con ese `d` el rango va de −32768 a 32767.

> **Figura:** resultados finales del Ej. 4, en 16 bits (agrupados de a 4).

| Formato | 524 | −3264 |
|---|---|---|
| Valor y signo | `0000 0010 0000 1100` | `1000 1100 1100 0000` |
| Desplazamiento, d = 4096 | `0001 0010 0000 1100` | `0000 0011 0100 0000` |
| Desplazamiento, d = 2^15 | `1000 0010 0000 1100` | `0111 0011 0100 0000` |
| Complemento a 1 | `0000 0010 0000 1100` | `1111 0011 0011 1111` |
| Complemento a 2 | `0000 0010 0000 1100` | `1111 0011 0100 0000` |

Control: `verif_03.py` comprueba los cinco formatos, incluidos los dos desplazamientos.[^30]

## Práctico 1 (2026), Ej. 5

### Ej. 5 — **(c) propia verificada**

No hay solución oficial de este ejercicio. La idea es la de la solución oficial del Examen diciembre 2017, Pregunta 4: sumar siempre un positivo con un negativo acerca el resultado al centro del rango y evita el overflow, pero hay que mirar también el signo del resultado intermedio.[^31] Los seis valores son 7744, 5499 y 6788 (positivos) y AB68, 88BD y 9879 (negativos).

Un orden sin overflow: **0x7744, 0x88BD, 0x5499, 0xAB68, 0x6788, 0x9879**. Sumas parciales en decimal: 30532, 1, 21658, 2, 26506 y 3; todas caben en el rango −32768 a 32767 y el total es 3, igual que el de la letra (`= 0003`).[^32]

> **Ojo:** no alcanza con intercalar positivos y negativos; hay que controlar que cada suma parcial quede dentro del rango.

## Práctico 1 (2026), Ej. 6

### Ej. 6 — **(c) propia verificada**

No hay solución oficial de este ejercicio. Los resultados son de 16 bits y las banderas siguen la convención de este módulo: en la resta `A − B`, `C` es el acarreo de `A + not B + 1`.[^33]

> **Figura:** resultados y banderas del Ej. 6.

| Operación | Resultado | Z | N | C | V |
|---|---|---|---|---|---|
| a) `0x2977 + 0x5689` | `0x8000` | 0 | 1 | 0 | 1 |
| b) `0xCAFE + 0xB007` | `0x7B05` | 0 | 0 | 1 | 1 |
| c) `0xF21C + 0x0DE4` | `0x0000` | 1 | 0 | 1 | 0 |
| d) `0x5789 − 0x021F` | `0x556A` | 0 | 0 | 1 | 0 |

Lectura de la tabla: en a) dos positivos dan un negativo, hay overflow (`V = 1`) pero no acarreo; en b) dos negativos dan un positivo, hay overflow y también acarreo; en c) el resultado es cero y sale acarreo sin overflow; en d) se hace `0x5789 + not(0x021F) + 1` y el acarreo final es 1.

> **Ojo:** en d), con la convención "C es el acarreo de A + not B + 1", la resta sin préstamo da `C = 1`. En este módulo se usa siempre la convención de arriba.

Control: la suma `0x2977 + 0x5689` coincide con la que prueba el programa en C del Práctico 2, Ej. 6 (`soluciones_c_03.c`).

## Práctico 1 (2026), Ej. 7

### Ej. 7 — **(c) propia verificada**

No hay solución oficial de este ejercicio. Se usa la regla de las Notas: se multiplica N por `2^f` y se representa el resultado en complemento a 2.[^34]

- **a)** El mayor número representable es **32767/64**, o sea `(2^15 − 1)/2^6`: la tira `0111 1111 1111 1111` con la coma 6 lugares desde la derecha.
- **b)** 5,125 es `0000 0001 0100 1000` y −8,75 es `1111 1101 1101 0000`.
- **c)** La tira `1100100011000000` con 8 bits fraccionarios vale **−221/4**, es decir −55,25.

Control: el ítem c) es la misma tira del Parcial 2016, Pregunta 1 B), cuya solución oficial da −55,25.[^35]

## Práctico 1 (2026), Ej. 8

### Ej. 8 — **(c) propia verificada**

No hay solución oficial de este ejercicio. `3EE00000h` vale 7/16 y `3D800000h` vale 1/16, y la suma es **`3F000000`**.[^36] El procedimiento es el de las Notas: alinear el exponente menor al mayor, sumar las mantisas y normalizar.[^37]

> **Figura:** pasos de la suma `3EE00000h + 3D800000h`.

```text
3EE00000h = 0 01111101 11000000000000000000000      →  7/16 = 1,11 × 2^-2
3D800000h = 0 01111011 00000000000000000000000      →  1/16 = 1,0  × 2^-4

Alinear (llevar el exponente menor al mayor):   1,0 × 2^-4 = 0,01 × 2^-2
Sumar mantisas:                                  1,11 + 0,01 = 10,00
Normalizar:                                      10,00 × 2^-2 = 1,0 × 2^-1
Resultado:   0 01111110 00000000000000000000000   =   3F000000h
```

## Práctico 1 (2026), Ej. 9

### Ej. 9 — **(c) propia verificada**

No hay solución oficial de este ejercicio. Se usa `d = 2^(k−1) − 1` para `k` bits de exponente (7 con 4 bits y 127 con 8 bits) y la mantisa se corta.[^38]

> **Figura:** los cuatro números en los dos formatos (signo | exponente | mantisa).

| Número | a) 4 bits de exponente, 20 de mantisa | b) 8 bits de exponente, 10 de mantisa |
|---|---|---|
| 23×2^24 | no entra: overflow | `0 10011011 0111000000` (exacto, vale 385875968) |
| 23×2^−24 | `0 0000 00000000000001011100` (desnormalizado, exacto) | `0 01101011 0111000000` (exacto) |
| 1049318 | no entra: overflow | `0 10010011 0000000000` (inexacto: queda 1048576) |
| 104891 | no entra: overflow | `0 10001111 1001100110` (inexacto: queda 104832) |

Lectura: con 4 bits de exponente el mayor exponente real es 7, y 23×2^24, 1049318 y 104891 piden un exponente mayor. 23×2^−24 cae por debajo del menor exponente normalizado de ese formato y entra como desnormalizado. Con 10 bits de mantisa, 1049318 y 104891 tienen más bits significativos de los que caben y la mantisa cortada los aproxima.

## Práctico 1 (2026), Ej. 10

### Representación de los dos números — **(b) OpenFING**

El docente pasa 67 a binario con el polinomio característico (64 + 2 + 1 = `1000011`), normaliza moviendo la coma 6 lugares y obtiene `67×2^−7 = 1,000011 × 2^−1`. El exponente se guarda en desplazamiento con `d = 2^(5−1) − 1 = 15`: `E = −1 + 15 = 14 = 01110`. El resultado es `0 01110 0000110000`. Con el mismo procedimiento, `37×2^7` queda con exponente real 12, `E = 27 = 11011`, y es `0 11011 0010100000`.[^39]

### Suma — **(b) OpenFING**

Hay que llevar ambos números a un exponente común, el mayor. La diferencia entre los exponentes es 13 y la mantisa tiene solo 10 bits, así que al correr 13 lugares el primer número se vuelve cero: la suma da exactamente la representación del segundo número. El docente lo llama *shift out* y lo relaciona con el épsilon de la máquina.[^40] Esto es lo mismo que dice la pérdida de precisión de las Notas: el resultado coincide con el mayor de los operandos.[^41]

### División — **(b) OpenFING**

Signo `0` (ambos positivos). Exponente: se restan los exponentes reales, −1 − 12 = −13, y en desplazamiento `E = −13 + 15 = 2`. Mantisas: se divide `1,000011` por `1,00101` en binario con la división larga, hasta tener los 10 dígitos que entran en la mantisa; el cociente queda sin normalizar, se corre la coma una posición, el exponente baja a `E = 2 − 1 = 1` y el resultado es **`0 00001 1100111110`**.[^42]

> **Ojo:** el criterio de parada de la división es la cantidad de dígitos de la mantisa, no que el cociente termine. Hay que calcular un dígito más porque el resultado hay que normalizarlo.

## Práctico 1 (2026), Ej. 11

### Ej. 11 — **(c) propia verificada**

No hay solución oficial de este ejercicio.[^43]

1. **IEEE simple.** El mayor es `(2 − 2^−23) · 2^127`, la tira `7F7FFFFF`. El menor número mayor que cero es el menor desnormalizado, `2^−149`.
2. **Dos formas de usar el bit del signo (sin signo):**

| Opción | Formato | Mayor número | Menor número mayor que cero |
|---|---|---|---|
| Un bit más para el exponente | 9 bits de exponente (d = 255), 23 de fracción | `(2 − 2^−23) · 2^255` | `2^−277` (desnormalizado) |
| Un bit más para la fracción | 8 bits de exponente, 24 de fracción | `(2 − 2^−24) · 2^127` | `2^−150` (desnormalizado) |

> **Ojo:** el mayor de la primera opción sale de la regla: el mayor `E` normalizado es 2^9 − 2 = 510 y el exponente real es 510 − 255 = 255, no 256.

## Taller 1 (2026), Ej. 1

### Ej. 1 (a) — **(c) propia verificada**

No hay solución oficial del Taller en los archivos. Se resuelve con las definiciones de las Notas (págs. 10–12) y los valores de `verif_03_salida.txt`.[^44]

> **Figura:** enteros de 4 bits en las cuatro representaciones (desplazamiento con d = 8).

| | Valor abs. y signo | Complemento a 1 | Complemento a 2 | Desplazamiento (8) |
|---|---|---|---|---|
| Menor número representable | −7 (`1111`) | −7 (`1000`) | −8 (`1000`) | −8 (`0000`) |
| Representación de −3 | `1011` | `1100` | `1101` | `0101` |
| Representación de 0 | `0000` y también `1000` | `0000` y también `1111` | `0000` | `1000` |
| Representación de +2 | `0010` | `0010` | `0010` | `1010` |
| Mayor número representable | +7 (`0111`) | +7 (`0111`) | +7 (`0111`) | +7 (`1111`) |

### Ej. 1 (b) — **(c) propia verificada**

> **Figura:** propiedades de cada representación según las Notas.

| | Preserva el orden relativo | Única representación para el 0 | Preserva la suma | Preserva la multiplicación |
|---|---|---|---|---|
| Valor absoluto y signo | No | No (`0000` y `1000`) | No: las operaciones "deben interpretarse en base a los signos relativos" | Las Notas no lo tratan |
| Complemento a 1 | No | No (`0000` y `1111`) | Las Notas no lo afirman | Las Notas no lo tratan |
| Complemento a 2 | No | Sí | Sí | No con el producto de 2n bits; sí al quedarse con los n bits menos significativos (aritmética módulo 2^n) |
| Desplazamiento (2^(n−1)) | Sí | Sí | No: "los algoritmos de las operaciones usuales son más complejos" | Las Notas no lo tratan |

Las celdas salen de lo que dicen las Notas.[^45] El orden de valor y signo se ve con un contraejemplo de las tiras de (a): −3 es `1011` y +2 es `0010`, y `1011` es mayor que `0010` como binario aunque −3 < +2.

### Ej. 1 (c) — **(c) propia verificada**

> **Figura:** sumas de 4 bits en complemento a 2, con los dos acarreos más significativos.

| Operación | Resultado | Valor leído | `c4 c3` | Overflow |
|---|---|---|---|---|
| 0 + 5 | `0101` | 5 | `00` | 0 |
| 5 + 3 | `1000` | −8 | `01` | 1 |
| −1 − 3 | `1100` | −4 | `11` | 0 |
| −5 − 4 | `0111` | 7 | `10` | 1 |

Las restas se hacen sumando el negativo, como dicen las Notas.[^46]

### Ej. 1 (d) — **(c) propia verificada**

Hay overflow cuando los dos acarreos más significativos son distintos: **`V = c4 xor c3`** (en general `c_n xor c_(n−1)`). Con los signos: hay overflow cuando se suman dos números del mismo signo y el resultado tiene el signo contrario; sumar un positivo y un negativo nunca da overflow.[^47] En la tabla del ítem (c), `V = 1` es justo cuando `c4 c3` es `01` o `10`.

### Ej. 1 (e) — **(c) propia verificada**

- **Valor absoluto y signo:** el bit de signo pasa al bit 15 y la magnitud queda igual, con ceros en el medio. Ejemplo: −3 es `10000011` y pasa a `1000000000000011`.
- **Complemento a 2:** se hace extensión de signo, es decir, se copia el bit de signo en todos los bits nuevos. Ejemplo: −3 es `11111101` y pasa a `FFFD`.

Es lo que implementan las funciones en C del Taller 2, Ej. 2 a).[^48]

## Taller 2 (2026), Ej. 1

### Ej. 1 (a) y (b) — **(c) propia verificada**

No hay solución oficial del Taller en los archivos.[^49]

| Número | IEEE 754 simple (hex) |
|---|---|
| i. 8 | `41000000` |
| ii. 10,5625 | `41290000` |
| iii. −17,125 | `C1890000` |
| iv. 0,03125 × 2^−121 | `00800000` (es 2^−126, el menor normalizado) |

- **Suma:** 10,5625 + (−17,125) = −105/16 (−6,5625), en hexadecimal **`C0D20000`**. Los signos son distintos: se restan los módulos, el resultado toma el signo del mayor y se normaliza.
- **Producto:** 10,5625 × (−17,125) = −23153/128, en hexadecimal **`C334E200`**, normalizado. Se determina el signo por los signos de los operandos, se suman los exponentes, se multiplican las mantisas y se normaliza.[^50] El producto de las mantisas es exacto, así que cortar no cambia nada (el programa de `soluciones_c_03.c` da el mismo `C334E200`).

### Ej. 1 (c) — **(c) propia verificada**

> **Figura:** extremos de IEEE 754 simple precisión.

| Número pedido | Patrón (S, E, F) | Valor |
|---|---|---|
| i. Normalizado más grande | `0 11111110 1111…1` = `7F7FFFFF` | `(2 − 2^−23) · 2^127` |
| ii. Desnormalizado más grande | `0 00000000 1111…1` = `007FFFFF` | el mayor `0,F · 2^−126`, con F todo unos |
| iii. Normalizado más chico | `0 00000001 0…0` = `00800000` | `2^−126` |
| iv. Desnormalizado más chico | `0 00000000 0…01` = `00000001` | `2^−149` |

Los extremos están comprobados: `7F7FFFFF`, `00800000`, `007FFFFF` y `2^−149`.[^51]

### Ej. 1 (d) — **(c) propia verificada**

No hay solución oficial en los archivos. Se contesta con lo que dicen las Notas y los ejercicios resueltos del módulo.

- **(i) Más bits de exponente:** se amplía el **rango**: se pueden representar números más grandes y más chicos. Ejemplo del Práctico 1, Ej. 11, con 9 bits de exponente: el menor desnormalizado pasa de 2^−149 a 2^−277.[^52]
- **(ii) Más bits de mantisa:** se gana **precisión**: el peso del último bit de la fracción es menor y el error de representación baja. Ejemplo del Práctico 1, Ej. 11, con 24 bits de fracción: el menor desnormalizado pasa a 2^−150.[^53]
- **(iii) 15 bits de exponente y 16 de mantisa:** se gana rango (más exponentes) y se pierde precisión (menos bits de mantisa, con el error relativo mayor). El formato de precisión extendida de las Notas (1/15/64) muestra el mismo criterio de repartir bits entre exponente y mantisa.[^54]

## Taller 2 (2026), Ej. 2

### Ej. 2 a) — **(c) propia verificada**

No hay solución oficial del Taller en los archivos. Se asume `char` con signo de 8 bits y `short` de 16 (compilado con `gcc -fsigned-char`).

```c
/* ---------- Taller 2, Ej. 2 a: de 8 a 16 bits ---------- */
/* extensión de signo (char con signo) */
short ca2_8a16(char x) { return (short)x; }
short vas_8a16(char x) {
    unsigned char u = (unsigned char)x;
    /* signo al bit 15, magnitud igual */
    return (short)(((u & 0x80) << 8) | (u & 0x7F));
}
```

Qué se probó: ambas funciones contra la definición en las 256 tiras posibles de 8 bits, y los casos −3 en valor y signo (`10000011` → `1000000000000011`) y −3 en complemento a 2 (`11111101` → `FFFD`).[^55]

### Ej. 2 b) — **(c) propia verificada**

```c
/* ---------- Taller 2, Ej. 2 b: checksum con n = 8 y n = 4 ---------- */
/* n = 8: cada char es una tira; el checksum es el complemento a 2 (mod
 * 256) de la suma. */
void codificar8(char *mensaje, int largo) {
    unsigned int suma = 0;
    for (int i = 0; i < largo - 1; i++) suma += (unsigned char)mensaje[i];
    mensaje[largo - 1] = (char)((256 - (suma % 256)) % 256);
}
char decodificar8(char *mensaje, int largo) {
    unsigned int suma = 0;
    for (int i = 0; i < largo; i++) suma += (unsigned char)mensaje[i];
    return (suma % 256) != 0;
}
/* n = 4: cada char aporta dos tiras de 4 bits; el checksum (4 bits) va en
 * el nibble bajo de la última posición. */
void codificar4(char *mensaje, int largo) {
    unsigned int suma = 0;
    for (int i = 0; i < largo - 1; i++) {
        unsigned char c = (unsigned char)mensaje[i];
        suma += (c >> 4) + (c & 0x0F);
    }
    mensaje[largo - 1] = (char)((16 - (suma % 16)) % 16);
}
char decodificar4(char *mensaje, int largo) {
    unsigned int suma = 0;
    for (int i = 0; i < largo; i++) {
        unsigned char c = (unsigned char)mensaje[i];
        suma += (c >> 4) + (c & 0x0F);
    }
    return (suma % 16) != 0;
}
```

Qué se probó: el mensaje `"Hola!"` codificado se decodifica sin error (devuelve 0) y con un bit cambiado se detecta (devuelve 1), para n = 8 y n = 4, y además 2000 mensajes al azar de 8 caracteres sin error y con un bit cambiado.[^56] La decodificación no modifica el mensaje, como pide la letra.

> **Ojo:** un checksum de n bits no detecta todos los errores (por ejemplo, dos errores que se compensan en la suma); la letra pide el método tal cual, y solo se probó que detecta un bit cambiado.

## Práctico 2, preguntas teóricas (a) y (b)

### Pregunta (a): extraer bits con `&` y `>>` — **(c) propia verificada**

Se corre la tira a la derecha con `>>` hasta que el campo quede en los bits menos significativos y se anula el resto con un `&` contra una máscara de unos del ancho del campo. Es la técnica que describen las Notas para el BCD: "AND con 0x0F" para el nibble inferior y "SHIFT a la derecha (4 bits)" para el superior.[^57]

### Pregunta (b): extraer bits con `/` y `%` — **sin solución en los archivos**

Ni las Notas ni las Presentaciones tratan este caso. Lo único que dicen es que la división entre enteros es entera.[^58]

## Práctico 2, pregunta teórica (c)

### Pregunta (c): `unsigned char` en lugar de `char` — **(c) propia verificada**

Al declarar la variable sin signo cambian las operaciones y los operadores que exigen interpretación de los datos: las comparaciones, el desplazamiento a la derecha y la extensión al promover a un tipo mayor (con signo se copia el bit de signo; sin signo se agregan ceros).[^59] Ejemplo de la presentación: con `char num1 = 128; char num2 = 120;`, la tira de `num1` es `1000 0000`, que con signo es −128 y por lo tanto menor que 120, así que `val` vale 120; con `unsigned`, `num1` vale 128, mayor que 120, y `val` vale 100.[^60]

## Práctico 2, Ej. 1

### Ej. 1 — **(c) propia verificada**

No hay solución oficial de este ejercicio. Los valores se muestran en hexadecimal (cada dígito son 4 bits).[^61]

| Ítem | Variable | Valor guardado |
|---|---|---|
| a) | `a` | `A87B` |
| | `b` | `771C` |
| | `c = a \| b` | `FF7F` |
| | `d = c >> 4` | `F7` (`char`: se guardan los 8 bits menos significativos de `FFF7`) |
| b) | `a` | `07` |
| | `b` | `F3` (es negativo como `char`) |
| | `c` | `05` |
| | `d = a << 12 \| b << 4 \| c` | `FF35` |
| c) | `a` | `FD` (−3) |
| | `b` | `80` (−128) |
| | `res = a + b` | `FF7D` (−131) |

> **Ojo:** en b) `b` se promueve a `int` con extensión de signo antes de desplazar y por eso el resultado empieza con `FF`; en c) los dos `char` se extienden con signo y la suma es −3 − 128 = −131.

## Práctico 2, Ej. 2

### Ej. 2 — **(c) propia verificada**

No hay solución oficial de este ejercicio. Se trabaja sin signo (son tiras de bits) y se suma dígito a dígito con acarreo decimal, como dicen las Notas para el decimal empaquetado: se obtiene cada dígito con máscara y desplazamiento, y se vuelve a armar el byte.[^62]

```c
/* Práctico 2, Ej. 2: suma de dos BCD empaquetados de 2 dígitos */
short sumaBCD(char num1, char num2) {
    /* se trabaja sin signo: son tiras de bits */
    unsigned char a = (unsigned char)num1, b = (unsigned char)num2;
    /* suma de las unidades (0..18) */
    int u = (a & 0x0F) + (b & 0x0F);
    int acarreo = 0;
    /* acarreo decimal hacia las decenas */
    if (u > 9) { u -= 10; acarreo = 1; }
    /* suma de las decenas (0..19) */
    int d = (a >> 4) + (b >> 4) + acarreo;
    int c = 0;
    /* acarreo decimal hacia las centenas */
    if (d > 9) { d -= 10; c = 1; }
    /* resultado: 3 dígitos BCD */
    return (short)((c << 8) | (d << 4) | u);
}
```

Qué se probó: los 10 000 pares de 0 a 99, contra el BCD del resultado calculado con enteros, y el caso 99 + 99 = `0x198`.[^63]

## Práctico 2, Ej. 3

### Ej. 3 — **(c) propia verificada**

No hay solución oficial de este ejercicio.

```c
/* Práctico 2, Ej. 3 a: complemento a 1 a magnitud (valor absoluto) y
 * signo, 16 bits
 */
short ca1AVas(short x) {
    unsigned short u = (unsigned short)x;
    /* positivo: la tira es la misma */
    if ((u & 0x8000) == 0) return x;
    /* negativo: signo 1 y magnitud = tira invertida */
    return (short)(0x8000 | (~u & 0x7FFF));
}

/* Práctico 2, Ej. 3 b: complemento a 2 a desplazamiento con D = 128,
 * 16 bits.
 * El desplazamiento con D = 128 en 16 bits representa de -128 a
 * 65535 - 128 = 65407.
 * Los valores de complemento a 2 menores que -128 no son representables:
 * la letra no dice qué devolver, así que la función devuelve -1 (0xFFFF
 * no es la codificación de ningún valor alcanzable desde Ca2, porque el
 * máximo de Ca2, 32767, se codifica 32767 + 128 = 0x807F). */
int ca2ADesp128(short x) {
    /* no representable */
    if (x < -128) return -1;
    /* N + D */
    return (x + 128) & 0xFFFF;
}
```

Qué se probó: (a) las 65 536 tiras de 16 bits contra la definición de complemento a 1 y de valor y signo; (b) los 65 536 valores contra `N + 128`.[^64]

> **Ojo:** la letra no dice qué hacer con los valores menores que −128, que no se pueden representar con D = 128. La función devuelve −1 por convención propia.

## Práctico 2, Ej. 4

### Ej. 4 — **(c) propia verificada**

No hay solución oficial de este ejercicio. Se pasa la palabra a sin signo para que `>>` meta ceros, se corre hasta `bitBajo` y se enmascara el ancho del campo.

```c
/* ---------- Práctico 2, Ej. 4: extraer los bits bitAlto..bitBajo ---------- */
int extraerBits(int palabra, int bitAlto, int bitBajo) {
    /* sin signo: >> mete ceros */
    unsigned int p = (unsigned int)palabra;
    int ancho = bitAlto - bitBajo + 1;
    unsigned int mascara = (ancho >= 32) ? 0xFFFFFFFFu : ((1u << ancho) - 1);
    return (int)((p >> bitBajo) & mascara);
}
```

Qué se probó: el ejemplo de la letra (bits 6..2 de `000111001101` dan `10011`), los bits 31..28 de `0xF0000000`, los bits 31..0, y 2000 casos al azar contra una extracción bit a bit.[^65]

## Práctico 2, Ej. 5

### Ej. 5 — **(c) propia verificada**

No hay solución oficial de este ejercicio. La paridad es el xor de todos los bits: vale 1 si hay una cantidad impar de unos.

```c
/* Práctico 2, Ej. 5: paridad de una palabra de 32 bits (1 si hay un
 * número impar de unos)
 */
int paridad(int palabra) {
    unsigned int p = (unsigned int)palabra;
    int par = 0;
    /* xor de todos los bits */
    for (int i = 0; i < 32; i++) par ^= (p >> i) & 1;
    return par;
}
```

Qué se probó: 2000 palabras al azar contra el conteo de unos módulo 2.[^66]

## Práctico 2, Ej. 6

### Ej. 6 — **(c) propia verificada**

No hay solución oficial de este ejercicio. La función suma las dos tiras sin signo en 17 bits: el bit 16 es el acarreo `C`; `V` es 1 si los sumandos tienen el mismo signo y el resultado otro; `Z` es 1 si el resultado es cero. Devuelve `resultado << 3 | C << 2 | V << 1 | Z`, como pide la letra.

```c
/* Práctico 2, Ej. 6: suma Ca2 de 16 bits con banderas Z, V, C en 19 bits */
int sumaFlags(short a, short b) {
    unsigned int ua = (unsigned short)a, ub = (unsigned short)b;
    /* hasta 17 bits */
    unsigned int s = ua + ub;
    /* resultado de 16 bits */
    unsigned int r = s & 0xFFFF;
    /* acarreo saliente del bit 15 */
    int C = (s >> 16) & 1;
    int sa = ua >> 15, sb = ub >> 15, sr = r >> 15;
    /* mismos signos y resultado de otro signo */
    int V = (sa == sb) && (sr != sa);
    int Z = (r == 0);
    return (int)((r << 3) | (C << 2) | (V << 1) | Z);
}
```

Qué se probó: 20 000 sumas contra la definición con enteros (incluidas `0 + 0`, `0x7FFF + 1` y `0x8000 + 0xFFFF`) y el caso `0x2977 + 0x5689`, que es el del Práctico 1, Ej. 6 a).[^67]

> **Ojo:** a diferencia del Parcial 2024, Ej. 1, acá la suma se hace con enteros sin signo de 32 bits y por eso `C` y `V` se pueden calcular; hacer `num1 + num2` en un `int` oculta el overflow.

## Práctico 2, Ej. 7

### Ej. 7 — **(c) propia verificada**

No hay solución oficial de este ejercicio. Se rota combinando un corrimiento y el corrimiento opuesto del complemento a 16, y la cantidad se reduce módulo 16.

```c
/* ---------- Práctico 2, Ej. 7: rotar un short ---------- */
short rotar(short numero, int cantidad, char sentido) {
    unsigned short u = (unsigned short)numero;
    /* 16 rotaciones dejan la tira igual */
    int k = cantidad % 16;
    if (k < 0) k += 16;
    if (k == 0) return numero;
    /* derecha */
    if (sentido == 0) u = (unsigned short)((u >> k) | (u << (16 - k)));
    /* izquierda */
    else              u = (unsigned short)((u << k) | (u >> (16 - k)));
    return (short)u;
}
```

Qué se probó: `0x8001` rotado un lugar a la izquierda (`0x0003`) y a la derecha (`0xC000`), y 2000 casos al azar contra la rotación repetida de a un bit.[^68]

## Práctico 2, Ej. 8

### Ej. 8 — **(c) propia verificada**

No hay solución oficial de este ejercicio. Los casos: infinito o NaN (exponente todo unos), cero, desnormalizado de media (que en simple es normalizado y hay que normalizar a mano) y normalizado (se cambia el desplazamiento de 15 a 127 y la fracción se alarga con ceros).

```c
/* Práctico 2, Ej. 8: media precisión (1/5/10) a simple (1/8/23) */
int mediaASimple(short num) {
    unsigned int u = (unsigned short)num;
    unsigned int s = u >> 15, E = (u >> 10) & 0x1F, F = u & 0x3FF;
    /* infinito o NaN */
    if (E == 0x1F) return (int)((s << 31) | (0xFFu << 23) | (F << 13));
    if (E == 0) {
        /* cero con su signo */
        if (F == 0) return (int)(s << 31);
        /* desnormalizado: 0,F × 2^-14 */
        int e = -14;
        /* normalizar: buscar el primer 1 */
        while ((F & 0x400) == 0) { F <<= 1; e--; }
        /* sacar el 1 que queda implícito */
        F &= 0x3FF;
        return (int)((s << 31) | ((unsigned)(e + 127) << 23) | (F << 13));
    }
    /* normalizado: cambiar el desplazamiento */
    return (int)((s << 31) | ((E - 15 + 127) << 23) | (F << 13));
}
```

Qué se probó: las 65 536 tiras de media precisión contra la conversión exacta del compilador (de `_Float16` a `float`); para los NaN se comprueba que el resultado sea NaN del mismo signo.[^69]

## Práctico 2, Ej. 9

### Ej. 9 — **(c) propia verificada**

No hay solución oficial de este ejercicio. Sigue los pasos de las Notas para la multiplicación: signo por xor, suma de los exponentes reales, producto de las mantisas y normalización.[^70]

```c
/* Práctico 2, Ej. 9: producto de dos simples normalizados sin float
 * (mantisa cortada)
 */
int multiplicarPuntoFlotante(int num1, int num2) {
    unsigned int a = (unsigned int)num1, b = (unsigned int)num2;
    /* signo: xor */
    unsigned int s = (a >> 31) ^ (b >> 31);
    /* exponentes reales sumados */
    int e = (int)((a >> 23) & 0xFF) - 127 + (int)((b >> 23) & 0xFF) - 127;
    /* 1,F de 24 bits */
    unsigned long ma = (a & 0x7FFFFF) | 0x800000;
    unsigned long mb = (b & 0x7FFFFF) | 0x800000;
    /* producto de 48 bits: 1,x o 1x,x con 46 decimales */
    unsigned long p = ma * mb;
    /* si quedó 1x,xxx se corre una posición */
    if (p & (1ul << 47)) { p >>= 1; e++; }
    /* 23 bits de fracción, se cortan los demás */
    unsigned int F = (unsigned int)((p >> 23) & 0x7FFFFF);
    /* overflow: infinito */
    if (e > 127) return (int)((s << 31) | (0xFFu << 23));
    /* underflow: se da cero (simplificación) */
    if (e < -126) return (int)(s << 31);
    return (int)((s << 31) | ((unsigned)(e + 127) << 23) | F);
}
```

Qué se probó: 20 000 productos al azar de normalizados contra el producto exacto en `double` cortado a 23 bits, el producto `41290000 × C1890000 = C334E200` (el del Taller 2, Ej. 1 b) y `1,5 × −2,75` contra la multiplicación en `float`.[^71]

> **Ojo:** la función corta la mantisa (no redondea) y simplifica el underflow devolviendo cero; la letra pide números normalizados y no dice qué hacer en esos casos.

## Parcial 2026, Pregunta 1

### Pregunta 1 — **(a) oficial**

Solución oficial:[^72]

**a)** `9,75 = 1001,11b = 1,00111 × 2^3` y `1,375 = 1,011b = 1,011 × 2^0`. En media precisión `d = 2^4 − 1 = 15`.

```text
A:  signo 0, exponente 3 + 15 = 18 = 10010b, mantisa 0011100000     A = 0 10010 0011100000
B:  signo 0, exponente 0 + 15 = 15 = 01111b, mantisa 0110000000     B = 0 01111 0110000000
```

**b)** Los dos números son positivos, así que el resultado es positivo. Se alinean los exponentes llevando el menor al mayor:

```text
A = 1,00111  × 2^3
B = 1,011    × 2^0 = 0,001011 × 2^3

  1,001110
+ 0,001011
-----------
  1,011001        ya está normalizado

A + B = 1,011001 × 2^3  →  exponente 15 + 3 = 18 = 10010b, mantisa 0110010000
A + B = 0 10010 0110010000
```

> **Ojo:** la solución oficial escribe "Exponente: 15 = 1111b", que son 4 bits; en el campo de 5 bits va `01111`. La codificación final `0 01111 0110000000` es la correcta.

## Parcial 2026, Pregunta 2

### Pregunta 2 a) — **(a) oficial**

Solución oficial de la tabla de verdad (el ítem b), con decodificadores, es de otro módulo):[^73]

| `x` (Ca2, 3 bits) | `f(x) = \|x\|` |
|---|---|
| `000` | `000` |
| `001` | `001` |
| `010` | `010` |
| `011` | `011` |
| `100` | `100` |
| `101` | `011` |
| `110` | `010` |
| `111` | `001` |

> **Ojo:** `100` es −4 en complemento a 2 y su valor absoluto, 4, es `100` en binario natural de 3 bits; no se puede representar como un número positivo en Ca2 de 3 bits, pero la salida está en binario natural y sí entra.

## Parcial 2026, Pregunta 3

### Pregunta 3 — **(a) oficial**

Solución oficial (el programa se probó):[^74]

```c
char calcular_banderas(short num) {
       char res = 0;
       unsigned char signo = (num >> 15) & 1;
       char exp = (num & 0x7C00) >> 10; // 0x7C00 = 0111 1100 0000 0000b
       short mant = num & 0x03FF; // 0x03FF = 0000 0011 1111 1111b

      if (exp == 0 && mant == 0)
              res = res | 0x1; // cero
      if (signo == 1)
              res = res | 0x2; // negativo
      if (exp == 0x1F && mant == 0)
              res = res | 0x4; // infinito
      if (exp == 0x1F && mant != 0)
              res = res | 0x8; // NaN
      if (exp > 0 && exp < 0x1F)
              res = res | 0x10; // normalizado

      return res;
}
```

Qué se probó: el programa se compiló y se ejecutó con ocho tiras de media precisión; las banderas dieron:

| Tira | Banderas | Qué es |
|---|---|---|
| `0000` | `01` | cero |
| `8000` | `03` | cero negativo |
| `7C00` | `04` | infinito |
| `FC00` | `06` | infinito negativo |
| `7C01` | `08` | NaN |
| `3C00` | `10` | normalizado |
| `0001` | `00` | desnormalizado (no tiene bandera propia) |
| `C040` | `12` | normalizado negativo |

## Parcial 2025, Pregunta 1

### Pregunta 1 — **(a) oficial**

Solución oficial:[^75]

```text
Media precisión: 1 bit de signo, 5 de exponente, 10 de fracción. Desplazamiento 15.

A = 1100 0000 0100 0000:  exponente real 16 − 15 = 1,  A = −1,0001b × 2 = −10,001b = −2,125
B = 0011 1111 1000 0000:  exponente real 15 − 15 = 0,  B = 1,111b = 1,875

Signos opuestos: se resta el menor módulo del mayor y el signo es el del mayor módulo (negativo).

 01 1
 10,001
-01,111
=========
 00,010

C = −0,01 = −1,0 × 2^-2 = −0,25
Exponente desplazado E = 15 − 2 = 13   →   C = 1011 0100 0000 0000
```

## Parcial 2024, Pregunta 1

### Pregunta 1 — **(a) oficial**

Solución oficial, para `n` bits:[^76]

| | Valor absoluto y signo | Complemento a 2 | Desplazamiento (d = 2^(n−1)) |
|---|---|---|---|
| a) Rango | −(2^(n−1) − 1) ≤ X ≤ 2^(n−1) − 1 | −2^(n−1) ≤ X ≤ 2^(n−1) − 1 | −2^(n−1) ≤ X ≤ 2^n − 1 − 2^(n−1) |
| b) Cero | dos: `1 0…0` y `0 0…0` | una: `0 0…0` (n ceros) | una: `1 0…0` (un 1 y n−1 ceros) |
| c) Menor | `1 1…1` | `1 0…0` | `0 0…0` |
| c) Mayor | `0 1…1` | `0 1…1` | `1 1…1` |

## Parcial 2024, Ejercicio 1

### Solución oficial — **(a) oficial, con errores**

La solución oficial es la siguiente, copiada tal cual:[^77]

```c
int suma (short num1, short num2) {
        char flag_Z = 0;
        char flag_V = 0;
        char flag_N = 0;
        int resultado = num1 + num2;
        if (num1 * num2 > 0) {          // los números tienen el mismo signo
           if (num1 * resultado < 0) { // y el resultado signo opuesto
              // hay overflow
              flag_V = 1;
           }
        }
        if (resultado & 0xFFFF == 0)
           flag_Z = 1;
        if (resultado & 0x8000 != 0)
           flag_N = 1;
        return (0xFFFF & resultado) << 3 | flag_N << 2 | flag_V << 1 |
               flag_Z);
}
```

Observación de la solución oficial: en la representación de punto fijo se opera directamente con las representaciones y la suma es consistente. Es decir, se suman las tiras como enteros.

> **Ojo:** la solución oficial tiene tres errores. (1) Sobra un `)` al final del `return`, así que no compila. (2) `resultado & 0xFFFF == 0` se evalúa como `resultado & (0xFFFF == 0)` por la precedencia de operadores, de modo que `Z` nunca vale 1; y `resultado & 0x8000 != 0` es `resultado & 1`, o sea que `N` copia el bit 0. (3) Como `resultado` es `int`, `num1 + num2` no desborda y la prueba de `V` mira otra cosa. Se verificó que, quitando el `)`, la versión oficial no marca `Z` en `0 + 0` ni `V` ni `N` en `0x7FFF + 1`.

### Versión corregida — **(c) propia verificada**

```c
int suma_corregida(short num1, short num2) {
 short r = (short)(num1 + num2);
 int V = ((num1 < 0) == (num2 < 0)) && ((r < 0) != (num1 < 0));
 int Z = (r == 0); int N = (r < 0);
 return ((r & 0xFFFF) << 3) | (N << 2) | (V << 1) | Z; }
```

El resultado se trunca a `short` para trabajar con los 16 bits, `V` es "mismos signos y resultado de otro signo", y `Z` y `N` se calculan con comparaciones (sin los problemas de precedencia).[^78] Los seis casos coinciden con la especificación de la letra (por ejemplo, `0 + 0` da `00001` con `Z = 1` y `0x7FFF + 1` da `40006` con `N = 1` y `V = 1`).

## Parcial 2023, Pregunta 4

### Pregunta 4 — **(a) oficial**

Solución oficial:[^79]

- **−128:** signo `1` (negativo). 128 = `1000 0000`₂, por lo que el exponente real es 7 y la mantisa es 0. Exponente en desplazamiento (`d = 2^(5−1) − 1 = 15`): `7 + 15 = 22 = 10110`. Resultado: `1 10110 0000000000`.
- **2^−17:** signo `0`. El exponente −17 no se puede representar como normalizado con `d = 15`, entonces se usa un desnormalizado, que vale `(−1)^s · 2^−14 · 0,f`. `2^−17 = 2^−14 · 0,001`, de donde `f = 00 1000 0000`. Resultado: `0 00000 0010000000`.

## Parcial 2022, Pregunta 4

### Pregunta 4 — **(a) oficial**

Solución oficial:[^80]

**a)** 126 = `1111110`₂.

| Formato de 8 bits | −126 |
|---|---|
| Valor absoluto y signo | `11111110` |
| Complemento a 2 | `10000010` |
| Desplazamiento (d = 127) | `00000001` (−126 + 127) |

**b)** ¿Se puede representar −128?

- **Valor absoluto y signo:** no, el rango es −(2^7 − 1) ≤ N ≤ 2^7 − 1 y −128 es menor que −127.
- **Complemento a 2:** sí, `10000000`.
- **Desplazamiento (d = 127):** no, el rango es −d ≤ N ≤ 2^8 − d − 1 y −128 es menor que −127.

## Parcial 2020, Pregunta 1

### Pregunta 1 — **(a) oficial, con una nota**

Solución oficial:[^81] 1/3 = 0,010101… = 1,010101… × 2^−2. La representación es `S = 0`, `exp = 127 − 2 = 125 = 01111101b` y `m = 01010101…10` (23 dígitos binarios). Como el último bit de la mantisa vale 2^−23 y el exponente vale 2^−2, el error es **menor a 2^−25**. Como la mantisa es periódica, se puede dar el error exacto, que la solución oficial escribe como ⅓ · 2^−25.

> **Ojo:** la solución oficial escribe la mantisa cortada (`…10`) pero da como error exacto ⅓ · 2^−25, que es el error de la mantisa **redondeada** (`…11`). Con la mantisa cortada el error exacto es ⅔ · 2^−25 (1/50331648). La cota "menor a 2^−25" vale en los dos casos.

## Parcial 2016, Pregunta 1

### Pregunta 1 — **(a) oficial**

Solución oficial de la tira `1100100011000000`:[^82]

- **A) Media precisión:** signo 1, exponente `10010` (d = 15) y mantisa `0011000000`. El número es −1,0011 · 2^3 = −1001,1b = **−9,5**.
- **B) Punto fijo (8 bits fraccionarios):** está en complemento a 2. Al descomplementar se obtiene `0011011101000000`, y con los 8 bits menos significativos como parte fraccionaria el resultado es −110111,01b = **−55,25**.
- **C) Desplazamiento d = 2^15:** el código representa un número positivo; se le resta el desplazamiento `1000000000000000` y el resultado es `100100011000000`b = **18624**.

## Examen febrero 2026, Pregunta 2

### Pregunta 2 a) — **(a) oficial, con nota**

Solución oficial:[^83]

```text
1,0000001b · 2^-126:  S = 0,  exp = −126 + 127 = 1 = 00000001b,  mantisa 00000010000000000000000
                      →  0 00000001 00000010000000000000000
−1,1111111b · 2^-1:   S = 1,  exp = −1 + 127 = 126 = 01111110b,  mantisa 11111110000000000000000
                      →  1 01111110 11111110000000000000000

Suma: se iguala al mayor exponente (−1): 1,0000001b · 2^-126 = 0,0000…0001b · 2^-1 (125 desplazamientos a la derecha).
Suma de mantisas:  −1,1111111b + 0,0000…00001b = −1,111111011111111111…1
Redondear y truncar a 23 bits:  −1,1111111000000000000…0
Resultado:  1 01111110 11111110000000000000000
```

Observación oficial: el resultado vuelve a ser uno de los números originales, porque el segundo sumando tiene módulo muy chico y la diferencia no se puede representar con el formato.

> **Ojo:** la solución oficial redondea ("Redondear y truncar"). Con la convención de este módulo, cortando sin redondear, la mantisa queda `11111101111111111111111` y no `11111110000000000000000`. Además, la solución oficial escribe el resultado como "1,1111111 · 2^−1" sin el signo menos, aunque la codificación tiene `S = 1`.

### Pregunta 2 b) — **(a) oficial**

"Los números desnormalizados permiten representar números muy pequeños. Al eliminar el uno implícito, permite representar números de menor exponente que con números normalizados."[^84]

## Examen febrero 2025, Pregunta 1

### Pregunta 1 — **(a) oficial, probada**

Solución oficial:[^85]

```c
int short2BCD(short num){
  // se usa int para no tener problemas de módulo cuando num vale 1000…0000
  int abs = num;
  int bcd = 0xC;
  if(abs < 0){
    abs = -abs; // Convertimos el numero positivo para procesarlo
    bcd++; // fin BCD negativo
  }
  for(short shift = 4; abs > 0; shift += 4){
    // Colocamos el ultimo digito decimal de num en el resultado
    bcd += ((abs % 10)<<shift);
    abs /= 10; // Eliminamos el ultimo digito
  }
  return bcd;
}
```

Qué se probó: la función se compiló y se ejecutó, y dio `0xC` para 0, `0x1234C` para 1234, `0x1234D` para −1234, `0x32767C` para 32767 y `0x32768D` para −32768.

> **Ojo:** para 0 la función devuelve solo `C` (ningún dígito); la letra no dice qué hacer con el 0. El caso −32768 es el motivo de usar `int` para `abs`.

## Examen diciembre 2024, Pregunta 3

### Pregunta 3 — **(a) oficial**

Solución oficial, para `n` bits:[^86]

| | Complemento a 1 | Complemento a 2 | Desplazamiento (d = 2^(n−1)) |
|---|---|---|---|
| a) Rango | −(2^(n−1) − 1) ≤ X ≤ 2^(n−1) − 1 | −2^(n−1) ≤ X ≤ 2^(n−1) − 1 | −2^(n−1) ≤ X ≤ 2^n − 1 − 2^(n−1) |
| b) Cero | dos: `00…0` y `11…1` | una: `00…0` | una: `1 0…0` |
| c) Menor | `1 0…0` | `1 0…0` | `0 0…0` |
| c) Mayor | `0 1…1` | `0 1…1` | `1 1…1` |

## Examen diciembre 2023, Pregunta 1

### Pregunta 1 — **(a) oficial**

Solución oficial:[^87]

```text
a)   1010 1101 0110 1101
   + 0110 1111 0000 1100
   ----------------------
   1 0001 1100 0111 1001
```

El resultado consta de 17 bits (hay carry), por lo cual **no es representable** como entero sin signo de 16 bits.

b) El resultado se mantiene (complemento a 2 preserva la suma). Es **representable**, ya que la suma de un número negativo (`1010 1101 0110 1101`, −21139) con uno positivo (`0110 1111 0000 1100`, 28428) en complemento a 2 siempre es representable; el resultado es 7289.

## Examen febrero 2023, Pregunta 1

### Pregunta 1 — **(a) oficial**

Solución oficial:[^88]

- **a) Normalizado:** el menor positivo normalizado es `00000000100000000000000000000000` (`s = 0`, `E = 00000001`, mantisa 0), de la forma 1,0…0 × 2^e. Como `E = e + d` con `d = 2^(n−1) − 1 = 127`, queda `1 = e + 127`, o sea `e = −126` y **i = −126**.
- **b) Desnormalizado:** el menor positivo desnormalizado es `00000000000000000000000000000001` (`E = 0`, mantisa 0…01). Vale 0,0…01 × 2^−126, es decir `2^(−126 − 23)`, y **i = −149**.

## Examen diciembre 2022, Pregunta 1

### Pregunta 1 — **(a) oficial**

Solución oficial:[^89]

1. Se comparan los signos. Si un número es positivo y el otro negativo, ya se tiene el resultado.
2. Si los signos son iguales, se compara el resto de la tira (`exponente | mantisa`) con un comparador de binario natural. Es válido porque el exponente está en desplazamiento, que conserva el orden, y porque por construcción `1,F` es siempre menor que 2: cualquier diferencia de exponente pesa más que la mayor diferencia posible entre mantisas. Si los exponentes son iguales, decide la comparación de mantisas, que ya está incluida en la comparación binaria de la tira.
3. Si los dos son positivos, el de mayor tira `exponente | mantisa` es el mayor; si los dos son negativos, es el menor.

Nota oficial: se omiten los casos de infinito y NaN; se asume que los números son normalizados, desnormalizados o cero.

## Examen diciembre 2017, Pregunta 4

### Pregunta 4 — **(a) oficial**

Solución oficial:[^90] Una forma sencilla de evitar el overflow es sumar siempre positivos con negativos: el resultado se acerca al centro del rango. Pero no alcanza con intercalar: hay que mirar también los resultados intermedios. `0x7744` y `0x5499` son positivos; `0x88BD` y `0x9879` son negativos (empiezan con 1).

```text
0x7744 + 0x88BD = 0x0001           (positivo)
0x0001 + 0x9879 = 0x987A           (negativo)
0x987A + 0x5499 = 0xED13           (resultado final, negativo)
```

El orden propuesto es **0x7744 + 0x88BD + 0x9879 + 0x5499**. En el orden original ya la primera suma, `0x7744 + 0x5499`, da overflow, aunque el resultado total es representable.

## Examen febrero 2017, Pregunta 2

### Pregunta 2 — **(a) oficial**

Solución oficial:[^91]

| `AL` | `BL` | Carry | Overflow |
|---|---|---|---|
| `0x00` | `0x00` | 0 | 0 |
| `0xFF` | `0x01` | 1 | 0 |
| `0x40` | `0x40` | 0 | 1 |
| `0x80` | `0x80` | 1 | 1 |

## Examen julio 2015, Pregunta 2

### Pregunta 2 — **(a) oficial**

Solución oficial:[^92]

| Número | S | E | M | Tipo |
|---|---|---|---|---|
| `0xFC00` | 1 | `11111` | `0000000000` | menos infinito |
| `0x4140` | 0 | `10000` | `0101000000` | normalizado positivo |
| `0x8080` | 1 | `00000` | `0010000000` | desnormalizado negativo |
| `0x8480` | 1 | `00001` | `0010000000` | normalizado negativo |

[^14]: Notas, pág. 11, sec. 3.5.3.
[^15]: `T03/Presentacion-practico1.pdf`, pág. 9.
[^16]: EX `2022/solExAC202212.pdf`, pág. 3, "Respuesta Pregunta 1".
[^17]: Notas, pág. 18.
[^18]: Examen febrero 2026, Pregunta 2 b), solución oficial: EX `2026/solExAC202602.pdf`, pág. 5.
[^19]: `verif_03_salida.txt`: "Menor desnormalizado simple = 2^−149"; "Menor normalizado simple = 00800000", que es 2^−126.
[^20]: Notas, pág. 18. Que se pierden cifras significativas es una consecuencia de esa fórmula; las Notas no enumeran desventajas.
[^21]: PA `solParcial2020.pdf`, pág. 1: "el último bit vale 2^−23 … pero como además el exponente vale 2^−2 el error en la representación es menor a 2^−25".
[^22]: `verif_03_salida.txt`: "P1 (d): ulp en [1/2,1) = 2^−24", "[2,4) = 2^−22", "[128,256) = 2^−16", "[1048576,2097152) = 2^−3".
[^23]: Notas, pág. 9, sec. 3.4.1. Valores: `verif_03_salida.txt`, "P1 Ej. 3".
[^24]: `T03/Presentacion-practico1.pdf`, pág. 4: "1023₁₀ = 0000 0011 1111 1111₂ (16 bits)".
[^25]: OF `2020_practico_01_ej04.md`, bloques `00:00:01 – 00:05:03` (definición) y `00:10:10 – 00:15:12` (524 y −3264). En el video el docente lo anuncia como "ejercicio 2" (numeración del curso 2020). La transcripción automática del tramo de 524 es confusa; el patrón sale de 524 = 2^9 + 2^3 + 2^2 y está verificado.
[^26]: OF `2020_practico_01_ej04.md`, bloques `00:15:12 – 00:20:12` y `00:20:13 – 00:25:04`.
[^27]: OF `2020_practico_01_ej04.md`, bloques `00:25:15 – 00:30:24` y `00:30:24 – 00:33:20`.
[^28]: Notas, pág. 11, sec. 3.5.4; el video termina en `00:33:20` sin tratarlo.
[^29]: Notas, pág. 11: "en general para representar 2^n números diferentes, se asigna a d el valor 2^(n−1), o 2^(n−1)−1".
[^30]: `verif_03_salida.txt`, "P1 Ej. 4": valor absoluto y signo, complemento a 1, complemento a 2, desplazamiento d = 2^15 y desplazamiento d = 4096 (el del video).
[^31]: EX `2017/solExAC201712.pdf`, pág. 3, "Respuesta".
[^32]: `verif_03_salida.txt`: "P1 Ej. 5: valores = [30532, 21657, 26504, −21656, −30531, −26503]"; "suma total = 3"; "orden sin overflow, sumas parciales = ([30532, 1, 21658, 2, 26506, 3], True)".
[^33]: Notas, pág. 12 ("A − B = A + (−B) = A + not B + 1"). Valores: `verif_03_salida.txt`, "P1 Ej. 6 a) … d)".
[^34]: Notas, pág. 16, sec. 3.6.2. Valores: `verif_03_salida.txt`, "P1 Ej. 7 a), b), c)".
[^35]: PA `solParcial2016.pdf`, pág. 1, "B) … −110111,01b = −55,25".
[^36]: `verif_03_salida.txt`: "P1 Ej. 8: 3EE00000h y 3D800000h = (7/16, 1/16)"; "suma = 3F000000".
[^37]: Notas, pág. 18, sec. 3.6.3.2.
[^38]: Valores: `verif_03_salida.txt`, "P1 Ej. 9" (líneas de 23×2^24, 23×2^−24, 1049318 y 104891 con 4/20 y con 8/10). Binarios: 1049318 = `100000000001011100110` y 104891 = `11001100110111011`.
[^39]: OF `2020_practico_01_ej10.md`, bloques `00:00:00 – 00:05:02`, `00:05:02 – 00:10:05` y `00:10:05 – 00:15:05`. Valores verificados: `verif_03_salida.txt`, "P1 Ej. 10: 67×2^−7 = (0, '01110', '0000110000')" y "37×2^7 = (0, '11011', '0010100000')".
[^40]: OF `2020_practico_01_ej10.md`, bloques `00:15:09 – 00:20:13` y `00:20:14 – 00:25:20`. Verificado: "P1 Ej. 10: suma (shift out, cortando) = True", "n1 + n2 da la representación de n2 = (0, '11011', '0010100000')"; con redondeo al más cercano también da lo mismo.
[^41]: Notas, pág. 19, sec. 3.6.3.4.
[^42]: OF `2020_practico_01_ej10.md`, bloques `00:25:20 – 00:30:23`, `00:30:23 – 00:35:22`, `00:35:25 – 00:40:29` y `00:40:30 – 00:41:37`. Verificado: "P1 Ej. 10: n1 / n2 (cortando) = (0, '00001', '1100111110')", valor aproximado 67/606208 ≈ 0,00011052…; "coincide con el video"; redondeando da lo mismo.
[^43]: Valores: `verif_03_salida.txt`, "Mayor normalizado simple = ('7F7FFFFF', True)", "Menor desnormalizado simple = 2^−149", "P1 Ej. 11.2 opción fracción de 24 bits" y "P1 Ej. 11.2 opción exponente de 9 bits (d = 255)".
[^44]: Notas, págs. 10–11. Valores: `verif_03_salida.txt`, "T1 a) menor representable (VAS, Ca1, Ca2, desp. 8) = (−7, −7, −8, −8)", "−3 = ('1011', '1100', '1101', '0101')", "0 = ('0000', '0000', '0000', '1000')", "+2 = ('0010', '0010', '0010', '1010')", "mayor = 7 = ('0111', '0111', '0111', '1111')", "menor: códigos = ('1111', '1000', '1000', '0000')". Los segundos ceros: VAS `1000` (Notas, pág. 10) y Ca1 `1111` (Notas, pág. 11).
[^45]: Notas: valor y signo, pág. 10 (dos ceros, operaciones sobre signos relativos); complemento a 1, pág. 11 ("el orden en binario … no corresponde al orden de los números que representa", dos ceros); desplazamiento, pág. 11 (conserva el orden, un cero, algoritmos más complejos); complemento a 2, págs. 12–14 (mantiene la suma, cero único, "se pierde la relación de orden", multiplicación "paradójica" y vínculo con la aritmética del módulo).
[^46]: Notas, pág. 12. Valores: `verif_03_salida.txt`, "T1 c) 0+5 = ('0101', 5, '00', 0, 0)", "5+3 = ('1000', −8, '01', 1, 1)", "−1−3 = ('1100', −4, '11', 0, 0)", "−5−4 = ('0111', 7, '10', 1, 1)".
[^47]: Notas, pág. 13: "para saber si hubo overflow … hay que verificar la existencia de acarreo en los dos bits más significativos". Comprobación: `verif_03_salida.txt`, "T1 d) V = c4 XOR c3 coincide con el overflow real en las 256 sumas de 4 bits = True".
[^48]: `verif_03_salida.txt`: "[C] T2 Ej. 2 a: −3 en VAS (10000011) → 1000000000000011" y "−3 en Ca2 (11111101) → FFFD". Extensión de signo en C: `T03/Presentacion-practico2-2026.pdf`, pág. 5 ("Si faltan bits, se agregan bits según el signo del resultado").
[^49]: Valores: `verif_03_salida.txt`, "T2 a) i 8 = 41000000", "ii 10,5625 = 41290000", "iii −17,125 = C1890000", "iv 0,03125×2^−121 = 2^−126 = (True, '00800000')", "T2 b) suma = (−105/16, 'C0D20000')", "T2 b) producto = (−23153/128, 'C334E200', 'normalizado')".
[^50]: Notas, pág. 18: pasos de la suma y de la multiplicación.
[^51]: `verif_03_salida.txt`: "Mayor normalizado simple = ('7F7FFFFF', True)", "Menor normalizado simple = 00800000", "Mayor desnormalizado simple = True" (comparado con `007FFFFF`), "Menor desnormalizado simple = 2^−149".
[^52]: `verif_03_salida.txt`, "P1 Ej. 11.2 (9 bits de exponente)".
[^53]: `verif_03_salida.txt`, "P1 Ej. 11.2 (24 bits de fracción)"; peso del último bit y error: ver la solución de la pregunta teórica (d) del Práctico 1.
[^54]: Notas, pág. 17 (tabla de formatos). El análisis es cualitativo; no se calcularon cotas numéricas para el formato 1/15/16.
[^55]: `soluciones_c_03.c` y `verif_03_salida.txt`, "[C] T2 Ej. 2 a". Extensión de signo: `T03/Presentacion-practico2-2026.pdf`, pág. 5.
[^56]: `soluciones_c_03.c` y `verif_03_salida.txt`, "[C] T2 Ej. 2 b n=8", "n=4" y "2000 mensajes al azar".
[^57]: Notas, pág. 15, sec. 3.5.6. El mismo esquema, `(p >> bitBajo) & máscara`, es el de `extraerBits` en el Práctico 2, Ej. 4 de este capítulo.
[^58]: `T03/Presentacion-practico2-2026.pdf`, pág. 9 ("Importante! Recordar que la división es ENTERA").
[^59]: `T03/Presentacion-practico2-2026.pdf`, pág. 6 ("Modifica las operaciones y operadores que exigen interpretación de los datos") y pág. 5 (extensión de signo).
[^60]: La presentación plantea la pregunta ("¿Qué guarda val?") sin dar la respuesta; el valor −128 de `10000000` en complemento a 2 está en el Parcial 2022, Pregunta 4 b), solución oficial (PA `solPrimerParcial2022.pdf`, pág. 4). Los dos valores de `val` (120 con `char`, 100 con `unsigned char`) se comprobaron compilando el ejemplo con gcc (`verif_03_salida.txt`, "Presentación P2: num1 = 128 en char vale -128").
[^61]: `verif_03_salida.txt`: "P2 Ej. 1 a) a, b, c = a|b, d = c>>4 = A87B 771C FF7F F7", "b) a, b, c, d = 07 F3 05 FF35", "c) a, b, res = a + b = FD 80 FF7D −131". Promoción de tipos y extensión de signo: `T03/Presentacion-practico2-2026.pdf`, págs. 5 y 10.
[^62]: Notas, pág. 15, sec. 3.5.6.
[^63]: `soluciones_c_03.c` y `verif_03_salida.txt`, "[C] P2 Ej. 2".
[^64]: `soluciones_c_03.c` y `verif_03_salida.txt`, "[C] P2 Ej. 3 a" y "[C] P2 Ej. 3 b". Complemento a 1: Notas, pág. 10; desplazamiento: Notas, pág. 11.
[^65]: `soluciones_c_03.c` y `verif_03_salida.txt`, "[C] P2 Ej. 4".
[^66]: `soluciones_c_03.c` y `verif_03_salida.txt`, "[C] P2 Ej. 5".
[^67]: `soluciones_c_03.c` y `verif_03_salida.txt`, "[C] P2 Ej. 6". La regla de `V`: Taller 1, Ej. 1 (d) y Notas, pág. 13.
[^68]: `soluciones_c_03.c` y `verif_03_salida.txt`, "[C] P2 Ej. 7".
[^69]: `soluciones_c_03.c` y `verif_03_salida.txt`, "[C] P2 Ej. 8". Formatos y desnormalizados: Notas, págs. 17–18.
[^70]: Notas, pág. 18, sec. 3.6.3.2.
[^71]: `soluciones_c_03.c` y `verif_03_salida.txt`, "[C] P2 Ej. 9".
[^72]: PA `2026/solPrimerParcialAC2026.pdf`, págs. 3–4, "Solución Pregunta 1". Verificado en `verif_03_salida.txt`: "Parcial 2026 P1: A = 9,75 en media = 0 10010 0011100000", "B = 1,375 en media = 0 01111 0110000000" y "A + B = 11,125 = (89/8, '0 10010 0110010000')".
[^73]: PA `2026/solPrimerParcialAC2026.pdf`, pág. 4, "Solución Pregunta 2". Verificado: `verif_03_salida.txt`, "Parcial 2026 P2: tabla |x| = ['000', '001', '010', '011', '100', '011', '010', '001']".
[^74]: PA `2026/solPrimerParcialAC2026.pdf`, pág. 5, "Solución Pregunta 3". Probado en `verif_03.py`: "Parcial 2026 P3: banderas de 0000 8000 7C00 FC00 7C01 3C00 0001 C040 = 01 03 04 06 08 10 00 12".
[^75]: PA `2025/solPrimerParcialAC2025.pdf`, pág. 3, "Solución, Pregunta 1". Verificado: `verif_03_salida.txt`, "Parcial 2025 P1: A y B = (−17/8, 15/8)" y "C = A + B = (−1/4, '1011 0100 0000 0000')".
[^76]: PA `2024/solPrimerParcialAC2024.pdf`, pág. 3, "Respuesta Pregunta 1".
[^77]: PA `2024/solPrimerParcialAC2024.pdf`, pág. 6, "Solución Problema 1". Prueba: `verif_03_salida.txt`, "Parcial 2024 Ej. 1: la versión oficial NO marca Z en 0+0 ni V ni N en 7FFF+1" y la línea ERRATA.
[^78]: Corregida en `verif_03.py` (función `suma_corregida`), probada en 6 casos: `verif_03_salida.txt`, "Parcial 2024 Ej. 1: versión corregida coincide con la especificación en 6 casos = ['00001', '40006', '3FFFA', '00001', '7FE74', '00600']". Los casos son `0+0`, `0x7FFF+1`, `0x8000+0xFFFF`, `100+(−100)`, `−100+50` y `0x40+0x80`.
[^79]: PA `solParcial2023.pdf`, pág. 4, "Respuesta Pregunta 4". Verificado: `verif_03_salida.txt`, "Parcial 2023 P4: −128 en media = ('1 10110 0000000000', 'normalizado')" y "2^−17 en media = ('0 00000 0010000000', 'desnormalizado')".
[^80]: PA `solPrimerParcial2022.pdf`, págs. 3–4, "Respuesta Pregunta 4". Verificado: `verif_03_salida.txt`, "Parcial 2022 P4: −126 en VAS, Ca2, desp. 127 = ('11111110', '10000010', '00000001')" y "P4 b): −128 en VAS, Ca2, desp. 127 = (False, '10000000', None)".
[^81]: PA `solParcial2020.pdf`, pág. 1, "Respuesta". Verificado: `verif_03_salida.txt`, "Parcial 2020 P1: 1/3 en simple (cortando) = (0, '01111101', '01010101010101010101010')", "error al cortar = (1/50331648, True)" y "con redondeo al más cercano = ('01010101010101010101011', 1/100663296)".
[^82]: PA `solParcial2016.pdf`, pág. 1, "Solución". Verificado: `verif_03_salida.txt`, "Parcial 2016 P1 A) media = −19/2", "B) punto fijo 8 frac. = −221/4" y "C) desplazamiento 2^15 = 18624".
[^83]: EX `2026/solExAC202602.pdf`, págs. 4–5, "Solución Pregunta 2". Verificado: `verif_03_salida.txt`, "Examen feb. 2026 P2: 1,0000001b·2^−126 = (0, '00000001', '00000010000000000000000')", "−1,1111111b·2^−1 = (1, '01111110', '11111110000000000000000')", "suma (cortando y redondeando)" y la línea NOTA.
[^84]: EX `2026/solExAC202602.pdf`, pág. 5.
[^85]: EX `2025/solExAC202502.pdf`, pág. 3, "Solución, Pregunta 1". Probada en `verif_03.py`: `verif_03_salida.txt`, "Examen feb. 2025 P1: short2BCD de 0, 1234, −1234, 32767, −32768 = C 1234C 1234D 32767C 32768D" y la línea NOTA.
[^86]: EX `2024/solExAC202412.pdf`, págs. 3–4, "Pregunta 3".
[^87]: EX `2023/solExAC202312-2.pdf`, pág. 1, "Respuesta". Verificado: `verif_03_salida.txt`, "Examen dic. 2023 P1 a): suma natural de 16 bits = ('10001110001111001', True)" y "b): suma en Ca2 = (−21139, 28428, 7289, 7289)".
[^88]: EX `2023/solExAC202302.pdf`, pág. 3, "Pregunta 1". Verificado: `verif_03_salida.txt`, "Examen feb. 2023 P1: mínimo 2^i normalizado y desnormalizado en simple".
[^89]: EX `2022/solExAC202212.pdf`, pág. 3, "Respuesta Pregunta 1".
[^90]: EX `2017/solExAC201712.pdf`, pág. 3, "Respuesta". Verificado: `verif_03_salida.txt`, "Examen dic. 2017 P4: orden original da overflow = True" y "orden 7744, 88BD, 9879, 5499 = ('ED13', False)".
[^91]: EX `2017/solExAC201702.pdf`, pág. 3, "Respuesta 2". Verificado: `verif_03_salida.txt`, "Examen feb. 2017 P2: pares (C, V) = [(0, 0), (1, 0), (0, 1), (1, 1)]".
[^92]: EX `2015/solExAC201507.pdf`, pág. 3, "Pregunta 2". Verificado: `verif_03_salida.txt`, "Examen jul. 2015 P2: clasificación = [(1, 'infinito'), (0, 'normalizado'), (1, 'desnormalizado'), (1, 'normalizado')]".


# Capítulo 7 · Siglas

> **Figura:** siglas, variables y abreviaturas usadas en el cuadernillo.

| Sigla / variable | Significado |
|---|---|
| **bit** | *binary digit*: dígito binario (0 o 1) |
| **BCD** | *Binary Coded Decimal*: decimal codificado en binario (4 bits por dígito) |
| **VAS** | Valor absoluto y signo |
| **Ca1, Ca2** | Complemento a 1 y complemento a 2 |
| **Z, N, C, V** | Banderas: cero, negativo, acarreo (carry) y overflow |
| **c4 c3** | Los dos acarreos más significativos de una suma de 4 bits |
| **IEEE 754** | Estándar de punto flotante |
| **NaN** | *Not a Number*: no es un número |
| **S, E, F** | Signo, exponente (en desplazamiento) y fracción de la mantisa |
| **e** | Exponente real; `E = e + d` |
| **d** | Desplazamiento del exponente (127 en simple, 15 en media) |
| **n** | Cantidad de bits |
| **f** | Cantidad de bits de la parte fraccional (punto fijo) |
| **msb, lsb** | Bit más significativo y menos significativo |
| **ulp** | Peso del último bit de la mantisa (`2^(e−23)` en simple) |
| **media, simple, doble** | Precisión de 16, 32 y 64 bits (1/5/10, 1/8/23 y 1/11/52) |
| **T03** | `Material_Curso/Temario/03_Representacion_interna_de_datos/` |
| **PA** | `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/` |
| **EX** | `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/` |
| **OF** | `Material_Curso/OpenFING/Practico_2020/` |
| **V03** | `Proyecto/Verificaciones/03_Representacion_interna_de_datos/` |
| **Notas** | `T03/Notas_03_Representacion_Interna_de_Datos_2026_v5.pdf` |
