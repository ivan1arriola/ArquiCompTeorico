## Numeración y representación de datos

*Notas 01 y 03 · 11 preguntas*

### Examen 22/02/2013 · Pregunta 1
**Pregunta.** Indique un procedimiento para determinar si un número en punto flotante de precisión simple es normalizado, desnormalizado o cero. Indique la diferencia entre normalizado y desnormalizado y el propósito de este último.

**Respuesta (solución oficial).** Precisión simple: 1 bit de signo, 8 de exponente, 23 de mantisa.
1. Si el exponente no es todo ceros ni todo unos, el número es **normalizado**.
2. Si el exponente es todo ceros: con mantisa toda en 0 es **cero**; si no, es **desnormalizado**.

(Exponente todo unos corresponde a infinito o NaN.)

En el normalizado la mantisa tiene un **1 implícito** (1,m); en el desnormalizado se usa un **0 implícito** (0,m). El desnormalizado sirve para representar números más chicos (más cerca de 0) que el menor normalizado.

### Examen 23/12/2013 · Pregunta 1
**Pregunta.** Describa el algoritmo de resta de números racionales codificados en punto flotante IEEE 754.

**Respuesta (solución oficial).**
1. **Alinear exponentes:** llevar el número de exponente menor al exponente mayor, desplazando su mantisa a la derecha tantos bits como la diferencia de exponentes.
2. **Determinar el signo del resultado** según los signos de minuendo y sustraendo y cuál es mayor en valor absoluto. Por ejemplo: ambos positivos con minuendo mayor da positivo; ambos negativos con la misma relación da negativo; minuendo positivo y sustraendo negativo da positivo; al revés, negativo.
3. **Restar o sumar las mantisas** en binario, incluyendo el 1 implícito, según si los signos son iguales o distintos.
4. **Normalizar:** ajustar el exponente si hace falta.
5. **Armar el código** con el signo, el exponente y la mantisa resultantes.

### Examen 07/2015 · Pregunta 2
**Pregunta.** Clasifique estas representaciones IEEE 754 de media precisión (1 bit de signo, 5 de exponente, 10 de mantisa) en normalizado, desnormalizado, infinito, cero o NaN: 0xFC00, 0x4140, 0x8080 y 0x8480.

**Respuesta (solución oficial).**

| Número | S | E | M | Tipo |
|---|---|---|---|---|
| 0xFC00 | 1 | 11111 | 0000000000 | −infinito |
| 0x4140 | 0 | 10000 | 0101000000 | normalizado positivo |
| 0x8080 | 1 | 00000 | 0010000000 | desnormalizado negativo |
| 0x8480 | 1 | 00001 | 0010000000 | normalizado negativo |

Regla: E todo en 1 con M = 0 es infinito y con M ≠ 0 es NaN; E todo en 0 con M = 0 es cero y con M ≠ 0 es desnormalizado; cualquier otro E es normalizado.

### Examen 07/2016 · Pregunta 1
**Pregunta.** Indique signo, exponente, mantisa y valor real del mínimo número positivo normalizado en punto flotante IEEE 754 de precisión simple.

**Respuesta (solución oficial).** Signo = 0, exponente = 00000001, mantisa = 23 ceros. Valor: (−1)^0 × 2^(1−127) × 1,0 = **2^−126**.

### Examen 12/2017 · Pregunta 4
**Pregunta.** Interpretando los hexadecimales como números en complemento a 2 de 16 bits, la suma 0x7744 + 0x5499 + 0x88BD + 0x9879 produce overflow intermedio. ¿Cómo reordenaría los términos para que nunca haya overflow? Justifique.

**Respuesta (solución oficial).** Sumar un positivo con un negativo nunca produce overflow, porque el resultado se acerca al centro del rango. Hay que ordenar mirando el signo de los operandos **y de los resultados intermedios** (no alcanza con intercalar).
- 0x7744 y 0x5499 son positivos; 0x88BD y 0x9879 son negativos (empiezan con bit 1).
- 0x7744 + 0x88BD = 0x0001 (positivo), así que sigue un negativo: 0x0001 + 0x9879 = 0x987A (negativo), así que sigue el positivo: 0x987A + 0x5499 = 0xED13.
- Orden: **0x7744 + 0x88BD + 0x9879 + 0x5499**. En el orden original, ya 0x7744 + 0x5499 desborda (positivo + positivo da negativo).

### Examen 07/2018 · Pregunta 3
**Pregunta.** Explique cómo se obtiene el número representado a partir del código binario en punto flotante IEEE 754 de precisión simple.

**Respuesta (solución oficial).** El primer bit (S) es el signo, los 8 siguientes (E) el exponente y los 23 últimos (F) la mantisa.
- E = 0 y F = 0: el número es **0**.
- E = 11111111 y F = 0: **infinito**.
- E = 11111111 y F ≠ 0: **NaN** (Not a Number).
- E = 0 y F ≠ 0: **desnormalizado**, valor (−1)^S × 2^−126 × (0,F).
- En otro caso, **normalizado**: valor (−1)^S × 2^(E−127) × (1,F).

### Examen 12/2022 · Pregunta 1
**Pregunta.** Describa el algoritmo para comparar dos números usando sus representaciones en punto flotante IEEE 754 (normalizados). Justifique cada paso.

**Respuesta (solución oficial).**
1. **Comparar los signos.** Si uno es positivo y el otro negativo, ya está el resultado.
2. **Si los signos son iguales, comparar el resto de la tira (| exponente | mantisa |) como binario natural.** Vale porque:
   - el exponente está en **desplazamiento**, que conserva el orden;
   - la parte 1,F es siempre menor que 2, así que cualquier diferencia de exponente pesa más que la mayor diferencia posible de mantisas;
   - si los exponentes son iguales, decide la mantisa, y eso ya lo resuelve la misma comparación binaria.
3. Si ambos son **positivos**, es mayor el de tira mayor; si ambos son **negativos**, es mayor el de tira menor.

(Se omiten infinito y NaN; vale también para desnormalizados y cero.)

### Examen 02/2023 · Pregunta 1
**Pregunta.** a) Calcule el mínimo entero i tal que 2^i es representable como número **normalizado** en IEEE 754 de precisión simple. b) Ídem como número **desnormalizado**. Justifique.

**Respuesta (solución oficial).**
a) El menor normalizado positivo es s = 0, E = 00000001, m = 0…0, o sea 1,0 × 2^e con el menor e. El exponente está en desplazamiento con d = 2^(8−1) − 1 = 127: E = e + d, así que 1 = e + 127 y **i = −126**.

b) El menor desnormalizado positivo es s = 0, E = 00000000, m = 0…01 (23 bits): vale 0,00…01 × 2^−126 = 2^(−126−23), así que **i = −149**.

### Examen 07/2024 · Pregunta 3 a)
**Pregunta.** Explique un algoritmo para convertir un entero de una base b a una base B usando la aritmética de la base B. (La parte b pedía convertir 152 en base 6 a base 10.)

**Respuesta (solución oficial).** Se usa la **evaluación del polinomio característico**: el número a_n … a_1 a_0 en base b vale a_n·b^n + … + a_1·b^1 + a_0·b^0, y ese polinomio se evalúa con la aritmética de la base B.

Ejemplo: 152 en base 6 = 1·6² + 5·6 + 2 = 36 + 30 + 2 = **68** en base 10.

### Examen 12/2024 · Pregunta 3
**Pregunta.** Para complemento a 1, complemento a 2 y desplazamiento (d = 2^(n−1)) de n bits: a) rango de representación; b) codificación del cero; c) codificación del menor y del mayor número representable.

**Respuesta (solución oficial).**

| | Complemento a 1 | Complemento a 2 | Desplazamiento (d = 2^(n−1)) |
|---|---|---|---|
| Rango | −(2^(n−1) − 1) … 2^(n−1) − 1 | −2^(n−1) … 2^(n−1) − 1 | −2^(n−1) … 2^(n−1) − 1 |
| Cero | dos: 00…0 y 11…1 | uno: 00…0 | uno: 10…0 |
| Menor | 10…0 | 10…0 | 00…0 |
| Mayor | 01…1 | 01…1 | 11…1 |

### Examen 02/2026 · Pregunta 2 b)
**Pregunta.** Explique cuál es la utilidad de los números desnormalizados. (La parte a pedía sumar 1,0000001 × 2^−126 y −1,1111111 × 2^−1 en precisión simple.)

**Respuesta (solución oficial).** Permiten representar **números muy pequeños**: al eliminar el 1 implícito, alcanzan valores de módulo menor que el menor normalizado (llenan el hueco entre 0 y 2^−126).

*Dato de la parte a), útil como idea:* al sumar, el resultado vuelve a ser −1,1111111 × 2^−1, porque el otro sumando es tan chico frente a él (125 posiciones de diferencia de exponente) que su aporte no entra en los 23 bits de mantisa.

## Códigos y detección y corrección de errores

*Nota 02 · 9 preguntas*

### Examen 22/12/2012 · Pregunta 3
**Pregunta.** A) ¿Qué es la distancia de un sistema de codificación binario? Explique su relación con la posibilidad de detectar y corregir errores. B) Para el código {11011, 10110, 10101, 00011}: ¿cuál es su distancia? ¿Cuántos bits de error se pueden detectar y cuántos corregir?

**Respuesta (solución oficial).**
A) La distancia es el mínimo N tal que dos palabras cualesquiera del código difieren en al menos N bits. Para **detectar** m errores la distancia debe ser al menos m + 1; para **corregirlos**, al menos 2m + 1.

B) Todas las parejas difieren en al menos 2 bits y 10101 con 10110 difieren exactamente en 2, así que la distancia es **2**. Se detectan errores de **1 bit** y **no se puede corregir** ninguno.

### Examen 07/2014 · Pregunta 2
**Pregunta.** ¿Un sistema de codificación binario de distancia 3 permite corregir errores de dos bits? Justifique.

**Respuesta.** **No.** Con distancia d se corrigen m errores solo si d ≥ 2m + 1; para m = 2 haría falta d ≥ 5. Con d = 3 se corrige 1 bit.

Contraejemplo: el código {000, 111} tiene distancia 3. Si se envía 000 y fallan dos bits, llega 110, que está a distancia 1 de 111 y a distancia 2 de 000: el receptor "corrige" a 111 y se equivoca.

*Errata de la solución oficial:* el contraejemplo oficial usa {1010, 0101}, pero esas palabras difieren en 4 bits, así que ese código tiene distancia 4 y no 3. La conclusión oficial (no se puede) es correcta.

### Examen 12/2014 · Pregunta 2
**Pregunta.** 1. Indique si cada uno de estos sistemas es capaz de corregir errores: código de Hamming, paridad, entrelazado 2 de 5, paridad horizontal + vertical. 2. Codifique en Hamming la tira 1001.

**Respuesta (solución oficial).**
1. Hamming: **sí**. Paridad: **no**. Entrelazado 2 de 5: **no**. Paridad horizontal + vertical: **sí**.
2. Con la convención de la Nota 02 (palabra a4 a3 a2 p3 a1 p2 p1, con p1 = a4⊕a2⊕a1, p2 = a4⊕a3⊕a1, p3 = a4⊕a3⊕a2): para 1001, p1 = 0, p2 = 0, p3 = 1, y el código es **1001100**.

### Examen 02/2016 · Pregunta 1
**Pregunta.** ¿Qué se entiende por distancia entre dos representaciones binarias? ¿Qué es el código de Hamming? Explique con un ejemplo cómo se construyen las representaciones válidas. Indique si detecta y corrige errores y cuántos bits puede corregir.

**Respuesta (solución oficial, con ejemplo agregado).**
- **Distancia** entre dos representaciones: cantidad de bits en que difieren.
- **Hamming:** forma práctica de generar códigos de **distancia 3**. Para 16 objetos a4 a3 a2 a1 se agregan 3 bits de redundancia:
  p1 = a4 ⊕ a2 ⊕ a1, p2 = a4 ⊕ a3 ⊕ a1, p3 = a4 ⊕ a3 ⊕ a2,
  y la palabra queda a4 a3 a2 p3 a1 p2 p1. Las representaciones válidas son las que cumplen esas ecuaciones.
- Ejemplo: 1001 → p1 = 0, p2 = 0, p3 = 1 → **1001100**.
- Con distancia 3 **corrige errores de 1 bit** (o, si se usa solo para detectar, detecta hasta 2 bits; no ambas cosas a la vez). Al recibir se calcula el síndrome S = s2 s1 s0; si S ≠ 0 indica la posición del bit errado.

