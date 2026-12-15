# Funciones de correspondencia {#correspondencia}

La función de correspondencia dice, para cada bloque de memoria, **en qué líneas de la caché puede guardarse** [N19 p. 10]. Las tres que se ven en el curso son casos de una misma idea.

## La idea común: conjuntos de N líneas

| Correspondencia | Líneas por conjunto (N) | Un bloque puede ir en… | Campos de la dirección |
|---|---|---|---|
| **Directa** | N = 1 | **una sola** línea | TAG \| LÍNEA \| BYTE |
| **Asociativa por conjuntos de N vías** | 1 < N < L | cualquiera de las **N líneas de su conjunto** | TAG \| CONJUNTO \| BYTE |
| **Totalmente asociativa** | N = L (un solo conjunto) | **cualquier** línea | TAG \| BYTE |

: L = cantidad total de líneas de la caché. Es la forma de verlo de la presentación del Práctico 11 [PP11, diapositiva "Función de correspondencia"] y de la solución oficial del Examen 07/2014.

Las cuentas son siempre las mismas. Todo es potencia de 2, así que se trabaja con exponentes:

```text
líneas      L = tamaño de caché / tamaño de línea
conjuntos   C = L / N                        (directa: C = L; totalmente asociativa: C = 1)
BYTE        = log2(tamaño de línea)  bits    (identifica el byte dentro del bloque)
LÍNEA o CONJUNTO = log2(C)           bits    (totalmente asociativa: 0 bits)
TAG         = bits de dirección − los otros dos
```

Y para ubicar una dirección D [N19 p. 12]:

```text
bloque   = D / tamaño de línea        (es D sin los bits de BYTE)
conjunto = bloque mod C               (los bits del medio)
TAG      = bloque / C                 (los bits de arriba)
```

![Cómo se parte la dirección en el ejemplo que usa la Nota 19 para las tres correspondencias [N19 pp. 11, 14 y 16]: dirección de 24 bits (16 MB), caché de 64 KB, bloques de 4 bytes. Son 2²² bloques de memoria y 2¹⁴ líneas.](figuras/campos.svg)

::: docente
**¿Por qué no se usan los bits bajos para elegir la línea?** La presentación del práctico lo pregunta: la caché no se indexa como un arreglo con la dirección entera. Los bits **más bajos** dicen el byte dentro del bloque (todos los bytes de un bloque van juntos); los **del medio** eligen la línea o el conjunto, para que bloques **consecutivos** caigan en líneas **distintas** (si se usaran los bits altos, toda una zona contigua de memoria competiría por la misma línea y se perdería la localidad espacial); los **altos** (TAG) dicen cuál de los bloques posibles está. [PP11, diapositivas "Cómo direccionar a tu caché"]
:::

## Directa {#directa}

A cada bloque de memoria le corresponde **una única línea** de la caché [N19 p. 11].

| Campo | Ejemplo de la Nota (24 bits, 64 KB, bloques de 4 B) | Qué hace |
|---|---|---|
| TAG | bits 23–16 (**8 bits**) | identifica cuál de los posibles bloques está en la línea |
| LÍNEA (*slot*, r bits) | bits 15–2 (**14 bits**, 16 K líneas) | elige la única línea posible |
| BYTE (w bits) | bits 1–0 (**2 bits**) | elige el byte dentro del bloque |

: Campos en correspondencia directa [N19 p. 11]. Hay 2²² bloques y 2¹⁴ líneas: 2⁸ bloques comparten cada línea, de ahí los 8 bits de TAG.

**Qué bloques van en cada línea** (m = cantidad de líneas, B = cantidad de bloques) [N19 p. 12]:

| Línea | Bloques que pueden ir ahí |
|---|---|
| 0 | 0, m, 2m, 3m, … , B − m |
| 1 | 1, m + 1, 2m + 1, … , B − m + 1 |
| … | … |
| m − 1 | m − 1, 2m − 1, 3m − 1, … , B − 1 |

![Otra forma de verla: la memoria se divide en regiones del tamaño de la caché; cada región entra entera en la caché, pero los bloques que están a la misma distancia del comienzo de su región compiten por la misma línea [N19 p. 13; C22 01:10:34–01:15:32].](figuras/mapeo_directa.svg)

**Cómo se determina el hit** [N19 p. 12]: con los bits de LÍNEA se elige la única línea posible; se compara el **tag guardado** con los bits de TAG de la dirección. Si coinciden (y la línea es válida) es **hit** y con los bits de BYTE se elige el byte. Si no, es **miss** y hay que ir a memoria principal.

![Hardware de la directa: alcanza con una memoria de tags y un comparador [C22 01:25:42–01:30:43].](figuras/hw_directa.svg)

| Ventaja | Desventaja |
|---|---|
| **simple y barata**: una memoria de tags y un comparador | un programa que salta entre zonas de memoria **separadas por un múltiplo del tamaño de la caché** genera muchos misses, aunque la caché esté casi vacía |

: [N19 p. 13]

::: docente
**El caso patológico.** El docente lo contó así: un bucle de 2 KB en total, pero con una mitad del código a 64 KB de la otra (por el compilador o por cómo se organizaron los datos). Con una caché directa de 64 KB, las dos mitades caen en las mismas líneas: "reemplazo, reemplazo, reemplazo… vuelvo acá, reemplazo, reemplazo". Se usa 1 KB de los 64 y "tengo memoria caché vacía e igual estoy reemplazando". [C22 01:28:00–01:35:45]
:::

