#!/usr/bin/env python3
"""Libro PDF con ReportLab a partir de Markdown de Pandoc.

Uso: md_a_pdf.py <dir_libro>   (lee libro.yaml, orden.txt y capitulos/*.md; escribe
<dir_libro>/Arquitectura_de_Computadoras_Libro.pdf)

Pandoc solo se usa para leer el Markdown (AST JSON) y para generar las figuras Mermaid
(filtro mermaid.lua). El PDF lo arma ReportLab (Platypus): portada, índice con marcadores,
capítulos, recuadros de aportes, tablas, código, figuras y numeración de páginas.
"""
import json, os, re, subprocess, sys
from xml.sax.saxutils import escape
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table, TableStyle,
                                Image, PageBreak, ListFlowable, ListItem, XPreformatted, KeepTogether,
                                CondPageBreak, NextPageTemplate, Flowable)
from reportlab.platypus.tableofcontents import TableOfContents

AQUI = os.path.dirname(os.path.abspath(__file__))
V6 = os.path.join(AQUI, "..", "v6")
FUENTES = os.path.join(V6, "fuentes")

# ---------- Tipografías y colores (identidad Libro aprobada el 28/11) ----------
TINTA, ACENTO, GRIS, OCRE = colors.HexColor("#143946"), colors.HexColor("#176875"), colors.HexColor("#52636a"), colors.HexColor("#996b29")
FONDO_COD = colors.HexColor("#f4f6f7")
DV = "/usr/share/fonts/truetype/dejavu/"
from fontTools.ttLib import TTFont as _FT
from io import BytesIO
for _n, _f in [("Cuerpo", "Regular"), ("Cuerpo-B", "Bold"), ("Cuerpo-I", "Italic"), ("Cuerpo-BI", "BoldItalic")]:
    # La negrita trae el mismo nombre interno que la normal y ReportLab usaría una sola de las dos.
    _t = _FT(os.path.join(FUENTES, "NotoSans-%s.ttf" % _f))
    for _r in _t["name"].names:
        if _r.nameID in (4, 6): _r.string = "NotoSans-" + _f
    _b = BytesIO(); _t.save(_b); _b.seek(0)
    pdfmetrics.registerFont(TTFont(_n, _b))
pdfmetrics.registerFont(TTFont("Simbolos", DV + "DejaVuSans.ttf"))
_NOTO = set(_FT(os.path.join(FUENTES, "NotoSans-Regular.ttf")).getBestCmap())

def esc(texto):
    """Escapa para ReportLab y pasa a DejaVu los símbolos que Noto Sans no tiene (flechas, ≤, ≠…)."""
    r = []
    for ch in texto:
        e = escape(ch)
        r.append(e if ord(ch) in _NOTO or ch in "\n\t" else '<font face="Simbolos">%s</font>' % e)
    return "".join(r)
pdfmetrics.registerFont(TTFont("Mono", DV + "DejaVuSansMono.ttf"))
pdfmetrics.registerFont(TTFont("Mono-B", DV + "DejaVuSansMono-Bold.ttf"))
for n, f in [("Lato", "Lato-Regular"), ("Lato-B", "Lato-Bold"), ("Lato-K", "Lato-Black"), ("Lato-I", "Lato-Italic"), ("Lato-BI", "Lato-BoldItalic")]:
    pdfmetrics.registerFont(TTFont(n, os.path.join(FUENTES, f + ".ttf")))
addMapping("Cuerpo", 0, 0, "Cuerpo"); addMapping("Cuerpo", 1, 0, "Cuerpo-B"); addMapping("Cuerpo", 0, 1, "Cuerpo-I"); addMapping("Cuerpo", 1, 1, "Cuerpo-BI")
addMapping("Lato", 0, 0, "Lato"); addMapping("Lato", 1, 0, "Lato-B"); addMapping("Lato", 0, 1, "Lato-I"); addMapping("Lato", 1, 1, "Lato-BI")
addMapping("Mono", 0, 0, "Mono"); addMapping("Mono", 1, 0, "Mono-B"); addMapping("Mono", 0, 1, "Mono"); addMapping("Mono", 1, 1, "Mono-B")

