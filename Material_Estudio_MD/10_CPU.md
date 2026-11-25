---
titulo: "10 · CPU: Camino de Datos, Unidad de Control y Formato de Instrucciones"
modulo: "10"
parcial: "2do Parcial"
tema_eva: "Temario/10_CPU"
estilo: "v2"
estado: "completo"
fecha: "2026-11-25"
fuentes_principales:
  - "MaterialEnEVAYOpenFING/Temario/10_CPU/Notas_14_Organizacion_de_la_CPU_2025_v4.3b.pdf"
  - "MaterialEnEVAYOpenFING/OpenFING/Teorico_2022/2022_clase_13_cpu_instrucciones_y_registros.md"
  - "MaterialEnEVAYOpenFING/OpenFING/Teorico_2014/2014_clase_14_cpu_1.md"
  - "MaterialEnEVAYOpenFING/OpenFING/Teorico_2014/2014_clase_15_cpu_2.md"
  - "MaterialEnEVAYOpenFING/OpenFING/Teorico_2014/2014_clase_16_cpu_3.md"
fuentes_complementarias:
  - "MaterialEnEVAYOpenFING/Temario/09_Maquina_Logica_General/Practico06-2026.pdf"
  - "MaterialEnEVAYOpenFING/Temario/09_Maquina_Logica_General/taller06.pdf"
  - "MaterialEnEVAYOpenFING/Temario/10_CPU/Presentacion-practico6_2026.pdf"
  - "MaterialEnEVAYOpenFING/OpenFING/Practico_2020/2020_practico_06_ej01.md"
  - "MaterialEnEVAYOpenFING/Material_Complementario_No_Oficial/Guia_Segundo_Parcial_2026/2026_guia_p2_03_organizacion_de_la_cpu.pdf"
  - "MaterialEnEVAYOpenFING/Material_Complementario_No_Oficial/Practicos_Resueltos_Estudiantes/Practico_06/Ejercicios Resueltos.pdf"
  - "MaterialEnEVAYOpenFING/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf"
  - "MaterialEnEVAYOpenFING/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf"
  - "MaterialEnEVAYOpenFING/Bibliografia/Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf"
---

# 10 · CPU: Camino de Datos, Unidad de Control y Formato de Instrucciones

> **Material de estudio integrado (Estilo v2)** · Arquitectura de Computadoras (Facultad de Ingeniería, UdelaR)
>
> **Cobertura de fuentes:** Apunte oficial `Notas_14_Organizacion_de_la_CPU_2025_v4.3b.pdf`, `Clase 13 (2022)`, `Clases 14–16 (2014)`, Práctico 6 (2026), Taller 6 (2026), `Presentacion-practico6_2026.pdf`, `2026_guia_p2_03_organizacion_de_la_cpu.pdf`, Stallings Cap. 10–12, 15–16, Morris Mano Cap. 4, 7–8 y Bryant & O'Hallaron Cap. 4.1, 4.3.

## Guía rápida de evaluación en el Segundo Parcial

| Qué suele evaluarse | Dónde está en esta guía |
|---|---|
| Componentes de la CPU y camino de datos (1, 2 y 3 buses) | Secciones 1 y 2 |
| Ciclo de instrucción detallado en microoperaciones | Sección 3 |
| Modos de direccionamiento, RISC/CISC y formatos/expansión de opcodes | Secciones 4 y 5 |
| Unidad de Control cableada vs microprogramada (sin `MAL`, Clase 13 (2022)) | Secciones 6 y 7 |
| Práctico 6, Taller 6, expansión de opcodes y parciales oficiales | Secciones 8, 9, 10 y 11 |

## 1. Arquitectura frente a organización y componentes básicos de la CPU

> **Siglas de esta sección**
> - **ALU** (*Arithmetic Logic Unit*): unidad aritmético-lógica
> - **C** (*Carry*): bandera de acarreo o préstamo en aritmética binaria sin signo
> - **Ca2**: representación entera en complemento a 2
> - **CPU** (*Central Processing Unit*): unidad central de proceso
> - **E/S** (*Input / Output*): subsistema de entrada y salida
> - **FLAGS**: denominación del registro de estado del procesador en arquitectura Intel x86
> - **INT** (*Interrupt*): señal externa de pedido de interrupción
> - **IP** (*Instruction Pointer*): puntero de instrucción (denominación en Intel 8086)
> - **IR** (*Instruction Register*): registro de instrucción (almacena la instrucción en curso)
> - **ISA** (*Instruction Set Architecture*): arquitectura del repertorio de instrucciones visible al programador
> - **MAR** (*Memory Address Register*): registro de dirección de memoria
> - **MBR / MDR** (*Memory Buffer Register / Memory Data Register*): registro intermedio o de datos de memoria
> - **N / SF** (*Negative / Sign Flag*): bandera de signo negativo en complemento a 2
> - **PC** (*Program Counter*): contador de programa (dirección de la próxima instrucción)
> - **PS** (*Processor Status*): registro de estado del procesador
> - **SAR** (*Shift Arithmetic Right*): desplazamiento aritmético a la derecha (conserva el bit de signo)
> - **SHR** (*Shift Logical Right*): desplazamiento lógico a la derecha (ingresa `0` por la izquierda)
> - **SP** (*Stack Pointer*): puntero al tope de la pila
> - **TIR** (*Temporary Instruction Register*): registro temporal auxiliar de instrucción
> - **UC** (*Control Unit*): unidad de control
> - **V / OF** (*Overflow Flag*): bandera de desborde en complemento a 2
> - **Z / ZF** (*Zero Flag*): bandera de resultado igual a cero

> **Fuente (apuntes, clases y parciales):** Síntesis de `T06_2025_apunte_cap13_arquitectura_von_neumann_v4.3a.pdf` (págs. PDF 3–4), `T06_2025_apunte_cap14_organizacion_cpu_v4.3b.pdf` (págs. PDF 2–3), `T06_2022_clase_13_cpu_instrucciones_y_registros.md` (`p002`–`p009`, `00:05:02–00:40:20`), `T06_2014_clase_14_cpu_1.md` (`p004`–`p008`, `00:18:00–00:35:32`), `2021_parcial_solucion.pdf` (Preg. 4, págs. PDF 2, 4–5), `2024_parcial_1_solucion.pdf` (Preg. 4, págs. PDF 4–5) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Sec. 12.1–12.2, págs. libro 433–436 / págs. PDF 456–459).

### 1.1 Distinción convencional entre arquitectura (`ISA`) y organización

En el curso se utiliza una convención estricta para separar lo que ve el programador de cómo se construye el hardware interno:

| Dimensión | Qué abarca | Quién la necesita | Ejemplo de evaluación (*Parcial 2021 · Preg. 4*) |
|---|---|---|---|
| **Arquitectura (`ISA`)** | Repertorio de instrucciones, formato de codificación, conjunto de registros visibles, modos de direccionamiento, E/S e interrupciones. | El programador de bajo nivel y el compilador para generar código binario ejecutable. | Dos CPUs con la misma arquitectura Von Neumann ejecutan exactamente el mismo código máquina (compatibilidad binaria). |
| **Organización de la CPU** | Camino de datos interno, buses internos, circuitos de la ALU, registros invisibles, tipo de UC (cableada o microprogramada) y uso de *pipeline*. | El diseñador de hardware; determina el rendimiento y la cantidad de ciclos de reloj por instrucción. | Dos CPUs binariamente compatibles pueden tardar distinta cantidad de ciclos de reloj según su organización interna. |

### 1.2 Los tres subsistemas de la CPU y qué es esencial

La CPU es el bloque encargado de ejecutar los programas almacenados en memoria y se compone de tres subsistemas:

```mermaid
flowchart LR
    subgraph CPU["Unidad Central de Proceso (CPU)"]
        UC["Unidad de Control (UC): maquina secuencial"]
        ALU["ALU: circuito combinatorio (y secuencial en MUL/DIV)"]
        subgraph REG["Banco de Registros"]
            VIS["Visibles: uso general o con personalidad"]
            PVIS["Parcialmente visibles: PC/IP, SP, PS/FLAGS"]
            INV["Invisibles: IR, MAR, MBR/MDR, auxiliares"]
        end
        UC -->|"Senales de seleccion y operacion"| REG
        UC -->|"Codigo de operacion ALU"| ALU
        ALU -->|"Banderas N/SF, Z, C, V/OF"| UC
        IR["IR"] -->|"Bits de instruccion"| UC
        REG <-->|"Buses internos"| ALU
    end
    MEM["Memoria Principal"] <-->|"Bus de datos"| REG
    UC -->|"Bus de control (RD, WR)"| MEM
    REG -->|"Bus de direcciones (MAR)"| MEM
    ES["Entrada y Salida (E/S)"] <-->|"Buses del sistema e INT"| CPU
```

> **Fuente (clases y Parcial 2024):** `T06_2022_clase_13_cpu_instrucciones_y_registros.md` (`p003`–`p004`, `00:10:09–00:20:11`) y `2024_parcial_1_solucion.pdf` (Preg. 4, págs. PDF 4–5).

| Subsistema | Naturaleza circuital | ¿Es esencial en Von Neumann? | Entradas / Salidas y función principal |
|---|---|---|---|
| **ALU** | **Combinatoria** para suma/resta en Ca2, lógica bit a bit (`AND`, `OR`, `XOR`, `NOT`) y desplazamientos; **secuencial** cuando implementa multiplicación o división iterativa. | **Sí (esencial)** | **Entradas:** dos operandos y código de operación. **Salidas:** resultado y banderas de estado (`N`/`SF`, `Z`, `C`, `V`/`OF`). Con `AND` y `NOT` alcanza teóricamente (completitud lógica). |
| **Unidad de Control (`UC`)** | **Máquina secuencial** sincronizada por reloj (frecuentemente varios relojes desfasados `0°`, `90°`, `180°`, `270°` para compensar retardos de propagación). | **Sí (esencial)** | **Entradas:** contenido de `IR`, banderas de la ALU, señales externas (`INT`, reloj). **Salidas:** señales internas de habilitación de buses/registros/ALU y señales externas (`RD`, `WR`). |
| **Banco de registros** | **Circuito secuencial** (conjunto de registros formados por *flip-flops* dentro de la CPU). | **No (tecnológico)** | **Entradas:** identificador de registro y dato a escribir. **Salidas:** dato leído. Existe para evitar ir a RAM en cada paso (menor distancia física y memoria mucho más rápida que RAM). |

- **Diferencia entre `SHR` y `SAR` en la ALU (`Clase 13 (2022)`, `p005`–`p006`, `00:20:14–00:30:14`):** desplazar 1 bit a la derecha equivale a dividir por 2. El desplazamiento lógico (`SHR`) ingresa un `0` por la izquierda (trata el código como binario sin signo); el desplazamiento aritmético (`SAR`) repite el bit más significativo original para conservar el signo en Ca2 y dividir correctamente números negativos.
- **Por qué existe la bandera `V` (`OF`) además de `C`:** un sumador binario solo produce acarreo `C` (desborde sin signo); para que el mismo circuito soporte aritmética en Ca2 sin cambiar la suma binaria, la ALU agrega la bandera `V` (*overflow*), que detecta cuando el resultado con signo sale del rango representable.

### 1.3 Clasificación de los registros de la CPU

> **Fuente (apuntes, Clase 13 (2022) y Parcial 2019):** `T06_2025_apunte_cap14_organizacion_cpu_v4.3b.pdf` (págs. PDF 2–3), `T06_2022_clase_13_cpu_instrucciones_y_registros.md` (`p006`–`p008`, `00:25:16–00:40:18`), `2019_parcial_solucion.pdf` (Preg. 1, pág. PDF 1) y `2026_guia_p2_03_organizacion_de_la_cpu.pdf` (pág. 2).

| Categoría | Definición | Ejemplos generales | Ejemplos concretos en Intel 8086 |
|---|---|---|---|
| **Totalmente visibles** | El programador los referencia explícitamente como operandos fuente o destino en las instrucciones. Pueden ser de uso general u ortogonales (RISC) o "con personalidad" (funciones preferidas). | Acumulador `AC`, registros `R0..R7` | `AX`, `BX`, `CX`, `DX`, `SI`, `DI`, `BP` (y registros de segmento `CS`, `DS`, `SS`, `ES`) |
| **Parcialmente visibles** | Cumplen una función especial; el programador conoce su existencia y los altera o consulta indirectamente mediante instrucciones específicas (saltos, llamadas, `PUSH`/`POP`), sin usarlos como operando aritmético libre. | `PC` (próxima instrucción), `SP` (tope de pila), `PS` (banderas `N`, `Z`, `C`, `V`) | `IP`, `SP`, `FLAGS` |
| **Invisibles (internos)** | Auxiliares exclusivos de la UC para ejecutar el ciclo de instrucción. El programador en lenguaje de máquina no puede referenciarlos ni necesita conocerlos. | `IR`, `MAR`, `MBR` (`MDR`), `TIR`, constantes (`0`, `+1`, `-1`), registros temporales (`Y`, `Z`, `A..F`) | Registros internos del datapath y cola de *prefetch* (no accesibles por instrucción) |

> **Nota de nomenclatura (`MBR` ≡ `MDR`) y control de flujo en máquina:**
> 1. En los apuntes del curso y en Stallings/Tanenbaum el registro conectado al bus de datos de memoria se denomina **`MBR`** (*Memory Buffer Register*); en parte de la literatura también aparece como **`MDR`** (*Memory Data Register*). Ambos designan exactamente el mismo registro invisible de intercambio de datos con memoria.
> 2. En lenguaje de máquina **no existen** estructuras `if`, `while` ni `for`: todas se construyen con saltos incondicionales o condicionales que evalúan las banderas (`PS`/`FLAGS`) y modifican el `PC`/`IP` (`Clase 13 (2022)`, `p007`–`p008`, `00:30:17–00:40:18`).

---

---

## 2. Camino de datos (*datapath*) y buses internos de la CPU (1, 2 y 3 buses)

> **Siglas de esta sección**
> - **AMUX**: multiplexor que selecciona la entrada izquierda de la ALU (`A latch` o `MBR`)
> - **ENC** (*Enable C*): señal que habilita la escritura del `Bus C` en un registro
> - **FF** (*Flip-Flop*): biestable de almacenamiento de 1 bit
> - **L0 / L1**: señales de carga de `B latch` y `A latch` en la MIC-1
> - **MIC-1**: microarquitectura didáctica de 16 bits propuesta por Andrew Tanenbaum (3.ª ed.)
> - **RD / WR** (*Read / Write*): señales de control de lectura y escritura hacia memoria principal
> - **Y / Z**: registros temporales de entrada y salida de la ALU en organizaciones de 1 bus

> **Fuente (bibliografía, apuntes y Clase 13 (2022)):** Síntesis comparativa de `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Sec. 15.2 *Internal Processor Organization*, Fig. 15.6, págs. libro 574–575 / págs. PDF 597–598), `T06_2025_apunte_cap14_organizacion_cpu_v4.3b.pdf` (págs. PDF 4–6) y `T06_2022_clase_13_cpu_instrucciones_y_registros.md` (`p012`–`p014`, `00:56:35–01:11:41`).

El **camino de datos** (*datapath*) agrupa el banco de registros, la ALU, los registros de interfaz (`MAR`, `MBR`/`MDR`, `IR`) y las interconexiones internas que permiten mover operandos y resultados dentro de la CPU bajo el mando de la UC. Para ahorrar cableado y área en el chip, los componentes no se conectan punto a punto todos contra todos, sino mediante **buses internos**.

### 2.1 Comparación de topologías: 1 bus, 2 buses y 3 buses internos

```mermaid
flowchart LR
    subgraph B1["Organizacion de 1 bus interno (Stallings Fig. 15.6)"]
        direction TB
        BUS1["Bus interno unico de la CPU"]
        R1["Registros (PC, IR, MAR, MBR, AC)"] <--> BUS1
        BUS1 --> Y1["Registro temporal Y"]
        Y1 --> ALU1["ALU (combinatoria)"]
        BUS1 --> ALU1
        ALU1 --> Z1["Registro temporal Z"]
        Z1 --> BUS1
    end
    subgraph B3["Organizacion de 3 buses internos (MIC-1)"]
        direction TB
        REG3["Banco de 16 registros"] -->|"Bus A"| AL3["A latch"]
        REG3 -->|"Bus B"| BL3["B latch"]
        AL3 --> ALU3["ALU y Shifter"]
        BL3 --> ALU3
        ALU3 -->|"Bus C (retorno)"| REG3
    end
```

- **Organización de 1 bus interno (*Stallings, Sec. 15.2, págs. libro 574–575 / PDF 597–598*):**
  Un único bus compartido traslada un solo dato por unidad de tiempo. Como la ALU es combinatoria y necesita dos operandos simultáneos sin realimentar su propia salida sobre el bus, resultan imprescindibles dos registros invisibles auxiliares: **`Y`** (retiene el primer operando mientras el segundo viaja por el bus) y **`Z`** (retiene la salida de la ALU hasta el siguiente ciclo).
  Sumar un dato de memoria al acumulador exige **5 pasos** secuenciales:

```text
Sumar M[dir] al acumulador (AC) en datapath de 1 bus interno (Stallings, Sec. 15.2):
  t1: MAR <- IR(direccion)      ; coloca la direccion del operando en MAR por el bus unico
  t2: MBR <- Memoria            ; lee el operando de RAM hacia MBR (bus externo)
  t3: Y   <- MBR                ; mueve el operando de MBR al latch temporal Y (usa bus interno)
  t4: Z   <- AC + Y             ; AC sale por el bus interno, Y entra directo a ALU; guarda en Z
  t5: AC  <- Z                  ; traslada el resultado de Z al AC por el bus interno
