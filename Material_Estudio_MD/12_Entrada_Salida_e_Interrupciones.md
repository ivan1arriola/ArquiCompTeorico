---
titulo: "12 · Entrada/Salida, Interrupciones y Acceso Directo a Memoria"
modulo: "12"
parcial: "2do Parcial"
tema_eva: "Temario/12_Entrada_Salida_e_Interrupciones"
estilo: "v2"
estado: "completo"
fecha: "2026-11-25"
fuentes_principales:
  - "MaterialEnEVAYOpenFING/Temario/12_Entrada_Salida_e_Interrupciones/Notas_15_Entrada_y_Salida_2026_v4.4.pdf"
  - "MaterialEnEVAYOpenFING/Temario/12_Entrada_Salida_e_Interrupciones/Notas_16_Interrupciones_2026_v4.6.pdf"
  - "MaterialEnEVAYOpenFING/Temario/11_Arquitectura_Intel_x86/Notas_8086_Parte3_Interrupciones_y_DMA_2017.pdf"
  - "MaterialEnEVAYOpenFING/OpenFING/Teorico_2022/2022_clase_16_entrada_y_salida.md"
  - "MaterialEnEVAYOpenFING/OpenFING/Teorico_2022/2022_clase_17_interrupciones_1.md"
  - "MaterialEnEVAYOpenFING/OpenFING/Teorico_2022/2022_clase_18_interrupciones_2.md"
fuentes_complementarias:
  - "MaterialEnEVAYOpenFING/Material_Complementario_No_Oficial/Guia_Segundo_Parcial_2026/2026_guia_p2_04_entrada_salida_e_interrupciones.pdf"
  - "MaterialEnEVAYOpenFING/Temario/12_Entrada_Salida_e_Interrupciones/Letra-Interrupciones.pdf"
  - "MaterialEnEVAYOpenFING/Temario/12_Entrada_Salida_e_Interrupciones/Practico10.pdf"
  - "MaterialEnEVAYOpenFING/Temario/12_Entrada_Salida_e_Interrupciones/taller09.pdf"
  - "MaterialEnEVAYOpenFING/Temario/12_Entrada_Salida_e_Interrupciones/taller10.pdf"
  - "MaterialEnEVAYOpenFING/Temario/12_Entrada_Salida_e_Interrupciones/Ejercicio PropelLED-letra.pdf"
  - "MaterialEnEVAYOpenFING/Temario/12_Entrada_Salida_e_Interrupciones/Ejercicio PropelLED.pdf"
  - "MaterialEnEVAYOpenFING/Temario/12_Entrada_Salida_e_Interrupciones/presentacion-practico9 (1).pdf"
  - "MaterialEnEVAYOpenFING/Temario/12_Entrada_Salida_e_Interrupciones/Presentacion-practico10.pdf"
  - "MaterialEnEVAYOpenFING/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2024/solSegundoParcialAC2024.pdf"
  - "MaterialEnEVAYOpenFING/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2025/solSegundoParcialAC2025.pdf"
  - "MaterialEnEVAYOpenFING/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf"
  - "Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm"
  - "MaterialEnEVAYOpenFING/Material_Complementario_No_Oficial/Practicos_Resueltos_Estudiantes/Practico_09/Ejercicios Resueltos.pdf"
  - "MaterialEnEVAYOpenFING/Material_Complementario_No_Oficial/Practicos_Resueltos_Estudiantes/Practico_10/Ejercicios Resueltos.pdf"
  - "MaterialEnEVAYOpenFING/Bibliografia/Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf"
  - "MaterialEnEVAYOpenFING/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf"
---

# 12 · Entrada/Salida, Interrupciones y Acceso Directo a Memoria

> **Material de estudio integrado (Estilo v2)** · Arquitectura de Computadoras (Facultad de Ingeniería, UdelaR)
>
> **Cobertura de fuentes:** Apuntes teóricos del curso (`Tema_08_Entrada_Salida_e_Interrupciones`: capítulos 15 y 16 v4.4/v4.6 y apunte 8086 de clase 3 (2017)), transcripciones de las Clases 16, 17 y 18 (2022), diapositivas de Prácticos 9 y 10 (2026), Prácticos y Talleres 9 y 10 (2026), ejercicio `PropelLED` (2024 y 2025), Segundos Parciales 2024 y 2025 (con erratas oficiales auditadas), preguntas de parciales 2013–2022, bibliografía complementaria de Stallings (8.ª ed., Cap. 7), Morris Mano (3.ª ed., Cap. 11) y Bryant & O'Hallaron (CS:APP 3.ª ed., Caps. 8.1 y 10), guía previa `2026_guia_p2_04_entrada_salida_e_interrupciones.pdf` y tu Laboratorio 1 (`obligatorio.asm`, 2023).

## Guía rápida de evaluación en el Segundo Parcial

> **Fuente (guía previa y Clase 17 (2022)):** Paráfrasis esquemática de `2026_guia_p2_04_entrada_salida_e_interrupciones.pdf` (pág. 1) y `T08_2022_clase_17_interrupciones_1.md` (`p001`, `00:00:00–00:04:58`).

| Qué suele evaluarse en el parcial | Dónde está en esta guía |
|---|---|
| Buses del sistema, arbitraje, buses de expansión y topología de controladores | Sección 1 |
| Entrada/salida aislada frente a mapeada en memoria, registros y máscaras de bits | Sección 2 |
| Sondeo, interrupciones y Acceso Directo a Memoria (flujos, cuentas y robo de ciclo) | Sección 3 |
| Definición de interrupción, detección por nivel frente a flanco y ciclo de atención | Sección 4 |
| Identificación por hardware o software, controlador programable y prioridades | Sección 5 |
| Vector de interrupciones en 8086, instalación segura, máquina dedicada y Laboratorio 1 | Sección 6 |
| Productor-consumidor con cola circular (multiplexor) y ejercicio de display giratorio | Sección 7 |
| Parciales 2024 (bicicleta) y 2025 (controlador directo a memoria) con erratas, más Talleres 9–10 | Sección 8 |

| Qué te entregan en el parcial | Qué debés dominar sin mirar |
|---|---|
| La cartilla reducida de instrucciones del procesador 8086. | Diferenciar entrada/salida aislada y mapeada, y manipular bits con máscaras sin errores. |
| No hay que memorizar códigos numéricos de operación ni banderas por instrucción. | Explicar el ciclo completo de interrupción, prioridades y robo de ciclo de memoria. |
| No está permitido llevar apuntes ni calculadora. | Diseñar rutinas en C sin bloqueos, instalar en la tabla del 8086 y compilarlas con retorno seguro. |

---

## 1. Buses, periféricos y módulos de Entrada/Salida

> **Siglas de esta sección**
> - **AGP** (*Accelerated Graphics Port*): puerto acelerado de gráficos (solo tarjeta de video)
> - **CPU** (*Central Processing Unit*): unidad central de proceso
> - **DMI** (*Direct Media Interface*): enlace directo entre concentradores en arquitecturas Intel modernas
> - **EISA** (*Extended Industry Standard Architecture*): extensión de 32 bits compatible con el bus estándar industrial
> - **E/S** (*Input / Output*): entrada y salida
> - **IBM** (*International Business Machines*): fabricante de la computadora personal original
> - **ICH / MCH** (*I/O Controller Hub / Memory Controller Hub*): concentradores de entrada/salida y memoria en chipsets Intel
> - **IOH / PCH** (*Input/Output Hub / Platform Controller Hub*): concentradores de chipsets posteriores cuando el controlador de memoria pasa a la CPU
> - **ISA** (*Industry Standard Architecture*): bus de expansión del computador personal IBM AT
> - **LPC** (*Low Pin Count*): bus de pocos pines para periféricos lentos y memoria de arranque
> - **MCA** (*Micro Channel Architecture*): bus propietario de 32 bits de IBM
> - **MHz** (*Megahertz*): millones de ciclos por segundo (`10^6` Hz)
> - **PC** (*Personal Computer*): computadora personal
> - **PCI** (*Peripheral Component Interconnect*): bus de expansión paralelo inteligente desarrollado por Intel
> - **PCIe** (*PCI Express*): bus de expansión basado en múltiples enlaces serie dúplex completo
> - **SCSI** (*Small Computer System Interface*): bus externo para dispositivos de almacenamiento
> - **SATA** (*Serial ATA*): bus serie para unidades de disco
> - **USB** (*Universal Serial Bus*): bus serie universal para periféricos externos
> - **VLB** (*VESA Local Bus*): bus local de 32 bits del 80486 para video

> **Fuente (apuntes, Clase 16 (2022) y guía previa):** Resumen esquemático de `T08_2026_apunte_cap15_entrada_salida_v4.4.pdf` (págs. PDF 2–14 y 16–20), `T08_2022_clase_16_entrada_y_salida.md` (`p002`–`p019`, `00:05:03–01:36:14`), `2026_guia_p2_04_entrada_salida_e_interrupciones.pdf` (págs. 1–2) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Sec. 7.1–7.2, págs. libro 219–224 / págs. PDF 242–247).

### Estructura del bus del sistema y sus tres sub-buses

Un **bus** es un canal de comunicación compartido que vincula CPU, memoria y subsistema de E/S. Toda especificación de un bus nuevo exige definir tres planos: **mecánico** (conectores, dimensiones y espaciado de pines), **eléctrico** (niveles de voltaje, cantidad de líneas, frecuencias y tiempos) y de **protocolo** (reglas de uso y arbitraje).

```text
+-----------------------------------------------------------------------------+
|                        BUS PRINCIPAL DEL SISTEMA                            |
+----------------------+-----------------------+------------------------------+
|  Bus de direcciones  |     Bus de datos      |       Bus de control         |
|  ------------------  |  -------------------  |  --------------------------  |
|  Unidireccional del  |  Bidireccional según  |  Lectura/escritura (MEM/IO), |
|  maestro hacia el    |  lectura o escritura. |  reloj, Reset, Bus_Request,  |
|  destino elegido     |  Transporta datos e   |  Bus_Grant, Transfer_ACK,    |
|  (memoria o E/S).    |  identificadores.     |  Interrupt_Request, INTA.    |
+----------------------+-----------------------+------------------------------+
```

### Clasificación de buses según protocolo, arbitraje y frontera

| Criterio | Categorías | Funcionamiento y detalle del curso |
|---|---|---|
| **Protocolo** | **Simple** (maestro-esclavo) | Un único maestro (CPU) inicia y controla todas las transferencias; los esclavos esperan ser consultados o avisan por interrupción. |
| **Protocolo** | **Inteligente** (*bus mastering*) | Cualquier subsistema habilitado puede convertirse en maestro del bus; exige arbitraje para evitar colisiones. |
| **Arbitraje** | **Centralizado** (jerárquico) | Un árbitro central recibe pedidos de bus y otorga permiso (`Bus_Request` / `Bus_Grant`). Si es juez y parte, tiende a priorizarse. |
| **Arbitraje** | **Distribuido** (equitativo o por ranura) | Los contendientes resuelven sin árbitro central: por ID de ranura (gana el menor) o por ronda equitativa (solo compiten quienes perdieron). |
| **Frontera** | **Interno** frente a **Externo** | Frontera relativa a la tecnología: hoy interno reside en la placa madre (bus de memoria) y externo sale por cable largo (`USB`, `SCSI`). |

> **Nota sobre equidad en el macro-tiempo (`Clase 16 (2022)`, `p008`, `00:35:25–00:40:29`):** en el arbitraje por ranura con regla equitativa, si compiten A, C y F, gana A; al liberar el bus, solo vuelven a competir los perdedores (C y F) antes de admitir un nuevo pedido de A o B. Así desaparece la jerarquía fija en el macro-tiempo.

### Evolución de los buses de expansión en PC y ventaja del transporte serie

| Bus | Tipo y ancho | Reloj / tasa | Qué pasó en la industria (`Clase 16 (2022)`, `p009`–`p015`) |
|---|---|---|---|
| **Apple II** | Ranuras abiertas | — | Wozniak publicó especificaciones mecánicas, eléctricas y de protocolo; nació la industria de tarjetas de terceros. |
| **ISA** | Simple, paralelo, 16 bits | `8 MHz` (`16 MB/s`) | Amplificación eléctrica del bus del 8086/80286; no necesita puente hacia la CPU. |
| **MCA** | Inteligente, paralelo, 32 bits | `10–32 MHz` (`20–40 MB/s`) | IBM lo hizo cerrado y cobraba regalías por tarjeta; la industria lo rechazó y fracasó comercialmente. |
| **EISA** | Inteligente / ISA, 32 bits | `8 MHz` (`32 MB/s`) | Conector doble nivel de los fabricantes de clones: aceptaba tarjetas `ISA` existentes y venció a `MCA`. |
| **VLB** | Bus local 80486, 32 bits | `33 MHz` | Impulsado para video rápido antes de `PCI`; amplificaba el bus del 80486. |
| **PCI** | Inteligente, paralelo, 32/64 bits | `33,3–66,7 MHz` (`133–266 MB/s`) | Impuesto por Intel; desplazó a `MCA`/`EISA` y requirió puente (*bridge*) hacia el bus interno. |
| **AGP** | Dedicado a video, 32 bits | `66 MHz` (`1x` a `8x`: `2,1 GB/s`) | Resolvió el cuello de botella de gráficos 3D en `PCI 1.0`. |
| **PCIe** | Enlaces serie dúplex completo | `x1` a `x16` (`PCIe 3.0 x16 ≈ 16 GB/s` por sentido) | Incompatible físicamente con `PCI`; estándar universal actual en placas madre. |

> **Corrección verificada (`2026_guia_p2_04`, pág. 2; `Clase 16 (2022)`, `p013`–`p014`, `01:00:37–01:10:41`):** La transcripción automática de `Clase 16 (2022)` dice erróneamente *"PCI pasa de un bus paralelo a un bus serie"*. El bus **PCI** es **paralelo** (32/64 bits multiplexados); el que cambia a enlaces **serie** es **PCI Express (`PCIe`)**. En un bus paralelo de alta frecuencia, como las señales viajan en cobre a ~60 % de la velocidad de la luz, pequeñas diferencias físicas entre pistas desfasan los bits (*skew*) y mezclan palabras consecutivas; enviar bits en serie por enlaces diferenciales permite subir drásticamente la frecuencia y sumar canales en paralelo de forma asíncrona (`x1`, `x4`, `x8`, `x16`).

### Controlador, interfaz, adaptador y puente (*bridge*)

Los periféricos se dividen funcionalmente en **transductores** (teclado, ratón, monitor, impresora, sensores y actuadores), **almacenamiento masivo** (discos magnéticos, ópticos, estado sólido) y **comunicación** (módems, placas de red). La electrónica que aporta inteligencia al periférico recibe distintos nombres según su ubicación respecto al bus del sistema:

