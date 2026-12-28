"""Genera las figuras SVG de las notas de jerarquía de memoria."""
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figuras")
os.makedirs(OUT, exist_ok=True)
TINTA, ACENTO, FONDO, OCRE, ROJO, GRIS, VERDE = "#143946", "#176875", "#f2f6f7", "#996b29", "#a63d2f", "#52636a", "#2e7d4f"
CLARO = "#dfe9ec"
FONT = "font-family='Noto Sans, DejaVu Sans, sans-serif'"
MONO = "font-family='DejaVu Sans Mono, monospace'"


class S:
    def __init__(self, w, h, dx=0):
        self.w, self.h, self.e, self.dx = w + dx, h, [], dx

    def rect(self, x, y, w, h, fill="#fff", stroke=TINTA, sw=1.4, rx=0, dash=None):
        d = f" stroke-dasharray='{dash}'" if dash else ""
        self.e.append(f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{rx}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}'{d}/>")

    def text(self, x, y, t, size=12, color=TINTA, anchor="middle", weight="normal", mono=False, italic=False):
        t = str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        st = " font-style='italic'" if italic else ""
        lines = t.split("\n")
        y0 = y - (len(lines) - 1) * size * 0.6
        for k, ln in enumerate(lines):
            self.e.append(f"<text x='{x}' y='{y0 + k * size * 1.2}' font-size='{size}' fill='{color}' text-anchor='{anchor}' "
                          f"font-weight='{weight}' {MONO if mono else FONT}{st} dominant-baseline='middle'>{ln}</text>")

    def line(self, x1, y1, x2, y2, color=TINTA, sw=1.4, arrow=False, dash=None):
        a = " marker-end='url(#fl)'" if arrow else ""
        d = f" stroke-dasharray='{dash}'" if dash else ""
        self.e.append(f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{color}' stroke-width='{sw}'{a}{d}/>")

    def poly(self, pts, fill="none", stroke=TINTA, sw=1.4, arrow=False, close=False):
        p = " ".join(f"{x},{y}" for x, y in pts)
        tag = "polygon" if close else "polyline"
        a = " marker-end='url(#fl)'" if arrow else ""
        self.e.append(f"<{tag} points='{p}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}'{a}/>")

    def circle(self, x, y, r, fill="#fff", stroke=TINTA, sw=1.4):
        self.e.append(f"<circle cx='{x}' cy='{y}' r='{r}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}'/>")

    def path(self, d, fill="none", stroke=TINTA, sw=1.4, arrow=False):
        a = " marker-end='url(#fl)'" if arrow else ""
        self.e.append(f"<path d='{d}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}'{a}/>")

    def bus(self, x1, y1, x2, y2, n, label_pos=0.5, color=TINTA, arrow=False):
        """Bus de n bits: línea gruesa con barrita y el ancho."""
        self.line(x1, y1, x2, y2, color, 2.6, arrow)
        mx, my = x1 + (x2 - x1) * label_pos, y1 + (y2 - y1) * label_pos
        if y1 == y2:
            self.line(mx - 4, my + 6, mx + 4, my - 6, color, 1.3)
            self.text(mx, my - 11, n, 10, color)
        else:
            self.line(mx - 6, my + 4, mx + 6, my - 4, color, 1.3)
            self.text(mx + 9, my, n, 10, color, "start")

    def save(self, name):
        head = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {self.w} {self.h}' width='{self.w}' height='{self.h}'>"
                "<defs><marker id='fl' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='7' markerHeight='7' orient='auto-start-reverse'>"
                f"<path d='M0,0 L10,5 L0,10 z' fill='{TINTA}'/></marker></defs>")
        with open(os.path.join(OUT, name), "w") as f:
            f.write(head + f"<g transform='translate({self.dx},0)'>" + "".join(self.e) + "</g></svg>")


