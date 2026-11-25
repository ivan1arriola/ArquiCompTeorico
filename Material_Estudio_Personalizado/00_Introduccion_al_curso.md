---
titulo: "00 · Introducción al Curso e Historia de las Computadoras"
modulo: "00"
parcial: "1er Parcial"
tema_eva: "Temario/00_Introducción_al_curso"
estilo: "v3"
estado: "revisado 2026-11-25"
ultima_revision: "2026-11-25 16:09 (UTC−3)"
fuentes_principales:
  - "Material_Curso/General/programa-arqcomp-2024_vigente.pdf (transcripción: programa-arqcomp-2024_vigente.md)"
  - "Material_Curso/General/ObjetivosdeaprendizajeArquitectura2026.md (y .pdf)"
  - "Material_Curso/OpenFING/Teorico_2022/2022_clase_01_presentacion_e_introduccion.md"
  - "Material_Curso/OpenFING/Teorico_2014/2014_clase_01_introduccion.md"
  - "Material_Curso/Temario/09_Maquina_Logica_General/Notas_13_Arquitectura_Von_Neumann_2025_v4.3a.pdf"
fuentes_complementarias:
  - "Material_Curso/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf (Cap. 1 y Cap. 2)"
  - "Material_Curso/Bibliografia/README_bibliografia.md"
  - "Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2013/solExArqComp20131223.pdf"
  - "Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2025/solExAC202512.pdf"
  - "Material_Curso/Material_Complementario_No_Oficial/Resumenes_Estudiantes/2025_resumen_examen_completo.pdf (no oficial)"
nota_de_alcance: "El tema 00 no tiene Notas de Teórico propias. Las fuentes base son el temario y la bibliografía del programa vigente, los objetivos de aprendizaje 2026 y las clases 01 (2022) y 01 (2014). La información administrativa del curso (programa, evaluación, cronograma) no se trata acá: está en Material_Curso/General/."
---

# 00 · Introducción al Curso e Historia de las Computadoras

> **Material de estudio integrado (Estilo v3)** · Arquitectura de Computadoras (Facultad de Ingeniería, UdelaR)

## Portada

**Qué cubre este módulo.** Según el temario del programa vigente, el tema es: *"Introducción: Presentación del Curso; Historia de las Computadoras"* (`programa-arqcomp-2024_vigente`, pág. PDF 4). El módulo sirve para tres cosas. Primero, ubicar la bibliografía del curso y qué capítulo de cada libro corresponde a este tema (Sección 1). Segundo, tener a mano la historia que se cuenta en las clases de introducción, porque da el contexto de por qué las computadoras son como son: de cada hito se explica qué problema resolvió y qué problema dejó abierto (Sección 2). Tercero, adelantar la única pregunta de examen que sale de este tema, la diferencia entre Arquitectura y Organización, junto con los bloques de von Neumann (Sección 3); ese contenido se desarrolla a fondo en los módulos 09 y 10.

> **Fuente (a, oficial):** `Material_Curso/General/programa-arqcomp-2024_vigente.pdf` (transcripción en `programa-arqcomp-2024_vigente.md`), pág. PDF 4 (temario). La carpeta `Material_Curso/Temario/00_Introducción_al_curso/` solo contiene `introducci_n.md`, que es una lista de enlaces: no hay Notas de Teórico para este tema.

### Objetivos de aprendizaje

El documento de objetivos 2026 **no tiene un bloque "Introducción"**: no hay objetivos propios para la presentación del curso ni para la historia de las computadoras. Lo más cercano está en el bloque **"Arquitectura Von Neumann [Uso] y Organización de CPU [Familiaridad]"**, con dos objetivos, copiados literales.

<div class="bloque">

| Objetivo (literal) | Nivel |
|---|---|
| "Explicar la diferencia entre Arquitectura y Organización de una computadora. Identificar qué elementos y características de una CPU son definidos a nivel de Arquitectura y cuáles a nivel de Organización." | [Comprender] |
| "Detallar los bloques constructivos de la Arquitectura Von Neumann." | [Recordar] |

</div>

> **Fuente (a, oficial):** `Material_Curso/General/ObjetivosdeaprendizajeArquitectura2026.md` (transcripción de `ObjetivosdeaprendizajeArquitectura2026.pdf`), pág. PDF 3, bloque "Arquitectura Von Neumann [Uso] y Organización de CPU [Familiaridad]". Los mismos dos objetivos figuran como objetivos específicos del programa vigente, pág. PDF 2.

### Qué se evalúa

La historia de las computadoras no se preguntó nunca en los parciales y exámenes con letra y solución del repositorio, así que conviene leerla como cultura de contexto y no como contenido a memorizar fecha por fecha. Lo que sí se preguntó, y con solución oficial, es la diferencia entre Arquitectura y Organización (examen de diciembre de 2013, Pregunta 3) y la caracterización de una arquitectura von Neumann, que reaparece en varios exámenes y parciales y se trabaja en los módulos 09 y 10.

<div class="bloque">

> **Visual — tabla:** resumen de qué apareció en pruebas anteriores, con la fuente de cada fila.

| Contenido | Qué se encontró | Fuente |
|---|---|---|
| Historia de las computadoras | **Nunca se preguntó** entre 2011 y 2026 en los parciales y exámenes con letra y solución del repositorio. El índice oficial por temas no tiene una fila para Introducción. | `Material_Curso/Pruebas_anteriores/indice_por_temas_parciales_examenes.md`; revisión del explorador del 2026-11-25. |
| Arquitectura frente a Organización | Preguntada en el **examen de diciembre de 2013, Pregunta 3** (con solución oficial). | `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2013/solExArqComp20131223.pdf`, págs. 1–2. |
| Bloques de von Neumann y qué caracteriza a una arquitectura von Neumann | Aparece en varios exámenes y parciales; es contenido de los módulos 09 y 10. | Ver Parte III. |

</div>

## Índice general

