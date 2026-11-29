# Reglas del repositorio

Repo de estudio de Arquitectura de Computadoras (FING, UdelaR), de Iván Arriola. El punto de entrada es [README.md](README.md). Antes de producir o modificar material, leer [Proyecto/CONTEXTO_DEL_PROYECTO.md](Proyecto/CONTEXTO_DEL_PROYECTO.md), [Proyecto/MEMORIA_DE_TRABAJO.md](Proyecto/MEMORIA_DE_TRABAJO.md), [Proyecto/MARCO_DIDACTICO_V5.md](Proyecto/MARCO_DIDACTICO_V5.md) y [Proyecto/SEGMENTACION_DOCUMENTOS_V5.md](Proyecto/SEGMENTACION_DOCUMENTOS_V5.md). Consultar [Proyecto/AUDITORIA_RETROSPECTIVA_00_10.md](Proyecto/AUDITORIA_RETROSPECTIVA_00_10.md) como diagnóstico histórico, además del plan y el glosario cuando correspondan.

## Objetivo

Preparar el **examen del curso del 15/12/2026**. El resultado buscado es una colección de documentos integrales V5 que permita estudiar toda la asignatura sin depender de las notas originales, los videos o los libros para completar explicaciones esenciales. Cada documento tendrá una fuente editable canónica y un PDF integral. El material anterior de Material_Estudio_Personalizado se conserva como antecedente y cantera de contenido; no determina la nueva segmentación.

## Estándar documental V5 — obligatorio

- Aplicar [Proyecto/MARCO_DIDACTICO_V5.md](Proyecto/MARCO_DIDACTICO_V5.md) y respetar [Proyecto/SEGMENTACION_DOCUMENTOS_V5.md](Proyecto/SEGMENTACION_DOCUMENTOS_V5.md). Son las especificaciones vigentes para la nueva colección.
- La colección tiene **20 documentos**: las notas numeradas 01–16, 18 y 19; y los documentos curriculares especiales X86 (Arquitectura Intel 8086) y SUP (Superescalares). El documento 00 de introducción queda excluido de producción.  Conservar los identificadores originales. No inventar una Nota 17.
- La regla de segmentación es **una Nota de Teórico oficial = un documento integral de estudio**. No agrupar notas porque compartan una carpeta antigua ni dividir una nota en tres PDF Aprender/Construir/Practicar.
- X86 y SUP son documentos curriculares especiales sin número de Nota de Teórico equivalente. No presentarlos como notas oficiales numeradas.
- El documento 01 (Sistemas de Numeración) es el piloto metodológico único de la estructura V5 y el primer documento de producción. Debe superar todas las puertas de aceptación del Marco Didáctico V5 antes de iniciar los otros 19. Una vez aprobado, será el documento definitivo 01, no una muestra descartable. El documento 10 (Máquinas de Estado) ya no es piloto: se produce en su orden ordinario.
- Los documentos anteriores 00–15 y las ediciones Aprender/Construir/Practicar son antecedentes. Recuperar sus aportes solo después de contrastarlos con las fuentes primarias. No borrarlos, renumerarlos ni sobrescribirlos sin autorización expresa.
- Cada documento debe ser autosuficiente: explicar los prerrequisitos mínimos, desarrollar la teoría, incorporar los aportes pertinentes del docente y los libros, enseñar procedimientos, incluir práctica auténtica y ofrecer soluciones verificadas. Las secciones se adaptan al tema; no crear apartados vacíos.
- No producir documentos de estudio que obliguen a consultar un video, libro o nota original para entender una explicación esencial. Las referencias externas se conservan para trazabilidad y profundización.

## Alcance y fuentes

- Los documentos rectores del curso son el programa vigente en Material_Curso/General/programa-arqcomp-2024_vigente.pdf y los Objetivos de Aprendizaje 2026 en Material_Curso/General/ObjetivosdeaprendizajeArquitectura2026.pdf. Cada documento identifica sus objetivos, verbos y categorías oficiales Familiaridad/Uso/Evaluación; no equipararlas mecánicamente con Bloom.
- La Nota de Teórico correspondiente es la columna vertebral y determina el alcance conceptual. Leerla completa, incluidas figuras, tablas, pies y ejemplos.
- Investigar aportes docentes y OpenFING en todos los años y modalidades pertinentes disponibles: teóricos 2014 y 2022, prácticos 2020, laboratorio 2023 y otros materiales del curso. Registrar año, modalidad, sección y marca temporal; no asumir que todas las ediciones son idénticas.
- Integrar prácticos, talleres, parciales y exámenes con consignas auténticas. Consultar las letras originales y soluciones disponibles; el índice por temas solo sirve para localizar. Incorporar también evaluaciones 2025 y 2026 que estén disponibles.
- Bibliografía del programa: Morris Mano 3.ª edición, William Stallings 8.ª edición y Bryant & O'Hallaron 3.ª edición. Verificar edición, capítulo, página impresa y fe de erratas con Material_Curso/Bibliografia/README_bibliografia.md. Hennessy & Patterson es apoyo complementario fuera de la bibliografía básica y debe identificarse como tal.
- Material no oficial y documentos personalizados anteriores: sirven como antecedentes, alertas o cantera, nunca como autoridad independiente. Las guías Guia_Segundo_Parcial_2026 están identificadas como falibles y no son fuente de contenido.
- Si un libro o una clase antigua contradice la nota o el criterio vigente del curso, registrar la discrepancia y justificar qué convención se adopta. No resolver contradicciones en silencio.

