---
titulo: "03 · Representación Interna de Datos"
modulo: "03"
parcial: "1er Parcial"
tema_eva: "Temario/03_Representacion_interna_de_datos"
estilo: "v2"
estado: "completo"
fecha: "2026-11-25"
fuentes_principales:
  - "Material_Curso/Temario/03_Representacion_interna_de_datos/Notas_03_Representacion_Interna_de_Datos_2026_v5.pdf"
  - "Material_Curso/OpenFING/Teorico_2022/2022_clase_03_representacion_interna_datos_1.md"
  - "Material_Curso/OpenFING/Teorico_2022/2022_clase_04_representacion_interna_datos_2.md"
fuentes_complementarias:
  - "Material_Curso/Temario/03_Representacion_interna_de_datos/Practico01_2026.pdf"
  - "Material_Curso/Temario/03_Representacion_interna_de_datos/Practico02.pdf"
  - "Material_Curso/Temario/03_Representacion_interna_de_datos/taller01-letra.pdf"
  - "Material_Curso/Temario/03_Representacion_interna_de_datos/2026-Taller02-punto-flotante-y-programas.pdf"
  - "Material_Curso/Material_Complementario_No_Oficial/Practicos_Resueltos_Estudiantes/Practico_01/Ejercicios Resueltos.pdf"
  - "Material_Curso/Material_Complementario_No_Oficial/Practicos_Resueltos_Estudiantes/Practico_02/Ejercicios Resueltos.pdf"
  - "Material_Curso/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf"
  - "Material_Curso/Bibliografia/Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf"
  - "Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm"
  - "Material_Curso/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf"
---

# 03 · Representación Interna de Datos

> **Material de estudio integrado (Estilo v2)** · Arquitectura de Computadoras (Facultad de Ingeniería, UdelaR)
>
> **Cobertura de fuentes:** Apunte oficial `Notas_03_Representacion_Interna_de_Datos_2026_v5.pdf`, `Clases 03–04 (2022)`, `Clases 04–05 (2014)`, Prácticos 1–2, Talleres 1–2, Parciales 1 (2024–2026), CS:APP Cap. 2 y Lab 1 (`0x8000`).

## Guía rápida de evaluación en el Primer Parcial

| Qué suele evaluarse | Dónde está en esta guía |
|---|---|
| Enteros sin signo, signo-magnitud, Ca1 y Ca2 | Sección 1 |
| Aritmética entera, banderas `C`, `V`/`OF`, `Z`, `N` y Lab 1 | Sección 2 |
| Decimal, punto fijo y tipo moneda | Sección 3 |
| IEEE 754 (normalizados, subnormales, NaN, redondeo) | Sección 4 |
| Representación en C y manipulación bit a bit | Sección 5 |
| Práctica integrada resuelta (P1, P2, Talleres, Parciales 1) | Sección 6 |

## 1. Representación de números enteros en n bits (sin signo y con signo)

> **Siglas de esta sección**
> - **Ca1** (*Complemento a 1*): inversión bit a bit de la representación binaria
> - **Ca2** (*Complemento a 2*): negación bit a bit más `1` módulo $2^n$ (estándar universal de enteros con signo)
> - **Desp** (*Representación por desplazamiento / exceso*): codificación mediante $N + d$ en binario natural
> - **MSB** (*Most Significant Bit*): bit más significativo ($b_{n-1}$)
> - **V&S** (*Valor absoluto y signo / Signo-magnitud*): `MSB` indica signo y $n-1$ bits indican magnitud

> **Fuente (apunte oficial, Clases 03–04 (2022) y Clase 04 (2014)):** Síntesis de `T02_2026_apunte_cap03_representacion_interna_v5.pdf` (págs. PDF 9–14), `T02_2022_clase_03_representacion_interna_datos_1.md` (`p013`–`p026`), `T02_2022_clase_04_representacion_interna_datos_2.md` (`p001`–`p003`), `T02_2014_clase_04_representacion_interna_datos_1.md` (`p002`–`p013`), `T02_2026_taller_01_representacion_datos.pdf` (pág. PDF 1) y `2024_parcial_1_solucion.pdf` (págs. PDF 1 y 3).

### 1.1 Expresión en base 2 frente a representación en `n` bits

La **expresión en base 2** de un número es una entidad matemática sin cota de longitud. En cambio, una **representación binaria en `n` bits** fija una longitud exacta (rellenando con ceros a la izquierda si faltan dígitos), lo que introduce un **rango finito** de valores representables (`Clase 03 (2022)`, `01:00:38–01:05:44`).

### 1.2 Los cinco sistemas de representación entera en `n` bits

1. **Binario natural (sin signo):** $N \in [0, 2^n - 1]$ se codifica directamente en base 2 en `n` bits. Usado para direcciones, tamaños y contadores (`unsigned`).
2. **Valor absoluto y signo:** el bit $b_{n-1}$ es el signo (`0` positivo, `1` negativo) y los bits $b_{n-2}\dots b_0$ expresan $|N|$ en base 2. Tiene **dos ceros** (`00...0` y `10...0`) y exige hardware distinto según los signos.
3. **Complemento a 1:** si $N \ge 0$ se usa su binario en `n` bits; si $N < 0$ se invierten todos los bits de $|N|$. También tiene **dos ceros** (`00...0` y `11...1`) y suma compleja (requiere acarreo cíclico o *end-around carry*).
4. **Desplazamiento (o exceso $d$):** representa $N$ mediante la expresión binaria sin signo de $N + d$ (exigiendo $N + d \ge 0$). Sus elecciones habituales son $d = 2^{n-1}$ (donde `0` queda en `10...0`) o $d = 2^{n-1} - 1$ (donde `0` queda en `01...1`, usado en exponentes IEEE 754). Es la única representación con signo que **conserva el orden relativo** al comparar códigos como naturales sin signo (`Clase 03 (2022)`, `01:35:52–01:40:58`), pero no conserva la suma porque $(N_1+d)+(N_2+d) = N_1+N_2+2d \ne N_1+N_2+d$.
5. **Complemento a 2:** si $N \ge 0$ se usa su binario en `n` bits; si $N < 0$ se toma el complemento a 2 de $|N|$:

```text
Definición formal y atajo mnemotécnico de Ca2 en n bits:
  Ca2(X) = (not(X) + 1) mod 2^n     -> equivale a 2^n - X (complemento respecto al círculo modular)

Atajo mnemotécnico (Clase 04 (2014), 00:20:19-00:25:17):
  Recorrer de derecha a izquierda copiando los bits hasta el primer '1' INCLUSIVE;
  a partir de ese bit hacia la izquierda, invertir todos los bits (0 <-> 1).
  Ejemplo (8 bits): 70 = 0100 0110 -> copia '10', invierte '010001' -> 1011 1010 (-70).

Por qué el rango es asimétrico [-2^(n-1), 2^(n-1) - 1]:
  Para n = 4, el código 1000 cumple Ca2(1000) = 1000 (su propio opuesto).
  Por convención, 1000 representa -8 (y no +8) para que TODOS los negativos tengan MSB = 1.
  Consecuencia clave: en Ca2 de n bits, el menor número (-2^(n-1)) NO tiene opuesto representable.
```

