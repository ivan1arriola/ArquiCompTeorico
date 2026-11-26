---
modulo: "02"
titulo: "Códigos y Errores"
edicion: "Aprender"
bajada: "Cómo se detectan y se corrigen errores en un código binario: redundancia, distancia, paridad, 2 de 5, Hamming, checksum y CRC."
---

# Capítulo 0 · Antes de empezar

## Para qué sirve este tema

Los datos de una computadora viven en memorias, discos y cables, y esos medios físicos fallan. El tema responde una pregunta práctica: ¿cómo sé que el dato que leo es el que guardé, y cómo lo arreglo si cambió un bit?

> **El docente:** "la integridad de la información está fuertemente vinculada a la posibilidad de que el sistema de codificación sea tolerante o sea capaz de manejar los errores" — Clase 03 (2014)[^1]

Las Notas aclaran de qué errores se trata: no son errores de la codificación de los objetos, sino los que aparecen cuando se los almacena o se los transmite.[^2] La idea de fondo es una sola, agregar redundancia, y el resto del módulo son distintas formas de agregarla.

| Dónde | Qué se usa de este tema |
|---|---|
| Módulo 03, Representación interna de datos | Las Notas dicen que el próximo capítulo estudia cómo se representan los datos como estructuras de bits; este tema es el puente.[^3] |
| Módulo 06, Memorias | Las memorias con ECC corrigen un bit fallado; los exámenes piden construir una ROM que calcule el código de Hamming (examen febrero 2012, pregunta 2 b) o la distancia de Hamming (examen diciembre 2025, problema 2).[^4] |

## Qué tenés que lograr

Los objetivos oficiales del tema son de nivel [Familiaridad]. Dicho en llano, al terminar tenés que poder:[^5]

1. Explicar qué es la distancia entre dos códigos y la distancia de un sistema de codificación (capítulo 3).
2. Describir cómo trabajan los sistemas que detectan y corrigen errores (capítulos 5 a 12).
3. Decidir si un sistema detecta y/o corrige, y calcular cuántos bits de error puede detectar o corregir (capítulos 4 y 13).

## Qué se pregunta en los exámenes

El tema se pregunta seguido y casi siempre en la parte de preguntas, no en los problemas largos. Estas son las preguntas reales de los últimos años; en Practicar están todas con su letra y su solución.[^6]

| Examen o parcial | Qué pide |
|---|---|
| Parcial 2013, pregunta 1 | Cómo funciona el bit de paridad y si sirve en discos magnéticos. |
| Parcial 2017, pregunta 1 | Dado un dígito BCD enviado con Hamming (7,4), averiguar cuál fue. |
| Examen diciembre 2014, pregunta 2 | Qué sistemas corrigen errores; codificar `1001` en Hamming. |
| Examen febrero 2016, pregunta 1 | Distancia, código de Hamming y cuántos bits corrige. |
| Examen febrero 2018, pregunta 3 | Si la paridad horizontal+vertical de 6×6 corrige un error de un bit. |
| Examen diciembre 2021, pregunta 2 | Decodificar tres paquetes Hamming dados en hexadecimal. |
| Examen febrero 2024, pregunta 1 | Pasos para codificar y para decodificar con Hamming. |
| Examen julio 2025, pregunta 2 | Qué es Hamming, si corrige un bit y codificar `01101010`. |
| Examen julio 2026, pregunta 4 | Corregir una palabra Hamming (7,4) y decir cuántos errores detecta. |
| Primer parcial 2026, pregunta 4 | Distancia de Hamming (7,4), de Hamming con paridad global y cuántos errores detecta. |

## Qué tenés que saber de antes

| Lo que ya sabés | Para qué lo vas a usar |
|---|---|
| Un bit vale 0 o 1 y una tira de bits se escribe en base 2 (módulo 01) | Todos los códigos de este módulo son tiras de bits. |
| La operación XOR da 1 solo cuando sus dos entradas son distintas | Es la herramienta de la distancia, la paridad y Hamming. |
| Potencias de 2: `2⁴ = 16`, `2⁵ = 32`, `2⁶ = 64` | Cuentan cuántas palabras hay de cada largo. |
| Una suma binaria en columnas con acarreo (módulo 01, capítulo 8) | La necesita el checksum. |

## El mapa del módulo

> **Figura:** mapa conceptual del módulo

```mermaid
flowchart TD
    R["Redundancia:<br/>más bits que objetos"] --> D["Distancia entre palabras"]
    D --> L["Detectar: e < d<br/>Corregir: e < d/2"]
    L --> P["Paridad<br/>(d = 2)"]
    L --> X["2 de 5<br/>(d = 2)"]
    L --> H["Hamming<br/>(d = 3)"]
    H --> S["Hamming + paridad global<br/>(d = 4, SECDED)"]
    R --> B["Errores en ráfaga:<br/>checksum y CRC"]
```

[^1]: Clase 03 (2014) p001 `00:00:18` (`Material_Curso/OpenFING/Teorico_2014/2014_clase_03_codigos_y_errores.md`).
[^2]: `NOTAS02` pág. 2, sec. 2.1 (`Material_Curso/Temario/02_Codigos_y_errores/Notas_02_Codigos_y_Errores_2026_v4.5.pdf`): "No nos referiremos aquí a errores en la codificación de los objetos sino a los que aparecen cuando se manipula con ellos".
[^3]: `NOTAS02` pág. 2, sec. 2.1.
[^4]: `NOTAS02` pág. 5, sec. 2.4 (memorias ECC); `solExAC20120217.pdf` pág. 1, pregunta 2; `solExAC202512.pdf` pág. 1, problema 2 (`Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/`). Las dos se resuelven en el módulo de Memorias.
[^5]: `Material_Curso/General/ObjetivosdeaprendizajeArquitectura2026.pdf`, pág. 1, bloque "Códigos y errores [Familiaridad]": [Comprender], [Recordar] y [Analizar].
[^6]: Archivos y páginas en Practicar, capítulo 4. Las instrucciones de los exámenes dicen "No puede utilizar material ni calculadora" (por ejemplo `solExAC202607.pdf`, pág. 1).

# Capítulo 1 · Qué es un código

## Bit, palabra y byte

Todos los datos de una computadora se construyen con bits. Una sucesión ordenada de n bits se llama palabra de largo n, y si n vale 8 se llama byte.[^7]

Las Notas usan la palabra **código** en dos sentidos que conviene separar:

| Sentido | Qué es | Ejemplo |
|---|---|---|
| Palabra de código | Una tira binaria concreta | `10100` |
| Sistema de codificación | El conjunto de palabras válidas y la regla que asigna cada objeto a una de ellas | El código 2 de 5, que asigna a cada dígito decimal una palabra de 5 bits |

