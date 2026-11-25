---
titulo: "09 · Máquina Lógica General y Arquitectura de Von Neumann"
modulo: "09"
parcial: "2do Parcial"
tema_eva: "Temario/09_Maquina_Logica_General"
estilo: "v2"
estado: "completo"
fecha: "2026-11-25"
fuentes_principales:
  - "MaterialEnEVAYOpenFING/Temario/09_Maquina_Logica_General/Notas_12_Maquina_Logica_General_2025_v4.3a.pdf"
  - "MaterialEnEVAYOpenFING/Temario/09_Maquina_Logica_General/Notas_13_Arquitectura_Von_Neumann_2025_v4.3a.pdf"
  - "MaterialEnEVAYOpenFING/OpenFING/Teorico_2022/2022_clase_12_maquina_logica_y_von_neumann.md"
  - "MaterialEnEVAYOpenFING/OpenFING/Teorico_2014/2014_clase_12_demo_maxplus2_y_maquina_logica_general.md"
  - "MaterialEnEVAYOpenFING/OpenFING/Teorico_2014/2014_clase_13_arquitectura_von_neumann.md"
fuentes_complementarias:
  - "MaterialEnEVAYOpenFING/Material_Complementario_No_Oficial/Guia_Segundo_Parcial_2026/2026_guia_p2_02_maquina_logica_y_von_neumann.pdf"
  - "MaterialEnEVAYOpenFING/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf"
  - "MaterialEnEVAYOpenFING/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf"
  - "MaterialEnEVAYOpenFING/Bibliografia/Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf"
---

# 09 · Máquina Lógica General y Arquitectura de Von Neumann

> **Material de estudio integrado (Estilo v2)** · Arquitectura de Computadoras (Facultad de Ingeniería, UdelaR)
>
> **Cobertura de fuentes:** Apuntes oficiales `Notas_12_Maquina_Logica_General_2025_v4.3a.pdf` y `Notas_13_Arquitectura_Von_Neumann_2025_v4.3a.pdf`, `Clase 12 (2022)`, `Clases 12–13 (2014)`, `2026_guia_p2_02_maquina_logica_y_von_neumann.pdf`, Stallings Cap. 3, Morris Mano Cap. 4–5 y Bryant & O'Hallaron Cap. 4.1, 4.3.

## Guía rápida de evaluación en el Segundo Parcial

| Qué suele evaluarse | Dónde está en esta guía |
|---|---|
| Máquina lógica general y programa almacenado | Sección 1 |
| Arquitectura de Von Neumann, buses, registros internos y Harvard | Sección 2 |
| Ciclo de instrucción básico (*fetch–decode–execute*) | Sección 3 |

## 1. La máquina lógica general y el salto a la computadora

> **Siglas de esta sección**
> - **B / KB / EB** (*Byte / Kilobyte / Exabyte*): unidades de almacenamiento (`1 B = 8 bits`, `1 KB = 2^10 B`, `1 EB = 2^60 B`)
> - **CAD** (*Computer-Aided Design*): diseño asistido por computadora
> - **E / E'** (*Estado actual / Estado próximo*): contenido del registro de estado en el ciclo actual y en el siguiente
> - **G / H**: función booleana de salida (`Y = G(X, E)`) y función booleana de próximo estado (`E' = H(X, E)`)
> - **RAM** (*Random Access Memory*): memoria de lectura y escritura (volátil)
> - **ROM** (*Read Only Memory*): memoria de solo lectura (no volátil)
> - **TB** (*Terabyte*): unidad de almacenamiento equivalente a `2^40 B`
> - **X / Y**: vector de entradas actuales y vector de salidas actuales de la máquina lógica

> **Fuente (apuntes oficiales, Clase 12 (2022) y Clase 12 (2014)):** Resumen esquemático basado en `T06_2025_apunte_cap12_maquina_logica_general_v4.3a.pdf` (págs. PDF 2–5), `T06_2022_clase_12_maquina_logica_y_von_neumann.md` (`p001`–`p008`, `00:00:01–00:35:23`), `T06_2014_clase_12_demo_maxplus2_y_maquina_logica_general.md` (`p008`–`p011`, `00:35:49–00:53:10`) y `2026_guia_p2_02_maquina_logica_y_von_neumann.pdf` (págs. PDF 1–3).

### 1.1 Reducción de todo problema computable y modelo de máquina lógica general

En teoría de la computación se postula que todo problema resoluble mediante un algoritmo finito (problema computable por un autómata finito) puede descomponerse en dos tareas elementales:

1. **Traducción (conversión) de símbolos:** dada una tupla de entrada `X`, devolver una tupla de salida `Y` mediante una función combinatoria sin memoria histórica (por ejemplo, sumar dos operandos para obtener su suma).
2. **Reconocimiento de secuencias:** observar una historia temporal de entradas manteniendo un estado interno `E` para producir salidas y transiciones (implementado mediante circuitos secuenciales / máquinas de estados).

