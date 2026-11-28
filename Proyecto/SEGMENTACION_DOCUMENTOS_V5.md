# Segmentación documental V5 — Arquitectura de Computadoras

**Proyecto:** Arquitectura de Computadoras — FING, Universidad de la República  
**Fecha de relevamiento:** 28/11/2026  
**Examen objetivo:** 15/12/2026  
**Estado:** propuesta de segmentación basada en el inventario de `Temario/`, `General/`, `OpenFING/`, `Bibliografia/` y `Pruebas_anteriores/`.

## 1. Regla de segmentación

La unidad documental será **cada Nota de Teórico oficial**, no los antiguos módulos pedagógicos 00–15 ni las agrupaciones creadas durante las primeras generaciones de material.

Cada Nota de Teórico se transforma en **un único documento integral de estudio**. Ese documento será autosuficiente para preparar su parte del examen: explicará la teoría, integrará las explicaciones del docente y de la bibliografía, incorporará procedimientos, ejemplos, consignas auténticas, soluciones y autoevaluación. No se producirán tres PDF separados llamados Aprender, Construir y Practicar.

Se conservan los números originales de las notas. Los saltos de numeración son legítimos: el inventario actual no contiene una Nota 17. No se renumeran notas ni se crea una nota ficticia para completar la secuencia.

Además de los documentos basados en notas numeradas, se necesitan dos documentos temáticos específicos porque son contenidos oficiales del curso, pero no tienen una Nota de Teórico numerada equivalente: **Arquitectura Intel 8086** y **Superescalares**.

## 2. Inventario de documentos propuesto

El orden de lectura respeta el recorrido del curso 2026. Los identificadores de las notas se mantienen aunque el orden de cursado de las notas 18 y 19 no coincida con su numeración.

| Orden | ID documental | Documento de estudio | Fuente principal identificada | Observación de alcance |
|---:|---|---|---|---|
| 00 | `00` | Introducción al curso e historia de las computadoras | OpenFING Teórico, clases 01 y 02 (2022); clases 01 y 02 (2014) como contraste histórico | Documento deliberadamente corto. Condensa las primeras dos clases; no reemplaza el desarrollo completo de 01 y 02. |
| 01 | `01` | Sistemas de numeración | `Notas_01_Sistemas_de_Numeracion_2026_v4.6.pdf` | Conversiones, bases, polinomio, divisiones/multiplicaciones sucesivas y aritmética. |
| 02 | `02` | Códigos y errores | `Notas_02_Codigos_y_Errores_2026_v4.5.pdf` | Redundancia, distancia, detección y corrección, paridad, Hamming, checksum y CRC según alcance de la nota. |
| 03 | `03` | Representación interna de datos | `Notas_03_Representacion_Interna_de_Datos_2026_v5.pdf` | Caracteres, enteros, BCD, punto fijo, IEEE 754 y operaciones/conversiones incluidas en el programa. |
| 04 | `04` | Álgebra de Boole | `Notas_04_Algebra_de_Boole_2026_v4.4.pdf` | Axiomas, propiedades, funciones, tablas, formas canónicas, operadores completos y Karnaugh. |
| 05 | `05` | Circuitos combinatorios | `Notas_05_Circuitos_Combinatorios_2026_v5.1.pdf` | Transistores, familias lógicas, compuertas, análisis y bloques combinatorios. |
| 06 | `06` | Memorias ROM | `Notas_06_Memorias_ROM_2026_v5.pdf` | Organización, CS/OE, capacidad, expansión, tablas de verdad e inicialización cuando corresponda. |
| 07 | `07` | Flip-Flops | `Notas_07_Flip_Flops_2026_v5.pdf` | Latches, biestables, tipos, funcionamiento, tablas y temporización según la nota. |
| 08 | `08` | Contadores | `Notas_08_Contadores_2026_v5.pdf` | Contadores, secuencias, módulos, diseño y análisis de funcionamiento. |
| 09 | `09` | Memorias RAM | `Notas_09_Memorias_RAM_2026_v5.pdf` | Organización y funcionamiento de RAM según el alcance oficial. |
| 10 | `10` | Máquinas de estado | `Notas_10_Maquinas_de_Estado_2026_v4.4.pdf` | Autómatas, estados, transiciones, Moore y Mealy, modelado. |
| 11 | `11` | Circuitos secuenciales | `Notas_11_Circuitos_Secuenciales_2026_v5.pdf` | Diseño secuencial integrador. Distinguirlo de la teoría específica de FF, contadores y máquinas de estado. |
| 12 | `12` | Máquina lógica general | `Notas_12_Maquina_Logica_General_2025_v4.3a.pdf` | Concepto y funcionamiento de la máquina lógica general. |
| 13 | `13` | Arquitectura Von Neumann | `Notas_13_Arquitectura_Von_Neumann_2025_v4.3a.pdf` | Bloques, interconexión y características de la arquitectura; separar su alcance del de 12. |
| 14 | `14` | Organización de la CPU | `Notas_14_Organizacion_de_la_CPU_2025_v4.3b.pdf` | Componentes, ciclo de instrucción, control, registros, formato y direccionamiento según programa. |
| X86 | `X86` | Arquitectura Intel 8086 | Diapositivas x86 2026, cartilla Intel y notas históricas 8086 de 2016/2017 | Documento temático obligatorio, aunque no exista una Nota de Teórico numerada equivalente. |
| 15 | `15` | Entrada y salida | `Notas_15_Entrada_y_Salida_2026_v4.4.pdf` | Hardware de E/S, interfaces, programación y mecanismos dentro del alcance del curso. |
| 16 | `16` | Interrupciones | `Notas_16_Interrupciones_2026_v4.6.pdf` | Identificación, prioridades, atención, rutinas e integración con E/S. |
| 19 | `19` | Jerarquía de memoria | `Notas_19_Jerarquia_de_Memoria_2026_v4.5.pdf` | Se estudia antes de Pipeline según el cronograma 2026, aunque su número sea posterior. |
| 18 | `18` | Pipeline | `Notas_18_Pipeline_2025_v4.3c.pdf` | Rendimiento, etapas, dependencias, hazards y predicción según el programa. |
| SUP | `SUP` | Superescalares | `Notas_Superescalares_2025.pdf` y diapositivas del curso 2026 | Documento temático obligatorio sin número de nota oficial identificado. Mantenerlo separado de Pipeline. |