### Examen 02/2018 · Pregunta 3
**Pregunta.** Un código de paridad horizontal + vertical de 6 x 6 bits de datos, ¿puede corregir errores de 1 bit? Justifique.

**Respuesta (solución oficial).** **Sí.** Si falla un bit de datos cualquiera, por construcción fallan el bit de paridad de su fila y el de su columna: al recalcular, se detecta error en esa fila y en esa columna. El bit errado está en la **intersección** y se corrige invirtiéndolo. Como el bit se eligió al azar, el código corrige cualquier error de un bit.

### Examen 02/2019 · Pregunta 2
**Pregunta.** a) Explique el concepto de distancia aplicado a representaciones binarias. ¿Cuál es la distancia entre 000011001001 y 000111001101? b) ¿Cuál es la cantidad mínima de bits de redundancia para corregir errores de hasta 1 bit en los bancos de memoria de una máquina con palabras de 32 bits? Justifique.

**Respuesta (solución oficial).**
a) La distancia entre dos representaciones es la cantidad de bits en que difieren. Entre las dadas es **2** (difieren solo en dos posiciones: el 4.º bit desde la izquierda y el 3.º desde la derecha).

b) Con p bits de redundancia y k de datos se necesita **2^p ≥ p + k + 1**: con las 2^p combinaciones del síndrome hay que señalar cuál de los p + k bits falló, más una combinación para "sin error". Para k = 32: p = 5 da 32 ≥ 38 (no alcanza); p = 6 da 64 ≥ 39. Mínimo: **6 bits**.

### Examen 02/2024 · Pregunta 1
**Pregunta.** a) Describa los pasos para codificar una palabra de 4 bits a4a3a2a1 con Hamming de 4 bits de datos, para transmitirla por un canal con ruido. b) Al recibirla, describa los pasos para decodificarla, determinar si es válida y, si no, cuál es la palabra corregida.

**Respuesta (solución oficial).**
a) Se agregan 3 bits de paridad para que el código tenga **distancia 3** (corrige errores de 1 bit):
p1 = a4 ⊕ a2 ⊕ a1, p2 = a4 ⊕ a3 ⊕ a1, p3 = a4 ⊕ a3 ⊕ a2.
Si dos datos difieren en 1 bit cambian al menos 2 paridades, y si difieren en 2 bits cambia al menos 1: así la distancia es 3. Se transmite en el orden **a4 a3 a2 p3 a1 p2 p1**.

b) Se calculan los síndromes (XOR entre la paridad recibida y la recalculada con los datos recibidos):
s1 = p1 ⊕ a4 ⊕ a2 ⊕ a1, s2 = p2 ⊕ a4 ⊕ a3 ⊕ a1, s3 = p3 ⊕ a4 ⊕ a3 ⊕ a2.
- Si S = s3 s2 s1 = 000, no hay error y el dato es a4a3a2a1.
- Si no, se asume un único error y **S indica en binario la posición del bit errado** (contando desde p1 = 1); se invierte ese bit.

| S | Dato corregido |
|---|---|
| 011 | a4 a3 a2 ¬a1 |
| 101 | a4 a3 ¬a2 a1 |
| 110 | a4 ¬a3 a2 a1 |
| 111 | ¬a4 a3 a2 a1 |
| otros | a4 a3 a2 a1 (el error estaba en un bit de paridad) |

### Examen 07/2025 · Pregunta 2
**Pregunta.** a) Describa en qué consiste el sistema de codificación de Hamming de 4 bits de datos. b) Explique si es capaz de corregir errores de 1 bit. c) Codifique el mensaje 01101010.

**Respuesta (solución oficial).**
a) Hamming (7,4) toma 4 bits de datos y agrega 3 de redundancia:
p1 = a4 ⊕ a2 ⊕ a1, p2 = a4 ⊕ a3 ⊕ a1, p3 = a4 ⊕ a3 ⊕ a2.
La palabra codificada es **a4 a3 a2 p3 a1 p2 p1**.

b) **Sí**, corrige errores de 1 bit porque el código tiene distancia 3.

c) Dos paquetes de 4 bits:
- 0110: p1 = 1, p2 = 1, p3 = 0, así que **0110011**.
- 1010: p1 = 0, p2 = 1, p3 = 0, así que **1010010**.

### Examen 07/2026 · Pregunta 4
**Pregunta.** a) Se recibe la palabra Hamming(7,4) 1011110. Determine si hubo error, corrija si corresponde e indique los bits de datos. b) Si se usa Hamming(7,4) para detectar en lugar de corregir, ¿cuántos bits de error puede detectar? Justifique.

**Respuesta (solución oficial).**
a) Orden a4 a3 a2 p3 a1 p2 p1 = 1 0 1 1 1 1 0.
- S0 = p1 ⊕ a4 ⊕ a2 ⊕ a1 = 0 ⊕ 1 ⊕ 1 ⊕ 1 = 1
- S1 = p2 ⊕ a4 ⊕ a3 ⊕ a1 = 1 ⊕ 1 ⊕ 0 ⊕ 1 = 1
- S2 = p3 ⊕ a4 ⊕ a3 ⊕ a2 = 1 ⊕ 1 ⊕ 0 ⊕ 1 = 1

S = 111: error en el **bit 7** (contando desde la derecha), que es a4. Palabra corregida **0011110**; datos a4 a3 a2 a1 = **0011**.

b) Se detectan e errores si e < d. Hamming(7,4) tiene d = 3: detecta hasta **2 errores**.

## Álgebra de Boole y circuitos combinatorios

*Notas 04 y 05 · 6 preguntas*

### Examen 29/07/2013 · Pregunta 2 (primera parte)
**Pregunta.** ¿Cuál es el propósito de usar los diagramas de Karnaugh en la construcción de circuitos?

**Respuesta (solución oficial).** Permiten expresar en forma **mínima** una función en **dos niveles** de compuertas. Se usan en la síntesis de circuitos justamente porque logran circuitos mínimos en dos niveles.

*La segunda parte (tabla de verdad de un circuito dado) es un ejercicio y no se incluye.*

### Examen 02/2014 · Pregunta 3
**Pregunta.** Describa las funciones de un multiplexor, un demultiplexor y un decodificador. Dibuje un demultiplexor de 1 entrada de control y un decodificador de dos entradas.

**Respuesta (solución oficial, con el dibujo descrito en ecuaciones).**
- **Multiplexor:** N entradas de control, 2^N entradas de datos y 1 salida. Presenta en la salida Y la entrada de datos seleccionada por el control. Sirve para repartir en el tiempo un canal principal entre subcanales (TDM, Time Division Multiplexing).
- **Demultiplexor:** hace lo inverso: 1 entrada de datos, N de control y 2^N salidas; la entrada se lleva a la salida seleccionada.
- **Decodificador:** N entradas y 2^N salidas; todas las salidas valen 0 salvo la que corresponde al número binario presente en la entrada.

Dibujos (el oficial es una figura): demux de 1 control, Y0 = D·S', Y1 = D·S (dos AND y un NOT). Decodificador 2 a 4: Y0 = A'B', Y1 = A'B, Y2 = AB', Y3 = AB (cuatro AND y dos NOT).

### Examen 07/2019 · Pregunta 2 a)
**Pregunta.** Explique para qué se utilizan los diagramas de Karnaugh en la construcción de circuitos.

**Respuesta (solución oficial).** Sirven para **minimizar** expresiones lógicas con un método sistemático. Al modelar un circuito con funciones lógicas, minimizarlas permite construir un circuito equivalente (mismas salidas ante las mismas entradas) con menos compuertas.

*La parte b) es una minimización concreta y no se incluye.*

### Examen 12/2022 · Pregunta 4 (repetida de 23/12/2011, Pregunta 1)
**Pregunta.** Partiendo de la expresión en suma de productos canónicos de una función booleana, explique por qué la compuerta NAND es un conjunto lógicamente completo. Justifique detalladamente.

**Respuesta (solución oficial).** Un conjunto es **lógicamente completo** si permite expresar cualquier función booleana. Toda función se puede escribir como suma de productos canónicos, que usa solo AND, OR y NOT; por lo tanto, alcanza con construir esos tres con NAND:
- **NOT:** a NAND a = NOT(a AND a) = NOT a.
- **AND:** NOT(a NAND b) = NOT(NOT(a AND b)) = a AND b, o sea (a NAND b) NAND (a NAND b).
- **OR:** por De Morgan, a OR b = NOT(NOT a AND NOT b) = (NOT a) NAND (NOT b) = (a NAND a) NAND (b NAND b).

### Examen 07/2023 · Pregunta 3
**Pregunta.** a) ¿Qué es el retardo de propagación de una compuerta? b) Explique cómo la cantidad de niveles de compuertas afecta al retardo del circuito y a la frecuencia de reloj que se puede usar.

**Respuesta (solución oficial).**
a) Es el tiempo entre que se presenta un valor en una entrada de la compuerta y esta responde con la salida correspondiente. Existe porque las compuertas no cambian su salida en forma instantánea.

b) Los retardos se **acumulan** a lo largo del circuito: cuantos más niveles recorre una entrada hasta llegar a la salida, mayor es el retardo total. Ese retardo **limita la frecuencia máxima de reloj**: el período tiene que ser lo bastante largo para que los valores correctos se propaguen por todos los circuitos combinatorios entre entradas y salidas.

### Examen 07/2025 · Pregunta 3
**Pregunta.** Construya las compuertas AND, OR y NOT únicamente con compuertas NAND.

**Respuesta (solución oficial, corregida).** Con # como NAND:
- **NOT:** a # a = ¬(a·a) = ¬a.
- **AND:** (a # b) # (a # b) = ¬(a # b) = ¬¬(a·b) = a·b.
- **OR:** (a # a) # (b # b) = ¬(¬a · ¬b) = a + b (De Morgan).

*Errata de la solución oficial:* el último paso del OR termina en "= a.b (idempotencia)"; el resultado correcto es **a + b**.

## Memorias ROM y RAM

*Notas 06 y 09 · 5 preguntas*

### Examen 17/02/2012 · Pregunta 2 a)
**Pregunta.** Indique la diferencia entre una memoria ROM y una RAM.

**Respuesta (solución oficial).** La diferencia principal es que la ROM (Read Only Memory) es una memoria de solo lectura, mientras que la RAM (Random Access Memory) permite tanto leer como escribir.

*La parte b) (implementar Hamming con ROM de 16 x 1) es un ejercicio de construcción y no se incluye.*

### Examen 12/2014 · Pregunta 1.1
**Pregunta.** Indique qué es y cuál es la función del chip select (CS) y el output enable (OE).

**Respuesta (solución oficial).**
- **Chip select (CS).** Si CS = 0, todas las salidas de la ROM están en 0, sin importar la dirección ni el contenido; si CS = 1, las salidas presentan el contenido de la posición direccionada. Permite ahorrar la estructura de AND que habría que poner a la salida de cada ROM cuando se combinan varias para elegir cuál aporta la salida.
- **Output enable (OE).** Habilita o no las salidas. Con OE = 0 la salida pasa al estado de alta impedancia (tercer estado), sea cual sea CS; con OE = 1 la salida está en 0 o 1. Esto permite unir salidas con un OR "cableado", sin compuertas.

*La parte 2 (construir una ROM de 32x8 con dos de 16x8) es un ejercicio y no se incluye.*

### Examen 03/2015 · Pregunta 4
**Pregunta.** ¿Con qué tipo de memoria está asociado el concepto de refresh? ¿Por qué es necesario?

**Respuesta (solución oficial).** Con la **DRAM** (RAM dinámica). Guarda cada bit como carga eléctrica, que se pierde con el tiempo por corrientes de fuga. El refresco consiste en leer toda la memoria periódicamente: como la lectura es destructiva, la propia circuitería reescribe el valor leído, de forma transparente para el sistema. Como la DRAM está organizada en forma matricial, alcanza con activar una fila (una línea de la matriz) por vez para refrescar todos sus bits.

*Nota:* la solución oficial dice "activar una columna"; en la Nota 09 el refresco se hace **por filas**. La idea es la misma: se refresca una línea entera de la matriz por cada acceso.

### Examen 12/2016 · Pregunta 2
**Pregunta.** ¿Qué es el circuito de refresco y por qué se debe usar en las memorias DRAM?

**Respuesta (solución oficial).** Las DRAM guardan cada bit como carga eléctrica en la capacitancia parásita de la juntura de sus transistores. Por eso la lectura es destructiva (el circuito de lectura reescribe el dato que lee) y la carga se pierde con el tiempo por corrientes de fuga. Hay que "recargar" periódicamente los bits: se logra leyendo toda la memoria cada cierto tiempo, y esa tarea la hace el **circuito de refresco**.

### Examen 12/2021 · Pregunta 3
**Pregunta.** Describa las memorias SRAM y DRAM. Señale al menos tres diferencias entre ambas.

**Respuesta (solución oficial).**
- **SRAM (Static RAM):** construida con un arreglo de flip-flops D. Típicamente tiene m entradas de dirección y n entradas/salidas de datos: 2^m palabras de n bits.
- **DRAM (Dynamic RAM):** aprovecha la capacidad parásita de los transistores para guardar una carga que representa el bit. Los bits se organizan en una matriz; para acceder se da la fila y la columna, de a una por vez, por las mismas entradas de dirección, con las señales de control **RAS** y **CAS**.

Diferencias:

| | SRAM | DRAM |
|---|---|---|
| Velocidad | más rápida | más lenta |
| Organización | arreglo de palabras de n bits | matriz de bits individuales |
| Retención | mantiene el dato mientras tenga energía | además necesita **refresh** periódico |
| Densidad | ~6 transistores por bit | ~1 transistor por bit (más densa) |
| Costo | más cara | más barata |

## Flip-flops, máquinas de estado y circuitos secuenciales

*Notas 07, 08, 10 y 11 · 4 preguntas*

### Examen 22/12/2012 · Pregunta 2
**Pregunta.** a) Enumere los dos tipos de máquinas de estado vistos en el curso. ¿Cuál es su diferencia fundamental? b) Enumere las etapas de la metodología de diseño de circuitos secuenciales como máquinas de estado.

