"""Genera las figuras SVG de la guía 8086 · C · ROM."""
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


# ------------------------------------------------------------------ 8086
def registros():
    s = S(720, 330)
    s.text(10, 16, "Registros de datos (16 bits, se parten en alto H y bajo L)", 13, ACENTO, "start", "bold")
    gen = [("AX", "Acumulador", "MUL, DIV, IN, OUT, CBW"), ("BX", "Base", "puntero a memoria: [BX]"),
           ("CX", "Contador", "CL = cantidad en SHL/SHR/ROL…"), ("DX", "Datos", "parte alta en MUL/DIV, puerto en IN/OUT")]
    for i, (r, n, u) in enumerate(gen):
        y = 32 + i * 30
        s.rect(10, y, 90, 24, CLARO); s.text(55, y + 12, r[0] + "H", 12, TINTA, mono=True, weight="bold")
        s.rect(100, y, 90, 24, "#fff"); s.text(145, y + 12, r[0] + "L", 12, TINTA, mono=True, weight="bold")
        s.text(198, y + 12, f"{r} · {n}", 12, TINTA, "start", "bold")
        s.text(345, y + 12, u, 11, GRIS, "start")
    s.text(55, 158, "bits 15…8", 9, GRIS); s.text(145, 158, "bits 7…0", 9, GRIS)
    s.text(10, 182, "Punteros e índices (16 bits)", 13, ACENTO, "start", "bold")
    pi = [("SI", "Source Index: índice en [SI], [BX+SI]"), ("DI", "Destination Index: índice en [DI], [BX+DI]"),
          ("BP", "Base Pointer: marco en el stack ([BP] usa SS)"), ("SP", "Stack Pointer: tope del stack (SS:SP)")]
    for i, (r, u) in enumerate(pi):
        y = 196 + i * 30
        s.rect(10, y, 180, 24, "#fff"); s.text(100, y + 12, r, 12, TINTA, mono=True, weight="bold")
        s.text(198, y + 12, u, 11, GRIS, "start")
    s.text(520, 182, "Segmento (16 bits)", 13, ACENTO, "start", "bold")
    for i, (r, u) in enumerate([("CS", "código"), ("DS", "datos"), ("SS", "stack"), ("ES", "extra")]):
        y = 196 + i * 30
        s.rect(520, y, 70, 24, "#fde9c8", OCRE); s.text(555, y + 12, r, 12, TINTA, mono=True, weight="bold")
        s.text(598, y + 12, u, 11, GRIS, "start")
    s.text(10, 322, "Parcialmente visibles: IP (Instruction Pointer, con CS da la próxima instrucción) y FLAGS (banderas).", 11, TINTA, "start")
    s.save("registros.svg")


def flags():
    s = S(700, 150)
    names = {11: "OF", 10: "DF", 9: "IF", 8: "TF", 7: "SF", 6: "ZF", 4: "AF", 2: "PF", 0: "CF"}
    cw = 40
    for b in range(15, -1, -1):
        x = 20 + (15 - b) * cw
        n = names.get(b)
        fill = "#fde9c8" if b in (9, 8, 10) else (CLARO if n else "#eeeeee")
        s.rect(x, 40, cw, 34, fill, TINTA if n else "#bbbbbb")
        s.text(x + cw / 2, 57, n or "–", 12, TINTA if n else "#aaaaaa", mono=True, weight="bold" if n else "normal")
        s.text(x + cw / 2, 28, b, 10, GRIS)
    s.rect(20, 100, 14, 14, CLARO); s.text(40, 107, "estado: los escribe la ALU según el resultado", 11, TINTA, "start")
    s.rect(360, 100, 14, 14, "#fde9c8"); s.text(380, 107, "control: los cambia el programa o la CPU", 11, TINTA, "start")
    s.text(20, 134, "DF (dirección) no aparece en la cartilla del curso: es para instrucciones de cadenas.", 10, GRIS, "start")
    s.save("flags.svg")


