---
titulo: "02 · Códigos y Detección/Corrección de Errores"
modulo: "02"
parcial: "1er Parcial"
tema_eva: "Temario/02_Codigos_y_errores"
estilo: "v2"
estado: "completo"
fecha: "2026-11-25"
fuentes_principales:
  - "Material_Curso/Temario/02_Codigos_y_errores/Notas_02_Codigos_y_Errores_2026_v4.5.pdf"
  - "Material_Curso/OpenFING/Teorico_2022/2022_clase_02_sistemas_numeracion_y_codificacion.md"
  - "Material_Curso/OpenFING/Teorico_2014/2014_clase_03_codigos_y_errores.md"
fuentes_complementarias:
  - "Material_Curso/Temario/03_Representacion_interna_de_datos/Practico01_2026.pdf"
  - "Material_Curso/OpenFING/Practico_2020/2020_practico_01_ej04.md"
  - "Material_Curso/Material_Complementario_No_Oficial/Practicos_Resueltos_Estudiantes/Practico_01/Ejercicios Resueltos.pdf"
  - "Material_Curso/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf"
  - "Material_Curso/Bibliografia/Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf"
  - "Material_Curso/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf"
---

# 02 · Códigos y Detección/Corrección de Errores

> **Material de estudio integrado (Estilo v2)** · Arquitectura de Computadoras (Facultad de Ingeniería, UdelaR)
>
> **Cobertura de fuentes:** Apunte oficial `Notas_02_Codigos_y_Errores_2026_v4.5.pdf`, `Clase 02 (2022)` (`00:35–02:15`), `Clase 03 (2014)`, Práctico 1 (2026), Primer Parcial 2026 y Stallings Cap. 5 sec. 5.2.

## Guía rápida de evaluación en el Primer Parcial

| Qué suele evaluarse | Dónde está en esta guía |
|---|---|
| Códigos ponderados, Gray, BCD, ASCII y UTF-8 | Sección 1 |
| Distancia de Hamming, paridad y código Hamming / SECDED | Sección 2 |
| Ejercicios resueltos de Hamming y SECDED | Sección 3 |

## 1. Codificación binaria, códigos ponderados/no ponderados y caracteres

> **Siglas de esta sección**
> - **ASCII** (*American Standard Code for Information Interchange*): estándar estadounidense de 7 bits para intercambio de caracteres
> - **ASCIIZ** (*ASCII Zero-terminated*): cadena de caracteres terminada con el carácter nulo (`0x00`)
> - **BCD** (*Binary Coded Decimal*): decimal codificado en binario (4 bits por dígito decimal)
> - **CR / LF** (*Carriage Return / Line Feed*): caracteres de control `0x0D` (retorno de carro) y `0x0A` (avance de línea)
> - **IANA** (*Internet Assigned Numbers Authority*): autoridad de asignación de parámetros de Internet
> - **IBM437 / CP437** (*Code Page 437*): extensión de 8 bits de IBM sobre ASCII para las primeras computadoras personales
> - **ISO** (*International Organization for Standardization*): organización internacional de normalización
> - **MSB / LSB** (*Most Significant Bit / Least Significant Bit*): bit más significativo y bit menos significativo
> - **NUL** (*Null character*): carácter de código `0x00` usado como marcador de fin de cadena
> - **UCS** (*Universal Character Set*): conjunto universal de caracteres de Unicode / ISO 10646
> - **UTF-8 / UTF-16** (*Unicode Transformation Format 8 / 16*): codificaciones de largo variable para puntos de código Unicode

> **Fuente (apuntes oficiales, Clases 03–04 (2022) y Clase 03 (2014)):** Síntesis de `T02_2026_apunte_cap02_codigos_y_errores_v4.5.pdf` (pág. PDF 2), `T02_2026_apunte_cap03_representacion_interna_v5.pdf` (págs. PDF 2–8, 14–15), `T02_2022_clase_03_representacion_interna_datos_1.md` (`p001`–`p013`), `T02_2022_clase_04_representacion_interna_datos_2.md` (`p008`–`p014`), `T02_2014_clase_03_codigos_y_errores.md` (`p009`–`p018`), más complemento estándar de teoría de códigos digitales (códigos Gray y exceso-3) y puente con `T03_2020_practico_03_ej04_ej07_ej11.md` (`p001`, `00:00:01–00:04:58`).

### 1.1 Naturaleza contextual de los códigos binarios