**Respuesta (solución oficial).**
a) **Mealy** y **Moore**. En Mealy la salida depende del estado actual y de la entrada actual; en Moore depende solo del estado actual.

b) Etapas:
1. Modelar el sistema con un diagrama de estados.
2. Deducir la tabla de estados a partir del diagrama.
3. Elegir la codificación de estados, entradas y salidas.
4. Determinar el número de flip-flops.
5. Con la codificación, pasar de la tabla de estados a la tabla de transiciones y salidas.
6. Con la ecuación de los flip-flops, obtener las tablas de verdad de las salidas y de las entradas de los flip-flops.
7. Minimizar en dos niveles con Karnaugh.
8. Dibujar el circuito.

### Examen 12/2018 · Pregunta 2 a)
**Pregunta.** Presente la tabla de verdad de un flip-flop JK y de un flip-flop T.

**Respuesta (elaborada a partir de la Nota 07; la solución oficial es una figura que no se extrae del PDF).**

| J | K | Q(n+1) |
|---|---|---|
| 0 | 0 | Q(n) (mantiene) |
| 0 | 1 | 0 (reset) |
| 1 | 0 | 1 (set) |
| 1 | 1 | Q(n)' (invierte) |

| T | Q(n+1) |
|---|---|
| 0 | Q(n) |
| 1 | Q(n)' |

*La parte b) (FF T a partir de JK) se resuelve uniendo J = K = T; la misma idea aparece en el examen 12/2019, Pregunta 4.*

### Examen 07/2022 · Pregunta 2
**Pregunta.** Describa las entradas de un flip-flop D, indicando si son sincrónicas o asincrónicas. Explique las diferencias de funcionamiento entre un flip-flop D con control por nivel y uno con control por flanco.

**Respuesta (solución oficial).**

| Entrada | Tipo |
|---|---|
| D | sincrónica |
| Clock | sincrónica |
| Clear | asincrónica |
| Set | asincrónica |
| Clock Enable | sincrónica |

- **Por nivel:** mientras la señal de control está en 1, la salida sigue a D; mientras está en 0, mantiene el valor que tenía D justo antes de la transición de 1 a 0.
- **Por flanco:** la salida toma el valor que tiene D en el momento de la transición del reloj de 0 a 1 (flanco ascendente), y lo adopta inmediatamente después del flanco.

### Examen 02/2023 · Pregunta 2 a)
**Pregunta.** Dos máquinas de estados (figura del examen) modelan un dispensador de caramelos con un botón como entrada y una salida que libera caramelos. Desde el punto de vista del usuario, ¿cuál es la diferencia de funcionamiento?

**Respuesta (solución oficial).** La primera dispensa los caramelos **al apretar** el botón y la segunda **al soltarlo**.

*La parte b) (diseñar el circuito con flip-flops D) es un ejercicio de la metodología y no se incluye.*

## Von Neumann, organización de la CPU, RISC y CISC

*Notas 12, 13 y 14 · 25 preguntas*

### Examen 23/12/2011 · Pregunta 3
**Pregunta.** a) ¿Cuál es el registro que determina las acciones de la unidad de control? Especifique los pasos para decodificar y ejecutar una instrucción. b) Explique qué se entiende por control cableado y control microprogramado.

**Respuesta (solución oficial).**
a) El **registro de instrucción (IR, Instruction Register)**, que contiene la instrucción a ejecutar. **Decode:** identificar la instrucción por su código de operación y sus operandos. **Execute:** tomar los valores indicados por los operandos y realizar la operación del código de operación.

b) **Control cableado:** la unidad de control es una máquina secuencial en la que los pasos del ciclo de instrucción están codificados en compuertas lógicas. **Control microprogramado:** la unidad de control usa una memoria ROM donde se guarda el microprograma que lleva adelante el ciclo de instrucción; las líneas de control corresponden a líneas de salida de esa micromemoria.

### Examen 17/02/2012 · Pregunta 4 a)
**Pregunta.** Comente las diferencias entre microinstrucciones verticales y horizontales.

**Respuesta (solución oficial).** En las microinstrucciones **horizontales** el valor de las líneas de control de la unidad de control no está codificado (un bit por línea); en las **verticales** sí está codificado. Ejemplo en MIC-1: las líneas de la ALU están codificadas en 2 bits (vertical), mientras que RD y WR no (horizontal).

*La parte b) pedía escribir POP en MAL; en la clase 13 de 2026 el docente dijo que MAL no se evalúa, por eso se omite.*

### Examen 23/07/2012 · Pregunta 1
**Pregunta.** Describa los componentes esenciales de la arquitectura Von Neumann y los elementos internos de la CPU. ¿Cuál es la diferencia principal de las arquitecturas RISC respecto a las CISC? Enumere otras dos características que permitan diferenciar dos computadoras Von Neumann.

**Respuesta (solución oficial).**
- **Componentes Von Neumann:** memoria (la misma para instrucciones y datos), CPU, E/S y el bus que las interconecta.
- **Dentro de la CPU:** ALU, unidad de control, banco de registros y el bus interno.
- **RISC vs CISC:** RISC define un set **reducido** de instrucciones de fácil decodificación y ejecución; su objetivo de diseño es ejecutar una instrucción por ciclo de máquina.
- **Otras características que diferencian máquinas Von Neumann:** el set de instrucciones y su formato, los modos de direccionamiento, la cantidad de registros y su organización.

### Examen 23/12/2013 · Pregunta 3
**Pregunta.** Explique la diferencia entre arquitectura y organización de una computadora. Describa tres elementos que permitan diferenciar dos arquitecturas Von Neumann.

**Respuesta (solución oficial).**
- **Arquitectura:** el conjunto de recursos visibles para el programador (set de instrucciones, set de registros, mecanismo de interrupciones…).
- **Organización:** la forma en que se implementa en hardware una arquitectura.
- Tres elementos que diferencian arquitecturas Von Neumann: el **set de instrucciones**, el **set de registros** y el **mecanismo de interrupciones** (también sirven formato de instrucción, modos de direccionamiento y manejo de E/S; ver 12/2025, Pregunta 3).

### Examen 02/2014 · Pregunta 4
**Pregunta.** ¿Cuáles son las tres partes fundamentales de una CPU vistas en el curso? ¿Qué función tiene cada una?

**Respuesta (solución oficial).**
- **ALU:** circuito combinatorio que implementa operaciones aritméticas (suma, resta…) y lógicas (AND, OR, XOR…).
- **Unidad de control:** circuito secuencial que genera las señales que controlan el resto de la CPU; realiza el ciclo de instrucción.
- **Banco de registros:** conjunto de registros con distintas funciones; algunos son programables y funcionan como posiciones de memoria más rápidas, otros mantienen el estado de la CPU.

### Examen 07/2014 · Pregunta 3
**Pregunta.** ¿Qué son los registros visibles, parcialmente visibles e internos de una CPU? Clasifique IP, AX, IR y SP del 8086.

**Respuesta (solución oficial).**
- **Visibles (programables):** el programador los manipula directamente en las instrucciones.
- **Parcialmente visibles:** participan de forma indirecta en las instrucciones, sin ser referenciados explícitamente.
- **Internos (invisibles):** los usa la unidad de control para ejecutar las instrucciones.

Clasificación: **IP** parcialmente visible, **AX** visible, **IR** interno, **SP** parcialmente visible.

### Examen 12/2014 · Pregunta 3
**Pregunta.** 1. Enumere y describa los componentes de la arquitectura de Von Neumann. 2. Enumere y describa las etapas del ciclo de instrucción.

**Respuesta (solución oficial).**
1. **CPU:** ejecuta los programas. **Memoria:** guarda el programa (instrucciones ordenadas) y los datos (operandos y resultados). **Entrada/Salida:** comunica la computadora con el exterior (usuarios y otras computadoras).
2. Ciclo de instrucción típico, 5 pasos:
   - **Fetch:** leer de memoria la próxima instrucción.
   - **Decode:** analizar el código para saber qué operación, con qué operandos y dónde guardar el resultado.
   - **Read:** acceder a memoria para traer los operandos.
   - **Execute:** la ALU opera sobre los operandos.
   - **Write:** escribir el resultado en el destino.

### Examen 03/2015 · Pregunta 2
**Pregunta.** Indique dos diferencias entre CPUs construidas con lógica cableada y microprogramada. ¿Cuál se usa más en RISC? ¿Y en CISC? Justifique.

**Respuesta (solución oficial).**
- **Velocidad:** la lógica cableada ejecuta más rápido (minimiza los ciclos de reloj por instrucción); la microprogramada suele requerir más pasos y más ciclos (en MIC-1 la decodificación es secuencial).
- **Flexibilidad:** la microprogramada es mucho más fácil de modificar: cambiar el set de instrucciones es cambiar el contenido de la ROM del microprograma; en la cableada hay que rediseñar el circuito casi desde cero.
- **RISC → cableada**, porque la velocidad encaja con su filosofía de instrucciones simples y rápidas.
- **CISC → microprogramada**, porque con instrucciones complejas es más práctico implementarlas con un autómata sencillo que ejecuta un microprograma.

### Examen 07/2015 · Pregunta 1
**Pregunta.** Defina CPU y describa los elementos básicos que la componen en la arquitectura de Von Neumann. ¿Es un circuito secuencial o combinatorio? Justifique.

**Respuesta (solución oficial).** La CPU (unidad central de procesamiento) ejecuta las instrucciones en una máquina de Von Neumann. Contiene:
- **ALU:** circuito combinatorio que realiza las operaciones.
- **Banco de registros:** memoria de acceso rápido.
- **Unidad de control:** circuito secuencial que lleva adelante el ciclo de instrucción.

Es un circuito **secuencial**: sus salidas dependen no solo de las entradas actuales sino también de las anteriores. Por ejemplo, lo que hace la computadora depende de varias instrucciones leídas antes de memoria.

### Examen 07/2016 · Pregunta 2
**Pregunta.** Explique los modos de direccionamiento inmediato, directo a registro y directo a memoria.

**Respuesta (solución oficial).**
- **Inmediato:** el operando está dentro de la propia instrucción.
- **Directo a registro:** el operando está en un registro, cuyo número está codificado en la instrucción.
- **Directo a memoria:** el operando está en memoria principal y su dirección está en la instrucción.

### Examen 02/2017 · Pregunta 3
**Pregunta.** Enumere las entradas de la unidad de control y describa la función que debe llevar adelante.

