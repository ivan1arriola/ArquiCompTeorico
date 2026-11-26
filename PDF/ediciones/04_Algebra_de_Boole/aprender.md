---
modulo: "04"
titulo: "Álgebra de Boole"
edicion: "Aprender"
bajada: "Las reglas del álgebra que usan los circuitos digitales: axiomas, propiedades, funciones y tablas de verdad, formas canónicas, operadores lógicamente completos y simplificación con mapas de Karnaugh."
barras: "si"
---

# Capítulo 0 · Antes de empezar

## Para qué sirve este tema

Una computadora digital está hecha de circuitos que solo manejan dos valores. El álgebra de Boole es la herramienta que permite escribir, calcular y simplificar lo que hacen esos circuitos. Las Notas la presentan como una herramienta fundamental: sus propiedades son la base del diseño y la construcción de las computadoras que trabajan con objetos de valores discretos, en particular las binarias.[^1]

El docente la ubica en el recorrido del curso. Después de los sistemas de numeración y de la representación de datos, esta es la herramienta que da el marco teórico del hardware:

> **El docente:** "Y hoy vamos a ver una herramienta muy importante porque da un marco teórico para el análisis de lo que son, si se quiere, el hardware, los circuitos que hacen funcionar las computadoras." — Clase 05 (2022)[^2]

Las Notas avisan además qué no vas a encontrar: no se ven los detalles formales de la construcción algebraica, ni todas las propiedades, ni todos los métodos de síntesis que otros cursos incluyen en este tema.[^3] El docente lo dice con otras palabras: lo que importa es la aplicación práctica, y las demostraciones de las propiedades se saltean.[^4] Por eso este módulo se organiza así:

| Qué | Para qué sirve |
|---|---|
| Axiomas y propiedades (capítulos 1 a 4) | Son las reglas de juego. Con ellas se transforma una expresión en otra equivalente. |
| Funciones, tablas y formas canónicas (capítulos 5 y 6) | Permiten pasar de lo que querés que haga un circuito a una expresión que lo describe. |
| Operadores completos (capítulo 7) | Dicen con qué compuertas alcanza para construir cualquier circuito. |
| Simplificación (capítulos 8 y 9) | Achican la expresión para gastar menos hardware. Karnaugh es el método que más se toma. |

Lo que acá se escribe como expresión se construye con compuertas en el módulo 05, Circuitos combinatorios. El Práctico 3 y el Taller 3 mezclan los dos temas: del Práctico 3, los ejercicios 8, 9 y 11 a 13 son de circuitos combinatorios, y la Parte B del Taller 3 también.[^5]

## Qué tenés que lograr

Los objetivos oficiales agrupan el álgebra de Boole con los circuitos combinatorios, todo en nivel [Familiaridad]. Cuatro de los objetivos del bloque son de este módulo. Los demás (programas en C bit a bit, decodificador, multiplexor, ROM) son del módulo 05. Dicho en llano, al terminar tenés que poder:[^6]

| N.º | Objetivo | Verbo | Capítulos |
|---|---|---|---|
| 1 | Indicar las conectivas elementales (not, and, or, xor, nand, nor, xnor) y sus tablas de verdad | [Recordar] | 2, 5 |
| 2 | Calcular la expresión booleana de un circuito combinatorio en función de sus entradas (acá, con compuertas) | [Aplicar] | 4, 7 |
| 3 | Describir el método de Karnaugh y fundamentar por qué logra hallar un mínimo en dos niveles | [Comprender] | 9 |
| 4 | Aplicar el método de Karnaugh para minimizar funciones booleanas en dos niveles | [Aplicar] | 9 |

Los capítulos 1, 3, 6 y 8 no tienen un objetivo propio: son el fundamento que hace falta para los cuatro. En especial, el objetivo 3 (fundamentar por qué Karnaugh funciona) se apoya en la propiedad 3 del capítulo 8.

Los objetivos [Aplicar] se practican. Los capítulos con cuentas terminan con recuadros Probá vos tomados del Práctico 3, y sus soluciones están en Practicar.

## Qué se pregunta en los exámenes

El tema aparece en parciales y exámenes de muchos años, y lo más repetido es Karnaugh. Esta es la lista de ítems de este módulo; en Practicar están con su letra y su solución.[^7]

| Examen o parcial | Qué pide |
|---|---|
| Examen febrero 2026, pregunta 1 | Tabla de verdad y Karnaugh de 5 variables. |
| Examen julio 2026, pregunta 1 | Karnaugh de 5 variables: detector de números primos. |
| Examen julio 2025, pregunta 3 | AND, OR y NOT solo con NAND. |
| Examen febrero 2025, pregunta 4 | Karnaugh de `Σ(0,1,2,7,8,9,10,13,14,15)`. |
| Parcial 2024, pregunta 2 | Suma de productos canónicos, y mínimos en suma de productos y en producto de sumas. |
| Examen febrero 2024, pregunta 2 | Mínimo en dos niveles de un circuito. |
| Examen julio 2023, pregunta 4 | Función de 4 variables con 8 canónicos que no se puede minimizar. |
| Examen diciembre 2022, pregunta 4 | Por qué NAND es lógicamente completo. |
| Examen julio 2020, pregunta 3 | Minimizar con Karnaugh. |
| Examen julio 2019, pregunta 2 | Para qué sirve Karnaugh, y minimizar. |
| Examen julio 2018, pregunta 1 | Karnaugh de una Σ y de una Π. |
| Examen febrero 2017, pregunta 1 | Función mayoría de 3 variables. |
| Examen julio 2017, pregunta 1 | Una expresión y un circuito son la misma función. |
| Examen julio 2016, pregunta 3 | Karnaugh de `Σ(0,2,4,7)`. |
| Examen julio 2013, pregunta 2 | Para qué sirve Karnaugh, y tabla de verdad de un circuito. |
| Examen diciembre 2011, pregunta 1 | NAND es lógicamente completo. |
| Parcial 2015, pregunta 1 | El mínimo de Karnaugh no es único. |
| Parcial 2011, pregunta 2 | Describir Karnaugh y minimizar la mayoría de 3 variables. |

Las instrucciones de los exámenes dicen que no se puede usar material ni calculadora, así que las cuentas se hacen a mano.[^8] Fuera de este módulo quedan los ítems con multiplexores, decodificadores, ROM o flip-flops, aunque usen Karnaugh.

## Qué tenés que saber de antes

| Lo que ya sabés | Para qué lo vas a usar |
|---|---|
| Contar en binario y pasar entre binario y decimal (módulo 01) | Las filas de una tabla de verdad se numeran como números binarios, y la notación Σ y Π usa esos números. |
| Pensar una expresión con paréntesis y con prioridades, como en el álgebra común | Las expresiones booleanas se escriben y se transforman igual, con una prioridad entre `+` y `·`. |
| Qué es "y", "o" y "no" en una frase | Son los nombres de las operaciones del álgebra (capítulo 4). |

No hace falta saber nada de circuitos eléctricos: el modelo de llaves se explica desde cero en el capítulo 4.

## El mapa del módulo

> **Figura:** mapa conceptual del módulo

```mermaid
flowchart TD
    A["Axiomas de Huntington<br/>(cap. 1)"] --> B["Modelo binario:<br/>reglas de + y · (cap. 2)"]
    B --> C["Propiedades y demostraciones<br/>(cap. 3)"]
    B --> D["Modelos lógico y circuital<br/>(cap. 4)"]
    C --> E["Funciones y tablas de verdad<br/>(cap. 5)"]
    E --> F["Formas canónicas:<br/>Σ y Π (cap. 6)"]
    F --> G["Operadores completos:<br/>NAND (cap. 7)"]
    F --> H["Simplificar con álgebra<br/>(cap. 8)"]
    H --> I["Mapas de Karnaugh<br/>(cap. 9)"]
    D -.-> G
```

[^1]: `NOTAS04` pág. 2, sec. 4.1 (`Material_Curso/Temario/04_Algebra_de_Bool/Notas_04_Algebra_de_Boole_2026_v4.4.pdf`): "Las propiedades que se verifican en ella sirven de base al diseño y la construcción de las computadoras".
[^2]: Clase 05 (2022) p001 (`00:00:02 – 00:05:08`), `Material_Curso/OpenFING/Teorico_2022/2022_clase_05_algebra_de_boole.md`.
[^3]: `NOTAS04` pág. 2, sec. 4.1: "no se verán aquí detalles formales de la construcción algebraica, ni todas las propiedades que se verifican".
[^4]: Clase 05 (2022) p001 (`00:00:02 – 00:05:08`): "A nosotros aquí no nos va a interesar demasiado los aspectos teóricos, todo lo que es la demostración de las distintas propiedades."
[^5]: `Practico03.pdf` (Curso 2025), págs. 2 y 3, ejercicios 8, 9 y 11 a 13, y `taller03.pdf` (Curso 2026), Parte B, ambos en `Material_Curso/Temario/05_Circuitos_Combinatorios/`. División entre módulos 04 y 05 según `Proyecto/Verificaciones/04_Algebra_de_Boole/plan_edicion_04.md` §1.
[^6]: `ObjetivosdeaprendizajeArquitectura2026.pdf` pág. 2 (`Material_Curso/General/`), bloque "Álgebra de Boole y Circuitos Combinatorios [Familiaridad]". La columna de capítulos es de esta edición. El objetivo 2 se practica acá solo con compuertas; los bloques multiplexor y decodificador son del módulo 05 (`plan_edicion_04.md` §2).
[^7]: Letras y soluciones en `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/` y `.../Letras y soluciones - Parciales Anteriores-20261125/`. Lista de ítems de `plan_edicion_04.md` §8, con las letras de los ítems comprobadas contra los PDF. Corrección respecto del plan: el Karnaugh de `Σ(0,1,2,7,8,9,10,13,14,15)` está en la pregunta 4 de `2025/solExAC202502.pdf`, no en la 1. Archivos y páginas exactos en Practicar.
[^8]: Por ejemplo `solExAC202507.pdf` (`.../Exámenes Anteriores-20261125/2025/`), pág. 1: "No puede utilizar material ni calculadora".
# Capítulo 1 · Por qué un álgebra: los axiomas de Huntington

## Reglas de partida

Una álgebra es un conjunto de objetos con reglas para combinarlos, más un conjunto de afirmaciones que se aceptan sin demostrar, los axiomas. Todo lo demás, las propiedades, se deduce de ellos. Las Notas dicen que el álgebra de Boole parte de un cuerpo axiomático que puede tomar distintas formas, según cuántos axiomas se elijan y cuáles. Acá se toma uno: el que propuso Huntington en 1904, que tiene la ventaja de ser consistente e independiente.[^9]

> **Idea clave:** no hace falta memorizar un montón de reglas sueltas. De siete axiomas se deducen las propiedades. Los axiomas son los que justifican cada línea de una demostración, así que conviene tenerlos a mano.

El docente avisa que el cuerpo axiomático no es único: se podrían reemplazar propiedades por axiomas y se obtendría otro cuerpo igualmente válido. El de Huntington es de los más comunes.[^10]

## Los siete axiomas

Es la lista de las Notas, en el mismo orden y con la numeración que se cita en las demostraciones (por ejemplo "(3b)" quiere decir el axioma 3, parte b).

> **Figura:** los siete axiomas de Huntington

| N.º | Nombre | Enunciado |
|---|---|---|
| 1 | Equivalencia | Existe un conjunto `G` de objetos, sujetos a una relación de equivalencia `=` que satisface el principio de sustitución: si `a = b`, `b` puede sustituir a `a` en cualquier expresión sin alterar su validez. |
| 2 | Cierre | (a) `a + b` está en `G` siempre que `a` y `b` lo estén. (b) `a · b` está en `G` siempre que `a` y `b` lo estén. |
| 3 | Neutros | (a) Existe un elemento `0` en `G` tal que para todo `a`: `a + 0 = a`. (b) Existe un elemento `1` en `G` tal que para todo `a`: `a · 1 = a`. |
| 4 | Conmutativos | Para todo par `a`, `b`: (a) `a + b = b + a`. (b) `a · b = b · a`. |
| 5 | Distributivos | Para toda terna `a`, `b`, `c`: (a) `a + (b · c) = (a + b) · (a + c)`. (b) `a · (b + c) = a·b + a·c`. |
| 6 | Complemento | Para cada `a` de `G` existe un `a'` tal que `a · a' = 0` y `a + a' = 1`. |
| 7 | Dos elementos | Existen por lo menos dos elementos `x`, `y` en `G` tales que `x ≠ y`. |

Las partes (a) y (b) de los axiomas 2 a 5 aparecen de a pares. En el axioma 6 las dos igualdades son un par. El docente da el sentido de cada uno en voz alta: el 2 dice que existen las dos reglas de combinación, sin decir todavía cuáles son; el 3 postula un neutro para cada una, y por convención se anotan `0` y `1`; el 7 asegura que hay al menos dos elementos distintos.[^11]

En la tabla `+` y `·` son todavía nombres sin significado: dos reglas de combinación cualesquiera que cumplan los axiomas. Cuáles son de verdad se decide en el capítulo 2.

> **Control:** ¿qué axioma garantiza que `a + b` siempre es un elemento de `G` y no algo de afuera? El axioma 2.

## Qué tiene de distinto del álgebra común

Hay mucho que te va a resultar familiar: los neutros, la conmutatividad y la distributiva del producto sobre la suma (5b). Las Notas señalan dos cosas que no lo son: la primera distributiva, la que reparte la suma sobre el producto, y la existencia del complemento. Estas dos diferencian en forma fundamental esta álgebra de la común.[^12]

> **Figura:** qué es familiar y qué no

| Axioma | Enunciado | En el álgebra común |
|---|---|---|
| 5b | `a · (b + c) = a·b + a·c` | Es la distributiva de siempre. |
| 5a | `a + (b · c) = (a + b) · (a + c)` | No se parece a nada conocido: la suma se reparte sobre el producto. |
| 6 | `a · a' = 0` y `a + a' = 1` | El complemento `a'` no existe en el álgebra común. |

