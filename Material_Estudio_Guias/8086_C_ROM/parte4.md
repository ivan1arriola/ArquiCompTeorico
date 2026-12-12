# Memorias ROM

## Bloques combinatorios de las Notas

La Nota 05 (§5.7) presenta "bloques constructivos": circuitos combinatorios que se usan como piezas de diseños más grandes y que existen como circuitos integrados. Son las piezas con las que se arman los bancos de ROM.

### Decodificador

**N entradas, 2^N salidas.** Todas las salidas están en 0 salvo la que corresponde al número binario de la entrada [N05, §5.7.1].

![Decodificador de 3 a 8. A es el bit más significativo.](figuras/decodificador.svg)

| A | B | C | Y7 | Y6 | Y5 | Y4 | Y3 | Y2 | Y1 | Y0 |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **1** |
| 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | **1** | 0 |
| 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | **1** | 0 | 0 |
| 0 | 1 | 1 | 0 | 0 | 0 | 0 | **1** | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 | 0 | 0 | **1** | 0 | 0 | 0 | 0 |
| 1 | 0 | 1 | 0 | 0 | **1** | 0 | 0 | 0 | 0 | 0 |
| 1 | 1 | 0 | 0 | **1** | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 1 | 1 | **1** | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

: Tabla de verdad del decodificador 3→8 [N05].

- Por dentro: una **AND por salida**, cada una con las entradas o sus negaciones (`Y5 = A·B'·C`).
- En la práctica viene con **lógica negativa** (todas en 1 salvo la elegida) y con entradas de habilitación, funcionando como demultiplexor [N05].
- **Para qué sirve en memorias:** elegir **cuál** de varios chips se activa a partir de los bits altos de la dirección (va a sus `CS` u `OE`).

### Multiplexor

**N entradas de control + 2^N entradas de datos, 1 salida.** La salida `Y` toma el valor de la entrada `D` cuyo índice es el número formado por las entradas de control [N05, §5.7.2].

![Multiplexor de 8 a 1. A, B y C son las entradas de control.](figuras/multiplexor.svg)

| A | B | C | Y |
|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | D0 |
| 0 | 0 | 1 | D1 |
| 0 | 1 | 0 | D2 |
| … | … | … | … |
| 1 | 1 | 1 | D7 |

: Tabla resumida del multiplexor 8→1 [N05].

- El nombre viene de **TDM** (*Time Division Multiplexing*): variando el control en el tiempo, varios subcanales comparten un canal [N05].
- **Implementa cualquier función** de N variables: se ponen las variables en el control y en cada `Di` el valor (0 o 1) de la función para esa combinación. Las Notas lo muestran con la función **Mayoría(a, b, c)**: `D0 = D1 = D2 = D4 = 0` y `D3 = D5 = D6 = D7 = 1` [N05].
- El circuito integrado 74251 tiene además salida triestado (entrada `G`) y salida negada `W` [N05].

El multiplexor más usado en los bancos de ROM es el de **2 a 1**:

![Multiplexor 2→1 con compuertas: si S = 0 pasa D0, si S = 1 pasa D1.](figuras/mux2_compuertas.svg)

Un **4MUX2x1** (cuádruple multiplexor de 2 a 1) son **cuatro** multiplexores 2→1 independientes **con la misma línea de selección** [N06, §6.6.2]. Para elegir entre dos datos de 8 bits hacen falta 8 multiplexores 2→1 (dos 4MUX2x1).

### Demultiplexor

Lo inverso del multiplexor: **1 entrada de datos `G`, N de control, 2^N salidas.** La salida elegida copia `G`; las demás valen 0 [N05, §5.7.3].

![Demultiplexor de 1 a 8.](figuras/demultiplexor.svg)

| A | B | C | Y7 | … | Y1 | Y0 |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 | … | 0 | **G** |
| 0 | 0 | 1 | 0 | … | **G** | 0 |
| … | … | … | … | … | … | … |
| 1 | 1 | 1 | **G** | … | 0 | 0 |

: Tabla del demultiplexor: es la del decodificador con `G` en lugar de 1 [N05].