```mermaid
flowchart LR
    CPU["CPU"] <-->|"Bus interno"| MEM["Memoria Principal"]
    CPU <-->|"Bus interno"| BR["Puente / Bridge (adapta bus interno a bus inteligente)"]
    BR <-->|"Bus de expansion (PCI / PCIe)"| ADP["Adaptador de bus (ej. SATA o SCSI)"]
    BR <-->|"Bus de expansion"| INTF["Interfaz sin inteligencia propia"]
    ADP <-->|"Bus externo"| P1["Controlador + Periferico (ej. disco o arreglo RAID)"]
    INTF <-->|"Enlace punto a punto"| P2["Controlador completo en perif. (ej. impresora laser)"]
```

> **Fuente (apunte cap. 15 y Clase 16 (2022)):** Diagrama de síntesis sobre `T08_2026_apunte_cap15_entrada_salida_v4.4.pdf` (págs. PDF 11–14) y `T08_2022_clase_16_entrada_y_salida.md` (`p017`–`p019`, `01:20:54–01:36:14`).

| Componente | Función específica | Ejemplo típico en el curso |
|---|---|---|
| **Controlador de E/S** | Concentra la inteligencia que gobierna motores, cabezales, protocolos y buffers del periférico. | Controlador de video en placa base o microcontrolador dentro de una impresora láser. |
| **Interfaz** | Conecta un único dispositivo sin agregar inteligencia ni arbitraje de bus. | Puerto paralelo hacia impresora con inteligencia propia. |
| **Adaptador** | Adapta señales y protocolo entre el bus interno/expansión y un bus externo compartido. | Adaptador `SCSI` o `SATA` (si gestiona arreglos de discos asume funciones de controlador). |
| **Puente** (*bridge*) | Conecta el bus nativo de la CPU con un bus de expansión inteligente. | En PCs modernos: `Northbridge`/`MCH` (memoria y gráficos) + `Southbridge`/`ICH` (E/S), luego integrados en CPU + `PCH`/`IOH`. |

---

## 2. Espacios de direccionamiento, registros de E/S y manejo de bits

> **Siglas de esta sección**
> - **AND / OR / NOT**: operaciones lógicas bit a bit (`&`, `|`, `~` en C)
> - **CPU** (*Central Processing Unit*): unidad central de proceso
> - **E/S** (*Input / Output*): entrada y salida
> - **IN / OUT**: instrucciones de lectura y escritura de puertos de E/S en espacio aislado
> - **IOR# / IOW#**: señales activas en bajo de lectura y escritura de E/S en el bus de control
> - **MEMR# / MEMW#**: señales activas en bajo de lectura y escritura de memoria
> - **MOV**: instrucción de transferencia de datos en memoria o registros
> - **RISC** (*Reduced Instruction Set Computer*): arquitectura de conjunto reducido de instrucciones
> - **SPARC** (*Scalable Processor Architecture*): arquitectura RISC utilizada como referencia contrastiva en el curso

> **Fuente (apuntes, Clase 16 (2022), Práctico 9 (2026) y Parcial 2025):** Basado en `T08_2026_apunte_cap15_entrada_salida_v4.4.pdf` (págs. PDF 15–16), `T08_2017_apunte_8086_clase3_interrupciones_y_dma.pdf` (págs. PDF 8–9), `T08_2022_clase_16_entrada_y_salida.md` (`p020`–`p022`, `01:36:14–01:48:57`), `T08_2026_practico_09_es_interrupciones.pdf` (Pregunta teórica a, pág. 1), `2025_parcial_2_solucion.pdf` (Pregunta 3a, pág. 4) y `2026_guia_p2_04_entrada_salida_e_interrupciones.pdf` (pág. 2).

### E/S aislada frente a E/S mapeada en memoria

| Aspecto | E/S en espacio propio (aislada) | E/S mapeada a memoria (espacio compartido) |
|---|---|---|
| **Instrucciones de CPU** | Instrucciones dedicadas `IN` y `OUT` (`in(dir)` y `out(dir, val)` en C del curso). | Instrucciones comunes de memoria (`MOV`, carga/almacenamiento). |
| **Bus de control** | Activa señales propias de E/S (`IOR#` / `IOW#`, o `M/IO# = 0`). | Activa las mismas señales de memoria (`MEMR#` / `MEMW#`). |
| **Bus de direcciones** | Transporta la dirección de puerto (en 8086: `64K` puertos de `0000h` a `FFFFh`). | Transporta una dirección física del mapa único compartido con RAM/ROM. |
| **Ventajas** | No consume direcciones de RAM; sintaxis clara en ensamblador; decodificación simple. | Repertorio completo de instrucciones sobre puertos; no requiere pines ni instrucciones extra. |
| **Desventajas** | Repertorio limitado (`IN`/`OUT` solo con acumulador en 8086); no sirve bien para grandes memorias de video. | Reduce el espacio de direcciones disponible para memoria principal. |
| **Arquitecturas típicas** | Familia Intel x86 (aunque el framebuffer de video suele mapearse a memoria). | Procesadores `RISC` como `SPARC` (y también el Ej. 4 del Práctico 10 (2026) en C con puntero absoluto). |

### Registros típicos de un controlador de E/S y sus comportamientos

Aunque se accedan por dirección, **los registros de E/S no se comportan como celdas de RAM**. Dos registros físicamente distintos (uno de solo lectura y otro de solo escritura) pueden compartir exactamente la misma dirección de E/S: escribir en esa dirección y luego leerla **no** devuelve el valor escrito.

| Categoría de registro | Acceso típico | Función e información típica |
|---|---|---|
| **Datos de entrada** | Solo lectura | Contiene el dato recibido desde el periférico o línea de comunicación (ej. carácter ASCII). |
| **Datos de salida** | Solo escritura | Recibe el dato enviado por la CPU hacia el periférico para transmitir, imprimir o mostrar. |
| **Estado** | Solo lectura | Banderas del hardware: *dato disponible*, *libre para transmitir*, *pedido de interrupción pendiente*, errores, sin papel. |
| **Control** | Solo escritura | Configuración de modo, velocidad, arranque de motor, reinicio y habilitación selectiva de interrupciones. |

### Manipulación de bits con máscaras (convención: bit 0 = menos significativo)

El docente remarcó en `Clase 16 (2022)` (`p022`, `01:46:22–01:48:57`) y `Clase 18 (2022)` (`p020`, `01:35:58–01:41:00`) que todos los ejercicios de E/S exigen operar bits individuales sin alterar los demás bits del puerto:

```c
x = in(ESTADO);                   // leer el registro de estado del controlador
if ((x & 0x10) == 0x10) { }       // probar bit 4 == 1: AND con mascara y comparar con 0x10
if ((x & 0x10) != 0) { }          // forma equivalente y segura para probar bit 4 == 1
c = c | 0x80;                     // encender bit 7 sin tocar bits 6..0 (OR con mascara)
c = c & ~0x80;                    // apagar bit 7 sin tocar bits 6..0 (AND con complemento)
pot = (x & 0x1FC) >> 2;           // extraer campo de bits 8..2: enmascarar y alinear a bit 0
```

> **Error clásico de parcial (`Clase 18 (2022)`, `p020`, `01:35:58–01:41:00`):** escribir `if ((x & 0x10) == 1)` para probar un bit distinto del bit `0`. El resultado de `x & 0x10` solo puede valer `0x10` (`16` en decimal) o `0`, por lo que la comparación contra `1` es **siempre falsa**.

### Protocolo asincrónico (*Strobe* frente a *Handshaking*) y abstracción en E/S de sistema

> **Fuente (bibliografía complementaria):** `Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf` (Cap. 11, Sec. 11-3, págs. libro 394–397 / págs. PDF 413–416) y `Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf` (Cap. 10, Secs. 10.1–10.5, págs. libro 926–936 / págs. PDF 913–923).

Cuando una interfaz y un periférico no comparten el mismo reloj, la transferencia asincrónica se coordina mediante dos técnicas clásicas (bibliografía complementaria — Morris Mano, Cap. 11, págs. 394–397):

| Técnica asincrónica | Líneas de control | Limitación o ventaja clave |
|---|---|---|
| ***Strobe* (pulso de validación)** | 1 línea (`Strobe`) activada por el emisor o el receptor | El emisor no tiene confirmación de que el receptor capturó el dato a tiempo; depende de retardos fijos. |
| ***Handshaking* (apretón de manos)** | 2 líneas (`Data valid` y `Data accepted`) | El receptor acusa recibo antes de pasar al siguiente dato; tolera cualquier velocidad del periférico. |

Por encima de este nivel físico, los sistemas operativos modernos ocultan los puertos y registros bajo la interfaz uniforme de **E/S de sistema** (bibliografía complementaria — CS:APP, Cap. 10, págs. 926–936): cada dispositivo abierto se representa mediante un **descriptor de archivo** entero no negativo (`STDIN_FILENO = 0`, `STDOUT_FILENO = 1`, `STDERR_FILENO = 2`), y bibliotecas como `rio` o `stdio` agregan **búferes en espacio de usuario** (ej. `RIO_BUFSIZE = 8192` bytes) para reducir la cantidad de llamadas al sistema (`read`/`write`) y manejar lecturas cortas o interrupciones (`EINTR`).

---

## 3. Técnicas de transferencia de E/S: sondeo, interrupciones y DMA

> **Siglas de esta sección**
> - **CPU** (*Central Processing Unit*): unidad central de proceso
> - **DACK / DREQ** (*DMA Acknowledge / DMA Request*): reconocimiento y solicitud de DMA entre periférico y controlador DMA
> - **DMA** (*Direct Memory Access*): acceso directo a memoria
> - **E/S** (*Input / Output*): entrada y salida
> - **HLDA / HOLD (HRQ)** (*Hold Acknowledge / Hold Request*): concesión y solicitud de control del bus entre CPU y controlador DMA
> - **ISR** (*Interrupt Service Routine*): rutina de servicio a la interrupción
> - **MIPS** (*Millions of Instructions Per Second*): millones de instrucciones por segundo (`10^6` instr/s)
> - **ms / ns** (*milisegundo / nanosegundo*): `10^-3` s y `10^-9` s

> **Fuente (apuntes, Clase 17 (2022), apunte 8086 de 2017 y Stallings):** Integrado de `T08_2026_apunte_cap16_interrupciones_v4.6.pdf` (págs. PDF 2–4), `T08_2022_clase_17_interrupciones_1.md` (`p002`–`p005`, `00:05:01–00:25:13`), `T08_2017_apunte_8086_clase3_interrupciones_y_dma.pdf` (págs. PDF 31–35), `2025_parcial_2_solucion.pdf` (Pregunta 3b, pág. 4) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Sec. 7.3–7.5, págs. libro 224–242 / págs. PDF 247–265).

### Flujo comparativo de las tres técnicas de E/S

```mermaid
flowchart TD
    subgraph P["1. E/S Programada (Polling)"]
        P1["CPU envia orden a E/S"] --> P2["CPU lee Estado en bucle"]
        P2 -->|"No listo"| P2
        P2 -->|"Listo"| P3["CPU mueve palabra y sigue"]
    end
    subgraph I["2. E/S por Interrupciones"]
        I1["CPU envia orden y hace otra tarea"] --> I2["Controlador avisa por IRQ al terminar"]
        I2 --> I3["CPU salva contexto, ejecuta ISR y mueve palabra"]
    end
    subgraph D["3. Acceso Directo a Memoria (DMA)"]
        D1["CPU programa DMA (dir E/S, dir RAM, cant, sentido)"] --> D2["CPU hace otra tarea"]
        D2 --> D3["DMA roba ciclos de bus y mueve el bloque completo"]
        D3 --> D4["DMA interrumpe a la CPU solo al finalizar"]
    end
```

> **Fuente:** Esquema comparativo basado en `T08_2017_apunte_8086_clase3_interrupciones_y_dma.pdf` (págs. PDF 31–32), `2026_guia_p2_04_entrada_salida_e_interrupciones.pdf` (pág. 3) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Fig. 7.4 y Sec. 7.5, págs. libro 225 y 236–240).

| Criterio | E/S programada (sondeo / *polling*) | E/S por interrupciones | Acceso Directo a Memoria (`DMA`) |
|---|---|---|---|
| **Quién espera al periférico** | La CPU espera en espera activa consultando el registro de estado. | Nadie espera en bucle: el controlador avisa cuando tiene evento/dato. | El controlador `DMA` coordina con el periférico mediante `DREQ`/`DACK`. |
| **Quién mueve cada dato** | La CPU ejecuta `IN`/`OUT` + `MOV` por cada byte o palabra. | La CPU mueve cada byte/palabra dentro de la `ISR`. | El controlador `DMA` mueve datos directo entre periférico y RAM sin pasar por registros de CPU. |
| **Sobrecarga de CPU** | Altísima: desperdicia casi todo el tiempo útil en dispositivos lentos. | Baja para eventos esporádicos; alta si transfieren ráfagas rápidas (salva/restaura contexto por cada palabra). | Mínima: solo al inicio (programar `DMA`) y al final (1 interrupción por bloque), más leve freno por robo de ciclo. |
| **Hardware adicional** | Ninguno especial. | Líneas de pedido, lógica de detección o controlador de interrupciones. | Controlador `DMA` con capacidad de *bus mastering* (`HOLD`/`HLDA`). |
| **Caso de uso ideal** | Sistemas muy simples, sin interrupciones, o tiempos de respuesta ultra deterministas sin concurrencia. | Teclados, sensores, temporizadores, líneas serie de baja/media tasa. | Transferencias de bloques grandes y rápidos: discos, tarjetas de red, audio/video. |

### Por qué existen las interrupciones: cálculo de la Clase 17 (2022)

```text
Motivacion 1 — Diferencia de velocidades humano vs CPU (Clase 17 (2022), 00:05:01–00:20:11):
  Velocidad de un buen dactilografo = 60 palabras/min = 1 palabra/s
  Promedio en espanol               ~ 5 letras/palabra => 5 teclas/s
  Tiempo entre teclas               = 1 s / 5 = 0,2 s = 200 ms  (~tiempo de reaccion humano)
  CPU chica de 1 MIPS en 200 ms     = 1 000 000 instr/s * 0,2 s = 200 000 instrucciones
  Costo real de procesar la tecla   ~ 1 000 instrucciones (aun con codigo malo <= 10 000)
  Instrucciones perdidas en polling = 200 000 - 1 000 = 199 000 instrucciones (99,5 %)

Motivacion 2 — Sincronizacion con almacenamiento mecanico (Cap. 16, pag. PDF 3):
  Tiempo de acceso de disco magnetico ~ 10 ms  (10 000 000 ns)
  Tiempo de acceso de RAM electronica ~ 10 ns a 100 ns  (5 ordenes de magnitud mas rapido)
  En 10 ms una CPU de 1 MIPS ejecuta  = 10 000 instrucciones (hoy decenas de millones)
```