En el modelo de máquina de estados de **Mealy**, el comportamiento queda completamente descrito por dos ecuaciones booleanas:

```text
Y  = G(X, E)    ; salida actual según entrada actual X y estado actual E
E' = H(X, E)    ; próximo estado según entrada actual X y estado actual E
```

Un **circuito combinatorio** es un caso particular de esta máquina cuando la función de estado es la identidad (no hay cambio de estado relevante) y la salida solo depende de `X`. Dado que cualquier función booleana puede tabularse en una memoria de solo lectura (**ROM**), una **máquina lógica general** se construye con una ROM que almacena las tablas de verdad de `G` y `H`, y un registro (**RAM**) que almacena el estado `E` sincronizado por reloj.

```mermaid
flowchart LR
    X["Entradas X"] --> ROM["ROM o RAM principal (implementa tablas G y H)"]
    REG["Registro de estado RAM (guarda E)"] -->|"Estado actual E"| ROM
    ROM -->|"Salida Y = G(X, E)"| Y["Salidas Y"]
    ROM -->|"Proximo estado E' = H(X, E)"| REG
    BOOT["Pequena ROM de arranque (en computadora real)"] -.->|"Carga inicial de G y H"| ROM
```

### 1.2 De la máquina lógica general a la computadora programable

| Variante del modelo | Implementación de `G` y `H` | Implementación del estado `E` | Capacidad y significado de "programar" |
|---|---|---|---|
| **Máquina lógica general** | Memoria **ROM** fija | Registro (**RAM** / *flip-flops*) | Resuelve un único problema computable específico; cambiar de problema exige fabricar otra ROM. |
| **Máquina lógica general programable** | Memoria **RAM** de gran tamaño | Registro (**RAM** de estado) | "Programar" equivale a cargar en la RAM las tablas de verdad `G` y `H` del nuevo problema. |
| **Computadora (modelo abstracto)** | **RAM** grande + pequeña **ROM** de arranque | Registro (**RAM** de estado) | Es una máquina lógica universal programable; la ROM mínima inicial carga las funciones en la RAM al encender (ya que la RAM es volátil). |

### 1.3 Por qué no se construye así: explosión combinatoria de memoria

> **Fuente:** `T06_2025_apunte_cap12_maquina_logica_general_v4.3a.pdf` (pág. PDF 5), `T06_2022_clase_12_maquina_logica_y_von_neumann.md` (`p007`, `00:30:22–00:35:15`) y `2026_guia_p2_02_maquina_logica_y_von_neumann.pdf` (pág. PDF 2, incluyendo ejemplos de la presentación del Práctico 4).

Aunque el esquema anterior es teóricamente universal, resulta **impracticable** en hardware real porque el tamaño de la memoria crece exponencialmente con el número de bits de entrada y estado (`2^n` filas):

```text
1) Sumador de dos números de 32 bits sin acarreo (en una sola ROM/RAM):
   Entradas (dirección) = 32 + 32 = 64 bits
   Cantidad de palabras = 2^64 palabras
   Salida (palabra)     = 32 bits = 4 B = 2^2 B
   Capacidad total      = 2^64 × 2^2 B = 2^66 B = 64 EB  (aprox. 64 millones de discos de 1 TB)
   Conclusión           = Físicamente imposible de fabricar e inicializar.

2) Ejemplos chicos (Presentación del Práctico 4, sí son viables en ROM):
   - Sumador de 8 bits sin acarreo:
     Entradas = 8 + 8 = 16 bits -> 2^16 palabras; salida = 8 bits (1 B)
     Tamaño   = 2^16 × 1 B = 64 KB
   - Rotador de un byte de 0 a 7 lugares:
     Entradas = 8 (dato) + 3 (lugares) = 11 bits -> 2^11 palabras; salida = 8 bits (1 B)
     Tamaño   = 2^11 × 1 B = 2 KB
```

### 1.4 Arquitectura frente a organización

Para construir máquinas lógicas generales programables de manera práctica nace la disciplina de la **Arquitectura de Computadoras**. El curso distingue explícitamente dos planos:

| Concepto | Definición oficial del curso (`T06_2025_apunte_cap12_maquina_logica_general_v4.3a.pdf` pág. PDF 5) | Ejemplos concretos |
|---|---|---|
| **Arquitectura** | **Visión funcional**: conjunto de recursos y comportamientos visibles al programador de bajo nivel (interfaz entre hardware y software). | Set de instrucciones, formato binario, set de registros, modos de direccionamiento, manejo de E/S e interrupciones. |
| **Organización** | **Implementación física**: cómo se construye una arquitectura dada mediante circuitos lógicos. | Unidad de control cableada o microprogramada, *pipeline*, ejecución superescalar, memorias caché. |

---

---

## 2. Arquitectura de Von Neumann, buses, registros internos y Harvard