CUERPO = 9.6
E = {
    "p": ParagraphStyle("p", fontName="Cuerpo", fontSize=CUERPO, leading=CUERPO * 1.5, spaceAfter=5, alignment=TA_LEFT),
    "h1": ParagraphStyle("h1", fontName="Lato-K", fontSize=22, leading=26, textColor=TINTA, spaceAfter=10),
    "h2": ParagraphStyle("h2", fontName="Lato-B", fontSize=14.5, leading=18, textColor=TINTA, spaceBefore=12, spaceAfter=5, keepWithNext=1),
    "h3": ParagraphStyle("h3", fontName="Lato-B", fontSize=12, leading=15, textColor=ACENTO, spaceBefore=9, spaceAfter=4, keepWithNext=1),
    "h4": ParagraphStyle("h4", fontName="Lato-B", fontSize=10.5, leading=13, textColor=TINTA, spaceBefore=7, spaceAfter=3, keepWithNext=1),
    "celda": ParagraphStyle("celda", fontName="Cuerpo", fontSize=8.6, leading=11.2),
    "celdaH": ParagraphStyle("celdaH", fontName="Cuerpo-B", fontSize=8.6, leading=11.2, textColor=colors.white),
    "cod": ParagraphStyle("cod", fontName="Mono", fontSize=8.1, leading=10.4),
    "pie": ParagraphStyle("pie", fontName="Lato-I", fontSize=8.6, leading=11, textColor=GRIS, alignment=TA_CENTER, spaceAfter=8),
    "etiqueta": ParagraphStyle("etiqueta", fontName="Lato-K", fontSize=8.2, leading=10, spaceAfter=3),
}
RECUADROS = {  # clase: (etiqueta, color de borde, fondo)
    "metodo": ("MÉTODO", ACENTO, colors.HexColor("#e9f3f4")),
    "docente": ("APORTE DOCENTE", colors.HexColor("#2f6e3b"), colors.HexColor("#eef6ef")),
    "libro": ("APORTE BIBLIOGRÁFICO", OCRE, colors.HexColor("#f8f3ea")),
    "examen": ("EN PARCIALES Y EXÁMENES", colors.HexColor("#7a2e52"), colors.HexColor("#f7eef2")),
    "ojo": ("OJO", colors.HexColor("#b3261e"), colors.HexColor("#fbeeed")),
    "consigna": ("CONSIGNA", TINTA, colors.HexColor("#eef2f4")),
    "solucion": ("SOLUCIÓN", ACENTO, colors.white),
    "clave": ("IDEA CLAVE", ACENTO, colors.HexColor("#e9f3f4")),
    "pendiente": ("EN PREPARACIÓN", GRIS, colors.HexColor("#f1f1f1")),
    "nota": ("TEXTO DE LA NOTA", GRIS, colors.white),
}

# ---------- Inlines → mini-XML de ReportLab ----------
def inl(xs):
    out = []
    for x in xs:
        t, c = x["t"], x.get("c")
        if t == "Str": out.append(esc(c))
        elif t in ("Space", "SoftBreak"): out.append(" ")
        elif t == "LineBreak": out.append("<br/>")
        elif t == "Emph": out.append("<i>" + inl(c) + "</i>")
        elif t == "Strong": out.append("<b>" + inl(c) + "</b>")
        elif t == "Underline": out.append("<u>" + inl(c) + "</u>")
        elif t == "Strikeout": out.append("<strike>" + inl(c) + "</strike>")
        elif t == "Superscript": out.append("<super>" + inl(c) + "</super>")
        elif t == "Subscript": out.append("<sub>" + inl(c) + "</sub>")
        elif t == "SmallCaps": out.append(inl(c))
        elif t == "Code": out.append('<font face="Mono" size="%.1f" backColor="#eef1f2">' % (CUERPO - 0.9) + escape(c[1]) + "</font>")
        elif t == "Math": out.append("<i>" + esc(c[1]) + "</i>")
        elif t == "Quoted": q = ("“", "”") if c[0]["t"] == "DoubleQuote" else ("‘", "’"); out.append(q[0] + inl(c[1]) + q[1])
        elif t == "Link":
            dest = c[2][0]
            txt = inl(c[1])
            if dest.startswith("#"): out.append('<a href="%s" color="#176875">%s</a>' % (escape(dest), txt))
            elif dest.startswith("http"): out.append('<a href="%s" color="#176875">%s</a>' % (escape(dest), txt))
            else: out.append(txt)
        elif t == "Span": out.append(inl(c[1]))
        elif t == "Cite": out.append(inl(c[1]))
        elif t == "Note": out.append(" (" + " ".join(texto_bloques(c)) + ")")
        elif t == "Image": pass
        elif t == "RawInline": pass
        else: out.append(escape(json.dumps(c))[:0])
    return "".join(out)

