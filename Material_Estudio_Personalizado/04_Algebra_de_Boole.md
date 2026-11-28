---
titulo: "04 · Álgebra de Boole, Formas Canónicas y Karnaugh"
modulo: "04"
parcial: "1er Parcial"
tema_eva: "Temario/04_Algebra_de_Bool"
estilo: "v2"
estado: "completo"
fecha: "2026-11-25"
fuentes_principales:
  - "Material_Curso/Temario/04_Algebra_de_Bool/Notas_04_Algebra_de_Boole_2026_v4.4.pdf"
  - "Material_Curso/OpenFING/Teorico_2022/2022_clase_05_algebra_de_boole.md"
  - "Material_Curso/OpenFING/Teorico_2022/2022_clase_06_circuitos_combinatorios_1.md"
fuentes_complementarias:
  - "Material_Curso/Temario/05_Circuitos_Combinatorios/Practico03.pdf"
  - "Material_Curso/Temario/05_Circuitos_Combinatorios/taller03.pdf"
  - "Material_Curso/OpenFING/Practico_2020/2020_practico_03_ej04_ej07_ej11.md"
  - "Material_Curso/Material_Complementario_No_Oficial/Practicos_Resueltos_Estudiantes/Practico_03/Ejercicios Resueltos.pdf"
  - "Material_Curso/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf"
  - "Material_Curso/Bibliografia/Bryant_OHallaron_Computer_Systems_A_Programmers_Perspective_3rd_Ed_2016.pdf"
  - "Material_Curso/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf"
---

# 04 · Álgebra de Boole, Formas Canónicas y Karnaugh

> **Material de estudio integrado (Estilo v2)** · Arquitectura de Computadoras (Facultad de Ingeniería, UdelaR)
>
> **Cobertura de fuentes:** Apunte oficial `Notas_04_Algebra_de_Boole_2026_v4.4.pdf`, `Clase 05 (2022)`, `Clase 06 (2022)` (`00:00–00:15`), `Clase 06 (2014)`, Práctico 3, Taller 3 y Primeros Parciales (2024–2026).

## Guía rápida de evaluación en el Primer Parcial

| Qué suele evaluarse | Dónde está en esta guía |
|---|---|
| Postulados de Huntington y demostraciones algebraicas | Sección 1 |
| Tablas de verdad y formas canónicas SOP/POS | Sección 2 |
| Mapas de Karnaugh (3–5 variables) y compuertas NAND/NOR | Sección 3 |
| Ejercicios resueltos de Práctico 3, Taller 3 y Parciales 1 | Sección 4 |

## 1. Álgebra de Boole: postulados de Huntington, modelos y propiedades

> **Siglas de esta sección**
> - **AND** (*Logical Conjunction*): operación booleana producto lógico (`·`, intersección o serie)
> - **G**: conjunto soporte de objetos del álgebra de Boole (`{0, 1}` en el modelo binario)
> - **NOT** (*Logical Negation*): operación booleana complemento o negación (`'`, barra o techo)
> - **OR** (*Logical Disjunction*): operación booleana suma lógica (`+`, unión o paralelo)

### 1.1 Cuerpo axiomático de Huntington (1904)

> **Fuente (apunte oficial y Clase 05 (2022)):** Paráfrasis esquemática de `T03_2026_apunte_cap04_algebra_de_boole_v4.4.pdf` (págs. PDF 2–3) y `T03_2022_clase_05_algebra_de_boole.md` (`p001`–`p003`, `00:00:02–00:15:09`).

El curso adopta el sistema axiomático propuesto por Huntington (1904) porque es consistente e independiente. Todo teorema válido del álgebra de Boole se deduce de estos siete postulados:

| Axioma | Nombre | Enunciado formal (`+` y `·`) | Rasgo distintivo frente al álgebra común |
|---|---|---|---|
| **1** | Equivalencia y sustitución | Existe un conjunto `G` con relación `=` tal que si `a = b`, `b` sustituye a `a` en cualquier expresión. | Idéntico al álgebra elemental |
| **2** | Clausura | Para todo `a, b` en `G`: `(a) a + b` está en `G`; `(b) a · b` está en `G`. | Operaciones binarias cerradas sobre `G` |
| **3** | Neutros | `(a)` Existe `0` en `G` con `a + 0 = a`; `(b)` Existe `1` en `G` con `a · 1 = a`. | Fija los dos elementos neutros |
| **4** | Conmutatividad | Para todo `a, b` en `G`: `(a) a + b = b + a`; `(b) a · b = b · a`. | Orden de operandos indiferente |
| **5** | Distributividad | `(a) a + (b · c) = (a + b) · (a + c)`; `(b) a · (b + c) = a · b + a · c`. | **La regla `5(a)` (distributiva sobre `+`) no existe en aritmética común** |
| **6** | Complemento | Para cada `a` en `G` existe `a'` en `G` tal que `a · a' = 0` y `a + a' = 1`. | **No existe en aritmética ordinaria** (no es el opuesto `-a` ni el inverso `1/a`) |
| **7** | Cardinalidad mínima | Existen al menos dos elementos `x, y` en `G` tales que `x != y`. | Evita el álgebra trivial de un único elemento |

### 1.2 Los tres modelos isomorfos del curso

> **Fuente (apunte oficial y Clase 05 (2022)):** Síntesis de `T03_2026_apunte_cap04_algebra_de_boole_v4.4.pdf` (págs. PDF 3 y 6–7) y `T03_2022_clase_05_algebra_de_boole.md` (`p003`–`p010`, `00:15:15–00:50:51`).

