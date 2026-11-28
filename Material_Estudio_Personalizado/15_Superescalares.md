---
titulo: "15 · Procesadores Superescalares y Ejecución Fuera de Orden"
modulo: "15"
parcial: "2do Parcial"
tema_eva: "Temario/15_Superescalares"
estilo: "v2"
estado: "completo"
fecha: "2026-11-25"
fuentes_principales:
  - "Material_Curso/Temario/15_Superescalares/Notas_Superescalares_2025.pdf"
  - "Material_Curso/OpenFING/Teorico_2022/2022_clase_21_superescalares.md"
  - "Material_Curso/OpenFING/Teorico_2022/2022_clase_19_rendimiento_y_pipeline.md"
fuentes_complementarias:
  - "Material_Curso/Material_Curso_Anterior/Notas de teórico 2025 y 2024-20261125/2024/superescalares.pdf"
  - "Material_Curso/Temario/14_Pipeline/Notas_18_Pipeline_2025_v4.3c.pdf"
  - "Material_Curso/Temario/15_Superescalares/Practico12.pdf"
  - "Material_Curso/Temario/15_Superescalares/Presentacion-practico12.pdf"
  - "Material_Curso/Material_Complementario_No_Oficial/Guia_Segundo_Parcial_2026/2026_guia_p2_06_superescalares.pdf"
  - "Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2024/solSegundoParcialAC2024.pdf"
  - "Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2024/Taller_Preparación_Segundo_Parcial.pdf"
  - "Material_Curso/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf"
  - "Material_Curso/Bibliografia/Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf"
  - "Material_Curso/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf"
  - "Material_Curso/Bibliografia/Computer Architecture, Sixth Edition_ A Quantitative Approach ( PDFDrive ).pdf"
---

# 15 · Procesadores Superescalares y Ejecución Fuera de Orden

> **Material de estudio integrado (Estilo v2)** · Arquitectura de Computadoras (Facultad de Ingeniería, UdelaR)
>
> **Cobertura de fuentes:** Presentación teórica oficial de superescalares (`T09_2025_apunte_superescalares.pdf` y contraste con la versión 2024), transcripción completa recuperada de la Clase 21 (2022) y de la Clase 19 (2022), apunte de segmentación de instrucciones (capítulo 18), Práctico 12 (2025), Diapositivas del Práctico 12 (2026), Segundo Parcial 2024, Taller de preparación del Segundo Parcial (2024), guía previa `2026_guia_p2_06_superescalares.pdf` y bibliografía de Stallings (8.ª edición, capítulos 14 y 21).

> **Aviso obligatorio sobre el algoritmo de Tomasulo (foro de EVA):** El **algoritmo de Tomasulo NO se evalúa** en el Segundo Parcial. Aunque aparece mencionado en la Clase 21 (2022) y ocupaba cuatro diapositivas al cierre de la versión 2024 del apunte (`T09_2024_apunte_superescalares.pdf`, págs. PDF 62–65), fue removido del material oficial en 2025 (`T09_2025_apunte_superescalares.pdf`) y no se dictó en el teórico. Asimismo, en la Clase 21 (2022) (`p024`, `01:57:20–02:01:30`) se aclara que la evaluación apunta al **entendimiento conceptual** de definiciones, paralelismo, dependencias y estructuras de hardware, no a trazar un programa extenso ciclo a ciclo desde cero.

## Guía rápida de evaluación en el Segundo Parcial

> **Fuente (guía previa, Clase 19 (2022) y Clase 21 (2022)):** Síntesis de `2026_guia_p2_06_superescalares.pdf` (pág. PDF 1), `T09_2022_clase_19_rendimiento_y_pipeline.md` (`p023`, `01:51:35–01:54:31`) y `T09_2022_clase_21_superescalares.md` (`p024`, `01:57:20–02:01:30`).

| Qué suele evaluarse en el parcial | Dónde está en esta guía |
|---|---|
| Operaciones multiciclo, unidades funcionales separadas y aparición del riesgo de escritura tras escritura | Sección 1 |
| Superescalar frente a supersegmentado, ancho de emisión, paralelismo del programa frente a paralelismo de la máquina | Sección 2 |
| Dependencias verdaderas, falsas dependencias (anti-dependencia y de salida), recursos y control | Sección 3 |
| Políticas de emisión y finalización, ventana de instrucciones, interrupciones precisas, retiro en orden y cola de reorden | Sección 4 |
| Renombrado dinámico de registros (tabla de renombrado, registros físicos y ejemplo de dos o tres instrucciones) | Sección 5 |
| Ejecución especulativa tras saltos condicionales y contraste con palabras de instrucción muy largas | Sección 6 |
| Escalabilidad de la búsqueda múltiple, redes de adelantamiento y micro-operaciones | Sección 7 |
| Preguntas resueltas de Parcial 2024, Taller (2024), Práctico 12 (2025), Diapositivas (2026) y ejemplos de Clase 21 (2022) | Sección 8 |
| Errores frecuentes y lista de autoevaluación | Sección 9 |

| Qué se espera que expliques con precisión | Qué conviene evitar en tu respuesta |
|---|---|
| Diferenciar con claridad paralelismo del programa frente a paralelismo a nivel de máquina. | Confundir el renombrado de registros con una técnica que elimina dependencias verdaderas. |
| Justificar por qué el retiro final debe hacerse siempre en orden mediante la cola de reorden. | Afirmar que el retiro o actualización arquitectónica ocurre fuera de orden. |
| Mostrar con un ejemplo breve de ensamblador qué es un riesgo de escritura tras lectura y cómo lo resuelve el renombrado. | Responder que un riesgo de escritura tras lectura aparece en un cauce clásico estrictamente en orden. |

---

## 1. De MIPS ideal a operaciones multiciclo y micro-operaciones

> **Siglas de esta sección**
> - **ALU** (*Arithmetic Logic Unit*): unidad aritmético-lógica
> - **CISC** (*Complex Instruction Set Computer*): computadora de repertorio complejo de instrucciones
> - **EX** (*Execute*): etapa de ejecución
> - **FP** (*Floating Point*): aritmética en punto flotante
> - **IA-32** (*Intel Architecture 32-bit*): arquitectura x86 de 32 bits de Intel
> - **ID** (*Instruction Decode*): etapa de decodificación y lectura de registros
> - **IF** (*Instruction Fetch*): etapa de búsqueda de instrucción
> - **MEM** (*Memory Access*): etapa de acceso a memoria
> - **MIPS** (*Microprocessor without Interlocked Pipeline Stages*): arquitectura RISC de referencia en 5 etapas
> - **RISC** (*Reduced Instruction Set Computer*): computadora de repertorio reducido de instrucciones
> - **UC** (*Control Unit*): unidad de control
> - **WAW** (*Write After Write*): dependencia de salida (falsa dependencia)
> - **WB** (*Write Back*): etapa de escritura de resultados en el banco de registros

> **Fuente (apunte oficial y Clase 21 (2022)):** Síntesis de `T09_2025_apunte_superescalares.pdf` (págs. PDF 6–20), `T09_2022_clase_21_superescalares.md` (`p003`–`p007`, `00:10:30–00:35:48`) y `2026_guia_p2_06_superescalares.pdf` (págs. PDF 1–2).

En el modelo ideal de **MIPS** de 5 etapas (`IF`, `ID`, `EX`, `MEM`, `WB`) estudiado en el módulo anterior, se asume que toda operación en `EX` tarda exactamente un ciclo de reloj. En un procesador real, las latencias de circuito son muy dispares: una suma entera o una operación lógica tarda una fracción de nanosegundo, mientras que una multiplicación o división en punto flotante requiere decenas de ciclos.

### 1.1 Dos alternativas de diseño frente a operaciones multiciclo

| Alternativa de diseño | Mecanismo | Consecuencia sobre el rendimiento |
|---|---|---|
| **Alargar el período de reloj** | Fijar el ciclo de reloj según la operación más lenta (por ejemplo, la división) | Desaprovecha el hardware rápido: obliga a `ADD`, `XOR` o `OR` a tardar lo mismo que una división (`Clase 21 (2022)`, `00:15:31`) |
| **Separar unidades funcionales** | Dividir `EX` en múltiples caminos especializados, cada uno con su propia latencia y posible segmentación interna | Mantiene el reloj rápido, pero habilita la **finalización fuera de orden** y nuevos conflictos (*hazards*) |

```mermaid
flowchart LR
    ID["Etapa ID (Decodificacion)"] --> ALU["ALU entera (1 ciclo)"]
    ID --> MUL["Multiplicador FP/entero (7 etapas M1..M7 en pipeline)"]
    ID --> ADD["Sumador FP (4 etapas A1..A4 en pipeline)"]
    ID --> DIV["Divisor FP/entero (24 ciclos sin pipeline)"]
    ALU --> MEM["Etapa MEM"]
    MUL --> MEM
    ADD --> MEM
    DIV --> MEM
    MEM --> WB["Etapa WB (Banco de registros)"]
```

> **Fuente del esquema:** `T09_2025_apunte_superescalares.pdf` (págs. PDF 8–9, adaptado de Hennessy y Patterson, *Computer Architecture: A Quantitative Approach*, 2011) y `T09_2022_clase_21_superescalares.md` (`p004`, `00:15:31–00:20:41`).

### 1.2 Consecuencias inmediatas al separar unidades funcionales

Al permitir caminos de distinta duración en `EX`, una secuencia de instrucciones sin dependencias entre sí exhibe **finalización fuera de orden** (*out-of-order completion*):

```text
Secuencia (T09_2025_apunte_superescalares.pdf, pág. PDF 10):
Ciclo:    1    2    3    4    5    6    7    8    9   10   11
MUL.D    IF   ID   M1   M2   M3   M4   M5   M6   M7  MEM   WB   ; termina en ciclo 11 (última)
ADD.D         IF   ID   A1   A2   A3   A4  MEM   WB             ; termina en ciclo 9
L.D                IF   ID   EX  MEM   WB                       ; termina en ciclo 7
S.D                     IF   ID   EX  MEM   WB                  ; termina en ciclo 8
```

