// Espumita: widgets del problema (segundo parcial 25/11/2026, problema 2)
(function () {
'use strict';
const $ = (s, r) => (r || document).querySelector(s);
const hx = (v, d) => (v >>> 0).toString(16).toUpperCase().padStart(d || 1, '0');
const ph = t => { t = String(t).trim().replace(/^0x/i, '').replace(/h$/i, ''); return /^[0-9a-f]+$/i.test(t) ? parseInt(t, 16) >>> 0 : NaN; };
const ST = { E: 'ESPERO_INICIO', A: 'ALARMA', L: 'LEO_INSTRUCCION', X: 'EJECUTO_INSTRUCCION' };
const BASURA = 0xDEADBEEF;

// ---------- motor (fiel a la solución oficial, con paréntesis corregidos) ----------
function valida(cab, tam, literal) {
  const prog = cab & 0xFF, t = tam & 0xFFFF, pp = prog & 0x7F, pt = t & 0x7FFF;
  const c1 = literal ? (prog & 1) !== 0 : (prog & 0x80) !== 0;
  const c2 = literal ? (t & 1) !== 0 : (t & 0x8000) !== 0;
  const c3 = pt > 0, c4 = pp * 10 >= pt;
  return { c1, c2, c3, c4, ok: c1 && c2 && c3 && c4, pp, pt, lim: pp * 10 };
}
function nuevo(cfg) { return { cfg, estado: 'E', tics: 0, instr: 0, control: 0, idx: 0, pulsos: 0, botones: 0 }; }
function evBoton(s) {
  s.botones++;
  const r = { nombre: 'Botón inicio', hl: ['b_fn', 'b_if'], trans: null };
  if (s.estado !== 'E') { r.desc = 'Entra <b>boton_inicio()</b> pero el estado es ' + ST[s.estado] + ', no ESPERO_INICIO: el <code>if</code> es falso y la rutina retorna. El botón se ignora (criterio oficial).'; return r; }
  const v = valida(s.cfg.cab, s.cfg.tam, s.cfg.literal);
  r.v = v; r.hl.push('b_prog', 'b_tam', 'b_pp', 'b_pt', 'b_c1', 'b_c2');
  const det = 'cabezal 0x' + hx(s.cfg.cab, 2) + ', tambor 0x' + hx(s.cfg.tam, 4) + ': seleccionado = ' + +v.c1 + ', puerta cerrada = ' + +v.c2 + ', peso ' + v.pt + ' décimas &gt; 0 = ' + +v.c3 + ', ' + v.pt + ' ≤ ' + v.lim + ' = ' + +v.c4 + '.';
  if (v.ok) { s.estado = 'L'; r.hl.push('b_ok'); r.trans = 'E>L'; r.desc = det + ' Las cuatro se cumplen: <b>estado = LEO_INSTRUCCION</b>. La lectura la hará main.'; }
  else { s.estado = 'A'; s.tics = 0; s.control = 1; r.hl.push('b_else', 'b_est', 'b_tics', 'b_out'); r.trans = 'E>A'; r.desc = det + ' Alguna falla: <b>estado = ALARMA</b>, tics = 0 y <b>CONTROL = 1</b> (alarma encendida).'; }
  return r;
}
function evTick(s) {
  s.tics++; s.pulsos++;
  const r = { nombre: 'Pulso del reloj', hl: ['t_fn', 't_inc'], trans: null };
  if (s.estado === 'X') {
    const seg = (s.instr >>> 15) & 0xFFFF, obj = seg * 10; r.hl.push('t_x', 't_seg', 't_cmp'); r.obj = obj;
    if (s.tics >= obj) {
      if ((s.instr >>> 31) & 1) { r.hl.push('t_last', 't_o0', 't_toE'); s.control = 0; s.estado = 'E'; r.trans = 'X>E'; r.desc = 'tics = ' + s.tics + ' ≥ ' + seg + ' × 10 = ' + obj + ': venció la orden y el bit 31 vale 1 (era la última). <b>CONTROL = 0</b> y vuelve a ESPERO_INICIO.'; }
      else { r.hl.push('t_else', 't_toL'); s.estado = 'L'; r.trans = 'X>L'; r.desc = 'tics = ' + s.tics + ' ≥ ' + seg + ' × 10 = ' + obj + ': venció la orden y quedan más (bit 31 = 0). <b>estado = LEO_INSTRUCCION</b>: main leerá la siguiente. CONTROL se mantiene.'; }
    } else r.desc = 'tics = ' + s.tics + ' de ' + obj + ': todavía no venció. Solo cambió el contador.';
  } else if (s.estado === 'A') {
    r.hl.push('t_a', 't_acmp');
    if (s.tics >= 50) { r.hl.push('t_aE', 't_aout'); s.estado = 'E'; s.control = 0; r.trans = 'A>E'; r.desc = 'tics = ' + s.tics + ' ≥ 50 (5 s a 10 Hz): <b>CONTROL = 0</b> apaga la alarma y vuelve a ESPERO_INICIO.'; }
    else r.desc = 'Alarma encendida: tics = ' + s.tics + ' de 50.';
  } else r.desc = 'tics = ' + s.tics + '. En el estado ' + ST[s.estado] + ' el pulso solo incrementa el contador y no hace nada más.';
  return r;
}
function evMain(s) {
  if (s.estado !== 'L') return null;
  const r = { nombre: 'main', hl: ['m_wh', 'm_sw', 'm_case', 'm_in', 'm_est', 'm_tics', 'm_out'], trans: 'L>X' };
  const basura = s.idx >= s.cfg.instr.length, i = basura ? BASURA : s.cfg.instr[s.idx];
  s.idx++; s.instr = i >>> 0; s.estado = 'X'; s.tics = 0; s.control = ((i << 1) & 0xFFFF) >>> 0;
  const seg = (s.instr >>> 15) & 0xFFFF;
  r.basura = basura;
  r.desc = (basura ? '<b class="bad">Ya no quedan instrucciones: el puerto devuelve basura.</b> ' : '') + 'main ve estado = LEO_INSTRUCCION y lee <b>una sola vez</b> el puerto: instrucción nº ' + s.idx + ' = <b>0x' + hx(s.instr, 8) + '</b> (' + seg + ' s = ' + seg * 10 + ' pulsos). tics = 0 y <b>CONTROL = (0x' + hx(s.instr, 8) + ' &lt;&lt; 1) = 0x' + hx(s.control, 4) + '</b>.';
  return r;
}

// ---------- escenarios ----------
const ESC = {
  A: { t: 'Caso A: 8 kg en un programa de 7 kg', cab: 0x87, tam: 0x8050, instr: [], extra: [], d: 'Hay 80 décimas de kg y el programa admite 70: se enciende la alarma 5 s.' },
  B: { t: 'Caso B: 6,5 kg y dos órdenes', cab: 0x87, tam: 0x8041, instr: [0x00008001, 0x80010C85], extra: [], d: 'Primero agua 1 s, después giro a 400 rpm con jabón y agua 2 s (última orden).' },
  C: { t: 'Caso C: apretar inicio en pleno lavado', cab: 0x87, tam: 0x8041, instr: [0x00008001, 0x80010C85], extra: [5, 15], d: 'Igual que B pero el usuario aprieta inicio otra vez en los pulsos 5 y 15: se ignora.' },
  D: { t: 'Caso D: puerta abierta', cab: 0x87, tam: 0x0041, instr: [], extra: [], d: 'El bit 15 de TAMBOR vale 0: alarma.' },
  E: { t: 'Caso E: una sola orden con jabón (0x80008004)', cab: 0x86, tam: 0x803C, instr: [0x80008004], extra: [], d: '6 kg justo en el límite (60 ≤ 60): inicia. 1 s con jabón y el tambor quieto.' }
};
const SEGKEYS = ['E', 'A', 'L', 'X'];

// ---------- código con claves ----------
const CODE = [
  ['#define ESTADO_ESPERO_INICIO 1', 'd'], ['#define ESTADO_ALARMA 2', 'd'], ['#define ESTADO_LEO_INSTRUCCION 3', 'd'], ['#define ESTADO_EJECUTO_INSTRUCCION 4', 'd'], ['#define CINCO_SEGUNDOS 50   // 5 s × 10 Hz', 'd'], ['', ''],
  ['unsigned int tics = 0;', 'v1'], ['unsigned int instruccionActual;', 'v2'], ['char estado;', 'v3'], ['', ''],
  ['void main() {', 'm_fn'], ['    // instalar las interrupciones (la letra no da los números)', ''], ['    estado = ESTADO_ESPERO_INICIO;', 'm_ini'], ['    OUT(CONTROL, 0);', 'm_o0'], ['    enable();', 'm_en'],
  ['    while (true) {', 'm_wh'], ['        switch (estado) {', 'm_sw'], ['        case ESTADO_LEO_INSTRUCCION:', 'm_case'],
  ['            instruccionActual = IN(PROGRAMA_INSTRUCCION);', 'm_in'], ['            estado = ESTADO_EJECUTO_INSTRUCCION;', 'm_est'], ['            tics = 0;', 'm_tics'], ['            OUT(CONTROL, instruccionActual << 1);', 'm_out'], ['            break;', ''], ['        }', ''], ['    }', ''], ['}', ''], ['', ''],
  ['void interrupt boton_inicio() {', 'b_fn'], ['    if (estado == ESTADO_ESPERO_INICIO) {', 'b_if'],
  ['        char programa = IN(PROGRAMA_CABEZAL);', 'b_prog'], ['        short estadoTambor = IN(TAMBOR);', 'b_tam'], ['        unsigned char pesoPrograma = programa & 0x7F;      // kg', 'b_pp'], ['        unsigned int pesoTambor = estadoTambor & 0x7FFF;   // décimas de kg', 'b_pt'],
  ['        if (((programa & 0x80) != 0) && ((estadoTambor & 0x8000) != 0) &&', 'b_c1'], ['            pesoTambor > 0 && (pesoPrograma * 10) >= pesoTambor) {', 'b_c2'],
  ['            estado = ESTADO_LEO_INSTRUCCION;', 'b_ok'], ['        } else {', 'b_else'], ['            estado = ESTADO_ALARMA;', 'b_est'], ['            tics = 0;', 'b_tics'], ['            OUT(CONTROL, 1);   // alarma encendida', 'b_out'], ['        }', ''], ['    }', ''], ['}', ''], ['', ''],
  ['void interrupt tiempo() {', 't_fn'], ['    tics++;', 't_inc'], ['    if (estado == ESTADO_EJECUTO_INSTRUCCION) {', 't_x'],
  ['        int segundosInstruccion = (instruccionActual >> 15) & 0xFFFF;', 't_seg'], ['        if (tics >= segundosInstruccion * 10) {', 't_cmp'], ['            if ((instruccionActual >> 31) & 1) {   // última instrucción', 't_last'],
  ['                OUT(CONTROL, 0);', 't_o0'], ['                estado = ESTADO_ESPERO_INICIO;', 't_toE'], ['            } else {', 't_else'], ['                estado = ESTADO_LEO_INSTRUCCION;', 't_toL'], ['            }', ''], ['        }', ''],
  ['    } else if (estado == ESTADO_ALARMA) {', 't_a'], ['        if (tics >= CINCO_SEGUNDOS) {', 't_acmp'], ['            estado = ESTADO_ESPERO_INICIO;', 't_aE'], ['            OUT(CONTROL, 0);   // alarma apagada', 't_aout'], ['        }', ''], ['    }', ''], ['}', '']
];
function codeHTML(id) {
  return '<div class="code2" id="' + id + '">' + CODE.map(([t, k], i) => '<div class="cl" data-k="' + k + '">' + t.replace(/&/g, '&amp;').replace(/</g, '&lt;') + ' </div>').join('') + '</div>';
}
function hlCode(box, keys) {
  const c = $('.code2', box); if (!c) return; let last = null;
  c.querySelectorAll('.cl').forEach(l => { l.classList.remove('ex', 'now'); });
  c.querySelectorAll('.cl').forEach(l => { if (keys.includes(l.dataset.k) && l.dataset.k !== '') { l.classList.add('ex'); last = l; } });
  if (last) { last.classList.add('now'); const r = last.getBoundingClientRect(), cr = c.getBoundingClientRect(); if (r.top < cr.top || r.bottom > cr.bottom) c.scrollTop += r.top - cr.top - 120; }
}

// ---------- 1) decodificador de instrucción ----------
function fieldsW(box) {
  box.innerHTML = '<div class="simt">▶ Decodificador de una instrucción de 32 bits</div>' +
    '<div class="row">Instrucción (hex): <input class="v" value="80010C85" size="10"> ' +
    ['80010C85', '00008001', '80008004', '00010C85', '00000000'].map(h => '<button data-p="' + h + '">0x' + h + '</button>').join('') + '</div>' +
    '<div class="row"><b>Instrucción (puerto PROGRAMA_INSTRUCCION)</b></div><div class="bitrow ib"></div><div class="row"><b>Lo que se escribe en CONTROL</b> = (instrucción &lt;&lt; 1), solo entran los 16 bits bajos</div><div class="bitrow cb"></div><div class="out"></div>';
  const ib = $('.ib', box), cb = $('.cb', box), out = $('.out', box), inp = $('.v', box);
  function draw() {
    const i = ph(inp.value); if (isNaN(i)) { out.innerHTML = '<p class="bad">Escribí un número hexadecimal de hasta 8 dígitos.</p>'; return; }
    const fin = (i >>> 31) & 1, seg = (i >>> 15) & 0xFFFF, rpm = (i >>> 3) & 0xFFF, val = i & 7, ctl = ((i << 1) & 0xFFFF) >>> 0;
    const cls = b => b === 31 ? 'f-fin' : b >= 15 ? 'f-seg' : b >= 3 ? 'f-rpm' : 'f-val';
    let h = ''; for (let b = 31; b >= 0; b--) h += '<span class="' + cls(b) + ((i >>> b) & 1 ? ' on' : '') + '" title="bit ' + b + '">' + ((i >>> b) & 1) + '<br><small>' + b + '</small></span>'; ib.innerHTML = h;
    const cc = b => b === 0 ? 'f-ala' : b <= 3 ? 'f-val' : 'f-rpm'; h = ''; for (let b = 15; b >= 0; b--) h += '<span class="' + cc(b) + ((ctl >>> b) & 1 ? ' on' : '') + '">' + ((ctl >>> b) & 1) + '<br><small>' + b + '</small></span>'; cb.innerHTML = h;
    const vn = [['jabón', 4], ['suavizante', 2], ['agua', 1]].filter(x => val & x[1]).map(x => x[0]);
    out.innerHTML = '<table class="t small"><thead><tr><th>Campo</th><th>Bits</th><th>Expresión en C</th><th>Valor</th></tr></thead><tbody>' +
      '<tr><td><span class="stbadge f-fin">última</span></td><td>31</td><td><code>(i &gt;&gt; 31) &amp; 1</code></td><td><b>' + fin + '</b> ' + (fin ? '(es la última orden)' : '(quedan más)') + '</td></tr>' +
      '<tr><td><span class="stbadge f-seg">segundos</span></td><td>30 a 15</td><td><code>(i &gt;&gt; 15) &amp; 0xFFFF</code></td><td><b>' + seg + ' s</b> = ' + seg + ' × 10 = <b>' + seg * 10 + ' pulsos</b> a 10 Hz</td></tr>' +
      '<tr><td><span class="stbadge f-rpm">giro</span></td><td>14 a 3</td><td><code>(i &gt;&gt; 3) &amp; 0xFFF</code></td><td><b>' + rpm + ' rpm</b></td></tr>' +
      '<tr><td><span class="stbadge f-val">válvulas</span></td><td>2 a 0</td><td><code>i &amp; 7</code></td><td><b>' + val.toString(2).padStart(3, '0') + '</b> → ' + (vn.length ? vn.join(' + ') : 'ninguna') + ' (bit 2 jabón, bit 1 suavizante, bit 0 agua)</td></tr>' +
      '<tr><td><b>CONTROL</b></td><td>15 a 0</td><td><code>i &lt;&lt; 1</code> (se truncan los bits altos)</td><td><b>0x' + hx(ctl, 4) + '</b>: velocidad en 15..4, válvulas en 3..1 (jabón 3, suavizante 2, agua 1), alarma 0 = 0</td></tr></tbody></table>' +
      '<p class="cap">Los bits 31..15 (última y tiempo) caen fuera de los 16 bits de CONTROL al desplazar: la solución oficial confía en que el puerto de 16 bits se quede con los 16 bajos. Escribir <code>(i &amp; 0x7FFF) &lt;&lt; 1</code> deja el mismo resultado sin depender de eso.</p>';
  }
  box.addEventListener('click', e => { const p = e.target.dataset.p; if (p) { inp.value = p; draw(); } });
  inp.addEventListener('input', draw); draw();
}

// ---------- 2) validación ----------
function validaW(box) {
  box.innerHTML = '<div class="simt">▶ ¿Se puede iniciar el lavado?</div>' +
    '<div class="row">PROGRAMA_CABEZAL = 0x<input class="cab" value="87" size="3"> &nbsp; TAMBOR = 0x<input class="tam" value="8041" size="5"> &nbsp; ' +
    [['87', '8046', 'justo en el límite'], ['87', '8047', '71 décimas'], ['87', '8000', 'tambor vacío'], ['87', '0041', 'puerta abierta'], ['07', '8041', 'sin programa'], ['86', '8040', '6 kg, caso con 0x86']].map(x => '<button data-c="' + x[0] + '" data-t="' + x[1] + '">' + x[0] + ' / ' + x[1] + ' · ' + x[2] + '</button>').join('') + '</div><div class="out"></div>';
  const o = $('.out', box), cab = $('.cab', box), tam = $('.tam', box);
  function draw() {
    const c = ph(cab.value) & 0xFF, t = ph(tam.value) & 0xFFFF; if (isNaN(c) || isNaN(t)) { o.innerHTML = 'Valores hexadecimales, por favor.'; return; }
    const ok = valida(c, t, false), lit = valida(c, t, true);
    const row = (n, a, b, f) => '<tr><td>' + n + '</td><td>' + f + '</td><td class="' + (a ? 'okc' : 'nok') + '">' + (a ? '✓' : '✗') + '</td><td class="' + (b ? 'okc' : 'nok') + '">' + (b ? '✓' : '✗') + '</td></tr>';
    o.innerHTML = '<div class="bitrow">' + [7, 6, 5, 4, 3, 2, 1, 0].map(b => '<span class="' + (b === 7 ? 'f-fin' : 'f-rpm') + ((c >> b) & 1 ? ' on' : '') + '">' + ((c >> b) & 1) + '<br><small>' + b + '</small></span>').join('') + '</div><p class="cap">CABEZAL: bit 7 = hay programa; bits 6..0 = peso máximo en kg → <b>' + ok.pp + ' kg</b> = ' + ok.lim + ' décimas.</p>' +
      '<div class="bitrow">' + Array.from({ length: 16 }, (_, k) => 15 - k).map(b => '<span class="' + (b === 15 ? 'f-fin' : 'f-seg') + ((t >> b) & 1 ? ' on' : '') + '">' + ((t >> b) & 1) + '<br><small>' + b + '</small></span>').join('') + '</div><p class="cap">TAMBOR: bit 15 = puerta cerrada; bits 14..0 = peso real en décimas → <b>' + ok.pt + ' décimas</b> = ' + (ok.pt / 10).toFixed(1) + ' kg.</p>' +
      '<table class="t small chk"><thead><tr><th>Condición</th><th>Expresión</th><th>Bien escrita</th><th>Tal cual la solución oficial (sin paréntesis)</th></tr></thead><tbody>' +
      row('Hay programa seleccionado', ok.c1, lit.c1, '<code>(programa &amp; 0x80) != 0</code>') + row('Puerta cerrada', ok.c2, lit.c2, '<code>(estadoTambor &amp; 0x8000) != 0</code>') + row('Hay ropa', ok.c3, lit.c3, '<code>pesoTambor &gt; 0</code>') + row('No supera el máximo', ok.c4, lit.c4, '<code>pesoPrograma * 10 &gt;= pesoTambor</code>') +
      '<tr><td><b>Resultado</b></td><td></td><td class="' + (ok.ok ? 'okc' : 'nok') + '">' + (ok.ok ? 'INICIA' : 'ALARMA 5 s') + '</td><td class="' + (lit.ok ? 'okc' : 'nok') + '">' + (lit.ok ? 'INICIA' : 'ALARMA 5 s') + '</td></tr></tbody></table>' +
      (ok.ok !== lit.ok ? '<p class="bad"><b>Acá difieren.</b> En C, <code>!=</code> se evalúa antes que <code>&amp;</code>: <code>programa &amp; 0x80 != 0</code> es <code>programa &amp; (0x80 != 0)</code> = <code>programa &amp; 1</code>, que mira el bit 0 en lugar del 7.</p>' : '<p class="cap">Con estos valores las dos formas coinciden, pero solo por casualidad (el bit 0 y el bit 7 valen lo mismo).</p>');
  }
  box.addEventListener('click', e => { const d = e.target.dataset; if (d.c) { cab.value = d.c; tam.value = d.t; draw(); } });
  box.addEventListener('input', draw); draw();
}

// ---------- 3) simulador con lavarropa animado ----------
function washSVG() {
  const valv = [['jabón', 90, '#b46ad6'], ['suavizante', 150, '#f0b429'], ['agua', 210, '#3b9ae1']];
  let s = '<svg viewBox="0 0 300 290"><rect x="30" y="52" width="240" height="228" rx="16" fill="#eaf0f9" stroke="#b9c4d6" stroke-width="2"/>';
  valv.forEach(([n, x, c], i) => { s += '<rect x="' + (x - 6) + '" y="20" width="12" height="32" fill="#9aa6ba" rx="2"/><text x="' + x + '" y="14" text-anchor="middle" font-size="10" fill="#445">' + n + '</text>' + [0, 1].map(k => '<circle class="drop v' + i + '" cx="' + x + '" cy="' + (54 + k * 0) + '" r="4.5" fill="' + c + '" style="animation-delay:' + (k * .35) + 's"/>').join(''); });
  s += '<circle class="lamp" cx="62" cy="76" r="9" stroke="#333"/><text x="62" y="98" font-size="9" text-anchor="middle" fill="#445">alarma</text><text x="236" y="80" text-anchor="end" font-size="15" font-weight="700" fill="#223a5e" class="rpmt">0 rpm</text>' +
    '<circle cx="150" cy="185" r="72" fill="#fff" stroke="#8aa0c0" stroke-width="7" class="door"/><circle cx="150" cy="185" r="62" fill="#dbe8f7"/><g class="drum">' +
    [0, 60, 120].map(a => '<line x1="150" y1="130" x2="150" y2="240" stroke="#7d93b5" stroke-width="5" stroke-linecap="round" transform="rotate(' + a + ' 150 185)"/>').join('') + '<circle cx="150" cy="140" r="7" fill="#e0702b"/></g>' +
    '<text x="150" y="276" text-anchor="middle" font-size="10" fill="#445" class="doort">puerta cerrada</text></svg>';
  return s.replace(/transform-origin:150px 175px/g, '');
}
function stateSVG() {
  const N = { E: [120, 90, 'ESPERO', 'INICIO'], A: [120, 215, 'ALARMA', ''], L: [330, 90, 'LEO', 'INSTRUCCIÓN'], X: [520, 90, 'EJECUTO', 'INSTRUCCIÓN'] };
  let s = '<svg viewBox="0 0 640 260" class="fig">' + '<defs><marker id="ea" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#667"/></marker></defs>';
  const E = [['E>A', 'M100,116 L100,190', 62, 160, 'inválido'], ['A>E', 'M142,190 L142,116', 150, 165, '50 pulsos'], ['E>L', 'M180,90 L268,90', 224, 80, 'botón válido'], ['L>X', 'M392,90 L458,90', 425, 80, 'main lee'], ['X>L', 'M500,64 Q425,10 350,64', 425, 24, 'vence y hay otra'], ['X>E', 'M520,116 Q340,250 162,112', 340, 220, 'vence la última']];
  E.forEach(([k, d, x, y, t]) => { s += '<path class="edge" data-e="' + k + '" d="' + d + '" marker-end="url(#ea)"/><text x="' + x + '" y="' + y + '" font-size="11" fill="#445" text-anchor="' + (k === 'E>A' ? 'end' : 'middle') + '">' + t + '</text>'; });
  Object.entries(N).forEach(([k, [x, y, a, b]]) => { s += '<g class="stnode" data-s="' + k + '"><ellipse cx="' + x + '" cy="' + y + '" rx="64" ry="27"/><text x="' + x + '" y="' + (b ? y - 3 : y + 5) + '" text-anchor="middle">' + a + '</text>' + (b ? '<text x="' + x + '" y="' + (y + 12) + '" text-anchor="middle" font-size="11">' + b + '</text>' : '') + '</g>'; });
  return s + '</svg>';
}
function simW(box) {
  box.classList.add('espsim');
  box.innerHTML = '<div class="simt">▶ El lavarropa Espumita funcionando, evento por evento</div>' +
    '<div class="cfg"><span><b>Escenario:</b></span>' + Object.keys(ESC).map(k => '<button data-sc="' + k + '">' + ESC[k].t.split(':')[0] + '</button>').join('') +
    '<label><input type="checkbox" class="lit"> condición con el error de precedencia</label></div>' +
    '<div class="cfg"><span class="scd"></span></div>' +
    '<div class="cfg">CABEZAL 0x<input type="text" class="cab" size="3"> TAMBOR 0x<input type="text" class="tam" size="5"> instrucciones (hex, en orden): <input type="text" class="wide ins"></div>' +
    '<div class="grid3"><div><div class="wash">' + washSVG() + '</div></div><div><div class="vars"><div class="var"><small>estado</small><span class="stbadge stE sb">ESPERO_INICIO</span></div><div class="var"><small>tics</small><b class="vt">0</b></div>' +
    '<div class="var big"><small>progreso de la orden / alarma</small><div class="pbar"><i></i></div><span class="cap pt"></span></div>' +
    '<div class="var big"><small>CONTROL (16 bits, solo escritura)</small><div class="bitrow cbits"></div><span class="cap cw"></span></div>' +
    '<div class="var big"><small>cola de PROGRAMA_INSTRUCCION (una lectura = avanza)</small><div class="queue"></div></div></div></div></div>' +
    '<div class="row evbtns"><button data-ev="boton">Botón inicio</button><button data-ev="tick">Pulso (0,1 s)</button><button data-ev="tick10">10 pulsos</button><button class="play" data-ev="play">▶ reproducir escenario</button><button data-ev="reset">Reiniciar</button> velocidad <input type="range" class="vel" min="1" max="10" value="5"></div>' +
    '<div class="svgst">' + stateSVG() + '</div><div class="desc">Elegí un escenario y apretá <b>Botón inicio</b>, o reproducí todo.</div><div class="log"></div>' +
    '<h3 style="margin:16px 18px 0">El código que se ejecuta (las líneas resaltadas son las que corrieron en el último evento)</h3>' + codeHTML('c' + Math.random().toString(36).slice(2, 7));

  let sim, esc = 'B', timer = null, scriptTick = 0;
  const q = s => $(s, box);
  function cfgFromUI() { return { cab: ph(q('.cab').value) & 0xFF, tam: ph(q('.tam').value) & 0xFFFF, instr: q('.ins').value.split(/[ ,;]+/).filter(Boolean).map(ph).filter(x => !isNaN(x)), literal: q('.lit').checked }; }
  function reset(keepUI) {
    stop(); if (!keepUI) { const e = ESC[esc]; q('.cab').value = hx(e.cab, 2); q('.tam').value = hx(e.tam, 4); q('.ins').value = e.instr.map(x => hx(x, 8)).join(', '); }
    sim = nuevo(cfgFromUI()); scriptTick = 0; q('.log').innerHTML = ''; q('.scd').innerHTML = '<i>' + ESC[esc].d + '</i>'; hlCode(box, []); render(null);
  }
  function render(r) {
    const s = sim, name = ST[s.estado];
    const sb = q('.sb'); sb.className = 'stbadge st' + s.estado + ' sb'; sb.textContent = name;
    q('.vt').textContent = s.tics;
    box.querySelectorAll('.stnode').forEach(n => n.classList.toggle('cur', n.dataset.s === s.estado));
    if (r && r.trans) { const p = box.querySelector('.edge[data-e="' + r.trans + '"]'); if (p) { p.classList.add('flash'); setTimeout(() => p.classList.remove('flash'), 1100); } }
    let obj = 0, lab = '';
    if (s.estado === 'X') { obj = ((s.instr >>> 15) & 0xFFFF) * 10; lab = 'orden nº ' + s.idx + ': ' + s.tics + ' de ' + obj + ' pulsos (' + (s.tics / 10).toFixed(1) + ' s de ' + obj / 10 + ' s)'; }
    else if (s.estado === 'A') { obj = 50; lab = 'alarma: ' + s.tics + ' de 50 pulsos (' + (s.tics / 10).toFixed(1) + ' s de 5 s)'; }
    else lab = 'sin cuenta en curso';
    q('.pbar i').style.width = (obj ? Math.min(100, 100 * s.tics / obj) : 0) + '%'; q('.pt').textContent = lab;
    const ctl = s.control, cc = b => b === 0 ? 'f-ala' : b <= 3 ? 'f-val' : 'f-rpm';
    q('.cbits').innerHTML = Array.from({ length: 16 }, (_, k) => 15 - k).map(b => '<span class="' + cc(b) + ((ctl >> b) & 1 ? ' on' : '') + '">' + ((ctl >> b) & 1) + '<br><small>' + b + '</small></span>').join('');
    const rpm = (ctl >> 4) & 0xFFF, vj = (ctl >> 3) & 1, vs = (ctl >> 2) & 1, va = (ctl >> 1) & 1, al = ctl & 1;
    q('.cw').textContent = '0x' + hx(ctl, 4) + ' = ' + rpm + ' rpm' + [vj ? 'jabón' : '', vs ? 'suavizante' : '', va ? 'agua' : ''].filter(Boolean).map(x => ' + ' + x).join('') + (al ? ' + alarma' : '');
    const dr = q('.drum'); dr.classList.toggle('run', rpm > 0); if (rpm > 0) dr.style.animationDuration = Math.max(0.3, 480 / rpm) + 's';
    q('.rpmt').textContent = rpm + ' rpm'; q('.lamp').classList.toggle('on', !!al);
    [vj, vs, va].forEach((v, i) => box.querySelectorAll('.drop.v' + i).forEach(d => d.classList.toggle('open', !!v)));
    const cerr = (sim.cfg.tam & 0x8000) !== 0; q('.door').setAttribute('stroke', cerr ? '#2a8a3f' : '#d1342e'); q('.doort').textContent = cerr ? 'puerta cerrada' : 'puerta ABIERTA'; q('.doort').setAttribute('fill', cerr ? '#445' : '#d1342e');
    const qi = s.cfg.instr; q('.queue').innerHTML = '<table class="t small"><tbody>' + qi.map((x, i) => '<tr><td>' + (i + 1) + '</td><td><code>0x' + hx(x, 8) + '</code></td><td>' + (i < s.idx ? '<span class="cap">ya leída</span>' : i === s.idx ? '◀ próxima lectura' : '') + '</td></tr>').join('') + '<tr><td>…</td><td><code>basura</code></td><td>' + (s.idx >= qi.length ? '<b class="bad">◀ si se lee acá, es basura</b>' : '') + '</td></tr></tbody></table>';
  }
  function logEv(r, extra) {
    const l = q('.log'); const d = document.createElement('div');
    d.innerHTML = '<b>' + (r.nombre === 'main' ? 'main' : r.nombre + (r.nombre === 'Pulso del reloj' ? ' nº ' + sim.pulsos : '')) + '</b> · ' + r.desc; l.prepend(d);
    q('.desc').innerHTML = '<b>' + r.nombre + '</b> — ' + r.desc; hlCode(box, r.hl);
  }
  function runMain() { const m = evMain(sim); if (m) { logEv(m); render(m); } }
  function doEv(k) {
    let r;
    if (k === 'boton') r = evBoton(sim); else r = evTick(sim);
    logEv(r); render(r); runMain();
  }
  function stop() { if (timer) { clearTimeout(timer); timer = null; } const b = q('[data-ev=play]'); b.textContent = '▶ reproducir escenario'; b.classList.remove('on'); }
  function play() {
    if (timer) { stop(); return; }
    if (sim.estado !== 'E' || sim.pulsos > 0) reset(true);
    const b = q('[data-ev=play]'); b.textContent = '⏸ pausar'; b.classList.add('on');
    doEv('boton');
    (function loop() {
      timer = setTimeout(() => {
        scriptTick++; if (ESC[esc].extra.includes(scriptTick)) doEv('boton');
        doEv('tick');
        if (sim.estado === 'E' || scriptTick > 400) { stop(); return; }
        loop();
      }, 1000 / (q('.vel').value * 3));
    })();
  }
  box.addEventListener('click', e => {
    const d = e.target.dataset;
    if (d.sc) { esc = d.sc; reset(false); }
    else if (d.ev === 'boton') doEv('boton');
    else if (d.ev === 'tick') doEv('tick');
    else if (d.ev === 'tick10') { for (let i = 0; i < 10; i++) doEv('tick'); }
    else if (d.ev === 'reset') reset(true);
    else if (d.ev === 'play') play();
  });
  ['.cab', '.tam', '.ins'].forEach(s => q(s).addEventListener('change', () => reset(true)));
  q('.lit').addEventListener('change', () => { sim.cfg.literal = q('.lit').checked; });
  reset(false);
}

// ---------- 4) tabla de seguimiento generada con el mismo motor ----------
function traceW(box) {
  const e = ESC[box.dataset.sc]; const cfg = { cab: e.cab, tam: e.tam, instr: e.instr, literal: false }; const s = nuevo(cfg);
  const rows = []; const row = (ev, extra) => rows.push([ev, ST[s.estado], s.tics, '0x' + hx(s.control, 4), s.idx]);
  rows.push(['Arranque', ST[s.estado], 0, '0x0000', 0]);
  let r = evBoton(s); row('Botón inicio'); let m = evMain(s); if (m) row('main lee la orden ' + s.idx);
  let guard = 0, pend = 0, last = s.estado;
  while (s.estado !== 'E' && guard++ < 400) {
    const before = s.estado; r = evTick(s);
    if (r.trans) { row('Pulso ' + s.pulsos + (r.trans === 'X>E' || r.trans === 'A>E' ? ' (vence' + (r.trans === 'X>E' ? ' la última' : '') + ')' : ' (vence la orden)')); m = evMain(s); if (m) row('main lee la orden ' + s.idx); }
    else if (s.tics === 1 || (s.estado === 'X' && s.tics === ((s.instr >>> 15) & 0xFFFF) * 10 - 1) || (s.estado === 'A' && s.tics === 49)) row('Pulso ' + s.pulsos);
  }
  box.innerHTML = '<table class="t small"><thead><tr><th>Evento</th><th>Estado después</th><th>tics</th><th>CONTROL</th><th>Lecturas del puerto de instrucciones</th></tr></thead><tbody>' + rows.map(x => '<tr>' + x.map((c, i) => '<td>' + (i === 3 ? '<code>' + c + '</code>' : c) + '</td>').join('') + '</tr>').join('') + '</tbody></table>';
}

const W = { esp_fields: fieldsW, esp_valida: validaW, esp_sim: simW, esp_trace: traceW };
document.querySelectorAll('.widget').forEach(b => { const f = W[b.dataset.w]; if (f) { try { f(b); } catch (err) { b.innerHTML = '<p class="bad">Error en la visualización: ' + err + '</p>'; console.error(err); } } });
window.ESPUMITA = { valida, nuevo, evBoton, evTick, evMain, ESC };
})();
