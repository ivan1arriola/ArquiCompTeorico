# Plan de la edición de estudio del módulo 04 · Álgebra de Boole

Plan fijado por la sesión de análisis antes de delegar la redacción. Formato y reglas: [plan_edicion_estudio.md](../01_Sistemas_de_Numeracion/plan_edicion_estudio.md) §3 y §6. Modelo de maquetación: [aprender.md](../../../PDF/ediciones/03_Representacion_interna_de_datos/aprender.md) y [practicar.md](../../../PDF/ediciones/03_Representacion_interna_de_datos/practicar.md) del módulo 03.

Salidas: `PDF/ediciones/04_Algebra_de_Boole/aprender.md` y `practicar.md`.

## 1. Fuentes

| Abreviatura | Archivo | Uso |
|---|---|---|
| Notas | `Material_Curso/Temario/04_Algebra_de_Bool/Notas_04_Algebra_de_Boole_2026_v4.4.pdf` (14 págs.) | teoría principal |
| Práctico 3 | `Material_Curso/Temario/05_Circuitos_Combinatorios/Practico03.pdf` (Curso 2025) | teóricas (a)–(e), Ej. 1–7, 10, 14 (Ej. 8, 9, 11–13 son del módulo 05) |
| Taller 3 | `Material_Curso/Temario/05_Circuitos_Combinatorios/taller03.pdf` (Curso 2026) | Parte A, Ej. 1–3 (la Parte B es del módulo 05) |
| Presentación P3 | `Material_Curso/Temario/05_Circuitos_Combinatorios/Presentacion-practico3 (1).pdf` | apoyo del práctico |
| OpenFING P3 | `Material_Curso/OpenFING/Practico_2020/2020_practico_03_ej04_ej07_ej11.md` | solución (b) del P3 Ej. 4 c) y Ej. 7 (el 11 a) es del módulo 05) |
| Teórico 2022 | `Material_Curso/OpenFING/Teorico_2022/2022_clase_05_algebra_de_boole.md`; `2022_clase_06_circuitos_combinatorios_1.md` (tramo 00:00–00:15, Karnaugh) | recuadros "El docente" |
| Teórico 2014 | `Material_Curso/OpenFING/Teorico_2014/2014_clase_06_algebra_de_boole.md` | apoyo |

## 2. Objetivos (Objetivos 2026, pág. 2, "Álgebra de Boole y Circuitos Combinatorios [Familiaridad]")

Del bloque, son de este módulo:

1. Indicar las conectivas elementales (not, and, or, xor, nand, nor, xnor) y sus tablas de verdad [Recordar].
2. Calcular la expresión booleana de un circuito combinatorio en función de sus entradas [Aplicar] (acá solo con compuertas: P3 Ej. 7 y Ej. 10; los bloques mux/deco son del 05).
3. Describir el método de Karnaugh y fundamentar por qué halla un mínimo en dos niveles [Comprender].
4. Aplicar Karnaugh para minimizar en dos niveles [Aplicar].

El resto del bloque (C bit a bit, mux, deco, ROM) es del módulo 05.

## 3. Mapa de páginas de las Notas

2: 4.1 introducción, 4.2 axiomas 1–5 · 3: axiomas 6–7, 4.3 modelo aritmético · 4: 4.4 dualidad, asociativa, idempotencia (con demostración), neutros cruzados · 5: tablas OR/AND, precedencia, complemento de complemento, absorción, a + a'b = a + b, De Morgan · 6: 4.5 modelo lógico, 4.6 modelo circuital · 7: tabla de llaves, 4.7 expresiones, 4.8 funciones · 8: tabla de ejemplo, Σ y Π, 4.8.1 conectivas binarias (16 funciones), 4.8.2 XOR · 9: 4.8.3 suma de productos canónicos (teorema y ejemplo) · 10: 4.8.4 producto de sumas, 4.9 operadores lógicamente completos (NAND) , 4.10 simplificación · 11: propiedades 1–5, ejemplos f1 y f2, 4.10.2 métodos sistemáticos · 12: 4.10.3 Karnaugh, plantillas 3/4/5 variables, regla de agrupación, nota de circularidad, nota al pie sobre Gray · 13: ejemplos f3 y f4, f2 con Karnaugh · 14: ejemplo de 5 variables.

Lectura de las barras: el texto extraído pierde los complementos. Se leyeron de la imagen de las páginas y se comprobaron con la tabla de verdad en `verif_04.py` (f1, f2 y sus pasos, f3, f4, mapa de 5 variables).

## 4. Hallazgos para señalar

- Notas pág. 13, f4: el mapa tiene **dos** mínimos (`ad' + a'b'c' + a'c'd` y `ad' + b'c'd' + a'c'd`); las Notas dan uno. Sirve de ejemplo para el P3 Ej. 6 ("el mínimo no es único") sin inventar datos.
- Notas pág. 11, f2: la primera expresión `ab' + a'c + b'c` tiene el término `b'c` de más (las Notas lo dicen en la pág. 13).
- Notas pág. 14, 5 variables: 6 términos y 23 literales, igual que el mínimo calculado (es mínimo).

## 5. Convenciones fijadas