| Propiedad (para $n$ bits) | Sin signo | Valor y signo | Complemento a 1 | Desplazamiento ($d=2^{n-1}$) | Complemento a 2 |
|---|---|---|---|---|---|
| **Rango exacto** | $[0,\; 2^n - 1]$ | $[-(2^{n-1}-1),\; 2^{n-1}-1]$ | $[-(2^{n-1}-1),\; 2^{n-1}-1]$ | $[-2^{n-1},\; 2^{n-1}-1]$ | $[-2^{n-1},\; 2^{n-1}-1]$ |
| **Código del `0`** | `00...0` (único) | `00...0` y `10...0` (2) | `00...0` y `11...1` (2) | `10...0` (único) | `00...0` (único) |
| **Menor representable** | `00...0` ($0$) | `11...1` ($-(2^{n-1}-1)$) | `10...0` ($-(2^{n-1}-1)$) | `00...0` ($-2^{n-1}$) | `10...0` ($-2^{n-1}$) |
| **Mayor representable** | `11...1` ($2^n-1$) | `01...1` ($2^{n-1}-1$) | `01...1` ($2^{n-1}-1$) | `11...1` ($2^{n-1}-1$) | `01...1` ($2^{n-1}-1$) |
| **Preserva el orden** | **Sí** | No (`MSB=1` en neg.) | No (`MSB=1` en neg.) | **Sí** | No (`MSB=1` en neg.) |
| **Preserva la suma binaria** | **Sí** (si cabe) | No | No (requiere ajuste) | No (sobra $d$) | **Sí** (si cabe) |
| **Preserva multiplicación HW** | **Sí** (en $2n$ bits) | No | No | No | En teoría sí ($\bmod 2^n$); en práctica HW usa $2n$ bits |

```text
Círculo modular de 4 bits (comparación entre Sin Signo, Ca2 y Desplazamiento d = 8):
  Código :  0000  0001  0010  0011  0100  0101  0110  0111 | 1000  1001  1010  1011  1100  1101  1110  1111
  Natural:     0     1     2     3     4     5     6     7 |    8     9    10    11    12    13    14    15
  Ca2    :     0    +1    +2    +3    +4    +5    +6    +7 |   -8    -7    -6    -5    -4    -3    -2    -1
  Desp(8):    -8    -7    -6    -5    -4    -3    -2    -1 |    0    +1    +2    +3    +4    +5    +6    +7
```

### 1.3 Extensión de ancho (`8 bits -> 16 bits`)

> **Fuente:** `T02_2026_taller_01_representacion_datos.pdf` (pág. PDF 1, Ej. 1e) y `T02_2026_taller_02_punto_flotante_y_programas.pdf` (pág. PDF 1, Ej. 2a).

Para preservar el valor numérico al ampliar una palabra de $n$ bits a $m > n$ bits:

- **En binario sin signo:** se rellenan con `0` los $m - n$ bits superiores (*zero-extension*).
- **En valor absoluto y signo:** se **mueve el bit de signo** al nuevo bit más significativo ($b_{m-1}$) y se rellenan con `0` los $m - n$ bits intermedios entre el nuevo signo y la magnitud original (el viejo bit de signo queda en `0`).
- **En complemento a 2 (extensión de signo):** se **replica el `MSB`** ($b_{n-1}$) en todos los $m - n$ bits nuevos a la izquierda. Si el número es negativo ($b_{n-1} = 1$), los bits añadidos son `1`s (pues en `Ca2`, añadir `1`s a la izquierda suma $-2^k + 2^{k-1} + \dots$ conservando exactamente el valor negativo).

```text
Ejemplo: extender -3 de 8 bits a 16 bits:
  En Valor y Signo (8b):  1 0000011   ->  (16b):  1 00000000 0000011  (0x8003)
  En Ca2           (8b):  1111 1101   ->  (16b):  11111111 11111101  (0xFFFD)
```

---

---

## 2. Aritmética entera, acarreo (`C`), desbordamiento (`V`/`OF`) y puente con Lab 1

> **Siglas de esta sección**
> - **ABB**: Árbol Binario de Búsqueda (estructura implementada en `obligatorio.asm`)
> - **ALU** (*Arithmetic Logic Unit*): unidad aritmético-lógica
> - **C / CF** (*Carry Flag*): bandera de acarreo o préstamo (aritmética sin signo)
> - **N / SF** (*Negative / Sign Flag*): bandera de signo (copia del `MSB` del resultado)
> - **V / OF** (*oVerflow Flag*): bandera de desbordamiento en complemento a 2
> - **Z / ZF** (*Zero Flag*): bandera de resultado igual a cero

> **Fuente (apunte oficial, Clase 04 (2022) y Lab 1):** Síntesis de `T02_2026_apunte_cap03_representacion_interna_v5.pdf` (págs. PDF 12–14), `T02_2022_clase_04_representacion_interna_datos_2.md` (`p003`–`p007`), `T02_2026_taller_01_representacion_datos.pdf` (pág. PDF 1, Ej. 1c–1d), `T02_2026_practico_01_errores_y_representacion.pdf` (pág. PDF 2, Ej. 6), `Laboratorio1/Documentacion/CONCEPTOS_DE_8086.md` (líneas 45–56) y `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm` (líneas 10, 58, 144–152, 617).

### 2.1 Por qué la suma binaria sirve para sin signo y `Ca2` (y qué pasa con la multiplicación)

En aritmética modular $\bmod 2^n$, el negativo de $X$ es $2^n - X = \text{Ca2}(X)$. Por eso el mismo circuito sumador binario calcula $A + B$ tanto para naturales como para enteros con signo, y la resta se reduce a suma: $A - B = A + \text{Ca2}(B) = A + \neg B + 1$.

En cambio, aunque la multiplicación $\bmod 2^n$ también se conservaría si truncáramos a $n$ bits, el hardware entrega el producto en **$2n$ bits** para no perder precisión con operandos pequeños (`Clase 04 (2022)`, `00:30:14–00:35:15`). Al conservar los $2n$ bits, el bit de signo de `Ca2` se rompe si multiplicamos con un algoritmo sin signo; por eso procesadores como el 8086 separan `MUL` (sin signo) de `IMUL` (con signo).

### 2.2 Diferencia crítica entre acarreo (`C`) y desbordamiento (`V`)

La `ALU` no distingue si los operandos son sin signo o `Ca2`: siempre suma en binario y calcula **ambas banderas** (`C` y `V`) para que el programador o el compilador evalúen la que corresponda (`Clase 04 (2022)`, `00:25:14–00:30:14`).

```text
Las 4 combinaciones posibles de (C, V) en suma Ca2 de 4 bits (c4 c3 c2 c1 c0):
  1) C = 0, V = 0:  5 + 2 = 7          0101 + 0010 = 0111   | acarreo: 0 0 0 0 0  (c4=0, c3=0) -> OK
  2) C = 1, V = 0:  7 + (-4) = 3       0111 + 1100 = 0011   | acarreo: 1 1 1 0 0  (c4=1, c3=1) -> OK
  3) C = 0, V = 1:  5 + 4 = +9 (!-7)   0101 + 0100 = 1001   | acarreo: 0 1 0 0 0  (c4=0, c3=1) -> OVERFLOW
  4) C = 1, V = 1: -7 + (-5) = -12(!4) 1001 + 1011 = 0100   | acarreo: 1 0 1 1 0  (c4=1, c3=0) -> OVERFLOW

Regla exacta en hardware (T02_2026_taller_01_representacion_datos.pdf, Ej. 1d):
  V = c_n XOR c_{n-1}    (acarreo saliente del MSB XOR acarreo entrante al MSB)

Equivalencia por signos de los operandos (en suma A + B = R):
  V = (A_{n-1} == B_{n-1}) AND (R_{n-1} != A_{n-1})
  Es decir: solo hay desbordamiento en Ca2 si dos sumandos de IGUAL signo producen signo OPUESTO.
  Sumar un positivo y un negativo NUNCA produce overflow en Ca2.
```