> **Idea clave:** un sistema de codificación no usa necesariamente todas las tiras posibles. Las que no usa son las que después permiten darse cuenta de que algo falló.

El contexto alcanza para saber a cuál de los dos sentidos se refiere cada vez.[^8]

## Los medios físicos fallan

Guardar o transmitir un dato es usar memorias, discos o canales de comunicación, y ninguno está libre de errores. Detectar o corregir esos errores permite asegurar que un dato recuperado coincide con el almacenado, o que un dato recibido coincide con el enviado.[^9]

Hoy el mismo principio aparece en muchos niveles de un sistema: memorias con ECC, unidades de estado sólido, enlaces Ethernet, buses como PCI Express y medios de almacenamiento. En todos se agrega redundancia para detectar o corregir alteraciones.[^10]

> **Control:** ¿podés explicar con tus palabras la diferencia entre una palabra de código y un sistema de codificación?

[^7]: `NOTAS02` pág. 2, sec. 2.1.
[^8]: `NOTAS02` pág. 2, sec. 2.1.
[^9]: `NOTAS02` pág. 2, sec. 2.1.
[^10]: `NOTAS02` pág. 2, sec. 2.1.

# Capítulo 2 · Redundancia

## Más bits que objetos

Todos los sistemas que detectan o corrigen errores se basan en la misma idea: agregar información adicional, la redundancia, al código. Por eso, en todo sistema que detecta errores el número de objetos representados es siempre menor que el número de valores posibles del código binario.[^11]

Veámoslo con el ejemplo de las Notas: hay 16 objetos para representar. Con 4 bits alcanza, porque `2⁴ = 16`. Pero entonces cada tira de 4 bits corresponde a un objeto válido, y si un bit se da vuelta el objeto A se transforma en el objeto B sin que haya forma de darse cuenta.[^12]

> **Figura:** los mismos 16 objetos con 4 bits y con 6 bits

| Bits del código | Tiras posibles | Tiras que representan objetos | Tiras sobrantes | ¿Detecta un bit alterado? |
|---|---|---|---|---|
| 4 | 16 | 16 | 0 | No: toda alteración da otro objeto válido |
| 6 | 64 | 16 | 48 | Sí, si las 16 válidas se eligen convenientemente |

Con 6 bits hay 64 valores posibles y solo 16 son objetos reales. Las otras tiras no representan nada: si llega una, se sabe que hubo un error.[^13]

> **Idea clave:** detectar errores cuesta bits. Un código sin tiras sobrantes no puede detectar nada, porque cualquier tira que llegue parece válida.

> **Ojo:** "elegir convenientemente" no significa elegir cualquiera. Cuáles 16 tiras de las 64 se usan es lo que decide cuántos errores se detectan; para medirlo hace falta la distancia (capítulo 3).[^14]

[^11]: `NOTAS02` pág. 3, sec. 2.2.
[^12]: `NOTAS02` pág. 3, sec. 2.2.
[^13]: `NOTAS02` pág. 3, sec. 2.2.
[^14]: `NOTAS02` pág. 3, sec. 2.2: "Si elegimos convenientemente los códigos asociados a cada objeto estamos en condiciones de detectar errores producidos por el cambio de un bit".

# Capítulo 3 · Distancia

## Contar los bits que cambian

La **distancia** entre dos palabras binarias de igual largo es la cantidad de posiciones en las que sus bits son diferentes. Se calcula haciendo XOR bit a bit y contando los unos del resultado.[^15]

Ejemplo de las Notas, con `01101` y `10110`:[^16]

> **Figura:** distancia entre `01101` y `10110`, posición por posición

| Posición | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| a | 0 | 1 | 1 | 0 | 1 |
| b | 1 | 0 | 1 | 1 | 0 |
| a XOR b | 1 | 1 | 0 | 1 | 1 |

Hay cuatro unos en el resultado, así que la distancia entre las dos palabras es 4.

> **Paso a paso:**
> 1. Alineá las dos palabras, que tienen que ser del mismo largo.
> 2. Hacé XOR bit a bit: da 1 donde los bits difieren y 0 donde son iguales.
> 3. Contá los unos. Esa cantidad es la distancia.

La distancia cumple tres propiedades, que las Notas no demuestran:[^17]

1. `d(a,b) = d(b,a)`.
2. `d(a,b) = 0` si y solo si `a = b`.
3. `d(a,b) + d(b,c) ≥ d(a,c)` (desigualdad triangular).

## La distancia de un sistema de codificación

La **distancia del código** (o del sistema de codificación) es la mínima distancia que existe entre dos palabras válidas distintas.[^18] Es un número que resume todo el sistema.

> **El docente:** "para tener sistemas que sean capaces de manipular errores, tenemos que tener distancia como mínimo 2" — Clase 03 (2014)[^19]

El sentido es el que dice el docente: si basta con que falle un bit para pasar de un objeto válido a otro válido, el sistema no tolera ninguna falla. Por eso un código con todas las tiras posibles tiene distancia 1 y no detecta nada.

> **Ojo:** la distancia de un código es la **mínima** entre todos los pares de palabras válidas, no la distancia entre dos palabras cualesquiera. Un par muy alejado no mejora el sistema; manda el par más cercano.

> **Probá vos:** Examen febrero 2016, pregunta 1 (primera parte): ¿qué se entiende por distancia entre dos representaciones binarias? Solución en Practicar, capítulo 6.

> **Control:** sin mirar la tabla, volvé a calcular la distancia entre `01101` y `10110` y comprobá que da 4. ¿Por qué hace falta que las dos palabras tengan el mismo largo?

[^15]: `NOTAS02` pág. 3, sec. 2.3.
[^16]: `NOTAS02` pág. 3, sec. 2.3: "tienen una distancia 4 (cuatro)".
[^17]: `NOTAS02` pág. 3, sec. 2.3.
[^18]: `NOTAS02` pág. 4, sec. 2.3.
[^19]: Clase 03 (2014) p001 `00:00:18`.

# Capítulo 4 · Detectar y corregir

## Esferas alrededor de cada palabra válida

Sea un código de distancia d y dos palabras válidas A y B. Alrededor de cada una se arma el conjunto de tiras que se obtienen cambiando hasta e bits. Las Notas lo visualizan como esferas en un espacio de n dimensiones, siendo n la cantidad de bits.[^20]

> **Figura:** las esferas de radio e alrededor de dos palabras válidas A y B

```text
        ( A )  <────── d ──────>  ( B )

  Esferas que NO se tocan   →  detecta y además CORRIGE
  Esferas que se tocan,
  pero A no cae dentro de B →  solo DETECTA
  A cae dentro de la esfera
  de B                      →  un error puede dar otra palabra válida: no detecta
```