**Respuesta (solución oficial).** Entradas: los bits del **registro de instrucción (IR)**, donde queda la instrucción leída de memoria, y las **banderas** (bits del registro de FLAGS o processor status). Por ser un circuito secuencial también tiene entradas de **reloj** y **reset**. Su función es llevar a cabo el **ciclo de instrucción**, el conjunto de pasos necesarios para ejecutar cada instrucción.

### Examen 07/2017 · Pregunta 3
**Pregunta.** ¿Qué es un banco de registros? ¿Es un elemento esencial en la propuesta de Von Neumann? Justifique.

**Respuesta (solución oficial).** Un registro es una unidad de memoria formada por flip-flops; el banco de registros es el conjunto de registros dentro de la CPU. **No es esencial** en la arquitectura de Von Neumann: es un recurso tecnológico que mejora el desempeño acercando memoria rápida a la unidad de control. Para las operaciones son posiciones de memoria que guardan datos igual que la memoria "común"; solo se distinguen por la forma de direccionarlas.

### Examen 02/2018 · Pregunta 2
**Pregunta.** Describa las entradas y salidas típicas de una ALU. ¿Es un circuito secuencial o combinatorio? Justifique.

**Respuesta (solución oficial).**
- **Entradas:** dos operandos de N bits (N = tamaño de los registros) y las líneas de selección de operación (tantos bits como requiera la cantidad de operaciones).
- **Salidas:** el resultado y las banderas calculadas (C, N, V, Z…).

Es **combinatoria**: la salida depende solo de las entradas actuales (por ejemplo, el sumador está hecho con compuertas). En la arquitectura de Von Neumann la ALU hace operaciones básicas en forma combinatoria; las operaciones complejas se arman como secuencias de operaciones de la ALU bajo el control de la unidad de control, que es secuencial.

### Examen 07/2019 · Pregunta 1
**Pregunta.** Explique las dos filosofías de diseño para la unidad de control y sus principales diferencias.

**Respuesta (solución oficial).**
- **Lógica cableada:** la unidad de control es un circuito secuencial diseñado a partir de un diagrama de estados que contempla todos los estados posibles según las instrucciones y sus variantes. Salidas: todas las señales de control; entradas: los bits del código de instrucción. Da la **mejor velocidad**, pero es **poco flexible**: cambiar el set de instrucciones obliga a rehacer el diagrama de estados y todo el circuito.
- **Lógica microprogramada:** la unidad de control es un autómata más sencillo que ejecuta, para cada instrucción, un **microprograma** (secuencia de microinstrucciones guardada en una ROM interna). Es **más lenta**, porque cada microinstrucción se lee de la ROM, pero modificar el set de instrucciones es **mucho más simple**: basta cambiar el contenido de la ROM.

### Examen 02/2022 · Pregunta 2
**Pregunta.** Arquitectura Von Neumann de 16 bits, registros de 16 bits y formato de instrucción CÓDIGO DE OPERACIÓN (5 bits) | REGISTRO (3 bits) | DIRECCIÓN (8 bits). a) ¿Cuántos registros puede tener como máximo? b) ¿Cuál es el máximo espacio direccionable con direccionamiento directo? c) ¿Y con direccionamiento indirecto por memoria? Fundamente.

**Respuesta (solución oficial).**
a) El campo de registro tiene 3 bits: **2^3 = 8 registros**.

b) En directo la dirección está en la instrucción, en 8 bits: **2^8 = 256 posiciones** (0 a 255).

c) En indirecto por memoria la instrucción contiene la dirección de la palabra donde está la dirección del dato. Las palabras de memoria son de 16 bits, así que se alcanzan **2^16 = 65536 posiciones** (0 a 65535).

### Examen 02/2023 · Pregunta 3
**Pregunta.** ¿Cuál es la diferencia entre los modos de direccionamiento directo e indirecto? ¿Cuántos accesos a memoria requiere cada uno, y sus variantes, para obtener un operando?

**Respuesta (solución oficial).** En el **directo** la instrucción contiene la dirección (o ubicación) del operando; en el **indirecto** contiene la dirección del lugar donde está la dirección del operando.

| Modo | Dónde está el operando | Accesos a memoria |
|---|---|---|
| Directo a registro | en un registro indicado en la instrucción | 0 |
| Directo a memoria | en memoria, en la dirección indicada en la instrucción | 1 |
| Indirecto por registro | en memoria, en la dirección guardada en un registro | 1 |
| Indirecto por memoria | en memoria, en la dirección guardada en otra posición de memoria | 2 |

### Examen 02/2023 · Pregunta 4
**Pregunta.** Describa el ciclo de instrucción. Indique las acciones de la unidad de control en la etapa de Read.

**Respuesta (solución oficial).** El ciclo de instrucción es la secuencia de acciones que realiza la CPU (la unidad de control) para ejecutar una instrucción del programa almacenado en memoria. Tiene 5 pasos típicos: **Fetch** (leer la próxima instrucción), **Decode** (analizar el código: operación, operandos, destino), **Read** (traer los operandos de memoria), **Execute** (la ALU opera) y **Write** (escribir el resultado en el destino).

En **Read** la unidad de control genera las señales de lectura de memoria:
1. Pone la dirección del operando en el bus de direcciones (por ejemplo, cargando el MAR).
2. Pone en el bus de control la señal de lectura.
3. Carga el operando que llega por el bus de datos (por ejemplo, en el MBR) para poder usarlo.

### Examen 07/2023 · Pregunta 1
**Pregunta.** Un procesador tiene instrucciones de largo fijo de 32 bits y 256 KB de memoria direccionable de a byte. Todas las instrucciones tienen: código de operación, un campo de modo (uno de 7 modos), un campo de registro (uno de 60 registros) y una dirección de memoria. Especifique el formato que maximiza la cantidad de códigos de operación.

**Respuesta (solución oficial).** Modo: 3 bits (7 ≤ 2^3). Registro: 6 bits (60 ≤ 2^6 = 64). Dirección: 18 bits (256 KB = 2^18). Quedan 32 − 3 − 6 − 18 = **5 bits de opcode**: como máximo **32 códigos de operación**.

| opcode (5) | modo (3) | registro (6) | dirección (18) |
|---|---|---|---|

### Examen 07/2023 · Pregunta 2
**Pregunta.** a) Nombre los tres componentes principales de una CPU. b) Describa la ALU: entradas y salidas típicas, qué tipo de circuito es y cuatro operaciones habituales.

**Respuesta (solución oficial).**
a) **Unidad de control**, **banco de registros** y **ALU** (unidad aritmético-lógica).

b) La ALU es un conjunto de circuitos, típicamente **combinatorios**, que implementan operaciones: suma y resta (en complemento a 2), lógicas bit a bit (AND, OR, XOR, NOT) y desplazamientos (shift). Las ALU más avanzadas multiplican y dividen, pero eso se implementa como una máquina secuencial que ejecuta un algoritmo.
- **Entradas:** operandos a y b (N bits) y el código de la operación.
- **Salidas:** el resultado (N bits) y las banderas de condición, por ejemplo cero (Z), negativo (N), overflow (V) y paridad (P).

### Examen 12/2023 · Pregunta 4
**Pregunta.** Explique qué tipo de circuito es la unidad de control y qué acciones realiza. Describa los estilos de diseño de unidad de control vistos en el curso.

**Respuesta (solución oficial).** La unidad de control es una **máquina secuencial**. Realiza el **ciclo de instrucción**: un conjunto ordenado de acciones para ejecutar cada instrucción, aplicando la operación a los operandos y guardando el resultado donde corresponde. Estilos:
- **Control cableado:** se diseña como circuito secuencial, por ejemplo con la metodología de máquinas de estado.
- **Microprogramación:** una máquina secuencial más simple ejecuta microprogramas que contienen la secuencia de valores de las señales internas de control de la CPU para cada instrucción.

### Examen 07/2024 · Pregunta 2
**Pregunta.** a) Describa las etapas del ciclo de instrucción clásico visto en el curso, con las actividades de cada una. b) ¿Qué condiciones deberían cumplirse para implementarlo en un pipeline con la máxima eficiencia?

**Respuesta (solución oficial).**
a) Cinco etapas:
- **Fetch:** lee de memoria la próxima instrucción usando la dirección del IP, la deja en un registro interno y típicamente actualiza IP para que apunte a la siguiente.
- **Decode:** analiza el código binario según el formato de instrucción: operación, operandos y sus modos de direccionamiento.
- **Read:** si hay operandos en memoria, los lee (puede no hacerse si todos están en registros).
- **Execute:** realiza la operación, típicamente con la ALU.
- **Write:** si el destino está en memoria, escribe el resultado.

b) Para un pipeline a máxima eficiencia:
- las cinco etapas deberían **durar lo mismo** (igual cantidad de ciclos de reloj);
- deberían ser **independientes** entre sí: que dos etapas no necesiten el mismo hardware, que no se necesite un resultado anterior aún no escrito, que el fetch no dependa de decodificar para saber el largo de la instrucción, etc.

### Examen 07/2024 · Pregunta 4
**Pregunta.** Explique en qué se diferencia un registro visible de uno parcialmente visible. Dé un ejemplo de cada uno en x86. Justifique.

**Respuesta (solución oficial).** Los **visibles** los usa directamente el programador en las instrucciones; los **parcialmente visibles** pueden ser alterados de forma indirecta por las instrucciones, pero no se referencian explícitamente. En x86: **AX** es visible (propósito general); **FLAGS** es parcialmente visible (se modifica, por ejemplo, tras una instrucción aritmética o lógica).

### Examen 12/2024 · Pregunta 1
**Pregunta.** Describa cada etapa del ciclo de instrucción e indique en qué etapas intervienen los registros visibles y con qué fin.

**Respuesta (solución oficial).** Etapas: **Fetch** (leer la próxima instrucción de memoria), **Decode** (determinar operación, operandos y destino), **Read** (traer los operandos), **Execute** (la ALU opera) y **Write** (escribir el resultado en el destino).

Los registros visibles intervienen en **Read**, cuando los operandos están en registros (se leen), y en **Write**, cuando el destino es un registro (se escribe). Si se considera que Read y Write solo existen cuando hay operandos o destino en memoria, entonces los registros visibles participan en **Execute**.

### Examen 02/2025 · Pregunta 3
**Pregunta.** Mencione tres diferencias entre CISC y RISC. Compare ambas filosofías en cantidad de instrucciones de un mismo programa.

**Respuesta (solución oficial).**

| Aspecto | CISC | RISC |
|---|---|---|
| Set de instrucciones | mucho más amplio | reducido |
| Formato de instrucción | largo variable | largo fijo |
| Set de registros | registros con propósitos específicos | registros uniformes, "sin personalidad", y muchas veces más |

Un mismo programa en **CISC suele necesitar menos instrucciones**, porque son más complejas y hacen varias operaciones a la vez; en **RISC suele necesitar más**, porque son simples. Ejemplo: una CISC tiene instrucción de multiplicación y en una RISC podría no existir, y habría que armarla con varias instrucciones simples.

*Repetida casi igual en el parcial de 2018, Pregunta 1 ("compare CISC y RISC en tres elementos que caracterizan una arquitectura Von Neumann"), con la misma respuesta oficial.*

### Examen 12/2025 · Pregunta 3
**Pregunta.** a) Describa tres elementos que permiten caracterizar una arquitectura Von Neumann. b) Mencione la diferencia fundamental entre las arquitecturas Von Neumann y Harvard.

**Respuesta (solución oficial).**
a) Elementos (alcanza con tres):
- **Set de instrucciones:** cuántas hay y qué tan complejas son las operaciones implementadas en hardware.
- **Formato de instrucción:** cómo se codifican.
- **Set de registros:** cuántos registros tiene el programador y qué función cumplen.
- **Modos de direccionamiento:** formas de obtener la dirección de los operandos o del resultado.
- **Manejo de la E/S:** cómo se comunica con los periféricos.
- **Manejo de interrupciones:** cómo se invocan, priorizan y configuran.

b) **Harvard** separa la memoria principal en una memoria de **datos** y otra de **instrucciones**; en **Von Neumann** ambos están en una **única memoria**.

## Intel 8086

*Notas 8086 · 11 preguntas*

### Examen 23/07/2012 · Pregunta 2
**Pregunta.** Los procesadores Intel 8086 tienen registros de segmento. ¿Qué son? ¿Qué ventaja otorgan? ¿Cuál es la dirección física de ES:BX si BX = 0x0026 y ES = 0x0010?

