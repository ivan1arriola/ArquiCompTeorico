# Arma el HTML de la "edición de estudio" (PDF Aprender / Practicar) a partir de su .md.
#
# Uso (desde Herramientas/pdf):
#   python3 edicion_a_html.py ../../PDF/ediciones/01_Sistemas_de_Numeracion/aprender.md \
#       ../../PDF/fuentes/01_Sistemas_de_Numeracion_aprender.html
#   CHROME=/ruta/a/chrome node imprimir.mjs <html> <pdf>
#
# Requiere: pip install markdown-it-py mdit_py_plugins beautifulsoup4
#
# El .md de la edición sigue el marcado de
# Proyecto/Verificaciones/01_Sistemas_de_Numeracion/plan_edicion_estudio.md, sec. 3:
# recuadros por rótulo (Idea clave, El docente, Figura, Paso a paso, Ojo, Probá vos, Control,
# Preguntado en, Para profundizar, Origen), notas al pie con las fuentes (se juntan al final de
# cada capítulo) y marcas <!-- ilustracion: … --> para los SVG calculados.
import re
import sys
from pathlib import Path
from urllib.parse import unquote

from bs4 import BeautifulSoup, Comment, NavigableString
from markdown_it import MarkdownIt
from mdit_py_plugins.footnote import footnote_plugin

import ilustraciones
from md_a_html import arte_portada, leer, slug

RECUADROS = [
    ("Idea clave", "idea"),
    ("El docente", "cita"),
    ("Paso a paso", "pasos"),
    ("Ojo", "ojo"),
    ("Probá vos", "proba"),
    ("Control", "control"),
    ("Preguntado en", "preguntado"),
    ("Para profundizar", "profundizar"),
    ("Origen", "origen"),
]


def enlazar_referencias(capitulos, salida):
    """Convierte en enlaces las referencias a capítulos ("capítulo 8", "capítulos 3 y 6",
    "cap. 4", celdas "2 · Práctica guiada") y, en "Solución: capítulo 6, <ejercicio>", el
    ejercicio a su solución cuando el título del encabezado empieza igual."""
    ids = {}
    for cap in capitulos:
        n = cap.find("div", class_="cap-num")
        h1 = cap.find("h1")
        if n is not None and h1 is not None:
            ids[int(re.sub(r"\D", "", n.get_text()))] = (h1["id"], cap)

    def norm(t):
        t = re.sub(r"\s+", " ", t).strip().lower()
        return re.sub(r"[^\wáéíóúñ ]+", "", t)

    def enlace(num, texto):
        a = salida.new_tag("a", href=f"#{ids[num][0]}")
        a.string = texto
        return a

    patron = re.compile(r"((?:[Cc]apítulos?|[Cc]ap\.)\s+)(\d+)((?:\s*(?:,|y)\s*\d+)*)")
    saltar = {"a", "pre", "code", "h1", "h2", "h3", "h4", "aside", "nav", "th", "figcaption", "sup"}
    for cap in capitulos:
        for t in list(cap.find_all(string=True)):
            if isinstance(t, Comment) or any(p.name in saltar for p in t.parents):
                continue
            if not patron.search(t):
                continue
            partes, pos = [], 0
            for m in patron.finditer(t):
                n1 = int(m.group(2))
                if n1 not in ids:
                    continue
                partes.append(NavigableString(t[pos:m.start()] + m.group(1)))
                partes.append(enlace(n1, m.group(2)))
                resto = m.group(3)
                p2 = 0
                for m2 in re.finditer(r"\d+", resto):
                    n2 = int(m2.group())
                    partes.append(NavigableString(resto[p2:m2.start()]))
                    partes.append(enlace(n2, m2.group()) if n2 in ids else NavigableString(m2.group()))
                    p2 = m2.end()
                partes.append(NavigableString(resto[p2:]))
                pos = m.end()
            if not partes:
                continue
            partes.append(NavigableString(t[pos:]))
            for x in partes:
                t.insert_before(x)
            t.extract()
        # Celdas "N · Título" y columnas cuyo encabezado es "Capítulo": el número es el enlace.
        for tabla in cap.find_all("table"):
            cabeza = [th.get_text().strip().lower() for th in tabla.find_all("th")]
            for fila in tabla.find_all("tr"):
                for j, td in enumerate(fila.find_all("td")):
                    txt = td.get_text().strip()
                    m = re.match(r"^(\d+)\s*·\s*(.+)$", txt)
                    if m and int(m.group(1)) in ids and not td.find("a"):
                        td.clear()
                        td.append(enlace(int(m.group(1)), txt))
                    elif j < len(cabeza) and cabeza[j].startswith("cap") and not td.find("a"):
                        nums = re.findall(r"\d+", txt)
                        if nums and all(int(x) in ids for x in nums):
                            td.clear()
                            ult = 0
                            for m3 in re.finditer(r"\d+|[^\d]+", txt):
                                if m3.group().isdigit():
                                    td.append(enlace(int(m3.group()), m3.group()))
                                else:
                                    td.append(NavigableString(m3.group()))
    # "Solución: capítulo N, <ejercicio>": se enlaza el ejercicio a su encabezado de solución
    # (el capítulo de soluciones es el 6 en los módulos 01 a 03 y el 5 en el 04).
    for cap in capitulos:
        for p in cap.find_all("p"):
            txt = p.get_text()
            m = re.match(r"^Solución:\s*capítulo\s+(\d+),\s*(.+?)\.\s*$", txt)
            if not m or int(m.group(1)) not in ids:
                continue
            n_sol = int(m.group(1))
            soluciones = [(norm(h.get_text()), h) for h in ids[n_sol][1].find_all(["h2", "h3"])]
            candidatos = [norm(m.group(2)), norm(m.group(2).split(", ")[-1])]
            for objetivo in candidatos:
                h = next((h for clave, h in soluciones if objetivo and clave.startswith(objetivo)), None)
                if h is not None:
                    break
            if h is not None:
                p.clear()
                p.append(NavigableString("Solución: "))
                a = salida.new_tag("a", href=f"#{h['id']}")
                a.string = f"capítulo {n_sol}, {m.group(2)}"
                p.append(a)
                p.append(NavigableString("."))

