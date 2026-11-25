# Historia del Desarrollo — Lab 1: MOAB (`Lab1_ArquitecturaDeComputadoras2023`)

Reconstrucción cronológica del desarrollo de **MOAB (Manejador y Ordenador de Árboles de Búsqueda)** a partir de los 24 commits reales del repositorio [`Laboratorio1/Lab1_ArquitecturaDeComputadoras2023`](../Lab1_ArquitecturaDeComputadoras2023/) entre el **17 de octubre de 2023** y el **2 de noviembre de 2023 (22:57 UTC-3)**.

> [!NOTE]
> **Criterio de rigor:** En cada etapa se distinguen explícitamente los **hechos verificables** en el historial de Git (`commit`, archivo y diff) de las **hipótesis razonables** sobre la intención del autor cuando el mensaje de commit no lo explicita.

---

## Resumen de etapas

| Etapa | Fechas (UTC-3) | Commits clave | Lenguaje / Foco |
|---|---|---|---|
| **1. Bosquejo inicial y protocolo** | 17/10/2023 | `6d646d6` | Especificación de puertos y tabla de comandos |
| **2. Prototipo completo y depuración en C/C++** | 29/10 – 30/10/2023 | `c5b20cd` → `5e8177c` | Lógica de ABB estático y dinámico, bitácora, pruebas de rango |
| **3. Arranque en Assembler 8086 (ArquiSim)** | 29/10 – 01/11/2023 | `a6cc3ee` → `110f1ae` | Segmentos `.data`/`.code`/`.ports`, inicialización de `ES`, modo estático |
| **4. Migración de operaciones y modo dinámico en ASM** | 01/11 – 02/11/2023 | `a588d39` → `4fb01d5` | Inserción dinámica (nodos de 6 B), suma, impresión de memoria y árbol, suite de tests |
| **5. Depuración de recursividad en pila (altura e impresión)** | 02/11/2023 (18:32–22:57) | `cabbf9f` → `22f9a62` | Convención de pila para altura e in-order estático/dinámico, preservación de `BX` y `SI` |

---

## Etapa 1 — Bosquejo inicial y definición de interfaz (17/10/2023)

- **Commit:** [`6d646d6`](../Lab1_ArquitecturaDeComputadoras2023/) (`2023-10-17 16:44:35 -0300`, `"primer bosquejo"`).
- **1. Qué existía antes:** Repositorio vacío; primer commit que crea `.gitignore` (`.vscode`) y `obligatorio.c` (28 líneas).
- **2. Qué cambió:** Se declararon las constantes de puertos (`PUERTO_ENTRADA equ 20`, `PUERTO_SALIDA equ 21`, `PUERTO_LOG equ 22`), `AREA_DE_MEMORIA equ 2048`, la tabla de los 7 comandos (`1, 2, 3, 4, 5, 6, 255`) y un `main()` vacío.
- **3. Qué problema intentaba resolver:** Fijar en código el contrato de entrada/salida y constantes de la letra antes de programar la lógica.
- **4. Qué concepto de arquitectura aplicaba:** E/S mapeada en puertos independientes (`20`, `21`, `22`) y particionamiento de memoria de trabajo (`2048` palabras).
- **5. Cómo funciona técnicamente:** Solo es un esqueleto declarativo (mezcla sintaxis `#define` de C con `equ` de ensamblador).
- **6. Qué error cometió:** Mezcló sintaxis C (`#define`) y ASM (`equ`) en un archivo `.c` (no compilaba como C válido).
- **7. Cómo lo corrigió:** En el commit siguiente (`c5b20cd`) reemplazó esas macros por `#define NAME value` estándar de C.
- **8. Qué aprender de esa experiencia:** Definir primero la interfaz de comandos, códigos de bitácora y puertos evita reescrituras al pasar del modelo de alto nivel al ensamblador.

---

## Etapa 2 — Prototipo y validación lógica en C/C++ (29/10 – 30/10/2023)

- **Commits:** `c5b20cd` (`estatico C`), `bfed71f` (`compila pero se rompe en ejecucion`), `4752699` (`no se`), `9c0926d` (renombre a `obligatorio.cpp`), `60fbacb`, `07637c0`, `1a87cff`, `5e8177c`.
- **1. Qué existía antes:** El bosquejo de 28 líneas sin funciones.
- **2. Qué cambió:**
  - En `c5b20cd`–`4752699` implementó en C el bucle de comandos, la simulación de memoria (`short arbol[AREA_MEMORIA]`) y todas las operaciones en modo estático y dinámico.
  - En `9c0926d` migró a `obligatorio.cpp` agregando `struct Puertos` con `std::queue<int>` para registrar entrada, salida y bitácora, e imprimirlos al finalizar con el formato exacto de los tests (`60fbacb`).
  - En `07637c0` resolvió el desbordamiento conceptual de `VACIO` en `short` (`-1257` temporal en C porque `0x8000` es `-32768` en `short` con signo) y corrigió el mapeo de referencias en modo dinámico (`lugarLibre / 3` al guardar, `* 3` al leer).
  - En `1a87cff` aplicó ese factor `* 3` también en `calcular_altura_dinamico` e `imprimir_arbol_dinamico_*`.
  - En `5e8177c` agregó guardas `if (indice > AREA_MEMORIA)` en las funciones recursivas.
