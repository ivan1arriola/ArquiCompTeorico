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

---

## 3. Especificación de guías de estudio (`Estilo v2`, consolidado 24/11/2026)

Para cualquier guía o material nuevo/revisado de estudio (como los 8 PDFs de `MaterialEnEVAYOpenFING/Material_Complementario_No_Oficial/Guia_Segundo_Parcial_2026/` y los 11 módulos de `Material_Estudio_MD/`):

- **Idioma:** Español.
- **Formato visual sobre prosa:** Priorizar **esquemas, tablas, flujos, tarjetas y diagramas** en lugar de explicaciones largas en prosa. PDFs extensos están bien si son claros y esquemáticos.
- **Código y cuentas en bloques aparte:** Nunca mezclar código ni cálculos dentro de párrafos de prosa. El código assembler debe ir **coloreado, sin líneas cortadas y comentado línea por línea** (siguiendo el estilo de `obligatorio.asm` en `Lab1_ArquitecturaDeComputadoras2023`).
- **Siglas (regla estricta):**
  - Cada sección abre con un recuadro **"Siglas de esta sección"** (sigla + significado en inglés + español).
  - No expandir siglas entre paréntesis en el cuerpo del texto ni usar siglas sin definir en portadas o resúmenes.
  - Al final de cada documento incluir un **"Anexo: siglas de este PDF"**.
- **Trazabilidad de ejercicios:** Todo ejercicio debe indicar su origen exacto (por ejemplo: *"Segundo parcial 2024 · Pregunta 2"*, *"Taller 7 (2026) · Ejercicio 3"*, *"Taller de preparación del 2.º parcial · Pregunta 4"*, o *"Práctica propia"*).
- **Fuentes prioritarias (criterio confirmado el 24/11/2026):** Los **apuntes teóricos oficiales** (`MaterialEnEVAYOpenFING/Temario/`) son la **fuente principal de estudio**, complementados con las transcripciones de clase (`MaterialEnEVAYOpenFING/OpenFING/`). Como los apuntes teóricos no son didácticos ni integran el práctico, todo material o explicación debe traducirlos a formato claro y esquemático (Estilo v2) e **integrarlos explícitamente con los prácticos, talleres, diapositivas de práctico 2026, parciales anteriores y el Lab 1**.

---

## 4. Reglas de rigor e integridad

1. No inventar contenido ni detalles de la asignatura que no estén respaldados por los archivos en `MaterialEnEVAYOpenFING/` o la historia real de `Laboratorio1/`.
2. Diferenciar explícitamente: **(a) información oficial del curso**, **(b) análisis/interpretación**, y **(c) conocimiento externo**.
3. Citar siempre archivo, clase **con su año** (ej. `Clase 14 (2022)`, `Clase 09 (2014)`) y marca temporal, página o hash de commit como respaldo.
4. No modificar nunca los archivos originales dentro de `MaterialEnEVAYOpenFING/` ni dentro de `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/`.
5. Conservar los nombres originales de conceptos y estructuras del curso y del laboratorio.
6. Declarar explícitamente cualquier información faltante o incompleta.
7. Actualizar [`MEMORIA_DE_TRABAJO.md`](MEMORIA_DE_TRABAJO.md) cuando se incorpore nuevo contexto, correcciones o avances de estudio.
