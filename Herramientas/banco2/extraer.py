#!/usr/bin/env python3
"""Extrae de cada PDF de examen (letra + solución oficial) un flujo de elementos
(párrafos, líneas de código, figuras recortadas) en orden de lectura.
Uso: extraer.py <pdf> <salida.json> <dir_figuras>
"""
import sys, os, json, re
import pymupdf as fitz
from PIL import Image
from xml.sax.saxutils import escape

def es_cabecera(y0, y1, H, txt=""):
    return y1 < 0.075 * H or y0 > 0.93 * H

def rect_union(a, b):
    return [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])]

def cerca(a, b, m):
    return not (a[2] + m < b[0] or b[2] + m < a[0] or a[3] + m < b[1] or b[3] + m < a[1])

def figuras_pagina(p):
    W, H = p.rect.width, p.rect.height
    rs = []
    for im in p.get_image_info():
        b = list(im["bbox"])
        if (b[2] - b[0]) < 6 or (b[3] - b[1]) < 6: continue
        if es_cabecera(b[1], b[3], H): continue
        rs.append((b, True))
    for d in p.get_drawings():
        b = list(d["rect"])
        if es_cabecera(b[1], b[3], H): continue
        # fondos blancos de página completos
        if (b[2] - b[0]) > 0.95 * W and (b[3] - b[1]) > 0.9 * H: continue
        if d.get("fill") == (1.0, 1.0, 1.0) and not d.get("color"): continue
        rs.append((b, False))
    # agrupar
    grupos = []
    for b, es_img in rs:
        grupos.append([b[:], es_img, 1])
    cambio = True
    while cambio:
        cambio = False
        for i in range(len(grupos)):
            for j in range(i + 1, len(grupos)):
                if cerca(grupos[i][0], grupos[j][0], 6):
                    grupos[i][0] = rect_union(grupos[i][0], grupos[j][0]); grupos[i][1] |= grupos[j][1]; grupos[i][2] += grupos[j][2]
                    del grupos[j]; cambio = True; break
            if cambio: break
    out = []
    for b, es_img, n in grupos:
        w, h = b[2] - b[0], b[3] - b[1]
        if not es_img:
            if h < 14 or w < 25: continue          # subrayados, rayas, barras de fracción
            if n < 3 and (h < 20): continue
            if h > 0.75 * H: continue             # recuadro de página entera
        out.append(b)
    return out

def lineas_pagina(p):
    d = p.get_text("dict")
    ls = []
    for bl in d["blocks"]:
        if bl["type"] != 0: continue
        for ln in bl["lines"]:
            spans = [s for s in ln["spans"] if s["text"].strip() != "" or len(ln["spans"]) > 1]
            if not spans: continue
            ls.append(spans)
    return ls

def mono(font):
    f = font.lower()
    return any(k in f for k in ("courier", "mono", "consol", "lucida console"))

def construir_linea(spans):
    """spans de una línea visual (ordenados por x) -> (texto html, texto plano, x0, x1, y, es_mono, tam)"""
    spans = sorted(spans, key=lambda s: s["bbox"][0])
    tam = max(s["size"] for s in spans)
    base = max(s["bbox"][3] for s in spans if s["size"] >= tam - 0.5)
    grandes = [s for s in spans if s["size"] >= tam - 0.5]
    ymed = sum((s["bbox"][1] + s["bbox"][3]) / 2 for s in grandes) / len(grandes)
    html, plano, xprev = "", "", None
    cw = tam * 0.5
    for s in spans:
        t = s["text"]
        if xprev is not None:
            gap = s["bbox"][0] - xprev
            if gap > cw * 1.6:
                n = int(round(gap / cw))
                html += " " * min(n, 40); plano += " " * min(n, 40)
            elif gap > cw * 0.25 and not plano.endswith(" ") and not t.startswith(" "):
                html += " "; plano += " "
        e = escape(t)
        cy = (s["bbox"][1] + s["bbox"][3]) / 2
        pequeno = s["size"] < tam - 1.5
        sup = bool(s["flags"] & 1) or (pequeno and cy < ymed - tam * 0.12)
        sub = (not sup) and pequeno and cy > ymed + tam * 0.05
        if sup and t.strip(): e = "<super>%s</super>" % e
        elif sub and t.strip(): e = "<sub>%s</sub>" % e
        elif (s["flags"] & 16) and t.strip(): e = "<b>%s</b>" % e
        html += e; plano += t
        xprev = s["bbox"][2]
    x0 = min(s["bbox"][0] for s in spans); x1 = max(s["bbox"][2] for s in spans)
    y0 = min(s["bbox"][1] for s in spans); y1 = max(s["bbox"][3] for s in spans)
    ism = sum(len(s["text"]) for s in spans if mono(s["font"])) > 0.6 * max(1, len(plano))
    return dict(html=html, txt=plano, x0=x0, x1=x1, y0=y0, y1=y1, mono=ism, tam=tam)

def dentro(l, figs):
    for f in figs:
        cx, cy = (l["x0"] + l["x1"]) / 2, (l["y0"] + l["y1"]) / 2
        if f[0] - 2 <= cx <= f[2] + 2 and f[1] - 2 <= cy <= f[3] + 2: return True
        # línea mayormente dentro
        ix = max(0, min(l["x1"], f[2]) - max(l["x0"], f[0])); iy = max(0, min(l["y1"], f[3]) - max(l["y0"], f[1]))
        if ix * iy > 0.6 * (l["x1"] - l["x0"]) * (l["y1"] - l["y0"]): return True
    return False