De este fenómeno emergen cuatro problemas de diseño que no existían en el cauce clásico de 5 etapas:

1. **Colisión simultánea en `MEM` / `WB` (hazard estructural de salida):** varias instrucciones de distinta latencia pueden alcanzar `MEM` y `WB` en el mismo ciclo.
   - *Solución A (ahorrar hardware):* un único camino compartido tras `EX`; la etapa `ID` debe incluir lógica combinatoria para detectar el futuro choque y **detener** (*stall*) la instrucción más nueva.
   - *Solución B (agregar hardware):* multiplicar caminos hacia `WB` y dotar al banco de registros de **múltiples puertos de escritura**.

```text
Ejemplo oficial (T09_2025_apunte_superescalares.pdf, págs. PDF 14 y 16):
  ADD.D F2, F0, F8     ; sumador FP (4 ciclos)
  XOR   R1, R2, R3     ; ALU entera  (1 ciclo)
  OR    R4, R5, R6     ; ALU entera  (1 ciclo)
  ADD   R7, R8, R9     ; ALU entera  (1 ciclo)

Con 1 solo camino a MEM/WB (hazard estructural detectado en ID, pág. 14):
Ciclo:   1    2    3    4    5    6    7    8    9
ADD.D   IF   ID   A1   A2   A3   A4  MEM   WB
XOR          IF   ID   EX  MEM   WB
OR                IF   ID   EX  MEM   WB
ADD                    IF   ID  [ID]  EX  MEM   WB   ; frena 1 ciclo en ID para no chocar en MEM en ciclo 7

Con múltiples caminos y multipuerto de escritura (pág. 16):
Ciclo:   1    2    3    4    5    6    7    8
ADD.D   IF   ID   A1   A2   A3   A4  MEM   WB        ; en ciclo 7: ADD.D y ADD coinciden en MEM!
XOR          IF   ID   EX  MEM   WB                  ; en ciclo 6: XOR en WB y OR en MEM
OR                IF   ID   EX  MEM   WB             ; en ciclo 7: OR en WB y ADD.D/ADD en MEM
ADD                    IF   ID   EX  MEM   WB        ; en ciclo 8: ADD.D y ADD escriben en WB a la vez
```

2. **Hazard estructural en unidades no segmentadas:** como el divisor de 24 ciclos **no** tiene segmentación interna (*pipeline*), dos divisiones separadas por menos de 24 ciclos no pueden solaparse; la segunda debe esperar (`T09_2025_apunte_superescalares.pdf`, pág. PDF 11; `Clase 21 (2022)`, `00:20:44`).
3. **Aparición de dependencias `WAW`:** si una instrucción larga y otra posterior más corta escriben en el mismo registro destino, la más vieja sobreescribe al final el valor de la más nueva, violando el orden lógico del programa:

```text
Ejemplo oficial de WAW (T09_2025_apunte_superescalares.pdf, pág. PDF 19):
Ciclo:            1    2    3    4    5    6    7    8    9   10   11
mul.d F2, F0, F8 IF   ID   M1   M2   M3   M4   M5   M6   M7  MEM   WB   ; pisa F2 en ciclo 11 (MAL!)
add.d F2, F4, F6      IF   ID   A1   A2   A3   A4  MEM   WB             ; escribe F2 en ciclo 9
```

   - *Soluciones:* detectar la coincidencia de destino en `ID` y detener la instrucción más nueva, o bien aplicar **renombrado de registros** (Sección 5).
4. **Instrucciones CISC complejas y descomposición en micro-operaciones:** en arquitecturas como **IA-32**, copiar cadenas de bytes o mover bloques memoria-memoria requeriría unidades funcionales de decenas o cientos de ciclos, disparando las conexiones de adelantamiento (*forwarding*) y la densidad de finalizaciones fuera de orden. La solución industrial consiste en que la **UC** decodifique cada instrucción compleja en **microinstrucciones** (*micro-ops*) simples estilo **RISC** e introduzca esas micro-operaciones en el cauce (`T09_2025_apunte_superescalares.pdf`, págs. PDF 17–18; `Clase 21 (2022)`, `00:25:45–00:35:48`; Stallings Sec. 14.3, pág. libro 538 / PDF 561).

---

## 2. Superpipeline frente a Superescalar, ILP, MLP e IPC

> **Siglas de esta sección**
> - **CPI / IPC**: ciclos por instrucción / instrucciones por ciclo (*Instructions Per Cycle*)
> - **CPU** (*Central Processing Unit*): unidad central de proceso
> - **ILP** (*Instruction Level Parallelism*): paralelismo a nivel de instrucción
> - **L1** (*Level 1 Cache*): memoria caché de primer nivel (separada en instrucciones y datos)
> - **MLP** (*Machine Level Parallelism*): paralelismo a nivel de máquina
> - **NOP** (*No Operation*): instrucción nula de relleno
> - **PC** (*Program Counter*): contador de programa
> - **UF** (*Functional Unit*): unidad funcional (ALU, multiplicador, sumador FP, divisor)

> **Fuente (apunte oficial, Diapositivas Práctico 12 (2026), Clase 21 (2022) y Stallings):** Síntesis de `T09_2025_apunte_superescalares.pdf` (págs. PDF 29–40), `T09_2026_diapo_practico_12_pipeline_superescalares.pdf` (págs. PDF 6–7), `T09_2022_clase_21_superescalares.md` (`p011`–`p016`, `00:51:24–01:22:03`) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Cap. 14, págs. libro 523–529 / PDF 546–552).

### 2.1 Superpipeline frente a Superescalar

Un cauce escalar clásico logra, como máximo ideal, **una instrucción completada por ciclo** (`IPC <= 1`). Para superar ese techo existen dos enfoques arquitectónicos complementarios que suelen confundirse:

| Criterio | Enfoque **Superpipeline** (*supersegmentado*) | Enfoque **Superescalar** (*emisión múltiple*) |
|---|---|---|
| **Principio básico** | Subdivide cada etapa del cauce en sub-etapas más cortas (por ejemplo, 2 por ciclo de reloj externo) usando un reloj interno más rápido | Replica hardware (búsqueda, decodificación, puertos, **UF**) para **emitir y ejecutar múltiples instrucciones en paralelo** en el mismo ciclo |
| **Ancho / grado típico** | Grado $k$: inicia 1 instrucción cada $1/k$ de ciclo externo | Ancho $N$ (*N-wide superscalar*): inicia hasta $N$ instrucciones por ciclo (`IPC` hasta $N$) |
| **Comportamiento al arranque y ante saltos** | Sufre mayor retraso relativo al llenar las sub-etapas al inicio del programa o tras un fallo de salto | Arranca en paralelo desde el primer ciclo; menor latencia de llenado para igual grado de concurrencia |
| **Requisito principal** | Lógica equilibrada en etapas muy cortas y alta frecuencia interna | Detección de dependencias entre instrucciones simultáneas y duplicación de **UF** y puertos |

> **Fuente comparativa:** Análisis basado en `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Sec. 14.1, *Superscalar versus Superpipelined*, págs. libro 525–526 / PDF 548–549, Fig. 14.2) y `T09_2025_apunte_superescalares.pdf` (pág. PDF 35).

```text
Comparación esquemática en ciclos base (adaptado de Stallings Fig. 14.2, pág. libro 525 / PDF 548):

Ciclo base:         0       1       2       3       4       5
Pipeline simple (4 etapas: F, D, E, W) -> IPC máximo = 1
  i0:             [ F ]   [ D ]   [ E ]   [ W ]
  i1:                     [ F ]   [ D ]   [ E ]   [ W ]
  i2:                             [ F ]   [ D ]   [ E ]   [ W ]

Superpipeline grado 2 (cada etapa dura 1/2 ciclo base) -> inicia 1 inst cada 0.5 ciclo
  i0:             [F][D]  [E][W]
  i1:               [F][D] [E][W]
  i2:                 [F][D][E][W]
  i3:                    [F][D][E][W]

Superescalar ancho 2 (2 tuberías en paralelo) -> IPC máximo = 2
  i0 (vía A):     [ F ]   [ D ]   [ E ]   [ W ]
  i1 (vía B):     [ F ]   [ D ]   [ E ]   [ W ]
  i2 (vía A):             [ F ]   [ D ]   [ E ]   [ W ]
  i3 (vía B):             [ F ]   [ D ]   [ E ]   [ W ]
```

### 2.2 Paralelismo a nivel de instrucción (`ILP`), paralelismo a nivel de máquina (`MLP`) e `IPC`

En `T09_2025_apunte_superescalares.pdf` (págs. PDF 29–30), `T09_2026_diapo_practico_12_pipeline_superescalares.pdf` (pág. PDF 7) y `Clase 21 (2022)` (`p011`–`p012`, `00:51:24–01:01:46`) se distinguen con rigor tres magnitudes:

| Concepto | De qué es propiedad | Significado | Ejemplo y cota |
|---|---|---|---|
| **ILP** | Del **programa** | Grado en que las instrucciones del código pueden ejecutarse en paralelo sin alterar la lógica; depende de las dependencias de datos y de control | `a = b + c; d = e + f;` tiene alto **ILP**; `a = b + c; d = a + f;` tiene **ILP** limitado |
| **MLP** (*paralelismo a nivel de máquina*) | De la **CPU** | Capacidad del hardware para ejecutar instrucciones en paralelo (ancho de emisión, cantidad de **UF**, ventana, puertos) | Un cauce simple tiene `MLP = 1` en finalización; un superescalar ancho $N$ busca `MLP = N` |
| **IPC** | De la **ejecución conjunta** | Rendimiento real alcanzado (instrucciones completadas por ciclo de reloj) | Acotado por el menor entre ambos: `IPC <= min(ILP, MLP)` |

```text
Relación fundamental (2024_taller_preparacion_parcial_2.pdf Preg. 5; Stallings pág. libro 529):
  IPC_real <= min(ILP_programa, MLP_maquina)

  - Máquina muy ancha (MLP alto) + código secuencial dependiente (ILP bajo) -> UF ociosas.
  - Código muy independiente (ILP alto) + CPU escalar (MLP = 1)           -> cuello de botella en CPU.
