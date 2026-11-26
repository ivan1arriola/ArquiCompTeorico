# Auditoría de la edición de estudio del módulo 02 (Aprender / Practicar)

Fecha: 26/11/2026. Se aplicó el formato aprobado para el módulo 01 (`plan_edicion_estudio.md`, secs. 3 y 6) directamente sobre las fuentes, porque el `.md` del módulo 02 sigue en estilo v2.

## Pruebas ejecutadas

| Prueba | Resultado |
|---|---|
| `verif_02.py`: distancias, 2 de 5, Hamming (7,4) y con paridad global, síndromes de los ejercicios reales, checksum de `Hola!!` | 50 OK, 0 fallas |
| `check_ediciones_02.py`: citas del docente literales, citas de notas al pie presentes en la fuente, notas con referencia y definición, números de 3+ cifras | 127 OK, 0 fallas |
| `edicion_a_html.py` | Aprender: 15 capítulos, 79 notas; Practicar: 7 capítulos, 16 notas; 0 enlaces rotos |
| Impresión | Aprender 33 págs., Practicar 19 págs.; misma altura de palabra (15,5 y 15,0) |

## Decisiones

- Fuente principal: Notas de Teórico 02 v4.5 (11 págs.) y Clase 03 (2014). Los ejercicios son todos reales; las soluciones son (a) oficiales salvo Práctico 1 Ej. 2, Taller 1 Ej. 2 y la pregunta teórica (a) del Práctico 1, que son (c) propias verificadas.
- Quedan fuera, respecto del `.md` v2: ASCII, UTF-8, ASCIIZ (son del módulo 03 en el temario vigente), y Gray y exceso-3, porque el propio `.md` los declara "complemento teórico" que no sale de una fuente del curso.
- El Problema 2 del Taller de preparación 2024 (paridad en C) se incluye solo como letra: no hay solución en los archivos.
- Erratas de las soluciones oficiales: el rótulo `H7,4 (0110) = 1010010` del examen de julio 2025 (se señala en el cuadernillo).
