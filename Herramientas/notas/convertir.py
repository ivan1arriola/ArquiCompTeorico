#!/usr/bin/env python3
"""Convierte las 23 Notas de Teórico a Markdown editable (Material_Estudio_Notas/) y coteja palabra por palabra.

Uso (desde la raíz del repo):
  python3 Herramientas/notas/convertir.py            # convierte las que no existen todavía y coteja todas
  python3 Herramientas/notas/convertir.py 01 X86-2   # reconvierte solo esas (SOBRESCRIBE su .md)
  python3 Herramientas/notas/convertir.py --cotejo   # solo coteja

Un .md ya convertido NO se sobrescribe salvo que se nombre: las correcciones manuales quedan.
El cotejo compara las palabras del PDF (sin encabezado ni pie) con las del Markdown más las que
quedan dentro de los recortes de figuras, y escribe Material_Estudio_Notas/verificaciones/cotejo.md."""
import json, os, re, sys, unicodedata
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "libro"))
import pymupdf
from nota_md import Conversor, traducir, acentos_latex

T = "Material_Curso/Temario/"
DEST = "Material_Estudio_Notas"
# id, archivo .md, PDF, título del capítulo en el libro, diapositivas, márgenes (arriba, abajo)
NOTAS = [
    ("01", "01_Sistemas_de_Numeracion", T + "01_Sistemas_de_Numeracion/Notas_01_Sistemas_de_Numeracion_2026_v4.6.pdf", "Sistemas de numeración", False, None),
    ("02", "02_Codigos_y_Errores", T + "02_Codigos_y_errores/Notas_02_Codigos_y_Errores_2026_v4.5.pdf", "Códigos y errores", False, None),
    ("03", "03_Representacion_Interna", T + "03_Representacion_interna_de_datos/Notas_03_Representacion_Interna_de_Datos_2026_v5.pdf", "Representación interna de datos", False, None),
    ("04", "04_Algebra_de_Boole", T + "04_Algebra_de_Bool/Notas_04_Algebra_de_Boole_2026_v4.4.pdf", "Álgebra de Boole", False, None),
    ("05", "05_Circuitos_Combinatorios", T + "05_Circuitos_Combinatorios/Notas_05_Circuitos_Combinatorios_2026_v5.1.pdf", "Circuitos combinatorios", False, None),
    ("06", "06_Memorias_ROM", T + "06_Memorias/Notas_06_Memorias_ROM_2026_v5.pdf", "Memorias ROM", False, None),
    ("07", "07_Flip_Flops", T + "06_Memorias/Notas_07_Flip_Flops_2026_v5.pdf", "Flip-flops", False, None),
    ("08", "08_Contadores", T + "06_Memorias/Notas_08_Contadores_2026_v5.pdf", "Contadores", False, None),
    ("09", "09_Memorias_RAM", T + "06_Memorias/Notas_09_Memorias_RAM_2026_v5.pdf", "Memorias RAM", False, None),
    ("10", "10_Maquinas_de_Estado", T + "07_Maquinas_De_Estado/Notas_10_Maquinas_de_Estado_2026_v4.4.pdf", "Máquinas de estado", False, None),
    ("11", "11_Circuitos_Secuenciales", T + "08_Circuitos_Secuenciales/Notas_11_Circuitos_Secuenciales_2026_v5.pdf", "Circuitos secuenciales", False, None),
    ("12", "12_Maquina_Logica_General", T + "09_Maquina_Logica_General/Notas_12_Maquina_Logica_General_2025_v4.3a.pdf", "Máquina lógica general", False, None),
    ("13", "13_Arquitectura_Von_Neumann", T + "09_Maquina_Logica_General/Notas_13_Arquitectura_Von_Neumann_2025_v4.3a.pdf", "Arquitectura Von Neumann", False, None),
    ("14", "14_Organizacion_de_la_CPU", T + "10_CPU/Notas_14_Organizacion_de_la_CPU_2025_v4.3b.pdf", "Organización de la CPU", False, None),
    ("X86-0", "X86_0_Microprocesador_8086", T + "11_Arquitectura_Intel_x86/Notas_8086_Microprocesador_General_2011_v2.2.pdf", "Microprocesador 8086 (notas de curso 2011)", False, None),
    ("X86-1", "X86_1_Ensamblador_y_Memoria", T + "11_Arquitectura_Intel_x86/Notas_8086_Parte1_Ensamblador_y_Memoria_2016.pdf", "Intel 8086, parte 1: ensamblador y memoria (2016)", True, (44, 10)),
    ("X86-2", "X86_2_Funciones_y_Datos", T + "11_Arquitectura_Intel_x86/Notas_8086_Parte2_Funciones_y_Datos_2016.pdf", "Intel 8086, parte 2: funciones y datos (2016)", True, (44, 10)),
    ("X86-3", "X86_3_Interrupciones_y_DMA", T + "11_Arquitectura_Intel_x86/Notas_8086_Parte3_Interrupciones_y_DMA_2017.pdf", "Intel 8086, parte 3: interrupciones y DMA (2017)", True, (44, 10)),
    ("15", "15_Entrada_y_Salida", T + "12_Entrada_Salida_e_Interrupciones/Notas_15_Entrada_y_Salida_2026_v4.4.pdf", "Entrada/salida", False, None),
    ("16", "16_Interrupciones", T + "12_Entrada_Salida_e_Interrupciones/Notas_16_Interrupciones_2026_v4.6.pdf", "Interrupciones", False, None),
    ("19", "19_Jerarquia_de_Memoria", T + "13_Jerarquia_de_Memoria/Notas_19_Jerarquia_de_Memoria_2026_v4.5.pdf", "Jerarquía de memoria", False, None),
    ("18", "18_Pipeline", T + "14_Pipeline/Notas_18_Pipeline_2025_v4.3c.pdf", "Pipeline", False, None),
    ("SUP", "SUP_Superescalares", T + "15_Superescalares/Notas_Superescalares_2025.pdf", "Superescalares", True, (0, 0)),
]


