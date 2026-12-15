#!/usr/bin/env python3
"""Tarjetas de ejercicios prácticos: problemas de exámenes, parciales y talleres.

Uso (desde la raíz del repo, requiere pymupdf y pillow):
    python3 Herramientas/practica/construir.py

Lee las letras y soluciones oficiales en PDF, separa cada ejercicio con las herramientas
del banco v2 (Herramientas/banco2/extraer.py y segmentar.py), conserva las figuras
recortadas del PDF y divide la solución oficial por partes (a, b, c...).
Escribe sitio/paginas/practica/data.json y las figuras en sitio/paginas/practica/fig/.
"""
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B2 = ROOT / "Herramientas" / "banco2"
sys.path.insert(0, str(B2))
from segmentar import segmentar  # noqa: E402

PRUEBAS = ROOT / "Material_Curso" / "Pruebas_anteriores"
EXAMENES = PRUEBAS / "Letras y soluciones - Exámenes Anteriores-20261125"
PARCIALES = PRUEBAS / "Letras y soluciones - Parciales Anteriores-20261125"
TEMARIO = ROOT / "Material_Curso" / "Temario"
OUT = ROOT / "sitio" / "paginas" / "practica"
REPO_URL = "https://github.com/ivan1arriola/ArquiCompTeorico/blob/main/"
NUEVO_DESDE = (2024, 8)

TEMAS = {
    "es": "E/S e interrupciones",
    "asm": "8086: de C a assembler",
    "rom": "Memorias ROM y RAM",
    "sec": "Circuitos secuenciales",
    "cache": "Caché y memoria",
    "comb": "Álgebra de Boole y combinatorios",
    "cod": "Códigos y errores",
    "num": "Numeración y representación",
    "cpu": "CPU, pipeline y otros",
}
DESDE_BANCO = {"PA": "asm", "PB": "es", "PC": "rom", "PD": "sec", "PE": "cache"}
# Correcciones manuales del banco v2 (Herramientas/banco2/armar.py, CORR)
CORR = {("solExAC20121222", "Problema 1"): "PB", ("solExAC20121222", "Problema 2"): "PD",
        ("solExAC20130222", "Problema 2"): "PD", ("solExAC201807", "Problema 2"): "PE",
        ("solExAC201907", "Problema 2"): "PA"}
CLAVES = [
    ("es", r"interrup|puerto|e/s\b|entrada/salida|controlador|dedicad|sensor|display|motor|tecla|bot[oó]n|timer|tics?\b"),
    ("rom", r"\bROM\b|\bRAM\b|memoria de \d|organizaci[oó]n de la memoria|chips? de memoria|cargarROM|carga de la ROM"),
    ("sec", r"flip|biestable|m[aá]quina de estados?|moore|mealy|secuencial|contador|diagrama de estados|registro de desplazamiento"),
    ("cache", r"cach[eé]|\bTLB\b|memoria virtual|localidad"),
    ("asm", r"8086|assembler|ensamblador|compil|\bstack\b|\bpila\b|registros? (AX|BX|SP|BP)|\bMOV\b|procedimiento"),
    ("comb", r"karnaugh|compuerta|multiplexor|demultiplexor|decodificador|combinacional|combinatori|booleana|suma de productos|tabla de verdad|sumador"),
    ("cod", r"hamming|paridad|detecci[oó]n.*error|correcci[oó]n.*error|c[oó]digo de gray|distancia"),
    ("num", r"\bbase\b|binari|hexadecimal|complemento a|punto flotante|IEEE|\bBCD\b|representaci[oó]n|overflow"),
    ("cpu", r"pipeline|\bMIC\b|microinstrucci|\bMAL\b|\bCPU\b|von neumann|superescalar|RISC|CISC"),
]
LIGAS = {"ﬁ": "fi", "ﬂ": "fl", "ﬀ": "ff", "ﬃ": "ffi", "ﬄ": "ffl", "\uf0b7": "•", "▪": "•", "–": "–"}

