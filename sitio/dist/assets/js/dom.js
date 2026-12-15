/** Escapa texto dinámico antes de interpolarlo en plantillas HTML. */
export function escapeHtml(value) {
  return String(value ?? '').replace(/[&<>"']/g, (character) => ({
    '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;',
  })[character]);
}

/** Construye una etiqueta neutral para los estados editoriales del capítulo. */
export function statusLabel(status) {
  const labels = {
    pendiente: 'Revisión pendiente',
    revisado: 'Revisión editorial',
    completo: 'Revisión completada',
    'sin-estado': 'Estado no indicado',
  };
  return labels[status] || status;
}

/** Devuelve una estructura de estado vacía para paneles de contenido. */
export function emptyState(title, description) {
  return `<section class="empty-state"><h2>${escapeHtml(title)}</h2><p>${escapeHtml(description)}</p></section>`;
}