Además, en un sistema multiusuario con 20 terminales atendidas por sondeo (*round-robin* fijo por software), cada vez que se agrega una terminal hay que modificar y recompilar el programa de sondeo, problema que desaparece al delegar el aviso por interrupción al sistema operativo (`T08_2026_apunte_cap16_interrupciones_v4.6.pdf`, pág. PDF 3).

### Acceso Directo a Memoria (`DMA`): arquitectura, robo de ciclo y modos

En un sistema basado en procesador 8086 con controlador DMA clásico como el **Intel 8237** (`T08_2017_apunte_8086_clase3_interrupciones_y_dma.pdf` págs. PDF 32–35; `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` págs. libro 237–242 / págs. PDF 260–265), la CPU actúa únicamente al comienzo y al final de la transferencia:

1. **Programación inicial por la CPU:** escribe en los registros del módulo DMA la dirección del dispositivo de E/S (o canal), la dirección inicial en memoria, la cantidad de palabras/bytes a transferir (contador) y el sentido de transferencia (lectura o escritura).
2. **Protocolo de transferencia (*fly-by*):** en un controlador tipo *fly-by* (como el 8237), los datos viajan directo entre el puerto de E/S y la memoria principal en un único ciclo de bus (por ejemplo activando simultáneamente `MEMR#` e `IOW#`, o `IOR#` y `MEMW#`), sin almacenarse dentro del chip DMA.
3. **Robo de ciclo (*cycle stealing*) frente a interrupción:**

```text
Ciclo de instruccion (Stallings Fig. 7.12, pag. PDF 261):
  [ Fetch instr. ] -> [ Decodif. ] -> [ Fetch op. ] -> [ Ejecutar ] -> [ Guardar res. ]
                   ^               ^                ^               ^                  ^
                   |               |                |               |                  |
    DMA pausa a la CPU tras CUALQUIER ciclo de bus                         Interrupcion:
    ("robo de ciclo": sin cambio de contexto ni pila)                      solo al final
```

```mermaid
sequenceDiagram
    participant PER as "Periferico (ej. Disco)"
    participant DMA as "Controlador DMA (8237)"
    participant CPU as "CPU (8086)"
    participant MEM as "Memoria Principal"
    CPU->>DMA: "1. Programa dir_ES, dir_MEM, contador, sentido"
    Note over CPU: "CPU continua ejecutando otras instrucciones"
    PER->>DMA: "2. DREQ = 1 (solicita transferencia)"
    DMA->>CPU: "3. HRQ / HOLD = 1 (pide control de los buses)"
    CPU->>DMA: "4. Termina ciclo de bus actual y responde HLDA = 1"
    DMA->>PER: "5. DACK = 1 (confirma atencion al periferico)"
    DMA->>MEM: "6. Pone dir_MEM en bus de dir. y activa IOR#/MEMW# o MEMR#/IOW#"
    Note over DMA,MEM: "7. Decrementa contador e incrementa direccion hasta llegar a 0"
    DMA->>CPU: "8. Baja HOLD = 0 (devuelve bus) e interrumpe (IRQ)"
```

> **Fuente (apunte 8086 de 2017 y Stallings):** Basado en `T08_2017_apunte_8086_clase3_interrupciones_y_dma.pdf` (págs. PDF 32–35) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Sec. 7.5, Figs. 7.12–7.14, págs. libro 237–242 / págs. PDF 260–265).

| Modo de transferencia DMA | Cómo opera sobre el bus | Ventaja / Desventaja |
|---|---|---|
| **Por robo de ciclo** (*single / cycle stealing*) | Transfiere una palabra/byte por vez solicitando `HOLD`/`HLDA` y devuelve el bus a la CPU inmediatamente. | Minimiza la latencia de la CPU, aunque introduce mayor sobrecarga de arbitraje por palabra. |
| **Por ráfaga / bloque** (*burst / block*) | Toma el bus una sola vez y transfiere todo el bloque seguido antes de liberar `HOLD`. | Máximo rendimiento para discos rápidos; bloquea a la CPU durante toda la ráfaga. |
| **Por demanda** (*demand*) | Transfiere continuamente mientras el periférico mantenga activo `DREQ`, pausando si el periférico no está listo. | Se adapta a la cadencia física real del dispositivo sin desperdiciar ciclos. |
| **Transparente** (oculto) | El DMA solo usa el bus en ciclos internos donde la CPU no accede a memoria (ej. decodificación o ALU pura). | Cero penalización a la CPU, pero la tasa máxima de E/S depende de los huecos de bus disponibles. |

> **Arquitectura interna del controlador DMA (bibliografía complementaria — Morris Mano, Cap. 11, Sec. 11-6, págs. libro 417–421 / págs. PDF 436–440):** un controlador DMA típico contiene tres registros internos accesibles por la CPU cuando `BG = 0` (mediante las líneas `DS` —*DMA Select*— y `RS` —*Register Select*—):
> 1. **Registro de dirección (`AR`):** guarda la dirección de memoria actual y se incrementa tras cada palabra transferida.
> 2. **Registro contador de palabras (`WC`):** guarda cuántas palabras restan transferir; se decrementa tras cada palabra y se verifica si llegó a cero.
> 3. **Registro de control (`CR`):** especifica el modo y sentido de transferencia (lectura o escritura) y el arranque.
>
> Al activarse la concesión del bus (`BG = 1`, equivalente a `HLDA = 1`), la CPU coloca sus buses de direcciones, datos y control en **alta impedancia** (desconectados eléctricamente) para que el DMA maneje directamente el bus hacia la memoria sin colisiones.

---

## 4. Mecanismo de interrupciones: definición, detección y atención

> **Siglas de esta sección**
> - **CLI / STI** (*Clear / Set Interrupt Flag*): instrucciones 8086 que ponen `IF = 0` / `IF = 1` (en C: `disable()` / `enable()`)
> - **CLR** (*Clear*): entrada de borrado asíncrono/síncrono de un biestable
> - **CPU** (*Central Processing Unit*): unidad central de proceso
> - **CS / IP** (*Code Segment / Instruction Pointer*): segmento de código y puntero de próxima instrucción
> - **FF** (*Flip-Flop*): biestable de 1 bit
> - **FLAGS**: registro de banderas de estado y control de la CPU
> - **IF** (*Interrupt Flag*): bandera de habilitación global de interrupciones enmascarables
> - **INT** (*Interrupt Input*): entrada física de pedido de interrupción en la CPU
> - **IRQ** (*Interrupt ReQuest*): línea física de solicitud de un controlador de E/S
> - **ISR** (*Interrupt Service Routine*): rutina de atención a la interrupción
> - **MASK_INT**: bit en el registro `CONTROL` del controlador que habilita o inhibe su salida `IRQ`
> - **MUX** (*Multiplexer*): multiplexor combinacional
> - **NMI** (*Non Maskable Interrupt*): entrada de interrupción crítica no enmascarable
> - **RISC / SPARC** (*Reduced Instruction Set Computer / Scalable Processor Architecture*): arquitecturas que suelen salvar retorno en registro

> **Fuente (apuntes, Clase 17 (2022) y Clase 18 (2022)):** Basado en `T08_2026_apunte_cap16_interrupciones_v4.6.pdf` (págs. PDF 4–7 y 11–12), `T08_2022_clase_17_interrupciones_1.md` (`p007`–`p020`, `00:30:16–01:40:49`), `T08_2022_clase_18_interrupciones_2.md` (`p003`–`p005`, `00:10:03–00:25:09`) y `2026_guia_p2_04_entrada_salida_e_interrupciones.pdf` (págs. 3–6).

### Definición formal y analogía de CPU Rodríguez

> **Definición oficial (`T08_2026_apunte_cap16_interrupciones_v4.6.pdf`, pág. PDF 4):** *"Una interrupción consiste en un mecanismo que provoca la alteración del orden lógico de ejecución de instrucciones como respuesta a un evento externo, generado por el hardware de entrada/salida en forma asincrónica al programa que está siendo ejecutado y fuera de su control."*
> Alternativamente: *"mecanismo que le permite al hardware la invocación de una rutina fuera del control del programa que está siendo ejecutado."*

| Componente de la definición | Significado técnico | Equivalente en la fábula de CPU Rodríguez (`Clase 17 (2022)`, `p007`–`p012`) |
|---|---|---|
| **Alteración del orden lógico** | La siguiente instrucción no es la del flujo del programa (incluyendo sus saltos), sino el inicio de la `ISR`. | Deja de leer el libro y va a atender el teléfono o la puerta. |
| **Evento externo (hardware)** | No lo dispara una instrucción `CALL` o `JMP`, sino un controlador de E/S. | Suena el teléfono fijo o el timbre de la casa. |
| **Asincrónica** | Puede ocurrir en cualquier momento respecto a las instrucciones del programa. | Puede sonar en cualquier párrafo de la lectura. |
| **Fuera de control** | El programa no sabe que fue interrumpido ni elige el instante exacto. | Termina la frase actual, marca dónde iba, atiende y luego vuelve al marcador. |

### Pedido por nivel frente a detección por nivel o por flanco

En las computadoras reales, **el controlador de E/S siempre pide por nivel**: activa su salida `IRQ`/`INT` en `1` (generalmente copia de un bit de su registro `ESTADO`) y la mantiene en `1` hasta que la `ISR` realice la acción que el controlador considera *"atendido"* (leer `ESTADO`, leer `DATOS` o escribir un registro especial, según hoja de datos). Lo que cambia en la entrada `INT` de la CPU es cómo se **detecta** el pedido:

```text
Circuito equivalente en la entrada INT de la CPU (Notas Cap. 16, pag. PDF 6; Guia p.4):

                    +-------+
     "1" ---------->| D   Q |------------------------+
                    |       |                        |   +-----+
    INT (externa) --+-> clk |                        +-->|  1  |
          |         |   CLR | <-- Borro_Pedido_Int       | MUX |---> INT_Interno (a la UC)
          |         +-------+                        +-->|  0  |
          +------------------------------------------+   +-----+
                                                            ^
                                                modo (0 = nivel, 1 = flanco)
```

| Modo de detección | Condición de disparo | Efecto si la `ISR` no satisface al controlador |
|---|---|---|
| **Por nivel** (`modo = 0`) | `INT_Interno = INT`. Hay pedido mientras la entrada valga `1`. | Al ejecutar `IRET`, `INT` sigue en `1` y la `ISR` se vuelve a invocar en bucle infinito. |
| **Por flanco** (`modo = 1`) | El biestable memoriza una transición `0 -> 1` hasta que la CPU la atiende (`Borro_Pedido_Int`). | Si la rutina sale sin bajar `IRQ`, no hay nuevo flanco y ese controlador queda bloqueado en `1`. |

### Los 6 pasos generales de atención a una interrupción

```mermaid
flowchart TD
    S1["1. Fin de instruccion actual (verifica INT_Interno AND IF al cerrar el ciclo)"] --> S2["2. Salva proxima direccion ejecutable (en pila o en registro en RISC)"]
    S2 --> S3["3. Identifica el controlador (por hardware o por entrada)"]
    S3 --> S4["4. Obtiene direccion de la ISR (vector de direcciones o instrucciones)"]
    S4 --> S5["5. Enmascara interrupciones (pone IF = 0 para proteger el salvado de contexto)"]
    S5 --> S6["6. Salta a la primera instruccion de la ISR"]
```

> **Fuente:** `T08_2026_apunte_cap16_interrupciones_v4.6.pdf` (págs. PDF 6–7) y `T08_2022_clase_17_interrupciones_1.md` (`p017`–`p020`, `01:20:45–01:40:49`).

- **¿Por qué el hardware debe salvar el puntero de instrucción?** Porque la `ISR` no tiene forma de saber desde qué dirección del programa interrumpido fue llamada; si la última instrucción fue un salto tomado, el puntero salvo es la dirección de destino. Todos los demás registros (incluso `FLAGS`, aunque Intel lo salve por comodidad) podrían salvarse por software.
- **¿Por qué la CPU enmascara al entrar y arranca enmascarada al encender?** Para dar tiempo a que la `ISR` salve el contexto del programa interrumpido sin que otra interrupción lo sobrescriba. Si el sistema requiere anidamiento, la `ISR` debe salvar contexto primero (y cuidar la pila) y recién después ejecutar `STI` / `enable()`. Por el mismo motivo, toda CPU enciende con `IF = 0` hasta que el software instale los manejadores y habilite.

### Habilitación: enmascaramiento global, `NMI` y deshabilitación selectiva

| Mecanismo | Dónde actúa | Fórmula efectiva y detalle (`Clase 18 (2022)`, `p003`–`p005`) |
|---|---|---|
| **Enmascaramiento global** | En la CPU (todas las `IRQ` a la vez) | `pedido_efectivo = INT_Interno AND IF`. Se controla con `CLI`/`STI` (`disable()`/`enable()`). |
| **Interrupción `NMI`** | Entrada especial de la CPU | Ignora `IF`: siempre se atiende. Pensada para fallos de energía o paridad; el PC no la usa. |
| **Deshabilitación selectiva** | En un controlador individual | `salida_IRQ = bit_INT_ESTADO AND bit_MASK_INT_CONTROL`. El bit de `ESTADO` sigue marcando el evento, pero no levanta la línea física. |

### Taxonomía de excepciones en sistemas modernos (síncronas frente a asíncronas)

> **Fuente (bibliografía complementaria):** `Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf` (Cap. 8, Sec. 8.1, págs. libro 759–765 / págs. PDF 749–755).

Para ubicar las interrupciones de E/S dentro del panorama completo de control de flujo excepcional (*Exceptional Control Flow*, **ECF**) en x86-64 (bibliografía complementaria — CS:APP, Cap. 8.1, págs. 762–765):

| Clase de excepción | Sincronía | Causa típica | Comportamiento al retornar | Ejemplos en x86-64 (núm. de vector) |
|---|---|---|---|---|
| **Interrupción** (*Interrupt*) | Asíncrona | Pin de interrupción activado por dispositivo de E/S o temporizador | Siempre retorna a la **siguiente instrucción** ($I_{\text{next}}$) | Vectores `32–255` definidos por el SO |
| **Trampa** (*Trap*) | Síncrona (intencional) | Ejecución deliberada de `syscall` o `INT n` para pedir servicios al núcleo | Retorna a la **siguiente instrucción** ($I_{\text{next}}$) | Llamadas al sistema (`32–255`), depuración |
| **Fallo** (*Fault*) | Síncrona (potencialmente reparable) | Condición de error que el manejador puede corregir | **Re-ejecuta** la instrucción actual ($I_{\text{curr}}$) o aborta | `0` (división por cero), `13` (protección general), `14` (fallo de página) |
| **Aborto** (*Abort*) | Síncrona (fatal) | Error irrecuperable de hardware (ej. paridad de memoria) | No retorna; pasa a rutina de terminación | `18` (*Machine check*) |

---

## 5. Identificación del controlador y manejo de prioridades

