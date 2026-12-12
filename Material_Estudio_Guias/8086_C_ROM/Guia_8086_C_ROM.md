---
title: "8086, C y ROM"
subtitle: "Guía visual: registros, banderas, stack, todas las instrucciones de la cartilla, interrupciones, el C de los problemas y memorias ROM"
numero: "Guía"
ficha: "Material de estudio personalizado (no oficial) · Notas 8086 (2011, 2016, 2017), Notas 05, 06 y 16 · Cartilla Intel del curso · Exámenes 2025–2026 · Revisión: 12/12/2026 · Examen: 15/12/2026"
lang: es
---

# Cómo usar esta guía

La guía tiene cuatro capítulos de contenido. Cada uno se puede leer solo.

| Capítulo | Qué tiene | Para qué te sirve en el examen |
|---|---|---|
| 2 · El Intel 8086 | registros, memoria segmentada, datos en memoria, banderas, saltos, **todas las instrucciones de la cartilla** con ejemplo, stack y funciones | preguntas de 8086 y compilar C a ensamblador |
| 3 · Interrupciones | el mecanismo completo, el vector, el 8259, `INT`/`IRET`, nivel y flanco, máquina dedicada o no, plantillas | el problema de E/S (el más frecuente) y sus preguntas |
| 4 · El C de los problemas | máscaras y corrimientos, el C de interrupciones, el C que después se compila al 8086 | escribir rutinas y cargar ROMs |
| 5 · Memorias ROM | decodificador, multiplexor, demultiplexor, triestado, ROM, organización, bancos, `CS` y `OE`, carga en C | el problema de ROM |

Todos los ejemplos de instrucciones se ejecutaron en un emulador de 8086 y todos los programas en C se compilaron y probaron (ver la sección de fuentes al final).

**Convenciones.** Los números con `0x` están en hexadecimal. "Byte" = 8 bits, "palabra" = 16 bits. En las figuras del stack, las direcciones **menores están arriba**.

## Preguntas guía

Estas diez preguntas marcan lo que tenés que poder contestar con la guía. Al lado de cada una está dónde está lo que necesitás.