# ------------------------------------------------------------------ jerarquía
def piramide():
    niveles = [("Registros", "≈1 ns", "100s de B", "compilador / programador"),
               ("Caché L1", "≈1 ns", "KB", "hardware"),
               ("Caché L2", "≈10 ns", "MB", "hardware"),
               ("Memoria principal (RAM)", "≈100 ns", "GB", "hardware / SO"),
               ("Memoria secundaria (disco)", "≈10 ms", "100s de GB", "sistema operativo"),
               ("Memoria terciaria (cinta)", "≈10 s", "TB", "")]
    s = S(720, 360)
    cx, top, alto = 250, 30, 50
    for i, (n, t, c, _) in enumerate(niveles):
        y = top + i * alto
        w1, w2 = 70 + i * 66, 70 + (i + 1) * 66
        fill = ["#c9dfe3", "#d6e7ea", "#dfecee", "#e9f1f2", "#f1f6f6", "#f7fafa"][i]
        s.poly([(cx - w1 / 2, y), (cx + w1 / 2, y), (cx + w2 / 2, y + alto), (cx - w2 / 2, y + alto)], fill, TINTA, 1.2, close=True)
        s.text(cx, y + alto / 2, n, 12, TINTA, weight="bold" if i < 3 else "normal")
        s.text(560, y + alto / 2, t, 12, ACENTO, "middle", "bold")
        s.text(650, y + alto / 2, c, 12, TINTA)
    s.text(560, 14, "tiempo de acceso", 11, GRIS, italic=True)
    s.text(650, 14, "tamaño", 11, GRIS, italic=True)
    s.line(20, top + 6 * alto, 20, top, ROJO, 2, arrow=True)
    s.text(30, top + 10, "más rápida\nmás cara por byte", 10, ROJO, "start")
    s.text(30, top + 6 * alto - 16, "más lenta, más\nbarata, más grande", 10, ROJO, "start")
    s.save("piramide.svg")


def entrelazado():
    s = S(720, 500)
    def panel(y0, titulo, ta, tr, bancos, n):
        s.text(10, y0, titulo, 12, ACENTO, "start", "bold")
        u = 30
        libre = [0] * bancos
        t_prev = -ta
        for k in range(n):
            b = k % bancos
            ini = max(t_prev + ta, libre[b])
            if ini > t_prev + ta:
                s.rect(120 + (t_prev + ta) * u, y0 + 16 + k * 26, (ini - t_prev - ta) * u, 20, "#fbe3df", ROJO, 1, dash="4 3")
                s.text(120 + (t_prev + ta + ini) / 2 * u, y0 + 26 + k * 26, "espera", 9, ROJO)
            x, y = 120 + ini * u, y0 + 16 + k * 26
            s.text(110, y + 10, f"Banco {b}", 11, TINTA, "end")
            s.rect(x, y, ta * u, 20, "#cfe3b8", TINTA, 1); s.text(x + ta * u / 2, y + 10, "TA", 10)
            s.rect(x + ta * u, y, tr * u, 20, "#bfe0ee", TINTA, 1); s.text(x + ta * u + tr * u / 2, y + 10, "TR", 10)
            libre[b] = ini + ta + tr
            t_prev = ini
        s.line(120, y0 + 22 + n * 26, 700, y0 + 22 + n * 26, GRIS, 1, arrow=True)
        s.text(700, y0 + 34 + n * 26, "tiempo", 10, GRIS, "end")
    panel(18, "a) 2 bancos, TR = TA: se lee una palabra cada TA (caso óptimo)", 1, 1, 2, 4)
    panel(170, "b) 2 bancos, TR = 3·TA: el banco todavía se está recuperando → espera", 1, 3, 2, 4)
    panel(322, "c) 4 bancos, TR = 3·TA: vuelve a leerse una palabra cada TA", 1, 3, 4, 5)
    s.save("entrelazado.svg")