ABREVIATURAS = {"ej", "sec", "pág", "págs", "cap", "p", "vs", "etc", "nº", "aprox", "fig"}


def partir_parrafos(texto, maximo=48):
    """Parte los párrafos largos en párrafos de dos o tres oraciones, sin tocar ni una palabra.
    Solo actúa sobre líneas de prosa (no listas, tablas, recuadros, código ni encabezados)."""
    salida, en_codigo = [], False
    for ln in texto.split("\n"):
        if ln.startswith("```"):
            en_codigo = not en_codigo
        if en_codigo or not ln or ln[0] in "#>|-<[ 0123456789`" or len(ln.split()) <= maximo:
            salida.append(ln)
            continue
        # Oraciones: fin de oración (con sus notas al pie) seguido de mayúscula o apertura.
        trozos, ini = [], 0
        for m in re.finditer(r"[.?!:](?:\[\^\d+\])*\s+(?=[A-ZÁÉÍÓÚÑ¿¡*`(\"])", ln):
            antes = re.findall(r"(\w+)\W*$", ln[:m.start()])
            if antes and antes[0].lower() in ABREVIATURAS:
                continue
            if m.group().startswith(":"):
                continue
            trozos.append(ln[ini:m.end()].strip())
            ini = m.end()
        trozos.append(ln[ini:].strip())
        grupos, actual = [], ""
        for t in trozos:
            if actual and len((actual + " " + t).split()) > maximo:
                grupos.append(actual)
                actual = t
            else:
                actual = (actual + " " + t).strip()
        if actual:
            grupos.append(actual)
        # Un grupo con código o negrita abiertos se une al siguiente.
        fusion = []
        for g in grupos:
            if fusion and (fusion[-1].count("`") % 2 or fusion[-1].count("**") % 2):
                fusion[-1] += " " + g
            else:
                fusion.append(g)
        salida.extend(("\n\n".join(fusion)).split("\n"))
    return "\n".join(salida)


