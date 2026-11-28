---
titulo: "13 · Jerarquía de Memoria, Caché, Coherencia y Memoria Virtual"
modulo: "13"
parcial: "2do Parcial"
tema_eva: "Temario/13_Jerarquia_de_Memoria"
estilo: "v2"
estado: "completo"
fecha: "2026-11-25"
fuentes_principales:
  - "Material_Curso/Temario/13_Jerarquia_de_Memoria/Notas_19_Jerarquia_de_Memoria_2026_v4.5.pdf"
  - "Material_Curso/OpenFING/Teorico_2022/2022_clase_20_jerarquia_de_memoria.md"
  - "Material_Curso/OpenFING/Teorico_2014/2014_clase_24_jerarquia_de_memoria.md"
fuentes_complementarias:
  - "Material_Curso/Temario/13_Jerarquia_de_Memoria/Practico11_2026.pdf"
  - "Material_Curso/Temario/13_Jerarquia_de_Memoria/taller11.pdf"
  - "Material_Curso/Temario/13_Jerarquia_de_Memoria/presentacion-practico11.pdf"
  - "Material_Curso/Material_Complementario_No_Oficial/Guia_Segundo_Parcial_2026/2026_guia_p2_07_jerarquia_de_memoria.pdf"
  - "Material_Curso/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf"
  - "Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2011.pdf"
  - "Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2012.pdf"
  - "Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2014.pdf"
  - "Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2015.pdf"
  - "Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2016.pdf"
  - "Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2017.pdf"
  - "Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2018.pdf"
  - "Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2020.pdf"
  - "Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2021.pdf"
  - "Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solSegundoParcial2022.pdf"
  - "Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2024/solSegundoParcialAC2024.pdf"
  - "Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2024/Taller_Preparación_Segundo_Parcial.pdf"
  - "Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2025/solSegundoParcialAC2025.pdf"
  - "Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm"
  - "Material_Curso/Material_Complementario_No_Oficial/Practicos_Resueltos_Estudiantes/Practico_11/Ejercicios Resueltos.pdf"
  - "Material_Curso/Bibliografia/Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf"
  - "Material_Curso/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf"
  - "Material_Curso/Bibliografia/Computer Architecture, Sixth Edition_ A Quantitative Approach ( PDFDrive ).pdf"
---

# 13 · Jerarquía de Memoria, Caché, Coherencia y Memoria Virtual

> **Material de estudio integrado (Estilo v2)** · Arquitectura de Computadoras (Facultad de Ingeniería, UdelaR)
>
> **Cobertura de fuentes:** Apunte teórico oficial Capítulo 19 (`T09_2026_apunte_cap19_jerarquia_memoria_v4.5.pdf`), transcripciones de la Clase 20 (2022) y la Clase 24 (2014), Práctico 11 (2026), Taller 11 (2026), diapositivas del Práctico 11 (2026), parciales anteriores (2011–2025), taller de preparación del segundo parcial (2024), guía previa `2026_guia_p2_07_jerarquia_de_memoria.pdf`, bibliografía de Stallings (8.ª ed., Capítulos 4, 8 y 17) y puente técnico con tu Laboratorio 1 (`obligatorio.asm` y `Laboratorio1/Documentacion/ARQUITECTURA_DEL_PROGRAMA.md`).

## Guía rápida de evaluación en el Segundo Parcial

> **Fuente (guía previa y Clase 20 (2022)):** Paráfrasis esquemática de `2026_guia_p2_07_jerarquia_de_memoria.pdf` (pág. 1) y `T09_2022_clase_20_jerarquia_de_memoria.md` (`p017`, `01:20:41–01:25:40`).

| Qué suele evaluarse en el segundo parcial | Dónde está en esta guía |
|---|---|
| Brecha procesador–memoria, tecnologías estática frente a dinámica, pirámide y principio de localidad | Sección 1 |
| Aciertos, fallos, tiempo promedio de acceso, entrelazado de bancos y armado modular | Sección 2 |
| División de una dirección en etiqueta, línea o conjunto y desplazamiento en las tres correspondencias | Sección 3 |
| Reconstrucción de tamaño y organización de caché a partir de los campos de dirección | Secciones 3 y 7 |
| Políticas de reemplazo y políticas de escritura (lectura y reemplazo paso a paso) | Sección 4 |
| Coherencia de caché ante acceso directo a memoria y multiprocesadores (espionaje de bus y protocolo de estados) | Sección 5 |
| Memoria virtual, paginación, tabla de páginas, fallos de página y búfer de traducción anticipada con caché | Sección 6 |
| Ejercicios completos de Taller 11, Práctico 11, diapositivas y parciales (2011–2025) | Sección 7 |
| Errores frecuentes de parcial y lista de autoevaluación | Sección 8 |

| Qué te entregan en el parcial | Qué debés dominar sin mirar |
|---|---|
| No se entrega formulario de caché ni de memoria. | Partir una dirección en etiqueta, línea o conjunto y desplazamiento, y hacer el camino inverso. |
| No está permitido llevar calculadora ni apuntes personales. | Calcular potencias de 2, tasa de aciertos y tiempo promedio de acceso manualmente. |
| Se evalúan preguntas conceptuales de diseño y coherencia. | Describir lectura/escritura paso a paso, principio de localidad en código y coherencia en bus compartido. |

---

## 1. Brecha procesador–memoria (*Memory Wall*), pirámide jerárquica y principio de localidad

> **Siglas de esta sección**
> - **ABB**: Árbol Binario de Búsqueda
> - **B / KB / MB / GB / TB**: byte (`8` bits) / kilobyte (`2^10 B`) / megabyte (`2^20 B`) / gigabyte (`2^30 B`) / terabyte (`2^40 B`)
> - **CAS / RAS** (*Column Address Strobe / Row Address Strobe*): señales de selección de columna y fila en memoria dinámica
> - **CPU** (*Central Processing Unit*): unidad central de proceso
> - **DRAM** (*Dynamic Random Access Memory*): memoria dinámica (`1` transistor + `1` capacitor por bit)
> - **ES** (*Extra Segment*): registro de segmento extra en `8086` (`7000h` en Lab 1)
> - **L1 / L2 / L3**: niveles `1`, `2` y `3` de memoria caché
> - **MOAB**: Manejador y Ordenador de Árboles de Búsqueda (Laboratorio 1, 2023)
> - **RAM** (*Random Access Memory*): memoria principal de acceso aleatorio
> - **SI / DI** (*Source Index / Destination Index*): registros índice de `16` bits en `8086`
> - **SRAM** (*Static Random Access Memory*): memoria estática basada en biestables (~`6` transistores por bit)
> - **ms / ns**: milisegundo (`10^-3 s`) / nanosegundo (`10^-9 s`)

> **Fuente (apunte oficial y clases):** Basado en `T09_2026_apunte_cap19_jerarquia_memoria_v4.5.pdf` (págs. PDF 2–4), `T09_2022_clase_20_jerarquia_de_memoria.md` (`p001`–`p007`, `00:00:01–00:35:12`), `T09_2014_clase_24_jerarquia_de_memoria.md` (`p001`–`p006`, `00:00:00–00:30:18`) y `2026_guia_p2_07_jerarquia_de_memoria.pdf` (págs. 1–3).

### La brecha procesador–memoria (*Memory Wall*) y comparación `SRAM` frente a `DRAM`

- Hasta la década de `1990`, las frecuencias de la lógica del procesador y de las memorias principales eran comparables (`T09_2026_apunte_cap19_jerarquia_memoria_v4.5.pdf`, pág. PDF 3).
- Desde entonces, la frecuencia de la lógica creció mucho más rápido que la velocidad de la `DRAM`. Aunque en los últimos años la frecuencia del reloj dejó de escalar por límites físicos de disipación, la brecha entre la latencia de cálculo y la de acceso a `RAM` obliga a interponer múltiples niveles de memoria caché (`L1`, `L2` y `L3`).
- Construir toda la memoria principal con `SRAM` daría gran velocidad, pero es **económicamente inviable** por densidad de transistores y costo por bit (`Clase 20 (2022)`, `p002`, `00:05:05–00:10:08`).

| Característica | `SRAM` (estática) | `DRAM` (dinámica) | Consecuencia de diseño |
|---|---|---|---|
| Celda elemental | Biestable (*flip-flop*), ~`6` transistores por bit | `1` capacitor + `1` transistor por bit | `DRAM` logra densidad ~`6` veces mayor |
| Retención de carga | Estable mientras tenga alimentación | El capacitor se descarga: requiere **refresco** periódico | `DRAM` necesita circuitos de refresco y tiempos de recuperación |
| Direccionamiento | Dirección completa presentada de una vez | Multiplexado en dos tiempos: fila (`RAS`) y columna (`CAS`) | `DRAM` es intrínsecamente más lenta por protocolo y capacitancia |
| Costo por bit | Muy alto (miles de veces mayor por volumen) | Bajo (memoria masiva económica) | `SRAM` en registros/cachés; `DRAM` en memoria principal |

### Pirámide jerárquica de memoria y actores que la administran

```mermaid
flowchart TB
    REG["1. Registros CPU: ~1-10 ns | decenas-cientos B | SRAM/latch | Gestiona: Compilador"]
    L1["2. Cache L1: ~1-2 ns | decenas KB por nucleo | SRAM on-chip | Gestiona: Hardware"]
    L2["3. Cache L2: ~10 ns | cientos KB - MB por nucleo | SRAM on-chip | Gestiona: Hardware"]
    L3["4. Cache L3: ~10-50 ns | MB compartidos | SRAM | Gestiona: Hardware"]
    RAM["5. Memoria Principal: ~100 ns | GB - decenas GB | DRAM | Gestiona: SO y hardware"]
    SEC["6. Memoria Secundaria: ~10 ms disco / flash | cientos GB - TB | Gestiona: SO o programador"]
    TER["7. Memoria Terciaria: ~1-100 s | cientos TB | Cinta magnetica | Gestiona: Archivo/operador"]
    REG --> L1 --> L2 --> L3 --> RAM --> SEC --> TER
```

- **Regla de oro de la pirámide (`Clase 20 (2022)`, `p004`; `Clase 24 (2014)`, `p002`–`p003`):** al bajar un nivel aumentan la capacidad y el tiempo de acceso (saltos de varios órdenes de magnitud), mientras cae drásticamente el costo por byte.
- **Transparencia:** la frontera entre caché y memoria principal la administra exclusivamente el **hardware** (controlador de caché); es **transparente** para el programador, incluso en ensamblador. En cambio, la frontera registros–memoria depende del compilador (o programador de bajo nivel), y memoria–disco del sistema operativo (paginación / memoria virtual) o del programador (archivos).

### El principio de localidad (*Parcial 2025 · Pregunta 1*)