# Ajustes por Nota: zonas que se recortan como imagen para conservar la disposición original
OPCIONES = {
    "X86-0": {"entre": ("Lógica:", "Descripción:"), "paginas_imagen": (2,)},   # pseudocódigo en dos columnas; índice
}


def convertir(n):
    ident, nombre, pdf, titulo, diapo, marg = n
    dfig = os.path.join(DEST, "capitulos", "img", nombre)
    extra = OPCIONES.get(ident, {})
    c = Conversor(pdf, "Nota " + ident, dfig, "img/" + nombre, diapo, marg, **extra)
    cuerpo = c.convertir()
    cab = "# %s {#nota-%s}\n\n<!-- Fuente: %s -->\n\n" % (titulo, ident.lower(), pdf)
    open(os.path.join(DEST, "capitulos", nombre + ".md"), "w", encoding="utf-8").write(cab + cuerpo + "\n")
    json.dump({"pdf": pdf, "recortes": c.recortes, "en_figura": c.en_figura, "tablas": c.tablas, "margenes": [c.arriba, c.abajo], "diapositivas": diapo},
              open(os.path.join(DEST, "verificaciones", nombre + ".json"), "w"), indent=0)
    print("convertida", ident, "→", nombre + ".md,", len(c.recortes), "figuras")


def normal(t, diapo):
    t = traducir(t, "")
    t = unicodedata.normalize("NFKC", acentos_latex(t) if diapo else t)
    return "".join(ch for ch in t.lower() if ch.isalnum())


def md_texto(md):
    md = re.sub(r"<!--.*?-->", " ", md, flags=re.S)
    md = re.sub(r"!\[[^\]]*\]\([^)]*\)(\{[^}]*\})?", " ", md)
    md = re.sub(r"\{#[^}]*\}", " ", md)
    md = re.sub(r"^:::.*$", " ", md, flags=re.M)
    md = re.sub(r"^# .*$", " ", md, count=1, flags=re.M)      # título del capítulo (agregado)
    md = re.sub(r"\\(.)", r"\1", md)
    return md