def barras(texto):
    """Pasa la notación con apóstrofo (a', (a+b)', x1'') a HTML con barra encima (span.neg)."""
    from html import escape as esc
    pila = [[]]          # cada nivel: lista de (es_atomo, html)
    i = 0
    while i < len(texto):
        ch = texto[i]
        if ch == "(":
            pila.append([])
        elif ch == ")" and len(pila) > 1:
            dentro = "".join(h for _, h in pila.pop())
            pila[-1].append((True, f"({dentro})"))
        elif ch in "'’":
            nivel = pila[-1]
            if nivel and nivel[-1][0]:
                nivel[-1] = (True, f'<span class="neg">{nivel[-1][1]}</span>')
            else:
                nivel.append((False, esc(ch)))
        elif ch.isalpha():
            j = i + 1
            while j < len(texto) and (texto[j].isdigit() or texto[j] in "₀₁₂₃₄₅₆₇₈₉"):
                j += 1
            pila[-1].append((True, esc(texto[i:j])))
            i = j
            continue
        else:
            pila[-1].append((False, esc(ch)))
        i += 1
    while len(pila) > 1:
        dentro = "".join(h for _, h in pila.pop())
        pila[-1].append((False, "(" + dentro))
    return "".join(h for _, h in pila[0])


def convertir(md_path, html_path):
    meta, texto = leer(md_path)
    texto = partir_parrafos(texto)
    md = MarkdownIt("commonmark", {"html": True}).enable("table").use(footnote_plugin)
    cuerpo = BeautifulSoup(md.render(texto), "html.parser")

    # Complementos con barra (módulos de lógica, front matter `barras: "si"`): en el código en línea
    # y en los bloques ```bool, `a'` se imprime como a con barra y `(a+b)'` con la barra sobre todo.
    if meta.get("barras") == "si":
        for code in cuerpo.find_all("code"):
            if code.parent.name != "pre" and "'" in code.get_text():
                texto_code = code.get_text()
                code.clear()
                code.append(BeautifulSoup(barras(texto_code), "html.parser"))

    # Anclas de encabezados.
    vistos = {}
    for h in cuerpo.find_all(re.compile("^h[1-6]$")):
        s = slug(h.get_text())
        n = vistos.get(s, 0)
        vistos[s] = n + 1
        h["id"] = s if n == 0 else f"{s}-{n}"
    for a in cuerpo.find_all("a", href=True):
        if a["href"].startswith("#"):
            a["href"] = unquote(a["href"])

    # Código.
    for code in cuerpo.find_all("code"):
        pre = code.parent
        if pre.name != "pre":
            continue
        clases = code.get("class") or []
        lenguaje = clases[0].replace("language-", "") if clases else "text"
        if lenguaje == "mermaid":
            nuevo = cuerpo.new_tag("pre", attrs={"class": "mermaid"})
            nuevo.string = re.sub(r'(\b\w+)\{"(.*?)"\}', r'\1{{"\2"}}', code.get_text())
            pre.replace_with(nuevo)
        elif lenguaje in ("asm", "c"):
            code["class"] = f"language-{lenguaje}"
        else:
            pre["class"] = "cuenta"
            if lenguaje == "bool" and meta.get("barras") == "si":
                code.replace_with(BeautifulSoup(barras(code.get_text()), "html.parser"))
            else:
                code.unwrap()
            # Una cuenta larga achica solo su propio bloque para entrar en el ancho de la caja
            # (unos 440 pt útiles; cada carácter monoespaciado ocupa 0,6 em).
            largo = max((len(ln) for ln in pre.get_text().splitlines()), default=0)
            if largo and 440 / (0.6 * largo) < 10.6:
                pre["style"] = f"font-size: {440 / (0.6 * largo):.1f}pt"

    # Recuadros.
    n_fig = 0
    for bq in list(cuerpo.find_all("blockquote")):
        primero = bq.find("p")
        fuerte = primero.find("strong") if primero else None
        rotulo = ""
        if fuerte is not None and primero.contents and primero.contents[0] == fuerte:
            rotulo = fuerte.get_text().strip().rstrip(":").strip()
        if rotulo.startswith("Figura"):
            n_fig += 1
            fig = cuerpo.new_tag("figure")
            cap = cuerpo.new_tag("figcaption")
            num = cuerpo.new_tag("span", attrs={"class": "num"})
            num.string = f"Figura {n_fig}"
            fuerte.extract()
            cap.append(num)
            for hijo in list(primero.contents):
                cap.append(hijo)
            siguiente = bq.find_next_sibling()
            bq.replace_with(fig)
            if siguiente is not None and siguiente.name in ("table", "pre", "ul", "ol"):
                fig.append(siguiente.extract())
            fig.append(cap)
            continue
        clase = next((c for e, c in RECUADROS if rotulo.startswith(e)), None)
        div = cuerpo.new_tag("div", attrs={"class": f"caja {clase or 'nota'}"})
        if clase:
            fuerte.extract()
            # Quita los dos puntos o espacios que quedaron tras el rótulo.
            if primero.contents and isinstance(primero.contents[0], NavigableString):
                t = primero.contents[0].lstrip(" :")
                # El rótulo pasa a etiqueta aparte: el texto empieza con mayúscula.
                if t and t[0].islower():
                    t = t[0].upper() + t[1:]
                primero.contents[0].replace_with(t)
            if clase != "origen":
                et = cuerpo.new_tag("span", attrs={"class": "etiqueta"})
                et.string = rotulo
                div.append(et)
        for hijo in list(bq.contents):
            div.append(hijo)
        bq.replace_with(div)

    # Ilustraciones calculadas.
    n_ilus = 0
    for com in list(cuerpo.find_all(string=lambda t: isinstance(t, Comment))):
        m = re.match(r"\s*ilustracion:\s*(.+?)\s*$", str(com))
        if not m:
            continue
        fig = com.find_next("figure")
        if fig is not None:
            svg = BeautifulSoup(ilustraciones.generar(m.group(1)), "html.parser")
            viejo = fig.find(["table", "pre"], recursive=False)
            if viejo is not None:
                viejo.replace_with(svg)
            else:
                fig.insert(0, svg)
            n_ilus += 1
        com.extract()

    # Insignias del tipo de solución.
    for h in cuerpo.find_all(["h2", "h3", "h4"]):
        for st in h.find_all("strong"):
            t = st.get_text().strip()
            m = re.match(r"^\((a|b|c)\)\s*(.*)$", t)
            if not m:
                continue
            clase = {"a": "oficial", "b": "openfing", "c": "propia"}[m.group(1)]
            badge = cuerpo.new_tag("span", attrs={"class": f"tipo {clase}"})
            badge.string = t
            st.replace_with(badge)

    # "Dificultad: ★ …" es una línea de rótulo, no un párrafo de texto.
    for p_ in cuerpo.find_all("p"):
        if p_.get_text().startswith("Dificultad:"):
            p_["class"] = "dificultad"

    # Notas al pie: se sacan de la lista final para repartirlas por capítulo.
    notas = {}
    bloque_notas = cuerpo.find("section", class_="footnotes")
    if bloque_notas is not None:
        for li in bloque_notas.find_all("li", class_="footnote-item"):
            for back in li.find_all("a", class_="footnote-backref"):
                back.decompose()
            notas[li["id"]] = li.extract()
        sep = cuerpo.find("hr", class_="footnotes-sep")
        if sep is not None:
            sep.decompose()
        bloque_notas.decompose()
    for sup in cuerpo.find_all("sup", class_="footnote-ref"):
        a = sup.find("a")
        a.string = re.sub(r"[\[\]]", "", a.get_text()).split(":")[0]

    # Capítulos: cada H1 abre una sección en página nueva, con sus fuentes al final.
    salida = BeautifulSoup("", "html.parser")
    capitulos = []
    actual = salida.new_tag("section", attrs={"class": "capitulo"})
    capitulos.append(actual)
    for nodo in list(cuerpo.contents):
        if getattr(nodo, "name", None) == "h1":
            actual = salida.new_tag("section", attrs={"class": "capitulo"})
            capitulos.append(actual)
            m = re.match(r"^\s*Capítulo\s+(\d+)\s*·\s*(.*)$", nodo.get_text())
            if m:
                apertura = salida.new_tag("header", attrs={"class": "apertura"})
                num = salida.new_tag("div", attrs={"class": "cap-num"})
                num.string = f"Capítulo {m.group(1)}"
                h1 = salida.new_tag("h1", attrs={"id": nodo["id"]})
                h1.string = m.group(2)
                apertura.append(num)
                apertura.append(h1)
                actual.append(apertura)
                continue
        if getattr(nodo, "name", None) == "hr":
            continue
        actual.append(nodo)
    capitulos = [c for c in capitulos if c.get_text(strip=True)]
    n_notas = 0
    for cap in capitulos:
        refs = []
        for a in cap.select("sup.footnote-ref a"):
            fid = a["href"].lstrip("#")
            if fid in notas and fid not in refs:
                refs.append(fid)
        if not refs:
            continue
        caja = salida.new_tag("aside", attrs={"class": "fuentes"})
        tit = salida.new_tag("h4")
        tit.string = "Fuentes del capítulo"
        caja.append(tit)
        ol = salida.new_tag("ol")
        for fid in refs:
            li = notas.pop(fid)
            numero = re.sub(r"\D", "", fid.split(":")[0]) or "?"
            li["value"] = numero
            ol.append(li)
            n_notas += 1
        caja.append(ol)
        cap.append(caja)

    enlazar_referencias(capitulos, salida)

    # Índice: capítulos (y conceptos en Aprender).
    nav = salida.new_tag("nav", attrs={"class": "indice"})
    tit = salida.new_tag("h2")
    tit.string = "Contenido"
    nav.append(tit)
    ol = salida.new_tag("ol")
    for cap in capitulos:
        h1 = cap.find("h1")
        if h1 is None:
            continue
        li = salida.new_tag("li")
        num = cap.find("div", class_="cap-num")
        a = salida.new_tag("a", href=f"#{h1['id']}")
        a.string = (num.get_text() + " · " if num else "") + h1.get_text()
        li.append(a)
        subs = cap.find_all(["h2", "h3"])
        if subs:
            sub = salida.new_tag("ul")
            ultimo = None
            for h in subs:
                l2 = salida.new_tag("li")
                a2 = salida.new_tag("a", href=f"#{h['id']}")
                a2.string = re.sub(r"\s+", " ", h.get_text()).strip()
                l2.append(a2)
                if h.name == "h3" and ultimo is not None:
                    # Los h3 (ejercicios, soluciones) cuelgan del h2 anterior.
                    if ultimo.find("ul") is None:
                        ultimo.append(salida.new_tag("ul"))
                    ultimo.find("ul").append(l2)
                else:
                    sub.append(l2)
                    if h.name == "h2":
                        ultimo = l2
            li.append(sub)
        ol.append(li)
    nav.append(ol)

    numero = meta.get("modulo", "")
    nombre = meta.get("titulo", "")
    edicion = meta.get("edicion", "")
    titulo_doc = f"{numero} · {nombre} · {edicion}"
    portada = (
        f'<div class="portada {edicion.lower()}">\n'
        + arte_portada()
        + '  <div class="curso">Arquitectura de Computadoras · Facultad de Ingeniería, UdelaR</div>\n'
        f'  <div class="numero">{numero}</div>\n'
        f"  <h1>{nombre}</h1>\n"
        f'  <div class="edicion">{edicion}</div>\n'
        f'  <p class="bajada">{meta.get("bajada", "")}</p>\n'
        '  <div class="datos">Edición de estudio derivada del material verificado del módulo. '
        "Las fuentes exactas están en las notas al final de cada capítulo.</div>\n"
        "</div>\n"
    )
    html = (
        "<!doctype html>\n<html lang=\"es\" data-escala=\"0.81\">\n<head>\n  <meta charset=\"utf-8\">\n"
        f"  <title>{titulo_doc}</title>\n"
        '  <link rel="stylesheet" href="../../Herramientas/pdf/plantilla_estudio.css">\n'
        "</head>\n"
        + f'<body class="{edicion.lower()}">\n'
        + portada
        + str(nav)
        + "\n".join(str(c) for c in capitulos)
        + "\n</body>\n</html>\n"
    )
    doc = BeautifulSoup(html, "html.parser")
    ids = {t["id"] for t in doc.find_all(id=True)}
    rotos = sorted({a["href"][1:] for a in doc.find_all("a", href=True)
                    if a["href"].startswith("#") and a["href"][1:] not in ids})
    Path(html_path).write_text(html, encoding="utf-8")
    palabras = sum(len(c.get_text(" ").split()) for c in capitulos)
    print(f"HTML generado: {html_path} · capítulos: {len(capitulos)} · figuras: {n_fig} · "
          f"ilustraciones: {n_ilus} · notas: {n_notas} (sin ubicar: {len(notas)}) · "
          f"palabras: {palabras} · enlaces rotos: {len(rotos)}")
    for r in rotos:
        print("  roto:", r)
    return len(rotos) + len(notas)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Uso: python3 edicion_a_html.py <entrada.md> <salida.html>")
        sys.exit(1)
    sys.exit(1 if convertir(sys.argv[1], sys.argv[2]) else 0)
