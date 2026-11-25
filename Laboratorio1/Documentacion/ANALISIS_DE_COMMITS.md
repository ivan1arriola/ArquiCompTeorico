# Análisis Commit por Commit — Lab 1 (`Lab1_ArquitecturaDeComputadoras2023`)

Inventario completo de los **24 commits** del repositorio [`Laboratorio1/Lab1_ArquitecturaDeComputadoras2023`](../Lab1_ArquitecturaDeComputadoras2023/) (rama `main`, hash final `22f9a62b0d139d7774dd7b8e9cb437ad2d84a2cd`).

---

## Tabla cronológica completa

| # | Fecha (UTC-3) | Hash | Mensaje original | Archivos tocados | Resumen técnico (Hechos) |
|---:|---|---|---|---|---|
| 1 | 2023-10-17 16:44 | `6d646d6` | `primer bosquejo` | `.gitignore`, `obligatorio.c` | Constantes de puertos (20, 21, 22), `AREA_DE_MEMORIA` (2048), tabla de comandos y `main()` vacío. |
| 2 | 2023-10-29 16:42 | `c5b20cd` | `estatico C` | `obligatorio.c` (+294/-16) | Especificación completa en comentarios, prototipos estáticos, `inicializar_memoria()`, `cambiar_modo()`, `agregar_nodo_estatico()`, `calcular_altura_estatico()`, `calcular_suma_estatico()`, `imprimir_arbol_estatico_*`. |
| 3 | 2023-10-29 21:21 | `bfed71f` | `compila pero se rompe en ejecucion` | `obligatorio.c` (+492/-161) | Añade prototipos dinámicos, `escribir_puerto()`, `leer_puerto_entrada()`, `agregar_nodo_dinamico()`, `calcular_altura_dinamico()`, `imprimir_memoria_*()` y `main()`. |
| 4 | 2023-10-29 22:43 | `4752699` | `no se` | `.gitignore`, `obligatorio.c` | Cambia `VACIO` a `100`, ajusta formato y condiciones en funciones C. |
| 5 | 2023-10-29 23:24 | `a6cc3ee` | `asm` | `.gitignore`, `obligatorio.asm` | Crea esqueleto ArquiSim: `.data`, `.code`, `.ports` (20, 21, 22), `.interrupts`, e ignora `arquisim.jar`. |
| 6 | 2023-10-30 00:48 | `9c0926d` | `imprime los puertos al finalizar` | `build/Debug/outDebug`, `obligatorio.c` → `obligatorio.cpp` | Migra a C++ (`std::queue<int>` en `struct Puertos`) para acumular entradas/salidas/log e imprimirlos en `detener_programa()`. |
| 7 | 2023-10-30 01:42 | `60fbacb` | `ahora imprime los puertos como en los test` | `obligatorio.cpp` (+48/-19) | Cambia `VACIO` a `157`, envía comando y parámetro como palabras separadas a `PUERTO_LOG` y ajusta el formato de `imprimir_puertos()` a `20:`, `Puerto 21:`, `Puerto 22:`. |
| 8 | 2023-10-30 03:21 | `07637c0` | `Funciona si VACIO no es 0x8000` | `.gitignore`, elimina `outDebug`, `obligatorio.cpp` | Cambia `VACIO` a `-1257` (comentando el problema de `0x8000` en `short`), corrige `agregar_nodo_dinamico` guardando `lugarLibre / 3` como referencia de nodo. |
| 9 | 2023-10-30 03:47 | `1a87cff` | `fix discrepancia en indices en dinamico` | `obligatorio.cpp` (+33/-8) | Multiplica por `3` las referencias de hijos en `calcular_altura_dinamico()` e `imprimir_arbol_dinamico_*()`. |
| 10 | 2023-10-30 17:46 | `5e8177c` | `chequeo que no me vaya de rango` | `obligatorio.cpp` (+26) | Añade guarda `if (indice > AREA_MEMORIA)` al inicio de las 6 funciones recursivas de altura e impresión. |
| 11 | 2023-10-30 22:00 | `8af375a` | `hasta aca llegue por hoy` | `obligatorio.asm` (+213/-11) | Define constantes de comandos, bitácora, `VACIO equ 0x8000`, `#define ES 7000h`, `AREA_MEMORIA equ 2048` y borrador inicial de `inicializacion` + `main` con código C comentado. |
| 12 | 2023-11-01 15:52 | `3b0078b` | `asm primeros codigos` | `obligatorio.asm`, `obligatorio.cpp` | Agrega guía de registros en comentarios, implementa `reiniciarMemoria` (aún incompleto), `comienzoWhile`, `cambiarModo`, `detenerPrograma` y manejadores de error. |
| 13 | 2023-11-01 17:51 | `110f1ae` | `agregar nodos estatico funciona aparentemente` | `obligatorio.asm` (+98/-35) | Completa el lazo de `reiniciarMemoria` (`dec cx; jnz`), agrega `agregarNodo` y la primera versión de `agregarNodoModoEstatico`. |
| 14 | 2023-11-01 22:08 | `a588d39` | `copia de seguridad` | `obligatorio copy.cpp`, `obligatorio.asm` | Respalda `obligatorio.cpp` (884 líneas) y añade borrador de `agregarNodoModoDinamico` y `calcularAltura` en ASM. |
| 15 | 2023-11-02 00:27 | `075e474` | `agregar nodos funciona` | `obligatorio.asm` (+18/-14) | Corrige verificación de espacio en `agregarNodoModoDinamico`, agrega multiplicación ×3 simulada con sumas y actualiza `.ports` para probar modo dinámico. |
| 16 | 2023-11-02 03:22 | `666ec40` | `al menos sumar funciona` | 7 archivos en `casos de prueba/`, `obligatorio.asm` (+248/-4) | Incorpora los 7 casos de prueba oficiales/propios y agrega `calcularSumaEstatico` y `calcularSumaDinamico`. |
| 17 | 2023-11-02 04:29 | `d92acdc` | `al menos compila` | `obligatorio.asm` (+260/-39) | Cambia `AREA_MEMORIA` de `2048` a `4096` bytes, limpia cabecera de registros, añade `imprimirMemoria*` e `imprimirArbol*`. |
| 18 | 2023-11-02 08:05 | `4fb01d5` | `___` | 3 tests (line endings), borra `obligatorio copy.cpp`, `obligatorio.asm` | Conecta `IMPRIMIR_ARBOL`/`IMPRIMIR_MEMORIA` en `comienzoWhile`, corrige `agregarNodo` (`je`), `agregarNodoModoEstatico` (`cmp AX, CX`, un `shl si, 1`), y reescribe `agregarNodoModoDinamico` con stride de 6 bytes (`+2`, `+4`). |
| 19 | 2023-11-02 18:32 | `cabbf9f` | `calcular Altura ni funciona` | `obligatorio.asm` (+134/-70) | Reescribe `calcularAlturaEstaticoRecursivo` y `calcularAlturaDinamicoRecursivo` separando etiquetas `obtenerAlturaIzq` / `obtenerAlturaDer` / `compararAltura`. |
| 20 | 2023-11-02 19:30 | `df258fb` | `agregar nodos dinamico funciona (supongo)` | `obligatorio.asm` (+70/-43) | Corrige `cmp bx, cx` en `conectarNodoLoop`, multiplica `n` por 2 y por 6 en `imprimirMemoria*`, corrige `shl` e indexing de hijos en `imprimirArbol*`. |
| 21 | 2023-11-02 19:55 | `14c63a7` | `no se` | `obligatorio.asm` (+39/-31) | Ajusta uso de `AX`/`BX` en `calcularAlturaEstaticoRecursivo` y `calcularAlturaDinamicoRecursivo`, añade `alturaIzqCero` / `alturaDerCero` y cambia `.ports` al caso de `test_altura.txt`. |
| 22 | 2023-11-02 20:15 | `de6ee28` | `CON ALTURA` | `obligatorio.asm` (+13/-1) | Detecta hijos `VACIO` antes de recursar y apila `BX` (`push bx` / `pop bx`) alrededor de la llamada al hijo derecho en ambos cálculos de altura. |
| 23 | 2023-11-02 21:52 | `b525b3d` | `una de las de imprimir arbol se rompe y no se cual es` | `test_imprimir.txt`, `imprimir.asm`, `obligatorio.asm` | Crea `imprimir.asm` para aislar `imprimirArbolAscendenteEstaticoR` y refactoriza los 4 recorridos recursivos para recibir/preservar el índice en `SI` y usar stride 6 en dinámico. |
| 24 | 2023-11-02 22:57 | `22f9a62` | `LO ARREGLE` | borra `imprimir.asm`, `obligatorio.asm` (+14/-67) | Borra `imprimir.asm`, corrige los saltos de `imprimirArbolAscendenteEstaticoR` que apuntaban a `imprimirArbolDescendenteEstaticoFin`, pasa `SI` en el llamado inicial y apila `SI` en las llamadas recursivas. |