> **Fuente:** Letra y solución oficial de `2025_parcial_2_solucion.pdf` (págs. PDF 1 y 3), `T09_2026_apunte_cap19_jerarquia_memoria_v4.5.pdf` (págs. PDF 3–4) y `Clase 20 (2022)` (`p006`–`p007`, `00:25:11–00:35:12`).

- **Definición general:** los programas acceden a una porción relativamente reducida de su espacio de direcciones en un lapso de tiempo dado.
- **Localidad temporal:** si una posición de memoria es referenciada en un instante, es muy probable que vuelva a ser referenciada en el futuro cercano (por ejemplo, acumuladores, índices de bucles e instrucciones repetidas dentro de un lazo). Se aprovecha **manteniendo copias recientes en los niveles altos** de la jerarquía.
- **Localidad espacial:** si una posición es referenciada, es muy probable que pronto se acceda a posiciones con direcciones cercanas (por ejemplo, recorrer un arreglo secuencialmente o ejecutar instrucciones contiguas). Se aprovecha **transfiriendo bloques contiguos** de múltiples palabras desde el nivel inferior hacia la caché.

```c
// Ejemplo oficial (Segundo Parcial 2025 · Pregunta 1b, pág. PDF 3)
int sumvec(int v[N]) {
    int i, sum = 0;
    for (i = 0; i < N; i++)
        sum += v[i];
    return sum;
}
```

| Elemento del programa | Localidad temporal | Localidad espacial | Justificación verificada (`2025_parcial_2_solucion.pdf`, pág. PDF 3) |
|---|---|---|---|
| Variables `sum` e `i` | **Sí** | — | Se leen y actualizan en cada iteración del bucle |
| Elementos `v[i]` | **No** (pobre) | **Sí** | Cada posición se lee una sola vez, pero de forma contigua en memoria |
| Instrucciones del bucle `for` | **Sí** | **Sí** | Son consecutivas en memoria (espacial) y se repiten en cada vuelta (temporal) |

- **Advertencia de `Clase 20 (2022)` (`p007`, `00:30:12–00:35:12`):** si un bucle se desenrolla completamente en código lineal sin saltos atrás, desaparece la localidad temporal de las instrucciones (se ejecutan una sola vez de corrido), aunque siga habiendo localidad espacial secuencial.

### Puente directo con Laboratorio 1 (`MOAB`): arreglo estático (`+2 B`) frente a nodos dinámicos (`+6 B`)

> **Fuente (análisis propio sobre Lab 1):** `Laboratorio1/Documentacion/ARQUITECTURA_DEL_PROGRAMA.md` (líneas 49–69) y `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm` (líneas 57–67, 203–206, 232–237 y 442–449).

En `obligatorio.asm`, ambos modos operan sobre un área fija de `AREA_MEMORIA = 4096 B` dentro del segmento `ES = 7000h`, pero su huella espacial en una caché hipotética es muy distinta:

| Aspecto de memoria en `MOAB` | Modo 0 — Estático (`+2 B`) | Modo 1 — Dinámico (`+6 B`) | Impacto en jerarquía de memoria y caché |
|---|---|---|---|
| Tamaño por nodo | `2 B` (`1` palabra Ca2, sin punteros) | `6 B` (`valor` en `+0`, `izq` en `+2`, `der` en `+4`) | En estático caben `3` veces más nodos por línea de caché (`32` vs `10` en `64 B`) |
| Ubicación física de hijos | `izq = 2*SI + 2`, `der = 2*SI + 4` | Asignación secuencial en orden de inserción (`DI += 6`) | Al bajar niveles profundos, el estático **duplica el índice** (salta lejos en memoria); un árbol desequilibrado desperdicia huecos `VACIO` (`0x8000`) |
| Capacidad en `4096 B` | `2048` posiciones (`11` niveles completos) | `floor(4096 / 6) = 682` nodos útiles (`[0..4086]`) | En un recorrido `imprimirMemoria` secuencial (`SI/DI` lineal), ambos tienen localidad espacial máxima |
| Costo de acceso en `obligatorio.asm` | `shl si, 1` + `add si, 2/4` | Suma repetida `ref * 6` (`mov` + `5` `add`) | El modo dinámico compacta nodos dispersos si se insertaron en orden de recorrido, pero triplica el volumen transferido por nodo |

*(Observación verificada en `Laboratorio1/Documentacion/ARQUITECTURA_DEL_PROGRAMA.md` líneas 44–45: `reiniciarMemoria` ejecuta `mov cx, 4096` avanzando `add di, 2`, por lo que inicializa `8192 B` secuenciales desde `ES:0000h`; en una caché aprovecharía al máximo la localidad espacial de escritura secuencial).*

---

## 2. Métricas de rendimiento: *hit*, *miss*, `AMAT` y entrelazado de memoria principal

> **Siglas de esta sección**
> - **AMAT** (*Average Memory Access Time*): tiempo promedio de acceso a memoria (`Tprom`)
> - **CS** (*Chip Select*): señal de habilitación lógica de un chip de memoria
> - **DRAM** (*Dynamic Random Access Memory*): memoria dinámica
> - **h**: *hit rate* (tasa de aciertos, fracción `0..1`)
> - **T_acceso / T_recup / T_ciclo**: tiempos de acceso, recuperación y ciclo completo de memoria

> **Fuente (apunte oficial, clases y guía previa):** `T09_2026_apunte_cap19_jerarquia_memoria_v4.5.pdf` (págs. PDF 4–7), `T09_2022_clase_20_jerarquia_de_memoria.md` (`p007`–`p010`, `00:30:12–00:50:26`), `T09_2014_clase_24_jerarquia_de_memoria.md` (`p006`–`p012`, `00:25:17–01:00:38`) y `2026_guia_p2_07_jerarquia_de_memoria.pdf` (págs. 3 y 10).

### Terminología básica y fórmula de `AMAT`

| Término | Definición oficial (`T09_2026_apunte_cap19`, págs. PDF 4–5) | Relación matemática |
|---|---|---|
| **Hit** (acierto) | El dato buscado se encuentra en el nivel de jerarquía consultado | Se responde con latencia `Hit Time` |
| **Miss** (fallo) | El dato no está en ese nivel; debe traerse el bloque desde el nivel inferior | Agrega latencia `Miss Penalty` |
| **Hit Rate (`h`)** | Fracción de accesos totales que encuentran el dato en el nivel | `h = hits / accesos_totales` |
| **Miss Rate (`1 - h`)** | Fracción de accesos que fallan en el nivel | `Miss Rate = 1 - Hit Rate` |
| **Hit Time** | Tiempo de acceso al nivel rápido (incluye determinar si hubo acierto) | Mucho menor que `Miss Penalty` |
| **Miss Penalty** | Tiempo adicional necesario para traer el bloque del nivel inferior | `Hit Time << Miss Penalty` |

```text
Fórmula principal (T09_2026_apunte_cap19 pág. PDF 5):
  AMAT = Hit Time + Miss Rate * Miss Penalty

Variante cuando la letra da el tiempo total del fallo (t_miss = Hit Time + Miss Penalty):
  AMAT = h * t_hit + (1 - h) * t_miss

Ejemplo de sensibilidad (caché 10 ns, miss penalty 100 ns):
  Con h = 95 % -> AMAT = 10 + 0,05 * 100 = 15 ns  ; solo 1,5x el tiempo de la caché
  Con h = 80 % -> AMAT = 10 + 0,20 * 100 = 30 ns  ; se duplica al caer h de 95 % a 80 %
```

- **Por qué importa cada punto porcentual (`Clase 24 (2014)`, `p008`, `00:35:24–00:40:25`):** como `Miss Penalty` suele ser `10` o más veces mayor que `Hit Time`, la ganancia en `AMAT` proviene casi siempre de reducir el `Miss Rate` (subir `h`), buscando un punto de compromiso donde no se dispare el costo.

### Tiempos de memoria principal, tasa de transferencia y entrelazado de bancos

- **Tiempo de acceso:** desde que la dirección es estable en los pines hasta que el dato es confiable en la salida.
- **Tiempo de recuperación:** intervalo necesario para que el chip de memoria (especialmente `DRAM`) restablezca cargas internas antes de aceptar otro acceso.
- **Tiempo de ciclo:** tiempo mínimo entre el inicio de dos accesos consecutivos al mismo chip (`Tiempo de ciclo = Tiempo de acceso + Tiempo de recuperación`).
- **Dos formas de elevar la tasa de transferencia (`T09_2026_apunte_cap19`, págs. PDF 5–7):**
  1. **Aumentar el ancho de palabra:** transferir más bits por acceso simultáneo.
  2. **Entrelazado (*interleaved memory*):** dividir la memoria en bancos independientes ubicando **direcciones contiguas en bancos distintos** (por ejemplo, pares en Banco 0 e impares en Banco 1). Mientras un banco transita su tiempo de recuperación, la `CPU` ya accede al siguiente banco aprovechando la localidad espacial.

```text
Ejemplo 1 (2 bancos, T_recuperacion = T_acceso):
  Ciclo = T_acceso + T_recuperacion = 2 * T_acceso
  t:       | 0..T  | T..2T | 2T..3T | 3T..4T |
  Banco 0: | acc 0 | recup | acc 2  | recup  |
  Banco 1: | libre | acc 1 | recup  | acc 3  |
  Resultado: se entrega 1 palabra cada T_acceso (el tiempo de recuperación queda oculto).

Ejemplo 2 (T09_2026_apunte_cap19 pág. PDF 7, T_recuperacion = 3 * T_acceso):
  T_ciclo = T_acceso + 3 * T_acceso = 4 * T_acceso
  Bancos mínimos para flujo continuo = T_ciclo / T_acceso = 4 bancos independientes.
```

### Construcción modular de bancos de memoria `RAM` (`T09_2026_apunte_cap19` + `2026_guia_p2_07` pág. 10)

> **Fuente:** Esquema clásico de clase y notas (`Clase 20 (2022)`, `2026_guia_p2_07_jerarquia_de_memoria.pdf` pág. 10), integrado con `Material_Curso/Temario/06_Memorias/Notas_09_Memorias_RAM_2026_v5.pdf` (bancos de memoria).

