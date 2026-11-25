---
titulo: "00 · Introducción al Curso e Historia de las Computadoras"
modulo: "00"
parcial: "1er Parcial"
tema_eva: "Temario/00_Introducción_al_curso"
estilo: "v2"
estado: "revisado 2026-11-25"
fecha: "2026-11-25"
fuentes_principales:
  - "MaterialEnEVAYOpenFING/General/programa-arqcomp-2024_vigente.pdf (transcripción: programa-arqcomp-2024_vigente.md)"
  - "MaterialEnEVAYOpenFING/General/preguntas_frecuentes_entre_version_anterior_y_vigente.md"
  - "MaterialEnEVAYOpenFING/General/formato_clases_2026.md"
  - "MaterialEnEVAYOpenFING/General/cronograma_2026.md"
  - "MaterialEnEVAYOpenFING/General/ObjetivosdeaprendizajeArquitectura2026.md (y .pdf)"
  - "MaterialEnEVAYOpenFING/OpenFING/Teorico_2022/2022_clase_01_presentacion_e_introduccion.md"
  - "MaterialEnEVAYOpenFING/OpenFING/Teorico_2014/2014_clase_01_introduccion.md"
  - "MaterialEnEVAYOpenFING/Temario/09_Maquina_Logica_General/Notas_13_Arquitectura_Von_Neumann_2025_v4.3a.pdf"
fuentes_complementarias:
  - "MaterialEnEVAYOpenFING/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf (Cap. 1 y Cap. 2)"
  - "MaterialEnEVAYOpenFING/Bibliografia/README_bibliografia.md"
  - "MaterialEnEVAYOpenFING/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2013/solExArqComp20131223.pdf"
  - "MaterialEnEVAYOpenFING/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2025/solExAC202512.pdf"
nota_de_alcance: "El tema 00 no tiene Notas de Teórico propias. Las fuentes base son el programa vigente, los documentos de General/ y las clases 01 (2022) y 01 (2014)."
---

# 00 · Introducción al Curso e Historia de las Computadoras

> **Material de estudio integrado (Estilo v2)** · Arquitectura de Computadoras (Facultad de Ingeniería, UdelaR)

## Portada

**Qué cubre este módulo.** Según el temario del programa vigente, el tema es: *"Introducción: Presentación del Curso; Historia de las Computadoras"* (`programa-arqcomp-2024_vigente`, pág. PDF 4). El módulo tiene dos usos:

1. Saber cómo funciona y cómo se evalúa el curso (Sección 1).
2. Tener a mano la historia que se cuenta en las clases de introducción (Sección 3) y un anticipo de la pregunta de examen que sí sale de este tema: la diferencia entre Arquitectura y Organización (Sección 4).

> **Fuente (a, oficial):** `MaterialEnEVAYOpenFING/General/programa-arqcomp-2024_vigente.pdf` (transcripción en `programa-arqcomp-2024_vigente.md`), pág. PDF 4 (temario). La carpeta `MaterialEnEVAYOpenFING/Temario/00_Introducción_al_curso/` solo contiene `introducci_n.md`, que es una lista de enlaces: no hay Notas de Teórico para este tema.

### Objetivos de aprendizaje

El documento de objetivos 2026 **no tiene un bloque "Introducción"**: no hay objetivos propios para presentación del curso ni para historia de las computadoras. Lo más cercano está en el bloque **"Arquitectura Von Neumann [Uso] y Organización de CPU [Familiaridad]"** y son estos dos objetivos, copiados literales:

| Objetivo (literal) | Nivel |
|---|---|
| "Explicar la diferencia entre Arquitectura y Organización de una computadora. Identificar qué elementos y características de una CPU son definidos a nivel de Arquitectura y cuáles a nivel de Organización." | [Comprender] |
| "Detallar los bloques constructivos de la Arquitectura Von Neumann." | [Recordar] |

> **Fuente (a, oficial):** `MaterialEnEVAYOpenFING/General/ObjetivosdeaprendizajeArquitectura2026.md` (transcripción de `ObjetivosdeaprendizajeArquitectura2026.pdf`), pág. PDF 3, bloque "Arquitectura Von Neumann [Uso] y Organización de CPU [Familiaridad]". Los mismos dos objetivos figuran como objetivos específicos del programa vigente, pág. PDF 2.

### Qué se evalúa

| Contenido | Qué se encontró | Fuente |
|---|---|---|
| Historia de las computadoras | **Nunca se preguntó** entre 2011 y 2026 en los parciales y exámenes con letra y solución del repositorio. El índice oficial por temas no tiene una fila para Introducción. | `MaterialEnEVAYOpenFING/Pruebas_anteriores/indice_por_temas_parciales_examenes.md`; revisión del explorador de 2026-11-25 sobre exámenes y parciales de 2011 a 2026 (no repetí la revisión completa). |
| Arquitectura frente a Organización | Preguntada en el **examen de diciembre de 2013, Pregunta 3** (con solución oficial). | `MaterialEnEVAYOpenFING/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2013/solExArqComp20131223.pdf`, págs. 1–2. |
| Bloques de von Neumann y qué caracteriza a una arquitectura von Neumann | Aparece en varios exámenes y parciales. Es contenido de los módulos 09 y 10; acá solo se listan como referencia cruzada (Parte III). | Ver Parte III. |
| Cómo funciona y se aprueba el curso | No se pregunta: es información para organizarse. | Sección 1. |

---

# Parte I: Teoría

## 1. El curso

> **Siglas de esta sección**
> - **EVA:** entorno virtual de aprendizaje de la facultad. Las fuentes usan el nombre sin expandirlo.
> - **MIC-1:** micro-arquitectura de ejemplo que mencionan las preguntas frecuentes; las fuentes de este módulo no la expanden.

### 1.1 Objetivos, metodología y temario según el programa vigente

| Aspecto | Qué dice el programa vigente | Pág. PDF |
|---|---|---|
| Créditos | 10 | 1 |
| Objetivo general | "presentar los fundamentos de la arquitectura de una computadora, tanto a nivel de los conceptos sobre la que se construye como su aplicación en una arquitectura real de ejemplo". Se busca que el estudiante "identifique y domine los conceptos y principios fundamentales que permiten que los programas sean ejecutados en máquinas físicas" y pueda "modelar el control de procesos físicos mediante computadoras". | 1 |
| Metodología | Clases de teórico, de práctico y talleres. Teóricas: expositivas, cuatro horas semanales. Prácticas: dos horas semanales, de consulta y expositivas, sobre hojas de ejercicios que se publican semanalmente. Talleres: dos horas semanales, trabajo grupal sobre un ejercicio planteado en el momento. | 3 |
| Temario | Introducción (Presentación del Curso; Historia de las Computadoras) · Representación Interna de Datos · Circuitos Combinatorios · Circuitos Secuenciales · Arquitectura de la Computadora · Organización de la CPU · Entrada/Salida · Interrupciones · Arquitectura de ejemplo · Técnicas de Mejora de Rendimiento. | 4–5 |
| Bibliografía | Ver Sección 2. | 5 |
| Cronograma tentativo | Semana 1: "Introducción y Sistemas de Numeración (2hrs) / Códigos y Errores y Representación Interna de Datos (2 hrs)". | 6 |

> **Fuente (a, oficial):** `MaterialEnEVAYOpenFING/General/programa-arqcomp-2024_vigente.md` (transcripción de `programa-arqcomp-2024_vigente.pdf`), págs. PDF indicadas. Verifiqué contra la imagen del PDF la pág. 6; las demás páginas las tomé de la transcripción del repositorio, que advierte que ante cualquier duda manda el PDF.

