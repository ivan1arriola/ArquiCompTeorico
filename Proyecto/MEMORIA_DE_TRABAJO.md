# Memoria de Trabajo — Estado del Proyecto

> Consolidación persistente de `MEMORY.md`, `ivan-arqcomp-parcial.md` y las reorganizaciones realizadas entre el **24/11/2026** y el **25/11/2026**.

---

## 1. Hito actual: Segundo Parcial (25/11/2026)

- **Fecha y hora:** **Miércoles 25/11/2026, 13:00–16:00** (hora de Uruguay, UTC−3).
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

### Hallazgos ya absorbidos en `Material_Estudio_Personalizado/`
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
3. **Biblioteca completa en Markdown ([`../Material_Estudio_Personalizado/`](../Material_Estudio_Personalizado/)):** completados y verificados el 25/11/2026 los **16 módulos (`00`–`15`)** en correspondencia **1 a 1** con `Material_Curso/Temario/` en Estilo v2 (con [`README.md`](../Material_Estudio_Personalizado/README.md) actualizado), con diagramas Mermaid + ASCII, código comentado ≤ 95 columnas, ejercicios resueltos con origen exacto, siglas por sección + Anexo A, trazabilidad de fuentes en Anexo B y citas de clases siempre con su año (`(2014)` / `(2020)` / `(2022)`).
4. **Integración completa en [`../Material_Curso/`](../Material_Curso/) (Opción B):** incorporados los 3 libros en [`Bibliografia/`](../Material_Curso/Bibliografia/) (con mapeo por tema en [`README_bibliografia.md`](../Material_Curso/Bibliografia/README_bibliografia.md)), las **61 sesiones OpenFING** (`183` archivos), `Material_Complementario_No_Oficial/` (`Guia_Segundo_Parcial_2026/` con 8 PDFs, `Resumenes_Estudiantes/` con 7 PDFs y `Practicos_Resueltos_Estudiantes/` con `27` archivos nuevos únicos correspondientes a los Prácticos 0–11) y los 4 PDFs oficiales faltantes en `Temario/`, sin carpeta `00_Indices/` y con los 16 archivos `.md` de `Temario/` actualizados (`469` archivos totales).
5. **Reorganización integral del repositorio (25/11/2026):** eliminada la carpeta temporal `Datos/` (tras migrar su contenido) y `Arquitectura de Computadoras-material_no_oficial/` (tras deduplicar contra `Material_Curso/`), unificada la documentación del Lab 1 en [`../Laboratorio1/Documentacion/`](../Laboratorio1/Documentacion/), agrupados los documentos transversales en [`Proyecto/`](../Proyecto/), eliminados los obsoletos (`INVENTARIO_DE_FUENTES.md`, `MAPA_DE_TEMAS.md`, `AUDITORIA_GUIA_2DO_PARCIAL/`), y migradas todas las referencias de `Material_Estudio_Personalizado/` y guías del proyecto desde `Datos/...` hacia `Material_Curso/...`.

---

## 5. Información faltante / pendiente de recuperar

1. **Exportación de conversaciones originales de ChatGPT/Claude** (`Conversaciones/exportacion_chatgpt/`): aún no fue copiada al repositorio local.
2. **Scratchpad `v2/` de generación de los 8 PDFs** (`/mnt/project-files/guia-segundo-parcial/`, `NNxsrc.html`, `sNNx.py`, `bld.py`, `v2.css`, `kmin.py`, `revision_siglas.md`): solo están los 8 PDFs compilados finales en `Guia_Segundo_Parcial_2026/`.
3. **Prácticos resueltos por estudiantes (Prácticos 0–11, ediciones 2022–2023):** **resuelto e integrado** el 25/11/2026 en [`../Material_Curso/Material_Complementario_No_Oficial/Practicos_Resueltos_Estudiantes/`](../Material_Curso/Material_Complementario_No_Oficial/Practicos_Resueltos_Estudiantes/) (`12` PDFs resueltos + `7` `.cpp` de Práctico 2 + `8` letras históricas no duplicadas). *Nota:* conviene contrastar Práctico 11 resuelto contra las guías oficiales y el Práctico 11 (2025/2026).
4. **Transcripción de la Clase 21 (2022):** recuperada e integrada en [`2022_clase_21_superescalares.md`](../Material_Curso/OpenFING/Teorico_2022/2022_clase_21_superescalares.md) y [`../Material_Estudio_Personalizado/15_Superescalares.md`](../Material_Estudio_Personalizado/15_Superescalares.md).
