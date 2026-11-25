# Plan de implementación del piloto v4 — módulo 01

Basado en `diagnostico_inicial.md` y en `Proyecto/MARCO_DIDACTICO_V4.md` (§3–§6, §9.1). Decisiones de la sesión principal (Opus), 2026-11-25.

## Principios

- Se parte del módulo v3 (contenido verificado). No se reescribe desde cero: se **reorganiza, corrige y completa**.
- Se conservan todas las fuentes, citas literales, consignas, soluciones y erratas detectadas.
- No se agrega ninguna consigna, ejemplo ni dato que no esté en el repo. La práctica guiada usa ejercicios reales con ayudas identificadas como "adaptación didáctica".
- Cada cálculo nuevo o cambiado se agrega a `verif_01_v4.py`, en esta carpeta, y se ejecuta.

## Estructura del módulo v4

1. **Frontmatter:** `estilo: "v4"`, `estado: "piloto v4 — en revisión del usuario"` y `ultima_revision` con la hora real.
2. **Apertura — guía de aprendizaje.** Va antes de la Parte I:
   - Para qué sirve el tema: relevancia y conexión con el resto del curso (03 representación, 05/06 circuitos y ROM, 11 direcciones 8086, Lab 1).
   - Objetivos oficiales literales.
   - Conocimientos previos: división entera, potencias, sistema decimal posicional. Ninguno se enseñó en otro módulo del curso; vienen de la escuela.
   - Mapa conceptual (Mermaid): valor ↔ numeral en base b ↔ polinomio ↔ conversiones (A/B, entera/fraccionaria, agrupación) ↔ exactitud ↔ aritmética.
   - Ruta de estudio (orden y capas).
   - Matriz de objetivos: objetivo oficial y fuente · nivel/verbo · sección teórica · método (Parte II) · actividades y origen · evidencia de dominio · estado.
   - Qué se evalúa (ya existe; mover acá).
   - Índice general.
   - Leyenda de capas: **[Esencial]**, **[Profundización]**. La comprensión profunda va en el cuerpo, sin marca.
3. **Parte I — Teoría desde cero.** Mismo contenido, reordenado según la secuencia del marco:
   - 1.1 Arranca del decimal (123 = 1·10² + 2·10 + 3, Clase 02 (2022) p001) para llegar a la base b. Se agrega un **visual de pesos posicionales** con un ejemplo de las Notas (`1011.11₂ = 11.75`, Notas pág. 3).
   - **Nuevo 1.x: valor, numeral y patrón de bits.** Distinción explícita con fuentes: Clase 02 (2014) p005 ("la expresión de un número no cambia su cantidad", 14 manzanas) y p006 (los ceros a la izquierda no son significativos en numeración, sí en representación); remite al módulo 03. Lectura propia marcada.
   - §3.2: corregir T2. Equivalencia de los dos criterios de corte y caso N = 0 (lectura propia, verificada).
   - §4.2 y §5: corregir T1 (residuo fraccionario) y T4 (racionales). Tres categorías con nombres claros: **finita** (residuo 0), **periódica exacta** (período identificado y marcado) y **aproximada** (cortada con residuo no nulo). Redondeo y truncamiento solo si una fuente los pide (Taller 0 "Cambio de base" 2 e): "cota del error y error real").
   - §6: agregar que se conservan los ceros internos de cada grupo y que multiplicar por la base corre la coma (ya está en §8 con `7000h × 10h`; mover la idea a §6 o §7 con esa misma fuente).
   - §7: aritmética. Agregar lo que encuentre el `explorador`. Si no hay ejercicios reales de aritmética binaria, anotarlo como faltante.
   - Las citas extensas del docente y los recuadros de libros que se repiten quedan en el cuerpo **solo si sostienen el razonamiento**. El resto pasa a un apartado "Profundización" al final de cada sección.
4. **Parte II — Cómo resolver.**
   - **II.0 Guía de selección del algoritmo** (flujo Mermaid): qué método usar según base de origen, base de destino y tipo de número.
   - Corregir T1 en II.3 y T3 en II.6 (Ej. 7 en base 3).
   - **Práctica guiada con ayuda decreciente**, con el Ej. 4 del Práctico 0 (en OpenFING):
     - 4 a) `11,25` totalmente resuelto: es el ejemplo demostrado.
     - 4 b) `16,16`: ya es el ejemplo de II.3.
     - 4 c) `0,0001`: parcialmente resuelto (primeros pasos y pistas; el estudiante completa).
     - 4 d) `−10,25`: solo pistas.
     - Para el resto: pistas para los Ej. 1 y 2. Cada ayuda se rotula "Ayuda didáctica sobre una consigna real (Práctico 0 (2026), Ej. N)". La solución completa queda en el Anexo S.
   - Los errores frecuentes se mantienen.
5. **Parte III — Ejercicios para hacer.**
   - Cada ejercicio con origen, **dificultad estimada** (★ a ★★★, criterio propio declarado) y **objetivo que cubre**.
   - **III.0 Autoevaluación (recuperación activa):** preguntas teóricas reales, para responder sin mirar: Práctico 0 a), b), c); examen julio 2024 P3 a); las preguntas del Taller 0 "Cambio de base" 2 b), c), d); "Cambio de base" 3 b).
   - **Simulacro**: examen julio 2022 P4 + examen julio 2024 P3, identificados como preguntas reales de exámenes anteriores, con tiempo sugerido y sin calculadora (condición registrada en los foros para los parciales 2026; para el examen, sin confirmar).
6. **Cierre — integración y resumen para repasar.** Sin teoría nueva:
   - tabla de métodos y cuándo usarlos;
   - potencias de 2;
   - Tabla 1;
   - criterios de parada;
   - errores críticos;
   - conexiones: 03 (Ca2, punto flotante), 05/06 (ROM: tamaño en potencias de 2), 11 (direcciones segmento × 16), Lab 1.
7. **Anexo S** (se mantiene; se corrige T3 y se agregan las soluciones que falten), **Anexo A**, **Anexo B**.
8. **Anexo C — Auditoría, verificaciones, erratas y faltantes.** Reemplaza "Faltantes":
   - verificaciones (script, comando, cantidad de casos, resultado);
   - erratas de fuentes;
   - correcciones T1 a T4;
   - lecturas propias;
   - faltantes;
   - enlace a este plan y al diagnóstico.

## Verificación

- `verif_01_v4.py` incluye los 301 casos de `verif_01_v3.py` más los nuevos:
  - Ej. 7 en base 3, paso a paso;
  - equivalencia de criterios de corte y N = 0;
  - clasificación finita, periódica o aproximada;
  - las ayudas de la práctica guiada.
- Comprobación de anclas, de bloques `div` balanceados y de citas literales del docente contra las transcripciones.
- Rúbrica final en `auditoria_final.md`.
