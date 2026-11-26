#!/usr/bin/env python3
# Muestra: convierte un capítulo de la edición de estudio (.md) a Typst, para compararlo con el PDF de
# HTML + Chrome. Mismo marcado que edicion_a_html.py (ver Proyecto/Verificaciones/01_Sistemas_de_Numeracion/
# plan_edicion_estudio.md, sec. 3). Uso: md_a_typst.py entrada.md salida.typ [linea_hasta]
import re, sys, pathlib
from markdown_it import MarkdownIt
from mdit_py_plugins.footnote import footnote_plugin
import ilustraciones

ESC = re.compile(r'([\\#$*_`@<>\[\]{}~\-+=/])')
def esc(t): return ESC.sub(r'\\\1', t)

CAJAS = {  # rótulo -> (color de borde, fondo, ícono)
    "Idea clave": ("#1f5fa8", "#e8f0fa", "★"), "El docente": ("#2e7d4f", "#e9f5ee", "❝"),
    "Ojo": ("#b3261e", "#fcecea", "!"), "Probá vos": ("#a8650d", "#fcf3e3", "✎"),
    "Control": ("#6c45a0", "#f1ebf8", "✓"), "Preguntado en": ("#a8650d", "#fcf3e3", "⚑"),
    "Para profundizar": ("#1d7f99", "#e6f4f8", "+"), "Paso a paso": ("#1f5fa8", "#e8f0fa", "→"),
    "Origen": ("#5d6879", "#f3f4f6", "i"), "Figura": ("#5d6879", "#ffffff", ""),
}

class Conv:
    def __init__(s, md, tmp):
        s.notas, s.out, s.tmp, s.nilu, s.sin_tabla = {}, [], tmp, 0, False
        s.mi = MarkdownIt("commonmark").enable("table").use(footnote_plugin)
        s.tokens = s.mi.parse(md)
        for i, t in enumerate(s.tokens):  # definiciones de notas
            if t.type == "footnote_open":
                j = i + 1; partes = []
                while s.tokens[j].type != "footnote_close":
                    if s.tokens[j].type == "inline": partes.append(s.inline(s.tokens[j].children))
                    j += 1
                s.notas[t.meta["label"]] = " ".join(partes)

    def inline(s, ch):
        r = []
        for t in ch:
            k = t.type
            if k == "text": r.append(esc(t.content))
            elif k in ("softbreak",): r.append(" ")
            elif k == "hardbreak": r.append(" \\ ")
            elif k == "strong_open": r.append("#strong[")
            elif k == "em_open": r.append("#emph[")
            elif k in ("strong_close", "em_close"): r.append("]")
            elif k == "code_inline": r.append("#cod(" + s.lit(t.content) + ")")
            elif k == "link_open": r.append("#link(" + s.lit(t.attrGet("href")) + ")[")
            elif k == "link_close": r.append("]")
            elif k == "html_inline": pass
            elif k == "footnote_ref":
                lab = t.meta["label"]; r.append("#footnote[" + s.notas.get(lab, "?") + "]")
            else: r.append(esc(t.content))
        return "".join(r)

    @staticmethod
    def lit(t): return '"' + t.replace("\\", "\\\\").replace('"', '\\"') + '"'

    def tabla(s, i):
        filas, alin, j = [], [], i + 1
        while s.tokens[j].type != "table_close":
            t = s.tokens[j]
            if t.type == "tr_open": filas.append([])
            elif t.type in ("th_open", "td_open"):
                st = t.attrGet("style") or ""
                if len(filas) == 1: alin.append("right" if "right" in st else "center" if "center" in st else "left")
            elif t.type == "inline": filas[-1].append(s.inline(t.children))
            j += 1
        n = len(filas[0])
        cab = ", ".join(f"[#strong[{c}]]" for c in filas[0])
        cuerpo = ",\n  ".join(", ".join(f"[{c}]" for c in f) for f in filas[1:])
        txt = (f"#figure-tabla(({', '.join(alin)}{',' if n == 1 else ''}), ({cab},),\n  {cuerpo})\n")
        return txt, j

    def render(s, toks=None):
        T = s.tokens; i = 0; out = []
        while i < len(T):
            t = T[i]
            if t.type == "footnote_block_open":
                while T[i].type != "footnote_block_close": i += 1
                i += 1; continue
            if t.type == "heading_open":
                nivel = int(t.tag[1]); txt = s.inline(T[i+1].children); i += 3
                out.append(f"#h{nivel}[{txt}]\n"); continue
            if t.type == "paragraph_open":
                out.append(s.inline(T[i+1].children) + "\n\n"); i += 3; continue
            if t.type == "table_open":
                x, i = s.tabla(i)
                if not s.sin_tabla: out.append(x)
                s.sin_tabla = False; i += 1; continue
            if t.type == "fence":
                if t.info.strip() == "mermaid": out.append("#diagrama-ruido()\n")
                else: out.append(f"#bloque-cuenta({s.lit(t.content.rstrip(chr(10)))})\n")
                i += 1; continue
            if t.type == "html_block":
                m = re.match(r"\s*<!--\s*ilustracion:\s*(.+?)\s*-->", t.content)
                if m:
                    s.nilu += 1; f = s.tmp / f"ilu{s.nilu}.svg"; f.write_text(ilustraciones.generar(m.group(1)), encoding="utf-8")
                    s.sin_tabla = True; out.append(f'#image("{f.name}", width: 100%)\n#v(-0.4em)\n')
                i += 1; continue
            if t.type == "blockquote_open":
                j = i + 1; nivel = 1
                while nivel:
                    if T[j].type == "blockquote_open": nivel += 1
                    if T[j].type == "blockquote_close": nivel -= 1
                    j += 1
                inner = T[i+1:j-1]
                p = [c for c in inner[1].children if not (c.type == "text" and c.content == "")]  # primer párrafo
                rot = p[1].content.rstrip(":") if p and p[0].type == "strong_open" else None
                resto = s.inline(p[3:]) if rot else s.inline(p)
                resto = resto.lstrip()
                extra = ""
                k = 3
                while k < len(inner):
                    if inner[k].type == "inline": extra += "\n\n" + s.inline(inner[k].children)
                    k += 1
                b, f, ic = CAJAS.get(rot, ("#5d6879", "#f3f4f6", ""))
                if rot == "Figura": out.append(f"#pie-figura[{resto}]\n")
                else: out.append(f"#caja({s.lit(b)}, {s.lit(f)}, {s.lit(ic)}, {s.lit(rot or '')})[{resto}{extra}]\n")
                i = j; continue
            i += 1
        return "".join(out)