El docente lo resume así:

> **El docente:** "Bueno, esa es una de las diferencias fuertes que tiene el álgebra de Boole respecto al álgebra común." — Clase 05 (2022)[^13]

> **Ojo:** el axioma 5a es el que más se resiste a la intuición, y es el que se usa para deducir que `1 + 1 = 1` (capítulo 2). Cuando una cuenta te dé algo que no esperabas, fijate si no estás aplicando una regla del álgebra común que acá no vale.

> **Control:** de los dos axiomas distributivos, ¿cuál es el que no vale en el álgebra común? El 5a.

## Una regularidad: los pares duales

Los axiomas se presentan de a pares, y cada integrante del par sale del otro cambiando `0` por `1` junto con `+` por `·`, y viceversa.[^14] Es la semilla de la dualidad, que se aprovecha en el capítulo 3: lo que se demuestra para una mitad del par vale para la otra.

| Par | Parte (a) | Parte (b) |
|---|---|---|
| Neutros (3) | `a + 0 = a` | `a · 1 = a` |
| Conmutativos (4) | `a + b = b + a` | `a · b = b · a` |
| Distributivos (5) | `a + (b·c) = (a + b)·(a + c)` | `a · (b + c) = a·b + a·c` |
| Complemento (6) | `a + a' = 1` | `a · a' = 0` |

[^9]: `NOTAS04` pág. 2, sec. 4.1: "el propuesto por Huntington en 1904 que tiene la ventaja de ser consistente e independiente".
[^10]: Clase 05 (2022) p001 (`00:00:02 – 00:05:08`): "Se podrían reemplazar algunas propiedades por axiomas y tener otro cuerpo axiomático también válido."
[^11]: `NOTAS04` págs. 2 y 3, sec. 4.2, axiomas 1 a 7 (el 6 y el 7 están en la pág. 3). Comentario del docente en Clase 05 (2022) p001 y p002 (`00:00:02 – 00:10:09`).
[^12]: `NOTAS04` pág. 3, sec. 4.2: "la primera de las reglas distributivas (sobre la suma) y la existencia del complemento diferencian en forma fundamental esta álgebra de la común".
[^13]: Clase 05 (2022) p003 (`00:10:09 – 00:15:09`), `2022_clase_05_algebra_de_boole.md`.
[^14]: `NOTAS04` pág. 4, sec. 4.4, Dualidad: los postulados "se presentan de a pares" y uno "se obtiene de otro cambiando '0' por '1' junto con '+' por '·'".
# Capítulo 2 · El modelo binario

## De los axiomas a un ejemplo concreto

Los axiomas del capítulo 1 hablan de un conjunto `G` y de dos reglas `+` y `·` sin decir qué son. Un modelo es una construcción concreta que cumple los siete axiomas, y por eso es un álgebra de Boole. El modelo más simple, según las Notas, tiene un conjunto `G` de dos elementos, `0` y `1`. Esos dos elementos tienen que coincidir con los neutros del axioma 3. Las reglas de combinación hay que definirlas de manera que se cumplan todos los axiomas.[^15]

> **Idea clave:** el modelo binario no se inventa: las reglas de `+` y `·` entre `0` y `1` quedan obligadas por los axiomas. Hay una sola manera de definirlas, y es la que usa la computadora.

El docente lo cuenta igual: algunas filas salen directo del neutro, y la última de cada regla no sale por ahí y hay que usar la distributiva.[^16]

## Paso a paso: cómo salen las reglas

> **Paso a paso:** deducir las tablas de `+` y `·` con los axiomas
>
> 1. Por el axioma 3 (neutros) salen cuatro valores: `0 + 0 = 0`, `1 + 0 = 1`, `0 · 1 = 0` y `1 · 1 = 1`.
> 2. Por el axioma 4 (conmutativos) salen otros dos: `0 + 1 = 1` (porque `1 + 0 = 1`) y `1 · 0 = 0` (porque `0 · 1 = 0`).
> 3. Quedan sin decidir `1 + 1` y `0 · 0`. Se resuelven con el axioma 5, eligiendo `a`, `b` y `c` de modo que aparezca la incógnita.
> 4. Las dos reglas completas son las de la tabla de abajo.

Las Notas hacen los dos casos de este modo.[^17] Primero `1 + 1`, con el axioma 5a y `a = 1`, `b = 1`, `c = 0`:

| Paso | Expresión | Por |
|---|---|---|
| 1 | `1 + (1·0) = (1 + 1)·(1 + 0)` | axioma 5a con `a = 1`, `b = 1`, `c = 0` |
| 2 | `1 + 0 = (1 + 1)·1` | `1·0 = 0` y `1 + 0 = 1` (paso previo) |
| 3 | `1 = 1 + 1` | axioma 3: a la izquierda `1 + 0 = 1`; a la derecha `(1 + 1)·1 = 1 + 1` |

Ahora `0 · 0`, con el axioma 5b y `a = 0`, `b = 0`, `c = 1`:

| Paso | Expresión | Por |
|---|---|---|
| 1 | `0·(0 + 1) = 0·0 + 0·1` | axioma 5b con `a = 0`, `b = 0`, `c = 1` |
| 2 | `0·1 = 0·0 + 0` | `0 + 1 = 1` a la izquierda y `0·1 = 0` a la derecha (paso previo) |
| 3 | `0 = 0·0` | axioma 3: a la derecha `0·0 + 0 = 0·0`; a la izquierda `0·1 = 0` |

En las Notas el paso 3 de cada tabla dice solamente "por axioma 3"; en las tablas de arriba se abre en qué lado se usa cada neutro. El docente hace la cuenta del `1 + 1` en clase y concluye lo siguiente, donde "cruz" es la forma en que dice el `+`:

> **El docente:** "para que se satisfaga el axioma de la distributiva, la regla indica que, mejor dicho, la regla debe cumplir que 1 cruz 1 es 1." — Clase 05 (2022)[^18]

## Las reglas completas

Con esos dos resultados, las Notas dan las reglas completas, que también presentan como tablas.[^19]

> **Figura:** reglas de `+` (OR) y `·` (AND) en el modelo binario

| `a` | `b` | `a + b` | `a · b` |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 1 |

El complemento también es obligado: `0' = 1` y `1' = 0`. Se comprueba con el axioma 6 usando las tablas: `0 · 1 = 0` y `0 + 1 = 1`, `1 · 0 = 0` y `1 + 0 = 1`. Las Notas dicen que con esto los axiomas 1, 2, 3, 4, 5 y 7 se satisfacen por definición y que es fácil verificar que el complemento del axioma 6 también es cierto. Esta es "la versión binaria del álgebra de Boole" con la que se trabaja en todo el curso.[^20]

> **Ojo:** `1 + 1 = 1`. No es la suma aritmética, que daría `0` y se llevaría `1`. El docente lo subraya: acá la regla del `+` "se aleja de la suma", por el axioma distributivo raro del capítulo 1.[^21] La suma aritmética binaria módulo 2 es otra función, el XOR, que se ve en el capítulo 5.

> **Control:** ¿cuánto vale `1 + 1`? ¿Y `1 · 1`? Tiene que dar `1` las dos veces.

## Cómo se escribe y en qué orden se calcula

En las Notas, `a·b` se escribe `ab`, y el producto tiene mayor precedencia que la suma.[^22]

> **Figura:** lectura de expresiones con la precedencia

| Se escribe | Se lee |
|---|---|
| `a·b + a·c` | `(a·b) + (a·c)` |
| `a'b + bc'` | `(a'·b) + (b·c')` |
| `ac + ab' + a'b'c` | `(a·c) + (a·b') + (a'·b'·c)` |

Las tres expresiones son de las Notas (axioma 5b, resultado del ejemplo `f1` y función de la pág. 8). Si querés que la suma se calcule primero, hay que poner los paréntesis, como en `a·(b + c)`.

[^15]: `NOTAS04` pág. 3, sec. 4.3: "El ejemplo más simple del álgebra de Boole se compone de un conjunto G de dos elementos: '0' y '1'".
[^16]: Clase 05 (2022) p004 (`00:15:15 – 00:20:15`), `Material_Curso/OpenFING/Teorico_2022/2022_clase_05_algebra_de_boole.md`: "La última no sale por ahí."
[^17]: `NOTAS04` pág. 3, sec. 4.3: pasos "(5a con a=1, b=1, c=0)" y "(5b con a=0, b=0, c=1)". Resultado comprobado en `VERIF04` (`Proyecto/Verificaciones/04_Algebra_de_Boole/verif_04_salida.txt`): "5a: a+(b c) = (a+b)(a+c)" y "5b: a(b+c) = ab+ac" en el modelo binario.
[^18]: Clase 05 (2022) p004 (`00:15:15 – 00:20:15`).
[^19]: `NOTAS04` pág. 3 (reglas completas, sec. 4.3) y pág. 5 (tablas de `a+b` y `a·b`).
[^20]: `NOTAS04` pág. 5: "los axiomas 1, 2, 3, 4, 5 y 7 se satisfacen por definición y es fácil verificar que el G (complemento, axioma 6) también es cierto". El complemento de `0` y de `1`: Clase 05 (2022) p005 (`00:20:18 – 00:25:19`). Propiedades comprobadas en `VERIF04`: "6: a a' = 0", "6: a+a' = 1".
[^21]: Clase 05 (2022) p005 (`00:20:18 – 00:25:19`): "Y ahí claramente la regla cruz se aleja de la suma." XOR como suma módulo 2: `NOTAS04` pág. 8, sec. 4.8.2.
[^22]: `NOTAS04` pág. 5: "En general notaremos a·b como ab, además la operación '·' tendrá mayor precedencia que la operación '+'". Expresiones de las figuras: axioma 5b (pág. 2), `f1` (pág. 11) y la función de la pág. 8, comprobadas en `VERIF04`: "5b: a(b+c) = ab+ac", "f1: a'bc+a'bc'+abc' = a'b+bc'" y "expresión pág. 8 (barras leídas de la imagen)".
# Capítulo 3 · Propiedades y cómo demostrarlas

## De los axiomas a las propiedades

Una propiedad es una igualdad que se deduce de los axiomas, y también de otras propiedades ya demostradas. Las Notas listan las que se van a usar a lo largo del curso. Algunas las demuestran, otras solo las enuncian, y esa diferencia importa a la hora de estudiar.[^23]

> **Idea clave:** una demostración es una cadena de igualdades. Cada paso se justifica con un axioma o con una propiedad que ya está demostrada. Si en algún paso no podés decir "por cuál", el paso no vale.

> **Figura:** las propiedades del álgebra de Boole según las Notas

| Propiedad | Enunciado | Pág. | Qué hacen las Notas |
|---|---|---|---|
| Dualidad | cada propiedad tiene una dual | 4 | Se enuncia como regla general |
| Asociativa | `a + (b + c) = (a + b) + c` y `a·(b·c) = (a·b)·c` | 4 | No la demuestran |
| Idempotencia | `a + a = a` y `a·a = a` | 4 | La demuestran |
| Neutros cruzados | `a + 1 = 1` y `a·0 = 0` | 4 | La demuestran |
| Complemento del complemento | `a'' = a` | 5 | Solo la enuncian |
| Absorción | `a + ab = a` y `a·(a + b) = a` | 5 | Solo la enuncian |
| Variante de la absorción | `a + a'b = a + b` y `a·(a' + b) = ab` | 5 | Solo la enuncian |
| De Morgan | `(a + b)' = a'b'` y `(ab)' = a' + b'` | 5 | Solo la enuncian |

Las de la tabla, salvo la dualidad y la asociativa, se comprobaron en el modelo binario, con todos los valores posibles de las variables, en la verificación del módulo.[^24]

## Dualidad

Los axiomas vienen de a pares, y de uno se pasa al otro cambiando `0` por `1` junto con `+` por `·`, y viceversa. Las Notas concluyen que cada propiedad que se demuestre tiene una dual que también es cierta. Para demostrar la dual alcanza con repetir la demostración, sustituyendo cada postulado o propiedad usada por su dual.[^25]

> **El docente:** "Cada propiedad tiene un dual." — Clase 05 (2022)[^26]

Las propiedades de la tabla anterior vienen casi todas con su dual escrita al lado, y la de De Morgan es el ejemplo más claro: la segunda ley es la dual de la primera.

> **Figura:** pares duales de la tabla de propiedades

| Propiedad | Una forma | Su dual |
|---|---|---|
| Idempotencia | `a + a = a` | `a·a = a` |
| Neutros cruzados | `a + 1 = 1` | `a·0 = 0` |
| Absorción | `a + ab = a` | `a·(a + b) = a` |
| De Morgan | `(a + b)' = a'b'` | `(ab)' = a' + b'` |

> **Control:** ¿cuál es la dual de `a·a = a`? Tiene que quedar `a + a = a`: se cambia `·` por `+` y no hay ni `0` ni `1` para tocar.

## Asociativa

Las Notas enuncian las dos formas y avisan que las leyes asociativas muchas veces se incluyen entre los axiomas, pero que se pueden demostrar a partir de los que se tomaron acá. La demostración no la hacen, y por eso las presentan como propiedades.[^27] En este material pasa lo mismo: se usa como dato.

## Idempotencia: la primera demostración

Para todo `a` de `G`: `a + a = a` y `a·a = a`. La demostración de las Notas parte del lado izquierdo y lo transforma, una igualdad por vez.[^28]

> **Figura:** demostración de `a + a = a`, como en las Notas

| Paso | Expresión | Por |
|---|---|---|
| 1 | `a + a = (a + a)·1` | axioma 3b |
| 2 | `a + a = (a + a)·(a + a')` | axioma 6 (`1 = a + a'`) |
| 3 | `a + a = a + (a·a')` | axioma 5a (leído de derecha a izquierda) |
| 4 | `a + a = a + 0` | axioma 6 (`a·a' = 0`) |
| 5 | `a + a = a` | axioma 3a (`a + 0 = a`) |

