### solExAC202512 · Problema 1
**Errata de la solución oficial.** La idea es correcta, pero el programa de carga tiene errores:
- `long TAM_ROM = 1 << 32;` no vale 2^32: `1` es un `int` y desplazarlo 32 lugares es un error (en la práctica da 0 o 1). Además, en un `long` de 32 bits no entra 2^32. Conviene usar dos `for` de 65536 vueltas, uno por cada tira.
- Usa `short` con signo para las tiras: `i >> 16` sobre un `long` negativo arrastra el signo. Con `unsigned` no hay problema.
- Para la salida, contar **cuántos valores distintos** puede dar la distancia (de 0 a 16 son 17 valores, 5 bits), no el valor máximo.
Solución paso a paso y verificada: `Problemas_Ultimos_3_Examenes_Resueltos.pdf`.

### solExAC202512 · Problema 2
**Errata de la solución oficial.** La idea es correcta (un `while` que lee el radar y elige entre acelerar y frenar), pero no compila ni funciona como está:
- Declara `vel_actual` y después usa `vel_act`.
- `vel_actual = 0,002 * (20000 * 3600 / tics);` usa coma decimal (en C, `0,002` es el operador coma y vale 2), y `20000 * 3600` desborda un `int` de 16 bits.
- `tics` es `int`: a velocidades bajas desborda antes de la vuelta siguiente, y si el auto se detiene la velocidad queda congelada en el último valor.
- `if (vel_obj=0)` asigna en lugar de comparar: el crucero nunca se desactiva con 0.
- `char r` con signo: si el bit 7 del radar está en 1, `r >> 1` da negativo.
- `r <= 3` enciende la alarma también a 3 m; la letra dice "menos de 3".
Solución paso a paso: `Problemas_Ultimos_3_Examenes_Resueltos.pdf`.

### solExAC202602 · Problema 1
**Errata de la solución oficial.** La lógica es correcta, pero:
- `mensaje db 0 dup(16)` reserva **un** byte con valor 16; lo correcto es `16 DUP(0)`.
- `IN AL, DX,` tiene una coma de más; `interupt` está mal escrito en el C.
- Usa etiquetas `else` y `for`, que confunden con C; mejor nombres como `guardar` y `copiar`.

### solExAC202602 · Problema 2
**Nota.** La solución oficial es correcta (se verificó ejecutándola en un emulador de 8086). Solución paso a paso: `Problemas_Ultimos_3_Examenes_Resueltos.pdf`.

### solExAC202607 · Problema 1
**Errata de la solución oficial.** Tiene la estructura de estados correcta, pero no conviene copiar el código:
- usa los puertos `CAJA` y `CILINDRO`, que no existen en la letra (son `CTRL_MONEDA` y `CTRL_CILINDRO`);
- escribe `if estado = LIBRE`, que es una asignación y no una comparación (y le faltan los paréntesis);
- incrementa `tick` pero compara `ticks`;
- vuelve a un estado `INICIAL` que nunca se definió;
- usa `moneda` como variable dentro de la rutina `moneda()`;
- declara `saldo` como `char` con signo.
Solución paso a paso: `Problemas_Ultimos_3_Examenes_Resueltos.pdf`.

### solExAC202607 · Problema 2
**Errata de la solución oficial.** Las partes a) y c) son correctas. La parte b) **no funciona** (se probó en un emulador de 8086 y falla en todos los casos):
- `CMP BX, 0` seguido de `JNE fin`: el salto está invertido. Debe ser `JE fin`.
- Usa **BP como registro de índice** (`MOV BP, AX`). Desde ahí `[BP+2]` ya no es el IP de retorno y el final del procedimiento copia basura.
- Escribe `byte_ptr` en lugar de `BYTE PTR`.
- La letra en C tiene `imgArr.pixeles` con punto; como `imgArr` es un puntero debería ser `imgArr->pixeles`.
Versión corregida y verificada: `Problemas_Ultimos_3_Examenes_Resueltos.pdf`.

### solExAC202412 · Problema 1
**Nota.** La letra tiene dos erratas de C: el struct se declara `typedef struct {...} nodo*;` y `nodo* izq, der;` (der quedaría como struct, no como puntero). La solución interpreta lo que se quiso decir: dos punteros de 2 bytes, nodo de 8 bytes (valor en +0, diferencia en +2, izq en +4, der en +6). En el `if` falta la llave que cierra antes del `else`. En la parte b) el consumo por llamado es 14 bytes porque se preservan BP, AX, BX y CX; si se preservan otros registros, la cuenta cambia.

### solExAC202412 · Problema 2
**Nota.** El texto oficial dice "una ROM de 64x4", pero la figura usa una **ROM de 64x8 como si fuera de 128x4**: A6 elige la mitad alta o baja de la palabra (S[7..4] o S[3..0]) con dos AND y un OR. Ese es el movimiento "ROM ancha usada como angosta" (Receta A). La cadena completa: 64x8 → 128x4; 128x4 + 128x5 en paralelo → 128x9; dos de 128x9 → 256x9 (con A7 a los CS); esa 256x9 + la 256x9 disponible → 512x9 (con A8). En el programa de C falta la llave que abre el `for` externo; con i = 0, `num = i − 1` da −1, y como se toman solo 9 bits, equivale a x − 1 módulo 512.

### solExAC202507 · Problema 1
**Errata de la solución oficial.** En el caso 3 falta enmascarar el resultado a los bits de salida, y en un lugar dice "64K x 64" donde corresponde la organización calculada en la parte a). La idea (una sección de la ROM por representación, elegida con los bits de modo) es correcta.