```text
Objetivo: armar banco de 8K x 8 bits usando chips de 2K x 8 bits.
  Cantidad de chips     = 8K / 2K = 4 chips         ; igual ancho (8 b), 4x posiciones
  Líneas de dirección   = log2(8K) = 13 (A12..A0)
  Dirección por chip    = log2(2K) = 11 (A10..A0)   ; se conectan en paralelo a los 4 chips
  Bits de selección     = 13 - 11 = 2   (A12, A11)  ; entran a un decodificador 2 -> 4

  A12 A11  -> Decodificador 2->4 -> activa CS del chip correspondiente:
    0   0  -> Chip #0 : 0000h .. 07FFh  (2048 posiciones)
    0   1  -> Chip #1 : 0800h .. 0FFFh
    1   0  -> Chip #2 : 1000h .. 17FFh
    1   1  -> Chip #3 : 1800h .. 1FFFh

Caso alternativo (ensanchar palabra): armar 2K x 16 bits con chips de 2K x 8 bits:
  Se colocan 2 chips en paralelo compartiendo A10..A0 y la misma señal CS;
  el chip bajo aporta D7..D0 y el chip alto aporta D15..D8.
```

---

## 3. Organización de la memoria caché y funciones de correspondencia (mapeo)

> **Siglas de esta sección**
> - **BYTE**: campo de bits menos significativos que selecciona el byte dentro de la línea
> - **CAM** (*Content-Addressable Memory*): memoria asociativa direccionada por contenido
> - **D**: bit *dirty* (indica si la línea fue modificada y difiere de memoria principal)
> - **LÍNEA**: campo intermedio de dirección en correspondencia directa
> - **mod**: operación módulo (resto de la división entera)
> - **SET**: campo intermedio que selecciona el conjunto en correspondencia asociativa por conjuntos
> - **TAG**: etiqueta formada por los bits altos de dirección que identifica al bloque alojado
> - **V**: bit de validez (indica que la línea contiene un bloque válido cargado)

> **Fuente (apunte oficial y clases):** `T09_2026_apunte_cap19_jerarquia_memoria_v4.5.pdf` (págs. PDF 8–17), `T09_2022_clase_20_jerarquia_de_memoria.md` (`p011`–`p023`, `00:50:26–01:56:11`), `T09_2014_clase_24_jerarquia_de_memoria.md` (`p013`–`p026`, `01:00:38–02:06:13`) y `2026_guia_p2_07_jerarquia_de_memoria.pdf` (págs. 4–8).

### Principio de funcionamiento y las cinco decisiones de diseño

- **Unidad de transferencia:** entre `CPU` y caché viajan **palabras** (o bytes según la instrucción); entre caché y memoria principal viajan **bloques** de $k$ bytes contiguos (para explotar la localidad espacial). En la caché, cada bloque se almacena en una **línea** junto con su `TAG` y bits de control (`V`, `D`, bits de sustitución).
- **Capacidad útil de la caché:** se calcula únicamente con los datos almacenados; **no** incluye los bits de `TAG` ni los de control (`Clase 20 (2022)`, `p020`, `01:35:45–01:40:52`).

```text
Fórmula fundamental:
  Tamaño de la caché = Cantidad de líneas * Tamaño de línea

Ejemplo de Clase 20 (2022) (p020):
  32K líneas de 8 B = 2^15 * 2^3 B = 2^18 B = 256 KB
```

| Decisión de diseño | Opciones principales | Compromiso técnico (`T09_2026_apunte_cap19`, págs. PDF 10–11) |
|---|---|---|
| **1. Tamaño total** | `L1` decenas KB, `L2` cientos KB–MB, `L3` MB | Subir tamaño mejora el *hit rate* pero con rendimientos decrecientes y alto costo/área en chip |
| **2. Correspondencia** | Directa, completamente asociativa, por conjuntos ($k$ vías) | Compromiso entre cantidad de comparadores en paralelo y reducción de fallos por conflicto |
| **3. Sustitución** | `LRU`, `FIFO`, `LFU`, aleatoria | Solo aplica cuando un bloque tiene $> 1$ lugar posible (no en correspondencia directa) |
| **4. Escritura** | *Write-through*, *write-back* | Velocidad de escritura y tráfico al bus frente a complejidad de coherencia y reemplazo |
| **5. Tamaño de bloque/línea** | Típicamente `4` a `128 B` (`32–64 B` hoy) | Más grande aprovecha localidad espacial, pero reduce la cantidad de líneas y trae bytes inútiles |

### Comparación de las tres funciones de correspondencia (mapeo)

| Tipo de mapeo | Vías ($k$) | Dónde puede ir el bloque $B$ | División de dirección | Comparadores | Ventaja / Desventaja |
|---|---|---|---|---|---|
| **Directa** | $k = 1$ | Única línea: $B \bmod L$ | `TAG \| LÍNEA \| BYTE` | `1` comparador | Simple y rápida; sufre conflictos si dos bloques compiten por la misma línea |
| **Completamente asociativa** | $k = L$ | Cualquier línea libre de la caché | `TAG \| BYTE` (sin `LÍNEA`/`SET`) | $L$ comparadores (`CAM`) | Cero conflictos mientras haya espacio; hardware costoso e inviable en cachés grandes |
| **Por conjuntos de $k$ vías** | $1 < k < L$ | Cualquier vía del conjunto $B \bmod C$ | `TAG \| SET \| BYTE` | $k$ comparadores en paralelo | Equilibrio óptimo (`2`, `4`, `6` u `8` vías); reduce conflictos a bajo costo |

*(Donde $L$ = cantidad total de líneas y $C = L / k$ = cantidad de conjuntos. Como destaca `Clase 20 (2022)` `p023`, la asociativa por conjuntos generaliza las otras dos: con $k = 1$ es directa y con $k = L$ es completamente asociativa).*

### Arquitectura interna de una caché asociativa por conjuntos de 4 vías (*Práctico 11 · Ej. 4a*)

> **Fuente:** Diagrama arquitectónico basado en `T09_2026_apunte_cap19_jerarquia_memoria_v4.5.pdf` (págs. PDF 15–17) y `T09_2026_practico_11_jerarquia_memoria.pdf` (pág. 2, Ej. 4a).

```mermaid
flowchart LR
    DIR["Direccion Fisica: TAG | SET | BYTE"] -->|"Bits SET"| DEC["Decodificador de Conjunto (elige 1 de C conjuntos)"]
    DIR -->|"Bits TAG"| CMP["k comparadores en paralelo (4 vias)"]
    DIR -->|"Bits BYTE"| MUXB["Selector de Byte/Palabra"]
    DEC --> V0["Via 0: V | TAG | Datos"]
    DEC --> V1["Via 1: V | TAG | Datos"]
    DEC --> V2["Via 2: V | TAG | Datos"]
    DEC --> V3["Via 3: V | TAG | Datos"]
    V0 -->|"V y TAG0"| CMP
    V1 -->|"V y TAG1"| CMP
    V2 -->|"V y TAG2"| CMP
    V3 -->|"V y TAG3"| CMP
    CMP -->|"Hit en via j"| OR["Logica Hit / Miss"]
    V0 -->|"Bloque"| MUXV["Multiplexor de Via ganadora"]
    V1 -->|"Bloque"| MUXV
    V2 -->|"Bloque"| MUXV
    V3 -->|"Bloque"| MUXV
    CMP -->|"Selecciona via j"| MUXV
    MUXV --> MUXB
    MUXB -->|"Palabra a CPU"| CPU["CPU"]
```

### Receta general de partición de bits y ejemplo clásico del `8086`

> **Fuente:** `T09_2026_apunte_cap19_jerarquia_memoria_v4.5.pdf` (págs. PDF 11–16), `Clase 20 (2022)` (`p016`–`p022`, `01:15:35–01:50:55`) y `2026_guia_p2_07_jerarquia_de_memoria.pdf` (págs. 5–7).

```text
Receta paso a paso (dirección de N bits, caché de T bytes, líneas de B bytes, k vías):
  1. BYTE      = log2(B)                 ; bits para elegir 1 byte dentro de la línea
  2. Líneas L  = T / B                   ; cantidad total de líneas de datos en la caché
  3. Conjuntos = L / k                   ; en directa k=1 -> C=L; en asociativa k=L -> C=1
  4. LÍNEA/SET = log2(Conjuntos)         ; en completamente asociativa son 0 bits
  5. TAG       = N - (LÍNEA/SET) - BYTE  ; bits más significativos restantes

Ejemplo de Clase 20 (2022) ("fue pregunta del parcial"):
  CPU 8086 (N = 20 bits, 1 MB), caché directa de 64 KB, líneas de 4 B:
    BYTE  = log2(4) = 2 bits
    L     = 64 KB / 4 B = 2^16 / 2^2 = 2^14 = 16K líneas
    LÍNEA = log2(2^14) = 14 bits
    TAG   = 20 - 14 - 2 = 4 bits

  Misma caché en 2 vías (dos directas de 32 KB en paralelo):
    Conjuntos = 16K / 2 = 8K = 2^13  =>  SET = 13 bits, TAG = 20 - 13 - 2 = 5 bits
    (Regla de control: duplicar vías divide conjuntos por 2 -> SET pierde 1 bit y TAG gana 1).
```

### Trazado completo en binario/hexadecimal: dirección `0x16339C` (`T09_2026_apunte_cap19`)

> **Fuente:** Datos del ejemplo base de `T09_2026_apunte_cap19_jerarquia_memoria_v4.5.pdf` (págs. PDF 11–16: memoria `16 MB` = `24` bits, caché `64 KB`, línea `4 B`) y trazado de `2026_guia_p2_07_jerarquia_de_memoria.pdf` (pág. 7).

```text
Parámetros: dir = 24 bits | caché = 64 KB (2^16 B) | línea = 4 B (2^2 B) => L = 2^14 líneas

Descomposición binaria de 0x16339C:
  Hex     :    1    6    3    3    9    C
  Binario : 0001 0110 0011 0011 1001 1100
  Bits    : 23..20 19..16 15..12 11..8 7..4 3..0

1) Directa -> TAG (8 bits: 23..16) | LÍNEA (14 bits: 15..2) | BYTE (2 bits: 1..0)
   0001 0110 | 0011 0011 1001 11 | 00
   TAG   = 0001 0110b         = 0x16
   LÍNEA = 00 1100 1110 0111b = 0x0CE7  (línea única posible)
   BYTE  = 00b                = 0

2) Completamente Asociativa -> TAG (22 bits: 23..2) | BYTE (2 bits: 1..0)
   0001 0110 0011 0011 1001 11 | 00
   TAG   = 0x16339C >> 2      = 0x058CE7  (se busca en las 16K líneas en paralelo)
   BYTE  = 00b                = 0

3) Por conjuntos de 2 vías -> TAG (9 bits: 23..15) | SET (13 bits: 14..2) | BYTE (2 bits)
   0001 0110 0 | 011 0011 1001 11 | 00
   TAG   = 0 0010 1100b       = 0x02C
   SET   = 0 1100 1110 0111b  = 0x0CE7  (vía 0 o vía 1 del conjunto 0x0CE7)
   BYTE  = 00b                = 0
```

