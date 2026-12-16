# Examen del 23/07/2026

## Problema 1: máquina expendedora

::: consigna
**Problema 1** (examen 23/07/2026)

Se propone la programación de una máquina expendedora (SnackArk), para mejorar las condiciones de alimentación y las esperas en las filas a la hora del almuerzo en la facultad. La interacción entre el usuario y la máquina se describe a continuación.

El usuario elige el producto que desea comprar y presiona el botón confirmar. Al confirmar aparece en el display el monto total a pagar. A partir de este momento, el sistema acepta monedas como pago. La máquina mantiene actualizado en el display el monto restante para completar el pago. Durante el proceso de pago, el usuario puede presionar el botón cancelar. Al cancelar la máquina devuelve todas las monedas ingresadas y vuelve al estado inicial. Asimismo, si se ingresan monedas cuando no se está en etapa de pago, deben devolverse inmediatamente.

Cuando el monto ingresado alcanza o supera el precio del producto, la máquina acepta la compra. La máquina no entrega cambio. Luego de aceptar la compra, las monedas son transferidas a la caja permanente de la máquina. Se utiliza un mecanismo de entrega que debe hacer girar durante 5 segundos un cilindro asociado al producto seleccionado. Si la máquina permanece en proceso de pago durante más de 5 minutos sin recibir monedas, la compra se cancela automáticamente y las monedas ingresadas pasan a la caja de la máquina.

Aspectos de interacción con entrada/salida:
- Cuando se presiona el botón confirmar se genera una interrupción atendida por el manejador `confirmar()`. De igual forma para el botón cancelar se genera la interrupción `cancelar()`.
- Cada vez que se introduce una moneda se genera una interrupción `moneda()` y en el puerto de solo lectura `VALOR_MONEDA` de 8 bits se indica el valor de la moneda ingresada en binario. El costo de todos los productos (salen todos lo mismo) está dado por la constante `COSTO_PROD`.
- Se cuenta con un puerto de entrada/salida de solo lectura `PRODUCTO` de 8 bits utilizado para indicar el número del producto seleccionado por el usuario. Los productos están numerados del 1 al 255, no hay producto cero. El número de producto es válido inmediatamente después de que se recibe la interrupción `confirmar()` y se borra luego de leído.
- El puerto de entrada/salida de solo escritura `CTRL_CILINDRO` de 8 bits contiene el número del cilindro que debe accionarse. El valor 0 detiene todos los cilindros, en otro caso indica el número del cilindro a girar para dispensar el producto solicitado.
- El bit 0 del puerto de entrada/salida de solo escritura `CTRL_MONEDA` de 8 bits controla el mecanismo de monedas (0 guarda, 1 devuelve las monedas). Los bits 7..1 están reservados.
- Se cuenta con un puerto de entrada/salida de solo escritura `DISPLAY` de 8 bits, en el cual se coloca el monto restante expresado en binario.

Nota: el reloj del sistema tiene una frecuencia de 1Hz e invoca el manejador `reloj()`.

(La letra extraída del PDF no tiene un apartado "Se pide"; la solución oficial implementa todas las rutinas en C.)
:::

### Qué hay que saber

- **Receta B**, con una **máquina de estados**: es el corazón de este problema.
- La letra no dice si la máquina es dedicada: conviene poner toda la lógica en las rutinas, porque así la solución vale en los dos casos.

### Paso a paso

**Paso 1. Inventario.**

| Puerto o interrupción | Tipo | Contenido |
|---|---|---|
| `PRODUCTO` | byte, lectura, se borra al leer | número de producto (1 a 255) |
| `VALOR_MONEDA` | byte, lectura | valor de la moneda que entró |
| `CTRL_CILINDRO` | byte, escritura | 0 detiene; n hace girar el cilindro n |
| `CTRL_MONEDA` | byte, escritura | bit 0: 0 guarda en la caja, 1 devuelve |
| `DISPLAY` | byte, escritura | monto restante |
| `confirmar()`, `cancelar()`, `moneda()` | interrupciones | botones y monedas |
| `reloj()` | interrupción a 1 Hz | un tic por segundo |

**Paso 2. Estados.** LIBRE (esperando que confirmen), COBRANDO (aceptando monedas) y ENTREGA (el cilindro gira 5 s).

