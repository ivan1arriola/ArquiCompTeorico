# 01 — Sistemas de numeración

**Arquitectura de Computadoras · Facultad de Ingeniería · Universidad de la República**  
**Colección V5 | Documento piloto | Fuente principal:** Notas de Teórico, versión 4.6 (2026).  
**Revisión:** 28/11/2026. Material de estudio personalizado, no oficial. Estado editorial: `redactado`; pendiente de auditoría integral y edición visual final.

## Contenido

1. [Orientación y objetivos](#1-orientación-y-objetivos)
2. [Del valor a su representación](#2-del-valor-a-su-representación)
3. [El polinomio característico](#3-el-polinomio-característico)
4. [Conversión de enteros](#4-conversión-de-enteros)
5. [Conversión de fracciones](#5-conversión-de-fracciones)
6. [Exactitud, periodicidad y error](#6-exactitud-periodicidad-y-error)
7. [Bases que son potencias de otras bases](#7-bases-que-son-potencias-de-otras-bases)
8. [Aritmética en diferentes bases](#8-aritmética-en-diferentes-bases)
9. [Selección del procedimiento](#9-selección-del-procedimiento)
10. [Práctica autónoma](#10-práctica-autónoma)
11. [Soluciones desarrolladas](#11-soluciones-desarrolladas)
12. [Síntesis y glosario](#12-síntesis-y-glosario)
13. [Fuentes y trazabilidad](#13-fuentes-y-trazabilidad)

## 1. Orientación y objetivos

Una computadora puede almacenar y procesar información mediante estados físicos distinguibles. Los sistemas digitales binarios utilizan dos valores lógicos, que escribimos como 0 y 1. Las personas, en cambio, estamos acostumbradas a escribir cantidades en decimal. Aprender a cambiar de escritura sin cambiar el valor es una habilidad transversal: más adelante permitirá interpretar direcciones de memoria, datos y operandos de instrucciones. El hexadecimal es especialmente útil porque abrevia las expresiones binarias. [N1; D14; D22; M1; B1]

**Pregunta conductora:** ¿cómo podemos representar una misma cantidad en diferentes bases, recuperar su valor y operar con ella sin depender de la base decimal?

Los objetivos oficiales de 2026, categoría **Uso**, son los siguientes (todos con verbo Aplicar). [O1]

| Objetivo | Desarrollo | Evidencia de práctica |
|---|---|---|
| Realizar conversiones de números entre diferentes bases, aplicando los algoritmos de divisiones/multiplicaciones sucesivas y polinomio característico. | §§3–6, 9 | Práctico 0, ejercicios 1–4; Taller 0; examen julio 2024 |
| Utilizar el método de expansión de dígitos para realizar conversiones entre bases B^K y B. | §7 | Práctico 0, ejercicios 1, 5, 8; Taller 0; examen julio 2022 |
| Realizar operaciones aritméticas con números en diferentes bases (en particular en base 2 y 16). | §8 | Práctico 0, ejercicios 6–7; Taller 0; examen diciembre 2023, parte aritmética; bibliografía |

### Prerrequisitos y ruta

Recordá cuatro operaciones conocidas: potencias (2³ = 2·2·2), fracciones (2⁻³ = 1/8), división entera con resto (29 = 2·14 + 1) y aritmética de columnas. No es necesario haber estudiado circuitos digitales para comprender este documento.

```text
Cantidad → numeral en una base → pesos posicionales → valor
                         │                         │
                         ├─ conversión general ────┤
                         ├─ agrupación de dígitos ─┤
                         └─ aritmética en la base ─┘
```
Figura 1. Ruta conceptual. Reconstrucción propia a partir de N1 y O1.

El módulo 02 estudia códigos (un patrón puede identificar algo que no sea una cantidad); el 03 estudia representaciones internas de longitud limitada, signo y desbordamiento. Aquí trabajamos con numerales matemáticos, sin imponer un ancho fijo de bits salvo cuando una consigna auténtica lo exige.

## 2. Del valor a su representación

Un **número** es un valor; un **numeral** es la escritura de ese valor. Un sistema de numeración establece símbolos y reglas para combinarlos. En un sistema posicional de base entera b ≥ 2, cada posición tiene un peso que es una potencia de b. La base es la cantidad de dígitos disponibles, y sus valores satisfacen 0 ≤ aᵢ < b. [N1, §§1.1–1.3]

El sistema romano muestra que el orden puede importar (IV no significa VI), pero no utiliza los pesos uniformes de un sistema de base. En decimal, 14 y 41 contienen los mismos dígitos, pero el primero vale 1·10 + 4 y el segundo 4·10 + 1. [D14]

| Base | Nombre | Dígitos | Ejemplo de notación |
|---|---|---|---|
| 2 | Binaria | 0, 1 | 1101₂ o 1101b |
| 8 | Octal | 0–7 | 732₈ o 732o |
| 10 | Decimal | 0–9 | 13₁₀ o 13 |
| 16 | Hexadecimal | 0–9, A–F | A2F₁₆, A2Fh o 0xA2F |

En hexadecimal A=10, B=11, C=12, D=13, E=14 y F=15. Un bit (binary digit, dígito binario) es un dígito 0 o 1. Un mismo texto, como 101, puede designar distintos valores según la base: 101₂=5₁₀, 101₈=65₁₀ y 101₁₀=101₁₀. Si no se indica otra base, aquí se entiende decimal. [N1]

### ¿Por qué binario y hexadecimal?

El docente de 2014 explica que distinguir dos niveles físicos resulta más sencillo y robusto que distinguir diez niveles bajo perturbaciones; la clase de 2022 retoma la misma motivación. No significa que un circuito nunca falle ni que todas las cantidades se representen directamente como enteros binarios. [D14; D22; M1]

La cantidad 14 se puede escribir como 14₁₀, 1110₂ o E₁₆ sin cambiar lo que significa como número. En cambio, una tira de bits utilizada como código o dato de ancho fijo puede conservar ceros iniciales que importan. Esta distinción, enfatizada en 2014, anticipa los módulos 02 y 03. [D14]

## 3. El polinomio característico

Sea un numeral de base b con parte entera y fraccionaria:

$$N=(a_n\ldots a_1a_0,a_{-1}\ldots a_{-p})_b=\sum_{i=-p}^{n}a_i b^i.$$

El índice i indica la posición; aᵢ es el valor del dígito; bⁱ es el peso de esa posición. La coma separa los pesos de exponente no negativo de los negativos. [N1, §1.3]

| Dígito de 1011,11₂ | 1 | 0 | 1 | 1 | 1 | 1 |
|---|---:|---:|---:|---:|---:|---:|
| Exponente | 3 | 2 | 1 | 0 | −1 | −2 |
| Peso | 8 | 4 | 2 | 1 | 1/2 | 1/4 |
| Aporte | 8 | 0 | 2 | 1 | 1/2 | 1/4 |

**Ejemplo de la nota:** 1011,11₂ = 8 + 2 + 1 + 1/2 + 1/4 = 11,75₁₀. El procedimiento funciona porque los dígitos son precisamente los coeficientes de esos pesos. [N1, p. 3]

Otros ejemplos de la nota: 1101₂ = 8+4+1=13₁₀ y A2F₁₆ = 10·256+2·16+15=2607₁₀. [N1, p. 3]

### Potencias de dos útiles

| n | 2ⁿ | n | 2ⁿ |
|---:|---:|---:|---:|
| 0 | 1 | 9 | 512 |
| 1 | 2 | 10 | 1024 |
| 2 | 4 | 11 | 2048 |
| 3 | 8 | 12 | 4096 |
| 4 | 16 | 13 | 8192 |
| 5 | 32 | 14 | 16384 |
| 6 | 64 | 15 | 32768 |
| 7 | 128 | 16 | 65536 |
| 8 | 256 | 17 | 131072 |

La clase 2022 destaca que conviene dominar las potencias pequeñas y reconstruir las mayores por multiplicación. Por ejemplo, 2¹⁶=(2⁸)²=65536. [D22]

## 4. Conversión de enteros

Denotaremos B como base origen y b como base destino. La nota distingue dos métodos según la aritmética utilizada. [N1, §1.4]

### 4.1. Caso A: evaluar el polinomio en la base destino

1. Identificar los dígitos y sus posiciones en la base B.
2. Expresar B y cada coeficiente en la base b.
3. Evaluar la suma de potencias con aritmética de b.

Si b=10, el cálculo suele ser más familiar. En el examen de julio de 2024 se pide explicar precisamente este método y aplicarlo a 152₆. [E24]

$$152_6=1\cdot6^2+5\cdot6+2=36+30+2=68_{10}.$$

La solución oficial utiliza la evaluación directa. Una forma equivalente, derivada por factorización (método de Horner), es ((1·6)+5)·6+2=68. En general se comienza con el dígito más significativo y se multiplica el acumulador por B antes de sumar el siguiente dígito. Esto evita calcular cada potencia por separado. [E24; derivación propia]

### 4.2. Caso B: divisiones sucesivas en la base origen

Queremos encontrar los dígitos en base b sin conocerlos previamente. Toda división entera cumple N=bq+r, con 0≤r<b. Al comparar esta igualdad con el polinomio, r es el dígito de las unidades, porque todos los demás términos son múltiplos de b. El cociente q contiene los dígitos restantes. Al repetir, se obtienen los dígitos desde el menos significativo hasta el más significativo. [N1, pp. 4–5; D22; P20]

**Ejemplo de la nota: 653₁₀ a base 2.**

| Dividendo | Cociente | Resto |
|---:|---:|---:|
| 653 | 326 | 1 |
| 326 | 163 | 0 |
| 163 | 81 | 1 |
| 81 | 40 | 1 |
| 40 | 20 | 0 |
| 20 | 10 | 0 |
| 10 | 5 | 0 |
| 5 | 2 | 1 |
| 2 | 1 | 0 |
| 1 | 0 | 1 |

Leer los restos **de abajo hacia arriba**: 1010001101₂. Control: 512+128+8+4+1=653.

La nota también convierte 653 a base 5: los pares cociente/resto son (130,3), (26,0), (5,1), (1,0), (0,1). Resultado 10103₅; control 625+25+3=653. [N1, p. 5]

Dos variantes equivalentes del criterio de parada: seguir hasta cociente cero (incluyendo el último resto), o detenerse al encontrar un cociente menor que b y escribirlo como dígito inicial. La división posterior de ese cociente produciría exactamente ese mismo resto. Para N=0, devolver 0. Para N negativo, convertir su magnitud y anteponer el signo matemático; no se trata de una codificación de enteros con signo. [N1; D22; P20; derivación propia]

```text
N entero no negativo
        ↓
Dividir N entre b ──→ guardar resto
        ↓
 ¿cociente = 0? ── no ──→ usar cociente como N y repetir
        │ sí
        ↓
Leer restos en orden inverso
```
Figura 2. Divisiones sucesivas; reconstrucción del procedimiento de N1.

## 5. Conversión de fracciones

La parte entera y la parte fraccionaria se convierten por separado. Una vez convertidas, se unen en la base destino. Para un valor negativo, trabajar con la magnitud antes de aplicar el signo. [N1, §1.5]

### 5.1. Caso A: evaluar los pesos negativos

La fracción 0,213₈ de la nota equivale a 2/8 + 1/64 + 3/512 = 139/512 = 0,271484375₁₀. La coma no altera el método; cambia los exponentes. [N1, pp. 5–6]

### 5.2. Caso B: multiplicaciones sucesivas

Sea f una parte fraccionaria, 0≤f<1. En la base destino b, el primer dígito después de la coma es la parte entera de b·f. Esto ocurre porque multiplicar por b desplaza cada peso una posición hacia la izquierda. Luego se resta ese dígito y se repite con el residuo fraccionario.

$$d_j=\lfloor b f_{j-1}\rfloor,\qquad f_j=b f_{j-1}-d_j.$$

La función piso ⌊x⌋ devuelve el mayor entero que no supera x. El residuo fⱼ queda siempre entre 0 y 1 (sin incluir 1), listo para generar el siguiente dígito. [N1, p. 6; P20]

**Ejemplo de la nota: 653,61₁₀ a base 2.**

| Residuo inicial | Producto por 2 | Dígito | Nuevo residuo |
|---:|---:|---:|---:|
| 0,61 | 1,22 | 1 | 0,22 |
| 0,22 | 0,44 | 0 | 0,44 |
| 0,44 | 0,88 | 0 | 0,88 |
| 0,88 | 1,76 | 1 | 0,76 |
| 0,76 | 1,52 | 1 | 0,52 |

La parte entera es 1010001101₂. Por tanto, los primeros cinco dígitos fraccionarios dan 1010001101,10011₂. Es una aproximación por truncamiento, no una igualdad exacta sin puntos suspensivos. Los dígitos se leen en el orden en que aparecen, de arriba hacia abajo. [N1, p. 6]

**Ejemplo docente (Práctico 0, ejercicio 4a):** 11,25₁₀. Las divisiones producen 1011₂; las multiplicaciones 0,25·2=0,50 y 0,50·2=1,00 producen 01, con residuo cero. Resultado exacto 1011,01₂. En hexadecimal 11=B y 0,25·16=4,00, luego B,4₁₆. [P20; P26]

```text
f → multiplicar por b → separar parte entera d (guardar)
                        ↓
                 nuevo residuo f'
                        ↓
      ¿f'=0? → sí: terminar; no: comprobar repetición o precisión
                        ↓
                   repetir si corresponde
```
Figura 3. Multiplicaciones sucesivas. Reconstrucción propia basada en N1 y P20.

## 6. Exactitud, periodicidad y error

Una fracción racional p/q reducida a términos coprimos tiene expansión finita en base b si y solo si q divide alguna potencia b^k. En efecto, una expansión de k dígitos tiene la forma m/b^k; recíprocamente, si q divide b^k, p/q puede escribirse de esa forma. En términos de factores primos, todos los factores de q deben aparecer en b. [Derivación propia a partir de N1; P20; T0]

Si el denominador no cumple esa condición, la expansión racional es periódica eventualmente: al efectuar multiplicaciones exactas, solo hay q residuos posibles (0, 1/q, …, (q−1)/q). Si no aparece cero, se repetirá un residuo y a partir de él se repetirá la misma secuencia de dígitos. Esto no afirma que cualquier número irracional sea periódico.

| Criterio de parada | Resultado |
|---|---|
| Residuo fraccionario cero | Exacto y finito |
| Residuo repetido, indicando el período completo | Exacto, periódico |
| Cantidad prescrita de dígitos, residuo no nulo | Aproximado por truncamiento |

El docente del práctico 2020 también distingue el límite de precisión solicitado y la posibilidad de usar una cantidad razonable de cifras si no hay criterio explícito. No existe un número universal de cifras obligatorio. [P20]

### Error de truncamiento

Si se conservan k dígitos fraccionarios de un número no negativo, su valor truncado T satisface

$$0\le N-T < b^{-k}.$$

Tras generar k dígitos, el residuo fₖ es precisamente (N−T)·b^k. Como fₖ<1, se obtiene la cota. Para negativos, la misma cota se aplica al error absoluto de truncar la magnitud. No confundir truncamiento con redondeo. [Derivación propia; T0, cambio de base 2e]

**Taller 0, ejercicio 2:** convertir 0,63₁₀ a binario. Los primeros ocho productos generan 10100001. Por tanto T=161/256=0,62890625; error real=0,00109375 y cota superior 1/256=0,00390625. Como 63/100 tiene el factor 5 en su denominador, no termina en binario. La expansión periódica exacta conserva la precisión matemática, aunque almacenar explícitamente un período muy largo puede ser poco práctico. [T0; solución propia]

La propiedad también explica el caso 0,333…₁₀=1/3=0,1₃, que termina en base 3 aunque no termine en decimal. La finitud depende de la base, no del valor por sí solo. [T0, cambio de base 3]

## 7. Bases que son potencias de otras bases

Si una base C=b^k, cada dígito de C equivale exactamente a k dígitos de b: puede representar cualquier valor entero desde 0 hasta b^k−1. Agrupar k posiciones contiguas en el polinomio produce un único coeficiente con peso (b^k)^j. La misma relación vale a ambos lados de la coma. [N1, §1.6; D22; P20; T0]

| Binario | Hexadecimal | Binario | Hexadecimal |
|---|---|---|---|
| 0000 | 0 | 1000 | 8 |
| 0001 | 1 | 1001 | 9 |
| 0010 | 2 | 1010 | A |
| 0011 | 3 | 1011 | B |
| 0100 | 4 | 1100 | C |
| 0101 | 5 | 1101 | D |
| 0110 | 6 | 1110 | E |
| 0111 | 7 | 1111 | F |

Para octal se usan grupos de tres bits (8=2³), para hexadecimal de cuatro (16=2⁴). En el sentido inverso, expandir cada dígito a su grupo completo. En la parte entera se completa con ceros por la izquierda; en la fraccionaria por la derecha. Nunca insertar ceros entre grupos completos. [N1; B1]

**Ejemplo de la nota, binario a octal:**

```text
  011 001 010 011 , 111 110 011
    3   1   2   3 ,   7   6   3
```

11001010011,111110011₂ = 3123,763₈. La nota imprime 3123,7630₈: el cero fraccionario final es redundante y no cambia el valor. [N1, p. 6]

**Ejemplo de la nota, hexadecimal:**

```text
1101 1011 1000 0110 , 1010 0011
   D    B    8    6 ,    A    3
```

El resultado es DB86,A3₁₆. Al expandir 6, por ejemplo, hay que escribir 0110 completo. [N1, p. 7]

La misma regla permite pasar de base 9 a base 3 agrupando/expandiendo de a dos, porque 9=3². Para pasar de hexadecimal a base 64, ambas son potencias de 2 y se puede usar el binario como intermediario sin efectuar divisiones. El examen de julio de 2022 utiliza exactamente esta idea. [E22; T0]

Importante: si una expansión es infinita en base 2, también será infinita en base 8, ya que una cantidad finita de dígitos octales produciría una cantidad finita de bits. El argumento es independiente de la existencia de un período. [P26, pregunta c; derivación propia]

## 8. Aritmética en diferentes bases

El valor de cada columna se obtiene multiplicando su dígito por una potencia de la base. Por ello las reglas de las cuatro operaciones de la escuela siguen siendo válidas: lo que cambia es el umbral para transportar, prestar o desplazar dígitos. El Taller 0 exige operar sin pasar por decimal. [O1; T0]

### 8.1. Suma y resta

En una columna de base b, si la suma de dígitos más el acarreo es s, escribir s módulo b (resto) y transportar ⌊s/b⌋ a la columna siguiente. En una resta, si el dígito superior no alcanza, pedir una unidad de la columna izquierda, que vale b unidades de la actual. Alinear por la coma, completando ceros si hace falta. Para magnitudes con resultado negativo, invertir operandos y anteponer signo. [Derivación propia; T0]

Tablas del Taller 0, base 5 (cada celda expresa el resultado en base 5).

| + | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| 0 | 0 | 1 | 2 | 3 | 4 |
| 1 | 1 | 2 | 3 | 4 | 10 |
| 2 | 2 | 3 | 4 | 10 | 11 |
| 3 | 3 | 4 | 10 | 11 | 12 |
| 4 | 4 | 10 | 11 | 12 | 13 |

| × | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 1 | 2 | 3 | 4 |
| 2 | 0 | 2 | 4 | 11 | 13 |
| 3 | 0 | 3 | 11 | 14 | 22 |
| 4 | 0 | 4 | 13 | 22 | 31 |


**Taller 0, aritmética 2a: 143₅ + 124₅.** Unidades: 3+4=12₅, escribir 2 y llevar 1. Columna de cincos: 4+2+1=12₅, escribir 2 y llevar 1. Columna siguiente: 1+1+1=3. Resultado 322₅. Control por resta: 322₅−124₅=143₅. La resta inversa es una comprobación derivada del ejercicio, no una consigna oficial adicional. [T0]

En binario 1+1=10₂, y 1+1+1=11₂. En hexadecimal, F+1=10₁₆. Estos hechos son las reglas elementales de transporte, no operaciones de longitud fija: un resultado puede necesitar una columna adicional.

### 8.2. Multiplicación

Multiplicar cada dígito de un operando por cada dígito del otro, usando la tabla de la base y sus acarreos. Cada desplazamiento de una columna hacia la izquierda multiplica por b. Finalmente sumar los productos parciales. Con fracciones, se pueden retirar temporalmente las comas y restaurarlas con la suma de las cantidades de posiciones fraccionarias originales. [T0; derivación propia]

**Taller 0, aritmética 2b: 343₅×124₅.**

```text
      343
    × 124
    -----
     3032    (343 × 4)
    12410    (343 × 2, desplazado 1)
   34300     (343 × 1, desplazado 2)
   -----
  110242
```

Control independiente: 343₅=98, 124₅=39; 98·39=3822=110242₅. En binario los productos parciales son el multiplicando o cero, desplazados. En hexadecimal se usa el mismo algoritmo con productos de dígitos hasta F. [T0; derivación propia]

### 8.3. División

En división larga, seleccionar el mayor dígito d de la base tal que d·divisor no exceda el dividendo parcial; restar y bajar el siguiente dígito. Para extender la fracción, bajar ceros después de la coma. En cada paso el resto es menor que el divisor. Comprobar con dividendo=divisor·cociente+resto, ajustando el peso del resto si se agregaron cifras fraccionarias. Nunca dividir por cero. [T0; derivación propia]

**Taller 0, aritmética 2c:** 243₅/124₅ hasta una cifra fraccionaria. El primer dígito es 1, porque 2·124₅=303₅ supera 243₅. El resto es 114₅. Bajar un cero: 1140₅. Los múltiplos 4·124₅=1111₅ y 5·124₅=1240₅ muestran que el siguiente dígito es 4. Resto 24₅ a escala de una posición fraccionaria. Resultado truncado 1,4₅. Control: 73/39≈1,87179₁₀ y 1,4₅=1,8₁₀. [T0]

### 8.4. Determinar la base de una igualdad

Las operaciones del Práctico 0, ejercicio 6, requieren identificar cuáles bases hacen verdadera una igualdad. Primero descartar bases cuyos dígitos sean inválidos. Luego operar en cada base o desarrollar los polinomios con una base desconocida. Por ejemplo, 41_b/3=13_b equivale a 4b+1=3(b+3), de donde b=8. No suponer que toda igualdad vale en una única base. [P26]

## 9. Selección del procedimiento

| Situación | Método recomendado | Control |
|---|---|---|
| Base cualquiera a decimal | Polinomio característico | Reconstruir con método inverso |
| Decimal a otra base, entero | Divisiones sucesivas | Leer restos en orden inverso y evaluar |
| Decimal a otra base, fracción | Multiplicaciones sucesivas | Evaluar y justificar exactitud |
| Bases b y b^k | Agrupar o expandir | Mantener grupos y coma |
| Bases no relacionadas | Polinomio y luego divisiones/multiplicaciones, usando decimal como intermediario si conviene | Comparar valores exactos |
| Consigna exige aritmética de una base | Operar directamente en esa base | Control inverso o cálculo independiente |

La prioridad es respetar el procedimiento solicitado en la letra, incluso si existe un atajo. [N1; T0; E24]

## 10. Práctica autónoma

Las consignas siguientes proceden del Práctico 0 de 2026 (P26), Taller 0 (T0) y evaluaciones identificadas. Se normaliza la notación de bases sin cambiar los valores. Primero intentá resolverlas sin consultar las soluciones de §11. Las preguntas y ejercicios se agrupan por fuente; los niveles de dificultad son estimaciones editoriales, no calificaciones oficiales.

### Práctico 0, preguntas teóricas (P26, p. 1)

- a) Para pasar de binario a decimal, justificar cuál de los dos métodos (aritmética destino u origen) usarías.
- b) Indicar qué procedimientos pueden no terminar y cómo decidir su finalización.
- c) Si un número decimal tiene infinitos dígitos en base 2, ¿también los tiene en base 8? Justificar.

### Práctico 0, ejercicios 1–8

**1. Conversión de enteros (básico, p. 1).** a) 64₁₀→2; b) 63₁₀→2; c) 56₁₀→16; d) 722₁₀→16; e) 90₁₀→2; f) 1011₂→16; g) 90₁₀→16; h) 65535₁₀→16; i) 101₁₆→2; j) CAFE₁₆→2; k) 10000₂→16.

