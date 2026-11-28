---
titulo: "11 · Microprocesador Intel 8086 y Programación en Ensamblador"
modulo: "11"
tema_eva: "Temario/11_Arquitectura_Intel_x86"
estilo: "v2"
estado: "piloto"
fecha: "2026-11-24"
fuentes_principales:
  - "Material_Curso/Temario/11_Arquitectura_Intel_x86/Notas_8086_Microprocesador_General_2011_v2.2.pdf"
  - "Material_Curso/Material_Curso_Anterior/Notas de teórico 2025 y 2024-20261125/2024/8086-parte-1.pdf"
  - "Material_Curso/Material_Curso_Anterior/Notas de teórico 2025 y 2024-20261125/2024/8086-parte-2.pdf"
  - "Material_Curso/Temario/11_Arquitectura_Intel_x86/Notas_8086_Parte1_Ensamblador_y_Memoria_2016.pdf"
  - "Material_Curso/Temario/11_Arquitectura_Intel_x86/cartillaIntel.pdf"
  - "Material_Curso/OpenFING/Teorico_2022/2022_clase_14_microprocesador_8086_1.md"
  - "Material_Curso/OpenFING/Teorico_2022/2022_clase_15_microprocesador_8086_2.md"
fuentes_complementarias:
  - "Material_Curso/Temario/11_Arquitectura_Intel_x86/Notas_8086_Parte3_Interrupciones_y_DMA_2017.pdf"
  - "Material_Curso/Temario/11_Arquitectura_Intel_x86/Practico07_2026.pdf"
  - "Material_Curso/Temario/11_Arquitectura_Intel_x86/Práctico 8.pdf"
  - "Material_Curso/Temario/11_Arquitectura_Intel_x86/taller07.pdf"
  - "Material_Curso/Temario/11_Arquitectura_Intel_x86/taller08.pdf"
  - "Material_Curso/Material_Complementario_No_Oficial/Guia_Segundo_Parcial_2026/2026_guia_p2_08_microprocesador_8086.pdf"
  - "Material_Curso/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf"
  - "Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm"
  - "Material_Curso/Material_Complementario_No_Oficial/Practicos_Resueltos_Estudiantes/Practico_07/Ejercicios Resueltos.pdf"
  - "Material_Curso/Material_Complementario_No_Oficial/Practicos_Resueltos_Estudiantes/Practico_08/Ejercicios Resueltos.pdf"
  - "Material_Curso/Bibliografia/Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf"
  - "Material_Curso/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf"
---

# 11 · Microprocesador Intel 8086 y Programación en Ensamblador

> **Material de estudio integrado (Piloto · Estilo v2)** · Arquitectura de Computadoras (Facultad de Ingeniería, UdelaR)
>
> **Cobertura de fuentes:** Apuntes teóricos del curso (`Tema_07_Microprocesador_8086` y `Tema_08_Entrada_Salida_e_Interrupciones`), transcripciones de las Clases 14 y 15 (2022), diapositivas de Prácticos 7, 8 y 10 (2026), Prácticos y Talleres 7–8 (2026), Parciales 2011–2025, Examen Diciembre 2014, bibliografía de Stallings (8.ª ed.), guía previa `2026_guia_p2_08_microprocesador_8086.pdf`, auditoría técnica propia y tu Laboratorio 1 (`obligatorio.asm`, 2023).

## Guía rápida de evaluación en el Segundo Parcial

> **Fuente (guía previa y Clase 14 (2022)):** Paráfrasis esquemática de `2026_guia_p2_08_microprocesador_8086.pdf` (pág. 1) y `T07_2022_clase_14_microprocesador_8086_1.md` (`p020`, `01:35:49–01:40:51`).

| Qué suele evaluarse en el parcial | Dónde está en esta guía |
|---|---|
| Arquitectura 8086 vs 8088, obtención de instrucciones y buses | Sección 1 |
| Registros internos, orden *little-endian* y banderas de estado | Secciones 2 y 3 |
| Direcciones físicas, segmentación, solapamiento y alineación par/impar | Sección 3 |
| Los 4 modos de direccionamiento oficiales y sintaxis válida | Sección 4 |
| Repertorio de instrucciones, multiplicación/división y mapa de la cartilla | Sección 5 |
| Directivas, estructuras de control, arreglos y registros compuestos | Sección 6 |
| Procedimientos, pila, llamadas cercanas/lejanas y convención del marco base | Sección 7 |
| Recursión sobre árboles/listas, consumo de pila y casos reales (2024, 2025 y Lab 1) | Sección 8 |
| Tabla de vectores de interrupción, retorno de interrupción e instalación | Sección 9 |
| Ejercicios completos de Talleres 7 y 8, mapa de prácticos y errores frecuentes | Sección 10 |

| Qué te entregan en el parcial | Qué debés dominar sin mirar |
|---|---|
| La cartilla reducida oficial del procesador 8086 (`T07_2016_cartilla_instrucciones_8086.pdf`). | Convertir direcciones segmentadas a físicas y detectar solapamientos. |
| No hace falta memorizar qué banderas modifica cada instrucción individual. | Distinguir saltos condicionales con signo frente a sin signo. |
| No está permitido llevar calculadora ni apuntes personales. | Dibujar la pila paso a paso, retirar parámetros y contar el consumo máximo. |

---

## 1. Arquitectura interna del 8086/8088, cola de Prefetch y buses

> **Siglas de esta sección**
> - **ALU** (*Arithmetic Logic Unit*): unidad aritmético-lógica
> - **BIU** (*Bus Interface Unit*): unidad de interfaz con el bus
> - **CISC** (*Complex Instruction Set Computer*): computadora de repertorio complejo de instrucciones
> - **CPU** (*Central Processing Unit*): unidad central de proceso
> - **CS** (*Code Segment*): registro de segmento de código
> - **E/S** (*Input / Output*): entrada y salida
> - **EU** (*Execution Unit*): unidad de ejecución
> - **FLAGS**: registro de banderas de estado y control
> - **IBM** (*International Business Machines*): fabricante de la primera PC con procesador 8088
> - **IN / OUT**: instrucciones de lectura y escritura de puertos de E/S
> - **IP** (*Instruction Pointer*): puntero de próxima instrucción
> - **PC** (*Personal Computer*): computadora personal

> **Fuente (apuntes y Clase 14 (2022)):** Resumen esquemático basado en `T07_2014_apunte_8086_introduccion_parte1.pdf` (págs. PDF 3–4 y 35), `T07_2011_apunte_8086_notas_curso_v2.2.pdf` (pág. PDF 3), `T07_2016_apunte_8086_clase1_general.pdf` (pág. PDF 3), `T07_2022_clase_14_microprocesador_8086_1.md` (`p007`–`p009`, `00:30:21–00:45:24`) y `2026_guia_p2_08_microprocesador_8086.pdf` (págs. 1–2).

| Rasgo arquitectónico | Intel 8086 | Intel 8088 (primera PC de IBM) | Impacto en programación y hardware |
|---|---|---|---|
| Tamaño de palabra interna | 16 bits | 16 bits | Registros, ALU y caminos internos operan en 16 bits |
| Bus de datos externo | 16 bits | 8 bits | El 8088 lee palabras de 16 bits en 2 accesos para abaratar placas |
| Bus de direcciones | 20 bits | 20 bits | Direcciona hasta `2^20 B = 1 MB` (`00000h` a `FFFFFh`) |
| Repertorio de instrucciones | CISC (1 a 6 B) | CISC (1 a 6 B) | Instrucciones de largo variable, multiplicación y división por hardware |
| Orden de bytes en memoria | *Little-endian* | *Little-endian* | El byte bajo se almacena primero (dirección menor) |
| Espacio de E/S | Aislado (64K puertos) | Aislado (64K puertos) | Solo se accede mediante `IN` y `OUT`, separado de la RAM |

> **Nota histórica (Clase 14 (2022), `00:30:21–00:35:19`):** Intel mantuvo compatibilidad hacia atrás con su procesador previo de 8 bits (8080) mediante segmentación; Motorola diseñó una arquitectura incompatible desde cero y perdió cuota frente al ecosistema de software de la PC.

### Organización interna: interfaz con el bus y unidad de ejecución

> **Fuente:** *(Conocimiento externo complementario de arquitectura 8086 integrado sobre `T07_2014_apunte_8086_introduccion_parte1.pdf` pág. PDF 3 y análisis integrado en este módulo líneas 98–122).*

```mermaid
flowchart LR
    MEM["Memoria Principal 1 MB (direcciones de 20 bits)"]
    subgraph BIU["BIU: Unidad de Interfaz de Bus"]
        SEG["Segmentos CS, DS, SS, ES"]
        SUM["Sumador 20 bits (SEG x 16 + DESP)"]
        PRE["Cola de Prefetch (lee bytes por adelantado)"]
        SEG --> SUM
    end
    subgraph EU["EU: Unidad de Ejecucion"]
        DEC["Decodificador y Control"]
        REG["Registros AX, BX, CX, DX, SI, DI, BP, SP"]
        ALU["ALU de 16 bits y FLAGS"]
        DEC --> ALU
        REG --> ALU
    end
    MEM <-->|"Bus de datos (16 o 8 bits) y direcciones (20 bits)"| SUM
    MEM -->|"Lectura anticipada en CS:IP"| PRE
    PRE -->|"Instrucciones de 1 a 6 B"| DEC
    EU <-->|"Offsets efectivos de 16 bits"| SUM
```

- **Obtención de la próxima instrucción (*Práctico 7 · Pregunta a*, `T07_2026_practico_07_assembler_8086.pdf` pág. 1):** la dirección física se calcula como `CS × 16 + IP`. La unidad de interfaz va leyendo bytes por adelantado hacia la cola de *Prefetch* para no frenar a la ALU mientras decodifica. Como las instrucciones miden entre 1 y 6 bytes, `IP` avanza según el largo de la instrucción ejecutada (y se reemplaza ante saltos o llamadas).
- **Acceso alineado frente a desalineado (*Parcial 2023 · Pregunta 3*, conocimiento complementario):** el bus externo de datos de 16 bits del 8086 se divide en banco bajo (direcciones pares, `D0..D7`) y banco alto (direcciones impares, `D8..D15`). Leer o escribir una palabra en una dirección **par** toma **1 ciclo de bus**; en una dirección **impar** requiere **2 ciclos de bus**.

---

## 2. Registros internos del 8086 y banderas (`FLAGS`)

> **Siglas de esta sección**
> - **AF** (*Auxiliary carry Flag*): bandera de acarreo auxiliar
> - **AH / AL**: byte alto (*High*) y byte bajo (*Low*) de `AX`
> - **AX / BX / CX / DX**: registros acumulador, base, contador y datos
> - **BH / BL / CH / CL / DH / DL**: mitades alta y baja de `BX`, `CX` y `DX`
> - **BP / SP**: puntero base (*Base Pointer*) y puntero de pila (*Stack Pointer*)
> - **CF** (*Carry Flag*): bandera de acarreo o préstamo (sin signo)
> - **CLD / STD** (*Clear / Set Direction Flag*): ponen `DF = 0` / `DF = 1`
> - **CLI / STI** (*Clear / Set Interrupt Flag*): deshabilitan (`IF = 0`) / habilitan (`IF = 1`) interrupciones
> - **DF** (*Direction Flag*): bandera de dirección para instrucciones de cadenas
> - **DI / SI**: índice destino (*Destination Index*) e índice fuente (*Source Index*)
> - **DIV / MUL**: división y multiplicación enteras sin signo
> - **DS / ES / SS**: segmentos de datos (*Data*), extra (*Extra*) y pila (*Stack*)
> - **IF** (*Interrupt Flag*): bandera de habilitación de interrupciones enmascarables
> - **JMP / CALL / RET**: salto incondicional, llamada a subrutina y retorno
> - **OF** (*Overflow Flag*): bandera de desborde con signo
> - **PF** (*Parity Flag*): bandera de paridad
> - **REP**: prefijo de repetición controlado por `CX`
> - **SF** (*Sign Flag*): bandera de signo
> - **TF** (*Trap Flag*): bandera de ejecución paso a paso (*trace*)
> - **ZF** (*Zero Flag*): bandera de resultado cero