- **3. Qué problema intentaba resolver:** Validar algoritmos de ABB (inserción, altura, suma, recorridos ascendente/descendente) y el protocolo exacto de puertos antes de enfrentarse a las restricciones de registros y pila del 8086.
- **4. Qué concepto de arquitectura aplicaba:**
  - Diferencia entre **representación implícita en arreglo** (hijos en `2*i + 1` y `2*i + 2` en palabras) y **representación enlazada por índices relativos** (nodos de 3 palabras / 6 bytes: `[valor, ref_izq, ref_der]`, donde la referencia es índice lógico de nodo, no desplazamiento en palabras/bytes).
  - Representación de enteros de 16 bits en complemento a 2 (`0x8000` como valor centinela reservado).
- **5. Cómo funciona técnicamente:** `obligatorio.cpp` mantiene `short arbol[2048]` e intercepta cada lectura/escritura de puerto en colas C++ para comparar la salida completa con los casos de prueba.
- **6. Qué errores cometió:**
  1. En `bfed71f` y `4752699` usó valores temporales de `VACIO` (`100`, `157`) y empaquetó comando+parámetro en un solo `short` (`(CAMBIAR_MODO << 8) | ...`), cuando la letra exige palabras separadas de 16 bits en `PUERTO_LOG`.
  2. En `07637c0` detectó que guardaba el índice del arreglo de palabras (`lugarLibre`) en lugar del índice de nodo (`lugarLibre / 3`), y en `1a87cff` que `calcular_altura_dinamico` e `imprimir_arbol_dinamico_*` no multiplicaban la referencia por `3`.
- **7. Cómo lo corrigió:** En `60fbacb` envió comando y parámetro en llamadas separadas a `escribir_puerto(PUERTO_LOG, ...)`; en `07637c0` y `1a87cff` unificó la conversión entre índice lógico de nodo (`ref`) e índice físico en el arreglo (`ref * 3`).
- **8. Qué aprender de esa experiencia:** Prototipar en C/C++ expone errores algorítmicos y de indexación (como la escala entre índice de nodo y desplazamiento físico) con mensajes y depurador inmediatos antes de traducir a 8086.

---

## Etapa 3 — Arranque en Assembler 8086 e inicialización de memoria (29/10 – 01/11/2023)

- **Commits:** `a6cc3ee` (`asm`), `8af375a` (`hasta aca llegue por hoy`), `3b0078b` (`asm primeros codigos`), `110f1ae` (`agregar nodos estatico funciona aparentemente`).
- **1. Qué existía antes:** El modelo en C/C++ funcionando en paralelo; `obligatorio.asm` no existía.
- **2. Qué cambió:**
  - `a6cc3ee`: creó `obligatorio.asm` con las directivas de **ArquiSim** (`.data`, `.code`, `.ports`, `.interrupts`).
  - `8af375a`: trasladó constantes (`VACIO equ 0x8000`, puertos, comandos, códigos de bitácora) y bosquejó la inicialización y el bucle principal copiando partes de C comentadas.
  - `3b0078b`: documentó los 8 registros de propósito general, segmentos (`CS, DS, ES, SS`) y reescribió `reiniciarMemoria` y `comienzoWhile`.
  - `110f1ae`: fijó `#define ES 7000h`, corrigió el lazo de `reiniciarMemoria` e implementó `cambiarModo` y `agregarNodoModoEstatico`.
- **3. Qué problema intentaba resolver:** Traducir el entorno de ejecución de ArquiSim (segmento `ES` en `7000h`, lectura/escritura por `in`/`out`, variables en `.data`) y lograr el primer comando funcional de punta a punta (`CAMBIAR_MODO` + `AGREGAR_NODO` estático).
- **4. Qué concepto de arquitectura aplicaba:**
  - Segmentación 8086 (`ES:DI` y `ES:SI` para acceder al área del árbol en el segmento `7000h`, separado de `DS`).
  - Direccionamiento por **bytes**: en 8086 cada palabra de 16 bits ocupa 2 bytes, por lo que `2*i + 1` y `2*i + 2` en palabras de C se transforman en `shl si, 1` + `add si, 2` y `shl si, 1` + `add si, 4` en bytes.
  - Instrucciones `IN AX, puerto` / `OUT puerto, AX` y saltos condicionales con signo (`jl`, `jge`) vs sin signo (`jae`).
