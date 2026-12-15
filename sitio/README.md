# Sitio interactivo de Arquitectura de Computadoras

Aplicación web estática construida desde las fuentes Markdown de este repositorio.

## Contenido

- Libro V7: 20 capítulos, con sus avisos editoriales, recursos y trazabilidad.
- Tarjetas: 116 preguntas reales de examen, con filtros y progreso local.
- Ejercicios: seis problemas de los últimos tres exámenes, vinculados a sus fuentes.
- Simulador: dos controladores que comparten una línea INT, con detección por nivel o por flanco.
- Búsqueda global y soporte PWA para consultar el contenido textual sin conexión.

## Construcción local

Requisitos: Python 3.11 o posterior, Node.js 22 y Pandoc 3.x.

Desde la raíz del repositorio:

```bash
python -m unittest discover -s Herramientas/web/tests -v
npm test --prefix sitio
python Herramientas/web/build_site.py
```

El resultado queda en `sitio/dist/`. El constructor no modifica los Markdown canónicos; solo genera HTML, JSON, recursos copiados y el manifiesto de precarga.

## Publicación en GitHub Pages

El workflow `.github/workflows/site.yml` construye y verifica el sitio en cada Pull Request. Al recibir un `push` a `main` o a `web/arqui-interactivo`, publica el artefacto mediante GitHub Pages.

Para habilitar la publicación por primera vez, una persona con permisos de administración debe abrir **Settings → Pages → Build and deployment → Source** y seleccionar **GitHub Actions**. Después de esa configuración, los despliegues quedan automatizados.

URL prevista del sitio: <https://ivan1arriola.github.io/ArquiCompTeorico/>.

El repositorio es público y el sitio de Pages también será accesible públicamente. El progreso de las tarjetas se guarda solo en el almacenamiento local del navegador; no se envía a un servidor.