def texto_bloques(bs):
    r = []
    for b in bs:
        if b["t"] in ("Para", "Plain"): r.append(inl(b["c"]))
    return r

# ---------- Bloques → flowables ----------
class Marca(Flowable):
    """Ancla invisible para enlaces internos (#id)."""
    def __init__(self, nombre): super().__init__(); self.nombre = nombre; self.width = self.height = 0
    def draw(self): self.canv.bookmarkHorizontal(self.nombre, 0, 0)

class Titulo(Paragraph):
    def __init__(self, texto, estilo, nivel, ident):
        super().__init__(texto, estilo); self.nivel = nivel; self.ident = ident

def ancho_util(doc): return doc.width

def plano(fs):
    """Contenido apto para celdas e ítems de lista: sin KeepTogether ni saltos de página."""
    out = []
    for f in fs:
        if isinstance(f, KeepTogether): out += plano(f._content)
        elif isinstance(f, (PageBreak, CondPageBreak)): continue
        else: out.append(f)
    return out

class Conversor:
    def __init__(self, doc, base):
        self.doc, self.base, self.n_titulo = doc, base, 0

    def bloques(self, bs, ancho):
        out = []
        for b in bs: out += self.bloque(b, ancho)
        # título de nivel >= 2 pegado a lo que le sigue (evita títulos huérfanos al pie)
        r, i = [], 0
        while i < len(out):
            f = out[i]
            if isinstance(f, Titulo) and f.nivel >= 2 and i + 1 < len(out) and not isinstance(out[i + 1], (Titulo, Marca, CondPageBreak, PageBreak)):
                sig = out[i + 1]
                sig = sig._content if isinstance(sig, KeepTogether) else [sig]
                if any(isinstance(g, (PageBreak, CondPageBreak, Titulo)) for g in sig):
                    r.append(f); i += 1; continue
                prev = [r.pop()] if r and isinstance(r[-1], Marca) else []
                r.append(KeepTogether(prev + [f] + list(sig))); i += 2; continue
            r.append(f); i += 1
        return r

    def bloque(self, b, ancho):
        t, c = b["t"], b.get("c")
        if t in ("Para", "Plain"):
            imgs = [x for x in c if x["t"] == "Image"]
            if imgs:
                r = []
                for i in imgs:
                    r.append(self.imagen(i, ancho))
                    capt = inl(i["c"][1])
                    if capt.strip(): r.append(Paragraph(capt, E["pie"]))
                    else: r.append(Spacer(1, 6))
                return [KeepTogether(r)]
            texto = inl(c)
            return [Paragraph(texto, E["p"])] if texto.strip() else []
        if t == "Header":
            nivel, (ident, clases, _), xs = c
            texto = inl(xs)
            self.n_titulo += 1
            ident = ident or "t%d" % self.n_titulo
            r = []
            if nivel == 1: r.append(PageBreak())
            else: r.append(CondPageBreak((50 if nivel == 2 else 35) * mm))
            r += [Marca(ident), Titulo(texto, E["h%d" % min(nivel, 4)], nivel, ident)]
            return r
        if t == "BulletList" or t == "OrderedList":
            items = c if t == "BulletList" else c[1]
            lis = [ListItem(plano(self.bloques(it, ancho - 14)) or [Paragraph("", E["p"])], leftIndent=14) for it in items]
            if t == "BulletList":
                return [ListFlowable(lis, bulletType="bullet", start="•", leftIndent=14, bulletFontName="Cuerpo", bulletFontSize=CUERPO, bulletColor=ACENTO, spaceAfter=4)]
            inicio = c[0][0]; estilo = c[0][1]["t"]
            tipo = {"LowerAlpha": "a", "UpperAlpha": "A", "LowerRoman": "i", "UpperRoman": "I"}.get(estilo, "1")
            return [ListFlowable(lis, bulletType=tipo, start=str(inicio) if tipo == "1" else None, leftIndent=16, bulletFontName="Cuerpo-B", bulletFontSize=CUERPO - 0.5, bulletColor=ACENTO, spaceAfter=4)]
        if t == "CodeBlock":
            (_, clases, _), texto = c
            return [self.caja([XPreformatted(escape(texto), E["cod"])], ancho, None, colors.HexColor("#d5dde0"), FONDO_COD)]
        if t == "Figure":
            (_ident, _cl, _at), cap, cuerpo = c
            imgs = [x for blk in cuerpo for x in blk.get("c", []) if isinstance(x, dict) and x.get("t") == "Image"]
            r = [self.imagen(i, ancho) for i in imgs]
            capt = " ".join(texto_bloques(cap[1])) if cap and cap[1] else ""
            if capt: r.append(Paragraph(capt, E["pie"]))
            return [KeepTogether(r)]
        if t == "Table": return self.tabla(c, ancho)
        if t == "Div":
            (ident, clases, attrs), cont = c
            cl = next((k for k in clases if k in RECUADROS), None)
            if cl:
                etiqueta, borde, fondo = RECUADROS[cl]
                etiqueta = dict(attrs).get("etiqueta", etiqueta).upper()
                interior = self.bloques(cont, ancho - 16)
                return [self.caja(interior, ancho, etiqueta, borde, fondo)]
            return self.bloques(cont, ancho)
        if t == "BlockQuote":
            return [self.caja(self.bloques(c, ancho - 16), ancho, None, GRIS, colors.white)]
        if t == "HorizontalRule": return [Spacer(1, 6)]
        if t in ("RawBlock", "Null"): return []
        if t == "LineBlock": return [Paragraph("<br/>".join(inl(l) for l in c), E["p"])]
        if t == "DefinitionList":
            r = []
            for termino, defs in c:
                r.append(Paragraph("<b>" + inl(termino) + "</b>", E["p"]))
                for d in defs: r.append(self.caja(self.bloques(d, ancho - 16), ancho, None, colors.white, colors.white))
            return r
        return []

    def caja(self, interior, ancho, etiqueta, borde, fondo):
        filas = []
        if etiqueta:
            filas.append([Paragraph(etiqueta, ParagraphStyle("e", parent=E["etiqueta"], textColor=borde))])
        plano = []
        for f in interior:  # KeepTogether no funciona dentro de celdas
            if isinstance(f, KeepTogether): plano += [g for g in f._content if not isinstance(g, Spacer)]
            else: plano.append(f)
        filas += [[f] for f in plano] or [[Spacer(1, 1)]]
        t = Table(filas, colWidths=[ancho], splitInRow=1, hAlign="LEFT")
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), fondo),
            ("LINEBEFORE", (0, 0), (0, -1), 3, borde),
            ("BOX", (0, 0), (-1, -1), 0.4, borde),
            ("LEFTPADDING", (0, 0), (-1, -1), 9), ("RIGHTPADDING", (0, 0), (-1, -1), 7),
            ("TOPPADDING", (0, 0), (-1, -1), 1.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.5),
            ("TOPPADDING", (0, 0), (-1, 0), 6), ("BOTTOMPADDING", (0, -1), (-1, -1), 6),
        ]))
        return KeepTogether([Spacer(1, 3), t, Spacer(1, 5)]) if len(filas) <= 3 else t

    def imagen(self, x, ancho):
        src = x["c"][2][0]
        if src.endswith(".svg") and os.path.exists(os.path.join(self.base, src[:-4] + ".png")): src = src[:-4] + ".png"
        ruta = os.path.join(self.base, src)
        attrs = dict(x["c"][0][2])
        from reportlab.lib.utils import ImageReader
        w, h = ImageReader(ruta).getSize()
        dpi_escala = 0.75 if src.endswith(".png") and "figuras/n" not in src else 1
        frac = float(attrs.get("width", "100%").rstrip("%")) / 100 if "width" in attrs else None
        anch = ancho * frac if frac else min(ancho, w * 72 / 200 * 1.0 if "figuras/n" in src else w * 0.5)
        alto = anch * h / w
        maxh = 150 * mm
        if alto > maxh: anch, alto = anch * maxh / alto, maxh
        return Image(ruta, width=anch, height=alto)

    def tabla(self, c, ancho):
        attr, cap, specs, cabeza, cuerpos, pie = c
        def filas(rows, estilo):
            r = []
            for row in rows:
                celdas = []
                for cell in row[1]:
                    bs = cell[4]
                    fl = []
                    for b in bs:
                        if b["t"] in ("Para", "Plain"): fl.append(Paragraph(inl(b["c"]), estilo))
                        else: fl += self.bloque(b, ancho / max(1, len(specs)))
                    celdas.append(fl or "")
                r.append(celdas)
            return r
        cab = filas(cabeza[1], E["celdaH"])
        cuerpo = []
        for cu in cuerpos: cuerpo += filas(cu[3], E["celda"])
        datos = cab + cuerpo
        if not datos: return []
        n = len(specs)
        anchos = [s[1].get("c") if isinstance(s[1], dict) and s[1].get("t") == "ColWidth" else None for s in specs]
        if all(anchos): cw = [ancho * a / sum(anchos) for a in anchos]
        else:
            # ancho proporcional al largo del texto de cada columna (acotado)
            largos = []
            for j in range(n):
                m = max([len(re.sub("<[^>]+>", "", p.text)) if hasattr(p, "text") else 8 for fila in datos for p in (fila[j] if j < len(fila) and isinstance(fila[j], list) else [None]) if p is not None] or [8]) if datos else 8
                largos.append(min(max(m, 6), 60))
            cw = [ancho * l / sum(largos) for l in largos]
        t = Table(datos, colWidths=cw, repeatRows=len(cab), hAlign="LEFT")
        st = [("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#b9c7cb")),
              ("VALIGN", (0, 0), (-1, -1), "TOP"),
              ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
              ("TOPPADDING", (0, 0), (-1, -1), 2.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]
        if cab: st.append(("BACKGROUND", (0, 0), (-1, len(cab) - 1), ACENTO))
        for i in range(len(cab), len(datos)):
            if (i - len(cab)) % 2 == 1: st.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#f2f6f7")))
        t.setStyle(TableStyle(st))
        r = [Spacer(1, 3), t]
        capt = " ".join(texto_bloques(cap[1])) if cap and cap[1] else ""
        r.append(Paragraph(capt, E["pie"]) if capt else Spacer(1, 7))
        return r

