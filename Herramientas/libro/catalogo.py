#!/usr/bin/env python3
"""Extrae el arranque de cada pregunta/problema/ejercicio del catálogo de parciales y exámenes.
Salida TSV: archivo, ítem, primeras palabras de la letra."""
import re, subprocess, sys, pathlib
raiz = pathlib.Path(sys.argv[1])
pat = re.compile(r"^\s*(Pregunta|Problema|Ejercicio)\s*(\d+)\b[^\n]{0,40}$", re.M | re.I)
for pdf in sorted(raiz.rglob("*.pdf")):
    t = subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True, text=True).stdout
    vistos = set()
    ms = list(pat.finditer(t))
    for i, m in enumerate(ms):
        clave = (m.group(1).capitalize(), m.group(2))
        if clave in vistos: continue      # la solución repite el encabezado: queda la letra
        vistos.add(clave)
        fin = ms[i+1].start() if i + 1 < len(ms) else len(t)
        cuerpo = " ".join(t[m.end():fin].split())[:330]
        print(f"{pdf.relative_to(raiz)}\t{clave[0]} {clave[1]}\t{cuerpo}")