```

- **Organización de 2 buses internos *(análisis arquitectónico estándar)*:**
  Se disponen dos buses internos (por ejemplo, un bus para entregar operandos y otro para devolver resultados, o dos buses de lectura que alimentan la ALU reutilizando un bus como escritura en un subciclo posterior). Permite eliminar al menos uno de los registros temporales (`Y` o `Z`) y ejecutar operaciones binarias en menos pasos de reloj que el bus único, a costa de duplicar puertos de salida o multiplexores en los registros.

- **Organización de 3 buses internos (*MIC-1 de Tanenbaum, `T06_2025_apunte_cap14_organizacion_cpu_v4.3b.pdf` págs. PDF 4–6*):**
  El banco de registros tiene **tres puertos**: dos buses de lectura simultánea (**`Bus A`** y **`Bus B`**) que llevan dos operandos a la ALU en el mismo ciclo, y un bus de escritura (**`Bus C`**) que devuelve el resultado desde el desplazador (*Shifter*) hacia el registro destino habilitado por `ENC`.
  - **Por qué la MIC-1 tiene `A latch` y `B latch`:** Tanenbaum diseñó el banco de registros con *flip-flops* asíncronos (sensibles por nivel) y relojes desfasados; `A latch` y `B latch` estabilizan los operandos durante el ciclo mientras la salida vuelve por `Bus C`. Como aclaró el docente en `Clase 13 (2022)` (`p012`, `00:56:35–01:01:33`) y en `Clase 15 (2014)` (`p006`, `00:25:28–00:30:30`), si los registros se construyen con *flip-flops* tipo `D` disparados por flanco, esos *latches* intermedios se vuelven innecesarios.
  - Con 3 buses, la suma `AC <- AC + MBR` ocurre en **1 solo ciclo** de camino de datos (una vez que el dato ya está en `MBR`).

| Criterio | 1 bus interno | 2 buses internos | 3 buses internos (ej. MIC-1) |
|---|---|---|---|
| **Transferencias simultáneas por ciclo** | 1 dato en tránsito | 2 datos (lectura simultánea o lectura + retorno) | 2 lecturas (`Bus A`, `Bus B`) + 1 escritura (`Bus C`) |
| **Registros temporales ALU requeridos** | Obligatorios `Y` y `Z` | Opcional `Z` (o `Y`) según variante | No requiere `Y` ni `Z` (MIC-1 usa *latches* solo por diseño por nivel) |
| **Ciclos para `R1 <- R2 + R3`** | 3 ciclos (`Y<-R2`, `Z<-R3+Y`, `R1<-Z`) | 2 ciclos (varía según esquema de puertos) | 1 ciclo (`Bus A=R2`, `Bus B=R3`, `Bus C=R1`) |
| **Complejidad y costo en silicio** | Mínima (1 puerta por registro al bus) | Media | Mayor (banco de registros de 3 puertos y 3 decodificadores) |

> **Palabra de control y unidad aritmético-lógica combinada (bibliografía complementaria — Morris Mano, Cap. 8, Sec. 8-2, Fig. 8-2, págs. 245–246 / PDF 264–265; Cap. 4, Sec. 4-7, Fig. 4-13, págs. 116–117 / PDF 135–136):**
> En la organización de registros generales de Morris Mano (`R1..R7`), dos multiplexores forman los buses `A` y `B` hacia una ALU combinacional cuya salida vuelve por un bus destino gobernado por un decodificador `3 × 8`. Toda la operación `R1 <- R2 + R3` se especifica en **1 ciclo de reloj** mediante una **palabra de control de 14 bits** (`SELA (3b) | SELB (3b) | SELD (3b) | OPR (5b)`). Además, Morris Mano muestra cómo integrar las etapas aritmética, lógica y de desplazamiento dentro de una única **ALU combinacional** (*Arithmetic Logic Shift Unit*, Fig. 4-13) mediante un multiplexor `4 × 1` por bit.

---

---

## 3. Ciclo de instrucción detallado en microoperaciones

> **Siglas de esta sección**
> - **AC**: registro acumulador
> - **I** (*Instruction length*): longitud en bytes/palabras de la instrucción
> - **ISR** (*Interrupt Service Routine*): rutina de servicio de interrupción
> - **PC / IP**: contador de programa / puntero de instrucción
> - **RTL** (*Register Transfer Language*): notación simbólica de transferencia entre registros (`X <- Y`)

> **Fuente (clases, apuntes, examen y Stallings):** `T06_2025_apunte_cap14_organizacion_cpu_v4.3b.pdf` (pág. PDF 3), `T06_2022_clase_13_cpu_instrucciones_y_registros.md` (`p009`–`p011`, `00:40:20–00:54:40`), `T06_2014_clase_14_cpu_1.md` (`p010`–`p013`, `00:45:48–01:05:54`), `T06_2014_clase_15_cpu_2.md` (`p001`–`p002`, `00:00:16–00:10:19`), `2024_12_examen_solucion.pdf` (Preg. 1, págs. PDF 1, 3) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Sec. 12.3 y Sec. 15.1, págs. libro 441–443 y 563–568 / págs. PDF 464–466 y 586–591).

### 3.1 Las cinco etapas del ciclo clásico del curso

El ciclo de instrucción es la secuencia ordenada de acciones ejecutadas por la UC para llevar a cabo cada instrucción del programa almacenado. En el curso se estudia un modelo clásico de cinco etapas:

| Etapa | Acción principal | ¿Se ejecuta siempre? | Participación de registros visibles (*Examen Dic. 2024 · Preg. 1*) |
|---|---|---|---|
| **1. Fetch** | Lee de memoria la instrucción apuntada por `PC`/`IP` y la carga en `IR`. | **Sí** | Usa `PC`/`IP` (parcialmente visible) para direccionar la instrucción. |
| **2. Decode** | Analiza los bits binarios de `IR`: identifica código de operación, operandos, modos de direccionamiento y destino. | **Sí** | No modifica registros de datos; determina qué registros o direcciones intervienen. |
| **3. Read** | Accede a memoria para traer los operandos fuente (puede incluir indirección si el modo es indirecto). | **Opcional** (se omite si todos los operandos son inmediatos o están en registros) | Según convención, en `Read` pueden leerse también operandos desde registros visibles o bien solo desde memoria (pasando los de registros directo a `Execute`). |
| **4. Execute** | La ALU realiza la operación sobre los operandos, actualiza las banderas y resuelve saltos condicionales. | **Sí** | Lee registros visibles si no se leyeron antes y escribe el resultado si el destino es un registro visible; en saltos condicionales modifica `PC`/`IP`. |
| **5. Write** | Escribe el resultado calculado en la posición de memoria destino. | **Opcional** (se omite en saltos o cuando el destino es un registro) | Aporta el dato o la dirección base desde registros si la escritura en memoria los referencia. |

- **¿Cuándo se actualiza el `PC` (`IP`)?** Entre *Fetch* y *Decode*:
  - En arquitecturas de **largo fijo** (ej. RISC clásico o MAC-1), ya durante el *Fetch* la CPU conoce el tamaño `I` y puede calcular `PC <- PC + I` en paralelo con la lectura de memoria.
  - En arquitecturas de **largo variable** (ej. Intel 8086, instrucciones de 1 a 6 bytes), la CPU debe esperar al *Decode* para saber cuántos bytes mide la instrucción y cuánto incrementar `IP` (`Clase 13 (2022)`, `p010`, `00:45:22–00:50:22`).
  - Si la instrucción es un **salto condicional**, la condición recién se conoce tras evaluar las banderas en *Execute*, momento en el cual el salto puede sobrescribir el `PC` ya incrementado (`Clase 13 (2022)`, `p011`, `00:50:24–00:54:40`).
- **¿Qué pasa si `PC` apunta a datos en lugar de instrucciones?** Como explicó el docente en `Clase 13 (2022)` (`p015`–`p016`, `01:11:41–01:21:44`), para la CPU todo código binario apuntado por `PC` se intenta interpretar como instrucción; si es un código inválido, el procesador moderno lanza una excepción interna (instrucción ilegal), o bien lo interpreta erróneamente provocando fallos graves.

### 3.2 Flujo completo con indirección opcional y chequeo de interrupciones

```mermaid
flowchart TD
    START(["Inicio del ciclo"]) --> FETCH["1. Fetch: IR <- M[PC]"]
    FETCH --> DECODE["2. Decode: decodifica IR y actualiza PC en largo variable"]
    DECODE --> CHK_IND{"Modo indirecto?"}
    CHK_IND -->|"Si"| IND["Subciclo Indirecto: busca direccion efectiva en M"]
    CHK_IND -->|"No"| CHK_OP{"Operando fuente en RAM?"}
    IND --> CHK_OP
    CHK_OP -->|"Si"| READ["3. Read: MBR <- M[dir_efectiva]"]
    CHK_OP -->|"No"| EXEC["4. Execute: ALU opera, actualiza FLAGS y resuelve saltos"]
    READ --> EXEC
    EXEC --> CHK_DST{"Destino en RAM?"}
    CHK_DST -->|"Si"| WRITE["5. Write: M[dir_destino] <- resultado"]
    CHK_DST -->|"No"| CHK_INT{"Pedido INT habilitado?"}
    WRITE --> CHK_INT
    CHK_INT -->|"No"| START
    CHK_INT -->|"Si"| INTR["Subciclo Interrupcion: guarda PC/FLAGS y salta a ISR"]
    INTR --> START
```

### 3.3 Descomposición en microoperaciones y diagrama de secuencia

> **Fuente (Stallings, Sec. 15.1):** `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (págs. libro 564–568 / págs. PDF 587–591).

Cada etapa del ciclo se descompone en **microoperaciones** atómicas ejecutadas en unidades de tiempo discretas (`t1`, `t2`, `t3`, ...). Para agrupar varias microoperaciones en un mismo pulso de reloj deben cumplirse **dos reglas**:
1. **Respetar precedencias:** por ejemplo, `MAR <- PC` debe ocurrir antes que `MBR <- Memoria`, porque la memoria necesita la dirección estable en `MAR`.
2. **Evitar conflictos de hardware:** no se puede escribir y leer simultáneamente el mismo registro ni usar un mismo bus para dos datos distintos en el mismo `t_i`.

```text
Secuencia simbólica de microoperaciones (Stallings, Sec. 15.1, págs. libro 565–568 / PDF 588–591):

1) Ciclo Fetch (3 unidades de tiempo):
   t1: MAR <- (PC)              ; coloca dirección de la instrucción en bus de direcciones
   t2: MBR <- Memoria           ; ordena READ; dato llega por bus de datos al MBR
       PC  <- (PC) + I          ; en paralelo, suma longitud I al PC (si largo fijo)
   t3: IR  <- (MBR)             ; pasa el código de instrucción a IR y libera MBR

2) Ciclo Indirecto (si el operando usa direccionamiento indirecto por memoria):
   t1: MAR <- (IR(direccion))   ; envía al MAR la dirección del puntero
   t2: MBR <- Memoria           ; lee el puntero (la dirección real del operando)
   t3: IR(direccion) <- (MBR)   ; reemplaza el campo dirección de IR por la dirección efectiva

3) Ejemplo de Ciclo Execute — instrucción ADD R1, X  (R1 <- R1 + M[X]):
   t1: MAR <- (IR(direccion))   ; apunta a la dirección X del operando
   t2: MBR <- Memoria           ; lee M[X] hacia MBR
   t3: R1  <- (R1) + (MBR)      ; suma en ALU y actualiza registro destino + banderas

4) Ciclo de Interrupción (al finalizar Execute/Write si INT activo y habilitado):
   t1: MBR <- (PC)              ; prepara el PC actual para salvar retorno
   t2: MAR <- dir_pila_o_save   ; coloca dirección de resguardo (ej. tope de pila)
       PC  <- dir_rutina_ISR    ; carga dirección de la rutina de servicio de interrupción
   t3: Memoria <- (MBR)         ; escribe el PC salvado en memoria/pila
```

```mermaid
sequenceDiagram
    participant UC as Unidad de Control
    participant PC as Registro PC
    participant MAR as Registro MAR
    participant MEM as Memoria Principal
    participant MBR as Registro MBR/MDR
    participant IR as Registro IR
    participant ALU as ALU y Registros

    Note over UC,ALU: Etapa 1 - Fetch
    UC->>PC: Habilita salida PC hacia MAR
    PC->>MAR: Direccion de proxima instruccion
    UC->>MEM: Activa senal RD (bus de control)
    MAR->>MEM: Direccion en bus de direcciones
    UC->>PC: En paralelo (largo fijo): PC <- PC + I
    MEM-->>MBR: Palabra de instruccion por bus de datos
    UC->>MBR: Transfiere MBR hacia IR
    MBR->>IR: Codigo binario de instruccion
    Note over UC,ALU: Etapa 2 - Decode y Etapa 3 - Read
    IR->>UC: Bits de opcode y modo de direccionamiento
    UC->>MAR: Direccion del operando desde IR
    UC->>MEM: Activa RD para leer operando
    MEM-->>MBR: Dato del operando en MBR
    Note over UC,ALU: Etapa 4 - Execute
    MBR->>ALU: Operando fuente
    UC->>ALU: Selecciona operacion (ej. A + B)
    ALU-->>ALU: Guarda resultado en registro destino y actualiza FLAGS
```

---

---

## 4. Repertorio y formato de instrucciones: 3, 2, 1 y 0 direcciones y expansión de *opcodes*

> **Siglas de esta sección**
> - **AC** (*Accumulator*): registro acumulador implícito (máquina de 1 dirección)
> - **EA** (*Effective Address*): dirección efectiva de un operando
> - **PC** (*Program Counter*): contador de programa
> - **SP** (*Stack Pointer*): puntero al tope de la pila (máquina de 0 direcciones)

> **Fuente (bibliografía, apuntes y análisis propio):** Basado en `T06_2025_apunte_cap13_arquitectura_von_neumann_v4.3a.pdf` (págs. PDF 4–5), `T06_2022_clase_12_maquina_logica_y_von_neumann.md` (`p017`–`p019`, `01:20:47–01:30:50`), `T06_2014_clase_13_arquitectura_von_neumann.md` (`p013`–`p014`, `01:00:36–01:10:40`) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Cap. 10, Sec. 10.1, Fig. 10.3 y Tabla 10.1, págs. PDF 375–377; Cap. 11, Sec. 11.3 *Allocation of Bits*, págs. PDF 436–438).

### 4.1 Número de direcciones en el formato: 3, 2, 1 y 0 direcciones (máquina de pila)

Toda operación binaria requiere conceptualmente hasta cuatro referencias: operando fuente 1, operando fuente 2, destino y dirección de la próxima instrucción. Como la dirección de la próxima instrucción es implícita en el `PC`, las arquitecturas reales se clasifican según cuántas direcciones explícitas de operandos codifican por instrucción (Stallings Cap. 10, págs. PDF 375–377):

| Tipo de máquina | Operandos explícitos por instrucción | Ubicación implícita | Ventajas / desventajas |
|---|---|---|---|
| **3 direcciones** | `OP dest, src1, src2` | Ninguna (salvo `PC`) | No destruye los operandos fuente; programas muy cortos en cantidad de instrucciones; formato largo (típico RISC entre registros). |
| **2 direcciones** | `OP dest_src1, src2` | `dest` coincide con `src1` (destructivo) | Reduce el largo de instrucción respecto a 3 direcciones; obliga a copiar valores si deben conservarse (típico CISC / x86). |
| **1 dirección** | `OP addr` | Registro acumulador **`AC`** (fuente y destino) | Instrucciones muy cortas (ideal cuando la palabra es chica); requiere muchas instrucciones `LOAD`/`STORE` intermedias. |
| **0 direcciones (máquina de pila)** | `OP` (sin dirección en aritmética) | **Tope de la pila** (los dos elementos superiores) | Instrucciones aritméticas de mínimo tamaño (solo *opcode*); solo `PUSH`/`POP` llevan dirección; la pila evalúa expresiones en notación postfija (*RPN*). |

```text
Comparación evaluando  Y = (A - B) / (C + D * E)  (Stallings Cap. 10, Fig. 10.3 + pila):

3 direcciones (4 inst.)   2 direcciones (6 inst.)   1 dirección / AC (8 inst.)  0 direcciones / Pila (10 inst.)
-----------------------   -----------------------   --------------------------  ------------------------------
SUB  Y, A, B              MOVE Y, A                 LOAD  D                     PUSH A       ; pila: [A]
MPY  T, D, E              SUB  Y, B                 MPY   E                     PUSH B       ; pila: [A, B]
ADD  T, T, C              MOVE T, D                 ADD   C                     SUB          ; pila: [A-B]
DIV  Y, Y, T              MPY  T, E                 STOR  Y   ; temp en Y       PUSH C       ; pila: [A-B, C]
                          ADD  T, C                 LOAD  A                     PUSH D       ; pila: [A-B, C, D]
                          DIV  Y, T                 SUB   B                     PUSH E       ; pila: [A-B, C, D, E]
                                                    DIV   Y                     MUL          ; pila: [A-B, C, D*E]
                                                    STOR  Y                     ADD          ; pila: [A-B, C+D*E]
                                                                                DIV          ; pila: [(A-B)/(C+D*E)]
                                                                                POP  Y       ; Y <- tope
```

*(Nota: la secuencia de máquina de pila requiere 10 instrucciones incluyendo `PUSH`/`POP`; el orden de evaluación puede variar según qué rama se apile primero.)*

> **Pilas hardware vs. memoria y características RISC/CISC (bibliografía complementaria — Morris Mano, Cap. 8, Sec. 8-3 y 8-8, págs. 249–250 y 285–286 / PDF 268–269 y 304–305):**
> - **Pila:** En una pila de registros hardware de 64 palabras (`SP` de 6 bits), Morris Mano destaca el uso de dos banderas de 1 bit (`FULL` y `EMTY`) para detectar desborde o subdesborde antes de incrementar/decrementar `SP`.
> - **RISC vs. CISC:** Morris Mano resume 7 rasgos RISC (pocas instrucciones, pocos modos, acceso a memoria restringido a `LOAD`/`STORE`, operaciones entre registros, formato de largo fijo fácil de decodificar, ejecución en 1 ciclo y **control cableado**) frente a 5 rasgos CISC (repertorio grande, instrucciones cercanas a alto nivel, 5–20 modos, largo variable y operandos directos en memoria).

### 4.2 Tamaño de palabra vs dirección y cálculo de bits de *opcode* y operandos

