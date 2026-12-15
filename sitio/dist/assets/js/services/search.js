/** Normaliza texto en español para búsqueda sin distinguir mayúsculas ni tildes. */
export function normalizeSearchText(value) {
  return String(value ?? '')
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLocaleLowerCase('es')
    .replace(/[^a-z0-9]+/g, ' ')
    .trim();
}

/** Busca coincidencias en el índice generado y prioriza título sobre contenido. */
export function searchContent(index, query, limit = 30) {
  const terms = normalizeSearchText(query).split(/\s+/).filter(Boolean);
  if (!terms.length) return [];

  return index
    .map((item) => {
      const title = normalizeSearchText(item.title);
      const text = normalizeSearchText(item.text);
      const haystack = `${title} ${text}`;
      if (!terms.every((term) => haystack.includes(term))) return null;
      const score = terms.reduce((total, term) => total + (title.includes(term) ? 5 : 1), 0);
      return { ...item, score };
    })
    .filter(Boolean)
    .sort((a, b) => b.score - a.score || a.title.localeCompare(b.title, 'es'))
    .slice(0, limit);
}
