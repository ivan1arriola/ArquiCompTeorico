# Material de Estudio en Markdown (maquetación de la información)

> **Propósito:** Esta carpeta reúne **16 archivos Markdown (`.md`)**, uno por cada una de las 16 carpetas oficiales de [`MaterialEnEVAYOpenFING/Temario/`](../MaterialEnEVAYOpenFING/Temario/). Siguen el **Estilo v2** y sirven para **maquetar la información**: ordenarla, estructurarla y verificarla. Con ese contenido se arman después los documentos de estudio (PDF o EPUB) para el **examen del 15/12/2026**. **Estos `.md` no se compilan.**

---

## 1. Estándar obligatorio de cada archivo `.md`

Cada archivo de esta carpeta debe cumplir **todas** las siguientes reglas:

1. **Encabezado YAML (*frontmatter*):** título, número de módulo (`00`–`15`), carpeta de origen en `MaterialEnEVAYOpenFING/Temario/`, estilo, estado (`completo`), fecha y listas de fuentes principales y complementarias.
2. **Portada limpia (sin siglas sin definir):** título del módulo, resumen de fuentes consultadas y tabla **"Qué suele evaluarse"**.
3. **Siglas por sección + Anexo A final:**
   - Cada sección numerada abre con un recuadro `> **Siglas de esta sección**` indicando sigla, nombre en inglés (si aplica) y significado en español.
   - No se expanden siglas entre paréntesis dentro del texto corrido ni se dejan siglas sin definir en resúmenes o portadas.
   - Al final se incluye el **Anexo A: Siglas y variables de este documento**.
4. **Trazabilidad total de fuentes (`MaterialEnEVAYOpenFING/` y `Laboratorio1/`):**
   - Cada bloque teórico, esquema, tabla o ejercicio declara su respaldo mediante `> **Fuente (...):** ...`, indicando archivo exacto, página PDF o bloque/marca temporal de transcripción.
   - **Regla obligatoria de año al citar clases:** toda referencia a una clase o práctico en video debe indicar explícitamente su año entre paréntesis (ej. `Clase 14 (2022)`, `Clase 09 (2014)`, `Práctico 05 (2020)`).
   - Se diferencian explícitamente: **(a) material oficial del curso**, **(b) análisis/resolución propia o complementaria**, y **(c) bibliografía externa de referencia**.