::: docente
**El mismo ejemplo con un 8086.** Con 20 bits de dirección (1 MB), la misma caché de 64 KB con líneas de 4 bytes da **TAG 4 | LÍNEA 14 | BYTE 2**. Y los tres parámetros "tamaño de caché, cantidad de líneas, tamaño de línea" están atados: con dos se saca el tercero (tamaño = líneas × tamaño de línea; 32 K líneas de 8 bytes son 256 KB). [C22 01:20:41–01:25:40 y 01:30:44–01:35:45]
:::

## Totalmente asociativa {#totalmente-asociativa}

Un bloque puede ir en **cualquier línea** [N19 p. 13]. La dirección tiene solo **TAG | BYTE** (en el ejemplo, 22 | 2): no hay campo de línea porque no hay nada que elegir.

**Cómo se determina el hit** [N19 p. 14]: hay que comparar el TAG con **los tags de todas las líneas**, y en el mismo ciclo de reloj del acceso (no tendría sentido una caché rápida que pierde varios ciclos buscando). Para eso se usan **memorias asociativas**: se les presenta un dato y devuelven **dónde está guardado** (o un dato asociado), si está.

![Totalmente asociativa: un comparador por línea, todos a la vez [N19 p. 14; C22 01:40:53–01:45:53].](figuras/hw_ta.svg)

| Ventaja | Desventaja |
|---|---|
| ningún conflicto: un bloque solo sale si la caché está **llena** | **alto costo** de la memoria asociativa: tantos comparadores en paralelo como líneas |

: [N19 p. 14]

::: docente
**La memoria asociativa "funciona al revés".** Una memoria normal recibe una dirección y devuelve el dato; una asociativa recibe un dato y devuelve la dirección donde está. Recorrer el vector de tags no sirve (hay que resolver en un ciclo): tiene "un conjunto de comparadores igual a la cantidad de líneas" que comparan todos al mismo tiempo. "Es cara y difícil de implementar." [C22 01:35:45–01:45:53]
:::

::: libro
**Mano** explica la memoria asociativa (o direccionable por contenido) con su registro argumento, registro de máscara y lógica de coincidencia por palabra, y la usa para la caché asociativa [Mano §12-4, pp. 458–463, y §12-5, p. 466].
:::

## Asociativa por conjuntos de N vías {#nvias}

Cada bloque tiene asociado un **conjunto** de líneas y puede estar en **cualquiera de las líneas de ese conjunto**. La cantidad de **vías** es la cantidad de líneas de un conjunto: en una de 4 vías, un bloque puede estar en cualquiera de las 4 líneas de su conjunto [N19 p. 15].

| Campo | Ejemplo de la Nota con 2 vías | Qué hace |
|---|---|---|
| TAG | **9 bits** (23–15) | cuál de los bloques posibles está |
| CONJUNTO (d bits) | **13 bits** (14–2): 16 K líneas / 2 = 8 K conjuntos | elige el conjunto |
| BYTE | **2 bits** | byte dentro del bloque |

: Campos en asociativa por conjuntos [N19 pp. 15–16]. Comparado con la directa, la cantidad total de líneas es la misma, pero los conjuntos son la mitad: el índice pierde un bit y el TAG gana uno.

**Cómo se determina el hit** [N19 p. 17]: con los bits de CONJUNTO se elige el conjunto; se comparan **al unísono** los tags de **todas las líneas del conjunto** con el TAG de la dirección (con una memoria asociativa o un circuito de comparación múltiple). Si alguno coincide (en una línea válida), es hit y se lee de esa línea.

![Una de 2 vías es como dos cachés directas que se miran a la vez; las N comparaciones se juntan con un OR [C22 01:41:00–01:50:55; Stallings §4.3, Fig. 4.14, p. 133].](figuras/hw_vias.svg)

::: docente
**Es la forma general.** De las tres, la de N vías es la más general: **N = 1** es la directa y **N = cantidad de líneas** es la totalmente asociativa (en el ejemplo de clase, N = 16 384). "En definitiva, ¿el N qué es? La cantidad de comparaciones simultáneas en paralelo que tengo que hacer para saber si el tag está." [C22 01:51:12–01:56:11] En el ejemplo de clase con el 8086 y 2 vías queda **TAG 5 | CONJUNTO 13 | BYTE 2** [C22 01:45:54–01:50:55].
:::

::: docente
**¿Por qué no más de 8 vías?** Cada vía más es otra comparación en paralelo, y el hit rate casi no mejora: "capaz que conviene 4 respecto a 2; de 4 a 8 hay que tener muchas ganas; y de 8 para arriba es casi despreciable" [C14 02:01:10–02:06:13]. En la clase de 2022: se hacen de 2, 4, 6 ("la única vez que se rompe con la potencia de 2") y 8 vías [C22 01:45:54–01:50:55].
:::

::: libro
**Lo mismo en los libros.** Stallings: pasar de directa a 2 vías mejora mucho el hit ratio; 4 vías mejora un poco más con poco costo extra; más vías por conjunto tienen poco efecto [Stallings §4.3, pp. 134–135]. Bryant y O'Hallaron: la asociatividad reduce los misses por conflicto (*thrashing*) de la directa [CSAPP §6.4.3, p. 660].
:::

