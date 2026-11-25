# Proyecto: Arquitectura de Computadoras (FING — UdelaR)

Espacio local autónomo y memoria persistente del proyecto de estudio de **Arquitectura de Computadoras** (Instituto de Computación, Facultad de Ingeniería, Universidad de la República, Uruguay), desarrollado por **Iván Arriola**.

> [!IMPORTANT]
> **Objetivo vigente:** examen del curso — **15/12/2026**, según la memoria de trabajo. El segundo parcial del 25/11/2026 es un hito histórico.
> Ver [`Proyecto/MEMORIA_DE_TRABAJO.md`](Proyecto/MEMORIA_DE_TRABAJO.md) y [`Proyecto/PLAN_DE_ESTUDIO.md`](Proyecto/PLAN_DE_ESTUDIO.md).

---

## Cómo continuar en cualquier sesión futura

1. Leer [`CLAUDE.md`](CLAUDE.md), [`Proyecto/CONTEXTO_DEL_PROYECTO.md`](Proyecto/CONTEXTO_DEL_PROYECTO.md) y [`Proyecto/MARCO_DIDACTICO_V4.md`](Proyecto/MARCO_DIDACTICO_V4.md): reglas operativas, convenciones editoriales, rigor y marco pedagógico del piloto v4.
2. Leer [`Proyecto/MEMORIA_DE_TRABAJO.md`](Proyecto/MEMORIA_DE_TRABAJO.md) para conocer el estado actual del proyecto, correcciones ya aplicadas y decisiones tomadas.
3. Usar [`Material_Curso/`](Material_Curso/) para consultar el material oficial del curso organizado en `Temario/00..15/` (con enlaces directos a OpenFING y bibliografía), `OpenFING/`, `Bibliografia/`, `Pruebas_anteriores/` y `Material_Complementario_No_Oficial/`.
4. Usar [`Material_Estudio_Personalizado/`](Material_Estudio_Personalizado/) para estudiar y maquetar la información de los **16 módulos del curso existentes, con estados de revisión diferentes** (`00`–`15`, en correspondencia **1 a 1** con [`Material_Curso/Temario/`](Material_Curso/Temario/)); verificar estilo y estado real de cada archivo en la memoria de trabajo. El piloto 01 se migrará a v4 antes de extender el estándar.
5. Conectar los conceptos de arquitectura (8086, segmentos, pila, recursión, `IN`/`OUT`) con el caso de estudio propio en [`Laboratorio1/Documentacion/`](Laboratorio1/Documentacion/) y el código fuente en [`Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/`](Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/).

---

## Estructura del repositorio

| Ruta | Contenido |
|---|---|
| [`README.md`](README.md) | Punto de entrada y mapa general del repositorio. |
| [`Material_Curso/`](Material_Curso/) | Biblioteca completa (`469` archivos): `Temario/` (`00`–`15`), `General/`, `OpenFING/` (`61` sesiones en `.md`, `.jsonl` y `.vtt`), `Bibliografia/` (`3` libros + [`README_bibliografia.md`](Material_Curso/Bibliografia/README_bibliografia.md)), `Pruebas_anteriores/`, `Material_Curso_Anterior/`, `Prácticos 2023-20261125/` y `Material_Complementario_No_Oficial/` (`Guia_Segundo_Parcial_2026/`, `Resumenes_Estudiantes/`, `Practicos_Resueltos_Estudiantes/`). |
| [`Material_Estudio_Personalizado/`](Material_Estudio_Personalizado/) | Biblioteca maestra de **16 módulos** (`00`–`15`, 1 a 1 con `Temario/`) en Markdown (estilos y estados según la revisión efectiva de cada módulo): son la maqueta de la información, base del documento de estudio en PDF o EPUB y no se compilan + [`Material_Estudio_Personalizado/README.md`](Material_Estudio_Personalizado/README.md). |
| [`Laboratorio1/Documentacion/`](Laboratorio1/Documentacion/) | Análisis histórico, arquitectura, casos de prueba, errores y conceptos de 8086 sobre los 24 commits de MOAB. |
| [`Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/`](Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/) | Clon Git intacto (solo lectura) del repositorio original de MOAB. |
| [`Proyecto/`](Proyecto/) | Documentación transversal del proyecto: [`CONTEXTO_DEL_PROYECTO.md`](Proyecto/CONTEXTO_DEL_PROYECTO.md), [`MEMORIA_DE_TRABAJO.md`](Proyecto/MEMORIA_DE_TRABAJO.md), [`PLAN_DE_ESTUDIO.md`](Proyecto/PLAN_DE_ESTUDIO.md) y [`GLOSARIO.md`](Proyecto/GLOSARIO.md) y [`MARCO_DIDACTICO_V4.md`](Proyecto/MARCO_DIDACTICO_V4.md). |


## Estado de la evolución didáctica

El marco v4 integra transposición didáctica, aprendizaje significativo, carga cognitiva, aprendizaje multimedia, Merrill, 4C/ID, alineamiento constructivo, Bloom, andamiaje y recuperación activa. Conserva la estructura de tres partes, los ejercicios de fuentes reales y las soluciones separadas. La integración documental está preparada; la migración y auditoría del módulo piloto 01 deben ejecutarse y revisarse antes de extenderla a otros módulos.

Las guías de `Guia_Segundo_Parcial_2026/` se mantienen solo como referencia de formato: no son fuentes válidas de contenido. Consultar [`Proyecto/MEMORIA_DE_TRABAJO.md`](Proyecto/MEMORIA_DE_TRABAJO.md) para conocer el estado real y las correcciones pendientes.
