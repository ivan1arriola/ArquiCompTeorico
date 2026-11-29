# Marco académico, didáctico, visual y de producción V5

**Proyecto:** Arquitectura de Computadoras — Facultad de Ingeniería, Universidad de la República.  
**Ámbito:** un documento integral por cada Nota de Teórico oficial, más los documentos curriculares especiales X86 y SUP.  
**Examen objetivo:** 15/12/2026.  
**Estado:** especificación de trabajo redefinida según el inventario de fuentes del curso.  
**Fecha:** 28/11/2026.

## 0. Mandato

Transformar cada Nota de Teórico del curso en un documento de estudio integral, riguroso, pedagógico y autosuficiente. El conjunto de documentos debe ser la única herramienta de estudio necesaria para preparar el examen del 15 de diciembre de 2026.

La Nota de Teórico determina la unidad documental y constituye la columna vertebral conceptual. El documento resultante debe conservar y desarrollar su contenido, enriqueciéndolo con aportes pertinentes del docente, OpenFING de todos los años y modalidades disponibles, bibliografía, prácticos, talleres, parciales y exámenes. No será un resumen, una concatenación de transcripciones ni un complemento que obligue al estudiante a consultar otras fuentes para comprender o resolver.

**Regla central: una Nota de Teórico = un documento integral de estudio.** No dividir el tema en tres PDF independientes llamados Aprender, Construir y Practicar. Las funciones de explicación, procedimientos, práctica y soluciones se integran dentro de un mismo documento.

La organización anterior 00–15 deja de ser la segmentación canónica. Se conserva como antecedente para recuperar contenidos, ejemplos, diagramas, verificaciones y errores detectados, pero no determina las nuevas fronteras temáticas.

No modificar las fuentes originales ni el laboratorio. No inventar ejercicios, preguntas, datos, resultados, páginas, citas, marcas temporales o afirmaciones de evaluación. Se permiten explicaciones propias, derivaciones demostrables, diagramas reconstruidos y soluciones propias de consignas auténticas, siempre identificadas y verificadas.

## 1. Segmentación documental obligatoria

La lista canónica, sus fuentes principales y las reglas de frontera se encuentran en `SEGMENTACION_DOCUMENTOS_V5.md`. Resumen:

- 01–16 — Un documento por cada Nota de Teórico numerada correspondiente.
- 18 y 19 — Documentos independientes, conservando sus números oficiales.
- X86 — Arquitectura Intel 8086, documento curricular especial sin nota numerada equivalente.
- SUP — Superescalares, documento curricular especial sin número de nota equivalente.

El inventario suma 20 documentos. No hay una Nota 17 identificada: no inventarla ni renumerar las existentes. El antiguo tema 06 se divide en ROM, Flip-Flops, Contadores y RAM; el antiguo 09 se divide en Máquina Lógica General y Von Neumann; el antiguo 12 se divide en Entrada/Salida e Interrupciones.

La secuencia de estudio debe respetar el cronograma 2026. Por ello, conservar el identificador de nota, pero estudiar 19 antes de 18 si así lo establece el recorrido vigente. X86 se ubica después de Organización de CPU y antes de E/S e Interrupciones.

## 2. Fuentes y jerarquía académica

### 2.1. Jerarquía