- Con `G = 1`, un demultiplexor **es** un decodificador. Por eso no se fabrican decodificadores "puros": por ejemplo el **74138** es un demultiplexor con salidas negadas y dos entradas de habilitación negadas más (en AND con la directa) [N05].

### Buffer triestado

Una salida triestado tiene **tres** estados: 0, 1 y **Z** (alta impedancia: como si estuviera desconectada). Una entrada de control **OE** (*Output Enable*) decide [N06, §6.8]:

![Buffer triestado directo e inversor.](figuras/triestado.svg)

| OE | E | S (directo) | S (inversor) |
|:-:|:-:|:-:|:-:|
| 0 | x | **Z** | **Z** |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 0 |

: Con OE = 0 la salida "se suelta" del cable.

**Para qué sirve:** unir salidas en un mismo cable (OR "cableado") sin cortocircuito, siempre que **a lo sumo una** tenga OE = 1. Unir dos salidas comunes (0 y 1 a la vez) es un cortocircuito que puede dañarlas [N06, §6.8].

### Sumador completo

Suma dos bits `a` y `b` más el acarreo de entrada `cin`; da la suma `S` y el acarreo `cout` [N05, §5.7.4]:

```text
S    = a ⊕ b ⊕ cin
cout = a·b + (a ⊕ b)·cin           (equivale a a·b + a·cin + b·cin: la función Mayoría)
```

Conectando **n** sumadores en cascada (el `cout` de uno al `cin` del siguiente) se suma en n bits. La versión con XOR tiene menos compuertas pero un nivel más, y eso aumenta el **tiempo de propagación** [N05, §§5.7.4–5.8].

## La ROM

### Qué es

Una ROM (*Read Only Memory*) es un **circuito combinatorio** con **m entradas** (dirección `A0 … Am−1`) y **n salidas** (datos `D0 … Dn−1`) [N06, §§6.1–6.2].

![Símbolo de una ROM de 2ᵐ palabras de n bits.](figuras/rom_simbolo.svg)

- Su tabla de verdad tiene **2^m filas**. Mirada de otra forma, es un **arreglo de 2^m palabras de n bits**: la dirección es el índice y la salida es el contenido.
- El contenido es **fijo**: por eso es de solo lectura.
- Con una ROM se implementa **cualquier función** de m variables y n salidas: basta con grabar en cada posición el valor de la función en ese punto [N06, §6.2].

![Circuito interno: un decodificador elige la palabra y cada salida junta las palabras que tienen un 1 en esa columna.](figuras/rom_interno.svg)

Por dentro, el fabricante fija cada bit `Dij` conectando la entrada de la compuerta a tierra (0) o a Vcc (1) [N06, §6.3].

### Variantes

| Tipo | Se graba | Se borra | Uso típico (según la Nota) |
|---|---|---|---|
| **ROM** | en la fábrica | no | circuito combinatorio, programas que no cambian |
| **PROM** (*Programmable*) | una vez, con un programador: se **queman fusibles** | no | — |
| **EPROM** (*Erasable*) | con un programador | con **luz ultravioleta** por una ventana, fuera del sistema | programas permanentes; hasta ~8 Mbit, palabras de 8 bits |
| **EEPROM** (*Electrically Erasable*) | eléctricamente | eléctricamente, **sin sacarla** del sistema, bit a bit o por palabra | datos de configuración; hasta ~128 Kbit |
| **Flash** | eléctricamente | eléctricamente y **rápido** | almacenamiento masivo (memorias USB); palabras de 8 o 16 bits |

: Variantes tecnológicas [N06, §6.4].

## Dimensionar una ROM

Una ROM se describe por su **capacidad** (en bits) y su **organización** (palabras × bits por palabra) [N06, §6.5]: por ejemplo, 8 Kbit pueden ser 1K × 8, 4K × 2 u 8K × 1.

::: metodo
1. **Entradas (m).** Sumá los bits de **todo** lo que la ROM recibe: cada operando, más los bits que eligen la operación o la representación. Con k operaciones hacen falta ⌈log₂ k⌉ bits.
2. **Salidas (n).** Los bits que necesita el resultado. Calculá el **rango** del resultado: por ejemplo, la suma de dos números de 8 bits va de 0 a 510 y necesita 9 bits; una cuenta de 0 a 16 necesita 5 bits.
3. **Palabras** = 2^m.
4. **Organización** = 2^m × n.
5. **Capacidad** = 2^m × n bits; en bytes, dividir entre 8.
6. Expresar con prefijos binarios: K = 2¹⁰, M = 2²⁰, G = 2³⁰.
:::

