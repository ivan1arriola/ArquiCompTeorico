# Bibliografía del Curso

Guía unificada de los **4 libros** disponibles en esta carpeta, con su enfoque pedagógico, advertencias de alcance respecto al programa vigente (`1466`) y mapeo capítulo por capítulo hacia [`Temario/`](../Temario/) y [`Material_Estudio_Personalizado/`](../../Material_Estudio_Personalizado/).

> **Según el programa vigente, la bibliografía básica son las Notas de Teórico (`Temario/NN/Notas_*.pdf`); los libros de esta carpeta son complementarios.**

---

## 1. Textos disponibles y cuándo conviene usar cada uno

| Libro | Archivo | Páginas / Formato | Para qué temas conviene más |
|---|---|---|---|
| **M. Morris Mano** — *Computer System Architecture* (3.ª ed.) | [`Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf`](Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf) | `539` págs. · PDF digital buscable con marcadores | **Lógica digital y hardware base:** Boole, Karnaugh, combinatorios, flip-flops, contadores, ROM/RAM (Cap. 1–2), numeración/complementos (Cap. 3), RTL y máquina básica (Cap. 4–5), microprogramación (Cap. 7), E/S y DMA (Cap. 11). |
| **William Stallings** — *Computer Organization and Architecture* (8.ª ed., 2010) | [`William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf`](William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf) | `881` págs. · PDF digital buscable con marcadores | **Visión de arquitectura y organización:** buses e interconexión (Cap. 3), caché y memoria (Cap. 4–6, 8), E/S y DMA (Cap. 7), formatos y modos de direccionamiento (Cap. 10–11), CPU y control (Cap. 12, 15–16), superescalares (Cap. 14) y coherencia MESI (Cap. 17.3). |
| **William Stallings** — *Erratas oficiales (4.ª a 11.ª ed.)* | [`Errata-COA8e-0911.pdf`](COA-Errata/Errata-COA8e-0911.pdf) *(en [`COA-Errata/`](COA-Errata/))* | `9` archivos descomprimidos (`.pdf` y `.txt`) | **Correcciones de imprenta:** fe de erratas oficial del autor para la 8.ª edición (`Errata-COA8e-0911.pdf`) y demás ediciones. |
| **John L. Hennessy & David A. Patterson** — *Computer Architecture: A Quantitative Approach* (6.ª ed.) | [`Computer Architecture, Sixth Edition_ A Quantitative Approach ( PDFDrive ).pdf`](<Computer Architecture, Sixth Edition_ A Quantitative Approach ( PDFDrive ).pdf>) | `1527` págs. · PDF | **Apoyo extra (no figura en la bibliografía del programa):** pipeline y superescalares. La página del curso cita la 5.ª ed. (Apéndice C y Cap. 3); esta es la 6.ª, así que los números de sección pueden diferir. No se armó mapeo por capítulo. |
| **R. E. Bryant & D. R. O'Hallaron** — *Computer Systems: A Programmer's Perspective* (CS:APP, 3.ª ed. Global, 2016) | [`Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf`](Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf) | `1105` págs. · PDF digital buscable con marcadores *(última edición publicada)* | **Puente programación ↔ hardware:** enteros Ca2, punto flotante IEEE 754 y operaciones bit a bit en C (Cap. 2), pila y recursión a nivel máquina (Cap. 3), pipeline y *hazards* (Cap. 4.4–4.5), localidad, caché y memoria virtual/TLB (Cap. 6 y 9). |

---

## 2. Reglas de lectura y advertencias respecto al curso (FING)

1. **Paginación en el visor PDF:**
   - En **Stallings (8.ª ed.)**, el número de página en el visor PDF equivale aproximadamente a la **página impresa + 23** (las páginas citadas en la tabla corresponden al índice impreso del libro). Excepción: Cap. 19, 20 y 21, con numeración propia `NN-N` (ver punto 4).
   - En **Morris Mano (3.ª ed.)** y **CS:APP (3.ª ed.)**, las páginas citadas corresponden a la numeración impresa de cada libro (usar los marcadores del PDF o sumar las páginas de portada/prefacio).
