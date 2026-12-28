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