ETIQ = re.compile(r"^\s*[A-Za-z_]\w*:\s*(;.*)?$")
CODE = re.compile(r"^\s*([A-Za-z_]\w*:\s*(MOV|PUSH|POP|CALL|RET|IRET|JMP|J[A-Z]{1,3}|CMP|ADD|SUB|INC|DEC|IN|OUT|LOOP|DB|DW|INT)\b|(MOV|PUSH|POP|CALL|RET|IRET|JMP|J[A-Z]{1,3}|CMP|ADD|ADC|SUB|SBB|INC|DEC|AND|OR|XOR|NOT|SHL|SHR|SAL|SAR|ROL|ROR|RCL|RCR|IN|OUT|LOOP|CLI|STI|INT|MUL|IMUL|DIV|IDIV|LEA|LES|LDS|TEST|NEG|CBW|CWD|XCHG|NOP|HLT|ORG|DB|DW|DD|ASSUME|PUSHF|POPF|LODSB|STOSB|MOVSB|REP)\b\s|.*\b(proc|endp|PROC|ENDP|segment|ends)\b|.*[;{}]\s*(//.*)?$|.*\s//|\s*//|\s*#define|\s*(void|int|char|short|long|unsigned|struct|typedef|for|while|if|else|return|do|switch|case|break|uchar|ushort)\b.*[;{(]|\s*\}|\s*\{)")
PARTE = re.compile(r"^\s*(?:<b>)?\s*(?:Parte\s*\(?([A-Ha-h]|\d|[IVX]{1,4})\b\)?\s*[:.)-]?|\(?([a-hA-H])\)(?:\s|$|<)|([a-h])[.](?:\s|$)|([a-h])\s*[-–]\s)")


def limpiar(s):
    for a, b in LIGAS.items():
        s = s.replace(a, b)
    s = s.replace("<super>", "<sup>").replace("</super>", "</sup>")
    s = unicodedata.normalize("NFC", s)
    return s


def es_codigo(e):
    if e.get("mono"):
        return True
    t = e["txt"].strip()
    return bool(t) and bool(CODE.match(t)) and len(t) < 110


def es_tabla(e):
    return e["k"] == "lin" and len(re.findall(r"\S(\s|\u00a0){3,}\S", e["txt"])) >= 2


