# Conceptos del 8086 aplicados en el Lab 1 (MOAB)

Puente directo entre los temas teóricos del curso (**Tema 07: Microprocesador 8086** y **Tema 08: Entrada/Salida**) y líneas reales de [`Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm`](../Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm).

---

## 1. Registros de propósito general y su rol en MOAB

En 8086 los registros principales son de 16 bits (`AX, BX, CX, DX, SI, DI, BP, SP`). En `obligatorio.asm`, Iván los usó según su función idiomática:

| Registro | Rol arquitectónico 8086 | Uso concreto en `obligatorio.asm` |
|---|---|---|
| `AX` (`AL`/`AH`) | Acumulador; único destino/fuente válido de `IN`/`OUT` | Lee comandos/parámetros (`in ax, PUERTO_ENTRADA`), escribe salidas (`out PUERTO_SALIDA, ax`), acumula `calcularSuma*`, y recibe el índice de lugar libre (`ax` en `buscarLugarLibre`) o altura derecha. |
| `BX` | Registro base | Guarda la altura del subárbol izquierdo mientras se calcula la del derecho (`calcularAltura*Recursivo`), o el límite en bytes `2*N` / `6*N` (`imprimirMemoria*`), o el valor `num` (`buscarLugarLibre`). |
| `CX` | Contador de bucles | Contador de iteraciones en `reiniciarMemoria` (`dec cx; jnz`); también usado como registro temporal al leer `ES:[si]` o `ES:[di]`. |
| `DX` | Datos / resguardo | En todas las rutinas recursivas (`PROC`), resguarda temporalmente la **dirección de retorno (`IP`)** desapilada del tope de la pila (`pop dx` ... `push dx`). |
| `SI` | Índice fuente (*Source Index*) | Índice del nodo actual (en bytes desde `ES:0`) durante inserción estática, cálculo de altura e impresión recursiva del árbol. |
| `DI` | Índice destino (*Destination Index*) | Índice de recorrido en `reiniciarMemoria`, `calcularSuma*`, `imprimirMemoria*`, `buscarLugarLibre`, y cálculo temporal de hijos izquierdo/derecho. |
| `SP` | Puntero de pila (*Stack Pointer*) | Implícito en `PUSH`, `POP`, `CALL` y `RET`; apunta siempre al último dato apilado en el segmento `SS`. |

---

## 2. Registros de segmento y direccionamiento `ES:[...]`

En 8086 las direcciones físicas de 20 bits se forman como `Segmento × 16 + Desplazamiento`:

$$\text{Dirección física} = (\text{Registro de segmento} \ll 4) + \text{Offset}$$

- En `obligatorio.asm` línea 13: `#define ES 7000h` le indica a ArquiSim inicializar `ES = 7000h`, por lo que `ES:0000h` corresponde a la dirección física `0x70000`.
- **Por qué hace falta el prefijo `ES:`**: Por defecto, los accesos `[num]` o `[modo]` usan el segmento de datos `DS`, mientras que los accesos al árbol usan **anulación de segmento (`ES:`)** porque el árbol vive en un segmento distinto al de las variables globales:
  - `mov word ptr [num], ax` → accede a `DS:[offset num]` (línea 127).
  - `mov cx, ES:[si]` → accede a `ES:[SI]` (línea 147), usando **direccionamiento indirecto por registro**.
  - `mov ax, ES:[si + 2]` → **direccionamiento base/índice + desplazamiento inmediato** para acceder al campo `izq` del nodo dinámico de 6 bytes (línea 442).

---

## 3. Tamaño de operando (`byte ptr`, `word ptr`) y orden de bytes

- `modo db 0` define un byte en `.data`, mientras `num dw 0` define una palabra de 16 bits.
- En la línea 129: `cmp byte ptr [modo], 0` especifica explícitamente que se compara **1 byte** (necesario cuando el operando inmediato `0` no define tamaño respecto a una etiqueta de memoria).
- **Little-endian y detalle sutil en línea 117:** `cambiarModo` hace `mov [modo], ax` (escribe 2 bytes: `AL` en `[modo]` y `AH` en `[modo+1]`). Como `AX` es `0` o `1`, `AH=0`, por lo que sobreescribe el byte bajo de `num` (que está justo después en `num dw 0`) con `0`, algo inocuo porque `num` se sobrescribe antes de usarse, pero ilustra perfectamente por qué en 8086 respetar el ancho `db`/`dw` es crítico.

---

## 4. Saltos condicionales con signo vs. sin signo (`FLAGS`)

Las instrucciones `CMP op1, op2` calculan `op1 - op2` sin guardar el resultado, actualizando las banderas (`ZF`, `SF`, `OF`, `CF`):