Un **modelo** es una instancia concreta que satisface los 7 axiomas. Como los tres modelos presentados en clase son **isomorfos**, cualquier demostración hecha en el modelo aritmético binario se traduce automáticamente a lógica proposicional y a circuitos físicos de llaves eléctricas.

```mermaid
flowchart LR
    MA["Modelo Aritmetico Binario: G = 0 y 1, op + y punto, compl barra"]
    ML["Modelo Logico: G = F y V, op OR y AND, compl NOT"]
    MC["Modelo Circuital: G = Abierto y Cerrado, op paralelo y serie, llave NC"]
    MA <-->|"0 = F, 1 = V, + = OR, punto = AND"| ML
    MA <-->|"0 = Abierto, 1 = Cerrado, + = paralelo, punto = serie"| MC
    ML <-->|"Base teorica para hardware digital"| MC
```

```text
Reglas completas del modelo aritmético binario (G = {0, 1}):
  0 + 0 = 0     0 · 0 = 0     0' = 1
  0 + 1 = 1     0 · 1 = 0     1' = 0
  1 + 0 = 1     1 · 0 = 0
  1 + 1 = 1  <- clave: en aritmética común sería 2 o 0 con acarreo; aquí da 1 (por Axioma 5a)

Convención de precedencia y notación:
  1. Complemento (') > AND (·) > OR (+)
  2. Se omite el punto: a · b se escribe ab.
```

### 1.3 Principio de dualidad, propiedades fundamentales y leyes de De Morgan

> **Fuente (apunte oficial, Stallings y Clase 05 (2022)):** Compilación de `T03_2026_apunte_cap04_algebra_de_boole_v4.4.pdf` (págs. PDF 4–5 y 10–11), `T03_2022_clase_05_algebra_de_boole.md` (`p005`–`p007`, `00:25:21–00:35:22`) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Sec. 20.1, Tabla 20.2, pág. libro 20-4 / PDF 774).

- **Principio de dualidad:** los axiomas se organizan por pares duales; toda identidad booleana válida sigue siendo válida si se intercambian simultáneamente `0 <-> 1` y `+ <-> ·` (manteniendo variables y complementos intactos). Para demostrar la propiedad dual basta reemplazar cada paso de la prueba original por su paso dual.

| Propiedad | Forma primaria (`+`) | Forma dual (`·`) | Utilidad práctica |
|---|---|---|---|
| **Asociativa** | `a + (b + c) = (a + b) + c` | `a · (b · c) = (a · b) · c` | Permite compuertas de múltiples entradas sin paréntesis |
| **Idempotencia** | `a + a = a` | `a · a = a` | Elimina duplicados al duplicar términos en Karnaugh |
| **Neutros cruzados (dominación)** | `a + 1 = 1` | `a · 0 = 0` | Fija salidas constantes y justifica absorción |
| **Involución** | `(a')' = a` | — | La doble negación cancela inversiones en cascada |
| **Absorción** | `a + ab = a` | `a(a + b) = a` | Elimina términos redundantes incluidos en uno más simple |
| **Absorción con complemento** | `a + a'b = a + b` | `a(a' + b) = ab` | Simplifica literales redundantes en expresiones mixtas |
| **Adyacencia lógica** | `ab + ab' = a` | `(a + b)(a + b') = a` | **Base teórica de los Mapas de Karnaugh** |
| **Consenso** | `ab + a'c + bc = ab + a'c` | `(a+b)(a'+c)(b+c) = (a+b)(a'+c)` | Permite suprimir términos redundantes o agregarlos para evitar azares |
| **Leyes de De Morgan (2 vars)** | `(a + b)' = a' · b'` | `(a · b)' = a' + b'` | Convierte sumas en productos negados y habilita redes `NAND`/`NOR` |
| **De Morgan generalizado (`n` vars)** | `(a1 + a2 + ... + an)' = a1'a2'...an'` | `(a1a2...an)' = a1' + a2' + ... + an'` | Invertir un bloque completo cambia `+` por `·` y niega cada literal |

```text
Demostración de Consenso (análisis algebraico paso a paso):
  ab + a'c + bc = ab + a'c + bc · 1               ; Axioma 3b (neutro multiplicativo)
                = ab + a'c + bc · (a + a')        ; Axioma 6  (complemento)
                = ab + a'c + abc + a'bc           ; Axioma 5b (distributiva)
                = (ab + abc) + (a'c + a'bc)       ; Conmutativa + Asociativa
                = ab(1 + c) + a'c(1 + b)          ; Axioma 5b (factor común)
                = ab · 1 + a'c · 1                ; Neutro cruzado (1 + x = 1)
                = ab + a'c                        ; Axioma 3b

Trucos docentes para demostraciones (Diapositiva Práctico 3 (2026), pág. PDF 3):
  1. Sumar "+ 0" escrito como "+ (a · a')", o multiplicar "· 1" escrito como "· (a + a')".
  2. Si la prueba desde la izquierda se traba, partir desde el miembro derecho.
```

---

---

## 2. Funciones booleanas, tablas de verdad y formas canónicas

> **Siglas de esta sección**
> - **M_i**: maxitérmino `i` (suma canónica que vale `0` únicamente en la fila `i`)
> - **m_i**: minitérmino `i` (producto canónico que vale `1` únicamente en la fila `i`)
> - **POS** (*Product of Sums*): forma producto de sumas (producto de maxitérminos en forma canónica)
> - **SOP** (*Sum of Products*): forma suma de productos (suma de minitérminos en forma canónica)
> - **XNOR** (*Exclusive NOR*): equivalencia lógica (`1` cuando ambas entradas son iguales)
> - **XOR** (*Exclusive OR*): disyunción exclusiva (`⊕`, suma módulo 2)

