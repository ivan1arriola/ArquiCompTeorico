# Memoria de Trabajo — Estado del Proyecto

> **Actualización 28/11/2026:** la antigua organización de 16 módulos 00–15 queda como antecedente. Por decisión de Iván, el documento 00 de introducción se excluye de la colección V5 de producción; la colección vigente queda en 20 documentos. El documento 01 —Sistemas de Numeración— sustituye al 10 como piloto metodológico único y primer documento de producción; una vez aprobado será el documento definitivo 01. El documento 10 se producirá en su orden ordinario. Ver la sección 9; las secciones anteriores conservan el registro histórico de decisiones y estados previos.

> Consolidación persistente de `MEMORY.md`, `ivan-arqcomp-parcial.md` y las reorganizaciones realizadas entre el **24/11/2026** y el **25/11/2026**.

---

> **Actualización 25/11/2026:** el objetivo vigente es el **examen del curso del 15/12/2026** (ver §6). Las secciones 1 a 5 son el registro histórico del horizonte del 2.º parcial; las afirmaciones que dejaron de ser ciertas están corregidas en el lugar y detalladas en §6.

## 1. Hito anterior: Segundo Parcial (25/11/2026) — horizonte terminado

> El 2.º parcial del 25/11/2026 ya pasó como horizonte de trabajo. El objetivo actual es el examen del curso del **15/12/2026** (alcance: curso completo `00`–`15`).

- **Fecha y hora del parcial:** **Miércoles 25/11/2026, 13:00–16:00** (hora de Uruguay, UTC−3).
- **Condiciones confirmadas (foro de EVA y clases):**
  - **Sin calculadora**.
  - **Se entrega cartilla de 8086** (referencia en [`Material_Curso/Temario/11_Arquitectura_Intel_x86/cartillaIntel.pdf`](../Material_Curso/Temario/11_Arquitectura_Intel_x86/cartillaIntel.pdf)).
  - **Circuitos secuenciales:** entran en el segundo parcial (**solo práctico**).
  - **MAL (microensamblador):** el docente confirmó en la **Clase 13 (2022)** que **MAL no se evalúa**.
  - **Algoritmo de Tomasulo:** **no se evalúa** (confirmado en foro EVA).

---

## 2. Estado de `Guia_Segundo_Parcial_2026`

Ubicación local actual: [`../Material_Curso/Material_Complementario_No_Oficial/Guia_Segundo_Parcial_2026/`](../Material_Curso/Material_Complementario_No_Oficial/Guia_Segundo_Parcial_2026/).

Los 8 PDFs fueron generados en **Estilo v2** el **24/11/2026 (~22:15 UY)** a partir de transcripciones de clase y notas del curso:

1. `2026_guia_p2_01_circuitos_secuenciales.pdf`
2. `2026_guia_p2_02_maquina_logica_y_von_neumann.pdf`
3. `2026_guia_p2_03_organizacion_de_la_cpu.pdf`
4. `2026_guia_p2_04_entrada_salida_e_interrupciones.pdf`
5. `2026_guia_p2_05_pipeline.pdf`
6. `2026_guia_p2_06_superescalares.pdf`
7. `2026_guia_p2_07_jerarquia_de_memoria.pdf`
8. `2026_guia_p2_08_microprocesador_8086.pdf`

> **Corrección (25/11/2026):** estas guías **inventaban datos**. Quedan solo como referencia de formato, nunca como fuente de contenido. Lo que sigue en esta sección y en la §3 que cita "las guías" es historial: cualquier dato tomado de ellas debe re-verificarse contra clases, Notas de Teórico o pruebas anteriores.

### Hallazgos absorbidos en `Material_Estudio_Personalizado/` (historial, pendiente de re-verificar)
- Los huecos detectados en `2026_guia_p2_08_microprocesador_8086.pdf` (modos de direccionamiento oficiales, cartilla `cartillaIntel.pdf`, `BIU`/`EU`, `ToUpper`, `invertirColores`, `buscarABB` y `buscoMayor`) y la integración de la **Clase 21 (2022)** (`2022_clase_21_superescalares.md`) quedaron resueltos en [`../Material_Estudio_Personalizado/11_Arquitectura_Intel_x86.md`](../Material_Estudio_Personalizado/11_Arquitectura_Intel_x86.md) y [`../Material_Estudio_Personalizado/15_Superescalares.md`](../Material_Estudio_Personalizado/15_Superescalares.md).

---

## 3. Correcciones críticas y errores conocidos en fuentes externas/oficiales

### Errores detectados en soluciones oficiales publicadas (ya señalados en las guías)
- `XOR ES, ES` (en lugar de inicializar `ES` vía registro general o valor válido).
- `OUT CONTROL, 0` (uso incorrecto de puerto/instrucción de control).
- Máscara de DMA: `0xEFFF` → `0x7FFF`.
- Ejercicios oficiales de 2.º parcial 2024/2025 integrados en las guías: `invertir_arbol` / `findNode` (memoria/8086), `bici` / DMA, Taller 11.

### Decisiones de auditorías externas (registradas en sesiones previas)
- **Aceptadas (alta prioridad):** `G`/`H`, `EiB`, Moore ×32, `INTA`, `DS`/`CS` en DMA, `bici`, fecha del taller de preparación, `100 ns` en Taller 11, `DIV`/`CWD`, `r0` en MIPS, distinción MAL vs MAC-1.
- **Rechazadas (mantener criterio del curso):** suponer `int` de 16 bits por defecto donde no aplica, quitar referencia a longitud de onda (pertenece a Clase 19 (2022)), renombrar MLP (*Machine-Level Parallelism*, Práctico 12 usa "nivel de máquina"), reordenar la numeración de los 8 PDFs.

