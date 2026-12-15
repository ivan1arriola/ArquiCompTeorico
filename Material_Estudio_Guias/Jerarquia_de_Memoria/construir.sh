#!/usr/bin/env bash
# Genera Notas_Jerarquia_de_Memoria.pdf desde parte*.md (pandoc + Chromium de Playwright). Solo PDF.
# Uso: Material_Estudio_Guias/Jerarquia_de_Memoria/construir.sh
set -euo pipefail
cd "$(dirname "$0")"
h=../../Herramientas/v6
python3 figuras.py >/dev/null
python3 -I verificacion/verificar.py >/dev/null
for f in parte1.md parte2.md parte3.md; do cat "$f"; printf "\n\n"; done > Notas_Jerarquia_de_Memoria.md
pandoc --from markdown+fenced_divs+bracketed_spans+pipe_tables --toc --toc-depth=2 --number-sections \
  --lua-filter $h/recuadros.lua --highlight-style=tango --resource-path=".:$h" \
  Notas_Jerarquia_de_Memoria.md -t html5 -s --mathml --embed-resources -c $h/libro.css -c extra.css \
  --metadata pagetitle="Jerarquía de memoria" -V lang=es -o Notas_Jerarquia_de_Memoria.html
node $h/imprimir.cjs Notas_Jerarquia_de_Memoria.html Notas_Jerarquia_de_Memoria.pdf "Jerarquía de memoria"
rm -f Notas_Jerarquia_de_Memoria.html
