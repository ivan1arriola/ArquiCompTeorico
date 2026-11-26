# Plan de la edición de estudio del módulo 03 · Representación interna de datos

Plan fijado por la sesión de análisis antes de delegar la redacción. Formato y reglas: [plan_edicion_estudio.md](../01_Sistemas_de_Numeracion/plan_edicion_estudio.md) §3 y §6. Modelo de maquetación: [aprender.md](../../../PDF/ediciones/02_Codigos_y_errores/aprender.md) y [practicar.md](../../../PDF/ediciones/02_Codigos_y_errores/practicar.md) del módulo 02.

Salidas: `PDF/ediciones/03_Representacion_interna_de_datos/aprender.md` y `practicar.md`.

## 1. Fuentes

Carpeta `Material_Curso/Temario/03_Representacion_interna_de_datos/` (abreviada `T03/`):

| Abreviatura | Archivo | Uso |
|---|---|---|
| Notas | `T03/Notas_03_Representacion_Interna_de_Datos_2026_v5.pdf` | teoría principal (mapa de páginas en §3) |
| Práctico 1 | `T03/Practico01_2026.pdf` | teóricas (b)(c)(d), Ej. 3 a 11 (la (a) de paridad es del módulo 02) |
| Práctico 2 | `T03/Practico02.pdf` | teóricas (a)(b)(c), Ej. 1 a 9 en C |
| Taller 1 | `T03/taller01-letra.pdf` | Ej. 1 a–e (Ej. 2 y 3 son del módulo 02) |
| Taller 2 | `T03/2026-Taller02-punto-flotante-y-programas.pdf` | Ej. 1 a–d, Ej. 2 a–b |
| Presentación P1 | `T03/Presentacion-practico1.pdf` | apoyo del práctico 1 |
| Presentación P2 | `T03/Presentacion-practico2-2026.pdf` | tipos de C, extensión de signo, unsigned |
| OpenFING Ej. 4 | `Material_Curso/OpenFING/Practico_2020/2020_practico_01_ej04.md` | solución (b) del P1 Ej. 4 (VAS, Ca1, desplazamiento con d = 4096; Ca2 no se resuelve en el video) |
| OpenFING Ej. 10 | `Material_Curso/OpenFING/Practico_2020/2020_practico_01_ej10.md` | solución (b) del P1 Ej. 10 |
| Teórico 2022 | `Material_Curso/OpenFING/Teorico_2022/2022_clase_03_representacion_interna_datos_1.md`, `2022_clase_04_representacion_interna_datos_2.md` | recuadros "El docente" |

Texto extraído (pdftotext) para leer rápido: scratchpad de la sesión, `fuentes03/` y `pruebas/` (no es parte del repo; citar siempre el PDF original con su página).

## 2. Objetivos (Objetivos 2026, pág. 1, "Representación interna de datos [Evaluación]")

1. ASCII y Unicode [Recordar].
2. Enteros BCD, VAS, desplazamiento, Ca1, Ca2: rango, unicidad del cero, orden [Comprender].
3. Aritmética con enteros [Aplicar].
4. Algoritmos de punto fijo e IEEE 754 [Recordar].
5. Error en punto fijo y flotante [Aplicar].
6. Suma, resta, producto y división en flotante [Aplicar].
7. Conversiones [Aplicar].

## 3. Mapa de páginas de las Notas

2: 3.1 y 3.2 caracteres · 3: tabla ASCII · 4: IBM437 · 6: ISO-8859-1, ISO 10646 · 7: tabla UTF-8 · 8: 3.3 String · 9: 3.4 naturales, 3.5 VAS · 10: Ca1 · 11: desplazamiento, Ca2 · 12–13: ejemplos de Ca2, multiplicación · 14: decimal · 15: BCD, 3.6, 3.6.1 · 16: punto fijo, 3.6.3 · 17: formatos IEEE (simple 1/8/23, doble 1/11/52, extendida 1/15/64, media 1/5/10) · 18: tabla de clases, desnormalizados, operaciones, normalización, ejemplo −118,625 · 19: pérdida de precisión, 3.7 moneda.

## 4. Erratas a señalar (con la corrección, sin borrar el original)

- Notas págs. 9 y 12, ejemplo 1: imprime 74 = 01001000 y 99 = 01100001; lo correcto es 01001010 y 01100011.
- Notas pág. 13, ejemplo 4: fila de acarreos 100010100; lo correcto es 100010000.
- Notas pág. 17: la fórmula impresa `2^{e+127}` debe leerse con E = e + 127, o sea 2^(E−127).
- Parcial 2020, Preg. 1 (oficial): mantisa cortada …10 pero error exacto ⅓·2^−25, que corresponde a la mantisa redondeada …11; cortando, el error es ⅔·2^−25. La cota < 2^−25 vale.
- Examen feb. 2026, Preg. 2 (oficial): redondea; cortando queda 11111101111111111111111. Omite el signo menos en "1,1111111·2^−1".
- Parcial 2024, Ej. 1 (oficial): no compila (sobra un `)`); `resultado & 0xFFFF == 0` y `resultado & 0x8000 != 0` fallan por precedencia; V nunca se marca porque la suma se hace en int. Se da versión corregida (c) probada.
- Parcial 2026, Preg. 1 (oficial): escribe "15 = 1111b" (4 bits); en el campo va 01111. La codificación final es correcta.

## 5. Convenciones fijadas