### 1.2 Evaluación y aprobación en 2026

| Aspecto | Qué dice el documento | Fuente |
|---|---|---|
| Código de la asignatura | **1466** (el código anterior era 1443). | Preguntas frecuentes, respuesta "¿Qué código tiene la nueva asignatura?". |
| Previas | Examen aprobado de Programación 1; cursos aprobados de Programación 2, Matemática Discreta 1 y Lógica. | Preguntas frecuentes, respuesta "¿Qué previas tiene la unidad curricular (2026)?". |
| Laboratorio | No hay laboratorio. | Preguntas frecuentes, "¿Hay laboratorio en el curso (2026)?". |
| Parciales | Primer parcial de 35 puntos y segundo parcial de 65 puntos. | Preguntas frecuentes, "¿Qué evaluaciones hay durante el curso (2026)?". Programa, pág. PDF 6: dos pruebas individuales que aportan 100 puntos. |
| Ganancia del curso | Al menos 25 % de los puntos en cada parcial. | Preguntas frecuentes; programa, pág. PDF 6. |
| Exoneración | Al menos 40 % de los puntos en cada parcial y al menos 60 % del total. | Preguntas frecuentes; programa, pág. PDF 6. |
| Si no se gana el curso | La asignatura adhiere a la calidad de libre: con las previas se puede rendir el examen. | Preguntas frecuentes; programa, pág. PDF 7. |
| Formato del examen | "4 preguntas teórico prácticas y 2 ejercicios prácticos". Para aprobar: "al menos 2 preguntas correctas y al menos un problema práctico completo a juicio del tribunal". | Preguntas frecuentes, "¿Cuál es el formato del examen?" y "¿Qué se necesita para aprobar el examen?". |
| Escala de nota del examen | Conceptual; se aprueba con al menos "ACEPTABLE" (de `MUY INSUFICIENTE` a `EXCELENTE`). | Preguntas frecuentes. |
| Duración de la ganancia | 20 meses; el examen se puede dar hasta 3 veces. | Preguntas frecuentes. |
| Cartilla del 8086 | Se entrega en parcial y examen. | Preguntas frecuentes. |
| MIC-1 | Puede salir "en la parte conceptual" (como ejemplo de micro-arquitectura y de elementos de la organización de una CPU); no va el detalle de micro-instrucciones ni del micro-assembler. | Preguntas frecuentes. |

> **Fuente (a, oficial):** `MaterialEnEVAYOpenFING/General/preguntas_frecuentes_entre_version_anterior_y_vigente.md` (última modificación indicada en el documento: 11 de septiembre de 2026) y `MaterialEnEVAYOpenFING/General/programa-arqcomp-2024_vigente.md`, pág. PDF 6 (modalidad y procedimiento de evaluación) y pág. PDF 7 (calidad de libre).

**Discrepancias entre los documentos del curso.** Las cito las dos y hago valer la más reciente.

| Tema | Un documento dice | Otro documento dice | Qué manda |
|---|---|---|---|
| Código de la asignatura | Las preguntas frecuentes dan **1466** como código de la asignatura nueva (2024-2025-2026). | `formato_clases_2026.md` dice "cód. 1446". Una de las respuestas de las propias preguntas frecuentes (sobre las clases de teórico) también escribe "1446". | **1466.** Es el que las preguntas frecuentes presentan como código para anotarse al curso y al examen (documento del 11/09/2026). "1446" aparece como un dato aislado en dos lugares: no encontré ninguna otra mención. |
| Formato del examen | El programa (pág. PDF 6) describe tres partes: dos ejercicios de desarrollo y preguntas de teórico o teórico-prácticas; se aprueba con suficiencia en un ejercicio de desarrollo y en la mitad de las preguntas. | Las preguntas frecuentes: 4 preguntas teórico-prácticas y 2 ejercicios; se aprueba con al menos 2 preguntas y un problema completo. | **Preguntas frecuentes**, que es más reciente (11/09/2026). Las dos descripciones coinciden en la regla de fondo: un ejercicio y la mitad de las preguntas. |

### 1.3 Actividades semanales y cronograma 2026

| Actividad | Qué dice el documento |
|---|---|
| Teórico | 2 clases de 2 horas. Están filmadas en OpenFING en la edición 2022. El curso actual "difiere levemente con respecto a lo filmado", pero en cada tema se indica qué videos corresponde mirar. |
| Práctico | 1 clase de 2 horas; basta con asistir a un horario por semana. |
| Taller | 1 clase de 2 horas; letra que no se publica de antemano, trabajo en grupos de al menos 4 personas, ejercicios con dificultad de parcial o examen. |
| Clase de enfoque | 1 clase semanal de 2 horas para trabajar sobre el práctico (actual o anteriores), con docentes de consulta. |
| Asistencia | No es obligatoria ni se controla; es "altamente recomendable". |
| Semana 03/08 a 07/08 de 2026 | Notas sobre Sistemas de numeración y sobre Códigos y errores; Clase 1 y Clase 2 de OpenFING (2022); Práctico 0 y Taller 0 de Sistemas de Numeración. |

> **Fuente (a, oficial):** `MaterialEnEVAYOpenFING/General/formato_clases_2026.md`; `MaterialEnEVAYOpenFING/General/preguntas_frecuentes_entre_version_anterior_y_vigente.md` (respuestas sobre actividades semanales y asistencia); `MaterialEnEVAYOpenFING/General/cronograma_2026.md` (fila "03/08 - 07/08").

### 1.4 Lo que dijeron las clases de presentación: 2014, 2022 y 2026

Las clases 01 se grabaron en ediciones con reglas distintas a las de 2026. Sirven para entender cómo evalúa la cátedra, pero **las reglas vigentes son las de la Sección 1.2**.

| Aspecto | Clase 01 (2014) | Clase 01 (2022) | 2026 (Sección 1.2) |
|---|---|---|---|
| Laboratorio | Obligatorio, en grupos de cuatro, entrega grupal y defensa oral individual, eliminatorio (`p003`, `00:10:25–00:15:22`). | Un trabajo obligatorio, individual y eliminatorio, que usa un simulador del 8086 (`p002`, `00:05:00–00:10:02`). | No hay laboratorio. |
| Prueba de curso | Prueba teórica final de cinco preguntas, una hora y cuarto o una hora y media ("no me acuerdo exactamente"); se gana el curso contestando bien una (`p003`–`p004`, `00:10:25–00:20:32`). | Dos parciales teórico-prácticos de cinco preguntas, una hora y media; hay que contestar bien una de las cinco en cada prueba (`p002`, `00:05:00–00:10:02`). | Dos parciales de 35 y 65 puntos. |
| Examen | Tres problemas: dos prácticos y uno teórico de cuatro preguntas; se salva con un problema y medio; dura tres horas (`p005`, `00:20:32–00:25:34`). | Dos problemas de desarrollo más un problema teórico-práctico de cuatro preguntas; se salva con un problema y medio problema teórico, o sea dos preguntas (`p002`–`p003`, `00:05:00–00:14:59`). | 4 preguntas y 2 ejercicios (preguntas frecuentes). |
| Exoneración | Exoneración parcial: tres de las cinco preguntas del parcial bien equivalen a dos de las cuatro preguntas del examen (`p005`, `00:20:32–00:25:34`). | Igual regla de exoneración parcial (`p002`, `00:05:00–00:10:02`). | Exoneración con 40 % en cada parcial y 60 % del total. Las preguntas frecuentes indican que sobre el código 1443 "ya nadie tiene la exoneración parcial". |

Lo que dicen las dos clases sobre cómo se corrige y cómo prepararse:

- **La evaluación es cualitativa, no por puntos.** Hay criterios de errores leves y graves: un error grave impide dar por aceptable un problema o una parte, y la acumulación de errores leves también cuenta como error grave. La corrección la hace un tribunal de al menos tres docentes (Clase 01 (2022), `p003`, `00:10:02–00:14:59`; Clase 01 (2014), `p004`–`p005`, `00:15:26–00:25:34`).
- **Estrategia.** Las dos clases recomiendan asegurar primero lo mínimo que hace falta para salvar y recién después hacer más (Clase 01 (2022), `p004`, `00:15:05–00:20:07`; Clase 01 (2014), `p006`, `00:25:36–00:30:36`).
- **Consejo del docente (no es una regla del curso).** Practicar con los exámenes de períodos anteriores: "Ocho períodos para atrás" (Clase 01 (2022), `p005`, `00:20:07–00:25:08`) y "los últimos ocho periodos de examen" (Clase 01 (2014), `p008`, `00:35:42–00:40:42`). En 2022 agrega: "Nos repetimos demasiado nosotros en los exámenes" (`p004`, `00:15:05–00:20:07`).
- **Taller y práctico en la clase de 2022.** Si hay que elegir por horario, el docente recomienda el práctico y el taller antes que el teórico (`p005`, `00:20:07–00:25:08`).
- **Dos temas "tramposos" según la Clase 01 (2014):** representación interna de datos e interrupciones (`p002`, `00:05:19–00:10:18`).

> **Fuente (a, oficial; transcripciones de clase):** `MaterialEnEVAYOpenFING/OpenFING/Teorico_2022/2022_clase_01_presentacion_e_introduccion.md` (`p001`–`p007`, `00:00:00–00:35:11`) y `MaterialEnEVAYOpenFING/OpenFING/Teorico_2014/2014_clase_01_introduccion.md` (`p001`–`p008`, `00:00:19–00:40:42`). Trabajé sobre las transcripciones, no sobre los videos.

### 1.5 Enfoque del curso

La Clase 01 (2022) presenta el objetivo de la asignatura con tres ideas (`p001`, `00:00:00–00:05:00`):

1. Manejar conceptos básicos de arquitectura "partiendo de bloques constructivos elementales del microprocesador". El docente aclara que el enfoque es *bottom-up*: se construye a partir de los elementos básicos.
2. Comprender la arquitectura de sistemas y computadoras tomando como base el modelo clásico de von Neumann (la transcripción escribe "Newman").
3. Introducir las arquitecturas avanzadas.

La Clase 01 (2014) enumera los mismos tres objetivos y agrega la distinción entre estrategias *top-down* y *bottom-up*: el curso es *bottom-up*, "de abajo hacia arriba, constructivo" (`p001`, `00:00:19–00:05:19`; `p009`, `00:40:43–00:45:47`).

> **Fuente (a, oficial; transcripciones de clase):** `2022_clase_01_presentacion_e_introduccion.md`, `p001`; `2014_clase_01_introduccion.md`, `p001`–`p002` y `p009`.

---

## 2. Bibliografía del curso

> **Siglas de esta sección**
> - **E/S:** entrada y salida.

| Tipo | Obra | Para el tema "Introducción" |
|---|---|---|
| **Básica** | (1) Notas de Teórico. | El tema 00 no tiene Notas propias. |
| **Complementaria** | (2) Stallings, William (2010). *Computer Organization and Architecture: Designing for Performance*, 8/E. | Sí (columna "Complementaria": `(2, 3)`). |
| **Complementaria** | (3) Bryant, Randal; O'Hallaron, David (2015). *Computer Systems: A Programmer's Perspective*, 3/E. | Sí. |
| **Complementaria** | (4) Mano, M. Morris (1993). *Computer System Architecture*, 3/E. | Para "Introducción", el programa lista `(2, 3)`; Mano figura en otros temas. |

> **Fuente (a, oficial):** `MaterialEnEVAYOpenFING/General/programa-arqcomp-2024_vigente.md`, pág. PDF 5 (sección 6, Bibliografía y tabla por tema). Hennessy y Patterson **no** figuran en el programa.

Para saber qué capítulo de cada libro corresponde a cada módulo, usar `MaterialEnEVAYOpenFING/Bibliografia/README_bibliografia.md`. Para el módulo 00 indica: Stallings Cap. 1 (*Introduction*, pág. impresa 8) y Cap. 2 (*Computer Evolution*, pág. impresa 16); Bryant y O'Hallaron Cap. 1 (pág. 37); Mano sec. 1-1 (pág. 1). En Stallings, la página del visor PDF es aproximadamente la impresa + 23.

Sobre los libros, la Clase 01 (2022) dice que son "libros de consulta" que el docente no recomienda comprar; menciona a Stallings como "quizás uno de los más interesantes", a Tanenbaum como un clásico quizás desactualizado y a Morris Mano por tener mejor desarrollados algunos temas del principio (`p007`, `00:30:10–00:35:11`). La Clase 01 (2014) los presenta como "tres libros recomendados, aparte (...) las notas del curso" (`p009`, `00:40:43–00:45:47`). Tanenbaum **no** figura en la bibliografía del programa vigente.

> **Fuente (a, oficial):** `MaterialEnEVAYOpenFING/Bibliografia/README_bibliografia.md` (mapeo, fila `00`); `2022_clase_01_presentacion_e_introduccion.md`, `p007`; `2014_clase_01_introduccion.md`, `p008`–`p009`. Revisé la fe de erratas de Stallings 8e (`MaterialEnEVAYOpenFING/Bibliografia/COA-Errata/Errata-COA8e-0911.pdf`): no tiene correcciones para las páginas que cito de los Cap. 1 y 2.

---

## 3. Historia de las computadoras

> **Siglas de esta sección**
> - **CTR** (*Computing Tabulating Recording*): empresa que fundó Hollerith.
> - **IBM** (*International Business Machines*): empresa en que se transformó la CTR.
> - **ENIAC** (*Electronic Numerical Integrator and Computer*).
> - **EDVAC** (*Electronic Discrete Variable Automatic Computer*, según la Clase 01 (2014)).
> - **MTBF** (*Mean Time Between Failures*): tiempo medio entre fallas.
> - **CP/M** (*Control Program for Microcomputers*).
> - **DOS** (*Disk Operating System*).
> - **MIPS:** millones de instrucciones por segundo.
> - **RISC** (*Reduced Instruction Set Computer*) y **CISC** (*Complex Instruction Set Computer*).
> - **ARM:** familia de procesadores. La transcripción de la Clase 01 (2022) la expande como "Advanced Risk Machine".

Cómo leer la tabla: cada fila dice lo que afirman las fuentes, no lo que yo sepa de afuera. Las cifras que difieren entre fuentes están en la tabla de discrepancias que sigue a la cronología. Las clases son charlas: los datos de las clases son los que dijo el docente en cada edición.

### 3.1 Cronología