> **Siglas de esta sección**
> - **AC** (*Accumulator*): registro acumulador
> - **ALU** (*Arithmetic Logic Unit*): unidad aritmético-lógica
> - **CPU** (*Central Processing Unit*): unidad central de proceso
> - **E/S** (*Input / Output*): subsistema de entrada y salida
> - **EDVAC / ENIAC**: primeras computadoras electrónicas (EDVAC propuesta en 1945, terminada en 1949; ENIAC de 1946)
> - **IR** (*Instruction Register*): registro de instrucción en curso
> - **L1 / L1-D / L1-I / L2**: memorias caché de nivel 1 (datos e instrucciones) y nivel 2
> - **MAR** (*Memory Address Register*): registro de dirección de memoria
> - **MBR / MDR** (*Memory Buffer Register / Memory Data Register*): registro de intercambio de datos con memoria
> - **PC / IP** (*Program Counter / Instruction Pointer*): contador de programa o puntero de próxima instrucción
> - **PS / FLAGS**: registro de estado del procesador y banderas de condición (`N`, `Z`, `C`, `V`)
> - **RD / WR** (*Read / Write*): señales de control de lectura y escritura en memoria
> - **SP** (*Stack Pointer*): puntero al tope de la pila
> - **UC** (*Control Unit*): unidad de control

> **Fuente (apuntes oficiales, clases y bibliografía):** Basado en `T06_2025_apunte_cap13_arquitectura_von_neumann_v4.3a.pdf` (págs. PDF 2–7), `T06_2025_apunte_cap14_organizacion_cpu_v4.3b.pdf` (págs. PDF 2–5), `T06_2022_clase_12_maquina_logica_y_von_neumann.md` (`p008`–`p012`, `00:35:23–01:00:35`; `p027`, `02:11:11–02:13:46`), `T06_2014_clase_13_arquitectura_von_neumann.md` (`p001`–`p008`, `00:00:17–00:40:31`; `p022`, `01:46:01–01:49:59`) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Cap. 3, Sec. 3.1–3.4, págs. PDF 89–95 y 106–111).

### 2.1 Programa almacenado y los tres subsistemas básicos

La propuesta de **John von Neumann** para la computadora **EDVAC** (1945) aplica el principio de **"divide y conquistarás"**: en lugar de construir tablas combinatorias gigantescas para una operación compleja (como sumar en 32 bits), se ejecuta un **algoritmo** —una secuencia lógicamente ordenada de instrucciones simples— sobre hardware reducido y reutilizable (como la suma dígito a dígito aprendida en la escuela).

Para lograrlo introdujo el concepto de **programa almacenado**: tanto las **instrucciones** del programa como los **datos** (operandos y resultados intermedios o finales) residen en una **misma memoria de lectura y escritura**, indistinguibles físicamente entre sí salvo por la interpretación que hace la CPU al apuntar con `PC`.

*(Nota histórica de Clase 12 (2022) `p010` y Clase 13 (2014) `p002`–`p003`: existieron intentos alternativos en la década de 1980, como las máquinas de flujo de datos o la Quinta Generación japonesa para Prolog/Lisp, pero terminaron simulándose sobre máquinas Von Neumann; la arquitectura actual sigue siendo esencialmente Von Neumann.)*

```text
Mapa de memoria unificada en Von Neumann (ejemplo ilustrativo en 8086, fuente: guía previa pág. 4):
+-----------+---------------+---------------------------------------------------------------+
| Dirección | Bytes en RAM  | Interpretación según quién acceda                             |
+-----------+---------------+---------------------------------------------------------------+
| 0100h     | B8 05 00      | Instrucción MOV AX, 5   (inmediato 0005h en little-endian)    |
| 0103h     | 03 06 10 01   | Instrucción ADD AX, [0110h]                                   |
| 0107h     | A3 12 01      | Instrucción MOV [0112h], AX                                   |
| 010Ah     | F4            | Instrucción HLT                                               |
| ...       | ...           | (misma memoria física; la CPU no impide sobreescribir código) |
| 0110h     | 07 00         | Dato: palabra 0007h                                           |
| 0112h     | 0C 00         | Dato: resultado 000Ch escrito por el programa                 |
+-----------+---------------+---------------------------------------------------------------+
```

| Bloque constructivo | Subcomponentes y función principal | Observaciones clave del curso |
|---|---|---|
| **CPU** | **ALU** (aritmética en complemento a 2, lógica bit a bit, desplazamientos), **UC** (máquina secuencial que dirige el ciclo de instrucción) y **Banco de registros** (memoria interna ultrarrápida). | La **ALU** y la **UC** son **esenciales**; el banco de registros **no es esencial conceptualmente**, existe por razones tecnológicas (las señales viajan por cobre a ~66 % de la velocidad de la luz y la memoria rápida es cara, por lo que se ubica poca memoria rápida dentro de la CPU). |
| **Memoria principal** | Almacena el programa (secuencia de instrucciones) y los datos (operandos y resultados). | Direccionable por posición (habitualmente de a byte) sin distinción física entre código y dato. |
| **Entrada/Salida (E/S)** | Controladores y transductores que comunican la máquina con usuarios y otros sistemas. | Los primeros periféricos estaban en la periferia de la sala, mientras la CPU ocupaba el centro (de ahí *Unidad Central de Proceso*). |