- Complemento: en el `.md` se escribe con apóstrofo, como el Práctico 3 ("a' representa el complemento de a"), dentro de código en línea o de bloques ```` ```bool ````. El conversor lo imprime con barra encima, como las Notas (front matter `barras: "si"`).
- Mapas: filas `cd` y columnas `ab` en 4 variables, como las Notas (`cd\ab`); 3 variables `c\ab`; 5 variables dos mapas. Cuando la fuente usa otra disposición, se respeta la de la fuente.
- Los mapas se dibujan con `<!-- ilustracion: karnaugh vars=… filas=… cols=… [mapa=…] m=… [x=…] g=…;… [ceros] -->`. El generador comprueba que cada grupo cubra solo unos (o solo ceros con `ceros`) e indiferentes, y numera cada celda con su índice.
- Todo resultado numérico o expresión mínima sale de `verif_04_salida.txt`.

## 6. Aprender (capítulos)

0 Antes de empezar · 1 Por qué un álgebra: los axiomas de Huntington · 2 El modelo binario · 3 Propiedades y cómo demostrarlas (dualidad, idempotencia, neutros cruzados, absorción, De Morgan) · 4 Tres modelos, una sola álgebra (aritmético, lógico, circuital) · 5 Funciones y tablas de verdad (conectivas binarias, XOR) · 6 Formas canónicas (SOP, POS, Σ, Π) · 7 Operadores lógicamente completos · 8 Simplificar con álgebra · 9 Mapas de Karnaugh · 10 Ficha de repaso.

Capítulo de muestra para Iván: el 9 (Karnaugh), que es el que más se toma.

## 7. Practicar

Se completa con la lista de ítems de parciales y exámenes con solución oficial (ver sección 8).

## 8. Ítems de pruebas (con solución oficial)

Prefijos: EX = `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/`, PA = `.../Letras y soluciones - Parciales Anteriores-20261125/`. Páginas del PDF (letra / solución). Lista inicial de la búsqueda; cada solución se comprueba en `verif_04.py` antes de escribirla.

| Ítem | Archivo | Pág. | Qué pide |
|---|---|---|---|
| Examen feb. 2026, Preg. 1 | EX `2026/solExAC202602.pdf` | 1 / 3–4 | tabla y Karnaugh de 5 variables |
| Examen jul. 2026, Preg. 1 | EX `2026/solExAC202607.pdf` | 1 / 4–5 | Karnaugh de 5 variables (detector de primos) |
| Examen jul. 2025, Preg. 3 | EX `2025/solExAC202507.pdf` | 1 / 4–5 | AND, OR y NOT solo con NAND |
| Examen feb. 2025, Preg. 1 | EX `2025/solExAC202502.pdf` | 1 / 4 | Karnaugh de Σ(0,1,2,7,8,9,10,13,14,15) |
| Parcial 2024, Preg. 2 | PA `2024/solPrimerParcialAC2024.pdf` | 1 / 3–4 | SOP canónica, mínimos SOP y POS |
| Examen feb. 2024, Preg. 2 | EX `2024/solExAC202402.pdf` | 1 / 3 | mínimo en dos niveles de un circuito |
| Examen jul. 2023, Preg. 4 | EX `2023/solExAC202307.pdf` | 2 / 2 | función de 4 variables con 8 canónicos no minimizable |
| Examen dic. 2022, Preg. 4 | EX `2022/solExAC202212.pdf` | 1 / 3–4 | por qué NAND es lógicamente completo |
| Examen jul. 2020, Preg. 3 | EX `2020/solExAC202007.pdf` | 1 / 3–4 | minimizar con Karnaugh |
| Examen jul. 2019, Preg. 2 | EX `2019/solExAC201907.pdf` | 1 / 4 | propósito de Karnaugh y minimizar |
| Examen jul. 2018, Preg. 1 | EX `2018/solExAC201807.pdf` | 1 / 4 | Karnaugh de una Σ y una Π |
| Examen feb. 2017, Preg. 1 | EX `2017/solExAC201702.pdf` | 1 / 3 | mayoría de 3 variables |
| Examen jul. 2017, Preg. 1 | EX `2017/solExAC201707.pdf` | 1 / 4 | f y un circuito son la misma función |
| Examen jul. 2016, Preg. 3 | EX `2016/solExAC201607.pdf` | 1 / 3 | Karnaugh de Σ(0,2,4,7) |
| Examen jul. 2013, Preg. 2 | EX `2013/solExAC220130729.pdf` | 1 / 2 | propósito de Karnaugh; tabla de un circuito |
| Examen dic. 2011, Preg. 1 | EX `2011/solExArqComp20111223.pdf` | 1 / 1–2 | NAND lógicamente completo |
| Parcial 2015 | PA `solParcial2015.pdf` | 1 / 1 | el mínimo de Karnaugh no es único |
| Parcial 2011 | PA `solParcial2011.pdf` | 1 / 3 | describir Karnaugh; mayoría de 3 |

OpenFING P3 (VTT): Ej. 4 c) desde 00:00:21 (letra 00:00:29, cierre 00:16:20); Ej. 7 desde 00:16:24.

Fuera del módulo (van al 05 o al 07): ítems con multiplexores, decodificadores, ROM o flip-flops aunque usen Karnaugh.
