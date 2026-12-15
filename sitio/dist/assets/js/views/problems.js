import { escapeHtml } from '../dom.js';

/** Renderiza los seis problemas agrupados por examen. */
export function renderProblemsIndex(problems) {
  const groups = new Map();
  for (const problem of problems) {
    if (!groups.has(problem.exam)) groups.set(problem.exam, []);
    groups.get(problem.exam).push(problem);
  }
  const content = [...groups.entries()].map(([exam, items]) => `
    <section class="problem-group"><h2>Examen ${escapeHtml(exam)}</h2>
      ${items.map((problem) => `<a class="problem-row" href="#/ejercicios/${encodeURIComponent(problem.id)}"><span class="problem-number">${escapeHtml(problem.number)}</span><span><strong>${escapeHtml(problem.title)}</strong><small>Parte ${escapeHtml(problem.part.replace('parte', '').replace('.md', ''))}</small></span><span aria-hidden="true">→</span></a>`).join('')}
    </section>`).join('');
  return `<section class="page-heading"><p class="eyebrow">Evaluaciones recientes · 2025–2026</p><h1>Ejercicios resueltos</h1><p>Seis problemas de los tres exámenes más recientes, con consigna, razonamiento, solución y verificaciones.</p></section><div class="problem-groups">${content}</div><section class="notice notice-muted">Las soluciones y sus aclaraciones se muestran tal como están en las fuentes. Consultá también el <a href="${escapeHtml('https://github.com/ivan1arriola/ArquiCompTeorico/blob/main/Material_Estudio_Problemas/Problemas_Ultimos_3_Examenes_Resueltos.pdf')}" target="_blank" rel="noopener noreferrer">PDF completo en el repositorio ↗</a>.</section>`;
}

/** Muestra el documento fuente que contiene el problema elegido. */
export function renderProblem(problem, html, problems) {
  return `<section class="reader-top"><a class="back-link" href="#/ejercicios">← Todos los problemas</a><p class="eyebrow">Examen ${escapeHtml(problem.exam)} · Problema ${escapeHtml(problem.number)}</p><h1>${escapeHtml(problem.title)}</h1><a class="source-link" href="${escapeHtml(problem.source_url)}" target="_blank" rel="noopener noreferrer">Ver fuente Markdown ↗</a></section><article class="prose problem-content">${html || '<p>No se pudo cargar el documento.</p>'}</article><div class="reader-navigation"><a href="#/ejercicios">Volver a ejercicios</a><span>${problems.length} problemas disponibles</span></div>`;
}