Al diseñar un formato de instrucción de largo fijo de $L$ bits (en RISC normalmente $L$ coincide con la palabra de memoria o un múltiplo exacto del tamaño de transferencia del bus de datos):

```text
Reglas básicas de dimensionamiento de campos:
  - Cantidad de instrucciones distintas = N_inst   => bits_opcode    >= ceil(log2(N_inst))
  - Cantidad de registros direccionables = N_reg   => bits_registro  >= ceil(log2(N_reg))
  - Cantidad de celdas direccionables    = N_mem   => bits_direccion >= ceil(log2(N_mem))
  - Bits disponibles para inmediato/desp = L - bits_opcode - sum(bits_campos_reg)
```

- **Relación palabra vs dirección:** que una computadora tenga palabra de $n$ bits **no implica** que sus direcciones midan $n$ bits. Si el espacio direccionable supera $2^n$ bytes (o palabras), una dirección completa no cabe en una sola palabra/instrucción corta (de ahí la segmentación del 8086 con 16 bits de palabra y 20 bits de dirección, o los saltos relativos respecto al `PC` e inmediatos partidos en `SETLO`/`SETHI`).
- **Alineación con el ancho de byte y bus (Stallings Cap. 11, pág. PDF 437):** conviene que $L$ sea múltiplo de 8 bits (un carácter) y múltiplo o divisor entero del ancho del bus de datos para que cada *fetch* traiga un número entero de instrucciones.

### 4.3 Expansión de *opcodes* (*expanding opcodes*)

> **Fuente:** Principio de *variable-length opcodes* en `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Cap. 11, Sec. 11.3, pág. PDF 437) y análisis técnico propio.

En una arquitectura de **largo de instrucción fijo** $L$, las instrucciones con muchos operandos (por ejemplo, 2 o 3 direcciones) dejan pocos bits libres para el *opcode*, mientras que las instrucciones con menos operandos (1 o 0 direcciones) dejan muchos bits sin usar. La técnica de **expansión de *opcodes*** aprovecha esos bits libres utilizando **códigos de operación de largo variable dentro de una instrucción de largo fijo**:

1. Se reserva uno o más códigos de prefijo cortos (**códigos de escape**) que **no** representan por sí solos una instrucción de formato largo, sino que indican a la unidad de control que debe leer bits adicionales del campo siguiente para completar el *opcode*.
2. **Condición de decodificación sin ambigüedad (código prefijo):** ningún *opcode* corto puede ser prefijo de un *opcode* largo. Matemáticamente, si un campo tiene $L$ bits totales, el espacio total de codificaciones es $2^L$, y la suma de espacios consumidos por todos los formatos nunca debe superar $2^L$:

```text
Condición de viabilidad (espacio total = 2^L combinaciones de L bits):
  sum( N_i × 2^(bits_operandos_i) ) <= 2^L

Equivalente en fracciones de espacio (si el opcode base tiene b0 bits y cada código de escape libera 2^k subcódigos):
  Si se tienen M combinaciones base de b0 bits, y se usan U_0 para formato 0, quedan (M - U_0) prefijos de escape.
  Con d bits extra de operando absorbidos, esos escapes generan (M - U_0) × 2^d códigos nuevos de largo (b0 + d).
```

```text
Ejemplo clásico de expansión de opcodes (análisis propio):
  Largo fijo L = 16 bits; direcciones/operandos de 4 bits (ej. 16 registros de 4 bits: R0..R15).
  Repertorio requerido:
    - 15 instrucciones de 3 operandos  (opcode + R1 + R2 + R3)
    - 14 instrucciones de 2 operandos  (opcode + R1 + R2)
    - 31 instrucciones de 1 operando   (opcode + R1)
    - 16 instrucciones de 0 operandos  (solo opcode)

  Verificación de partición exacta de 16 bits:
    1) Con 3 operandos quedan 16 - 3×4 = 4 bits para opcode (2^4 = 16 códigos: 0000..1111).
       Usamos 0000..1110 (15 códigos) para las 15 inst. de 3 operandos.
       Reservamos 1111 como ESCAPE al nivel de 2 operandos.
    2) El campo R1 (4 bits) se convierte en extensión de opcode: 1111 | ext(4) | R2(4) | R3(4).
       Hay 2^4 = 16 códigos (1111 0000 .. 1111 1111).
       Usamos 1111 0000 .. 1111 1101 (14 códigos) para las 14 inst. de 2 operandos.
       Reservamos 1111 1110 y 1111 1111 (2 códigos) como ESCAPE al nivel de 1 operando.
    3) El campo R2 (4 bits) se convierte en extensión: 1111 111X | ext(4) | R3(4).
       Hay 2 × 2^4 = 32 códigos.
       Usamos 31 códigos (1111 1110 0000 .. 1111 1111 1110) para las 31 inst. de 1 operando.
       Reservamos 1111 1111 1111 (1 código) como ESCAPE al nivel de 0 operandos.
    4) El campo R3 (4 bits) se convierte en extensión final: 1111 1111 1111 | ext(4).
       Hay 1 × 2^4 = 16 códigos (1111 1111 1111 0000 .. 1111 1111 1111 1111) -> exacto para 16 inst.!

  Comprobación aritmética de capacidad total (2^16 = 65536 patrones):
    15 × 2^12 + 14 × 2^8 + 31 × 2^4 + 16 × 2^0
    = 61440   +  3584    +  496     +  16
    = 65536 = 2^16  (ocupación del 100 %, cero desperdicio y cero ambigüedad)
```

---

---

## 5. Modos de direccionamiento y manejo de Entrada/Salida

> **Siglas de esta sección**
> - **AL / AX / BX / SI**: registros del 8086 (`AL` byte bajo de `AX`, `BX` base, `SI` índice fuente)
> - **DS / ES**: registros de segmento de datos y segmento extra en el 8086
> - **E/S** (*Input / Output*): entrada y salida
> - **EA** (*Effective Address*): dirección efectiva de un operando en memoria
> - **IN / OUT**: instrucciones de lectura y escritura de puertos de E/S aislada
> - **KB / MB** (*Kilobyte / Megabyte*): `2^10 B` y `2^20 B`
> - **RISC / CISC**: filosofías de repertorio reducido / complejo

> **Fuente (apuntes oficiales, clases y guía previa):** Basado en `T06_2025_apunte_cap13_arquitectura_von_neumann_v4.3a.pdf` (págs. PDF 5–6), `T06_2022_clase_12_maquina_logica_y_von_neumann.md` (`p022`–`p026`, `01:50:59–02:10:56`), `T06_2014_clase_13_arquitectura_von_neumann.md` (`p017`–`p021`, `01:25:51–01:46:01`) y `2026_guia_p2_02_maquina_logica_y_von_neumann.pdf` (págs. PDF 6 y 8).

### 5.1 Modos de direccionamiento oficiales y cálculo de dirección efectiva (`EA`)

El curso clasifica los modos de direccionamiento en **tres modos básicos** (con variantes a registro y a memoria) más su combinación (**indizado**):

| Modo | Dónde reside el operando | Qué contiene la instrucción | Ejemplo en 8086 |
|---|---|---|---|
| **Inmediato** | Dentro de la propia instrucción | El **valor constante** del operando | `MOV AX, 500` (`500` es inmediato) |
| **Directo a registro** | En un registro interno de la CPU | El **identificador del registro** | `MOV AX, BX` (ambos directo a registro) |
| **Directo a memoria** | En memoria principal | La **dirección efectiva (`EA`)** del operando | `MOV AL, [127]` (`[127]` directo a memoria) |
| **Indirecto por registro** | En memoria principal | El **identificador de un registro** que contiene la `EA` | `MOV AX, [BX]` (`[BX]` indirecto por registro) |
| **Indirecto por memoria** | En memoria principal | La dirección donde se guarda otra dirección (`EA`) | **No existe en 8086** (no se implementa en la práctica) |
| **Indizado (base + índice + desp.)** | En memoria principal | Registro(s) + constante sumados para formar `EA` | `MOV AL, [BX+SI+5]` (ideal para arreglos) |
| **Pila (implícito)** | En la pila apuntada por `SS:SP` | El registro a apilar/desapilar; `SP` es implícito | `PUSH AX` / `POP AX` |

```mermaid
flowchart LR
    I1["Inmediato: campo = Valor"] --> OP1["Operando = Valor directo"]
    I2["Directo a registro: campo = Reg"] --> R2["Banco de registros[Reg]"] --> OP2["Operando en registro"]
    I3["Directo a memoria: campo = Dir"] --> M3["Memoria[Dir]"] --> OP3["Operando en memoria"]
    I4["Indirecto por registro: campo = Reg"] --> R4["Reg contiene EA"] --> M4["Memoria[EA]"] --> OP4["Operando en memoria"]
    I5["Indizado: Base + Indice + Desp"] --> SUM5["Sumador: EA = BX + SI + 5"] --> M5["Memoria[EA]"] --> OP5["Elemento de arreglo"]
```

```text
Cálculo de dirección efectiva (EA) en modo indizado (ejemplo guía previa pág. 6):
  Supuesto dentro del segmento DS:
    BX = 1000h   ; dirección base (comienzo del arreglo)
    SI = 0020h   ; índice / desplazamiento variable dentro del arreglo
    Instrucción: MOV AL, [BX + SI + 5]
    EA = 1000h + 0020h + 0005h = 1025h
    AL <- M[1025h]

  Ventaja en bucles: incrementando SI en cada iteración, la misma instrucción recorre
  todo el arreglo sin necesidad de modificar el código binario en memoria.
```

> **Alerta de examen (foro de EVA en `2026_guia_p2_02_maquina_logica_y_von_neumann.pdf` pág. 8):**
> - **No confundir `MOV AX, BX` con `MOV AX, [BX]`:** sin corchetes el operando es el contenido de `BX`; con corchetes, `BX` guarda la dirección de memoria del operando.
> - **Regla de Intel 8086:** a lo sumo **un** operando por instrucción puede estar en memoria (es ilegal `MOV [BX], [SI]`).
> - **Lectura desalineada y *little-endian*:** si la memoria es direccionable al byte con `0000h = 10h`, `0001h = 20h` y `0002h = 30h`, leer una palabra en `0000h` devuelve `2010h`, y en `0001h` (dirección impar) en 8086 **sí se permite** y devuelve `3020h` (aunque con penalidad de 2 accesos de bus; otras arquitecturas lanzan excepción de alineación).

> **Modos adicionales en la literatura (bibliografía complementaria — Morris Mano, Cap. 8, Sec. 8-5, págs. 262–265 / PDF 281–284):**
> Además de los modos oficiales del curso, Morris Mano sistematiza el modo **autoincremento / autodecremento** (variante del indirecto por registro que incrementa o decrementa el puntero antes o después de acceder a memoria, ideal para recorrer tablas o implementar pilas) y el **modo relativo al `PC`** (`EA = PC + desplazamiento con signo`), que es exactamente el mecanismo usado por los saltos condicionales cortos del 8086.

### 5.2 Manejo de Entrada/Salida: espacio aislado frente a mapeado a memoria

| Criterio | E/S aislada (espacio propio) | E/S mapeada a memoria (espacio compartido) |
|---|---|---|
| **Cómo se accede** | Instrucciones dedicadas (`IN` y `OUT`) y línea de control propia que distingue E/S de RAM. | Mismas instrucciones de carga/almacenamiento (`LOAD`/`STORE` o `MOV`) sobre rangos de direcciones reservados. |
| **Espacio de direcciones** | Independiente (pueden existir la dirección `100h` de RAM y el puerto `100h` de E/S sin colisión). | Compartido con la memoria principal (resta direcciones disponibles a la RAM). |
| **Ventaja principal** | No consume direcciones del mapa de memoria principal. | No requiere instrucciones ni decodificadores especiales en el set de instrucciones. |
| **Quién lo usa** | Típico **CISC** (Intel 8086: `64K` puertos de E/S). | Típico **RISC** (mantiene el repertorio mínimo y uniforme). |

*(Nota histórica de Clase 12 (2022) `p026`: como el espacio de E/S aislado del 8086 tiene solo 64 KB y las tarjetas de video necesitaban más memoria, en la IBM PC original la memoria de video y el BIOS ROM se mapearon dentro del espacio de memoria de 1 MB, originando el clásico límite de **640 KB** disponibles para programas.)*

---

---

## 6. Unidad de Control: diseño cableado frente a diseño microprogramado

> **Siglas de esta sección**
> - **CISC / RISC**: filosofías de repertorio complejo / reducido
> - **Control Store**: memoria ROM interna de la UC que almacena el microprograma
> - **IR**: registro de instrucción
> - **ROM** (*Read Only Memory*): memoria de solo lectura
> - **UC**: unidad de control

> **Fuente (clases, apuntes y parciales):** Síntesis de `T06_2025_apunte_cap14_organizacion_cpu_v4.3b.pdf` (pág. PDF 8), `T06_2022_clase_13_cpu_instrucciones_y_registros.md` (`p019`–`p021`, `01:31:52–01:46:00`), `T06_2014_clase_14_cpu_1.md` (`p007`–`p009`, `00:34:00–00:45:00`), `T06_2014_clase_15_cpu_2.md` (`p003`, `00:10:19–00:15:10`), `2021_parcial_solucion.pdf` (Preg. 1, págs. PDF 1, 3), `2025_parcial_1_solucion.pdf` (Preg. 2, págs. PDF 1, 3) y `2026_guia_p2_03_organizacion_de_la_cpu.pdf` (pág. 6).

La Unidad de Control es una **máquina secuencial** encargada de recorrer el ciclo de instrucción activando las señales internas y externas en el orden correcto. Existen dos filosofías contrapuestas para diseñarla:

```mermaid
flowchart TD
    subgraph HARD["1. Unidad de Control Cableada"]
        H_IN["Entradas: IR, Flags (N, Z, C, V), Reloj, INT"] --> H_COMB["Logica combinacional minimizada y Flip-Flops de estado (Mealy)"]
        H_COMB --> H_OUT["Senales de control directas (1 ciclo por transicion)"]
    end
    subgraph MICRO["2. Unidad de Control Microprogramada"]
        M_IN["Entradas: IR, Flags (N, Z), Reloj"] --> M_SEQ["Micromaquina secuenciadora (MPC + Mmux)"]
        M_SEQ -->|"Direccion"| M_ROM["ROM interna: Control Store (microprogramas)"]
        M_ROM -->|"Palabra leida"| M_MIR["MIR (Registro de Microinstruccion)"]
        M_MIR --> M_OUT["Senales de control al datapath y proximo salto"]
    end