```

> **Limitaciones fundamentales del ILP (Stallings Sec. 14.1, págs. libro 526–528 / PDF 549–551):** el grado efectivo de **ILP** aprovechable queda restringido por cinco factores: (1) dependencias verdaderas de datos, (2) dependencias procedimentales (saltos y longitud variable de instrucción), (3) conflictos de recursos, (4) dependencias de salida y (5) anti-dependencias, además de la **latencia de cada operación** (por ejemplo, una lectura desde caché o memoria que tarda varios o cientos de ciclos).

### 2.3 Explotación estática frente a explotación dinámica del ILP

- **Técnicas estáticas (compilador):** analizan el código en tiempo de compilación y lo reordenan o rellenan ranuras de salto retardado (*delay slot*) para evitar bloqueos sin modificar el hardware; exigen que el compilador conozca las latencias exactas del procesador (`T09_2025_apunte_superescalares.pdf`, págs. PDF 31–34; `Clase 21 (2022)`, `00:56:25–01:01:46`).

```text
Reordenamiento estático en MIPS de 5 etapas SIN forwarding (T09_2025_apunte_superescalares.pdf, págs. 32–33):
Código original (9 ciclos):                    Código reordenado por compilador (8 ciclos):
  addi $3, $5, 4000  ; IF ID EX MEM WB           addi $3, $5, 4000  ; IF ID EX MEM WB
  xor  $4, $3, $2    ;    IF ID [ID][ID] EX...   sub  $1, $5, $6    ;    IF ID EX MEM WB  (adelantada!)
  sub  $1, $5, $6    ;       IF [IF][IF] ID...   xor  $4, $3, $2    ;       IF ID [ID] EX MEM WB
```

- **Técnicas dinámicas (hardware):** la propia **CPU** detecta el **ILP** en tiempo de ejecución mediante adelantamiento de registros (*forwarding*), emisión fuera de orden con ventana de instrucciones, renombrado de registros y ejecución especulativa (`T09_2025_apunte_superescalares.pdf`, pág. PDF 31).

### 2.4 Arquitectura de un superescalar básico de ancho 2

Un procesador superescalar de ancho $N$ requiere como mínimo la capacidad de buscar, decodificar, emitir y ejecutar $N$ instrucciones simultáneamente. Para $N = 2$ (*2-wide superscalar*), `T09_2025_apunte_superescalares.pdf` (págs. PDF 35–40) y `Clase 21 (2022)` (`p013`–`p016`, `01:01:46–01:22:03`) establecen cinco requisitos mínimos de hardware:

1. **Fetch de al menos 2 instrucciones por ciclo:** bus más ancho entre **CPU** y caché **L1** de instrucciones (se suelen leer bloques alineados de tamaño fijo y seleccionar hasta 2 instrucciones válidas, afrontando el cruce de líneas de caché y los saltos dentro del par leído).
2. **Banco de registros con 4 puertos de lectura y 2 puertos de escritura:** cada par de instrucciones puede leer hasta 2 operandos fuente y escribir hasta 2 destinos por ciclo.
3. **Lógica de despacho (*issue logic*):** verifica dependencias y disponibilidad de recursos antes de lanzar las instrucciones.
4. **Lógica de control duplicada** para gobernar ambos caminos de datos en paralelo.
5. **Al menos 2 unidades funcionales (`UF`):** por ejemplo, 2 **ALU** enteras o combinadas con multiplicadores/divisores (si una sola vía conecta con memoria de datos, las instrucciones de carga/almacenamiento deben enrutarse únicamente por esa vía).

```mermaid
flowchart LR
    PC["PC + Sumador"] --> IMEM["Cache L1 Instrucciones (bus ancho: IR1, IR2)"]
    IMEM -->|"Via A (IR1)"| REG["Banco de Registros (4 puertos lectura, 2 escritura)"]
    IMEM -->|"Via B (IR2)"| REG
    REG -->|"reg_1_1, reg_1_2"| ALU1["UF 1: ALU + Detector salto"]
    REG -->|"reg_2_1, reg_2_2"| ALU2["UF 2: ALU"]
    ALU1 --> DMEM["Memoria de Datos (Via A)"]
    ALU1 --> WB["Write Back (2 puertos)"]
    DMEM --> WB
    ALU2 --> WB
    WB --> REG
```

> **Fuente del esquema:** Paráfrasis estructural del diagrama de `T09_2025_apunte_superescalares.pdf` (pág. PDF 36) y `T09_2022_clase_21_superescalares.md` (`p013`, `01:01:46–01:06:47`).

En el caso ideal (8 instrucciones independientes sin dependencias ni saltos), se levanta la restricción de "una sola instrucción por etapa" y desde el ciclo 5 completan 2 instrucciones por ciclo (`IPC = 2`):

```text
Diagrama ideal de superescalar de ancho 2 (T09_2025_apunte_superescalares.pdf, pág. PDF 40):
Ciclo:              1    2    3    4    5    6    7    8
alu inst 1 (A)     IF   ID   EX  MEM   WB
alu inst 2 (B)     IF   ID   EX  MEM   WB                   ; en ciclo 5 completan inst 1 y 2 (IPC=2)
alu inst 3 (A)          IF   ID   EX  MEM   WB
alu inst 4 (B)          IF   ID   EX  MEM   WB              ; en ciclo 6 completan inst 3 y 4 (IPC=2)
alu inst 5 (A)               IF   ID   EX  MEM   WB
alu inst 6 (B)               IF   ID   EX  MEM   WB         ; en ciclo 7 completan inst 5 y 6 (IPC=2)
alu inst 7 (A)                    IF   ID   EX  MEM   WB
alu inst 8 (B)                    IF   ID   EX  MEM   WB    ; en ciclo 8 completan inst 7 y 8 (IPC=2)
```

---

## 3. Taxonomía de dependencias y conflictos en superescalares

> **Siglas de esta sección**
> - **ID** (*Instruction Decode*): etapa de decodificación
> - **RAW** (*Read After Write*): dependencia verdadera o de flujo
> - **UF** (*Functional Unit*): unidad funcional
> - **WAR** (*Write After Read*): anti-dependencia (falsa dependencia)
> - **WAW** (*Write After Write*): dependencia de salida (falsa dependencia)
> - **WB** (*Write Back*): etapa de escritura de resultados

> **Fuente (apunte oficial, Clase 19 (2022), Clase 21 (2022) y Stallings):** Síntesis de `T09_2025_apunte_superescalares.pdf` (págs. PDF 19–20 y 50–51), `T09_2022_clase_19_rendimiento_y_pipeline.md` (`p017`–`p019`, `01:21:00–01:36:03`), `T09_2022_clase_21_superescalares.md` (`p019`–`p021`, `01:32:06–01:42:13`) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Sec. 14.1 y 14.2, págs. libro 526–533 / PDF 549–556).

En un procesador superescalar con emisión y/o finalización fuera de orden coexisten **cinco** categorías de limitaciones al paralelismo:

| Tipo de dependencia / conflicto | Causa raíz | ¿Es verdadera o falsa? | ¿En qué cauces aparece? | Cómo se maneja / resuelve |
|---|---|---|---|---|
| **RAW** (*Read After Write*, dependencia de flujo) | Una instrucción lee un registro que escribe una instrucción anterior | **Verdadera** (flujo real de datos) | Cauces en orden y fuera de orden | **Nunca se elimina:** se espera (*stall*) o se adelanta (*forwarding* / retención en ventana) |
| **WAR** (*Write After Read*, anti-dependencia) | Una instrucción posterior escribe un registro que una anterior aún no leyó | **Falsa** (reutilización de nombre) | Solo con **emisión fuera de orden** (y/o lectura tardía) | Esperar con lógica de control o **renombrado de registros** |
| **WAW** (*Write After Write*, dependencia de salida) | Dos instrucciones escriben en el mismo registro y la posterior termina antes | **Falsa** (reutilización de nombre) | **Finalización fuera de orden** (multiciclo o superescalar) | Detener en `ID`, **renombrado de registros** y/o **retiro en orden** |
| **Conflicto de recursos** (hazard estructural) | Dos instrucciones compiten en el mismo ciclo por caché, bus, puerto o **UF** | Hardware | Cauces simples y superescalares | Segmentar la **UF**, duplicar recursos o detener |
| **Dependencia de control / procedimental** | Saltos condicionales/incondicionales o instrucciones de largo variable | Flujo del programa | Cauces simples y superescalares | Predicción de saltos + **ejecución especulativa** |

> **Nota sobre terminología:** En el propio texto de Stallings (pág. libro 527 / PDF 550) aparece una errata tipográfica aislada llamando a la *flow dependency* como `WAR`; en la literatura estándar y en todo el curso de Arquitectura de Computadoras (FING, UdelaR), **dependencia verdadera = `RAW`**, **anti-dependencia = `WAR`** y **dependencia de salida = `WAW`**.

### 3.1 Anatomía del riesgo `WAR` al emitir fuera de orden

¿Por qué `WAR` **no** ocurre en el cauce clásico en orden de 5 etapas, pero sí aparece al introducir emisión fuera de orden?
- En un cauce clásico en orden, toda instrucción lee sus registros fuente en `ID` (ciclo 2 o 3) y escribe en `WB` mucho más tarde (ciclo 5 o posterior). Como ninguna instrucción posterior puede emitir ni escribir antes que la lectura de la anterior, es imposible que pise el operando fuente antes de ser leído (`2024_parcial_2_solucion.pdf`, pág. PDF 5).
- En cambio, con **emisión fuera de orden** mediante ventana de instrucciones, una instrucción anterior queda **retenida en la ventana** esperando un operando lento (`RAW`), mientras que una instrucción posterior independiente se emite antes, ejecuta y escribe en `WB` el registro que la primera aún no leyó:

```text
Ejemplo oficial de WAR en superescalar (T09_2025_apunte_superescalares.pdf, pág. PDF 50):
  I1: mul R2, R3, R4    ; larga (7 ciclos), escribe R2
  I2: add R3, R4, R2    ; lee R4, pero espera a R2 por RAW con I1 (retenida en I)
  I3: add R4, R6, R7    ; lista de inmediato: escribe R4 (WAR entre I2 e I3!)

