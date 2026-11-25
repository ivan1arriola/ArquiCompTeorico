---
titulo: "01 · Sistemas de Numeración"
modulo: "01"
parcial: "1er Parcial"
tema_eva: "Temario/01_Sistemas_de_Numeracion"
estilo: "v2"
estado: "revisado 2026-11-25"
fecha: "2026-11-25"
fuentes_principales:
  - "MaterialEnEVAYOpenFING/Temario/01_Sistemas_de_Numeracion/Notas_01_Sistemas_de_Numeracion_2026_v4.6.pdf"
  - "MaterialEnEVAYOpenFING/OpenFING/Teorico_2022/2022_clase_02_sistemas_numeracion_y_codificacion.md"
  - "MaterialEnEVAYOpenFING/OpenFING/Teorico_2014/2014_clase_02_sistemas_numeracion_codigos_errores.md"
  - "MaterialEnEVAYOpenFING/Temario/01_Sistemas_de_Numeracion/Practico0-2026.pdf"
  - "MaterialEnEVAYOpenFING/Temario/01_Sistemas_de_Numeracion/Taller0.pdf"
  - "MaterialEnEVAYOpenFING/Temario/01_Sistemas_de_Numeracion/Presentacion-practico0_2025.pdf"
  - "MaterialEnEVAYOpenFING/OpenFING/Practico_2020/2020_practico_00_ej04.md"
fuentes_complementarias:
  - "MaterialEnEVAYOpenFING/Material_Curso_Anterior/Presentaciones Práctico 2023-20261125/Presentacion-practico0-2023.pdf"
  - "MaterialEnEVAYOpenFING/Prácticos 2023-20261125/Practico0-2023.pdf"
  - "MaterialEnEVAYOpenFING/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2022/solExAC202207.pdf"
  - "MaterialEnEVAYOpenFING/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2024/solExAC202407.pdf"
  - "MaterialEnEVAYOpenFING/General/ObjetivosdeaprendizajeArquitectura2026.md"
  - "MaterialEnEVAYOpenFING/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf"
  - "MaterialEnEVAYOpenFING/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf"
  - "MaterialEnEVAYOpenFING/Bibliografia/Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf"
  - "Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm"
---

# 01 · Sistemas de Numeración

> **Material de estudio (Estilo v2)** · Arquitectura de Computadoras (Facultad de Ingeniería, UdelaR).
>
> **Fuente base:** las Notas de Teórico 2026 v4.6 (bibliografía básica del programa). La teoría sigue el orden de sus secciones 1.1 a 1.6. Las clases de OpenFING, las presentaciones de práctico y los libros complementan.
>
> **Estructura:** Parte I teoría · Parte II cómo resolver · Parte III ejercicios (solo la letra) · Anexo S soluciones · Anexo A siglas · Anexo B registro de fuentes · Faltantes.

## Objetivos de aprendizaje 2026

> **Fuente (objetivos):** `MaterialEnEVAYOpenFING/General/ObjetivosdeaprendizajeArquitectura2026.md` (transcripción de `ObjetivosdeaprendizajeArquitectura2026.pdf`, pág. PDF 1), bloque "Sistemas de numeración [Uso]". Texto copiado literal.

**Sistemas de numeración [Uso]:**

- Realizar conversiones de números entre diferentes bases, aplicando los algoritmos de divisiones/multiplicaciones sucesivas y polinomio característico. **[Aplicar]**
- Utilizar el método de expansión de dígitos para realizar conversiones entre bases B<sup>K</sup> y B. **[Aplicar]**
- Realizar operaciones aritméticas con números en diferentes bases (en particular en base 2 y 16). **[Aplicar]**

## Qué se evalúa

> **Fuente:** letras y respuestas de los exámenes (rutas en Anexo B); `Pruebas_anteriores/indice_por_temas_parciales_examenes.md` (fila "Sistemas de numeración"); Primer parcial 2026 (24 de setiembre de 2026), Pregunta 1 a), pág. 1 de `solPrimerParcialAC2026.pdf`.

| Dónde | Qué pide | Dónde está en este módulo |
|---|---|---|
| Examen julio 2022 (22 de julio de 2022), **Pregunta 4** | Base 64: pasar `z8B+Z` de base 64 a base 2 y `0x5ACFD` de base 16 a base 64. Es la misma letra que el Ej. 8 del Práctico 0 (2026). | Parte III, Anexo S |
| Examen julio 2024 (27 de julio de 2024), **Pregunta 3** | a) explicar el algoritmo para convertir un entero de base b a base B con la aritmética de la base B; b) convertir `152₆` a base 10. | Parte I sec. 3; Parte III; Anexo S |
| Parciales recientes | La conversión de fracciones aparece dentro del punto flotante: Primer parcial 2026, P1 a), pide codificar A = 9,75 y B = 1,375 en media precisión. Corresponde al módulo 03. | `03_Representacion_interna_de_datos.md` |

- Ambos exámenes dicen en las instrucciones: "No puede utilizar material ni calculadora" (`solExAC202207.pdf` y `solExAC202407.pdf`, pág. 1). Las conversiones se hacen a mano.
- El índice de pruebas anteriores también lista el "Parcial 2011" bajo este tema. Su Pregunta 1 trata sobre sistemas de representación y punto flotante (módulo 03), no sobre conversión de bases.

## Qué ejercicio cubre cada objetivo

| Objetivo | Ejercicios que lo cubren (Parte III) |
|---|---|
| **1.** Conversiones con divisiones/multiplicaciones sucesivas y polinomio | Preguntas teóricas a), b), c); Práctico 0 Ej. 1 a 5; Taller 0 "Cambio de base" 1 a 3; Examen 2024 P3; Stallings 19.1, 19.4; Mano 3-1 a 3-4; Bryant 2.1 |
| **2.** Expansión de dígitos B<sup>K</sup> ↔ B | Práctico 0 Ej. 1 f), i), j), k) y Ej. 5; Ej. 8 (= Examen 2022 P4); Taller 0 "Cambio de base" 4; Stallings 19.15; Mano 3-5; Bryant 2.1 |
| **3.** Operaciones aritméticas en otras bases (en particular 2 y 16) | Taller 0 "Aritmética de base b" 1 y 2; Práctico 0 Ej. 6 y 7; Bryant 2.4 (hexadecimal) |

> El material no trae un ejercicio de operaciones aritméticas puras en base 2. Solo aparece la división en binario dentro del Taller 0 "Cambio de base" 1 (método de divisiones con aritmética de la base 2). Está anotado en "Faltantes".

## Tipos de solución (leyenda del Anexo S)

