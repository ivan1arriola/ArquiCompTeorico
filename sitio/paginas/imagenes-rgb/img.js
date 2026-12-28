/* Imágenes RGB (examen 23/07/2026): visualizador del algoritmo, mapa de memoria y pasos que se desbloquean */
(function () {
  const $ = (id) => document.getElementById(id);
  const hex = (n, w = 4) => '0x' + n.toString(16).toUpperCase().padStart(w, '0');

  /* ---------- 1. Visualizador del C ---------- */
  const CODE = [
    'unsigned char largo = imgLista->largo;',
    'unsigned char ancho = imgLista->ancho;',
    'for (short i = 0; i < largo * ancho; i++){',
    '    imgArr.pixeles[i].r = 255;',
    '    imgArr.pixeles[i].g = 255;',
    '    imgArr.pixeles[i].b = 255;',
    '}',
    'nodoPixel* pixel = imgLista->pixeles;',
    'while (pixel != NULL){',
    '    char col = pixel->columna;',
    '    char fila = pixel->fila;',
    '    short indice = col * largo + fila;',
    '    imgArr.pixeles[indice].r = pixel->px.r;',
    '    imgArr.pixeles[indice].g = pixel->px.g;',
    '    imgArr.pixeles[indice].b = pixel->px.b;',
    '    pixel = pixel->sig;',
    '}',
    '// fin: imgArr tiene la imagen completa',
  ];
  const LARGO = 3, ANCHO = 2;
  const NODOS = [
    { dir: 0x0040, px: [220, 40, 40], col: 1, fila: 2 },
    { dir: 0x0047, px: [40, 160, 70], col: 0, fila: 1 },
    { dir: 0x004E, px: [60, 90, 220], col: 1, fila: 0 },
  ];
  NODOS.forEach((n, k) => (n.sig = k + 1 < NODOS.length ? NODOS[k + 1].dir : 0));

  function traza() {
    const s = [];
    const st = { v: {}, arr: Array(LARGO * ANCHO).fill(null), nodo: -1, cell: -1 };
    const push = (lines, msg, changed = []) =>
      s.push({ lines, msg, changed, v: { ...st.v }, arr: st.arr.slice(), nodo: st.nodo, cell: st.cell });
    st.v.largo = LARGO; push([0], 'Se lee el largo (cantidad de columnas).', ['largo']);
    st.v.ancho = ANCHO; push([1], 'Se lee el ancho (cantidad de filas).', ['ancho']);
    for (let i = 0; i < LARGO * ANCHO; i++) {
      st.v.i = i; st.cell = -1; push([2], `i = ${i} < ${LARGO * ANCHO}: se entra al for.`, ['i']);
      st.arr[i] = [255, 255, 255]; st.cell = i; push([3, 4, 5], `pixeles[${i}] queda blanco (255, 255, 255).`);
    }
    st.v.i = LARGO * ANCHO; st.cell = -1; push([2], `i = ${LARGO * ANCHO} ya no es menor que ${LARGO * ANCHO}: termina el for. Todo es blanco.`, ['i']);
    st.v.pixel = hex(NODOS[0].dir); st.nodo = 0; push([7], 'pixel apunta al primer nodo de la lista.', ['pixel']);
    NODOS.forEach((n, k) => {
      st.nodo = k; st.cell = -1; push([8], `pixel = ${hex(n.dir)} no es NULL: se entra al while.`);
      st.v.col = n.col; st.v.fila = n.fila; push([9, 10], `Se leen columna = ${n.col} y fila = ${n.fila} del nodo.`, ['col', 'fila']);
      const idx = n.col * LARGO + n.fila;
      st.v.indice = idx; st.cell = idx; push([11], `indice = ${n.col} · ${LARGO} + ${n.fila} = ${idx}.`, ['indice']);
      st.arr[idx] = n.px.slice(); push([12, 13, 14], `Se copia el color (${n.px.join(', ')}) a pixeles[${idx}].`);
      st.v.pixel = n.sig ? hex(n.sig) : 'NULL'; st.cell = -1; st.nodo = n.sig ? k + 1 : -1;
      push([15], n.sig ? 'pixel pasa al nodo siguiente.' : 'El último nodo tiene sig = NULL.', ['pixel']);
    });
    push([8], 'pixel es NULL: termina el while.');
    push([17], 'Listo. Las casillas que no estaban en la lista quedaron blancas.');
    return s;
  }

  const PASOS = traza();
  let k = -1, timer = null;
  const VARS = ['largo', 'ancho', 'i', 'pixel', 'col', 'fila', 'indice'];

  function pinta() {
    const s = k >= 0 ? PASOS[k] : { lines: [], msg: 'Apretá «Paso» para empezar.', changed: [], v: {}, arr: Array(LARGO * ANCHO).fill(null), nodo: -1, cell: -1 };
    $('vCode').innerHTML = CODE.map((l, i) => `<li class="${s.lines.includes(i) ? 'on' : ''}">${l.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')}</li>`).join('');
    $('vMsg').textContent = (k >= 0 ? `Paso ${k + 1} de ${PASOS.length}. ` : '') + s.msg;
    $('vVars').innerHTML = VARS.map((n) => `<tr><td>${n}</td><td class="${s.changed.includes(n) ? 'ch' : ''}">${s.v[n] ?? '—'}</td></tr>`).join('');
    $('vList').innerHTML = NODOS.map((n, i) =>
      `<span class="node ${s.nodo === i ? 'on' : ''}"><span class="sw" style="background:rgb(${n.px})"></span>col ${n.col}, fila ${n.fila}<small>${hex(n.dir)} · sig ${n.sig ? hex(n.sig) : 'NULL'}</small></span>`
    ).join('<span class="arrow">→</span>') + '<span class="arrow">→ NULL</span>';
    $('vArr').innerHTML = s.arr.map((c, i) => {
      const dark = c && (c[0] + c[1] + c[2]) < 400;
      const style = c ? `background:rgb(${c})` : '';
      return `<div class="cell ${s.cell === i ? 'on' : ''} ${dark ? 'dark' : ''}" style="${style}">[${i}]<small>${c ? c.join(',') : 'basura'}</small></div>`;
    }).join('');
  }
  function paso() { if (k < PASOS.length - 1) { k++; pinta(); } else stop(); }
  function stop() { clearInterval(timer); timer = null; $('vAuto').textContent = 'Reproducir'; }
  $('vPaso').onclick = () => { stop(); paso(); };
  $('vReset').onclick = () => { stop(); k = -1; pinta(); };
  $('vAuto').onclick = () => {
    if (timer) return stop();
    if (k >= PASOS.length - 1) k = -1;
    $('vAuto').textContent = 'Pausa';
    timer = setInterval(paso, 900);
  };
  pinta();

  /* ---------- 2. Mapa de memoria de la parte a) ---------- */
  ['aL', 'aA'].forEach((id) => {
    $(id).innerHTML = [1, 2, 3, 4].map((n) => `<option ${n === 2 ? 'selected' : ''}>${n}</option>`).join('');
    $(id).onchange = mapa;
  });
  function mapa() {
    const L = +$('aL').value, A = +$('aA').value, N = L * A;
    const rows = [['ES:[BX]', 'img.largo', ''], ['ES:[BX+1]', 'img.ancho', '']];
    for (let i = 0; i < N; i++) ['r', 'g', 'b'].forEach((c, j) => rows.push([`ES:[BX+${(2 + 3 * i + j).toString(16).toUpperCase()}]`, `img.pixeles[${i}].${c}`, c]));
    $('aMap').innerHTML = `<table class="mapa"><tr><th>Dirección</th><th>Contenido</th></tr>${rows.map((r) => `<tr class="${r[2]}"><td>${r[0]}</td><td>${r[1]}</td></tr>`).join('')}</table>` +
      `<p class="res">N = ${L} × ${A} = ${N} píxeles. Tamaño = 2 + 3 · ${N} = ${2 + 3 * N} bytes (desplazamientos 0 a ${(1 + 3 * N).toString(16).toUpperCase()}h).</p>`;
  }
  mapa();

  /* ---------- 3. Pasos que se desbloquean ---------- */
  const KEY = 'arqui-imgrgb-nivel';
  const TOTAL = 10;
  const leer = () => Math.min(TOTAL, Math.max(1, parseInt(localStorage.getItem(KEY) || '1', 10) || 1));
  const guardar = (n) => { try { localStorage.setItem(KEY, String(n)); } catch (e) { /* sin almacenamiento */ } };
  const secciones = [...document.querySelectorAll('.paso')];

  secciones.forEach((sec) => {
    const n = +sec.dataset.n;
    const msg = document.createElement('p');
    msg.className = 'lockmsg';
    msg.textContent = `Se abre cuando respondas la pregunta del paso ${n - 1}.`;
    sec.querySelector('h3').after(msg);
    const ch = sec.querySelector('.check');
    if (!ch) return;
    const ans = document.createElement('div');
    ans.className = 'ans';
    const fb = document.createElement('span');
    fb.className = 'fb';
    const ok = () => {
      ch.classList.add('done');
      fb.innerHTML = `<span class="ok">Correcto: ${ch.dataset.ans}.</span>`;
      abrirHasta(n + 1, true);
    };
    if (ch.dataset.kind === 'num') {
      const inp = document.createElement('input');
      inp.type = 'text'; inp.inputMode = 'numeric'; inp.setAttribute('aria-label', 'Respuesta');
      const b = document.createElement('button'); b.type = 'button'; b.className = 'btn'; b.textContent = 'Comprobar';
      const probar = () => {
        if (inp.value.trim().replace(/\s|bytes?/gi, '') === ch.dataset.ans) ok();
        else fb.innerHTML = '<span class="bad">No es eso. Revisá la tabla de arriba y probá de nuevo.</span>';
      };
      b.onclick = probar; inp.onkeydown = (e) => { if (e.key === 'Enter') probar(); };
      ans.append(inp, b);
    } else {
      ch.dataset.opts.split('|').forEach((o) => {
        const b = document.createElement('button'); b.type = 'button'; b.className = 'opt'; b.textContent = o;
        b.onclick = () => {
          if (o === ch.dataset.ans) { b.classList.add('ok'); ok(); }
          else { b.classList.add('bad'); fb.innerHTML = '<span class="bad">No. Pensalo otra vez.</span>'; }
        };
        ans.append(b);
      });
    }
    const salto = document.createElement('button');
    salto.type = 'button'; salto.className = 'link'; salto.textContent = 'Abrir el siguiente igual';
    salto.onclick = () => { fb.innerHTML = `La respuesta era <b>${ch.dataset.ans}</b>.`; abrirHasta(n + 1, true); };
    ans.append(salto, fb);
    ch.append(ans);
    sec._ch = ch; sec._fb = fb;
  });

  function abrirHasta(n, scroll) {
    const prev = leer();
    if (n > prev) { guardar(n); }
    render();
    if (scroll && n > prev) {
      const s = secciones.find((x) => +x.dataset.n === n);
      if (s) setTimeout(() => s.scrollIntoView({ behavior: 'smooth', block: 'start' }), 150);
    }
  }
  function render() {
    const nivel = leer();
    secciones.forEach((s) => {
      const n = +s.dataset.n;
      s.classList.toggle('locked', n > nivel);
      if (s._ch && n < nivel) { s._ch.classList.add('done'); if (!s._fb.innerHTML) s._fb.innerHTML = `<span class="ok">Respuesta: ${s._ch.dataset.ans}.</span>`; }
    });
    $('pBar').style.width = (100 * (nivel - 1) / (TOTAL - 1)) + '%';
    $('pTxt').textContent = nivel >= TOTAL ? 'Llegaste a la respuesta oficial.' : `Paso ${nivel} de ${TOTAL} abierto.`;
  }
  $('pReset').onclick = () => {
    guardar(1);
    secciones.forEach((s) => { if (s._ch) { s._ch.classList.remove('done'); s._fb.innerHTML = ''; s._ch.querySelectorAll('.opt').forEach((b) => b.classList.remove('ok', 'bad')); s._ch.querySelectorAll('input').forEach((i) => (i.value = '')); } });
    render();
  };
  render();
  if (location.hash === '#p10' && leer() < TOTAL) location.hash = '#pasos';
})();