Ciclo:   1    2    3    4    5    6    7    8    9   10   11   12   13   14   15
I1:     IF   ID    I   M1   M2   M3   M4   M5   M6   M7  MEM   WB    C
I2:          IF   ID   [espera R2 en ventana]         I   EX  MEM   WB    C
I3:               IF   ID    I   EX  MEM   WB   [espera ROB]                  C

Falla en ciclo 8 -> I3 escribe el nuevo R4 en WB antes de que I2 salga a ejecutar en ciclo 10!
Si I2 lee R4 al salir de la ventana en ciclo 10, toma un valor futuro que aún no debía existir.
```

> **Matiz aclarado en Clase 21 (2022) (`p020`, `01:37:09–01:42:13`):** el docente corrige en vivo su lectura del diagrama para precisar que el error ocurre cuando la instrucción retenida lee sus operandos desde el banco al ser despachada desde la ventana (`ciclo 10`), después de que la instrucción posterior ya sobrescribió ese registro en `WB` (`ciclo 8`). Como señala el nombre *Write After Read*, en la lógica secuencial del programa la escritura debía ocurrir *después* de la lectura, no antes.

---

## 4. Políticas de emisión y finalización, Ventana de Instrucciones y ROB

> **Siglas de esta sección**
> - **ID / I** (*Instruction Decode / Issue*): etapas de decodificación y de emisión/despacho
> - **ILP** (*Instruction Level Parallelism*): paralelismo a nivel de instrucción
> - **ROB** (*Reorder Buffer*): buffer (cola circular) de reordenamiento
> - **UF** (*Functional Unit*): unidad funcional
> - **WB** (*Write Back*): escritura en el banco de registros físico

> **Fuente (apunte oficial, Clase 21 (2022) y Stallings):** Síntesis de `T09_2025_apunte_superescalares.pdf` (págs. PDF 21–28 y 44–49), `T09_2022_clase_21_superescalares.md` (`p008`–`p011`, `00:35:48–00:56:25` y `p017`–`p019`, `01:22:03–01:37:09`), `T09_2024_apunte_superescalares.pdf` (págs. PDF 62–65, para contexto del descarte de Tomasulo) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Sec. 14.2, págs. libro 529–533 / PDF 552–556).

### 4.1 Las tres políticas de emisión y finalización

Stallings (Sec. 14.2, págs. libro 530–532 / PDF 553–555, Fig. 14.4) clasifica las políticas de planificación de un procesador superescalar según si el despacho (*issue*) y la finalización (*completion*) respetan el orden del programa:

| Política | Emisión (*Issue*) | Finalización (*Completion*) | Estructura clave requerida | Ventaja y limitación |
|---|---|---|---|---|
| **In-order issue / In-order completion** | En orden | En orden | Detección simple de conflictos | Muy simple, pero cualquier latencia multiciclo o conflicto frena toda emisión posterior |
| **In-order issue / Out-of-order completion** | En orden | Fuera de orden | Control de `WAW` + **ROB** para interrupciones | Aprovecha operaciones cortas tras una larga, pero un bloqueo en cabeza frena las siguientes |
| **Out-of-order issue / Out-of-order completion** | Fuera de orden | Fuera de orden (retiro en orden) | **Ventana de instrucciones** + **renombrado** + **ROB** | Máximo **ILP** dinámico; desacopla decodificación de ejecución |

```text
Comparación de las 3 políticas (ejemplo de 6 instrucciones en ancho 2, Stallings Fig. 14.4, pág. 531):
Supuestos: I1 tarda 2 ciclos; I3 e I4 compiten por la misma UF; I5 depende de I4 (RAW); I5 e I6 compiten por UF.

(a) In-order issue / in-order completion (8 ciclos desde Decode):
    Decode       Execute (ventanas de 2)           Write
    C1: I1, I2   C2: I1, I2   C3: I1               C4: I1, I2
    C2: I3, I4   C4: I3       C5: I4   C6: I5      C5: I3   C6: I4
    C3: I5, I6   C7: I6                            C7: I5   C8: I6

(b) In-order issue / out-of-order completion (7 ciclos):
    I2 completa antes que I1 -> I3 adelanta 1 ciclo -> libera antes el camino; I6 espera a I5.

(c) Out-of-order issue / out-of-order completion (6 ciclos):
    Se interpone Ventana de Instrucciones entre Decode y Execute.
    Como I5 espera por I4 (RAW) pero I6 no depende de nadie, I6 se emite ANTES que I5!
```

### 4.2 Las cuatro macro-etapas de un superescalar moderno

Más allá del detalle de cada unidad funcional, en `T09_2025_apunte_superescalares.pdf` (págs. PDF 44–45) y `Clase 21 (2022)` (`p017`, `01:22:03–01:26:59`) el flujo completo se resume en cuatro macro-etapas:

| Macro-etapa | Orden | Qué realiza en el procesador |
|---|---|---|
| **1. Fetch (+ Decode)** | **En orden** | Lee múltiples instrucciones desde memoria/caché **L1** siguiendo el flujo predicho y las decodifica hacia la ventana |
| **2. Issue / Dispatch** | **Fuera de orden** | Reserva una **UF** y despacha la instrucción desde la ventana en cuanto sus fuentes están listas y no hay hazard estructural |
| **3. Execute (+ WB físico)** | **Fuera de orden** | Ejecuta en la **UF** correspondiente y escribe el resultado provisional en el **banco de registros físico** |
| **4. Commit (Retiro)** | **En orden** | Hace definitivos los efectos visibles: actualiza el **banco de registros de la arquitectura** y realiza escrituras en memoria |

### 4.3 Ventana de instrucciones (*Instruction Window* / *Issue Queue*)

Sin ventana de instrucciones (emisión en orden), una instrucción independiente queda bloqueada detrás de otra que espera un operando lento:

```text
Motivación sin ventana (emisión en orden, 20 ciclos; T09_2025_apunte_superescalares.pdf, pág. PDF 46):
  mul R2, R3, R4    ; larga (7 ciclos)
  add R4, R2, R6    ; necesita R2 (RAW con mul)
  mul R5, R7, R8    ; INDEPENDIENTE, pero bloqueada por emisión en orden

Ciclo:  1   2   3   4   5   6   7   8   9  10  11  12  13  14  15  16  17  18  19  20
mul 1  IF  ID  M1  M2  M3  M4  M5  M6  M7 MEM  WB   C
add 2      IF  ID [ID][ID][ID][ID][ID][ID] EX MEM  WB   C
mul 3          IF [IF][IF][IF][IF] ID [IF][IF] ID  M1  M2  M3  M4  M5  M6  M7 MEM  WB   C
```

Al agregar la **ventana de instrucciones** y una etapa dedicada **Issue (`I`)**, las instrucciones decodificadas entran en orden a la cola de despacho y salen **fuera de orden** cuando cumplen **dos condiciones**:
1. Todos sus registros origen están disponibles (sin dependencias bloqueantes).
2. La **UF** requerida está disponible (o segmentada) sin provocar un hazard estructural.

```text
Con Ventana de Instrucciones (emisión fuera de orden, 15 ciclos — ahorra 5 ciclos, pág. PDF 49):
Ciclo:  1   2   3   4   5   6   7   8   9  10  11  12  13  14  15
mul 1  IF  ID   I  M1  M2  M3  M4  M5  M6  M7 MEM  WB   C
add 2      IF  ID  [espera R2 en ventana]   I  EX MEM  WB   C
mul 3          IF  ID   I  M1  M2  M3  M4  M5  M6  M7 MEM  WB   C
```

> **Tamaño de la ventana:** cuanto mayor es la ventana de instrucciones, más lejos hacia adelante (*lookahead*) puede buscar el procesador instrucciones independientes para mantener ocupadas las **UF** y aprovechar mayor **ILP** (`2024_taller_preparacion_parcial_2.pdf`, Preg. 7; Stallings Fig. 14.5, pág. libro 535 / PDF 558).

### 4.4 Interrupciones precisas, etapa `Commit` y `ROB` (*Reorder Buffer*)

Si las instrucciones finalizan fuera de orden y escriben directo al estado visible del programa, una interrupción externa deja el sistema en estado inconsistente:

```text
Problema de interrupción imprecisa (T09_2025_apunte_superescalares.pdf, págs. PDF 21–22):
Ciclo:            1    2    3    4    5    6    7    8    9   10   11   12   13 ...
div.d F0,F2,F4   IF   ID  DIV  DIV  DIV  DIV  DIV  DIV  DIV  DIV  DIV  DIV  ... (24 ciclos)
add.d F10,F10,F8      IF   ID   A1   A2   A3   A4  MEM   WB
sub.d F12,F12,F14          IF   ID   A1   A2   A3   A4  MEM   WB
                                                                             ^
  Si llega una interrupción en ciclo 13:
  - div.d NO terminó (F0 viejo), pero add.d y sub.d YA modificaron F10 y F12!
  - Al volver de la interrupción no hay un punto limpio "todas las anteriores listas, ninguna posterior".