**2. Convertir a decimal (básico, p. 1).** a) 101001₂; b) 29₁₆; c) 1000000₂; d) DB₁₆; e) 111110₂; f) BEFA₁₆.

**3. Convertir a decimal (intermedio, p. 1).** a) 1001,11₂; b) A7,A7₁₆; c) A7,B8₁₃.

**4. Convertir a binario y hexadecimal y determinar si la representación es exacta (intermedio, pp. 1–2).** a) 11,25; b) 16,16; c) 0,0001; d) −10,25.

**5. Conversiones (intermedio, p. 2).** a) 100110111011₂→16; b) B2CD₁₆→2; c) 38726₉→3; d) 1101101001011₂→8.

**6. Determinar las bases posibles entre 8, 10 y 16 (avanzado, p. 2).** a) 1234+5432=6666; b) 41/3=13; c) 33/3=11; d) 23+44+14+32=135; e) 737,4/2,4=335; f) 5=√31; g) (111)^3=1367631; h) (111)^4=151807041. En g–h se interpreta el exponente como entero decimal 3 o 4, lo cual no cambia su valor en las bases candidatas.

**7. Resolver en aritmética de base 3 (avanzado, p. 2):**

$$12_3x=2_3y+200,2_3,$$
$$2_3x-20_3=10_3y.$$

