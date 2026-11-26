---
modulo: "01"
titulo: "Sistemas de Numeración"
edicion: "Practicar"
bajada: "Ejercicios reales de conversión de bases, agrupación de dígitos y aritmética, con ayudas decrecientes y soluciones al final."
---

# Capítulo 1 · Cómo usar este cuadernillo

Este cuadernillo trae solo ejercicios reales del curso, con su origen. Las letras van primero y las soluciones al final, separadas, para que se pueda practicar sin verlas. En el examen no se puede usar calculadora ni material, así que las cuentas se hacen a mano.[^1]

## Cómo trabajar

1. Intentar cada ejercicio antes de mirar la ayuda o la solución.
2. Comprobar el resultado con el método inverso (por ejemplo, volver a base 10 con el polinomio característico) antes de ir a las soluciones.
3. Para recuperar de memoria (capítulo 3): cerrar el módulo, contestar por escrito cada pregunta sin mirar y recién después comparar con la respuesta, anotando qué faltó o qué estaba mal. Si una respuesta no sale, se vuelve al tema y la pregunta se repite más tarde, antes de seguir con ejercicios de cálculo.
4. Practicar de manera intercalada: alternar objetivos (un ejercicio de conversión de enteros o fracciones, uno de agrupación de dígitos, uno de aritmética) en lugar de agotar un tipo antes de pasar al siguiente.
5. Cada solución dice de qué tipo es: **(a) oficial** (está en un archivo del curso o en la solución de un libro), **(b) OpenFING** (resuelta en video) o **(c) propia verificada** (elaborada para este material y verificada con cálculo exacto).

## Qué hay en cada capítulo

> **Figura:** recorrido del cuadernillo, de la ayuda máxima a la práctica sin ayuda.

| Capítulo | Qué contiene |
|---|---|
| 2 · Práctica guiada | Cinco niveles con ayuda decreciente, sobre consignas reales |
| 3 · Autoevaluación | Ocho preguntas teóricas para contestar de memoria |
| 4 · Ejercicios | Solo la letra, agrupada por origen: Práctico 0 (2026), Taller 0, exámenes y libros |
| 5 · Simulacro | Tres preguntas reales de exámenes anteriores |
| 6 · Soluciones | Todas las soluciones, en el mismo orden que los ejercicios |
| 7 · Siglas | Siglas, variables y abreviaturas de archivos |

[^1]: Material_Estudio_Personalizado/01_Sistemas_de_Numeracion.md, II.7 (introducción), III.0 (recuperación activa), mapa de actividades de la Parte III (práctica intercalada) y III.6 (condiciones). Las instrucciones de los exámenes EX22, EX23D y EX24 dicen "No puede utilizar material ni calculadora" (pág. 1 de cada uno).

# Capítulo 2 · Práctica guiada

La idea es retirar las ayudas de a poco:

- **Nivel 1:** se ve cada paso con su razón.
- **Nivel 2:** se completa lo que falta.
- **Nivel 3:** hay solo pistas.
- **Nivel 4:** hay una pista por consigna.
- **Nivel 5:** se resuelve una consigna sola.

En cada nivel conviene intentar antes de mirar la ayuda y comprobar el resultado con el método inverso antes de ir al capítulo 6.[^2]

> **Figura:** escalera de ayudas de la práctica guiada, con la consigna real de cada nivel.

| Nivel | Ayuda | Consigna real (origen) | Solución completa (capítulo 6) |
|---|---|---|---|
| 1 | Resuelto completo, con el porqué de cada paso | Práctico 0 (2026), Ej. 4 a); el Ej. 4 b) está resuelto en las soluciones | Ej. 4 |
| 2 | Parcialmente resuelto: primeros pasos y pistas | Práctico 0 (2026), Ej. 4 c) | Ej. 4 |
| 3 | Solo pistas | Práctico 0 (2026), Ej. 4 d) | Ej. 4 |
| 4 | Una pista por consigna | Práctico 0 (2026), Ej. 1 d) y Ej. 2 f) | Ej. 1 y Ej. 2 |
| 5 | Sin ayuda, con una pista mínima | Examen diciembre 2023, Pregunta 1 a) | Examen diciembre 2023 |

## Nivel 1 · Resuelto completo: Ej. 4 a)

> **Origen:** Práctico 0 (2026), Ej. 4 a) · en OpenFING

Consigna: convertir `11,25` a base 2 y a base 16 y determinar si se puede representar de forma exacta.[^3]

Se separa la parte entera de la fraccionaria. La entera se convierte con divisiones sucesivas entre 2 y la fraccionaria con multiplicaciones sucesivas por 2, restando el dígito en cada paso; el método se detiene cuando el residuo fraccionario vale 0. Como `16 = 2⁴`, la base 16 no pide cuentas nuevas: se agrupa de a 4 bits. Para decidir si es exacto se mira la fracción irreducible: `11,25 = 45/4` y `4 = 2²` solo tiene el factor primo 2, que divide a 2 y a 16 (criterio de los factores primos), así que es finita en las dos bases.

> **Figura:** Ej. 4 a) resuelto paso a paso, base 2 y base 16.

```text
Consigna: 11,25 a base 2 y a base 16; ¿exacto?

Parte entera (divisiones entre 2; los restos se leen de abajo hacia arriba):
  11 = 2·5 + 1      a₀ = 1
   5 = 2·2 + 1      a₁ = 1
   2 = 2·1 + 0      a₂ = 0
   1 = 2·0 + 1      a₃ = 1          ⇒   11 = 1011₂

Parte fraccionaria (multiplicaciones por 2; se resta el dígito entero):
  0,25 × 2 = 0,50   → dígito 0      residuo 0,50
  0,50 × 2 = 1,00   → dígito 1      residuo 0      ⇒ termina (residuo fraccionario = 0)
                                                     ⇒   0,25 = 0,01₂

Control con el polinomio:  0·2⁻¹ + 1·2⁻² = 1/4 = 0,25   ✔
Base 2:   11,25 = 1011,01₂        finita: exacto

Base 16 (16 = 2⁴: grupos de 4 bits desde la coma, completando con ceros a la derecha):
  1011,01₂ = 1011,0100₂   →   B , 4       ⇒   11,25 = B,4₁₆       exacto
```

El ítem b) (`16,16`) está resuelto paso a paso en el capítulo 6 (Ej. 4). Conviene mirarlo como ejemplo de lo que cambia cuando la fracción no termina: aparece un período y hay que decidir cómo cortar y cómo escribir el resultado.

## Nivel 2 · Parcialmente resuelto: Ej. 4 c)

> **Origen:** Práctico 0 (2026), Ej. 4 c) · en OpenFING

Consigna: convertir `0,0001` a base 2 y a base 16 y determinar si se puede representar de forma exacta. Los primeros pasos están hechos y el resto lo completa quien estudia.[^4]

La parte entera es 0. La fracción se convierte multiplicando por 2 y restando el dígito entero en cada paso. Los productos marcados con `?` quedan para completar.

> **Figura:** multiplicaciones sucesivas de 0,0001 por 2, con los últimos pasos por completar.

| Paso | Fracción | × 2 | Dígito |
|---|---|---|---|
| 1 | 0,0001 | 0,0002 | 0 |
| 2 | 0,0002 | 0,0004 | 0 |
| 3 | 0,0004 | 0,0008 | 0 |
| 4 | 0,0008 | 0,0016 | 0 |
| 5 a 13 | los productos siguen duplicándose | y todos son menores que 1 | nueve dígitos 0 |
| 14 | 0,8192 | 1,6384 | 1 ← el primer 1 |
| 15 | ? | ? | ? |
| 16 | ? | ? | ? |

- **Pista 1:** la fracción del paso 15 es lo que queda de `1,6384` después de restar el dígito.
- **Pista 2:** la letra no fija cantidad de cifras; con 16 cifras alcanza, como hace el docente en el video.
- **Pista 3 (base 16):** repetir el método multiplicando por 16 en lugar de por 2. Ya el cuarto producto trae un dígito no nulo; con 5 cifras alcanza, como en el video.
- **Pista 4 (exactitud):** escribir `0,0001` como fracción, `1/10⁴`, y factorizar el denominador (criterio de los factores primos).

## Nivel 3 · Solo pistas: Ej. 4 d)

> **Origen:** Práctico 0 (2026), Ej. 4 d) · en OpenFING

Consigna: convertir `-10,25` a base 2 y a base 16 y determinar si se puede representar de forma exacta.[^5]

- **Pista 1 (signo):** el signo se escribe delante del resultado, porque se trabaja con un sistema de numeración matemático. Se convierte `10,25` y se antepone el `−`.
- **Pista 2 (parte entera):** `10 = 8 + 2`, o dividir entre 2.
- **Pista 3 (parte fraccionaria):** `0,25` ya apareció en el nivel 1.
- **Pista 4 (base 16):** agrupar de a 4 bits y usar la Tabla 1 (`0000 = 0` … `1111 = F`).
- **Pista 5 (exactitud):** comparar con el ítem a).

## Nivel 4 · Una pista por consigna: Ej. 1 d) y Ej. 2 f)

> **Origen:** Práctico 0 (2026), Ej. 1 d)

Consigna: convertir `722₁₀` a base 16. Pista: dividir entre 16, volver a dividir el cociente entre 16 y repetir hasta que el cociente sea menor que 16. Alcanzan dos divisiones, y uno de los restos es 13, que se escribe `D`. Solución en el capítulo 6 (Ej. 1).

