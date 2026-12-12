# Examen del 11/02/2026

## Problema 1: receptor de mensajes sincronizados por tiempo

::: consigna
**Problema 1** (examen 11/02/2026)

Se desea construir un receptor de mensajes sincronizados por tiempo. En este sistema, solo se aceptan mensajes donde cada byte se recibe en una cierta ventana de tiempo.

El mensaje se lee en el puerto de entrada/salida de solo lectura `MENSAJE_ENTRADA`. Cada vez que hay un nuevo byte disponible para ser leído, se dispara la interrupción `nuevoByte()`. El contenido del puerto es eliminado una vez leído.

Los mensajes están formados por tiras de 16 bytes. Una vez recibido el primero, cada byte debe llegar como máximo 20ms más tarde. Si se excede ese límite, el mensaje recibido hasta el momento debe ser descartado, incluyendo el byte que llegó tarde.

Una vez recibidos los 16 bytes del mensaje, estos se deben escribir en los puertos de entrada/salida de solo escritura de 1 byte que se encuentran en las direcciones desde `MENSAJE_SALIDA` hasta `MENSAJE_SALIDA + 15`.

Se dispone de un timer con frecuencia de 1KHz que interrumpe invocando la rutina `tiempo()`.

Se pide:
a) Implementar todas las rutinas necesarias para resolver el problema, sabiendo que la máquina no está dedicada a la tarea.
b) Compilar a 8086 todas las rutinas de la parte anterior, sabiendo que la interrupción del timer es la número 8 y la interrupción nuevoByte es la número 40.
:::

### Qué hay que saber

- **Receta B** (E/S con interrupciones) y **receta C** (8086).
- **Máquina no dedicada:** toda la lógica va en las rutinas; `main` instala y retorna.
- **Vector de interrupciones del 8086:** está en el segmento 0; la entrada n ocupa 4 bytes desde la dirección **4·n**: primero el desplazamiento (offset) y después el segmento de la rutina.
- **Rutina de interrupción en 8086:** se declara FAR, salva con `PUSH` todos los registros que toca, termina con `IRET` (que restaura IP, CS y FLAGS). Las variables globales se acceden con `CS:` porque, cuando ocurre la interrupción, DS puede tener cualquier valor.
- `IN AL, DX` y `OUT DX, AL`: la dirección del puerto va en DX y el dato en AL (byte).

### Paso a paso (parte a, en C)

**Paso 1. Inventario.** `MENSAJE_ENTRADA`: byte, lectura, se borra al leerlo. `MENSAJE_SALIDA … +15`: 16 bytes de escritura. Interrupciones: `nuevoByte` (40) y `tiempo` (8, a 1 kHz: **1 tic = 1 ms**).

**Paso 2. Qué hay que recordar.** Cuántos bytes del mensaje van (`bytesRecibidos`), los bytes (`mensaje[16]`) y cuántos ms pasaron desde el último byte (`tics`).

**Paso 3. El plazo.** 20 ms a 1 kHz son **20 tics**. El contador se reinicia con cada byte, porque cada byte se mide desde el anterior. Se **satura en 20**: más que eso no importa cuánto sea, y así no desborda si pasa mucho tiempo sin bytes.

**Paso 4. Qué hace `nuevoByte`.**
1. Leer el byte **siempre** (el puerto se borra al leerlo).
2. Si ya había bytes y pasaron 20 tics o más: llegó tarde, se descarta el mensaje **y ese byte** (`bytesRecibidos = 0`).
3. Si no: guardar el byte; si se completaron 16, escribirlos en los 16 puertos y volver a 0.
4. En los dos casos, `tics = 0`.

El primer byte de un mensaje siempre se acepta (no hay byte anterior contra el cual medir), por eso la condición pide `bytesRecibidos > 0`.

**Hipótesis para escribir en el examen.** Con un timer de 1 kHz no se puede medir exactamente 20 ms: si `tics` vale 20, pasaron entre 20 y 21 ms. Se considera tarde un byte con `tics >= 20`.

### Solución completa (parte a)