```mermaid
flowchart LR
    OP["A, B de n bits hacia sumador binario"] --> ADD["Sumador completo de n bits"]
    ADD -->|"Resultado R_n-1..R_0"| NZ["N = R_n-1  y  Z = (R == 0)"]
    ADD -->|"Acarreo saliente c_n"| CF["C = c_n (desborde sin signo)"]
    ADD -->|"c_n y c_n-1"| XORV["V = c_n XOR c_n-1 (desborde Ca2)"]
    CF -->|"Programador elige unsigned"| UJ["Saltos sin signo: JA / JB / JAE"]
    XORV -->|"Programador elige signed Ca2"| SJ["Saltos con signo: JG / JL / JGE"]
    NZ --> SJ
```

*Nota sobre la resta y la bandera `C`:* al computar $A - B$ en hardware como $A + \neg B + 1$, el acarreo saliente del sumador es $c_n = 1$ cuando $A \ge B$ sin signo (no hubo préstamo) y $c_n = 0$ cuando $A < B$ sin signo (sí hubo préstamo). En arquitecturas como x86/8086, `CF` se invierte tras restar para representar el **préstamo** (*borrow*: `CF = 1` si $A < B$). Al resolver `Práctico 1 (2026) · Ej. 6(d)`, siempre aclará explícitamente si informás `C` como préstamo (`0`) o como acarreo del sumador `A + (~B + 1)` (`1`).

### 2.3 Puente directo con el Laboratorio 1 (`obligatorio.asm`) y el 8086

> **Fuente:** `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm` (líneas 10, 58, 144–152, 617) y `Laboratorio1/Documentacion/CONCEPTOS_DE_8086.md` (líneas 45–56).

El proyecto del Laboratorio 1 ofrece dos demostraciones concretas del Tema 02 funcionando en hardware/simulador real:

1. **El centinela `VACIO equ 0x8000` (`obligatorio.asm`, línea 10):**
   En palabras de 16 bits con signo (`Ca2`, rango `[-32768, +32767]`), el patrón hexadecimal `0x8000` (`1000 0000 0000 0000_2`) representa exactamente **`-32768`**, el menor entero representable en 16 bits. Al no admitir opuesto positivo representable en 16 bits y quedar fuera del dominio de claves ingresadas, `obligatorio.asm` lo utiliza para inicializar toda el área de memoria del árbol (`mov ax, VACIO`, línea 58) y detectar nodos o hijos vacíos (`cmp cx, VACIO`, línea 148).
2. **Misma instrucción `CMP`, distinta interpretación de banderas (`Laboratorio1/Documentacion/CONCEPTOS_DE_8086.md`, líneas 49–56):**
   - Para recorrer índices/direcciones en memoria (`cmp si, AREA_MEMORIA`, línea 144), los valores son **enteros sin signo**: `obligatorio.asm` salta con `jae` (*Jump if Above or Equal*, evalúa `CF == 0`).
   - Para ordenar valores dentro del árbol (`cmp AX, CX`, línea 151) o verificar el parámetro `N` (`cmp ax, 0`, línea 617), los datos son **enteros `Ca2` con signo**: el código usa `jl` / `jge` (evalúan `SF != OF` / `SF == OF`). Si se usara `jb` con `-5` (`0xFFFB`) y `5` (`0x0005`), se concluiría erróneamente que `5 < -5` porque `Ca2` no conserva el orden sin signo.

---

---

## 3. Números fraccionarios: decimal, punto fijo y tipo moneda

> **Siglas de esta sección**
> - **ASCII**: código estadounidense para intercambio de información (dígitos `'0'..'9'` en `30h..39h`)
> - **Ca2**: complemento a 2
> - **CPU** (*Central Processing Unit*): unidad central de proceso
> - **LSB**: bit menos significativo

> **Fuente (apunte oficial, Clase 04 (2022) y Clase 05 (2014)):** Síntesis de `T02_2026_apunte_cap03_representacion_interna_v5.pdf` (págs. PDF 15–16 y 19), `T02_2022_clase_04_representacion_interna_datos_2.md` (`p014`–`p017`, `p029`), `T02_2014_clase_05_representacion_interna_datos_2.md` (`p001`–`p005`) y `T02_2026_practico_01_errores_y_representacion.pdf` (pág. PDF 2, Ej. 7).

### 3.1 Limitaciones de base y representación decimal con coma

Un número fraccionario exacto en base 10 puede volverse **periódico infinito en base 2** (por ejemplo, `0,1_10 = 0,0001100110011..._2` o `0,63_10`), y viceversa (`1/3` es periódico en base 10 pero exacto en base 3 como `0,1_3`). Por ello, además del problema de **rango**, aparece el **error de truncamiento o aproximación** (`Clase 04 (2022)`, `01:10:42–01:15:43`).

Una primera representación es la **decimal con parte fraccional**, que extiende las cadenas de dígitos agregando el carácter `'.'`. Para sumar o restar se alinean los puntos decimales rellenando con `'0'` a izquierda y derecha y se opera dígito a dígito; es exacta en base 10 y de largo arbitrario, pero lenta al carecer de soporte directo en una única instrucción de la `CPU`.

### 3.2 Punto fijo binario en `n` bits con `f` bits fraccionarios

El **punto fijo** representa un número real $N$ en `n` bits asignando los `n - f` bits más significativos a la parte entera (con signo) y los `f` bits menos significativos a la parte fraccionaria (la coma es implícita entre el bit `f` y el bit `f - 1`).

```text
Esquema de n bits en Punto Fijo (ejemplo 16 bits, f = 6 fraccionales, 10 enteros en Ca2):
  [ b15  b14 .. b6 | b5 .. b0 ]
  |<-- 10 bits --->|<-- 6 b -->|
     parte entera     fracción  (coma implícita entre b6 y b5)

Regla de codificación y decodificación:
  Código = Ca2_n_bits( trunc(N * 2^f) )
  Valor  = entero_Ca2(Código) / 2^f = entero_Ca2(Código) * 2^(-f)

Rango y resolución (con signo Ca2, n bits totales, f fraccionales):
  Resolución (paso mínimo entre representables) = 2^(-f)
  Menor representable = -2^(n - 1 - f)
  Mayor representable =  2^(n - 1 - f) - 2^(-f)

Ejemplo (cap03 pág. PDF 16): representar 15,25 en 10 bits con f = 5:
  15,25_10 = 1111,01_2
  1111,01_2 * 2^5 = 111101000_2 -> completando a 10 bits: 0111101000
  Para -15,25: aplicar Ca2 a 0111101000 -> 1000011000
```

**Aritmética en punto fijo (`T02_2026_apunte_cap03_representacion_interna_v5.pdf`, pág. PDF 16; `Clase 05 (2014)`, `00:15:26–00:25:27`):**
- **Suma y resta:** se operan **directamente** con el hardware de enteros en `Ca2` porque $(A \cdot 2^f) \pm (B \cdot 2^f) = (A \pm B) \cdot 2^f$.
- **Multiplicación:** $(A \cdot 2^f)(B \cdot 2^f) = (A \cdot B) \cdot 2^{2f}$, por lo que hay que **dividir el resultado por $2^f$** (desplazamiento aritmético a la derecha `f` bits).
- **División:** $(A \cdot 2^f)/(B \cdot 2^f) = A/B$, por lo que se debe **multiplicar por $2^f$** (antes de dividir para no perder precisión entera, o ajustar luego).

### 3.3 Tipo moneda (*Currency*)