| Comparación en `obligatorio.asm` | Tipo de dato | Salto usado | Banderas evaluadas |
|---|---|---|---|
| `cmp si, AREA_MEMORIA` (línea 144) | Dirección/índice en memoria (**sin signo**) | `jae` (*Jump if Above or Equal*) | `CF == 0` |
| `cmp AX, CX` (línea 151) | Números del ABB en **complemento a 2 (con signo)** | `je`, `jl`, `jge` | `ZF == 1`, `SF != OF`, `SF == OF` |
| `cmp ax, 0` (línea 617) | Parámetro `N` de `imprimirMemoria` (**con signo**) | `jl` (*Jump if Less*) | `SF != OF` |
| `dec cx` + `jnz` (líneas 65–66) | Contador de bucle | `jnz` (*Jump if Not Zero*) | `ZF == 0` |

**Ejemplo clave:** Si el árbol contiene `-5` (`0xFFFB`) y `5` (`0x0005`), usar `jb` (sin signo) diría erróneamente que `5 < 0xFFFB`. Usar `jl` (con signo) evalúa `SF != OF` y ubica correctamente `-5` a la izquierda de `5`.

---

## 5. Subrutinas (`CALL`/`RET`), pila (`PUSH`/`POP`) y recursividad

En 8086:
- `CALL etiqueta` decrementa `SP` en 2 y guarda la dirección de la instrucción siguiente (`IP`) en `SS:[SP]`, luego salta a `etiqueta`.
- `RET` extrae la palabra en `SS:[SP]` (incrementa `SP` en 2) y la carga en `IP`.

### Convención de pila usada en MOAB (`calcularAltura*Recursivo`)
En lugar de usar un marco clásico con `BP` (`push bp; mov bp, sp; [bp+4]...`), MOAB manipula directamente el tope de la pila:

1. **Llamador** (`líneas 284–290`):
   ```asm
   push ax   ; reserva espacio para valor de retorno (altura)
   push si   ; pasa parámetro de entrada (índice del nodo)
   call calcularAlturaEstaticoRecursivo
   pop si    ; recupera parámetro
   pop ax    ; recupera resultado devuelto por la función
   ```
2. **Prólogo del procedimiento** (`líneas 302–305`):
   ```asm
   pop dx    ; saca IP de retorno para poder leer los argumentos
   pop si    ; toma el parámetro de entrada
   pop ax    ; vacía el hueco de salida
   push dx   ; repone IP de retorno en el tope (necesario si retorna por caso base)
   ```
3. **Preservación de contexto en llamadas anidadas** (`líneas 355–365`, `de6ee28`):
   Antes de invocar la recursión al hijo derecho, la rutina ya calculó la altura izquierda en `BX` y mantiene el nodo actual en `SI`. Como la llamada hija modificará `BX` y `SI`, los resguarda explícitamente:
   ```asm
   push bx   ; preserva altura izquierda
   push si   ; preserva índice del nodo actual
   push ax   ; hueco para resultado derecho
   push ax   ; parámetro: índice del hijo derecho
   call calcularAlturaEstaticoRecursivo
   pop ax    ; descarta parámetro
   pop ax    ; recibe altura derecha en AX
   pop si    ; restaura índice del nodo actual
   pop bx    ; restaura altura izquierda en BX
   ```
4. **Epílogo** (`líneas 391–397`):
   ```asm
   pop dx    ; saca IP de retorno
   push bx   ; coloca resultado (altura) en la posición esperada por el llamador
   push si   ; repone parámetro en su posición
   push dx   ; deja IP de retorno en el tope para RET
   ret
   ```

> [!TIP]
> Comparar este manejo manual de `SP` con el uso estándar de `BP` (visto en las clases 14–15 del curso y en `8086-clase-2-funciones-y-datos.pdf`) ayuda a entender por qué existe `BP`: con `[bp+4]` y `[bp+6]` no hace falta hacer `pop dx` / `push dx` en el prólogo y epílogo, ni devolver valores en la pila cuando pueden volver en `AX`.

---

## 6. Entrada/Salida por puertos (`IN` / `OUT`)

- `in ax, PUERTO_ENTRADA` (puerto `20`): lectura síncrona de palabra de 16 bits desde la cola `.ports` en ArquiSim.
- `out PUERTO_SALIDA, ax` (puerto `21`) y `out PUERTO_LOG, ax` (puerto `22`): escritura de palabra de 16 bits en el espacio de E/S aislado (no mapeado en memoria).
- **Regla de arquitectura 8086 aplicada:** Para puertos fijos `0..255` se usa direccionamiento directo de puerto (`in ax, 20`, `out 21, ax`); el operando destino/fuente obligatorio en 8086 es el acumulador (`AL` para 8 bits, `AX` para 16 bits).