> **Origen:** Práctico 0 (2026), Ej. 2 f)

Consigna: convertir `BEFA₁₆` a base 10. Pista: de derecha a izquierda las posiciones pesan 1, 16, 256 y 4096 (potencias de 16); `B`, `E`, `F` y `A` valen 11, 14, 15 y 10. Solución en el capítulo 6 (Ej. 2).

## Nivel 5 · Práctica autónoma con pista mínima

> **Origen:** Examen diciembre 2023, Pregunta 1 a)

La letra está en el capítulo 4 (Exámenes).[^6] Pista mínima: aplicar el método de columnas, anotar el acarreo que sale de cada columna y mirar si sale un acarreo del bit 15. Conviene resolverla sin ver la solución oficial y recién después compararla con el capítulo 6.

Con este recorrido terminan las ayudas: el resto de los ejercicios del capítulo 4 se resuelven sin ellas.

[^2]: Las consignas son reales: letra del Práctico 0 (2026), `P26` = `Material_Curso/Temario/01_Sistemas_de_Numeracion/Practico0-2026.pdf`, págs. 1–2, y video de OpenFING (2020) que resuelve el Ej. 4. Las ayudas (pasos resueltos, tablas por completar y pistas) son adaptaciones didácticas de este módulo: no cambian ningún dato ni agregan consignas. Fuente: Material_Estudio_Personalizado/01_Sistemas_de_Numeracion.md, II.7.
[^3]: Resolución según el video Práctico 0, Ej. 4, OpenFING (2020), `Material_Curso/OpenFING/Practico_2020/2020_practico_00_ej04.md`, p001–p005 (`00:00:01–00:25:07`): parte entera y fraccionaria en p002–p003, base 16 por agrupación en p004–p005. Criterio de exactitud: sec. 5.2 del módulo v4.
[^4]: OpenFING (2020), `2020_practico_00_ej04.md`: 16 cifras en p009–p010; base 16 con 5 cifras en p010–p011. Los productos dados están verificados (verif_01_v4_salida.txt).
[^5]: OpenFING (2020), `2020_practico_00_ej04.md`, p011: el signo se escribe delante porque se trabaja con un sistema de numeración matemático.
[^6]: `EX23D` = `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2023/solExAC202312-2.pdf`, pág. 1.

# Capítulo 3 · Autoevaluación

Para recuperar de memoria:

1. Cerrá el módulo.
2. Contestá por escrito cada pregunta, sin mirar.
3. Recién después, compará con la respuesta del capítulo 6 y anotá qué faltó o qué estaba mal.

Si una respuesta no sale, se vuelve al tema y la pregunta se repite más tarde, antes de seguir con ejercicios de cálculo.[^7]

## Pregunta 1

> **Origen:** Práctico 0 (2026), pregunta a) · pág. 1, "Preguntas teóricas"

Se desea convertir un número en base 2 a base 10. Justifique qué procedimiento utilizaría:

1. Conversión de una base B a una base b usando la aritmética de la base b
2. Conversión de una base B a una base b usando la aritmética de la base B

Solución: capítulo 6, Práctico 0 (2026), pregunta a).

## Pregunta 2

> **Origen:** Práctico 0 (2026), pregunta b) · pág. 1, "Preguntas teóricas"

¿Cuál o cuáles de los procedimientos de conversión puede no terminar? Indique qué criterio(s) puede(n) usarse para determinar su finalización.

Solución: capítulo 6, Práctico 0 (2026), pregunta b).

## Pregunta 3

> **Origen:** Práctico 0 (2026), pregunta c) · pág. 1, "Preguntas teóricas"

Sea N un número en base 10 que al pasarse a base 2 requiere de una cantidad infinita de dígitos. ¿Ocurre lo mismo al pasarlo a base 8? Justifique.

Solución: capítulo 6, Práctico 0 (2026), pregunta c).

## Pregunta 4

> **Origen:** Examen julio 2024 (27 de julio de 2024), Pregunta 3 a) · `EX24`, pág. 1

Explique un algoritmo para convertir un número entero de una base b a una base B utilizando la aritmética de la base B.

Solución: capítulo 6, Examen julio 2024, Pregunta 3.

## Pregunta 5

> **Origen:** Taller 0, "Cambio de base" 2 b) · pág. 2

Contexto: el ítem (a) pide convertir el número decimal 0,63 a binario utilizando uno de los métodos planteados.

(b) Explique qué problema surge al realizar la conversión.

Solución: capítulo 6, Taller 0, "Cambio de base" 2).

## Pregunta 6

> **Origen:** Taller 0, "Cambio de base" 2 c) · pág. 2

(c) Proponga una solucion a el problema sin perder precision. ¿Es viable con un número periódico de período 1000?

Solución: capítulo 6, Taller 0, "Cambio de base" 2).

## Pregunta 7

> **Origen:** Taller 0, "Cambio de base" 2 d) · pág. 2

(d) Para su alpicacion en la realidad ¿Es necesario tener precision infinita? Proponga otra alternativa.

Solución: capítulo 6, Taller 0, "Cambio de base" 2).

## Pregunta 8

> **Origen:** Taller 0, "Cambio de base" 3 b) · pág. 2

Contexto: se desea convertir la fracción 0,333333...₁₀ (periódico) a base 3.

(b) Explique qué similitud tiene esta conversión con el caso del ejercicio 2).

Solución: capítulo 6, Taller 0, "Cambio de base" 3).

[^7]: Las respuestas de a), b) y c) del Práctico 0 y las del Taller 0 son propias (c); la del examen de julio 2024 es oficial (a). Las letras se copiaron de los PDF tal cual, con sus errores de tipeo (`solucion a el`, `alpicacion`). Fuente: Material_Estudio_Personalizado/01_Sistemas_de_Numeracion.md, III.0.

# Capítulo 4 · Ejercicios

Acá hay solo la letra. Las soluciones están en el capítulo 6, en el mismo orden. Las letras se copiaron de los PDF (los subíndices se escriben con caracteres Unicode, ejemplo `64₁₀`).

Las estrellas indican la dificultad:

- ★ un solo método;
- ★★ varios métodos o un criterio de parada;
- ★★★ razonamiento con incógnitas o demostración.

**La dificultad es una estimación de este material**: no figura en las fuentes.

## Práctico 0 (2026)

### Preguntas teóricas a), b) y c)

> **Origen:** Práctico 0 (2026), pág. 1, "Preguntas teóricas"[^8]

Dificultad: a) ★, b) ★★, c) ★★.

Las letras completas están en el capítulo 3, preguntas 1, 2 y 3.

### Ejercicio 1 ★

> **Origen:** Práctico 0 (2026), Ej. 1 · pág. 1

Dados los siguientes números, convertir:

- a) 64₁₀ a base 2
- b) 63₁₀ a base 2
- c) 56₁₀ a base 16
- d) 722₁₀ a base 16
- e) 90₁₀ a base 2
- f) 1011₂ a base 16
- g) 90₁₀ a base 16
- h) 65535₁₀ a base 16
- i) 101₁₆ a base 2
- j) CAFE₁₆ a base 2
- k) 10000₂ a base 16

### Ejercicio 2 ★

> **Origen:** Práctico 0 (2026), Ej. 2 · pág. 1

Convertir a base 10 los siguientes números:

- a) 101001₂
- b) 29₁₆
- c) 1000000₂
- d) DB₁₆
- e) 111110₂
- f) BEFA₁₆

### Ejercicio 3 ★

> **Origen:** Práctico 0 (2026), Ej. 3

Convertir a base 10 los siguientes números:

- a) 1001,11₂
- b) A7,A7₁₆
- c) A7,B8₁₃

### Ejercicio 4 ★★

> **Origen:** Práctico 0 (2026), Ej. 4 · en OpenFING[^9]

Convertir las siguientes expresiones en base 10 a su representación en base 2 y base 16 y determinar si se pueden representar de forma exacta:

- a) 11,25
- b) 16,16
- c) 0,0001
- d) -10,25

Diferencia 2023 / 2026: en el Práctico 0 de 2023 la consigna dice "Convertir las siguientes expresiones en base 10 a base 2 y base 16:"; la de 2026 agrega "a su representación" y "determinar si se pueden representar de forma exacta". Los números son los mismos.

### Ejercicio 5 ★

> **Origen:** Práctico 0 (2026), Ej. 5

Realizar las siguientes conversiones:

- a) 100110111011₂ a hexadecimal
- b) B2CD₁₆ a binario
- c) 38726₉ a base 3
- d) 1101101001011₂ a octal

### Ejercicio 6 ★★★

> **Origen:** Práctico 0 (2026), Ej. 6

Cada una de las siguientes operaciones aritméticas son verdaderas en al menos un sistema de numeración (base 8, 10 o 16). Determine las posibles bases de los números en cada operación:

- a) 1234 + 5432 = 6666
- b) 41 / 3 = 13
- c) 33 /3 = 11
- d) 23 + 44 + 14 + 32 = 135
- e) 737,4 / 2,4 = 335
- f) 5 = √31
- g) (111)³ = 1367631
- h) (111)⁴ = 151807041

### Ejercicio 7 ★★★

> **Origen:** Práctico 0 (2026), Ej. 7 · pág. 2

Resuelva el siguiente sistema de ecuaciones trabajando en base 3:

> **Figura:** sistema de ecuaciones de la letra del Ej. 7.

```text
{ 12·x = 2·y + 200,2
{ 2·x − 20 = 10·y
```

### Ejercicio 8 ★★ (contenido complementario)

> **Origen:** Práctico 0 (2026), Ej. 8 · pág. 2 (= Examen julio 2022, Pregunta 4)

La base 64 se suele utilizar para imprimir contenido binario, ya que todos los símbolos que representan dígitos son caracteres imprimibles. Para realizar la conversión, se utiliza la siguiente tabla:

> **Figura:** tabla de símbolos de la base 64, copiada de la letra.

| Decimal | Base 64 | Decimal | Base 64 | Decimal | Base 64 | Decimal | Base 64 |
|---|---|---|---|---|---|---|---|
| 0 | A | 26 | a | 52 | 0 | 62 | + |
| 1 | B | 27 | b | 53 | 1 | 63 | / |
| 2 | C | 28 | c | 54 | 2 | | |
| .. | .. | .. | .. | .. | .. | | |
| 24 | Y | 50 | y | 60 | 8 | | |
| 25 | Z | 51 | z | 61 | 9 | | |

- a) Convierta el número z8B+Z de base 64 a base 2
- b) Convierta el número 0x5ACFD de base 16 a base 64

El examen de julio 2022 trae los mismos ítems, los mismos números y la misma tabla; cambia la frase de introducción y el examen no lleva "(contenido complementario)".

## Taller 0

El Taller 0 no trae solución. Los ítems se nombran "Aritmética 1)…" y "Cambio de base 1)…" porque el Taller numera de nuevo en cada bloque.[^10]

### Aritmética 1) ★

> **Origen:** Taller 0, "Aritmética de base b", 1) · pág. 1

Las operaciones entre números de base b se llevan a cabo conforme con las tablas de adición y multiplicación correspondientes a dicha base. Construir las tablas de adición y multiplicación para la base 5.

> **Figura:** tabla de adición de base 5, vacía, como en la letra.

| + | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| 0 |  |  |  |  |  |
| 1 |  |  |  |  |  |
| 2 |  |  |  |  |  |
| 3 |  |  |  |  |  |
| 4 |  |  |  |  |  |

> **Figura:** tabla de multiplicación de base 5, vacía, como en la letra.

| × | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| 0 |  |  |  |  |  |
| 1 |  |  |  |  |  |
| 2 |  |  |  |  |  |
| 3 |  |  |  |  |  |
| 4 |  |  |  |  |  |

### Aritmética 2)

> **Origen:** Taller 0, "Aritmética de base b", 2) · pág. 1

Dificultad: (a) ★, (b) ★, (c) ★★.

Utilizando aritmética de base 5 realizar las siguientes operaciones:

- (a) 143₅ + 124₅
- (b) 343₅ × 124₅
- (c) 243₅ / 124₅ (calcular hasta una cifra decimal)

### Cambio de base 1) ★★

> **Origen:** Taller 0, "Cambio de base", 1) · págs. 1–2

La mayoría de los métodos para convertir un número en base b a la base p se basan en multiplicaciones o divisiones sucesivas. Estos métodos trabajan por separado la parte entera de la parte fraccionaria.

Existen dos métodos para convertir números enteros:

- División por p usando aritmética de base b.
- Evaluación del polinomio característico usando aritmética de base p.

Existen también dos métodos para convertir la parte fraccionaria de un número:

- Multiplicación por p usando aritmética de base b.
- Evaluación del polinomio característico usando aritmética de base p.

Convertir los siguientes números de base 2 a base 10, utilizando los dos métodos planteados anteriormente:

- (a) 101011₂
- (b) 0,001₂
- (c) 101011,001₂

### Cambio de base 2) ★★

> **Origen:** Taller 0, "Cambio de base", 2) · pág. 2

Dificultad: (a) a (d) ★★, (e) ★★★ (el ítem (e) es el más difícil).

- (a) Realice la conversión del número decimal 0,63 a binario utilizando uno de los métodos planteados.
- (b) Explique qué problema surge al realizar la conversión.
- (c) Proponga una solucion a el problema sin perder precision. ¿Es viable con un número periódico de período 1000?
- (d) Para su alpicacion en la realidad ¿Es necesario tener precision infinita? Proponga otra alternativa.
- (e) Analice el error introducido por la representación obtenida en la parte anterior. Para ello:
  - I) Determine una **cota superior** para el error cometido a partir de los bits que fueron descartados durante el truncamiento.
  - II) Calcule el **error real** de la representación obtenida, comparando el numero binario representado y el valor original.

### Cambio de base 3) ★★

> **Origen:** Taller 0, "Cambio de base", 3) · pág. 2

Se desea convertir la fracción 0,333333...₁₀ (periódico) a base 3:

- (a) Realice la conversión utilizando uno de los métodos planteados.
- (b) Explique qué similitud tiene esta conversión con el caso del ejercicio 2).

### Cambio de base 4)

> **Origen:** Taller 0, "Cambio de base", 4) · pág. 2

Dificultad: (a) ★★, (b) ★, (c) ★.

Casos especiales de cambio de base:

- (a) Proponga un método para convertir números de base b a base bᵏ y viceversa.
- (b) Convierta 1233210₄ a base 16.
- (c) Convierta 8765432₉ a base 3.

## Exámenes

### Examen julio 2022, Pregunta 4 a) y b) ★★

> **Origen:** Examen julio 2022 (22 de julio de 2022), Pregunta 4, ítems a) y b)[^11]

Para representar números en base 64, se utiliza la siguiente tabla: (tabla idéntica a la del Ejercicio 8 del Práctico 0).

- a) Convierta el número z8B+Z de base 64 a base 2.
- b) Convierta el número 0x5ACFD de base 16 a base 64.

### Examen diciembre 2023, Pregunta 1 a) ★

> **Origen:** Examen diciembre 2023 (19 de diciembre de 2023), Pregunta 1, ítem a)[^12]

Las instrucciones del examen dicen "No puede utilizar material ni calculadora." y "DEBEN justificarse todas las respuestas."

Considere las siguientes tiras de bits: 1010 1101 0110 1101 y 0110 1111 0000 1100

- a) Calcule la suma de ambos números interpretándolos como entero sin signo de 16 bits. Indique si el resultado es representable.

La Pregunta 1 del examen tiene además un ítem b) (la misma suma interpretada como enteros en complemento a 2 de 16 bits). Corresponde al módulo 03 y no se incluye acá.

### Examen julio 2024, Pregunta 3 a) y b)

> **Origen:** Examen julio 2024 (27 de julio de 2024), Pregunta 3, ítems a) y b)[^13]

Dificultad: a) ★, b) ★.

- a) Explique un algoritmo para convertir un número entero de una base b a una base B utilizando la aritmética de la base B.
- b) Convierta 152₆ a base 10 utilizando la técnica de la parte anterior.

El PDF imprime el número del ítem b) como `1526` con el subíndice 6 pegado; la respuesta oficial lo escribe `152₆`.

## Libros

Las letras de los libros están **traducidas del inglés**, con los términos de las Notas y de los exámenes (base, dígito, parte entera, parte fraccionaria, representación). La traducción es de este material; el original está en la fuente indicada en cada ejercicio. Los libros usan punto decimal; acá se escribe con coma, y el curso admite las dos.

### Mano, Problems 3-1 a 3-4 ★

> **Origen:** Mano, *Computer System Architecture*, 3.ª ed., Cap. 3, Problems 3-1 a 3-4 · impresa 90 (PDF 109)[^14]

- **3-1.** Convertir a decimal los siguientes números binarios: 101110; 1110101 y 110110100.
- **3-2.** Convertir a decimal los siguientes números, en las bases indicadas: (12121)₃; (4310)₅; (50)₇ y (198)₁₂.
- **3-3.** Convertir a binario los siguientes números decimales: 1231; 673 y 1998.
- **3-4.** Convertir los siguientes números decimales a las bases indicadas:
  - a) 7562 a octal;
  - b) 1938 a hexadecimal;
  - c) 175 a binario.

### Mano, Problem 3-5 ★

> **Origen:** Mano, Cap. 3, Problem 3-5 · impresa 90 (PDF 109)

- **3-5.** Convertir el número hexadecimal F3A7C2 a binario y a octal.

### Mano, Problem 3-6 ★★★

> **Origen:** Mano, Cap. 3, Problem 3-6 · impresa 90 (PDF 109)

- **3-6.** ¿Cuál es la base de los números si las soluciones de la ecuación cuadrática x² − 10x + 31 = 0 son x = 5 y x = 8?

### Stallings, Problems 19.1 y 19.4 ★

> **Origen:** Stallings, *Computer Organization and Architecture*, 8.ª ed., Cap. 19, Problems 19.1 y 19.4 · PDF 770, impresa 19-8[^15]

- **19.1** Convertir a su equivalente decimal los siguientes números binarios:
  - a) 001100;
  - b) 000011;
  - c) 011100;
  - d) 111100;
  - e) 101010.
- **19.4** Convertir a su equivalente binario los siguientes números decimales:
  - a) 34,75;
  - b) 25,25;
  - c) 27,1875.

### Stallings, Problem 19.12 ★★★

> **Origen:** Stallings, 8.ª ed., Cap. 19, Problem 19.12 · PDF 770, impresa 19-8