- Si las esferas no tienen puntos en común, una tira alterada se puede reconocer como perteneciente a una sola palabra válida: se detecta el error y además se puede corregir.
- Si las esferas se tocan pero la esfera de A no incluye a B, se puede detectar pero no corregir.
- Si la esfera de A incluye a B, un error puede convertir una palabra válida en otra válida y el error pasa inadvertido.[^21]

## Las dos condiciones

De ahí salen las dos condiciones de las Notas:[^22]

| Para… | Hace falta | Dicho de otra forma |
|---|---|---|
| Detectar hasta e errores | `e < d` | se detectan hasta `d − 1` errores |
| Corregir hasta e errores | `e < d/2` | se corrigen hasta `⌊(d − 1)/2⌋` errores |

Por ejemplo, para corregir errores de hasta un bit hay que usar un código de distancia 3 por lo menos.[^23]

> **Figura:** qué logra cada distancia, calculado con las dos fórmulas

| Distancia d | Detecta hasta | Corrige hasta | Ejemplo del curso |
|---|---|---|---|
| 1 | 0 | 0 | Código binario sin redundancia |
| 2 | 1 | 0 | Paridad, código 2 de 5 |
| 3 | 2 | 1 | Hamming (7,4) |
| 4 | 3 | 1 | Hamming (7,4) con paridad global |

> **Idea clave:** con distancia d se detectan `d − 1` errores y se corrigen `⌊(d − 1)/2⌋`. Detectar es más barato que corregir: para corregir un bit hace falta distancia 3, para detectarlo alcanza con 2.

> **Ojo:** "detectar" y "corregir" son preguntas distintas y se contestan con fórmulas distintas. El examen de julio 2026 (pregunta 4 b) pregunta cuántos errores detecta Hamming (7,4) cuando se usa solo para detectar: la respuesta sale de `e < d` con `d = 3`, o sea 2, y no de la cuenta de corregir (capítulo 10).[^24]

> **Probá vos:** Taller 1 (2026), ejercicio 2: con paridad simple, ¿cuántos errores detecta?, ¿cuántos corrige?, ¿cuál es su distancia? Solución en Practicar, capítulo 6.

> **Control:** ¿por qué un código de distancia 3 detecta 2 errores pero corrige solo 1? Contestá con las dos fórmulas.

[^20]: `NOTAS02` pág. 4, sec. 2.3.
[^21]: `NOTAS02` pág. 4, sec. 2.3: "Si los conjuntos tienen puntos en común no podremos corregir, pero si detectar errores, siempre y cuando dentro del conjunto de puntos asociado al valor A no se incluya al valor B".
[^22]: `NOTAS02` pág. 4, sec. 2.3. La forma equivalente con `d − 1` y `⌊(d − 1)/2⌋` está en la misma página.
[^23]: `NOTAS02` pág. 4, sec. 2.3: "para poder corregir errores de hasta un bit, hay que utilizar un código de distancia 3 por lo menos".
[^24]: Examen julio 2026, pregunta 4 b), y primer parcial 2026, pregunta 4 c). Ver el capítulo 10.

# Capítulo 5 · Paridad

## Un bit más para detectar

La paridad agrega a cada código de n bits un bit nuevo, calculado con los otros, para que la cantidad de unos del código completo sea par (**paridad par**) o impar (**paridad impar**).[^25]

Con la operación XOR el bit se expresa así:[^26]

```text
P = b0 ⊕ b1 ⊕ … ⊕ bn           (paridad par)
P = ( b0 ⊕ b1 ⊕ … ⊕ bn )'      (paridad impar)

Al recuperar el código se evalúa (paridad par):
  P ⊕ b0 ⊕ b1 ⊕ … ⊕ bn         0 → "no hubo error"      1 → "se detectó un error"
```

Dos filas de la letra del Taller de preparación 2024 sirven de ejemplo. `11010101` tiene cinco unos, así que con paridad par su bit de paridad vale 1 y el código completo tiene seis unos. `00110101` tiene cuatro unos, así que su bit de paridad vale 0.[^27]

> **Idea clave:** la paridad convierte un sistema de distancia 1 en uno de distancia 2: detecta un error de un bit y no puede corregirlo, porque no dice cuál bit falló.

> **El docente:** "distancia 2 es capaz de detectar el error de un bit" — Clase 03 (2014)[^28]

## Lo que la paridad no ve

Aunque el bit recalculado coincida con el recibido, no se puede afirmar que no hubo error. Si cambian a la vez dos bits, o cualquier cantidad par, la paridad no lo reporta.[^29]

Los sistemas con detección o corrección funcionan bien dentro de ciertos límites, si se cumplen dos hipótesis:[^30]

1. La probabilidad de que falle un bit es baja.
2. Las fallas de bits son independientes: que un bit falle no tiene relación con la falla de otro.

Con esas hipótesis la probabilidad de que fallen dos bits a la vez es el cuadrado de la probabilidad de que falle uno, un valor muy bajo, y la paridad funciona bien.

| Medio | ¿Se cumple la hipótesis de independencia? | Qué conviene |
|---|---|---|
| Memorias RAM de las computadoras modernas | Sí | Paridad, Hamming |
| Almacenamiento en serie (discos magnéticos y ópticos) | No: un bit fallado arrastra a su vecino | Checksum, CRC |
| Transmisión de datos en serie | No | Checksum, CRC |

En los medios seriales son especialmente relevantes los errores en ráfaga, varios bits contiguos alterados a la vez, para los cuales una sola paridad es insuficiente.[^31]

> **El docente:** "los códigos de Hamming o la paridad son apropiados para sistemas de bancos de memoria" — Clase 03 (2014)[^32]

> **Ojo:** "el bit de paridad coincide" no significa "no hubo error". Significa que no se detectó ninguno, que no es lo mismo cuando fallan dos bits.

> **Probá vos:** Parcial 2013, pregunta 1: explicá cómo funciona el bit de paridad y si es apropiado en discos magnéticos. Solución en Practicar, capítulo 6.

> **Control:** si el bit de paridad recalculado coincide con el recibido, ¿se puede asegurar que no hubo errores? ¿Por qué?

[^25]: `NOTAS02` pág. 5, sec. 2.5.
[^26]: `NOTAS02` pág. 6, sec. 2.5.
[^27]: Taller 110,1 (preparación del primer parcial, 2024), problema 2, pág. 2 (`Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2024/Taller_Preparacion_Primer_Parcial.pdf`): filas `11010101` con bit de paridad `1` y `00110101` con bit de paridad `0`.
[^28]: Clase 03 (2014) p002 `00:05:19`.
[^29]: `NOTAS02` pág. 6, sec. 2.5.
[^30]: `NOTAS02` pág. 6, sec. 2.5.
[^31]: `NOTAS02` pág. 6, sec. 2.5; Clase 03 (2014) p002 `00:05:19`.
[^32]: Clase 03 (2014) p002 `00:05:19`.

