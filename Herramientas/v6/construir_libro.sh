#!/usr/bin/env bash
# Construye el libro único (PDF + EPUB) a partir de libro.yaml y los capítulos listados en orden.
# Uso: Herramientas/v6/construir_libro.sh Material_Estudio_Libro
set -euo pipefail
aqui="$(cd "$(dirname "$0")" && pwd)"
dir="$(realpath "$1")"; cd "$dir"
base="$dir/Arquitectura_de_Computadoras_Libro"
titulo="$(grep -m1 '^title:' libro.yaml | sed 's/^title: *//; s/^"//; s/"$//')"
mapfile -t caps < <(grep -v '^\s*#' orden.txt | sed '/^\s*$/d; s|^|capitulos/|')
recursos="$dir:$aqui"
for cap in "${caps[@]}"; do
  [[ -f "$cap" ]] || { echo "Falta capítulo: $cap" >&2; exit 1; }
  recursos="$recursos:$dir/$(dirname "$cap")"
done
comunes=(--from markdown+fenced_divs+bracketed_spans+pipe_tables+grid_tables --toc --metadata-file=libro.yaml
  --lua-filter "$aqui/mermaid.lua" --lua-filter "$aqui/recuadros.lua" --highlight-style=tango --resource-path="$recursos")
pandoc "${comunes[@]}" --toc-depth=2 "${caps[@]}" -t html5 -s --mathml --embed-resources -c "$aqui/libro.css" \
  --metadata pagetitle="$titulo" -V lang=es -o "$base.html"
node "$aqui/imprimir.cjs" "$base.html" "$base.pdf" "$titulo"
epubcss="$(mktemp --suffix=.css)"; sed 's|url("fuentes/|url("../fonts/|' "$aqui/libro.css" > "$epubcss"
pandoc "${comunes[@]}" --toc-depth=2 "${caps[@]}" -t epub3 --split-level=1 --mathml --css "$epubcss" -V lang=es \
  $(for f in "$aqui"/fuentes/*.ttf; do printf -- '--epub-embed-font=%s ' "$f"; done) -o "$base.epub"
rm -f "$base.html" "$epubcss"
echo "EPUB: $base.epub"
