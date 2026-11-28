---
titulo: "14 · Pipeline: Rendimiento, Etapas y Riesgos (Hazards)"
modulo: "14"
parcial: "2do Parcial"
tema_eva: "Temario/14_Pipeline"
estilo: "v2"
estado: "completo"
fecha: "2026-11-25"
fuentes_principales:
  - "Material_Curso/Temario/14_Pipeline/Notas_18_Pipeline_2025_v4.3c.pdf"
  - "Material_Curso/OpenFING/Teorico_2022/2022_clase_19_rendimiento_y_pipeline.md"
  - "Material_Curso/OpenFING/Teorico_2014/2014_clase_23_pipeline.md"
  - "Material_Curso/Material_Complementario_No_Oficial/Guia_Segundo_Parcial_2026/2026_guia_p2_05_pipeline.pdf"
fuentes_complementarias:
  - "Material_Curso/Temario/15_Superescalares/Practico12.pdf"
  - "Material_Curso/Temario/15_Superescalares/Presentacion-practico12.pdf"
  - "Material_Curso/Material_Complementario_No_Oficial/Resumenes_Estudiantes/2026_notas_teoricas_segundo_parcial.pdf"
  - "Material_Curso/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf"
  - "Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2015.pdf"
  - "Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2019.pdf"
  - "Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solSegundoParcial2022.pdf"
  - "Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2023.pdf"
  - "Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2024/solSegundoParcialAC2024.pdf"
  - "Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2024/Taller_Preparación_Segundo_Parcial.pdf"
  - "Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2025/solSegundoParcialAC2025.pdf"
  - "Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2013/solExAC20130222.pdf"
  - "Material_Curso/Bibliografia/Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf"
  - "Material_Curso/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf"
  - "Material_Curso/Bibliografia/Computer Architecture, Sixth Edition_ A Quantitative Approach ( PDFDrive ).pdf"
---

# 14 · Pipeline: Rendimiento, Etapas y Riesgos (*Hazards*)

> **Material de estudio integrado (Estilo v2)** · Arquitectura de Computadoras (Facultad de Ingeniería, UdelaR)
>
> **Cobertura de fuentes:** Apunte oficial del curso (`T09_2025_apunte_cap18_pipeline_v4.3c.pdf`, Cap. 18), transcripciones de la Clase 19 (2022) y la Clase 23 (2014), guía previa `2026_guia_p2_05_pipeline.pdf`, resumen `2026_notas_teoricas_segundo_parcial.pdf`, Práctico 12 (2025) y diapositivas del Práctico 12 (2026), bibliografía de Stallings (8.ª ed., Secs. 2.5, 12.4 y 13.5), parciales oficiales (2015, 2019, 2022, 2023, 2024 y 2025), Taller de preparación del 2.º parcial (2024) y Examen de Febrero 2013.

## Guía rápida de evaluación en el Segundo Parcial

> **Fuente (guía previa, Clase 19 (2022) y parciales):** Síntesis de `2026_guia_p2_05_pipeline.pdf` (págs. 1 y 9), `T09_2022_clase_19_rendimiento_y_pipeline.md` (`p019`, `01:31:01–01:36:03`) y parciales 2015–2025.

| Qué suele evaluarse en el segundo parcial | Dónde está en esta guía |
|---|---|
| Límite físico del reloj, productividad frente a latencia, métricas y Ley de Amdahl | Sección 1 |
| Analogía de la lavandería, condiciones ideales y cálculo de aceleración | Sección 2 |
| Etapas del *pipeline* clásico (modelo de 5 etapas y procesador segmentado de Stanford), registros interetapa y cronogramas | Sección 3 |
| Riesgos estructurales (memoria única, unidad aritmética y banco de registros) | Sección 4 |
| Riesgos de datos (dependencia verdadera, antidependencia y dependencia de salida), burbujas, adelantamiento, caso carga-uso y registro cero | Sección 5 |
| Riesgos de control, salto demorado y predicción de saltos (estática, 1 bit, 2 bits y tabla de historia) | Sección 6 |
| Ejercicios resueltos de Parciales 2015–2025, Examen 02/2013, Taller y Práctico 12 (2025) | Sección 7 |

| Qué debés dominar sin calculadora ni apuntes | Trampa frecuente a evitar |
|---|---|
| Dibujar el diagrama de ciclos de reloj y marcar el ciclo exacto del conflicto | Confundir qué etapa accede a memoria (búsqueda frente a acceso a datos) o cuál escribe en registros |
| Calcular tiempos con y sin *pipeline* y la aceleración exacta para pocas o muchas instrucciones | Usar el límite asintótico cuando la cantidad de instrucciones es pequeña (olvidar el llenado) |
| Distinguir cuándo el adelantamiento elimina 0 ciclos de espera y cuándo el caso *load-use* impone 1 burbuja | Afirmar que el adelantamiento elimina *todos* los riesgos de datos o que espera a la escritura final |
| Trazar la máquina de 4 estados del predictor de 2 bits sobre un bucle repetido | Contar la misma cantidad de fallos para el predictor de 1 bit que para el de 2 bits |

---

## 1. Métricas de rendimiento, límite del reloj y Ley de Amdahl

> **Siglas de esta sección**
> - **ALU** (*Arithmetic Logic Unit*): unidad aritmético-lógica
> - **CISC** (*Complex Instruction Set Computer*): computadora de conjunto complejo de instrucciones
> - **CMOS** (*Complementary Metal-Oxide-Semiconductor*): tecnología dominante de transistores en circuitos integrados
> - **CPI** (*Cycles Per Instruction*): ciclos de reloj promedio por instrucción ejecutada
> - **CPU** (*Central Processing Unit*): unidad central de proceso
> - **E/S** (*Input / Output*): entrada y salida
> - **GHz / MHz** (*Gigahertz / Megahertz*): $10^9$ / $10^6$ ciclos de reloj por segundo (base decimal)
> - **GIPS / MIPS** (*Giga / Million Instructions Per Second*): miles de millones / millones de instrucciones por segundo
> - **IPC** (*Instructions Per Cycle*): instrucciones completadas por ciclo de reloj ($\text{IPC} = 1 / \text{CPI}$)
> - **RISC** (*Reduced Instruction Set Computer*): computadora de conjunto reducido de instrucciones
> - **SPEC** (*Standard Performance Evaluation Corporation*): consorcio de bancos de prueba estandarizados

> **Fuente (apunte, Clase 19 (2022) y Stallings):** Síntesis de `T09_2025_apunte_cap18_pipeline_v4.3c.pdf` (Sec. 18.1, pág. PDF 2), `T09_2022_clase_19_rendimiento_y_pipeline.md` (`p001`–`p004`, `00:00:01–00:20:10`, y `p011`, `00:50:37–00:55:38`), `2026_guia_p2_05_pipeline.pdf` (pág. 1) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Sec. 2.5, págs. libro 50–57 / págs. PDF 73–80).

### Por qué dejó de escalar la frecuencia de reloj

Un procesador es un circuito secuencial sincrónico gobernado por un reloj de frecuencia $f$ y período $\tau = 1 / f$. Históricamente, el rendimiento creció subiendo $f$ en sintonía con la **Ley de Moore** (duplicación de transistores por circuito integrado cada 18–24 meses, es decir $\approx \times 1000$ en 10 años; de $4{,}77\text{ MHz}$ en la primera PC y $8\text{ MHz}$ en la PC XT hasta la meseta cercana a $\sim 3\text{ GHz}$). Sin embargo, seguir subiendo $f$ choca contra dos límites físicos señalados en `T09_2025_apunte_cap18_pipeline_v4.3c.pdf` (pág. PDF 2) y en la **Clase 19 (2022)**:

1. **Disipación térmica en CMOS:** los transistores CMOS conducen corriente significativa y disipan calor principalmente en las transiciones de reloj; mayor $f$ implica mayor densidad térmica sobre el silicio.
2. **Longitud de onda ($\lambda$) y propagación electromagnética (`Clase 19 (2022)`, `00:10:04–00:20:10`):** para poder diseñar circuitos digitales aplicando las leyes lineales clásicas (ley de Ohm y leyes de Kirchhoff), la longitud de onda de la señal ($\lambda = c / f$, aproximando la velocidad de propagación por $c$) debe ser mucho mayor ($\ge 10\times$) que las dimensiones físicas del chip.

```text
Cálculo de longitud de onda a f = 3 GHz (Clase 19 (2022), p003–p004):
  c = 300 000 km/s = 3 × 10^8 m/s
  f = 3 GHz        = 3 × 10^9 Hz (ciclos/s)
  τ = 1 / f        = 1 / (3 × 10^9 s^-1) = 0,333 ns (período del reloj)
  λ = c / f        = (3 × 10^8 m/s) / (3 × 10^9 s^-1) = 0,1 m = 10 cm

  Condición régimen cuasiestático (λ >= 10 × L_chip):
    L_chip <= λ / 10 = 10 cm / 10 = 1 cm
  Si L_chip no es << λ, dejan de valer Ohm/Kirchhoff y se requieren ecuaciones de Maxwell.
```

Al no poder seguir multiplicando $f$, la arquitectura buscó **completar más instrucciones por ciclo de reloj**, mejorando la **productividad (*throughput*)** sin reducir la **latencia** individual de cada instrucción.

### Ecuación fundamental de rendimiento, `CPI`, `IPC` y tasa `MIPS`

> **Fuente (Stallings y Clase 19 (2022)):** `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Ecs. 2.1 y 2.2, Tabla 2.9, págs. PDF 74–76) y `T09_2022_clase_19_rendimiento_y_pipeline.md` (`p001`–`p002`, `p011`).

```mermaid
flowchart LR
    ISA["Conjunto de instrucciones ISA"] --> IC["Cantidad ejecutada Ic"]
    ISA --> CPI["Ciclos por instruccion CPI"]
    COMP["Compilador"] --> IC
    COMP --> CPI
    ORG["Organizacion CPU y Pipeline"] --> CPI
    ORG --> TAU["Periodo de reloj tau"]
    MEM["Jerarquia de memoria y cache"] --> CPI
    IC --> TCPU["Tiempo de CPU = Ic x CPI x tau"]
    CPI --> TCPU
    TAU --> TCPU
    CPI --> IPC["IPC = 1 / CPI"]