def segmentacion():
    s = S(700, 210)
    s.text(350, 14, "Dirección física (20 bits) = segmento × 16 + desplazamiento", 13, ACENTO, "middle", "bold")
    rows = [("segmento × 16", "3 0 0 0 0", "DS = 0x3000, se le agrega un 0 a la derecha"),
            ("+ desplazamiento", "  1 0 0 2", "el valor entre corchetes: [0x1002]"),
            ("= física", "3 1 0 0 2", "0x31002 (20 bits = 5 cifras hex)")]
    for i, (a, b, c) in enumerate(rows):
        y = 40 + i * 30
        s.text(150, y, a, 12, TINTA, "end", "bold")
        s.text(220, y, b, 15, ROJO if i == 2 else TINTA, "middle", mono=True, weight="bold")
        s.text(300, y, c, 11, GRIS, "start")
    s.line(165, 87, 275, 87)
    # bandas
    y0 = 140
    s.rect(20, y0, 660, 22, "#fff")
    s.text(20, y0 + 36, "0x00000", 10, GRIS, "start", mono=True); s.text(680, y0 + 36, "0xFFFFF", 10, GRIS, "end", mono=True)
    for i, (x, lab, col) in enumerate([(120, "DS = 0x3000 → 0x30000 … 0x3FFFF", ACENTO), (190, "ES = 0x3100 → 0x31000 … 0x40FFF", OCRE)]):
        s.rect(x, y0 - 2 + i * 0, 220, 26, "none", col, 2.2, dash="5,3" if i else None)
        s.text(x + (0 if i else 0), y0 - 12 - i * 0 if i == 0 else y0 + 52, lab, 10.5, col, "start")
    s.save("segmentacion.svg")


def endian():
    s = S(640, 150)
    s.text(10, 14, "MOV ES:[0x1000], AX   con AX = 0x1234", 12, TINTA, "start", mono=True, weight="bold")
    s.text(70, 38, "AH (alto)", 10, GRIS); s.text(150, 38, "AL (bajo)", 10, GRIS)
    s.rect(30, 50, 80, 30, CLARO); s.text(70, 65, "12", 14, TINTA, mono=True, weight="bold")
    s.rect(110, 50, 80, 30, "#fde9c8", OCRE); s.text(150, 65, "34", 14, TINTA, mono=True, weight="bold")
    for i, (dir_, v, c) in enumerate([("ES:0x1000", "34", "#fde9c8"), ("ES:0x1001", "12", CLARO)]):
        y = 50 + i * 34
        s.rect(370, y, 70, 30, c); s.text(405, y + 15, v, 14, TINTA, mono=True, weight="bold")
        s.text(362, y + 15, dir_, 11, TINTA, "end", mono=True)
    s.line(190, 65, 290, 65, TINTA, 1.4, True)
    s.poly([(70, 80), (70, 99), (275, 99)], arrow=True)
    s.text(450, 65, "← byte menos significativo", 10, GRIS, "start")
    s.text(450, 99, "← byte más significativo", 10, GRIS, "start")
    s.text(10, 135, "Little endian: en la dirección menor va el byte menos significativo.", 11, ACENTO, "start", "bold")
    s.save("endian.svg")


def stack(name, cols, h=None, w_col=170, top_addr=None):
    """cols: lista de (titulo, celdas[(dir, contenido, color)], marcas{indice: 'SP'|'BP'|'SP=BP'})"""
    n = max(len(c[1]) for c in cols)
    bw = w_col - 80
    W = 20 + len(cols) * (w_col + 20)
    H = h or 70 + n * 28 + 30
    s = S(W, H)
    for k, (tit, celdas, marcas) in enumerate(cols):
        x = 60 + k * (w_col + 20)
        s.text(x + bw / 2 + 10, 16, tit, 11, ACENTO, "middle", "bold")
        for i, (d, c, col) in enumerate(celdas):
            y = 34 + i * 28
            s.rect(x, y, bw, 26, col or "#fff")
            s.text(x + bw / 2, y + 13, c, 10.5, TINTA, mono=True)
            if d is not None:
                s.text(x - 4, y + 13, d, 9, GRIS, "end", mono=True)
            if i in marcas:
                s.line(x + bw + 26, y + 13, x + bw + 3, y + 13, ROJO, 1.6, True)
                s.text(x + bw + 29, y + 13, marcas[i], 10, ROJO, "start", "bold", mono=True)
    yb = 34 + n * 28 + 14
    s.text(10, yb, "Direcciones menores arriba. El stack crece hacia arriba (hacia direcciones menores). Cada celda = 2 bytes.", 9.5, GRIS, "start")
    s.save(name)