| Hito | Qué dicen las fuentes | Fuente |
|---|---|---|
| **Antes de las máquinas calculadoras** | Herramientas para contar y calcular: el ábaco chino (la Clase 01 (2022) lo ubica unos 1500 años antes de Cristo), el quipu inca (ver discrepancias), la regla de cálculo. En la Clase 01 (2022) se cuenta que la computadora de abordo del Apolo 11 tenía 72 kilobytes de ROM y 4 kilobytes de RAM. La Clase 01 (2014) agrega la Pascaline (1642). | Clase 01 (2022), `p008`–`p009`, `00:35:11–00:45:16`. Clase 01 (2014), `p011`–`p012`, `00:50:50–01:00:52`. |
| **Babbage y la máquina analítica** (siglo XIX) | Se la presenta como la primera máquina programable, programada con tarjetas perforadas (idea tomada del telar de Jacquard). Los diseños eran correctos; no se pudo construir en su época por la falta de precisión mecánica de la industria, y una construcción posterior mostró que los planos eran buenos. **Ada Lovelace** se presenta como la primera programadora (las dos clases mencionan que hay quien lo considera un mito). | Clase 01 (2022), `p009`–`p010`, `00:40:12–00:50:21`. Clase 01 (2014), `p012`–`p013`, `00:55:52–01:05:50`. |
| **Tarjetas perforadas y censo de 1890** | Hollerith crea un sistema de tabulación con tarjetas perforadas para procesar el censo de EE. UU. de 1890 y funda la CTR, con Thomas Watson como presidente. En **1924** la CTR pasa a llamarse IBM. | Clase 01 (2022), `p010`–`p011`, `00:45:18–00:55:20`. Clase 01 (2014), `p014`, `01:05:53–01:10:54`. |
| **Relés: Zuse Z3 y Harvard Mark I** | Se usaron relés, dispositivos de la telefonía en que una corriente controla el paso de otra. **Zuse (1941):** 2600 relés, binaria, punto flotante, 64 palabras de memoria; destruida en un bombardeo en 1944. **Harvard Mark I (1944)**, diseñada por Howard Aiken, de IBM, para Harvard: 3500 relés, decimal, 800 km de cables, 72 palabras de memoria, programable por llaves y tarjetas perforadas. | Clase 01 (2022), `p011`, `00:50:21–00:55:20`. Clase 01 (2014), `p014`–`p015`, `01:05:53–01:15:58`. |
| **Primer bug (Mark I)** | La bitácora de la Mark I registra una polilla en el relé número 70 del panel F, pegada con cinta a la hoja. De ahí viene el término *bug* y, por extensión, *debug*. Las dos clases atribuyen la historia a Grace Hopper y aclaran que hay quien lo discute; lo que se atribuye con seguridad al equipo de la Mark I es haber popularizado el término. Fue un bug de la máquina, no de un programa. | Clase 01 (2022), `p012`, `00:55:22–01:00:24`. Clase 01 (2014), `p015`–`p016`, `01:10:56–01:21:04`. |
| **ENIAC (1945)** | Primera computadora electrónica construida en EE. UU. (válvulas de vacío), desarrollada en la Moore School, Universidad de Pensilvania, para el Ballistic Research Laboratory del Ejército. 18 000 válvulas, 5 millones de conexiones soldadas a mano, 26 m de largo, 30 toneladas, 170 kW, decimal, 5000 sumas por segundo. Se programaba por cables y llaves, no tenía programa almacenado. MTBF de 5,6 horas. Las clases aclaran que la primera computadora electrónica fue Colossus (Bletchley Park, Reino Unido), destruida al terminar la guerra y conocida recién cuando se desclasificó la documentación. | Clase 01 (2022), `p012`–`p013`, `00:55:22–01:05:27`. Clase 01 (2014), `p016`–`p018`, `01:15:58–01:31:10`. Stallings 8e, sec. 2.1, págs. impresas 17–18 (visor 40–41). |
| **Programa almacenado: von Neumann, EDVAC y EDSAC** | La Clase 01 (2022) dice que la Manchester Baby corrió el 21 de junio de 1948 el primer programa almacenado (escrito por Tom Kilburn). La EDVAC se presenta como la primera computadora con programa almacenado construida en EE. UU., basada en el diseño de la ENIAC y en el trabajo de John von Neumann, "considerado el padre de las computadoras modernas"; "entró en servicio en 1951". La Clase 01 (2014) agrega la EDSAC (Universidad de Cambridge), cuyo primer programa se ejecutó en 1949. Ambas son la **primera generación** (válvulas, programa almacenado). Stallings: la idea del programa almacenado se publicó por primera vez en una propuesta de von Neumann de 1945 para la EDVAC. | Clase 01 (2022), `p014`–`p015`, `01:05:27–01:15:30`. Clase 01 (2014), `p018`–`p019`, `01:26:08–01:36:10`. Stallings 8e, sec. 2.1, pág. impresa 18 (visor 41). Notas 13, sec. 13.1, pág. 2. |
| **Segunda generación: transistores** | Las clases ubican la segunda generación en el reemplazo de las válvulas por transistores, con menor consumo, tamaño y costo. La Clase 01 (2014) nombra a la IBM 1401 (1959) y a la PDP-1. Stallings dice que el transistor se inventó en Bell Labs en 1947 y que DEC entregó la PDP-1 en 1957. | Clase 01 (2022), `p015`, `01:10:29–01:15:30`. Clase 01 (2014), `p019`, `01:31:10–01:36:10`. Stallings 8e, sec. 2.1, págs. impresas 25–26 (visor 48–49). |
| **Tercera generación: circuitos integrados, IBM 360** | Un circuito integrado reúne muchos transistores en una pastilla. La **IBM 360 (1964)** se presenta como la máquina más representativa de la tercera generación y la primera para la que se escribió un sistema operativo; el DOS nace en 1966. Stallings: el circuito integrado se inventó en 1958 y la IBM anunció el System/360 en 1964, la primera familia planificada de computadoras. Con la IBM 370 las clases mencionan la virtualización. La Clase 01 (2022) cuenta que la PDP-11 fue la máquina de UNIX y del lenguaje C. | Clase 01 (2022), `p015`–`p016`, `01:10:29–01:20:35`. Clase 01 (2014), `p019`–`p020`, `01:31:10–01:46:14`. Stallings 8e, sec. 2.1, págs. impresas 29 y 31–32 (visor 52 y 54–55). |
| **VAX 11/780** | Evolución a 32 bits de la PDP-11; máquina de referencia de las universidades. Se suponía que ejecutaba un millón de instrucciones por segundo (1 MIPS) y las demás máquinas se medían contra ella. | Clase 01 (2022), `p016`–`p017`, `01:15:30–01:25:35`. Clase 01 (2014), `p020`–`p021`, `01:36:10–01:46:14`. |
| **Microprocesadores** (cuarta generación, según el docente) | Un microprocesador es una computadora (CPU) completa en un chip, lo que habilita la computación personal. Intel: el 4004 (4 bits), luego el 8008 y el 8080 (8 bits). La Altair 8800 (Ed Roberts) popularizó el término *personal computer* y usaba el 8080; para esa máquina se creó CP/M, de Gary Kildall (Digital Research). Las dos clases dicen que no hubo acuerdo claro sobre la "cuarta generación". | Clase 01 (2022), `p017`, `01:20:35–01:25:35`. Clase 01 (2014), `p021`–`p022`, `01:41:11–01:51:13`. Stallings 8e, sec. 2.1, págs. impresas 36–37 (visor 59–60). |
| **Apple II** | Steve Jobs y Steve Wozniak fundan Apple (en el garaje de Jobs). Según el docente, lo que cambió la industria fue la **arquitectura abierta** de la Apple I y la Apple II, con ranuras de expansión y esquemas publicados, que dio origen a fabricantes de clones y de tarjetas de expansión. En la Clase 01 (2022), la empresa se ubica hacia 1975. | Clase 01 (2022), `p018`–`p019`, `01:25:35–01:35:36`. Clase 01 (2014), `p022`, `01:46:14–01:51:13`. |
| **IBM PC (agosto de 1981)** | IBM entra al mercado de computadoras personales: en agosto de 1981 lanza el PC y en el primer mes vende 13 000 unidades. Para competir con Apple adoptó arquitectura abierta y ranuras de expansión, y aparecieron los clones. Eligió a **Intel** como proveedor de microprocesadores y a **Microsoft** para el sistema operativo (PC-DOS) porque Digital Research no quiso vender CP/M. De ahí nace el estándar **Wintel** (Windows + Intel). La Clase 01 (2014) agrega que el IBM PC tenía un microprocesador de 16 bits y 64 KB de memoria ampliables a 256 KB. | Clase 01 (2022), `p019`–`p020`, `01:30:36–01:40:39`. Clase 01 (2014), `p023`–`p024`, `01:51:14–02:01:16`. |
| **RISC y ARM** | Los procesadores RISC aparecen a fines de los 80 como competencia de Intel y quedan relegados a nichos (por ejemplo, servidores). En los 2000, el iPod (2000), el iPhone (2007) y el iPad (2010) usan procesadores ARM; con Android (de Google, sobre un kernel de Linux), la combinación ARM más Android domina el móvil. Las Notas de Teórico agregan que el término RISC lo acuñaron trabajos de Berkeley y Stanford publicados en 1980 y que, por contraposición, el resto de las arquitecturas pasaron a llamarse CISC. | Clase 01 (2022), `p024`–`p025`, `01:55:49–02:02:52`. Notas 13, sec. 13.2.1, pág. 4. |