El paso 5 no está escrito en las Notas, que pasan de `a + a = a + 0` directamente a la conclusión; es el axioma 3a. Después, la dual `a·a = a` se obtiene por dualidad, sin repetir las cuentas.

Fijate en dos cosas que se repiten en las demostraciones de las Notas. Primero, el comienzo: se introduce un `1` (paso 1, por el neutro) y después ese `1` se reemplaza por algo que vale `1` (`a + a'`, paso 2). Segundo, el axioma 5a se usa de derecha a izquierda: el producto `(a + b)·(a + c)` se reemplaza por `a + (b·c)`. La diferencia con el álgebra común (capítulo 1) es justo la que permite este paso.

## Neutros cruzados

Para todo `a`: `a + 1 = 1` y `a·0 = 0`. Es el primer caso en que una propiedad demostrada se usa para demostrar otra.[^29]

> **Figura:** demostración de `a + 1 = 1`, como en las Notas

| Paso | Expresión | Por |
|---|---|---|
| 1 | `a + 1 = a + (a + a')` | axioma 6 (`1 = a + a'`) |
| 2 | `a + 1 = (a + a) + a'` | asociativa |
| 3 | `a + 1 = a + a'` | idempotencia (`a + a = a`) |
| 4 | `a + 1 = 1` | axioma 6 (`a + a' = 1`) |

El paso 4 tampoco figura escrito en las Notas: es el axioma 6 aplicado a `a + a'`. La dual `a·0 = 0` sale por dualidad.

> **Ojo:** en el paso 2 se usa la asociativa y en el 3 la idempotencia. Solo se pueden usar porque ya están demostradas (la asociativa, aceptada como propiedad). Por eso en las Notas la idempotencia va antes que los neutros cruzados.

El resultado generaliza lo que ya viste en el capítulo 2: `1 + 1 = 1` es el caso `a = 1`, y `0·0 = 0` el caso `a = 0` de la dual.

## Las propiedades que solo se enuncian

Las Notas enuncian, sin demostración, las siguientes.[^30]

- **Complemento del complemento:** para cada `a` de `G`, `a'' = a`.
- **Absorción:** para todo par `a`, `b`: `a + ab = a` y `a·(a + b) = a`.
- **Variante de la absorción:** para todo par `a`, `b`: `a + a'b = a + b` y `a·(a' + b) = ab`.
- **De Morgan:** para todo par `a`, `b`: `(a + b)' = a'b'` y `(ab)' = a' + b'`.

Las leyes de De Morgan se generalizan a cualquier cantidad de variables:

```bool
(a1 + a2 + ... + an)' = a1' a2' ... an'
(a1 a2 ... an)' = a1' + a2' + ... + an'
```

Para tres variables, la verificación del módulo comprueba `(a + b + c)' = a'b'c'` y `(abc)' = a' + b' + c'`. En palabras: el complemento de una suma es el producto de los complementos, y el complemento de un producto es la suma de los complementos.

El docente cuenta cómo se puede ver el complemento del complemento en este álgebra de dos elementos: el complemento de `0` es `1` y el de `1` es `0`, así que complementar dos veces vuelve al mismo lugar.[^31]

> **Ojo:** `a + a'b = a + b` es la propiedad 5 de las que las Notas resumen para simplificar (capítulo 8): el factor `a'` desaparece del segundo sumando. No la confundas con la absorción: en la absorción, `a + ab = a`, el segundo sumando desaparece entero.

## Paso a paso: cómo demostrar una propiedad

El método sale de cómo están escritas las dos demostraciones de las Notas.

> **Paso a paso:** demostrar una igualdad con axiomas y propiedades
>
> 1. Escribí la igualdad que querés demostrar y elegí un lado para empezar. En las Notas es siempre el lado izquierdo.
> 2. Hacé un solo cambio por línea. Escribí la línea nueva entera y, al costado, la justificación entre paréntesis: el número del axioma con su letra (por ejemplo, 3b o 5a) o el nombre de la propiedad ya demostrada.
> 3. Usá solo axiomas o propiedades demostradas antes. No vale usar la propiedad que estás demostrando, ni una que viene después en la lista.
> 4. Si no ves cómo avanzar, introducí un `1` multiplicando (3b) o un `0` sumando (3a), y reemplazalo por una expresión que valga lo mismo con el axioma 6: `1 = a + a'` o `0 = a·a'`. Es lo que hacen las dos demostraciones de las Notas.
> 5. Terminá cuando el lado que se transforma queda igual al otro lado.
> 6. Si la igualdad tiene dual, no repitas la demostración: citá la dualidad.

> **Ojo:** el paso 4 no es una receta que sirva siempre. Es lo que se ve en las dos demostraciones que hacen las Notas, y puede no alcanzar en otras. Si no sale, probá empezar por el otro lado o aplicar una propiedad que ya tengas, como la absorción.

## Probá vos

> **Probá vos:** Práctico 3 (2025), ejercicio 1: "Demostrar las siguientes propiedades del álgebra de Boole utilizando axiomas y teoremas": a) `a + 1 = 1`; b) `a·0 = 0`; c) `a + a·b = a`; d) `a·(a + b) = a`; e) `a + a'·b = a + b`. Solución en Practicar.[^32]

> **Control:** a) y b) son los neutros cruzados, que las Notas demuestran en la pág. 4. Reproducilos sin mirar y comprobá que cada línea tiene su justificación. Para c), d) y e), los nombres de las propiedades son los de la tabla de este capítulo.

> **Probá vos:** Práctico 3 (2025), ejercicio 2 a): demostrar con axiomas y teoremas que `a·b' + a'·b + a'·b' = a' + b'`. Solución en Practicar.[^33]

> **Preguntado en:** en la lista de ítems de parciales y exámenes que toma este módulo no hay una pregunta de demostración con axiomas. Las demostraciones del Práctico 3 son la práctica de este capítulo.

[^23]: `NOTAS04` págs. 4 y 5, sec. 4.4, "Propiedades".
[^24]: `VERIF04`: "idempotencia: a+a = a", "idempotencia: a a = a", "neutros cruzados: a+1 = 1", "neutros cruzados: a 0 = 0", "complemento de complemento: a'' = a", "absorción: a+ab = a", "absorción: a(a+b) = a", "pág. 5: a+a'b = a+b", "pág. 5: a(a'+b) = ab", "De Morgan: (a+b)' = a'b'", "De Morgan: (ab)' = a'+b'".
[^25]: `NOTAS04` pág. 4, sec. 4.4, Dualidad: "cada propiedad que se demuestre en esta Álgebra tiene una 'dual' que también es cierta (para demostrar la dual bastaría con repetir la demostración realizada sustituyendo cada postulado o propiedad utilizada por su dual)".
[^26]: Clase 05 (2022) p006 (`00:25:21 – 00:30:23`), `Material_Curso/OpenFING/Teorico_2022/2022_clase_05_algebra_de_boole.md`.
[^27]: `NOTAS04` pág. 4, Asociativa: "de hecho son demostrables a partir de los axiomas aquí presentados (demostración que no haremos)". El docente la menciona igual en Clase 05 (2022) p006 (`00:25:21 – 00:30:23`).
[^28]: `NOTAS04` pág. 4, Idempotencia, con la demostración y sus justificaciones (3b), (6), (5a), (6), "=> a + a = a", "(Dualidad)". La segunda línea se leyó de la imagen de la página: `(a + a)·(a + a')`.
[^29]: `NOTAS04` págs. 4 y 5, Neutros cruzados, con la demostración y sus justificaciones (6), (asociativa), (idempotencia), "(Dualidad)". Los pasos 4 de este capítulo y 5 de la idempotencia son implícitos en las Notas.
[^30]: `NOTAS04` pág. 5: complemento de complemento, absorción, `a + a'b = a + b`, De Morgan para dos y para n variables. En `VERIF04`: "De Morgan 3 variables: (a+b+c)' = a'b'c'" y "De Morgan 3 variables: (abc)' = a'+b'+c'".
[^31]: Clase 05 (2022) p007 (`00:30:23 – 00:35:22`): "Claramente uno es el complemento del otro" y "el complemento de cero es uno y el complemento de uno es cero, vuelvo al mismo lugar".
[^32]: `Practico03.pdf` (Curso 2025) pág. 1, ejercicio 1 (`Material_Curso/Temario/05_Circuitos_Combinatorios/`). La demostración de a) y b) está en `NOTAS04` pág. 4.
[^33]: `Practico03.pdf` (Curso 2025) pág. 1, ejercicio 2 a). El ejercicio 2 b) también es de demostración y tiene mayor dificultad; queda para Practicar.
# Capítulo 4 · Tres modelos, una sola álgebra

## Una estructura, varias caras

Los axiomas no dicen de qué están hechos `G`, `+` y `·`. El capítulo 2 los llenó con `0`, `1` y las tablas de OR y AND. Pero se pueden llenar de otras maneras, y cada una es un modelo del mismo cuerpo axiomático. Las Notas presentan tres: el aritmético (el binario del capítulo 2), el lógico y el circuital.[^34]

> **Idea clave:** los tres modelos tienen la misma estructura, y solo cambian los nombres de los objetos y de las reglas. Por eso todo lo que se demuestra en uno vale en los otros. Se trabaja en el aritmético porque es el más cómodo, y se sabe que lo que sale ahí se puede construir con circuitos.

El docente lo dice con esas palabras: cualquier propiedad que se demuestra en un modelo se puede demostrar en el otro, porque alcanza con cambiar las reglas de combinación y los objetos por los que corresponden en cada modelo.[^35]

## El modelo lógico

En el modelo lógico los dos valores son verdadero (V) y falso (F), el operador "no" forma un nuevo juicio a partir de uno, y los operadores "o" e "y" combinan dos juicios en un tercero.[^36] Si se vinculan `0` con F y `1` con V, las operaciones del álgebra binaria asignan correctamente los valores lógicos.

> **Figura:** tablas del modelo lógico

| Juicio `a` | Juicio `b` | `a` o `b` | `a` y `b` |
|---|---|---|---|
| F | F | F | F |
| F | V | V | F |
| V | F | V | F |
| V | V | V | V |

Es la misma tabla del capítulo 2 con otros símbolos. Las Notas llaman a esto isomorfismo, y dan la correspondencia.

| Álgebra binaria | Modelo lógico |
|---|---|
| `0` | F (falso) |
| `1` | V (verdadero) |
| `+` | `∨` (o) |
| `·` | `∧` (y) |
| complemento | `¬` (no) |

Las Notas señalan que el nombre de las reglas del álgebra, OR y AND, es posiblemente una consecuencia de este isomorfismo.[^37] Desde acá, `+` se llama OR y `·` se llama AND, en cualquier modelo.

## El modelo circuital

En el modelo circuital los objetos son llaves eléctricas. El valor A es la llave abierta (no pasa corriente, circuito abierto) y C la llave cerrada (pasa corriente, circuito cerrado). Las reglas de combinación son las llaves en paralelo y en serie.[^38]

> **Figura:** combinación de dos llaves, `LL1` y `LL2`, en paralelo y en serie

| `LL1` | `LL2` | Circuito paralelo | Circuito serie |
|---|---|---|---|
| A | A | A | A |
| A | C | C | A |
| C | A | C | A |
| C | C | C | C |

En el paralelo, la corriente pasa si alguna de las dos llaves está cerrada. En la serie hace falta que las dos lo estén. El docente lo ve caso por caso: con las dos llaves en paralelo abiertas el circuito está abierto, y con una cerrada, la corriente circula por esa; en serie, con una abierta no hay forma de saltearla.[^39]

Comparada con la tabla del modelo lógico, la del paralelo es la de OR y la del serie es la de AND. Las Notas la leen como un isomorfismo con el modelo aritmético.[^40]

| Álgebra binaria | Modelo circuital |
|---|---|
| `0` | A (abierto) |
| `1` | C (cerrado) |
| `+` | paralelo |
| `·` | serie |

Las Notas no dan la correspondencia del complemento en el modelo circuital, así que acá no se la inventa.

## Los tres modelos juntos

> **Figura:** correspondencia entre los tres modelos

| Álgebra binaria | Lógico | Circuital |
|---|---|---|
| `0` | F | A (abierto) |
| `1` | V | C (cerrado) |
| `+` (OR) | o | paralelo |
| `·` (AND) | y | serie |
| complemento | no | las Notas no lo dan |

## Para qué sirve todo esto

Las Notas dicen que el isomorfismo con el modelo circuital es de fundamental importancia para la construcción práctica de las computadoras binarias.[^41] La idea, en la versión del docente: lo que se desarrolla en el modelo aritmético se puede llevar al modelo eléctrico, así que alcanza con mostrar que se puede construir una llave que se abre y se cierra en función de otras llaves, y de ahí se obtiene el sustento teórico para construir computadoras.

> **El docente:** "Sin embargo, hay que tener presente que por esa analogía, por esa equivalencia entre los modelos, todo lo que desarrollemos a partir de ahora en el modelo aritmético va a aplicar para el modelo circuital o modelo eléctrico." — Clase 05 (2022)[^42]

El docente aclara también hasta dónde llega el curso: no se ve cómo se construyen los circuitos, eso se hace en otras disciplinas; lo que se sabe es que si algo se logra en el modelo aritmético, se puede construir en hardware.[^43]

> **Ojo:** que se llame modelo aritmético no quiere decir que el `+` sea la suma de números: como se vio en el capítulo 2, `1 + 1 = 1`.

> **Control:** ¿a qué operación del álgebra corresponde poner dos llaves en serie? Al AND (`·`). ¿Y en paralelo? Al OR (`+`).