# Capítulo 6 · Paridad horizontal y vertical

## Corregir con filas y columnas

Cuando se guardan o transmiten varias palabras juntas, cada palabra de n bits lleva su bit de paridad (**paridad horizontal**) y cada n palabras se agrega una palabra de paridad, el XOR bit a bit de todas, incluidos los bits de paridad horizontal (**paridad vertical**).[^33]

> **Figura:** bloque de n = 8 palabras con paridad horizontal y vertical

| | b0 | b1 | b2 | b3 | b4 | b5 | b6 | b7 | Paridad horizontal |
|---|---|---|---|---|---|---|---|---|---|
| Palabra a | a0 | a1 | a2 | a3 | a4 | a5 | a6 | a7 | ah |
| Palabra b | b0 | b1 | b2 | b3 | b4 | b5 | b6 | b7 | bh |
| … | … | … | … | … | … | … | … | … | … |
| Paridad vertical | v0 | v1 | v2 | v3 | v4 | v5 | v6 | v7 | vh |

Las fórmulas de las Notas son `ah = a0 ⊕ a1 ⊕ … ⊕ a7` (y lo mismo para b, c, d, e, f, g y h) y `vi = ai ⊕ bi ⊕ … ⊕ hi` para `i = 0, 1, …, 7, h`.[^34]

> **Idea clave:** si falla la paridad de una sola fila y de una sola columna, el bit erróneo está en la intersección de las dos y se corrige invirtiéndolo.

La respuesta oficial del examen de febrero 2018 lo justifica: si ocurre un error en un bit de datos, el bit de paridad de su fila y el de su columna dan un valor distinto del calculado originalmente, y como el bit con error se eligió al azar, el código corrige cualquier error de un bit.[^35]

> **El docente:** "Eso me da mejor tolerancia a las fallas de más de un bit" — Clase 03 (2014)[^36]

> **Probá vos:** Examen febrero 2018, pregunta 3: un código de paridad horizontal+vertical de 6×6 bits de datos, ¿puede corregir errores de 1 bit? Justificá. Solución en Practicar, capítulo 6.

> **Control:** si falla la paridad de una sola fila y de una sola columna, ¿dónde está el bit erróneo y qué se hace con él?

[^33]: `NOTAS02` págs. 6–7, sec. 2.5.
[^34]: `NOTAS02` pág. 7, sec. 2.5.
[^35]: `solExAC201802.pdf` pág. 3, "Respuesta Pregunta 3" (`Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2018/`).
[^36]: Clase 03 (2014) p002 `00:05:19`: el docente habla de combinar paridad vertical con paridad horizontal, que "me da mejor tolerancia a las fallas de más de un bit".

# Capítulo 7 · El código 2 de 5

## Palabras con exactamente dos unos

Hay otra forma de lograr redundancia: en vez de agregar un bit de control a una representación previa, se define desde el principio un conjunto restringido de palabras válidas. El código 2 de 5 es el ejemplo de esta segunda estrategia.[^37]

En el 2 de 5 cada palabra válida mide 5 bits y tiene exactamente dos unos. Hay `C(5,2) = 10` formas de elegir dónde van los dos unos, y alcanzan para los diez dígitos decimales:[^38]

> **Figura:** código 2 de 5 para los dígitos decimales

| Dígito | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| Palabra | `01100` | `11000` | `10100` | `10010` | `10001` | `01010` | `01001` | `00110` | `00101` | `00011` |

> **El docente:** "Que siempre hay dos unos en cualquiera de los códigos posibles. Eso nos otorga la capacidad de tener distancia 2 y, por tanto, es capaz de detectar errores." — Clase 03 (2014)[^39]

## Por qué detecta y por qué no corrige

Dos palabras válidas difieren al menos en dos bits (por ejemplo `11000` y `10100`), porque para pasar de una a otra hay que cambiar como mínimo un 1 por un 0 y un 0 por un 1. Por eso la distancia es 2.[^40]

- Un error de un solo bit deja una palabra con uno o con tres unos, que no es válida: se detecta.
- El código no corrige, porque la tira recibida no dice cuál de las palabras vecinas era.
- Algunos errores de dos bits convierten una palabra válida en otra válida y no se detectan.

Ejemplo de las Notas, a partir de `10100`:[^41]

| Qué pasa | Palabra recibida | Unos | Resultado |
|---|---|---|---|
| Cambia un bit | `11100` | 3 | Se detecta el error |
| Cambian dos bits | `10010` | 2 | Es otra palabra válida (el 3): el error no se detecta |

> **Ojo:** distancia 2 no quiere decir "detecta dos errores". Detecta hasta `d − 1 = 1`. El ejemplo de arriba muestra justamente un error de dos bits que pasa.

## Código de barras Entrelazado 2 de 5

Una aplicación práctica es el código de barras Entrelazado 2 de 5. Los dígitos se codifican de a pares: las barras oscuras representan un dígito y los espacios claros intercalados representan el otro. En cada grupo de cinco elementos hay exactamente dos anchos y tres estrechos.[^42]

> **Figura:** barras de cada dígito, donde f es una barra fina y A es una ancha

| Dígito | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| Barras | `ffAAf` | `AfffA` | `fAffA` | `AAfff` | `ffAfA` | `AfAff` | `fAAff` | `fffAA` | `AffAf` | `fAfAf` |

Para representar la pareja 12, el dígito 1 se codifica como `AfffA` en las barras oscuras y el dígito 2 como `fAffA` en los espacios claros, y se intercalan ambos patrones. Al comienzo del código se alternan barras finas oscuras y claras para indicar el inicio.[^43]

> **Probá vos:** Examen diciembre 2014, pregunta 2.1: ¿qué sistemas corrigen errores? (Hamming, paridad, Entrelazado 2 de 5, paridad horizontal+vertical). Solución en Practicar, capítulo 6.

> **Control:** explicá con el ejemplo de las Notas por qué, partiendo de `10100`, el error de un bit (`11100`) se detecta y el de dos bits (`10010`) no.

[^37]: `NOTAS02` pág. 7, sec. 2.6.
[^38]: `NOTAS02` pág. 7, sec. 2.6.
[^39]: Clase 03 (2014) p002 `00:05:19`.
[^40]: `NOTAS02` pág. 7, sec. 2.6.
[^41]: `NOTAS02` pág. 7, sec. 2.6: "10100 es válido. Si un bit cambia y se recibe 11100 [...]. En cambio, si dos bits cambian y se recibe 10010, el resultado vuelve a ser una palabra válida".
[^42]: `NOTAS02` pág. 8, sec. 2.6.
[^43]: `NOTAS02` pág. 8, sec. 2.6.