def flujo():
    s = S(720, 430)
    def caja(x, y, w, h, t, fill="#fff"):
        s.rect(x - w / 2, y - h / 2, w, h, fill, TINTA, 1.3, rx=6)
        s.text(x, y, t, 11)
    def rombo(x, y, w, h, t):
        s.poly([(x, y - h / 2), (x + w / 2, y), (x, y + h / 2), (x - w / 2, y)], CLARO, TINTA, 1.3, close=True)
        s.text(x, y, t, 11, weight="bold")
    caja(140, 30, 230, 34, "La CPU pide leer la dirección D", CLARO)
    s.line(140, 47, 140, 70, arrow=True)
    caja(140, 90, 230, 36, "Se parte D en TAG | índice | byte")
    s.line(140, 108, 140, 128, arrow=True)
    rombo(140, 168, 230, 78, "¿Alguna línea del conjunto\nválida y con el mismo TAG?")
    s.line(140, 207, 140, 360, arrow=True); s.text(150, 225, "sí → HIT", 11, VERDE, "start", "bold")
    caja(140, 385, 240, 44, "Se entrega el byte/palabra\ndesde la caché (hit time)", "#e3f1e8")
    s.line(255, 168, 330, 168, arrow=True); s.text(292, 158, "no → MISS", 11, ROJO, "middle", "bold")
    rombo(450, 168, 230, 78, "¿Hay una línea libre\n(inválida) en el conjunto?")
    s.line(450, 207, 450, 240, arrow=True); s.text(460, 222, "no", 11, TINTA, "start")
    caja(450, 262, 250, 40, "El algoritmo de sustitución elige\nla víctima (en directa: única)")
    s.line(450, 282, 450, 300, arrow=True)
    caja(450, 322, 250, 40, "Write-back y dirty = 1:\nse escribe el bloque viejo en memoria", "#fbf0dd")
    s.line(565, 168, 660, 168); s.line(660, 168, 660, 360)
    s.text(668, 190, "sí", 11, TINTA, "start")
    s.line(450, 342, 450, 360, arrow=True)
    caja(530, 385, 300, 44, "Se trae el BLOQUE entero, se guarda TAG,\nválido = 1 (dirty = 0) y se entrega el dato", "#fbe3df")
    s.line(660, 360, 660, 363, arrow=True)
    s.save("flujo_lectura.svg")


def campos():
    s = S(720, 250)
    filas = [("Directa", [("TAG", 8, CLARO), ("LÍNEA", 14, "#d8ecd9"), ("BYTE", 2, "#fbe9cf")]),
             ("Totalmente asociativa", [("TAG", 22, CLARO), ("BYTE", 2, "#fbe9cf")]),
             ("Asociativa de 2 vías", [("TAG", 9, CLARO), ("CONJUNTO", 13, "#d8ecd9"), ("BYTE", 2, "#fbe9cf")])]
    u = 20
    s.text(10, 14, "Ejemplo de la Nota 19: dirección de 24 bits, caché de 64 KB, bloques de 4 bytes", 12, ACENTO, "start", "bold")
    for k, (nombre, cs) in enumerate(filas):
        y = 45 + k * 68
        s.text(10, y + 15, nombre, 12, TINTA, "start", "bold")
        x = 170
        bit = 23
        for (n, w, f) in cs:
            ww = max(w * u, 70)
            s.rect(x, y, ww, 30, f, TINTA, 1.2)
            s.text(x + ww / 2, y + 15, f"{n} ({w})", 11, TINTA, weight="bold")
            s.text(x + 3, y - 7, str(bit), 9, GRIS, "start")
            s.text(x + ww - 3, y - 7, str(bit - w + 1), 9, GRIS, "end")
            x += ww
            bit -= w
    s.save("campos.svg")