### Precauciones con materiales de terceros
- `2024_apuntes_completos_estudiante_luca_scaboni.pdf` (Luca Scaboni, 218 págs.) y prácticos resueltos por estudiantes en [`Practicos_Resueltos_Estudiantes/`](../Material_Curso/Material_Complementario_No_Oficial/Practicos_Resueltos_Estudiantes/): útiles como referencia, pero **no oficiales** y pueden contener errores; contrastar siempre contra clases y notas del curso.
- `T06_2026_apunte_estudiante_cap11_maquina_logica_general_escaneado.pdf`: PDF escaneado/imagen (sin capa de texto extraíble en pág. 1).

---

## 4. Hitos completados (24/11/2026 — 25/11/2026)

1. **Transcripciones OpenFING preparadas para IA:** todas las **61 sesiones** (`21` de `Teorico_2022`, `24` de `Teorico_2014`, `15` de `Practico_2020`, `1` de `Laboratorio_2023`, incluida la Clase 21 recuperada `2022_clase_21_superescalares.md`) quedaron convertidas a `.md` con frontmatter YAML y tabla de bloques de 5 minutos, acompañadas de `_fragmentos.jsonl` y sus `.vtt` originales en `vtt_originales/`.
2. **Auditoría completa del Lab 1 (`MOAB`):** repositorio clonado intacto en [`../Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/`](../Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/) y los 24 commits documentados en [`../Laboratorio1/Documentacion/`](../Laboratorio1/Documentacion/).
3. **Biblioteca completa en Markdown ([`../Material_Estudio_Personalizado/`](../Material_Estudio_Personalizado/)):** redactados el 25/11/2026 los **16 módulos (`00`–`15`)** en correspondencia **1 a 1** con `Material_Curso/Temario/` en Estilo v2 (**corrección:** el "verificados" original ya no vale; solo `00` y `01` fueron revisados y se están pasando a Estilo v3, ver §6; con [`README.md`](../Material_Estudio_Personalizado/README.md) actualizado), con diagramas Mermaid + ASCII, código comentado ≤ 95 columnas, ejercicios resueltos con origen exacto, siglas por sección + Anexo A, trazabilidad de fuentes en Anexo B y citas de clases siempre con su año (`(2014)` / `(2020)` / `(2022)`).
4. **Integración completa en [`../Material_Curso/`](../Material_Curso/) (Opción B):** incorporados los 3 libros en [`Bibliografia/`](../Material_Curso/Bibliografia/) (con mapeo por tema en [`README_bibliografia.md`](../Material_Curso/Bibliografia/README_bibliografia.md)), las **61 sesiones OpenFING** (`183` archivos), `Material_Complementario_No_Oficial/` (`Guia_Segundo_Parcial_2026/` con 8 PDFs, `Resumenes_Estudiantes/` con 7 PDFs y `Practicos_Resueltos_Estudiantes/` con `27` archivos nuevos únicos correspondientes a los Prácticos 0–11) y los 4 PDFs oficiales faltantes en `Temario/`, sin carpeta `00_Indices/` y con los 16 archivos `.md` de `Temario/` actualizados (`469` archivos totales).
5. **Reorganización integral del repositorio (25/11/2026):** eliminada la carpeta temporal `Datos/` (tras migrar su contenido) y `Arquitectura de Computadoras-material_no_oficial/` (tras deduplicar contra `Material_Curso/`), unificada la documentación del Lab 1 en [`../Laboratorio1/Documentacion/`](../Laboratorio1/Documentacion/), agrupados los documentos transversales en [`Proyecto/`](../Proyecto/), eliminados los obsoletos (`INVENTARIO_DE_FUENTES.md`, `MAPA_DE_TEMAS.md`, `AUDITORIA_GUIA_2DO_PARCIAL/`), y migradas todas las referencias de `Material_Estudio_Personalizado/` y guías del proyecto desde `Datos/...` hacia `Material_Curso/...`.

---

## 5. Información faltante / pendiente de recuperar

1. **Exportación de conversaciones originales de ChatGPT/Claude** (`Conversaciones/exportacion_chatgpt/`): aún no fue copiada al repositorio local.
2. **Scratchpad `v2/` de generación de los 8 PDFs** (`/mnt/project-files/guia-segundo-parcial/`, `NNxsrc.html`, `sNNx.py`, `bld.py`, `v2.css`, `kmin.py`, `revision_siglas.md`): solo están los 8 PDFs compilados finales en `Guia_Segundo_Parcial_2026/`.
3. **Prácticos resueltos por estudiantes (Prácticos 0–11, ediciones 2022–2023):** **resuelto e integrado** el 25/11/2026 en [`../Material_Curso/Material_Complementario_No_Oficial/Practicos_Resueltos_Estudiantes/`](../Material_Curso/Material_Complementario_No_Oficial/Practicos_Resueltos_Estudiantes/) (`12` PDFs resueltos + `7` `.cpp` de Práctico 2 + `8` letras históricas no duplicadas). *Nota:* conviene contrastar Práctico 11 resuelto contra las guías oficiales y el Práctico 11 (2025/2026).
4. **Transcripción de la Clase 21 (2022):** recuperada e integrada en [`2022_clase_21_superescalares.md`](../Material_Curso/OpenFING/Teorico_2022/2022_clase_21_superescalares.md) y [`../Material_Estudio_Personalizado/15_Superescalares.md`](../Material_Estudio_Personalizado/15_Superescalares.md).