```

### 6.1 Comparación completa: lógica cableada vs. lógica microprogramada

| Aspecto | Lógica cableada (*Hardwired*) | Lógica microprogramada |
|---|---|---|
| **Cómo se construye** | Como cualquier circuito secuencial del curso: diagrama de estados completo de todas las instrucciones -> máquina de Mealy -> minimización (Karnaugh/síntesis) con compuertas y *flip-flops*. | Se aplica nuevamente el principio *divide y conquistarás* de Von Neumann: una micromáquina simple lee y ejecuta secuencialmente **microinstrucciones** guardadas en una ROM interna (*Control Store*). |
| **Representación de una instrucción** | Trayectoria fija de estados en el autómata cableado. | Un **microprograma** (secuencia de microinstrucciones en la ROM, con bifurcaciones según modos y banderas). |
| **Velocidad / Rendimiento** | **Óptima (más rápida):** las señales salen directamente de compuertas lógicas sin acceder a memoria de control. | **Más lenta:** cada paso requiere leer una microinstrucción desde la ROM de control y suele requerir más ciclos de reloj por instrucción compleja. |
| **Flexibilidad y mantenimiento** | **Muy baja:** agregar, corregir o optimizar una instrucción obliga a rehacer el diagrama de estados y toda la circuitería física. | **Muy alta:** modificar o ampliar el repertorio o corregir errores de diseño equivale a cambiar el contenido de la ROM (el microcódigo). |
| **Soporte a instrucciones complejas** | Complejidad de diseño explosiva cuando hay muchas instrucciones y modos. | **Natural y simple:** permite implementar fácilmente instrucciones complejas (copia/búsqueda en arreglos, multiplicación, etc.). |
| **Arquitectura asociada** | **RISC** (repertorio chico, largo fijo, pocos formatos). | **CISC** (ej. Intel desde 8080 y 8086, tendencia dominante hasta los años 80). |
| **Compromiso de ingeniería** | **Rendimiento** sobre flexibilidad. | **Flexibilidad y simplicidad de diseño** sobre velocidad pura. |

> **Anécdota industrial citada en Clase 13 (2022) (`p020`–`p021`, `01:36:57–01:46:00`):**
> El procesador **NEC V20** era binariamente compatible con el Intel 8088, pero sus ingenieros reescribieron un microprograma más eficiente en la ROM interna. Con la misma frecuencia de reloj y exactamente los mismos programas de usuario, el NEC V20 ejecutaba entre **25 % y 30 % más rápido**, demostrando cuánto incide la calidad del microprograma en el rendimiento de una CPU microprogramada.

> **Ejemplos históricos y técnicas de secuenciamiento (bibliografía complementaria — Morris Mano, Cap. 7, Sec. 7-1–7-2, págs. 215–220 / PDF 234–239; Bryant & O'Hallaron, Cap. 4, Sec. 4.1 y 4.3, págs. 391–392 y 420–424 / PDF 383–384 y 412–416):**
> - Morris Mano cita como ejemplos de control **cableado** a Intel 8085, Motorola 6802, Zilog Z80 y procesadores RISC, y de control **microprogramado** a Intel 8080, Motorola 68000 y arquitecturas CISC. Señala además la existencia de **microprogramación dinámica** (memoria de control escribible) y **subrutinas de microcódigo** (con registro/pila LIFO para reutilizar rutinas comunes, como el cálculo de dirección efectiva).
> - Por su parte, CS:APP (Cap. 4.1 y 4.3) muestra en la arquitectura didáctica Y86-64 (`SEQ`) cómo una organización tipo RISC se controla mediante lógica combinacional cableada (descrita en `HCL`) que decodifica `icode:ifun` en un solo ciclo.

---

---

## 7. Microprogramación horizontal frente a vertical y arquitectura de la UC microprogramada (MIC-1 / MAC-1)

> **Siglas de esta sección**
> - **AC**: registro acumulador de la MAC-1 (único registro totalmente visible)
> - **ADDD**: instrucción de suma directa a memoria en la MAC-1 (`AC <- AC + M[x]`)
> - **ADDR** (*Address*): campo de 8 bits de dirección de salto dentro del *Control Store*
> - **AMASK** (*Address Mask*): constante `0x0FFF` (extrae los 12 bits bajos de dirección)
> - **AMUX**: multiplexor que elige la entrada izquierda de la ALU (`A latch` o `MBR`)
> - **COND** (*Condition*): campo de 2 bits que define la condición de salto de la microinstrucción
> - **ENC** (*Enable C*): habilita la escritura del `Bus C` en el registro seleccionado por `C`
> - **MAC-1**: macroarquitectura (nivel ISA) implementada sobre la MIC-1
> - **MAL** (*Micro Assembly Language*): lenguaje microensamblador de Tanenbaum (**no evaluado en el 2.º parcial**)
> - **MIC-1**: microarquitectura didáctica de 16 bits de Tanenbaum (3.ª ed.)
> - **MIR** (*Micro Instruction Register*): registro que retiene la microinstrucción en ejecución
> - **Mmux** (*Micro-multiplexer*): multiplexor que elige `MPC + 1` o `ADDR`
> - **MPC** (*Micro Program Counter*): registro de 8 bits con la dirección de la próxima microinstrucción
> - **SH**: campo de 2 bits de control del desplazador (*Shifter*)
> - **SMASK** (*Stack/Short Mask*): constante `0x00FF` (extrae constante de 8 bits)

> **Fuente (apuntes, clases y Stallings):** `T06_2025_apunte_cap14_organizacion_cpu_v4.3b.pdf` (págs. PDF 4–15), `T06_2022_clase_13_cpu_instrucciones_y_registros.md` (`p012`–`p024`, `00:56:35–01:58:49`), `T06_2014_clase_15_cpu_2.md` (`p004`–`p011`, `00:15:23–00:55:41`), `2026_guia_p2_03_organizacion_de_la_cpu.pdf` (págs. 3–6, 8) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Sec. 16.1–16.3, págs. libro 587–608 / págs. PDF 610–631).

> [!WARNING]
> **Recordatorio clave de alcance (`Clase 13 (2022)`, `p024`, `01:57:17–01:58:49`):**
> **MAL (lenguaje microensamblador) NO se evalúa en el 2.º parcial.** En esta sección se presenta únicamente la arquitectura de la **MIC-1**, la estructura binaria de su microinstrucción de 32 bits, el secuenciamiento en la UC (`MPC`, `MIR`, `Mmux`) y una traza paso a paso de `ADDD x` usando nombres simbólicos de pasos para entender qué hace el hardware en cada ciclo.

### 7.1 Microprogramación horizontal frente a microprogramación vertical

Dentro de una UC microprogramada, las señales de control pueden almacenarse en la ROM de dos formas extremas (o en un punto intermedio):

| Criterio | Microprogramación Horizontal | Microprogramación Vertical | Caso MIC-1 (enfoque híbrido) |
|---|---|---|---|
| **Codificación de señales** | **Sin codificar:** 1 bit individual por cada señal o recurso posible (ej. 16 bits por bus para 16 registros). | **Codificada:** las señales mutuamente excluyentes se agrupan en códigos binarios (ej. 4 bits para elegir 1 de 16 registros). | **Mayormente vertical** en `A`, `B`, `C` (4 bits c/u), `ALU` (2 bits) y `SH` (2 bits); **horizontal** en `AMUX`, `MBR`, `MAR`, `RD`, `WR`, `ENC`. |
| **Ancho de palabra y tamaño de ROM** | Palabras muy anchas; consume mucha más memoria ROM. | Palabras cortas; ahorra valiosos bits de ROM (razón histórica de su uso). | Palabra fija de **32 bits** (22 bits de control + 10 bits de secuenciamiento). |
| **Lógica de decodificación** | Mínima o nula (los bits salen directo del `MIR` a los componentes). | Requiere decodificadores externos al `MIR` (por ejemplo, decodificadores `4 a 16`), lo que introduce retardo. | Decodificadores `4 a 16` para buses `A`, `B` y `C`, y `2 a 4` para `ALU`/`SH`. |
| **Paralelismo en 1 ciclo** | **Máximo:** permite activar múltiples registros o recursos independientes a la vez. | **Menor:** limita a activar un único elemento por grupo codificado en cada ciclo. | **Ejemplo de `Clase 13 (2022)` (`p023`):** borrar todos los registros en MIC-1 requiere 1 ciclo por registro (porque `C` está codificado en 4 bits); con `C` horizontal (16 bits) se borrarían todos en **1 ciclo**. |

*(Nota de bibliografía complementaria — Morris Mano, Cap. 7, Sec. 7-4, Fig. 7-7, págs. 233–234 / PDF 252–253: en su diseño microprogramado de ejemplo, Morris Mano agrupa las microoperaciones mutuamente excluyentes en tres campos codificados de 3 bits `F1`, `F2` y `F3`, cada uno conectado a un decodificador `3 × 8`, ilustrando exactamente el compromiso de la microprogramación vertical: ahorrar bits de ROM a costa del retardo de propagación en los decodificadores externos).*

### 7.2 Camino de datos de la MIC-1 (Tanenbaum, 3.ª edición)

```text
+-----------------------------------------------------------------------+
|                    BANCO DE 16 REGISTROS (16 bits)                    |
|  0000 PC      0100 TIR     1000 AMASK (0x0FFF)    1100 C  (aux. UC)   |
|  0001 AC      0101 0       1001 SMASK (0x00FF)    1101 D  (aux. UC)   |
|  0010 SP      0110 +1      1010 A     (aux. UC)   1110 E  (aux. UC)   |
|  0011 IR      0111 -1      1011 B     (aux. UC)   1111 F  (aux. UC)   |
+-------+-------------------------+-------------------------+-----------+
        ^                         | Bus A (4b: A3..A0)      | Bus B (4b: B3..B0)
        | Bus C (4b: C3..C0)      v                         v
        | (habilitado por ENC) +---------+               +---------+
        |                      | A latch | (L1 / T2)     | B latch | (L0 / T2)
        |                      +----+----+               +----+----+
        |                           |                         |---------+
        |                           v                         |         |
        |   +-----+            +--------+                     |         v
        |   | MBR |----------->|  AMUX  | (1 bit)             |     +-------+
        |   +-----+  (1=MBR)   +----+---+ (0=A latch)         |     |  MAR  | (M0)
        |     ^                     |                         |     +---+---+
        |     | (RD/WR)             v                         v         |
        |     |               +----------------------------------+      |
        |     |               |    ALU (2 bits: A+B, A&B, A, ~A) |      |
        |     |               +----------------+-----------------+      |
        |     |                                |----> N, Z (hacia UC)   |
        |     |                                v                        |
        |     |               +----------------------------------+      |
        |     |               | Shifter (2 bits: no, der, izq)   |      |
        |     |               +----------------+-----------------+      |
        |     |                                |                        |
        |     +--------------------------------+------------------------+
        +---------------------------------------------------------------+
                                      |                        |        |
                                      v                        v        v
                               Bus de Datos              RD / WR    Bus de Direcciones
```

- **Detalle de los 4 subciclos desfasados (`T1..T4`) (`T06_2025_apunte_cap14_organizacion_cpu_v4.3b.pdf` pág. PDF 10–11; `Clase 15 (2014)` `p007`):**
  La MIC-1 genera a partir del reloj maestro cuatro relojes de igual frecuencia desfasados `0°`, `90°`, `180°` y `270°` mediante líneas de retardo:
  1. **`T1`**: se carga el registro `MIR` con la microinstrucción leída del *Control Store*.
  2. **`T2`**: los registros elegidos por `A` y `B` se cargan en `A latch` y `B latch` (por eso `L0`/`L1` no ocupan bits en la microinstrucción).
  3. **`T3`**: operan `AMUX`, la `ALU`, el `Shifter` y se carga `MAR` si `M0 = 1`.
  4. **`T4`**: el resultado del `Bus C` se escribe en el registro destino (si `ENC = 1`), se carga `MBR` (si corresponde) y `Mmux` actualiza `MPC`.
- **Importante sobre banderas `N` y `Z`:** se calculan **a la salida de la ALU, antes del `Shifter`** (`Clase 15 (2014)`, `p007`, `00:30:30–00:35:33`).

### 7.3 Unidad de Control microprogramada y formato de 32 bits

```mermaid
flowchart LR
    MPC["MPC (8 bits)"] -->|"Direccion 0..255"| CS["Control Store ROM (256 x 32 bits)"]
    MPC --> INC["Increment (+1)"]
    CS -->|"Microinstruccion 32 bits"| MIR["MIR (Registro de Microinstruccion)"]
    MIR -->|"22 bits de control"| DP["Senales al camino de datos y memoria"]
    MIR -->|"ADDR (8 bits)"| MMUX["Mmux (Multiplexor 2x1)"]
    INC -->|"MPC + 1"| MMUX
    MIR -->|"COND (2 bits)"| LOGIC["Logica de microsecuenciamiento"]
    FLAGS["N, Z desde la ALU"] --> LOGIC
    LOGIC -->|"Selector de salto"| MMUX
    MMUX -->|"Proxima direccion"| MPC
```

```text
Formato de la microinstrucción de la MIC-1 (32 bits, MSB = bit 31 .. LSB = bit 0):
+------+------+-----+----+-----+-----+----+----+-----+------+------+------+----------+
| AMUX | COND | ALU | SH | MBR | MAR | RD | WR | ENC |  C   |  B   |  A   |   ADDR   |
+------+------+-----+----+-----+-----+----+----+-----+------+------+------+----------+
   1b     2b    2b    2b   1b    1b    1b   1b   1b    4b     4b     4b        8b
|<----------------- 22 bits de control ----------------->|<-- 10b secuenciamiento -->|
```

| Campo | Ancho | Codificación oficial (`T06_2025_apunte_cap14`, págs. PDF 9, 12 y `2026_guia_p2_03`, pág. 4) |
|---|---|---|
| **`AMUX`** | 1 bit | `0` = `A latch` · `1` = `MBR` *(ver nota de errata debajo)* |
| **`COND`** | 2 bits | `00` = siguiente (`MPC+1`) · `01` = saltar a `ADDR` si `N=1` · `10` = saltar si `Z=1` · `11` = saltar siempre |
| **`ALU`** | 2 bits | `00` = `A + B` · `01` = `A AND B` · `10` = `A` (identidad) · `11` = `NOT A` |
| **`SH`** | 2 bits | `00` = no desplaza · `01` = 1 bit derecha · `10` = 1 bit izquierda |
| **`MBR, MAR, RD, WR, ENC`** | 1 bit c/u | `1` activa cargar `MBR`, cargar `MAR`, leer RAM, escribir RAM y habilitar escritura en registro `C` |
| **`C`, `B`, `A`** | 4 bits c/u | Selector de 1 de los 16 registros (`0000=PC`, `0001=AC`, `0010=SP`, `0011=IR`, `0100=TIR`, `0101=0`, `0110=+1`, `0111=-1`, `1000=AMASK`, `1001=SMASK`, `1010..1111=A..F`) |
| **`ADDR`** | 8 bits | Dirección de salto dentro del *Control Store* (`0..255`, máximo `2^8 = 256` microinstrucciones) |

> **Nota técnica — Errata verificada en material original:**
> En `T06_2025_apunte_cap14_organizacion_cpu_v4.3b.pdf` (pág. PDF 6) el texto describe `X0` invertido (`0=MBR, 1=Bus A`), y en `2026_guia_p2_03_organizacion_de_la_cpu.pdf` (pág. 4) el ejemplo `mar:=pc; rd` deslizó un bit al agrupar nibbles (`0x00600000` en lugar de `0x00C00000`). **La tabla oficial del microprograma de Tanenbaum** (`T06_2025_apunte_cap14`, pág. PDF 12) confirma sin ambigüedad que **`AMUX = 0` selecciona `A latch` y `AMUX = 1` selecciona `MBR`**, y que `mar:=pc; rd` (con `ALU = 10`, identidad) codifica `0001 0000 1100 0000 ... = 0x10C00000` (o `0x00C00000` si `ALU = 00`).

```text
Ejemplos verificados de codificación binaria y hexadecimal (MSB -> LSB):

1) mar := pc; rd   (lleva PC por Bus B al MAR y comienza lectura; ALU=10 identidad)
   AMUX=0 | COND=00 | ALU=10 | SH=00 | MBR=0 MAR=1 RD=1 WR=0 ENC=0 | C=0000 | B=0000 | A=0000 | ADDR=00000000
   Nibbles: 0001 0000 1100 0000 0000 0000 0000 0000  =  0x10C00000

2) ir := mbr       (copia la palabra leída en MBR hacia IR a través de AMUX=1 y ALU=10)
   AMUX=1 | COND=00 | ALU=10 | SH=00 | MBR=0 MAR=0 RD=0 WR=0 ENC=1 | C=0011 | B=0000 | A=0000 | ADDR=00000000
   Nibbles: 1001 0000 0001 0011 0000 0000 0000 0000  =  0x90130000

3) pc := pc + 1    (incrementa PC usando la constante +1 en Bus B y PC en Bus A)
   AMUX=0 | COND=00 | ALU=00 | SH=00 | MBR=0 MAR=0 RD=0 WR=0 ENC=1 | C=0000 | B=0110 | A=0000 | ADDR=00000000
   Nibbles: 0000 0000 0001 0000 0110 0000 0000 0000  =  0x00106000

4) ac := mbr + ac; goto 0   (suma MBR + AC en ALU=00, guarda en AC y vuelve al fetch en MPC=0)
   AMUX=1 | COND=11 | ALU=00 | SH=00 | MBR=0 MAR=0 RD=0 WR=0 ENC=1 | C=0001 | B=0001 | A=0000 | ADDR=00000000
   Nibbles: 1110 0000 0001 0001 0001 0000 0000 0000  =  0xE0111000
```

### 7.4 Traza paso a paso de `ADDD x` (`AC <- AC + M[x]`) en la MIC-1

En la macroarquitectura **MAC-1** (16 bits), cada instrucción ocupa 1 palabra: los 4 bits altos (`15..12`) son el código de operación (`0010` para `ADDD`) y los 12 bits bajos (`11..0`) son la dirección `x`. Como el *Control Store* siempre inicia en `MPC = 0`, todas las instrucciones comparten el *Fetch* y regresan a `0` al terminar (`T06_2025_apunte_cap14_organizacion_cpu_v4.3b.pdf` págs. PDF 13–15; `2026_guia_p2_03_organizacion_de_la_cpu.pdf` págs. 5–6):

| `MPC` | Acción en el ciclo | Señales activas clave | Etapa del ciclo | Qué ocurre en el hardware |
|---:|---|---|---|---|
| `0` | `mar := pc; rd` | `MAR=1`, `RD=1`, `B=PC` | **Fetch** | `PC` va al `Bus B -> B latch -> MAR`; arranca la lectura de memoria. |
| `1` | `pc := pc + 1; rd` | `ENC=1`, `RD=1`, `A=+1`, `B=PC`, `C=PC`, `ALU=00` | **Fetch** | La RAM demora **2 ciclos**: mientras termina la lectura (`RD=1` sostenido), la ALU suma `PC + 1`. |
| `2` | `ir := mbr` | `AMUX=1`, `ALU=10`, `ENC=1`, `C=IR`, `COND=01` | **Fetch / Decode** | Carga la instrucción en `IR`. Como la ALU deja pasar el valor, la salida `N` inspecciona el bit 15 (`0` en `ADDD`). |
| `3` | `tir := lshift(ir + ir)` | `A=IR`, `B=IR`, `ALU=00`, `SH=10`, `ENC=1`, `C=TIR` | **Decode** | `IR + IR` corre 1 bit a la izquierda (expone bit 14 en `N=0`); `Shifter` corre otro bit (`TIR` queda con bit 13 al tope). |
| `4` | `tir := lshift(tir)` | `A=TIR`, `ALU=10`, `SH=10`, `ENC=1`, `C=TIR`, `COND=01` | **Decode** | Inspecciona bit 13 mediante `N` (es `1` en `0010`) y salta a `MPC = 11` (`ADDR=11`). |
| `11` | `alu := tir` | `A=TIR`, `ALU=10`, `ENC=0`, `COND=01` | **Decode** | Operación sin escritura (`ENC=0`) solo para mirar `N` (bit 12, que es `0` en `0010`); avanza secuencialmente a `12`. |
| `12` | `mar := ir; rd` | `A=IR`, `ALU=10`, `MAR=1`, `RD=1` *(nota)* | **Read** | `MAR` recibe la dirección de 12 bits de `IR` (los 4 bits altos se ignoran por ancho de bus de direcciones de 12 bits de MAC-1) e inicia lectura de `M[x]`. |
| `13` | `rd` | `RD=1` | **Read** | Segundo ciclo obligatorio para completar la lectura de `M[x]` hacia `MBR`. |
| `14` | `ac := mbr + ac; goto 0` | `AMUX=1`, `ALU=00`, `B=AC`, `C=AC`, `ENC=1`, `COND=11`, `ADDR=0` | **Execute** | Suma `MBR + AC`, guarda el resultado en `AC` y salta a `MPC = 0` para la siguiente instrucción. No hay etapa *Write* porque el destino es `AC`. |

- **Lección clave de parcial:** una lectura de memoria en MIC-1 tarda **2 ciclos de reloj**, por lo que `RD = 1` debe permanecer activo en **dos microinstrucciones consecutivas** (ej. pasos `0–1` y `12–13`), y la decodificación de MIC-1 se realiza desplazando `TIR` y chequeando `N` (una estrategia didáctica minimalista, no usada en CPUs comerciales, como enfatizó el docente en `Clase 13 (2022)`, `p022` y `Clase 16 (2014)`, `p001`).

---

---

## 8. Práctica integrada I: Práctico 6, Diapositivas y Taller 6 (2026)

> **Siglas de esta sección**
> - **ALU / CPU / UC**: unidad aritmético-lógica, unidad central de proceso y unidad de control
> - **C / Z / N**: banderas de acarreo (*Carry*), cero (*Zero*) y negativo (*Negative*)
> - **C2**: representación de enteros con signo en complemento a 2
> - **E/S**: entrada y salida
> - **IP / PC / IR / MAR / MBR**: puntero/contador de instrucciones, registro de instrucción, dirección y buffer de memoria
> - **MEM**: arreglo abstracto que representa la memoria principal
> - **RISC / CISC**: computadoras de repertorio reducido / complejo

> **Fuente:** Enunciados verificados en `MaterialEnEVAYOpenFING/Temario/09_Maquina_Logica_General/Practico06-2026.pdf` (págs. PDF 1–5) y `T06_2026_taller_06_formato_instrucciones.pdf` (págs. PDF 1–2); solución oficial de Ej. 1 en `T06_2026_diapo_practico_06_formato_instrucciones.pdf` (págs. PDF 5–24); soluciones de Ej. 2–5 del Práctico 6 y Taller 6 elaboradas por análisis propio verificado.

### 8.1 Preguntas teóricas — *Práctico 6 (2026) · Preguntas (a)–(d)*

- **(a) Propósito de `IP` e `IR`:** `IP` (*Instruction Pointer*, equivalente a `PC`) es un registro parcialmente visible que almacena la dirección en memoria de la **próxima instrucción** a ejecutar; `IR` (*Instruction Register*) es un registro invisible que almacena el **código binario de la instrucción en curso** mientras la UC la decodifica y ejecuta.
- **(b) Qué implica una arquitectura de $n$ bits:** determina el tamaño de los registros generales, el ancho del camino de datos (*data path* / operandos de la ALU), la palabra de memoria estándar y, en máquinas RISC, el largo de instrucción; **no** determina el largo de las instrucciones en CISC ni el ancho de las direcciones de memoria.
- **(c) Tres aspectos fundamentales de diseño RISC:** (1) repertorio reducido de instrucciones simples ejecutables en ~1 ciclo; (2) formato de instrucción de largo fijo y pocos subformatos; (3) arquitectura *load/store* (solo carga/almacenamiento acceden a memoria; la ALU opera entre registros) con muchos registros de uso general y control cableado.
- **(d) Etapas del ciclo de instrucción y registros en cada una:** **Fetch** (`PC`/`IP`, `MAR`, `MBR`, `IR`), **Decode** (`IR`), **Read** (`MAR`, `MBR`, registro interno/destino si hay operando en memoria), **Execute** (registros visibles/`AC`, `PS`/`FLAGS`, y `PC`/`IP` en saltos), **Write** (`MAR`, `MBR`, registro fuente si el destino es memoria).

---

### 8.2 Práctico 6 (2026) · Ejercicio 1 — *Solución oficial de `T06_2026_diapo_practico_06_formato_instrucciones.pdf` (págs. 5–24)*

Microprocesador RISC de 16 bits, 16 registros (`R00` a `R15`) y 16 instrucciones (`NOP`, `MOVI`, `MOVR`, `LOAD`, `SAVE`, `ADD`, `SUB`, `SHL`, `SHR`, `AND`, `OR`, `XOR`, `NOT`, `JMP`, `JC`, `JZ`), cargado desde `0x0000`, con memoria direccionable de a byte y palabra de 16 bits (cada instrucción ocupa 2 bytes).

```text
Parte (a) — Cálculos de bits y asignación (Diapositivas pág. 7 y pág. 22):
  i.   Largo de instrucción (RISC de 16 bits) = 16 bits (2 bytes)
  ii.  Bits por registro = log2(16) = 4 bits  -> R00 = 0000, R01 = 0001, ..., R15 = 1111
  iii. Bits de opcode    = log2(16) = 4 bits:
         NOP=0000  MOVI=0001  MOVR=0010  LOAD=0011  SAVE=0100  ADD=0101  SUB=0110  SHL=0111
         SHR=1000  AND=1001   OR=1010    XOR=1011   NOT=1100   JMP=1101  JC=1110   JZ=1111

