---
titulo: "05 · Circuitos Combinatorios y Bloques Constructivos"
modulo: "05"
parcial: "1er Parcial"
tema_eva: "Temario/05_Circuitos_Combinatorios"
estilo: "v2"
estado: "completo"
fecha: "2026-11-25"
fuentes_principales:
  - "Material_Curso/Temario/05_Circuitos_Combinatorios/Notas_05_Circuitos_Combinatorios_2026_v5.1.pdf"
  - "Material_Curso/OpenFING/Teorico_2022/2022_clase_06_circuitos_combinatorios_1.md"
  - "Material_Curso/OpenFING/Teorico_2022/2022_clase_07_circuitos_combinatorios_2_y_rom.md"
fuentes_complementarias:
  - "Material_Curso/Temario/05_Circuitos_Combinatorios/Practico03.pdf"
  - "Material_Curso/Temario/05_Circuitos_Combinatorios/taller03.pdf"
  - "Material_Curso/Material_Complementario_No_Oficial/Practicos_Resueltos_Estudiantes/Practico_03/Ejercicios Resueltos.pdf"
  - "Material_Curso/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf"
  - "Material_Curso/Bibliografia/Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf"
  - "Material_Curso/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf"
---

# 05 · Circuitos Combinatorios y Bloques Constructivos

> **Material de estudio integrado (Estilo v2)** · Arquitectura de Computadoras (Facultad de Ingeniería, UdelaR)
>
> **Cobertura de fuentes:** Apunte oficial `Notas_05_Circuitos_Combinatorios_2026_v5.1.pdf`, `Clase 06 (2022)` (`00:15–02:27`), `Clase 07 (2022)` (`00:00–00:10`), `Clases 07–08 (2014)`, Práctico 3, Taller 3 y Parciales 1.

## Guía rápida de evaluación en el Primer Parcial

| Qué suele evaluarse | Dónde está en esta guía |
|---|---|
| Transistores, familias lógicas, MUX, DEMUX, DEC y comparadores | Sección 1 |
| Sumadores, propagación de acarreo, CLA y diseño de ALU | Sección 2 |
| Ejercicios resueltos de MUX/DEC, restadores y ALU completa | Sección 3 |

## 1. Circuitos combinatorios estándar: `MUX`, `DEMUX`, `DEC`, codificadores y comparadores

> **Siglas de esta sección**
> - **DEC** (*Decoder*): circuito decodificador (`n` entradas a `2^n` salidas)
> - **DEMUX** (*Demultiplexer*): demultiplexor (`1` entrada de datos, `n` de control y `2^n` salidas)
> - **G / E** (*Gate / Enable*): entrada de habilitación de un circuito integrado
> - **GND** (*Ground*): tierra lógica (`0` voltios, representa el `0` lógico)
> - **MUX** (*Multiplexer*): multiplexor (`2^n` entradas de datos, `n` de control y `1` salida)
> - **TDM** (*Time Division Multiplexing*): multiplexación por división en el tiempo
> - **VCC**: tensión positiva de alimentación (representa el `1` lógico)

Un **circuito combinatorio** es aquel cuya salida depende, en todo instante, **exclusivamente del valor actual de sus entradas** (sin memoria ni realimentación).

### 1.1 Multiplexor (`MUX`), demultiplexor (`DEMUX`) y decodificador (`DEC`)

> **Fuente (apunte oficial, Stallings y Clase 06 (2022)):** Basado en `T03_2026_apunte_cap05_circuitos_combinatorios_v5.1.pdf` (págs. PDF 15–19), `T03_2022_clase_06_circuitos_combinatorios_1.md` (`p021`–`p026`, `01:41:07–02:11:27`) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Sec. 20.3, págs. libro 20-17–20-20 / PDF 787–790).

```mermaid
flowchart LR
    subgraph MUX["Multiplexor 2^n a 1"]
        D["2^n entradas de datos D0..D(2^n-1)"] --> MX["Selector"]
        C1["n entradas de control"] --> MX
        MX --> Y1["1 salida Y"]
    end
    subgraph DEMUX["Demultiplexor 1 a 2^n"]
        G["1 entrada de dato G"] --> DMX["Distribuidor"]
        C2["n entradas de control"] --> DMX
        DMX --> Y2["2^n salidas Y0..Y(2^n-1)"]
    end
    subgraph DEC["Decodificador n a 2^n"]
        C3["n entradas binarias"] --> DC["DEMUX con dato G fijado a 1"]
        DC --> Y3["2^n salidas (solo una activa)"]
    end
```

