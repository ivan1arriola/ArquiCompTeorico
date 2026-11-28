---
titulo: "07 · Máquinas de Estado Finito (MEF)"
modulo: "07"
parcial: "2do Parcial (solo práctico)"
tema_eva: "Temario/07_Maquinas_De_Estado"
estilo: "v2"
estado: "completo"
fecha: "2026-11-25"
fuentes_principales:
  - "Material_Curso/Temario/07_Maquinas_De_Estado/Notas_10_Maquinas_de_Estado_2026_v4.4.pdf"
  - "Material_Curso/OpenFING/Teorico_2022/2022_clase_10_circuitos_secuenciales_3_contadores_ram.md"
  - "Material_Curso/OpenFING/Teorico_2022/2022_clase_11_maquinas_de_estado_y_diseno_secuencial.md"
  - "Material_Curso/OpenFING/Teorico_2014/2014_clase_11_maquinas_de_estado.md"
fuentes_complementarias:
  - "Material_Curso/Material_Complementario_No_Oficial/Guia_Segundo_Parcial_2026/2026_guia_p2_01_circuitos_secuenciales.pdf"
  - "Material_Curso/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf"
  - "Material_Curso/Bibliografia/Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf"
  - "Material_Curso/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf"
---

# 07 · Máquinas de Estado Finito (MEF)

> **Material de estudio integrado (Estilo v2)** · Arquitectura de Computadoras (Facultad de Ingeniería, UdelaR)
>
> **Cobertura de fuentes:** Apunte oficial `Notas_10_Maquinas_de_Estado_2026_v4.4.pdf`, `Clase 10 (2022)` (desde `00:05`), `Clase 11 (2022)`, `Clase 11 (2014)`, Práctico 5 y `2026_guia_p2_01_circuitos_secuenciales.pdf`.

## Guía rápida de evaluación en el Segundo Parcial

| Qué suele evaluarse (modalidad práctica) | Dónde está en esta guía |
|---|---|
| Autómatas finitos, modelo de Moore vs Mealy y reducción | Sección 1 |
| Reconocedores de secuencia solapados/no solapados y controladores (ENVARQUI) | Sección 2 |

## 1. Máquinas de Estados Finitos (MEF): modelo de Mealy vs modelo de Moore

> **Siglas de esta sección**
> - **AFD** (*Autómata Finito Determinista*): modelo matemático de un sistema discreto con estados finitos
> - **E / e0**: conjunto finito de estados (`E`) y estado inicial (`e0`)
> - **MEF** (*Máquina de Estados Finitos*): circuito secuencial modelado mediante un AFD con salida
> - **X / Y / Z**: entrada (`X`) y salida (`Y` o `Z`) de la máquina
> - **δ / λ**: función de transición (`δ: E × Σ → E`) y función de salida (`λ`)
> - **Σ / Δ**: alfabeto de entrada (`Σ`) y alfabeto de salida (`Δ`)

> **Fuente (material oficial del curso):** Basado en `T05_2026_apunte_cap10_maquinas_de_estado_v4.4.pdf` (págs. PDF 2–5), `T05_2026_apunte_cap11_circuitos_secuenciales_v5.pdf` (págs. PDF 2–3), `T04_2022_clase_10_circuitos_secuenciales_3_contadores_ram.md` (`p002`–`p014`, `00:05:02–01:10:30`) y `2026_guia_p2_01_circuitos_secuenciales.pdf` (pág. 7).

### 1.1 Clases de equivalencia, estados y límites de computabilidad

Dado que las secuencias de entrada posibles son infinitas y de largo infinito, definimos una **relación de equivalencia**: dos secuencias de entrada `A` y `B` son equivalentes si, a partir de cierto instante, **coinciden sus entradas** y **coincide la salida** de la máquina desde ese mismo instante (`T05_2026_apunte_cap10_maquinas_de_estado_v4.4.pdf` pág. PDF 2; `Clase 10 (2022)`, `00:10:05–00:25:12`). Cada clase de equivalencia define un **estado**, que abstrae toda la historia pasada:

- Si la cantidad de clases de equivalencia es **finita**, la máquina es un **AFD** construible en hardware.
- **Qué NO se puede construir con una MEF (`Clase 10 (2022)`, `00:25:15–00:35:17`):** Generar la secuencia `0 1 00 1 000 1 0000 1 ...` sin tope (requiere recordar cuántos ceros crecientes van hasta el infinito) o un contador sin módulo.
- **Qué SÍ se puede construir:** Generar `01001 01001 ...` (patrón periódico finito) o reconocer secuencias finitas sobre un flujo infinito.

### 1.2 Modelo de Mealy frente a modelo de Moore

| Aspecto | Máquina de Mealy (usada en el curso) | Máquina de Moore |
|---|---|---|
| Función de salida | `Z = G(X, E)` (`λ: E × Σ → Δ`) | `Z = G(E)` (`λ: E → Δ`) |
| Función de transición | `E' = H(X, E)` (`δ: E × Σ → E`) | `E' = H(X, E)` (`δ: E × Σ → E`) |
| Rotulación en diagrama | En cada flecha: **`entrada / salida`** | En cada flecha solo **`entrada`**; la **`salida`** va dentro del círculo del estado |
| Validez temporal de salida | Solo es válida en el **flanco ascendente del reloj** (al muestrear `X` y `E`) | Estable durante **todo el ciclo** del reloj (depende solo de los flip-flops de estado) |
| Cantidad de estados | Suele requerir menos estados | Suele requerir más estados para separar salidas distintas al llegar al mismo patrón |

> **Criterio oficial del curso (`Clase 10 (2022)`, `00:40:19–00:45:17`):** En Arquitectura de Computadoras **siempre se diseña con máquinas de Mealy**, incluso cuando un problema parezca más natural en Moore. Si se necesitara que la salida permanezca estable todo el ciclo, basta agregar un flip-flop D extra a la salida para retenerla.

```mermaid
flowchart LR
    subgraph MEALY["Modelo Mealy: detecta repeticion de bit (3 estados)"]
        direction LR
        M0["e0 (inicio)"] -->|"0 / n"| M1["e1 (ultimo 0)"]
        M0 -->|"1 / n"| M2["e2 (ultimo 1)"]
        M1 -->|"0 / y"| M1
        M1 -->|"1 / n"| M2
        M2 -->|"0 / n"| M1
        M2 -->|"1 / y"| M2
    end
    subgraph MOORE["Modelo Moore equivalente (5 estados)"]
        direction LR
        R0["e0: salida n"] -->|"0"| R1N["e1_n: ultimo 0, salida n"]
        R0 -->|"1"| R2N["e2_n: ultimo 1, salida n"]
        R1N -->|"0"| R1Y["e1_y: repite 0, salida y"]
        R1N -->|"1"| R2N
        R1Y -->|"0"| R1Y
        R1Y -->|"1"| R2N
        R2N -->|"0"| R1N
        R2N -->|"1"| R2Y["e2_y: repite 1, salida y"]
        R2Y -->|"0"| R1N
        R2Y -->|"1"| R2Y
    end
```

> **Fuente (diagrama anterior):** Equivalencia Mealy vs Moore adaptada de `T05_2026_apunte_cap10_maquinas_de_estado_v4.4.pdf` (págs. PDF 3–5).

---

---

## 2. Práctica integrada: Diseño de Máquinas de Estado (ENVARQUI y reconocedores)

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

### 2.6 Práctico 5 (2023/2026) · Ejercicio 9 — Cinta de envases retornables (ENVARQUI)

*Origen: `T04_2023_practico_05_secuenciales_y_mef.pdf` págs. 3–4, `T04_2026_diapo_practico_05_secuenciales_mef.pdf` págs. 4–26 y `2026_guia_p2_01_circuitos_secuenciales.pdf` págs. 13–14.*