Parte (a.iv–v) — Agrupación y subformatos de 16 bits (Diapositivas pág. 9):
  Grupo 1 (0 operandos): NOP
    | opcode (4b) | 0000 (4b) | 0000 (4b) | 0000 (4b) |
  Grupo 2 (1 registro):  JMP, JZ, JC
    | opcode (4b) | Reg1 (4b) | 0000 (4b) | 0000 (4b) |
  Grupo 3 (2 registros): MOVR, LOAD, SAVE, NOT
    | opcode (4b) | Reg1 (4b) | Reg2 (4b) | 0000 (4b) |
  Grupo 4 (3 registros): SUB, SHL, SHR, ADD, AND, OR, XOR
    | opcode (4b) | Reg1 (4b) | Reg2 (4b) | Reg3 (4b) |
  Grupo 5 (1 reg + inm): MOVI
    | opcode (4b) | Reg1 (4b) | Inmediato (8b)        |

Parte (b) — Inmediato en MOVI:
  Bits disponibles = 16 - 4 (opcode) - 4 (Reg1) = 8 bits
  Rango cargable   = 0x00 a 0xFF (0 a 255 sin signo; bits altos quedan en 0)
```

- **Parte (c) — Cargar `0xABCD` en `R01`:** como `MOVI` solo carga 8 bits, se carga la mitad alta (`0xAB`), se desplaza 8 bits a la izquierda y se combina con la mitad baja (`0xCD`) mediante `OR`:

```asm
    MOVI 0xAB, R01           ; R01 = 0x00AB
    MOVI 0x08, R00           ; R00 = 8 (cantidad de bits a desplazar)
    SHL  R01, R00, R01       ; R01 = 0xAB00
    MOVI 0xCD, R02           ; R02 = 0x00CD
    OR   R01, R02, R01       ; R01 = 0xABCD
```

- **Parte (d) — Programa en alto nivel** (*Diapositivas pág. 12*; con palabra de 16 bits y memoria al byte, el paso entre palabras consecutivas es `2`, recorriendo mientras `dir < hasta`):

```c
void Programa() {
    short dir = 0xABCD;
    short hasta = 0xEF00;
    short suma = 0;
    short resultado = 0;
    short paso = 2;          // 2 bytes por palabra (memoria direccionable al byte)
    do {
        suma = suma + MEM[dir];
        dir = dir + paso;
    } while (dir < hasta);
    resultado = suma << 1;   // multiplicación por 2
    resultado = resultado + suma;
    dir = 0x00FF;
    MEM[dir] = resultado;
}
```

- **Parte (e) — Programa en ensamblador** (*Diapositivas pág. 20*, direcciones de `0x00` a `0x2E`):

```asm
; R1=paso/const, R2=dir, R3=hasta/temp, R4=suma, R5=resultado, R6=MEM[dir], R7=dir_salto
    MOVI 0xAB, R2            ; 0x00: R2 = 0x00AB
    MOVI 0xCD, R3            ; 0x02: R3 = 0x00CD
    MOVI 0x08, R1            ; 0x04: R1 = 8 (SHL solo usa registros)
    SHL  R2, R1, R2          ; 0x06: R2 = 0xAB00
    OR   R2, R3, R2          ; 0x08: R2 = dir = 0xABCD
    MOVI 0xEF, R3            ; 0x0A: R3 = 0x00EF
    SHL  R3, R1, R3          ; 0x0C: R3 = hasta = 0xEF00
    XOR  R4, R4, R4          ; 0x0E: R4 = suma = 0
    XOR  R5, R5, R5          ; 0x10: R5 = resultado = 0
    MOVI 0x02, R1            ; 0x12: R1 = paso = 2 bytes
    MOVI 0x16, R7            ; 0x14: R7 = dirección de inicio del bucle (0x16)
loop_sum:                    ; 0x16: inicio del bucle do-while
    LOAD R2, R6              ; 0x16: R6 = MEM[dir]
    ADD  R4, R6, R4          ; 0x18: suma = suma + MEM[dir]
    ADD  R2, R1, R2          ; 0x1A: dir = dir + paso
    SUB  R2, R3, R15         ; 0x1C: calcula dir - hasta (activa C=1 si dir < hasta)
    JC   R7                  ; 0x1E: mientras dir < hasta, salta a 0x16
    MOVI 0x01, R1            ; 0x20: R1 = 1 para multiplicar por 2
    SHL  R4, R1, R5          ; 0x22: resultado = suma << 1 (2 * suma)
    ADD  R5, R4, R5          ; 0x24: resultado = 2 * suma + suma = 3 * suma
    MOVI 0xFF, R2            ; 0x26: R2 = 0x00FF
    SAVE R5, R2              ; 0x28: MEM[0x00FF] = resultado (SAVE Reg1, Reg2: Reg1->[Reg2])
    MOVI 0x2A, R7            ; 0x2A: dirección de bucle final (detención segura)
    XOR  R5, R5, R5          ; 0x2C: limpia R5 y deja Z = 1
    JZ   R7                  ; 0x2E: bucle infinito de fin de programa
```

*(Nota de verificación sobre `SAVE` en `0x28`: la tabla de la letra del Práctico 6 define `SAVE Reg1, Reg2` como "Guarda `Reg1` en la dirección apuntada por `Reg2`", por lo que el orden correcto es `SAVE R5, R2`; la diapositiva 20 muestra `SAVE R2, R5` por inversión tipográfica de sus dos operandos.)*

- **Parte (f) — Código de máquina de las primeras 7 instrucciones** (*Diapositivas pág. 24*):

```text
Dir.   Instrucción          opcode | Reg1 | campo2 | campo3  -> Binario (16 bits)     -> Hex
0x00   MOVI 0xAB, R2        0001   | 0010 | 1010     1011    -> 0001 0010 1010 1011   -> 0x12AB
0x02   MOVI 0xCD, R3        0001   | 0011 | 1100     1101    -> 0001 0011 1100 1101   -> 0x13CD
0x04   MOVI 0x08, R1        0001   | 0001 | 0000     1000    -> 0001 0001 0000 1000   -> 0x1108
0x06   SHL  R2, R1, R2      0111   | 0010 | 0001   | 0010    -> 0111 0010 0001 0010   -> 0x7212
0x08   OR   R2, R3, R2      1010   | 0010 | 0011   | 0010    -> 1010 0010 0011 0010   -> 0xA232
0x0A   MOVI 0xEF, R3        0001   | 0011 | 1110     1111    -> 0001 0011 1110 1111   -> 0x13EF
0x0C   SHL  R3, R1, R3      0111   | 0011 | 0001   | 0011    -> 0111 0011 0001 0011   -> 0x7313
```

---

### 8.3 Práctico 6 (2026) · Ejercicio 2 — *Formato de 16 bits, 8 registros y 16 instrucciones (Resolución propia)*

```text
Datos de diseño:
  - Largo fijo (RISC de 16 bits) = 16 bits
  - 8 registros (R0..R7)          => ceil(log2(8))  = 3 bits por registro (R0=000 .. R7=111)
  - 16 instrucciones              => ceil(log2(16)) = 4 bits de opcode    (0000 .. 1111)
  - Verificación del caso más exigente (JZ, JN, JMP con INM de 12 bits):
    4 (opcode) + 12 (INM con signo) = 16 bits (cabe exactamente sin necesidad de expandir opcode;
    si se quisiera añadir una 17.ª instrucción, habría que aplicar expansión de opcodes).

Subformatos (16 bits totales, bits sin uso en 0):
  Tipo A (0 operandos):       NOP
    | opcode(4) | 000000000000(12) |
  Tipo B (2 registros):       LOAD, STORE, NOT, CMP
    | opcode(4) | REG1(3) | REG2(3) | 000000(6) |
  Tipo C (3 registros):       ADD, SUB, AND, OR
    | opcode(4) | REG1(3) | REG2(3) | REG3(3) | 000(3) |
  Tipo D (2 regs + inm 4b):   SL, SR
    | opcode(4) | REG1(3) | INM(4)  | REG2(3) | 00(2) |
  Tipo E (inm 8b + 1 reg):    SETLO, SETHI
    | opcode(4) | INM(8)  | REG(3)  | 0(1) |
  Tipo F (inm 12b con signo): JZ, JN, JMP
    | opcode(4) | INM(12) |

Tabla de codificación asignada:
  NOP   = 0000 (Tipo A)    ADD = 0100 (Tipo C)    NOT = 1000 (Tipo B)    CMP = 1100 (Tipo B)
  LOAD  = 0001 (Tipo B)    SUB = 0101 (Tipo C)    SL  = 1001 (Tipo D)    JZ  = 1101 (Tipo F)
  STORE = 0010 (Tipo B)    AND = 0110 (Tipo C)    SR  = 1010 (Tipo D)    JN  = 1110 (Tipo F)
  SETLO = 0011 (Tipo E)    OR  = 0111 (Tipo C)    SETHI=1011 (Tipo E)    JMP = 1111 (Tipo F)
```

---

### 8.4 Práctico 6 (2026) · Ejercicio 3 — *Compilación de `BBinaria` en el ensamblador del Ej. 2 (Resolución propia)*

*(Nota sobre el modelo de memoria en Ej. 3: como `inf = 0x101`, `sup = 0x165`, `medio = (inf + sup) / 2` y `sup = medio - 1`, cada dirección referencia una **palabra de 16 bits**. Se asume que los saltos relativos `JZ`, `JN`, `JMP` cuentan desplazamientos desde la instrucción actual.)*

```asm
; Registros: R0=inf, R1=sup, R2=dato, R3=esta, R4=medio, R5=MEM[medio], R6=aux/1, R7=0x0166
    SETLO 0x01, R0           ; R0 = 0x0001 (parte baja de inf)
    SETHI 0x01, R0           ; R0 = inf = 0x0101
    SETLO 0x65, R1           ; R1 = 0x0065 (parte baja de sup)
    SETHI 0x01, R1           ; R1 = sup = 0x0165
    SETLO 0x00, R2           ; R2 = 0x0000
    SETHI 0x01, R2           ; R2 = 0x0100 (dirección de dato)
    LOAD  R2, R2             ; R2 = dato = MEM[0x0100]
    SUB   R3, R3, R3         ; R3 = esta = 0
    SETLO 0x01, R6           ; R6 = 1 (constante para sumar/restar 1)
    SETHI 0x00, R6           ; R6 = 0x0001
do_loop:                     ; inicio del ciclo do-while
    ADD   R0, R1, R4         ; R4 = inf + sup (<= 0x02CA, positivo sin signo/signo)
    SR    R4, 1, R4          ; R4 = medio = (inf + sup) / 2
    LOAD  R4, R5             ; R5 = MEM[medio]
    CMP   R2, R5             ; compara dato - MEM[medio] (actualiza Z y N)
    JZ    encontro           ; si dato == MEM[medio], salta (+6 inst.) a encontro
    JN    es_menor           ; si dato < MEM[medio], salta (+3 inst.) a es_menor
    ADD   R4, R6, R0         ; else: inf = medio + 1
    JMP   chequear_while     ; salta (+3 inst.) a chequear_while
es_menor:                    ; rama dato < MEM[medio]
    SUB   R4, R6, R1         ; sup = medio - 1
    JMP   chequear_while     ; salta (+1 inst.) a chequear_while -> sigue directo
encontro:                    ; rama dato == MEM[medio]
    SETLO 0x01, R3           ; esta = 1 (SETHI no hace falta: R3 ya tenía parte alta 0)
chequear_while:              ; evalúa !(esta || (inf > sup))
    CMP   R3, R6             ; compara esta - 1: si esta == 1, Z = 1
    JZ    escribir_res       ; si esta == 1, termina el bucle (+3 inst.)
    CMP   R1, R0             ; compara sup - inf: si inf > sup, sup - inf < 0 (N = 1)
    JN    escribir_res       ; si inf > sup, termina el bucle (+1 inst.) -> sigue o salta
    JMP   do_loop            ; continúa iterando (-15 inst.)
escribir_res:                ; escribe 'esta' (0 o 1) en MEM[0x0166]
    SETLO 0x66, R7           ; R7 = 0x0066
    SETHI 0x01, R7           ; R7 = 0x0166
    STORE R3, R7             ; MEM[0x0166] = esta (0 o 1)
```

---

### 8.5 Práctico 6 (2026) · Ejercicio 4 — *Selection sort en procesador de 32 bits (Resolución propia)*

Microprocesador de 32 bits, 16 registros (`R0..R15`), operando en memoria con `CARGARM Reg1, Reg2` (`Reg1 <- MEM[Reg2]`), `CARGARI Reg, INM`, `SALVAR Reg1, Reg2` (`MEM[Reg2] <- Reg1`), ALU con destino en **`Reg1`** (`SUMA`, `RESTA`, `SHIFTL`, `SHIFTR`, `AND`, `OR`), `NOT`, y saltos a registro `JUMP Reg`, `JE Reg`, `JG Reg`.

*(Nota sobre la letra: el enunciado oficial dice literalmente "JE salta si Z = 0 (jump equal) y JG salta si Z != 0 y N > 0 (jump greater)". En la convención estándar de banderas, igualdad corresponde a `Z = 1` y mayor estricto a `Z = 0` con signo positivo `N = 0`. En el código siguiente usamos `JG` con el significado semántico de "salta si `Reg1 > Reg2`" tras `RESTA`, y copiamos `0x100..0x109` hacia `0x10A..0x113` para ordenar *in-place* en el arreglo destino sin destruir el origen.)*

```c
// Parte (a) — Selection sort en alto nivel (10 palabras: 0x100..0x109 -> 0x10A..0x113)
void selectionSortCopia() {
    int i, j, maxIdx, fin, tmp;
    for (i = 0; i < 10; i++) {                 // copia arreglo original al destino
        MEM[0x10A + i] = MEM[0x100 + i];
    }
    for (fin = 0x113; fin > 0x10A; fin--) {    // coloca el mayor al final de cada subarreglo
        maxIdx = 0x10A;
        for (j = 0x10B; j <= fin; j++) {
            if (MEM[j] > MEM[maxIdx]) {
                maxIdx = j;
            }
        }
        tmp = MEM[fin];
        MEM[fin] = MEM[maxIdx];
        MEM[maxIdx] = tmp;
    }
}
```

```asm
; Parte (b) — Ensamblador (R0=uno, R1=src, R2=dst/fin, R3=lim, R4=tmp/val, R5=j, R6=maxIdx)
; R7=maxVal, R8=cmp, R9..R12=direcciones de salto
    CARGARI R0, 0x01         ; R0 = 1 (constante incremento/decremento)
    CARGARI R1, 0x100        ; R1 = origen 0x100
    CARGARI R2, 0x10A        ; R2 = destino 0x10A
    CARGARI R3, 0x10A        ; R3 = límite de copia (0x10A)
    CARGARI R9, loop_copia   ; R9 = dirección de loop_copia
    CARGARI R10, fin_copia   ; R10 = dirección de fin_copia