```c
char mensaje[16];                      // buffer del mensaje en curso
char bytesRecibidos = 0;               // cuántos bytes válidos van
short tics = 0;                        // ms desde el último byte (saturado en 20)

void main() {
    disable();                         // no interrumpir a medio instalar
    // instalar tiempo() en la entrada 8 y nuevoByte() en la 40
    enable();
}                                      // no dedicada: retorna

void interrupt tiempo() {
    tics++;                            // un tic = 1 ms
    if (tics > 20)
        tics = 20;                     // saturar: evita el desborde
}

void interrupt nuevoByte() {
    char byte = in(MENSAJE_ENTRADA);   // leer una sola vez: el puerto se borra
    if (bytesRecibidos > 0 && tics >= 20) {
        bytesRecibidos = 0;            // llegó tarde: descarto todo, incluido este byte
    } else {
        mensaje[bytesRecibidos] = byte;
        bytesRecibidos++;
        if (bytesRecibidos == 16) {    // mensaje completo
            bytesRecibidos = 0;
            for (short i = 0; i < 16; i++)
                out(MENSAJE_SALIDA + i, mensaje[i]);
        }
    }
    tics = 0;                          // el plazo se mide desde este byte
}
```

### Paso a paso (parte b, en 8086)

**Paso 5. Datos.** Cada variable global con `DB` (byte) o `DW` (palabra). Un arreglo de 16 bytes en 0 es `16 DUP(0)`.

**Paso 6. `main`: instalar en el vector.**

| Interrupción | Entrada | Desplazamiento en | Segmento en |
|---|---|---|---|
| `tiempo` | 8 | 0000:0020h = 32 | 0000:0022h = 34 |
| `nuevoByte` | 40 | 0000:00A0h = 160 | 0000:00A2h = 162 |

Con `CLI` antes y `STI` después, para que no llegue una interrupción con la entrada a medio escribir.

**Paso 7. `tiempo`.** No usa registros (opera directo sobre memoria), así que no hace falta salvar nada: las banderas las restaura `IRET`.

**Paso 8. `nuevoByte`.** Usa AX (el byte), DX (puertos) y BX (índice): `PUSH` de los tres al entrar y `POP` en orden inverso al salir. El `if` compuesto se traduce con dos saltos a la misma etiqueta `guardar`: si `bytesRecibidos == 0` se guarda; si no, se mira `tics`. El `for` de salida recorre BX de 0 a 15 y DX desde `MENSAJE_SALIDA`.

### Solución completa (parte b)

```asm
mensaje        DB 16 DUP(0)              ; char mensaje[16]
bytesRecibidos DB 0                      ; char bytesRecibidos = 0
tics           DW 0                      ; short tics = 0

main PROC
     CLI                                 ; disable(): no interrumpir a medio instalar
     XOR  BX, BX
     MOV  ES, BX                         ; ES = 0000h: segmento del vector
     MOV  WORD PTR ES:[32], OFFSET tiempo     ; entrada 8: 8*4 = 32 (desplazamiento)
     MOV  WORD PTR ES:[34], SEGMENT tiempo    ;            32+2 = 34 (segmento)
     MOV  WORD PTR ES:[160], OFFSET nuevoByte ; entrada 40: 40*4 = 160
     MOV  WORD PTR ES:[162], SEGMENT nuevoByte
     STI                                 ; enable()
     RET                                 ; no dedicada: vuelve al sistema
main ENDP

tiempo PROC FAR
     INC  WORD PTR CS:[tics]             ; tics++
     CMP  WORD PTR CS:[tics], 20
     JLE  finTiempo
     MOV  WORD PTR CS:[tics], 20         ; saturar en 20 para que no desborde
finTiempo:
     IRET
tiempo ENDP

nuevoByte PROC FAR
     PUSH AX                             ; salvar lo que se usa (no dedicada)
     PUSH BX
     PUSH DX
     MOV  DX, MENSAJE_ENTRADA
     IN   AL, DX                         ; byte = IN(MENSAJE_ENTRADA)
     CMP  BYTE PTR CS:[bytesRecibidos], 0
     JE   guardar                        ; primer byte del mensaje: se acepta
     CMP  WORD PTR CS:[tics], 20
     JL   guardar                        ; llegó a tiempo
     MOV  BYTE PTR CS:[bytesRecibidos], 0 ; tarde: se descarta todo
     JMP  finNuevoByte
guardar:
     XOR  BX, BX
     MOV  BL, CS:[bytesRecibidos]        ; BX = índice
     MOV  CS:[mensaje + BX], AL          ; mensaje[bytesRecibidos] = byte
     INC  BYTE PTR CS:[bytesRecibidos]
     CMP  BYTE PTR CS:[bytesRecibidos], 16
     JNE  finNuevoByte
     MOV  BYTE PTR CS:[bytesRecibidos], 0 ; mensaje completo: reiniciar
     XOR  BX, BX                         ; i = 0
     MOV  DX, MENSAJE_SALIDA
copiar:
     MOV  AL, CS:[mensaje + BX]
     OUT  DX, AL                         ; OUT(MENSAJE_SALIDA + i, mensaje[i])
     INC  DX
     INC  BX
     CMP  BX, 16
     JNE  copiar
finNuevoByte:
     MOV  WORD PTR CS:[tics], 0          ; el plazo se mide desde este byte
     POP  DX                             ; orden inverso a los PUSH
     POP  BX
     POP  AX
     IRET
nuevoByte ENDP
```