1. **Programa vigente y Objetivos de Aprendizaje 2026:** determinan alcance, nivel, verbos, requisitos y resultados esperados. Conservar las categorías oficiales Familiaridad/Uso/Evaluación; no equipararlas mecánicamente con Bloom.
2. **Notas de Teórico vigentes:** fuente básica principal. Leer cada nota completa, incluyendo texto, figuras, tablas, ejemplos, pies y convenciones. No eliminar contenido necesario por no aparecer en un examen histórico.
3. **Docente y clases:** integrar aportes conceptuales, explicaciones alternativas, advertencias, intuiciones, procedimientos y comentarios que no estén en la nota. Distinguir año, modalidad y vigencia. Priorizar 2022 como registro teórico más reciente disponible, sin excluir 2014 cuando aporte explicaciones, ejemplos o matices diferentes.
4. **OpenFING en todas las modalidades disponibles:** consultar teóricos 2014 y 2022, prácticos 2020, laboratorio 2023 y otros materiales asociados que existan y sean pertinentes. No limitar la investigación a una única edición. No forzar material de una modalidad si no aporta al tema.
5. **Prácticos, talleres, parciales y exámenes oficiales:** incorporar consignas reales, con su año, apartado, condiciones y restricciones. Consultar las letras originales y las soluciones oficiales disponibles; el índice por temas solo sirve para localizar.
6. **Bibliografía complementaria del programa:** Morris Mano, 3.ª edición; William Stallings, 8.ª edición; Bryant y O'Hallaron, 3.ª edición. Verificar capítulos, páginas, edición y fe de erratas en `README_bibliografia.md`. Hennessy y Patterson está fuera de la bibliografía básica del programa: puede utilizarse como apoyo complementario, especialmente para Pipeline y Superescalares, pero debe identificarse como tal.
7. **Materiales anteriores y no oficiales:** utilizar el material personalizado 00–10, guías de estudiantes y documentos no oficiales como cantera de ideas, ejemplos o alertas. Nunca como autoridad ni como evidencia independiente. Contrastar toda afirmación con fuentes primarias. La guía no oficial del segundo parcial que el proyecto identifica como falible no se utiliza como fuente de contenido.
8. **MOAB y laboratorio:** consultar código y documentación reales solo donde aporten al objetivo, especialmente 8086, programación de bajo nivel, E/S e interrupciones. No modificar el laboratorio ni inferir el comportamiento a partir de comentarios no verificados.

### 2.2. Revisión completa y trazabilidad

Antes de redactar, inventariar las fuentes pertinentes para el documento y revisar sus contenidos completos en el nivel necesario. No limitarse a búsquedas por palabra clave. Para cada fuente, registrar:

`objetivo oficial | sección de nota | clase/año/modalidad/tiempo | aporte docente | libro/edición/página | práctico/taller | evaluación/apartado | contenido respaldado | verificación | estado/faltante`

Estados de consulta: `directa-textual`, `directa-visual`, `audio-cotejado`, `indirecta`, `no-accesible`. Una transcripción automática no equivale a audio cotejado; una extracción textual no equivale a inspección de una figura.

Cada afirmación, figura, ecuación derivada, ejemplo, consigna y solución debe tener un identificador breve cercano. La sección final **Fuentes y trazabilidad** resuelve cada ID con la ficha completa: institución/autor, título, edición/año, archivo o URL, sección, página impresa, página PDF si está comprobada, clase y marca temporal, apartado de evaluación, modalidad y modo de consulta.

Las citas textuales deben ser breves, exactas y cotejadas. Preferir paráfrasis fieles atribuidas. Distinguir: contenido oficial de la nota, aporte oral del docente, explicación bibliográfica, solución oficial, solución propia, reconstrucción visual y profundización no evaluable.

Si hay discrepancias, registrar la afirmación original, su fuente, el contraste, la corrección, su justificación y el impacto. No resolver contradicciones silenciosamente. Una afirmación matemáticamente falsa no se conserva por aparecer en una fuente oficial; se señala y se explica la corrección.

## 3. Modelo pedagógico y narrativa

Aplicar de manera observable los fundamentos de Chevallard (transposición didáctica), Ausubel (aprendizaje significativo y conocimientos previos), Sweller (carga cognitiva), Mayer (aprendizaje multimedia), Merrill (instrucción centrada en problemas), Van Merriënboer (4C/ID), Biggs (alineamiento constructivo), Bloom (demanda cognitiva), Wood, Bruner y Ross (andamiaje), recuperación activa, práctica espaciada e intercalada.

No repetir una lista de teorías en cada documento. Su aplicación debe notarse en la secuencia, la selección de ejemplos, el tratamiento de los prerrequisitos, la práctica y la retroalimentación.

### 3.1. Hilo conductor

Antes de redactar, definir la pregunta central del tema, qué problema resuelve, qué conocimientos previos necesita, qué conceptos introduce y qué permite comprender después. El desarrollo debe avanzar de forma causal y acumulativa, evitando definiciones aisladas y saltos de razonamiento.

Para cada concepto importante, aplicar flexiblemente esta secuencia:

1. Motivación: qué problema resuelve y por qué existe.
2. Conocimientos previos: qué necesita saber el estudiante.
3. Intuición: modelo mental o ejemplo auténtico.
4. Representación: tabla, diagrama, circuito, secuencia, código o ecuación.
5. Formalización: definición y significado de cada símbolo.
6. Fundamento: por qué funciona, con demostración cuando aporte o se exija.
7. Procedimiento: cómo se aplica, restricciones, condiciones y casos frontera.
8. Ejemplo resuelto: preferentemente tomado de las fuentes del curso.
9. Verificación: cómo comprobar el resultado y detectar errores.
10. Transferencia: relación con otras notas, prácticas y evaluaciones.

No convertir esta secuencia en diez subtítulos repetidos para cada concepto menor. No infantilizar, no decir «es evidente» para omitir pasos y no asumir que una fórmula se entiende por haber sido presentada.

### 3.2. Orientación al examen

Cada documento reproduce los objetivos oficiales pertinentes, su categoría y el lugar donde se cubren. Debe quedar claro qué hay que recordar, explicar, calcular, diseñar, programar, comparar y verificar.

Integrar preguntas y ejercicios reales de parciales y exámenes. Usar el índice histórico para localizarlos, pero verificar cada consigna original. Incluir evaluaciones recientes 2025–2026 disponibles. No afirmar frecuencia de aparición si el corpus no permite sostenerla. «Preguntado en» requiere una consigna original identificada.

El objetivo es que el documento prepare para el examen del 15/12/2026. No incorporar fechas transitorias, planificación diaria ni recordatorios de estudio dentro de los documentos duraderos; esos elementos pertenecen al plan de estudio.

## 4. Estructura única de cada documento

Cada nota genera un solo documento PDF, acompañado por su fuente editable. La estructura se adapta al tema, pero debe contemplar cuando corresponda:

1. **Portada y ficha:** número/ID, nombre oficial del tema, nota de origen, versión de fuente, fecha de revisión y carácter de material personalizado no oficial.
2. **Orientación:** para qué sirve, pregunta central, objetivos oficiales y relevancia para el curso.
3. **Prerrequisitos:** conceptos que debe recuperar el estudiante y vínculos con documentos anteriores.
4. **Mapa conceptual y ruta:** organización interna del tema y relación con la asignatura.
5. **Desarrollo completo:** teoría de la nota explicada desde cero, con aportes docentes y bibliográficos integrados en el punto pertinente.
6. **Procedimientos y métodos:** algoritmos, criterios de selección, pasos, restricciones, diagramas y comprobaciones. Solo cuando el tema los tenga.
7. **Ejemplos resueltos:** ejercicios de la nota, clases, prácticos, talleres, libros o evaluaciones, siempre con origen explícito. Mostrar razonamiento, pasos intermedios y verificación.
8. **Aportes del docente:** recuadros o pasajes integrados que destaquen explicaciones, intuiciones, advertencias o matices exclusivos de clase. Indicar año y tiempo. No usar el recuadro como adorno.
9. **Aportes bibliográficos:** ampliaciones que realmente mejoren la comprensión o cubran un detalle pertinente. Identificar libro, edición, capítulo y página. Separar profundización fuera del programa.
10. **Evaluaciones y práctica:** consignas auténticas, objetivos que cubren, dificultad estimada y condiciones. Las soluciones no deben aparecer inmediatamente debajo de las consignas autónomas.
11. **Autoevaluación y recuperación activa:** preguntas y ejercicios reales que permitan recuperar sin mirar, con retroalimentación y referencias a la explicación.
12. **Soluciones y desarrollos:** sección final dentro del mismo PDF, con soluciones oficiales, de OpenFING o propias claramente diferenciadas y verificadas.
13. **Síntesis final:** conceptos, fórmulas, procedimientos, criterios de decisión, errores críticos y relaciones. No introducir teoría nueva.
14. **Fuentes y trazabilidad:** registro exacto de todas las fuentes citadas, verificaciones, discrepancias y faltantes.

No es obligatorio crear una sección vacía para cada punto. No incluir Construir si no hay un procedimiento que enseñe a construir; no incluir Practicar si no existen consignas auténticas pertinentes. La función pedagógica se conserva dentro del documento integral, sin multiplicar archivos.

