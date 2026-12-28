#!/usr/bin/env python3
"""Propone tema para cada pregunta/problema (palabras clave + banco anterior). Salida TSV editable.
Uso: clasificar.py <items.json> <dir_temas_banco_anterior> <salida.tsv>"""
import json, re, sys, os, glob
FILE2YM = lambda f: re.search(r"(\d{4})(\d{2})", f.replace("ArqComp1", "").replace("AC2", "AC")).groups()
def ym(f):
    m = re.search(r"(20\d\d)(\d\d)(\d\d)?", f.replace("solExAC22013", "solExAC2013"))
    return m.group(1), m.group(2)
items = json.load(open(sys.argv[1]))
cur = {}
for tf in glob.glob(os.path.join(sys.argv[2], "T*.md")):
    t = os.path.basename(tf)[:3]
    for h in re.findall(r"^### Examen (.*)$", open(tf).read(), re.M):
        m = re.match(r"(?:(\d\d)/)?(\d\d)/(\d{4}) · Pregunta (\d)", h)
        cur.setdefault((m.group(3), m.group(2), int(m.group(4))), t)
KW_T = [("T08", r"interrup|E/S|controlador de|DMA"), ("T07", r"8086|segment|ES:|DS:|assembler|registros? (IP|FLAGS)"),
        ("T10", r"cach|localidad|hit|reemplazo|sustituci"), ("T09", r"pipeline|hazard|salto"),
        ("T04", r"ROM|RAM|refres"), ("T05", r"flip|FF |m[aá]quina de estados|contador|secuencial"),
        ("T02", r"Hamming|distancia|paridad|BCD|Gray"), ("T01", r"punto flotante|IEEE|complemento|base \d|representaci|desplazamiento"),
        ("T03", r"Karnaugh|multiplexor|decodificador|NAND|compuerta|booleana|combinatori"), ("T06", r"")]
KW_P = [("PC", r"\bROMs?\b"), ("PB", r"interrup|procesador dedicado|microcontrolador|microprocesador|puerto|controlador dedicado|sistema de control basado|basado en un procesador"),
        ("PD", r"flip|FF|m[aá]quina de estados|Moore|Mealy|metodolog|circuito"), ("PA", r"8086|assembler|ensamblador|compil"), ("PE", r"")]
out = []
for f, its in items.items():
    if f.startswith("solSim"): continue
    y, m = ym(f)
    for k, v in its.items():
        if k.startswith("_"): continue
        tipo, n = k.split(); n = int(n)
        txt = " ".join(e.get("txt", "") for e in v["letra"])
        teor = tipo == "Pregunta" or (f == "solExAC202102" and n in (1, 3))
        if teor:
            t = cur.get((y, m, n))
            src = "banco" if t else "kw"
            if not t: t = next(c for c, r in KW_T if re.search(r, txt, re.I))
        else:
            t = next(c for c, r in KW_P if re.search(r, txt, re.I)); src = "kw"
        out.append((f, k, "T" if teor else "P", t, src, re.sub(r"\s+", " ", txt)[:110]))
with open(sys.argv[3], "w") as o:
    for r in out: o.write("\t".join(r) + "\n")