> **Fuente (a, oficial; transcripciones de clase) y (c, bibliografía):** `MaterialEnEVAYOpenFING/OpenFING/Teorico_2022/2022_clase_01_presentacion_e_introduccion.md` (`p008`–`p025`); `MaterialEnEVAYOpenFING/OpenFING/Teorico_2014/2014_clase_01_introduccion.md` (`p011`–`p027`); `MaterialEnEVAYOpenFING/Temario/09_Maquina_Logica_General/Notas_13_Arquitectura_Von_Neumann_2025_v4.3a.pdf`; Stallings 8e (visor = impresa + 23). Las clases también cubren Lisa, Macintosh, Xerox, Windows y Office (2022: `p021`–`p024`; 2014: `p024`–`p027`); no las tabulo porque no están entre los hitos que se toman para este módulo.

### 3.2 Generaciones según Stallings

Las dos clases numeran las generaciones hasta la cuarta; la Clase 01 (2022) agrega que "esto de las generaciones se dejó de usar hace unos años" (`p017`, `01:20:35–01:25:35`). Stallings da una tabla con fechas aproximadas:

| Generación | Fechas aproximadas | Tecnología |
|---|---|---|
| 1 | 1946–1957 | Tubo de vacío |
| 2 | 1958–1964 | Transistor |
| 3 | 1965–1971 | Integración en pequeña y mediana escala |
| 4 | 1972–1977 | Integración en gran escala |
| 5 | 1978–1991 | Integración en muy gran escala |
| 6 | 1991– | Integración en ultra gran escala |

> **Fuente (c, bibliografía):** Stallings 8e, Tabla 2.2 "Computer Generations", pág. impresa 26 (visor 49). La traducción de las tecnologías es mía. Las clases no usan esta tabla.

### 3.3 Datos que no coinciden entre fuentes

Para estudiar, quedate con lo que dicen las clases del curso; el resto está para que sepas que existe la diferencia. No tengo una fuente que diga cuál es el dato "correcto".

| Dato | Clase 01 (2022) | Clase 01 (2014) | Otras fuentes |
|---|---|---|---|
| Año de la ENIAC | 1945 (`p012`) | 1945 (`p016`) | Notas 13, sec. 13.1, pág. 2: 1946. Stallings, pág. impresa 18: completada en 1946. |
| Consumo de la ENIAC | 170 kW (`p012`) | 170 kW (`p016`) | Stallings, pág. impresa 18: 140 kW. |
| EDVAC | "Entró en servicio en 1951" (`p015`) | 1951 (`p019`) | Notas 13, sec. 13.1, pág. 2: propuesta de von Neumann de 1945, máquina terminada en 1949. Stallings, pág. impresa 18: propuesta de 1945. |
| Intel 4004 | 1970 (`p017`) | 1970 (`p021`) | Stallings, pág. impresa 36: 1971. |
| PDP-1 | No da el año. | 1959 (`p019`) | Stallings, pág. impresa 26: 1957. |
| IBM 370 | Sucesora de la 360; virtualización "en 1972, por ahí 73" (`p016`) | "del 73" (`p020`) | Stallings, págs. impresas 9–10: la arquitectura System/370 se introdujo en 1970. |
| Primera computadora de la Facultad (IBM 360 modelo 44) | Película de 1969 "cuando llegó la máquina" (`p016`) | Adquirida en 1968 (`p020`) | Sin otra fuente. |
| Quipu | "2.500 años antes de Cristo", Imperio Inca (`p008`) | "después de Cristo" (`p011`) | Sin otra fuente. |
| CTR | Renombrada IBM en 1924 (`p011`); no da el año de fundación. | La CTR se crea en 1896; IBM en 1924 (`p014`). | Sin otra fuente. |

Además hay años de las transcripciones automáticas que no uso porque son incoherentes con el orden cronológico que cuenta el propio docente: la IBM 1401 aparece como "1859" en la Clase 01 (2022) (`p015`); la Altair 8800 como "1964" en las dos clases (2022: `p017`; 2014: `p021`); y Apple como "1965" en la Clase 01 (2014) (`p022`). Sin los videos no puedo decir qué dijo realmente el docente.

---

## 4. Arquitectura frente a organización y bloques de von Neumann (anticipo)

> **Siglas de esta sección**
> - **CPU** (*Central Processing Unit*): unidad central de proceso.
> - **E/S:** entrada y salida.
> - **ALU** (*Arithmetic Logic Unit*): unidad aritmético-lógica.

Este tema se desarrolla en los módulos **09 (Máquina Lógica General / Arquitectura von Neumann)** y **10 (CPU)**. Acá va solo lo que hace falta para la pregunta del examen de diciembre de 2013 (Parte III).

### 4.1 Arquitectura y organización

| Criterio | Arquitectura | Organización |
|---|---|---|
| **Definición** (Stallings, sec. 1.1, pág. impresa 9; traducción propia) | Atributos del sistema **visibles para el programador**; dicho de otra forma, los que tienen un impacto directo en la ejecución lógica de un programa. | Las **unidades operacionales y sus interconexiones** que realizan las especificaciones de la arquitectura. |
| **Definición** (solución oficial, examen dic. 2013, P3) | "El conjunto de recursos visibles para el programador (por ejemplo set de instrucciones, set de registros, mecanismo de interrupciones, etc)". | "La forma en que se implementa en hardware una Arquitectura". |
| **Definición** (Notas 13, sec. 13.1, pág. 2) | — | Se la menciona como "los circuitos lógicos (la organización) que implementan la arquitectura". |
| **Ejemplos** (Stallings, pág. impresa 9) | El repertorio de instrucciones, la cantidad de bits que representan cada tipo de dato, los mecanismos de E/S y las técnicas de direccionamiento de memoria. | Detalles de hardware transparentes al programador: señales de control, interfaces entre la computadora y los periféricos, tecnología de memoria usada. |
| **Ejemplo de la multiplicación** (Stallings, pág. impresa 9) | Que la computadora tenga o no una instrucción de multiplicar es una decisión de **arquitectura**. | Que esa instrucción se implemente con una unidad multiplicadora especial o con el uso repetido de la unidad de suma es una decisión de **organización**. |
| **Familias de máquinas** (Stallings, págs. impresas 9–10) | Un fabricante ofrece una familia de modelos con la misma arquitectura. | Los modelos de la familia difieren en organización y, por eso, en precio y desempeño. La arquitectura System/370 (introducida en 1970) se mantuvo con nuevos modelos para proteger la inversión de los clientes en software. |