| Marca | Significado |
|---|---|
| **(a) oficial** | Solución que está en un archivo del curso: examen con solución, o solución del libro. |
| **(a') presentación de práctico** | Material oficial, pero las diapositivas solo traen la letra de algunos ítems; ver aviso en Anexo S. |
| **(b) OpenFING** | Resuelto en video, con bloque y marca de tiempo de la transcripción. |
| **(c) propia verificada** | Resuelta acá y verificada con Python (`fractions.Fraction`). Va con la línea "Verificado con cálculo exacto". |
| **(d) no oficial** | Material de estudiantes. No se usa como solución en este módulo. |

Script de verificación: `verif_01.py` y su salida `verif_01.txt` (280 comprobaciones, 0 discrepancias). Quedan en el scratchpad de la sesión de redacción, fuera del repositorio.

Las abreviaturas de las citas (`NOTAS`, `PRES25`, `PRES23`, `P26`, `P23`, `TALLER0`, `OF20`, `EX22`, `EX24`, `MANO`, `STALL`, `BRY`, `ASM`) se definen con su ruta completa al comienzo del Anexo B.

## Índice

1. **Parte I: Teoría** (secciones 1 a 8).
2. **Parte II: Cómo resolver** (un método por tipo de ejercicio).
3. **Parte III: Ejercicios para hacer** (solo la letra).
4. **Anexo S: Soluciones.**
5. **Anexo A: Siglas y variables.**
6. **Anexo B: Registro de fuentes.**
7. **Faltantes.**

---

# PARTE I · TEORÍA

## 1. Sistemas posicionales y sistemas con base

> **Siglas de esta sección**
> - **bit**: *binary digit* (dígito binario): los símbolos 0 y 1 del sistema binario.
> - **N**: número cualquiera. **b**, **B**: bases. **aᵢ**: dígito en la posición i.
> - **ENIAC**: nombre de una computadora histórica. La Clase 02 (2022) p002 la cita como ejemplo de máquina decimal (el material no desarrolla la sigla).

> **Fuente (teoría):** `NOTAS` págs. 2–3 (secciones 1.1 a 1.3); Clase 02 (2022) p001–p003 (`00:00:01–00:15:07`); Clase 02 (2014) p003–p004 (`00:10:21–00:20:24`). **Complemento:** Mano sec. 3-1 (impresa 68, PDF 87); Stallings 19.1–19.2 (PDF 763–765).

### 1.1 Qué es un sistema posicional con base

| Concepto | Qué dice la fuente | Fuente |
|---|---|---|
| Sistema de numeración | Un conjunto de símbolos y un conjunto de reglas de combinación de esos símbolos que permiten representar números enteros y/o fraccionarios. | `NOTAS` pág. 2 (1.1) |
| Sistema posicional | La representación de un número se hace con un conjunto de símbolos y su posición relativa dentro de una expresión (una "tira" de símbolos). Las Notas citan el romano como ejemplo: `VI` es 6 e `IV` es 4. | `NOTAS` pág. 2 (1.2) |
| Sistema con base | Subconjunto de los posicionales que estudia el curso. Un número N se representa con un polinomio. | `NOTAS` pág. 2 (1.3) |

> **Matiz de la Clase 02 (2014) p003–p004:** el docente distingue "posicional" de "posicional de base". Dice que el romano (`XIV` = 10 + (5 − 1) = 14) usa símbolos con valor propio y reglas de suma y resta, pero no es un sistema de base. En un sistema de base, `14` y `41` usan los mismos dos símbolos y representan números distintos porque "el orden importa".

### 1.2 El polinomio característico

```text
N = aₙ·bⁿ + … + a₁·b¹ + a₀·b⁰ + a₋₁·b⁻¹ + a₋₂·b⁻² + …      (NOTAS pág. 2)

  aᵢ  = símbolo del sistema, llamado dígito          0 ≤ aᵢ < b   (la fuente escribe "b > aᵢ ≥ 0")
  b   = base = cantidad de símbolos del sistema

Forma habitual (se omiten las potencias y se separa con coma o punto):
N = aₙ aₙ₋₁ … a₀ , a₋₁ a₋₂ … a₋ₚ
    └ potencias positivas ┘ └ potencias negativas ┘
```

- **La base se escribe siempre en decimal.** Si se la escribiera en el sistema del cual es base, sería `10` (`NOTAS` pág. 2). En la resolución del Ej. 4 (OpenFING 2020, p008, `00:35:14–00:40:12`) el docente dice que "la expresión de la base en cualquier sistema de numeración es 10" (en base 16, `16 = 1·16¹ + 0·16⁰ = 10₁₆`).
- Los dígitos son la representación de los enteros menores que la base.

### 1.3 Los cuatro sistemas del curso y sus notaciones

> **Fuente:** `NOTAS` pág. 3; `PRES25` págs. 3–7.

| Sistema | Base | Símbolos | Notación (Notas, pág. 3) |
|---|---|---|---|
| Decimal | 10 | 0 a 9 | Sin indicación se asume base 10 |
| Binario | 2 | 0 y 1 (**bit**) | Subíndice, o sufijo `b` (`1101b`) |
| Octal | 8 | 0 a 7 | Subíndice, o sufijo `o` o `q` |
| Hexadecimal | 16 | 0 a 9 y A, B, C, D, E, F | Subíndice, sufijo `h` (`A2Fh`) o prefijo `0x` (`0xA2F`) |

La base se indica con un subíndice al final del número. Las notaciones de C (`0x`, `0`, `0b`) están en la sección 6.

**Contar de 0 a 10 en distintas bases** (`PRES25` págs. 4–7, tabla armada de a una fila por diapositiva; verificada):

```text
Base 10   0  1  2  3   4   5   6   7   8    9    10
Base 8    0  1  2  3   4   5   6   7   10   11   12
Base 3    0  1  2  10  11  12  20  21  22   100  101
Base 2    0  1  10 11  100 101 110 111 1000 1001 1010
```

### 1.4 Ejemplos resueltos de las Notas (pág. 3)

```text
1101₂      = 1·2³ + 1·2² + 0·2¹ + 1·2⁰                          = 13
1011,11₂   = 1·2³ + 0·2² + 1·2¹ + 1·2⁰ + 1·2⁻¹ + 1·2⁻²         = 11,75
A2F₁₆      = 10·16² + 2·16¹ + 15·16⁰ = 2560 + 32 + 15           = 2607
```

> Verificado con cálculo exacto (`verif_01.txt`, secciones "Teoría: ejemplos de las Notas").

**Otros ejemplos del curso:** `123 = 1·10² + 2·10¹ + 3·10⁰ = 100 + 20 + 3` y `101₂ = 1·2² + 0·2¹ + 1·2⁰ = 5` (Clase 02 (2022) p001–p003). En la Clase 02 (2022) p003 el docente acuerda que si no se aclara la base, se asume la 10.

**Complemento de los libros:**

| Libro | Ejemplo | Verificado |
|---|---|---|
| Mano, sec. 3-1 (impresa 68) | `(101101)₂ = 45`; `(736,4)₈ = 478,5`; `(F3)₁₆ = 243`. Usa la notación `(número)ᵣ`. | Sí |
| Stallings 19.1 (PDF 764) | `472,256 = 4·10² + 7·10¹ + 2·10⁰ + 2·10⁻¹ + 5·10⁻² + 6·10⁻³` | Sí |
| Stallings 19.2 (PDF 765) | `1001,101₂ = 2³ + 2⁰ + 2⁻¹ + 2⁻³ = 9,625₁₀` | Sí |

### 1.5 Por qué las computadoras son binarias

> **Fuente:** Clase 02 (2014) p001–p002 (`00:00:19–00:10:21`); Clase 02 (2022) p002 (`00:05:02–00:10:05`). Stallings 19.4 (PDF 767) dice lo mismo en una línea.

```mermaid
flowchart LR
    A["Dígito = magnitud física<br/>(corriente o voltaje)"] --> B["Decimal: 10 niveles<br/>por distinguir"]
    A --> C["Binario: 2 niveles<br/>(encendido / apagado)"]
    B --> D["Ruido y degradación<br/>confunden niveles<br/>cercanos"]
    C --> E["Dos estados son fáciles<br/>de distinguir:<br/>máquinas confiables"]
```

- **Clase 02 (2014) p002:** para construir el hardware hay que asociar los símbolos con magnitudes físicas. Con dígitos decimales habría 10 niveles; con dígitos binarios solo 2. Distinguir 2 estados es más robusto frente al error (distorsiones, inducciones, atenuaciones). Conclusión del docente: las binarias son "más fáciles de diseñar" y "robustas". La contracara es que no trabajan en el sistema al que estamos acostumbrados.
- **Clase 02 (2022) p002:** la ENIAC era decimal; las computadoras que le sucedieron pasaron a ser binarias. Las magnitudes físicas no son 100 % confiables, y con 2 niveles es mucho más simple diferenciar los estados.
- **Stallings 19.4 (PDF 767):** "Because of the inherent binary nature of digital computer components, all forms of data within computers are represented by various binary codes."

## 2. Potencias de 2

> **Siglas de esta sección**
> - **byte**: grupo de 8 bits (Clase 02 (2022) p003 lo usa como "8 bits, que es un byte").
> - **n**: exponente de la potencia.

> **Fuente (potencias de 2):** Clase 02 (2022) p003–p004 (`00:10:05–00:20:11`); Clase 02 (2014) p004 (`00:15:22–00:20:24`); Práctico 0, Ej. 4, OpenFING (2020) p005 (`00:20:06–00:25:07`).

Las clases piden memorizar la tabla: la Clase 02 (2022) p003 dice que conviene memorizar "hasta la potencia de 2 a la 8, que es típicamente 8 bits, que es un byte", y la Clase 02 (2014) p004 la llama "la tabla del 2 de potencia de 2". Los valores son aritmética y están verificados con Python.

| n | 2ⁿ | Dicho en |
|---:|---:|---|
| 0 | 1 | Clase 02 (2022) p003; Clase 02 (2014) p004; OF20 (2020) p005 |
| 1 | 2 | ídem |
| 2 | 4 | ídem |
| 3 | 8 | ídem |
| 4 | 16 | ídem |
| 5 | 32 | ídem |
| 6 | 64 | ídem |
| 7 | 128 | ídem |
| 8 | 256 | Clase 02 (2022) p004 |
| 9 | 512 | Clase 02 (2014) p004; OF20 (2020) p005 |
| 10 | 1024 | Clase 02 (2022) p004; Clase 02 (2014) p004; OF20 (2020) p005 (el docente lo asocia a "K") |
| 11 | 2048 | Clase 02 (2014) p004; OF20 (2020) p005 |
| 12 | 4096 | OF20 (2020) p005 |
| 13 | 8192 | Clase 02 (2014) p004; OF20 (2020) p005 |
| 14 | 16384 | Clase 02 (2014) p004; OF20 (2020) p005 |
| 15 | 32768 | Clase 02 (2022) p004; Clase 02 (2014) p004; OF20 (2020) p005 |
| 16 | 65536 | Clase 02 (2014) p004 |

> **Aviso sobre las transcripciones automáticas.** En la Clase 02 (2022) p004 la transcripción escribe mal 2¹⁴ y 2¹⁶ ("16.536", "65.000"), y en la Clase 02 (2014) p004 escribe 2¹² como "cuatro mil veintiséis". Esos números **no se citan**: los valores de arriba salen de la aritmética, verificada en `verif_01.txt`, y se apoyan en las partes de las clases que sí están bien transcriptas.

**Atajos que muestran las clases** (todos verificados):

```text
2¹⁴ = 16 · 1024 = 16384                        (Clase 02 (2022) p004: "16 por 1.024")
2¹⁶ = 256 · 256 = 65536                        (Clase 02 (2014) p004: "dos a la ocho a la dos")
2²⁰ = (2¹⁰)² = 1048576                         (Clase 02 (2014) p004: "mil veinticuatro a la dos es dos a la veinte")
número de 16 bits = parte alta · 256 + parte baja   (Clase 02 (2022) p004: la parte alta tiene 8 bits)
1536 = 1024 + 512 = 2¹⁰ + 2⁹                   (OF20 (2020) p005)
```

La Clase 02 (2022) p004 agrega que en el examen no se puede usar calculadora, así que hay que hacer la multiplicación a mano.

## 3. Conversión de números enteros (casos A y B)

> **Siglas de esta sección**
> - **B**: base de origen. **b**: base de destino (convención de las Notas).
> - **Nₖ**: cociente de la división número k. **aₖ**: dígito k del resultado.

> **Fuente (conversión de enteros):** `NOTAS` págs. 3–5 (sección 1.4). Complementos: `PRES25` págs. 9–12 (misma teoría y ejemplos); Clase 02 (2022) p003–p004; Clase 02 (2014) p004; Stallings 19.3 "Integers" (PDF 765–766).

**Planteo (`NOTAS` pág. 3).** Dado N entero en base B, `N = AₙBⁿ + … + A₀B⁰`, se busca su expresión en base b: los valores `aₘ, aₘ₋₁, …, a₀`.

| | Caso A | Caso B |
|---|---|---|
| **Aritmética que se usa** | La de la base **b** (destino) | La de la base **B** (origen) |
| **Cuándo es útil** | "Muy útil para pasar de cualquier base a la base 10" | "Muy útil para pasar de base 10 a cualquier base" |
| **Método** | Polinomio característico: se expresan los símbolos `Aᵢ` y la base `B` en base b y se evalúa el polinomio con las operaciones de base b | Divisiones sucesivas entre b, hechas en aritmética de base B |
| **Resultado** | El valor del polinomio | Los restos, leídos del último al primero |

```mermaid
flowchart TD
    S["Entero N en base B<br/>quiero base b"] --> Q{"¿b es 10?"}
    Q -- "sí (cualquier base a 10)" --> A["Caso A: polinomio<br/>con aritmética decimal"]
    Q -- "no, B es 10" --> Bc["Caso B: divisiones sucesivas<br/>entre b"]
    Q -- "ninguna es 10" --> O["Operar en la base b (Caso A),<br/>o pasar primero por base 10<br/>(NOTAS pág. 5)"]
```

> **Nombres de las bases según la fuente.** Las Notas llaman **B** al origen y **b** al destino. El Taller 0 usa **b** para el origen y **p** para el destino ("División por p usando aritmética de base b"). El examen julio 2024, P3, dice "de una base b a una base B utilizando la aritmética de la base B" (aquí **b** es el origen y **B** el destino). Antes de contestar una letra, hay que fijar qué base es origen y cuál es destino.

### 3.1 Caso A: polinomio característico

> **Fuente:** `NOTAS` pág. 4 (ejemplo); `PRES25` pág. 10.

**Ejemplo de las Notas: convertir `A2Fh` a decimal.**

```text
A2Fh = 10·16² + 2·16¹ + 15·16⁰ = 2560 + 32 + 15 = 2607

Expreso los símbolos en base b (10):   A₁₆ → 10₁₀    2₁₆ → 2₁₀    F₁₆ → 15₁₀
Expreso la base B (10₁₆) en base b:    10₁₆ → 16₁₀
```

(`PRES25` pág. 10 agrega la anotación de los símbolos y de la base B; `A2F₁₆ = 2607` está verificado.)

### 3.2 Caso B: divisiones sucesivas

> **Fuente:** `NOTAS` págs. 4–5; `PRES25` pág. 11.

Todo número se puede escribir como `N = b·N₁ + a₀`, `N₁ = b·N₂ + a₁`, …, `Nₙ₋₁ = b·Nₙ + aₙ₋₁`. Se repite la división entera entre b hasta llegar a un `Nₙ` menor que b (la próxima división daría cociente 0). Los valores `a₀ … aₙ₋₁` son los restos de las divisiones de N entre b, hechas en la aritmética de la base B. El último cociente `Nₙ` es el dígito más significativo.

```text
N | b
a₀   N₁ | b
     a₁   N₂ | b
          …     Nₙ | b
                aₙ   0
```

**Ejemplo de las Notas, pág. 4: convertir 653 a binario.**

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

**Ejemplo de las Notas, pág. 5: convertir 653 a base 5.**

```text
653 | 5
  3   130 | 5
      0    26 | 5
           1    5 | 5
                0   1
                    1         →   653 = 10103₅
```

> Verificado con cálculo exacto: cocientes `326, 163, 81, 40, 20, 10, 5, 2, 1` y restos `1,0,1,1,0,0,0,1,0,1` (de a₀ a aₙ) para base 2; cocientes `130, 26, 5, 1` y restos `3,0,1,0,1` para base 5.

**Dos formas de armar el resultado.**

| Forma | Qué dice | Fuente |
|---|---|---|
| Restos al revés | "Hago todas las divisiones una tras otra y después armo el número al revés": el primer resto es el dígito menos significativo. | Clase 02 (2022) p004; Clase 02 (2014) p004 ("los restos al revés son el número") |
| Restar potencias | Para 29: 16 + 8 + 4 + 1 → `11101₂`; se resta la mayor potencia que entra y se sigue con el resto. | Clase 02 (2022) p004 (planteo) y p005 (alternativa que un alumno propone y el docente acepta: "se puede hacer así también") |

**Nota de las Notas (pág. 5).** Los ejemplos son siempre de decimal a otra base. Para pasar de una base b (b ≠ 10) a otra B existe la posibilidad de hacer las operaciones con la base b o, "por simplicidad", cambiar primero a base 10 y luego a la base B.

**Complemento: Stallings 19.3 (PDF 765–766).** Divide N entre 2 repetidamente: `N = 2·N₁ + R₀`, `N₁ = 2·N₂ + R₁`, … Los restos y el último cociente, 1, dan los dígitos en orden de significancia creciente. Su Fig. 19.1 resuelve `11₁₀ = 1011₂` y `21₁₀ = 10101₂` (verificados).

## 4. Conversión de números con parte fraccionaria (casos A y B)

> **Siglas de esta sección**
> - **Ne**, **Nf**: parte entera y parte fraccionaria de N.
> - **P(x)**: polinomio auxiliar de la parte fraccionaria (Notas, pág. 5).

> **Fuente (conversión de fraccionarios):** `NOTAS` págs. 5–6 (sección 1.5); `PRES25` págs. 13–15; Práctico 0, Ej. 4, OpenFING (2020) p002–p003 (`00:05:01–00:15:03`); Stallings 19.3 "Fractions" (PDF 767–768).

**Planteo (`NOTAS` pág. 5).** `N = Ne + Nf = aₙbⁿ + … + a₁b + a₀ + a₋₁b⁻¹ + …`. La parte fraccionaria sigue siempre a la parte entera en cualquier base. Por eso **Ne se convierte como antes y Nf se convierte por separado**. Dadas `Nf = A₋₁B⁻¹ + A₋₂B⁻² + …` (base B) y `Nf = a₋₁b⁻¹ + a₋₂b⁻² + …` (base b):

| | Caso A | Caso B |
|---|---|---|
| **Aritmética** | La de la base **b** (destino) | La de la base **B** (origen) |
| **Útil para** | Pasar de cualquier base a base 10 | Pasar de base 10 a cualquier base |
| **Método** | Se arma `P(x) = A₋₁x + A₋₂x² + … + A₋ₘxᵐ` y se evalúa en `x = B⁻¹` con aritmética b | Se multiplica por b; la parte entera del producto es el dígito; se resta y se repite |

### 4.1 Caso A: polinomio en x = B⁻¹

**Ejemplo de las Notas, pág. 5–6: pasar `0.213₈` a base decimal.**

```text
N    = 2·8⁻¹ + 1·8⁻² + 3·8⁻³            →   P(x) = 3·x³ + x² + 2·x      con x = 8⁻¹ = 1/8 = 0.125

P(x) = 3·0.125³ + 0.125² + 2·0.125 = 0.005859375 + 0.015625 + 0.25 = 0.27148…
```

> Verificado con cálculo exacto: `0.213₈ = 139/512 = 0.271484375`. Las Notas escriben `0.27148...` (el valor completo es 0.271484375).

### 4.2 Caso B: multiplicaciones sucesivas

Como cada coeficiente `a₋ᵢ` es un entero, `b·Nf = a₋₁ + a₋₂b⁻¹ + …`: la parte entera de `b·Nf` es `a₋₁`. Se resta `a₋₁` y se multiplica de nuevo por b para obtener `a₋₂`, y así hasta tener "tantos coeficientes como se deseen". **Las Notas advierten que en este procedimiento puede ocurrir que el proceso no termine.**

**Ejemplo de las Notas, pág. 6: convertir `653.61` a base 2.**

```text
2·(0.61) = 1.22  ⇒  a₋₁ = 1
2·(0.22) = 0.44  ⇒  a₋₂ = 0
2·(0.44) = 0.88  ⇒  a₋₃ = 0
2·(0.88) = 1.76  ⇒  a₋₄ = 1
2·(0.76) = 1.52  ⇒  a₋₅ = 1

653 = 1010001101b    ⇒    653.61 = 1010001101.10011…b
```

> Verificado con cálculo exacto: los cinco productos son `1.22, 0.44, 0.88, 1.76, 1.52` y los cinco primeros bits `10011`. **Nota de verificación (propia):** el desarrollo binario de 0,61 no termina; después de dos bits (`10`) se repite un período de 20 (`01110000101000111101`). Eso es lo que indican los puntos suspensivos de las Notas.

### 4.3 Libro: Stallings 19.3 (PDF 767–768)

- Mismo algoritmo: multiplicar por 2 la parte fraccionaria; el dígito a la izquierda del punto (0 o 1) es el siguiente bit, empezando por el más significativo; la parte fraccionaria del producto se usa en el paso siguiente.
- "This process is not necessarily exact": una fracción decimal con finitas cifras puede requerir infinitas cifras binarias; entonces el algoritmo "is usually halted after a prespecified number of steps, depending on the desired accuracy".
- Fig. 19.2: `0.81₁₀ = 0.110011₂` (aproximadamente, 6 bits) y `0.25₁₀ = 0.01₂` (exacto). Ambos verificados.

## 5. Representación exacta y aproximada, números periódicos y criterio de parada

> **Siglas de esta sección**
> - **Período**: grupo de cifras que se repite indefinidamente en la parte fraccionaria.
> - **Preperíodo**: cifras que preceden al período (término del cálculo propio del módulo; la fuente solo dice "parte periódica").

> **Fuente (exacta y aproximada):** `PRES25` págs. 16–17 y `PRES23` pág. 9 (las diapositivas oficiales). Para completar lo que las diapositivas no responden: Práctico 0, Ej. 4, OpenFING (2020) p003 y p007 (`00:10:02–00:15:03` y `00:30:11–00:35:14`); `NOTAS` pág. 6; Stallings 19.3 (PDF 767); Taller 0 pág. 2.

### 5.1 Lo que dicen las diapositivas

| Diapositiva | Contenido (copiado) |
|---|---|
| `PRES25` pág. 16 = `PRES23` pág. 9 | "El proceso de conversión de números entre bases no necesariamente es exacto. Al convertir de una base a la otra puede ocurrir que se requiera un número infinito de dígitos para representar el número en la nueva base. En estos casos es necesario definir un criterio de parada." |
| `PRES25` pág. 17 | Tres criterios de parada: **1.** "Alcanzar un número definido de decimales (precisión)". **2.** "Determinar la parte periódica de la fracción". **3.** "Un número máximo de iteraciones permitidas". Pregunta de la diapositiva: "Cuál de estas opciones da una presentación exacta?" (la palabra está así en la diapositiva). |

> **La diapositiva no responde su propia pregunta.** `PRES23` no incluye la diapositiva de los tres criterios (su pág. 9 corresponde solo a `PRES25` pág. 16). Lo que sigue completa la respuesta con otras fuentes y lo marca como interpretación.

### 5.2 Qué agregan las otras fuentes

| Criterio | ¿Representación exacta? | Respaldo |
|---|---|---|
| El producto da **0** (la parte fraccionaria se anula) | **Sí.** "Me detengo porque el número tiene una expresión exacta en ese sistema de representación." | OF20 (2020) p003; ejemplo `0,25 = 0,01₂` en p003 |
| **Determinar la parte periódica** (se repite una parte fraccionaria ya vista) | **Sí, si se escribe el período**: el docente deja la respuesta "expresada de esa manera" (con una rayita sobre el período). Si se cortan las cifras sin marcar el período, es aproximada. | OF20 (2020) p007, p008–p009 (ejemplo `16,16 = 10,28F5C̄₁₆`) |
| **Número definido de decimales / precisión** | **No** (aproximación): "lo que diga la letra", y "todo lo demás ... no forma parte de lo que se solicitó". *Interpretación (b).* | OF20 (2020) p007; Stallings 19.3 (PDF 767) |
| **Máximo de iteraciones** | **No** (aproximación). *Interpretación (b).* | Stallings 19.3 ("halted after a prespecified number of steps") |
| Límite del sistema de representación | No aplica al Práctico 0; aparece en punto flotante (módulo 03) | OF20 (2020) p007 |

**Otros criterios que da el docente en OF20 (2020) p007** (`00:30:11–00:35:14`):

1. Si se obtiene 0: se detiene (es el caso trivial; el número es exacto).
2. Si se identifica periodicidad: se identifica el período y se deja expresado.
3. Lo que diga la letra: "siempre hay que leer la letra" (por ejemplo, un máximo de cifras decimales).
4. El límite del sistema de representación (mantisa de punto flotante, tema del módulo 03).
5. Si no hay 0, ni período, ni indicación en la letra, un número "razonable" de cifras: "no hagan dos cifras nada más, tampoco hagan 50". En el ejemplo, el docente paró en 9 cifras.

**Los dos casos que ilustra el material (verificados con cálculo exacto):**

| Caso | Fuente | Qué pasa |
|---|---|---|
| `0,63₁₀` a base 2 | Taller 0 pág. 2, "Cambio de base" 2 | No termina: tras 2 cifras (`10`) se repite un período de 20 cifras. |
| `0,333…₁₀` a base 3 | Taller 0 pág. 2, "Cambio de base" 3 | Es `0,1₃`: infinito en base 10, finito en base 3. |

### 5.3 Preguntas de la fuente sin respuesta

- La pregunta de `PRES25` pág. 17 ("Cuál de estas opciones da una presentación exacta?") no tiene respuesta en la diapositiva. La respuesta de arriba sale de OF20 (2020) y de Stallings; es lectura nuestra de esas fuentes.
- El material no da una regla general para saber de antemano si una fracción es exacta en una base. Esa regla, la verificación con Python y su uso en el Ej. 4 están en la Parte II, sec. 3, marcadas como propias.

## 6. Bases 8 y 16 y expansión de dígitos B<sup>K</sup> ↔ B

> **Siglas de esta sección**
> - **hex**: abreviatura coloquial de hexadecimal (la usa Bryant).
> - **0x**, **0**, **0b**: prefijos del lenguaje C para constantes hexadecimales, octales y binarias.

> **Fuente (bases 8 y 16):** `NOTAS` págs. 6–7 (sección 1.6) con la Tabla 1; Clase 02 (2022) p005–p007 (`00:20:11–00:35:22`); Clase 02 (2014) p005–p006 (`00:20:24–00:30:24`); `PRES25` pág. 18; Stallings 19.4 (PDF 767–769); Bryant 2.1.1 (impresa 72–73, PDF 65–66).

### 6.1 Por qué existe el hexadecimal

- **Clase 02 (2022) p005:** en binario "enseguida los números son enormes, una cantidad de unos y ceros" y se vuelve engorroso escribirlos. Se usaba bastante la base 8; hoy se usa básicamente la 16, que tiene una propiedad: es muy fácil pasar de base 2 a base 16.
- **Clase 02 (2014) p005:** las direcciones de memoria son números y se pueden escribir en cualquier base. El hexadecimal aparece porque tiene menos símbolos y es potencia de 2: se escribe cuatro veces menos. Una dirección de 32 bits necesita 8 dígitos hexadecimales (verificado: 32 / 4 = 8). Un número no cambia de cantidad por escribirse en otra base (14 manzanas = `1110₂` manzanas = `E₁₆` manzanas).
- **Stallings 19.4 (PDF 769):** tres razones: es más compacto que el binario; en la mayoría de las computadoras los datos binarios ocupan un múltiplo de 4 bits; la conversión es "extremely easy".

### 6.2 Base 8: grupos de 3 bits

> **Fuente:** `NOTAS` págs. 6–7; Clase 02 (2022) p007.

Como `8 = 2³`, cada dígito octal corresponde a 3 dígitos binarios. **Binario a octal:** se divide en grupos de 3 bits **a partir del punto binario** y se asigna el dígito octal a cada grupo. **Octal a binario:** se convierte cada dígito octal a 3 bits, **sin olvidar los ceros a la izquierda**.

```text
Ejemplo de las Notas, pág. 6:  11001010011.111110011₂ a base 8

Parte entera (desde el punto hacia la izquierda):   011 | 001 | 010 | 011   →   3 1 2 3
Parte fraccionaria (desde el punto hacia la derecha): 111 | 110 | 011        →   7 6 3

La fuente escribe:  11001010011.111110011 = 3123.7630₈
Nota de verificación (cálculo con Python): da 3123.763₈.
```

> **Nota de verificación sobre la pág. 6 de las Notas.** Los bits de la fracción son `111 110 011`, solo tres grupos, que dan `763`. El `0` final de `7630` no cambia el valor (`3123,7630₈ = 3123,763₈ = 829427/512`, verificado). La fuente se transcribe sin modificar; el cero sobrante es inocuo, pero no corresponde a ningún grupo de bits.

```text
Ejemplo de las Notas, pág. 7:  732₈ a binario

  7₈ = 111b
  3₈ = 011b      ⇒   732₈ = 111011010b      (474 en decimal; verificado)
  2₈ = 010b
```

### 6.3 Base 16: grupos de 4 bits y Tabla 1

> **Fuente:** `NOTAS` pág. 7; Clase 02 (2022) p006–p007; Clase 02 (2014) p005–p006.

El equivalente hexadecimal de un binario se obtiene dividiendo en grupos de 4 bits, **rellenando con ceros a la izquierda en la parte entera y a la derecha en la parte fraccionaria**. Para pasar de hexadecimal a binario se hace al revés.

**Tabla 1 de las Notas (pág. 7), binario ↔ hexadecimal. Es la tabla que las clases piden memorizar** (Clase 02 (2022) p006: "la otra tablita que ustedes se tienen que aprender de memoria"):

```text
0000 0     0100 4     1000 8     1100 C
0001 1     0101 5     1001 9     1101 D
0010 2     0110 6     1010 A     1110 E
0011 3     0111 7     1011 B     1111 F
```

```text
Ejemplo de las Notas, pág. 7:   1101101110000110.10100011  =  DB86.A3h

Entera:       1101 | 1011 | 1000 | 0110   →   D  B  8  6
Fraccionaria: 1010 | 0011                  →   A  3

Inverso:   DB86.A3h  →  D=1101  B=1011  8=1000  6=0110 . A=1010  3=0011
                      =  1101101110000110.10100011b
```

**Ejemplos de las clases:**

| Ejemplo | Resultado | Fuente |
|---|---|---|
| `0x1A3` a binario (cada dígito a 4 bits; el `1` inicial no necesita ceros a la izquierda) | `0001 1010 0011` → `110100011`. La clase anota el binario con una `B` final. | Clase 02 (2022) p007 |
| `1101 0111 1110` a hexadecimal | `D7E` | Clase 02 (2022) p007 |
| Un grupo incompleto | Se rellena con ceros: "Siempre estamos asumiendo que podemos rellenar con cero para completar los cuatro dígitos binarios". | Clase 02 (2022) p007 |
| `1A2E₁₆` | Es un hexadecimal. Equivale a 6702 en decimal (verificado). | Clase 02 (2022) p006 |
| Dirección de 32 bits | 8 dígitos hexadecimales. | Clase 02 (2014) p005 |
| Ceros a la izquierda | En un sistema de numeración no son significativos; en representación de datos sí lo serán (módulo 03). | Clase 02 (2014) p006 |

### 6.4 Expansión de dígitos B<sup>K</sup> ↔ B (objetivo 2)

Las Notas desarrollan este método para dos casos: `8 = 2³` y `16 = 2⁴`. La formulación general, con una base b y su potencia bᵏ, **se pide como pregunta** en el Taller 0 ("Cambio de base" 4 a): "Proponga un método para convertir números de base b a base bᵏ y viceversa") y en Stallings 19.15. En el material:

- **Práctico 0, Ej. 4, OpenFING (2020) p004** (`00:15:03–00:20:05`): cuando la base destino es una potencia de la base origen, "simplemente puedo agrupar los dígitos". Se agrupa de a 4 porque 16 = 2⁴, también en la parte fraccionaria; para completar el grupo de 4 se agregan ceros a la derecha de la coma, lo que no cambia el valor (`1011,01₂ = 1011,0100₂`).
- La solución propia del Taller 0 "Cambio de base" 4 y de Stallings 19.15 está en el Anexo S (marcada **(c)**).

### 6.5 Notación de las constantes en C y en ensamblador

> **Fuente:** `PRES25` pág. 18 (= `PRES23` pág. 10); Clase 02 (2022) p006 (`00:25:14–00:30:13`); Bryant 2.1.1 (impresa 72).

| Base | Prefijo en C (`PRES25` pág. 18) | Ejemplo de la diapositiva |
|---|---|---|
| Hexadecimal | `0x` | `0x10` |
| Decimal | no requiere prefijo | `10000` |
| Octal | `0` | `020` |
| Binario | `0b` o `0B` | `0b10000` |

- La diapositiva dice que "los lenguajes de programación posibilitan definir constantes numéricas en distintas bases". La Clase 02 (2022) p006 cuenta que los ensambladores antiguos escribían el hexadecimal empezando con un dígito y terminando en `H` (por ejemplo `0FA5H`), y que "más modernamente se adoptó la anotación que usa el lenguaje C": `0x`. **En el curso se usa la notación `0x`**, y "si no hay ninguna indicación, el número está representado en decimal".
- **Bryant 2.1.1 (impresa 72):** en C, las constantes que empiezan con `0x` o `0X` son hexadecimales; las letras A a F pueden ser mayúsculas o minúsculas (`0xFA1D37B`, `0xfa1d37b`).
- Cuidado con el prefijo `0` en C: según la diapositiva, `020` es octal, o sea `2·8 = 16` en decimal (cuenta propia). Un cero a la izquierda en una constante de C cambia la base.

