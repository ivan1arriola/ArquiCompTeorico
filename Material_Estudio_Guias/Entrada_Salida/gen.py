# Genera la guía corregida de E/S e interrupciones (HTML -> PDF con Chromium, ver print.js).
import html, os

HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, 'css_part.py')).read())  # define CSS (mismo estilo que la guía de pipeline)
CSS += '''
pre.code .c { color: #8fd18f; }
table.bits td { text-align: center; font-family: "DejaVu Sans Mono", monospace; font-size: 8.6pt; }
table.bits th { text-align: center; }
.ok { color: #1f6a2a; font-weight: bold; }
'''

def table(headers, rows, cls=''):
    h = ['<table class="t %s"><thead><tr>' % cls]
    h += ['<th>%s</th>' % x for x in headers]
    h.append('</tr></thead><tbody>')
    for r in rows:
        h.append('<tr>' + ''.join('<td>%s</td>' % x for x in r) + '</tr>')
    h.append('</tbody></table>')
    return ''.join(h)

def box(kind, title, body):
    return '<div class="box %s"><div class="bt">%s</div>%s</div>' % (kind, title, body)

def code(src, lang='c'):
    """Bloque de código; el comentario (// en C, ; en assembler) va en verde."""
    mark = '//' if lang == 'c' else ';'
    out = []
    for line in src.strip('\n').split('\n'):
        i = line.find(mark)
        if i >= 0:
            out.append(html.escape(line[:i]) + '<span class="c">' + html.escape(line[i:]) + '</span>')
        else:
            out.append(html.escape(line))
    return '<pre class="code">' + '\n'.join(out) + '</pre>'

def asm(src):
    return code(src, 'asm')

AR = '<defs><marker id="%s" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="%s"/></marker></defs>'