```

```text
Definiciones y fórmulas fundamentales (Stallings Sec. 2.5):
  Período de reloj:        τ = 1 / f
  Conteo de instrucciones: Ic = cantidad total de instrucciones ejecutadas (dinámicas)
  CPI promedio:            CPI = [ Σ (CPI_i × I_i) ] / Ic
  IPC promedio:            IPC = 1 / CPI   (pipeline escalar ideal: CPI = 1, IPC = 1)
  Tiempo de CPU:           T_CPU = Ic × CPI × τ = (Ic × CPI) / f
  Refinamiento con mem.:   T_CPU = Ic × [p + m × k_mem] × τ
                             (p = ciclos internos CPU; m = accesos a mem.; k_mem = t_mem / τ)
  Tasa MIPS:               MIPS_rate = Ic / (T_CPU × 10^6) = f / (CPI × 10^6)
```

| Métrica | Qué mide | Valor en un ciclo de 5 etapas sin *pipeline* ($f = 1\text{ GHz}$) | Valor en un *pipeline* ideal de 5 etapas ($f = 1\text{ GHz}$) |
|---|---|---|---|
| Latencia por instrucción | Tiempo desde que entra en `IF` hasta que termina `WB` | $5\text{ ciclos} = 5\text{ ns}$ | $5\text{ ciclos} = 5\text{ ns}$ (no disminuye; en real puede subir) |
| $\text{CPI}$ efectivo en régimen | Ciclos promedio entre finalizaciones sucesivas | $5\text{ ciclos/instr}$ | $1\text{ ciclo/instr}$ |
| $\text{IPC}$ efectivo en régimen | Instrucciones terminadas por ciclo | $0{,}2\text{ instr/ciclo}$ | $1\text{ instr/ciclo}$ |
| *Throughput* (productividad) | Instrucciones completadas por segundo | $200\text{ MIPS}$ ($1000 / 5$) | $1000\text{ MIPS} = 1\text{ GIPS}$ |

- **Advertencia sobre la tasa `MIPS` (`Stallings` Sec. 2.5, pág. PDF 76 y `Clase 19 (2022)`, `p001`):** comparar procesadores por su tasa `MIPS` es engañoso entre repertorios distintos. Para ejecutar `A = B + C` en memoria, una máquina **CISC** puede usar 1 instrucción compleja y rendir `1 MIPS`, mientras que una máquina **RISC** necesita 4 instrucciones simples (`load`, `load`, `add`, `store`) y rendir `4 MIPS` tardando exactamente el mismo tiempo real $T_{\text{CPU}}$. Por ello se prefieren tiempos de ejecución reales y conjuntos de prueba estandarizados (**SPEC**).

### Ley de Amdahl: límite de cualquier mejora parcial

> **Fuente (Stallings):** `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Sec. 2.5, Ec. 2.8, págs. PDF 79–80).

La **Ley de Amdahl** cuantifica la aceleración global (*speedup*) obtenida al mejorar solo una fracción $f_{\text{mej}}$ del tiempo de ejecución original en un factor $SU_f$:

```text
Fórmula general de la Ley de Amdahl:
  T_nuevo = T_viejo × [ (1 - f_mej) + (f_mej / SU_f) ]
  S_global = T_viejo / T_nuevo = 1 / [ (1 - f_mej) + (f_mej / SU_f) ]

Límite asintótico (si la parte mejorada fuera instantánea, SU_f -> ∞):
  S_max = 1 / (1 - f_mej)

Ejemplo numérico (Stallings pág. PDF 80):
  Un programa pasa 40 % del tiempo en punto flotante (f_mej = 0,40).
  Si el hardware acelera el punto flotante por SU_f = 5:
    S_global = 1 / (0,60 + 0,40 / 5) = 1 / (0,60 + 0,08) = 1 / 0,68 ≈ 1,47
  Incluso si SU_f -> ∞:
    S_max = 1 / (1 - 0,40) = 1 / 0,60 ≈ 1,67
```

**Lectura aplicada al *pipeline*:** si los riesgos (*hazards*) de datos o de control fuerzan detenciones en una fracción $(1 - f_{\text{mej}})$ de los ciclos, aumentar la profundidad $k$ del *pipeline* no puede superar la barrera impuesta por la parte serial o penalizada.

---

## 2. Principio de producción en cadena y aceleración (*Speedup*)

> **Siglas de esta sección**
> - **$d$**: retardo de propagación y registro de un *latch* interetapa (*setup* + *hold* + reloj a salida)
> - **$k$**: cantidad de etapas del *pipeline*
> - **$n$**: cantidad de instrucciones (o cargas de trabajo) ejecutadas
> - **$S$** (*Speedup*): factor de aceleración ($T_{\text{sin}} / T_{\text{con}}$)
> - **$T$ / $\tau$**: duración de una etapa (un ciclo de reloj en un *pipeline* balanceado)

> **Fuente (apunte, Clase 19 (2022), Clase 23 (2014) y Stallings):** `T09_2025_apunte_cap18_pipeline_v4.3c.pdf` (Secs. 18.2 y 18.4, págs. PDF 2–4 y 7–8), `T09_2022_clase_19_rendimiento_y_pipeline.md` (`p005`–`p008`, `00:20:11–00:40:25`), `T09_2014_clase_23_pipeline.md` (`p001`–`p003`, `00:00:01–00:15:03`), `2026_guia_p2_05_pipeline.pdf` (págs. 2–4) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Sec. 12.4, Ecs. 12.1–12.2, pág. PDF 473).

### El ejemplo de la lavandería y sus dos condiciones ideales

En una lavandería, cada carga de ropa (`A`, `B`, `C`, `D`) atraviesa tres etapas en secuencia estricta: **lavar** ($30\text{ min}$), **secar** ($40\text{ min}$) y **doblar** ($20\text{ min}$), totalizando $90\text{ min}$ por carga.

```text
1) Ejecución secuencial (sin pipeline): 4 × 90 = 360 min (1 carga cada 90 min)
   0         90        180       270       360 min
A: [L30][S40][D20]
B:           [L30][S40][D20]
C:                     [L30][S40][D20]
D:                               [L30][S40][D20]

2) Ejecución en pipeline (30' lavar, 40' secar, 20' doblar): 30 + 4×40 + 20 = 210 min
   0    30   70   110  150  190  210 min
A: [L30][S40][D20]
B:      [L30]..[S40][D20]        <- .. = espera 10' o inicio retrasado 10' (manda S40)
C:           [L30]..[S40][D20]
D:                [L30]..[S40][D20]
   Promedio en 4 cargas = 210 / 4 = 52,5 min/carga  |  En régimen = 1 carga / 40 min

3) Caso ideal balanceado (30' lavar, 30' secar, 30' doblar): 30 + 4×30 + 30 = 180 min
   0    30   60   90   120  150  180 min
A: [L30][S30][D30]
B:      [L30][S30][D30]
C:           [L30][S30][D30]
D:                [L30][S30][D30]
   En régimen = 1 carga / 30 min (máximo teórico: 90 / 3 = 30 min -> factor k = 3)
```

| Condición para el máximo rendimiento | Qué pasa cuando se cumple | Qué pasa cuando falla (ejemplo lavandería) |
|---|---|---|
| **1. Etapas de igual duración** | Todas las estaciones avanzan al unísono sin esperas; en régimen sale 1 tarea cada $T = T_{\text{total}} / k$ | La etapa más lenta ($40\text{ min}$ de secado) impone el ritmo de todo el *pipeline*; aparecen tiempos muertos |
| **2. Etapas independientes** | Solo hay vínculo fin-a-comienzo; no compiten por ningún recurso | Si lavadora y secadora comparten un único enchufe/llave térmica, se serializan ($30 + 40 = 70\text{ min}$) y cae a 1 carga cada $70\text{ min}$ |

### Aceleración (*Speedup*) ideal frente a real

```text
Modelo ideal sin riesgos (k etapas de duración T, n instrucciones):
  Tiempo sin pipeline:   T_sin = n × k × T
  Tiempo con pipeline:   T_con = k × T + (n - 1) × T = (n + k - 1) × T
  Aceleración (speedup): S = T_sin / T_con = (n × k) / (n + k - 1)
  Límite asintótico:     lim_{n -> ∞} S = k

Ejemplo con k = 5:
  Si n = 4 (pocas instrucciones, pesa el llenado):
    T_sin = 4 × 5 × T = 20 T
    T_con = (4 + 5 - 1) × T = 8 T
    S     = 20 / 8 = 2,50  (lejos de 5)

  Si n = 100:
    T_sin = 100 × 5 × T = 500 T
    T_con = (100 + 5 - 1) × T = 104 T
    S     = 500 / 104 ≈ 4,81  (cerca de 5)
```

En procesadores reales, la aceleración real queda por debajo del límite $k$ por cuatro factores (`Stallings` Sec. 12.4, pág. PDF 473; `Clase 23 (2014)`, `p006`, `00:25:10–00:30:11`):

1. **Desbalance de etapas y retardo de *latches* ($d$):** el período de reloj queda fijado por la etapa más lenta más el tiempo de captura del registro interetapa: $\tau = \max_i(\tau_i) + d$, donde $d$ incluye tiempos de *setup*, *hold* y propagación del *flip-flop* tipo D.
2. **Llenado y vaciado:** al arrancar y al finalizar un bloque, hay $k - 1$ ciclos donde no todas las etapas producen salidas útiles.
3. **Riesgos (*hazards*) estructurales, de datos y de control:** introducen ciclos de detención (*stalls*) o vaciados (*flushes*), elevando el $\text{CPI}$ real por encima de $1$: $\text{CPI}_{\text{real}} = 1 + \text{ciclos\_stall\_por\_instrucción}$, por lo que $S_{\text{real}} \approx \frac{k}{1 + \text{stalls/instr}}$ (ignorando $d$).
4. **Complejidad de la lógica de control:** al crecer $k$, la lógica combinatoria de detección de dependencias y adelantamiento crece mucho más rápido que las etapas de datos.

---

## 3. Etapas del *pipeline* RISC/MIPS de 5 etapas y modelos comparados

> **Siglas de esta sección**
> - **D / R / E / W / F** (*Fetch, Decode, Read, Execute, Write*): etapas del modelo didáctico general del curso
> - **EX / ID / IF / MEM / WB**: etapas del *pipeline* RISC MIPS (*Instruction Fetch, Instruction Decode, Execute, Memory Access, Write Back*)
> - **IR** (*Instruction Register*): registro que retiene la instrucción buscada
> - **PC** (*Program Counter*): contador de programa (dirección de la próxima instrucción; equivalente conceptual a `IP` en 8086)

> **Fuente (apunte, Clase 19 (2022), Clase 23 (2014) y Stallings):** `T09_2025_apunte_cap18_pipeline_v4.3c.pdf` (Sec. 18.3, págs. PDF 5–7), `T09_2022_clase_19_rendimiento_y_pipeline.md` (`p009`–`p014`, `00:40:25–01:10:50`), `T09_2014_clase_23_pipeline.md` (`p004`–`p007`, `00:15:03–00:35:12`), `2026_guia_p2_05_pipeline.pdf` (págs. 2–3) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Sec. 12.4, pág. PDF 472, y Sec. 13.6, págs. PDF 528–530).

