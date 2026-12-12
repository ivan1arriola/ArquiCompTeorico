#!/usr/bin/env bash
# Genera Guia_8086_C_ROM.pdf y .epub desde parte*.md (pandoc + Chromium de Playwright).
# Uso: Material_Estudio_Guias/8086_C_ROM/construir.sh
set -euo pipefail
cd "$(dirname "$0")"
h=../../Herramientas/v6
python3 figuras.py >/dev/null
for f in parte1.md parte1b.md parte2.md parte3.md parte4.md; do cat "$f"; printf "\n\n"; done > Guia_8086_C_ROM.md
comunes=(--from markdown+fenced_divs+bracketed_spans+pipe_tables --toc --toc-depth=2 --number-sections
  --lua-filter $h/recuadros.lua --highlight-style=tango --resource-path=".:$h")
pandoc "${comunes[@]}" Guia_8086_C_ROM.md -t html5 -s --mathml --embed-resources -c $h/libro.css -c extra.css \
  --metadata pagetitle="8086, C y ROM" -V lang=es -o Guia_8086_C_ROM.html
node $h/imprimir.cjs Guia_8086_C_ROM.html Guia_8086_C_ROM.pdf "Guía 8086 · C · ROM"
epubcss="$(mktemp --suffix=.css)"; cat $h/libro.css extra.css | sed 's|url("fuentes/|url("../fonts/|' > "$epubcss"
pandoc "${comunes[@]}" Guia_8086_C_ROM.md -t epub3 --mathml --css "$epubcss" -V lang=es \
  $(for f in $h/fuentes/*.ttf; do printf -- '--epub-embed-font=%s ' "$f"; done) -o Guia_8086_C_ROM.epub
rm -f "$epubcss" Guia_8086_C_ROM.html