**Respuesta (solución oficial).** Son registros que se usan para generar las direcciones de memoria en cada acceso. Permiten direccionar más de los 64 KB que alcanzan los registros de 16 bits: la dirección se forma con un segmento y un desplazamiento dentro de él, y da direcciones de 20 bits (1 MB).

Dirección física = ES × 16 + BX = 0x0010 × 0x10 + 0x0026 = **0x00126**.

### Examen 29/07/2013 · Pregunta 1
**Pregunta.** En [DS:BX] está guardado el entero 23, con DS = 0x3010 y BX = 0xAA22. a) ¿En qué dirección física está? b) ¿Qué valor de ES hace que [ES:0x12] apunte al mismo entero? c) Explique por qué ningún valor de ES logra que [ES:0x4] coincida con esa dirección.

**Respuesta (solución oficial).**
a) Segmento × 16 (shift de 4 a la izquierda) + desplazamiento: 0x30100 + 0xAA22 = **0x3AB22**.

b) ES × 16 + 0x12 = 0x3AB22, así que **ES = 0x3AB1**.

c) Los últimos 4 bits de la dirección física solo dependen del desplazamiento (el segmento × 16 termina en 0). 0x3AB22 termina en 2 y el desplazamiento 0x4 termina en 4: ningún ES sirve. En general, no hay forma de generar 0x3AB22 con un desplazamiento que no termine en 2.

### Examen 29/07/2013 · Pregunta 4
**Pregunta.** Describa el propósito de los registros IP y FLAGS. ¿El registro FLAGS es visible, parcialmente visible u oculto? Justifique.

**Respuesta (solución oficial).**
- **IP:** guarda la dirección de la instrucción que se está ejecutando (o de la siguiente, según la arquitectura; en el 8086, la siguiente).
- **FLAGS:** guarda el estado del procesador y las banderas del último resultado de las operaciones aritmético-lógicas.

FLAGS es **parcialmente visible**: las instrucciones lo modifican y lo consultan (por ejemplo, los saltos condicionales) sin nombrarlo explícitamente.

### Examen 12/2014 · Pregunta 4
**Pregunta.** En ES:[DI] está guardado el entero −15, con ES = 0x1030 y DI = 0x22AA. a) ¿En qué dirección física está? b) ¿Qué valor debe tener DS para que DS:[0x1A] apunte al mismo entero? c) Explique por qué ningún valor de DS logra que DS:[0x5] coincida con esa dirección.

**Respuesta (solución oficial).**
a) 0x1030 × 16 + 0x22AA = 0x10300 + 0x22AA = **0x125AA**.

b) DS × 16 + 0x1A = 0x125AA, así que DS × 16 = 0x12590 y **DS = 0x1259**.

c) DS × 16 siempre termina en 0 en hexadecimal (los segmentos empiezan en múltiplos de 16, los "párrafos"). La dirección 0x125AA está en la posición 0xA dentro de su párrafo y DS:[0x5] siempre cae en la posición 5 del párrafo: el último dígito hexadecimal de la dirección física es el del desplazamiento, A ≠ 5.

### Examen 02/2016 · Pregunta 2
**Pregunta.** Indique cómo se forman las direcciones en el Intel 8086. ¿Qué valores deben tener los registros de segmento para que los segmentos sean consecutivos (sin solaparse) y empiecen después del vector de interrupciones?

**Respuesta (solución oficial).** Las direcciones son segmentadas: **dirección física = segmento × 16 + desplazamiento**, que da 20 bits a partir de registros de 16.

El vector de interrupciones ocupa 256 entradas × 4 bytes = 1 KB desde la dirección 0, así que el primer segmento empieza en 0x00400. Cada segmento ocupa 64 KB, así que el siguiente empieza en 0x10400, y así sucesivamente. Dividiendo entre 16:
CS = 0x0040, DS = 0x1040, ES = 0x2040, SS = 0x3040.

### Examen 02/2017 · Pregunta 2
**Pregunta.** Para la instrucción 8086 `ADD AL, BL`, dé parejas de valores de AL y BL que produzcan las cuatro combinaciones posibles de Carry y Overflow.

**Respuesta (solución oficial).**

| AL | BL | Carry | Overflow | Por qué |
|---|---|---|---|---|
| 0x00 | 0x00 | 0 | 0 | 0 + 0 |
| 0xFF | 0x01 | 1 | 0 | sin signo desborda (255 + 1); con signo −1 + 1 = 0 |
| 0x40 | 0x40 | 0 | 1 | con signo 64 + 64 = 128 no entra en 8 bits |
| 0x80 | 0x80 | 1 | 1 | −128 + (−128) desborda con y sin signo |

Carry indica desborde **sin signo** (acarreo del bit 7); Overflow indica desborde **con signo** (dos operandos del mismo signo dan resultado de signo opuesto).

### Examen 02/2018 · Pregunta 1
**Pregunta.** Describa el modelo de direccionamiento de memoria del 8086. En particular, indique cómo se calcula una dirección.

**Respuesta (solución oficial).** El modelo es **segmentado**: la memoria se ve como segmentos de 64 KB asociados a registros de segmento de 16 bits, y en cada momento solo se direcciona dentro de esos segmentos. Los registros de segmento son **CS** (code), **DS** (data), **SS** (stack) y **ES** (extra). La dirección física se forma con un segmento y un desplazamiento de 16 bits:

dirección física = segmento × 16 + desplazamiento (20 bits, hasta 1 MB).

### Examen 07/2018 · Pregunta 2
**Pregunta.** Describa el set de registros de la arquitectura 8086.

**Respuesta (solución oficial).** Todos los registros son de 16 bits:
- **Propósito general:** AX, BX, CX, DX, SI, DI, SP, BP. AX, BX, CX y DX se pueden usar como pares de 8 bits (AH/AL, BH/BL, CH/CL, DH/DL). BX, BP, SI y DI sirven para direccionamiento indirecto a memoria. SP, junto con SS, apunta al tope de la pila (SS:SP).
- **De segmento:** CS, DS, ES, SS.
- **FLAGS:** banderas aritméticas (carry, overflow, signo, cero, semiacarreo…) y de estado de la CPU (habilitación de interrupciones, modo de depuración…).
- **IP:** puntero de instrucción.

(La solución oficial dice "ZZ registros"; son 14: 8 generales, 4 de segmento, FLAGS e IP.)

### Examen 02/2019 · Pregunta 4
**Pregunta.** a) ¿En qué consiste el direccionamiento segmentado del 8086? b) Presente tres formas de lograr la dirección 0xFEDE en modo segmentado.

**Respuesta (solución oficial).**
a) La dirección de 20 bits (el 8086 direcciona 1 MB) se construye con dos valores de 16 bits, el ancho de palabra: **segmento** y **desplazamiento**. Dirección = segmento × 16 + desplazamiento.

b) 0x0FED:0x000E, 0x0FE0:0x00DE, 0x0F00:0x0EDE (hay muchas más).

### Examen 02/2020 · Pregunta 2
**Pregunta.** a) Indique qué modos de direccionamiento soporta el 8086. b) Identifique los modos de los operandos en: `MOV AX,[1234]`, `ADD AX,1`, `SUB BX,AX`, `MOV ES:[BX],DX`, `CMP DX,[SI+0x400]`.

**Respuesta (solución oficial).**
a) Inmediato, directo a registro, directo a memoria, indirecto por registro e indizado (indirecto por registro combinado con un desplazamiento directo).

b)

| Instrucción | Destino | Fuente |
|---|---|---|
| `MOV AX, [1234]` | directo a registro | directo a memoria |
| `ADD AX, 1` | directo a registro | inmediato |
| `SUB BX, AX` | directo a registro | directo a registro |
| `MOV ES:[BX], DX` | indirecto por registro | directo a registro |
| `CMP DX, [SI+0x400]` | directo a registro | indizado |

### Examen 07/2025 · Pregunta 1
**Pregunta.** a) Explique el concepto de memoria segmentada en 8086. b) Presente 3 formas de lograr la dirección 0x12345. c) Mencione una desventaja.

**Respuesta (solución oficial).**
a) Las direcciones físicas, de 20 bits, se construyen con un **segmento** y un **desplazamiento** de 16 bits cada uno: dirección física = segmento × 16 + desplazamiento.

b) 0x1234:0x0005, 0x1230:0x0045, 0x1200:0x0345.

c) Distintas direcciones segmentadas pueden acceder a la **misma dirección física** (como en b), lo que puede corromper datos por errores de programación. Un esquema de direcciones planas no tiene ese problema.

## Entrada/salida e interrupciones

*Notas 15 y 16 · 6 preguntas*

### Examen 23/12/2011 · Pregunta 2
**Pregunta.** Describa los pasos que debe seguir un procesador para atender interrupciones (ciclo de interrupciones).

**Respuesta (solución oficial; la cátedra aclara que es la mínima aceptable).**
1. Termina de ejecutar la instrucción actual.
2. Salva en memoria (en el stack) la dirección de la siguiente instrucción a ejecutar (y el estado: en el 8086, FLAGS).
3. Identifica el dispositivo que pidió la interrupción.
4. Obtiene la dirección de la rutina que atiende esa interrupción.
5. Enmascara las interrupciones.
6. Pasa a ejecutar la rutina de atención.

### Examen 29/07/2013 · Pregunta 3
**Pregunta.** Explique el propósito del vector de interrupciones.

**Respuesta (solución oficial).** Es una estructura de datos que asocia los códigos (identificadores) de las interrupciones del sistema con las direcciones de sus rutinas de atención. Al recibir una interrupción, el procesador consulta el vector para saber dónde empieza el código a ejecutar.

*Complemento (Nota 16 y notas 8086):* en el 8086 ocupa la memoria desde la dirección 0: 256 entradas de 4 bytes (desplazamiento y segmento); la entrada del identificador n está en n × 4.

### Examen 03/2015 · Pregunta 1 (repetida en 12/2017, Pregunta 1)
**Pregunta.** Describa el mecanismo de atención a interrupciones en un 8086 que dispone de controlador de interrupciones.

**Respuesta (solución oficial).** Al recibir un pedido de interrupción, y si las interrupciones están habilitadas, el 8086:
1. Termina la instrucción en curso (chequea el pedido al final de cada ciclo de instrucción, antes del siguiente).
2. Activa INTA y lee del bus de datos el **identificador** de la interrupción que le entrega el controlador.
3. Guarda en el stack **FLAGS, CS e IP** (estado y dirección de retorno).
4. Enmascara las interrupciones (IF = 0).
5. Usa el identificador como índice en el **vector de interrupciones**: lee las direcciones id × 4 (desplazamiento) e id × 4 + 2 (segmento) de la rutina de servicio.
6. Hace un salto far a esa dirección.

### Examen 07/2019 · Pregunta 3
**Pregunta.** Explique cómo se comunica la CPU con los controladores de E/S y describa los dos tipos de arquitectura de E/S según la forma de acceso desde la CPU.

**Respuesta (solución oficial).** La CPU se comunica con los controladores a través de posiciones especiales (registros) de esos dispositivos que la CPU puede acceder. Dos arquitecturas:
1. **E/S separada (aislada):** la CPU tiene un espacio de direcciones reservado para E/S, que se accede con instrucciones especiales (`IN`, `OUT`). Ejemplo: la familia Intel.
2. **E/S mapeada en memoria:** los controladores se acceden como posiciones normales de memoria, con cualquier instrucción que acceda a memoria. Ejemplo: SPARC y otros diseños RISC.

### Examen 12/2023 · Pregunta 2
**Pregunta.** Para un 8086 con controlador de interrupciones, describa la secuencia de eventos en la atención de una solicitud de interrupción generada por un controlador de E/S.

**Respuesta (solución oficial).**
1. El controlador de E/S envía la solicitud al controlador de interrupciones por una de sus entradas **IRQ**; este pide interrupción a la CPU por la señal **INT**.
2. La CPU consulta si hay pedido **al final del ciclo de instrucción**, después de Write y antes del siguiente Fetch.
3. Guarda en el stack la dirección de retorno (**IP** y **CS**) y el registro de **FLAGS**.
4. Identifica al periférico: pone en 1 la salida **INTA** y el controlador coloca en el bus de datos el identificador (ID_INT, 8 bits).
5. Obtiene la dirección de la rutina de servicio del **vector de interrupciones**, en formato segmentado: desplazamiento en ID_INT × 4 y segmento en ID_INT × 4 + 2.
6. Enmascara las interrupciones.
7. Hace un jump far al inicio de la rutina de atención.