### ¿Por qué el `TAG` va en los bits altos y no como `LÍNEA | TAG | BYTE`? (*Parciales 2012 y 2017*)

> **Fuente:** `2017_parcial_solucion.pdf` (pág. PDF 1, Pregunta 3) y `2012_parcial_solucion.pdf` (págs. PDF 1 y 3, Pregunta 2b).

- Si se colocara `LÍNEA` en los bits más significativos (`LÍNEA | TAG | BYTE`), **bloques contiguos de memoria** compartirían los mismos bits altos y caerían todos en la **misma línea**, desalojándose unos a otros continuamente justo cuando el programa recorre memoria secuencial (destruyendo la localidad espacial).
- Al ubicar `TAG` en los bits altos y `LÍNEA`/`SET` en los bits intermedios, bloques contiguos difieren en el campo `LÍNEA`/`SET` y ocupan **líneas consecutivas distintas** de la caché, permitiendo que una región completa contigua conviva sin conflictos.

### Demostración de reducción de conflictos: Directa frente a `2` vías (caché de `4` líneas)

> **Fuente:** Ejemplo ilustrativo de `2026_guia_p2_07_jerarquia_de_memoria.pdf` (pág. 6) y respuesta conceptual de `2011_parcial_solucion.pdf` (pág. PDF 5, Pregunta 4).

```text
Caché de 4 líneas. Secuencia de bloques pedidos: 0, 4, 0, 4, 1 (0 y 4 son múltiplos de 4).

Acceso   Directa (línea = B mod 4)               2 vías (2 conjuntos, set = B mod 2)
------   -------------------------------------   ------------------------------------------
Bloque 0 -> línea 0 (vacía)         -> MISS      -> set 0, vía 0 (vacía)             -> MISS
Bloque 4 -> línea 0 (desaloja al 0) -> MISS      -> set 0, vía 1 (convive con 0)     -> MISS
Bloque 0 -> línea 0 (desaloja al 4) -> MISS      -> set 0, vía 0 (¡sigue presente!)  -> HIT
Bloque 4 -> línea 0 (desaloja al 0) -> MISS      -> set 0, vía 1 (¡sigue presente!)  -> HIT
Bloque 1 -> línea 1 (vacía)         -> MISS      -> set 1, vía 0 (vacía)             -> MISS

Hit rate: Directa = 0/5 = 0 %   vs.   2 vías = 2/5 = 40 % (elimina el conflicto entre 0 y 4).
```

---

## 4. Políticas de reemplazo y políticas de escritura (lectura y escritura paso a paso)

> **Siglas de esta sección**
> - **D**: bit *dirty* (línea modificada respecto a memoria principal)
> - **FIFO** (*First In, First Out*): primero en entrar, primero en salir
> - **LFU** (*Least Frequently Used*): el usado con menor frecuencia
> - **LRU** (*Least Recently Used*): el usado hace más tiempo (menos recientemente usado)
> - **NWA / WA** (*No-Write-Allocate / Write-Allocate*): políticas ante fallo de escritura
> - **V**: bit de validez de la línea
> - **WB / WT** (*Write-Back / Write-Through*): políticas de escritura diferida e inmediata

> **Fuente (apunte oficial, clases, Stallings y Parcial 2024):** `T09_2026_apunte_cap19_jerarquia_memoria_v4.5.pdf` (págs. PDF 11 y 17), `T09_2022_clase_20_jerarquia_de_memoria.md` (`p014`–`p015`, `p023`–`p024`), `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Sec. 4.3, págs. libro 136–137 / PDF 159–160) y `2024_parcial_2_solucion.pdf` (págs. PDF 1 y 5, Pregunta 3).

### Algoritmos de sustitución (reemplazo)

En correspondencia directa no existe algoritmo de sustitución (cada bloque tiene una única línea asignada). En cachés completamente asociativas y asociativas por conjuntos, al llenarse todas las vías disponibles de un conjunto, el hardware debe elegir una víctima en tiempo de ciclo de reloj:

| Algoritmo | Criterio de víctima | Implementación típica en hardware | Comportamiento |
|---|---|---|---|
| **`LRU`** | Bloque accedido **hace más tiempo** | En `2` vías: `1` bit de uso por conjunto (se pone en `1` la vía recién accedida y en `0` la otra). En $k$ vías: lista/matriz de antigüedad | Excelente aprovechamiento de localidad temporal; estándar más usado |
| **`FIFO`** | Bloque que **entró primero** a la caché | Puntero circular (*round-robin*) por conjunto que avanza en cada reemplazo | Simple; puede desalojar un bloque muy usado solo por haber llegado antes |
| **`LFU`** | Bloque con **menos accesos** acumulados | Contador de accesos por línea (se reemplaza el de menor cuenta) | Puede retener bloques muy usados en el pasado aunque ya no se usen |
| **Aleatoria** | Selección pseudoaleatoria | Contador de alta frecuencia o bits variables del bus módulo $k$ | Rinde sorprendentemente cerca de `LRU` con hardware mínimo |

### Políticas de escritura en *hit* y en *miss*

- **Políticas en *hit* de escritura (oficial del curso, `T09_2026_apunte_cap19` pág. PDF 11; `Clase 20 (2022)` `p014`–`p015`):**
  - **`Write-Through` (escritura inmediata):** actualiza simultáneamente la caché y la memoria principal. La memoria siempre queda consistente, pero cada escritura paga la latencia de memoria principal y consume ancho de banda del bus. Al reemplazar una línea, nunca hace falta volcarla a memoria.
  - **`Write-Back` (escritura diferida):** actualiza únicamente la caché y enciende el bit **`D = 1`** (*dirty*). La memoria queda temporalmente desactualizada; recién cuando una línea con `D = 1` es desalojada por un reemplazo, primero se copia el bloque completo a memoria principal y luego se trae el bloque nuevo. Varias escrituras al mismo bloque generan una única transferencia de vuelta, mejorando mucho el rendimiento, pero complejizan el reemplazo y la coherencia.
- **Políticas en *miss* de escritura (complemento arquitectónico estándar):**
  - **`Write-Allocate` (*fetch on write*):** ante un fallo de escritura, primero se trae el bloque completo desde memoria principal a la caché y luego se escribe la palabra en caché (habitualmente emparejada con `write-back`).
  - **`No-Write-Allocate` (*write around*):** ante un fallo de escritura, se escribe directamente en la memoria principal sin cargar el bloque en la caché (habitualmente emparejada con `write-through`).

| Política de *hit* | ¿Cuándo escribe a memoria? | ¿Usa bit `D`? | Costo de reemplazo | Pareja usual en *miss* de escritura |
|---|---|---|---|---|
| **`Write-Through`** | En cada escritura (inmediata) | No | Nunca requiere volcado previo | `No-Write-Allocate` (o `Write-Allocate`) |
| **`Write-Back`** | Solo al desalojar línea con `D = 1` | Sí (`D = 1` al escribir) | Si `D = 1`, primero copia el bloque viejo a memoria | `Write-Allocate` |

### Proceso completo de lectura en caché asociativa de 2 vías con `write-back` (*Segundo Parcial 2024 · Pregunta 3*)

> **Fuente:** Letra y respuesta oficial de `2024_parcial_2_solucion.pdf` (págs. PDF 1 y 5, Pregunta 3) y `2026_guia_p2_07_jerarquia_de_memoria.pdf` (págs. 8–9).

```mermaid
flowchart TD
    IN["1. CPU solicita lectura en Direccion Fisica"] --> DEC["2. Extrae TAG, SET y BYTE"]
    DEC --> CMP["3. Accede al conjunto SET y compara TAGs con V=1 de ambas vias en paralelo"]
    CMP -->|"Coincide alguna via"| HIT["4a. CACHE HIT: entrega palabra segun BYTE y actualiza bit LRU"]
    CMP -->|"Ninguna coincide"| MISS["4b. CACHE MISS: politica LRU elige via victima del conjunto"]
    MISS --> DIRTY{"5. La via victima tiene V=1 y D=1?"}
    DIRTY -->|"Si (dirty)"| WB["6a. Escribe bloque viejo completo en memoria principal"]
    DIRTY -->|"No (limpia o vacia)"| RD["6b. Lee bloque nuevo desde memoria principal"]
    WB --> RD
    RD --> LOAD["7. Aloja bloque nuevo, guarda TAG, fija V=1 y D=0, actualiza LRU"]
    LOAD --> DELIV["8. Extrae palabra con BYTE y la entrega a la CPU"]
```

---

## 5. Coherencia de caché en E/S (`DMA`) y multiprocesadores (*bus snooping* y protocolo `MESI`)

> **Siglas de esta sección**
> - **DMA** (*Direct Memory Access*): acceso directo a memoria sin intervención de la `CPU` por byte
> - **E/S**: entrada y salida
> - **MESI** (*Modified, Exclusive, Shared, Invalid*): protocolo estándar de coherencia por invalidación
> - **SMP** (*Symmetric Multiprocessor*): multiprocesador simétrico de memoria compartida
> - **WB / WT**: *write-back* / *write-through*

> **Fuente (apunte oficial, clases y Stallings):** `T09_2026_apunte_cap19_jerarquia_memoria_v4.5.pdf` (pág. PDF 18), `T09_2022_clase_20_jerarquia_de_memoria.md` (`p025`–`p028`, `02:01:15–02:19:34`), `T09_2014_clase_24_jerarquia_de_memoria.md` (`p026`–`p027`, `02:06:13–02:16:00`) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Sec. 17.3, págs. libro 640–645 / PDF 663–668).

### El problema de la coherencia y los cuatro escenarios del curso

Mientras la `CPU` sea el único agente que accede a la memoria principal, la eventual diferencia temporal entre caché y `RAM` en `write-back` no produce errores lógicos. Esa hipótesis se rompe en dos contextos reales: **dispositivos con `DMA`** (transfieren `1` byte en `1` ciclo de bus sin gastar ciclos de `CPU` en `IN`/`OUT`) y **sistemas multiprocesador** con memoria principal compartida.

| Escenario | Política | Riesgo de inconsistencia | Solución mediante *bus snooping* (espionaje de bus) |
|---|---|---|---|
| **1. `DMA` escribe en `RAM`** un bloque presente en caché | `WT` o `WB` | La caché queda con una copia **vieja** | El controlador de caché espía el bus de memoria; al detectar escritura del `DMA` a una dirección cacheada, **invalida** la línea (`V = 0`) para forzar un *miss* en el próximo acceso de la `CPU` *(nota: en `Clase 20 (2022)` `p026` el docente llamó coloquialmente "dirty bit" a este bit de invalidación)* |
| **2. `DMA` lee de `RAM`** un bloque modificado en caché | `WT` | Ninguno (`RAM` siempre está al día) | No requiere acción especial |
| **2b. `DMA` lee de `RAM`** un bloque modificado en caché | `WB` | `RAM` tiene el dato **viejo**; la versión actual está solo en caché | El controlador de caché espía la lectura del `DMA`, **detiene al `DMA`** quitándole el bus, **vuelca** la línea *dirty* a `RAM` y luego libera el bus para que el `DMA` lea el dato correcto |
| **3. Multiprocesador:** `CPU 1` escribe bloque cacheado en `CPU 2` | `WB` | La escritura queda dentro de la caché de `CPU 1` y **no aparece en el bus de memoria** | Espiar solo el bus de memoria no alcanza: cada caché debería monitorear `n - 1` buses internos de las otras `CPU` (o usar un bus compartido de coherencia con protocolo de invalidación). Este crecimiento lineal $O(n)$ limita la cantidad de núcleos con cachés coherentes simples (`Clase 20 (2022)`, `p028`) |

### Protocolo `MESI` conceptual en multiprocesadores simétricos (*Stallings Cap. 17.3*)

> **Fuente (bibliografía externa de referencia):** `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Sec. 17.3 *Cache Coherence and the MESI Protocol*, Tabla 17.1 y Fig. 17.7, págs. libro 642–645 / págs. PDF 665–668).