> **Fuente (apuntes, bibliografía y Clase 14 (2022)):** Resumen esquemático de `T07_2014_apunte_8086_introduccion_parte1.pdf` (págs. PDF 9–11 y 16), `T07_2022_clase_14_microprocesador_8086_1.md` (`p010`–`p011`, `00:45:24–00:55:17`), `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Sec. 12.5, pág. libro 461–463 / págs. PDF 484–486) y `2026_guia_p2_08_microprocesador_8086.pdf` (págs. 2–3).

### Mapa visual de los 14 registros (12 visibles + 2 parcialmente visibles)

```text
+-----------------------------------+-----------------------------------+
|      GENERALES (16 bits = H:L)    |       SEGMENTOS (16 bits)         |
+-----------------+-----------------+-----------------------------------+
|  AH (8b)        |  AL (8b)        |  CS  Segmento de código           |
|  BH (8b)        |  BL (8b)        |  DS  Segmento de datos            |
|  CH (8b)        |  CL (8b)        |  SS  Segmento de pila             |
|  DH (8b)        |  DL (8b)        |  ES  Segmento extra             |
+-----------------+-----------------+-----------------------------------+
|     ÍNDICES Y PUNTEROS (16 bits)  |     PARCIALMENTE VISIBLES         |
+-----------------------------------+-----------------------------------+
|  SI  Índice fuente                |  IP     Puntero de instrucción    |
|  DI  Índice destino               |  FLAGS  [--|--|--|--|O|D|I|T|S|Z|-|A|-|P|-|C]
|  BP  Base del marco en pila       +-----------------------------------+
|  SP  Tope de la pila              |
+-----------------------------------+
```

> **Fuente (Lab 1):** En `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm` (`Laboratorio1/Documentacion/CONCEPTOS_DE_8086.md` líneas 9–20), cada registro sigue su rol idiomático: `AX` lee/escribe puertos (`20`, `21`, `22`), `BX` guarda alturas y límites, `CX` cuenta ciclos en `reiniciarMemoria`, `DX` resguarda la dirección de retorno, `SI`/`DI` recorren nodos del árbol y `SP` gestiona llamadas recursivas.

| Registro | Visibilidad | Uso implícito ("personalidad") | ¿Direcciona memoria dentro de `[...]`? |
|---|---|---|---|
| `AX` (`AH:AL`) | Totalmente visible | Operando y resultado de `MUL`/`DIV`; único destino/fuente válido de `IN`/`OUT` | **No** (es ilegal escribir `[AX]`) |
| `BX` (`BH:BL`) | Totalmente visible | Registro base para indexar memoria por defecto sobre `DS` | **Sí** |
| `CX` (`CH:CL`) | Totalmente visible | Contador de bucles (`LOOP`/`REP`); `CL` indica desplazamientos (`SHL AX, CL`) | **No** |
| `DX` (`DH:DL`) | Totalmente visible | Mitad alta del par `DX:AX` en `MUL`/`DIV` de 16 bits; puerto mayor a 255 en `IN`/`OUT` | **No** |
| `SI`, `DI` | Totalmente visibles | Índices de origen (`DS:SI`) y destino (`ES:DI` en cadenas) | **Sí** |
| `BP`, `SP` | Totalmente visibles | `SP` apunta al último dato en pila; `BP` fija marco estable en `SS` | **Sí (`BP`)** / No (`SP`) |
| `CS, DS, SS, ES` | Totalmente visibles | Apuntan al inicio (`/ 16`) de cada segmento activo; no admiten `MOV DS, 1000h` | Prefijo externo (`ES:[BX]`) |
| `IP`, `FLAGS` | Parcialmente visibles | No se modifican con `MOV`; los alteran `JMP`/`CALL`/`RET`/`INT` y la ALU | **No** |

### Banderas (`FLAGS`) y diferencia entre `CF` y `OF`

> **Fuente:** Resumen de `T07_2016_cartilla_instrucciones_8086.pdf` (pág. PDF 2), `T07_2014_apunte_8086_introduccion_parte1.pdf` (pág. PDF 11), `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (pág. PDF 486) y `2026_guia_p2_08_microprocesador_8086.pdf` (pág. 3).

| Bandera | Tipo | Vale 1 cuando... | Uso típico |
|---|---|---|---|
| `CF` | Estado | Hay acarreo (suma) o préstamo (resta) en aritmética **sin signo** | Saltos `JA`/`JB`, `ADC`, `SBB` |
| `ZF` | Estado | El resultado de la operación es exactamente `0` | Saltos `JE`/`JZ`, `JNE`/`JNZ` |
| `SF` | Estado | El bit más significativo del resultado es `1` (negativo en complemento a 2) | Saltos con signo y `JS`/`JNS` |
| `OF` | Estado | El resultado **con signo** no cabe en el ancho del operando (desborde Ca2) | Saltos `JG`/`JL`, `JO`/`JNO` |
| `PF` | Estado | El byte bajo del resultado contiene cantidad par de bits en `1` | Verificación de paridad |
| `AF` | Estado | Acarreo entre bit 3 y bit 4 (nibble bajo) | Aritmética decimal (BCD) |
| `IF` | Control | Se habilita la atención a interrupciones enmascarables | `CLI` (`0`), `STI` (`1`) |
| `DF` | Control | Las instrucciones de cadenas decrementan `SI`/`DI` (si `0`, incrementan) | `CLD` (`0`), `STD` (`1`) |
| `TF` | Control | Ejecución paso a paso por interrupción de traza | Depuración |

**Cálculo comparativo en 8 bits (`CF` vs `OF`):**

```text
FFh + 01h = 00h  ; sin signo: 255 + 1 = 256 (no cabe en 8 bits)  -> CF = 1
                 ; con signo: -1 + 1 = 0 (cabe en -128..127)    -> OF = 0

7Fh + 01h = 80h  ; sin signo: 127 + 1 = 128 (cabe en 0..255)    -> CF = 0
                 ; con signo: +127 + 1 = +128 (en Ca2 dio -128) -> OF = 1

80h + 80h = 00h  ; sin signo: 128 + 128 = 256                   -> CF = 1
                 ; con signo: -128 + (-128) = -256              -> OF = 1

40h + 30h = 70h  ; sin signo: 64 + 48 = 112                     -> CF = 0
                 ; con signo: +64 + 48 = +112                   -> OF = 0
```

---

## 3. Modelo de memoria segmentado, solapamiento y *little-endian*

> **Siglas de esta sección**
> - **B / KB / MB**: byte (8 bits) / kilobyte (`1024 B`) / megabyte (`1024 KB`)
> - **DESP**: desplazamiento (*offset*) dentro de un segmento (16 bits)
> - **SEG**: valor contenido en un registro de segmento (`CS`, `DS`, `SS` o `ES`)

> **Fuente (apuntes, Clase 14 (2022) y Stallings):** Síntesis de `T07_2011_apunte_8086_notas_curso_v2.2.pdf` (pág. PDF 3), `T07_2014_apunte_8086_introduccion_parte1.pdf` (págs. PDF 4–6), `T07_2014_apunte_8086_introduccion_parte2.pdf` (págs. PDF 14–15), `T07_2016_apunte_8086_clase1_general.pdf` (pág. PDF 23), `T07_2022_clase_14_microprocesador_8086_1.md` (`p008`, `p013`–`p015`, `p018`, `00:35:21–01:25:46`) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Appendix 10B, pág. libro 396 / PDF 419).

### Formación de la dirección física de 20 bits

```mermaid
flowchart LR
    S["Registro de Segmento SEG (16 bits)"] -->|"Desplaza 4 bits izq. (x 16)"| S20["Base de segmento 20 bits (SEG0h)"]
    D["Desplazamiento DESP (16 bits)"] --> ADD["Sumador de 20 bits"]
    S20 --> ADD
    ADD --> FIS["Direccion Fisica 20 bits (00000h .. FFFFFh)"]
```

```text
Fórmula: Dirección física = SEG × 16 + DESP     ; en hexadecimal, SEG × 16 agrega un 0 a la derecha
Ejemplo: 1234:0005 -> 12340h + 0005h = 12345h   ; dirección lineal de 20 bits (5 dígitos hex)
```

- Cada segmento comienza en una **frontera múltiplo de 16 bytes** (termina en `0h`) y mide **64 KB** (`DESP` de `0000h` a `FFFFh`).
- Hay **65 536** segmentos posibles (`2^16`), de los cuales **4 están activos simultáneamente** (`CS`, `DS`, `SS`, `ES`).

### Solapamiento de segmentos y riesgo de corrupción

> **Fuente (*Práctico 7 (2026) · Pregunta d* y Clase 14 (2022)):** `T07_2026_practico_07_assembler_8086.pdf` (pág. 1), `T07_2022_clase_14_microprocesador_8086_1.md` (`p015`, `01:10:41–01:15:44`) y análisis integrado en este módulo (líneas 118–120).

```text
Espacio lineal de 1 MB:
  10000h +------------------------+  <- Inicio de DS = 1000h
         |  Solo DS               |
  18000h +------------------------+  <- Inicio de ES = 1800h (inicia < 64 KB después de DS)
         |  ZONA SOLAPADA         |  <- 1000:8010 = 1800:0010 = 1801:0000 = 18010h física
  1FFFFh +------------------------+  <- Fin de DS (10000h + FFFFh)
         |  Solo ES               |
  27FFFh +------------------------+  <- Fin de ES (18000h + FFFFh)
```

- **Riesgo crítico en 8086 puro:** al no existir protección de memoria por hardware entre segmentos, si `SS` y `DS` se solapan, los `PUSH` de la pila pueden sobrescribir variables globales; si `CS` se solapa con `DS`/`ES`, escribir un dato puede corromper instrucciones ejecutables.

### Ordenamiento *little-endian* en memoria

> **Fuente:** `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Appendix 10B, pág. libro 396 / PDF 419), `T07_2022_clase_14_microprocesador_8086_1.md` (`p018`, `01:20:45–01:25:46`) y `T07_2022_clase_15_microprocesador_8086_2.md` (`p002`, `00:05:03–00:10:04`).

```text
Registro AX = 1234h  (AH = 12h parte alta, AL = 34h parte baja)
Al ejecutar: MOV ES:[1000h], AX

  Dirección   Contenido   Explicación
  ES:1000h -> [ 34h ]     ; byte menos significativo en dirección menor (little-endian)
  ES:1001h -> [ 12h ]     ; byte más significativo en dirección mayor

Nota sobre strings: 'hola' en DB queda [68h][6Fh][6Ch][61h] SIN invertirse,
porque cada carácter es un dato independiente de 1 byte (Stallings pág. 396).
```

### Ejercicios cortos resueltos sobre segmentación y buses

- **Ejercicio 3.1 — *Quiz de la Clase 14 (2022)*** (`T07_2022_clase_14_microprocesador_8086_1.md`, `p015`, `01:10:41–01:15:44`; `2026_guia_p2_08_microprocesador_8086.pdf`, pág. 4):
  ¿Con qué valor de `CS` de `{3200h, 5200h, 3000h, 0100h}` se puede alcanzar la dirección física `31002h`?

```text
Despeje: DESP = 31002h - CS × 16    ; condición válida: 0000h <= DESP <= FFFFh
CS = 3200h -> 31002h - 32000h < 0   ; segmento empieza después de 31002h (inválido)
CS = 5200h -> 31002h - 52000h < 0   ; segmento empieza después de 31002h (inválido)
CS = 3000h -> 31002h - 30000h = 1002h ; cabe en 16 bits -> 3000:1002 (VÁLIDO)
CS = 0100h -> 31002h - 01000h = 30002h ; excede FFFFh (más de 64 KB, inválido)
```

- **Ejercicio 3.2 — *Presentación del Práctico 7*** (`T07_2026_diapo_practico_07_assembler_8086.pdf`, pág. PDF 3; `2026_guia_p2_08_microprocesador_8086.pdf`, pág. 19):
  Dar tres pares `SEG:DESP` equivalentes a la dirección física `0x0CAFE`.

```text
Opción A: 0000:CAFE  ->  00000h + CAFEh = 0CAFEh  ; segmento base mínimo
Opción B: 0CAF:000E  ->  0CAF0h + 000Eh = 0CAFEh  ; desplazamiento mínimo posible
Opción C: 0C00:0AFE  ->  0C000h + 0AFEh = 0CAFEh  ; desplazamiento intermedio válido
```

- **Ejercicio 3.3 — *Parcial 22/11/2023 · Pregunta 3*** (`2023_parcial_solucion.pdf`, pág. PDF 4; `2026_guia_p2_08_microprocesador_8086.pdf`, pág. 17):
  ¿Qué valores aparecen en los buses al ejecutar la última instrucción?

```asm
MOV BX, 0xD440       ; BX = D440h
MOV ES, BX           ; ES = D440h (requiere pasar por BX, no admite inmediato directo)
XOR BL, BL           ; borra byte bajo de BX -> BX = D400h (ES sigue en D440h)
MOV AX, 0x8086       ; AX = 8086h (AH = 80h, AL = 86h)
MOV ES:[BX], AX      ; escribe palabra 8086h en ES:D400h
```

```text
Bus de direcciones = D440h × 16 + D400h = D4400h + D400h = 0xE1800 (20 bits)
Bus de datos       = 0x8086 (dirección 0xE1800 es par -> 1 ciclo de bus:
                     86h en mitad baja D0..D7 y 80h en mitad alta D8..D15)