## Las tres lado a lado

| | Directa | N vías | Totalmente asociativa |
|---|---|---|---|
| Lugares posibles de un bloque | 1 | N | L (todas) |
| Comparaciones por acceso | 1 | N | L |
| Campos | TAG \| LÍNEA \| BYTE | TAG \| CONJUNTO \| BYTE | TAG \| BYTE |
| ¿Algoritmo de sustitución? | **no** (no hay qué elegir) | sí | sí |
| Costo del hardware | bajo | medio | alto (memoria asociativa) |
| Misses por conflicto | muchos | pocos | ninguno |

: Comparación de las tres correspondencias. "Ventajas de la asociativa por conjuntos frente a la directa" (Examen 07/2012): más de un lugar por bloque, menos conflictos, mejor hit rate y se puede elegir a quién reemplazar.

# Métodos para las preguntas con cuentas

## Método 1 · Partir la dirección en campos {#metodo-campos}

::: metodo

1. **Bits de dirección.** Si te dan el tamaño de memoria direccionable de a byte: log2(tamaño). Si te dan "CPU de n bits" sin más, la dirección es de n bits. Ojo con el 8086: **20 bits** (1 MB).
2. **BYTE** = log2(tamaño de línea). Si te dan la línea en palabras, pasala a bytes (4 palabras de 32 bits = 16 B).
3. **Líneas** L = caché / línea. Si te dan L y el tamaño, sacá la línea.
4. **Conjuntos** C = L / N. Índice = log2(C) bits. Directa: N = 1. Totalmente asociativa: no hay índice.
5. **TAG** = bits de dirección − índice − BYTE.
6. Dibujá la caja con los números de bit (por ejemplo, TAG 23–16 | LÍNEA 15–2 | BYTE 1–0) y **justificá** cada número.
:::

**Ejemplo resuelto 1 (Práctico 11 Ej. 3).** Direcciones de 20 bits, caché de 4 KB, 256 líneas.

```text
línea   = 4 KB / 256 = 2^12 / 2^8 = 2^4 = 16 B   →  BYTE = 4 bits
a) directa:        256 líneas = 2^8              →  TAG 8 | LÍNEA 8 | BYTE 4
b) total. asoc.:   sin índice                    →  TAG 16 | BYTE 4
c) 2 vías:         256 / 2 = 128 = 2^7 conjuntos →  TAG 9 | CONJUNTO 7 | BYTE 4
```

**Ejemplo resuelto 2 (Práctico 11 Ej. 4).** Direcciones de 32 bits, caché de 32 KB de 4 vías, líneas de 4 palabras de 32 bits. ¿Dónde va la palabra de la dirección `0xABCDE8F8`?

```text
línea      = 4 × 4 B = 16 B = 2^4          →  BYTE = 4 bits (2 de palabra + 2 de byte)
líneas     = 32 KB / 16 B = 2^15 / 2^4 = 2^11 = 2048
conjuntos  = 2048 / 4 = 512 = 2^9          →  CONJUNTO = 9 bits
TAG        = 32 − 9 − 4 = 19 bits          →  TAG 31–13 | CONJUNTO 12–4 | BYTE 3–0

0xABCDE8F8 = …1110 1000 1111 1000
BYTE      = 0x8   → la palabra 2 de la línea (bytes 8 a 11)
CONJUNTO  = (0xABCDE8F8 >> 4) & 0x1FF = 0x8F = 143
TAG       = 0xABCDE8F8 >> 13 = 0x55E6F
```

La palabra va en el **conjunto 143**, en **cualquiera de sus 4 líneas** (la elige el algoritmo de sustitución), con tag `0x55E6F`, como palabra 2 de la línea.

::: ojo
**Errores típicos.** (1) Usar el tamaño de la **caché** para el BYTE: el BYTE depende solo del tamaño de **línea**. (2) En N vías, usar la cantidad de **líneas** para el índice en vez de la de **conjuntos**. (3) "Procesador de 32 bits que accede a nivel de palabras" (Examen 07/2025): el campo de abajo es **palabra**, no byte; con líneas de 128 B y palabras de 4 B son 32 palabras, 5 bits. (4) Con memoria de 2 GB la dirección es de **31 bits**, aunque la CPU sea de 32 (Examen 07/2026).
:::

## Método 2 · Al revés: de los campos a la caché {#metodo-reves}

::: metodo

1. BYTE de b bits → línea de 2^b bytes.
2. Índice de i bits → 2^i conjuntos (o líneas, en directa).
3. Vías: te las dan, o se deducen ("cada línea del conjunto tiene 25 % de probabilidad de ser reemplazada" = 4 líneas por conjunto).
4. Líneas = conjuntos × vías. Capacidad = líneas × tamaño de línea.
5. Bits de dirección = TAG + índice + BYTE.
:::

**Ejemplo resuelto 3 (Segundo parcial 2022, P1).** Caché de 4 vías con dirección TAG (16) | SET (10) | BYTE (10).

```text
BYTE 10 bits   →  líneas de 2^10 B = 1 KB
SET 10 bits    →  2^10 conjuntos
4 vías         →  2^10 × 2^2 = 2^12 = 4096 líneas
capacidad      =  2^12 × 2^10 = 2^22 B = 4 MB        (dirección de 16 + 10 + 10 = 36 bits)
```