2. **Lo que NO se evalúa en el curso:**
   - **MAL** (lenguaje microensamblador): no entra (confirmado en `Clase 13 (2022)`).
   - **Algoritmo de Tomasulo** (planificación dinámica avanzada): no entra (confirmado en foro EVA).
3. **Diferencia de arquitectura en CS:APP Cap. 3:**
   - CS:APP Cap. 3 explica ensamblador sobre **x86-64** (64 bits), mientras que el curso evalúa **Intel 8086** (16 bits, segmentación `SEG × 16 + DESP` y cartilla [`cartillaIntel.pdf`](../Temario/11_Arquitectura_Intel_x86/cartillaIntel.pdf)). Usá CS:APP Cap. 3 solo como apoyo conceptual para pila y recursión.
4. **Capítulos 19 y 20 de Stallings 8e (incluidos en el PDF):**
   - El PDF de Stallings 8e **sí incluye** el Cap. 19 (*Number Systems*, páginas de visor `763–770`; problemas 19.1–19.15 en la `770`) y el Cap. 20 (*Digital Logic*, `771–811`; la `812` está en blanco). Después viene el Cap. 21 (*IA-64*, `813–846`).
   - Dentro de esos capítulos la numeración impresa es `19-N` / `20-N`, así que **no rige** el desfase «visor = impresa + 23». Para el Cap. 20: página de visor = `770 + N` (p. ej. `20-7` está en la `777`).
   - Portal oficial de recursos de Stallings 8e: http://WilliamStallings.com/ComputerOrganization/styled-2/

---

## 3. Mapeo completo por tema (`Temario/` y `Material_Estudio_Personalizado/`)