### 2.2 Buses del sistema y registros de interfaz e internos (`MAR`, `MDR`/`MBR`, `PC`, `IR`, `AC`)

Los tres subsistemas se interconectan mediante un **bus del sistema** compuesto por tres grupos de líneas (Stallings Cap. 3, Sec. 3.4, págs. PDF 108–110):

- **Bus de direcciones:** unidireccional desde la CPU (o un controlador maestro) hacia memoria/E/S; transporta la dirección física de la celda o puerto a acceder. Su ancho $k$ fija el espacio direccionable máximo ($2^k$ posiciones).
- **Bus de datos:** bidireccional; transporta instrucciones leídas desde memoria, operandos hacia la CPU y resultados hacia memoria o E/S. Su ancho condiciona cuántos bits se transfieren por acceso.
- **Bus de control:** transporta señales de temporización y órdenes (`RD` lectura, `WR` escritura, selección de memoria frente a E/S, pedidos e identificación de interrupciones, reloj).

Dentro de la CPU conviven tres categorías de registros (`T06_2025_apunte_cap14_organizacion_cpu_v4.3b.pdf` págs. PDF 2 y 5; `T06_2022_clase_13_cpu_instrucciones_y_registros.md` `p006`–`p008`; Stallings Cap. 3, pág. PDF 92):

| Categoría | Registro | Rol exacto en la arquitectura y en el ciclo de instrucción |
|---|---|---|
| **Totalmente visibles** | Registros generales / **AC** | El programador los referencia explícitamente como operandos o destino. En máquinas de una dirección, el **Acumulador (`AC`)** actúa como operando implícito y destino temporal de la ALU. |
| **Parcialmente visibles** | **`PC` / `IP`** | Contiene la dirección de la próxima instrucción a buscar (*fetch*). Avanza secuencialmente salvo saltos o llamadas. |
| **Parcialmente visibles** | **`SP`** | Apunta al tope de la pila en arquitecturas con soporte de pila (*stack*). |
| **Parcialmente visibles** | **`PS` / `FLAGS`** | Guarda las banderas de condición generadas por la ALU (`N`/`S` negativo/signo, `Z` cero, `C` acarreo, `V`/`O` desborde) y bits de estado. |
| **Invisibles (internos)** | **`IR`** | Almacena el código binario de la instrucción en curso mientras la UC la decodifica y ejecuta. |
| **Invisibles (internos)** | **`MAR`** | Recibe la dirección que se volcará al **bus de direcciones** durante una lectura o escritura en memoria. |
| **Invisibles (internos)** | **`MBR` / `MDR`** | Buffer conectado al **bus de datos**: retiene el dato/instrucción leído desde memoria o el dato a escribir en ella. |

> **Construcción de buses comunes y nomenclatura equivalente (bibliografía complementaria — Morris Mano, Cap. 4, Sec. 4-3, págs. 97–101 / PDF 116–120; Cap. 5, Sec. 5-2, págs. 129–131 / PDF 148–150):**
> - **Por qué existe el bus común:** conectar `k` registros de `n` bits punto a punto requeriría un cableado excesivo. Morris Mano muestra dos implementaciones físicas equivalentes: (1) mediante `n` **multiplexores `k × 1`** (Fig. 4-3, uno por bit significativo), o (2) mediante **buffers tri-estado** gobernados por un decodificador (Fig. 4-5, asegurando que a lo sumo un registro hable al bus en cada ciclo).
> - **Equivalencia de registros en la *Basic Computer* (Tabla 5-1, pág. 130):** en Morris Mano, **`AR`** (*Address Register*, 12 bits) cumple el rol de **`MAR`**, y **`DR`** (*Data Register*, 16 bits) cumple el rol de **`MBR`/`MDR`**, junto a `PC` (12 b), `IR` (16 b), `AC` (16 b), `TR` (16 b, temporal) e `INPR`/`OUTR` (8 b de E/S), todos conectados a un bus común de 16 bits seleccionado por `S2S1S0`.

### 2.3 Cuello de botella de Von Neumann y Arquitectura Harvard

En la arquitectura Von Neumann clásica, existe un **único camino compartido** (bus) entre la CPU y la memoria única: en un instante dado, el bus está leyendo una instrucción o leyendo/escribiendo un dato, nunca ambos a la vez. Esta limitación de ancho de banda se conoce como el **cuello de botella de Von Neumann** y genera conflictos estructurales (*hazards* estructurales) cuando se solapan instrucciones en un *pipeline*.