> **Fuente (a, oficial):** `MaterialEnEVAYOpenFING/Temario/09_Maquina_Logica_General/Notas_13_Arquitectura_Von_Neumann_2025_v4.3a.pdf`, sec. 13.1, pág. 2; `MaterialEnEVAYOpenFING/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2013/solExArqComp20131223.pdf`, pág. 2 (solución oficial de P3). **(c, bibliografía):** Stallings 8e, sec. 1.1, págs. impresas 9–10 (visor 32–33), con la definición traducida por mí; la fe de erratas no la modifica. Los tres textos coinciden en lo esencial: arquitectura es lo visible para el programador y organización es cómo se implementa.

Dónde difiere Stallings de las Notas: Stallings agrega que en las microcomputadoras la relación entre arquitectura y organización es muy estrecha, porque los cambios de tecnología influyen en la organización y también llevan a arquitecturas más complejas (pág. impresa 10). Las Notas 13 y la solución de 2013 no tratan ese punto.

### 4.2 Los bloques de von Neumann

Según las Notas de Teórico, una arquitectura de von Neumann tiene **tres bloques constructivos básicos**: la CPU, la Memoria y la Entrada/Salida, interconectados por un bus que tiene líneas de datos, de dirección y de control.

| Bloque | Función (Notas 13, sec. 13.1, pág. 2) |
|---|---|
| CPU | Se encarga de ejecutar los programas. |
| Memoria | Almacena el programa (conjunto de instrucciones ordenado lógicamente) y los datos (operandos y resultados). |
| Entrada/Salida | Comunica el computador con el mundo exterior (usuarios y otras computadoras). |

```text
        +-----+      +-----+      +-----+
        | CPU |      | MEM |      | E/S |      MEM = Memoria
        +--+--+      +--+--+      +--+--+
           |            |            |
   ========+============+============+=======  Bus (datos, direcciones, control)
```

> **Fuente (a, oficial):** `Notas_13_Arquitectura_Von_Neumann_2025_v4.3a.pdf`, sec. 13.1, pág. 2. El esquema es mío, hecho a partir de los tres bloques y el bus que describe el texto de esa página. **(c, bibliografía, para contrastar):** Stallings 8e, sec. 1.1, pág. impresa 9.

Qué hay dentro de la CPU (ALU, unidad de control, banco de registros: Notas 13, pág. 3) y qué elementos caracterizan una arquitectura particular (set de instrucciones, formato de instrucción, set de registros, modos de direccionamiento, manejo de la E/S y manejo de interrupciones: Notas 13, sec. 13.2, págs. 3–4) se trabaja en los módulos 09 y 10. Lo menciono porque el examen de diciembre de 2013 pide "tres elementos" y la solución oficial nombra tres de esos seis.

---

# Parte II: Cómo responder preguntas de este tema

> **Siglas de esta sección**
> - **E/S:** entrada y salida.

El tema 00 se pregunta en examen solo a través de la distinción **Arquitectura / Organización** (más la caracterización de von Neumann). No hay ejercicios de cuentas ni de código en este módulo. El método sale de cómo estructura la respuesta la cátedra en la solución oficial del examen de diciembre de 2013.

### Ejemplo resuelto: Examen diciembre 2013, Pregunta 3

> **Origen:** Examen de Arquitectura de Computadoras, 23 de diciembre de 2013, Pregunta 3. `MaterialEnEVAYOpenFING/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2013/solExArqComp20131223.pdf`, letra en la pág. 1 y solución oficial en la pág. 2. La letra completa está en la Parte III y la solución, transcrita, en el Anexo S.

La pregunta tiene **dos pedidos** y la solución oficial los contesta en ese orden, en dos párrafos cortos:

| Paso | Qué pide la letra | Qué hace la solución oficial |
|---|---|---|
| 1 | "Explique la diferencia entre Arquitectura y Organización" | Define **Arquitectura** como el conjunto de recursos visibles para el programador, con tres ejemplos entre paréntesis (set de instrucciones, set de registros, mecanismo de interrupciones). |
| 2 | (idem) | Define **Organización** en una frase, por contraposición: cómo se implementa en hardware una Arquitectura. |
| 3 | "Describa tres elementos que permitan diferenciar dos arquitecturas Von Neumann diferentes" | Nombra **exactamente tres**: set de instrucciones, set de registros y mecanismo de interrupciones. Son los mismos tres que dio como ejemplos en el paso 1 ("Como fue mencionado arriba"). |

Cómo se traduce esto en un método para este tipo de pregunta (**(b) lectura propia de la solución oficial**, no una regla publicada por la cátedra):

1. **Contestá cada pedido de la letra por separado y en orden.** La solución oficial no mezcla la parte de arquitectura/organización con la de los tres elementos.
2. **Definí con la palabra clave que usa el curso.** Arquitectura: "visible para el programador". Organización: "cómo se implementa". Las Notas 13 (pág. 2) y Stallings (pág. impresa 9) usan la misma distinción.
3. **Acompañá la definición de Arquitectura con ejemplos concretos.** La solución oficial los pone entre paréntesis. Ejemplo de Stallings para las dos caras (c): que exista una instrucción de multiplicar es de arquitectura; cómo se la implementa es de organización.
4. **Si la letra pide una cantidad, da esa cantidad.** La letra de 2013 dice "tres elementos" y la solución nombra tres. En cambio, la solución oficial de 2025 (Anexo S) enumera seis cuando la letra pide tres: el documento no dice si hace falta dar todos los elementos o alcanza con tres, así que ante la duda describí bien los tres que pide la letra. Sobre los criterios de corrección en general, ver la Sección 1.4 (errores leves y graves).
5. **Para "describa tres elementos", usá la lista de las Notas 13, sec. 13.2.** Los seis elementos son: set de instrucciones, formato de instrucción, set de registros, modos de direccionamiento, manejo de la E/S y manejo de interrupciones. Elegí los que sepas describir.

**Errores frecuentes.** No encontré en los archivos del repositorio una fuente que liste los errores frecuentes en esta pregunta. No los invento: ver "Faltantes".

---

# Parte III: Ejercicios para hacer

> **Siglas de esta sección**
> - **E/S:** entrada y salida.

Solo la letra, copiada literal del PDF, sin solución. Las soluciones están en el Anexo S.

### Ejercicio 1: Examen diciembre 2013, Pregunta 3 (completa)

> **Origen:** Examen de Arquitectura de Computadoras, período diciembre 2013, 23 de diciembre de 2013, Pregunta 3. `MaterialEnEVAYOpenFING/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2013/solExArqComp20131223.pdf`, pág. 1. Solución: Anexo S.1.

> Explique la diferencia entre Arquitectura y Organización de una computadora. Describa tres elementos que permitan diferenciar dos arquitecturas Von Neumann diferentes.

### Ejercicio 2: Examen diciembre 2025, Pregunta 3 a)

> **Origen:** Examen de Arquitectura de Computadoras, 15 de diciembre de 2025, Pregunta 3, ítem a) (solo la parte de caracterizar von Neumann; el ítem b), sobre Harvard, no se copia acá). `MaterialEnEVAYOpenFING/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2025/solExAC202512.pdf`, pág. 1. Solución: Anexo S.2.

> a) Describa tres elementos que permiten caracterizar una Arquitectura von Neumann.

### Referencia cruzada: otras preguntas sobre von Neumann (se trabajan en los módulos 09 y 10)

