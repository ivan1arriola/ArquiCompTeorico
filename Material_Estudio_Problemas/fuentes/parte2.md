## Problema 2: velocidad crucero

::: consigna
**Problema 2** (examen 15/12/2025)

Se desea construir un prototipo de asistente de manejo de un vehículo (velocidad crucero), el mismo cuenta con un botón que permite elegir una velocidad objetivo y sensores de distancia para evitar acercarse demasiado al vehículo que está más adelante. El funcionamiento es el siguiente:

- El usuario selecciona la velocidad objetivo y presiona el botón, esto genera una interrupción `seteoVel()`. La velocidad objetivo (VelObjetivo), medida en km/h se encuentra disponible en el byte de E/S de solo lectura `VEL_OBJ`. Una vez leído el valor se pierde. El valor 0 de velocidad objetivo está reservado para indicar que se desea desactivar el sistema de velocidad crucero.
- Un radar detecta la distancia al vehículo de adelante y se puede consultar en todo momento leyendo el byte del puerto de E/S de solo lectura `RADAR`. El bit menos significativo vale 1 cuando hay una lectura válida y 0 en caso contrario. Cuando hay una lectura valida la distancia en metros se encuentra en los bits 1 a 7.
- El sistema debe intentar llegar y mantener la velocidad objetivo siempre y cuando la distancia al siguiente vehículo sea mayor a 30m. Cuando la distancia al vehículo de adelante sea menor a 30m se deberá momentáneamente disminuir la velocidad objetivo a VelObjetivo * (distancia / 30) y se deberá restaurar la velocidad objetivo original si el auto vuelve a alejarse a más de 30m.
- Para administrar la velocidad del vehículo cuando está activo el modo crucero se dispone del puerto de entrada/salida de solo escritura de tipo byte `CRUCERO`. El bit menos significativo activa el control de aceleración/desaceleración del sistema (1 activa, 0 desactiva) y el bit 1 cuando el control está activado determina si se debe acelerar el vehículo (1) o desacelerarlo (0).
- Si en algún momento el sensor detecta una distancia al vehículo más cercano de menos de 3 metros se debe desactivar el sistema de velocidad crucero y encender la alarma. La alarma se debe apagar cuando no se detecte vehículo a menos de 30m. Mientras la alarma está encendida se debe ignorar cualquier pedido de reactivar el control crucero. Para controlar la alarma se debe escribir en el bit más significativo del puerto `CRUCERO` (1 la enciende, 0 la apaga).
- El vehículo cuenta con un sensor en una de sus ruedas que dispara una interrupción `vuelta()` cada vez que se completa un giro completo de la rueda, en cuyo caso el auto habrá avanzado 2 metros.
- Se dispone de un temporizador que dispara una interrupción `tiempo()` a una frecuencia de 20Khz.

Se pide: implementar todas las rutinas en C teniendo en cuenta que la máquina está dedicada a la tarea.
:::

### Qué hay que saber

- **Receta B** (E/S con interrupciones).
- **Medir velocidad con un timer:** se cuentan los tics del timer entre dos eventos de distancia conocida. Velocidad = distancia / (tics / frecuencia).
- **Máquina dedicada:** `main` puede quedarse en un `while (1)` leyendo el radar y decidiendo la salida. Las interrupciones solo actualizan variables.

### Paso a paso

**Paso 1. Inventario de E/S.**

| Puerto o interrupción | Tipo | Contenido |
|---|---|---|
| `VEL_OBJ` | byte, lectura, se borra al leer | velocidad objetivo en km/h; 0 = desactivar |
| `RADAR` | byte, lectura | bit 0: lectura válida; bits 7…1: distancia en metros (0 a 127) |
| `CRUCERO` | byte, escritura | bit 0: control activo; bit 1: 1 acelera, 0 desacelera; bit 7: alarma |
| `seteoVel()` | interrupción | el usuario fijó una velocidad |
| `vuelta()` | interrupción | la rueda dio una vuelta: el auto avanzó 2 m |
| `tiempo()` | interrupción a 20 kHz | un tic cada 50 µs |

**Paso 2. La fórmula de la velocidad.** Si entre dos vueltas pasaron `tics` tics, el tiempo es tics / 20000 s, así que:

velocidad = 2 m / (tics / 20000 s) = 40000 / tics m/s = 40000 · 3,6 / tics km/h = **144000 / tics km/h**.

Para 1 km/h hacen falta 144000 tics, que no entran en 16 bits (máximo 65535): el contador tiene que ser `unsigned long`. Además se **satura** en 144000: si pasa ese tiempo sin vueltas, el auto va a menos de 1 km/h y se toma la velocidad como 0 (si no, la velocidad quedaría con el último valor medido aunque el auto esté parado).

**Paso 3. Estados.** Alcanza con dos indicadores: `activo` (crucero prendido) y `alarma`.

| Evento | Qué pasa |
|---|---|
| `seteoVel` con valor ≠ 0 y sin alarma | `velObjetivo = valor`, `activo = 1` |
| `seteoVel` con valor 0 y sin alarma | `activo = 0` |
| `seteoVel` con alarma | se lee el puerto (para vaciarlo) y se ignora |
| radar válido con distancia < 3 m | `activo = 0`, `alarma = 1` |
| alarma y no hay auto a menos de 30 m | `alarma = 0` (el crucero sigue apagado hasta un nuevo `seteoVel`) |