# Capítulo 8 · Cuántos bits de redundancia

## La condición `2ᵖ ≥ p + k + 1`

Para generar un código de distancia 3 para objetos representables en k bits hacen falta p bits adicionales, llamados bits de redundancia o de paridad, que cumplan `2ᵖ ≥ p + k + 1`.[^44]

El razonamiento es una cuenta de combinaciones:[^45]

| Parte | Qué cuenta |
|---|---|
| `2ᵖ` | Las combinaciones que generan los p bits de paridad |
| `p + k` | Los bits del código completo (el original más la redundancia): cualquiera puede ser el errado |
| `+ 1` | Una combinación más, para indicar que no hay error |

Ejemplo de las Notas, una memoria de 16 bits que corrige errores de 1 bit: `2⁵ = 32 ≥ 5 + 16 + 1 = 22`, así que se agregan 5 bits de redundancia.[^46]

> **Figura:** bits de paridad p para cada tamaño de dato k

| k (bits de datos) | p (bits agregados) | Código completo `p + k` | Relación p/k |
|---|---|---|---|
| 4 | 3 | 7 | 75 % |
| 8 | 4 | 12 | 50 % |
| 16 | 5 | 21 | 31,25 % |
| 32 | 6 | 38 | 18,75 % |
| 64 | 7 | 71 | 10,94 % |
| 128 | 8 | 136 | 6,25 % |

Las columnas k y p son las de la tabla de las Notas. Las otras dos se calcularon acá y se verificaron.[^47]

> **Idea clave:** la cantidad relativa de bits que hay que agregar disminuye al aumentar el tamaño del dato. Por eso en computadoras de 32 o 64 bits es más frecuente encontrar memorias ECC.

Las memorias ECC (*Error Correcting Code*) detectan y corrigen un bit fallado. Son habituales en servidores, centros de datos y sistemas que priorizan la disponibilidad. Una organización común es SECDED (*Single Error Correction, Double Error Detection*): corrige un error de un bit y detecta errores de dos bits.[^48]

> **Paso a paso:**
> 1. Tomá k, la cantidad de bits de datos.
> 2. Probá p = 1, 2, 3, … hasta que `2ᵖ ≥ p + k + 1`.
> 3. El primer p que cumple es la cantidad de bits de paridad.
> 4. El código completo mide `p + k` bits.

> **Control:** con k = 16, comprobá que p = 5 alcanza (`32 ≥ 22`) y que p = 4 no (`16 < 21`).

[^44]: `NOTAS02` págs. 4–5, sec. 2.4.
[^45]: `NOTAS02` pág. 5, sec. 2.4.
[^46]: `NOTAS02` pág. 5, sec. 2.4 (ejemplo de la memoria de 16 bits).
[^47]: Tabla de k y p: `NOTAS02` pág. 5, sec. 2.4. Cálculo propio verificado (c): `Proyecto/Verificaciones/02_Codigos_y_errores/verif_02.py` (el p mínimo de cada k y las relaciones p/k).
[^48]: `NOTAS02` pág. 5, sec. 2.4.

# Capítulo 9 · Código de Hamming (7,4)

## Dónde va cada bit

Los códigos de Hamming son una forma práctica de generar códigos de distancia 3. Las Notas los explican con el caso de 16 objetos representados en binario con 4 bits, `a4 a3 a2 a1`: hacen falta tres bits de redundancia `p3 p2 p1`, porque `2³ = 8 ≥ 3 + 4 + 1 = 8`.[^49]

> **El docente:** "Los códigos de Hamming también parten de un sistema de codificación con distancia 1 y lo convierten en un sistema de codificación con distancia 3." — Clase 03 (2014)[^50]

El código completo tiene 7 bits y se arma en este orden:[^51]

```text
a4 a3 a2 p3 a1 p2 p1
```

Los bits de paridad quedan en las posiciones que son potencias de 2. Contando desde la derecha, `p1` es la posición 1, `p2` la 2, `a1` la 3, `p3` la 4, `a2` la 5, `a3` la 6 y `a4` la 7.

> **Figura:** posiciones del código y bits que cubre cada ecuación de paridad

| Posición | 7 | 6 | 5 | 4 | 3 | 2 | 1 |
|---|---|---|---|---|---|---|---|
| Bit | a4 | a3 | a2 | p3 | a1 | p2 | p1 |
| s0 (cubre las posiciones con el bit 0 en 1) | x | | x | | x | | x |
| s1 (cubre las posiciones con el bit 1 en 1) | x | x | | | x | x | |
| s2 (cubre las posiciones con el bit 2 en 1) | x | x | x | x | | | |

La tabla se lee así: si se reemplazan las x por 1 y se lee `s2 s1 s0` en binario, se obtiene la posición del bit. Esa es la propiedad que hace funcionar al código.[^52]

## Codificar

Los bits de paridad se calculan con XOR de los bits de datos que cubren:[^53]

```text
p1 = a4 ⊕ a2 ⊕ a1
p2 = a4 ⊕ a3 ⊕ a1
p3 = a4 ⊕ a3 ⊕ a2
```

> **Paso a paso:**
> 1. Escribí los cuatro bits de datos como `a4 a3 a2 a1`.
> 2. Calculá `p1`, `p2` y `p3` con las tres ecuaciones.
> 3. Armá la palabra en el orden `a4 a3 a2 p3 a1 p2 p1`.

Ejemplo resuelto, el del examen de diciembre 2014 (pregunta 2.2): codificar `1001`. Con `a4 a3 a2 a1 = 1 0 0 1`:[^54]

```text
p1 = a4 ⊕ a2 ⊕ a1 = 1 ⊕ 0 ⊕ 1 = 0
p2 = a4 ⊕ a3 ⊕ a1 = 1 ⊕ 0 ⊕ 1 = 0
p3 = a4 ⊕ a3 ⊕ a2 = 1 ⊕ 0 ⊕ 0 = 1

Palabra (a4 a3 a2 p3 a1 p2 p1):  1 0 0 1 1 0 0   →   1001100
```

La solución oficial del examen da `1001100`.

## Decodificar y corregir

Al recibir la palabra se calculan tres bits de verificación, uno por cada bit de paridad:[^55]

```text
s0 = p1 ⊕ a4 ⊕ a2 ⊕ a1
s1 = p2 ⊕ a4 ⊕ a3 ⊕ a1
s2 = p3 ⊕ a4 ⊕ a3 ⊕ a2
S  = s2 s1 s0   (el número S, en binario)
```