No las trabajo en este módulo. Las listo para que sepas dónde están. Son preguntas de los módulos 09 y 10.

| Evaluación | Pregunta | Archivo (carpeta `MaterialEnEVAYOpenFING/Pruebas_anteriores/`) | Páginas |
|---|---|---|---|
| Examen julio 2012 | P1 | `Letras y soluciones - Exámenes Anteriores-20261125/2012/solExAC20120723.pdf` | letra pág. 1; solución pág. 3 |
| Examen diciembre 2014 | P3 | `Letras y soluciones - Exámenes Anteriores-20261125/2014/letExAC201412.pdf` (letra) y `.../2014/solExAC201412.pdf` (solución) | letra pág. 1; solución pág. 3 |
| Examen julio 2015 | P1 | `Letras y soluciones - Exámenes Anteriores-20261125/2015/solExAC201507.pdf` | letra pág. 1; solución pág. 3 |
| Parcial 2018 | P1 | `Letras y soluciones - Parciales Anteriores-20261125/solParcial2018.pdf` | pág. 1 |
| Simulacro del primer parcial 2024 | P1 | `Letras y soluciones - Parciales Anteriores-20261125/2024/simulacro_primer_parcial_2024.pdf` | solución pág. 4 según el inventario |
| Parcial 2021 | P4 | `Letras y soluciones - Parciales Anteriores-20261125/solParcial2021.pdf` | págs. 4–5 según el inventario |

> **Verificación hecha para esta tabla:** comprobé que los archivos existen y que mencionan a von Neumann en las páginas indicadas para los exámenes de 2012, 2014 y 2015 y para el parcial de 2018. Los números de pregunta y las páginas del simulacro 2024 y del parcial 2021 vienen del inventario del explorador y no los releí.

**Faltante:** para historia de las computadoras no hay ninguna pregunta de parcial o examen en los archivos (ver "Faltantes"), por lo que esta parte no tiene ejercicios sobre ese tema.

---

# Anexo S: Soluciones

> **Siglas de esta sección**
> - **E/S:** entrada y salida.
> - **CPU:** unidad central de proceso.

### S.1 Examen diciembre 2013, Pregunta 3 — **(a) oficial**

> **Fuente (a, oficial):** `MaterialEnEVAYOpenFING/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2013/solExArqComp20131223.pdf`, pág. 2. Transcripción literal del PDF (el texto extraído del PDF tiene un salto de línea en medio de oraciones; los uní).

> **Respuesta:** La Arquitectura de una Computadora, es el conjunto de recursos visibles para el programador (por ejemplo set de instrucciones, set de registros, mecanismo de interrupciones, etc). La Organización, por otro lado, refiere a la forma en que se implementa en hardware una Arquitectura.
>
> Como fue mencionado arriba, tres elementos que diferencian dos arquitecturas Von Neumann entre sí, son: el Set de Instrucciones, el Set de Registros, y el mecanismo de interrupciones utilizado.

Control propio (c): coincide con Stallings 8e, pág. impresa 9, y con Notas 13, pág. 2 y págs. 3–4, que incluyen esos tres elementos entre los seis que caracterizan a una arquitectura.

### S.2 Examen diciembre 2025, Pregunta 3 a) — **(a) oficial**

> **Fuente (a, oficial):** `MaterialEnEVAYOpenFING/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2025/solExAC202512.pdf`, págs. 3–4 ("Solución Pregunta 3", ítem a). Transcripción del PDF; no copio el ítem b).

> a) Los elementos que permiten caracterizar a una arquitectura von Neumann son:
> - Set de Instrucciones: la cantidad de instrucciones disponibles y la calidad y complejidad de las operaciones implementadas en el hardware de la CPU.
> - Formato de Instrucción: la forma en que se codifican las instrucciones.
> - Set de Registros: la cantidad de registros disponibles al programador, así como la función que pueden cumplir (ej: origen o destino de operaciones, almacenamiento de direcciones de operandos).
> - Modos de Direccionamiento: formas de generar las direcciones para hallar los operandos o almacenar los resultados de las operaciones.
> - Manejo de la Entrada/Salida: forma de comunicación con los "periféricos" (dispositivos que implementan la interacción con el mundo exterior).
> - Manejo de Interrupciones: forma de invocar, priorizar y configurar interrupciones.

Observación (c, propia, verificada): la letra pide tres elementos y la solución oficial lista seis. Los seis coinciden con la lista de Notas 13, sec. 13.2, págs. 3–4, y los tres de la solución de 2013 (set de instrucciones, set de registros, interrupciones) están entre ellos. El documento no aclara si la corrección exige los seis o alcanzan tres.

---

# Anexo A: Siglas de este documento

| Sigla | Significado | Fuente de la expansión |
|---|---|---|
| **ALU** | *Arithmetic Logic Unit*: unidad aritmético-lógica | Notas 13, pág. 3 |
| **ARM** | Familia de procesadores; la transcripción de la Clase 01 (2022) la expande como "Advanced Risk Machine" | Clase 01 (2022), `p024` |
| **CISC / RISC** | *Complex / Reduced Instruction Set Computer* | Notas 13, sec. 13.2.1, pág. 4 |
| **CP/M** | *Control Program for Microcomputers* | Clase 01 (2022), `p017` |
| **CPU** | *Central Processing Unit*: unidad central de proceso | Notas 13, pág. 2 |
| **CTR** | *Computing Tabulating Recording* | Clase 01 (2022), `p010` |
| **DOS** | *Disk Operating System* | Clase 01 (2022), `p015` |
| **E/S** | Entrada/Salida | Notas 13, pág. 2 |
| **EDSAC** | Computadora de la Universidad de Cambridge; las fuentes de este módulo no expanden la sigla | Clase 01 (2014), `p019` |
| **EDVAC** | *Electronic Discrete Variable Automatic Computer* (Clase 01 (2014), `p018`); Stallings la escribe *Electronic Discrete Variable Computer* | Clase 01 (2014); Stallings 8e, pág. impresa 18 |
| **ENIAC** | *Electronic Numerical Integrator and Computer* | Clase 01 (2014), `p016`; Stallings 8e, pág. impresa 17 |
| **EVA** | Entorno de la facultad; las fuentes no lo expanden | Clase 01 (2022), `p005` |
| **IBM** | *International Business Machines* | Clase 01 (2022), `p011` |
| **MIC-1** | Micro-arquitectura de ejemplo que mencionan las preguntas frecuentes (las fuentes de este módulo no la expanden) | Preguntas frecuentes |
| **MIPS** | Millones de instrucciones por segundo ("un MIPS") | Clase 01 (2022), `p017` |
| **MTBF** | *Mean Time Between Failures*: tiempo medio entre fallas | Clase 01 (2014), `p017` |
| **PC** | *Personal Computer*: computadora personal | Clase 01 (2022), `p017` |
| **ROM / RAM** | Memoria de solo lectura / de acceso aleatorio. Se mencionan en el dato del Apolo 11; el curso las trata en el módulo 06 | Clase 01 (2022), `p009` |
| **Wintel** | Estándar Windows + Intel | Clase 01 (2022), `p020` |

---

# Anexo B: Registro de fuentes

Rutas relativas a la raíz del repositorio. Comprobé que cada archivo existe.

