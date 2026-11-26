# Ilustraciones SVG para el PDF de estudio (piloto v4).
#
# Cada ilustración dibuja un visual que el .md ya declara, con los mismos datos y la misma
# fuente: no agrega contenido. Los valores se calculan acá (no se escriben a mano), así el
# dibujo no puede contradecir la cuenta. En el .md se pide con un comentario dentro del
# bloque del visual:   <!-- ilustracion: nombre arg1 arg2 -->
# md_a_html.py reemplaza el contenido del visual (tabla o bloque de texto) por el SVG.
from fractions import Fraction as F
from html import escape

AZUL, AZUL_OSC, CELESTE = "#1f5fa8", "#163f73", "#3a9bd9"
VERDE, AMBAR, ROJO, VIOLETA = "#2e7d4f", "#a8650d", "#b3261e", "#6c45a0"
CLARO, LINEA, TINTA, SUAVE = "#e8f0fa", "#c9d3e0", "#1b2333", "#5d6879"
GRUPOS = ["#e8f0fa", "#e9f5ee", "#fcf3e3", "#f1ebf8", "#fcecea", "#e6f4f8"]
BORDES = [AZUL, VERDE, AMBAR, VIOLETA, ROJO, "#1d7f99"]
D = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
SANS = "Inter, Segoe UI, Arial, sans-serif"
MONO = "JetBrains Mono, Cascadia Mono, Consolas, monospace"


def _svg(w, h, cuerpo):
    return (f'<svg class="ilustracion" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'width="{w}" height="{h}" font-family="{SANS}">{cuerpo}</svg>')


def _t(x, y, s, size=13, fill=TINTA, weight=400, anchor="middle", font=SANS, italic=False):
    st = ' font-style="italic"' if italic else ""
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
            f'text-anchor="{anchor}" font-family="{font}"{st}>{escape(str(s))}</text>')


def _tb(x, y, antes, base, despues="", size=14, fill=AZUL_OSC, weight=700):
    """Texto con la base como subíndice real (tspan) en vez de caracteres ₍₎."""
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
            f'text-anchor="middle" font-family="{SANS}">{escape(antes)}'
            f'<tspan font-size="{size * 0.7:.1f}" dy="{size * 0.3:.1f}">{base}</tspan>'
            f'<tspan dy="{-size * 0.3:.1f}">{escape(despues)}</tspan></text>')


def _caja(x, y, w, h, fill=CLARO, stroke=AZUL, r=6, sw=1.5):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}"/>')


def _flecha(x1, y1, x2, y2, color=SUAVE, sw=1.5):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{sw}" '
            f'marker-end="url(#punta)"/>')


def _defs(color=SUAVE):
    return ('<defs><marker id="punta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
            f'markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" '
            f'fill="{color}"/></marker></defs>')


def _frac_txt(x):
    x = F(x)
    if x.denominator == 1:
        return str(x.numerator)
    return f"{x.numerator}/{x.denominator}"


def pesos(numeral, base):
    """Pesos posicionales: cada dígito sobre su potencia de la base y su valor."""
    numeral = numeral.replace(".", ",")
    ent, _, fr = numeral.partition(",")
    digitos = list(ent) + list(fr)
    exps = list(range(len(ent) - 1, -1, -1)) + [-(i + 1) for i in range(len(fr))]
    w_c, gap = 64, 10
    ancho = len(digitos) * (w_c + gap) + (18 if fr else 0) + 80
    partes = [_defs()]
    x = 60
    total = F(0)
    for i, (d, e) in enumerate(zip(digitos, exps)):
        if fr and i == len(ent):
            partes.append(_t(x + 2, 66, ",", 30, AZUL_OSC, 700))
            x += 18
        v = D.index(d.upper())
        peso = F(base) ** e
        total += v * peso
        activo = v != 0
        partes.append(_caja(x, 40, w_c, 46, CLARO if activo else "#f5f7fa",
                            AZUL if activo else LINEA))
        partes.append(_t(x + w_c / 2, 72, d, 24, AZUL_OSC if activo else "#9aa5b5", 700, font=MONO))
        partes.append(_t(x + w_c / 2, 28, f"{base}{_sup(e)}", 13, SUAVE))
        partes.append(_t(x + w_c / 2, 108, _frac_txt(peso), 13, TINTA, 600))
        partes.append(_t(x + w_c / 2, 128, _frac_txt(v * peso) if activo else "0", 12,
                         VERDE if activo else "#9aa5b5", 600))
        x += w_c + gap
    partes.append(_t(10, 108, "peso", 10, SUAVE, anchor="start"))
    partes.append(_t(10, 128, "aporta", 10, SUAVE, anchor="start"))
    total_txt = str(float(total)).replace(".", ",") if total.denominator != 1 else str(total)
    partes.append(_tb(ancho / 2, 160, numeral, base, f" = suma de los aportes = {total_txt}"))
    return _svg(ancho, 175, "".join(partes))


