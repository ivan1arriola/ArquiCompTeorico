#!/usr/bin/env python3
"""Nota de Teórico (PDF) → Markdown editable, copia fiel del texto con sus figuras y tablas.

Uso: nota_md.py nota.pdf ID dir_figuras prefijo_md [--diapositivas] [--margenes ARRIBA ABAJO] > nota.md

- Texto: párrafos, viñetas, títulos numerados (##, ###, ####), negrita, cursiva,
  superíndices (^x^) y subíndices (~x~). Fuente Symbol y acentos de LaTeX traducidos a Unicode.
- Figuras: imágenes y dibujos vectoriales (con sus rótulos) recortados del PDF a 200 dpi.
  Se descartan los elementos que se repiten en casi todas las páginas (logos, barras).
- Tablas: las que detecta PyMuPDF pasan a tablas Markdown.
- --diapositivas: cada página es una diapositiva; su título va como ####.
- Cada página se marca con <!-- ID, p. N -->, invisible en el PDF.
El resultado se coteja contra el PDF con Herramientas/libro/cotejo_notas.py."""
import os, re, sys
from collections import Counter
import pymupdf

SYMBOL = {0x20: " ", 0x21: "!", 0x22: "∀", 0x23: "#", 0x24: "∃", 0x25: "%", 0x26: "&", 0x27: "∋", 0x28: "(", 0x29: ")",
          0x2a: "∗", 0x2b: "+", 0x2c: ",", 0x2d: "−", 0x2e: ".", 0x2f: "/", 0x3a: ":", 0x3b: ";", 0x3c: "<", 0x3d: "=",
          0x3e: ">", 0x3f: "?", 0x40: "≅", 0x41: "Α", 0x42: "Β", 0x43: "Χ", 0x44: "Δ", 0x45: "Ε", 0x46: "Φ", 0x47: "Γ",
          0x48: "Η", 0x49: "Ι", 0x4b: "Κ", 0x4c: "Λ", 0x4d: "Μ", 0x4e: "Ν", 0x4f: "Ο", 0x50: "Π", 0x51: "Θ", 0x52: "Ρ",
          0x53: "Σ", 0x54: "Τ", 0x55: "Υ", 0x57: "Ω", 0x58: "Ξ", 0x59: "Ψ", 0x5a: "Ζ", 0x5b: "[", 0x5c: "∴", 0x5d: "]",
          0x5e: "⊥", 0x5f: "_", 0x61: "α", 0x62: "β", 0x63: "χ", 0x64: "δ", 0x65: "ε", 0x66: "φ", 0x67: "γ", 0x68: "η",
          0x69: "ι", 0x6a: "ϕ", 0x6b: "κ", 0x6c: "λ", 0x6d: "μ", 0x6e: "ν", 0x6f: "ο", 0x70: "π", 0x71: "θ", 0x72: "ρ",
          0x73: "σ", 0x74: "τ", 0x75: "υ", 0x77: "ω", 0x78: "ξ", 0x79: "ψ", 0x7a: "ζ", 0x7b: "{", 0x7c: "|", 0x7d: "}",
          0x7e: "∼", 0xa2: "′", 0xa3: "≤", 0xa5: "∞", 0xa7: "♣", 0xab: "↔", 0xac: "←", 0xad: "↑", 0xae: "→", 0xaf: "↓",
          0xb0: "°", 0xb1: "±", 0xb2: "″", 0xb3: "≥", 0xb4: "×", 0xb5: "∝", 0xb6: "∂", 0xb7: "•", 0xb8: "÷", 0xb9: "≠",
          0xba: "≡", 0xbb: "≈", 0xbc: "…", 0xbd: "|", 0xbe: "—", 0xc4: "⊗", 0xc5: "⊕", 0xc6: "∅", 0xc7: "∩", 0xc8: "∪",
          0xc9: "⊃", 0xca: "⊇", 0xcb: "⊄", 0xcc: "⊂", 0xcd: "⊆", 0xce: "∈", 0xcf: "∉", 0xd0: "∠", 0xd6: "√", 0xd7: "·",
          0xd8: "¬", 0xd9: "∧", 0xda: "∨", 0xdb: "⇔", 0xdc: "⇐", 0xdd: "⇑", 0xde: "⇒", 0xdf: "⇓", 0xe5: "∑", 0xf2: "∫"}