### Comparación de *pipelines* vistos en el curso

| Arquitectura / Modelo | Etapas | Qué hace y particularidad clave | Limitación principal |
|---|---|---|---|
| **Intel 8086** | 2: `Fetch` + `Execute` | Cola de *prefetch* (buffer de 6 bytes) que busca bytes adelantados mientras la unidad de ejecución opera | CISC de largo variable (1–6 B): *fetch* y *execute* tienen duración desigual; un salto descarta la cola |
| **SPARC (original)** | 4: `Fetch`, `Execute`, `Memory`, `Store` | Decodifica, opera y resuelve saltos en la 2.ª etapa (`Execute`); introdujo el salto demorado | Requiere llenar el *delay slot* tras cada salto |
| **Modelo didáctico del curso** | 5: `F`, `D`, `R`, `E`, `W` | `R` lee operandos (registros o memoria); `E` opera y en saltos evalúa condición y destino | Si no es arquitectura *load/store*, `R` y `W` acceden a memoria generando choques con `F` |
| **MIPS clásico** | 5: `IF`, `ID`, `EX`, `MEM`, `WB` | Todas las instrucciones atraviesan las 5 etapas aunque no usen `MEM` o `WB`. Sumador dedicado `PC + 4` en `IF` | *Microprocessor without Interlocked Pipeline Stages*: diseño inicial sin *interlocks* por hardware |

### Anatomía del *pipeline* MIPS de 5 etapas y sus registros interetapa

Para que varias instrucciones coexistan dentro del mismo camino de datos sin que las señales combinatorias de una pisen a la anterior, entre cada par de etapas se insertan **registros de *pipeline* (*latches*)** construidos con *flip-flops* tipo D sincronizados por el reloj (`Clase 23 (2014)`, `p005`–`p006`, `00:24:00–00:29:00`): `IF/ID`, `ID/EX`, `EX/MEM` y `MEM/WB`. En cada flanco de reloj, cada registro captura la salida de la etapa anterior y la mantiene estable durante todo el ciclo siguiente (respetando los tiempos de *setup* y *hold*).

```mermaid
flowchart LR
    PC["PC y Sumador +4"] --> MEMI["Memoria de Instrucciones"]
    MEMI --> L1["Latch IF/ID"]
    L1 --> REG["Decodificador y Banco de Registros (ID)"]
    REG --> L2["Latch ID/EX"]
    L2 --> ALU["ALU y Calculo Direccion (EX)"]
    ALU --> L3["Latch EX/MEM"]
    L3 --> MEMD["Memoria de Datos (MEM)"]
    MEMD --> L4["Latch MEM/WB"]
    L4 --> WB["Escritura en Registros (WB)"]
    WB -.->|"Escribe Rd en 1ra mitad del ciclo"| REG
```

| Etapa MIPS | Nombre completo | Actividad en instrucciones ALU (`add`, `sub`) | Actividad en `lw` / `sw` | Actividad en saltos (`beq`, `bne`, `j`) |
|---|---|---|---|---|
| **IF** | *Instruction Fetch* | Lee instrucción desde memoria de instrucciones y calcula `PC + 4` con sumador dedicado | Igual | Igual (asume flujo secuencial `PC + 4` por defecto) |
| **ID** | *Instruction Decode / Register Fetch* | Decodifica código de operación y lee los dos registros fuente (`rs`, `rt`) del banco de registros | Decodifica y lee registro base (`rs`) y dato (`rt` si `sw`); extiende signo del *offset* de 16 bits | Decodifica; en variantes MIPS optimizadas compara registros y calcula destino aquí; en MIPS clásico/curso lo evalúa en `EX`/`E` |
| **EX** | *Execute* | Opera en la ALU (`rs op rt` o inmediato) | Calcula dirección efectiva (`base + offset`) en la ALU | Evalúa condición y/o calcula dirección destino si no se resolvió en `ID` |
| **MEM** | *Memory Access* | No accede a memoria (pasa el resultado de la ALU al *latch* `MEM/WB`) | Lee palabra de memoria (`lw`) o escribe palabra en memoria (`sw`) | Actualiza `PC` si el salto fue tomado (en diseño clásico sin resolución temprana) |
| **WB** | *Write Back* | Escribe resultado de la ALU en el registro destino (`rd` o `rt`) | `lw`: escribe dato leído en `rt`. `sw`: no hace nada | No hace nada |

> **Nota sobre MIPS y las 5 etapas obligatorias (`T09_2025_apunte_cap18_pipeline_v4.3c.pdf` pág. PDF 6–7):** Aunque una instrucción `add` no use `MEM` y un `sw` no use `WB`, en MIPS **todas** recorren las 5 etapas para mantener uniforme el avance ciclo a ciclo y evitar colisiones estructurales en etapas finales.

### Cronogramas por ciclo (`CC1`, `CC2`, ...)

A continuación se muestran las dos formas equivalentes de representar la ejecución sin *hazards* (vista horizontal por instrucción —la exigida habitualmente en parciales de FING— y vista vertical de estado del *pipeline* por ciclo de `Stallings` Fig. 12.13):

```text
Vista horizontal (MIPS de 5 etapas, 5 instrucciones independientes):
Ciclo      CC1  CC2  CC3  CC4  CC5  CC6  CC7  CC8  CC9
Instr. 1   IF   ID   EX   MEM  WB
Instr. 2        IF   ID   EX   MEM  WB
Instr. 3             IF   ID   EX   MEM  WB
Instr. 4                  IF   ID   EX   MEM  WB
Instr. 5                       IF   ID   EX   MEM  WB
           |<-- Llenado -->|   |<-Régimen->| |<-Vaciado->|

Lectura de columna (ejemplo CC5):
  Instr. 1 en WB  (termina en CC5 -> 1ra instrucción completada)
  Instr. 2 en MEM
  Instr. 3 en EX
  Instr. 4 en ID
  Instr. 5 en IF
A partir de CC5, cada ciclo completa 1 instrucción (CPI = 1, IPC = 1).

Vista vertical equivalente (ocupación de etapas por ciclo, Stallings Fig. 12.13):
Ciclo |  IF   |  ID   |  EX   |  MEM  |  WB
------+-------+-------+-------+-------+-------
CC1   |  I1   |   -   |   -   |   -   |   -
CC2   |  I2   |  I1   |   -   |   -   |   -
CC3   |  I3   |  I2   |  I1   |   -   |   -
CC4   |  I4   |  I3   |  I2   |  I1   |   -
CC5   |  I5   |  I4   |  I3   |  I2   |  I1   <- Pipeline lleno (5 instrucciones activas)
CC6   |   -   |  I5   |  I4   |  I3   |  I2
CC7   |   -   |   -   |  I5   |  I4   |  I3
CC8   |   -   |   -   |   -   |  I5   |  I4
CC9   |   -   |   -   |   -   |   -   |  I5   <- T_con = (5 + 5 - 1) = 9 ciclos
```

---

## 4. Riesgos (*Hazards*) estructurales: recursos compartidos y soluciones

> **Siglas de esta sección**
> - **ALU** (*Arithmetic Logic Unit*): unidad aritmético-lógica
> - **CC** (*Clock Cycle*): ciclo de reloj
> - **NOP** (*No OPeration*): instrucción nula que no modifica estado (burbuja)
> - **PC** (*Program Counter*): puntero de próxima instrucción

> **Fuente (apunte, Clase 19 (2022), Clase 23 (2014) y parciales):** `T09_2025_apunte_cap18_pipeline_v4.3c.pdf` (Sec. 18.5.1, pág. PDF 9), `T09_2022_clase_19_rendimiento_y_pipeline.md` (`p010`–`p011`, `p015`–`p016`, `00:45:32–00:55:38`, `01:10:51–01:20:59`), `T09_2014_clase_23_pipeline.md` (`p008`–`p010`, `00:35:13–00:50:17`), `2023_parcial_solucion.pdf` (pág. PDF 3) y `2015_parcial_solucion.pdf` (pág. PDF 2).

Un **riesgo (*hazard*)** es cualquier condición que impide que la siguiente instrucción en el flujo se ejecute en su ciclo previsto dentro del *pipeline*. Se dividen en tres categorías: **estructurales** (conflicto de hardware), **de datos** (dependencias de operandos) y **de control** (saltos que alteran `PC`).

Un **riesgo estructural** ocurre cuando dos o más instrucciones presentes simultáneamente en distintas etapas del *pipeline* necesitan utilizar el **mismo recurso físico de hardware** en el mismo ciclo de reloj.

### Los tres conflictos estructurales clásicos y su solución

| Recurso en conflicto | Etapas que chocan (modelo y ciclo) | Qué sucede si no se resuelve | Solución con hardware dedicado | Solución por espera (*stall*) |
|---|---|---|---|---|
| **Memoria única / bus único** (arquitectura Von Neumann) | Curso `F-D-R-E-W`: `R` de `I1` vs `F` de `I3` en `CC3`. MIPS: `MEM` de `I1` (`lw`/`sw`) vs `IF` de `I4` en `CC4` | No pueden cursarse dos accesos simultáneos por el mismo bus de direcciones/datos | **Arquitectura Harvard**: memoria (o caché L1) separada para instrucciones (`I-Cache`) y datos (`D-Cache`) con buses propios | Detener la etapa `IF` de la instrucción más nueva (`I3` o `I4`) 1 ciclo mediante señal de *stall* |
| **ALU única** | Curso: `E` de `I1` vs `F` de `I4` (`CC4`). MIPS sin sumador propio: `EX` de `I1` vs `IF` de `I3` (`CC3`) | `IF` no puede incrementar `PC` mientras `EX` opera en la ALU | **Sumador dedicado** en `IF` exclusivamente para `PC + 4` (solución estándar en MIPS) | Retrasar `IF` de la instrucción posterior 1 ciclo |
| **Banco de registros** (puerto único) | `WB` de `I1` escribiendo y `ID` de `I4` leyendo en `CC5` | Colisión o lectura de dato viejo en el puerto del banco de registros | **Múltiples puertos** (2 de lectura + 1 de escritura) + escritura en **1.ª mitad del ciclo** y lectura en **2.ª mitad** (`Clase 23 (2014)`) | Detener `ID` hasta el ciclo siguiente |

### Cronograma ASCII de conflicto de memoria única y resolución