| Estado | confirmar | cancelar | moneda | reloj |
|---|---|---|---|---|
| LIBRE | leer producto, mostrar costo, ticks = 0, pasar a COBRANDO | nada | devolver | nada |
| COBRANDO | nada | devolver, display 0, pasar a LIBRE | ticks = 0; si alcanza: guardar, girar cilindro, pasar a ENTREGA; si no: restar y mostrar | a los 300 tics: guardar, display 0, pasar a LIBRE |
| ENTREGA | nada | nada | devolver | a los 5 tics: detener cilindro, pasar a LIBRE |

**Paso 3. Tiempos.** Con 1 Hz, 5 min son **300 tics** y 5 s son **5 tics**. El contador se reinicia al confirmar y con **cada moneda**, porque los 5 minutos son "sin recibir monedas". Al pasar a ENTREGA ya vale 0, porque la moneda que completó el pago lo acaba de reiniciar.

**Paso 4. Tipos.** `saldo` y `producto` son `unsigned char` (el display y los puertos son de 8 bits, sin signo); `ticks` es `unsigned short` (llega a 300, no entra en un byte).

**Paso 5. Detalle de `moneda`.** El valor se lee **siempre**, aunque haya que devolverla. Comparar `valor >= saldo` **antes** de restar: si la moneda supera el saldo, restar daría un número "negativo" que en un `unsigned char` se ve como un valor enorme.

### Solución completa

```c
#define LIBRE    0
#define COBRANDO 1
#define ENTREGA  2
#define GUARDAR  0                     // bit 0 de CTRL_MONEDA
#define DEVOLVER 1
#define T_5MIN   300                   // ticks de 1 s
#define T_5SEG   5

unsigned char estado = LIBRE;
unsigned char saldo;                   // monto restante (el display es de 8 bits)
unsigned char producto;
unsigned short ticks;

void main() {
    disable();
    OUT(DISPLAY, 0);
    OUT(CTRL_CILINDRO, 0);             // todos los cilindros detenidos
    // instalar confirmar(), cancelar(), moneda() y reloj()
    enable();
    // si la máquina fuera dedicada: while (1);
}

void interrupt confirmar() {
    if (estado == LIBRE) {             // en otro estado se ignora
        producto = IN(PRODUCTO);       // válido ahora; se borra al leerlo
        saldo = COSTO_PROD;
        OUT(DISPLAY, saldo);
        ticks = 0;
        estado = COBRANDO;
    }
}

void interrupt cancelar() {
    if (estado == COBRANDO) {
        OUT(CTRL_MONEDA, DEVOLVER);    // devuelve todo lo ingresado
        OUT(DISPLAY, 0);
        estado = LIBRE;
    }
}

void interrupt moneda() {
    unsigned char valor = IN(VALOR_MONEDA);
    if (estado == COBRANDO) {
        ticks = 0;                     // los 5 min son "sin recibir monedas"
        if (valor >= saldo) {          // alcanza o supera: sin cambio
            saldo = 0;
            OUT(DISPLAY, 0);
            OUT(CTRL_MONEDA, GUARDAR); // a la caja permanente
            OUT(CTRL_CILINDRO, producto);
            estado = ENTREGA;          // ticks ya vale 0
        } else {
            saldo = saldo - valor;
            OUT(DISPLAY, saldo);
        }
    } else {
        OUT(CTRL_MONEDA, DEVOLVER);    // fuera de la etapa de pago
    }
}

void interrupt reloj() {
    if (estado == LIBRE) return;       // nada que medir
    ticks++;
    if (estado == COBRANDO && ticks >= T_5MIN) {
        OUT(CTRL_MONEDA, GUARDAR);     // las monedas pasan a la caja
        OUT(DISPLAY, 0);
        estado = LIBRE;
    } else if (estado == ENTREGA && ticks >= T_5SEG) {
        OUT(CTRL_CILINDRO, 0);
        estado = LIBRE;
    }
}
```

Se probó con una simulación de eventos (`Proyecto/Verificaciones/V6_01_ES_Interrupciones/verif_01.c`): moneda en LIBRE, pago en varias monedas, el plazo que se reinicia con cada moneda, compra con una moneda que supera el saldo, giro de 5 s, cancelación y vencimiento de los 5 minutos.

### Errores de la solución oficial