def _sup(e):
    return "".join("⁻⁰¹²³⁴⁵⁶⁷⁸⁹"["-0123456789".index(c)] for c in str(e))


def divisiones(n, base):
    """Escalera de divisiones sucesivas con los restos leídos de abajo hacia arriba."""
    filas = []
    q = n
    while True:
        q2, r = divmod(q, base)
        filas.append((q, q2, r))
        if q2 == 0:
            break
        q = q2
    alto_f = 34
    h = 60 + alto_f * len(filas) + 40
    w = 520
    p = [_defs(ROJO)]
    p.append(_t(20, 26, "dividendo", 11, SUAVE, anchor="start"))
    p.append(_t(150, 26, f"÷ {base}", 11, SUAVE))
    p.append(_t(240, 26, "cociente", 11, SUAVE))
    p.append(_t(330, 26, "resto = dígito", 11, SUAVE))
    for i, (a, c, r) in enumerate(filas):
        y = 50 + i * alto_f
        p.append(_caja(14, y - 20, 300, 28, "#f7f9fc" if i % 2 else "#ffffff", LINEA, 4, 1))
        p.append(_t(30, y, a, 15, TINTA, 600, anchor="start", font=MONO))
        p.append(_t(150, y, f"= {base}·{c} +", 13, SUAVE, font=MONO))
        p.append(_t(240, y, c, 15, TINTA, 600, font=MONO))
        p.append(_caja(306, y - 22, 48, 32, "#fcecea", ROJO, 6))
        p.append(_t(330, y, D[r], 17, ROJO, 700, font=MONO))
        p.append(_t(372, y, f"a{_sub(i)}", 12, SUAVE, anchor="start"))
    y0 = 50 + (len(filas) - 1) * alto_f
    p.append(f'<path d="M 410 {y0} C 450 {y0}, 450 40, 410 36" fill="none" stroke="{ROJO}" '
             f'stroke-width="2" marker-end="url(#punta)"/>')
    p.append(_t(458, (y0 + 36) / 2, "leer", 11, ROJO, 700, anchor="start"))
    p.append(_t(458, (y0 + 36) / 2 + 14, "hacia arriba", 11, ROJO, 700, anchor="start"))
    resultado = "".join(D[r] for _, _, r in reversed(filas))
    p.append(_tb(w / 2, h - 14, f"{n} = {resultado}", base, "", 16))
    return _svg(w, h, "".join(p))


def _sub(i):
    return "".join("₀₁₂₃₄₅₆₇₈₉"[int(c)] for c in str(i))


def multiplicaciones(frac_txt, base, pasos):
    """Multiplicaciones sucesivas: la parte entera de cada producto es el dígito siguiente."""
    r = F(frac_txt.replace(",", "."))
    filas = []
    for _ in range(pasos):
        prod = r * base
        d = int(prod)
        filas.append((r, prod, d, prod - d))
        r = prod - d
        if r == 0:
            break
    alto_f = 32
    h = 50 + alto_f * len(filas) + 44
    w = 560
    p = [_defs(VERDE)]
    p.append(_t(70, 24, "residuo", 11, SUAVE))
    p.append(_t(210, 24, f"× {base}", 11, SUAVE))
    p.append(_t(330, 24, "dígito", 11, SUAVE))
    p.append(_t(440, 24, "residuo que sigue", 11, SUAVE))

    def dec(x):
        s = f"{float(x):.10f}".rstrip("0")
        s = s + "0" if s.endswith(".") else s
        return s.replace(".", ",")

    for i, (a, prod, d, sig) in enumerate(filas):
        y = 48 + i * alto_f
        p.append(_t(70, y, dec(a), 14, TINTA, 600, font=MONO))
        p.append(_t(210, y, dec(prod), 14, SUAVE, font=MONO))
        p.append(_caja(306, y - 21, 48, 30, "#e9f5ee", VERDE, 6))
        p.append(_t(330, y, D[d], 17, VERDE, 700, font=MONO))
        p.append(_t(440, y, dec(sig), 14, TINTA, font=MONO))
    y1 = 48 + (len(filas) - 1) * alto_f
    p.append(f'<line x1="372" y1="30" x2="372" y2="{y1}" stroke="{VERDE}" stroke-width="2" '
             f'marker-end="url(#punta)"/>')
    digs = "".join(D[d] for _, _, d, _ in filas)
    fin = "" if filas[-1][3] == 0 else "…"
    p.append(_tb(w / 2, h - 14, f"{frac_txt} = 0,{digs}{fin}", base,
                 "   (los dígitos se leen de arriba hacia abajo)"))
    return _svg(w, h, "".join(p))


