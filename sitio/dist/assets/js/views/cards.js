import { escapeHtml } from '../dom.js';

/** Renderiza filtros y la tarjeta activa del banco de preguntas. */
export function renderCards({ questions, filtered, current, position, total, progress, filters, revealed }) {
  const topics = [...new Set(questions.map((question) => question.topic))];
  const exams = [...new Set(questions.map((question) => question.exam))].sort((a, b) => a.localeCompare(b, 'es'));
  const topicOptions = ['<option value="all">Todos los temas</option>', ...topics.map((topic) => `<option value="${escapeHtml(topic)}" ${filters.topic === topic ? 'selected' : ''}>${escapeHtml(topic)}</option>`)].join('');
  const examOptions = ['<option value="all">Todos los exámenes</option>', ...exams.map((exam) => `<option value="${escapeHtml(exam)}" ${filters.exam === exam ? 'selected' : ''}>${escapeHtml(exam)}</option>`)].join('');
  const stats = progress;
  const card = current ? `
    <article class="flashcard">
      <div class="flashcard-meta"><span>${escapeHtml(current.topic)}${progress.current ? ` · ${progress.current === 'known' ? 'La sé' : 'Para repasar'}` : ''}</span><span>Examen ${escapeHtml(current.exam)} · Pregunta ${escapeHtml(current.question_number)}</span></div>
      <div class="flashcard-question prose">${current.question_html}</div>
      <div class="flashcard-actions"><button class="button button-primary" data-action="reveal-answer" aria-expanded="${revealed}">${revealed ? 'Ocultar respuesta' : 'Ver respuesta'}</button></div>
      ${revealed ? `<section class="answer-panel"><div class="answer-heading"><h3>Respuesta</h3><span class="answer-label">${escapeHtml(current.answer_label)}</span></div><div class="prose">${current.answer_html}</div><a class="source-link" href="${escapeHtml(current.source_url)}" target="_blank" rel="noopener noreferrer">Consultar fuente ↗</a></section>` : ''}
      <div class="flashcard-footer"><button class="button button-quiet" data-action="mark-review">Marcar para repasar</button><button class="button button-success" data-action="mark-known">La sé</button></div>
    </article>
  ` : '<div class="empty-state"><h2>No hay preguntas con esos filtros</h2><p>Probá con otro tema o examen.</p></div>';
  return `
    <section class="page-heading"><p class="eyebrow">Práctica activa · 116 preguntas</p><h1>Tarjetas</h1><p>Preguntas teóricas tomadas de exámenes reales. Las respuestas conservan las etiquetas editoriales del banco original.</p></section>
    <section class="progress-strip"><div><strong>${stats.known}</strong><span>La sé</span></div><div><strong>${stats.review}</strong><span>Para repasar</span></div><div><strong>${total}</strong><span>En este filtro</span></div><div class="progress-track"><span style="width:${total ? Math.min(100, stats.known / total * 100) : 0}%"></span></div></section>
    <section class="filter-row" aria-label="Filtros de preguntas"><label>Tema<select data-filter="topic">${topicOptions}</select></label><label>Examen<select data-filter="exam">${examOptions}</select></label><button class="button button-quiet" data-action="shuffle">Mezclar</button></section>
    <div class="card-position">${filtered.length ? `Pregunta ${position + 1} de ${filtered.length}` : 'Sin preguntas'}</div>
    ${card}
    <div class="card-navigation"><button class="button button-quiet" data-action="previous" ${position <= 0 ? 'disabled' : ''}>← Anterior</button><button class="button button-primary" data-action="next" ${position >= filtered.length - 1 ? 'disabled' : ''}>Siguiente →</button></div>
  `;
}
