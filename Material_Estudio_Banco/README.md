# Banco de preguntas y problemas de exámenes (v2)

[`Banco_Preguntas_y_Problemas_Examenes.pdf`](Banco_Preguntas_y_Problemas_Examenes.pdf): versión mejorada del [banco de preguntas teóricas](../Material_Estudio_Preguntas/README.md). 383 páginas, 46 exámenes (diciembre 2011 a julio 2026).

- **Parte 1, preguntas teóricas (170):** las 4 preguntas de cada examen, incluidas las prácticas cortas.
- **Parte 2, problemas (97):** los ejercicios largos del final.
- Cada parte se divide en **desde diciembre de 2024** (6 exámenes) y **anteriores**, y dentro de eso por tema.
- Respuestas: la solución oficial de la cátedra con sus figuras, recortadas del PDF; para las 116 preguntas del banco v1, la versión redactada en limpio. Erratas y notas propias en recuadros ocres ([`fuentes/propias.md`](fuentes/propias.md)).

Regenerar desde la raíz: `Herramientas/banco2/construir.sh` (requiere `pymupdf`, `reportlab`, `fonttools`, `Pillow`). Pasos: `extraer.py` (texto con superíndices y figuras recortadas de cada PDF), `segmentar.py` (corta en preguntas y problemas, con correcciones por archivo), `clasificar.py` (tema por palabras clave y banco v1; correcciones manuales en `CORR` de `armar.py`), `armar.py` (PDF con ReportLab).
