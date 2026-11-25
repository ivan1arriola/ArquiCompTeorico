# Contexto del Proyecto y Metodología

## 1. Contexto académico

- **Asignatura:** Arquitectura de Computadoras — Instituto de Computación (InCo), Facultad de Ingeniería (FING), Universidad de la República (UdelaR), Uruguay.
- **Objetivo de aprendizaje:** Comprender la asignatura desde cero y en profundidad (fundamentos conceptuales, arquitectura interna, ejecución paso a paso de instrucciones, diagramas, código y resolución autónoma de problemas de parcial y examen), evitando la memorización superficial.
- **Caso de estudio transversal propio:** Laboratorio 1 (**MOAB — Manejador y Ordenador de Árboles de Búsqueda**), repositorio `ivan1arriola/Lab1_ArquitecturaDeComputadoras2023`, clonado intacto en [`../Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/`](../Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/).

---

## 2. Metodología de enseñanza preferida

1. **Partir de los fundamentos** sin dar por sabidos términos o mecanismos previos sin explicarlos.
2. **Explicar cada término técnico** y acompañar con **ejemplos concretos**, **diagramas ASCII** o esquemas.
3. **Trazar la ejecución paso a paso** en assembler 8086 (qué cambia en registros, banderas, pila y memoria en cada instrucción).
4. **Conectar teoría con implementación**, vinculando las notas/clases del curso con el código real de MOAB en `obligatorio.asm` y `obligatorio.cpp`.
5. **Proponer ejercicios de verificación** (estilo parcial/taller) indicando siempre su origen exacto.
6. **Profundidad sobre brevedad:** no recortar explicaciones importantes.
7. **Diseño didáctico fundamentado:** aplicar el [Marco didáctico v4](MARCO_DIDACTICO_V4.md) en el piloto 01. Sus fundamentos, secuencia, plantilla, rúbrica y criterios de aceptación constituyen la referencia pedagógica; no es necesario duplicarlos aquí.
8. **Aprendizaje progresivo:** activar saberes previos, explicar de lo conocido a lo nuevo, integrar visuales pertinentes, formalizar y justificar, practicar con apoyos decrecientes, recuperar sin mirar y transferir a tareas del curso.
9. **Tres niveles de profundidad:** esencial, comprensión profunda y profundización complementaria. La trazabilidad se conserva; las citas repetidas y el detalle documental secundario se trasladan a anexos sin perder su vinculación con las afirmaciones.

---

## 3. Convenciones editoriales heredadas del Estilo v3 y vigentes en v4

Para los módulos de `Material_Estudio_Personalizado/`. Estas convenciones siguen vigentes en el piloto v4, complementadas por el [marco didáctico](MARCO_DIDACTICO_V4.md). La adopción documental no equivale a una migración ya realizada.  El `Estilo v3` reemplaza al `Estilo v2` del 24/11/2026: mantiene lo que seguía vigente (idioma, trazabilidad, prioridad de fuentes, código y cuentas en bloques aparte) y cambia la regla de prosa, la de diagramas, la de siglas y la de origen de los ejercicios, y suma las reglas de índices, avisos temporales, enriquecimiento, visuales, bloques que no se cortan y destacado de lo preguntado.

### 3.1 Contenido y redacción

- **Idioma:** español rioplatense; términos técnicos en inglés cuando el curso los usa así.
- **Prosa desarrollada:** las explicaciones se escriben en **párrafos bien desarrollados, divididos por unidad de sentido cuando la complejidad lo requiera** que explican el razonamiento: el porqué, no solo el qué. Las tablas y los diagramas apoyan el texto; no lo reemplazan. Queda sin efecto la regla de v2 de "formato visual sobre prosa" y de evitar la prosa larga. En v4 no se impone una longitud fija: evitar tanto la fragmentación telegráfica como la acumulación de ideas que dificulta la comprensión.
- **No se inventa nada:** no hay preguntas, ejercicios, ejemplos ni datos propios. Todo sale de un archivo del repo y lleva su ruta (coherente con la sección "Estructura del material final" de `CLAUDE.md`). Se elimina el origen "Práctica propia" que admitía v2. Si para un tema no hay material, se anota que falta.
- **Trazabilidad de ejercicios:** todo ejercicio indica su origen exacto (por ejemplo: *"Segundo parcial 2024 · Pregunta 2"*, *"Práctico 08 (2023) · Ejercicio 3"*, *"Examen julio 2024 · Ejercicio 3"*) y el archivo.
- **Sin avisos temporales:** no se copian los avisos atados a una fecha que aparecen en los PDF o páginas de origen: anuncios del EVA, fechas de un "parcial de hoy", plazos de entrega, cambios de salón, "esta semana", etc. Solo entra contenido duradero del curso. Si un dato mezcla contenido duradero con un aviso, se toma solo lo duradero.
- **Fecha de última revisión:** el frontmatter YAML de cada módulo de `Material_Estudio_Personalizado/` lleva el campo `ultima_revision: "AAAA-MM-DD HH:MM (UTC−3)"`, con la fecha y hora (horario de Uruguay) de su última revisión. Se actualiza cada vez que se revisa o cambia el contenido del archivo. Reemplaza al viejo campo `fecha:`: si un archivo todavía tiene `fecha:`, se renombra a `ultima_revision:` la próxima vez que se toque. La hora se obtiene con `date "+%Y-%m-%d %H:%M"`. El reloj de la máquina ya está en hora de Montevideo; no se debe usar `TZ=America/Montevideo` en Git Bash, porque ahí devuelve UTC (3 horas de más).