| Bloque | Entradas | Salidas | Ecuación característica | Relación física y comercial |
|---|---|---|---|---|
| **`MUX` `2^n : 1`** | `n` de control + `2^n` de datos | `1` salida `Y` (y opcional `W = Y'`) | `Y = Σ_{i=0}^{2^n-1} m_i(control) · D_i` | `2^n` compuertas `AND` de `n+1` entradas seguidas de `1` `OR` de `2^n` entradas (ej. `74251`, salida triestado con `G`). |
| **`DEMUX` `1 : 2^n`** | `1` dato `G` + `n` de control | `2^n` salidas `Y_i` | `Y_i = G · m_i(control)` | `2^n` compuertas `AND` de `n+1` entradas; canal inverso al `MUX` en `TDM`. |
| **`DEC` `n : 2^n`** | `n` líneas (más habilitación opcional) | `2^n` salidas `Y_i` | `Y_i = m_i(entradas)` (si habilitado) | Es un `DEMUX` con `G = VCC`. En la práctica se fabrican integrados como el `74138` (`3:8`, salidas negadas y 3 líneas de habilitación en `AND`). |

#### Implementación de funciones booleanas con `MUX` y con `DEC`

> **Fuente (apunte oficial y diapositiva):** `T03_2026_apunte_cap05_circuitos_combinatorios_v5.1.pdf` (pág. PDF 17) y `T03_2026_diapo_practico_03_boole_karnaugh.pdf` (págs. PDF 8–9).

1. **Con un `DEC` `n : 2^n` + compuerta `OR`:** cada salida `Y_i` del decodificador genera exactamente el minitérmino `m_i`. Para implementar $f = \Sigma(i_1, i_2, \dots, i_k)$, basta conectar las salidas `Y_{i_1}, ..., Y_{i_k}` a una compuerta `OR` (o `NOR` si el decodificador tiene salidas activas en bajo, aplicando De Morgan: `(Y'_{i_1} · ... · Y'_{i_k})' = Y_{i_1} + ... + Y_{i_k}`).
2. **Con un `MUX` `2^n : 1`:** las `n` variables van a las entradas de control y en cada entrada de datos `D_i` se cablea directamente `0` (`GND`) o `1` (`VCC`) según el valor de la tabla de verdad en la fila `i`.
3. **Con un `MUX` más chico (`2^(n-1) : 1`):** las `n-1` variables más significativas van al control; la variable menos significativa `x_0` se usa en las entradas de datos asignando `0`, `1`, `x_0` o `x_0'` tras comparar cada par de filas `(2i, 2i+1)`.

```text
Ejemplo — Función Mayoría M(a,b,c) = Σ(3, 5, 6, 7):
  Con MUX 8:1 (control = a,b,c):        Con MUX 4:1 (control = a,b; datos en función de c):
    D0 = 0, D1 = 0, D2 = 0, D3 = 1        ab=00 (filas 0,1 -> 0,0) => D0 = 0
    D4 = 0, D5 = 1, D6 = 1, D7 = 1        ab=01 (filas 2,3 -> 0,1) => D1 = c
                                          ab=10 (filas 4,5 -> 0,1) => D2 = c
                                          ab=11 (filas 6,7 -> 1,1) => D3 = 1

Construcción de DEC 4:16 a partir de dos DEC 3:8 con habilitación G (Práctico 3 (2025) · Ej. 8):
  - Entradas a3 a2 a1 a0: [a2, a1, a0] van en paralelo a ambos DEC 3:8.
  - a3 = 0 habilita DEC inferior (G = a3') -> activa Y0..Y7.
  - a3 = 1 habilita DEC superior (G = a3)  -> activa Y8..Y15.
```

### 1.2 Codificador, codificador con prioridad y comparadores de magnitud

> **Fuente (Práctico 3 (2025) y conocimiento estándar de diseño lógico):** Referencia en `T03_2025_practico_03_boole_karnaugh_combinatorios.pdf` (Objetivo pág. PDF 1 y Ej. 13 pág. PDF 3).

- **Codificador simple (`2^n : n`):** realiza la operación inversa al decodificador: ante una única entrada activa `I_k = 1`, entrega su índice binario de `n` bits.
  - *Problema:* si dos o más entradas están en `1` al mismo tiempo (o si todas están en `0`), la salida es ambigua.
- **Codificador con prioridad (`2^n : n` + bit de validez `V`):** asigna jerarquía decreciente (por ejemplo, `I_3 > I_2 > I_1 > I_0`) e incluye un indicador `V = I_3 + I_2 + I_1 + I_0` que distingue "entrada `0` activa" (`0001`, `V=1`) de "ninguna entrada activa" (`0000`, `V=0`).

```text
Tabla de verdad — Codificador con prioridad 4:2 (I3 mayor prioridad):
  I3 I2 I1 I0 | Y1 Y0 | V      Ecuaciones minimizadas:
  ------------+-------+---       Y1 = I3 + I2
   0  0  0  0 |  X  X | 0        Y0 = I3 + I2'·I1
   0  0  0  1 |  0  0 | 1        V  = I3 + I2 + I1 + I0
   0  0  1  X |  0  1 | 1
   0  1  X  X |  1  0 | 1
   1  X  X  X |  1  1 | 1
```

