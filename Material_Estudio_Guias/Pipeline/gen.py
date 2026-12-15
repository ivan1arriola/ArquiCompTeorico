# Genera la guía de pipeline corregida (HTML -> PDF con Chromium).
import html, math

STAGE_CLASS = {
    'F': 'sf', 'IF': 'sf', 'D': 'sd', 'ID': 'sd', 'DE': 'sd', 'R': 'sr', 'E': 'se', 'EX': 'se',
    'W': 'sw', 'WB': 'sw', 'MEM': 'sm', 'ME': 'sm', 'B': 'sb', 'NOP': 'sb', '-': 'sb', 'X': 'sx',
}

def grid(ncols, rows, caption=None, first='Instrucción', start=1):
    """rows: list of (label, {col: token}). token 'E!' = resaltado de conflicto."""
    h = ['<table class="pg"><thead><tr><th class="lab">%s</th>' % first]
    h += ['<th>%d</th>' % c for c in range(start, start + ncols)]
    h.append('</tr></thead><tbody>')
    for label, cells in rows:
        h.append('<tr><td class="lab">%s</td>' % label)
        for c in range(start, start + ncols):
            t = cells.get(c, '')
            hl = t.endswith('!')
            t = t.rstrip('!')
            cls = STAGE_CLASS.get(t, '') + (' hl' if hl else '')
            h.append('<td class="%s">%s</td>' % (cls.strip(), html.escape(t)))
        h.append('</tr>')
    h.append('</tbody></table>')
    if caption:
        h.append('<p class="cap">%s</p>' % caption)
    return ''.join(h)

def seq(start, stages):
    return {start + i: s for i, s in enumerate(stages)}

FDREW = ['F', 'D', 'R', 'E', 'W']
MIPS = ['IF', 'ID', 'EX', 'MEM', 'WB']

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

# ---------------- SVGs ----------------
def svg_lavanderia():
    W, H = 640, 190
    x0, sc = 70, 2.6  # px por minuto
    rows = [('Lavar', 30, '#3b6ea5', [(0, 'A'), (40, 'B'), (80, 'C'), (120, 'D')]),
            ('Secar', 40, '#2a8a7f', [(30, 'A'), (70, 'B'), (110, 'C'), (150, 'D')]),
            ('Doblar', 20, '#b8862b', [(70, 'A'), (110, 'B'), (150, 'C'), (190, 'D')])]
    s = ['<svg viewBox="0 0 %d %d" class="fig">' % (W, H)]
    for t in range(0, 211, 30):
        x = x0 + t * sc
        s.append('<line x1="%g" y1="15" x2="%g" y2="150" stroke="#ddd"/>' % (x, x))
        s.append('<text x="%g" y="165" class="ax" text-anchor="middle">%d</text>' % (x, t))
    s.append('<text x="%g" y="182" class="ax" text-anchor="end">minutos</text>' % (x0 + 210 * sc))
    for i, (name, d, col, items) in enumerate(rows):
        y = 22 + i * 44
        s.append('<text x="5" y="%d" class="lb">%s (%d)</text>' % (y + 18, name, d))
        for st, lab in items:
            s.append('<rect x="%g" y="%d" width="%g" height="26" rx="4" fill="%s"/>' % (x0 + st * sc + 1, y, d * sc - 2, col))
            s.append('<text x="%g" y="%d" class="in" text-anchor="middle">%s</text>' % (x0 + (st + d / 2) * sc, y + 17, lab))
    for t, lab in [(90, 'A lista'), (130, 'B'), (170, 'C'), (210, 'D')]:
        s.append('<text x="%g" y="12" class="ax" text-anchor="middle" fill="#b33">▼ %s</text>' % (x0 + t * sc - 2, lab))
    s.append('</svg>')
    return ''.join(s)

def svg_8086():
    return '''<svg viewBox="0 0 590 150" class="fig">
<defs><marker id="ar" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#334"/></marker></defs>
<text x="20" y="72" class="lb">Instrucción</text>
<line x1="105" y1="68" x2="160" y2="68" stroke="#334" stroke-width="2" marker-end="url(#ar)"/>
<rect x="162" y="45" width="110" height="46" rx="6" fill="#3b6ea5"/><text x="217" y="73" class="in" text-anchor="middle">Fetch</text>
<line x1="272" y1="68" x2="330" y2="68" stroke="#334" stroke-width="2" marker-end="url(#ar)"/>
<text x="301" y="60" class="ax" text-anchor="middle">instrucción</text>
<rect x="332" y="45" width="110" height="46" rx="6" fill="#c8682a"/><text x="387" y="73" class="in" text-anchor="middle">Execute</text>
<line x1="442" y1="68" x2="500" y2="68" stroke="#334" stroke-width="2" marker-end="url(#ar)"/>
<text x="505" y="72" class="lb">Resultado</text>
<path d="M200,45 C200,15 235,15 235,45" fill="none" stroke="#999" stroke-dasharray="4 3" marker-end="url(#ar)"/><text x="217" y="14" class="ax" text-anchor="middle">Espera</text>
<path d="M370,45 C370,15 405,15 405,45" fill="none" stroke="#999" stroke-dasharray="4 3" marker-end="url(#ar)"/><text x="387" y="14" class="ax" text-anchor="middle">Espera</text>
<path d="M387,91 C387,135 217,135 217,93" fill="none" stroke="#b33" stroke-width="1.6" marker-end="url(#ar)"/><text x="302" y="128" class="ax" text-anchor="middle" fill="#b33">Nueva dirección (salto)</text>
<line x1="217" y1="93" x2="150" y2="125" stroke="#b33" stroke-dasharray="3 2"/><text x="120" y="140" class="ax" fill="#b33">Descarte</text>
</svg>'''

def svg_mips():
    boxes = [('PC', 10, 50, '#556'), ('Memoria de\ninstrucciones', 70, 90, '#3b6ea5'), ('IF/ID', 175, 36, '#999'),
             ('Banco de\nregistros', 225, 80, '#2a8a7f'), ('ID/EX', 320, 36, '#999'), ('ALU', 370, 60, '#c8682a'),
             ('EX/MEM', 445, 44, '#999'), ('Memoria\nde datos', 503, 80, '#b8862b'), ('MEM/WB', 598, 46, '#999')]
    s = ['<svg viewBox="0 0 660 170" class="fig"><defs><marker id="a2" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#334"/></marker></defs>']
    for i, (t, x, w, c) in enumerate(boxes):
        hgt = 100 if c == '#999' else 60
        y = 30 if c == '#999' else 50
        s.append('<rect x="%d" y="%d" width="%d" height="%d" rx="5" fill="%s"/>' % (x, y, w, hgt, c))
        lines = t.split('\n')
        for j, l in enumerate(lines):
            s.append('<text x="%g" y="%g" class="in %s" text-anchor="middle">%s</text>' % (x + w / 2, 80 + (j - (len(lines) - 1) / 2) * 12 + 3, 'tiny' if c == '#999' else 'sm', l))
        if i < len(boxes) - 1:
            nx = boxes[i + 1][1]
            s.append('<line x1="%d" y1="80" x2="%d" y2="80" stroke="#334" stroke-width="1.5" marker-end="url(#a2)"/>' % (x + w, nx - 1))
    for lab, x0, x1 in [('IF', 10, 170), ('ID', 175, 315), ('EX', 320, 440), ('MEM', 445, 593), ('WB', 598, 650)]:
        s.append('<text x="%g" y="20" class="lb" text-anchor="middle">%s</text>' % ((x0 + x1) / 2, lab))
    s.append('<path d="M644,130 L644,160 L265,160 L265,111" fill="none" stroke="#2a7a3a" stroke-width="1.6" marker-end="url(#a2)"/>')
    s.append('<text x="450" y="155" class="ax" fill="#2a7a3a">WB escribe el banco de registros</text>')
    s.append('</svg>')
    return ''.join(s)

def svg_speedup():
    W, H, x0, y0 = 600, 230, 50, 195
    nmax = 100
    def X(n): return x0 + n / nmax * 520
    def Y(s): return y0 - s / 10 * 175
    s = ['<svg viewBox="0 0 %d %d" class="fig">' % (W, H)]
    for v in range(0, 11, 2):
        s.append('<line x1="%d" y1="%g" x2="%d" y2="%g" stroke="#eee"/><text x="%d" y="%g" class="ax" text-anchor="end">%d</text>' % (x0, Y(v), x0 + 520, Y(v), x0 - 6, Y(v) + 4, v))
    for n in range(0, 101, 20):
        s.append('<text x="%g" y="%d" class="ax" text-anchor="middle">%d</text>' % (X(n), y0 + 16, n))
    s.append('<text x="%d" y="%d" class="ax" text-anchor="middle">n (instrucciones)</text>' % (x0 + 260, y0 + 32))
    s.append('<text x="12" y="20" class="ax">S</text>')
    cols = {3: '#2a8a7f', 5: '#3b6ea5', 10: '#c8682a'}
    for k, c in cols.items():
        pts = ' '.join('%g,%g' % (X(n), Y(n * k / (n + k - 1))) for n in range(1, nmax + 1))
        s.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="2.2"/>' % (pts, c))
        s.append('<line x1="%d" y1="%g" x2="%d" y2="%g" stroke="%s" stroke-dasharray="4 3"/>' % (x0, Y(k), x0 + 520, Y(k), c))
        s.append('<text x="%d" y="%g" class="ax" fill="%s">k = %d</text>' % (x0 + 525, Y(k) + 4, c, k))
    s.append('</svg>')
    return ''.join(s)

