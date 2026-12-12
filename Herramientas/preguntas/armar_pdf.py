#!/usr/bin/env python3
"""Banco de preguntas teóricas: Markdown simple -> PDF con ReportLab.

Uso: armar_pdf.py <intro.md> <cuerpo.md> <salida.pdf>
Formato del cuerpo: '## Tema', línea '*subtítulo*', '### Examen ... · Pregunta N',
'**Pregunta.** ...', '**Respuesta (...).** ...', párrafos, listas (- / 1.), tablas con |, bloques ```.
"""
import os, re, sys, datetime
from xml.sax.saxutils import escape
from fontTools.ttLib import TTFont as FT
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.enums import TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table, TableStyle,
                                PageBreak, XPreformatted, KeepTogether, CondPageBreak, NextPageTemplate)
from reportlab.platypus.tableofcontents import TableOfContents

AQUI = os.path.dirname(os.path.abspath(__file__))
FUENTES = os.path.join(AQUI, "..", "v6", "fuentes")
DV = "/usr/share/fonts/truetype/dejavu/"
for n, f in [("Lato", "Lato-Regular"), ("Lato-B", "Lato-Bold"), ("Lato-K", "Lato-Black"), ("Lato-I", "Lato-Italic"), ("Lato-BI", "Lato-BoldItalic")]:
    pdfmetrics.registerFont(TTFont(n, os.path.join(FUENTES, f + ".ttf")))
addMapping("Lato", 0, 0, "Lato"); addMapping("Lato", 1, 0, "Lato-B"); addMapping("Lato", 0, 1, "Lato-I"); addMapping("Lato", 1, 1, "Lato-BI")
pdfmetrics.registerFont(TTFont("Sim", DV + "DejaVuSans.ttf")); pdfmetrics.registerFont(TTFont("Sim-B", DV + "DejaVuSans-Bold.ttf"))
addMapping("Sim", 0, 0, "Sim"); addMapping("Sim", 1, 0, "Sim-B"); addMapping("Sim", 0, 1, "Sim"); addMapping("Sim", 1, 1, "Sim-B")
pdfmetrics.registerFont(TTFont("Mono", DV + "DejaVuSansMono.ttf")); pdfmetrics.registerFont(TTFont("Mono-B", DV + "DejaVuSansMono-Bold.ttf"))
addMapping("Mono", 0, 0, "Mono"); addMapping("Mono", 1, 0, "Mono-B"); addMapping("Mono", 0, 1, "Mono"); addMapping("Mono", 1, 1, "Mono-B")
LATO = set(FT(os.path.join(FUENTES, "Lato-Regular.ttf")).getBestCmap())

TINTA, ACENTO, GRIS, OCRE = colors.HexColor("#143946"), colors.HexColor("#176875"), colors.HexColor("#5b6b71"), colors.HexColor("#996b29")
FONDO_P, BORDE_P, FONDO_T = colors.HexColor("#eef5f6"), colors.HexColor("#9cc3c9"), colors.HexColor("#f4f6f7")
C = 10.2
def st(n, **k):
    b = dict(fontName="Lato", fontSize=C, leading=C * 1.45, spaceAfter=4)
    b.update(k); return ParagraphStyle(n, **b)
E = {"p": st("p"), "q": st("q", fontSize=C + 0.4, leading=(C + 0.4) * 1.45, textColor=TINTA, spaceAfter=0),
     "li": st("li", spaceAfter=2), "nota": st("nota", fontName="Lato-I", fontSize=C - 0.8, leading=(C - 0.8) * 1.45, textColor=GRIS),
     "h1": st("h1", fontName="Lato-K", fontSize=21, leading=26, textColor=TINTA, spaceAfter=4),
     "sub": st("sub", fontName="Lato-I", fontSize=C, textColor=GRIS, spaceAfter=10),
     "h2": st("h2", fontName="Lato-K", fontSize=15, leading=19, textColor=TINTA, spaceBefore=6, spaceAfter=6),
     "ex": st("ex", fontName="Lato-B", fontSize=8.6, leading=11, textColor=colors.white, spaceAfter=0),
     "lab": st("lab", fontName="Lato-B", fontSize=C - 0.6, textColor=ACENTO, spaceBefore=5, spaceAfter=2),
     "td": st("td", fontSize=C - 0.8, leading=(C - 0.8) * 1.35, spaceAfter=0),
     "th": st("th", fontName="Lato-B", fontSize=C - 0.8, leading=(C - 0.8) * 1.35, spaceAfter=0, textColor=TINTA),
     "code": ParagraphStyle("code", fontName="Mono", fontSize=8.2, leading=10.5),
     "toc1": st("toc1", fontName="Lato-B", fontSize=11.5, leading=17, textColor=TINTA),
     "port1": st("port1", fontName="Lato-K", fontSize=30, leading=36, textColor=TINTA, alignment=TA_CENTER),
     "port2": st("port2", fontSize=14, leading=20, textColor=ACENTO, alignment=TA_CENTER),
     "port3": st("port3", fontSize=11, leading=16, textColor=GRIS, alignment=TA_CENTER)}