- **Variables (ya codificadas en 1 bit cada una):** Entradas `s1` (sensor 1), `s2` (sensor 2), `r` (`1` = retornable); salidas `c` (`1` = cinta encendida), `d` (`1` = derecha hacia depósito, `0` = izquierda hacia entrada).
- **Estados (4 estados → 2 FF D `q1 q0`):** `ESPERO (00)`, `AVANZO (01)`, `ACEPTO (10)`, `RECHAZO (11)`.
- **Combinaciones imposibles (`x`):** En `ESPERO`: `x1x` (un envase no puede aparecer directamente en el sensor 2 sin pasar por el 1); en `AVANZO`: `00x` (el envase sigue sobre la cinta); en `ACEPTO`: `1xx` (ya pasó el sensor 1 rumbo al depósito).

```mermaid
stateDiagram-v2
    [*] --> ESPERO : reset=0
    state "ESPERO (00)" as ESPERO
    state "AVANZO (01)" as AVANZO
    state "ACEPTO (10)" as ACEPTO
    state "RECHAZO (11)" as RECHAZO
    ESPERO --> ESPERO : 00x / 0x
    ESPERO --> AVANZO : 10x / 11
    AVANZO --> AVANZO : 10x, 11x / 11
    AVANZO --> ACEPTO : 011 / 11
    AVANZO --> RECHAZO : 010 / 10
    ACEPTO --> ACEPTO : 01x / 11
    ACEPTO --> ESPERO : 00x / 0x
    RECHAZO --> RECHAZO : 01x, 11x, 10x / 10
    RECHAZO --> ESPERO : 00x / 0x
```

> **Fuente (diagrama anterior):** `T04_2026_diapo_practico_05_secuenciales_mef.pdf` (pág. PDF 6) y `2026_guia_p2_01_circuitos_secuenciales.pdf` (pág. 14).

```text
Mapas de Karnaugh de 5 variables (dos mapas 4x4 por función: r = 0 y r = 1)
(Filas: q1 q0 | Columnas: s1 s2) — Ecuaciones oficiales verificadas:

  d1 (r=0):  00  01  11  10       d1 (r=1):  00  01  11  10
         00| 0   x   x   0               00| 0   x   x   0
         01| x   1   0   0               01| x   1   0   0
         11| 0   1   1   1               11| 0   1   1   1
         10| 0   1   x   x               10| 0   1   x   x
  -> d1 = q1·s1 + s1'·s2

  d0 (r=0):  00  01  11  10       d0 (r=1):  00  01  11  10
         00| 0   x   x   1               00| 0   x   x   1
         01| x   1   1   1               01| x   0   1   1
         11| 0   1   1   1               11| 0   1   1   1
         10| 0   0   x   x               10| 0   0   x   x
  -> d0 = s1 + q1'·s2·r' + q1·q0·s2

  c  (ambos r): 0 en s1s2=00, 1 en el resto (y x en imposibles) -> c = s1 + s2

  d  (r=0):  00  01  11  10       d  (r=1):  00  01  11  10
         00| x   x   x   1               00| x   x   x   1
         01| x   0   1   1               01| x   1   1   1
         11| x   0   0   0               11| x   0   0   0
         10| x   1   x   x               10| x   1   x   x
  -> d = q0' + q1'·r + q1'·s1
```

---

### 2.7 Rediseño no solapado del reconocedor `01001` (`Clase 10 (2022)`)

*Origen: `2026_guia_p2_01_circuitos_secuenciales.pdf` pág. 16 (práctica basada en `Clase 10 (2022)`).*
- **Consigna:** Modificar el reconocedor `01001` de la Sección 6.3 para que cualquier bit que rompa la secuencia obligue a volver al estado inicial `espero 0 (000)` sin reutilizar el `0` errado como comienzo de una nueva secuencia.
- **Qué cambia:** Solo cambian dos transiciones con entrada `0`:
  1. Desde `llegó 0 (001)` con `E = 0`: antes volvía a `001`, ahora va a `000` (`espero 0`) con `S = 0`.
  2. Desde `llegó 0100 (100)` con `E = 0`: antes iba a `001`, ahora va a `000` (`espero 0`) con `S = 0`.
- **Qué NO cambia:** La cantidad de estados (`5`), su codificación (`3` FF) y las salidas en cada transición. Solo se actualizan las columnas `Q_n+1` de esas dos filas en la tabla de transiciones y se recalculan los mapas de Karnaugh (`J0` deja de simplificarse a `E'`, pasando a exigir `Q2'·Q1'·Q0'·E' + Q1·Q0'·E'`).

