#!/usr/bin/env bash
# Banco de preguntas y problemas de exámenes (v2): PDF oficiales -> elementos -> ítems -> PDF.
# Uso (desde la raíz del repo): Herramientas/banco2/construir.sh   (requiere pymupdf, reportlab, fonttools)
set -euo pipefail
D="Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125"
B=Material_Estudio_Banco
T=$B/build
rm -rf "$T"; mkdir -p "$T/json" "$T/fig"
for f in "$D"/*/sol*.pdf; do
  python3 Herramientas/banco2/extraer.py "$f" "$T/json/$(basename "$f" .pdf).json" "$T/fig" > /dev/null
done
python3 Herramientas/banco2/segmentar.py "$T/json" "$T/items.json" > "$T/segmentos.txt"
python3 Herramientas/banco2/clasificar.py "$T/items.json" Material_Estudio_Preguntas/fuentes/temas "$T/clas.tsv"
python3 Herramientas/banco2/armar.py "$T/items.json" "$T/clas.tsv" "$T/fig" Material_Estudio_Preguntas/fuentes/temas \
  $B/fuentes/intro.md $B/fuentes/propias.md $B/Banco_Preguntas_y_Problemas_Examenes.pdf