### Examen 02/2024 · Pregunta 4
**Pregunta.** Describa el problema potencial que aparece cuando se conectan varias señales de solicitud de interrupción de controladores de E/S a una misma entrada de pedido de la CPU que detecta **por flanco**.

**Respuesta (solución oficial).** Con varios controladores conectados "en paralelo" (OR cableado) a una entrada por flanco, **hay pedidos que no se detectan** y, si la rutina de atención no tiene una estrategia adecuada, se puede **bloquear** la detección.
- El primer controlador sube su pedido de 0 a 1; si nadie más pedía, hay flanco y la CPU lo detecta.
- Si un segundo controlador sube su pedido antes de que el primero sea atendido y baje el suyo, la salida del OR ya estaba en 1: **no hay flanco** y para la CPU el segundo pedido no existe.
- Si la rutina termina apenas atiende al primero, el segundo mantiene la entrada en 1 y no se generan más flancos: queda bloqueada la detección de todo pedido nuevo.

(La estrategia habitual es que la rutina atienda, antes de salir, a todos los controladores que tengan pedido pendiente.)

## Pipeline

*Nota 18 · 11 preguntas*

### Examen 23/12/2011 · Pregunta 4
**Pregunta.** Enumere y describa los tipos de hazards que pueden aparecer al aplicar pipelining. Muestre un ejemplo de cada tipo.

**Respuesta (solución oficial).**
- **Estructural:** las unidades funcionales de la CPU no alcanzan para hacer las tareas en paralelo. Ejemplo: con un único bus de memoria no se puede hacer el FETCH de una instrucción y escribir un dato en memoria al mismo tiempo.
- **De control:** se altera el flujo de ejecución y las instrucciones que estaban en el pipeline no son las que siguen; hay que descartarlas. Ejemplo:

```
R1 = R2 + R3   IF DE EX ME WB
JMP TAG           IF DE EX ME WB
R9 = R8 + R7         IF DE EX XX        (se descarta)
TAG: R4 = R6 + R5          XX IF DE EX ME WB
```

- **De datos:** dos instrucciones cercanas usan el mismo dato y una debe esperar a la otra, deteniendo el pipeline. Ejemplo:

```
R1 = R2 + R3   IF DE EX ME WB
R4 = R1 + R5      IF .. .. .. DE EX ME WB   (espera a que R1 se escriba)
```

### Examen 23/07/2012 · Pregunta 3
**Pregunta.** Un pipeline permite mejorar el desempeño de un procesador. ¿Cuál es el fundamento? ¿Qué problemas perjudican el rendimiento en un procesador con pipeline y por qué? Presente un caso que lo ilustre.

**Respuesta (solución oficial).**
- **Fundamento:** la línea de montaje. Las unidades funcionales trabajan en paralelo sobre instrucciones distintas, minimizando el tiempo ocioso. Un conjunto de instrucciones termina en menos tiempo que la suma de los tiempos individuales.
- **Problemas:** los **hazards** (riesgos), que impiden adelantar la ejecución de las instrucciones siguientes.
- **Caso:** hazard de datos. Una instrucción depende del resultado de la anterior y no puede avanzar hasta que esa termine (por ejemplo `ADD $1,$2,$3` seguida de `SUB $4,$1,$5`).

### Examen 23/12/2013 · Pregunta 4
**Pregunta.** Explique el propósito de usar un predictor de saltos en un procesador con pipeline. ¿Qué es una tabla de historia de saltos (BHT) y cómo funciona?

**Respuesta (solución oficial).** El predictor mitiga el impacto de las **dependencias de control**: ante un salto intenta adivinar su resultado y, si acierta, el pipeline se vacía menos veces.

La **BHT (Branch History Table)** es una estructura dentro del procesador que guarda el resultado de una serie de saltos evaluados recientemente. Al encontrar un salto se accede a la tabla según la **dirección del salto** y se obtiene la predicción; después se **actualiza** la entrada con el resultado real.

### Examen 07/2014 · Pregunta 1
**Pregunta.** ¿Qué es un hazard estructural? Ejemplifique y proponga dos posibles soluciones.

**Respuesta (solución oficial).** Ocurre cuando dos o más etapas del pipeline intentan usar el mismo recurso al mismo tiempo. Ejemplo: la etapa de fetch de instrucción y la de acceso a operandos quieren usar la memoria a la vez. Soluciones:
- **Esperar:** detectar el hazard y detener una de las etapas.
- **Agregar hardware:** por ejemplo, otro puerto de memoria o memorias separadas de instrucciones y datos.
- **Diseñar el set de instrucciones** para que no se produzca.

### Examen 03/2015 · Pregunta 3
**Pregunta.** ¿Qué son los hazards de control? Explique por qué la predicción de saltos ayuda a mitigarlos.

**Respuesta (solución oficial).** Aparecen cuando el pipeline descubre que las instrucciones que venía procesando no corresponden a la secuencia lógica del programa, por culpa de un salto: en las primeras etapas todavía no se sabe si el salto se toma (y al principio ni siquiera que la instrucción es un salto). Las instrucciones cargadas por error deben descartarse, vaciando el pipeline y perdiendo rendimiento.

La **predicción de saltos** decide qué rama seguir en una etapa anterior a la ejecución real del salto. Así disminuyen las instrucciones que hay que descartar; en el peor caso (predicción errada) el resultado es igual a no predecir.

### Examen 12/2015 · Pregunta 4
**Pregunta.** Describa la técnica de salto retardado e indique cuál es su objetivo.

**Respuesta (solución oficial).** Es una técnica para evitar hazards de control: la instrucción que sigue al salto (el *delay slot*) se ejecuta **siempre**, se tome o no el salto. El compilador o programador coloca ahí una instrucción útil o, si no encuentra ninguna, un NOP. Objetivo: que tomar el salto no tenga penalización. Es común en procesadores RISC.

### Examen 02/2017 · Pregunta 4
**Pregunta.** Describa los riesgos que presenta usar una unidad de control con pipeline. Dé un ejemplo de cada uno y una posible solución para uno de ellos.

**Respuesta (solución oficial).** Los riesgos (hazards) son estructurales, de datos y de control.
- **Estructural:** dos etapas necesitan el mismo recurso de hardware al mismo tiempo. Ejemplo: Fetch lee la próxima instrucción mientras Read accede a un operando en memoria; ambas necesitan el bus de memoria. Solución: agregar hardware, por ejemplo una arquitectura **Harvard** (memorias y buses separados para datos e instrucciones).
- **De datos:** dependencia de datos entre instrucciones que están en el pipeline. Ejemplo: una instrucción necesita como operando el resultado de una anterior que todavía no se escribió.
- **De control:** los saltos (condicionales o no) cambian el puntero de instrucción, así que las siguientes instrucciones no son las que están a continuación en memoria (que es lo que supone el fetch). Hay que descartar las que ya habían empezado, con la consiguiente penalización.

### Examen 07/2018 · Pregunta 4
**Pregunta.** En una CPU con pipeline, explique qué es un hazard de control y las técnicas de salto demorado y predicción de saltos. Para cada una, indique si requiere asistencia del programador o compilador. Justifique.

**Respuesta (solución oficial).** Un **hazard de control** ocurre cuando, al encontrar una instrucción de salto, hay que descartar instrucciones ya cargadas porque no forman parte del flujo lógico del programa.
- **Salto demorado:** el pipeline ejecuta **siempre** la instrucción que sigue al salto, así no hay que descartarla. Para no alterar la lógica del programa, el compilador (o el programador de bajo nivel) coloca ahí una instrucción útil, o un NOP si no la hay. **Sí requiere asistencia del compilador.**
- **Predicción de saltos:** hardware especializado intenta predecir si un salto condicional se toma, normalmente según el comportamiento anterior de ese salto o de otros. **No requiere asistencia del compilador**: está implementada en hardware.

### Examen 12/2018 · Pregunta 4
**Pregunta.** En una CPU con pipeline, explique qué es un hazard de datos y dos técnicas para resolverlo.

**Respuesta (solución oficial).** Un hazard es una situación que impide alcanzar el rendimiento óptimo del pipeline. Los **hazards de datos** aparecen cuando instrucciones que están a la vez en el pipeline usan datos en común e interfieren. Ejemplo: **RAW** (read after write), cuando una instrucción necesita un operando que calcula una instrucción anterior que todavía no lo escribió en registro o memoria. Soluciones vistas en el curso:
1. **Detener (stall):** lógica combinatoria detecta el hazard y genera una señal de detención, introduciendo una "burbuja" en el pipeline.
2. **Register forwarding (adelantamiento):** propagar el resultado a las etapas tempranas en cuanto está disponible, sin esperar a la etapa de escritura; la etapa de lectura toma el operando del registro o directamente de la salida de la ALU, según la lógica de control.

### Examen 12/2021 · Pregunta 1
**Pregunta.** En un procesador con pipeline, explique la técnica de predicción de saltos e indique qué tipo de hazard mitiga. Describa una de estas técnicas: predicción basada en la condición del salto, conmutar taken/not taken, Branch History Table.

**Respuesta (solución oficial).** La predicción de saltos intenta determinar, con algún criterio, si un salto se va a tomar o no, para aumentar la probabilidad de cargar las instrucciones correctas tras una bifurcación. Mitiga los **hazards de control**. (Alcanzaba con describir una técnica.)
- **Según la condición del salto:** una vez decodificada la instrucción, se predice según el tipo de condición (en 8086: JE, JNE, JG, JLE…), porque los benchmarks muestran que ciertas condiciones producen el salto con más frecuencia que otras.
- **Conmutar taken/not taken:** usa la historia reciente con una máquina de **cuatro estados** que "recuerda" si el último salto se tomó; la predicción tiene que fallar **dos veces seguidas** para cambiar.
- **Branch History Table:** una tabla guarda información de los saltos evaluados recientemente y aplica el algoritmo taken/not taken **a cada salto por separado**, según su propia historia, así la decisión sobre un salto no se ve interferida por los demás.

### Examen 02/2025 · Pregunta 2
**Pregunta.** Enumere y describa los tipos de hazards que pueden darse en una CPU con pipeline. Para uno de ellos describa una forma de mitigarlo.

**Respuesta (solución oficial).** Los hazards son situaciones que impiden el funcionamiento óptimo del pipeline. Hay tres grupos:
- **Estructurales:** conflicto de hardware entre dos o más etapas para alguna combinación de instrucciones. La solución general más simple es **esperar** (agregar NOP, "burbujas"), sin agregar hardware. Es habitual combinar: agregar hardware para los casos más comunes (por ejemplo, un sumador propio en la etapa de Fetch) y esperar en los menos comunes.
- **De datos:** dependencias de datos entre instrucciones que están en el pipeline: una instrucción usa como operando un resultado aún no calculado, o altera un operando antes de que otra lo lea. Mitigación: **register forwarding**, propagar el resultado a las etapas tempranas en cuanto está disponible, sin esperar a Write; Read toma el operando del registro o directamente de la salida de la ALU.
- **De control:** causados por saltos u otras modificaciones del IP. El Fetch supone que la próxima instrucción es la siguiente en memoria, lo que nunca es cierto en un salto incondicional y no siempre en uno condicional. Mitigación: **prefetch de destino**, hacer a la vez el fetch de la siguiente instrucción en memoria y de la instrucción destino del salto; al resolverse el salto se descarta la que no corresponde.

## Jerarquía de memoria y caché

*Nota 19 · 28 preguntas*

### Examen 17/02/2012 · Pregunta 3
**Pregunta.** a) Describa el principio de localidad y de qué forma se aprovecha en la jerarquía de memoria. b) ¿De qué forma se logra que el espacio de direccionamiento virtual sea mayor al espacio de direccionamiento físico? Justifique.

**Respuesta (solución oficial).**
a) El principio de localidad establece que los programas acceden a una porción relativamente reducida del espacio de direcciones en un lapso de tiempo dado. La jerarquía lo aprovecha manteniendo los datos accedidos recientemente en los niveles altos, más cerca de la CPU (localidad temporal), y moviendo bloques de memoria contiguos hacia los niveles altos (localidad espacial).

b) Se coloca parte de la memoria virtual en almacenamiento secundario (disco) y se gestiona qué parte de la memoria virtual está mapeada en el espacio físico en cada momento. Así el espacio virtual puede ser mayor que el físico.