def glifos(t):
    return "".join(ch if (ord(ch) in LATO or ch in "\n\t\x01\x02") else '<font face="Sim">%s</font>' % ch for ch in t)
def inline(t):
    t = re.sub(r"\*\*(.+?)\*\*", "\x01\\1\x02", t)  # negrita que puede abarcar `código`
    partes = re.split(r"(`[^`]+`)", t); r = []
    for p in partes:
        if p.startswith("`") and p.endswith("`") and len(p) > 1:
            r.append('<font face="Mono" size="%.1f">%s</font>' % (C - 1.2, escape(p[1:-1]))); continue
        s = escape(p)
        s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
        s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", s)
        s = re.sub(r"\^\(([^)]*)\)", r"<super>\1</super>", s)
        s = re.sub(r"\^([−\-]?[0-9A-Za-z]+)", r"<super>\1</super>", s)
        s = re.sub(r"_(L1|L2|RAM)\b", r"<sub>\1</sub>", s)
        r.append(glifos(s))
    return "".join(r).replace("\x01", "<b>").replace("\x02", "</b>")

def tabla(filas, ancho):
    celdas = [[c.strip() for c in f.strip().strip("|").split("|")] for f in filas if not re.match(r"^\|[\s\-|:]+\|$", f.strip())]
    n = max(len(f) for f in celdas)
    datos = []
    for i, f in enumerate(celdas):
        f = f + [""] * (n - len(f))
        datos.append([Paragraph(inline(c.replace("\\|", "|")), E["th"] if i == 0 else E["td"]) for c in f])
    largos = [max(min(len(f[j]) if j < len(f) else 0, 60) for f in celdas) + 6 for j in range(n)]
    total = sum(largos); anchos = [ancho * l / total for l in largos]
    minimos = [(max(len(w) for f in celdas for w in ((f[j] if j < len(f) else "").split() or [""])) + 2) * 5.4 for j in range(n)]
    for _ in range(3):  # ninguna columna más angosta que su palabra más larga
        faltan = [j for j in range(n) if anchos[j] < minimos[j]]
        if not faltan: break
        for j in faltan: anchos[j] = minimos[j]
        libres = [j for j in range(n) if j not in faltan]; sobra = ancho - sum(anchos)
        tot = sum(anchos[j] for j in libres) or 1
        for j in libres: anchos[j] += sobra * anchos[j] / tot
    t = Table(datos, colWidths=anchos, hAlign="LEFT", repeatRows=1)
    t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#c9d3d6")), ("BACKGROUND", (0, 0), (-1, 0), FONDO_P),
                           ("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
    return t

def bloques(lineas, ancho):
    """Convierte líneas Markdown (sin encabezados) en flowables."""
    out, i = [], 0
    while i < len(lineas):
        l = lineas[i]
        if not l.strip(): i += 1; continue
        if l.strip().startswith("```"):
            j = i + 1; cod = []
            while j < len(lineas) and not lineas[j].strip().startswith("```"): cod.append(lineas[j]); j += 1
            trozos = [cod[k:k + 40] for k in range(0, len(cod), 40)] or [[]]  # bloques largos: una fila cada 40 líneas
            t = Table([[XPreformatted(escape("\n".join(tr)), E["code"])] for tr in trozos], colWidths=[ancho])
            t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), FONDO_T), ("LEFTPADDING", (0, 0), (-1, -1), 6), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, 0), 5), ("BOTTOMPADDING", (0, -1), (-1, -1), 5)]))
            out += [t, Spacer(1, 4)]; i = j + 1; continue
        if l.strip().startswith("|"):
            j = i
            while j < len(lineas) and lineas[j].strip().startswith("|"): j += 1
            out += [tabla(lineas[i:j], ancho), Spacer(1, 5)]; i = j; continue
        m = re.match(r"^(\s*)(- |\d+\. )(.*)", l)
        if m:
            sangria = len(m.group(1)) // 3
            marca = "•" if m.group(2) == "- " else m.group(2).strip()
            texto = m.group(3); j = i + 1
            while j < len(lineas) and lineas[j].strip() and not re.match(r"^\s*(- |\d+\. |\||```)", lineas[j]): texto += " " + lineas[j].strip(); j += 1
            sty = ParagraphStyle("li%d" % sangria, parent=E["li"], leftIndent=12 + 12 * sangria, bulletIndent=2 + 12 * sangria)
            out.append(Paragraph(inline(texto), sty, bulletText=marca)); i = j; continue
        texto = l.strip(); j = i + 1
        while j < len(lineas) and lineas[j].strip() and not re.match(r"^\s*(- |\d+\. |\||```)", lineas[j]): texto += " " + lineas[j].strip(); j += 1
        sty = E["nota"] if texto.startswith("*") and not texto.startswith("**") else E["p"]
        out.append(Paragraph(inline(texto), sty)); i = j
    return out