def a_html(elems, izq, der, figs_usadas, figdir):
    """Elementos extraídos -> HTML (párrafos reconstruidos, listas, código, tablas de texto y figuras)."""
    out, par, cod, tab = [], None, [], []

    def cerrar_tab():
        nonlocal tab
        if tab:
            x0 = min(c["x0"] for c in tab)
            lineas = [" " * min(int(round((c["x0"] - x0) / 4.2)), 30) + re.sub(r"</?(b|i)>", "", limpiar(c["html"])).replace("\u00a0", " ").rstrip() for c in tab]
            out.append('<pre class="tabla">' + "\n".join(lineas) + "</pre>")
        tab = []

    def cerrar_par():
        nonlocal par
        if par:
            txt = limpiar(par["html"].strip())
            sang = max(0, min(4, int((par["x0"] - izq) / 16)))
            if re.match(r"^(•|–|-|▪|●|\uf0b7)\s", limpiar(par["txt"].strip())):
                txt = re.sub(r"^\s*(•|–|-|▪|●)(\s| )+", "", txt)
                out.append(f'<p class="li s{sang}">{txt}</p>')
            else:
                out.append(f'<p class="s{sang}">{txt}</p>')
        par = None

    def cerrar_cod():
        nonlocal cod
        if cod:
            x0 = min(c["x0"] for c in cod)
            lineas = []
            for c in cod:
                n = int(round((c["x0"] - x0) / 4.2))
                lineas.append(" " * min(n, 24) + limpiar(c["html"]).replace(" ", " ").rstrip())
            texto = "\n".join(lineas)
            texto = re.sub(r"</?(b|i|sup|sub)>", "", texto)
            out.append(f"<pre><code>{texto}</code></pre>")
        cod = []

    for i, e in enumerate(elems):
        if es_tabla(e) and not es_codigo(e):
            cerrar_par(); cerrar_cod(); tab.append(e); continue
        if tab and e["k"] == "lin" and e["txt"].strip() and abs(e["y0"] - tab[-1]["y1"]) < 14 and len(e["txt"].strip()) < 60 and e["page"] == tab[-1]["page"]:
            tab.append(e); continue
        cerrar_tab()
        if e["k"] == "lin" and ETIQ.match(e["txt"]) and not e.get("mono"):
            sig = next((x for x in elems[i + 1:i + 2] if x["k"] == "lin"), None)
            if cod or (sig is not None and es_codigo(sig)):
                cerrar_par(); cod.append(e); continue
        if e["k"] == "fig":
            cerrar_par(); cerrar_cod()
            figs_usadas.add(e["png"])
            w = int(min(760, e["w"] * 1.35))
            out.append(f'<figure><img src="fig/{e["png"]}" alt="Figura de la letra original" loading="lazy" style="width:{w}px"></figure>')
            continue
        if not e["txt"].strip() or re.match(r"^\s*(Respuestas?|Soluci[oó]n( oficial)?)\s*:?\s*$", e["txt"]):
            continue
        if es_codigo(e) or (cod and e["txt"].strip() in ("}", "{", "end", "endp")):
            cerrar_par(); cod.append(e); continue
        cerrar_cod()
        t = e["txt"].strip()
        nuevo = bool(re.match(r"^(•|–|-|▪|●|\uf0b7|[a-zA-Z]\)|\([a-zA-Z]\)|\d+[).]|[ivx]+[.)]|Parte|Nota|Se pide)", t))
        sigue = par["last_x1"] >= der - 40 or bool(re.match(r"^[a-záéíóúñ(]", t)) if par else False
        if par and not nuevo and sigue and par["x0"] - 4 <= e["x0"] <= par["x0"] + 30:
            h = par["html"]
            if h.endswith("-") and re.match(r"^[a-záéíóúñ]", t):
                par["html"] = h[:-1] + e["html"].lstrip()
            else:
                par["html"] = h.rstrip() + " " + e["html"].lstrip()
            par["txt"] += " " + e["txt"]; par["last_x1"] = e["x1"]
        else:
            cerrar_par()
            par = dict(html=e["html"], txt=e["txt"], x0=e["x0"], last_x1=e["x1"])
    cerrar_par(); cerrar_cod(); cerrar_tab()
    return "\n".join(out)


def partes_solucion(elems, izq):
    """Divide la solución en partes según rótulos a), b), Parte A... al margen izquierdo."""
    grupos, cur = [], None
    vistos = set()
    for e in elems:
        if e["k"] == "lin" and e["x0"] <= izq + 60 and not e.get("mono"):
            m = PARTE.match(limpiar(e["txt"]))
            if m:
                letra = next(g for g in m.groups() if g).lower()
                if letra not in vistos or letra != (cur or {}).get("id"):
                    if letra in vistos and cur and cur["id"] == letra:
                        pass
                    else:
                        vistos.add(letra)
                        cur = {"id": letra, "elems": []}
                        grupos.append(cur)
        if cur is None:
            cur = {"id": "", "elems": []}
            grupos.append(cur)
        cur["elems"].append(e)
    # Si sólo hay un rótulo (o ninguno), es una solución entera
    etiquetadas = [g for g in grupos if g["id"]]
    if len(etiquetadas) < 2 and not (len(etiquetadas) == 1 and etiquetadas[0]["id"] == "b" and grupos[0]["id"] == ""):
        return [{"id": "", "elems": elems}]
    # el texto previo al primer rótulo va con la primera parte
    if grupos[0]["id"] == "" and len(grupos) > 1:
        if grupos[1]["id"] == "b":
            grupos[0]["id"] = "a"  # la parte a) arrancaba en la misma línea del título
        else:
            grupos[1]["elems"] = grupos[0]["elems"] + grupos[1]["elems"]
            grupos = grupos[1:]
    return grupos