[^34]: `NOTAS04` págs. 3 a 7, secs. 4.3, 4.5 y 4.6 (modelos aritmético, lógico y circuital). El docente anuncia los tres en Clase 05 (2022) p003 (`00:10:09 – 00:15:09`): "vamos a ver tres modelos distintos".
[^35]: Clase 05 (2022) p007 (`00:30:23 – 00:35:22`), `Material_Curso/OpenFING/Teorico_2022/2022_clase_05_algebra_de_boole.md`: "cualquier propiedad que yo demuestre en un modelo la puedo demostrar en el otro porque simplemente tengo que cambiar las reglas de combinación y los objetos".
[^36]: `NOTAS04` pág. 6, sec. 4.5. Las ocho combinaciones de "o" y de "y" son las que listan las Notas.
[^37]: `NOTAS04` pág. 6, sec. 4.5: el modelo lógico es "isomorfo" con el aritmético, con la correspondencia F, V, ∨, ∧, ¬. Los nombres: "Es posiblemente consecuencia de este isomorfismo que las reglas de combinación '+' y '.' del álgebra de Boole reciban los nombres de OR ... y AND".
[^38]: `NOTAS04` pág. 6, sec. 4.6, definición de A y C; pág. 7, tabla de llaves en paralelo y en serie.
[^39]: Clase 05 (2022) p009 (`00:40:38 – 00:45:46`): casos de paralelo y de serie, uno por uno.
[^40]: `NOTAS04` pág. 7: "existe también un isomorfismo entre el modelo 'circuital' y el 'aritmético'", con la asociación A ⇔ 0, C ⇔ 1, paralelo ⇔ +, serie ⇔ ·. Las Notas no tratan el complemento en este modelo (sec. 4.6, págs. 6 y 7).
[^41]: `NOTAS04` pág. 7: "Este isomorfismo es de fundamental importancia para la construcción práctica de las computadoras binarias."
[^42]: Clase 05 (2022) p010 (`00:45:46 – 00:50:51`).
[^43]: Clase 05 (2022) p010 (`00:45:46 – 00:50:51`): "No vamos a ver cómo se construyen los circuitos. Eso se hace en otras disciplinas."
# Capítulo 5 · Funciones y tablas de verdad

## Expresiones: la forma de escribir un cálculo

Hasta acá se vieron reglas y propiedades. Ahora hace falta escribir cálculos completos con variables. Las Notas llaman constante a todo elemento del conjunto `G` (en este curso, `0` o `1`) y variable a un símbolo que puede tomar cualquier valor de `G`. Una expresión booleana se define de manera recursiva, con tres reglas.[^44]

> **Figura:** definición recursiva de expresión booleana

| Regla | Es una expresión... |
|---|---|
| 1 | las constantes y las variables |
| 2 | el complemento de una expresión booleana |
| 3 | el OR (`+`) o el AND (`·`) de dos expresiones booleanas |

Se lee así con la expresión `ac + ab' + a'b'c`, que sale de las Notas: `a`, `b` y `c` son expresiones por la regla 1; `a'` y `b'` lo son por la 2; `ac`, `ab'` y `a'b'c` son ANDs de expresiones (regla 3), y la suma de los tres es un OR de expresiones (también regla 3).

## Funciones y tablas de verdad

Una función booleana de `n` variables `x1 ... xn` es una aplicación del espacio `Gⁿ` sobre `G`: para cada valor posible de la `n`-upla de variables se asocia un valor de `G`.[^45] En criollo: una función dice qué sale para cada combinación de entradas. Cada combinación se llama un punto de la función.

La forma más directa de dar una función es la tabla de verdad, que indica el resultado de `F` para cada combinación posible. Mirá cuántas filas tienen las tablas de más abajo: cuatro para dos variables, ocho para tres. La pregunta general, cuántas filas tiene la tabla de una función de `n` variables, es la teórica (b) del Práctico 3 y está en Probá vos.

El docente explica por qué conviene tener una expresión además de la tabla:

> **El docente:** "Porque esto, combinando apropiadamente las llaves paralelo y serie, puedo hacer esta misma expresión en un circuito." — Clase 05 (2022)[^46]

Una tabla no se lleva fácil a un circuito, y una expresión sí, porque tiene OR y AND que se hacen con llaves en paralelo y en serie (capítulo 4). Por eso el capítulo 6 enseña a pasar de la tabla a la expresión.

## Cuatro formas de dar la misma función

La función de las Notas de tres variables, `f(a, b, c)`, sirve de ejemplo. Se la numera por fila: `abc` leído como número binario, con `a` como bit más significativo, empezando en `0`.[^47]

> **Figura:** tabla de verdad de las Notas, con el número de fila

| Fila | `a` | `b` | `c` | `F` |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 | 1 |
| 2 | 0 | 1 | 0 | 0 |
| 3 | 0 | 1 | 1 | 0 |
| 4 | 1 | 0 | 0 | 1 |
| 5 | 1 | 0 | 1 | 1 |
| 6 | 1 | 1 | 0 | 0 |
| 7 | 1 | 1 | 1 | 1 |

Las otras formas de dar `F` son: indicar solo los puntos donde vale 1 (notación `Σ`, y también `σ` en las Notas), indicar solo los puntos donde vale 0 (notación `Π`), o dar una expresión.[^48]

```bool
f(a, b, c) = Σ(1, 4, 5, 7)
f(a, b, c) = Π(0, 2, 3, 6)
f = ac + ab' + a'b'c
```

Las tres coinciden con la tabla: la verificación del módulo comprueba que `Σ(1,4,5,7)` y `Π(0,2,3,6)` son las filas de unos y de ceros, y que la expresión vale `1` justo en las filas 1, 4, 5 y 7.[^49]

> **Paso a paso:** de una tabla de verdad a Σ y a Π
>
> 1. Numerá las filas desde `0`, leyendo las variables como un número binario. El docente lo explica así: el número es el de fila, contando desde la fila `0`, que es la de más arriba.
> 2. Para `Σ`, anotá los números de las filas donde `F` vale 1. En la tabla de arriba: 1, 4, 5 y 7.
> 3. Para `Π`, anotá los números de las filas donde `F` vale 0. En la tabla de arriba: 0, 2, 3 y 6.
> 4. Control: los dos conjuntos juntos tienen que dar todas las filas, y no se repite ninguna.

> **Control:** ¿cuál de las dos listas, la de `Σ` o la de `Π`, tiene los puntos donde la función vale 1? La de `Σ`.

## Las conectivas binarias

Las funciones de dos variables se llaman conectivas binarias. Con dos variables hay cuatro combinaciones, es decir, cuatro puntos, y las Notas cuentan que existen 16 funciones booleanas de dos variables. Algunas no son de interés. La tabla muestra las más útiles, tal cual figura impresa.[^50]

> **Figura:** conectivas binarias, como figuran en las Notas

| `a` | `b` | OR | AND | XOR | NOR | NAND | Equiv. | Idemp | Tautol. |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 |
| 0 | 1 | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 1 |
| 1 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 1 |

Los rótulos son los de las Notas. Las dos últimas columnas valen `0` y `1` en las cuatro filas, o sea que son las funciones constantes. Las Notas no las desarrollan.

Las columnas de OR, AND, XOR, NOR, NAND y Equiv. se comprobaron una por una: `0111`, `0001`, `0110`, `1000`, `1110` y `1001`.[^51]

Las Notas aclaran cómo se relacionan: NOR es el complemento de OR, NAND es el complemento de AND y XOR ("O" exclusivo) se define como `a ⊕ b = a'b + ab'`.

> **Figura:** las conectivas que pide el objetivo, con su tabla y su relación

| Conectiva | Columna (filas `00`, `01`, `10`, `11`) | Relación |
|---|---|---|
| NOT | solo una entrada: `0 → 1`, `1 → 0` | complemento `a'` |
| AND | `0001` | `a·b` |
| OR | `0111` | `a + b` |
| XOR | `0110` | `a'b + ab'` |
| NAND | `1110` | complemento de AND |
| NOR | `1000` | complemento de OR |
| XNOR | `1001` | complemento de XOR; vale `1` cuando `a = b` |

El objetivo de aprendizaje pide la conectiva XNOR. Las Notas no la llaman así: es la columna "Equiv.". Que `1001` sea el complemento de XOR y que valga 1 cuando las dos entradas son iguales lo dice el docente en la clase.[^52]

> **Ojo:** el OR y el XOR difieren en una sola fila, la `11`: `1 + 1 = 1` pero `1 ⊕ 1 = 0`. En el XOR la fila `11` da `0`, y por eso se parece a la suma binaria de un bit (sin el acarreo).

## OR exclusivo

El XOR es una función muy importante: las Notas dicen que es la suma aritmética binaria módulo 2. Cumple siete propiedades.[^53]

> **Figura:** propiedades del XOR

| N.º | Propiedad | Enunciado |
|---|---|---|
| 1 | Asociativa | `a ⊕ (b ⊕ c) = (a ⊕ b) ⊕ c` |
| 2 | Conmutativa | `a ⊕ b = b ⊕ a` |
| 3 | Distributiva | `a·(b ⊕ c) = ab ⊕ ac` |
| 4 | Neutro | `a ⊕ 0 = a` |
| 5 | Con el uno | `a ⊕ 1 = a'` |
| 6 | Consigo mismo | `a ⊕ a = 0` |
| 7 | Cancelativa | `a ⊕ b = a ⊕ c` implica `b = c` |

> **Ojo:** en la propiedad 5, `a ⊕ 1` da el complemento de `a`, no `a`. Si se pierde la barra al copiar, la propiedad parece igual a la 4 y es otra.

## Probá vos

> **Probá vos:** Práctico 3 (2025), pregunta teórica (b): "Para una función de n variables, ¿Cuántas filas tiene su tabla de verdad?" Solución en Practicar.[^54]

> **Preguntado en:** Examen julio 2013, Pregunta 2.[^55]

[^44]: `NOTAS04` pág. 7, sec. 4.7: definición de constante, de variable y las tres reglas de expresión.
[^45]: `NOTAS04` pág. 7, sec. 4.8: "Una función 'F' de n variables x1 ... xn booleanas es una aplicación del espacio Gⁿ sobre el espacio G". El docente llama puntos a las combinaciones: Clase 05 (2022) p013 (`01:00:55 – 01:05:55`), `Material_Curso/OpenFING/Teorico_2022/2022_clase_05_algebra_de_boole.md`.
[^46]: Clase 05 (2022) p013 (`01:00:55 – 01:05:55`).
[^47]: `NOTAS04` pág. 8, tabla de verdad de tres variables (la columna de numeración de filas es de esta edición, con la misma numeración de la notación Σ).
[^48]: `NOTAS04` pág. 8, sec. 4.8: "Otras formas de representar F incluyen el método de indicar sólo los puntos en los cuales F vale 1 o sólo los puntos en los cuales vale 0 (representaciones Σ y Π respectivamente)". Número de fila contado desde la fila 0: Clase 05 (2022) p013 (`01:00:55 – 01:05:55`).
[^49]: `VERIF04`: "tabla pág. 8: f = Σ(1,4,5,7)", "tabla pág. 8: f = Π(0,2,3,6)" y "expresión pág. 8 (barras leídas de la imagen): ac+ab'+a'b'c = a'b'c+ab'c'+ab'c+abc".
[^50]: `NOTAS04` pág. 8, sec. 4.8.1, tabla de verdad de las conectivas binarias y nota con las tres relaciones.
[^51]: `VERIF04`: "columna OR = 0111", "columna AND = 0001", "columna XOR = 0110", "columna NOR = 1000", "columna NAND = 1110", "columna Equiv. = 1001" y "hay 16 funciones de dos variables". Definición de XOR comprobada: "definición XOR: a^b = a'b+ab'".
[^52]: Objetivos 2026 pág. 2 (`ObjetivosdeaprendizajeArquitectura2026.pdf`): "(not, and, or, xor, nand, nor, xnor)". Clase 05 (2022) p014 (`01:05:56 – 01:10:57`): "Esto es básicamente A igual B, ¿no? ... Es el complemento del XOR, ¿no?"
[^53]: `NOTAS04` pág. 8, sec. 4.8.2. En `VERIF04`: "XOR asociativa: a^(b^c) = (a^b)^c", "XOR conmutativa: a^b = b^a", "XOR distributiva: a(b^c) = ab^ac", "XOR 4: a^0 = a", "XOR 5: a^1 = a'", "XOR 6: a^a = 0". La propiedad 7 (cancelativa) figura en las Notas y no está en la lista de la verificación.
[^54]: `Practico03.pdf` (Curso 2025) pág. 1, preguntas teóricas, inciso (b) (`Material_Curso/Temario/05_Circuitos_Combinatorios/`).
[^55]: `solExAC220130729.pdf`, pregunta 2 (`Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2013/`). En esta edición no se da la respuesta: queda para Practicar.
# Capítulo 6 · Formas canónicas

## El problema: de la tabla a una expresión

Dada una tabla de verdad, ¿cómo se escribe una expresión que la represente? Las Notas desarrollan un método sistemático para una función cualquiera. Funciona siempre, aunque no da la expresión más corta (capítulos 8 y 9).[^56]

> **Idea clave:** en cada fila donde la función vale `1`, se arma un producto que vale `1` solo en esa fila. Se suman todos esos productos y se obtiene la función.

## Productos canónicos

Un producto canónico de `n` variables es el producto de todas ellas, donde cada variable aparece una sola vez, simple o complementada. Una suma de productos canónicos es una expresión formada sumando productos canónicos.[^57] En tres variables, `a'bc` es un producto canónico y `ac` no lo es, porque le falta `b`.

El docente aclara el lenguaje: por una libertad habitual del álgebra de Boole se llama suma al OR y producto al AND, así que una suma de productos canónicos es un OR de ANDs canónicos.[^58]

## El teorema de los coeficientes

Las Notas enuncian, sin demostrarlo, un teorema: toda función `f` de `n` variables se puede expresar como la suma de todos sus productos canónicos, cada uno afectado por un coeficiente. Ese coeficiente es el valor de la función en el punto donde las variables que aparecen simples valen `1` y las complementadas valen `0`.[^59]