- **19.12** Demostrar que todo número real con una representación binaria finita (una cantidad finita de dígitos a la derecha de la coma binaria) también tiene una representación decimal finita (una cantidad finita de dígitos a la derecha de la coma decimal).

### Stallings, Problem 19.15 ★★

> **Origen:** Stallings, 8.ª ed., Cap. 19, Problem 19.15 · PDF 770, impresa 19-8

- **19.15** ¿Qué generalizaciones se pueden hacer sobre la conversión de un número de una base a una potencia de esa base? Por ejemplo, de base 3 a base 9 (3²), o de base 2 a base 4 (2²) o a base 8 (2³).

### Bryant, Practice Problem 2.1 ★

> **Origen:** Bryant y O'Hallaron, *Computer Systems: A Programmer's Perspective*, 3.ª ed., sec. 2.1.1, Practice Problem 2.1 · impresa 73 (PDF 66)[^16]

Realizar las siguientes conversiones:

- A. 0x25B9D2 a binario.
- B. El binario 1010111001001001 a hexadecimal.
- C. 0xA8B3D a binario.
- D. El binario 1100100010110110010110 a hexadecimal.

### Bryant, Practice Problem 2.4 ★

> **Origen:** Bryant y O'Hallaron, 3.ª ed., sec. 2.1.1, Practice Problem 2.4 · impresa 75 (PDF 68)

Sin convertir los números a decimal ni a binario, resolver las siguientes operaciones y dar las respuestas en hexadecimal. Pista: alcanza con adaptar a la base 16 los métodos que se usan para sumar y restar en decimal.

- A. 0x605c + 0x5 =
- B. 0x605c − 0x20 =
- C. 0x605c + 32 =
- D. 0x60fa − 0x605c =

Nota de notación: el libro escribe `0x605c` en minúsculas; con la notación de C las letras A a F pueden ir en mayúsculas o minúsculas.

[^8]: `P26` = `Material_Curso/Temario/01_Sistemas_de_Numeracion/Practico0-2026.pdf` (págs. 1–2). El Práctico 0 de 2023 (`Material_Curso/Prácticos 2023-20261125/Practico0-2023.pdf`) tiene las mismas preguntas teóricas y la misma letra salvo el Ej. 4 y el texto de los objetivos. Fuente: módulo v4, III.1 y III.2.
[^9]: Práctico 0, Ej. 4, OpenFING (2020): `Material_Curso/OpenFING/Practico_2020/2020_practico_00_ej04.md` (duración `00:57:19`); partes a) a d) en p001–p012. La letra del curso 2020 no está en el repositorio (`OpenFING/Practico_2020/README_ejercicios.md`): el video resuelve los mismos cuatro números.
[^10]: `Material_Curso/Temario/01_Sistemas_de_Numeracion/Taller0.pdf`, págs. 1–2. El PDF no trae año en el texto; el repositorio lo ubica en el temario 2026. No tiene solución.
[^11]: `EX22` = `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2022/solExAC202207.pdf`, pág. 1 (letra). Es la misma letra que el Ej. 8 del Práctico 0 (2026).
[^12]: `EX23D` = `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2023/solExAC202312-2.pdf`, pág. 1 (letra).
[^13]: `EX24` = `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2024/solExAC202407.pdf`, pág. 1 (letra).
[^14]: `Material_Curso/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf` (PDF = impresa + 19).
[^15]: `Material_Curso/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf`; el PDF incluye el Cap. 19 (págs. PDF 763–770).
[^16]: `Material_Curso/Bibliografia/Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf` (impresa = PDF + 7). Los problemas están en notación de C y x86-64; para el curso solo importa la base 16.

# Capítulo 5 · Simulacro

Tres preguntas reales de tres exámenes anteriores del curso. No es un examen oficial nuevo ni reproduce un examen completo: cada pregunta se resuelve a partir de su letra, que está en el capítulo 4.[^17]

**Condiciones.** Sin material ni calculadora, que es lo que dicen las instrucciones de los tres exámenes. Los exámenes originales duran tres horas para todas sus preguntas; como acá se toma una pregunta de cada uno, no se fija un tiempo, porque ninguna fuente lo da. El orden alterna a propósito los tres objetivos.

> **Figura:** simulacro con tres preguntas reales y dónde están su letra y su solución.

| Orden | Pregunta real | Letra (capítulo 4) | Solución oficial (capítulo 6) |
|---:|---|---|---|
| 1 | Examen julio 2022 (22 de julio de 2022), Pregunta 4 a) y b) | Exámenes | Examen julio 2022 |
| 2 | Examen diciembre 2023 (19 de diciembre de 2023), Pregunta 1 a) | Exámenes | Examen diciembre 2023 |
| 3 | Examen julio 2024 (27 de julio de 2024), Pregunta 3 a) y b) | Exámenes | Examen julio 2024 |

Después de resolver, se compara con la solución oficial y, para cada error, se vuelve al método que corresponde: agrupación de dígitos para la pregunta 1, suma en columnas para la 2, y polinomio característico para la 3.

[^17]: `EX22`, `EX23D` y `EX24`, pág. 1 de cada uno: "No puede utilizar material ni calculadora"; duración de tres horas según las instrucciones. Fuente: módulo v4, III.6.

# Capítulo 6 · Soluciones

Cada solución lleva su tipo:

- **(a) oficial**: del archivo de solución del curso;
- **(b) OpenFING**: del video de la clase;
- **(c) propia verificada**: elaborada y verificada acá.

El material de estudiantes no se usó como solución.

Las presentaciones de práctico `PRES25` (págs. 19–22) y `PRES23` (págs. 11–12) muestran solo la letra de los ítems que se hacen en clase (Ej. 1 b), 2 d), 2 e), 3 a), 4 a), 4 b), 5 a) y 7), sin desarrollo ni resultado; por eso ningún ítem del práctico es "(a) oficial".

## Práctico 0 (2026), preguntas teóricas

### Pregunta a): base 2 a base 10 — **(c) propia verificada**

Se usa el **procedimiento 1** (aritmética de la base b, el destino, que acá es 10), es decir el polinomio característico evaluado con aritmética decimal. Justificación: las Notas dicen que el Caso A (aritmética de la base b) es "muy útil para pasar de cualquier base a la base 10".[^18] Con el procedimiento 2 habría que dividir entre `10₁₀ = 1010₂` haciendo las cuentas en binario: se puede (el Taller 0, "Cambio de base" 1 a), lo hace) pero es más largo. Ejemplo: `101011₂ = 32 + 8 + 2 + 1 = 43` por los dos procedimientos.

Control: con el procedimiento 2, `101011₂ ÷ 1010₂ = 100₂` resto `11₂` (3) y `100₂ ÷ 1010₂ = 0` resto `100₂` (4), o sea `43`.

### Pregunta b): qué procedimiento puede no terminar — **(c) propia verificada**

- **Puede no terminar:** la conversión de la parte fraccionaria por **multiplicaciones sucesivas** (Caso B de fraccionarios). Las Notas lo dicen: "puede ocurrir que el proceso no termine".[^19]
- **Siempre termina:** la conversión de la parte entera por divisiones sucesivas, porque el cociente baja hasta ser menor que la base.
- **Observación propia:** el polinomio (Caso A) de una fracción es una suma finita, pero puede dar un resultado con infinitas cifras en la base de destino. Ejemplo del Taller 0: `0,1₃ = 1/3` es finito en base 3 y periódico en base 10 (`0,333…`).
- **Criterios de finalización:** el residuo fraccionario llega a 0 (finita y exacta; en `0,50 × 2 = 1,00` el producto vale 1 y el residuo vale 0); se detecta el período y se lo marca (periódica exacta); se alcanza un número definido de cifras (precisión, o lo que fije la letra) o un máximo de iteraciones (aproximada).

Control: `0,16` y `0,63` son periódicos en base 2; `1/3` es `0,1₃`.

### Pregunta c): infinito en base 2, ¿infinito en base 8? — **(c) propia verificada**

**Sí, ocurre lo mismo.** Como `8 = 2³`, cada dígito octal equivale a 3 bits y viceversa.[^20] Si N tuviera un desarrollo finito en base 8, reemplazando cada dígito octal por sus 3 bits se obtendría un desarrollo finito en base 2, lo que contradice la hipótesis. Entonces N también necesita infinitos dígitos en base 8. (El razonamiento vale en los dos sentidos: finito en base 2 si y solo si finito en base 8.)

Control: para toda fracción `p/q` con `q < 400`, es finita en base 2 si y solo si lo es en base 8. Ejemplo: `0,16` tiene período de 20 cifras en base 2 y de 20 cifras (`12172702436560507534`) en base 8.

## Práctico 0 (2026), Ej. 1 a 3

Todos los ítems de Ej. 1, 2 y 3 son **(c) propia verificada**.[^21]

### Ej. 1 — **(c) propia verificada**

> **Figura:** resultados del Ej. 1 con el cálculo de cada ítem.