```

---

## 4. Los 4 modos de direccionamiento oficiales y sintaxis de `[...]`

> **Siglas de esta sección**
> - **DESP**: desplazamiento constante en el cálculo efectivo de memoria

> **Fuente (apuntes oficiales, taller y Lab 1):** Cita y adaptación esquemática de `T07_2011_apunte_8086_notas_curso_v2.2.pdf` (págs. PDF 4–5), `T07_2014_apunte_8086_introduccion_parte1.pdf` (págs. PDF 12–14), `T07_2026_taller_07_assembler_8086.pdf` (Ej. 1a, pág. PDF 1), `T07_2016_cartilla_instrucciones_8086.pdf` (pág. PDF 2) y `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm` (análisis integrado en este módulo líneas 41–68).

### Tabla oficial de los 4 modos de direccionamiento

| Modo oficial (`T07_2011`) | Significado | Ubicación del dato | Ejemplo del curso y del Lab 1 (`obligatorio.asm`) |
|---|---|---|---|
| **1. Registro** | El operando es un registro de 8 o 16 bits | Dentro de la CPU | `MOV AX, BX` · Lab 1: `mov si, 0` / `cmp AX, CX` |
| **2. Valor o Inmediato** | Constante numérica codificada en la instrucción | En el flujo de código (solo fuente) | `MOV AX, 500` · Lab 1: `mov ax, CODIGO_BITACORA` |
| **3. Directo (a memoria)** | Desplazamiento escrito explícitamente en la instrucción | `DS:[desp]` (o prefijo `SEG:`) | `MOV AL, [127]` · Lab 1: `mov word ptr [num], ax` |
| **4. Indirecto (e Indizado)** | Desplazamiento calculado con registros permitidos y/o constante | `DS:[...]` (`SS:[...]` si usa `BP`) | `MOV AL, [BX]` / `MOV AL, [BX+SI+15]` · Lab 1: `mov ax, ES:[si+2]` |

### Gramática válida y combinaciones prohibidas (`T07_2011`, pág. PDF 5; `Cartilla`, pág. PDF 2)

```text
Formas legales dentro de [ ... ]:
  1) { BX | BP } [ + { SI | DI } ] [ + desplazamiento ]
  2) { SI | DI } [ + desplazamiento ]
  3) desplazamiento                                      (modo directo)

Combinaciones ILEGALES en 8086:
  MOV AX, [AX]        ; AX, CX y DX nunca direccionan memoria
  MOV AX, [BX+BP]     ; prohibido combinar dos registros base (BX con BP)
  MOV AX, [SI+DI]     ; prohibido combinar dos registros índice (SI con DI)
  MOV [BX], [SI]      ; prohibido dos operandos en memoria en una misma instrucción
  MOV DS, 1000h       ; prohibido cargar inmediato directo a un registro de segmento
```

### Segmento por defecto y anulación por prefijo

| Si la dirección efectiva utiliza... | Segmento usado por defecto | Anulación explícita con prefijo |
|---|---|---|
| `IP` | `CS` | No modificable directamente |
| `SP` o `BP` | `SS` (pila) | `MOV AX, DS:[BP+4]` |
| `BX`, `SI`, `DI` o constante directa `[1000h]` | `DS` (datos) | `MOV AX, ES:[BX]` (como en Lab 1) |
| `DI` en instrucciones de cadenas | `ES` (extra) | Según prefijo fuente |

---

## 5. Juego de instrucciones, saltos y mapa de la cartilla oficial

> **Siglas de esta sección**
> - **ADC / SBB**: suma con acarreo / resta con préstamo
> - **CBW / CWD**: extensión de signo *Convert Byte to Word* (`AL→AX`) / *Convert Word to Doubleword* (`AX→DX:AX`)
> - **CMP**: resta sin guardar resultado que solo actualiza `FLAGS`
> - **IDIV / IMUL**: división y multiplicación con signo
> - **INT / IRET**: interrupción por software y retorno de interrupción
> - **JA / JB / JAE / JBE**: saltos sin signo (*Above / Below*)
> - **JG / JL / JGE / JLE**: saltos con signo (*Greater / Less*)
> - **JE / JZ / JNE / JNZ**: saltos por igualdad (`ZF = 1`) o desigualdad (`ZF = 0`)
> - **JC / JO / JS**: saltos si `CF = 1`, `OF = 1` o `SF = 1`
> - **NEG / NOT**: negación aritmética Ca2 (`0 - op`) y negación lógica bit a bit
> - **PUSHF / POPF**: apila o desapila el registro `FLAGS` completo (2 B)
> - **ROL / ROR**: rotación bit a bit a izquierda o derecha
> - **SAL / SAR / SHL / SHR**: corrimientos aritméticos y lógicos (`1` o `CL` bits)
> - **STC / CLC**: pone `CF = 1` o `CF = 0`

> **Fuente (cartilla oficial, apuntes y auditoría):** Basado en `T07_2016_cartilla_instrucciones_8086.pdf` (págs. PDF 1–2), `T07_2011_apunte_8086_notas_curso_v2.2.pdf` (págs. PDF 6–33), `2026_guia_p2_08_microprocesador_8086.pdf` (págs. 5–6) y análisis integrado en este módulo (líneas 72–95).

### Familias principales y cuidados críticos

| Grupo | Instrucciones clave | Efecto y restricción crítica |
|---|---|---|
| Transferencia | `MOV op1, op2` | `op1 ← op2`; prohíbe memoria-memoria e inmediato a registro de segmento |
| Aritmética | `ADD`, `SUB`, `ADC`, `SBB`, `INC`, `DEC` | `INC`/`DEC` **no** alteran `CF`; sí actualizan `OF`, `SF`, `ZF`, `AF`, `PF` |
| Comparación | `CMP op1, op2` | Calcula `op1 - op2` solo para banderas; **requiere `BYTE PTR`/`WORD PTR`** si ambos operandos tienen tamaño ambiguo (`CMP [BX], 0`) |
| Lógica | `AND`, `OR`, `XOR`, `NOT` | `AND`/`OR`/`XOR` ponen `CF = 0` y `OF = 0`; `XOR reg, reg` limpia a cero en 2 bytes; `NOT` no toca banderas |
| Corrimientos | `SHL`, `SAL`, `SHR`, `SAR`, `ROL`, `ROR` | Desplaza `1` bit o el conteo en `CL` (en 8086 **no existe** `SHL BX, 2`; usar dos `SHL BX, 1` o `MOV CL, 2; SHL BX, CL`) |
| Pila | `PUSH`, `POP`, `PUSHF`, `POPF` | Siempre operan de a **16 bits**; no existe `PUSH AL` ni hace falta `WORD PTR` en `PUSH ES:[BX+2]` (Foro EVA 24/11/2026) |
| E/S aislada | `IN`, `OUT` | Operando de dato obligatorio en `AL` o `AX`; puerto `0..255` inmediato o `0..65535` en `DX` |

### Multiplicación y división (`MUL` / `DIV`) y disparo de `INT 0`

> **Fuente:** `T07_2011_apunte_8086_notas_curso_v2.2.pdf` (págs. PDF 8–9) y `T07_2016_cartilla_instrucciones_8086.pdf` (pág. PDF 1).

| Operación | Ancho de `op` | Entrada implícita | Salida | Preparación obligatoria |
|---|---|---|---|---|
| `MUL op` (sin signo) | 8 bits | `AL × op` | `AX` | Ninguna (salva `AX` si lo necesitás) |
| `MUL op` (sin signo) | 16 bits | `AX × op` | `DX:AX` | Salvar `DX` porque `MUL` **pisa `DX`** |
| `DIV op` (sin signo) | 8 bits | `AX ÷ op` | `AL = cociente`, `AH = resto` | Si dividendo positivo en `AL`, poner `AH = 0` (`XOR AH, AH`) |
| `DIV op` (sin signo) | 16 bits | `DX:AX ÷ op` | `AX = cociente`, `DX = resto` | Si dividendo sin signo en `AX`, poner `DX = 0` (`XOR DX, DX`) |

- **Cuándo `DIV` dispara `INT 0` ("división por cero", `T07_2011` pág. PDF 9):** ocurre tanto si el divisor es `0` **como** si el cociente excede 8 bits (`FFh`, en `DIV` byte) o 16 bits (`FFFFh`, en `DIV` palabra), por ejemplo al olvidar limpiar `DX` tras un `MUL` previo.

### Árbol de decisión de saltos condicionales tras `CMP a, b`

> **Fuente:** `T07_2016_cartilla_instrucciones_8086.pdf` (pág. PDF 2) y `2026_guia_p2_08_microprocesador_8086.pdf` (pág. 6).

```mermaid
flowchart TD
    CMP["Ejecutar CMP a, b (calcula a - b en FLAGS)"] --> TIPO{"Tipo de dato?"}
    TIPO -->|"Igualdad (ambos)"| EQ["JE/JZ (ZF=1) o JNE/JNZ (ZF=0)"]
    TIPO -->|"Sin signo (0 .. 65535)"| UNS["JA (CF=0 y ZF=0) / JAE (CF=0) / JB (CF=1) / JBE (CF=1 o ZF=1)"]
    TIPO -->|"Con signo (-32768 .. 32767)"| SIG["JG (ZF=0 y SF=OF) / JGE (SF=OF) / JL (SF!=OF) / JLE (ZF=1 o SF!=OF)"]
    TIPO -->|"Bandera directa"| FLG["JC (CF=1) / JO (OF=1) / JS (SF=1)"]
