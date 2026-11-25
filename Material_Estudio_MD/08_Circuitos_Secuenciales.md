---
titulo: "08 · Circuitos Secuenciales: Metodología y Síntesis"
modulo: "08"
parcial: "2do Parcial (solo práctico)"
tema_eva: "Temario/08_Circuitos_Secuenciales"
estilo: "v2"
estado: "completo"
fecha: "2026-11-25"
fuentes_principales:
  - "MaterialEnEVAYOpenFING/Temario/08_Circuitos_Secuenciales/Notas_11_Circuitos_Secuenciales_2026_v5.pdf"
  - "MaterialEnEVAYOpenFING/OpenFING/Teorico_2022/2022_clase_11_maquinas_de_estado_y_diseno_secuencial.md"
fuentes_complementarias:
  - "MaterialEnEVAYOpenFING/Temario/08_Circuitos_Secuenciales/Practico05-letra.pdf"
  - "MaterialEnEVAYOpenFING/Temario/08_Circuitos_Secuenciales/taller05.pdf"
  - "MaterialEnEVAYOpenFING/Temario/08_Circuitos_Secuenciales/presentacion-practico5.pdf"
  - "MaterialEnEVAYOpenFING/Material_Complementario_No_Oficial/Guia_Segundo_Parcial_2026/2026_guia_p2_01_circuitos_secuenciales.pdf"
  - "MaterialEnEVAYOpenFING/Material_Complementario_No_Oficial/Practicos_Resueltos_Estudiantes/Practico_05/Ejercicios Resueltos.pdf"
  - "MaterialEnEVAYOpenFING/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf"
  - "MaterialEnEVAYOpenFING/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf"
  - "MaterialEnEVAYOpenFING/Bibliografia/Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf"
---

# 08 · Circuitos Secuenciales: Metodología y Síntesis