| Ítem | Resultado | Cómo |
|---|---|---|
| a) 64₁₀ a base 2 | `1000000₂` | `64 = 2⁶` |
| b) 63₁₀ a base 2 | `111111₂` | `63 = 2⁶ − 1 = 32+16+8+4+2+1` |
| c) 56₁₀ a base 16 | `38₁₆` | `56 = 3·16 + 8` |
| d) 722₁₀ a base 16 | `2D2₁₆` | `722 = 45·16 + 2`; `45 = 2·16 + 13` (D) |
| e) 90₁₀ a base 2 | `1011010₂` | `90 = 64+16+8+2` |
| f) 1011₂ a base 16 | `B₁₆` | Tabla 1: `1011 = B` |
| g) 90₁₀ a base 16 | `5A₁₆` | `90 = 5·16 + 10` (A); coincide con e): `0101 1010` |
| h) 65535₁₀ a base 16 | `FFFF₁₆` | `65535 = 2¹⁶ − 1` |
| i) 101₁₆ a base 2 | `100000001₂` | `0001 0000 0001`, sin ceros a la izquierda |
| j) CAFE₁₆ a base 2 | `1100101011111110₂` | `1100 1010 1111 1110` |
| k) 10000₂ a base 16 | `10₁₆` | `0001 0000` |

### Ej. 2 — **(c) propia verificada**

> **Figura:** resultados del Ej. 2 con el cálculo de cada ítem.

| Ítem | Resultado | Cómo |
|---|---|---|
| a) 101001₂ | `41` | `32 + 8 + 1` |
| b) 29₁₆ | `41` | `2·16 + 9` |
| c) 1000000₂ | `64` | `2⁶` |
| d) DB₁₆ | `219` | `13·16 + 11 = 208 + 11` |
| e) 111110₂ | `62` | `32+16+8+4+2` |
| f) BEFA₁₆ | `48890` | `11·4096 + 14·256 + 15·16 + 10` |

### Ej. 3 — **(c) propia verificada**

> **Figura:** resultados del Ej. 3 con el cálculo de cada ítem.

| Ítem | Resultado | Cómo |
|---|---|---|
| a) 1001,11₂ | `9,75` (`39/4`) | `8 + 1 + 1/2 + 1/4` |
| b) A7,A7₁₆ | `167,65234375` (`42919/256`) | `167 + 167/256` |
| c) A7,B8₁₃ | `23304/169 ≈ 137,8935` | `10·13 + 7 = 137`; `11/13 + 8/169 = 151/169` |

## Práctico 0 (2026), Ej. 4

### Ej. 4 — **(b) OpenFING**

La transcripción automática del video tiene errores de números (por ejemplo, al empezar dice "10.25" donde es 11,25); por eso cada resultado se verificó con Python y lo que sigue es el resultado verificado.[^22]

> **Figura:** resultados del Ej. 4 con su ubicación en el video de OpenFING (2020).

| Ítem | Base 2 | Base 16 | ¿Exacto? | Video (OpenFING 2020) |
|---|---|---|---|---|
| a) 11,25 | `1011,01₂` | `B,4₁₆` | Sí, en las dos | p001–p005 (`00:00:01–00:25:07`): método de la parte entera y fraccionaria en p002–p003; base 16 por agrupación de a 4 en p004–p005 |
| b) 16,16 | `10000,001010001…₂` (9 cifras); período de 20 cifras desde la primera: `10000,‾00101000111101011100‾₂` | `10,28F5C̄₁₆` (período `28F5C`) | **No**, en ninguna | p005–p009 (`00:20:06–00:45:17`): base 2 hasta p008 (`00:35:14–00:40:12`); base 16 en p008–p009 |
| c) 0,0001 | `0,0000000000000110…₂` (13 ceros, `11`, `0`, sigue) | `0,00068…₁₆` (5 cifras) | **No**, en ninguna | p009–p011 (`00:40:14–00:55:24`): base 2 en p009–p010; base 16 en p010–p011 |
| d) -10,25 | `-1010,01₂` | `-A,4₁₆` | Sí, en las dos | p011–p012 (`00:50:20–00:57:19`) |

**Desarrollo resumido por ítem**

- **a)** Parte entera: `11 = 2·5 + 1`, `5 = 2·2 + 1`, `2 = 2·1 + 0`, `1 = 2·0 + 1` → `1011`. Fracción: `0,25·2 = 0,50` (0); `0,50·2 = 1,00` (1) y se llega a 0 → `0,01`; `0,01₂ = 1/4`. Resultado `1011,01₂`. Base 16: `1011,0100₂` (se rellena a la derecha) → `B,4`. El desarrollo con todos los pasos está en el capítulo 2, nivel 1.
- **b)** Desarrollo completo abajo. El docente paró base 2 en 9 cifras y base 16 al detectar que el residuo `0,16` reaparece. El período de base 2 (20 cifras) es verificación propia: el video no lo marca.
- **c)** Base 2: `0,0001·2` repetido da `0,0002`, `0,0004`, `0,0008`, `0,0016`, …, `0,8192`, y recién `0,8192·2 = 1,6384` da el primer 1 (cifra 14); `0,6384·2 = 1,2768` da el segundo; sigue `0`. El docente cortó en 16 cifras y dijo que no se detecta período. Las 16 cifras son `0000000000000110`: trece 0, luego 1, 1 y 0. Base 16: `0,0001·16 = 0,0016`; `·16 = 0,0256`; `·16 = 0,4096`; `·16 = 6,5536` (primer dígito no nulo: 6); `0,5536·16 = 8,8576` (8) → `0,00068…`. Los productos son `0,0016 0,0256 0,4096 6,5536 8,8576`.
- **d)** `10 = 1010₂` (`8 + 2`) y `0,25 = 0,01₂`; el signo se escribe delante porque se trabaja con un sistema matemático. Base 16: `10₁₀ = A₁₆`, `0,25₁₀ = 0,4₁₆`.

**Ej. 4 b) paso a paso: `16,16` a base 2 y a base 16**

> **Figura:** multiplicaciones sucesivas de 0,16 en base 2 y en base 16.

**Base 2** (parte entera: `16 = 2⁴ = 10000₂`)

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

El docente paró en 9 cifras ("número razonable"): `16,16 ≈ 10000,001010001₂`. Los residuos fueron `0,32 · 0,64 · 0,28 · 0,56 · 0,12 · 0,24 · 0,48 · 0,96 · 0,92`.

**Base 16** (parte entera: `16 = 1·16¹ + 0·16⁰ = 10₁₆`)

| Paso | Cuenta | Dígito |
|---|---|---|
| 1 | 0,16 × 16 = 2,56 | 2 |
| 2 | 0,56 × 16 = 8,96 | 8 |
| 3 | 0,96 × 16 = 15,36 | F (15) |
| 4 | 0,36 × 16 = 5,76 | 5 |
| 5 | 0,76 × 16 = 12,16 | C (12) |
| 6 | 0,16 × 16 … | ← el residuo 0,16 ya apareció: el período es 28F5C |

Resultado: `16,16 = 10,28F5C̄₁₆` (rayita sobre 28F5C).

Control: los 9 productos de base 2 son `0,32 0,64 1,28 0,56 1,12 0,24 0,48 0,96 1,92`; los 5 de base 16 son `2,56 8,96 15,36 5,76 12,16`. En base 2, `0,16` también es periódico y el período (20 cifras, `00101000111101011100`) empieza en la primera cifra; el video paró antes de verlo.

Clasificación: en base 16, `16,16` es **periódica exacta** (período `28F5C` marcado: la fracción `0,28F5C̄₁₆` vale exactamente `4/25`). En base 2, el video corta a las 9 cifras sin marcar el período: esa expresión es **aproximada**; con el período de 20 cifras marcado sería periódica exacta.

**Sobre la exactitud** (agregado propio): `11,25 = 45/4` y `10,25 = 41/4` tienen denominador `4 = 2²` → finitos en base 2 y 16. `16,16 = 404/25` y `0,0001 = 1/10⁴` tienen el factor 5 en el denominador → no finitos. Período de `0,0001`: en base 2, preperíodo 4 y período 500; en base 16, preperíodo 1 y período 125 (por eso no se detecta a mano). Esto explica la frase del docente "no se detecta una periodicidad en un número razonable de dígitos".

## Práctico 0 (2026), Ej. 5 a 8

### Ej. 5 — **(c) propia verificada**

> **Figura:** resultados del Ej. 5 con el cálculo de cada ítem.

| Ítem | Resultado | Cómo |
|---|---|---|
| a) 100110111011₂ a hexadecimal | `9BB₁₆` | grupos de 4: `1001 1011 1011` → 9 B B |
| b) B2CD₁₆ a binario | `1011001011001101₂` | `1011 0010 1100 1101` |
| c) 38726₉ a base 3 | `1022210220₃` | `9 = 3²`: cada dígito base 9 son 2 dígitos base 3: `3=10, 8=22, 7=21, 2=02, 6=20` |
| d) 1101101001011₂ a octal | `15513₈` | grupos de 3 desde la derecha, con relleno: `001 101 101 001 011` → 1 5 5 1 3 |

Control: cada resultado se reconvirtió al número original.

### Ej. 6 — **(c) propia verificada**

No hay solución oficial. Método: cada número es un polinomio en la base desconocida b, y b tiene que ser mayor que el dígito más grande de toda la igualdad. Se igualan los dos lados como polinomios, se despeja b y se queda uno con las soluciones que cumplan la restricción de dígitos y estén entre las bases que admite la letra (8, 10 o 16).[^23]

> **Figura:** bases posibles de cada igualdad del Ej. 6.