```

Para lograr **interrupciones precisas**, el procesador introduce tres piezas coordinadas:
1. **Separación de bancos de registros:** el **banco físico** recibe resultados provisionales en `WB` (disponibles para adelantamiento), mientras que el **banco de la arquitectura** conserva únicamente el estado definitivo confirmado en orden.
2. **Etapa `Commit`:** última etapa del cauce; una instrucción recién se considera terminada cuando llega a `Commit`, y el `Commit` es **estrictamente en orden de programa**.
3. **Buffer de Reordenamiento (`ROB`):** cola circular donde toda instrucción se encola al emitirse como `pendiente`, se marca `finalizada` al llegar a `WB`, y solo hace `commit` (desencolándose y actualizando el banco de la arquitectura) cuando llega a ser la **más antigua** de la cola y ya está marcada `finalizada`.

```mermaid
flowchart LR
    EX["Unidades Funcionales y MEM"] --> MUX["MUX de escritura"]
    MUX --> PRF["Banco de Registros Fisico (provisional, WB)"]
    MUX --> ROB["Reorder Buffer ROB (cola circular en orden)"]
    ROB -->|"Solo si la mas antigua esta finalizada"| CM["Etapa Commit (estrictamente en orden)"]
    CM --> ARF["Banco de Registros de la Arquitectura (estado seguro)"]
    CM --> MEMW["Escrituras definitivas en Memoria"]
    ARF -.->|"Restaura estado ante interrupcion o salto errado"| PRF
```

> **Fuente del esquema:** `T09_2025_apunte_superescalares.pdf` (págs. PDF 24–28), `T09_2022_clase_21_superescalares.md` (`p008`–`p011`, `00:35:48–00:56:25`) y `2026_guia_p2_06_superescalares.pdf` (pág. PDF 2).

```text
Traza de la cola circular del ROB para div.d (1.ª), add.d (2.ª), sub.d (3.ª):
Fin de ciclo | Entrada 1 (div) | Entrada 2 (add) | Entrada 3 (sub) | Acción de Commit
-------------+-----------------+-----------------+-----------------+--------------------------
t            | pendiente       | pendiente       | pendiente       | Ninguno (cabeza pendiente)
t + 2        | pendiente       | finalizada      | finalizada      | Ninguno (esperan a div)
t + 20       | finalizada      | finalizada      | finalizada      | Commit de div (sale de ROB)
t + 21       | [vacía]         | finalizada      | finalizada      | Commit de add (luego sub)
```

- Si llega una interrupción en `t + 2`, `div`, `add` y `sub` se descartan sin dañar el banco de la arquitectura; al volver de la rutina de servicio se reanuda exactamente en `div`.

### 4.5 Nota de alcance: planificación centralizada frente al algoritmo de Tomasulo

> **Aviso de examen (Foro de EVA y `T09_2025_apunte_superescalares.pdf`):** El **algoritmo de Tomasulo** (basado en *Reservation Stations* distribuidas y *Common Data Bus* de difusión, usado originalmente en la IBM 360/91 de 1967) figuraba en las últimas cuatro diapositivas de `T09_2024_apunte_superescalares.pdf` (págs. PDF 62–65) y se menciona brevemente al final de `Clase 21 (2022)` (`01:57:20–02:01:30`). **No forma parte del temario evaluado** en el Segundo Parcial: en el curso vigente la planificación dinámica se estudia mediante el modelo unificado de **ventana de instrucciones + tabla de renombrado + `ROB`**.

---

## 5. Renombrado de registros (*Register Renaming*)

> **Siglas de esta sección**
> - **I** (*Issue*): etapa de emisión desde la ventana de instrucciones
> - **P10, P11, P12...**: identificadores de registros del banco físico (invisibles al programador)
> - **R2, R3, R4...**: identificadores de registros de la arquitectura (visibles al programador)
> - **RAW / WAR / WAW**: dependencias verdadera, anti-dependencia y de salida
> - **ROB** (*Reorder Buffer*): buffer de reordenamiento

> **Fuente (apunte oficial, Clase 21 (2022), Parcial 2024 y Stallings):** Síntesis de `T09_2025_apunte_superescalares.pdf` (págs. PDF 51–56), `T09_2022_clase_21_superescalares.md` (`p020`–`p023`, `01:37:09–01:52:18`), `2024_parcial_2_solucion.pdf` (Preg. 4, pág. PDF 5) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Sec. 14.2, págs. libro 533–534 / PDF 556–557).

Tanto **WAR** como **WAW** son **dependencias falsas** (*storage conflicts*): no nacen de un flujo real de datos, sino de que el programador o el compilador reutilizan un mismo nombre de registro arquitectónico cuando la arquitectura ofrece pocos registros visibles. Si la tercera instrucción de la Sección 3.1 hubiera escrito en `R11` en lugar de `R4`, el peligro desaparecería.

El **renombrado de registros** (*register renaming*) logra exactamente ese efecto **de forma dinámica en hardware**, sin requerir recompilación ni cambiar el repertorio de instrucciones.

### 5.1 Estructuras de hardware y algoritmo paso a paso

1. **Banco de registros físico mayor que el arquitectónico:** además de un registro físico por cada registro visible de la arquitectura (por ejemplo, 32 en MIPS), existen registros físicos adicionales invisibles al programador (`P10, P11, P12...`).
2. **Tabla de renombrado (*Rename Table*):** indica qué registro físico contiene hoy el valor más reciente de cada registro arquitectónico (y un bit que indica si está mapeado/en uso).
3. **Vector de bits de físicos libres:** indica qué registros físicos están disponibles para asignar como nuevos destinos.

```mermaid
flowchart TD
    INST["Instruccion entrante desde Decode hacia Ventana"] --> SRC["1. Traduce operandos fuente usando la Rename Table actual"]
    INST --> FREE["2. Toma un registro fisico libre del vector de bits"]
    FREE --> UPD["3. Asigna ese fisico como destino y actualiza la Rename Table"]
    SRC --> WIN["4. La instruccion renombrada entra a la Ventana de Instrucciones"]
    UPD --> WIN
    WIN -->|"Al hacer Commit en orden"| REL["5. El valor pasa al estado arquitectonico y se libera el fisico previo"]
```

> **Fuente del flujo:** `T09_2025_apunte_superescalares.pdf` (págs. PDF 53–56) y `T09_2022_clase_21_superescalares.md` (`p021`–`p022`, `01:42:14–01:52:18`).

### 5.2 Trazado completo paso a paso (ejemplo oficial)

Partimos del ejemplo con riesgo `WAR` de la Sección 3.1, suponiendo mapeo inicial `R2 -> P2, R3 -> P3, R4 -> P4, R6 -> P6, R7 -> P7` y registros físicos libres `{P10, P11, P12}`:

```text
Paso a paso (T09_2025_apunte_superescalares.pdf, págs. 50–56; 2026_guia_p2_06_superescalares.pdf, pág. 5):

Paso | Instrucción original | Instrucción renombrada  | Mapa R2 | Mapa R3 | Mapa R4 | Efecto clave
-----+----------------------+-------------------------+---------+---------+---------+-------------------------------
 0   | (estado inicial)     | —                       |   P2    |   P3    |   P4    | cada registro en su físico
 1   | mul R2, R3, R4       | mul P10, P3, P4         |  *P10*  |   P3    |   P4    | lee P3, P4; destino R2 -> P10
 2   | add R3, R4, R2       | add P11, P4, P10        |   P10   |  *P11*  |   P4    | lee P4 y P10 (RAW respetado!)
 3   | add R4, R6, R7       | add P12, P6, P7         |   P10   |   P11   |  *P12*  | destino R4 -> P12 (NO pisa P4)
```

**Qué demuestra esta tabla:**
- **El `WAR` desaparece:** la tercera instrucción (`add P12, P6, P7`) puede ejecutarse y escribir `P12` en el ciclo 8 sin alterar `P4`, que es el registro físico del cual leerá la segunda instrucción (`add P11, P4, P10`) al despacharse en el ciclo 10.
- **El `WAW` desaparece:** si dos instrucciones en vuelo escriben al mismo registro arquitectónico, cada una recibe un registro físico distinto, por lo que nunca se sobreescriben entre sí; el orden final visible lo reconstruye la tabla de renombrado y el `commit` en orden.
- **El `RAW` NO se elimina:** la segunda instrucción traduce su fuente `R2` al físico `P10` producido por la primera. La dependencia verdadera de datos se respeta esperando hasta que `P10` esté calculado.

---

## 6. Ejecución especulativa y comparación con VLIW / IA-64

> **Siglas de esta sección**
> - **EPIC** (*Explicitly Parallel Instruction Computing*): computación de instrucciones explícitamente paralelas (tecnología base de IA-64)
> - **IA-64** (*Intel Architecture 64-bit*): arquitectura de 64 bits de Intel/HP (procesadores Itanium)
> - **ILP** (*Instruction Level Parallelism*): paralelismo a nivel de instrucción
> - **ROB** (*Reorder Buffer*): buffer de reordenamiento
> - **VLIW** (*Very Long Instruction Word*): palabra de instrucción muy larga
> - **WB** (*Write Back*): escritura en el banco de registros físico

> **Fuente (apunte oficial, Clase 21 (2022) y Stallings):** Síntesis de `T09_2025_apunte_superescalares.pdf` (págs. PDF 57–61), `T09_2022_clase_21_superescalares.md` (`p023`–`p024`, `01:52:18–02:01:30`) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Cap. 21, págs. libro 21-2 a 21-9 / PDF 814–821).

### 6.1 Ejecución especulativa ante saltos condicionales

Con emisión fuera de orden, cuando aparece un salto condicional dependiente de una operación larga, el procesador no detiene la búsqueda esperando resolver el salto: **predice** el camino (mediante predictores como la *Branch History Table*) y sigue trayendo y ejecutando instrucciones posteriores de forma **especulativa**.

```text
Código oficial de ejecución especulativa (T09_2025_apunte_superescalares.pdf, págs. PDF 57–58):
  mul  R3, R5, R6        ; tarda 7 ciclos -> beqz depende de R3 (RAW)
  beqz R3, destino       ; salta a "destino" si R3 == 0 (se resuelve tarde)
  addu R2, R4, R5        ; especulativa 1 (se predice salto NO tomado)
  addu R3, R6, R8        ; especulativa 2
  addu R5, R8, R8        ; especulativa 3
  addu R8, R4, R2        ; especulativa 4
