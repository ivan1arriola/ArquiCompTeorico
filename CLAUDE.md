# Reglas del repositorio

Repo de estudio de Arquitectura de Computadoras (FING, UdelaR), de Iván Arriola. El punto de entrada es [README.md](README.md). Antes de escribir material, leer [Proyecto/CONTEXTO_DEL_PROYECTO.md](Proyecto/CONTEXTO_DEL_PROYECTO.md) (convenciones editoriales y reglas de rigor), [Proyecto/MEMORIA_DE_TRABAJO.md](Proyecto/MEMORIA_DE_TRABAJO.md) (estado actual) y [Proyecto/MARCO_DIDACTICO_V4.md](Proyecto/MARCO_DIDACTICO_V4.md) (metodología pedagógica v4). Consultar también el plan y el glosario cuando correspondan.

## Objetivo

Preparar el **examen del curso del 15/12/2026**. Los `.md` de `Material_Estudio_Personalizado/` no se compilan. Sirven para maquetar la información: ordenar, estructurar y verificar el contenido antes de armar con él el PDF o EPUB de estudio. Un error en el `.md` pasa al documento final y se estudia mal. Por eso:

- Todo dato técnico (definición, tabla, cálculo, diagrama, instrucción 8086) lleva su `> **Fuente (...):**` con archivo exacto y página o marca de tiempo, como pide [Material_Estudio_Personalizado/README.md](Material_Estudio_Personalizado/README.md).
- Los ejercicios resueltos se verifican paso a paso antes de escribirlos. Si no se pudo verificar, se marca como no verificado.
- La estructura del `.md` (títulos, orden de secciones, tablas, ejemplos) es la propuesta de maquetación del documento final. Ordenarla pensando en cómo se va a estudiar.

## Marco didáctico v4 — obligatorio en el piloto

- Aplicar [Proyecto/MARCO_DIDACTICO_V4.md](Proyecto/MARCO_DIDACTICO_V4.md): Chevallard, Ausubel, Sweller, Mayer, Merrill, 4C/ID, Biggs, Bloom, andamiaje y recuperación activa con práctica espaciada e intercalada.
- Transformar las fuentes en explicaciones progresivas desde cero: activar conocimientos previos, motivar, explicar intuitivamente, representar visualmente, formalizar, demostrar, practicar con apoyos decrecientes y transferir al examen y al laboratorio.
- Mantener los objetivos oficiales, la procedencia de las consignas, las referencias exactas, la separación de soluciones y la protección de los originales. No crear preguntas, ejemplos, ejercicios ni datos propios; usar los existentes con ayudas didácticas explícitas. Las soluciones propias verificadas y los visuales derivados de fuentes siguen permitidos.
- Conservar las tres partes y anexos; añadir guía de aprendizaje, práctica guiada, autoevaluación, resumen y transferencia según el marco. Diferenciar contenido esencial, comprensión profunda y profundización complementaria.
- El módulo 01 es el piloto autorizado para aplicar v4 cuando se ejecute la tarea. No migrar masivamente 00 ni 02–15 hasta la revisión del piloto por el usuario. Los módulos no migrados conservan su estilo y estado reales. No cambiar `estilo` o `estado` solo por haber actualizado estas instrucciones.
- Mantener las reglas editoriales heredadas de v3 descritas en el contexto; si surge una incompatibilidad de rigor o alcance, registrarla y preservar la restricción existente. El marco v4 gobierna las decisiones pedagógicas del piloto.
- Usar la matriz de objetivos, la rúbrica y los criterios de aceptación del marco. Guardar scripts y resultados de verificación reproducible en una ubicación permanente del repositorio. No afirmar que se ejecutaron pruebas inexistentes.

## Modelo a seguir y alcance

- **Referencia de formato, nunca de contenido:** las guías de [Guia_Segundo_Parcial_2026/](Material_Curso/Material_Complementario_No_Oficial/Guia_Segundo_Parcial_2026/) (`2026_guia_p2_01..08`). Esas guías inventaban datos, así que no se usan como fuente y no se copia contenido de ellas: solo se toma su organización. Cada guía tiene:
  - una portada con "Qué cae / Dónde está" y el índice de secciones;
  - recuadros "Lo que dijo el docente (clase N)" y "El hilo del PDF";
  - tablas y diagramas de ciclos;
  - un cierre con errores frecuentes y autoevaluación.

  De ellas no se toma la regla de siglas por sección: el material usa un único anexo final de siglas. Las reglas editoriales heredadas del `Estilo v3` (índices con hipervínculos, recuadros por origen, visual declarado, bloques que no se cortan, "Preguntado en", sin avisos temporales) están en [Proyecto/CONTEXTO_DEL_PROYECTO.md](Proyecto/CONTEXTO_DEL_PROYECTO.md), sección 3.