## Método 3 · Seguir una lista de accesos {#metodo-traza}

::: metodo

1. Partí cada dirección en TAG | índice | BYTE (en hexadecimal suele alcanzar con mirar los últimos dígitos).
2. Armá una tabla: dirección, TAG, índice, resultado, estado del conjunto después.
3. Para cada acceso: ¿en ese conjunto hay una línea válida con ese TAG? Sí → **hit**. No → **miss**: el bloque entra en una línea libre o, si no hay, en la que diga el algoritmo de sustitución.
4. Acordate: dos direcciones del **mismo bloque** (mismo TAG y mismo índice, distinto BYTE) dan hit la segunda vez. Las instrucciones que no acceden a memoria (por ejemplo `MUL R1,R2`) no cuentan.
5. Hit rate = hits / accesos.
:::

**Ejemplo resuelto 4 (presentación del Práctico 11).** CPU con direcciones de 24 bits, caché directa de 128 KB con líneas de 64 B, inicialmente vacía. Lecturas: `0xA52512`, `0xA52516`, `0xA52552`, `0xA52562`, `0xA52512`.

```text
BYTE  = log2(64) = 6 bits
LÍNEA = 128 KB / 64 B = 2^17 / 2^6 = 2^11 líneas → 11 bits
TAG   = 24 − 11 − 6 = 7 bits
```

| Dirección | TAG | LÍNEA | BYTE | Resultado |
|---|---|---|---|---|
| `0xA52512` | `0x52` | `0x494` | `0x12` | **miss** (caché vacía): entra el bloque `0xA52500–0xA5253F` |
| `0xA52516` | `0x52` | `0x494` | `0x16` | **hit** (mismo bloque) |
| `0xA52552` | `0x52` | `0x495` | `0x12` | **miss** (otra línea, vacía) |
| `0xA52562` | `0x52` | `0x495` | `0x22` | **hit** |
| `0xA52512` | `0x52` | `0x494` | `0x12` | **hit** (nadie la reemplazó) |

: Hit rate = **3/5**. Con totalmente asociativa da lo mismo: no hubo ningún reemplazo, todos los misses fueron "en frío", y esos no dependen de la correspondencia. (Verificado con el simulador.)

**Ejemplo resuelto 5 (Taller 11 Ej. 2b): accesos que reemplazan un bloque.** CPU de 26 bits, caché de 32 KB con 512 líneas, 4 vías, FIFO. Se accedió a `0x1234567`. ¿Qué accesos hacen que el último reemplace ese bloque?

```text
línea = 32 KB / 512 = 64 B → BYTE 6 bits;  512 / 4 = 128 conjuntos → CONJUNTO 7 bits;  TAG = 26 − 7 − 6 = 13
0x1234567 → TAG 0x91A, CONJUNTO 0x15, BYTE 0x27
mismo conjunto, otro TAG: sumar múltiplos de 128 × 64 B = 8 KB = 0x2000
```

Con 4 vías, el conjunto 0x15 tiene lugar para 4 bloques. Hacen falta **4 bloques nuevos** de ese conjunto: `0x1236567`, `0x1238567`, `0x123A567`, `0x123C567`. Los tres primeros ocupan las vías libres y el cuarto **reemplaza** a `0x1234567`, el primero que entró (FIFO). Con FIFO esto pasa **aunque** se vuelva a leer `0x1234567` en el medio; con LRU no, porque ese acceso lo vuelve el más reciente. (Resolución propia, verificada con el simulador; el taller no tiene solución oficial en el repositorio.)

## Método 4 · Hit rate de un recorrido de arreglos {#metodo-arreglos}

::: metodo

1. ¿Cuántos **elementos entran en una línea**? = tamaño de línea / tamaño del elemento (`short` 2 B, `int` 4 B en el curso salvo que digan otra cosa).
2. ¿El recorrido va **en el orden de memoria** (por filas en C) o salta?
3. Recorrido en orden, y nada pisa la línea antes de terminarla: **1 miss por línea**, hit rate = 1 − 1 / (accesos por línea). Si cada elemento se lee y se escribe (`a[i] = a[i] * 2`), son 2 accesos por elemento.
4. Si hay **varios arreglos** a la vez, fijate si sus bloques **caen en la misma línea o conjunto** (direcciones separadas por un múltiplo del tamaño de la caché en directa, o de C × línea en N vías). Si se pisan, cada acceso puede ser miss.
5. Si salta (por columnas), mirá si la caché puede guardar todas las líneas que se usan antes de volver a ellas.
:::

**Ejemplo resuelto 6 (Taller 11 Ej. 2c).** Misma caché que el ejemplo 5. `int a[2048]` desde la dirección 0 y `for (i = 0; i < 2048; i++) a[i] = a[i] * 2;` con `int` de 32 bits.

```text
elementos por línea = 64 B / 4 B = 16 ints → 32 accesos por línea (16 lecturas + 16 escrituras)
por línea: 1 miss (la lectura de su primer elemento) y 31 hits
hit rate = 31/32 ≈ 96,9 %
el arreglo ocupa 2048 × 4 B = 8 KB = 128 líneas < 512 → con la caché vacía, 0 reemplazos
```

(Resolución propia, verificada con el simulador.)

