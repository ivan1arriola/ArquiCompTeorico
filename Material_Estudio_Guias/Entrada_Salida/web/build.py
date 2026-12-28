# Arma el libro HTML interactivo de E/S e interrupciones -> sitio/paginas/es-interrupciones/index.html
# Uso: python3 build.py   (desde cualquier carpeta)
import html, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
GUIA = os.path.dirname(HERE)
REPO = os.path.dirname(os.path.dirname(GUIA))
OUT = os.path.join(REPO, 'sitio', 'paginas', 'es-interrupciones')

# Helpers y SVG de la guía impresa (gen.py hasta el contenido)
src = open(os.path.join(GUIA, 'gen.py')).read().split('# ---------------- contenido')[0]
src = src.replace("exec(open(os.path.join(HERE, 'css_part.py')).read())", "exec(open(os.path.join(GUIA, 'css_part.py')).read())")
exec(src)

# ---------- 1. capturar la guía corregida en bloques por sección ----------
CH = {}          # n viejo -> [html]
TIT = {}
_cur = [0]
def _sec(n, title):
    _cur[0] = n
    TIT[n] = title
    CH.setdefault(n, [])
def _put(t):
    CH.setdefault(_cur[0], []).append(t)
g = dict(globals())
g.update(sec=_sec, p=lambda t: _put('<p>%s</p>' % t), raw=_put, h3=lambda t: _put('<h3>%s</h3>' % t), brk=lambda: None)
exec(open(os.path.join(GUIA, 'contenido.py')).read(), g)

# ---------- 2. libro nuevo ----------
S = []
TOC = []          # (nivel, id, texto)
WHERE = {}        # n viejo -> capítulo nuevo donde quedó
NUM = [0]
def parte(rom, title, intro=''):
    pid = 'parte-' + rom.lower()
    TOC.append((0, pid, 'Parte %s · %s' % (rom, title)))
    S.append('<section class="parte" id="%s"><div class="pk">PARTE %s</div><h1 class="ph">%s</h1>%s</section>' % (pid, rom, title, ('<p class="pi">%s</p>' % intro) if intro else ''))
def cap(n, title):
    NUM[0] = n
    cid = 'c%s' % n
    TOC.append((1, cid, '%s. %s' % (n, title)))
    S.append('<h2 id="%s"><span class="num">%s</span>%s</h2>' % (cid, n, title))
def h3(t):
    S.append('<h3>%s</h3>' % t)
def p(t):
    S.append('<p>%s</p>' % t)
def raw(t):
    S.append(t)
def ul(items):
    S.append('<ul>' + ''.join('<li>%s</li>' % i for i in items) + '</ul>')
def ol(items):
    S.append('<ol>' + ''.join('<li>%s</li>' % i for i in items) + '</ol>')
def chunk(n, titulo=None):
    """Inserta la sección n de la guía corregida (impresa) dentro del capítulo actual."""
    WHERE[n] = NUM[0]
    t = titulo or TIT.get(n, '')
    S.append('<div class="chunk"><div class="ck">De la guía de examen · %s</div>%s</div>' % (t, '\n'.join(CH[n])))
def widget(name, **kw):
    attrs = ' '.join('data-%s="%s"' % (k, html.escape(str(v))) for k, v in kw.items())
    S.append('<div class="widget" data-w="%s" %s></div>' % (name, attrs))
def ej(enunciado, solucion, titulo='Ejercicio resuelto'):
    S.append('<details class="ej"><summary><b>%s.</b> %s</summary><div class="sol">%s</div></details>' % (titulo, enunciado, solucion))
def practica(items):
    S.append('<div class="box q"><div class="bt">Para practicar</div><ol>%s</ol></div>' % ''.join(
        '<li>%s <details class="mini"><summary>respuesta</summary>%s</details></li>' % (a, b) for a, b in items))
def traza(headers, rows, cap=None):
    S.append(table(headers, rows, 'small traza'))
    if cap:
        S.append('<p class="cap">%s</p>' % cap)

for f in ['cap1_fundamentos.py', 'cap2_unidades.py', 'cap3_es_interrupciones.py', 'cap4_rutinas.py', 'cap5_ejercicios.py', 'cap6_examen.py']:
    path = os.path.join(HERE, f)
    if os.path.exists(path):
        exec(open(path).read())

body = '\n'.join(S)
# referencias "§n" heredadas de la guía impresa -> capítulo nuevo
def _ref(m):
    n = int(m.group(1))
    c = WHERE.get(n)
    return ('<a href="#c%d">cap. %d</a>' % (c, c)) if c else m.group(0)
body = re.sub(r'§(\d+)', _ref, body)

toc = ['<nav id="toc"><div class="tt">Índice</div><input id="buscar" placeholder="Buscar en el índice…">']
for lvl, i, t in TOC:
    toc.append('<a class="l%d" href="#%s">%s</a>' % (lvl, i, t))
toc.append('</nav>')

import base64
def _ff(fam, w, st, f):
    d = base64.b64encode(open(os.path.join(HERE, 'fonts', f), 'rb').read()).decode()
    return '@font-face{font-family:"%s";font-weight:%s;font-style:%s;font-display:swap;src:url(data:font/woff2;base64,%s) format("woff2");}' % (fam, w, st, d)
FONTS = ''.join([_ff('Inter', 400, 'normal', 'inter-400.woff2'), _ff('Inter', 600, 'normal', 'inter-600.woff2'), _ff('Inter', 700, 'normal', 'inter-700.woff2'), _ff('Inter', 400, 'italic', 'inter-400i.woff2'), _ff('JBMono', 400, 'normal', 'mono-400.woff2'), _ff('JBMono', 700, 'normal', 'mono-700.woff2')])
css = FONTS + CSS + open(os.path.join(HERE, 'web.css')).read() + open(os.path.join(HERE, 'web2.css')).read()
js = open(os.path.join(HERE, 'app.js')).read()
doc = '''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>E/S e interrupciones en C y 8086 · libro interactivo</title><style>%s</style></head>
<body><a class="sitelink" href="../../">← Inicio del sitio</a><button id="menu" aria-label="Índice">☰ Índice</button>%s<main>%s</main><script>%s</script></body></html>''' % (css, ''.join(toc), body, js)
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'index.html'), 'w').write(doc)
print('ok', len(doc), 'capítulos', sum(1 for l, _, _ in TOC if l == 1), 'sin ubicar', sorted(set(CH) - set(WHERE) - {0}))