**Paso 4. Velocidad a la que se apunta.** Si hay un auto válido a menos de 30 m, el objetivo baja a velObjetivo · distancia / 30. Se multiplica **antes** de dividir: `velObjetivo * dist / 30`. Si se divide primero, `dist / 30` en enteros da 0 para toda distancia menor que 30. El producto máximo es 255 · 127 = 32385 y entra en 16 bits.

**Paso 5. Salida.** En cada vuelta del `while`: bit 7 = alarma; si el crucero está activo, bit 0 = 1 y bit 1 = 1 si la velocidad es menor que el objetivo (acelerar) o 0 si no (desacelerar). Si no está activo, bits 0 y 1 en 0.

**Hipótesis que conviene escribir en el examen.**
- Una lectura no válida del radar (bit 0 = 0) significa que no hay un auto detectado adelante.
- "Mayor a 30 m" y "menor a 30 m": a exactamente 30 m se mantiene el objetivo original.
- Al apagarse la alarma el crucero no se reactiva solo: hace falta un nuevo `seteoVel`.

### Solución completa

```c
/* ---- Solución: velocidad crucero (examen 15/12/2025, Problema 2) ---- */
#define ACTIVAR   0x01                 /* bit 0 de CRUCERO: control activo     */
#define ACELERAR  0x02                 /* bit 1 de CRUCERO: 1 acelera, 0 frena */
#define ALARMA    0x80                 /* bit 7 de CRUCERO: alarma encendida   */
#define DIST_SEG  30                   /* distancia segura (m)                 */
#define DIST_MIN  3                    /* distancia mínima (m)                 */
#define K_VEL     144000UL             /* 2 m a 20 kHz: v[km/h] = 144000 / tics */

unsigned char velObjetivo = 0;         /* km/h; 0 = crucero apagado */
unsigned char activo = 0;              /* 1 si el crucero está activo */
unsigned char alarma = 0;              /* 1 si la alarma está encendida */
unsigned short velocidad = 0;          /* velocidad medida (km/h) */
unsigned long tics = 0;                /* tics de 50 us desde la última vuelta */

void interrupt tiempo() {              /* 20 kHz */
    if (tics < K_VEL) tics++;          /* saturar: a menos de 1 km/h la rueda casi no gira */
    else velocidad = 0;                /* sin vueltas por más de 7,2 s: auto detenido */
}

void interrupt vuelta() {              /* la rueda avanzó 2 m */
    if (tics > 0) velocidad = K_VEL / tics;
    tics = 0;
}

void interrupt seteoVel() {
    unsigned char v = in(VEL_OBJ);     /* leer siempre: el valor se pierde al leerlo */
    if (alarma) return;                /* con la alarma encendida se ignora */
    velObjetivo = v;
    activo = (v != 0);                 /* 0 desactiva el crucero */
}

void main() {
    disable();
    /* instalar tiempo(), vuelta() y seteoVel() en el vector de interrupciones */
    out(CRUCERO, 0);                   /* todo apagado */
    enable();
    while (1) {                        /* máquina dedicada */
        unsigned char r = in(RADAR);
        unsigned char valida = r & 0x01;
        unsigned char dist = r >> 1;   /* bits 7..1: distancia en metros */
        unsigned short objetivo;
        unsigned char salida;

        if (valida && dist < DIST_MIN) {          /* demasiado cerca */
            activo = 0;
            alarma = 1;
        } else if (alarma && (!valida || dist >= DIST_SEG)) {
            alarma = 0;                           /* ya no hay auto a menos de 30 m */
        }

        objetivo = velObjetivo;
        if (valida && dist < DIST_SEG)            /* auto cerca: bajar el objetivo */
            objetivo = (unsigned short)velObjetivo * dist / DIST_SEG;

        salida = alarma ? ALARMA : 0;
        if (activo) {
            salida |= ACTIVAR;
            if (velocidad < objetivo) salida |= ACELERAR;   /* si no, desacelera */
        }
        out(CRUCERO, salida);
    }
}
```

Por qué cada rutina hace tan poco: en una máquina dedicada conviene que las interrupciones solo actualicen variables y que el `while (1)` tome las decisiones. `vuelta()` divide una sola vez por vuelta de rueda, no 20000 veces por segundo.

### Errores de la solución oficial

::: ojo
La solución publicada tiene la idea correcta (un `while` que lee el radar y elige entre acelerar y frenar), pero no compila ni funciona como está:
- Declara `vel_actual` y después usa `vel_act`.
- `vel_actual = 0,002 * (20000 * 3600 / tics);` usa coma decimal (en C, `0,002` es el operador coma y vale 2), y `20000 * 3600` desborda un `int` de 16 bits.
- `tics` es `int`: a velocidades bajas desborda antes de la vuelta siguiente, y si el auto se detiene la velocidad queda congelada en el último valor.
- `if (vel_obj=0)` asigna en lugar de comparar: el crucero nunca se desactiva con 0.
- `char r` con signo: si el bit 7 del radar está en 1, `r >> 1` da negativo.
- `r <= 3` enciende la alarma también a 3 m; la letra dice "menos de 3".
- Faltan punto y coma y hay caracteres sueltos (`` ` ``) en el código.
:::

### Para otros problemas

- Velocidad, frecuencia o caudal: **contar tics entre eventos** y dividir. Calcular siempre el valor máximo del contador para elegir el tipo.
- En C con enteros: **multiplicar antes de dividir** y revisar que el producto entre en el tipo.
- Leer el puerto en una variable `unsigned char` y separar los campos con máscaras (`r & 1`) y desplazamientos (`r >> 1`).

