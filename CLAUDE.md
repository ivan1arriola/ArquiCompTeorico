# Reglas del repositorio

Repo de estudio de Arquitectura de Computadoras (FING, UdelaR), de Iván Arriola. El punto de entrada es [README.md](README.md). Antes de producir o modificar material, leer [Proyecto/MARCO_LIBRO.md](Proyecto/MARCO_LIBRO.md) (estándar vigente V7), [Proyecto/CONTEXTO_DEL_PROYECTO.md](Proyecto/CONTEXTO_DEL_PROYECTO.md) y [Proyecto/MEMORIA_DE_TRABAJO.md](Proyecto/MEMORIA_DE_TRABAJO.md). V5 (`MARCO_DIDACTICO_V5.md`, `SEGMENTACION_DOCUMENTOS_V5.md`) y la auditoría retrospectiva quedan como antecedentes.

> **Vigente desde el 06/12/2026 (02:44): [Proyecto/MARCO_LIBRO.md](Proyecto/MARCO_LIBRO.md)**, un solo libro con 20 capítulos (uno por Nota), que reemplaza a V6. Lo que sigue sobre V6 queda como antecedente.

## Antecedente V6: objetivo y estándar

Preparar el **examen del curso del 15/12/2026**. Antes de V7 regía [Proyecto/MARCO_V6.md](Proyecto/MARCO_V6.md): **8 documentos abreviados** (15–25 páginas), ordenados por peso en los exámenes, cada uno con una fuente Markdown y dos salidas, **PDF y EPUB**, en `Material_Estudio_V6/`.

| Orden | Documento | Notas |
|---:|---|---|
| 1 | E/S e interrupciones (C y 8086) | 15, 16 |
| 2 | Intel 8086 | X86 |
| 3 | Memorias ROM y RAM | 06, 09 |
| 4 | Caché y jerarquía de memoria | 19 |
| 5 | Circuitos combinatorios | 04, 05 |
| 6 | Circuitos secuenciales | 07, 08, 10, 11 |
| 7 | Datos: numeración, códigos, representación | 01, 02, 03 |
| 8 | Teoría corta: Von Neumann, CPU, pipeline, superescalares | 12, 13, 14, 18, SUP |

- Estructura de cada documento: para qué sirve en el examen, teoría justa, método paso a paso, 3–4 ejercicios de examen reales resueltos (consigna antes de la solución), lista para practicar con origen exacto, resumen de una página y fuentes.
- Para aprobar el examen hay que contestar bien un problema entero y dos preguntas: priorizar los métodos que resuelven problemas completos.
- Las colecciones anteriores (`Material_Estudio_Personalizado/`, ediciones en `PDF/`, `Material_Estudio_V5/`) son cantera: reutilizar lo verificado, no borrarlas ni sobrescribirlas.

## Alcance y fuentes

- Los documentos rectores del curso son el programa vigente en Material_Curso/General/programa-arqcomp-2024_vigente.pdf y los Objetivos de Aprendizaje 2026 en Material_Curso/General/ObjetivosdeaprendizajeArquitectura2026.pdf. Cada documento identifica sus objetivos, verbos y categorías oficiales Familiaridad/Uso/Evaluación; no equipararlas mecánicamente con Bloom.
- La Nota de Teórico correspondiente es la columna vertebral y determina el alcance conceptual. Leerla completa, incluidas figuras, tablas, pies y ejemplos.
- Investigar aportes docentes y OpenFING en todos los años y modalidades pertinentes disponibles: teóricos 2014 y 2022, prácticos 2020, laboratorio 2023 y otros materiales del curso. Registrar año, modalidad, sección y marca temporal; no asumir que todas las ediciones son idénticas.
- Integrar prácticos, talleres, parciales y exámenes con consignas auténticas. Consultar las letras originales y soluciones disponibles; el índice por temas solo sirve para localizar. Incorporar también evaluaciones 2025 y 2026 que estén disponibles.
- Bibliografía del programa: Morris Mano 3.ª edición, William Stallings 8.ª edición y Bryant & O'Hallaron 3.ª edición. Verificar edición, capítulo, página impresa y fe de erratas con Material_Curso/Bibliografia/README_bibliografia.md. Hennessy & Patterson es apoyo complementario fuera de la bibliografía básica y debe identificarse como tal.
- Material no oficial y documentos personalizados anteriores: sirven como antecedentes, alertas o cantera, nunca como autoridad independiente. Las guías Guia_Segundo_Parcial_2026 están identificadas como falibles y no son fuente de contenido.
- Si un libro o una clase antigua contradice la nota o el criterio vigente del curso, registrar la discrepancia y justificar qué convención se adopta. No resolver contradicciones en silencio.