> **Siglas de esta sección**
> - **CPU** (*Central Processing Unit*): unidad central de proceso
> - **E/S** (*Input / Output*): entrada y salida
> - **id**: identificador de 8 bits colocado en el bus de datos por el controlador o el PIC
> - **INT / INTA** (*Interrupt / Interrupt Acknowledge*): pedido de interrupción y señal de reconocimiento
> - **IRQ** (*Interrupt ReQuest*): entrada individual de pedido de interrupción en el controlador 8259
> - **ISR** (*In-Service Register* o *Interrupt Service Routine*): registro de interrupción en servicio en el 8259, o rutina de atención según contexto
> - **OR cableado** (*Wired-OR*): unión física de salidas en una misma línea que vale `1` si al menos una vale `1`
> - **PIC** (*Programmable Interrupt Controller*): controlador programable de interrupciones (Intel 8259 / 8259A)
> - **PIL** (*Processor Interrupt Level*): campo de nivel actual de interrupción en el registro de estado de SPARC

> **Fuente (apuntes, Clases 17–18 (2022) y Parciales 2024–2025):** Basado en `T08_2026_apunte_cap16_interrupciones_v4.6.pdf` (págs. PDF 7–14), `T08_2022_clase_17_interrupciones_1.md` (`p021`–`p026`, `01:40:56–02:11:05`), `T08_2022_clase_18_interrupciones_2.md` (`p001`–`p003` y `p006`–`p007`, `00:00:01–00:15:07` y `00:25:10–00:35:22`), `2024_parcial_2_solucion.pdf` (Pregunta 1, pág. 4), `2025_parcial_2_solucion.pdf` (Pregunta 4, pág. 4) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Sec. 7.4, Fig. 7.8, págs. libro 231–234 / págs. PDF 254–257).

### Comparación de las 4 técnicas de identificación

```mermaid
flowchart LR
    subgraph M1["1. Lineas independientes"]
        C1["Cont. 0..N"] -->|"IRQ0..IRQN"| P1["CPU"]
    end
    subgraph M2["2. Daisy-Chain (INT / INTA)"]
        C2A["Cont. 1"] -->|"INTA"| C2B["Cont. 2"]
        C2B -->|"INTA"| C2C["Cont. 3"]
        P2["CPU"] -->|"INTA"| C2A
        C2A & C2B & C2C -->|"INT (OR) + id en datos"| P2
    end
    subgraph M3["3. Controlador PIC 8259 (x86)"]
        D1["Cont. E/S comunes"] -->|"IRQ0..IRQ7"| PIC["PIC 8259"]
        PIC -->|"INT"| P3["CPU 8086"]
        P3 -->|"INTA"| PIC
        PIC -->|"id (8 bits) en datos"| P3
    end
```

> **Fuente:** Esquema basado en `T08_2026_apunte_cap16_interrupciones_v4.6.pdf` (págs. PDF 8–9) y `2026_guia_p2_04_entrada_salida_e_interrupciones.pdf` (pág. 5).

| Técnica | Cómo identifica al controlador | Prioridad y limitaciones |
|---|---|---|
| **1. Líneas independientes** (o codificadas) | La CPU tiene múltiples pines `INT0..INTn`; la línea activa indica quién pide (o un codificador externo comprime `16 -> 4` pines, como en SPARC). | Prioridad fija por número de línea. Consume pines si no se codifica. |
| **2. `INT`/`INTA` encadenado** (*daisy-chain*) | Todas las salidas `INT` van en `OR` cableado a la CPU. Al aceptar, la CPU activa `INTA`, que atraviesa los controladores en cascada; el primero con pedido corta la propagación y pone su `id` de 8 bits en el bus de datos. | Prioridad fija por cercanía física a la CPU (*saltos de `INTA`*). Exige que todo periférico soporte `INTA` y limita a 256 `id` fijos de fábrica. |
| **3. Controlador `PIC 8259`** (usado en x86) | Recibe hasta 8 líneas `IRQ` simples (sin `INTA`), activa `INT` hacia el 8086 y, ante `INTA`, coloca en el bus de datos el `id` programado en sus registros internos. | Prioridad configurable por registro (totalmente anidada, rotativa o máscara especial). Dos 8259 en cascada dan **15 `IRQ` útiles** (uno se conecta en `IRQ2` del maestro); hasta 8 esclavos = 64 `IRQ`. |
| **4. Por software** (*polling* en `ISR`) | Todos comparten una entrada `INT` en `OR` cableado. Una única `ISR` consulta los registros de `ESTADO` hasta hallar el bit de pedido en `1`. | Prioridad determinada por el orden de recorrido en código (lineal = fija; tabla = configurable; *round-robin* = equitativa). |

> **¿Por qué Intel creó el 8259? (`Clase 17 (2022)`, `p023`, `01:51:02–01:56:00`):** Cuando Intel propuso `INT`/`INTA` con el 8080, el líder del mercado era Motorola, cuyos controladores de E/S no implementaban `INTA` ni tenían `id` interno. Además, 256 identificadores fijos eran insuficientes para todos los fabricantes del mundo. El 8259 resolvió ambos problemas recibiendo líneas `IRQ` estándar y entregando hacia el 8086 el protocolo `INT`/`INTA` con identificadores configurables por software.

### El problema del `OR` cableado con detección por flanco y su solución

Cuando varios controladores comparten una misma línea `INT` en `OR` cableado y la CPU (o el 8259) detecta **por flanco**:

```text
Diagrama temporal del bloqueo (Notas Cap. 16 Fig. 25, pag. PDF 10; Clase 17 (2022) p016):

  INT-A   ____/‾‾‾‾‾‾‾‾‾‾‾‾\____________________   (A pide, luego ISR lo atiende y baja)
  INT-B   ___________/‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾   (B pide mientras A aun estaba en 1)
  INT CPU ____/‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾   (OR: nunca hubo 2do flanco ni vuelve a 0!)
              ^             ^
         Flanco visto    A baja, pero INT sigue en 1 por B:
         por la CPU      si la ISR retorna tras atender a A,
                         B jamas es atendido y toda la linea queda bloqueada.
```

- **Con detección por nivel:** basta atender al primer controlador hallado y retornar (`IRET`). Si otro quedó en `1`, la línea `INT` sigue en `1` y la CPU invoca inmediatamente otra vez la `ISR`.
- **Con detección por flanco:** atender uno y retornar (o incluso revisar una sola vez al resto) **no alcanza**, porque un controlador ya revisado pudo volver a pedir mientras se atendía a otro.
- **Solución obligatoria (`Clase 18 (2022)`, `p002`, `00:05:01–00:10:03`):** recorrer los controladores en bucle y, **cada vez que se atiende a uno, reiniciar el conteo de vuelta completa**; solo retornar cuando se haya completado **una vuelta entera sin encontrar ningún pedido**.
- **Justificación formal:** esta regla **no** garantiza que al ejecutar `IRET` nadie esté pidiendo (uno pudo pedir justo después de ser consultado), pero **sí garantiza** que en algún instante de esa última vuelta todos los controladores estuvieron simultáneamente en `0` y, por ende, la línea `INT` bajó a `0`. Si alguien volvió a pedir después, generó un **flanco nuevo `0 -> 1`** que la CPU detectará sin bloquearse.

### Prioridades en pedidos simultáneos e interrupciones anidadas

| Escenario | Qué decide quién se atiende | Implementación por hardware vs software |
|---|---|---|
| **Pedidos simultáneos** (en la misma instrucción o mientras `IF = 0`) | El hardware o el algoritmo elige al de mayor prioridad (o alterna equitativamente). | **Hardware:** número de pin, orden en cadena `INTA`, registros del 8259. **Software:** recorrido lineal, tabla de orden o *round-robin*. |
| **Interrupciones anidadas** (una `ISR` habilitó `IF = 1`) | Solo se acepta una nueva interrupción si su prioridad es **mayor** (o mayor o igual según arquitectura; `Clase 18 (2022)` `p007` cita `>=` y las notas `>=` o `>` estricto) que el nivel actual. | **Intel 8259:** mantiene el nivel activo en su registro `ISR` (*In-Service Register*). **SPARC:** guarda el nivel actual en los bits `PIL` del registro `PS`. |

> **Implementación lógica de prioridad en hardware (bibliografía complementaria — Morris Mano, Cap. 11, Sec. 11-5, págs. libro 409–415 / págs. PDF 428–434):**
> - **En *daisy-chain* serial:** cada dispositivo incluye un biestable de pedido (`RF`) y compuertas de paso entre **Priority In (`PI`)** y **Priority Out (`PO`)**. Si `RF = 0`, el dispositivo deja pasar `PI -> PO` hacia el siguiente; si `RF = 1`, bloquea `PO = 0` y habilita la salida de su dirección vectorial (`VAD`) al recibir `INTA`.
> - **En controlador de prioridad paralelo:** un **Registro de Interrupción** captura los pedidos (`I0..I3`) y se combina bit a bit mediante compuertas `AND` con un **Registro de Máscara**. Las líneas habilitadas entran a un **Codificador de Prioridad** (*Priority Encoder*) que genera el código binario del vector (`x, y`) más una señal global de estado (`IST`); finalmente, `IST AND IEN` dispara el pedido hacia la CPU y `INTACK` libera `VAD` al bus de datos.

---

## 6. Integración con el Intel 8086 y puente con el Laboratorio 1

> **Siglas de esta sección**
> - **BIOS** (*Basic Input/Output System*): sistema básico de entrada/salida en memoria de arranque
> - **CLI / STI** (*Clear / Set Interrupt Flag*): deshabilita (`IF = 0`) / habilita (`IF = 1`) interrupciones
> - **CS / DS / ES / SS**: registros de segmento de código, datos, extra y pila
> - **DB / DW / EQU / PTR**: directivas de byte, palabra, constante y tamaño explícito
> - **DX / AX / AL**: registro de dirección de puerto (`DX`) y acumulador (`AX`/`AL`) en `IN`/`OUT`
> - **FLAGS / TF / IF**: registro de banderas, bandera de traza (*Trap*) y bandera de interrupción
> - **IN / OUT**: instrucciones de acceso a puertos en el espacio de E/S aislado del 8086
> - **INT / IRET**: instrucción de interrupción por software y retorno de interrupción
> - **INT / INTA**: pines de solicitud y reconocimiento de interrupción en el 8086
> - **IP / SP**: puntero de próxima instrucción y puntero al tope de la pila
> - **IRQ / ISR / IVT**: línea de solicitud, rutina de atención y tabla de vectores de interrupción
> - **MOAB**: Manejador y Ordenador de Árboles de Búsqueda (proyecto del Laboratorio 1)
> - **OFFSET / SEG**: operadores de ensamblador para desplazamiento y segmento de una etiqueta
> - **PIC** (*Programmable Interrupt Controller*): controlador programable de interrupciones 8259
> - **RESET**: señal activa en bajo que inicializa el 8086 en `FFFF0h` (`CS = F000h`, `IP = FFF0h`)
> - **SO**: sistema operativo

> **Fuente (apuntes, Clases 17–18 (2022), Diapo Práctico 10 (2026) y Lab 1):** Integrado de `T08_2017_apunte_8086_clase3_interrupciones_y_dma.pdf` (págs. PDF 7–24), `T08_2026_apunte_cap16_interrupciones_v4.6.pdf` (págs. PDF 7 y 14–15), `T08_2022_clase_18_interrupciones_2.md` (`p008`–`p014`, `00:35:22–01:10:38`), `T08_2026_diapo_practico_10_interrupciones_8086.pdf` (págs. PDF 6–17), `2026_guia_p2_04_entrada_salida_e_interrupciones.pdf` (págs. 7–8), `Laboratorio1/Documentacion/CONCEPTOS_DE_8086.md` (líneas 111–115) y `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm` (líneas 16–18, 72–75 y 1090–1099).

### Tabla de vectores de interrupción (`IVT`) y ciclo completo en 8086 + 8259

Al encender o recibir `RESET` (activa en bajo), el 8086 limpia `FLAGS` (dejando `IF = 0`) y comienza a ejecutar en la dirección física `FFFF0h` (`CS = F000h`, `IP = FFF0h`), donde la `ROM BIOS` inicializa el sistema antes de habilitar interrupciones. La Tabla de Vectores de Interrupción (`IVT`) ocupa de forma fija por hardware el **primer kilobyte de memoria** (`00000h` a `003FFh`, segmento `0000h`): **256 entradas de 4 bytes cada una** (`256 × 4 B = 1024 B`), almacenadas en orden *little-endian* con el desplazamiento (`IP`) primero y el segmento (`CS`) después.

```text
Entrada n en la IVT (segmento 0000h fijo):
  4*n     -> IP (byte bajo)     |  Ejemplo id = 15 (Parcial 2025):
  4*n + 1 -> IP (byte alto)     |    4 * 15 = 60 = 003Ch
  4*n + 2 -> CS (byte bajo)     |    ES:[003Ch] = OFFSET rutina  (IP)
  4*n + 3 -> CS (byte alto)     |    ES:[003Eh] = SEG rutina     (CS)

Estado del stack al comenzar la ISR (regla no escrita: dejar >= 6 B libres):
  [SP + 4]  FLAGS   (apilado primero)
  [SP + 2]  CS      (del programa interrumpido)
  [SP + 0]  IP      (dirección de retorno; tope actual)
```

```mermaid
sequenceDiagram
    participant IO as "Controlador de E/S"
    participant PIC as "PIC 8259"
    participant CPU as "Intel 8086"
    participant MEM as "IVT (0000:4*id) y Pila"
    IO->>PIC: "1. Activa su linea IRQ"
    PIC->>CPU: "2. Activa entrada INT hacia la CPU"
    Note over CPU: "3. Termina instruccion actual y verifica IF == 1"
    CPU->>PIC: "4. Envia ciclo INTA"
    PIC->>CPU: "5. Pone id de 8 bits en el bus de datos"
    CPU->>MEM: "6. Apila FLAGS, pone IF=0 y TF=0, apila CS y luego IP"
    MEM->>CPU: "7. Lee IP en 0000:(4*id) y CS en 0000:(4*id+2)"
    Note over CPU: "8. Ejecuta ISR (salva registros con PUSH, restaura con POP)"
    CPU->>MEM: "9. IRET desapila IP, CS y FLAGS (restaura IF anterior)"
```

> **Aclaración oficial sobre orden de pasos (`2026_guia_p2_04`, pág. 7):** las notas escritas del curso listan *"apila `FLAGS`, `CS` e `IP`"* antes de *"activa `INTA`"*, mientras que en el hardware real del 8086 el ciclo `INTA` (lectura del `id`) ocurre primero y luego se apilan los 6 bytes antes de leer el vector. En parciales importa cubrir todos los elementos: chequeo de `IF = 1`, `INTA` con lectura del `id` por bus de datos, apilado de `FLAGS`/`CS`/`IP`, puesta en `0` de `IF` y `TF`, indexación `4 × id` y retorno con `IRET`.

### Instalación segura de una `ISR`, instrucción `INT n` y excepciones