def texto_pdf(info, diapo):
    """Texto del PDF en orden de lectura, sin encabezado ni pie; aparte, lo que quedó en recortes y en tablas."""
    arriba, abajo = info["margenes"]
    doc = pymupdf.open(info["pdf"])
    recs, tabs = {}, {}
    for pg, r in info["recortes"] + info.get("en_figura", []): recs.setdefault(pg, []).append(pymupdf.Rect(r))
    for pg, r in info.get("tablas", []): tabs.setdefault(pg, []).append(pymupdf.Rect(r))
    partes, fig, tab = [], [], []
    for p in doc:
        H = p.rect.height
        for b in p.get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                y0, y1 = l["bbox"][1], l["bbox"][3]
                if y1 < arriba or y0 > H - abajo: continue
                for s in l["spans"]:
                    t = traducir(s["text"], s["font"])
                    r = pymupdf.Rect(s["bbox"])
                    c = pymupdf.Point((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2)
                    if any(f.contains(c) for f in tabs.get(p.number, [])): tab.append(t)
                    elif l["dir"][0] < 0.9 or any(f.contains(c) for f in recs.get(p.number, [])): fig.append(t)
                    else: partes.append(t)
    return normal(" ".join(partes), diapo), normal(" ".join(fig), diapo), normal(" ".join(tab), diapo)


def cotejar(n):
    """Alinea el texto corrido del PDF con el del Markdown (solo letras y dígitos) y compara aparte, como
    multiconjunto de caracteres, el texto de las tablas. Devuelve los tramos que faltan y los que sobran."""
    import difflib
    ident, nombre, pdf, titulo, diapo, marg = n
    info = json.load(open(os.path.join(DEST, "verificaciones", nombre + ".json")))
    a, fig, tab = texto_pdf(info, diapo)
    md = open(os.path.join(DEST, "capitulos", nombre + ".md"), encoding="utf-8").read()
    md = md_texto(md)
    md_tab = normal(" ".join(l for l in md.split("\n") if l.startswith("|")), diapo)
    b = normal("\n".join(l for l in md.split("\n") if not l.startswith("|")), diapo)
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    falta, sobra = [], []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op in ("delete", "replace") and i2 > i1:
            falta.append((a[max(0, i1 - 12):i1], a[i1:i2], a[i2:i2 + 12]))
        if op in ("insert", "replace") and j2 > j1:
            sobra.append((b[max(0, j1 - 12):j1], b[j1:j2], b[j2:j2 + 12]))
    sob = "".join(x[1] for x in sobra); fal = "".join(x[1] for x in falta)
    falta = [x for x in falta if len(x[1]) < 4 or x[1] not in sob]
    sobra = [x for x in sobra if len(x[1]) < 4 or x[1] not in fal]
    ft, st = Counter(tab) - Counter(md_tab), Counter(md_tab) - Counter(tab)
    if ft: falta.append(("(tablas)", "".join(sorted(ft.elements())), ""))
    if st: sobra.append(("(tablas)", "".join(sorted(st.elements())), ""))
    return len(a) + len(tab), falta, sobra


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    os.makedirs(os.path.join(DEST, "capitulos", "img"), exist_ok=True)
    os.makedirs(os.path.join(DEST, "verificaciones"), exist_ok=True)
    if "--cotejo" not in sys.argv:
        for n in NOTAS:
            existe = os.path.exists(os.path.join(DEST, "capitulos", n[1] + ".md"))
            if n[0] in args or (not args and not existe): convertir(n)
    open(os.path.join(DEST, "orden.txt"), "w").write(
        "# Orden del temario del curso. Un archivo por línea.\n" + "\n".join(n[1] + ".md" for n in NOTAS) + "\n")
    rep = ["# Cotejo palabra por palabra contra los PDF originales", "",
           "Se alinea el texto del PDF (sin encabezado ni pie, y sin lo que quedó dentro de un recorte de figura) con el del "
           "Markdown, comparando solo letras y dígitos. *Faltan*: caracteres del PDF que no están en el Markdown. "
           "*Sobran*: caracteres del Markdown que no están en el PDF. Los tramos que solo cambiaron de lugar no se cuentan.", "",
           "| Nota | Caracteres en el PDF | Faltan | Sobran |", "|---|---:|---:|---:|"]
    detalle = []
    for n in NOTAS:
        if not os.path.exists(os.path.join(DEST, "verificaciones", n[1] + ".json")): continue
        total, falta, sobra = cotejar(n)
        nf, ns = sum(len(x[1]) for x in falta), sum(len(x[1]) for x in sobra)
        rep.append("| %s | %d | %d | %d |" % (n[0], total, nf, ns))
        if falta or sobra:
            detalle += ["", "## Nota " + n[0], ""]
            detalle += ["- falta: …%s **[%s]** %s…" % x for x in falta]
            detalle += ["- sobra: …%s **[%s]** %s…" % x for x in sobra]
        print(n[0], total, "faltan", nf, "sobran", ns)
    open(os.path.join(DEST, "verificaciones", "cotejo.md"), "w", encoding="utf-8").write("\n".join(rep + detalle) + "\n")


if __name__ == "__main__":
    main()