# Parciales viejos donde la solución no tiene rótulo propio y el segmentador la pega donde no va.
# (archivo, ítem) -> regex de la primera línea de la solución dentro de la letra
SOL_EN_LETRA = {
    ("solParcial2017", "Pregunta 3"): r"^En caso de interpretarse|^mapear",
    ("solParcial2017", "Pregunta 5"): r"^El programa se puede ejecutar",
    ("solParcial2020", "Pregunta 3"): r"^Para indexar la cache",
    ("solParcial2020", "Pregunta 4"): r"^Respuestas",
    ("solParcial2012", "Pregunta 5"): r"^Respuestas",
}
# (archivo, ítem origen) -> (regex de la primera línea a mover, ítem destino): solución pegada al ítem anterior
SOL_EN_OTRO = {
    ("solParcial2011", "Pregunta 2"): (r"^a\)\s*¿Porqu[eé] las ROM", "Pregunta 3"),
    ("solPrimerParcial2022", "Pregunta 1"): (r"^(a\)\s*)?En 8086 las direcciones|^a\)\s*Describa el modelo de memoria segmentada", "Pregunta 2"),
}


def corregir_items(f, its):
    for (ff, k), rx in SOL_EN_LETRA.items():
        key = tuple(k.rsplit(" ", 1)); key = (key[0], int(key[1]))
        if ff == f and key in its:
            L = its[key]["letra"]
            i = next((j for j, e in enumerate(L) if e["k"] == "lin" and re.search(rx, limpiar(e["txt"]).strip())), None)
            if i is not None:
                its[key]["sol"] = L[i:] + its[key]["sol"]; its[key]["letra"] = L[:i]
    for (ff, k), (rx, dest) in SOL_EN_OTRO.items():
        key = tuple(k.rsplit(" ", 1)); key = (key[0], int(key[1]))
        dk = tuple(dest.rsplit(" ", 1)); dk = (dk[0], int(dk[1]))
        if ff == f and key in its and dk in its:
            S = its[key]["sol"]
            i = next((j for j, e in enumerate(S) if e["k"] == "lin" and re.search(rx, limpiar(e["txt"]).strip())), None)
            if i is not None:
                its[dk]["sol"] = S[i:] + its[dk]["sol"]; its[key]["sol"] = S[:i]
    return its


def tema_por_texto(texto):
    for k, rx in CLAVES:
        if re.search(rx, texto, re.I):
            return k
    return "cpu"


def correr_extraccion(pdfs, tmp):
    (tmp / "json").mkdir(parents=True, exist_ok=True)
    (tmp / "fig").mkdir(exist_ok=True)
    for pdf in pdfs:
        dest = tmp / "json" / (Path(pdf).stem.replace(" ", "") + ".json")
        subprocess.run([sys.executable, str(B2 / "extraer.py"), str(pdf), str(dest), str(tmp / "fig")],
                       check=True, stdout=subprocess.DEVNULL)


def segmentar_taller(nombre, d):
    """Talleres: cortar por 'Ejercicio N' o 'N)' / 'N.' al margen izquierdo; 'Parte A/B' como prefijo."""
    items, cur, parte = {}, None, ""
    izq = d["izq"]
    for e in d["elems"]:
        if e["k"] == "lin":
            t = limpiar(e["txt"]).strip()
            mp = re.match(r"^Parte\s+([A-Z])\b[:.]?\s*(.*)$", t)
            if mp and e["x0"] <= izq + 6:
                parte = mp.group(1); cur = None; continue
            m = re.match(r"^(?:Ejercicio|Problema)\s+(\d+)\s*[:.)]?\s*(.*)$", t) or \
                (re.match(r"^(\d+)\s*[).]\s+(.*)$", t) if e["x0"] <= izq + 6 else None)
            if m and e["x0"] <= izq + 6:
                key = (parte + " " if parte else "") + "Ejercicio " + m.group(1)
                cur = items.setdefault(key, {"letra": [], "sol": [], "titulo": m.group(2)})
                if m.group(2):
                    e2 = dict(e); e2["txt"] = m.group(2); e2["html"] = m.group(2)
                    cur["letra"].append(e2)
                continue
            if re.match(r"^(Objetivos|Introducci[oó]n|Resolver los siguientes?)", t) and e["x0"] <= izq + 6:
                cur = None; continue
        if cur is not None:
            cur["letra"].append(e)
    return items