Visto en la función de las Notas de la pág. 9 (tres variables `a`, `b`, `c`), cada fila de la tabla da un producto canónico, y su coeficiente es el valor de `F` en esa fila.

> **Figura:** los 8 productos canónicos con su coeficiente, para la función de la pág. 9

| Fila | `a b c` | Producto canónico | Coeficiente `F` | Aporta |
|---|---|---|---|---|
| 0 | 0 0 0 | `a'b'c'` | 0 | nada |
| 1 | 0 0 1 | `a'b'c` | 1 | `a'b'c` |
| 2 | 0 1 0 | `a'bc'` | 0 | nada |
| 3 | 0 1 1 | `a'bc` | 1 | `a'bc` |
| 4 | 1 0 0 | `ab'c'` | 1 | `ab'c'` |
| 5 | 1 0 1 | `ab'c` | 0 | nada |
| 6 | 1 1 0 | `abc'` | 0 | nada |
| 7 | 1 1 1 | `abc` | 0 | nada |

Los productos con coeficiente `0` desaparecen, porque `x·0 = 0` y `x + 0 = x` (axiomas 3a y neutros cruzados, capítulo 3). Quedan los de los puntos donde la función vale 1.

El docente explica por qué cada coeficiente "elige" una fila:

> **El docente:** "porque la gracia de los productos canónicos es que solamente uno de los productos canónicos vale uno en cada combinación de entradas, en cada combinación de variables de la función." — Clase 05 (2022)[^60]

## Paso a paso: la suma de productos canónicos

> **Paso a paso:** de la tabla de verdad a la suma de productos canónicos
>
> 1. Mirá solo las filas donde la función vale `1`.
> 2. En cada una de esas filas, armá el producto canónico: la variable aparece simple si vale `1` en esa fila y complementada si vale `0`.
> 3. Sumá todos los productos que armaste.

Con la función de la pág. 9, que vale `1` en las filas 1, 3 y 4:[^61]

| Fila | `a b c` | Producto canónico |
|---|---|---|
| 1 | 0 0 1 | `a'b'c` (`a` y `b` valen 0, `c` vale 1) |
| 3 | 0 1 1 | `a'bc` (`a` vale 0, `b` y `c` valen 1) |
| 4 | 1 0 0 | `ab'c'` (`a` vale 1, `b` y `c` valen 0) |

```bool
f(a, b, c) = a'b'c + a'bc + ab'c'
f(a, b, c) = Σ(1, 3, 4)
```

> **Ojo:** esta expresión es correcta pero no es la más corta. Cada término tiene las tres variables. El docente la compara con una alternativa y concluye que es más compleja, con más términos y más variables en cada uno, y que por eso interesa simplificar.[^62]

## Producto de sumas canónicas

Como todo en el álgebra de Boole, hay un método dual del anterior. Se usan los puntos donde la función vale `0` y las sumas canónicas asociadas, que son aquellas en las que la variable aparece simple si tiene valor `0` y complementada si tiene valor `1`.[^63] Fijate que es al revés que en los productos.

Aplicado a la misma función de la pág. 9, que vale `0` en las filas 0, 2, 5, 6 y 7:

> **Figura:** suma canónica de cada fila donde `F` vale 0

| Fila | `a b c` | Suma canónica |
|---|---|---|
| 0 | 0 0 0 | `a + b + c` |
| 2 | 0 1 0 | `a + b' + c` |
| 5 | 1 0 1 | `a' + b + c'` |
| 6 | 1 1 0 | `a' + b' + c` |
| 7 | 1 1 1 | `a' + b' + c'` |

```bool
f = (a + b + c)(a + b' + c)(a' + b + c')(a' + b' + c)(a' + b' + c')
f = Π(0, 2, 5, 6, 7)
```

Las Notas describen el método, y no escriben esta expresión. El producto de arriba es (c) propia, verificada: la verificación del módulo comprueba que da la misma función que `a'b'c + a'bc + ab'c'`.[^64]

La idea de por qué se complementa al revés: una suma vale `0` solo cuando todos sus términos valen `0`. Cada suma canónica de la tabla vale `0` en una sola combinación, la de su fila, y vale `1` en todas las demás. El producto de todas vale `0` justo en las filas de ceros.

## Σ y Π, lado a lado

> **Figura:** los dos métodos canónicos

| | Suma de productos canónicos | Producto de sumas canónicas |
|---|---|---|
| Filas que se usan | donde `F` vale `1` | donde `F` vale `0` |
| Cada término | AND de todas las variables | OR de todas las variables |
| La variable aparece simple si | vale `1` | vale `0` |
| La variable aparece complementada si | vale `0` | vale `1` |
| Los términos se combinan con | OR | AND |
| Notación del conjunto de filas | `Σ` | `Π` |
| Para la función de la pág. 9 | `Σ(1, 3, 4)` | `Π(0, 2, 5, 6, 7)` |

> **Ojo:** el error típico es usar la misma regla de las variables en las dos formas. En los productos, `1` es simple; en las sumas, `0` es simple. Para no confundirte: el término que armás tiene que valer `1` (productos) o `0` (sumas) en su fila, y solo en esa.

## Probá vos

> **Probá vos:** Práctico 3 (2025), ejercicio 3: "Exprese las siguientes funciones booleanas como suma de productos canónicos": a) `f(x, y, z) = Σ(1, 4, 5, 6)`; b) `g(w, x, y, z) = Σ(0, 1, 4, 6, 8, 9, 12, 14)`; c) `h(a, b, c) = Π(2, 3, 6, 7)`. Pista para c): `Π` da los puntos donde la función vale 0. Solución en Practicar.[^65]

> **Probá vos:** Práctico 3 (2025), pregunta teórica (d): "¿Existe alguna relación entre las representaciones Σ y Π, y la suma de productos canónicos y el productos de sumas canónicas de la función representada?" Solución en Practicar.[^66]

> **Preguntado en:** Parcial 2024, Pregunta 2. Examen febrero 2017, Pregunta 1. Examen julio 2023, Pregunta 4.[^67]

[^56]: `NOTAS04` pág. 9, sec. 4.8.3: "un método sistemático para encontrar una expresión algebraica para una función cualquiera dada". Que no da la más simple: pág. 10, sec. 4.10.
[^57]: `NOTAS04` pág. 9, sec. 4.8.3: "producto canónico de n variables x1 ... xn al producto de todas ellas en el cual cada variable aparece una y sólo una vez, en forma simple o complementada".
[^58]: Clase 05 (2022) p015 (`01:11:01 – 01:16:04`), `Material_Curso/OpenFING/Teorico_2022/2022_clase_05_algebra_de_boole.md`: "se llama suma al OR y producto al AND".
[^59]: `NOTAS04` pág. 9, sec. 4.8.3: "Existe un teorema (que no demostraremos)" y "Este coeficiente es el valor de la función evaluado en el punto tal que las variables que en el producto canónico asociado aparecen simples tengan el valor 1 y las que aparecen complementadas el valor 0". La tabla de 8 productos es de esta edición y sale de la tabla de la pág. 9.
[^60]: Clase 05 (2022) p016 (`01:16:05 – 01:21:06`).
[^61]: `NOTAS04` pág. 9, ejemplo de tres variables, con productos `a'b'c`, `a'bc` y `ab'c'`. Comprobado en `VERIF04`: "tabla pág. 9: f = a'b'c + a'bc + ab'c' = Σ(1,3,4)".
[^62]: Clase 05 (2022) p017 (`01:21:11 – 01:26:15`): "Es más compleja, ¿no? Tiene más términos y cada término tiene más variables."
[^63]: `NOTAS04` pág. 10, sec. 4.8.4: "existe un método dual del anterior: el producto de sumas canónicas. En este caso deben considerarse los puntos en los que la función vale 0 y buscar las sumas canónicas asociadas que son aquellas en las que la variable aparece simple si tiene valor 0 y complementada si tiene valor 1".
[^64]: `VERIF04`: "pág. 10 (método dual, sumas canónicas de los ceros 0,2,5,6,7): (a+b+c)(a+b'+c)(a'+b+c')(a'+b'+c)(a'+b'+c') = a'b'c+a'bc+ab'c'". El producto de sumas lo armó esta edición aplicando el método de las Notas.
[^65]: `Practico03.pdf` (Curso 2025) pág. 1, ejercicio 3 (`Material_Curso/Temario/05_Circuitos_Combinatorios/`).
[^66]: `Practico03.pdf` (Curso 2025) pág. 1, preguntas teóricas, inciso (d).
[^67]: `solPrimerParcialAC2024.pdf` (`Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2024/`), pregunta 2; `solExAC201702.pdf` (`.../Exámenes Anteriores-20261125/2017/`), pregunta 1; `solExAC202307.pdf` (`.../2023/`), pregunta 4. En esta edición no se dan las respuestas: quedan para Practicar.
# Capítulo 7 · Operadores lógicamente completos

## La pregunta: con qué alcanza

El capítulo 6 mostró que toda función se escribe con suma de productos canónicos, y esa forma usa tres operaciones: OR, AND y complemento. Si solo hay un tipo de compuerta a mano, ¿se puede construir cualquier función? Esa es la pregunta de este capítulo.

Las Notas definen: un conjunto de operadores se llama lógicamente completo si cualquier función booleana puede expresarse mediante ellos.[^68]

> **Idea clave:** un conjunto de operadores es completo si con él se pueden fabricar el OR, el AND y el NOT. Con eso se arma la suma de productos canónicos de cualquier función. El NAND, solo, ya cumple.

## Dos consecuencias del teorema de los productos canónicos

Las Notas sacan dos conclusiones del teorema del capítulo 6.[^69]

1. El conjunto de operadores `+`, `·` y `'` es lógicamente completo, tanto desde el punto de vista lógico como del circuital.
2. Para probar que un conjunto de operadores es lógicamente completo, alcanza con probar que con ellos se pueden implementar el OR, el AND y el NOT (complemento).

> **Paso a paso:** probar que un conjunto de operadores es completo
>
> 1. Escribí qué operadores tenés.
> 2. Mostrá cómo se obtiene el NOT con ellos.
> 3. Mostrá cómo se obtiene el AND.
> 4. Mostrá cómo se obtiene el OR.
> 5. Concluí: como tenés OR, AND y NOT, el conjunto es completo. Si alguno ya está en el conjunto, ese paso está hecho.

## OR y NOT son completos

Hay que obtener el AND. Las Notas lo hacen con De Morgan.[^70]

> **Figura:** el AND con OR y NOT

| Paso | Expresión | Por |
|---|---|---|
| 1 | `(ab)' = a' + b'` | De Morgan |
| 2 | `ab = (a' + b')'` | complementar los dos lados y usar `a'' = a` |

En las Notas esto aparece escrito en una sola línea, "(ab)' = a' + b' (por De Morgan) ⇒ a·b = (a' + b')'", y el paso 2 es el que acá se desglosa. Como ya están el OR y el NOT, y el AND se construyó, el conjunto es completo. La verificación del módulo comprueba la igualdad `(a' + b')' = ab`.

El docente agrega que, por dualidad, el AND y el NOT también forman un conjunto lógicamente completo.[^71]

> **Control:** ¿qué operador falta construir para que `{OR, NOT}` sea completo? El AND, y se construye con De Morgan.

## NAND solo es completo

Es más interesante todavía mostrar que un solo operador, el NAND, alcanza. Las Notas lo representan con `#`: `a#b` es el NAND de `a` y `b`, o sea `(a·b)'`. Hay que implementar con él el NOT, el AND y el OR.[^72]

> **Figura:** NOT, AND y OR hechos solo con NAND

| Operación | Con NAND | Cuenta |
|---|---|---|
| NOT (complemento) | `a#a` | `(a·a)' = a'` (idempotencia) |
| AND | `(a#b)#(a#b)` | `((ab)'·(ab)')' = ((ab)')' = ab` (idempotencia y complemento de complemento) |
| OR | `(a#a)#(b#b)` | `(a'·b')' = a + b` (De Morgan y complemento de complemento) |

Con las tres operaciones en la mano, las Notas concluyen: por lo cual el NAND es lógicamente completo. Las tres igualdades se comprobaron en la verificación del módulo.[^73]

Si leés la tabla de arriba, el AND necesita dos NAND: uno que hace `(ab)'` y otro que lo complementa. El OR necesita tres: dos para complementar `a` y `b`, y uno que junta los resultados. El NOT necesita uno.

> **Ojo:** no alcanza con construir uno de los tres. Para decir que un conjunto es completo hay que mostrar el NOT, el AND y el OR, aunque alguno ya venga en el conjunto, como en `{OR, NOT}`.

## Y el NOR

El docente dice que el NOR, solo, también es lógicamente completo.

> **El docente:** "Con lo cual el NOR y por dualidad el NAND, son operadores, o sea, por sí solos, son un operador lógicamente completo." — Clase 05 (2022)[^74]

Las Notas desarrollan solo el NAND, y es el que se toma en los exámenes (ver Preguntado en). En esta edición el NOR no se desarrolla: las Notas no lo tratan y en la clase solo se enuncia.

## Paso a paso: por qué NAND es completo

Es el razonamiento completo que reúne los capítulos 6 y 7, en el orden en que lo plantean las Notas:

> **Paso a paso:** NAND es lógicamente completo, partiendo de la suma de productos canónicos
>
> 1. Toda función booleana se puede escribir como suma de productos canónicos (capítulo 6, teorema de las Notas).
> 2. Esa expresión usa solo OR, AND y complemento. O sea que `{+, ·, '}` es completo.
> 3. Por lo tanto, para que otro conjunto sea completo alcanza con que implemente OR, AND y NOT.
> 4. Con NAND se obtienen los tres: `a#a`, `(a#b)#(a#b)` y `(a#a)#(b#b)` (tabla de arriba).
> 5. Conclusión: toda función se puede construir solo con NAND.