### 6.6 Complemento de los libros

| Libro | Contenido | Verificado |
|---|---|---|
| **Bryant 2.1.1** (impresa 72–73) | Un byte va de `00000000₂` a `11111111₂`, es decir de 0 a 255. Hex a binario: se expande cada dígito, `0x173A4C = 0001 0111 0011 1010 0100 1100`. Binario a hex: se agrupa de a 4, y si no es múltiplo de 4 el **grupo con menos de 4 bits es el de más a la izquierda**: `1111001010110110110011 = 11 1100 1010 1101 1011 0011 = 3CADB3`. Truco: memorizar el valor decimal de A, C y F; B, D y E salen de ellos. | Sí |
| **Bryant 2.1.1** (impresa 73) | Decimal a hexadecimal por divisiones entre 16: `314156 = 0x4CB2C` (restos 12 (C), 2, 11 (B), 12 (C), 4). Hexadecimal a decimal: `0x7AF = 7·16² + 10·16 + 15 = 1967`. | Sí |
| **Stallings 19.4** (PDF 768–769) | Ejemplo `110111100001 = 1101 1110 0001 = DE1₁₆`. `2C₁₆ = 2·16¹ + 12·16⁰ = 44`. Tabla 19.1. **La Tabla 19.1 impresa trae mal el binario de 31 y de 255; la fe de erratas de la 8.ª ed. (`Errata-COA8e-0911.pdf`, pág. 1, entrada "19-7 T19.1") dice que 255 es `1111 1111` y 31 es `0001 1111`.** Si un libro contradice al curso, manda el curso; acá no hay contradicción, sino una errata. | Sí (también 255 y 31) |