loop_copia:                  ; copia 10 palabras de 0x100..0x109 a 0x10A..0x113
    CARGARM R4, R1           ; R4 = MEM[R1]
    SALVAR  R4, R2           ; MEM[R2] = R4
    SUMA    R1, R0           ; R1 = R1 + 1
    SUMA    R2, R0           ; R2 = R2 + 1
    CARGARI R8, 0x00         ; prepara copia de R1 para comparar
    SUMA    R8, R1           ; R8 = R1
    RESTA   R8, R3           ; R8 = R1 - 0x10A
    JE      R10              ; si R1 == 0x10A, termina copia
    JUMP    R9               ; continúa copiando
fin_copia:                   ; inicia ordenación desde fin = 0x113 hasta 0x10B
    CARGARI R2, 0x113        ; R2 = fin = 0x113
    CARGARI R3, 0x10A        ; R3 = base = 0x10A
    CARGARI R9, loop_ext     ; R9 = loop_ext
    CARGARI R10, loop_int    ; R10 = loop_int
    CARGARI R11, swap_max    ; R11 = swap_max
    CARGARI R12, es_mayor    ; R12 = es_mayor
    CARGARI R13, sig_j       ; R13 = sig_j
    CARGARI R14, fin_sort    ; R14 = fin_sort
loop_ext:                    ; mientras fin > 0x10A
    CARGARI R8, 0x00         ; limpia R8
    SUMA    R8, R2           ; R8 = fin
    RESTA   R8, R3           ; R8 = fin - 0x10A
    JE      R14              ; si fin == 0x10A, arreglo ordenado
    CARGARI R6, 0x10A        ; maxIdx = 0x10A
    CARGARM R7, R6           ; maxVal = MEM[0x10A]
    CARGARI R5, 0x10B        ; j = 0x10B
loop_int:                    ; recorre j desde 0x10B hasta fin
    CARGARI R8, 0x00         ; limpia R8
    SUMA    R8, R5           ; R8 = j
    RESTA   R8, R2           ; R8 = j - fin
    JG      R11              ; si j > fin, sale a swap_max
    CARGARM R4, R5           ; R4 = MEM[j]
    CARGARI R8, 0x00         ; limpia R8
    SUMA    R8, R4           ; R8 = MEM[j]
    RESTA   R8, R7           ; R8 = MEM[j] - maxVal
    JG      R12              ; si MEM[j] > maxVal, actualiza máximo
    JUMP    R13              ; si no, pasa a sig_j
es_mayor:                    ; actualiza máximo encontrado
    CARGARI R6, 0x00         ; limpia R6
    SUMA    R6, R5           ; maxIdx = j
    CARGARI R7, 0x00         ; limpia R7
    SUMA    R7, R4           ; maxVal = MEM[j]
sig_j:                       ; incrementa j y repite bucle interno
    SUMA    R5, R0           ; j = j + 1
    JUMP    R10              ; vuelve a loop_int
swap_max:                    ; intercambia MEM[fin] con MEM[maxIdx]
    CARGARM R4, R2           ; tmp = MEM[fin]
    SALVAR  R7, R2           ; MEM[fin] = maxVal
    SALVAR  R4, R6           ; MEM[maxIdx] = tmp
    RESTA   R2, R0           ; fin = fin - 1
    JUMP    R9               ; vuelve a loop_ext
fin_sort:                    ; fin del programa
    NOP                      ; no operación
```

---

### 8.6 Práctico 6 (2026) · Ejercicio 5 — *Suma y máximo vía puertos de E/S (Resolución propia)*

*(Convención aplicada según la letra: las instrucciones de dos registros guardan el resultado en el **segundo registro**; `OUT RegDato, RegPuerto` escribe `RegDato` en el puerto apuntado por `RegPuerto`, e `IN RegPuerto, RegDato` lee del puerto `RegPuerto` hacia `RegDato`. Como se leen 16 datos desde `0x0100` y se escriben suma y máximo en `0x0110` y `0x0111`, cada dirección almacena un dato de 16 bits en `0x0100..0x010F`.)*

```c
// Parte (a) — Alto nivel con puertos LEER_MEM1/2 y ESCRIBIR_MEM1/2
void sumaYMaximo() {
    unsigned short dir = 0x0100;
    unsigned short suma = 0;
    unsigned short max = 0;
    unsigned short val;
    for (int i = 0; i < 16; i++) {
        OUT(LEER_MEM1, dir);
        val = IN(LEER_MEM2);
        suma = suma + val;
        if (i == 0 || val > max) {
            max = val;
        }
        dir = dir + 1;
    }
    OUT(ESCRIBIR_MEM1, 0x0110); OUT(ESCRIBIR_MEM2, suma);
    OUT(ESCRIBIR_MEM1, 0x0111); OUT(ESCRIBIR_MEM2, max);
}
```

```asm
; Parte (b) — Ensamblador (R1=dir, R2=cont, R3=suma, R4=max, R5=val, R6=puerto, R7=aux)
    MVINM #0x0100, R1        ; R1 = dir = 0x0100
    MVINM #16, R2            ; R2 = contador = 16 iteraciones
    MVINM #0, R3             ; R3 = suma = 0
    MVINM #LEER_MEM1, R6     ; R6 = dirección puerto LEER_MEM1
    OUT   R1, R6             ; envía primera dirección 0x0100
    MVINM #LEER_MEM2, R6     ; R6 = dirección puerto LEER_MEM2
    IN    R6, R4             ; lee primer dato en R4 (inicializa max = MEM[0x0100])
    ADD   R4, R3             ; suma = MEM[0x0100]
    MVINM #1, R7             ; R7 = 1
    ADD   R7, R1             ; dir = 0x0101
    SUB   R7, R2             ; cont = 15 restantes (nota: R2 = R2 - R7)
loop_io:                     ; procesa los 15 elementos restantes (0x0101..0x010F)
    MVINM #LEER_MEM1, R6     ; R6 = puerto LEER_MEM1
    OUT   R1, R6             ; solicita lectura de dir
    MVINM #LEER_MEM2, R6     ; R6 = puerto LEER_MEM2
    IN    R6, R5             ; R5 = val = MEM[dir]
    ADD   R5, R3             ; suma = suma + val
    MVREG R4, R7             ; R7 = copia de max actual
    SUB   R5, R7             ; R7 = max - val (genera préstamo C=1 si max < val)
    JMPC  nuevo_max          ; si val > max (C=1), actualiza max
    JMP   avanzar_io         ; si no, conserva max
nuevo_max:                   ; actualiza máximo
    MVREG R5, R4             ; max = val
avanzar_io:                  ; avanza dirección y decrementa contador
    MVINM #1, R7             ; R7 = 1
    ADD   R7, R1             ; dir = dir + 1
    SUB   R7, R2             ; cont = cont - 1 (activa Z=1 cuando llega a 0)
    JMPZ  escribir_io        ; si cont == 0, termina bucle
    JMP   loop_io            ; si cont > 0, siguiente elemento
escribir_io:                 ; escribe suma en 0x0110 y max en 0x0111
    MVINM #ESCRIBIR_MEM1, R6 ; R6 = puerto ESCRIBIR_MEM1
    MVINM #0x0110, R1        ; R1 = 0x0110
    OUT   R1, R6             ; fija dirección 0x0110
    MVINM #ESCRIBIR_MEM2, R6 ; R6 = puerto ESCRIBIR_MEM2
    OUT   R3, R6             ; escribe suma en MEM[0x0110]
    MVINM #ESCRIBIR_MEM1, R6 ; R6 = puerto ESCRIBIR_MEM1
    MVINM #0x0111, R1        ; R1 = 0x0111
    OUT   R1, R6             ; fija dirección 0x0111
    MVINM #ESCRIBIR_MEM2, R6 ; R6 = puerto ESCRIBIR_MEM2
    OUT   R4, R6             ; escribe max en MEM[0x0111]
```

---

### 8.7 Taller 6 (2026) · Ejercicios 1 y 2 — *CPU de 8 bits, problema de `MVI` y expansión de opcodes (Resolución propia)*

**Ejercicio 1 (a)–(d):**
- **(a) Ventajas y desventajas:** RISC ofrece decodificación simple, control cableado rápido, facilidad de *pipeline* y menor complejidad física, a costa de programas más largos y mayor trabajo del compilador. CISC ofrece código más compacto y cercano al alto nivel, a costa de hardware y decodificación complejos y ciclos más largos.
- **(b) Modos:** Inmediato (valor constante en la instrucción); Directo (dirección del operando en registro o en memoria); Indirecto (la instrucción indica dónde está la dirección del operando, típicamente en un registro).
- **(c) Harvard vs Von Neumann:** Harvard separa físicamente la memoria de programa y la de datos con buses independientes (permite accesos simultáneos); Von Neumann usa una memoria y bus únicos.
- **(d) Largo del código compilado:** El código **RISC** suele tener **más instrucciones** porque solo `LOAD`/`STORE` tocan memoria y las operaciones aritméticas tienen operandos limitados a registros.

**Ejercicio 2:** CPU de 8 bits, 4 registros (`A=00, B=01, C=10, D=11`), 8 instrucciones (`NOP`, `LD`, `ST`, `MVI`, `MVR`, `NOT`, `AND`, `ADD`), inmediato `I` de 8 bits.

```text
(a) Formato CISC (largo variable: 1 byte o 2 bytes):
    Bits de registro = log2(4) = 2 bits; bits de opcode = log2(8) = 3 bits.
    - 1 byte (8 bits):
        NOP:          000 | 00000
        NOT R:        001 | R(2) | 000
        LD/ST/MVR/AND/ADD: opcode(3) | R1(2) | R2(2) | 0(1)   (opcodes 010..110)
    - 2 bytes (16 bits):
        MVI I, R:     111 | R(2) | 000  [byte 1]  +  I(8 bits) [byte 2]

(b) Formato RISC inicial (largo fijo = 8 bits):
    i. Problema de MVI I, R:
       opcode(3) + R(2) + I(8) = 13 bits > 8 bits disponibles!
       En formato de 8 bits con opcode de 3 bits y R de 2 bits, solo quedan 8 - 3 - 2 = 3 bits para I.

    ii. Dos variantes de solución preservando RISC (8 bits fijos, load/store, capacidad completa):
      * Variante 1 (sin agregar instrucciones, inmediato de 3 bits):
        MVI pasa a cargar un inmediato de 3 bits (0..7): | 111 | R(2) | inm(3) |.
        ¿Cómo cargar cualquier I de 8 bits? Cargando grupos de 3 bits y desplazando a izquierda
        mediante ADD A, A (que equivale a A <- 2*A, desplazando 1 bit a la izquierda) y sumando
        con ADD. Mantiene exactamente 8 instrucciones, pero requiere hasta ~10 instrucciones
        para construir un byte arbitrario.

      * Variante 2 (expansión de opcodes + MVILO / MVIHI de 4 bits sobre A o B):
        Aplicamos expansión de códigos de operación en 8 bits para reemplazar MVI por dos
        instrucciones de nibble: MVILO inm4, R y MVIHI inm4, R (con R en {A=0, B=1}):
          - 5 inst. de 2 regs (4 bits opcode):
              0000 | R1(2) | R2(2)  = LD  R1, R2      0011 | R1(2) | R2(2) = AND R1, R2
              0001 | R1(2) | R2(2)  = ST  R1, R2      0100 | R1(2) | R2(2) = ADD R1, R2
              0010 | R1(2) | R2(2)  = MVR R1, R2
          - 2 inst. de 0/1 reg usando prefijo de escape 0101 (6 bits opcode):
              0101 00 | 00          = NOP
              0101 01 | R(2)        = NOT R
          - 2 inst. de inmediato de 4 bits (3 bits opcode: prefijos 100 y 101 libres):
              100 | sel(1) | inm(4) = MVILO inm4, R   (sel=0 -> A, sel=1 -> B; nibble bajo)
              101 | sel(1) | inm(4) = MVIHI inm4, R   (sel=0 -> A, sel=1 -> B; nibble alto)
        (Las instrucciones MVILO/MVIHI dejan intacto el otro nibble del registro elegido.)

    iii. Comparación:
      - Inmediato disponible: 3 bits (Variante 1) vs 4 bits (Variante 2).
      - Instrucciones para cargar 8 bits arbitrarios: ~8–11 inst. (Variante 1) vs 2 inst. (Variante 2).
      - Impacto en el repertorio y código: Variante 1 no cambia opcodes pero alarga mucho el código;
        Variante 2 requiere decodificar opcodes expandidos (4/6/3 bits) pero produce código compacto.
```

- **Parte (c) y (d) — Programa `MEM[0x71] = 65 - MEM[0x70]` en C2 (Variante 2) y código de máquina de las primeras 5 instrucciones:**
  *(En complemento a 2 de 8 bits: `65 - x = 65 + (~x + 1)` donde `65 = 0x41`.)*

```asm
; Registros: A=00, B=01, C=10, D=11 (ADD/AND acumulan en A; NOT R sobreescribe R)
    MVIHI 0x7, B             ; 1) B = 0x7? (nibble alto = 7)
    MVILO 0x0, B             ; 2) B = 0x70 (dirección fuente)
    LD    C, B               ; 3) C = MEM[0x70]
    NOT   C                  ; 4) C = ~MEM[0x70]
    MVIHI 0x0, A             ; 5) A = 0x0? (limpia nibble alto)
    MVILO 0x1, A             ; 6) A = 0x01
    ADD   A, C               ; 7) A = 1 + ~MEM[0x70] = -MEM[0x70] en C2
    MVR   A, D               ; 8) D = -MEM[0x70]
    MVIHI 0x4, A             ; 9) A = 0x4?
    MVILO 0x1, A             ; 10) A = 0x41 = 65
    ADD   A, D               ; 11) A = 65 - MEM[0x70]
    MVIHI 0x7, B             ; 12) B = 0x7?
    MVILO 0x1, B             ; 13) B = 0x71 (dirección destino)
    ST    A, B               ; 14) MEM[0x71] = 65 - MEM[0x70]
```

```text
Parte (d) — Código de máquina de las primeras 5 instrucciones:
  1) MVIHI 0x7, B  ->  101 | 1 | 0111   = 1011 0111  (0xB7)
  2) MVILO 0x0, B  ->  100 | 1 | 0000   = 1001 0000  (0x90)
  3) LD    C, B    ->  0000 | 10 | 01   = 0000 1001  (0x09)
  4) NOT   C       ->  0101 01 | 10     = 0101 0110  (0x56)
  5) MVIHI 0x0, A  ->  101 | 0 | 0000   = 1010 0000  (0xA0)
```

---

---

## 9. Práctica integrada II: Parciales 2012–2021 y expansión de *opcodes*

> **Siglas de esta sección**
> - **AX / BX / DL / DS / ES**: registros de datos y segmento del 8086
> - **CISC / RISC**: computadoras de conjunto de instrucciones complejo / reducido
> - **CPU**: unidad central de proceso
> - **E/S**: entrada y salida
> - **UC**: unidad de control

> **Fuente:** Preguntas y soluciones oficiales verificadas en `2012_parcial_solucion.pdf` (págs. PDF 1 y 4), `2014_parcial_solucion.pdf` (págs. PDF 1 y 3–4), `2018_parcial_solucion.pdf` (pág. PDF 1), `2020_parcial_solucion.pdf` (pág. PDF 3), `2021_parcial_solucion.pdf` (págs. PDF 2 y 4–5) y `2026_guia_p2_02_maquina_logica_y_von_neumann.pdf` (págs. PDF 7–8); ejercicio de expansión de *opcodes* de análisis propio sobre `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Cap. 11, pág. PDF 437).

### 9.1 *Parcial 2012 · Pregunta 5* (`2012_parcial_solucion.pdf` págs. PDF 1 y 4)

**Enunciado:** Explique qué realizan las siguientes instrucciones en Assembler 8086 e indique los modos de direccionamiento de cada operando: `cmp byte ptr ES:[BX], 0`, `pop AX`, `mov DL, DS:[0x30]`.

- `cmp byte ptr ES:[BX], 0`: resta `0` al byte ubicado en la dirección física `ES × 16 + BX` y actualiza `FLAGS` sin guardar resultado. Modos: `ES:[BX]` es **indirecto por registro**; `0` es **inmediato**.
- `pop AX`: lee la palabra de 16 bits ubicada en `SS × 16 + SP`, la carga en `AX` e incrementa `SP` en 2. Modo del operando explícito `AX`: **directo a registro** (la pila usa `SP` de forma **implícita**).
- `mov DL, DS:[0x30]`: copia en `DL` el byte ubicado en la dirección física `DS × 16 + 0x30`. Modos: `DL` es **directo a registro**; `[0x30]` es **directo a memoria**.

### 9.2 *Parcial 2014 · Pregunta 4* (`2014_parcial_solucion.pdf` págs. PDF 1 y 3–4)

**Enunciado:** Describa los modos de direccionamiento y dé un ejemplo en 8086 de cada uno.

- **Inmediato:** el valor del operando está en la instrucción (`MOV AX, 500` -> `500` inmediato, `AX` directo a registro).
- **Directo:** la dirección del operando está en la instrucción; puede ser **directo a registro** (`MOV AX, BX`) o **directo a memoria** (`MOV AL, [384]`).
- **Indirecto:** en la instrucción está la dirección del lugar que contiene la dirección del operando; **indirecto por registro** (`MOV AL, [BX+SI]`, o `MOV AX, [BX]`), e **indirecto por memoria** (no se implementa en arquitecturas prácticas / no existe en 8086).

