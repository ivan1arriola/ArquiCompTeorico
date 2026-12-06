#!/usr/bin/env bash
# Genera PDF y EPUB de un documento V6.
# Uso: Herramientas/v6/construir.sh Material_Estudio_V6/NN_Nombre/NN_Nombre.md
set -euo pipefail
aqui="$(cd "$(dirname "$0")" && pwd)"
md="$(realpath "$1")"; dir="$(dirname "$md")"; base="${md%.md}"
titulo="$(grep -m1 '^title:' "$md" | sed 's/^title: *//; s/^"//; s/"$//')"
cd "$dir"
comunes=(--from markdown+fenced_divs+bracketed_spans+pipe_tables+grid_tables --toc --toc-depth=2 --number-sections
  --lua-filter "$aqui/mermaid.lua" --lua-filter "$aqui/recuadros.lua" --highlight-style=tango --resource-path="$dir:$aqui")
pandoc "${comunes[@]}" "$md" -t html5 -s --mathml --embed-resources -c "$aqui/libro.css" \
  --metadata pagetitle="$titulo" -V lang=es -o "$base.html"
node "$aqui/imprimir.cjs" "$base.html" "$base.pdf" "$titulo"
epubcss="$(mktemp --suffix=.css)"; sed 's|url("fuentes/|url("../fonts/|' "$aqui/libro.css" > "$epubcss"
pandoc "${comunes[@]}" "$md" -t epub3 --mathml --css "$epubcss" -V lang=es \
  $(for f in "$aqui"/fuentes/*.ttf; do printf -- '--epub-embed-font=%s ' "$f"; done) -o "$base.epub"
rm -f "$base.html" "$epubcss"
echo "EPUB: $base.epub"