En multiprocesadores simétricos con bus compartido, la solución más extendida basada en *bus snooping* y estrategia *write-invalidate* es el protocolo **`MESI`**, que añade `2` bits de estado por línea de caché:

| Estado | Significado | ¿Línea válida? | ¿Copia en `RAM` al día? | ¿En otras cachés? | Al escribir el procesador local |
|---|---|---|---|---|---|
| **`M` (*Modified*)** | Modificada localmente (equivalente a `D = 1`) | Sí | **No** (desactualizada) | **No** (exclusiva) | Escribe directo en caché sin ir al bus |
| **`E` (*Exclusive*)** | Limpia y única copia en todo el sistema | Sí | Sí | **No** | Escribe en caché y pasa a `M` sin ir al bus |
| **`S` (*Shared*)** | Limpia, potencialmente compartida en otras cachés | Sí | Sí | Puede haber | Emite **invalidación** por el bus hacia otras cachés y pasa a `M` |
| **`I` (*Invalid*)** | No contiene datos válidos | **No** | — | Puede haber | Provoca *write miss* (lectura con intención de modificar en el bus) |

```mermaid
stateDiagram-v2
    [*] --> Invalid
    Invalid --> Exclusive : Read miss sin copias en otras caches
    Invalid --> Shared : Read miss con copia en otra cache
    Invalid --> Modified : Write miss e invalidacion de copias ajenas
    Exclusive --> Modified : Write hit local sin trafico en bus
    Exclusive --> Shared : Otra cache lee esta linea
    Exclusive --> Invalid : Otra cache escribe esta linea
    Shared --> Modified : Write hit con invalidacion en bus
    Shared --> Invalid : Otra cache escribe esta linea
    Modified --> Shared : Otra cache lee y se vuelca a RAM
    Modified --> Invalid : Otra cache escribe y se vuelca a RAM
```

---

## 6. Memoria virtual, paginación, fallos de página y `TLB` (combinación `TLB` + Caché)

> **Siglas de esta sección**
> - **MMU** (*Memory Management Unit*): unidad de gestión de memoria (hardware traductor de direcciones)
> - **PTE** (*Page Table Entry*): entrada de la tabla de páginas
> - **SO**: Sistema Operativo
> - **TLB** (*Translation Lookaside Buffer*): búfer de traducción anticipada (caché rápida de `PTE`s)

> **Fuente (alcance del curso y Stallings Cap. 8.3):** `T09_2022_clase_20_jerarquia_de_memoria.md` (`p005`–`p006`, `00:20:10–00:30:08`), `T09_2014_clase_24_jerarquia_de_memoria.md` (`p005`–`p006`, `00:20:16–00:30:18`) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Sec. 8.3 *Memory Management*, Figs. 8.16, 8.18 y 8.19, págs. libro 280–288 / págs. PDF 303–311).
> *(Nota de alcance: en `Clase 20 (2022)` y `Clase 24 (2014)` el docente introduce la paginación y la memoria virtual dentro de la pirámide jerárquica como mecanismo gestionado por el sistema operativo, señalando que su estudio profundo corresponde a Sistemas Operativos; aquí se sistematizan los conceptos arquitectónicos según Stallings Cap. 8.3).*

### Paginación, dirección virtual frente a dirección física y tabla de páginas

- **Objetivo de la memoria virtual (paginación bajo demanda):** permitir ejecutar programas cuya suma de tamaños supera la `RAM` física disponible, dividiendo cada proceso en bloques fijos llamados **páginas** y la `RAM` física en bloques de igual tamaño llamados **marcos** (*frames*).
- **Traducción de direcciones:** la `CPU` emite una **dirección virtual (lógica)** dividida en dos campos; el hardware (`MMU`) traduce únicamente el número de página a un **número de marco** consultando la **tabla de páginas** del proceso, mientras el desplazamiento dentro de la página pasa sin cambios:

```text
Dirección Virtual:  [  Número de Página Virtual (p)  |  Desplazamiento (offset)  ]
                                   |                              |
                       (Tabla de Páginas / TLB)                   |
                                   v                              v
Dirección Física:   [   Número de Marco Físico (f)   |  Desplazamiento (offset)  ]
```

- **Contenido típico de cada entrada (`PTE`):** número de marco físico, bit de **presencia/validez** (`1` si está en `RAM`, `0` si está en disco), bit de **modificada** (*dirty*, para saber si hay que escribirla al disco al desalojar el marco) y bits de protección (lectura/escritura/ejecución).

### Fallos de página (*page fault*) e hiperpaginación (*thrashing*)

- Si el bit de presencia de la página buscada es `0`, el hardware dispara una excepción de **fallo de página** hacia el sistema operativo.
- El `SO` localiza la página en almacenamiento secundario (disco), busca un marco libre (o aplica reemplazo de página si la `RAM` está llena, escribiendo al disco el marco víctima si estaba modificado), transfiere la página a `RAM`, actualiza la tabla de páginas y reintenta la instrucción interrumpida.
- Como el acceso a disco demora del orden de `~10 ms` (frente a `~100 ns` de `RAM`, ~`100 000` veces más lento), si los procesos activos no caben con su conjunto de trabajo en `RAM`, el sistema entra en **hiperpaginación (*thrashing*)**: pasa la mayor parte del tiempo intercambiando páginas con el disco en lugar de ejecutar instrucciones (`Clase 24 (2014)`, `p006`; Stallings pág. libro 283 / PDF 306).

### El `TLB` (*Translation Lookaside Buffer*) y su interacción con la caché

- Como la tabla de páginas reside en `RAM`, traducir cada dirección virtual exigiría **dos accesos a `RAM`** (uno para leer la `PTE` y otro para leer el dato), duplicando el tiempo de memoria.
- La solución es el **`TLB`**: una **caché pequeña, muy rápida y típicamente asociativa** dentro de la `MMU` que guarda las `PTE` usadas recientemente (aprovechando nuevamente el principio de localidad).

```mermaid
flowchart TD
    VA["1. CPU emite Direccion Virtual: Pagina | Offset"] --> TLB{"2. PTE en TLB?"}
    TLB -->|"TLB Hit (rapido)"| PA["3a. Construye Direccion Fisica: Marco | Offset"]
    TLB -->|"TLB Miss"| PT["3b. Consulta Tabla de Paginas en RAM"]
    PT --> PF{"4. Pagina presente en RAM?"}
    PF -->|"Si"| UPD["5a. Actualiza TLB con la PTE"]
    UPD --> PA
    PF -->|"No (Fallo de pagina)"| OS["5b. SO trae pagina de disco a marco RAM, actualiza PT y reintenta"]
    PA --> PART["6. Caché interpreta Direccion Fisica: TAG | SET | BYTE"]
    PART --> CACHE{"7. Bloque en Cache?"}
    CACHE -->|"Cache Hit"| CPU["8a. Entrega palabra a CPU"]
    CACHE -->|"Cache Miss"| RAM["8b. Lee bloque de RAM, carga linea y entrega a CPU"]
```

*(Observación arquitectónica de Stallings Fig. 8.19, pág. libro 287 / PDF 310: en un esquema de caché direccionada físicamente, la dirección primero atraviesa la traducción `TLB`/Tabla de Páginas para obtener la dirección física, y recién con esa dirección física se extraen `TAG | SET | BYTE` para consultar la caché).*

---

## 7. Práctica integrada: Taller 11, Práctico 11, Diapositivas y Parciales (2011–2025)

> **Siglas de esta sección**
> - **AMAT**: tiempo promedio de acceso a memoria
> - **BYTE / LÍNEA / SET / TAG**: campos de partición de dirección en caché
> - **FIFO**: política de reemplazo primero en entrar, primero en salir
> - **L1 / L2**: caché de nivel 1 / nivel 2
> - **RAM**: memoria principal
> - **WB / WT**: *write-back* / *write-through*

> **Fuente (talleres, prácticos y parciales oficiales):** `T09_2026_taller_11_memoria_cache.pdf` (pág. 1), `T09_2026_diapo_practico_11_jerarquia_memoria.pdf` (págs. PDF 9–10), `T09_2026_practico_11_jerarquia_memoria.pdf` (págs. 1–2), `2026_guia_p2_07_jerarquia_de_memoria.pdf` (págs. 8, 11–13) y parciales `2011`–`2025` en `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/`. *(Donde el taller o práctico no publica solución oficial, se indica "Resolución propia verificada con el método del curso").*

### 7.1 Taller 11 (2026) · Ejercicios 1 y 2 completos — *Resolución propia verificada*

> **Fuente:** Letra oficial de `T09_2026_taller_11_memoria_cache.pdf` (pág. 1) y método verificado en `2026_guia_p2_07_jerarquia_de_memoria.pdf` (págs. 11 y 13), respetando explícitamente los `100 ns` del enunciado en `2(d-ii)`.

- **Ejercicio 1(a):** En una caché asociativa por conjuntos de `N` vías, las líneas se agrupan en conjuntos de `N` líneas. Cada bloque de memoria se mapea a un único conjunto ($\text{conjunto} = \text{bloque} \bmod \text{cantidad de conjuntos}$), pero puede alojarse en cualquiera de las `N` vías de ese conjunto.
- **Ejercicio 1(b):** ¿Cómo se determina un *cache hit* en las tres correspondencias?
  - **Directa:** con `LÍNEA` se indexa la única línea posible; hay *hit* si `V = 1` y su `TAG` coincide con el `TAG` de la dirección.
  - **Totalmente asociativa:** se compara el `TAG` de la dirección en paralelo contra los `TAG` de **todas** las líneas válidas (`V = 1`) mediante memoria asociativa.
  - **Por conjuntos de `N` vías:** con `SET` se selecciona el conjunto y se comparan en paralelo los `TAG` de sus `N` vías válidas (`V = 1`).

