---
titulo: "01 · Sistemas de Numeración"
modulo: "01"
parcial: "1er Parcial"
tema_eva: "Temario/01_Sistemas_de_Numeracion"
estilo: "v3"
estado: "completo"
ultima_revision: "2026-11-25 16:08 (UTC−3)"
fuentes_principales:
  - "Material_Curso/Temario/01_Sistemas_de_Numeracion/Notas_01_Sistemas_de_Numeracion_2026_v4.6.pdf"
  - "Material_Curso/OpenFING/Teorico_2022/2022_clase_02_sistemas_numeracion_y_codificacion.md"
  - "Material_Curso/OpenFING/Teorico_2014/2014_clase_02_sistemas_numeracion_codigos_errores.md"
  - "Material_Curso/Temario/01_Sistemas_de_Numeracion/Practico0-2026.pdf"
  - "Material_Curso/Temario/01_Sistemas_de_Numeracion/Taller0.pdf"
  - "Material_Curso/Temario/01_Sistemas_de_Numeracion/Presentacion-practico0_2025.pdf"
  - "Material_Curso/OpenFING/Practico_2020/2020_practico_00_ej04.md"
fuentes_complementarias:
  - "Material_Curso/Material_Curso_Anterior/Presentaciones Práctico 2023-20261125/Presentacion-practico0-2023.pdf"
  - "Material_Curso/Prácticos 2023-20261125/Practico0-2023.pdf"
  - "Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2022/solExAC202207.pdf"
  - "Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2024/solExAC202407.pdf"
  - "Material_Curso/General/ObjetivosdeaprendizajeArquitectura2026.md"
  - "Material_Curso/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf"
  - "Material_Curso/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf"
  - "Material_Curso/Bibliografia/Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf"
  - "Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm"
---

# 01 · Sistemas de Numeración

> **Material de estudio (Estilo v3)** · Arquitectura de Computadoras (Facultad de Ingeniería, UdelaR).
>
> **Fuente base:** las Notas de Teórico 2026 v4.6 (bibliografía básica del programa). La teoría sigue el orden de sus secciones 1.1 a 1.6 y se enriquece con comentarios del docente (Clase 02 de 2022 y de 2014, y el Práctico 0 resuelto en OpenFING en 2020), con las presentaciones de práctico, con los libros del programa (Mano, Stallings, Bryant) y, siempre rotulado como no oficial, con un resumen de estudiante.
>
> **Estructura:** Parte I teoría · Parte II cómo resolver · Parte III ejercicios (solo la letra) · Anexo S soluciones · Anexo A siglas · Anexo B registro de fuentes · Faltantes.

## Objetivos de aprendizaje 2026

> **Fuente (objetivos):** `Material_Curso/General/ObjetivosdeaprendizajeArquitectura2026.md` (transcripción de `ObjetivosdeaprendizajeArquitectura2026.pdf`, pág. PDF 1), bloque "Sistemas de numeración [Uso]". Texto copiado literal.

**Sistemas de numeración [Uso]:**

- Realizar conversiones de números entre diferentes bases, aplicando los algoritmos de divisiones/multiplicaciones sucesivas y polinomio característico. **[Aplicar]**
- Utilizar el método de expansión de dígitos para realizar conversiones entre bases B<sup>K</sup> y B. **[Aplicar]**
- Realizar operaciones aritméticas con números en diferentes bases (en particular en base 2 y 16). **[Aplicar]**

## Qué se evalúa

> **Fuente:** letras y respuestas de los exámenes (rutas en Anexo B); `Pruebas_anteriores/indice_por_temas_parciales_examenes.md` (fila "Sistemas de numeración"); Primer parcial 2026 (24 de setiembre de 2026), Pregunta 1 a), pág. 1 de `solPrimerParcialAC2026.pdf`.

<div class="bloque">

> **Visual — tabla:** qué se pidió en los exámenes recientes y dónde está en este módulo.

| Dónde | Qué pide | Dónde está en este módulo |
|---|---|---|
| Examen julio 2022 (22 de julio de 2022), **Pregunta 4** | Base 64: pasar `z8B+Z` de base 64 a base 2 y `0x5ACFD` de base 16 a base 64. Es la misma letra que el Ej. 8 del Práctico 0 (2026). | Parte III, Anexo S |
| Examen julio 2024 (27 de julio de 2024), **Pregunta 3** | a) explicar el algoritmo para convertir un entero de base b a base B con la aritmética de la base B; b) convertir `152₆` a base 10. | Parte I sec. 3; Parte III; Anexo S |
| Parciales recientes | La conversión de fracciones aparece dentro del punto flotante: Primer parcial 2026, P1 a), pide codificar A = 9,75 y B = 1,375 en media precisión. Corresponde al módulo 03. | `03_Representacion_interna_de_datos.md` |

</div>

- Ambos exámenes dicen en las instrucciones: "No puede utilizar material ni calculadora" (`solExAC202207.pdf` y `solExAC202407.pdf`, pág. 1). Las conversiones se hacen a mano.
- El índice de pruebas anteriores también lista el "Parcial 2011" bajo este tema. Su Pregunta 1 trata sobre sistemas de representación y punto flotante (módulo 03), no sobre conversión de bases.

## Qué ejercicio cubre cada objetivo

<div class="bloque">

> **Visual — tabla:** ejercicios que cubren cada objetivo de aprendizaje.

| Objetivo | Ejercicios que lo cubren (Parte III) |
|---|---|
| **1.** Conversiones con divisiones/multiplicaciones sucesivas y polinomio | Preguntas teóricas a), b), c); Práctico 0 Ej. 1 a 5; Taller 0 "Cambio de base" 1 a 3; Examen 2024 P3; Stallings 19.1, 19.4; Mano 3-1 a 3-4; Bryant 2.1 |
| **2.** Expansión de dígitos B<sup>K</sup> ↔ B | Práctico 0 Ej. 1 f), i), j), k) y Ej. 5; Ej. 8 (= Examen 2022 P4); Taller 0 "Cambio de base" 4; Stallings 19.15; Mano 3-5; Bryant 2.1 |
| **3.** Operaciones aritméticas en otras bases (en particular 2 y 16) | Taller 0 "Aritmética de base b" 1 y 2; Práctico 0 Ej. 6 y 7; Bryant 2.4 (hexadecimal) |

</div>

> El material no trae un ejercicio de operaciones aritméticas puras en base 2. Solo aparece la división en binario dentro del Taller 0 "Cambio de base" 1 (método de divisiones con aritmética de la base 2). Está anotado en "Faltantes".

## Tipos de solución (leyenda del Anexo S)

<div class="bloque">

> **Visual — tabla:** leyenda de los tipos de solución del Anexo S.

