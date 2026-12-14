#!/usr/bin/env python3
"""Banco de preguntas y problemas de exámenes (v2) -> PDF con ReportLab.

Uso: armar.py <items.json> <clas.tsv> <dir_figuras> <dir_temas_banco_v1> <intro.md> <propias.md> <salida.pdf>

- items.json: salida de segmentar.py (letra y solución oficial de cada pregunta/problema).
- clas.tsv: salida de clasificar.py; las correcciones manuales de tema están en CORR (abajo).
- temas v1: respuestas ya redactadas en limpio del banco anterior (Material_Estudio_Preguntas/fuentes/temas).
- propias.md: notas, erratas y respuestas propias (entradas '### <archivo> · <Pregunta|Problema> N').
"""
import os, re, sys, json, glob, datetime
from xml.sax.saxutils import escape
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "preguntas"))
import armar_pdf as A
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (Frame, PageTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, XPreformatted,
                                KeepTogether, CondPageBreak, NextPageTemplate, Image)
from reportlab.platypus.tableofcontents import TableOfContents

E = A.E
ANCHO = A4[0] - 36 * mm
ALTO_MAX = A4[1] - 60 * mm
RECIENTES = {"202412", "202502", "202507", "202512", "202602", "202607"}

TEMAS_T = [("T01", "Numeración y representación de datos", "Notas 01 y 03"),
           ("T02", "Códigos y detección y corrección de errores", "Nota 02"),
           ("T03", "Álgebra de Boole y circuitos combinatorios", "Notas 04 y 05"),
           ("T04", "Memorias ROM y RAM", "Notas 06 y 09"),
           ("T05", "Flip-flops, máquinas de estado y circuitos secuenciales", "Notas 07, 08, 10 y 11"),
           ("T06", "Von Neumann, organización de la CPU, RISC y CISC", "Notas 12, 13 y 14"),
           ("T07", "Intel 8086", "Notas 8086"),
           ("T08", "Entrada/salida e interrupciones", "Notas 15 y 16"),
           ("T09", "Pipeline", "Nota 18"),
           ("T10", "Jerarquía de memoria y caché", "Nota 19")]
TEMAS_P = [("PB", "Sistemas con 8086: E/S e interrupciones", "Notas 15, 16 y 8086"),
           ("PA", "Programación en 8086: de C a assembler, stack y recursión", "Notas 8086"),
           ("PC", "Memorias ROM: construcción y carga en C", "Notas 06 y 09"),
           ("PD", "Circuitos secuenciales: máquinas de estado con flip-flops", "Notas 07, 08, 10 y 11"),
           ("PE", "Otros: caché", "Nota 19")]
# Correcciones manuales de la clasificación automática (archivo, ítem) -> tema
CORR = {("solExAC201612", "Pregunta 1"): "T03", ("solExAC202007", "Pregunta 3"): "T03", ("solExAC202602", "Pregunta 1"): "T03",
        ("solExAC202607", "Pregunta 1"): "T03", ("solExAC201602", "Pregunta 4"): "T06", ("solExAC202002", "Pregunta 1"): "T06",
        ("solExAC20121222", "Pregunta 1"): "T07", ("solExAC202402", "Pregunta 2"): "T03", ("solExAC202502", "Pregunta 1"): "T02",
        ("solExAC202102", "Ejercicio 1"): "T06",
        ("solExAC20121222", "Problema 1"): "PB", ("solExAC20121222", "Problema 2"): "PD", ("solExAC20130222", "Problema 2"): "PD",
        ("solExAC201807", "Problema 2"): "PE", ("solExAC201907", "Problema 2"): "PA"}
MESES = "enero febrero marzo abril mayo junio julio agosto septiembre setiembre octubre noviembre diciembre".split()
NMES = {m: i + 1 for i, m in enumerate(MESES)}; NMES["setiembre"] = 9; NMES["octubre"] = 10; NMES["noviembre"] = 11; NMES["diciembre"] = 12

def ym(f):
    m = re.search(r"(20\d\d)(\d\d)", f.replace("solExAC22013", "solExAC2013").replace("ArqComp1", "ArqComp"))
    return m.group(1), m.group(2)