# ---------------- SVGs ----------------
def svg_bus():
    s = ['<svg viewBox="0 0 640 215" class="fig">' + AR % ('b1', '#334')]
    for x, w, t, c in [(140, 120, 'CPU', '#3b6ea5'), (290, 120, 'Memoria', '#2a8a7f'), (435, 128, 'Controlador E/S', '#c8682a')]:
        s.append('<rect x="%d" y="15" width="%d" height="44" rx="6" fill="%s"/><text x="%d" y="42" class="in" text-anchor="middle">%s</text>' % (x, w, c, x + w // 2, t))
        s.append('<line x1="%d" y1="59" x2="%d" y2="160" stroke="#334" stroke-width="2"/>' % (x + w // 2, x + w // 2))
    for i, (t, c) in enumerate([('bus de direcciones', '#7a5aa8'), ('bus de datos', '#2a7a3a'), ('bus de control', '#b8862b')]):
        y = 100 + i * 28
        s.append('<line x1="128" y1="%d" x2="630" y2="%d" stroke="%s" stroke-width="7" opacity=".85"/>' % (y, y, c))
        s.append('<text x="8" y="%d" class="ax">%s</text>' % (y + 4, t))
    s.append('<line x1="563" y1="37" x2="577" y2="37" stroke="#334" stroke-width="2"/><rect x="577" y="15" width="55" height="44" rx="6" fill="#777"/><text x="604" y="42" class="in" text-anchor="middle">Perif.</text>')
    s.append('<text x="135" y="188" class="ax">Control: Read/Write, Bus_Request/Grant, Interrupt_Request/ACK, Clock, Reset.</text>')
    s.append('<text x="135" y="206" class="ax">El periférico cuelga del controlador, no del bus.</text></svg>')
    return ''.join(s)

def svg_controlador():
    s = ['<svg viewBox="0 0 640 175" class="fig">' + AR % ('b2', '#334')]
    s.append('<rect x="15" y="55" width="100" height="60" rx="6" fill="#3b6ea5"/><text x="65" y="90" class="in" text-anchor="middle">CPU</text>')
    s.append('<rect x="190" y="10" width="270" height="155" rx="8" fill="#fdf4ec" stroke="#c8682a" stroke-width="2"/><text x="325" y="28" class="lb" text-anchor="middle">Controlador de E/S</text>')
    regs = [('DATOS ENTRADA', 'periférico → CPU', '#2a7a3a'), ('DATOS SALIDA', 'CPU → periférico', '#2a8a7f'), ('ESTADO', 'listo, ocupado, error, pedido INT', '#7a5aa8'), ('CONTROL', 'órdenes, modo, MASK_INT', '#b8862b')]
    for i, (n, d, c) in enumerate(regs):
        y = 38 + i * 31
        s.append('<rect x="205" y="%d" width="120" height="25" rx="3" fill="%s"/><text x="265" y="%d" class="in sm" text-anchor="middle">%s</text>' % (y, c, y + 17, n))
        s.append('<text x="333" y="%d" class="ax">%s</text>' % (y + 17, d))
    s.append('<line x1="115" y1="85" x2="200" y2="85" stroke="#334" stroke-width="2" marker-end="url(#b2)"/><text x="157" y="78" class="ax" text-anchor="middle">IN / OUT</text>')
    s.append('<line x1="200" y1="100" x2="118" y2="100" stroke="#334" stroke-width="2" marker-end="url(#b2)"/>')
    s.append('<rect x="520" y="55" width="105" height="60" rx="6" fill="#777"/><text x="572" y="90" class="in" text-anchor="middle">Periférico</text>')
    s.append('<line x1="460" y1="85" x2="516" y2="85" stroke="#334" stroke-width="2" marker-end="url(#b2)"/>')
    s.append('<path d="M190,150 L150,150 L150,125 L118,125" fill="none" stroke="#b33" stroke-width="1.6" stroke-dasharray="5 3" marker-end="url(#b2)"/><text x="40" y="145" class="ax" fill="#b33">INT = bit INT de ESTADO</text><text x="40" y="158" class="ax" fill="#b33">AND MASK_INT de CONTROL</text>')
    s.append('</svg>')
    return ''.join(s)

def svg_timeline():
    s = ['<svg viewBox="0 0 640 170" class="fig">']
    def row(y, label, segs):
        s.append('<text x="5" y="%d" class="lb">%s</text>' % (y + 17, label))
        x = 120
        for w, t, c in segs:
            s.append('<rect x="%d" y="%d" width="%d" height="26" rx="3" fill="%s"/><text x="%g" y="%d" class="in tiny" text-anchor="middle">%s</text>' % (x, y, w - 2, c, x + w / 2 - 1, y + 17, t))
            x += w
    row(20, 'Sondeo', [(52, 'consulta', '#999')] * 4 + [(60, 'lee dato', '#c8682a')] + [(52, 'consulta', '#999')] * 4)
    row(70, 'Interrupción', [(85, 'programa', '#3b6ea5')] * 2 + [(60, 'rutina', '#c8682a')] + [(85, 'programa', '#3b6ea5')] * 3)
    s.append('<line x1="350" y1="10" x2="350" y2="110" stroke="#b33" stroke-dasharray="4 3"/><text x="350" y="125" class="ax" text-anchor="middle" fill="#b33">llega el dato</text>')
    s.append('<text x="120" y="145" class="ax">Con sondeo la CPU gasta ciclos aunque no haya novedad;</text><text x="120" y="161" class="ax">con interrupciones solo trabaja para la E/S cuando el controlador avisa.</text></svg>')
    return ''.join(s)

def svg_or():
    s = ['<svg viewBox="0 0 640 215" class="fig">' + AR % ('b3', '#b33')]
    def wave(y, label, pts, col='#223a5e'):
        s.append('<text x="5" y="%d" class="lb">%s</text>' % (y + 4, label))
        d = 'M%d,%d' % (110, y + 15)
        lv = 0
        for x, v in pts:
            d += ' L%d,%d' % (x, y + 15 - lv * 26)
            d += ' L%d,%d' % (x, y + 15 - v * 26)
            lv = v
        d += ' L%d,%d' % (620, y + 15 - lv * 26)
        s.append('<path d="%s" fill="none" stroke="%s" stroke-width="2.2"/>' % (d, col))
    wave(20, 'INT-A', [(170, 1), (330, 0)])
    wave(75, 'INT-B', [(250, 1)])
    wave(130, 'INT CPU (OR)', [(170, 1)], '#b33')
    s.append('<line x1="170" y1="190" x2="170" y2="12" stroke="#2a7a3a" stroke-dasharray="3 3"/><text x="170" y="203" class="ax" text-anchor="middle" fill="#2a7a3a">flanco: se detecta A</text>')
    s.append('<line x1="250" y1="190" x2="250" y2="12" stroke="#b33" stroke-dasharray="3 3"/><text x="252" y="203" class="ax" fill="#b33">B pide: no hay flanco</text>')
    s.append('<line x1="330" y1="190" x2="330" y2="12" stroke="#777" stroke-dasharray="3 3"/><text x="400" y="203" class="ax" fill="#555">se atiende A; la entrada sigue en 1</text>')
    s.append('</svg>')
    return ''.join(s)

def svg_ff():
    return '''<svg viewBox="0 0 640 150" class="fig"><defs><marker id="b4" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#334"/></marker></defs>
<text x="10" y="58" class="lb">INT</text><line x1="45" y1="54" x2="200" y2="54" stroke="#334" stroke-width="2" marker-end="url(#b4)"/>
<line x1="100" y1="54" x2="100" y2="118" stroke="#334" stroke-width="2"/><line x1="100" y1="118" x2="360" y2="118" stroke="#334" stroke-width="2" marker-end="url(#b4)"/>
<rect x="202" y="25" width="90" height="70" rx="4" fill="#3b6ea5"/><text x="247" y="52" class="in" text-anchor="middle">FF D</text><text x="247" y="70" class="in sm" text-anchor="middle">D = 1</text><text x="210" y="62" class="in tiny">&gt;</text>
<line x1="292" y1="54" x2="360" y2="54" stroke="#334" stroke-width="2" marker-end="url(#b4)"/><text x="320" y="47" class="ax" text-anchor="middle">Q</text>
<polygon points="362,30 412,45 412,128 362,140" fill="#556"/><text x="387" y="90" class="in sm" text-anchor="middle">MUX</text>
<text x="370" y="70" class="in tiny">1</text><text x="370" y="122" class="in tiny">0</text>
<line x1="387" y1="20" x2="387" y2="36" stroke="#334" stroke-width="1.5" marker-end="url(#b4)"/><text x="387" y="14" class="ax" text-anchor="middle">nivel / flanco (configuración)</text>
<line x1="412" y1="86" x2="500" y2="86" stroke="#334" stroke-width="2" marker-end="url(#b4)"/><text x="505" y="90" class="lb">INT-Interno</text>
<path d="M247,135 L247,98" stroke="#b33" stroke-width="1.6" fill="none" marker-end="url(#b4)"/><text x="120" y="146" class="ax" fill="#b33">Borro-Pedido-Int: la CPU pone el FF en 0 al invocar la rutina</text>
</svg>'''

def svg_daisy():
    s = ['<svg viewBox="0 0 640 165" class="fig">' + AR % ('b5', '#334') + AR % ('b6', '#b33')]
    s.append('<rect x="10" y="20" width="90" height="120" rx="6" fill="#3b6ea5"/><text x="55" y="85" class="in" text-anchor="middle">CPU</text>')
    xs = [170, 320, 470]
    for i, x in enumerate(xs):
        s.append('<rect x="%d" y="45" width="100" height="70" rx="6" fill="#c8682a"/><text x="%d" y="78" class="in sm" text-anchor="middle">Controlador %d</text><text x="%d" y="95" class="in tiny" text-anchor="middle">id fijo</text>' % (x, x + 50, i + 1, x + 50))
        s.append('<line x1="%d" y1="45" x2="%d" y2="30" stroke="#334" stroke-width="1.5"/>' % (x + 50, x + 50))
    s.append('<line x1="570" y1="30" x2="100" y2="30" stroke="#334" stroke-width="2" marker-end="url(#b5)"/><text x="330" y="22" class="ax" text-anchor="middle">INT (OR cableado de todos los pedidos)</text>')
    s.append('<line x1="100" y1="130" x2="168" y2="105" stroke="#b33" stroke-width="2" marker-end="url(#b6)"/>')
    s.append('<line x1="270" y1="105" x2="318" y2="105" stroke="#b33" stroke-width="2" marker-end="url(#b6)"/>')
    s.append('<line x1="420" y1="105" x2="468" y2="105" stroke="#b33" stroke-width="2" marker-end="url(#b6)"/>')
    s.append('<text x="330" y="140" class="ax" text-anchor="middle" fill="#b33">INTA se propaga en cadena: el primero con pedido la retiene y pone su id en el bus de datos</text>')
    s.append('<text x="330" y="157" class="ax" text-anchor="middle">Prioridad implícita: gana el más cercano a la CPU</text></svg>')
    return ''.join(s)

def svg_ciclo():
    steps = [('1', 'Controlador E/S', 'activa IRQ en el 8259'), ('2', '8259', 'si no está enmascarada: INT(R) = 1'),
             ('3', '8086', 'al final de la instrucción (tras write, antes del fetch) mira INT; sigue si IF = 1'),
             ('4', '8086 ↔ 8259', 'INTA; el 8259 pone el identificador n (8 bits) en el bus de datos'),
             ('5', '8086', 'apila FLAGS, CS e IP'), ('6', '8086', 'enmascara: IF = 0 (y TF = 0)'),
             ('7', '8086', 'lee IP de 4n y CS de 4n+2 (salto lejano)'), ('8', 'Rutina', 'salva registros, atiende, restaura, IRET')]
    s = ['<svg viewBox="0 0 640 %d" class="fig" style="max-height:330px">' % (len(steps) * 34 + 8)]
    for i, (n, a, t) in enumerate(steps):
        y = 4 + i * 34
        c = '#3b6ea5' if a.startswith('8086') else ('#c8682a' if a.startswith('Contr') else ('#7a5aa8' if a.startswith('8259') else '#2a7a3a'))
        s.append('<circle cx="18" cy="%d" r="12" fill="%s"/><text x="18" y="%d" class="in sm" text-anchor="middle">%s</text>' % (y + 15, c, y + 19, n))
        s.append('<rect x="40" y="%d" width="120" height="28" rx="4" fill="%s"/><text x="100" y="%d" class="in sm" text-anchor="middle">%s</text>' % (y + 1, c, y + 19, a))
        s.append('<text x="172" y="%d" style="font-size:11.5px" fill="#1d2433">%s</text>' % (y + 19, html.escape(t)))
    s.append('</svg>')
    return ''.join(s)

def svg_vector():
    s = ['<svg viewBox="0 0 640 210" class="fig">' + AR % ('b7', '#334')]
    rows = [('00000h', 'IP tipo 0', '#3b6ea5'), ('00002h', 'CS tipo 0', '#2a8a7f'), ('00004h', 'IP tipo 1', '#3b6ea5'), ('00006h', 'CS tipo 1', '#2a8a7f'),
            ('…', '…', '#c9ccd3'), ('4n', 'IP tipo n', '#c8682a'), ('4n + 2', 'CS tipo n', '#b8862b'), ('…', '…', '#c9ccd3'), ('003FCh', 'IP tipo 255', '#3b6ea5'), ('003FEh', 'CS tipo 255', '#2a8a7f')]
    for i, (a, t, c) in enumerate(rows):
        y = 5 + i * 20
        s.append('<text x="90" y="%d" class="ax" text-anchor="end">%s</text>' % (y + 14, a))
        s.append('<rect x="100" y="%d" width="150" height="19" fill="%s"/><text x="175" y="%d" class="in sm" text-anchor="middle" %s>%s</text>' % (y, c, y + 14, 'style="fill:#445"' if c == '#c9ccd3' else '', t))
    s.append('<line x1="252" y1="120" x2="400" y2="120" stroke="#334" stroke-width="2" marker-end="url(#b7)"/><text x="326" y="112" class="ax" text-anchor="middle">CS × 16 + IP</text>')
    s.append('<rect x="402" y="95" width="200" height="50" rx="6" fill="#2a7a3a"/><text x="502" y="117" class="in sm" text-anchor="middle">primera instrucción</text><text x="502" y="133" class="in sm" text-anchor="middle">de la rutina del tipo n</text>')
    s.append('<text x="430" y="30" class="lb">256 entradas × 4 bytes = 1 KB</text><text x="430" y="48" class="ax">desde la dirección física 0 (00000h–003FFh)</text><text x="430" y="66" class="ax">primero el desplazamiento (IP),</text><text x="430" y="82" class="ax">después el segmento (CS)</text>')
    s.append('</svg>')
    return ''.join(s)

def svg_stack():
    s = ['<svg viewBox="0 0 640 175" class="fig">' + AR % ('b8', '#334')]
    cells = [('registros que salvó la rutina (PUSH)', '#c9ccd3'), ('IP de retorno', '#c8682a'), ('CS de retorno', '#b8862b'), ('FLAGS', '#7a5aa8'), ('stack del programa interrumpido', '#eef1f6')]
    for i, (t, c) in enumerate(cells):
        y = 10 + i * 30
        s.append('<rect x="200" y="%d" width="230" height="28" fill="%s" stroke="#99a"/><text x="315" y="%d" class="in sm" text-anchor="middle" %s>%s</text>' % (y, c, y + 18, 'style="fill:#334"' if c in ('#c9ccd3', '#eef1f6') else '', t))
    s.append('<text x="190" y="58" class="ax" text-anchor="end">SS:SP al entrar a la rutina →</text>')
    s.append('<text x="190" y="88" class="ax" text-anchor="end">SP + 2</text><text x="190" y="118" class="ax" text-anchor="end">SP + 4</text>')
    s.append('<text x="445" y="58" class="ax">↑ IRET hace POP IP</text><text x="445" y="88" class="ax">↑ POP CS</text><text x="445" y="118" class="ax">↑ POPF (vuelve el IF anterior)</text>')
    s.append('<text x="445" y="28" class="ax" fill="#b33">POP en orden inverso, antes del IRET</text>')
    s.append('<text x="200" y="168" class="ax">El stack crece hacia direcciones menores: lo último apilado (IP) queda arriba.</text></svg>')
    return ''.join(s)

def svg_ventana():
    s = ['<svg viewBox="0 0 640 120" class="fig">']
    x0, sc = 40, 22
    for t in range(0, 26, 1):
        x = x0 + t * sc
        s.append('<line x1="%d" y1="40" x2="%d" y2="80" stroke="#ddd"/>' % (x, x))
        if t % 5 == 0:
            s.append('<text x="%d" y="95" class="ax" text-anchor="middle">%d</text>' % (x, t))
    s.append('<rect x="%d" y="48" width="%d" height="24" fill="#2a7a3a" opacity=".8"/><text x="%d" y="64" class="in sm" text-anchor="middle">tics 0…19 → el byte se acepta</text>' % (x0, 20 * sc, x0 + 10 * sc))
    s.append('<rect x="%d" y="48" width="%d" height="24" fill="#b33" opacity=".85"/><text x="%d" y="64" class="in sm" text-anchor="middle">tics ≥ 20 → descartar</text>' % (x0 + 20 * sc, 5 * sc, x0 + 22.5 * sc))
    s.append('<text x="%d" y="30" class="ax">▼ byte anterior (tics = 0)</text>' % (x0 - 6))
    s.append('<text x="%d" y="112" class="ax" text-anchor="middle">ms (timer de 1 kHz: 1 tic = 1 ms)</text></svg>' % (x0 + 12 * sc))
    return ''.join(s)

def svg_trama():
    s = ['<svg viewBox="0 0 640 95" class="fig">']
    parts = [('STX', 1, '#7a5aa8'), ('Estado', 1, '#b8862b')] + [('P%d' % i, 1, '#3b6ea5') for i in range(5)] + [('T%d' % i, 1, '#2a8a7f') for i in range(5)] + [('ETX', 1, '#7a5aa8')]
    x = 15
    for t, w, c in parts:
        s.append('<rect x="%d" y="20" width="45" height="30" rx="3" fill="%s"/><text x="%d" y="40" class="in sm" text-anchor="middle">%s</text>' % (x, c, x + 22, t))
        x += 47
    s.append('<text x="15" y="12" class="ax">orden de llegada →</text>')
    s.append('<text x="130" y="68" class="ax">P0 llega primero; P4 (último) es el dígito más significativo. Igual con T0…T4.</text>')
    s.append('<text x="130" y="84" class="ax">Estado: bit 1 = negativo, bit 2 = fuera de rango, bit 3 = movimiento → error si (Estado &amp; 0x0E) ≠ 0</text></svg>')
    return ''.join(s)

def svg_led():
    s = ['<svg viewBox="0 0 640 188" class="fig">' + AR % ('b9', '#334')]
    s.append('<text x="10" y="14" class="ax">texto[0..191]: 32 caracteres × (5 columnas + 1 apagada)</text>')
    for i in range(48):
        c = '#c9ccd3' if i % 6 == 5 else '#3b6ea5'
        s.append('<rect x="%d" y="20" width="11" height="22" fill="%s"/>' % (10 + i * 12.6, c))
    s.append('<text x="618" y="36" class="ax">…</text>')
    s.append('<rect x="%g" y="17" width="%g" height="28" fill="none" stroke="#b33" stroke-width="2"/>' % (10 + 6 * 12.6, 32 * 12.6))
    s.append('<text x="%g" y="60" class="ax" fill="#b33">ventana visible: columnas inicio … inicio+127 (mód. 192)</text>' % (10 + 6 * 12.6))
    s.append('<rect x="80" y="80" width="480" height="64" fill="#1f2633" rx="4"/>')
    for r in range(8):
        for cc in range(40):
            on = (cc * 7 + r * 3) % 5 == 0
            s.append('<circle cx="%g" cy="%g" r="2.6" fill="%s"/>' % (92 + cc * 11.7, 86 + r * 7.5, '#ffb000' if on and cc == 13 else '#3a4252'))
    s.append('<rect x="%g" y="80" width="10" height="64" fill="none" stroke="#ffb000" stroke-width="1.5"/>' % (87 + 13 * 11.7))
    s.append('<text x="320" y="162" class="ax" text-anchor="middle">Cada tic (400 kHz): COLUMNA = col, LEDS = texto[(inicio + col) % 192], col = (col + 1) % 128</text>')
    s.append('<text x="320" y="179" class="ax" text-anchor="middle">Cada 100000 tics (250 ms): inicio = (inicio + 1) % 192 → el texto corre hacia la izquierda</text></svg>')
    return ''.join(s)

def svg_snack():
    s = ['<svg viewBox="0 0 640 170" class="fig">' + AR % ('ba', '#334')]
    st = [(90, 'LIBRE', '#3b6ea5'), (320, 'COBRANDO', '#c8682a'), (550, 'ENTREGA', '#2a7a3a')]
    for x, t, c in st:
        s.append('<ellipse cx="%d" cy="85" rx="70" ry="30" fill="%s"/><text x="%d" y="90" class="in" text-anchor="middle">%s</text>' % (x, c, x, t))
    s.append('<path d="M150,68 Q205,30 255,68" fill="none" stroke="#334" stroke-width="1.6" marker-end="url(#ba)"/><text x="205" y="80" class="ax" text-anchor="middle">confirmar:</text><text x="205" y="93" class="ax" text-anchor="middle">saldo = COSTO</text>')
    s.append('<path d="M255,102 Q205,140 150,102" fill="none" stroke="#334" stroke-width="1.6" marker-end="url(#ba)"/><text x="205" y="150" class="ax" text-anchor="middle">cancelar (devuelve) o 300 tics (guarda)</text>')
    s.append('<line x1="390" y1="85" x2="478" y2="85" stroke="#334" stroke-width="1.6" marker-end="url(#ba)"/><text x="434" y="76" class="ax" text-anchor="middle">moneda ≥ saldo</text>')
    s.append('<path d="M520,58 Q320,-10 120,58" fill="none" stroke="#334" stroke-width="1.6" marker-end="url(#ba)"/><text x="320" y="14" class="ax" text-anchor="middle">5 tics: CTRL_CILINDRO = 0</text>')
    s.append('<text x="320" y="128" class="ax" text-anchor="middle">moneda &lt; saldo: resta y sigue</text>')
    s.append('<text x="320" y="166" class="ax" text-anchor="middle">En LIBRE y en ENTREGA, toda moneda se devuelve.</text></svg>')
    return ''.join(s)

def svg_balanza_fsm():
    s = ['<svg viewBox="0 0 640 140" class="fig">' + AR % ('bb', '#334') + AR % ('bc', '#b33')]
    st = ['E_STX', 'E_ESTADO', 'E_PESO', 'E_TARA', 'E_ETX']
    xs = [56, 183, 310, 437, 564]
    for t, x in zip(st, xs):
        s.append('<ellipse cx="%d" cy="70" rx="46" ry="24" fill="#3b6ea5"/><text x="%d" y="75" class="in sm" text-anchor="middle">%s</text>' % (x, x, t))
    labs = ['STX', 'cualquiera', '5 dígitos', '5 dígitos']
    for i in range(4):
        s.append('<line x1="%d" y1="70" x2="%d" y2="70" stroke="#334" stroke-width="1.6" marker-end="url(#bb)"/><text x="%d" y="40" class="ax" text-anchor="middle">%s</text>' % (xs[i] + 46, xs[i + 1] - 48, (xs[i] + xs[i + 1]) / 2, labs[i]))
    s.append('<path d="M560,94 Q310,150 62,96" fill="none" stroke="#334" stroke-width="1.6" marker-end="url(#bb)"/><text x="310" y="134" class="ax" text-anchor="middle">cualquier byte: si es ETX y Estado sin error → mostrar; siempre vuelve a E_STX</text>')
    s.append('<path d="M60,46 Q60,10 90,40" fill="none" stroke="#b33" stroke-width="1.4" marker-end="url(#bc)"/><text x="100" y="20" class="ax" fill="#b33">otro byte: se ignora</text>')
    s.append('<text x="372" y="20" class="ax" fill="#b33">byte que no es dígito ASCII → descartar (E_STX)</text></svg>')
    return ''.join(s)

def svg_ctrl_hw():
    return '''<svg viewBox="0 0 640 150" class="fig"><defs><marker id="bd" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#334"/></marker></defs>
<rect x="230" y="20" width="180" height="110" rx="8" fill="#c8682a"/><text x="320" y="70" class="in" text-anchor="middle">Controlador de</text><text x="320" y="88" class="in" text-anchor="middle">interrupciones</text>
<text x="215" y="40" class="ax" text-anchor="end">IR0 / IRQ0 →</text><text x="215" y="60" class="ax" text-anchor="end">IR1 / IRQ1 →</text><text x="215" y="80" class="ax" text-anchor="end">IR2 →</text><text x="215" y="100" class="ax" text-anchor="end">IM2 IM1 IM0 (máscara) →</text><text x="215" y="120" class="ax" text-anchor="end">INTA (de la CPU) →</text>
<text x="425" y="45" class="ax">→ INTR (a la CPU)</text><text x="425" y="75" class="ax">→ IA0, IA1, IA2 (aceptación a cada fuente)</text><text x="425" y="105" class="ax">CLK (solo en la versión secuencial)</text>
</svg>'''

# ---------------- contenido ----------------
S = []
def sec(n, title):
    S.append('<h2 id="s%d"><span class="num">%d</span>%s</h2>' % (n, n, title))
def h3(t):
    S.append('<h3>%s</h3>' % t)
def p(t):
    S.append('<p>%s</p>' % t)
def raw(t):
    S.append(t)
def brk():
    S.append('<div class="pb"></div>')

exec(open(os.path.join(HERE, 'contenido.py')).read())

doc = '<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>E/S e interrupciones · Guía corregida</title><style>%s</style></head><body>%s</body></html>' % (CSS, '\n'.join(S))
os.makedirs('/tmp/build', exist_ok=True)
open('/tmp/build/guia_es.html', 'w').write(doc)
print('ok', len(doc))