La **arquitectura Harvard** separa físicamente la memoria en dos unidades independientes con buses propios: **memoria de programa** (solo instrucciones) y **memoria de datos** (operandos y resultados), permitiendo buscar la próxima instrucción en paralelo con la lectura o escritura de datos.

- **Postura del curso (`T06_2025_apunte_cap13_arquitectura_von_neumann_v4.3a.pdf` pág. PDF 7; Clase 12 (2022) `p027`):** Harvard **no cambia la esencia de Von Neumann** (sigue ejecutando programas formados por secuencias de instrucciones sobre una CPU con ALU y UC), sino que es una variante organizativa orientada al rendimiento.
- **Harvard modificada:** los procesadores modernos usan una **memoria principal unificada** (Von Neumann hacia afuera, lo que simplifica la carga de programas) pero separan el primer nivel de caché dentro del chip en **`L1-I`** (instrucciones) y **`L1-D`** (datos) con caminos paralelos hacia la CPU.

```mermaid
flowchart LR
    subgraph VN["Von Neumann clasica (bus unico)"]
        CPU1["CPU (UC + ALU + Regs)"] <-->|"Bus unico: instrucciones y datos"| MEM1["Memoria unica (Programa + Datos)"]
        CPU1 <--> ES1["E/S"]
    end
    subgraph HM["Harvard modificada (hoy en dia)"]
        CPU2["CPU"] <-->|"Camino de instrucciones"| L1I["Cache L1-I"]
        CPU2 <-->|"Camino de datos"| L1D["Cache L1-D"]
        L1I <--> L2["L2 / Memoria principal unica"]
        L1D <--> L2
    end
```

---

---

## 3. Ciclo de instrucción básico (*fetch–decode–execute*) y traza paso a paso

> **Siglas de esta sección**
> - **AC** (*Accumulator*): registro acumulador
> - **ALU** (*Arithmetic Logic Unit*): unidad aritmético-lógica
> - **IR** (*Instruction Register*): registro de instrucción en curso
> - **MAR** (*Memory Address Register*): registro de dirección de memoria
> - **MBR / MDR** (*Memory Buffer / Data Register*): registro de datos de memoria
> - **PC / IP** (*Program Counter / Instruction Pointer*): puntero de próxima instrucción
> - **PS / FLAGS**: registro de estado y banderas de condición
> - **RD / WR** (*Read / Write*): señales de lectura y escritura en el bus de control
> - **UC** (*Control Unit*): unidad de control

> **Fuente (apuntes oficiales, Clase 13 (2022) y bibliografía):** Basado en `T06_2025_apunte_cap14_organizacion_cpu_v4.3b.pdf` (págs. PDF 3 y 6–7), `T06_2022_clase_13_cpu_instrucciones_y_registros.md` (`p009`–`p018`, `00:40:20–01:31:52`) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Cap. 3, Sec. 3.2, Figs. 3.3–3.6, págs. PDF 92–96).

### 3.1 Etapas del ciclo de instrucción en el curso y en Stallings

La Unidad de Control (UC) es una máquina secuencial sincronizada por reloj que repite continuamente el **ciclo de instrucción** hasta que se apaga el equipo o se ejecuta una instrucción de detención (`HLT`). En el curso (`T06_2025_apunte_cap14_organizacion_cpu_v4.3b.pdf` pág. PDF 3) se distinguen **5 etapas**:

| Etapa del curso | Equivalente en Stallings (Fig. 3.6) | Acción principal y registros involucrados | ¿Se ejecuta siempre? |
|---|---|---|---|
| **1. Fetch** | *Instruction fetch (if)* + *iac* | Copia `PC` al `MAR`, activa lectura `RD` en bus de control, recibe la instrucción por el bus de datos en `MBR` y la carga en `IR`. En largo fijo actualiza `PC` (`PC <- PC + largo`). | **Sí**, en toda instrucción. |
| **2. Decode** | *Instruction operation decoding (iod)* | La UC inspecciona el código binario en `IR` para determinar la operación, los modos de direccionamiento, el origen de los operandos y el destino. En largo variable aquí se conoce cuánto debe avanzar `PC`. | **Sí**, en toda instrucción. |
| **3. Read** | *Operand address calculation (oac)* + *Operand fetch (of)* | Si algún operando está en memoria (o E/S), coloca su dirección efectiva en `MAR`, activa `RD` y trae el dato vía `MBR` hacia la CPU. | **No**: se omite si los operandos son inmediatos o están en registros. |
| **4. Execute** | *Data operation (do)* | La ALU ejecuta la operación indicada sobre los operandos, actualiza las banderas en `PS`/`FLAGS` y, si el destino es un registro, escribe allí el resultado. Si es un salto condicional evaluado como verdadero, reemplaza `PC`. | **Sí** (salvo `NOP`, que no modifica estado visible). |
| **5. Write** | *Operand address calculation (oac)* + *Operand store (os)* | Si el destino está en memoria (o E/S), carga la dirección destino en `MAR`, el resultado en `MBR` y activa `WR`. | **No**: se omite si el resultado queda en un registro o no hay escritura (ej. `CMP`). |

