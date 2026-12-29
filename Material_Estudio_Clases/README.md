# Lo que se dijo en clase

[`Lo_que_se_dijo_en_clase.pdf`](Lo_que_se_dijo_en_clase.pdf): lo que el docente dijo en las 21 clases de teórico de 2022 (OpenFING) y no está en las Notas, ordenado por Nota. Complementa la copia de las Notas y no la modifica.

## Fuente editable

- `capitulos/*.md`: un archivo por Nota, más `inicio.md` (cómo leerlo) y `00_curso.md` (corrección y consejos).
- `orden.txt` y `libro.yaml`: orden de los capítulos y portada.
- Cada dato lleva su origen, por ejemplo `[17 · 1:33:10]`: clase 17, hora 1:33:10 de la transcripción en [`Material_Curso/OpenFING/Teorico_2022/`](../Material_Curso/OpenFING/Teorico_2022/).
- Lo que no se dijo en clase está marcado con «agregado» u «observación propia».

## Regenerar y verificar

Desde la raíz del repo (requiere `reportlab`, `fonttools`, `Pillow` y `pandoc`):

```
python3 Herramientas/libro/md_a_pdf.py Material_Estudio_Clases
python3 Material_Estudio_Clases/verificaciones/verificar_citas.py
```

[`verificaciones/citas.tsv`](verificaciones/citas.tsv) guarda la frase textual que respalda cada marca. El segundo comando comprueba que la frase esté en la transcripción, en ese minuto. Comprueba el origen; no reemplaza la lectura del contenido.

## Límites

- Son transcripciones automáticas: puede haber palabras mal reconocidas y no se ve el pizarrón.
- La clase 21 tiene tramos sin texto útil.
- No incluye las clases de 2014.