destino:
  subu R2, R4, R5

Ciclo:   1   2   3   4   5   6   7   8   9  10  11  12  13
mul      IF  ID   I  M1  M2  M3  M4  M5  M6  M7 MEM  WB
beqz         IF  ID  [espera R3]              I  EX MEM  WB  <- recién en ciclo 11 sabe si salta!
addu 1           IF  ID   I  EX MEM  WB                      <- ya escribió banco físico en ciclo 8!
addu 2               IF  ID   I  EX MEM  WB                  <- ya escribió banco físico en ciclo 9!
addu 3                   IF  ID   I  EX MEM  WB              <- ya escribió banco físico en ciclo 10!
addu 4                       IF  ID   I  EX MEM  WB          <- ya escribió banco físico en ciclo 11!
subu (si saltó)                                      IF  ID
```

Las reglas de seguridad que impone el hardware (`T09_2025_apunte_superescalares.pdf`, págs. PDF 59–61; `T09_2026_diapo_practico_12_pipeline_superescalares.pdf`, pág. PDF 10) son:
1. **Marcado:** al entrar un salto condicional a la ventana de instrucciones, todas las instrucciones posteriores se marcan con un **bit especulativo** (`especulativa = 1`), tanto en la ventana como en el **ROB**.
2. **Retención en el ROB:** una instrucción especulativa **puede ejecutar y escribir en el banco de registros físico** durante `WB`, pero **nunca puede hacer `commit`** ni escribir al banco de la arquitectura ni a memoria mientras el salto anterior siga pendiente en el **ROB**.
3. **Resolución del salto:**
   - *Predicción acertada:* se limpia el bit especulativo (`especulativa = 0`) y las instrucciones continúan hacia `commit` normalmente.
   - *Predicción errónea:* las instrucciones del camino equivocado se anulan en el **ROB** y la ventana, se descarta su mapeo en la tabla de renombrado y los registros afectados en el banco físico se **restauran desde el banco de la arquitectura**.

```mermaid
stateDiagram-v2
    [*] --> MarcadaEspeculativa: "Entra tras salto condicional pendiente"
    MarcadaEspeculativa --> EjecutadaEnFisico: "Despacha y escribe banco fisico en WB"
    EjecutadaEnFisico --> EsperandoEnROB: "Bloqueada para Commit hasta resolver salto"
    EsperandoEnROB --> Confirmada: "Prediccion correcta -> bit especulativo = 0"
    Confirmada --> CommitEnOrden: "Cabeza del ROB -> actualiza banco arquitectura"
    EsperandoEnROB --> Descartada: "Prediccion fallida -> anula ROB y restaura desde arquitectura"
    CommitEnOrden --> [*]
    Descartada --> [*]
```

> **Fuente del diagrama:** `T09_2025_apunte_superescalares.pdf` (págs. PDF 59–61) y `T09_2022_clase_21_superescalares.md` (`p023`–`p024`, `01:52:18–02:01:30`).

### 6.2 Comparación con el enfoque VLIW / IA-64 (EPIC)

El enfoque superescalar fuera de orden paga un enorme costo en silicio, energía y complejidad ("muro de complejidad": ventana grande, renombrado dinámico, **ROB**, predicción agresiva) porque descubre el **ILP** en tiempo de ejecución en pocos nanosegundos. Una filosofía alternativa consiste en trasladar esa responsabilidad al **compilador**, como se introdujo en `Clase 21 (2022)` (`00:56:25–01:01:46` y `01:32:06–01:37:09`) al contrastar técnicas estáticas frente a dinámicas, y se formaliza en `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Cap. 21, págs. libro 21-2 a 21-9 / PDF 814–821) con **VLIW** e **IA-64** (**EPIC**):

| Dimensión arquitectónica | **Superescalar fuera de orden** | **VLIW / IA-64 (EPIC)** |
|---|---|---|
| **Quién detecta el ILP y reordena** | El **hardware** dinámicamente en ejecución | El **compilador** estáticamente en compilación |
| **Formato de instrucción** | Instrucciones escalares independientes (estilo **RISC** o micro-ops) | Palabras muy largas o *bundles* (en IA-64: 128 bits = 3 sílabas de 41 bits + *template* de 5 bits con paradas `;;`) |
| **Dependencias y registros** | Pocos registros visibles + **renombrado dinámico** a un banco físico mayor | Gran banco explícito (en IA-64: 128 enteros, 128 FP, 64 predicados) sin renombrado dinámico |
| **Manejo de saltos** | Predicción de saltos + **ejecución especulativa de 1 camino** + `ROB` | **Predicación** (ejecuta ambos caminos del `if-then-else` y confirma solo si el predicado vale 1) y carga especulativa |
| **Complejidad hardware vs compatibilidad** | Hardware muy complejo, pero mantiene compatibilidad binaria entre generaciones | Hardware más simple, pero depende fuertemente del compilador y exige recompilar ante cambios de microarquitectura |

> **Fuente comparativa:** `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Tabla 21.1 y Sec. 21.1–21.3, págs. libro 21-3 a 21-9 / PDF 815–821), `T09_2025_apunte_superescalares.pdf` (págs. PDF 31–34) y `T09_2022_clase_21_superescalares.md` (`p012` y `p019`, `00:56:25–01:01:46` y `01:32:06–01:37:09`).

---

## 7. Problemas de escalabilidad del hardware: Fetch y Forwarding

> **Siglas de esta sección**
> - **ALU** (*Arithmetic Logic Unit*): unidad aritmético-lógica
> - **CPU** (*Central Processing Unit*): unidad central de proceso
> - **EX / MEM / WB**: etapas de ejecución, acceso a memoria y escritura
> - **L1** (*Level 1 Cache*): memoria caché de nivel 1
> - **MIPS** (*Microprocessor without Interlocked Pipeline Stages*): procesador RISC de referencia

> **Fuente (apunte oficial y Clase 21 (2022)):** Síntesis de `T09_2025_apunte_superescalares.pdf` (págs. PDF 38–43) y `T09_2022_clase_21_superescalares.md` (`p014`–`p017`, `01:06:47–01:22:03`).

Aumentar indefinidamente el ancho $N$ de un superescalar o la profundidad de su cauce encuentra rendimientos decrecientes debido a dos cuellos de botella físicos:

1. **Complejidad de la etapa `Fetch`:**
   - Leer $N$ instrucciones por ciclo exige buses más anchos desde la caché **L1** de instrucciones.
   - Si las instrucciones requeridas cruzan la frontera entre dos líneas de caché diferentes (por ejemplo, una instrucción en el último hueco de una línea de 16 bytes y la siguiente en otra línea), o si la primera instrucción del grupo es un salto tomado, parte de la búsqueda se desperdicia.
   - Por ello, el hardware lee bloques fijos alineados (por ejemplo, de a 4 instrucciones) y selecciona solo las válidas, apoyándose en predicción de saltos.
2. **Explosión de la red de *Forwarding* y del control:**
   - En un **MIPS** simple de 5 etapas basta un multiplexor de 4 entradas hacia la **ALU** (`EX/MEM` y `MEM/WB`).
   - En un procesador superescalar profundo (como un Intel Pentium 4 con más de 40 etapas y múltiples tuberías en paralelo), las rutas posibles de adelantamiento crecen con el número de etapas y el ancho $N$, volviéndose inviables de cablear en su totalidad.
   - **Soluciones prácticas:**
     - Implementar únicamente las conexiones de *forwarding* más frecuentes según *benchmarks* reales.
     - Dedicar una etapa entera (`Issue Stage`) a generar señales de control y actualizar tablas.
     - Utilizar lógica distribuida en los sistemas que así lo implementan.

---

## 8. Práctica integrada: Parcial 2024, Taller (2024), Práctico 12 (2025) y Clase 21 (2022)

> **Siglas de esta sección**
> - **BHT** (*Branch History Table*): tabla de historia de saltos
> - **ILP** (*Instruction Level Parallelism*): paralelismo a nivel de instrucción
> - **IPC** (*Instructions Per Cycle*): instrucciones por ciclo
> - **MIPS** (*Microprocessor without Interlocked Pipeline Stages*): arquitectura RISC de 5 etapas
> - **MLP** (*Machine Level Parallelism*): paralelismo a nivel de máquina
> - **ROB** (*Reorder Buffer*): buffer de reordenamiento
> - **UF** (*Functional Unit*): unidad funcional
> - **WAR / WAW / RAW**: anti-dependencia, dependencia de salida y dependencia verdadera

### 8.1 *Segundo Parcial 2024 · Pregunta 4* — Hazard `WAR` y *Register Renaming*

> **Fuente:** `2024_parcial_2_solucion.pdf` (pág. PDF 1 y pág. PDF 5) y `2026_guia_p2_06_superescalares.pdf` (pág. PDF 5).

**Consigna:**
- **a)** Presente un ejemplo en MIPS de hazard `WAR`. Justifique.
- **b)** Explique la técnica de *register renaming* y por qué soluciona este tipo de hazards.

**Resolución oficial comentada:**

```asm
add r1, r2, r3       ; I1: lee r2 y r3, escribe r1 (si r3 espera por RAW, I1 queda en ventana)
add r2, r4, r5       ; I2: escribe r2 (WAR con I1 porque r2 es operando fuente de I1)
```

- **a) Justificación:** existe un hazard `WAR` si `I2` se emite fuera de orden y escribe `r2` antes de que `I1` haya podido leer el valor original de `r2` (por ejemplo, porque `I1` quedó detenida en la ventana de instrucciones esperando que se calcule `r3`). En un cauce clásico en orden de 5 etapas este hazard no ocurre porque `I1` lee `r2` en `ID` antes de que `I2` pueda alcanzar `WB`.
- **b) Renombrado de registros:** el procesador dispone de un **banco de registros físico** (invisible al programador y más grande que el arquitectónico) junto con una tabla de renombrado y un vector de bits libres. Al ingresar a la ventana de instrucciones, cada registro destino se mapea a un registro físico libre.

```text
Trazado sobre el ejemplo de Parcial 2024 (suponiendo inicialmente r1->P1, r2->P2, ..., libre P20, P21):
  I1: add r1, r2, r3  ->  add P20, P2, P3   ; r1 pasa a P20; I1 leerá r2 desde P2
  I2: add r2, r4, r5  ->  add P21, P4, P5   ; r2 pasa a P21; aunque I2 termine antes, escribe P21!
  Resultado: I1 sigue leyendo P2 intacto y el hazard WAR desaparece por completo.
