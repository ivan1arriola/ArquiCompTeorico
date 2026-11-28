---
titulo: "06 · Memorias (ROM, Flip-Flops, Contadores y RAM)"
modulo: "06"
parcial: "1er Parcial (ROM) y 2do Parcial (Práctico FF/Contadores/RAM)"
tema_eva: "Temario/06_Memorias"
estilo: "v2"
estado: "completo"
fecha: "2026-11-25"
fuentes_principales:
  - "Material_Curso/Temario/06_Memorias/Notas_06_Memorias_ROM_2026_v5.pdf"
  - "Material_Curso/Temario/06_Memorias/Notas_07_Flip_Flops_2026_v5.pdf"
  - "Material_Curso/Temario/06_Memorias/Notas_08_Contadores_2026_v5.pdf"
  - "Material_Curso/Temario/06_Memorias/Notas_09_Memorias_RAM_2026_v5.pdf"
  - "Material_Curso/OpenFING/Teorico_2022/2022_clase_07_circuitos_combinatorios_2_y_rom.md"
  - "Material_Curso/OpenFING/Teorico_2022/2022_clase_08_circuitos_secuenciales_1.md"
  - "Material_Curso/OpenFING/Teorico_2022/2022_clase_09_circuitos_secuenciales_2_flip_flops.md"
  - "Material_Curso/OpenFING/Teorico_2022/2022_clase_10_circuitos_secuenciales_3_contadores_ram.md"
fuentes_complementarias:
  - "Material_Curso/Temario/06_Memorias/Practico04.pdf"
  - "Material_Curso/Temario/06_Memorias/taller04.pdf"
  - "Material_Curso/Temario/08_Circuitos_Secuenciales/Practico05-letra.pdf"
  - "Material_Curso/Temario/08_Circuitos_Secuenciales/taller05.pdf"
  - "Material_Curso/Material_Complementario_No_Oficial/Practicos_Resueltos_Estudiantes/Practico_04/Ejercicios Resueltos.pdf"
  - "Material_Curso/Material_Complementario_No_Oficial/Practicos_Resueltos_Estudiantes/Practico_05/Ejercicios Resueltos.pdf"
  - "Material_Curso/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf"
  - "Material_Curso/Bibliografia/Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf"
  - "Material_Curso/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf"
---

# 06 · Memorias (ROM, Flip-Flops, Contadores y RAM)

> **Material de estudio integrado (Estilo v2)** · Arquitectura de Computadoras (Facultad de Ingeniería, UdelaR)
>
> **Cobertura de fuentes:** Apuntes oficiales `notas-T06` a `notas-T09` (2026), `Clase 07 (2022)` (`00:10–02:17`), `Clases 08–09 (2022)`, `Clase 10 (2022)` (`00:00–00:05`), `Clases 09–10 (2014)`, Prácticos 4–5 y Parciales.

## Guía rápida de evaluación

| Qué suele evaluarse | Dónde está en esta guía |
|---|---|
| Memorias ROM, PROM, PLA, PAL y expansión (`CS`, `OE`, tercer estado) | Secciones 1 y 2 |
| Sincronismo, latches SR y flip-flops SR, D, T, JK | Secciones 3 y 4 |
| Registros, contadores síncronos/asíncronos y RAM (SRAM/DRAM) | Secciones 5 y 6 |
| Práctica integrada: expansión ROM/RAM y conversión de flip-flops | Sección 7 |

## 1. Memorias `ROM` y lógica programable (`PROM`, `PLA`, `PAL`)

> **Siglas de esta sección**
> - **A_{m-1}..A_0** (*Address*): líneas de dirección de entrada de una memoria (`m` bits)
> - **BIOS** (*Basic Input Output System*): rutinas básicas de entrada/salida y arranque almacenadas en memoria no volátil
> - **D_{n-1}..D_0** (*Data*): líneas de datos de salida (`n` bits por palabra)
> - **EEPROM** (*Electrically Erasable PROM*): memoria de solo lectura programable y borrable eléctricamente
> - **EPROM** (*Erasable PROM*): memoria de solo lectura programable y borrable por luz ultravioleta
> - **Flash**: variante de `EEPROM` de borrado rápido por bloques para almacenamiento masivo y `BIOS` moderno
> - **LUT** (*Lookup Table*): tabla de búsqueda implementada en memoria
> - **PAL** (*Programmable Array Logic*): matriz lógica programable (`AND` programable + `OR` fija)
> - **PLA** (*Programmable Logic Array*): arreglo lógico programable (`AND` programable + `OR` programable)
> - **POST** (*Power-On Self Test*): autocomprobación inicial ejecutada al encender la computadora
> - **PROM** (*Programmable ROM*): memoria `ROM` programable una sola vez quemando fusibles
> - **ROM** (*Read-Only Memory*): memoria de solo lectura

### 1.1 Organización interna y cálculo de capacidad ($2^m \times n$)

> **Fuente (apunte oficial y Clase 07 (2022)):** Síntesis de `T03_2026_apunte_cap06_memorias_rom_v5.pdf` (págs. PDF 2–3 y 6), `T03_2026_diapo_practico_04_memorias_rom.pdf` (págs. PDF 2–3) y `T03_2022_clase_07_circuitos_combinatorios_2_y_rom.md` (`p001`–`p008`, `p015`–`p016`).

Una `ROM` con $m$ entradas de dirección (`A_{m-1}..A_0`) y $n$ salidas de datos (`D_{n-1}..D_0`) es un circuito combinatorio que almacena de forma permanente la tabla de verdad de $n$ funciones de $m$ variables, organizada como un arreglo de **$2^m$ palabras de $n$ bits cada una**.

```mermaid
flowchart LR
    A["Bus de Direcciones A[m-1..0]"] --> DEC["Decodificador m a 2^m (genera los 2^m miniterminos)"]
    DEC -->|"2^m lineas de palabra"| MAT["Matriz OR Programable (conexiones fijas a VCC o GND por bit)"]
    MAT -->|"n bits de palabra"| BUF["Buffers Triestado de Salida"]
    CS["Chip Select CS"] --> BUF
    OE["Output Enable OE"] --> BUF
    BUF --> D["Bus de Datos D[n-1..0]"]
```

```text
Fórmulas de tamaño y organización (Prefijos informáticos: 1K = 2^10 = 1024, 1M = 2^20, 1G = 2^30):
  Organización    = (2^m) × n      ; 2^m palabras de n bits cada una
  Capacidad (bits)= 2^m × n bits
  Capacidad (B)   = (2^m × n) / 8 bytes

Ejemplo: ROM de 14 entradas (A13..A0) y 8 salidas (D7..D0):
  Cantidad de palabras = 2^14 = 16 × 1024 = 16 K palabras
  Organización         = 16K × 8 bits
  Capacidad            = 16K × 8 bits = 128 Kbits = 16 KB
```

### 1.2 Variantes tecnológicas y comparación con `PLA` y `PAL`

> **Fuente (apunte oficial, Stallings y Clase 07 (2022)):** Compilación de `T03_2026_apunte_cap06_memorias_rom_v5.pdf` (págs. PDF 3–6), `T03_2022_clase_07_circuitos_combinatorios_2_y_rom.md` (`p009`–`p014`, `00:40:32–01:10:45`) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Sec. 20.5, págs. libro 20-35–20-37 / PDF 805–807).

| Tecnología | Grabación | Borrado | Uso típico en el curso |
|---|---|---|---|
| **`ROM` de máscara** | En fábrica (conexiones fijas a `VCC`/`GND`) | No borrable | Producción masiva inmutable |
| **`PROM`** | Quemador de fusibles (1 sola vez) | Irreversible | Prototipos o lotes medianos |
| **`EPROM`** | Impulsos eléctricos | Luz ultravioleta (`~10–20 min` por ventana); sensible a rayos cósmicos (`~15–20 años`) | Programas `BIOS` clásicos (`POST`, *Bootstrap*, rutinas E/S) |
| **`EEPROM`** | Eléctrica | Eléctrico (bit o palabra a palabra, sin retirar del circuito; lenta) | Configuración (*setup*), capacidades pequeñas (`~128 Kbits`) |
| **`Flash`** | Eléctrica | Eléctrico por bloques (rápida frente a `EEPROM` y discos mecánicos) | Almacenamiento masivo (`SSD`, pendrives) y *firmware*/*BIOS* actual |

Comparación estructural de dispositivos programables en 2 niveles (`AND` $\to$ `OR`):

| Dispositivo | Matriz `AND` | Matriz `OR` | Implicancia en diseño |
|---|---|---|---|
| **`ROM` / `PROM`** | **Fija** (decodificador completo de $2^m$ minitérminos) | **Programable** | Implementa cualquier tabla de verdad de $m$ entradas sin minimizar, pero crece exponencialmente ($2^m$). |
| **`PLA`** | **Programable** | **Programable** | Implementa expresiones `SOP` minimizadas compartiendo términos producto entre varias salidas. |
| **`PAL`** | **Programable** | **Fija** | Más rápida y económica que la `PLA`; cada salida suma un subconjunto fijo de compuertas `AND`. |

```text
Esquema conceptual de arreglos lógicos (Stallings Fig. 20.33 / Cap. 6):
  ROM / PROM:  Entradas -> [ DECODIFICADOR FIJO 2^m ] -> [ MATRIZ OR PROGRAMABLE ] -> Salidas
  PLA:         Entradas -> [ MATRIZ AND PROGRAMABLE ] -> [ MATRIZ OR PROGRAMABLE ] -> Salidas
  PAL:         Entradas -> [ MATRIZ AND PROGRAMABLE ] -> [ MATRIZ OR FIJA        ] -> Salidas
```

### 1.3 Implementación de funciones y tablas de búsqueda (`LUT`) en lenguaje C

> **Fuente (diapositiva oficial y Práctico 4 (2026)):** `T03_2026_diapo_practico_04_memorias_rom.pdf` (pág. PDF 7) y `T03_2026_practico_04_memorias_rom.pdf` (págs. PDF 1–3).

Cuando un problema exige implementar una función compleja (como convertir `ASCII`, aplicar desplazamientos, evaluar valor medio o convertir punto flotante a entero), se interpreta la dirección `i` como el empaquetamiento de todas las entradas (`0 <= i < 2^m`) y se almacena en `ROM[i]` el resultado empaquetado de `n` bits.

```c
/* Patrón estándar en C para generar el contenido de una ROM (Diapositiva P4, pág. 7) */
#include <stdint.h>

