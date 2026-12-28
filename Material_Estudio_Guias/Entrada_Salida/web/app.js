// Libro interactivo de E/S e interrupciones: simulador de stack 8086 y otras visualizaciones.
(function () {
'use strict';
const $ = (s, r) => (r || document).querySelector(s);
const el = (tag, attrs, html) => { const e = document.createElement(tag); if (attrs) for (const k in attrs) e.setAttribute(k, attrs[k]); if (html !== undefined) e.innerHTML = html; return e; };
const hex = (v, d) => (v >>> 0).toString(16).toUpperCase().padStart(d || 4, '0');
const H = v => hex(v, 4) + 'h';

// ====================== Mini 8086 ======================
const R16 = ['AX', 'BX', 'CX', 'DX', 'SI', 'DI', 'BP', 'SP', 'CS', 'DS', 'ES', 'SS', 'IP'];
const R8 = { AL: ['AX', 0], AH: ['AX', 8], BL: ['BX', 0], BH: ['BX', 8], CL: ['CX', 0], CH: ['CX', 8], DL: ['DX', 0], DH: ['DX', 8] };
const FBITS = { CF: 0, PF: 2, AF: 4, ZF: 6, SF: 7, TF: 8, IF: 9, DF: 10, OF: 11 };

function newState(init) {
  const s = { r: {}, f: { CF: 0, PF: 0, AF: 0, ZF: 0, SF: 0, TF: 0, IF: 1, DF: 0, OF: 0 }, mem: {}, ports: Object.assign({}, init.ports || {}), out: [], note: '' };
  R16.forEach(k => s.r[k] = 0);
  for (const k in (init.regs || {})) s.r[k] = init.regs[k];
  if (init.flags !== undefined) setFlags(s, init.flags);
  for (const a in (init.mem || {})) wr16(s, parseInt(a, 16), init.mem[a]);
  return s;
}
function flagsWord(s) { let w = 0x0002; for (const k in FBITS) if (s.f[k]) w |= 1 << FBITS[k]; return w; }
function setFlags(s, w) { for (const k in FBITS) s.f[k] = (w >> FBITS[k]) & 1; }
function phys(seg, off) { return ((seg << 4) + (off & 0xFFFF)) & 0xFFFFF; }
function rd8(s, a) { return s.mem[a] === undefined ? null : s.mem[a]; }
function wr16(s, a, v) { s.mem[a] = v & 0xFF; s.mem[a + 1] = (v >> 8) & 0xFF; }
function rd16(s, a) { const l = rd8(s, a), h = rd8(s, a + 1); return (l === null || h === null) ? null : (h << 8) | l; }
function push(s, v) { s.r.SP = (s.r.SP - 2) & 0xFFFF; wr16(s, phys(s.r.SS, s.r.SP), v); }
function pop(s) { const v = rd16(s, phys(s.r.SS, s.r.SP)); s.r.SP = (s.r.SP + 2) & 0xFFFF; return v === null ? 0 : v; }
function getR(s, n) { if (R8[n]) { const [b, sh] = R8[n]; return (s.r[b] >> sh) & 0xFF; } return s.r[n]; }
function setR(s, n, v) { if (R8[n]) { const [b, sh] = R8[n]; s.r[b] = (s.r[b] & ~(0xFF << sh) | ((v & 0xFF) << sh)) & 0xFFFF; } else s.r[n] = v & 0xFFFF; }
function isReg(n) { return R16.includes(n) || !!R8[n]; }
function width(n) { return R8[n] ? 8 : 16; }
function num(t) { t = t.trim(); if (/^[0-9][0-9A-F]*h$/i.test(t)) return parseInt(t.slice(0, -1), 16); if (/^0x/i.test(t)) return parseInt(t, 16); return parseInt(t, 10); }
function val(s, t) { t = t.trim(); return isReg(t.toUpperCase()) ? getR(s, t.toUpperCase()) : num(t); }
function szp(s, v, w) { const m = w === 8 ? 0xFF : 0xFFFF; v &= m; s.f.ZF = v === 0 ? 1 : 0; s.f.SF = (v >> (w - 1)) & 1; let p = 0, x = v & 0xFF; while (x) { p ^= x & 1; x >>= 1; } s.f.PF = p ? 0 : 1; }
function logic(s, v, w) { szp(s, v, w); s.f.CF = 0; s.f.OF = 0; }
function arith(s, a, b, w, sub) {
  const m = w === 8 ? 0xFF : 0xFFFF, sg = 1 << (w - 1);
  const r = sub ? (a - b) : (a + b);
  s.f.CF = sub ? (a < b ? 1 : 0) : (r > m ? 1 : 0);
  const rr = r & m;
  s.f.OF = sub ? (((a ^ b) & (a ^ rr) & sg) ? 1 : 0) : ((~(a ^ b) & (a ^ rr) & sg) ? 1 : 0);
  szp(s, rr, w);
  return rr;
}

// Ejecuta una línea. Devuelve el próximo CS:IP.
function exec(s, line) {
  const txt = line.t.split(';')[0].trim();
  const next = { cs: s.r.CS, ip: (line.ip + (line.sz || 2)) & 0xFFFF };
  s.note = '';
  if (txt.startsWith('⚡')) {                     // pedido de interrupción de hardware aceptado
    const n = line.tipo;
    push(s, flagsWord(s)); s.f.IF = 0; s.f.TF = 0;
    push(s, s.r.CS); push(s, line.ret !== undefined ? line.ret : line.ip);
    const ip = rd16(s, 4 * n), cs = rd16(s, 4 * n + 2);
    s.note = 'Vector: IP = [' + H(4 * n) + '] = ' + H(ip) + ', CS = [' + H(4 * n + 2) + '] = ' + H(cs);
    return { cs, ip };
  }
  const m = txt.match(/^(\w+)\s*(.*)$/); if (!m) return next;
  const op = m[1].toUpperCase(); const args = m[2] ? m[2].split(',').map(x => x.trim()) : [];
  const A = (args[0] || '').toUpperCase(), B = args[1];
  switch (op) {
    case 'MOV':
      if (/WORD PTR ES:\[/i.test(args[0])) { const off = num(args[0].match(/\[(.*)\]/)[1]); wr16(s, phys(s.r.ES, off), val(s, B)); }
      else setR(s, A, val(s, B));
      break;
    case 'XOR': { const r = getR(s, A) ^ val(s, B); setR(s, A, r); logic(s, r, width(A)); break; }
    case 'AND': { const r = getR(s, A) & val(s, B); setR(s, A, r); logic(s, r, width(A)); break; }
    case 'OR': { const r = getR(s, A) | val(s, B); setR(s, A, r); logic(s, r, width(A)); break; }
    case 'TEST': { logic(s, getR(s, A) & val(s, B), width(A)); break; }
    case 'NOT': setR(s, A, ~getR(s, A)); break;
    case 'ADD': setR(s, A, arith(s, getR(s, A), val(s, B), width(A), false)); break;
    case 'SUB': setR(s, A, arith(s, getR(s, A), val(s, B), width(A), true)); break;
    case 'CMP': arith(s, getR(s, A), val(s, B), width(A), true); break;
    case 'INC': { const cf = s.f.CF; setR(s, A, arith(s, getR(s, A), 1, width(A), false)); s.f.CF = cf; break; }
    case 'DEC': { const cf = s.f.CF; setR(s, A, arith(s, getR(s, A), 1, width(A), true)); s.f.CF = cf; break; }
    case 'PUSH': push(s, getR(s, A)); break;
    case 'POP': setR(s, A, pop(s)); break;
    case 'PUSHF': push(s, flagsWord(s)); break;
    case 'POPF': setFlags(s, pop(s)); break;
    case 'CLI': s.f.IF = 0; break;
    case 'STI': s.f.IF = 1; break;
    case 'IN': { const port = (args[1] || '').toUpperCase() === 'DX' ? s.r.DX : num(args[1]); const v = s.ports[port] !== undefined ? s.ports[port] : 0; setR(s, A, v); s.note = 'El controlador entrega ' + hex(v, width(A) / 4) + 'h desde el puerto ' + H(port); break; }
    case 'OUT': { const port = A === 'DX' ? s.r.DX : num(args[0]); const v = getR(s, B.toUpperCase()); s.out.push([port, v]); s.note = 'Se escribe ' + hex(v, B.length === 2 && B.toUpperCase()[1] === 'L' ? 2 : 4) + 'h en el puerto ' + H(port); break; }
    case 'CALL': push(s, next.ip); return { cs: s.r.CS, ip: line.to };
    case 'RET': return { cs: s.r.CS, ip: pop(s) };
    case 'RETF': { const ip = pop(s), cs = pop(s); return { cs, ip }; }
    case 'IRET': { const ip = pop(s), cs = pop(s); setFlags(s, pop(s)); return { cs, ip }; }
    case 'JMP': return { cs: s.r.CS, ip: line.to };
  }
  return next;
}

const SC = window.ESCENARIOS = {};
function sc(id, o) { SC[id] = o; }

// ---------- Escenarios ----------
sc('pushpop', { title: 'PUSH y POP: la pila crece hacia abajo', regs: { SS: 0x3000, SP: 0x1000, AX: 0x1234, BX: 0xABCD, CS: 0x1000, IP: 0x0100 }, flags: 0x0202,
  code: [
    { t: 'PUSH AX', ip: 0x0100, sz: 1, d: 'SP baja 2 (1000h → 0FFEh) y se copia AX en SS:0FFEh. En memoria la palabra 1234h queda como dos bytes: 34h (parte baja) en la dirección menor y 12h en la mayor.' },
    { t: 'PUSH BX', ip: 0x0101, sz: 1, d: 'SP baja otra vez (0FFCh) y BX queda arriba de AX. El último en entrar es el primero en salir (LIFO).' },
    { t: 'MOV AX, 0000h', ip: 0x0102, sz: 3, d: 'Se destruye AX a propósito: su valor viejo solo existe ahora en la pila.' },
    { t: 'MOV BX, 0000h', ip: 0x0105, sz: 3, d: 'Lo mismo con BX.' },
    { t: 'POP BX', ip: 0x0108, sz: 1, d: 'Se lee la palabra apuntada por SP (ABCDh, la última que entró) y SP sube 2. La celda no se borra: queda "basura" que se pisará en el próximo PUSH.' },
    { t: 'POP AX', ip: 0x0109, sz: 1, d: 'Se recupera 1234h y SP vuelve a 1000h: la pila quedó balanceada (mismo SP que al principio).' }] });
sc('poporden', { title: 'POP en el orden equivocado: los registros se intercambian', regs: { SS: 0x3000, SP: 0x1000, AX: 0x1111, DX: 0x2222, CS: 0x1000, IP: 0x0100 }, flags: 0x0202,
  code: [
    { t: 'PUSH AX', ip: 0x0100, sz: 1, d: 'Entra AX = 1111h.' },
    { t: 'PUSH DX', ip: 0x0101, sz: 1, d: 'Entra DX = 2222h; queda arriba.' },
    { t: 'POP AX', ip: 0x0102, sz: 1, d: 'ERROR: el tope es DX, así que AX recibe 2222h.' },
    { t: 'POP DX', ip: 0x0103, sz: 1, d: 'DX recibe 1111h. SP quedó bien (1000h) pero AX y DX se intercambiaron: el programa interrumpido seguiría con valores equivocados.' }] });
sc('callret', { title: 'CALL y RET: la dirección de retorno viaja por la pila', regs: { SS: 0x3000, SP: 0x1000, AX: 0, BX: 0x0F0F, CS: 0x1000, IP: 0x0100 }, flags: 0x0202,
  code: [
    { t: 'MOV AX, 0005h', ip: 0x0100, sz: 3, d: 'Programa principal.' },
    { t: 'CALL doble', ip: 0x0103, sz: 3, to: 0x0300, d: 'CALL cercano: apila la dirección de la instrucción siguiente (IP = 0106h) y salta a doble (IP = 0300h). CS no cambia.' },
    { t: 'PUSH BX', ip: 0x0300, sz: 1, d: 'La subrutina salva BX porque lo va a usar.' },
    { t: 'MOV BX, AX', ip: 0x0301, sz: 2, d: 'BX = 5.' },
    { t: 'ADD AX, BX', ip: 0x0303, sz: 2, d: 'AX = 5 + 5 = 10 = 000Ah.' },
    { t: 'POP BX', ip: 0x0305, sz: 1, d: 'BX recupera 0F0Fh. Ahora el tope de la pila vuelve a ser la dirección de retorno.' },
    { t: 'RET', ip: 0x0306, sz: 1, d: 'RET saca una palabra del tope y la carga en IP (0106h). Si la subrutina hubiera dejado algo apilado, RET saltaría a ese valor.' },
    { t: 'MOV CX, AX', ip: 0x0106, sz: 2, d: 'El principal sigue donde había quedado, con AX = 000Ah.' }] });
sc('pushfcli', { title: 'PUSHF / CLI / POPF conserva el IF que había', regs: { SS: 0x3000, SP: 0x1000, CS: 0x1000, IP: 0x0100, ES: 0 }, flags: 0x0202,
  code: [
    { t: 'PUSHF', ip: 0x0100, sz: 1, d: 'Apila FLAGS entero (0202h: bit 9 = IF = 1, bit 1 siempre en 1). SP baja 2.' },
    { t: 'CLI', ip: 0x0101, sz: 1, d: 'IF = 0: desde ahora la CPU no acepta pedidos por INTR (NMI sí).' },
    { t: 'MOV WORD PTR ES:[0024h], 000Ah', ip: 0x0102, sz: 7, d: 'Zona protegida: nadie puede interrumpir entre esta escritura y la siguiente.' },
    { t: 'MOV WORD PTR ES:[0026h], 3340h', ip: 0x0109, sz: 7, d: 'Entrada del tipo 9 completa.' },
    { t: 'POPF', ip: 0x0110, sz: 1, d: 'Recupera FLAGS tal como estaba: IF vuelve a 1 porque antes era 1. Si antes hubiera sido 0, quedaría en 0.' }] });
sc('clisti', { title: 'CLI / STI cuando las interrupciones ya estaban deshabilitadas', regs: { SS: 0x3000, SP: 0x1000, CS: 0x1000, IP: 0x0100, ES: 0 }, flags: 0x0002,
  code: [
    { t: 'CLI', ip: 0x0100, sz: 1, d: 'IF ya era 0 (por ejemplo, estamos dentro de otra rutina de interrupción o en una sección que alguien protegió). CLI no cambia nada.' },
    { t: 'MOV WORD PTR ES:[0024h], 000Ah', ip: 0x0101, sz: 7, d: 'Escritura protegida.' },
    { t: 'MOV WORD PTR ES:[0026h], 3340h', ip: 0x0108, sz: 7, d: 'Escritura protegida.' },
    { t: 'STI', ip: 0x010F, sz: 1, d: 'PROBLEMA: STI pone IF = 1 aunque quien nos llamó lo tenía en 0. Con PUSHF/CLI/POPF esto no pasa.' }] });
sc('instalar', { title: 'Instalar la rutina del tipo 9 (rutina en 3340h:000Ah)', regs: { SS: 0x3000, SP: 0x1000, AX: 0x5A5A, CS: 0x1000, IP: 0x0100, ES: 0x2000 }, flags: 0x0202, memview: [0x0020, 12],
  code: [
    { t: 'CLI', ip: 0x0100, sz: 1, d: 'Que no llegue una interrupción mientras la entrada está a medio escribir.' },
    { t: 'XOR AX, AX', ip: 0x0101, sz: 2, d: 'Cada bit de AX XOR el mismo bit da 0: AX = 0000h. Además ZF = 1, CF = 0, OF = 0 (MOV AX, 0 haría lo mismo con AX pero no tocaría las banderas).' },
    { t: 'MOV ES, AX', ip: 0x0103, sz: 2, d: 'No existe MOV ES, inmediato: a un registro de segmento se carga desde otro registro. ES = 0000h → ES:x es la dirección física x, donde está la tabla.' },
    { t: 'MOV WORD PTR ES:[0024h], 000Ah', ip: 0x0105, sz: 7, d: '4 × 9 = 36 = 24h. Se escribe el desplazamiento (IP) de la rutina. WORD PTR: se escriben 2 bytes (0Ah en 00024h y 00h en 00025h).' },
    { t: 'MOV WORD PTR ES:[0026h], 3340h', ip: 0x010C, sz: 7, d: '4 × 9 + 2 = 38 = 26h. Se escribe el segmento (CS): 40h en 00026h y 33h en 00027h. Ahora CS:IP = 3340h:000Ah → 33400h + 0Ah = 3340Ah.' },
    { t: 'STI', ip: 0x0113, sz: 1, d: 'IF = 1: la entrada ya está completa y la CPU puede aceptar pedidos.' }] });
const VEC9 = { '0024': 0x000A, '0026': 0x3340 };
const INTCODE = (fin) => [
  { t: 'MOV AX, 1111h', ip: 0x01FD, sz: 3, d: 'El programa principal trabaja con AX = 1111h y DX = 2222h. Al terminar esta instrucción, IP = 0200h (la próxima).' },
  { t: '⚡ el 8259 pide INTR, la CPU acepta (IF = 1), INTA, tipo 9', ip: 0x0200, sz: 0, tipo: 9, ret: 0x0200, d: 'Hardware, sin instrucción: apila FLAGS (0202h), pone IF = 0 y TF = 0, apila CS (1000h) y apila IP (0200h, la instrucción que NO llegó a ejecutarse). Lee IP de 0000:0024h y CS de 0000:0026h.' },
  { t: 'PUSH AX', ip: 0x000A, sz: 1, d: 'Primera instrucción de la rutina (3340h:000Ah). Salva AX porque lo va a usar.' },
  { t: 'PUSH DX', ip: 0x000B, sz: 1, d: 'Salva DX.' },
  { t: 'MOV DX, 0060h', ip: 0x000C, sz: 3, d: 'DX = dirección del puerto de datos del dispositivo.' },
  { t: 'IN AL, DX', ip: 0x000F, sz: 1, d: 'Lee el dato (41h). AL es la mitad baja de AX: AX cambió, por eso había que salvarlo.' },
  { t: 'OUT DX, AL', ip: 0x0010, sz: 1, d: '(Ejemplo de uso del dato: lo devuelve a un puerto.)' },
  { t: 'POP DX', ip: 0x0011, sz: 1, d: 'Restaura DX (orden inverso a los PUSH).' },
  { t: 'POP AX', ip: 0x0012, sz: 1, d: 'Restaura AX = 1111h. El tope vuelve a ser el IP de retorno que apiló el hardware.' }].concat(fin);
sc('interrupcion', { title: 'Interrupción completa: hardware, rutina e IRET', regs: { SS: 0x3000, SP: 0x1000, AX: 0, DX: 0x2222, CS: 0x1000, IP: 0x01FD, ES: 0 }, flags: 0x0202, mem: VEC9, ports: { 0x60: 0x41 }, memview: [0x0024, 4],
  code: INTCODE([
    { t: 'IRET', ip: 0x0013, sz: 1, d: 'Desapila IP (0200h), CS (1000h) y FLAGS (0202h): IF vuelve a 1 solo, sin STI ni POPF. SP vuelve a 1000h.' },
    { t: 'MOV BX, AX', ip: 0x0200, sz: 2, d: 'El principal sigue en 1000h:0200h con AX = 1111h y DX = 2222h, como si nada hubiera pasado.' }]) });
sc('retmal', { title: 'Error: terminar la rutina con RET', regs: { SS: 0x3000, SP: 0x1000, AX: 0, DX: 0x2222, CS: 0x1000, IP: 0x01FD, ES: 0 }, flags: 0x0202, mem: VEC9, ports: { 0x60: 0x41 },
  code: INTCODE([
    { t: 'RET', ip: 0x0013, sz: 1, d: 'RET (cercano) saca solo IP = 0200h. CS sigue en 3340h: la CPU salta a 3340h:0200h, que no es el programa interrumpido. En la pila quedan CS y FLAGS (SP = 0FFCh) e IF queda en 0: no entran más interrupciones.' }]) });
sc('retfmal', { title: 'Error: terminar la rutina con RETF', regs: { SS: 0x3000, SP: 0x1000, AX: 0, DX: 0x2222, CS: 0x1000, IP: 0x01FD, ES: 0 }, flags: 0x0202, mem: VEC9, ports: { 0x60: 0x41 },
  code: INTCODE([
    { t: 'RETF', ip: 0x0013, sz: 1, d: 'RETF saca IP y CS: vuelve al lugar correcto (1000h:0200h), pero FLAGS queda en la pila (SP = 0FFEh, desbalanceada) e IF sigue en 0: el sistema ya no atiende interrupciones.' }]) });


// reproducción automática de un widget con pasos
function autoplay(box, getK, setK, max, draw, ms) {
  const btn = document.createElement('button'); btn.className = 'play'; btn.textContent = '▶ reproducir';
  box.querySelector('.ctl').insertBefore(btn, box.querySelector('.cnt'));
  let t = null;
  function stop() { clearInterval(t); t = null; btn.textContent = '▶ reproducir'; btn.classList.remove('on'); }
  btn.addEventListener('click', () => {
    if (t) { stop(); return; }
    if (getK() >= max) { setK(0); draw(); }
    btn.textContent = '⏸ pausar'; btn.classList.add('on');
    t = setInterval(() => { if (getK() >= max) { stop(); return; } setK(getK() + 1); draw(); if (getK() >= max) stop(); }, ms || 1300);
  });
  box.querySelector('.ctl').addEventListener('click', e => { if (e.target !== btn && e.target.dataset.a) stop(); });
}
// ---------- Vista del simulador ----------
function stackSim(box) {
  const S0 = SC[box.dataset.esc]; if (!S0) return;
  box.classList.add('sim');
  box.innerHTML = '<div class="simt">▶ Simulador · ' + S0.title + '</div><div class="simg"><div class="code"></div><div class="regs"></div><div class="stk"></div></div><div class="desc"></div><div class="ctl"><button data-a="r">⏮ inicio</button><button data-a="b">◀ atrás</button><button data-a="n">paso ▶</button><button data-a="e">⏭ todo</button><span class="cnt"></span></div>';
  const init = { regs: S0.regs, flags: S0.flags, mem: S0.mem, ports: S0.ports };
  // profundidad máxima para dibujar la pila
  let k = 0; const states = []; { let s = newState(init); states.push(JSON.parse(JSON.stringify(s))); for (const ln of S0.code) { const nx = exec(s, ln); s.r.CS = nx.cs; s.r.IP = nx.ip; states.push(JSON.parse(JSON.stringify(s))); } }
  const sp0 = S0.regs.SP, minSP = Math.min.apply(null, states.map(x => x.r.SP));
  const codeBox = $('.code', box), regBox = $('.regs', box), stkBox = $('.stk', box), desc = $('.desc', box), cnt = $('.cnt', box);
  codeBox.innerHTML = S0.code.map((l, i) => '<div class="ln" data-i="' + i + '"><span class="ad">' + (l.t.startsWith('⚡') ? '' : hex(l.ip)) + '</span>' + l.t.replace(/</g, '&lt;') + '</div>').join('');
  function draw() {
    const s = states[k], prev = states[Math.max(0, k - 1)];
    codeBox.querySelectorAll('.ln').forEach((d, i) => { d.classList.toggle('done', i < k); d.classList.toggle('now', i === k - 1); d.classList.toggle('next', i === k); });
    let rh = '<table class="rt">';
    const rows = [['AX', 'BX', 'CX', 'DX'], ['SI', 'DI', 'BP', 'SP'], ['CS', 'DS', 'ES', 'SS'], ['IP']];
    rows.forEach(rw => { rh += '<tr>' + rw.map(n => { const ch = k > 0 && s.r[n] !== prev.r[n]; let v = hex(s.r[n]); if (['AX', 'BX', 'CX', 'DX'].includes(n)) v = '<b>' + hex(s.r[n] >> 8, 2) + '</b>' + hex(s.r[n] & 0xFF, 2); return '<td class="' + (ch ? 'ch' : '') + '"><span>' + n + '</span>' + v + '</td>'; }).join('') + '</tr>'; });
    const fw = flagsWord(s), pw = flagsWord(prev);
    rh += '<tr><td colspan="4" class="' + (k > 0 && fw !== pw ? 'ch' : '') + '"><span>FLAGS</span>' + hex(fw) + 'h &nbsp; ' + ['OF', 'IF', 'TF', 'SF', 'ZF', 'CF'].map(f => '<i class="fl ' + (s.f[f] ? 'on' : '') + (k > 0 && s.f[f] !== prev.f[f] ? ' ch' : '') + '">' + f + '=' + s.f[f] + '</i>').join(' ') + '</td></tr></table>';
    rh += '<div class="csip">Próxima instrucción: CS:IP = ' + hex(s.r.CS) + 'h:' + hex(s.r.IP) + 'h → física ' + hex(phys(s.r.CS, s.r.IP), 5) + 'h</div>';
    regBox.innerHTML = rh;
    let sh = '<div class="sth">Pila (SS = ' + hex(s.r.SS) + 'h)</div><table class="st">';
    for (let off = sp0; off >= minSP - 2; off -= 2) {
      const a = phys(s.r.SS, off), v = rd16(s, a), live = off >= s.r.SP && off < sp0;
      const pv = rd16(prev, a), ch = k > 0 && v !== pv;
      let lab = '';
      if (off === sp0) lab = 'fondo (antes de empezar)';
      sh += '<tr class="' + (live ? 'live' : 'dead') + (ch ? ' ch' : '') + '"><td class="sa">' + hex(off) + 'h</td><td class="sv">' + (off === sp0 ? '···' : (v === null ? '—' : hex(v) + 'h')) + '</td><td class="sp">' + (off === s.r.SP ? '◀ SP' : '') + (lab ? ' ' + lab : '') + '</td></tr>';
    }
    sh += '</table>';
    if (S0.memview) {
      const [base, n] = S0.memview;
      sh += '<div class="sth">Memoria 0000:' + hex(base) + 'h…</div><table class="st mem">';
      for (let i = 0; i < n; i++) { const a = base + i, v = rd8(s, a), ch = k > 0 && v !== rd8(prev, a); sh += '<tr class="live' + (ch ? ' ch' : '') + '"><td class="sa">' + hex(a, 5) + 'h</td><td class="sv">' + (v === null ? '??' : hex(v, 2) + 'h') + '</td><td class="sp">' + memLabel(a) + '</td></tr>'; }
      sh += '</table>';
    }
    stkBox.innerHTML = sh;
    desc.innerHTML = k === 0 ? 'Estado inicial. Apretá <b>paso ▶</b> para ejecutar la primera instrucción.' : '<b>' + S0.code[k - 1].t.replace(/</g, '&lt;') + '</b> — ' + S0.code[k - 1].d + (s.note ? '<div class="nt">' + s.note + '</div>' : '');
    cnt.textContent = 'paso ' + k + ' de ' + S0.code.length;
  }
  function memLabel(a) { const n = a >> 2, r = a & 3; return ['IP tipo ' + n + ' (byte bajo)', 'IP tipo ' + n + ' (byte alto)', 'CS tipo ' + n + ' (byte bajo)', 'CS tipo ' + n + ' (byte alto)'][r]; }
  box.querySelector('.ctl').addEventListener('click', e => { const a = e.target.dataset.a; if (!a) return; if (a === 'r') k = 0; if (a === 'b') k = Math.max(0, k - 1); if (a === 'n') k = Math.min(S0.code.length, k + 1); if (a === 'e') k = S0.code.length; draw(); });
  autoplay(box, () => k, v => { k = v; }, S0.code.length, draw, 1500);
  draw();
}

// ====================== Frecuencia y período ======================
function fmtT(t) { if (t >= 1) return +t.toPrecision(4) + ' s'; if (t >= 1e-3) return +(t * 1e3).toPrecision(4) + ' ms'; if (t >= 1e-6) return +(t * 1e6).toPrecision(4) + ' µs'; return +(t * 1e9).toPrecision(4) + ' ns'; }
function fmtF(f) { if (f >= 1e6) return +(f / 1e6).toPrecision(4) + ' MHz'; if (f >= 1e3) return +(f / 1e3).toPrecision(4) + ' kHz'; return +f.toPrecision(4) + ' Hz'; }
function freqW(box) {
  const pres = [1, 10, 50, 1000, 20000, 400000];
  box.innerHTML = '<div class="simt">▶ Frecuencia y período</div><div class="flds"><div class="fld"><small>Valores típicos</small><span>' + pres.map(f => '<button data-f="' + f + '">' + fmtF(f) + '</button>').join('') + '</span></div><label class="fld"><small>O escribí la frecuencia</small><span class="pair"><input type="number" min="0.1" step="any" value="10" class="fi"><span class="u">Hz</span></span></label></div><div class="res"><small class="lbl">Período T = 1 / f</small><div class="big o0"></div><div class="sub o1"></div></div><div class="out"></div><svg viewBox="0 0 640 120" class="wave"></svg><div class="flds"><label class="fld"><small>Ventana dibujada</small><select class="win"><option value="1">1 s</option><option value="0.1">100 ms</option><option value="0.01">10 ms</option><option value="0.001">1 ms</option><option value="0.0001">100 µs</option><option value="0.00001">10 µs</option></select></label></div><div class="sub cnt"></div>';
  const fi = $('.fi', box), win = $('.win', box), out = $('.out', box), svg = $('.wave', box), cnt = $('.cnt', box);
  function draw() {
    const f = parseFloat(fi.value) || 1, T = 1 / f, W = parseFloat(win.value);
    $('.o0', box).textContent = fmtT(T); $('.o1', box).innerHTML = 'f = <b>' + fmtF(f) + '</b> = ' + f.toLocaleString('es-UY') + ' ciclos por segundo · 1 / ' + f.toLocaleString('es-UY') + ' s · cada tic, si el timer interrumpe una vez por ciclo';
    const cyc = W / T; let d = '';
    if (cyc > 300) { svg.innerHTML = '<rect x="20" y="30" width="600" height="50" fill="#c8682a" opacity=".25"/><text x="320" y="62" text-anchor="middle" class="ax">' + Math.round(cyc).toLocaleString('es-UY') + ' ciclos en la ventana: demasiados para dibujar. Achicá la ventana.</text>'; }
    else {
      const px = 600 / W; let t = 0, x0 = 20; d = 'M20,80';
      while (t < W) { const x1 = 20 + Math.min(W, t + T / 2) * px, x2 = 20 + Math.min(W, t + T) * px; d += ' L' + (20 + t * px) + ',30 L' + x1 + ',30 L' + x1 + ',80 L' + x2 + ',80'; t += T; }
      let g = '<path d="' + d + '" fill="none" stroke="#3b6ea5" stroke-width="2"/>';
      if (T * px > 40) g += '<line x1="20" y1="100" x2="' + (20 + T * px) + '" y2="100" stroke="#b33" stroke-width="1.5"/><text x="' + (20 + T * px / 2) + '" y="114" text-anchor="middle" class="ax" fill="#b33">T = ' + fmtT(T) + '</text>';
      g += '<text x="620" y="20" text-anchor="end" class="ax">ventana = ' + fmtT(W) + '</text>';
      svg.innerHTML = g;
    }
    cnt.textContent = 'En la ventana entran ' + (W / T).toLocaleString('es-UY', { maximumFractionDigits: 2 }) + ' ciclos (= f × ventana).';
  }
  box.addEventListener('click', e => { if (e.target.dataset.f) { fi.value = e.target.dataset.f; const f = +fi.value; win.value = [1, 0.1, 0.01, 0.001, 0.0001, 0.00001].find(w => w * f <= 40 && w * f >= 2) || '1'; draw(); } });
  fi.addEventListener('input', draw); win.addEventListener('change', draw); draw();
}

// ====================== Tics ======================
const UF = { Hz: 1, kHz: 1e3, MHz: 1e6 }, UT = { s: 1, ms: 1e-3, 'µs': 1e-6, min: 60 };
function ticW(box) {
  const opt = o => Object.keys(o).map(u => '<option>' + u + '</option>').join('');
  box.innerHTML = '<div class="simt">▶ Calculadora de tics (N = f × t, t = N / f)</div>' +
    '<div class="flds"><label class="fld"><small>Frecuencia f</small><span class="pair"><input class="f" type="number" step="any" value="10"><select class="fu">' + opt(UF) + '</select></span></label>' +
    '<label class="fld"><small>Tiempo t</small><span class="pair"><input class="t" type="number" step="any" value="30"><select class="tu">' + opt(UT) + '</select></span></label></div>' +
    '<div class="res"><small class="lbl">Cantidad de tics</small><div class="big o0"></div><div class="sub o3"></div></div>' +
    '<ol class="steps o1"></ol>' +
    '<div class="flds rev"><label class="fld"><small>… o al revés: N tics a la misma f</small><span class="pair"><input class="n" type="number" step="1" value="300"><span class="u">tics</span></span></label></div>' +
    '<div class="res alt"><small class="lbl">Tiempo que tardan</small><div class="big o2"></div></div>';
  const q = c => $(c, box), L = (x, d) => x.toLocaleString('es-UY', { maximumFractionDigits: d == null ? 9 : d });
  function draw() {
    const f = +q('.f').value * UF[q('.fu').value], t = +q('.t').value * UT[q('.tu').value], N = f * t, n = +q('.n').value;
    const tipo = N <= 255 ? 'cabe en <code>unsigned char</code> (≤ 255)' : N <= 65535 ? 'necesita <code>unsigned short</code> (≤ 65535)' : '<b class="bad">no cabe en 16 bits: usar <code>unsigned long</code></b>';
    q('.o0').innerHTML = L(N, 3) + ' <span>tics</span>';
    q('.o3').innerHTML = tipo + (Math.abs(N - Math.round(N)) > 1e-9 ? ' · <span class="bad">no es entero: el plazo no es múltiplo del período</span>' : '');
    q('.o1').innerHTML = '<li>Pasar f a Hz: <b>' + q('.f').value + ' ' + q('.fu').value + ' = ' + L(f) + ' Hz</b></li><li>Pasar t a segundos: <b>' + q('.t').value + ' ' + q('.tu').value + ' = ' + L(t) + ' s</b></li><li>Multiplicar: <b>N = ' + L(f) + ' × ' + L(t) + ' = ' + L(N, 3) + '</b></li>';
    q('.o2').innerHTML = fmtT(n / f) + '<span class="sub2"> = ' + L(n) + ' / ' + L(f) + ' Hz</span>';
  }
  box.addEventListener('input', draw); box.addEventListener('change', draw); draw();
}

// ====================== Vector ======================
function vecW(box) {
  box.innerHTML = '<div class="simt">▶ Entrada del vector de interrupciones</div><div class="flds"><label class="fld"><small>Tipo n (0 a 255)</small><span class="pair"><input class="n" type="number" min="0" max="255" value="9"></span></label><label class="fld"><small>Dirección física de la rutina</small><span class="pair"><input class="a" value="3340A" size="7"><span class="u">h</span></span></label></div><div class="out"></div>';
  function draw() {
    const n = Math.max(0, Math.min(255, +$('.n', box).value | 0)); const a = parseInt($('.a', box).value, 16) & 0xFFFFF;
    const cs = a >> 4, ip = a & 0xF; const e = 4 * n;
    const bytes = [ip & 0xFF, ip >> 8, cs & 0xFF, cs >> 8];
    $('.out', box).innerHTML = '<pre class="code">4 × ' + n + ' = ' + e + ' = ' + hex(e) + 'h   → IP en 0000:' + hex(e) + 'h\n4 × ' + n + ' + 2 = ' + (e + 2) + ' = ' + hex(e + 2) + 'h → CS en 0000:' + hex(e + 2) + 'h\n\nUn par posible: CS = ' + hex(cs) + 'h, IP = ' + hex(ip) + 'h   (' + hex(cs) + 'h × 16 + ' + hex(ip) + 'h = ' + hex(cs << 4, 5) + 'h + ' + hex(ip) + 'h = ' + hex(a, 5) + 'h)\n\nMOV WORD PTR ES:[' + hex(e) + 'h], ' + hex(ip) + 'h\nMOV WORD PTR ES:[' + hex(e + 2) + 'h], ' + hex(cs) + 'h</pre>' +
      '<table class="t small mem"><tr><th>Dirección física</th>' + bytes.map((_, i) => '<td>' + hex(e + i, 5) + 'h</td>').join('') + '</tr><tr><th>Byte</th>' + bytes.map(b => '<td><b>' + hex(b, 2) + 'h</b></td>').join('') + '</tr><tr><th>Qué es</th><td>IP bajo</td><td>IP alto</td><td>CS bajo</td><td>CS alto</td></tr></table><p class="cap">Little endian: en cada palabra el byte menos significativo va en la dirección menor.</p>';
  }
  box.addEventListener('input', draw); draw();
}

// ====================== Bits ======================
function bitsW(box) {
  let v = 0x14, m = 0x01;
  box.innerHTML = '<div class="simt">▶ Tablero de máscaras (tocá los bits)</div><div class="bb"></div><div class="row">Operación: <select class="op"><option>OR</option><option>AND</option><option>XOR</option><option>TEST</option><option>NOT</option><option>SHL 1</option><option>SHR 1</option></select></div>';
  const bb = $('.bb', box);
  function row(lbl, x, cls, click) { let h = '<tr><th>' + lbl + '</th>'; for (let i = 7; i >= 0; i--) h += '<td class="b ' + cls + (((x >> i) & 1) ? ' on' : '') + '" ' + (click ? 'data-' + click + '="' + i + '"' : '') + '>' + ((x >> i) & 1) + '</td>'; return h + '<td class="hx">' + hex(x, 2) + 'h = ' + x + '</td></tr>'; }
  function draw() {
    const op = $('.op', box).value; let r, z;
    switch (op) { case 'OR': r = v | m; break; case 'AND': case 'TEST': r = v & m; break; case 'XOR': r = v ^ m; break; case 'NOT': r = ~v & 0xFF; break; case 'SHL 1': r = (v << 1) & 0xFF; break; case 'SHR 1': r = v >> 1; break; }
    z = r === 0;
    let h = '<table class="bits"><tr><th></th>' + [7, 6, 5, 4, 3, 2, 1, 0].map(i => '<th>b' + i + '</th>').join('') + '<th></th></tr>' + row('valor (AL)', v, '', 'v') + (['NOT', 'SHL 1', 'SHR 1'].includes(op) ? '' : row('máscara', m, 'mk', 'm')) + row(op === 'TEST' ? 'AND (se descarta)' : 'resultado', r, 'rs') + '</table>';
    const exp = { OR: 'OR pone en 1 los bits donde la máscara tiene 1 y deja el resto igual.', AND: 'AND deja pasar solo los bits donde la máscara tiene 1; los demás quedan en 0. Con una máscara con un 0 (ej. FDh) apaga ese bit.', XOR: 'XOR invierte los bits donde la máscara tiene 1. x XOR x = 0 siempre.', TEST: 'TEST calcula el AND pero NO guarda el resultado: solo actualiza las banderas. ZF = 1 si el AND dio 0 (el bit estaba apagado).', NOT: 'NOT invierte todos los bits.', 'SHL 1': 'Desplaza a la izquierda: multiplica por 2 (el bit 7 sale por CF).', 'SHR 1': 'Desplaza a la derecha: divide entre 2 (sin signo).' }[op];
    h += '<div class="out">' + exp + (['AND', 'TEST', 'OR', 'XOR'].includes(op) ? ' &nbsp; <b>ZF = ' + (z ? 1 : 0) + '</b>' + (op === 'TEST' ? (z ? ' → JZ salta (bit en 0)' : ' → JNZ salta (algún bit en 1)') : '') : '') + (op === 'TEST' ? ' &nbsp; AL sigue valiendo ' + hex(v, 2) + 'h.' : '') + '</div>';
    bb.innerHTML = h;
  }
  box.addEventListener('click', e => { const d = e.target.dataset; if (d.v !== undefined) v ^= 1 << +d.v; if (d.m !== undefined) m ^= 1 << +d.m; if (d.v !== undefined || d.m !== undefined) draw(); });
  $('.op', box).addEventListener('change', draw); draw();
}

// ====================== Números ======================
function numW(box) {
  box.innerHTML = '<div class="simt">▶ Conversor: decimal, hexadecimal, binario, con y sin signo</div><div class="flds"><label class="fld"><small>Valor (200, -5, 0x3C, 3Ch, 1011b)</small><span class="pair"><input class="v" value="-5" size="12"></span></label><label class="fld"><small>Ancho</small><select class="w"><option value="8">8 bits (byte)</option><option value="16">16 bits (palabra)</option></select></label></div><div class="out"></div>';
  function parse(t) { t = t.trim(); if (/^-?\d+$/.test(t)) return parseInt(t, 10); if (/^0x[0-9a-f]+$/i.test(t)) return parseInt(t, 16); if (/^[0-9a-f]+h$/i.test(t)) return parseInt(t, 16); if (/^[01]+b$/i.test(t)) return parseInt(t, 2); return NaN; }
  function draw() {
    const w = +$('.w', box).value, M = 2 ** w; let x = parse($('.v', box).value);
    if (isNaN(x)) { $('.out', box).innerHTML = 'No entiendo ese número.'; return; }
    const fuera = x >= M || x < -(M / 2);
    const u = ((x % M) + M) % M, sgn = u >= M / 2 ? u - M : u;
    const b = u.toString(2).padStart(w, '0').replace(/(\d{4})(?=\d)/g, '$1 ');
    $('.out', box).innerHTML = (fuera ? '<p class="bad">' + x + ' no entra en ' + w + ' bits: se muestra módulo 2^' + w + '.</p>' : '') +
      '<table class="t small"><tr><th>Binario</th><td><code>' + b + '</code> (bit ' + (w - 1) + ' = MSB a la izquierda, bit 0 = LSB a la derecha)</td></tr><tr><th>Hexadecimal</th><td><code>' + hex(u, w / 4) + 'h</code> (cada dígito hex = 4 bits = un nibble)</td></tr><tr><th>Sin signo</th><td>' + u + ' (rango 0 … ' + (M - 1) + ')</td></tr><tr><th>Con signo (complemento a 2)</th><td>' + sgn + ' (rango ' + (-(M / 2)) + ' … ' + (M / 2 - 1) + ')' + (u >= M / 2 ? ' — el MSB es 1: negativo. Magnitud = invertir bits y sumar 1 = ' + (M - u) : '') + '</td></tr></table>';
  }
  box.addEventListener('input', draw); box.addEventListener('change', draw); draw();
}

// ====================== Segmentos ======================
function segW(box) {
  box.innerHTML = '<div class="simt">▶ Dirección física = segmento × 16 + desplazamiento</div><div class="flds"><label class="fld"><small>Segmento</small><span class="pair"><input class="s" value="3340" size="6"><span class="u">h</span></span></label><label class="fld"><small>Desplazamiento</small><span class="pair"><input class="o" value="000A" size="6"><span class="u">h</span></span></label></div><div class="out"></div>';
  function draw() {
    const s = parseInt($('.s', box).value, 16) & 0xFFFF, o = parseInt($('.o', box).value, 16) & 0xFFFF, f = (s * 16 + o) & 0xFFFFF;
    $('.out', box).innerHTML = '<pre class="code">  ' + hex(s) + '0h   ← segmento × 16 (= agregar un 0 hexadecimal a la derecha)\n+  ' + hex(o) + 'h   ← desplazamiento\n= ' + hex(f, 5) + 'h   ← dirección física de 20 bits' + ((s * 16 + o) > 0xFFFFF ? '  (se pasó de FFFFFh y da la vuelta)' : '') + '</pre>' + '<div class="res"><small class="lbl">Dirección física</small><div class="big">' + hex(f, 5) + 'h</div></div>';
  }
  box.addEventListener('input', draw); draw();
}

// ====================== Habilitación ======================
function maskW(box) {
  box.innerHTML = '<div class="simt">▶ ¿Se atiende el pedido? (enmascaramiento y deshabilitación)</div><div class="chk"><label><input type="checkbox" class="p" checked><b>INT de ESTADO</b><small>el controlador tiene un pedido</small></label><label><input type="checkbox" class="m" checked><b>MASK_INT de CONTROL</b><small>el controlador puede interrumpir</small></label><label><input type="checkbox" class="i" checked><b>IF de la CPU</b><small>STI = 1, CLI = 0</small></label><label><input type="checkbox" class="n"><b>Pedido por NMI</b><small>no depende de IF</small></label></div><div class="out"></div>';
  function draw() {
    const p = $('.p', box).checked, m = $('.m', box).checked, i = $('.i', box).checked, n = $('.n', box).checked;
    const sal = p && m, ef = sal && i;
    $('.out', box).innerHTML = '<pre class="code">salida INT del controlador = INT(ESTADO) AND MASK_INT = ' + (+p) + ' AND ' + (+m) + ' = <b>' + (+sal) + '</b>\npedido efectivo en la CPU    = INT AND IF               = ' + (+sal) + ' AND ' + (+i) + ' = <b>' + (+ef) + '</b>\nNMI                          = no depende de IF        = <b>' + (+n) + '</b></pre>' +
      '<div class="res ' + (ef || n ? 'okc' : 'noc') + '"><div class="big">' + (ef || n ? 'La CPU atiende' : 'No se atiende') + '</div><div class="sub">' + (ef || n ? '<b class="ok">La CPU atiende</b> al terminar la instrucción actual' + (n ? ' (NMI, aunque IF = ' + (+i) + ')' : '') + '.' : (p && !m ? 'El pedido queda <b>pendiente</b> en ESTADO pero el controlador está <b>deshabilitado</b>: no sale nada hacia la CPU.' : p && !i ? 'El pedido llega a la CPU pero está <b>enmascarado</b> (IF = 0): espera hasta un STI, un POPF o un IRET que deje IF = 1.' : 'No hay pedido.')) + '</div></div>';
  }
  box.addEventListener('change', draw); draw();
}

// ====================== Ciclo de atención ======================
function cicloW(box) {
  const pasos = [
    ['dev', 'El controlador de E/S tiene un dato: pone en 1 su salida de pedido, conectada a una entrada IRQ del 8259 (por ejemplo IRQ1).'],
    ['pic', 'El 8259 mira si esa IRQ no está enmascarada en él y si tiene prioridad; si es así, pone en 1 su salida INT, que entra a la CPU por INTR.'],
    ['cpu', 'La CPU termina la instrucción en curso (consulta INTR después de write y antes del próximo fetch). Como IF = 1, acepta.'],
    ['inta', 'La CPU activa INTA. El 8259 responde poniendo en el bus de datos el identificador de 8 bits de esa IRQ (el tipo n, configurado por software; por ejemplo 9).'],
    ['stack', 'La CPU apila FLAGS, pone IF = 0 y TF = 0, apila CS y apila IP (dirección de la instrucción siguiente del programa interrumpido).'],
    ['vec', 'La CPU lee la memoria: IP nuevo en 4n = 0024h, CS nuevo en 4n + 2 = 0026h.'],
    ['rut', 'Salto lejano: la CPU sigue en CS:IP de la rutina. La rutina salva registros, lee el puerto (y con eso el controlador baja su pedido), restaura y ejecuta IRET.'],
    ['ret', 'IRET saca IP, CS y FLAGS: el programa sigue donde estaba, con IF otra vez en 1.']];
  box.innerHTML = '<div class="simt">▶ Recorrido de una interrupción</div><svg viewBox="0 0 640 200" class="cy">' +
    '<g id="dev"><rect x="10" y="20" width="120" height="50" rx="6"/><text x="70" y="50">Controlador E/S</text></g>' +
    '<g id="pic"><rect x="190" y="20" width="110" height="50" rx="6"/><text x="245" y="50">8259</text></g>' +
    '<g id="cpu"><rect x="370" y="20" width="120" height="50" rx="6"/><text x="430" y="50">CPU 8086</text></g>' +
    '<g id="vec"><rect x="370" y="130" width="120" height="50" rx="6"/><text x="430" y="152">Memoria</text><text x="430" y="168">vector 4n</text></g>' +
    '<g id="stack"><rect x="520" y="20" width="110" height="50" rx="6"/><text x="575" y="45">Pila</text><text x="575" y="60">FLAGS CS IP</text></g>' +
    '<g id="rut"><rect x="520" y="130" width="110" height="50" rx="6"/><text x="575" y="160">Rutina</text></g>' +
    '<g class="ar" id="a1"><line x1="130" y1="45" x2="188" y2="45"/><text x="160" y="38">IRQ</text></g>' +
    '<g class="ar" id="a2"><line x1="300" y1="40" x2="368" y2="40"/><text x="334" y="33">INT → INTR</text></g>' +
    '<g class="ar" id="a3"><line x1="368" y1="58" x2="300" y2="58"/><text x="334" y="80">INTA</text></g>' +
    '<g class="ar" id="a3b"><line x1="300" y1="64" x2="368" y2="64"/><text x="334" y="100">id n (bus de datos)</text></g>' +
    '<g class="ar" id="a4"><line x1="490" y1="45" x2="518" y2="45"/></g>' +
    '<g class="ar" id="a5"><line x1="430" y1="70" x2="430" y2="128"/><text x="455" y="105">lee IP, CS</text></g>' +
    '<g class="ar" id="a6"><line x1="490" y1="155" x2="518" y2="155"/></g>' +
    '</svg><div class="desc"></div><div class="ctl"><button data-a="b">◀</button><button data-a="n">paso ▶</button><span class="cnt"></span></div>';
  const hl = { dev: ['dev', 'a1'], pic: ['pic', 'a2'], cpu: ['cpu'], inta: ['a3', 'a3b', 'pic', 'cpu'], stack: ['stack', 'a4'], vec: ['vec', 'a5'], rut: ['rut', 'a6'], ret: ['stack', 'cpu'] };
  let k = 0;
  function draw() { box.querySelectorAll('svg g').forEach(g => g.classList.remove('hl')); hl[pasos[k][0]].forEach(i => box.querySelector('#' + i).classList.add('hl')); $('.desc', box).innerHTML = '<b>' + (k + 1) + '.</b> ' + pasos[k][1]; $('.cnt', box).textContent = 'paso ' + (k + 1) + ' de ' + pasos.length; }
  box.querySelector('.ctl').addEventListener('click', e => { if (e.target.dataset.a === 'n') k = Math.min(pasos.length - 1, k + 1); if (e.target.dataset.a === 'b') k = Math.max(0, k - 1); draw(); });
  autoplay(box, () => k, v => { k = v; }, pasos.length - 1, draw, 2200);
  draw();
}

// ====================== OR cableado ======================
function orW(box) {
  box.innerHTML = '<div class="simt">▶ OR cableado con detección por flanco</div><div class="row">Estrategia de la rutina: <select class="e"><option value="1">atender el primero con pedido y salir</option><option value="2">recorrer todos una vez y salir</option><option value="3">repetir el recorrido hasta una pasada sin pedidos (correcta)</option></select></div><div class="out"></div>';
  // Guion: A pide; CPU ve flanco y entra; durante la atención de A pide B; durante la atención de B vuelve a pedir A.
  function run(e) {
    let A = 0, B = 0, line = 0, log = [], pend = 0;
    const L = () => (A | B);
    const set = (x, v) => { const before = L(); if (x === 'A') A = v; else B = v; const after = L(); if (!before && after) { pend = 1; log.push('INT sube de 0 a 1: <b>flanco</b>, el FF lo guarda'); } };
    set('A', 1); log.unshift('A pide (A = 1)');
    let vueltas = 0, extraB = 1, extraA = 1;
    while (pend && vueltas < 4) {
      vueltas++; pend = 0; log.push('<b>La CPU invoca la rutina</b> (borra el FF)');
      let hubo, pasada = 0;
      do {
        hubo = 0; pasada++; if (e === '3') log.push('<i>pasada ' + pasada + ' del recorrido</i>');
        if (A) { log.push('la rutina ve A = 1 y lo atiende'); if (extraB) { extraB = 0; set('B', 1); log.push('mientras tanto B pide: INT ya estaba en 1 → <span class="bad">sin flanco</span>'); } A = 0; log.push('A baja; INT = A OR B = ' + L()); hubo = 1; if (e === '1') break; }
        if (B) { log.push('la rutina ve B = 1 y lo atiende'); if (extraA) { extraA = 0; set('A', 1); log.push('mientras tanto A vuelve a pedir: <span class="bad">sin flanco</span>'); } B = 0; log.push('B baja; INT = ' + L()); hubo = 1; }
      } while (e === '3' && hubo);
      if (e === '3') log.push('pasada sin pedidos: en su primera consulta INT estaba en 0');
      log.push('IRET. Pendientes: A = ' + A + ', B = ' + B + ', INT = ' + L());
    }
    log.push(L() ? '<b class="bad">INT queda en 1 para siempre: no habrá más flancos y el sistema de interrupciones se bloquea.</b>' : '<b class="ok">INT quedó en 0: el próximo pedido producirá un flanco y será atendido.</b>');
    return log;
  }
  function draw() { $('.out', box).innerHTML = '<ol>' + run($('.e', box).value).map(x => '<li>' + x + '</li>').join('') + '</ol>'; }
  $('.e', box).addEventListener('change', draw); draw();
}


// ====================== 8259 ======================
function picW(box) {
  const st = { irr: Array(8).fill(0), imr: Array(8).fill(0), isr: Array(8).fill(0), IF: 1, log: 'Hacé clic en las celdas de <b>IRR</b> para que un periférico pida atención.' };
  box.classList.add('pic');
  box.innerHTML = '<div class="simt">▶ El 8259 por dentro: pedidos, máscara y prioridad</div>' +
    '<div class="row">Tipo base (lo configura el software) = <input class="base" value="08" size="3">h &nbsp; <label><input type="checkbox" class="if" checked> IF de la CPU (1 = acepta interrupciones)</label></div>' +
    '<div class="picg"></div><div class="picout"></div><div class="desc"></div>' +
    '<div class="ctl"><button data-a="inta">La CPU atiende (INTA)</button><button data-a="eoi">La rutina termina: EOI + IRET</button><button data-a="rst">Reiniciar</button></div>';
  const g = $('.picg', box), out = $('.picout', box), desc = $('.desc', box), ifc = $('.if', box), base = $('.base', box);
  const nom = ['teclado', 'timer', 'disco', 'red', 'audio', 'mouse', 'impresora', 'reloj'];
  function calc() {
    const c = []; for (let i = 0; i < 8; i++) { let blk = false; for (let j = 0; j <= i; j++) if (st.isr[j]) blk = true; if (st.irr[i] && !st.imr[i] && !blk) c.push(i); }
    return { win: c.length ? c[0] : -1, cand: c };
  }
  function draw() {
    const r = calc(), b = parseInt(base.value, 16) || 0, acepta = r.win >= 0 && st.IF;
    let h = '<div class="pcols"><div class="chipbox"><div class="chiplab">8259</div>';
    ['IRR', 'IMR', 'ISR'].forEach(reg => {
      const key = reg.toLowerCase();
      h += '<div class="prow"><div class="plab"><b>' + reg + '</b><small>' + { IRR: 'pedidos recibidos', IMR: 'enmascarados (1 = ignorar)', ISR: 'en atención' }[reg] + '</small></div>';
      for (let i = 0; i < 8; i++) h += '<button class="pc ' + key + (st[key][i] ? ' on' : '') + (key === 'irr' && i === r.win ? ' win' : '') + '" data-r="' + key + '" data-i="' + i + '" title="' + (key === 'isr' ? 'solo lectura: lo pone el 8259' : 'clic para cambiar') + '"><span>IRQ' + i + '</span>' + st[key][i] + '</button>';
      h += '</div>';
    });
    h += '<div class="prow names"><div class="plab"><small>periférico de ejemplo</small></div>' + nom.map(n => '<div class="pn">' + n + '</div>').join('') + '</div></div>';
    h += '<div class="wires"><div class="wire ' + (r.win >= 0 ? 'hot' : '') + '"><b>INT</b><i></i><small>' + (r.win >= 0 ? '= 1' : '= 0') + '</small></div>' +
      '<div class="cpubox ' + (acepta ? 'hot' : '') + '"><b>CPU</b><small>INTR ' + (r.win >= 0 ? '= 1' : '= 0') + '<br>IF = ' + (+st.IF) + '</small></div></div></div>';
    g.innerHTML = h;
    let o;
    if (r.win < 0) {
      const pend = st.irr.map((v, i) => v ? i : -1).filter(i => i >= 0);
      o = pend.length ? 'Hay pedidos (' + pend.map(i => 'IRQ' + i).join(', ') + ') pero ninguno pasa: ' + pend.map(i => st.imr[i] ? 'IRQ' + i + ' está enmascarado' : 'IRQ' + i + ' espera a que termine una interrupción de igual o mayor prioridad').join('; ') + '. <b>INT = 0</b>.' : 'Sin pedidos: <b>INT = 0</b>.';
    } else {
      o = 'Entre los pedidos habilitados gana <b>IRQ' + r.win + '</b> (menor número = mayor prioridad)' + (r.cand.length > 1 ? '; esperan ' + r.cand.slice(1).map(i => 'IRQ' + i).join(', ') : '') + '. El 8259 pone <b>INT = 1</b>. ' + (st.IF ? 'Como IF = 1, la CPU acepta al terminar la instrucción.' : '<span class="bad">IF = 0: la CPU todavía no atiende.</span>') +
        '<br>Si la CPU responde con INTA, el 8259 le dará el tipo <b>' + hex(b + r.win, 2) + 'h</b> = base ' + hex(b, 2) + 'h + ' + r.win + ' → entrada del vector en 4 × ' + (b + r.win) + ' = <b>' + hex(4 * (b + r.win), 3) + 'h</b>.';
    }
    out.innerHTML = '<div class="pout">' + o + '</div>';
    desc.innerHTML = st.log;
    ifc.checked = !!st.IF;
  }
  g.addEventListener('click', e => {
    const bt = e.target.closest('button.pc'); if (!bt) return; const k = bt.dataset.r, i = +bt.dataset.i;
    if (k === 'isr') { st.log = 'ISR no se toca a mano: lo pone el 8259 cuando la CPU responde con INTA y lo baja el EOI.'; draw(); return; }
    st[k][i] ^= 1; st.log = k === 'irr' ? (st.irr[i] ? 'El periférico de IRQ' + i + ' (' + nom[i] + ') levanta su línea: se anota en IRR.' : 'Se retiró el pedido de IRQ' + i + '.') : (st.imr[i] ? 'IRQ' + i + ' queda enmascarada en el 8259: su pedido se guarda en IRR pero no llega a la CPU.' : 'IRQ' + i + ' vuelve a estar habilitada.'); draw();
  });
  ifc.addEventListener('change', () => { st.IF = ifc.checked ? 1 : 0; st.log = st.IF ? '<b>STI</b>: IF = 1 (la CPU vuelve a aceptar). Si la rutina lo ejecuta, permite interrupciones de interrupción.' : '<b>CLI</b>: IF = 0.'; draw(); });
  base.addEventListener('input', draw);
  $('.ctl', box).addEventListener('click', e => {
    const a = e.target.dataset.a; if (!a) return; const r = calc(), b = parseInt(base.value, 16) || 0;
    if (a === 'rst') { st.irr.fill(0); st.imr.fill(0); st.isr.fill(0); st.IF = 1; st.log = 'Reiniciado.'; }
    if (a === 'inta') {
      if (r.win < 0 || !st.IF) { st.log = '<span class="bad">No hay nada para atender: ' + (r.win < 0 ? 'INT = 0.' : 'IF = 0, la CPU no acepta.') + '</span>'; }
      else { st.isr[r.win] = 1; st.irr[r.win] = 0; st.IF = 0; st.log = '<b>INTA</b>: el 8259 anota IRQ' + r.win + ' en ISR, borra su pedido de IRR y pone el tipo <b>' + hex(b + r.win, 2) + 'h</b> en el bus de datos. La CPU apila FLAGS, CS e IP, pone IF = 0 y salta a la rutina. Mientras IRQ' + r.win + ' esté en ISR, solo pueden interrumpirla pedidos de IRQ menores (más prioritarios), y solo si la rutina hace STI.'; }
    }
    if (a === 'eoi') {
      const h = st.isr.indexOf(1);
      if (h < 0) st.log = 'No hay ninguna interrupción en atención.';
      else { st.isr[h] = 0; st.IF = 1; st.log = '<b>EOI</b> (fin de interrupción): el 8259 baja IRQ' + h + ' de ISR. <b>IRET</b> restaura FLAGS, con IF = 1. Ahora pueden pasar los pedidos pendientes.'; }
    }
    draw();
  });
  draw();
}


// ====================== Instalar rutinas en el vector (paso a paso) ======================
const IVT = [
  { t: 'Práctico 10, ej. 1B · tipo 4 · rutina en 41024h', ints: [{ n: 4, dir: 0x41024, cs: 0x4000, nm: 'teclado' }] },
  { t: 'Práctico 10, ej. 3C · tipo 9 · rutina en 3340Ah', ints: [{ n: 9, dir: 0x3340A, cs: 0x3340, nm: 'tiempo' }] },
  { t: 'Práctico 10, ej. 4C · tipos 13 y 14 con el mismo CS', ints: [{ n: 13, dir: 0x55900, cs: 0x5590, nm: 'timer' }, { n: 14, dir: 0x5600C, cs: 0x5590, nm: 'interruptor' }] },
  { t: 'Práctico 10, ej. 5b · tipos 15 y 16 en el segmento 5500h (IP de ejemplo)', ints: [{ n: 15, dir: 0x55100, cs: 0x5500, nm: 'flanco' }, { n: 16, dir: 0x55200, cs: 0x5500, nm: 'timer' }] }
];
function ivtW(box) {
  let ci = 0, k = 0;
  box.innerHTML = '<div class="simt">▶ Instalar una rutina: escribir CS:IP en el vector, paso a paso</div><div class="flds"><div class="fld"><small>Ejercicio</small><span class="cs"></span></div></div><div class="ivx"></div><div class="ctl"><button data-a="r">⏮ inicio</button><button data-a="b">◀ atrás</button><button data-a="n">paso ▶</button><button data-a="e">⏭ todo</button><span class="cnt"></span></div>';
  const sel = $('.cs', box); IVT.forEach((c, i) => { const b = document.createElement('button'); b.textContent = c.t.split(' · ')[0].replace('Práctico 10, ', ''); b.dataset.c = i; sel.appendChild(b); });
  function prog(c) {
    const L = ['cli', 'xor ax, ax', 'mov es, ax'];
    c.ints.forEach(x => { const e = 4 * x.n, ip = x.dir - x.cs * 16; x.e = e; x.ip = ip; L.push('mov word ptr es:[' + hex(e, 2) + 'h], ' + hex(ip) + 'h   ; IP de ' + x.nm); L.push('mov word ptr es:[' + hex(e + 2, 2) + 'h], ' + hex(x.cs) + 'h   ; CS de ' + x.nm); });
    L.push('sti'); return L;
  }
  function draw() {
    const c = IVT[ci], L = prog(c), N = L.length; k = Math.max(0, Math.min(N, k));
    let h = '<p class="tt"><b>' + c.t + '</b></p><ol class="steps">';
    c.ints.forEach(x => { const ok = x.ip >= 0 && x.ip <= 0xFFFF; h += '<li>Tipo <b>' + x.n + '</b>: 4 × ' + x.n + ' = <b>' + hex(x.e, 2) + 'h</b> es donde va el IP, y ' + hex(x.e + 2, 2) + 'h para el CS. Rutina en ' + hex(x.dir, 5) + 'h: elegí CS = ' + hex(x.cs) + 'h, entonces IP = ' + hex(x.dir, 5) + 'h − ' + hex(x.cs) + '0h = <b>' + hex(x.ip) + 'h</b>' + (ok ? '' : ' <span class="bad">(no entra en 16 bits)</span>') + '. Comprobación: ' + hex(x.cs) + 'h × 16 + ' + hex(x.ip) + 'h = ' + hex(x.cs * 16 + x.ip, 5) + 'h.</li>'; });
    h += '</ol><div class="ivc"><pre class="code">' + L.map((l, i) => '<span class="' + (i === k - 1 ? 'cur' : i < k ? 'done' : '') + '">' + l + '</span>').join('') + '</pre><div class="ivm">';
    const IF = k >= 1 && k < N ? 0 : 1;
    h += '<div class="ifb ' + (IF ? 'on' : 'off') + '">IF = ' + IF + (IF ? ' (interrupciones habilitadas)' : ' (CLI: no puede entrar ninguna interrupción mientras se escribe)') + '</div>';
    h += '<table class="t small mem"><tr><th>Dirección física</th><th>Byte</th><th>Qué es</th></tr>';
    c.ints.forEach((x, j) => {
      const base = 3 + 2 * j, ipDone = k > base, csDone = k > base + 1, by = [x.ip & 255, x.ip >> 8, x.cs & 255, x.cs >> 8];
      by.forEach((b, i) => { const dn = i < 2 ? ipDone : csDone; h += '<tr class="' + (dn ? 'wr' : '') + ((i < 2 ? k === base + 1 : k === base + 2) ? ' now' : '') + '"><td>' + hex(x.e + i, 5) + 'h</td><td>' + (dn ? '<b>' + hex(b, 2) + 'h</b>' : '··') + '</td><td>' + ['IP bajo', 'IP alto', 'CS bajo', 'CS alto'][i] + ' del tipo ' + x.n + '</td></tr>'; });
    });
    h += '</table></div></div><p class="cap">Little endian: el byte bajo de cada palabra va en la dirección menor. Se escribe en el segmento 0 (ES = 0) porque el vector está en 00000h–003FFh.</p>';
    $('.ivx', box).innerHTML = h;
    $('.cnt', box).textContent = 'paso ' + k + ' de ' + N;
    sel.querySelectorAll('button').forEach(b => b.classList.toggle('sel', +b.dataset.c === ci));
  }
  box.addEventListener('click', e => {
    const d = e.target.dataset; if (d.c !== undefined) { ci = +d.c; k = 0; draw(); return; }
    const N = prog(IVT[ci]).length;
    if (d.a === 'r') k = 0; else if (d.a === 'b') k--; else if (d.a === 'n') k++; else if (d.a === 'e') k = N; else return; draw();
  });
  autoplay(box, () => k, v => { k = v; }, 99, draw, 1200);
  draw();
}


// ====================== Buses: quién habla con quién ======================
const BUSES = [
  { t: 'La CPU lee una instrucción de la memoria', st: [
    { bus: 0, from: 0, to: 1, val: '00100h', cap: '<b>Dirección.</b> La CPU escribe en el bus de direcciones el número del casillero que quiere leer (la instrucción que apunta CS:IP). Todos los componentes lo ven, pero solo contesta el dueño de esa dirección.' },
    { bus: 2, from: 0, to: 1, val: 'MEMR', cap: '<b>Control.</b> Con la señal de lectura de memoria (MEMR) la CPU avisa que es una lectura y que es de <b>memoria</b>, no de un periférico.' },
    { bus: 1, from: 1, to: 0, val: 'B8h', cap: '<b>Dato.</b> La memoria pone el contenido del casillero en el bus de datos y la CPU lo toma. Ahora la CPU tiene el primer byte de <code>MOV AX, 5</code>.' }] },
  { t: 'La CPU lee un dato del teclado (instrucción IN)', st: [
    { bus: 0, from: 0, to: 2, val: '60h', cap: '<b>Dirección.</b> Es un número de <b>puerto</b> (el registro Datos Entrada del controlador del teclado), no un casillero de memoria.' },
    { bus: 2, from: 0, to: 2, val: 'IOR', cap: '<b>Control.</b> La señal de lectura de E/S (IOR) hace que conteste el controlador y no la memoria, aunque el número sea el mismo.' },
    { bus: 1, from: 2, to: 0, val: '1Eh', cap: '<b>Dato.</b> El controlador pone el código de la tecla en el bus de datos. Esto es lo que guarda <code>in(0x60)</code> en AL.' }] },
  { t: 'La CPU escribe en un periférico (instrucción OUT)', st: [
    { bus: 0, from: 0, to: 2, val: '123h', cap: '<b>Dirección.</b> Número de puerto del registro del periférico (por ejemplo el de una bomba o un motor).' },
    { bus: 1, from: 0, to: 2, val: '04h', cap: '<b>Dato.</b> Ahora el que habla es la CPU: pone en el bus de datos el valor que quiere escribir (acá, el bit 2 en 1).' },
    { bus: 2, from: 0, to: 2, val: 'IOW', cap: '<b>Control.</b> La señal de escritura de E/S (IOW) le dice al controlador que tome el dato. Recién ahí el periférico actúa.' }] }
];
function busW(box) {
  let ci = 0, k = 0;
  const CX = [70, 240, 420, 585], Y = [150, 195, 240], NM = ['bus de direcciones', 'bus de datos', 'bus de control'], CL = ['#8e6fb8', '#3f9a5a', '#c49a45'], EJE = ['la CPU manda', 'va en ambos sentidos', 'la CPU manda'];
  box.innerHTML = '<div class="simt">▶ Quién habla con quién: los tres buses en acción</div><div class="flds"><div class="fld"><small>Elegí qué hace la CPU</small><span class="bs"></span></div></div><div class="bwrap"><svg viewBox="0 0 650 290" class="busfig"></svg><ol class="bsteps"></ol></div><div class="desc"></div><div class="ctl"><button data-a="r">⏮ inicio</button><button data-a="b">◀ atrás</button><button data-a="n">paso ▶</button><button data-a="e">⏭ todo</button><span class="cnt"></span></div>';
  const bs = $('.bs', box); BUSES.forEach((c, i) => { const b = document.createElement('button'); b.textContent = ['Leer instrucción', 'IN (teclado)', 'OUT (periférico)'][i]; b.dataset.c = i; bs.appendChild(b); });
  function draw() {
    const S = BUSES[ci].st; k = Math.max(0, Math.min(S.length, k)); const cur = k > 0 ? S[k - 1] : null;
    let g = '<defs><marker id="bar" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9 z" fill="#1f3558"/></marker></defs>';
    const box_ = (i, nm, x, w, c) => '<rect x="' + x + '" y="20" width="' + w + '" height="58" rx="9" fill="' + c + '" ' + (cur && (cur.to === i || cur.from === i) ? 'stroke="#ffb020" stroke-width="4"' : '') + '/><text x="' + (x + w / 2) + '" y="55" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">' + nm + '</text>';
    g += box_(0, 'CPU', 20, 100, '#3b6ea5') + box_(1, 'Memoria', 190, 100, '#2a8a7f') + box_(2, 'Controlador E/S', 360, 120, '#c8682a') + '<rect x="535" y="20" width="100" height="58" rx="9" fill="#777"/><text x="585" y="55" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">Periférico</text><line x1="480" y1="49" x2="535" y2="49" stroke="#333" stroke-width="2.5"/>';
    for (let b = 0; b < 3; b++) { const on = cur && cur.bus === b; g += '<line x1="25" y1="' + Y[b] + '" x2="625" y2="' + Y[b] + '" stroke="' + CL[b] + '" stroke-width="' + (on ? 10 : 6) + '" opacity="' + (cur && !on ? .35 : 1) + '"/><text x="84" y="' + (Y[b] - 9) + '" font-size="12" font-weight="700" fill="#223">' + NM[b] + '</text>'; }
    [0, 1, 2].forEach(i => { g += '<line x1="' + CX[i] + '" y1="78" x2="' + CX[i] + '" y2="240" stroke="#333" stroke-width="2.5"/>'; for (let b = 0; b < 3; b++) g += '<circle cx="' + CX[i] + '" cy="' + Y[b] + '" r="5" fill="#1f3558"/>'; });
    if (cur) {
      const y = Y[cur.bus] + 24 * 0, x1 = CX[cur.from], x2 = CX[cur.to];
      g += '<line x1="' + x1 + '" y1="' + (Y[cur.bus] + 17) + '" x2="' + x2 + '" y2="' + (Y[cur.bus] + 17) + '" stroke="#1f3558" stroke-width="3" marker-end="url(#bar)"/>';
      const mx = (x1 + x2) / 2; g += '<rect x="' + (mx - 34) + '" y="' + (Y[cur.bus] + 21) + '" width="68" height="24" rx="6" fill="#1f3558" class="pk"/><text x="' + mx + '" y="' + (Y[cur.bus] + 38) + '" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">' + cur.val + '</text>';
    }
    $('.busfig', box).innerHTML = g;
    $('.bsteps', box).innerHTML = S.map((s, i) => '<li class="' + (i === k - 1 ? 'cur' : i < k ? 'done' : '') + '">' + NM[s.bus].replace('bus de ', '') + ': <b>' + s.val + '</b></li>').join('');
    $('.desc', box).innerHTML = cur ? '<b>Paso ' + k + ' de ' + S.length + '.</b> ' + cur.cap : '<b>' + BUSES[ci].t + '.</b> Siempre son tres cosas: una <b>dirección</b> (a quién), un <b>dato</b> (qué) y una señal de <b>control</b> (qué tipo de operación). Tocá «paso ▶».';
    $('.cnt', box).textContent = 'paso ' + k + ' de ' + S.length;
    bs.querySelectorAll('button').forEach(b => b.classList.toggle('sel', +b.dataset.c === ci));
  }
  box.addEventListener('click', e => {
    const d = e.target.dataset; if (d.c !== undefined) { ci = +d.c; k = 0; draw(); return; }
    const N = BUSES[ci].st.length; if (d.a === 'r') k = 0; else if (d.a === 'b') k--; else if (d.a === 'n') k++; else if (d.a === 'e') k = N; else return; draw();
  });
  autoplay(box, () => k, v => { k = v; }, 99, () => draw(), 1900);
  draw();
}

const W = { bus: busW, ivt: ivtW, pic: picW, stack: stackSim, freq: freqW, tics: ticW, vector: vecW, bits: bitsW, num: numW, seg: segW, mask: maskW, ciclo: cicloW, orc: orW };
document.querySelectorAll('.widget').forEach((b, i) => { try { (W[b.dataset.w] || (() => {}))(b); } catch (err) { b.innerHTML = '<p class="bad">Error en la visualización: ' + err + '</p>'; } });

// índice
const toc = $('#toc');
$('#menu').addEventListener('click', () => toc.classList.toggle('open'));
toc.addEventListener('click', e => { if (e.target.tagName === 'A') toc.classList.remove('open'); });
$('#buscar').addEventListener('input', e => { const q = e.target.value.toLowerCase(); toc.querySelectorAll('a').forEach(a => a.style.display = a.textContent.toLowerCase().includes(q) ? '' : 'none'); });
const links = [...toc.querySelectorAll('a')];
const obs = new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting) { links.forEach(a => a.classList.toggle('act', a.getAttribute('href') === '#' + en.target.id)); } }), { rootMargin: '0px 0px -80% 0px' });
document.querySelectorAll('main h2[id], main section[id]').forEach(h => obs.observe(h));

