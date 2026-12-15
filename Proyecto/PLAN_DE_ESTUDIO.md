# Plan de Estudio — Arquitectura de Computadoras

> **Actualización V7:** la colección vigente es el libro único de 20 capítulos ([MARCO_LIBRO.md](MARCO_LIBRO.md)). Las referencias a la producción V5 son históricas. La prioridad editorial se determina por peso en el examen; primero se convierte y coteja la Nota de cada capítulo. El calendario de estudio queda como orientación, no como garantía de avance.

Este plan conserva dos horizontes: el histórico del segundo parcial y el vigente del examen.
1. **Horizonte A (Histórico, terminado):** Preparación enfocada para el **Segundo Parcial (25/11/2026, 13:00–16:00 UY)**.
2. **Horizonte B (Vigente, estudio profundo):** Estudio integral desde cero hacia el **Examen Final (15/12/2026)**, utilizando la colección V5 de 20 documentos definida en [`SEGMENTACION_DOCUMENTOS_V5.md`](SEGMENTACION_DOCUMENTOS_V5.md). Los 16 módulos de [`../Material_Estudio_Personalizado/`](../Material_Estudio_Personalizado/) quedan como antecedentes.

---

## Horizonte A — Repaso táctico histórico para el 2.º Parcial (25/11/2026, 13:00–16:00)

> **Historial, no plan vigente.** Las condiciones de ese parcial no se trasladan automáticamente al examen. Las guías `Guia_Segundo_Parcial_2026/` que se mencionan a continuación contienen datos inventados según [MEMORIA_DE_TRABAJO.md](MEMORIA_DE_TRABAJO.md); se conservan como referencia de formato, nunca como lectura técnica ni fuente de respuestas. La recomendación histórica de estudiarlas queda sin efecto.

### Reglas clave a tener presentes
- **Sin calculadora**, **con cartilla 8086** (`Material_Curso/Temario/11_Arquitectura_Intel_x86/cartillaIntel.pdf`).
- **No entra:** MAL (Clase 13 (2022)), algoritmo de Tomasulo (foro EVA).
- **Circuitos secuenciales:** entran **solo en modalidad práctica**.

### Orden de revisión recomendado sobre `Guia_Segundo_Parcial_2026/` y `Material_Estudio_Personalizado/`
1. **Revisión de las guías compiladas** ([`Material_Curso/Material_Complementario_No_Oficial/Guia_Segundo_Parcial_2026/`](../Material_Curso/Material_Complementario_No_Oficial/Guia_Segundo_Parcial_2026/)) y sus versiones completas en [`../Material_Estudio_Personalizado/`](../Material_Estudio_Personalizado/):
   - Prioridad 1 (mayor peso práctico de 2.º parcial):
     - `2026_guia_p2_08_microprocesador_8086.pdf` + [`11_Arquitectura_Intel_x86.md`](../Material_Estudio_Personalizado/11_Arquitectura_Intel_x86.md) (modos de direccionamiento, pila, recursión, `CALL`/`RET`, `BP`, strings/árboles, `DIV`/`CWD`).
     - `2026_guia_p2_04_entrada_salida_e_interrupciones.pdf` + [`12_Entrada_Salida_e_Interrupciones.md`](../Material_Estudio_Personalizado/12_Entrada_Salida_e_Interrupciones.md) (E/S programada vs interrupciones vs DMA, cálculo de tasas/máscaras, IVT en 8086, PropelLED).
     - `2026_guia_p2_01_circuitos_secuenciales.pdf` + [`06_Memorias.md`](../Material_Estudio_Personalizado/06_Memorias.md), [`07_Maquinas_De_Estado.md`](../Material_Estudio_Personalizado/07_Maquinas_De_Estado.md), [`08_Circuitos_Secuenciales.md`](../Material_Estudio_Personalizado/08_Circuitos_Secuenciales.md) (solo práctico: tablas de transición, Mealy vs Moore, flip-flops JK/D/T, contadores).
   - Prioridad 2 (rendimiento, caché y arquitectura):
     - `2026_guia_p2_07_jerarquia_de_memoria.pdf` + [`13_Jerarquia_de_Memoria.md`](../Material_Estudio_Personalizado/13_Jerarquia_de_Memoria.md) (mapeo directo / asociativo por conjuntos / totalmente asociativo, bits tag/set/offset, write-through vs write-back, bus snooping, AMAT, ejercicios Taller 11).
     - `2026_guia_p2_05_pipeline.pdf` + [`14_Pipeline.md`](../Material_Estudio_Personalizado/14_Pipeline.md) y `2026_guia_p2_06_superescalares.pdf` + [`15_Superescalares.md`](../Material_Estudio_Personalizado/15_Superescalares.md) (riesgos estructurales, de datos RAW/WAR/WAW, de control, forwarding/stalls, CPI/speedup, emisión múltiple y dependencias en Clase 21 (2022) `2022_clase_21_superescalares.md`).
   - Prioridad 3 (fundamentos teóricos de la segunda mitad):
     - `2026_guia_p2_02_maquina_logica_y_von_neumann.pdf` + [`09_Maquina_Logica_General.md`](../Material_Estudio_Personalizado/09_Maquina_Logica_General.md) y `2026_guia_p2_03_organizacion_de_la_cpu.pdf` + [`10_CPU.md`](../Material_Estudio_Personalizado/10_CPU.md) (ciclo fetch-decode-execute, registros internos, formatos de instrucción; omitir MAL).
