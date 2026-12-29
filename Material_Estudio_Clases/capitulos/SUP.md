# Superescalares {#clase-sup}

*Acompaña a la presentación Superescalares. Clase 21 (2022), dada por Federico Rivero.*

## Qué se pregunta

El docente lo dijo al cerrar la clase, leyendo los objetivos del curso. **Es de 2022: conviene confirmarlo en EVA.** *[21 · 1:58:37]*

| Entra | No entra |
|-------------------------------------------------------|------------------------------------------------------------|
| Definición de superescalar | Un ejercicio con código para decir cómo se ejecuta en el pipeline *[21 · 1:59:31]* |
| Paralelismo a nivel de instrucción y a nivel de máquina | El detalle de la lógica de la ventana de instrucciones *[21 · 1:30:36]* |
| Ventana de instrucciones y reorder buffer | Tomasulo: no lo explicó en clase *[21 · 2:00:59]* |
| Etapa de commit | |

El nivel pedido es **conceptual**. *[21 · 1:59:48]*

## Cada pieza resuelve un problema

La clase se arma así: se agrega algo para ir más rápido, aparece un problema y se agrega hardware para resolverlo. *[21 · 0:48:47]*

| Se agrega | Problema que aparece | Solución |
|--------------------------------|----------------------------------------------------|-------------------------------------|
| Operaciones de distinta duración | Terminan fuera de orden: hazards estructurales y WAW | Esperar, o más caminos de datos |
| Finalización fuera de orden | No se puede atender una interrupción de forma limpia | Commit y reorder buffer |
| Emisión fuera de orden | Hazards WAR | Register renaming |
| Predicción de saltos | Se ejecutan instrucciones que no correspondían | Bit especulativo; no llegan al commit |

**Siempre hay dos salidas:** esperar, o poner más hardware. *[21 · 0:26:30]*

## Aclaraciones

- **Cómo se detiene el pipeline:** los registros entre etapas tienen un `enable`. Con 0 no cargan. *[21 · 0:06:47]*
- **Si se detiene una etapa, se detienen todas las anteriores;** las siguientes avanzan. *[21 · 0:07:39]*
- **Por qué no alargar el reloj** hasta que entre la división: un `OR`, que es rapidísimo, demoraría lo mismo. *[21 · 0:15:43]*
- **WAW con números:** si se ejecuta `a = 3 * 5;` y después `a = 3 + 5;`, tiene que quedar 8. Como la multiplicación demora más, escribe última y queda 15. *[21 · 0:20:00]*
- **Las flags también son una dependencia de datos:** un salto que las consulta depende de la instrucción anterior. *[21 · 1:15:41]*
- **Forwarding:** se prueban programas reales (*benchmarks*) y se implementan solo las conexiones más usadas. *[21 · 1:19:35]*

### Problemas de traer dos instrucciones a la vez

| Problema | Ejemplo |
|----------------------------------|------------------------------------------------------------|
| Están en líneas de caché distintas | La primera es la última de una línea y la segunda empieza la siguiente |
| La primera es un salto | La segunda no se tenía que ejecutar |

*[21 · 1:07:46]*

Una solución es traer siempre bloques fijos, por ejemplo de a dos. *[21 · 1:10:13]*

## Reorder buffer: ejemplo con una interrupción

Una división larga y dos operaciones cortas que terminan antes. *[21 · 0:45:57]*

| Orden | Instrucción | ¿Terminó? |
|-----|-------------------|---------|
| 1 | `DIV.D F0, F2, F4` | 0 |
| 2 | `ADD.D F10, F10, F8` | 1 |
| 3 | `SUB.D F12, F12, F14` | 1 |

- **La primera tiene un 0:** no se hace commit de ninguna, aunque las otras dos terminaron. *[21 · 0:47:39]*
- **Si llega una interrupción ahora:** se descartan las tres y se vuelven a ejecutar al volver. *[21 · 0:48:16]*
- **Cuando la división termina:** se hace commit de la 1, después de la 2 y después de la 3.

### Los dos bancos de registros

| | Físico | De la arquitectura |
|-----------------------------------|-------------------------------------|------------------------------------------------------------|
| Se escribe en | Write back | Commit |
| Contenido | El más adelantado; se puede descartar | Atrasado, pero definitivo |
| Lo usan las instrucciones para leer | Sí | No |
| Para qué está | Ejecutar rápido | Recuperar el estado tras una interrupción o una mala predicción |

*[21 · 0:51:05]*

## Ventana de instrucciones y reorder buffer juntos

El docente armó este ejemplo a mano y dijo que muestra las dos estructuras. *[21 · 1:34:28]*

```
mul R2, R3, R4
add R4, R2, R6      ; necesita R2
add R1, R9, R10     ; no depende de nadie
```

| Ciclo | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|------|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `mul` | F | D | I | M1 | M2 | M3 | M4 | M5 | M6 | M7 | ME | WB | C | | |
| `add R4` | | F | D | I | I | I | I | I | I | I | E | ME | WB | C | |
| `add R1` | | | F | D | I | E | ME | WB | WB | WB | WB | WB | WB | WB | C |

- **El `add R4` espera en I:** está trancado en la ventana de instrucciones hasta tener `R2`.
- **El `add R1` espera en WB:** está trancado en el reorder buffer hasta que les toque a los anteriores.

La numeración de los ciclos es agregada: supone forwarding y un solo commit por ciclo.

### Resumen que pidió recordar

| Etapa | ¿En orden? |
|----------------|------------------------|
| Fetch y decode | Siempre en orden |
| Issue (despacho) | Puede ser fuera de orden |
| Execute | Puede ser fuera de orden |
| Commit | Siempre en orden |

*[21 · 1:23:17]*

## Register renaming

- **La idea:** cambiar el registro destino por uno libre es como elegir otra variable. *[21 · 1:40:56]*
- **Se hace siempre,** no solo cuando hay un problema. Así las instrucciones en curso escriben en registros físicos distintos y desaparecen WAR y WAW. *[21 · 1:46:37]*

Ejemplo de tabla de renombrado: *[21 · 1:45:59]*

| Registro del programa | Registro físico |
|---------------------|---------------|
| R1 | PH4 |
| R2 | PH7 |
| R3 | — |

Entra `add R3, R1, R2`:

```
Lee de PH4 y PH7, porque ahí están R1 y R2.
Escribe en uno libre, por ejemplo PH11.
La tabla queda con R3 → PH11.
```

- **Si llega una interrupción,** el renombrado también se anula. Queda solo el banco de la arquitectura. *[21 · 1:49:29]*

## Ejecución especulativa

- **Lo habitual** es suponer que el salto no se toma y seguir con lo que viene. *[21 · 2:00:33]*
- **Si la predicción falla,** se descarta todo lo posterior, como en una interrupción. *[21 · 2:00:44]*
- **Lo que escribieron en el banco físico** se recupera del banco de la arquitectura. *[21 · 1:58:13]*

> **Límite de esta fuente.** La transcripción de la clase 21 tiene tramos sin texto útil (cerca de 0:10, 0:41 y 1:01). Lo que se dijo ahí no está recogido.
