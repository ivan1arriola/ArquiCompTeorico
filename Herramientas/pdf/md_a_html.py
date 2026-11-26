# Arma el HTML de impresión de un módulo a partir de su maqueta .md (piloto v4).
#
# Uso (desde Herramientas/pdf):
#   python3 md_a_html.py ../../Material_Estudio_Personalizado/01_Sistemas_de_Numeracion.md \
#       ../../PDF/fuentes/01_Sistemas_de_Numeracion.html
#   CHROME=/ruta/a/chrome node imprimir.mjs ../../PDF/fuentes/01_Sistemas_de_Numeracion.html \
#       ../../PDF/01_Sistemas_de_Numeracion.pdf
#
# Requiere: pip install markdown-it-py beautifulsoup4
#
# No agrega contenido: traduce las convenciones del .md (COMPONENTES.md) a los componentes de
# plantilla.css. Las líneas "> **Visual — tipo:** …" pasan a ser el epígrafe numerado del visual
# que las sigue. Los recuadros de origen pasan a tarjetas. Cada parte (H1) empieza en página nueva.
import re
import sys
import unicodedata
from urllib.parse import unquote
from pathlib import Path

from bs4 import BeautifulSoup, Comment, NavigableString

import ilustraciones
from markdown_it import MarkdownIt


def slug(t):
    """Ancla al estilo de GitHub (la misma regla que check_md_01.py)."""
    t = t.strip().lower()
    t = "".join(c for c in t if c.isalnum() or c in " -_" or unicodedata.category(c).startswith("M"))
    return t.replace(" ", "-").replace("_", "")


def leer(md_path):
    texto = Path(md_path).read_text(encoding="utf-8")
    meta = {}
    if texto.startswith("---"):
        _, fm, texto = texto.split("---", 2)
        for ln in fm.splitlines():
            m = re.match(r'^(\w+):\s*"(.*)"\s*$', ln)
            if m:
                meta[m.group(1)] = m.group(2)
    return meta, texto


ETIQUETAS = [
    ("Lo que dijo el docente", "docente"),
    ("Del libro", "libro"),
    ("Material no oficial", "no-oficial"),
    ("⚑ Preguntado en", "preguntado"),
]


MARCAS_MAQUETA = ("Reproduce", "Elaborad", "Dibujad", "Transcribe", "Copiad", "Resolución propia",
                  "resolución propia", "Valores verificados", "valores verificados", "Cada fila",
                  "cada fila", "Construid", "Armad")


def primera_oracion(t):
    m = re.match(r"(.+?[.:])(\s|$)", t)
    return (m.group(1) if m else t).rstrip(":.") + "."


def acortar_epigrafe(cap):
    """Deja en el epígrafe solo qué muestra el visual: saca las notas de maqueta
    ("Reproduce …", "Elaborada acá …") que en el .md documentan el origen."""
    texto = cap.get_text()
    corte = None
    for marca in MARCAS_MAQUETA:
        i = texto.find(marca)
        if i > 0 and (corte is None or i < corte):
            corte = i
    if corte is None:
        return
    # Se reconstruye el epígrafe como texto plano: número + descripción.
    num = cap.find("span", class_="num")
    num_txt = num.get_text() if num else ""
    descr = texto[len(num_txt):corte].strip().rstrip(";,.") + "."
    descr = descr[0].upper() + descr[1:] if descr else descr
    cap.clear()
    if num:
        cap.append(num)
    cap.append(NavigableString(descr))



def arte_portada():
    """Fondo de la portada: la escalera de 653 en binario de las Notas (pág. 4) como textura."""
    filas = []
    patron = "1010001101"
    for i in range(34):
        fila = (patron * 6)[i % 10:][:42]
        filas.append(f'<text x="0" y="{18 + i * 26}">{" ".join(fila)}</text>')
    return ('  <svg class="arte" viewBox="0 0 794 1123" preserveAspectRatio="xMidYMid slice" '
            'font-family="JetBrains Mono, monospace" font-size="18" fill="#ffffff">'
            + "".join(filas) + "</svg>\n")