- **Ejercicio 2:** `CPU` de `26` bits, memoria de `64 MB` direccionable por byte, caché de `32 KB` con `512` líneas, `4` vías, reemplazo `FIFO`.

```text
Parte (a) — Interpretación de la dirección:
  Tamaño de línea = 32 KB / 512 = 2^15 / 2^9 = 2^6 = 64 B  =>  BYTE = log2(64) = 6 bits
  Conjuntos       = 512 / 4 = 128 = 2^7 conjuntos          =>  SET  = log2(128) = 7 bits
  TAG             = 26 - 7 - 6 = 13 bits

  Esquema (26 bits): [ TAG (13 bits: 25..13) | SET (7 bits: 12..6) | BYTE (6 bits: 5..0) ]

Parte (b) — Accesos que reemplazan el bloque de 0x1234567 (FIFO, 4 vías):
  0x1234567 en binario (bajos 16 bits): ... 0100 0101 0110 0111
  BYTE (bits 5..0)  = 100111b = 0x27
  SET  (bits 12..6) = 0010101b = 0x15
  Para caer en el mismo SET=0x15 cambiando solo el TAG, sumamos múltiplos de 2^13 = 0x2000:
    1) 0x1236567   2) 0x1238567   3) 0x123A567   4) 0x123C567
  Justificación: el conjunto 0x15 tiene 4 vías FIFO. Si estaba vacío tras cargar 0x1234567,
  los 3 primeros llenan las 3 vías libres y el 4.º (0x123C567) desaloja al más antiguo
  (0x1234567). Si ya había bloques más viejos antes, saldrá en un acceso anterior.

Parte (c) — Arreglo int a[2048] (4 B por int) desde dirección 0:
  for (int i = 0; i < 2048; i++) { a[i] = a[i] * 2; }
  Tamaño del arreglo = 2048 * 4 B = 8192 B = 8 KB
  Cantidad de bloques = 8 KB / 64 B = 128 bloques (16 int por bloque de 64 B)
  Mapeo: como hay 128 conjuntos (0..127), los 128 bloques caen en conjuntos DISTINTOS (0..127).
  Accesos totales = 2048 * 2 = 4096 (1 lectura + 1 escritura por cada elemento)
  Misses = 128 (solo la 1.ª lectura de cada bloque; la escritura y los otros 15 int son hits)
  Hits   = 4096 - 128 = 3968
  i.  Hit rate    = 3968 / 4096 = 31 / 32 = 96,875 %
  ii. Reemplazos  = 0 si la caché arranca vacía; 128 si arranca llena (1 por bloque nuevo).

Parte (d) — AMAT (hit time = 10 ns, cargar bloque = 1 us = 1000 ns, escribir = 2000 ns):
  i. Write-back (todo dirty inicialmente):
     Miss penalty = 2000 ns (escribir bloque viejo dirty) + 1000 ns (cargar nuevo) = 3000 ns
     AMAT = 10 + (128 / 4096) * 3000 = 10 + (1 / 32) * 3000 = 10 + 93,75 = 103,75 ns

  ii. Write-through (hit time en escritura = 100 ns, según dato del enunciado):
      Lecturas  : 1920 hits * 10 ns         =  19 200 ns
                  128 misses * (10 + 1000)  = 129 280 ns   ; no hay bloques dirty que bajar
      Escrituras: 2048 hits * 100 ns        = 204 800 ns   ; siempre hit, pagan 100 ns a RAM
      Tiempo total = 19 200 + 129 280 + 204 800 = 353 280 ns
      AMAT = 353 280 / 4096 = 86,25 ns
```

### 7.2 Diapositiva del Práctico 11 (2026) · Secuencia de accesos — *Resolución propia verificada*

> **Fuente:** `T09_2026_diapo_practico_11_jerarquia_memoria.pdf` (págs. PDF 9–10) y `2026_guia_p2_07_jerarquia_de_memoria.pdf` (págs. 12–13).

`CPU` de `24` bits, caché directa de `128 KB`, líneas de `64 B`, inicialmente vacía. Secuencia de lecturas: `0xA52512`, `0xA52516`, `0xA52552`, `0xA52562`, `0xA52512`.

```text
Partición de dirección (24 bits):
  BYTE   = log2(64) = 6 bits (bits 5..0)
  LÍNEAS = 128 KB / 64 B = 2^17 / 2^6 = 2^11 = 2048 líneas  =>  LÍNEA = 11 bits (bits 16..6)
  TAG    = 24 - 11 - 6 = 7 bits (bits 23..17)

Traza de lecturas (caché inicialmente vacía):
  Dirección    TAG (7b)   LÍNEA (11b)   BYTE (6b)   Bloque base   Resultado
  0xA52512     0x52       0x494         0x12        0xA52500      MISS (carga línea 0x494)
  0xA52516     0x52       0x494         0x16        0xA52500      HIT  (mismo bloque)
  0xA52552     0x52       0x495         0x12        0xA52540      MISS (carga línea 0x495)
  0xA52562     0x52       0x495         0x22        0xA52540      HIT  (mismo bloque)
  0xA52512     0x52       0x494         0x12        0xA52500      HIT  (no hubo desalojo)

Hit rate = 3 / 5 = 60 %
Parte (3): Con correspondencia totalmente asociativa NO varía el resultado, porque ambos misses
fueron obligatorios (de primer acceso) y no ocurrió ningún conflicto que la asociativa evitara.
```

### 7.3 Práctico 11 (2026) · Ejercicios seleccionados resueltos — *Resolución propia verificada*

> **Fuente:** Enunciados oficiales de `T09_2026_practico_11_jerarquia_memoria.pdf` (págs. 1–2).

- **Ejercicio 1 (Localidad en `a[i] = a[i] * a[j]`):**
  - *(a) Localidad espacial:* el bucle interno recorre `a[j]` de `j = 0` a `9` en posiciones contiguas de memoria; al avanzar `i`, también `a[i]` avanza secuencialmente. Además, las instrucciones del bucle son contiguas.
  - *(b) Localidad temporal:* `a[i]` permanece fijo durante las `10` iteraciones de `j` (se lee `10` veces antes de escribirse), los propios elementos `a[0..9]` se reutilizan en cada nueva iteración de `i`, y las variables `i`, `j` e instrucciones del lazo se repiten constantemente.
- **Ejercicio 2 (Mucha localidad espacial, escasa temporal):** ocurre al recorrer un arreglo grande una sola vez de forma lineal sin reutilizar sus datos (por ejemplo, inicializar o escalar un vector muy mayor que la caché):

```c
// Recorre N posiciones contiguas una sola vez (N * sizeof(int) >> tamaño de caché)
for (int i = 0; i < N; i++) {
    v[i] = i;
}
```

- **Ejercicio 3 (`20` bits, caché `4 KB`, `256` líneas):**

```text
Tamaño de línea = 4096 B / 256 = 16 B  =>  BYTE = log2(16) = 4 bits
(a) Directa               : 256 líneas     => LÍNEA = 8 bits   | TAG = 20 - 8 - 4 = 8 bits
(b) Totalmente asociativa : 1 conjunto     => sin LÍNEA/SET    | TAG = 20 - 4 = 16 bits
(c) 2 vías                : 256 / 2 = 128  => SET   = 7 bits   | TAG = 20 - 7 - 4 = 9 bits
```

- **Ejercicio 4 (`32` bits, caché `32 KB`, `4` vías, línea = `4` palabras de `32` bits):**
  - *(a)* Ver el diagrama Mermaid de la Sección 3 (cuatro vías en paralelo por conjunto).
  - *(b)* ¿Dónde se asigna `0xABCDE8F8`?

```text
Tamaño de línea = 4 * 4 B = 16 B  =>  BYTE = 4 bits (bits 3..0)
Líneas totales  = 32 KB / 16 B = 2048 líneas
Conjuntos       = 2048 / 4 = 512 conjuntos  =>  SET = 9 bits (bits 12..4)
TAG             = 32 - 9 - 4 = 19 bits (bits 31..13)

Dirección 0xABCDE8F8 = 1010 1011 1100 1101 1110 1000 1111 1000b
  TAG  (bits 31..13) = 101 0101 1110 0110 1111b = 0x55E6F
  SET  (bits 12..4)  = 0 1000 1111b            = 0x08F (conjunto 143 de 0..511)
  BYTE (bits 3..0)   = 1000b                   = 0x8   (byte 8 = palabra 2 de la línea)
Ubicación: en cualquiera de las 4 vías del conjunto 143 (0x08F), con etiqueta 0x55E6F.
```

- **Ejercicio 5 (Recorrido de matrices `512 × 512` `short` desde `0x00100000`, directa `128 KB`, línea `32 B`):**

```text
(a) Partición (32 bits):
    BYTE  = log2(32) = 5 bits
    LÍNEA = log2(128 KB / 32 B) = log2(4096) = 12 bits  |  TAG = 32 - 12 - 5 = 15 bits

(b) Tasa de aciertos en c[i][j] = a[i][j] + b[i][j] (caché inicialmente vacía):
    Cada matriz ocupa: 512 * 512 * 2 B = 524 288 B = 512 KB = 0x80000 B.
    La caché mide 128 KB (0x20000 B), así que 512 KB = 4 * 128 KB (múltiplo exacto).
    Por eso, a[i][j], b[i][j] y c[i][j] tienen EXACTAMENTE los mismos bits de LÍNEA (16..5).
    En cada iteración (i, j):
      1. Lee a[i][j]  -> MISS (trae bloque de a)
      2. Lee b[i][j]  -> MISS (misma línea -> desaloja bloque de a)
      3. Escribe c[i][j] -> MISS (misma línea -> desaloja bloque de b)
    En la iteración j+1, el bloque de a ya fue desalojado por b y c -> vuelve a dar MISS.
    Hit rate = 0 % (0 hits; todos los accesos fallan por conflicto directo).

(c) ¿Mejora recorriendo columnas primero o almacenando por columnas?
    NO mejora: si se almacena por filas y se recorre por columnas, empeora la distancia
    entre accesos sucesivos. Si se almacena por columnas y se recorre por columnas, b y c
    siguen estando a 512 KB (4 * 128 KB) de distancia, persistiendo el conflicto -> 0 %.

(d) Diseño mejorado sin encarecer excesivamente la búsqueda:
    Cambiar la misma caché de 128 KB (líneas de 32 B) a asociativa por conjuntos de 4 vías:
      Conjuntos = 4096 / 4 = 1024 (SET = 10 bits, TAG = 17 bits, BYTE = 5 bits).
    Ahora a[i][j], b[i][j] y c[i][j] siguen cayendo en el mismo SET, pero conviven en 3 de
    sus 4 vías sin desalojarse (2 vías aún tendría conflicto con 3 matrices; 4 vías es la
    potencia de 2 mínima que aloja las 3). Cada línea de 32 B guarda 16 elementos short.
    Cada 16 iteraciones: 3 misses (1.º elemento del bloque en a, b y c) y 45 hits (15 en c/u).
    Hit rate = 45 / 48 = 15 / 16 = 93,75 %.
```