**Ejemplo resuelto 7 (Práctico 11 Ej. 5, el de OpenFING).** Computador de 32 bits, caché **directa** de 128 KB con líneas de 32 B. Matrices `a`, `b`, `c` de 512 × 512 enteros de **16 bits**, guardadas por filas, una a continuación de la otra, `a` desde `0x00100000`. Código: `for i, for j: c[i][j] = a[i][j] + b[i][j];`.

a) **Campos.** BYTE = log2(32) = 5 bits; líneas = 2^17 / 2^5 = 2^12 → LÍNEA 12 bits; TAG = 32 − 12 − 5 = **15 bits**.

b) **Hit rate.** Cada matriz ocupa 512 × 512 × 2 B = 512 KB = **4 veces la caché**. Entonces `a[i][j]`, `b[i][j]` y `c[i][j]` están separados por un múltiplo de 128 KB: caen en **la misma línea** con distinto TAG. Orden de accesos en cada vuelta: leer `a[i][j]`, leer `b[i][j]`, escribir `c[i][j]` (la escritura también es un acceso). Cada uno saca al anterior de la línea: **todos son miss, hit rate = 0**.

c) **Por columnas, o guardando por columnas.** Sigue en 0: el problema no es el orden del recorrido sino que los tres bloques se pisan en la misma línea. (Recorrer por columnas con las matrices guardadas por filas además rompe la localidad espacial.)

d) **Diseño que lo arregla sin encarecer mucho la búsqueda:** asociativa por conjuntos de **4 vías** (alcanzarían 3 vías: un lugar para cada matriz; con 2 vías y LRU sigue en 0). Con 4 vías, el conjunto guarda los tres bloques a la vez. En cada línea entran 32 / 2 = 16 enteros: por cada bloque, 1 miss y 15 hits, **hit rate = 15/16 ≈ 93,8 %**.

::: docente
**El mismo ejercicio en OpenFING (2020).** El docente lo resolvió con enteros de **4 bytes** (la letra de 2020 no decía el tamaño): ahí entran 8 enteros por línea y el resultado de la parte d) es **7/8 = 87,5 %**. La letra de 2026 dice "enteros de 16 bits": 16 por línea, 15/16. El razonamiento es el mismo: "por cada miss se carga un bloque con 8 enteros, propiciando 7 hits posteriores". [OF-P11 2020, 01:10:40–01:17:58]
:::

# Algoritmos de sustitución {#sustitucion}

Cuando hay un miss y hay que traer un bloque, **si existe más de una línea posible** hay que elegir cuál ocupar (y, si están todas ocupadas, a quién sacar) [N19 p. 17].

- En **directa no existe** el problema: hay una sola línea posible.
- En **totalmente asociativa** y **asociativa por conjuntos** sí: hay que definir cómo se elige.
- Tienen que poder implementarse **en hardware**: no pueden empeorar el rendimiento [N19 p. 17].

| Algoritmo | Saca a… | Implementación en hardware |
|---|---|---|
| **LRU** (*Least Recently Used*) | la línea cuyo bloque fue **accedido hace más tiempo** | en 2 vías, un **bit de uso** por línea que marca cuál se usó último; en cada acceso al conjunto se actualizan los bits de las dos líneas |
| **FIFO** (*First In First Out*) | la línea con el bloque que **entró primero**, sin importar si se usó ni cuántas veces | **buffer circular**: un puntero por conjunto que señala la próxima víctima y avanza en cada reemplazo |
| **LFU** (*Least Frequently Used*) | la línea cuyo bloque fue **accedido menos veces** | un **contador** por línea |
| **Random** | una línea **al azar** | en realidad **pseudoaleatoria** |

: Algoritmos de sustitución [N19 p. 17].

**Ejemplo (LRU frente a FIFO).** Conjunto de 2 vías, vacío, accesos a los bloques A, B, A, C (los tres del mismo conjunto):

| Acceso | Resultado | Con LRU queda | Con FIFO queda |
|---|---|---|---|
| A | miss | A | A |
| B | miss | A, B | A, B |
| A | hit | A (más reciente), B | A, B (el orden de llegada no cambia) |
| C | miss, reemplaza | **sale B** → A, C | **sale A** → B, C |

: Verificado con el simulador.

::: docente
**Cómo se hace un "random" en hardware.** No se genera un número aleatorio: se usan contadores que se incrementan o resetean con condiciones "medio inesperadas" de la CPU o de los buses, y se toma el valor módulo N (la cantidad de vías). Por eso es pseudoaleatorio. [C22 01:56:13–02:01:14]
:::

::: libro
**Cuál conviene.** Stallings: LRU es "probablemente el más efectivo" y el más popular por lo simple de implementar; en totalmente asociativa se puede llevar una lista de índices donde la línea usada pasa al frente y la víctima es la del fondo. Estudios de simulación muestran que **random** rinde **apenas peor** que los basados en uso. [Stallings §4.3, p. 136]
:::

::: ojo
**Respuesta completa a "¿cuándo se usa un algoritmo de sustitución?"** (Examen 12/2019): cuando ocurre un **miss** y el conjunto que le corresponde al bloque tiene **todas sus líneas ocupadas**. Es necesario en **N vías** y en **totalmente asociativa** (que es un único conjunto con todas las líneas). En **directa** no se usa. Y en el Práctico 11 (a): para la directa la respuesta a "¿qué políticas de reemplazo son aplicables?" es **ninguna**.
:::