La unidad mínima de información es el **bit** (`0` o `1`). Una sucesión ordenada de `n` bits forma una **palabra de largo `n`** (si `n = 8`, se llama **byte**; si `n = 4`, **nibble**). El apunte distingue dos sentidos del término **código**: una **palabra de código** es una tira binaria concreta, mientras que un **sistema de codificación** es el conjunto de palabras válidas junto con la regla que asigna cada objeto de información a una de ellas (`T02_2026_apunte_cap02_codigos_y_errores_v4.5.pdf`, pág. PDF 2).

La computadora no "sabe" si una tira de bits representa una letra, un entero negativo, un dígito decimal o un número real: el hardware solo ejecuta operaciones lógicas y aritméticas sobre bits. Por ello, **la representación interna es siempre contextual** (`Clase 03 (2022)`, `00:05:02–00:15:04`).

```mermaid
flowchart LR
    BITS["Misma tira en memoria: 0100 0001 (0x41)"] -->|"Contexto: caracter ASCII"| C1["Letra mayuscula 'A'"]
    BITS -->|"Contexto: natural 8 bits"| C2["Entero sin signo 65"]
    BITS -->|"Contexto: Ca2 de 8 bits"| C3["Entero con signo +65"]
    BITS -->|"Contexto: BCD desempaquetado"| C4["Invalido si exige 0..9 por nibble"]
    BITS -->|"Contexto: instrucciones CPU"| C5["Codigo de instruccion o dato"]
```

### 1.2 Códigos ponderados frente a códigos no ponderados

*Nota de trazabilidad:* El curso trata explícitamente el binario natural, `BCD` empaquetado, `2 de 5` y la codificación de caracteres (`T02_2026_apunte_cap02_codigos_y_errores_v4.5.pdf` págs. PDF 7–8; `T02_2026_apunte_cap03_representacion_interna_v5.pdf` págs. PDF 14–15). La clasificación general en **ponderados vs. no ponderados** y los códigos **Exceso-3** y **Gray** se incorporan como complemento clásico de teoría de códigos digitales (y fundamento del orden de celdas `00, 01, 11, 10` en mapas de Karnaugh visto en `Práctico 2 (2020)`, `00:00:01–00:04:58`).

- **Código ponderado:** cada posición de bit $i$ posee un peso fijo $w_i$, de modo que el valor codificado es $\sum b_i \cdot w_i$. Ejemplos: binario natural (pesos $2^i$) y **`BCD` 8421** (cada dígito decimal `0..9` usa 4 bits con pesos `8, 4, 2, 1`).
  - **Decimal empaquetado (`Packed BCD`):** guarda dos dígitos por byte (uno por nibble) y reserva el último nibble derecho como marca de fin y signo: `1100` (`0xC`) para positivo, `1101` (`0xD`) para negativo y `1111` (`0xF`) para sin signo (`T02_2026_apunte_cap03_representacion_interna_v5.pdf`, pág. PDF 15). Por ejemplo, `+123` ocupa 2 bytes: `0x12 0x3C` (`Clase 04 (2022)`, `01:00:32–01:05:41`).
- **Código no ponderado:** las posiciones de bits no tienen pesos fijos aditivos, sino propiedades geométricas, de adyacencia o de redundancia:
  - **Exceso-3 (`XS-3`, complemento teórico):** suma `3` (`0011`) a cada dígito `BCD` (`0 -> 0011`, `9 -> 1100`). Es **autocomplementario** respecto a 9 (invertir los 4 bits del código de `d` da el código de `9 - d`, lo cual simplifica la resta decimal en hardware antiguo) y evita la palabra `0000` para representar dígitos válidos.
  - **Código Gray (código binario reflejado, complemento teórico):** dos valores consecutivos difieren en **exactamente un bit** (distancia 1). Se construye por reflexión especular o mediante $g_{n-1}=b_{n-1}$ y $g_i = b_{i+1} \oplus b_i$. Evita estados transitorios falsos en codificadores mecánicos/ópticos y es la base de las coordenadas `00, 01, 11, 10` de los mapas de Karnaugh (`Práctico 2 (2020)`, `00:00:01–00:04:58`).
  - **Código 2 de 5 (`T02_2026_apunte_cap02_codigos_y_errores_v4.5.pdf`, págs. PDF 7–8):** código no ponderado de 5 bits donde toda palabra válida tiene exactamente **dos `1`s y tres `0`s** ($\binom{5}{2} = 10$ palabras válidas para `0..9`), logrando distancia mínima `2`. En el código de barras **Entrelazado 2 de 5**, los dígitos van de a pares: las barras oscuras codifican el primer dígito y los espacios claros intercalados codifican el segundo (`f` = barra fina, `A` = barra ancha).

