#!/usr/bin/env python3
"""Comprueba citas.tsv: cada frase tiene que estar en el .vtt de su clase, en el minuto indicado.

Uso (desde la raíz del repo): python3 Material_Estudio_Clases/verificaciones/verificar_citas.py
"""
import csv, glob, os, re, unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
VTT = os.path.join(AQUI, "../../Material_Curso/OpenFING/Teorico_2022/vtt_originales/2022_clase_%s_*.vtt")
CAPS = os.path.join(AQUI, "../capitulos/%s.md")

def palabras(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.findall(r"[a-z0-9]+", s)

clases = {}
def cargar(n):
    """Texto de la clase sin espacios ni tildes, con la marca de tiempo de cada palabra."""
    if n not in clases:
        t, txt, idx = None, "", []
        for l in open(glob.glob(VTT % n)[0], encoding="utf-8"):
            m = re.match(r"(?:(\d+):)?(\d+):(\d+)[.,]\d+ -->", l)
            if m: t = "%d:%02d:%02d" % (int(m[1] or 0), int(m[2]), int(m[3])); continue
            if t is None or not l.strip() or l.strip().isdigit(): continue
            for w in palabras(l): idx.append((len(txt), t)); txt += w
        clases[n] = (txt, idx)
    return clases[n]

def buscar(n, frase):
    txt, idx = cargar(n)
    a = txt.find("".join(palabras(frase)))
    return None if a < 0 else [t for p, t in idx if p <= a][-1]

if __name__ == "__main__":
    mal = total = 0
    for f in csv.DictReader(open(os.path.join(AQUI, "citas.tsv"), encoding="utf-8"), delimiter="\t"):
        total += 1
        t = buscar(f["clase"], f["frase"])
        marca = "[%s\u00a0·\u00a0%s]" % (f["clase"], f["minuto"])
        if t != f["minuto"]: mal += 1; print("No coincide:", f, t)
        elif marca not in open(CAPS % f["capitulo"], encoding="utf-8").read(): mal += 1; print("Falta en el capítulo:", f)
    print("%d citas, %d con problemas" % (total, mal))
