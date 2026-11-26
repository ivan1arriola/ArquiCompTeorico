# Plan de la edición de estudio del módulo 01 (dos PDF: Aprender y Practicar)

Decisión de Iván (26/11/2026): el PDF v4 (54 págs., ~34.000 palabras) es demasiado denso. Se arma una
**edición de estudio** en dos PDF, derivada del `.md` v4, que sigue siendo la fuente de verdad.

## 1. Reglas que no cambian

- **No se inventa nada.** Todo dato, ejemplo, ejercicio, pregunta y cita sale del `.md` v4
  (`Material_Estudio_Personalizado/01_Sistemas_de_Numeracion.md`), que ya está verificado
  (`verif_01_v4.py`, 354 OK). No se agregan números ni cuentas que no estén en el `.md` v4.
- Toda afirmación técnica conserva su fuente, pero **como nota al pie** (`[^n]`), no dentro del texto.
  La nota lleva la referencia exacta tal como está en el `.md` v4 (archivo, página, marca de tiempo).
- Las citas del docente son **literales** (copiadas del `.md` v4, que ya las cotejó con las
  transcripciones). Se puede recortar una cita, nunca reformularla entre comillas.
- Las soluciones van solo en "Practicar", separadas de las letras, con su tipo: (a) oficial,
  (b) OpenFING, (c) propia verificada.
- Español rioplatense. Términos técnicos como los usa el curso.

## 2. Qué sale del PDF de estudio (queda solo en el `.md` v4)

Matriz de objetivos, ruta de estudio y capas de lectura, leyenda de tipos, mapa de actividades de
34 filas, Anexo B (registro de fuentes), Anexo C (auditoría), rótulos "Capa de lectura", avisos de
"elaborado acá / verificado con Python", y la triple explicación de cada método (teoría + II + cierre).

## 3. Formato de los archivos fuente de la edición

Ubicación: `PDF/ediciones/01_Sistemas_de_Numeracion/aprender.md` y `practicar.md`.

Frontmatter:

```yaml
---
modulo: "01"
titulo: "Sistemas de Numeración"
edicion: "Aprender"        # o "Practicar"
bajada: "una oración que dice qué se aprende"
---
```

Marcado (cada recuadro es un blockquote que empieza con su rótulo en negrita):

| Marcado | Uso | Límite |
|---|---|---|
| `# Capítulo N · Título` | abre capítulo en página nueva | — |
| `## Título` | un concepto | idealmente 1–2 páginas por concepto |
| `> **Idea clave:** …` | la idea en 1–3 oraciones, lo que hay que recordar | 1 por concepto |
| `> **El docente:** "cita literal" — Clase 02 (2022)` | una frase destacada | máx. 1 por concepto, ≤ 40 palabras |
| `> **Figura:** epígrafe corto` + tabla, bloque ```` ```text ```` o ```` ```mermaid ```` | visual | epígrafe ≤ 15 palabras |
| `<!-- ilustracion: tipo args -->` antes de `> **Figura:**` | SVG calculado (pesos, divisiones, multiplicaciones, agrupacion, suma) | solo con datos del `.md` v4 |
| `> **Paso a paso:**` + lista numerada | método | ≤ 6 pasos |
| `> **Ojo:** …` | error frecuente (de II.8 / R.5 del `.md` v4) | 1–2 por concepto |
| `> **Probá vos:** consigna real (origen)` | ejercicio real para hacer ya; dice dónde está la solución en Practicar | 1 por concepto |
| `> **Control:** …` | cómo comprobar el resultado | — |
| `> **Preguntado en:** examen, pregunta` | marca de examen | — |
| `> **Para profundizar:** …` | lo de "Profundización" del `.md` v4, breve | opcional |
| `[^n]` y `[^n]: fuente` | fuente exacta | una por dato o párrafo |

Prosa: párrafos de 2 a 4 oraciones. Primero la intuición, después el ejemplo, después la regla. Sin
código ni cuentas dentro de la prosa: van en bloques.

## 4. "Aprender" (meta: ~12.000–14.000 palabras, ~30 págs.)

0. **Antes de empezar** (1–2 págs.): para qué sirve (Lab 1, módulos 03 y 11), los 3 objetivos
   oficiales en lenguaje llano, qué cae en el examen (con los exámenes reales), qué tenés que
   saber de antes, el mapa conceptual.
1. **Qué es una base.** Valor, numeral y patrón de bits; pesos posicionales (ilustración
   `pesos 1011,11 2`); polinomio característico; la base se escribe `10`; los cuatro sistemas y su
   notación (`b`, `h`, `0x`); por qué binario.
2. **Potencias de 2** (tabla compacta y cómo usarla).
3. **De cualquier base a decimal** (Caso A): polinomio, ejemplo `A2Fh`, `1011,11₂`.
4. **De decimal a otra base: divisiones** (Caso B): 653 → base 2 y base 5 (ilustraciones
   `divisiones 653 2` y `divisiones 653 5`), los dos criterios de corte, N = 0.
