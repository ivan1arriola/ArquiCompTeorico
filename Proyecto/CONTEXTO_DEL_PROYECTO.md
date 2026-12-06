# Contexto del Proyecto y Metodología

## 1. Contexto académico

- **Asignatura:** Arquitectura de Computadoras — Instituto de Computación (InCo), Facultad de Ingeniería (FING), Universidad de la República (UdelaR), Uruguay.
- **Objetivo de aprendizaje:** Comprender la asignatura desde cero y en profundidad (fundamentos conceptuales, arquitectura interna, ejecución paso a paso de instrucciones, diagramas, código y resolución autónoma de problemas de parcial y examen), evitando la memorización superficial.
- **Caso de estudio transversal propio:** Laboratorio 1 (**MOAB — Manejador y Ordenador de Árboles de Búsqueda**), repositorio `ivan1arriola/Lab1_ArquitecturaDeComputadoras2023`, clonado intacto en [`../Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/`](../Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/).

---

## 2. Metodología de enseñanza

> **Vigente: [Marco del libro V7](MARCO_LIBRO.md)**. Las referencias a V5 y V6 de abajo se conservan como antecedente. Cada capítulo tiene carpeta propia y Markdown base convertido fielmente de sus Notas; solo después de cotejarlo se enriquece. Ver [estructura](../Material_Estudio_Libro/README.md).

1. Partir de los fundamentos y explicar los prerrequisitos necesarios sin asumir conocimientos no demostrados.
2. Explicar cada concepto mediante razonamiento desarrollado, ejemplos pertinentes, tablas, diagramas, código y trazas paso a paso cuando corresponda.
3. Conectar teoría con implementación real, especialmente con la arquitectura Intel 8086 y el laboratorio MOAB cuando aporte al objetivo curricular.
4. Diseñar la enseñanza para comprensión profunda, aplicación y resolución autónoma, no para memorización superficial.
5. Aplicar el [Marco Didáctico V5](MARCO_DIDACTICO_V5.md) como estándar pedagógico y técnico vigente. La [Segmentación Documental V5](SEGMENTACION_DOCUMENTOS_V5.md) determina la unidad y las fronteras de cada documento.
6. La colección V5 comprende 20 documentos: notas 01–16, 18 y 19, y documentos curriculares especiales X86 y SUP. El documento 00 queda excluido de la producción. Una Nota de Teórico oficial produce un único documento integral.
7. El documento 01 —Sistemas de Numeración— sustituye al 10 como piloto metodológico V5. Es el primer documento a producir y, una vez aprobado, será el documento definitivo 01. No comenzar los otros 19 hasta que supere las puertas de aceptación. El documento 10 se desarrollará en su orden ordinario.
8. Cada documento debe poder estudiarse de forma autónoma: integrar explicaciones del docente, OpenFING de los años y modalidades pertinentes, bibliografía, prácticos, talleres, parciales y exámenes. Las referencias externas se conservan para trazabilidad, no para dejar explicaciones esenciales pendientes.
9. No producir PDF separados Aprender/Construir/Practicar. Las funciones de teoría, procedimientos, práctica y soluciones se integran en un solo documento; cada sección se incluye solo cuando corresponde.
10. Los materiales previos 00–15 y sus ediciones Aprender/Construir/Practicar se conservan como antecedentes. No determinan la segmentación V5 ni se sobrescriben sin autorización.

## 3. Convenciones editoriales vigentes

El marco V5 contiene la plantilla, el sistema de fuentes, los criterios visuales, el flujo de producción y las puertas de aceptación. Las siguientes reglas resumen las convenciones que deben aplicarse en todos los documentos:

- **Idioma y prosa:** español rioplatense técnico, con términos en inglés cuando el curso los usa. Redactar párrafos claros y razonados; las tablas y diagramas complementan el texto, no lo sustituyen.
- **Terminología:** definir cada sigla y símbolo en su primera aparición significativa dentro del documento. Mantener un glosario final coordinado con [GLOSARIO.md](GLOSARIO.md).
- **Fuentes:** cada afirmación, figura, procedimiento, ejercicio y solución debe tener una referencia cercana y una ficha completa en Fuentes y Trazabilidad. Toda clase debe indicar año, modalidad y marca temporal verificable; todo libro, edición y página comprobadas.
- **Jerarquía:** el programa y los objetivos 2026 determinan resultados y alcance; la Nota de Teórico correspondiente es la columna vertebral; docente/OpenFING, libros, prácticos, talleres y evaluaciones enriquecen y permiten practicar. Los materiales no oficiales son antecedentes falibles.
- **Ejercicios:** usar consignas auténticas y preservar su letra, datos y restricciones. No inventar preguntas, ejercicios, enunciados ni datos. Las explicaciones, derivaciones demostrables y soluciones propias de consignas reales se identifican y verifican.
- **Soluciones:** identificar si son oficiales, de OpenFING/docente o propias. Las consignas se presentan antes que sus soluciones; mantenerlas separadas dentro del mismo documento para permitir práctica autónoma.
- **Visuales:** cada diagrama debe tener finalidad didáctica, etiquetas, leyenda, fuente y condición (original, adaptado o reconstruido). No depender exclusivamente del color; verificar dirección, conexiones, polaridades, reloj, señales y legibilidad.
- **Código y cálculos:** usar bloques separados y legibles; especificar lenguaje, arquitectura, tamaño, tipos, condiciones iniciales y restricciones. Verificar resultados con método independiente cuando corresponda.
- **Navegación y PDF:** un índice jerárquico navegable, marcadores, enlaces, tablas legibles y fórmulas correctamente renderizadas. Inspeccionar las páginas finales, no confiar solo en el Markdown.
- **Vigencia:** excluir avisos temporales del curso cuando no formen parte del contenido durable. Registrar las discrepancias entre ediciones y adoptar la convención vigente para el examen.

Las reglas heredadas de Estilo v3 y del marco V4 solo se aplican si no contradicen V5. Ante una incompatibilidad, prevalece el [Marco Didáctico V5](MARCO_DIDACTICO_V5.md).



## 4. Reglas de rigor e integridad

1. No inventar contenido ni detalles de la asignatura que no estén respaldados por los archivos en `Material_Curso/` o la historia real de `Laboratorio1/`.
2. Diferenciar explícitamente: **(a) información oficial del curso**, **(b) análisis/interpretación**, y **(c) conocimiento externo**.
3. Citar siempre archivo, clase **con su año** (ej. `Clase 14 (2022)`, `Clase 09 (2014)`) y marca temporal, página o hash de commit como respaldo.
4. No modificar nunca los archivos originales dentro de `Material_Curso/` ni dentro de `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/`.
5. Conservar los nombres originales de conceptos y estructuras del curso y del laboratorio.
6. Declarar explícitamente cualquier información faltante o incompleta.
7. Actualizar [`MEMORIA_DE_TRABAJO.md`](MEMORIA_DE_TRABAJO.md) cuando se incorpore nuevo contexto, correcciones o avances de estudio.