Si `S = 0` no hay error (por lo menos para este sistema de codificación). Si `S ≠ 0`, el número indica la posición del bit errado, **contando desde la derecha y empezando en 1**, o sea `p1` es la posición 1. Para reconstruir el valor correcto se invierte ese bit.[^56]

> **Figura:** decodificación de una palabra Hamming (7,4)

```mermaid
flowchart TD
    A["Recibir la palabra de 7 bits"] --> B["Calcular s0, s1, s2"]
    B --> C{"S = 0 ?"}
    C -->|"Sí"| D["No hay error:<br/>los datos son a4 a3 a2 a1"]
    C -->|"No"| E["Invertir el bit<br/>en la posición S"]
    E --> F["Tomar a4 a3 a2 a1<br/>de la palabra corregida"]
```

Ejemplo resuelto, el del examen de julio 2026 (pregunta 4 a): se recibe `1011110`. Los bits son `a4 a3 a2 p3 a1 p2 p1 = 1 0 1 1 1 1 0`:[^57]

```text
s0 = p1 ⊕ a4 ⊕ a2 ⊕ a1 = 0 ⊕ 1 ⊕ 1 ⊕ 1 = 1
s1 = p2 ⊕ a4 ⊕ a3 ⊕ a1 = 1 ⊕ 1 ⊕ 0 ⊕ 1 = 1
s2 = p3 ⊕ a4 ⊕ a3 ⊕ a2 = 1 ⊕ 1 ⊕ 0 ⊕ 1 = 1

S = 111 = 7  →  hay un error en el bit 7 (a4)
Palabra corregida: 1011110 → 0011110      Datos: a4 a3 a2 a1 = 0011
```

> **Control:** el resultado `S = 111` es 7. La posición 7 es la de `a4`, el primer bit de la izquierda: se invierte ese bit y los datos son `0011`.

## Por qué es de distancia 3

La elección de las posiciones de los bits de datos y de paridad determina las propiedades del código. La respuesta oficial del primer parcial 2026 lo explica así: cada bit del mensaje original participa en el cálculo de al menos dos de los bits de paridad, de modo que al cambiar un bit del mensaje cambian al menos tres bits del código (el bit cambiado y al menos dos de paridad). Por eso la distancia es 3.[^58]

> **Idea clave:** Hamming (7,4) tiene distancia 3: corrige 1 error y, si se usa solo para detectar, detecta 2.

> **Ojo:** cuidado con el orden de los bits. Los datos son `a4 a3 a2 a1`, pero en la palabra los bits de paridad se intercalan (`a4 a3 a2 p3 a1 p2 p1`). Si se leen los datos de corrido, saltándose las posiciones 4, 2 y 1, es fácil confundirse.

> **Ojo:** la solución oficial del examen de julio 2025 tiene una errata de rótulo: la segunda codificación se titula `H7,4 (0110) = 1010010` pero corresponde a la entrada `1010`. El resultado `1010010` es el correcto para `1010`.[^59]

> **Probá vos:** Parcial 2017, pregunta 1: se recibe `0000101` con Hamming (7,4) de un dígito BCD, con a lo sumo un error. ¿Qué dígito se envió? Solución en Practicar, capítulo 6.

> **Probá vos:** Examen diciembre 2021, pregunta 2: decodificar `0x12`, `0x3D` y `0x52` (paquetes Hamming de 4 bits de datos), indicando el dato y la corrección. Solución en Practicar, capítulo 6.

> **Preguntado en:** examen diciembre 2014 (P2.2), febrero 2016 (P1), diciembre 2021 (P2), febrero 2024 (P1), julio 2025 (P2), julio 2026 (P4) y primer parcial 2026 (P4).

[^49]: `NOTAS02` págs. 8–9, sec. 2.7.
[^50]: Clase 03 (2014) p002 `00:05:19`.
[^51]: `NOTAS02` pág. 9, sec. 2.7.
[^52]: `NOTAS02` pág. 9, sec. 2.7: "la tabla que utilizamos permite reconocer la posición de cada dígito si reemplazamos las x por 1 y leemos el número S2S1S0 en binario".
[^53]: `NOTAS02` pág. 9, sec. 2.7.
[^54]: Letra: `letExAC201412.pdf` pág. 1, pregunta 2. Solución oficial: `solExAC201412.pdf` pág. 3, "Utilizando código de Hamming 1001 queda de la siguiente forma: 1001100" (`Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2014/`). El desarrollo de las tres ecuaciones es propio y está verificado en `verif_02.py`.
[^55]: `NOTAS02` pág. 9, sec. 2.7.
[^56]: `NOTAS02` pág. 9, sec. 2.7: el bit 1 es el de más a la derecha, o sea `p1`.
[^57]: `solExAC202607.pdf` pág. 7, "Solución Pregunta 4 a)" (`Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2026/`).
[^58]: `solPrimerParcialAC2026.pdf` pág. 6, "Solución Pregunta 4 a)" (`Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2026/`). Distancia mínima comprobada por fuerza bruta en `verif_02.py`: 3.
[^59]: `solExAC202507.pdf` pág. 4, solución de la pregunta 2 c) (`Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2025/`). La corrección está verificada en `verif_02.py`.

# Capítulo 10 · Hamming con paridad global (SECDED)

## Un bit más y la distancia sube a 4

Si a la palabra de Hamming (7,4) se le agrega un bit de paridad calculado como el XOR de los 7 bits, se obtiene un código de 8 bits. La pregunta es qué distancia tiene el nuevo sistema. El primer parcial 2026 la hace en tres partes, y su solución oficial las contesta con este razonamiento.[^60]

> **Figura:** las tres preguntas del primer parcial 2026 (pregunta 4) y su respuesta oficial

| Parte | Pregunta | Respuesta | Por qué |
|---|---|---|---|
| a) | Distancia de Hamming (7,4) | 3 | Al cambiar un bit del mensaje cambian al menos 3 bits del código: el bit cambiado y al menos dos de paridad |
| b) | Distancia con el nuevo bit de paridad (XOR de los 7 bits) | 4 | Cambia al menos un bit más: si se modifica un número impar de bits, el bit de paridad agregado se invierte |
| c) | Errores que detecta, si se usa solo para detectar | 3 | Un código de distancia d detecta hasta `d − 1` errores |

La solución agrega un detalle sobre el caso par: aunque cambiaran cuatro bits del código de Hamming (7,4) (el caso en que se invierte `a4` junto con sus tres bits de paridad), la distancia seguiría siendo cuatro, porque al modificarse un número par de bits no cambia la paridad agregada.[^61]

