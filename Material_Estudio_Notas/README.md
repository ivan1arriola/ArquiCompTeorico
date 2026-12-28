# Notas de Teórico en un solo volumen

[`Notas_de_Teorico_Arquitectura_de_Computadoras.pdf`](Notas_de_Teorico_Arquitectura_de_Computadoras.pdf): las 23 Notas de Teórico del curso (`Material_Curso/Temario/`) reunidas en un PDF, en el orden del temario. Es una **copia fiel**: el texto de cada Nota, palabra por palabra, con todas sus figuras y tablas, sin aportes, resúmenes ni correcciones.

## Fuente editable

- `capitulos/*.md`: una Nota por archivo, en Markdown. Cada página del original está marcada con `<!-- Nota NN, p. N -->`.
- `capitulos/img/<Nota>/`: las figuras, recortadas del PDF original a 200 dpi (`nNN-pPPP-fig-KK.png`: Nota, página, número).
- `orden.txt` (orden del temario) y `libro.yaml` (portada y opciones).
- Las cuentas armadas con texto suelto (divisiones, columnas de restos), el pseudocódigo en columnas de la Nota 8086 de 2011 y su índice se conservan como recorte, para no perder la disposición.

## Regenerar

Desde la raíz del repo:

```
python3 Herramientas/notas/convertir.py            # convierte las Notas que falten y coteja todas
python3 Herramientas/libro/md_a_pdf.py Material_Estudio_Notas   # arma el PDF (ReportLab)
```

`convertir.py` no sobrescribe un `.md` ya convertido salvo que se lo nombre (`convertir.py 05`), así que las ediciones a mano se conservan. Requiere `pymupdf`, `reportlab`, `Pillow` y `pandoc`.

## Control de fidelidad

[`verificaciones/cotejo.md`](verificaciones/cotejo.md) alinea, para cada Nota, el texto del PDF original (sin encabezado ni pie) con el del Markdown, letra por letra; el texto de las tablas se compara aparte y el que quedó dentro de un recorte se excluye. De 342 071 caracteres, quedan 109 por revisar: casi todos son tramos que cambiaron de lugar (subíndices, celdas o columnas leídas en otro orden). Los únicos agregados son los números de los índices de las diapositivas 8086 (que en el original van dentro de la viñeta) y un rótulo de Superescalares que aparece también dentro de su figura.