// ---------- interfaz: tamaño de letra, progreso, aparición ----------
(function () {
  const main = document.querySelector('main');
  let z = parseFloat(localStorage.getItem('es_zoom') || '1');
  function applyZ() { main.style.zoom = z; localStorage.setItem('es_zoom', z); const l = document.getElementById('zv'); if (l) l.textContent = Math.round(z * 100) + '%'; }
  const bar = document.createElement('div'); bar.id = 'zoomctl';
  bar.innerHTML = '<span>Tamaño de letra</span><button data-z="-1" aria-label="Más chica">A−</button><b id="zv"></b><button data-z="1" aria-label="Más grande">A+</button>';
  toc.insertBefore(bar, toc.querySelector('input'));
  bar.addEventListener('click', e => { const d = e.target.dataset.z; if (!d) return; z = Math.min(1.5, Math.max(0.8, Math.round((z + 0.1 * d) * 10) / 10)); applyZ(); });
  applyZ();
  const pr = document.createElement('div'); pr.id = 'prog'; document.body.appendChild(pr);
  addEventListener('scroll', () => { const h = document.documentElement.scrollHeight - innerHeight; pr.style.width = (h > 0 ? 100 * scrollY / h : 0) + '%'; }, { passive: true });
  const rv = new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting) { en.target.classList.add('in'); rv.unobserve(en.target); } }), { rootMargin: '0px 0px -8% 0px' });
  document.querySelectorAll('main .widget, main .box, main .chunk, main details.ej, main svg.fig, main table.t, main pre.code, main .formula').forEach(el => { el.classList.add('rv'); rv.observe(el); });
})();
})();