```

- **Regla nemotécnica:** con 8 bits, `FFh` es `255` sin signo y `-1` con signo. Tras `CMP FFh, 01h`, `JA` **salta** (`255 > 1`) mientras `JG` **no salta** (`-1 < 1`). Todos los saltos condicionales son relativos cortos de 1 byte (`-128` a `+127` bytes).

### Mapa de supervivencia de `T07_2016_cartilla_instrucciones_8086.pdf`

> **Fuente:** Verificado línea a línea contra `T07_2016_cartilla_instrucciones_8086.pdf` (págs. PDF 1–2) y análisis integrado en este módulo (líneas 72–95).

| Instrucción usada frecuentemente | ¿Figura en la cartilla entregada? | Equivalente 100 % válido en el parcial |
|---|---|---|
| `NEG`, `SAL`, `ROL`, `ROR`, `CLC`, `STC`, `PUSHF`, `POPF`, `CBW` | **Sí** (págs. PDF 1–2) | Usarlas directamente según la cartilla |
| `RET n` (retorno descartando `n` bytes) | **No** (`RET` aparece sin `n`) | Copiar retorno sobre último parámetro y hacer `ADD SP, n` + `RET` |
| `IMUL`, `IDIV`, `CWD` | **No** (solo trae `MUL`, `DIV`, `CBW`) | Para `×3`, `×6`: `SHL` + `ADD`; para signo usar `NEG` + `MUL`/`DIV` y ajustar signo |
| `LOOP`, `REP`, `CLD`, `STD` | **No** | Bucle explícito con `DEC CX` + `JNZ` (como `reiniciarMemoria` en Lab 1) |

---

## 6. Directivas, estructuras de control, arreglos y `struct`s

> **Siglas de esta sección**
> - **ASCII** (*American Standard Code for Information Interchange*): codificación de caracteres de 1 byte
> - **DB / DW / DD**: directivas *Define Byte* (`1 B`), *Define Word* (`2 B`) y *Define Doubleword* (`4 B`)
> - **DUP** (*DUPlicate*): repite un valor inicial para reservar arreglos
> - **ENDP / PROC**: directivas de fin e inicio de procedimiento
> - **EQU** (*EQUate*): define constante simbólica sin reservar memoria
> - **PTR** (*PoinTeR*): fuerza explícitamente el tamaño (`BYTE PTR` o `WORD PTR`) en memoria

> **Fuente (apuntes, Clases 14 y 15 (2022), Lab 1 y guía previa):** Basado en `T07_2014_apunte_8086_introduccion_parte1.pdf` (págs. PDF 35–48), `T07_2022_clase_14_microprocesador_8086_1.md` (`p020`–`p024`), `T07_2022_clase_15_microprocesador_8086_2.md` (`p002`–`p008`, `00:05:03–00:40:17`), `2026_guia_p2_08_microprocesador_8086.pdf` (págs. 6–9) y `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm`.

### Directivas de reserva de datos y uso de `PTR`

```asm
LARGO  EQU 10                ; constante simbólica (0 bytes en memoria)
vector DW  LARGO DUP(0)      ; 10 palabras en 0 = 20 B (offsets 0000h..0013h)
buffer DB  30 DUP(0)         ; 30 bytes en 0   = 30 B (offsets 0014h..0031h)
msg    DB  'hola', 0         ; 5 bytes ASCII + terminador 0 (offsets 0032h..0036h)
total  DW  1234h             ; 1 palabra (34h en 0037h, 12h en 0038h: sin alinear)
modo   db  0                 ; Lab 1 (obligatorio.asm): 0 estático, 1 dinámico
VACIO  equ 0x8000            ; Lab 1 (obligatorio.asm): centinela -32768 en Ca2
```

- **Cuándo es obligatorio `WORD PTR` o `BYTE PTR`** (`T07_2022_clase_15_microprocesador_8086_2.md`, `p025`, `02:01:08–02:06:08`): cuando **ninguno** de los dos operandos fija el ancho (`MOV [BX], 0` es ambiguo → usar `MOV WORD PTR [BX], 0`; `cmp byte ptr [modo], 0` en Lab 1). En cambio `MOV [BX], AX` toma 16 bits de `AX` y `PUSH ES:[BX+2]` siempre es de 16 bits.

### Estructuras de control: patrón de condición inversa del docente

> **Fuente (Clase 15 (2022)):** Paráfrasis esquemática de `T07_2022_clase_15_microprocesador_8086_2.md` (`p004`, `00:15:08–00:20:08` — donde se aclara que en ensamblador `while(true)`, variables globales y `JMP` son herramientas válidas) y `T07_2014_apunte_8086_introduccion_parte1.pdf` (págs. PDF 42–46).

```mermaid
flowchart LR
    C1["1. Escribir condicion en C (ej: ax > bx)"] --> C2["2. Invertirla (ax <= bx)"]
    C2 --> C3["3. Elegir salto segun signo (JLE con signo / JBE sin signo)"]
    C3 --> C4["4. Saltar al else o fin dejando bloque then justo debajo"]
```

```asm
; Patrón if-else con signo: if (ax > bx) cx = 1; else cx = 2; (T07_2014 parte 1, pág. PDF 44)
      CMP AX, BX             ; compara AX con BX actualizando FLAGS (con signo)
      JLE sino               ; condición inversa de (>): si AX <= BX va al else
      MOV CX, 1              ; bloque then: CX = 1
      JMP finsi              ; evita ejecutar el bloque else
sino: MOV CX, 2              ; bloque else: CX = 2
finsi: XOR AX, AX            ; continúa el flujo normal del programa

; Bucle suma N words (Clase 15 (2022), T07_2022_clase_15_microprocesador_8086_2.md p006)
      XOR AX, AX             ; acumulador suma = 0
      XOR SI, SI             ; desplazamiento en bytes = 0
lazo: CMP CX, 0              ; ¿quedan elementos por sumar?
      JE  fin                ; condición inversa: si CX == 0 sale del bucle
      ADD AX, [BX+SI]        ; suma v[i] desde DS:[BX + 2*i]
      ADD SI, 2              ; avanza 2 bytes (tamaño de short en 8086)
      DEC CX                 ; decrementa contador de elementos restantes
      JMP lazo               ; vuelve a evaluar la condición
fin:  NOP                    ; AX contiene la suma total
```

### Tipos en C, arreglos y `struct`s sin relleno (*padding*)

> **Fuente (Clase 15 (2022) y Parcial 2022):** `T07_2022_clase_15_microprocesador_8086_2.md` (`p004`–`p008`, `00:15:08–00:40:17`), `2022_parcial_2_solucion.pdf` (pág. PDF 3) y `Laboratorio1/Documentacion/ARQUITECTURA_DEL_PROGRAMA.md` (líneas 59–68).

| Tipo en C / letra del curso | Representación en 8086 | Tamaño |
|---|---|---|
| `char` / `unsigned char` | Byte (`DB`) | `1 B` |
| `short` / `unsigned short` | Palabra (`DW`) | `2 B` |
| Puntero *near* (mismo segmento) | Solo `DESP` (16 bits) | `2 B` |
| Puntero *far* (otro segmento) | `DESP` (`+0`) + `SEG` (`+2`) | `4 B` |
| Campos de un `struct` | Contiguos en orden de declaración, **sin relleno** | Suma exacta |

```text
Fórmula general: dirección(arreglo[i].campo) = inicio + i × tamaño_struct + offset(campo)

Ejemplo — Segundo Parcial 2022 · Pregunta 3 (2022_parcial_2_solucion.pdf pág. PDF 3):
  struct { char dia; char mes; short anio; char nombre[32]; } cumpleanios[] en 0x100
  Offsets: +0: dia (1B) | +1: mes (1B) | +2..3: anio (2B) | +4..35: nombre (32B) -> Total = 36 B

  dirección(cumpleanios[5].mes) = 0x100 + 5 × 36 + 1
                                = 0x100 + 180 + 1
                                = 0x100 + 0xB4 + 1 = 0x1B5
```

- **Conexión con Lab 1 (`obligatorio.asm`):** en modo dinámico, cada nodo ocupa `6 B` (`ES:[DI+0]` valor, `ES:[DI+2]` hijo izquierdo, `ES:[DI+4]` hijo derecho). Para convertir el índice lógico de nodo en desplazamiento en bytes sin `MUL`, el Lab 1 suma 6 veces el índice (`mov ax, es:[si+2]` + 5 veces `add ax, es:[si+2]`).

---

## 7. Procedimientos, pila (*stack*), llamadas `near`/`far` y marco con `BP`

> **Siglas de esta sección**
> - **BP** (*Base Pointer*): puntero base fijo del marco de pila
> - **CS** (*Code Segment*): segmento de código (guardado solo en llamadas *far*)
> - **IP** (*Instruction Pointer*): dirección de retorno dentro del segmento de código
> - **RET / RETF**: retorno *near* (desapila `IP`) y retorno *far* (desapila `IP` y `CS`)
> - **SP** (*Stack Pointer*): tope dinámico de la pila (crece hacia direcciones menores)

> **Fuente (apuntes, Clase 15 (2022), diapositivas y Parcial 2022):** Basado en `T07_2014_apunte_8086_introduccion_parte2.pdf` (págs. PDF 8–11), `T07_2022_clase_15_microprocesador_8086_2.md` (`p010`–`p020`, `00:45:21–01:40:55`), `T07_2026_diapo_practico_08_tips_recursion_8086.pdf` (págs. PDF 2–6), `2022_parcial_2_solucion.pdf` (pág. PDF 6) y `Laboratorio1/Documentacion/CONCEPTOS_DE_8086.md` (líneas 60–108).

### Ciclo completo de llamada con marco `BP`

```mermaid
sequenceDiagram
    participant C as Llamador (caller)
    participant S as Pila (SS:SP)
    participant F as Funcion llamada (callee)
    C->>S: "1. PUSH param_1 .. PUSH param_k"
    C->>S: "2. CALL func (PUSH IP de retorno)"
    F->>S: "3. PUSH BP viejo y MOV BP, SP"
    F->>S: "4. PUSH registros de contexto"
    Note over F,S: "5. Lee argumentos en [BP+4], [BP+6]..."
    F->>S: "6. Escribe resultado y/o reubica IP de retorno"
    F->>S: "7. POP contexto inverso, POP BP"
    F->>C: "8. ADD SP, n (si retira params) y RET"
```

### Mapa de pila lado a lado: llamada `near` frente a llamada `far`

> **Fuente (*Parcial 2011 · Pregunta 5b* y Clase 15 (2022)):** `2026_guia_p2_08_microprocesador_8086.pdf` (págs. 10 y 18) y `T07_2022_clase_15_microprocesador_8086_2.md` (`p017`–`p018`, `01:20:40–01:30:49`).

```text
  Llamada NEAR (CALL / RET -> 2 B retorno)     Llamada FAR (CALL FAR / RETF -> 4 B retorno)
  +--------------------------------------+     +--------------------------------------+
  | [BP+6]  parámetro 1 (1.º apilado)    |     | [BP+8]  parámetro 1 (1.º apilado)    |
  | [BP+4]  parámetro 2 (último apilado) |     | [BP+6]  parámetro 2 (último apilado) |
  | [BP+2]  IP de retorno                |     | [BP+4]  CS de retorno                |
  | [BP]    BP viejo  <-- BP fijo acá    |     | [BP+2]  IP de retorno                |
  | [BP-2]  contexto salvado...          |     | [BP]    BP viejo  <-- BP fijo acá    |
  +--------------------------------------+     +--------------------------------------+
  (En far, cada nivel gasta 2 B extra por CS)
```

### Cómo retirar parámetros con `RET` estándar de la cartilla (Ejemplo: *Segundo Parcial 2022 · Preg. 5*)

> **Fuente:** `2022_parcial_2_solucion.pdf` (pág. PDF 6) y `2026_guia_p2_08_microprocesador_8086.pdf` (pág. 10).

```asm
; Al iniciar el llamador: SP = F03Ah
      mov  AX, 0x1514        ; AX = 1514h (parámetro 1)
      mov  BX, 0x0AEC        ; BX = 0AECh (parámetro 2)
      push AX                ; [F038h] = 1514h, SP = F038h
      push BX                ; [F036h] = 0AECh, SP = F036h
      call func              ; [F034h] = IP de retorno, SP = F034h
      pop  CX                ; al volver lee [F038h] = 2000h, SP = F03Ah (balanceado)

func  PROC                   ; inicio del procedimiento
      push BP                ; [F032h] = BP viejo, SP = F032h
      mov  BP, SP            ; fija marco en F032h (segmento por defecto SS)
      mov  AX, [BP+4]        ; AX = 0AECh (parámetro 2)
      mov  BX, [BP+6]        ; BX = 1514h (parámetro 1)
      add  AX, BX            ; AX = 0AECh + 1514h = 2000h
      mov  [BP+6], AX        ; [F038h] = 2000h (resultado sobre parámetro 1)
      mov  AX, [BP+2]        ; AX = IP de retorno original ([F034h])
      mov  [BP+4], AX        ; copia retorno sobre parámetro 2 ([F036h])
      pop  BP                ; restaura BP viejo, SP = F034h
      add  SP, 2             ; descarta retorno viejo sin RET n, SP = F036h
      ret                    ; desapila [F036h] hacia IP, SP queda en F038h