def figuras_stack():
    V = None
    L = "#fff"; P = CLARO; R = "#fde9c8"; B = "#e3f1e7"
    stack("stack_push.svg", [
        ("Al inicio: SP = 0x0100", [("00FA", "", L), ("00FC", "", L), ("00FE", "", L), ("0100", "(dato viejo)", P)], {3: "SP"}),
        ("PUSH AX  (AX = 0x1111)", [("00FA", "", L), ("00FC", "", L), ("00FE", "1111", R), ("0100", "(dato viejo)", P)], {2: "SP"}),
        ("PUSH BX  (BX = 0x2222)", [("00FA", "", L), ("00FC", "2222", R), ("00FE", "1111", R), ("0100", "(dato viejo)", P)], {1: "SP"}),
        ("POP CX  → CX = 0x2222", [("00FA", "", L), ("00FC", "2222 (basura)", "#f3f3f3"), ("00FE", "1111", R), ("0100", "(dato viejo)", P)], {2: "SP"}),
    ], w_col=195)
    stack("stack_call.svg", [
        ("CALL NEAR rutina", [(V, "…", L), (V, "IP de retorno", R), (V, "(llamador)", P)], {1: "SP"}),
        ("CALL FAR rutina", [(V, "IP de retorno", R), (V, "CS de retorno", R), (V, "(llamador)", P)], {0: "SP"}),
        ("INT n / interrupción", [(V, "IP", R), (V, "CS", R), (V, "FLAGS", R), (V, "(interrumpido)", P)], {0: "SP"}),
    ], w_col=190)
    stack("stack_marco.svg", [
        ("Llamador: PUSH p1, PUSH p2, CALL NEAR f", [(V, "", L), (V, "IP de retorno", R), (V, "p2 (último push)", B), (V, "p1", B), (V, "(llamador)", P)], {1: "SP"}),
        ("f: PUSH BP ; MOV BP, SP", [("[BP]", "BP del llamador", "#e6e0f5"), ("[BP+2]", "IP de retorno", R), ("[BP+4]", "p2", B), ("[BP+6]", "p1", B), (V, "(llamador)", P)], {0: "SP=BP"}),
        ("f: PUSH AX ; PUSH CX (contexto)", [("[BP-4]", "CX", "#f3f3f3"), ("[BP-2]", "AX", "#f3f3f3"), ("[BP]", "BP del llamador", "#e6e0f5"), ("[BP+2]", "IP de retorno", R), ("[BP+4]", "p2", B), ("[BP+6]", "p1", B)], {0: "SP", 2: "BP"}),
    ], w_col=230)
    stack("stack_marco_far.svg", [
        ("PROC FAR: PUSH BP ; MOV BP, SP", [("[BP]", "BP del llamador", "#e6e0f5"), ("[BP+2]", "IP de retorno", R), ("[BP+4]", "CS de retorno", R), ("[BP+6]", "último parámetro", B), ("[BP+8]", "parámetro anterior", B)], {0: "SP=BP"}),
        ("Rutina de interrupción: PUSH BP ; MOV BP, SP", [("[BP]", "BP", "#e6e0f5"), ("[BP+2]", "IP", R), ("[BP+4]", "CS", R), ("[BP+6]", "FLAGS", R), (V, "(interrumpido)", P)], {0: "SP=BP"}),
    ], w_col=300)


def corrimientos():
    s = S(720, 470)
    filas = [("SHL / SAL  op, 1", "izq", "0", "10010110", "00101100", "1"),
             ("SHR  op, 1", "der", "0", "10010110", "01001011", "0"),
             ("SAR  op, 1", "der", "signo", "10010110", "11001011", "0"),
             ("ROL  op, 1", "izq", "rota", "10010110", "00101101", "1"),
             ("ROR  op, 1", "der", "rota", "10010110", "01001011", "0")]
    cw = 24
    for i, (nom, dirn, entra, antes, desp, cf) in enumerate(filas):
        y = 20 + i * 90
        s.text(10, y + 10, nom, 13, ACENTO, "start", "bold", mono=True)
        x0 = 230
        for j, b in enumerate(antes):
            s.rect(x0 + j * cw, y, cw, 22, "#fff"); s.text(x0 + j * cw + cw / 2, y + 11, b, 12, TINTA, mono=True)
        for j, b in enumerate(desp):
            s.rect(x0 + j * cw, y + 42, cw, 22, CLARO); s.text(x0 + j * cw + cw / 2, y + 53, b, 12, TINTA, mono=True, weight="bold")
        s.text(x0 - 8, y + 11, "antes", 10, GRIS, "end"); s.text(x0 - 8, y + 53, "después", 10, GRIS, "end")
        # CF box
        cfx = x0 - 120 if dirn == "izq" else x0 + 8 * cw + 46
        s.rect(cfx, y + 42, 30, 22, "#fde9c8", OCRE); s.text(cfx + 15, y + 53, cf, 12, TINTA, mono=True, weight="bold")
        s.text(cfx + 15, y + 76, "CF", 10, OCRE, weight="bold")
        if dirn == "izq":
            s.path(f"M{x0 + 12},{y + 22} C{x0 + 12},{y + 34} {cfx + 15},{y + 30} {cfx + 15},{y + 41}", arrow=True)
            if entra == "rota":
                s.path(f"M{x0 + 12},{y + 22} C{x0 - 10},{y + 40} {x0 + 8 * cw + 30},{y + 34} {x0 + 8 * cw - 10},{y + 42}", stroke=ROJO, arrow=True)
                s.text(x0 + 8 * cw + 30, y + 30, "el bit 7 entra por el bit 0", 9.5, ROJO, "start")
            else:
                s.text(x0 + 8 * cw + 10, y + 53, "← entra 0", 10, ROJO, "start")
        else:
            s.path(f"M{x0 + 8 * cw - 12},{y + 22} C{x0 + 8 * cw - 12},{y + 34} {cfx + 15},{y + 30} {cfx + 15},{y + 41}", arrow=True)
            if entra == "rota":
                s.path(f"M{x0 + 8 * cw - 12},{y + 22} C{x0 + 8 * cw + 10},{y + 38} {x0 - 20},{y + 34} {x0 + 10},{y + 42}", stroke=ROJO, arrow=True)
                s.text(x0 - 10, y + 30, "el bit 0 entra por el bit 7", 9.5, ROJO, "end")
            elif entra == "signo":
                s.text(x0 - 8, y + 30, "se copia el bit de signo →", 9.5, ROJO, "end")
            else:
                s.text(x0 - 8, y + 30, "entra 0 →", 10, ROJO, "end")
    s.save("corrimientos.svg")