#define CANT_PALABRAS (1u << m)   /* 2^m palabras; usar uint32_t / uint64_t si m >= 16 */

uint16_t ROM[CANT_PALABRAS];      /* Tipo acorde al ancho n de palabra (8, 16, 32 bits) */

void cargarROM(void) {
    for (uint32_t i = 0; i < CANT_PALABRAS; i++) {
        uint8_t campoA = (i >> k) & MASCARA_A; /* Extrae campo A desde los bits altos */
        uint8_t campoB = i & MASCARA_B;        /* Extrae campo B desde los bits bajos */
        ROM[i] = calcular_salida(campoA, campoB);
    }
}
```

---

---

## 2. Expansión de memorias `ROM`: `CS`, `OE` y lógica de tercer estado

> **Siglas de esta sección**
> - **CS** (*Chip Select*): selección lógica del integrado (`CS = 0` fuerza salidas a `0` en el modelo del curso)
> - **OE** (*Output Enable*): habilitación eléctrica de salida (`OE = 0` pone salidas en alta impedancia `Z`)
> - **Z**: tercer estado o alta impedancia (salida eléctricamente desconectada del bus)

### 2.1 Significado oficial de `CS`, `OE` y tercer estado (*tri-state*)

> **Fuente (apunte oficial y Clase 07 (2022)):** Síntesis de `T03_2026_apunte_cap06_memorias_rom_v5.pdf` (págs. PDF 9–12) y `T03_2022_clase_07_circuitos_combinatorios_2_y_rom.md` (`p021`–`p028`, `01:41:56–02:17:55`).

| Señal / Estado | Valor `1` | Valor `0` | Propósito y advertencia crítica del curso |
|---|---|---|---|
| **`CS` (*Chip Select*)** | Salida normal según dirección | **Todas las salidas en `0` lógico** | En memorias modernas pasa a bajo consumo/triestado, pero **en el curso se modela poniendo salidas a `0`**. |
| **`OE` (*Output Enable*)** | Salida lógica normal (`0` o `1`) | **Salidas en alta impedancia `Z`** | Corta ambos transistores de salida; permite unir cables (**OR cableado**) sin cortocircuito, siempre que **como máximo un chip** tenga `OE = 1`. |
| **Búfer *tri-state*** | `Salida = Entrada` (identidad) | `Salida = Z` (cable cortado) | **Indispensable** tras compuertas `OR` o `MUX`, ya que las compuertas lógicas comunes **no propagan el estado `Z`**. |

- **Por qué no se pueden unir dos salidas lógicas sin tercer estado:** si una salida entrega `1` (`VCC`) y otra `0` (`GND`) sobre el mismo cable, se produce un **cortocircuito directo entre `VCC` y `GND`** con resistencia casi nula y corriente destructiva por Ley de Ohm ($I = V / R$).
- **Riesgo de retardo en la conmutación de `OE` (*Práctico 4 (2026) · Pregunta teórica (d)*):** cuando un bit de dirección `A_k` selecciona entre dos chips usando un inversor en uno de los caminos hacia `OE`, el retardo $T_p$ del inversor puede provocar un breve instante en que ambos chips tengan `OE = 1` simultáneamente (contención de bus / cortocircuito transitorio si sus datos difieren) o ambos `OE = 0` (salida flotante).
- **Regla obligatoria de diseño:** toda `ROM` compuesta que construyas debe ser **completa** (tener `CS` y `OE` externos funcionales sobre toda la memoria resultante).

### 2.2 Árbol de decisión y los tres casos de expansión de `ROM`s

> **Fuente (apunte oficial, Clase 07 (2022) y Diapositiva P4):** Basado en `T03_2026_apunte_cap06_memorias_rom_v5.pdf` (págs. PDF 6–12), `T03_2022_clase_07_circuitos_combinatorios_2_y_rom.md` (`p016`–`p028`), `T03_2026_diapo_practico_04_memorias_rom.pdf` (págs. PDF 4–8) y `2026_parcial_1_solucion.pdf` (pág. PDF 8).

```mermaid
flowchart TD
    IN["Objetivo: ROM de P_req palabras x W_req bits con chips P_disp x W_disp"] --> C1{"Comparar P y W"}
    C1 -->|"W_req > W_disp y P_req = P_disp"| K1["Caso 1: Mayor ancho de palabra -> A, CS y OE en paralelo; concatenar salidas"]
    C1 -->|"P_req > P_disp y W_req = W_disp"| K2["Caso 2: Mas palabras -> Bits bajos en paralelo; bits altos a OE con AND para OR cableado"]
    C1 -->|"P_req > P_disp y W_req < W_disp"| K3["Caso 3: Mas palabras con menor ancho -> MUX en salidas + buffers tri-state con OE"]
    K1 --> MIX["Si faltan ambos (P_req > P_disp y W_req > W_disp): combinar Caso 1 y Caso 2 por bloques"]
    K2 --> MIX
```

```text
CASO 1 — Mayor ancho de palabra: 1K × 8 a partir de dos chips de 1K × 4 (10 líneas A[9..0])
         A[9..0] -----------------------+-----------------------+
         CS ----------------------------|-------.               |-------.
         OE ----------------------------|-------|-------.       |-------|-------.
                                        v       v       v       v       v       v
                                  +-------------------------+ +-------------------------+
                                  | ROM 1K×4 (parte alta)   | | ROM 1K×4 (parte baja)   |
                                  | A[9..0]   CS    OE      | | A[9..0]   CS    OE      |
                                  +------------+------------+ +------------+------------+
                                               | D[3..0]                   | D[3..0]
                                               v                           v
                                         S[7..4]                     S[3..0]

CASO 2 — Más palabras (estándar con OR cableado por OE): 2K × 8 con dos chips de 1K × 8 (11 líneas A[10..0])
         A[9..0]  ---------------------> (en paralelo a ambas ROMs 1K×8)
         CS       ---------------------> (en paralelo al CS de ambas ROMs 1K×8)
         OE_sup   = OE · A10             -> OE de ROM superior (direcciones 1024..2047)
         OE_inf   = OE · A10'            -> OE de ROM inferior (direcciones 0..1023)
         Salidas  : S[7..0] = cableado directo de D_sup[7..0] con D_inf[7..0] (nunca conducen juntas)

CASO 3 — Más palabras con menor ancho: 2K × 8 a partir de una ROM de 1K × 16 (Clase 07 (2022) / Parcial 2026)
         A[9..0]  ---------------------> A[9..0] de ROM 1K×16
         CS       ---------------------> CS de ROM 1K×16
         VCC (1)  ---------------------> OE interno de ROM 1K×16 (siempre activa; OE real va al final)
         Salidas de 1K×16: D[15..8] y D[7..0] entran a 8 MUX 2:1 controlados por A10:
           - Si A10 = 1 -> salen D[15..8]    ; Si A10 = 0 -> salen D[7..0]
         Salida de los MUX -> 8 búferes tri-state controlados por la señal externa OE -> S[7..0]