```text
Comparativa para dígitos decimales 0..9 (4 bits, salvo 2 de 5 que usa 5 bits):
  Dígito | BCD (8421) | Exceso-3 | Gray (4 bits) | 2 de 5 (curso)
  -------+------------+----------+---------------+---------------
    0    |    0000    |   0011   |     0000      |     01100
    1    |    0001    |   0100   |     0001      |     11000
    2    |    0010    |   0101   |     0011      |     10100
    3    |    0011    |   0110   |     0010      |     10010
    4    |    0100    |   0111   |     0110      |     10001
    5    |    0101    |   1000   |     0111      |     01010
    6    |    0110    |   1001   |     0101      |     01001
    7    |    0111    |   1010   |     0100      |     00110
    8    |    1000    |   1011   |     1100      |     00101
    9    |    1001    |   1100   |     1101      |     00011
```

### 1.3 Codificación de caracteres y cadenas (`ASCII`, `UTF-8`, `ASCIIZ`)

> **Fuente:** `T02_2026_apunte_cap03_representacion_interna_v5.pdf` (págs. PDF 2–8) y `T02_2022_clase_03_representacion_interna_datos_1.md` (`p004`–`p013`).

- **`ASCII` (7 bits, 128 símbolos):** los 3 bits más significativos seleccionan la columna (`0..7`) y los 4 bits menos significativos la fila (`0..F`). Aunque es de 7 bits, en máquinas orientadas a byte se almacena en 8 bits con el `MSB` en `0`.
  - **Columnas `0` y `1` (`00h..1Fh`, más `7Fh DEL`):** caracteres de control no imprimibles (`00h NUL`, `02h STX`, `03h ETX`, `06h ACK`, `0Ah LF`, `0Ch FF`, `0Dh CR`, `15h NAK`, `1Bh ESC`).
  - **Dígitos `'0'..'9'` (`30h..39h`):** los 4 bits bajos coinciden con el valor numérico del dígito (`0..9`), propiedad clave para convertir carácter a dígito mediante máscara `& 0x0F` o restando `'0'` (`Clase 04 (2022)`, `00:40:18–00:50:25`).
  - **Mayúsculas `'A'..'Z'` (`41h..5Ah`) y minúsculas `'a'..'z'` (`61h..7Ah`):** difieren únicamente en el bit 5 (`0x20 = 32`), lo que permite convertir de minúscula a mayúscula restando `0x20` (como en `ToUpper` del Taller 7).
- **Extensiones de 8 bits:** al faltar letras como `ñ`, vocales acentuadas o `£`, surgieron variantes nacionales de 7 bits (ej. impresoras Epson) y códigos de 8 bits compatibles con `ASCII` en `00h..7Fh`: **`IBM437`** (agregaba letras occidentales y caracteres gráficos de recuadros) e **`ISO-8859-1`** / `Windows-1252` (incompatibles entre sí en la mitad alta `80h..FFh`, causa clásica de textos corruptos cuando emisor y receptor no acuerdan la codificación).
- **`Unicode` (`ISO 10646`) y `UTF-8`:** asigna un **punto de código** (`U+hhhh`) a cada símbolo de casi todos los sistemas de escritura y notaciones científicas. **`UTF-8`** codifica esos puntos en **largo variable (1 a 4 bytes en la práctica actual; hasta 6 en la especificación histórica del apunte)** manteniendo compatibilidad binaria exacta con `ASCII` en 1 byte (`0xxxxxxx`):

```text
Esquema de bits en UTF-8 (T02_2026_apunte_cap03_representacion_interna_v5.pdf, pág. PDF 8):
  U-00000000 .. U-0000007F : 0xxxxxxx                                     (1 B, idéntico a ASCII)
  U-00000080 .. U-000007FF : 110xxxxx 10xxxxxx                            (2 B, p. ej. ñ, á)
  U-00000800 .. U-0000FFFF : 1110xxxx 10xxxxxx 10xxxxxx                   (3 B, silábicos/asiáticos)
  U-00010000 .. U-001FFFFF : 11110xxx 10xxxxxx 10xxxxxx 10xxxxxx          (4 B, planos suplementarios)
```