- **Comparador de magnitud de `k` bits (*Práctico 3 (2025) · Ej. 13*):** compara dos enteros sin signo $A = a_{k-1}\dots a_0$ y $B = b_{k-1}\dots b_0$ produciendo tres salidas mutuamente excluyentes: `A > B`, `A = B` y `A < B`.

```text
Comparador de 1 bit (etapa i):        Comparador de 2 bits (A = a1a0, B = b1b0):
  eq_i = (a_i == b_i) = (a_i ⊕ b_i)'    (A = B) = eq_1 · eq_0
  gt_i = a_i · b_i'                     (A > B) = a1·b1' + eq_1 · (a0·b0')
  lt_i = a_i' · b_i                     (A < B) = a1'·b1 + eq_1 · (a0'·b0)

Extensión modular a 4 bits usando dos comparadores de 2 bits (A_H, A_L y B_H, B_L):
  (A = B)_4b = eq_H · eq_L
  (A > B)_4b = gt_H + eq_H · gt_L
  (A < B)_4b = lt_H + eq_H · lt_L
```

---

```mermaid
flowchart LR
    COMP["Compuertas (CMOS/TTL)"] --> BLOQ["Bloques constructivos (MUX, DEC, Codificadores)"]
    BLOQ --> ARIT["Aritmética combinatoria (Sumadores, CLA, ALU)"]
```

---

## 2. Aritmética combinatoria: sumadores, retardo, *carry-lookahead* y `ALU`

> **Siglas de esta sección**
> - **ALU** (*Arithmetic Logic Unit*): unidad aritmético-lógica
> - **C** (*Carry*): bandera de acarreo saliente (aritmética sin signo)
> - **CLA** (*Carry-Lookahead Adder*): sumador con acarreo anticipado (retardo constante por bloque)
> - **FA** (*Full Adder*): sumador completo de 1 bit (con entrada y salida de acarreo)
> - **HA** (*Half Adder*): medio sumador de 1 bit (sin acarreo de entrada)
> - **N** (*Negative*): bandera de signo negativo (bit más significativo del resultado)
> - **P** (*Parity*): bandera de paridad par (vale `1` si el resultado tiene cantidad par de bits en `1`)
> - **RCA** (*Ripple-Carry Adder*): sumador de acarreo propagado en cascada (retardo lineal)
> - **T_p**: tiempo de propagación de una compuerta o etapa lógica
> - **V** (*oVerflow*): bandera de desborde aritmético en complemento a 2
> - **Z** (*Zero*): bandera de resultado cero

### 2.1 Medio sumador (`HA`) y sumador completo (`FA`) de 1 bit

> **Fuente (apunte oficial, Stallings y Clase 06 (2022)):** Síntesis de `T03_2026_apunte_cap05_circuitos_combinatorios_v5.1.pdf` (págs. PDF 20–22), `T03_2022_clase_06_circuitos_combinatorios_1.md` (`p026`–`p029`, `02:06:30–02:27:01`) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Sec. 20.3, págs. libro 20-22–20-23 / PDF 792–793).

| Circuito | Entradas | Salidas | Ecuaciones mínimas en 2 niveles | Ecuaciones multinivel (con `XOR`) |
|---|---|---|---|---|
| **Medio sumador (`HA`)** | `a, b` | `S, c_out` | `S = a'b + ab'`; `c_out = ab` | `S = a ⊕ b`; `c_out = ab` (2 compuertas) |
| **Sumador completo (`FA`)** | `a, b, c_in` | `S, c_out` | `S = a'b'c_in + a'bc_in' + ab'c_in' + abc_in`; `c_out = ab + ac_in + bc_in` | `S = (a ⊕ b) ⊕ c_in`; `c_out = ab + (a ⊕ b)c_in` |

```text
Tabla de verdad del Sumador Completo (FA):      Mapas de Karnaugh de FA:
  a b c_in | S c_out                             S (no se agrupa):            c_out (Mayoría):
  ---------+--------                             c_in\ab | 00 | 01 | 11 | 10   c_in\ab | 00 | 01 | 11 | 10
  0 0  0   | 0   0                                  0    |  0 |  1 |  0 |  1      0    |  0 |  0 |  1 |  0
  0 0  1   | 1   0                                  1    |  1 |  0 |  1 |  0      1    |  0 |  1 |  1 |  1
  0 1  0   | 1   0
  0 1  1   | 0   1                             Compromiso hardware vs. velocidad (Clase 06 (2022)):
  1 0  0   | 1   0                               - Versión 2 niveles: 9 compuertas, retardo 2·Tp
  1 0  1   | 0   1                               - Versión con XOR:   5 compuertas, retardo 3·Tp (+50% demora)
  1 1  0   | 0   1
  1 1  1   | 1   1
```