### 3.2 Enriquecimiento y fuentes identificadas

Los módulos se enriquecen con: Notas de Teórico, comentarios del docente en las clases (OpenFING, con clase, año y marca de tiempo), extractos de libros (Stallings, Bryant, Mano; Hennessy & Patterson marcado como fuera del programa), soluciones oficiales de parciales y exámenes, talleres, prácticos y material no oficial de estudiantes. **Quedan excluidas** las guías de `Material_Curso/Material_Complementario_No_Oficial/Guia_Segundo_Parcial_2026/` (generadas con IA, con datos inventados). Cada dato dice de dónde salió. Para que se reconozcan a simple vista, se usan estos recuadros:

| Origen | Recuadro |
|---|---|
| Contenido corriente | `> **Fuente (...):** archivo exacto, página o marca de tiempo` |
| Comentario del docente | ``> **Lo que dijo el docente — Clase NN (AAAA), pNNN `hh:mm:ss`:** ...`` (la marca de tiempo va entre comillas invertidas) |
| Libro | `> **Del libro — Stallings 8e, sec. X, pág. impresa N:** ...` (igual con Bryant y Mano; H&P se marca "fuera del programa") |
| Material no oficial | `> **Material no oficial — <archivo>, pág. N:** ...` (siempre rotulado como no oficial) |
| Lo preguntado | `> **⚑ Preguntado en:** ...` (ver 3.6) |

Toda referencia a una clase lleva su año. Si un libro contradice al curso, manda el curso y la diferencia se anota.

### 3.3 Índices con hipervínculos

El documento abre con un **índice general** y **cada parte** (Parte I Teoría, Parte II Cómo resolver, Parte III Ejercicios, Anexo de soluciones) abre con su **propio índice de secciones**. Todos los índices son enlaces de ancla de Markdown, por ejemplo `[1.2 Conversión de enteros](#12-conversión-de-enteros)`. Cada ancla tiene que coincidir con el título real (minúsculas, espacios como guiones, sin puntuación salvo los guiones); al terminar un módulo se verifica que no haya anclas rotas.

### 3.4 Visuales