- **Representación de cadenas (*strings*):**
  1. **Largo fijo:** rígida y desperdicia memoria si la cadena es corta.
  2. **Terminada en marca especial (`ASCIIZ`, usada por lenguaje C):** almacena los caracteres consecutivamente y cierra con `NUL` (`0x00`). Una cadena de `L` caracteres ocupa **`L + 1` bytes** (`Clase 04 (2014)`, `00:00:00–00:04:59`).
  3. **Tipo registro (`largo + caracteres`, usada en Pascal/BASIC):** antepone un entero con la longitud seguido de los `L` caracteres.

---

---

## 2. Teoría de detección y corrección de errores y código de Hamming

> **Siglas de esta sección**
> - **CRC** (*Cyclic Redundancy Check*): código de redundancia cíclica basado en polinomios binarios
> - **ECC** (*Error Correcting Code*): código corrector de errores (usado en memorias de servidores)
> - **RAM** (*Random Access Memory*): memoria principal de acceso aleatorio (fallas independientes)
> - **SECDED** (*Single Error Correction, Double Error Detection*): corrección de 1 error y detección de 2 errores
> - **UIT / CCITT** (*Unión Internacional de Telecomunicaciones*): organismo de normalización en comunicaciones
> - **XOR**: disyunción lógica exclusiva ($\oplus$, vale `1` si sus entradas difieren)

> **Fuente (apunte oficial, Clase 03 (2014) y Stallings):** Síntesis de `T02_2026_apunte_cap02_codigos_y_errores_v4.5.pdf` (págs. PDF 2–11), `T02_2014_clase_03_codigos_y_errores.md` (`p001`–`p009`), `2026_parcial_1_solucion.pdf` (págs. PDF 1 y 6) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Sec. 5.2, págs. PDF 192–196).

### 2.1 Redundancia, hipótesis de falla y distancia de Hamming

Todo mecanismo de detección o corrección de errores se basa en introducir **redundancia**: el número de palabras válidas del código debe ser estrictamente menor que las $2^n$ tiras posibles de $n$ bits. La eficacia del método depende de dos hipótesis estadísticas (`T02_2026_apunte_cap02_codigos_y_errores_v4.5.pdf`, pág. PDF 6):

1. La probabilidad $p_b$ de que falle un bit es baja.
2. Las fallas de distintos bits son **estadísticamente independientes** (luego la probabilidad de que fallen dos bits simultáneamente es $p_b^2 \ll p_b$).

Esta hipótesis se cumple bien en bancos de memoria **RAM**, pero **no** en medios de almacenamiento serial (discos magnéticos/ópticos) ni en líneas de transmisión, donde predominan los **errores en ráfaga** (varios bits contiguos alterados a la vez).

La **distancia de Hamming** $d(a, b)$ entre dos palabras binarias de igual longitud es la cantidad de posiciones en que difieren, es decir, el número de unos en $a \oplus b$. Cumple simetría ($d(a,b)=d(b,a)$), identidad ($d(a,b)=0 \iff a=b$) y desigualdad triangular ($d(a,b)+d(b,c)\ge d(a,c)$). Se define la **distancia mínima del código** $d_{\min}$ como el menor $d(a,b)$ entre todo par de palabras válidas distintas.

```text
Interpretación geométrica (esferas en el hipercubo {0,1}^n, cap02 pág. PDF 4):
  Palabra válida A          Palabra válida B
        ( A ) <--- d_min ---> ( B )

  - Para DETECTAR hasta e errores: ninguna palabra a distancia <= e de A puede coincidir con B.
      Condición: e < d_min  <=>  e_max_det = d_min - 1

  - Para CORREGIR hasta e errores: las esferas de radio e centradas en A y B deben ser DISJUNTAS.
      Condición: e < d_min / 2  <=>  e_max_corr = floor((d_min - 1) / 2)

  Resumen por distancia mínima:
    d_min = 1 -> detecta 0, corrige 0  (sin protección)
    d_min = 2 -> detecta 1, corrige 0  (paridad simple, código 2 de 5)
    d_min = 3 -> detecta 2, corrige 1  (Hamming clásico: e_det=2 si no corrige, o corrige 1)
    d_min = 4 -> detecta 3, corrige 1  (SECDED: corrige 1 y detecta 2 simultáneamente)
```

### 2.2 Comparativa de mecanismos de detección y corrección