Las consignas y soluciones pueden estar en un mismo PDF siempre que exista una separación real y navegable: primero el conjunto de consignas para intentar resolverlas; después, las soluciones desarrolladas. El documento debe poder usarse sin consultar otros archivos para obtener las explicaciones necesarias.

## 5. Reglas de frontera y coherencia entre documentos

- Cada Nota de Teórico tiene un documento propio. No agrupar varias notas por conveniencia editorial.
- El documento de la nota que desarrolla formalmente un concepto es su propietario principal.
- Los otros documentos pueden recuperar definiciones o procedimientos breves como prerrequisito, pero no duplicar el desarrollo entero.
- Cada documento debe incluir el contexto mínimo necesario para estudiarse de forma autónoma.
- Una consigna integradora puede relacionar varios temas, pero tiene un ID único y una solución canónica; se referencia desde otros documentos sin crear versiones contradictorias.
- Distinguir modelo abstracto, circuito lógico, implementación física y arquitectura concreta.
- Separar Máquina Lógica General, Von Neumann, Organización de CPU y 8086: están relacionados, pero no son equivalentes.
- Separar E/S de Interrupciones; separar Pipeline de Superescalares.
- Mantener los identificadores originales de notas; no crear una Nota 17.
- La secuencia de estudio se guía por el cronograma 2026, sin renumerar documentos.

## 6. Terminología, notación y accesibilidad

Expandir cada sigla en su primera aparición de cada documento, indicando el término en español y el original en inglés cuando corresponda. Mantener un glosario al final, pero nunca depender de él para entender una primera mención. Usar español rioplatense técnico y terminología del curso.

Definir símbolos, variables, índices, polaridades, unidades, condiciones iniciales y convenciones antes de utilizarlos. Las negaciones booleanas se representan con barra superior cuando la expresión lo requiera; comprobar que la fuente tipográfica y el PDF rendericen correctamente la sobrelínea. Distinguir negación, complemento, barra de agrupación y subíndice.

En código, especificar lenguaje, arquitectura, tamaños, signo, precondiciones, instrucciones válidas y convención de comentarios. Para 8086, verificar modos válidos, registros, segmentos, pila, flags, tamaño de operandos y cartilla. No mezclar x86-64 con 8086. En C, controlar tipos, promociones, desplazamientos, operaciones bit a bit y comportamiento indefinido.

No depender solo del color. Usar leyendas, etiquetas, unidades, flechas, polaridades y descripciones textuales. Mantener contraste, tipografía legible, tablas con encabezados repetidos, enlaces navegables y lectura adecuada en pantalla e impresión A4.

## 7. Sistema visual y diagramas

Los visuales se integran cerca de la explicación a la que pertenecen. Cada figura tiene ID, título, pie explicativo, fuente y condición: original, adaptada o reconstruida. Conservar archivos fuente de diagramas y generar los gráficos a partir de una representación canónica cuando sea posible.

Gramática mínima:

| Tipo | Elementos que deben explicarse |
|---|---|
| Compuertas y circuitos | símbolos, entradas/salidas, burbujas, polaridades, conexiones, niveles y correspondencia con la función. |
| Karnaugh | orden Gray, variables, agrupaciones, adyacencias y términos resultantes. |
| ROM/RAM | direcciones, palabras, bits, selección, datos, CS/OE/RD/WR y alta impedancia cuando corresponda. |
| Flip-Flops y contadores | reloj, flanco, entradas, salidas, estado actual/siguiente, reset, enable y tiempos. |
| Máquina de estados | estado inicial, nodos, transiciones, condiciones, salidas Moore/Mealy y política de solapamiento. |
| Camino de datos/CPU | registros, ALU, multiplexores, buses de datos/direcciones/control, origen/destino, reloj y señales. |
| ISA/formatos | longitud, campos, posición MSB/LSB, codificación, operandos y semántica. |
| Pila/8086 | segmentos, offsets, direcciones físicas, bytes/palabras, tope, crecimiento, punteros y endianness. |
| E/S/interrupciones | dispositivos, interfaces, registros, líneas, prioridades, vectores y flujo de atención. |
| Pipeline | instrucciones, ciclos, etapas, hazards, stalls, forwarding, dependencias e hipótesis temporales. |
| Superescalares | emisión, ejecución, finalización/commit, registros lógicos/físicos, dependencias y orden. |