| Marca | Significado |
|---|---|
| **(a) oficial** | Solución que está en un archivo del curso: examen con solución, o solución del libro. |
| **(a') presentación de práctico** | Material oficial, pero las diapositivas solo traen la letra de algunos ítems; ver aviso en Anexo S. |
| **(b) OpenFING** | Resuelto en video, con bloque y marca de tiempo de la transcripción. |
| **(c) propia verificada** | Resuelta acá y verificada con Python (`fractions.Fraction`). Va con la línea "Verificado con cálculo exacto". |
| **(d) no oficial** | Material de estudiantes. No se usa como solución en este módulo. |

</div>

Script de verificación: `verif_01.py` y su salida `verif_01.txt` (301 comprobaciones, 0 discrepancias). Quedan en el scratchpad de la sesión de redacción, fuera del repositorio.

Las abreviaturas de las citas (`NOTAS`, `PRES25`, `PRES23`, `P26`, `P23`, `TALLER0`, `OF20`, `EX22`, `EX24`, `MANO`, `STALL`, `BRY`, `ASM`) se definen con su ruta completa al comienzo del Anexo B.

## Índice general

- **[PARTE I · TEORÍA](#parte-i--teoría)**
  - [1. Sistemas posicionales y sistemas con base](#1-sistemas-posicionales-y-sistemas-con-base)
  - [2. Potencias de 2](#2-potencias-de-2)
  - [3. Conversión de números enteros (casos A y B)](#3-conversión-de-números-enteros-casos-a-y-b)
  - [4. Conversión de números con parte fraccionaria (casos A y B)](#4-conversión-de-números-con-parte-fraccionaria-casos-a-y-b)
  - [5. Representación exacta y aproximada, números periódicos y criterio de parada](#5-representación-exacta-y-aproximada-números-periódicos-y-criterio-de-parada)
  - [6. Bases 8 y 16 y expansión de dígitos entre una base y su potencia](#6-bases-8-y-16-y-expansión-de-dígitos-entre-una-base-y-su-potencia)
  - [7. Aritmética en base b](#7-aritmética-en-base-b)
  - [8. Puente con el Laboratorio 1 (obligatorio.asm)](#8-puente-con-el-laboratorio-1-obligatorioasm)
- **[PARTE II · CÓMO RESOLVER](#parte-ii--cómo-resolver)**
  - [II.1 De base b a base 10: polinomio característico](#ii1-de-base-b-a-base-10-polinomio-característico)
  - [II.2 De base 10 a base b: divisiones sucesivas](#ii2-de-base-10-a-base-b-divisiones-sucesivas)
  - [II.3 Fracción a base b: multiplicaciones sucesivas, criterio de parada y período](#ii3-fracción-a-base-b-multiplicaciones-sucesivas-criterio-de-parada-y-período)
  - [II.4 Agrupación de dígitos entre una base y su potencia (octal, hexadecimal y otras)](#ii4-agrupación-de-dígitos-entre-una-base-y-su-potencia-octal-hexadecimal-y-otras)
  - [II.5 Aritmética en base b](#ii5-aritmética-en-base-b)
  - [II.6 Bases posibles de una igualdad (Ej. 6) y sistema de ecuaciones en base 3 (Ej. 7)](#ii6-bases-posibles-de-una-igualdad-ej-6-y-sistema-de-ecuaciones-en-base-3-ej-7)
  - [II.7 Errores frecuentes (solo los que aparecen en las fuentes)](#ii7-errores-frecuentes-solo-los-que-aparecen-en-las-fuentes)
- **[PARTE III · EJERCICIOS PARA HACER](#parte-iii--ejercicios-para-hacer)**
  - [III.1 Preguntas teóricas](#iii1-preguntas-teóricas)
  - [III.2 Práctico 0 (2026), ejercicios 1 a 8](#iii2-práctico-0-2026-ejercicios-1-a-8)
  - [III.3 Taller 0 (completo)](#iii3-taller-0-completo)
  - [III.4 Exámenes](#iii4-exámenes)
  - [III.5 Libros (selección)](#iii5-libros-selección)
- **[ANEXO S · SOLUCIONES](#anexo-s--soluciones)**
  - [S.1 Preguntas teóricas](#s1-preguntas-teóricas)
  - [S.2 Práctico 0 (2026), Ej. 1 a 3](#s2-práctico-0-2026-ej-1-a-3)
  - [S.3 Práctico 0 (2026), Ej. 4 (en OpenFing) — (b) OpenFING, con verificación](#s3-práctico-0-2026-ej-4-en-openfing--b-openfing-con-verificación)
  - [S.4 Práctico 0 (2026), Ej. 5 a 8](#s4-práctico-0-2026-ej-5-a-8)
  - [S.5 Exámenes — (a) oficial](#s5-exámenes--a-oficial)
  - [S.6 Taller 0 — (c) propia verificada (el Taller no trae solución)](#s6-taller-0--c-propia-verificada-el-taller-no-trae-solución)
  - [S.7 Libros](#s7-libros)
- **[ANEXO A · SIGLAS Y VARIABLES](#anexo-a--siglas-y-variables)**
- **[ANEXO B · REGISTRO DE FUENTES](#anexo-b--registro-de-fuentes)**
- **[FALTANTES](#faltantes)**

---

# PARTE I · TEORÍA

**Índice de esta parte**

- [1. Sistemas posicionales y sistemas con base](#1-sistemas-posicionales-y-sistemas-con-base)
  - [1.1 Qué es un sistema posicional con base](#11-qué-es-un-sistema-posicional-con-base)
  - [1.2 El polinomio característico](#12-el-polinomio-característico)
  - [1.3 Los cuatro sistemas del curso y sus notaciones](#13-los-cuatro-sistemas-del-curso-y-sus-notaciones)
  - [1.4 Ejemplos resueltos de las Notas (pág. 3)](#14-ejemplos-resueltos-de-las-notas-pág-3)
  - [1.5 Por qué las computadoras son binarias](#15-por-qué-las-computadoras-son-binarias)
- [2. Potencias de 2](#2-potencias-de-2)
- [3. Conversión de números enteros (casos A y B)](#3-conversión-de-números-enteros-casos-a-y-b)
  - [3.1 Caso A: polinomio característico](#31-caso-a-polinomio-característico)
  - [3.2 Caso B: divisiones sucesivas](#32-caso-b-divisiones-sucesivas)
- [4. Conversión de números con parte fraccionaria (casos A y B)](#4-conversión-de-números-con-parte-fraccionaria-casos-a-y-b)
  - [4.1 Caso A: polinomio auxiliar de la fracción](#41-caso-a-polinomio-auxiliar-de-la-fracción)
  - [4.2 Caso B: multiplicaciones sucesivas](#42-caso-b-multiplicaciones-sucesivas)
  - [4.3 Libro: Stallings 19.3 (PDF 767–768)](#43-libro-stallings-193-pdf-767768)
- [5. Representación exacta y aproximada, números periódicos y criterio de parada](#5-representación-exacta-y-aproximada-números-periódicos-y-criterio-de-parada)
  - [5.1 Lo que dicen las diapositivas](#51-lo-que-dicen-las-diapositivas)
  - [5.2 Qué agregan las otras fuentes](#52-qué-agregan-las-otras-fuentes)
  - [5.3 Preguntas de la fuente sin respuesta](#53-preguntas-de-la-fuente-sin-respuesta)
- [6. Bases 8 y 16 y expansión de dígitos entre una base y su potencia](#6-bases-8-y-16-y-expansión-de-dígitos-entre-una-base-y-su-potencia)
  - [6.1 Por qué existe el hexadecimal](#61-por-qué-existe-el-hexadecimal)
  - [6.2 Por qué agrupar bits funciona](#62-por-qué-agrupar-bits-funciona)
  - [6.3 Base 8: grupos de 3 bits](#63-base-8-grupos-de-3-bits)
  - [6.4 Base 16: grupos de 4 bits y Tabla 1](#64-base-16-grupos-de-4-bits-y-tabla-1)
  - [6.5 Expansión de dígitos de una base y su potencia (objetivo 2)](#65-expansión-de-dígitos-de-una-base-y-su-potencia-objetivo-2)
  - [6.6 Notación de las constantes en C y en ensamblador](#66-notación-de-las-constantes-en-c-y-en-ensamblador)
  - [6.7 Complemento de los libros](#67-complemento-de-los-libros)
- [7. Aritmética en base b](#7-aritmética-en-base-b)
- [8. Puente con el Laboratorio 1 (obligatorio.asm)](#8-puente-con-el-laboratorio-1-obligatorioasm)


> **Fuente (orden de la teoría):** la Parte I sigue las secciones 1.1 a 1.6 de las Notas de Teórico 2026 v4.6 (`NOTAS`, bibliografía básica del programa) y las integra con las clases de OpenFING (Clase 02 de 2022 y de 2014, y el Práctico 0 resuelto en 2020), con las presentaciones de práctico y con los libros. Cada sección declara sus fuentes y cada recuadro dice de dónde sale lo que cita.

## 1. Sistemas posicionales y sistemas con base

> **Fuente (teoría):** `NOTAS` págs. 2–3 (secciones 1.1 a 1.3); Clase 02 (2022) p001–p003 (`00:00:01–00:15:07`); Clase 02 (2014) p003–p004 (`00:10:21–00:20:24`). **Complemento:** Mano sec. 3-1 (impresa 68, PDF 87); Stallings 19.1–19.2 (PDF 764–765).

Antes de convertir nada hay que tener claro qué se está convirtiendo. Una computadora trabaja con un solo sistema de numeración, y las personas con otro, de modo que todo el curso depende de poder pasar de uno a otro sin errores y sin pensarlo demasiado. El docente de la Clase 02 (2022) lo plantea como una herramienta de uso permanente: si no se domina, "va a ser muy difícil que ustedes puedan hacer nada". Por eso conviene entender la idea de fondo, y no solo memorizar procedimientos: un número es una cantidad, y un sistema de numeración es una forma de escribirla.

> **Lo que dijo el docente — Clase 02 (2022), p001 `00:00:01`:** el sistema de numeración "es algo que lo van a tener que usar todo el curso". La razón de traerlo a Arquitectura de Computadoras es que el sistema que los humanos usan "por excelencia", el decimal, "no es el sistema que sabe usar en forma nativa las computadoras", así que hay que aprender el sistema en el que trabajan para "interactuar con ellas apropiadamente". Más adelante agrega que quien no domina la conversión entre bases va a "encontrar dificultades serias en el desarrollo del curso" (p005 `00:20:11`).

### 1.1 Qué es un sistema posicional con base

Las Notas definen un sistema de numeración como un conjunto de símbolos más un conjunto de reglas de combinación de esos símbolos, que permiten representar números enteros o fraccionarios. Dentro de ellos, los sistemas posicionales son los que le dan valor al símbolo según el lugar que ocupa dentro de la tira de símbolos. Las Notas ilustran la idea con el sistema romano (`VI` es 6 e `IV` es 4: el orden cambia el número), y la Clase 02 (2014) hace una precisión importante: el romano usa símbolos con valor propio y reglas de suma y de resta, pero no es un sistema *de base*. En un sistema de base, `14` y `41` usan exactamente los mismos dos símbolos y significan cosas distintas únicamente porque el orden importa, y el valor de cada símbolo lo fija la potencia de la base que corresponde a su posición. Esa última propiedad es la que se aprovecha para convertir: si cada dígito es el coeficiente de una potencia de la base, entonces pasar de una base a otra es reescribir el mismo polinomio con otra base.

<div class="bloque">

> **Visual — tabla:** los tres conceptos (sistema de numeración, posicional, con base) con lo que dice la fuente. Reproduce `NOTAS` págs. 2–3.

| Concepto | Qué dice la fuente | Fuente |
|---|---|---|
| Sistema de numeración | Un conjunto de símbolos y un conjunto de reglas de combinación de esos símbolos que permiten representar números enteros y/o fraccionarios. | `NOTAS` pág. 2 (1.1) |
| Sistema posicional | La representación de un número se hace con un conjunto de símbolos y su posición relativa dentro de una expresión (una "tira" de símbolos). Las Notas citan el romano como ejemplo: `VI` es 6 e `IV` es 4. | `NOTAS` pág. 2 (1.2) |
| Sistema con base | Subconjunto de los posicionales que estudia el curso. Un número N se representa con un polinomio. | `NOTAS` pág. 2 (1.3) |

</div>

> **Lo que dijo el docente — Clase 02 (2014), p003 `00:10:21`:** el docente muestra que en un sistema decimal los números `14` y `41` usan los dos mismos símbolos "pero claramente el número que represento arriba es distinto al número que represento abajo. ¿Por qué? Porque el orden importa". Pregunta después si se conoce un sistema "posicional que no sea de base" y el ejemplo es el romano: `XIV` es 10 más (5 − 1) = 14, con reglas de suma y de resta, "como base no funciona".

> **Material no oficial — `Material_Curso/Material_Complementario_No_Oficial/Resumenes_Estudiantes/2024_apuntes_completos_estudiante_luca_scaboni.pdf`, pág. 6 (PDF):** reproduce esta misma secuencia de definiciones (sistema de numeración, sistema posicional, sistema con base) a partir de las Notas. Está acá solo como contraste de lectura: la definición que vale es la de las Notas.

### 1.2 El polinomio característico

Un número escrito en un sistema con base `b` es, en el fondo, un polinomio cuyos coeficientes son los dígitos y cuya variable es la base. El dígito de más a la derecha de la parte entera multiplica a `b⁰ = 1`, el siguiente a `b¹`, y así sucesivamente hacia la izquierda; a la derecha de la coma los exponentes son negativos. Escribir `1101` en vez de `1·2³ + 1·2² + 0·2¹ + 1·2⁰` es una abreviatura que omite las potencias, y por eso la posición lo es todo: lo que en realidad se está escribiendo es la lista de coeficientes. La condición `0 ≤ aᵢ < b` también sale de acá: el conjunto de dígitos tiene exactamente `b` símbolos (la base es la cantidad de símbolos del sistema) y cada uno representa un entero menor que la base. Interpretación (b): si un coeficiente pudiera valer `b` o más, ese exceso se podría reescribir como una unidad en la potencia siguiente, y la representación dejaría de ser única.

<div class="bloque">

```text
N = aₙ·bⁿ + … + a₁·b¹ + a₀·b⁰ + a₋₁·b⁻¹ + a₋₂·b⁻² + …      (NOTAS pág. 2)

  aᵢ  = símbolo del sistema, llamado dígito          0 ≤ aᵢ < b   (la fuente escribe "b > aᵢ ≥ 0")
  b   = base = cantidad de símbolos del sistema

Forma habitual (se omiten las potencias y se separa con coma o punto):
N = aₙ aₙ₋₁ … a₀ , a₋₁ a₋₂ … a₋ₚ
    └ potencias positivas ┘ └ potencias negativas ┘
```

</div>

La base se escribe siempre en decimal, y hay una razón que el docente del Práctico 0 (2020) explica con una frase fácil de recordar: en cualquier sistema, la base misma se escribe `10`, porque es "1 por la base elevado a la 1 más 0 por la base elevado a 0". En hexadecimal, `16 = 1·16¹ + 0·16⁰ = 10₁₆`. Esta observación se va a usar más adelante: multiplicar por la base equivale a agregar un cero a la derecha, igual que multiplicar por `10` agrega un cero en decimal.

> **Lo que dijo el docente — Práctico 0, Ej. 4, OpenFING (2020), p001 `00:00:01`:** "cualquier número n se puede expresar mediante el polinomio característico". Los valores `aᵢ` "son los dígitos del sistema y se cumple que los dígitos siempre son menores que la base y siempre son mayor o igual que cero". También aclara que el método del polinomio "sirve tanto para la parte entera como para la parte fraccionaria", aunque para cada parte hay algoritmos prácticos distintos (secciones 3 y 4). Sobre la base: "la expresión de la base en cualquier sistema de numeración es 10" (p008 `00:35:14`).

> **Material no oficial — `Material_Curso/Material_Complementario_No_Oficial/Resumenes_Estudiantes/2024_apuntes_completos_estudiante_luca_scaboni.pdf`, pág. 6 (PDF):** "La base es igual a la cantidad de símbolos del sistema" y los dígitos son "la representación en el sistema de los números menores que la base". Coincide con `NOTAS` pág. 2.

### 1.3 Los cuatro sistemas del curso y sus notaciones

> **Fuente:** `NOTAS` pág. 3; `PRES25` págs. 3–7.

El curso trabaja con cuatro bases: la decimal, que es la de la vida cotidiana; la binaria, que es la que usa la máquina; y la octal y la hexadecimal, que existen para escribir números binarios de forma compacta (sección 6). Como un mismo texto como `101` puede ser un número en cualquiera de ellas, la base se indica con un subíndice al final del número, y para las bases 2, 8 y 16 hay además sufijos y prefijos habituales. Si no se aclara nada, se asume base 10, y lo mismo vale en las clases: el docente dice que cuando no se indica la base "asumimos siempre que es la base 10. Es la base natural para nosotros" (Clase 02 (2022) p003 `00:10:05`).

<div class="bloque">

> **Visual — tabla:** los cuatro sistemas del curso con sus símbolos y notaciones. Reproduce `NOTAS` pág. 3.

| Sistema | Base | Símbolos | Notación (Notas, pág. 3) |
|---|---|---|---|
| Decimal | 10 | 0 a 9 | Sin indicación se asume base 10 |
| Binario | 2 | 0 y 1 (**bit**) | Subíndice, o sufijo `b` (`1101b`) |
| Octal | 8 | 0 a 7 | Subíndice, o sufijo `o` o `q` |
| Hexadecimal | 16 | 0 a 9 y A, B, C, D, E, F | Subíndice, sufijo `h` (`A2Fh`) o prefijo `0x` (`0xA2F`) |

</div>

Contar es la forma más rápida de ver cómo se llenan los símbolos de una base: al agotar los dígitos, se agrega una posición. Esto explica por qué el número siguiente a `7` en octal es `10`, el siguiente a `1` en binario es `10` y el siguiente a `2` en base 3 también. La tabla reproduce, una fila por diapositiva, la cuenta de 0 a 10 en cuatro bases de `PRES25`.

<div class="bloque">

> **Visual — tabla:** conteo de 0 a 10 en bases 10, 8, 3 y 2. Reproduce `PRES25` págs. 4–7 (una fila por diapositiva); valores verificados con Python.

```text
Base 10   0  1  2  3   4   5   6   7   8    9    10
Base 8    0  1  2  3   4   5   6   7   10   11   12
Base 3    0  1  2  10  11  12  20  21  22   100  101
Base 2    0  1  10 11  100 101 110 111 1000 1001 1010
```

</div>

### 1.4 Ejemplos resueltos de las Notas (pág. 3)

Los ejemplos de las Notas aplican el polinomio sin más: se multiplica cada dígito por la potencia de la base de su posición y se suma, haciendo la cuenta en decimal. El tercero es el único con letras, y muestra por qué hay que saber el valor de `A` a `F` antes de evaluar: `A` vale 10 y `F` vale 15, no hay forma de multiplicar una letra por una potencia.

<div class="bloque">

> **Visual — código (cuentas):** tres evaluaciones de polinomio característico (binario entero, binario con fracción, hexadecimal). Reproduce los ejemplos de `NOTAS` pág. 3.

```text
1101₂      = 1·2³ + 1·2² + 0·2¹ + 1·2⁰                          = 13
1011,11₂   = 1·2³ + 0·2² + 1·2¹ + 1·2⁰ + 1·2⁻¹ + 1·2⁻²         = 11,75
A2F₁₆      = 10·16² + 2·16¹ + 15·16⁰ = 2560 + 32 + 15           = 2607
```

</div>

> Verificado con cálculo exacto (`verif_01.txt`, secciones "Teoría: ejemplos de las Notas").

La Clase 02 (2022) p001–p003 trae dos ejemplos más del mismo tipo: `123 = 1·10² + 2·10¹ + 3·10⁰ = 100 + 20 + 3` y `101₂ = 1·2² + 0·2¹ + 1·2⁰ = 5`. El docente agrega que "la idea es la misma": el sistema decimal es el caso `b = 10` del mismo polinomio.

> **Material no oficial — `2024_apuntes_completos_estudiante_luca_scaboni.pdf`, pág. 7 (PDF):** repite los ejemplos de las Notas y agrega `1101.11₂ = 13.75` (con punto decimal), que también se verificó con cálculo exacto. Sirve para ver que el exponente negativo funciona igual en base 2.

Los libros del programa traen ejemplos equivalentes, útiles para practicar la lectura de números en otra base:

> **Del libro — Mano 3e, sec. 3-1, pág. impresa 68:** `(101101)₂ = 45`, `(736,4)₈ = 478,5` y `(F3)₁₆ = 243`. Usa la notación `(número)ᵣ` para indicar la base.

> **Del libro — Stallings 8e, sec. 19.1 y 19.2, PDF 764–765 (impresa 19-2 y 19-3):** `472,256 = 4·10² + 7·10¹ + 2·10⁰ + 2·10⁻¹ + 5·10⁻² + 6·10⁻³` y `1001,101₂ = 2³ + 2⁰ + 2⁻¹ + 2⁻³ = 9,625₁₀`. Todos verificados.

### 1.5 Por qué las computadoras son binarias

> **Fuente:** Clase 02 (2014) p001–p003 (`00:00:19–00:15:20`); Clase 02 (2022) p002 (`00:05:02–00:10:05`). Stallings 19.4 (PDF 767) dice lo mismo en una línea.

La razón por la que las computadoras no usan base 10 no es matemática sino física. Para construir una máquina hay que asociar cada símbolo con una magnitud física, una corriente o un voltaje; con dígitos decimales habría que distinguir diez niveles de esa magnitud, y con dígitos binarios solo dos. Como el mundo físico "no es perfecto" (hay ruido, inducciones y atenuaciones que deforman la señal al pasar de un circuito a otro), distinguir diez niveles cercanos es mucho más propenso a confundir un símbolo con otro que distinguir "prendido" de "apagado". Las máquinas decimales, como la ENIAC, eran más difíciles de construir de forma confiable; las máquinas binarias que las sucedieron resultaron más robustas y más fáciles de diseñar. La contracara es que la máquina no usa el sistema al que las personas están acostumbradas, y eso obliga a aprender a movernos entre las dos bases.

<div class="bloque">

> **Visual — diagrama de flujo:** razonamiento de la Clase 02 (2014) p002 y de la Clase 02 (2022) p002. Dibujado acá a partir de esas explicaciones; no es una figura copiada de las fuentes.

```mermaid
flowchart LR
    A["Dígito = magnitud física<br/>(corriente o voltaje)"] --> B["Decimal: 10 niveles<br/>por distinguir"]
    A --> C["Binario: 2 niveles<br/>(encendido / apagado)"]
    B --> D["Ruido y degradación<br/>confunden niveles<br/>cercanos"]
    C --> E["Dos estados son fáciles<br/>de distinguir:<br/>máquinas confiables"]
```

</div>

> **Lo que dijo el docente — Clase 02 (2014), p002 `00:05:20`:** al implementar una computadora hay que "asociar los objetos que yo voy a representar con magnitudes físicas". En una máquina decimal "debería definir 10 niveles de esa magnitud"; en una binaria, solo dos. La ventaja es "la robustez frente al error": "o está prendido o está apagado". Distinguir diez niveles es más complejo porque la magnitud física puede distorsionarse "por inducciones, por atenuaciones de los circuitos" y "la computadora termina confundiendo un símbolo, un objeto con otro". La conclusión, ya en p003 `00:10:21`: las computadoras binarias "son robustas" y "son más fáciles de diseñar", pero "no trabajan naturalmente en el mismo sistema de numeración" que usan las personas.

> **Lo que dijo el docente — Clase 02 (2022), p002 `00:05:02`:** la ENIAC era decimal y las que le sucedieron "pasaron a ser binarias"; en una computadora binaria "solamente existen dos situaciones. Es abierto, cerrado. Prendido, apagado. Es mucho más simple diferenciar esos dos estados". Y concluye que "hoy por hoy todas las computadoras son binarias" porque así es más sencillo "construir computadoras confiables". En p003 `00:10:05` agrega una advertencia general: el hardware está en el mundo físico, que no es 100 % confiable, así que "nunca diseñen un sistema asumiendo que nada va a fallar".

> **Del libro — Stallings 8e, sec. 19.4, PDF 767 (impresa 19-5):** "Because of the inherent binary nature of digital computer components, all forms of data within computers are represented by various binary codes."

## 2. Potencias de 2

> **Fuente (potencias de 2):** Clase 02 (2022) p003–p004 (`00:10:05–00:20:11`); Clase 02 (2014) p004 (`00:15:22–00:20:24`); Práctico 0, Ej. 4, OpenFING (2020) p005 (`00:20:06–00:25:07`).

Si la conversión de binario a decimal es evaluar un polinomio de potencias de 2, la herramienta que lo vuelve ágil es conocer esas potencias de memoria. Las dos clases lo piden de forma explícita. En 2022 el docente dice que conviene memorizar "hasta la potencia de 2 a la 8, que es típicamente 8 bits, que es un byte", porque un número de 16 bits se puede partir en una parte alta y una parte baja de 8 bits, convertir cada una y combinar: parte alta por 256 más parte baja. En 2014 llama a esto "la tabla del 2 de potencia de 2" y aclara que no se refiere a la tabla de multiplicar. El mismo método sirve para descomponer un decimal en potencias, como hace el docente del Práctico 0 (2020) con `1536 = 1024 + 512 = 2¹⁰ + 2⁹`: si se reconocen esas dos potencias, el binario correspondiente es un `1` en esos dos lugares y ceros en los demás.

<div class="bloque">

> **Visual — tabla:** potencias de 2 de `2⁰` a `2¹⁶`, con la clase u OpenFING que las dice. Los valores son aritmética verificada con Python; la columna "Dicho en" indica dónde se pronuncia cada potencia.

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

</div>

> **Lo que dijo el docente — Práctico 0, Ej. 4, OpenFING (2020), p005 `00:20:06`:** "Esta lista va a ser muy útil a lo largo de todo el curso. Después la vamos a terminar memorizando." Sobre `2¹⁰ = 1024`: "esto es K" (la potencia de 2 más cercana a mil), y reconoce que desde `2¹⁴` en adelante ya no se acuerda de memoria y mira la hoja.

> **Lo que dijo el docente — Clase 02 (2022), p003 `00:10:05`:** "lo que uno tiene que memorizar [...] son las potencias de 2", razonablemente "hasta la potencia de 2 a la 8". Sobre el examen, en p004 `00:15:07`: la multiplicación "la haré a mano si estoy en el examen que no puedo usar calculadora".

> **Aviso sobre las transcripciones automáticas.** En algunos pasajes de las clases la transcripción escribe mal los valores de `2¹²`, `2¹⁴` y `2¹⁶` mientras el docente habla. Esos números **no se citan**: los valores de la tabla salen de la aritmética, verificada en `verif_01.txt`, y se apoyan en las partes de las clases que sí están bien transcriptas.

**Atajos que muestran las clases** (todos verificados): la idea común es escribir la potencia que falta como producto de dos que ya se saben, en vez de memorizarla.

<div class="bloque">

> **Visual — código (cuentas):** atajos para recordar potencias grandes a partir de las chicas. Cada línea cita su clase.

```text
2¹⁴ = 16 · 1024 = 16384                        (Clase 02 (2022) p004: "16 por 1.024")
2¹⁶ = 256 · 256 = 65536                        (Clase 02 (2014) p004: "dos a la ocho a la dos")
2²⁰ = (2¹⁰)² = 1048576                         (Clase 02 (2014) p004: "mil veinticuatro a la dos es dos a la veinte")
número de 16 bits = parte alta · 256 + parte baja   (Clase 02 (2022) p004: la parte alta tiene 8 bits)
1536 = 1024 + 512 = 2¹⁰ + 2⁹                   (OF20 (2020) p005)
```

</div>

## 3. Conversión de números enteros (casos A y B)

> **Fuente (conversión de enteros):** `NOTAS` págs. 3–5 (sección 1.4). Complementos: `PRES25` págs. 9–12 (misma teoría y ejemplos); Clase 02 (2022) p003–p005; Clase 02 (2014) p004; Práctico 0, Ej. 4, OpenFING (2020) p001–p002; Stallings 19.3 "Integers" (PDF 765–766).

Convertir un entero de una base a otra es siempre reescribir el mismo número, y lo único que cambia es en qué aritmética se hacen las cuentas. Las Notas plantean el problema así: dado `N = AₙBⁿ + … + A₀B⁰` en base B, se buscan los dígitos `aₘ … a₀` de su expresión en base b. Hay dos caminos. Si se hacen las cuentas **en la aritmética de la base de destino b**, se evalúa el polinomio característico (Caso A). Si se hacen **en la aritmética de la base de origen B**, se divide sucesivamente entre b (Caso B). Como las personas sabemos operar en decimal, el Caso A es el natural cuando el destino es 10 (pasar de cualquier base a decimal), y el Caso B es el natural cuando el origen es 10 (pasar de decimal a cualquier base). Cuando ninguna de las dos bases es 10, las Notas ofrecen operar directamente en la base elegida o, "por simplicidad", pasar primero por decimal y después a la base final.

<div class="bloque">

> **Visual — tabla:** comparación de los dos casos de conversión de enteros. Reproduce el planteo de `NOTAS` págs. 3–5.

| | Caso A | Caso B |
|---|---|---|
| **Aritmética que se usa** | La de la base **b** (destino) | La de la base **B** (origen) |
| **Cuándo es útil** | "Muy útil para pasar de cualquier base a la base 10" | "Muy útil para pasar de base 10 a cualquier base" |
| **Método** | Polinomio característico: se expresan los símbolos `Aᵢ` y la base `B` en base b y se evalúa el polinomio con las operaciones de base b | Divisiones sucesivas entre b, hechas en aritmética de base B |
| **Resultado** | El valor del polinomio | Los restos, leídos del último al primero |

</div>

<div class="bloque">

> **Visual — flujo:** cómo elegir el caso según las bases. Dibujado acá a partir de la comparación de `NOTAS` págs. 3–5; no es una figura copiada.

```mermaid
flowchart TD
    S["Entero N en base B<br/>quiero base b"] --> Q{"¿b es 10?"}
    Q -- "sí (cualquier base a 10)" --> A["Caso A: polinomio<br/>con aritmética decimal"]
    Q -- "no, B es 10" --> Bc["Caso B: divisiones sucesivas<br/>entre b"]
    Q -- "ninguna es 10" --> O["Operar en la base b (Caso A),<br/>o pasar primero por base 10<br/>(NOTAS pág. 5)"]
```

</div>

> **Nombres de las bases según la fuente.** Las Notas llaman **B** al origen y **b** al destino. El Taller 0 usa **b** para el origen y **p** para el destino ("División por p usando aritmética de base b"). El examen julio 2024, P3, dice "de una base b a una base B utilizando la aritmética de la base B" (aquí **b** es el origen y **B** el destino). Antes de contestar una letra, hay que fijar qué base es origen y cuál es destino.

<div class="bloque">

> **⚑ Preguntado en:** Examen julio 2024 (27 de julio de 2024), Pregunta 3 a): "explique un algoritmo para convertir un número entero de una base b a una base B utilizando la aritmética de la base B" — `solExAC202407.pdf`, pág. 1. La letra está en la [Parte III, sec. III.1](#iii1-preguntas-teóricas) y la respuesta oficial en el [Anexo S, sec. S.1](#s1-preguntas-teóricas). La respuesta es el Caso A de esta sección: evaluar el polinomio característico con la aritmética de la base de destino.

</div>

### 3.1 Caso A: polinomio característico

> **Fuente:** `NOTAS` pág. 4 (ejemplo); `PRES25` pág. 10.

El polinomio característico funciona siempre, pero es práctico solo cuando se puede hacer la multiplicación y la suma sin esfuerzo. Para evaluarlo hay que expresar tres cosas en la base de destino b: cada símbolo `Aᵢ`, la base de origen B y, en consecuencia, todas sus potencias. En el ejemplo de las Notas, el destino es decimal: los símbolos `A`, `2` y `F` pasan a `10`, `2` y `15`, y la base `10₁₆` pasa a `16₁₀`. A partir de ahí es aritmética decimal corriente. Si el origen fuera decimal y el destino otra base, habría que multiplicar y sumar en esa otra base, que es justamente lo incómodo, y por eso para ese sentido se usa el Caso B.

<div class="bloque">

> **Visual — código (cuentas):** conversión de `A2Fh` a decimal con el Caso A. Reproduce el ejemplo de `NOTAS` pág. 4; la anotación de símbolos y base es de `PRES25` pág. 10.

```text
A2Fh = 10·16² + 2·16¹ + 15·16⁰ = 2560 + 32 + 15 = 2607

Expreso los símbolos en base b (10):   A₁₆ → 10₁₀    2₁₆ → 2₁₀    F₁₆ → 15₁₀
Expreso la base B (10₁₆) en base b:    10₁₆ → 16₁₀
```

</div>

> **Lo que dijo el docente — Clase 02 (2022), p003 `00:10:05`:** para pasar un número de base 2 a base 10 se hace "lo que hicimos recién": expresar "el polinomio característico del número" y evaluarlo. Con `11101₂`: `1·2⁴ + 1·2³ + 1·2² + 0·2¹ + 1·2⁰`. "Lo más sencillo es pasar un número expresado en una base distinta de 10 a la base 10" (p003).

### 3.2 Caso B: divisiones sucesivas

> **Fuente:** `NOTAS` págs. 4–5; `PRES25` pág. 11; Clase 02 (2022) p004–p005; Práctico 0, Ej. 4, OpenFING (2020) p001–p002.

La pregunta de fondo es por qué dividir entre la base entrega los dígitos, y por qué los entrega empezando por el menos significativo. La respuesta sale del propio polinomio. Si `N = aₙbⁿ + … + a₁b + a₀`, todos los términos salvo el último tienen el factor `b`, de modo que `N = b·(aₙbⁿ⁻¹ + … + a₁) + a₀`. Esa es una división entera: el cociente es `N₁ = aₙbⁿ⁻¹ + … + a₁` y el resto es `a₀`, que es menor que `b` justamente porque es un dígito. Es decir que el resto de dividir N entre b es, sin vueltas, el dígito de la posición 0, el menos significativo. El cociente `N₁` es un polinomio del mismo tipo con un grado menos, y repetir la división entrega `a₁`, luego `a₂`, y así hasta que el cociente es menor que `b` y es el último dígito, el más significativo. Por eso los restos salen en orden inverso al que se escriben: el primero que aparece es el que va más a la derecha, y el resultado hay que leerlo de abajo hacia arriba. Esta explicación es una lectura (b) del planteo de `NOTAS` pág. 4 (`N = b·N₁ + a₀`, `N₁ = b·N₂ + a₁`, …).

> **Lo que dijo el docente — Clase 02 (2022), p004 `00:15:07`:** "D0 es el resto de la división entera entre 2. ¿Se acuerdan que una división entera es el cociente por el divisor más el resto?" Se repite con el cociente para obtener el dígito siguiente, "y así continúo hasta qué momento. Continúo hasta que me dé 0". Después: "hago todas las divisiones una tras otra. Y después tengo que armar el número al revés. Porque el primer dígito que obtuve en la primera división, el primer resto, es el […] menos significativo del número" (la frase se corta entre bloques: termina en p005 `00:20:11`).

> **Lo que dijo el docente — Práctico 0, Ej. 4, OpenFING (2020), p001–p002 `00:00:01`:** el método de divisiones sucesivas "está explicado en el teórico del curso": el número se puede expresar "como la base por un número n1 más el valor de a0", y se detiene cuando `nₙ` es menor que `b`, "o sea que la división da cociente 0". Al resolver `11 → 1011₂`: "contemplando los restos de las divisiones en orden inverso" (p002 `00:05:01`).

**Planteo de las Notas (pág. 4).** Se repite la división entera entre `b` hasta llegar a un `Nₙ` menor que `b`. Los valores `a₀ … aₙ₋₁` son los restos y el último cociente `Nₙ` es el dígito más significativo.

<div class="bloque">

> **Visual — esquema de divisiones:** forma general del algoritmo, tal como se escribe en el pizarrón. Reproduce el esquema de `NOTAS` págs. 4–5.

```text
N | b
a₀   N₁ | b
     a₁   N₂ | b
          …     Nₙ | b
                aₙ   0
```

</div>

El primer ejemplo de las Notas es el de la pág. 4: pasar 653 a binario. Hay diez divisiones y diez dígitos; el último cociente (1) es el bit más significativo y el primer resto (1) es el menos significativo.

<div class="bloque">

> **Visual — esquema de divisiones:** 653 a base 2. Reproduce el ejemplo de `NOTAS` pág. 4.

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

</div>

El segundo ejemplo, de la pág. 5, pasa el mismo 653 a base 5. Como la base es mayor, hay menos pasos. La escalera de divisiones se puede leer también como una tabla, una fila por paso, donde se ve la relación `dividendo = 5·cociente + resto` que sostiene todo el método.

<div class="bloque">

> **Visual — esquema de divisiones:** 653 a base 5, escalera de divisiones. Reproduce el ejemplo de `NOTAS` pág. 5 (y `PRES25` pág. 11).

```text
653 | 5
  3   130 | 5
      0    26 | 5
           1    5 | 5
                0   1
                    1         →   653 = 10103₅
```

</div>

<div class="bloque">

> **Visual — tabla:** la misma escalera, un paso por fila, con la relación `dividendo = 5·cociente + resto`. Elaborada acá a partir de los cocientes y restos del ejemplo de `NOTAS` pág. 5; cada fila está verificada con Python.

| Paso | División | Cociente | Resto = dígito | Posición del dígito |
|---:|---|---:|---:|---|
| 1 | `653 = 5·130 + 3` | 130 | 3 | `a₀` (menos significativo) |
| 2 | `130 = 5·26 + 0` | 26 | 0 | `a₁` |
| 3 | `26 = 5·5 + 1` | 5 | 1 | `a₂` |
| 4 | `5 = 5·1 + 0` | 1 | 0 | `a₃` |
| 5 | `1 < 5`: se corta | 0 | 1 | `a₄` (más significativo) |

</div>

Leyendo los restos de abajo hacia arriba resulta `653 = 10103₅`.

> Verificado con cálculo exacto: cocientes `326, 163, 81, 40, 20, 10, 5, 2, 1` y restos `1,0,1,1,0,0,0,1,0,1` (de a₀ a aₙ) para base 2; cocientes `130, 26, 5, 1` y restos `3,0,1,0,1` para base 5.

**Dos formas de armar el resultado.** Hay una alternativa a las divisiones que las clases también muestran: restar la mayor potencia de la base que entra. Para 29 en binario, `29 = 16 + 8 + 4 + 1`, o sea `11101₂`; es la misma descomposición en potencias de 2, hecha restando en vez de dividiendo. Sirve cuando se sabe la tabla de potencias de la sección 2, y las dos formas dan el mismo resultado porque ambas buscan los coeficientes del mismo polinomio.

<div class="bloque">

> **Visual — tabla:** las dos formas de armar el resultado y dónde las dicen las clases.

| Forma | Qué dice | Fuente |
|---|---|---|
| Restos al revés | "Hago todas las divisiones una tras otra y después armo el número al revés": el primer resto es el dígito menos significativo. | Clase 02 (2022) p004; Clase 02 (2014) p004 ("los restos al revés son el número") |
| Restar potencias | Para 29: 16 + 8 + 4 + 1 → `11101₂`; se resta la mayor potencia que entra y se sigue con el resto. | Clase 02 (2022) p004 (planteo) y p005 (alternativa que un alumno propone y el docente acepta: "se puede hacer así también") |

</div>

> **Lo que dijo el docente — Clase 02 (2014), p004 `00:15:22`:** el proceso inverso al de binario a decimal se hace así: "lo voy dividiendo por 2 y los restos al revés son el número". Y sobre por qué es más fácil el otro sentido: "porque es evaluar el polinomio que se escribe con potencias de 2".

> **Lo que dijo el docente — Clase 02 (2022), p005 `00:20:11`:** un alumno propone ir restando las potencias de 2 que entran; el docente responde "se puede hacer así también. No hay problema". Observa además que es "el mismo algoritmo que aprendiste en la escuela".

**Nota de las Notas (pág. 5).** Los ejemplos son siempre de decimal a otra base. Para pasar de una base b (b ≠ 10) a otra B existe la posibilidad de hacer las operaciones con la base b o, "por simplicidad", cambiar primero a base 10 y luego a la base B.

> **Del libro — Stallings 8e, sec. 19.3 "Integers", PDF 765–766 (impresa 19-3 y 19-4):** divide N entre 2 repetidamente: `N = 2·N₁ + R₀`, `N₁ = 2·N₂ + R₁`, … Los restos y el último cociente, 1, dan los dígitos en orden de significancia creciente. Su Fig. 19.1 resuelve `11₁₀ = 1011₂` y `21₁₀ = 10101₂` (verificados).

> **Material no oficial — `2024_apuntes_completos_estudiante_luca_scaboni.pdf`, págs. 8–9 (PDF):** repite el Caso A (`A2F₁₆` a decimal) y el Caso B (`653` a base 5, con resultado `10103₅`) del curso, con la misma presentación de las Notas.

## 4. Conversión de números con parte fraccionaria (casos A y B)

> **Fuente (conversión de fraccionarios):** `NOTAS` págs. 5–6 (sección 1.5); `PRES25` págs. 13–15; Práctico 0, Ej. 4, OpenFING (2020) p002–p003 (`00:05:01–00:15:03`); Stallings 19.3 "Fractions" (PDF 767–768).

Un número con coma se escribe como la suma de una parte entera y una parte fraccionaria, y la parte fraccionaria sigue siempre a la entera en cualquier base. Por eso `N = Ne + Nf` se convierte por partes: `Ne` se convierte como en la sección 3 y `Nf` se convierte con un procedimiento propio, porque sus dígitos son los coeficientes de potencias negativas de la base y no hay forma de obtenerlos con divisiones. Los dos casos tienen la misma lógica que en los enteros: el Caso A usa la aritmética de la base de destino (útil para pasar a decimal) y el Caso B usa la de la base de origen (útil para pasar desde decimal).

<div class="bloque">

> **Visual — tabla:** los dos casos para la parte fraccionaria. Reproduce el planteo de `NOTAS` pág. 5 (`Nf = A₋₁B⁻¹ + A₋₂B⁻² + …` en base B y `Nf = a₋₁b⁻¹ + a₋₂b⁻² + …` en base b).

| | Caso A | Caso B |
|---|---|---|
| **Aritmética** | La de la base **b** (destino) | La de la base **B** (origen) |
| **Útil para** | Pasar de cualquier base a base 10 | Pasar de base 10 a cualquier base |
| **Método** | Se arma `P(x) = A₋₁x + A₋₂x² + … + A₋ₘxᵐ` y se evalúa en `x = B⁻¹` con aritmética b | Se multiplica por b; la parte entera del producto es el dígito; se resta y se repite |

</div>

### 4.1 Caso A: polinomio auxiliar de la fracción

Es el mismo polinomio característico, ahora con exponentes negativos. Las Notas lo escriben como un polinomio auxiliar `P(x) = A₋₁x + A₋₂x² + … + A₋ₘxᵐ` que se evalúa en `x = B⁻¹`: de esa manera la parte fraccionaria queda como un polinomio común en `x` y se evalúa con las operaciones de la base destino. En el ejemplo, la base de origen es 8, así que `x = 1/8 = 0.125`.

<div class="bloque">

> **Visual — código (cuentas):** `0.213₈` a decimal. Reproduce el ejemplo de `NOTAS` págs. 5–6.

```text
N    = 2·8⁻¹ + 1·8⁻² + 3·8⁻³            →   P(x) = 3·x³ + x² + 2·x      con x = 8⁻¹ = 1/8 = 0.125

P(x) = 3·0.125³ + 0.125² + 2·0.125 = 0.005859375 + 0.015625 + 0.25 = 0.27148…
```

</div>

> Verificado con cálculo exacto: `0.213₈ = 139/512 = 0.271484375`. Las Notas escriben `0.27148...` (el valor completo es 0.271484375).

> **Material no oficial — `2024_apuntes_completos_estudiante_luca_scaboni.pdf`, pág. 10 (PDF):** presenta este mismo ejemplo con `x = 1/8` y el resultado `0.27148`, igual que las Notas.

### 4.2 Caso B: multiplicaciones sucesivas

El Caso B es el espejo de las divisiones. Si `Nf = a₋₁b⁻¹ + a₋₂b⁻² + …`, al multiplicar por `b` el primer sumando queda `a₋₁`, que es un entero, y todo lo demás queda como una fracción menor que 1 (interpretación (b): los dígitos valen a lo sumo `b − 1`, de modo que los términos restantes suman menos de 1). Por eso la parte entera del producto es exactamente el primer dígito. Se resta ese dígito, se queda la parte fraccionaria y se multiplica otra vez: sale el segundo dígito, y así hasta tener "tantos coeficientes como se deseen". Las divisiones obtienen los dígitos de derecha a izquierda; las multiplicaciones los obtienen de izquierda a derecha, empezando por el más significativo de la fracción (el de `b⁻¹`), y por eso acá los dígitos se anotan en el orden en que salen, sin invertir.

**Las Notas advierten que en este procedimiento puede ocurrir que el proceso no termine.** Es la diferencia clave con las divisiones: un entero tiene siempre una expresión finita porque el cociente decrece hasta 0, pero la fracción residual puede no anularse nunca. Dos preguntas aparecen enseguida: cuándo se puede saber que va a terminar y cuándo hay que parar igual (sección 5).

<div class="bloque">

> **Visual — tabla:** multiplicaciones sucesivas de la parte fraccionaria de `653.61` a base 2, un paso por fila. Elaborada acá a partir de los cinco productos del ejemplo de `NOTAS` pág. 6 (`1.22, 0.44, 0.88, 1.76, 1.52`); cada fila está verificada con Python.

| Paso | Fracción | × 2 | Dígito (parte entera) | Fracción que sigue |
|---:|---:|---:|---:|---:|
| 1 | 0,61 | 1,22 | `a₋₁ = 1` | 0,22 |
| 2 | 0,22 | 0,44 | `a₋₂ = 0` | 0,44 |
| 3 | 0,44 | 0,88 | `a₋₃ = 0` | 0,88 |
| 4 | 0,88 | 1,76 | `a₋₄ = 1` | 0,76 |
| 5 | 0,76 | 1,52 | `a₋₅ = 1` | 0,52 |

</div>

<div class="bloque">

> **Visual — código (cuentas):** el mismo ejemplo con la notación de las Notas. Reproduce `NOTAS` pág. 6.

```text
2·(0.61) = 1.22  ⇒  a₋₁ = 1
2·(0.22) = 0.44  ⇒  a₋₂ = 0
2·(0.44) = 0.88  ⇒  a₋₃ = 0
2·(0.88) = 1.76  ⇒  a₋₄ = 1
2·(0.76) = 1.52  ⇒  a₋₅ = 1

653 = 1010001101b    ⇒    653.61 = 1010001101.10011…b
```

</div>

> Verificado con cálculo exacto: los cinco productos son `1.22, 0.44, 0.88, 1.76, 1.52` y los cinco primeros bits `10011`. **Nota de verificación (propia):** el desarrollo binario de 0,61 no termina; después de dos bits (`10`) se repite un período de 20 (`01110000101000111101`). Eso es lo que indican los puntos suspensivos de las Notas.

> **Lo que dijo el docente — Práctico 0, Ej. 4, OpenFING (2020), p002 `00:05:01`:** el método de multiplicaciones sucesivas se fundamenta en que la parte fraccionaria es "los componentes del polinomio característico que tienen exponente negativo": al multiplicar por la base queda el primer dígito, y con la segunda multiplicación se obtiene el segundo, "y así sucesivamente". Con `11,25`: `0,25 × 2 = 0,50`, se resta el dígito, `0,50 × 2 = 1,00` y "el siguiente sería 0,00 porque recuerden que tengo que restar el dígito" (p003 `00:10:02`). Resultado `0,01₂`, verificable con el polinomio: `0·2⁻¹ + 1·2⁻² = 1/4` (p003 `00:15:03`).

<div class="bloque">

> **⚑ Preguntado en:** Primer parcial 2026 (24 de setiembre de 2026), Pregunta 1 a): codificar A = 9,75 y B = 1,375 en media precisión — `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2026/solPrimerParcialAC2026.pdf`, pág. 1. La pregunta es de punto flotante (módulo 03), pero su primer paso es esta conversión de fracción a binario; el desarrollo del módulo 03 no se repite acá.

</div>

### 4.3 Libro: Stallings 19.3 (PDF 767–768)

> **Del libro — Stallings 8e, sec. 19.3 "Fractions", PDF 767–768 (impresa 19-5 y 19-6):** mismo algoritmo: multiplicar por 2 la parte fraccionaria; el dígito a la izquierda del punto (0 o 1) es el siguiente bit, empezando por el más significativo; la parte fraccionaria del producto se usa en el paso siguiente. "This process is not necessarily exact": una fracción decimal con finitas cifras puede requerir infinitas cifras binarias, y entonces el algoritmo "is usually halted after a prespecified number of steps, depending on the desired accuracy". Su Fig. 19.2 resuelve `0.81₁₀ = 0.110011₂` (aproximadamente, 6 bits) y `0.25₁₀ = 0.01₂` (exacto), ambos verificados.

## 5. Representación exacta y aproximada, números periódicos y criterio de parada

> **Fuente (exacta y aproximada):** `PRES25` págs. 16–17 y `PRES23` pág. 9 (las diapositivas oficiales). Para completar lo que las diapositivas no responden: Práctico 0, Ej. 4, OpenFING (2020) p003 y p007 (`00:10:02–00:15:03` y `00:30:11–00:35:14`); `NOTAS` pág. 6; Stallings 19.3 (PDF 767); Taller 0 pág. 2.

La razón de fondo por la que a veces la conversión no termina es que cada base solo escribe en forma finita los números cuyo denominador, una vez simplificado, está hecho con factores primos de esa base. Una fracción con finitos dígitos en base `b` es de la forma `k / bᵐ` (porque el último dígito tiene peso `b⁻ᵐ`); por lo tanto, un número como `0,25 = 1/4` es finito en base 2 porque `4 = 2²`, mientras que `0,16 = 4/25` no lo es porque `25 = 5²` y el 5 no divide a 2. Cuando no es finito, es periódico: cada paso del método deja un residuo que es múltiplo de `1/q`, hay solo `q` posibles, así que tarde o temprano un residuo se repite y desde ahí los dígitos se repiten. Esto explica los dos fenómenos del Taller 0: `0,63` se vuelve periódico en base 2 (el 5 de `100 = 2²·5²` lo impide), y `1/3 = 0,333…` en decimal es finito en base 3 (`0,1₃`), porque depende de la base elegida. El criterio general de exactitud es una regla propia de este módulo, verificada, que aparece en la Parte II (sec. II.3); acá se trabaja con lo que dicen las fuentes del curso.

### 5.1 Lo que dicen las diapositivas

<div class="bloque">

> **Visual — tabla:** las dos diapositivas oficiales sobre exactitud, copiadas. `PRES25` págs. 16–17 (la pág. 16 es igual a `PRES23` pág. 9).

| Diapositiva | Contenido (copiado) |
|---|---|
| `PRES25` pág. 16 = `PRES23` pág. 9 | "El proceso de conversión de números entre bases no necesariamente es exacto. Al convertir de una base a la otra puede ocurrir que se requiera un número infinito de dígitos para representar el número en la nueva base. En estos casos es necesario definir un criterio de parada." |
| `PRES25` pág. 17 | Tres criterios de parada: **1.** "Alcanzar un número definido de decimales (precisión)". **2.** "Determinar la parte periódica de la fracción". **3.** "Un número máximo de iteraciones permitidas". Pregunta de la diapositiva: "Cuál de estas opciones da una presentación exacta?" (la palabra está así en la diapositiva). |

</div>

> **La diapositiva no responde su propia pregunta.** `PRES23` no incluye la diapositiva de los tres criterios (su pág. 9 corresponde solo a `PRES25` pág. 16). Lo que sigue completa la respuesta con otras fuentes y lo marca como interpretación.

### 5.2 Qué agregan las otras fuentes

Los tres criterios de la diapositiva no son equivalentes. Parar porque el producto dio 0, o porque se detectó el período y se lo marcó, son criterios que conservan toda la información del número: la expresión es exacta, finita o con rayita sobre el período. Parar por una cantidad de cifras o de iteraciones es, en cambio, una aproximación: se descarta una cola que no es nula. El docente del Práctico 0 (2020) lo resume en la regla "siempre hay que leer la letra": si la letra fija un máximo de cifras, la respuesta se detiene ahí, y todo lo demás "no forma parte de lo que se solicitó".

<div class="bloque">

> **Visual — tabla:** qué criterio de parada da una expresión exacta y cuál una aproximación. Elaborada acá combinando `PRES25` pág. 17 con el Práctico 0 (2020) p003, p007 y p008–p009 y con Stallings 19.3; las filas marcadas "interpretación (b)" son lectura propia.

| Criterio | ¿Representación exacta? | Respaldo |
|---|---|---|
| El producto da **0** (la parte fraccionaria se anula) | **Sí.** "Me detengo porque el número tiene una expresión exacta en ese sistema de representación." | OF20 (2020) p003; ejemplo `0,25 = 0,01₂` en p003 |
| **Determinar la parte periódica** (se repite una parte fraccionaria ya vista) | **Sí, si se escribe el período**: el docente deja la respuesta "expresada de esa manera" (con una rayita sobre el período). Si se cortan las cifras sin marcar el período, es aproximada. | OF20 (2020) p007, p008–p009 (ejemplo `16,16 = 10,28F5C̄₁₆`) |
| **Número definido de decimales / precisión** | **No** (aproximación): "lo que diga la letra", y "todo lo demás ... no forma parte de lo que se solicitó". *Interpretación (b).* | OF20 (2020) p007; Stallings 19.3 (PDF 767) |
| **Máximo de iteraciones** | **No** (aproximación). *Interpretación (b).* | Stallings 19.3 ("halted after a prespecified number of steps") |
| Límite del sistema de representación | No aplica al Práctico 0; aparece en punto flotante (módulo 03) | OF20 (2020) p007 |

</div>

> **Lo que dijo el docente — Práctico 0, Ej. 4, OpenFING (2020), p007 `00:30:11`:** enumera cuándo detener el método: "1 si se obtiene 0", "otro caso es detenerse cuando se identifica periodicidad", "otra opción es lo que diga la letra. Esto es muy importante, siempre hay que leer la letra", "cuando se alcanza el límite del sistema de representación" (que no aplica a este práctico, sí al módulo 03) y, si no se da ninguno, "un número razonable, lo pongo entre comillas, de cifras": "no hagan dos cifras nada más, tampoco hagan 50 cifras". En el ejemplo, el docente paró en nueve cifras.

**Los cinco criterios del docente, en lista:**

1. Si se obtiene 0: se detiene (es el caso trivial; el número es exacto).
2. Si se identifica periodicidad: se identifica el período y se deja expresado.
3. Lo que diga la letra: "siempre hay que leer la letra" (por ejemplo, un máximo de cifras decimales).
4. El límite del sistema de representación (mantisa de punto flotante, tema del módulo 03).
5. Si no hay 0, ni período, ni indicación en la letra, un número "razonable" de cifras.

**Los dos casos que ilustra el material (verificados con cálculo exacto):** el Taller 0 trae un caso de cada tipo, uno que no termina en base 2 y uno que termina en una base y no en otra.

<div class="bloque">

> **Visual — tabla:** los dos casos del Taller 0 pág. 2, "Cambio de base" 2 y 3.

| Caso | Fuente | Qué pasa |
|---|---|---|
| `0,63₁₀` a base 2 | Taller 0 pág. 2, "Cambio de base" 2 | No termina: tras 2 cifras (`10`) se repite un período de 20 cifras. |
| `0,333…₁₀` a base 3 | Taller 0 pág. 2, "Cambio de base" 3 | Es `0,1₃`: infinito en base 10, finito en base 3. |

</div>

### 5.3 Preguntas de la fuente sin respuesta

- La pregunta de `PRES25` pág. 17 ("Cuál de estas opciones da una presentación exacta?") no tiene respuesta en la diapositiva. La respuesta de arriba sale de OF20 (2020) y de Stallings; es lectura nuestra de esas fuentes.
- El material no da una regla general para saber de antemano si una fracción es exacta en una base. Esa regla, la verificación con Python y su uso en el Ej. 4 están en la Parte II, sec. II.3, marcadas como propias.

## 6. Bases 8 y 16 y expansión de dígitos entre una base y su potencia

> **Fuente (bases 8 y 16):** `NOTAS` págs. 6–7 (sección 1.6) con la Tabla 1; Clase 02 (2022) p005–p007 (`00:20:11–00:35:22`); Clase 02 (2014) p005–p006 (`00:20:24–00:30:24`); `PRES25` pág. 18; Stallings 19.4 (PDF 767–769); Bryant 2.1.1 (impresa 72–73, PDF 65–66).

### 6.1 Por qué existe el hexadecimal

El binario es el sistema de la máquina, pero escribir números largos en binario es incómodo y propenso a errores de copia: una dirección de 32 bits son 32 ceros y unos. La solución del curso no es abandonar el binario sino escribirlo de manera abreviada, y para eso sirve una base que sea potencia de 2. Con base 16 cada dígito reemplaza exactamente 4 bits, así que el número se escribe cuatro veces más corto, sin cuentas y sin pérdida de información: es solo una notación. Por eso, aunque la máquina "habla" en binario, a nivel teórico y de programación casi siempre se escriben los números en hexadecimal.

> **Lo que dijo el docente — Clase 02 (2022), p005 `00:20:11`:** en binario "enseguida los números son enormes, una cantidad de unos y ceros, que se vuelve [...] engorroso de escribir, de manejar". "Antes se usaba bastante la base 8, pero ahora se usa básicamente la base 16, que viene en nuestro auxilio porque tiene una propiedad muy interesante, que es muy fácil pasar de base 2 a base 16."

> **Lo que dijo el docente — Clase 02 (2014), p005 `00:20:24`:** las direcciones de memoria "son números que pueden representarse en cualquier base", y "la expresión de un número no cambia su cualidad, no cambia su cantidad": tener 14 manzanas es lo mismo que `1110₂` manzanas, o `E₁₆`. El hexadecimal aparece "no es para expresar las direcciones" sino porque "son menos símbolos y es potencia de 2". Se escribe cuatro veces menos: una dirección de 32 bits "te alcanza con escribir 8 dígitos hexadecimales" (32 / 4 = 8, verificado).

> **Del libro — Stallings 8e, sec. 19.4, PDF 769 (impresa 19-7):** tres razones: es más compacto que el binario; en la mayoría de las computadoras los datos binarios ocupan un múltiplo de 4 bits; la conversión es "extremely easy".

### 6.2 Por qué agrupar bits funciona

Agrupar bits no es un truco: es el polinomio característico con los términos reordenados. Si `B = 2ᴷ`, un grupo de K bits consecutivos que empieza en la posición `K·j` aporta `a_{Kj+K-1}·2^{Kj+K-1} + … + a_{Kj}·2^{Kj}`. Sacando factor común `2^{Kj} = (2ᴷ)ʲ = Bʲ` queda `Bʲ·(a_{Kj+K-1}·2^{K-1} + … + a_{Kj})`. El paréntesis es un número entre 0 y `2ᴷ − 1 = B − 1`, o sea exactamente un dígito de la base B, y el factor `Bʲ` es el peso de la posición `j` en base B. Cada grupo de K bits es entonces un dígito de base `2ᴷ`, sin cuentas intermedias. Para base 8 es `K = 3` y para base 16 es `K = 4` (comprobado con Python para posiciones 0 a 5). Los grupos se arman **desde la coma hacia afuera**: así los pesos de cada grupo coinciden con los de la base grande, tanto en la parte entera (hacia la izquierda) como en la fraccionaria (hacia la derecha, con exponentes negativos). Y por eso un grupo incompleto se completa con ceros en el lado que no cambia el valor: a la izquierda de la parte entera y a la derecha de la fraccionaria. Esta demostración es una lectura (b) de la propiedad que las Notas enuncian sin demostrar.

> **Lo que dijo el docente — Clase 02 (2022), p006 `00:25:14`:** "Como 16 es potencia de 2 [...] agrupo de a cuatro dígitos a partir del menos significativo hacia la izquierda y voy traduciendo de a cuatro dígitos. ¿Por qué? Y bueno, porque justamente, fíjense, el 2 a la 4, esto es 16."

> **Lo que dijo el docente — Práctico 0, Ej. 4, OpenFING (2020), p004 `00:15:03`:** "cuando tengo la expresión en una determinada base y la base a la cual quiero convertir es un exponente de esa base, simplemente puedo agrupar los valores, los dígitos". Agrupa de a cuatro "porque 16 es 2 a la 4", también en la parte fraccionaria, para lo cual completa con ceros a la derecha de la coma: `1011,01₂ = 1011,0100₂` ("eso no afecta al valor del número").

> **Material no oficial — `2024_apuntes_completos_estudiante_luca_scaboni.pdf`, pág. 11 (PDF):** dice que 8 y 16 "tienen una profunda relación con la base 2" y que al agrupar se pueden agregar ceros a la izquierda en la parte entera y a la derecha en la parte fraccionaria. Su ejemplo: `11001010011.1111₂` a base 16 da `653.F₁₆` (grupos `0110 0101 0011 . 1111`), verificado con cálculo exacto. Es un resumen de estudiante, no es material oficial.

### 6.3 Base 8: grupos de 3 bits

> **Fuente:** `NOTAS` págs. 6–7; Clase 02 (2022) p007.

La regla se aplica igual que en hexadecimal con `K = 3`. **Binario a octal:** se divide en grupos de 3 bits **a partir del punto binario** y se asigna el dígito octal a cada grupo. **Octal a binario:** se convierte cada dígito octal a 3 bits, **sin olvidar los ceros a la izquierda**, porque cada dígito ocupa siempre 3 bits aunque el primero sea 0.

<div class="bloque">

> **Visual — código (cuentas):** agrupación de a 3 bits, de binario a octal. Reproduce el ejemplo de `NOTAS` pág. 6.

```text
Ejemplo de las Notas, pág. 6:  11001010011.111110011₂ a base 8

Parte entera (desde el punto hacia la izquierda):   011 | 001 | 010 | 011   →   3 1 2 3
Parte fraccionaria (desde el punto hacia la derecha): 111 | 110 | 011        →   7 6 3

La fuente escribe:  11001010011.111110011 = 3123.7630₈
Nota de verificación (cálculo con Python): da 3123.763₈.
```

</div>

> **Nota de verificación sobre la pág. 6 de las Notas.** Los bits de la fracción son `111 110 011`, solo tres grupos, que dan `763`. El `0` final de `7630` no cambia el valor (`3123,7630₈ = 3123,763₈ = 829427/512`, verificado). La fuente se transcribe sin modificar; el cero sobrante es inocuo, pero no corresponde a ningún grupo de bits.

<div class="bloque">

> **Visual — código (cuentas):** de octal a binario. Reproduce el ejemplo de `NOTAS` pág. 7.

```text
Ejemplo de las Notas, pág. 7:  732₈ a binario

  7₈ = 111b
  3₈ = 011b      ⇒   732₈ = 111011010b      (474 en decimal; verificado)
  2₈ = 010b
```

</div>

### 6.4 Base 16: grupos de 4 bits y Tabla 1

> **Fuente:** `NOTAS` pág. 7; Clase 02 (2022) p006–p007; Clase 02 (2014) p005–p006.

El equivalente hexadecimal de un binario se obtiene dividiendo en grupos de 4 bits, **rellenando con ceros a la izquierda en la parte entera y a la derecha en la parte fraccionaria**. Para pasar de hexadecimal a binario se hace al revés. Para que esto sea ágil hay que saber de memoria la tabla de 16 correspondencias entre cuatro bits y un dígito hexadecimal, que las clases piden aprender: las primeras ocho se pueden deducir contando en binario, y las otras ocho siguen con las letras `A` a `F`.

<div class="bloque">

> **Visual — tabla:** Tabla 1 de las Notas (pág. 7), binario ↔ hexadecimal. Es la tabla que las clases piden memorizar.

```text
0000 0     0100 4     1000 8     1100 C
0001 1     0101 5     1001 9     1101 D
0010 2     0110 6     1010 A     1110 E
0011 3     0111 7     1011 B     1111 F
```

</div>

> **Lo que dijo el docente — Clase 02 (2022), p006 `00:25:14`:** "Esa tablita es la otra tablita que ustedes se tienen que aprender de memoria. Tampoco es tan difícil, ¿no? Porque los primeros se pueden hasta sacar." Y la utilidad: "nosotros normalmente, cuando vamos a expresar números binarios, no usamos la base 2, sino que directamente los expresamos en base 16, porque es una forma equivalente y muy fácil de pasar de uno a otro que escribo mucho menos".

<div class="bloque">

> **Visual — diagrama de bloques:** agrupación de bits en el pasaje 2 ↔ 16. Reproduce el ejemplo de `NOTAS` pág. 7 (`1101101110000110.10100011 = DB86.A3h`); el dibujo de los grupos se armó acá a partir del texto de la fuente.

```text
Ejemplo de las Notas, pág. 7:   1101101110000110.10100011  =  DB86.A3h

Entera:       1101 | 1011 | 1000 | 0110   →   D  B  8  6
Fraccionaria: 1010 | 0011                  →   A  3

Inverso:   DB86.A3h  →  D=1101  B=1011  8=1000  6=0110 . A=1010  3=0011
                      =  1101101110000110.10100011b
```

</div>

**Ejemplos de las clases.** Estos ejemplos muestran los tres casos que aparecen al agrupar: el hexadecimal con un dígito inicial `1` que no necesita ceros a la izquierda, el pasaje inverso, y el grupo incompleto.

<div class="bloque">

> **Visual — tabla:** ejemplos de agrupación dichos en las clases, con su fuente.

| Ejemplo | Resultado | Fuente |
|---|---|---|
| `0x1A3` a binario (cada dígito a 4 bits; el `1` inicial no necesita ceros a la izquierda) | `0001 1010 0011` → `110100011`. La clase anota el binario con una `B` final. | Clase 02 (2022) p007 |
| `1101 0111 1110` a hexadecimal | `D7E` | Clase 02 (2022) p007 |
| Un grupo incompleto | Se rellena con ceros: "Siempre estamos asumiendo que podemos rellenar con cero para completar los cuatro dígitos binarios". | Clase 02 (2022) p007 |
| `1A2E₁₆` | Es un hexadecimal. Equivale a 6702 en decimal (verificado). | Clase 02 (2022) p006 |
| Dirección de 32 bits | 8 dígitos hexadecimales. | Clase 02 (2014) p005 |
| Ceros a la izquierda | En un sistema de numeración no son significativos; en representación de datos sí lo serán (módulo 03). | Clase 02 (2014) p006 |

</div>

> **Lo que dijo el docente — Clase 02 (2014), p006 `00:25:26`:** "los sistemas de numeración, los ceros a la izquierda, son no significativos": en un sistema de numeración todo cero a la izquierda del número se descarta. Pero "después vamos a ver que eso no es cierto cuando hablemos de representación de números": es "el primer problema conceptual que van a tener en esta materia" (módulo 03).

### 6.5 Expansión de dígitos de una base y su potencia (objetivo 2)

Las Notas desarrollan este método para dos casos: `8 = 2³` y `16 = 2⁴`. La demostración de la sección 6.2 no usa nada propio del 2, y vale para cualquier base `g` y su potencia `gᵏ`: cada grupo de K dígitos de base `g` es un dígito de base `gᵏ`. La formulación general **se pide como pregunta** en el Taller 0 ("Cambio de base" 4 a): "Proponga un método para convertir números de base b a base bᵏ y viceversa") y en Stallings 19.15. En el material:

- **Práctico 0, Ej. 4, OpenFING (2020) p004** (`00:15:03–00:20:05`): cuando la base destino es una potencia de la base origen, "simplemente puedo agrupar los dígitos". Se agrupa de a 4 porque 16 = 2⁴, también en la parte fraccionaria; para completar el grupo de 4 se agregan ceros a la derecha de la coma, lo que no cambia el valor (`1011,01₂ = 1011,0100₂`).
- La solución propia del Taller 0 "Cambio de base" 4 y de Stallings 19.15 está en el Anexo S (marcada **(c)**).

<div class="bloque">

> **⚑ Preguntado en:** Examen julio 2022 (22 de julio de 2022), Pregunta 4: base 64 (`64 = 2⁶`, grupos de 6 bits), pasar `z8B+Z` de base 64 a base 2 y `0x5ACFD` a base 64 — `solExAC202207.pdf`, pág. 1. No se repite la letra: está en la [Parte III, sec. III.4](#iii4-exámenes) y la respuesta oficial en el [Anexo S, sec. S.5](#s5-exámenes--a-oficial). La idea de esta sección (agrupar de a K dígitos) es lo que hace falta: con K = 6.

</div>

### 6.6 Notación de las constantes en C y en ensamblador

> **Fuente:** `PRES25` pág. 18 (= `PRES23` pág. 10); Clase 02 (2022) p006 (`00:25:14–00:30:13`); Bryant 2.1.1 (impresa 72).

Los lenguajes de programación permiten escribir constantes en distintas bases, y como el mismo texto `10` puede significar 10, 16, 8 o 2, hace falta un prefijo que diga la base. El curso adopta el de C para el hexadecimal (`0x`), y los demás prefijos de la diapositiva son parte de lo que conviene reconocer al leer código.

<div class="bloque">

> **Visual — tabla:** prefijos de C para constantes numéricas. Reproduce `PRES25` pág. 18.

| Base | Prefijo en C (`PRES25` pág. 18) | Ejemplo de la diapositiva |
|---|---|---|
| Hexadecimal | `0x` | `0x10` |
| Decimal | no requiere prefijo | `10000` |
| Octal | `0` | `020` |
| Binario | `0b` o `0B` | `0b10000` |

</div>

- La diapositiva dice que "los lenguajes de programación posibilitan definir constantes numéricas en distintas bases". Los ensambladores antiguos escribían el hexadecimal empezando con un dígito y terminando en `H` (por ejemplo `0FA5H`), y "más modernamente se adoptó la anotación que usa el lenguaje C": `0x`. **En el curso se usa la notación `0x`**, y "si no hay ninguna indicación, el número está representado en decimal" (Clase 02 (2022) p006 `00:25:14`).
- **Bryant 2.1.1 (impresa 72):** en C, las constantes que empiezan con `0x` o `0X` son hexadecimales; las letras A a F pueden ser mayúsculas o minúsculas (`0xFA1D37B`, `0xfa1d37b`).
- Cuidado con el prefijo `0` en C: según la diapositiva, `020` es octal, o sea `2·8 = 16` en decimal (cuenta propia). Un cero a la izquierda en una constante de C cambia la base.

### 6.7 Complemento de los libros

> **Del libro — Bryant 3e, sec. 2.1.1, pág. impresa 72–73 (PDF 65–66):** un byte va de `00000000₂` a `11111111₂`, es decir de 0 a 255. Hex a binario: se expande cada dígito, `0x173A4C = 0001 0111 0011 1010 0100 1100`. Binario a hex: se agrupa de a 4, y si no es múltiplo de 4 el **grupo con menos de 4 bits es el de más a la izquierda**: `1111001010110110110011 = 11 1100 1010 1101 1011 0011 = 3CADB3`. Truco: memorizar el valor decimal de A, C y F; B, D y E salen de ellos. Decimal a hexadecimal por divisiones entre 16 (impresa 73): `314156 = 0x4CB2C` (restos 12 (C), 2, 11 (B), 12 (C), 4); hexadecimal a decimal: `0x7AF = 7·16² + 10·16 + 15 = 1967`. Todo verificado.

> **Del libro — Stallings 8e, sec. 19.4, PDF 768–769 (impresa 19-6 y 19-7):** `110111100001 = 1101 1110 0001 = DE1₁₆`; `2C₁₆ = 2·16¹ + 12·16⁰ = 44`; Tabla 19.1. **La Tabla 19.1 impresa trae mal el binario de 31 y de 255; la fe de erratas de la 8.ª ed. (`Material_Curso/Bibliografia/COA-Errata/Errata-COA8e-0911.pdf`, pág. 1, entrada "19-7 T19.1") dice que 255 es `1111 1111` y 31 es `0001 1111`.** Si un libro contradice al curso, manda el curso; acá no hay contradicción, sino una errata (también 255 y 31 verificados).

## 7. Aritmética en base b

> **Fuente (aritmética en base b):** `NOTAS` pág. 3 (la menciona solo dentro del Caso A); Taller 0 pág. 1, "Aritmética de base b"; Bryant 2.1.1, Practice Problem 2.4 (letra en impresa 75, PDF 68; solución en impresa 180, PDF 173).

Sumar, restar o multiplicar en otra base se hace con el mismo algoritmo de la escuela: columna por columna, de derecha a izquierda, llevando lo que no entra. Lo único que cambia es el umbral. En decimal se lleva 1 cuando la suma de una columna llega a 10; en base `b` se lleva 1 cuando llega a `b`, y se escribe lo que sobra. En resta, el préstamo es de una unidad de la columna siguiente, que vale `b` en la columna actual (16 en hexadecimal, 10 en decimal). La razón es la misma que en 1.2: `b` unidades de una posición equivalen a una unidad de la posición siguiente. Por eso, para operar en una base distinta de la decimal se puede trabajar con una tabla de adición y otra de multiplicación de esa base, escritas en la misma base (Taller 0), o directamente con el valor decimal de cada dígito, como pide Bryant, sin pasar por el decimal del número completo.

**Lo que dicen las fuentes:**

- `NOTAS` pág. 3: el Caso A se hace "realizando las operaciones en la base b". Las Notas no tienen una sección propia de aritmética en base b ni ejercicios.
- **Taller 0 pág. 1:** "Las operaciones entre números de base b se llevan a cabo conforme con las tablas de adición y multiplicación correspondientes a dicha base." La consigna 1) pide construir esas tablas para la base 5 y la 2) pide sumar, multiplicar y dividir (hasta una cifra decimal) usando aritmética de base 5. Los objetivos del Taller incluyen "Trabajar en aritmética en una base distinta a la decimal", y la introducción propone trabajar "en otras bases sin pasar por la base decimal". La letra completa está en la Parte III; la solución, en el Anexo S.
- **Bryant Practice Problem 2.4:** pide resolver sumas y restas de hexadecimales "sin convertir a decimal ni a binario"; la pista del libro es adaptar los métodos de la suma y la resta decimales a base 16.

> **Del libro — Bryant 3e, sec. 2.1.1, Practice Problem 2.4, solución en pág. impresa 180 (PDF 173):** muestra cómo se lleva y cómo se toma prestado en hexadecimal. Se resume en la tabla siguiente.

<div class="bloque">

> **Visual — tabla:** acarreo y préstamo en hexadecimal, tal como los explica la solución de Bryant 2.4 (impresa 180). Las cuentas marcadas "(cuenta propia)" no las desarrolla el libro.

| Operación en hex | Qué se hace | Resultado |
|---|---|---|
| `C + 5` (dígito menos significativo de `0x605C + 0x5`) | `C` vale 12; `12 + 5 = 17 = 1·16 + 1`: se escribe 1 y **se lleva 1** | `0x6061` |
| `A − C` (de `0x60FA − 0x605C`) | A vale 10 y C vale 12: se **toma prestado 16** del segundo dígito (que era `F`, 15, y queda `E`, 14). Dígito menos significativo: `16 + 10 − 12 = 14 = E` (cuenta propia). Segundo dígito: `E − 5 = 9` (lo dice el libro). | `0x9E` |

</div>

El ejemplo completo con sus cuatro ítems está en la Parte II, sec. II.5.

## 8. Puente con el Laboratorio 1 (obligatorio.asm)

> **Fuente (Laboratorio 1):** `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm`, líneas 10, 13, 49, 58, 60, 147 y 148. **Cada línea se comparó con el archivo real el 2026-11-25** (texto copiado tal cual). La relación segmento × 16 viene de `Laboratorio1/Documentacion/CONCEPTOS_DE_8086.md` sec. 2 (documentación propia del proyecto, no del curso).

El laboratorio es el lugar donde se ven las bases en un programa real: las constantes del ensamblador están en hexadecimal porque son patrones de bits y direcciones, y escribirlas en decimal ocultaría su estructura. El archivo usa **las dos notaciones hexadecimales** de las Notas (pág. 3) y de la Clase 02 (2022) p006: el prefijo `0x` (línea 10) y el sufijo `h` (línea 13). Las líneas se muestran con el número de línea del archivo delante, tal como están en él; las líneas 49, 58, 147 y 148 conservan el comentario original del archivo; en las que no tenían comentario (10, 13 y 60) se agregó uno que explica la instrucción o la directiva, y esos comentarios empiezan con `<--`: los agrega este módulo y no están en el archivo. Las instrucciones no se tocaron.

<div class="bloque">

> **Visual — código:** siete líneas del archivo `obligatorio.asm` del Laboratorio 1 (MOAB). El texto de cada línea es el del archivo; los comentarios con `<--` son de este módulo.

```asm
10: VACIO equ 0x8000                 ; <-- define la constante VACIO = 0x8000 (hexadecimal con prefijo 0x)
13: #define ES 7000h                 ; <-- define el símbolo ES = 7000h (hexadecimal con sufijo h)
49: AREA_MEMORIA equ 4096; 4096 bytes de memoria (2048 palabras de 16 bits)
58:     mov ax, VACIO         ; Valor a inicializar en la memoria
60: 	mov cx, AREA_MEMORIA    ; <-- carga en cx la constante AREA_MEMORIA (4096, en decimal)
147:         mov CX, ES:[si]  ; Carga el valor en la dirección de memoria apuntada por ES:SI en CX
148:         cmp CX, VACIO  ; Compara si el valor es VACIO
```

</div>

<div class="bloque">

> **Visual — tabla:** conversión de las constantes del laboratorio con las herramientas de este módulo. Elaborada acá; cada conversión está verificada con Python.

| Constante | Conversión (este módulo) | Verificado |
|---|---|---|
| `VACIO equ 0x8000` (línea 10) | Dígitos `8 0 0 0` → con la Tabla 1, `1000 0000 0000 0000₂`. Como entero sin signo de 16 bits vale `8·16³ = 32768 = 2¹⁵`. | Sí |
| `AREA_MEMORIA equ 4096` (línea 49) | `4096 = 2¹²`. Bryant 2.1.1 (impresa 73): para `x = 2ⁿ` con `n = i + 4j` se escribe un dígito inicial (1, 2, 4 u 8 según `i`) seguido de `j` ceros hexadecimales. Acá `n = 12 = 0 + 4·3`, entonces `0x1000`. El comentario de la línea dice "2048 palabras de 16 bits" (4096 / 2). | Sí |
| `#define ES 7000h` (línea 13) | `7000h = 0111 0000 0000 0000₂`. Multiplicar por `10h` en hexadecimal agrega un cero a la derecha, igual que multiplicar por `10` en decimal agrega un cero (porque `10` es la base escrita en su propio sistema, sec. 1.2): `7000h × 10h = 70000h`. | Sí |

</div>

- **Lectura con signo de `0x8000`:** como entero de 16 bits en complemento a 2 no vale 32768. Se trata en el módulo 03 (`03_Representacion_interna_de_datos.md`). Acá solo importa que `0x8000` es un patrón de 16 bits con el bit más significativo en 1.
- **Segmento por 16:** `CONCEPTOS_DE_8086.md` (sec. 2) indica que `ES:0000h` corresponde a la dirección física `0x70000`. Eso pertenece al módulo 11 (`11_Arquitectura_Intel_x86.md`); este módulo solo aporta la cuenta en hexadecimal.
- **Para qué sirve en el programa:** la línea 58 carga `VACIO` en `ax` para inicializar la memoria del árbol (`mov ES:[di], ax` en la línea 63) y la línea 148 compara cada palabra leída con `VACIO`. Ambas citas son del archivo; el análisis del algoritmo no es de este módulo.

---

# PARTE II · CÓMO RESOLVER

**Índice de esta parte**

- [II.1 De base b a base 10: polinomio característico](#ii1-de-base-b-a-base-10-polinomio-característico)
- [II.2 De base 10 a base b: divisiones sucesivas](#ii2-de-base-10-a-base-b-divisiones-sucesivas)
- [II.3 Fracción a base b: multiplicaciones sucesivas, criterio de parada y período](#ii3-fracción-a-base-b-multiplicaciones-sucesivas-criterio-de-parada-y-período)
- [II.4 Agrupación de dígitos entre una base y su potencia (octal, hexadecimal y otras)](#ii4-agrupación-de-dígitos-entre-una-base-y-su-potencia-octal-hexadecimal-y-otras)
- [II.5 Aritmética en base b](#ii5-aritmética-en-base-b)
- [II.6 Bases posibles de una igualdad (Ej. 6) y sistema de ecuaciones en base 3 (Ej. 7)](#ii6-bases-posibles-de-una-igualdad-ej-6-y-sistema-de-ecuaciones-en-base-3-ej-7)
  - [Ej. 6: determinar las bases posibles](#ej-6-determinar-las-bases-posibles)
  - [Ej. 7: sistema de ecuaciones trabajando en base 3](#ej-7-sistema-de-ecuaciones-trabajando-en-base-3)
- [II.7 Errores frecuentes (solo los que aparecen en las fuentes)](#ii7-errores-frecuentes-solo-los-que-aparecen-en-las-fuentes)

> **Fuente (método):** cada método sale de cómo lo resuelven las Notas, las clases, las presentaciones de práctico y la solución de Bryant. Donde el material no trae solución oficial, se dice y la resolución es **propia verificada (c)**.

## II.1 De base b a base 10: polinomio característico

> **Fuente (ejemplo resuelto, oficial):** `NOTAS` pág. 4 (`A2Fh = 2607`); `PRES25` págs. 10 y 12. Los ejercicios que se resuelven con este método son Ej. 2 y Ej. 3 del Práctico 0 (letra de `PRES25` pág. 19: Ej. 2 d) y 2 e); pág. 20: Ej. 3 a)); esas diapositivas traen solo la letra.

Este método es la definición del sistema posicional aplicada tal cual: cada dígito se multiplica por el peso de su posición y se suman los productos. Como la cuenta se hace en la aritmética de la base de destino, y para el destino decimal esa aritmética es la que se domina, es el método que conviene cuando se va de cualquier base a decimal. El único trabajo previo es traducir los símbolos con letras (`A` = 10, …, `F` = 15) y la base. Lo que más se falla es el exponente: la primera cifra a la izquierda de la coma lleva exponente 0, no 1. La explicación de fondo está en la sec. 3.1 de la Parte I.

**Pasos**

1. Escribir las posiciones de derecha a izquierda: la primera cifra a la izquierda de la coma es la posición 0; las cifras después de la coma tienen exponente −1, −2, … (`PRES25` pág. 12).
2. Pasar cada símbolo a decimal (`A = 10`, `B = 11`, …, `F = 15`) y la base también (`10₁₆ = 16₁₀`) (`NOTAS` pág. 4, `PRES25` pág. 10).
3. Multiplicar cada dígito por la potencia de la base de su posición y sumar, con aritmética decimal.

**Ejemplo resuelto: convertir `A2Fh` a decimal** (`NOTAS` pág. 4)

<div class="bloque">

> **Visual — código (cuentas):** evaluación de `A2Fh` con el Caso A. Reproduce `NOTAS` pág. 4.

```text
Posición:     2   1   0
Dígito:       A   2   F
Dígito (10):  10  2   15

A2Fh = 10·16² + 2·16¹ + 15·16⁰ = 10·256 + 2·16 + 15 = 2560 + 32 + 15 = 2607
```

</div>

**Con parte fraccionaria** (`NOTAS` pág. 3): `1011.11₂ = 1·2³ + 0·2² + 1·2¹ + 1·2⁰ + 1·2⁻¹ + 1·2⁻² = 8 + 2 + 1 + 0,5 + 0,25 = 11,75`.

> Verificado con cálculo exacto (`verif_01.txt`). La presentación `PRES25` pág. 12 muestra la posición de cada bit con `11001101₂ = 1·2⁷ + 1·2⁶ + 0·2⁵ + 0·2⁴ + 1·2³ + 1·2² + 0·2¹ + 1·2⁰`.

## II.2 De base 10 a base b: divisiones sucesivas

> **Fuente (ejemplo resuelto, oficial):** `NOTAS` págs. 4–5 (653 a binario y a base 5); `PRES25` pág. 11 (653 a base 5). Letra de práctico que usa el método: Ej. 1, Ej. 5 c) (con grupos, ver II.4), examen julio 2024, P3.

El método de las divisiones funciona porque cada resto es, exactamente, el dígito de la posición que se está construyendo: al escribir `N = b·N₁ + a₀`, el resto `a₀` es el dígito de peso `b⁰`, y las divisiones siguientes entregan los dígitos de pesos cada vez mayores. Por eso hay que leer los restos al revés: el primero que se obtiene es el de más a la derecha. La demostración está en la sec. 3.2 de la Parte I.

**Pasos**

1. Dividir N entre b. Anotar el resto (es `a₀`) y el cociente.
2. Dividir el cociente entre b. Anotar el resto (es `a₁`).
3. Repetir hasta que el cociente sea menor que b: el último cociente es el dígito más significativo (`PRES25` pág. 11: "cociente < b").
4. Leer los restos **de abajo hacia arriba**.
5. Control: evaluar el polinomio con el resultado (OF20 (2020) p004 lo sugiere como verificación del método).

**Ejemplo resuelto: convertir 653 a base 5** (`NOTAS` pág. 5, `PRES25` pág. 11)

<div class="bloque">

> **Visual — código (cuentas):** 653 a base 5 con restos y control por polinomio. Reproduce `NOTAS` pág. 5 y `PRES25` pág. 11; el control es propio.

```text
653 = 5·130 + 3        a₀ = 3
130 = 5·26  + 0        a₁ = 0
 26 = 5·5   + 1        a₂ = 1
  5 = 5·1   + 0        a₃ = 0
  1 < 5                a₄ = 1         ⇒   653 = 10103₅

Control:  1·5⁴ + 0·5³ + 1·5² + 0·5¹ + 3·5⁰ = 625 + 0 + 25 + 0 + 3 = 653
```

</div>

> Verificado con cálculo exacto. El mismo método para base 2 está resuelto en `NOTAS` pág. 4 (`653 = 1010001101₂`, sec. 3.2 de la Parte I).

## II.3 Fracción a base b: multiplicaciones sucesivas, criterio de parada y período

> **Fuente (ejemplo resuelto en video):** Práctico 0, Ej. 4 b), `16,16`, resuelto en OpenFING (2020): `2020_practico_00_ej04.md`, base 2 en p005–p008 (`00:20:06–00:40:12`) y base 16 en p008–p009 (`00:35:14–00:45:17`). Método: `NOTAS` pág. 6; criterios de parada: OF20 (2020) p003 y p007. La regla de exactitud (paso 5) es **propia**, verificada.

Para la parte fraccionaria el trabajo se invierte: se multiplica por la base de destino, y la parte entera del producto es el siguiente dígito, de izquierda a derecha. Como puede no terminar, el método incluye una regla de parada, y es la parte que más puntos se pierde en la práctica: hay que decidir cuándo parar y justificarlo (sec. 5 de la Parte I).

**Pasos**

1. Convertir la parte entera por separado (sec. 2 o potencias: `16 = 2⁴`).
2. Tomar la parte fraccionaria, multiplicarla por la **nueva base** y anotar como dígito la parte entera del producto.
3. Restar ese dígito (queda el residuo fraccionario) y repetir.
4. Parar con alguno de estos criterios (OF20 (2020) p007, sec. 5.2 de la Parte I): el producto da 0 (exacto); **un residuo ya visto reaparece** (hay período); la letra fija un máximo de cifras; o un número "razonable" de cifras.
5. **Para saber de antemano si es exacto (propio):** escribir la fracción irreducible `p/q`. Es finita en base b si y solo si todo factor primo de `q` divide a b. Ejemplo: `0,25 = 1/4` (q = 2²) es exacto en base 2 y en base 16; `0,16 = 4/25` (q = 5²) no lo es en ninguna de las dos. Verificado con `verif_01.py` para todo `p/q` con `q < 400` en bases 2 y 8.

<div class="bloque">

> **Visual — flujo:** criterio de parada de las multiplicaciones sucesivas. Dibujado acá a partir de OF20 (2020) p007 y de la regla del residuo repetido de p008–p009; no es una figura copiada.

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

</div>

**Ejemplo resuelto: Práctico 0, Ej. 4 b), `16,16` a base 2 y a base 16** (OpenFING (2020))

<div class="bloque">

> **Visual — código (cuentas):** multiplicaciones sucesivas de `0,16` en base 2 y en base 16. Transcribe el desarrollo del Práctico 0, Ej. 4 b), OpenFING (2020) p005–p009; los productos están verificados.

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

</div>

> **Verificado con cálculo exacto:** los 9 productos de base 2 son `0,32 0,64 1,28 0,56 1,12 0,24 0,48 0,96 1,92`; los 5 de base 16 son `2,56 8,96 15,36 5,76 12,16`. **Agregado propio:** en base 2, `0,16` también es periódico y el período (20 cifras, `00101000111101011100`) empieza en la primera cifra; el video paró antes de verlo. El Ej. 4 b) es "no exacto" en base 2 y en base 16.

## II.4 Agrupación de dígitos entre una base y su potencia (octal, hexadecimal y otras)

> **Fuente (ejemplo resuelto, oficial):** `NOTAS` pág. 7 (`DB86.A3h` en los dos sentidos) y pág. 6 (octal). Para otras potencias (base 9 ↔ base 3, base 4 ↔ base 16), solución propia (c) en el Anexo S.

Agrupar dígitos funciona porque cada grupo de `k` dígitos de la base chica es, por construcción, un dígito de la base `bᵏ` (demostración en la sec. 6.2 de la Parte I). No hay cuentas: es una traducción de a bloques, y por eso lo único que se puede hacer mal es armar los grupos desde el lado equivocado o perder los ceros de relleno.

**Pasos, base chica → base grande (k = 3 para octal, k = 4 para hexadecimal)**

1. Separar en grupos de k dígitos **a partir de la coma**: hacia la izquierda en la parte entera, hacia la derecha en la parte fraccionaria.
2. Completar el grupo incompleto con ceros: a la izquierda en la parte entera, a la derecha en la parte fraccionaria (`NOTAS` pág. 7).
3. Reemplazar cada grupo por su dígito (Tabla 1, sec. 6.4 de la Parte I).

**Pasos, base grande → base chica:** reemplazar cada dígito por sus k dígitos, **conservando los ceros a la izquierda de cada grupo** (`NOTAS` pág. 7: "Es importante notar los ceros a la izquierda en este proceso").

<div class="bloque">

> **Visual — diagrama de bloques:** agrupación de bits en los dos sentidos (2 ↔ 16). Reproduce el ejemplo de `NOTAS` pág. 7.

```text
EJEMPLO (NOTAS pág. 7)           1101101110000110.10100011  →  hexadecimal

    1101 1011 1000 0110 . 1010 0011                           (grupos de 4)
      D    B    8    6   .   A    3        ⇒   DB86.A3h

INVERSO:   DB86.A3h   →   D=1101  B=1011  8=1000  6=0110 . A=1010  3=0011
                      ⇒   1101101110000110.10100011b
```

</div>

> Verificado con cálculo exacto en los dos sentidos. Otros ejemplos con relleno: `1101 0111 1110 → D7E` (Clase 02 (2022) p007) y `1111001010110110110011 → 3CADB3` con el grupo incompleto `11` a la izquierda (Bryant 2.1.1, impresa 72–73).

## II.5 Aritmética en base b

> **Fuente (ejemplo resuelto, solución del libro):** Bryant & O'Hallaron, Practice Problem 2.4: letra en impresa 75 (PDF 68); solución en impresa 180 (PDF 173) (`Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf`). Para base 5 con tablas: Taller 0 pág. 1 (letra) y Anexo S (solución propia).

La aritmética en otra base repite el algoritmo de la escuela con otro umbral: se lleva cuando la columna llega a la base, y se pide prestada una base cuando la columna de arriba es menor. En hexadecimal conviene pensar cada dígito por su valor decimal y volver a escribir el resultado con el dígito hexadecimal que corresponde (sec. 7 de la Parte I).

**Pasos**

1. Sumar o restar dígito a dígito desde la derecha, con el valor de cada dígito en decimal.
2. En una suma: si el resultado llega a la base, se escribe el resto y **se lleva** el cociente al dígito siguiente.
3. En una resta: si el dígito de arriba es menor, **se toma prestada una base** (16 en hexadecimal) del dígito siguiente.
4. El resultado se escribe en la misma base, sin pasar por decimal ni por binario (Taller 0, objetivo "sin pasar por la base decimal"; Bryant 2.4, letra).

**Ejemplo resuelto: Bryant, Practice Problem 2.4** (letra de la Parte III; solución del libro, impresa 180)

<div class="bloque">

> **Visual — código (cuentas):** los cuatro ítems de Bryant 2.4 con el desarrollo de la solución del libro (impresa 180).

```text
A.  0x605C + 0x5  = 0x6061     C (12) + 5 = 17 = 1 con acarreo 1.
B.  0x605C − 0x20 = 0x603C     En el segundo dígito, 5 − 2 = 3, sin préstamo del tercero.
C.  0x605C + 32   = 0x607C     32 en decimal (2⁵) es 0x20 en hexadecimal.
D.  0x60FA − 0x605C = 0x9E     C (12) no cabe en A (10): se toma prestado 16 del segundo
                               dígito (F, 15, queda E, 14); en el segundo dígito, E − 5 = 9.
```

</div>

> Verificado con cálculo exacto: `0x605C + 0x5 = 0x6061`, `0x605C − 0x20 = 0x603C`, `0x605C + 32 = 0x607C`, `0x60FA − 0x605C = 0x9E`.

## II.6 Bases posibles de una igualdad (Ej. 6) y sistema de ecuaciones en base 3 (Ej. 7)

> **Fuente (método) y aviso:** el material **no trae solución oficial** del Ej. 6 ni del Ej. 7 (`P26` pág. 2; en `PRES25` pág. 21 aparece solo la letra del Ej. 7). El método se arma del polinomio característico de las Notas (`NOTAS` págs. 2–3: "N = aₙbⁿ + … + a₀b⁰" con `b > aᵢ ≥ 0`) y lo que sigue es **resolución propia verificada (c)**, no oficial.

Los ejercicios 6 y 7 no tienen método oficial: se resuelven con el polinomio característico tratando la base desconocida como una incógnita (Ej. 6) o pasando los coeficientes a decimal y volviendo a la base pedida (Ej. 7). Lo que se agrega acá es resolución propia verificada (c).

### Ej. 6: determinar las bases posibles

**Pasos**

1. Cada número es un polinomio en la base desconocida b: `1234 = 1·b³ + 2·b² + 3·b + 4`; `13 = 1·b + 3`.
2. **Restricción de dígitos:** b tiene que ser mayor que el dígito más grande de toda la igualdad (`NOTAS` pág. 2).
3. Igualar los dos lados como polinomios y despejar b.
4. Quedarse con las soluciones que cumplan el paso 2 y que estén entre las bases que admite la letra (8, 10 o 16).
5. Comprobar convirtiendo a decimal cada número con la base hallada.

**Ejemplo (c): Ej. 6 b), `41 / 3 = 13`**

<div class="bloque">

> **Visual — código (cuentas):** resolución propia (c) del Ej. 6 b).

```text
Dígitos usados: 4, 1, 3        ⇒   b > 4
41ᵦ = 4b + 1      13ᵦ = b + 3      3 vale 3 en cualquier base

(4b + 1) / 3 = b + 3   ⇒   4b + 1 = 3b + 9   ⇒   b = 8

Comprobación: 41₈ = 33 ; 33 / 3 = 11 ; 13₈ = 8 + 3 = 11   ✔   y 8 está entre {8, 10, 16}.
```

</div>

> Verificado con cálculo exacto: en base 8 vale; en base 10 y en base 16 no. Las respuestas de los ocho ítems están en el Anexo S.

### Ej. 7: sistema de ecuaciones trabajando en base 3

**Pasos**

1. Pasar los coeficientes a decimal para resolver con comodidad (`NOTAS` pág. 5 admite pasar por base 10 cuando ninguna base es 10).
2. Resolver el sistema lineal.
3. Pasar las soluciones a base 3.
4. **Comprobar operando en base 3**, que es lo que pide la letra ("trabajando en base 3").

<div class="bloque">

> **Visual — código (cuentas):** resolución propia (c) del Ej. 7.

```text
12₃ = 5   2₃ = 2   200,2₃ = 18 + 2/3 = 56/3   20₃ = 6   10₃ = 3

{ 5·x = 2·y + 56/3          Se despeja y de la segunda: y = (2x − 6)/3.
{ 2·x − 6 = 3·y             Se reemplaza en la primera: 15x = 4x − 12 + 56   ⇒   11x = 44.

x = 4 = 11₃          y = 2/3 = 0,2₃

Comprobación en base 3:   12₃·11₃ = 202₃ ;  2₃·0,2₃ = 1,1₃ ;  200,2₃ + 1,1₃ = 202₃     ✔
                          2₃·11₃ − 20₃ = 22₃ − 20₃ = 2₃ ;  10₃·0,2₃ = 2₃                ✔
```

</div>

> Verificado con cálculo exacto (`verif_01.txt`, sección "Práctico 0 Ej. 7"). La letra completa del Ej. 7 está en la Parte III.

## II.7 Errores frecuentes (solo los que aparecen en las fuentes)

<div class="bloque">

> **Visual — tabla:** errores frecuentes, cada uno con la fuente que lo dice.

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

</div>

---

# PARTE III · EJERCICIOS PARA HACER

**Índice de esta parte**

- [III.1 Preguntas teóricas](#iii1-preguntas-teóricas)
- [III.2 Práctico 0 (2026), ejercicios 1 a 8](#iii2-práctico-0-2026-ejercicios-1-a-8)
- [III.3 Taller 0 (completo)](#iii3-taller-0-completo)
- [III.4 Exámenes](#iii4-exámenes)
- [III.5 Libros (selección)](#iii5-libros-selección)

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

<div class="bloque">

> **Visual — tabla:** letra del Ej. 1 del Práctico 0 (2026), pág. 1 (`P26`), en dos columnas de ítems.

| | |
|---|---|
| a) 64₁₀ a base 2 | g) 90₁₀ a base 16 |
| b) 63₁₀ a base 2 | h) 65535₁₀ a base 16 |
| c) 56₁₀ a base 16 | i) 101₁₆ a base 2 |
| d) 722₁₀ a base 16 | j) CAFE₁₆ a base 2 |
| e) 90₁₀ a base 2 | k) 10000₂ a base 16 |
| f) 1011₂ a base 16 | |

</div>

**Ejercicio 2 ★** — Convertir a base 10 los siguientes números:

<div class="bloque">

> **Visual — tabla:** letra del Ej. 2 del Práctico 0 (2026), pág. 1 (`P26`), en dos columnas de ítems.

| | |
|---|---|
| a) 101001₂ | d) DB₁₆ |
| b) 29₁₆ | e) 111110₂ |
| c) 1000000₂ | f) BEFA₁₆ |

</div>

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

<div class="bloque">

> **Visual — código:** sistema de ecuaciones de la letra del Ej. 7 (`P26` pág. 2).

```text
{ 12·x = 2·y + 200,2
{ 2·x − 20 = 10·y
```

</div>

**Ejercicio 8 ★★ (contenido complementario)** — La base 64 se suele utilizar para imprimir contenido binario, ya que todos los símbolos que representan dígitos son caracteres imprimibles. Para realizar la conversión, se utiliza la siguiente tabla:

<div class="bloque">

> **Visual — tabla:** tabla de símbolos de la base 64, copiada de la letra del Ej. 8 (`P26` pág. 2; igual en `EX22` pág. 1).

| Decimal | Base 64 | Decimal | Base 64 | Decimal | Base 64 | Decimal | Base 64 |
|---|---|---|---|---|---|---|---|
| 0 | A | 26 | a | 52 | 0 | 62 | + |
| 1 | B | 27 | b | 53 | 1 | 63 | / |
| 2 | C | 28 | c | 54 | 2 | | |
| .. | .. | .. | .. | .. | .. | | |
| 24 | Y | 50 | y | 60 | 8 | | |
| 25 | Z | 51 | z | 61 | 9 | | |

</div>

- a) Convierta el número z8B+Z de base 64 a base 2
- b) Convierta el número 0x5ACFD de base 16 a base 64

> **Ej. 8 = examen julio 2022, Pregunta 4:** mismos ítems, mismos números y la misma tabla; cambia la frase de introducción y el examen no lleva "(contenido complementario)". Ver III.4.

## III.3 Taller 0 (completo)

> **Origen:** `Taller0.pdf` (págs. 1–2) en `Temario/01_Sistemas_de_Numeracion/`. El PDF no trae año en el texto; el repositorio lo ubica en el temario 2026. No tiene solución. Se copia la letra tal cual, con sus errores de tipeo (`solucion a el`, `alpicacion`). Los ítems se nombran "Aritmética 1)…" y "Cambio de base 1)…" porque el Taller numera de nuevo en cada bloque.

**Aritmética de base b** (pág. 1). Las operaciones entre números de base b se llevan a cabo conforme con las tablas de adición y multiplicación correspondientes a dicha base.

**Aritmética 1)** Construir las tablas de adición y multiplicación para la base 5.

<div class="bloque">

> **Visual — tabla:** tablas de adición y multiplicación de base 5, vacías, tal como están en la letra del Taller 0 pág. 1.

```text
+ | 0 1 2 3 4        × | 0 1 2 3 4
--+----------        --+----------
0 |                  0 |
1 |                  1 |
2 |                  2 |
3 |                  3 |
4 |                  4 |
```

</div>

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

**Índice de esta parte**

- [S.1 Preguntas teóricas](#s1-preguntas-teóricas)
  - [Práctico 0 (2026), pregunta a): base 2 a base 10 — (c) propia verificada, apoyada en `NOTAS` pág. 3](#práctico-0-2026-pregunta-a-base-2-a-base-10--c-propia-verificada-apoyada-en-notas-pág-3)
  - [Práctico 0 (2026), pregunta b): qué procedimiento puede no terminar — (c) propia verificada, apoyada en `NOTAS` pág. 6, `PRES25` pág. 17 y OF20 (2020) p007](#práctico-0-2026-pregunta-b-qué-procedimiento-puede-no-terminar--c-propia-verificada-apoyada-en-notas-pág-6-pres25-pág-17-y-of20-2020-p007)
  - [Práctico 0 (2026), pregunta c): infinito en base 2, ¿infinito en base 8? — (c) propia verificada, apoyada en `NOTAS` pág. 6–7](#práctico-0-2026-pregunta-c-infinito-en-base-2-infinito-en-base-8--c-propia-verificada-apoyada-en-notas-pág-67)
  - [Examen julio 2024, Pregunta 3 — (a) oficial, `EX24` = `solExAC202407.pdf`, pág. 4 de 8 ("Respuesta Pregunta 3")](#examen-julio-2024-pregunta-3--a-oficial-ex24--solexac202407pdf-pág-4-de-8-respuesta-pregunta-3)
- [S.2 Práctico 0 (2026), Ej. 1 a 3](#s2-práctico-0-2026-ej-1-a-3)
- [S.3 Práctico 0 (2026), Ej. 4 (en OpenFing) — (b) OpenFING, con verificación](#s3-práctico-0-2026-ej-4-en-openfing--b-openfing-con-verificación)
- [S.4 Práctico 0 (2026), Ej. 5 a 8](#s4-práctico-0-2026-ej-5-a-8)
  - [Ej. 5 — (c) propia verificada](#ej-5--c-propia-verificada)
  - [Ej. 6 — (c) propia verificada (no hay solución oficial; método de Parte II, sec. II.6)](#ej-6--c-propia-verificada-no-hay-solución-oficial-método-de-parte-ii-sec-ii6)
  - [Ej. 7 — (c) propia verificada (`PRES25` pág. 21 muestra solo la letra)](#ej-7--c-propia-verificada-pres25-pág-21-muestra-solo-la-letra)
  - [Ej. 8 — (a) oficial (examen julio 2022, Pregunta 4: ver S.5)](#ej-8--a-oficial-examen-julio-2022-pregunta-4-ver-s5)
- [S.5 Exámenes — (a) oficial](#s5-exámenes--a-oficial)
  - [Examen julio 2022, Pregunta 4 — `EX22` = `solExAC202207.pdf`, "Respuesta Pregunta 4", pág. 6 de 10](#examen-julio-2022-pregunta-4--ex22--solexac202207pdf-respuesta-pregunta-4-pág-6-de-10)
  - [Examen julio 2024, Pregunta 3 — `EX24`, pág. 4 de 8](#examen-julio-2024-pregunta-3--ex24-pág-4-de-8)
- [S.6 Taller 0 — (c) propia verificada (el Taller no trae solución)](#s6-taller-0--c-propia-verificada-el-taller-no-trae-solución)
  - [Aritmética de base b](#aritmética-de-base-b)
  - [Cambio de base 1) — base 2 a base 10 por los dos métodos](#cambio-de-base-1--base-2-a-base-10-por-los-dos-métodos)
  - [Cambio de base 2) — `0,63` a binario](#cambio-de-base-2--063-a-binario)
  - [Cambio de base 3) — `0,333…₁₀` a base 3](#cambio-de-base-3--0333₁₀-a-base-3)
  - [Cambio de base 4)](#cambio-de-base-4)
- [S.7 Libros](#s7-libros)
  - [Mano, Cap. 3, Problems 3-1 a 3-6 — (c) propia verificada (el PDF trae los problemas sin solución)](#mano-cap-3-problems-3-1-a-3-6--c-propia-verificada-el-pdf-trae-los-problemas-sin-solución)
  - [Stallings, Cap. 19 — (c) propia verificada (el PDF solo trae los enunciados, PDF 770)](#stallings-cap-19--c-propia-verificada-el-pdf-solo-trae-los-enunciados-pdf-770)
  - [Bryant, Practice Problem 2.1 — C y D (a) solución del libro; A y B (c) propia, verificada, con advertencias](#bryant-practice-problem-21--c-y-d-a-solución-del-libro-a-y-b-c-propia-verificada-con-advertencias)
  - [Bryant, Practice Problem 2.4 — (a) solución del libro](#bryant-practice-problem-24--a-solución-del-libro)

> **Cómo leer este anexo.** Cada entrada lleva su tipo de solución: **(a) oficial**, **(b) OpenFING**, **(c) propia verificada**. Las **(c)** terminan con "Verificado con cálculo exacto" (script `verif_01.py`, `fractions.Fraction`; el período de las fracciones se detectó con el residuo). El material de estudiantes (`Practicos_Resueltos_Estudiantes/Practico_00/Ejercicios Resueltos.pdf`) **no se usó**: son 7 páginas escaneadas, sin texto, de lectura poco confiable. Una nota (d) solo se agregaría si coincidiera con la verificación (ver "Faltantes").

> **Aviso sobre las presentaciones de práctico.** `PRES25` (págs. 19–22) y `PRES23` (págs. 11–12) son material oficial del curso, pero esas diapositivas muestran **solo la letra** de los ítems que se hacen en clase (Ej. 1 b), 2 d), 2 e), 3 a), 4 a), 4 b), 5 a) y 7), sin desarrollo ni resultado. Por eso ningún ítem del práctico es "(a) oficial": las soluciones de esos ítems son **(c)**, o **(b)** en el caso del Ej. 4. Las págs. 9–15 de `PRES25` (parte de teoría) sí traen ejemplos resueltos (A2Fh, 653, 0,213₈, 653.61); están usados en las Partes I y II.

## S.1 Preguntas teóricas

### Práctico 0 (2026), pregunta a): base 2 a base 10 — **(c) propia verificada**, apoyada en `NOTAS` pág. 3

Se usa el **procedimiento 1** (aritmética de la base b, el destino, que acá es 10), es decir el polinomio característico evaluado con aritmética decimal. Justificación: las Notas dicen que el Caso A (aritmética de la base b) es "muy útil para pasar de cualquier base a la base 10". Con el procedimiento 2 habría que dividir entre `10₁₀ = 1010₂` haciendo las cuentas en binario: se puede (el Taller 0, "Cambio de base" 1 a), lo hace) pero es más largo. Ejemplo: `101011₂ = 32 + 8 + 2 + 1 = 43` por los dos procedimientos.

> Verificado con cálculo exacto: `101011₂ = 43`; con el procedimiento 2, `101011₂ ÷ 1010₂ = 100₂` resto `11₂` (3) y `100₂ ÷ 1010₂ = 0` resto `100₂` (4), o sea `43`.

### Práctico 0 (2026), pregunta b): qué procedimiento puede no terminar — **(c) propia verificada**, apoyada en `NOTAS` pág. 6, `PRES25` pág. 17 y OF20 (2020) p007

- **Puede no terminar:** la conversión de la parte fraccionaria por **multiplicaciones sucesivas** (Caso B de fraccionarios). Las Notas lo dicen: "puede ocurrir que el proceso no termine".
- **Siempre termina:** la conversión de la parte entera por divisiones sucesivas, porque el cociente baja hasta ser menor que la base (`NOTAS` pág. 4).
- **Observación propia:** el polinomio (Caso A) de una fracción es una suma finita, pero puede dar un resultado con infinitas cifras en la base de destino. Ejemplo del Taller 0: `0,1₃ = 1/3` es finito en base 3 y periódico en base 10 (`0,333…`).
- **Criterios de finalización** (`PRES25` pág. 17; OF20 (2020) p007): el producto da 0 (exacto); se detecta el período; se alcanza un número definido de cifras (precisión, o lo que fije la letra); se alcanza un máximo de iteraciones.

> Verificado con cálculo exacto: `0,16` y `0,63` son periódicos en base 2; `1/3` es `0,1₃`.

### Práctico 0 (2026), pregunta c): infinito en base 2, ¿infinito en base 8? — **(c) propia verificada**, apoyada en `NOTAS` pág. 6–7

**Sí, ocurre lo mismo.** Como `8 = 2³`, cada dígito octal equivale a 3 bits y viceversa (`NOTAS` págs. 6–7). Si N tuviera un desarrollo finito en base 8, reemplazando cada dígito octal por sus 3 bits se obtendría un desarrollo finito en base 2, lo que contradice la hipótesis. Entonces N también necesita infinitos dígitos en base 8. (El razonamiento vale en los dos sentidos: finito en base 2 si y solo si finito en base 8.)

> Verificado con cálculo exacto: para toda fracción `p/q` con `q < 400`, es finita en base 2 si y solo si lo es en base 8. Ejemplo: `0,16` tiene período de 20 cifras en base 2 y de 20 cifras (`12172702436560507534`) en base 8.

### Examen julio 2024, Pregunta 3 — **(a) oficial**, `EX24` = `solExAC202407.pdf`, pág. 4 de 8 ("Respuesta Pregunta 3")

- **a)** "El algoritmo visto en el curso para convertir un número entero de una base b a una base B utilizando la aritmética de la base B es la evaluación del polinomio característico. Partiendo del número a representar en base b: `aₙ…a₁a₀₍b = aₙbⁿ + …. + a₁·b¹ + a₀·b⁰`. Luego, se evalúa el polinomio utilizando la aritmética de la base B."
- **b)** `152₆ = 1·6² + 5·6¹ + 2·6⁰ = 36 + 30 + 2 = 68₁₀`.

> Comentario (interpretación (b)): en este examen b es el origen y B el destino; la aritmética de B es la del destino, que es el Caso A de las Notas. Verificado con cálculo exacto: `152₆ = 68`, y `68` en base 6 es `152`.

## S.2 Práctico 0 (2026), Ej. 1 a 3

> Tipo: **(c) propia verificada** en todos los ítems. `PRES25` pág. 19 y `PRES23` pág. 11 muestran solo la letra de 1 b), 2 d) y 2 e). Verificado con cálculo exacto.

**Ej. 1**

<div class="bloque">

> **Visual — tabla:** letra del Ej. 1 del Práctico 0 (2026), pág. 1 (`P26`), en dos columnas de ítems.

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

</div>

**Ej. 2**

<div class="bloque">

> **Visual — tabla:** letra del Ej. 2 del Práctico 0 (2026), pág. 1 (`P26`), en dos columnas de ítems.

| Ítem | Resultado | Cómo |
|---|---|---|
| a) 101001₂ | `41` | `32 + 8 + 1` |
| b) 29₁₆ | `41` | `2·16 + 9` |
| c) 1000000₂ | `64` | `2⁶` |
| d) DB₁₆ | `219` | `13·16 + 11 = 208 + 11` |
| e) 111110₂ | `62` | `32+16+8+4+2` |
| f) BEFA₁₆ | `48890` | `11·4096 + 14·256 + 15·16 + 10` |

</div>

**Ej. 3**

<div class="bloque">

> **Visual — tabla:** resultados del Ej. 3, resolución propia (c).

| Ítem | Resultado | Cómo |
|---|---|---|
| a) 1001,11₂ | `9,75` (`39/4`) | `8 + 1 + 1/2 + 1/4` |
| b) A7,A7₁₆ | `167,65234375` (`42919/256`) | `167 + 167/256` |
| c) A7,B8₁₃ | `23304/169 ≈ 137,8935` | `10·13 + 7 = 137`; `11/13 + 8/169 = 151/169` |

</div>

## S.3 Práctico 0 (2026), Ej. 4 (en OpenFing) — **(b) OpenFING**, con verificación

> **Fuente:** Práctico 0, Ej. 4, OpenFING (2020): `Material_Curso/OpenFING/Practico_2020/2020_practico_00_ej04.md` (id `T01_2020_practico_00_ej04`, duración `00:57:19`). Los bloques son de 5 minutos. En el video el docente anuncia "Práctico 0, ejercicio 4" (numeración del curso 2020); `README_ejercicios.md` de esa carpeta lo identifica con el Ej. 4 de las letras 2023 y 2026. **La transcripción automática tiene errores de números** (por ejemplo, al empezar dice "10.25" donde es 11,25); por eso cada resultado se verificó con Python y lo que sigue es el resultado verificado.

<div class="bloque">

> **Visual — tabla:** resultados del Ej. 4 con su ubicación en el video, solución (b) de OpenFING (2020) verificada.

| Ítem | Base 2 | Base 16 | ¿Exacto? | Video (OpenFING 2020) |
|---|---|---|---|---|
| a) 11,25 | `1011,01₂` | `B,4₁₆` | Sí, en las dos | p001–p005 (`00:00:01–00:25:07`): método de la parte entera y fraccionaria en p002–p003; base 16 por agrupación de a 4 en p004–p005 |
| b) 16,16 | `10000,001010001…₂` (9 cifras); período de 20 cifras desde la primera: `10000,‾00101000111101011100‾₂` | `10,28F5C̄₁₆` (período `28F5C`) | **No**, en ninguna | p005–p009 (`00:20:06–00:45:17`): base 2 hasta p008 (`00:35:14–00:40:12`); base 16 en p008–p009 |
| c) 0,0001 | `0,0000000000000110…₂` (13 ceros, `11`, `0`, sigue) | `0,00068…₁₆` (5 cifras) | **No**, en ninguna | p009–p011 (`00:40:14–00:55:24`): base 2 en p009–p010; base 16 en p010–p011 |
| d) -10,25 | `-1010,01₂` | `-A,4₁₆` | Sí, en las dos | p011–p012 (`00:50:20–00:57:19`) |

</div>

**Desarrollo resumido por ítem**

- **a)** Parte entera: `11 = 2·5 + 1`, `5 = 2·2 + 1`, `2 = 2·1 + 0`, `1 = 2·0 + 1` → `1011`. Fracción: `0,25·2 = 0,50` (0); `0,50·2 = 1,00` (1) y se llega a 0 → `0,01`; `0,01₂ = 1/4`. Resultado `1011,01₂`. Base 16: `1011,0100₂` (se rellena a la derecha) → `B,4`.
- **b)** Ver el desarrollo completo en la Parte II, sec. II.3. El docente paró base 2 en 9 cifras y base 16 al detectar que el residuo `0,16` reaparece. El período de base 2 (20 cifras) es verificación propia: el video no lo marca.
- **c)** Base 2: `0,0001·2` repetido da `0,0002`, `0,0004`, `0,0008`, `0,0016`, …, `0,8192`, y recién `0,8192·2 = 1,6384` da el primer 1 (cifra 14); `0,6384·2 = 1,2768` da el segundo; sigue `0`. El docente cortó en 16 cifras y dijo que no se detecta período. Base 16: `0,0001·16 = 0,0016`; `·16 = 0,0256`; `·16 = 0,4096`; `·16 = 6,5536` (primer dígito no nulo: 6); `0,5536·16 = 8,8576` (8) → `0,00068…`. Verificado: los productos son `0,0016 0,0256 0,4096 6,5536 8,8576`.
- **d)** `10 = 1010₂` (`8 + 2`) y `0,25 = 0,01₂`; el signo se escribe delante porque se trabaja con un sistema matemático (OF20 (2020) p011). Base 16: `10₁₀ = A₁₆`, `0,25₁₀ = 0,4₁₆`.

> **Verificado con cálculo exacto (`verif_01.txt`, sección "Práctico 0, Ej. 4").** Sobre exactitud (agregado propio): `11,25 = 45/4` y `10,25 = 41/4` tienen denominador `4 = 2²` → finitos en base 2 y 16. `16,16 = 404/25` y `0,0001 = 1/10⁴` tienen el factor 5 en el denominador → no finitos. Período de `0,0001`: en base 2, preperíodo 4 y período 500; en base 16, preperíodo 1 y período 125 (por eso no se detecta a mano). Esto explica la frase del docente "no se detecta una periodicidad en un número razonable de dígitos".

## S.4 Práctico 0 (2026), Ej. 5 a 8

### Ej. 5 — **(c) propia verificada**

<div class="bloque">

> **Visual — tabla:** resultados del Ej. 5, resolución propia (c).

| Ítem | Resultado | Cómo |
|---|---|---|
| a) 100110111011₂ a hexadecimal | `9BB₁₆` | grupos de 4: `1001 1011 1011` → 9 B B (`PRES25` pág. 19 trae solo la letra) |
| b) B2CD₁₆ a binario | `1011001011001101₂` | `1011 0010 1100 1101` |
| c) 38726₉ a base 3 | `1022210220₃` | `9 = 3²`: cada dígito base 9 son 2 dígitos base 3: `3=10, 8=22, 7=21, 2=02, 6=20` |
| d) 1101101001011₂ a octal | `15513₈` | grupos de 3 desde la derecha, con relleno: `001 101 101 001 011` → 1 5 5 1 3 |

</div>

> Verificado con cálculo exacto (cada resultado se reconvirtió al número original).

### Ej. 6 — **(c) propia verificada** (no hay solución oficial; método de Parte II, sec. II.6)

<div class="bloque">

> **Visual — tabla:** bases posibles de cada igualdad del Ej. 6, resolución propia (c).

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

</div>

> Verificado con cálculo exacto en todas las bases de 2 a 36: a) bases 7 a 36; b) solo 8; c) bases 4 a 36; d) solo 8; e) solo 16; f) solo 8; g) bases 8 a 36; h) solo 10. En e), con `b = 16`: `737,4₁₆ = 7389/4`, `2,4₁₆ = 9/4`, `335₁₆ = 821` y `(7389/4)/(9/4) = 821`.

### Ej. 7 — **(c) propia verificada** (`PRES25` pág. 21 muestra solo la letra)

`x = 11₃` (4 en decimal) e `y = 0,2₃` (2/3). Desarrollo en la Parte II, sec. II.6. Comprobación en base 3: `12₃·11₃ = 202₃` y `2₃·0,2₃ + 200,2₃ = 1,1₃ + 200,2₃ = 202₃`; `2₃·11₃ − 20₃ = 22₃ − 20₃ = 2₃` y `10₃·0,2₃ = 2₃`.

> Verificado con cálculo exacto: el sistema `5x − 2y = 56/3`, `2x − 3y = 6` tiene determinante −11 ≠ 0 (solución única).

### Ej. 8 — **(a) oficial** (examen julio 2022, Pregunta 4: ver S.5)

Mismos ítems; `z8B+Z` en base 2 es `110011 111100 000001 111110 011001`, y `0x5ACFD` en base 64 es `Baz9`.

## S.5 Exámenes — **(a) oficial**

### Examen julio 2022, Pregunta 4 — `EX22` = `solExAC202207.pdf`, "Respuesta Pregunta 4", pág. 6 de 10

<div class="bloque">

> **Visual — código (cuentas):** respuesta oficial del examen julio 2022, Pregunta 4 (`EX22` pág. 6).

```text
a)  110011 111100 000001 111110 011001
b)  0x5ACFD = 0101 1010 1100 1111 1101b = 01 011010 110011 111101b = Baz9 (base 64)
```

</div>

**Cómo se obtiene** (desarrollo propio, verificado, que explica la respuesta oficial):

- **a)** Valores según la tabla: `z = 51`, `8 = 60`, `B = 1`, `+ = 62`, `Z = 25`. Como `64 = 2⁶`, cada dígito base 64 son 6 bits: `51 = 110011`, `60 = 111100`, `1 = 000001`, `62 = 111110`, `25 = 011001`.
- **b)** `0x5ACFD` son 20 bits (`0101 1010 1100 1111 1101`). Se regrupa de a 6 desde la derecha, con el grupo incompleto a la izquierda: `01 | 011010 | 110011 | 111101` = `1, 26, 51, 61` = `B, a, z, 9`.

> Verificado con cálculo exacto: `((1·64 + 26)·64 + 51)·64 + 61 = 0x5ACFD`. Es la misma respuesta del Ej. 8 del Práctico 0 (2026).

### Examen julio 2024, Pregunta 3 — `EX24`, pág. 4 de 8

Respuesta oficial transcripta en S.1: a) evaluación del polinomio característico con aritmética de la base de destino; b) `152₆ = 68₁₀`.

## S.6 Taller 0 — **(c) propia verificada** (el Taller no trae solución)

### Aritmética de base b

**Aritmética 1)** Tablas de la base 5 (la letra pide completarlas):

<div class="bloque">

> **Visual — tabla:** tablas de adición y multiplicación de base 5 completas. Resolución propia (c) del Taller 0 "Aritmética" 1).

```text
+ | 0  1  2  3  4          × | 0  1  2  3  4
--+---------------         --+---------------
0 | 0  1  2  3  4          0 | 0  0  0  0  0
1 | 1  2  3  4  10         1 | 0  1  2  3  4
2 | 2  3  4  10 11         2 | 0  2  4  11 13
3 | 3  4  10 11 12         3 | 0  3  11 14 22
4 | 4  10 11 12 13         4 | 0  4  13 22 31
```

</div>

**Aritmética 2)**

<div class="bloque">

> **Visual — tabla:** resultados de Taller 0 "Aritmética" 2), resolución propia (c).

| Ítem | Resultado | Desarrollo |
|---|---|---|
| (a) 143₅ + 124₅ | `322₅` | `3+4 = 12₅` (2, lleva 1); `4+2+1 = 12₅` (2, lleva 1); `1+1+1 = 3` |
| (b) 343₅ × 124₅ | `110242₅` | Parciales: `343·4 = 3032`, `343·2 = 1241` (corrido un lugar), `343·1 = 343` (corrido dos lugares); la suma da `110242₅` |
| (c) 243₅ / 124₅ (una cifra decimal) | `1,4₅` | `243₅ = 1·124₅ + 114₅`; `114₅·10₅ = 1140₅` y `1140₅ / 124₅` da cifra 4 (la siguiente cifra sería 1, no cambia el truncamiento) |

</div>

> Verificado con cálculo exacto en decimal: `48 + 39 = 87 = 322₅`; `98 · 39 = 3822 = 110242₅`; `73/39 = 1,4134…₅`. Para el cociente, "hasta una cifra decimal" se tomó como truncamiento a una cifra.

### Cambio de base 1) — base 2 a base 10 por los dos métodos

<div class="bloque">

> **Visual — tabla:** Taller 0 "Cambio de base" 1), los dos métodos lado a lado, resolución propia (c).

| Ítem | Polinomio (aritmética decimal) | Divisiones / multiplicaciones (aritmética binaria, por `1010₂`) | Resultado |
|---|---|---|---|
| (a) 101011₂ | `32 + 8 + 2 + 1` | `101011 ÷ 1010 = 100` resto `11` (3); `100 ÷ 1010 = 0` resto `100` (4) → `43` | **43** |
| (b) 0,001₂ | `2⁻³ = 1/8` | `0,001·1010 = 1,01` (dígito 1); `0,01·1010 = 10,1` (2); `0,1·1010 = 101` (5) → `0,125` | **0,125** |
| (c) 101011,001₂ | `43 + 1/8` | suma de las dos partes | **43,125** (`345/8`) |

</div>

### Cambio de base 2) — `0,63` a binario

- **(a)** Multiplicaciones por 2: `0,63 → 1,26` (1); `0,26 → 0,52` (0); `0,52 → 1,04` (1); `0,04 → 0,08` (0); `0,08 → 0,16` (0); `0,16 → 0,32` (0); `0,32 → 0,64` (0); `0,64 → 1,28` (1); `0,28 → 0,56` (0); `0,56 → 1,12` (1); `0,12 → 0,24` (0); `0,24 → 0,48` (0). Primeras 12 cifras: `0,101000010100…₂`.
- **(b)** Problema: **no termina**. Es periódico: 2 cifras de preperíodo y período de 20 cifras (`0,10‾10000101000111101011‾₂`). Causa: `0,63 = 63/100` y `100 = 2²·5²`; el factor 5 impide un desarrollo finito en base 2.
- **(c)** Sin perder precisión: escribir el período (preperíodo, período y marca) o guardar la fracción `63/100`. *Con período 1000:* en principio es posible porque el período es finito, pero habría que guardar 1000 cifras más el preperíodo (razonamiento propio, sin cuenta numérica).
- **(d)** No hace falta precisión infinita: se fija una cantidad de bits `k` y se trunca (o se redondea). Es el criterio "alcanzar un número definido de decimales" de `PRES25` pág. 17.
- **(e)** Truncando a `k` bits:
  - **I) Cota superior:** los bits descartados suman a lo sumo `2⁻⁽ᵏ⁺¹⁾ + 2⁻⁽ᵏ⁺²⁾ + … = 2⁻ᵏ`, entonces `0 ≤ error < 2⁻ᵏ`.
  - **II) Error real:**

<div class="bloque">

> **Visual — tabla:** error de truncar `0,63` a k bits, Taller 0 "Cambio de base" 2) (e) II, resolución propia (c).

| k | Bits | Valor truncado | Error real (0,63 − truncado) | Cota 2⁻ᵏ |
|---:|---|---|---|---|
| 4 | `0,1010` | `5/8 = 0,625` | `1/200 = 0,005` | `0,0625` |
| 8 | `0,10100001` | `161/256 = 0,62890625` | `7/6400 = 0,00109375` | `0,00390625` |
| 12 | `0,101000010100` | `645/1024 = 0,6298828125` | `3/25600 = 0,0001171875` | `0,000244140625` |

</div>

### Cambio de base 3) — `0,333…₁₀` a base 3

- **(a)** `0,333… · 3 = 0,999… = 1`: parte entera 1 y resto 0, el proceso termina → **`0,1₃`** (= 1/3).
- **(b)** Es el caso inverso del 2): allá un número finito en base 10 (`0,63`) es periódico en base 2; acá un número periódico en base 10 (`1/3`, período 1) es finito en base 3. Si un número tiene desarrollo finito o infinito depende de la base.

### Cambio de base 4)

- **(a)** *Base b a base bᵏ:* se agrupan los dígitos de a k desde la coma (rellenando con ceros a la izquierda en la parte entera y a la derecha en la fraccionaria) y cada grupo, leído como número en base b, es un dígito de base bᵏ. *Base bᵏ a base b:* cada dígito se reemplaza por k dígitos de base b, con ceros a la izquierda. Es el método de octal y hexadecimal con `k = 3` y `k = 4` (`NOTAS` págs. 6–7).
- **(b)** `1233210₄` a base 16 (`16 = 4²`): grupos de 2 dígitos desde la derecha, `01 23 32 10` → `1`, `2·4+3 = 11 = B`, `3·4+2 = 14 = E`, `1·4+0 = 4` → **`1BE4₁₆`**.
- **(c)** `8765432₉` a base 3 (`9 = 3²`): `8=22, 7=21, 6=20, 5=12, 4=11, 3=10, 2=02` → **`22212012111002₃`**.

> Verificado con cálculo exacto (todos los ítems del Taller 0; ver `verif_01.txt`, secciones "Taller 0").

## S.7 Libros

### Mano, Cap. 3, Problems 3-1 a 3-6 — **(c) propia verificada** (el PDF trae los problemas sin solución)

<div class="bloque">

> **Visual — tabla:** resultados de Mano 3-1 a 3-6, resolución propia (c).

| Problema | Resultado | Cómo |
|---|---|---|
| 3-1 | `101110₂ = 46`; `1110101₂ = 117`; `110110100₂ = 436` | polinomio de potencias de 2 |
| 3-2 | `(12121)₃ = 151`; `(4310)₅ = 580`; `(50)₇ = 35`; `(198)₁₂ = 260` | p.ej. `4·5³ + 3·5² + 1·5 = 500 + 75 + 5` |
| 3-3 | `1231 = 10011001111₂`; `673 = 1010100001₂`; `1998 = 11111001110₂` | divisiones entre 2 |
| 3-4 | a) `7562 = 16612₈`; b) `1938 = 792₁₆`; c) `175 = 10101111₂` | divisiones entre 8, 16 y 2 |
| 3-5 | `F3A7C2 = 111100111010011111000010₂ = 74723702₈` | cada dígito hex a 4 bits; luego grupos de 3 bits |
| 3-6 | **radix `r = 13`** | En base r, `10 = r` y `31 = 3r + 1`. Para `x² − r·x + (3r+1) = 0` la suma de las raíces es `r` y el producto es `3r + 1`: `5 + 8 = 13` y `5·8 = 40 = 3·13 + 1` |

</div>

> Verificado con cálculo exacto. El PDF no trae las soluciones de Mano.

### Stallings, Cap. 19 — **(c) propia verificada** (el PDF solo trae los enunciados, PDF 770)

<div class="bloque">

> **Visual — tabla:** resultados de Stallings 19.1, 19.4, 19.12 y 19.15, resolución propia (c).

| Problema | Resultado |
|---|---|
| 19.1 | a) `12`; b) `3`; c) `28`; d) `60`; e) `42` |
| 19.4 | a) `34,75 = 100010,11₂`; b) `25,25 = 11001,01₂`; c) `27,1875 = 11011,0011₂`. Las tres son exactas (el denominador es una potencia de 2). |
| 19.12 | **Demostración.** Si un real tiene representación binaria finita con `k` dígitos tras el punto, es `x = m / 2ᵏ` con `m` entero. Entonces `x = m·5ᵏ / 10ᵏ`. El numerador `m·5ᵏ` es entero, de modo que `x` tiene a lo sumo `k` dígitos decimales tras la coma. (Ejemplo: `2⁻³ = 125/10³ = 0,125`.) |
| 19.15 | **Generalización:** para pasar de base g a base `gᵏ` se agrupan los dígitos de a k a partir del punto (completando con ceros) y cada grupo es un dígito de la base `gᵏ`; a la inversa, cada dígito de base `gᵏ` se expande a k dígitos de base g, con ceros a la izquierda. Ejemplos: `22₃ = 8₉` (k = 2); `11010₂ = 01 10 10 = 122₄` (k = 2) y `11010₂ = 011 010 = 32₈` (k = 3). Es lo mismo que octal y hexadecimal en las Notas (`k = 3` y `k = 4`). |