| Mecanismo | Estrategia | $d_{\min}$ | Detecta | Corrige | Escenario ideal |
|---|---|---|---|---|---|
| **Paridad simple** (par o impar) | Agrega 1 bit $P = b_0 \oplus \dots \oplus b_{n-1}$ (o negado) | `2` | 1 bit (o cualquier impar) | `0` | Detección básica en fallas independientes |
| **Paridad horizontal + vertical** | Bit de paridad por fila + palabra de paridad por columna | `4` (bloque) | Múltiples patrones | **1 bit** (cruce fila/col.) | Bloques matriciales (ej. `8x8`, Taller Prep. P1 2024) |
| **Código 2 de 5** | Solo palabras de 5 bits con exactamente dos `1`s | `2` | 1 bit | `0` | Dígitos decimales y códigos de barras |
| **Hamming `(n, k)`** | `p` bits de paridad en potencias de 2 cubriendo subconjuntos | `3` | Hasta 2 (sin corregir) | **1 bit** | Memorias principales (`RAM` con `ECC`) |
| **Hamming extendido (`SECDED`)** | Hamming `(n, k)` + 1 bit de paridad global sobre los `n` bits | `4` | Hasta 3 (sin corregir) | **1 bit y detecta 2** | Servidores y centros de datos |
| **Checksum** | Suma entera módulo $2^n$ (o Ca2 en Taller 2) agregada al final | Variable | Ráfagas simples | `0` | Bloques de texto/red livianos |
| **CRC** | Resto polinómico $R(x)$ de $x^r M(x) / G(x)$ sobre $\text{GF}(2)$ | Variable | **Ráfagas de hasta `r` bits** | `0` (en uso estándar) | Discos, Ethernet, enlaces serie (`CRC-16`, `CRC-32`) |

### 2.3 Construcción completa del código corrector de Hamming y síndrome

Para proteger `k` bits de datos y poder corregir cualquier error de **1 bit**, se añaden `p` bits de paridad que deben distinguir los `p + k` posibles bits errados más `1` estado de "sin error":

```text
Condición de suficiencia para corregir 1 error:
  2^p >= p + k + 1

Tabla oficial de bits de redundancia (cap02 pág. PDF 5):
  k =   4 -> p = 3   (2^3 =   8 >= 3 +   4 + 1 =   8)  -> Hamming(7, 4), sobrecarga 75%
  k =   8 -> p = 4   (2^4 =  16 >= 4 +   8 + 1 =  13)  -> Hamming(12, 8), sobrecarga 50%
  k =  16 -> p = 5   (2^5 =  32 >= 5 +  16 + 1 =  22)  -> Hamming(21, 16), sobrecarga 31%
  k =  32 -> p = 6   (2^6 =  64 >= 6 +  32 + 1 =  39)  -> Hamming(38, 32), sobrecarga 18.8%
  k =  64 -> p = 7   (2^7 = 128 >= 7 +  64 + 1 =  72)  -> Hamming(71, 64), sobrecarga 10.9%
  k = 128 -> p = 8   (2^8 = 256 >= 8 + 128 + 1 = 137)  -> Hamming(136, 128), sobrecarga 6.3%
```

En la convención oficial del curso (`T02_2026_apunte_cap02_codigos_y_errores_v4.5.pdf`, págs. PDF 8–9), para `k = 4` y `p = 3` las posiciones se numeran de **derecha a izquierda** de `1` a `7`: los bits de paridad (`p1, p2, p3`) ocupan las **potencias de 2** (`1, 2, 4`) y los bits de datos (`a1, a2, a3, a4`) ocupan las restantes (`3, 5, 6, 7`):

```text
Posición (binario):   7 (111)   6 (110)   5 (101)   4 (100)   3 (011)   2 (010)   1 (001)
Bit ubicado       :     a4        a3        a2        p3        a1        p2        p1
----------------------+---------+---------+---------+---------+---------+---------+---------
s0 (bit 0 = 1)    :     X                   X                   X                   X
s1 (bit 1 = 1)    :     X         X                             X         X
s2 (bit 2 = 1)    :     X         X         X         X

Ecuaciones de generación (paridad par):
  p1 = a4 XOR a2 XOR a1       (cubre posiciones con bit 0 en 1: 1, 3, 5, 7)
  p2 = a4 XOR a3 XOR a1       (cubre posiciones con bit 1 en 1: 2, 3, 6, 7)
  p3 = a4 XOR a3 XOR a2       (cubre posiciones con bit 2 en 1: 4, 5, 6, 7)

Ecuaciones de verificación / síndrome al recibir:
  s0 = p1 XOR a4 XOR a2 XOR a1
  s1 = p2 XOR a4 XOR a3 XOR a1
  s2 = p3 XOR a4 XOR a3 XOR a2
  Síndrome S = (s2 s1 s0)_2   -> si S = 0: sin error; si S != 0: invertir bit en posición S
```