El **tipo moneda** es un **punto fijo en base 10**: almacena un entero (típicamente de 64 bits) igual a la cantidad monetaria multiplicada por una potencia fija de 10 (por ejemplo, `10 000` en Visual Basic para guardar hasta diezmilésimas de unidad). **Nunca debe usarse punto flotante para aplicaciones contables o financieras**, porque en punto flotante el espaciado entre números crece con la magnitud y los centavos terminan desapareciendo por absorción (`Clase 04 (2022)`, `02:16:29–02:22:50`).

---

---

## 4. Punto flotante IEEE 754: formatos, casos especiales, aritmética y errores numéricos

> **Siglas de esta sección**
> - **d / bias**: valor de desplazamiento del exponente ($d = 2^{p-1} - 1$)
> - **E / e**: campo exponente almacenado ($E$) y exponente real ($e = E - d$ en normalizados)
> - **F**: parte fraccional de la mantisa almacenada tras la coma binaria
> - **IEEE** (*Institute of Electrical and Electronics Engineers*): organismo autor del estándar 754
> - **M**: mantisa completa (`1,F` en normalizados; `0,F` en subnormales)
> - **NaN** (*Not a Number*): código especial para resultados indeterminados o inválidos
> - **S**: bit de signo (`0` positivo, `1` negativo)
> - **ULP** (*Unit in the Last Place*): peso del bit menos significativo de la mantisa para un exponente dado ($2^{e - q}$)

> **Fuente (apunte oficial, Clase 04 (2022), Clase 05 (2014) y Stallings):** Síntesis de `T02_2026_apunte_cap03_representacion_interna_v5.pdf` (págs. PDF 16–19), `T02_2022_clase_04_representacion_interna_datos_2.md` (`p018`–`p028`), `T02_2014_clase_05_representacion_interna_datos_2.md` (`p008`–`p018`), `T02_2020_practico_01_ej10.md` (`p001`–`p009`) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Secs. 9.4–9.5, págs. PDF 350–365).

### 4.1 Formatos del estándar IEEE 754 y ordenamiento de campos

Un número normalizado se expresa como $N = (-1)^S \cdot (1,F)_2 \cdot 2^{E - d}$. Como todo número normalizado no nulo comienza con `1,` en binario, el estándar **omite ese `1` implícito** (ganando un bit gratis de precisión) y codifica únicamente la parte fraccional `F`.

```text
Distribución exacta de bits (MSB a la izquierda, LSB a la derecha):
  Media precisión  (16 bits, 2 B): [ S (1b) | E (5b, d=15)   | F (10b) ]   (curso + IEEE 754-2008)
  Simple precisión (32 bits, 4 B): [ S (1b) | E (8b, d=127)  | F (23b) ]   (float en C)
  Doble precisión  (64 bits, 8 B): [ S (1b) | E (11b, d=1023)| F (52b) ]   (double en C)
  Extendida        (80 bits, 10B): [ S (1b) | E (15b, d=16383)| I(1b)+F(63b) / 64b en apunte ]
```

*Nota sobre precisión extendida:* `T02_2026_apunte_cap03_representacion_interna_v5.pdf` (pág. PDF 17) resume la precisión extendida como `1 + 15 + 64 = 80 bits` (10 bytes), empleada por el hardware únicamente para resultados intermedios (para mitigar absorción y redondeos en cadena) y no para almacenamiento definitivo.

**¿Por qué el exponente usa desplazamiento $d = 2^{p-1} - 1$ y se ubica antes que `F`? (*Práctico 1 (2026) · Pregunta b* y `Clase 04 (2022)`, `02:16:29–02:21:33`):**
Porque la representación por **desplazamiento preserva el orden relativo**. Al colocar `[S | E | F]` en ese orden, comparar magnitudes de dos números positivos (o de igual signo quitando `S`) equivale a comparar directamente las palabras binarias como **enteros sin signo**, sin necesidad de decodificar el exponente ni la mantisa.

### 4.2 Clasificación de valores: Cero, Subnormales, Normalizados, Infinitos y `NaN`

```mermaid
flowchart TD
    W["Palabra IEEE 754: S | E (p bits) | F (q bits)"] --> ECHK{"Valor del campo E?"}
    ECHK -->|"E = 00...0"| F0{"F == 0?"}
    F0 -->|"Si"| ZERO["Cero con signo (+0 o -0), iguales al comparar"]
    F0 -->|"No"| SUB["Subnormal / Desnormalizado: (-1)^S x 0,F x 2^(1-d)"]
    ECHK -->|"0 < E < 11...1"| NORM["Normalizado: (-1)^S x 1,F x 2^(E-d)"]
    ECHK -->|"E = 11...1"| F1{"F == 0?"}
    F1 -->|"Si"| INF["Infinito (+Inf o -Inf) por desborde o X/0"]
    F1 -->|"No"| NAN["NaN (Not a Number): 0/0, Inf-Inf, sqrt(-1)"]
```

| Categoría | Campo `E` | Campo `F` | Valor representado (formato con sesgo $d$) | Propósito y notas |
|---|---|---|---|---|
| **Cero (`±0`)** | `00...0` | `00...0` | $0$ (`+0` y `-0` comparan como iguales) | Dos códigos (`0x00000000` y `0x80000000` en 32b) |
| **Subnormal** | `00...0` | $\ne 0$ | $(-1)^S \cdot (0,F)_2 \cdot 2^{1 - d}$ | **Subdesborde gradual** (*gradual underflow*): evita salto brusco a `0` |
| **Normalizado** | `0 < E < 2^p-1` | Cualquiera | $(-1)^S \cdot (1,F)_2 \cdot 2^{E - d}$ | Uso general; bit implícito `1` |
| **Infinito (`±∞`)** | `11...1` | `00...0` | $+\infty$ (`S=0`) o $-\infty$ (`S=1`) | Desborde de exponente (*overflow*) o división por cero no nulo |
| **`NaN`** | `11...1` | $\ne 0$ | No es un número | Propagación de operaciones inválidas (`0/0`, `∞ - ∞`, $\sqrt{-1}$) |

**¿Por qué en subnormales el exponente es $1 - d$ (ej. $-126$ en simple precisión) y no $-d$ (`-127`)?**
Para mantener **continuidad** con el menor normalizado (`Clase 04 (2022)`, `01:41:13–01:46:13`; `Clase 05 (2014)`, `01:05:47–01:10:49`):
- Menor normalizado positivo (32b): $1{,}000\dots 0_2 \times 2^{-126} = 2^{-126}$.
- Mayor subnormal positivo (32b): $0{,}111\dots 1_2 \times 2^{-126} = (1 - 2^{-23}) \times 2^{-126}$.
La distancia entre ambos es exactamente $2^{-23} \times 2^{-126} = 2^{-149}$ (el menor subnormal positivo). Si se usara $-127$, al pasar del `1` implícito al `0` implícito habría un salto doble injustificado.

*Ventajas y desventajas de los subnormales (`Práctico 1 (2026) · Pregunta c`):* **Ventaja:** evitan el subdesborde abrupto a cero y garantizan que $x - y = 0 \iff x = y$ cerca de cero, manteniendo precisión gradual. **Desventaja:** reducen la cantidad de bits significativos efectivos (pierden precisión relativa progresivamente) y complican el hardware (muchas implementaciones antiguas los manejaban por trampa de software).

### 4.3 Valores extremos y cotas de error en Precisión Simple (32 bits)