### Examen 23/07/2012 · Pregunta 4
**Pregunta.** Describa el funcionamiento de una memoria caché con correspondencia asociativa por conjuntos. ¿Cómo se determina un cache hit? ¿Cómo se determina qué lugar ocupa en la caché un bloque de memoria? Enumere sus ventajas respecto a la correspondencia directa. (Referencia: direcciones de 16 bits, caché de 4 KB con líneas de 8 bytes.)

**Respuesta (solución oficial, completada).**
- Cada bloque de memoria tiene asociado un **conjunto** de líneas de la caché y puede guardarse en cualquiera de las líneas de ese conjunto.
- **Hit:** se compara el TAG de la dirección con los TAG de las líneas válidas del conjunto; si alguno coincide, hay hit.
- **Ubicación:** el conjunto lo fija la dirección (número de bloque módulo cantidad de conjuntos); la línea dentro del conjunto la elige el algoritmo de reemplazo entre las disponibles.
- **Ventajas sobre directa:** mejor hit rate, porque cada bloque tiene más de un lugar posible (menos conflictos), y permite aplicar políticas de reemplazo.

*Complemento (no está en la solución oficial):* con 4 KB y líneas de 8 bytes hay 512 líneas. La dirección de 16 bits se divide en byte = 3 bits, conjunto = log2(512/N) bits y TAG = el resto. Por ejemplo, con 2 vías: 256 conjuntos, así que TAG 5 | conjunto 8 | byte 3.

### Examen 22/12/2012 · Pregunta 4
**Pregunta.** Defina los términos Hit, Miss, Hit Rate, Miss Rate, Hit Time y Miss Penalty usados al hablar de jerarquía de memoria.

**Respuesta (solución oficial).**
- **Hit:** el dato se encuentra en el nivel de la jerarquía donde se lo busca.
- **Miss:** el dato no está en ese nivel y hay que buscarlo en un nivel inferior.
- **Hit rate:** tasa de aciertos, fracción de accesos que encuentran el dato en el nivel buscado.
- **Miss rate:** tasa de fallos; vale 1 − hit rate.
- **Hit time:** tiempo de acceso (promedio) en el nivel donde se da el hit.
- **Miss penalty:** tiempo adicional (promedio) para traer el dato desde el nivel inferior. Típicamente hit time ≪ miss penalty.

### Examen 22/02/2013 · Pregunta 2
**Pregunta.** Explique qué es una memoria caché, el principio de localidad espacial y el de localidad temporal. Explique cómo usan las cachés la localidad espacial para mejorar el desempeño.

**Respuesta (solución oficial).**
- **Caché:** memoria más rápida y más pequeña que la principal, ubicada entre esta y el procesador, para bajar el tiempo de acceso promedio.
- **Localidad espacial:** si se accede a un dato, es muy probable que el siguiente acceso sea a una dirección cercana.
- **Localidad temporal:** si se accede a un dato, es muy probable volver a accederlo en poco tiempo.
- **Uso de la localidad espacial:** cuando hay que ir a memoria principal se trae un **bloque** entero: el dato pedido y sus vecinos, porque es probable que los próximos accesos sean a datos cercanos.

### Examen 23/12/2013 · Pregunta 2
**Pregunta.** Explique el problema que aparece en sistemas multiprocesador con memoria principal compartida y cachés individuales con política write-back. ¿Persiste con write-through? ¿Por qué?

**Respuesta (solución oficial).** Con **write-back**, si el procesador A escribe una dirección que está en su caché, solo se actualiza su caché. Si después el procesador B lee esa dirección, obtiene un valor erróneo tanto si da hit en su propia caché (copia vieja) como si da miss (la memoria también está vieja). Es otro caso del problema de **coherencia de caché**, como el del DMA.

Con **write-through** el problema **persiste**: aunque la memoria quede actualizada, si B ya tenía el bloque en su caché, dará hit y devolverá el dato viejo. La diferencia es que ahora el problema es igual al que provoca el DMA.

### Examen 07/2014 · Pregunta 4
**Pregunta.** Describa las organizaciones de memoria caché de correspondencia asociativa y correspondencia directa. ¿En qué principio se basa el buen funcionamiento de la jerarquía de memoria?

**Respuesta (solución oficial).** Las líneas de la caché se organizan en conjuntos. Cada bloque de memoria tiene un conjunto asignado por la función de correspondencia y dentro de él puede ir en cualquier línea. La cantidad de líneas por conjunto es la asociatividad.
- Asociatividad 1: **correspondencia directa**, cada bloque tiene una única línea posible.
- Asociatividad n > 1: **asociativa por conjuntos de n vías**.
- Caso extremo, un único conjunto con todas las líneas: **totalmente asociativa**.

La jerarquía funciona gracias a los principios de **localidad temporal** (una posición referenciada vuelve a serlo poco después) y **localidad espacial** (cuando se referencia una posición, pronto se referencian las cercanas).

### Examen 07/2015 · Pregunta 3
**Pregunta.** Nombre y describa los algoritmos de reemplazo de bloques en caché vistos en el curso. Indique para qué tipos de correspondencia aplican.

**Respuesta (solución oficial).**
- **LRU (Least Recently Used):** reemplaza, entre las líneas candidatas, la que fue accedida hace más tiempo. En 2 vías se implementa con un bit por conjunto que indica la última línea usada.
- **FIFO (First In First Out):** reemplaza el bloque que entró primero, sin importar cuánto se usó. Se implementa con un buffer circular (un puntero por conjunto).
- **LFU (Least Frequently Used):** reemplaza el bloque accedido menos veces; usa contadores por línea.
- **Random:** elige al azar (en la práctica, pseudoaleatorio).

Aplican cuando un bloque tiene más de un lugar posible: **totalmente asociativa** y **asociativa por conjuntos de n vías**. En correspondencia directa no hay nada que elegir.

### Examen 12/2015 · Pregunta 1
**Pregunta.** 1. Explique los principios de localidad en los que se basa una caché. 2. En una caché asociativa de N vías, ¿qué valor debe tomar N para que se comporte como correspondencia directa y como totalmente asociativa?

**Respuesta (solución oficial).**
1. Los programas acceden a una porción reducida del espacio de direcciones en un lapso dado. **Localidad temporal:** si un elemento se referencia, es muy probable que vuelva a referenciarse pronto. **Localidad espacial:** si un elemento se referencia, es muy probable que pronto se accedan los de direcciones cercanas.
2. En N vías cada bloque tiene N lugares posibles. **Directa: N = 1.** **Totalmente asociativa: N = L**, con L = cantidad de líneas = tamaño de la caché / tamaño de línea.

### Examen 07/2016 · Pregunta 4
**Pregunta.** CPU de 16 bits, memoria principal de 64 KB, caché de 32 KB asociativa de 2 vías, bloques de 16 bytes. ¿Cómo se interpreta una dirección desde el punto de vista de la caché? Indique cuántos bits tiene cada campo.

**Respuesta (solución oficial).** Cada conjunto ocupa 2 × 16 B = 2^5 B, así que hay 2^15 / 2^5 = 2^10 conjuntos.

| TAG | Conjunto | Byte |
|---|---|---|
| 2 bits | 10 bits | 4 bits |

### Examen 12/2016 · Pregunta 3
**Pregunta.** CPU de 32 bits, memoria direccionable de a byte, caché de 16 KB con líneas de 32 bytes y correspondencia directa. La caché tiene almacenada la dirección 0x4C3D2E1F (con su bloque). Indique una dirección que dé cache hit y otra que provoque el reemplazo de ese bloque.

**Respuesta (solución oficial).** Línea de 32 = 2^5 bytes, así que 5 bits de byte; 2^14 / 2^5 = 2^9 = 512 líneas, así que 9 bits de línea; TAG = 18 bits.

| TAG (31–14) | Línea (13–5) | Byte (4–0) |
|---|---|---|

La línea que contiene 0x4C3D2E1F guarda todo el rango 0x4C3D2E00–0x4C3D2E1F: cualquiera de esas direcciones da **hit**, por ejemplo 0x4C3D2E1A. Para un **reemplazo** se necesita el mismo número de línea con otro TAG, por ejemplo 0x5C3D2E1F (cambian los 4 bits más significativos, que son del TAG).

### Examen 07/2017 · Pregunta 4
**Pregunta.** CPU de 16 bits con 64 KB de memoria y una caché de 128 bytes, bloques de 8 bytes, 16 líneas, totalmente asociativa. a) ¿Cómo se interpreta una dirección? b) Calcule el hit rate de recorrer `short B[8][8]` (guardada por filas, caché vacía) con `suma += B[j][i]` (I, por columnas) y con `suma += B[i][j]` (II, por filas).

**Respuesta (solución oficial).**
a) TAG = bits 15–3 (13 bits), byte = bits 2–0 (3 bits). No hay campo de línea porque es totalmente asociativa.

b) Un short ocupa 2 bytes, así que cada línea guarda 4 elementos y la matriz entera (128 B) entra en la caché.
- **I (por columnas):** la columna 0 da 8 misses, las columnas 1–3 son hits (sus elementos ya entraron con los bloques); lo mismo con la 4 (miss) y las 5–7 (hit). 16 misses de 64: **hit rate 75 %**.
- **II (por filas):** en cada fila fallan los elementos 1.º y 5.º y aciertan los otros 6: **hit rate 75 %**.

### Examen 12/2017 · Pregunta 3
**Pregunta.** Direcciones de 20 bits y una caché de 4 KB con líneas de 256 bytes. ¿Cómo se interpreta una dirección si la correspondencia es asociativa de 4 vías?

**Respuesta (solución oficial).** Campos TAG, conjunto y byte.
- Línea de 256 = 2^8 bytes: **8 bits** de byte.
- 4 KB / 256 B = 16 líneas; con 4 vías hay 4 conjuntos: **2 bits** de conjunto.
- TAG = 20 − 8 − 2 = **10 bits**.

| TAG (19–10) | Conjunto (9–8) | Byte (7–0) |
|---|---|---|

### Examen 02/2018 · Pregunta 4
**Pregunta.** Caché de 32 líneas de 64 bytes, asociativa por conjuntos de 2 vías, memoria principal de 1 MB direccionable de a byte. ¿Cuál es el hit rate de las lecturas 0xC34A6, 0xC38AB y 0xC3480 (en ese orden)?

**Respuesta (solución oficial, ordenada).**
- Byte: líneas de 64 B, **6 bits**. Conjunto: 32 líneas / 2 vías = 16 conjuntos, **4 bits**. TAG: 20 − 6 − 4 = **10 bits**.

| Dirección | TAG | Conjunto | Resultado |
|---|---|---|---|
| 0xC34A6 | 0x30D | 2 | miss, carga {2: 0x30D} |
| 0xC38AB | 0x30E | 2 | miss, ocupa la otra vía del conjunto 2 |
| 0xC3480 | 0x30D | 2 | hit |

Hit rate = **1/3**.

### Examen 02/2019 · Pregunta 1
**Pregunta.** Defina el problema de coherencia de caché e indique tres situaciones en que puede manifestarse. Explique cómo se resuelve si se usa acceso directo a memoria (DMA) con política write-back.

**Respuesta (solución oficial).** Hay **problema de coherencia** cuando se pierde el sincronismo entre el contenido de la caché y el de la memoria principal y eso afecta la consistencia de los datos que ven distintas partes del sistema. Situaciones:
1. **DMA:** el controlador de DMA escribe en memoria principal un bloque que también está en la caché (la caché queda con un valor viejo).
2. **Write-back:** las escrituras quedan solo en la caché hasta que el bloque se reemplaza; si el DMA lee de memoria ese bloque, obtiene un valor viejo.
3. **Multiprocesadores con memoria compartida:** un procesador accede a bloques que están en la caché de otro; con write-back, además, el mismo bloque puede estar en varias cachés y desincronizarse al escribir.

Solución con write-back y DMA: si el DMA **lee**, se lo detiene para actualizar primero la memoria con el contenido de la caché. Si el DMA **escribe**, se **invalida** la línea de la caché: el próximo acceso dará miss y traerá el valor nuevo.

### Examen 07/2019 · Pregunta 4
**Pregunta.** CPU 8086 con una caché de 64 KB, 1024 conjuntos y correspondencia asociativa de 4 vías. ¿Cómo se interpreta una dirección para determinar hit o miss?

**Respuesta (solución oficial).** La dirección se divide en TAG | CONJUNTO | BYTE. Cada vía tiene 64 KB / 4 = 16 KB; con 1024 conjuntos, cada vía tiene 1024 líneas, así que la línea es de 16 bytes.
- BYTE: **4 bits**. CONJUNTO: **10 bits**. El 8086 direcciona 1 MB (20 bits), así que TAG = **6 bits**.

