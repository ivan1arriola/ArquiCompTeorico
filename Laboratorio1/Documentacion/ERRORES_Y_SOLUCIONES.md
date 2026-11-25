# Errores reales y soluciones — Historial del Lab 1 (MOAB)

Catálogo de los problemas técnicos documentados en el historial de Git de `Lab1_ArquitecturaDeComputadoras2023`, su causa raíz a nivel de arquitectura/datos y la solución aplicada.

---

## 1. Desajuste entre índice de nodo e índice de arreglo en modo dinámico (`07637c0`, `1a87cff`)

- **Síntoma:** En `obligatorio.cpp`, al insertar o recorrer el árbol en modo dinámico, los hijos apuntaban a posiciones desplazadas o basura.
- **Causa raíz:** Cada nodo dinámico ocupa 3 palabras (`[valor, izq, der]`, o 6 bytes en ASM), pero la especificación exige guardar en `izq`/`der` el **número lógico de nodo** (`0, 1, 2, ...`), no el desplazamiento físico en palabras/bytes (`0, 3, 6, ...` o `0, 6, 12, ...`).
- **Solución:**
  - En `07637c0`: al enlazar un nuevo nodo, guardar `lugarLibre / 3` (en C++) y `ax` (contador de nodo, en ASM líneas 193 y 257/261).
  - En `1a87cff`: al descender a un hijo en `calcular_altura_dinamico` e `imprimir_arbol_dinamico_*`, multiplicar la referencia por `3` en C++ (y por `6` bytes en ASM).

---

## 2. Valor centinela `VACIO = 0x8000` y signo de 16 bits (`07637c0`, `test_memoria.txt`)

- **Síntoma:** Comentario en `obligatorio.cpp` línea 189: `#define VACIO -1257 // 0x8000 deberia ir aqui pero hay desbordamiento`.
- **Causa raíz:** En complemento a 2 de 16 bits, el patrón de bits `0x8000` representa `-32768`. En C++, el literal hexadecimal `0x8000` tiene tipo `int` positivo (`+32768`), fuera del rango positivo de `short` (`-32768 .. +32767`). En cambio en 8086 (`obligatorio.asm`), `VACIO equ 0x8000` carga exactamente el patrón de 16 bits `0x8000`, que al imprimirse con signo en los tests aparece como `-32768` (ver `casos de prueba/test_memoria.txt`).

---

## 3. Bucle de inicialización incompleto en `reiniciarMemoria` (`3b0078b` → `110f1ae`)

- **Síntoma:** El primer intento de `reiniciarMemoria` en ASM (`3b0078b`) escribía solo la posición `ES:0000h` y luego seguía directo a `comienzoWhile`.
- **Causa raíz:** Faltaban `dec cx` y `jnz inicializar_bucle` para repetir la escritura `CX` veces, y además hacía `mov ax, ES; mov es, ax` innecesariamente cuando ArquiSim fija `ES` con `#define ES 7000h`.
- **Solución (`110f1ae`):** `mov ax, VACIO; mov di, 0; mov cx, AREA_MEMORIA` seguido del lazo con `add di, 2; dec cx; jnz inicializar_bucle`.
- **Nota residual en el código final (hecho verificado en `obligatorio.asm` líneas 49 y 60):** Cuando en `d92acdc` se cambió `AREA_MEMORIA` de `2048` (palabras) a `4096` (bytes), `reiniciarMemoria` no cambió `mov cx, AREA_MEMORIA` a `2048`, por lo que inicializa 4096 palabras (8192 bytes) en vez de 2048 palabras (4096 bytes).

---

## 4. Salto incondicional, operandos invertidos y stride ×4 en `agregarNodoModoEstatico` (`110f1ae` → `4fb01d5`)

- **Síntomas:**
  1. Al elegir modo dinámico (`modo = 1`), `agregarNodo` igual ejecutaba el modo estático.
  2. Los números mayores se insertaban a la izquierda y los menores a la derecha (ABB invertido).
  3. Los índices de los hijos saltaban de a 4 bytes en vez de duplicarse + 2/4.