| Ruta | Tipo | Dónde se usa |
|---|---|---|
| `MaterialEnEVAYOpenFING/General/programa-arqcomp-2024_vigente.pdf` y `.md` | (a) programa vigente | Portada, 1.1, 1.2, 2 (págs. PDF 1–7) |
| `MaterialEnEVAYOpenFING/General/ObjetivosdeaprendizajeArquitectura2026.pdf` y `.md` | (a) objetivos 2026 | Portada (pág. PDF 3) |
| `MaterialEnEVAYOpenFING/General/preguntas_frecuentes_entre_version_anterior_y_vigente.md` | (a) preguntas frecuentes (11/09/2026) | 1.2, 1.3 |
| `MaterialEnEVAYOpenFING/General/formato_clases_2026.md` | (a) | 1.2, 1.3 |
| `MaterialEnEVAYOpenFING/General/cronograma_2026.md` | (a) | 1.3 |
| `MaterialEnEVAYOpenFING/OpenFING/Teorico_2022/2022_clase_01_presentacion_e_introduccion.md` | (a) transcripción, Clase 01 (2022) | 1.4, 1.5, 2, 3 |
| `MaterialEnEVAYOpenFING/OpenFING/Teorico_2014/2014_clase_01_introduccion.md` | (a) transcripción, Clase 01 (2014) | 1.4, 1.5, 2, 3 |
| `MaterialEnEVAYOpenFING/Temario/00_Introducción_al_curso/introducci_n.md` | (a) índice del tema (solo enlaces) | Portada |
| `MaterialEnEVAYOpenFING/Temario/09_Maquina_Logica_General/Notas_13_Arquitectura_Von_Neumann_2025_v4.3a.pdf` | (a) Notas de Teórico | 3, 4 (págs. 2–4) |
| `MaterialEnEVAYOpenFING/Pruebas_anteriores/indice_por_temas_parciales_examenes.md` | (a) | Portada |
| `MaterialEnEVAYOpenFING/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2013/solExArqComp20131223.pdf` | (a) examen con solución | Partes II y III, Anexo S |
| `MaterialEnEVAYOpenFING/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2025/solExAC202512.pdf` | (a) examen con solución | Parte III, Anexo S |
| `MaterialEnEVAYOpenFING/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2012/solExAC20120723.pdf` | (a) referencia cruzada | Parte III |
| `MaterialEnEVAYOpenFING/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2014/letExAC201412.pdf` y `.../2014/solExAC201412.pdf` | (a) referencia cruzada | Parte III |
| `MaterialEnEVAYOpenFING/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2015/solExAC201507.pdf` | (a) referencia cruzada | Parte III |
| `MaterialEnEVAYOpenFING/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2018.pdf` | (a) referencia cruzada | Parte III |
| `MaterialEnEVAYOpenFING/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2024/simulacro_primer_parcial_2024.pdf` | (a) referencia cruzada | Parte III |
| `MaterialEnEVAYOpenFING/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2021.pdf` | (a) referencia cruzada | Parte III |
| `MaterialEnEVAYOpenFING/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` | (c) bibliografía complementaria | 3, 4 (págs. impresas 9–10, 17–18, 25–26, 29, 31–32, 36–37) |
| `MaterialEnEVAYOpenFING/Bibliografia/COA-Errata/Errata-COA8e-0911.pdf` | (c) fe de erratas | 2 |
| `MaterialEnEVAYOpenFING/Bibliografia/README_bibliografia.md` | (a) mapeo de bibliografía | 2 |

---

# Faltantes

**Se sacó del módulo anterior por no tener respaldo en las fuentes del tema:**

| Qué se sacó | Por qué |
|---|---|
| **"La máquina multinivel"** (antigua sec. 1.2, con el diagrama de seis niveles) | No está en ningún material del curso ni en la bibliografía del programa. En las dos clases 01 no aparece la palabra "multinivel" (lo verifiqué con búsqueda de texto). La Clase 01 (2022), `p007`, solo nombra a Tanenbaum como libro de consulta, y Tanenbaum no figura en la bibliografía del programa. |
| **"Por qué las computadoras son binarias / principio de falla física"** (antigua sec. 2.3) | Pasa al módulo 01, donde lo respaldan la Clase 02 (2014), `p001`–`p002`, y la Clase 02 (2022), `p002`. En este módulo no se desarrolla; la remisión está en esta línea. |
| Contenido de Morris Mano Cap. 1.1 (matiz "tripartito" de arquitectura, "límite de velocidad" de von Neumann, ejemplo de la tira de 7 bits), Bryant y O'Hallaron Cap. 1 (cadena de traducción, abstracciones del sistema operativo, jerarquía de memoria), Ley de Amdahl, y las "cuatro funciones" y el diagrama de bloques de Stallings Cap. 1 y 3 | Las fuentes definidas para este módulo son el programa, General/, las clases 01 y los libros solo para historia y para arquitectura/organización. No volví a verificar esos pasajes en esta revisión, así que no los dejo afirmados. Si se quieren recuperar, hay que releer cada página antes. |
| Tabla de hitos del módulo anterior (Quipu, Anticitera, Colossus, IBM 1401, PDP-1, UNIX, Lisa, etc.) y sus marcas de tiempo | Rehice la cronología desde cero leyendo las dos transcripciones completas, con la marca de tiempo de cada bloque. No comparé una por una las marcas del módulo anterior. Los hitos respaldados volvieron a entrar; los que no están (Anticitera, Space Invaders, Lisa y demás) quedan fuera de la tabla. |
| Hoja de ruta de la asignatura (diagrama de temas 00 a 15) | Era un resumen propio, sin fuente en el programa; el temario vigente está en la Sección 1.1. |
| Datos de la Facultad de Ingeniería en la Clase 01 (2022): fecha de llegada de la IBM 360 modelo 44 | No los tabulo como hito; queda registrada en 3.3 la discrepancia entre 1968 y 1969. |

**No se pudo verificar:**

- Que la Clase 02 (2014), `p001`–`p002`, y la Clase 02 (2022), `p002`, respalden "por qué binarias": lo tomé de la indicación de la tarea y no abrí esas clases; el módulo 01 tiene que verificarlo.

- Trabajé sobre **transcripciones automáticas** de las clases, no sobre los videos. Hay errores evidentes de transcripción (ver 3.3) y no puedo decir qué dijo exactamente el docente en esos pasajes.
- Del programa vigente verifiqué contra la imagen del PDF solo la pág. 6. Las demás páginas citadas (1–5 y 7) las tomé de la transcripción `programa-arqcomp-2024_vigente.md`. Los objetivos 2026 los tomé de `ObjetivosdeaprendizajeArquitectura2026.md`, sin comparar con el PDF.
- La afirmación "la historia nunca se preguntó entre 2011 y 2026" se apoya en el inventario del explorador del 2026-11-25 y en que el índice oficial por temas no tiene fila para Introducción. No repetí la lectura de todos los exámenes y parciales.
- De la referencia cruzada de la Parte III, los números de pregunta y de página del simulacro 2024 y del parcial 2021 vienen del inventario y no los releí.
- No hay forma de decidir con las fuentes del repositorio cuál de las fechas discrepantes de 3.3 es la correcta. El dato de las clases es el que dijo el docente; el de Stallings y el de las Notas 13 es el de esos textos.
- No verifiqué la expansión de EDSAC, EVA ni MIC-1: las fuentes del módulo no las dan.

**No hay material en los archivos para:**

- Preguntas de parcial o examen sobre historia de las computadoras: no existen en 2011–2026. No inventé ninguna.
- Errores frecuentes al responder "Arquitectura frente a Organización": ningún archivo del repositorio los lista.
- Más preguntas sobre arquitectura frente a organización además de la P3 de diciembre de 2013 (las demás preguntas de la Parte III son sobre von Neumann).
- Notas de Teórico propias del tema 00 (no existen).
- Video de OpenFING con ejercicios resueltos para este tema (no hay).