```

---

### 8.2 *Segundo Parcial 2024 · Pregunta 2* — Predicción de saltos (puente con especulación)

> **Fuente:** `2024_parcial_2_solucion.pdf` (pág. PDF 1 y págs. PDF 4–5).

**Consigna:**
- **a)** Explique en qué consiste la técnica de predicción de saltos e indique qué tipo de hazard mitiga.
- **b)** Describa una de las técnicas: i) basada en la condición del salto, ii) conmutar *taken/not taken*, iii) *Branch History Table* (`BHT`).

**Resolución oficial sintetizada:**
- **a)** Consiste en predecir, según un criterio o algoritmo, si un salto condicional se tomará o no antes de resolver su condición, permitiendo continuar el `fetch` (y, en superescalares, la ejecución especulativa) por el camino más probable sin vaciar el cauce si la predicción acierta. Mitiga los **hazards de control** causados por saltos u otras modificaciones de `PC`/`IP`.
- **b)**
  - **Basada en la condición:** aprovecha que ciertos códigos de operación o saltos hacia atrás tienden estadísticamente a tomarse más que otros.
  - **Conmutar *taken / not taken*:** máquina de estados que recuerda la historia reciente y exige fallar **dos veces seguidas** para cambiar de predicción; es útil en bucles, pero sufre interferencia si distintos saltos comparten el único estado.
  - **Branch History Table (`BHT`):** perfecciona la anterior guardando en una tabla entradas independientes para saltos recientemente evaluados, evitando que un salto interfiera sobre la predicción de otro.

---

### 8.3 *Taller de preparación del 2.º parcial (2024) · Preguntas 4 a 7*

> **Fuente:** `2024_taller_preparacion_parcial_2.pdf` (pág. PDF 1) y `2026_guia_p2_06_superescalares.pdf` (págs. PDF 5–6).

| Pregunta del Taller (2024) | Respuesta completa lista para parcial |
|---|---|
| **Preg. 4:** ¿Qué es una dependencia `WAW` y en qué tipo de procesadores aparece? | Ocurre cuando dos instrucciones escriben en el mismo registro destino y la instrucción anterior (más lenta) finaliza después que la posterior, sobrescribiendo el valor más reciente con un resultado viejo. Aparece en procesadores que permiten **finalización fuera de orden**: cauces con operaciones multiciclo de distinta latencia y superescalares fuera de orden. Se evita deteniendo en decodificación, o bien mediante **renombrado de registros** y **`commit` en orden**. |
| **Preg. 5:** Explique `ILP`, `MLP` y cómo se relacionan. | **ILP** (*Instruction Level Parallelism*) es una propiedad del **programa** que mide cuánto puede paralelizarse según sus dependencias de datos y control. **MLP** (*Machine Level Parallelism*) es una propiedad de la **CPU** que mide cuántas instrucciones puede ejecutar en paralelo (ancho, **UF**, ventana). El rendimiento efectivo (`IPC`) está limitado por el menor de ambos: `IPC <= min(ILP, MLP)`. |
| **Preg. 6:** Describa la etapa `commit` en superescalares. ¿Cuál es su utilidad? | Es la última etapa del cauce, ejecutada **en orden de programa** desde el **ROB**: recién aquí los resultados finalizados modifican el banco de registros de la arquitectura y la memoria. Sirve para garantizar **interrupciones precisas** y para impedir que instrucciones **especulativas** de una predicción fallida alteren el estado arquitectónico. |
| **Preg. 7:** Describa la Ventana de Instrucciones. ¿Cómo ayuda a explotar el `ILP`? | Es la estructura donde ingresan en orden las instrucciones decodificadas y esperan hasta tener todos sus operandos origen disponibles y una **UF** libre. Permite emitir instrucciones **fuera de orden**, adelantando instrucciones posteriores independientes cuando las anteriores están bloqueadas. Cuanto mayor es la ventana, más **ILP** puede descubrir y explotar el hardware. |

---

### 8.4 *Práctico 12 (2025) y Diapositivas Práctico 12 (2026)* — Ítems de Superescalares `(a)`–`(f)`

> **Fuente:** `T09_2025_practico_12_pipeline_superescalares.pdf` (pág. PDF 1) y `T09_2026_diapo_practico_12_pipeline_superescalares.pdf` (págs. PDF 6–10).

- **(a) Alternativas al agregar operaciones multiciclo al MIPS y problemas al separar `UF`:**
  1. Alargar el ciclo de reloj al tiempo de la operación más lenta (penaliza a todas las instrucciones rápidas).
  2. Separar unidades funcionales con distintas latencias (1 ciclo entera, 7 multiplicador, 4 sumador FP, 24 divisor). Problemas nuevos: finalización fuera de orden, colisiones simultáneas en `MEM`/`WB` (hazard estructural), bloqueo en unidades sin segmentar (divisor), aparición de `WAW` y complejidad de interrupciones precisas.
- **(b) Dependencia `WAW` y procesadores donde aparece:** ver Taller Preg. 4 (Sección 8.3) y diagrama `mul.d F2` / `add.d F2` (Sección 1.2).
- **(c) `ILP`, `MLP` y relación:** ver Taller Preg. 5 (Sección 8.3) y Sección 2.2 (manteniendo el nombre *paralelismo a nivel de máquina* de `T09_2026_diapo_practico_12_pipeline_superescalares.pdf` pág. PDF 7).
- **(d) Etapa `commit`:** ver Taller Preg. 6 (Sección 8.3) y Sección 4.4.
- **(e) Ventana de Instrucciones:** ver Taller Preg. 7 (Sección 8.3) y Sección 4.3.
- **(f) Dependencia `WAR` y *register renaming*:** ver Parcial 2024 Preg. 4 (Sección 8.1) y Sección 5.

---

### 8.5 *Ejemplos integradores explicados en Clase 21 (2022)*

> **Fuente:** `T09_2022_clase_21_superescalares.md` (`p019`, `01:32:06–01:37:09`).

Además de los diagramas de las diapositivas oficiales, en `Clase 21 (2022)` (`p019`, `01:32:06–01:37:09`) un estudiante pregunta qué ocurre si la tercera instrucción del ejemplo de la ventana de instrucciones es una suma corta e independiente (`add R1, R9, R10`) en lugar de una segunda multiplicación larga. La traza construida en clase muestra al mismo tiempo la función de la **ventana de instrucciones** y la del **ROB**:

```text
Variante en vivo de Clase 21 (2022) (p019, 01:32:06–01:37:09):
  I1: mul R2, R3, R4    ; larga (7 ciclos en M1..M7)
  I2: add R4, R2, R6    ; depende de R2 (RAW con I1) -> espera en ventana (etapa I)
  I3: add R1, R9, R10   ; corta (1 ciclo) e independiente -> se emite ANTES pero espera en ROB!

