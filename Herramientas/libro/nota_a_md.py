#!/usr/bin/env python3
"""Borrador Markdown de una Nota de Teórico a partir de `pdftotext -layout`.
Uso: nota_a_md.py nota.pdf > borrador.md
Quita encabezados y pies, une renglones en párrafos, detecta títulos numerados y viñetas,
y marca cada página con <!-- p. N -->. El borrador se revisa a mano: las figuras se
reemplazan por recortes del PDF y las tablas se pasan a tablas Markdown."""
import re, subprocess, sys
pdf = sys.argv[1]
txt = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True).stdout
paginas = txt.split("\f")
basura = re.compile(r"^\s*(Arquitectura de Computadoras(\s+Notas de Te[oó]rico)?|Notas de Te[oó]rico|Instituto de Computaci[oó]n\s*-\s*Facultad de Ingenier[ií]a\s*-\s*UDELAR(\s+\d+)?|\d{1,3})\s*$")
titulo = re.compile(r"^\s*(\d{1,2}(?:\.\d{1,2}){0,3})\s{2,}(\S.*)$")
vineta = re.compile(r"^(\s*)([-•▪◦●○■□➢✓\-–])\s+(.*)$")
out = []
def emit(bloque):
    if bloque: out.append(bloque)
for n, pag in enumerate(paginas, 1):
    if n == 1 or not pag.strip():
        continue
    out.append(f"<!-- p. {n} -->")
    actual = None   # [tipo, nivel, texto, sangría]
    previo_sangria = 0
    for linea in pag.split("\n"):
        if basura.match(linea):
            continue
        if not linea.strip():
            if actual: emit(actual); actual = None
            continue
        sangria = len(linea) - len(linea.lstrip())
        m = titulo.match(linea)
        if m and len(m.group(2)) < 90:
            if actual: emit(actual)
            prof = m.group(1).count(".")
            emit(["h", prof, f"{m.group(1)} {m.group(2).strip()}", sangria]); actual = None
            continue
        v = vineta.match(linea)
        if v:
            if actual: emit(actual)
            ind = len(v.group(1))
            nivel = 0 if ind <= 14 else (1 if ind <= 22 else 2)
            actual = ["li", nivel, v.group(3).strip(), ind]
            continue
        t = linea.strip()
        if actual and actual[0] in ("p", "li"):
            nuevo = actual[0] == "p" and sangria >= 5 and previo_sangria <= 2
            if not nuevo:
                sep = "" if actual[2].endswith("-") and t[:1].islower() else " "
                actual[2] = actual[2] + sep + t
                previo_sangria = sangria
                continue
            emit(actual)
        actual = ["p", 0, t, sangria]
        previo_sangria = sangria
    if actual: emit(actual)
res = []
for b in out:
    if isinstance(b, str):
        res.append(b); continue
    tipo, nivel, texto, _ = b
    texto = re.sub(r"\s{2,}", " ", texto)
    if tipo == "h":
        res.append("#" * (nivel + 2) + " " + texto)
    elif tipo == "li":
        res.append("    " * nivel + "- " + texto)
    else:
        res.append(texto)
md = ""
for i, r in enumerate(res):
    es_li = r.lstrip().startswith("- ")
    prev_li = i > 0 and res[i-1].lstrip().startswith("- ")
    md += ("\n" if es_li and prev_li else "\n\n") + r
print(md.strip())
