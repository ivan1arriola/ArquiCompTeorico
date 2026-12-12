#!/usr/bin/env python3
"""Problemas resueltos: Markdown simple -> PDF con ReportLab (reusa el estilo del banco de preguntas).

Uso: armar_pdf.py <salida.pdf> <parte0.md> [parte1.md ...]
Formato: '# Capítulo', '## Sección', '### Subsección', cajas '::: consigna' / '::: ojo' cerradas con ':::',
párrafos, listas, tablas con | y bloques ```.
"""
import os, sys, datetime
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "preguntas"))
import armar_pdf as B
from armar_pdf import E, inline, bloques, st, ACENTO, TINTA, GRIS, OCRE, FONDO_P, BORDE_P
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table, TableStyle,
                                PageBreak, NextPageTemplate, CondPageBreak, KeepTogether)
from reportlab.platypus.tableofcontents import TableOfContents

E["h3"] = st("h3", fontName="Lato-K", fontSize=11.5, leading=15, textColor=ACENTO, spaceBefore=8, spaceAfter=4)
E["h2s"] = st("h2s", fontName="Lato-K", fontSize=15, leading=19, textColor=TINTA, spaceBefore=6, spaceAfter=6)
E["toc2"] = st("toc2", fontSize=10.5, leading=15, leftIndent=14, textColor=TINTA)
E["caja_t"] = st("caja_t", fontName="Lato-B", fontSize=9, leading=12, textColor=colors.white, spaceAfter=0)
FONDO_OJO, BORDE_OJO = colors.HexColor("#fbf3e6"), colors.HexColor("#d9b77c")

class Doc(BaseDocTemplate):
    def afterFlowable(self, f):
        if isinstance(f, Paragraph) and f.style.name in ("h1", "h2s"):
            nivel = 0 if f.style.name == "h1" else 1
            texto = f.getPlainText(); clave = "t%d" % id(f)
            self.canv.bookmarkPage(clave); self.canv.addOutlineEntry(texto, clave, nivel)
            self.notify("TOCEntry", (nivel, texto, self.page, clave))

def pie(canv, doc):
    canv.saveState(); canv.setFont("Lato", 8); canv.setFillColor(GRIS)
    canv.drawString(18 * mm, 10 * mm, "Arquitectura de Computadoras · Problemas de los últimos 3 exámenes, resueltos")
    canv.drawRightString(A4[0] - 18 * mm, 10 * mm, str(doc.page)); canv.restoreState()

def caja(tipo, lineas, ancho):
    interior = bloques(lineas, ancho - 16)
    titulo = {"consigna": "CONSIGNA (letra oficial)", "ojo": "OJO"}[tipo]
    fondo, borde = (FONDO_P, BORDE_P) if tipo == "consigna" else (FONDO_OJO, BORDE_OJO)
    filas = [[Paragraph(titulo, E["caja_t"])]] + [[x] for x in interior]
    t = Table(filas, colWidths=[ancho])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), ACENTO if tipo == "consigna" else OCRE),
                           ("BACKGROUND", (0, 1), (-1, -1), fondo), ("BOX", (0, 0), (-1, -1), 0.6, borde),
                           ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                           ("TOPPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
                           ("TOPPADDING", (0, 1), (-1, 1), 6), ("BOTTOMPADDING", (0, -1), (-1, -1), 6)]))
    return [t, Spacer(1, 8)]

def main(salida, *partes):
    ancho = A4[0] - 36 * mm
    doc = Doc(salida, pagesize=A4, title="Problemas de los últimos 3 exámenes, resueltos paso a paso",
              author="Arquitectura de Computadoras, FING")
    fr = Frame(18 * mm, 16 * mm, ancho, A4[1] - 32 * mm, id="f")
    doc.addPageTemplates([PageTemplate("portada", [fr]), PageTemplate("normal", [fr], onPage=pie)])
    hoy = datetime.date.today().strftime("%d/%m/%Y")
    h = [Spacer(1, 55 * mm), Paragraph("Problemas de los últimos 3 exámenes", E["port1"]), Spacer(1, 3 * mm),
         Paragraph("resueltos paso a paso", E["port1"]), Spacer(1, 8 * mm),
         Paragraph("Arquitectura de Computadoras · FING, UdelaR", E["port2"]), Spacer(1, 4 * mm),
         Paragraph("Exámenes del 15/12/2025, 11/02/2026 y 23/07/2026 · 6 problemas", E["port3"]),
         Spacer(1, 50 * mm), Paragraph(f"Preparado para el examen del 15/12/2026 · versión del {hoy}", E["port3"]),
         NextPageTemplate("normal"), PageBreak()]
    toc = TableOfContents(); toc.levelStyles = [E["toc1"], E["toc2"]]
    h += [Paragraph("Contenido", E["h2"]), toc]
    lineas = []
    for p in partes: lineas += open(p).read().split("\n") + [""]
    buf = []
    def volcar():
        nonlocal buf; h.extend(bloques(buf, ancho)); buf = []
    i, en_codigo = 0, False
    while i < len(lineas):
        l = lineas[i]
        if l.strip().startswith("```"): en_codigo = not en_codigo
        if not en_codigo and l.startswith("::: "):
            volcar(); tipo = l[4:].strip(); j = i + 1; interior = []; cod = False
            while j < len(lineas) and not (not cod and lineas[j].strip() == ":::"):
                if lineas[j].strip().startswith("```"): cod = not cod
                interior.append(lineas[j]); j += 1
            h.extend(caja(tipo, interior, ancho)); i = j + 1; continue
        if not en_codigo and l.startswith("# "):
            volcar(); h += [PageBreak(), Paragraph(inline(l[2:]), E["h1"])]
        elif not en_codigo and l.startswith("## "):
            volcar(); h += [CondPageBreak(60 * mm), Paragraph(inline(l[3:]), E["h2s"])]
        elif not en_codigo and l.startswith("### "):
            volcar(); h += [CondPageBreak(35 * mm), Paragraph(inline(l[4:]), E["h3"])]
        else: buf.append(l)
        i += 1
    volcar()
    doc.multiBuild(h)

if __name__ == "__main__":
    main(sys.argv[1], *sys.argv[2:])
