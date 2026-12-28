# Examen del 15/12/2025

## Problema 1: ROM que calcula la distancia de Hamming

::: consigna
**Problema 1** (examen 15/12/2025)

Se desea construir una memoria ROM que dadas dos tiras de 16 bits, devuelva la distancia de Hamming entre ellas.

Se pide:
1) Indicar entradas y salidas de la ROM a construir. Calcular su tamaño y organización.
2) Construir la ROM solicitada a partir de:
- Cinco ROMs de 2G x 1
- Una ROM de 512M x 20
3) Escribir un programa en lenguaje C que realice la carga de la ROM.
:::

### Qué hay que saber

- **Distancia de Hamming** entre dos tiras: cantidad de posiciones en que difieren. Se calcula con un XOR (da 1 donde los bits son distintos) y contando los unos del resultado.
- **Receta A** (ROM): entradas, salidas, 2^n × m, y los tres movimientos para construir con ROMs chicas.
- Prefijos: 1K = 2^10, 1M = 2^20, 1G = 2^30. Así, 2G = 2^31 y 512M = 2^29.

### Paso a paso

**Paso 1. Entradas.** La respuesta depende de las dos tiras: 16 + 16 = **32 bits de entrada**. Convención: la dirección es A31…A0, con la primera tira `a` en A31…A16 y la segunda `b` en A15…A0.

**Paso 2. Salidas.** La distancia va de 0 (tiras iguales) a 16 (todas distintas): son 17 valores. Con 4 bits se llega a 15, no alcanza; con **5 bits** se llega a 31.

**Paso 3. Organización y tamaño.** 2^32 palabras de 5 bits: **4G × 5**. Capacidad: 2^32 · 5 = 2^30 · 20 bits = 20 Gbit = **2,5 GB**.

**Paso 4. Ver qué aporta cada pieza.** Necesito 2^32 direcciones; cada pieza da menos:

| Piezas | Direcciones | Bits | Qué se puede armar |
|---|---|---|---|
| 5 ROMs de 2G × 1 en paralelo | 2^31 | 5 | una ROM de 2G × 5 (la mitad de las direcciones) |
| 1 ROM de 512M × 20 | 2^29 | 20 = 4 × 5 | otra ROM de 2G × 5, guardando 4 palabras de 5 bits en cada palabra de 20 |

Dos ROMs de 2G × 5 cubren justo 4G × 5: **A31 elige cuál responde**.

**Paso 5. Primera mitad (A31 = 0): cinco ROMs de 2G × 1 en paralelo.** Las cinco reciben las mismas direcciones A30…A0 y cada una da un bit de la salida (la ROM k da el bit Dk). Su CS es **¬A31**, así que solo responden cuando A31 = 0.

```
          A30..A0 ──┬──────┬──────┬──────┬──────┐
                    ▼      ▼      ▼      ▼      ▼
                 ┌──────┐┌──────┐┌──────┐┌──────┐┌──────┐
         ¬A31 ──►│2G×1  ││2G×1  ││2G×1  ││2G×1  ││2G×1  │  (CS de las cinco)
                 └──┬───┘└──┬───┘└──┬───┘└──┬───┘└──┬───┘
                    D4      D3      D2      D1      D0     = "salida baja" (5 bits)
```

**Paso 6. Segunda mitad (A31 = 1): la ROM de 512M × 20 usada como 2G × 5.** Tiene 29 bits de dirección: recibe A28…A0. Cada palabra de 20 bits guarda **cuatro palabras de 5 bits**: W0 en los bits 4…0, W1 en 9…5, W2 en 14…10 y W3 en 19…15. Los dos bits que sobran de la dirección, **A30 A29**, eligen cuál de las cuatro con **cinco multiplexores 4 a 1** (uno por bit de salida). Su CS es **A31**.