def timeline():
    s = S(720, 470)
    cols = [("Dispositivo", 70), ("8259", 230), ("CPU 8086", 420), ("Memoria / stack", 620)]
    for n, x in cols:
        s.rect(x - 60, 10, 120, 28, CLARO, TINTA, 1.4, 4); s.text(x, 24, n, 12, TINTA, weight="bold")
        s.line(x, 38, x, 460, GRIS, 1, dash="4,4")
    pasos = [
        (70, 230, "1. IRQ: pide atención"),
        (230, 230, "2. ¿está habilitada y no hay otra de más prioridad?"),
        (230, 420, "3. INTR = 1"),
        (420, 420, "4. termina la instrucción en curso; mira IF"),
        (420, 230, "5. si IF = 1: INTA (acepta)"),
        (230, 420, "6. pone el número n en el bus de datos"),
        (420, 620, "7. PUSHF · IF = 0, TF = 0 · PUSH CS · PUSH IP"),
        (620, 420, "8. lee el vector: IP = Mem[4n], CS = Mem[4n+2]"),
        (420, 420, "9. ejecuta la rutina … hasta IRET"),
        (620, 420, "10. IRET: POP IP · POP CS · POPF (vuelve IF = 1)"),
    ]
    for i, (a, b, t) in enumerate(pasos):
        y = 62 + i * 40
        if a == b:
            s.rect(a - 6, y - 8, 12, 22, "#fde9c8", OCRE)
            s.text(a + 12 if a < 600 else a - 12, y + 3, t, 10.5, TINTA, "start" if a < 600 else "end")
        else:
            s.line(a, y, b + (-6 if b > a else 6), y, TINTA, 1.5, True)
            s.text((a + b) / 2, y - 9, t, 10.5, TINTA)
    s.save("timeline.svg")


def flanco():
    s = S(700, 200)
    def onda(y, pts, lab, col=TINTA):
        s.text(10, y - 10, lab, 11, col, "start", "bold")
        s.poly([(x, y - (18 if v else 0)) for x, v in pts], stroke=col, sw=2)
    # A, B, OR
    xs = [100, 200, 200, 420, 420, 680]
    onda(50, [(100, 0), (180, 0), (180, 1), (420, 1), (420, 0), (680, 0)], "INT A")
    onda(100, [(100, 0), (300, 0), (300, 1), (680, 1)], "INT B")
    onda(150, [(100, 0), (180, 0), (180, 1), (680, 1)], "INT (A OR B)", ACENTO)
    s.text(180, 168, "↑ flanco: se atiende A", 10, VERDE, "start")
    s.text(300, 118, "B pide: la línea ya estaba en 1, no hay flanco", 10, ROJO, "start")
    s.text(380, 182, "termina A: la línea sigue en 1 por B, no hay otro flanco", 10, ROJO, "start")
    s.save("flanco.svg")


# ------------------------------------------------------------------ circuitos
def bloque(s, x, y, w, h, titulo, ins=(), outs=(), bottom=(), fill="#fff", tsize=13):
    s.rect(x, y, w, h, fill, TINTA, 1.6, 3)
    s.text(x + w / 2, y + h / 2, titulo, tsize, TINTA, weight="bold")
    for i, lab in enumerate(ins):
        yy = y + h * (i + 1) / (len(ins) + 1)
        s.text(x + 5, yy, lab, 10, GRIS, "start", mono=True)
    for i, lab in enumerate(outs):
        yy = y + h * (i + 1) / (len(outs) + 1)
        s.text(x + w - 5, yy, lab, 10, GRIS, "end", mono=True)
    for i, lab in enumerate(bottom):
        xx = x + w * (i + 1) / (len(bottom) + 1)
        s.text(xx, y + h - 9, lab, 9.5, GRIS, mono=True)