def hw_directa():
    s = S(720, 330)
    s.text(10, 14, "Correspondencia directa: un comparador", 12, ACENTO, "start", "bold")
    # dirección
    s.rect(40, 30, 150, 28, CLARO); s.text(115, 44, "TAG", 11, weight="bold")
    s.rect(190, 30, 150, 28, "#d8ecd9"); s.text(265, 44, "LÍNEA", 11, weight="bold")
    s.rect(340, 30, 70, 28, "#fbe9cf"); s.text(375, 44, "BYTE", 11, weight="bold")
    # memoria de tags y datos
    x0, y0 = 220, 90
    s.text(x0 + 15, y0 - 10, "V", 10, GRIS); s.text(x0 + 75, y0 - 10, "tags", 10, GRIS); s.text(x0 + 245, y0 - 10, "datos (una línea = un bloque)", 10, GRIS)
    for k in range(7):
        y = y0 + k * 24
        fill = "#fff6d9" if k == 3 else "#fff"
        s.rect(x0, y, 30, 24, fill, TINTA, 1); s.rect(x0 + 30, y, 90, 24, fill, TINTA, 1); s.rect(x0 + 120, y, 250, 24, fill, TINTA, 1)
    s.text(x0 + 15, y0 + 3 * 24 + 12, "1", 11, mono=True); s.text(x0 + 75, y0 + 3 * 24 + 12, "tag guardado", 10)
    s.text(x0 + 245, y0 + 3 * 24 + 12, "B0 B1 B2 B3 …", 10, mono=True)
    s.line(265, 58, 265, 70); s.line(265, 70, 200, 70); s.line(200, 70, 200, y0 + 3 * 24 + 12)
    s.line(200, y0 + 3 * 24 + 12, x0, y0 + 3 * 24 + 12, arrow=True)
    s.text(196, y0 + 40, "elige\nla fila", 10, GRIS, "end")
    # comparador
    s.circle(115, 280, 22, CLARO); s.text(115, 280, "=", 16, weight="bold")
    s.line(115, 58, 115, 258, arrow=True)
    s.line(x0 + 75, y0 + 168, x0 + 75, 280); s.line(x0 + 75, 280, 137, 280, arrow=True)
    s.rect(30, 310 - 4, 60, 22, "#e3f1e8", VERDE); s.text(60, 317 - 4, "HIT", 11, VERDE, weight="bold")
    s.line(100, 296, 80, 306, VERDE, arrow=True)
    s.text(150, 310, "hit = V · (tag guardado = TAG)", 11, TINTA, "start", mono=True)
    s.line(375, 58, 375, 75); s.line(375, 75, 600, 75); s.line(600, 75, 600, y0 - 2, arrow=True)
    s.text(610, 80, "BYTE elige el byte\ndentro de la línea", 10, GRIS, "start")
    s.save("hw_directa.svg")