| Ítem | Ecuación en b | Bases posibles entre {8, 10, 16} |
|---|---|---|
| a) 1234 + 5432 = 6666 | Por columnas `4+2 = 3+3 = 2+4 = 1+5 = 6`, sin acarreo: vale si el dígito 6 existe, o sea `b ≥ 7` | **8, 10 y 16** |
| b) 41 / 3 = 13 | `4b + 1 = 3(b + 3)` → `b = 8` | **8** |
| c) 33 / 3 = 11 | `3(b+1)/3 = b+1` es una identidad: vale para todo `b ≥ 4` | **8, 10 y 16** |
| d) 23 + 44 + 14 + 32 = 135 | `10b + 13 = b² + 3b + 5` → `b² − 7b − 8 = 0` → `b = 8` (la otra raíz, −1, no sirve) | **8** |
| e) 737,4 / 2,4 = 335 | `(7b³+3b²+7b+4)/(2b+4) = 3b²+3b+5` → `b³ − 15b² − 15b − 16 = (b − 16)(b² + b + 1) = 0` → `b = 16` | **16** |
| f) 5 = √31 | `25 = 3b + 1` → `b = 8` | **8** |
| g) (111)³ = 1367631 | `(b²+b+1)³` tiene coeficientes `1,3,6,7,6,3,1` = los dígitos de 1367631: vale si el mayor (7) es dígito, `b ≥ 8` | **8, 10 y 16** |
| h) (111)⁴ = 151807041 | Coeficientes `1,4,10,16,19,…`; la diferencia con 151807041 es `b²(−b⁵ + 9b⁴ + 8b³ + 19b² + 9b + 10)`, que se anula en `b = 10`. En base 8 el dígito 8 no existe; en base 16 no se cumple. | **10** |

Ejemplo desarrollado, ítem b):

> **Figura:** Ej. 6 b) resuelto paso a paso, con restricción de dígitos y comprobación.

```text
Dígitos usados: 4, 1, 3        ⇒   b > 4
41ᵦ = 4b + 1      13ᵦ = b + 3      3 vale 3 en cualquier base

(4b + 1) / 3 = b + 3   ⇒   4b + 1 = 3b + 9   ⇒   b = 8

Comprobación: 41₈ = 33 ; 33 / 3 = 11 ; 13₈ = 8 + 3 = 11   ✔
y 8 está entre {8, 10, 16}.
```

Control, con cálculo exacto en todas las bases de 2 a 36: a) bases 7 a 36; b) solo 8; c) bases 4 a 36; d) solo 8; e) solo 16; f) solo 8; g) bases 8 a 36; h) solo 10. En e), con `b = 16`: `737,4₁₆ = 7389/4`, `2,4₁₆ = 9/4`, `335₁₆ = 821` y `(7389/4)/(9/4) = 821`.

### Ej. 7 — **(c) propia verificada**

`x = 11₃` e `y = 0,2₃`, resueltos con la aritmética de base 3, que es lo que pide la letra ("trabajando en base 3"). El decimal (`x = 4`, `y = 2/3`) queda solo como control.[^24]

Pasos:

1. Numerar las dos ecuaciones y recordar que en base 3 el `10` es la base (`10₃ = 3`).
2. Elegir qué incógnita eliminar. Conviene `y`: sus coeficientes son `2` en la primera ecuación y `10` en la segunda.
3. Igualar los coeficientes de `y`: multiplicar la primera ecuación por `10₃` (la base: corre la coma un lugar) y la segunda por `2₃`, con la tabla de multiplicar de base 3 (`2·2 = 11`, `2·20 = 110`, `2·10 = 20`).
4. Restar las dos ecuaciones nuevas para eliminar `y`, con resta en columnas y préstamos de base 3.
5. Despejar `x` dividiendo, y controlar multiplicando.
6. Sustituir `x` en la segunda ecuación original y despejar `y` (dividir por la base corre la coma un lugar a la izquierda).
7. Comprobar en las dos ecuaciones originales, siempre en base 3.

> **Figura:** Ej. 7 resuelto con aritmética de base 3, subíndices omitidos.

```text
(1)  12·x = 2·y + 200,2
(2)  2·x − 20 = 10·y

Paso 1. Igualar los coeficientes de y. En (1) es 2 y en (2) es 10 (= 3).
        Multiplico (1) por 10 (la base: corre la coma un lugar):
        120·x = 20·y + 2002
        Multiplico (2) por 2 (tabla de base 3: 2·2 = 11, 2·20 = 110, 2·10 = 20):
        11·x − 110 = 20·y

Paso 2. Restar: 120·x − 11·x = 2002 − 110
        120 − 11   = 102     (resta en columnas con un préstamo en la primera columna)
        2002 − 110 = 1122    (préstamos en la segunda y tercera columna)
        102·x = 1122

Paso 3. x = 1122 / 102 = 11      (control: 102·11 = 102 + 1020 = 1122)

Paso 4. De (2): 10·y = 2·11 − 20 = 22 − 20 = 2   ⇒   y = 2 / 10 = 0,2
        (dividir por la base corre la coma un lugar a la izquierda)

Comprobación en base 3:
  (1)  12·11 = 202 ;  2·0,2 = 1,1 ;  200,2 + 1,1 = 202        ✔
  (2)  2·11 − 20 = 2 ;  10·0,2 = 2                            ✔

Control decimal (solo control): x = 4, y = 2/3.
```

Comprobación en base 3 (resumen): `12₃·11₃ = 202₃` y `2₃·0,2₃ + 200,2₃ = 1,1₃ + 200,2₃ = 202₃`; `2₃·11₃ − 20₃ = 22₃ − 20₃ = 2₃` y `10₃·0,2₃ = 2₃`. Control decimal: el sistema `5x − 2y = 56/3`, `2x − 3y = 6` tiene determinante −11 ≠ 0 (solución única).

### Ej. 8 — **(a) oficial**

Es la misma letra que el Examen julio 2022, Pregunta 4: ver la solución oficial más abajo. Respuestas: `z8B+Z` en base 2 es `110011 111100 000001 111110 011001`, y `0x5ACFD` en base 64 es `Baz9`.

## Taller 0

Ninguno de los ítems del Taller 0 tiene solución en el curso: todas las soluciones que siguen son **(c) propia verificada**.[^25]

### Aritmética 1) — **(c) propia verificada**

Tablas de la base 5 (la letra pide completarlas):

> **Figura:** tabla de adición de base 5, completa.

| + | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| 0 | 0 | 1 | 2 | 3 | 4 |
| 1 | 1 | 2 | 3 | 4 | 10 |
| 2 | 2 | 3 | 4 | 10 | 11 |
| 3 | 3 | 4 | 10 | 11 | 12 |
| 4 | 4 | 10 | 11 | 12 | 13 |

> **Figura:** tabla de multiplicación de base 5, completa.

| × | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 1 | 2 | 3 | 4 |
| 2 | 0 | 2 | 4 | 11 | 13 |
| 3 | 0 | 3 | 11 | 14 | 22 |
| 4 | 0 | 4 | 13 | 22 | 31 |

### Aritmética 2) — **(c) propia verificada**

> **Figura:** resultados de la aritmética de base 5, con su desarrollo.

| Ítem | Resultado | Desarrollo |
|---|---|---|
| (a) 143₅ + 124₅ | `322₅` | `3+4 = 12₅` (2, lleva 1); `4+2+1 = 12₅` (2, lleva 1); `1+1+1 = 3` |
| (b) 343₅ × 124₅ | `110242₅` | Parciales: `343·4 = 3032`, `343·2 = 1241` (corrido un lugar), `343·1 = 343` (corrido dos lugares); la suma da `110242₅` |
| (c) 243₅ / 124₅ (una cifra decimal) | `1,4₅` | `243₅ = 1·124₅ + 114₅`; `114₅·10₅ = 1140₅` y `1140₅ / 124₅` da cifra 4 (la siguiente cifra sería 1, no cambia el truncamiento) |

Control en decimal: `48 + 39 = 87 = 322₅`; `98 · 39 = 3822 = 110242₅`; `73/39 = 1,4134…₅`. Para el cociente, "hasta una cifra decimal" se tomó como truncamiento a una cifra.

### Cambio de base 1) — **(c) propia verificada**

Base 2 a base 10 por los dos métodos.

> **Figura:** los dos métodos de Cambio de base 1), lado a lado.

| Ítem | Polinomio (aritmética decimal) | Divisiones / multiplicaciones (aritmética binaria, por `1010₂`) | Resultado |
|---|---|---|---|
| (a) 101011₂ | `32 + 8 + 2 + 1` | `101011 ÷ 1010 = 100` resto `11` (3); `100 ÷ 1010 = 0` resto `100` (4) → `43` | **43** |
| (b) 0,001₂ | `2⁻³ = 1/8` | `0,001·1010 = 1,01` (dígito 1); `0,01·1010 = 10,1` (2); `0,1·1010 = 101` (5) → `0,125` | **0,125** |
| (c) 101011,001₂ | `43 + 1/8` | suma de las dos partes | **43,125** (`345/8`) |

### Cambio de base 2) — **(c) propia verificada**

`0,63` a binario.