---

## 6. Decisiones del 25/11/2026

### Objetivo y fecha
- El **examen final del curso es el 15/12/2026**. `Proyecto/PLAN_DE_ESTUDIO.md` decía 14/12 y fue corregido. El horizonte del 2.º parcial (25/11/2026) terminó.
- Los `.md` de `Material_Estudio_Personalizado/` **no se compilan**: son la maqueta (borrador de diseño) del PDF/EPUB final. Un error en el `.md` pasa al documento final.

### Estructura del repositorio y git
- Renombres (referencias actualizadas por regex en todo el repo): `MaterialEnEVAYOpenFING/` → `Material_Curso/`; `Material_Estudio_MD/` → `Material_Estudio_Personalizado/`.
- **Pendiente:** mover `Laboratorio1/` dentro de `Material_Curso/`. Bloqueado porque la extensión de git de VS Code mantiene abierto el `.git` del submódulo.
- Git: repo local creado; remoto privado `https://github.com/ivan1arriola/ArquiCompTeorico`. `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023` es un **submódulo** (solo referencia, no se modifica).

### Agentes y reglas (`CLAUDE.md`)
- Reparto de modelos (Iván, 26/11/2026): leer con **Haiku** (`explorador`), escribir con **Sonnet** (`redactor`), analizar y mantener la calidad con **Opus** (sesión principal). `CLAUDE.md` actualizado.
- Los prompts de delegación y las definiciones de los agentes van **en inglés**; el contenido del repo y las respuestas, en español rioplatense.

### Documentos rectores y bibliografía
- Programa `Material_Curso/General/programa-arqcomp-2024_vigente.pdf` y objetivos `ObjetivosdeaprendizajeArquitectura2026.pdf`, ambos **transcriptos a `.md`** en la misma carpeta.
- Bibliografía básica = Notas de Teórico. Complementaria = Stallings 8e, Bryant & O'Hallaron 3e y Mano 3e. Hennessy & Patterson 6e está en la carpeta pero **no figura en el programa** (solo apoyo extra, marcado).
- `README_bibliografia.md` corregido: el PDF de Stallings 8e **sí incluye** el cap. 19 (Number Systems, PDF 763–770) y el cap. 20 (Digital Logic, PDF 771 en adelante).

### Reglas de contenido
- **No se inventa nada:** ni preguntas, ni ejercicios, ni ejemplos, ni datos propios. Todo sale de un archivo del repo y lleva su origen.
- Las guías de `Material_Curso/Material_Complementario_No_Oficial/Guia_Segundo_Parcial_2026/` inventaban datos: solo referencia de formato, nunca fuente.
- Los ejercicios resueltos en OpenFING deben aparecer en los módulos.
- Cada módulo: teoría + cómo resolver + ejercicios para hacer + anexo de soluciones.

### Estilo v3 (reemplaza a Estilo v2)
- Especificación en `Proyecto/CONTEXTO_DEL_PROYECTO.md` §3. Resumen: párrafos largos; código multilínea formateado; diagramas obligatorios con tipo visual declarado; índices con hipervínculos por parte; bloques `<div class="bloque">`; destacados `⚑ Preguntado en`; siglas solo en el anexo final (sin siglas administrativas como EVA); sin avisos atados a una fecha; toda información con fuente identificada.

### OpenFING `Practico_2020`
- Los 15 transcripts tenían nombres equivocados. Se renombraron según el ejercicio realmente resuelto (numeración 2023). Ver `Material_Curso/OpenFING/Practico_2020/README_ejercicios.md`.

### Estado de módulos
- `00` y `01` reescritos y revisados (v2 corregida); ahora se pasan a **v3**.
- Se quitó por falta de fuentes: "máquina multinivel" (en `00`) y prefijos SI/IEC (en `01`). "Por qué binario" se movió a `01`.
- `02`–`15`: **pendientes de revisión bajo v3**. Líneas de código conocidas a corregir: `11_Arquitectura_Intel_x86.md:505` y `13_Jerarquia_de_Memoria.md:602`.

### Hallazgos e inconsistencias
- Bryant & O'Hallaron 3e, Practice Problem 2.1: la solución tiene errores (el ítem A imprime `1101` para el hexadecimal B; en el ítem B la letra y la solución difieren).
- Código del curso: la FAQ dice **1466** y `formato_clases_2026.md` (más una respuesta de la FAQ) dice 1446. **1466 es el correcto**; falta corregir las apariciones de 1446.
- Posible problema, **sin analizar**: en `obligatorio.asm`, `reiniciarMemoria` carga `cx=4096` y avanza `di` de a 2 (8192 bytes), mientras el comentario de la línea 49 dice 4096 bytes.


---

## 7. Incorporación documental del marco didáctico v4 — 25/11/2026

### Decisión y alcance

