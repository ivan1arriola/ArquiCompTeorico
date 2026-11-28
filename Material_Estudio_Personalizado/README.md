# Material de Estudio en Markdown (maquetación de la información)

> **Estado histórico:** esta colección de 16 módulos 00–15 antecede a la redefinición V5 del 28/11/2026. Se conserva como cantera de contenido y registro de trabajo; ya no define la segmentación canónica ni el formato de entrega. La nueva colección se rige por [`../Proyecto/MARCO_DIDACTICO_V5.md`](../Proyecto/MARCO_DIDACTICO_V5.md) y [`../Proyecto/SEGMENTACION_DOCUMENTOS_V5.md`](../Proyecto/SEGMENTACION_DOCUMENTOS_V5.md). No borrar ni sobrescribir estos archivos durante la reconstrucción sin autorización expresa. **El resto de este README describe el formato histórico y solo se aplica a los archivos ya existentes; no es una instrucción de producción para V5.**

> **Propósito:** Esta carpeta reúne **16 archivos Markdown (`.md`)**, uno por cada una de las 16 carpetas oficiales de [`Material_Curso/Temario/`](../Material_Curso/Temario/). Siguen el **Estilo v3** y sirven para **maquetar la información**: ordenarla, estructurarla y verificarla. Con ese contenido se arman después los documentos de estudio (PDF o EPUB) para el **examen del 15/12/2026**. **Estos `.md` no se compilan.**

---

## 1. Estándar obligatorio de cada archivo `.md`

Cada archivo de esta carpeta debe cumplir **todas** las siguientes reglas:

1. **Encabezado YAML (*frontmatter*):** título, número de módulo (`00`–`15`), carpeta de origen en `Material_Curso/Temario/`, estilo, estado (`completo`), `ultima_revision` y listas de fuentes principales y complementarias. El campo `ultima_revision: "AAAA-MM-DD HH:MM (UTC−3)"` lleva la fecha y hora (horario de Uruguay) de la última revisión del archivo; se actualiza cada vez que se revisa o cambia su contenido y reemplaza al viejo `fecha:` (si un archivo todavía lo tiene, se renombra a `ultima_revision:` la próxima vez que se toque). La hora se obtiene con `date "+%Y-%m-%d %H:%M"`. El reloj de la máquina ya está en hora de Montevideo; no se debe usar `TZ=America/Montevideo` en Git Bash, porque ahí devuelve UTC (3 horas de más).
2. **Portada limpia (sin siglas sin definir) e índices con hipervínculos:** título del módulo, resumen de fuentes consultadas, tabla **"Qué suele evaluarse"** e **índice general**. Además, cada parte (Parte I Teoría, Parte II Cómo resolver, Parte III Ejercicios, Anexo de soluciones) abre con su propio índice de secciones. Todos los índices son enlaces de ancla (`[1.2 Conversión de enteros](#12-conversión-de-enteros)`) que coinciden con los títulos reales.
3. **Siglas solo en un anexo final:**
   - No hay recuadro de siglas por sección.
   - Al final se incluye el **Anexo A: Siglas y variables de este documento**, con todas las siglas usadas, cada una con su significado en inglés (si aplica) y en español.
   - Solo se listan siglas del contenido del curso. Las del contexto administrativo o de plataforma (EVA, etc.) no se listan ni se expanden.
   - No se dejan siglas sin definir en resúmenes o portadas.
4. **Trazabilidad total de fuentes (`Material_Curso/` y `Laboratorio1/`):**
   - Cada bloque teórico, esquema, tabla o ejercicio declara su respaldo mediante `> **Fuente (...):** ...`, indicando archivo exacto, página PDF o bloque/marca temporal de transcripción.
   - **Regla obligatoria de año al citar clases:** toda referencia a una clase o práctico en video debe indicar explícitamente su año entre paréntesis (ej. `Clase 14 (2022)`, `Clase 09 (2014)`, `Práctico 05 (2020)`).
   - Se diferencian explícitamente: **(a) material oficial del curso**, **(b) análisis/resolución propia o complementaria**, y **(c) bibliografía externa de referencia**.
   - **Recuadros reconocibles por origen:** `> **Fuente (...):**` para el contenido corriente; ``> **Lo que dijo el docente — Clase NN (AAAA), pNNN `hh:mm:ss`:**`` para comentarios de clase; `> **Del libro — Stallings 8e, sec. X, pág. impresa N:**` para libros (Bryant, Mano; H&P marcado fuera del programa); `> **Material no oficial — <archivo>, pág. N:**` para material de estudiantes. Quedan excluidas las guías de `Guia_Segundo_Parcial_2026/`.
   - **Sin avisos temporales:** no se copian anuncios del EVA, fechas de un "parcial de hoy", plazos, cambios de salón ni "esta semana". Solo contenido duradero.
   - **Lo preguntado:** lo que se preguntó en un parcial o examen se destaca en la teoría con `> **⚑ Preguntado en:** <examen/parcial, fecha, pregunta> — <ruta del PDF, pág.>`, salvo que esa pregunta ya esté en la Parte III: ahí se enlaza en vez de repetirla.