def hw_vias():
    s = S(720, 330)
    s.text(10, 14, "Asociativa de 2 vías: dos cachés directas en paralelo, dos comparadores", 12, ACENTO, "start", "bold")
    s.rect(40, 30, 150, 28, CLARO); s.text(115, 44, "TAG", 11, weight="bold")
    s.rect(190, 30, 150, 28, "#d8ecd9"); s.text(265, 44, "CONJUNTO", 11, weight="bold")
    s.rect(340, 30, 70, 28, "#fbe9cf"); s.text(375, 44, "BYTE", 11, weight="bold")
    for v, x0 in enumerate((230, 480)):
        s.text(x0 + 95, 82, f"vía {v}", 11, ACENTO, weight="bold")
        for k in range(6):
            y = 95 + k * 22
            fill = "#fff6d9" if k == 2 else "#fff"
            s.rect(x0, y, 26, 22, fill, TINTA, 1); s.rect(x0 + 26, y, 70, 22, fill, TINTA, 1); s.rect(x0 + 96, y, 110, 22, fill, TINTA, 1)
        s.text(x0 + 13, 95 + 2 * 22 + 11, "V", 10); s.text(x0 + 61, 95 + 2 * 22 + 11, "tag", 10); s.text(x0 + 151, 95 + 2 * 22 + 11, "bloque", 10)
        s.circle(x0 + 61, 268, 18, CLARO); s.text(x0 + 61, 268, "=", 15, weight="bold")
        s.line(x0 + 61, 95 + 6 * 22, x0 + 61, 250, arrow=True)
    s.line(265, 58, 265, 70); s.line(265, 70, 215, 70); s.line(215, 70, 215, 150); s.line(215, 150, 230, 150, arrow=True)
    s.line(215, 70, 470, 70); s.line(470, 70, 470, 150); s.line(470, 150, 480, 150, arrow=True)
    s.text(205, 120, "el mismo\nconjunto en\nlas dos vías", 9, GRIS, "end")
    s.line(115, 58, 115, 300); s.line(115, 300, 291, 300); s.line(291, 300, 291, 286, arrow=True)
    s.line(115, 300, 541, 300); s.line(541, 300, 541, 286, arrow=True)
    s.rect(610, 250, 70, 34, "#e3f1e8", VERDE, 1.3, rx=4); s.text(645, 267, "OR → HIT", 10, VERDE, weight="bold")
    s.line(309, 268, 330, 268); s.line(330, 268, 330, 240); s.line(330, 240, 645, 240); s.line(645, 240, 645, 250, arrow=True)
    s.line(559, 268, 610, 268, arrow=True)
    s.text(20, 322, "N vías = N comparaciones simultáneas. N = 1: directa. N = cantidad de líneas: totalmente asociativa.", 11, TINTA, "start")
    s.save("hw_vias.svg")


def hw_ta():
    s = S(720, 250)
    s.text(10, 14, "Totalmente asociativa: memoria asociativa, un comparador por línea", 12, ACENTO, "start", "bold")
    s.rect(40, 30, 300, 28, CLARO); s.text(190, 44, "TAG", 11, weight="bold")
    s.rect(340, 30, 70, 28, "#fbe9cf"); s.text(375, 44, "BYTE", 11, weight="bold")
    for k in range(6):
        y = 80 + k * 26
        s.rect(260, y, 26, 26, "#fff", TINTA, 1); s.rect(286, y, 90, 26, "#fff", TINTA, 1); s.rect(376, y, 150, 26, "#fff", TINTA, 1)
        s.circle(200, y + 13, 11, CLARO); s.text(200, y + 13, "=", 12, weight="bold")
        s.line(260, y + 13, 212, y + 13, arrow=True)
        s.line(150, y + 13, 188, y + 13, arrow=True)
    s.line(150, 58, 150, 80 + 5 * 26 + 13)
    s.text(320, 70, "tags", 10, GRIS); s.text(450, 70, "bloques", 10, GRIS)
    s.text(560, 120, "El TAG se compara\nal mismo tiempo con\nTODOS los tags guardados.\nSi alguno coincide (y la\nlínea es válida): HIT.", 10, TINTA, "start")
    s.text(560, 200, "Muchos comparadores →\ncaro: solo cachés chicas.", 10, ROJO, "start")
    s.save("hw_ta.svg")


def mapeo():
    s = S(720, 300)
    s.text(10, 14, "Directa: la memoria se ve como regiones del tamaño de la caché", 12, ACENTO, "start", "bold")
    # caché
    s.text(80, 40, "caché (m líneas)", 11, TINTA, weight="bold")
    for k in range(4):
        s.rect(40, 55 + k * 28, 80, 28, "#fff6d9" if k == 1 else "#fff", TINTA, 1)
        s.text(80, 69 + k * 28, f"línea {k}" if k < 3 else "…", 10)
    # memoria en regiones
    for r in range(3):
        x = 250 + r * 150
        s.text(x + 55, 40, f"región {r}", 11, TINTA, weight="bold")
        for k in range(4):
            lab = ["bloque 0", "bloque 1", "bloque 2", "…"][k] if r == 0 else (f"bloque {r if r > 1 else ''}m" + ("" if k == 0 else f"+{k}") if k < 3 else "…")
            s.rect(x, 55 + k * 28, 110, 28, "#fff6d9" if k == 1 else "#fff", TINTA, 1)
            s.text(x + 55, 69 + k * 28, lab, 10)
        s.path(f"M{x},{55 + 28 + 14} C{x - 60},{220 + r * 15} {200},{230 + r * 15} 120,{55 + 28 + 14}", "none", ROJO, 1.2, arrow=True)
    s.text(360, 270, "bloques 1, m+1, 2m+1, … compiten por la línea 1 (línea = bloque mod m, TAG = bloque div m)", 11, ROJO)
    s.save("mapeo_directa.svg")


