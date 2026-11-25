# Arquitectura del Programa — MOAB (`obligatorio.asm` y `obligatorio.cpp`)

Documentación técnica de la arquitectura del programa final en [`Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm`](../Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm) (1099 líneas, ensamblador para el simulador **ArquiSim** 8086) y su prototipo de referencia [`obligatorio.cpp`](../Lab1_ArquitecturaDeComputadoras2023/obligatorio.cpp).

---

## 1. Visión general de MOAB

**MOAB** (Manejador y Ordenador de Árboles de Búsqueda) es un programa en lenguaje ensamblador Intel 8086 que administra un **Árbol Binario de Búsqueda (ABB)** de enteros de 16 bits en complemento a 2, interactuando exclusivamente mediante **puertos de E/S** y almacenando el árbol en una zona fija de memoria dentro del segmento `ES`.

```
                  +---------------------------+
PUERTO_ENTRADA -->|   Bucle principal         |--> PUERTO_LOG (22):
   (puerto 20)    |   comienzoWhile           |    64, cmd [, param], código_estado
                  +-------------+-------------+
                                |
        +-----------+-----------+-----------+-----------+
        v           v           v           v           v
   cambiarModo  agregarNodo  calcAltura  calcSuma  imprimirArbol / imprimirMemoria
        |           |           |           |           |
        +-----------+-----------+-----------+-----------+
                                |
                                v
                     Segmento ES = 7000h
               [0 .. 4094] (4096 bytes = 2048 words)
                                |
                                v
                       PUERTO_SALIDA (21)
```

---

## 2. Mapa de memoria y segmentos (ArquiSim 8086)

Según `obligatorio.asm` (líneas 1–50):

| Elemento | Definición en ASM | Detalle |
|---|---|---|
| Segmento de datos propio (`.data`) | `modo db 0`, `num dw 0`, `lugarLibre dw 0` | Variables globales del programa en `DS` (`lugarLibre` quedó declarada sin uso en la versión final; se usa `AX`/`DI`). |
| Segmento del árbol | `#define ES 7000h` | Directiva de ArquiSim que inicializa el registro `ES` en `7000h` (`0x70000` lineal). Todos los nodos se leen y escriben con prefijo de segmento `ES:[...]`. |
| Área de memoria | `AREA_MEMORIA equ 4096` | **4096 bytes** = **2048 palabras de 16 bits**, ubicadas en `ES:0000h` .. `ES:0FFEh`. |
| Valor centinela | `VACIO equ 0x8000` | `-32768` en complemento a 2 de 16 bits; marca palabra/nodo vacío o hijo inexistente. |

> [!WARNING]
> **Observación verificada en `obligatorio.asm` líneas 57–67:** `reiniciarMemoria` carga `mov cx, AREA_MEMORIA` (`4096`) y avanza `add di, 2` en cada iteración. Eso escribe `4096` palabras (`8192` bytes: `ES:0000h` a `ES:1FFEh`), el doble del área `4096` bytes (`2048` palabras). No corrompe el rango útil `[0..4094]`, pero excede los 4096 bytes por un remanente de cuando `AREA_MEMORIA` era `2048` palabras (`d92acdc`).

---

## 3. Representación de datos: Estático vs. Dinámico

### Modo 0 — Estático (`MODO_ESTATICO equ 0`)
- **Unidad de almacenamiento:** 1 palabra de 16 bits (**2 bytes**) por nodo, almacenando únicamente el valor en complemento a 2.
- **Capacidad máxima:** 2048 posiciones (`4096 / 2`), altura máxima teórica de un árbol completo de 11 niveles.
- **Relación padre → hijos (en bytes):**
  - Raíz en `SI = 0`.
  - Hijo izquierdo: `2 * SI + 2` (`shl si, 1` seguido de `add si, 2`). Equivalente en C al índice de palabra `2 * i + 1`.
  - Hijo derecho: `2 * SI + 4` (`shl si, 1` seguido de `add si, 4`). Equivalente en C al índice de palabra `2 * i + 2`.

### Modo 1 — Dinámico (`MODO_DINAMICO equ 1`)
- **Unidad de almacenamiento:** 3 palabras de 16 bits (**6 bytes**) por nodo, asignados secuencialmente en orden de creación.
- **Disposición de un nodo en `ES:[DI]`:**
  - `ES:[DI + 0]`: valor del nodo (16 bits en Ca2).
  - `ES:[DI + 2]`: **índice lógico de nodo** del hijo izquierdo (`0, 1, 2, ...`) o `VACIO` (`0x8000`).
  - `ES:[DI + 4]`: **índice lógico de nodo** del hijo derecho (`0, 1, 2, ...`) o `VACIO` (`0x8000`).