</div>

> Verificado con cálculo exacto (19.1, 19.4, 19.15; 19.12 además comprobado numéricamente para `1 ≤ k ≤ 11` y `1 ≤ m ≤ 39`). Las Fig. 19.1 y 19.2 del libro también se verificaron (sec. 3.2 y 4.3).

### Bryant, Practice Problem 2.1 — C y D **(a) solución del libro**; A y B **(c) propia, verificada**, con advertencias

Solución del libro: impresa 179 (PDF 172); letra en impresa 73 (PDF 66).

<div class="bloque">

> **Visual — tabla:** resultados de Bryant 2.1, con la fuente de cada ítem.

| Ítem | Resultado | Fuente / verificación |
|---|---|---|
| A. 0x25B9D2 a binario | `0010 0101 1011 1001 1101 0010` = `001001011011100111010010₂` | **(c) propia, verificada.** La solución del libro (impresa 179) imprime `0010 0101 1101 1001 1101 0010`, con el tercer grupo mal (`1101` en vez de `1011`, el dígito B). |
| B. `1010111001001001` a hexadecimal | **`AE49₁₆`** (`1010 1110 0100 1001`) | **(c) propia.** |
| C. 0xA8B3D a binario | `1010 1000 1011 0011 1101` = `10101000101100111101₂` | libro, impresa 179 |
| D. `1100100010110110010110` a hexadecimal | `11 0010 0010 1101 1001 0110` → `0x322D96` | libro, impresa 179 |