# ---------- Documento ----------
class Libro(BaseDocTemplate):
    def __init__(self, ruta, titulo, **kw):
        super().__init__(ruta, pagesize=A4, leftMargin=19 * mm, rightMargin=19 * mm, topMargin=20 * mm, bottomMargin=19 * mm,
                         title=titulo, author="Material de estudio personalizado (no oficial)", **kw)
        self.titulo, self.capitulo = titulo, ""
        marco = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id="f")
        self.addPageTemplates([PageTemplate("portada", [marco], onPage=lambda c, d: None),
                               PageTemplate("normal", [marco], onPageEnd=self.decorar)])

    def beforeDocument(self):
        self.capitulo = ""

    def decorar(self, c, d):
        c.saveState()
        c.setFont("Lato", 7.8); c.setFillColor(GRIS)
        c.drawString(self.leftMargin, A4[1] - 12 * mm, "Arquitectura de Computadoras · FING")
        c.drawRightString(A4[0] - self.rightMargin, A4[1] - 12 * mm, self.capitulo[:80])
        c.setStrokeColor(colors.HexColor("#c9d5d8")); c.setLineWidth(0.4)
        c.line(self.leftMargin, A4[1] - 13.5 * mm, A4[0] - self.rightMargin, A4[1] - 13.5 * mm)
        c.setFont("Lato-B", 8.5); c.setFillColor(TINTA)
        c.drawCentredString(A4[0] / 2, 10 * mm, str(d.page))
        c.restoreState()

    def afterFlowable(self, f):
        if isinstance(f, Titulo) and f.nivel <= TOC_NIVELES:
            texto = re.sub("<[^>]+>", "", f.text)
            if f.nivel == 1: self.capitulo = texto
            self.canv.addOutlineEntry(texto, f.ident, level=f.nivel - 1, closed=f.nivel == 1)
            self.notify("TOCEntry", (f.nivel - 1, texto, self.page, f.ident))