VINETAS = "•▪◦●○■□➢✓✔➤►§¨Ø"
ACENTOS = {"´": "\u0301", "˜": "\u0303", "¨": "\u0308"}
LIGADURAS = str.maketrans({"ﬁ": "fi", "ﬂ": "fl", "ﬀ": "ff", "ﬃ": "ffi", "ﬄ": "ffl"})


def traducir(texto, fuente):
    sym = "Symbol" in fuente
    out = []
    for ch in texto:
        o = ord(ch)
        if 0xF000 <= o <= 0xF0FF:
            o -= 0xF000
            if sym: out.append(SYMBOL.get(o, chr(o)))
            elif "Wingdings" in fuente: out.append("•")
            else: out.append(chr(o) if 0x20 <= o < 0x7f else "•")
        elif sym and o < 0x100: out.append(SYMBOL.get(o, ch))
        else: out.append(ch)
    return "".join(out).translate(LIGADURAS)


def acentos_latex(t):
    """'Introducci´on' → 'Introducción', 'Dise˜no' → 'Diseño', 'ı́' → 'í' (texto de LaTeX/beamer)."""
    import unicodedata
    t = re.sub(r"([´˜¨])\s?([aeiouAEIOUnNıy])", lambda m: m.group(2).replace("ı", "i") + ACENTOS[m.group(1)], t)
    t = t.replace("ı", "i")
    return unicodedata.normalize("NFC", t)


def escapar(t):
    return re.sub(r"([\\`*_\[\]<>#^~|$])", r"\\\1", t)


def es_mono(f): return any(k in f for k in ("Courier", "Mono", "Consolas", "Lucida Console", "CMTT"))


def es_negrita(s): return bool(s["flags"] & 16) or any(k in s["font"] for k in ("Bold", "CMSSBX", "CMBX"))


def es_cursiva(s): return bool(s["flags"] & 2) or any(k in s["font"] for k in ("Italic", "Oblique", "CMSSI", "CMTI"))


def clave(r): return (round(r.x0 / 3), round(r.y0 / 3), round(r.x1 / 3), round(r.y1 / 3))