**8. Contenido complementario (p. 2).** La base 64 usa A–Z para valores 0–25, a–z para 26–51, 0–9 para 52–61, + para 62 y / para 63. a) z8B+Z a base 2; b) 0x5ACFD a base 64.

### Taller 0 — consignas de recuperación (T0)

Aritmética, 1 y 2: construir las tablas de suma y multiplicación en base 5 y resolver 143₅+124₅, 343₅×124₅ y 243₅/124₅ (una cifra fraccionaria).

Cambio de base (p. 2): 1) convertir 101011₂, 0,001₂ y 101011,001₂ a decimal por ambos métodos; 2) convertir 0,63₁₀ a binario, explicar el problema, proponer una solución exacta y valorar períodos de 1000 cifras, proponer una alternativa finita y calcular la cota y error real; 3) convertir 0,333…₁₀ a base 3 y comparar con el caso anterior; 4) justificar el método entre b y b^k, convertir 1233210₄ a base 16 y 8765432₉ a base 3.

### Preguntas de examen

**Julio 2022, pregunta 4 (E22, p. 1).** Las dos partes coinciden con el ejercicio 8 del Práctico 0; usar el alfabeto allí indicado. Resolver sin calculadora. La solución canónica se incluye una sola vez en §11.

**Julio 2024, pregunta 3 (E24, p. 1).** a) Explicar un algoritmo para convertir un entero de una base b a una base B utilizando aritmética de B. b) Convertir 152₆ a decimal con ese procedimiento. Sin calculadora.