```
   A28..A0 ──►┌────────────────┐
              │  512M × 20     │ CS = A31
              └─┬────┬────┬────┬┘
               W0   W1   W2   W3        (cada Wi son 5 bits)
                │    │    │    │
   para k=0..4: ▼    ▼    ▼    ▼
              ┌─────────────────────┐
   A30 A29 ──►│ MUX 4→1  (bit k)    │──► Dk   = "salida alta" (5 bits)
              └─────────────────────┘
```

Con A30 A29 = 00 se elige W0, 01 W1, 10 W2 y 11 W3. Cuando A31 = 0, la ROM tiene CS = 0 y sus 20 salidas valen 0, así que la salida alta también es 0.

**Paso 7. Juntar las dos mitades.** Como la mitad que no está seleccionada da todos ceros, alcanza con un **OR bit a bit**: D4…D0 = salida baja OR salida alta (cinco compuertas OR de 2 entradas).

```
   A31 ──┬── NOT ──► CS de las cinco 2G×1 ──► salida baja ──┐
         │                                                   ├─ OR (×5) ──► D4..D0
         └─────────► CS de la 512M×20 ──► MUX ──► salida alta┘
```

**Qué contenido lleva cada chip.** Las cinco 2G × 1 guardan las direcciones 0 a 2^31 − 1 de la ROM grande. La de 512M × 20 guarda en su posición j, grupo s (s = A30 A29): el valor de la ROM grande en la dirección 2^31 + s · 2^29 + j.

**Paso 8. Programa de carga.** Se recorren las dos tiras con dos `for`, se arma la dirección con `(a << 16) | b` (a en los bits altos, igual que en el paso 1) y se guarda la distancia.

### Solución completa

**Entradas y salidas:** 32 bits de entrada (tira a en A31…A16, tira b en A15…A0) y 5 bits de salida. **Organización:** 4G × 5. **Capacidad:** 20 Gbit = 2,5 GB. **Construcción:** pasos 5 a 7.

```c
/* Carga de la ROM de 4G x 5: dirección = a (bits 31..16) concatenado con b (bits 15..0) */
unsigned char ROM[4294967296ULL];      /* 2^32 palabras; se usan los 5 bits bajos de cada una */

void cargaROM() {
    for (unsigned long a = 0; a < 65536; a++) {        /* primera tira  */
        for (unsigned long b = 0; b < 65536; b++) {    /* segunda tira  */
            unsigned short x = a ^ b;                  /* 1 donde los bits difieren */
            unsigned char dist = 0;
            while (x != 0) {                           /* contar los unos de x */
                dist += x & 1;
                x = x >> 1;
            }
            ROM[(a << 16) | b] = dist;
        }
    }
}
```

Los contadores son `unsigned long` (32 bits): con `short` el `for` nunca terminaría, porque un `unsigned short` vale como máximo 65535 y la condición `< 65536` sería siempre verdadera.

### Errores de la solución oficial

::: ojo
- `long TAM_ROM = 1 << 32;` no vale 2^32: `1` es un `int` y desplazarlo 32 lugares es un error (en la práctica da 0 o 1). Además, en un `long` de 32 bits no entra 2^32. Por eso arriba se usan dos `for` de 65536 vueltas.
- Usa `short` con signo para las tiras: `i >> 16` sobre un `long` negativo arrastra el signo. Con `unsigned` no hay problema.
- La parte de construcción es igual a la de arriba (dos ROMs de 2G × 5 combinadas con A31); los dibujos oficiales son figuras.
:::

### Para otros problemas

- "Cuántos bits de salida": contar **cuántos valores distintos** puede dar (acá 17), no el valor máximo.
- La combinación "ROMs en paralelo + selección por CS + OR" aparece en casi todos los problemas de ROM. Practicá dibujarla rápido.
- Cuando te dan una ROM con **más bits** de los que necesitás, la idea es siempre la misma: cada palabra guarda varias palabras chicas y un multiplexor elige con los bits de dirección que sobran.