</div>

> **Advertencia sobre el ítem B.** La letra del libro (impresa 73) dice `1010111001001001`, pero la solución del libro (impresa 179) resuelve `1100 1001 0111 1011 = C97B`, que **no es el mismo número**. La respuesta del libro no sirve para controlar la letra; por eso B se resolvió acá (verificado: `AE49`). Los ítems C y D coinciden con el libro y con el cálculo exacto. El ítem A tiene una errata en la solución del libro (tercer grupo `1101` en vez de `1011`; ver FALTANTES), así que también se resolvió acá.

### Bryant, Practice Problem 2.4 — **(a) solución del libro**

Solución en impresa 180 (PDF 173): A. `0x6061`; B. `0x603C`; C. `0x607C`; D. `0x9E`. El desarrollo está en la Parte II, sec. II.5. Verificado con cálculo exacto.

---

# ANEXO A · SIGLAS Y VARIABLES

<div class="bloque">

> **Visual — tabla:** siglas y variables usadas en el documento.

| Sigla / variable | Significado | Dónde se usa |
|---|---|---|
| **bit** | *binary digit*: dígito binario (0 o 1) | `NOTAS` pág. 3 |
| **N**, **Ne**, **Nf** | Número, su parte entera y su parte fraccionaria | `NOTAS` págs. 2 y 5 |
| **b**, **B** | Bases (en las Notas, B es el origen y b el destino) | sec. 3 y 4 de la Parte I |
| **aᵢ**, **Aᵢ** | Dígito de la posición i en la base destino / en la base origen | `NOTAS` págs. 2–3 |
| **P(x)** | Polinomio auxiliar de la parte fraccionaria, con x = B⁻¹ | `NOTAS` pág. 5 |
| **byte** | Grupo de 8 bits | Clase 02 (2022) p003 |
| **K** | Kilo: `2¹⁰ = 1024` (el docente asocia la potencia a la "K") | OF20 (2020) p005 |
| **hex** | Hexadecimal (abreviatura coloquial) | Bryant |
| **0x**, **0**, **0b** | Prefijos de C: hexadecimal, octal y binario | `PRES25` pág. 18 |
| **ASM** | *assembly*, ensamblador (archivo `obligatorio.asm`) | sec. 8 de la Parte I |
| **ENIAC** | Nombre de una computadora histórica (decimal) | Clase 02 (2022) p002 |
| **MOAB** | Manejador y Ordenador de Árboles de Búsqueda (Laboratorio 1) | `CONTEXTO_DEL_PROYECTO.md` |
| **NOTAS, PRES25, PRES23, P26, P23, TALLER0, OF20, EX22, EX24, MANO, STALL, BRY** | Abreviaturas de archivos fuente, definidas con su ruta al comienzo del Anexo B | todo el módulo |