Si se habilitan interrupciones (`STI`) antes de cargar la entrada correspondiente de la `IVT`, la CPU salta a basura en memoria y el sistema colapsa (*"se va a las chapas"*, `Clase 18 (2022)`, `p011`, `00:50:26–00:55:29`). Además, un pedido pendiente recién se reconoce **después de la instrucción siguiente a `STI`**.

```asm
cli                                    ; inhibe interrupciones durante la escritura
xor  ax, ax                            ; AX = 0 (segmento de la IVT es 0000h)
mov  es, ax                            ; ES = 0 (nunca usar XOR ES, ES en 8086)
mov  word ptr es:[ID*4], offset rutina ; escribe desplazamiento (IP) en 4*ID
mov  word ptr es:[ID*4+2], seg rutina  ; escribe segmento (CS) en 4*ID + 2
sti                                    ; habilita interrupciones una vez instalada
```

| Mecanismo | Quién lo dispara | ¿Sincrónico? | Propósito (`Clase 18 (2022)`, `p012`–`p014`) |
|---|---|---|---|
| **Interrupción** | Hardware de E/S externo | **No** (asincrónica) | Atender eventos físicos externos fuera del control del programa. |
| **Excepción** | Ejecución propia (ej. división por cero en entrada `0`, desborde de pila) | **Sí** (sincrónica) | Capturar errores de ejecución; en sistemas no dedicados los toma el `SO`. |
| **Instrucción `INT n`** | Instrucción explícita en el programa | **Sí** (sincrónica) | Llamada tipo `CALL` indexada por `IVT` para invocar servicios del `SO`/`BIOS` sin conocer su dirección física. |

> **Advertencia docente (`Clase 18 (2022)`, `p014`, `01:05:35–01:10:38`):** *"la instrucción `INT` nunca se puede usar para hacer que ocurran eventos de hardware"*. Ejecutar `INT n` salta a la rutina, pero el controlador de E/S no generó el evento ni puso el dato en sus registros.

### Reglas de `IN`/`OUT` en 8086, máquina dedicada frente a no dedicada y `CS:`

En ensamblador 8086:
- El dato leído o a escribir en un puerto **debe** estar en el acumulador: `AL` (8 bits) o `AX` (16 bits).
- Si la dirección de puerto es fija de `0..255` (`00h..FFh`), puede escribirse inmediata (`IN AX, 20`) o en `DX`; si supera `255` o viene parametrizada por constante simbólica de parcial, cargarla en `DX` (`MOV DX, PUERTO` seguido de `IN AX, DX` / `OUT DX, AL`).

| Aspecto de programación | Máquina dedicada | Máquina no dedicada |
|---|---|---|
| **Ejemplos y contexto** | Semáforo, ascensor, lavarropas, microondas, bicicleta eléctrica. | Computadora de propósito general con sistema operativo (`SO`) y múltiples programas. |
| **Preservación de contexto** | Equipos coordinados pueden acordar registros dedicados (fácil en `RISC` con 31 registros iguales; difícil en 8086). | Obligatorio preservar con `PUSH`/`POP` **todo** registro que la `ISR` toque (hardware ya salva `FLAGS`, `CS`, `IP`). |
| **Segmento de datos (`DS`) en 8086** | `DS` pertenece al único programa; las variables globales se acceden normal (`[var]`). | La `ISR` interrumpe a programas ajenos con **otro `DS`**: debe acceder a sus variables usando **`CS:[var]`** (o salvar `DS`, cargar el suyo y restaurar). |
| **Programa principal (`main`)** | Puede ejecutar lógica en `while (1)` o inicializar y quedarse en `while (1);`. | Instala la `ISR`, inicializa variables/puertos, habilita (`STI`) y **termina (`RET`)**. Nunca dejar `while (1)` porque consumiría el 100 % de CPU. |

- **Dónde ubicar la lógica (`Clase 18 (2022)`, `p009`–`p010`, `00:40:25–00:50:26`):**
  1. *Solo en `main` (solo en máquina dedicada):* las `ISR` solo levantan banderas; más fácil de depurar con *breakpoints*.
  2. *Solo en las `ISR` (obligatoria en máquina no dedicada):* ideal cuando cada evento tiene lógica desacoplada (como el multiplexor); en dedicada el `main` queda en `while (1);`.
  3. *Mixta:* parte en `main` y parte en `ISR`; el docente aconseja evitarla en el curso porque facilita errores de sincronización.
- **Sondeo dentro de un sistema con interrupciones (`T08_2026_apunte_cap16_interrupciones_v4.6.pdf`, pág. PDF 15):** si un controlador no puede interrumpir, puede sondearse periódicamente dentro de la `ISR` de un *timer* (reacción acotada al período del *timer*) o en el `main` (reacción inmediata en máquina dedicada).

### Puente directo con el Laboratorio 1 (`obligatorio.asm`, ArquiSim 8086)

En `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm` (`Laboratorio1/Documentacion/CONCEPTOS_DE_8086.md`, líneas 111–115), el programa **MOAB** ilustra en una máquina dedicada sobre el simulador ArquiSim el modelo de **E/S aislada por sondeo síncrono** y la distinción de sus secciones de hardware simulado:

```asm
PUERTO_ENTRADA EQU 20        ; puerto de lectura de comandos y parametros (16 bits)
PUERTO_SALIDA  EQU 21        ; puerto de escritura de resultados del arbol
PUERTO_LOG     EQU 22        ; puerto de bitacora (64, comando, param, codigo)

comienzoWhile:               ; bucle principal de sondeo sobre entrada (lineas 70-75)
    mov  ax, CODIGO_BITACORA ; AX = 64
    out  PUERTO_LOG, ax      ; informa inicio de ciclo en bitacora (puerto 22)
    in   ax, PUERTO_ENTRADA  ; lee palabra de 16 bits desde la cola .ports (puerto 20)
    out  PUERTO_LOG, ax      ; registra el comando leido en puerto 22
```

- **Puertos `20`, `21`, `22` y directiva `.ports` (`obligatorio.asm`, líneas 1090–1093):** al usar direcciones constantes `< 256`, `obligatorio.asm` utiliza el formato corto directo de 1 byte de puerto (`IN AX, 20` / `OUT 21, AX`). En el simulador, `.ports` precarga la cola de entrada del puerto `20` (`20: 1,0,5,1,...`) mientras los puertos `21` y `22` funcionan como registros de solo escritura para resultados y bitácora.
- **Directiva `.interrupts` (`obligatorio.asm`, líneas 1097–1099):** ArquiSim incluye la sección `.interrupts` al final del archivo ensamblador para inyectar eventos asíncronos de hardware sobre la `IVT` del 8086; en **MOAB** permanece vacía porque el protocolo de comandos opera íntegramente por E/S programada síncrona sin interrupciones habilitadas.

---

## 7. Patrones avanzados en C: Multiplexor de Clase 18 (2022) y `PropelLED`

> **Siglas de esta sección**
> - **ASCII** (*American Standard Code for Information Interchange*): codificación de caracteres de 7 bits (`0..127`)
> - **FIFO** (*First In, First Out*): cola circular donde el primero en entrar es el primero en salir
> - **ISR** (*Interrupt Service Routine*): rutina de atención a la interrupción
> - **LARGO**: constante con el tamaño del arreglo circular `buf`
> - **LED** (*Light-Emitting Diode*): diodo emisor de luz
> - **ms / us** (*milisegundo / microsegundo*): `10^-3` s y `10^-6` s
> - **ocioso**: bandera global que vale `1` cuando el canal de salida común está inactivo
> - **pC / pD**: índices de carga (escritura del productor) y descarga (lectura del consumidor)
> - **RPM** (*Revoluciones Por Minuto*): vueltas por minuto del brazo giratorio

> **Fuente (Clase 18 (2022), guía previa y ejercicio `PropelLED`):** Basado en `T08_2022_clase_18_interrupciones_2.md` (`p015`–`p028`, `01:10:41–02:17:29`), `2026_guia_p2_04_entrada_salida_e_interrupciones.pdf` (págs. 9–10), `T08_2025_ejercicio_propelled_letra.pdf` (págs. PDF 1–2) y `T08_2024_ejercicio_propelled_solucion.pdf` (págs. PDF 3–4).

### 7.1 Multiplexor de dos canales (*Clase 18 (2022)* — patrón productor-consumidor sin *deadlock*)

**Especificación:** Máquina dedicada con tres controladores serie de 8 bits:
- Entrada 1 (`ESTADO1`, `DATOS1`) y Entrada 2 (`ESTADO2`, `DATOS2`): bit `4` (`0x10`) = llegó carácter. Comparten línea con detección por nivel e invocan `entrada()`. Leer `DATOS` baja su pedido.
- Salida común (`ESTADOC`, `DATOSC`): bit `6` (`0x40`) = terminó de transmitir y está libre; leer `ESTADOC` baja el pedido. Invoca `salida()`.
- Reenviar todo en orden `FIFO`, marcando los bytes del canal 2 con el bit `7` en `1` (`| 0x80`).

```text
Reglas de cola circular FIFO (dejar 1 casilla vacia para distinguir llena de vacia):
  Vacia  : pC == pD
  Llena  : (pC + 1) % LARGO == pD
  Avance : p = (p + 1) % LARGO
```

```mermaid
stateDiagram-v2
    [*] --> Ocioso: "main: pC=0, pD=0, ocioso=1"
    Ocioso --> Transmitiendo: "entrada() encola y envia 1er byte (ocioso=0)"
    Transmitiendo --> Transmitiendo: "salida() lee ESTADOC, hay datos -> envia otro byte"
    Transmitiendo --> Ocioso: "salida() lee ESTADOC y pC == pD -> ocioso=1"
```

**¿Por qué falla la versión ingenua sin la bandera `ocioso`? (`Clase 18 (2022)`, `p025`–`p027`, `02:01:18–02:16:33`):** `salida()` solo se dispara **después** de terminar de transmitir un byte escrito en `DATOSC`. Si una vez encuentra la cola vacía (`pC == pD`), lee `ESTADOC` (bajando el pedido), no escribe en `DATOSC` y sale: **nunca más volverá a interrumpir**. Los nuevos bytes se acumulan en `buf` hasta llenarlo y jamás salen (bloqueo mutuo o *deadlock*). La solución es recordar `ocioso = 1` en `salida()` y hacer que `entrada()` (el único código que seguro corre cuando hay datos) envíe el primer byte si `ocioso == 1`.

```c
char buf[LARGO];                         // cola circular para absorber rafagas
int  pC = 0, pD = 0;                     // indices de carga y descarga
char ocioso = 1;                         // 1 = canal comun parado sin transmision en curso

void encolar(char c) {                   // rutina auxiliar invocada por entrada()
  if ((pC + 1) % LARGO != pD) {          // hay espacio disponible (1 casilla libre)?
    buf[pC] = c;                         // almacena byte en cola
    pC = (pC + 1) % LARGO;               // avanza indice de carga circularmente
  }                                      // si esta llena, descarta el byte nuevo
}

void interrupt entrada() {               // ISR productora (comparten linea por nivel)
  if ((in(ESTADO1) & 0x10) == 0x10) {    // canal 1 tiene dato? (bit 4)
    encolar(in(DATOS1));                 // lee DATOS1 (baja su pedido) y encola
  }
  if ((in(ESTADO2) & 0x10) == 0x10) {    // revisa tambien canal 2 (pudo pedir junto)
    encolar(in(DATOS2) | 0x80);          // lee DATOS2, enciende bit 7 y encola
  }
  if (ocioso && (pC != pD)) {            // salida estaba dormida y hay dato pendiente?
    out(DATOSC, buf[pD]);                // despierta la salida enviando el primer byte
    pD = (pD + 1) % LARGO;               // avanza indice de descarga
    ocioso = 0;                          // transmision activa: proxima vez ira salida()
  }
}

void interrupt salida() {                // ISR consumidora
  in(ESTADOC);                           // satisface al controlador para bajar su IRQ
  if (pC != pD) {                        // queda al menos un byte en cola?
    out(DATOSC, buf[pD]);                // envia siguiente byte
    pD = (pD + 1) % LARGO;               // avanza descarga
  } else {                               // cola vacia: no se escribe en DATOSC
    ocioso = 1;                          // marca que no habra otra interrupcion de salida
  }
}

void main() {                            // maquina dedicada: logica completa en ISRs
  /* instalar entrada() y salida() en IVT */
  pC = 0; pD = 0; ocioso = 1;            // estado inicial consistente
  enable();                              // obligatorio: CPU arranca con IF = 0
  while (1);                             // dedicada: espera infinita
}
```

> **¿Puede `salida()` interrumpir a `entrada()` a mitad de `encolar()`?** No: en 8086 toda `ISR` inicia con `IF = 0` y ninguna de las dos rutinas llama a `enable()`, por lo que no se anidan (`Clase 18 (2022)`, `p023`, `01:51:08–01:56:07`).

### 7.2 Display giratorio `PropelLED` (*Práctico / Taller 2024–2025 · Solución oficial depurada*)

**Letra (`T08_2025_ejercicio_propelled_letra.pdf`):** Un brazo con 8 LEDs gira a `3.000 RPM` nominales (velocidad variable por motor barato) mostrando los últimos `16` caracteres en matrices de `8x5` (`matriz8x5[ascii][columna]`). Puertos y eventos: `LEDS` (8 bits, escritura), `INTERVALO` (16 bits, escritura en `us`, recargable al vuelo), `CARACTER` (8 bits, lectura ASCII), `giro()` (1 vez por vuelta), `timer()` (al vencer `INTERVALO`) y `teclado()` (al pulsar tecla). Entre caracteres consecutivos va `1` columna apagada, y entre el 16.º y el 1.º van `5` columnas apagadas.

```text
Calculo de cadencia por vuelta (T08_2024_ejercicio_propelled_solucion.pdf, pag. PDF 3):
  15 caracteres con (5 dibujo + 1 apagada) = 15 * 6 = 90 columnas (indices 0..89)
   1 ultimo caracter con (5 dibujo + 5 apagadas)    = 10 columnas (indices 90..99)
  Total columnas por vuelta = 100 columnas (dibujo 90..94, apagado 95..99)

  Velocidad nominal = 3000 RPM = 3000 / 60 = 50 vueltas/s
  Tiempo por vuelta = 1 s / 50 = 20 ms = 20 000 us
  Periodo inicial   = 20 000 us / 100 columnas = 200 us por columna

Ajuste dinamico en giro() ante variacion de velocidad:
  Si al terminar la vuelta columna > 100 -> el motor giro mas lento -> periodo++
  Si al terminar la vuelta columna < 100 -> el motor giro mas rapido -> periodo--
```

> **Corrección de erratas tipográficas de `T08_2024_ejercicio_propelled_solucion.pdf` (pág. PDF 3):** la solución oficial publicada contiene dos errores de tipeo en `timer()`: escribe `if  out(LEDS, ...);` (un `if` sobrante delante del `out`) y omite el punto y coma en `columna ++`. Abajo se presenta la versión corregida y limpia:

```c
char  texto[16];                         // ultimos 16 caracteres a desplegar
short periodo, columna;                  // periodo actual (us) y columna (0..99+)

void interrupt teclado() {               // desplaza ventana de 16 caracteres
  for (short i = 1; i < 16; i++) {       // corre texto[1..15] hacia texto[0..14]
    texto[i - 1] = texto[i];
  }
  texto[15] = in(CARACTER);              // agrega ultimo ASCII leido en ultima pos.
}

void interrupt timer() {                 // dibuja una columna por cada tic del timer
  if ((columna < 95) && (columna % 6 != 5)) { // columnas visibles (car. 0..14 y 90..94)
    out(LEDS, matriz8x5[texto[columna / 6]][columna % 6]); // enciende patron 8x1
  } else {                               // separacion: 1 col entre letras o 5 al final
    out(LEDS, 0);                        // apaga los 8 LEDs
  }
  columna++;                             // avanza contador de columnas de la vuelta
}

void interrupt giro() {                  // sensor de paso por inicio de vuelta
  if (columna > 100) periodo++;          // dibujo mas de 100 cols: alargar periodo
  if (columna < 100) periodo--;          // dibujo menos de 100 cols: acortar periodo
  out(INTERVALO, periodo);               // reprograma y reinicia cuenta del timer
  columna = 0;                           // reinicia posicion angular al comienzo
}

void main() {                            // maquina dedicada: logica en interrupciones
  /* instalar teclado(), timer() y giro() en IVT */
  for (short i = 0; i < 16; i++) {       // limpia pantalla inicial con espacios
    texto[i] = ' ';
  }
  periodo = 200;                         // 20 ms / 100 columnas = 200 us nominales
  columna = 0;                           // arranca en columna 0
  out(INTERVALO, periodo);               // arranca timer antes de habilitar
  enable();                              // habilita interrupciones
  while (1);                             // espera infinita
}
```

> *(Nota de precisión sobre `columna < 95` vs `columna < 96` en `T08_2024_ejercicio_propelled_solucion.pdf` pág. 3: el carácter 15 ocupa las columnas `90, 91, 92, 93, 94` porque `15 * 6 = 90`, y `95 % 6 == 5`, así que `< 95` y `< 96` apagan exactamente la columna `95..99`; escribir `< 95` deja aún más explícito que la última columna visible es la `94`.)*

---

## 8. Práctica integrada: Parciales 2024–2025 (con erratas) y Talleres 9–10

> **Siglas de esta sección**
> - **BCD** (*Binary Coded Decimal*): decimal codificado en binario (4 bits por dígito `0..9`)
> - **DMA** (*Direct Memory Access*): acceso directo a memoria
> - **IVT** (*Interrupt Vector Table*): tabla de vectores de interrupción del 8086
> - **KB** (*Kilobyte*): `1024` bytes
> - **LED** (*Light-Emitting Diode*): diodo emisor de luz
> - **ms / Hz** (*milisegundo / hertz*): `10^-3` s y ciclos por segundo
> - **RPM** (*Revoluciones Por Minuto*): vueltas por minuto

> **Fuente (parciales, talleres y auditoría propia):** Enunciados y soluciones oficiales de `2024_parcial_2_solucion.pdf` (págs. PDF 1–13), `2025_parcial_2_solucion.pdf` (págs. PDF 1–6), `T08_2026_taller_09_manejadores_e_es.pdf` (págs. PDF 1–2), `T08_2026_taller_10_interrupciones_8086.pdf` (pág. PDF 1), `T08_2026_practico_10_es_interrupciones_8086.pdf` (págs. PDF 2–5), `T08_2026_diapo_practico_10_interrupciones_8086.pdf` (págs. PDF 10–17) y `2026_guia_p2_04_entrada_salida_e_interrupciones.pdf` (págs. 11–17).

### 8.1 Preguntas cortas de parciales (2013–2025)

| Origen | Pregunta resumida | Respuesta modelo verificada |
|---|---|---|
| **Segundo Parcial 2025 · Preg. 3** | E/S aislada vs mapeada a memoria; *polling* vs interrupciones. | Aislada usa `IN`/`OUT` y señales `IOR#`/`IOW#` separadas; mapeada usa instrucciones y señales de memoria. El *polling* desperdicia CPU en espera activa; las interrupciones permiten trabajar hasta recibir aviso por `IRQ`. |
| **Segundo Parcial 2025 · Preg. 4** | Cómo identifica el 8086 al controlador + otra técnica. | Con el `PIC 8259`: `IRQ` -> `INT` -> `INTA` -> el 8259 pone `id` en bus de datos -> vector `0000:(4*id)`. Alternativas: líneas independientes, `INT`/`INTA` en *daisy-chain*, o *polling* por software. |
| **Segundo Parcial 2024 · Preg. 1** | Dos métodos por hardware + identificación por software. | Hardware: líneas independientes / `INT`/`INTA` / `PIC`. Software (`OR` cableado): `ISR` recorre registros `ESTADO` (lineal o *round-robin*). Con detección por flanco, debe dar una vuelta completa sin pedidos para garantizar que `INT` bajó a `0`. |
| **Parcial 2018 · Preg. 3** | `id = 16` en dirección física `0xA12C7`. ¿Qué va en `IVT`? | `16 * 4 = 64 = 0x40`. Una partición válida es `A000:12C7` (`A000h*16 + 12C7h = A12C7h`). En `0x40..0x41` va `C7 12` (`IP`) y en `0x42..0x43` va `00 A0` (`CS`). |
| **Parcial 2013 · Preg. 4** | Qué hace `INT n` y estructura de la `IVT`. | Apila `FLAGS`, limpia `IF = 0` y `TF = 0`, apila `CS` e `IP`, y carga `IP`/`CS` desde `4*n`. La `IVT` tiene `256` entradas de `4 B` (`00000h..003FFh`), `IP` primero y `CS` después. |

### 8.2 Segundo Parcial 2024 · Ejercicio 2: Bicicleta eléctrica *(con erratas oficiales)*

**Letra (`2024_parcial_2_solucion.pdf`, pág. 3 · máquina dedicada):**
- `STATUS` (16 bits, lectura): bit `0` = encendida; bit `1` = frenando; bits `8..2` = potencia (`0..99`).
- `CONTROL` (8 bits, escritura): bit `0` = luz de freno; bits `7..1` = potencia (`0..99`).
- `DISPLAY` (8 bits, escritura): `RPM` en `BCD` (`00` a `99`, tope `0x99`).
- `hall()`: cada vuelta de la rueda. `timer()`: a `10 Hz` (cada `100 ms`). Mostrar `RPM` de los últimos `10 s`, titilar luz cada `500 ms` al frenar y `5 s` más tras soltar, todo solo cuando está encendida.

```text
Calculos clave de ventana deslizante y mascaras:
  Ventana de 10 s a 10 Hz    = 10 s / 0,1 s = 100 tics -> arreglo circular rev_hist[100]
  Conversion a RPM           = (vueltas en 10 s) * 6   -> actualizacion en O(1)
  Titileo cada 500 ms        = 500 ms / 100 ms = 5 tics
  Extension tras soltar      = 5 s / 100 ms = 50 tics
  Extraer potencia (bits 8..2)  : (status & 0x01FC) >> 2
  Empaquetar CONTROL (bits 7..0): (potencia << 1) | luz
  Empaquetar BCD en DISPLAY     : ((rpm / 10) << 4) | (rpm % 10)
```

> **Erratas conocidas en `2024_parcial_2_solucion.pdf` (págs. 11–13) que debés evitar:**
> 1. **En C (pág. 11, líneas 366 y 389):** los dos bucles escriben `for (int j = 0; j < 100; i++) rev_hist[j] = 0;` — incrementan `i++` en lugar de `j++`, generando un bucle infinito. Además declara `char total_revs` (en `2026_guia_p2_04` se corrige a `short total_revs` para evitar desborde a > 42 rev/s).
> 2. **En 8086 (pág. 13, línea 475):** escribe `XOR ES, ES`. En el 8086 **es ilegal** usar instrucciones aritmético/lógicas o inmediatos sobre un registro de segmento; debe hacerse `XOR AX, AX` seguido de `MOV ES, AX`.
> 3. **En 8086 (pág. 13, líneas 480–481):** escribe `OUT CONTROL, 0` y `OUT DISPLAY, 0`. En el 8086 **`OUT` no acepta un inmediato como valor**, solo `AL` o `AX`, y para puertos simbólicos se usa `MOV DX, puerto` + `OUT DX, AL`. Además falta `CLI` al inicio de `main` antes de escribir la `IVT`.

**Solución corregida en C y parte (b) de inicialización en 8086 (`2026_guia_p2_04`, págs. 12–13):**

```c
char  rev_hist[100];                     // vueltas registradas en cada uno de los 100 tics
short idx = 0, tics_5 = 5, tics_50 = 50; // puntero circular y contadores (500 ms / 5 s)
char  encendido = 0, freno = 0;          // estado leido en main y compartido con ISRs
char  freno_suelto = 0, luz = 0;         // extension de 5 s y estado actual de luz
char  revs_tic = 0;                      // vueltas acumuladas en el tic actual (100 ms)
short total_revs = 0;                    // suma movil en la ventana de 10 s

void interrupt hall() {                  // interrupcion por cada vuelta de rueda
  if (encendido) revs_tic++;             // cuenta solo si la bicicleta esta encendida
}

void interrupt timer() {                 // interrupcion periodica cada 100 ms (10 Hz)
  if (!encendido) return;                // apagada: no actualiza display ni luces
  total_revs -= rev_hist[idx];           // resta el tic que sale de la ventana de 10 s
  total_revs += revs_tic;                // suma el tic que acaba de concluir
  rev_hist[idx] = revs_tic;              // sobrescribe posicion mas vieja
  idx = (idx + 1) % 100;                 // avanza indice circular
  revs_tic = 0;                          // reinicia acumulador para proximo tic
  short rpm = total_revs * 6;            // vueltas/10s * 6 = RPM
  if (rpm > 99) out(DISPLAY, 0x99);      // satura en 99 BCD si excede dos digitos
  else out(DISPLAY, ((rpm / 10) << 4) | (rpm % 10)); // decenas alto, unidades bajo
  if (freno || freno_suelto) {           // debe titilar mientras frena o en 5 s extra
    if (--tics_5 == 0) {                 // vencieron 500 ms?
      luz ^= 1;                          // conmuta estado de luz de freno
      tics_5 = 5;                        // recarga medio segundo
    }
    if (!freno && --tics_50 == 0) {      // si solto el freno y pasaron 5 s
      freno_suelto = 0;                  // fin de titileo
      luz = 0;                           // apaga luz
    }
  }
}

void main() {                            // maquina dedicada: main sondea STATUS
  /* instalar hall() y timer() en IVT; poner rev_hist en 0 */
  out(CONTROL, 0);                       // motor y luz apagados al inicio
  out(DISPLAY, 0);                       // display en 00
  enable();                              // habilita interrupciones
  while (1) {                            // lazo infinito de maquina dedicada
    short st = in(STATUS);               // lee puerto de 16 bits
    encendido = st & 1;                  // extrae bit 0
    if (encendido) {                     // bicicleta encendida
      char antes = freno;                // guarda estado previo para detectar flanco
      freno = (st & 2) != 0;             // extrae bit 1 como booleano 0/1
      if (freno) {                       // si presiona freno, anula conteo de suelta
        freno_suelto = 0;
      } else if (antes) {                // flanco 1 -> 0: acaba de soltar el freno
        freno_suelto = 1;                // activa ventana de 5 s
        tics_50 = 50;                    // recarga 50 tics = 5 s
      }
      char pot = (st & 0x01FC) >> 2;     // extrae bits 8..2 (potencia 0..99)
      out(CONTROL, (pot << 1) | luz);    // escribe potencia en bits 7..1 y luz en bit 0
    } else {                             // bicicleta apagada
      out(DISPLAY, 0);                   // apaga display y control
      out(CONTROL, 0);
      /* reiniciar rev_hist, contadores y banderas a 0 / 5 / 50 */
    }
  }
}
```

```asm
main:                                    ; inicializacion corregida en 8086 (parte b)
    CLI                                  ; deshabilita interrupciones durante carga IVT
    XOR  AX, AX                          ; AX = 0 (no usar XOR ES, ES)
    MOV  ES, AX                          ; ES = 0000h (segmento fijo de la IVT)
    MOV  WORD PTR ES:[4*ID_HALL], OFFSET hall    ; offset de hall()
    MOV  WORD PTR ES:[4*ID_HALL+2], SEG hall     ; segmento de hall()
    MOV  WORD PTR ES:[4*ID_TIMER], OFFSET timer  ; offset de timer()
    MOV  WORD PTR ES:[4*ID_TIMER+2], SEG timer   ; segmento de timer()
    MOV  AL, 0                           ; valor 0 para inicializar puertos (en AL)
    MOV  DX, CONTROL                     ; direccion de puerto CONTROL
    OUT  DX, AL                          ; apaga luz y motor (no OUT CONTROL, 0)
    MOV  DX, DISPLAY                     ; direccion de puerto DISPLAY
    OUT  DX, AL                          ; display en 00
    STI                                  ; habilita interrupciones al finalizar
```

### 8.3 Segundo Parcial 2025 · Ejercicio 1: Controlador DMA *(con erratas oficiales)*

**Letra (`2025_parcial_2_solucion.pdf`, págs. 1–2 · máquina NO dedicada):**
- `DMA_E_S_INICIO` (32 bits, escritura) y `DMA_MEM_INICIO` (32 bits, escritura).
- `DMA_CONTROL` (16 bits, escritura): bits `14..0` = cantidad de bytes; bit `15` = sentido (`1` = E/S a memoria). Escribirlo inicia la transferencia.
- `DMA_CANT_BYTES` (16 bits, lectura): bytes transferidos desde la última interrupción.
- `transferencia()` (`id = 15`): interrumpe cada `1 KB` y al terminar.

```text
Mapa de bits de DMA_CONTROL (16 bits, solo escritura):
  [ bit 15 ] [ bits 14 .. 0                                   ]
  [sentido ] [ cantidad de bytes (mascara 0x7FFF, NO 0xEFFF!) ]

Calculo de IVT en 8086 para id = 15:
  4 * 15 = 60 (003Ch) -> OFFSET transferencia
  4 * 15 + 2 = 62 (003Eh) -> SEG transferencia
```