- **Visual con finalidad didáctica:** toda explicación para la cual un visual aporte comprensión lleva uno: diagrama de circuito, máquina de estados, tabla de verdad, tabla, diagrama de bloques o de flujo, mapa de memoria, diagrama de pila, diagrama de ciclos de pipeline, cronograma, mapa de Karnaugh, etc. El visual sale de una fuente o se basa en una y la cita. Nunca se inventan.
- **Diagramas obligatorios donde el tema los pide:** circuitos (compuertas, bloques combinacionales, flip-flops, organización de ROM y RAM), máquinas de estado (Mermaid `stateDiagram-v2`, con las etiquetas Mealy o Moore tal como las usa la fuente) y tablas de verdad (tablas Markdown). Los circuitos se dibujan con Mermaid o con ASCII dentro de bloques ` ```text `. Si el diagrama se dibujó acá a partir de un texto de la fuente (y no es una figura copiada), se rotula como tal.
- **Tipo de visual declarado:** como el `.md` es la maqueta del PDF o EPUB, cada visual va precedido de una línea que declara su tipo y contenido:

      > **Visual — <tipo>:** <qué muestra y de qué fuente sale>

  Los tipos válidos son: diagrama de circuito, máquina de estados, tabla de verdad, mapa de Karnaugh, tabla, diagrama de bloques, flujo, mapa de memoria, diagrama de pila, diagrama de ciclos (pipeline), cronograma/timing, código. Si el visual no se puede dibujar en Markdown (por ejemplo, una figura de un PDF), la línea indica qué figura (archivo y página) hay que reproducir en el documento final.

### 3.5 Código, cuentas y bloques que no se cortan

- **Código y cuentas en bloques aparte:** el código assembler (8086) y el código C van siempre en bloques cercados con etiqueta de lenguaje (` ```asm `, ` ```c `), bien formateados e indentados, sin líneas cortadas. En assembler, un comentario por línea, al estilo de `obligatorio.asm` en `Lab1_ArquitecturaDeComputadoras2023`. Las cuentas también van en bloques propios, nunca dentro de un párrafo.
- **Código nunca comprimido en una línea:** toda estructura con más de un elemento (struct, registro, inicializador de arreglo, objeto, llamada o definición de función con cuerpo, if/else, bucle, switch, varias instrucciones) se escribe con un elemento o sentencia por línea, con indentación y con las llaves de apertura y cierre en líneas propias. Ejemplo:

  ```c
  // Mal
  struc { parte1: a, parte 2: b }

  // Bien
  struc {
      parte 1: a,
      parte 2: b
  }
  ```
- **Bloques que no se cortan:** en el PDF final un bloque de contenido no puede partirse entre páginas. En el `.md` cada bloque atómico (una definición con su explicación, un visual con su declaración y su epígrafe, un bloque de código con su comentario, un recuadro "Preguntado", un paso de una solución) va envuelto en `<div class="bloque">` … `</div>`, con una línea en blanco después de la apertura y otra antes del cierre para que el Markdown de adentro se renderice:

  ```text
  <div class="bloque">

  > **Visual — tabla de verdad:** ...

  | A | B | S |
  |---|---|---|

  </div>
  ```

  La compilación del PDF debe aplicar el CSS `.bloque { break-inside: avoid; page-break-inside: avoid; }`.

### 3.6 Destacar lo preguntado

El contenido que se preguntó de forma explícita en un parcial o examen se destaca donde se explica en la teoría, con:

    > **⚑ Preguntado en:** <Examen/Parcial, fecha, pregunta> — <ruta del PDF, pág.>

Si esa misma pregunta ya está en la Parte III (ejercicios), no se repite: se enlaza a ella.

### 3.7 Siglas

Se **elimina** el recuadro "Siglas de esta sección". Queda **solo** el **"Anexo: siglas de este PDF"** al final, con todas las siglas usadas en el documento. Solo se listan siglas del contenido del curso: las del contexto administrativo o de plataforma (por ejemplo EVA, Espacio Virtual de Aprendizaje) son irrelevantes y no se listan ni se expanden. No se usan siglas sin definir en portadas o resúmenes; en el anexo cada sigla lleva su significado en inglés (si aplica) y en español.

### 3.8 Fuentes prioritarias y guías excluidas

- **Prioridad:** primero las Notas de Teórico (`Temario/NN/Notas_*.pdf`), luego OpenFING (clases con año), prácticos, parciales y exámenes, y el Lab 1. Como las notas no son didácticas ni integran el práctico, se traducen a formato claro y se integran explícitamente con esas otras fuentes.
- **Guías `Guia_Segundo_Parcial_2026/`:** son solo referencia de formato (portada, recuadros, cierre). No se usan como fuente porque inventaban datos.

---

### 3.9 Aplicación del Estilo v4

- Mantener la estructura de tres partes (teoría, cómo resolver, ejercicios para hacer) y anexos. Incorporar guía inicial, práctica progresiva, recuperación activa, integración y resumen según §5 del marco.
- No añadir ejemplos o consignas inventados: utilizar los ejemplos, preguntas y ejercicios de las fuentes; cuando falten, registrar el faltante. Se permite segmentar un ejercicio real, ocultar pasos y ofrecer pistas como ayudas didácticas identificadas, sin cambiar su letra ni su origen.
- Definir cada sigla técnica en su primera aparición significativa y mantener un único anexo final, coordinado con el [glosario](GLOSARIO.md); no reintroducir recuadros de siglas por sección.
- Mantener referencias concisas junto a los bloques de contenido; conservar los detalles completos en el registro de fuentes. Las síntesis didácticas y demostraciones propias se distinguen de citas literales.
- Identificar `estilo: "v4"` únicamente en módulos efectivamente migrados. Aplicar primero al módulo 01; conservar el estado de los demás hasta la autorización de migración.
- Evaluar cobertura de objetivos, progresión, visuales, práctica, exactitud y trazabilidad con la rúbrica del marco; conservar las pruebas reproducibles. Declarar faltantes y usar un estado de revisión cuando haya objetivos esenciales pendientes.

## 4. Reglas de rigor e integridad

1. No inventar contenido ni detalles de la asignatura que no estén respaldados por los archivos en `Material_Curso/` o la historia real de `Laboratorio1/`.
2. Diferenciar explícitamente: **(a) información oficial del curso**, **(b) análisis/interpretación**, y **(c) conocimiento externo**.
3. Citar siempre archivo, clase **con su año** (ej. `Clase 14 (2022)`, `Clase 09 (2014)`) y marca temporal, página o hash de commit como respaldo.
4. No modificar nunca los archivos originales dentro de `Material_Curso/` ni dentro de `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/`.
5. Conservar los nombres originales de conceptos y estructuras del curso y del laboratorio.
6. Declarar explícitamente cualquier información faltante o incompleta.
7. Actualizar [`MEMORIA_DE_TRABAJO.md`](MEMORIA_DE_TRABAJO.md) cuando se incorpore nuevo contexto, correcciones o avances de estudio.