# Política de escritura {#escritura}

Hasta acá todo fue lectura. Cuando la CPU **escribe** y el dato **está en la caché** (hit de escritura), hay dos estrategias [N19 p. 11]:

| | **Write-through** | **Write-back** |
|---|---|---|
| Qué hace en un hit de escritura | escribe **en la caché y en la memoria principal** | escribe **solo en la caché** |
| Cuándo se actualiza la memoria | siempre, en cada escritura | cuando el bloque se **reemplaza**, si fue modificado |
| Qué necesita | nada extra | un **bit de modificado (*dirty*)** por línea: solo se escribe en memoria el bloque con D = 1 |
| Tiempo de escritura | el de la memoria principal: "no me sirvió de mucho haber tenido el hit" | el de la caché |
| Uso del bus | se usa en **cada** escritura, pero se manda **solo el dato** escrito | se usa solo al reemplazar un bloque modificado, pero se manda el **bloque entero** |
| Consistencia memoria–caché | **mayor**: la memoria siempre está al día | la caché puede tener la versión nueva por mucho tiempo y la memoria una vieja |
| Coherencia | más simple | más compleja (capítulo siguiente) |

: Write-through y write-back [N19 pp. 11 y 18; C22 01:05:29–01:15:32; C14 02:06:13–02:11:16; Stallings §4.3, pp. 136–137]. Las filas "uso del bus" y "consistencia" son la comparación que pidió el Examen 12/2025.

La Nota resume: write-back **rinde mejor** en escritura, pero tiene que resolver si hay que actualizar la memoria al reemplazar una línea (si el bloque cambió desde que vino) y tiene más trabajo para mantener la **coherencia** [N19 p. 11].

::: docente
**El dirty bit, en la clase de 2014.** "Hay una técnica de write-back mejorado que usa el *dirty bit*, o bit de suciedad: un bit adicional que indica si esa línea fue modificada. Si voy a reemplazar una línea no modificada, no la escribo." Cualquier escritura en la línea prende el bit, para forzar la escritura en memoria cuando sea reemplazada. [C14 02:06:13–02:11:16]
:::

::: libro
**¿Cuántas escrituras hacen que convenga write-back?** Stallings (Ejemplo 4.3): líneas de 32 B y memoria que tarda 30 ns por palabra de 4 B. Write-back escribe cada línea sucia una vez, al reemplazarla: 8 × 30 = 240 ns. Write-through paga 30 ns por cada escritura. Si una línea se escribe **más de 8 veces** antes de salir, conviene write-back. También dice que alrededor del **15 %** de las referencias a memoria son escrituras (Mano: entre 10 y 30 %). [Stallings §4.3, p. 137; Mano §12-5, p. 471]
:::

::: libro
**¿Y si la escritura da miss?** (complementario: la Nota no lo trata). Bryant y O'Hallaron: con **write-allocate** se trae el bloque a la caché y después se escribe (aprovecha la localidad de las escrituras); con **no-write-allocate** se escribe directo en el nivel de abajo sin traer el bloque. Lo típico es write-back con write-allocate y write-through con no-write-allocate. [CSAPP §6.4.5, pp. 666–667] En los ejercicios del curso se toma la escritura como un acceso más que trae el bloque si falla (Práctico 11, nota: "la escritura de una variable en memoria es un acceso a memoria").
:::

## Lectura completa con write-back {#lectura-completa}

Es la pregunta 3 del segundo parcial 2024: "caché asociativa de dos vías con write-back; describa el proceso completo y todos los casos, desde que se inicia una lectura hasta que el dato queda disponible para la CPU". La solución oficial tiene estos pasos:

1. Se inicia la lectura de una dirección.
2. Se separan **TAG**, **conjunto** y **byte** (desplazamiento).
3. Se va al conjunto y se comparan los **tags de sus dos líneas** con el TAG de la dirección.
4. **Hit:** se extrae el dato de la línea que coincidió, usando el desplazamiento.
5. **Miss:** se lee de memoria el **bloque** que tiene el dato y se aplica la **política de reemplazo** para elegir en cuál de las dos líneas del conjunto se guarda. **Como es write-back, si la línea elegida fue modificada, primero se copia su contenido a memoria principal.** Después se guarda el bloque nuevo.
6. Con el desplazamiento se obtiene el dato y se entrega a la CPU.

[Parcial 11/2024, solución oficial P3] Para que quede completa, conviene nombrar los bits: la línea tiene que ser **válida** para que haya hit; si alguna de las dos está libre (V = 0) no hace falta reemplazar; el bit **dirty** dice si hay que copiar a memoria; el bloque nuevo queda con V = 1 y D = 0. El diagrama de flujo del capítulo de la caché tiene todos los casos.

# Varios niveles y tipos de caché {#niveles}

Con dos niveles de caché, el miss penalty de L1 es el tiempo promedio de acceso de **lo que está abajo**, que a su vez tiene su propia fórmula:

```text
TPAM = HitTime_L1 + MissRate_L1 × (HitTime_L2 + MissRate_L2 × MissPenalty_RAM)
```

Es la respuesta oficial del Examen 02/2020 (P4). MissRate_L2 es la tasa de fallos **de los accesos que llegan a L2** (los que fallaron en L1).