```

*(Nota del Apunte Cap. 6, pág. 12: es correcto conectar `VCC` al `OE` de la `ROM` interna del Caso 3 porque las salidas `D[15..0]` entran a compuertas lógicas que jamás deben recibir alta impedancia flotante; la puesta en tercer estado de toda la `ROM` compuesta la garantizan los búferes triestado finales gobernados por el `OE` externo).*

---

---

## 3. Fundamentos secuenciales, sincronismo y reloj

> **Siglas de esta sección**
> - **AND**: compuerta lógica conjunción (*Y*)
> - **CLK** (*Clock*): señal de reloj síncrona (activa por flanco)
> - **E / E'**: estado actual y estado siguiente de un sistema secuencial
> - **G** (*Gate*): entrada de habilitación síncrona por nivel
> - **n / n+1**: instante discreto actual y período de reloj inmediatamente siguiente
> - **T / f**: período de la señal de reloj (`T`) y frecuencia (`f = 1 / T`)
> - **t_prop**: tiempo de propagación acumulado en el camino lógico combinatorio más largo
> - **X / Z**: vector de entradas (`X`) y vector de salidas (`Z`) del circuito

> **Fuente (material oficial del curso):** Resumen esquemático basado en `T04_2026_apunte_cap07_flip_flops_v5.pdf` (págs. PDF 2–4), `T04_2022_clase_08_circuitos_secuenciales_1.md` (`p001`–`p012`, `00:00:01–01:00:35`) y `2026_guia_p2_01_circuitos_secuenciales.pdf` (págs. 1–2).

Un circuito **combinatorio** calcula sus salidas exclusivamente a partir de la combinación actual de sus entradas (`Z = f(X)`): todas las señales fluyen hacia adelante en niveles sucesivos de compuertas. Un circuito **secuencial**, en cambio, posee **realimentación** (salidas que reingresan como entradas) y **memoria**: ante las mismas entradas presentes, la salida puede tomar valores distintos según la historia previa de entradas (`Clase 08 (2022)`, `00:05:03–00:15:07`).

| Dimensión | Circuito combinatorio | Circuito secuencial |
|---|---|---|
| Dependencia funcional | `Z(n) = f(X(n))` | `Z(n) = G(X(n), E(n))` y `E(n+1) = H(X(n), E(n))` |
| Flujo topológico | Acíclico (de izquierda a derecha por niveles) | Realimentado (una o más salidas vuelven como entradas) |
| Noción de tiempo | No requiere instantes discretos en su tabla de verdad | Opera sobre tiempo discreto (`n`, `n+1`, `n+2`, ...) |
| Elemento constructivo base | Compuertas lógicas, multiplexores, decodificadores, memorias de solo lectura | Biestables (cerrojos y flip-flops) más lógica combinatoria |

```mermaid
flowchart LR
    X["Entradas X(n)"] --> H["Logica combinatoria H (proximo estado)"]
    X --> G["Logica combinatoria G (salida)"]
    H -->|"E(n+1) por calcular"| MEM["Elementos de memoria (Flip-Flops)"]
    CLK["Reloj CLK (flancos n, n+1)"] --> MEM
    MEM -->|"Estado actual E(n)"| G
    MEM -->|"Realimentacion E(n)"| H
    G --> Z["Salidas Z(n)"]
```

> **Fuente (diagrama anterior):** Paráfrasis esquemática de `T05_2026_apunte_cap11_circuitos_secuenciales_v5.pdf` (pág. PDF 2) y `T04_2022_clase_10_circuitos_secuenciales_3_contadores_ram.md` (`p014`–`p015`, `01:05:32–01:15:44`).

### Sincronismo por nivel frente a sincronismo por flanco y límite de frecuencia

En circuitos reales, las compuertas tienen tiempos de propagación distintos según variaciones físicas de fabricación. Para diseñar circuitos confiables sin compensar manualmente retardos con compuertas ficticias (*dummy*), el curso trabaja exclusivamente con **circuitos sincrónicos**, donde una señal periódica de reloj marca los instantes discretos en que las entradas se **consideran válidas** (`Clase 08 (2022)`, `00:30:20–00:45:28`):

| Aspecto | Control por nivel (`G`) | Control por flanco (`CLK`, triángulo) |
|---|---|---|
| Cuándo observa las entradas | Durante **todo el tiempo** en que `G = 1` (el circuito es transparente) | **Únicamente** en la transición instantánea de `0 → 1` (flanco ascendente) o `1 → 0` (descendente) |
| Construcción típica | Compuertas `AND` habilitadas por `G` delante del cerrojo básico | Dos etapas por nivel en cascada con reloj negado en la segunda (maestro-esclavo) |
| Problema con onda cuadrada | Una onda cuadrada pasa medio período en `1`, ventana demasiado larga para que las entradas no varíen o no pasen por combinaciones prohibidas | Ninguno: la duración del nivel alto (`1`) no afecta el muestreo puntual del flanco |
| Uso en el curso | Solo para explicar el cerrojo R-S sincrónico y la estructura interna del J-K | Todos los flip-flops de diseño (`D`, `T` y `J-K`) |

```text
Restricción física de velocidad del reloj (Clase 08 (2022), 00:35:26–00:45:28):

  f = 1 / T          (frecuencia = inversa del período)

  Condición obligatoria de validez:
  sum(t_prop en el camino combinatorio más largo) < T

  Si T es menor que la suma de los tiempos de propagación:
  -> El flanco n+1 muestrea señales que todavía están conmutando.
  -> El reloj NO hace válidas las entradas; define cuándo se las considera válidas.
```

---

---

## 4. Latches SR y Flip-Flops SR, D, T y JK

> **Siglas de esta sección**
> - **CE** (*Clock Enable*): entrada de habilitación síncrona del reloj
> - **clear**: entrada asíncrona activa en bajo que fuerza `Q = 0`
> - **CLK** (*Clock*): señal de reloj por flanco
> - **D** (*Data*): entrada de datos del flip-flop D
> - **FF** (*Flip-Flop*): biestable sincrónico (habitualmente por flanco)
> - **G** (*Gate*): habilitación por nivel en cerrojo sincrónico
> - **J, K**: entradas del flip-flop JK (`J` actúa como `S`, `K` actúa como `R`, y `11` conmuta)
> - **NOR**: compuerta lógica `OR` negada (`(A + B)'`)
> - **Q / Q'**: salida almacenada del biestable (`Q`) y su complemento (`Q'` o `Q̄`)
> - **Qn / Qn+1**: valor de `Q` antes (`n`) y después (`n+1`) del evento de reloj
> - **R / S** (*Reset / Set*): entradas de puesta a `0` (`R`) y puesta a `1` (`S`)
> - **set** (*Preset*): entrada asíncrona activa en bajo que fuerza `Q = 1`
> - **T** (*Toggle*): entrada de conmutación del flip-flop T

> **Fuente (material oficial del curso):** Resumen directo de `T04_2026_apunte_cap07_flip_flops_v5.pdf` (págs. PDF 2–9), `T04_2022_clase_08_circuitos_secuenciales_1.md` (`p002`–`p025`, `00:05:03–02:03:30`) y `2026_guia_p2_01_circuitos_secuenciales.pdf` (págs. 2–4).

### 4.1 El latch R-S asíncrono (dos NOR cruzadas) y su versión sincrónica

El biestable elemental se construye con dos compuertas `NOR` cuyas salidas realimentan las entradas opuestas (`T04_2026_apunte_cap07_flip_flops_v5.pdf` págs. PDF 2–3; `Clase 08 (2022)`, `00:00:01–00:30:17`):

```text
Latch R-S asíncrono (dos NOR):           Versión R-S sincrónica por nivel (G):

  R ----+---\                              R ----\
        |NOR )o--+---> Q                         |AND)--- R_int ---+---\
      +-+---/    |                         G ----+                 |NOR )o--+---> Q
      |          |                               |               +-+---/    |
      +----+  +--+                               +----+          |          |
           |  |                                       |          +----+  +--+
      +----+  +--+                         S ----\    |               |  |
      |          |                               |AND)+-- S_int -+    |  +--+
      +-+---\    |                               +---/           |    |     |
        |NOR )o--+---> Q'                  (si G=0 -> R_int=0,   +-+---\    |
  S ----+---/                               S_int=0 -> conserva)   |NOR )o--+---> Q'
                                                                   +---/
```

| `Rn` | `Sn` | `Qn+1` | `Q'n+1` | Análisis circuital y motivo de la fila prohibida |
|---:|---:|---|---|---|
| `0` | `0` | `Qn` | `Q'n` | Ambas combinaciones estables (`Q=0, Q'=1` o `Q=1, Q'=0`) son consistentes; **recuerda** la última entrada que estuvo en `1` |
| `0` | `1` | `1` | `0` | `S = 1` fuerza el `NOR` inferior a `0` (`Q' = 0`); luego `0 NOR 0 = 1` en el `NOR` superior (`Q = 1`, *set*) |
| `1` | `0` | `0` | `1` | `R = 1` fuerza el `NOR` superior a `0` (`Q = 0`); luego `0 NOR 0 = 1` en el `NOR` inferior (`Q' = 1`, *reset*) |
| `1` | `1` | `—` | `—` | **Prohibida:** ambos `NOR` dan `0` (`Q = Q' = 0`); si `R` y `S` bajan juntos a `0`, ocurre una **indeterminación lógica** |