- **Alcance nuevo:** el curso completo (`00`–`15`), no solo el 2.º parcial, para el examen del 15/12/2026.
- **Documentos rectores:** el programa vigente `Material_Curso/General/programa-arqcomp-2024_vigente.pdf` (su texto no se puede extraer: leerlo como imagen) y los objetivos de aprendizaje `Material_Curso/General/ObjetivosdeaprendizajeArquitectura2026.pdf`. Cada módulo arranca listando los objetivos de su tema con su nivel ([Familiaridad]/[Uso]/[Evaluación]) y verbo ([Recordar]/[Comprender]/[Aplicar]/[Analizar]/[Crear]). La profundidad se ajusta a eso: cada objetivo queda cubierto por teoría y, si es [Aplicar] o más, también por ejercicios.
- **Formato del examen** (programa, pág. PDF 6): dos ejercicios de desarrollo más preguntas de teórico o teórico-prácticas. Se aprueba con suficiencia en un ejercicio de desarrollo y la mitad de las preguntas. Por eso cada módulo incluye las dos clases de práctica, ejercicios de desarrollo y preguntas cortas de teórico, ambas sacadas de los archivos.
- **Fuentes, por prioridad** (según el programa):
  1. material oficial del curso: las Notas de Teórico (`Temario/NN/Notas_*.pdf`, bibliografía básica del programa), clases con año, prácticos, parciales y exámenes con solución;
  2. bibliografía complementaria del programa, en [Bibliografia/](Material_Curso/Bibliografia/): Stallings 8e, Bryant & O'Hallaron 3e y Mano 3e, para profundizar y completar huecos, usando el mapeo y las advertencias de [README_bibliografia.md](Material_Curso/Bibliografia/README_bibliografia.md). Hennessy & Patterson no está en el programa: solo como apoyo extra, marcado. Según los docentes (Clase 01 (2022), p007), Mano para los primeros temas del curso y Stallings por amplitud; ver la sección 5 de `README_bibliografia.md`;
  3. material no oficial de estudiantes, siempre marcado como tal. Quedan excluidas las guías de `Guia_Segundo_Parcial_2026/`.
- Si un libro contradice al curso, manda el curso. La diferencia se anota.
- Los libros se citan con página impresa. En Stallings 8e, la página del visor PDF es aproximadamente la impresa + 23. Antes de citar Stallings, revisar la fe de erratas en `COA-Errata/`.

## Estructura del material final: teórico-práctico

**Regla central: no se inventa nada.** Ninguna pregunta teórica, ejercicio, ejemplo, dato numérico ni tabla de ejemplo es propio. Todo sale de un archivo del repo y lleva su ruta. Si para un tema no hay ejercicio o pregunta en los archivos, se deja anotado que falta y no se rellena.

Cada módulo se organiza en tres partes:

1. **Teoría.** Explicación del tema con fuentes.
2. **Cómo resolver los ejercicios.** Método paso a paso para cada tipo de ejercicio que se toma, con los errores frecuentes. El ejemplo resuelto tiene que ser un ejercicio real de los archivos, con su origen. El método sale de cómo lo resuelven las soluciones oficiales, las clases o los prácticos.
3. **Ejercicios para hacer.** Solo la letra, sin solución. Incluye preguntas teóricas, y esas preguntas también salen de parciales y exámenes.

Las soluciones van en un **anexo de soluciones** al final del módulo, separadas de la letra para que se pueda practicar sin verlas.

**Origen de los ejercicios.** Usar ejercicios reales de:
- `Pruebas_anteriores/` (parciales y exámenes);
- `Prácticos 2023-20261125/`;
- `Material_Curso_Anterior/`;
- `OpenFING/` (clases y prácticos resueltos en video);
- la bibliografía.

**Reglas para los ejercicios:**
- Cada ejercicio indica su origen exacto: tipo, año, número de ejercicio y archivo (ej. `Examen julio 2024, ej. 3`, `Práctico 08 (2023), ej. 2`, `Stallings 8e, problema 4.5`).
- Cada solución declara su tipo:
  - **(a) oficial:** del archivo de solución del curso, con su ruta;
  - **(b) de OpenFING:** con clase, año y marca de tiempo;
  - **(c) propia:** elaborada acá, y antes de escribirla se verifica paso a paso.