**Ejemplo con números redondos** (propio): hit time L1 = 1 ns, miss rate L1 = 10 %, hit time L2 = 10 ns, miss rate L2 = 20 %, memoria = 100 ns.

```text
TPAM = 1 + 0,1 × (10 + 0,2 × 100) = 1 + 0,1 × 30 = 4 ns
```

**Ejemplo resuelto 8 (Práctico 11 Ej. 6).** CPU de 16 bits con direcciones de 24 bits. L1 de 1 KB, 16 líneas, totalmente asociativa. Después se agrega una L2 de 32 KB, 128 líneas, 4 vías. Buses de 16 bits entre todos los niveles, a la misma frecuencia; cada nivel le pide **bloques** al de abajo.

```text
L1: línea = 1 KB / 16 = 64 B → TAG 18 | BYTE 6.      Un miss en L1 trae 64 B.
L2: línea = 32 KB / 128 = 256 B → BYTE 8;  128 / 4 = 32 conjuntos → CONJUNTO 5;  TAG = 24 − 5 − 8 = 11
```

![Lo que viaja entre niveles en el Práctico 11 Ej. 6. Con buses de 2 bytes, cada ciclo de bus mueve 2 bytes.](figuras/dos_niveles.svg)

| Caso | Bytes que viajan | Ciclos de bus |
|---|---|---|
| d) hit en L1 | 2 B (una palabra) entre CPU y L1 | 1 |
| e) miss en L1, hit en L2 | 64 B (una línea de L1) entre L2 y L1 | 32 |
| f) miss en L1 y en L2 | 256 B (una línea de L2) entre RAM y L2 | 128 (y después los 32 de L2 a L1) |

: Resolución propia; el práctico no tiene solución oficial en el repositorio.

**Ejemplo resuelto 9 (Taller 11 Ej. 2d): AMAT.** Para el recorrido del ejemplo 6 (31 hits de cada 32 accesos), con hit time 10 ns, traer un bloque 1 µs y escribir un bloque 2 µs:

```text
i)  write-back, todas las líneas empiezan sucias: cada miss escribe un bloque y trae otro = 2 + 1 = 3 µs
    AMAT = 10 ns + (1/32) × 3000 ns = 10 + 93,75 = 103,75 ns
ii) write-through, cada escritura tarda 100 ns (va a memoria). Por cada línea hay
    16 lecturas de 10 ns, una de ellas con 1 µs extra por el miss, y 16 escrituras de 100 ns:
    AMAT = (16 × 10 + 1000 + 16 × 100) / 32 = 2760 / 32 = 86,25 ns
```

(Resolución propia con los supuestos escritos arriba; el taller no tiene solución oficial en el repositorio. Si en el examen te dan otros supuestos, cambian los números pero no el método: promediar el tiempo de **todos** los accesos.)

::: libro
**Por qué más niveles, y caché unificada o separada.** Stallings: una caché en el mismo chip evita el bus externo y es mucho más rápida; si L1 falla y no hay L2, hay que ir a la DRAM por el bus lento. Hoy L2 y L3 suelen estar en el chip. La L2 casi no aumenta los hits totales hasta que es por lo menos el doble que L1. **Unificada** (instrucciones y datos juntos): mejor hit rate para un mismo tamaño y un solo diseño. **Separada** (L1 de instrucciones y L1 de datos): elimina la competencia entre la búsqueda de instrucciones y la ejecución, clave con **pipeline** y en superescalares; es la tendencia. [Stallings §4.3, pp. 138–140]
:::

# Coherencia de la caché {#coherencia}

## El problema

El contenido de la caché y el de la memoria principal tienen que estar **sincronizados en todo momento**. Cuando alguna situación puede hacer **perder ese sincronismo**, aparece el **problema de la coherencia** [N19 p. 18].

::: docente
**Por qué con una sola CPU no hay problema.** Mientras **solo la CPU** accede a la memoria, aunque haya dos copias (con write-back, la de memoria vieja), no hay inconsistencia lógica: se arregla sola al reemplazar. El problema aparece cuando **otro agente** accede a la memoria: el **DMA** y los **multiprocesadores**, "dos situaciones muy comunes en las computadoras modernas". [C22 01:56:13–02:06:17]
:::

![El agente que escribe en memoria por fuera de la CPU deja vieja la copia de la caché. El controlador de caché mira el bus (bus snooping) para enterarse [N19 p. 18].](figuras/coherencia.svg)

## Las tres situaciones y sus soluciones

| Situación | Qué pasa | Solución |
|---|---|---|
| **DMA con write-through** | la memoria siempre está al día respecto a la CPU, pero si el **DMA escribe** en memoria un bloque que también está en la caché, la caché queda **vieja** | **invalidar** la línea: el próximo acceso de la CPU da miss y trae el bloque nuevo. La caché se entera mirando el bus: **bus snooping** |
| **DMA con write-back** | la caché está des-sincronizada **a propósito** (la CPU escribe solo en la caché). Hay problema si el DMA **lee o escribe** un bloque cacheado | **DMA lee**: se **detiene el DMA**, se actualiza la memoria con la línea (si cambió) y sigue. **DMA escribe**: se **invalida** la línea, como en write-through |
| **Multiprocesador** con memoria compartida | los mismos problemas que con el DMA (una CPU lee o escribe bloques que están en la caché de otra) y se resuelven igual. **Además**, con write-back el **mismo bloque puede estar en varias cachés**: si una CPU lo modifica en su caché, las copias de las otras quedan viejas | más compleja: no alcanza con mirar el bus de memoria; hace falta un **monitoreo cruzado** entre las cachés de todos los procesadores |