### 2.2 Retardo de propagación (`T_p`), azares estáticos y `RCA` frente a `CLA`

> **Fuente (apunte oficial, Stallings y Clase 06 (2022)):** Basado en `T03_2026_apunte_cap05_circuitos_combinatorios_v5.1.pdf` (págs. PDF 22–24), `T03_2022_clase_06_circuitos_combinatorios_1.md` (`p029`, `02:21:59–02:27:01`) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Sec. 20.3, págs. libro 20-23–20-24 / PDF 793–794).

1. **Tiempo de propagación (`T_p`):** las compuertas reales no cambian su salida instantáneamente; requieren un retardo $T_p$ (de sub-nanosegundos a microsegundos según tecnología). Un cambio en una entrada puede provocar **azares estáticos** (*glitches*, pulsos espurios temporales): por ejemplo, en `S = E · E'`, al subir `E` de `0` a `1`, el inversor demora `T_p` en bajar `E'` a `0`, dejando ambas entradas de la `AND` en `1` durante `T_p` y generando un pulso `1` indeseado. Se corrigen agregando rectángulos redundantes (términos consenso) en el mapa de Karnaugh.
2. **Sumador *Ripple-Carry* (`RCA`) de $N$ bits:** conecta $N$ sumadores completos en cascada (`c_out[i] -> c_in[i+1]`). Como el acarreo debe propagarse desde el bit `0` hasta el bit `N-1`, el retardo crece **linealmente** con el ancho: $T_{\text{RCA}} = N \times T_{\text{FA}}$ (por ejemplo, $2N \cdot T_p$ o $3N \cdot T_p$).
3. **Sumador *Carry-Lookahead* (`CLA`):** calcula cada acarreo directamente a partir de las entradas originales en **2 niveles lógicos** eliminando la espera en cadena:

```text
Definiciones de Generación (G_i) y Propagación (P_i) en la etapa i:
  G_i = A_i · B_i         ; la etapa i GENERA un acarreo sin importar C_i (ambos bits son 1)
  P_i = A_i + B_i         ; la etapa i PROPAGA C_i (también puede usarse A_i ⊕ B_i)

Ecuación recursiva y desenrollado para 4 bits (C_0 = C_in):
  C_1 = G_0 + P_0·C_0
  C_2 = G_1 + P_1·G_0 + P_1·P_0·C_0
  C_3 = G_2 + P_2·G_1 + P_2·P_1·G_0 + P_2·P_1·P_0·C_0
  C_4 = G_3 + P_3·G_2 + P_3·P_2·G_1 + P_3·P_2·P_1·G_0 + P_3·P_2·P_1·P_0·C_0
```

| Criterio | *Ripple-Carry* (`RCA`) | *Carry-Lookahead* (`CLA`) |
|---|---|---|
| **Retardo para `N` bits** | Lineal: $O(N)$ (`N × retardo de FA`) | Constante por bloque (`2 niveles` para todos los `C_i` del bloque) |
| **Complejidad de compuertas** | Lineal: $O(N)$ celdas idénticas | Cuadrática en entradas de `AND`/`OR` (`n+1` entradas para `C_n`) |
| **Escalabilidad práctica** | Simple pero lento para `32` o `64` bits | Limitado por *fan-in*; se arman bloques de `4` u `8` bits conectados en cascada (ej. 4 bloques `CLA` de 8 bits para `32` bits, Stallings Fig. 20.21) |

### 2.3 Diseño básico de una Unidad Aritmético-Lógica (`ALU`)

> **Fuente (Stallings y Parcial oficial):** Síntesis de `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Sec. 9.1, págs. libro 306–307 / PDF 329–330) y `2026_parcial_1_solucion.pdf` (págs. PDF 2, 7 y 9).

La `ALU` es un circuito **combinatorio** que recibe dos operandos `A[n-1:0]` y `B[n-1:0]` más un código de operación `OP[k-1:0]`, y produce el resultado `R[n-1:0]` y las banderas de condición.

```mermaid
flowchart LR
    A["Operando A (n bits)"] --> AR["Bloque Aritmetico: Sumador / Restador Ca2"]
    B["Operando B (n bits)"] --> AR
    A --> LG["Bloque Logico: AND, OR, XOR, SET, CLEAR, TEST"]
    B --> LG
    AR -->|"R_arit, C_out, C_{n-1}"| MX["Multiplexor de Salida"]
    LG -->|"R_log"| MX
    OP["Codigo de Operacion OP"] --> MX
    MX --> R["Resultado R (n bits)"]
    R --> FL["Logica de Banderas: Z, N, P, C, V"]