> **Erratas conocidas en `2025_parcial_2_solucion.pdf` (págs. 5–6) que debés evitar:**
> 1. **En C (pág. 5, línea 190):** la oficial escribe `(cantBytes & 0xEFFF)`. En binario `0xEFFF = 1110_1111_1111_1111`, lo que **deja vivo el bit 15** y borra el bit 12! La máscara correcta para conservar los 15 bits bajos (`14..0`) es **`0x7FFF`** (`0111_1111_1111_1111`).
> 2. **En 8086 (págs. 5–6, líneas 208, 210, 228):** usa `word_ptr` y `byte_ptr` con guion bajo en lugar de `WORD PTR` y `BYTE PTR` (sin guion bajo, como exige la sintaxis oficial).
> 3. **Puertos de 32 bits en 8086 (`2026_guia_p2_04`, pág. 14):** en la parte en C se escribe `out(DMA_E_S_INICIO, dirInicioES)`, pero en un 8086 real (registros de 16 bits) un puerto de 32 bits se escribe en dos operaciones `OUT DX, AX` (palabra baja y palabra alta).

**Solución corregida en C y 8086 (máquina NO dedicada):**

```c
char  hayTransferencia;                  // 1 mientras hay transferencia DMA en curso
short cantTransferir, cantTransferidos;  // bytes pedidos y bytes acumulados

void main() {                            // maquina NO dedicada: instala y termina
  disable();                             // protege escritura en IVT
  /* instalar transferencia() en entrada id 15 */
  hayTransferencia = 0;                  // DMA libre inicialmente
  enable();                              // habilita interrupciones
}                                        // retorna sin while(1)

char programarDMA(int dirES, int dirMEM, char esLectES, short cantBytes) {
  if (hayTransferencia) return 0;        // ocupado: rechaza sin bloquear
  cantTransferir = cantBytes;            // total esperado
  cantTransferidos = 0;                  // reinicia acumulado
  hayTransferencia = 1;                  // marca ANTES de disparar el DMA
  out(DMA_E_S_INICIO, dirES);            // direccion inicial en E/S (32 bits)
  out(DMA_MEM_INICIO, dirMEM);           // direccion inicial en memoria (32 bits)
  out(DMA_CONTROL, ((esLectES & 1) << 15) | (cantBytes & 0x7FFF)); // arranca!
  return 1;                              // retorna inmediatamente
}

void interrupt transferencia() {         // invocada cada 1 KB y al completar
  cantTransferidos += in(DMA_CANT_BYTES);// acumula bytes transferidos en este tramo
  if (cantTransferidos >= cantTransferir) { // completo el total?
    hayTransferencia = 0;                // libera controlador para nuevo pedido
  }
}
```

```asm
hayTransferencia DB 0                    ; 1 si DMA ocupado, 0 si libre
cantTransferir   DW 0                    ; total de bytes de la transferencia
cantTransferidos DW 0                    ; bytes transferidos hasta el momento

main PROC                                ; parte b: instalacion en maquina no dedicada
    CLI                                  ; deshabilita interrupciones
    XOR  BX, BX                          ; BX = 0
    MOV  ES, BX                          ; ES = 0000h (segmento de la IVT)
    MOV  WORD PTR ES:[60], OFFSET transferencia ; id 15 * 4 = 60 -> IP
    MOV  WORD PTR ES:[62], SEG transferencia    ; 60 + 2 = 62    -> CS
    MOV  BYTE PTR DS:[hayTransferencia], 0      ; inicializa bandera en 0
    STI                                  ; habilita interrupciones
    RET                                  ; no dedicada: termina sin lazo infinito
main ENDP                                ; fin main

transferencia PROC FAR                   ; parte c: ISR con variables via CS:
    PUSH DX                              ; salva DX del programa interrumpido
    PUSH AX                              ; salva AX del programa interrumpido
    MOV  DX, DMA_CANT_BYTES              ; carga puerto de lectura (16 bits)
    IN   AX, DX                          ; AX = bytes movidos desde ultima ISR
    ADD  CS:[cantTransferidos], AX       ; usa CS: porque DS es del interrumpido!
    MOV  AX, CS:[cantTransferidos]       ; lee acumulado total
    CMP  AX, CS:[cantTransferir]         ; llego al total pedido?
    JL   fin_dma                         ; no: espera siguiente interrupcion
    MOV  BYTE PTR CS:[hayTransferencia], 0 ; si: libera DMA para nuevo pedido
fin_dma:                                 ; epilogo de restauracion
    POP  AX                              ; restaura AX en orden inverso
    POP  DX                              ; restaura DX
    IRET                                 ; desapila IP, CS y FLAGS (restaura IF)
transferencia ENDP                       ; fin transferencia
```

### 8.4 Taller 9 (2026) · Ejercicio 2: Caminador doméstico *Fit-Flop* *(Resolución propia)*

**Letra (`T08_2026_taller_09_manejadores_e_es.pdf`, págs. 1–2 · máquina dedicada):**
- `BOTONES` (8 bits, lectura que borra el contenido): bit `2` = `11 km/h`, bit `1` = `5 km/h`, bit `0` = detener. Dispara `hay_boton()`.
- `MOTOR` (8 bits, escritura): bit `0` = encendido (`1`/`0`), bits `7..1` = velocidad objetivo en décimas de `km/h` (`110` o `50`).
- `cinta()`: pulso cada `10 cm` de cinta. `tiempo()`: `1 Hz` (cada `1 s`).
- `DISPLAY_HI` (16 bits, escritura): bit `15` = alarma lubricación, bit `14` = motor encendido, bits `13..7` = velocidad medida en décimas de `km/h`, bits `6..0` sin uso. `DISPLAY_LO` (16 bits, escritura): segundos transcurridos.
- Al elegir velocidad arranca plazo de `30 s`: al cumplirse, si `|vel_medida - vel_objetivo| > 5` décimas (`0,5 km/h`), enciende alarma hasta que se presione cualquier botón. Nota del taller: usar `1 km/h ≈ 30 cm/s` (`3 pulsos/s`), es decir `1 pulso/s ≈ 10/3 décimas km/h` (o `100/27,8` exacto).

```c
short pulsos = 0, segs = 0, vel_obj = 0; // pulsos/s, tiempo (s) y objetivo (decimas)
char  en_marcha = 0, alarma = 0;         // estado del motor y led de alarma
short plazo_30 = 0;                      // cuenta regresiva de 30 s tras elegir vel.

void interrupt cinta() {                 // sensor cada 10 cm de desplazamiento
  pulsos++;                              // incrementa pulsos en el segundo actual
}

void interrupt hay_boton() {             // pulsacion de boton (lectura limpia puerto)
  char b = in(BOTONES);                  // lee bits 2..0 del puerto de botones
  alarma = 0;                            // cualquier boton apaga la alarma
  if (b & 0x04) {                        // bit 2: 11 km/h = 110 decimas
    en_marcha = 1; vel_obj = 110; plazo_30 = 30;
  } else if (b & 0x02) {                 // bit 1: 5 km/h = 50 decimas
    en_marcha = 1; vel_obj = 50;  plazo_30 = 30;
  } else if (b & 0x01) {                 // bit 0: detener motor
    en_marcha = 0; vel_obj = 0;   plazo_30 = 0;
  }
  out(MOTOR, (vel_obj << 1) | en_marcha);// bits 7..1 = vel_obj, bit 0 = encendido
}

void interrupt tiempo() {                // timer de 1 Hz (cada 1 s)
  short p = pulsos; pulsos = 0;          // captura pulsos del ultimo segundo y resetea
  short vel_med = (p * 10) / 3;          // 1 pulso/s = 10 cm/s ~ 0,33 km/h = 10/3 dec.
  if (en_marcha) {                       // solo avanza tiempo y chequea si corre
    segs++;                              // suma 1 segundo de marcha
    if (plazo_30 > 0) {                  // plazo de estabilizacion activo?
      plazo_30--;                        // descuenta 1 s
      if (plazo_30 == 0) {               // se cumplieron los 30 s?
        short diff = vel_med - vel_obj;  // diferencia con signo en decimas de km/h
        if (diff > 5 || diff < -5) {     // difiere en mas de 0,5 km/h (5 decimas)?
          alarma = 1;                    // enciende alarma de lubricacion
        }
      }
    }
  }
  short hi = ((alarma & 1) << 15) | ((en_marcha & 1) << 14) | ((vel_med & 0x7F) << 7);
  out(DISPLAY_HI, hi);                   // bit 15 alarma, bit 14 marcha, 13..7 vel_med
  out(DISPLAY_LO, segs);                 // tiempo transcurrido en segundos
}
```

### 8.5 Taller 10 (2026) · Ejercicio 2: Grúa de peluches en C y 8086 *(Resolución propia)*

**Letra (`T08_2026_taller_10_interrupciones_8086.pdf`, pág. 1 · máquina dedicada):**
- `JOYSTICK` (8 bits, lectura): bits `3..0` = dirección (`arriba, abajo, izq, der`).
- `MOTOR` (8 bits, escritura): bits `7..4` = dirección (mismo orden que `JOYSTICK`), bit `1` = bajar grúa (`1`), bit `0` = motor encendido (`1`/`0`). Para bajar se debe apagar el motor (`bit 0 = 0, bit 1 = 1 -> 0x02`).
- `boton()` (`id = 9`): inicia secuencia automática de captura y marca el sistema ocupado.
- `gruaLiberada()` (`id = 33`): avisa fin de secuencia automática y rehabilita joystick y botón.

```c
char ocupada = 0;                        // 1 mientras la grua ejecuta secuencia auto

void interrupt boton() {                 // id 9: pulsacion del boton de captura
  if (!ocupada) {                        // ignora pulsaciones mientras trabaja
    ocupada = 1;                         // bloquea joystick y nuevos botones
    out(MOTOR, 0x02);                    // motor=0 (bit 0) y bajar=1 (bit 1)
  }
}

void interrupt gruaLiberada() {          // id 33: fin de secuencia automatica
  ocupada = 0;                           // rehabilita juego
}

void main() {                            // maquina dedicada
  /* instalar boton() en id 9 (4*9=36) y gruaLiberada() en id 33 (4*33=132) */
  ocupada = 0;                           // inicia libre
  out(MOTOR, 0);                         // motor y bajada apagados
  enable();                              // habilita interrupciones
  while (1) {                            // sondeo continuo del joystick
    if (!ocupada) {                      // solo mueve si no esta en secuencia auto
      char joy = in(JOYSTICK) & 0x0F;    // lee bits 3..0 (arriba..der)
      if (joy != 0) {                    // hay direccion activa?
        out(MOTOR, (joy << 4) | 0x01);   // direccion en bits 7..4 y motor=1
      } else {                           // joystick suelto: apaga motor
        out(MOTOR, 0);
      }
    }
  }
}
```

```asm
JOYSTICK    EQU 0x10                     ; ejemplo de direccion de puerto JOYSTICK
MOTOR       EQU 0x11                     ; ejemplo de direccion de puerto MOTOR
ID_BOTON    EQU 9                        ; 4 * 9 = 36 = 0x24
ID_LIBERADA EQU 33                       ; 4 * 33 = 132 = 0x84
ocupada     DB  0                        ; bandera global en DS (maquina dedicada)

main:                                    ; instalacion y lazo principal
    CLI                                  ; inhibe interrupciones al cargar IVT
    XOR  AX, AX                          ; AX = 0
    MOV  ES, AX                          ; ES = 0000h
    MOV  WORD PTR ES:[4*ID_BOTON], OFFSET boton       ; IP de boton()
    MOV  WORD PTR ES:[4*ID_BOTON+2], SEG boton        ; CS de boton()
    MOV  WORD PTR ES:[4*ID_LIBERADA], OFFSET gruaLib  ; IP de gruaLiberada()
    MOV  WORD PTR ES:[4*ID_LIBERADA+2], SEG gruaLib   ; CS de gruaLiberada()
    MOV  BYTE PTR [ocupada], 0           ; inicia libre
    MOV  DX, MOTOR                       ; DX = puerto MOTOR
    MOV  AL, 0                           ; AL = 0 (motor apagado)
    OUT  DX, AL                          ; inicializa motor detenido
    STI                                  ; habilita interrupciones
lazo_main:                               ; while (1) de maquina dedicada
    CMP  BYTE PTR [ocupada], 0           ; esta ocupada?
    JNE  lazo_main                       ; si: ignora joystick
    MOV  DX, JOYSTICK                    ; DX = puerto JOYSTICK
    IN   AL, DX                          ; lee estado del joystick
    AND  AL, 0x0F                        ; conserva bits 3..0
    CMP  AL, 0                           ; alguna direccion presionada?
    JE   apagar_motor                    ; no: detener motor
    MOV  CL, 4                           ; 8086 exige CL para desplazamientos > 1
    SHL  AL, CL                          ; coloca direccion en bits 7..4
    OR   AL, 0x01                        ; enciende bit 0 (motor = 1)
    JMP  escribir_motor                  ; envia a puerto MOTOR
apagar_motor:                            ; joystick en reposo
    XOR  AL, AL                          ; AL = 0
escribir_motor:                          ; actualiza puerto MOTOR
    MOV  DX, MOTOR                       ; DX = puerto MOTOR
    OUT  DX, AL                          ; escribe salida
    JMP  lazo_main                       ; repite indefinidamente

boton PROC FAR                           ; ISR id 9
    PUSH AX                              ; salva AX
    PUSH DX                              ; salva DX
    CMP  BYTE PTR [ocupada], 0           ; ya estaba ocupada?
    JNE  fin_boton                       ; si: ignora pulsacion
    MOV  BYTE PTR [ocupada], 1           ; marca ocupada
    MOV  AL, 0x02                        ; bit 1 = bajar, bit 0 = motor apagado
    MOV  DX, MOTOR                       ; DX = puerto MOTOR
    OUT  DX, AL                          ; inicia descenso automatico
fin_boton:                               ; epilogo de boton()
    POP  DX                              ; restaura DX
    POP  AX                              ; restaura AX
    IRET                                 ; retorno de interrupción
boton ENDP                               ; fin boton

gruaLib PROC FAR                         ; ISR id 33
    MOV  BYTE PTR [ocupada], 0           ; libera juego (no toca registros ni flags?*)
    IRET                                 ; retorno de interrupción
gruaLib ENDP                             ; (*MOV a memoria no altera FLAGS en 8086)
```

### 8.6 Práctico 10 (2026) · Instalaciones con dirección física fija y lista de errores

**Conversión de direcciones físicas de 20 bits a entradas `IVT` (`T08_2026_practico_10_es_interrupciones_8086.pdf`):**

```text
Regla general: Direccion fisica = CS * 16 + IP  |  Entrada en IVT = 4 * id (en decimal)

1) Práctico 10 (2026) · Ej. 1(b): id = 4, rutina en fisica 0x41024
   4 * 4 = 16 = 0x0010 -> ES:[0010h] = IP, ES:[0012h] = CS
   Particion limpia: CS = 0x4000, IP = 0x1024  (0x4000 * 16 + 0x1024 = 0x41024)

2) Práctico 10 (2026) · Ej. 3(c): id = 9, rutina en fisica 0x3340A
   4 * 9 = 36 = 0x0024 -> ES:[0024h] = IP, ES:[0026h] = CS
   Particion limpia: CS = 0x3000, IP = 0x340A  (0x3000 * 16 + 0x340A = 0x3340A)

3) Práctico 10 (2026) · Ej. 4(c): mismo CS para timer (id 13, 0x55900) e interp. (14, 0x5600C)
   Se elige segmento comun CS = 0x5500:
     timer:       IP = 0x0900 (0x55900 - 0x55000) -> IVT 4*13=52 (0x34): 0x0900 / 0x5500
     interruptor: IP = 0x100C (0x5600C - 0x55000) -> IVT 4*14=56 (0x38): 0x100C / 0x5500
```