</div>

# ANEXO B · REGISTRO DE FUENTES

> Todas las rutas se comprobaron con `test -f` el 2026-11-25. `M/` = `Material_Curso/`. Material oficial del curso salvo donde se indica.

## B.1 Abreviaturas usadas en las citas

<div class="bloque">

> **Visual — tabla:** abreviaturas de archivos, con su ruta.

| Abreviatura | Ruta actual | Qué es |
|---|---|---|
| `NOTAS` | `M/Temario/01_Sistemas_de_Numeracion/Notas_01_Sistemas_de_Numeracion_2026_v4.6.pdf` (7 págs.) | Notas de Teórico 2026 v4.6 (bibliografía básica) |
| `PRES25` | `M/Temario/01_Sistemas_de_Numeracion/Presentacion-practico0_2025.pdf` (22 págs.) | Presentación de práctico 2025 |
| `PRES23` | `M/Material_Curso_Anterior/Presentaciones Práctico 2023-20261125/Presentacion-practico0-2023.pdf` (12 págs.) | Presentación de práctico 2023 |
| `P26` | `M/Temario/01_Sistemas_de_Numeracion/Practico0-2026.pdf` (2 págs.) | Práctico 0, curso 2026 |
| `P23` | `M/Prácticos 2023-20261125/Practico0-2023.pdf` | Práctico 0, curso 2023 |
| `TALLER0` | `M/Temario/01_Sistemas_de_Numeracion/Taller0.pdf` (2 págs.) | Taller 0 (sin año en el texto) |
| `OF20` | `M/OpenFING/Practico_2020/2020_practico_00_ej04.md` | Práctico 0, Ej. 4, resuelto en video, OpenFING (2020) |
| Clase 02 (2022) | `M/OpenFING/Teorico_2022/2022_clase_02_sistemas_numeracion_y_codificacion.md` | Teórico 2022; numeración en p001–p007 (`00:00:01–00:35:22`) |
| Clase 02 (2014) | `M/OpenFING/Teorico_2014/2014_clase_02_sistemas_numeracion_codigos_errores.md` | Teórico 2014; numeración en p001–p006 (`00:00:19–00:30:24`) |
| `EX22` | `M/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2022/solExAC202207.pdf` | Examen 22 de julio de 2022, con solución |
| `EX24` | `M/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2024/solExAC202407.pdf` | Examen 27 de julio de 2024, con solución |
| `MANO` | `M/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf` | Mano, 3.ª ed. (PDF = impresa + 19) |
| `STALL` | `M/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` | Stallings, 8.ª ed.; el PDF incluye el Cap. 19 (págs. PDF 763–770) |
| `BRY` | `M/Bibliografia/Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf` | Bryant y O'Hallaron, 3.ª ed. (impresa = PDF + 7) |
| `ASM` | `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm` | Laboratorio 1 (solo lectura) |