func  ENDP                   ; fin del procedimiento
```

### Comparación de convenciones: Marco `BP` frente a extracción directa con `POP` (Lab 1)

| Criterio | Convención `BP` (Parciales 2024–2025) | Sacando retorno con `POP` (`Lab 1`, Clase 15 (2022)) |
|---|---|---|
| Lectura de argumentos | `[BP+4]`, `[BP+6]` sin modificar `SP` | `POP DX` (retorno), `POP` args, `PUSH DX` |
| Quién limpia la pila | La función copia retorno + `ADD SP, k` | El llamador con `POP` de salida/parámetros |
| Costo de pila por nivel | Incluye `BP` (`+2 B`) | Ahorra `BP` (marco más chico; `6h` B en Lab 1) |
| Uso en exámenes | Estándar recomendado para dibujar el marco | Válido si la letra no exige `BP`, menos legible |

---

## 8. Recursión y cálculo exacto de consumo de pila (*stack*)

> **Siglas de esta sección**
> - **h**: altura máxima de un árbol (cantidad de nodos en el camino más largo)
> - **N / n**: cantidad de nodos totales del árbol o lista
> - **NULL**: puntero nulo (`0` u `0x8000` en Lab 1)
> - **k / K**: bytes (`k`) o palabras (`K`) auxiliares que consume `verify`

> **Fuente (Clase 15 (2022), Diapositivas P8 y Parciales recientes):** Basado en `T07_2022_clase_15_microprocesador_8086_2.md` (`p021`–`p026`, `01:40:59–02:08:48`), `T07_2026_diapo_practico_08_tips_recursion_8086.pdf` (págs. PDF 8–12), `2025_parcial_2_solucion.pdf` (págs. PDF 5–7), `2024_parcial_2_solucion.pdf` (págs. PDF 6–10) y `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm`.

### Fórmula general de consumo en recursión

```text
Consumo por llamada = parámetros (2 B c/u, char también 2 B)
                    + dirección de retorno (2 B near, 4 B far)
                    + registros salvados (2 B c/u, incluido BP si se usa)
                    + espacio reservado / variables locales en stack

Consumo máximo      = (profundidad máxima + 1) × consumo por llamada
                      (el "+1" cuenta la llamada al caso base NULL si apila su marco)
Límite absoluto     = 65 536 B (64 KB = 1 segmento SS)
```

*(Nota del Foro EVA, Nov 2026: el consumo se corrige según lo que efectivamente apile tu código en cada nivel).*

### Caso A — `invertir_arbol(nodo* arbol)` (*Segundo Parcial 2025 · Ejercicio 2 · Solución oficial*)

> **Fuente:** `2025_parcial_2_solucion.pdf` (págs. PDF 5–7) y `2026_guia_p2_08_microprocesador_8086.pdf` (págs. 11–12).
> Nodo de `6 B` en `ES`: `+0: valor (2 B)` | `+2: izq (2 B)` | `+4: der (2 B)`, `NULL = 0`. La función retira su parámetro.

```asm
invertir_arbol PROC          ; recibe arbol en [BP+4], lo retira al volver
      PUSH BP                ; prólogo: salva BP del llamador
      MOV  BP, SP            ; fija marco en SS:SP
      PUSH BX                ; salva BX (puntero al nodo actual en este nivel)
      MOV  BX, [BP+4]        ; BX = arbol
      CMP  BX, 0             ; ¿arbol == NULL?
      JZ   fin               ; caso base: no hace llamadas recursivas
      PUSH ES:[BX+2]         ; apila parámetro arbol->izq (PUSH es siempre 16 bits)
      CALL invertir_arbol    ; invierte subárbol izquierdo (retira parámetro)
      PUSH ES:[BX+4]         ; apila parámetro arbol->der (BX sigue intacto)
      CALL invertir_arbol    ; invierte subárbol derecho (retira parámetro)
      MOV  AX, ES:[BX+2]     ; AX = arbol->izq (no hay MOV memoria a memoria)
      MOV  CX, ES:[BX+4]     ; CX = arbol->der
      MOV  ES:[BX+2], CX     ; arbol->izq = der viejo
      MOV  ES:[BX+4], AX     ; arbol->der = izq viejo
fin:  MOV  BX, [BP+2]        ; BX = dirección de retorno
      MOV  [BP+4], BX        ; copia retorno encima del parámetro antiguo
      POP  BX                ; restaura BX del llamador
      POP  BP                ; restaura BP del llamador
      ADD  SP, 2             ; descarta el hueco del retorno viejo
      RET                    ; vuelve con la copia en el tope
invertir_arbol ENDP          ; fin del procedimiento
```

```text
Cálculo del máximo N posible (Partes b y c de Segundo Parcial 2025):
  por llamada = param (2 B) + retorno (2 B) + BP (2 B) + BX (2 B) = 8 B
  peor caso   = árbol degenerado en lista (N nodos + 1 llamada final con NULL)
  límite pila = 8 × (N + 1) <= 65 536  =>  N + 1 <= 8192  =>  N <= 8191
  límite dato = 6 × N <= 65 535 (dir. 0 es NULL) =>  N <= 10 922
  conclusión  = N máximo = 8191 (manda la restricción más fuerte: la pila)
```

*(Alerta oficial: esta solución modifica `AX` y `CX` sin salvarlos; según el foro EVA es válido si la letra no exige preservarlos, aunque si se salvan sube de `8 B` a `12 B` por nivel).*

### Caso B — `findNode(actual, direction)` + `verify` (*Segundo Parcial 2024 · Ejercicio 1 · Solución oficial*)

> **Fuente:** `2024_parcial_2_solucion.pdf` (págs. PDF 6–10) y `2026_guia_p2_08_microprocesador_8086.pdf` (págs. 12–14).
> Nodo de `6 B` en `ES`: `+0: data (short)` | `+2: prev` | `+4: next`. Retorna en pila sobre `actual`.

```asm
NULL EQU 0                   ; puntero nulo = 0

findNode PROC                ; [BP+6]=actual (salida), [BP+4]=direction, [BP+2]=IP
    PUSH BP                  ; salva BP del llamador
    MOV  BP, SP              ; fija base del marco actual
    PUSH DX                  ; salva DX (usado para resultados intermedios)
    PUSH DI                  ; salva DI (puntero actual al nodo)
    MOV  DI, [BP+6]          ; DI = actual
    CMP  DI, NULL            ; ¿actual == NULL?
    JE   actual_nulo         ; si es NULL, retorna NULL
    PUSH ES:[DI]             ; parámetro para verify: actual->data
    CALL verify              ; verify deja char (en palabra) sobre parámetro
    POP  DX                  ; DX = resultado booleano de verify
    CMP  DL, 0               ; mira byte bajo DL (char devuelto)
    JE   no_verifica         ; si es 0, devuelve actual
    MOV  DL, [BP+4]          ; DL = direction
    CMP  DL, 0               ; ¿direction == 0 (avanzar por next)?
    JE   ir_next             ; sí: seguir por next
ir_prev:                     ; direction != 0: seguir por prev
    PUSH ES:[DI+2]           ; parámetro 1: actual->prev
    PUSH DX                  ; parámetro 2: direction (en DL)
    CALL findNode            ; llamada recursiva hacia atrás
    POP  DX                  ; DX = nodePtr devuelto
    JMP  retorno             ; va al epílogo
ir_next:                     ; avanzar por next
    PUSH ES:[DI+4]           ; parámetro 1: actual->next
    PUSH DX                  ; parámetro 2: direction
    CALL findNode            ; llamada recursiva hacia adelante
    POP  DX                  ; DX = nodePtr devuelto
    JMP  retorno             ; va al epílogo
no_verifica:                 ; caso en que verify dio falso
    MOV  DX, DI              ; nodePtr = actual
    JMP  retorno             ; va al epílogo
actual_nulo:                 ; caso base de lista terminada
    MOV  DX, NULL            ; nodePtr = NULL
retorno:                     ; ajuste de pila: 2 entradas -> 1 salida
    MOV  [BP+6], DX          ; escribe resultado sobre parámetro 1 (actual)
    MOV  DX, [BP+2]          ; DX = dirección de retorno
    MOV  [BP+4], DX          ; baja el retorno sobre parámetro 2 (direction)
    POP  DI                  ; restaura DI
    POP  DX                  ; restaura DX
    POP  BP                  ; restaura BP
    ADD  SP, 2               ; descarta dirección de retorno duplicada
    RET                      ; retorna dejando solo el resultado en el tope
findNode ENDP                ; fin de findNode
```

```text
Análisis de los dos picos de pila (verify y la siguiente llamada NO coexisten):
  marco findNode = params (4 B) + retorno (2 B) + BP, DX, DI (6 B) = 12 B
  pico verify    = data (2 B) + retorno (2 B) + uso interno k B     = k + 4 B

  Pico A (verify en nodo n):      12n + k + 4 bytes
  Pico B (llamada con NULL n+1):  12(n + 1) = 12n + 12 bytes
  Consumo máximo real           = 12n + max(k + 4, 12) bytes
  (Si la letra expresa K en palabras: 2K bytes -> 12n + max(2K + 4, 12) B)
```

### Caso C — `calcularAlturaEstaticoRecursivo` (*Laboratorio 1 — MOAB*, 2023)

> **Fuente:** `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm` (líneas 284–397), `Laboratorio1/Documentacion/CONCEPTOS_DE_8086.md` (líneas 66–108) y `2026_guia_p2_08_microprocesador_8086.pdf` (págs. 14–16).
> Modo estático en `ES = 7000h`: cada nodo ocupa `2 B` (`VACIO = 8000h`), hijo izquierdo `2s + 2`, hijo derecho `2s + 4`.

```asm
calcularAlturaEstaticoRecursivo PROC ; convención POP de retorno (sin BP)
    pop  dx                  ; saca IP de retorno para acceder a pila
    pop  si                  ; parámetro de entrada: índice en bytes
    pop  ax                  ; vacía slot de salida (altura)
    push dx                  ; repone IP de retorno en el tope
    cmp  si, AREA_MEMORIA    ; ¿índice >= 4096 (fuera de área)?
    jge  fuera_area          ; sí: altura = 0
    mov  cx, es:[si]         ; lee valor del nodo en ES:[SI]
    cmp  cx, VACIO           ; ¿nodo vacío?
    je   fuera_area          ; sí: altura = 0
    mov  di, si              ; calcula hijo izquierdo = 2*SI + 2
    shl  di, 1               ; DI = 2*SI
    add  di, 2               ; DI = 2*SI + 2
    mov  ax, di              ; pasa índice izquierdo en AX
    mov  cx, es:[di]         ; verifica hijo izquierdo antes de llamar
    cmp  cx, VACIO           ; ¿hijo izquierdo vacío?
    je   izq_cero            ; evita llamada inútil a NULL
    push si                  ; salva índice actual mientras corre hijo izq
    push bx                  ; reserva hueco para altura izquierda
    push ax                  ; apila parámetro hijo izquierdo
    call calcularAlturaEstaticoRecursivo ; calcula altura izquierda
    pop  ax                  ; retira parámetro hijo izquierdo
    pop  bx                  ; BX = altura izquierda
    pop  si                  ; restaura índice actual
    jmp  calc_der            ; continúa con hijo derecho
izq_cero:                    ; rama sin hijo izquierdo
    xor  bx, bx              ; altura izquierda = 0
calc_der:                    ; calcula hijo derecho = 2*SI + 4
    mov  di, si              ; DI = SI
    shl  di, 1               ; DI = 2*SI
    add  di, 4               ; DI = 2*SI + 4
    mov  ax, di              ; AX = índice hijo derecho
    mov  cx, es:[di]         ; verifica hijo derecho antes de llamar
    cmp  cx, VACIO           ; ¿hijo derecho vacío?
    je   der_cero            ; evita llamada a NULL
    push bx                  ; salva altura izquierda
    push si                  ; salva índice actual
    push ax                  ; reserva hueco para altura derecha
    push ax                  ; apila parámetro hijo derecho
    call calcularAlturaEstaticoRecursivo ; calcula altura derecha
    pop  ax                  ; retira parámetro hijo derecho
    pop  ax                  ; AX = altura derecha
    pop  si                  ; restaura índice actual
    pop  bx                  ; restaura altura izquierda
    jmp  comparar_alt        ; compara ambas alturas