2. **Práctica directa con soluciones oficiales recientes** ([`Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/`](../Material_Curso/Pruebas_anteriores/Letras%20y%20soluciones%20-%20Parciales%20Anteriores-20261125/)):
   - `2025/solSegundoParcialAC2025.pdf`, `2024/solSegundoParcialAC2024.pdf`, `solSegundoParcial2022.pdf`, `2024/Taller_Preparación_Segundo_Parcial.pdf`.

---

## Horizonte B — Plan de estudio profundo (desde cero hacia el Examen del 15/12/2026)

**Objetivo vigente:** dominar los 20 documentos de la colección V5. Aplicar [MARCO_DIDACTICO_V5.md](MARCO_DIDACTICO_V5.md) y respetar la [segmentación documental](SEGMENTACION_DOCUMENTOS_V5.md). La colección aún está en producción: no considerar un documento terminado hasta que cumpla las puertas de aceptación. Los módulos previos son antecedentes; comenzar por los documentos V5 disponibles y registrar los faltantes.

### Ruta documental V5

La secuencia de estudio, los identificadores, los nombres, las fuentes principales y las fronteras entre documentos se mantienen en [SEGMENTACION_DOCUMENTOS_V5.md](SEGMENTACION_DOCUMENTOS_V5.md). Orden de estudio:

| Orden | ID | Documento |
|---:|---|---|
| 1 | 01 | Sistemas de numeración |
| 2 | 02 | Códigos y errores |
| 3 | 03 | Representación interna de datos |
| 4 | 04 | Álgebra de Boole |
| 5 | 05 | Circuitos combinatorios |
| 6 | 06 | Memorias ROM |
| 7 | 07 | Flip-Flops |
| 8 | 08 | Contadores |
| 9 | 09 | Memorias RAM |
| 10 | 10 | Máquinas de estado |
| 11 | 11 | Circuitos secuenciales |
| 12 | 12 | Máquina lógica general |
| 13 | 13 | Arquitectura Von Neumann |
| 14 | 14 | Organización de la CPU |
| 15 | X86 | Arquitectura Intel 8086 |
| 16 | 15 | Entrada y salida |
| 17 | 16 | Interrupciones |
| 18 | 19 | Jerarquía de memoria |
| 19 | 18 | Pipeline |
| 20 | SUP | Superescalares |

El orden de estudio respeta el cronograma 2026. Se conservan los identificadores oficiales aunque 19 se estudie antes que 18. X86 y SUP son documentos curriculares especiales, no números de Nota de Teórico.

**Secuencia de producción editorial:** el documento 01 —Sistemas de Numeración— es el piloto metodológico único. Se produce y audita primero; solo después de su aprobación se continúa con los otros 19 documentos. El documento 10 no es piloto y se desarrollará en su posición ordinaria.



### Método para cada sesión

1. Recuperar sin apuntes lo aprendido anteriormente y detectar vacíos de conocimientos previos.
2. Estudiar una unidad conceptual de las fuentes confiables; relacionar explicación intuitiva, formalización y diagrama.
3. Resolver un ejemplo real con apoyo y luego un ejercicio real sin mirar su solución. Explicar por qué se eligió el método.
4. Corregir mediante la solución oficial o una resolución verificada; registrar el error y su causa.
5. Cerrar con recuperación de conceptos y programar el siguiente repaso según el dominio alcanzado.

Usar repasos a 1, 3 y 7 días como orientación, con un repaso adicional a 14 días si el calendario lo permite. Intercalar tipos de problemas una vez comprendidos los procedimientos básicos. No considerar dominado un tema solo por haber leído sus apuntes.

### Calendario orientativo hacia el examen

| Período | Objetivo de estudio | Práctica |
|---|---|---|
| 28/11–30/11 | Documentos 01–05: numeración, códigos, representación y lógica combinatoria. | Prácticos y preguntas auténticas de esos temas; recuperar aprendizajes previos. |
| 01/12–05/12 | Documentos 06–11: ROM, Flip-Flops, contadores, RAM, máquinas de estado y circuitos secuenciales. | Ejercicios oficiales, diseño y problemas acumulativos de 01–05. |
| 06/12–10/12 | Documentos 12–16 y X86: máquina lógica, Von Neumann, CPU, 8086, E/S e interrupciones. | Trazas de código, ejercicios del curso y repaso de 06–11. |
| 11/12–13/12 | Documentos 19, 18 y SUP; integración de toda la asignatura. | Jerarquía de memoria, Pipeline, Superescalares y simulacros con pruebas reales y soluciones ocultas. |
| 14/12 | Repaso selectivo. | Recuperación activa, fórmulas y errores persistentes; evitar releer todo. |
| 15/12 | Examen (fecha registrada en la memoria). | Confirmar previamente horario, condiciones y material permitido en fuente oficial vigente. |

El calendario es una propuesta flexible, no una programación oficial ni un compromiso de horas. Ajustar según disponibilidad, resultados de autoevaluación y requisitos confirmados. No sacrificar el estudio para completar la maquetación de los módulos.

### Seguimiento del dominio

Registrar por documento el nivel real: pendiente, comprendido con apoyo, resolución autónoma, dominio comprobado en problemas mixtos. Asociar cada estado con un ejercicio o pregunta real y su origen. Priorizar los temas con errores persistentes y los objetivos oficiales todavía no dominados. El estado de aprendizaje personal es independiente del estado editorial de los archivos.
