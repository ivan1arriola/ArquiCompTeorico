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
