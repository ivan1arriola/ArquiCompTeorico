# Guía corregida de E/S e interrupciones (C y 8086)

Versión revisada (15/12/2026) de la guía de E/S e interrupciones subida por Iván, contrastada con las Notas 15 y 16 (2026), prácticos 9 y 10, talleres 9 y 10, soluciones oficiales y el banco de preguntas y problemas. Cada sección empieza con un diagrama o tabla.

- `gen.py` + `contenido.py` + `css_part.py` → `/tmp/build/guia_es.html`
- `node print.js /tmp/build/guia_es.html salida.pdf` (Playwright/Chromium)

## Libro HTML interactivo (GitHub Pages)

`web/` arma `sitio/paginas/es-interrupciones/index.html` (autocontenido, sin dependencias externas): partes I a X desde cero, con simulador de pila del 8086 paso a paso (PUSH/POP, CALL/RET, PUSHF/CLI/POPF, instalación del vector, interrupción completa con IRET y los errores RET/RETF), calculadoras de frecuencia, tics, vector, bits y máscaras, y el OR cableado por flanco.

    python3 Material_Estudio_Guias/Entrada_Salida/web/build.py

Para publicarlo: Settings → Pages → Deploy from a branch → carpeta `/docs`.
