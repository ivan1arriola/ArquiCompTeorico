# Marco V6 — material abreviado para el examen

**Aprobado por Iván:** 06/12/2026. **Examen objetivo:** 15/12/2026, 13:00.
**Reemplaza a V5** (`MARCO_DIDACTICO_V5.md` y `SEGMENTACION_DOCUMENTOS_V5.md`), que se conservan como antecedente.

## 1. Por qué cambia

Con 9 días hasta el examen no se llega a producir 20 documentos integrales con las diez puertas de V5. V6 prioriza lo que da puntos en el examen: menos documentos, más cortos y ordenados por peso en las evaluaciones.

El examen tiene 4 preguntas y 2 problemas, dura 3 horas y no se permite calculadora ni material. **Para aprobar hay que contestar correctamente un problema entero y dos preguntas** (instrucciones de los exámenes de dic-2024 a jul-2026).

## 2. División en 8 documentos

La ponderación se hizo clasificando las letras de los 6 exámenes más recientes (13/12/2024, 13/02/2025, 23/07/2025, 15/12/2025, 11/02/2026 y 23/07/2026; 12 problemas y 24 preguntas) y contando las apariciones en los exámenes 2020–jul. 2024 según `Material_Curso/Pruebas_anteriores/indice_por_temas_parciales_examenes.md`.

| Orden | Documento | Notas de Teórico | Exámenes recientes | Exámenes 2020–24 (índice) |
|---:|---|---|---|---|
| 1 | E/S e interrupciones (C y 8086) | 15, 16 | 5 de 12 problemas | 13 |
| 2 | Intel 8086: compilar C, stack, recursión, segmentación | X86 | 3 problemas + 2 preguntas | 12 |
| 3 | Memorias ROM y RAM: armado, expansión y carga en C | 06, 09 | 3 problemas + 1 pregunta | 7 (Memorias) |
| 4 | Caché y jerarquía de memoria | 19 | 5 de 24 preguntas | 9 |
| 5 | Circuitos combinatorios: Boole, Karnaugh, NAND, bloques | 04, 05 | 4 preguntas | 2 + 11 |
| 6 | Circuitos secuenciales: FF, contadores, máquinas de estado | 07, 08, 10, 11 | 3 preguntas | 12 + 10 |
| 7 | Datos: numeración, códigos y Hamming, representación, IEEE 754 | 01, 02, 03 | 5 preguntas | 2 + 3 + 8 |
| 8 | Teoría corta: Von Neumann, MLG, CPU, RISC/CISC, pipeline, superescalares | 12, 13, 14, 18, SUP | 4 preguntas | 1 + 11 + 4 + 0 |

Los documentos 1–3 cubren los problemas; 4–7, la mayoría de las preguntas. El orden de producción es el de la tabla. La Nota 00 queda fuera. No existe Nota 17.

## 3. Estructura de cada documento (15–25 páginas)

1. **Portada y para qué sirve:** qué se pregunta del tema en el examen, con la tabla de apariciones.
2. **Teoría justa:** lo necesario para resolver las consignas, a partir de las Notas de Teórico, con aportes del docente o los libros solo cuando aclaran algo.
3. **Método paso a paso** para cada tipo de ejercicio, con los errores frecuentes.
4. **Ejercicios de examen resueltos:** de 3 a 4 consignas reales con su letra completa, primero la consigna y después la solución. Cada solución indica si es oficial o propia.
5. **Para practicar:** lista de otras consignas reales con su origen exacto (año, examen o parcial, número) y dónde está la solución.
6. **Resumen de una página** y fuentes.

No se crean secciones vacías. No se repite teoría de otro documento: se recuerda en dos líneas y se remite.

## 4. Reglas que se mantienen

- No inventar consignas, datos, resultados, citas, páginas ni marcas temporales.
- Cada ejercicio indica su origen exacto. Las soluciones oficiales con errores se marcan y se corrigen.
- Las soluciones se verifican: cálculos con script, C compilado, 8086 con ejecución o traza independiente, circuitos con tabla de verdad exhaustiva cuando el dominio es chico.
- Las fuentes son las de `CLAUDE.md`: Notas, programa y objetivos 2026, OpenFING, libros, prácticos, talleres, parciales y exámenes. El material no oficial y las guías del segundo parcial no son fuente.
- En la clase 13 el docente dijo que MAL no se evalúa; en el foro de EVA, que Tomasulo no se evalúa.

## 5. Formato y producción

- Fuente única: `Material_Estudio_V6/NN_Nombre/NN_Nombre.md` (Markdown de Pandoc).
- Salidas: `NN_Nombre.pdf` (A4, estilo Libro aprobado el 28/11: Noto Sans y Lato, paleta tinta #143946 / acento #176875 / ocre #996b29, tablas sin cortes) y `NN_Nombre.epub`, generados con `Herramientas/v6/construir.sh`.
- Se revisan las páginas renderizadas del PDF antes de entregar.
- Material previo (`Material_Estudio_Personalizado/`, ediciones 01–04 en `PDF/`, `Material_Estudio_V5/`) es cantera: se reutiliza lo verificado y no se borra.