> **Por qué se prohíbe `R = S = 1` (`Clase 08 (2022)`, `00:20:09–00:30:17`):** El problema no es solo que `Q = Q' = 0` rompa la complementariedad, sino la transición `11 → 00`. En el modelo lógico ambas salidas deberían pasar a `1` y luego forzarse mutuamente a `0`, quedando indeterminado cuál queda en `1` y cuál en `0`. En la física real, gana la compuerta con tiempo de propagación apenas menor (resultado impredecible a nivel lógico).

### 4.2 Flip-Flops D, T y J-K: ecuaciones, mapa de Karnaugh y conversión universal

1. **Flip-Flop D (*Data*):** Se obtiene haciendo `S = D` y `R = D'` sobre un R-S (por lo que nunca aparece `R = S = 1`). Almacena un bit de memoria en cada flanco ascendente de `CLK`: `Qn+1 = Dn`.
2. **Flip-Flop T (*Toggle*):** Si `T = 0`, mantiene `Qn`; si `T = 1`, invierte su salida en cada flanco (`Qn+1 = Q'n`). Ecuación característica: `Qn+1 = T'·Qn + T·Q'n = T ⊕ Qn`.
3. **Flip-Flop J-K (Maestro-Esclavo):** Resuelve definitivamente el caso `11` encadenando dos R-S sincrónicos por nivel (`FF1` habilitado con `CLK`, `FF2` habilitado con `CLK'`) y realimentando `Q` y `Q'` mediante compuertas `AND` (`J·Q'` hacia `FF1`, `K·Q` hacia `FF1`). Como `Q` y `Q'` del maestro/esclavo son siempre opuestas, el `FF1` nunca recibe `11`, y las entradas del `FF2` permanecen estables mientras su `G` vale `1` (`T04_2026_apunte_cap07_flip_flops_v5.pdf` págs. PDF 6–8; `Clase 08 (2022)`, `01:05:42–01:35:59`).

```text
Deducción de la ecuación característica del Flip-Flop J-K (Clase 08 (2022), 01:36:01–01:41:01):

  J  K  Qn | Qn+1            Mapa de Karnaugh para Qn+1 (filas Qn, cols JK):
  ---------+-----
  0  0  0  |  0  (mantiene)         JK
  0  0  1  |  1               Qn \  00  01  11  10
  0  1  0  |  0  (reset)      ---+----------------
  0  1  1  |  0               0  |  0   0  [1] [1]   -> Grupo J·Q'n (cols 11,10; fila 0)
  1  0  0  |  1  (set)        1  | [1]  0   0  [1]   -> Grupo K'·Qn (cols 00,10; fila 1)
  1  0  1  |  1
  1  1  0  |  1  (invierte)   Ecuación característica:
  1  1  1  |  0                 Qn+1 = Jn·Q'n + K'n·Qn
```

> **Corrección crítica de clase (`Clase 08 (2022)`, `01:36:01–01:41:01` y `2026_guia_p2_01_circuitos_secuenciales.pdf` pág. 3):** No deduzcas la ecuación característica mirando el circuito interno maestro-esclavo. En el dibujo aparece `K·Q`, pero en la ecuación el segundo término es **`K'n·Qn`** (porque `K = 0` permite que un `1` previo en `Q` se conserve).

| Tipo de FF | Tabla reducida (`Qn+1`) | Ecuación característica | Emulación usando J-K (universal) |
|---|---|---|---|
| **D** | `0 → 0`, `1 → 1` | `Qn+1 = Dn` | `J = D`, `K = D'` |
| **T** | `0 → Qn`, `1 → Q'n` | `Qn+1 = T'·Qn + T·Q'n` | `J = T`, `K = T` |
| **J-K** | `00 → Qn`, `01 → 0`, `10 → 1`, `11 → Q'n` | `Qn+1 = Jn·Q'n + K'n·Qn` | Base universal (emula R-S con `J = S, K = R` sin prohibición en `11`) |

### 4.3 Tabla de excitación unificada y cronograma comparativo por flanco vs nivel

En síntesis secuencial partimos de la transición deseada `Qn → Qn+1` y necesitamos saber qué entradas síncronas debemos presentar en el instante `n`. Allí surge la **tabla de excitación** (`Clase 10 (2022)`, `01:51:26–02:01:36`):

| Transición `Qn → Qn+1` | `Dn` | `Tn` | `Jn` | `Kn` | Razonamiento para J-K (por qué aparecen las `x`) |
|---|---|---|---|---|---|
| `0 → 0` | `0` | `0` | `0` | `x` | Sirven `00` (mantener) y `01` (reset); basta exigir `J = 0` |
| `0 → 1` | `1` | `1` | `1` | `x` | Sirven `10` (set) y `11` (invertir); basta exigir `J = 1` |
| `1 → 0` | `0` | `1` | `x` | `1` | Sirven `01` (reset) y `11` (invertir); basta exigir `K = 1` |
| `1 → 1` | `1` | `0` | `x` | `0` | Sirven `00` (mantener) y `10` (set); basta exigir `K = 0` |

```text
Cronograma comparativo: Control por nivel (G) vs Flanco ascendente (CLK)
(Suponiendo estado inicial Q = 0 en todos los biestables; flancos marcados con ^)

          ___     ___     ___     ___     ___
CLK/G ___|   |___|   |___|   |___|   |___|   |___
         ^       ^       ^       ^       ^
         n=0     n=1     n=2     n=3     n=4

D / J ____---_____-------________-----___________   (D cambia incluso mientras CLK=1)
K     ____________-------________________--------

Q_D   ___/---------------\_______/-------\_______   Latch D por nivel (G): copia cambios mientras G=1
Q_D   ___/-------\_______________/-------\_______   FF D por flanco (CLK): muestrea solo en cada ^
Q_T   ___/-------\_______/---------------\_______   FF T por flanco (con T = señal D/J): conmuta en ^ si T=1
Q_JK  ___/-------\_______/-------\_______________   FF JK por flanco: n=0(10->1), n=1(11->0), n=2(00->0), n=3(10->1), n=4(01->0)
```

> **Fuente (cronograma):** Análisis propio verificado contra las definiciones de `T04_2026_apunte_cap07_flip_flops_v5.pdf` (págs. PDF 4–8) y `Clase 08 (2022)` (`00:45:30–01:35:59`).

### 4.4 Entradas asíncronas (`clear` / `set`) y habilitación de reloj (`CE`)

1. **Entradas asíncronas `clear` y `set` (`T04_2026_apunte_cap07_flip_flops_v5.pdf` pág. PDF 8; `Clase 08 (2022)`, `01:41:04–01:51:08`):**
   - Al energizar un circuito no se conoce el valor inicial guardado en los flip-flops. Para llevarlos a un estado inicial conocido (p. ej., mediante la señal *Power Good* de la fuente o un botón de *reset*), se usan entradas **asíncronas** que actúan por nivel de forma inmediata sin esperar al reloj.
   - Son **activas en bajo (`0`)** porque una entrada desconectada se interpreta electrónicamente como `1`; si fueran activas en `1`, quedarían disparadas todo el tiempo.
   - **Regla física:** Nunca activar `clear` y `set` simultáneamente en `0`. Si el estado inicial de un bit es `0`, la línea `reset` (activa en `0`) va a su `clear`; si es `1`, va a su `set` (negando antes si la señal global de `reset` fuese activa en `1`).
2. **Habilitación síncrona del reloj (`CE`, *Clock Enable*) (`T04_2026_apunte_cap07_flip_flops_v5.pdf` pág. PDF 9; `Clase 08 (2022)`, `01:51:10–02:03:30`):**
   - Si quisiéramos almacenar un dato en un FF D solo en ciertos ciclos, poner una compuerta `AND` entre `CLK` y una señal de habilitación es **peligroso**: mientras `CLK = 1`, cualquier transición transitoria en la lógica de selección genera **pulsos espurios (*glitches*)** que reescriben el flip-flop con valores erróneos y desincronizan el reloj.
   - **Solución segura:** Dejar `CLK` conectado directamente al reloj común del sistema e insertar un multiplexor 2×1 antes de la entrada `D` interna del biestable:

```text
Implementación interna segura de Clock Enable (CE) en FF D:

  Q  ----+---\
         |AND )--+
  CE' ---+---/   |    +---\          +-------+
                 +----| OR )--- D_in | D   Q |----+---> Q
  D  ----+---\   |    +---/          |       |    |
         |AND )--+              CLK->|>      |    |
  CE ----+---/                       +-------+    |
  |                                               |
  +-----------------------------------------------+ (realimenta Q cuando CE = 0)

  Ecuación interna:  D_interno = CE · Dn + CE' · Qn
  Comportamiento:    CE = 0 -> Qn+1 = Qn (conserva)  |  CE = 1 -> Qn+1 = Dn (carga)
```

---

---

## 5. Registros, registros de desplazamiento y contadores