def decodificador():
    s = S(330, 250)
    bloque(s, 110, 20, 110, 210, "DEC\n3→8")
    s.text(165, 125, "", 1)
    for i, lab in enumerate(["A", "B", "C"]):
        y = 80 + i * 45
        s.line(40, y, 110, y); s.text(30, y, lab, 12, TINTA, "end", mono=True, weight="bold")
    s.text(122, 80, "A (MSB)", 9, GRIS, "start"); s.text(122, 170, "C (LSB)", 9, GRIS, "start")
    for i in range(8):
        y = 34 + i * 25
        s.line(220, y, 280, y); s.text(288, y, f"Y{7 - i}", 11, TINTA, "start", mono=True)
    s.save("decodificador.svg")


def multiplexor():
    s = S(360, 300)
    s.poly([(130, 20), (230, 60), (230, 220), (130, 260)], fill="#fff", close=True, sw=1.6)
    s.text(180, 140, "MUX 8→1", 13, TINTA, weight="bold")
    for i in range(8):
        y = 42 + i * 28
        s.line(60, y, 130, y); s.text(52, y, f"D{i}", 11, TINTA, "end", mono=True)
    s.line(230, 140, 300, 140); s.text(308, 140, "Y", 12, TINTA, "start", mono=True, weight="bold")
    for i, lab in enumerate(["A", "B", "C"]):
        x = 160 + i * 25
        yb = 260 - (x - 130) * 0.4
        s.line(x, yb, x, 290); s.text(x, 297, lab, 10, TINTA, mono=True, weight="bold")
    s.text(240, 285, "control", 10, GRIS, "start")
    s.save("multiplexor.svg")


def demultiplexor():
    s = S(360, 300)
    s.poly([(130, 60), (230, 20), (230, 260), (130, 220)], fill="#fff", close=True, sw=1.6)
    s.text(180, 140, "DEMUX 1→8", 12, TINTA, weight="bold")
    s.line(60, 140, 130, 140); s.text(52, 140, "G", 12, TINTA, "end", mono=True, weight="bold")
    for i in range(8):
        y = 42 + i * 28
        s.line(230, y, 300, y); s.text(308, y, f"Y{i}", 11, TINTA, "start", mono=True)
    for i, lab in enumerate(["A", "B", "C"]):
        x = 155 + i * 25
        yb = 220 + (x - 130) * 0.4
        s.line(x, yb, x, 290); s.text(x, 297, lab, 10, TINTA, mono=True, weight="bold")
    s.save("demultiplexor.svg")


def mux2_compuertas():
    """MUX 2→1 con compuertas: Y = (D0 AND NOT S) OR (D1 AND S)."""
    s = S(420, 190)
    def and_g(x, y):
        s.path(f"M{x},{y - 18} L{x + 22},{y - 18} A18,18 0 0 1 {x + 22},{y + 18} L{x},{y + 18} Z", fill="#fff", sw=1.5)
    def or_g(x, y):
        s.path(f"M{x},{y - 20} Q{x + 18},{y} {x},{y + 20} Q{x + 30},{y + 20} {x + 46},{y} Q{x + 30},{y - 20} {x},{y - 20} Z", fill="#fff", sw=1.5)
    and_g(180, 55); and_g(180, 135); or_g(285, 95)
    s.line(40, 45, 180, 45); s.text(32, 45, "D0", 11, TINTA, "end", mono=True)
    s.line(40, 145, 180, 145); s.text(32, 145, "D1", 11, TINTA, "end", mono=True)
    s.line(40, 175, 120, 175); s.text(32, 175, "S", 11, TINTA, "end", mono=True, weight="bold")
    s.line(120, 175, 120, 125); s.line(120, 125, 180, 125)
    s.line(100, 175, 100, 65); s.line(100, 65, 130, 65)
    s.poly([(130, 57), (130, 73), (145, 65)], fill="#fff", close=True); s.circle(149, 65, 4)
    s.line(153, 65, 180, 65)
    s.circle(100, 175, 2.5, TINTA); s.circle(120, 175, 2.5, TINTA)
    s.line(220, 55, 260, 55); s.line(260, 55, 260, 85); s.line(260, 85, 290, 85)
    s.line(220, 135, 260, 135); s.line(260, 135, 260, 105); s.line(260, 105, 290, 105)
    s.line(331, 95, 380, 95); s.text(388, 95, "Y", 12, TINTA, "start", mono=True, weight="bold")
    s.text(220, 12, "Y = D0·S' + D1·S", 12, ACENTO, weight="bold", mono=True)
    s.save("mux2_compuertas.svg")