- Si una solución propia no se pudo verificar, se marca **no verificada**. Nunca se presenta una solución propia como oficial.
- Si la solución oficial tiene un error, se conserva, se señala el error y se explica la corrección.
- Los ejercicios resueltos en OpenFING (marcados "(en OpenFing)" en las letras y listados en `Material_Curso/OpenFING/Practico_2020/README_ejercicios.md`) van SÍ O SÍ en el módulo correspondiente, con su letra, la referencia al video (archivo + marca de tiempo) y la solución en el anexo.
- Si el ejercicio sale de un libro, se aclara cuando su notación o arquitectura difiere del curso (por ejemplo, x86-64 frente a 8086).
- Elegir los ejercicios según lo que se toma en el examen. Priorizar los tipos que más se repiten en parciales y exámenes recientes. [indice_por_temas_parciales_examenes.md](Material_Curso/Pruebas_anteriores/indice_por_temas_parciales_examenes.md) muestra qué tipos se repiten.

La guía inicial, las actividades con apoyo decreciente y la síntesis de repaso del piloto v4 se integran en esta estructura sin duplicar explicaciones ni mezclar las soluciones de los ejercicios autónomos con las letras. Ver la plantilla de §5 del marco didáctico.

## Reparto de modelos

- **Lectura y exploración → Haiku 5.5.** Buscar, leer y resumir archivos (`Material_Curso/`, `Laboratorio1/`, PDFs, `.vtt`, `.jsonl`) lo hace el agente `explorador` (`.claude/agents/explorador.md`, `model: haiku`). Devuelve hallazgos con rutas exactas, no volcados de archivos.
- **Escritura y revisión → Opus 5.5.** Redactar o editar contenido (`Material_Estudio_Personalizado/`, `Proyecto/`, guías, correcciones, `README.md`) lo hace la sesión principal, que debe correr con Opus 5.5 (`/model opus`). Se elige Opus porque el material tiene que ser fiable para estudiar.
- Si la sesión principal está en otro modelo y hay que escribir, cambiar a Opus antes de empezar. No escribir material de estudio con Haiku.
- **Delegación a Sonnet 5.5.** Las tareas de escritura acotadas (un archivo o un conjunto de archivos ya identificados, con fuentes claras) se pueden delegar al agente `redactor` (`.claude/agents/redactor.md`, `model: sonnet`). Opus revisa lo que devuelve antes de darlo por bueno. Las decisiones de contenido, las correcciones de rigor y la coherencia entre módulos quedan en la sesión principal (Opus).
- **Idioma de la delegación.** La sesión principal escribe en inglés los prompts e instrucciones a los subagentes (`explorador`, `redactor` y cualquier otro). Esto solo afecta al prompt de delegación: el material de estudio, los archivos del repo y las respuestas al usuario siguen en español rioplatense, así que el prompt debe pedir explícitamente al agente que escriba en español todo lo que produzca para el repo.

## Flujo de trabajo

1. Para preguntas del tipo "dónde está", "qué dice X", "compará Y con Z", delegar la búsqueda al `explorador` y trabajar con su resumen.
2. Para escribir, leer primero el archivo a editar y las fuentes que cita (con la sesión de origen y el año, según la regla de rigor de `CONTEXTO_DEL_PROYECTO.md`).
3. No inventar fuentes, páginas, fechas ni clases. Si un dato no está en el material, decirlo.
4. Para el piloto v4, seguir el flujo de inspección, diagnóstico, planificación, implementación, verificación y auditoría del marco didáctico. Registrar hallazgos, cobertura de objetivos y pruebas realmente ejecutadas.
5. Al cerrar un cambio de contenido, actualizar [Proyecto/MEMORIA_DE_TRABAJO.md](Proyecto/MEMORIA_DE_TRABAJO.md) con la decisión tomada.

## Convenciones

- Idioma: español rioplatense para el material y las respuestas, términos técnicos en inglés cuando el curso los usa así.
- Enlaces relativos desde la raíz del repo.
- No modificar `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/`: es un clon de solo lectura.
- No tocar los PDF de `Material_Curso/` ni `Bibliografia/`.
- Los archivos de `Material_Estudio_Personalizado/` se mantienen en correspondencia 1 a 1 con `Material_Curso/Temario/00..15`.