- **Conversión índice lógico ↔ offset en bytes:**
  - Al enlazar un nuevo nodo creado en el offset `DI`: `AX` lleva el contador de nodo (`DI / 6`).
  - Al descender a un hijo cuyo índice lógico es `ref`: se multiplica `ref * 6` mediante sumas repetidas (`mov di, cx` + 5 veces `add di, cx`, líneas 232–237 y 247–252; o `mov ax, es:[si+2]` + 5 veces `add ax, es:[si+2]`, líneas 442–449).
- **Capacidad máxima:** `floor(4096 / 6) = 682` nodos (si `AREA_MEMORIA` en palabras era 2048, en `obligatorio.cpp` línea 821 decía `341` porque pensaba `2048/3=682` dividido de nuevo o por 6 bytes; en `obligatorio.asm` líneas 203–206 verifica `di + 5 < 4096`, lo que permite exactamente 682 nodos en `[0 .. 4086]`, ya que `682 * 6 = 4092` y `4092 + 5 = 4097 >= 4096`).

---

## 4. Protocolo de E/S y códigos de bitácora

| Puerto | Constante ASM | Dirección / Uso |
|---|---|---|
| `20` | `PUERTO_ENTRADA` | Lectura de comandos y parámetros de 16 bits (`in ax, PUERTO_ENTRADA`). |
| `21` | `PUERTO_SALIDA` | Emisión de resultados de `CALCULAR_ALTURA`, `CALCULAR_SUMA`, `IMPRIMIR_ARBOL` e `IMPRIMIR_MEMORIA` (`out PUERTO_SALIDA, ax`). |
| `22` | `PUERTO_LOG` | Bitácora obligatoria: `64` (`CODIGO_BITACORA`), comando leído, parámetro (si aplica) y código de resultado. |

### Tabla de comandos y códigos de estado

| Comando | Código | Parámetro | Códigos de estado posibles en `PUERTO_LOG` |
|---|---|---|---|
| `CAMBIAR_MODO` | `1` | `0` (estático) o `1` (dinámico) | `0` (éxito) / `2` (parámetro inválido) |
| `AGREGAR_NODO` | `2` | `num` (Ca2 16 bits) | `0` (éxito) / `4` (fuera de área) / `8` (nodo ya existe) |
| `CALCULAR_ALTURA` | `3` | — | `0` (éxito) |
| `CALCULAR_SUMA` | `4` | — | `0` (éxito) |
| `IMPRIMIR_ARBOL` | `5` | `0` (ascendente) o `1` (descendente) | `0` (éxito) / `2` (parámetro inválido) |
| `IMPRIMIR_MEMORIA` | `6` | `N` (`>= 0`) | `0` (éxito) / `2` (parámetro inválido) |
| `DETENER_PROGRAMA` | `255` | — | `0` (éxito) |
| *(otro)* | *cualquiera* | — | `1` (`CODIGO_COMANDO_INVALIDO`) |

---

## 5. Subrutinas y flujo de ejecución

1. **Inicialización y bucle principal** (`reiniciarMemoria` → `comienzoWhile`, líneas 54–100): Inicializa memoria, emite `64`, lee comando por `PUERTO_ENTRADA`, lo registra en `PUERTO_LOG` y despacha mediante cadena de `cmp ax, ...` / `je ...`.
2. **Despacho por modo:** Cada comando consulta `byte ptr [modo]` (aunque `cambiarModo` escribe `mov [modo], ax`, en arquitectura little-endian el byte bajo en `[modo]` guarda `0` o `1` mientras el byte alto es `0`, lo cual funciona aunque mezcla acceso word en escritura y byte en lectura).
3. **Subrutinas iterativas:** `agregarNodoModoEstatico`, `agregarNodoModoDinamico`, `calcularSumaEstatico`, `calcularSumaDinamico`, `imprimirMemoriaEstatico`, `imprimirMemoriaDinamico`.
4. **Subrutinas recursivas (`PROC`/`ENDP`):**
   - `calcularAlturaEstaticoRecursivo` (líneas 300–401)
   - `calcularAlturaDinamicoRecursivo` (líneas 424–527)
   - `imprimirArbolAscendenteEstaticoR` (líneas 731–793)
   - `imprimirArbolDescendenteEstaticoR` (líneas 806–864)
   - `imprimirArbolAscendenteDinamicoR` (líneas 879–958)
   - `imprimirArbolDescendenteDinamicoR` (líneas 972–1046)
5. **Manejadores de error y salida** (`líneas 1054–1086`): `parametroIncorrecto`, `comandoIncorrecto`, `errorNodoYaExiste`, `errorEscribirFueraDeArea`, `errorDesconocido` (emite `1234` por puerto `30`), y `detenerPrograma` (fin lineal del segmento `.code`).