```text
Escenario A: Memoria única (Von Neumann) sin arquitectura Harvard (MIPS: I1 = lw r1, 0(r2))
Sin corrección (conflicto en CC4):
Ciclo   CC1  CC2  CC3  CC4  CC5  CC6  CC7  CC8
I1(lw)  IF   ID   EX   MEM  WB      <- MEM lee dato de memoria en CC4
I2      IF   ID   EX   MEM  WB
I3           IF   ID   EX   MEM  WB
I4                IF!               <- IF de I4 intenta leer instrucción en CC4 -> ¡CHOQUE!

Resolución por hardware (stall de 1 ciclo en I4; I4 es la más nueva y espera):
Ciclo   CC1  CC2  CC3  CC4  CC5  CC6  CC7  CC8  CC9
I1(lw)  IF   ID   EX   MEM  WB
I2      IF   ID   EX   MEM  WB
I3           IF   ID   EX   MEM  WB
I4                --   IF   ID   EX   MEM  WB   <- -- = burbuja (habilitación del latch en 0)
```

> **Detalle clave de `Clase 23 (2014)` (`p009`–`p010`, `00:40:13–00:50:17`):** Para un conflicto estructural en `IF` por bus de memoria único, **el compilador no puede resolverlo insertando un `NOP`**, porque en el ciclo del conflicto (`CC4`) el bus de memoria está ocupado por `MEM`/`R` de `I1` y ni siquiera se podría leer la instrucción `NOP` desde memoria. La espera debe ser impuesta por la **señal de detención (*stall*)** generada por la lógica combinatoria de control, inhibiendo la señal de habilitación (*enable*) de los registros de *pipeline* anteriores para congelar el avance durante un ciclo. En la práctica, las CPU modernas combinan **hardware extra para los casos frecuentes** (cachés L1 divididas al estilo Harvard y sumador dedicado en `IF`) y **esperas (*stalls*) para casos raros** (como unidades divisoras sin segmentar).

---

## 5. Riesgos (*Hazards*) de datos: `RAW`, `WAR`, `WAW`, *Forwarding*, *Load-Use* y `r0`

> **Siglas de esta sección**
> - **EX/MEM, MEM/WB**: registros interetapa (*latches*) que retienen resultados entre `EX`, `MEM` y `WB`
> - **MUX** (*Multiplexer*): multiplexor que selecciona entradas hacia la ALU
> - **r0 / $0 / $zero**: registro cero de MIPS (cableado permanentemente a `0`)
> - **RAW** (*Read After Write*): dependencia verdadera (leer después de escribir)
> - **WAR** (*Write After Read*): antidependencia (escribir después de leer)
> - **WAW** (*Write After Write*): dependencia de salida (escribir después de escribir)

> **Fuente (apunte, Clase 19 (2022), Clase 23 (2014), Stallings y parciales):** `T09_2025_apunte_cap18_pipeline_v4.3c.pdf` (Sec. 18.5.2, págs. PDF 10–11), `T09_2022_clase_19_rendimiento_y_pipeline.md` (`p017`–`p018`, `01:21:00–01:30:58`, y `p022`, `01:46:33–01:51:35`), `T09_2014_clase_23_pipeline.md` (`p010`–`p013`, `00:45:14–01:05:20`), `2026_guia_p2_05_pipeline.pdf` (págs. 4–6), `2025_parcial_2_solucion.pdf` (págs. PDF 3–4), `2024_parcial_2_solucion.pdf` (pág. PDF 5), `2013_02_22_examen_solucion.pdf` (pág. PDF 4) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Secs. 12.4 y 13.5–13.6, págs. PDF 476 y 526).

Un **riesgo de datos** aparece cuando dos instrucciones cercanas en el *pipeline* comparten un mismo operando (registro o posición de memoria) y el solapamiento temporal altera el orden lógico de lectura o escritura respecto de la ejecución secuencial. A diferencia del riesgo estructural (que solo impide paralelizar), un riesgo de datos no detectado **produce un resultado incorrecto en el programa** (`Clase 19 (2022)`, `01:21:00–01:25:52`).

### Clasificación: `RAW`, `WAR` y `WAW`

| Tipo | Nombre y categoría | Qué debería ocurrir vs qué falla | Ejemplo MIPS | ¿Ocurre en *pipeline* MIPS en orden de 5 etapas? |
|---|---|---|---|---|
| **RAW** | *Read After Write* (dependencia verdadera) | `J` debe leer un registro **después** de que `I` lo escriba, pero `J` lo lee en `ID`/`R` antes de que `I` llegue a `WB`/`W` | `add r1, r2, r3`<br>`sub r4, r1, r5` | **Sí** (es el **único** riesgo de datos posible en un *pipeline* clásico en orden) |
| **WAR** | *Write After Read* (antidependencia) | `J` debe escribir un registro **después** de que `I` lo lea, pero `J` escribe antes de que `I` realice su lectura | `add r1, r2, r3`<br>`add r2, r4, r5` | **No** (`I` lee en `ID`, ciclo 2, y `J` escribe recién en `WB`, ciclo $\ge 6$). Solo aparece con emisión/ejecución fuera de orden |
| **WAW** | *Write After Write* (dependencia de salida) | `J` debe escribir el mismo registro destino **después** de `I`, pero `J` termina antes y `I` sobrescribe el valor final con el viejo | `mul.d f2, f0, f8`<br>`add.d f2, f4, f6` | **No** (en el *pipeline* clásico de 5 etapas todas llegan a `WB` en orden). Solo aparece con finalización fuera de orden o unidades multiciclo paralelas |

> **Nota sobre `T09_2025_apunte_cap18_pipeline_v4.3c.pdf` (pág. PDF 10):** El apunte oficial tiene una errata tipográfica menor donde imprime `WAR (Write After Write)` en el tercer inciso aunque define correctamente la dependencia de salida (`WAW`). Asimismo, `WAR` y `WAW` se denominan **dependencias falsas (de nombre)** porque no expresan flujo real de datos y se eliminan mediante cambio de registro (*register renaming*, visto en el módulo `06_Superescalares.md`).

### Tres soluciones al riesgo `RAW` y convención de tiempos en MIPS

Consideremos el par clásico `I1: add r1, r2, r3` seguido de `I2: sub r4, r1, r5` (y supongamos además `I3: and r6, r1, r7` e `I4: or r8, r1, r9`):

- **Convención estándar del banco de registros en MIPS (`Clase 23 (2014)`, `p010`–`p011`, `00:45:14–00:55:16`):** el banco de registros realiza las **escrituras (`WB`) en la primera mitad del ciclo** y las **lecturas (`ID`) en la segunda mitad del ciclo**. Por lo tanto, si `I1` está en `WB` en `CC5` e `I4` está en `ID` en `CC5`, `I4` ya lee el valor actualizado de `r1` sin conflicto.
- **Convención alternativa (sin escritura en medio ciclo / *MIPS original*):** si se asume que el dato recién queda disponible al finalizar `CC5` (como en el `Examen 22/02/2013`), la instrucción dependiente debe esperar a `CC6` para su `ID` (3 burbujas `NOP` entre instrucciones adyacentes).

```text
A) Problema RAW en MIPS (sin forwarding, escritura 1ra mitad de CC / lectura 2da mitad):
Ciclo             CC1  CC2  CC3  CC4  CC5  CC6  CC7  CC8
I1: add r1,r2,r3  IF   ID   EX   MEM  WB               <- escribe r1 en 1ra mitad de CC5
I2: sub r4,r1,r5       IF   ID!  EX   MEM  WB          <- lee r1 en CC3 (¡valor viejo!)
I3: and r6,r1,r7            IF   ID!  EX   MEM  WB     <- lee r1 en CC4 (¡valor viejo!)
I4: or  r8,r1,r9                 IF   ID   EX   MEM WB <- lee r1 en 2da mitad de CC5 (OK)

B) Solución 1: Detención (stall / 2 NOPs del compilador en MIPS original):
Ciclo             CC1  CC2  CC3  CC4  CC5  CC6  CC7  CC8  CC9
I1: add r1,r2,r3  IF   ID   EX   MEM  WB               <- escribe r1 en 1ra mitad de CC5
NOP (o stall)          --   --   --   --   --
NOP (o stall)               --   --   --   --   --
I2: sub r4,r1,r5                 IF   ID   EX   MEM  WB <- lee r1 en 2da mitad de CC5 (OK)
(Nota: si el enunciado NO asume escritura en 1ra mitad de CC, ID de I2 pasa a CC6 -> 3 NOPs.)

C) Solución 2: Reordenamiento por compilador (instruction scheduling):
Si existen instrucciones independientes I_ind1, I_ind2 en el código, el compilador las ubica
entre I1 e I2 para llenar los 2 huecos con trabajo útil (0 ciclos desperdiciados).

D) Solución 3: Forwarding / Bypassing (0 ciclos de penalización para ALU -> ALU):
Ciclo             CC1  CC2  CC3  CC4  CC5  CC6
I1: add r1,r2,r3  IF   ID   EX   MEM  WB
                             |
                             +---> (latch EX/MEM -> MUX ALU en CC4)
                                   v
I2: sub r4,r1,r5       IF   ID    EX  MEM  WB
```

### Arquitectura del adelantamiento (*Forwarding / Bypassing*)

En lugar de esperar a que `WB` escriba en el banco de registros, la técnica de **adelantamiento (*register forwarding* o *bypassing*)** agrega rutas de realimentación desde los *latches* `EX/MEM` (donde ya está el resultado de la ALU al final de `EX`) y `MEM/WB` (donde está el dato de memoria de un `lw` o un resultado previo de ALU) hacia dos **multiplexores (`MUX`)** en las entradas de la ALU. Una unidad combinatoria de *forwarding* compara los registros fuente en `ID/EX` (`rs`, `rt`) con los destinos de instrucciones más viejas en `EX/MEM` y `MEM/WB`.

```mermaid
flowchart LR
    IDEX["Latch ID/EX (rs, rt, datos)"] --> MUXA["MUX Entrada A ALU"]
    IDEX --> MUXB["MUX Entrada B ALU"]
    MUXA --> ALU["ALU (Etapa EX)"]
    MUXB --> ALU
    ALU --> EXMEM["Latch EX/MEM"]
    EXMEM --> MEMD["Memoria Datos (Etapa MEM)"]
    MEMD --> MEMWB["Latch MEM/WB"]
    EXMEM -.->|"Forwarding ALU -> ALU (1 ciclo)"| MUXA
    EXMEM -.->|"Forwarding ALU -> ALU"| MUXB
    MEMWB -.->|"Forwarding MEM/WB -> ALU (2 ciclos o load)"| MUXA
    MEMWB -.->|"Forwarding MEM/WB -> ALU"| MUXB
    UF["Unidad de Forwarding (verifica RegWrite y Rd != r0)"] -.->|"Senales de seleccion"| MUXA
    UF -.->|"Senales de seleccion"| MUXB
```