**Ejemplo (examen 23/07/2025, Problema 1).** Una ROM recibe un número de 14 bits y cuál de 4 representaciones usa (valor absoluto y signo, complemento a 1, complemento a 2, desplazamiento) y devuelve el opuesto.

```text
entradas : 2 bits de representación + 14 bits del número = 16      → 2¹⁶ = 64K palabras
salidas  : 14 bits (el opuesto)
organización : 64K × 14
capacidad    : 2¹⁶ × 14 bits = 896 Kbit = 112 KB
```

**Ejemplo (examen 15/12/2025, Problema 1).** Una ROM recibe dos tiras de 16 bits y devuelve su distancia de Hamming (cuántos bits difieren).

```text
entradas : 16 + 16 = 32                     → 2³² = 4G palabras
salidas  : la distancia va de 0 a 16 → 17 valores → 5 bits
organización : 4G × 5
capacidad    : 2³² × 5 bits = 20 Gbit = 2,5 GB
```

## Bancos de memoria

Cuando un solo chip no alcanza, se combinan varios en un **banco** [N06, §6.6]. Primero se cuenta cuántos hacen falta:

```text
cantidad de chips = capacidad pedida / capacidad de cada chip
```

y se confirma mirando la organización (cuántos en "ancho" y cuántos en "alto").

### Palabras más anchas (más bits de salida)

Cada chip aporta **una parte de los bits** de la salida. Las direcciones, `CS` y `OE` van **en paralelo** a todos [N06, §6.6.1].

![ROM 1K × 8 con dos ROM 1K × 4 (ejemplo de la Nota).](figuras/rom_ancho.svg)

### Más palabras (más bits de dirección)

Cada chip aporta **una parte del rango de direcciones**. Los bits bajos de la dirección van a todos; el bit (o los bits) más significativo **elige** qué chip se ve en la salida [N06, §6.6.2].

![ROM 2K × 8 con dos ROM 1K × 8 y multiplexores 2→1 manejados por A10 (ejemplo de la Nota).](figuras/rom_palabras_mux.svg)

| A10 | Direcciones | Chip que se ve |
|:-:|---|---|
| 0 | 0 … 1023 | el de arriba |
| 1 | 1024 … 2047 | el de abajo |

: Para 2^k chips en "alto" se usan k bits de selección y multiplexores de 2^k a 1 (o un decodificador sobre los `CS`/`OE`).

::: ojo
La Nota marca que esta ROM **no tiene la funcionalidad de OE** en la salida y por lo tanto está **incompleta**: los multiplexores siempre dan 0 o 1. Para que el banco se comporte como una ROM completa hay que agregar buffers triestado a la salida (ver más abajo) [N06, §§6.6.2 y 6.8.1].
:::

## Chip Select y Output Enable

### CS (Chip Select)

El `CS` mete **dentro del chip** las compuertas AND que en el banco anterior hacían de selector [N06, §6.7]:

| CS | Salidas |
|:-:|---|
| 1 | el contenido de la posición indicada por la dirección |
| 0 | **todas en 0**, sin importar la dirección ni el contenido (**modelo del curso**) |

: En ROMs modernas, CS = 0 lleva el chip a bajo consumo y las salidas se comportan como triestado; **para el curso se usa el modelo de salidas en 0** [N06, §6.7].

Con `CS`, el banco de más palabras se simplifica: `A10` va al `CS` de un chip y `A10'` al del otro; las salidas se juntan con **OR** (la que no está elegida da 0) [N06, §6.7.1].

![ROM 2K × 8 con CS: el chip no elegido da 0 y el OR deja pasar el elegido.](figuras/rom_palabras_cs.svg)

### OE (Output Enable)

Con salidas **triestado**, `OE = 0` deja las salidas en **Z** (alta impedancia) y `OE = 1` las conecta [N06, §6.8]. Así se pueden **unir directamente** las salidas de varios chips, sin OR, siempre que solo uno tenga `OE = 1` [N06, §6.8.1].