### 2.1 Expresiones, tablas de verdad y conectivas binarias

> **Fuente (apunte oficial y Clase 05 (2022)):** Basado en `T03_2026_apunte_cap04_algebra_de_boole_v4.4.pdf` (págs. PDF 7–8) y `T03_2022_clase_05_algebra_de_boole.md` (`p010`–`p014`, `00:50:52–01:10:57`).

- **Expresión booleana (definición recursiva):** es (1) una constante (`0` o `1`) o una variable; (2) el complemento de una expresión booleana; o (3) el `OR` (`+`) o el `AND` (`·`) de dos expresiones booleanas.
- **Función booleana:** aplicación $f: G^n \to G$ que asigna a cada $n$-upla de entrada un único valor en $\{0, 1\}$. Su tabla de verdad tiene exactamente **$2^n$ filas** (combinaciones posibles, numeradas de `0` a `2^n - 1`).
- **Conectivas binarias (`n = 2`):** existen $2^{2^2} = 2^4 = 16$ funciones booleanas posibles de dos variables. En general, existen $2^{2^n}$ funciones booleanas de $n$ variables.

| `a` | `b` | `OR` (`a+b`) | `AND` (`ab`) | `XOR` (`a⊕b`) | `NOR` (`(a+b)'`) | `NAND` (`(ab)'`) | `XNOR` / Equiv. (`a==b`) |
|---|---|---|---|---|---|---|---|
| `0` | `0` | `0` | `0` | `0` | `1` | `1` | `1` |
| `0` | `1` | `1` | `0` | `1` | `0` | `1` | `0` |
| `1` | `0` | `1` | `0` | `1` | `0` | `1` | `0` |
| `1` | `1` | `1` | `1` | `0` | `0` | `0` | `1` |

- **Propiedades del operador `XOR` (`a ⊕ b = a'b + ab'`):**
  1. Es la **suma aritmética binaria módulo 2** (y también la función lógico-comparativa `a != b`).
  2. Cumple asociativa, conmutativa y distributiva del `AND` respecto a `XOR`: `a · (b ⊕ c) = ab ⊕ ac`.
  3. Identidades clave: `a ⊕ 0 = a`, `a ⊕ 1 = a'`, `a ⊕ a = 0`, `a ⊕ a' = 1`, y propiedad cancelativa (`a ⊕ b = a ⊕ c => b = c`).

### 2.2 Formas canónicas (`SOP` y `POS`) y notaciones $\Sigma$ y $\Pi$

> **Fuente (apunte oficial, diapositiva y Clase 05 (2022)):** Síntesis de `T03_2026_apunte_cap04_algebra_de_boole_v4.4.pdf` (págs. PDF 8–10), `T03_2026_diapo_practico_03_boole_karnaugh.pdf` (págs. PDF 4–6) y `T03_2022_clase_05_algebra_de_boole.md` (`p013`–`p018`, `01:00:55–01:31:23`).

Toda función booleana puede representarse de cuatro formas equivalentes: tabla de verdad, notación suma $\Sigma$ (o $\sigma$), notación producto $\Pi$, y expresión algebraica.

| Concepto | Suma de Productos Canónicos (`SOP` canónico) | Producto de Sumas Canónicas (`POS` canónico) |
|---|---|---|
| **Término elemental** | **Producto canónico (minitérmino $m_i$):** `AND` donde aparecen **todas** las `n` variables exactamente una vez. | **Suma canónica (maxitérmino $M_i$):** `OR` donde aparecen **todas** las `n` variables exactamente una vez. |
| **Regla de signo de cada variable** | `1` $\to$ variable **directa** (`x`); `0` $\to$ variable **complementada** (`x'`). | `0` $\to$ variable **directa** (`x`); `1` $\to$ variable **complementada** (`x'`). |
| **Cuándo se activa el término** | Vale `1` **únicamente** en la fila `i` de la tabla de verdad. | Vale `0` **únicamente** en la fila `i` de la tabla de verdad. |
| **Filas seleccionadas** | Filas donde `f = 1` $\to$ notación $\Sigma(\dots)$ o $\sigma(\dots)$. | Filas donde `f = 0` $\to$ notación $\Pi(\dots)$. |
| **Relación dual entre sí** | $M_i = (m_i)'$ por De Morgan; los índices de $\Sigma$ y $\Pi$ son **conjuntos complementarios** en `{0, ..., 2^n - 1}`. | |

```text
Teorema de expansión de Shannon / productos canónicos (Cap. 4, pág. PDF 9):
  f(x1, ..., xn) = Σ_{i=0}^{2^n - 1} m_i · f(i)

Ejemplo completo para n = 3 (Primer Parcial 2024 · Pregunta 2): f(a, b, c) = ab + a'bc'
  Fila | a b c | f | Minitérmino m_i (para f=1) | Maxitérmino M_i (para f=0)
  -----+-------+---+-----------------------------+----------------------------
    0  | 0 0 0 | 0 | —                           | M0 = a + b + c
    1  | 0 0 1 | 0 | —                           | M1 = a + b + c'
    2  | 0 1 0 | 1 | m2 = a'bc'                  | —
    3  | 0 1 1 | 0 | —                           | M3 = a + b' + c'
    4  | 1 0 0 | 0 | —                           | M4 = a' + b + c
    5  | 1 0 1 | 0 | —                           | M5 = a' + b + c'
    6  | 1 1 0 | 1 | m6 = abc'                   | —
    7  | 1 1 1 | 1 | m7 = abc                    | —

  Notación Sigma: f(a, b, c) = Σ(2, 6, 7)
  Notación Pi:    f(a, b, c) = Π(0, 1, 3, 4, 5)    (complemento en {0..7})
  SOP canónica:   f(a, b, c) = a'bc' + abc' + abc
  POS canónica:   f(a, b, c) = (a+b+c)(a+b+c')(a+b'+c')(a'+b+c)(a'+b+c')
```