def triestado():
    s = S(460, 130)
    for k, (x, inv) in enumerate([(60, False), (280, True)]):
        s.poly([(x, 40), (x + 50, 65), (x, 90)], fill="#fff", close=True, sw=1.6)
        s.line(x - 40, 65, x, 65); s.text(x - 46, 65, "E", 11, TINTA, "end", mono=True)
        xo = x + 50
        if inv:
            s.circle(x + 54, 65, 4); xo = x + 58
        s.line(xo, 65, x + 100, 65); s.text(x + 106, 65, "S", 11, TINTA, "start", mono=True)
        s.line(x + 25, 52, x + 25, 18); s.text(x + 25, 10, "OE", 10, TINTA, mono=True, weight="bold")
        s.text(x + 30, 112, "buffer inversor" if inv else "buffer directo", 10.5, GRIS)
    s.save("triestado.svg")


def rom_simbolo():
    s = S(420, 230)
    bloque(s, 140, 20, 140, 170, "ROM\n2ᵐ × n")
    s.text(210, 105, "", 1)
    s.bus(40, 105, 140, 105, "m"); s.text(30, 105, "A", 13, TINTA, "end", mono=True, weight="bold")
    s.text(40, 85, "A[m−1..0]", 10, GRIS, "start", mono=True)
    s.bus(280, 105, 380, 105, "n", arrow=True); s.text(386, 105, "D", 13, TINTA, "start", mono=True, weight="bold")
    s.text(300, 85, "D[n−1..0]", 10, GRIS, "start", mono=True)
    s.line(185, 190, 185, 220); s.text(185, 228, "CS", 10, TINTA, mono=True, weight="bold")
    s.line(235, 190, 235, 220); s.text(235, 228, "OE", 10, TINTA, mono=True, weight="bold")
    s.save("rom_simbolo.svg")


def rom_box(s, x, y, titulo, w=120, h=100):
    s.rect(x, y, w, h, "#fff", TINTA, 1.6, 3)
    s.text(x + w / 2, y + h / 2 - 6, "ROM", 12, TINTA, weight="bold")
    s.text(x + w / 2, y + h / 2 + 10, titulo, 11, ACENTO, weight="bold", mono=True)
    s.text(x + 6, y + 18, "A", 10, GRIS, "start", mono=True)
    s.text(x + w - 6, y + 18, "D", 10, GRIS, "end", mono=True)
    s.text(x + w * 0.33, y + h - 9, "CS", 9, GRIS, mono=True)
    s.text(x + w * 0.67, y + h - 9, "OE", 9, GRIS, mono=True)


def rom_ancho():
    """1K×8 con dos 1K×4."""
    s = S(620, 340, 40)
    rom_box(s, 220, 30, "1K × 4"); rom_box(s, 220, 190, "1K × 4")
    s.bus(40, 160, 160, 160, "10"); s.text(34, 160, "A[9..0]", 11, TINTA, "end", mono=True, weight="bold")
    s.bus(160, 80, 220, 80, "10", 0.5); s.bus(160, 240, 220, 240, "10", 0.5); s.line(160, 80, 160, 240, TINTA, 2.6)
    s.bus(340, 80, 470, 80, "4"); s.text(420, 62, "D[7..4]", 10, GRIS, mono=True)
    s.bus(340, 240, 470, 240, "4"); s.text(420, 222, "D[3..0]", 10, GRIS, mono=True)
    s.line(470, 80, 470, 240, TINTA, 2.6); s.bus(470, 160, 560, 160, "8", arrow=True)
    s.text(566, 160, "D[7..0]", 11, TINTA, "start", mono=True, weight="bold")
    for yb in (130, 290):
        s.line(260, yb, 260, yb + 16); s.line(300, yb, 300, yb + 16)
        s.text(260, yb + 24, "CS", 9, ACENTO, mono=True, weight="bold"); s.text(300, yb + 24, "OE", 9, ACENTO, mono=True, weight="bold")
    s.text(20, 326, "A, CS y OE externos van en paralelo a las dos ROM; cada una aporta la mitad de los bits.", 10, GRIS, "start")
    s.save("rom_ancho.svg")


def mux_box(s, x, y, titulo, w=70, h=90):
    s.poly([(x, y), (x + w, y + 18), (x + w, y + h - 18), (x, y + h)], fill="#fff", close=True, sw=1.6)
    s.text(x + w / 2, y + h / 2, titulo, 10.5, TINTA, weight="bold")
    s.text(x + 8, y + 24, "0", 10, GRIS, "start", mono=True)
    s.text(x + 8, y + h - 24, "1", 10, GRIS, "start", mono=True)