![ROM 2K × 8 con OE: las salidas se unen; el chip no elegido está en Z.](figuras/rom_palabras_oe.svg)

### CS frente a OE

| | `CS = 0` (con `OE = 1`) | `OE = 0` |
|---|---|---|
| Salidas | **0 lógico** (modelo del curso) | **Z**: alta impedancia, desconectadas |
| ¿Se pueden unir directo con otras salidas? | **no**: un 0 "pelea" con el 1 de otro chip; hace falta un **OR** | **sí**: es la idea del triestado |
| Para qué se usa | elegir el chip; ahorra las AND del selector | compartir un bus de datos entre varios chips |

: Diferencia entre CS y OE [N06, §§6.7–6.8].

**Agregar OE a un banco que no lo tiene.** Si la salida del banco sale de compuertas OR o de multiplexores, siempre vale 0 o 1, así que el banco no tiene OE. Se agrega un **buffer triestado** por bit a la salida, con el `OE` externo en su control [N06, §6.8.1]. La Nota deja como ejercicio ver por qué en ese diseño los `OE` de las ROM internas pueden ir directo a Vcc: la salida externa ya la controla el buffer.

## Reorganizar una ROM

A veces el problema da chips con una organización y pide otra. La clave es **conservar la capacidad** y cambiar cómo se reparten los bits entre dirección y datos.

### De palabras anchas a palabras angostas

Una ROM **1K × 16** tiene la misma capacidad que una **2K × 8** (16 Kbit). Para usarla como 2K × 8 se agrega **un bit de dirección** (`A10`) que elige **qué mitad** de la palabra de 16 bits sale, con **8 multiplexores 2→1**:

![ROM 1K × 16 usada como 2K × 8: A[9..0] elige la palabra y A10 elige el byte.](figuras/rom_reorg.svg)

| Dirección de la nueva ROM | A10 | A[9..0] | Sale |
|---|:-:|---|---|
| 0 … 1023 | 0 | la misma | byte bajo `D[7..0]` de la palabra |
| 1024 … 2047 | 1 | la misma | byte alto `D[15..8]` de la palabra |

: Una opción de reparto; también se puede usar `A0` como selector de byte (entonces las posiciones pares son los bytes bajos).

En general: de una ROM 2^m × (k·n) se obtiene una 2^(m + log₂k) × n agregando log₂ k bits de dirección y n multiplexores de k a 1.

::: ojo
Lo contrario (usar **una** ROM 2K × 8 como 1K × 16) **no** se puede con lógica combinatoria: harían falta dos palabras a la vez y la ROM entrega una por vez. Con **dos** ROM 2K × 8 sí: se ponen en paralelo (una aporta el byte bajo y la otra el alto) y se fija o se ignora un bit de dirección.
:::

### Ejemplo de examen: armar 64K × 14 con piezas distintas

**Examen 23/07/2025, Problema 1 a.** Con dos ROM 32K × 7, una 16K × 14 y una 8K × 28 hay que armar la 64K × 14 de la sección anterior. La solución oficial lo hace en tres pasos:

| Paso | Piezas | Resultado | Técnica |
|---:|---|---|---|
| 1 | dos 32K × 7 | 32K × 14 | más ancho: en paralelo, cada una aporta 7 bits |
| 2 | una 8K × 28 | 16K × 14 | reorganizar: un bit de dirección más elige la mitad de 14 bits (14 MUX 2→1) |
| 3 | 32K × 14 + 16K × 14 (paso 2) + 16K × 14 (dada) | 64K × 14 | más palabras: los bits altos eligen el chip |

: Capacidades: 2 × 32K × 7 + 16K × 14 + 8K × 28 = 448K + 224K + 224K = 896 Kbit, justo lo pedido. (La solución publicada escribe "64K x 64" en el paso 3; por las capacidades es 64K × 14.)

Una forma de conectar el paso 3, con chips de tamaños distintos: la de 32K cubre las direcciones con `A15 = 0`; las dos de 16K cubren `A15 = 1`, y entre ellas elige `A14`. Las direcciones internas son `A[14..0]` para la de 32K y `A[13..0]` para las de 16K.

## Cargar una ROM en C