> **Idea clave:** agregar un bit de paridad global sube la distancia de 3 a 4. Con distancia 4 y usado solo para detectar, se detectan hasta 3 errores.

## Qué es SECDED

SECDED (*Single Error Correction, Double Error Detection*) es la organización que las Notas mencionan para las memorias ECC: corrige un error de un bit y detecta errores de dos bits dentro del código.[^62]

> **Ojo:** no confundir las dos lecturas. Hamming (7,4), de distancia 3, detecta 2 errores si se lo usa solo para detectar (examen julio 2026, pregunta 4 b). SECDED es la organización que, según las Notas, corrige un error de un bit y detecta errores de dos bits.

> **Preguntado en:** primer parcial 2026, pregunta 4; examen julio 2026, pregunta 4 b) (detección con Hamming (7,4)).

> **Probá vos:** Primer parcial 2026, pregunta 4: calculá la distancia de Hamming (7,4), la del código con paridad global y cuántos errores detecta. Solución en Practicar, capítulo 6.

[^60]: `solPrimerParcialAC2026.pdf` pág. 6, "Solución Pregunta 4" (letra en la pág. 1). La distancia mínima de 3 y la de 4 se comprobaron por fuerza bruta sobre las 16 palabras en `verif_02.py`.
[^61]: `solPrimerParcialAC2026.pdf` pág. 6, "Solución Pregunta 4 b)".
[^62]: `NOTAS02` pág. 5, sec. 2.4.

# Capítulo 11 · Checksum

## Sumar para detectar ráfagas

Cuando los errores aparecen varios bits seguidos, la paridad y Hamming no alcanzan, y se usan métodos pensados para errores múltiples o en ráfaga. Un error en ráfaga es que fallen varios bits contiguos en forma simultánea.[^63]

El más simple es el **código de verificación de suma**, o *checksum*: al conjunto de códigos binarios que se guardan o transmiten se le agrega un código adicional, la suma binaria de todos, módulo `2ⁿ`, siendo n la cantidad de bits de cada código.[^64]

> **Paso a paso:**
> 1. Tomá los códigos del bloque, todos de n bits.
> 2. Sumalos como números binarios.
> 3. Descartá los bits que sobran por encima de los n menos significativos (suma módulo `2ⁿ`).
> 4. Agregá el resultado al final del bloque.

Ejemplo de las Notas: el mensaje `Hola!!` son seis caracteres en ASCII de 8 bits.[^65]

> **Figura:** checksum del mensaje `Hola!!`

| Carácter | ASCII de 8 bits |
|---|---|
| `H` | `01001000` |
| `o` | `01101111` |
| `l` | `01101100` |
| `a` | `01100001` |
| `!` | `00100001` |
| `!` | `00100001` |
| Suma | `111000110` |
| Checksum (8 bits menos significativos) | `11000110` |

El mensaje transmitido es entonces `01001000 01101111 01101100 01100001 00100001 00100001 11000110`.[^66]

> **El docente:** "Fíjense en que solamente puedo detectar. Es imposible, mediante esta técnica, corregir" — Clase 03 (2014)[^67]

La suma ayuda con las ráfagas porque los errores se arrastran de una columna a la siguiente: si cambian dos bits de la misma columna, esa columna no cambia, pero se arrastra un 1 a la columna siguiente y el resultado se altera.[^68]

> **Ojo:** el checksum es simple de implementar pero no muy efectivo: hay combinaciones de bits erróneos que dan el mismo checksum.[^69]

> **Control:** ¿por qué el checksum detecta pero no corrige?

[^63]: `NOTAS02` págs. 9–10, sec. 2.8.
[^64]: `NOTAS02` pág. 10, sec. 2.8.
[^65]: `NOTAS02` pág. 10, sec. 2.8. Las sumas están verificadas en `verif_02.py`: los ocho bits menos significativos de `111000110` son `11000110`.
[^66]: `NOTAS02` pág. 10, sec. 2.8.
[^67]: Clase 03 (2014) p003 `00:10:22`.
[^68]: Clase 03 (2014) p003 `00:10:22`.
[^69]: `NOTAS02` pág. 10, sec. 2.8: "es fácil ver que hay combinaciones de bits erróneos que computan el mismo checksum".

# Capítulo 12 · CRC

## División de polinomios

El código de redundancia cíclica (CRC) es un código para errores en ráfaga muy difundido, basado en la aritmética de módulo aplicada a polinomios.[^70]

> **El docente:** "Genéricamente lo que hacen es detectar cambios. Por lo tanto, si detectan cambios, detectan errores." — Clase 03 (2014)[^71]

Se arma así:[^72]

> **Paso a paso:**
> 1. Un mensaje de m bits es un polinomio `M(x)` de grado `m − 1`, con los bits como coeficientes.
> 2. Se elige un polinomio generador `G(x)` de grado r, con coeficientes 0 o 1. Es característico del sistema.
> 3. Se divide `xʳ·M(x)` entre `G(x)`: `xʳ·M(x) = Q(x)·G(x) + R(x)`.
> 4. Se transmite `T(x) = xʳ·M(x) − R(x)`, que es divisible por `G(x)`.
> 5. El receptor comprueba que `T(x)` sea divisible por `G(x)`.

Los primeros m bits de `T(x)` son los de `M(x)`, porque `R(x)` es a lo sumo de grado `r − 1`. El resto agrega r bits al mensaje y es el CRC.[^73]

## Qué ráfagas detecta

La elección del generador no es un tema menor. Los sistemas CRC con polinomios `G(x)` de grado r que tienen término independiente pueden detectar errores de ráfagas de hasta r bits. Son muy buenos para ráfagas, pero no tanto para errores aislados que aparezcan más de una vez en el mensaje.[^74]

> **Figura:** polinomios generadores que mencionan las Notas

| Nombre | Polinomio | Origen |
|---|---|---|
| CRC-16-IBM | `x¹⁶ + x¹⁵ + x² + 1` | IBM, para su protocolo de comunicaciones Bisync |
| CRC-16-CCITT | `x¹⁶ + x¹² + x⁵ + 1` | CCITT (hoy UIT), para el protocolo X.25 entre otros |

También existen polinomios para calcular CRC de 32 y 64 bits.[^75]

> **Idea clave:** el CRC es una versión más elaborada del checksum. Detecta cambios, es efectivo con errores en ráfaga y pierde efectividad con errores salteados.[^76]

Lo más interesante del método es que, a pesar de las apariencias, es sencillo de implementar, incluso en hardware, porque los coeficientes son binarios.[^77]

> **Control:** ¿qué ráfagas detecta un CRC cuyo generador tiene grado r y término independiente?

