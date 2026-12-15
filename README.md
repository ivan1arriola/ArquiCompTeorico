# Proyecto: Arquitectura de Computadoras (FING — UdelaR)

Espacio local autónomo y memoria persistente del proyecto de estudio de **Arquitectura de Computadoras** (Instituto de Computación, Facultad de Ingeniería, Universidad de la República, Uruguay), desarrollado por **Iván Arriola**.

> [!IMPORTANT]
> **Objetivo vigente:** examen del curso — **15/12/2026**, según la memoria de trabajo. El segundo parcial del 25/11/2026 es un hito histórico.
> Ver [`Proyecto/MEMORIA_DE_TRABAJO.md`](Proyecto/MEMORIA_DE_TRABAJO.md) y [`Proyecto/PLAN_DE_ESTUDIO.md`](Proyecto/PLAN_DE_ESTUDIO.md).

---

## Cómo continuar en cualquier sesión futura

1. Leer [`CLAUDE.md`](CLAUDE.md), [`Proyecto/MARCO_V6.md`](Proyecto/MARCO_V6.md) (estándar vigente: 8 documentos abreviados, PDF y EPUB) y [`Proyecto/CONTEXTO_DEL_PROYECTO.md`](Proyecto/CONTEXTO_DEL_PROYECTO.md).
2. Leer [`Proyecto/MEMORIA_DE_TRABAJO.md`](Proyecto/MEMORIA_DE_TRABAJO.md) para conocer el estado actual del proyecto, correcciones ya aplicadas y decisiones tomadas.
3. Usar [`Material_Curso/`](Material_Curso/) para consultar el material oficial del curso organizado en `Temario/00..15/` (con enlaces directos a OpenFING y bibliografía), `OpenFING/`, `Bibliografia/`, `Pruebas_anteriores/` y `Material_Complementario_No_Oficial/`.
4. Estudiar con [`Material_Estudio_V6/`](Material_Estudio_V6/). Para las preguntas del examen: [`Material_Estudio_Preguntas/`](Material_Estudio_Preguntas/) (banco de preguntas teóricas de exámenes con respuesta). Para los problemas: [`Material_Estudio_Problemas/`](Material_Estudio_Problemas/) (los 6 problemas de los últimos 3 exámenes, resueltos paso a paso). [`Material_Estudio_Personalizado/`](Material_Estudio_Personalizado/), las ediciones de `PDF/` y `Material_Estudio_V5/` son antecedentes.
5. Conectar los conceptos de arquitectura (8086, segmentos, pila, recursión, `IN`/`OUT`) con el caso de estudio propio en [`Laboratorio1/Documentacion/`](Laboratorio1/Documentacion/) y el código fuente en [`Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/`](Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/).

---

## Estructura del repositorio

| Ruta | Contenido |
|---|---|
| [`README.md`](README.md) | Punto de entrada y mapa general del repositorio. |
| [`Material_Curso/`](Material_Curso/) | Biblioteca completa (`469` archivos): `Temario/` (`00`–`15`), `General/`, `OpenFING/` (`61` sesiones en `.md`, `.jsonl` y `.vtt`), `Bibliografia/` (`3` libros + [`README_bibliografia.md`](Material_Curso/Bibliografia/README_bibliografia.md)), `Pruebas_anteriores/`, `Material_Curso_Anterior/`, `Prácticos 2023-20261125/` y `Material_Complementario_No_Oficial/` (`Guia_Segundo_Parcial_2026/`, `Resumenes_Estudiantes/`, `Practicos_Resueltos_Estudiantes/`). |
| [`Material_Estudio_Personalizado/`](Material_Estudio_Personalizado/) | Colección histórica de 16 módulos (`00`–`15`), conservada como antecedente y cantera de contenido; ya no determina la segmentación canónica V5. Ver [`Material_Estudio_Personalizado/README.md`](Material_Estudio_Personalizado/README.md). |
| [`Laboratorio1/Documentacion/`](Laboratorio1/Documentacion/) | Análisis histórico, arquitectura, casos de prueba, errores y conceptos de 8086 sobre los 24 commits de MOAB. |
| [`Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/`](Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/) | Clon Git intacto (solo lectura) del repositorio original de MOAB. |
| [`Proyecto/`](Proyecto/) | Documentación transversal: [`CONTEXTO_DEL_PROYECTO.md`](Proyecto/CONTEXTO_DEL_PROYECTO.md), [`MEMORIA_DE_TRABAJO.md`](Proyecto/MEMORIA_DE_TRABAJO.md), [`PLAN_DE_ESTUDIO.md`](Proyecto/PLAN_DE_ESTUDIO.md), [`GLOSARIO.md`](Proyecto/GLOSARIO.md), [`MARCO_DIDACTICO_V5.md`](Proyecto/MARCO_DIDACTICO_V5.md), [`SEGMENTACION_DOCUMENTOS_V5.md`](Proyecto/SEGMENTACION_DOCUMENTOS_V5.md) y [`AUDITORIA_RETROSPECTIVA_00_10.md`](Proyecto/AUDITORIA_RETROSPECTIVA_00_10.md). |


## Estado de la evolución didáctica

El estándar vigente es **V6** (06/12/2026, [`Proyecto/MARCO_V6.md`](Proyecto/MARCO_V6.md)): por falta de tiempo antes del examen, el material se abrevia a **8 documentos** ordenados por su peso en los exámenes (E/S e interrupciones, 8086, memorias ROM/RAM, caché, combinatorios, secuenciales, datos y teoría corta), cada uno con PDF y EPUB generados de una misma fuente Markdown. V5 (20 documentos integrales, uno por Nota de Teórico) y V4 quedan como antecedentes.

Las guías de `Guia_Segundo_Parcial_2026/` se mantienen solo como referencia de formato: no son fuentes válidas de contenido. Consultar [`Proyecto/MEMORIA_DE_TRABAJO.md`](Proyecto/MEMORIA_DE_TRABAJO.md) para conocer el estado real y las correcciones pendientes.


## Sitio web interactivo

El sitio estático integra el libro V7, las preguntas teóricas, los problemas resueltos y un simulador de interrupciones. Su arquitectura, construcción y publicación se documentan en [sitio/README.md](sitio/README.md). La publicación pública en GitHub Pages se activa al integrar el PR #4 (libro V7) y el PR del sitio.