def svg_forwarding():
    return '''<svg viewBox="0 0 620 175" class="fig"><defs><marker id="a3" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#334"/></marker>
<marker id="a4" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#b33"/></marker></defs>
<rect x="20" y="60" width="100" height="56" rx="6" fill="#2a8a7f"/><text x="70" y="85" class="in sm" text-anchor="middle">Banco de</text><text x="70" y="99" class="in sm" text-anchor="middle">registros</text>
<rect x="150" y="60" width="40" height="56" rx="4" fill="#999"/><text x="170" y="92" class="in sm" text-anchor="middle">ID/EX</text>
<polygon points="225,50 260,62 260,114 225,126" fill="#556"/><text x="242" y="92" class="in sm" text-anchor="middle">MUX</text>
<rect x="295" y="60" width="70" height="56" rx="6" fill="#c8682a"/><text x="330" y="92" class="in" text-anchor="middle">ALU</text>
<rect x="400" y="60" width="50" height="56" rx="4" fill="#999"/><text x="425" y="92" class="in sm" text-anchor="middle">EX/MEM</text>
<rect x="485" y="60" width="50" height="56" rx="4" fill="#999"/><text x="510" y="92" class="in sm" text-anchor="middle">MEM/WB</text>
<line x1="120" y1="88" x2="148" y2="88" stroke="#334" stroke-width="1.5" marker-end="url(#a3)"/>
<line x1="190" y1="88" x2="223" y2="88" stroke="#334" stroke-width="1.5" marker-end="url(#a3)"/>
<line x1="260" y1="88" x2="293" y2="88" stroke="#334" stroke-width="1.5" marker-end="url(#a3)"/>
<line x1="365" y1="88" x2="398" y2="88" stroke="#334" stroke-width="1.5" marker-end="url(#a3)"/>
<line x1="450" y1="88" x2="483" y2="88" stroke="#334" stroke-width="1.5" marker-end="url(#a3)"/>
<path d="M425,60 L425,30 L235,30 L235,52" fill="none" stroke="#b33" stroke-width="2" marker-end="url(#a4)"/>
<text x="330" y="24" class="ax" text-anchor="middle" fill="#b33">camino 1: resultado en EX/MEM (instrucción anterior)</text>
<path d="M510,116 L510,150 L240,150 L240,124" fill="none" stroke="#b33" stroke-width="2" marker-end="url(#a4)"/>
<text x="380" y="166" class="ax" text-anchor="middle" fill="#b33">camino 2: resultado en MEM/WB (dos instrucciones antes)</text>
<text x="575" y="92" class="ax">→ WB</text>
</svg>'''

def svg_fsm():
    st = [('Fuerte NT', 'predice NT', '#b33'), ('Débil NT', 'predice NT', '#d77'), ('Débil T', 'predice T', '#6a6'), ('Fuerte T', 'predice T', '#2a7a3a')]
    s = ['<svg viewBox="0 0 640 170" class="fig"><defs><marker id="a5" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#334"/></marker></defs>']
    xs = [80, 240, 400, 560]
    for (n, p, c), x in zip(st, xs):
        s.append('<ellipse cx="%d" cy="85" rx="62" ry="32" fill="%s"/>' % (x, c))
        s.append('<text x="%d" y="82" class="in sm" text-anchor="middle">%s</text><text x="%d" y="97" class="in sm" text-anchor="middle">%s</text>' % (x, n, x, p))
    for i in range(3):
        a, b = xs[i], xs[i + 1]
        s.append('<path d="M%d,62 Q%d,25 %d,62" fill="none" stroke="#2a7a3a" stroke-width="1.6" marker-end="url(#a5)"/>' % (a + 30, (a + b) / 2, b - 30))
        s.append('<text x="%d" y="36" class="ax" text-anchor="middle" fill="#2a7a3a">T</text>' % ((a + b) / 2))
        s.append('<path d="M%d,108 Q%d,145 %d,108" fill="none" stroke="#b33" stroke-width="1.6" marker-end="url(#a5)"/>' % (b - 30, (a + b) / 2, a + 30))
        s.append('<text x="%d" y="142" class="ax" text-anchor="middle" fill="#b33">NT</text>' % ((a + b) / 2))
    s.append('<text x="18" y="160" class="ax" fill="#b33">NT en Fuerte NT: se queda</text><text x="622" y="160" class="ax" text-anchor="end" fill="#2a7a3a">T en Fuerte T: se queda</text>')
    s.append('<line x1="320" y1="40" x2="320" y2="130" stroke="#334" stroke-dasharray="5 4"/><text x="320" y="165" class="ax" text-anchor="middle">frontera de la predicción</text>')
    s.append('</svg>')
    return ''.join(s)

def svg_bht():
    return '''<svg viewBox="0 0 620 190" class="fig"><defs><marker id="a6" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#334"/></marker></defs>
<rect x="15" y="65" width="120" height="40" rx="5" fill="#3b6ea5"/><text x="75" y="83" class="in sm" text-anchor="middle">Dirección del</text><text x="75" y="96" class="in sm" text-anchor="middle">salto (PC)</text>
<line x1="135" y1="85" x2="200" y2="85" stroke="#334" stroke-width="1.5" marker-end="url(#a6)"/><text x="167" y="78" class="ax" text-anchor="middle">índice</text>
<g font-size="10">
<rect x="202" y="20" width="200" height="130" fill="#fff" stroke="#334"/>
<rect x="202" y="20" width="200" height="22" fill="#223a5e"/><text x="250" y="35" fill="#fff" class="sm" text-anchor="middle">Dir. salto</text><text x="350" y="35" fill="#fff" class="sm" text-anchor="middle">Historia (2 bits)</text>
<line x1="300" y1="20" x2="300" y2="150" stroke="#334"/>
<text x="250" y="60" class="ax" text-anchor="middle">0x0104</text><text x="350" y="60" class="ax" text-anchor="middle">Fuerte T</text>
<rect x="203" y="70" width="198" height="24" fill="#fde9c8"/><text x="250" y="86" class="ax" text-anchor="middle">0x0130</text><text x="350" y="86" class="ax" text-anchor="middle">Débil NT</text>
<text x="250" y="112" class="ax" text-anchor="middle">0x01A8</text><text x="350" y="112" class="ax" text-anchor="middle">Débil T</text>
<text x="250" y="138" class="ax" text-anchor="middle">…</text><text x="350" y="138" class="ax" text-anchor="middle">…</text>
</g>
<line x1="402" y1="82" x2="455" y2="82" stroke="#334" stroke-width="1.5" marker-end="url(#a6)"/>
<rect x="457" y="62" width="150" height="40" rx="5" fill="#2a8a7f"/><text x="532" y="80" class="in sm" text-anchor="middle">Predicción → el Fetch</text><text x="532" y="93" class="in sm" text-anchor="middle">sigue ese camino</text>
<path d="M532,102 L532,163 L300,163 L300,152" fill="none" stroke="#b33" stroke-width="1.5" marker-end="url(#a6)"/>
<text x="430" y="181" class="ax" text-anchor="middle" fill="#b33">al resolverse el salto: se actualiza la entrada</text>
</svg>'''

# ---------------- contenido ----------------
S = []
def sec(n, title):
    S.append('<h2 id="s%d"><span class="num">%d</span>%s</h2>' % (n, n, title))
def p(t):
    S.append('<p>%s</p>' % t)
def raw(t):
    S.append(t)
def brk():
    S.append('<div class="pb"></div>')

# Portada
raw('''<div class="cover">
<div class="kick">ARQUITECTURA DE COMPUTADORAS · FING · UDELAR</div>
<h1>Pipeline</h1>
<div class="sub">Guía corregida: primero el diagrama o la tabla, después la explicación</div>
<p class="cv">Versión revisada de la guía integral de pipeline. Cada afirmación se contrastó con la Nota de Teórico 18 (v4.3c, 2025), la clase 19 de OpenFING (2022), las soluciones oficiales de exámenes y parciales y el Práctico 12 (2025). Cubre todas las preguntas de pipeline del <i>Banco de preguntas y problemas de exámenes</i> (versión del 14/12/2026).</p>
''')
raw(table(['Qué se corrigió respecto a la versión anterior', 'Dónde'], [
    ['Las instrucciones del problema de febrero de 2013 estaban mal copiadas. Ahora está la letra exacta y el diagrama oficial completo (15 ciclos).', '§13'],
    ['El código del delay slot ya no se atribuye a la clase 19: es una ilustración de la idea que da la clase.', '§16'],
    ['La predicción "según la condición" se describe como en la Nota y en las soluciones oficiales (tipo de condición en el opcode), sin agregar la dirección del salto.', '§17'],
    ['El resumen <i>2026_notas_teoricas_segundo_parcial.pdf</i> se identifica como material de estudiantes, no oficial.', '§22'],
    ['Se agregaron: condiciones de máxima eficiencia (jul/2024), hazards estructurales en MIPS (parcial 2023), salto incondicional resuelto en D, todas las soluciones de RAW y de hazard estructural de las soluciones oficiales.', '§7, §9, §11, §14'],
], 'small'))
raw('</div>')
brk()