Se probó en el emulador: 100 secuencias al azar de bytes y pulsos del timer (con demoras de 0, 1, 5, 19, 20, 21 y 25 ms), comparando los 16 `OUT` con lo que hace el código C. Todas coinciden.

### Errores de la solución oficial

::: ojo
- `mensaje db 0 dup(16)` reserva **un** byte con valor 16; lo correcto es `16 DUP(0)`.
- `IN AL, DX,` tiene una coma de más; `interupt` está mal escrito en el C.
- Usa etiquetas `else` y `for`, que en varios ensambladores son palabras reservadas o confunden con C. Mejor nombres como `guardar` y `copiar`.
- La lógica es correcta: es la misma que la de arriba.
:::

### Para otros problemas

- El patrón "contador de tics que se reinicia con cada evento y se satura" resuelve casi todos los plazos ("si no llega nada en X ms…").
- Compilar una rutina de interrupción es siempre igual: `PUSH` de lo que se usa, variables con `CS:`, `POP` en orden inverso e `IRET`.
- Entrada del vector = **4 · número**; primero desplazamiento, después segmento.

## Problema 2: árbol binario con 0 o 2 hijos, en 8086

::: consigna
**Problema 2** (examen 11/02/2026)

Se consideran árboles binarios con la característica de que cada nodo tiene exactamente 0 o 2 hijos. Considere la siguiente estructura de datos para definir estos árboles:

```c
typedef struct {
    short num;
    nodo* der;
    nodo* izq;
} nodo;
```

Considere la siguiente función que verifica si un árbol binario (no nulo) cumple con la característica mencionada:

```c
// PRECONDICIÓN: arb != NULL
char cumpleDef(nodo* arb){
    if (arb->izq == NULL && arb->der == NULL)
        return true;
    if (arb->izq != NULL && arb->der != NULL)
        return cumpleDef(arb->izq) && cumpleDef(arb->der);
    return false;
}
```

Se pide:
a) Compilar la función cumpleDef en 8086, sabiendo que todos los punteros se representan como desplazamientos con respecto a ES. Los parámetros y resultado se pasan por stack. Un ejemplo de llamada a la función es la siguiente:

```
PUSH AX     ; arb
CALL cumpleDef
POP CX      ; resultado
```

b) Calcule el máximo consumo de stack de todos los posibles árboles que cumplen la definición con N nodos (N > 0).
:::

### Qué hay que saber

- **Receta C** (compilar con stack).
- El `&&` de C es **de corto circuito**: si `cumpleDef(izq)` da falso, `cumpleDef(der)` no se llama. El código 8086 tiene que respetarlo.
- En una función recursiva, cada llamado tiene su propio marco (su BP) y los registros que salva quedan apilados.

### Paso a paso (parte a)

**Paso 1. Mapa del struct.**

| Desplazamiento | Campo | Tamaño |
|---|---|---|
| +0 | `num` | 2 bytes (short) |
| +2 | `der` | 2 bytes (puntero) |
| +4 | `izq` | 2 bytes (puntero) |

Con BX = arb: `arb->der` es `ES:[BX+2]` y `arb->izq` es `ES:[BX+4]`.

**Paso 2. Marco.** El llamador hace `PUSH arb` y `CALL`. Después de `PUSH BP` y `MOV BP, SP`: [BP+2] es el IP de retorno y **[BP+4] es arb**. Ahí mismo se deja el resultado, y el llamador lo saca con `POP`.

**Paso 3. Registros.** BX guarda el nodo y **tiene que sobrevivir** al primer llamado recursivo, porque después se usa `ES:[BX+2]`. Como cada llamado hace `PUSH BX`…`POP BX`, al volver BX tiene el valor de antes. AX lleva el resultado (no se preserva, porque el resultado vuelve en AL por el stack).