def portada(meta, ancho):
    s = lambda k: escape(meta.get(k, ""))
    r = [Paragraph("ARQUITECTURA DE COMPUTADORAS · FACULTAD DE INGENIERÍA · UDELAR",
                   ParagraphStyle("c", fontName="Lato", fontSize=9.5, textColor=GRIS, leading=12)),
         Spacer(1, 55 * mm),
         Paragraph(s("numero"), ParagraphStyle("n", fontName="Lato-K", fontSize=40, leading=44, textColor=ACENTO)),
         Spacer(1, 4 * mm),
         Paragraph(s("title"), ParagraphStyle("t", fontName="Lato-K", fontSize=30, leading=34, textColor=TINTA)),
         Spacer(1, 6 * mm),
         Paragraph(s("subtitle"), ParagraphStyle("s", fontName="Lato", fontSize=13, leading=17, textColor=GRIS)),
         Spacer(1, 70 * mm),
         Paragraph(s("ficha"), ParagraphStyle("f", fontName="Lato", fontSize=8.8, leading=12, textColor=GRIS))]
    return r

TOC_NIVELES = 2

def leer_meta(ruta):
    m = {}
    for l in open(ruta, encoding="utf-8"):
        mm_ = re.match(r'^(\w+):\s*"?(.*?)"?\s*$', l)
        if mm_: m[mm_.group(1)] = mm_.group(2)
    return m