### Examen 12/2019 · Pregunta 3
**Pregunta.** Explique cuándo se usa un algoritmo de sustitución en una caché y para qué tipos de correspondencia es necesario.

**Respuesta (solución oficial).** Se usa cuando hay que cargar una línea en la caché y el conjunto que le corresponde tiene **todas sus líneas ocupadas**: el algoritmo de sustitución elige cuál reemplazar. Es necesario en **asociativa por conjuntos de N vías** y **totalmente asociativa**, porque en ambas hay más de una línea por conjunto (en la totalmente asociativa, todas las líneas forman un único conjunto). En la directa cada bloque tiene una sola línea posible.

### Examen 02/2020 · Pregunta 4
**Pregunta.** Defina brevemente hit time, miss rate, miss penalty y tiempo promedio de acceso a memoria. Escriba la ecuación del tiempo promedio de acceso con dos niveles de caché.

**Respuesta (solución oficial).**
- **Hit time:** tiempo de acceso (promedio) en el nivel donde se da el hit.
- **Miss rate:** tasa de fallos; 1 − hit rate.
- **Miss penalty:** tiempo adicional para acceder al dato en el nivel inferior. Típicamente hit time ≪ miss penalty.
- **Tiempo promedio de acceso:** TPAM = hit time + miss rate × miss penalty.

Con dos niveles:
**TPAM = HitTime_L1 + MissRate_L1 × (HitTime_L2 + MissRate_L2 × MissPenalty_RAM)**

### Examen 07/2020 · Pregunta 4
**Pregunta.** Explique cómo se determina un hit en una caché totalmente asociativa y en una asociativa por conjuntos de 4 vías.

**Respuesta (solución oficial).**
- **Totalmente asociativa:** se compara el TAG de la dirección con **todos** los TAG guardados en la caché; si alguno coincide, hay hit.
- **4 vías:** con los bits de conjunto (bits del medio de la dirección) se selecciona el conjunto y se compara el TAG con los TAG de sus **4 líneas**; si alguno coincide, hay hit.

(En ambos casos la línea debe estar marcada como válida.)

### Examen 02/2022 · Pregunta 1
**Pregunta.** CPU con 16 MB direccionables de a byte y una caché de 32 líneas de 128 bytes, asociativa por conjuntos de 4 vías, inicialmente vacía. ¿Cuál es el hit rate de este fragmento? `LOAD 0xA64CDE,R1` · `LOAD 0xA64CFE,R2` · `MUL R1,R2` · `LOAD 0xA646FE,R3` · `MUL R1,R3`.

**Respuesta (solución oficial).** BYTE = 7 bits (128 B), 32 / 4 = 8 conjuntos, así que CONJUNTO = 3 bits; dirección de 24 bits (16 MB), así que TAG = 14 bits.

| Acceso | TAG | Conjunto | Resultado |
|---|---|---|---|
| 0xA64CDE | 0x2993 | 1 | miss (caché vacía) |
| 0xA64CFE | 0x2993 | 1 | hit (mismo bloque) |
| 0xA646FE | 0x2991 | 5 | miss (conjunto 5 vacío) |

Las MUL no acceden a memoria. Hit rate = **1/3**.

*Nota:* la solución oficial escribe la tercera dirección como 0xA646FF; con la de la letra, 0xA646FE, los campos son los mismos salvo el byte (0x7E) y el resultado no cambia.

### Examen 07/2022 · Pregunta 3
**Pregunta.** Describa el problema de coherencia de caché y explique cómo se puede producir cuando se usa acceso directo a memoria (DMA) con política write-back.

**Respuesta (solución oficial).** El problema aparece cuando la desincronización entre los datos de la memoria principal y su copia en la caché lleva a una inconsistencia en el manejo de esos datos.

El **DMA** transfiere datos entre la E/S y la memoria en ambos sentidos sin intervención de la CPU. Entonces la CPU puede estar usando la copia de la caché mientras el DMA usa la de memoria principal.

Con **write-back**, cuando la CPU escribe un dato que está en la caché, solo lo escribe ahí; la memoria principal se actualiza recién cuando el bloque se reemplaza. Si el DMA lee de memoria principal un bloque cacheado que la CPU modificó y que todavía no se actualizó, lee un valor viejo: ese es el problema de coherencia.

### Examen 12/2022 · Pregunta 3
**Pregunta.** Una caché tiene 512 conjuntos; el TAG ocupa 16 bits; en cada miss se transfieren 128 bytes desde memoria; el reemplazo es aleatorio y cada línea del conjunto tiene 25 % de probabilidad de ser reemplazada. Indique el largo de la dirección, la capacidad de la caché y su función de correspondencia. Justifique.

**Respuesta (solución oficial).**
- 25 % por línea significa **4 líneas por conjunto**: correspondencia **asociativa por conjuntos de 4 vías**.
- 512 conjuntos: **9 bits** de conjunto. Bloques de 128 B: **7 bits** de byte.
- Dirección: 16 + 9 + 7 = **32 bits**.
- Capacidad: 512 × 4 = 2048 líneas × 128 B = **256 KB**.

(La solución oficial dice en un paso "el campo tag ocupa 12 bits", pero suma 16; el dato correcto es el de la letra, 16.)

### Examen 12/2023 · Pregunta 3
**Pregunta.** a) Describa los principios de localidad espacial y temporal. b) Caché 1: 16 KB, totalmente asociativa, 2048 líneas. Caché 2: 4 KB, directa, 32 líneas. ¿Cuál tiene mayor hit rate al recorrer `short mem[]` con `for (i = 0; i < 1024; i++) sum += mem[i]*2;` (sum e i en registros)?

**Respuesta (solución oficial).**
a) Los programas acceden a una porción reducida del espacio de direcciones en un lapso dado. **Temporal:** un ítem referenciado suele volver a referenciarse pronto. **Espacial:** cuando se referencia un ítem, suelen accederse pronto los de direcciones cercanas.

b) Caché 1: 16 KB / 2048 = líneas de **8 B**. Caché 2: 4 KB / 32 = líneas de **128 B**. Con acceso secuencial la asociatividad no da ventaja: en ambas se llena una línea, se usan todas sus posiciones y se pasa a la siguiente. Hay un miss por línea, así que hit rate = 1 − 1/(elementos por línea). Caché 1: 4 shorts por línea, 75 %. Caché 2: 64 shorts por línea, 63/64 ≈ 98,4 %. **Gana la caché 2**, la de línea más larga.

### Examen 02/2024 · Pregunta 3
**Pregunta.** a) En jerarquía de memoria, ¿puede producirse un reemplazo como consecuencia de un HIT en caché? ¿Y de un MISS? Justifique. b) Explique la estrategia de reemplazo LRU.

**Respuesta (solución oficial).**
a) Un **hit nunca** produce un reemplazo: solo se devuelve a la CPU el dato que ya está en la caché. Tras un **miss**, la caché pide el bloque al nivel inferior y tiene que ubicarlo en alguna línea; si todas las candidatas están ocupadas, elige una según la estrategia de reemplazo. El reemplazo es consecuencia de un **miss**.

b) **LRU** (Least Recently Used) reemplaza, entre las líneas posibles, la del bloque que fue accedido hace más tiempo.

### Examen 12/2024 · Pregunta 4
**Pregunta.** CPU de 16 bits (direcciones de 16 bits), caché de 1 KB con 16 líneas, asociativa de N vías (N ≥ 2, potencia de 2), reemplazo FIFO, memoria direccionable de a byte. a) ¿Cómo se interpreta la dirección? b) Si se lee secuencialmente un arreglo de shorts que empieza en la dirección 0 (caché vacía), ¿en qué índice se produce el primer reemplazo?

**Respuesta (solución oficial, corregida).**
a) 1 KB / 16 líneas = 2^10 / 2^4 = **64 B por línea**: **6 bits** de byte. Hay 16/N conjuntos: **4 − log2 N** bits de conjunto. TAG = 16 − 6 − (4 − log2 N) = **6 + log2 N** bits. (Con N = 16 es totalmente asociativa.)

b) Con acceso secuencial las direcciones varían primero en el byte, después en el conjunto y al final en el TAG: los conjuntos se llenan de forma pareja. El primer reemplazo ocurre al cargar un bloque más después de llenar la caché. La caché guarda 1 KB / 2 B = 512 shorts, así que el primer reemplazo es en **i = 512**.

*Errata de la solución oficial:* dice "(256 bytes por línea)", pero 2^6 = 64 bytes; los 6 bits de byte que da sí son correctos.

### Examen 07/2025 · Pregunta 4
**Pregunta.** Caché de 64 KB, procesador de 32 bits que accede a nivel de palabras, bloques de 128 bytes. Explique cómo se interpreta la dirección para correspondencia directa, asociativa por conjuntos de 8 vías y totalmente asociativa.

**Respuesta (solución oficial).** 64 KB / 128 B = 512 líneas. Palabras de 4 bytes: 32 palabras por línea, así que el campo **palabra** ocupa **5 bits** en todos los casos. La dirección se toma de 32 bits (la letra no da otro ancho).

| Correspondencia | Campos | Bits |
|---|---|---|
| Directa | TAG \| línea \| palabra | 18 \| 9 \| 5 |
| 8 vías (512/8 = 64 conjuntos) | TAG \| conjunto \| palabra | 21 \| 6 \| 5 |
| Totalmente asociativa | TAG \| palabra | 27 \| 5 |

### Examen 12/2025 · Pregunta 1
**Pregunta.** a) Describa la política de escritura write-through. b) Compare write-through y write-back en uso del bus y consistencia de datos.

**Respuesta (solución oficial).**
a) **Write-through:** cada escritura se hace **a la vez en la caché y en la memoria principal**.

b)

| | Write-through | Write-back |
|---|---|---|
| Uso del bus | se usa en **cada escritura**, pero se transfiere solo el dato modificado | se escribe en memoria solo al **reemplazar** un bloque modificado (dirty bit = 1), pero se escribe el **bloque entero** |
| Consistencia | **mayor**: memoria y caché coinciden | caché y memoria suelen tener valores distintos, la caché puede tener la versión más nueva durante mucho tiempo |

### Examen 02/2026 · Pregunta 4
**Pregunta.** a) En una caché con correspondencia directa, explique cómo se determina si un bloque de memoria principal está en la caché. b) Con memoria principal de 64 KB y caché de 4 KB con líneas de 16 bytes, ¿cómo se interpreta la dirección?

**Respuesta (solución oficial).**
a) La dirección se divide en TAG | LÍNEA | BYTE. Con los bits de línea se accede a la línea correspondiente y se compara el TAG de la dirección con el TAG guardado. Si la línea es **válida** (bit valid = 1) y el TAG **coincide**, hay hit.

b) 4 KB / 16 B = 256 líneas: **8 bits** de línea. Líneas de 16 B: **4 bits** de byte. 64 KB se direccionan con 16 bits: TAG = 16 − 8 − 4 = **4 bits**.

| TAG | LÍNEA | BYTE |
|---|---|---|
| 4 | 8 | 4 |

### Examen 07/2026 · Pregunta 3
**Pregunta.** CPU de 32 bits que direcciona de a byte una RAM de 2 GB; caché de 256 KB con líneas de 32 bytes. Indique y justifique cómo se interpreta la dirección para correspondencia a) directa, b) totalmente asociativa y c) asociativa por conjuntos de 2 vías.

**Respuesta (solución oficial).** 2 GB = 2^31: la dirección tiene **31 bits**. Líneas de 32 B: **5 bits** de byte. 256 KB / 32 B = 2^13 = 8 K líneas.

| Correspondencia | Campos | Bits |
|---|---|---|
| a) Directa | TAG \| línea \| byte | 13 \| 13 \| 5 |
| b) Totalmente asociativa | TAG \| byte | 26 \| 5 |
| c) 2 vías (2^12 conjuntos) | TAG \| conjunto \| byte | 14 \| 12 \| 5 |

En la directa, los 2^26 bloques de memoria se reparten entre 2^13 líneas: 2^13 bloques compiten por cada línea, de ahí los 13 bits de TAG.

*Detalle de la solución oficial:* numera los bits del 31 al 0, pero con 31 bits de dirección el bit más alto es el 30. Los anchos de los campos son correctos.