### El caso crítico *Load-Use* (1 ciclo de burbuja inevitable)

Incluso con *forwarding* completo, una instrucción de carga desde memoria (`lw`) produce el dato **al final de su etapa `MEM`** (no al final de `EX`). Si la instrucción inmediatamente siguiente utiliza ese registro como operando en `EX`, el dato tendría que viajar hacia atrás en el tiempo (`CC4 -> CC4`). Por ello es obligatorio detener **1 ciclo** (*load-use stall*):

```text
Dependencia Load-Use: I1 = lw r1, 0(r2)  seguida de  I2 = add r3, r1, r4
Ciclo             CC1  CC2  CC3  CC4  CC5  CC6  CC7
I1: lw  r1,0(r2)  IF   ID   EX   MEM  WB
                                  |
                                  +---> (dato recién listo al fin de CC4 en MEM/WB)
                                        v
I2: add r3,r1,r4       IF   ID   [stall] EX   MEM  WB
I3: sub r5,r6,r7            IF   [stall] ID   EX   MEM  WB

Resultado:
  - Sin forwarding (con WB 1ra mitad): 2 ciclos de stall.
  - Con forwarding (caso load-use):    1 ciclo de stall (burbuja entre ID y EX de I2).
  - Con forwarding + reordenamiento del compilador (poner una instrucción independiente
    entre lw y add, técnica "delayed load" de Stallings Sec. 13.5): 0 ciclos de stall.
```

### El registro `r0` (`$0` / `$zero`) en MIPS y su impacto en *hazards*

> **Fuente (conocimiento estándar de arquitectura MIPS complementario a `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` Sec. 13.6):**

En la arquitectura MIPS, el registro **`r0`** (escrito también `$0` o `$zero`) está cableado por hardware al valor constante **`0`** y **no puede ser sobrescrito**: toda escritura cuyo destino sea `r0` es descartada sin modificar su valor. Esto tiene dos consecuencias directas en el análisis de *hazards*:

1. **Sin dependencias falsas sobre `r0`:** si una instrucción indica `r0` como destino (por ejemplo, para descartar un resultado) y la instrucción siguiente lee `r0`, **no existe riesgo `RAW`**, ya que `r0` siempre vale `0`. La unidad de detección de *hazards* y la unidad de *forwarding* deben comprobar explícitamente `EX/MEM.Rd != 0` y `MEM/WB.Rd != 0` antes de activar una señal de detención o de adelantamiento; de lo contrario, inyectarían valores intermedios falsos en lugar de `0`.
2. **Codificación de `NOP`:** en MIPS, la instrucción `NOP` se implementa habitualmente como `sll $0, $0, 0` (palabra máquina `0x00000000`) o `add r0, r0, r0`, una operación sin efectos secundarios ni conflictos.

---

## 6. Riesgos (*Hazards*) de control y predicción de saltos

> **Siglas de esta sección**
> - **BHT** (*Branch History Table*): tabla de historia de saltos
> - **NT** (*Not Taken*): salto no tomado (el flujo continúa en `PC + 4`)
> - **PC** (*Program Counter*): puntero de próxima instrucción
> - **T** (*Taken*): salto tomado (el flujo salta a la dirección destino)

> **Fuente (apunte, Clase 19 (2022), Clase 23 (2014), Stallings y parciales):** `T09_2025_apunte_cap18_pipeline_v4.3c.pdf` (Sec. 18.5.3, págs. PDF 11–12), `T09_2022_clase_19_rendimiento_y_pipeline.md` (`p019`–`p022`, `01:31:01–01:51:35`), `T09_2014_clase_23_pipeline.md` (`p014`–`p016`, `01:05:20–01:19:20`), `2026_guia_p2_05_pipeline.pdf` (págs. 6–7), `2022_parcial_2_solucion.pdf` (págs. PDF 3–4), `2024_parcial_2_solucion.pdf` (págs. PDF 4–5) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Secs. 12.4 y 13.5, págs. PDF 477–482 y 524–526).

El **riesgo de control** (o riesgo de salto) ocurre porque `IF` asume por defecto que la próxima instrucción está en `PC + 4` (la siguiente en memoria), lo cual **nunca** es cierto en un salto incondicional y solo a veces en un salto condicional. En la **Clase 19 (2022)** (`p019`) se destaca que es *"posiblemente el hazard más fuerte"*, porque los programas están llenos de bifurcaciones y **ninguna técnica lo elimina por completo**.

### Penalización por salto y vaciado (*flush*) del *pipeline*

La cantidad de ciclos perdidos depende de **en qué etapa se conoce si el salto se toma y cuál es su dirección destino**:

```text
Caso del curso (F-D-R-E-W, salto condicional resuelto al final de E en CC4):
Ciclo              CC1  CC2  CC3  CC4  CC5  CC6  CC7  CC8
I1: salto cond.    F    D    R    E    W       <- en CC4 decide que SALTA al destino
I2: siguiente +1        F    D    R    x       <- descartada (flush -> NOP)
I3: siguiente +2             F    D    x       <- descartada (flush -> NOP)
I4: siguiente +3                  F    x       <- descartada (flush -> NOP)
Destino del salto                      F    D    R    E    W
Penalización cuando se toma el salto: 3 ciclos perdidos (CC2, CC3, CC4 de fetches inútiles).

Nota de arquitectura MIPS:
  - Si el salto condicional resuelve en EX (CC3): se pierden 2 ciclos (I2 e I3 descartadas).
  - En MIPS optimizado con comparador rápido en ID (CC2): se pierde 1 ciclo (I2 descartada).
```

### Técnicas arquitectónicas para mitigar riesgos de control

| Técnica | Funcionamiento | Ejemplo histórico / detalle | Costo y limitación |
|---|---|---|---|
| **Prefetch del destino** | Al reconocer un salto, `IF` busca en paralelo la instrucción siguiente y la instrucción del destino | IBM 360/91 | Más accesos a memoria; solo sirve en *pipelines* cortos (si decide en etapas tardías, igual se pierden ciclos) |
| **Múltiples flujos (*streams*)** | Duplica las etapas iniciales del *pipeline* hasta la de decisión y avanza por ambos caminos; al decidir, vacía el incorrecto | IBM 370/168 y 3033 | Hardware duplicado (hasta 2 ALUs), propenso a riesgos estructurales; saltos anidados abren un árbol exponencial |
| **Búfer de bucle (*Loop Buffer*)** | Pequeña memoria de alta velocidad en `IF` con las últimas $n$ instrucciones secuenciales para saltar sin ir a memoria | CDC 6600/7600, CRAY-1 (`Stallings` Sec. 12.4) | Área extra en `IF`; limitado al tamaño de búfer para bucles cortos |
| **Salto demorado (*Delayed Branch*)** | La instrucción inmediatamente posterior al salto (**ranura de retardo / *delay slot***) se ejecuta **siempre**, se tome o no el salto | SPARC (4 etapas, decide en la 2.ª) y primer MIPS | Requiere que el compilador reordene una instrucción útil allí (si no puede, pone `NOP`). **Nunca** poner dos saltos seguidos (puede generar excepción) |
| **Predicción de saltos** | Adivinar en `IF` si el salto se toma (`T`) o no (`NT`); si acierta, 0 ciclos perdidos; si falla, se vacía igual que sin predecir | Procesadores modernos (estática y dinámica) | Tasa de fallos no nula; complejidad creciente en tablas dinámicas |

```text
Ejemplo de aprovechamiento del Branch Delay Slot (Clase 19 (2022), p019, 01:31:01–01:36:03):
Idea en un bucle "for": en lugar de comparar "<=", comparar por "<" estricto y mover
el incremento del índice al delay slot posterior al salto (se ejecuta SIEMPRE):

  loop:  ld   r2, 0(r1)       ; lee elemento actual del arreglo
         add  r3, r3, r2      ; acumula en r3
         bne  r1, r5, loop    ; si r1 != último (condición estricta), salta a loop
         add  r1, r1, 4       ; DELAY SLOT: avanza puntero (se ejecuta aunque salga del loop)

Si no hubiera instrucción independiente, el compilador pondría un NOP en la ranura
(correcto funcionalmente, pero sin ganancia de rendimiento; ver también Stallings Tabla 13.8).
```

### Predicción de saltos: estática frente a dinámica

| Tipo | Estrategia | Regla de predicción | Desempeño típico y problema principal |
|---|---|---|---|
| **Estática** | **Nunca se toma** (*Always NT*) | Asume siempre `NT` y sigue leyendo `PC + 4` | Simple; falla cada vez que el salto se toma |
| **Estática** | **Siempre se toma** (*Always T*) | Asume siempre `T` y lee desde la dirección destino | Estadísticamente más del 50 % de los saltos condicionales se toman |
| **Estática** | **Basada en la condición / opcode** | Ciertos códigos de operación o saltos hacia atrás (bucles) se predicen `T`, y hacia adelante (`if`) `NT` | Supera el 75 % de aciertos (`T09_2025_apunte_cap18_pipeline_v4.3c.pdf` pág. 12; `Stallings` pág. PDF 479) |
| **Dinámica** | **Predictor de 1 bit** | Repite exactamente el resultado del último salto evaluado (`T` o `NT`) | En un bucle de $N$ iteraciones falla **2 veces** por entrada completa: al entrar (si venía en `NT`) y al salir; además sufre interferencia entre saltos |
| **Dinámica** | **Conmutar `T / NT` (2 bits)** | Máquina de 4 estados: debe fallar **dos veces seguidas** para cambiar su predicción | En bucles repetidos falla **1 sola vez** al salir (baja a `T débil` pero en la próxima entrada sigue prediciendo `T`). Problema: si es un predictor global, un salto interfiere con otro |
| **Dinámica** | **Tabla de Historia de Saltos (`BHT`)** | Arreglo indexado por la dirección del salto donde cada entrada guarda sus propios bits de historia (p. ej. 2 bits por salto) y opcionalmente dirección destino | Elimina la interferencia entre saltos distintos (p. ej., un `if` dentro de un `for`, `Clase 23 (2014)` `p016`). Mayor costo en hardware |

```mermaid
stateDiagram-v2
    [*] --> TF
    state "Predice Tomado (Fuerte 11)" as TF
    state "Predice Tomado (Debil 10)" as TD
    state "Predice No Tomado (Debil 01)" as NTD
    state "Predice No Tomado (Fuerte 00)" as NTF
    TF --> TF : T (acierta)
    TF --> TD : NT (falla 1ra vez)
    TD --> TF : T (acierta)
    TD --> NTD : NT (falla 2da vez y conmuta)
    NTD --> TD : T (falla 2da vez y conmuta)
    NTD --> NTF : NT (acierta)
    NTF --> NTD : T (falla 1ra vez)
    NTF --> NTF : NT (acierta)
```