der_cero:                    ; rama sin hijo derecho
    xor  ax, ax              ; altura derecha = 0
comparar_alt:                ; toma max(BX, AX) + 1
    cmp  bx, ax              ; ¿altura izq >= altura der?
    jge  gana_izq            ; gana BX
    mov  bx, ax              ; gana AX -> BX
gana_izq:                    ; suma 1 por este nodo
    inc  bx                  ; BX = 1 + max(izq, der)
    jmp  fin_altura          ; va al epílogo
fuera_area:                  ; caso base
    xor  bx, bx              ; altura = 0
fin_altura:                  ; ordena pila antes de retornar
    pop  dx                  ; saca retorno
    push bx                  ; coloca altura calculada
    push si                  ; repone índice de entrada
    push dx                  ; repone retorno en el tope
    ret                      ; vuelve al llamador
calcularAlturaEstaticoRecursivo ENDP ; fin del procedimiento
```

```text
Consumo exacto verificado del Lab 1 (sin llamada extra a NULL porque comprueba VACIO antes):
  Mientras corre hijo izq : SI (2 B) + IP (2 B) = 4 B por nivel
  Mientras corre hijo der : BX (2 B) + SI (2 B) + IP (2 B) = 6 B por nivel
  Peor caso (rama derecha de altura h): 2 (raíz) + 6(h - 1) + 4 (epílogo hoja) = 6h bytes
```

---

## 9. Interrupciones en el 8086: vector (`IVT`) e instalación de rutinas

> **Siglas de esta sección**
> - **IRQ** (*Interrupt Request*): solicitud de interrupción por hardware
> - **ISR** (*Interrupt Service Routine*): rutina de atención a una interrupción
> - **IVT** (*Interrupt Vector Table*): tabla de vectores de interrupción en memoria baja
> - **LED** (*Light-Emitting Diode*): indicador luminoso controlado por bit de puerto

> **Fuente (apuntes, diapositivas y práctica):** Basado en `T07_2014_apunte_8086_introduccion_parte2.pdf` (págs. PDF 20–37), `T08_2017_apunte_8086_clase3_interrupciones_y_dma.pdf` (págs. PDF 11–24), `T08_2026_diapo_practico_10_interrupciones_8086.pdf` (págs. PDF 6–17) y `2026_guia_p2_08_microprocesador_8086.pdf` (págs. 20–24).

### Flujo de atención de una interrupción y retorno `IRET`

```mermaid
flowchart TD
    E1["1. Fin de instruccion actual: verifica pedido con IF=1 o INT n"] --> E2["2. Hardware apila FLAGS, CS e IP (6 B) y pone IF=0, TF=0"]
    E2 --> E3["3. Lee vector en 0000:4*n (IP en +0, CS en +2)"]
    E3 --> E4["4. Ejecuta ISR (salva registros y usa variables en memoria)"]
    E4 --> E5["5. IRET desapila IP, CS y FLAGS (restaura IF anterior)"]
```

### Mapa fijo de la Tabla de Vectores de Interrupción (`IVT`)

```text
Segmento obligatorio = 0000h (fijo por hardware del 8086; no se puede reubicar)
  Dirección física    Contenido
  00000h .. 00001h    IP  de interrupción 0 (división por cero)
  00002h .. 00003h    CS  de interrupción 0
  00004h .. 00007h    IP, CS de interrupción 1
  ...                 ...
  4*n    .. 4*n + 1   IP  de interrupción n   (n en decimal × 4 -> pasar a hexa)
  4*n+2  .. 4*n + 3   CS  de interrupción n
  003FCh .. 003FFh    IP, CS de interrupción 255 (total: 256 × 4 B = 1024 B = 1 KB)
```

### Ejemplo integrado: Bomba de agua + instalación segura (*Diapo Práctico 10*, págs. PDF 10–17)

> **Cuidado crítico sobre `DS` en sistemas no dedicados** (análisis integrado en este módulo, línea 35): la `ISR` puede dispararse mientras corre **otro programa** con otro `DS`. En máquina dedicada `DS` coincide; en sistema no dedicado la `ISR` debe usar `CS:[var]` o guardar/recargar `DS` antes de tocar variables globales.

```asm
BOMBA        EQU 0x20        ; puerto de 8 bits de ejemplo
MASK_MOTOR   EQU 4           ; bit 2: encender motor
MASK_LED     EQU 16          ; bit 4: LED de bomba activa
ID_INT_BOMBA EQU 9           ; entrada 4 * 9 = 36 = 0x24 en IVT
bom_efectivo DB  0           ; bandera global compartida con la ISR

main:                        ; inicialización del sistema
       CLI                   ; deshabilita interrupciones mientras instala IVT
       XOR  AX, AX           ; AX = 0
       MOV  ES, AX           ; ES = 0000h (segmento físico de la IVT)
       MOV  WORD PTR ES:[4*ID_INT_BOMBA], OFFSET interrupcionBomba ; IP
       MOV  WORD PTR ES:[4*ID_INT_BOMBA+2], SEG interrupcionBomba  ; CS
       MOV  DX, BOMBA        ; DX = puerto de bomba
       OUT  DX, AL           ; apaga motor y LED (AL = 0)
       MOV  BYTE PTR [bom_efectivo], 0 ; estado inicial: bomba apagada
       STI                   ; recién ahora habilita interrupciones

activarBomba PROC            ; enciende y espera confirmación por ISR
       PUSH AX               ; preserva AX
       PUSH DX               ; preserva DX
       MOV  AL, MASK_MOTOR   ; activa bit de motor
       MOV  DX, BOMBA        ; carga puerto
       OUT  DX, AL           ; envía orden de encendido
espera:                      ; espera activa hasta confirmación del sensor
       CMP BYTE PTR [bom_efectivo], 1 ; ¿la ISR confirmó encendido?
       JNE  espera           ; no: sigue esperando
       POP  DX               ; restaura DX
       POP  AX               ; restaura AX
       RET                   ; retorna a main
activarBomba ENDP            ; fin activarBomba

interrupcionBomba PROC FAR   ; rutina llamada por hardware (CS:IP en IVT)
       PUSH AX               ; preserva AX del programa interrumpido
       PUSH DX               ; preserva DX
       MOV  BYTE PTR [bom_efectivo], 1 ; marca bomba encendida (ver nota DS)
       MOV  AL, MASK_MOTOR OR MASK_LED ; combina bits 2 y 4
       MOV  DX, BOMBA        ; carga puerto
       OUT  DX, AL           ; enciende LED manteniendo motor activo
       POP  DX               ; restaura DX
       POP  AX               ; restaura AX
       IRET                  ; restaura IP, CS y FLAGS (no usar RET)
interrupcionBomba ENDP       ; fin ISR
```

- **Regla de conversión para `4 × n` (*Práctico 10 · Ej. 1b y 3c*):** multiplicar en **decimal** y luego convertir a hexadecimal (`4 × 4 = 16 = 0x10`; `4 × 9 = 36 = 0x24`, nunca `0x16` ni `0x36`). Al instalar una dirección física fija como `0x41024`, elegir `SEG = 0x4000` y `DESP = 0x1024` y escribir `IP` en `ES:[0x10]` y `CS` en `ES:[0x12]` bajo `CLI`..`STI`.

---

## 10. Práctica integrada de Talleres, Prácticos y Exámenes (compatible con cartilla)

> **Siglas de esta sección**
> - **ABB**: Árbol Binario de Búsqueda
> - **RGB** (*Red, Green, Blue*): componentes de color de 1 byte cada una

> **Fuente (talleres oficiales, examen 2014 y auditoría propia):** Letra oficial de `T07_2026_taller_07_assembler_8086.pdf`, `T07_2026_taller_08_stack_y_recursion_8086.pdf`, `2024_taller_preparacion_parcial_2.pdf` (pág. 3), `2014_12_examen_solucion.pdf` (pág. 7), `T07_2026_practico_07_assembler_8086.pdf` y `T07_2026_practico_08_recursion_8086.pdf`; resoluciones verificadas en análisis integrado en este módulo (líneas 132–428).

### 10.1 `ToUpper(char* str)` — *Taller 7 (2026) · Ejercicio 2(a) · Resolución propia*

- **Contrato:** `AX` llega con el desplazamiento de `str` en `ES`; devolver en `CX` cuántas minúsculas se pasaron a mayúsculas. Nunca escribir `[AX]`.

```asm
LOWERCASE_MIN EQU 0x61       ; 'a' en ASCII
LOWERCASE_MAX EQU 0x7A       ; 'z' en ASCII
TO_UPPER      EQU 0x20       ; diferencia 'a' - 'A' = 32 = 20h

ToUpper PROC                 ; cuenta y convierte minúsculas ASCII en ES
    PUSH AX                  ; preserva AX original
    PUSH SI                  ; preserva SI (se usará para indexar ES)
    MOV  SI, AX              ; SI = &str[0] (AX no direcciona memoria)
    XOR  CX, CX              ; ocurr = 0
while_str:                   ; recorre hasta '\0'
    MOV  AL, ES:[SI]         ; lee str[i] (1 byte)
    CMP  AL, 0               ; ¿fin de cadena ('\0')?
    JE   fin_str             ; sí: termina
    CMP  AL, LOWERCASE_MIN   ; compara str[i] con 'a' (sin signo)
    JB   siguiente           ; < 'a': no convertir
    CMP  AL, LOWERCASE_MAX   ; compara str[i] con 'z' (sin signo)
    JA   siguiente           ; > 'z': no convertir
    SUB  AL, TO_UPPER        ; pasa a mayúscula restando 20h
    MOV  ES:[SI], AL         ; sobrescribe carácter en memoria
    INC  CX                  ; ocurr++
siguiente:                   ; avanza al carácter siguiente
    INC  SI                  ; i++ (1 byte por char)
    JMP  while_str           ; próxima iteración
fin_str:                     ; restaura registros preservados
    POP  SI                  ; restaura SI
    POP  AX                  ; restaura AX (CX queda con el conteo)
    RET                      ; retorna al llamador
ToUpper ENDP                 ; fin de ToUpper
```

- **Partes (b) y (c) (`T07_2026_taller_07_assembler_8086.pdf` pág. 1):** si `str` inicia en `0x12345`:
  - `ES = 0x1234, AX = 0x0005`: deja hasta `~64 KB` disponibles en el segmento para el largo máximo del string.
  - `ES = 0x1000, AX = 0x2345`: reduce el desplazamiento máximo restante en el segmento a `~55 KB` (`0x10000 - 0x2345`).

### 10.2 `invertirColores(imagenRGBLista* img)` — *Taller 7 (2026) · Ejercicio 3(b) · Resolución propia*

```text
Disposición en memoria (sin relleno, Taller 7 Ej. 3a y 3c):
  imagenRGBLista (4 B): +0: largo (1B) | +1: ancho (1B) | +2: pixeles (2B offset ES)
  nodoPixel      (7 B): +0: r (1B) | +1: g (1B) | +2: b (1B) | +3: col (1B) | +4: fila (1B) | +5: sig (2B)

Capacidad máxima en un segmento de 64 KB:
  4 + 7n <= 65 536  =>  7n <= 65 532  =>  n = 9361 píxeles máximo
```

```asm
NULL EQU 0                   ; puntero nulo = 0

invertirColores PROC         ; parámetro img en [BP+4], retirado por la función
    PUSH BP                  ; salva BP del llamador
    MOV  BP, SP              ; marco fijo
    PUSH AX                  ; salva AX
    PUSH BX                  ; salva BX
    MOV  BX, [BP+4]          ; BX = img
    MOV  BX, ES:[BX+2]       ; p = img->pixeles (offset +2)
