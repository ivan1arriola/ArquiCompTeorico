#!/usr/bin/env bash
# Recorta una región de una página de PDF (fracciones 0–1 de ancho/alto) a PNG de 200 ppp.
# Uso: recorte.sh nota.pdf página x0 y0 x1 y1 salida.png
set -euo pipefail
pdf=$1; p=$2; x0=$3; y0=$4; x1=$5; y1=$6; out=$7; r=200
read W H < <(python3 -c "print(round(8.2677*$r), round(11.6929*$r))")
X=$(python3 -c "print(round($x0*$W))"); Y=$(python3 -c "print(round($y0*$H))")
Wc=$(python3 -c "print(round(($x1-$x0)*$W))"); Hc=$(python3 -c "print(round(($y1-$y0)*$H))")
pdftoppm -r $r -f $p -l $p -x $X -y $Y -W $Wc -H $Hc -png -singlefile "$pdf" "${out%.png}"
convert "$out" -trim +repage -bordercolor white -border 12 "$out"
