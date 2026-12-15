const STORAGE_KEY = 'arqui-comp-progress-v1';
const VALID_STATUSES = new Set(['known', 'review']);

/** Persistencia local del progreso de las tarjetas, aislada de la interfaz. */
export function createProgressStore(storage = globalThis.localStorage) {
  if (!storage) throw new Error('No hay almacenamiento local disponible.');

  function read() {
    try {
      const parsed = JSON.parse(storage.getItem(STORAGE_KEY) || '{}');
      return parsed && typeof parsed === 'object' && !Array.isArray(parsed) ? parsed : {};
    } catch {
      return {};
    }
  }

  function write(progress) {
    storage.setItem(STORAGE_KEY, JSON.stringify(progress));
  }

  function getStatus(questionId) {
    const status = read()[questionId];
    return VALID_STATUSES.has(status) ? status : null;
  }

  function setStatus(questionId, status) {
    if (!questionId || typeof questionId !== 'string') {
      throw new TypeError('Se requiere un identificador de pregunta.');
    }
    if (status !== null && !VALID_STATUSES.has(status)) {
      throw new TypeError('Estado inválido: use known, review o null.');
    }
    const progress = read();
    if (status === null) delete progress[questionId];
    else progress[questionId] = status;
    write(progress);
  }

  function getStats() {
    const statuses = Object.values(read()).filter((value) => VALID_STATUSES.has(value));
    return {
      known: statuses.filter((value) => value === 'known').length,
      review: statuses.filter((value) => value === 'review').length,
      total: statuses.length,
    };
  }

  function clear() {
    storage.removeItem(STORAGE_KEY);
  }

  return { getStatus, setStatus, getStats, clear };
}
