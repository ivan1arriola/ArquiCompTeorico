/** Convierte la URL hash en una ruta y parámetros simples de la aplicación. */
export function parseRoute(hash = window.location.hash) {
  const raw = hash.replace(/^#\/?/, '');
  const [path = 'inicio', query = ''] = raw.split('?');
  const segments = path.split('/').filter(Boolean);
  const params = new URLSearchParams(query);
  return {
    section: segments[0] || 'inicio',
    id: segments[1] || null,
    query: params.get('q') || '',
  };
}

/** Navega a una ruta interna sin recargar la aplicación. */
export function navigate(path) {
  window.location.hash = `/${path.replace(/^\/+/, '')}`;
}