## 7. Aritmética en base b

> **Siglas de esta sección**
> - **Tabla de adición / multiplicación de la base b**: tabla con la suma o el producto de cada par de dígitos de la base, escrita en esa misma base.

> **Fuente (aritmética en base b):** `NOTAS` pág. 3 (la menciona solo dentro del Caso A); Taller 0 pág. 1, "Aritmética de base b"; Bryant 2.1.1, Practice Problem 2.4 (letra en impresa 75, PDF 68; solución en impresa 180, PDF 173).

**Lo que dicen las fuentes:**

- `NOTAS` pág. 3: el Caso A se hace "realizando las operaciones en la base b". Las Notas no tienen una sección propia de aritmética en base b ni ejercicios.
- **Taller 0 pág. 1:** "Las operaciones entre números de base b se llevan a cabo conforme con las tablas de adición y multiplicación correspondientes a dicha base." La consigna 1) pide construir esas tablas para la base 5 y la 2) pide sumar, multiplicar y dividir (hasta una cifra decimal) usando aritmética de base 5. Los objetivos del Taller incluyen "Trabajar en aritmética en una base distinta a la decimal", y la introducción propone trabajar "en otras bases sin pasar por la base decimal". La letra completa está en la Parte III; la solución, en el Anexo S.
- **Bryant Practice Problem 2.4:** pide resolver sumas y restas de hexadecimales "sin convertir a decimal ni a binario"; la pista del libro es adaptar los métodos de la suma y la resta decimales a base 16.

**Acarreo y préstamo en base b** (tal como los explica la solución de Bryant 2.4, impresa 180):

| Operación en hex | Qué se hace | Resultado |
|---|---|---|
| `C + 5` (dígito menos significativo de `0x605C + 0x5`) | `C` vale 12; `12 + 5 = 17 = 1·16 + 1`: se escribe 1 y **se lleva 1** | `0x6061` |
| `A − C` (de `0x60FA − 0x605C`) | A vale 10 y C vale 12: se **toma prestado 16** del segundo dígito (que era `F`, 15, y queda `E`, 14). Dígito menos significativo: `16 + 10 − 12 = 14 = E` (cuenta propia). Segundo dígito: `E − 5 = 9` (lo dice el libro). | `0x9E` |

El ejemplo completo con sus cuatro ítems está en la Parte II, sec. 5.

## 8. Puente con el Laboratorio 1 (`obligatorio.asm`)

> **Siglas de esta sección**
> - **ASM**: *assembly* (lenguaje ensamblador). Acá, el archivo `obligatorio.asm` del Laboratorio 1 (MOAB).
> - **VACIO**, **ES**, **AREA_MEMORIA**: nombres de constantes definidos en el propio archivo.

> **Fuente (Laboratorio 1):** `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm`, líneas 10, 13, 49, 58, 60, 147 y 148. **Cada línea se comparó con el archivo real el 2026-11-25** (texto copiado tal cual). La relación segmento × 16 viene de `Laboratorio1/Documentacion/CONCEPTOS_DE_8086.md` sec. 2 (documentación propia del proyecto, no del curso).

```asm
10: VACIO equ 0x8000
13: #define ES 7000h
49: AREA_MEMORIA equ 4096; 4096 bytes de memoria (2048 palabras de 16 bits)
58:     mov ax, VACIO         ; Valor a inicializar en la memoria
60: 	mov cx, AREA_MEMORIA
147:         mov CX, ES:[si]  ; Carga el valor en la dirección de memoria apuntada por ES:SI en CX
148:         cmp CX, VACIO  ; Compara si el valor es VACIO
```

El mismo archivo usa las **dos notaciones hexadecimales** de las Notas (pág. 3) y de la Clase 02 (2022) p006: el prefijo `0x` (línea 10) y el sufijo `h` (línea 13).

| Constante | Conversión (este módulo) | Verificado |
|---|---|---|
| `VACIO equ 0x8000` (línea 10) | Dígitos `8 0 0 0` → con la Tabla 1, `1000 0000 0000 0000₂`. Como entero sin signo de 16 bits vale `8·16³ = 32768 = 2¹⁵`. | Sí |
| `AREA_MEMORIA equ 4096` (línea 49) | `4096 = 2¹²`. Bryant 2.1.1 (impresa 73): para `x = 2ⁿ` con `n = i + 4j` se escribe un dígito inicial (1, 2, 4 u 8 según `i`) seguido de `j` ceros hexadecimales. Acá `n = 12 = 0 + 4·3`, entonces `0x1000`. El comentario de la línea dice "2048 palabras de 16 bits" (4096 / 2). | Sí |
| `#define ES 7000h` (línea 13) | `7000h = 0111 0000 0000 0000₂`. Multiplicar por `10h` en hexadecimal agrega un cero a la derecha, igual que multiplicar por `10` en decimal agrega un cero (porque `10` es la base escrita en su propio sistema, sec. 1.2): `7000h × 10h = 70000h`. | Sí |

- **Lectura con signo de `0x8000`:** como entero de 16 bits en complemento a 2 no vale 32768. Se trata en el módulo 03 (`03_Representacion_interna_de_datos.md`). Acá solo importa que `0x8000` es un patrón de 16 bits con el bit más significativo en 1.
- **Segmento por 16:** `CONCEPTOS_DE_8086.md` (sec. 2) indica que `ES:0000h` corresponde a la dirección física `0x70000`. Eso pertenece al módulo 11 (`11_Arquitectura_Intel_x86.md`); este módulo solo aporta la cuenta en hexadecimal.
- **Para qué sirve en el programa:** la línea 58 carga `VACIO` en `ax` para inicializar la memoria del árbol (`mov ES:[di], ax` en la línea 63) y la línea 148 compara cada palabra leída con `VACIO`. Ambas citas son del archivo; el análisis del algoritmo no es de este módulo.

---

# PARTE II · CÓMO RESOLVER

> **Fuente (método):** cada método sale de cómo lo resuelven las Notas, las clases, las presentaciones de práctico y la solución de Bryant. Donde el material no trae solución oficial, se dice y la resolución es **propia verificada (c)**.

## II.1 De base b a base 10: polinomio característico

> **Siglas de esta sección**
> - **Posición k**: lugar del dígito contado desde la derecha, empezando en 0 (`PRES25` pág. 12).

> **Fuente (ejemplo resuelto, oficial):** `NOTAS` pág. 4 (`A2Fh = 2607`); `PRES25` págs. 10 y 12. Los ejercicios que se resuelven con este método son Ej. 2 y Ej. 3 del Práctico 0 (letra de `PRES25` pág. 19: Ej. 2 d) y 2 e); pág. 20: Ej. 3 a)); esas diapositivas traen solo la letra.

**Pasos**

1. Escribir las posiciones de derecha a izquierda: la primera cifra a la izquierda de la coma es la posición 0; las cifras después de la coma tienen exponente −1, −2, … (`PRES25` pág. 12).
2. Pasar cada símbolo a decimal (`A = 10`, `B = 11`, …, `F = 15`) y la base también (`10₁₆ = 16₁₀`) (`NOTAS` pág. 4, `PRES25` pág. 10).
3. Multiplicar cada dígito por la potencia de la base de su posición y sumar, con aritmética decimal.

**Ejemplo resuelto: convertir `A2Fh` a decimal** (`NOTAS` pág. 4)