class Conversor:
    def __init__(self, pdf, ident, dir_fig, prefijo, diapositivas=False, margenes=None, entre=None, paginas_imagen=()):
        self.doc = pymupdf.open(pdf)
        self.ident, self.dir_fig, self.prefijo, self.diapo = ident, dir_fig, prefijo, diapositivas
        os.makedirs(dir_fig, exist_ok=True)
        self.nfig = 0
        self.entre, self.paginas_imagen = entre, set(paginas_imagen)
        self.en_figura = []  # líneas de texto que quedaron dentro de un recorte
        self.recortes = []
        self.tablas = []      # (página, bbox) de cada tabla convertida   # (página 0-based, Rect) de cada figura, para el cotejo
        self.arriba, self.abajo = margenes if margenes else ((0, 0) if diapositivas else (58, 62))
        self.cuerpo, self.izq, self.xmax = self.medidas()
        self.repetidos = self.elementos_repetidos()

    def medidas(self):
        tam, x0, x1 = Counter(), Counter(), []
        for p in self.doc:
            for b in p.get_text("dict")["blocks"]:
                for l in b.get("lines", []):
                    for s in l["spans"]: tam[round(s["size"])] += len(s["text"])
                    if len("".join(s["text"] for s in l["spans"])) > 25:
                        x0[round(l["bbox"][0])] += 1; x1.append(l["bbox"][2])
        x1.sort()
        return (tam.most_common(1)[0][0] if tam else 11, min(x0.most_common(3))[0] if x0 else 72,
                x1[int(0.95 * (len(x1) - 1))] if x1 else 520)

    def elementos_repetidos(self):
        c = Counter()
        n = len(self.doc)
        for p in self.doc:
            vistos = set()
            for b in p.get_text("dict")["blocks"]:
                if b["type"] == 1: vistos.add(("i",) + clave(pymupdf.Rect(b["bbox"])))
            for d in p.get_drawings(): vistos.add(("d",) + clave(d["rect"]))
            c.update(vistos)
        return {k for k, v in c.items() if n >= 5 and v >= 0.4 * n}

    # ---------- regiones de figura y tabla ----------
    def imagenes(self, p):
        out = []
        for b in p.get_text("dict")["blocks"]:
            if b["type"] == 1:
                r = pymupdf.Rect(b["bbox"])
                if ("i",) + clave(r) in self.repetidos: continue
                out.append(r)
        return out

    def regiones(self, p, lineas):
        H = p.rect.height
        figs = [r for r in self.imagenes(p) if r.width > 9 or r.height > 9]
        area = abs(p.rect)
        dib = [d for d in p.get_drawings() if ("d",) + clave(d["rect"]) not in self.repetidos
               and not (len(d["items"]) == 1 and d["items"][0][0] == "re" and abs(d["rect"]) > 0.2 * area)   # fondos y cajas de texto
               and d["rect"].y1 > self.arriba and d["rect"].y0 < H - self.abajo]
        try:
            grupos = p.cluster_drawings(drawings=dib, x_tolerance=6, y_tolerance=6) if dib else []
        except Exception:
            grupos = []
        tablas = []
        try:
            for t in p.find_tables().tables:
                if t.row_count >= 2 and t.col_count >= 2: tablas.append(t)
        except Exception:
            pass
        trects = [pymupdf.Rect(t.bbox) for t in tablas]
        for g in grupos:
            g = pymupdf.Rect(g)
            if g.width < 25 and g.height < 25: continue
            if g.height < 3 or g.width < 3: continue          # subrayados y filetes
            if any(abs(g & t) > 0.3 * abs(g) for t in trects): continue
            figs.append(g)
        if not self.diapo: figs += self.disposiciones(lineas, figs + trects)
        if self.entre:   # p. ej. el pseudocódigo entre "Lógica:" y "Descripción:"
            a, b = self.entre
            for ra in p.search_for(a):
                fin = [rb for rb in p.search_for(b) if rb.y0 > ra.y1]
                if fin: figs.append(pymupdf.Rect(ra.x0, ra.y0 - 1, self.xmax + 20, fin[0].y0 - 2))
        if p.number + 1 in self.paginas_imagen:
            figs = [pymupdf.Rect(self.izq - 30, self.arriba, p.rect.width - self.izq + 30, p.rect.height - self.abajo)]
            return figs, []
        figs = self.unir(figs)
        # rótulos: las líneas cortas que tocan la figura se incorporan a ella
        cambio = True
        while cambio:
            cambio = False
            for i, f in enumerate(figs):
                m = 2 if self.diapo else 7
                g = pymupdf.Rect(f.x0 - 4, f.y0 - m, f.x1 + 4, f.y1 + m)
                for l in lineas:
                    r = l["rect"]
                    if f.contains(r): continue
                    toca = g.intersects(r) and r.width < 0.8 * (self.xmax - self.izq) and abs(r & g) > (0.6 if self.diapo else 0.3) * abs(r)
                    # líneas cortas a la misma altura que la figura (cuentas, rótulos, ecuaciones en línea)
                    banda = min(r.y1, f.y1) - max(r.y0, f.y0) > 0.5 * r.height and r.width < 0.6 * (self.xmax - self.izq) \
                        and not self.diapo
                    if toca or banda:
                        figs[i] = f | r; f = figs[i]; cambio = True
            if cambio: figs = self.unir(figs)
        figs = [f for f in figs if not any(abs(f & t) > 0.3 * abs(f) for t in trects)]
        return figs, tablas

    def disposiciones(self, lineas, figs):
        """Cuentas armadas con texto suelto (divisiones, columnas de restos, sumas en vertical): tres o más
        líneas cortas seguidas, o líneas con huecos grandes entre palabras. Se recortan como figura."""
        ancho = self.xmax - self.izq
        def suelta(l):
            r = l["rect"]
            if any(f.intersects(r) for f in figs): return False
            t = "".join(traducir(s["text"], s["font"]) for s in l["spans"]).strip()
            if l["spans"][0]["font"].startswith(("Wingdings", "Symbol")): return False
            if not t or t[:1] in VINETAS or re.match(r"^\d+(\.\d+)*\s+[A-ZÁÉÍÓÚ]", t): return False
            if t.endswith(":") or len(t) > 45: return False
            if len(re.findall(r"[A-Za-zÁÉÍÓÚáéíóúñ]{3,}", t)) >= 3: return False      # es prosa, no una cuenta
            huecos = sum(1 for a, b in zip(l["spans"], l["spans"][1:]) if b["bbox"][0] - a["bbox"][2] > 14)
            return r.width < 0.4 * ancho or huecos >= 2
        out, corrida = [], []
        for l in lineas:
            if suelta(l) and (not corrida or l["rect"].y0 - corrida[-1]["rect"].y1 < 1.6 * l["rect"].height):
                corrida.append(l); continue
            if len(corrida) >= 3: out.append(self.unir([c["rect"] for c in corrida] + [pymupdf.Rect(corrida[0]["rect"]) | corrida[-1]["rect"]])[0])
            corrida = [l] if suelta(l) else []
        if len(corrida) >= 3: out.append(pymupdf.Rect(corrida[0]["rect"]) | corrida[-1]["rect"] | self.unir([c["rect"] for c in corrida])[0])
        return out

    def por_columnas(self, p, items):
        """Diapositiva a dos columnas: primero la izquierda y después la derecha (el título queda arriba)."""
        W = p.rect.width
        def caja(it): return it[2]["rect"] if it[0] == "l" else (pymupdf.Rect(it[2].bbox) if it[0] == "t" else it[2])
        izq = [it for it in items if caja(it).x1 < W * 0.56]
        der = [it for it in items if caja(it).x0 > W * 0.44]
        if not izq or not der: return items
        y0 = max(min(caja(i).y0 for i in izq), min(caja(i).y0 for i in der))
        y1 = min(max(caja(i).y1 for i in izq), max(caja(i).y1 for i in der))
        if y1 - y0 < 30: return items
        arriba = [it for it in items if caja(it).y1 <= y0 + 2 and it not in izq + der or (it in izq + der and caja(it).y1 < y0 - 1)]
        resto = [it for it in items if it not in arriba]
        col = lambda it: 0 if (caja(it).x0 + caja(it).x1) / 2 < W / 2 else 1
        return arriba + sorted(resto, key=lambda it: (col(it), it[1]))

    @staticmethod
    def unir(rs):
        rs = [pymupdf.Rect(r) for r in rs]
        cambio = True
        while cambio:
            cambio = False
            for i in range(len(rs)):
                for j in range(i + 1, len(rs)):
                    a = pymupdf.Rect(rs[i].x0 - 3, rs[i].y0 - 3, rs[i].x1 + 3, rs[i].y1 + 3)
                    if a.intersects(rs[j]):
                        rs[i] = rs[i] | rs[j]; del rs[j]; cambio = True; break
                if cambio: break
        return rs

    def lineas(self, p):
        H = p.rect.height
        out = []
        for b in p.get_text("dict", flags=pymupdf.TEXT_PRESERVE_WHITESPACE)["blocks"]:
            for l in b.get("lines", []):
                spans = [s for s in l["spans"] if s["text"] != ""]
                if not spans or not "".join(s["text"] for s in spans).strip(): continue
                r = pymupdf.Rect(l["bbox"])
                if r.y1 < self.arriba or r.y0 > H - self.abajo: continue     # encabezado y pie
                if l["dir"][0] < 0.9: continue                                 # texto girado
                out.append({"rect": r, "spans": spans})
        out.sort(key=lambda l: (round(l["rect"].y1), l["rect"].x0))
        fus = []
        for l in out:   # Word parte una línea en varios bloques: se fusionan por línea base
            lejos = self.diapo and l["rect"].x0 - (fus[-1]["rect"].x1 if fus else 0) > 25
            if fus and not lejos and abs(fus[-1]["rect"].y1 - l["rect"].y1) < 2.5 and l["rect"].x0 >= fus[-1]["rect"].x1 - 8:
                if l["rect"].x0 - fus[-1]["rect"].x1 > 2:
                    fus[-1]["spans"].append(dict(l["spans"][0], text=" ", flags=0))
                fus[-1]["spans"] += l["spans"]; fus[-1]["rect"] |= l["rect"]
            else: fus.append(l)
        return fus

    def recortar(self, p, r):
        self.nfig += 1
        nombre = "%s-p%03d-fig-%02d.png" % (re.sub(r"\W+", "", self.ident.lower().replace("nota", "n")), p.number + 1, self.nfig)
        clip = pymupdf.Rect(r.x0 - 3, r.y0 - 3, r.x1 + 3, r.y1 + 3) & p.rect
        p.get_pixmap(dpi=200, clip=clip).save(os.path.join(self.dir_fig, nombre))
        self.recortes.append((p.number, tuple(clip)))
        ancho = min(100, max(4, round(100 * clip.width / (self.xmax - self.izq))))
        return "![](%s/%s){width=%d%%}" % (self.prefijo, nombre, ancho)

    # ---------- texto ----------
    def md_linea(self, l):
        spans = l["spans"]
        base = max(spans, key=lambda s: len(s["text"].strip()))
        tam, y = base["size"], base["origin"][1]
        piezas = []
        for s in spans:
            t = traducir(s["text"], s["font"])
            if not t: continue
            if s["flags"] & 1 or (s["size"] < 0.8 * tam and s["origin"][1] < y - 1.5): tipo = "sup"
            elif s["size"] < 0.8 * tam and s["origin"][1] > y + 0.5: tipo = "sub"
            else: tipo = ""
            neg, cur = es_negrita(s), es_cursiva(s)
            if not t.strip():
                if piezas and not tipo: piezas[-1][0] += t; continue   # el espacio sigue el estilo anterior
                neg = cur = False
            piezas.append([t, tipo, neg, cur])
        out, i = [], 0
        while i < len(piezas):
            t, tipo, neg, cur = piezas[i]
            j = i + 1
            while j < len(piezas) and piezas[j][1:] == [tipo, neg, cur]:
                t += piezas[j][0]; j += 1
            i = j
            if self.diapo: t = acentos_latex(t)
            if tipo in ("sup", "sub"):
                tt = t.strip()
                if tt:
                    m = "^" if tipo == "sup" else "~"
                    out.append(m + escapar(tt).replace(" ", "\\ ") + m)
                continue
            lead = t[: len(t) - len(t.lstrip())]; trail = t[len(t.rstrip()):]
            core = escapar(t.strip())
            if core and neg and cur: core = "***" + core + "***"
            elif core and neg: core = "**" + core + "**"
            elif core and cur: core = "*" + core + "*"
            out.append((" " if lead else "") + core + (" " if trail else ""))
        md = re.sub(r"[ \t]+", " ", "".join(out)).strip()
        md = re.sub(r"\*\* \*\*", " ", md)
        return md

    def info(self, l):
        spans = [s for s in l["spans"] if s["text"].strip()]
        texto = "".join(traducir(s["text"], s["font"]) for s in l["spans"]).strip()
        negrita = bool(spans) and all(es_negrita(s) for s in spans)
        tam = max((s["size"] for s in spans), default=0)
        mono = bool(spans) and all(es_mono(s["font"]) for s in spans)
        primero = spans[0] if spans else None
        vin = bool(primero) and (primero["text"].strip()[:1] in VINETAS or "Wingdings" in primero["font"]
                                 or ("Symbol" in primero["font"] and traducir(primero["text"], primero["font"]).strip() in ("•", "·")))
        return texto, negrita, tam, mono, vin

    def convertir(self):
        md = []
        for n, p in enumerate(self.doc, 1):
            lineas = self.lineas(p)
            if n == 1 and not self.diapo:
                md.append("<!-- %s, p. 1 (portada) -->" % self.ident); md.append("")
                md.append("::: portada")
                for l in lineas: md.append(self.md_linea(l)); md.append("")
                md.append(":::"); md.append("")
                continue
            figs, tablas = self.regiones(p, lineas)
            marcas = [r for r in self.imagenes(p) if r.width <= 9 and r.height <= 9]   # viñetas de beamer
            trects = [pymupdf.Rect(t.bbox) for t in tablas]
            items = []
            for l in lineas:
                r = l["rect"]
                if any(f.intersects(r) and abs(f & r) > 0.5 * abs(r) for f in figs):
                    self.en_figura.append((p.number, tuple(r))); continue
                if any(t.intersects(r) and abs(t & r) > 0.5 * abs(r) for t in trects): continue
                items.append(("l", r.y0, l))
            for f in figs: items.append(("f", f.y0, f))
            for t in tablas: items.append(("t", t.bbox[1], t))
            items.sort(key=lambda x: x[1])
            if self.diapo: items = self.por_columnas(p, items)
            md.append("<!-- %s, p. %d -->" % (self.ident, n)); md.append("")
            st = {"par": None, "codigo": None, "x0vin": None}

            def cerrar():
                if st["codigo"]:
                    md.append("```"); md.extend(st["codigo"]); md.append("```"); md.append(""); st["codigo"] = None
                if st["par"]:
                    tipo, texto, _, niv = st["par"]
                    md.append(("    " * niv + "- " + texto) if tipo == "vin" else texto)
                    if tipo != "vin": st["niv_prev"] = -1
                    md.append(""); st["par"] = None

            titulo_hecho = False
            for tipo, y, obj in items:
                if tipo == "f":
                    cerrar(); st["x0vin"] = None; md.append(self.recortar(p, obj)); md.append(""); continue
                if tipo == "t":
                    cerrar(); st["x0vin"] = None; md.extend(self.tabla(obj)); md.append("")
                    self.tablas.append((p.number, tuple(obj.bbox))); continue
                l = obj; r = l["rect"]
                texto, negrita, tam, mono, vin = self.info(l)
                if not texto: continue
                if not self.diapo and re.fullmatch(r"\d{1,3}", texto) and r.y0 > p.rect.height - 90: continue
                if self.diapo and not titulo_hecho and tam >= 1.15 * self.cuerpo and r.y0 < 0.3 * p.rect.height:
                    cerrar()
                    md.append("#### " + self.md_linea(l).replace("**", "")); md.append(""); continue
                if self.diapo: titulo_hecho = True
                if mono:
                    if st["par"]: cerrar()
                    st["codigo"] = st["codigo"] or []
                    sang = int(max(0, r.x0 - self.izq) / (0.6 * tam))
                    st["codigo"].append(" " * sang + (acentos_latex(texto) if self.diapo else texto)); continue
                elif st["codigo"]: cerrar()
                m = re.match(r"^(\d{1,2}(?:\.\d{1,2}){0,3})\.?\s*([A-Za-zÁÉÍÓÚÑ¿\"“].*)$", texto)
                if not self.diapo and negrita and tam >= self.cuerpo + 0.5 and m:
                    cerrar(); st["x0vin"] = None
                    niv = m.group(1).count(".")
                    md.append("%s %s %s" % ("#" * min(6, 2 + niv), m.group(1), m.group(2).strip())); md.append(""); continue
                letras = re.sub(r"[^A-Za-zÁÉÍÓÚÑáéíóúñ]", "", texto)
                if not self.diapo and negrita and tam >= self.cuerpo + 0.5 and letras and letras.isupper() and len(texto) < 45:
                    cerrar(); st["x0vin"] = None
                    md.append("%s %s" % ("##" if tam >= 17 else "###" if tam >= 14 else "####", texto)); md.append(""); continue
                linea = self.md_linea(l)
                marca = any(abs(mk.y0 + mk.height / 2 - (r.y0 + r.height / 2)) < r.height * 0.6 and r.x0 - 16 < mk.x1 <= r.x0 + 1
                            for mk in marcas)
                if vin or marca:
                    linea = re.sub(r"^(\\?[•▪◦●○■□➢✓✔➤►§¨Ø·]\s*)+", "", linea).strip()
                    if st["x0vin"] is None: st["x0vin"] = r.x0
                    d = r.x0 - st["x0vin"]
                    niv = 0 if d <= 8 else (1 if d <= 30 else 2)
                    previo = st["par"][3] if st["par"] and st["par"][0] == "vin" else st.get("niv_prev", -1)
                    niv = min(niv, previo + 1)
                    st["niv_prev"] = niv
                    cerrar(); st["par"] = ["vin", linea, r, niv]
                    if not linea: st["vacia"] = True
                    continue
                par = st["par"]
                if par and st.pop("vacia", False) and par[0] == "vin" and not par[1]:
                    par[1] = linea; par[2] = par[2] | r; continue
                if par:
                    pr = par[2]
                    salto = r.y0 - pr.y1
                    umbral = 0.35 * tam if self.diapo else 0.75 * tam
                    nuevo = salto > umbral or (par[0] != "vin" and not self.diapo and r.x0 > self.izq + 25 and pr.x1 < self.xmax - 40) \
                        or (par[0] == "vin" and r.x0 < pr.x0 - 6)
                    if negrita and tam >= self.cuerpo + 0.5: nuevo = True
                    if not nuevo:
                        t = par[1]
                        par[1] = (t[:-1] + linea) if t.endswith("-") and not t.endswith(" -") else t + " " + linea
                        par[2] = pr | r; continue
                    cerrar()
                if r.x0 < (st["x0vin"] or 0) - 6 or not (vin or marca): st["x0vin"] = None if r.x0 < (st["x0vin"] or 0) - 6 else st["x0vin"]
                st["par"] = ["p", linea, r, 0]
            cerrar()
        return re.sub(r"\n{3,}", "\n\n", "\n".join(md))

    def tabla(self, t):
        filas = t.extract()
        def celda(x):
            x = traducir(x or "", "")
            if self.diapo: x = acentos_latex(x)
            return escapar(re.sub(r"\s+", " ", x).strip()) or " "
        filas = [[celda(c) for c in f] for f in filas if any((c or "").strip() for c in f)]
        if not filas: return []
        n = max(len(f) for f in filas)
        filas = [f + [" "] * (n - len(f)) for f in filas]
        out = ["| " + " | ".join(filas[0]) + " |", "|" + "---|" * n]
        out += ["| " + " | ".join(f) + " |" for f in filas[1:]]
        return out


if __name__ == "__main__":
    a = sys.argv[1:]
    diapo = "--diapositivas" in a
    marg = None
    if "--margenes" in a:
        i = a.index("--margenes"); marg = (float(a[i + 1]), float(a[i + 2])); del a[i:i + 3]
    a = [x for x in a if x != "--diapositivas"]
    pdf, ident, dfig, pref = a[:4]
    print(Conversor(pdf, ident, dfig, pref, diapo, marg).convertir())