**Diciembre 2023, pregunta 1a (E23, p. 1), componente aritmético.** Sumar las tiras 1010 1101 0110 1101 y 0110 1111 0000 1100 como enteros sin signo de 16 bits e indicar si el resultado es representable. Aquí se trabaja la suma y se anticipa el límite de ancho; la parte b (complemento a dos) pertenece al documento 03. Sin calculadora; justificar.

---

## 11. Soluciones desarrolladas

Salvo indicación contraria, son resoluciones propias de consignas auténticas. Las partes ya desarrolladas en la teoría se referencian sin duplicarlas. Las comprobaciones editoriales usan aritmética exacta, no sustituyen el desarrollo a mano.

### Práctico 0

**Preguntas teóricas.** a) Caso A, por comodidad de la aritmética decimal: evaluar los pesos de 2; el caso B es posible pero requiere dividir por diez expresado en binario. b) Multiplicaciones sucesivas de la fracción pueden no terminar; detenerse por residuo cero, repetición o precisión especificada (§6). Las divisiones enteras terminan porque cada cociente positivo disminuye. c) Sí: si terminara en octal, su expansión a grupos de tres bits sería finita, contradiciendo la hipótesis.

**Ejercicio 1.** En los casos decimales se muestran los restos de las divisiones, en orden de obtención; en los demás, agrupación de bits.