```text
Comparación práctica: predictor de 1 bit vs 2 bits en un bucle de 3 vueltas ejecutado 2 veces
(Ejemplo de 2026_guia_p2_05_pipeline.pdf pág. 7; arranca prediciendo T / estado Fuerte T):

  Ejecución del salto de fin de bucle:
    Iteración:          1    2    3 (sale)   4    5    6 (sale)
    Resultado real:     T    T    NT         T    T    NT

  Predictor de 1 bit (repite el último resultado real):
    Predicción:         T    T    T  (fallo) NT(f) T   T  (fallo)  -> 3 fallos en 6 saltos
    Estado siguiente:   T    T    NT         T     T   NT

  Predictor de 2 bits (arranca en Fuerte T = 11):
    Predicción:         T    T    T  (fallo) T     T   T  (fallo)  -> 2 fallos en 6 saltos
    Estado siguiente:   11   11   10 (TD)    11    11  10 (TD)
```

---

## 7. Práctica integrada: Parciales, Exámenes, Práctico 12 (2025) y Problemas Numéricos

> **Siglas de esta sección**
> - **BHT** (*Branch History Table*): tabla de historia de saltos
> - **CPI / IPC**: ciclos por instrucción / instrucciones por ciclo
> - **EX / ID / IF / MEM / WB**: etapas del *pipeline* MIPS
> - **NOP** (*No OPeration*): instrucción nula (burbuja)
> - **RAW / WAR**: dependencia verdadera / antidependencia

> **Fuente general de esta sección:** Recopilación verificada de `2026_guia_p2_05_pipeline.pdf`, `T09_2025_practico_12_pipeline_superescalares.pdf`, `T09_2026_diapo_practico_12_pipeline_superescalares.pdf`, `2015_parcial_solucion.pdf`, `2019_parcial_solucion.pdf`, `2022_parcial_2_solucion.pdf`, `2023_parcial_solucion.pdf`, `2024_parcial_2_solucion.pdf`, `2024_taller_preparacion_parcial_2.pdf`, `2025_parcial_2_solucion.pdf` y `2013_02_22_examen_solucion.pdf`, con ampliaciones paso a paso de resolución propia cuando se indica.

### 7.1 Métricas, lavandería, aceleración y Ley de Amdahl — *Guía previa (2026), Clase 19 (2022) y análisis propio*

**Enunciado:** Un procesador sin *pipeline* ejecuta cada instrucción en $k = 5$ etapas de $1\text{ ns}$ cada una ($T = 1\text{ ns}$, reloj de $1\text{ GHz}$). Se diseña una versión segmentada ideal de 5 etapas con el mismo reloj de $1\text{ GHz}$ (despreciando retardo de *latches*).
a) Calcule la tasa `MIPS` sin *pipeline* y en régimen ideal con *pipeline*.
b) Calcule la aceleración exacta $S$ para un bloque de $n = 4$ instrucciones y para $n = 100$ instrucciones.
c) Si en el procesador segmentado el 20 % de las instrucciones son saltos condicionales que provocan una penalización promedio de 2 ciclos cada vez que se toman (y se toman el 60 % de las veces), mientras el resto tiene $\text{CPI} = 1$, calcule el $\text{CPI}_{\text{real}}$, el $\text{IPC}_{\text{real}}$ y la aceleración real para $n \gg k$.
d) Aplicando la Ley de Amdahl, si el sistema pasa el 50 % del tiempo en cálculo entero (que un *pipeline* mejorado acelera $2\times$) y el resto es E/S sin cambios, ¿cuál es la aceleración global?

```text
Resolución paso a paso:
a) Sin pipeline vs con pipeline ideal (f = 1 GHz = 10^9 Hz, τ = 1 ns):
   - Sin pipeline: CPI_sin = 5 ciclos -> MIPS_sin = (10^9) / (5 × 10^6) = 200 MIPS
   - Con pipeline: CPI_con = 1 ciclo  -> MIPS_con = (10^9) / (1 × 10^6) = 1000 MIPS = 1 GIPS

b) Aceleración exacta S = (n × k) / (n + k - 1), con k = 5:
   - Para n = 4:   T_sin = 4 × 5 = 20 ns;  T_con = 4 + 5 - 1 = 8 ns  -> S = 20 / 8 = 2,50
   - Para n = 100: T_sin = 100 × 5 = 500 ns; T_con = 100 + 5 - 1 = 104 ns -> S = 500 / 104 ≈ 4,81

c) Impacto de riesgos de control (n >> k):
   - Probabilidad de salto tomado por instrucción = 0,20 × 0,60 = 0,12
   - Ciclos de penalización promedio por instrucción = 0,12 × 2 = 0,24 ciclos/instr
   - CPI_real = 1 + 0,24 = 1,24 ciclos/instr
   - IPC_real = 1 / 1,24 ≈ 0,806 instr/ciclo
   - Aceleración real = CPI_sin / CPI_real = 5 / 1,24 ≈ 4,03 (frente a S_ideal = 5)

d) Ley de Amdahl (f_mej = 0,50, SU_f = 2):
   - S_global = 1 / [ (1 - 0,50) + (0,50 / 2) ] = 1 / (0,50 + 0,25) = 1 / 0,75 = 4 / 3 ≈ 1,33
```

---

### 7.2 Riesgos estructurales en MIPS y modelo `F-D-R-E-W` — *Segundo parcial 2023 · Preg. 2 y Parcial 2015 · Preg. 4*

> **Fuente:** `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2023.pdf` (pág. PDF 3) y `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2015.pdf` (pág. PDF 2).

**Enunciado (Segundo parcial 2023 · Pregunta 2):** *¿Qué es un hazard estructural? Indique dos ejemplos y cómo podría resolverse uno de ellos.*
**Enunciado relacionado (Parcial 2015 · Pregunta 4):** *Describa el hazard estructural y explique cómo se resuelve su ocurrencia entre las etapas de Fetch y Read.*

**Solución consolidada (oficial):**
Un riesgo estructural ocurre cuando dos o más instrucciones presentes simultáneamente en el *pipeline* requieren el mismo recurso físico de hardware en el mismo ciclo de reloj. Considerando el *pipeline* MIPS de 5 etapas:

```text
Diagrama oficial (Segundo parcial 2023 · Pregunta 2, pág. PDF 3):
Ciclo     T1   T2   T3   T4   T5   T6   T7   T8
inst 1    IF   ID   EX   MEM  WB
inst 2         IF   ID   EX   MEM  WB
inst 3              IF   ID   EX   MEM  WB
inst 4                   IF   ID   EX   MEM  WB
```

1. **Ejemplo 1 (en `T3`, conflicto por la ALU):** si `IF` de `inst 3` usa la ALU para calcular el próximo `PC` al mismo tiempo que `inst 1` está usando la ALU en `EX`, ambas compiten por la misma ALU. *Solución:* incorporar un sumador independiente dedicado al cálculo de `PC + 4` en `IF` (o detener `inst 3`).
2. **Ejemplo 2 (en `T4`, conflicto por memoria/bus único):** `IF` de `inst 4` lee su instrucción desde memoria por el bus al mismo tiempo que `MEM` de `inst 1` (si es carga o almacenamiento) accede a datos en memoria por el mismo bus. En el modelo de 5 etapas del curso (`F-D-R-E-W`, *Parcial 2015 · Preg. 4*), este mismo conflicto aparece en `T3` entre `Read` de la instrucción 1 y `Fetch` de la instrucción 3. *Solución:* utilizar arquitectura **Harvard** (memorias o cachés separadas para instrucciones y datos con buses independientes) o insertar una espera (*stall*).

---

### 7.3 Dependencia `RAW` y adelantamiento (*Forwarding*) — *Segundo parcial 2025 · Preg. 2 y Parcial 2019 · Preg. 2*

> **Fuente:** `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2025/solSegundoParcialAC2025.pdf` (págs. PDF 3–4) y `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2019.pdf` (págs. PDF 1–2).

**Enunciado (Segundo parcial 2025 · Pregunta 2):**
*a) En el contexto de un procesador con pipeline, explique qué es una dependencia de datos RAW.*
*b) Considerando el pipeline MIPS de 5 etapas visto en el curso, brinde un ejemplo de código que presente esta dependencia. Explique por qué ocurre un hazard.*
*c) ¿Cómo se mitiga el hazard?*

**Solución (oficial + diagrama de ciclos de verificación):**
- **a)** Una dependencia **RAW** (*Read After Write*, lectura después de escritura) ocurre en una secuencia `i`, `j` cuando la instrucción posterior `j` intenta leer un operando (registro `x`) antes de que la instrucción anterior `i` lo haya escrito en su etapa de escritura. Sin mitigación, `j` opera con el valor desactualizado de `x`.
- **b)** Ejemplo oficial en MIPS (el *Parcial 2019 · Preg. 2* plantea análogamente `ADDI R01, 0x1000` / `SUBU R02, R01, R03`):

```asm
add r1, r2, r3               ; instrucción i: calcula r2 + r3 y escribe r1 en WB (CC5)
sub r4, r1, r5               ; instrucción j: lee r1 en ID (CC3) antes de CC5 -> RAW
```

```text
Ciclo                CC1  CC2  CC3  CC4  CC5  CC6
i: add r1, r2, r3    IF   ID   EX   MEM  WB      <- r1 se calcula al fin de EX (CC3) y se escribe en WB (CC5)
j: sub r4, r1, r5         IF   ID!  EX   MEM  WB <- sin forwarding lee r1 viejo en ID (CC3)
                                    ^
                                    +-- Con forwarding: recibe r1 desde EX/MEM al inicio de CC4 (0 stalls)
```

- **c) Mitigación (oficial 2025 y 2019):** (1) **Adelantamiento (*register forwarding*):** copiar los resultados desde los registros interetapa `EX/MEM` y `MEM/WB` a través de multiplexores hacia las entradas de la ALU, dejando el nuevo valor de `r1` disponible para el `EX` de `sub` en `CC4` sin esperar a `WB`; (2) **Detención por hardware (*stalls*) o inserción de `NOP` por el compilador** hasta que `add` complete `WB`; (3) **Reordenamiento de instrucciones** por el compilador intercalando instrucciones independientes.

---

### 7.4 Traza completa de 5 instrucciones MIPS (`ADD`, `LB`, `OR`, `ADDU`, `AND`) — *Examen 22/02/2013 · Preg. 3*