```text
Valores extremos positivos en IEEE 754 Precisión Simple (S=0, p=8, q=23, d=127):
  Máximo normalizado : 0 11111110 11111111111111111111111  = (2 - 2^(-23)) * 2^127   (~3,40 * 10^38)
  Mínimo normalizado : 0 00000001 00000000000000000000000  = 1 * 2^(-126)             (~1,18 * 10^(-38))
  Máximo subnormal   : 0 00000000 11111111111111111111111  = (1 - 2^(-23)) * 2^(-126)
  Mínimo subnormal   : 0 00000000 00000000000000000000001  = 2^(-23) * 2^(-126) = 2^(-149) (~1,40 * 10^(-45))

Huecos entre representables consecutivos (Práctico 1 (2026) · Pregunta d y Clase 04 (2022), 01:56:20-02:06:21):
  Para un exponente real e (normalizado), el paso entre consecutivos (1 ULP) es:
    paso(e) = 2^(e - 23)
  Cota superior del error absoluto:
    - Por truncamiento: < paso(e) = 2^(e - 23)
    - Por redondeo al más cercano: <= paso(e) / 2 = 2^(e - 24)

  Aplicado a los rangos pedidos en Práctico 1 (2026), Pregunta (d) (en truncamiento | redondeo):
    - [2, 4)       -> exponente e = 1   -> paso = 2^(1 - 23)  = 2^(-22)  (redondeo <= 2^(-23))
    - [128, 256)   -> exponente e = 7   -> paso = 2^(7 - 23)  = 2^(-16)  (redondeo <= 2^(-17))
    - [2^20, 2^21) -> exponente e = 20  -> paso = 2^(20 - 23) = 2^(-3) = 0,125 (redondeo <= 2^(-4) = 0,0625)
    - [0, 1]       -> contiene múltiples exponentes; su peor paso está en [0,5; 1) con e = -1 (paso 2^(-24))
                      y en el extremo 1 (con exponente e = 0 para [1, 2), si se incluye 1). En todo [0, 1],
                      ningún error por truncamiento supera 2^(-24) (ni 2^(-25) por redondeo).
    - Extremo máximo: entre los 2 mayores normalizados, paso = 2^(127 - 23) = 2^104 (~2 * 10^31).
```

### 4.4 Operaciones en punto flotante, redondeo, absorción y cancelación catastrófica

```mermaid
flowchart LR
    OP["Operandos S1,E1,F1 y S2,E2,F2"] --> ALIGN["1. Alinear exponentes: correr mantisa menor a la derecha"]
    ALIGN --> ADD["2. Sumar o restar mantisas (1,F) segun signos"]
    ADD --> NORM["3. Normalizar: correr coma y ajustar exponente"]
    NORM --> RND["4. Redondear (al par mas cercano por defecto en IEEE 754)"]
    RND --> SPC["5. Verificar 0, subnormal o desborde a +/-Inf"]
```

- **Multiplicación:** $S = S_1 \oplus S_2$; exponente real $e = e_1 + e_2$ (equivalentemente $E = E_1 + E_2 - d$); multiplicar mantisas $(1,F_1) \times (1,F_2)$; normalizar y redondear.
- **División:** $S = S_1 \oplus S_2$; exponente real $e = e_1 - e_2$ ($E = E_1 - E_2 + d$); dividir $(1,F_1) / (1,F_2)$; normalizar y redondear.
- **Redondeo IEEE 754:** cuando un resultado tiene más de $q$ bits fraccionarios, el modo por defecto es **redondeo al más cercano con desempate al par** (*round to nearest, ties to even*).
- **Absorción (*shift out*):** al sumar dos números de órdenes muy distintos ($x \gg y$), al correr la mantisa de $y$ a la derecha en $|e_x - e_y| > q + 1$ posiciones, todos sus bits significativos salen de la mantisa de trabajo y el resultado da exactamente $x$ (`Clase 05 (2014)`, `01:25:53–01:30:42`; `Práctico 1 (2020)`, `00:20:14–00:25:20`). En simple precisión ($q = 23$), por ejemplo, $2^{24} + 1{,}0$ puede absorber al `1` según el redondeo, y $16\,777\,216 + 1$ sigue dando $16\,777\,216$ en `float`!
- **Cancelación catastrófica:** al restar dos números casi iguales ($a \approx b$), los bits más significativos se anulan entre sí y quedan como significativos únicamente los bits bajos (donde estaban concentrados los errores de redondeo previos), perdiendo bruscamente cifras significativas relativas (`Clase 04 (2022)`, `02:11:27–02:16:28` describe el corrimiento múltiple a la izquierda tras restar normalizados cercanos).

---

---

## 5. Representación interna en programas C y manipulación bit a bit

> **Siglas de esta sección**
> - **AND (`&`) / OR (`|`) / XOR (`^`) / NOT (`~`)**: operadores lógicos bit a bit en lenguaje C
> - **BCD**: decimal codificado en binario
> - **IEEE**: estándar 754 para `float` y `double`
> - **SHL (`<<`) / SHR (`>>`)**: desplazamientos de bits a izquierda y derecha en lenguaje C

> **Fuente (práctico oficial, diapositivas y parciales):** Síntesis de `T02_2026_practico_02_representacion_en_programas.pdf` (págs. PDF 1–3), `T02_2026_diapo_practico_02_datos_en_programas.pdf` (págs. PDF 3–12), `2025_parcial_1_solucion.pdf` (pág. PDF 8) y `2026_parcial_1_solucion.pdf` (págs. PDF 5 y 8).

### 5.1 Anchos del curso, `signed` vs. `unsigned` y trampas de promoción

En el entorno del curso (`T02_2026_practico_02_representacion_en_programas.pdf`, pág. PDF 1; `T02_2026_diapo_practico_02_datos_en_programas.pdf`, págs. PDF 3–10):

| Tipo en C | Ancho | Representación interna | Rango exacto | Riesgo frecuente en programas |
|---|---|---|---|---|
| `char` / `unsigned char` | 8 bits | `Ca2` / Binario natural | `-128..127` / `0..255` | Si es `char` con signo, `0x80` vale `-128` (`< 120` es verdadero) |
| `short` / `unsigned short` | 16 bits | `Ca2` / Binario natural | `-32768..32767` / `0..65535` | `short a = 0x8000` es `-32768`; al promover a `int` extiende `1`s |
| `int` / `unsigned int` | 32 bits | `Ca2` / Binario natural | `[-2^31, 2^31-1]` / `[0, 2^32-1]` | Toda operación en C promueve `char`/`short` a `int` antes de operar |
| `long` / `unsigned long` | 64 bits | `Ca2` / Binario natural | `[-2^63, 2^63-1]` / `[0, 2^64-1]` | Ojo: en Windows LLP64 `long` real puede ser 32b; el curso asume LP64 (64b) |
| `float` / `double` | 32b / 64b | IEEE 754 Simple / Doble | $\pm 3{,}4\times 10^{38}$ / $\pm 1{,}8\times 10^{308}$ | `float res = 4 / 5;` guarda `0.0` porque `4 / 5` es división entera |