</div>

## B.2 Otros archivos consultados

<div class="bloque">

> **Visual — tabla:** otros archivos consultados y para qué.

| Ruta | Para qué se usó |
|---|---|
| `M/General/ObjetivosdeaprendizajeArquitectura2026.md` (transcripción del `.pdf`) | Objetivos 2026, bloque "Sistemas de numeración [Uso]" |
| `M/General/programa-arqcomp-2024_vigente.pdf` | Bibliografía básica y complementaria; formato de examen (consultado vía inventarios previos) |
| `M/OpenFING/Practico_2020/README_ejercicios.md` | Qué ejercicio se resuelve en cada video; Ej. 4 de OpenFING |
| `M/Pruebas_anteriores/indice_por_temas_parciales_examenes.md` | Fila "Sistemas de numeración" |
| `M/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2026/solPrimerParcialAC2026.pdf` | Primer parcial 2026, P1 a) (media precisión, módulo 03) |
| `M/Bibliografia/COA-Errata/Errata-COA8e-0911.pdf` | Errata de Stallings 8.ª ed.: entrada "19-7 T19.1" |
| `M/Bibliografia/README_bibliografia.md` | Mapeo de la bibliografía |
| `Laboratorio1/Documentacion/CONCEPTOS_DE_8086.md` | Relación segmento × 16 (documentación propia del proyecto, no del curso) |
| `M/Material_Complementario_No_Oficial/Practicos_Resueltos_Estudiantes/Practico_00/Ejercicios Resueltos.pdf` | **No usado**; material de estudiantes (ver Faltantes) |