```mermaid
flowchart TD
    IN["Datos k bits + paridad p en potencias de 2"] --> GEN["Emisor: calcula cada p_i con XOR y transmite n = p + k bits"]
    GEN --> CH["Canal o memoria: posible alteracion de 0 o 1 bit"]
    CH --> SYN["Receptor: recalcula sindrome S = s_{p-1}...s1 s0"]
    SYN --> CHK{"S == 0?"}
    CHK -->|"Si"| OK["Dato integro (extrae los k bits de datos)"]
    CHK -->|"No (S != 0)"| FIX["Invierte el bit en la posicion S y extrae datos"]
    FIX -.->|"Con bit global p0 (SECDED)"| SEC{"Paridad global?"}
    SEC -.->|"Impar y S != 0"| C1["1 error corregible"]
    SEC -.->|"Par y S != 0"| D2["2 errores detectados (no corregibles)"]
```

---

---

## 3. Práctica integrada: Códigos de Hamming y SECDED

> **Siglas de esta sección**
> - **Ca2**: Complemento a 2 · **MSB / LSB**: bit más / menos significativo (*Most / Least Significant Bit*)
> - **IEEE 754**: estándar de representación en punto flotante · **SECDED**: corrección de error simple y detección de doble (*Single Error Correction, Double Error Detection*)

> **Fuente (evaluaciones oficiales y resolución verificada):** Enunciados oficiales de `T02_2026_practico_01_errores_y_representacion.pdf`, `T02_2026_practico_02_representacion_en_programas.pdf`, `T02_2026_taller_01_representacion_datos.pdf`, `T02_2026_taller_02_punto_flotante_y_programas.pdf`, `2022_parcial_1_solucion.pdf`, `2024_parcial_1_solucion.pdf`, `2024_simulacro_parcial_1.pdf`, `2025_parcial_1_solucion.pdf` y `2026_parcial_1_solucion.pdf`; cálculos y programas en C verificados de forma independiente.

### 3.1 Códigos de Hamming y SECDED — *Práctico 1 (2026) · Ej. 1.2 y Ej. 2* + *1er Parcial 2026 · Preg. 4*

**A) Codificar `1001` en Hamming `(7,4)` (*Práctico 1 (2026) · Ej. 1.2*):** con `m4 m3 m2 m1 = 1 0 0 1` y orden `m4 m3 m2 p3 m1 p2 p1`:

```text
Datos: m4 = 1, m3 = 0, m2 = 0, m1 = 1
  p1 = m4 XOR m2 XOR m1 = 1 XOR 0 XOR 1 = 0
  p2 = m4 XOR m3 XOR m1 = 1 XOR 0 XOR 1 = 0
  p3 = m4 XOR m3 XOR m2 = 1 XOR 0 XOR 0 = 1

Palabra transmitida (m4 m3 m2 p3 m1 p2 p1):  1 0 0 1 1 0 0  (1001100)
```

**B) Decodificar mensaje `BCD` en Hamming `(7,4)` (*Práctico 1 (2026) · Ej. 2*):** palabras recibidas `1001000 – 0000000 – 1110100 – 0001111`:

```text
Palabra 1: 1 0 0 0 1 0 0? ¡Cuidado! Leer exactamente m4 m3 m2 p3 m1 p2 p1 = 1 0 0 1 0 0 0
  s0 = p1 XOR m4 XOR m2 XOR m1 = 0 XOR 1 XOR 0 XOR 0 = 1
  s1 = p2 XOR m4 XOR m3 XOR m1 = 0 XOR 1 XOR 0 XOR 0 = 1
  s2 = p3 XOR m4 XOR m3 XOR m2 = 1 XOR 1 XOR 0 XOR 0 = 0
  S = (011)_2 = 3 -> error en posición 3 (m1): 1001[0]00 -> 1001100 -> BCD = 1001 = 9

Palabra 2: 0 0 0 0 0 0 0
  s0 = 0, s1 = 0, s2 = 0 -> S = 0 -> sin error -> BCD = 0000 = 0

Palabra 3: 1 1 1 0 1 0 0
  s0 = 0 XOR 1 XOR 1 XOR 1 = 1
  s1 = 0 XOR 1 XOR 1 XOR 1 = 1
  s2 = 0 XOR 1 XOR 1 XOR 1 = 1
  S = (111)_2 = 7 -> error en posición 7 (m4): [1]110100 -> 0110100 -> BCD = 0111 = 7

Palabra 4: 0 0 0 1 1 1 1
  s0 = 1 XOR 0 XOR 0 XOR 1 = 0
  s1 = 1 XOR 0 XOR 0 XOR 1 = 0
  s2 = 1 XOR 0 XOR 0 XOR 0 = 1
  S = (100)_2 = 4 -> error en posición 4 (p3): 000[1]111 -> 0000111 -> BCD = 0001 = 1

Mensaje decimal decodificado: 9071
```