PLANTILLA = r'''
#set page(paper: "a4", margin: (x: 20mm, top: 22mm, bottom: 22mm),
  footer: context [#set text(size: 8.5pt, fill: rgb("#5d6879"));Sistemas de numeración · Aprender #h(1fr) #counter(page).display()])
#set text(font: ("Source Serif 4", "DejaVu Serif"), size: 11pt, lang: "es", fill: rgb("#1b2333"))
#set par(justify: false, leading: 0.72em, spacing: 1.05em)
#set footnote.entry(separator: line(length: 25%, stroke: 0.4pt + luma(160)), gap: 0.5em)
#show footnote.entry: set text(size: 8.5pt)
#let cod(t) = text(font: ("JetBrains Mono", "DejaVu Sans Mono"), size: 0.88em, fill: rgb("#163f73"))[#t]
#let h1(c) = { pagebreak(weak: true); block(width: 100%, inset: (bottom: 6pt), stroke: (bottom: 2pt + rgb("#1f5fa8")), text(size: 22pt, weight: "bold", fill: rgb("#163f73"))[#c]); v(0.6em) }
#let h2(c) = { v(1.1em, weak: true); block(breakable: false, sticky: true, text(size: 14pt, weight: "bold", fill: rgb("#163f73"))[#c]); v(0.2em) }
#let h3(c) = { v(0.8em, weak: true); block(sticky: true, text(size: 12pt, weight: "bold")[#c]) }
#let caja(borde, fondo, icono, rotulo, cuerpo) = block(width: 100%, breakable: false, above: 1em, below: 1em,
  fill: rgb(fondo), stroke: (left: 3pt + rgb(borde)), inset: (x: 10pt, y: 8pt), radius: (right: 3pt))[
  #text(weight: "bold", fill: rgb(borde), size: 9.5pt)[#icono #upper(rotulo)] \
  #cuerpo]
#let pie-figura(c) = align(center, text(size: 9.5pt, style: "italic", fill: rgb("#5d6879"))[Figura. #c])
#let bloque-cuenta(t) = block(width: 100%, breakable: false, fill: rgb("#f6f7f9"), inset: 9pt, radius: 3pt, above: 1em, below: 1em,
  text(font: ("JetBrains Mono", "DejaVu Sans Mono"), size: 9.4pt, fill: rgb("#1b2333"), raw(t, block: true)))
#let figure-tabla(al, cab, ..filas) = block(breakable: false, above: 1em, below: 1em, table(columns: al.len(),
  align: (c, y) => al.at(c), stroke: (x, y) => (bottom: 0.4pt + rgb("#c9d3e0")), fill: (x, y) => if y == 0 { rgb("#e8f0fa") },
  inset: (x: 7pt, y: 6pt), ..cab, ..filas.pos()))
#let nodo(t, c) = rect(fill: rgb(c), stroke: 1pt + rgb("#1f5fa8"), radius: 4pt, inset: 7pt, width: 100%)[#align(center, text(size: 9.5pt)[#t])]
#let diagrama-ruido() = block(breakable: false, above: 1em, below: 0.6em, grid(columns: (1.2fr, 14pt, 1fr, 14pt, 1.3fr), row-gutter: 8pt, align: horizon + center,
  grid.cell(rowspan: 2, nodo("Dígito = magnitud física", "#e8f0fa")), grid.cell(rowspan: 2)[→], nodo("Decimal: 10 niveles", "#fcf3e3"), [→], nodo("El ruido confunde niveles cercanos", "#fcecea"),
  nodo("Binario: 2 niveles", "#e9f5ee"), [→], nodo("Dos estados fáciles de distinguir", "#e9f5ee")))
#let cap(c) = c
'''

if __name__ == "__main__":
    ent, sal = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    lineas = ent.read_text(encoding="utf-8").split("\n")
    if len(sys.argv) > 3: lineas = lineas[:int(sys.argv[3])]
    md = "\n".join(lineas)
    # notas: se anexan todas las definiciones del archivo completo
    todas = [l for l in ent.read_text(encoding="utf-8").split("\n") if l.startswith("[^")]
    md += "\n\n" + "\n".join(todas)
    c = Conv(md, sal.parent)
    sal.write_text(PLANTILLA + "\n" + c.render(), encoding="utf-8")
    print(f"ilustraciones: {c.nilu} · notas: {len(c.notas)}")