- Se prepara [MARCO_DIDACTICO_V4.md](MARCO_DIDACTICO_V4.md) como referencia pedagógica permanente, con fundamentos, plantilla, rúbrica, criterios de aceptación y flujo de auditoría. Aplicación inicial: módulo 01, Sistemas de Numeración.
- Los documentos de integración preparados son `CLAUDE.md`, `README.md`, `Proyecto/CONTEXTO_DEL_PROYECTO.md`, `Proyecto/PLAN_DE_ESTUDIO.md`, este archivo y el nuevo marco. El contenido técnico del glosario se conserva.
- Se mantienen las convenciones editoriales v3 compatibles, las tres partes teórico-prácticas, la separación de soluciones, la prohibición de inventar consignas o datos y la protección de fuentes originales. La práctica guiada utiliza ejercicios reales y ayudas identificadas.
- Se mantienen los roles de Opus, Sonnet y Haiku, las instrucciones de delegación en inglés y los entregables en español rioplatense. No se modifica la configuración de agentes.
- Se mantiene el examen del 15/12/2026 como objetivo registrado. El plan incorpora recuperación activa, práctica espaciada y simulacros como propuesta de estudio, sin certificar condiciones del examen no contrastadas.

### Estado real y pendientes

| Elemento | Estado |
|---|---|
| Marco didáctico y documentos transversales | Versiones de integración preparadas para incorporar al repositorio local. |
| Módulo 01 | **Piloto v4 implementado y auditado (26/11/2026)**, en revisión del usuario. Ver §8. |
| Módulo 00 | Conservar su estado real; sin migración v4 en esta tarea. |
| Módulos 02–15 | Pendientes de revisión según §6; no migrar en bloque. |
| README de `Material_Estudio_Personalizado/` | No facilitado en esta revisión; comprobar y armonizar localmente cuando proceda. |
| Scripts de verificación | Establecer ubicación permanente y recuperar los existentes si están disponibles; no se ejecutaron comprobaciones matemáticas de módulos en esta integración. |

**No confundir preparación documental con ejecución:** esta revisión de los Markdown compartidos no modifica el repositorio local o remoto, no acredita una migración de módulos ni comprueba los PDF, las transcripciones, el código o las soluciones originales. Claude Code debe confirmar el estado real, ejecutar el piloto y registrar los resultados antes de marcarlo completo. Los puntos de auditoría del marco son cuestiones a comprobar, no correcciones ya efectuadas.

---

## 8. Piloto v4 del módulo 01 — 26/11/2026

- `01_Sistemas_de_Numeracion.md` reescrito en v4 (estado "piloto v4 — en revisión del usuario"). Rúbrica: 68 → 93/100. Detalle en `Proyecto/Verificaciones/01_Sistemas_de_Numeracion/auditoria_final.md`.
- Verificación: `verif_01_v4.py` (354 OK, 0 discrepancias) y `check_md_01.py` (0 fallas), con sus salidas, en la misma carpeta.
- Fuente nueva: Examen diciembre 2023, Pregunta 1 a) (`solExAC202312-2.pdf`, pág. 1): suma binaria sin signo de 16 bits, con solución oficial. El ítem b) (complemento a 2) va al módulo 03.
- El objetivo 3 (aritmética en base b) queda **parcial**: no hay ejercicios reales de resta, multiplicación ni división directas en base 2.
- Para el módulo 03: errata de `Notas 03 v5` pág. 9 (74 = 01001010, 99 = 01100011) y Mano 3-15.
- **PDF "libro"** (pedido de Iván: sin las anotaciones del `.md`, con ilustraciones, colores y buen uso del espacio): se genera desde el `.md` con `Herramientas/pdf/md_a_html.py` + `plantilla_libro.css` + `ilustraciones.py` (SVG calculados). Ver `Herramientas/pdf/COMPONENTES.md`. El PDF no se versiona; sí el HTML de `PDF/fuentes/`.
- No se migraron 00 ni 02–15: esperan la revisión del piloto.
- **Edición de estudio (26/11/2026):** Iván encontró demasiado denso el PDF libro y eligió reemplazarlo por dos PDF: "Aprender" (41 págs., teoría por concepto: idea clave → ejemplo ilustrado → Probá vos → control; fuentes como notas al final de cada capítulo) y "Practicar" (23 págs., práctica guiada, autoevaluación, ejercicios, simulacro y soluciones). Fuentes en `PDF/ediciones/01_Sistemas_de_Numeracion/`; plan, control y auditoría en `Proyecto/Verificaciones/01_Sistemas_de_Numeracion/` (`plan_edicion_estudio.md`, `check_ediciones_01.py`, `auditoria_edicion_estudio.md`). Pendiente: que Iván la revise antes de usar el formato en otros módulos.
- **Ajustes de formato de la edición de estudio (26/11/2026, pedidos de Iván):** letra más grande y sin renglones; tablas de verdad en lugar de texto plano; saltos de línea y listas; hipervínculos en índices y referencias; letras de los libros traducidas. Las reglas están en `Proyecto/Verificaciones/01_Sistemas_de_Numeracion/plan_edicion_estudio.md`, sec. 6, y valen para los demás módulos.

## Muestra en Typst (26/11/2026)
Prueba de motor alternativo pedida por Iván: `Herramientas/pdf/md_a_typst.py` + `compilar_typst.py` convierten el capítulo 1 de Aprender (hasta "Por qué las computadoras son binarias") a Typst; resultado en `PDF/prueba_typst/muestra.pdf` (4 págs.). Notas al pie reales, ilustración SVG calculada, cajas por tipo, tablas. La fuente variable no sirve en Typst: se generaron instancias estáticas en `tipografias/estaticas/`. El diagrama Mermaid de la muestra está dibujado a mano en la plantilla (Typst no lo renderiza). El HTML sigue siendo el motor vigente hasta que Iván decida.