### 9.3 *Parcial 2018 · Pregunta 1* (`2018_parcial_solucion.pdf` pág. PDF 1)

**Enunciado:** Compare los estilos de diseño CISC y RISC aplicados en tres de los elementos que caracterizan a una arquitectura Von Neumann.

1. **Set de instrucciones:** CISC posee un conjunto muy amplio y complejo; RISC tiene un conjunto reducido de operaciones simples.
2. **Formato de instrucción:** CISC emplea codificación de largo variable; RISC usa largo fijo.
3. **Set de registros:** CISC suele ofrecer pocos registros con funciones específicas ("con personalidad"); RISC provee muchos registros uniformes de uso general. *(También válido: modos de direccionamiento o manejo de E/S.)*

### 9.4 *Parcial 2020 · Pregunta 5* (`2020_parcial_solucion.pdf` pág. PDF 3)

**Enunciado:** Indique tres diferencias entre la arquitectura 8086 y la propuesta en el laboratorio del curso 2020 (arquitectura RISC simple).

- Mayor cantidad de instrucciones (y algunas complejas); formato de instrucción de largo variable; registros con personalidad; más modos de direccionamiento (y operandos en memoria en instrucciones aritméticas); espacio de E/S aislado (`IN`/`OUT`); manejo de interrupciones vectorizado con salvado de banderas.

### 9.5 *Parcial 2021 · Pregunta 4* (`2021_parcial_solucion.pdf` págs. PDF 2 y 4–5)

**Enunciado:** Dos procesadores diferentes (`CPU1` y `CPU2`) implementan la misma caracterización de arquitectura Von Neumann. Indique V/F y justifique: *(a)* Un programa compilado y ensamblado para `CPU1` corre en binario en `CPU2`. *(b)* La ejecución de un programa compilado para ambas durará la misma cantidad de ciclos de reloj.

- **(a) Verdadero:** la caracterización Von Neumann (set de instrucciones, formato, registros, modos, E/S e interrupciones) constituye la interfaz hardware–software; al coincidir en ambos, el lenguaje de máquina binario es idéntico y compatible.
- **(b) Falso:** la caracterización no determina la **organización interna**; una CPU puede tener *pipeline*, unidad de control cableada frente a microprogramada, cachés o ciclos de instrucción distintos, alterando los ciclos de reloj requeridos.

### 9.6 Ejercicio integrador de expansión de *opcodes* — *Análisis propio (basado en Stallings Cap. 11)*

**Consigna:** Una CPU tiene instrucciones de largo fijo de **16 bits**, memoria direccionable de **64 palabras** (direcciones de 6 bits) y necesita codificar:
- **3 instrucciones** de 2 direcciones de memoria (`OP dir1, dir2`),
- **58 instrucciones** de 1 dirección de memoria (`OP dir1`),
- **32 instrucciones** de 0 direcciones (`OP`).

¿Es posible codificar todo el repertorio en 16 bits sin ambigüedad? Diseñe la partición de códigos.

```text
Análisis paso a paso (L = 16 bits, tamaño de dirección = log2(64) = 6 bits):
  1) Nivel de 2 direcciones (2 × 6 = 12 bits de operandos):
     Bits libres para opcode base = 16 - 12 = 4 bits (2^4 = 16 códigos: 0000..1111).
     Asignamos 3 códigos (0000, 0001, 0010) a las 3 instrucciones de 2 direcciones.
     Quedan 16 - 3 = 13 códigos de 4 bits (0011..1111) como prefijos de ESCAPE.

  2) Nivel de 1 dirección (1 × 6 = 6 bits de operando):
     De los 13 prefijos libres, cada uno se extiende con el campo dir1 (6 bits) -> 13 × 2^6?
     Cuidado: ¡13 códigos × 2^6 = 832 códigos! Es muchísimo más que 58.
     Solo necesitamos 1 código de escape de 4 bits (ej. 0011) para generar 2^6 = 64 códigos!
     Con el escape 0011 + ext(6 bits):
       - Usamos 58 códigos (0011 000000 .. 0011 111001) para las 58 inst. de 1 dirección.
       - Quedan 64 - 58 = 6 códigos de 10 bits libres (0011 111010 .. 0011 111111).
     Además siguen libres los otros 12 códigos de 4 bits (0100..1111)!

  3) Nivel de 0 direcciones (0 bits de operando):
     Basta usar uno solo de los 6 códigos de 10 bits libres (ej. 0011 111010) seguido de 6 bits
     de extensión (2^6 = 64 códigos), tomando 32 de ellos (0011 111010 000000 .. 0011 111010 011111).

  4) Verificación matemática de ocupación total (sobre 2^16 = 65536):
     3 × 2^12 + 58 × 2^6 + 32 × 2^0 = 12288 + 3712 + 32 = 16032 <= 65536  (¡Sobra ~75 % del espacio!)
```

---

---

## 10. Ejercicios y preguntas resueltas de parciales, exámenes y talleres

> **Siglas de esta sección**
> - **AMASK**: máscara constante `0x0FFF` (12 bits bajos)
> - **ISA / CPU / UC / ALU**: arquitectura del repertorio, unidad central de proceso, unidad de control y unidad aritmético-lógica
> - **MAL**: lenguaje microensamblador (solo en ejercicio ilustrativo histórico de 2014)
> - **MIC-1 / MAC-1**: microarquitectura y macroarquitectura didácticas de Tanenbaum
> - **PC / IR / MAR / MBR / SP**: contador de programa, registro de instrucción, registro de dirección de memoria, registro intermedio de memoria y puntero de pila

### 10.1 Preguntas teóricas de parciales y exámenes oficiales

> **Fuente:** `2021_parcial_solucion.pdf` (págs. PDF 1–5), `2019_parcial_solucion.pdf` (pág. PDF 1), `2024_parcial_1_solucion.pdf` (págs. PDF 1, 4–5), `2025_parcial_1_solucion.pdf` (págs. PDF 1, 3), `2014_parcial_solucion.pdf` (págs. PDF 1, 3–4), `2024_taller_preparacion_parcial_1.pdf` (pág. PDF 1) y `2024_12_examen_solucion.pdf` (págs. PDF 1, 3).

1. **¿Qué tipo de circuito es la Unidad de Control de una CPU y qué acciones realiza? Describa los estilos de diseño vistos en el curso.** — *Parcial 2021 · Pregunta 1* (`2021_parcial_solucion.pdf`, págs. PDF 1, 3)
   - **Respuesta:** La UC es una **máquina secuencial**. Su función es ejecutar el **ciclo de instrucción**: una secuencia ordenada de acciones que interconecta los distintos subsistemas de la CPU para buscar cada instrucción, decodificarla, leer sus operandos, aplicar la operación en la ALU y guardar el resultado. Los dos estilos vistos son:
     - **Control cableado:** se diseña la UC directamente como un circuito secuencial clásico (máquina de estados de Mealy minimizada). Es muy rápido, pero poco flexible ante cambios en el repertorio.
     - **Microprogramación:** se implementa la UC mediante una máquina secuencial más simple que ejecuta **microprogramas** almacenados en una memoria interna (`ROM`), donde cada microinstrucción fija los valores de las señales de control del ciclo. Es más flexible y fácil de modificar, pero penaliza la velocidad por el acceso a la ROM.

2. **Considere dos procesadores diferentes (`CPU1` y `CPU2`) que implementan una misma caracterización de arquitectura Von Neumann. Indique si es verdadero o falso y justifique:** — *Parcial 2021 · Pregunta 4* (`2021_parcial_solucion.pdf`, págs. PDF 2, 4–5)
   - *Afirmación 1: "Para todo programa en alto nivel que se compila y ensambla para la CPU1, el mismo código binario también puede ejecutarse en la CPU2."*
     **Verdadero.** La caracterización Von Neumann (set de instrucciones, formato de instrucción, set de registros visibles, modos de direccionamiento, E/S e interrupciones) define la interfaz hardware/software (`ISA`). Compartir la misma caracterización garantiza compatibilidad binaria.
   - *Afirmación 2: "Si el programa se compila y ensambla para CPU1 y para CPU2, su ejecución en ambas durará la misma cantidad de ciclos de reloj."*
     **Falso.** La caracterización Von Neumann fija qué hace la máquina a nivel visible, pero no su **organización interna**. Una CPU puede tener *pipeline* y la otra no, usar ciclos de instrucción distintos, distinto ancho de buses internos, o implementar la UC cableada frente a microprogramada, cambiando la cantidad de ciclos de reloj necesarios.

3. **Explique qué son los registros visibles y los invisibles. Mencione cinco registros visibles del procesador 8086.** — *Parcial 2019 · Pregunta 1* (`2019_parcial_solucion.pdf`, pág. PDF 1)
   - **Respuesta:** Los **registros visibles** son aquellos disponibles para el programador de bajo nivel, que pueden emplearse explícitamente como operandos en las instrucciones. Los **registros invisibles** son auxiliares internos de la CPU empleados por la UC para el ciclo de instrucción (`IR`, `MAR`, `MBR`), no accesibles ni conocidos por el programador. Cinco registros visibles del 8086: `AX`, `BX`, `CX`, `DX`, `SI` (también son válidos `DI`, `BP`, `SP` y los de segmento).

4. **Indique los tres componentes principales de una CPU y para uno de ellos indique tipo de circuito, entradas, salidas y significado.** — *1.er Parcial Octubre 2024 · Pregunta 4* (`2024_parcial_1_solucion.pdf`, págs. PDF 1, 4–5)
   - **Respuesta:** Los tres componentes son **ALU**, **Banco de Registros** y **Unidad de Control**.
     - *ALU:* circuito **combinatorio**; entradas `opcode`, `op1`, `op2`; salidas `resultado` y `flags` (`N`, `Z`, `C`, `V`).
     - *Banco de Registros:* circuito **secuencial**; entradas identificador de registro y valor a escribir; salidas valor leído del registro seleccionado.
     - *Unidad de Control:* circuito **secuencial**; entradas `flags` de la ALU, registro `IR` y señales externas como `INT`; salidas señales de interconexión interna, habilitación del banco de registros/auxiliares, operación de la ALU y control del bus externo (`RD`, `WR`).

5. **¿A qué se denomina diseño de lógica cableada y de lógica microprogramada? Indique una ventaja de cada enfoque.** — *1.er Parcial Setiembre 2025 · Pregunta 2* (`2025_parcial_1_solucion.pdf`, págs. PDF 1, 3)
   - **Respuesta:**
     - *Lógica cableada:* construir la UC como un circuito secuencial a partir de un diagrama de estados (máquina de Mealy) minimizado por Karnaugh o síntesis lógica. **Ventaja:** óptimo en velocidad de operación.
     - *Lógica microprogramada:* construir la UC a partir de una ROM con microinstrucciones que fijan las señales de control de la CPU en cada ciclo. **Ventaja:** gran flexibilidad, ya que modificar o ampliar instrucciones solo exige cambiar el contenido de la ROM (microcódigo).

6. **Describa cada etapa del ciclo de instrucción e indique en qué etapas intervienen los registros visibles y con qué fin.** — *Examen 13/12/2024 · Pregunta 1* (`2024_12_examen_solucion.pdf`, págs. PDF 1, 3)
   - **Respuesta:** Las 5 etapas son *Fetch* (lee la instrucción desde memoria a `IR`), *Decode* (interpreta operación, operandos y destino), *Read* (accede a memoria para traer operandos), *Execute* (opera en la ALU) y *Write* (escribe resultado en memoria). Los **registros visibles** intervienen:
     - Bajo la visión que incluye lectura/escritura de registros en las etapas extremas: en **Read** para aportar operandos origen almacenados en registros, y en **Write** para recibir el resultado si el destino es un registro.
     - Bajo la visión en que *Read* y *Write* solo ocurren para accesos a RAM: los registros visibles participan directamente en **Execute** (como operandos fuente y/o destino de la ALU), y también en el cálculo de direcciones efectivas en modos indirectos/indizados.

7. **Describa los modos de direccionamiento posibles en una arquitectura Von Neumann y dé un ejemplo de cada uno en 8086.** — *Parcial 2014 · Pregunta 4* (`2014_parcial_solucion.pdf`, págs. PDF 1, 3–4)
   - **Respuesta:** Ver la tabla completa de la **Sección 4.1**: Inmediato (`MOV AX, 500`), Directo a registro (`MOV AX, BX`), Directo a memoria (`MOV AL, [384]`), Indirecto por registro (`MOV AL, [BX+SI]`) e Indirecto por memoria (conceptual, no implementado en arquitecturas reales).

8. **Indique dos diferencias entre CPUs construidas por lógica cableada y microprogramada. ¿Cuál se usa más comúnmente en RISC y cuál en CISC?** — *Taller de Preparación 1.er Parcial (2024) · Pregunta 1* (`2024_taller_preparacion_parcial_1.pdf`, pág. PDF 1)
   - **Respuesta:** Diferencias principales: (1) la **cableada** implementa la UC como un circuito secuencial fijo minimizado (mayor velocidad, nula flexibilidad), mientras que la **microprogramada** ejecuta secuencias de microinstrucciones almacenadas en una ROM interna (menor velocidad por acceso a ROM, alta flexibilidad para modificar o ampliar el repertorio); (2) **RISC** prefiere **lógica cableada** porque su repertorio reducido y de largo fijo facilita circuitos simples de alta velocidad y *pipeline*, mientras que **CISC** suele emplear **lógica microprogramada** para manejar instrucciones complejas y variadas sin que el autómata cableado se vuelva inmanejable.

### 10.2 Ejercicios prácticos y de diseño (Taller 6, Guía 2026 y Parcial 2014)

> **Fuente:** `T06_2026_taller_06_formato_instrucciones.pdf` (pág. 1), `2026_guia_p2_03_organizacion_de_la_cpu.pdf` (págs. 4, 7–8) y `2014_parcial_solucion.pdf` (págs. PDF 1–2).

#### Ejercicio A — Largo de código RISC frente a CISC (*Taller 6 (2026) · Ej. 1d*)

> **Consigna:** Suponga un cierto programa y el código compilado para dos máquinas diferentes: una RISC y una CISC. ¿Cuál de los códigos es probable que sea más largo (en instrucciones de máquina)? ¿Por qué?

- **Resolución:** Es probable que sea más largo (en cantidad de instrucciones de máquina) el código compilado para la máquina **RISC**. Como RISC sigue una filosofía de instrucciones simples, de largo fijo y modelo *load/store* (solo `LOAD` y `STORE` acceden a memoria), una operación compleja que en CISC se resuelve con una sola instrucción memoria-registro o de cadena requiere en RISC varias instrucciones simples encadenadas (`LOAD` en registros, operación en ALU, `STORE` a memoria). *(Nota: aunque tenga más instrucciones simples, cada una suele ejecutarse mucho más rápido y con menor complejidad de UC).*

#### Ejercicio B — Tamaño del *Control Store* y costo de pasar a microprogramación horizontal (*Práctica Guía 2026, págs. 6–7 + análisis propio*)

> **Consigna:** En la MIC-1, (a) ¿cuántas microinstrucciones puede almacenar como máximo su *Control Store* y cuál es su capacidad total en bytes? (b) Si se reemplazara la codificación vertical de los buses `A`, `B` y `C` por microprogramación puramente horizontal para los 16 registros, ¿cuántos bits pasaría a medir cada microinstrucción y cuántos bytes requeriría la nueva ROM?

```text
Parte (a) — MIC-1 original:
  Ancho de ADDR y MPC = 8 bits  ->  2^8 = 256 microinstrucciones máximas
  Ancho de palabra    = 32 bits = 4 B
  Capacidad de ROM    = 256 × 4 B = 1024 B = 1 KB

Parte (b) — Con buses A, B y C puramente horizontales (1 bit por registro):
  Original:  4 + 4 + 4 = 12 bits para A, B, C (sobre 32 bits totales)
  Horizontal: 16 + 16 + 16 = 48 bits para A, B, C (aunque ya no se requeriría ENC si ningún bit C está en 1,
              manteniendo el resto de campos = 10 bits de secuenciamiento + 10 bits de control restantes)
  Nuevo ancho = 48 + 20 = 68 bits (o 67 bits si se prescinde de ENC)
  Diferencia  = +36 bits por palabra (de 32 bits a 68 bits -> 2,125× más ROM; 256 × 68 bits = 2176 B)
```

#### Ejercicio C — Análisis de fragmento de microcódigo en MIC-1 (*Parcial 2014 · Pregunta 1 · Opcional / Ilustrativo*)

> **Fuente:** `2014_parcial_solucion.pdf` (págs. PDF 1–2). *Recordatorio: en el 2.º parcial 2026 el lenguaje microensamblador (`MAL`) no se evalúa; se incluye este ejercicio oficial de 2014 solo para ilustrar cómo un microprograma implementa una instrucción ISA paso a paso.*

```text
Fragmento dado (3 microinstrucciones):
  1) sp := sp + (-1)
  2) mar := sp; mbr := pc; wr
  3) pc := band(ir, amask); wr; goto 0
```

1. **¿A qué instrucción de MAC-1 corresponde?** A **`CALL x`**: primero decrementa `SP`, luego apila la dirección de retorno (`PC`) en `M[SP]` (sosteniendo `wr` durante dos ciclos para completar la escritura en memoria) y simultáneamente en el tercer ciclo copia en `PC` la dirección destino de 12 bits contenida en `IR` (`ir AND 0x0FFF`) y salta a `MPC = 0` para iniciar el próximo *Fetch*.
2. **¿Cuántos ciclos de reloj requiere esta ejecución?** **3 ciclos de reloj** (una microinstrucción por ciclo; `wr` ocupa los ciclos 2 y 3 porque la escritura a memoria toma 2 ciclos).
3. **¿Cuál es el modo de direccionamiento del operando?** **Inmediato** (la dirección destino `x` de 12 bits viene codificada directamente dentro de la propia instrucción `CALL x`).

### 10.3 Errores frecuentes y lista de autoevaluación