ETIQ = re.compile(r"^\s*[A-Za-z_]\w*:\s*(;.*)?$")
CODE = re.compile(r"^\s*([A-Za-z_]\w*:\s*(MOV|PUSH|POP|CALL|RET|IRET|JMP|J[A-Z]{1,3}|CMP|ADD|SUB|INC|DEC|IN|OUT|LOOP|DB|DW|INT)\b|(MOV|PUSH|POP|CALL|RET|IRET|JMP|J[A-Z]{1,3}|CMP|ADD|ADC|SUB|SBB|INC|DEC|AND|OR|XOR|NOT|SHL|SHR|SAL|SAR|ROL|ROR|RCL|RCR|IN|OUT|LOOP|CLI|STI|INT|MUL|IMUL|DIV|IDIV|LEA|LES|LDS|TEST|NEG|CBW|CWD|XCHG|NOP|HLT|ORG|DB|DW|DD|ASSUME|PUSHF|POPF|LODSB|STOSB|MOVSB|REP)\b\s|.*\b(proc|endp|PROC|ENDP|segment|ends)\b|.*[;{}]\s*(//.*)?$|.*\s//|\s*//|\s*#define|\s*(void|int|char|short|long|unsigned|struct|typedef|for|while|if|else|return|do|switch|case|break|uchar|ushort)\b.*[;{(]|\s*\}|\s*\{)")

def es_codigo(e):
    if e.get("mono"): return True
    t = e["txt"].strip()
    if not t: return False
    if CODE.match(t) and len(t) < 110: return True
    return False

def html_linea(e):
    h = e["html"]
    h = h.replace("\t", " ")
    return h

def figura(e, dfig, ancho=ANCHO):
    p = os.path.join(dfig, e["png"])
    w, h = e["w"], e["h"]
    esc = min(1.0, ancho / w, ALTO_MAX / h)
    if w * esc < 60: esc = min(60 / w, ancho / w)
    img = Image(p, width=w * esc, height=h * esc); img.hAlign = "LEFT"
    return img

def flujo(elems, dfig, izq, der, ancho=ANCHO):
    """Elementos extraídos -> flowables (párrafos reconstruidos, bloques de código, figuras)."""
    out = []; par = None; cod = []
    def cerrar_par():
        nonlocal par
        if par:
            sang = max(0, min(60, (par["x0"] - izq) * 0.85))
            txt = par["html"].strip()
            if re.match(r"^(•|–|-||▪)\s", par["txt"].strip()):
                txt = re.sub(r"^\s*(•|–|-||▪)(\s| )+", "", txt)
                st = ParagraphStyle("pl", parent=E["li"], leftIndent=sang + 12, bulletIndent=sang + 2)
                out.append(Paragraph(A.glifos(txt), st, bulletText="•"))
            else:
                st = ParagraphStyle("pp", parent=E["p"], leftIndent=sang)
                out.append(Paragraph(A.glifos(txt), st))
        par = None
    def cerrar_cod():
        nonlocal cod
        if cod:
            x0 = min(c["x0"] for c in cod)
            lineas = []
            for c in cod:
                n = int(round((c["x0"] - x0) / 4.2))
                lineas.append(" " * min(n, 24) + c["html"].replace(" ", " ").rstrip())
            for k in range(0, len(lineas), 45):
                t = Table([[XPreformatted(A.glifos("\n".join(lineas[k:k + 45])), E["code"])]], colWidths=[ancho])
                t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), A.FONDO_T), ("LEFTPADDING", (0, 0), (-1, -1), 6),
                                       ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
                out.append(t)
            out.append(Spacer(1, 4))
        cod = []
    for i, e in enumerate(elems):
        if e["k"] == "lin" and ETIQ.match(e["txt"]) and not e.get("mono"):
            sig = next((x for x in elems[i + 1:i + 2] if x["k"] == "lin"), None)
            if cod or (sig is not None and es_codigo(sig)):
                cerrar_par(); cod.append(e); continue
        if e["k"] == "fig":
            cerrar_par(); cerrar_cod(); out += [figura(e, dfig, ancho), Spacer(1, 4)]; continue
        if not e["txt"].strip(): continue
        if es_codigo(e) or (cod and e["txt"].strip() in ("}", "{", "end", "endp")):
            cerrar_par(); cod.append(e); continue
        cerrar_cod()
        t = e["txt"].strip()
        nuevo = bool(re.match(r"^(•|–|-||▪|[a-zA-Z]\)|\d+[).]|Parte|Nota|Se pide)", t))
        if par and not nuevo and par["last_x1"] >= der - 30 and par["x0"] - 4 <= e["x0"] <= par["x0"] + 26:
            h = par["html"]
            if h.endswith("-") and re.match(r"^[a-záéíóúñ]", t):
                par["html"] = h[:-1] + html_linea(e).lstrip()
            else:
                par["html"] = h.rstrip() + " " + html_linea(e).lstrip()
            par["txt"] += " " + e["txt"]; par["last_x1"] = e["x1"]
        else:
            cerrar_par()
            par = dict(html=html_linea(e), txt=e["txt"], x0=e["x0"], last_x1=e["x1"])
    cerrar_par(); cerrar_cod()
    return out