```text
Posición:     2   1   0
Dígito:       A   2   F
Dígito (10):  10  2   15

A2Fh = 10·16² + 2·16¹ + 15·16⁰ = 10·256 + 2·16 + 15 = 2560 + 32 + 15 = 2607
```

**Con parte fraccionaria** (`NOTAS` pág. 3): `1011.11₂ = 1·2³ + 0·2² + 1·2¹ + 1·2⁰ + 1·2⁻¹ + 1·2⁻² = 8 + 2 + 1 + 0,5 + 0,25 = 11,75`.

> Verificado con cálculo exacto (`verif_01.txt`). La presentación `PRES25` pág. 12 muestra la posición de cada bit con `11001101₂ = 1·2⁷ + 1·2⁶ + 0·2⁵ + 0·2⁴ + 1·2³ + 1·2² + 0·2¹ + 1·2⁰`.

## II.2 De base 10 a base b: divisiones sucesivas

> **Siglas de esta sección**
> - **Resto**, **cociente**: resultado de la división entera entre b.

> **Fuente (ejemplo resuelto, oficial):** `NOTAS` págs. 4–5 (653 a binario y a base 5); `PRES25` pág. 11 (653 a base 5). Letra de práctico que usa el método: Ej. 1, Ej. 5 c) (con grupos, ver sec. 4), examen julio 2024, P3.

**Pasos**

1. Dividir N entre b. Anotar el resto (es `a₀`) y el cociente.
2. Dividir el cociente entre b. Anotar el resto (es `a₁`).
3. Repetir hasta que el cociente sea menor que b: el último cociente es el dígito más significativo (`PRES25` pág. 11: "cociente < b").
4. Leer los restos **de abajo hacia arriba**.
5. Control: evaluar el polinomio con el resultado (OF20 (2020) p004 lo sugiere como verificación del método).

**Ejemplo resuelto: convertir 653 a base 5** (`NOTAS` pág. 5, `PRES25` pág. 11)

```text
653 = 5·130 + 3        a₀ = 3
130 = 5·26  + 0        a₁ = 0
 26 = 5·5   + 1        a₂ = 1
  5 = 5·1   + 0        a₃ = 0
  1 < 5                a₄ = 1         ⇒   653 = 10103₅

Control:  1·5⁴ + 0·5³ + 1·5² + 0·5¹ + 3·5⁰ = 625 + 0 + 25 + 0 + 3 = 653
```

> Verificado con cálculo exacto. El mismo método para base 2 está resuelto en `NOTAS` pág. 4 (`653 = 1010001101₂`, sec. 3.2 de la Parte I).

## II.3 Fracción a base b: multiplicaciones sucesivas, criterio de parada y período

> **Siglas de esta sección**
> - **Residuo fraccionario**: la parte fraccionaria que queda después de restar el dígito entero del producto.

> **Fuente (ejemplo resuelto en video):** Práctico 0, Ej. 4 b), `16,16`, resuelto en OpenFING (2020): `2020_practico_00_ej04.md`, base 2 en p005–p008 (`00:20:06–00:40:12`) y base 16 en p008–p009 (`00:35:14–00:45:17`). Método: `NOTAS` pág. 6; criterios de parada: OF20 (2020) p003 y p007. La regla de exactitud (paso 5) es **propia**, verificada.

**Pasos**

1. Convertir la parte entera por separado (sec. 2 o potencias: `16 = 2⁴`).
2. Tomar la parte fraccionaria, multiplicarla por la **nueva base** y anotar como dígito la parte entera del producto.
3. Restar ese dígito (queda el residuo fraccionario) y repetir.
4. Parar con alguno de estos criterios (OF20 (2020) p007, sec. 5.2 de la Parte I): el producto da 0 (exacto); **un residuo ya visto reaparece** (hay período); la letra fija un máximo de cifras; o un número "razonable" de cifras.
5. **Para saber de antemano si es exacto (propio):** escribir la fracción irreducible `p/q`. Es finita en base b si y solo si todo factor primo de `q` divide a b. Ejemplo: `0,25 = 1/4` (q = 2²) es exacto en base 2 y en base 16; `0,16 = 4/25` (q = 5²) no lo es en ninguna de las dos. Verificado con `verif_01.py` para todo `p/q` con `q < 400` en bases 2 y 8.

```mermaid
flowchart TD
    M["Multiplicar el residuo por la base<br/>anotar el dígito entero, restarlo"] --> Z{"¿residuo = 0?"}
    Z -- sí --> E["Parar: expresión exacta"]
    Z -- no --> R{"¿ese residuo ya<br/>apareció antes?"}
    R -- sí --> P["Parar: hay período.<br/>Marcar las cifras que se repiten"]
    R -- no --> L{"¿la letra fija<br/>cantidad de cifras?"}
    L -- sí --> A["Parar al llegar a esa cantidad<br/>(aproximación)"]
    L -- no --> N["Seguir un número razonable de cifras<br/>(OF20 (2020): ni 2 ni 50)"]
    N --> M
```

**Ejemplo resuelto: Práctico 0, Ej. 4 b), `16,16` a base 2 y a base 16** (OpenFING (2020))

```text
BASE 2   (parte entera: 16 = 2⁴ = 10000₂)

0,16 × 2 = 0,32   → 0        residuos: 0,32 · 0,64 · 0,28 · 0,56 · 0,12 · 0,24 · 0,48 · 0,96 · 0,92
0,32 × 2 = 0,64   → 0
0,64 × 2 = 1,28   → 1
0,28 × 2 = 0,56   → 0        El docente paró en 9 cifras ("número razonable"):
0,56 × 2 = 1,12   → 1
0,12 × 2 = 0,24   → 0            16,16 ≈ 10000,001010001₂
0,24 × 2 = 0,48   → 0
0,48 × 2 = 0,96   → 0
0,96 × 2 = 1,92   → 1

BASE 16  (parte entera: 16 = 1·16¹ + 0·16⁰ = 10₁₆)

0,16 × 16 = 2,56   → 2
0,56 × 16 = 8,96   → 8
0,96 × 16 = 15,36  → F (15)
0,36 × 16 = 5,76   → 5
0,76 × 16 = 12,16  → C (12)
0,16 × 16 ...      ← el residuo 0,16 ya apareció: el período es 28F5C

                      16,16 = 10,28F5C̄₁₆   (rayita sobre 28F5C)
```

> **Verificado con cálculo exacto:** los 9 productos de base 2 son `0,32 0,64 1,28 0,56 1,12 0,24 0,48 0,96 1,92`; los 5 de base 16 son `2,56 8,96 15,36 5,76 12,16`. **Agregado propio:** en base 2, `0,16` también es periódico y el período (20 cifras, `00101000111101011100`) empieza en la primera cifra; el video paró antes de verlo. El Ej. 4 b) es "no exacto" en base 2 y en base 16.

## II.4 Agrupación B<sup>K</sup> ↔ B (octal, hexadecimal y potencias de la base)

> **Siglas de esta sección**
> - **Grupo**: conjunto de k dígitos de la base chica que corresponde a 1 dígito de la base grande.

> **Fuente (ejemplo resuelto, oficial):** `NOTAS` pág. 7 (`DB86.A3h` en los dos sentidos) y pág. 6 (octal). Para otras potencias (base 9 ↔ base 3, base 4 ↔ base 16), solución propia (c) en el Anexo S.

**Pasos, base chica → base grande (k = 3 para octal, k = 4 para hexadecimal)**

1. Separar en grupos de k dígitos **a partir de la coma**: hacia la izquierda en la parte entera, hacia la derecha en la parte fraccionaria.
2. Completar el grupo incompleto con ceros: a la izquierda en la parte entera, a la derecha en la parte fraccionaria (`NOTAS` pág. 7).
3. Reemplazar cada grupo por su dígito (Tabla 1, sec. 6.3 de la Parte I).

**Pasos, base grande → base chica:** reemplazar cada dígito por sus k dígitos, **conservando los ceros a la izquierda de cada grupo** (`NOTAS` pág. 7: "Es importante notar los ceros a la izquierda en este proceso").

```text
EJEMPLO (NOTAS pág. 7)           1101101110000110.10100011  →  hexadecimal

    1101 1011 1000 0110 . 1010 0011                           (grupos de 4)
      D    B    8    6   .   A    3        ⇒   DB86.A3h

INVERSO:   DB86.A3h   →   D=1101  B=1011  8=1000  6=0110 . A=1010  3=0011
                      ⇒   1101101110000110.10100011b
```

> Verificado con cálculo exacto en los dos sentidos. Otros ejemplos con relleno: `1101 0111 1110 → D7E` (Clase 02 (2022) p007) y `1111001010110110110011 → 3CADB3` con el grupo incompleto `11` a la izquierda (Bryant 2.1.1, impresa 72–73).

## II.5 Aritmética en base b

> **Siglas de esta sección**
> - **Acarreo**: lo que se lleva al dígito siguiente cuando una suma llega o pasa la base.
> - **Préstamo**: lo que se toma del dígito siguiente cuando una resta no alcanza.

> **Fuente (ejemplo resuelto, solución del libro):** Bryant & O'Hallaron, Practice Problem 2.4: letra en impresa 75 (PDF 68); solución en impresa 180 (PDF 173) (`Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf`). Para base 5 con tablas: Taller 0 pág. 1 (letra) y Anexo S (solución propia).

**Pasos**

1. Sumar o restar dígito a dígito desde la derecha, con el valor de cada dígito en decimal.
2. En una suma: si el resultado llega a la base, se escribe el resto y **se lleva** el cociente al dígito siguiente.
3. En una resta: si el dígito de arriba es menor, **se toma prestada una base** (16 en hexadecimal) del dígito siguiente.
4. El resultado se escribe en la misma base, sin pasar por decimal ni por binario (Taller 0, objetivo "sin pasar por la base decimal"; Bryant 2.4, letra).

**Ejemplo resuelto: Bryant, Practice Problem 2.4** (letra de la Parte III; solución del libro, impresa 180)