**Total propuesto: 21 documentos de estudio**: 18 documentos correspondientes a notas numeradas (01–16, 18 y 19), más el documento 00 de introducción y los dos documentos curriculares sin nota numerada (X86 y SUP).

El índice maestro será un recurso de navegación, no un documento temático adicional.

## 3. Qué cambia respecto de la organización anterior

| Organización anterior | Nueva organización |
|---|---|
| 00 Introducción | 00 Introducción breve, basada en las primeras dos clases. |
| 01 Sistemas de numeración | 01 Sistemas de numeración. |
| 02 Códigos y errores | 02 Códigos y errores. |
| 03 Representación interna | 03 Representación interna. |
| 04 Álgebra de Boole | 04 Álgebra de Boole. |
| 05 Circuitos combinatorios | 05 Circuitos combinatorios. |
| 06 Memorias (ROM, FF, contadores y RAM juntos) | Se divide en 06 ROM, 07 Flip-Flops, 08 Contadores y 09 RAM. |
| 07 Máquinas de estado | 10 Máquinas de estado. |
| 08 Circuitos secuenciales | 11 Circuitos secuenciales. |
| 09 Máquina lógica general + Von Neumann | Se divide en 12 Máquina lógica general y 13 Arquitectura Von Neumann. |
| 10 CPU | 14 Organización de la CPU. |
| 11 Arquitectura Intel x86 | X86 Arquitectura Intel 8086, documento especial sin número de nota. |
| 12 E/S e interrupciones juntas | Se divide en 15 Entrada y salida y 16 Interrupciones. |
| 13 Jerarquía de memoria | 19 Jerarquía de memoria. |
| 14 Pipeline | 18 Pipeline. |
| 15 Superescalares | SUP Superescalares, documento especial sin número de nota. |

Los materiales anteriores 00–10 se conservan como antecedentes y cantera de explicaciones, ejemplos, diagramas y verificaciones. No determinan la nueva segmentación ni sustituyen las fuentes originales.

## 4. Documento 00: alcance especial

El documento 00 debe ser una **síntesis escrita breve de las primeras dos clases teóricas**, no una transcripción literal ni un tercer desarrollo de los temas 01 y 02.

Fuentes centrales:

- OpenFING Teórico 2022, Clase 01: presentación e introducción al curso, duración 02:02:52.
- OpenFING Teórico 2022, Clase 02: sistemas de numeración y codificación, duración 02:15:19.
- Contraste histórico: OpenFING Teórico 2014, clases 01 y 02.
- Presentación de Laboratorio 2023, solo para el contexto general que aporte y siga vigente.

Contenido recomendado:

1. Qué estudia Arquitectura de Computadoras y por qué importa para comprender la ejecución de programas en máquinas físicas.
2. Evolución histórica de las computadoras y de las tecnologías que las hicieron posibles, según el hilo de la primera clase.
3. Ideas arquitectónicas iniciales que permiten entender el recorrido posterior del curso.
4. Presentación breve del problema de representar información mediante números y códigos, como anticipo de 01 y 02.
5. Mapa del recorrido de la asignatura: información → lógica → circuitos → estado y memoria → máquina programable → CPU/8086 → E/S → jerarquía y rendimiento.
6. Síntesis final y referencias a las fuentes de las dos clases.

La parte de la Clase 02 dedicada a conversiones, redundancia, distancia, paridad y códigos se menciona solo como motivación y mapa. Su explicación completa pertenece a 01 y 02. No se incorporan ejercicios, sección Construir ni sección Practicar en 00. Extensión objetivo: breve, aproximadamente 3–6 páginas, ajustable a la claridad y no a una cuota rígida.

## 5. Reglas de frontera entre documentos

1. **Una nota, un documento.** No fusionar notas oficiales solo porque compartan una carpeta temática o conceptos relacionados.
2. **Conservar el contexto mínimo.** Cada documento debe explicar los prerrequisitos que necesita, aunque hayan sido desarrollados en otro documento. La recapitulación será suficiente para comprender el tema sin releer otro PDF.
3. **Un propietario principal por concepto.** El documento de la nota que desarrolla formalmente el concepto es su propietario. Los demás documentos lo recuperan y aplican, sin repetir su desarrollo completo.
4. **Conservar el alcance de la nota.** No ampliar un documento hasta absorber el siguiente. Las conexiones se explican y se enlazan.
5. **Integración sin fragmentación artificial.** Si una clase OpenFING trata varios temas, sus aportes se distribuyen entre los documentos propietarios según el contenido y las marcas temporales.
6. **Separar teoría de implementación.** Máquinas de estado (10) desarrolla el modelo; Circuitos secuenciales (11) desarrolla el diseño/implementación que le corresponde. FF, contadores y RAM conservan documentos propios (07–09).
7. **Separar abstracciones arquitectónicas.** Máquina lógica general (12), Von Neumann (13), organización de CPU (14) y 8086 (X86) son capas relacionadas, no sinónimos.
8. **Separar E/S de interrupciones.** 15 desarrolla los mecanismos de entrada/salida; 16 desarrolla interrupciones y su integración.
9. **Separar Pipeline de Superescalares.** 18 desarrolla segmentación de ejecución; SUP desarrolla emisión múltiple, ejecución fuera de orden y estructuras asociadas, sin adelantar contenido no evaluable.
10. **No inventar una Nota 17.** Mantener el salto documental existente.

## 6. Fuentes transversales que deben integrarse

- **Notas de Teórico:** fuente básica principal y límite de cobertura conceptual.
- **Programa vigente y Objetivos de Aprendizaje 2026:** control de alcance, nivel y resultados esperados.
- **Docente/OpenFING:** clases teóricas 2014 y 2022, prácticos OpenFING 2020, laboratorio OpenFING 2023 y cualquier otro material de curso disponible que aporte al tema. Revisar años y modalidades pertinentes; no asumir que todas las versiones dicen lo mismo.
- **Libros:** Mano 3.ª ed., Stallings 8.ª ed. y Bryant & O'Hallaron 3.ª ed., con capítulos, páginas y fe de erratas verificadas. Hennessy & Patterson es apoyo complementario fuera de la bibliografía básica del programa, especialmente para rendimiento, Pipeline y Superescalares; identificarlo expresamente.
- **Prácticos y talleres:** consignas oficiales, presentaciones y soluciones disponibles, preservando año, apartado, datos y restricciones.
- **Parciales y exámenes:** letras y soluciones oficiales históricas y recientes, incluyendo los materiales 2025 y 2026 disponibles. El índice por temas sirve para localizar; la letra original manda.
- **MOAB/laboratorio:** código y documentación reales solo en los documentos donde aporte (especialmente 8086, E/S, interrupciones y programación de bajo nivel).

Las transcripciones automáticas se cotejan contra notas, letras, diapositivas y, cuando sea posible, audio. Una transcripción no corregida no es prueba de una fórmula o afirmación técnica.

## 7. Uso de fuentes por documento

No es obligatorio que todos los documentos citen todos los libros o todas las modalidades de OpenFING. Sí es obligatorio revisar el inventario pertinente y registrar qué se consultó, qué aportó y qué no aplica. No se agregan citas decorativas para cumplir una cuota.