No presentar un diagrama abstracto como circuito implementable. No dibujar compuertas mediante cajas arbitrarias si se requiere simbología lógica. Cotejar las figuras originales; la extracción textual de un PDF no basta para certificar un diagrama.

### 7.1. Identidad editorial aprobada (28/11/2026)

La edición **Libro** del documento 01, de 23 páginas A4, fue aprobada visualmente por el usuario. Es la referencia editorial para toda la colección V5, no una aprobación académica automática.

- Portada independiente, sin cabecera ni pie, con identificación de la asignatura e institución, número de documento, título dominante, subtítulo, una figura conceptual pertinente y ficha discreta. Evitar estética de interfaz web, tarjetas innecesarias, superposiciones y contraste insuficiente.
- Interior de libro universitario: Noto Sans 10,8 pt, interlineado 1,52; Lato para títulos, numeración y navegación. Márgenes A4 de 19 mm laterales y superior, 20 mm inferior. Paleta sobria: tinta #143946, acento #176875, gris #52636a y ocre #996b29 para aportes bibliográficos. Adaptar la portada y los diagramas a cada tema, manteniendo la identidad.
- Contenido navegable en dos columnas cuando resulte legible, marcadores PDF, cabeceras corrientes y folios; títulos de sección numerados y jerarquía consistente.
- Ninguna tabla debe dividirse por un salto de página. Si una tabla excede la altura disponible de una página completa, rediseñarla en tablas autónomas con encabezados y alcance explícitos, sin reducir la letra hasta volverla ilegible.
- Los diagramas se entregan como activos vectoriales verificables, no como esquemas de caracteres en texto plano. Las figuras y sus pies permanecen juntas y próximas a su explicación.
- Aportes docentes y bibliográficos sustantivos, integrados en el desarrollo y destacados mediante etiquetas inequívocas, con año/clase/tiempo o edición/página y referencia exacta al final. No repetir rótulos ni limitarse a mencionar una fuente.
- Revisar todas las páginas renderizadas, incluida la portada, y comprobar tablas completas, ausencia de superposiciones, contraste, enlaces y figuras antes de declarar aprobación visual. La aprobación del estilo no sustituye las demás puertas de aceptación.

## 8. Verificación académica y técnica

Cada afirmación importante debe poder rastrearse a una fuente o derivación. Las comprobaciones deben corresponder al objeto que dicen verificar:

- álgebra y tablas de verdad: evaluación independiente y, cuando el dominio sea pequeño, exhaustiva;
- Karnaugh: comprobar la función original, los grupos y la equivalencia de la expresión final;
- circuitos secuenciales: tablas de transición/excitación, casos iniciales, resets, estados inválidos y señales de reloj;
- memorias: capacidad, organización, direcciones, líneas de selección y casos de expansión;
- código C: compilación, tipos, límites y resultados;
- 8086: ejecución con emulador/intérprete identificado o verificación manual independiente, cartilla y convenciones correctas;
- ejercicios: cotejo de la consigna, restricciones, pasos, resultado y solución;
- visuales: revisión de conexiones, polaridad, etiquetas, legibilidad y coherencia con la función.

Registrar método, herramienta/versión, dominio o casos, oráculo, resultado y limitaciones. Una prueba funcional no certifica la explicación pedagógica ni la fidelidad del diagrama. Un gran número de aserciones no reemplaza la revisión académica.

## 9. Flujo de producción