**Tres reglas de oro en lenguaje C del curso (`T02_2026_diapo_practico_02_datos_en_programas.pdf`, págs. PDF 5–10):**
1. **Truncamiento vs. extensión de signo:** asignar un entero mayor a uno menor conserva los `n` bits menos significativos (`char x = 253 + 61` = `314` $\to$ `58`); asignar un entero con signo menor a uno mayor realiza **extensión de signo** (`char a = -3` (`0xFD`) $\to$ `short b = a` (`0xFFFD`)).
2. **Desplazamiento a la derecha (`>>`):** sobre variables `unsigned` realiza desplazamiento **lógico** (ingresan `0`s por la izquierda); sobre variables con signo negativas en compiladores x86 suele realizar desplazamiento **aritmético** (replica el bit de signo `1`), aunque si necesitás desplazamiento lógico limpio sobre un entero con signo conviene castear a `unsigned` o aplicar máscara (`(x >> k) & ((1 << (W - k)) - 1)`).
3. **Precedencia de operadores (trampa mortal en parciales):** en C, los operadores de comparación (`==`, `!=`, `<`, `>`) tienen **mayor precedencia** que los operadores bit a bit (`&`, `^`, `|`)! Escribir `if (res & 0xFFFF == 0)` se interpreta como `if (res & (0xFFFF == 0))` $\equiv$ `if (res & 0)` (siempre falso). **Siempre colocá paréntesis: `if ((res & 0xFFFF) == 0)`**.

### 5.2 Patrones bit a bit frente a operaciones aritméticas

```text
Equivalencia entre operadores de bits y aritmética entera (Práctico 2 (2026), Preguntas a y b):
  Extraer los k bits bajos de x :  x & ((1 << k) - 1)    <=>  x % (2^k)   (en unsigned)
  Descartar los k bits bajos     :  x >> k                <=>  x / (2^k)   (en unsigned)
  Extraer campo [bitAlto..bitBajo] de largo L = bitAlto - bitBajo + 1:
    Paso 1: alinear al bit 0 ->  t = x >> bitBajo
    Paso 2: enmascarar L bits ->  t & ((1 << L) - 1)   (o con / y %: (x / 2^bitBajo) % 2^L)

Construcción de máscaras frecuentes:
  Encender bit i (SET)   :  x | (1 << i)
  Apagar bit i (CLEAR)   :  x & ~(1 << i)
  Invertir bit i (TOGGLE):  x ^ (1 << i)
  Leer bit i             :  (x >> i) & 1
```

---

---

## 6. Práctica integrada: Enteros, Punto Fijo, IEEE 754 y C

> **Siglas de esta sección**
> - **Ca2**: Complemento a 2 · **MSB / LSB**: bit más / menos significativo (*Most / Least Significant Bit*)
> - **IEEE 754**: estándar de representación en punto flotante · **SECDED**: corrección de error simple y detección de doble (*Single Error Correction, Double Error Detection*)

> **Fuente (evaluaciones oficiales y resolución verificada):** Enunciados oficiales de `T02_2026_practico_01_errores_y_representacion.pdf`, `T02_2026_practico_02_representacion_en_programas.pdf`, `T02_2026_taller_01_representacion_datos.pdf`, `T02_2026_taller_02_punto_flotante_y_programas.pdf`, `2022_parcial_1_solucion.pdf`, `2024_parcial_1_solucion.pdf`, `2024_simulacro_parcial_1.pdf`, `2025_parcial_1_solucion.pdf` y `2026_parcial_1_solucion.pdf`; cálculos y programas en C verificados de forma independiente.

### 6.2 Enteros, reordenamiento sin overflow y banderas `Z, N, C, V` — *Práctico 1 (2026) · Ej. 5 y 6*

**A) Reordenar suma de 16 bits en `Ca2` evitando overflow intermedio (*Práctico 1 (2026) · Ej. 5*):**
`0x7744 + 0x5499 + 0x6788 + 0xAB68 + 0x88BD + 0x9879 = 0x0003`.

```text
Identificar signos (MSB = 1 si primer dígito hex >= 8) y valores en Ca2:
  0x7744 = +30 532   |   0x88BD = -30 531   (pareja A: 0x7744 + 0x88BD = 0x0001 = +1)
  0x5499 = +21 657   |   0xAB68 = -21 656   (pareja B: 0x5499 + 0xAB68 = 0x0001 = +1)
  0x6788 = +26 504   |   0x9879 = -26 503   (pareja C: 0x6788 + 0x9879 = 0x0001 = +1)

Orden sin overflow en ningún paso:
  (0x7744 + 0x88BD) + (0x5499 + 0xAB68) + (0x6788 + 0x9879) = 1 + 1 + 1 = 0x0003
```

**B) Banderas `Z, N, C, V` en 16 bits `Ca2` (*Práctico 1 (2026) · Ej. 6*):**

```text
a) 0x2977 + 0x5689:
     0010 1001 0111 0111   (+10 615)
   + 0101 0110 1000 1001   (+22 153)
   ---------------------
     1000 0000 0000 0000   = 0x8000 (-32 768 en Ca2; ¡igual al VACIO de Lab 1!)
   Z = 0, N = 1, C = 0 (c16=0), V = 1 (c16=0, c15=1 -> pos + pos dio neg)

b) 0xCAFE + 0xB007:
     1100 1010 1111 1110   (-13 570)
   + 1011 0000 0000 0111   (-20 473)
   ---------------------
   1 0111 1011 0000 0101   = 0x7B05 (+31 493)
   Z = 0, N = 0, C = 1 (c16=1), V = 1 (c16=1, c15=0 -> neg + neg dio pos)

c) 0xF21C + 0x0DE4:
     1111 0010 0001 1100   (-3 556)
   + 0000 1101 1110 0100   (+3 556)
   ---------------------
   1 0000 0000 0000 0000   = 0x0000 (0)
   Z = 1, N = 0, C = 1 (c16=1), V = 0 (c16=1, c15=1 -> signos opuestos, sin overflow)

d) 0x5789 - 0x021F  =  0x5789 + Ca2(0x021F)  =  0x5789 + 0xFDE1:
     0101 0111 1000 1001   (+22 409)
   + 1111 1101 1110 0001   (-543)
   ---------------------
   1 0101 0101 0110 1010   = 0x556A (+21 866)
   Z = 0, N = 0, V = 0 (c16=1, c15=1)
   C = 1 (como acarreo del sumador A + ~B + 1)  /  C = 0 (como préstamo en convención 8086)
```

### 6.3 Punto fijo y suma racional con banderas — *Práctico 1 (2026) · Ej. 7* + *1er Parcial 2024 · Prob. 1*

**A) Punto fijo de 16 bits (`Práctico 1 (2026) · Ej. 7`):**
- Con `f = 6` bits fraccionarios y `10` enteros en `Ca2`:
  - **Mayor representable:** `0111111111 111111` = $511 + \frac{63}{64} = 511{,}984375$ (o $2^9 - 2^{-6}$).
  - **`5,125`:** $5{,}125 \times 2^6 = 328 = 256 + 64 + 8 \implies$ `0000000101 001000` (`0x0148`).
  - **`-8,75`:** $+8{,}75 \times 2^6 = 560 = 512 + 32 + 16 \implies$ `0000001000 110000` (`0x0230`). Aplicando `Ca2`: `1111110111 010000` (`0xFDD0`).
- **Tira `1100100011000000` con `f = 8` bits fraccionarios** (*también evaluada en `2024_simulacro_parcial_1.pdf`, Preg. 3b*):
  `MSB = 1` (negativo). Descomplementando (`Ca2`): `00110111 01000000`. Parte entera `00110111_2 = 55`; parte fraccional `01000000_2 / 256 = 0,25`. Resultado: **`-55,25`**.

**B) Suma racional en punto fijo devolviendo 19 bits (`1er Parcial 2024 · Problema 1`, pág. PDF 2 y 6):**
Formato de retorno: bit `0` = `Z`, bit `1` = `V`, bit `2` = `N`, bits `18..3` = resultado de `16` bits.