</div>

## B.3 Clasificación del material

<div class="bloque">

> **Visual — tabla:** clasificación del material por tipo.

| Tipo | Archivos |
|---|---|
| **Oficial del curso** | `NOTAS`, `PRES25`, `PRES23`, `P26`, `P23`, `TALLER0`, `EX22`, `EX24`, Clase 02 (2022), Clase 02 (2014), `OF20`, objetivos 2026, programa vigente |
| **Resolución propia** | Soluciones **(c)** del Anexo S, notas de verificación, `verif_01.py` y `verif_01.txt` (301 comprobaciones) |
| **Bibliografía externa de referencia** | `MANO`, `STALL`, `BRY` (bibliografía complementaria del programa), `COA-Errata` |

</div>

---

# FALTANTES

<div class="bloque">

> **Visual — tabla:** faltantes y límites de este módulo.

| Tema | Estado |
|---|---|
| **Prefijos SI/IEC** (KiB frente a kB, IEC 60027-2, ISO/IEC 80000-13) | **Sacados** del módulo. No aparecen en ningún material del curso: la versión anterior los apoyaba en "conocimiento externo". Con ellos se sacó la tabla de diferencias porcentuales y la "convención histórica" de KB y MB. Si otro módulo (por ejemplo `06_Memorias.md`) necesita esas unidades, tiene que respaldarlas con una fuente del curso. |
| Otros cambios respecto de la versión anterior | Se reescribió el módulo entero desde las fuentes. Se sacaron, además de los prefijos, los ejemplos de ROM y de espacio de direcciones de la antigua sec. 1.2 (dependían de los prefijos y de parciales de otros módulos), los diagramas Mermaid de relleno y la lectura de `0x8000` con signo (queda para el módulo 03). De la sec. 3.3 (Laboratorio 1) se conservó lo que coincide con `obligatorio.asm`; se sacaron los comentarios que la versión anterior atribuía al archivo y que no están en él. **No se auditó línea por línea el resto de la versión anterior** (secs. 2 a 5): no se reaprovechó nada sin contrastarlo con la fuente. |
| **Solución oficial de los ítems de práctico** | No existe. `PRES25` págs. 19–22 y `PRES23` págs. 11–12 traen solo la letra de Ej. 1 b), 2 d), 2 e), 3 a), 4 a), 4 b), 5 a) y 7. Todas las soluciones del Práctico 0 son **(b)** (Ej. 4) o **(c)**. |
| Pregunta de `PRES25` pág. 17 ("Cuál de estas opciones da una presentación exacta?") | La diapositiva no la responde. La sec. 5.2 de la Parte I la completa con OF20 (2020) y Stallings y lo marca como interpretación. |
| Solución oficial del Ej. 6, del Ej. 7 y de las preguntas teóricas a), b), c) del Práctico 0 | No hay. Resueltas como **(c)**. El material de estudiantes no se usó para suplirlas. |
| Solución del Taller 0 | No existe. Resuelto como **(c)**. Cambio de base 2 (c) y (d) son razonamientos, no cálculos; no hay verificación numérica de esas dos respuestas. |
| Solución oficial de Mano y de Stallings | Los PDF no traen soluciones. Resueltos como **(c)**. |
| Ejercicio de operaciones aritméticas puras en base 2 | No hay. El objetivo 3 ("en particular en base 2 y 16") queda cubierto en base 16 (Bryant 2.4), en base 5 y base 3 (Taller 0, Ej. 7) y con la división binaria del Taller 0 "Cambio de base" 1. La aritmética binaria con signo se trata en el módulo 03. |
| Material de estudiantes | `Ejercicios Resueltos.pdf` (Práctico 0) son 7 páginas escaneadas sin texto. No se compararon sus resultados con la verificación, así que no se cita como **(d)**. No se verificó la afirmación previa de que su Ej. 5 a) dice "988" (la respuesta correcta es `9BB₁₆`). `2024_apuntes_completos_estudiante_luca_scaboni.pdf` y `2025_resumen_1er_parcial.pdf` tampoco se usaron. |
| Ediciones anteriores de las Notas | Las Notas 2024 y 2025 v4.5 (`Material_Curso_Anterior/Notas de teórico 2025 y 2024-20261125/`) traen, según el inventario previo, los mismos ejemplos con la paginación corrida; no se compararon línea a línea. |
| Videos | Los bloques y marcas de tiempo de `OF20` y de las clases se tomaron de las transcripciones, no de los videos. En `OF20` el inicio y fin de cada ítem se ubicó leyendo el texto; los límites son aproximados (±1 bloque). |
| Correcciones de datos de entrada | Examen julio 2024: la respuesta oficial de P3 está en la pág. 4 del PDF (el plan previo decía pág. 3). `README_bibliografia.md` dice, según el inventario previo, que el PDF de Stallings no trae el Cap. 19; es incorrecto (está en PDF 763–770). No se editó ese archivo (fuera del alcance de esta tarea). |
| Errata de Bryant 2.1, ítem A | La solución del libro (impresa 179) para `0x25B9D2` imprime `0010 0101 1101 1001 1101 0010`: el tercer grupo es `1101` (D) pero el dígito hex es B, que es `1011`. El resultado correcto es `0010 0101 1011 1001 1101 0010` (Anexo S). Es independiente de la discrepancia de letra y solución del ítem B. |
| Parcial 2011 | El índice de pruebas lo lista bajo "Sistemas de numeración", pero su Pregunta 1 trata sistemas de representación y punto flotante (módulo 03). |
| Fracciones en parciales | Ejercicios de conversión de fracciones dentro de punto flotante o punto fijo (Primer parcial 2026 P1 a); según el inventario, también exámenes de diciembre de 2016 y 2018 y el parcial 2014) pertenecen al módulo 03. Solo se verificó el Primer parcial 2026. |

</div>