```mermaid
flowchart TD
    START(["Inicio del ciclo"]) --> FETCH["1. Fetch: MAR <- PC, RD=1, IR <- MBR, PC <- PC + tam"]
    FETCH --> DECODE["2. Decode: UC decodifica opcode y modos en IR"]
    DECODE --> CHK_OP{"¿Operando en memoria?"}
    CHK_OP -->|"Si (directo/indirecto)"| READ["3. Read: MAR <- EA, RD=1, Dato <- MBR"]
    CHK_OP -->|"No (registro/inmediato)"| EXEC["4. Execute: ALU opera, actualiza FLAGS, o resuelve salto en PC"]
    READ --> EXEC
    EXEC --> CHK_WR{"¿Resultado a memoria?"}
    CHK_WR -->|"Si (store/destino mem)"| WRITE["5. Write: MAR <- EA_dest, MBR <- res, WR=1"]
    CHK_WR -->|"No (registro o salto)"| NEXT["Siguiente ciclo (volver a Fetch)"]
    WRITE --> NEXT
```

### 3.2 Traza paso a paso en máquina de acumulador (Stallings Fig. 3.4–3.5)

> **Fuente (bibliografía y análisis propio):** Ejemplo clásico de máquina hipotética de 16 bits tomado de `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Cap. 3, Sec. 3.2, págs. libro 71–72 / págs. PDF 94–95), explicitando el movimiento interno a través de `MAR` y `MBR`.

Considérese una máquina de 16 bits con formato `opcode (4 bits) | dirección (12 bits)` (memoria direccionable por palabra de 16 bits) y códigos de operación: `0001` (`1h`) = `LOAD AC` desde memoria, `0010` (`2h`) = `STORE AC` en memoria, `0101` (`5h`) = `ADD` a `AC` desde memoria. El programa está cargado desde la dirección `300h` y los datos `0003h` y `0002h` están en `940h` y `941h`:

```text
Estado inicial de memoria (hexadecimal):
  Mem[300h] = 1940h   ; LOAD  940h
  Mem[301h] = 5941h   ; ADD   941h
  Mem[302h] = 2941h   ; STORE 941h
  Mem[940h] = 0003h   ; operando A = 3
  Mem[941h] = 0002h   ; operando B = 2
  PC = 300h, AC = ????h, IR = ????h
