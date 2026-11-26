# Auditoría final del piloto v4 — Módulo 01, Sistemas de Numeración

Fecha: 26/11/2026 (UTC−3). Auditó la sesión principal (Opus) sobre el `.md` que escribió el
`redactor` (Sonnet) a partir de `plan_v4.md` y `plan_v4_ajustes.md`. Diagnóstico de partida:
[diagnostico_inicial.md](diagnostico_inicial.md) (68/100).

## 1. Pruebas realmente ejecutadas

| Prueba | Comando | Resultado |
|---|---|---|
| Cálculos del módulo | `python3 -I verif_01_v4.py > verif_01_v4_salida.txt` | **354 OK, 0 discrepancias** (incluye las 301 de v3) |
| Estructura del `.md` | `python3 -I check_md_01.py > check_md_01_salida.txt` | **0 fallas**: anclas de índices, 100 `div` balanceados, 0 líneas de código > 95, 81/81 fragmentos de citas del docente encontrados en las transcripciones |
| Conversión a HTML | `python3 md_a_html.py …01_Sistemas_de_Numeracion.md …/PDF/fuentes/01_Sistemas_de_Numeracion.html` | 95 figuras, 5 ilustraciones calculadas, **0 enlaces rotos** |
| Impresión | `node imprimir.mjs …html …pdf` (Chromium, puppeteer-core) | PDF de 54 páginas; Mermaid renderizado |
| Revisión visual | páginas del PDF pasadas a PNG y revisadas a ojo | portada, aperturas de parte, diagramas, ilustraciones y anexo de soluciones legibles |
| Código del Lab 1 | comparación de las líneas citadas con `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm` | coinciden; solo cambió la sangría de dos líneas (147–148) para respetar el ancho |

No se ejecutaron pruebas automáticas sobre la redacción ni sobre la pertinencia pedagógica: eso
es esta auditoría, hecha por lectura completa.

## 2. Correcciones hechas en la auditoría

- Sec. 7.1: "si el total llega a la base (2 o 3)" era ambiguo; ahora dice "si vale 2 o 3".
- La fila de acarreos del Examen diciembre 2023 P1 a) pasó a ser un caso explícito del script
  (antes se había calculado aparte). Se actualizaron los conteos (354) y el Anexo C.1.
- Anexo C.1: se registran `check_md_01.py` y la impresión con Mermaid, que antes figuraban como
  "sin evidencia reproducible" / "no se generó PDF".
- Se agregaron 5 marcas `<!-- ilustracion: … -->` (divisiones 653 en base 2 y 5, multiplicaciones
  de 0,61, agrupación DB86.A3h, suma del examen de diciembre 2023). Son de maquetación: no cambian
  el contenido del `.md`.

## 3. Rúbrica (marco §10)

| Criterio | Máx. | Inicial | Final | Justificación |
|---|---:|---:|---:|---|
| Cobertura de objetivos oficiales | 15 | 12 | 14 | Matriz con evidencia por objetivo. El objetivo 3 sigue **parcial**: no hay ejercicios reales de resta, multiplicación ni división directas en base 2 (Anexo C.5). |
| Exactitud matemática y técnica | 15 | 10 | 15 | T1–T4 corregidos; 354 comprobaciones sin discrepancias; erratas de fuentes señaladas. |
| Claridad pedagógica desde cero | 15 | 11 | 14 | Conocimientos previos, valor / numeral / patrón de bits, intuición antes de la fórmula. Algunas secciones siguen siendo densas. |
| Progresión del aprendizaje | 10 | 6 | 9 | Ruta de estudio, capas de lectura, guía de selección del algoritmo. |
| Calidad de ejemplos y demostraciones | 10 | 8 | 9 | Todos reales; se suma la suma binaria del examen de diciembre 2023 y el Ej. 7 en base 3. |
| Calidad y pertinencia de visuales | 10 | 7 | 9 | Mapa conceptual, pesos posicionales, flujos de decisión e ilustraciones calculadas en el PDF. |
| Práctica guiada y autónoma | 10 | 4 | 9 | Escalera de 5 niveles con consignas reales; mapa de actividades con objetivo y dificultad (estimación propia, rotulada). |
| Preparación para evaluaciones | 5 | 4 | 5 | Autoevaluación de recuperación activa y simulacro con tres preguntas reales de examen. |
| Integración y transferencia | 5 | 3 | 4 | Conexiones con 03 y 11 y con el Lab 1; la transferencia al módulo 03 queda anunciada, no desarrollada. |
| Trazabilidad y reproducibilidad | 5 | 3 | 5 | Scripts y salidas en el repositorio; fuente exacta en cada dato. |
| **Total** | **100** | **68** | **93** | |

## 4. Criterios de aceptación (marco §10.1)

- [x] Objetivos oficiales citados y relacionados con contenidos y actividades.
- [x] Conocimientos previos identificados; términos y símbolos explicados al introducirlos.
- [x] Explicación intuitiva y formal coherente; profundidad adecuada al objetivo.
- [x] Visuales pertinentes, respaldados, legibles y técnicamente correctos.
- [x] Métodos, ejemplos reales, criterios de parada y errores frecuentes explicados.
- [x] Práctica con ayuda decreciente y práctica autónoma usando consignas reales.
- [x] Preguntas de recuperación activa y preparación para los tipos de evaluación documentados.
- [x] Ejercicios y soluciones separados; tipo y procedencia de cada solución identificados.
- [x] Verificaciones reproducibles ejecutadas; pendientes declarados.
- [x] Referencias exactas, índices, anclas, metadatos y formato editorial revisados.
- [x] Resumen de repaso y conexiones con otros módulos y laboratorio.
- [x] Faltantes, discrepancias y limitaciones documentados; fuentes originales intactas.

Estado: **piloto v4 — en revisión del usuario**. No se marca "completo" porque el objetivo 3 queda
parcial por falta de ejercicios reales y porque falta la revisión de Iván.

## 5. Pendientes

- Revisión del piloto por Iván (contenido y PDF) antes de migrar 00 y 02–15.
- Módulo 03: errata de `Notas 03 v5`, pág. 9 (74 = 01001010, 99 = 01100011) y Mano 3-15.