while_px:                    ; recorre lista enlazada hasta NULL
    CMP  BX, NULL            ; ¿p == NULL?
    JE   fin_px              ; sí: fin de lista
    MOV  AL, 255             ; prepara 255 para R
    SUB  AL, ES:[BX]         ; AL = 255 - r
    MOV  ES:[BX], AL         ; guarda R invertido
    MOV  AL, 255             ; prepara 255 para G
    SUB  AL, ES:[BX+1]       ; AL = 255 - g
    MOV  ES:[BX+1], AL       ; guarda G invertido
    MOV  AL, 255             ; prepara 255 para B
    SUB  AL, ES:[BX+2]       ; AL = 255 - b
    MOV  ES:[BX+2], AL       ; guarda B invertido
    MOV  BX, ES:[BX+5]       ; p = p->sig (offset +5 en nodoPixel)
    JMP  while_px            ; siguiente nodo
fin_px:                      ; retira parámetro y restaura todo
    MOV  BX, [BP+2]          ; BX = retorno original
    MOV  [BP+4], BX          ; copia retorno encima de img
    POP  BX                  ; restaura BX
    POP  AX                  ; restaura AX
    POP  BP                  ; restaura BP
    ADD  SP, 2               ; descarta retorno viejo
    RET                      ; vuelve con pila balanceada
invertirColores ENDP         ; fin de invertirColores
```

### 10.3 `buscarABB(short* arbol, short indice, short valor)` — *Taller 8 (2026) · Ej. 2 · Resolución propia*

- **Puente con Lab 1 (`obligatorio.asm`):** en Lab 1 `SI` ya viene en bytes (`2*SI + 2` y `2*SI + 4`); en este taller `indice` viene en **palabras** (`0, 1, 2...`), por lo que para leer `ES` se multiplica por 2 (`SHL SI, 1`), mientras que al pasar hijos se usa `2*indice + 1` y `2*indice + 2`.

```asm
buscarABB PROC               ; [BP+8]=arbol(salida), [BP+6]=indice, [BP+4]=valor
    PUSH BP                  ; prólogo
    MOV  BP, SP              ; marco fijo
    PUSH AX                  ; salva AX
    PUSH BX                  ; salva BX
    PUSH CX                  ; salva CX
    PUSH DX                  ; salva DX
    PUSH SI                  ; salva SI
    MOV  BX, [BP+8]          ; BX = base del árbol en ES
    MOV  SI, [BP+6]          ; SI = indice en palabras
    SHL  SI, 1               ; SI = 2 * indice (en bytes)
    MOV  AX, ES:[BX+SI]      ; AX = arbol[indice]
    CMP  AX, -1              ; ¿hoja vacía (-1)?
    JNE  chequear_eq         ; no: comparar con valor
    XOR  AX, AX              ; sí: retorna False (0)
    JMP  fin_abb             ; va al epílogo
chequear_eq:                 ; verifica coincidencia
    MOV  CX, [BP+4]          ; CX = valor buscado
    CMP  AX, CX              ; compara arbol[indice] vs valor (con signo)
    JNE  elegir_rama         ; distintos: baja por izquierda o derecha
    MOV  AX, 1               ; iguales: retorna True (1)
    JMP  fin_abb             ; va al epílogo
elegir_rama:                 ; calcula índice hijo en palabras
    MOV  DX, [BP+6]          ; DX = indice
    SHL  DX, 1               ; DX = 2 * indice
    CMP  AX, CX              ; ¿arbol[indice] > valor? (con signo)
    JG   rama_izq            ; sí: va al hijo izquierdo (2*indice + 1)
    ADD  DX, 2               ; no: hijo derecho (2*indice + 2)
    JMP  llamar_abb          ; invoca recursión
rama_izq:                    ; hijo izquierdo
    INC  DX                  ; DX = 2*indice + 1
llamar_abb:                  ; pasa los 3 parámetros por pila
    PUSH [BP+8]              ; parámetro 1: arbol
    PUSH DX                  ; parámetro 2: nuevo índice
    PUSH [BP+4]              ; parámetro 3: valor
    CALL buscarABB           ; recursión (deja resultado en el tope)
    POP  AX                  ; AX = resultado booleano devuelto
fin_abb:                     ; deja resultado en [BP+8] y retorno en [BP+6]
    MOV  [BP+8], AX          ; escribe resultado sobre arbol
    MOV  DX, [BP+2]          ; DX = dirección de retorno
    MOV  [BP+6], DX          ; baja retorno a [BP+6]
    POP  SI                  ; restaura SI
    POP  DX                  ; restaura DX
    POP  CX                  ; restaura CX
    POP  BX                  ; restaura BX
    POP  AX                  ; restaura AX
    POP  BP                  ; restaura BP
    ADD  SP, 4               ; descarta los 2 slots inferiores
    RET                      ; retorna dejando resultado para POP AX
buscarABB ENDP               ; fin de buscarABB
```

```text
Cálculo para altura h = 10 (Taller 8 · Ej. 2b, con nivel 11 de centinelas -1):
  Tamaño del arreglo = (2^(10+1) - 1) shorts = 2047 × 2 B = 4094 B (cabe en 1 segmento)
  Consumo por nivel  = 3 params (6 B) + retorno (2 B) + BP (2 B) + 5 regs (10 B) = 20 B
  Stack máximo       = (10 + 1) × 20 B = 220 B (peor caso: 10 nodos + 1 hoja -1)
```

### 10.4 `buscoMayor(indice)` devolviendo 2 valores — *Taller Prep. Prob. 2 (`2014_12_examen_solucion.pdf` pág. 7)*

- **Alerta de error en la solución oficial publicada (`2014_12_examen_solucion.pdf`, pág. PDF 7):** en la línea `cmp [BP-10], CX` usa `CX` sin inicializar (el valor estaba en `DX`) y omite preservar `CX`. Abajo va la versión corregida reservando `2 B` iniciales con `SUB SP, 2`.

```text
Al entrar (tras SUB SP, 2 y PUSH BP):         Antes de los POP finales y RET:
  [BP+6]  indice (entrada 1 palabra)            [BP+6]  mayor       (salida 1)
  [BP+4]  retorno (IP)                          [BP+4]  indiceMayor (salida 2)
  [BP+2]  hueco reservado (SUB SP, 2)           [BP+2]  retorno (IP) <- SP tras POP BP
  [BP]    BP viejo                              [BP]    BP viejo
```

```asm
buscoMayor PROC              ; devuelve mayor e indiceMayor en pila
    SUB  SP, 2               ; reserva 2 B extra para 2 salidas + retorno
    PUSH BP                  ; salva BP
    MOV  BP, SP              ; marco fijo
    PUSH AX                  ; salva AX
    PUSH BX                  ; salva BX
    PUSH CX                  ; salva CX
    PUSH DX                  ; salva DX
    PUSH SI                  ; salva SI
    PUSH DI                  ; salva DI
    MOV  BX, [BP+6]          ; BX = indice (unsigned char)
    AND  BX, 00FFh           ; limpia byte alto (0..255)
    CMP  BX, 0               ; ¿indice == 0 (NULL)?
    JNE  no_nulo             ; no: explorar subárboles
    XOR  DX, DX              ; mayor = 0
    XOR  DI, DI              ; indiceMayor = 0
    JMP  fin_mayor           ; va al epílogo
no_nulo:                     ; nodo de 4 B: +0 hijoIzq, +1 hijoDer, +2 dato
    SHL  BX, 1               ; BX = 2 * indice
    SHL  BX, 1               ; BX = 4 * indice (desplazamiento en ES)
    XOR  AX, AX              ; AX = 0 para extender unsigned char
    MOV  AL, ES:[BX]         ; AL = arbol[indice].hijoIzq
    PUSH AX                  ; parámetro hijoIzq
    CALL buscoMayor          ; busca máximo izquierdo
    POP  DI                  ; DI = indice1 (salida 2 en tope)
    POP  DX                  ; DX = mayor1  (salida 1 debajo)
    XOR  AX, AX              ; limpia AH
    MOV  AL, ES:[BX+1]       ; AL = arbol[indice].hijoDer
    PUSH AX                  ; parámetro hijoDer
    CALL buscoMayor          ; busca máximo derecho
    POP  SI                  ; SI = indice2
    POP  CX                  ; CX = mayor2
    CMP  CX, DX              ; ¿mayor2 >= mayor1? (unsigned short: sin signo)
    JB   comp_raiz           ; si mayor2 < mayor1 mantiene (DX, DI)
    MOV  DX, CX              ; mayor1 = mayor2
    MOV  DI, SI              ; indice1 = indice2
comp_raiz:                   ; compara mejor hijo contra nodo actual
    MOV  CX, ES:[BX+2]       ; CX = arbol[indice].dato
    CMP  CX, DX              ; ¿dato >= mayor1? (sin signo)
    JB   fin_mayor           ; menor: conserva el mejor de los hijos
    MOV  DX, CX              ; mayor1 = dato
    MOV  DI, [BP+6]          ; indice1 = indice actual
    AND  DI, 00FFh           ; asegura byte bajo limpio
fin_mayor:                   ; reacomoda 2 salidas + retorno debajo
    MOV  AX, [BP+4]          ; AX = retorno original
    MOV  [BP+2], AX          ; mueve retorno al hueco reservado
    MOV  [BP+6], DX          ; salida 1: mayor
    MOV  [BP+4], DI          ; salida 2: indiceMayor
    POP  DI                  ; restaura DI
    POP  SI                  ; restaura SI
    POP  DX                  ; restaura DX
    POP  CX                  ; restaura CX
    POP  BX                  ; restaura BX
    POP  AX                  ; restaura AX
    POP  BP                  ; SP queda sobre [BP+2] (retorno)
    RET                      ; vuelve dejando indiceMayor y mayor al llamador
buscoMayor ENDP              ; fin de buscoMayor
```

```text
Stack mínimo para 255 nodos (índices 1..255, peor caso lista + llamada con 0):
  por llamada  = entrada (2 B) + retorno (2 B) + hueco (2 B) + BP (2 B) + 6 regs (12 B) = 20 B
  stack mínimo = 256 × 20 B = 5120 B  (con 4 regs salvados como la oficial: 256 × 16 = 4096 B)