def fecha_examen(f, d):
    y, m = ym(f)
    return y, m

def leer_v1(dt):
    """Respuestas del banco v1 indexadas por (año, mes, n) solo si la entrada es la pregunta entera."""
    r = {}
    for tf in sorted(glob.glob(os.path.join(dt, "T*.md"))):
        s = open(tf).read()
        for ent in re.split(r"^### ", s, flags=re.M)[1:]:
            lin = ent.split("\n"); h = lin[0].strip()
            m = re.match(r"Examen (?:(\d\d)/)?(\d\d)/(\d{4}) · Pregunta (\d)\s*(.*)$", h)
            if not m: continue
            suf = m.group(5).strip()
            parcial = bool(suf) and not suf.startswith("(repetida")
            cuerpo = lin[1:]
            k = next(i for i, x in enumerate(cuerpo) if x.startswith("**Respuesta"))
            mm_ = re.match(r"\*\*Respuesta(?: \((.*?)\))?\.\*\*\s*(.*)", cuerpo[k])
            clave = (m.group(3), m.group(2), int(m.group(4))) + (("parcial",) if parcial else ())
            if clave in r: r[clave]["lineas"] += ["", "**%s.**" % suf] + cuerpo[k:]; continue
            r[clave] = dict(suf=suf, fuente=mm_.group(1) or "", lineas=([mm_.group(2)] if mm_.group(2).strip() else []) + cuerpo[k + 1:])
    return r

def leer_propias(p):
    r = {}
    if not os.path.exists(p): return r
    for ent in re.split(r"^### ", open(p).read(), flags=re.M)[1:]:
        lin = ent.split("\n"); r[lin[0].strip()] = "\n".join(lin[1:]).strip()
    return r

def cabecera(titulo, color=A.ACENTO):
    cab = Table([[Paragraph(A.inline(titulo), E["ex"])]], colWidths=[ANCHO])
    cab.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), color), ("LEFTPADDING", (0, 0), (-1, -1), 7),
                             ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
    cab._marca = titulo
    return cab

def caja_letra(fl):
    t = Table([[x] for x in fl], colWidths=[ANCHO])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), A.FONDO_P), ("LINEBELOW", (0, -1), (-1, -1), 0.8, A.BORDE_P),
                           ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                           ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
                           ("TOPPADDING", (0, 0), (-1, 0), 6), ("BOTTOMPADDING", (0, -1), (-1, -1), 7)]))
    return t

class Doc2(A.Doc):
    def afterFlowable(self, f):
        A.Doc.afterFlowable(self, f)
        if isinstance(f, Paragraph) and getattr(f, "_toc2", None):
            clave = "s%d" % id(f); self.canv.bookmarkPage(clave); self.canv.addOutlineEntry(f._toc2, clave, 1)
            self.notify("TOCEntry", (1, f._toc2, self.page, clave))

