# Diseño: sitio interactivo de Arquitectura de Computadoras

**Fecha:** 15/12/2026  
**Repositorio:** `ivan1arriola/ArquiCompTeorico`  
**Rama de trabajo:** `web/arqui-interactivo`

## Objetivo

Crear una aplicación web estática para estudiar Arquitectura de Computadoras desde el material ya mantenido en este repositorio. FingCards se toma como referencia de interacción (tarjetas, filtros, progreso y mapa de dominio), no como código para copiar.

## Decisiones de arquitectura

- **Aplicación estática:** HTML, CSS y JavaScript moderno con módulos ES. Sin backend, cuentas ni sincronización remota.
- **Fuente de verdad:** los documentos Markdown y los archivos del repositorio. No mantener versiones paralelas del contenido.
- **Generación:** Python + Pandoc convierten el libro V7 y el banco de preguntas en HTML/JSON estáticos. Se reutiliza la gramática Markdown y el tratamiento matemático del generador existente, sin modificarlo.
- **Publicación prevista:** GitHub Pages. La primera entrega incluye construcción y verificación automatizadas; no cambia la configuración de Pages ni publica el sitio automáticamente.
- **Progreso:** `localStorage`, con una capa de almacenamiento desacoplada para poder probarla.
- **Uso sin conexión:** manifiesto PWA y service worker que precarga la aplicación, el índice, las preguntas y los capítulos generados.
- **Idioma:** español, conservando la terminología y el texto de las fuentes.

## Fuentes de contenido

| Contenido | Fuente canónica |
|---|---|
| Orden y catálogo del libro | `Material_Estudio_Libro/orden.txt` |
| Capítulos | `Material_Estudio_Libro/capitulos/*/capitulo.md` |
| Preguntas teóricas | `Material_Estudio_Preguntas/fuentes/temas/T01.md` a `T10.md` |
| Introducción y criterio del banco | `Material_Estudio_Preguntas/fuentes/intro.md` |
| Problemas resueltos | `Material_Estudio_Problemas/fuentes/parte0.md` a `parte4.md` |

El constructor debe detectar los 20 capítulos y las 116 preguntas desde las fuentes; no se codifican manualmente en JavaScript.

## Experiencia

1. **Inicio:** acceso a Libro, Tarjetas, Ejercicios y Simulador; resumen del progreso.
2. **Libro:** índice de 20 capítulos, lectura dentro de la aplicación, búsqueda y enlaces a recursos originales.
3. **Tarjetas:** pregunta/respuesta, filtros por tema y examen, orden aleatorio, marcar «La sé» o «Repasar», progreso persistente.
4. **Ejercicios:** índice de los problemas resueltos y acceso a sus fuentes y PDF.
5. **Simulador:** modelo didáctico de detección de interrupciones por nivel y por flanco con dos controladores conectados a una línea INT común. No pretende emular una CPU completa.
6. **Búsqueda:** búsqueda global sobre capítulos y preguntas, con acceso al contenido de origen.

## Fidelidad y límites

- No corregir, resumir ni enriquecer automáticamente el contenido del libro.
- Conservar los avisos `::: pendiente` y cualquier indicación de revisión incompleta de los capítulos. La interfaz no debe presentar una extracción pendiente de cotejo como material ya validado.
- Distinguir las respuestas oficiales de las erratas, complementos y respuestas elaboradas, usando las etiquetas que aparecen en el banco.
- Las imágenes incrustadas se sirven desde el sitio; los enlaces a páginas de verificación y fuentes originales pueden abrir GitHub.
- No modificar los PDF oficiales de `Material_Curso/`, el clon del laboratorio ni las fuentes originales del libro, banco y problemas.
- No incorporar código ni contenido de FingCards: se toma como referencia de producto y comportamiento.

## Estructura propuesta

```text
Herramientas/web/
  build_site.py
  content.py
  tests/
sitio/
  index.html
  manifest.webmanifest
  service-worker.js
  assets/
    css/
    js/
      app.js
      router.js
      views/
      services/
      simulators/
  data/                 # JSON generado
  content/              # HTML generado desde Markdown
  tests/
  package.json
  .gitignore
```

`sitio/data`, `sitio/content` y `sitio/dist` son artefactos generados; no se convierten en una segunda fuente de verdad.

## Alternativas consideradas

- **React/Vite:** válido, pero añade dependencias y una capa de compilación que no aportan suficiente valor a este sitio estático inicial.
- **Renderizar Markdown en el navegador desde GitHub:** descartado por la dependencia de red, la resolución de recursos y el funcionamiento sin conexión.
- **Copiar manualmente capítulos y preguntas a JSON/HTML:** descartado porque genera duplicación y deriva respecto de las fuentes canónicas.

## Criterios de aceptación

- El constructor produce un catálogo de 20 capítulos y 116 preguntas, con sus fuentes y etiquetas.
- La lectura conserva tablas, fórmulas, bloques de código, diagramas y avisos de estado.
- Las tarjetas filtran, revelan respuestas y guardan el progreso localmente.
- El simulador reproduce correctamente las diferencias de detección por nivel y por flanco.
- La búsqueda devuelve resultados de capítulos y preguntas.
- La aplicación puede instalarse y volver a abrirse sin conexión después de la primera carga.
- Las pruebas automatizadas y la construcción completa pasan sin modificar las fuentes originales.


## Publicación en GitHub Pages

La aplicación se publica como sitio público del repositorio en <https://ivan1arriola.github.io/ArquiCompTeorico/>. El workflow `.github/workflows/site.yml` verifica los cambios en Pull Requests y despliega los pushes a `main` o `web/arqui-interactivo`. El repositorio y el material son públicos. El progreso de las tarjetas se guarda únicamente en `localStorage`; no existe backend ni sincronización de datos personales.


## Dependencia de integración del libro V7

Mientras el PR #4 no esté integrado, el workflow del sitio obtiene el libro desde la rama `estudio/v7-capitulos-15-16` en un checkout auxiliar. Una vez integrado el PR #4, la construcción en `main` lee directamente `Material_Estudio_Libro/`. El despliegue de GitHub Pages se limita a `main`, de modo que los branches de trabajo y los Pull Requests no publican versiones preliminares.