**C) Hamming `(7,4)` con bit de paridad global `SECDED` (*1er Parcial 2026 · Pregunta 4*, págs. PDF 1 y 6):**
- **Distancia de Hamming `(7,4)`:** `d = 3`, porque todo bit de datos participa en al menos `2` bits de paridad (`a1, a2, a3` en 2; `a4` en 3); cambiar 1 bit de datos altera al menos `1 + 2 = 3` bits en la palabra de código (y cambiar dos bits de datos nunca produce otra palabra válida a distancia < 3).
- **Agregando paridad global (XOR de los 7 bits):** la distancia sube a **`d = 4`**. Si cambia 1 bit de datos, cambian al menos 3 bits en los 7 originales (impar), por lo que el bit global también cambia (`3 + 1 = 4`); si se cambia el bit `a4` junto con sus 3 paridades (4 bits en Hamming, par), la distancia ya es `4`.
- **Detección pura (sin corregir):** un código de distancia `4` detecta hasta `d - 1 = 3` errores.

```mermaid
flowchart LR
    D["Palabra recibida (7 u 8 bits)"] --> S["Calcular bits de síndrome"]
    S -->|"Síndrome = 0"| OK["Sin error detectado"]
    S -->|"Síndrome != 0 y paridad impar"| COR["Error simple corregible (flip bit síndrome)"]
    S -->|"Síndrome != 0 y paridad par"| DED["Doble error detectado (no corregible)"]
```
---

## 4. Profundización bibliográfica (Morris Mano, Stallings y CS:APP)

> **Siglas de esta sección**
- **ASCII** (*American Standard Code for Information Interchange*): código alfanumérico de 7 bits
- **BCD** (*Binary-Coded Decimal*): decimal codificado en binario
- **XOR** (*Exclusive-OR*): compuerta lógica O-exclusiva

> **Fuente (bibliografía complementaria):** Morris Mano (3.ª ed., Cap. 3, sec. 3-5 y 3-6, págs. 84–89), William Stallings (8.ª ed., Cap. 5, sec. 5.2, pág. 169) y Bryant & O'Hallaron (CS:APP 3.ª ed., Cap. 2, sec. 2.1.4, pág. 85).

| Concepto | Aporte de Morris Mano (3.ª ed.) | Conexión con el curso |
|---|---|---|
| **Código Gray y transición única** | Explica que al pasar de `9` (`1101`) a `0` (`0000`) en los primeros 10 valores de Gray cambiarían 3 bits; por eso en aplicaciones decimales se toman las 10 entradas centrales (`0010` a `1100`) (*sec. 3-5, pág. 87*). | Refuerza por qué Gray se usa en ejes de codificación física y mapas de Karnaugh donde solo debe cambiar 1 bit por paso. |
| **Generación de paridad con `XOR`** | Formaliza que `P(even)` es el `XOR` de las variables de datos (`P = x ⊕ y ⊕ z`), mientras que `P(odd)` es su complemento (*sec. 3-6, pág. 89*). | Base circuital directa de los bits de paridad en Hamming `(7,4)` y `SECDED`. |
| **Retransmisión vs. corrección** | Distingue detección con retransmisión (cuando los errores son infrecuentes) frente a códigos autocorrectores cuando el canal no puede retransmitir (*sec. 3-6, pág. 88*). | Complementa el análisis de distancia mínima de Hamming en [`Notas_02_Codigos_y_Errores_2026_v4.5.pdf`](../Material_Curso/Temario/02_Codigos_y_errores/Notas_02_Codigos_y_Errores_2026_v4.5.pdf). |

---

## Anexo A: Siglas y variables de este documento

> **Fuente:** Consolidado de las Notas de Teórico (`T02_2026_apunte_cap02_codigos_y_errores_v4.5.pdf`, `T02_2026_apunte_cap03_representacion_interna_v5.pdf`), prácticos/talleres 2026 y `Laboratorio1/Documentacion/CONCEPTOS_DE_8086.md`.