# 1
sec(1, 'Mapa de la guía y cómo se usa')
raw(table(['Bloque', 'Qué tenés que poder hacer', 'Secciones'], [
    ['Fundamento', 'Explicar por qué sube el rendimiento (throughput) y no baja la latencia de una instrucción.', '2–3'],
    ['Modelos', 'Distinguir 8086 (2 etapas), F-D-R-E-W (curso), MIPS IF-ID-EX-MEM-WB y SPARC (4 etapas).', '4–5'],
    ['Aceleración', 'Calcular T<sub>sin</sub>, T<sub>con</sub> y S = nk/(n+k−1); dar las condiciones de máxima eficiencia.', '6–7'],
    ['Hazards', 'Clasificar estructural / datos / control, ubicarlos en el diagrama y dar soluciones.', '8–14'],
    ['Saltos', 'Explicar las 4 técnicas: prefetch del destino, múltiples flujos, salto demorado y predicción (incluida la BHT).', '15–17'],
    ['Examen', 'Resolver diagramas de ciclos, contestar las preguntas del banco y evitar errores típicos.', '18–21'],
]))
p('En cada sección aparece primero el esquema (diagrama de ciclos, tabla o figura) y después el texto que lo explica. Si una pregunta del examen pide "justificar", el esquema es lo que conviene dibujar en la hoja y el texto es lo que conviene escribir al lado.')
raw(box('warn', 'Dos modelos que no hay que mezclar', '<p>El curso usa un <b>modelo general F-D-R-E-W</b> (Fetch, Decode, Read, Execute, Write) y, por separado, el <b>pipeline MIPS IF-ID-EX-MEM-WB</b>. Cambian la etapa que lee registros, la que accede a memoria y la que resuelve el salto. Usá el modelo que nombra la letra.</p>'))
raw(table(['Jerarquía de fuentes', 'Rol'], [
    ['Nota de Teórico 18 · Pipeline (v4.3c, 2025)', 'Autoridad. Si algo difiere, manda la Nota.'],
    ['Soluciones oficiales de exámenes y parciales', 'Muestran qué se espera en la respuesta.'],
    ['OpenFING, teórico 2022, clase 19', 'Explicación oral e intuición.'],
    ['Stallings 8.ª ed. cap. 12 (bibliografía del curso); Hennessy &amp; Patterson ap. C (complementario, fuera de la bibliografía básica)', 'Complemento, marcado como tal.'],
], 'small'))

# 2
sec(2, 'Qué problema resuelve el pipeline')
raw(table(['Concepto', 'Qué mide', 'Qué hace el pipeline'], [
    ['Latencia', 'Tiempo desde que una instrucción entra hasta que termina.', 'No baja: en el caso ideal sigue siendo k ciclos.'],
    ['Rendimiento (throughput)', 'Instrucciones terminadas por unidad de tiempo.', '<b>Sube</b>: en régimen termina una instrucción por ciclo.'],
    ['Frecuencia de reloj', 'Ciclos por segundo.', 'No hace falta subirla para ganar rendimiento.'],
]))
p('Mejorar el rendimiento subiendo la frecuencia tiene un límite tecnológico: los circuitos CMOS consumen corriente (y generan calor) en cada transición, así que a mayor frecuencia más calor a disipar. El pipeline mejora el rendimiento <b>sin subir la frecuencia</b>, con la idea de la producción en cadena de Henry Ford: se divide el trabajo en tareas más simples que se hacen en paralelo sobre objetos distintos.')
raw(box('key', 'La idea que no hay que confundir', '<p>El pipeline no hace que una instrucción tarde menos. Hace que, con la cadena llena, termine una instrucción en cada ciclo. Se trabaja en paralelo sobre <b>instrucciones distintas</b>, no sobre una misma instrucción.</p>'))

# 3
sec(3, 'La lavandería: llenado, régimen y cuello de botella')
raw(svg_lavanderia())
raw('<p class="cap">Lavar 30 min, secar 40 min, doblar 20 min, cuatro cargas. Planificación de la Nota que demora el lavado para que termine junto con el secado anterior.</p>')
raw(table(['Magnitud', 'Valor', 'Por qué'], [
    ['Sin pipeline', '4 × 90 = <b>360 min</b> (6 h)', 'Cada carga hace 30 + 40 + 20 = 90 min, una tras otra.'],
    ['Con pipeline', '30 + 40·4 + 20 = <b>210 min</b> (3,5 h)', 'La secadora (40 min) marca el ritmo.'],
    ['Promedio del lote', '210 / 4 = <b>52,5 min</b> por carga', 'Incluye el llenado inicial.'],
    ['Régimen', '<b>1 carga cada 40 min</b>', 'La etapa más lenta fija la capacidad.'],
    ['Latencia de una carga', '90 min (o 100 min)', 'No mejora. Con la otra alternativa (lavar apenas se pueda y esperar la secadora) B, C y D tardan 100 min.'],
    ['Etapas iguales de 30 min', '1 carga cada 30 min', 'Sin esperas: funcionamiento óptimo.'],
    ['Un solo enchufe para lavar y secar', '1 carga cada <b>70 min</b>', 'Lavar y secar ya no son independientes: funcionan como una sola etapa de 30 + 40.'],
]))
p('La Nota saca de este ejemplo las condiciones del pipeline: las etapas deben <b>durar lo mismo</b> y ser <b>independientes</b> (sin otro vínculo que el de fin a comienzo). Si una dura más, es el cuello de botella. Si dos comparten un recurso, dejan de poder trabajar en paralelo. Más etapas dan más rendimiento, pero cuanto más se subdivide el trabajo más difícil es que las etapas sigan siendo iguales e independientes.')

# 4
sec(4, 'Pipelines reales y modelos del curso')
raw(table(['Procesador', 'Etapas', 'Lo que hay que recordar'], [
    ['Intel 8086', 'Fetch · Execute', 'Pipeline simple. CISC: instrucciones de largo variable (el Fetch puede necesitar varios accesos) y Execute de duración variable. Hay esperas en ambas etapas y un salto obliga a descartar lo leído.'],
    ['Modelo general del curso', 'F · D · R · E · W', 'El que usa la Nota para explicar los hazards.'],
    ['MIPS (Stanford)', 'IF · ID · EX · MEM · WB', 'Todas las instrucciones recorren las 5 etapas aunque no las usen. Sin interlocks de hardware.'],
    ['SPARC (Berkeley)', 'Fetch · Execute · Memory · Store', 'Cuatro etapas: Execute decodifica y ejecuta (y calcula el destino de un salto relativo).'],
]))
raw(svg_8086())
raw('<p class="cap">Pipeline del 8086 según la Nota: las dos etapas pueden esperar, y un salto descarta lo leído y manda a hacer fetch en la nueva dirección.</p>')
raw(table(['Etapa F-D-R-E-W', 'Qué hace (Nota 18, §18.3.2)'], [
    ['F · Fetch', 'Lee la instrucción de memoria e incrementa el PC.'],
    ['D · Decode', 'Decodifica y activa las señales de control.'],
    ['R · Read', 'Mueve operandos en registros o inmediatos a los registros de trabajo de la ALU; los operandos en memoria se leen.'],
    ['E · Execute', 'Ejecuta la operación. En un salto condicional relativo evalúa la condición y calcula el destino.'],
    ['W · Write', 'Transfiere el resultado al registro destino o a memoria.'],
], 'small'))
raw(svg_mips())
raw('<p class="cap">Pipeline MIPS con sus registros de pipeline (IF/ID, ID/EX, EX/MEM, MEM/WB).</p>')
raw(table(['Etapa MIPS', 'Qué hace (Nota 18, §18.3.3)'], [
    ['IF · Instruction Fetch', 'Lee la instrucción e incrementa el PC.'],
    ['ID · Decode / Register Fetch', 'Decodifica, lee los registros. <b>En un salto condicional verifica la condición y calcula el destino.</b>'],
    ['EX · Execute', 'Opera en la ALU; en load/store calcula la dirección de memoria.'],
    ['MEM · Memory', 'Lee o escribe la memoria de datos (solo LOAD y STORE la usan de verdad).'],
    ['WB · Write Back', 'Escribe el resultado en el registro destino.'],
], 'small'))
p('MIPS eligió que todas las instrucciones pasen por las cinco etapas porque no tiene mecanismos de hardware para saltear una etapa. La Nota expande la sigla como <i>Microprocessor without Interlocks Pipeline Stages</i>. Ojo: "MIPS" también es la métrica "millones de instrucciones por segundo"; acá es la arquitectura.')