- **(a)** Multiplicaciones por 2: `0,63 → 1,26` (1); `0,26 → 0,52` (0); `0,52 → 1,04` (1); `0,04 → 0,08` (0); `0,08 → 0,16` (0); `0,16 → 0,32` (0); `0,32 → 0,64` (0); `0,64 → 1,28` (1); `0,28 → 0,56` (0); `0,56 → 1,12` (1); `0,12 → 0,24` (0); `0,24 → 0,48` (0). Primeras 12 cifras: `0,101000010100…₂`.
- **(b)** Problema: **no termina**. Es periódico: 2 cifras de preperíodo y período de 20 cifras (`0,10‾10000101000111101011‾₂`). Causa: `0,63 = 63/100` y `100 = 2²·5²`; el factor 5 impide un desarrollo finito en base 2.
- **(c)** Sin perder precisión: escribir el período (preperíodo, período y marca) o guardar la fracción `63/100`. *Con período 1000:* en principio es posible porque el período es finito, pero habría que guardar 1000 cifras más el preperíodo (razonamiento propio, sin cuenta numérica).
- **(d)** No hace falta precisión infinita: se fija una cantidad de bits `k` y se trunca (o se redondea). Es el criterio "alcanzar un número definido de decimales" de `PRES25` pág. 17.
- **(e)** Truncando a `k` bits:
  - **I) Cota superior:** los bits descartados suman a lo sumo `2⁻⁽ᵏ⁺¹⁾ + 2⁻⁽ᵏ⁺²⁾ + … = 2⁻ᵏ`, entonces `0 ≤ error < 2⁻ᵏ`.
  - **II) Error real:** ver la tabla.

> **Figura:** error de truncar 0,63 a k bits, con su cota 2⁻ᵏ.

| k | Bits | Valor truncado | Error real (0,63 − truncado) | Cota 2⁻ᵏ |
|---:|---|---|---|---|
| 4 | `0,1010` | `5/8 = 0,625` | `1/200 = 0,005` | `0,0625` |
| 8 | `0,10100001` | `161/256 = 0,62890625` | `7/6400 = 0,00109375` | `0,00390625` |
| 12 | `0,101000010100` | `645/1024 = 0,6298828125` | `3/25600 = 0,0001171875` | `0,000244140625` |

### Cambio de base 3) — **(c) propia verificada**

`0,333…₁₀` a base 3.

- **(a)** `0,333… · 3 = 0,999… = 1`: parte entera 1 y resto 0, el proceso termina → **`0,1₃`** (= 1/3).
- **(b)** Es el caso inverso del 2): allá un número finito en base 10 (`0,63`) es periódico en base 2; acá un número periódico en base 10 (`1/3`, período 1) es finito en base 3. Si un número tiene desarrollo finito o infinito depende de la base.

### Cambio de base 4) — **(c) propia verificada**

- **(a)** *Base b a base bᵏ:* se agrupan los dígitos de a k desde la coma (rellenando con ceros a la izquierda en la parte entera y a la derecha en la fraccionaria) y cada grupo, leído como número en base b, es un dígito de base bᵏ. *Base bᵏ a base b:* cada dígito se reemplaza por k dígitos de base b, con ceros a la izquierda. Es el método de octal y hexadecimal con `k = 3` y `k = 4`.
- **(b)** `1233210₄` a base 16 (`16 = 4²`): grupos de 2 dígitos desde la derecha, `01 23 32 10` → `1`, `2·4+3 = 11 = B`, `3·4+2 = 14 = E`, `1·4+0 = 4` → **`1BE4₁₆`**.
- **(c)** `8765432₉` a base 3 (`9 = 3²`): `8=22, 7=21, 6=20, 5=12, 4=11, 3=10, 2=02` → **`22212012111002₃`**.

## Exámenes

### Examen julio 2022, Pregunta 4 — **(a) oficial**

Respuesta oficial, "Respuesta Pregunta 4", pág. 6 de 10 de `EX22`.[^26]

> **Figura:** respuesta oficial del examen julio 2022, Pregunta 4.

```text
a)  110011 111100 000001 111110 011001
b)  0x5ACFD = 0101 1010 1100 1111 1101b = 01 011010 110011 111101b = Baz9 (base 64)
```

**Cómo se obtiene** (desarrollo propio, verificado, que explica la respuesta oficial):

- **a)** Valores según la tabla: `z = 51`, `8 = 60`, `B = 1`, `+ = 62`, `Z = 25`. Como `64 = 2⁶`, cada dígito base 64 son 6 bits: `51 = 110011`, `60 = 111100`, `1 = 000001`, `62 = 111110`, `25 = 011001`.
- **b)** `0x5ACFD` son 20 bits (`0101 1010 1100 1111 1101`). Se regrupa de a 6 desde la derecha, con el grupo incompleto a la izquierda: `01 | 011010 | 110011 | 111101` = `1, 26, 51, 61` = `B, a, z, 9`.

Control: `((1·64 + 26)·64 + 51)·64 + 61 = 0x5ACFD`. Es la misma respuesta del Ej. 8 del Práctico 0 (2026).

### Examen diciembre 2023, Pregunta 1 a) — **(a) oficial**

Respuesta oficial, "Respuesta", pág. 1 de 11 de `EX23D` (la letra y la respuesta están en la misma página). Más abajo, aparte y rotulada, va una explicación propia verificada de la respuesta oficial.[^27]

> **Figura:** respuesta oficial del examen diciembre 2023, Pregunta 1 a), transcripta.

```text
  1010 1101 0110 1101
+ 0110 1111 0000 1100
------------------------------
 1 0001 1100 0111 1001

El resultado consta de 17 bits (hay carry), por lo cual no es representable.
```

**Cómo se obtiene** (explicación propia, verificada, de la respuesta oficial; no forma parte de la solución oficial):

<!-- ilustracion: suma 1010110101101101 0110111100001100 2 -->

> **Figura:** la misma suma con el acarreo que sale de cada columna, del bit 15 al 0.

```text
acarreo de salida:  1110 1111 0000 1100
sumando 1:          1010 1101 0110 1101
sumando 2:        + 0110 1111 0000 1100
                    -------------------
resultado:        1 0001 1100 0111 1001
```

Se suma de derecha a izquierda por columnas. El acarreo que sale del bit 15 es 1: por eso el resultado tiene 17 bits y no entra en 16. Ese acarreo es el `carry` que menciona la respuesta oficial.

Control propio, verificado: en hexadecimal, `0xAD6D + 0x6F0C = 0x11C79`, con cinco dígitos hexadecimales (el primero es el 1 del bit 16); en decimal, `44397 + 28428 = 72825`, que supera `65535 = 2¹⁶ − 1`, el mayor entero sin signo de 16 bits. La lectura con signo de la suma (ítem b del examen, complemento a 2) es del módulo 03.

### Examen julio 2024, Pregunta 3 — **(a) oficial**

Respuesta oficial, `EX24` = `solExAC202407.pdf`, pág. 4 de 8 ("Respuesta Pregunta 3").[^28]

- **a)** "El algoritmo visto en el curso para convertir un número entero de una base b a una base B utilizando la aritmética de la base B es la evaluación del polinomio característico. Partiendo del número a representar en base b: `aₙ…a₁a₀₍b = aₙbⁿ + …. + a₁·b¹ + a₀·b⁰`. Luego, se evalúa el polinomio utilizando la aritmética de la base B."
- **b)** `152₆ = 1·6² + 5·6¹ + 2·6⁰ = 36 + 30 + 2 = 68₁₀`.

Comentario (interpretación propia): en este examen b es el origen y B el destino; la aritmética de B es la del destino, que es el Caso A de las Notas. Control: `152₆ = 68`, y `68` en base 6 es `152`.

## Libros

### Mano, Problems 3-1 a 3-6 — **(c) propia verificada**

El PDF trae los problemas sin solución.[^29]

> **Figura:** resultados de Mano 3-1 a 3-6 con su cálculo.

| Problema | Resultado | Cómo |
|---|---|---|
| 3-1 | `101110₂ = 46`; `1110101₂ = 117`; `110110100₂ = 436` | polinomio de potencias de 2 |
| 3-2 | `(12121)₃ = 151`; `(4310)₅ = 580`; `(50)₇ = 35`; `(198)₁₂ = 260` | p.ej. `4·5³ + 3·5² + 1·5 = 500 + 75 + 5` |
| 3-3 | `1231 = 10011001111₂`; `673 = 1010100001₂`; `1998 = 11111001110₂` | divisiones entre 2 |
| 3-4 | a) `7562 = 16612₈`; b) `1938 = 792₁₆`; c) `175 = 10101111₂` | divisiones entre 8, 16 y 2 |
| 3-5 | `F3A7C2 = 111100111010011111000010₂ = 74723702₈` | cada dígito hex a 4 bits; luego grupos de 3 bits |
| 3-6 | **base `r = 13`** | En base r, `10 = r` y `31 = 3r + 1`. Para `x² − r·x + (3r+1) = 0` la suma de las raíces es `r` y el producto es `3r + 1`: `5 + 8 = 13` y `5·8 = 40 = 3·13 + 1` |

### Stallings, Cap. 19 — **(c) propia verificada**

El PDF solo trae los enunciados (PDF 770).

> **Figura:** resultados de Stallings 19.1, 19.4, 19.12 y 19.15.