| Sigla / Símbolo | Inglés / Origen | Significado en español |
|---|---|---|
| **ABB** | — | Árbol Binario de Búsqueda |
| **ALU** | *Arithmetic Logic Unit* | Unidad aritmético-lógica |
| **ASCII / ASCIIZ** | *American Standard Code for Information Interchange / Zero* | Estándar de caracteres de 7 bits / cadena terminada en `0x00` |
| **BCD** | *Binary Coded Decimal* | Decimal codificado en binario (4 bits por dígito) |
| **C / CF** | *Carry Flag* | Bandera de acarreo o préstamo (desborde sin signo) |
| **Ca1 / Ca2** | — | Complemento a 1 / Complemento a 2 |
| **CR / LF** | *Carriage Return / Line Feed* | Caracteres de control `0x0D` y `0x0A` |
| **CRC** | *Cyclic Redundancy Check* | Código de redundancia cíclica polinómica |
| **$d_{\min}$** | — | Distancia mínima de Hamming entre dos palabras válidas de un código |
| **$d$ / bias** | *Displacement / Bias* | Desplazamiento o sesgo en representación desplazada y exponentes IEEE 754 |
| **ECC** | *Error Correcting Code* | Código corrector de errores (usado en memorias) |
| **$F$ / $E$ / $S$** | *Fraction / Exponent / Sign* | Campos de fracción, exponente desplazado y signo en IEEE 754 |
| **$f$ (o $q$)** | — | Cantidad de bits dedicados a la parte fraccionaria en punto fijo |
| **IBM437** | *IBM Code Page 437* | Extensión de 8 bits de IBM sobre ASCII |
| **IEEE** | *Institute of Electrical and Electronics Engineers* | Instituto autor del estándar 754 de punto flotante |
| **ISO** | *International Organization for Standardization* | Organización internacional de normalización |
| **LSB / MSB** | *Least / Most Significant Bit* | Bit menos significativo y bit más significativo |
| **N / SF** | *Negative / Sign Flag* | Bandera de signo negativo (`MSB` del resultado) |
| **NaN** | *Not a Number* | Valor especial de resultado numérico indeterminado o inválido |
| **NUL** | *Null character* | Carácter nulo (`0x00`) |
| **RAM** | *Random Access Memory* | Memoria de acceso aleatorio (lectura y escritura) |
| **SECDED** | *Single Error Correction, Double Error Detection* | Corrección de 1 error y detección de 2 errores |
| **UCS** | *Universal Character Set* | Conjunto universal de caracteres de Unicode / ISO 10646 |
| **ULP** | *Unit in the Last Place* | Peso del bit menos significativo de la mantisa en punto flotante |
| **UTF-8 / UTF-16** | *Unicode Transformation Format* | Codificaciones de largo variable para Unicode |
| **V / OF** | *oVerflow Flag* | Bandera de desbordamiento en complemento a 2 |
| **VACIO** | — | Constante centinela `0x8000` (`-32768`) en `obligatorio.asm` (Lab 1) |
| **XOR ($\oplus$)** | *Exclusive OR* | Operación lógica O exclusivo |
| **XS-3** | — | Código Exceso-3 (no ponderado y autocomplementario) |
| **Z / ZF** | *Zero Flag* | Bandera de resultado igual a cero |

---

---

## Anexo B: Registro completo de fuentes citadas

| Archivo en el repositorio | Tipo | Secciones respaldadas |
|---|---|---|
| `Material_Curso/Temario/02_Codigos_y_errores/Notas_02_Codigos_y_Errores_2026_v4.5.pdf` | Apunte oficial | Portada, Secciones 1, 2, Anexo A |
| `Material_Curso/OpenFING/Teorico_2022/2022_clase_03_representacion_interna_datos_1.md` | Transcripción clase | Portada, Secciones 1, 3 |
| `Material_Curso/OpenFING/Teorico_2022/2022_clase_04_representacion_interna_datos_2.md` | Transcripción clase | Portada, Secciones 1, 3, 4, 5, 6 |
| `Material_Curso/OpenFING/Teorico_2014/2014_clase_03_codigos_y_errores.md` | Transcripción clase | Secciones 1, 2 |
| `Material_Curso/OpenFING/Practico_2020/2020_practico_03_ej04_ej07_ej11.md` | Transcripción práctico | Sección 1 (mapas de Karnaugh y Gray) |
| `Material_Curso/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` | Bibliografía | Secciones 2, 6 |
| `Laboratorio1/Documentacion/CONCEPTOS_DE_8086.md` | Guía puente Lab 1 | Sección 4 |
| `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm` | Proyecto propio | Sección 4 |
| `Material_Curso/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf` | Bibliografía | Complemento bibliográfico (Cap. 3, sec. 3-5 y 3-6, págs. 84–89) |