## Edición de estudio del módulo 02 (26/11/2026)
Por pedido de Iván ("seguimos con html, genera la 02") se hizo la edición Aprender/Practicar del módulo 02 con el mismo formato que el 01: `PDF/ediciones/02_Codigos_y_errores/`, HTML en `PDF/fuentes/`, PDF en `PDF/`. Verificaciones en `Proyecto/Verificaciones/02_Codigos_y_errores/` (`verif_02.py` 50 OK, `check_ediciones_02.py` 127 OK). El `.md` v2 del módulo no se migró; ASCII/UTF-8 quedan para el 03. El motor de impresión sigue siendo HTML + Chrome: la muestra en Typst (`PDF/prueba_typst/`) no gustó.

## Edición de estudio del módulo 03 (26/11/2026)
Por pedido de Iván ("queria el 03 en realidad") se hizo la edición Aprender/Practicar del módulo 03 con el mismo formato que 01 y 02: `PDF/ediciones/03_Representacion_interna_de_datos/`, HTML en `PDF/fuentes/`, PDF en `PDF/` (Aprender 55 págs., Practicar 48). Plan fijado en `Proyecto/Verificaciones/03_Representacion_interna_de_datos/plan_edicion_03.md` (19 ítems de parciales y exámenes elegidos). Verificaciones: `verif_03.py` (141 OK, incluye compilar con gcc los programas C oficiales y propios), `soluciones_c_03.c` (soluciones propias probadas del Práctico 2 Ej. 2–9 y Taller 2 Ej. 2), `check_ediciones_03.py` (497 OK: citas, notas, números y tiras binarias con respaldo). Convención: mantisa cortada, como el docente en OpenFING P1 Ej. 10. Erratas registradas: Notas págs. 3 (Tabla 1 ASCII, columna 7), 9/12, 13 y 17; soluciones oficiales del Parcial 2020 P1, Parcial 2024 Ej. 1 (no compila y las banderas fallan), Parcial 2026 P1 y Examen feb. 2026 P2. El `.md` v2 del módulo 03 no se migró.

## Edición de estudio del módulo 04 (26/11/2026)
Iván aprobó el capítulo de muestra (Karnaugh) y se hizo la edición Aprender (51 págs.) y Practicar (50) del módulo 04, Álgebra de Boole, con el formato de 01–03: `PDF/ediciones/04_Algebra_de_Boole/`, HTML en `PDF/fuentes/`, PDF en `PDF/`. Novedades de herramientas: el complemento se escribe `a'` en el `.md` y se imprime con barra (front matter `barras: "si"`); los mapas de Karnaugh se dibujan con `<!-- ilustracion: karnaugh … -->`, que valida cada grupo. Verificaciones en `Proyecto/Verificaciones/04_Algebra_de_Boole/` (`boole.py`, `verif_04.py` 129 OK, `verif_04_items.py` 35 OK, `check_ediciones_04.py` 608 OK, `auditoria_edicion_estudio.md`, `consumo_tokens.md`). Erratas registradas: Examen jul. 2025 P3, Examen feb. 2024 P2, Parcial 2011 P2. Taller 3 A Ej. 1 es `x + z'`. El `.md` v2 del módulo 04 no se migró.


## 9. Redefinición de la colección documental — V5 (28/11/2026)

Se establece una nueva arquitectura documental para preparar el examen del 15/12/2026. La unidad de producción deja de ser el módulo pedagógico anterior 00–15 y pasa a ser cada Nota de Teórico oficial. Cada nota se convierte en un único documento integral, autosuficiente y verificable.

- **Estándar vigente:** [MARCO_DIDACTICO_V5.md](MARCO_DIDACTICO_V5.md).
- **Segmentación canónica:** [SEGMENTACION_DOCUMENTOS_V5.md](SEGMENTACION_DOCUMENTOS_V5.md).
- **Diagnóstico de material previo:** [AUDITORIA_RETROSPECTIVA_00_10.md](AUDITORIA_RETROSPECTIVA_00_10.md), limitado a las ediciones antiguas 00–10; no certifica la colección completa.
- **Colección vigente:** 20 documentos: notas 01–16, 18 y 19; y documentos curriculares especiales X86 (Arquitectura Intel 8086) y SUP (Superescalares). El documento 00 de introducción queda fuera de producción. No existe una Nota 17 identificada y no debe inventarse.
- **Formato de entrega:** un documento integral por tema, con fuente editable canónica y un PDF. No se generan tres PDF separados Aprender/Construir/Practicar; teoría, procedimientos, práctica y soluciones se integran en el mismo documento.
- **Fuentes:** Notas de Teórico como columna vertebral, con objetivos y programa 2026, aportes docentes/OpenFING de años y modalidades pertinentes, libros, prácticos, talleres, parciales y exámenes, con trazabilidad exacta.
- **Antecedentes:** la carpeta Material_Estudio_Personalizado conserva los 16 módulos y ediciones anteriores. Se utilizan como cantera de contenido y diagnóstico, no como segmentación canónica ni autoridad por sí solos. No se eliminan ni sobrescriben en esta actualización.
- **Piloto V5 vigente:** el documento 01 (Sistemas de Numeración) sustituye al documento 10 como piloto metodológico único. Es el primer documento que se producirá y, una vez aprobado, será la versión definitiva del documento 01; no es una muestra descartable. No iniciar los otros 19 documentos hasta que supere las puertas de aceptación del Marco Didáctico V5. El documento 10 se producirá en su orden ordinario.
- **Estado de publicación:** los tres documentos V5 y las referencias de navegación se incorporan al repositorio. La producción de los 20 documentos de estudio todavía no está completada; no declarar autosuficiencia de la colección hasta terminar y auditar cada documento.
- **Ubicación canónica:** `Material_Estudio_V5/`, separada de la colección histórica. El Markdown inicial del documento 01 está publicado en `Material_Estudio_V5/01_Sistemas_de_Numeracion/`; commit `879f7d196a206b16589e31901c26cec617441b61`.