# 5
sec(5, 'Diagrama de ciclos ideal y registros de pipeline')
raw(grid(10, [('Instr. %d' % i, seq(i, FDREW)) for i in range(1, 7)], 'Cada fila es una instrucción y cada columna un ciclo de reloj (Nota 18, §18.3.2).'))
raw(table(['Fase', 'Ciclos (k = 5)', 'Qué pasa'], [
    ['Llenado', '1 a 4', 'Las etapas se van ocupando; todavía no termina ninguna instrucción.'],
    ['Régimen', 'desde el 5', 'Hay una instrucción en cada etapa y termina una por ciclo.'],
    ['Vaciado', 'después del último F', 'Quedan etapas ocupadas hasta que termina la última.'],
]))
p('<b>Leer una columna</b> dice qué pasa a la vez en un ciclo. En el ciclo 5: la instrucción 1 está en W, la 2 en E, la 3 en R, la 4 en D y la 5 en F. Esa lectura vertical es la que sirve para encontrar hazards estructurales.')
p('Entre etapa y etapa hay <b>registros de pipeline</b> (en MIPS se nombran por las dos etapas que unen: IF/ID, ID/EX, EX/MEM, MEM/WB). No son visibles para el programa: llevan la instrucción, operandos, destino y señales de control de un ciclo al siguiente, hasta la etapa que los necesita.')

# 6
sec(6, 'Aceleración')
raw(table(['Magnitud', 'Fórmula (Nota 18, §18.4)', 'Por qué'], [
    ['Tiempo sin pipeline', 'T<sub>tot</sub> = n·k·T', 'Cada una de las n instrucciones recorre k etapas de duración T.'],
    ['Tiempo con pipeline', 'T<sub>tot</sub> = (n + k − 1)·T', 'n ciclos de Fetch y k − 1 más para completar la última.'],
    ['Aceleración', 'S = n·k / (n + k − 1)', 'Cociente de los dos tiempos.'],
    ['Límite', 'si n ≫ k, S → k', 'La ganancia máxima es el número de etapas.'],
]))
raw(svg_speedup())
raw('<p class="cap">S en función de n para k = 3, 5 y 10: la curva se acerca a k (línea punteada) cuando hay muchas instrucciones.</p>')
raw(table(['Ejemplo', 'T sin', 'T con', 'S'], [
    ['k = 5, n = 100', '500T', '104T', '500/104 ≈ 4,81'],
    ['k = 5, n = 12', '60T', '16T', '60/16 = 3,75'],
    ['k = 5, n = 4', '20T', '8T', '20/8 = 2,5'],
]))
p('El valor S = k no se alcanza en la práctica: los hazards, las etapas de distinta duración y el costo de los registros de pipeline lo bajan. <i>Complemento (Stallings / H&amp;P):</i> si las etapas no duran lo mismo, el período de reloj tiene que alcanzar para la etapa más lenta más la sobrecarga de los registros de pipeline.')

# 7
sec(7, 'Condiciones para un pipeline de máxima eficiencia')
raw(table(['Condición', 'Qué rompe si no se cumple', 'Ejemplo'], [
    ['Todas las etapas duran lo mismo (misma cantidad de ciclos de reloj).', 'La etapa más lenta pasa a ser el cuello de botella y las otras esperan.', 'La secadora de 40 min en la lavandería.'],
    ['Las etapas son independientes: no comparten hardware.', 'Hazard estructural.', 'Fetch y Read usando el mismo bus de memoria.'],
    ['Ninguna instrucción necesita un resultado que otra todavía no escribió.', 'Hazard de datos.', 'add r1,… seguido de sub …,r1,…'],
    ['El Fetch no depende de decodificar para saber dónde está la próxima instrucción.', 'Esperas en el Fetch; hazard de control con los saltos.', 'Largo variable del 8086 (CISC); saltos.'],
]))
p('Es la respuesta oficial de la <b>pregunta 2 b) del examen del 27/07/2024</b> (en el banco está en la sección de CPU, pág. 58): "las cinco etapas deberían durar lo mismo" y "deberían ser independientes entre sí: que dos etapas no necesiten el mismo hardware, que no se necesite un resultado anterior aún no escrito, que el fetch no dependa de decodificar para saber el largo de la instrucción". La parte a) de esa pregunta pide las cinco etapas F-D-R-E-W de la §4.')
brk()

# 8
sec(8, 'Los tres tipos de hazards')
raw(table(['Tipo', 'Causa (Nota 18, §18.5)', 'Pregunta para detectarlo', 'Consecuencia si no se trata'], [
    ['<b>Estructural</b>', 'Conflicto de hardware entre dos o más etapas para alguna combinación de instrucciones.', '¿Qué recurso quieren usar en el mismo ciclo?', 'No se puede hacer todo en paralelo: hay que esperar o agregar hardware.'],
    ['<b>De datos</b>', 'Dependencias de datos entre instrucciones que están en el pipeline.', '¿Qué registro se lee y se escribe, y en qué ciclo?', 'Se lee un valor viejo: resultado incorrecto.'],
    ['<b>De control</b>', 'Saltos u otras modificaciones del IP/PC.', '¿El Fetch ya trajo instrucciones del camino equivocado?', 'Hay que descartar (vaciar) instrucciones ya iniciadas.'],
]))
p('<i>Hazard</i> se traduce como obstáculo o peligro: cualquier situación que impide el funcionamiento óptimo del pipeline. El ejemplo más simple es el salto, que invalida el Fetch ya hecho de la instrucción siguiente.')
raw(box('key', 'Regla de clasificación', '<p>"Dos etapas quieren la misma memoria o ALU" → estructural. "La segunda necesita un valor de la primera" → de datos. "No sé qué instrucción viene después del salto" → de control.</p>'))

# 9
sec(9, 'Hazards estructurales')
raw('<h3>En el modelo F-D-R-E-W (Nota 18, §18.5.1)</h3>')
raw(grid(8, [('Instr. 1', {1: 'F', 2: 'D', 3: 'R!', 4: 'E!', 5: 'W'}), ('Instr. 2', seq(2, FDREW)),
             ('Instr. 3', {3: 'F!', 4: 'D', 5: 'R', 6: 'E', 7: 'W'}), ('Instr. 4', {4: 'F!', 5: 'D', 6: 'R', 7: 'E', 8: 'W'})],
            'Ciclo 3: R de la instr. 1 (operando en memoria) y F de la 3 usan el bus de memoria. Ciclo 4: E de la 1 usa la ALU y F de la 4 la usaría para calcular PC + 4.'))
raw('<h3>En el pipeline MIPS (solución oficial del parcial del 22/11/2023 y Práctico 12 c)</h3>')
raw(grid(8, [('inst 1', {1: 'IF', 2: 'ID', 3: 'EX!', 4: 'MEM!', 5: 'WB'}), ('inst 2', seq(2, MIPS)),
             ('inst 3', {3: 'IF!', 4: 'ID', 5: 'EX', 6: 'MEM', 7: 'WB'}), ('inst 4', {4: 'IF!', 5: 'ID', 6: 'EX', 7: 'MEM', 8: 'WB'})],
            'T3: IF de la inst 3 usa la ALU para el nuevo PC mientras EX de la inst 1 también la usa. T4: IF de la inst 4 lee memoria mientras MEM de la inst 1 accede a memoria.', first='Instrucción'))
raw(table(['Conflicto', 'Ciclo F-D-R-E-W', 'Ciclo MIPS', 'Solución con hardware'], [
    ['Memoria / bus compartido', '3 (R de 1 con F de 3)', 'T4 (MEM de 1 con IF de 4)', 'Arquitectura <b>Harvard</b>: memorias (y buses) separadas para instrucciones y datos; o otro puerto de memoria.'],
    ['ALU compartida', '4 (E de 1 con F de 4)', 'T3 (EX de 1 con IF de 3)', '<b>Sumador independiente</b> para calcular la dirección de la próxima instrucción.'],
]))
raw(table(['Soluciones generales', 'Fuente'], [
    ['<b>Esperar</b>: detectar el hazard y detener una etapa, o meter NOP ("burbuja"). No agrega hardware, pero no es óptimo.', 'Nota 18; ex. 26/07/2014'],
    ['<b>Agregar hardware</b>: Harvard, otro puerto de memoria, sumador propio para el PC.', 'Nota 18; ex. 26/07/2014'],
    ['<b>Diseñar el set de instrucciones</b> para que el conflicto no se produzca.', 'Solución oficial ex. 26/07/2014'],
    ['<b>Combinar</b>: hardware para los casos comunes, espera para los poco comunes.', 'Nota 18'],
], 'small'))
p('En el examen no alcanza con escribir "hay un hazard estructural": nombrá las dos etapas, el ciclo en que coinciden, el recurso compartido y la solución que elimina ese conflicto. Otro ejemplo oficial (dic/2011): con un único bus de memoria no se puede hacer el Fetch de una instrucción y escribir un dato en memoria al mismo tiempo.')