*Advertencia técnica sobre la solución publicada (`2024_parcial_1_solucion.pdf`, pág. PDF 6):* el PDF oficial escribe `if (resultado & 0xFFFF == 0)` sin paréntesis alrededor de `resultado & 0xFFFF` (en C `==` evalúa antes que `&`) y usa `num1 * num2 > 0`, que podría desbordar `int` si los operandos fueran de 32 bits (aunque para `short` de 16 bits no desborda `int` de 32 bits). A continuación se presenta la versión corregida y segura sin multiplicación:

```c
int sumaRacional(short num1, short num2) {
    int res = (int)num1 + (int)num2;          /* suma exacta en 32 bits */
    short res16 = (short)res;                 /* trunca a 16 bits Ca2 */
    int flag_Z = (res16 == 0) ? 1 : 0;        /* Z = 1 si los 16 bits son cero */
    int flag_N = (res16 < 0) ? 1 : 0;         /* N = MSB de los 16 bits */
    int s1 = (num1 >> 15) & 1;                /* signo de num1 (0 o 1) */
    int s2 = (num2 >> 15) & 1;                /* signo de num2 (0 o 1) */
    int flag_V = (s1 == s2 && flag_N != s1);  /* V = igual signo -> signo opuesto */
    int out = ((res16 & 0xFFFF) << 3);        /* ubica los 16 bits en 18..3 */
    return out | (flag_N << 2) | (flag_V << 1) | flag_Z;
}
```

### 6.4 Punto flotante IEEE 754 — *1er Parcial 2026 · Preg. 1*, *1er Parcial 2025 · Preg. 1*, *Práctico 1 (2026) · Ej. 8 y 10*

**A) Suma en Media Precisión (`1 + 5 + 10`, $d = 15$) — *1er Parcial 2026 · Pregunta 1* (págs. PDF 1, 3–4):**
Dados $A = 9{,}75$ y $B = 1{,}375$:

```text
Codificación:
  A = 9,75  = 1001,11_2 = 1,00111_2 * 2^3  -> S=0, E=3+15=18 (10010), F=0011100000
    -> A = 0 10010 0011100000  (0x48E0)
  B = 1,375 = 1,011_2   = 1,011_2   * 2^0  -> S=0, E=0+15=15 (01111), F=0110000000
    -> B = 0 01111 0110000000  (0x3D80)

Suma C = A + B:
  1) Alinear exponente menor (e_B = 0) al mayor (e_A = 3), corriendo 3 bits a la derecha:
     1,011_2 * 2^0 = 0,001011_2 * 2^3
  2) Sumar mantisas con el 1 implícito de A:
       1,001110
     + 0,001011
     ----------
       1,011001  (ya normalizado, 1,011001_2 * 2^3 = 11,125)
  3) Resultado: S=0, E=18 (10010), F=0110010000 -> 0 10010 0110010000 (0x4990)
```

**B) Suma con signos opuestos en Media Precisión — *1er Parcial 2025 · Pregunta 1* (págs. PDF 1 y 3):**
$A = \text{1100 0000 0100 0000}_2$ (`0xC040`) y $B = \text{0011 1111 1000 0000}_2$ (`0x3F80`):

```text
Decodificación:
  A: S=1, E=10000_2=16 -> e=16-15=1, F=0001000000 -> -1,0001_2 * 2^1 = -10,001_2 = -2,125
  B: S=0, E=01111_2=15 -> e=15-15=0, F=1110000000 -> +1,111_2 * 2^0  = +1,875

Resta de magnitudes (|A| > |B|, signo resultado = 1):
    10,001
  - 01,111
  --------
    00,010_2 = 0,01_2 = 1,0_2 * 2^(-2)  (-0,25)

Normalizado: S=1, E = -2 + 15 = 13 (01101), F=0000000000 -> 1 01101 0000000000 (0xB400)
```

**C) Suma en Simple Precisión (`3EE00000h + 3D800000h`) — *Práctico 1 (2026) · Ej. 8*:**

```text
3EE00000h = 0 01111101 1100000... -> S=0, E=125 (e=-2), 1,11_2 * 2^(-2) = 0,4375
3D800000h = 0 01111011 0000000... -> S=0, E=123 (e=-4), 1,00_2 * 2^(-4) = 0,0625

Alineación al exponente mayor (e = -2, diferencia = 2 bits):
  1,00_2 * 2^(-4) = 0,01_2 * 2^(-2)
Suma:
    1,11_2 * 2^(-2)
  + 0,01_2 * 2^(-2)
  -----------------
   10,00_2 * 2^(-2) = 1,00_2 * 2^(-1) = 0,5

Codificado en 32 bits: S=0, E = -1 + 127 = 126 (01111110), F=0...0 -> 3F000000h
```

**D) Absorción (*shift out*) en 16 bits (`1 + 5 + 10`) — *Práctico 1 (2026) · Ej. 10* (`Práctico 1 (2020)`, `00:15:09–00:25:20`):**
Para $N_1 = 67 \times 2^{-7} = 1{,}000011_2 \times 2^{-1}$ (`E=14=01110`) y $N_2 = 37 \times 2^7 = 1{,}00101_2 \times 2^{12}$ (`E=27=11011`), la diferencia de exponentes es $12 - (-1) = 13$. Al desplazar $1{,}000011_2$ trece lugares a la derecha para alinearlo con $2^{12}$, todos sus bits caen por debajo de los `10` bits de `F`: se produce **absorción** y la suma devuelve exactamente $N_2$.

### 6.5 Manipulación bit a bit en lenguaje C — *Práctico 2 (2026)*, *Taller 2 (2026)* y *1er Parcial 2026 · Preg. 3*

**A) Traza de asignaciones en C (*Práctico 2 (2026) · Ej. 1*):**

```text
(a) short a = 0xA87B; short b = 0x771C; short c = a | b; char d = c >> 4;
    a = 1010 1000 0111 1011
    b = 0111 0111 0001 1100
    c = 1111 1111 0111 1111  (0xFF7F, negativo en short Ca2: -129)
    c >> 4 (aritmético sobre int promovido 0xFFFFFF7F): 0xFFFFFFF7
    d = (char)0xFFFFFFF7 = 1111 0111  (0xF7 = -9)

(b) char a = 7; char b = 0xF3; char c = 5; short d = a << 12 | b << 4 | c;
    ¡TRAMPA DE SIGNO! char b = 0xF3 vale -13 en Ca2 (MSB = 1).
    Al promoverse a int: b = 0xFFFFFFF3 -> b << 4 = 0xFFFFFF30 (unos altos contaminan bits 15..12).
    (a << 12) | (b << 4) | c = 0x7000 | 0xFFFFFF30 | 0x0005 = 0xFFFFFF35
    d (truncado a 16b) = 1111 1111 0011 0101 (0xFF35, ¡no 0x7F35!; faltó unsigned char b)

(c) char a = -3; char b = 0x80; short res = a + b;
    a = 1111 1101 (-3) ; b = 1000 0000 (-128 en char con signo)
    res = -3 + (-128) = -131 -> en 16 bits Ca2: 1111 1111 0111 1101 (0xFF7D)
```

**B) `extraerBits` y `mediaASimple` (*Práctico 2 (2026) · Ej. 4 y Ej. 8*):**