| Documento | OpenFING/recursos de especial interés identificados |
|---|---|
| 00 | Teórico 2014/2022, clases 01–02; presentación de laboratorio 2023 si aporta. |
| 01 | Teórico 2014 clase 02; 2022 clase 02 (tramo inicial); Práctico 2020, Práctico 0, ejercicio de conversión. |
| 02 | Teórico 2014 clases 02–03; 2022 clase 02 (tramo de códigos y errores). |
| 03 | Teórico 2014 clases 04–05; 2022 clases 03–04; Práctico 2020, Práctico 1. |
| 04 | Teórico 2014 clase 06; 2022 clase 05 y tramo inicial de clase 06; Práctico 2020, Práctico 3. |
| 05 | Teórico 2014 clases 07–08; 2022 clases 06–07; Prácticos 2020, Prácticos 3–4. |
| 06 | Teórico 2014 clases 09–10; 2022 clase 07 (tramo ROM); Práctico 2020, Práctico 4. |
| 07 | Teórico 2022 clases 08–09; clases históricas de memoria/biestables cuando correspondan. |
| 08 | Teórico 2022 clases 09–10; Práctico 2020, Práctico 5; talleres y problemas auténticos de contadores. |
| 09 | Teórico 2022 clase 10 (tramo RAM); clases históricas 2014 de memoria; bibliografía pertinente. |
| 10 | Teórico 2014 clase 11; 2022 clases 10 (desde 00:05) y 11. |
| 11 | Teórico 2014 clase 11; 2022 clases 08–11; Prácticos/talleres de diseño secuencial pertinentes. |
| 12 | Teórico 2014 clase 12; 2022 clase 12. |
| 13 | Teórico 2014 clase 13; 2022 clase 12. |
| 14 | Teórico 2014 clases 14–16; 2022 clase 13; Práctico 2020, Práctico 6. |
| X86 | Teórico 2014 clases 20–22; 2022 clases 14–15; Prácticos 2020, Prácticos 7–8; cartilla y notas 8086; laboratorio pertinente. |
| 15 | Teórico 2022 clase 16; clases históricas pertinentes; prácticos OpenFING 2020 de E/S. |
| 16 | Teórico 2014 clases 17–19; 2022 clases 17–18; Prácticos OpenFING 2020, Prácticos 9–10. |
| 19 | Teórico 2014 clase 24; 2022 clase 20; Práctico OpenFING 2020, Práctico 11. |
| 18 | Teórico 2014 clase 23; 2022 clase 19; bibliografía de rendimiento pertinente. |
| SUP | Teórico 2022 clase 21; diapositivas/notas de Superescalares 2025–2026; bibliografía complementaria identificada. |

Esta tabla es una guía inicial de localización, no sustituye la lectura de las fuentes ni certifica que cada clase completa sea aplicable. Las marcas temporales y apartados se registran en la matriz de fuentes de cada documento.

## 8. Entregables por documento

Cada tema produce:

1. Un PDF integral, navegable y autosuficiente para estudiar.
2. Su fuente editable canónica (Markdown u otro formato aprobado).
3. Los activos propios necesarios para reproducir diagramas, figuras, código y tablas.
4. Un registro de fuentes, cobertura, verificaciones, discrepancias y faltantes.

No se producen PDF independientes Aprender/Construir/Practicar. Sus funciones se integran dentro del mismo documento y solo aparecen cuando corresponden al contenido real. Las consignas se ubican antes de sus soluciones; las soluciones se mantienen en una sección final del mismo PDF o anexo interno claramente separado, para permitir practicar sin verlas.

Debe existir un índice maestro con el orden de estudio, enlaces a los 21 documentos y estado de revisión de cada uno. El índice no sustituye ningún contenido.

## 9. Criterio de suficiencia para estudiar sin otras fuentes

Un estudiante que use exclusivamente los documentos del proyecto debe poder:

- comprender los conceptos y la terminología requeridos por el programa;
- seguir las explicaciones desde los prerrequisitos, sin depender de haber visto los videos;
- reconstruir los procedimientos, algoritmos, tablas y diagramas;
- resolver ejercicios auténticos de prácticos, talleres, parciales y exámenes;
- comparar su desarrollo con soluciones completas y verificadas;
- reconocer errores frecuentes, hipótesis, límites y casos frontera;
- recuperar los objetivos oficiales y saber qué evidencia demuestra su dominio.

Las referencias a libros, videos y notas originales se conservan por trazabilidad y ampliación, pero no se utilizan para dejar fuera del documento una explicación necesaria para el examen.

## 10. Revisión de vigencia

Antes de publicar cada documento, comprobar la versión de la nota oficial, objetivos 2026, cronograma y evaluaciones recientes. Si una clase antigua contradice una convención actual, explicar la diferencia y adoptar la convención vigente para el examen. Si una fuente no se pudo consultar, marcar el faltante. No declarar que se revisaron todas las modalidades o años si solo se consultó una parte.