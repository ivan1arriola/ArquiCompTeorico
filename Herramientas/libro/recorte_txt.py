#!/usr/bin/env python3
"""Recorta (también con y:N en puntos para desde/hasta) una franja de una página de PDF entre dos textos (incluidos), a 200 dpi.
Uso: recorte_txt.py nota.pdf PAGINA "texto desde" "texto hasta" salida.png [x0 x1] [margen_arriba margen_abajo]
PAGINA empieza en 1. "texto hasta" puede ser "-" (solo la línea de "desde").
Imprime el ancho relativo sugerido (porcentaje del ancho de texto) para {width=..%}."""
import sys
import pymupdf

pdf, pag, desde, hasta, out = sys.argv[1:6]
extra = [float(x) for x in sys.argv[6:]]
p = pymupdf.open(pdf)[int(pag) - 1]
def y(t): return pymupdf.Rect(0, float(t[2:]), 0, float(t[2:]))
a = [y(desde)] if desde.startswith("y:") else p.search_for(desde)
if not a: sys.exit("no encuentro: " + desde)
r0 = a[0]
if hasta == "-": r1 = r0
elif hasta.startswith("y:"): r1 = y(hasta)
else:
    b = [r for r in p.search_for(hasta) if r.y0 >= r0.y0 - 1]
    if not b: sys.exit("no encuentro: " + hasta)
    r1 = b[0]
x0, x1 = (extra[0], extra[1]) if len(extra) >= 2 else (66, p.rect.width - 66)
m0, m1 = (extra[2], extra[3]) if len(extra) >= 4 else (3, 4)
clip = pymupdf.Rect(x0, r0.y0 - m0, x1, r1.y1 + m1)
pix = p.get_pixmap(dpi=200, clip=clip)
pix.save(out)
from PIL import Image, ImageChops, ImageOps
im = Image.open(out).convert("RGB")
caja = ImageChops.difference(im, Image.new("RGB", im.size, "white")).point(lambda v: 255 if v > 40 else 0).getbbox()
if caja:
    im = im.crop((max(0, caja[0] - 12), max(0, caja[1] - 8), min(im.width, caja[2] + 12), min(im.height, caja[3] + 8)))
im.save(out)
print(min(100, round(100 * im.width * 72 / 200 / (p.rect.width - 144))))