::: ojo
La oficial tiene la misma estructura de estados, pero no conviene copiarla:
- usa los puertos `CAJA` y `CILINDRO`, que no existen en la letra (son `CTRL_MONEDA` y `CTRL_CILINDRO`);
- escribe `if estado = LIBRE`, que es una asignación y no una comparación;
- incrementa `tick` pero compara `ticks`;
- vuelve a un estado `INICIAL` que nunca se definió;
- usa `moneda` como variable dentro de la rutina `moneda()`;
- declara `saldo` como `char` con signo.
:::

### Para otros problemas

- Antes de escribir código, **la tabla estado × evento** del paso 2. Con eso el código sale casi solo, y es difícil olvidarse un caso.
- Contar en `reloj()` solo cuando hace falta (acá, fuera de LIBRE), así el contador no desborda.

## Problema 2: imágenes RGB, structs y 8086

En la letra este problema figura como "Problema 3", pero es el segundo problema del examen y la solución oficial lo llama "Problema 2".

::: consigna
**Problema 2** (examen 23/07/2026)

Se disponen de las siguientes estructuras de datos para representar imágenes en colores (RGB):

```c
typedef unsigned char uchar;

typedef struct {          typedef struct {
    uchar r;                  uchar largo;
    uchar g;                  uchar ancho;
    uchar b;                  pixel[] pixeles;
} pixel;                  } imagenRGBArreglo;

typedef struct {          typedef struct {
    uchar largo;              pixel px;
    uchar ancho;              uchar columna;
    nodoPixel* pixeles;       uchar fila;
} imagenRGBLista;             nodoPixel* sig;
                          } nodoPixel;
```

Los tipos imagenRGBArreglo e imagenRGBLista ambos representan imágenes a color, donde el color de cada píxel se define por sus componentes R (rojo), G (verde) y B (azul). Ambos tipos incluyen las componentes largo y ancho, que indican cuántas columnas y filas (respectivamente) tiene la imagen.

El tipo imagenRGBArreglo incluye arreglo de largo x ancho píxeles, mientras que el tipo imagenRGBLista mantiene la información de los píxeles en una lista. La lista no necesariamente contiene largo x ancho elementos, porque por defecto se asume que los píxeles no incluidos son 100% blancos (r = g = b = 255).

Se considera el siguiente algoritmo para convertir imágenes del tipo imagenRGBLista a imagenRGBArreglo:

```c
// PRE: imgArr->largo == imgLista->largo && imgArr->ancho == imgLista->ancho
void imgListaToArreglo(imagenRGBArreglo* imgArr, imagenRGBLista* imgLista){
    unsigned char largo = imgLista->largo;
    unsigned char ancho = imgLista->ancho;
    for (short i = 0; i < largo * ancho; i++){
        imgArr.pixeles[i].r = 255;
        imgArr.pixeles[i].g = 255;
        imgArr.pixeles[i].b = 255;
    }
    nodoPixel* pixel = imgLista->pixeles;
    while (pixel != NULL){
        char col = pixel->columna;
        char fila = pixel->fila;
        short indice = col * largo + fila;
        imgArr.pixeles[indice].r = pixel->px.r;
        imgArr.pixeles[indice].g = pixel->px.g;
        imgArr.pixeles[indice].b = pixel->px.b;
        pixel = pixel->sig;
    }
}
```

Se pide:
a) Indique cómo se dispone en memoria una variable img de tipo imagenRGBArreglo con img.largo = 2 y img.ancho = 2. Indique el tamaño de dicha variable. Asuma que la variable inicia en ES:[BX].
b) Compilar la función imgListaToArreglo a assembler 8086. Los parámetros se pasan por stack y las imágenes se asumen correctamente formadas. Se debe preservar el valor de todos los registros utilizados y retirar los parámetros del stack. Todos los punteros se representan como desplazamientos con respecto a ES.
c) Calcule la máxima cantidad de píxeles que pueden tener las imágenes para que ambas puedan estar contenidas en el segmento ES, independientemente de los colores almacenados.
:::

### Qué hay que saber

- **Receta C**: mapa de memoria del struct, marco con BP, salvar registros, `RET n`.
- `pixel[] pixeles` dentro del struct es un **arreglo dentro del struct** (los píxeles están ahí mismo), mientras que `nodoPixel* pixeles` es un **puntero** de 2 bytes.
- `MUL r8` (multiplicar por un registro de 8 bits) hace **AX = AL · r8** y no toca DX.

### Paso a paso (parte a): mapa de memoria