Ciclo:  1   2   3   4   5   6   7   8   9  10  11  12  13  14
I1:    IF  ID   I  M1  M2  M3  M4  M5  M6  M7 MEM  WB   C
I2:        IF  ID  [retenida en ventana (I)]    I  EX MEM  WB   C
I3:            IF  ID   I  EX MEM  WB  [espera ROB]             C (tras I2!)
```

- **Lección clave de este ejemplo:** `I3` logra adelantarse a `I2` gracias a la **ventana de instrucciones** (emisión fuera de orden) y termina su `WB` físico en el ciclo 8; sin embargo, no puede hacer `commit` en el ciclo 9 porque `I1` e `I2` son anteriores en el programa y todavía están pendientes en el **ROB**. Recién hace `commit` en orden después de `I2`.

---

## 9. Errores frecuentes y autoevaluación para el parcial

> **Siglas de esta sección**
> - **ILP** (*Instruction Level Parallelism*): paralelismo a nivel de instrucción
> - **IPC** (*Instructions Per Cycle*): instrucciones por ciclo
> - **MLP** (*Machine Level Parallelism*): paralelismo a nivel de máquina
> - **RAW / WAR / WAW**: dependencias verdadera, anti-dependencia y de salida
> - **ROB** (*Reorder Buffer*): buffer de reordenamiento

> **Fuente:** Consolidado de `2026_guia_p2_06_superescalares.pdf` (pág. PDF 6) y observaciones docentes en `T09_2022_clase_21_superescalares.md` (`p024`, `01:57:20–02:01:30`).

| Error frecuente | Por qué es incorrecto | Cómo formularlo bien |
|---|---|---|
| *"El register renaming elimina los hazards RAW"* | Un `RAW` refleja un flujo real de datos entre productor y consumidor | El renombrado elimina solo **WAR** y **WAW**; el **RAW** se respeta esperando o con adelantamiento |
| *"En un superescalar el commit es fuera de orden"* | Destruiría las interrupciones precisas y la especulación segura | Fetch y **commit** son siempre **en orden**; emisión y ejecución pueden ser **fuera de orden** |
| *"El hazard WAR aparece en el pipeline MIPS clásico de 5 etapas"* | En 5 etapas en orden se lee en `ID` mucho antes de que cualquier posterior llegue a `WB` | `WAR` exige **emisión fuera de orden** (o lectura posterior al inicio de otra instrucción más nueva) |
| *"Una instrucción especulativa no escribe nada hasta saber el salto"* | Sí ejecuta y produce resultado para alimentar dependientes | Escribe en el **banco físico** en `WB`, pero espera en el **ROB** sin tocar el banco de la arquitectura |
| *"ILP y MLP significan lo mismo"* | Confunde propiedad del software con capacidad del hardware | **ILP** es del programa; **MLP** es de la CPU; `IPC <= min(ILP, MLP)` |
| *"Hay que memorizar Reservation Stations y Common Data Bus de Tomasulo"* | Fue quitado del apunte 2025 y excluido explícitamente en EVA | El parcial evalúa ventana, **ROB**, `commit`, **ILP/MLP**, `RAW/WAR/WAW` y *register renaming* |

### Lista de autoevaluación rápida

- [ ] Explico las dos opciones ante operaciones multiciclo y por qué separar unidades funcionales genera `WAW` y colisiones en `MEM`/`WB`.
- [ ] Distingo **superpipeline** de **superescalar**, y defino con precisión **ILP**, **MLP** (*paralelismo a nivel de máquina*) e **IPC**.
- [ ] Listo los 5 recursos mínimos de un superescalar de ancho 2 y sus problemas en `fetch` y `forwarding`.
- [ ] Escribo un ejemplo en ensamblador de **RAW**, **WAR** y **WAW**, indicando en qué tipo de cauces aparece cada uno.
- [ ] Explico qué son las interrupciones precisas y cómo las garantizan el **ROB**, la etapa `commit` y la separación entre banco físico y banco de la arquitectura.
- [ ] Trazo paso a paso el **renombrado de registros** sobre 2 o 3 instrucciones usando la tabla de renombrado.
- [ ] Explico cómo protege el **ROB** la **ejecución especulativa** y en qué se diferencia un superescalar de **VLIW / IA-64**.
---

## 10. Profundización bibliográfica (Morris Mano, Stallings y CS:APP)

> **Siglas de esta sección**
- **ILP** (*Instruction-Level Parallelism*): paralelismo a nivel de instrucción
- **SIMD / MIMD**: única/múltiple instrucción sobre múltiples datos (taxonomía de Flynn)

> **Fuente (bibliografía complementaria):** Morris Mano (3.ª ed., Cap. 9, sec. 9-1 y 9-6, págs. 304, 326–328), William Stallings (8.ª ed., Cap. 14, pág. 522) y CS:APP (3.ª ed., Cap. 5, sec. 5.7–5.11, págs. 553–589).

| Concepto | Aporte de Morris Mano (3.ª ed.) y libros | Alcance en la asignatura |
|---|---|---|
| **Entrelazado de memoria (*memory interleaving*)** | Explica cómo dividir la memoria en `2^k` módulos independientes (ej. direcciones pares e impares usando los bits menos significativos) permite atender accesos simultáneos de pipelines y procesadores vectoriales (*Mano sec. 9-6, pág. 327*). | Explica el soporte de memoria necesario para alimentar múltiples unidades funcionales en paralelo. |
| **Emisión múltiple vs. supercomputadoras** | Diferencia el paralelismo de instrucciones dentro de una CPU (*superscalar*) de arquitecturas vectoriales y `SIMD`/`MIMD` (*Mano sec. 9-1 y 9-6, págs. 304, 327–328*). | Se complementa con `Stallings Cap. 14` (ventana de instrucciones y `ROB`) y `CS:APP sec. 5.7` (unidades funcionales). |
| **Límite de evaluación** | Aunque algunos textos cubren planificación dinámica avanzada con *scoreboard* o algoritmo de **Tomasulo**, en este curso **Tomasulo no se evalúa** (confirmado en foro EVA). | Priorizar dependencias `RAW/WAR/WAW`, renombrado de registros, emisión en/fuera de orden y `ROB` (`Clase 21 (2022)`). |

| **Apoyo extra: H&P 6.ª ed. (fuera de bibliografía básica)** | Desarrolla `ILP`, predictores de 2 bits/correlacionados (sec. 3.3, págs. 182–191), especulación por hardware y emisión múltiple (*Cap. 3, sec. 3.1, 3.3, 3.6–3.8, págs. 168–227*; **omitir sec. 3.4–3.5 Tomasulo**). | Coincide con la referencia citada en `Temario/15_Superescalares/superescalares.md`. |
---

## Anexo A: Siglas y variables de este documento

> **Fuente:** Consolidado de `T09_2025_apunte_superescalares.pdf`, `T09_2026_diapo_practico_12_pipeline_superescalares.pdf`, `2026_guia_p2_06_superescalares.pdf` (pág. PDF 7) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf`.

| Sigla / Símbolo | Inglés / Origen | Significado en español |
|---|---|---|
| **ALU** | *Arithmetic Logic Unit* | Unidad aritmético-lógica |
| **BHT** | *Branch History Table* | Tabla de historia de saltos para predicción dinámica |
| **CISC** | *Complex Instruction Set Computer* | Computadora de conjunto complejo de instrucciones |
| **CPI** | *Cycles Per Instruction* | Ciclos por instrucción |
| **CPU** | *Central Processing Unit* | Unidad central de proceso |
| **EPIC** | *Explicitly Parallel Instruction Computing* | Computación de instrucciones explícitamente paralelas |
| **EX** | *Execute* | Etapa de ejecución del cauce |
| **FP** | *Floating Point* | Aritmética de punto flotante |
| **IA-32 / IA-64** | *Intel Architecture 32-bit / 64-bit* | Arquitecturas x86 de 32 bits e Itanium de 64 bits de Intel |
| **ID / I** | *Instruction Decode / Issue* | Etapas de decodificación y de emisión/despacho |
| **IF** | *Instruction Fetch* | Etapa de búsqueda de instrucción |
| **ILP** | *Instruction Level Parallelism* | Paralelismo a nivel de instrucción (propiedad del programa) |
| **IP / PC** | *Instruction Pointer / Program Counter* | Puntero o contador de próxima instrucción |
| **IPC** | *Instructions Per Cycle* | Instrucciones completadas por ciclo de reloj |
| **L1** | *Level 1 Cache* | Memoria caché de primer nivel |
| **MEM** | *Memory Access* | Etapa de acceso a memoria de datos |
| **MIPS** | *Microprocessor without Interlocked Pipeline Stages* | Arquitectura RISC de referencia de 5 etapas |
| **MLP** | *Machine Level Parallelism* | Paralelismo a nivel de máquina (propiedad de la CPU) |
| **NOP** | *No Operation* | Instrucción nula sin efecto |
| **P10, P11, ...** | *Physical Register* | Registro físico invisible al programador (usado en renombrado) |
| **R2, R3, ...** | *Architectural Register* | Registro visible de la arquitectura |
| **RAW** | *Read After Write* | Dependencia verdadera de datos (lectura tras escritura) |
| **RISC** | *Reduced Instruction Set Computer* | Computadora de conjunto reducido de instrucciones |
| **ROB** | *Reorder Buffer* | Buffer (cola circular) de reordenamiento para `commit` en orden |
| **UC** | *Control Unit* | Unidad de control |
| **UF** | *Functional Unit* | Unidad funcional de ejecución (ALU, multiplicador, sumador FP, divisor) |
| **VLIW** | *Very Long Instruction Word* | Palabra de instrucción muy larga (paralelismo planificado por compilador) |
| **WAR** | *Write After Read* | Anti-dependencia o falsa dependencia (escritura tras lectura) |
| **WAW** | *Write After Write* | Dependencia de salida o falsa dependencia (escritura tras escritura) |
| **WB** | *Write Back* | Etapa de escritura en el banco de registros |

---

## Anexo B: Registro completo de fuentes citadas

| Archivo en el repositorio | Tipo | Secciones respaldadas |
|---|---|---|
| `Material_Curso/Temario/15_Superescalares/Notas_Superescalares_2025.pdf` | Apunte oficial (diapositivas 2025) | Portada y Secciones 1–7 |
| `Material_Curso/Material_Curso_Anterior/Notas de teórico 2025 y 2024-20261125/2024/superescalares.pdf` | Apunte oficial (versión 2024) | Portada y Sección 4.5 (contraste de exclusión de Tomasulo) |
| `Material_Curso/Temario/14_Pipeline/Notas_18_Pipeline_2025_v4.3c.pdf` | Apunte oficial (Cap. 18) | Secciones 1, 2, 3, 8.2 |
| `Material_Curso/OpenFING/Teorico_2022/2022_clase_21_superescalares.md` | Transcripción de clase teórica | Portada y Secciones 1–9 |
| `Material_Curso/OpenFING/Teorico_2022/2022_clase_19_rendimiento_y_pipeline.md` | Transcripción de clase teórica | Portada y Secciones 2, 3 |
| `Material_Curso/Temario/15_Superescalares/Practico12.pdf` | Práctico oficial | Sección 8.4 |
| `Material_Curso/Temario/15_Superescalares/Presentacion-practico12.pdf` | Diapositivas docentes | Secciones 2, 6, 8.4 |
| `Material_Curso/Material_Complementario_No_Oficial/Guia_Segundo_Parcial_2026/2026_guia_p2_06_superescalares.pdf` | Guía previa v2 | Portada y Secciones 1, 4, 5, 8, 9, Anexo A |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2024/solSegundoParcialAC2024.pdf` | Parcial oficial con solución | Secciones 3, 5, 8.1, 8.2 |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2024/Taller_Preparación_Segundo_Parcial.pdf` | Taller oficial | Secciones 2, 4, 8.3 |
| `Material_Curso/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` | Bibliografía de referencia | Secciones 1, 2, 3, 4, 5, 6.2 |
| `Material_Curso/Bibliografia/Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf` | Bibliografía | Cap. 5 sec. 5.7–5.11 (Understanding Modern Processors, ILP) |
| `Material_Curso/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf` | Bibliografía | Complemento bibliográfico (Cap. 9, sec. 9-1 y 9-6, págs. 304, 326–328) |
| `Material_Curso/Bibliografia/Computer Architecture, Sixth Edition_ A Quantitative Approach ( PDFDrive ).pdf` | Apoyo bibliográfico extra | Apoyo extra fuera del programa básico (Cap. 3, sec. 3.1, 3.3, 3.6–3.8, págs. 168–227; sin Tomasulo) |