: Coherencia [N19 p. 18]. Es la respuesta a "defina el problema de coherencia e indique tres situaciones" (Examen 02/2019) y a "¿cómo se resuelve con DMA y write-back?".

::: docente
**DMA en dos líneas.** El DMA mueve grandes volúmenes entre la E/S y la memoria **sin la CPU**: toma el control del bus y lee el registro del controlador de E/S mientras escribe en memoria, en un solo ciclo. Sin DMA, la CPU tendría que hacer un `IN` y un `MOV` por cada byte de un sector de disco. [C22 02:01:15–02:06:17]
:::

::: docente
**Por qué el multiprocesador con write-back no escala.** Si la CPU 1 escribe en su caché (write-back) un bloque que también está en la caché de la CPU 2, **por el bus de memoria no pasa nada**: el snooping de la CPU 2 no ve la escritura. Habría que mirar el bus entre la CPU 1 y **su** caché. Con n CPUs, cada una tiene que mirar n − 1 buses: la complejidad crece con la cantidad de núcleos, y por eso los multinúcleo no tienen muchos núcleos. Con write-through alcanza con mirar siempre un solo bus, el de memoria. [C22 02:11:20–02:19:34]
:::

::: ojo
**¿Persiste el problema con write-through en un multiprocesador?** (Examen 12/2013). **Sí.** La memoria queda al día, pero si la CPU B ya tenía el bloque en su caché, da **hit** y lee el dato viejo. La diferencia es que ahora el problema es igual al del DMA, y se resuelve igual: B ve la escritura en el bus de memoria e invalida su línea. Con write-back es peor: B lee mal tanto si da hit (su copia está vieja) como si da miss (la memoria también está vieja).
:::

::: ojo
**"Poner en 1 el dirty bit" no es invalidar.** En la clase de 2022 el docente dijo que, al detectar una escritura del DMA, el controlador de caché "pone en 1 el dirty bit" para marcar la línea desactualizada [C22 02:06:20]. La Nota dice **invalidar** la entrada [N19 p. 18] y en la clase de 2014 el docente dijo "inhabilita la línea" [C14 02:11:16]. El bit que dice si la línea vale es el **bit de válido** (se pone en **0**); el dirty bit dice si la caché tiene una versión **más nueva** que la memoria, que es justo lo contrario. En el examen: **"se invalida la línea"**.
:::

::: libro
**Otras soluciones que nombra Stallings.** (1) *Bus watching* con write-through: cada controlador mira las líneas de dirección y, si otro maestro del bus escribe una posición que tiene cacheada, **invalida** esa entrada (es el snooping de la Nota). (2) **Transparencia por hardware**: hardware extra que propaga cada escritura a la memoria y a todas las cachés que tengan esa palabra. (3) **Memoria no cacheable**: la parte compartida nunca se copia en caché, todos sus accesos son miss. El protocolo MESI se ve en el cap. 17. [Stallings §4.3, p. 137; §17.3, p. 640]
:::

# Memoria virtual (lo justo) {#memoria-virtual}

La Nota 19 solo la nombra: entre la memoria principal y el disco, la localidad la aplica **el sistema operativo** con la **memoria virtual** [N19 p. 4]. Pero el Examen 02/2012 (P3b) preguntó "¿de qué forma se logra que el espacio de direccionamiento virtual sea mayor al físico?".

| Idea | Qué decir |
|---|---|
| Qué es | el programa usa **direcciones virtuales** como si tuviera una memoria enorme; el hardware las traduce dinámicamente a **direcciones físicas** de la memoria principal con una tabla de correspondencia |
| Cómo el virtual puede ser mayor | **parte** del espacio virtual se guarda en el **disco** (memoria secundaria) y se lleva a memoria principal solo lo que se necesita; el sistema gestiona qué partes están en el espacio físico en cada momento |
| Con qué se hace | **paginado**: el espacio se divide en páginas que suben y bajan entre el disco y la memoria |
| Relación con la caché | es la misma idea un nivel más abajo: la memoria principal hace de "caché" del disco |

: [Solución oficial del Examen 02/2012 P3b; Mano §12-6, pp. 471–473; C22 00:20:10–00:30:08]

::: docente
**Se ve en Sistemas Operativos.** "Los sistemas operativos, ustedes van a ver el año que viene, implementan el concepto de memoria virtual, por lo cual las computadoras hoy están ejecutando programas que, si uno suma la ocupación de memoria de cada uno, supera la memoria física disponible. Y eso lo hace con un sistema que se llama paginado." Paginado y caché buscan el mismo compromiso entre costo y velocidad, y se basan en el mismo principio de localidad. [C22 00:20:10–00:30:08]
:::

::: libro
**En los libros.** Mano (§12-6): espacio de direcciones (virtual) frente a espacio de memoria (físico), traducción por tabla de páginas. Bryant y O'Hallaron dedican el capítulo 9 entero (p. 837) y recomiendan pensar las cachés como write-back con write-allocate; dicen que la memoria virtual usa **write-back siempre**, por lo lento del disco [CSAPP §6.4.5, p. 667]. Para el examen alcanza con la tabla de arriba.
:::