- **Causa raíz (verificada en diff `4fb01d5`):**
  1. `cmp BX, 0` estaba seguido de `jmp agregarNodoModoEstatico` (salto incondicional) en vez de `je`.
  2. `cmp CX, AX` comparaba `nodo_actual` contra `nuevo`, pero los saltos `jl moverIzquierda` / `jge moverDerecha` asumían `nuevo < nodo_actual` (`AX < CX`).
  3. `moverIzquierda` y `moverDerecha` tenían dos `shl si, 1` seguidos (`SI * 4` en vez de `SI * 2`).
- **Solución (`4fb01d5`):** Cambiar a `cmp byte ptr [modo], 0; je ...`, invertir a `cmp AX, CX` y dejar un único `shl si, 1`. (En `agregarNodoModoDinamico`, el mismo error de comparación invertida `cmp cx, bx` se corrigió luego en `df258fb` a `cmp bx, cx`).

---

## 5. Unidades palabras vs. bytes en `imprimirMemoria*` (`d92acdc` → `df258fb`)

- **Síntoma:** `imprimirMemoria` imprimía menos bytes/nodos de los pedidos cuando se solicitaban `N` nodos.
- **Causa raíz:** En `d92acdc`, el límite del bucle comparaba el offset en bytes `DI` directamente contra `AX` (`N`), cuando cada nodo estático ocupa `2` bytes y cada nodo dinámico `6` bytes.
- **Solución (`df258fb`):** Calcular `BX = 2 * AX` en modo estático (`add bx, ax`) y `BX = 6 * AX` en modo dinámico (5 sumas en `BX`), y comparar `cmp di, bx`.

---

## 6. Corrupción de `BX` en la recursividad de `calcularAltura*` (`cabbf9f` → `de6ee28`)

- **Síntoma:** `"calcular Altura ni funciona"` (`cabbf9f`); al tener subárboles izquierdo y derecho no vacíos, la altura resultante era errónea.
- **Causa raíz:** Tras volver de `call calcularAltura*Recursivo` sobre el hijo izquierdo, su altura quedaba en `BX`. Al invocar inmediatamente la recursión sobre el hijo derecho, esa llamada sobrescribía `BX` sin que el llamador lo hubiera guardado en la pila. Además, no se verificaba si un hijo era `VACIO` antes de recursar en ciertos casos.
- **Solución (`de6ee28`):**
  1. Verificar `cmp cx, VACIO` antes de bajar y saltar a `alturaIzqCero` / `alturaDerCero`.
  2. Guardar `BX` en la pila (`push bx`) antes de la llamada al hijo derecho y restaurarlo (`pop bx`) al volver, antes de comparar `BX` vs `AX`.

---

## 7. Desbalance de etiquetas y pérdida de `SI` en `imprimirArbol*` (`b525b3d` → `22f9a62`)

- **Síntoma:** `"una de las de imprimir arbol se rompe y no se cual es"` (`b525b3d`).
- **Causa raíz (verificada en diff `22f9a62`):**
  1. `imprimirArbolAscendenteEstatico` inicializaba y apilaba `DI`, pero `imprimirArbolAscendenteEstaticoR` leía el parámetro a `SI`.
  2. Dentro de `imprimirArbolAscendenteEstaticoR`, las guardas `jge` y `je` saltaban por error a `imprimirArbolDescendenteEstaticoFin` (la etiqueta de fin de **otro** procedimiento).
  3. Al llamar recursivamente a `imprimirArbolAscendenteEstaticoR` (y al hijo derecho en `imprimirArbolDescendenteEstaticoR`), no se apilaba `SI` antes de apilar el índice del hijo `DI`, por lo que la llamada hija pisaba `SI` y al retornar imprimía el nodo equivocado o corrupto.
- **Solución (`22f9a62`):** Apilar `SI` en el llamador inicial, corregir los saltos a `imprimirArbolAscendenteEstaticoFin`, y envolver las llamadas recursivas con `push si; push di; call ...; pop di; pop si`.