## Probá vos

> **Probá vos:** Práctico 3 (2025), ejercicio 10: "a. Construir una compuerta AND utilizando compuertas NAND. b. Construir una compuerta OR con compuertas NAND." Solución en Practicar.[^75]

> **Probá vos:** Práctico 3 (2025), pregunta teórica (c): "¿Qué es un conjunto de operadores lógicamente completos?" Solución en Practicar.[^76]

> **Probá vos:** Práctico 3 (2025), pregunta teórica (a): "¿Qué es una compuerta básica?" Solución en Practicar. Las Notas de este módulo no la definen: la palabra "compuerta" no aparece en ellas. Buscala en el módulo 05, Circuitos combinatorios.[^77]

> **Preguntado en:** Examen julio 2025, Pregunta 3. Examen diciembre 2022, Pregunta 4. Examen diciembre 2011, Problema 1, Pregunta 1.[^78]

[^68]: `NOTAS04` pág. 10, sec. 4.9: "Un conjunto de operadores se llama lógicamente completo si cualquier función booleana puede expresarse mediante los mismos".
[^69]: `NOTAS04` pág. 10, sec. 4.9: "el conjunto de operadores +, . y ' es lógicamente completo" y "para probar que un cierto conjunto de operadores es lógicamente completo, alcanza con probar que con ellos se pueden implementar el OR, el AND y el NOT".
[^70]: `NOTAS04` pág. 10, sec. 4.9 (barras leídas de la imagen de la página): "(ab)' = a' + b' (por De Morgan) ⇒ a·b = (a' + b')'". Comprobado en `VERIF04`: "AND con OR y NOT: (a'+b')' = ab".
[^71]: Clase 05 (2022) p018 (`01:26:17 – 01:31:23`), `Material_Curso/OpenFING/Teorico_2022/2022_clase_05_algebra_de_boole.md`: "De igual manera, por dualidad, se puede demostrar que el AND y el NOT también son"; la frase sigue en p019 (`01:31:24 – 01:36:23`): "un conjunto lógicamente completo".
[^72]: `NOTAS04` pág. 10, sec. 4.9: "(representaremos con # el NAND)". Las tres igualdades de la tabla se leyeron de la imagen de la página (barras): `a#a = (a·a)' = a'`, `(a#b)#(a#b) = ... = a·b`, `(a#a)#(b#b) = ... = a + b`.
[^73]: `VERIF04`: "NAND: a#a = a': ((a)(a))' = a'", "NAND: (a#b)#(a#b) = ab" y "NAND: (a#a)#(b#b) = a+b".
[^74]: Clase 05 (2022) p019 (`01:31:24 – 01:36:23`).
[^75]: `Practico03.pdf` (Curso 2025) pág. 2, ejercicio 10 (`Material_Curso/Temario/05_Circuitos_Combinatorios/`).
[^76]: `Practico03.pdf` (Curso 2025) pág. 1, preguntas teóricas, inciso (c).
[^77]: `Practico03.pdf` (Curso 2025) pág. 1, preguntas teóricas, inciso (a). Se buscó "compuerta" en el texto de `NOTAS04` (págs. 2 a 14) y no aparece. No se revisó el módulo 05 para ubicar la definición.
[^78]: `solExAC202507.pdf` (2025), pregunta 3; `solExAC202212.pdf` (2022), pregunta 4; `solExArqComp20111223.pdf` (2011), problema 1, pregunta 1; todos en `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/`. En esta edición no se dan las respuestas: quedan para Practicar.
# Capítulo 8 · Simplificar con álgebra

## Por qué simplificar

La suma de productos canónicos del capítulo 6 representa cualquier función, pero no asegura que la expresión sea la más simple posible. Las Notas aclaran que eso no es un capricho: que una expresión sea lo más simple posible es de fundamental importancia en la construcción práctica de circuitos lógicos, porque una expresión más corta gasta menos circuitos.[^79]

> **Idea clave:** simplificar una expresión es encontrar otra que valga lo mismo con menos términos y menos variables. Se usa el álgebra: transformaciones que no cambian la función, como las propiedades del capítulo 3.

El método algebraico consiste en aplicar, con más o menos ingenio, esas transformaciones para lograr expresiones más sencillas. Las Notas dicen que no es un método sistemático, pero que es la base de los métodos sistemáticos.[^80]

## Las cinco propiedades para simplificar

Las Notas resumen cinco propiedades útiles para esta tarea. En ellas `f` y `g` son expresiones cualesquiera.[^81]

> **Figura:** propiedades para simplificar, de las Notas

| N.º | Propiedad | Qué dice |
|---|---|---|
| 1 | `f·f' = 0` | axioma 6 |
| 2 | `f + f' = 1` | axioma 6 |
| 3 | `g·f + g'·f = f` | si dos términos solo difieren en una variable, la variable desaparece |
| 4 | `g·f + f = f` | absorción (capítulo 3) |
| 5 | `f + f'·g = f + g` | variante de la absorción (capítulo 3) |

La propiedad 3 es la más importante del módulo. Las Notas dicen que los métodos sistemáticos se basan en ella, y es la que Karnaugh vuelve mecánica (capítulo 9). Las cinco se comprobaron en el modelo binario.[^82]

> **Control:** ¿qué le pasa a la variable `g` en la propiedad 3? Desaparece: `g·f + g'·f = f`. Se la puede sacar porque aparece una vez directa y otra complementada, con el mismo `f` acompañando.

## Primer ejemplo: `f1`

El primer ejemplo de las Notas es `f1 = a'bc + a'bc' + abc'`. Se aplica la propiedad 3 a los dos primeros términos y a los dos últimos, y queda `f1 = a'b + bc'`.[^83]

> **Figura:** `f1` paso a paso

| Paso | Expresión | Por |
|---|---|---|
| 0 | `a'bc + a'bc' + abc'` | la función dada |
| 1 | `(a'bc + a'bc') + (a'bc' + abc')` | se usa dos veces el término del medio, `a'bc'`, porque `x = x + x` (idempotencia; paso de esta edición) |
| 2 | `a'b + bc'` | propiedad 3 en cada paréntesis: con `f = a'b` y `g = c`, y con `f = bc'` y `g = a` |

La verificación del módulo comprueba que las dos expresiones valen lo mismo y que `a'b + bc'` es un mínimo.

## Segundo ejemplo: `f2`

El segundo ejemplo es `f2 = a'b'c + ab'c + ab'c' + a'bc`. Es el que muestra que el método tiene sus riesgos. Las Notas lo resuelven de una manera, con esta cadena de pasos.[^84]

> **Figura:** `f2` paso a paso, primer camino (el de las Notas)

| Paso | Expresión | Por |
|---|---|---|
| 0 | `a'b'c + ab'c + ab'c' + a'bc` | la función dada |
| 1 | `b'c + ab'c' + a'bc` | propiedad 3 a los dos primeros términos |
| 2 | `b'(c + ac') + a'bc` | propiedad distributiva (se saca `b'` de los dos primeros) |
| 3 | `b'(c + a) + a'bc` | propiedad 5 al paréntesis |
| 4 | `c(b' + a'b) + ab'` | distributiva aplicada dos veces |
| 5 | `c(a' + b') + ab'` | propiedad 5 al paréntesis |
| 6 | `ab' + a'c + b'c` | distributiva (este último paso no está escrito en las Notas, que dan directamente el resultado) |

Los pasos 1 a 5 son los de las Notas; el 6 es el resultado al que llegan. Los seis se comprobaron uno por uno. Dan `f2 = ab' + a'c + b'c`. Las Notas dicen enseguida que esta no es la expresión más reducida, y muestran qué hubiera pasado con otra elección de términos: aplicar la propiedad 3 al primer y cuarto términos de la función dada, y al segundo y tercero.

> **Figura:** `f2`, segundo camino

| Paso | Expresión | Por |
|---|---|---|
| 0 | `a'b'c + ab'c + ab'c' + a'bc` | la función dada |
| 1 | `a'c + ab'` | propiedad 3 al primero con el cuarto (`a'b'c + a'bc = a'c`) y al segundo con el tercero (`ab'c + ab'c' = ab'`) |

```bool
f2 = ab' + a'c + b'c      (primer camino: 3 términos, 6 literales)
f2 = a'c + ab'            (segundo camino: 2 términos, 4 literales)
```

Las dos expresiones valen lo mismo, porque salen de transformaciones válidas. La segunda es más corta, y la verificación del módulo confirma que es la única mínima: el término `b'c` sobra, es el consenso de los otros dos.[^85]

## El método no asegura un mínimo

Las Notas lo dicen sin vueltas: el procedimiento descrito no asegura reducir la expresión a un mínimo, porque depende de cómo se elijan las propiedades a aplicar y los términos sobre los que se aplican.[^86]

> **El docente:** "El tema con los métodos algebraicos es que no me aseguran un resultado óptimo." — Clase 05 (2022)[^87]

El docente remarca la causa con el ejemplo que hizo en clase: empezó mirando el primer término con el segundo y llegó a algo muy distinto que mirando el primero con el último. Los dos resultados son la misma función, pero la segunda elección es la que conviene.[^88]

> **Ojo:** en `f2`, el camino largo hace todo bien y no avisa que sobra un término. Terminar de simplificar no prueba que llegaste al mínimo. Mientras no tengas un método que lo garantice, probá con otra elección de pares antes de dar el resultado por final.

## Paso a paso: cómo encararlo

Es lo que hacen las Notas en `f1` y `f2`.

> **Paso a paso:** simplificar una suma de productos canónicos con álgebra
>
> 1. Partí de la suma de productos canónicos (capítulo 6).
> 2. Buscá pares de términos que solo difieran en una variable, que aparece directa en uno y complementada en el otro. Aplicá la propiedad 3: esa variable desaparece.
> 3. Si queda algo que se pueda factorizar, sacá el factor común (distributiva) y mirá si algún paréntesis cumple la propiedad 5 o la 4.
> 4. Probá con otra elección de pares, como en el segundo camino de `f2`, y quedate con la expresión más corta.
> 5. Si el problema es grande, o querés una forma de saber que llegaste al mínimo, pasá a Karnaugh (capítulo 9).

Los métodos sistemáticos que menciona el docente son dos, uno numérico (Quine-McCluskey) y otro gráfico (Karnaugh).[^89] En el curso se ve el gráfico, porque se puede hacer en papel en las clases, los prácticos y los exámenes.

> **Preguntado en:** Examen julio 2017, Pregunta 1. Examen febrero 2024, Pregunta 2.[^90]

[^79]: `NOTAS04` pág. 10, sec. 4.10: "El hecho que la expresión de una función sea lo más simple posible no es algo trivial o caprichoso, es de fundamental importancia en la construcción práctica de circuitos lógicos". El docente lo traduce a costo: la expresión más chica "me va a gastar menos llaves, me va a gastar menos circuitos" (Clase 05 (2022) p017, `01:21:11 – 01:26:15`).
[^80]: `NOTAS04` pág. 10, sec. 4.10.1: "Por supuesto que este no es un método sistemático, pero es la base, al fin, de los métodos sistemáticos."
[^81]: `NOTAS04` pág. 11, sec. 4.10.1 (barras leídas de la imagen de la página): propiedades 1 a 5.
[^82]: `NOTAS04` pág. 11, sec. 4.10.2: "Los modelos sistemáticos se basan en la propiedad 3". En `VERIF04`: "propiedad 3: g f+g' f = f", "propiedad 4: g f+f = f", "propiedad 5: f+f' g = f+g". Las propiedades 1 y 2 son el axioma 6 (`NOTAS04` pág. 3).
[^83]: `NOTAS04` pág. 11, ejemplo a). La verificación `VERIF04`: "f1: a'bc+a'bc'+abc' = a'b+bc'" y "f1: a'b + bc' es mínimo".
[^84]: `NOTAS04` pág. 11, ejemplo b) (barras leídas de la imagen de la página), con las justificaciones "(por la propiedad distributiva)", "(por la propiedad 5 al paréntesis)", "(por distributiva aplicada dos veces)", "(por propiedad 5 al paréntesis)". Cada paso comprobado en `VERIF04`: "f2 paso 1" a "f2 paso 6".
[^85]: `NOTAS04` pág. 11: "la expresión más reducida". `VERIF04`: "f2 (pág. 11 y pág. 13): a'c + ab' es mínimo · mínimos: a'c + ab'" y "f2 tiene un único mínimo; b'c sobra (es el consenso)". El conteo de términos y de literales es de esta edición, a partir de las dos expresiones.
[^86]: `NOTAS04` pág. 11, sec. 4.10.1: "el procedimiento descrito no asegura reducir la expresión a un mínimo ya que depende de como se elijan las propiedades a aplicar y los términos sobre los que se aplican".
[^87]: Clase 05 (2022) p021 (`01:41:27 – 01:46:31`), `Material_Curso/OpenFING/Teorico_2022/2022_clase_05_algebra_de_boole.md`.
[^88]: Clase 05 (2022) p021 (`01:41:27 – 01:46:31`): "yo arranqué mirando el primero y el segundo y me dio muy distinto de haber mirado el primero y el último".
[^89]: Clase 05 (2022) p022 (`01:46:31 – 01:51:31`) y `NOTAS04` pág. 11, sec. 4.10.2.
[^90]: `solExAC201707.pdf` (2017), pregunta 1, y `solExAC202402.pdf` (2024), pregunta 2, en `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/`. En esta edición no se dan las respuestas: quedan para Practicar.
# Capítulo 9 · Mapas de Karnaugh

## Por qué un método gráfico

Simplificar con álgebra funciona, pero depende de la suerte. Las Notas lo muestran con `f2` (capítulo 8): aplicando las propiedades en un orden se llega a `ab' + a'c + b'c`, y aplicándolas en otro orden se llega a `a'c + ab'`, que es más corta. La conclusión de las Notas es que el procedimiento algebraico no asegura llegar a un mínimo: depende de qué propiedades se elijan y sobre qué términos.[^91]

