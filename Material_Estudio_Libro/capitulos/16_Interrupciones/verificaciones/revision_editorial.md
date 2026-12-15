# Revisión editorial — Nota 16

Fuente: `Material_Curso/Temario/12_Entrada_Salida_e_Interrupciones/Notas_16_Interrupciones_2026_v4.6.pdf` (blob `3bf78f1ce574e58d2e73211ca7b69705e36edeab`). La portada indica versión 4.4 (2026), aunque el archivo se denomina v4.6.

Se inspeccionaron visualmente las páginas PDF 1–15 y se cotejó la estructura de la extracción, los encabezados y los cuatro gráficos; no se certifica una comparación carácter por carácter.

| Página(s) | Resultado |
|---|---|
| 1 | Portada conservada; discrepancia de versión registrada. |
| 2–5 | Secciones 16.1–16.4.2; párrafos y cálculo de poleo preservados. |
| 6 | Circuito de nivel/flanco clasificado en circuitos; lista de atención recuperada. |
| 7–9 | Secciones de atención e identificación, incluyendo las dos topologías; etiquetas fragmentadas retiradas del texto, siguen en las figuras originales. |
| 10 | Recorte original incompleto (conservado en diagramas); reconstrucción SVG del OR cableado a partir de la página completa. Se mantiene el enlace al original. |
| 11–13 | Enmascaramiento, deshabilitación y prioridades; ecuación y listas recuperadas. |
| 14–15 | Contexto, máquina dedicada/no dedicada y estrategias de programación. |

Pendiente: verificación textual exhaustiva, comprobación de legibilidad a tamaño de impresión, revisión de énfasis y continuidad de párrafos entre páginas. No se declara capítulo terminado ni se modifican afirmaciones de la Nota sin anotación separada.

## Verificación de retención textual

Comparación normalizada contra el Markdown del commit 38c33b3: **15/15 páginas coincidentes**, descontando encabezados/pies repetidos, espacios, marcas Markdown, viñetas y etiquetas de las figuras 8–10. Esta prueba verifica que la edición no eliminó prosa extraída; no certifica que la extracción reproduzca cada carácter del PDF.

Los recortes de las páginas 6, 8 y 9 se inspeccionaron también de forma individual. El circuito de la pág. 6 es legible. Las figuras 8 y 9 tienen etiquetas partidas en el PDF original, por lo que se incorporan reconstrucciones vectoriales (SVG) con texto legible. Se conservan los PNG originales y las imágenes de página completa en verificaciones/paginas/. La figura temporal de pág. 10 es también una reconstrucción. Se debe validar la maquetación de todas las figuras durante la compilación final.
