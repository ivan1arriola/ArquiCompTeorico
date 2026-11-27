# Auditoría de la edición de estudio del módulo 04

Revisión final de la sesión de análisis sobre lo que redactaron los subagentes.

## Pruebas ejecutadas

| Script | Qué comprueba | Resultado |
|---|---|---|
| `verif_04.py` | Propiedades, ejemplos y mapas de las Notas; Práctico 3 y Taller 3; pasos intermedios de las soluciones propias (tabla de verdad completa y mínimos exactos) | 129 OK, 0 FALLA |
| `verif_04_items.py` | Soluciones oficiales de los 18 ítems de parciales y exámenes | 35 OK, 0 FALLA |
| `check_ediciones_04.py` | Citas del docente literales, citas de las notas al pie, notas definidas, toda expresión con complemento y toda lista Σ/Π de las ediciones con respaldo en la verificación o en la fuente | 608 OK, 0 fallas |
| `ilustraciones.py karnaugh` | Al generar el HTML: cada grupo de cada mapa cubre solo unos (o solo ceros) e indiferentes | 39 mapas sin error |
| `imprimir.mjs` | Nada sobresale del ancho; misma escala en los dos PDF (altura de palabra 15,37 pt, como 01–03) | sin avisos |

## Hallazgos corregidos durante la revisión

- Taller 3, Parte A, Ej. 1 es `f = x + z'` (complemento leído de la imagen de la letra); el primer borrador decía `x + z`.
- Examen febrero 2025: el ítem de Karnaugh es la Pregunta 4, no la 1 (corregido en el plan).
- Examen febrero 2025, Pregunta 4: hay cuatro mínimos; la solución oficial da uno.
- Se sacaron recuadros "Probá vos" vacíos (capítulos 1, 2, 4 y 8 de Aprender).
- El enlace "Solución: capítulo N, …" de `edicion_a_html.py` estaba fijo al capítulo 6; ahora toma N.
- Las figuras de circuitos recortadas de las letras se limitan a 45 mm de alto.

## Erratas de fuentes oficiales (se conservan y se explican)

- Examen julio 2025, Pregunta 3: el último paso del OR dice `a.b`; es `a + b`.
- Examen febrero 2024, Pregunta 2: llama "neutro del OR" a lo que es complemento y neutros cruzados.
- Parcial 2011, Pregunta 2: dice que el término lo forman las variables "que cambian"; son las que no cambian (Notas pág. 13).
- Notas pág. 13, f4: tiene dos mínimos y las Notas dan uno (no es error, se aclara).

## Lo que queda marcado

- Soluciones (c) propias: 29 en Practicar, todas con su línea de verificación.
- Ej. 5 del Práctico 3: "más de 25" se lee como "no menor de 25" (interpretación declarada).
- El objetivo "indicar las tablas de verdad de las conectivas" no tiene ejercicio en los archivos: se deja anotado.
- La fundamentación de por qué Karnaugh da un mínimo en dos niveles es una explicación de este material armada con las Notas.