- [Portada](#portada)
- [Parte I: Teoría](#parte-i-teoría)
  - [1. Bibliografía del curso](#1-bibliografía-del-curso)
  - [2. Historia de las computadoras](#2-historia-de-las-computadoras)
  - [3. Arquitectura frente a organización y bloques de von Neumann (anticipo)](#3-arquitectura-frente-a-organización-y-bloques-de-von-neumann-anticipo)
- [Parte II: Cómo responder preguntas de este tema](#parte-ii-cómo-responder-preguntas-de-este-tema)
- [Parte III: Ejercicios para hacer](#parte-iii-ejercicios-para-hacer)
- [Anexo S: Soluciones](#anexo-s-soluciones)
- [Anexo A: Siglas de este documento](#anexo-a-siglas-de-este-documento)
- [Anexo B: Registro de fuentes](#anexo-b-registro-de-fuentes)
- [Faltantes](#faltantes)

---

# Parte I: Teoría

**Secciones de esta parte:**

- [1. Bibliografía del curso](#1-bibliografía-del-curso)
- [2. Historia de las computadoras](#2-historia-de-las-computadoras)
  - [2.1 Línea de tiempo](#21-línea-de-tiempo)
  - [2.2 De contar a programar: herramientas de cálculo, Babbage y la tarjeta perforada](#22-de-contar-a-programar-herramientas-de-cálculo-babbage-y-la-tarjeta-perforada)
  - [2.3 La era del relé y el primer bug](#23-la-era-del-relé-y-el-primer-bug)
  - [2.4 La era electrónica: ENIAC, programa almacenado y primera generación](#24-la-era-electrónica-eniac-programa-almacenado-y-primera-generación)
  - [2.5 Transistores y circuitos integrados: segunda y tercera generación](#25-transistores-y-circuitos-integrados-segunda-y-tercera-generación)
  - [2.6 Microprocesadores y computadora personal](#26-microprocesadores-y-computadora-personal)
  - [2.7 RISC y ARM](#27-risc-y-arm)
  - [2.8 Generaciones según Stallings](#28-generaciones-según-stallings)
  - [2.9 Datos que no coinciden entre fuentes](#29-datos-que-no-coinciden-entre-fuentes)
- [3. Arquitectura frente a organización y bloques de von Neumann (anticipo)](#3-arquitectura-frente-a-organización-y-bloques-de-von-neumann-anticipo)
  - [3.1 Arquitectura y organización](#31-arquitectura-y-organización)
  - [3.2 Los bloques de von Neumann](#32-los-bloques-de-von-neumann)

## 1. Bibliografía del curso

El programa distingue una bibliografía básica, las Notas de Teórico, y una complementaria de tres libros. Las Notas son el material principal porque el curso no sigue ningún libro al pie de la letra; los libros sirven para profundizar y completar huecos. Para el tema "Introducción" el programa lista como complementaria los libros (2) y (3) y el tema 00 no tiene Notas propias. Hennessy y Patterson **no** figuran en el programa.

<div class="bloque">

> **Visual — tabla:** bibliografía del programa y su relación con el tema Introducción.

| Tipo | Obra | Para el tema "Introducción" |
|---|---|---|
| **Básica** | (1) Notas de Teórico. | El tema 00 no tiene Notas propias. |
| **Complementaria** | (2) Stallings, William (2010). *Computer Organization and Architecture: Designing for Performance*, 8/E. | Sí (columna "Complementaria": `(2, 3)`). |
| **Complementaria** | (3) Bryant, Randal; O'Hallaron, David (2015). *Computer Systems: A Programmer's Perspective*, 3/E. | Sí. |
| **Complementaria** | (4) Mano, M. Morris (1993). *Computer System Architecture*, 3/E. | Para "Introducción", el programa lista `(2, 3)`; Mano figura en otros temas. |

</div>

> **Fuente (a, oficial):** `Material_Curso/General/programa-arqcomp-2024_vigente.md`, pág. PDF 5 (sección 6, Bibliografía y tabla por tema).

Para saber qué capítulo de cada libro corresponde a cada módulo, usar `Material_Curso/Bibliografia/README_bibliografia.md`. Para el módulo 00 indica: Stallings Cap. 1 (*Introduction*, pág. impresa 8) y Cap. 2 (*Computer Evolution*, pág. impresa 16); Bryant y O'Hallaron Cap. 1 (pág. 37); Mano sec. 1-1 (pág. 1). En Stallings, la página del visor PDF es aproximadamente la impresa + 23.

Antes de elegir qué libro abrir conviene entender cómo los presentan los propios docentes, porque de eso sale el criterio de uso. Hay una idea que se repite en las dos ediciones de la Clase 01: las Notas de Teórico no son un libro, son un material más compacto y menos profundo que se armó a partir de apuntes de estudiantes, pero son lo único que sigue el curso tal cual, porque ningún libro del mercado cubre el curso con su enfoque constructivo, de abajo hacia arriba. Por eso los libros no reemplazan a las notas: se usan para profundizar un tema cuando las notas se quedan cortas.

<div class="bloque">

> **Lo que dijo el docente — Clase 01 (2022), p005 `00:20:07` y p006 `00:25:10`:** "Están las notas del curso, que son eso, son notas, o sea, fueron elaboradas en base a apuntes que tomaban estudiantes hace muchos años, se van todos años tratando de corregir, pueden tener errores […] pero bueno, son más compactos que ir a la bibliografía porque lamentablemente no hay un libro al" (p005) "cual uno pueda seguir al pie de la letra este curso. Después vamos a ver más detalles de la bibliografía. Hay dos o tres libros recomendados como consulta, más bien." (p006). Archivo: `Material_Curso/OpenFING/Teorico_2022/2022_clase_01_presentacion_e_introduccion.md`.

</div>

<div class="bloque">

> **Lo que dijo el docente — Clase 01 (2014), p009 `00:40:43`:** "Aquí hay tres libros recomendados, aparte, como dijimos, las notas del curso. Cualquiera de ellos tiene más temas que los que tratamos en el curso. […] Con lo cual no siempre se adaptan exactamente a nuestro enfoque que es bottom up, es de abajo hacia arriba, es constructivo. Pero cualquiera de ellos es muy bueno para profundizar lo que vemos. Por supuesto, las notas del curso es lo único que sigue el curso tal cual. Pero como decíamos, tengan presente que son notas, que no son un libro." Archivo: `Material_Curso/OpenFING/Teorico_2014/2014_clase_01_introduccion.md`. En p008 `00:35:42` agrega que, para profundizar un tema, "siempre conviene acceder a los libros, que están mucho mejor redactados, son mucho más completos, mucho más profundos".

</div>

La diferencia entre los tres libros que presentó el docente en 2022 es de alcance y no de calidad: Stallings es el que más temas cubre, Mano desarrolla mejor los temas del principio del curso (los de lógica digital y numeración) y Tanenbaum es un clásico que el curso ya casi no usa. De ahí la regla práctica que se resume en el README de bibliografía: para los primeros temas conviene Mano, para el resto de los temas Stallings por su amplitud, y siempre como consulta y no como reemplazo de las notas.

<div class="bloque">

> **Lo que dijo el docente — Clase 01 (2022), p007 `00:30:10`:** "Bibliografía, habíamos comentado, están estos tres libros, el de William Stallings, es quizás uno de los más interesantes, hay más temas en ese que en los demás. El [Tanenbaum] es un clásico, posiblemente esté un poco desactualizado y además lo importante que tenía eso era una arquitectura particular, pero estamos como quitándole más, quitándole trascendencia en el curso. Y el Morris Mano lo que tiene es que tiene varios de los temas del principio de la asignatura, del principio del curso, los tiene mejor desarrollados el Morris Mano que el Stallings. Pero como les dije, son libros de consulta, son libros que, digamos, no les recomiendo que los adquieran porque, digamos, no creo que los precisen para... llevar adelante el curso. Aquellos que quieran profundizar las cosas, por supuesto que son libros muy buenos para ese objetivo." (La transcripción dice "Tannenbaum".) Archivo: `Material_Curso/OpenFING/Teorico_2022/2022_clase_01_presentacion_e_introduccion.md`.

</div>

Tanenbaum **no** figura en la bibliografía del programa vigente ni está en la carpeta `Bibliografia/`. Lo único de ese libro que importa es el modelo de CPU y unidad de control MIC-1 de su 3.ª edición, que ya está en las Notas; si se consulta el libro, hay que cuidar la edición porque la 4.ª cambió el diseño. Esa advertencia, el error conocido de las notas sobre el primer paso de la metodología de circuitos secuenciales (que el docente dice que no es opcional) y las lecturas del libro que el docente da por salteables están citadas textualmente, con clase, año y bloque, en la [sección 5 del README de bibliografía](../Material_Curso/Bibliografia/README_bibliografia.md#5-qué-dicen-los-docentes-de-los-libros-y-de-las-notas), donde también está el criterio de uso completo.

> **Fuente (a, oficial):** `Material_Curso/Bibliografia/README_bibliografia.md` (mapeo, fila `00`); `2022_clase_01_presentacion_e_introduccion.md`, `p007`; `2014_clase_01_introduccion.md`, `p008`–`p009`. Revisé la fe de erratas de Stallings 8e (`Material_Curso/Bibliografia/COA-Errata/Errata-COA8e-0911.pdf`): no tiene correcciones para las páginas que cito de los Cap. 1 y 2.

---

## 2. Historia de las computadoras

Esta sección cuenta lo que dicen las fuentes, no lo que se sepa de afuera. Los datos de las clases son los que dijo el docente en cada edición; las cifras que difieren entre fuentes están reunidas en la Sección 2.9. El hilo conductor, tal como lo plantea la Clase 01 (2022), es que para entender el presente y proyectarse al futuro conviene conocer el pasado: cada generación de máquinas aparece para resolver un problema de la anterior (consumo, tamaño, costo, falta de interoperabilidad), y ese patrón ayuda a entender por qué la arquitectura actual es como es.

> **Lo que dijo el docente — Clase 01 (2022), p008 `00:35:11`:** "la mejor forma de saber o entender el presente y saber qué nos puede deparar el" (final de p007) "futuro es mirar hacia atrás, conocer el pasado". Las primeras herramientas vinculadas al procesamiento de información "buscaban colaborar con el ser humano en las tareas de contar y calcular".

### 2.1 Línea de tiempo

Antes del detalle, conviene ver los hitos en orden. Las fechas son las que dicen las clases, salvo donde se aclara; los años que difieren entre fuentes (ENIAC, EDVAC, Intel 4004, entre otros) están en la Sección 2.9.

<div class="bloque">

> **Visual — cronograma/timing:** línea de tiempo de los hitos de la Sección 2, con las fechas de la Clase 01 (2022) y de la Clase 01 (2014) (`p008`–`p025` y `p011`–`p027`, respectivamente). Dibujada acá a partir de esas transcripciones; no es una figura copiada.

```text
1642   Pascaline (Clase 2014)
sXIX   Babbage: máquina analítica, tarjetas perforadas (primera máquina programable)
1890   Censo de EE. UU.: Hollerith funda la CTR
1924   La CTR pasa a llamarse IBM
1941   Zuse Z3 (relés, binaria)
1944   Harvard Mark I (relés, decimal); primer bug
1945   ENIAC (válvulas, sin programa almacenado)
1949   EDSAC, Cambridge (Clase 2014): primer programa
1951   EDVAC entra en servicio (primera generación: válvulas + programa almacenado)
1964   IBM 360 (tercera generación: circuitos integrados)
1970   Intel 4004, 4 bits (según las clases)
1981   IBM PC (agosto): Intel + Microsoft, estándar Wintel
80s    RISC aparece (fines de los 80), relegado a nichos
2000   iPod; 2007 iPhone; 2010 iPad (ARM); Android sobre Linux + ARM dominan el móvil
```

</div>

### 2.2 De contar a programar: herramientas de cálculo, Babbage y la tarjeta perforada

Las primeras herramientas de la humanidad para tratar información apuntaban a contar y calcular, y por eso la historia arranca antes de cualquier máquina. La Clase 01 (2022) menciona el quipu, un sistema de cuerdas de lana teñidas y con nudos que permitía llevar cuentas y hacer cálculos en el Imperio Inca (la clase lo ubica "2.500 años antes de Cristo"; la Clase 01 (2014) dice "después de Cristo": ver Sección 2.9), el ábaco chino (unos 1500 años antes de Cristo, usado hasta fines del siglo XX en supermercados para sumar compras) y la regla de cálculo, que se mantuvo como herramienta hasta bien entrado el siglo XX. La Clase 01 (2014) agrega la Pascaline (1642). Como contraste de escala, la clase cuenta que la computadora de abordo del Apolo 11 tenía 72 kilobytes de ROM y 4 kilobytes de RAM, mucho menos que un celular actual.

El salto conceptual llega en el siglo XIX con Babbage y su máquina analítica, y la razón de que importe es que fue la **primera máquina programable**: en lugar de estar cableada para una sola cuenta, recibía su programa en tarjetas perforadas. La idea de la tarjeta la había inventado Jacquard para controlar telares: agujeros que levantaban o bajaban palancas y así modificaban el dibujo de la tela. Babbage la tomó para su máquina. Sus diseños eran correctos pero la máquina no se pudo construir en su época porque la industria metalúrgica no tenía la precisión mecánica necesaria; una construcción posterior (la clase habla de 1930) mostró que los planos estaban bien y que el problema era solo tecnológico. De la máquina programable nace la profesión de programador, y Ada Lovelace se presenta como la primera programadora (las dos clases aclaran que hay quien lo considera un mito, y el lenguaje Ada lleva su nombre en homenaje).

La tarjeta perforada resultó útil también para procesar información masiva. Hollerith creó un sistema de tabulación para el censo de Estados Unidos de 1890 y fundó la CTR (*Computing Tabulating Recording*), con Thomas Watson como presidente; en 1924 Watson la rebautizó International Business Machines, es decir IBM. La tarjeta se usó hasta bien avanzado el siglo XX: el docente cuenta que programó con "decks" de tarjetas, una línea de código por tarjeta, y que lo peor que podía pasar era que el mazo se cayera y se mezclara.

> **Lo que dijo el docente — Clase 01 (2022), p010 `00:45:18`:** Babbage pensó la máquina analítica "en la segunda mitad del siglo XIX"; "la novedad […] es que fue la primer máquina programable. ¿Programable cómo? Por tarjetas", que Jacquard había inventado para la industria textil. Una construcción posterior "demostraron que efectivamente los [planos] estaban bien" (la transcripción dice "plenos"): el problema "era simplemente tecnológico, de disponibilidad de la precisión adecuada". Sobre Hollerith: creó un sistema para procesar el censo de 1890 y "a partir de ahí creó la compañía llamada CTR, Computing Tabulating Recording".

> **Fuente (a, oficial; transcripciones de clase):** Clase 01 (2022): `2022_clase_01_presentacion_e_introduccion.md`, `p008`–`p011` (`00:35:11–00:55:20`). Clase 01 (2014): `2014_clase_01_introduccion.md`, `p011`–`p014` (`00:50:50–01:10:54`).

### 2.3 La era del relé y el primer bug

A comienzos del siglo XX aparecen empresas que fabrican calculadoras y registradoras, y con ellas fondos para mejorar esas máquinas, que eran mecánicas o electromecánicas. El primer paso es la **era del relé**, un dispositivo electromagnético que venía de la telefonía automática y en el que una corriente controla el paso de otra, es decir, una llave controlada. El docente subraya que ese concepto de llave controlada es el que después permite construir computadoras. Con relés se hicieron dos máquinas: la Z3 de Konrad Zuse (1941), de 2600 relés, binaria, con punto flotante y 64 palabras de memoria, destruida en un bombardeo en 1944; y la Harvard Mark I (1944), diseñada por Howard Aiken, de IBM, para la Universidad de Harvard, con 3500 relés, decimal, 800 km de cables, 72 palabras de memoria y programable por llaves y tarjetas perforadas.

De la Mark I viene el término *bug*. La bitácora de la máquina registra una polilla pegada con cinta en la hoja, hallada en el relé número 70 del panel F, que provocaba un error. De ahí el término *debug*: literalmente, sacar los insectos. Las dos clases atribuyen el hallazgo a Grace Hopper y aclaran que hay quien lo discute; lo que se atribuye con seguridad al equipo de la Mark I es haber popularizado el término. El docente es explícito en que fue un bug de la máquina, no de un programa.

> **Lo que dijo el docente — Clase 01 (2022), p012 `00:55:22`:** "para ser totalmente honestos, intelectualmente honestos, no fue un bug en un programa. Era un bug en la computadora." Sobre quién lo descubrió: "muchos dicen que no fue ella […] Debug es algo que impuso el equipo de trabajo de la Mark I, ya sea quien haya sido el que realmente encontró el bichito".

> **Fuente (a, oficial; transcripciones de clase):** Clase 01 (2022): `p011`–`p012` (`00:50:21–01:00:24`). Clase 01 (2014): `p014`–`p016` (`01:05:53–01:21:04`).

### 2.4 La era electrónica: ENIAC, programa almacenado y primera generación

Casi al mismo tiempo que los relés se desarrollaban los primeros componentes electrónicos, las válvulas o tubos de vacío, que también controlan una corriente con otra o con un voltaje pero sin partes móviles. Con ellas se construyó la **ENIAC** (*Electronic Numerical Integrator and Computer*), desarrollada en la Moore School de la Universidad de Pensilvania para el Ballistic Research Laboratory del Ejército de Estados Unidos, en plena Segunda Guerra, para calcular mejor la puntería de los cañones. Tenía 18 000 válvulas, 5 millones de conexiones soldadas a mano, 26 m de largo y 30 toneladas, consumía 170 kW, era decimal y hacía 5000 sumas por segundo. Se programaba por cables y llaves rotativas: no tenía programa almacenado, así que cambiar de problema obligaba a recablear. Tenía además un MTBF (*Mean Time Between Failures*, tiempo medio entre fallas) de 5,6 horas, o sea que fallaba con mucha frecuencia. Las clases aclaran que la primera computadora electrónica fue en realidad Colossus (Bletchley Park, Reino Unido), destruida al terminar la guerra y conocida recién cuando se desclasificó la documentación.

La limitación de la ENIAC es la que resuelve el **programa almacenado**: si el programa está en la misma memoria que los datos, cambiar de tarea es cargar otro contenido en memoria y no recablear. La Clase 01 (2022) dice que la Manchester Baby corrió el 21 de junio de 1948 el primer programa almacenado (escrito por Tom Kilburn) y presenta a la EDVAC como la primera computadora con programa almacenado construida en Estados Unidos, basada en el diseño de la ENIAC y en el trabajo de John von Neumann, quien definió el concepto arquitectónico que prevalece hasta hoy y que es el que se estudia en el curso. La Clase 01 (2014) agrega la EDSAC (Universidad de Cambridge), cuyo primer programa se ejecutó en 1949. Las máquinas con programa almacenado de fines de los 40 y principios de los 50, construidas con válvulas, son la **primera generación**.

> **Lo que dijo el docente — Clase 01 (2022), p014 `01:05:27`:** "John von Neumann […] es el considerado el padre de las [computadoras] modernas porque él diseñó el concepto arquitectónico que prevalece hasta el día de hoy y es el que vamos a estudiar durante el curso." En p015 (`01:10:29`): las computadoras con programa almacenado "como la EDSAC, la EDVAC y todas las que se construyeron a fines de los 40, principios de los 50, se consideran la primera generación de computadoras".

> **Del libro — Stallings 8e, sec. 2.1, pág. impresa 18 (visor 41):** la idea del programa almacenado se publicó por primera vez en una propuesta de von Neumann de 1945 para la EDVAC. La descripción de la ENIAC está en las págs. impresas 17–18 (visor 40–41).

> **Fuente (a, oficial; transcripciones de clase):** Clase 01 (2022): `p012`–`p015` (`00:55:22–01:15:30`). Clase 01 (2014): `p016`–`p019` (`01:15:58–01:36:10`). Notas 13, sec. 13.1, pág. 2 (`Material_Curso/Temario/09_Maquina_Logica_General/Notas_13_Arquitectura_Von_Neumann_2025_v4.3a.pdf`).

### 2.5 Transistores y circuitos integrados: segunda y tercera generación

Las máquinas de válvulas tenían problemas de consumo, tamaño y costo, y la **segunda generación** los ataca reemplazando las válvulas por transistores. La Clase 01 (2014) nombra la IBM 1401 y la PDP-1. Stallings da dos datos de contexto: el transistor se inventó en Bell Labs en 1947 y DEC entregó la PDP-1 en 1957 (pág. impresa 25–26, visor 48–49; el año que da cada clase para la PDP-1 difiere, ver Sección 2.9).

La **tercera generación** es la del circuito integrado, que reúne muchos transistores en una misma pastilla. La máquina más representativa es la **IBM 360 (1964)**, que la clase presenta como la primera para la que se escribió un sistema operativo (el DOS, *Disk Operating System*, nace en 1966). Stallings aporta el sentido profundo de ese hito: el circuito integrado se inventó en 1958 y la IBM anunció el System/360 en 1964, la primera familia planificada de computadoras, es decir, modelos de distinto precio y desempeño con la misma arquitectura (idea que se retoma en la Sección 3.1). Con la IBM 370 las clases mencionan la virtualización. La Clase 01 (2022) cuenta además que la PDP-11 fue la máquina de UNIX y del lenguaje C, y que el **VAX 11/780**, evolución a 32 bits de la PDP-11, fue la máquina de referencia de las universidades: se suponía que ejecutaba un millón de instrucciones por segundo (1 MIPS) y las demás máquinas se medían contra ella.

> **Del libro — Stallings 8e, sec. 2.1, págs. impresas 29 y 31–32 (visor 52 y 54–55):** el circuito integrado se inventó en 1958 y IBM anunció el System/360 en 1964 como la primera familia planificada de computadoras.

> **Fuente (a, oficial; transcripciones de clase):** Clase 01 (2022): `p015`–`p017` (`01:10:29–01:25:35`). Clase 01 (2014): `p019`–`p021` (`01:31:10–01:46:14`).

### 2.6 Microprocesadores y computadora personal

Un **microprocesador** es una computadora (CPU) completa en un solo chip, lo que habilita la computación personal. Intel produjo el 4004 (4 bits, que las clases ubican en 1970) y luego el 8008 y el 8080 (8 bits). La Altair 8800 (Ed Roberts), que usaba el 8080, popularizó el término *personal computer*, y para esa máquina se creó el sistema operativo CP/M (*Control Program for Microcomputers*) de Gary Kildall (Digital Research). Las dos clases dicen que no hubo acuerdo claro sobre una "cuarta generación" y la Clase 01 (2022) agrega que "esto de las generaciones se dejó de usar hace unos años".

Lo que cambió la industria con Apple fue la **arquitectura abierta**. Steve Jobs y Steve Wozniak fundaron Apple, y el Apple II traía ranuras de expansión y el manual con el circuito completo, de modo que cualquiera podía copiarlo o ampliarlo. Eso dio origen a fabricantes de clones y de tarjetas de expansión, en contraste con el mundo propietario previo, donde todo dependía del fabricante. IBM entró al mercado personal en agosto de 1981 con el IBM PC, que en el primer mes vendió 13 000 unidades. Para competir con Apple adoptó también arquitectura abierta y ranuras, y aparecieron los clones. Eligió a **Intel** como proveedor de microprocesadores y a **Microsoft** para el sistema operativo (PC-DOS) porque Digital Research no quiso vender CP/M; de ahí nace el estándar **Wintel** (Windows + Intel). La Clase 01 (2014) agrega que el IBM PC tenía un microprocesador de 16 bits y 64 KB de memoria ampliables a 256 KB.

> **Lo que dijo el docente — Clase 01 (2022), p019 `01:30:36`:** el Apple II "tenía una arquitectura abierta. Cuando uno compraba la máquina, venía el manual con el circuito de la máquina. […] Eso que hizo, cambió la industria. […] han nacido los fabricantes de clones. También nacieron los fabricantes de tarjetas de expansión". En p018 (`01:25:35`) describe el mundo previo: "[c]ada fabricante construía sus modelos, sus cosas y nada era intercambiable, nada era interoperable".

> **Del libro — Stallings 8e, sec. 2.1, págs. impresas 36–37 (visor 59–60):** microprocesadores Intel (el 4004 se fecha en 1971 en Stallings; ver Sección 2.9).

> **Fuente (a, oficial; transcripciones de clase):** Clase 01 (2022): `p017`–`p020` (`01:20:35–01:40:39`). Clase 01 (2014): `p021`–`p024` (`01:41:11–02:01:16`).

### 2.7 RISC y ARM

Los procesadores RISC (*Reduced Instruction Set Computer*) aparecen a fines de los 80 como competencia de Intel y quedan relegados a nichos, por ejemplo servidores. En los 2000, el iPod (2000), el iPhone (2007) y el iPad (2010) usan procesadores ARM, y con Android (de Google, sobre un kernel de Linux) la combinación ARM más Android domina el móvil. Las Notas de Teórico agregan que el término RISC lo acuñaron trabajos de Berkeley y Stanford publicados en 1980 y que, por contraposición, el resto de las arquitecturas pasaron a llamarse CISC (*Complex Instruction Set Computer*).

> **Fuente (a, oficial):** Clase 01 (2022), `p024`–`p025` (`01:55:49–02:02:52`); Notas 13, sec. 13.2.1, pág. 4. Las clases también cubren Lisa, Macintosh, Xerox, Windows y Office (2022: `p021`–`p024`; 2014: `p024`–`p027`); no las desarrollo porque no están entre los hitos que se toman para este módulo.

### 2.8 Generaciones según Stallings

Las dos clases numeran las generaciones hasta la cuarta. Stallings da una tabla con fechas aproximadas y tecnología por generación, que sirve para ubicar los hitos anteriores; las clases no la usan.

<div class="bloque">

> **Visual — tabla:** generaciones de computadoras según Stallings 8e, Tabla 2.2 "Computer Generations", pág. impresa 26 (visor 49). La traducción de las tecnologías es propia.

| Generación | Fechas aproximadas | Tecnología |
|---|---|---|
| 1 | 1946–1957 | Tubo de vacío |
| 2 | 1958–1964 | Transistor |
| 3 | 1965–1971 | Integración en pequeña y mediana escala |
| 4 | 1972–1977 | Integración en gran escala |
| 5 | 1978–1991 | Integración en muy gran escala |
| 6 | 1991– | Integración en ultra gran escala |

</div>

> **Del libro — Stallings 8e, Tabla 2.2, pág. impresa 26 (visor 49).**

### 2.9 Datos que no coinciden entre fuentes

Para estudiar, quedate con lo que dicen las clases del curso; el resto está para que sepas que existe la diferencia. No hay una fuente en el repositorio que diga cuál es el dato "correcto" en cada caso.

<div class="bloque">

> **Visual — tabla:** discrepancias entre la Clase 01 (2022), la Clase 01 (2014), las Notas 13 y Stallings 8e.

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

</div>

Además hay años de las transcripciones automáticas que no uso porque son incoherentes con el orden cronológico que cuenta el propio docente: la IBM 1401 aparece como "1859" en la Clase 01 (2022) (`p015`); la Altair 8800 como "1964" en las dos clases (2022: `p017`; 2014: `p021`); y Apple como "1965" en la Clase 01 (2014) (`p022`). Sin los videos no se puede decir qué dijo realmente el docente.

---

## 3. Arquitectura frente a organización y bloques de von Neumann (anticipo)

Este tema se desarrolla en los módulos **09 (Máquina Lógica General / Arquitectura von Neumann)** y **10 (CPU)**. Acá va solo lo que hace falta para la pregunta del examen de diciembre de 2013, que está en la Parte III.

### 3.1 Arquitectura y organización

La distinción entre arquitectura y organización responde a una necesidad práctica: poder cambiar cómo está construida una máquina sin obligar a reescribir los programas que corren en ella. La **arquitectura** es lo que el programador ve y de lo que depende su código (qué instrucciones existen, qué registros hay, cómo se manejan las interrupciones). La **organización** es cómo se implementa eso en circuitos, y puede cambiar de un modelo a otro sin que el programador lo note. Por eso un fabricante puede ofrecer una familia de máquinas con la misma arquitectura y distinta organización, y con ello distinto precio y desempeño, protegiendo la inversión de sus clientes en software. Los tres textos del repositorio (Notas 13, solución oficial de 2013 y Stallings) dicen lo mismo en lo esencial: arquitectura es lo visible para el programador y organización es cómo se implementa.

El ejemplo clásico de Stallings es la multiplicación. Que la computadora tenga o no una instrucción de multiplicar es una decisión de arquitectura; que esa instrucción se implemente con una unidad multiplicadora especial o con el uso repetido de la unidad de suma es una decisión de organización. Para el programador ambas máquinas se ven igual: cambia solo la velocidad y el costo.

<div class="bloque">

> **Visual — tabla:** arquitectura frente a organización según tres fuentes: Stallings 8e (sec. 1.1, págs. impresas 9–10), la solución oficial del examen de diciembre de 2013 y las Notas 13 (sec. 13.1, pág. 2). La traducción de Stallings es propia.

| Criterio | Arquitectura | Organización |
|---|---|---|
| **Definición** (Stallings, sec. 1.1, pág. impresa 9) | Atributos del sistema **visibles para el programador**; dicho de otra forma, los que tienen un impacto directo en la ejecución lógica de un programa. | Las **unidades operacionales y sus interconexiones** que realizan las especificaciones de la arquitectura. |
| **Definición** (solución oficial, examen dic. 2013, P3) | "El conjunto de recursos visibles para el programador (por ejemplo set de instrucciones, set de registros, mecanismo de interrupciones, etc)". | "La forma en que se implementa en hardware una Arquitectura". |
| **Definición** (Notas 13, sec. 13.1, pág. 2) | — | Se la menciona como "los circuitos lógicos (la organización) que implementan la arquitectura". |
| **Ejemplos** (Stallings, pág. impresa 9) | El repertorio de instrucciones, la cantidad de bits que representan cada tipo de dato, los mecanismos de E/S y las técnicas de direccionamiento de memoria. | Detalles de hardware transparentes al programador: señales de control, interfaces entre la computadora y los periféricos, tecnología de memoria usada. |
| **Multiplicación** (Stallings, pág. impresa 9) | Que exista o no una instrucción de multiplicar. | Si se implementa con una unidad multiplicadora especial o con la unidad de suma usada repetidamente. |
| **Familias de máquinas** (Stallings, págs. impresas 9–10) | Un fabricante ofrece una familia de modelos con la misma arquitectura. | Los modelos difieren en organización y, por eso, en precio y desempeño. La arquitectura System/370 (introducida en 1970) se mantuvo con nuevos modelos para proteger la inversión de los clientes en software. |

</div>

<div class="bloque">

> **⚑ Preguntado en:** Examen de diciembre de 2013, Pregunta 3 ("Explique la diferencia entre Arquitectura y Organización de una computadora") — `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2013/solExArqComp20131223.pdf`, págs. 1–2. La letra y la solución están en la Parte III: [Ejercicio 1](#ejercicio-1-examen-diciembre-2013-pregunta-3-completa) y [S.1](#s1-examen-diciembre-2013-pregunta-3-oficial).

</div>

> **Del libro — Stallings 8e, sec. 1.1, págs. impresas 9–10 (visor 32–33):** la arquitectura es el conjunto de atributos visibles para el programador, con impacto directo en la ejecución lógica de un programa; la organización son las unidades operacionales y sus interconexiones que realizan las especificaciones de la arquitectura. Stallings agrega que en las microcomputadoras la relación entre ambas es muy estrecha, porque los cambios de tecnología influyen en la organización y también llevan a arquitecturas más complejas (pág. impresa 10); las Notas 13 y la solución de 2013 no tratan ese punto. La fe de erratas no modifica estas páginas.

> **Material no oficial — `Material_Curso/Material_Complementario_No_Oficial/Resumenes_Estudiantes/2025_resumen_examen_completo.pdf`, pág. 24 (sec. 11.2, "Arquitectura de una Computadora"):** resumen de estudiante que distingue "arquitectura" de "organización": la arquitectura es "la visión funcional (el conjunto de recursos que 've' el programador)", mientras que la organización es "la forma en que se construye una cierta arquitectura en base a circuitos lógicos". Coincide con las fuentes oficiales; el mismo texto está en `2025_resumen_1er_parcial.pdf`, pág. 24.

> **Fuente (a, oficial):** `Material_Curso/Temario/09_Maquina_Logica_General/Notas_13_Arquitectura_Von_Neumann_2025_v4.3a.pdf`, sec. 13.1, pág. 2; `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2013/solExArqComp20131223.pdf`, pág. 2 (solución oficial de P3). **(c, bibliografía):** Stallings 8e, sec. 1.1, págs. impresas 9–10.

### 3.2 Los bloques de von Neumann

Según las Notas de Teórico, una arquitectura de von Neumann tiene **tres bloques constructivos básicos**: la CPU, la Memoria y la Entrada/Salida, interconectados por un bus que tiene líneas de datos, de dirección y de control. La CPU ejecuta los programas; la memoria guarda tanto el programa (un conjunto de instrucciones ordenado lógicamente) como los datos (operandos y resultados), que es lo que distingue al modelo de von Neumann del programa cableado de la ENIAC; y la Entrada/Salida comunica el computador con el mundo exterior, ya sean usuarios u otras computadoras. El bus único que los une es lo que hace que todos los bloques "se hablen" por el mismo camino.

<div class="bloque">

> **Visual — diagrama de bloques:** los tres bloques de von Neumann y el bus (datos, direcciones, control). Dibujado acá a partir del texto de Notas 13, sec. 13.1, pág. 2 (no es la figura copiada; si el PDF final reproduce la figura, tomarla de esa página).

```text
        +-----+      +-----+      +-----+
        | CPU |      | MEM |      | E/S |      MEM = Memoria
        +--+--+      +--+--+      +--+--+
           |            |            |
   ========+============+============+=======  Bus (datos, direcciones, control)
```

</div>

> **Fuente (a, oficial):** `Material_Curso/Temario/09_Maquina_Logica_General/Notas_13_Arquitectura_Von_Neumann_2025_v4.3a.pdf`, sec. 13.1, pág. 2. **(c, bibliografía, para contrastar):** Stallings 8e, sec. 1.1, pág. impresa 9.

Qué hay dentro de la CPU (ALU, unidad de control, banco de registros: Notas 13, pág. 3) y qué elementos caracterizan una arquitectura particular se trabaja en los módulos 09 y 10. Esos elementos son seis: set de instrucciones, formato de instrucción, set de registros, modos de direccionamiento, manejo de la E/S y manejo de interrupciones (Notas 13, sec. 13.2, págs. 3–4). Importan acá porque el examen de diciembre de 2013 pide "tres elementos" y la solución oficial nombra tres de esos seis.

<div class="bloque">

> **⚑ Preguntado en:** Examen de diciembre de 2025, Pregunta 3 a) ("Describa tres elementos que permiten caracterizar una Arquitectura von Neumann") — `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2025/solExAC202512.pdf`, pág. 1. Ver [Ejercicio 2](#ejercicio-2-examen-diciembre-2025-pregunta-3-a) y [S.2](#s2-examen-diciembre-2025-pregunta-3-a-oficial). Otras preguntas sobre von Neumann (exámenes de 2012, 2014 y 2015, parciales 2018, 2021 y simulacro 2024) están en la [referencia cruzada de la Parte III](#referencia-cruzada-otras-preguntas-sobre-von-neumann).

</div>

---

# Parte II: Cómo responder preguntas de este tema

**Secciones de esta parte:**

- [Ejemplo resuelto: Examen diciembre 2013, Pregunta 3](#ejemplo-resuelto-examen-diciembre-2013-pregunta-3)
- [Método para este tipo de pregunta](#método-para-este-tipo-de-pregunta)
- [Errores frecuentes](#errores-frecuentes)

El tema 00 se pregunta en examen solo a través de la distinción **Arquitectura / Organización** (más la caracterización de von Neumann). No hay ejercicios de cuentas ni de código en este módulo. El método sale de cómo estructura la respuesta la cátedra en la solución oficial del examen de diciembre de 2013.

### Ejemplo resuelto: Examen diciembre 2013, Pregunta 3

> **Origen:** Examen de Arquitectura de Computadoras, 23 de diciembre de 2013, Pregunta 3. `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2013/solExArqComp20131223.pdf`, letra en la pág. 1 y solución oficial en la pág. 2. La letra completa está en la Parte III y la solución, transcrita, en el Anexo S.

La pregunta tiene **dos pedidos** y la solución oficial los contesta en ese orden, en dos párrafos cortos. Primero define Arquitectura como el conjunto de recursos visibles para el programador y da tres ejemplos entre paréntesis (set de instrucciones, set de registros, mecanismo de interrupciones). Después define Organización en una frase, por contraposición: cómo se implementa en hardware una Arquitectura. Recién entonces pasa al segundo pedido y nombra **exactamente tres** elementos que diferencian dos arquitecturas von Neumann: son los mismos tres que dio como ejemplos al definir arquitectura ("Como fue mencionado arriba"). Se ve que la respuesta está pensada para que el segundo pedido se apoye en el primero: si se definió bien qué es arquitectura, los tres elementos salen de ahí.

<div class="bloque">

> **Visual — tabla:** correspondencia entre lo que pide la letra de 2013 y lo que hace la solución oficial (pág. 2 del PDF).

| Paso | Qué pide la letra | Qué hace la solución oficial |
|---|---|---|
| 1 | "Explique la diferencia entre Arquitectura y Organización" | Define **Arquitectura** como el conjunto de recursos visibles para el programador, con tres ejemplos entre paréntesis. |
| 2 | (idem) | Define **Organización** en una frase, por contraposición: cómo se implementa en hardware una Arquitectura. |
| 3 | "Describa tres elementos que permitan diferenciar dos arquitecturas Von Neumann diferentes" | Nombra tres: set de instrucciones, set de registros y mecanismo de interrupciones. |

</div>

### Método para este tipo de pregunta

Cómo se traduce el ejemplo en un método (**(b) lectura propia de la solución oficial**, no una regla publicada por la cátedra):

1. **Contestá cada pedido de la letra por separado y en orden.** La solución oficial no mezcla la parte de arquitectura/organización con la de los tres elementos.
2. **Definí con la palabra clave que usa el curso.** Arquitectura: "visible para el programador". Organización: "cómo se implementa". Las Notas 13 (pág. 2) y Stallings (pág. impresa 9) usan la misma distinción.
3. **Acompañá la definición de Arquitectura con ejemplos concretos.** La solución oficial los pone entre paréntesis. Ejemplo de Stallings para las dos caras (c): que exista una instrucción de multiplicar es de arquitectura; cómo se la implementa es de organización.
4. **Si la letra pide una cantidad, da esa cantidad.** La letra de 2013 dice "tres elementos" y la solución nombra tres. En cambio, la solución oficial de 2025 (Anexo S) enumera seis cuando la letra pide tres: el documento no dice si hace falta dar todos los elementos o alcanza con tres, así que ante la duda describí bien los tres que pide la letra.
5. **Para "describa tres elementos", usá la lista de las Notas 13, sec. 13.2.** Los seis elementos son: set de instrucciones, formato de instrucción, set de registros, modos de direccionamiento, manejo de la E/S y manejo de interrupciones. Elegí los que sepas describir.

### Errores frecuentes

No encontré en los archivos del repositorio una fuente que liste los errores frecuentes en esta pregunta. No los invento: ver [Faltantes](#faltantes).

---

# Parte III: Ejercicios para hacer

**Secciones de esta parte:**

- [Ejercicio 1: Examen diciembre 2013, Pregunta 3 (completa)](#ejercicio-1-examen-diciembre-2013-pregunta-3-completa)
- [Ejercicio 2: Examen diciembre 2025, Pregunta 3 a)](#ejercicio-2-examen-diciembre-2025-pregunta-3-a)
- [Referencia cruzada: otras preguntas sobre von Neumann](#referencia-cruzada-otras-preguntas-sobre-von-neumann)

Solo la letra, copiada literal del PDF, sin solución. Las soluciones están en el [Anexo S](#anexo-s-soluciones).

### Ejercicio 1: Examen diciembre 2013, Pregunta 3 (completa)

<div class="bloque">

> **Origen:** Examen de Arquitectura de Computadoras, período diciembre 2013, 23 de diciembre de 2013, Pregunta 3. `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2013/solExArqComp20131223.pdf`, pág. 1. Solución: [S.1](#s1-examen-diciembre-2013-pregunta-3-oficial).

> Explique la diferencia entre Arquitectura y Organización de una computadora. Describa tres elementos que permitan diferenciar dos arquitecturas Von Neumann diferentes.

</div>

### Ejercicio 2: Examen diciembre 2025, Pregunta 3 a)

<div class="bloque">

> **Origen:** Examen de Arquitectura de Computadoras, 15 de diciembre de 2025, Pregunta 3, ítem a) (solo la parte de caracterizar von Neumann; el ítem b), sobre Harvard, no se copia acá). `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2025/solExAC202512.pdf`, pág. 1. Solución: [S.2](#s2-examen-diciembre-2025-pregunta-3-a-oficial).

> a) Describa tres elementos que permiten caracterizar una Arquitectura von Neumann.

</div>

### Referencia cruzada: otras preguntas sobre von Neumann

No se trabajan en este módulo: se listan para saber dónde están. Son preguntas de los módulos 09 y 10.

<div class="bloque">

> **Visual — tabla:** preguntas de pruebas anteriores sobre von Neumann y su ubicación.

| Evaluación | Pregunta | Archivo (carpeta `Material_Curso/Pruebas_anteriores/`) | Páginas |
|---|---|---|---|
| Examen julio 2012 | P1 | `Letras y soluciones - Exámenes Anteriores-20261125/2012/solExAC20120723.pdf` | letra pág. 1; solución pág. 3 |
| Examen diciembre 2014 | P3 | `Letras y soluciones - Exámenes Anteriores-20261125/2014/letExAC201412.pdf` (letra) y `.../2014/solExAC201412.pdf` (solución) | letra pág. 1; solución pág. 3 |
| Examen julio 2015 | P1 | `Letras y soluciones - Exámenes Anteriores-20261125/2015/solExAC201507.pdf` | letra pág. 1; solución pág. 3 |
| Parcial 2018 | P1 | `Letras y soluciones - Parciales Anteriores-20261125/solParcial2018.pdf` | pág. 1 |
| Simulacro del primer parcial 2024 | P1 | `Letras y soluciones - Parciales Anteriores-20261125/2024/simulacro_primer_parcial_2024.pdf` | solución pág. 4 según el inventario |
| Parcial 2021 | P4 | `Letras y soluciones - Parciales Anteriores-20261125/solParcial2021.pdf` | págs. 4–5 según el inventario |

</div>

> **Verificación hecha para esta tabla:** comprobé que los archivos existen y que mencionan a von Neumann en las páginas indicadas para los exámenes de 2012, 2014 y 2015 y para el parcial de 2018. Los números de pregunta y las páginas del simulacro 2024 y del parcial 2021 vienen del inventario del explorador y no los releí.

**Faltante:** para historia de las computadoras no hay ninguna pregunta de parcial o examen en los archivos (ver [Faltantes](#faltantes)), por lo que esta parte no tiene ejercicios sobre ese tema.

---

# Anexo S: Soluciones

**Secciones de este anexo:**

- [S.1 Examen diciembre 2013, Pregunta 3 (oficial)](#s1-examen-diciembre-2013-pregunta-3-oficial)
- [S.2 Examen diciembre 2025, Pregunta 3 a) (oficial)](#s2-examen-diciembre-2025-pregunta-3-a-oficial)

### S.1 Examen diciembre 2013, Pregunta 3 (oficial)

<div class="bloque">

> **Fuente (a, oficial):** `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2013/solExArqComp20131223.pdf`, pág. 2. Transcripción literal del PDF (el texto extraído tiene un salto de línea en medio de oraciones; los uní).

> **Respuesta:** La Arquitectura de una Computadora, es el conjunto de recursos visibles para el programador (por ejemplo set de instrucciones, set de registros, mecanismo de interrupciones, etc). La Organización, por otro lado, refiere a la forma en que se implementa en hardware una Arquitectura.
>
> Como fue mencionado arriba, tres elementos que diferencian dos arquitecturas Von Neumann entre sí, son: el Set de Instrucciones, el Set de Registros, y el mecanismo de interrupciones utilizado.

</div>

Control propio (c): coincide con Stallings 8e, pág. impresa 9, y con Notas 13, pág. 2 y págs. 3–4, que incluyen esos tres elementos entre los seis que caracterizan a una arquitectura.

### S.2 Examen diciembre 2025, Pregunta 3 a) (oficial)

<div class="bloque">

> **Fuente (a, oficial):** `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2025/solExAC202512.pdf`, págs. 3–4 ("Solución Pregunta 3", ítem a). Transcripción del PDF; no copio el ítem b).

> a) Los elementos que permiten caracterizar a una arquitectura von Neumann son:
> - Set de Instrucciones: la cantidad de instrucciones disponibles y la calidad y complejidad de las operaciones implementadas en el hardware de la CPU.
> - Formato de Instrucción: la forma en que se codifican las instrucciones.
> - Set de Registros: la cantidad de registros disponibles al programador, así como la función que pueden cumplir (ej: origen o destino de operaciones, almacenamiento de direcciones de operandos).
> - Modos de Direccionamiento: formas de generar las direcciones para hallar los operandos o almacenar los resultados de las operaciones.
> - Manejo de la Entrada/Salida: forma de comunicación con los "periféricos" (dispositivos que implementan la interacción con el mundo exterior).
> - Manejo de Interrupciones: forma de invocar, priorizar y configurar interrupciones.

</div>

Observación (c, propia, verificada): la letra pide tres elementos y la solución oficial lista seis. Los seis coinciden con la lista de Notas 13, sec. 13.2, págs. 3–4, y los tres de la solución de 2013 (set de instrucciones, set de registros, interrupciones) están entre ellos. El documento no aclara si la corrección exige los seis o alcanzan tres.

---

# Anexo A: Siglas de este documento

| Sigla | Significado | Fuente de la expansión |
|---|---|---|
| **ALU** | *Arithmetic Logic Unit*: unidad aritmético-lógica | Notas 13, pág. 3 |
| **ARM** | Familia de procesadores; la transcripción de la Clase 01 (2022) la expande como "Advanced Risk Machine" | Clase 01 (2022), `p024` |
| **CISC / RISC** | *Complex / Reduced Instruction Set Computer*: computadora de conjunto de instrucciones complejo / reducido | Notas 13, sec. 13.2.1, pág. 4 |
| **CP/M** | *Control Program for Microcomputers* | Clase 01 (2022), `p017` |
| **CPU** | *Central Processing Unit*: unidad central de proceso | Notas 13, pág. 2 |
| **CTR** | *Computing Tabulating Recording* | Clase 01 (2022), `p010` |
| **DOS** | *Disk Operating System*: sistema operativo de disco | Clase 01 (2022), `p015` |
| **E/S** | Entrada/Salida | Notas 13, pág. 2 |
| **EDSAC** | Computadora de la Universidad de Cambridge; las fuentes de este módulo no expanden la sigla | Clase 01 (2014), `p019` |
| **EDVAC** | *Electronic Discrete Variable Automatic Computer* (Clase 01 (2014), `p018`); Stallings la escribe *Electronic Discrete Variable Computer* | Clase 01 (2014); Stallings 8e, pág. impresa 18 |
| **ENIAC** | *Electronic Numerical Integrator and Computer* | Clase 01 (2014), `p016`; Stallings 8e, pág. impresa 17 |
| **IBM** | *International Business Machines* | Clase 01 (2022), `p011` |
| **MIPS** | *Millions of Instructions Per Second*: millones de instrucciones por segundo ("un MIPS") | Clase 01 (2022), `p017` |
| **MTBF** | *Mean Time Between Failures*: tiempo medio entre fallas | Clase 01 (2014), `p017` |
| **PC** | *Personal Computer*: computadora personal | Clase 01 (2022), `p017` |
| **ROM / RAM** | *Read-Only Memory* / *Random Access Memory*: memoria de solo lectura / de acceso aleatorio. Se mencionan en el dato del Apolo 11; el curso las trata en el módulo 06 | Clase 01 (2022), `p009` |
| **Wintel** | Estándar Windows + Intel | Clase 01 (2022), `p020` |

---

# Anexo B: Registro de fuentes

Rutas relativas a la raíz del repositorio. Comprobé que cada archivo existe.

| Ruta | Tipo | Dónde se usa |
|---|---|---|
| `Material_Curso/General/programa-arqcomp-2024_vigente.pdf` y `.md` | (a) programa vigente | Portada, 1 (págs. PDF 4–5) |
| `Material_Curso/General/ObjetivosdeaprendizajeArquitectura2026.pdf` y `.md` | (a) objetivos 2026 | Portada (pág. PDF 3) |
| `Material_Curso/OpenFING/Teorico_2022/2022_clase_01_presentacion_e_introduccion.md` | (a) transcripción, Clase 01 (2022) | 1, 2 |
| `Material_Curso/OpenFING/Teorico_2014/2014_clase_01_introduccion.md` | (a) transcripción, Clase 01 (2014) | 1, 2 |
| `Material_Curso/Temario/00_Introducción_al_curso/introducci_n.md` | (a) índice del tema (solo enlaces) | Portada |
| `Material_Curso/Temario/09_Maquina_Logica_General/Notas_13_Arquitectura_Von_Neumann_2025_v4.3a.pdf` | (a) Notas de Teórico | 2, 3 (págs. 2–4) |
| `Material_Curso/Pruebas_anteriores/indice_por_temas_parciales_examenes.md` | (a) | Portada |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2013/solExArqComp20131223.pdf` | (a) examen con solución | 3.1, Partes II y III, Anexo S |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2025/solExAC202512.pdf` | (a) examen con solución | 3.2, Parte III, Anexo S |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2012/solExAC20120723.pdf` | (a) referencia cruzada | Parte III |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2014/letExAC201412.pdf` y `.../2014/solExAC201412.pdf` | (a) referencia cruzada | Parte III |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2015/solExAC201507.pdf` | (a) referencia cruzada | Parte III |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2018.pdf` | (a) referencia cruzada | Parte III |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2024/simulacro_primer_parcial_2024.pdf` | (a) referencia cruzada | Parte III |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2021.pdf` | (a) referencia cruzada | Parte III |
| `Material_Curso/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` | (c) bibliografía complementaria | 2, 3 (págs. impresas 9–10, 17–18, 25–26, 29, 31–32, 36–37) |
| `Material_Curso/Bibliografia/COA-Errata/Errata-COA8e-0911.pdf` | (c) fe de erratas | 1, 3.1 |
| `Material_Curso/Bibliografia/README_bibliografia.md` | (a) mapeo de bibliografía | 1 |
| `Material_Curso/Material_Complementario_No_Oficial/Resumenes_Estudiantes/2025_resumen_examen_completo.pdf` | Material no oficial (resumen de estudiante) | 3.1 (pág. 24) |

---

# Faltantes

**Se sacó del módulo anterior por no tener respaldo en las fuentes del tema:**

| Qué se sacó | Por qué |
|---|---|
| **"La máquina multinivel"** (antigua sec. 1.2, con el diagrama de seis niveles) | No está en ningún material del curso ni en la bibliografía del programa. En las dos clases 01 no aparece la palabra "multinivel" (verificado con búsqueda de texto). La Clase 01 (2022), `p007`, solo nombra a Tanenbaum como libro de consulta, y Tanenbaum no figura en la bibliografía del programa. |
| **"Por qué las computadoras son binarias / principio de falla física"** (antigua sec. 2.3) | Pasa al módulo 01, donde lo respaldan la Clase 02 (2014), `p001`–`p002`, y la Clase 02 (2022), `p002`. En este módulo no se desarrolla. |
| Contenido de Morris Mano Cap. 1.1, Bryant y O'Hallaron Cap. 1, Ley de Amdahl, y las "cuatro funciones" y el diagrama de bloques de Stallings Cap. 1 y 3 | Las fuentes definidas para este módulo son el programa, General/, las clases 01 y los libros solo para historia y para arquitectura/organización. No volví a verificar esos pasajes, así que no los dejo afirmados. |
| Tabla de hitos del módulo anterior (Quipu, Anticitera, Colossus, IBM 1401, PDP-1, UNIX, Lisa, etc.) y sus marcas de tiempo | La cronología se rehízo leyendo las dos transcripciones completas. Los hitos respaldados volvieron a entrar; los que no están (Anticitera, Space Invaders, Lisa y demás) quedan fuera. |
| Hoja de ruta de la asignatura (diagrama de temas 00 a 15) | Era un resumen propio, sin fuente en el programa; el temario vigente está en `Material_Curso/General/programa-arqcomp-2024_vigente.md`, págs. PDF 4–5. |
| Datos de la Facultad en la Clase 01 (2022): fecha de llegada de la IBM 360 modelo 44 | Queda registrada en 2.9 la discrepancia entre 1968 y 1969. |
| Avisos atados a fechas de las fuentes (cronograma de una semana puntual, horarios, docentes, anuncios del entorno virtual) | Estilo v3: solo entra contenido duradero. |
| **Información administrativa del curso** (programa, objetivos y metodología, evaluación y aprobación 2026, actividades semanales, cronograma, lo que dijeron las clases 01 sobre cómo se evalúa y el enfoque) | Se sacó de este módulo por decisión del usuario. Esa información vive en `Material_Curso/General/` (programa vigente, preguntas frecuentes, formato de clases y cronograma) y en las clases 01 (2022 y 2014). |

**No se pudo verificar:**

- Que la Clase 02 (2014), `p001`–`p002`, y la Clase 02 (2022), `p002`, respalden "por qué binarias": no abrí esas clases; el módulo 01 tiene que verificarlo.
- Se trabajó sobre **transcripciones automáticas** de las clases, no sobre los videos. Hay errores evidentes de transcripción (ver 2.9) y no se puede decir qué dijo exactamente el docente en esos pasajes. Las citas textuales de este módulo son de la transcripción y pueden tener errores de la transcripción; los bloques `p0NN` de 5 minutos dan la ubicación aproximada.
- Del programa vigente (págs. PDF 4 y 5, temario y bibliografía) no se verificó contra la imagen del PDF: se tomó la transcripción. Los objetivos 2026 se tomaron de `ObjetivosdeaprendizajeArquitectura2026.md`, sin comparar con el PDF.
- La afirmación "la historia nunca se preguntó entre 2011 y 2026" se apoya en el inventario del explorador del 2026-11-25 y en que el índice oficial por temas no tiene fila para Introducción. No se repitió la lectura de todos los exámenes y parciales.
- De la referencia cruzada de la Parte III, los números de pregunta y de página del simulacro 2024 y del parcial 2021 vienen del inventario y no se releyeron.
- No hay forma de decidir con las fuentes del repositorio cuál de las fechas discrepantes de 2.9 es la correcta.
- No se verificó la expansión de EDSAC: las fuentes del módulo no la dan.
- La línea de tiempo de 2.1 y el diagrama de bloques de 3.2 están dibujados acá a partir de texto, no copiados de una figura.

**No hay material en los archivos para:**

- Preguntas de parcial o examen sobre historia de las computadoras: no existen en 2011–2026. No se inventó ninguna.
- Errores frecuentes al responder "Arquitectura frente a Organización": ningún archivo del repositorio los lista.
- Más preguntas sobre arquitectura frente a organización además de la P3 de diciembre de 2013 (las demás preguntas de la Parte III son sobre von Neumann).
- Notas de Teórico propias del tema 00 (no existen).
- Video de OpenFING con ejercicios resueltos para este tema (no hay).