# 10
sec(10, 'Hazards de datos: RAW, WAR y WAW')
raw(table(['Tipo', 'Nombre (Nota 18)', 'Qué pasa', 'Ejemplo (destino primero)', '¿En el pipeline en orden?'], [
    ['<b>RAW</b>', 'Read After Write · "dependencia"', 'Una instrucción posterior lee un operando que una anterior todavía no escribió.', 'add r1, r2, r3<br>sub r4, r1, r3', '<b>Sí</b>: es el que aparece.'],
    ['<b>WAR</b>', 'Write After Read · "anti-dependencia"', 'Una posterior escribe un registro que una anterior todavía no leyó.', 'add r3, r1, r2<br>add r1, r4, r5', 'No: Write está siempre después de Read. Aparece con ejecución fuera de orden.'],
    ['<b>WAW</b>', 'Write After Write · "dependencia de salida"', 'Una anterior escribe un registro después que una posterior que escribe el mismo registro.', 'mul r1, r2, r3<br>add r1, r4, r5', 'No, por la misma razón. Aparece fuera de orden.'],
], 'small'))
p('Para analizar dependencias, anotá para cada instrucción qué registros <b>lee</b> y cuál <b>escribe</b>. En el formato de tres operandos de los ejemplos, el primero es el destino y los otros dos son fuentes. (En la Nota hay una errata: el tercer tipo aparece titulado "WAR (Write After Write)"; es WAW.)')
p('WAR y WAW con emisión fuera de orden, register renaming y ventana de instrucciones son del tema superescalares (parcial 2024 P4 y parcial 2026 P2), no del pipeline básico.')

# 11
sec(11, 'Resolver un RAW paso a paso')
raw('<pre class="code">add r1, r2, r3   ; escribe r1\nsub r4, r1, r5   ; lee r1</pre>')
raw('<h3>Sin detener el pipeline: el valor leído es viejo</h3>')
raw(grid(8, [('add', {1: 'F', 2: 'D', 3: 'R', 4: 'E', 5: 'W!'}), ('sub', {2: 'F', 3: 'D', 4: 'R!', 5: 'E', 6: 'W'})],
            'SUB lee r1 en R (ciclo 4), pero ADD lo escribe recién en W (ciclo 5).'))
raw('<h3>Con espera: dos burbujas en F-D-R-E-W</h3>')
raw(grid(8, [('add', seq(1, FDREW)), ('sub', {2: 'F', 3: 'D', 4: 'B', 5: 'B', 6: 'R', 7: 'E', 8: 'W'})],
            'B = burbuja. R de SUB pasa al ciclo 6, después del W de ADD (ciclo 5).'))
raw('<h3>Con espera en MIPS: tres ciclos</h3>')
raw(grid(9, [('add', seq(1, MIPS)), ('sub', {2: '-', 3: '-', 4: '-', 5: 'IF', 6: 'ID', 7: 'EX', 8: 'MEM', 9: 'WB'})],
            'MIPS lee registros en ID y escribe en WB: ID de SUB tiene que quedar en el ciclo siguiente al WB de ADD. Es la convención de las soluciones oficiales (feb/2013 y dic/2011).'))
raw(table(['Solución del RAW', 'Cómo funciona', 'Quién la hace', 'Fuente'], [
    ['<b>Esperar (stall / burbuja)</b>', 'Lógica que detecta el hazard y detiene el pipeline hasta que el operando se escribió.', 'Hardware', 'Nota 18; ex. 20/12/2018; parcial 2019'],
    ['<b>Insertar NOP</b>', 'El compilador pone suficientes NOP entre las dos instrucciones.', 'Compilador', 'Parcial 2019; ex. 22/02/2013'],
    ['<b>Register forwarding</b>', 'Se propaga el resultado a las etapas tempranas apenas está, sin esperar a Write.', 'Hardware', 'Nota 18; ex. 20/12/2018; parciales 2019 y 2025'],
    ['<b>Ejecución fuera de orden</b>', 'Se ejecutan antes otras instrucciones independientes mientras se espera el dato.', 'Hardware (avanzado)', 'Nota 18'],
]))
p('El número de burbujas depende de qué etapa lee y cuál escribe: dos en F-D-R-E-W, tres en MIPS sin forwarding. No memorices "RAW = dos NOP".')
brk()

# 12
sec(12, 'Forwarding (adelantamiento de registros)')
raw(svg_forwarding())
raw('<p class="cap">El MUX elige entre el valor leído del banco de registros y un resultado adelantado desde EX/MEM o MEM/WB.</p>')
raw(grid(8, [('add r1,r2,r3', seq(1, MIPS)), ('sub r4,r1,r5', seq(2, MIPS))],
            'Con forwarding SUB no espera: en el ciclo 4 su EX recibe el resultado de ADD desde EX/MEM.', first=''))
p('<b>Nota 18:</b> el register forwarding "consiste en propagar hacia las etapas tempranas del pipeline los resultados apenas estén disponibles, sin necesidad de esperar a que culmine la etapa de Write. La etapa de Read podrá leer el operando desde el registro indicado o desde la salida de la ALU directamente, en función de la lógica de control".')
p('<b>Solución oficial del parcial 2025</b> (MIPS): "los resultados de las etapas EX/MEM y MEM/WB se copian a la entrada de la ALU, y de esta forma están disponibles en etapas anteriores del pipeline para las instrucciones siguientes". La clase 19 lo describe como realimentar la salida de la ALU a su entrada.')
raw(box('note', 'Complemento bibliográfico (H&amp;P)', '<p>El forwarding solo adelanta un valor que ya está calculado. Si el dato sale de memoria (un LOAD seguido de su uso), en MIPS sigue haciendo falta un ciclo de espera. Esto no está en la Nota: mencionalo solo como matiz.</p>'))

# 13
sec(13, 'Problema resuelto: examen del 22/02/2013, pregunta 3')
raw(box('q', 'Letra', '<p>Considere el pipeline del procesador MIPS visto en clase (etapas IF, ID, EX, MEM, WB):</p><pre class="code">ADD   $1, $3, $8   ; $1 = $3 + $8\nLB    $2, 0($1)    ; $2 = byte en la dirección $1\nOR    $1, $3, $8   ; $1 = $3 OR $8\nADDU  $2, $1, $6   ; $2 = $1 + $6\nAND   $5, $6, $7   ; $5 = $6 AND $7</pre><p>Realice un diagrama de tiempos mostrando para cada período de reloj en qué etapa del pipeline se encuentra cada instrucción, mostrando claramente los hazards que se produzcan e indicando su tipo.</p>'))
raw('<h3>Paso 1 · Qué lee y qué escribe cada instrucción</h3>')
raw(table(['Instrucción', 'Lee', 'Escribe', 'Depende de'], [
    ['ADD $1,$3,$8', '$3, $8', '$1', '—'],
    ['LB $2,0($1)', '$1', '$2', '<b>ADD (RAW en $1)</b>'],
    ['OR $1,$3,$8', '$3, $8', '$1', '— (WAR con LB en $1: no es problema en orden)'],
    ['ADDU $2,$1,$6', '$1, $6', '$2', '<b>OR (RAW en $1)</b>; WAW con LB en $2: no es problema en orden'],
    ['AND $5,$6,$7', '$6, $7', '$5', '—'],
]))
raw('<h3>Paso 2 · Diagrama (solución oficial)</h3>')
raw(grid(15, [('ADD', seq(1, MIPS)),
              ('LB', {2: '-', 3: '-', 4: '-', 5: 'IF', 6: 'ID', 7: 'EX', 8: 'MEM', 9: 'WB'}),
              ('OR', seq(6, MIPS)),
              ('ADDU', {7: '-', 8: '-', 9: '-', 10: 'IF', 11: 'ID', 12: 'EX', 13: 'MEM', 14: 'WB'}),
              ('AND', seq(11, MIPS))],
            '"-" = ciclo perdido (equivale a un NOP). Total: 15 ciclos, contra 9 si no hubiera hazards.', first='Ciclo'))
raw('<h3>Paso 3 · Respuesta</h3>')
p('<b>Hazard de datos RAW entre ADD y LB en el registro $1</b>: LB lee $1 en ID y ADD lo escribe recién en WB (ciclo 5). Hay que insertar 3 NOP después de ADD para que el ID de LB quede en el ciclo 6.')
p('<b>Hazard de datos RAW entre OR y ADDU en el registro $1</b>: OR escribe $1 en WB (ciclo 10). Hay que insertar 3 NOP después de OR para que el ID de ADDU quede en el ciclo 11.')
p('No hay hazard por WAR (LB lee $1 y OR lo escribe después) ni por WAW (LB y ADDU escriben $2) porque el pipeline es en orden y Write está siempre después de Read. AND no depende de nadie y entra en cuanto el Fetch queda libre. No se piden saltos ni forwarding: la solución oficial asume MIPS sin forwarding.')

# 14
sec(14, 'Hazards de control')
raw('<h3>Salto incondicional: se identifica en D (F-D-R-E-W)</h3>')
raw(grid(8, [('JMP', seq(1, FDREW)), ('i + 1', {2: 'F', 3: 'X'}), ('destino', {3: 'F', 4: 'D', 5: 'R', 6: 'E', 7: 'W'})],
            'En el ciclo 2 D reconoce el salto: se descarta la instrucción ya buscada (X) y el Fetch sigue en el destino. Se pierde 1 ciclo.'))