def main(fitems, fclas, dfig, dtemas, fintro, fprop, salida):
    items = json.load(open(fitems))
    v1 = leer_v1(dtemas)
    prop = leer_propias(fprop)
    fechas = {}
    for f in items:
        if f.startswith("solSim"): continue
        js = json.load(open(os.path.join(os.path.dirname(fitems), "json", f + ".json")))
        y, m = ym(f); dia = None
        for e in js["elems"][:6]:
            mt = re.search(r"(\d{1,2})\s+de\s+([A-Za-zé]+)\s+(?:de\s+|del\s+)?(\d{4})", e.get("txt", ""))
            if mt and mt.group(2).lower() in NMES: dia = int(mt.group(1)); break
        fechas[f] = "%02d/%s/%s" % (dia, m, y) if dia else "%s/%s" % (m, y)
    clas = {}
    for l in open(fclas):
        f, k, tp, t, src, _ = l.rstrip("\n").split("\t")
        clas[(f, k)] = (tp, CORR.get((f, k), t))
    grupos = {}  # (parte, era, tema) -> [(clave orden, f, k)]
    for (f, k), (tp, t) in clas.items():
        era = "A" if "".join(ym(f)) in RECIENTES else "B"
        y, m = ym(f)
        grupos.setdefault((tp, era, t), []).append(((y, m), f, k))
    for g in grupos.values(): g.sort(key=lambda x: (x[0], x[2]), reverse=True)
    nT = sum(1 for v in clas.values() if v[0] == "T"); nP = len(clas) - nT
    nTA = sum(len(v) for kk, v in grupos.items() if kk[0] == "T" and kk[1] == "A"); nPA = sum(len(v) for kk, v in grupos.items() if kk[0] == "P" and kk[1] == "A")

    doc = Doc2(salida, pagesize=A4, title="Banco de preguntas y problemas de exámenes", author="Arquitectura de Computadoras, FING")
    fr = Frame(18 * mm, 16 * mm, ANCHO, A4[1] - 32 * mm, id="f")
    def pie(canv, d):
        canv.saveState(); canv.setFont("Lato", 8); canv.setFillColor(A.GRIS)
        canv.drawString(18 * mm, 10 * mm, "Arquitectura de Computadoras · Banco de preguntas y problemas de exámenes")
        canv.drawRightString(A4[0] - 18 * mm, 10 * mm, str(d.page)); canv.restoreState()
    doc.addPageTemplates([PageTemplate("portada", [fr]), PageTemplate("normal", [fr], onPage=pie)])
    hoy = datetime.date.today().strftime("%d/%m/%Y")
    h = [Spacer(1, 55 * mm), Paragraph("Banco de preguntas y problemas de exámenes", E["port1"]), Spacer(1, 8 * mm),
         Paragraph("Arquitectura de Computadoras · FING, UdelaR", E["port2"]), Spacer(1, 4 * mm),
         Paragraph(f"Parte 1: {nT} preguntas teóricas · Parte 2: {nP} problemas", E["port3"]),
         Paragraph(f"{len(fechas)} exámenes de diciembre de 2011 a julio de 2026, con la solución oficial o una propia", E["port3"]),
         Spacer(1, 45 * mm), Paragraph(f"Preparado para el examen del 15/12/2026 · versión del {hoy}", E["port3"]),
         NextPageTemplate("normal"), PageBreak()]
    toc = TableOfContents(); toc.levelStyles = [E["toc1"], ParagraphStyle("toc2", parent=E["p"], leftIndent=14, fontSize=9.6, leading=13)]
    h += [Paragraph("Contenido", E["h2"]), toc, PageBreak()]
    # Introducción
    lin = open(fintro).read().replace("NUM_T", str(nT)).replace("NUM_P", str(nP)).replace("NUM_EX", str(len(fechas))).replace("NUM_TA", str(nTA)).replace("NUM_PA", str(nPA)).split("\n")
    buf = []; primero = True
    for l in lin:
        if l.startswith("## "):
            h.extend(A.bloques(buf, ANCHO)); buf = []
            h.append(Paragraph(A.inline(l[3:]), E["h1"] if primero else E["h2"])); primero = False
        else: buf.append(l)
    h.extend(A.bloques(buf, ANCHO))

    sin_sol = []
    for tp, titulo_parte, temas in [("T", "Parte 1 · Preguntas teóricas", TEMAS_T), ("P", "Parte 2 · Problemas (ejercicios largos)", TEMAS_P)]:
        for era, titulo_era in [("A", "desde diciembre de 2024"), ("B", "exámenes anteriores (2011 a julio de 2024)")]:
            n_era = sum(len(grupos.get((tp, era, c), [])) for c, _, _ in temas)
            h += [PageBreak(), Paragraph(A.inline(f"{titulo_parte}: {titulo_era}"), E["h1"]),
                  Paragraph(A.inline(f"*{n_era} {'preguntas' if tp == 'T' else 'problemas'}, agrupados por tema; dentro de cada tema, del más nuevo al más viejo.*"), E["sub"])]
            for cod, nom, nota in temas:
                lista = grupos.get((tp, era, cod), [])
                if not lista: continue
                ph = Paragraph(A.inline(nom), E["h2"]); ph._toc2 = nom
                h += [CondPageBreak(60 * mm), ph, Paragraph(A.inline(f"*{nota} · {len(lista)} {'preguntas' if tp == 'T' else 'problemas'}*"), E["sub"])]
                for _, f, k in lista:
                    it = items[f][k]; meta = items[f]["_meta"]; y, m = ym(f)
                    tipo_vis = k if tp == "T" else k.replace("Ejercicio", "Problema")
                    if f == "solExAC202102": tipo_vis = k + " (examen en línea)"
                    titulo = f"Examen {fechas[f]} · {tipo_vis}"
                    letra = flujo(it["letra"], dfig, meta["izq"], meta["der"], ANCHO - 16)
                    bloque = [cabecera(titulo.upper().replace("·", " · "), A.ACENTO if tp == "T" else A.OCRE)]
                    if letra: bloque.append(caja_letra(letra))
                    clave_p = f"{f} · {k}"
                    resp = []
                    cv1 = v1.get((y, m, int(k.split()[-1]))) if tp == "T" else None
                    if cv1:
                        fuente = cv1["fuente"] or "solución oficial"
                        resp.append(Paragraph(A.inline("Respuesta · " + fuente + " (redactada en limpio)"), E["lab"]))
                        resp += A.bloques(cv1["lineas"], ANCHO)
                        figs = [e for e in it["sol"] if e["k"] == "fig"]
                        if figs:
                            resp.append(Paragraph(A.inline("Figura de la solución oficial"), E["lab"]))
                            for e in figs: resp += [figura(e, dfig), Spacer(1, 4)]
                    elif it["sol"]:
                        resp.append(Paragraph(A.inline("Solución oficial"), E["lab"]))
                        resp += flujo(it["sol"], dfig, meta["izq"], meta["der"])
                    else:
                        sin_sol.append(clave_p)
                    cp = v1.get((y, m, int(k.split()[-1]), "parcial")) if tp == "T" else None
                    if cp:
                        lin = ["**%s.**" % cp["suf"]] + [re.sub(r"^\*\*Respuesta(?: \((.*?)\))?\.\*\*", "", x) for x in cp["lineas"]]
                        nota_fl = A.bloques(lin, ANCHO - 16)
                        t = Table([[Paragraph(A.inline("Respuesta redactada en limpio (" + (cp["fuente"] or "solución oficial") + ")"), E["lab"])]] + [[x] for x in nota_fl], colWidths=[ANCHO])
                        t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#eef5f6")), ("LINEBEFORE", (0, 0), (0, -1), 2, A.ACENTO),
                                               ("LEFTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 1), ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]))
                        resp += [Spacer(1, 3), t]
                    if clave_p in prop:
                        txt = prop[clave_p]
                        mlab = re.match(r"^\*\*(.+?)\.\*\*\s*", txt)
                        lab = "Nota"
                        if mlab: lab = mlab.group(1); txt = txt[mlab.end():]
                        nota_fl = A.bloques(txt.split("\n"), ANCHO - 16)
                        t = Table([[Paragraph(A.inline(lab), E["lab"])] + []] + [[x] for x in nota_fl], colWidths=[ANCHO])
                        t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#fbf4e8")), ("LINEBEFORE", (0, 0), (0, -1), 2, A.OCRE),
                                               ("LEFTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 1), ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]))
                        resp += [Spacer(1, 3), t]
                    h += [CondPageBreak(40 * mm), KeepTogether(bloque[:2] + resp[:2])] + bloque[2:] + resp[2:] + [Spacer(1, 10)]
    doc.multiBuild(h)
    if sin_sol: print("SIN SOLUCIÓN:", sin_sol)
    print("T:", nT, "P:", nP, "TA:", nTA, "PA:", nPA)

if __name__ == "__main__":
    main(*sys.argv[1:8])