```

### 10.5 Mapa rápido de Prácticos 7–8 y errores clásicos que debés evitar

> **Fuente:** `T07_2026_practico_07_assembler_8086.pdf`, `T07_2026_practico_08_recursion_8086.pdf` y `2026_guia_p2_08_microprocesador_8086.pdf` (págs. 26–27).

| Fuente | Ejercicio | Clave técnica del ejercicio |
|---|---|---|
| `T07_2026_practico_07_assembler_8086.pdf` | **Ej. 1–3** | `ADD AX, BX` + `JO` a `0x800:0x100`; copia de bytes con `SI`/`DI`; búsqueda en `ES` preservando todo |
| `T07_2026_practico_07_assembler_8086.pdf` | **Ej. 4–5** | `MUL` byte (`AL×AL→AX`); `DIV` palabra (`XOR DX, DX` previo); suma 1024 words con `JC` |
| `T07_2026_practico_07_assembler_8086.pdf` | **Ej. 6–9** | Lista estática `3 B` (`dato`+`sig`); `mi_var[3]`; compresión *Run-Length Encoding*; matriz 4×4 |
| `T07_2026_practico_08_recursion_8086.pdf` | **Ej. 1–6** | `ConstruirCadena`; `Fibonacci`; búsqueda en 256 nodos; `profundidad` (*far*); `cantidadBifurcaciones`; `Torres de Hanoi` |

| Error detectado en resueltos / estudiantes | Causa | Corrección obligatoria |
|---|---|---|
| `XOR ES, ES` o `MOV ES, 0` | Segmento no admite ALU ni inmediato directo | `XOR AX, AX` y `MOV ES, AX` |
| `SP:[BP+6]` | `SP` no es registro de segmento | `[BP+6]` ya usa `SS` por defecto |
| `SHL BX, 2` | 8086 solo desplaza `1` o `CL` bits | Dos `SHL BX, 1` o `MOV CL, 2; SHL BX, CL` |
| `JG`/`JL` con direcciones/tamaños | Comparación sin signo evaluada con flags con signo | Usar `JA`/`JB`/`JAE`/`JBE` sin signo |
| `DIV CX` tras `MUL` o con signo negativo | `DX` contiene basura alta | `XOR DX, DX` si es sin signo |
| Olvidar el `+1` en cálculo de stack | Se ignora el marco del caso base `NULL` | Contar `(N + 1) × tamaño_marco` |
---

## 11. Profundización bibliográfica (Morris Mano, Stallings y CS:APP)

> **Siglas de esta sección**
- **RISC / CISC**: computadora de repertorio reducido / complejo
- **SP** (*Stack Pointer*): puntero de pila

> **Fuente (bibliografía complementaria):** Morris Mano (3.ª ed., Cap. 8, sec. 8-3, 8-5 y 8-7, págs. 249–253, 262–266, 280–283), William Stallings (8.ª ed., Cap. 10–12 y Ap. 10A–10B, págs. 390–399) y CS:APP (3.ª ed., Cap. 3, sec. 3.7, pág. 274 — nota: x86-64).

| Aspecto arquitectónico | Referencia en Morris Mano (3.ª ed.) | Contraste con Intel 8086 del curso |
|---|---|---|
| **Organización de pila y `SP`** | Modela la pila en memoria con `SP` apuntando al tope y muestra cómo `CALL` guarda la dirección de retorno en pila para habilitar subrutinas anidadas y recursión (*sec. 8-3 y 8-7, págs. 251, 280*). | En 8086 la pila crece hacia direcciones **menores** (`SP ← SP - 2` en `PUSH`/`CALL`), usando `SS:SP` y marco con `BP`. |
| **Modos de direccionamiento** | Sistematiza inmediato, directo, indirecto, por registro, relativo al `PC` e indexado con ejemplo numérico completo (*sec. 8-5, págs. 262–266*). | Equivale a los 4 modos del curso (*registro, inmediato, directo, indirecto* + variante indizada `[BX+SI+desp]`). |
| **Saltos condicionales (`BE`/`BZ`, `BNE`/`BNZ`)** | Señala que los mnemónicos `BE`/`BZ` y `BNE`/`BNZ` comparten código de máquina porque ambos evalúan la bandera `Z`, y distingue comparaciones sin signo de con signo (*sec. 8-7, pág. 280*). | En 8086 pasa lo mismo con `JE`/`JZ` y `JNE`/`JNZ`, además de `JA`/`JB` (sin signo) frente a `JG`/`JL` (con signo) en `cartillaIntel.pdf`. |

---

## Anexo A: Siglas y variables de este documento

> **Fuente:** Consolidado de `Proyecto/GLOSARIO.md`, `T07_2016_cartilla_instrucciones_8086.pdf` y `2026_guia_p2_08_microprocesador_8086.pdf` (págs. 28–29).

| Sigla / Símbolo | Inglés / Origen | Significado en español |
|---|---|---|
| **ABB** | — | Árbol Binario de Búsqueda |
| **ADC / SBB** | *Add with Carry / Subtract with Borrow* | Suma con acarreo / resta con préstamo |
| **AF** | *Auxiliary carry Flag* | Bandera de acarreo auxiliar |
| **AH / AL / AX** | *Accumulator High / Low / Extended* | Mitades de 8 bits y registro acumulador de 16 bits |
| **ALU** | *Arithmetic Logic Unit* | Unidad aritmético-lógica |
| **ASCII** | *American Standard Code for Information Interchange* | Codificación estándar de caracteres de 1 byte |
| **B / KB / MB** | *Byte / Kilobyte / Megabyte* | `1 B = 8 bits`; `1 KB = 1024 B`; `1 MB = 1024 KB` |
| **BH / BL / BX** | *Base High / Low / Extended* | Registro base de 16 bits y sus mitades de 8 bits |
| **BIU / EU** | *Bus Interface Unit / Execution Unit* | Unidad de interfaz con el bus / unidad de ejecución |
| **BP / SP** | *Base Pointer / Stack Pointer* | Puntero base del marco y puntero al tope de pila |
| **CBW / CWD** | *Convert Byte to Word / Word to Doubleword* | Extensión de signo `AL→AX` / `AX→DX:AX` |
| **CF / OF** | *Carry Flag / Overflow Flag* | Acarreo sin signo / desborde con signo |
| **CH / CL / CX** | *Count High / Low / Extended* | Registro contador de bucles y desplazamientos |
| **CISC** | *Complex Instruction Set Computer* | Computadora de conjunto complejo de instrucciones |
| **CLD / STD** | *Clear / Set Direction Flag* | Pone `DF = 0` / `DF = 1` |
| **CLI / STI** | *Clear / Set Interrupt Flag* | Deshabilita (`IF = 0`) / habilita (`IF = 1`) interrupciones |
| **CMP** | *CoMPare* | Resta temporal que solo modifica banderas |
| **CPU** | *Central Processing Unit* | Unidad central de proceso |
| **CS / DS / SS / ES** | *Code / Data / Stack / Extra Segment* | Registros de segmento de código, datos, pila y extra |
| **DB / DW / DD** | *Define Byte / Word / Doubleword* | Directivas de reserva de 1, 2 o 4 bytes |
| **DESP / SEG** | *Offset / Segment* | Desplazamiento de 16 bits y valor de segmento |
| **DF / IF / TF** | *Direction / Interrupt / Trap Flag* | Banderas de control de dirección, interrupciones y paso a paso |
| **DH / DL / DX** | *Data High / Low / Extended* | Registro de datos, mitad alta `DX:AX` y puerto > 255 |
| **DIV / MUL** | *Unsigned Divide / Multiply* | División y multiplicación sin signo |
| **DUP / EQU / PTR** | *DUPlicate / EQUate / PoinTeR* | Directivas de repetición, constante y tamaño explícito |
| **E/S** | *Input / Output (I/O)* | Entrada y salida |
| **IDIV / IMUL** | *Signed Divide / Multiply* | División y multiplicación con signo |
| **IN / OUT** | *Input / Output port* | Lectura y escritura en puertos de E/S |
| **INT / IRET** | *Interrupt / Interrupt Return* | Interrupción por software y retorno de interrupción |
| **IP** | *Instruction Pointer* | Puntero de próxima instrucción |
| **IRQ / ISR / IVT** | *Interrupt Request / Service Routine / Vector Table* | Pedido, rutina y tabla de vectores de interrupción |
| **JA / JB / JG / JL** | *Jump Above / Below / Greater / Less* | Saltos condicionales sin signo (`A/B`) y con signo (`G/L`) |
| **MOAB** | — | Manejador y Ordenador de Árboles de Búsqueda (Lab 1, 2023) |
| **N / n / h / k / K** | — | Cantidad de nodos (`N/n`), altura (`h`), uso interno (`k` B / `K` palabras) |
| **NEG / NOT** | *Negate / Logical NOT* | Complemento a 2 (`0 - op`) y complemento bit a bit |
| **NULL** | *Null pointer / terminator* | Puntero o carácter nulo (`0`, o `8000h` en Lab 1) |
| **PF / SF / ZF** | *Parity / Sign / Zero Flag* | Banderas de paridad, signo negativo y resultado cero |
| **PROC / ENDP** | *Procedure / End Procedure* | Directivas de inicio y fin de subrutina |
| **PUSHF / POPF** | *Push / Pop Flags* | Apila / desapila el registro `FLAGS` |
| **RGB** | *Red, Green, Blue* | Componentes de color rojo, verde y azul |
| **ROL / ROR / SAL / SAR / SHL / SHR** | *Rotate / Shift instructions* | Instrucciones de rotación y corrimiento de bits |
| **SI / DI** | *Source / Destination Index* | Índices fuente y destino |

---

## Anexo B: Registro completo de fuentes citadas

| Archivo en el repositorio | Tipo | Secciones respaldadas |
|---|---|---|
| `Material_Curso/Temario/11_Arquitectura_Intel_x86/Notas_8086_Microprocesador_General_2011_v2.2.pdf` | Apunte oficial | Secciones 1, 3, 4, 5 |
| `Material_Curso/Material_Curso_Anterior/Notas de teórico 2025 y 2024-20261125/2024/8086-parte-1.pdf` | Apunte oficial | Secciones 1, 2, 3, 4, 6 |
| `Material_Curso/Material_Curso_Anterior/Notas de teórico 2025 y 2024-20261125/2024/8086-parte-2.pdf` | Apunte oficial | Secciones 3, 7, 9 |
| `Material_Curso/Temario/11_Arquitectura_Intel_x86/Notas_8086_Parte1_Ensamblador_y_Memoria_2016.pdf` | Apunte oficial | Secciones 1, 3 |
| `Material_Curso/Temario/11_Arquitectura_Intel_x86/cartillaIntel.pdf` | Cartilla de examen | Portada, Secciones 2, 4, 5, Anexo A |
| `Material_Curso/Temario/11_Arquitectura_Intel_x86/Notas_8086_Parte3_Interrupciones_y_DMA_2017.pdf` | Apunte oficial | Sección 9 |
| `Material_Curso/OpenFING/Teorico_2022/2022_clase_14_microprocesador_8086_1.md` | Transcripción clase | Portada, Secciones 1, 2, 3 |
| `Material_Curso/OpenFING/Teorico_2022/2022_clase_15_microprocesador_8086_2.md` | Transcripción clase | Secciones 3, 6, 7, 8 |
| `Material_Curso/Temario/11_Arquitectura_Intel_x86/Presentacion-practico7_2026.pdf` | Diapositiva docente | Sección 3 |
| `Material_Curso/Temario/11_Arquitectura_Intel_x86/tips - resentacion-practico8.pptx.pdf` | Diapositiva docente | Secciones 7, 8 |
| `Material_Curso/Temario/12_Entrada_Salida_e_Interrupciones/Presentacion-practico10.pdf` | Diapositiva docente | Sección 9 |
| `Material_Curso/Temario/11_Arquitectura_Intel_x86/Practico07_2026.pdf` | Práctico oficial | Secciones 1, 3, 10 |
| `Material_Curso/Temario/11_Arquitectura_Intel_x86/Práctico 8.pdf` | Práctico oficial | Sección 10 |
| `Material_Curso/Temario/11_Arquitectura_Intel_x86/taller07.pdf` | Taller oficial | Secciones 4, 10 |
| `Material_Curso/Temario/11_Arquitectura_Intel_x86/taller08.pdf` | Taller oficial | Sección 10 |
| `Material_Curso/Material_Complementario_No_Oficial/Guia_Segundo_Parcial_2026/2026_guia_p2_08_microprocesador_8086.pdf` | Guía previa v2 | Portada y Secciones 1–10 |
| `Material_Curso/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` | Bibliografía | Secciones 2, 3 |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solSegundoParcial2022.pdf` | Parcial oficial | Secciones 6, 7 |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2023.pdf` | Parcial oficial | Sección 3 |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2024/solSegundoParcialAC2024.pdf` | Parcial oficial | Sección 8 |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2025/solSegundoParcialAC2025.pdf` | Parcial oficial | Sección 8 |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2024/Taller_Preparación_Segundo_Parcial.pdf` | Taller oficial | Sección 10 |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2014/solExAC201412.pdf` | Examen oficial | Sección 10 |
| `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm` | Proyecto propio | Secciones 2, 4, 5, 6, 7, 8, 10 |
| `Material_Curso/Material_Complementario_No_Oficial/Practicos_Resueltos_Estudiantes/Practico_07/Ejercicios Resueltos.pdf` | Práctico resuelto (no oficial) | Complemento práctico de assembler 8086 |
| `Material_Curso/Material_Complementario_No_Oficial/Practicos_Resueltos_Estudiantes/Practico_08/Ejercicios Resueltos.pdf` | Práctico resuelto (no oficial) | Complemento práctico de recursión y pila en 8086 |
| `Material_Curso/Bibliografia/Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf` | Bibliografía | Cap. 3 (pila, procedimientos y recursión en x86-64 como referencia) |
| `Material_Curso/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf` | Bibliografía | Complemento bibliográfico (Cap. 8, sec. 8-3, 8-5 y 8-7, págs. 249–253, 262–266, 280–283) |