**Paso 1. Tamaños.** `pixel` = 3 bytes (r, g, b). `imagenRGBArreglo` = 1 (largo) + 1 (ancho) + 3 · largo · ancho.

**Paso 2. Con largo = 2 y ancho = 2** hay 4 píxeles: 2 + 4 · 3 = **14 bytes**.

| Dirección | Contenido | Dirección | Contenido |
|---|---|---|---|
| ES:[BX+0] | img.largo (= 2) | ES:[BX+7] | pixeles[1].b |
| ES:[BX+1] | img.ancho (= 2) | ES:[BX+8] | pixeles[2].r |
| ES:[BX+2] | pixeles[0].r | ES:[BX+9] | pixeles[2].g |
| ES:[BX+3] | pixeles[0].g | ES:[BX+10] | pixeles[2].b |
| ES:[BX+4] | pixeles[0].b | ES:[BX+11] | pixeles[3].r |
| ES:[BX+5] | pixeles[1].r | ES:[BX+12] | pixeles[3].g |
| ES:[BX+6] | pixeles[1].g | ES:[BX+13] | pixeles[3].b |

En general, `pixeles[i]` empieza en ES:[BX + 2 + 3·i].

### Paso a paso (parte b): compilar

**Paso 3. Mapas de los otros structs.**

| imagenRGBLista | | nodoPixel | |
|---|---|---|---|
| +0 | largo | +0, +1, +2 | px.r, px.g, px.b |
| +1 | ancho | +3 | columna |
| +2 | pixeles (puntero, 2 bytes) | +4 | fila |
| | | +5 | sig (puntero, 2 bytes) |

Un nodo ocupa 7 bytes; la cabecera de la lista, 4.

**Paso 4. Parámetros.** Hipótesis (la misma que la oficial): el llamador apila primero `imgLista` y después `imgArr`, así que [BP+4] = imgArr y [BP+6] = imgLista. La letra pide **retirar los parámetros** (2 parámetros de 2 bytes = 4 bytes). En el curso `RET` va **sin operando** (la cartilla no tiene `RET n`): se copia el IP de retorno sobre el parámetro más profundo (`[BP+6]`), se restauran los registros y se hace `ADD SP, 4` y `RET`.

**Paso 5. Registros.** DI = imgArr, SI = imgLista (después, puntero al píxel destino), CL = largo, BX = recorrido, AX y DX para cuentas. Se salvan los siete (AX, BX, CX, DX, SI, DI y BP). **BP no se usa para otra cosa.**

**Paso 6. Primer `for` (pintar de blanco).** Cantidad de píxeles = largo · ancho = `MUL CL` (máximo 255 · 255 = 65025, entra en 16 bits). En lugar de calcular 3 · i en cada vuelta, se avanza un puntero BX de 3 en 3 desde `imgArr + 2`.

**Paso 7. El `while` de la lista.** BX = `imgLista->pixeles`; mientras BX ≠ 0:
1. índice = columna · largo + fila (`MUL CL` y sumar la fila).
2. destino = imgArr + 2 + 3 · índice (multiplicar por 3 como x·2 + x).
3. copiar los tres bytes de color.
4. BX = `ES:[BX+5]` (pixel = pixel->sig).

Los campos `columna` y `fila` son `uchar`; aunque el C los guarda en `char col` (con signo), se tratan como sin signo, que es lo que son.

### Solución completa (parte b)

