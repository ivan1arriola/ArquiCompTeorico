import { escapeHtml, statusLabel } from '../dom.js';

/** Renderiza el índice del libro con el estado editorial visible. */
export function renderBookIndex(chapters, presentationHtml) {
  const items = chapters.map((chapter, index) => `
    <a class="chapter-row" href="#/libro/${encodeURIComponent(chapter.id)}">
      <span class="chapter-number">${String(index + 1).padStart(2, '0')}</span>
      <span class="chapter-main"><strong>${escapeHtml(chapter.title)}</strong><small>${escapeHtml(statusLabel(chapter.status))}</small></span>
      <span class="chapter-arrow" aria-hidden="true">→</span>
    </a>
  `).join('');
  return `
    <section class="page-heading"><p class="eyebrow">Material de estudio · V7</p><h1>Libro</h1><p>Veinte capítulos ordenados según el recorrido del curso. El documento de presentación está disponible antes del índice.</p></section>
    <details class="presentation-panel"><summary>Presentación del material</summary><div class="prose">${presentationHtml || '<p>La presentación todavía no está disponible.</p>'}</div></details>
    <section class="chapter-list" aria-label="Índice de capítulos">${items}</section>
  `;
}

/** Renderiza un capítulo y mantiene visibles sus fuentes y avisos editoriales. */
export function renderChapter(chapter, html, chapters) {
  const currentIndex = chapters.findIndex((item) => item.id === chapter.id);
  const previous = chapters[currentIndex - 1];
  const next = chapters[currentIndex + 1];
  const navigation = `
    <div class="reader-navigation">
      ${previous ? `<a href="#/libro/${encodeURIComponent(previous.id)}">← ${escapeHtml(previous.title)}</a>` : '<span></span>'}
      ${next ? `<a href="#/libro/${encodeURIComponent(next.id)}">${escapeHtml(next.title)} →</a>` : '<span></span>'}
    </div>`;
  return `
    <section class="reader-top"><a class="back-link" href="#/libro">← Índice del libro</a><p class="eyebrow">Capítulo ${String(currentIndex + 1).padStart(2, '0')} de ${chapters.length}</p><h1>${escapeHtml(chapter.title)}</h1>
      <span class="status-pill status-${escapeHtml(chapter.status)}">${escapeHtml(statusLabel(chapter.status))}</span>
      ${chapter.status_note ? `<p class="status-note">${escapeHtml(chapter.status_note)}</p>` : ''}
      <a class="source-link" href="${escapeHtml(chapter.source_url)}" target="_blank" rel="noopener noreferrer">Ver Markdown fuente en GitHub ↗</a>
    </section>
    <article class="prose chapter-content">${html || '<p>No se pudo cargar el capítulo.</p>'}</article>
    ${navigation}
  `;
}