> **Fuente:** `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2013/solExAC20130222.pdf` (págs. PDF 1 y 4), contrastado con análisis propio de *forwarding* y *load-use*.

**Enunciado (Examen 22/02/2013 · Pregunta 3):** *Considere el pipeline del procesador MIPS visto en clase (`IF`, `ID`, `EX`, `MEM`, `WB`):*

```asm
ADD  $1, $3, $8              ; Suma registros $3 y $8 y guarda el resultado en $1
LB   $2, 0($1)               ; Carga el byte en dirección $1 y lo guarda en $2
OR   $1, $3, $8              ; OR binario entre $3 y $8, guarda en $1
ADDU $2, $1, $6              ; Suma sin signo $1 y $6, guarda en $2
AND  $5, $6, $7              ; AND binario entre $6 y $7, guarda en $5
```

*Realice un diagrama de tiempos mostrando para cada período de reloj, en qué etapa del pipeline se encuentra cada instrucción, mostrando claramente los hazards que se produzcan e indicando su tipo.*

**Análisis y comparación de soluciones:**
1. **Dependencias presentes en el código:**
   - Entre `ADD` y `LB` hay una dependencia **RAW sobre `$1`** (`ADD` escribe `$1`, `LB` lee `$1` para calcular la dirección base en `EX`).
   - Entre `LB` y `OR` no hay dependencia (`OR` lee `$3` y `$8`, que no fueron modificados, y sobrescribe `$1` luego de `LB` — en un *pipeline* en orden no hay riesgo `WAR` sobre `$1`).
   - Entre `OR` y `ADDU` hay otra dependencia **RAW sobre `$1`** (`OR` escribe `$1`, `ADDU` lee `$1`).
   - Entre `ADDU` y `AND` no hay dependencia (`AND` lee `$6` y `$7` y escribe `$5`).
2. **Versión A — Solución oficial publicada en el Examen 02/2013 (sin *forwarding*, sin escritura en medio ciclo; inserta 3 `NOP`s tras cada productor para esperar a que termine `WB`):**

```text
Solución oficial publicada (2013_02_22_examen_solucion.pdf pág. PDF 4):
Ciclo    1   2   3   4   5   6   7   8   9  10  11  12  13  14  15  16  17  18  19
ADD     IF  ID  EX MEM  WB
(3 NOP)      -   -   -
LB                      IF  ID  EX MEM  WB
OR                          IF  ID  EX MEM  WB
(3 NOP)                          -   -   -
ADDU                                    IF  ID  EX MEM  WB
AND                                         IF  ID  EX MEM  WB
Total en la traza oficial: 15 ciclos (hasta fin de AND en CC15; 3 NOPs entre ADD->LB y 3 entre OR->ADDU).
(Nota: en el PDF oficial las columnas 11..19 se listan en un segundo bloque debajo de 1..10.)
```

3. **Versión B — Análisis propio con *forwarding* completo (y escritura `WB` en 1.ª mitad / lectura `ID` en 2.ª mitad):**
   - `ADD -> LB` (`RAW` en `$1`): el resultado de `ADD` sale de `EX` en `CC3` y se adelanta por `EX/MEM` al `EX` de `LB` en `CC4` (**0 ciclos de espera**; notar que aquí el consumidor es `LB` usando `$1`, no un uso posterior del dato cargado por `LB`).
   - `OR -> ADDU` (`RAW` en `$1`): el resultado de `OR` sale de `EX` en `CC5` y se adelanta por `EX/MEM` al `EX` de `ADDU` en `CC6` (**0 ciclos de espera**).

```text
Con forwarding completo (análisis propio):
Ciclo    CC1  CC2  CC3  CC4  CC5  CC6  CC7  CC8  CC9
ADD      IF   ID   EX   MEM  WB
LB            IF   ID   EX   MEM  WB    <- recibe $1 de EX/MEM (CC3 -> CC4)
OR                 IF   ID   EX   MEM  WB
ADDU                    IF   ID   EX   MEM  WB  <- recibe $1 de EX/MEM (CC5 -> CC6)
AND                          IF   ID   EX   MEM WB
Total con forwarding: 9 ciclos (ahorra 6 ciclos respecto de la solución sin forwarding).
```

> **Consejo para parciales:** Si el enunciado no aclara si hay *forwarding* o si `WB`/`ID` comparten ciclo, declaralo explícitamente antes de dibujar el diagrama (por ejemplo: *"Asumiendo pipeline MIPS básico sin forwarding y con inserción de 2 NOPs por escritura en 1.ª mitad de WB, o 3 NOPs si se espera al fin de WB como en el Examen 02/2013"*).

---

### 7.5 Riesgos de control y predicción de saltos — *Segundo parcial 2022 · Preg. 2, Segundo parcial 2024 · Preg. 2 y Taller 2024 · Preg. 3*

> **Fuente:** `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solSegundoParcial2022.pdf` (págs. PDF 3–4), `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2024/solSegundoParcialAC2024.pdf` (págs. PDF 4–5) y `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2024/Taller_Preparación_Segundo_Parcial.pdf` (pág. PDF 1, Preg. 3 de Febrero 2015).

- **Segundo parcial 2022 · Pregunta 2:** *Explique qué es un hazard de control. Describa dos posibles técnicas para mitigarlos.*
  - **Respuesta oficial:** Es el riesgo provocado por instrucciones de salto (condicionales o incondicionales) u otras modificaciones de `PC`/`IP`: `IF` asume que la próxima instrucción es la siguiente en memoria, y cuando el salto se toma deben descartarse las instrucciones ya cargadas en etapas tempranas e iniciar un nuevo *fetch* en el destino. Técnicas válidas: **prefetch del destino** (buscar simultáneamente la siguiente y el destino, descartando la incorrecta) y **múltiples flujos** (duplicar etapas hasta la de decisión y vaciar luego el flujo no tomado), así como **salto demorado** o **predicción de saltos**.
- **Taller de preparación del 2.º parcial (2024) · Pregunta 3 (Febrero 2015):** *¿Qué son los hazards de control? ¿Por qué la predicción de saltos ayuda a mitigarlos?*
  - **Respuesta:** Como el salto condicional decide su camino en una etapa avanzada, mientras tanto el *pipeline* especula con la secuencia; al predecir el camino más probable (`T` o `NT`) según un criterio estático o dinámico, cada acierto evita vaciar el *pipeline* (0 ciclos perdidos) y cada fallo incurre en la misma penalización que sin predicción. Por lo tanto, a mayor tasa de aciertos, menor pérdida promedio de ciclos.
- **Segundo parcial 2024 · Pregunta 2:** *a) Explique en qué consiste la técnica de predicción de saltos e indique qué tipo de hazard mitiga. b) Describa una de las siguientes técnicas: i) predicción basada en la condición del salto, ii) conmutar taken/not taken, iii) Branch History Table.*
  - **Respuesta oficial:** Mitiga el **riesgo de control**. (i) **Basada en la condición:** ciertos códigos de operación/condiciones de salto tienden estadísticamente a tomarse y otros no (> 75 % aciertos). (ii) **Conmutar `T`/`NT`:** máquina de 4 estados (2 bits) basada en historia reciente que requiere dos fallos consecutivos para cambiar de predicción; buena en bucles, pero propensa a interferencia entre saltos distintos. (iii) **`BHT`:** tabla indexada por la dirección de los saltos recientes que almacena la historia de cada salto por separado, evitando que unos interfieran con otros.

---

### 7.6 Antidependencia `WAR` y límite del *pipeline* en orden — *Segundo parcial 2024 · Preg. 4*

> **Fuente:** `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2024/solSegundoParcialAC2024.pdf` (pág. PDF 5).

**Enunciado:** *a) Presente un ejemplo en MIPS de hazard WAR. Justifique. b) Explique la técnica de register renaming y por qué soluciona este tipo de hazards.*

**Respuesta oficial y vínculo con este módulo:**
- **a)** Ejemplo oficial en MIPS:

```asm
add r1, r2, r3               ; lee r2 como operando fuente
add r2, r4, r5               ; escribe r2 como operando destino (antidependencia WAR)
```

Se produce un riesgo **WAR** si la segunda instrucción escribe `r2` antes de que la primera logre leerlo. En un *pipeline* clásico **en orden** de 5 etapas esto **no puede ocurrir** (porque la lectura `ID` está antes que `WB`), pero sí ocurre en procesadores con **emisión fuera de orden** si la primera instrucción queda retenida esperando por `r3` en la ventana de instrucciones mientras la segunda avanza y completa primero.
- **b)** Con **renombramiento de registros (*register renaming*)**, el hardware dispone de un banco de registros físicos mayor e invisible al programador; al entrar en la ventana de instrucciones, el destino `r2` de la segunda instrucción se mapea a otro registro físico libre, de modo que aunque finalice antes no sobrescribe el registro físico que debe leer la primera instrucción (este tema se desarrolla en profundidad en `06_Superescalares.md`).

---

### 7.7 Guía de preguntas del *Práctico 12 (2025)*, errores frecuentes y autoevaluación

> **Fuente:** `Material_Curso/Temario/15_Superescalares/Practico12.pdf` (pág. PDF 1), `Material_Curso/Temario/15_Superescalares/Presentacion-practico12.pdf` (págs. PDF 1–5) y `2026_guia_p2_05_pipeline.pdf` (pág. 9).

| Pregunta del *Práctico 12 (2025)* (parte Pipeline) | Puntos obligatorios en la respuesta | Sección de referencia |
|---|---|---|
| **(a)** Describir las 5 etapas del *pipeline* MIPS visto en el curso | `IF` (con sumador `PC + 4`), `ID` (decodificación + lectura de registros), `EX` (ALU / cálculo de dirección), `MEM` (solo `lw`/`sw`, pero todas pasan por aquí), `WB` (escritura en registro destino) | Sección 3 |
| **(b)** Qué son los *hazards* de control y técnicas para mitigarlos | Modificación de `PC`/`IP` e invalidación de *fetches* secuenciales; *prefetch* del destino, múltiples flujos, salto demorado (*delay slot*) y predicción | Sección 6 |
| **(c)** Qué son los *hazards* estructurales y dos ejemplos en MIPS de 5 etapas | Conflicto por hardware compartido; ejemplo 1: ALU en `IF` vs `EX` (`T3`), ejemplo 2: bus/memoria única en `IF` vs `MEM` (`T4`), soluciones: sumador aparte, Harvard o *stall* | Sección 4 |
| **(d)** Qué son los *hazards* de datos, los 3 tipos y un ejemplo MIPS de cada uno | `RAW` (`add r1,r2,r3` / `sub r4,r1,r5`), `WAR` (`add r1,r2,r3` / `add r2,r4,r5`, solo fuera de orden) y `WAW` (`mul r1,r2,r3` / `add r1,r4,r5`, solo finalización fuera de orden) | Sección 5 |
| **(e)** Predicción de saltos, estructura `BHT` y diferencia con el predictor de 2 bits global | El predictor de 2 bits usa 1 máquina de 4 estados global (otros saltos la contaminan); la `BHT` indexa por dirección de salto para llevar historia independiente por cada salto | Sección 6 |