def coherencia():
    s = S(720, 260)
    s.rect(30, 30, 120, 44, CLARO, TINTA, 1.4, 6); s.text(90, 52, "CPU", 13, weight="bold")
    s.rect(30, 110, 120, 44, "#fff6d9", TINTA, 1.4, 6); s.text(90, 132, "caché\n(copia de X)", 11)
    s.line(90, 74, 90, 110)
    s.line(20, 200, 700, 200, TINTA, 3)
    s.text(690, 190, "bus de memoria", 10, GRIS, "end")
    s.line(90, 154, 90, 200)
    s.rect(300, 110, 130, 44, "#fff", TINTA, 1.4, 6); s.text(365, 132, "memoria principal\n(original de X)", 11)
    s.line(365, 154, 365, 200)
    s.rect(540, 110, 130, 44, "#fbe3df", TINTA, 1.4, 6); s.text(605, 132, "controlador DMA\n(u otra CPU)", 11)
    s.line(605, 154, 605, 200)
    s.path("M560,215 C500,245 430,245 380,212", "none", ROJO, 1.6, arrow=True)
    s.text(480, 252, "escribe X en memoria", 10, ROJO)
    s.path("M110,212 C150,240 260,240 330,212", "none", VERDE, 1.4, arrow=False, )
    s.text(205, 250, "bus snooping: la caché mira el bus", 10, VERDE)
    s.text(200, 60, "Si la CPU sigue leyendo X de su caché,\nlee un valor viejo: problema de coherencia.\nSolución: invalidar la línea (V = 0).", 11, TINTA, "start")
    s.save("coherencia.svg")


def dos_niveles():
    s = S(720, 170)
    cajas = [("CPU", 40), ("L1\n1 KB, 16 líneas de 64 B\ntotalmente asociativa", 180), ("L2\n32 KB, 128 líneas de 256 B\n4 vías", 400), ("RAM", 620)]
    for t, x in cajas:
        w = 90 if t in ("CPU", "RAM") else 170
        s.rect(x - (0 if t in ("CPU", "RAM") else 40), 40, w, 64, CLARO if t in ("CPU", "RAM") else "#fff6d9", TINTA, 1.4, 6)
        s.text(x - (0 if t in ("CPU", "RAM") else 40) + w / 2, 72, t, 10.5, weight="bold" if t in ("CPU", "RAM") else "normal")
    tr = [(130, 140, "2 B · 1 ciclo\n(hit en L1)"), (310, 360, "64 B · 32 ciclos\n(miss L1, hit L2)"), (530, 620, "256 B · 128 ciclos\n(miss en L2)")]
    for x1, x2, t in tr:
        s.line(x1, 72, x2, 72, TINTA, 2.4)
        s.text((x1 + x2) / 2, 130, t, 10, ACENTO)
    s.text(360, 18, "Práctico 11 Ej. 6: buses de 16 bits entre todos los niveles; cada nivel pide BLOQUES del suyo", 11, ACENTO, weight="bold")
    s.save("dos_niveles.svg")


if __name__ == "__main__":
    for f in (piramide, entrelazado, flujo, campos, hw_directa, hw_vias, hw_ta, mapeo, coherencia, dos_niveles):
        f()
    print("figuras listas")