class Doc(BaseDocTemplate):
    def afterFlowable(self, f):
        if isinstance(f, Paragraph) and f.style.name == "h1":
            texto = f.getPlainText(); clave = "t%d" % id(f)
            self.canv.bookmarkPage(clave); self.canv.addOutlineEntry(texto, clave, 0)
            self.notify("TOCEntry", (0, texto, self.page, clave))
        if isinstance(f, Table) and getattr(f, "_marca", None):
            clave = "e%d" % id(f); self.canv.bookmarkPage(clave); self.canv.addOutlineEntry(f._marca, clave, 1)

def pie(canv, doc):
    canv.saveState(); canv.setFont("Lato", 8); canv.setFillColor(GRIS)
    canv.drawString(18 * mm, 10 * mm, "Arquitectura de Computadoras · Banco de preguntas teóricas de exámenes")
    canv.drawRightString(A4[0] - 18 * mm, 10 * mm, str(doc.page)); canv.restoreState()

def main(intro, cuerpo, salida):
    ancho = A4[0] - 36 * mm
    doc = Doc(salida, pagesize=A4, title="Banco de preguntas teóricas de exámenes", author="Arquitectura de Computadoras, FING")
    fr = Frame(18 * mm, 16 * mm, ancho, A4[1] - 32 * mm, id="f")
    doc.addPageTemplates([PageTemplate("portada", [fr]), PageTemplate("normal", [fr], onPage=pie)])
    txt = open(cuerpo).read(); npreg = len(re.findall(r"^### ", txt, re.M))
    hoy = datetime.date.today().strftime("%d/%m/%Y")
    h = [Spacer(1, 60 * mm), Paragraph("Banco de preguntas teóricas de exámenes", E["port1"]), Spacer(1, 8 * mm),
         Paragraph("Arquitectura de Computadoras · FING, UdelaR", E["port2"]), Spacer(1, 4 * mm),
         Paragraph(f"{npreg} preguntas reales de exámenes 2011–2026, por tema, con la respuesta debajo", E["port3"]),
         Spacer(1, 50 * mm), Paragraph(f"Preparado para el examen del 15/12/2026 · versión del {hoy}", E["port3"]),
         NextPageTemplate("normal"), PageBreak()]
    toc = TableOfContents(); toc.levelStyles = [E["toc1"]]
    h += [Paragraph("Contenido", E["h2"]), toc, PageBreak()]
    # Introducción
    lin = open(intro).read().replace("NUM_PREG", str(npreg)).split("\n"); buf = []
    def volcar():
        nonlocal buf; h.extend(bloques(buf, ancho)); buf = []
    primero = True
    for l in lin:
        if l.startswith("## "):
            volcar(); h.append(Paragraph(inline(l[3:]), E["h1"] if primero else E["h2"])); primero = False
        else: buf.append(l)
    volcar()
    # Cuerpo
    secciones = re.split(r"^## ", txt, flags=re.M)
    for sec in secciones:
        if not sec.strip(): continue
        lineas = sec.split("\n"); h += [PageBreak(), Paragraph(inline(lineas[0]), E["h1"])]
        resto = "\n".join(lineas[1:]); ents = re.split(r"^### ", resto, flags=re.M)
        if ents[0].strip(): h.append(Paragraph(inline(ents[0].strip().strip("*")), E["sub"]))
        for e in ents[1:]:
            el = e.split("\n"); titulo = el[0].strip(); cuerpo_e = el[1:]
            # separar pregunta y respuesta
            k = next(i for i, x in enumerate(cuerpo_e) if x.startswith("**Respuesta"))
            preg = " ".join(x.strip() for x in cuerpo_e[:k] if x.strip()).replace("**Pregunta.** ", "", 1)
            m = re.match(r"\*\*Respuesta(?: \((.*?)\))?\.\*\*\s*(.*)", cuerpo_e[k])
            fuente, primera = (m.group(1) or ""), m.group(2)
            cab = Table([[Paragraph(inline(titulo.upper().replace("·", " · ")), E["ex"])]], colWidths=[ancho])
            cab.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), ACENTO), ("LEFTPADDING", (0, 0), (-1, -1), 7), ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
            cab._marca = titulo
            caja = Table([[Paragraph(inline(preg), E["q"])]], colWidths=[ancho])
            caja.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), FONDO_P), ("LINEBELOW", (0, 0), (-1, -1), 0.8, BORDE_P), ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 7)]))
            etiqueta = "Respuesta" + (" · " + fuente if fuente else "")
            resp = bloques(([primera] if primera.strip() else []) + cuerpo_e[k + 1:], ancho)
            h += [CondPageBreak(45 * mm), KeepTogether([cab, caja, Paragraph(inline(etiqueta), E["lab"])] + resp[:1])] + resp[1:] + [Spacer(1, 9)]
    doc.multiBuild(h)

if __name__ == "__main__":
    main(*sys.argv[1:4])
