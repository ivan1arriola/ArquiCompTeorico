# Plan de implementación: sitio interactivo de ArquiCompTeorico

**Spec:** [2026-12-15-arqui-interactivo-design.md](../specs/2026-12-15-arqui-interactivo-design.md)  
**Rama:** `web/arqui-interactivo`  
**Base:** integración aislada de `main` con la base documental V7 del PR #4. No se modifica `main` ni se cierra ningún PR existente.

## Restricciones globales

- Trabajar únicamente dentro de `Herramientas/web/`, `sitio/`, documentación del sitio y el README raíz cuando corresponda.
- No editar los Markdown fuente del libro, banco de preguntas o problemas.
- Mantener JavaScript sin framework y sin backend.
- Cada cambio funcional sigue TDD: prueba nueva, ejecución que demuestre el fallo esperado, implementación mínima y nueva ejecución.
- No dar por validado un capítulo si la fuente contiene avisos de revisión pendiente.

## Interfaces previstas

- `build_site.py`: entrada de construcción desde la raíz del repositorio.
- `content.py`: lectura de `orden.txt`, extracción de preguntas y metadatos de fuentes.
- `sitio/data/chapters.json`: `[{id,title,source,html,status}]`.
- `sitio/data/questions.json`: `[{id,topic,exam,questionNumber,questionHtml,answerHtml,answerLabel,source}]`.
- `sitio/data/search-index.json`: registros de capítulos y preguntas con texto normalizado y destino.
- `progress-store.js`: interfaz de progreso desacoplada de `localStorage`.
- `interruptions-model.js`: transición pura del modelo de línea INT, controladores y detección.

## Tarea 1 — Constructor y extracción de contenido

1. Crear primero pruebas Python para:
   - leer los 20 capítulos en el orden de `orden.txt`;
   - detectar títulos y avisos de estado;
   - extraer preguntas y respuestas de T01–T10;
   - conservar la etiqueta de respuesta y el origen;
   - rechazar bloques sin pregunta o respuesta en vez de descartarlos silenciosamente.
2. Ejecutar `python -m unittest discover -s Herramientas/web/tests -v` y confirmar fallos por las funciones aún inexistentes.
3. Implementar `content.py` y `build_site.py`, usando Pandoc para HTML5, MathML y recursos locales.
4. Construir los índices de capítulos, preguntas, problemas y búsqueda.
5. Verificar: 20 capítulos, 116 preguntas y fuentes no vacías.

## Tarea 2 — Aplicación base, navegación y lector

1. Crear pruebas Node para el enrutador y la resolución de destinos.
2. Implementar el esqueleto accesible: navegación, encabezado, búsqueda, panel lateral y vistas.
3. Implementar inicio y catálogo de capítulos.
4. Renderizar el HTML generado por Pandoc sin reinterpretar ni modificar el contenido.
5. Añadir enlaces a las páginas originales de verificación y a las fuentes.

Verificación: `npm test --prefix sitio` y construcción del sitio.

## Tarea 3 — Tarjetas y progreso

1. Escribir pruebas para filtros por tema/examen, avance, estado conocido/repaso y persistencia.
2. Implementar el mazo a partir de `questions.json`; no duplicar las 116 preguntas en JavaScript.
3. Añadir revelar respuesta, siguiente/anterior, aleatorio, marcar «La sé» y «Repasar».
4. Mostrar progreso por tema y total.

Verificación: pruebas Node y recuento de 116 preguntas generado desde Markdown.

## Tarea 4 — Simulador de interrupciones

1. Escribir pruebas del modelo antes de la interfaz:
   - detección por nivel mientras INT permanece en 1;
   - detección por flanco solo al pasar de 0 a 1;
   - segundo controlador que solicita mientras la línea común ya está alta;
   - atención del primer controlador sin generar un nuevo flanco para el segundo;
   - recuperación cuando INT baja y vuelve a subir.
2. Implementar el modelo puro `interruptions-model.js`.
3. Crear controles visuales para dos controladores, modo de detección, paso de CPU y atención de cada controlador.
4. Mostrar línea INT, estado de cada controlador y registro de eventos.

Verificación: pruebas unitarias del modelo y revisión de los estados límite.

## Tarea 5 — Ejercicios, búsqueda y experiencia sin conexión

1. Añadir la vista de problemas con los seis ejercicios, PDF y fuentes Markdown.
2. Escribir pruebas para búsqueda global y normalización de términos.
3. Implementar resultados con fragmento y enlace al capítulo/pregunta.
4. Añadir manifest, iconos locales y service worker con precarga del contenido generado.
5. Añadir pruebas del constructor y una acción de GitHub Actions para ejecutar pruebas y construir el sitio.
6. Documentar cómo construir localmente y cómo activar GitHub Pages después de la revisión.

Verificación final:
- `python -m unittest discover -s Herramientas/web/tests -v`
- `npm test --prefix sitio`
- `python Herramientas/web/build_site.py`
- inspección de archivos generados, enlaces internos, recursos y consola del navegador.

## Revisión final

- Revisar la diferencia completa contra la base de la rama.
- Comprobar que no se modificaron los materiales fuente ni los PR existentes.
- Verificar accesibilidad básica, navegación por teclado, estados vacíos y errores de carga.
- Informar las pruebas ejecutadas, limitaciones restantes y el estado de la rama. No fusionar ni publicar automáticamente.


## Aprobación de publicación (15/12/2026)

Iván confirmó que el sitio debe publicarse en GitHub. La plataforma elegida es GitHub Pages, con despliegue automático desde `main` y desde `web/arqui-interactivo`. Los Pull Requests ejecutan las pruebas y la construcción, pero no despliegan. Para el primer despliegue, Pages debe tener configurado **Settings → Pages → Build and deployment → Source: GitHub Actions**.


## Aprobación de publicación (15/12/2026)

Iván confirmó que el sitio debe publicarse en GitHub. La plataforma elegida es GitHub Pages, con despliegue automático desde `main`. Los Pull Requests ejecutan pruebas y construcción, pero no despliegan. El PR del sitio depende de la integración previa del PR #4, que aporta el libro V7. Para el primer despliegue, Pages debe tener configurado **Settings → Pages → Build and deployment → Source: GitHub Actions**.