> **Material de estudio integrado (Estilo v2)** · Arquitectura de Computadoras (Facultad de Ingeniería, UdelaR)
>
> **Cobertura de fuentes:** Apunte oficial `Notas_11_Circuitos_Secuenciales_2026_v5.pdf`, `Clase 11 (2022)`, Práctico 5 (2025/2026), Taller 5 (2026), `2026_guia_p2_01_circuitos_secuenciales.pdf`, Parciales anteriores y bibliografía complementaria (Morris Mano Cap. 1.7; Bryant & O'Hallaron Cap. 4.3).

## Guía rápida de evaluación en el Segundo Parcial

| Qué suele evaluarse (modalidad práctica) | Dónde está en esta guía |
|---|---|
| Síntesis secuencial paso a paso (tablas de excitación, Karnaugh y ecuaciones) | Sección 1 |
| Conexión arquitectónica con CPU y Lab 1 | Sección 2 |
| Práctico 5, Taller 5 (contador multimodo) y preguntas conceptuales | Sección 3 |
| Errores frecuentes y autoevaluación | Sección 4 |

## 1. Metodología oficial del curso en 8 pasos y síntesis de circuitos secuenciales

> **Siglas de esta sección**
> - **CE / CLK**: habilitación de reloj y señal de reloj común
> - **D / J, K**: entradas de los flip-flops D y JK
> - **E / E'**: estado actual (`n`) y estado próximo (`n+1`)
> - **M / Sen**: salidas del controlador de ascensor (motor encendido `M` y sentido `Sen`)
> - **PB**: Planta Baja (estado `00` en el ascensor)
> - **Qn / Qn+1**: bits de estado en el instante `n` y en el instante `n+1`
> - **S / s1, s0**: salida del circuito secuencial (1 o 2 bits)

> **Fuente (material oficial del curso):** Basado en `T05_2026_apunte_cap11_circuitos_secuenciales_v5.pdf` (págs. PDF 3–14), `T04_2026_diapo_practico_05_secuenciales_mef.pdf` (págs. PDF 3–26), `T04_2022_clase_10_circuitos_secuenciales_3_contadores_ram.md` (`p015`–`p027`, `01:10:38–02:12:48`), `T05_2022_clase_11_maquinas_de_estado_y_diseno_secuencial.md` (`p001`–`p026`, `00:00:01–02:11:03`) y `2026_guia_p2_01_circuitos_secuenciales.pdf` (págs. 8–15).

### 1.1 Los 8 pasos oficiales de la metodología

```mermaid
flowchart TD
    P1["Paso 1: Diagrama de Estados Mealy (OBLIGATORIO, todas las entradas por estado)"] --> P2["Paso 2: Tabla de Estados (nombres: actual, entrada, proximo, salida)"]
    P2 --> P3["Paso 3: Codificar entradas y salidas en binario (minimos bits)"]
    P3 --> P4["Paso 4: Contar k estados -> FF = techo(log2(k)) y codificar estados"]
    P4 --> P5["Paso 5: Tabla de transiciones y salidas (unico salteable; NO saltear con JK)"]
    P5 --> P6["Paso 6: Elegir FF y armar Tabla de Verdad en instante n (agregar X inalcanzables/imposibles)"]
    P6 --> P7["Paso 7: Minimizar con mapas de Karnaugh (cada entrada FF y cada salida)"]
    P7 --> P8["Paso 8: Dibujar circuito con CLK comun, compuertas y reset a clear/set"]
```

> **Fuente (diagrama anterior):** `T05_2026_apunte_cap11_circuitos_secuenciales_v5.pdf` (pág. PDF 3), `T04_2026_diapo_practico_05_secuenciales_mef.pdf` (pág. PDF 3), `Clase 10 (2022)` (`01:15:44–01:36:07`) y `Clase 11 (2022)` (`00:40:59–00:46:00`).

> **Enriquecimiento conceptual (bibliografía complementaria — Morris Mano, Cap. 1, Sec. 1-7, págs. libro 29–37 / págs. PDF 48–56):**
> Morris Mano formaliza cualquier circuito secuencial síncrono (Fig. 1-24) como un bloque de **lógica combinacional** realimentado por un banco de **flip-flops con reloj común**, cuyas entradas se describen mediante **ecuaciones de entrada de flip-flop** (*flip-flop input equations*, por ejemplo `DA = Ax + Bx`, `JA = Bx`). Además, justifica por qué las tablas de excitación de los flip-flops `SR` y `JK` (Tabla 1-3, pág. 29) incluyen condiciones indiferentes (`x`): existen **dos formas** de lograr una misma transición (`0 → 0` en `JK` puede hacerse manteniendo `J=0, K=0` o borrando `J=0, K=1`), lo que libera celdas `x` en los mapas de Karnaugh y suele producir circuitos más pequeños que con flip-flops `D` (como se verifica en el reconocedor `01001` de la Sección 1.3).
>
> | Procedimiento de diseño en Morris Mano (págs. 36–37) | Equivalencia en los 8 pasos del curso |
> |---|---|
> | Formular diagrama de estados y asignar letras a estado/entrada/salida | **Pasos 1 y 3** (Diagrama Mealy obligatorio + codificación binaria) |
> | Armar tabla de estados (`2^(m+n)` filas para `m` FF y `n` entradas) | **Pasos 2 y 4–5** (Tabla de estados y transiciones) |
> | Elegir tipo de FF y extender con tabla de excitación (Tabla 1-3) | **Paso 6** (Tabla de verdad en instante `n` con columnas `D` o `J, K`) |
> | Simplificar ecuaciones de entrada por Karnaugh y dibujar esquema | **Pasos 7 y 8** (Mapas de Karnaugh y circuito con `CLK` común) |

### 1.2 Contadores con la metodología: módulo 4 y transiciones `0 → 1` (corrección de clase)

1. **Contador binario módulo 4 sin entradas (`Clase 11 (2022)`, `00:05:10–00:24:39`):** Como un contador síncrono no tiene entradas externas, la metodología usa una entrada ficticia `E = x`. Si codificamos la salida como el **estado de destino** (`E0→01`, `E1→10`, `E2→11`, `E3→00`), las ecuaciones con FF D dan `D1 = Q1 ⊕ Q0`, `D0 = Q0'` y `S1S0 = D1D0` (`E` desaparece porque las columnas `E=0` y `E=1` son idénticas).
2. **Contador de transiciones `0 → 1` módulo 4 (`Clase 11 (2022)`, `00:25:50–01:06:06`; `2026_guia_p2_01_circuitos_secuenciales.pdf` págs. 9–10):**
   - **Corrección oficial:** Las notas impresas (`cap11`) resuelven mal este problema porque cuentan ciclos con `E = 1`. Para contar **flancos de subida `0 → 1`**, cada valor de cuenta (`0, 1, 2, 3`) necesita **2 estados**: uno esperando que suba (`E = 1`) y otro esperando que baje (`E = 0`) antes de poder contar la siguiente subida. Total: **8 estados → 3 flip-flops (`Q2, Q1, Q0`)**.

```text
Tabla de estados del contador de transiciones 0 -> 1 módulo 4 (Clase 11 (2022)):
  Estado | E=0 (próximo/sal) | E=1 (próximo/sal) | Qué espera
  -------+-------------------+-------------------+----------------
   E0    |     E0 / 0        |     E1 / 1        | que suba (0->1)
   E1    |     E2 / 1        |     E1 / 1        | que baje (1->0)
   E2    |     E2 / 1        |     E3 / 2        | que suba (0->1)
   E3    |     E4 / 2        |     E3 / 2        | que baje (1->0)
   E4    |     E4 / 2        |     E5 / 3        | que suba (0->1)
   E5    |     E6 / 3        |     E5 / 3        | que baje (1->0)
   E6    |     E6 / 3        |     E7 / 0        | que suba (0->1)
   E7    |     E0 / 0        |     E7 / 0        | que baje (1->0)

Ecuaciones mínimas verificadas (FF D):
  D2 = Q2'·Q1·Q0·E' + Q2·Q1' + Q2·Q0' + Q2·E
  D1 = Q1'·Q0·E' + Q1·Q0' + Q1·E
  D0 = E                                      (Q0 recuerda exactamente la última entrada)
  S1 = Q2'·Q1·Q0 + Q2'·Q1·E + Q2·Q1' + Q2·Q0'·E'
  S0 = Q1'·Q0 + Q1'·E + Q1·Q0'·E'
```

### 1.3 Reconocedor de secuencia `01001` con flip-flops J-K (`Clase 10 (2022)`)

Criterio de diseño elegido en `Clase 10 (2022)` (`00:45:19–01:00:30` y `01:36:07–02:12:48`): la máquina es cíclica y acepta solapamiento parcial cuando llega un `0` que rompe la secuencia (un `0` puede ser el inicio de una nueva `01001`). Como la secuencia tiene 5 bits, se requieren **5 estados → 3 flip-flops JK (`Q2, Q1, Q0`)**.

```mermaid
stateDiagram-v2
    [*] --> E000 : reset=0
    state "espero 0 (000)" as E000
    state "llego 0 (001)" as E001
    state "llego 01 (010)" as E010
    state "llego 010 (011)" as E011
    state "llego 0100 (100)" as E100
    E000 --> E000 : 1 / 0
    E000 --> E001 : 0 / 0
    E001 --> E001 : 0 / 0
    E001 --> E010 : 1 / 0
    E010 --> E011 : 0 / 0
    E010 --> E000 : 1 / 0
    E011 --> E100 : 0 / 0
    E011 --> E000 : 1 / 0
    E100 --> E001 : 0 / 0
    E100 --> E000 : 1 / 1
```

> **Fuente (diagrama anterior):** `T04_2022_clase_10_circuitos_secuenciales_3_contadores_ram.md` (`p010`–`p012`, `00:45:19–01:00:30`) y `2026_guia_p2_01_circuitos_secuenciales.pdf` (pág. 11).

```text
Pasos 2 a 6 unificados para reconocedor 01001 con flip-flops J-K:

  Estado       | Q2 Q1 Q0 | E | Q2+ Q1+ Q0+ | S | J2 K2 | J1 K1 | J0 K0
  -------------+----------+---+-------------+---+-------+-------+------
  espero 0     | 0  0  0  | 0 |  0   0   1  | 0 |  0  x |  0  x |  1  x
               | 0  0  0  | 1 |  0   0   0  | 0 |  0  x |  0  x |  0  x
  llegó 0      | 0  0  1  | 0 |  0   0   1  | 0 |  0  x |  0  x |  x  0
               | 0  0  1  | 1 |  0   1   0  | 0 |  0  x |  1  x |  x  1
  llegó 01     | 0  1  0  | 0 |  0   1   1  | 0 |  0  x |  x  0 |  1  x
               | 0  1  0  | 1 |  0   0   0  | 0 |  0  x |  x  1 |  0  x
  llegó 010    | 0  1  1  | 0 |  1   0   0  | 0 |  1  x |  x  1 |  x  1
               | 0  1  1  | 1 |  0   0   0  | 0 |  0  x |  x  1 |  x  1
  llegó 0100   | 1  0  0  | 0 |  0   0   1  | 0 |  x  1 |  0  x |  1  x
               | 1  0  0  | 1 |  0   0   0  | 1 |  x  1 |  0  x |  0  x
  no usados    | 101..111 | * |  x   x   x  | x |  x  x |  x  x |  x  x
```

```text
Mapas de Karnaugh completos (filas Q2Q1, columnas Q0E) — Verificados:

  J2:      00  01  11  10         K2: (todos 1 o x)         S:       00  01  11  10
      00 | 0   0   0   0                                        00 | 0   0   0   0
      01 | 0   0   0   1          K2 = 1                        01 | 0   0   0   0
      11 | x   x   x   x                                        11 | x   x   x   x
      10 | x   x   x   x                                        10 | 0   1   x   x
  J2 = Q1·Q0·E'                                             S = Q2·E

  J1:      00  01  11  10         K1:      00  01  11  10
      00 | 0   0   1   0              00 | x   x   x   x
      01 | x   x   x   x              01 | 0   1   1   1
      11 | x   x   x   x              11 | x   x   x   x
      10 | 0   0   x   x              10 | x   x   x   x
  J1 = Q0·E                       K1 = Q0 + E

  J0:      00  01  11  10         K0:      00  01  11  10
      00 | 1   0   x   x              00 | x   x   1   0
      01 | 1   0   x   x              01 | x   x   1   1
      11 | x   x   x   x              11 | x   x   x   x
      10 | 1   0   x   x              10 | x   x   x   x
  J0 = E'                         K0 = Q1 + E

Comparativa con FF D (por qué JK queda más chico):
  Con D: D2 = Q1·Q0·E', D1 = Q1'·Q0·E + Q1·Q0'·E', D0 = Q1'·E' + Q0'·E' (más compuertas).
```

### 1.4 Controlador de ascensor de 3 pisos (`Clase 11 (2022)`) y MEF en código C

En el controlador simplificado de ascensor (`T05_2026_apunte_cap11_circuitos_secuenciales_v5.pdf` págs. PDF 10–14; `Clase 11 (2022)`, `01:11:09–01:41:37`), los estados son los pisos (`PB=00`, `1º=01`, `2º=10`; `11` no existe), las entradas `E1E0` usan la misma codificación para los 3 botones (`11` no existe) y las salidas son motor `M` (`0=OFF`, `1=ON`) y sentido `Sen` (`1=sube`, `0=baja`, `x` cuando `M=0`):

```text
Ecuaciones mínimas del ascensor (2 FF D, reset a clear -> inicia en PB = 00):
  D1  = E1
  D0  = E0                                       (próximo piso = botón apretado)
  M   = Q1'·E1 + Q1·E1' + Q0'·E0 + Q0·E0'        (encendido si piso != botón)
  Sen = Q1'·Q0' + E1                             (sube desde PB o si se pide piso 2º)
```

Cuando la MEF no se implementa en compuertas sino en software (como protocolos TCP, interfaces hombre-máquina o rutinas de interrupción), cada llamada a la función equivale a un flanco del reloj y el estado debe sobrevivir entre llamadas mediante `static` o variable global (`Clase 11 (2022)`, `01:56:42–02:11:03`):

```c
/* Esquema estandar de MEF en C (Clase 11 (2022), 02:01:49-02:11:03) */
void maquina_estados(int entrada, int *salida) {
    static int estado = 0;           /* static: conserva el estado entre invocaciones */
    switch (estado) {                /* 1ro: estado (o entrada si hay muchas entradas) */
        case 0:
            switch (entrada) {       /* 2do: evalua entrada y define salida + proximo */
                case 0: *salida = 0; estado = 1; break;
                case 1: *salida = 0; estado = 0; break;
            }
            break;
        case 1:
            /* ... transiciones restantes ... */
            break;
    }
}
```

---

---

## 2. Conexión arquitectónica: registros, contadores de CPU y Laboratorio 1

> **Siglas de esta sección**
> - **AX / BX / CX / DX**: registros de propósito general de 16 bits del procesador 8086
> - **CE / CLK**: habilitación síncrona del reloj y señal de reloj común
> - **CPU** (*Central Processing Unit*): unidad central de proceso
> - **DI / SI**: registros índice destino y fuente de 16 bits
> - **ES**: registro de segmento extra en 8086
> - **FLAGS**: registro de banderas de estado del procesador
> - **IP / PC** (*Instruction Pointer / Program Counter*): puntero de próxima instrucción
> - **MOAB**: Manejador y Ordenador de Árboles de Búsqueda (proyecto del Laboratorio 1)
> - **UC**: Unidad de Control de la CPU

> **Fuente (análisis integrador propio respaldado en el repositorio):** `2021_parcial_solucion.pdf` (pág. 3, Pregunta 1), `T04_2026_apunte_cap09_memorias_ram_v5.pdf` (págs. PDF 2–4) y `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm` (líneas 54–80).

Todo lo estudiado en este módulo constituye el sustrato físico del procesador que luego se programa en lenguaje ensamblador:

1. **Registros del procesador como bancos de flip-flops D con `CE`:** Cada registro de 16 bits del 8086 (`AX`, `CX`, `DI`, `ES`, `FLAGS`) es físicamente un registro paralelo de 16 flip-flops tipo D sincronizados por el mismo `CLK`, cuya entrada `CE` se activa únicamente en los ciclos en que la instrucción escribe en ese registro (`T04_2026_apunte_cap09_memorias_ram_v5.pdf` pág. PDF 4).
2. **Contadores dentro de la ejecución (`obligatorio.asm`, líneas 57–66):** En la rutina `reiniciarMemoria` del Laboratorio 1, el registro `CX` funciona como un **contador descendente síncrono cargable** (`mov cx, AREA_MEMORIA` realiza carga paralela; `dec cx` + `jnz inicializar_bucle` repite hasta `CX = 0`), mientras `DI` avanza de a `2` (`add di, 2`, equivalente a un contador de paso `+2` como el modo `10` del Taller 5).
3. **El puntero de instrucción (`IP` / `PC`) como contador cargable:** En ejecución secuencial, `IP` avanza sumando el largo de la instrucción; ante un salto (`jmp comienzoWhile`, `je cambiarModo` en `obligatorio.asm` líneas 54, 79), un multiplexor controlado por la UC conmuta la entrada del registro `IP` hacia la dirección destino (carga paralela).
4. **Unidad de Control cableada como MEF:** Tal como establece `2021_parcial_solucion.pdf` (pág. 3, Pregunta 1), una **Unidad de Control cableada** es una máquina secuencial diseñada mediante la metodología de Máquinas de Estado para recorrer las etapas del ciclo de instrucción y generar las señales internas de control (`CE` de registros, `R/W'` de memoria, selección de la unidad aritmético-lógica).

```mermaid
flowchart LR
    CLK["Reloj común CLK"] --> REG["Registros 8086 (FF D con CE)"]
    CLK --> IP["Contador cargable IP / PC"]
    CLK --> UC["UC cableada (MEF secuencial)"]
    UC -->|"Señales CE y saltos"| REG
    UC -->|"Carga paralela o +1"| IP
```

> **Puente con diseño de procesadores (bibliografía complementaria — Bryant & O'Hallaron, CS:APP 3.ª ed., Cap. 4, Sec. 4.3, págs. libro 420–424 / págs. PDF 412–416):**
> En la implementación secuencial `SEQ` del procesador didáctico Y86-64, todo el estado visible al programador (banco de registros, códigos de condición `CC`, `PC` y memoria de datos) está gobernado por un **único reloj síncrono**: durante el período del reloj, la lógica combinacional calcula los nuevos valores (`valE`, `valM`, `valP`), y recién en el **flanco ascendente del reloj** los flip-flops capturan el nuevo estado de forma simultánea, reproduciendo a escala de CPU completa el modelo de circuito secuencial síncrono de la Fig. 1-24 de Morris Mano.

---

## 3. Práctica integrada: Síntesis Secuencial, Taller 5 y Práctico 5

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

### 3.1 Preguntas conceptuales clave de Taller 5 (2026), Práctico 5 (2025) y Parciales (2017–2018)

#### Ejercicio 1 · Taller 5 (2026) — Mealy vs Moore y Secuencial vs Combinatorio
*Origen: `T04_2026_taller_05_secuenciales_y_contadores.pdf` pág. 1; `2026_guia_p2_01_circuitos_secuenciales.pdf` pág. 16.*
- **(a) Diferencias Mealy vs Moore:** En Mealy la salida es `Z = G(X, E)` (depende de estado y entrada, se rotula sobre las flechas `entrada/salida` y es válida en el flanco). En Moore la salida es `Z = G(E)` (depende solo del estado, va dentro del círculo y es estable todo el ciclo).
- **(b) Circuito secuencial vs combinatorio:** En un circuito combinatorio las salidas dependen únicamente del valor actual de las entradas (`Z = f(X)`). En uno secuencial dependen además de la secuencia pasada de entradas (poseen memoria/estado mediante realimentación).

#### Pregunta 4 · Parcial 2017 y Preguntas teóricas (a)–(e) · Práctico 5 (2025)
*Origen: `2017_parcial_solucion.pdf` pág. 2; `T04_2025_practico_05_secuenciales_contadores.pdf` pág. 1.*
- **(a) Sensible al nivel vs sensible al flanco:** El primero responde mientras la señal de control `G` permanezca en `1`; el segundo muestrea únicamente en la transición instantánea `0 → 1` (o `1 → 0`) de `CLK`.
- **(b) ¿Una memoria RAM es secuencial o combinatorio?** Es **secuencial**: al leer una dirección, la salida depende del dato escrito en instantes anteriores (memoriza información en arreglos de flip-flops o capacitores). *(Por contraste, una ROM es combinatoria porque su contenido es fijo y solo depende de la dirección actual, `2016_parcial_solucion.pdf` Pregunta 3).*
- **(d) Latch RS y justificación como circuito secuencial (`Parcial 2017 · Preg. 4`):** Dibujado con dos `NOR` cruzadas (`Q = (R + Q')'`, `Q' = (S + Q)'`), si en `n` las entradas son `R = S = 0`, el circuito admite dos estados estables distintos: si en `n-1` fue `R=0, S=1`, entonces `Q(n)=1`; si fue `R=1, S=0`, entonces `Q(n)=0`. Como la salida con `R=S=0` requiere conocer la historia previa, es secuencial.
- **(e) Señales `reset` (`clear`) y `preset` (`set`):** Son **asincrónicas** (actúan por nivel independientemente del reloj).

#### Pregunta 5 · Parcial 2018 — Entrada `CE` (*Clock Enable*)
*Origen: `2018_parcial_solucion.pdf` pág. 3; `2026_guia_p2_01_circuitos_secuenciales.pdf` pág. 16.*
- **Función de `CE`:** Habilita la escritura en el flip-flop en el flanco de reloj (`CE = 1` carga `D`, `CE = 0` realimenta y conserva `Q`).
- **Por qué no usar lógica combinatoria sobre `CLK`:** Una `AND` entre `CLK` y una señal de activación no perfectamente sincronizada genera **pulsos espurios** (*glitches*) mientras `CLK = 1`, provocando capturas erróneas y desincronizando ese biestable del resto del sistema.

---

### 3.4 Taller 5 (2026) · Ejercicio 2 — Contador de 3 bits multimodo (`m1m0`)

*Origen: `T04_2026_taller_05_secuenciales_y_contadores.pdf` pág. 1; `2026_guia_p2_01_circuitos_secuenciales.pdf` pág. 6 (tablas de verdad y mapas de Karnaugh desarrollados y verificados en Python).*

**Enunciado:** Con FF D, diseñar un contador de 3 bits (`Q2 Q1 Q0`) con: **(a)** cuenta ascendente y reset activo en bajo a `000`; **(b)** modificación para arrancar en `101`; **(c)** entrada de modo `m1m0` (`00`: `+1`; `01`: `-1`; `10`: pares `+2`; `11`: no se utiliza).

- **Parte (a) y (b):**
  - Para cuenta ascendente `+1` de 3 bits (`000→001→...→111→000`), la regla mental y minimización dan: `D0 = Q0'`, `D1 = Q1 ⊕ Q0`, `D2 = Q2 ⊕ (Q1·Q0)`.
  - Reset activo en bajo a `000`: la señal `reset'` va al `clear` de los 3 FF (y sus `set` quedan en `1`).
  - **Parte (b) — Arrancar en `101`:** Conectar `reset'` al **`set`** de `Q2` y `Q0`, y al **`clear`** de `Q1` (dejando en `1` las entradas asíncronas no usadas).
- **Parte (c) — Modo `m1m0`:**

```text
Tabla de verdad completa (entradas m1 m0 Q2 Q1 Q0 -> D2 D1 D0):

  m1m0 = 00 (+1):  Q2Q1Q0 -> D2D1D0        m1m0 = 01 (-1):  Q2Q1Q0 -> D2D1D0
    000 -> 001       100 -> 101              000 -> 111       100 -> 011
    001 -> 010       101 -> 110              001 -> 000       101 -> 100
    010 -> 011       110 -> 111              010 -> 001       110 -> 101
    011 -> 100       111 -> 000              011 -> 010       111 -> 110

  m1m0 = 10 (+2, pares):                   m1m0 = 11 (no usado):
    000 -> 010       100 -> 110              todas las filas -> x x x
    010 -> 100       110 -> 000
    (impares 001,011,101,111 mantienen bit 0; regla general D0=Q0, D1=Q1', D2=Q2⊕Q1;
     conviene forzar reset a 000 o aclarar comportamiento en impares)
```

```text
Mapas de Karnaugh (submapas por m1m0; filas Q2, columnas Q1Q0):

  Para D0:
    m1m0=00 (Q0')      m1m0=01 (Q0')      m1m0=10 (Q0)       m1m0=11 (x)
      00 01 11 10        00 01 11 10        00 01 11 10        00 01 11 10
    0| 1  0  0  1      0| 1  0  0  1      0| 0  1  1  0      0| x  x  x  x
    1| 1  0  0  1      1| 1  0  0  1      1| 0  1  1  0      1| x  x  x  x
    -> D0 = m1'·Q0' + m1·Q0 = Q0 ⊕ m1'

  Para D1:
    m1m0=00 (Q1⊕Q0)    m1m0=01 (Q1⊕Q0')   m1m0=10 (Q1')      m1m0=11 (x)
      00 01 11 10        00 01 11 10        00 01 11 10        00 01 11 10
    0| 0  1  0  1      0| 1  0  1  0      0| 1  1  0  0      0| x  x  x  x
    1| 1  0  1  0      1| 0  1  0  1      1| 1  1  0  0      1| x  x  x  x
    -> D1 = m1·Q1' + m1'·(Q1 ⊕ Q0 ⊕ m0)

  Para D2:
    m1m0=00            m1m0=01            m1m0=10 (Q2⊕Q1)    m1m0=11 (x)
      00 01 11 10        00 01 11 10        00 01 11 10        00 01 11 10
    0| 0  0  1  0      0| 1  0  0  0      0| 0  0  1  1      0| x  x  x  x
    1| 1  1  0  1      1| 0  1  1  1      1| 1  1  0  0      1| x  x  x  x
    -> D2 = m1·(Q2 ⊕ Q1) + m1'·m0'·(Q2 ⊕ Q1·Q0) + m1'·m0·(Q2 ⊕ Q1'·Q0')
```

---

### 3.5 Práctico 5 (2025) · Ejercicios 1 al 7 resueltos

*Origen: `T04_2025_practico_05_secuenciales_contadores.pdf` págs. 1–3 (resoluciones propias verificadas).*

#### Práctico 5 (2025) · Ejercicio 1 — Contador de 4 bits ascendente/descendente (`inc`)
- **Especificación:** Si `inc = 1`, incrementa (`+1`); si `inc = 0`, decrementa (`-1`). Con FF D (`Q3 Q2 Q1 Q0`) y `reset'` al `clear` de los 4 FF:
- **Regla estructural (lógica de acarreo; Taller 5 (2026) · Ej. 2):** En `+1` un bit conmuta cuando todos los menos significativos valen `1`; en `-1` conmuta cuando todos los menos significativos valen `0`:

```text
Ecuaciones del contador 4 bits con entrada inc (verificadas):
  D0 = Q0'
  D1 = inc·(Q1 ⊕ Q0) + inc'·(Q1 ⊕ Q0')         = Q1 ⊕ (Q0 ⊕ inc')
  D2 = Q2 ⊕ (inc·Q1·Q0 + inc'·Q1'·Q0')
  D3 = Q3 ⊕ (inc·Q2·Q1·Q0 + inc'·Q2'·Q1'·Q0')
```

#### Práctico 5 (2025) · Ejercicio 2 — Verificador secuencial de paridad
- **Especificación:** Entrada `E` (1 bit), salida `S = 1` si la cantidad de `1` recibidos hasta el momento (incluyendo el actual) es **par**.
- **Diseño (Mealy, 2 estados `PAR=0` e `IMPAR=1`, 1 FF D `Q`, `reset'` al `clear`):**
  - En `PAR (Q=0)`: si `E=0` sigue `PAR / 1`; si `E=1` pasa a `IMPAR / 0`.
  - En `IMPAR (Q=1)`: si `E=0` sigue `IMPAR / 0`; si `E=1` pasa a `PAR / 1`.
  - **Ecuaciones:** `D = Q ⊕ E`, `S = (Q ⊕ E)' = D'` (si usamos un FF JK con `J = K = E`, queda aún más directo: `Q` conmuta cada vez que `E = 1`, y `S = (Q ⊕ E)'`).

#### Práctico 5 (2025) · Ejercicio 3 — Comparador serial de bits con FF D y `reset` activo en `1`
- **Especificación:** Salida `S = 1` si el bit actual `E` es igual al último bit recibido; `reset` activo en `1` (debe negarse antes de entrar a `clear` o `set`).
- **Diseño Mealy (3 estados para manejar correctamente el primer bit tras reset, o 2 estados si tras reset se asume `0` previo):**
  - *Versión exacta sin suponer bit previo tras reset (3 estados → 2 FF `Q1 Q0`):* `INICIO (00)` (`0 → V0(01)/0`, `1 → V1(10)/0`), `V0 (01)` (`0 → V0/1`, `1 → V1/0`), `V1 (10)` (`0 → V0/0`, `1 → V1/1`). Con `reset` activo en `1`, entra `reset'` al `clear` de ambos FF (arranca en `00`).
  - `D1 = E`, `D0 = E'` (si codificamos `INICIO=00`, `V0=01`, `V1=10`), `S = Q1·E + Q0·E'` (en `00` da `S = 0` garantizado en el primer bit).

#### Práctico 5 (2025) · Ejercicio 4 — Contador Gray de 3 bits con `inc` y `reset` a `000`
- **Secuencia:** `000 → 001 → 011 → 010 → 110 → 111 → 101 → 100 → 000` cuando `inc = 1`; si `inc = 0`, mantiene el estado actual.

```text
Tabla de transiciones (FF D, Q2 Q1 Q0, inc=1 avanza; inc=0 mantiene -> Dn = Qn):
  Q2 Q1 Q0 | inc=0 (D2D1D0) | inc=1 (D2D1D0)
  ---------+----------------+----------------
   0  0  0 |     0 0 0      |     0 0 1
   0  0  1 |     0 0 1      |     0 1 1
   0  1  1 |     0 1 1      |     0 1 0
   0  1  0 |     0 1 0      |     1 1 0
   1  1  0 |     1 1 0      |     1 1 1
   1  1  1 |     1 1 1      |     1 0 1
   1  0  1 |     1 0 1      |     1 0 0
   1  0  0 |     1 0 0      |     0 0 0

Ecuaciones mínimas verificadas (4 variables: inc, Q2, Q1, Q0):
  D2 = inc'·Q2 + inc·Q1·Q0' + inc·Q2·Q0
  D1 = inc'·Q1 + inc·Q2'·Q0 + inc·Q1·Q0'
  D0 = inc'·Q0 + inc·Q2'·Q1' + inc·Q2·Q1
  Reset: línea reset' al clear de los 3 FF D (inicia en 000).
```

#### Práctico 5 (2025) · Ejercicio 5 — Sumador serial de ventana deslizante de 8 bits
- **Especificación:** Suma los 4 bits menos significativos (los 4 más recientes o el nibble bajo de la ventana) a los 4 bits más significativos de los últimos 8 bits recibidos en forma serial (`reset` activo en `1`), entregando 4 bits en paralelo.
- **Arquitectura con bloques constructivos:**
  1. Un **registro de desplazamiento de 8 bits** formado por 8 flip-flops D en cascada (`E → FF0 → FF1 → ... → FF7`), todos con `CLK` común y `reset'` conectado al `clear` de los 8 FF (inicia la ventana en `00000000`).
  2. La salida paralela de los 4 bits más recientes (`Q3 Q2 Q1 Q0`, o `E Q0 Q1 Q2` según se considere instante antes/después del flanco) entra al operando `A[3..0]` de un **sumador combinatorio de 4 bits**, y los 4 bits anteriores (`Q7 Q6 Q5 Q4`) entran al operando `B[3..0]`.

#### Práctico 5 (2025) · Ejercicio 6 — Contador de números primos entre 0 y 15 (`2, 3, 5, 7, 11, 13`)
- **Diseño con 4 FF D (`Q3 Q2 Q1 Q0`):**

```text
Secuencia: 2(0010) -> 3(0011) -> 5(0101) -> 7(0111) -> 11(1011) -> 13(1101) -> 2(0010)
Códigos no usados (0,1,4,6,8,9,10,12,14,15) -> x (don't care)

  Q3 Q2 Q1 Q0 | D3 D2 D1 D0       Mapas de Karnaugh (filas Q3Q2, cols Q1Q0):
  ------------+------------
   0  0  1  0 |  0  0  1  1         D3: 00 01 11 10       D2: 00 01 11 10
   0  0  1  1 |  0  1  0  1         00| x  x  0  0        00| x  x  1  0
   0  1  0  1 |  0  1  1  1         01| x  0  1  x        01| x  1  0  x
   0  1  1  1 |  1  0  1  1         11| x  0  x  x        11| x  0  x  x
   1  0  1  1 |  1  1  0  1         10| x  x  1  x        10| x  x  1  x
   1  1  0  1 |  0  0  1  0
                                    D1: 00 01 11 10       D0: 00 01 11 10
  Ecuaciones mínimas verificadas:   00| x  x  0  1        00| x  x  1  1
    D3 = Q2·Q1 + Q3·Q1              01| x  1  1  x        01| x  1  1  x
    D2 = Q2'·Q0 + Q3'·Q2·Q1'        11| x  1  x  x        11| x  0  x  x
    D1 = Q0' + Q2·Q1' + Q3'·Q2      10| x  x  0  x        10| x  x  1  x
    D0 = Q3' + Q1
  Reset a 0010 (2): reset' al set de Q1, y al clear de Q3, Q2 y Q0.
```

#### Práctico 5 (2025) · Ejercicio 7 — Cronómetro `00:00` a `59:59` con reloj de `1 Hz` y botón `incrementar`
- **Parte (a) — Contadores `0–9` (módulo 10) y `0–5` (módulo 6) con FF D:** *(Nota sobre el enunciado: aunque el texto menciona "0–6", un reloj digital muestra `00..59` segundos/minutos, por lo que el dígito de las decenas cicla de `0` a `5`, es decir módulo 6).*

```text
Contador módulo 10 (0..9, 4 FF D):         Contador módulo 6 (0..5, 3 FF D):
  D3 = Q2·Q1·Q0 + Q3·Q0'                     D2 = Q1·Q0 + Q2·Q0'
  D2 = Q2 ⊕ (Q1·Q0)                          D1 = Q2'·(Q1 ⊕ Q0)
  D1 = Q3'·(Q1 ⊕ Q0)                         D0 = Q0'
  D0 = Q0'                                   Acarreo de salida: TC6 = (Q2·Q0)  [en 5 = 101]
  Acarreo de salida: TC10 = (Q3·Q0) [en 9]
```

- **Parte (b) — Encadenamiento síncrono seguro (usando `CE`, nunca modificando `CLK`):**
  - El reloj `1 Hz` va al `CLK` de los 4 contadores (`S_u`, `S_d`, `M_u`, `M_d`).
  - `CE(S_u) = 1`; `CE(S_d) = TC10(S_u)`; `CE(M_u) = TC10(S_u) · TC6(S_d)`; `CE(M_d) = TC10(S_u) · TC6(S_d) · TC10(M_u)`.
  - El botón `reset` (activo en `0`) va al `clear` de todos los flip-flops (`00:00`).
- **Parte (c) — Botón `inc` (1 minuto por segundo mientras está presionado, congelando segundos):**
  - `CE(S_u) = inc'`, `CE(S_d) = inc' · TC10(S_u)` (si `inc = 1`, los segundos quedan en `0`).
  - `CE(M_u) = inc + (inc' · TC10(S_u) · TC6(S_d))` (si `inc = 1`, avanza 1 minuto por cada flanco de `1 Hz`).
  - `CE(M_d) = CE(M_u) · TC10(M_u)`.

---

---

## 4. Errores frecuentes, trampas de parcial y lista de autoevaluación

> **Siglas de esta sección**
> - **CE / CLK**: habilitación de reloj y señal de reloj común
> - **FF / JK**: flip-flop y tipo J-K
> - **x**: condición indiferente (*don't care*)

> **Fuente (material oficial del curso):** Consolidado de `2026_guia_p2_01_circuitos_secuenciales.pdf` (pág. 17) y correcciones docentes de `Clase 08 (2022)`, `Clase 09 (2022)`, `Clase 10 (2022)` y `Clase 11 (2022)`.

| Error frecuente en parciales | Por qué ocurre / qué pasa | Cómo evitarlo siempre |
|---|---|---|
| Saltear el diagrama de estados | Seguir el apunte `cap11` que dice que es opcional | El Paso 1 es **obligatorio** (`Clase 11 (2022)`) |
| Diseñar con FF D y armar el D con J-K cuando piden J-K | Intentar ahorrar las tablas `J` y `K` | **Prohibido** (`Clase 11 (2022)`): usar tabla de excitación de J-K y aprovechar sus `x` |
| Olvidar las `x` en Karnaugh | Dejar las combinaciones no usadas o imposibles como `0` o ignorarlas | Completar las `2^k` filas totales con `x` en estados/entradas imposibles |
| Minimizar `Qn+1` directo con J-K o T | Confundir diseño en D con diseño en T/JK | Con D coincide (`Dn = Qn+1`); con T o JK hay que usar la tabla de excitación |
| Hacer J-K de memoria sin el Paso 5 | Equivocarse al cruzar `Qn → Qn+1` mentalmente | No saltees la tabla de transiciones (Paso 5) cuando trabajes con J-K |
| Escribir `K·Q'` en la ecuación del J-K | Confundir la compuerta `AND` del dibujo interno con la ecuación | Recordar la fórmula verificada: `Qn+1 = Jn·Q'n + K'n·Qn` (`Clase 08 (2022)`) |
| Usar el término `Q3` en el Gray `0–9` | Copiar el pizarrón que correspondía a la variante `1–10` | En `0–9` usar `Q3·Q0'` en `D0` (`1101 → 0000`) |
| Poner compuertas sobre `CLK` | Habilitar/frenar un registro con `AND(CLK, hab)` | Usar siempre `CE` (multiplexor en `D`) o modificar `T` en contadores T |
| Contar ciclos en `1` en vez de flancos `0 → 1` | Copiar la solución errónea de las notas en `cap11` | Usar 2 estados por valor de cuenta ("espero subida" y "espero bajada") |

### Lista de autoevaluación para el Segundo Parcial 2026

- [ ] Escribo sin mirar las tablas características, ecuaciones y tablas de excitación de `D`, `T` y `J-K`.
- [ ] Explico por qué `R = S = 1` está prohibido en un latch SR y por qué el J-K resuelve ese problema.
- [ ] Convierto cualquier tipo de flip-flop en otro (`D ↔ T ↔ J-K`).
- [ ] Diseño contadores asíncronos con FF T y contadores síncronos de módulo arbitrario con FF D (incluyendo `reset` a un valor inicial específico).
- [ ] Recorro de memoria los 8 pasos de la metodología del curso, sé que el Paso 1 es obligatorio y que con J-K no debo saltear el Paso 5 ni convertir desde D.
- [ ] Traduzco un enunciado real (ascensor, cinta, luces, reconocedor) a un diagrama de Mealy verificando que en cada estado salgan todas las combinaciones posibles de entrada.
- [ ] Armo tablas de verdad en el mismo instante `n`, completo estados inalcanzables y entradas imposibles con `x`, y minimizo correctamente por mapas de Karnaugh.

---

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
| `MaterialEnEVAYOpenFING/Temario/08_Circuitos_Secuenciales/Notas_11_Circuitos_Secuenciales_2026_v5.pdf` | Apunte oficial | Secciones 1, 5, 6, 9 |
| `MaterialEnEVAYOpenFING/OpenFING/Teorico_2022/2022_clase_10_circuitos_secuenciales_3_contadores_ram.md` | Transcripción clase | Portada, Secciones 1, 2, 5, 6, 8, 9 |
| `MaterialEnEVAYOpenFING/OpenFING/Teorico_2022/2022_clase_11_maquinas_de_estado_y_diseno_secuencial.md` | Transcripción clase | Portada, Secciones 3, 6, 8, 9 |
| `MaterialEnEVAYOpenFING/Material_Complementario_No_Oficial/Guia_Segundo_Parcial_2026/2026_guia_p2_01_circuitos_secuenciales.pdf` | Guía previa v2 | Portada, Secciones 1–9, Anexo A |
| `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm` | Proyecto propio | Sección 7 |
| `MaterialEnEVAYOpenFING/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf` | Bibliografía (Cap. 1, Sec. 1-7, págs. 29–37) | Portada, Sección 1 (tablas de excitación y ecuaciones de entrada) |
| `MaterialEnEVAYOpenFING/Bibliografia/Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf` | Bibliografía (Cap. 4, Sec. 4.3, págs. 420–424) | Portada, Sección 2 (actualización síncrona del estado en CPU `SEQ`) |
| `MaterialEnEVAYOpenFING/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` | Bibliografía (8.ª ed.) | Referencia complementaria de organización digital |