---

## Hechos vs. Hipótesis sobre la evolución

### Hechos verificados directamente en el repositorio
1. El autor desarrolló primero un **modelo completo en C/C++** (`obligatorio.c` → `obligatorio.cpp`) con simulación de puertos mediante `std::queue<int>` antes de escribir código ensamblador funcional.
2. En el paso de C++ a 8086 hubo una transición explícita de **unidades en palabras** (`AREA_MEMORIA = 2048`, hijos `+1`/`+2`, paso dinámico `3`) hacia **unidades en bytes** (`AREA_MEMORIA = 4096`, hijos `+2`/`+4`, paso dinámico `6`) completada en los commits `d92acdc` y `4fb01d5`.
3. Se agregaron 7 archivos de prueba en `casos de prueba/` en el commit `666ec40` y la directiva `.ports` al final de `obligatorio.asm` se fue cambiando en los commits `075e474`, `14c63a7`, `b525b3d` para ejecutar distintas pruebas en ArquiSim (la versión final conserva la entrada de `test_imprimir.txt`).
4. Las dos rutinas recursivas más complejas (`calcularAltura*Recursivo` e `imprimirArbol*R`) requirieron múltiples iteraciones por pérdida de registros en la pila (`BX` en `de6ee28` y `SI` en `22f9a62`).

### Hipótesis razonables (inferidas, no explícitas en texto)
1. **Commit `4752699` / `07637c0` sobre `VACIO`:** En `obligatorio.cpp` el comentario dice `"0x8000 deberia ir aqui pero hay desbordamiento"` y `VACIO` vale `-1257`. Es probable que en C++ escribir `0x8000` en `short` generara advertencias o desajustes de comparación/impresión al mostrarse como `32768` vs `-32768` en `PUERTO_SALIDA` (aunque en `test_memoria.txt` el valor esperado sí es `-32768`, que en 16 bits con signo equivale exactamente a `0x8000`).
2. **Aislamiento en `imprimir.asm` (`b525b3d`):** Crear un archivo temporal `imprimir.asm` sugiere que el autor extrajo el procedimiento sospechoso para depurarlo o compararlo de forma aislada antes de reintegrar la corrección en `obligatorio.asm` y borrarlo en `22f9a62`.
3. **Mensajes cortos (`no se`, `___`):** Reflejan puntos de guardado rápido durante sesiones intensas de madrugada (`03:21`–`08:05` y `18:32`–`22:57`).