```c
int extraerBits(int palabra, int bitAlto, int bitBajo) {
    int cant = bitAlto - bitBajo + 1;         /* largo del campo a extraer */
    unsigned int u = (unsigned int)palabra;   /* fuerza shift lógico sin bit de signo */
    unsigned int masc = (1U << cant) - 1U;    /* cant unos alineados al bit 0 */
    return (int)((u >> bitBajo) & masc);      /* desplaza y enmascara */
}

int mediaASimple(short num) {
    unsigned int u = (unsigned short)num;     /* evita extensión de signo */
    unsigned int s = (u >> 15) & 1U;          /* bit de signo */
    unsigned int e = (u >> 10) & 0x1FU;       /* exponente 5b (sesgo 15) */
    unsigned int f = u & 0x3FFU;              /* fracción 10b */
    if (e == 0x1FU) {                         /* Infinito o NaN */
        return (int)((s << 31) | (0xFFU << 23) | (f << 13));
    }
    if (e == 0U) {                            /* Cero o subnormal */
        if (f == 0U) return (int)(s << 31);   /* +/-0 */
        int exp_real = -14;                   /* 1 - 15 para subnormales 16b */
        while ((f & 0x400U) == 0U) {          /* normaliza corriendo hasta bit 10 */
            f <<= 1;                          /* sube mantisa */
            exp_real--;                       /* baja exponente */
        }
        f &= 0x3FFU;                          /* quita el 1 implícito ya ubicado */
        e = (unsigned int)(exp_real + 127);   /* nuevo sesgo simple precisión */
        return (int)((s << 31) | (e << 23) | (f << 13));
    }
    unsigned int e32 = (e - 15U) + 127U;      /* normalizado: reajusta sesgo */
    return (int)((s << 31) | (e32 << 23) | (f << 13));
}
```

**C) Banderas de Media Precisión (*1er Parcial 2026 · Pregunta 3*, pág. PDF 5):**

```c
char calcular_banderas(short num) {
    char res = 0;                             /* acumulador de banderas Z,N,Inf,NaN,Norm */
    unsigned char signo = ((unsigned short)num >> 15) & 1; /* bit 15 sin signo */
    char exp = (num & 0x7C00) >> 10;          /* bits 14..10 (exponente 5 bits) */
    short mant = num & 0x03FF;                /* bits 9..0 (fracción 10 bits) */
    if (exp == 0 && mant == 0) res |= 0x01;   /* bit 0: Z (cero) */
    if (signo == 1)            res |= 0x02;   /* bit 1: N (negativo) */
    if (exp == 0x1F && mant == 0) res |= 0x04;/* bit 2: Inf (infinito) */
    if (exp == 0x1F && mant != 0) res |= 0x08;/* bit 3: NaN */
    if (exp > 0 && exp < 0x1F) res |= 0x10;   /* bit 4: Norm (normalizado) */
    return res;                               /* devuelve máscara de 5 banderas */
}
```

**D) Codificación y decodificación con `checksum` en `Ca2` (*Taller 2 (2026) · Ej. 2b*):**
Para $n = 8$ bits se suma cada `unsigned char` módulo $2^8$ (`suma & 0xFF`) y se guarda `(-suma) & 0xFF`; para $n = 4$ bits se suma cada nibble alto y bajo de cada byte hasta `largo - 1` (y en el byte final queda reservado el checksum de 4 bits en su nibble bajo, o según convención del arreglo) verificando que la suma total módulo $2^n$ dé `0`.

```c
void codificar8(char* mensaje, int largo) {
    unsigned int suma = 0;                    /* acumulador sin signo */
    for (int i = 0; i < largo - 1; i++) {     /* recorre datos sin la última celda */
        suma = (suma + (unsigned char)mensaje[i]) & 0xFFU; /* suma mod 256 */
    }
    mensaje[largo - 1] = (char)((256U - suma) & 0xFFU);    /* guarda Ca2 mod 256 */
}

char decodificar8(char* mensaje, int largo) {
    unsigned int suma = 0;                    /* acumulador de verificación */
    for (int i = 0; i < largo; i++) {         /* incluye celda de checksum */
        suma = (suma + (unsigned char)mensaje[i]) & 0xFFU; /* suma mod 256 */
    }
    return (suma == 0U) ? 0 : 1;              /* 0 si íntegro, 1 si hubo error */
}
```

---
---

## 7. Profundización bibliográfica (Morris Mano, Stallings y CS:APP)

> **Siglas de esta sección**
- **Ca1 / Ca2**: complemento a 1 / complemento a 2
- **IEEE** (*Institute of Electrical and Electronics Engineers*): estándar 754 de punto flotante

> **Fuente (bibliografía complementaria):** Morris Mano (3.ª ed., Cap. 3, sec. 3-2 a 3-4, págs. 74–84; Cap. 10, sec. 10-3, pág. 345), William Stallings (8.ª ed., Cap. 9, págs. 307–342) y Bryant & O'Hallaron (CS:APP 3.ª ed., Cap. 2, págs. 67–162).

| Tema | Síntesis de Morris Mano (3.ª ed.) | Contraste con CS:APP / Stallings |
|---|---|---|
| **Complemento a `(r-1)` vs. `r`** | Define la regla general en base `r`: en Ca1 existen dos ceros (`+0` y `-0`) y sirve como operación lógica bit a bit; en Ca2 la resta se reduce a sumar el Ca2 del sustraendo descartando el acarreo saliente (*sec. 3-2 y 3-3, págs. 75, 79–80*). | CS:APP (sec. 2.2.3, pág. 100) formaliza la asimetría del rango `[-2^(w-1), 2^(w-1)-1]`, clave para entender `0x8000 = -32768` en Lab 1. |
| **Punto fijo implícito** | Aclara que el punto binario no existe físicamente en el registro: se asume en el extremo derecho (enteros) o izquierdo (fracciones) según convención (*sec. 3-3, pág. 78*). | Stallings (Cap. 9) y `Notas_03_Representacion_Interna_de_Datos_2026_v5.pdf` amplían al caso general `Qn.m`. |
| **Normalización en flotante** | Muestra que desplazar la mantisa `k` bits a la izquierda equivale a multiplicar por `2^k` y obliga a restar `k` al exponente; `0` no puede normalizarse (*sec. 3-4, págs. 83–84*). | CS:APP (sec. 2.4, pág. 148) detalla los números subnormales y casos `NaN`/`Inf` de IEEE 754. |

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
| `Material_Curso/Temario/03_Representacion_interna_de_datos/Notas_03_Representacion_Interna_de_Datos_2026_v5.pdf` | Apunte oficial | Portada, Secciones 1, 3, 4, 5, 6, Anexo A |
| `Material_Curso/OpenFING/Teorico_2022/2022_clase_03_representacion_interna_datos_1.md` | Transcripción clase | Portada, Secciones 1, 3 |
| `Material_Curso/OpenFING/Teorico_2022/2022_clase_04_representacion_interna_datos_2.md` | Transcripción clase | Portada, Secciones 1, 3, 4, 5, 6 |
| `Material_Curso/OpenFING/Teorico_2014/2014_clase_04_representacion_interna_datos_1.md` | Transcripción clase | Secciones 1, 3 |
| `Material_Curso/OpenFING/Teorico_2014/2014_clase_05_representacion_interna_datos_2.md` | Transcripción clase | Secciones 5, 6 |
| `Material_Curso/OpenFING/Practico_2020/2020_practico_01_ej10.md` | Transcripción práctico | Secciones 6, 8 |
| `Material_Curso/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` | Bibliografía | Secciones 2, 6 |
| `Laboratorio1/Documentacion/CONCEPTOS_DE_8086.md` | Guía puente Lab 1 | Sección 4 |
| `Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/obligatorio.asm` | Proyecto propio | Sección 4 |
| `Material_Curso/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf` | Bibliografía | Complemento bibliográfico (Cap. 3, sec. 3-2 a 3-4, págs. 74–84) |
