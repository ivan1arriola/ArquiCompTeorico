import { escapeHtml } from '../dom.js';

/** Renderiza resultados globales de capítulos, preguntas y problemas. */
export function renderSearchResults(query, results) {
  if (!query.trim()) return '<section class="page-heading"><h1>Buscar</h1><p>Escribí un concepto, una pregunta o un tema del curso.</p></section>';
  const rows = results.map((item) => `<a class="search-result" href="${escapeHtml(item.href)}"><span class="result-type">${escapeHtml(item.type === 'chapter' ? 'Capítulo' : item.type === 'question' ? 'Pregunta' : 'Problema')}</span><strong>${escapeHtml(item.title)}</strong><p>${escapeHtml(item.text.slice(0, 220))}${item.text.length > 220 ? '…' : ''}</p></a>`).join('');
  return `<section class="page-heading"><p class="eyebrow">Búsqueda global</p><h1>Resultados</h1><p>${results.length} resultados para <strong>“${escapeHtml(query)}”</strong>.</p></section>${rows ? `<section class="search-results">${rows}</section>` : '<div class="empty-state"><h2>No se encontraron coincidencias</h2><p>Probá con otro término o una expresión más corta.</p></div>'}`;
}