## Estándar editorial aprobado

- Aplicar el estilo Libro del piloto 01, aprobado por el usuario el 28/11/2026, conforme a §7.1 de `Proyecto/MARCO_DIDACTICO_V5.md`. Portada independiente, jerarquía tipográfica de libro, tablas completas por página, diagramas vectoriales en vez de texto plano, figuras con sus pies inseparables, aportes docentes y bibliográficos claramente identificados, navegación y revisión de todas las páginas. Conservar la identidad visual entre temas. La aprobación visual no equivale a auditoría académica ni autoriza producción masiva antes de completar las puertas de aceptación.

## Estructura del documento integral

- Un solo documento por tema: una fuente editable, un PDF integral y los activos necesarios para reproducir diagramas, tablas y código. La explicación, los procedimientos, la práctica y las soluciones viven dentro del mismo documento.
- Orientar al estudiante con propósito, prerrequisitos, objetivos y mapa conceptual; desarrollar la teoría desde la intuición hasta la formalización; explicar por qué funcionan los métodos; incluir ejemplos pertinentes, verificaciones, errores frecuentes y conexiones con otros temas.
- Las consignas aparecen antes de las soluciones y se mantienen separadas visualmente o en una sección final del mismo documento para permitir práctica autónoma. Cada consigna conserva año, tipo, número, apartado, archivo y condiciones.
- Cada solución se identifica como oficial, docente/OpenFING o propia. Las soluciones propias deben resolver una consigna auténtica y verificarse de forma independiente. Nunca presentar una solución propia como oficial.
- No inventar preguntas de examen, ejercicios, enunciados, datos numéricos, resultados, citas, páginas, clases ni marcas temporales. Se permiten explicaciones propias, derivaciones demostrables y diagramas reconstruidos si se identifican y verifican.
- Cada afirmación, figura, procedimiento y ejercicio debe tener una referencia breve cercana y una ficha completa en Fuentes y Trazabilidad. Distinguir contenido oficial, aporte docente, bibliografía, solución oficial, solución propia y profundización no evaluable.
- Aplicar la progresión didáctica y las puertas de aceptación del marco V5: cobertura curricular, fidelidad a la nota, integración de fuentes, autosuficiencia, exactitud, navegación, accesibilidad y reproducibilidad.


## Reparto de modelos

- **Lectura y exploración → Haiku 5.5.** Buscar, leer y resumir archivos (`Material_Curso/`, `Laboratorio1/`, PDFs, `.vtt`, `.jsonl`) lo hace el agente `explorador` (`.claude/agents/explorador.md`, `model: haiku`). Devuelve hallazgos con rutas exactas, no volcados de archivos.
- **Escritura → Sonnet 5.5.** Redactar o editar contenido (documentos V5 en el destino acordado, `Proyecto/`, guías, correcciones, `README.md`) lo hace el agente `redactor` (`.claude/agents/redactor.md`, `model: sonnet`), a partir de un plan con fuentes y decisiones ya fijadas. No modificar la colección histórica `Material_Estudio_Personalizado/` salvo pedido expreso.
- **Análisis y calidad → Opus 5.5.** La sesión principal corre con Opus 5.5 (`/model opus`): analiza, planifica, toma las decisiones de contenido, corrige el rigor, mantiene la coherencia entre módulos, verifica los cálculos y audita con la rúbrica lo que devuelve el `redactor` antes de darlo por bueno. Se elige Opus para esto porque el material tiene que ser fiable para estudiar.
- No escribir material de estudio con Haiku.
- **Idioma de la delegación.** La sesión principal escribe en inglés los prompts e instrucciones a los subagentes (`explorador`, `redactor` y cualquier otro). Esto solo afecta al prompt de delegación: el material de estudio, los archivos del repo y las respuestas al usuario siguen en español rioplatense, así que el prompt debe pedir explícitamente al agente que escriba en español todo lo que produzca para el repo.

## Flujo de trabajo

1. Para preguntas del tipo "dónde está", "qué dice X", "compará Y con Z", delegar la búsqueda al `explorador` y trabajar con su resumen.
2. Para escribir, leer primero el archivo a editar y las fuentes que cita (con la sesión de origen y el año, según la regla de rigor de `CONTEXTO_DEL_PROYECTO.md`).
3. No inventar fuentes, páginas, fechas ni clases. Si un dato no está en el material, decirlo.
4. Para cada documento V5, seguir el flujo de inventario de fuentes, matriz de cobertura, diagnóstico, planificación, implementación, verificación académica/técnica y auditoría del marco V5. Registrar hallazgos, objetivos cubiertos, fuentes no consultadas y pruebas realmente ejecutadas.
5. Al cerrar un cambio de contenido, actualizar [Proyecto/MEMORIA_DE_TRABAJO.md](Proyecto/MEMORIA_DE_TRABAJO.md) con la decisión tomada.

## Convenciones

- Idioma: español rioplatense para el material y las respuestas, términos técnicos en inglés cuando el curso los usa así.
- Enlaces relativos desde la raíz del repo.
- No modificar `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/`: es un clon de solo lectura.
- No tocar los PDF de `Material_Curso/` ni `Bibliografia/`.
- `Material_Estudio_Personalizado/` conserva la colección histórica de 16 módulos 00–15; usarla como antecedente y no como segmentación canónica. La nueva colección sigue los 20 documentos de V5. No borrar ni sobrescribir la colección anterior sin autorización expresa.