> **Fuente:** `2026_guia_p2_03_organizacion_de_la_cpu.pdf` (pág. 8) y auditoría técnica propia sobre `T06_2025_apunte_cap14_organizacion_cpu_v4.3b.pdf`.

| Error frecuente en parciales | Por qué está mal | Corrección obligatoria |
|---|---|---|
| Decir que el banco de registros es esencial en Von Neumann. | Conceptualmente los operandos podrían residir en memoria principal. | Los únicos esenciales son **ALU** y **UC**; el banco de registros responde a un motivo **tecnológico** (velocidad y cercanía). |
| Afirmar que toda instrucción pasa por `Read` y `Write`. | Solo se ejecutan si hay operandos o destino en memoria principal. | Si opera solo sobre registros, se omiten `Read` y `Write` (el resultado se guarda en registro en `Execute`). |
| Confundir instrucción de máquina con microinstrucción. | Son niveles distintos de abstracción. | Una **instrucción** (nivel ISA) se ejecuta mediante un **microprograma** compuesto por varias **microinstrucciones** en la UC. |
| Olvidar que leer o escribir RAM en MIC-1 dura 2 ciclos. | Un solo ciclo con `RD=1` o `WR=1` no completa el acceso. | `RD` (o `WR`) debe mantenerse activo en **dos microinstrucciones consecutivas**. |
| Asociar RISC con microprogramación y CISC con cableada. | Es exactamente al revés por diseño de velocidad frente a complejidad. | **RISC** prefiere **cableada** (rápida y regular); **CISC** prefiere **microprogramada** (flexible para repertorios complejos). |
| Confundir el sentido de `AMUX` en la MIC-1 por la errata de `cap14` pág. 6. | En la pág. 6 del apunte aparece invertido frente a la tabla de pág. 12. | Verificar contra la tabla oficial: **`AMUX = 0` elige `A latch`** y **`AMUX = 1` elige `MBR`**. |

- [ ] Distingo con claridad **arquitectura** (`ISA`) frente a **organización interna** (*Parcial 2021 · Preg. 4*).
- [ ] Nombro los tres subsistemas de la CPU, su naturaleza combinatoria o secuencial, entradas/salidas y cuáles son esenciales.
- [ ] Clasifico registros **totalmente visibles**, **parcialmente visibles** e **invisibles** con ejemplos en 8086 (*Parcial 2019 · Preg. 1*).
- [ ] Comparo organizaciones internas de **1 bus, 2 buses y 3 buses** y justifico por qué la de 1 bus requiere `Y` y `Z`.
- [ ] Recorro las **5 etapas del ciclo de instrucción**, explico cuándo se actualiza `PC`/`IP` y escribo sus microoperaciones.
- [ ] Diferencio modos **inmediato**, **directo** (registro/memoria), **indirecto** (registro/memoria) e **indizado** con ejemplos 8086.
- [ ] Comparo **UC cableada vs. microprogramada** y **microprogramación horizontal vs. vertical** con ejemplos concretos.
- [ ] Comprendo el diagrama de la **MIC-1**, el formato de **32 bits** y cómo se secuencia (`MPC`, `MIR`, `Increment`, `Mmux`, `COND`, `N`/`Z`).

---

---

## 11. Errores frecuentes y lista de autoevaluación

> **Siglas de esta sección**
> - **CISC / RISC**: computadoras de conjunto complejo / reducido de instrucciones
> - **E / E'**: estado actual y estado siguiente de la máquina lógica
> - **E/S**: entrada y salida
> - **EA**: dirección efectiva (*Effective Address*)
> - **G / H**: funciones booleanas de salida y transición de estado
> - **L1**: memoria caché de nivel 1

> **Fuente:** Consolidado de `2026_guia_p2_02_maquina_logica_y_von_neumann.pdf` (pág. PDF 9) y errores detectados en prácticos/parciales del curso.

| Error frecuente | Por qué es incorrecto | Cómo evitarlo |
|---|---|---|
| Decir que "Harvard reemplazó a Von Neumann" | Harvard mantiene la ejecución secuencial de algoritmos y programas almacenados; solo separa las memorias/caminos. | Definirla como variante de Von Neumann (hoy **Harvard modificada** en caché `L1`). |
| Confundir `MOV AX, BX` con `MOV AX, [BX]` | Sin corchetes es **directo a registro**; con corchetes es **indirecto por registro**. | Recordar que `[...]` siempre desreferencia memoria usando la `EA`. |
| Usar dos operandos en memoria en 8086 | El formato x86 admite como máximo un operando en memoria por instrucción. | Mover uno de los operandos a un registro antes de operar. |
| Afirmar que la caracterización fija los ciclos de ejecución | Solo fija lo visible al programador (compatibilidad binaria), no el hardware interno. | Diferenciar **arquitectura** de **organización** (*Parcial 2021 · Preg. 4*). |
| Decir que el código RISC tiene menos instrucciones | Al operar solo entre registros (*load/store*), un mismo programa suele tener **más** instrucciones, pero más rápidas. | Distinguir cantidad de instrucciones del binario frente a ciclos por instrucción. |
| Suponer que "CPU de $n$ bits" fija el tamaño de dirección o de instrucción CISC | Solo determina registros, *data path*, palabra estándar y largo fijo en RISC. | Verificar siempre por separado bits de palabra, dirección y longitud de instrucción. |
| Asignar el mismo código base como instrucción y como prefijo de escape en expansión de *opcodes* | Produce ambigüedad al decodificar en `IR`. | Comprobar la condición prefijo y verificar que $\sum N_i \cdot 2^{b_i} \le 2^L$. |

### Autoevaluación rápida

- [ ] Dibujo la máquina lógica general, explico `G`, `H` y `E`, y calculo el tamaño de ROM para una función de $n$ bits.
- [ ] Defino **programa almacenado**, distingo sus 3 subsistemas y trazo el mapa de memoria unificada.
- [ ] Explico el rol de `PC`/`IP`, `IR`, `MAR`, `MBR`/`MDR`, `AC`, `SP` y `FLAGS` a lo largo del ciclo *fetch–decode–execute*.
- [ ] Nombro los 6 elementos que caracterizan una arquitectura y detallo qué define una arquitectura de $n$ bits.
- [ ] Comparo CISC y RISC en 5 criterios, explico la regla 80/20 de Berkeley y escribo un ejemplo de 3, 2, 1 y 0 direcciones.
- [ ] Diseño un formato de instrucción de largo fijo y aplico **expansión de *opcodes*** verificando la capacidad total.
- [ ] Reconozco los modos de direccionamiento oficiales, calculo una `EA` indizada y diferencio E/S aislada de mapeada a memoria.

---

---

## Anexo A: Siglas y variables de este documento

| Sigla / Variable | Inglés / Nombre completo | Significado en español |
|---|---|---|
| **A..F** | Registros auxiliares de la MIC-1 | Seis registros internos de propósito auxiliar para la Unidad de Control |
| **AC** | *Accumulator* | Registro acumulador (operando y destino implícito en 1 dirección) |
| **ADDD** | *Add Direct* | Instrucción de la MAC-1 que suma memoria directa al acumulador (`AC <- AC + M[x]`) |
| **ADDR** | *Address* | Campo de 8 bits de dirección de salto dentro del *Control Store* |
| **ALU** | *Arithmetic Logic Unit* | Unidad aritmético-lógica |
| **AMASK** | *Address Mask* | Constante `0x0FFF` para aislar los 12 bits bajos de dirección en MAC-1 |
| **AMUX** | *A Multiplexer* | Multiplexor de la entrada izquierda de la ALU (`0 = A latch`, `1 = MBR`) |
| **AX, BX, CX, DX** | Registros generales del 8086 | Acumulador, base, contador y datos de 16 bits |
| **BP / SP** | *Base Pointer / Stack Pointer* | Puntero base de marco y puntero al tope de la pila |
| **C / CF** | *Carry Flag* | Bandera de acarreo o préstamo en aritmética sin signo |
| **Ca2** | Complemento a 2 | Sistema de representación binaria de enteros con signo |
| **CALL** | *Call subroutine* | Instrucción de llamada a subrutina |
| **CISC** | *Complex Instruction Set Computer* | Computadora de conjunto de instrucciones complejo |
| **COND** | *Condition* | Campo de 2 bits que controla la bifurcación del microprograma |
| **Control Store** | Memoria de control | ROM interna de la UC microprogramada (`256 × 32 bits` en la MIC-1) |
| **CPU** | *Central Processing Unit* | Unidad central de proceso |
| **CS, DS, SS, ES** | *Code / Data / Stack / Extra Segment* | Registros de segmento del Intel 8086 |
| **E/S** | *Input / Output (I/O)* | Entrada y salida |
| **EAX..EDI** | *Extended* `AX..DI` | Registros generales de 32 bits en arquitectura x86 desde el 80386 |
| **ENC** | *Enable C* | Bit de control que habilita la escritura del `Bus C` en un registro |
| **FF** | *Flip-Flop* | Circuito secuencial biestable elemental de 1 bit |
| **FLAGS** | Banderas | Registro de estado del procesador en arquitectura Intel 8086 |
| **I** | *Instruction length* | Longitud de una instrucción (en bytes o palabras) |
| **INT** | *Interrupt* | Señal de solicitud de interrupción |
| **IP** | *Instruction Pointer* | Puntero de instrucción (nombre del `PC` en 8086) |
| **IR** | *Instruction Register* | Registro interno que retiene la instrucción en ejecución |
| **ISA** | *Instruction Set Architecture* | Arquitectura del conjunto de instrucciones visible al programador |
| **ISR** | *Interrupt Service Routine* | Rutina de servicio de interrupción |
| **L0 / L1** | *Latch 0 / Latch 1* | Señales de reloj desfasado que cargan `B latch` y `A latch` |
| **M0..M3** | Señales de interfaz de memoria | Controlan carga de `MAR` (`M0`), carga de `MBR` (`M1`), `RD` (`M2`) y `WR` (`M3`) |
| **MAC-1** | *Macroarchitecture 1* | Máquina de nivel ISA implementada por el microprograma de la MIC-1 |
| **MAL** | *Micro Assembly Language* | Lenguaje microensamblador para escribir microprogramas (no evaluado) |
| **MAR** | *Memory Address Register* | Registro de dirección hacia el bus de direcciones |
| **MBR / MDR** | *Memory Buffer / Data Register* | Registro de intercambio conectado al bus de datos |
| **MIC-1** | *Microarchitecture 1* | Microarquitectura didáctica de 16 bits de Tanenbaum (3.ª ed.) |
| **MIR** | *Micro Instruction Register* | Registro que contiene la microinstrucción activa en la UC |
| **Mmux** | *Micro-multiplexer* | Multiplexor que selecciona `MPC + 1` o `ADDR` |
| **MPC** | *Micro Program Counter* | Registro de 8 bits con la dirección de la próxima microinstrucción |
| **N / SF** | *Negative / Sign Flag* | Bandera de signo negativo del resultado de la ALU |
| **PC** | *Program Counter* | Contador de programa (dirección de la próxima instrucción) |
| **PS** | *Processor Status* | Registro de estado del procesador |
| **RD / WR** | *Read / Write* | Señales de control de lectura y escritura en memoria |
| **RISC** | *Reduced Instruction Set Computer* | Computadora de conjunto de instrucciones reducido |
| **ROM** | *Read Only Memory* | Memoria de solo lectura |
| **RTL** | *Register Transfer Language* | Notación simbólica de transferencia entre registros |
| **SAR / SHR** | *Shift Arithmetic / Logical Right* | Desplazamiento a la derecha conservando signo / ingresando ceros |
| **SH** | *Shifter* | Campo de 2 bits que controla la unidad de desplazamiento |
| **SI / DI** | *Source / Destination Index* | Registros índice fuente y destino en 8086 |
| **SMASK** | *Stack Mask* | Constante `0x00FF` para aislar los 8 bits bajos |
| **T1..T4** | Subciclos de reloj desfasados | Cuatro fases (`0°`, `90°`, `180°`, `270°`) dentro de un ciclo de reloj de MIC-1 |
| **TIR** | *Temporary Instruction Register* | Copia auxiliar de `IR` usada para decodificar por desplazamientos en MIC-1 |
| **UC** | *Control Unit* | Unidad de control |
| **V / OF** | *Overflow Flag* | Bandera de desborde en aritmética con signo en complemento a 2 |
| **x86** | Familia x86 | Arquitectura de procesadores compatibles con el Intel 8086 |
| **Y / Z** | Registros temporales de ALU | Registros intermedios necesarios en diseños de 1 bus interno |
| **Z / ZF** | *Zero Flag* | Bandera que indica resultado cero en la ALU |
| **AL / AX / BX / DL** | *8086 Registers* | Registro acumulador (`AX`/`AL`), base (`BX`) y byte bajo de datos (`DL`) |
| **ARM** | *Advanced RISC Machine* | Familia de arquitecturas RISC dominante en dispositivos móviles |
| **B / KB / MB / TB / EB** | *Byte / Kilo / Mega / Tera / Exabyte* | Unidades binarias (`1 B = 8 bits`, `2^10`, `2^20`, `2^40`, `2^60 B`) |
| **C / N / V / Z** | *Carry / Negative / oVerflow / Zero* | Banderas de acarreo, signo negativo, desborde y resultado cero |
| **C2** | — | Representación de enteros con signo en complemento a 2 |
| **CAD** | *Computer-Aided Design* | Diseño asistido por computadora |
| **DS / ES / SS** | *Data / Extra / Stack Segment* | Registros de segmento de datos, extra y pila en el 8086 |
| **E / E'** | *State / Next State* | Estado actual y próximo estado en una máquina de estados |
| **EA** | *Effective Address* | Dirección efectiva donde se encuentra un operando en memoria |
| **EDVAC / ENIAC** | *Electronic Discrete Variable / Numerical Integrator...* | Primeras computadoras electrónicas (EDVAC 1945/1949 con programa almacenado) |
| **FPGA** | *Field-Programmable Gate Array* | Matriz de compuertas programable en campo |
| **G / H** | — | Función booleana de salida (`Y = G(X,E)`) y de próximo estado (`E' = H(X,E)`) |
| **IN / OUT** | *Input / Output port* | Instrucciones dedicadas de lectura/escritura en puertos de E/S aislada |
| **IP / PC** | *Instruction Pointer / Program Counter* | Puntero o contador de próxima instrucción |
| **L1 / L1-D / L1-I / L2** | *Level 1 / Data / Instruction / Level 2 Cache* | Cachés de nivel 1 (datos e instrucciones) y nivel 2 |
| **MEM** | *Memory* | Memoria principal |
| **MIPS** | *Microprocessor without Interlocked Pipeline Stages* | Procesador RISC originado en Stanford |
| **PS / FLAGS** | *Processor Status* | Registro de estado del procesador y banderas |
| **RAM** | *Random Access Memory* | Memoria de acceso aleatorio (lectura y escritura) |
| **SI** | *Source Index* | Registro índice fuente del 8086 |
| **SP** | *Stack Pointer* | Puntero al tope de la pila |
| **SPARC** | *Scalable Processor Architecture* | Procesador RISC originado en Berkeley |
| **X / Y** | — | Entradas actuales y salidas actuales de la máquina lógica |

---

## Anexo B: Registro completo de fuentes citadas

| Archivo en el repositorio | Tipo | Secciones respaldadas |
|---|---|---|
| `MaterialEnEVAYOpenFING/Temario/10_CPU/Notas_14_Organizacion_de_la_CPU_2025_v4.3b.pdf` | Apunte oficial | Secciones 1, 2, 3, 5, 6, 7, Anexo A |
| `MaterialEnEVAYOpenFING/OpenFING/Teorico_2022/2022_clase_13_cpu_instrucciones_y_registros.md` | Transcripción clase (2022) | Portada, Secciones 1, 2, 3, 5, 6 |
| `MaterialEnEVAYOpenFING/OpenFING/Teorico_2014/2014_clase_14_cpu_1.md` | Transcripción clase (2014) | Secciones 1, 3, 4, 5 |
| `MaterialEnEVAYOpenFING/OpenFING/Teorico_2014/2014_clase_15_cpu_2.md` | Transcripción clase (2014) | Secciones 2, 3, 5, 6 |
| `MaterialEnEVAYOpenFING/Material_Complementario_No_Oficial/Guia_Segundo_Parcial_2026/2026_guia_p2_03_organizacion_de_la_cpu.pdf` | Guía previa v2 | Portada, Secciones 1, 6, 7, Anexo A |
| `MaterialEnEVAYOpenFING/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` | Bibliografía (Caps. 12, 15, 16) | Secciones 1, 2, 3, 6, Anexo A |
| `MaterialEnEVAYOpenFING/OpenFING/Teorico_2022/2022_clase_12_maquina_logica_y_von_neumann.md` | Transcripción Clase 12 (2022) | Portada, Secciones 1, 2, 4, 5, 6 |
| `MaterialEnEVAYOpenFING/OpenFING/Teorico_2014/2014_clase_13_arquitectura_von_neumann.md` | Transcripción Clase 13 (2014) | Secciones 2, 4, 5, 6 |
| `MaterialEnEVAYOpenFING/Temario/09_Maquina_Logica_General/Practico06-2026.pdf` | Práctico oficial | Sección 7 |
| `MaterialEnEVAYOpenFING/Temario/10_CPU/Presentacion-practico6_2026.pdf` | Diapositiva docente | Secciones 4, 7 |
| `MaterialEnEVAYOpenFING/Material_Complementario_No_Oficial/Guia_Segundo_Parcial_2026/2026_guia_p2_02_maquina_logica_y_von_neumann.pdf` | Guía previa v2 | Portada y Secciones 1, 2, 4, 6, 8, 9, Anexo A |
| `MaterialEnEVAYOpenFING/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf` | Bibliografía (Caps. 4.7, 7.1–7.4, 8.2–8.3, 8.5, 8.8) | Portada, Secciones 2, 4, 5, 6, 7 |
| `MaterialEnEVAYOpenFING/Bibliografia/Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf` | Bibliografía (Cap. 4.1, 4.3, págs. 391–392, 420–424) | Portada, Sección 6 |
