/* Ejercicios con página paso a paso propia */
const GUIAS = { 'solExAC202607-Problema_2': '../imagenes-rgb/', 'SegundoParcial2026-ArquitecturadeComputadoras-Problema_2': '../espumita/' };
// Tarjetas de ejercicios prácticos (exámenes, parciales, talleres) con solución por parte.
(function () {
  const $ = (id) => document.getElementById(id);
  const KEY = 'arqui-practica-hechos';
  let datos = null, lista = [], idx = 0, orden = null;
  const hechos = new Set(JSON.parse(localStorage.getItem(KEY) || '[]'));
  const f = { kind: 'examen', curso: 'all', tema: 'all', origen: 'all', orden: 'rec', ocultar: false };
  const KINDS = [['examen', 'Exámenes'], ['parcial', 'Parciales'], ['taller', 'Talleres']];
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  function md(s) { // notas del banco: **negrita**, `código`, listas con "- "
    const lin = esc(s).split('\n'); let h = '', ul = false;
    for (const l of lin) {
      const t = l.replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/`(.+?)`/g, '<code>$1</code>');
      if (/^\s*-\s/.test(l)) { if (!ul) { h += '<ul>'; ul = true; } h += '<li>' + t.replace(/^\s*-\s/, '') + '</li>'; }
      else { if (ul) { h += '</ul>'; ul = false; } if (t.trim()) h += '<p>' + t + '</p>'; }
    }
    return h + (ul ? '</ul>' : '');
  }
  function base() { return datos.tarjetas.filter((t) => t.kind === f.kind); }
  function filtrar() {
    let l = base().filter((t) => (f.curso === 'all' || t.course === f.curso) && (f.tema === 'all' || t.tema === f.tema) && (f.origen === 'all' || t.origen === f.origen) && !(f.ocultar && hechos.has(t.id)));
    if (f.orden === 'ant') l = l.slice().reverse();
    if (f.orden === 'azar') { if (!orden) orden = new Map(datos.tarjetas.map((t) => [t.id, Math.random()])); l = l.slice().sort((a, b) => orden.get(a.id) - orden.get(b.id)); }
    return l;
  }
  function opciones(sel, valores, actual, todos) {
    sel.innerHTML = `<option value="all">${todos}</option>` + valores.map(([v, n, c]) => `<option value="${esc(v)}"${v === actual ? ' selected' : ''}>${esc(n)} (${c})</option>`).join('');
  }
  function pintarFiltros() {
    $('tipos').innerHTML = KINDS.map(([k, n]) => `<button role="tab" data-k="${k}" class="${k === f.kind ? 'on' : ''}" aria-selected="${k === f.kind}">${n} <small>${datos.tarjetas.filter((t) => t.kind === k).length}</small></button>`).join('');
    $('tipos').querySelectorAll('button').forEach((b) => b.onclick = () => { f.kind = b.dataset.k; f.tema = 'all'; f.origen = 'all'; idx = 0; pintarFiltros(); pintar(); });
    const b = base();
    const cnt = (fn) => { const m = new Map(); b.forEach((t) => m.set(fn(t), (m.get(fn(t)) || 0) + 1)); return m; };
    const cc = cnt((t) => t.course);
    opciones($('f-curso'), [['nuevo', 'Curso nuevo (desde ago 2024)', cc.get('nuevo') || 0], ['viejo', 'Curso viejo', cc.get('viejo') || 0]].filter((x) => x[2]), f.curso, 'Todos los cursos');
    const ct = cnt((t) => t.tema);
    opciones($('f-tema'), Object.entries(datos.temas).filter(([k]) => ct.get(k)).map(([k, n]) => [k, n, ct.get(k)]), f.tema, 'Todos los temas');
    const co = cnt((t) => t.origen);
    opciones($('f-origen'), [...co.entries()].map(([k, c]) => [k, k, c]), f.origen, f.kind === 'examen' ? 'Todos los exámenes' : f.kind === 'parcial' ? 'Todos los parciales' : 'Todos los talleres');
  }
  function etiquetaParte(p, i, todas) {
    if (!p.parte) return 'Ver la solución';
    const rep = todas.slice(0, i).filter((q) => q.parte === p.parte).length;
    const n = /^\d+$/.test(p.parte) ? p.parte : /^[ivx]+$/i.test(p.parte) && p.parte.length > 1 ? p.parte.toUpperCase() : p.parte + ')';
    return `Ver la solución de la parte ${n}${rep ? ' (continuación)' : ''}`;
  }
  function pintar() {
    lista = filtrar();
    idx = Math.max(0, Math.min(idx, lista.length - 1));
    const t = lista[idx];
    const total = base().length, h = base().filter((x) => hechos.has(x.id)).length;
    $('pos').textContent = lista.length ? `Ejercicio ${idx + 1} de ${lista.length}` : 'Sin ejercicios';
    $('prog').textContent = `Hechos: ${h} de ${total}`;
    $('ant').disabled = idx <= 0; $('sig').disabled = idx >= lista.length - 1;
    if (!t) { $('card').innerHTML = '<div class="pr-vacio"><b>No hay ejercicios con estos filtros.</b><br>Probá con otro curso o tema.</div>'; return; }
    history.replaceState(null, '', '#' + encodeURIComponent(t.id));
    const tipo = { examen: 'Examen', parcial: 'Parcial', taller: 'Taller' }[t.kind];
    let sol = '';
    if (t.sol.length) {
      sol = `<div class="pr-soluciones"><h3>Solución oficial${t.sol.length > 1 ? ' por parte' : ''}</h3>${t.nota ? `<div class="pr-aviso">${md(t.nota)}</div>` : ''}` +
        t.sol.map((p, i) => `<div class="pr-parte"><button aria-expanded="false">${etiquetaParte(p, i, t.sol)}<span>▾</span></button><div class="pr-sol">${p.html || '<p><i>(Esta parte de la solución es una figura o no se pudo extraer: mirala en el PDF original.)</i></p>'}</div></div>`).join('') +
        (t.sol.length > 1 ? '<button class="button button-quiet" id="todas">Mostrar todas las partes</button>' : '') + '</div>';
    } else {
      sol = `<div class="pr-sinsol">${t.kind === 'taller' && !t.origen.startsWith('Taller de preparación') ? 'Los talleres no tienen solución oficial publicada: resolvelo y compará en la clase de taller o con el material del tema.' : 'Este ejercicio no tiene solución oficial en el PDF disponible.'}</div>`;
    }
    $('card').innerHTML = `<div class="pr-meta"><span class="k-${t.kind}">${tipo}</span><span>${esc(t.origen)}</span><span>${esc(datos.temas[t.tema] || '')}</span><span>${t.course === 'nuevo' ? 'Curso nuevo' : 'Curso viejo'}</span></div>
      <h2>${esc(t.item)}</h2><div class="pr-letra">${t.letra}</div>
      <div class="pr-acciones"><button class="button button-quiet hecho${hechos.has(t.id) ? ' on' : ''}" id="hecho">${hechos.has(t.id) ? '✓ Hecho' : 'Marcar como hecho'}</button><a class="button button-quiet" href="${esc(t.pdf)}" target="_blank" rel="noopener noreferrer">PDF original ↗</a>${GUIAS[t.id] ? `<a class="button button-quiet" href="${GUIAS[t.id]}">Resolver paso a paso →</a>` : ''}</div>${sol}`;
    $('card').querySelectorAll('.pr-parte>button').forEach((b) => b.onclick = () => { const p = b.parentElement; p.classList.toggle('abierta'); b.setAttribute('aria-expanded', p.classList.contains('abierta')); });
    const todas = $('todas'); if (todas) todas.onclick = () => $('card').querySelectorAll('.pr-parte').forEach((p) => p.classList.add('abierta'));
    $('hecho').onclick = () => { hechos.has(t.id) ? hechos.delete(t.id) : hechos.add(t.id); localStorage.setItem(KEY, JSON.stringify([...hechos])); pintar(); };
  }
  function mover(d) { const n = idx + d; if (n >= 0 && n < lista.length) { idx = n; pintar(); $('card').scrollIntoView({ behavior: 'smooth', block: 'start' }); } }
  $('ant').onclick = () => mover(-1); $('sig').onclick = () => mover(1);
  document.addEventListener('keydown', (e) => { if (e.target.closest('input,select,textarea')) return; if (e.key === 'ArrowRight') mover(1); if (e.key === 'ArrowLeft') mover(-1); });
  $('f-curso').onchange = (e) => { f.curso = e.target.value; idx = 0; pintar(); };
  $('f-tema').onchange = (e) => { f.tema = e.target.value; idx = 0; pintar(); };
  $('f-origen').onchange = (e) => { f.origen = e.target.value; idx = 0; pintar(); };
  $('f-orden').onchange = (e) => { f.orden = e.target.value; orden = null; idx = 0; pintar(); };
  $('f-hechos').onchange = (e) => { f.ocultar = e.target.checked; idx = 0; pintar(); };
  fetch('data.json', { cache: 'no-cache' }).then((r) => r.json()).then((d) => {
    datos = d;
    const pedido = decodeURIComponent(location.hash.slice(1));
    const t = d.tarjetas.find((x) => x.id === pedido);
    if (t) f.kind = t.kind;
    pintarFiltros(); lista = filtrar();
    if (t) idx = Math.max(0, lista.findIndex((x) => x.id === t.id));
    pintar();
  }).catch(() => { $('card').innerHTML = '<div class="pr-vacio">No se pudieron cargar los ejercicios.</div>'; });
})();