| Apartado | Procedimiento | Resultado |
|---|---|---|
| a | Restos: 0,0,0,0,0,0,1 | 1000000₂ |
| b | Restos: 1,1,1,1,1,1 | 111111₂ |
| c | 56=16·3+8 | 38₁₆ |
| d | 722=16·45+2; 45=16·2+13 | 2D2₁₆ |
| e | Restos: 0,1,0,1,1,0,1 | 1011010₂ |
| f | 1011 corresponde a B | B₁₆ |
| g | 90=16·5+10 | 5A₁₆ |
| h | Cuatro restos 15 | FFFF₁₆ |
| i | 0001 0000 0001 | 100000001₂ |
| j | 1100 1010 1111 1110 | 1100101011111110₂ |
| k | 0001 0000 | 10₁₆ |

**Ejercicio 2.** Evaluar los pesos: a) 32+8+1=41; b) 2·16+9=41; c) 2⁶=64; d) 13·16+11=219; e) 16+8+4+2=30; f) 11·4096+14·256+15·16+10=48890.

**Ejercicio 3.** a) 8+1+1/2+1/4=9,75. b) 10·16+7+10/16+7/256=167,65234375. c) 10·13+7+11/13+8/169=23304/169=137,893491124…; la fracción racional es una respuesta exacta y la expansión decimal indicada es aproximada.