### Aprobación editorial del piloto 01 (28/11/2026)

El usuario aprobó expresamente la edición `01_Sistemas_de_Numeracion_V5_Libro.pdf` (23 páginas A4), después de corregir la portada, contraste, ilustraciones, tablas y presentación de aportes docentes y bibliográficos. La edición Libro constituye la referencia visual para el resto de V5; se conservan los requisitos de §7.1 del Marco Didáctico V5. SHA-256 del PDF aprobado: `eba6097c2f1d80aa07bb7270f084940db9a11c0a406b3b85cd836060c7990408`. Paquete editable `01_Sistemas_de_Numeracion_V5_Libro_Fuentes.zip`, SHA-256 `b5a1e2e4f2c9e174d1ffc0f85d37cd3031b8d7fc226f7b90c0657b12aae7fc40`.

**Estado:** diseño editorial aprobado por el usuario; auditoría académica y técnica integral aún pendiente. La edición revisada del Markdown, los activos vectoriales, el generador Libro y el PDF todavía requieren publicación y lectura de vuelta en GitHub. No confundir esta aprobación editorial con la aprobación completa del piloto ni iniciar los otros documentos sin superar las puertas restantes.



## 10. Paso a V6: material abreviado (06/12/2026)

Iván decidió abreviar el material porque no llega a estudiar 20 documentos V5 antes del examen del 15/12, y pidió además versión EPUB. Se ponderaron los temas con las letras de los 6 exámenes más recientes (dic-2024 a jul-2026: 12 problemas y 24 preguntas) y el índice por temas 2020–jul. 2024. Aprobó la división en 8 documentos de [MARCO_V6.md](MARCO_V6.md): 1 E/S e interrupciones, 2 8086, 3 ROM/RAM, 4 caché, 5 combinatorios, 6 secuenciales, 7 datos, 8 teoría corta. Destino `Material_Estudio_V6/`. El piloto 01 V5 queda sin cerrar (su PDF Libro aprobado el 28/11 y el generador no estaban en el repo ni los tenía Iván).

### Documento V6 01 — E/S e interrupciones (06/12/2026)

`Material_Estudio_V6/01_ES_e_Interrupciones/` (25 págs. PDF + EPUB). Ejercicios resueltos: examen feb. 2026 P1 (C y 8086), jul. 2026 P1 (expendedora) y jul. 2025 P2 (balanza). Las tres soluciones oficiales tienen erratas, registradas en el documento: `db 0 dup(16)`; puertos `CAJA`/`CILINDRO` inexistentes, `=` por `==`, estado `INICIAL` sin definir; cálculo del peso y precedencia de `<<` en la balanza. Verificación: `Proyecto/Verificaciones/V6_01_ES_Interrupciones/verif_01.c` (gcc, simulación de eventos, todo OK). Pendiente: ejecutar el 8086 en un simulador; ArquiSim usa otro dialecto.

## 07/12/2026 · Libro: capítulo 16 completo

- Capítulo 16 (Interrupciones): Nota 16 completa con figuras, aportes de Teórico 2014/2022 y Práctico 2020, recuadros de Stallings, Mano y CS:APP, interrupciones en el 8086, método, 3 problemas y 3 preguntas de examen resueltos, tabla "Del catálogo" (59 ítems, orden cronológico) generada con `Herramientas/libro/armar_16.py` desde `Proyecto/Catalogo/catalogo.tsv`.
- Generador ReportLab: KeepTogether aplanado dentro de recuadros; títulos de nivel ≥ 2 pegados al bloque siguiente (sin títulos huérfanos).
## 11. Guía 8086 · C · ROM (12/12/2026)

Pedido de Iván fuera de la secuencia del libro: una guía PDF visual sobre 8086 (banderas, registros, segmentación, stack, todas las instrucciones de la cartilla con ejemplo, parte especial de interrupciones), el C de los problemas (ROM, interrupciones, 8086) y ROM (decodificador, multiplexor, demultiplexor, triestado, sumador, organización, bancos, `CS`/`OE`, carga en C). Iván dio 10 preguntas guía y pidió que **no** se respondan: la guía tiene que dar lo necesario para contestarlas; una tabla al inicio indica dónde está cada tema.

Ubicación: `Material_Estudio_Guias/8086_C_ROM/` (fuentes `parte*.md`, figuras SVG generadas por `figuras.py`, `construir.sh` con el CSS de `Herramientas/v6`, PDF de 50 págs. y EPUB). Verificación en `verificacion/`: ejemplos de instrucciones, recursión (consumo 8(n+1)) y rutina de timer ejecutados con NASM + Unicorn; C de ROM compilado con gcc. Keystone en modo 16 bits agrega prefijos 0x66 a `CALL`/`RET`: no usarlo para código con llamadas. Erratas señaladas: E2507 (caso 3 sin máscara; "64K x 64") y E2512 (`1 << 32` en `int`). Convención: struct sin relleno (Notas 8086, parte 2).