- **Ejercicio 6 (Jerarquía de dos niveles `L1` + `L2`, buses de `16` bits = `2 B` por ciclo):**

```text
CPU: 16 bits (palabra 2 B), direcciones de 24 bits.
(a) L1: 1 KB, 16 líneas, totalmente asociativa:
    Línea L1 = 1024 B / 16 = 64 B  =>  BYTE = 6 bits | TAG = 24 - 6 = 18 bits (sin SET/LÍNEA)
(b) Miss en L1 (sin L2): se transfiere 1 bloque de L1 = 64 B entre RAM y L1.

(c) Con L2 intermedia de 32 KB, 128 líneas, 4 vías:
    Línea L2  = 32 768 B / 128 = 256 B  =>  BYTE = 8 bits
    Conjuntos = 128 / 4 = 32 = 2^5      =>  SET  = 5 bits
    TAG       = 24 - 5 - 8 = 11 bits

(d) Hit en L1 (CPU <-> L1): viaja 1 palabra de CPU = 2 B  =>  2 B / 2 B = 1 ciclo de bus.
(e) Miss en L1, Hit en L2 (L1 <-> L2): viaja 1 bloque L1 = 64 B  =>  64 / 2 = 32 ciclos.
(f) Miss en L1 y en L2 (L2 <-> RAM): viaja 1 bloque L2 = 256 B  =>  256 / 2 = 128 ciclos
    de bus (más los 32 ciclos entre L2 y L1 para entregar el bloque de L1 solicitado).
```

### 7.4 Parciales 2011–2025 y Taller de Preparación (colección de entrenamiento)

> **Fuente:** `2026_guia_p2_07_jerarquia_de_memoria.pdf` (págs. 8 y 12–14) y soluciones oficiales `2014_parcial_solucion.pdf` (pág. PDF 2), `2015_parcial_solucion.pdf` (pág. PDF 3), `2016_parcial_solucion.pdf` (págs. PDF 2–3), `2018_parcial_solucion.pdf` (pág. PDF 3), `2020_parcial_solucion.pdf` (págs. PDF 2–3), `2021_parcial_solucion.pdf` (págs. PDF 1, 3–4), `2022_parcial_2_solucion.pdf` (págs. PDF 1 y 3) y `2024_taller_preparacion_parcial_2.pdf` (pág. PDF 1).

| Origen oficial | Especificación del problema | `TAG` | `LÍNEA` / `SET` | `BYTE` |
|---|---|---|---|---|
| **Parcial 2015** (pág. PDF 3) | `32` bits (`4 GB`), caché `64 KB`, bloque `16 B`, asociativa | `28` | — | `4` |
| **Parcial 2015** (pág. PDF 3) | Ídem, correspondencia directa (`4096` líneas) | `16` | `LÍNEA 12` | `4` |
| **Parcial 2015** (pág. PDF 3) | Ídem, asociativa de `8` vías (`512` conjuntos) | `19` | `SET 9` | `4` |
| **Parcial 2016 · Preg. 4** (pág. PDF 2–3) | `32` bits, caché `128 KB`, `2048` líneas (`64 B`), `4` vías | `17` | `SET 9` | `6` |
| **Parcial 2018 · Preg. 4** (pág. PDF 3) | `16` bits, caché `256 B`, línea `4 B`, `4` vías (`16` conjuntos) | `10` | `SET 4` | `2` |
| **Prep. dic. 2016 · Preg. 3** (`2024_taller`) | `32` bits, caché `16 KB`, línea `32 B`, directa | `18` | `LÍNEA 9` | `5` |

- **Segundo Parcial 2022 · Pregunta 1** (`2022_parcial_2_solucion.pdf`, págs. PDF 1 y 3): Caché de `4` vías con `TAG (16) | SET (10) | BYTE (10)`.

```text
Conjuntos = 2^10 = 1024        ; SET tiene 10 bits
Líneas    = 1024 * 4 = 4096    ; 4 vías por conjunto (2^12 líneas)
Línea     = 2^10 B = 1 KB      ; BYTE tiene 10 bits
Caché     = 4096 * 1 KB = 4 MB ; capacidad total de datos (2^22 B)
Dirección = 16 + 10 + 10 = 36 bits
Organización: 1024 conjuntos de 4 líneas de 1 KB cada una (4096 líneas en total).
```

- **Parcial 2020 · Pregunta 3** (`2020_parcial_solucion.pdf`, págs. PDF 2–3): Dirección de `40` bits, `8` vías, `TAG` de `25` bits y `512` conjuntos.

```text
SET    = log2(512) = 9 bits
BYTE   = 40 - 25 - 9 = 6 bits   =>  tamaño de línea = 2^6 = 64 B
Líneas = 512 * 8 = 4096 líneas
Caché  = 4096 * 64 B = 2^12 * 2^6 B = 2^18 B = 256 KB
```

- **Parcial 2014 · Pregunta 2** (`2014_parcial_solucion.pdf`, págs. PDF 1–2): Expresar capacidades en función de `X` (`TAG`), `Y` (`LÍNEA` o `SET`) y `Z` (`BYTE`).

| Parámetro | Correspondencia directa | Conjuntos de `4` vías |
|---|---|---|
| Tamaño de memoria principal | `2^(X + Y + Z)` | `2^(X + Y + Z)` |
| Tamaño de línea de caché | `2^Z` | `2^Z` |
| Cantidad de líneas de caché | `2^Y` | `4 * 2^Y = 2^(Y + 2)` |
| Tamaño de memoria caché | `2^(Y + Z)` | `4 * 2^(Y + Z) = 2^(Y + Z + 2)` |

- **Taller Prep. 2.º Parcial · Pregunta 3 (Dic. 2016)** (`2024_taller_preparacion_parcial_2.pdf`, pág. PDF 1): Directa, `32` bits, `16 KB`, línea `32 B`. Está cargada `0x4C3D2E1F`. Dar una dirección de *hit* y una que la reemplace.

```text
TAG = 18 bits (bits 31..14) | LÍNEA = 9 bits (bits 13..5) | BYTE = 5 bits (bits 4..0)
Hit: mismo bloque (mismo TAG y LÍNEA, cambian solo los bits 4..0): ej. 0x4C3D2E00
Reemplazo: misma LÍNEA (bits 13..5), distinto TAG (modificar bit 14 = +0x4000):
  0x4C3D2E1F + 0x4000 = 0x4C3D6E1F
```

- **Parcial 2021 · Pregunta 2** (`2021_parcial_solucion.pdf`, págs. PDF 1, 3–4): `short arr[1024][100]` (`200 KB` totales) con caché de `1 KB`:
  - El **Código 2** (`arr[i][j]`, `i` filas afuera, `j` columnas adentro) recorre en orden **contiguo** (C almacena por filas), aprovechando la localidad espacial al máximo.
  - El **Código 1** (`arr[j][i]`, recorriendo por columnas) salta `100 × 2 B = 200 B` en cada acceso; antes de terminar una sola columna (`1024` filas), llena la caché de `1 KB` (`64` bloques de `16 B`) y desaloja los bloques iniciales antes de volver a `arr[0][1]`, dando prácticamente `0 %` de aciertos.

---

## 8. Errores frecuentes en parciales y lista de autoevaluación

> **Siglas de esta sección**
> - **AMAT**: tiempo promedio de acceso a memoria
> - **DMA**: acceso directo a memoria
> - **TLB**: búfer de traducción anticipada
> - **WB**: *write-back*

> **Fuente:** Consolidado de `2026_guia_p2_07_jerarquia_de_memoria.pdf` (pág. 14) y análisis de errores detectados en el Práctico 11 y Taller 11 (2026).

| Error frecuente | Causa del error | Regla obligatoria para evitarlo |
|---|---|---|
| Poner campo `LÍNEA` en completamente asociativa | Mezclar el esquema de mapeo directo | En completamente asociativa solo existe `TAG \| BYTE` |
| Tomar `conjuntos = líneas` en $k$ vías | Olvidar dividir entre el número de vías $k$ | `conjuntos = líneas / k` y `SET = log2(conjuntos)` |
| Sumar `TAG` y bits `V`/`D` a la capacidad de caché | Confundir tamaño útil de datos con almacenamiento físico total | `capacidad caché = líneas × tamaño de línea` |
| Olvidar volcar línea `dirty` antes de traer el bloque nuevo en `WB` | Pensar que `write-back` escribe después o no escribe | En fallo con `D = 1`: **primero** escribir bloque víctima en `RAM`, **después** cargar el bloque nuevo |
| Confundir *miss rate* con *miss penalty* | Usar porcentajes en lugar de tiempos en `AMAT` | `Rate` es fracción sin unidades (`0..1`), `Penalty` es tiempo (`ns`) |
| Asignar algoritmo de reemplazo a caché directa | Confundir reemplazo forzado con elección entre vías | En directa hay un único lugar posible: no existe algoritmo de sustitución |
| Dividir dirección como `LÍNEA \| TAG \| BYTE` | Invertir campos altos e intermedios | `TAG` siempre va en bits más significativos para que bloques contiguos no choquen (*Parcial 2017*) |
| Confundir tamaños de bloques entre `L1` y `L2` | Asumir el mismo tamaño de línea en ambos niveles | Entre `L1` y `L2` viaja el bloque de `L1`; entre `L2` y `RAM` viaja el bloque de `L2` (*Práctico 11 · Ej. 6*) |

### Lista de verificación final antes del parcial

- [ ] Dibujo la pirámide de memoria con órdenes de magnitud, actor de cada nivel y diferencias entre `SRAM` y `DRAM`.
- [ ] Defino el principio de localidad temporal y espacial con un ejemplo de código y analizo cada variable e instrucción.
- [ ] Calculo `AMAT` tanto con `Miss Penalty` adicional como con `t_miss` total, y calculo bancos de memoria entrelazados.
- [ ] Diseño un banco modular de `RAM` con decodificador de direcciones y su mapa hexadecimal.
- [ ] Parto cualquier dirección en `TAG | LÍNEA/SET | BYTE` para directa, asociativa y $k$ vías, y reconstruyo la organización a partir de los bits.
- [ ] Trazo paso a paso lecturas y escrituras en `2` vías con `write-back` y `LRU`/`FIFO`.
- [ ] Explico los escenarios de coherencia (`DMA` y multiprocesador con `WT` y `WB`), *bus snooping* y los `4` estados `MESI`.
- [ ] Explico paginación, tabla de páginas, fallo de página, `TLB` y su interacción secuencial con la caché física.
---