**Paso 4. Los tres casos.**
1. Hoja (izq y der NULL): resultado 1. Un truco: `izq OR der` es 0 solo si los dos son 0.
2. Un solo hijo: resultado 0.
3. Dos hijos: llamar con izq; si dio 0, terminar con 0 (corto circuito); si no, llamar con der y devolver lo que dé.

### Solución completa (parte a)

```asm
cumpleDef:
     PUSH BP                     ; marco: BP apunta a la base de este llamado
     MOV  BP, SP                 ; [BP+2] = IP de retorno, [BP+4] = arb
     PUSH BX                     ; BX se usa para recorrer el nodo
     MOV  BX, [BP+4]             ; BX = arb (desplazamiento respecto de ES)
     MOV  AX, ES:[BX+4]          ; AX = arb->izq
     OR   AX, ES:[BX+2]          ; AX = izq | der (0 solo si los dos son NULL)
     JNZ  tieneHijos
     MOV  AL, 1                  ; hoja: return true
     JMP  fin
tieneHijos:
     CMP  WORD PTR ES:[BX+4], 0  ; izq == NULL ?
     JE   noCumple               ; un solo hijo -> false
     CMP  WORD PTR ES:[BX+2], 0  ; der == NULL ?
     JE   noCumple
     PUSH WORD PTR ES:[BX+4]     ; parámetro: arb->izq
     CALL cumpleDef
     POP  AX                     ; AL = cumpleDef(izq)
     CMP  AL, 0
     JE   fin                    ; corto circuito de &&: si izq falla, false
     PUSH WORD PTR ES:[BX+2]     ; parámetro: arb->der
     CALL cumpleDef
     POP  AX                     ; AL = cumpleDef(der) es el resultado
     JMP  fin
noCumple:
     MOV  AL, 0                  ; return false
fin:
     MOV  [BP+4], AX             ; el resultado reemplaza al parámetro
     POP  BX
     POP  BP
     RET                         ; el llamador hace POP del resultado
```

Se probó en el emulador con 300 árboles al azar (con nodos de un solo hijo en distintos niveles): el resultado coincide siempre con el de la función C, y SP y BX quedan como estaban.

### Paso a paso (parte b): consumo de stack

**Paso 5. Bytes por llamado.** Cada llamado apila: el parámetro (2 bytes, lo apila el llamador), el IP de retorno (2), BP (2) y BX (2). Total: **8 bytes**, tanto en una hoja como en un nodo interno.

**Paso 6. Cuántos llamados anidados como máximo.** Un árbol con 0 o 2 hijos por nodo tiene una cantidad **impar** de nodos: N = 2M + 1, con M nodos internos y M + 1 hojas. La profundidad de llamados es la **altura** del árbol (en niveles). La altura máxima se da con un árbol "peine": cada nodo interno tiene una hoja de un lado y el resto del árbol del otro. Ese árbol tiene M + 1 niveles.

```
        o            nivel 1
       / \
      o   h          nivel 2
     / \
    o   h            nivel 3
   / \
  h   h              nivel M+1   (con N = 2M+1 nodos)
```

En cada nivel hay como máximo un llamado activo a la vez (cuando se baja por un hijo, el llamado del padre sigue apilado; al terminar ese hijo se libera su marco antes de llamar al otro). Por eso el máximo es (M + 1) llamados anidados.

**Paso 7. Fórmula.** Consumo máximo = 8 · (M + 1) = 8 · ((N − 1)/2 + 1) = **4 · (N + 1) bytes**.

Comprobación en el emulador, midiendo el SP mínimo con árboles "peine":

| N | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 |
|---|---|---|---|---|---|---|---|---|
| Bytes medidos | 8 | 16 | 24 | 32 | 40 | 48 | 56 | 64 |
| 4 · (N + 1) | 8 | 16 | 24 | 32 | 40 | 48 | 56 | 64 |

### Sobre la solución oficial

La solución oficial es correcta: se ejecutó en el emulador con las mismas 300 pruebas y da los mismos resultados. Dos detalles de escritura: usa `FIN` y `fin` como si fueran la misma etiqueta (vale solo en ensambladores que no distinguen mayúsculas), y en `PUSH ES:[BX + 4]` conviene escribir `WORD PTR`.

### Para otros problemas

- Consumo de stack de una recursión = (bytes por llamado) × (profundidad máxima). Para la profundidad, buscar el caso de entrada que hace la recursión más **profunda**, no la que hace más llamados en total.
- Resultado por stack: escribirlo en `[BP+4]` antes de los `POP`.
- Respetar el corto circuito de `&&` y `||` con un salto al final apenas se conoce el resultado.

