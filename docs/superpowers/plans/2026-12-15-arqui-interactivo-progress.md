# Registro de ejecución — sitio interactivo de Arquitectura de Computadoras

**Rama:** `web/arqui-interactivo`  
**Plan:** [2026-12-15-arqui-interactivo-plan.md](../plans/2026-12-15-arqui-interactivo-plan.md)

## Estado de implementación

- [x] Extracción reproducible del orden de capítulos, las preguntas y los problemas desde Markdown.
- [x] Pruebas Python para catálogo, extracción de respuestas, etiquetas y continuidad de exámenes.
- [x] Aplicación estática con navegación por hash, lector y estado editorial visible.
- [x] Tarjetas con filtros por tema/examen, mezcla, revelado de respuestas y progreso local.
- [x] Simulador de interrupciones con pruebas de detección por nivel, por flanco y consulta de estado.
- [x] Índice de problemas, búsqueda global y precarga PWA del contenido textual.
- [x] Workflow de pruebas, construcción y publicación en GitHub Pages.
- [x] Ejecutar el workflow contra las fuentes reales del repositorio: 20 capítulos, 116 preguntas y 6 problemas extraídos correctamente.
- [ ] Confirmar el primer despliegue público y revisar navegación, recursos y consola.

## Verificaciones locales

- `python -m unittest discover -s Herramientas/web/tests -v`
- `npm test --prefix sitio`
- `python -m compileall -q Herramientas/web`
- `node --check sitio/assets/js/app.js`
- `node --check sitio/service-worker.js`

La construcción completa con los materiales reales se ejecuta en GitHub Actions, dado que este entorno no puede clonar el repositorio directamente.


## Publicación pendiente

El workflow se limita al branch `main` porque el entorno de despliegue de GitHub Pages está sujeto a las reglas del repositorio. El PR del sitio debe integrarse después del PR #4; luego se activa el primer despliegue con Pages configurado como GitHub Actions.