```

| Instrucción | Etapa | Transferencias en registros y buses | Estado al finalizar la etapa (`PC`, `MAR`, `MBR`, `IR`, `AC`, `Mem[941h]`) |
|---|---|---|---|
| **1 (`1940h`)** | **Fetch** | `MAR <- PC (300h)`; `RD=1`; `MBR <- 1940h`; `IR <- 1940h`; `PC <- 301h` | `PC=301h`, `MAR=300h`, `MBR=1940h`, `IR=1940h` |
| **1 (`1940h`)** | **Decode / Read / Execute** | UC lee `opcode=1h` (`LOAD`); `MAR <- 940h`; `RD=1`; `MBR <- 0003h`; `AC <- 0003h` | `PC=301h`, `MAR=940h`, `MBR=0003h`, **`AC=0003h`** |
| **2 (`5941h`)** | **Fetch** | `MAR <- PC (301h)`; `RD=1`; `MBR <- 5941h`; `IR <- 5941h`; `PC <- 302h` | `PC=302h`, `MAR=301h`, `MBR=5941h`, `IR=5941h` |
| **2 (`5941h`)** | **Decode / Read / Execute** | UC lee `opcode=5h` (`ADD`); `MAR <- 941h`; `RD=1`; `MBR <- 0002h`; `AC <- AC + 0002h` | `PC=302h`, `MAR=941h`, `MBR=0002h`, **`AC=0005h`** |
| **3 (`2941h`)** | **Fetch** | `MAR <- PC (302h)`; `RD=1`; `MBR <- 2941h`; `IR <- 2941h`; `PC <- 303h` | `PC=303h`, `MAR=302h`, `MBR=2941h`, `IR=2941h` |
| **3 (`2941h`)** | **Decode / Write** | UC lee `opcode=2h` (`STORE`); `MAR <- 941h`; `MBR <- AC (0005h)`; `WR=1`; `Mem[941h] <- 0005h` | `PC=303h`, `MAR=941h`, `MBR=0005h`, **`Mem[941h]=0005h`** |

*(Nota de relación con el Módulo 03: en `T06_2025_apunte_cap14_organizacion_cpu_v4.3b.pdf` págs. PDF 6–7, la microarquitectura didáctica MIC-1 implementa exactamente estas mismas transferencias `MAR <- PC`, `RD=1`, `IR <- MBR`, `PC <- PC + 1` mediante señales de control `B0..B3`, `L0`, `M0..M3`, `X0`, `F0..F1`, `S0..S1`, `C0..C3` y `ENC`.)*

### 3.3 Visión comparada en RTL: *Basic Computer* (Morris Mano) y `SEQ` Y86-64 (CS:APP)

> **Fuente (bibliografía complementaria):** `Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf` (Cap. 4, Sec. 4-1–4-2, págs. 93–97 / PDF 112–116; Cap. 5, Sec. 5-5, págs. 141–144 / PDF 160–163) y `Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf` (Cap. 4, Sec. 4.1 y 4.3, págs. 391–392 y 420–424 / PDF 383–384 y 412–416).

El **Lenguaje de Transferencia entre Registros (`RTL`)** permite expresar sin ambigüedad qué ocurre en cada pulso de reloj durante el ciclo de instrucción:

```text
Fetch y Decode en Basic Computer (Morris Mano, Cap. 5, págs. 141–144, con Sequence Counter SC):
  T0: AR <- PC                                  ; coloca PC en registro de dirección (S2S1S0 = 010)
  T1: IR <- M[AR], PC <- PC + 1                 ; lee instrucción de memoria y avanza PC en paralelo
  T2: D0..D7 <- Decode IR(12-14),               ; decodifica opcode (3 bits)
      AR <- IR(0-11), I <- IR(15)               ; separa dirección (12 b) y bit de indirección I
  T3: si (D7' & I = 1) -> AR <- M[AR]           ; subciclo indirecto opcional antes de ejecutar
```

| Etapa del curso | *Basic Computer* (Morris Mano, Cap. 5) | Procesador `SEQ` Y86-64 (CS:APP, Sec. 4.3) |
|---|---|---|
| **1. Fetch** | `T0: AR <- PC`; `T1: IR <- M[AR], PC <- PC + 1` | Lee `icode:ifun`, `rA:rB`, `valC` (si aplica) y calcula `valP <- PC + tam` |
| **2. Decode** | `T2: Decode IR(12-14), AR <- IR(0-11), I <- IR(15)` | Lee hasta dos operandos del banco de registros (`valA <- R[rA]`, `valB <- R[rB]`) |
| **3. Read / Ind.** | `T3` indirecto (`AR <- M[AR]`) y lectura a `DR` | En `SEQ`, el acceso a memoria de datos se unifica en la etapa *Memory* |
| **4. Execute** | ALU opera sobre `AC` y `DR` | `valE <- valB OP valA` (o `valB + valC` para `EA`), actualiza `CC` (`ZF, SF, OF`) |
| **5. Write / PC** | Escribe `M[AR] <- AC` o `DR` y limpia `SC <- 0` | *Memory* (`M[valE]`), *Write back* (`R[rB] <- valE`) y *PC update* (`PC <- valP`) |

---

---

## Anexo A: Siglas y variables de este documento

> **Fuente:** Consolidado de apuntes oficiales (`T06_2025_apunte_cap12`, `cap13`, `cap14`), `2026_guia_p2_02_maquina_logica_y_von_neumann.pdf` (págs. PDF 10–11) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf`.

| Sigla / Símbolo | Inglés / Origen | Significado en español |
|---|---|---|
| **AC** | *Accumulator* | Registro acumulador (operando y destino implícito en 1 dirección) |
| **AR / DR** | *Address / Data Register* | Registros equivalentes a `MAR` y `MBR`/`MDR` en Morris Mano |
| **AL / AX / BX / DL** | *8086 Registers* | Registro acumulador (`AX`/`AL`), base (`BX`) y byte bajo de datos (`DL`) |
| **ALU** | *Arithmetic Logic Unit* | Unidad aritmético-lógica |
| **ARM** | *Advanced RISC Machine* | Familia de arquitecturas RISC dominante en dispositivos móviles |
| **B / KB / MB / TB / EB** | *Byte / Kilo / Mega / Tera / Exabyte* | Unidades binarias (`1 B = 8 bits`, `2^10`, `2^20`, `2^40`, `2^60 B`) |
| **C / N / V / Z** | *Carry / Negative / oVerflow / Zero* | Banderas de acarreo, signo negativo, desborde y resultado cero |
| **C2** | — | Representación de enteros con signo en complemento a 2 |
| **CAD** | *Computer-Aided Design* | Diseño asistido por computadora |
| **CISC** | *Complex Instruction Set Computer* | Computadora de conjunto de instrucciones complejo |
| **CPU** | *Central Processing Unit* | Unidad central de proceso |
| **DS / ES / SS** | *Data / Extra / Stack Segment* | Registros de segmento de datos, extra y pila en el 8086 |
| **E / E'** | *State / Next State* | Estado actual y próximo estado en una máquina de estados |
| **E/S** | *Input / Output (I/O)* | Entrada y salida |
| **EA** | *Effective Address* | Dirección efectiva donde se encuentra un operando en memoria |
| **EDVAC / ENIAC** | *Electronic Discrete Variable / Numerical Integrator...* | Primeras computadoras electrónicas (EDVAC 1945/1949 con programa almacenado) |
| **FPGA** | *Field-Programmable Gate Array* | Matriz de compuertas programable en campo |
| **G / H** | — | Función booleana de salida (`Y = G(X,E)`) y de próximo estado (`E' = H(X,E)`) |
| **IN / OUT** | *Input / Output port* | Instrucciones dedicadas de lectura/escritura en puertos de E/S aislada |
| **IP / PC** | *Instruction Pointer / Program Counter* | Puntero o contador de próxima instrucción |
| **IR** | *Instruction Register* | Registro interno que retiene la instrucción en ejecución |
| **L1 / L1-D / L1-I / L2** | *Level 1 / Data / Instruction / Level 2 Cache* | Cachés de nivel 1 (datos e instrucciones) y nivel 2 |
| **MAR** | *Memory Address Register* | Registro de dirección hacia el bus de direcciones |
| **MBR / MDR** | *Memory Buffer / Data Register* | Registro de intercambio conectado al bus de datos |
| **MEM** | *Memory* | Memoria principal |
| **MIPS** | *Microprocessor without Interlocked Pipeline Stages* | Procesador RISC originado en Stanford |
| **PS / FLAGS** | *Processor Status* | Registro de estado del procesador y banderas |
| **RAM** | *Random Access Memory* | Memoria de acceso aleatorio (lectura y escritura) |
| **RD / WR** | *Read / Write* | Señales de control de lectura y escritura en memoria |
| **RISC** | *Reduced Instruction Set Computer* | Computadora de conjunto de instrucciones reducido |
| **ROM** | *Read Only Memory* | Memoria de solo lectura |
| **RTL** | *Register Transfer Language* | Notación simbólica de transferencias entre registros (`AR <- PC`) |
| **SC** | *Sequence Counter* | Contador de secuencia temporal (`T0, T1, T2...`) en Morris Mano |
| **SI** | *Source Index* | Registro índice fuente del 8086 |
| **SP** | *Stack Pointer* | Puntero al tope de la pila |
| **SPARC** | *Scalable Processor Architecture* | Procesador RISC originado en Berkeley |
| **UC** | *Control Unit* | Unidad de control |
| **X / Y** | — | Entradas actuales y salidas actuales de la máquina lógica |

---

---

## Anexo B: Registro completo de fuentes citadas

| Archivo en el repositorio | Tipo | Secciones respaldadas |
|---|---|---|
| `MaterialEnEVAYOpenFING/Temario/09_Maquina_Logica_General/Notas_12_Maquina_Logica_General_2025_v4.3a.pdf` | Apunte oficial | Portada y Sección 1 |
| `MaterialEnEVAYOpenFING/Temario/09_Maquina_Logica_General/Notas_13_Arquitectura_Von_Neumann_2025_v4.3a.pdf` | Apunte oficial | Secciones 2, 4, 5, 6 |
| `MaterialEnEVAYOpenFING/OpenFING/Teorico_2022/2022_clase_12_maquina_logica_y_von_neumann.md` | Transcripción Clase 12 (2022) | Portada, Secciones 1, 2, 4, 5, 6 |
| `MaterialEnEVAYOpenFING/OpenFING/Teorico_2022/2022_clase_13_cpu_instrucciones_y_registros.md` | Transcripción Clase 13 (2022) | Secciones 2, 3 |
| `MaterialEnEVAYOpenFING/OpenFING/Teorico_2014/2014_clase_12_demo_maxplus2_y_maquina_logica_general.md` | Transcripción Clase 12 (2014) | Portada, Sección 1 |
| `MaterialEnEVAYOpenFING/OpenFING/Teorico_2014/2014_clase_13_arquitectura_von_neumann.md` | Transcripción Clase 13 (2014) | Secciones 2, 4, 5, 6 |
| `MaterialEnEVAYOpenFING/Material_Complementario_No_Oficial/Guia_Segundo_Parcial_2026/2026_guia_p2_02_maquina_logica_y_von_neumann.pdf` | Guía previa v2 | Portada y Secciones 1, 2, 4, 6, 8, 9, Anexo A |
| `MaterialEnEVAYOpenFING/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` | Bibliografía (8.ª ed.) | Secciones 2, 3, 5, 8, Anexo A |
| `MaterialEnEVAYOpenFING/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf` | Bibliografía (Cap. 4.1–4.3, págs. 93–101; Cap. 5.2, 5.5, págs. 129–131, 141–144) | Portada, Secciones 2, 3, Anexo A |
| `MaterialEnEVAYOpenFING/Bibliografia/Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf` | Bibliografía (Cap. 4.1, 4.3, págs. 391–392, 420–424) | Portada, Sección 3 |