```text
A.  0x605C + 0x5  = 0x6061     C (12) + 5 = 17 = 1 con acarreo 1.
B.  0x605C − 0x20 = 0x603C     En el segundo dígito, 5 − 2 = 3, sin préstamo del tercero.
C.  0x605C + 32   = 0x607C     32 en decimal (2⁵) es 0x20 en hexadecimal.
D.  0x60FA − 0x605C = 0x9E     C (12) no cabe en A (10): se toma prestado 16 del segundo
                               dígito (F, 15, queda E, 14); en el segundo dígito, E − 5 = 9.
```

> Verificado con cálculo exacto: `0x605C + 0x5 = 0x6061`, `0x605C − 0x20 = 0x603C`, `0x605C + 32 = 0x607C`, `0x60FA − 0x605C = 0x9E`.

## II.6 Bases posibles de una igualdad (Ej. 6) y sistema de ecuaciones en base 3 (Ej. 7)

> **Siglas de esta sección**
> - **Polinomio en b**: el número escrito como suma de dígitos por potencias de la base desconocida b.

> **Fuente (método) y aviso:** el material **no trae solución oficial** del Ej. 6 ni del Ej. 7 (`P26` pág. 2; en `PRES25` pág. 21 aparece solo la letra del Ej. 7). El método se arma del polinomio característico de las Notas (`NOTAS` págs. 2–3: "N = aₙbⁿ + … + a₀b⁰" con `b > aᵢ ≥ 0`) y lo que sigue es **resolución propia verificada (c)**, no oficial.

### Ej. 6: determinar las bases posibles

**Pasos**

1. Cada número es un polinomio en la base desconocida b: `1234 = 1·b³ + 2·b² + 3·b + 4`; `13 = 1·b + 3`.
2. **Restricción de dígitos:** b tiene que ser mayor que el dígito más grande de toda la igualdad (`NOTAS` pág. 2).
3. Igualar los dos lados como polinomios y despejar b.
4. Quedarse con las soluciones que cumplan el paso 2 y que estén entre las bases que admite la letra (8, 10 o 16).
5. Comprobar convirtiendo a decimal cada número con la base hallada.

**Ejemplo (c): Ej. 6 b), `41 / 3 = 13`**

```text
Dígitos usados: 4, 1, 3        ⇒   b > 4
41ᵦ = 4b + 1      13ᵦ = b + 3      3 vale 3 en cualquier base

(4b + 1) / 3 = b + 3   ⇒   4b + 1 = 3b + 9   ⇒   b = 8

Comprobación: 41₈ = 33 ; 33 / 3 = 11 ; 13₈ = 8 + 3 = 11   ✔   y 8 está entre {8, 10, 16}.
```

> Verificado con cálculo exacto: en base 8 vale; en base 10 y en base 16 no. Las respuestas de los ocho ítems están en el Anexo S.

### Ej. 7: sistema de ecuaciones trabajando en base 3

**Pasos**

1. Pasar los coeficientes a decimal para resolver con comodidad (`NOTAS` pág. 5 admite pasar por base 10 cuando ninguna base es 10).
2. Resolver el sistema lineal.
3. Pasar las soluciones a base 3.
4. **Comprobar operando en base 3**, que es lo que pide la letra ("trabajando en base 3").

```text
12₃ = 5   2₃ = 2   200,2₃ = 18 + 2/3 = 56/3   20₃ = 6   10₃ = 3

{ 5·x = 2·y + 56/3          Se despeja y de la segunda: y = (2x − 6)/3.
{ 2·x − 6 = 3·y             Se reemplaza en la primera: 15x = 4x − 12 + 56   ⇒   11x = 44.

x = 4 = 11₃          y = 2/3 = 0,2₃

Comprobación en base 3:   12₃·11₃ = 202₃ ;  2₃·0,2₃ = 1,1₃ ;  200,2₃ + 1,1₃ = 202₃     ✔
                          2₃·11₃ − 20₃ = 22₃ − 20₃ = 2₃ ;  10₃·0,2₃ = 2₃                ✔
```

> Verificado con cálculo exacto (`verif_01.txt`, sección "Práctico 0 Ej. 7"). La letra completa del Ej. 7 está en la Parte III.

## II.7 Errores frecuentes (solo los que aparecen en las fuentes)

| Error | Qué dice la fuente | Fuente |
|---|---|---|
| Seguir multiplicando sin criterio, o cortar a las 2 cifras | "No hagan dos cifras nada más, tampoco hagan 50 cifras." Con 0 o con período el método termina solo. | OF20 (2020) p007 |
| No leer la letra | "Siempre hay que leer la letra": si pide un máximo de cifras, hay que parar ahí. | OF20 (2020) p007 |
| No marcar el período | Hay que identificar bien el período: "el conjunto de cifras que se repiten en el mismo orden". El método se puede cortar cuando el residuo (acá `0,16`) vuelve a aparecer. | OF20 (2020) p008–p009 |
| Olvidar restar el dígito entero antes de multiplicar de nuevo | "Recuerden que tengo que restar el dígito"; las Notas: "a continuación se resta a₋₁ y se vuelve a multiplicar". | OF20 (2020) p003; `NOTAS` pág. 6 |
| Leer los restos en el orden en que salen | El primer resto es el dígito menos significativo: hay que "armar el número al revés". | Clase 02 (2022) p004; OF20 (2020) p002 |
| Omitir los ceros de relleno al agrupar | Octal ↔ binario y hexadecimal ↔ binario: "es importante notar los ceros a la izquierda". En la parte fraccionaria se rellena a la derecha. | `NOTAS` págs. 6–7; Clase 02 (2022) p007; OF20 (2020) p004 |
| En un grupo incompleto, poner el relleno en el lugar equivocado | El grupo con menos bits es el de más a la izquierda (parte entera). | Bryant 2.1.1 (impresa 72) |
| Creer que los ceros a la izquierda "cuentan" | En numeración no son significativos; en representación de datos sí (módulo 03). | Clase 02 (2014) p006 |
| Querer escribir el signo "con el sistema" | En un sistema de numeración matemático el negativo se escribe con el signo `−`; cómo se representa en la máquina es otro tema (módulo 03). | OF20 (2020) p011 |
| Escribir un cero a la izquierda en una constante de C | El prefijo `0` indica octal (`020`). | `PRES25` pág. 18 |
| Confundir base de origen y de destino | Las Notas, el Taller 0 y el examen 2024 llaman distinto a las bases; leer cuál es cuál. | `NOTAS` pág. 3; Taller 0 pág. 1; `EX24` pág. 1 |
| Fiarse de la letra B de Bryant 2.1 y su solución | La letra B del libro (`1010111001001001`) y la solución del libro (`1100 1001 0111 1011`) no son el mismo número (ver Anexo S). | Bryant 2.1: letra impresa 73, solución impresa 179 |

---

# PARTE III · EJERCICIOS PARA HACER

> **Solo la letra.** Las soluciones están en el Anexo S, separadas para poder practicar sin verlas. Las letras se copiaron de los PDF (los subíndices se escriben con caracteres Unicode, ejemplo `64₁₀`). En el examen no se puede usar calculadora.

## III.1 Preguntas teóricas

> **Origen:** Práctico 0 (2026), pág. 1, "Preguntas teóricas" (`P26`; idénticas en el Práctico 0 de 2023, `P23`). La última pregunta viene del examen de julio 2024.

**Práctico 0 (2026), pregunta a):** Se desea convertir un número en base 2 a base 10. Justifique qué procedimiento utilizaría:
1. Conversión de una base B a una base b usando la aritmética de la base b
2. Conversión de una base B a una base b usando la aritmética de la base B

**Práctico 0 (2026), pregunta b):** ¿Cuál o cuáles de los procedimientos de conversión puede no terminar? Indique qué criterio(s) puede(n) usarse para determinar su finalización.

**Práctico 0 (2026), pregunta c):** Sea N un número en base 10 que al pasarse a base 2 requiere de una cantidad infinita de dígitos. ¿Ocurre lo mismo al pasarlo a base 8? Justifique.

**Examen julio 2024 (27 de julio de 2024), Pregunta 3 a)** (`EX24`, pág. 1): Explique un algoritmo para convertir un número entero de una base b a una base B utilizando la aritmética de la base B.

## III.2 Práctico 0 (2026), ejercicios 1 a 8

> **Origen:** `P26` = `Practico0-2026.pdf` (págs. 1–2). El Práctico 0 de 2023 (`P23`) tiene la misma letra salvo el Ej. 4 (ver nota) y el texto de los objetivos.

**Ejercicio 1 ★** — Dados los siguientes números, convertir:

| | |
|---|---|
| a) 64₁₀ a base 2 | g) 90₁₀ a base 16 |
| b) 63₁₀ a base 2 | h) 65535₁₀ a base 16 |
| c) 56₁₀ a base 16 | i) 101₁₆ a base 2 |
| d) 722₁₀ a base 16 | j) CAFE₁₆ a base 2 |
| e) 90₁₀ a base 2 | k) 10000₂ a base 16 |
| f) 1011₂ a base 16 | |

**Ejercicio 2 ★** — Convertir a base 10 los siguientes números:

| | |
|---|---|
| a) 101001₂ | d) DB₁₆ |
| b) 29₁₆ | e) 111110₂ |
| c) 1000000₂ | f) BEFA₁₆ |

**Ejercicio 3 ★** — Convertir a base 10 los siguientes números:
- a) 1001,11₂
- b) A7,A7₁₆
- c) A7,B8₁₃

**Ejercicio 4 ★★ (en OpenFing)** — Convertir las siguientes expresiones en base 10 a su representación en base 2 y base 16 y determinar si se pueden representar de forma exacta:
- a) 11,25
- b) 16,16
- c) 0,0001
- d) -10,25

> **Ej. 4: resuelto en video.** Práctico 0, Ej. 4, OpenFING (2020): `OpenFING/Practico_2020/2020_practico_00_ej04.md` (duración `00:57:19`); partes a) a d) en p001–p012. La resolución está en el Anexo S, con bloque y marca de tiempo. **Diferencia 2023 / 2026:** en el Práctico 0 de 2023 la consigna dice "Convertir las siguientes expresiones en base 10 a base 2 y base 16:"; la de 2026 agrega "a su representación" y **"determinar si se pueden representar de forma exacta"**. La letra del curso 2020 no está en el repositorio (`OpenFING/Practico_2020/README_ejercicios.md`): el video resuelve los mismos cuatro números y discute en el camino exactitud, período y criterios de parada (sec. 5 de la Parte I). Los números son los mismos en las versiones 2023 y 2026.