---

```mermaid
stateDiagram-v2
    [*] --> S0
    S0 --> S1 : "X=1 / Z=0"
    S1 --> S0 : "X=0 / Z=1"
```

```mermaid
flowchart LR
    M["Modelo Moore: salida Z = f(Estado actual)"] --> C["Cambios sincronizados al reloj"]
    MY["Modelo Mealy: salida Z = f(Estado, Entrada)"] --> C
```
---

## 3. Profundización bibliográfica (Morris Mano, Stallings y CS:APP)

> **Siglas de esta sección**
- **MEF** (*Finite State Machine*): máquina de estados finitos
- **FF** (*Flip-Flop*): biestable de almacenamiento de estado

> **Fuente (bibliografía complementaria):** Morris Mano (3.ª ed., Cap. 1, sec. 1-7, págs. 29–37) y Bryant & O'Hallaron (CS:APP 3.ª ed., Cap. 4, sec. 4.2.5, pág. 417).

| Concepto | Aporte de Morris Mano (3.ª ed.) | Aplicación en diseño de MEF |
|---|---|---|
| **Condiciones *don't-care* en excitación** | Justifica por qué las tablas de excitación de `SR` y `JK` tienen `X`: por ejemplo, pasar `0 → 0` en un `JK` se logra con `J=0, K=0` (sin cambio) o `J=0, K=1` (reset), dejando `K = X` (*sec. 1-7, pág. 29*). | Permite simplificar mucho más los mapas de Karnaugh frente a usar flip-flops `D`. |
| **Ecuaciones de entrada a flip-flops** | Adopta la notación `D_A`, `J_A`, `K_A` para las funciones combinacionales que alimentan cada biestable y construye la tabla de estados con todas las combinaciones `estado presente + entradas` (*sec. 1-7, págs. 31–32*). | Coincide paso a paso con la metodología oficial de la asignatura. |
| **Diagrama de estados equivalente** | Representa cada estado como un círculo y las transiciones mediante arcos dirigidos etiquetados con `entrada / salida`, manteniendo equivalencia 1 a 1 con la tabla de estados (*sec. 1-7, pág. 33*). | Base directa para resolver ejercicios de reconocedores de secuencia y controladores (como ENVARQUI). |

---

## Anexo A: Siglas y variables de este documento

> **Fuente:** Consolidado de `2026_guia_p2_01_circuitos_secuenciales.pdf` (pág. 18) y apuntes de `Tema_04` y `Tema_05`.

| Sigla / Símbolo | Inglés / Origen | Significado en español |
|---|---|---|
| **AFD** | — | Autómata Finito Determinista |
| **Am** | *Address* (`m` bits) | Bus de `m` líneas de dirección (`A_0 .. A_{m-1}`) |
| **AND / NOR / OR / XOR** | Compuertas lógicas | Conjunción, disyunción negada, disyunción y disyunción exclusiva |
| **AX / BX / CX / DX** | Registros 8086 | Registros de propósito general de 16 bits del procesador 8086 |
| **BCD** | *Binary-Coded Decimal* | Decimal codificado en binario (4 bits para `0..9`) |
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

---

## Anexo B: Registro completo de fuentes citadas

| Archivo en el repositorio | Tipo | Secciones respaldadas |
|---|---|---|
| `Material_Curso/Temario/07_Maquinas_De_Estado/Notas_10_Maquinas_de_Estado_2026_v4.4.pdf` | Apunte oficial | Sección 5 |
| `Material_Curso/OpenFING/Teorico_2022/2022_clase_10_circuitos_secuenciales_3_contadores_ram.md` | Transcripción clase | Portada, Secciones 1, 2, 5, 6, 8, 9 |
| `Material_Curso/Material_Complementario_No_Oficial/Guia_Segundo_Parcial_2026/2026_guia_p2_01_circuitos_secuenciales.pdf` | Guía previa v2 | Portada, Secciones 1–9, Anexo A |
| `Material_Curso/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf` | Bibliografía | Complemento bibliográfico (Cap. 1, sec. 1-7, págs. 29–37) |