| # | Pregunta | Dónde está |
|---:|---|---|
| 1 | Dirección física de `[DS:DI]`, un `ES` equivalente y por qué ningún `DS` sirve con cierto desplazamiento | §[Memoria segmentada](#memoria-segmentada) |
| 2 | Tamaño y bytes de un `struct` con `char` y `short` en *little endian* | §[Datos en memoria](#datos-en-memoria) |
| 3 | `CF` frente a `OF` en `ADD AL, BL`; `JG`/`JL` frente a `JA`/`JB` | §[Banderas](#banderas) y §[Comparar y saltar](#comparar-y-saltar) |
| 4 | `[BP]`, `[BP+2]`, `[BP+4]` tras `PUSH BP; MOV BP, SP`; consumo de stack de una recursión | §[El stack](#el-stack) |
| 5 | Dónde van `IP` y `CS` en el vector; partir una dirección física; orden `CLI`, escritura, `STI` | §[Vector de interrupciones](#vector-de-interrupciones) y §[Instalar una rutina](#instalar-una-rutina) |
| 6 | Pasos del 8086 con un 8259; qué hace `IRET`; por qué salvar registros | §[Qué pasa cuando llega una interrupción](#qué-pasa-cuando-llega-una-interrupción) y §[Contexto](#contexto-por-qué-salvar-registros) |
| 7 | Flanco con OR cableado; máquina dedicada o no | §[Nivel o flanco](#nivel-o-flanco) y §[Máquina dedicada o no dedicada](#máquina-dedicada-o-no-dedicada) |
| 8 | Líneas de dirección, palabras y capacidad de una ROM | §[Dimensionar una ROM](#dimensionar-una-rom) |
| 9 | `CS = 0` frente a `OE = 0`; usar una ROM ancha como una más angosta | §[Chip Select y Output Enable](#chip-select-y-output-enable) y §[Reorganizar una ROM](#reorganizar-una-rom) |
| 10 | Bucle en C que carga una tabla con campos de bits y un bit que elige la operación | §[Máscaras y corrimientos](#máscaras-y-corrimientos) y §[Cargar una ROM en C](#cargar-una-rom-en-c) |

: Las preguntas no se resuelven acá: la guía da la teoría y el método, con ejemplos de números distintos.

# El Intel 8086

## El 8086 en una página

Las Notas (8086, parte 1, 2016) lo resumen en seis rasgos:

| Rasgo | Qué significa |
|---|---|
| Procesador de **16 bits** | registros, ALU y buses internos de 16 bits. Una *palabra* son 16 bits. |
| Memoria **segmentada** | direcciones de **20 bits** (1 MB) armadas con dos valores de 16 bits. |
| **12 registros visibles** "con personalidad" | cada uno tiene usos especiales; además IP y FLAGS, parcialmente visibles. |
| **Little endian** | en la dirección menor va el byte menos significativo. |
| **CISC** | instrucciones de largo variable (1 a 6 bytes), con multiplicación y división enteras. |
| **Stack por hardware** | `PUSH`, `POP`, `CALL`, `RET`, `INT` e `IRET` lo usan directamente. |

: Características del 8086 [N8086-1].

Reglas de las instrucciones [N8086-1]:

- Tienen **a lo sumo dos operandos**: `INSTR op1, op2`. El resultado queda en `op1`.
- **A lo sumo un operando puede ser memoria**: no existe `MOV [x], [y]`.
- La memoria se direcciona **de a byte**.

## Registros

![Los registros del 8086. AX, BX, CX y DX se pueden usar enteros (16 bits) o por mitades (8 bits).](figuras/registros.svg)

Cada registro "tiene personalidad": hay instrucciones que lo usan sin que lo nombres.

| Registro | Uso implícito que tenés que recordar |
|---|---|
| `AX` (`AL`, `AH`) | operando y resultado de `MUL` y `DIV`; dato de `IN` y `OUT`; `CBW` extiende `AL` en `AX` |
| `BX` | único registro de datos que sirve como puntero: `[BX]`, `[BX+SI]`, `[BX+2]` |
| `CX` (`CL`) | `CL` es la cantidad de lugares en `SHL`, `SHR`, `SAR`, `ROL`, `ROR` cuando no es 1 |
| `DX` | parte alta en `MUL` y `DIV` de 16 bits (`DX.AX`); dirección del puerto en `IN` y `OUT` |
| `SI`, `DI` | índices: `[SI]`, `[DI]`, `[BX+SI+desp]` |
| `BP` | puntero al marco de la función en el stack; `[BP…]` usa **SS** por defecto |
| `SP` | tope del stack: apunta a la **última posición ocupada** |
| `CS`, `DS`, `SS`, `ES` | segmentos de código, datos, stack y extra |
| `IP` | desplazamiento de la próxima instrucción (con `CS`) |
| `FLAGS` | banderas de estado y de control |

: Uso implícito de cada registro [N8086-1; CART].

```asm
    MOV CH, 1            ; parte alta de CX = 0x01
    MOV CL, 0            ; parte baja de CX = 0x00
                         ; ahora CX vale 0x0100
```

::: ojo
**Escribir una mitad no toca la otra.** `MOV AL, 5` cambia solo los 8 bits bajos de `AX`; `AH` queda como estaba. Por eso, antes de usar `AX` como índice o en una suma de 16 bits después de cargar solo `AL`, poné `AH` en 0 (`XOR AH, AH` o `MOV AH, 0`).
:::

## Memoria segmentada

Con 16 bits solo se llega a 64 KB. El 8086 arma direcciones de **20 bits** (1 MB) así [N8086-1]:

![Dirección física = segmento × 16 + desplazamiento. Multiplicar por 16 es agregar un 0 hexadecimal a la derecha.](figuras/segmentacion.svg)

```text
dirección física = segmento × 16 + desplazamiento
                 = segmento × 0x10 + desplazamiento
segmento  :  0x3000  →  0x30000   (se agrega un 0 a la derecha)
desplaz.  :            + 0x1002
física    :            = 0x31002
```

Se escribe `DS:0x1002` o `DS:[0x1002]` (dirección **segmentada**) y se lee "segmento DS, desplazamiento 0x1002".

### Qué es un segmento

- Un segmento es una **ventana de 64 KB** que empieza en `segmento × 16`. Si `CS = 0x3100`, su segmento va de `0x31000` a `0x40FFF` [N8086-1].
- Los segmentos empiezan siempre en una dirección **múltiplo de 16** (`0x…0`). A esos bloques de 16 bytes se les llama **párrafos**.
- Los segmentos **se pueden solapar**, incluso por completo: es una construcción, no algo que esté marcado en la memoria [N8086-1].
- Consecuencia: **la misma dirección física tiene muchas direcciones segmentadas**. `0x3000:0x1002`, `0x3100:0x0002` y `0x3001:0x0FF2` son todas `0x31002`.

### Método: ¿qué segmento necesito para un desplazamiento dado?

Querés que `S:d` sea la dirección física `F`. Despejás:

```text
S × 16 + d = F      ⇒      S = (F − d) / 16
```

Hay solución solo si se cumplen **las tres** condiciones:

| Condición | Por qué | Cómo se ve en hexadecimal |
|---|---|---|
| `F − d ≥ 0` | el segmento no puede ser negativo | — |
| `F − d` múltiplo de 16 | `S × 16` siempre termina en 0 | la **última cifra** de `F − d` es 0, o sea **F y d terminan en la misma cifra** |
| `S ≤ 0xFFFF` | el registro de segmento tiene 16 bits | `F − d ≤ 0xFFFF0` |

: Condiciones para encontrar el segmento. Si la última cifra hexadecimal de `F` y de `d` no coinciden, **ningún** segmento sirve.

**Ejemplo (Notas 8086, parte 1).** Se quiere escribir en la dirección física `0x31002` y se tienen `CS = 0x3200`, `DS = 0x5200`, `ES = 0x3000`, `SS = 0x0100`.

```text
CS = 0x3200 → empieza en 0x32000 > 0x31002          → no llega
DS = 0x5200 → empieza en 0x52000 > 0x31002          → no llega
ES = 0x3000 → d = 0x31002 − 0x30000 = 0x1002        → ES:[0x1002]  ✓
SS = 0x0100 → d = 0x31002 − 0x01000 = 0x30002       → no entra en 16 bits
```

**Ejemplo propio.** ¿Qué `ES` hace que `ES:[0x0002]` sea `0x31002`? `(0x31002 − 0x0002) / 16 = 0x31000 / 0x10 = 0x3100`. ¿Hay algún `DS` tal que `DS:[0x0007]` sea `0x31002`? `0x31002 − 0x0007 = 0x30FFB`, que termina en `B`: no es múltiplo de 16, así que **no hay ninguno** (dicho de otra forma: `0x31002` termina en 2 y `0x0007` en 7).

### Segmento por defecto

Cuando no escribís el segmento, el 8086 elige uno:

| Acceso | Segmento por defecto |
|---|---|
| leer la próxima instrucción (`IP`) | `CS` |
| `PUSH`, `POP`, `CALL`, `RET` (`SP`) | `SS` |
| operando con `BP`: `[BP+4]`, `[BP+SI]` | `SS` |
| cualquier otro operando de memoria: `[0x200]`, `[BX]`, `[SI]`, `[BX+DI+2]` | `DS` |

: Segmento por defecto. Se puede forzar otro con un **prefijo**: `ES:[BX]`, `CS:[tics]`.

## Datos en memoria

### Little endian

Una palabra ocupa dos bytes consecutivos. En el 8086, el **byte menos significativo va en la dirección menor** [N8086-1].

![Después de MOV ES:[0x1000], AX con AX = 0x1234, en ES:0x1001 queda 0x12 (ejercicio de las Notas 8086, parte 1).](figuras/endian.svg)

### Declarar datos en ensamblador

| Directiva | Reserva | Ejemplo | Equivale en C |
|---|---|---|---|
| `db` | bytes | `cont db 0` | `char cont = 0;` |
| `dw` | palabras (2 bytes) | `total dw 0x1234` | `short total = 0x1234;` |
| `n dup(v)` | n copias de v | `buf db 16 dup(0)` | `char buf[16] = {0};` |
| `dw n dup(v)` | n palabras | `tabla dw 10 dup(0)` | `short tabla[10];` |

: Directivas de datos [N8086-1; N8086-2]. Ojo con el orden en `dup`: `16 dup(0)` son 16 ceros; `0 dup(16)` no reserva nada útil.

En los problemas del curso, `char` ocupa **1 byte** y `short` **2 bytes**.

### Arreglos y structs

Las Notas (8086, parte 2) fijan las reglas para compilar tipos estructurados:

- **Arreglo:** los elementos van uno a continuación del otro; cada uno ocupa lo que ocupa su tipo. El elemento `i` está en `inicio + i × tamaño`.
- **Struct:** los campos van uno a continuación del otro, **en el orden en que se declaran**; el struct ocupa **la suma** de lo que ocupan sus campos. En el curso **no se agregan bytes de relleno** (alineación).
- **Arreglo de structs:** cada elemento ocupa `tamaño del struct`; el campo `c` del elemento `i` está en `inicio + i × tamaño + desplazamiento de c`.

**Ejemplo propio.** `struct reg { char id; short v[2]; char ok; };` y `struct reg r[2];` con `r[0] = {0x41, {0x1234, 0xBEEF}, 1}` y `r[1] = {0x42, {0x0005, 0xFFFF}, 0}`.

| Campo | Tamaño | Desplazamiento dentro del struct |
|---|---:|---:|
| `id` | 1 | 0 |
| `v[0]` | 2 | 1 |
| `v[1]` | 2 | 3 |
| `ok` | 1 | 5 |
| **total** | **6** | |

: Tamaño = 1 + 2 × 2 + 1 = 6 bytes. El arreglo `r` ocupa 12 bytes.

| Dirección (desde `r`) | +0 | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 | +9 | +10 | +11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Campo | `id` | `v[0]` bajo | `v[0]` alto | `v[1]` bajo | `v[1]` alto | `ok` | `id` | `v[0]` bajo | `v[0]` alto | `v[1]` bajo | `v[1]` alto | `ok` |
| Byte | 41 | **34** | **12** | **EF** | **BE** | 01 | 42 | 05 | 00 | FF | FF | 00 |

: Mapa de memoria de `r`. Cada `short` aparece "dado vuelta" por ser *little endian*.

Acceso a los campos con `BX` apuntando al comienzo de un elemento, y recorrido del arreglo:

```asm
    MOV AL, [BX]          ; AL = r[i].id      (desplazamiento 0)
    MOV AX, [BX+1]        ; AX = r[i].v[0]    (desplazamiento 1)
    MOV AX, [BX+3]        ; AX = r[i].v[1]    (desplazamiento 3)
    MOV AL, [BX+5]        ; AL = r[i].ok      (desplazamiento 5)
    ADD BX, 6             ; pasar al elemento siguiente: + tamaño del struct
```

## Banderas

![El registro FLAGS. Las banderas de la cartilla están en color.](figuras/flags.svg)

| Bandera | Nombre | Vale 1 cuando… | Ejemplo (8 bits) |
|---|---|---|---|
| `CF` | Carry | la operación **sin signo** se pasó: hubo acarreo saliente del bit más significativo (en una suma) o hizo falta "pedir prestado" (en una resta). También recibe el bit que sale en corrimientos y rotaciones. | `0xFF + 0x01 = 0x00`, CF = 1 |
| `OF` | Overflow | la operación **con signo** (complemento a 2) dio un resultado que no entra: el signo del resultado está mal | `0x50 + 0x50 = 0xA0` (80 + 80 = −96), OF = 1 |
| `ZF` | Zero | el resultado es 0 | `0x07 − 0x07`, ZF = 1 |
| `SF` | Sign | el bit más significativo del resultado es 1 | resultado `0xA0`, SF = 1 |
| `PF` | Parity | el byte bajo del resultado tiene una cantidad **par** de unos | `0x30` (dos unos), PF = 1 |
| `AF` | Auxiliary carry | hubo acarreo del bit 3 al 4 (para BCD) | `0x0F + 0x01`, AF = 1 |
| `IF` | Interrupt | las interrupciones enmascarables están habilitadas | `STI` → IF = 1, `CLI` → IF = 0 |
| `TF` | Trap | ejecución paso a paso (depuración) | `INT` la pone en 0 |

: Banderas de la cartilla [CART; N8086-1]. `DF` no aparece en la cartilla.

### CF y OF: el mismo resultado leído de dos formas

La ALU suma bits; **no sabe** si vos los pensás con o sin signo. Por eso calcula las dos banderas y vos usás la que corresponde:

- `CF` responde "¿se pasó **sin signo**?" (rango 0 a 255 en 8 bits).
- `OF` responde "¿se pasó **con signo**?" (rango −128 a 127 en 8 bits).

| `AL` | `BL` | `ADD AL, BL` | Sin signo | Con signo | CF | OF | ZF | SF |
|---|---|---|---|---|:-:|:-:|:-:|:-:|
| `0x10` | `0x20` | `0x30` | 16 + 32 = 48 ✓ | 16 + 32 = 48 ✓ | 0 | 0 | 0 | 0 |
| `0xFF` | `0x01` | `0x00` | 255 + 1 = 256 ✗ | −1 + 1 = 0 ✓ | **1** | 0 | 1 | 0 |
| `0x50` | `0x50` | `0xA0` | 80 + 80 = 160 ✓ | 80 + 80 = −96 ✗ | 0 | **1** | 0 | 1 |
| `0x80` | `0x80` | `0x00` | 128 + 128 = 256 ✗ | −128 + −128 = 0 ✗ | **1** | **1** | 1 | 0 |

: Los cuatro casos posibles. Resultados obtenidos en el emulador.

::: clave
**Regla rápida para OF en una suma:** hay overflow si los dos operandos tienen **el mismo signo** y el resultado tiene **el signo contrario**. Si los operandos tienen signos distintos, una suma **nunca** da overflow.

**Regla rápida para CF en una suma:** hay carry si el resultado sin signo "dio la vuelta", o sea si el resultado es **menor** que cualquiera de los operandos sin signo.

**En una resta `A − B`:** `CF = 1` si, sin signo, `A < B` (hubo préstamo). `OF = 1` si `A` y `B` tienen signos distintos y el resultado tiene el signo de `B`.
:::

### Qué banderas toca cada instrucción

| Grupo | Instrucciones | Banderas |
|---|---|---|
| Aritméticas | `ADD`, `ADC`, `SUB`, `SBB`, `NEG`, `CMP` | O, S, Z, P, C, A según el resultado |
| Incremento | `INC`, `DEC` | O, S, Z, P, A — **no tocan CF** |
| Lógicas | `AND`, `OR`, `XOR` | S, Z, P según el resultado; **CF = 0 y OF = 0** |
| `NOT` | | ninguna |
| Multiplicación | `MUL` | CF = OF = 1 si la mitad alta del resultado no es 0; el resto queda indefinido |
| División | `DIV` | todas indefinidas |
| Corrimientos | `SAL`, `SHL`, `SAR`, `SHR` | CF = último bit que salió; S, Z, P según el resultado |
| Rotaciones | `ROL`, `ROR` | solo O y C |
| Transferencia | `MOV`, `PUSH`, `POP`, `IN`, `OUT`, saltos, `CALL`, `RET` | ninguna |
| Control | `CLC`/`STC`, `CLI`/`STI` | CF / IF |
| Interrupciones | `INT`; `IRET`, `POPF` | IF = 0 y TF = 0; restauran todas |

: Resumen de la cartilla [CART]. La cartilla marca MUL y DIV como "afectan O, S, Z, P, C, A"; lo de "indefinido" viene del comportamiento real del 8086: no uses ZF ni SF después de `MUL` o `DIV`.

## Comparar y saltar

`CMP op1, op2` hace `op1 − op2`, **actualiza las banderas y descarta el resultado** [CART]. Después, un salto condicional mira las banderas.

| Comparación en C | Sin signo (`unsigned`, índices, direcciones) | Con signo (`char`, `short`, `int`) | Banderas que mira |
|---|---|---|---|
| `a == b` | `JE` / `JZ` | `JE` / `JZ` | ZF = 1 |
| `a != b` | `JNE` / `JNZ` | `JNE` / `JNZ` | ZF = 0 |
| `a > b` | `JA` / `JNBE` (*above*) | `JG` / `JNLE` (*greater*) | sin signo: CF = 0 y ZF = 0 · con signo: ZF = 0 y SF = OF |
| `a >= b` | `JAE` / `JNB` / `JNC` | `JGE` / `JNL` | CF = 0 · SF = OF |
| `a < b` | `JB` / `JNAE` / `JC` (*below*) | `JL` / `JNGE` (*less*) | CF = 1 · SF ≠ OF |
| `a <= b` | `JBE` / `JNA` | `JLE` / `JNG` | CF = 1 o ZF = 1 · ZF = 1 o SF ≠ OF |

: Saltos condicionales de la cartilla, agrupados. Además están `JO`/`JNO` (OF), `JS`/`JNS` (SF) y `JC`/`JNC` (CF).

::: clave
**Above/Below = sin signo. Greater/Less = con signo.** El tipo de la variable en C decide cuál usar, no los valores.
:::

**Ejemplo (verificado en el emulador).** `AL = 0xFF`, `BL = 0x01`, `CMP AL, BL` deja CF = 0, ZF = 0, SF = 1, OF = 0.

| Salto | Condición | ¿Salta? | Lectura |
|---|---|---|---|
| `JA` | CF = 0 y ZF = 0 | **sí** | sin signo: 255 > 1 |
| `JG` | ZF = 0 y SF = OF | **no** | con signo: −1 < 1 |

Por qué SF = OF significa "mayor o igual con signo": si no hubo overflow (OF = 0), el signo del resultado es el verdadero, y `a − b ≥ 0` cuando SF = 0. Si hubo overflow (OF = 1), el signo está invertido, así que `a − b ≥ 0` cuando SF = 1. En los dos casos: SF = OF.

::: ojo
**Alcance de los saltos condicionales.** El operando `d` de la cartilla es un desplazamiento de **1 byte** con signo (−128 a +127 bytes). Si el destino está más lejos, se invierte la condición y se usa `JMP`:

```asm
    JNE  seguir           ; condición invertida, salto corto
    JMP  lejos            ; JMP no tiene ese límite
seguir:
```
:::

### Del `if` y los bucles al ensamblador

Patrón de las Notas (8086, parte 1): se evalúa la condición **contraria** y se salta por encima del bloque.

```c
if (x < 10) {          // x es short (con signo)
    y = 1;
} else {
    y = 2;
}
```

```asm
    CMP  WORD PTR [x], 10    ; x − 10, solo banderas
    JGE  sino                ; condición contraria a x < 10 (con signo)
    MOV  WORD PTR [y], 1     ; bloque del if
    JMP  finsi               ; no ejecutar el else
sino:   MOV  WORD PTR [y], 2     ; bloque del else
finsi:
```

```c
for (i = 0; i < n; i++) suma += v[i];   // v es short[], n e i unsigned
```

```asm
    XOR  SI, SI              ; SI = 0: desplazamiento en bytes (i × 2)
    XOR  CX, CX              ; CX = i = 0
    XOR  AX, AX              ; AX = suma = 0
evaluar:
    CMP  CX, [n]             ; i − n
    JAE  fin                 ; sin signo: si i >= n, terminar
    ADD  AX, [v + SI]        ; suma += v[i]
    ADD  SI, 2               ; siguiente short: 2 bytes
    INC  CX                  ; i++
    JMP  evaluar
fin:    MOV  [suma], AX
```

## Operandos y modos de direccionamiento

La cartilla usa estas letras para decir qué operando acepta cada instrucción:

| Letra | Significa | Ejemplo |
|---|---|---|
| `r` | registro de uso general de 8 o 16 bits | `AL`, `BX` |
| `R` | registro de 16 bits | `BX` |
| `m` | memoria de 1 o 2 bytes | `[BX]`, `BYTE PTR [SI+2]` |
| `M` | memoria de 2 bytes | `WORD PTR [BP+4]` |
| `W` | memoria de 4 bytes (doble palabra) | dirección lejana guardada en memoria |
| `i` | inmediato de 1 o 2 bytes | `5`, `0x1234` |
| `a` | dirección absoluta de 2 bytes | etiqueta cercana |
| `A` | dirección absoluta de 4 bytes (segmento:desplazamiento) | etiqueta lejana |
| `d` | desplazamiento de 1 byte | destino de un salto condicional |

: Tipos de operando [CART].

| Modo | Ejemplo | Dónde está el dato |
|---|---|---|
| Inmediato | `MOV AX, 2` | en la instrucción |
| Registro | `MOV AX, BX` | en un registro |
| Directo | `MOV AX, ES:[0x200]` | en la dirección escrita en la instrucción |
| Indirecto por registro | `MOV AX, [BX]` | en la dirección que tiene el registro |
| Indexado | `MOV AX, [BX+SI+4]` | base + índice + desplazamiento |

: Modos de direccionamiento [N8086-1].

Las combinaciones permitidas para el indirecto son [CART]:

```text
{ BX | BP } [ + { SI | DI } ] [ + desplazamiento ]
            { SI | DI }       [ + desplazamiento ]
                                desplazamiento
```

O sea: a lo sumo **una base** (`BX` o `BP`), a lo sumo **un índice** (`SI` o `DI`) y un número. `[AX]`, `[CX]`, `[DX]`, `[BX+BP]` y `[SI+DI]` **no existen**.

**`BYTE PTR` y `WORD PTR`.** Cuando ningún operando es registro, el ensamblador no sabe el tamaño: `MOV [BX], 0` es ambiguo. Se escribe `MOV BYTE PTR [BX], 0` (1 byte) o `MOV WORD PTR [BX], 0` (2 bytes).


## Las instrucciones de la cartilla, una por una

Cada ficha dice **qué hace**, **qué operandos acepta** (letras de la sección anterior), **qué banderas cambia** y un **ejemplo con los valores antes y después**. Todos los ejemplos se ejecutaron en un emulador; las banderas que se muestran son las que importan para esa instrucción.

### Transferencia de datos

| Instrucción | Operandos | Qué hace | Banderas |
|---|---|---|---|
| `MOV op1, op2` | `r, m` ← `r, m, i` | `op1 = op2`. No mueve memoria a memoria. | ninguna |
| `PUSH op` | `R, M` | `SP = SP − 2`; `Mem[SS:SP] = op` | ninguna |
| `POP op` | `R, M` | `op = Mem[SS:SP]`; `SP = SP + 2` | ninguna |
| `PUSHF` | — | `SP = SP − 2`; `Mem[SS:SP] = FLAGS` | ninguna |
| `POPF` | — | `FLAGS = Mem[SS:SP]`; `SP = SP + 2` | **todas** |
| `IN op1, op2` | `AL, AX` ← `i, DX` | lee el puerto `op2` | ninguna |
| `OUT op1, op2` | `i, DX` ← `AL, AX` | escribe `op2` en el puerto `op1` | ninguna |

: Transferencia [CART].

```asm
    MOV  AX, 0x1234        ; AX = 0x1234                    (inmediato → registro)
    MOV  BX, AX            ; BX = 0x1234                    (registro → registro)
    MOV  [0x0200], AX      ; DS:0x0200 = 34, DS:0x0201 = 12 (registro → memoria)
    MOV  CL, [0x0201]      ; CL = 0x12                      (memoria → registro)
    MOV  BYTE PTR [BX], 7  ; DS:[BX] = 7                    (inmediato → memoria)
    ;  MOV  [0x0200], [0x0300]   ✗ no existe: memoria a memoria
    ;  MOV  DS, 0x3000           ✗ no se carga un segmento con inmediato: MOV AX, 0x3000 ; MOV DS, AX
```

```asm
    MOV  DX, 0x40          ; dirección del puerto en DX
    IN   AL, DX            ; AL = byte leído del puerto 0x40
    OUT  DX, AL            ; escribe AL en el puerto 0x40
    IN   AX, DX            ; AX = palabra leída del puerto 0x40
    IN   AL, 0x2C          ; forma con número de puerto inmediato (8 bits)
```

`PUSH` y `POP` se ven en detalle en §[El stack](#el-stack).

### Aritméticas

| Instrucción | Operandos | Qué hace | Banderas |
|---|---|---|---|
| `ADD op1, op2` | `r, m` ← `r, m, i` | `op1 = op1 + op2` | O S Z P C A |
| `ADC op1, op2` | `r, m` ← `r, m, i` | `op1 = op1 + op2 + CF` | O S Z P C A |
| `SUB op1, op2` | `r, m` ← `r, m, i` | `op1 = op1 − op2` | O S Z P C A |
| `SBB op1, op2` | `r, m` ← `r, m, i` | `op1 = op1 − op2 − CF` | O S Z P C A |
| `INC op` | `r, m` | `op = op + 1` | O S Z P A (**no C**) |
| `DEC op` | `r, m` | `op = op − 1` | O S Z P A (**no C**) |
| `NEG op` | `r, m` | `op = not op + 1` (opuesto en complemento a 2) | O S Z P C A |
| `CBW` | — | `AX = AL` extendiendo el signo | ninguna |
| `MUL op` | `r` | 8 bits: `AX = AL × op` · 16 bits: `DX.AX = AX × op` | C, O (las demás indefinidas) |
| `DIV op` | `r` | 8 bits: `AL = AX div op`, `AH = AX mod op` · 16 bits: `AX = DX.AX div op`, `DX = DX.AX mod op` | indefinidas |

: Aritméticas [CART]. `MUL` y `DIV` son **sin signo**.

| Ejemplo | Antes | Después | Banderas |
|---|---|---|---|
| `ADD AX, BX` | AX = 0x1234, BX = 0x0F0F | AX = 0x2143 | CF = 0, OF = 0 |
| `SUB AL, BL` | AL = 0x03, BL = 0x05 | AL = 0xFE (−2) | **CF = 1** (3 < 5 sin signo), OF = 0, SF = 1 |
| `SUB AL, BL` | AL = 0x80, BL = 0x01 | AL = 0x7F | CF = 0, **OF = 1** (−128 − 1 no entra) |
| `INC AL` con CF = 1 | AL = 0xFF | AL = 0x00 | ZF = 1, **CF sigue en 1** |
| `DEC AX` | AX = 0x0000 | AX = 0xFFFF | SF = 1, CF sin cambio |
| `NEG AL` | AL = 0x05 | AL = 0xFB (−5) | CF = 1 (siempre, salvo si era 0) |
| `NEG AL` | AL = 0x00 | AL = 0x00 | CF = 0, ZF = 1 |
| `CBW` | AX = 0x00F6 (AL = −10) | AX = 0xFFF6 | — |
| `CBW` | AX = 0xAB76 (AL = 118) | AX = 0x0076 | — |

: Ejemplos aritméticos verificados.

**`ADC` y `SBB`: números más largos que 16 bits.** Se opera primero la parte baja y después la alta "con el carry".

```asm
; suma de 32 bits: DX.AX = DX.AX + BX.CX
; con DX.AX = 0x0001FFFF y BX.CX = 0x00000001
    ADD  AX, CX            ; parte baja: 0xFFFF + 0x0001 = 0x0000, CF = 1
    ADC  DX, BX            ; parte alta: 0x0001 + 0x0000 + 1 = 0x0002
                           ; resultado: DX.AX = 0x00020000
; resta de 32 bits: DX.AX = DX.AX − BX.CX
; con DX.AX = 0x00020000 y BX.CX = 0x00010001
    SUB  AX, CX            ; 0x0000 − 0x0001 = 0xFFFF, CF = 1 (préstamo)
    SBB  DX, BX            ; 0x0002 − 0x0001 − 1 = 0x0000
                           ; resultado: DX.AX = 0x0000FFFF
```

**`MUL` y `DIV`: dónde está cada cosa.**

| | Operando de 8 bits (`MUL BL`, `DIV BL`) | Operando de 16 bits (`MUL BX`, `DIV CX`) |
|---|---|---|
| `MUL`: entra | `AL` y el operando | `AX` y el operando |
| `MUL`: sale | `AX` (16 bits) | `DX` = parte alta, `AX` = parte baja |
| `DIV`: entra | dividendo en `AX` | dividendo en `DX.AX` (32 bits) |
| `DIV`: sale | cociente en `AL`, resto en `AH` | cociente en `AX`, resto en `DX` |

: Registros implícitos de `MUL` y `DIV` [CART].

| Ejemplo | Antes | Después |
|---|---|---|
| `MUL BL` | AL = 0x10, BL = 0x20 | AX = 0x0200 (16 × 32 = 512), CF = OF = 1 porque AH ≠ 0 |
| `MUL BL` | AL = 0x03, BL = 0x04 | AX = 0x000C, CF = OF = 0 |
| `MUL BX` | AX = 0x1000, BX = 0x0030 | DX = 0x0003, AX = 0x0000 (0x30000) |
| `DIV BL` | AX = 0x0064 (100), BL = 7 | AL = 0x0E (14), AH = 0x02 (2) |
| `DIV CX` | DX = 0, AX = 0x06A9 (1705), CX = 6 | AX = 0x011C (284), DX = 1 (ejemplo de las Notas 8086, parte 2) |

: Ejemplos de `MUL` y `DIV` verificados.

::: ojo
**Antes de `DIV` de 16 bits, poné `DX` en 0** (`XOR DX, DX`): el dividendo es `DX.AX`, no `AX`. Antes de `DIV` de 8 bits, el dividendo es todo `AX`: si solo cargaste `AL`, poné `AH` en 0. Si el cociente no entra en `AL` (o `AX`), el 8086 genera la interrupción de división (tipo 0).

**`MUL BL` pisa `AH`** y `MUL BX` pisa `DX`, aunque el resultado sea chico.
:::

### Lógicas

| Instrucción | Operandos | Qué hace | Banderas |
|---|---|---|---|
| `AND op1, op2` | `r, m` ← `r, m, i` | bit a bit: 1 si los dos son 1 | S Z P, **C = 0, O = 0** |
| `OR op1, op2` | `r, m` ← `r, m, i` | bit a bit: 1 si alguno es 1 | S Z P, **C = 0, O = 0** |
| `XOR op1, op2` | `r, m` ← `r, m, i` | bit a bit: 1 si son distintos | S Z P, **C = 0, O = 0** |
| `NOT op` | `r, m` | invierte cada bit | ninguna |

: Lógicas [CART].

| Ejemplo | Antes | Después | Para qué se usa |
|---|---|---|---|
| `AND AL, 0x0F` | AL = 0xB6 (1011 0110) | AL = 0x06 (0000 0110) | **quedarse** con algunos bits (máscara) |
| `OR AL, 0x81` | AL = 0x30 (0011 0000) | AL = 0xB1 (1011 0001) | **prender** bits |
| `XOR AL, 0xFF` | AL = 0x5A (0101 1010) | AL = 0xA5 (1010 0101) | **invertir** bits |
| `XOR AX, AX` | AX = 0x1234 | AX = 0x0000, ZF = 1 | poner en 0 |
| `NOT AL` | AL = 0x5A | AL = 0xA5 | invertir todo |

: Ejemplos lógicos verificados.

Para **apagar** bits se usa `AND` con la máscara invertida: `AND AL, 0xFE` apaga el bit 0. Para **preguntar** por un bit sin cambiar el registro, se copia y se hace `AND`, o se compara el resultado:

```asm
    MOV  DX, ESTADO        ; puerto de estado
    IN   AL, DX            ; AL = estado
    AND  AL, 0x80          ; me quedo con el bit 7; ZF = 1 si estaba en 0
    JZ   noListo           ; bit 7 = 0 → no hay dato
```

### Corrimientos y rotaciones

| Instrucción | Operandos | Qué hace | Banderas |
|---|---|---|---|
| `SHL op, n` = `SAL op, n` | `r, m` ; `1, CL` | corre a la izquierda; entra 0 por la derecha; el bit que sale va a CF | O S Z P C A |
| `SHR op, n` | `r, m` ; `1, CL` | corre a la derecha; entra 0 por la izquierda | O S Z P C A |
| `SAR op, n` | `r, m` ; `1, CL` | corre a la derecha **manteniendo el signo** (copia el bit más significativo) | O S Z P C A |
| `ROL op, n` | `r, m` ; `1, CL` | rota a la izquierda: el bit que sale entra por la derecha (y se copia en CF) | O, C |
| `ROR op, n` | `r, m` ; `1, CL` | rota a la derecha: el bit que sale entra por la izquierda (y se copia en CF) | O, C |

: Corrimientos y rotaciones [CART]. `n` es `1` o `CL`; para correr 3 lugares: `MOV CL, 3` y `SHL AL, CL`.

![Las cinco operaciones sobre AL = 0x96 (1001 0110), un lugar. Resultados verificados: SHL → 0x2C, SHR → 0x4B, SAR → 0xCB, ROL → 0x2D, ROR → 0x4B.](figuras/corrimientos.svg)

| Operación | Equivale a | Ejemplo |
|---|---|---|
| `SHL op, k` | multiplicar por 2^k (sin signo y con signo, si no se pasa) | `AL = 3`, `SHL AL, CL` con `CL = 3` → `AL = 24` |
| `SHR op, k` | dividir por 2^k **sin signo** | `0x96` (150) → `0x4B` (75) |
| `SAR op, k` | dividir por 2^k **con signo** (redondea hacia −∞) | `0x96` (−106) → `0xCB` (−53) |
| `ROL`/`ROR` con k = 4 en 8 bits | intercambiar las dos mitades (*nibbles*) | `ROR AL, CL` con `CL = 4`: `0x96` → `0x69` |

: Usos típicos.

### Banderas de control

| Instrucción | Qué hace |
|---|---|
| `CLC` | CF = 0 |
| `STC` | CF = 1 |
| `CLI` | IF = 0: **deshabilita** las interrupciones enmascarables (`disable()` en C) |
| `STI` | IF = 1: **habilita** las interrupciones (`enable()` en C) |

: Control de banderas [CART].

### Saltos, llamadas y retornos

| Instrucción | Operandos | Qué hace |
|---|---|---|
| `JMP destino` | `a, R, M, A, W` | **cercano** (*near*): `IP = destino` · **lejano** (*far*): `CS:IP = destino` |
| `Jcc destino` | `d` | si la condición se cumple, `IP = IP + d` (ver §[Comparar y saltar](#comparar-y-saltar)) |
| `CALL destino` | `a, R, M, A, W` | near: `PUSH IP`; `IP = destino` · far: `PUSH CS`; `PUSH IP`; `CS:IP = destino` |
| `RET` | — | near: `POP IP` · far: `POP IP`; `POP CS` |

: Saltos y llamadas [CART]. El `IP` que se apila es el de la **instrucción siguiente** al `CALL`.

- **Near** = dentro del mismo segmento de código: solo cambia `IP`. **Far** = puede cambiar de segmento: cambian `CS` e `IP`.
- Un procedimiento se declara `PROC` (cercano) o `PROC FAR` y debe terminar con el `RET` del mismo tipo.
- El 8086 real tiene además `RET n`, que después de desapilar la dirección de retorno suma `n` a `SP` (descarta `n` bytes de parámetros). Las Notas del curso, en cambio, ajustan el stack a mano (ver §[El stack](#el-stack)).

![Lo que queda en el stack después de CALL NEAR, CALL FAR y de una interrupción. SP apunta a la última posición ocupada.](figuras/stack_call.svg)

### Interrupciones

| Instrucción | Operandos | Qué hace | Banderas |
|---|---|---|---|
| `INT n` | `0x00 … 0xFF` | `PUSHF`; `PUSH CS`; `PUSH IP`; `CS:IP = Mem[n × 4]` | I = 0, T = 0 |
| `IRET` | — | `POP IP`; `POP CS`; `POPF` | todas (las restaura) |

: Interrupciones [CART]. El capítulo 3 está dedicado a esto.

## El stack

### Cómo funciona

- El stack está en el segmento `SS`. `SP` apunta a la **última posición ocupada** (el tope) [N8086-1].
- **Crece hacia direcciones menores:** `PUSH` primero resta 2 a `SP` y después escribe.
- **Cada posición ocupa 2 bytes**, sin importar el dato: no hay `PUSH AL` [N8086-1].
- `POP` lee el tope y suma 2 a `SP`. El dato **sigue en la memoria** (es basura): solo dejó de estar "dentro" del stack.
- Lo que se apila se desapila en **orden inverso** (LIFO).

![PUSH AX, PUSH BX, POP CX con SS:SP = 0x2000:0x0100 al comenzar. Resultado verificado: CX = 0x2222, SP = 0x00FE.](figuras/stack_push.svg)

### Funciones: parámetros, retorno y contexto

Las Notas (8086, parte 2) describen dos formas de pasar parámetros y resultados:

| | Por registros | Por stack |
|---|---|---|
| Cómo | se acuerda en qué registros entra y sale cada dato | el llamador hace `PUSH` de los parámetros antes del `CALL`; los resultados quedan en el stack al volver |
| Ventaja | rápido, sin accesos a memoria | sin límite de cantidad; sirve para recursión |
| Problema | pocos registros; el llamador tiene que liberar los que reciben resultados | hay que acceder con `BP` y **ajustar el stack** |
| Cómo se especifica | "recibe en AX y BX, devuelve en AX" | cantidad y orden: "recibe DIVIDENDO y DIVISOR, con el último en el tope" |

: Pasaje de parámetros [N8086-2].

**Preservar el contexto** quiere decir que, al volver, los registros tienen el mismo valor que antes de llamar (salvo los que devuelven resultados). Se hace en tres pasos [N8086-2]:

1. Al entrar, `PUSH` de todos los registros que la función usa.
2. Ejecutar el cuerpo.
3. Antes de `RET`, `POP` de esos registros **en orden inverso**.

### El marco con BP

`SP` se mueve con cada `PUSH`, así que no sirve como referencia fija. Las Notas usan **`BP`**: al entrar se guarda el `BP` del llamador y se copia `SP` en `BP`. Desde ahí, los parámetros están a distancias fijas de `BP` [N8086-2].

```asm
f       PROC                   ; procedimiento cercano (near)
    PUSH BP                ; guardo el BP del llamador
    MOV  BP, SP            ; BP apunta al tope: SS:[BP] = BP viejo
    PUSH AX                ; preservo lo que voy a usar
    PUSH CX
    MOV  AX, [BP+6]        ; primer parámetro (el que se apiló primero)
    MOV  CX, [BP+4]        ; segundo parámetro (el último apilado)
    ...                    ; cuerpo
    POP  CX                ; restauro en orden inverso
    POP  AX
    POP  BP
    RET
f       ENDP
```

![Marco de una función near con dos parámetros. [BP] usa SS por defecto.](figuras/stack_marco.svg)

| Dirección | Contenido (función **near**) | Contenido (función **far**) |
|---|---|---|
| `[BP]` | `BP` del llamador | `BP` del llamador |
| `[BP+2]` | `IP` de retorno | `IP` de retorno |
| `[BP+4]` | último parámetro apilado | `CS` de retorno |
| `[BP+6]` | parámetro anterior | último parámetro apilado |
| `[BP−2]`, `[BP−4]`… | registros salvados o variables locales | ídem |

: Dónde queda cada cosa después de `PUSH BP` y `MOV BP, SP`.

![Marco de un procedimiento far y de una rutina de interrupción, con el mismo PUSH BP; MOV BP, SP.](figuras/stack_marco_far.svg)

### Devolver resultados por stack y ajustar

Si la función devuelve **tantos resultados como parámetros**, escribe los resultados encima de los parámetros (`MOV [BP+4], …`) y el llamador los saca con `POP`. Ejemplo de las Notas: `DIV-ENTERA` recibe DIVIDENDO y DIVISOR y devuelve RESTO y COCIENTE en esas mismas posiciones.

Si hay **más parámetros que resultados**, al volver sobra espacio: la función tiene que dejar la dirección de retorno en el tope y los resultados debajo. Las Notas lo resuelven con `RESTA` (dos parámetros, un resultado):

```asm
RESTA   PROC                   ; push MINUENDO; push SUSTRAENDO; call RESTA; pop DIFERENCIA
    PUSH BP
    MOV  BP, SP
    PUSH CX
    MOV  CX, [BP+6]        ; CX = minuendo
    SUB  CX, [BP+4]        ; CX = minuendo − sustraendo
    MOV  [BP+6], CX        ; resultado en el lugar del primer parámetro
    MOV  CX, [BP+2]        ; CX = dirección de retorno
    MOV  [BP+4], CX        ; la bajo un lugar, encima del resultado
    POP  CX
    POP  BP
    ADD  SP, 2             ; descarto la copia vieja: ahora el tope es la dirección de retorno
    RET                    ; vuelve con el resultado en el tope
RESTA   ENDP
```

Si hay **más resultados que parámetros**, el llamador reserva lugar antes (por ejemplo `SUB SP, 2` o un `PUSH` de relleno) [N8086-2]. La otra opción, la más simple, es que el **llamador** descarte los parámetros después del `CALL` con `ADD SP, 2 × cantidad`.

### Consumo de stack

El **consumo de stack** de una función es cuántos bytes apila, como máximo, desde que el llamador empieza a pasarle los parámetros hasta que vuelve. Se suma, por cada invocación:

| Qué se apila | Bytes |
|---|---:|
| parámetros pasados por stack | 2 por parámetro |
| dirección de retorno | 2 (near) o 4 (far) |
| `BP` guardado | 2 |
| registros salvados (contexto) | 2 por registro |
| variables locales en el stack | lo que ocupen |

: Consumo de una invocación. Una interrupción suma 6 bytes (FLAGS, CS, IP) más lo que salve la rutina.

**Ejemplo (examen 15/12/2025, solución oficial de la Pregunta 4 b).** Una función `sumar` near recibe tres parámetros por stack y guarda `BP` y `AX`. La solución dice: "El consumo de stack de la función son 12 bytes: 6 bytes de parámetros, 2 bytes de IP, 4 bytes de contexto salvado por la función" (los 4 bytes son `BP` y `AX`).

**Recursión.** Cada llamada recursiva apila su propio marco **antes** de que termine la anterior, así que los marcos se acumulan. Se plantea una recurrencia [N8086-2]:

```text
consumo(caso base)  = c₀                      (lo que apila la llamada que no se vuelve a llamar)
consumo(n)          = c + consumo(n − 1)      (su marco + lo que consume la llamada interna)
```

Si todas las invocaciones apilan lo mismo (`c₀ = c`) y hay `k` invocaciones vivas al mismo tiempo en el punto más profundo, el consumo máximo es **`k × c`**.

::: ojo
**Contá bien las invocaciones.** `f(n)` que baja hasta `f(0)` tiene **n + 1** invocaciones vivas en el punto más profundo: `f(n), f(n−1), …, f(0)`. Si la letra da la "profundidad" como cantidad de llamadas, usá ese número directamente. Escribí en el examen qué estás contando.
:::

**Ejemplo de las Notas (factorial, versión 1).** `FACT` recibe `n` en `AX`, devuelve en `BX` y no preserva registros: lo único que apila cada llamada es el `IP` de retorno (2 bytes).

```text
consumo(0) = 2
consumo(n) = 2 + consumo(n − 1)      ⇒     consumo(n) = 2 × (n + 1)
```

**Ejemplo propio (verificado en el emulador).** `short suma(short n) { if (n == 0) return 0; return n + suma(n − 1); }`, con `n` por stack, resultado en `AX` y preservando `BX`.

```asm
suma    PROC                   ; recibe n en el stack, devuelve en AX
    PUSH BP                ; 2 bytes
    MOV  BP, SP
    PUSH BX                ; 2 bytes: contexto
    MOV  AX, [BP+4]        ; AX = n
    CMP  AX, 0
    JNE  recursivo
    JMP  fin               ; caso base: AX = 0
recursivo:
    MOV  BX, AX            ; BX = n
    DEC  AX                ; AX = n − 1
    PUSH AX                ; parámetro de la llamada interna
    CALL suma              ; AX = suma(n − 1)
    ADD  SP, 2             ; el llamador descarta el parámetro
    ADD  AX, BX            ; AX = n + suma(n − 1)
fin:    POP  BX
    POP  BP
    RET
suma    ENDP
```

```text
por invocación: parámetro 2 + IP 2 + BP 2 + BX 2 = 8 bytes
invocaciones vivas con n = 5: suma(5) … suma(0) = 6
consumo máximo = 6 × 8 = 48 bytes            (el emulador midió 48; con n = 0, 8; con n = 1, 16)
```

## Del C al 8086: resumen de traducciones

| En C | En 8086 |
|---|---|
| variable global `char c;` / `short s;` | `c db 0` / `s dw 0` |
| `x = y + 3;` | `MOV AX, [y]` · `ADD AX, 3` · `MOV [x], AX` |
| `v[i]` con `v` de `short` | índice en bytes `i × 2`: `MOV SI, i` · `SHL SI, 1` · `MOV AX, [v + SI]` |
| `p->campo` / `s.campo` | `[BX + desplazamiento del campo]` |
| `if (a < b)` con signo / sin signo | `CMP` + `JGE` / `JAE` hacia el `else` |
| `while (cond) {…}` | etiqueta, `CMP`, salto con la condición contraria al final, `JMP` al comienzo |
| llamada `f(a, b)` | `PUSH a` · `PUSH b` · `CALL f` · `ADD SP, 4` (o según la especificación) |
| `return x;` | dejar `x` en el registro acordado (por ejemplo `AX`) y `RET` |
| `in(P)` | `MOV DX, P` · `IN AL, DX` |
| `out(P, v)` | `MOV DX, P` · `MOV AL, v` · `OUT DX, AL` |
| `disable()` / `enable()` | `CLI` / `STI` |
| `void interrupt r()` | `r PROC FAR` · salvar registros · cuerpo · restaurar · `IRET` |

: Traducciones frecuentes [N8086-1; N8086-2; soluciones oficiales de exámenes].


# Interrupciones

## La idea

Con **polling** (en el curso, "poleo") el programa pregunta una y otra vez al controlador si tiene algo. Las Notas lo muestran con una terminal: a 5 teclas por segundo y una CPU de 1 MIPS, de las 200.000 instrucciones disponibles entre tecla y tecla solo se usan unas 1000 para procesarla; el resto se pierde esperando [N16, §16.2.1].

Con **interrupciones**, el controlador **avisa** cuando necesita a la CPU.

> Una interrupción consiste en un mecanismo que provoca la alteración del orden lógico de ejecución de instrucciones como respuesta a un evento externo, generado por el hardware de entrada/salida en forma asincrónica al programa que está siendo ejecutado y fuera de su control. [N16, §16.3]

| Palabra clave | Qué quiere decir |
|---|---|
| **alteración** | la próxima instrucción no es la que apunta `IP` sino la primera de la rutina de servicio |
| **externo** | lo genera el hardware de E/S, no el programa |
| **asincrónico** | puede llegar entre dos instrucciones cualesquiera |

: Las tres ideas de la definición.

En el 8086 hay tres orígenes [N8086-3]: de **hardware** (dispositivos de E/S), **internas** (por ejemplo división entre cero en `DIV`) y de **software** (instrucción `INT n`, llamadas al sistema). Además está la **NMI**, que no se puede enmascarar.

## El pedido: nivel o flanco

El controlador tiene una salida (INT, INTR o IRQ) que vale **1 mientras tiene un pedido pendiente**; suele ser el reflejo de un bit de su registro de ESTADO. Baja a 0 cuando la rutina hace lo que el controlador considera "pedido atendido" (leer el dato, leer el estado o escribir un registro, según el dispositivo). La CPU mira su entrada INT **al terminar cada instrucción** [N16, §16.4].

### Nivel o flanco

| Detección | La CPU ve un pedido cuando… | Consecuencia |
|---|---|---|
| por **nivel** | la entrada INT **está** en 1 | si al terminar la rutina INT sigue en 1, se vuelve a entrar enseguida: no se pierde nada, pero la rutina tiene que "bajar" el pedido |
| por **flanco** | la entrada INT **pasa** de 0 a 1 | un pedido que llega mientras la línea ya está en 1 no produce flanco y **se pierde** |

: Nivel y flanco [N16, §§16.4.1–16.4.2].

### El problema del flanco con OR cableado

Si varios controladores comparten una sola línea (sus salidas unidas en **OR cableado**), la línea vale 1 mientras **alguno** tenga un pedido.

![A pide y se atiende. B pide mientras la línea sigue en 1 por A: no hay flanco. Cuando la rutina atiende solo a A, la línea queda en 1 por B y ya no habrá ningún flanco nuevo.](figuras/flanco.svg)

Si la rutina atiende solo al primero que encuentra y termina, **B queda sin atender y la línea nunca vuelve a 0**: no hay más flancos y **todo el mecanismo se bloquea** [N16, §16.6.2]. La solución es que la rutina se asegure de que la línea **estuvo en 0** antes de salir: seguir recorriendo los controladores hasta que **ninguno** tenga pedido pendiente.

## Quién interrumpió

| Mecanismo | Cómo funciona | Prioridad |
|---|---|---|
| líneas INT independientes | una entrada por controlador (SPARC las tiene codificadas en 4 bits) | la que fije la CPU |
| INT/INTA en cadena (*daisy chain*) | una sola INT en OR cableado; la CPU responde INTA, que pasa de controlador en controlador; el primero con pedido corta la cadena y pone su identificador en el bus de datos | gana el más cercano a la CPU |
| **controlador de interrupciones** (8259) | recibe varias IRQ, pide a la CPU por INTR y, al recibir INTA, pone en el bus el número configurado para esa IRQ | configurable |
| por software | todos en OR a una INT; la rutina recorre los registros de estado buscando el bit de pedido | la del recorrido: fija, con tabla o *round-robin* |

: Formas de identificar al controlador [N16, §16.6 y §16.8.1].

El 8259 se configura con registros: el **número** (identificador) de cada IRQ, las **prioridades** y si cada entrada es por **flanco o nivel** [N8086-3].

## Qué pasa cuando llega una interrupción

Las Notas describen lo que hace la CPU [N16, §16.5]: termina la instrucción en curso, **salva IP** (Intel además salva FLAGS y CS), **identifica** al controlador, obtiene la **dirección de la rutina**, **enmascara** las interrupciones y salta.

Con el 8086 y un 8259 [N8086-3; CART, fila `INT`]:

![Secuencia completa, desde el pedido hasta la vuelta con IRET.](figuras/timeline.svg)

| Paso | Quién | Qué pasa |
|---:|---|---|
| 1 | dispositivo | sube su IRQ |
| 2 | 8259 | si esa IRQ no está enmascarada y no hay otra de mayor prioridad en curso o pendiente, sube **INTR** |
| 3 | 8086 | termina la instrucción en curso |
| 4 | 8086 | si **IF = 1**, acepta y responde **INTA** (si IF = 0, el pedido espera) |
| 5 | 8259 | pone el **número n** en el bus de datos |
| 6 | 8086 | `PUSHF` (salva FLAGS) |
| 7 | 8086 | pone **IF = 0** y **TF = 0** |
| 8 | 8086 | `PUSH CS`, `PUSH IP` (IP de la instrucción que iba a seguir) |
| 9 | 8086 | `IP = Mem[4n]`, `CS = Mem[4n + 2]` (lee el vector) |
| 10 | rutina | salva lo que usa, atiende, restaura y ejecuta `IRET` |
| 11 | 8086 | `IRET`: `POP IP`, `POP CS`, `POPF` → vuelve al programa con las banderas de antes (IF = 1 otra vez) |

: Una interrupción de hardware hace lo mismo que `INT n` con el n que dio el 8259.

Stack al entrar a la rutina (6 bytes):

| Dirección | Contenido |
|---|---|
| `SS:SP` | IP de retorno |
| `SS:SP + 2` | CS de retorno |
| `SS:SP + 4` | FLAGS del programa interrumpido (con IF = 1) |

: Por eso la rutina termina con `IRET` y no con `RET`: `RET` (far) desapilaría IP y CS pero dejaría FLAGS en el stack.

::: clave
**¿Quién vuelve a habilitar las interrupciones?** Nadie lo hace "a mano": `IRET` restaura FLAGS, que se había guardado con IF = 1. Dentro de la rutina, IF = 0 salvo que la rutina haga `STI` [N8086-3, "¿Quién habilita interrupciones?"].
:::

## Contexto: por qué salvar registros

La interrupción puede caer **entre dos instrucciones cualesquiera** del programa. Si la rutina cambia un registro y no lo restaura, el programa interrumpido sigue con un valor que nunca puso:

```asm
; programa interrumpido
    MOV  AX, [precio]          ; AX = precio
                               ; <-- llega la interrupción acá
    ADD  AX, [iva]             ; usa un AX que ya no es el suyo
```

```asm
; rutina que NO salva AX ni DX
    MOV  DX, ESTADO
    IN   AL, DX                ; pisa AL (y por lo tanto AX)
    IRET                       ; vuelve con AX y DX cambiados
```

El 8086 salva **solo FLAGS, CS e IP**; todo lo demás lo salva la rutina con `PUSH` al entrar y `POP` (en orden inverso) antes de `IRET` [N16, §16.9.1; N8086-3]. Eso incluye registros que "solo se usan para un `OUT`", como `AX` y `DX`.

## Vector de interrupciones

- Ocupa las direcciones físicas **0x00000 a 0x003FF** (0 a 1023): **256 entradas de 4 bytes** [N8086-3].
- La entrada `n` está en la dirección **4·n**: primero el **desplazamiento** (va a IP) y después el **segmento** (va a CS). Como es *little endian*, cada uno con su byte bajo primero.

| n | IP (desplazamiento) en | CS (segmento) en |
|---:|---:|---:|
| 0 (división) | 0x000 | 0x002 |
| 8 | 4·8 = 32 = 0x020 | 34 = 0x022 |
| 40 | 4·40 = 160 = 0x0A0 | 162 = 0x0A2 |
| n | 4·n | 4·n + 2 |

: Cálculo de la entrada. Los números 8 y 40 son los del examen de febrero de 2026.

### Partir una dirección física en segmento y desplazamiento

Si la letra da la dirección **física** de la rutina, hay que escribir en el vector un par `CS:IP` que dé esa dirección. **Hay muchos pares posibles** (§[Memoria segmentada](#memoria-segmentada)). Dos elecciones cómodas:

| Elección | Cómo | Ejemplo con 0x41024 |
|---|---|---|
| desplazamiento mínimo | CS = los 4 primeros dígitos, IP = el último | CS = 0x4102, IP = 0x0004 |
| segmento "redondo" | CS = 0x4000, IP = 0x41024 − 0x40000 | CS = 0x4000, IP = 0x1024 |
| cualquier otra | elegir IP ≤ 0xFFFF que termine en la misma cifra que la dirección; CS = (dirección − IP) / 16 | CS = 0x3200, IP = 0xF024 |

: La dirección 0x41024 es la del Práctico 10, ejercicio 1 B [P10].

En memoria quedaría, por ejemplo para n = 8 y CS:IP = 0x4102:0x0004:

| Dirección | 0x20 | 0x21 | 0x22 | 0x23 |
|---|---|---|---|---|
| Byte | 04 | 00 | 02 | 41 |
| Qué es | IP bajo | IP alto | CS bajo | CS alto |

## Instalar una rutina

```asm
    CLI                          ; 1. nadie interrumpe la instalación
    XOR  AX, AX                  ;    AX = 0
    MOV  ES, AX                  ;    ES = 0: segmento del vector
    MOV  WORD PTR ES:[4*N], OFFSET rutina
                                 ; 2. desplazamiento (IP) en 4·N
    MOV  WORD PTR ES:[4*N+2], SEGMENT rutina
                                 ;    segmento (CS) en 4·N + 2
    STI                          ; 3. recién ahora se habilita
```

Es la forma de las soluciones oficiales y de la presentación del Práctico 10 [E2602; PP10]. `OFFSET` y `SEGMENT` son operadores del ensamblador del curso [N8086-3].

::: clave
**Por qué el orden es `CLI` → escribir → `STI`.** El vector se escribe en **dos** instrucciones. Si la interrupción N llega cuando ya se escribió el desplazamiento nuevo pero todavía está el segmento viejo, la CPU salta a una dirección mezclada (basura). Con IF = 0 el pedido espera; con `STI` se atiende ya con la entrada completa. Las Notas lo dicen así: "las rutinas y los punteros deben instalarse antes de habilitar las interrupciones" [N8086-3].
:::

## Variables de las rutinas: `CS:[…]`

::: docente
**Por qué `CS:[variable]`.** Cuando empieza la rutina, lo único que se sabe con certeza es **CS**, porque lo acaba de cargar el vector. DS pudo haberlo cambiado el programa interrumpido. Si se acuerda que las variables están en el mismo segmento que el código, se accede con el prefijo `CS:` (por ejemplo `INC BYTE PTR CS:[tics]`) y funciona aunque alguien haya cambiado DS. [OF-P10, 00:35:18–00:40:17; P10, pregunta e]
:::

## Habilitar, enmascarar, prioridades

| Mecanismo | Alcance | Cómo |
|---|---|---|
| **enmascaramiento** (global) | todas las interrupciones enmascarables | bit **IF**: `CLI`/`STI` en 8086, `disable()`/`enable()` en C |
| **deshabilitación** (selectiva) | un controlador | bit MASK_INT en su registro de CONTROL: `salida INT = bit INT de ESTADO AND MASK_INT` |
| **NMI** | — | no se puede enmascarar; para fallas de alimentación o error de paridad de memoria |

: [N16, §16.7; N8086-3].

- La CPU **pone IF = 0 al entrar** a la rutina; `IRET` restaura el valor anterior.
- Al **encender**, la CPU arranca con las interrupciones **enmascaradas** [N16, §16.7].
- Con pedidos simultáneos decide la **prioridad**. Si la rutina hace `STI`, solo se acepta un pedido de nivel igual o mayor al que se atiende; el 8259 lleva ese nivel en su registro ISR [N16, §16.8].

## Máquina dedicada o no dedicada

| | Máquina **no dedicada** | Máquina **dedicada** |
|---|---|---|
| Qué corre | muchos programas (por ejemplo, un sistema operativo) | solo tu programa |
| Interrupciones al instalar | **hay que deshabilitarlas** primero: no sabés cómo las dejó el sistema | ya arrancan deshabilitadas (igual hay que habilitarlas al final) |
| `main` | instala, inicializa, habilita y **termina** | instala, inicializa, habilita y queda en `while (1)` |
| Dónde va la lógica | **toda en las rutinas de interrupción** | en `main`, en las rutinas o repartida |
| Registros en las rutinas | salvar **todo** lo que se toque | se pueden acordar reglas para no salvar |
| Polling de un dispositivo sin interrupción | dentro de la rutina de un timer | en el `while (1)` de `main` o en un timer |

: Comparación [N16, §§16.9.1–16.9.2; OF-P9, 00:45:26–01:00:29].

::: docente
**Práctico 2020, OpenFING.** En una máquina no dedicada "antes de este código se ejecutó otra cosa", por ejemplo el sistema operativo: por eso hay que llamar a `disable()` antes de instalar. Y `main` no puede quedar en un bucle infinito, porque ocuparía el 100 % de la CPU: la lógica tiene que estar sí o sí en las interrupciones. [OF-P9, 00:45:26–00:50:25 y 00:55:29–01:00:29]
:::

## Ejemplo completo: el LED de las Notas

::: {.consigna etiqueta="Ejercicio · Notas 8086, parte 3 (2017)"}
Se desea controlar un LED conectado al bit menos significativo del byte de E/S de solo escritura `ES_LED`, de modo que permanezca por siempre un segundo prendido y otro segundo apagado. El procesador no está dedicado a esta aplicación. La interrupción de TIMER es la 08h (elemento de índice 8 dentro del vector de interrupciones), y se ejecuta 18 veces por segundo.
:::

Análisis: el puerto es de **solo escritura**, así que se guarda una copia del valor en `led`. Un segundo son **18 tics**. Como la máquina no es dedicada, toda la lógica va en la rutina y `main` termina.

::: {.solucion etiqueta="Solución propia en C"}
```c
char tics = 0;                      // tics desde el último cambio (0..17)
char led  = 0;                      // copia de ES_LED: el puerto no se puede leer

void interrupt timer() {            // se ejecuta 18 veces por segundo
    tics++;
    if (tics == 18) {               // pasó un segundo
        tics = 0;
        led = led ^ 1;              // invierto el bit 0
        out(ES_LED, led);
    }
}

void main() {
    disable();                      // no dedicada: no sé cómo están las interrupciones
    // instalar timer() en la entrada 8 del vector
    led = 0;
    out(ES_LED, led);               // empieza apagado
    enable();
}                                   // termina: la lógica está en la rutina
```
:::

::: {.solucion etiqueta="Solución propia en 8086 (verificada en el emulador: tras 18 tics escribe 1, tras 36 escribe 0)"}
```asm
tics    db 0                                ; char tics
led     db 0                                ; char led

main    PROC
    CLI                                 ; disable()
    XOR  AX, AX
    MOV  ES, AX                         ; ES = 0: segmento del vector
    MOV  WORD PTR ES:[32], OFFSET timer ; 4·8 = 32: desplazamiento
    MOV  WORD PTR ES:[34], SEGMENT timer; 4·8 + 2 = 34: segmento
    MOV  BYTE PTR CS:[led], 0           ; led = 0
    MOV  DX, ES_LED
    MOV  AL, 0
    OUT  DX, AL                         ; out(ES_LED, 0)
    STI                                 ; enable()
    RET                                 ; no dedicada: termina
main    ENDP

timer   PROC FAR
    PUSH AX                             ; salvo lo que uso
    PUSH DX
    INC  BYTE PTR CS:[tics]             ; tics++
    CMP  BYTE PTR CS:[tics], 18
    JNE  fin                            ; todavía no pasó un segundo
    MOV  BYTE PTR CS:[tics], 0          ; tics = 0
    XOR  BYTE PTR CS:[led], 1           ; led ^= 1
    MOV  AL, CS:[led]
    MOV  DX, ES_LED
    OUT  DX, AL                         ; out(ES_LED, led)
fin:    POP  DX                             ; orden inverso
    POP  AX
    IRET                                ; restaura IP, CS y FLAGS
timer   ENDP
```
:::

Consumo de stack de cada interrupción del timer: 6 bytes (FLAGS, CS, IP) + 4 bytes (AX, DX) = **10 bytes** (medido en el emulador).

## Errores frecuentes

::: ojo
- Terminar la rutina con `RET` en lugar de `IRET`.
- Usar registros sin salvarlos (también `AX` y `DX` "solo para un `OUT`").
- Acceder a variables con `DS` en lugar de `CS`.
- Escribir la entrada en `ES:[n]` en lugar de `ES:[4·n]`, o invertir desplazamiento y segmento.
- Instalar con las interrupciones habilitadas.
- En `IN`/`OUT`, olvidar que la dirección va en `DX` y el dato en `AL` (byte) o `AX` (palabra).
- Leer dos veces un puerto que "se borra al leerlo": se lee una vez y se guarda en una variable.
- Leer un puerto de solo escritura para saber qué tiene: hay que llevar una copia en una variable.
:::


# El C de los problemas

En el curso el C aparece en tres lugares: las **rutinas de interrupción** (problema de E/S), el **programa que carga una ROM** y el **C que después se compila a 8086**. Los tres usan lo mismo: tipos chicos, máscaras y corrimientos.

## Tipos y operadores

| Tipo | Bits | Rango sin signo | Rango con signo |
|---|---:|---|---|
| `char` / `unsigned char` | 8 | 0 … 255 | −128 … 127 |
| `short` / `unsigned short` | 16 | 0 … 65 535 | −32 768 … 32 767 |
| `long` / `unsigned long` | 32 (como mínimo) | 0 … 4 294 967 295 | −2³¹ … 2³¹ − 1 |
| `long long` / `uint64_t` | 64 | 0 … 2⁶⁴ − 1 | — |

: Tamaños que se usan en los problemas del curso (`char` 1 byte y `short` 2 bytes).

| Operador | Nombre | Ejemplo (8 bits) |
|---|---|---|
| `a & b` | AND bit a bit | `0xB6 & 0x0F` = `0x06` |
| `a \| b` | OR bit a bit | `0x30 \| 0x81` = `0xB1` |
| `a ^ b` | XOR bit a bit | `0x5A ^ 0xFF` = `0xA5` |
| `~a` | NOT bit a bit | `~0x5A` = `0xA5` (en 8 bits) |
| `a << k` | corrimiento a la izquierda (× 2^k) | `0x03 << 3` = `0x18` |
| `a >> k` | corrimiento a la derecha (÷ 2^k) | `0x96 >> 1` = `0x4B` si es `unsigned` |
| `&&`, `\|\|`, `!` | lógicos (dan 0 o 1) | **no** confundir con `&`, `\|`, `~` |

: Operadores de bits. Son los mismos que `AND`, `OR`, `XOR`, `NOT`, `SHL` y `SHR` del 8086.

## Máscaras y corrimientos

Una **máscara** es un número con unos en los bits que te interesan. Con eso se hace todo:

| Quiero… | En C | Ejemplo con `x = 0xB6` (1011 0110) |
|---|---|---|
| saber si el bit `k` está en 1 | `(x & (1 << k)) != 0` | bit 7: `0xB6 & 0x80` = `0x80` → sí |
| prender el bit `k` | `x = x \| (1 << k);` | bit 0: `0xB7` |
| apagar el bit `k` | `x = x & ~(1 << k);` | bit 2: `0xB2` |
| invertir el bit `k` | `x = x ^ (1 << k);` | bit 0: `0xB7` |
| quedarme con los `n` bits bajos | `x & ((1 << n) − 1)` | n = 4: `0x06` |
| leer el campo de los bits `[hi:lo]` | `(x >> lo) & ((1 << (hi − lo + 1)) − 1)` | bits [7:4]: `(0xB6 >> 4) & 0xF` = `0xB` |
| escribir `v` en el campo `[hi:lo]` | `x = (x & ~(M << lo)) \| ((v & M) << lo);` con `M = (1 << ancho) − 1` | bits [3:0] ← 9: `0xB9` |
| prender los bits de una máscara `m` | `x \| m` | `m = 0x41`: `0xF7` |
| apagar los bits de una máscara `m` | `x & ~m` | `m = 0x86`: `0x30` |
| juntar dos bytes en un `short` | `(alto << 8) \| bajo` | `(0x12 << 8) \| 0x34` = `0x1234` |

: Recetas de máscaras.

::: clave
**Leer un campo = correr y enmascarar. Escribir un campo = limpiar y hacer OR.** El orden importa: primero `>>` y después `&` con una máscara chica, o primero `&` con la máscara en su lugar y después `>>`. Las dos dan lo mismo: `(x >> 4) & 0xF` = `(x & 0xF0) >> 4`.
:::

### Una dirección de ROM vista como campos

Cuando una ROM recibe varios datos, la dirección `i` es la **concatenación** de esos datos. Para cargarla, el programa recorre todos los `i` y **separa los campos con máscaras**. Ejemplo propio: dirección de 9 bits con dos números de 4 bits y un bit de operación.

| Bits de `i` | 8 | 7 6 5 4 | 3 2 1 0 |
|---|---|---|---|
| Campo | `op` | `b` | `a` |
| Se lee con | `(i >> 8) & 1` | `(i >> 4) & 0xF` | `i & 0xF` |

: La ROM tiene 2⁹ = 512 palabras. El campo más significativo es el que está más a la izquierda.

```c
unsigned char a  = i & 0xF;            // bits 3..0
unsigned char b  = (i >> 4) & 0xF;     // bits 7..4
unsigned char op = (i >> 8) & 1;       // bit 8: también se puede preguntar (i & (1 << 8)) != 0
```

### Trampas de C que aparecen en los exámenes

::: ojo
- **`1 << 32` no da 2³²**: `1` es un `int` (32 bits en una PC actual), y correrlo 32 lugares no está definido; `1 << 31` ya da un número negativo. Para tamaños grandes: `1UL << 32` o `(uint64_t)1 << 32`. El contador del bucle también tiene que ser lo bastante ancho.
- **`~` sobre un `char` o `short`** trabaja en `int`: `~0x5A` es `0xFFFFFFA5`. Al guardarlo en un `unsigned char` queda `0xA5`, pero si lo comparás o lo escribís en una ROM de 14 bits, **enmascarás** el resultado (`& 0x3FFF`).
- **`>>` de un número con signo negativo** depende del compilador (normalmente copia el signo, como `SAR`). Para campos de bits, usá variables `unsigned`.
- **`-num` y restas** en complemento a 2 dan números negativos: enmascarás al ancho de la salida.
- **`&` no es `&&`**: `if (estado & 0x80)` pregunta por un bit; `if (estado && 0x80)` es "estado distinto de 0".
- **Precedencia:** `x & 0x80 == 0` se lee `x & (0x80 == 0)`. Poné paréntesis: `(x & 0x80) == 0`.
:::

## C para interrupciones

### Lo que se supone disponible

En las soluciones oficiales del curso se usan estas funciones y convenciones:

| En C | Qué hace | En 8086 |
|---|---|---|
| `void interrupt nombre()` | declara una rutina de interrupción | `PROC FAR` … `IRET` |
| `in(PUERTO)` | lee un puerto de E/S | `MOV DX, PUERTO` · `IN AL, DX` |
| `out(PUERTO, valor)` | escribe un puerto de E/S | `MOV DX, PUERTO` · `MOV AL, valor` · `OUT DX, AL` |
| `disable()` / `enable()` | enmascara / habilita las interrupciones | `CLI` / `STI` |
| `// instalar interrupciones` | se escribe como comentario en C | escribir el vector (§[Instalar una rutina](#instalar-una-rutina)) |
| `#define NOMBRE valor` | constantes: puertos, estados, bits | `NOMBRE EQU valor` |

: Convenciones del C de E/S [soluciones oficiales E2507, E2512, E2602, E2607].

### Plantilla

```c
#define ESPERANDO 0                    // estados de la máquina de estados
#define RECIBIENDO 1

char estado = ESPERANDO;               // variables globales: el estado del sistema
short tics = 0;                        // contador de tics del timer
char copiaSalida = 0;                  // copia de un puerto de solo escritura

void main() {
    disable();                         // no dedicada: no sé cómo están
    // instalar interrupciones
    out(SALIDA, 0);                    // salidas en un estado conocido
    copiaSalida = 0;
    enable();
    // dedicada: while (1) { … }       // no dedicada: termina acá
}

void interrupt timer() {               // llega con frecuencia fija
    if (tics < LIMITE) tics++;         // saturar: que no dé la vuelta
    if (estado == RECIBIENDO && tics == LIMITE) {
        estado = ESPERANDO;            // venció el plazo
    }
}

void interrupt dato() {                // el dispositivo avisa que hay un dato
    char d = in(ENTRADA);              // leer UNA vez: el puerto se borra al leer
    if ((d & 0x80) != 0) { … }         // preguntar por bits con máscaras
    tics = 0;                          // el plazo se mide desde este evento
}
```

### Método

::: metodo
1. **Inventario de E/S.** Una tabla con cada puerto (lectura o escritura, tamaño, significado de cada bit, si se borra al leerlo) y otra con cada interrupción (cuándo ocurre, número si hay que compilar).
2. **¿Dedicada o no?** Si la letra no lo dice, poné la lógica en las rutinas: sirve en los dos casos.
3. **Máquina de estados.** Estados (`#define`) y, para cada interrupción, qué hace en cada estado.
4. **Tiempo en tics.** tics = plazo × frecuencia: 1 s a 18 Hz son 18; 20 ms a 1 kHz son 20; 5 min a 1 Hz son 300. El contador se reinicia en el evento desde el que se mide.
5. **Variables globales** con el tipo más chico que alcance; saturar los contadores que pueden crecer sin límite.
6. **`main`**: `disable()`, instalar, inicializar salidas, `enable()`; `while (1)` solo si es dedicada.
7. **Rutinas**: leer cada puerto una sola vez; máscaras para los bits; `out` para las salidas.
8. **Repasar contra la letra** frase por frase, con los casos borde (evento en un estado inesperado, contador justo en el límite, valor 0).
:::

## C que se compila al 8086

Si después hay que pasar el C a ensamblador, conviene escribirlo "cerca" de la máquina:

- Tipos de 8 y 16 bits (`char`, `short`), para que cada variable entre en un registro.
- Índices de arreglo que crecen de a uno; en ensamblador se multiplican por el tamaño del elemento (`SHL SI, 1` para `short`).
- Condiciones simples (`a < b`, `a == 0`): cada una es un `CMP` y un salto. El tipo decide si el salto es con signo (`JL`, `JG`) o sin signo (`JB`, `JA`).
- `for` y `while` con el patrón "evaluar, salir con la condición contraria, cuerpo, volver".
- Funciones con los parámetros por stack y el resultado en `AX`, documentando qué registros preservan.

Las traducciones una por una están en la tabla §[Del C al 8086](#del-c-al-8086-resumen-de-traducciones).

## C para ROM

El programa de carga tiene siempre la misma forma: **recorrer todas las direcciones, separar los campos, calcular, guardar**. Está desarrollado con dos problemas de examen en §[Cargar una ROM en C](#cargar-una-rom-en-c).

```c
for (unsigned long i = 0; i < CANT_PALABRAS; i++) {   // 1. todas las direcciones
    unsigned short x  = i & MASCARA_X;                // 2. separar los campos
    unsigned char  op = (i >> BIT_OP) & 1;
    unsigned short r  = op ? f(x) : g(x);             // 3. calcular
    ROM[i] = r & MASCARA_SALIDA;                      // 4. guardar con el ancho de la salida
}
```


# Memorias ROM

## Bloques combinatorios de las Notas

La Nota 05 (§5.7) presenta "bloques constructivos": circuitos combinatorios que se usan como piezas de diseños más grandes y que existen como circuitos integrados. Son las piezas con las que se arman los bancos de ROM.

### Decodificador

**N entradas, 2^N salidas.** Todas las salidas están en 0 salvo la que corresponde al número binario de la entrada [N05, §5.7.1].

![Decodificador de 3 a 8. A es el bit más significativo.](figuras/decodificador.svg)

| A | B | C | Y7 | Y6 | Y5 | Y4 | Y3 | Y2 | Y1 | Y0 |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **1** |
| 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | **1** | 0 |
| 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | **1** | 0 | 0 |
| 0 | 1 | 1 | 0 | 0 | 0 | 0 | **1** | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 | 0 | 0 | **1** | 0 | 0 | 0 | 0 |
| 1 | 0 | 1 | 0 | 0 | **1** | 0 | 0 | 0 | 0 | 0 |
| 1 | 1 | 0 | 0 | **1** | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 1 | 1 | **1** | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

: Tabla de verdad del decodificador 3→8 [N05].

- Por dentro: una **AND por salida**, cada una con las entradas o sus negaciones (`Y5 = A·B'·C`).
- En la práctica viene con **lógica negativa** (todas en 1 salvo la elegida) y con entradas de habilitación, funcionando como demultiplexor [N05].
- **Para qué sirve en memorias:** elegir **cuál** de varios chips se activa a partir de los bits altos de la dirección (va a sus `CS` u `OE`).

### Multiplexor

**N entradas de control + 2^N entradas de datos, 1 salida.** La salida `Y` toma el valor de la entrada `D` cuyo índice es el número formado por las entradas de control [N05, §5.7.2].

![Multiplexor de 8 a 1. A, B y C son las entradas de control.](figuras/multiplexor.svg)

| A | B | C | Y |
|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | D0 |
| 0 | 0 | 1 | D1 |
| 0 | 1 | 0 | D2 |
| … | … | … | … |
| 1 | 1 | 1 | D7 |

: Tabla resumida del multiplexor 8→1 [N05].

- El nombre viene de **TDM** (*Time Division Multiplexing*): variando el control en el tiempo, varios subcanales comparten un canal [N05].
- **Implementa cualquier función** de N variables: se ponen las variables en el control y en cada `Di` el valor (0 o 1) de la función para esa combinación. Las Notas lo muestran con la función **Mayoría(a, b, c)**: `D0 = D1 = D2 = D4 = 0` y `D3 = D5 = D6 = D7 = 1` [N05].
- El circuito integrado 74251 tiene además salida triestado (entrada `G`) y salida negada `W` [N05].

El multiplexor más usado en los bancos de ROM es el de **2 a 1**:

![Multiplexor 2→1 con compuertas: si S = 0 pasa D0, si S = 1 pasa D1.](figuras/mux2_compuertas.svg)

Un **4MUX2x1** (cuádruple multiplexor de 2 a 1) son **cuatro** multiplexores 2→1 independientes **con la misma línea de selección** [N06, §6.6.2]. Para elegir entre dos datos de 8 bits hacen falta 8 multiplexores 2→1 (dos 4MUX2x1).

### Demultiplexor

Lo inverso del multiplexor: **1 entrada de datos `G`, N de control, 2^N salidas.** La salida elegida copia `G`; las demás valen 0 [N05, §5.7.3].

![Demultiplexor de 1 a 8.](figuras/demultiplexor.svg)

| A | B | C | Y7 | … | Y1 | Y0 |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 | … | 0 | **G** |
| 0 | 0 | 1 | 0 | … | **G** | 0 |
| … | … | … | … | … | … | … |
| 1 | 1 | 1 | **G** | … | 0 | 0 |

: Tabla del demultiplexor: es la del decodificador con `G` en lugar de 1 [N05].

- Con `G = 1`, un demultiplexor **es** un decodificador. Por eso no se fabrican decodificadores "puros": por ejemplo el **74138** es un demultiplexor con salidas negadas y dos entradas de habilitación negadas más (en AND con la directa) [N05].

### Buffer triestado

Una salida triestado tiene **tres** estados: 0, 1 y **Z** (alta impedancia: como si estuviera desconectada). Una entrada de control **OE** (*Output Enable*) decide [N06, §6.8]:

![Buffer triestado directo e inversor.](figuras/triestado.svg)

| OE | E | S (directo) | S (inversor) |
|:-:|:-:|:-:|:-:|
| 0 | x | **Z** | **Z** |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 0 |

: Con OE = 0 la salida "se suelta" del cable.

**Para qué sirve:** unir salidas en un mismo cable (OR "cableado") sin cortocircuito, siempre que **a lo sumo una** tenga OE = 1. Unir dos salidas comunes (0 y 1 a la vez) es un cortocircuito que puede dañarlas [N06, §6.8].

### Sumador completo

Suma dos bits `a` y `b` más el acarreo de entrada `cin`; da la suma `S` y el acarreo `cout` [N05, §5.7.4]:

```text
S    = a ⊕ b ⊕ cin
cout = a·b + (a ⊕ b)·cin           (equivale a a·b + a·cin + b·cin: la función Mayoría)
```

Conectando **n** sumadores en cascada (el `cout` de uno al `cin` del siguiente) se suma en n bits. La versión con XOR tiene menos compuertas pero un nivel más, y eso aumenta el **tiempo de propagación** [N05, §§5.7.4–5.8].

## La ROM

### Qué es

Una ROM (*Read Only Memory*) es un **circuito combinatorio** con **m entradas** (dirección `A0 … Am−1`) y **n salidas** (datos `D0 … Dn−1`) [N06, §§6.1–6.2].

![Símbolo de una ROM de 2ᵐ palabras de n bits.](figuras/rom_simbolo.svg)

- Su tabla de verdad tiene **2^m filas**. Mirada de otra forma, es un **arreglo de 2^m palabras de n bits**: la dirección es el índice y la salida es el contenido.
- El contenido es **fijo**: por eso es de solo lectura.
- Con una ROM se implementa **cualquier función** de m variables y n salidas: basta con grabar en cada posición el valor de la función en ese punto [N06, §6.2].

![Circuito interno: un decodificador elige la palabra y cada salida junta las palabras que tienen un 1 en esa columna.](figuras/rom_interno.svg)

Por dentro, el fabricante fija cada bit `Dij` conectando la entrada de la compuerta a tierra (0) o a Vcc (1) [N06, §6.3].

### Variantes

| Tipo | Se graba | Se borra | Uso típico (según la Nota) |
|---|---|---|---|
| **ROM** | en la fábrica | no | circuito combinatorio, programas que no cambian |
| **PROM** (*Programmable*) | una vez, con un programador: se **queman fusibles** | no | — |
| **EPROM** (*Erasable*) | con un programador | con **luz ultravioleta** por una ventana, fuera del sistema | programas permanentes; hasta ~8 Mbit, palabras de 8 bits |
| **EEPROM** (*Electrically Erasable*) | eléctricamente | eléctricamente, **sin sacarla** del sistema, bit a bit o por palabra | datos de configuración; hasta ~128 Kbit |
| **Flash** | eléctricamente | eléctricamente y **rápido** | almacenamiento masivo (memorias USB); palabras de 8 o 16 bits |

: Variantes tecnológicas [N06, §6.4].

## Dimensionar una ROM

Una ROM se describe por su **capacidad** (en bits) y su **organización** (palabras × bits por palabra) [N06, §6.5]: por ejemplo, 8 Kbit pueden ser 1K × 8, 4K × 2 u 8K × 1.

::: metodo
1. **Entradas (m).** Sumá los bits de **todo** lo que la ROM recibe: cada operando, más los bits que eligen la operación o la representación. Con k operaciones hacen falta ⌈log₂ k⌉ bits.
2. **Salidas (n).** Los bits que necesita el resultado. Calculá el **rango** del resultado: por ejemplo, la suma de dos números de 8 bits va de 0 a 510 y necesita 9 bits; una cuenta de 0 a 16 necesita 5 bits.
3. **Palabras** = 2^m.
4. **Organización** = 2^m × n.
5. **Capacidad** = 2^m × n bits; en bytes, dividir entre 8.
6. Expresar con prefijos binarios: K = 2¹⁰, M = 2²⁰, G = 2³⁰.
:::

**Ejemplo (examen 23/07/2025, Problema 1).** Una ROM recibe un número de 14 bits y cuál de 4 representaciones usa (valor absoluto y signo, complemento a 1, complemento a 2, desplazamiento) y devuelve el opuesto.

```text
entradas : 2 bits de representación + 14 bits del número = 16      → 2¹⁶ = 64K palabras
salidas  : 14 bits (el opuesto)
organización : 64K × 14
capacidad    : 2¹⁶ × 14 bits = 896 Kbit = 112 KB
```

**Ejemplo (examen 15/12/2025, Problema 1).** Una ROM recibe dos tiras de 16 bits y devuelve su distancia de Hamming (cuántos bits difieren).

```text
entradas : 16 + 16 = 32                     → 2³² = 4G palabras
salidas  : la distancia va de 0 a 16 → 17 valores → 5 bits
organización : 4G × 5
capacidad    : 2³² × 5 bits = 20 Gbit = 2,5 GB
```

## Bancos de memoria

Cuando un solo chip no alcanza, se combinan varios en un **banco** [N06, §6.6]. Primero se cuenta cuántos hacen falta:

```text
cantidad de chips = capacidad pedida / capacidad de cada chip
```

y se confirma mirando la organización (cuántos en "ancho" y cuántos en "alto").

### Palabras más anchas (más bits de salida)

Cada chip aporta **una parte de los bits** de la salida. Las direcciones, `CS` y `OE` van **en paralelo** a todos [N06, §6.6.1].

![ROM 1K × 8 con dos ROM 1K × 4 (ejemplo de la Nota).](figuras/rom_ancho.svg)

### Más palabras (más bits de dirección)

Cada chip aporta **una parte del rango de direcciones**. Los bits bajos de la dirección van a todos; el bit (o los bits) más significativo **elige** qué chip se ve en la salida [N06, §6.6.2].

![ROM 2K × 8 con dos ROM 1K × 8 y multiplexores 2→1 manejados por A10 (ejemplo de la Nota).](figuras/rom_palabras_mux.svg)

| A10 | Direcciones | Chip que se ve |
|:-:|---|---|
| 0 | 0 … 1023 | el de arriba |
| 1 | 1024 … 2047 | el de abajo |

: Para 2^k chips en "alto" se usan k bits de selección y multiplexores de 2^k a 1 (o un decodificador sobre los `CS`/`OE`).

::: ojo
La Nota marca que esta ROM **no tiene la funcionalidad de OE** en la salida y por lo tanto está **incompleta**: los multiplexores siempre dan 0 o 1. Para que el banco se comporte como una ROM completa hay que agregar buffers triestado a la salida (ver más abajo) [N06, §§6.6.2 y 6.8.1].
:::

## Chip Select y Output Enable

### CS (Chip Select)

El `CS` mete **dentro del chip** las compuertas AND que en el banco anterior hacían de selector [N06, §6.7]:

| CS | Salidas |
|:-:|---|
| 1 | el contenido de la posición indicada por la dirección |
| 0 | **todas en 0**, sin importar la dirección ni el contenido (**modelo del curso**) |

: En ROMs modernas, CS = 0 lleva el chip a bajo consumo y las salidas se comportan como triestado; **para el curso se usa el modelo de salidas en 0** [N06, §6.7].

Con `CS`, el banco de más palabras se simplifica: `A10` va al `CS` de un chip y `A10'` al del otro; las salidas se juntan con **OR** (la que no está elegida da 0) [N06, §6.7.1].

![ROM 2K × 8 con CS: el chip no elegido da 0 y el OR deja pasar el elegido.](figuras/rom_palabras_cs.svg)

### OE (Output Enable)

Con salidas **triestado**, `OE = 0` deja las salidas en **Z** (alta impedancia) y `OE = 1` las conecta [N06, §6.8]. Así se pueden **unir directamente** las salidas de varios chips, sin OR, siempre que solo uno tenga `OE = 1` [N06, §6.8.1].

![ROM 2K × 8 con OE: las salidas se unen; el chip no elegido está en Z.](figuras/rom_palabras_oe.svg)

### CS frente a OE

| | `CS = 0` (con `OE = 1`) | `OE = 0` |
|---|---|---|
| Salidas | **0 lógico** (modelo del curso) | **Z**: alta impedancia, desconectadas |
| ¿Se pueden unir directo con otras salidas? | **no**: un 0 "pelea" con el 1 de otro chip; hace falta un **OR** | **sí**: es la idea del triestado |
| Para qué se usa | elegir el chip; ahorra las AND del selector | compartir un bus de datos entre varios chips |

: Diferencia entre CS y OE [N06, §§6.7–6.8].

**Agregar OE a un banco que no lo tiene.** Si la salida del banco sale de compuertas OR o de multiplexores, siempre vale 0 o 1, así que el banco no tiene OE. Se agrega un **buffer triestado** por bit a la salida, con el `OE` externo en su control [N06, §6.8.1]. La Nota deja como ejercicio ver por qué en ese diseño los `OE` de las ROM internas pueden ir directo a Vcc: la salida externa ya la controla el buffer.

## Reorganizar una ROM

A veces el problema da chips con una organización y pide otra. La clave es **conservar la capacidad** y cambiar cómo se reparten los bits entre dirección y datos.

### De palabras anchas a palabras angostas

Una ROM **1K × 16** tiene la misma capacidad que una **2K × 8** (16 Kbit). Para usarla como 2K × 8 se agrega **un bit de dirección** (`A10`) que elige **qué mitad** de la palabra de 16 bits sale, con **8 multiplexores 2→1**:

![ROM 1K × 16 usada como 2K × 8: A[9..0] elige la palabra y A10 elige el byte.](figuras/rom_reorg.svg)

| Dirección de la nueva ROM | A10 | A[9..0] | Sale |
|---|:-:|---|---|
| 0 … 1023 | 0 | la misma | byte bajo `D[7..0]` de la palabra |
| 1024 … 2047 | 1 | la misma | byte alto `D[15..8]` de la palabra |

: Una opción de reparto; también se puede usar `A0` como selector de byte (entonces las posiciones pares son los bytes bajos).

En general: de una ROM 2^m × (k·n) se obtiene una 2^(m + log₂k) × n agregando log₂ k bits de dirección y n multiplexores de k a 1.

::: ojo
Lo contrario (usar **una** ROM 2K × 8 como 1K × 16) **no** se puede con lógica combinatoria: harían falta dos palabras a la vez y la ROM entrega una por vez. Con **dos** ROM 2K × 8 sí: se ponen en paralelo (una aporta el byte bajo y la otra el alto) y se fija o se ignora un bit de dirección.
:::

### Ejemplo de examen: armar 64K × 14 con piezas distintas

**Examen 23/07/2025, Problema 1 a.** Con dos ROM 32K × 7, una 16K × 14 y una 8K × 28 hay que armar la 64K × 14 de la sección anterior. La solución oficial lo hace en tres pasos:

| Paso | Piezas | Resultado | Técnica |
|---:|---|---|---|
| 1 | dos 32K × 7 | 32K × 14 | más ancho: en paralelo, cada una aporta 7 bits |
| 2 | una 8K × 28 | 16K × 14 | reorganizar: un bit de dirección más elige la mitad de 14 bits (14 MUX 2→1) |
| 3 | 32K × 14 + 16K × 14 (paso 2) + 16K × 14 (dada) | 64K × 14 | más palabras: los bits altos eligen el chip |

: Capacidades: 2 × 32K × 7 + 16K × 14 + 8K × 28 = 448K + 224K + 224K = 896 Kbit, justo lo pedido. (La solución publicada escribe "64K x 64" en el paso 3; por las capacidades es 64K × 14.)

Una forma de conectar el paso 3, con chips de tamaños distintos: la de 32K cubre las direcciones con `A15 = 0`; las dos de 16K cubren `A15 = 1`, y entre ellas elige `A14`. Las direcciones internas son `A[14..0]` para la de 32K y `A[13..0]` para las de 16K.

## Cargar una ROM en C

El último ítem de un problema de ROM suele ser "escribir un programa en C que realice la carga de la ROM". Se modela la ROM como un **arreglo** con una posición por palabra.

::: metodo
1. **Declarar el arreglo** con un tipo que alcance para n bits de salida (`unsigned char` hasta 8, `unsigned short` hasta 16) y 2^m posiciones.
2. **Elegir el orden de los campos** en la dirección (cuál va en los bits altos). Escribilo como tabla: es parte de la respuesta.
3. **Recorrer todas las direcciones** `i = 0 … 2^m − 1` con una variable **lo bastante ancha** (para m = 32, `unsigned long long` o `uint64_t`).
4. **Separar los campos** de `i` con `>>` y `&` (§[Máscaras y corrimientos](#máscaras-y-corrimientos)).
5. **Calcular** el resultado; si hay un campo de operación, `if`/`switch` sobre él.
6. **Guardar** `ROM[i] = resultado & ((1 << n) − 1)`: enmascarar al ancho de la salida.
:::

### Ejemplo 1 · Opuesto en cuatro representaciones (examen 23/07/2025, Problema 1 b)

| Bits de `i` | 15 14 | 13 … 0 |
|---|---|---|
| Campo | `rep` (00 VA y signo, 01 C1, 10 C2, 11 desplazamiento) | `num` |

: Organización de la dirección según la solución oficial.

::: {.solucion etiqueta="Solución oficial, con tipos sin signo y una corrección en el caso 3 (verificada para las 4 × 2¹⁴ entradas)"}
```c
unsigned short ROM[1 << 16];                 // 64K palabras de 14 bits

void cargarRom() {
    unsigned short desp = 1 << 13;           // d = 2^13
    for (long i = 0; i < 65536; i++) {       // todas las direcciones
        unsigned short num = i & 0x3FFF;     // bits 13..0: el número
        unsigned char rep = i >> 14;         // bits 15..14: la representación
        switch (rep) {
        case 0:                              // valor absoluto y signo:
            ROM[i] = (num + 0x2000) & 0x3FFF;//   invertir el bit de signo (= num ^ 0x2000)
            break;
        case 1:                              // complemento a 1:
            ROM[i] = (~num) & 0x3FFF;        //   invertir todos los bits
            break;
        case 2:                              // complemento a 2:
            ROM[i] = (-num) & 0x3FFF;        //   opuesto y recortar a 14 bits
            break;
        case 3:                              // desplazamiento: num' = d − (num − d)
            ROM[i] = (desp - (num - desp)) & 0x3FFF;   // = 2d − num, recortado a 14 bits
            break;
        }
    }
}
```
:::

Corrección: la solución publicada no enmascara el caso 3; con `num = 0` da `0x4000`, que no entra en 14 bits. Con `& 0x3FFF` queda 0 (el opuesto de −8192 no es representable en 14 bits con desplazamiento 2¹³, igual que en complemento a 2).

### Ejemplo 2 · Distancia de Hamming (examen 15/12/2025, Problema 1 c)

| Bits de `i` | 31 … 16 | 15 … 0 |
|---|---|---|
| Campo | `num2` | `num1` |

::: {.solucion etiqueta="Solución oficial, con los tipos corregidos"}
```c
unsigned char ROM[1ULL << 32];               // 4G palabras de 5 bits (2^32 posiciones)

void cargaROM() {
    for (unsigned long long i = 0; i < (1ULL << 32); i++) {  // contador de más de 32 bits
        unsigned short num1 = i & 0xFFFF;    // tira de los bits 15..0
        unsigned short num2 = i >> 16;       // tira de los bits 31..16
        unsigned short dif = num1 ^ num2;    // 1 donde los bits difieren
        unsigned char cant = 0;
        for (char n = 0; n < 16; n++) {      // contar los unos de dif
            if (dif & (1 << n)) {
                cant++;
            }
        }
        ROM[i] = cant;                       // 0..16: entra en 5 bits
    }
}
```
:::

Corrección: la solución publicada escribe `long TAM_ROM = 1 << 32;`. Como `1` es `int`, `1 << 32` no da 2³² (es comportamiento no definido) y el bucle no recorre la ROM. Hay que usar `1ULL << 32` y un contador que llegue a 2³² (por ejemplo `unsigned long long`). Además, como `short` tiene signo, conviene `unsigned short` para `num1`, `num2` y el XOR.

### Ejemplo 3 · Un bit que elige la operación (propio, verificado)

ROM de 9 entradas: dos números de 4 bits y un bit que elige sumar o restar (módulo 16). Es el patrón de "un bit de la dirección selecciona la operación".

| Bits de `i` | 8 | 7 … 4 | 3 … 0 |
|---|---|---|---|
| Campo | `op` (1 suma, 0 resta) | `b` | `a` |

```c
unsigned char ROM[1 << 9];                   // 512 palabras de 4 bits

void cargar() {
    for (int i = 0; i < (1 << 9); i++) {
        unsigned char a  = i & 0xF;          // bits 3..0
        unsigned char b  = (i >> 4) & 0xF;   // bits 7..4
        unsigned char op = (i >> 8) & 1;     // bit 8: elige la operación
        if (op) {
            ROM[i] = (a + b) & 0xF;          // suma módulo 16
        } else {
            ROM[i] = (a - b) & 0xF;          // resta módulo 16
        }
    }
}
```

```text
i = 0x135 → op = 1, b = 3, a = 5 → 5 + 3 = 8
i = 0x035 → op = 0, b = 3, a = 5 → 5 − 3 = 2
i = 0x053 → op = 0, b = 5, a = 3 → 3 − 5 = −2 → 14 (módulo 16)
```

# Fuentes

| Sigla | Fuente | Ubicación en el repositorio |
|---|---|---|
| CART | Cartilla reducida Intel 8086/8088 del curso | `Material_Curso/Temario/11_Arquitectura_Intel_x86/cartillaIntel.pdf` |
| N8086-1 | Notas 8086, parte 1: ensamblador y memoria (2016) | `…/11_Arquitectura_Intel_x86/Notas_8086_Parte1_Ensamblador_y_Memoria_2016.pdf` |
| N8086-2 | Notas 8086, parte 2: funciones y datos (2016) | `…/Notas_8086_Parte2_Funciones_y_Datos_2016.pdf` |
| N8086-3 | Notas 8086, parte 3: interrupciones y DMA (2017) | `…/Notas_8086_Parte3_Interrupciones_y_DMA_2017.pdf` |
| N05 | Nota de Teórico 05, Circuitos combinatorios (2026, v5.1) | `Material_Curso/Temario/05_Circuitos_Combinatorios/` |
| N06 | Nota de Teórico 06, Memorias ROM (2026, v5) | `Material_Curso/Temario/06_Memorias/` |
| N16 | Nota de Teórico 16, Interrupciones (2026, v4.6) | `Material_Curso/Temario/12_Entrada_Salida_e_Interrupciones/Notas_16_Interrupciones_2026_v4.6.pdf` |
| P10, PP10 | Práctico 10 y su presentación (2026) | `Material_Curso/Temario/12_Entrada_Salida_e_Interrupciones/Practico10.pdf` y `Presentacion-practico10.pdf` |
| OF-P9, OF-P10 | OpenFING, Práctico 2020: Práctico 9 (ej. 1 y 7) y Práctico 10 (ej. 3), con marca de tiempo | `Material_Curso/OpenFING/Practico_2020/2020_practico_09_ej01_ej07.md` y `2020_practico_10_ej03.md` |
| E2507, E2512, E2602, E2607 | Exámenes y soluciones oficiales de 23/07/2025, 15/12/2025, 11/02/2026 y 23/07/2026 | `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/` |

: Fuentes.

**Verificación.** Los ejemplos de instrucciones, la función recursiva `suma` y la rutina del LED se ensamblaron con NASM (16 bits) y se ejecutaron en el emulador Unicorn; los valores de registros, banderas y consumo de stack que aparecen son los medidos. Los programas en C del capítulo 5 se compilaron con GCC y se probaron (el del opuesto, para las 65 536 entradas). Los scripts están en `Material_Estudio_Guias/8086_C_ROM/verificacion/`.

**Errores de soluciones oficiales señalados:** E2507 (caso 3 sin máscara; "64K x 64" por 64K × 14) y E2512 (`1 << 32` en `int`).