def agrupacion(binario, k):
    """Agrupación de a k bits desde la coma, con el dígito de base 2^k debajo de cada grupo."""
    binario = binario.replace(".", ",")
    ent, _, fr = binario.partition(",")
    ent = ent.zfill(-(-len(ent) // k) * k)
    fr = fr.ljust(-(-len(fr) // k) * k, "0") if fr else ""
    ge = [ent[i:i + k] for i in range(0, len(ent), k)]
    gf = [fr[i:i + k] for i in range(0, len(fr), k)]
    cw = 15
    gw = k * cw + 16
    gap = 10
    w = (len(ge) + len(gf)) * (gw + gap) + (26 if gf else 0) + 40
    h = 150
    p = [_defs(SUAVE)]
    x = 20
    salida = []
    for j, g in enumerate(ge + gf):
        if gf and j == len(ge):
            p.append(_t(x + 6, 46, ",", 26, AZUL_OSC, 700))
            x += 26
        c = j % len(GRUPOS)
        p.append(_caja(x, 20, gw, 36, GRUPOS[c], BORDES[c], 6))
        p.append(_t(x + gw / 2, 44, g, 15, TINTA, 600, font=MONO))
        dig = D[int(g, 2)]
        salida.append(dig)
        p.append(_flecha(x + gw / 2, 60, x + gw / 2, 86, BORDES[c]))
        p.append(_caja(x + gw / 2 - 18, 90, 36, 34, "#ffffff", BORDES[c], 6, 2))
        p.append(_t(x + gw / 2, 113, dig, 18, BORDES[c], 700, font=MONO))
        x += gw + gap
    res = "".join(salida[:len(ge)]).lstrip("0") or "0"
    if gf:
        res += "," + "".join(salida[len(ge):])
    p.append(_tb(w / 2, 144, f"grupos de {k} bits desde la coma  →  {res}", 2 ** k, "", 13))
    return _svg(w, h, "".join(p))


def suma_columnas(a, b, base):
    """Suma en columnas con la fila de acarreos (algoritmo de la escuela en base b)."""
    n = max(len(a), len(b))
    a, b = a.zfill(n), b.zfill(n)
    carry, acarreos, res = 0, [], ""
    for i in range(n - 1, -1, -1):
        s = D.index(a[i]) + D.index(b[i]) + carry
        res = D[s % base] + res
        carry = s // base
        acarreos.insert(0, carry)
    if carry:
        res = D[carry] + res
    cw = 22
    w = (n + 1) * cw + 120
    h = 150
    x0 = 90
    p = []
    p.append(_t(10, 26, "acarreo", 11, ROJO, 600, anchor="start"))
    for i, c in enumerate(acarreos):
        if c:
            p.append(_t(x0 + (i) * cw + cw / 2, 26, c, 13, ROJO, 700, font=MONO))
    for fila, (txt, y) in enumerate(((a, 56), (b, 84))):
        for i, d in enumerate(txt):
            p.append(_t(x0 + (i + 1) * cw + cw / 2, y, d, 16, TINTA, 600, font=MONO))
    p.append(_t(x0 + 8, 84, "+", 16, SUAVE, 700, font=MONO))
    p.append(f'<line x1="{x0}" y1="96" x2="{x0 + (n + 1) * cw + 4}" y2="96" stroke="{TINTA}" '
             'stroke-width="1.5"/>')
    off = (n + 1) - len(res)
    for i, d in enumerate(res):
        col = ROJO if (len(res) > n and i == 0) else AZUL_OSC
        p.append(_t(x0 + (off + i) * cw + cw / 2, 124, d, 16, col, 700, font=MONO))
    p.append(_t(w / 2, 146, f"base {base}: se lleva 1 cuando la columna llega a {base}", 11,
                SUAVE, italic=True))
    return _svg(w, h, "".join(p))


GENERADORES = {
    "pesos": lambda numeral, base: pesos(numeral, int(base)),
    "divisiones": lambda n, base: divisiones(int(n), int(base)),
    "multiplicaciones": lambda f, base, pasos: multiplicaciones(f, int(base), int(pasos)),
    "agrupacion": lambda binario, k: agrupacion(binario, int(k)),
    "suma": lambda a, b, base: suma_columnas(a, b, int(base)),
}


def generar(spec):
    nombre, *args = spec.split()
    return GENERADORES[nombre](*args)