**Ejercicio 4.** a) 1011,01₂=B,4₁₆ (solución docente reconstruida, §5.2). b) 16,16=16+4/25. En binario la parte entera es 10000; las multiplicaciones de 4/25 generan un período de 20 bits, en hexadecimal un período de 5 dígitos. El período se marca a continuación con paréntesis, no como dígitos adicionales.

- Fracción 4/25:
  - Base 2: 0,(00101000111101011100), período de 20 dígitos.
  - Base 16: 0,(28F5C), período de 5 dígitos.
- Fracción 1/10000:
  - Base 2: 0,0000000000000110…; preperíodo de 4 y período de 500 dígitos. La expresión racional original es exacta; estas 16 cifras son un truncamiento.
  - Base 16: 0,00068DB8BAC710CB…; preperíodo de 1 y período de 125 dígitos. La expresión racional original es exacta; estas 16 cifras son un truncamiento.

c) 0,0001=1/10000: resultados y longitudes en la tabla anterior; no tiene expansión finita en ninguna de las dos bases porque el denominador contiene 5. d) −10,25 = −1010,01₂ = −A,4₁₆, exacta. No confundir el signo matemático con una representación interna de signo.

**Ejercicio 5.** a) 1001 1011 1011→9BB₁₆. b) B2CD→1011 0010 1100 1101₂. c) 3→10, 8→22, 7→21, 2→02, 6→20: 1022210220₃. d) 001 101 101 001 011→15513₈.

**Ejercicio 6.** Cada fila expresa la comprobación en términos de la base b. Los conjuntos incluyen todas las bases válidas entre las candidatas.

| Parte | Razonamiento | Bases |
|---|---|---|
| a | En cada columna los dígitos suman 6, sin transporte | 8, 10, 16 |
| b | 4b+1=3(b+3), luego b=8 | 8 |
| c | 3b+3=3(b+1) | 8, 10, 16 |
| d | 2b+3+4b+4+b+4+3b+2= b²+3b+5; equivale a b²−7b−8=0 | 8 |
| e | Multiplicar 335 por 2,4 en cada base; solo en hexadecimal coincide con 737,4 | 16 |
| f | 5²=3b+1, luego b=8 | 8 |
| g | (b²+b+1)³ tiene coeficientes 1,3,6,7,6,3,1 sin acarreos en las tres bases | 8, 10, 16 |
| h | Base 8 inválida por el dígito 8; expansión en decimal coincide, en hexadecimal no | 10 |

