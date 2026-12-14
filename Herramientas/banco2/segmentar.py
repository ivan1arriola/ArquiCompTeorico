#!/usr/bin/env python3
"""Corta el flujo de cada examen en preguntas y problemas (letra + solución oficial).
Uso: segmentar.py <dir_json> <salida.json>"""
import json, re, sys, glob, os

# Exámenes: archivo -> (año, mes, día o None, etiqueta)
FECHAS = {}
HEAD = re.compile(r"^\s*((?:Soluci[oó]n|Respuesta)(?:\s+(?:a\s+la\s+|de\s+la\s+|del\s+|al\s+)?)?\s*)?(Pregunta|Problema|Ejercicio)\s*(\d+)\s*([):.]?)\s*(.*)$", re.I)
BARE = re.compile(r"^\s*(Soluci[oó]n(\s+Preguntas)?|Respuesta)\s*:?\s*$", re.I)

# Correcciones de encabezados mal numerados en los PDF: archivo -> {(ocurrencia de 'Tipo N' textual, índice de aparición): nuevo}
REN = {
    "solExAC202512": {("Problema", 21, 0): ("Problema", 1)},
    "solExAC202607": {("Problema", 3, 0): ("Problema", 2)},
    "solExAC201612": {("Problema", 1, 1): ("Problema", 2)},
    "solExAC202307": {("Ejercicio", 2, 0): ("Problema", 1), ("Ejercicio", 2, 1): ("Problema", 2)},
    "solExArqComp20111223": {("Problema", 1, 0): None, ("Problema", 2, "*"): ("Problema", 1), ("Problema", 3, "*"): ("Problema", 2)},
    "solExAC20120217": {("Problema", 1, 0): None, ("Problema", 2, "*"): ("Problema", 1), ("Problema", 3, "*"): ("Problema", 2)},
}
CORTE = {"solExArqComp20111223": {("Problema", 2): 142}}  # archivo -> {(tipo, n): índice de elemento donde empieza la solución sin rótulo}
WEB = {"solExAC202102", "solSimExAC202102"}  # ejercicios mixtos (web/papel)

def segmentar(nombre, d):
    items = {}  # (tipo, n) -> {"letra": [], "sol": []}
    cont = {}
    cur = None
    corte = CORTE.get(nombre, {})
    for idx, e in enumerate(d["elems"]):
        for kk, v in corte.items():
            if idx == v: items.setdefault(kk, {"letra": [], "sol": []}); cur = (kk, "sol")
        if e["k"] == "lin":
            t = re.sub(r"\s+", " ", e["txt"]).strip()
            m = HEAD.match(t)
            ok = False
            if m:
                resto = m.group(5)
                ok = (resto == "" or resto.startswith("(") or m.group(4) in ")" ":" or e["html"].startswith("<b>") or m.group(1)) and len(t) < 200
                if m.group(2).lower() == "pregunta" and resto and not (m.group(4) or e["html"].startswith("<b>") or m.group(1)):
                    ok = False
            if ok:
                tipo = m.group(2).capitalize(); n = int(m.group(3))
                k = (tipo, n); c = cont.get(k, 0); cont[k] = c + 1
                ren = REN.get(nombre, {})
                if (tipo, n, c) in ren or (tipo, n, "*") in ren:
                    r = ren.get((tipo, n, c), ren.get((tipo, n, "*")))
                    if r is None:
                        cur = None; continue
                    tipo, n = r
                if tipo == "Ejercicio" and nombre not in WEB: tipo = "Problema"
                key = (tipo, n)
                it = items.setdefault(key, {"letra": [], "sol": []})
                parte = "sol" if (m.group(1) or it["letra"]) else "letra"
                cur = (key, parte)
                resto = m.group(5)
                if resto and m.group(4) in ")" ":" and not resto.startswith("("):
                    e2 = dict(e); e2["html"] = resto; e2["txt"] = resto
                    it[parte].append(e2)
                elif resto.startswith("("):
                    it.setdefault("nota", resto)
                continue
            mr = re.match(r"^\s*Respuesta\s+(\d)\s*:?\s*$", t)
            if mr:
                key = ("Pregunta", int(mr.group(1))); items.setdefault(key, {"letra": [], "sol": []}); cur = (key, "sol"); continue
            if BARE.match(t):
                if cur and cur[1] == "letra": cur = (cur[0], "sol")
                continue
            if re.match(r"^\s*Soluci[oó]n (del )?[Ee]xamen", t): continue
        if cur is None: continue
        e = dict(e); e["i"] = idx
        items[cur[0]][cur[1]].append(e)
    return items

def main(dj, salida):
    out = {}
    for f in sorted(glob.glob(os.path.join(dj, "*.json"))):
        nombre = os.path.basename(f)[:-5]
        d = json.load(open(f))
        its = segmentar(nombre, d)
        out[nombre] = {"%s %d" % k: v for k, v in sorted(its.items())}
        out[nombre]["_meta"] = {"izq": d["izq"], "der": d["der"]}
        print(nombre.ljust(22), " ".join("%s%d:%d/%d" % (k[0][:2], k[1], len(v["letra"]), len(v["sol"])) for k, v in sorted(its.items())))
    json.dump(out, open(salida, "w"), ensure_ascii=False)

if __name__ == "__main__":
    main(*sys.argv[1:3])