raw('<h3>Salto condicional: se resuelve en E (F-D-R-E-W)</h3>')
raw(grid(9, [('BEQ', seq(1, FDREW)), ('i + 1', {2: 'F', 3: 'D', 4: 'R', 5: 'X'}), ('i + 2', {3: 'F', 4: 'D', 5: 'X'}),
             ('i + 3', {4: 'F', 5: 'X'}), ('destino', seq(5, FDREW))],
            'E evalúa la condición en el ciclo 4. Si el salto se toma, se descartan i+1, i+2 e i+3: se pierden 3 ciclos.'))
raw(table(['Modelo', 'Dónde se conoce el salto', 'Instrucciones a descartar si se toma'], [
    ['F-D-R-E-W, incondicional', 'D (Nota 18, §18.3.2)', '1'],
    ['F-D-R-E-W, condicional', 'E', '3'],
    ['MIPS, condicional', 'ID (Nota 18, §18.3.3)', '1'],
    ['8086', 'Execute', 'lo leído en el Fetch (completado o en curso)'],
]))
p('La etapa de Fetch asume por defecto que la próxima instrucción es la siguiente en memoria. Eso <b>nunca</b> es correcto en un salto incondicional y <b>no siempre</b> en uno condicional. Cuando se descubre el salto, las instrucciones que ya entraron no pertenecen al flujo lógico y hay que vaciarlas. Cuanto antes se resuelve el salto, menos se descarta; por eso la penalización depende del modelo.')
p('La clase 19 agrega que los incondicionales se pueden resolver casi sin costo con una predecodificación en el Fetch, mientras que los condicionales normalmente se resuelven más adelante, en la ejecución.')

# 15
sec(15, 'Las cuatro técnicas contra los hazards de control')
raw(table(['Técnica', 'Cómo funciona', 'Hardware o compilador', 'Costo / límite', 'Origen'], [
    ['<b>Prefetch del destino</b>', 'Hace a la vez el Fetch de la siguiente en memoria y de la instrucción destino del salto. Al resolverse, descarta la que no corresponde.', 'Hardware', 'Accesos extra a memoria.', 'IBM 360'],
    ['<b>Múltiples flujos</b>', 'Duplica las etapas hasta la que decide el salto y avanza por los dos caminos. Al resolverse, vacía solo el flujo no elegido.', 'Hardware', 'Mucho hardware; propende a hazards estructurales; con saltos seguidos los caminos se multiplican.', 'IBM 370'],
    ['<b>Salto demorado</b>', 'Siempre se ejecuta la instrucción que sigue al salto (delay slot).', 'Compilador o programador de bajo nivel', 'Hay que encontrar una instrucción útil; si no, NOP.', 'RISC: primeros MIPS y SPARC'],
    ['<b>Predicción del salto</b>', 'Decide con un criterio si el salto condicional se toma y sigue el Fetch por ese camino.', 'Hardware', 'Si falla, hay que vaciar igual.', '—'],
], 'small'))
raw(table(['Si la pregunta pide…', 'Contestá'], [
    ['dos técnicas', 'Prefetch del destino y múltiples flujos (así contesta la solución oficial del parcial 2022), o salto demorado y predicción.'],
    ['si requieren asistencia del compilador (jul/2018)', 'Salto demorado <b>sí</b> (alguien tiene que llenar el delay slot). Predicción <b>no</b> (es hardware).'],
    ['por qué la predicción ayuda (mar/2015)', 'Decide qué rama seguir antes de ejecutar el salto; si acierta no hay que vaciar. En el peor caso (falla) queda igual que sin predecir.'],
]))

# 16
sec(16, 'Salto demorado: el delay slot')
raw(table(['Resultado del salto', 'Orden de ejecución'], [
    ['Tomado', 'salto → <b>instrucción del delay slot</b> → destino'],
    ['No tomado', 'salto → <b>instrucción del delay slot</b> → la que sigue al slot'],
]))
raw('<pre class="code">; Ilustración (no es código de la clase): recorrer un arreglo\nloop: ld   r2, 0(r1)     ; leer elemento actual\n      add  r3, r3, r2    ; acumular\n      bne  r1, r5, loop  ; ¿quedan elementos? volver\n      add  r1, r1, 4     ; DELAY SLOT: avanzar el índice (se ejecuta siempre)</pre>')
p('<b>Idea:</b> la instrucción ubicada después del salto (en el <i>delay slot</i>) se ejecuta siempre, se tome o no el salto. Es responsabilidad del compilador o del programador de bajo nivel poner ahí una instrucción útil; si no hay, un NOP. La Nota recomienda no poner nunca dos saltos seguidos (en algunos casos produce una excepción).')
p('<b>Lo que dice la clase 19:</b> en una estructura tipo <code>for</code>, en vez de preguntar por "menor o igual", se pregunta por "menor estricto" y se pone el incremento del índice en el delay slot. Así la instrucción es útil y no hace falta un NOP. El código de arriba es una ilustración de esa idea.')
p('<b>Por qué no hay penalización:</b> los procesadores con salto demorado resuelven el salto en la <b>segunda etapa</b>. Cuando se sabe el destino, la única instrucción ya buscada es la del slot, que de todos modos se ejecuta: no hay que vaciar nada. Vale para las primeras generaciones RISC (primeros MIPS y SPARC). Objetivo (dic/2015): que tomar el salto no tenga penalización.')
brk()

# 17
sec(17, 'Predicción de saltos')
raw(table(['Criterio (orden creciente de complejidad)', 'Qué predice', 'Dato de la Nota'], [
    ['Asumir que <b>nunca</b> se toma', 'Siempre carga la siguiente en memoria (el salto es como cualquier instrucción).', '—'],
    ['Asumir que <b>siempre</b> se toma', 'Sigue cargando desde la dirección destino.', 'Los saltos condicionales se toman en más del 50 % de los casos.'],
    ['<b>Según la condición</b> del salto', 'Según el tipo de condición codificado en el opcode (en 8086: JE, JNE, JG, JLE…): algunas tienden a saltar y otras no, según benchmarks.', 'Más del 75 % de aciertos.'],
    ['<b>Conmutar taken / not taken</b>', 'Máquina de estados que recuerda la historia reciente. Tiene que fallar dos veces seguidas para cambiar.', 'Usa lo que hizo el salto anterior, que puede ser otro: sirve para bucles, no en general.'],
    ['<b>BHT</b> (Branch History Table)', 'Tabla con la historia de un conjunto de saltos recientes: aplica conmutar T/NT a cada salto según su propia historia.', 'Un salto no interfiere con otros: mejor eficiencia.'],
], 'small'))
raw('<h3>Conmutar T/NT: la máquina de cuatro estados (predictor de 2 bits)</h3>')
raw(svg_fsm())
raw('<p class="cap">Cada T mueve un paso a la derecha y cada NT un paso a la izquierda; en los extremos se satura. La predicción solo cambia al cruzar la frontera, o sea después de dos fallos seguidos.</p>')
raw(box('warn', 'Discrepancia entre la clase y la Nota', '<p>En la clase 19 el docente describe conmutar T/NT como una máquina que cambia apenas falla una vez. La Nota 18 y la solución oficial de dic/2021 dicen que la predicción "debe fallar dos veces seguidas para cambiarla" y hablan de una máquina de <b>cuatro estados</b>. En el examen usá la versión de la Nota.</p>'))
raw('<h3>BHT</h3>')
raw(svg_bht())
p('La BHT es una estructura dentro del procesador que guarda el resultado de los saltos evaluados recientemente. Al encontrar un salto se accede a la tabla <b>según la dirección del salto</b>, se obtiene la predicción y, cuando se conoce el resultado real, <b>se actualiza</b> esa entrada (solución oficial dic/2013). La diferencia con conmutar T/NT a secas es que cada salto tiene su propia historia (Práctico 12 e).')
raw('<h3>Ejemplo: bucle de 3 iteraciones ejecutado dos veces (T, T, NT, T, T, NT)</h3>')
raw(table(['Salto real', 'T', 'T', 'NT', 'T', 'T', 'NT', 'Fallos'], [
    ['2 bits (empieza en Fuerte T): predice', 'T', 'T', '<b class="bad">T ✗</b>', 'T', 'T', '<b class="bad">T ✗</b>', '<b>2</b>'],
    ['estado después', 'FT', 'FT', 'DT', 'FT', 'FT', 'DT', ''],
    ['1 bit (complemento, empieza en T): predice', 'T', 'T', '<b class="bad">T ✗</b>', '<b class="bad">NT ✗</b>', 'T', '<b class="bad">T ✗</b>', '<b>3</b>'],
], 'small'))
p('Con dos bits un único resultado atípico (la salida del bucle) no cambia la predicción, por eso funciona bien en bucles. La fila de 1 bit es una comparación de bibliografía, no un mecanismo de la Nota. El objetivo general de la predicción: si acierta, no hay penalización porque no hay que vaciar ninguna etapa; la eficiencia del pipeline queda condicionada por la del predictor.')