def rom_palabras_mux():
    """2K×8 con dos 1K×8 y 8 MUX 2→1."""
    s = S(680, 340, 40)
    rom_box(s, 200, 30, "1K × 8"); rom_box(s, 200, 190, "1K × 8")
    s.text(260, 22, "direcciones 0 … 1023", 9.5, GRIS); s.text(260, 182, "direcciones 1024 … 2047", 9.5, GRIS)
    s.bus(40, 160, 150, 160, "10", 0.4); s.text(34, 160, "A[9..0]", 11, TINTA, "end", mono=True, weight="bold")
    s.line(150, 80, 150, 240, TINTA, 2.6); s.line(150, 80, 200, 80, TINTA, 2.6); s.line(150, 240, 200, 240, TINTA, 2.6)
    mux_box(s, 430, 110, "8 MUX\n2→1", 80, 110)
    s.text(470, 165, "", 1)
    s.bus(320, 80, 400, 80, "8"); s.line(400, 80, 400, 138, TINTA, 2.6); s.line(400, 138, 430, 138, TINTA, 2.6)
    s.bus(320, 240, 400, 240, "8"); s.line(400, 240, 400, 192, TINTA, 2.6); s.line(400, 192, 430, 192, TINTA, 2.6)
    s.bus(510, 165, 600, 165, "8", arrow=True); s.text(606, 165, "D[7..0]", 11, TINTA, "start", mono=True, weight="bold")
    s.line(40, 320, 470, 320); s.line(470, 320, 470, 211); s.text(34, 320, "A10", 11, TINTA, "end", mono=True, weight="bold")
    s.text(478, 290, "selección = A10", 10, ACENTO, "start", weight="bold")
    s.text(40, 300, "CS y OE: ver nota abajo", 9.5, GRIS, "start")
    s.save("rom_palabras_mux.svg")


def rom_palabras_cs():
    """2K×8 con CS: A10 habilita una u otra; las salidas inactivas valen 0 y se juntan con OR."""
    s = S(700, 360, 40)
    rom_box(s, 200, 30, "1K × 8"); rom_box(s, 200, 200, "1K × 8")
    s.bus(40, 170, 150, 170, "10", 0.4); s.text(34, 170, "A[9..0]", 11, TINTA, "end", mono=True, weight="bold")
    s.line(150, 80, 150, 250, TINTA, 2.6); s.line(150, 80, 200, 80, TINTA, 2.6); s.line(150, 250, 200, 250, TINTA, 2.6)
    # OR
    x, y = 470, 165
    s.path(f"M{x},{y - 40} Q{x + 25},{y} {x},{y + 40} Q{x + 45},{y + 40} {x + 70},{y} Q{x + 45},{y - 40} {x},{y - 40} Z", fill="#fff", sw=1.6)
    s.text(x + 34, y, "8 OR", 10.5, TINTA, weight="bold")
    s.bus(320, 80, 430, 80, "8"); s.line(430, 80, 430, 145, TINTA, 2.6); s.line(430, 145, 478, 145, TINTA, 2.6)
    s.bus(320, 250, 430, 250, "8"); s.line(430, 250, 430, 185, TINTA, 2.6); s.line(430, 185, 478, 185, TINTA, 2.6)
    s.bus(540, 165, 610, 165, "8", arrow=True); s.text(616, 165, "D[7..0]", 11, TINTA, "start", mono=True, weight="bold")
    # A10 a CS
    s.text(34, 340, "A10", 11, TINTA, "end", mono=True, weight="bold")
    s.line(40, 340, 240, 340); s.line(240, 340, 240, 300)  # CS de abajo = A10
    s.line(110, 340, 110, 145); s.circle(110, 340, 2.5, TINTA)
    s.poly([(110, 145), (125, 145)]); s.poly([(125, 137), (125, 153), (140, 145)], fill="#fff", close=True); s.circle(144, 145, 4)
    s.line(148, 145, 175, 145); s.line(175, 145, 175, 145)
    s.line(175, 145, 175, 140); s.line(175, 140, 240, 140); s.line(240, 140, 240, 130)
    s.text(250, 152, "CS = A10'", 10, ACENTO, "start", weight="bold", mono=True)
    s.text(250, 320, "CS = A10", 10, ACENTO, "start", weight="bold", mono=True)
    s.text(560, 290, "la ROM no elegida da 0 (modelo del curso)", 9.5, GRIS)
    s.text(560, 304, "→ el OR deja pasar la elegida", 9.5, GRIS)
    s.save("rom_palabras_cs.svg")