## 12. Banco de preguntas teóricas de exámenes (12/12/2026)

Iván pidió un PDF con preguntas teóricas reales de los exámenes, ordenadas por tema y con la respuesta correcta abajo. Resultado: [`Material_Estudio_Preguntas/`](../Material_Estudio_Preguntas/), 116 preguntas de 42 exámenes (dic. 2011 a jul. 2026) en 10 temas, PDF de 42 páginas generado con ReportLab (`Herramientas/preguntas/construir.sh`).

- **Criterio:** solo las secciones "Pregunta" de los exámenes (no parciales ni problemas). Entran las teóricas y las de interpretación conceptual (campos de caché, dirección física 8086); quedan afuera Karnaugh, conversiones y sumas, construcción de circuitos/ROM, código assembler, structs y MIC-1/MAL. Los exámenes de feb./mar./jul. 2021, el simulacro 2021 y el del 19/02/2014 no tienen preguntas. Ningún examen preguntó superescalares.
- **Respuestas:** la solución oficial redactada en limpio. Erratas registradas en el texto: 07/2014 P2 (contraejemplo de distancia 4, no 3), 03/2015 P4 (refresco por columna; la Nota 09 dice por fila), 02/2022 P1 (dirección 0xA646FF por 0xA646FE), 12/2022 P3 ("tag 12 bits"), 12/2024 P4 ("256 bytes por línea", son 64), 07/2025 P3 (OR termina en a·b), 07/2026 P3 (bits 31–0 con dirección de 31 bits), 07/2018 P2 ("ZZ registros"). La tabla JK/T de 12/2018 P2 se escribió desde la Nota 07 porque la oficial es una figura.
- **Fuente editable:** `Material_Estudio_Preguntas/fuentes/temas/T01–T10.md` (una entrada `### Examen … · Pregunta N` por pregunta) e `intro.md`.

## 13. Problemas de los últimos 3 exámenes, resueltos (12/12/2026)

- Pedido de Iván: solución completa, paso a paso, de los problemas de los últimos 3 exámenes (15/12/2025, 11/02/2026, 23/07/2026; 6 problemas).
- Salida: `Material_Estudio_Problemas/Problemas_Ultimos_3_Examenes_Resueltos.pdf` (26 págs.), fuente en `fuentes/parte0–4.md`, generador `Herramientas/soluciones/armar_pdf.py` (ReportLab, reusa `Herramientas/preguntas/armar_pdf.py`).
- Verificación en `Proyecto/Verificaciones/Problemas_ultimos_3_examenes/` (gcc + NASM + Unicorn).
- Erratas de soluciones oficiales registradas en el documento: 12/2025 P1 (`1 << 32`, tiras con signo); 12/2025 P2 (varias, ver doc.); 02/2026 P1 (`0 dup(16)`, coma de más, `interupt`); 07/2026 P1 (ver doc.); **07/2026 P2 b) no funciona** (JNE invertido, BP usado como índice). 02/2026 P2 oficial es correcta.


## 11. V7: estructura por capítulo (06/12/2026)

Iván pidió que cada capítulo tenga carpeta propia, un Markdown cuya primera versión sea la conversión de las Notas oficiales y recursos separados. Se prepararon 20 carpetas con manifiestos de fuentes (23 PDF, cuatro para X86), un conversor preliminar y la adaptación del generador. La conversión real, el cotejo y el enriquecimiento siguen pendientes: no se descargaron los PDF del repositorio privado al entorno de ejecución. No se activó GitHub Actions. No se alteraron los PDF originales ni los materiales V4–V6.


### Conversión automática ejecutada y auditada (06/12/2026)