# 18
sec(18, 'Método para un diagrama de ciclos')
raw(table(['Paso', 'Qué hacer', 'Control'], [
    ['1. Modelo', 'Anotar si la letra usa F-D-R-E-W o IF-ID-EX-MEM-WB.', '¿Qué etapa lee registros? ¿Dónde se resuelve el salto? ¿Hay forwarding?'],
    ['2. Lee / escribe', 'Tabla con registros fuente, destino y recursos de cada instrucción.', '¿Qué lee? ¿Qué escribe? ¿Usa memoria?'],
    ['3. Caso ideal', 'Cada instrucción una columna después de la anterior.', '¿En qué ciclo cae cada etapa?'],
    ['4. Conflictos', 'Comparar recursos por columna y dependencias RAW.', '¿Mismo recurso? ¿Dato no escrito? ¿Salto?'],
    ['5. Solución', 'Burbujas / NOP, forwarding, descarte o delay slot, según la letra.', '¿Elimina exactamente ese conflicto?'],
    ['6. Recalcular', 'Correr las instrucciones afectadas (y las siguientes) y contar ciclos.', 'Lectura en el ciclo siguiente a la escritura.'],
    ['7. Justificar', 'Tipo de hazard, instrucciones, registro o recurso, ciclo y solución.', '¿El diagrama lo muestra?'],
], 'small'))
raw(table(['Símbolo', 'Significado'], [
    ['<span class="chip sf">F</span> <span class="chip sd">D</span> <span class="chip sr">R</span> <span class="chip se">E</span> <span class="chip sw">W</span> / IF ID EX <span class="chip sm">MEM</span> WB', 'Etapa en que está la instrucción en ese ciclo.'],
    ['<span class="chip sb">B</span> <span class="chip sb">-</span> NOP', 'Burbuja / ciclo perdido: no hace trabajo útil.'],
    ['<span class="chip sx">X</span>', 'Instrucción del camino equivocado que se descarta (flush).'],
    ['<span class="chip hl">borde rojo</span>', 'Celda donde está el conflicto.'],
], 'small'))
raw(box('key', 'Stall no es flush', '<p><b>Stall</b>: se retrasa una instrucción que todavía no puede avanzar (burbuja). <b>Flush</b>: se descarta una instrucción que no debía ejecutarse (camino equivocado de un salto).</p>'))

# 19
sec(19, 'Cobertura del banco de preguntas y problemas')
raw(table(['Examen · pregunta', 'Qué pide', 'Secciones', 'Pág. banco'], [
    ['13/02/2025 · P2', 'Enumerar y describir los hazards; una mitigación.', '8–17, 20 A', '19'],
    ['27/07/2024 · P2', 'a) Etapas del ciclo de instrucción. b) Condiciones de máxima eficiencia del pipeline.', '4, 7', '58'],
    ['22/12/2021 · P1', 'Predicción de saltos, hazard que mitiga y una técnica (condición, conmutar T/NT o BHT).', '17, 20 D', '78'],
    ['20/12/2018 · P4', 'Hazard de datos y dos técnicas para resolverlo.', '10–12, 20 B', '78'],
    ['20/07/2018 · P4', 'Hazard de control, salto demorado, predicción; ¿asistencia del compilador?', '14–17, 20 E', '79'],
    ['16/02/2017 · P4', 'Los tres riesgos con ejemplo; solución para uno.', '8–14, 20 A', '79'],
    ['23/12/2015 · P4', 'Salto retardado y su objetivo.', '16', '79'],
    ['19/03/2015 · P3', 'Hazards de control y por qué la predicción los mitiga.', '14, 17', '80'],
    ['26/07/2014 · P1', 'Hazard estructural, ejemplo y dos soluciones.', '9, 20 C', '80'],
    ['23/12/2013 · P4', 'Propósito del predictor; qué es y cómo funciona la BHT.', '17', '81'],
    ['22/02/2013 · P3', 'Diagrama MIPS con hazards (problema).', '11, <b>13</b>', '81'],
    ['23/07/2012 · P3', 'Fundamento del pipeline, qué lo perjudica y un caso.', '2–3, 8, 11', '82'],
    ['23/12/2011 · P4', 'Tipos de hazards con un ejemplo de cada uno.', '8–14', '82'],
], 'small'))
raw(table(['Parcial', 'Pregunta', 'Secciones'], [
    ['2019 · P2', 'Hazard RAW y al menos dos técnicas (oficial: detener, NOP del compilador, forwarding; ejemplo ADDI → SUBU en MIPS).', '11–12'],
    ['22/11/2022 · P2', 'Hazard de control y dos técnicas (oficial: prefetch del destino y múltiples flujos).', '14–15'],
    ['22/11/2023 · P2', 'Hazard estructural, dos ejemplos y cómo resolver uno (oficial en MIPS).', '9'],
    ['2024 · P2', 'Predicción de saltos y una técnica (igual a dic/2021).', '17'],
    ['2025 · P2', 'RAW, ejemplo en MIPS y mitigación (forwarding EX/MEM y MEM/WB).', '10–12'],
    ['25/11/2026', 'No hubo pregunta de pipeline: la P2 fue ventana de instrucciones y WAR (superescalares).', '—'],
], 'small'))
p('En el banco hay 12 preguntas de pipeline (1 desde dic/2024 y 11 anteriores, incluido el problema de feb/2013) más la pregunta de jul/2024, que está en la sección de CPU. El Práctico 12 (2025) pide además describir las 5 etapas MIPS (§4), dar dos ejemplos estructurales en MIPS (§9), los tres tipos de hazard de datos con ejemplo MIPS (§10) y diferenciar BHT del predictor de 2 bits (§17).')

# 20
sec(20, 'Respuestas modelo para las preguntas más repetidas')
raw('<h3>A · "Enumere y describa los tipos de hazards; para uno, una mitigación"</h3>')
raw(table(['Tipo', 'Descripción', 'Ejemplo', 'Mitigación'], [
    ['Estructural', 'Conflicto de hardware entre dos o más etapas.', 'F y R usan el bus de memoria a la vez.', 'Esperar; Harvard; sumador propio para el PC.'],
    ['De datos', 'Una instrucción usa un resultado aún no calculado (RAW).', 'add r1,r2,r3 / sub r4,r1,r3', 'Stall o register forwarding.'],
    ['De control', 'Saltos u otros cambios del IP: lo buscado no es la secuencia lógica.', 'Instrucciones detrás de un JMP.', 'Prefetch del destino, múltiples flujos, salto demorado, predicción.'],
], 'small'))
p('Los hazards son situaciones que impiden el funcionamiento óptimo del pipeline. Se dividen en tres grupos según la causa. Elegí uno y desarrollá la mitigación con un diagrama (por ejemplo, forwarding de la §12).')
raw('<h3>B · "Qué es un hazard de datos / RAW y dos técnicas"</h3>')
p('Existe un RAW cuando una instrucción posterior lee un operando antes de que una anterior, que todavía está en el pipeline, lo haya escrito. Ejemplo: <code>add r1,r2,r3</code> seguido de <code>sub r4,r1,r5</code>: SUB lee r1 en R (o ID en MIPS) antes del W (WB) de ADD. Dibujá el diagrama de la §11. Técnicas: (1) <b>detener</b>: lógica que detecta el hazard e introduce burbujas; (2) <b>register forwarding</b>: el resultado se propaga a la entrada de la ALU desde EX/MEM o MEM/WB sin esperar a Write.')
raw('<h3>C · "Qué es un hazard estructural, ejemplo y dos soluciones"</h3>')
p('Dos o más etapas intentan usar el mismo recurso de hardware al mismo tiempo. Ejemplo: Fetch lee la próxima instrucción mientras Read lee un operando de memoria, con un solo bus (diagrama de la §9). Soluciones: esperar (detener una etapa) y agregar hardware (Harvard u otro puerto de memoria). Una tercera: diseñar el set de instrucciones para que no ocurra.')
raw('<h3>D · "Predicción de saltos, qué hazard mitiga y una técnica"</h3>')
p('Determina con un criterio si un salto condicional se va a tomar, para seguir haciendo el Fetch de las instrucciones que probablemente ejecute el programa. Si acierta no hay penalización (no se vacía el pipeline). Mitiga los <b>hazards de control</b>. Técnica: BHT con su diagrama (§17), o conmutar T/NT con la máquina de 4 estados, o predicción según la condición (JE, JNE…, más del 75 % de aciertos).')
raw('<h3>E · "Salto demorado vs. predicción: ¿requieren asistencia del compilador?"</h3>')
raw(table(['', 'Salto demorado', 'Predicción'], [
    ['Qué hace', 'Siempre ejecuta la instrucción que sigue al salto.', 'Elige qué camino buscar antes de resolver el salto.'],
    ['¿Compilador?', '<b>Sí</b>: coloca una instrucción útil o NOP en el delay slot.', '<b>No</b>: es hardware especializado.'],
    ['Penalización', 'Ninguna si el salto se resuelve en la 2.ª etapa y el slot se llena con algo útil.', 'Ninguna si acierta; vaciado si falla.'],
], 'small'))
brk()