**Ejercicio 5 ★** — Realizar las siguientes conversiones:
- a) 100110111011₂ a hexadecimal
- b) B2CD₁₆ a binario
- c) 38726₉ a base 3
- d) 1101101001011₂ a octal

**Ejercicio 6 ★★★** — Cada una de las siguientes operaciones aritméticas son verdaderas en al menos un sistema de numeración (base 8, 10 o 16). Determine las posibles bases de los números en cada operación:
- a) 1234 + 5432 = 6666
- b) 41 / 3 = 13
- c) 33 /3 = 11
- d) 23 + 44 + 14 + 32 = 135
- e) 737,4 / 2,4 = 335
- f) 5 = √31
- g) (111)³ = 1367631
- h) (111)⁴ = 151807041

**Ejercicio 7 ★★★** — Resuelva el siguiente sistema de ecuaciones trabajando en base 3:

```text
{ 12·x = 2·y + 200,2
{ 2·x − 20 = 10·y
```

**Ejercicio 8 ★★ (contenido complementario)** — La base 64 se suele utilizar para imprimir contenido binario, ya que todos los símbolos que representan dígitos son caracteres imprimibles. Para realizar la conversión, se utiliza la siguiente tabla:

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

> **Ej. 8 = examen julio 2022, Pregunta 4:** mismos ítems, mismos números y la misma tabla; cambia la frase de introducción y el examen no lleva "(contenido complementario)". Ver III.4.

## III.3 Taller 0 (completo)

> **Origen:** `Taller0.pdf` (págs. 1–2) en `Temario/01_Sistemas_de_Numeracion/`. El PDF no trae año en el texto; el repositorio lo ubica en el temario 2026. No tiene solución. Se copia la letra tal cual, con sus errores de tipeo (`solucion a el`, `alpicacion`). Los ítems se nombran "Aritmética 1)…" y "Cambio de base 1)…" porque el Taller numera de nuevo en cada bloque.

**Aritmética de base b** (pág. 1). Las operaciones entre números de base b se llevan a cabo conforme con las tablas de adición y multiplicación correspondientes a dicha base.

**Aritmética 1)** Construir las tablas de adición y multiplicación para la base 5.

```text
+ | 0 1 2 3 4        × | 0 1 2 3 4
--+----------        --+----------
0 |                  0 |
1 |                  1 |
2 |                  2 |
3 |                  3 |
4 |                  4 |
```

**Aritmética 2)** Utilizando aritmética de base 5 realizar las siguientes operaciones:
- (a) 143₅ + 124₅
- (b) 343₅ × 124₅
- (c) 243₅ / 124₅ (calcular hasta una cifra decimal)

**Cambio de base** (págs. 1–2). La mayoría de los métodos para convertir un número en base b a la base p se basan en multiplicaciones o divisiones sucesivas. Estos métodos trabajan por separado la parte entera de la parte fraccionaria.

Existen dos métodos para convertir números enteros:
- División por p usando aritmética de base b.
- Evaluación del polinomio característico usando aritmética de base p.

Existen también dos métodos para convertir la parte fraccionaria de un número:
- Multiplicación por p usando aritmética de base b.
- Evaluación del polinomio característico usando aritmética de base p.

**Cambio de base 1)** Convertir los siguientes números de base 2 a base 10, utilizando los dos métodos planteados anteriormente:
- (a) 101011₂
- (b) 0,001₂
- (c) 101011,001₂

**Cambio de base 2)**
- (a) Realice la conversión del número decimal 0,63 a binario utilizando uno de los métodos planteados.
- (b) Explique qué problema surge al realizar la conversión.
- (c) Proponga una solucion a el problema sin perder precision. ¿Es viable con un número periódico de período 1000?
- (d) Para su alpicacion en la realidad ¿Es necesario tener precision infinita? Proponga otra alternativa.
- (e) Analice el error introducido por la representación obtenida en la parte anterior. Para ello:
  - I) Determine una **cota superior** para el error cometido a partir de los bits que fueron descartados durante el truncamiento.
  - II) Calcule el **error real** de la representación obtenida, comparando el numero binario representado y el valor original.

**Cambio de base 3)** Se desea convertir la fracción 0,333333...₁₀ (periódico) a base 3:
- (a) Realice la conversión utilizando uno de los métodos planteados.
- (b) Explique qué similitud tiene esta conversión con el caso del ejercicio 2).

**Cambio de base 4)** Casos especiales de cambio de base:
- (a) Proponga un método para convertir números de base b a base bᵏ y viceversa.
- (b) Convierta 1233210₄ a base 16.
- (c) Convierta 8765432₉ a base 3.

## III.4 Exámenes

**Examen julio 2022 (22 de julio de 2022), Pregunta 4, ítems a) y b)** — `EX22` = `solExAC202207.pdf`, pág. 1 (letra). Es la misma letra que el Ej. 8 del Práctico 0 (2026).

> Para representar números en base 64, se utiliza la siguiente tabla: *(tabla idéntica a la del Ej. 8, III.2)*
> - a) Convierta el número z8B+Z de base 64 a base 2.
> - b) Convierta el número 0x5ACFD de base 16 a base 64.

**Examen julio 2024 (27 de julio de 2024), Pregunta 3, ítem b)** — `EX24` = `solExAC202407.pdf`, pág. 1 (letra). El ítem a) está en III.1.

> b) Convierta 152₆ a base 10 utilizando la técnica de la parte anterior.

(El PDF imprime el número como `1526` con el subíndice 6 pegado; la respuesta oficial de la pág. 4 lo escribe `152₆`.)

## III.5 Libros (selección)

> **Origen:** ejercicios de la bibliografía complementaria del programa (Mano 3.ª ed., Stallings 8.ª ed., Bryant y O'Hallaron 3.ª ed.). Se copia la letra en inglés. Los libros usan punto decimal; el curso admite coma o punto.

**Mano, *Computer System Architecture*, 3.ª ed., Cap. 3, Problems 3-1 a 3-6** (impresa 90, PDF 109):

- **3-1.** Convert the following binary numbers to decimal: 101110; 1110101; and 110110100.
- **3-2.** Convert the following numbers with the indicated bases to decimal: (12121)₃; (4310)₅; (50)₇; and (198)₁₂.
- **3-3.** Convert the following decimal numbers to binary: 1231; 673; and 1998.
- **3-4.** Convert the following decimal numbers to the bases indicated. a. 7562 to octal b. 1938 to hexadecimal c. 175 to binary
- **3-5.** Convert the hexadecimal number F3A7C2 to binary and octal.
- **3-6.** What is the radix of the numbers if the solution to the quadratic equation x² − 10x + 31 = 0 is x = 5 and x = 8?

**Stallings, *Computer Organization and Architecture*, 8.ª ed., Cap. 19, Problems 19.1, 19.4, 19.12 y 19.15** (PDF 770, impresa 19-8):

- **19.1** Convert the following binary numbers to their decimal equivalents: a. 001100 b. 000011 c. 011100 d. 111100 e. 101010
- **19.4** Convert the following decimal numbers to their binary equivalents: a. 34.75 b. 25.25 c. 27.1875
- **19.12** Prove that every real number with a terminating binary representation (finite number of digits to the right of the binary point) also has a terminating decimal representation (finite number of digits to the right of the decimal point).
- **19.15** What generalizations can you draw about converting a number from one base to a power of that base, e.g., from base 3 to base 9 (3²) or from base 2 to base 4 (2²) or base 8 (2³)?

**Bryant y O'Hallaron, *Computer Systems: A Programmer's Perspective*, 3.ª ed., sec. 2.1.1**:

- **Practice Problem 2.1** (impresa 73, PDF 66): Perform the following number conversions: A. 0x25B9D2 to binary B. binary 1010111001001001 to hexadecimal C. 0xA8B3D to binary D. binary 1100100010110110010110 to hexadecimal
- **Practice Problem 2.4** (impresa 75, PDF 68): Without converting the numbers to decimal or binary, try to solve the following arithmetic problems, giving the answers in hexadecimal. Hint: Just modify the methods you use for performing decimal addition and subtraction to use base 16. A. 0x605c + 0x5 = B. 0x605c − 0x20 = C. 0x605c + 32 = D. 0x60fa − 0x605c =

> **Nota de notación (Bryant):** el libro escribe `0x605c` en minúsculas; con la notación de C las letras A a F pueden ir en mayúsculas o minúsculas (Bryant 2.1.1, impresa 72).

---

# ANEXO S · SOLUCIONES

> **Cómo leer este anexo.** Cada entrada lleva su tipo de solución: **(a) oficial**, **(b) OpenFING**, **(c) propia verificada**. Las **(c)** terminan con "Verificado con cálculo exacto" (script `verif_01.py`, `fractions.Fraction`; el período de las fracciones se detectó con el residuo). El material de estudiantes (`Practicos_Resueltos_Estudiantes/Practico_00/Ejercicios Resueltos.pdf`) **no se usó**: son 7 páginas escaneadas, sin texto, de lectura poco confiable. Una nota (d) solo se agregaría si coincidiera con la verificación (ver "Faltantes").

> **Aviso sobre las presentaciones de práctico.** `PRES25` (págs. 19–22) y `PRES23` (págs. 11–12) son material oficial del curso, pero esas diapositivas muestran **solo la letra** de los ítems que se hacen en clase (Ej. 1 b), 2 d), 2 e), 3 a), 4 a), 4 b), 5 a) y 7), sin desarrollo ni resultado. Por eso ningún ítem del práctico es "(a) oficial": las soluciones de esos ítems son **(c)**, o **(b)** en el caso del Ej. 4. Las págs. 9–15 de `PRES25` (parte de teoría) sí traen ejemplos resueltos (A2Fh, 653, 0,213₈, 653.61); están usados en las Partes I y II.

<!-- FIN-ANEXO-S-INICIO -->