## Reparto de modelos (histórico; V7 trabaja sin subagentes)

- **Lectura y exploración → Haiku 5.5.** Buscar, leer y resumir archivos (`Material_Curso/`, `Laboratorio1/`, PDFs, `.vtt`, `.jsonl`) lo hace el agente `explorador` (`.claude/agents/explorador.md`, `model: haiku`). Devuelve hallazgos con rutas exactas, no volcados de archivos.
- **Escritura → Sonnet 5.5.** Redactar o editar contenido (documentos V6 en `Material_Estudio_V6/`, `Proyecto/`, guías, correcciones, `README.md`) lo hace el agente `redactor` (`.claude/agents/redactor.md`, `model: sonnet`), a partir de un plan con fuentes y decisiones ya fijadas. No modificar la colección histórica `Material_Estudio_Personalizado/` salvo pedido expreso.
- **Análisis y calidad → Opus 5.5.** La sesión principal corre con Opus 5.5 (`/model opus`): analiza, planifica, toma las decisiones de contenido, corrige el rigor, mantiene la coherencia entre módulos, verifica los cálculos y audita con la rúbrica lo que devuelve el `redactor` antes de darlo por bueno. Se elige Opus para esto porque el material tiene que ser fiable para estudiar.
- No escribir material de estudio con Haiku.
- **Idioma de la delegación.** La sesión principal escribe en inglés los prompts e instrucciones a los subagentes (`explorador`, `redactor` y cualquier otro). Esto solo afecta al prompt de delegación: el material de estudio, los archivos del repo y las respuestas al usuario siguen en español rioplatense, así que el prompt debe pedir explícitamente al agente que escriba en español todo lo que produzca para el repo.

## Flujo de trabajo histórico V6 (prevalece MARCO_LIBRO.md)

1. Para preguntas del tipo "dónde está", "qué dice X", "compará Y con Z", delegar la búsqueda al `explorador` y trabajar con su resumen.
2. Para escribir, leer primero el archivo a editar y las fuentes que cita (con la sesión de origen y el año, según la regla de rigor de `CONTEXTO_DEL_PROYECTO.md`).
3. No inventar fuentes, páginas, fechas ni clases. Si un dato no está en el material, decirlo.
4. Para cada documento V6: localizar las consignas de examen del tema, leer las Notas y las soluciones oficiales, redactar, verificar las soluciones con scripts o compilación, generar PDF y EPUB y revisar las páginas.
5. Al cerrar un cambio de contenido, actualizar [Proyecto/MEMORIA_DE_TRABAJO.md](Proyecto/MEMORIA_DE_TRABAJO.md) con la decisión tomada.

## Convenciones

- Idioma: español rioplatense para el material y las respuestas, términos técnicos en inglés cuando el curso los usa así.
- Enlaces relativos desde la raíz del repo.
- No modificar `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/`: es un clon de solo lectura.
- No tocar los PDF de `Material_Curso/` ni `Bibliografia/`.
- `Material_Estudio_Personalizado/` conserva la colección histórica de 16 módulos 00–15; usarla como antecedente y no como segmentación canónica. La colección vigente es V7 (`Material_Estudio_Libro/`). No borrar ni sobrescribir la colección anterior sin autorización expresa.

## Regla vigente de estructura V7

Seguir [Material_Estudio_Libro/README.md](Material_Estudio_Libro/README.md). No enriquecer un capítulo hasta que su Markdown base se convierta y coteje contra las Notas originales. Mantener los recursos en la carpeta propia del capítulo; preservar el primer commit de conversión y los aportes posteriores trazables.