# 21
sec(21, 'Práctica, errores frecuentes y autoevaluación')
raw(table(['Ejercicio', 'Resolución'], [
    ['k = 5 etapas iguales, n = 12 instrucciones: T sin, T con y S.', 'T<sub>sin</sub> = 60T; T<sub>con</sub> = (12 + 5 − 1)T = 16T; S = 3,75.'],
    ['add r1,r2,r3 / sub r4,r1,r5 en F-D-R-E-W sin forwarding: ¿cuántas burbujas?', 'RAW en r1. W de ADD en el ciclo 5, R de SUB tiene que ir al 6: 2 burbujas.'],
    ['Lo mismo en MIPS sin forwarding.', 'WB de ADD en el 5, ID de SUB en el 6: 3 ciclos (3 NOP).'],
    ['R de la instr. 1 lee memoria y F de la 3 busca instrucción en el mismo ciclo.', 'Estructural (bus/memoria). Harvard, o esperar.'],
    ['Predictor de 2 bits en Fuerte T con T, T, NT, T, T, NT.', 'Predice siempre T: 2 fallos.'],
    ['¿Qué va en el delay slot de un bucle?', 'Una instrucción que deba ejecutarse se tome o no el salto (por ejemplo, el incremento del índice); si no hay, NOP.'],
], 'small'))
raw(table(['Error', 'Corrección'], [
    ['"El pipeline acelera cada instrucción."', 'Sube el throughput; la latencia no baja.'],
    ['Usar F-D-R-E-W y MIPS como si fueran iguales.', 'Cambian la etapa de lectura, la de memoria y la de resolución del salto.'],
    ['"Todo RAW se arregla con dos NOP."', 'Dos en F-D-R-E-W, tres en MIPS sin forwarding.'],
    ['"El forwarding espera a WB."', 'Adelanta desde EX/MEM o MEM/WB.'],
    ['Poner WAR/WAW en el pipeline en orden.', 'Solo aparecen con ejecución fuera de orden.'],
    ['Confundir stall con flush.', 'Stall retrasa; flush descarta.'],
    ['"El delay slot se ejecuta solo si el salto se toma."', 'Se ejecuta siempre.'],
    ['"BHT y conmutar T/NT son lo mismo."', 'La BHT guarda historia por salto; conmutar T/NT usa la del salto anterior.'],
    ['Usar S = k con pocas instrucciones.', 'S = nk/(n + k − 1); tiende a k solo si n ≫ k.'],
], 'small'))
raw(table(['☐', 'Sin mirar la guía, ¿podés…?'], [[ '☐', x] for x in [
    'Explicar latencia contra throughput con la lavandería (360 → 210 min, 52,5 y 40 min).',
    'Dibujar el diagrama ideal y contar n + k − 1 ciclos.',
    'Dar las condiciones de máxima eficiencia (jul/2024).',
    'Ubicar los dos hazards estructurales en F-D-R-E-W y en MIPS.',
    'Resolver feb/2013 completo (15 ciclos).',
    'Explicar RAW, WAR y WAW y por qué solo RAW aparece en orden.',
    'Describir las cuatro técnicas de control y decir cuál necesita compilador.',
    'Dibujar la máquina de 4 estados y la BHT.',
]], 'small'))

# 22
sec(22, 'Fuentes')
raw(table(['Fuente', 'Uso'], [
    ['Departamento de Arquitectura, InCo–FING–UdelaR. <i>Notas de Teórico: Pipeline</i>, v4.3c (2025), cap. 18, §§18.1–18.5.3.4, págs. 1–12. (Material_Curso/Temario/14_Pipeline/)', 'Autoridad: etapas, aceleración, hazards, técnicas de control y predicción.'],
    ['OpenFING, teórico 2022, clase 19 "Rendimiento y pipeline" (transcripción en Material_Curso/OpenFING/Teorico_2022/).', 'Intuición, delay slot en un for, predicción, forwarding.'],
    ['Soluciones oficiales: exámenes dic/2011, jul/2012, feb/2013, dic/2013, jul/2014, mar/2015, dic/2015, feb/2017, jul/2018, dic/2018, dic/2021, jul/2024, feb/2025; parciales 2019, 2022, 2023, 2024, 2025 y letra del 25/11/2026.', 'Respuestas esperadas y diagramas oficiales.'],
    ['Práctico 12 – Pipeline y Superescalares (2025).', 'Lista de preguntas teóricas.'],
    ['Banco de preguntas y problemas de exámenes (versión del 14/12/2026), págs. 19, 58 y 78–82.', 'Cobertura.'],
    ['Stallings, <i>Computer Organization and Architecture</i>, 8.ª ed., cap. 12 (bibliografía del curso).', 'Complemento: período de reloj y etapas desbalanceadas.'],
    ['Hennessy &amp; Patterson, <i>Computer Architecture: A Quantitative Approach</i>, ap. C (complementario, fuera de la bibliografía básica).', 'Complemento: límites del forwarding, predictor de 1 bit.'],
    ['<i>2026_notas_teoricas_segundo_parcial.pdf</i> (Material_Complementario_No_Oficial/Resumenes_Estudiantes): <b>resumen de estudiantes, no oficial</b>.', 'Solo se contrastó; no se usa como fuente.'],
], 'small'))

CSS = '''
@page { size: A4; }
body { font-family: "Liberation Sans", "DejaVu Sans", sans-serif; font-size: 10pt; color: #1d2433; line-height: 1.42; }
h1 { font-size: 40pt; margin: 10px 0 4px; color: #223a5e; }
h2 { font-size: 15pt; color: #223a5e; border-bottom: 2px solid #223a5e; padding-bottom: 3px; margin: 22px 0 10px; break-after: avoid; }
h2 .num { display: inline-block; background: #223a5e; color: #fff; border-radius: 4px; padding: 0 7px; margin-right: 8px; font-size: 12pt; }
h3 { font-size: 11pt; color: #2a5a8a; margin: 14px 0 6px; break-after: avoid; }
p { margin: 6px 0; text-align: justify; }
.cap { font-size: 8.5pt; color: #556; font-style: italic; margin: 2px 0 10px; text-align: left; }
.cover { padding-top: 60px; }
.kick { font-size: 10pt; letter-spacing: 2px; color: #667; }
.sub { font-size: 14pt; color: #2a5a8a; margin-bottom: 18px; }
.cv { font-size: 10.5pt; margin-bottom: 20px; }
table { border-collapse: collapse; width: 100%; margin: 8px 0 10px; break-inside: avoid; }
table.t th { background: #223a5e; color: #fff; text-align: left; padding: 5px 7px; font-size: 9pt; }
table.t td { border-bottom: 1px solid #d5dbe5; padding: 5px 7px; vertical-align: top; }
table.t tr:nth-child(even) td { background: #f4f7fb; }
table.small { font-size: 8.8pt; }
table.pg { width: auto; font-size: 8.6pt; }
table.pg th { background: #eef1f6; color: #334; padding: 3px 0; width: 30px; text-align: center; border: 1px solid #ccd; }
table.pg th.lab, table.pg td.lab { width: auto; min-width: 70px; text-align: left; padding: 3px 7px; font-weight: bold; background: #eef1f6; font-family: "DejaVu Sans Mono", monospace; font-size: 8.4pt; color: #223a5e; }
table.pg td { border: 1px solid #dde; height: 20px; text-align: center; font-weight: bold; color: #fff; padding: 0 2px; }
.sf { background: #3b6ea5; } .sd { background: #2a8a7f; } .sr { background: #7a5aa8; } .se { background: #c8682a; }
.sw { background: #2a7a3a; } .sm { background: #b8862b; } .sb { background: #c9ccd3 !important; color: #445 !important; } .sx { background: #b33 !important; }
td.hl, .chip.hl { outline: 3px solid #e02020; outline-offset: -3px; }
.chip { display: inline-block; color: #fff; font-weight: bold; padding: 0 5px; border-radius: 3px; font-size: 8.5pt; }
.chip.hl { color: #b33; background: #fff; }
.box { border-left: 5px solid #2a5a8a; background: #f1f5fb; padding: 7px 11px; margin: 10px 0; break-inside: avoid; }
.box .bt { font-weight: bold; color: #223a5e; margin-bottom: 2px; }
.box.warn { border-color: #c8682a; background: #fdf4ec; } .box.warn .bt { color: #9a4a12; }
.box.key { border-color: #2a7a3a; background: #eef7ef; } .box.key .bt { color: #1f5a2a; }
.box.note { border-color: #888; background: #f5f5f5; }
.box.q { border-color: #223a5e; background: #eef1f6; }
pre.code { font-family: "DejaVu Sans Mono", monospace; font-size: 8.6pt; background: #1f2633; color: #e6e9ef; padding: 8px 11px; border-radius: 5px; break-inside: avoid; white-space: pre; }
code { font-family: "DejaVu Sans Mono", monospace; font-size: 8.8pt; background: #eef1f6; padding: 0 3px; }
svg.fig { width: 100%; max-height: 240px; margin: 6px 0 0; break-inside: avoid; }
svg .ax { font-size: 10px; fill: #556; } svg .lb { font-size: 12px; font-weight: bold; fill: #223a5e; }
svg .in { font-size: 13px; font-weight: bold; fill: #fff; } svg .sm { font-size: 10.5px; } svg .tiny { font-size: 7.5px; }
.bad { color: #b33; }
.pb { break-after: page; }
'''

doc = '<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Pipeline · Guía corregida</title><style>%s</style></head><body>%s</body></html>' % (CSS, '\n'.join(S))
open('/tmp/build/guia.html', 'w').write(doc)
print('ok', len(doc))