- Ejecución inicial: [47686897857](https://github.com/ivan1arriola/ArquiCompTeorico/actions/runs/47686897857), commit a5af91f3. Se detectaron falsos positivos graves de tablas, especialmente en las diapositivas de Superescalares.
- Segunda extracción corregida: [47687130732](https://github.com/ivan1arriola/ArquiCompTeorico/actions/runs/47687130732), commit a9e5438432d7bc97dfc8023893c368e7a6daa3f4. 20 capítulos, 23 PDF, 516 páginas, 130 tablas candidatas, 955 recortes candidatos, 282 alertas de heurística. Se conserva texto bruto y una referencia visual de cada página. El informe `Material_Estudio_Libro/auditoria_extraccion.json` acredita integridad de las fuentes y presencia de recursos; no acredita fidelidad semántica, fórmulas, tablas ni clasificación visual.
- La base se publicó en el PR #4, no en main. Pendiente: cotejar 516 páginas, eliminar duplicaciones, corregir símbolos y formato, clasificar diagramas/circuitos/máquinas de estado y reconstruir tablas genuinas. Aún no se ha iniciado el enriquecimiento ni se han generado PDF/EPUB definitivos.


### Nota 16 — primera revisión y enriquecimiento (06/12/2026)

Se inspeccionaron visualmente las 15 páginas de la Nota 16, recuperando 25 encabezados y los cuatro gráficos. La comparación normalizada con la extracción anterior fue 15/15, excluyendo encabezados/pies, marcas de maquetación y etiquetas fragmentadas de figuras. Se clasificó el circuito y se reconstruyeron los tres diagramas como SVG, preservando recortes y referencias originales. Base editorial en c20843b08d5b3793405e0d8dadc3acb6547b5720. Se añadió un primer enriquecimiento separado, con método de examen, aportes OpenFING, 8086 y ejercicio del receptor de mensajes recuperado de V6; se corrigió la explicación de la cuantización del timer y el comentario de DUP. Pendientes: cotejo textual carácter por carácter, letra original del ejercicio, ejecución ASM, catálogo completo, bibliografía adicional y compilación. No se declara terminado.


### Nota 15 — revisión y aportes iniciales (06/12/2026)

Se inspeccionaron 20 páginas y se identificaron los 18 recursos gráficos; comparación normalizada 20/20 con la extracción anterior. Se recuperaron 8 encabezados, se reconstruyó el bus en SVG y se reclasificaron seis diagramas antes guardados como ilustraciones. Base editorial 0e13d56d3a98df419b0bb2d68a07c7bbf63c52d0. En un commit separado se añadieron cuatro tablas CSV/Markdown, ejercicios de máscaras (8.388.608 combinaciones comprobadas en JS), DMA y referencia al segundo parcial de 2025. La solución DMA completa, cotejo de letra, bibliografía, revisión textual exhaustiva y compilación siguen pendientes. No se declara terminado.


### Intel 8086 — fuente 4 (06/12/2026)

Revisión de 37 diapositivas de Interrupciones y DMA, con imágenes completas y recuperación de texto/código gráfico seleccionado. Base editorial afcb4397b05d15d939568339cf2b3a4d129c350b. Erratas RESET (verificadas con Intel), OUT y LED; tabla de instrucciones, IVT, diagrama de estados, ASM y prueba reproducible de modelo LED. Comprobación JS de 360 tics y 256 vectores. Quedan 189 páginas de fuentes 1–3 por inspeccionar, cotejo exhaustivo, recortes, emulación, evaluaciones y compilación. No se declara terminado.

## 14. Notas de jerarquía de memoria (13/12/2026)

- Pedido de Iván: notas del tema que menos sabe, jerarquía de memoria, "pasadas en las clases presenciales y con aportes de las notas y la bibliografía", **solo PDF (sin EPUB)**, usando las preguntas teóricas de exámenes para fijar lo que sí o sí tiene que estar.
- Salida: `Material_Estudio_Guias/Jerarquia_de_Memoria/Notas_Jerarquia_de_Memoria.pdf` (43 págs.). Fuente `parte1–3.md`, figuras `figuras.py` (10 SVG), build `construir.sh` (pandoc + `Herramientas/v6`, como la guía 8086 · C · ROM, sin EPUB).
- Clases usadas: Teórico 2022 clase 20 y Teórico 2014 clase 24 (OpenFING; no hay transcripciones de clases 2026 de este tema en el repo ni en Drive). Libros: Stallings cap. 4, Mano cap. 12, CS:APP cap. 6 (H&P no).
- Tabla inicial "lo que sí o sí": las 28 preguntas de caché del Banco (T10) más Parcial 2021 P2, 2022 P1, 2024 P3 y 2026 P3, con la sección que las cubre.
- Verificación: `verificacion/verificar.py`, simulador de caché propio (directa / N vías / TA, LRU y FIFO, write-allocate), 66 comprobaciones OK.
- Discrepancias registradas en el documento: la clase 2022 dice "pone en 1 el dirty bit" al invalidar por snooping (se adopta invalidar = bit de válido en 0, como la Nota y la clase 2014); registros ≈10 ns y L3 fuera del chip (clase 2022) frente a la Nota; Práctico 11 Ej. 5 con enteros de 4 B en OpenFING 2020 (7/8) y de 16 bits en la letra 2026 (15/16).

## Banco de preguntas y problemas v2 (14/12/2026)

- Pedido de Iván: versión mejorada del banco de preguntas con una segunda parte de problemas (ejercicios largos), separando desde diciembre de 2024 y anteriores, con respuestas oficiales o propias. Criterio de Iván: **pregunta teórica = toda pregunta que no sea un ejercicio largo del final**, incluidas las prácticas cortas. Regla de aprobación: 2 de 4 preguntas + 1 de 2 problemas completo.
- Hecho: `Material_Estudio_Banco/` (383 págs., 170 preguntas, 97 problemas, 46 exámenes; simulacro 2021 excluido). Texto y figuras de la solución oficial extraídos automáticamente con PyMuPDF (`Herramientas/banco2/`); las 116 preguntas del banco v1 usan la respuesta redactada en limpio. Erratas de los problemas recientes en `fuentes/propias.md` (tomadas de `Material_Estudio_Problemas/`), más 12/2024 P2 (el texto dice ROM 64x4, la figura usa 64x8 como 128x4).
- Clasificación: 202102 (en línea) ejercicios 1 y 3 como preguntas, el resto como problemas. Ningún problema secuencial desde dic/2024 (son ROM + 8086).

## 28/12/2026 · Notas de Teórico en un solo PDF (reemplaza al libro con aportes)

- Iván abortó el libro único con aportes y pidió reunir las Notas del curso, en el orden del temario, en un solo PDF editable después; la primera versión, copia fiel palabra por palabra e imagen por imagen.
- Hecho en `Material_Estudio_Notas/` (README): 23 Notas → Markdown con `Herramientas/notas/convertir.py` (usa `Herramientas/libro/nota_md.py`, PyMuPDF), PDF con `Herramientas/libro/md_a_pdf.py` (ReportLab). Cotejo letra por letra en `verificaciones/cotejo.md`.