**Errores frecuentes a evitar en el examen:**
- Decir que el *pipeline* reduce la latencia individual de una instrucción (reduce el tiempo total de muchas instrucciones aumentando el *throughput*, no la latencia individual).
- Poner ejemplos de `WAR` o `WAW` diciendo que ocurren en el *pipeline* clásico en orden de 5 etapas (solo ocurre `RAW`).
- Olvidar el ciclo de burbuja en el caso *load-use* al explicar *forwarding*.
- Afirmar que el compilador puede arreglar un conflicto estructural `IF`/`MEM` de memoria única insertando un `NOP` (en `IF` igualmente no puede leer el `NOP` porque el bus está ocupado; requiere *stall* por hardware o arquitectura Harvard).
---

## 8. Profundización bibliográfica (Morris Mano, Stallings y CS:APP)

> **Siglas de esta sección**
- **EX / FO / DA / FI**: etapas de ejecución, búsqueda de operandos, decodificación y búsqueda de instrucción
- **RISC** (*Reduced Instruction Set Computer*): arquitectura de repertorio reducido

> **Fuente (bibliografía complementaria):** Morris Mano (3.ª ed., Cap. 9, sec. 9-2 a 9-5, págs. 304–320), William Stallings (8.ª ed., Cap. 12.4 y 13.5) y CS:APP (3.ª ed., Cap. 4, sec. 4.4–4.5, págs. 448–504).

| Tema | Aporte de Morris Mano (3.ª ed.) | Contraste con el curso |
|---|---|---|
| **Pipeline aritmético (flotante)** | Descompone suma/resta en punto flotante en 4 segmentos (comparar exponentes, alinear mantisas, sumar/restar, normalizar) separados por registros intermedios (*sec. 9-3, pág. 311–312*). | Ilustra que el *pipelining* aplica tanto a unidades funcionales como a la ejecución de instrucciones. |
| **Pipeline de instrucciones y conflictos** | Detalla el pipeline de 4–6 etapas (`FI`, `DA`, `FO`, `EX`) y muestra cómo un salto o una dependencia de datos impide avanzar al ritmo ideal de 1 instrucción/ciclo (*sec. 9-4, págs. 313–316*). | Equivalente conceptual directo a `IF/ID/EX/MEM/WB` y los riesgos `RAW`/control vistos en `Notas_18_Pipeline_2025_v4.3c.pdf`. |
| **Mitigación de saltos y *delayed branch*** | Describe la prebúsqueda dual (*prefetch* de la instrucción siguiente y de la dirección destino del salto) y los esquemas RISC de *delayed load* y *delayed branch* (*sec. 9-5, págs. 317–320*). | Complementa el análisis de predicción de saltos y ranuras de retardo del curso. |

| **Apoyo extra: H&P 6.ª ed. (fuera de bibliografía básica)** | Analiza el *pipeline* clásico RISC de 5 etapas, riesgos de datos con *forwarding* (`C-12–C-17`, `C-36–C-37`) y predicción de saltos con *branch-prediction buffers* (*Apéndice C, C.1–C.5, págs. C-2–C-54*). | Coincide con la referencia citada en el tema 15 del EVA para *Pipeline*. |
---

## Anexo A: Siglas y variables de este documento

> **Fuente:** Consolidado de `T09_2025_apunte_cap18_pipeline_v4.3c.pdf`, `2026_guia_p2_05_pipeline.pdf` (pág. 10) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Secs. 2.5, 12.4 y 13.6).

| Sigla / Símbolo | Inglés / Origen | Significado en español |
|---|---|---|
| **ALU** | *Arithmetic Logic Unit* | Unidad aritmético-lógica |
| **BHT** | *Branch History Table* | Tabla de historia de saltos indexada por dirección de salto |
| **CC** | *Clock Cycle* | Ciclo de reloj en diagramas de tiempo del *pipeline* |
| **CISC** | *Complex Instruction Set Computer* | Arquitectura con repertorio complejo y largo variable de instrucción |
| **CMOS** | *Complementary Metal-Oxide-Semiconductor* | Tecnología de fabricación de circuitos integrados |
| **CPI** | *Cycles Per Instruction* | Ciclos de reloj promedio por instrucción ejecutada |
| **CPU** | *Central Processing Unit* | Unidad central de proceso |
| **$d$** | *Latch delay* | Retardo de registro interetapa (*setup* + *hold* + reloj a salida) |
| **E/S** | *Input / Output* | Entrada y salida |
| **EX / ID / IF / MEM / WB** | *Execute / Instruction Decode / Fetch / Memory / Write Back* | Las 5 etapas del *pipeline* clásico de MIPS |
| **EX/MEM, ID/EX, IF/ID, MEM/WB** | *Pipeline latches / registers* | Registros de *pipeline* entre etapas adyacentes |
| **F / D / R / E / W** | *Fetch / Decode / Read / Execute / Write* | Las 5 etapas del modelo didáctico general del curso |
| **$f$ / $\tau$** | *Frequency / Clock period* | Frecuencia de reloj ($\text{Hz}$) y período ($\tau = 1/f$) |
| **$f_{\text{mej}}$ / $SU_f$** | *Enhanced fraction / Speedup of feature* | Fracción mejorada y factor de aceleración parcial en la Ley de Amdahl |
| **GHz / MHz** | *Gigahertz / Megahertz* | $10^9$ / $10^6$ ciclos por segundo |
| **GIPS / MIPS** | *Giga / Million Instructions Per Second* | Miles de millones / millones de instrucciones por segundo |
| **$I_c$** | *Instruction count* | Cantidad dinámica de instrucciones ejecutadas |
| **IPC** | *Instructions Per Cycle* | Instrucciones completadas por ciclo ($\text{IPC} = 1 / \text{CPI}$) |
| **IR / PC** | *Instruction Register / Program Counter* | Registro de instrucción y puntero de próxima instrucción |
| **$k$ / $n$ / $T$** | — | Cantidad de etapas ($k$), cantidad de instrucciones ($n$) y duración de etapa ($T$) |
| **$\lambda$ / $c$** | *Wavelength / Speed of light* | Longitud de onda ($\lambda = c / f$) y velocidad de propagación electromagnética |
| **MIPS (arquitectura)** | *Microprocessor without Interlocked Pipeline Stages* | Arquitectura RISC de 5 etapas desarrollada en Stanford |
| **MUX** | *Multiplexer* | Multiplexor de selección de rutas (p. ej. para *forwarding*) |
| **NOP** | *No OPeration* | Instrucción nula o burbuja en el *pipeline* |
| **NT / T** | *Not Taken / Taken* | Salto condicional no tomado / tomado |
| **r0 ($0 / $zero)** | *Zero register* | Registro de MIPS cableado permanentemente a la constante `0` |
| **RAW / WAR / WAW** | *Read After Write / Write After Read / Write After Write* | Dependencia verdadera / antidependencia / dependencia de salida |
| **RISC** | *Reduced Instruction Set Computer* | Arquitectura de instrucciones simples, largo fijo y modelo *load/store* |
| **$S$** | *Speedup* | Factor de aceleración ($T_{\text{sin}} / T_{\text{con}}$) |
| **SPARC** | *Scalable Processor Architecture* | Arquitectura RISC de 4 etapas que popularizó el salto demorado |
| **SPEC** | *Standard Performance Evaluation Corporation* | Estándar industrial de evaluación de rendimiento mediante programas reales |

---

## Anexo B: Registro completo de fuentes citadas

| Archivo en el repositorio | Tipo | Secciones respaldadas |
|---|---|---|
| `Material_Curso/Temario/14_Pipeline/Notas_18_Pipeline_2025_v4.3c.pdf` | Apunte oficial | Secciones 1, 2, 3, 4, 5, 6, Anexo A |
| `Material_Curso/OpenFING/Teorico_2022/2022_clase_19_rendimiento_y_pipeline.md` | Transcripción clase | Portada, Secciones 1, 2, 3, 4, 5, 6, 7 |
| `Material_Curso/OpenFING/Teorico_2014/2014_clase_23_pipeline.md` | Transcripción clase | Portada, Secciones 2, 3, 4, 5, 6 |
| `Material_Curso/Temario/15_Superescalares/Practico12.pdf` | Práctico oficial | Portada, Sección 7 |
| `Material_Curso/Temario/15_Superescalares/Presentacion-practico12.pdf` | Diapositiva docente | Portada, Sección 7 |
| `Material_Curso/Material_Complementario_No_Oficial/Guia_Segundo_Parcial_2026/2026_guia_p2_05_pipeline.pdf` | Guía previa v2 | Portada, Secciones 1–7, Anexo A |
| `Material_Curso/Material_Complementario_No_Oficial/Resumenes_Estudiantes/2026_notas_teoricas_segundo_parcial.pdf` | Resumen general | Portada (contraste temático Cap. 9) |
| `Material_Curso/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` | Bibliografía | Secciones 1, 2, 3, 5, 6, 7, Anexo A |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2015.pdf` | Parcial oficial | Secciones 4, 7 |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2019.pdf` | Parcial oficial | Secciones 5, 7 |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solSegundoParcial2022.pdf` | Parcial oficial | Secciones 6, 7 |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2023.pdf` | Parcial oficial | Secciones 4, 7 |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2024/solSegundoParcialAC2024.pdf` | Parcial oficial | Secciones 5, 6, 7 |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2024/Taller_Preparación_Segundo_Parcial.pdf` | Taller oficial | Sección 7 |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2025/solSegundoParcialAC2025.pdf` | Parcial oficial | Secciones 5, 7 |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2013/solExAC20130222.pdf` | Examen oficial | Secciones 5, 7 |
| `Material_Curso/Bibliografia/Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf` | Bibliografía | Cap. 4 sec. 4.4–4.5 (Pipelining y Pipeline Hazards) |
| `Material_Curso/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf` | Bibliografía | Complemento bibliográfico (Cap. 9, sec. 9-2 a 9-5, págs. 304–320) |
| `Material_Curso/Bibliografia/Computer Architecture, Sixth Edition_ A Quantitative Approach ( PDFDrive ).pdf` | Apoyo bibliográfico extra | Apoyo extra fuera del programa básico (Apéndice C, sec. C.1–C.5, págs. C-2–C-54) |