## 9. Profundización bibliográfica (Morris Mano, Stallings y CS:APP)

> **Siglas de esta sección**
- **RAM / ROM**: memoria principal de lectura-escritura / solo lectura
- **TLB** (*Translation Lookaside Buffer*): caché asociativa de traducción de páginas

> **Fuente (bibliografía complementaria):** Morris Mano (3.ª ed., Cap. 12, sec. 12-1 a 12-6, págs. 447–478), William Stallings (8.ª ed., Cap. 4, 6, 8 y 17.3) y CS:APP (3.ª ed., Cap. 6 y 9).

| Nivel / Mecanismo | Aporte de Morris Mano (3.ª ed.) | Conexión con el curso |
|---|---|---|
| **Mapa de direcciones y *bootstrap*** | Muestra con tabla binaria de líneas de bus cómo se reparten rangos hexadecimales entre chips `RAM` y `ROM`, y cómo al encender el `PC` apunta al *bootstrap loader* en `ROM` (*sec. 12-2, págs. 451, 472*). | Complementa el diseño de decodificación de direcciones en memoria principal. |
| **Memoria asociativa (`A` y `K`)** | Explica la búsqueda paralela por contenido usando un registro argumento `A` y un registro máscara clave `K` (`1` = bits comparados) (*sec. 12-4, pág. 460*). | Fundamento hardware exacto de las cachés totalmente asociativas y de la `TLB`. |
| **Mapeo directo vs. asociativo y páginas** | Ejemplifica en octal cómo colisionan bloques en mapeo directo (`00777` y `02777` al índice `777`) cuando no coincide el *tag*, y justifica usar hardware asociativo (`TLB`) para evitar doble acceso a memoria al traducir páginas (*sec. 12-5 y 12-6, págs. 466–474*). | Refuerza las cuentas de *hits/misses*, bits `tag/index/offset` y penalización de traducción. |

| **Apoyo extra: H&P 6.ª ed. (fuera de bibliografía básica)** | Formaliza `AMAT`, separación caché de instrucciones/datos (`I-cache`/`D-cache`) y las 6 optimizaciones básicas de caché + memoria virtual (*Apéndice B, B.1–B.5, págs. B-2–B-56*). | Refuerza cálculo de tiempo medio de acceso y trade-offs asociatividad vs. tiempo de acierto. |
---

## Anexo A: Siglas y variables de este documento

> **Fuente:** Consolidado de `Proyecto/GLOSARIO.md`, `T09_2026_apunte_cap19_jerarquia_memoria_v4.5.pdf`, `2026_guia_p2_07_jerarquia_de_memoria.pdf` (pág. 15) y Stallings (Capítulos 4, 8 y 17).

| Sigla / Variable | Inglés / Origen | Significado en español |
|---|---|---|
| **ABB** | — | Árbol Binario de Búsqueda (estructura del Lab 1) |
| **AMAT** | *Average Memory Access Time* | Tiempo promedio de acceso a memoria (`Tprom`) |
| **B / KB / MB / GB / TB** | *Byte / Kilobyte / Megabyte / Gigabyte / Terabyte* | `1 B = 8 b`; `1 KB = 2^10 B`; `1 MB = 2^20 B`; `1 GB = 2^30 B`; `1 TB = 2^40 B` |
| **BYTE** | *Byte offset* | Campo de bits menos significativos que identifica el byte dentro de la línea |
| **CAM** | *Content-Addressable Memory* | Memoria asociativa direccionada por contenido |
| **CAS / RAS** | *Column / Row Address Strobe* | Selección multiplexada de columna y fila en chips `DRAM` |
| **CPU** | *Central Processing Unit* | Unidad central de proceso |
| **CS** | *Chip Select* | Entrada de habilitación lógica de un chip de memoria |
| **D** | *Dirty bit* | Bit de suciedad: vale `1` si la línea de caché fue modificada (`write-back`) |
| **DMA** | *Direct Memory Access* | Acceso directo a memoria entre E/S y `RAM` sin intervención de la `CPU` |
| **DRAM** | *Dynamic Random Access Memory* | Memoria `RAM` dinámica (`1` capacitor + `1` transistor, requiere refresco) |
| **E/S** | *Input / Output (I/O)* | Entrada y salida |
| **ES / SI / DI** | *Extra Segment / Source Index / Destination Index* | Registros de segmento extra e índices en arquitectura `8086` |
| **FIFO** | *First In, First Out* | Algoritmo de sustitución: sale la línea que ingresó primero |
| **h** | *Hit rate* | Tasa de aciertos (`hits / accesos_totales`) |
| **L1 / L2 / L3** | *Level 1 / Level 2 / Level 3 Cache* | Niveles `1`, `2` y `3` de memoria caché |
| **LFU** | *Least Frequently Used* | Algoritmo de sustitución: sale la línea menos frecuentemente usada |
| **LÍNEA** | *Line field* | Campo que selecciona la línea en correspondencia directa |
| **LRU** | *Least Recently Used* | Algoritmo de sustitución: sale la línea usada hace más tiempo |
| **MESI** | *Modified, Exclusive, Shared, Invalid* | Protocolo de coherencia de caché por invalidación en multiprocesadores |
| **MMU** | *Memory Management Unit* | Unidad de gestión de memoria (traducción virtual a física) |
| **MOAB** | — | Manejador y Ordenador de Árboles de Búsqueda (Lab 1, 2023) |
| **ms / ns / us** | *Millisecond / Nanosecond / Microsecond* | `10^-3 s` / `10^-9 s` / `10^-6 s` |
| **NWA / WA** | *No-Write-Allocate / Write-Allocate* | Políticas de carga o no carga de bloque ante fallo de escritura |
| **PTE** | *Page Table Entry* | Entrada de la tabla de páginas (marco y bits de control) |
| **RAM** | *Random Access Memory* | Memoria principal de lectura y escritura |
| **SET** | *Set field* | Campo que selecciona el conjunto en correspondencia asociativa por conjuntos |
| **SMP** | *Symmetric Multiprocessor* | Multiprocesador simétrico de memoria compartida |
| **SO** | *Operating System* | Sistema operativo |
| **SRAM** | *Static Random Access Memory* | Memoria `RAM` estática de alta velocidad basada en biestables |
| **TAG** | *Tag field* | Etiqueta de bits altos que identifica qué bloque reside en la línea |
| **TLB** | *Translation Lookaside Buffer* | Caché de traducciones recientes de tabla de páginas |
| **V** | *Valid bit* | Bit de validez: vale `1` si la línea contiene un bloque cargado válido |
| **WB / WT** | *Write-Back / Write-Through* | Escritura diferida solo en caché frente a escritura inmediata también en `RAM` |

---

## Anexo B: Registro completo de fuentes citadas

| Archivo en el repositorio | Tipo | Secciones respaldadas |
|---|---|---|
| `Material_Curso/Temario/13_Jerarquia_de_Memoria/Notas_19_Jerarquia_de_Memoria_2026_v4.5.pdf` | Apunte oficial (Cap. 19) | Secciones 1, 2, 3, 4, 5 |
| `Material_Curso/OpenFING/Teorico_2022/2022_clase_20_jerarquia_de_memoria.md` | Transcripción `Clase 20 (2022)` | Portada, Secciones 1, 2, 3, 4, 5, 6 |
| `Material_Curso/OpenFING/Teorico_2014/2014_clase_24_jerarquia_de_memoria.md` | Transcripción `Clase 24 (2014)` | Secciones 1, 2, 3, 5, 6 |
| `Material_Curso/Temario/13_Jerarquia_de_Memoria/Practico11_2026.pdf` | Práctico oficial 11 | Secciones 3, 7, 8 |
| `Material_Curso/Temario/13_Jerarquia_de_Memoria/taller11.pdf` | Taller oficial 11 | Secciones 7, 8 |
| `Material_Curso/Temario/13_Jerarquia_de_Memoria/presentacion-practico11.pdf` | Diapositivas Práctico 11 | Sección 7 |
| `Material_Curso/Material_Complementario_No_Oficial/Guia_Segundo_Parcial_2026/2026_guia_p2_07_jerarquia_de_memoria.pdf` | Guía previa v2 | Portada, Secciones 1–4, 7, 8 |
| `Material_Curso/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` | Bibliografía (Caps. 4, 8, 17) | Secciones 4, 5, 6 |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2011.pdf` | Parcial oficial | Secciones 3, 7 |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2012.pdf` | Parcial oficial | Secciones 3, 7 |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2014.pdf` | Parcial oficial | Sección 7 |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2015.pdf` | Parcial oficial | Sección 7 |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2016.pdf` | Parcial oficial | Sección 7 |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2017.pdf` | Parcial oficial | Secciones 3, 8 |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2018.pdf` | Parcial oficial | Sección 7 |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2020.pdf` | Parcial oficial | Sección 7 |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solParcial2021.pdf` | Parcial oficial | Sección 7 |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/solSegundoParcial2022.pdf` | Parcial oficial | Sección 7 |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2024/solSegundoParcialAC2024.pdf` | Parcial oficial | Sección 4 |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2024/Taller_Preparación_Segundo_Parcial.pdf` | Taller oficial | Sección 7 |
| `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2025/solSegundoParcialAC2025.pdf` | Parcial oficial | Sección 1 |
| `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm` | Proyecto propio (MOAB) | Sección 1 (`Laboratorio1/Documentacion/ARQUITECTURA_DEL_PROGRAMA.md`) |
| `Material_Curso/Material_Complementario_No_Oficial/Practicos_Resueltos_Estudiantes/Practico_11/Ejercicios Resueltos.pdf` | Práctico resuelto (no oficial) | Complemento práctico de jerarquía de memoria (edición 2023; contrastar con 2026) |
| `Material_Curso/Bibliografia/Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf` | Bibliografía | Cap. 6 (The Memory Hierarchy) y Cap. 9 (Virtual Memory) |
| `Material_Curso/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf` | Bibliografía | Complemento bibliográfico (Cap. 12, sec. 12-1 a 12-6, págs. 447–478) |
| `Material_Curso/Bibliografia/Computer Architecture, Sixth Edition_ A Quantitative Approach ( PDFDrive ).pdf` | Apoyo bibliográfico extra | Apoyo extra fuera del programa básico (Apéndice B, sec. B.1–B.5, págs. B-2–B-56) |