def convertir(md_path, html_path):
    meta, texto = leer(md_path)
    md = MarkdownIt("commonmark", {"html": True}).enable("table")
    cuerpo = BeautifulSoup(md.render(texto), "html.parser")

    # Anclas de los encabezados (con sufijo -1, -2 para repetidos, como GitHub).
    vistos = {}
    for h in cuerpo.find_all(re.compile("^h[1-6]$")):
        s = slug(h.get_text())
        n = vistos.get(s, 0)
        vistos[s] = n + 1
        h["id"] = s if n == 0 else f"{s}-{n}"

    # markdown-it codifica los enlaces (%C3%A9): se vuelven a texto para que coincidan con los id.
    for a in cuerpo.find_all("a", href=True):
        if a["href"].startswith("#"):
            a["href"] = unquote(a["href"])

    # Código: mermaid, cuentas (text) y código con resaltado.
    for code in cuerpo.find_all("code"):
        pre = code.parent
        if pre.name != "pre":
            continue
        clases = code.get("class") or []
        lenguaje = clases[0].replace("language-", "") if clases else "text"
        if lenguaje == "mermaid":
            nuevo = cuerpo.new_tag("pre", attrs={"class": "mermaid"})
            # En el libro las decisiones van en hexágonos: un rombo con texto largo
            # crece en las dos dimensiones y obliga a achicar todo el diagrama.
            nuevo.string = re.sub(r'(\b\w+)\{"(.*?)"\}', r'\1{{"\2"}}', code.get_text())
            pre.replace_with(nuevo)
        elif lenguaje in ("asm", "c"):
            code["class"] = f"language-{lenguaje}"
        else:
            pre["class"] = "cuenta"
            code.unwrap()

    # Recuadros (blockquote) según su rótulo inicial.
    n_fig = 0
    for bq in list(cuerpo.find_all("blockquote")):
        primero = bq.find("p")
        fuerte = primero.find("strong") if primero else None
        rotulo = fuerte.get_text().strip() if fuerte and primero.contents and primero.contents[0] == fuerte else ""
        if rotulo.startswith("Visual"):
            siguiente = bq.find_next_sibling()
            n_fig += 1
            fig = cuerpo.new_tag("figure")
            cap = cuerpo.new_tag("figcaption")
            num = cuerpo.new_tag("span", attrs={"class": "num"})
            num.string = f"Figura {n_fig}. "
            fuerte.extract()
            cap.append(num)
            for hijo in list(primero.contents):
                cap.append(hijo)
            acortar_epigrafe(cap)
            if siguiente is not None and siguiente.name in ("table", "pre", "ul", "ol"):
                bq.replace_with(fig)
                fig.append(siguiente.extract())
                fig.append(cap)
            else:
                bq.replace_with(fig)
                fig.append(cap)
            continue
        if rotulo.startswith("Fuente"):
            span = cuerpo.new_tag("span", attrs={"class": "fuente"})
            m = re.match(r"Fuente\s*(\(([^)]*)\))?\s*:?", rotulo)
            detalle = m.group(2) if m and m.group(2) else ""
            fuerte.extract()
            if detalle:
                span.append(NavigableString(f"({detalle}) "))
            for p in bq.find_all("p"):
                for hijo in list(p.contents):
                    span.append(hijo)
                span.append(NavigableString(" "))
            bq.replace_with(span)
            continue
        texto_bq = bq.get_text(" ", strip=True)
        if texto_bq.startswith("Verificado"):
            sello = cuerpo.new_tag("span", attrs={"class": "sello"})
            sello.string = primera_oracion(texto_bq)
            bq.replace_with(sello)
            continue
        clase = next((c for e, c in ETIQUETAS if rotulo.startswith(e)), None)
        div = cuerpo.new_tag("div", attrs={"class": f"tarjeta {clase}" if clase else "tarjeta aviso"})
        if clase:
            et = cuerpo.new_tag("span", attrs={"class": "etiqueta"})
            et.string = rotulo.rstrip(":")
            fuerte.extract()
            div.append(et)
        for hijo in list(bq.contents):
            div.append(hijo)
        bq.replace_with(div)

    # Ilustraciones: <!-- ilustracion: nombre args --> antes de un visual reemplaza su
    # contenido (tabla o bloque de texto) por el SVG equivalente; el epígrafe se conserva.
    n_ilus = 0
    for com in list(cuerpo.find_all(string=lambda t: isinstance(t, Comment))):
        m = re.match(r"\s*ilustracion:\s*(.+?)\s*$", str(com))
        if not m:
            continue
        fig = com.find_next("figure")
        if fig is None:
            continue
        svg = BeautifulSoup(ilustraciones.generar(m.group(1)), "html.parser")
        viejo = fig.find(["table", "pre"], recursive=False)
        if viejo is not None:
            viejo.replace_with(svg)
        else:
            fig.insert(0, svg)
        com.extract()
        n_ilus += 1

    # Insignias del tipo de solución en los encabezados del anexo.
    for h in cuerpo.find_all(["h2", "h3", "h4"]):
        for st in h.find_all("strong"):
            t = st.get_text().strip()
            m = re.match(r"^\((a|b|c)\)\s*(.*)$", t)
            if not m:
                continue
            clase = {"a": "oficial", "b": "openfing", "c": "propia"}[m.group(1)]
            if "libro" in t:
                clase = "libro"
            badge = cuerpo.new_tag("span", attrs={"class": f"tipo {clase}"})
            badge.string = t
            st.replace_with(badge)

    # Listas que siguen a un rótulo de índice: se marcan como índice.
    for nodo in cuerpo.find_all(["p", "h2"]):
        if re.match(r"^\s*Índice", nodo.get_text()):
            lista = nodo.find_next_sibling()
            if lista is not None and lista.name in ("ul", "ol"):
                nav = cuerpo.new_tag("nav", attrs={"class": "indice"})
                lista.wrap(nav)

    # Portada: el primer H1 es el título del módulo.
    titulo = cuerpo.find("h1")
    titulo_txt = titulo.get_text() if titulo else meta.get("titulo", "")
    if titulo:
        titulo.decompose()

    # Partes: cada H1 abre una sección que empieza en página nueva.
    salida = BeautifulSoup("", "html.parser")
    actual = salida.new_tag("section", attrs={"class": "parte", "id": "apertura"})
    secciones = [actual]
    omitir = False
    for nodo in list(cuerpo.contents):
        if getattr(nodo, "name", None) == "h1":
            omitir = bool(re.match(r"^\s*(ANEXO C|FALTANTES)", nodo.get_text(), re.I))
            actual = salida.new_tag("section", attrs={"class": "parte"})
            if not omitir:
                secciones.append(actual)
        if omitir:
            continue
        if getattr(nodo, "name", None) == "hr":
            continue
        actual.append(nodo)

    m = re.match(r"^\s*(\d+)\s*·\s*(.*)$", titulo_txt)
    numero, nombre = (m.group(1), m.group(2)) if m else ("", titulo_txt)
    portada = (
        '<div class="portada">\n'
        + arte_portada()
        + '  <div class="curso">Arquitectura de Computadoras · Facultad de Ingeniería, UdelaR</div>\n'
        f'  <div class="numero">{numero}</div>\n'
        f"  <h1>{nombre}</h1>\n"
        '  <p class="bajada">Material de estudio (Estilo v4, piloto): guía de aprendizaje, teoría '
        "desde cero, cómo resolver, ejercicios para hacer, cierre de repaso y anexos con "
        "soluciones, fuentes y auditoría.</p>\n"
        f'  <div class="datos">Estado: {meta.get("estado", "")} · Última revisión '
        f'{meta.get("ultima_revision", "")}</div>\n'
        "</div>\n"
    )
    html = (
        "<!doctype html>\n<html lang=\"es\">\n<head>\n  <meta charset=\"utf-8\">\n"
        f"  <title>{titulo_txt}</title>\n"
        '  <link rel="stylesheet" href="../../Herramientas/pdf/plantilla_libro.css">\n'
        "</head>\n<body>\n"
        + portada
        + "\n".join(str(s) for s in secciones)
        + "\n</body>\n</html>\n"
    )
    Path(html_path).write_text(html, encoding="utf-8")

    # Control: todo enlace interno apunta a un id existente. Los enlaces a la sección de
    # auditoría (que no se imprime) se quitan de los índices.
    doc = BeautifulSoup(html, "html.parser")
    ids_doc = {t["id"] for t in doc.find_all(id=True)}
    for a in doc.find_all("a", href=True):
        if a["href"].startswith("#") and a["href"][1:] not in ids_doc and re.match(
                r"^(anexo-c|faltantes|c\d)", a["href"][1:]):
            li = a.find_parent("li")
            (li or a).decompose()
    html = str(doc)
    Path(html_path).write_text(html, encoding="utf-8")
    ids = {t["id"] for t in doc.find_all(id=True)}
    rotos = sorted({a["href"][1:] for a in doc.find_all("a", href=True)
                    if a["href"].startswith("#") and a["href"][1:] not in ids})
    print(f"HTML generado: {html_path} · figuras: {n_fig} · ilustraciones: {n_ilus} · "
          f"enlaces rotos: {len(rotos)}")
    for r in rotos:
        print("  roto:", r)
    return len(rotos)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Uso: python3 md_a_html.py <entrada.md> <salida.html>")
    sys.exit(1 if convertir(sys.argv[1], sys.argv[2]) else 0)