Los métodos sistemáticos se apoyan en una sola propiedad, la 3 de las Notas (capítulo 8), y la vuelven mecánica. El de Karnaugh es el gráfico.[^92]

```bool
g·f + g'·f = f        (propiedad 3)
```

> **Idea clave:** el mapa de Karnaugh es una tabla de verdad acomodada de manera que las celdas que se pueden juntar con la propiedad 3 quedan una al lado de la otra. Simplificar pasa a ser encontrar rectángulos.

Una advertencia de notación. Las Notas escriben el complemento con una barra encima, y el Práctico 3 con apóstrofo: "a' representa el complemento de a".[^93] En este capítulo se usa la barra, que es la de las Notas. En las letras del Práctico 3 y de los talleres vas a ver el apóstrofo.

## La cuadrícula y el orden de Gray

Cada celda del mapa corresponde a un producto canónico, o sea a una fila de la tabla de verdad. Las celdas se ordenan de modo que al pasar a cualquiera de sus vecinas cambie el valor de una sola variable. Por eso las columnas de las plantillas de las Notas van `00 01 11 10` y no `00 01 10 11`: es el código de Gray, en el que dos valores sucesivos difieren en un solo bit.[^94]

Las Notas dan tres plantillas: 3, 4 y 5 variables. La de 3 variables tiene las columnas `ab` y las filas `c`.

<!-- ilustracion: karnaugh vars=abc filas=c cols=ab m= -->

> **Figura:** plantilla de 3 variables, filas `c` y columnas `ab`

| c\ab | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 0 | | | | |
| 1 | | | | |

La de 4 variables agrega la variable `d` a las filas.

<!-- ilustracion: karnaugh vars=abcd filas=cd cols=ab m= -->

> **Figura:** plantilla de 4 variables, filas `cd` y columnas `ab`

| cd\ab | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 | | | | |
| 01 | | | | |
| 11 | | | | |
| 10 | | | | |

La de 5 variables son dos mapas de 4 variables, uno para `e = 0` y otro para `e = 1`.[^95]

<!-- ilustracion: karnaugh vars=abcde filas=cd cols=ab mapa=e m= -->

> **Figura:** plantilla de 5 variables, dos mapas según el valor de `e`

| e = 0: cd\ab | 00 | 01 | 11 | 10 | e = 1: cd\ab | 00 | 01 | 11 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| 00 | | | | | 00 | | | | |
| 01 | | | | | 01 | | | | |
| 11 | | | | | 11 | | | | |
| 10 | | | | | 10 | | | | |

> **Ojo:** el mapa es circular. Las celdas de un borde son vecinas de las del borde opuesto, así que `00` y `10` son adyacentes aunque estén en puntas distintas del dibujo.[^96]

## Cómo se lee una celda

En los mapas de este capítulo cada celda lleva en la esquina su número. Es el valor de `abcd` leído como un número binario, con `a` como bit más significativo. Es la misma numeración de la notación Σ que usan las Notas para las tablas de verdad (capítulo 5), por ejemplo `f = Σ(1,4,5,7)`.[^97]

<!-- ilustracion: karnaugh vars=abcd filas=cd cols=ab m= -->

> **Figura:** número de cada celda en el mapa de 4 variables (`abcd` en binario)

| cd\ab | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 | 0 | 4 | 12 | 8 |
| 01 | 1 | 5 | 13 | 9 |
| 11 | 3 | 7 | 15 | 11 |
| 10 | 2 | 6 | 14 | 10 |

Para ubicar, por ejemplo, la celda 13: `13 = 1101`, o sea `a=1, b=1, c=0, d=1`. La columna `ab = 11` y la fila `cd = 01` se cruzan en ese lugar. En un mapa de 5 variables se usa lo mismo, con `a` como bit más significativo y `e` como menos significativo.

> **Control:** ¿dónde cae la celda 6 de un mapa de 4 variables? Tiene que quedar en la columna `01` y la fila `10`.

## Las reglas para agrupar

Se marca con un 1 cada celda donde la función vale 1 y se agrupan los unos. Las reglas, según las Notas, son estas:[^98]

- Cada rectángulo tiene que tener unos en todas sus celdas.
- La cantidad de celdas de un rectángulo es una potencia de 2: 1, 2, 4, 8, 16.
- Los rectángulos deben ser lo más grandes posible.
- Hay que cubrir todos los unos, con la menor cantidad de rectángulos.
- Un uno puede quedar en más de un rectángulo.

El docente lo resume en el mismo orden en que hay que trabajar: primero los más grandes, después los más chicos, y al final se cuenta cuántos hacen falta.

> **El docente:** "Los rectángulos más grandes y más pequeños. O sea, de más grandes a más pequeños. ¿Y qué cantidad? La mínima." — Clase 06 (2022)[^99]

La última regla de la lista (un uno en más de un rectángulo) no está dicha como regla en esa página de las Notas. Se ve en los ejemplos: en `f3` la celda 5 está en los dos rectángulos.

## Del rectángulo al término

Cada rectángulo se convierte en un producto: el de las variables que no cambian dentro de él, directas si valen 1 y complementadas si valen 0.[^100]

> **El docente:** "Cada rectángulo tiene asociado un término que consiste en las variables que no cambian en el rectángulo, porque las que cambian quedan eliminadas por la regla 3." — Clase 05 (2022)[^101]

Se ve con el primer ejemplo de las Notas, `f3`, que tiene unos en las celdas 0, 1, 4, 5 y 13.

<!-- ilustracion: karnaugh vars=abcd filas=cd cols=ab m=0,1,4,5,13 g=a'c';bc'd -->

> **Figura:** mapa de `f3`, con sus dos rectángulos

| cd\ab | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 | 1 | 1 | | |
| 01 | 1 | 1 | 1 | |
| 11 | | | | |
| 10 | | | | |

> **Paso a paso:** de los unos a la expresión mínima, con `f3`
>
> 1. Marcá un 1 en cada celda donde la función vale 1: 0, 1, 4, 5 y 13.
> 2. Buscá el rectángulo más grande de unos. Hay uno de 4 celdas: 0, 1, 4 y 5.
> 3. En ese rectángulo cambian `b` (columnas 00 y 01) y `d` (filas 00 y 01). No cambian `a` ni `c`: valen 0 en las cuatro celdas. El término es `a'c'`.
> 4. Queda sin cubrir la celda 13. Se agrupa con la 5, que es su vecina: rectángulo de 2 celdas.
> 5. En el rectángulo 5–13 no cambian `b = 1`, `c = 0` y `d = 1`. El término es `bc'd`.
> 6. Sumá los términos: `f3 = a'c' + bc'd`.

En el paso 3, las variables que cambian, `b` y `d`, son las que "quedan eliminadas por la regla 3". Las Notas dan este resultado, y la verificación del módulo confirma que `a'c' + bc'd` es una expresión mínima y que es la única.[^102]

> **Idea clave:** el rectángulo de 4 celdas da el término `a'c'`, con dos variables: se perdieron dos de las cuatro. Un rectángulo de `2ᵏ` celdas elimina `k` variables.

## Un segundo ejemplo: dos mínimos

`f4` tiene unos en las celdas 0, 1, 5, 8, 10, 12 y 14. Con la regla de los rectángulos más grandes salen tres, y las Notas dan `f4 = ad' + a'b'c' + a'c'd`.[^103]

<!-- ilustracion: karnaugh vars=abcd filas=cd cols=ab m=0,1,5,8,10,12,14 g=ad';a'b'c';a'c'd -->

> **Figura:** mapa de `f4` con la solución de las Notas

| cd\ab | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 | 1 | | 1 | 1 |
| 01 | 1 | 1 | | |
| 11 | | | | |
| 10 | | | 1 | 1 |

El rectángulo de 4 celdas `ad'` (celdas 8, 10, 12 y 14) usa el borde del mapa, que es circular: las celdas de la fila `cd = 10` y las de la fila `cd = 00` son vecinas. Los otros dos son de 2 celdas: `a'b'c'` (celdas 0 y 1) y `a'c'd` (celdas 1 y 5).

Pero la celda 0 también se puede agrupar con la 8, que es su vecina por el borde. Eso da otra cobertura, igual de corta.

<!-- ilustracion: karnaugh vars=abcd filas=cd cols=ab m=0,1,5,8,10,12,14 g=ad';b'c'd';a'c'd -->

> **Figura:** el mismo mapa de `f4` con otra cobertura

| cd\ab | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 | 1 | | 1 | 1 |
| 01 | 1 | 1 | | |
| 11 | | | | |
| 10 | | | 1 | 1 |

```bool
f4 = ad' + a'b'c' + a'c'd      (la de las Notas)
f4 = ad' + b'c'd' + a'c'd      (la otra)
```

> **Ojo:** el mínimo en dos niveles no es único. Para `f4` hay dos sumas de productos con tres términos y la misma cantidad de literales, y las Notas muestran una sola.[^104] Si tu resultado no es igual al de la solución, comparalo antes de pensar que está mal: puede ser el otro mínimo. Eso es justo lo que pide el Práctico 3, ejercicio 6: "Mostrar con un ejemplo que el mínimo en dos niveles no es único", con la sugerencia de usar mapas de Karnaugh.[^105]

## Álgebra contra mapa: `f2`

`f2` es la función que en el álgebra (capítulo 8) dio dos resultados distintos. Escrita como suma de productos canónicos es `a'b'c + ab'c + ab'c' + a'bc`, o sea los unos en 1, 3, 4 y 5.

<!-- ilustracion: karnaugh vars=abc filas=c cols=ab m=1,3,4,5 g=a'c;ab' -->

> **Figura:** mapa de `f2` con los rectángulos `a'c` y `ab'`

| c\ab | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 0 | | | | 1 |
| 1 | 1 | 1 | | 1 |

Los dos rectángulos son `a'c` (celdas 1 y 3) y `ab'` (celdas 4 y 5), y dan `f2 = a'c + ab'`. Coincide con la expresión más reducida del método algebraico.[^106]

El término `b'c` que había aparecido en el álgebra correspondería al rectángulo de las celdas 1 y 5, los dos extremos de la fila `c = 1`, unidos por el borde. Con el mapa se ve que sobra: las otras dos agrupaciones ya cubren todos los unos.[^106]

> **Idea clave:** el álgebra puede dejar términos de más sin que te des cuenta. En el mapa se ve a simple vista: un rectángulo que cubre solo unos ya cubiertos por otros es innecesario.

## Cinco variables

Con 5 variables hay dos mapas. En la figura de las Notas se separan por el valor de `a` y cada uno lleva las filas `bc` y las columnas `de`.[^107] Dos celdas en la misma posición de los dos mapas son vecinas: difieren solo en `a`. Es como si un mapa estuviera apilado sobre el otro.

<!-- ilustracion: karnaugh vars=abcde filas=bc cols=de mapa=a m=2,3,5,7,11,13,17,19,23,29,31 g=b'de;ab'c'e;abce;a'c'de;a'cd'e;a'b'c'd -->

> **Figura:** mapa de 5 variables de las Notas, con sus 6 rectángulos

| a = 0: bc\de | 00 | 01 | 11 | 10 | a = 1: bc\de | 00 | 01 | 11 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| 00 | | | 1 | 1 | 00 | | 1 | 1 | |
| 01 | | 1 | 1 | | 01 | | | 1 | |
| 11 | | 1 | | | 11 | | 1 | 1 | |
| 10 | | | 1 | | 10 | | | | |

Un caso que muestra la adyacencia entre mapas es `b'de`. Cubre las celdas 3 y 7 del mapa `a = 0` y las celdas 19 y 23 del mapa `a = 1`: ocupa las mismas posiciones en los dos, así que `a` cambia y queda eliminada. También se elimina `c`, que cambia entre las filas `bc = 00` y `bc = 01`.

La expresión de las Notas es:

```bool
f = b'de + ab'c'e + abce + a'c'de + a'cd'e + a'b'c'd
```

La verificación del módulo confirma que cubre exactamente los unos del mapa y que es un mínimo: 6 términos y 23 literales, igual que el mínimo calculado.[^108]

> **Ojo:** en 5 variables es fácil olvidarse de mirar el otro mapa. Antes de dar un rectángulo por terminado, fijate si las mismas celdas del otro mapa también tienen unos.

## Por qué da un mínimo en dos niveles

Esto es lo que piden los objetivos del curso: "Describir el método de Karnaugh y fundamentar por qué logra hallar un mínimo en dos niveles" [Comprender].[^109] Las Notas no la escriben como demostración; esta es la explicación de este material, armada con lo que dicen las Notas en las págs. 11 a 13. Son tres pasos encadenados.

1. Dos celdas vecinas difieren en una sola variable, `x`. La propiedad 3 las junta: `g·x + g·x' = g`. La variable `x` desaparece.
2. Un rectángulo de `2ᵏ` celdas se obtiene aplicando eso `k` veces y elimina `k` variables. Cuanto más grande el rectángulo, menos literales tiene su término.
3. Pedir los rectángulos más grandes y la menor cantidad de ellos busca la suma de productos con menos términos y menos literales.

"Dos niveles" quiere decir que una entrada atraviesa a lo sumo dos compuertas: una AND y una OR. Es lo que da una suma de productos.

> **El docente:** "Dos niveles significa... Son las compuertas que cualquier entrada debe recorrer para llegar a incidir en la salida." — Clase 06 (2022)[^110]

Sobre qué es mínimo, el docente es cuidadoso: Karnaugh y Quine-McCluskey encuentran expresiones mínimas en dos niveles, como suma de productos.[^111] Eso no dice nada sobre la cantidad total de compuertas de un circuito.

> **Preguntado en:** Práctico 3, pregunta teórica (e): "¿Es verdadera la siguiente afirmación? 'El método de Karnaugh asegura que la función resultante tiene una cantidad mínima de compuertas básicas'. Justifique."[^112]