```

```text
Truco clásico del sumador/restador en complemento a 2 (usando señal SUB):
  - Si SUB = 0 (SUMA):  B_eff = B ⊕ 0 = B,   C_in = 0  =>  A + B
  - Si SUB = 1 (RESTA): B_eff = B ⊕ 1 = B',  C_in = 1  =>  A + B' + 1 = A - B

Cálculo combinatorio de banderas sobre R[n-1:0] y acarreos del sumador:
  Z (cero)          = (R[n-1] + R[n-2] + ... + R[0])'    ; compuerta NOR de n entradas
  N (negativo)      = R[n-1]                             ; bit de signo en Ca2
  C (carry)         = C_out                              ; acarreo saliente del bit n-1
  V (overflow Ca2)  = C_out ⊕ C_{n-1}                    ; acarreo que entra al signo XOR el que sale
  P (paridad par)   = (R[n-1] ⊕ R[n-2] ⊕ ... ⊕ R[0])'    ; NOT de la cadena XOR de todos los bits
```

---

---

## 3. Práctica integrada: Bloques Combinatorios y ALU

> **Siglas de esta sección**
> - **ALU** (*Arithmetic Logic Unit*): unidad aritmético-lógica
> - **BCD** (*Binary-Coded Decimal*): decimal codificado en binario
> - **b_in / b_out** (*Borrow In / Borrow Out*): préstamo de entrada y préstamo de salida en un restador
> - **Ca2**: representación entera en complemento a 2
> - **CS / OE**: selección de chip (`CS`) y habilitación de salida triestado (`OE`)
> - **DEC / MUX**: decodificador y multiplexor
> - **NAND / NOR / XOR**: compuertas lógicas universales y exclusiva
> - **POS / SOP**: producto de sumas y suma de productos
> - **VCC / GND**: alimentación lógica (`1`) y tierra (`0`)

### 3.4 Bloques combinatorios: `MUX`, `DEC` y Restador — *Práctico 3 (2025) · Ej. 12*, *Parcial 2026 · Preg. 2* y *Taller 3 (2026) · B Ej. 4–5*

> **Fuente:** `T03_2025_practico_03_boole_karnaugh_combinatorios.pdf` (pág. PDF 3), `2026_parcial_1_solucion.pdf` (págs. PDF 1, 4 y 5) y `T03_2026_taller_03_boole_y_combinatorios.pdf` (págs. PDF 1–2).

#### A) *Práctico 3 (2025) · Ej. 12*: `f(x) = -x` en Ca2 de 3 bits (`-3 <= x <= 3`) usando únicamente multiplexores

Como `-4` (`100`) queda fuera de `-3 <= x <= 3`, esa fila es **condición indiferente (`X`)**. Usando tres `MUX 4:1` con `x2, x1` como selección y el bit `x0` (o constantes) en datos:

```text
  x2 x1 x0 |  x | -x | y2 y1 y0    Para MUX 4:1 (control = x2, x1):
  ---------+----+----+---------      Par (x2x1) |  y2  |  y1  |  y0
   0  0  0 |  0 |  0 |  0  0  0      -----------+------+------+-----
   0  0  1 | +1 | -1 |  1  1  1      00 (0, 1)  |  x0  |  x0  |  x0
   0  1  0 | +2 | -2 |  1  1  0      01 (2, 3)  |   1  |  x0' |  x0
   0  1  1 | +3 | -3 |  1  0  1      10 (4, 5)  |   0* |   1* |  x0*  (* eligiendo X = 0 en y2,y0 y X = 1 en y1)
   1  0  0 | -4 |  X |  X  X  X      11 (6, 7)  |   0  |  x0' |  x0
   1  0  1 | -3 | +3 |  0  1  1
   1  1  0 | -2 | +2 |  0  1  0    (Observación: con MUX 8:1 y control x2,x1,x0 solo se cablean 0 y 1;
   1  1  1 | -1 | +1 |  0  0  1     y el inversor x0' se fabrica con un MUX 2:1 o 4:1 cableado como NOT.)
```

#### B) *Primer Parcial 2026 · Pregunta 2*: `f(x) = |x|` (Ca2 de 3 bits $\to$ binario natural de 3 bits) con `DEC 3:8`

```text
  x = e2e1e0 | valor | |x| | d2 d1 d0       Conexiones sobre DEC 3:8 (entradas A=e2, B=e1, C=e0):
  -----------+-------+-----+---------         d2 = Y4                     (conexión directa, sin compuerta)
     0 0 0   |   0   |  0  |  0  0  0         d1 = Y2 + Y3 + Y5 + Y6      (OR de 4 entradas)
     0 0 1   |  +1   |  1  |  0  0  1         d0 = Y1 + Y3 + Y5 + Y7      (OR de 4 entradas)
     0 1 0   |  +2   |  2  |  0  1  0
     0 1 1   |  +3   |  3  |  0  1  1       (Nota: aquí x = -4 (100) SÍ está definido como |−4| = 4 = 100
     1 0 0   |  -4   |  4  |  1  0  0        porque la salida está en binario natural de 3 bits: 0..7.)
     1 0 1   |  -3   |  3  |  0  1  1
     1 1 0   |  -2   |  2  |  0  1  0
     1 1 1   |  -1   |  1  |  0  0  1
```

#### C) *Taller 3 (2026) · Parte B, Ej. 4 y 5*: Restador completo de 1 bit y restador de 2 bits con bandera `z`

```text
Tabla de verdad del restador de 1 bit (d = X - Y - b_in):    Mapas de Karnaugh (verificados en Python):
  X Y b_in | d b_out                                         d: b_in\XY | 00 | 01 | 11 | 10   b_out: b_in\XY | 00 | 01 | 11 | 10
  ---------+--------                                             0    |  0 |  1 |  0 |  1             0    |  0 |  1 |  0 |  0
  0 0  0   | 0   0                                               1    |  1 |  0 |  1 |  0             1    |  1 |  1 |  1 |  0
  0 0  1   | 1   1
  0 1  0   | 1   1                                           Ecuaciones mínimas en 2 niveles (AND, OR, NOT):
  0 1  1   | 0   1                                             d     = X'Y'b_in + X'Yb_in' + XY'b_in' + XYb_in
  1 0  0   | 1   0                                             b_out = X'·Y + X'·b_in + Y·b_in
  1 0  1   | 0   0
  1 1  0   | 0   0                                           Restador de 2 bits (Ej. 5):
  1 1  1   | 1   1                                             - Etapa 0: Rest1(X0, Y0, b_in=0) -> d0, c_mid = b_out0
                                                               - Etapa 1: Rest1(X1, Y1, c_mid)  -> d1, b_out1
                                                               - Bandera z (vale 1 si d1d0 == 00): z = (d1 + d0)' (NOR)
```

### 3.6 Diseño completo de `ALU` combinatoria y carga de `ROM` en C — *Taller Parcial 1 (2024) · Prob. 1* y *Parcial 2026 · Prob. 1*

> **Fuente:** `2024_taller_preparacion_parcial_1.pdf` (págs. PDF 1–2) y `2026_parcial_1_solucion.pdf` (págs. PDF 2, 7, 8 y 9), con corrección sintáctica propia en el código C.

#### A) *Taller Preparación Parcial 1 (2024) · Problema 1*: Valor medio entero de dos números de 8 bits sin signo en `ROM`

```text
Entradas: A[7..0] y B[7..0] -> 16 líneas de dirección (64K palabras).
Salida:   parte entera de (A + B) / 2 cabe en 8 bits (0..255) -> 8 líneas de datos.
Organización y capacidad: 64K × 8 bits = 512 Kbits = 64 KB.

Construcción con 1×(32K×8), 1×(32K×4) y 2×(32K×2):
  1. Combinar la 32K×4 con las dos 32K×2 en paralelo (Caso 1) -> bloque de 32K×8.
  2. Combinar ese 32K×8 con el 32K×8 disponible usando A15 en OE (Caso 2) -> 64K×8 completo.
```

```c
/* Carga de la ROM de valor medio entero (Taller Prep. Parcial 1, 2024) */
#include <stdint.h>

#define TAM_ROM (1u << 16)
uint8_t ROM[TAM_ROM];

void cargarROM_promedio(void) {
    for (uint32_t i = 0; i < TAM_ROM; i++) {
        uint16_t a = (i >> 8) & 0xFF;  /* Operando A en los 8 bits altos */
        uint16_t b = i & 0xFF;         /* Operando B en los 8 bits bajos */
        ROM[i] = (uint8_t)((a + b) >> 1); /* Suma en 16 bits evita overflow antes de / 2 */
    }
}
```

#### B) *Primer Parcial 2026 · Problema 1*: `ALU` incremental de 8 bits (`SUMA`, `SET`, `CLEAR`, `TEST`)

- **Parte (a):** 8 sumadores completos de 1 bit conectados en cascada (`RCA`), propagando `Cout_i` hacia `Cin_{i+1}`, y dejando accesible el acarreo `C_7` (`C_{n-1}`) junto con `Cout` (`C_8`) para calcular el *overflow* `V`.
- **Parte (b):** las operaciones `SET` (`A | mascara`) y `CLEAR` (`A & ~mascara`) reciben 2 operandos de 8 bits más 1 bit de selección de operación (`op0`: `1=SET`, `0=CLEAR`) $\implies$ **17 entradas**, **8 salidas**, organización **$2^{17} \times 8 = 128\text{K} \times 8$** (`128 KB`). Se construye convirtiendo la `2^{15} \times 16` en `2^{16} \times 8` (Caso 3: `MUX` controlado por `A15` + búferes triestado con `OE`, y `OE` interno a `VCC`) y uniendo dos de `2^{16} \times 8` con `A16` sobre `OE` (Caso 2).

```c
/* Parte (b.iii) corregida en C estricto (la oficial tenía sintaxis tipo Java y ';') */
#include <stdint.h>

#define CANT_PALABRAS (1u << 17)
uint8_t ROM_ALU[CANT_PALABRAS];

void cargarROM_set_clear(void) {
    for (uint32_t i = 0; i < CANT_PALABRAS; i++) {
        uint8_t num = (i >> 8) & 0xFF;     /* Bits 15..8: tira de bits original */
        uint8_t mascara = i & 0xFF;        /* Bits 7..0: máscara (1 = modificar) */
        if (i & 0x10000u) {                /* Bit 16: 1 = SET, 0 = CLEAR */
            ROM_ALU[i] = num | mascara;
        } else {
            ROM_ALU[i] = num & (uint8_t)(~mascara);
        }
    }
}
```

- **Parte (c):** codificando `op1 op0` como `00 = SUMA`, `01 = TEST`, `10 = CLEAR`, `11 = SET`:
  - La `ROM` recibe `CS = op1`, `OE = VCC`, `A16 = op0`, `A[15..8] = operA`, `A[7..0] = operB` (cuando `op1 = 0`, la `ROM` saca `0x00` por `CS = 0`).
  - Un selector con `AND`/`OR` de 8 bits elige entre la salida de la `ROM` (`op1 = 1`), `operA` habilitado por `op1'·op0` (`TEST`, `01`) y el sumador `Y` habilitado por `op1'·op0'` (`SUMA`, `00`), obteniendo `r[7..0]`.
  - Banderas finales: `N = r7`, `Z = NOR(r0..r7)`, `P = NOT(r0 ⊕ r1 ⊕ ... ⊕ r7)`, `C = Cout_sumador`, `V = Cout_sumador ⊕ C_{n-1}`.
---

## 4. Profundización bibliográfica (Morris Mano, Stallings y CS:APP)

> **Siglas de esta sección**
- **CMOS / TTL / ECL**: familias lógicas semiconductoras
- **DEC / ENC / MUX**: decodificador / codificador / multiplexor

> **Fuente (bibliografía complementaria):** Morris Mano (3.ª ed., Cap. 1, sec. 1-5, págs. 20–22; Cap. 2, sec. 2-1 a 2-3, págs. 41–49) y Bryant & O'Hallaron (CS:APP 3.ª ed., Cap. 4, sec. 4.2.1–4.2.3, págs. 409–416).

| Bloque / Tema | Aporte de Morris Mano (3.ª ed.) | Relevancia para el curso |
|---|---|---|
| **Combinacional vs. secuencial** | Define formalmente circuito combinacional como aquel **sin realimentación ni memoria**, cuyas salidas dependen solo de las entradas presentes (*sec. 1-5, pág. 20*). | Frontera conceptual exacta frente a los módulos `06`–`08`. |
| **Comparativa `TTL`, `ECL` y `CMOS`** | Resume retardo típico y disipación: `TTL` (`10 ns`, `10 mW`), `ECL` (`2 ns`, `40 mW`, alta velocidad) y `CMOS` (`25 ns`, muy baja disipación y alto *fan-out*) (*sec. 2-1, pág. 43*). | Complementa el estudio de familias lógicas de [`Notas_05_Circuitos_Combinatorios_2026_v5.1.pdf`](../Material_Curso/Temario/05_Circuitos_Combinatorios/Notas_05_Circuitos_Combinatorios_2026_v5.1.pdf). |
| **Sumador completo y codificadores** | Deriva `S = x ⊕ y ⊕ z` y `C = xy + (x ⊕ y)z` a partir de dos semisumadores, y define el codificador (`2^n` líneas a `n` salidas) como inverso del decodificador (*sec. 1-5, pág. 22; sec. 2-2, pág. 47*). | Base directa para bloques aritméticos y decodificación de direcciones. |

---

## Anexo A: Siglas y variables de este documento

> **Fuente:** Consolidado de `T03_2026_apunte_cap04_algebra_de_boole_v4.4.pdf`, `T03_2026_apunte_cap05_circuitos_combinatorios_v5.1.pdf`, `T03_2026_apunte_cap06_memorias_rom_v5.pdf` y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf`.

| Sigla / Símbolo | Inglés / Origen | Significado en español |
|---|---|---|
| **A_{m-1}..A_0** | *Address lines* | Líneas de dirección de entrada de una memoria (`m` bits) |
| **ALS / LS / S** | *Advanced Low-power / Low-power / Schottky* | Variantes rápidas y de menor consumo de la familia lógica `TTL` |
| **ALU** | *Arithmetic Logic Unit* | Unidad aritmético-lógica |
| **AND / OR / NOT** | Compuertas lógicas básicas | Conjunción (`·`), disyunción (`+`) y complemento (`'`) |
| **B / KB / MB** | *Byte / Kilobyte / Megabyte* | `1 B = 8 bits`; `1 KB = 1024 B`; `1 MB = 1024 KB` |
| **BCD** | *Binary-Coded Decimal* | Decimal codificado en binario (`4` bits para `0..9`) |
| **BIOS / POST** | *Basic I/O System / Power-On Self Test* | Rutinas básicas de arranque y autocomprobación inicial |
| **BJT** | *Bipolar Junction Transistor* | Transistor bipolar de juntura (base, emisor, colector) |
| **b_in / b_out** | *Borrow In / Borrow Out* | Préstamo de entrada y préstamo de salida en un restador binario |
| **C / N / P / V / Z** | *Carry / Negative / Parity / oVerflow / Zero* | Banderas de estado de la `ALU` |
| **Ca2** | — | Representación entera con signo en complemento a 2 |
| **CLA / RCA** | *Carry-Lookahead / Ripple-Carry Adder* | Sumador con acarreo anticipado / sumador en cascada lineal |
| **CMOS / MOSFET** | *Complementary MOS / Metal Oxide Semiconductor FET* | Transistores de efecto de campo complementarios de bajo consumo en reposo |
| **CS / OE** | *Chip Select / Output Enable* | Selección lógica (`0` fuerza salidas a `0`) y habilitación triestado (`0` pone `Z`) |
| **D_{n-1}..D_0** | *Data lines* | Líneas de datos de salida de una memoria (`n` bits) |
| **DEC / MUX / DEMUX** | *Decoder / Multiplexer / Demultiplexer* | Decodificador, multiplexor y demultiplexor combinatorios |
| **EEPROM / EPROM / PROM** | *Electrically Erasable / Erasable / Programmable ROM* | Variantes de `ROM` programables (fusibles, UV y eléctrica) |
| **FA / HA** | *Full Adder / Half Adder* | Sumador completo (con `c_in`) y medio sumador (sin `c_in`) |
| **G / E** | *Gate / Enable* | Entrada de habilitación de un integrado o decodificador |
| **G_i / P_i** | *Generate / Propagate* | Señales de generación y propagación de acarreo en un `CLA` |
| **GND / VCC** | *Ground / Voltage Common Collector* | Tierra (`0` lógico) y alimentación positiva (`1` lógico) |
| **LUT** | *Lookup Table* | Tabla de búsqueda precalculada en memoria |
| **m_i / M_i** | *Minterm / Maxterm* | Producto canónico `i` (`=1` solo en fila `i`) / suma canónica `i` (`=0` solo en fila `i`) |
| **NAND / NOR / XOR / XNOR** | Compuertas derivadas | `AND` negada, `OR` negada, `OR` exclusivo (`⊕`) y equivalencia |
| **PAL / PLA** | *Programmable Array Logic / Logic Array* | Arreglos programables (`AND` prog.+`OR` fija / ambas programables) |
| **POS / SOP** | *Product of Sums / Sum of Products* | Producto de sumas y suma de productos |
| **ROM** | *Read-Only Memory* | Memoria de solo lectura (circuito combinatorio de $2^m \times n$) |
| **RTL / TTL** | *Resistor- / Transistor-Transistor Logic* | Familias lógicas históricas basadas en transistores bipolares |
| **TDM** | *Time Division Multiplexing* | Multiplexación por división en el tiempo |
| **T_p** | *Propagation delay* | Tiempo de propagación de una compuerta o etapa |
| **X / Z** | *Don't care / High impedance* | Condición indiferente en Karnaugh (`X`) y tercer estado eléctrico (`Z`) |

---

---

## Anexo B: Registro completo de fuentes citadas

| Archivo en el repositorio | Tipo | Secciones respaldadas |
|---|---|---|
| `Material_Curso/Temario/05_Circuitos_Combinatorios/Notas_05_Circuitos_Combinatorios_2026_v5.1.pdf` | Apunte oficial | Portada, Secciones 3, 4, 5, Anexo A |
| `Material_Curso/OpenFING/Teorico_2022/2022_clase_06_circuitos_combinatorios_1.md` | Transcripción clase | Portada, Secciones 3, 4, 5 |
| `Material_Curso/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` | Bibliografía | Secciones 1, 3, 4, 5, 6, Anexo A |
| `Material_Curso/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf` | Bibliografía | Complemento bibliográfico (Cap. 1, sec. 1-5, págs. 20–22; Cap. 2, sec. 2-1 a 2-3, págs. 41–49) |