| Problema | Resultado |
|---|---|
| 19.1 | a) `12`; b) `3`; c) `28`; d) `60`; e) `42` |
| 19.4 | a) `34,75 = 100010,11₂`; b) `25,25 = 11001,01₂`; c) `27,1875 = 11011,0011₂`. Las tres son exactas (el denominador es una potencia de 2). |
| 19.12 | **Demostración.** Si un real tiene representación binaria finita con `k` dígitos tras el punto, es `x = m / 2ᵏ` con `m` entero. Entonces `x = m·5ᵏ / 10ᵏ`. El numerador `m·5ᵏ` es entero, de modo que `x` tiene a lo sumo `k` dígitos decimales tras la coma. (Ejemplo: `2⁻³ = 125/10³ = 0,125`.) |
| 19.15 | **Generalización:** para pasar de base g a base `gᵏ` se agrupan los dígitos de a k a partir del punto (completando con ceros) y cada grupo es un dígito de la base `gᵏ`; a la inversa, cada dígito de base `gᵏ` se expande a k dígitos de base g, con ceros a la izquierda. Ejemplos: `22₃ = 8₉` (k = 2); `11010₂ = 01 10 10 = 122₄` (k = 2) y `11010₂ = 011 010 = 32₈` (k = 3). Es lo mismo que octal y hexadecimal en las Notas (`k = 3` y `k = 4`). |

Control: 19.12 además se comprobó numéricamente para `1 ≤ k ≤ 11` y `1 ≤ m ≤ 39`.

### Bryant, Practice Problem 2.1 — **(a) oficial** y **(c) propia verificada**

Ítems C y D: **(a) oficial** (solución del libro, impresa 179, PDF 172). Ítems A y B: **(c) propia verificada**, con advertencias. La letra está en impresa 73 (PDF 66).

> **Figura:** resultados de Bryant 2.1, con la fuente de cada ítem.

| Ítem | Resultado | Fuente / verificación |
|---|---|---|
| A. 0x25B9D2 a binario | `0010 0101 1011 1001 1101 0010` = `001001011011100111010010₂` | **(c) propia verificada.** La solución del libro (impresa 179) imprime `0010 0101 1101 1001 1101 0010`, con el tercer grupo mal (`1101` en vez de `1011`, el dígito B). |
| B. `1010111001001001` a hexadecimal | **`AE49₁₆`** (`1010 1110 0100 1001`) | **(c) propia.** |
| C. 0xA8B3D a binario | `1010 1000 1011 0011 1101` = `10101000101100111101₂` | libro, impresa 179 |
| D. `1100100010110110010110` a hexadecimal | `11 0010 0010 1101 1001 0110` → `0x322D96` | libro, impresa 179 |

**Advertencia sobre el ítem B.** La letra del libro (impresa 73) dice `1010111001001001`, pero la solución del libro (impresa 179) resuelve `1100 1001 0111 1011 = C97B`, que **no es el mismo número**. La respuesta del libro no sirve para controlar la letra; por eso B se resolvió acá (`AE49`). Los ítems C y D coinciden con el libro y con el cálculo exacto. El ítem A tiene una errata en la solución del libro (tercer grupo `1101` en vez de `1011`), así que también se resolvió acá.

### Bryant, Practice Problem 2.4 — **(a) oficial**

Solución del libro, impresa 180 (PDF 173): A. `0x6061`; B. `0x603C`; C. `0x607C`; D. `0x9E`. Desarrollo, con la solución del libro:

> **Figura:** los cuatro ítems de Bryant 2.4 con el desarrollo del libro.

```text
A.  0x605C + 0x5  = 0x6061     C (12) + 5 = 17 = 1 con acarreo 1.
B.  0x605C − 0x20 = 0x603C     En el segundo dígito, 5 − 2 = 3,
                               sin préstamo del tercero.
C.  0x605C + 32   = 0x607C     32 en decimal (2⁵) es 0x20 en hexadecimal.
D.  0x60FA − 0x605C = 0x9E     C (12) no cabe en A (10): se toma prestado 16 del
                               segundo dígito (F, 15, queda E, 14);
                               en el segundo dígito, E − 5 = 9.
```

Control: `0x605C + 0x5 = 0x6061`, `0x605C − 0x20 = 0x603C`, `0x605C + 32 = 0x607C`, `0x60FA − 0x605C = 0x9E`.

[^18]: `NOTAS` pág. 3 (`Material_Curso/Temario/01_Sistemas_de_Numeracion/Notas_01_Sistemas_de_Numeracion_2026_v4.6.pdf`). Verificado: verif_01_v4_salida.txt.
[^19]: `NOTAS` pág. 6; `PRES25` pág. 17 (criterios de finalización); OpenFING (2020) p007 (`OF20`). La parte entera termina: `NOTAS` pág. 4. Verificado: verif_01_v4_salida.txt.
[^20]: `NOTAS` págs. 6–7. Verificado: verif_01_v4_salida.txt.
[^21]: `PRES25` pág. 19 y `PRES23` pág. 11 muestran solo la letra de 1 b), 2 d) y 2 e). Verificado: verif_01_v4_salida.txt.
[^22]: `OF20` = `Material_Curso/OpenFING/Practico_2020/2020_practico_00_ej04.md` (id `T01_2020_practico_00_ej04`, duración `00:57:19`). Los bloques son de 5 minutos. En el video el docente anuncia "Práctico 0, ejercicio 4" (numeración del curso 2020); `README_ejercicios.md` de esa carpeta lo identifica con el Ej. 4 de las letras 2023 y 2026. Verificado: verif_01_v4_salida.txt, sección "Práctico 0, Ej. 4".
[^23]: Método a partir del polinomio característico de las Notas (`NOTAS` págs. 2–3: "N = aₙbⁿ + … + a₀b⁰" con `b > aᵢ ≥ 0`). El material no trae solución oficial del Ej. 6 (`P26` pág. 2). Verificado: verif_01_v4_salida.txt.
[^24]: `PRES25` pág. 21 muestra solo la letra del Ej. 7; no hay solución oficial. Verificado: verif_01_v4_salida.txt, secciones "Práctico 0 Ej. 7 (base 3)" y "v4: T3 Práctico 0 Ej. 7 resuelto con aritmética de base 3".
[^25]: `Material_Curso/Temario/01_Sistemas_de_Numeracion/Taller0.pdf`. Verificado: verif_01_v4_salida.txt, secciones "Taller 0".
[^26]: `EX22` = `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2022/solExAC202207.pdf`. Verificado: verif_01_v4_salida.txt.
[^27]: `EX23D` = `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2023/solExAC202312-2.pdf`, "Respuesta", pág. 1 de 11. Verificado: verif_01_v4_salida.txt, sección "v4: Examen diciembre 2023, Pregunta 1 a) (suma binaria sin signo)".
[^28]: `EX24` = `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2024/solExAC202407.pdf`, pág. 4 de 8. Verificado: verif_01_v4_salida.txt.
[^29]: Mano: `Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf`, impresa 90. Stallings: `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf`, PDF 770. Bryant: `Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf`, letra impresa 73 (PDF 66) y solución impresa 179 (PDF 172); Practice Problem 2.4, letra impresa 75 y solución impresa 180 (PDF 173). Verificado: verif_01_v4_salida.txt.

# Capítulo 7 · Siglas

> **Figura:** siglas y variables usadas en el cuadernillo.

| Sigla / variable | Significado |
|---|---|
| **bit** | *binary digit*: dígito binario (0 o 1) |
| **N** | Número (en las preguntas teóricas, el número a convertir) |
| **b**, **B** | Bases (en las Notas, B es el origen y b el destino; en el examen julio 2024, b es el origen y B el destino) |
| **aᵢ** | Dígito de la posición i |
| **0x**, **0**, **0b** | Prefijos de C: hexadecimal, octal y binario |
| **carry** (acarreo) | Dígito que se lleva a la columna siguiente en una suma; el "carry" del examen es el que sale de la columna más significativa |
| **K**, **k** (exponentes) | En el cambio entre una base y su potencia, `B = bᴷ`; en el Taller 0, `k` es la cantidad de bits que se conservan al truncar. No confundir con **K** de kilo |
| **p**, **q** | Numerador y denominador de una fracción irreducible `p/q` |

> **Figura:** abreviaturas de archivos usadas en las notas al pie.

| Abreviatura | Ruta | Qué es |
|---|---|---|
| `NOTAS` | `Material_Curso/Temario/01_Sistemas_de_Numeracion/Notas_01_Sistemas_de_Numeracion_2026_v4.6.pdf` | Notas de Teórico 2026 v4.6 |
| `PRES25` | `Material_Curso/Temario/01_Sistemas_de_Numeracion/Presentacion-practico0_2025.pdf` | Presentación de práctico 2025 |
| `PRES23` | `Material_Curso/Material_Curso_Anterior/Presentaciones Práctico 2023-20261125/Presentacion-practico0-2023.pdf` | Presentación de práctico 2023 |
| `P26` | `Material_Curso/Temario/01_Sistemas_de_Numeracion/Practico0-2026.pdf` | Práctico 0, curso 2026 |
| `P23` | `Material_Curso/Prácticos 2023-20261125/Practico0-2023.pdf` | Práctico 0, curso 2023 |
| `OF20` | `Material_Curso/OpenFING/Practico_2020/2020_practico_00_ej04.md` | Práctico 0, Ej. 4, resuelto en video, OpenFING (2020) |
| `EX22` | `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2022/solExAC202207.pdf` | Examen 22 de julio de 2022, con solución |
| `EX23D` | `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2023/solExAC202312-2.pdf` | Examen 19 de diciembre de 2023, con solución |
| `EX24` | `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2024/solExAC202407.pdf` | Examen 27 de julio de 2024, con solución |