Para e), una comprobación algebraica: (3b²+3b+5)(2+4/b)=6b²+18b+22+20/b. Igualando a 7b²+3b+7+4/b resulta b³−15b²−15b−16=0, satisfecha por b=16. Para h), la expansión antes de transportar tiene coeficientes 1,4,10,16,19,16,10,4,1; al transportar en base 10 da 151807041. En base 16 da un resultado diferente. [Derivaciones propias]

**Ejercicio 7.** Mantener toda la eliminación en base 3. Multiplicar la primera ecuación por 10₃ y la segunda por 2₃:

$$120_3x=20_3y+2002_3,$$
$$11_3x-110_3=20_3y.$$

Sustituir: (120₃−11₃)x=2002₃−110₃, por tanto 102₃x=1122₃. Como 102₃·11₃=1122₃, x=11₃. Luego 10₃y=2₃·11₃−20₃=2₃, y=0,2₃. Control: 12₃·11₃=202₃; 2₃·0,2₃+200,2₃=202₃. La segunda igualdad también se verifica: 2₃·11₃−20₃=2₃=10₃·0,2₃.

**Ejercicio 8 / examen julio 2022, pregunta 4.** Solución oficial E22, p. 6, con explicación propia:

- z=51→110011; 8=60→111100; B=1→000001; +=62→111110; Z=25→011001. Concatenar: 110011 111100 000001 111110 011001₂.
- 0x5ACFD→0101 1010 1100 1111 1101. Reagrupar desde la derecha de a seis: 01 011010 110011 111101. Los valores 1,26,51,61 corresponden a B,a,z,9; resultado Baz9 en base 64.

### Taller 0

**Aritmética 1–2.** Las tablas y procedimientos completos se encuentran en §8. Resultados 322₅, 110242₅ y 1,4₅ truncado, respectivamente.

**Cambio de base 1.** Evaluación: 101011₂=32+8+2+1=43; 0,001₂=1/8=0,125; juntos 43,125. Para usar aritmética origen, diez se escribe 1010₂. Dividir 101011₂ entre 1010₂: cociente 100₂, resto 11₂; el cociente 100₂ es menor que 1010₂, por lo que da la cifra 4 y el resto da 3. Para la fracción: 0,001₂·1010₂=1,010₂ (dígito 1); 0,010₂·1010₂=10,100₂ (dígito 2); 0,100₂·1010₂=101,000₂ (dígito 5). Residuo cero; 0,125₁₀. Unir ambas partes.

**Cambio de base 2.** Desarrollo y error en §6. Para conservar exactitud se puede indicar un período completo o utilizar una fracción racional. Almacenar un período de 1000 cifras puede ser impráctico, dependiendo de recursos y necesidad. Una alternativa es limitar la precisión; para ocho cifras el truncamiento y su error están calculados en §6.

**Cambio de base 3.** 0,333…=1/3. Multiplicar por 3 produce 1 con residuo cero: 0,1₃. Ambos casos muestran que la exactitud finita depende de la base y del denominador.

**Cambio de base 4.** a) Demostración en §7. b) 1233210₄, agrupar de a dos desde la derecha: 01 23 32 10; valores 1,11,14,4: 1BE4₁₆. c) 8765432₉→22 21 20 12 11 10 02→22212012111002₃.

### Exámenes

**Julio 2024, pregunta 3.** Solución oficial E24, p. 4, desarrollada en §4.1: expresar el polinomio en la base destino y evaluarlo. 152₆=68₁₀.

**Diciembre 2023, pregunta 1a.** Solución oficial E23, p. 1. Alineando los bits:

```text
   1010 1101 0110 1101
 + 0110 1111 0000 1100
 ---------------------
 1 0001 1100 0111 1001
```

Se requiere un bit adicional: la suma no es representable en 16 bits sin signo. El máximo con 16 bits es 2¹⁶−1 (todos los bits iguales a 1). Control hexadecimal: AD6D+6F0C=11C79. La interpretación en complemento a dos se estudia en 03. [E23]

## 12. Síntesis y glosario

Antes del examen, recuperá sin mirar la explicación de las tres preguntas teóricas del Práctico 0 y resolvé nuevamente el ejercicio 7 y las preguntas de julio 2022 y julio 2024. Si falla un procedimiento, reconstruí por qué produce cada dígito antes de memorizar la respuesta.

| Concepto | Significado |
|---|---|
| Base b | Cantidad de símbolos de dígito; b es entero ≥2 |
| Bit | Dígito binario, del inglés binary digit |
| Polinomio característico | Suma de dígitos multiplicados por sus pesos posicionales |
| Acarreo (carry) | Valor transportado a una posición más significativa en una suma |
| Préstamo | Unidad tomada de la columna izquierda; vale b unidades en la actual |
| Residuo fraccionario | Parte fraccionaria que queda tras extraer el dígito en una multiplicación |
| Período | Bloque de dígitos que se repite indefinidamente |
| Truncamiento | Descartar cifras a partir de una posición determinada |

**Errores críticos:** usar dígitos fuera de la base; invertir restos fraccionarios (solo se invierten los enteros); olvidar restar la parte entera del producto; detenerse cuando el producto es entero sin comprobar el residuo; agrupar atravesando la coma; eliminar ceros interiores; declarar exacta una expansión truncada; calcular en decimal cuando la consigna exige otra aritmética; confundir longitud matemática con ancho de representación.