> **Siglas de esta sección**
> - **CE** (*Clock Enable*): habilitación síncrona de escritura
> - **CLK** (*Clock*): señal de reloj síncrona
> - **ENT**: señal de entrada cuyos flancos ascendentes cuenta un contador en cascada
> - **OE** (*Output Enable*): habilitación tri-estado de salida
> - **Qn / Dn**: salidas actuales y entradas D de los `k` flip-flops del registro o contador
> - **x**: valor indiferente (*don't care*, `0` o `1` a conveniencia en Karnaugh)

> **Fuente (material oficial del curso):** Basado en `T04_2026_apunte_cap08_contadores_v5.pdf` (págs. PDF 2–8), `T04_2026_apunte_cap09_memorias_ram_v5.pdf` (págs. PDF 2–4), `T04_2022_clase_09_circuitos_secuenciales_2_flip_flops.md` (`p001`–`p015`, `00:00:02–01:16:20`), `T05_2022_clase_11_maquinas_de_estado_y_diseno_secuencial.md` (`p014`, `01:06:07–01:11:07`) y `2026_guia_p2_01_circuitos_secuenciales.pdf` (págs. 5–6).

### 5.1 Registros paralelos y registros de desplazamiento

- **Registro paralelo de `n` bits:** Conjunto de `n` flip-flops tipo D que comparten el mismo `CLK`, una señal común de habilitación `CE` (para decidir cuándo cargar una nueva palabra de `n` bits) y, habitualmente, buffers de tercer estado controlados por `OE` a la salida (`T04_2026_apunte_cap09_memorias_ram_v5.pdf` págs. PDF 2–4; `Clase 09 (2022)`, `01:21:21–01:26:22`). Es una memoria de **una sola palabra** con entradas (`D0..Dn-1`) y salidas (`Q0..Qn-1`) separadas.
- **Registro de desplazamiento (*shift register*):** Se conectan `k` flip-flops D con reloj común en cadena (`Q_0 → D_1`, `Q_1 → D_2`, ..., `Q_{k-2} → D_{k-1}`), ingresando un bit serial por `D_0`. En cada flanco ascendente de `CLK`, la ventana de los últimos `k` bits recibidos avanza una posición (base de comparadores seriales y sumadores de ventana deslizante como los Ejercicios 3 y 5 del Práctico 5 (2025)).

### 5.2 Contadores asíncronos (*ripple*) con flip-flops T en cascada

Un flip-flop T con `T = 1` conmuta en cada flanco ascendente, por lo que su salida tiene frecuencia `f / 2` (**divisor de frecuencia por 2**). Encadenando `k` flip-flops T con `T = 1` se obtiene un contador binario de módulo `2^k` (`T04_2026_apunte_cap08_contadores_v5.pdf` págs. PDF 2–4; `Clase 09 (2022)`, `00:05:03–00:25:09`):

- **Descendente (`2^k - 1 → 0`):** `ENT` entra al `CLK` de `FF0`, y `Q_i` entra al `CLK` de `FF_{i+1}`. Partiendo de `000`, en el primer flanco `Q0` pasa `0→1`, generando un flanco ascendente para `Q1` (`0→1`), que genera un flanco para `Q2` (`0→1`), saltando de `000` a `111` (`7`), luego `6, 5, 4, 3, 2, 1, 0`.
- **Ascendente (`0 → 2^k - 1`):** Se toma `Q'_i` como salida del contador, o se conecta `Q'_i` al `CLK` del flip-flop siguiente (para que el flanco ascendente ocurra cuando `Q_i` baja de `1` a `0`).
- **Limitación y truco no cíclico:** Solo cuentan módulos potencia de 2 (`2^k`) y acumulan retardos de propagación en cascada. Si se desea detener la cuenta en un valor final (no cíclico), **no se debe cortar `CLK`**: se detecta el código final con un comparador y se lleva `T = 0` (`Clase 11 (2022)`, `01:01:05–01:11:07`).

```mermaid
flowchart LR
    subgraph ASYNC["Contador asincrono (ripple) descendente 3 bits con FF T"]
        direction LR
        ONE["1 logico"] --> T0["T0=1"]
        ENT["ENT (80 Hz)"] --> CLK0["CLK0"]
        T0 --> FF0["FF0 (Q0: 40 Hz)"]
        CLK0 --> FF0
        FF0 -->|"Q0 al CLK1"| FF1["FF1 (Q1: 20 Hz)"]
        FF1 -->|"Q1 al CLK2"| FF2["FF2 (Q2: 10 Hz)"]
    end
    subgraph SYNC["Contador sincrono modulo arbitrario N con FF D"]
        direction LR
        CLK["Reloj comun CLK"] --> REGS["Banco FF D (Q3..Q0)"]
        REGS -->|"Realimentacion Q(n)"| COMB["Logica combinatoria D(n) = f(Q(n))"]
        COMB -->|"Proximo estado"| REGS
        RST["Reset asincrono -> clear/set"] --> REGS
    end
```

> **Fuente (diagrama anterior):** Síntesis de `T04_2026_apunte_cap08_contadores_v5.pdf` (págs. PDF 2–7) y `Clase 09 (2022)` (`00:05:03–01:16:20`).

### 5.3 Método general de contadores síncronos (ejemplo Gray 0–9 con FF D)

Para contar cualquier secuencia o módulo `N` (no necesariamente potencia de 2 ni en binario natural) todos los flip-flops comparten el mismo `CLK`, y la lógica combinatoria calcula el siguiente código (`T04_2026_apunte_cap08_contadores_v5.pdf` págs. PDF 4–7; `Clase 09 (2022)`, `00:25:16–01:11:17`):

1. Elegir secuencia y cantidad de bits `k = ⌈log2(estados)⌉` (`10` valores `0..9` en Gray requieren `4` FF D).
2. Armar la tabla `Actual (Qn) → Próximo (Qn+1)`.
3. Aplicar la ecuación característica (`Qn+1 = Dn` para D; o tabla de excitación para T/JK) para llevar todas las variables al mismo instante `n`.
4. Ordenar en orden binario (`0000..1111`) y completar los códigos no alcanzados con `x` (*don't care*).
5. Minimizar cada `D_i` por Karnaugh, dibujar con reloj común y conectar la línea de `reset` a `clear`/`set` según el estado inicial deseado.

```text
Contador síncrono código Gray de 0 a 9 (módulo 10) — Tabla de verdad ordenada:
(Códigos no usados -> 1000, 1001, 1010, 1011, 1110, 1111 = x x x x)

  Decimal | Q3 Q2 Q1 Q0 | D3 D2 D1 D0 (próximo)
  --------+-------------+----------------------
     0    | 0  0  0  0  |  0  0  0  1  (-> 1)
     1    | 0  0  0  1  |  0  0  1  1  (-> 2)
     3    | 0  0  1  0  |  0  1  1  0  (-> 4)
     2    | 0  0  1  1  |  0  0  1  0  (-> 3)
     7    | 0  1  0  0  |  1  1  0  0  (-> 8)
     6    | 0  1  0  1  |  0  1  0  0  (-> 7)
     4    | 0  1  1  0  |  0  1  1  1  (-> 5)
     5    | 0  1  1  1  |  0  1  0  1  (-> 6)
    10..15| 1  0  *  *  |  x  x  x  x  (no usados)
     8    | 1  1  0  0  |  1  1  0  1  (-> 9)
     9    | 1  1  0  1  |  0  0  0  0  (-> 0, cierra ciclo)
    14,15 | 1  1  1  *  |  x  x  x  x  (no usados)
```

```text
Mapas de Karnaugh (Q3Q2 en filas, Q1Q0 en columnas) — Verificados para secuencia 0..9:

  D3:      00  01  11  10                  D2:      00  01  11  10
      00 | 0   0   0   0                       00 | 0   0   0   1
      01 | 1   0   0   0                       01 | 1   1   1   1
      11 | 1   0   x   x                       11 | 1   0   x   x
      10 | x   x   x   x                       10 | x   x   x   x
  D3 = Q2·Q1'·Q0'                          D2 = Q3'·Q2 + Q3·Q0' + Q1·Q0'

  D1:      00  01  11  10                  D0:      00  01  11  10
      00 | 0   1   1   1                       00 | 1   1   0   0
      01 | 0   0   0   1                       01 | 0   0   1   1
      11 | 0   0   x   x                       11 | 1   0   x   x
      10 | x   x   x   x                       10 | x   x   x   x
  D1 = Q2'·Q0 + Q1·Q0'                     D0 = Q3·Q0' + Q2'·Q1' + Q2·Q1
```

> **Corrección explícita (`2026_guia_p2_01_circuitos_secuenciales.pdf` pág. 6 vs `T04_2026_apunte_cap08_contadores_v5.pdf` págs. PDF 5–7):** El apunte impreso diseña el contador Gray de **1 a 10** (termina en `1111 → 0001`), por lo que en `1101` exige `D0 = 1` y obtiene `D0 = Q3 + Q2'·Q1' + Q2·Q1` (y `D3 = Q1'·Q0' + Q3·Q1'`). En la `Clase 09 (2022)` (`00:35:34–01:06:08`), en cambio, el docente planteó **0 a 9** (`1101 → 0000`, que necesita `D0 = 0`), por lo que en `0–9` el primer término de `D0` **debe** ser **`Q3·Q0'`**, no `Q3`.

---

---

## 6. Memorias RAM internas: SRAM, DRAM, decodificación y expansión

> **Siglas de esta sección**
> - **Am**: bus de `m` líneas de dirección (`A_0 .. A_{m-1}`) para seleccionar `2^m` palabras
> - **CAB / CAR** (*Column Address Buffer / Register*): registro interno de dirección de columna en DRAM
> - **CAS / RAS** (*Column / Row Address Strobe*): señales de carga de dirección de columna y fila en DRAM
> - **CMOS** (*Complementary Metal Oxide Semiconductor*): tecnología de bajo consumo usada en NVRAM de PC
> - **CS** (*Chip Select*): habilitación lógica del chip (`CS = 0` fuerza salidas a `0`)
> - **DDR / SDRAM** (*Double Data Rate / Synchronous DRAM*): memorias dinámicas síncronas (transferencia en ambos flancos)
> - **DIMM / SIMM / RIMM**: módulos de memoria (*Dual / Single / Rambus In-line Memory Module*)
> - **DRAM** (*Dynamic RAM*): memoria dinámica (1 transistor + capacitor parásito por bit, requiere refresco)
> - **NVRAM** (*Non-Volatile RAM*): SRAM de bajo consumo respaldada con batería/pila
> - **OE** (*Output Enable*): habilitación eléctrica tri-estado (`OE = 0` pone salida en alta impedancia `Z`)
> - **RAB / RAR** (*Row Address Buffer / Register*): registro interno de dirección de fila en DRAM
> - **RAM** (*Random Access Memory*): memoria de lectura/escritura y acceso directo (`2^m × n` bits)
> - **R/W'** (*Read / Write'*): control de operación (`1` = lectura, `0` = escritura)
> - **SRAM** (*Static RAM*): memoria estática basada en flip-flops D (6 transistores por bit, sin refresco)
> - **VRAM / GDDR**: memoria de video de doble puerto (*Video RAM*) y variantes gráficas modernas (*Graphics DDR*)
> - **Z**: tercer estado eléctrico o alta impedancia (desconexión eléctrica para OR cableado)

> **Fuente (material oficial del curso):** Resumen esquemático de `T04_2026_apunte_cap09_memorias_ram_v5.pdf` (págs. PDF 2–13), `T04_2022_clase_09_circuitos_secuenciales_2_flip_flops.md` (`p016`–`p028`, `01:11:17–02:17:27`), `T04_2014_clase_09_memorias_1.md` (`p002`–`p012`, `00:05:22–00:55:55`), `2019_parcial_solucion.pdf` (págs. 2–3) y `2021_parcial_solucion.pdf` (págs. 1, 4).

### 6.1 Por qué la RAM es un circuito secuencial y organización interna de SRAM (`2^m × n`)

Una memoria **RAM** es un **circuito secuencial** porque su salida al leer una dirección no depende solo de la dirección actual, sino del dato que fue escrito **previamente** en esa posición (almacena estado en sus `2^m × n` bits) (`Práctico 5 (2025) · Pregunta teórica b`). El nombre *Random* se acuñó históricamente para distinguir el acceso **directo** en tiempo constante frente a las primeras memorias acústicas o de cubas de mercurio, cuyo acceso era estrictamente secuencial (`Clase 09 (2022)`, `01:11:17–01:21:21`).

En una **SRAM** con pines de datos bidireccionales compartidos (`D_0 .. D_{n-1}`):
1. Un **decodificador** de `m` bits activa exactamente una línea `Sel_j` entre `0` y `2^m - 1`.
2. Cada celda `Dij` es un flip-flop D con su `CLK` conectado al reloj común y su habilitación `CE` activada solo cuando se selecciona su palabra y se está escribiendo: `CE_j = Sel_j · (R/W')' · CS`.
3. Para leer sin provocar cortocircuitos al enfrentar salidas de distintas palabras sobre el mismo bus `D_i`, la salida `Q` de cada celda pasa por un **buffer tri-estado** habilitado por `Sel_j · (R/W') · CS · OE`, permitiendo un **OR cableado** seguro (`T04_2026_apunte_cap09_memorias_ram_v5.pdf` págs. PDF 4–5; `Clase 09 (2022)`, `01:26:22–01:51:35`).

```mermaid
flowchart TD
    ADDR["Bus de direcciones A(m-1..0)"] --> DEC["Decodificador m a 2^m"]
    DEC -->|"Linea Sel_j = 1"| CE_LOG["Logica de escritura: CE_j = Sel_j · (R/W')' · CS"]
    RW["R/W' (1=Lee, 0=Escribe) y CS"] --> CE_LOG
    CLK["Reloj comun CLK"] --> FF["Celda FF D (bit j,i): D_in = CE_j·D_i + CE_j'·Q"]
    CE_LOG --> FF
    DATA["Pin bidireccional D_i"] -->|"Escritura (R/W'=0)"| FF
    FF -->|"Q"| TRI["Buffer tri-estado"]
    CTRL["Control lectura: Sel_j · (R/W') · CS · OE"] --> TRI
    TRI -->|"Lectura (R/W'=1, OE=1) o Z"| DATA
```

> **Fuente (diagrama anterior):** Basado en `T04_2026_apunte_cap09_memorias_ram_v5.pdf` (págs. PDF 4–5) y `Clase 09 (2022)` (`01:31:24–01:51:35`).

### 6.2 DRAM: celda de 1 transistor, lectura destructiva, refresco y matriz `RAS/CAS`

Mientras un bit de **SRAM** requiere al menos **6 transistores**, la **DRAM** aprovecha la capacidad parásita de la junta de un transistor (más una resistencia parásita de fuga) para almacenar un bit como carga eléctrica usando **1 solo transistor por bit** (`T04_2026_apunte_cap09_memorias_ram_v5.pdf` págs. PDF 5–8; `Clase 09 (2022)`, `01:51:36–02:11:51`):

- **Lectura destructiva:** Medir la carga vacía el capacitor parásito; la electrónica interna de la DRAM reescribe automáticamente el dato leído en el mismo ciclo.
- **Refresco (*refresh*):** Las corrientes de fuga descargan el capacitor con el tiempo; hay que leer periódicamente todas las celdas antes de perder la carga.
- **Organización matricial (`m/2` pines):** Para reducir patitas del encapsulado y acelerar el refresco, la dirección de `m` bits se parte en **fila** (cargada en `RAB`/`RAR` con `RAS`) y **columna** (cargada en `CAB`/`CAR` con `CAS`). Como al activar una fila se leen y recargan simultáneamente todos sus bits, basta barrer las `2^{m/2}` filas (en una DRAM de `4 Mbits = 2^22`, se usan `11` pines de dirección y solo `2^11 = 2048` ciclos de `RAS-refresh`, en lugar de `4.194.304`).

| Característica | SRAM (*Static RAM*) | DRAM (*Dynamic RAM*) |
|---|---|---|
| Elemento físico por bit | Flip-flop D (~6 transistores) | 1 transistor + capacitor parásito |
| Densidad y costo por bit | Menor densidad (~6× menos bits por chip), más cara | Muy alta densidad, más económica |
| Velocidad de acceso | Muy rápida (dirección completa en un paso; usada en cachés) | Más lenta (multiplexación `RAS`/`CAS` + ciclos de refresco) |
| Lectura y retención | No destructiva; sin refresco mientras haya alimentación | **Destructiva** (auto-reescritura) y **requiere refresco** periódico |
| Evolución y variantes | NVRAM / CMOS RAM (con pila), SRAM síncrona | FPM → EDO → BEDO → SDRAM (`PC-66/100/133`) → RDRAM / DDR a DDR5/6; VRAM / GDDR |

### 6.3 Bancos de memoria, decodificación (`CS` y `OE`) y expansión de palabras y bits

Aunque en las diapositivas históricas del curso la expansión se ilustra primero con memorias de solo lectura (`Clase 09 (2014)`, `00:10:30–00:55:55`), el mismo esquema de decodificación y control se aplica exactamente a bancos de **SRAM** (`Parcial 2019 · Preg. 4`, `Parcial 2021 · Preg. 3`):

```text
1) Expansión de ancho de palabra (ej. construir 2^m x 16 con dos chips 2^m x 8):
   - Bus A[m-1..0], R/W', CLK, CS y OE van en paralelo a ambos chips.
   - Chip 0 aporta D[7..0]; Chip 1 aporta D[15..8].

2) Expansión de cantidad de palabras (ej. construir 2^(m+1) x n con dos chips 2^m x n):
   - A[m-1..0], R/W' y CLK van en paralelo a ambos chips.
   - El bit alto A[m] selecciona el banco mediante decodificación sobre CS/OE:
       A[m] = 0 -> habilita Banco 0 (direcciones bajas 0 .. 2^m - 1)
       A[m] = 1 -> habilita Banco 1 (direcciones altas 2^m .. 2^(m+1) - 1)
   - Las salidas de datos D[n-1..0] de ambos bancos se unen mediante OR cableado
     (válido únicamente gracias al tercer estado Z controlado por OE).

3) Combinación de señales CS y OE en un chip (Parcial 2017 · Preg. 2):
   - CS = 1, OE = 1 -> salida activa con el contenido de la dirección seleccionada.
   - CS = 0, OE = 1 -> todas las salidas forzadas a 0 lógico.
   - CS = x, OE = 0 -> salidas en alta impedancia (Z), desconectadas del bus.
```

---

---

## 7. Práctica integrada: Expansión de ROM/RAM y Conversión de Flip-Flops

> **Siglas de esta sección**
> - **BCD** (*Binary-Coded Decimal*): codificación binaria de dígitos decimales `0..9` en 4 bits
> - **CE / CLK / OE / CS**: habilitación de reloj, reloj, habilitación de salida y selección de chip
> - **clear / set**: entradas asíncronas activas en bajo (`0` o `1` según especificación)
> - **D / T / J, K / R, S**: entradas de los distintos tipos de biestables
> - **MEF**: Máquina de Estados Finitos
> - **MUX**: multiplexor combinatorio
> - **RAM / ROM**: memoria de lectura-escritura / memoria de solo lectura
> - **x**: condición indiferente (*don't care*)

> **Fuente (ejercicios oficiales y resoluciones):** `T04_2026_taller_05_secuenciales_y_contadores.pdf` (pág. 1), `T04_2025_practico_05_secuenciales_contadores.pdf` (págs. 1–3), `T04_2023_practico_05_secuenciales_y_mef.pdf` (págs. 3–4), `T04_2026_diapo_practico_05_secuenciales_mef.pdf` (págs. 4–26), `2026_guia_p2_01_circuitos_secuenciales.pdf` (págs. 6, 13–14, 16), `2014_parcial_solucion.pdf`, `2016_parcial_solucion.pdf`, `2017_parcial_solucion.pdf`, `2018_parcial_solucion.pdf`, `2019_parcial_solucion.pdf`, `2020_parcial_solucion.pdf` y `2021_parcial_solucion.pdf`.

### 7.2 Conversión entre Flip-Flops (Parciales 2014, 2016 y 2020)

| Origen | Enunciado | Tabla / Ecuación de diseño | Circuito lógico equivalente |
|---|---|---|---|
| **Parcial 2020 · Preg. 2** (`2020_parcial_solucion.pdf` pág. 1–2) | Construir FF **T** usando FF **D** (metodología del curso) | Estados `0, 1`; entrada `T`; tabla `Qn T → Qn+1=D`: `00→0, 01→1, 10→1, 11→0` | `D = T·Q' + T'·Q = T ⊕ Q` (una `XOR` entre `T` y `Q` entrando a `D`) |
| **Parcial 2014 · Preg. 3a** (`2014_parcial_solucion.pdf` pág. 2) / Práctico 5 (2025) · (c) | Construir FF **J-K** usando FF **D** | Igualando ecuaciones características: `Qn+1 = Dn = J·Q'n + K'·Qn` | `D = J·Q' + K'·Q` (dos `AND` y una `OR` entrando a `D`) |
| **Parcial 2014 · Preg. 3b** (`2014_parcial_solucion.pdf` pág. 2–3) | Construir FF **D** usando FF **T** | Tabla excitación T: `DQ=00→0`, `01→1`, `10→1`, `11→0` | `T = D·Q' + D'·Q = D ⊕ Q` (invierte solo cuando `D != Q`) |
| **Parcial 2016 · Preg. 5** (`2016_parcial_solucion.pdf` pág. 3) | A partir de FF **J-K**, construir **D** y **T** | `Qn+1 = J·Q' + K'·Q`: si `J=D, K=D'` queda `D(Q'+Q)=D`; si `J=K=T` queda `T·Q'+T'·Q` | **Para D:** `J = D, K = D'` (un `NOT`). **Para T:** `J = K = T` (cable común) |

> **Recordatorio crítico (`Clase 11 (2022)`):** Saber convertir FF sirve cuando te lo piden explícitamente como en estos parciales; **no sirve** como atajo en un diseño de MEF donde piden J-K.

---

### 7.3 Expansión y reorganización de memorias (Parciales 2019 y 2021)

#### Pregunta 3 · Parcial 2021 — Construir `1K × 12` a partir de chips `2K × 6`
*Origen: `2021_parcial_solucion.pdf` págs. 1 y 4.*
```text
Análisis de capacidad y organización:
  Objetivo:    1K palabras x 12 bits  (1024 = 2^10 -> requiere A[9..0])
  Disponible:  2K palabras x  6 bits  (2048 = 2^11 -> tiene A[10..0], D[5..0])

  Cantidad mínima de chips: 2 chips de 2K x 6 en paralelo en bits:
    - Chip 0 entrega D[5..0]; Chip 1 entrega D[11..6].
    - A[9..0], CS y OE se conectan en paralelo a ambos chips.
    - El bit A10 de cada chip sobra: se conecta a GND (0) para usar solo la mitad baja (0..1023).
```

#### Pregunta 4(b) · Parcial 2019 — Construir `32 × 8` a partir de un chip `16 × 16`
*Origen: `2019_parcial_solucion.pdf` págs. 2–3.*
```text
Análisis de capacidad y organización:
  Objetivo:    32 palabras x  8 bits = 256 bits  (requiere A[4..0], entrega D[7..0])
  Disponible:  16 palabras x 16 bits = 256 bits  (tiene A[3..0], entrega D[15..0])

  Solución óptima (1 solo chip + 8 MUX 2x1):
    - A[3..0], CS y OE se conectan directamente al chip 16 x 16.
    - Para cada bit i in {0..7}, un multiplexor 2x1 controlado por A4 elige:
        A4 = 0 -> D[i]   (mitad baja de la palabra de 16 bits)
        A4 = 1 -> D[i+8] (mitad alta de la palabra de 16 bits)
    - Si OE=0, los buffers tri-estado finales ponen D[7..0] en alta impedancia Z.
```

---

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

### 7.5 Expansión heterogénea de `ROM`s — *Práctico 4 (2026) · Ej. 7*

> **Fuente:** `T03_2026_practico_04_memorias_rom.pdf` (pág. PDF 3) y `T03_2020_practico_04_ej07.md` (`p001`–`p005`, `00:00:01–00:23:03`).

**Consigna:** Maximizar la capacidad de una única `ROM` de ancho `8 bits` usando **exactamente** 4 chips disponibles: dos de `2K × 4`, uno de `4K × 8` y uno de `1K × 16`.

```text
1. Cálculo de capacidad total y organización óptima:
   - 2 × (2K × 4) = 16 Kbits   (unidas en ancho forman 1 bloque de 2K × 8, 11 bits de dirección)
   - 1 × (4K × 8) = 32 Kbits   (ya tiene ancho 8 bits, 12 bits de dirección)
   - 1 × (1K × 16)= 16 Kbits   (adaptada con MUX 2:1 en salida forma 1 bloque de 2K × 8, 11 bits)
   Capacidad total = 16 + 32 + 16 = 64 Kbits = 8 KB  =>  Organización = 8K × 8 (13 líneas A[12..0])

2. Mapa de direcciones (asignación por bits altos A12 y A11):
   - A12 = 1               -> Chip 4K × 8      (direcciones 4096..8191, A[11..0])
   - A12 = 0, A11 = 1      -> Bloque 1K × 16   (direcciones 2048..4095, A[9..0] + A10 al MUX)
   - A12 = 0, A11 = 0      -> Par 2K × 4       (direcciones 0..2047,    A[10..0])

3. Control completo de CS y OE (OR cableado seguro):
   - Todos los chips reciben CS en paralelo desde el CS global.
   - Bloque 4K×8:    OE_4K    = OE · A12
   - Bloque 1K×16:   OE_chip  = VCC (interno siempre activo); salida pasa por 8 MUX (control A10)
                     y luego por 8 búferes tri-state habilitados por OE_1K16 = OE · A12' · A11
   - Par 2K×4:       OE_2K4   = OE · A12' · A11'
   - Todas las salidas [7..0] de los tres bloques se cablean juntas a S[7..0].
```
---

## 8. Profundización bibliográfica (Morris Mano, Stallings y CS:APP)

> **Siglas de esta sección**
- **FF** (*Flip-Flop*): biestable síncrono
- **RAM / ROM** (*Random Access / Read-Only Memory*): memoria de acceso aleatorio / solo lectura

> **Fuente (bibliografía complementaria):** Morris Mano (3.ª ed., Cap. 1, sec. 1-6, págs. 24–28; Cap. 2, sec. 2-4 a 2-7, págs. 50–62), William Stallings (8.ª ed., Cap. 5, pág. 158; revisar `COA-Errata/Errata-COA8e-0911.pdf` pág. 167 Fig. 5.5) y CS:APP (3.ª ed., Cap. 6, sec. 6.1.1, pág. 617).

| Elemento | Aporte de Morris Mano (3.ª ed.) | Conexión con el curso |
|---|---|---|
| **Disparo por flanco (*edge-triggered*)** | Explica por qué el FF bloquea nuevas entradas tras cruzar el umbral del pulso de reloj hasta el siguiente ciclo, evitando oscilaciones (*sec. 1-6, pág. 27*). | Evita la condición de carrera en contadores y registros. |
| **Registros con carga paralela y *shift*** | Muestra registros de 4 bits con selección `S1 S0` (retener, desplazar derecha/izquierda o cargar paralelo) y contadores síncronos con `load` e `increment` (*sec. 2-4 a 2-6, págs. 50–57*). | Modela exactamente los contadores cargables evaluados en Práctico 5 y Taller 5. |
| **Ciclo de lectura/escritura en RAM y tipos de ROM** | Formaliza la secuencia de dirección + señal `Read`/`Write` en unidad de memoria y distingue ROM de máscara, PROM, EPROM y EEPROM (*sec. 2-7, págs. 59–62*). | Nota: en Stallings 8e pág. 167 (Fig. 5.5), `Errata-COA8e-0911.pdf` corrige la etiqueta del chip inferior a `Chip #8`. |

---

## Anexo A: Siglas y variables de este documento

| Sigla / Variable | Inglés / Nombre completo | Significado en español |
|---|---|---|
| **A_{m-1}..A_0** | *Address lines* | Líneas de dirección de entrada de una memoria (`m` bits) |
| **ALS / LS / S** | *Advanced Low-power / Low-power / Schottky* | Variantes rápidas y de menor consumo de la familia lógica `TTL` |
| **ALU** | *Arithmetic Logic Unit* | Unidad aritmético-lógica |
| **AND / OR / NOT** | Compuertas lógicas básicas | Conjunción (`·`), disyunción (`+`) y complemento (`'`) |
| **B / KB / MB** | *Byte / Kilobyte / Megabyte* | `1 B = 8 bits`; `1 KB = 1024 B`; `1 MB = 1024 KB` |
| **BCD** | *Binary-Coded Decimal* | Decimal codificado en binario (4 bits para `0..9`) |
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
| **AFD** | — | Autómata Finito Determinista |
| **Am** | *Address* (`m` bits) | Bus de `m` líneas de dirección (`A_0 .. A_{m-1}`) |
| **AND / NOR / OR / XOR** | Compuertas lógicas | Conjunción, disyunción negada, disyunción y disyunción exclusiva |
| **AX / BX / CX / DX** | Registros 8086 | Registros de propósito general de 16 bits del procesador 8086 |
| **c / d** | Variables ENVARQUI | Habilitación de cinta (`c = 1` mueve) y sentido (`d = 1` derecha) |
| **CAB / CAR** | *Column Address Buffer / Register* | Registro interno de dirección de columna en una DRAM |
| **CAS / RAS** | *Column / Row Address Strobe* | Señales de captura de dirección de columna y fila en DRAM |
| **CE** | *Clock Enable* | Habilitación síncrona del reloj (mediante multiplexor en `D`) |
| **clear / set** | Entradas asíncronas | Puesta asíncrona a `0` (`clear`) o a `1` (`set`), activas en bajo |
| **CLK** | *Clock* | Señal de reloj síncrona (activa por flanco) |
| **CMOS** | *Complementary Metal Oxide Semiconductor* | Tecnología de bajo consumo usada en NVRAM |
| **CPU** | *Central Processing Unit* | Unidad central de proceso |
| **CS** | *Chip Select* | Selección lógica del chip (`CS = 0` fuerza salidas a `0`) |
| **D** | *Data* | Entrada de datos del flip-flop tipo D |
| **DDR / SDRAM** | *Double Data Rate / Synchronous DRAM* | Memorias dinámicas síncronas (doble tasa de datos en ambos flancos) |
| **DI / SI / ES** | Registros 8086 | Índices destino/fuente y segmento extra |
| **DIMM / SIMM / RIMM** | *Dual / Single / Rambus In-line Memory Module* | Formatos físicos de módulos de memoria |
| **DRAM** | *Dynamic RAM* | Memoria dinámica (1 transistor por bit, lectura destructiva y refresco) |
| **E / E' / e0** | Estado | Estado actual, estado próximo y estado inicial en una MEF |
| **ENT** | Entrada de conteo | Señal cuyos flancos ascendentes cuenta un contador |
| **FLAGS** | Registro de banderas | Registro de estado y control de la CPU 8086 |
| **G** | *Gate* | Entrada de habilitación por nivel |
| **IP / PC** | *Instruction Pointer / Program Counter* | Puntero de próxima instrucción |
| **J, K** | Entradas FF JK | Entradas síncronas del flip-flop universal (`J=S`, `K=R`, `11` invierte) |
| **M / Sen** | Variables ascensor | Encendido del motor (`M`) y sentido de marcha (`Sen`) |
| **m1m0** | Modo Taller 5 | Selector de modo de conteo (`00: +1`, `01: -1`, `10: +2`) |
| **MEF** | — | Máquina de Estados Finitos |
| **MOAB** | — | Manejador y Ordenador de Árboles de Búsqueda (Laboratorio 1, 2023) |
| **MUX** | *Multiplexer* | Multiplexor combinatorio |
| **n / n+1** | Tiempo discreto | Instante de reloj actual y período siguiente |
| **NVRAM** | *Non-Volatile RAM* | SRAM de bajo consumo alimentada con batería |
| **OE** | *Output Enable* | Habilitación eléctrica tri-estado (`OE = 0` pone salida en `Z`) |
| **PB** | — | Planta baja (piso `00` en el controlador de ascensor) |
| **Q / Q' / Qn / Qn+1** | Salida de FF | Salida almacenada, su complemento, valor en `n` y valor en `n+1` |
| **R / S** | *Reset / Set* | Entradas del latch/flip-flop SR (`R` pone `0`, `S` pone `1`) |
| **r / s1, s2** | Variables ENVARQUI | Sensor de envase retornable (`r`) y sensores de peso (`s1, s2`) |
| **RAB / RAR** | *Row Address Buffer / Register* | Registro interno de dirección de fila en una DRAM |
| **RAM / ROM** | *Random Access / Read Only Memory* | Memoria de acceso directo (lectura/escritura) / memoria de solo lectura |
| **R/W'** | *Read / Write'* | Control de operación (`1` = lectura, `0` = escritura) |
| **SRAM** | *Static RAM* | Memoria estática basada en flip-flops D (6 transistores por bit) |
| **T** | *Toggle* | Entrada de conmutación del flip-flop T (también período de reloj) |
| **UC** | — | Unidad de Control de la CPU |
| **VRAM / GDDR** | *Video RAM / Graphics DDR* | Memorias de video de doble puerto y variantes gráficas |
| **X / x / Z** | E/S e indiferencia | Entradas (`X`), condición *don't care* (`x`) y salidas (`Z`) o alta impedancia |

---

## Anexo B: Registro completo de fuentes citadas

| Archivo en el repositorio | Tipo | Secciones respaldadas |
|---|---|---|
| `Material_Curso/OpenFING/Teorico_2022/2022_clase_07_circuitos_combinatorios_2_y_rom.md` | Transcripción clase | Portada, Secciones 6, 7 |
| `Material_Curso/OpenFING/Practico_2020/2020_practico_04_ej07.md` | Transcripción práctico | Sección 8 (resolución Práctico 4 (2020) · Ej. 7) |
| `Material_Curso/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` | Bibliografía | Secciones 1, 3, 4, 5, 6, Anexo A |
| `Material_Curso/OpenFING/Teorico_2022/2022_clase_08_circuitos_secuenciales_1.md` | Transcripción clase | Portada, Secciones 1, 2, 9 |
| `Material_Curso/OpenFING/Teorico_2022/2022_clase_09_circuitos_secuenciales_2_flip_flops.md` | Transcripción clase | Secciones 3, 4, 9 |
| `Material_Curso/OpenFING/Teorico_2022/2022_clase_10_circuitos_secuenciales_3_contadores_ram.md` | Transcripción clase | Portada, Secciones 1, 2, 5, 6, 8, 9 |
| `Material_Curso/OpenFING/Teorico_2022/2022_clase_11_maquinas_de_estado_y_diseno_secuencial.md` | Transcripción clase | Portada, Secciones 3, 6, 8, 9 |
| `Material_Curso/OpenFING/Teorico_2014/2014_clase_09_memorias_1.md` | Transcripción clase | Sección 4 |
| `Material_Curso/Material_Complementario_No_Oficial/Guia_Segundo_Parcial_2026/2026_guia_p2_01_circuitos_secuenciales.pdf` | Guía previa v2 | Portada, Secciones 1–9, Anexo A |
| `Material_Curso/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf` | Bibliografía | Complemento bibliográfico (Cap. 1, sec. 1-6, págs. 24–28; Cap. 2, sec. 2-4 a 2-7, págs. 50–62) |