def preparar(caps):
    """Reescribe las rutas relativas (imágenes) de cada capítulo respecto de la raíz del libro, para que
    un capítulo pueda vivir en su propia carpeta; quita los enlaces a referencias visuales de verificación."""
    import tempfile
    tmp = tempfile.mkdtemp(prefix="libro_")
    out = []
    for i, c in enumerate(caps):
        base = os.path.dirname(c)
        t = open(c, encoding="utf-8").read()
        def rel(m):
            ruta = m.group(2)
            if re.match(r"^(https?:|#|/)", ruta) or not os.path.exists(os.path.join(base, ruta)): return m.group(0)
            return m.group(1) + os.path.join(base, ruta) + m.group(3)
        t = re.sub(r"^\[Referencia visual[^\n]*\n", "", t, flags=re.M)
        t = re.sub(r"(\]\()([^)\s]+)(\))", rel, t)
        dst = os.path.join(tmp, "%02d.md" % i)
        open(dst, "w", encoding="utf-8").write(t + "\n\n")
        out.append(dst)
    return out

def main():
    d = os.path.abspath(sys.argv[1])
    os.chdir(d)
    meta = leer_meta("libro.yaml")
    caps = [os.path.join("capitulos", l.strip()) for l in open("orden.txt") if l.strip() and not l.startswith("#")]
    caps = preparar(caps)
    js = subprocess.run(["pandoc", "--from", "markdown+fenced_divs+bracketed_spans+pipe_tables+grid_tables",
                         "--lua-filter", os.path.join(V6, "mermaid.lua"), "-t", "json", *caps],
                        capture_output=True, text=True, check=True).stdout
    ast = json.loads(js)
    global TOC_NIVELES
    TOC_NIVELES = int(meta.get("toc_niveles", 2))
    salida = os.path.join(d, meta.get("salida", "Arquitectura_de_Computadoras_Libro.pdf"))
    doc = Libro(salida, meta.get("title", "Libro"))
    conv = Conversor(doc, d)
    toc = TableOfContents()
    toc.levelStyles = [ParagraphStyle("t0", fontName="Lato-B", fontSize=11, leading=15, textColor=TINTA, spaceBefore=4),
                       ParagraphStyle("t1", fontName="Cuerpo", fontSize=8.6, leading=11, leftIndent=12, textColor=GRIS),
                       ParagraphStyle("t2", fontName="Cuerpo", fontSize=8, leading=10, leftIndent=24, textColor=GRIS)]
    historia = portada(meta, doc.width) + [NextPageTemplate("normal"), PageBreak(),
               Paragraph("Contenido", E["h1"]), toc]
    historia += conv.bloques(ast["blocks"], doc.width)
    doc.multiBuild(historia)
    print("PDF:", salida)

if __name__ == "__main__":
    main()