```asm
imgListaToArreglo:
     PUSH BP
     MOV  BP, SP                  ; [BP+4] = imgArr, [BP+6] = imgLista
     PUSH AX                      ; preservar todos los registros que se usan
     PUSH BX
     PUSH CX
     PUSH DX
     PUSH SI
     PUSH DI
     MOV  DI, [BP+4]              ; DI = imgArr
     MOV  SI, [BP+6]              ; SI = imgLista
     MOV  CL, ES:[SI]             ; CL = largo
     MOV  AL, ES:[SI+1]           ; AL = ancho
     MUL  CL                      ; AX = largo * ancho (cantidad de píxeles)
     MOV  DX, AX                  ; DX = contador del primer for
     MOV  BX, DI
     ADD  BX, 2                   ; BX = &imgArr->pixeles[0]
     CMP  DX, 0
     JE   finBlanco               ; imagen vacía: no hay nada que pintar
blanco:
     MOV  BYTE PTR ES:[BX], 255   ; pixeles[i].r = 255
     MOV  BYTE PTR ES:[BX+1], 255 ; pixeles[i].g = 255
     MOV  BYTE PTR ES:[BX+2], 255 ; pixeles[i].b = 255
     ADD  BX, 3                   ; siguiente píxel (3 bytes)
     DEC  DX
     JNZ  blanco
finBlanco:
     MOV  BX, ES:[SI+2]           ; BX = pixel = imgLista->pixeles
     XOR  DH, DH                  ; DX se usa como byte sin signo (DL)
recorrer:
     CMP  BX, 0                   ; while (pixel != NULL)
     JE   finLista
     MOV  AL, ES:[BX+3]           ; AL = pixel->columna
     MUL  CL                      ; AX = col * largo
     MOV  DL, ES:[BX+4]           ; DX = pixel->fila
     ADD  AX, DX                  ; AX = indice = col * largo + fila
     MOV  SI, AX
     SHL  SI, 1
     ADD  SI, AX                  ; SI = indice * 3
     ADD  SI, DI                  ; SI = &imgArr->pixeles[indice] - 2
     MOV  AL, ES:[BX]             ; copiar r
     MOV  ES:[SI+2], AL
     MOV  AL, ES:[BX+1]           ; copiar g
     MOV  ES:[SI+3], AL
     MOV  AL, ES:[BX+2]           ; copiar b
     MOV  ES:[SI+4], AL
     MOV  BX, ES:[BX+5]           ; pixel = pixel->sig
     JMP  recorrer
finLista:
     MOV  BX, [BP+2]              ; BX = IP de retorno (RET n no está en la cartilla)
     MOV  [BP+6], BX              ; se copia encima del parámetro más profundo
     POP  DI                      ; restaurar en orden inverso
     POP  SI
     POP  DX
     POP  CX
     POP  BX
     POP  AX
     POP  BP
     ADD  SP, 4                   ; saltear el IP viejo y el otro parámetro
     RET                          ; vuelve y quedan retirados los 2 parámetros (4 bytes)
```

Se probó en el emulador con 200 imágenes al azar (de 1 × 1 a 12 × 12, con listas de 0 a 15 nodos y basura previa en el arreglo): el arreglo resultante coincide siempre con el esperado, los siete registros quedan como estaban y el SP vuelve a su valor anterior a los dos `PUSH` del llamador.

### Paso a paso (parte c): cuántos píxeles entran

**Paso 8. Tamaño de cada imagen con N = largo · ancho píxeles.**
- Arreglo: 2 + 3N bytes.
- Lista: 4 bytes de cabecera + 7 bytes por nodo. El peor caso "independientemente de los colores" es que **ningún** píxel sea blanco: la lista tiene N nodos, 4 + 7N bytes.

**Paso 9. Las dos en un segmento de 64 KB (65536 bytes):**

2 + 3N + 4 + 7N ≤ 65536, o sea 10N ≤ 65530, así que **N ≤ 6553 píxeles**.

(Con N = 6553 ocupan exactamente 65536 bytes.)

### Errores de la solución oficial

::: ojo
La parte a) y la parte c) oficiales son correctas. La parte b) **no funciona**; se ejecutó en el emulador con las mismas 200 pruebas y falla en todas:
- `CMP BX, 0` seguido de `JNE fin`: el salto está invertido. Sale del `while` apenas la lista tiene un nodo, y si la lista está vacía entra al bucle con BX = 0. Debe ser `JE fin`.
- Usa **BP como registro de índice** (`MOV BP, AX`). Desde ahí `[BP+2]` ya no es el IP de retorno, y el final (`MOV BX, [BP+2]`, `MOV [BP+6], BX`) copia basura. Aun corrigiendo el `JNE`, falla en todos los casos con lista no vacía.
- Escribe `byte_ptr` en lugar de `BYTE PTR`.
- La letra en C tiene `imgArr.pixeles` con punto; como `imgArr` es un puntero debería ser `imgArr->pixeles`.
:::

### Para otros problemas

- Antes de compilar, **la tabla de desplazamientos** de cada struct: es la mitad del problema.
- Para recorrer un arreglo de structs conviene un puntero que avanza de a `sizeof(struct)` en lugar de multiplicar en cada vuelta.
- Un registro para cada cosa, y BP solo para el marco.
- "Cuántos elementos entran en un segmento": sumar los tamaños en el peor caso y plantear ≤ 65536.