- **5. Cómo funciona técnicamente:** Al iniciar, `jmp comienzoWhile` salta al ciclo lector de comandos tras inicializar (o al cambiar de modo salta a `reiniciarMemoria`), lee comandos de `PUERTO_ENTRADA` (20) y emite bitácora por `PUERTO_LOG` (22).
- **6. Qué errores cometió:**
  1. En `3b0078b`, `ciclo_inicializacion` no decrementaba `CX` ni tenía salto de bucle (escribía una sola palabra).
  2. En `110f1ae`, `agregarNodo` usó `jmp agregarNodoModoEstatico` tras `cmp BX, 0` (saltaba siempre al modo estático aunque fuera dinámico), `agregarNodoModoEstatico` comparó `cmp CX, AX` al revés y usó doble `shl si, 1` (`* 4` en lugar de `* 2`).
- **7. Cómo lo corrigió:** En `110f1ae` agregó `dec cx` / `jnz inicializar_bucle`; los saltos y escalas de `agregarNodoModoEstatico` los corrigió posteriormente en `4fb01d5`.
- **8. Qué aprender de esa experiencia:** Al pasar de C a 8086, todo índice lógico se convierte en **desplazamiento en bytes** y toda comparación `cmp a, b` requiere verificar qué operando está primero para no invertir `jl`/`jg`.

---

## Etapa 4 — Implementación completa de modo dinámico y comandos restantes (01/11 – 02/11/2023)

- **Commits:** `a588d39` (`copia de seguridad`), `075e474` (`agregar nodos funciona`), `666ec40` (`al menos sumar funciona`), `d92acdc` (`al menos compila`), `4fb01d5` (`___`).
- **1. Qué existía antes:** `obligatorio.asm` solo tenía inicialización, cambio de modo y un `agregarNodoModoEstatico` con bugs de comparación/escala.
- **2. Qué cambió:**
  - `a588d39` y `075e474`: incorporaron `agregarNodoModoDinamico` buscando un bloque libre e intentando calcular altura.
  - `666ec40`: agregó `calcularSuma` (estático y dinámico) y los **7 archivos de casos de prueba** en `casos de prueba/`.
  - `d92acdc`: cambió `AREA_MEMORIA equ 2048` a `AREA_MEMORIA equ 4096` (4096 bytes = 2048 palabras) e implementó las primeras versiones de `imprimirMemoria` e `imprimirArbol`.
  - `4fb01d5`: limpió `obligatorio copy.cpp`, corrigió `agregarNodo` (`je` en vez de `jmp`, `byte ptr [modo]`), `cmp AX, CX` y el `shl si, 1` único en estático, y reescribió `agregarNodoModoDinamico` usando nodos de **6 bytes** (`[valor, izq, der]`).
- **3. Qué problema intentaba resolver:** Unificar todas las operaciones en bytes (de `2048` palabras a `4096` bytes), conectar nodos dinámicos por índice de nodo × 6 bytes y verificar la salida contra los 7 tests.
- **4. Qué concepto de arquitectura aplicaba:**
  - Estructuras de datos heterogéneas en memoria plana: arreglo de estructuras de 6 bytes (`[di]`, `[di+2]`, `[di+4]`).
  - Conversión de índice lógico a offset en bytes sin `MUL` (usando 5 sumas sucesivas `add di, cx` / `add ax, es:[si+2]` para multiplicar por 6).
  - Modificadores de tamaño explícitos (`byte ptr [modo]`, `word ptr [num]`, `word ptr ES:[di]`).
- **5. Cómo funciona técnicamente:** `agregarNodoModoDinamico` recorre la memoria de 6 en 6 bytes buscando el primer `VACIO` (verificando además duplicados en el camino, hecho explícitamente documentado en la línea 198 de `obligatorio.asm`), inicializa los hijos en `VACIO` y luego baja desde la raíz hasta enlazar el padre con el índice lógico `ax` (`lugarLibre / 6`).
- **6. Qué errores cometió:**
  1. Confusión inicial entre offsets en palabras (`2048`, `+1`, `+2`, `*3`) y en bytes (`4096`, `+2`, `+4`, `*6`), visible hasta `075e474`–`d92acdc`.
  2. En `d92acdc`, al cambiar `AREA_MEMORIA` de `2048` a `4096`, `reiniciarMemoria` conservó `mov cx, AREA_MEMORIA` con `add di, 2`, inicializando 8192 bytes en vez de 4096 (aunque sin romper el área `0..4094`).
  3. En `imprimirMemoria`, inicialmente comparaba `di` contra `n` (cantidad de nodos) en vez de `2*n` o `6*n` bytes (corregido luego en `df258fb`).