---

```mermaid
flowchart LR
    TV["Tabla de verdad"] --> SOP["Suma de Minitérminos (SOP)"]
    TV --> POS["Producto de Maxitérminos (POS)"]
    SOP --> K["Mapa de Karnaugh (minimización)"]
    POS --> K
```

---

## 3. Minimización lógica con Mapas de Karnaugh y compuertas universales

> **Siglas de esta sección**
> - **ALS / LS / S** (*Advanced Low-power Schottky / Low-power Schottky / Schottky*): subfamilias TTL de alta velocidad o bajo consumo
> - **BJT** (*Bipolar Junction Transistor*): transistor bipolar de juntura
> - **CMOS** (*Complementary Metal Oxide Semiconductor*): tecnología de transistores de efecto de campo complementarios
> - **MOSFET** (*Metal Oxide Semiconductor Field Effect Transistor*): transistor de efecto de campo controlado por voltaje
> - **NAND / NOR**: compuertas `AND` negada y `OR` negada (operadores lógicamente completos por sí solos)
> - **RTL / TTL** (*Resistor-Transistor Logic / Transistor-Transistor Logic*): lógicas históricas basadas en transistores bipolares
> - **X**: condición indiferente (*don't care*), entrada no alcanzada o salida irrelevante

### 3.1 Por qué minimizar sistemáticamente y código Gray

> **Fuente (apunte oficial y Clase 05 (2022)):** Síntesis de `T03_2026_apunte_cap04_algebra_de_boole_v4.4.pdf` (págs. PDF 10–14), `T03_2026_diapo_practico_03_boole_karnaugh.pdf` (págs. PDF 10–14) y `T03_2022_clase_05_algebra_de_boole.md` (`p020`–`p028`, `01:36:25–02:19:21`).

La reducción algebraica manual depende del orden en que se apliquen las reglas (`fg + fg' = f`, absorción, distributiva) y **no garantiza** alcanzar el mínimo global (`Cap. 4`, pág. PDF 11). Para lograr una expresión mínima en **dos niveles** (`AND`-`OR` sin paréntesis o `OR`-`AND` sin paréntesis) existen dos métodos sistemáticos:
1. **Método de Quine–McCluskey:** método algorítmico/numérico apto para computadoras con cualquier cantidad de variables.
2. **Mapas de Karnaugh:** método gráfico bidimensional (o de dos planos para 5 variables) basado en **código Gray** (`00, 01, 11, 10`), donde dos celdas adyacentes —incluidos los bordes opuestos por circularidad— difieren en **exactamente un bit**, permitiendo eliminar la variable que cambia por la regla `fg + fg' = f`.

```mermaid
flowchart LR
    TV["1. Tabla de verdad (2^n filas)"] --> MK["2. Mapa de Karnaugh (orden Gray, toroidal)"]
    MK --> GR["3. Agrupar rectángulos de tamaño 2^k más grandes posibles"]
    GR --> EX["4. Expresión mínima en 2 niveles (SOP con 1s / POS con 0s)"]
    EX --> UN["5. Conversión directa a NAND-NAND o NOR-NOR"]
```

### 3.2 Plantillas de Mapas de Karnaugh (2, 3, 4 y 5 variables)

> **Fuente (apunte oficial y verificación propia):** Índices decimales de minitérminos verificados sobre `T03_2026_apunte_cap04_algebra_de_boole_v4.4.pdf` (pág. PDF 12) y `T03_2026_taller_03_boole_y_combinatorios.pdf` (pág. 1).

```text
Mapa de 2 variables f(a, b):       Mapa de 3 variables f(a, b, c):
      b \ a |  0  |  1 |                 c \ ab | 00 | 01 | 11 | 10 |
      ------+-----+----+                 -------+----+----+----+----+
         0  | m0  | m2 |                    0   | m0 | m2 | m6 | m4 |
         1  | m1  | m3 |                    1   | m1 | m3 | m7 | m5 |

Mapa de 4 variables f(a, b, c, d):
      cd \ ab | 00  | 01  | 11  | 10  |    (Nota de circularidad:
      --------+-----+-----+-----+-----+     - fila 00 es adyacente a fila 10
         00   | m0  | m4  | m12 | m8  |     - col  00 es adyacente a col  10
         01   | m1  | m5  | m13 | m9  |     - las 4 esquinas m0,m2,m8,m10 forman
         11   | m3  | m7  | m15 | m11 |       un rectángulo válido de 4 celdas)
         10   | m2  | m6  | m14 | m10 |

Mapa de 5 variables f(a, b, c, d, e) — dos planos de 4 variables superpuestos (a = 0 y a = 1):
         a = 0 (m0..m15)                     a = 1 (m16..m31)
      de \ bc | 00  | 01  | 11  | 10 |    de \ bc | 00  | 01  | 11  | 10 |
      --------+-----+-----+-----+----+    --------+-----+-----+-----+----+
         00   | m0  | m4  | m12 | m8 |       00   | m16 | m20 | m28 | m24|
         01   | m1  | m5  | m13 | m9 |       01   | m17 | m21 | m29 | m25|
         11   | m3  | m7  | m15 | m11|       11   | m19 | m23 | m31 | m27|
         10   | m2  | m6  | m14 | m10|       10   | m18 | m22 | m30 | m26|
  (Adyacencia espacial 3D: cada celda en a=0 es adyacente a su celda homóloga en a=1.)
```

*(Nota práctica: en `T03_2026_apunte_cap04` pág. 12 también se muestra el mapa de 5 variables separando por `e = 0` y `e = 1`; ambas convenciones son válidas siempre que se indique explícitamente qué variable separa los dos planos y cuál es el bit más significativo).*

### 3.3 Reglas de agrupación, implicantes primos esenciales y *don't care* (`X`)

> **Fuente (Clase 05 (2022), Stallings y Práctico 3 (2025)):** Síntesis de `T03_2022_clase_05_algebra_de_boole.md` (`p023`–`p028`, `01:51:32–02:19:21`), `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Sec. 20.3, págs. libro 20-12–20-13 / PDF 782–783) y `T03_2025_practico_03_boole_karnaugh_combinatorios.pdf` (págs. PDF 1–2).

- **Implicante:** todo rectángulo válido de tamaño $2^k$ ($1, 2, 4, 8, 16, \dots$) que contiene solo `1`s (o `X`).
- **Implicante primo:** un implicante que **no está contenido** en ningún otro rectángulo válido más grande (maximizar tamaño).
- **Implicante primo esencial:** un implicante primo que cubre al menos un `1` que **ningún otro** implicante primo puede cubrir. **Regla sistemática:** seleccionar primero todos los implicantes primos esenciales, y luego elegir la menor cantidad posible de implicantes primos adicionales para cubrir los `1`s restantes.
- **Condiciones indiferentes (*don't care* `X`):** combinaciones de entrada imposibles o cuya salida no importa (ej.: códigos `1010..1111` en decimal codificado en binario, o `-4` en `f(x) = -x` con complemento a 2 de 3 bits).
  - Se incluyen en un rectángulo **solo si** agrandan un grupo de `1`s hasta una potencia de 2 mayor.
  - **Error clásico:** jamás se agregan rectángulos para cubrir `X`s solas cuando ya todos los `1`s están cubiertos.
- **Agrupación de ceros (`0`) para obtener `POS` mínimo:** se buscan los rectángulos más grandes de `0`s (y `X`s útiles). En cada rectángulo se forma una **suma** con las variables que no cambian, siguiendo la convención de maxitérminos (`0` $\to$ directa, `1` $\to$ complementada), y se multiplican esas sumas (`Taller 3 (2026) · Parte A Ej. 2` y `2024_parcial_1_solucion.pdf` pág. 4).
- **Dos advertencias clave del Práctico 3 (2025):**
  1. **No unicidad (*Práctico 3 (2025) · Ej. 6*):** el mínimo en dos niveles puede no ser único (por ejemplo, cuando hay empates simétricos para cubrir los `1`s no esenciales).
  2. **Mínimo en dos niveles vs. mínimo absoluto de compuertas (*Práctico 3 (2025) · Pregunta (e)*):** Karnaugh minimiza en **dos niveles** (`AND`-`OR`), pero **no asegura** la menor cantidad absoluta de compuertas si se permiten 3 o más niveles (como ocurre en el sumador completo con `XOR`).

### 3.4 Compuertas universales (`NAND` y `NOR`), completitud lógica y tecnología electrónica

> **Fuente (apuntes, Stallings y Clases 05–06 (2022)):** Basado en `T03_2026_apunte_cap04_algebra_de_boole_v4.4.pdf` (pág. PDF 10), `T03_2026_apunte_cap05_circuitos_combinatorios_v5.1.pdf` (págs. PDF 2–10), `T03_2022_clase_05_algebra_de_boole.md` (`p018`–`p019`), `T03_2022_clase_06_circuitos_combinatorios_1.md` (`p001`–`p015`) y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` (Sec. 20.2, págs. libro 20-5–20-7 / PDF 775–777).

Un conjunto de operadores es **lógicamente completo** si permite expresar cualquier función booleana. Basta demostrar que implementa `{AND, OR, NOT}` (o `{OR, NOT}` o `{AND, NOT}`). Tanto **`NAND`** como **`NOR`** son operadores lógicamente completos **por sí solos** (compuertas universales).

```text
Síntesis de básicas con solo NAND (a # b = (ab)'):    Síntesis de básicas con solo NOR (a ↓ b = (a+b)'):
  NOT(a)   = a # a        = (aa)' = a'                 NOT(a)   = a ↓ a        = (a+a)' = a'
  AND(a,b) = (a # b) # (a # b) = ((ab)')' = ab         OR(a,b)  = (a ↓ b) ↓ (a ↓ b) = ((a+b)')' = a+b
  OR(a,b)  = (a # a) # (b # b) = (a'·b')' = a + b      AND(a,b) = (a ↓ a) ↓ (b ↓ b) = (a'+b')' = a·b

Conversión directa de circuito en 2 niveles (por De Morgan):
  SOP (AND -> OR)    === doble negación ===>  NAND -> NAND   (agregar burbujas a salida de AND y entradas de OR)
  POS (OR  -> AND)   === doble negación ===>  NOR  -> NOR    (agregar burbujas a salida de OR y entradas de AND)
```

| Tecnología / Familia | Principio físico | Ventajas y desventajas en el curso (`Cap. 5`, `Clase 06 (2022)`) |
|---|---|---|
| **Relés electromecánicos** | Bobina + lámina metálica (`MARK I`) | Muy lentos (inercia mecánica de piezas móviles); un relé normalmente cerrado implementa `NOT` y dos en serie `AND`. |
| **Válvulas de vacío (Triodo)** | Filamento caliente + rejilla (`ENIAC`) | Sin partes mecánicas grandes pero enorme consumo y calor (`~170 kW` en `ENIAC`), gran tamaño y fragilidad. |
| **BJT: `RTL` y `TTL` (`74xx`)** | Transistores bipolares en corte/saturación | `RTL` disipaba demasiado calor en resistencias; `TTL` (`7400` `NAND`, `7402` `NOR`, `7408` `AND`, `7432` `OR`) redujo corrientes; `S`/`LS`/`ALS` mejoraron velocidad con diodos Schottky, pero consumen corriente aún en reposo. |
| **MOSFET: `CMOS`** | Par canal-p (arriba, lógica negativa) + canal-n (abajo, lógica positiva) | Resistencia de conducción y fugas en reposo casi nulas. **Solo disipa calor apreciable al conmutar** (zona intermedia donde ambos transistores conducen a la vez): la potencia crece proporcionalmente a la **frecuencia de reloj** (riesgo térmico del *overclocking*). |

---

---

## 4. Práctica integrada: Boole, Formas Canónicas y Karnaugh

> **Siglas de esta sección**
> - **ALU** (*Arithmetic Logic Unit*): unidad aritmético-lógica
> - **BCD** (*Binary-Coded Decimal*): decimal codificado en binario
> - **b_in / b_out** (*Borrow In / Borrow Out*): préstamo de entrada y préstamo de salida en un restador
> - **Ca2**: representación entera en complemento a 2
> - **CS / OE**: selección de chip (`CS`) y habilitación de salida triestado (`OE`)
> - **DEC / MUX**: decodificador y multiplexor
> - **NAND / NOR / XOR**: compuertas lógicas universales y exclusiva
> - **POS / SOP**: producto de sumas y suma de productos
> - **VCC / GND**: alimentación lógica (`1`) y tierra (`0`)

### 4.1 Demostraciones algebraicas y De Morgan — *Práctico 3 (2025) · Ej. 1e y Ej. 2a*

> **Fuente:** Enunciados en `T03_2025_practico_03_boole_karnaugh_combinatorios.pdf` (pág. PDF 1); resoluciones paso a paso verificadas contra los postulados de `T03_2026_apunte_cap04_algebra_de_boole_v4.4.pdf`.

```text
1) Demostrar: a + a'·b = a + b   (Absorción con complemento — Práctico 3 (2025) · Ej. 1e)
   a + a'·b = (a + a') · (a + b)   ; Axioma 5a (distributiva de + sobre ·)
            = 1 · (a + b)          ; Axioma 6  (a + a' = 1)
            = a + b                ; Axioma 3b + Conmutativa (1 es neutro de ·)

2) Demostrar: a·b' + a'·b + a'·b' = a' + b'   (Práctico 3 (2025) · Ej. 2a)
   a·b' + a'·b + a'·b' = a·b' + a'·b' + a'·b        ; Axioma 4a (conmutativa de +)
                       = (a + a')·b' + a'·b         ; Axioma 5b (factor común b')
                       = 1·b' + a'·b                ; Axioma 6  (a + a' = 1)
                       = b' + a'·b                  ; Axioma 3b (neutro)
                       = (b' + a') · (b' + b)       ; Axioma 5a (distributiva)
                       = (b' + a') · 1              ; Axioma 6
                       = a' + b'                    ; Axioma 3b + Conmutativa
```

### 4.2 Formas canónicas, Karnaugh `SOP`/`POS` e implementación `NAND`/`NOR` — *Primer Parcial 2024 · Pregunta 2*

> **Fuente:** `2024_parcial_1_solucion.pdf` (págs. PDF 1, 3 y 4) y extensión propia verificada a redes `NAND`-`NAND` y `NOR`-`NOR`.

**Consigna:** Dada $f(a,b,c) = ab + a'bc'$: (a) expresar como suma de productos canónicos; (b) minimizar en dos niveles por Karnaugh (`SOP`); (c) minimizar agrupando ceros (`POS`). *(Extensión: implementar ambas mínimas con compuertas universales).*

```text
(a) Tabla de verdad y SOP canónica:
    f vale 1 en: 010 (m2 = a'bc'), 110 (m6 = abc') y 111 (m7 = abc)  =>  f(a,b,c) = a'bc' + abc' + abc

(b) Mapa de Karnaugh agrupando 1s (SOP):        (c) Mapa de Karnaugh agrupando 0s (POS):
      c \ ab | 00 | 01 | 11 | 10 |                    c \ ab | 00 | 01 | 11 | 10 |
      -------+----+----+----+----+                    -------+----+----+----+----+
         0   |    | [1 | 1] |    |                       0   | (0 |    |    | 0) |
         1   |    |    |  1 |    |                       1   | (0 |  0)|    | 0) |
      Grupo 1 (horiz. m2,m6): b·c'                    Grupo A (cuadrado m0,m1,m4,m5): b = 0  -> término (b)
      Grupo 2 (vert.  m6,m7): a·b                     Grupo B (horiz.   m1,m3):       a=0,c=1-> término (a + c')
      => f_SOP = a·b + b·c'                           => f_POS = b · (a + c')
      (Equivalencia por distributiva: b·(a + c') = a·b + b·c')

Implementación universal (análisis propio):
  - Solo NAND (desde f_SOP):   f = ((a·b)' · (b·c')')'      -> 1 NOT (c'), 2 NAND (a,b) y (b,c'), 1 NAND final
  - Solo NOR  (desde f_POS):   f = (b' + (a + c')')'        -> 1 NOT (c'), 1 NOR (a,c'), 1 NOT (b'), 1 NOR final
```

### 4.3 Mapas de Karnaugh de 4 y 5 variables — *Taller 3 (2026) · Parte A, Ej. 2b y Ej. 3*

> **Fuente:** Enunciados en `T03_2026_taller_03_boole_y_combinatorios.pdf` (pág. PDF 1); resoluciones y mapas verificados computacionalmente mediante algoritmo de Quine–McCluskey en Python.

#### A) *Taller 3 (2026) · Parte A, Ej. 2b*: $f(x,y,z,w) = \Pi(6, 7, 14, 15)$ (agrupación de ceros vs. unos)

```text
Ubicación de ceros (0110=6, 0111=7, 1110=14, 1111=15):
  zw \ xy | 00 | 01 | 11 | 10 |
  --------+----+----+----+----+
     00   |  1 |  1 |  1 |  1 |
     01   |  1 |  1 |  1 |  1 |
     11   |  1 |  0 |  0 |  1 |  <- m7(0111) y m15(1111)
     10   |  1 |  0 |  0 |  1 |  <- m6(0110) y m14(1110)

1. Agrupando CEROS (POS): un único rectángulo de 4 ceros donde y = 1, z = 1 (x y w cambian).
   En maxitérminos (1 -> negado):  f(x,y,z,w) = y' + z'
2. Agrupando UNOS (SOP): dos rectángulos de 8 unos:
   - Filas zw = 00 y 01 completas (8 unos): z = 0 -> término z'
   - Columnas xy = 00 y 10 completas (8 unos): y = 0 -> término y'
   => f(x,y,z,w) = y' + z'   (ambos métodos coinciden exactamente).
```

#### B) *Taller 3 (2026) · Parte A, Ej. 3*: $f(x,y,z,w,t) = \Sigma(0,2,4,6,9,11,13,15,17,21,25,27,29,30,31)$

```text
          x = 0 (m0..m15)                             x = 1 (m16..m31)
  wt \ yz | 00 | 01 | 11 | 10 |               wt \ yz | 00 | 01 | 11 | 10 |
  --------+----+----+----+----+               --------+----+----+----+----+
     00   |  1 |  1 |    |    |  (m0, m4)        00   |    |    |    |    |
     01   |    |    |  1 |  1 |  (m13, m9)       01   |  1 |  1 |  1 |  1 |  (m17,m21,m29,m25)
     11   |    |    |  1 |  1 |  (m15, m11)      11   |    |    |  1 |  1 |  (m31, m27)
     10   |  1 |  1 |    |    |  (m6, m2)        10   |    |    |  1 |    |  (m30)

Implicantes primos esenciales (los 4 son esenciales y cubren los 15 minitérminos):
  1. Cubo 3D de 8 celdas (wt in {01,11}, yz in {11,10} en x=0 Y x=1 -> {9,11,13,15,25,27,29,31}):
     No cambian y = 1, t = 1                                         =>  y·t
  2. Esquinas/bordes sup-inf de x=0 (wt in {00,10}, yz in {00,01} -> {0,2,4,6}):
     No cambian x = 0, y = 0, t = 0                                  =>  x'·y'·t'
  3. Fila wt = 01 completa en x=1 (4 celdas -> {17,21,25,29}):
     No cambian x = 1, w = 0, t = 1                                  =>  x·w'·t
  4. Pareja vertical {m30, m31} en x=1 (wt in {11,10}, yz = 11):
     No cambian x = 1, y = 1, z = 1, w = 1                           =>  x·y·z·w

Expresión mínima en 2 niveles:  f(x,y,z,w,t) = y·t + x'·y'·t' + x·w'·t + x·y·z·w
```
---

## 5. Profundización bibliográfica (Morris Mano, Stallings y CS:APP)

> **Siglas de esta sección**
- **NAND / NOR**: compuertas universales NO-Y / NO-O
- **POS / SOP** (*Product of Sums / Sum of Products*): producto de sumas / suma de productos

> **Fuente (bibliografía complementaria):** Morris Mano (3.ª ed., Cap. 1, sec. 1-2 a 1-4, págs. 7–18), William Stallings (8.ª ed., Cap. 20 online) y Bryant & O'Hallaron (CS:APP 3.ª ed., Cap. 2, sec. 2.1.6, pág. 86).

| Concepto | Aporte de Morris Mano (3.ª ed.) | Aplicación práctica |
|---|---|---|
| **Álgebra de conmutación `B2`** | Precisa que el álgebra booleana usada en hardware es el caso binario `B2` con `{0, 1}` y que el *buffer* lógico no cambia el valor binario sino que amplifica potencia eléctrica (*sec. 1-2 y 1-3, págs. 7–8*). | Explica la diferencia entre función lógica ideal y capacidad de corriente (*fan-out*) en circuitos reales. |
| **Simplificación algebraica vs. mapa** | Compara una expresión de 6 compuertas reducida a 4 manteniendo idéntica tabla de verdad y presenta el mapa de Karnaugh como disposición pictórica de la tabla (*sec. 1-3 y 1-4, págs. 12–13, 16*). | Permite verificar rápidamente agrupamientos de esquinas (`B'D'`) y términos *don't-care* en 4 variables. |
| **Implementación `NAND` / `NOR`** | Muestra la equivalencia gráfica de dos niveles `AND-OR` convertida a `NAND-NAND` usando el símbolo alternativo `OR` con entradas negadas (*sec. 1-4, pág. 18*). | Método directo para pasar de `SOP` o `POS` a un único tipo de compuerta universal en parciales. |

---

## Anexo A: Siglas y variables de este documento

> **Fuente:** Consolidado de `T03_2026_apunte_cap04_algebra_de_boole_v4.4.pdf`, `T03_2026_apunte_cap05_circuitos_combinatorios_v5.1.pdf`, `T03_2026_apunte_cap06_memorias_rom_v5.pdf` y `William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf`.

| Sigla / Símbolo | Inglés / Origen | Significado en español |
|---|---|---|
| **A_{m-1}..A_0** | *Address lines* | Líneas de dirección de entrada de una memoria (`m` bits) |
| **ALS / LS / S** | *Advanced Low-power / Low-power / Schottky* | Variantes rápidas y de menor consumo de la familia lógica `TTL` |
| **ALU** | *Arithmetic Logic Unit* | Unidad aritmético-lógica |
| **AND / OR / NOT** | Compuertas lógicas básicas | Conjunción (`·`), disyunción (`+`) y complemento (`'`) |
| **B / KB / MB** | *Byte / Kilobyte / Megabyte* | `1 B = 8 bits`; `1 KB = 1024 B`; `1 MB = 1024 KB` |
| **BCD** | *Binary-Coded Decimal* | Decimal codificado en binario (`4` bits para `0..9`) |
| **BIOS / POST** | *Basic I/O System / Power-On Self Test* | Rutinas básicas de arranque y autocomprobación inicial |
| **BJT** | *Bipolar Junction Transistor* | Transistor bipolar de juntura (base, emisor, colector) |
| **b_in / b_out** | *Borrow In / Borrow Out* | Préstamo de entrada y préstamo de salida en un restador binario |
| **C / N / P / V / Z** | *Carry / Negative / Parity / oVerflow / Zero* | Banderas de estado de la `ALU` |
| **Ca2** | — | Representación entera con signo en complemento a 2 |
| **CLA / RCA** | *Carry-Lookahead / Ripple-Carry Adder* | Sumador con acarreo anticipado / sumador en cascada lineal |
| **CMOS / MOSFET** | *Complementary MOS / Metal Oxide Semiconductor FET* | Transistores de efecto de campo complementarios de bajo consumo en reposo |
| **CS / OE** | *Chip Select / Output Enable* | Selección lógica (`0` fuerza salidas a `0`) y habilitación triestado (`0` pone `Z`) |
| **D_{n-1}..D_0** | *Data lines* | Líneas de datos de salida de una memoria (`n` bits) |
| **DEC / MUX / DEMUX** | *Decoder / Multiplexer / Demultiplexer* | Decodificador, multiplexor y demultiplexor combinatorios |
| **EEPROM / EPROM / PROM** | *Electrically Erasable / Erasable / Programmable ROM* | Variantes de `ROM` programables (fusibles, UV y eléctrica) |
| **FA / HA** | *Full Adder / Half Adder* | Sumador completo (con `c_in`) y medio sumador (sin `c_in`) |
| **G / E** | *Gate / Enable* | Entrada de habilitación de un integrado o decodificador |
| **G_i / P_i** | *Generate / Propagate* | Señales de generación y propagación de acarreo en un `CLA` |
| **GND / VCC** | *Ground / Voltage Common Collector* | Tierra (`0` lógico) y alimentación positiva (`1` lógico) |
| **LUT** | *Lookup Table* | Tabla de búsqueda precalculada en memoria |
| **m_i / M_i** | *Minterm / Maxterm* | Producto canónico `i` (`=1` solo en fila `i`) / suma canónica `i` (`=0` solo en fila `i`) |
| **NAND / NOR / XOR / XNOR** | Compuertas derivadas | `AND` negada, `OR` negada, `OR` exclusivo (`⊕`) y equivalencia |
| **PAL / PLA** | *Programmable Array Logic / Logic Array* | Arreglos programables (`AND` prog.+`OR` fija / ambas programables) |
| **POS / SOP** | *Product of Sums / Sum of Products* | Producto de sumas y suma de productos |
| **ROM** | *Read-Only Memory* | Memoria de solo lectura (circuito combinatorio de $2^m \times n$) |
| **RTL / TTL** | *Resistor- / Transistor-Transistor Logic* | Familias lógicas históricas basadas en transistores bipolares |
| **TDM** | *Time Division Multiplexing* | Multiplexación por división en el tiempo |
| **T_p** | *Propagation delay* | Tiempo de propagación de una compuerta o etapa |
| **X / Z** | *Don't care / High impedance* | Condición indiferente en Karnaugh (`X`) y tercer estado eléctrico (`Z`) |

---

---

## Anexo B: Registro completo de fuentes citadas

| Archivo en el repositorio | Tipo | Secciones respaldadas |
|---|---|---|
| `Material_Curso/Temario/04_Algebra_de_Bool/Notas_04_Algebra_de_Boole_2026_v4.4.pdf` | Apunte oficial | Portada, Secciones 1, 2, 3, 8, Anexo A |
| `Material_Curso/OpenFING/Teorico_2022/2022_clase_05_algebra_de_boole.md` | Transcripción clase | Portada, Secciones 1, 2, 3 |
| `Material_Curso/OpenFING/Teorico_2022/2022_clase_06_circuitos_combinatorios_1.md` | Transcripción clase | Portada, Secciones 3, 4, 5 |
| `Material_Curso/Bibliografia/William_Stallings_Computer_Organization_and_Architecture_8th_Ed_2010.pdf` | Bibliografía | Secciones 1, 3, 4, 5, 6, Anexo A |
| `Material_Curso/Bibliografia/Morris_Mano_Computer_System_Architecture_3rd_Ed.pdf` | Bibliografía | Complemento bibliográfico (Cap. 1, sec. 1-2 a 1-4, págs. 7–18) |