[^70]: `NOTAS02` pág. 10, sec. 2.9.
[^71]: Clase 03 (2014) p004 `00:15:24`.
[^72]: `NOTAS02` págs. 10–11, sec. 2.9.
[^73]: `NOTAS02` pág. 11, sec. 2.9.
[^74]: `NOTAS02` pág. 11, sec. 2.9.
[^75]: `NOTAS02` pág. 11, sec. 2.9.
[^76]: Clase 03 (2014) p004 `00:15:24`: "Y también son efectivos si los errores son en ráfaga. Si los errores son salteados, pierden la efectividad."
[^77]: `NOTAS02` pág. 11, sec. 2.9.

# Capítulo 13 · ¿Qué mecanismo uso?

## Según el patrón de fallas

Los sistemas de protección se eligen según el patrón de fallas que se espera y el nivel de confiabilidad que se necesita.[^78] La primera pregunta es si los bits fallan de a uno y de forma independiente, o en ráfaga.

> **Figura:** qué mecanismo corresponde a cada situación

```mermaid
flowchart TD
    A["¿Cómo fallan los bits?"] --> B{"Independientes<br/>y de a uno"}
    A --> C{"En ráfaga"}
    B -->|"Alcanza detectar"| P["Paridad o 2 de 5<br/>(d = 2)"]
    B -->|"Hay que corregir"| H["Hamming (d = 3)<br/>o SECDED (d = 4)"]
    B -->|"Bloque de palabras"| HV["Paridad horizontal<br/>+ vertical (corrige 1 bit)"]
    C -->|"Mecanismo simple"| CS["Checksum"]
    C -->|"Más robusto"| CR["CRC"]
```

## Comparación

> **Figura:** mecanismos del módulo, qué logran y dónde se usan

| Mecanismo | Idea | Detecta | Corrige | Dónde se usa |
|---|---|---|---|---|
| Paridad simple | Un bit más para que la cantidad de unos sea par o impar | 1 bit (y cualquier cantidad impar) | No | Memorias (fallas independientes) |
| Paridad horizontal+vertical | Paridad por palabra y una palabra de paridad por bloque | Errores en la fila y columna que fallan | 1 bit (en la intersección) | Bloques de varias palabras |
| 2 de 5 | Solo cinco bits con exactamente dos unos | 1 bit | No | Dígitos decimales, código de barras |
| Hamming (7,4) | Tres bits de paridad en posiciones potencia de 2 | 2 errores si solo detecta | 1 bit | Memorias |
| Hamming con paridad global (SECDED) | Hamming más un bit de paridad de los 7 | 3 errores si solo detecta | 1 bit (y detecta 2) | Memorias ECC de servidores |
| Checksum | Suma de los códigos del bloque, módulo `2ⁿ` | Ráfagas | No | Discos y transmisión |
| CRC | Resto de dividir polinomios | Ráfagas de hasta r bits | No | Discos y transmisión |

Las filas de paridad, 2 de 5 y paridad horizontal+vertical se contestan en el examen de diciembre 2014 (pregunta 2.1): Hamming sí corrige, paridad no, Entrelazado 2 de 5 no y paridad horizontal+vertical sí.[^79]

> **Control:** para cada fila de la tabla, ¿cuántos bits de error detecta y cuántos corrige, según lo visto en los capítulos 4 a 12?

[^78]: `NOTAS02` pág. 6, sec. 2.5: "los sistemas modernos seleccionan mecanismos de protección de acuerdo con el patrón de fallas esperado y el nivel de confiabilidad requerido".
[^79]: `solExAC201412.pdf` pág. 3, solución de la pregunta 2 (`Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2014/`). Dónde se usa cada mecanismo: `NOTAS02` págs. 5–10, y Clase 03 (2014) p002 y p003.

# Capítulo 14 · Ficha de repaso

## Todo en una página

> **Figura:** las fórmulas y los datos que se usan en el examen

| Tema | Qué recordar |
|---|---|
| Distancia entre dos palabras | Cantidad de unos del XOR bit a bit |
| Distancia de un código | La mínima entre dos palabras válidas |
| Detectar e errores | `e < d` (hasta `d − 1`) |
| Corregir e errores | `e < d/2` (hasta `⌊(d − 1)/2⌋`) |
| Bits de paridad | `2ᵖ ≥ p + k + 1` |
| Paridad simple | `d = 2`: detecta un bit, no corrige |
| 2 de 5 | Cinco bits con dos unos, diez palabras, `d = 2` |
| Hamming (7,4) | `a4 a3 a2 p3 a1 p2 p1`, `d = 3`, corrige 1 y detecta 2 (solo detectando) |
| Hamming + paridad global | `d = 4`, detecta 3 (solo detectando) |
| Checksum | Suma módulo `2ⁿ` de los códigos; detecta ráfagas, no corrige |
| CRC | Resto polinómico; detecta ráfagas de hasta r bits |

> **Figura:** ecuaciones de Hamming (7,4), con paridad par

| Paridad al codificar | Verificación al recibir | Posiciones que cubre |
|---|---|---|
| `p1 = a4 ⊕ a2 ⊕ a1` | `s0 = p1 ⊕ a4 ⊕ a2 ⊕ a1` | 1, 3, 5, 7 |
| `p2 = a4 ⊕ a3 ⊕ a1` | `s1 = p2 ⊕ a4 ⊕ a3 ⊕ a1` | 2, 3, 6, 7 |
| `p3 = a4 ⊕ a3 ⊕ a2` | `s2 = p3 ⊕ a4 ⊕ a3 ⊕ a2` | 4, 5, 6, 7 |

Si `S = s2 s1 s0 = 0` no hay error; si no, se invierte el bit de la posición `S`, contando desde la derecha y empezando en 1.

## Errores críticos

> **Figura:** los errores que más cuestan y cómo evitarlos

| Error | Cómo evitarlo |
|---|---|
| Decir que la paridad corrige | Detecta un bit; no sabe cuál falló. Distancia 2. |
| Creer que paridad coincidente significa "sin error" | Dos errores (o cualquier cantidad par) pasan inadvertidos. |
| Confundir detectar con corregir | Detectar `d − 1`; corregir `⌊(d − 1)/2⌋`. |
| Leer las posiciones de izquierda a derecha | En Hamming se cuenta desde la derecha empezando en 1: `p1` es la posición 1. |
| Ubicar mal los bits de paridad | Van en las posiciones 1, 2 y 4 (potencias de 2), no al final. |
| Decir que el checksum o el CRC corrigen | Solo detectan. |

> **Control:** cerrá este cuadernillo, contestá por escrito las preguntas de autoevaluación de Practicar sin mirar, y recién después compará con las respuestas. Si una no sale, volvé al capítulo que corresponde y repetila más tarde.