> **Control:** ¿qué dice la frase del docente sobre el circuito mínimo en dos niveles y la cantidad de hardware? Usala para armar la justificación de (e).

> **El docente:** "En un rato vamos a ver que no siempre el circuito mínimo en dos niveles es mínimo, en el sentido de la cantidad de hardware que utiliza." — Clase 06 (2022)[^113]

## Agrupar ceros

Las Notas trabajan siempre agrupando unos. El Taller 3 (2026), Parte A, ejercicio 2, pide discutir una forma análoga que agrupe ceros, qué criterio se usa para armar la función resultante, y verificar los criterios con una función dada.[^114] En este capítulo no se desarrolla: la teoría de ese método no está en las Notas. Se trabaja en Practicar.

## Probá vos

> **Probá vos:** Taller 3 (2026), Parte A, ejercicio 1: "Indique el diagrama de Karnaugh correspondiente a la función `f(x, y, z) = x + z`." Usá el orden de variables `x y z`. Solución en Practicar.[^115]

> **Control:** los unos están en las celdas 1, 3, 4, 5, 6 y 7. Solución (c) propia, verificada: la función vale 1 siempre que `x = 1` o `z = 1`, o sea en todas las celdas salvo 0 y 2.

> **Probá vos:** Práctico 3 (2025), ejercicio 14 a): minimizá `f(a, b, c, d, e) = Σ(0, 1, 4, 5, 16, 17, 20, 21)` con Karnaugh. Pista: ubicá los 8 unos en los dos mapas y fijate si ocupan las mismas posiciones. Solución en Practicar.[^116]

> **Control:** un único rectángulo de 8 celdas con `b = 0` y `d = 0`. Solución (c) propia, verificada: `f = b'd'`.

> **Para profundizar:** los ejercicios 14 b) a e) del Práctico 3 son del mismo tipo y llegan hasta 17 minterms. El ejercicio 14 c) está dado como `Π(...)`: pasalo a los unos de la función antes de armar el mapa, como en el ejercicio 3 c) (capítulo 6).

[^91]: `NOTAS04` pág. 11, sec. 4.10.1 (`Material_Curso/Temario/04_Algebra_de_Bool/Notas_04_Algebra_de_Boole_2026_v4.4.pdf`): "el procedimiento descrito no asegura reducir la expresión a un mínimo". Pasos de `f2` comprobados en `VERIF04` (`Proyecto/Verificaciones/04_Algebra_de_Boole/verif_04_salida.txt`): "f2 paso 1" a "f2 paso 6" y "f2 tiene un único mínimo; b'c sobra (es el consenso)".
[^92]: `NOTAS04` pág. 11, sec. 4.10.2: "Los modelos sistemáticos se basan en la propiedad 3". Propiedad 3 comprobada en `VERIF04`: "propiedad 3: g f+g' f = f".
[^93]: `Practico03.pdf` pág. 1, "Notas" (`Material_Curso/Temario/05_Circuitos_Combinatorios/`): "a’ representa el complemento de a". `NOTAS04`: complemento con barra encima.
[^94]: `NOTAS04` pág. 12, sec. 4.10.3 y nota al pie 1 (código de Gray).
[^95]: `NOTAS04` pág. 12, sec. 4.10.3, plantillas de 3, 4 y 5 variables.
[^96]: `NOTAS04` pág. 12, nota sobre el diagrama circular.
[^97]: `NOTAS04` pág. 8, tabla con `f = Σ(1,4,5,7)`, comprobada en `VERIF04` ("tabla pág. 8"). La correspondencia entre número de celda y `abcd` en binario es la de la notación Σ; la numeración de las figuras la calcula el generador de mapas del repo.
[^98]: `NOTAS04` pág. 12, sec. 4.10.3: rectángulos "con todos 1 en su interior", la cantidad total de rectángulos "la menor posible" y "la cantidad de elementos agrupados debe ser una potencia de 2". La regla de que un uno puede quedar en más de un rectángulo no está dicha en el texto: se ve en los ejemplos de la pág. 13 (celda 5 de `f3`, celda 1 de `f4`).
[^99]: Clase 06 (2022) p018 (`01:25:46 – 01:30:42`), `Material_Curso/OpenFING/Teorico_2022/2022_clase_06_circuitos_combinatorios_1.md`.
[^100]: `NOTAS04` pág. 13: "el producto de las variables (simples o complementadas) cuyo valor no cambia en él".
[^101]: Clase 05 (2022) p024 (`01:56:42 – 02:01:40`), `Material_Curso/OpenFING/Teorico_2022/2022_clase_05_algebra_de_boole.md`.
[^102]: `NOTAS04` pág. 13, ejemplo 1 (`f3 = a'c' + bc'd`). `VERIF04`: "f3: celdas marcadas = {0,1,4,5,13}" y "f3: a'c' + bc'd es mínimo · mínimos: bc'd + a'c'".
[^103]: `NOTAS04` pág. 13, ejemplo 2 (`f4 = ad' + a'b'c' + a'c'd`).
[^104]: `VERIF04`: "f4: ad' + a'b'c' + a'c'd es mínimo · mínimos: b'c'd' + a'c'd + ad' | a'c'd + a'b'c' + ad'". La segunda cobertura no figura en las Notas.
[^105]: `Practico03.pdf` pág. 2, ejercicio 6. Acá se usa `f4` solo como ejemplo de que hay dos mínimos; el ejercicio es del Práctico y su solución está en Practicar, no en este capítulo.
[^106]: `NOTAS04` pág. 11 (`f2 = ab' + a'c + b'c` y luego `f2 = a'c + ab'` como "la expresión más reducida") y pág. 13 (mapa de `f2`; el término `b'c` "corresponde al rectángulo formado por los dos extremos inferiores del diagrama"). `VERIF04`: "f2 = Σ(1,3,4,5) (coincide con el mapa de la pág. 13)" y "f2 tiene un único mínimo".
[^107]: `NOTAS04` pág. 14, mapa de 5 variables. Disposición dividida por `a`, filas `bc` y columnas `de`, tal como están en la fuente.
[^108]: `VERIF04`: "5 variables: la expresión de las Notas cubre el mapa", "el mínimo tiene 6 términos, como el de las Notas" y "mismo número de literales (23)".
[^109]: `ObjetivosdeaprendizajeArquitectura2026.pdf` pág. 2 (`Material_Curso/General/`), bloque "Álgebra de Boole y Circuitos Combinatorios", nivel Familiaridad.
[^110]: Clase 06 (2022) p016 (`01:15:44 – 01:20:44`), `2022_clase_06_circuitos_combinatorios_1.md`.
[^111]: Clase 05 (2022) p024 (`01:56:42 – 02:01:40`): "El método de Carnot, así como el de Quinn McCloskey, encuentran expresiones mínimas en lo que se llama dos niveles".
[^112]: `Practico03.pdf` pág. 1, preguntas teóricas, inciso (e). En este capítulo no se da la respuesta: queda para Practicar.
[^113]: Clase 06 (2022) p016 (`01:15:44 – 01:20:44`).
[^114]: `taller03.pdf` (Curso 2026), Parte A, ejercicio 2 (`Material_Curso/Temario/05_Circuitos_Combinatorios/`).
[^115]: `taller03.pdf` (Curso 2026), Parte A, ejercicio 1. Solución (c) propia, verificada en `VERIF04`: "Ej. 1: x + z vale 1 en 1,3,4,5,6,7 (orden x y z)".
[^116]: `Practico03.pdf` (Curso 2025) pág. 3, ejercicio 14 a). Solución (c) propia, verificada en `VERIF04`: "Ej. 14 a): b'd' es mínimo · mínimos: b'd'".
# Capítulo 10 · Ficha de repaso

## Todo en una página

Esta ficha resume los capítulos 1 a 9; el origen de cada dato está en las notas de esos capítulos.[^117]

> **Figura:** axiomas de Huntington y reglas del modelo binario

| Qué | Resumen |
|---|---|
| Neutros (3) | `a + 0 = a`, `a·1 = a` |
| Conmutativos (4) | `a + b = b + a`, `ab = ba` |
| Distributivos (5) | 5a: `a + (b·c) = (a + b)·(a + c)` (la que no es del álgebra común); 5b: `a·(b + c) = ab + ac` |
| Complemento (6) | `a·a' = 0`, `a + a' = 1` |
| Modelo binario | `G = {0, 1}`; `0+0=0`, `0+1=1`, `1+0=1`, `1+1=1`; `0·0=0`, `0·1=0`, `1·0=0`, `1·1=1`; `0' = 1`, `1' = 0` |
| Precedencia | `·` antes que `+` |

> **Figura:** propiedades

| Propiedad | Forma | Dual |
|---|---|---|
| Idempotencia | `a + a = a` | `a·a = a` |
| Neutros cruzados | `a + 1 = 1` | `a·0 = 0` |
| Complemento del complemento | `a'' = a` | |
| Absorción | `a + ab = a` | `a·(a + b) = a` |
| Variante | `a + a'b = a + b` | `a·(a' + b) = ab` |
| De Morgan | `(a + b)' = a'b'` | `(ab)' = a' + b'` |

La dualidad cambia `0` por `1` y `+` por `·`. Para demostrar una propiedad: un cambio por línea, cada uno justificado con un axioma o una propiedad ya demostrada.

> **Figura:** los tres modelos y las conectivas

| Álgebra | Lógico | Circuital |
|---|---|---|
| `0` | F | A (abierto) |
| `1` | V | C (cerrado) |
| `+` (OR) | o | paralelo |
| `·` (AND) | y | serie |

| Conectiva | Columna (`00`, `01`, `10`, `11`) | Relación |
|---|---|---|
| AND | `0001` | `a·b` |
| OR | `0111` | `a + b` |
| XOR | `0110` | `a'b + ab'` |
| NAND | `1110` | complemento de AND |
| NOR | `1000` | complemento de OR |
| XNOR (Equiv.) | `1001` | complemento de XOR |

> **Figura:** formas canónicas, completos y simplificación

| Tema | Qué recordar |
|---|---|
| Suma de productos canónicos | Filas donde `F = 1`; variable simple si vale `1`, complementada si vale `0`; se suman. Notación `Σ`. |
| Producto de sumas canónicas | Filas donde `F = 0`; variable simple si vale `0`, complementada si vale `1`; se multiplican. Notación `Π`. |
| Operadores completos | Un conjunto es completo si implementa OR, AND y NOT. `{+, ·, '}` y `{OR, NOT}` lo son. |
| NAND (`#`) | NOT: `a#a`. AND: `(a#b)#(a#b)`. OR: `(a#a)#(b#b)`. |
| Propiedades para simplificar | 1: `f·f' = 0`. 2: `f + f' = 1`. 3: `g·f + g'·f = f`. 4: `g·f + f = f`. 5: `f + f'·g = f + g`. |
| Método algebraico | No asegura un mínimo. |
| Karnaugh | Celdas en orden de Gray (`00 01 11 10`), mapa circular. Rectángulos de unos, de `2ᵏ` celdas, lo más grandes posible y la menor cantidad. Un rectángulo de `2ᵏ` celdas elimina `k` variables. Cada rectángulo da un producto con las variables que no cambian. |
| Mínimo en dos niveles | No es único: `f4` tiene dos sumas de productos mínimas. |

## Errores críticos

> **Figura:** los errores que más cuestan y cómo evitarlos

| Error | Cómo evitarlo |
|---|---|
| Tratar `1 + 1` como `10` | En el álgebra de Boole `1 + 1 = 1`. La suma módulo 2 es el XOR. |
| Olvidar la distributiva 5a | `a + (b·c) = (a + b)·(a + c)` vale en el álgebra de Boole, aunque no se parezca a la del álgebra común. |
| Usar en `Π` la misma regla de variables que en `Σ` | En `Σ`, `1` es simple. En `Π`, `0` es simple. |
| Perder la barra de `a ⊕ 1` | `a ⊕ 1 = a'`, no `a`. |
| Escribir una demostración sin justificar cada línea | Cada línea lleva su axioma o propiedad entre paréntesis. |
| Probar que un conjunto es completo mostrando solo uno de los tres operadores | Hay que tener NOT, AND y OR. |
| Dar por mínima la expresión a la que llegó el álgebra | El método algebraico no asegura el mínimo: probar otra elección de pares, o pasar a Karnaugh. |
| Ordenar las columnas del mapa de Karnaugh como binario | Van `00 01 11 10`, en código de Gray. |
| Olvidar que el mapa es circular | Las celdas de un borde son vecinas de las del borde opuesto. |
| Dar una única expresión mínima sin comparar con la de la solución | El mínimo en dos niveles puede no ser único. |

> **Control:** cerrá este cuadernillo y contestá por escrito las preguntas teóricas (a) a (e) del Práctico 3, sin mirar. Después comparalas con las respuestas de Practicar. Si una no sale, volvé al capítulo que corresponde y repetila más tarde.

## Qué sigue

El siguiente módulo es el 05, Circuitos combinatorios. Ahí lo que acá se escribió como expresión se construye con compuertas, y se trabajan los bloques que piden el Práctico 3 (ejercicios 8, 9 y 11 a 13) y la Parte B del Taller 3, como el decodificador y el multiplexor.[^118]

[^117]: Capítulos 1 a 9 de este cuadernillo, con sus fuentes (`NOTAS04`, Clase 05 y Clase 06 de 2022, Práctico 3, Taller 3 y pruebas anteriores) y `Proyecto/Verificaciones/04_Algebra_de_Boole/verif_04_salida.txt`.
[^118]: `Practico03.pdf` (Curso 2025), ejercicios 8, 9 y 11 a 13, y `taller03.pdf` (Curso 2026), Parte B (`Material_Curso/Temario/05_Circuitos_Combinatorios/`). Las Notas de ese módulo: `Notas_05_Circuitos_Combinatorios_2026_v5.1.pdf`, en la misma carpeta.