def rom_palabras_oe():
    """2K×8 con OE triestado: salidas unidas directamente."""
    s = S(700, 360, 40)
    rom_box(s, 220, 30, "1K × 8"); rom_box(s, 220, 200, "1K × 8")
    s.bus(40, 170, 160, 170, "10", 0.4); s.text(34, 170, "A[9..0]", 11, TINTA, "end", mono=True, weight="bold")
    s.line(160, 80, 160, 250, TINTA, 2.6); s.line(160, 80, 220, 80, TINTA, 2.6); s.line(160, 250, 220, 250, TINTA, 2.6)
    s.bus(340, 80, 450, 80, "8"); s.bus(340, 250, 450, 250, "8")
    s.line(450, 80, 450, 250, TINTA, 2.6); s.circle(450, 165, 4, TINTA)
    s.bus(450, 165, 560, 165, "8", arrow=True); s.text(566, 165, "D[7..0]", 11, TINTA, "start", mono=True, weight="bold")
    s.text(456, 190, "unión directa", 9.5, GRIS, "start"); s.text(456, 204, "(OR cableado)", 9.5, GRIS, "start")
    s.text(34, 340, "A10", 11, TINTA, "end", mono=True, weight="bold")
    s.line(40, 340, 300, 340); s.line(300, 340, 300, 300)
    s.text(310, 320, "OE = A10 · OE_ext", 10, ACENTO, "start", weight="bold", mono=True)
    s.line(110, 340, 110, 145); s.circle(110, 340, 2.5, TINTA)
    s.poly([(110, 145), (125, 145)]); s.poly([(125, 137), (125, 153), (140, 145)], fill="#fff", close=True); s.circle(144, 145, 4)
    s.line(148, 145, 300, 145); s.line(300, 145, 300, 130)
    s.text(310, 150, "OE = A10' · OE_ext", 10, ACENTO, "start", weight="bold", mono=True)
    s.text(40, 20, "la ROM no elegida queda en alta impedancia (Z) y no pelea por el bus", 10, GRIS, "start")
    s.save("rom_palabras_oe.svg")


def rom_reorg():
    """1K×16 usada como 2K×8: A10 elige byte bajo o alto con 8 MUX 2→1."""
    s = S(680, 300, 40)
    rom_box(s, 190, 80, "1K × 16", 130, 120)
    s.bus(40, 140, 190, 140, "10"); s.text(34, 140, "A[9..0]", 11, TINTA, "end", mono=True, weight="bold")
    mux_box(s, 450, 85, "8 MUX\n2→1", 80, 110)
    s.bus(320, 110, 450, 110, "8", 0.45); s.text(385, 92, "D[7..0] (byte bajo)", 9.5, GRIS)
    s.bus(320, 170, 450, 170, "8", 0.45); s.text(385, 190, "D[15..8] (byte alto)", 9.5, GRIS)
    s.bus(530, 140, 610, 140, "8", arrow=True); s.text(616, 140, "D'[7..0]", 11, TINTA, "start", mono=True, weight="bold")
    s.line(40, 260, 490, 260); s.line(490, 260, 490, 185); s.text(34, 260, "A10", 11, TINTA, "end", mono=True, weight="bold")
    s.text(500, 240, "A10 = 0 → byte bajo", 10, ACENTO, "start", weight="bold")
    s.text(500, 254, "A10 = 1 → byte alto", 10, ACENTO, "start", weight="bold")
    s.text(40, 30, "Nueva ROM 2K × 8: 11 bits de dirección A[10..0], 8 bits de salida", 12, ACENTO, "start", "bold")
    s.save("rom_reorg.svg")


def rom_interno():
    s = S(740, 260)
    bloque(s, 60, 40, 90, 180, "DEC\nm→2ᵐ")
    s.text(105, 130, "", 1)
    s.bus(10, 130, 60, 130, "m")
    for i in range(4):
        y = 60 + i * 45
        s.line(150, y, 520, y, GRIS, 1)
        s.text(158, y - 8, f"palabra {('0', '1', '…', '2ᵐ−1')[i]}", 9.5, GRIS, "start")
    for j in range(3):
        x = 300 + j * 80
        s.line(x, 50, x, 225, ACENTO, 1.2)
        for i in range(4):
            y = 60 + i * 45
            if (i + j) % 2 == 0:
                s.circle(x, y, 5, ACENTO, ACENTO)
        s.text(x, 240, f"D{2 - j}" if j < 2 else "D0", 11, TINTA, mono=True, weight="bold")
    s.text(560, 100, "● = el fabricante", 10, ACENTO, "start"); s.text(560, 114, "conecta un 1", 10, ACENTO, "start")
    s.text(560, 140, "cada salida es el OR", 10, GRIS, "start"); s.text(560, 154, "de las palabras", 10, GRIS, "start"); s.text(560, 168, "con un 1 en esa columna", 10, GRIS, "start")
    s.save("rom_interno.svg")


for f in [registros, flags, segmentacion, endian, figuras_stack, corrimientos, timeline, flanco,
          decodificador, multiplexor, demultiplexor, mux2_compuertas, triestado, rom_simbolo, rom_ancho,
          rom_palabras_mux, rom_palabras_cs, rom_palabras_oe, rom_reorg, rom_interno]:
    f()
print("figuras en", OUT)
