# Glosario — Arquitectura de Computadoras y Lab 1 (MOAB)

Referencia unificada de siglas (con significado en inglés y español) y conceptos técnicos respaldados por `Material_Curso/` y [`../Laboratorio1/Documentacion/`](../Laboratorio1/Documentacion/). Las rutas temáticas que aparecen en este glosario pueden conservar nombres de la organización histórica; la segmentación vigente de documentos de estudio está en [`SEGMENTACION_DOCUMENTOS_V5.md`](SEGMENTACION_DOCUMENTOS_V5.md).

---

## 1. Siglas de arquitectura y CPU

| Sigla | Inglés | Español | Tema / Fuente |
|---|---|---|---|
| **CPU** | *Central Processing Unit* | Unidad Central de Proceso | `10_CPU/` (`notas-T14`, Clases 12–13 (2022)) |
| **ALU** | *Arithmetic Logic Unit* | Unidad Aritmético-Lógica | `09_Maquina_Logica_General/` – `10_CPU/` (`T12`–`T14`) |
| **UC** | — | Unidad de Control | `09_Maquina_Logica_General/` – `10_CPU/` (`T12`–`T14`) |
| **PC / IP** | *Program Counter* / *Instruction Pointer* | Contador de Programa / Puntero de Instrucción | `10_CPU/` – `11_Arquitectura_Intel_x86/` (`T13`, `8086`) |
| **IR** | *Instruction Register* | Registro de Instrucción | `10_CPU/` (`T13`, `T14`) |
| **MAR** | *Memory Address Register* | Registro de Dirección de Memoria | `10_CPU/` (`T13`, `T14`) |
| **MDR / MBR** | *Memory Data / Buffer Register* | Registro de Datos / Buffer de Memoria | `10_CPU/` (`T13`, `T14`) |
| **MAL** | *Microassembly Language* | Lenguaje Microensamblador *(no evaluado en 2.º parcial según Clase 13 (2022))* | `10_CPU/` / `MEMORIA_DE_TRABAJO.md` |
| **ISA** | *Instruction Set Architecture* | Arquitectura del Conjunto de Instrucciones | `10_CPU/` – `11_Arquitectura_Intel_x86/` (Clases 13–14 (2022)) |
| **CISC / RISC** | *Complex / Reduced Instruction Set Computer* | Computadora de Conjunto de Instrucciones Complejo / Reducido | `10_CPU/`, `14_Pipeline/` (`T14`, `T18`) |

## 2. Siglas del Microprocesador 8086 y Lab 1

| Sigla | Inglés | Español | Tema / Fuente |
|---|---|---|---|
| **BIU** | *Bus Interface Unit* | Unidad de Interfaz de Bus | `11_Arquitectura_Intel_x86/` (`8086-parte-1.pdf`) |
| **EU** | *Execution Unit* | Unidad de Ejecución | `11_Arquitectura_Intel_x86/` (`8086-parte-1.pdf`) |
| **CS / DS / SS / ES** | *Code / Data / Stack / Extra Segment* | Segmento de Código / Datos / Pila / Extra | `11_Arquitectura_Intel_x86/` (`Notas_8086_Microprocesador_General_2011_v2.2.pdf`, Lab 1 `#define ES 7000h`) |
| **AX, BX, CX, DX** | *Accumulator, Base, Count, Data* | Registros de propósito general (16 bits) | `11_Arquitectura_Intel_x86/` / `Laboratorio1/Documentacion/CONCEPTOS_DE_8086.md` |
| **SI / DI** | *Source Index / Destination Index* | Índice Fuente / Índice Destino | `11_Arquitectura_Intel_x86/` / `obligatorio.asm` |
| **SP / BP** | *Stack Pointer / Base Pointer* | Puntero de Pila / Puntero Base | `11_Arquitectura_Intel_x86/` / `obligatorio.asm` |
| **FLAGS (ZF, SF, CF, OF, IF, DF)** | *Status/Control Flags* | Banderas: Cero, Signo, Acarreo, Desbordamiento, Interrupción, Dirección | `11_Arquitectura_Intel_x86/` (`cartillaIntel.pdf`) |
| **Ca2** | — | Complemento a 2 | `03_Representacion_interna_de_datos/` / `obligatorio.asm` (`0x8000 = -32768`) |
| **MOAB** | — | Manejador y Ordenador de Árboles de Búsqueda | `Laboratorio1/Documentacion/ARQUITECTURA_DEL_PROGRAMA.md` |
| **ABB** | — | Árbol Binario de Búsqueda | `obligatorio.cpp` / `obligatorio.asm` |