## 13. Fuentes y trazabilidad

Los identificadores remiten a las siguientes fuentes. Las paráfrasis docentes se basan en transcripciones del repositorio y no se presentan como citas de audio. Las derivaciones y tablas reconstruidas se identifican en el texto. Las referencias bibliográficas complementarias no sustituyen la nota oficial.

| ID | Fuente y localización | Modo de consulta / alcance |
|---|---|---|
| O1 | Facultad de Ingeniería, Objetivos de aprendizaje Arquitectura de Computadoras 2026, p. 1; `Material_Curso/General/ObjetivosdeaprendizajeArquitectura2026.md` (transcripción del PDF) | Directa textual de la transcripción; tres objetivos Uso/Aplicar |
| N1 | Departamento de Arquitectura, Instituto de Computación, Notas de Teórico: Sistemas de Numeración, v4.6, 2026, pp. 2–7, §§1.1–1.6. `Notas_01_Sistemas_de_Numeracion_2026_v4.6.pdf` | Directa textual; nota principal |
| D14 | OpenFING, Teórico 2014, clase 02, `2014_clase_02_sistemas_numeracion_codigos_errores.md`, 00:05:20–00:30:24; 00:35:28 (distinción de códigos) | Transcripción; robustez física, valor, ceros y agrupación |
| D22 | OpenFING, Teórico 2022, clase 02, `2022_clase_02_sistemas_numeracion_y_codificacion.md`, 00:00:01–00:35:22 | Transcripción; relevancia, pesos, potencias, división y hexadecimal |
| P20 | OpenFING, Práctico 2020, Práctico 0 ejercicio 4, `2020_practico_00_ej04.md`, 00:00:01–00:45:17 (en particular 00:05:01–00:15:03 y 00:30:11–00:45:17) | Transcripción; conversiones, parada y periodicidad |
| P26 | Práctico 0 – Sistemas de Numeración, curso 2026, pp. 1–2, `Practico0-2026.pdf` | Directa textual, [archivo](https://drive.google.com/file/d/1swukSFnUmt6FUee7_hTR9WUAQ2_rSn-F/view) |
| T0 | Taller 0 – Sistemas de Numeración, pp. 1–2, `Taller0.pdf` (año no indicado en el texto consultado) | Directa textual, [archivo](https://drive.google.com/file/d/11HRwcEdnagROMKZAudeAY-L_FTb15FdR/view) |
| E22 | Examen 22/07/2022, pregunta 4, letra p. 1 y solución p. 6, `solExAC202207.pdf` | Directa textual, [archivo](https://drive.google.com/file/d/1gDl-gGmPTyEYZftVPkUaar4bhVBjStbe/view) |
| E23 | Examen 19/12/2023, pregunta 1a, letra y respuesta p. 1, `solExAC202312-2.pdf` | Directa textual, [archivo](https://drive.google.com/file/d/1UyB4YDbQL2kfGpEY7FZtyKVjKKVlwSGK/view) |
| E24 | Examen 27/07/2024, pregunta 3, letra p. 1 y solución p. 4, `solExAC202407.pdf` | Directa textual, [archivo](https://drive.google.com/file/d/1Pum0xgWq9iULkPOMY8S1Oiwn_nSnQRED/view) |
| M1 | M. Morris Mano, Computer System Architecture, 3.ª ed., adaptación 2007, §1-1, pp. impresas 1–2; §3-1, pp. 68–71 | Bibliografía: fundamentos binarios y sistemas de numeración |
| S1 | W. Stallings, Computer Organization and Architecture, 8.ª ed., 2010, capítulo 19, §§19.1–19.4 | Bibliografía: numeración, conversión y hexadecimal; errata de tabla 19.1 en Errata-COA8e (septiembre 2011), p. 19-7 |
| B1 | R. E. Bryant y D. R. O'Hallaron, Computer Systems: A Programmer’s Perspective, 3.ª edición global, 2016, §2.1.1, pp. impresas 72–75 | Bibliografía: notación hexadecimal |

Repositorio: [ArquiCompTeorico](https://github.com/ivan1arriola/ArquiCompTeorico). El material histórico `Material_Estudio_Personalizado/01_Sistemas_de_Numeracion.md` y las auditorías de `Proyecto/Verificaciones/01_Sistemas_de_Numeracion/` son antecedentes editoriales, no fuentes primarias.

### Registro de discrepancias y pendientes editoriales

- N1 p. 2: se adopta la condición matemática 0≤aᵢ<b, con independencia de problemas de extracción/renderización del símbolo en la nota.
- N1 pp. 4–5: se explicitan las dos variantes equivalentes de parada de divisiones.
- N1 p. 6: el cero final de 3123,7630₈ no modifica el valor.
- Stallings, tabla 19.1: la fe de erratas confirma 31=00011111₂ y 255=11111111₂.
- La práctica auténtica seleccionada cubre conversiones y operaciones variadas, pero no contiene una batería completa de las cuatro operaciones en binario y hexadecimal. No se fabricaron consignas para llenar ese vacío; la explicación general y el control inverso sí se incluyen.
- Pendiente: cotejo visual completo de las consignas extraídas (especialmente exponentes de P26 ejercicio 6), auditoría formal de los aportes bibliográficos y docentes por página/marca temporal, búsqueda adicional de evaluaciones recientes aplicables, verificación reproducible de todo el documento y generación/revisión del PDF. Este borrador no acredita todavía las diez puertas de aceptación V5.