1. Identificar la Nota de Teórico exacta, versión y carpeta; conservar los originales.
2. Leer la nota completa, incluidas figuras y tablas.
3. Revisar programa, objetivos 2026 y cronograma.
4. Inventariar OpenFING de todos los años y modalidades pertinentes; revisar transcripciones, marcas temporales, VTT y material visual disponible.
5. Consultar bibliografía pertinente y fe de erratas; verificar edición y páginas.
6. Localizar y revisar prácticos, talleres, parciales y exámenes; leer las letras originales y las soluciones disponibles.
7. Revisar los materiales personalizados anteriores para recuperar aciertos y registrar errores, sin tratarlos como fuente primaria.
8. Construir matriz de cobertura, aportes, discrepancias, consignas y verificaciones.
9. Definir hilo conductor, prerrequisitos, fronteras con otros documentos y estructura.
10. Redactar el documento integral desde la nota oficial, enriqueciendo cada sección con las fuentes pertinentes.
11. Incorporar procedimientos, ejemplos, consignas, autoevaluación y soluciones dentro del mismo documento.
12. Verificar afirmaciones, cálculos, circuitos, código, diagramas y soluciones.
13. Generar PDF navegable y fuente editable reproducible.
14. Inspeccionar todas las páginas renderizadas; revisar fórmulas, sobrelíneas, figuras, tablas, código, cortes, enlaces e índices.
15. Registrar calidad, fuentes consultadas, faltantes, versión y estado real de publicación.
16. Publicar y verificar la lectura de vuelta desde Drive. No sobrescribir ni reorganizar fuentes originales sin autorización.

## 10. Entregables y aceptación

Por cada documento:

- un PDF integral, navegable y apto para estudiar;
- una fuente editable canónica;
- activos fuente de diagramas, figuras, tablas y código;
- matriz de cobertura y fuentes;
- registro de verificaciones, erratas, discrepancias y faltantes.

Además, un índice maestro que enlace los 20 documentos y muestre su estado. No crear PDF independientes Aprender/Construir/Practicar.

### 10.1. Puertas obligatorias de aceptación

| Puerta | Criterio verificable |
|---|---|
| Cobertura curricular | Todos los objetivos pertinentes tienen ubicación y evidencia de dominio. |
| Fidelidad a la nota | No se omiten contenidos necesarios; se registran correcciones y discrepancias. |
| Docente/OpenFING | Se revisaron los años y modalidades pertinentes; los aportes están atribuidos con marcas temporales verificables. |
| Bibliografía | Se incorporaron los aportes pertinentes con edición y páginas exactas; se distinguió material fuera del programa. |
| Evaluaciones | Las consignas son reales, completas y atribuidas; soluciones y restricciones fueron comprobadas. |
| Autosuficiencia | El estudiante puede comprender y practicar sin depender de videos, libros o archivos externos para completar explicaciones esenciales. |
| Narrativa didáctica | Prerrequisitos, progresión, formalización, ejemplos, errores y síntesis son claros. |
| Verificación | Cálculos, circuitos, código, diagramas y soluciones tienen controles apropiados y reproducibles. |
| Diseño y navegación | PDF legible, con índice, marcadores, enlaces, fórmulas y visuales correctos. |
| Reproducibilidad | Fuente editable, activos y registro de producción disponibles. |

Estados: `inventariado`, `fuentes_en_revision`, `redactado`, `verificado_tecnicamente`, `revisado_academicamente`, `revisado_didacticamente`, `revisado_visualmente`, `publicado_verificado`. No declarar un estado por la mera existencia de un PDF.

## 11. Documento piloto y adopción

El **documento 01 — Sistemas de Numeración** es el piloto metodológico único de la colección V5 y el primer documento que se produce. Debe validar el proceso integral: relevamiento y trazabilidad de fuentes, cobertura curricular, progresión didáctica, integración de aportes docentes y bibliográficos, precisión técnica, ejercicios auténticos, soluciones verificadas, diseño visual, fuente editable y PDF final.

El piloto 01 es también el documento definitivo 01 de la colección; no se crea una muestra descartable ni una edición paralela. No iniciar la producción de los otros 19 documentos hasta que el 01 supere todas las puertas de aceptación de este marco. Una vez aprobado, continuar en el orden de estudio definido en `SEGMENTACION_DOCUMENTOS_V5.md`. El documento 10 —Máquinas de Estado— deja de ser piloto y se produce en su lugar ordinario. El documento 00 queda fuera del alcance de producción.

No mantener instrucciones contradictorias en `CLAUDE.md`, `CONTEXTO_DEL_PROYECTO.md`, `GLOSARIO.md` o `PLAN_DE_ESTUDIO.md`.