## 3. Siglas de E/S, Pipeline, Superescalares y Memoria

| Sigla | Inglés | Español | Tema / Fuente |
|---|---|---|---|
| **E/S (I/O)** | *Input / Output* | Entrada / Salida | `12_Entrada_Salida_e_Interrupciones/` (`notas-T15`, Clases 16–18 (2022)) |
| **IRQ** | *Interrupt Request* | Solicitud de Interrupción | `12_Entrada_Salida_e_Interrupciones/` (`notas-T16`, `Notas_8086_Parte3_Interrupciones_y_DMA_2017.pdf`) |
| **INTA** | *Interrupt Acknowledge* | Reconocimiento de Interrupción | `12_Entrada_Salida_e_Interrupciones/` (`notas-T16`) |
| **IVT** | *Interrupt Vector Table* | Tabla de Vectores de Interrupción (primeros 1024 B en 8086, `256 × 4 B`) | `11_Arquitectura_Intel_x86/` (`Notas_8086_Parte3_Interrupciones_y_DMA_2017.pdf`) |
| **PIC** | *Programmable Interrupt Controller* | Controlador Programable de Interrupciones (ej. 8259) | `12_Entrada_Salida_e_Interrupciones/` (`notas-T16`) |
| **DMA** | *Direct Memory Access* | Acceso Directo a Memoria | `12_Entrada_Salida_e_Interrupciones/` (`notas-T15`, `Notas_8086_Parte3_Interrupciones_y_DMA_2017.pdf`) |
| **CPI / IPC** | *Cycles Per Instruction / Instructions Per Cycle* | Ciclos por Instrucción / Instrucciones por Ciclo | `14_Pipeline/`, `15_Superescalares/` (`Notas-T18`, `Notas_Superescalares_2025.pdf`, Clase 19 (2022)) |
| **RAW / WAR / WAW** | *Read-After-Write / Write-After-Read / Write-After-Write* | Dependencias verdadera, anti-dependencia y de salida | `14_Pipeline/`, `15_Superescalares/` (`Notas-T18`, `Notas_Superescalares_2025.pdf`, Clase 21 (2022)) |
| **ILP / MLP** | *Instruction-Level / Machine-Level Parallelism* | Paralelismo a nivel de instrucción / nivel de máquina | `15_Superescalares/` (`Notas_Superescalares_2025.pdf`, `Practico12.pdf`) |
| **TLB** | *Translation Lookaside Buffer* | Búfer de traducción anticipada (caché de tablas de páginas) | `13_Jerarquia_de_Memoria/` (`notas-T19`, Clase 20 (2022)) |
| **SRAM / DRAM** | *Static / Dynamic Random Access Memory* | Memoria RAM Estática / Dinámica | `06_Memorias/` y `13_Jerarquia_de_Memoria/` (`notas-T09`, `notas-T19`) |
| **ROM** | *Read-Only Memory* | Memoria de Solo Lectura | `06_Memorias/` (`notas-T06`) |
| **FF / MEF (FSM)** | *Flip-Flop / Finite State Machine* | Biestable / Máquina de Estados Finitos (Mealy y Moore) | `06_Memorias/` – `08_Circuitos_Secuenciales/` (`notas-T07`, `T10`, `T11`) |