5. **Prosa desarrollada, diagramas y código formateado (Estilo v3):**
   - Las explicaciones van en **párrafos largos** que explican el porqué; las tablas y los diagramas apoyan el texto, no lo reemplazan.
   - **Diagramas obligatorios donde el tema los pide:** circuitos (compuertas, bloques combinacionales, flip-flops, organización de ROM y RAM) en Mermaid o ASCII (` ```text `), máquinas de estado en Mermaid `stateDiagram-v2` con las etiquetas Mealy o Moore de la fuente, y tablas de verdad en tablas Markdown. También se usan bloques ASCII para mapas de bits, registros, structs y pila. Cada diagrama reproduce una figura, ejercicio o ejemplo de un archivo del repo, lleva su `> **Fuente (...):**` y, si se dibujó acá a partir de un texto, se rotula como tal. No se inventan diagramas.
   - **Visual siempre que aplique**, y cada visual va precedido de `> **Visual — <tipo>:** <qué muestra y de qué fuente sale>`. Tipos: diagrama de circuito, máquina de estados, tabla de verdad, mapa de Karnaugh, tabla, diagrama de bloques, flujo, mapa de memoria, diagrama de pila, diagrama de ciclos (pipeline), cronograma/timing, código. Si no se puede dibujar en Markdown (figura de un PDF), la línea indica archivo y página de la figura a reproducir.
   - **Bloques que no se cortan:** cada bloque atómico (definición con su explicación, visual con su declaración y epígrafe, código con su comentario, recuadro "Preguntado", paso de una solución) va en `<div class="bloque">` … `</div>`, con línea en blanco tras la apertura y antes del cierre. El build del PDF aplica `.bloque { break-inside: avoid; page-break-inside: avoid; }`.
   - Código en bloques cercados con lenguaje (` ```asm `, ` ```c `), indentado, **sin líneas cortadas** (líneas ≤ 95 caracteres) y, en assembler, **un comentario por línea** al estilo de `obligatorio.asm`. Las cuentas van en bloques propios.
   - **El código nunca se comprime en una línea:** toda estructura con más de un elemento (struct, registro, inicializador de arreglo, objeto, llamada o definición de función con cuerpo, if/else, bucle, switch, varias instrucciones) va con un elemento o sentencia por línea, indentada y con las llaves de apertura y cierre en líneas propias:

     ```c
     // Mal
     struc { parte1: a, parte 2: b }

     // Bien
     struc {
         parte 1: a,
         parte 2: b
     }
     ```
6. **Estructura teórico-práctica:**
   - Cada módulo tiene tres partes: **teoría**, **cómo resolver los ejercicios** (método paso a paso y errores frecuentes) y **ejercicios para hacer**, que llevan solo la letra.
   - Las soluciones van en el **Anexo de soluciones**, al final del módulo.
   - **No se inventa nada:** ni preguntas teóricas, ni ejercicios, ni ejemplos, ni datos. Todo sale de parciales, exámenes, prácticos, material del curso anterior, OpenFING o libros. Si un tema no tiene ejercicio en los archivos, se anota que falta.
   - Las guías de `Guia_Segundo_Parcial_2026/` sirven solo como referencia de formato. Inventaban datos, así que no se usan como fuente.
   - Cada ejercicio indica su origen exacto.
   - Cada solución indica si es **oficial**, **de OpenFING** o **propia**. Si es propia, se verifica paso a paso o se marca **no verificada**.
7. **Registro completo al cierre:** **Anexo B: Registro completo de fuentes citadas** con todas las rutas verificadas en `Material_Curso/` o `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/`.

---

## 2. Correspondencia 1 a 1 con `Material_Curso/Temario/`

| # | Archivo en `Material_Estudio_Personalizado/` | Carpeta espejo en `Material_Curso/Temario/` | Parcial |
|---|---|---|---|
| `00` | [`00_Introduccion_al_curso.md`](00_Introduccion_al_curso.md) | [`00_Introducción_al_curso/`](../Material_Curso/Temario/00_Introducci%C3%B3n_al_curso/) | 1.er Parcial |
| `01` | [`01_Sistemas_de_Numeracion.md`](01_Sistemas_de_Numeracion.md) | [`01_Sistemas_de_Numeracion/`](../Material_Curso/Temario/01_Sistemas_de_Numeracion/) | 1.er Parcial |
| `02` | [`02_Codigos_y_errores.md`](02_Codigos_y_errores.md) | [`02_Codigos_y_errores/`](../Material_Curso/Temario/02_Codigos_y_errores/) | 1.er Parcial |
| `03` | [`03_Representacion_interna_de_datos.md`](03_Representacion_interna_de_datos.md) | [`03_Representacion_interna_de_datos/`](../Material_Curso/Temario/03_Representacion_interna_de_datos/) | 1.er Parcial |
| `04` | [`04_Algebra_de_Boole.md`](04_Algebra_de_Boole.md) | [`04_Algebra_de_Bool/`](../Material_Curso/Temario/04_Algebra_de_Bool/) | 1.er Parcial |
| `05` | [`05_Circuitos_Combinatorios.md`](05_Circuitos_Combinatorios.md) | [`05_Circuitos_Combinatorios/`](../Material_Curso/Temario/05_Circuitos_Combinatorios/) | 1.er Parcial |
| `06` | [`06_Memorias.md`](06_Memorias.md) | [`06_Memorias/`](../Material_Curso/Temario/06_Memorias/) | 1.er (ROM) y 2.º (FF/Cont./RAM) |
| `07` | [`07_Maquinas_De_Estado.md`](07_Maquinas_De_Estado.md) | [`07_Maquinas_De_Estado/`](../Material_Curso/Temario/07_Maquinas_De_Estado/) | 2.º Parcial *(práctico)* |
| `08` | [`08_Circuitos_Secuenciales.md`](08_Circuitos_Secuenciales.md) | [`08_Circuitos_Secuenciales/`](../Material_Curso/Temario/08_Circuitos_Secuenciales/) | 2.º Parcial *(práctico)* |
| `09` | [`09_Maquina_Logica_General.md`](09_Maquina_Logica_General.md) | [`09_Maquina_Logica_General/`](../Material_Curso/Temario/09_Maquina_Logica_General/) | 2.º Parcial |
| `10` | [`10_CPU.md`](10_CPU.md) | [`10_CPU/`](../Material_Curso/Temario/10_CPU/) | 2.º Parcial |
| `11` | [`11_Arquitectura_Intel_x86.md`](11_Arquitectura_Intel_x86.md) | [`11_Arquitectura_Intel_x86/`](../Material_Curso/Temario/11_Arquitectura_Intel_x86/) | 2.º Parcial |
| `12` | [`12_Entrada_Salida_e_Interrupciones.md`](12_Entrada_Salida_e_Interrupciones.md) | [`12_Entrada_Salida_e_Interrupciones/`](../Material_Curso/Temario/12_Entrada_Salida_e_Interrupciones/) | 2.º Parcial |
| `13` | [`13_Jerarquia_de_Memoria.md`](13_Jerarquia_de_Memoria.md) | [`13_Jerarquia_de_Memoria/`](../Material_Curso/Temario/13_Jerarquia_de_Memoria/) | 2.º Parcial |
| `14` | [`14_Pipeline.md`](14_Pipeline.md) | [`14_Pipeline/`](../Material_Curso/Temario/14_Pipeline/) | 2.º Parcial |
| `15` | [`15_Superescalares.md`](15_Superescalares.md) | [`15_Superescalares/`](../Material_Curso/Temario/15_Superescalares/) | 2.º Parcial |

---

## 3. Del `.md` al documento de estudio

- Los `.md` no se compilan. Son la maqueta del contenido: definen qué va en el documento de estudio, en qué orden y con qué fuente.
- El documento final (PDF o EPUB, todavía sin decidir) se arma aparte a partir de esta maqueta. Su formato no impone restricciones técnicas a los `.md`.
- Lo que no puede faltar es la fiabilidad: cada dato con su `> **Fuente (...):**` y cada ejercicio verificado o marcado como no verificado. Un error en la maqueta pasa al documento con el que se estudia.
