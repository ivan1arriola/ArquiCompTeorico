# Auditoría de la edición de estudio del módulo 03 (26/11/2026)

Redacción delegada (Aprender y Practicar, en paralelo) a partir de [plan_edicion_03.md](plan_edicion_03.md); revisión de rigor en la sesión de análisis.

## Pruebas ejecutadas
- `python3 verif_03.py` → 141 OK, 0 fallas (`verif_03_salida.txt`). Incluye compilar y ejecutar con gcc `soluciones_c_03.c` (26 pruebas) y los programas oficiales del Examen feb. 2025 P1, Parcial 2026 P3 y Parcial 2024 Ej. 1.
- `python3 check_ediciones_03.py` → 497 OK, 0 fallas (`check_ediciones_03_salida.txt`). Tres excepciones revisadas a mano y documentadas en el script (superíndices y columnas que pdftotext pierde; una tira separada en exponente y fracción).
- `edicion_a_html.py`: 0 notas sin ubicar y 0 enlaces rotos en ambas ediciones. `imprimir.mjs`: sin avisos de desborde.

## Correcciones hechas en la revisión
- `verif_03.py` daba (2 − 2⁻²³)·2²⁵⁶ para el mayor con 9 bits de exponente (comprobación tautológica escrita a mano). Lo correcto es 2²⁵⁵; ahora se calcula desde la tira. Lo detectó el redactor de Practicar.
- El valor de `val` del ejemplo `char`/`unsigned char` de la Presentación del Práctico 2 se pasó de "no verificado" a verificado (compilado).
- Cita de las Notas pág. 18 ("concordamentemente", así en el original) corregida para que sea literal.
- Errata de la Tabla 1 ASCII (Notas pág. 3) comprobada contra la imagen de la página: la columna 7 tiene `p` bien y `Q`…`Z` en mayúscula en las filas 1 a A.
- Comentarios largos del código C reacomodados en líneas de hasta 80 caracteres (el código no cambió).

## Pendiente de revisión por Iván
- Las respuestas (c) a preguntas teóricas (Práctico 1 b–d, Práctico 2 a y c, Taller 2 1 d) se apoyan en las Notas y Presentaciones; la Práctico 2 (b) queda "sin solución en los archivos".
- Práctico 2 Ej. 3 b: la letra no dice qué devolver para los valores no representables; la solución devuelve −1 y lo explica.