- **7. Cómo lo corrigió:** Estandarizó `AREA_MEMORIA equ 4096` en bytes y pasó todas las comparaciones y avances en modo estático a `+2` y en dinámico a `+6` (`4fb01d5`).
- **8. Qué aprender de esa experiencia:** Elegir desde el inicio una única unidad para los límites y punteros (bytes en 8086) evita errores de escala `×2` y `×3` al traducir código C a ensamblador.

---

## Etapa 5 — Depuración de pila y recursividad: altura e impresión de árbol (02/11/2023 tarde-noche)

- **Commits:** `cabbf9f` (`calcular Altura ni funciona`), `df258fb` (`agregar nodos dinamico funciona (supongo)`), `14c63a7` (`no se`), `de6ee28` (`CON ALTURA`), `b525b3d` (`una de las de imprimir arbol se rompe y no se cual es`), `22f9a62` (`LO ARREGLE`).
- **1. Qué existía antes:** Las rutinas recursivas de altura e impresión de árbol no respetaban una convención limpia de pila ni preservaban registros entre llamadas anidadas.
- **2. Qué cambió:**
  - `cabbf9f` y `14c63a7`: reestructuraron `calcularAlturaEstaticoRecursivo` y `calcularAlturaDinamicoRecursivo` usando una convención propia por pila: el llamador apila espacio de salida y parámetro de entrada (`si`), el procedimiento hace `pop dx` (dirección de retorno), `pop si`, `pop ax`, `push dx`, y antes de `ret` vuelve a armar `[resultado, si, dx]`.
  - `df258fb`: corrigió `cmp bx, cx` en `conectarNodoLoop`, el cálculo en bytes (`2*n` y `6*n`) en `imprimirMemoria` y el desplazamiento `shl si, 1` en las funciones de impresión.
  - `de6ee28`: agregó `push bx` / `pop bx` al llamar al subárbol derecho en ambas funciones de altura, además de cortar la recursión cuando el hijo es `VACIO` (`alturaIzqCero` / `alturaDerCero`).
  - `b525b3d`: aisló en `imprimir.asm` la rutina problemática y reescribió `imprimirArbol*R` con `SI` como índice actual.
  - `22f9a62`: eliminó `imprimir.asm`, corrigió el typo de etiqueta (`jge imprimirArbolDescendenteEstaticoFin` → `imprimirArbolAscendenteEstaticoFin`), pasó `SI` en `imprimirArbolAscendenteEstatico` y preservó `SI` en las llamadas recursivas (`push si; push di; call ...; pop di; pop si`).
- **3. Qué problema intentaba resolver:** Lograr que los subprogramas recursivos retornen valores y no corrompan registros ni la dirección de retorno en la pila.
- **4. Qué concepto de arquitectura aplicaba:**
  - **Marco de pila manual** y conservación de contexto en subrutinas recursivas (`CALL` apila `IP` de retorno; `RET` desapila el tope de la pila).
  - Responsabilidad de preservación de registros (`caller-saved` de facto: `BX` para la altura izquierda y `SI` para el índice del nodo padre).
- **5. Cómo funciona técnicamente:** Cada llamada recursiva extrae la dirección de retorno a `DX`, consume argumentos, guarda `SI` (y `BX` cuando calcula altura) en la pila antes de invocar al hijo, y antes de ejecutar `RET` reconstruye la pila en el orden exacto `[salida, parametro_entrada, IP_retorno]`.
- **6. Qué errores cometió:**
  1. **Pérdida de `BX` en recursión (`de6ee28`):** Al calcular la altura del hijo derecho, la llamada recursiva pisaba `BX` (que guardaba la altura del hijo izquierdo).
  2. **Pérdida de `SI` y etiqueta cruzada (`22f9a62`):** `imprimirArbolAscendenteEstaticoR` saltaba a `imprimirArbolDescendenteEstaticoFin` (que estaba en otro `PROC`, desbalanceando o retornando por otro flujo) y sobrescribía `SI` sin resguardarlo antes de llamar al hijo izquierdo/derecho.
- **7. Cómo lo corrigió:** Apilando `BX` antes de la llamada derecha en altura (`de6ee28`), apilando `SI` antes de cada llamada recursiva en impresión y corrigiendo las etiquetas de fin al propio procedimiento (`22f9a62`).
- **8. Qué aprender de esa experiencia:** En ensamblador 8086 sin compilador que genere `BP` frames automáticamente, cualquier registro usado después de un `CALL` recursivo debe guardarse en la pila antes del `CALL` y restaurarse después; además, la dirección de retorno (`IP`) siempre debe quedar en el tope de la pila al llegar a `RET`.