def fecha_examen(nombre, d):
    m = re.search(r"(20\d\d)(\d\d)(\d\d)?", nombre.replace("ArqComp1", "ArqComp"))
    y, mes = int(m.group(1)), int(m.group(2))
    for e in d["elems"][:8]:
        mt = re.search(r"(\d{1,2})\s+de\s+([A-Za-zé]+)\s+(?:de\s+|del\s+)?(\d{4})", e.get("txt", ""))
        if mt:
            return y, mes, int(mt.group(1))
    return y, mes, int(m.group(3)) if m.group(3) else None


def main():
    if OUT.exists():
        shutil.rmtree(OUT / "fig", ignore_errors=True)
    (OUT / "fig").mkdir(parents=True, exist_ok=True)
    tarjetas = []
    figs_usadas = set()
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        # ---------- Exámenes: sólo los problemas largos (clasificados por el banco v2) ----------
        pdfs_ex = sorted(glob.glob(str(EXAMENES / "*" / "sol*.pdf")))
        correr_extraccion(pdfs_ex, tmp / "ex")
        subprocess.run([sys.executable, str(B2 / "segmentar.py"), str(tmp / "ex" / "json"), str(tmp / "ex" / "items.json")],
                       check=True, stdout=subprocess.DEVNULL)
        subprocess.run([sys.executable, str(B2 / "clasificar.py"), str(tmp / "ex" / "items.json"),
                        str(ROOT / "Material_Estudio_Preguntas" / "fuentes" / "temas"), str(tmp / "ex" / "clas.tsv")],
                       check=True, stdout=subprocess.DEVNULL)
        items = json.load(open(tmp / "ex" / "items.json"))
        clas = {}
        for l in open(tmp / "ex" / "clas.tsv"):
            f, k, tp, t, _, _ = l.rstrip("\n").split("\t")
            clas[(f, k)] = (tp, CORR.get((f, k), t))
        propias = {}
        for ent in re.split(r"^### ", open(ROOT / "Material_Estudio_Banco" / "fuentes" / "propias.md").read(), flags=re.M)[1:]:
            cab, _, cuerpo = ent.partition("\n")
            propias[cab.strip()] = cuerpo.strip()
        for f, its in items.items():
            if f.startswith("solSim"):
                continue
            d = json.load(open(tmp / "ex" / "json" / f"{f}.json"))
            y, mes, dia = fecha_examen(f, d)
            pdf = next(p for p in pdfs_ex if Path(p).stem.replace(" ", "") == f)
            for k, it in its.items():
                if k == "_meta" or clas.get((f, k), ("T",))[0] != "P" or not it["letra"]:
                    continue
                tema = DESDE_BANCO.get(clas[(f, k)][1], "cpu")
                tarjetas.append(armar_tarjeta("examen", f, k, it, d, y, mes, dia, tema, pdf, figs_usadas, tmp / "ex" / "fig",
                                              nota=propias.get(f"{f} · {k}")))
        # ---------- Parciales (todas sus preguntas son ejercicios prácticos) y talleres de preparación ----------
        pdfs_pa = sorted(glob.glob(str(PARCIALES / "*.pdf")) + glob.glob(str(PARCIALES / "*" / "*.pdf")))
        correr_extraccion(pdfs_pa, tmp / "pa")
        for pdf in pdfs_pa:
            f = Path(pdf).stem.replace(" ", "")
            d = json.load(open(tmp / "pa" / "json" / f"{f}.json"))
            its = corregir_items(f, segmentar(f, d))
            nombre = Path(pdf).stem
            if nombre == "letraParcial2013":
                continue  # misma letra que solParcial2013, que además trae la solución
            m = re.search(r"(20\d\d)", nombre) or re.search(r"^(20\d\d)$", str(Path(pdf).parent.name))
            y = int(m.group(1)) if m else None
            kind = "taller" if "Taller" in nombre else "parcial"
            for (tipo, n), it in sorted(its.items()):
                k = f"{tipo} {n}"
                if not it["letra"]:
                    continue
                texto = " ".join(e.get("txt", "") for e in it["letra"] + it["sol"])
                tarjetas.append(armar_tarjeta(kind, f, k, it, d, y, None, None, tema_por_texto(texto), pdf, figs_usadas,
                                              tmp / "pa" / "fig", nombre=nombre))
        # ---------- Talleres del curso 2026 (sólo letra) ----------
        pdfs_ta = sorted(p for p in glob.glob(str(TEMARIO / "*" / "*.pdf")) if re.search(r"[Tt]aller", Path(p).name))
        correr_extraccion(pdfs_ta, tmp / "ta")
        for pdf in pdfs_ta:
            f = Path(pdf).stem.replace(" ", "")
            d = json.load(open(tmp / "ta" / "json" / f"{f}.json"))
            nombre = Path(pdf).stem
            num = re.search(r"[Tt]aller\s*0?(\d+)", nombre)
            for k, it in segmentar_taller(f, d).items():
                if not it["letra"]:
                    continue
                texto = " ".join(e.get("txt", "") for e in it["letra"])
                tarjetas.append(armar_tarjeta("taller", f, k, it, d, 2026, None, None, tema_por_texto(texto), pdf, figs_usadas,
                                              tmp / "ta" / "fig", nombre=f"Taller {int(num.group(1)) if num else ''}".strip()))
        for png in figs_usadas:
            for sub in ("ex", "pa", "ta"):
                src = tmp / sub / "fig" / png
                if src.exists():
                    shutil.copy2(src, OUT / "fig" / png); break
    tarjetas.sort(key=lambda t: (t["orden"], t["n"]), reverse=True)
    for t in tarjetas:
        t.pop("orden")
    (OUT / "data.json").write_text(json.dumps({"temas": TEMAS, "tarjetas": tarjetas}, ensure_ascii=False, separators=(",", ":")))
    from collections import Counter
    print(len(tarjetas), "tarjetas", dict(Counter(t["kind"] for t in tarjetas)), len(figs_usadas), "figuras")