def norm_cab(t):
    return re.sub(r"\d+", "#", re.sub(r"\s+", "", t.lower()))

def cabeceras_repetidas(doc):
    """Textos de la franja de cabecera/pie que se repiten en 2 o más páginas (encabezados reales)."""
    cuenta = {}
    for p in doc:
        H = p.rect.height
        vistos = set()
        for bl in p.get_text("dict")["blocks"]:
            if bl["type"] != 0: continue
            for ln in bl["lines"]:
                t = "".join(s["text"] for s in ln["spans"])
                y0, y1 = ln["bbox"][1], ln["bbox"][3]
                if t.strip() and es_cabecera(y0, y1, H): vistos.add(norm_cab(t))
        for t in vistos: cuenta[t] = cuenta.get(t, 0) + 1
    return {t for t, n in cuenta.items() if n >= 2}

def main(pdf, salida, dfig):
    os.makedirs(dfig, exist_ok=True)
    doc = fitz.open(pdf)
    repetidas = cabeceras_repetidas(doc)
    base = os.path.splitext(os.path.basename(pdf))[0].replace(" ", "")
    elems = []
    nfig = 0
    for pn, p in enumerate(doc):
        W, H = p.rect.width, p.rect.height
        figs = figuras_pagina(p)
        # fusionar líneas visuales con misma línea base
        raw = []
        for spans in lineas_pagina(p):
            raw.extend(spans)
        raw.sort(key=lambda s: (-s["size"], s["bbox"][1]))
        vis = []  # cada línea: [y0, y1, spans]
        for s in raw:
            b = s["bbox"]; h = b[3] - b[1]
            mejor = None
            for v in vis:
                ov = min(v[1], b[3]) - max(v[0], b[1])
                if ov > 0.3 * min(h, v[1] - v[0]):
                    mejor = v; break
            if mejor is None: vis.append([b[1], b[3], [s]])
            else: mejor[2].append(s)
        vis.sort(key=lambda v: v[0])
        vis = [v[2] for v in vis]
        lins = []
        for v in vis:
            L = construir_linea(v)
            if not L["txt"].strip(): continue
            # sólo se descartan cabeceras y pies que se repiten (antes se perdía texto real al borde de la página)
            if es_cabecera(L["y0"], L["y1"], H) and (len(doc) == 1 or any(len(r) >= 6 and r in norm_cab(L["txt"]) for r in repetidas) or re.match(r"^\s*(P[aá]gina\s*)?\d+(\s*(de|/)\s*\d+)?\s*$", L["txt"])): continue
            if re.search(r"P[aá]gina \d+ de \d+\s*$", L["txt"]) or re.match(r"^\s*\d+\s*$", L["txt"]) and L["y0"] > 0.88 * H: continue
            # figuras: agrandar con rótulos que las tocan
            lins.append(L)
        # incluir en la figura los rótulos que caen dentro o muy pegados
        cambio = True
        while cambio:
            cambio = False
            for f in figs:
                for L in lins:
                    if dentro(L, [f]): continue
                    vert = min(L["y1"], f[3]) - max(L["y0"], f[1]) > 0.5 * (L["y1"] - L["y0"])
                    if vert and cerca([L["x0"], L["y0"], L["x1"], L["y1"]], f, 1.5) and (L["x1"] - L["x0"]) < 0.3 * W and not re.match(r"^\s*(Pregunta|Problema|Ejercicio|Soluci)", L["txt"]):
                        nf = rect_union(f, [L["x0"], L["y0"], L["x1"], L["y1"]])
                        if nf != f: f[:] = nf; cambio = True
        items = []
        for L in lins:
            if not dentro(L, figs) or re.match(r"^\s*(Pregunta|Problema|Ejercicio|Soluci[oó]n|Respuesta)\s*\d*\s*[):.]?\s*$", L["txt"]): items.append(("t", L["y0"], L))
        for f in figs:
            nfig += 1
            fn = "%s_p%d_%d.png" % (base, pn + 1, nfig)
            clip = fitz.Rect(f[0] - 3, f[1] - 3, f[2] + 3, f[3] + 3) & p.rect
            pix = p.get_pixmap(clip=clip, dpi=150, alpha=False)
            ruta = os.path.join(dfig, fn); pix.save(ruta)
            im = Image.open(ruta).convert("RGB").quantize(colors=48, method=Image.Quantize.MEDIANCUT)
            im.save(ruta, optimize=True)
            items.append(("f", f[1], dict(png=fn, w=clip.width, h=clip.height)))
        items.sort(key=lambda it: it[1])
        for k, y, d in items:
            if k == "f": elems.append(dict(k="fig", **d, page=pn + 1))
            else: elems.append(dict(k="lin", page=pn + 1, **d))
    # márgenes izquierdo y derecho típicos
    xs = sorted(e["x0"] for e in elems if e["k"] == "lin")
    izq = xs[len(xs) // 10] if xs else 70
    x1s = sorted(e["x1"] for e in elems if e["k"] == "lin")
    der = x1s[int(len(x1s) * 0.9)] if x1s else 520
    json.dump(dict(pdf=pdf, izq=izq, der=der, elems=elems), open(salida, "w"), ensure_ascii=False, indent=0)
    print(base, len(elems), nfig)

if __name__ == "__main__":
    main(*sys.argv[1:4])
