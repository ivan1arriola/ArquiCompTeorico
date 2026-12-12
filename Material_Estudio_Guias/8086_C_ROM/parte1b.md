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