| # | Tema (`Temario/`) | Guía de estudio (`Material_Estudio_Personalizado/`) | Morris Mano (3.ª ed.) | Stallings (8.ª ed., 2010) | Bryant & O'Hallaron (CS:APP 3.ª ed., 2016) |
|---|---|---|---|---|---|
| `00` | [Introducción al curso](../Temario/00_Introducción_al_curso/introducci_n.md) | [`00_Introduccion_al_curso.md`](../../Material_Estudio_Personalizado/00_Introduccion_al_curso.md) | Cap. 1 sec. 1-1 (*Digital Computers*, p. 1) | Cap. 1 (*Introduction*, p. 8) y Cap. 2 (*Computer Evolution*, p. 16) | Cap. 1 (*A Tour of Computer Systems*, p. 37) |
| `01` | [Sistemas de numeración](../Temario/01_Sistemas_de_Numeracion/sistemas_de_numeraci_n.md) | [`01_Sistemas_de_Numeracion.md`](../../Material_Estudio_Personalizado/01_Sistemas_de_Numeracion.md) | Cap. 3 sec. 3-1 (*Number Systems*, p. 68) | Cap. 19 (*Number Systems*, 19-1; visor p. 763) | Cap. 2 sec. 2.1.1 (*Hexadecimal Notation*, p. 72) |
| `02` | [Códigos y errores](../Temario/02_Codigos_y_errores/c_digos_y_errores.md) | [`02_Codigos_y_errores.md`](../../Material_Estudio_Personalizado/02_Codigos_y_errores.md) | Cap. 3 sec. 3-5 (*Gray/BCD/ASCII*, p. 84) y 3-6 (*Error Detection Codes*, p. 87) | Cap. 5 sec. 5.2 (*Error Correction*, p. 169) | Cap. 2 sec. 2.1.4 (*Representing Strings*, p. 85) |
| `03` | [Representación interna de datos](../Temario/03_Representacion_interna_de_datos/representaci_n_interna_de_datos.md) | [`03_Representacion_interna_de_datos.md`](../../Material_Estudio_Personalizado/03_Representacion_interna_de_datos.md) | Cap. 3 sec. 3-2 a 3-4 (p. 74–83) y Cap. 10 (*Computer Arithmetic*, p. 335) | Cap. 9 (*Computer Arithmetic*: 9.2–9.5, p. 307–342) | Cap. 2 (*Representing and Manipulating Information*, p. 67: 2.2–2.4) |
| `04` | [Álgebra de Boole](../Temario/04_Algebra_de_Bool/algebra_de_bool.md) | [`04_Algebra_de_Boole.md`](../../Material_Estudio_Personalizado/04_Algebra_de_Boole.md) | Cap. 1 sec. 1-3 (*Boolean Algebra*, p. 7) y 1-4 (*Map Simplification*, p. 12) | Cap. 20 sec. 20.1 (*Boolean Algebra*, 20-2; visor p. 772) | Cap. 2 sec. 2.1.6 (p. 86) y Cap. 4 sec. 4.2 (p. 408) |
| `05` | [Circuitos combinatorios](../Temario/05_Circuitos_Combinatorios/circuitos_combinatorios.md) | [`05_Circuitos_Combinatorios.md`](../../Material_Estudio_Personalizado/05_Circuitos_Combinatorios.md) | Cap. 1 sec. 1-2, 1-5 (p. 5, 20) y Cap. 2 sec. 2-1 a 2-3 (*DEC/ENC/MUX*, p. 41–49) | Cap. 20 sec. 20.2 (*Gates*, 20-4) y 20.3 (*Combinational Circuits*, 20-7) | Cap. 4 sec. 4.2.1–4.2.3 (p. 409–416) |
| `06` | [Memorias](../Temario/06_Memorias/memorias.md) | [`06_Memorias.md`](../../Material_Estudio_Personalizado/06_Memorias.md) | Cap. 1 sec. 1-6 (*Flip-Flops*, p. 24) y Cap. 2 sec. 2-4 a 2-7 (*Registers/Counters/RAM/ROM*, p. 50–62) | Cap. 5 (*Internal Memory Technology*, p. 158) y Cap. 20 sec. 20.4–20.5 (20-24 a 20-37) | Cap. 4 sec. 4.2.5 (p. 417) y Cap. 6 sec. 6.1.1 (*RAM*, p. 617) |
| `07` | [Máquinas de estado](../Temario/07_Maquinas_De_Estado/m_quinas_de_estado.md) | [`07_Maquinas_De_Estado.md`](../../Material_Estudio_Personalizado/07_Maquinas_De_Estado.md) | Cap. 1 sec. 1-7 (*State Table & State Diagram*, p. 29–33) | Cap. 20 sec. 20.4 (*Sequential Circuits*, 20-24) | Cap. 4 sec. 4.2.5 (*Memory and Clocking*, p. 417) |
| `08` | [Circuitos secuenciales](../Temario/08_Circuitos_Secuenciales/circuitos_secuenciales.md) | [`08_Circuitos_Secuenciales.md`](../../Material_Estudio_Personalizado/08_Circuitos_Secuenciales.md) | Cap. 1 sec. 1-7 (*Sequential Circuits & Design Procedure*, p. 29–37) | Cap. 20 sec. 20.4 (*Sequential Circuits*, 20-24) | Cap. 4 sec. 4.3 (*Sequential Y86-64 Implementations*, p. 420) |
| `09` | [Máquina lógica general](../Temario/09_Maquina_Logica_General/m_quina_l_gica_general.md) | [`09_Maquina_Logica_General.md`](../../Material_Estudio_Personalizado/09_Maquina_Logica_General.md) | Cap. 4 (*Register Transfer & Microoperations*, p. 93) y Cap. 5 (*Basic Computer*, p. 125) | Cap. 3 (*Computer Function and Interconnection*, p. 65: 3.1–3.4) | Cap. 1 sec. 1.4 (*Processors Read and Interpret Instructions*, p. 43) |
| `10` | [CPU](../Temario/10_CPU/cpu.md) | [`10_CPU.md`](../../Material_Estudio_Personalizado/10_CPU.md) | Cap. 7 (*Microprogrammed Control*, p. 215) y Cap. 8 (*CPU*, p. 243–292) | Cap. 10 (p. 348), Cap. 11 (p. 400), Cap. 12 (p. 432), Cap. 15 (p. 561) y Cap. 16 (p. 586) | Cap. 4 sec. 4.1 y 4.3 (*ISA & Sequential Implementation*, p. 391, 420) |
| `11` | [Arquitectura Intel x86](../Temario/11_Arquitectura_Intel_x86/arquitectura_intel_x86.md) | [`11_Arquitectura_Intel_x86.md`](../../Material_Estudio_Personalizado/11_Arquitectura_Intel_x86.md) | Cap. 6 (*Programming the Basic Computer*, p. 175) y Cap. 8 sec. 8-3, 8-5, 8-7 (p. 249, 262, 280) | Cap. 2 sec. 2.3 (p. 44), Cap. 10–12 (secciones x86, Ap. 10A–10B p. 390–396) y Ap. B (p. 713) | Cap. 3 (*Machine-Level Representation*, p. 199: x86-64; pila y recursión sec. 3.7) |
| `12` | [E/S e Interrupciones](../Temario/12_Entrada_Salida_e_Interrupciones/e_s_e_interrupciones.md) | [`12_Entrada_Salida_e_Interrupciones.md`](../../Material_Estudio_Personalizado/12_Entrada_Salida_e_Interrupciones.md) | Cap. 11 (*Input–Output Organization*: modos, prioridad, DMA, IOP, p. 383–429) | Cap. 7 (*Input/Output*, p. 217: 7.3–7.6) y Cap. 3 sec. 3.4 (*Bus Interconnection*, p. 85) | Cap. 8 sec. 8.1 (*Exceptions*, p. 759) y Cap. 10 (*System-Level I/O*, p. 925) |
| `13` | [Jerarquía de memoria](../Temario/13_Jerarquia_de_Memoria/jerarqu_a_de_memoria.md) | [`13_Jerarquia_de_Memoria.md`](../../Material_Estudio_Personalizado/13_Jerarquia_de_Memoria.md) | Cap. 12 (*Memory Organization*: jerarquía, RAM/ROM, caché, memoria virtual, p. 447) | Cap. 4 (*Cache Memory*, p. 110), Cap. 6 (p. 184), Cap. 8 sec. 8.3–8.4 (p. 277) y Cap. 17.3 (*MESI*, p. 640) | Cap. 6 (*The Memory Hierarchy*, p. 615) y Cap. 9 (*Virtual Memory*, p. 837) |
| `14` | [Pipeline](../Temario/14_Pipeline/pipeline.md) | [`14_Pipeline.md`](../../Material_Estudio_Personalizado/14_Pipeline.md) | Cap. 9 sec. 9-1 a 9-5 (*Pipelining*, *Hazards*, *RISC Pipeline*, p. 301–320) | Cap. 12 sec. 12.4 (*Instruction Pipelining*, p. 444) y Cap. 13 sec. 13.5 (p. 500) | Cap. 4 sec. 4.4–4.5 (*Pipelining* y *Pipeline Hazards*, p. 448–504) |
| `15` | [Superescalares](../Temario/15_Superescalares/superescalares.md) | [`15_Superescalares.md`](../../Material_Estudio_Personalizado/15_Superescalares.md) | Cap. 9 sec. 9-6 (*Vector Processing & Superscalar Processors*, p. 327) | Cap. 14 (*ILP and Superscalar Processors*, p. 522) | Cap. 5 sec. 5.7–5.11 (*Understanding Modern Processors*, ILP, p. 553–589) |

---

## 4. Bibliografía adicional citada en la página del curso

- **John L. Hennessy & David A. Patterson — *Computer Architecture: A Quantitative Approach* (5.ª ed.):**
  - Citado en [`15_Superescalares/superescalares.md`](../Temario/15_Superescalares/superescalares.md): **Apéndice C (C.1–C.5)** para *Pipeline* y **Capítulo 3 (3.1–3.11)** para *Superescalares*.
  - **No figura en la bibliografía del programa vigente** (`General/programa-arqcomp-2024_vigente.md`, sec. 6: básica = Notas de Teórico; complementaria = Stallings, Bryant & O'Hallaron y Mano). Es solo apoyo extra.
  - La carpeta tiene la **6.ª edición** (`1527` págs.), no la 5.ª citada; los números de apéndice/capítulo pueden no coincidir y no se verificó la correspondencia.