**Checklist final de errores frecuentes que debés evitar en el parcial (`2026_guia_p2_04`, págs. 16–17):**

| Error habitual | Consecuencia | Solución obligatoria |
|---|---|---|
| Olvidar `enable()` o `STI` en `main` | La CPU arranca con `IF = 0` y jamás atiende interrupciones. | Instalar `IVT`, inicializar variables/puertos y cerrar con `STI` / `enable()`. |
| No satisfacer al controlador en la `ISR` | Con detección por nivel, la `ISR` reingresa en bucle infinito. | Leer `ESTADO`, `DATOS` o escribir el registro de acuse que exija el controlador. |
| Usar `DS` sin `CS:` en máquina no dedicada | La `ISR` pisa variables del programa ajeno interrumpido. | Anteponer `CS:[var]` (o salvar/cargar `DS`). |
| Terminar la `ISR` con `RET` en lugar de `IRET` | No desapila `FLAGS` ni `CS` correctamente y no restaura `IF`. | Cerrar toda rutina de interrupción con `IRET`. |
| Probar bit con `(x & 0x10) == 1` | Siempre falso porque `x & 0x10` vale `0x10` o `0`. | Comparar con `== 0x10` o `!= 0`. |
| Invocar `INT n` para probar evento hardware | Solo ejecuta la subrutina; el hardware nunca cargó el dato ni la `IRQ`. | Provocar el evento real del periférico. |
| Usar `XOR ES, ES` u `OUT PUERTO, 0` en 8086 | Instrucciones ilegales en 8086 (no aceptadas en el ensamblador). | Pasar por `AX`/`BX` para `ES` y usar `AL`/`AX` y `DX` en `OUT`. |
| Máscara `0xEFFF` en lugar de `0x7FFF` | Deja vivo el bit 15 de signo/sentido y apaga el bit 12. | Verificar en binario los nibbles de toda máscara (`0x7FFF` = 15 bits bajos). |

---

## Anexo A: Siglas y variables de este documento

> **Fuente:** Consolidado de `Proyecto/GLOSARIO.md`, `T08_2026_apunte_cap15_entrada_salida_v4.4.pdf`, `T08_2026_apunte_cap16_interrupciones_v4.6.pdf`, `T08_2017_apunte_8086_clase3_interrupciones_y_dma.pdf` y `2026_guia_p2_04_entrada_salida_e_interrupciones.pdf` (págs. 18–19).

| Sigla / Variable | Inglés / Origen | Significado en español |
|---|---|---|
| **AGP** | *Accelerated Graphics Port* | Puerto acelerado de gráficos (solo tarjeta de video) |
| **AL / AX / DX** | *Accumulator Low / Extended / Data* | Acumulador (8/16 bits) y registro de puerto (> 255) en `IN`/`OUT` |
| **AND / OR / NOT** | *Bitwise logical operators* | Operadores bit a bit (`&`, `|`, `~` en C) |
| **AR / CR / WC** | *Address / Control / Word Count Register* | Registros internos de dirección, control y contador de palabras del controlador `DMA` |
| **ASCII** | *American Standard Code for Information Interchange* | Codificación de caracteres de 7 bits (`0..127`) |
| **BCD** | *Binary Coded Decimal* | Cada dígito decimal codificado en 4 bits |
| **BG / BR** | *Bus Grant / Bus Request* | Señales de concesión y pedido de bus en controlador `DMA` (nomenclatura Morris Mano) |
| **BIOS** | *Basic Input/Output System* | Firmware básico de arranque del PC en `FFFF0h` |
| **CLI / STI** | *Clear / Set Interrupt Flag* | Pone `IF = 0` (`disable()`) / `IF = 1` (`enable()`) |
| **CLR** | *Clear* | Entrada de puesta a cero de un biestable |
| **CPU** | *Central Processing Unit* | Unidad central de proceso |
| **CS / DS / ES / SS** | *Code / Data / Extra / Stack Segment* | Segmentos de código, datos, extra y pila en 8086 |
| **DACK / DREQ** | *DMA Acknowledge / DMA Request* | Reconocimiento y pedido entre controlador `DMA` y periférico |
| **DB / DW / EQU / PTR** | *Define Byte / Word / Equate / Pointer* | Directivas de datos, constante y tamaño explícito |
| **DMA** | *Direct Memory Access* | Acceso directo a memoria |
| **DMI** | *Direct Media Interface* | Enlace directo entre concentradores en chipsets Intel |
| **DS / RS** | *DMA Select / Register Select* | Líneas de selección del chip y de registro interno del `DMA` |
| **ECF** | *Exceptional Control Flow* | Flujo de control excepcional (interrupciones, trampas, fallos y abortos) |
| **EISA / ISA** | *Extended / Industry Standard Architecture* | Buses de expansión históricos del PC (16 y 32 bits) |
| **E/S (I/O)** | *Input / Output* | Entrada y salida |
| **FF** | *Flip-Flop* | Biestable de 1 bit |
| **FIFO** | *First In, First Out* | Política de cola: primero en entrar, primero en salir |
| **FLAGS** | *Processor Status Flags* | Registro de banderas de estado y control del 8086 |
| **HLDA / HOLD (HRQ)** | *Hold Acknowledge / Hold Request* | Concesión y solicitud del bus hacia la CPU para `DMA` |
| **IBM / PC** | *International Business Machines / Personal Computer* | Fabricante y computadora personal estándar |
| **ICH / MCH / IOH / PCH** | *I/O / Memory / Platform Controller Hub* | Concentradores de memoria y E/S en placas madre Intel |
| **id** | *Interrupt Identifier* | Identificador de 8 bits del controlador que interrumpe |
| **IEN / IST** | *Interrupt Enable / Interrupt Status* | Biestables de habilitación global y estado de interrupción (nomenclatura Morris Mano) |
| **IF / TF** | *Interrupt Flag / Trap Flag* | Banderas de habilitación de interrupciones y ejecución paso a paso |
| **IN / OUT** | *Input / Output port* | Instrucciones de lectura/escritura de puertos en E/S aislada |
| **INT / INTA** | *Interrupt / Interrupt Acknowledge* | Señales de pedido y reconocimiento de interrupción |
| **INT n / IRET** | *Interrupt instruction / Interrupt Return* | Interrupción por software y retorno de `ISR` |
| **IOR# / IOW#** | *I/O Read / I/O Write* | Señales activas en bajo del bus de control para E/S |
| **IP / SP** | *Instruction Pointer / Stack Pointer* | Puntero de próxima instrucción y puntero de pila |
| **IRQ** | *Interrupt ReQuest* | Línea de solicitud de interrupción de un periférico |
| **ISR** | *Interrupt Service Routine / In-Service Register* | Rutina de atención a interrupción (o registro de servicio del 8259) |
| **IVT** | *Interrupt Vector Table* | Tabla de vectores de interrupción (`00000h..003FFh`, `256 × 4 B`) |
| **KB / MHz / MIPS** | *Kilobyte / Megahertz / Million Instr. Per Second* | `1024 B` / `10^6 Hz` / `10^6` instrucciones por segundo |
| **LARGO / pC / pD / ocioso** | — | Tamaño de cola circular, índices de carga/descarga y bandera de salida parada |
| **LED** | *Light-Emitting Diode* | Diodo emisor de luz |
| **LPC** | *Low Pin Count* | Bus interno de pocos pines para periféricos lentos y `BIOS` |
| **MASK_INT** | — | Bit de habilitación selectiva en el registro `CONTROL` del controlador |
| **MCA / VLB** | *Micro Channel Architecture / VESA Local Bus* | Buses de expansión históricos de IBM y de video en 80486 |
| **MEMR# / MEMW#** | *Memory Read / Memory Write* | Señales activas en bajo del bus de control para memoria |
| **MOAB** | — | Manejador y Ordenador de Árboles de Búsqueda (Lab 1, 2023) |
| **MOV** | *Move* | Instrucción de copia entre registros y memoria |
| **ms / us / ns / Hz** | *milisegundo / microsegundo / nanosegundo / hertz* | `10^-3 s` / `10^-6 s` / `10^-9 s` / ciclos por segundo |
| **MUX** | *Multiplexer* | Multiplexor combinacional |
| **NMI** | *Non Maskable Interrupt* | Interrupción crítica no enmascarable |
| **OFFSET / SEG** | *Offset / Segment* | Operadores de desplazamiento y segmento en ensamblador 8086 |
| **OR cableado** | *Wired-OR* | Unión física de salidas activas en alto en una misma línea |
| **PCI / PCIe** | *Peripheral Component Interconnect / Express* | Bus paralelo inteligente y su sucesor en enlaces serie |
| **PI / PO** | *Priority In / Priority Out* | Líneas de encadenamiento de prioridad en *daisy-chain* (Morris Mano) |
| **PIC** | *Programmable Interrupt Controller* | Controlador programable de interrupciones (Intel 8259 / 8259A) |
| **PIL** | *Processor Interrupt Level* | Nivel actual de interrupción en el procesador `SPARC` |
| **RESET** | — | Señal de reinicio del sistema |
| **RF** | *Request Flip-Flop* | Biestable interno de pedido de interrupción en un dispositivo (Morris Mano) |
| **RISC / SPARC** | *Reduced Instruction Set Computer / Scalable Processor Architecture* | Arquitectura de repertorio reducido y procesador de Sun |
| **RPM** | *Revoluciones Por Minuto* | Velocidad angular en vueltas por minuto |
| **SATA / SCSI / USB** | *Serial ATA / Small Computer System Interface / Universal Serial Bus* | Buses externos y de almacenamiento |
| **SO** | — | Sistema operativo |
| **VAD** | *Vector Address* | Dirección vectorial colocada en el bus de datos tras `INTA`/`INTACK` (Morris Mano) |

---

## Anexo B: Registro completo de fuentes citadas

| Archivo en el repositorio | Tipo | Secciones respaldadas |
|---|---|---|
| `MaterialEnEVAYOpenFING/Temario/12_Entrada_Salida_e_Interrupciones/Notas_15_Entrada_y_Salida_2026_v4.4.pdf` | Apunte oficial | Secciones 1, 2, Anexo A |
| `MaterialEnEVAYOpenFING/Temario/12_Entrada_Salida_e_Interrupciones/Notas_16_Interrupciones_2026_v4.6.pdf` | Apunte oficial | Secciones 3, 4, 5, 6, Anexo A |
| `MaterialEnEVAYOpenFING/Temario/11_Arquitectura_Intel_x86/Notas_8086_Parte3_Interrupciones_y_DMA_2017.pdf` | Apunte oficial | Secciones 2, 3, 6, Anexo A |
| `MaterialEnEVAYOpenFING/OpenFING/Teorico_2022/2022_clase_16_entrada_y_salida.md` | Transcripción clase | Portada, Secciones 1, 2 |
| `MaterialEnEVAYOpenFING/OpenFING/Teorico_2022/2022_clase_17_interrupciones_1.md` | Transcripción clase | Portada, Secciones 3, 4, 5 |
| `MaterialEnEVAYOpenFING/OpenFING/Teorico_2022/2022_clase_18_interrupciones_2.md` | Transcripción clase | Portada, Secciones 2, 4, 5, 6, 7 |
| `MaterialEnEVAYOpenFING/Material_Complementario_No_Oficial/Guia_Segundo_Parcial_2026/2026_guia_p2_04_entrada_salida_e_interrupciones.pdf` | Guía previa v2 | Portada, Secciones 1–8, Anexos |
| `MaterialEnEVAYOpenFING/Temario/12_Entrada_Salida_e_Interrupciones/Letra-Interrupciones.pdf` | Práctico oficial | Secciones 2, 6 |
| `MaterialEnEVAYOpenFING/Temario/12_Entrada_Salida_e_Interrupciones/Practico10.pdf` | Práctico oficial | Sección 8 |
| `MaterialEnEVAYOpenFING/Temario/12_Entrada_Salida_e_Interrupciones/taller09.pdf` | Taller oficial | Sección 8 |
| `MaterialEnEVAYOpenFING/Temario/12_Entrada_Salida_e_Interrupciones/taller10.pdf` | Taller oficial | Sección 8 |
| `MaterialEnEVAYOpenFING/Temario/12_Entrada_Salida_e_Interrupciones/Ejercicio PropelLED-letra.pdf` | Ejercicio oficial | Sección 7 |
| `MaterialEnEVAYOpenFING/Temario/12_Entrada_Salida_e_Interrupciones/Ejercicio PropelLED.pdf` | Solución oficial | Sección 7 |
| `MaterialEnEVAYOpenFING/Temario/12_Entrada_Salida_e_Interrupciones/presentacion-practico9 (1).pdf` | Diapositiva docente | Sección 6 |
| `MaterialEnEVAYOpenFING/Temario/12_Entrada_Salida_e_Interrupciones/Presentacion-practico10.pdf` | Diapositiva docente | Sección 6, Sección 8 |
| `MaterialEnEVAYOpenFING/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2024/solSegundoParcialAC2024.pdf` | Parcial oficial | Secciones 5, 8 |
| `MaterialEnEVAYOpenFING/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2025/solSegundoParcialAC2025.pdf` | Parcial oficial | Secciones 2, 3, 5, 8 |
| `MaterialEnEVAYOpenFING/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` | Bibliografía | Secciones 1, 3, 5 |
| `Laboratorio1/Documentacion/CONCEPTOS_DE_8086.md` | Documentación Lab 1 | Sección 6 |
| `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm` | Proyecto propio | Sección 6 |
| `MaterialEnEVAYOpenFING/Material_Complementario_No_Oficial/Practicos_Resueltos_Estudiantes/Practico_09/Ejercicios Resueltos.pdf` | Práctico resuelto (no oficial) | Complemento práctico de E/S e interrupciones |
| `MaterialEnEVAYOpenFING/Material_Complementario_No_Oficial/Practicos_Resueltos_Estudiantes/Practico_10/Ejercicios Resueltos.pdf` | Práctico resuelto (no oficial) | Complemento práctico de interrupciones en 8086 |
| `MaterialEnEVAYOpenFING/Bibliografia/Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf` | Bibliografía | Secciones 2, 4 (Cap. 8.1 Excepciones y Cap. 10 E/S de sistema) |
| `MaterialEnEVAYOpenFING/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf` | Bibliografía | Secciones 2, 3, 5 (Cap. 11: Strobe/Handshaking, Prioridad e I/O, DMA) |