El último ítem de un problema de ROM suele ser "escribir un programa en C que realice la carga de la ROM". Se modela la ROM como un **arreglo** con una posición por palabra.

::: metodo
1. **Declarar el arreglo** con un tipo que alcance para n bits de salida (`unsigned char` hasta 8, `unsigned short` hasta 16) y 2^m posiciones.
2. **Elegir el orden de los campos** en la dirección (cuál va en los bits altos). Escribilo como tabla: es parte de la respuesta.
3. **Recorrer todas las direcciones** `i = 0 … 2^m − 1` con una variable **lo bastante ancha** (para m = 32, `unsigned long long` o `uint64_t`).
4. **Separar los campos** de `i` con `>>` y `&` (§[Máscaras y corrimientos](#máscaras-y-corrimientos)).
5. **Calcular** el resultado; si hay un campo de operación, `if`/`switch` sobre él.
6. **Guardar** `ROM[i] = resultado & ((1 << n) − 1)`: enmascarar al ancho de la salida.
:::

### Ejemplo 1 · Opuesto en cuatro representaciones (examen 23/07/2025, Problema 1 b)

| Bits de `i` | 15 14 | 13 … 0 |
|---|---|---|
| Campo | `rep` (00 VA y signo, 01 C1, 10 C2, 11 desplazamiento) | `num` |

: Organización de la dirección según la solución oficial.

::: {.solucion etiqueta="Solución oficial, con tipos sin signo y una corrección en el caso 3 (verificada para las 4 × 2¹⁴ entradas)"}
```c
unsigned short ROM[1 << 16];                 // 64K palabras de 14 bits

void cargarRom() {
    unsigned short desp = 1 << 13;           // d = 2^13
    for (long i = 0; i < 65536; i++) {       // todas las direcciones
        unsigned short num = i & 0x3FFF;     // bits 13..0: el número
        unsigned char rep = i >> 14;         // bits 15..14: la representación
        switch (rep) {
        case 0:                              // valor absoluto y signo:
            ROM[i] = (num + 0x2000) & 0x3FFF;//   invertir el bit de signo (= num ^ 0x2000)
            break;
        case 1:                              // complemento a 1:
            ROM[i] = (~num) & 0x3FFF;        //   invertir todos los bits
            break;
        case 2:                              // complemento a 2:
            ROM[i] = (-num) & 0x3FFF;        //   opuesto y recortar a 14 bits
            break;
        case 3:                              // desplazamiento: num' = d − (num − d)
            ROM[i] = (desp - (num - desp)) & 0x3FFF;   // = 2d − num, recortado a 14 bits
            break;
        }
    }
}
```
:::

Corrección: la solución publicada no enmascara el caso 3; con `num = 0` da `0x4000`, que no entra en 14 bits. Con `& 0x3FFF` queda 0 (el opuesto de −8192 no es representable en 14 bits con desplazamiento 2¹³, igual que en complemento a 2).

### Ejemplo 2 · Distancia de Hamming (examen 15/12/2025, Problema 1 c)

| Bits de `i` | 31 … 16 | 15 … 0 |
|---|---|---|
| Campo | `num2` | `num1` |

::: {.solucion etiqueta="Solución oficial, con los tipos corregidos"}
```c
unsigned char ROM[1ULL << 32];               // 4G palabras de 5 bits (2^32 posiciones)

void cargaROM() {
    for (unsigned long long i = 0; i < (1ULL << 32); i++) {  // contador de más de 32 bits
        unsigned short num1 = i & 0xFFFF;    // tira de los bits 15..0
        unsigned short num2 = i >> 16;       // tira de los bits 31..16
        unsigned short dif = num1 ^ num2;    // 1 donde los bits difieren
        unsigned char cant = 0;
        for (char n = 0; n < 16; n++) {      // contar los unos de dif
            if (dif & (1 << n)) {
                cant++;
            }
        }
        ROM[i] = cant;                       // 0..16: entra en 5 bits
    }
}
```
:::

Corrección: la solución publicada escribe `long TAM_ROM = 1 << 32;`. Como `1` es `int`, `1 << 32` no da 2³² (es comportamiento no definido) y el bucle no recorre la ROM. Hay que usar `1ULL << 32` y un contador que llegue a 2³² (por ejemplo `unsigned long long`). Además, como `short` tiene signo, conviene `unsigned short` para `num1`, `num2` y el XOR.

### Ejemplo 3 · Un bit que elige la operación (propio, verificado)

ROM de 9 entradas: dos números de 4 bits y un bit que elige sumar o restar (módulo 16). Es el patrón de "un bit de la dirección selecciona la operación".

| Bits de `i` | 8 | 7 … 4 | 3 … 0 |
|---|---|---|---|
| Campo | `op` (1 suma, 0 resta) | `b` | `a` |

```c
unsigned char ROM[1 << 9];                   // 512 palabras de 4 bits

void cargar() {
    for (int i = 0; i < (1 << 9); i++) {
        unsigned char a  = i & 0xF;          // bits 3..0
        unsigned char b  = (i >> 4) & 0xF;   // bits 7..4
        unsigned char op = (i >> 8) & 1;     // bit 8: elige la operación
        if (op) {
            ROM[i] = (a + b) & 0xF;          // suma módulo 16
        } else {
            ROM[i] = (a - b) & 0xF;          // resta módulo 16
        }
    }
}
```

```text
i = 0x135 → op = 1, b = 3, a = 5 → 5 + 3 = 8
i = 0x035 → op = 0, b = 3, a = 5 → 5 − 3 = 2
i = 0x053 → op = 0, b = 5, a = 3 → 3 − 5 = −2 → 14 (módulo 16)
```

# Fuentes

| Sigla | Fuente | Ubicación en el repositorio |
|---|---|---|
| CART | Cartilla reducida Intel 8086/8088 del curso | `Material_Curso/Temario/11_Arquitectura_Intel_x86/cartillaIntel.pdf` |
| N8086-1 | Notas 8086, parte 1: ensamblador y memoria (2016) | `…/11_Arquitectura_Intel_x86/Notas_8086_Parte1_Ensamblador_y_Memoria_2016.pdf` |
| N8086-2 | Notas 8086, parte 2: funciones y datos (2016) | `…/Notas_8086_Parte2_Funciones_y_Datos_2016.pdf` |
| N8086-3 | Notas 8086, parte 3: interrupciones y DMA (2017) | `…/Notas_8086_Parte3_Interrupciones_y_DMA_2017.pdf` |
| N05 | Nota de Teórico 05, Circuitos combinatorios (2026, v5.1) | `Material_Curso/Temario/05_Circuitos_Combinatorios/` |
| N06 | Nota de Teórico 06, Memorias ROM (2026, v5) | `Material_Curso/Temario/06_Memorias/` |
| N16 | Nota de Teórico 16, Interrupciones (2026, v4.6) | `Material_Curso/Temario/12_Entrada_Salida_e_Interrupciones/Notas_16_Interrupciones_2026_v4.6.pdf` |
| P10, PP10 | Práctico 10 y su presentación (2026) | `Material_Curso/Temario/12_Entrada_Salida_e_Interrupciones/Practico10.pdf` y `Presentacion-practico10.pdf` |
| OF-P9, OF-P10 | OpenFING, Práctico 2020: Práctico 9 (ej. 1 y 7) y Práctico 10 (ej. 3), con marca de tiempo | `Material_Curso/OpenFING/Practico_2020/2020_practico_09_ej01_ej07.md` y `2020_practico_10_ej03.md` |
| E2507, E2512, E2602, E2607 | Exámenes y soluciones oficiales de 23/07/2025, 15/12/2025, 11/02/2026 y 23/07/2026 | `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/` |

: Fuentes.

**Verificación.** Los ejemplos de instrucciones, la función recursiva `suma` y la rutina del LED se ensamblaron con NASM (16 bits) y se ejecutaron en el emulador Unicorn; los valores de registros, banderas y consumo de stack que aparecen son los medidos. Los programas en C del capítulo 5 se compilaron con GCC y se probaron (el del opuesto, para las 65 536 entradas). Los scripts están en `Material_Estudio_Guias/8086_C_ROM/verificacion/`.

**Errores de soluciones oficiales señalados:** E2507 (caso 3 sin máscara; "64K x 64" por 64K × 14) y E2512 (`1 << 32` en `int`).