5. **Visualidad sobre prosa (Estilo v2):**
   - Priorizar tablas, flujos, diagramas **Mermaid** (`flowchart`, `sequenceDiagram`, `stateDiagram-v2`) y bloques **ASCII** (` ```text `) para mapas de bits, registros, structs y pila.
   - Código ensamblador en bloques `asm` coloreados, con **líneas ≤ 95 caracteres** y **un comentario por línea** al estilo de `obligatorio.asm`.
6. **Estructura teórico-práctica:**
   - Cada módulo tiene tres partes: **teoría**, **cómo resolver los ejercicios** (método paso a paso y errores frecuentes) y **ejercicios para hacer**, que llevan solo la letra.
   - Las soluciones van en el **Anexo de soluciones**, al final del módulo.
   - **No se inventa nada:** ni preguntas teóricas, ni ejercicios, ni ejemplos, ni datos. Todo sale de parciales, exámenes, prácticos, material del curso anterior, OpenFING o libros. Si un tema no tiene ejercicio en los archivos, se anota que falta.
   - Las guías de `Guia_Segundo_Parcial_2026/` sirven solo como referencia de formato. Inventaban datos, así que no se usan como fuente.
   - Cada ejercicio indica su origen exacto.
   - Cada solución indica si es **oficial**, **de OpenFING** o **propia**. Si es propia, se verifica paso a paso o se marca **no verificada**.
7. **Registro completo al cierre:** **Anexo B: Registro completo de fuentes citadas** con todas las rutas verificadas en `MaterialEnEVAYOpenFING/` o `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/`.

---

## 2. Correspondencia 1 a 1 con `MaterialEnEVAYOpenFING/Temario/`

| # | Archivo en `Material_Estudio_MD/` | Carpeta espejo en `MaterialEnEVAYOpenFING/Temario/` | Parcial |
|---|---|---|---|
| `00` | [`00_Introduccion_al_curso.md`](00_Introduccion_al_curso.md) | [`00_Introducción_al_curso/`](../MaterialEnEVAYOpenFING/Temario/00_Introducci%C3%B3n_al_curso/) | 1.er Parcial |
| `01` | [`01_Sistemas_de_Numeracion.md`](01_Sistemas_de_Numeracion.md) | [`01_Sistemas_de_Numeracion/`](../MaterialEnEVAYOpenFING/Temario/01_Sistemas_de_Numeracion/) | 1.er Parcial |
| `02` | [`02_Codigos_y_errores.md`](02_Codigos_y_errores.md) | [`02_Codigos_y_errores/`](../MaterialEnEVAYOpenFING/Temario/02_Codigos_y_errores/) | 1.er Parcial |
| `03` | [`03_Representacion_interna_de_datos.md`](03_Representacion_interna_de_datos.md) | [`03_Representacion_interna_de_datos/`](../MaterialEnEVAYOpenFING/Temario/03_Representacion_interna_de_datos/) | 1.er Parcial |
| `04` | [`04_Algebra_de_Boole.md`](04_Algebra_de_Boole.md) | [`04_Algebra_de_Bool/`](../MaterialEnEVAYOpenFING/Temario/04_Algebra_de_Bool/) | 1.er Parcial |
| `05` | [`05_Circuitos_Combinatorios.md`](05_Circuitos_Combinatorios.md) | [`05_Circuitos_Combinatorios/`](../MaterialEnEVAYOpenFING/Temario/05_Circuitos_Combinatorios/) | 1.er Parcial |
| `06` | [`06_Memorias.md`](06_Memorias.md) | [`06_Memorias/`](../MaterialEnEVAYOpenFING/Temario/06_Memorias/) | 1.er (ROM) y 2.º (FF/Cont./RAM) |
| `07` | [`07_Maquinas_De_Estado.md`](07_Maquinas_De_Estado.md) | [`07_Maquinas_De_Estado/`](../MaterialEnEVAYOpenFING/Temario/07_Maquinas_De_Estado/) | 2.º Parcial *(práctico)* |
| `08` | [`08_Circuitos_Secuenciales.md`](08_Circuitos_Secuenciales.md) | [`08_Circuitos_Secuenciales/`](../MaterialEnEVAYOpenFING/Temario/08_Circuitos_Secuenciales/) | 2.º Parcial *(práctico)* |
| `09` | [`09_Maquina_Logica_General.md`](09_Maquina_Logica_General.md) | [`09_Maquina_Logica_General/`](../MaterialEnEVAYOpenFING/Temario/09_Maquina_Logica_General/) | 2.º Parcial |
| `10` | [`10_CPU.md`](10_CPU.md) | [`10_CPU/`](../MaterialEnEVAYOpenFING/Temario/10_CPU/) | 2.º Parcial |
| `11` | [`11_Arquitectura_Intel_x86.md`](11_Arquitectura_Intel_x86.md) | [`11_Arquitectura_Intel_x86/`](../MaterialEnEVAYOpenFING/Temario/11_Arquitectura_Intel_x86/) | 2.º Parcial |
| `12` | [`12_Entrada_Salida_e_Interrupciones.md`](12_Entrada_Salida_e_Interrupciones.md) | [`12_Entrada_Salida_e_Interrupciones/`](../MaterialEnEVAYOpenFING/Temario/12_Entrada_Salida_e_Interrupciones/) | 2.º Parcial |
| `13` | [`13_Jerarquia_de_Memoria.md`](13_Jerarquia_de_Memoria.md) | [`13_Jerarquia_de_Memoria/`](../MaterialEnEVAYOpenFING/Temario/13_Jerarquia_de_Memoria/) | 2.º Parcial |
| `14` | [`14_Pipeline.md`](14_Pipeline.md) | [`14_Pipeline/`](../MaterialEnEVAYOpenFING/Temario/14_Pipeline/) | 2.º Parcial |
| `15` | [`15_Superescalares.md`](15_Superescalares.md) | [`15_Superescalares/`](../MaterialEnEVAYOpenFING/Temario/15_Superescalares/) | 2.º Parcial |

---

## 3. Del `.md` al documento de estudio

- Los `.md` no se compilan. Son la maqueta del contenido: definen qué va en el documento de estudio, en qué orden y con qué fuente.
- El documento final (PDF o EPUB, todavía sin decidir) se arma aparte a partir de esta maqueta. Su formato no impone restricciones técnicas a los `.md`.
- Lo que no puede faltar es la fiabilidad: cada dato con su `> **Fuente (...):**` y cada ejercicio verificado o marcado como no verificado. Un error en la maqueta pasa al documento con el que se estudia.