- Punto flotante: mantisa cortada (como el docente en OpenFING P1 Ej. 10). Donde el redondeo da otra cosa, se dice.
- P1 Ej. 4: la letra no da d. Se presentan d = 2^15 (el habitual, 2^(n−1)) y d = 4096 (el del video).
- P1 Ej. 6: en la resta, C es el acarreo de A + not B + 1 (decirlo explícitamente).
- Todos los valores numéricos salen de `verif_03_salida.txt` (135 OK). No escribir ningún número que no esté ahí o en la fuente.

## 6. Aprender (capítulos)

0 Antes de empezar (objetivos, qué cae, saberes previos, mapa) · 1 Caracteres (ASCII, tablas de 8 bits, Unicode, UTF-8) · 2 Strings · 3 Naturales · 4 Enteros con signo (VAS, Ca1, desplazamiento, Ca2; tabla comparativa) · 5 Ca2 a fondo (negar, sumar, restar, carry frente a overflow, V = c_n xor c_(n−1), Z N C V, extensión de signo, multiplicación) · 6 Decimal y BCD · 7 Punto fijo · 8 Punto flotante IEEE 754 · 9 Operaciones en flotante y pérdida de precisión · 10 Tipo moneda · 11 Representación en C · 12 ¿Qué representación uso? · 13 Ficha de repaso.

## 7. Practicar (ítems de pruebas elegidos)

Prefijos: EX = `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/`, PA = `.../Letras y soluciones - Parciales Anteriores-20261125/`.

| Ítem | Archivo | Letra / sol. | Tipo de solución |
|---|---|---|---|
| Parcial 2026, Preg. 1 (FP media, 9,75 + 1,375) | PA `2026/solPrimerParcialAC2026.pdf` | p. 1 / pp. 3–4 | (a) |
| Parcial 2026, Preg. 2 (\|x\| Ca2 3 bits; solo la tabla es de este módulo) | ídem | p. 1 / p. 4 | (a) |
| Parcial 2026, Preg. 3 (banderas de FP media en C) | ídem | p. 1 / p. 5 | (a), probada |
| Parcial 2025, Preg. 1 (tiras FP media, suma) | PA `2025/solPrimerParcialAC2025.pdf` | p. 1 / p. 3 | (a) |
| Parcial 2024, Preg. 1 (rangos VAS, Ca2, desp.) | PA `2024/solPrimerParcialAC2024.pdf` | p. 1 / p. 3 | (a) |
| Parcial 2024, Ej. 1 (suma punto fijo en C con Z V N) | ídem | p. 2 / p. 6 | (a) con errata + (c) corregida |
| Parcial 2023, Preg. 4 (−128 y 2^−17 en media) | PA `solParcial2023.pdf` | p. 1 / p. 4 | (a) |
| Parcial 2022, Preg. 4 (−126; ¿−128?) | PA `solPrimerParcial2022.pdf` | p. 1 / pp. 3–4 | (a) |
| Parcial 2020, Preg. 1 (1/3 y su error) | PA `solParcial2020.pdf` | p. 1 / p. 1 | (a) con nota |
| Parcial 2016, Preg. 1 (tira 1100100011000000) | PA `solParcial2016.pdf` | p. 1 / p. 1 | (a) |
| Examen feb. 2026, Preg. 2 (IEEE simple, suma; desnormalizados) | EX `2026/solExAC202602.pdf` | p. 1 / pp. 4–5 | (a) con nota |
| Examen feb. 2025, Preg. 1 (short2bcd) | EX `2025/solExAC202502.pdf` | p. 1 / p. 3 | (a), probada |
| Examen dic. 2024, Preg. 3 (rangos Ca1, Ca2, desp.) | EX `2024/solExAC202412.pdf` | p. 1 / pp. 3–4 | (a) |
| Examen dic. 2023, Preg. 1 (suma 16 bits natural y Ca2) | EX `2023/solExAC202312-2.pdf` | p. 1 / p. 1 | (a) |
| Examen feb. 2023, Preg. 1 (mínimo 2^i) | EX `2023/solExAC202302.pdf` | p. 1 / p. 3 | (a) |
| Examen dic. 2022, Preg. 1 (comparar IEEE) | EX `2022/solExAC202212.pdf` | p. 1 / p. 3 | (a) |
| Examen dic. 2017, Preg. 4 (reordenar Ca2) | EX `2017/solExAC201712.pdf` | p. 3 / p. 3 | (a) |
| Examen feb. 2017, Preg. 2 (C y V con ADD AL, BL) | EX `2017/solExAC201702.pdf` | p. 1 / p. 3 | (a) |
| Examen jul. 2015, Preg. 2 (clasificar media) | EX `2015/solExAC201507.pdf` | p. 1 / p. 3 | (a) |

Ejercicios del curso: Práctico 1 teóricas (b)(c)(d) y Ej. 3–11; Taller 1 Ej. 1; Taller 2 Ej. 1 y 2; Práctico 2 teóricas y Ej. 1–9. Soluciones en C sin solución oficial: (c) propia verificada, en [soluciones_c_03.c](soluciones_c_03.c) (26 pruebas, incluidas en `verif_03.py`).

## 8. Fuera del módulo

Hamming, paridad y distancia (módulo 02); circuitos con decodificadores o multiplexores y ROM (módulos de lógica combinatoria y memorias). Los problemas de ROM con representación (Examen jul. 2025 Prob. 1, Parcial 2023 Preg. 1, etc.) se nombran en "Qué se pregunta" pero no se resuelven acá.