MESN = "enero febrero marzo abril mayo junio julio agosto setiembre octubre noviembre diciembre".split()


def armar_tarjeta(kind, f, k, it, d, y, mes, dia, tema, pdf, figs_usadas, figdir, nota=None, nombre=None):
    izq, der = d["izq"], d["der"]
    tipo, _, n = k.rpartition(" ")
    if kind == "examen":
        fecha = f"{dia:02d}/{mes:02d}/{y}" if dia else f"{mes:02d}/{y}"
        origen = f"Examen {fecha}"
        nuevo = (y, mes) >= NUEVO_DESDE
        orden = (y, mes, dia or 0)
    elif kind == "parcial":
        cual = "Primer parcial" if "Primer" in nombre else "Segundo parcial" if "Segundo" in nombre else \
            "Simulacro de primer parcial" if "simulacro" in nombre.lower() else "Parcial de demostración" if "Prueba" in nombre else "Parcial"
        origen = f"{cual} {y}" if y else cual
        nuevo = bool(y) and y >= 2024
        orden = (y or 2000, 11 if "Segundo" in nombre else 9, 0)
    else:
        if nombre and nombre.startswith("Taller_Prep"):
            origen = "Taller de preparación " + ("del primer parcial" if "Primer" in nombre else "del segundo parcial") + f" {y}"
        else:
            origen = f"{nombre} (curso {y})"
        nuevo = True
        orden = (y, 0, 0)
    pag = next((e.get("page") for e in it["letra"] if e.get("page")), 1)
    letra = a_html(it["letra"], izq, der, figs_usadas, figdir)
    sol = []
    if it.get("sol"):
        for g in partes_solucion(it["sol"], izq):
            sol.append({"parte": g["id"], "html": a_html(g["elems"], izq, der, figs_usadas, figdir)})
    num = n
    etiqueta = f"{tipo} {num}" if kind != "taller" else k
    return {
        "id": f"{f}-{k}".replace(" ", "_"),
        "kind": kind,
        "course": "nuevo" if nuevo else "viejo",
        "origen": origen,
        "item": etiqueta,
        "n": n,
        "tema": tema,
        "letra": letra,
        "sol": sol,
        "nota": nota,
        "pdf": REPO_URL + str(Path(pdf).relative_to(ROOT)).replace(" ", "%20") + f"#page={pag}",
        "orden": orden,
    }


if __name__ == "__main__":
    main()