5. **Fracciones: multiplicaciones sucesivas** (ilustración `multiplicaciones 0,61 2 5`).
6. **¿Cuándo parar? Exacta, periódica o aproximada**: residuo 0, residuo repetido, cifras pedidas;
   criterio de los factores primos; diagrama de parada.
7. **El atajo: agrupar bits** (octal, hex, base 2ᵏ; ilustración `agrupacion
   1101101110000110,10100011 4`; Tabla 1; qué ceros se conservan; base 64 y base 9 → 3).
8. **Aritmética en base b**: suma con acarreo (base 2, hex), resta con préstamo, multiplicar por la
   base corre la coma, base 3 (Ej. 7) y base 5 (Taller).
9. **¿Qué método uso?**: diagrama de selección y tabla "la letra dice → método".
10. **Del papel al Laboratorio 1**: las constantes de `obligatorio.asm`.
11. **Ficha de repaso** (2 págs.): tabla de métodos, criterios de parada, potencias, Tabla 1,
    errores críticos.

Cada capítulo de cálculo termina con un **Probá vos** que remite a la práctica guiada o a un
ejercicio real de Practicar.

## 5. "Practicar" (meta: ~10.000 palabras)

1. **Cómo usar este cuadernillo** (½ pág.): intentar sin mirar, comprobar, intercalar.
2. **Práctica guiada** (niveles 1 a 5 de II.7 del `.md` v4, con sus ayudas).
3. **Autoevaluación** (las 8 preguntas de III.0, con la letra completa).
4. **Ejercicios** por tema, con dificultad: Práctico 0 (2026), Taller 0, exámenes, libros.
   Cada uno con su origen exacto (en una línea gris, no en nota).
5. **Simulacro** (III.6).
6. **Soluciones** (Anexo S completo, con insignia de tipo y sin repetir las letras).
7. **Siglas** (Anexo A).

## 6. Reglas de formato que salieron de la revisión de Iván (26/11/2026)

Estas reglas son obligatorias para las ediciones de estudio de los demás módulos.

| Pedido de Iván | Regla |
|---|---|
| "El tipo de letra es muy chico" / "los dos PDF usan distinto tipo de letra" | Los dos PDF usan exactamente la misma tipografía y los mismos tamaños (pedido de Iván: le gusta la de Aprender): texto a 11,4 pt, tablas a 10,6 pt y cuentas a 10,2 pt. La tipografía va incluida en `Herramientas/pdf/tipografias/` (Source Serif 4, OFL): Chrome no usaba Charter (Type 1) y caía en una serif angosta. Las cuentas largas se achican solo dentro de su bloque. |
| "Los renglones distraen más de lo que ayudan" | Los bloques de cuentas no llevan renglones ni trama de fondo. |
| "Aquí claramente iba una tabla" | Todo lo que tiene filas y columnas va en tabla Markdown, no en un bloque `text`: tablas de adición y multiplicación, de potencias, de Tabla 1, de pasos de multiplicaciones sucesivas, de posición / dígito. Las casillas para completar quedan vacías, con alto para escribir. Los bloques `text` quedan solo para cuentas escritas en línea (polinomios, divisiones, sumas en columnas con acarreos). |
| "Aquí había ejemplos claros de dónde debía haber salto de línea" | Una enumeración (niveles, pasos, tipos de solución, estrellas de dificultad) va en lista, no en un párrafo. Además, `edicion_a_html.py` parte los párrafos de más de 48 palabras en párrafos de dos o tres oraciones, sin cambiar ni una palabra (comprobado). La línea "Dificultad: …" va aparte de la consigna. |
| "Faltan hipervínculos en los índices" | Todos los índices y referencias son enlaces: el índice de Practicar llega hasta cada ejercicio y cada solución (tercer nivel); "capítulo N", "capítulos 3 y 6" y las celdas "N · Título" enlazan al capítulo; los punteros "Solución: capítulo 6, …" llevan a la solución. Los remites de Aprender a Practicar no pueden ser enlaces porque son dos PDF. |
| "Traducí la letra, usá los términos de las Notas y de los exámenes" | Las letras de Mano, Stallings y Bryant van traducidas al español (base, dígito, parte entera, parte fraccionaria, representación; "radix" es "base"), con la nota de que la traducción es de este material y el original está en la fuente. Los números se escriben con coma. |

**Causa de los tamaños distintos (26/11/2026).** Los dos PDF estaban hechos con la misma plantilla, pero Chrome achica *toda* la página al imprimir cuando algo sobresale del ancho útil (rutas largas de archivos en las notas de fuentes y una tabla ancha). Aprender se achicaba a 0,81 y Practicar a 0,67, y por eso la letra del cuadernillo salía mucho más chica. Se midió la altura de las palabras en los PDF que Iván aprobó (Aprender, 15,4 pt efectivos) y se fijó esa escala para los dos: `<html data-escala="0.81">` en el HTML de la edición, que `imprimir.mjs` aplica como `scale` al imprimir, y las rutas y tablas cortan línea para que nada sobresalga. `imprimir.mjs` avisa por consola si algo sobresale. Ahora los dos PDF tienen 15,37 pt de altura de palabra (medida con `pdftotext -bbox`).
