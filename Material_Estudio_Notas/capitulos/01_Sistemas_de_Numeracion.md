# Sistemas de numeración {#nota-01}

<!-- Fuente: Material_Curso/Temario/01_Sistemas_de_Numeracion/Notas_01_Sistemas_de_Numeracion_2026_v4.6.pdf -->

<!-- Nota 01, p. 1 (portada) -->

::: portada
Departamento de Arquitectura Instituto de Computación

Universidad de la República

Montevideo - Uruguay

**Notas de Teórico**

**Sistemas de Numeración**

**Arquitectura de Computadoras**

(Versión 4.6 - 2026)

:::

<!-- Nota 01, p. 2 -->

## 1 SISTEMAS DE NUMERACIÓN

### 1.1 Introducción

En este capítulo expondremos brevemente (a modo de repaso) conceptos básicos sobre los sistemas de numeración.

No por sencillo el tema deja de ser importante pues nos permite comenzar a acostumbrarnos a los sistemas de numeración utilizados en computación, especialmente el binario y el hexadecimal, tarea no trivial si tenemos en cuenta el "lastre" que significan años y años de práctica con el sistema decimal exclusivamente.

Podemos entender un sistema de numeración como un conjunto de símbolos y un conjunto de reglas de combinación de dichos símbolos que permiten representar los números enteros y/o fraccionarios.

Dentro de los sistemas de numeración posibles un conjunto importante, y destacado, es el constituido por los sistemas de numeración posicionales.

### 1.2 Sistemas Posicionales

En estos sistemas la representación de un número se realiza mediante un conjunto de símbolos y su posición relativa dentro de una expresión (una “tira” de símbolos).

Como ejemplo de un sistema posicional podemos citar al Romano, en el cual es claro que la posición relativa de los símbolos influye en la representación. Ej.: VI corresponde al 6 y IV al 4.

Dentro de los sistemas posicionales están incluidos los que serán objeto de nuestro estudio: los sistemas con base.

### 1.3 Sistemas con Base

En los sistemas con base un número cualquiera *N*, se representa mediante un polinomio de la forma:

*N = a*~n~*b*^n^ *+ …. + a*~0~*b*^0^ *+ a*~-1~*b*^-1^ *+ ….*

donde *a*~i~es un símbolo del sistema, al que llamamos dígito, y *b* es la base.

La base es igual a la cantidad de símbolos del sistema. Notando que los dígitos son la representación en el sistema de los números enteros menores que la base, tenemos que se cumple la condición *b* \> *a*~i~≥ 0.

La base *b* la representamos siempre, por convención, en el sistema decimal (si la representáramos en el sistema del cual es base su representación sería, naturalmente, 10).

Habitualmente la representación omite las potencias de la base y coloca una coma (o punto) para separar la parte de potencias positivas de la parte con potencias negativas, quedando:

*N = a*~n~ *a*~n-1~*….. a*~0~ *, a*~-1~ *a*~-2~*…. a*~-p~

<!-- Nota 01, p. 3 -->

*Ejemplos de sistemas de numeración:*

- *Sistema decimal*: El sistema de numeración utilizado en la vida cotidiana es el decimal, cuya base es 10, utilizando los conocidos diez símbolos 0, 1, 2, 3, 4, 5, 6, 7, 8 y 9.

- *Sistema binario*: Es el sistema de base 2 en el cual los dos símbolos utilizados son el 0 y el 1, los que reciben el nombre de bit (**b**inary dig**it**).

- *Sistema Octal*: Es el sistema de base 8 en el cual se usan los símbolos 0, 1, 2, 3, 4, 5, 6, 7.

- *Sistema Hexadecimal*: Es el sistema de base 16 en el cual se usan los símbolos 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, A, B, C, D, E, F .

La base del sistema en el que está representado un número se suele indicar con un subíndice al final del número y en los casos particulares de base 2 (binario), base 8 (octal), base 16 (hexadecimal) con un subfijo con las letras b, o (ó la letra q) y h respectivamente. En el caso de base 16 también se utiliza el prefijo 0x. Si no se indica nada se asume base 10.

Ejemplos:

1101~(2~ = 1101b = 1.2^3^ + 1.2^2^ + 0.2^1^ + 1.2^0^ = 13 (decimal)

1011.11~(2~ = 1011.11b = 1.2^3^ + 0.2^2^ + 1.2^1^ + 1.2^0^ + 1.2^-1^ + 1.2^-2^ = 11.75 (decimal)

A2F~(16~ = A2Fh = 0xA2F = 10.16^2^ + 2.16^1^ + 15.16^0^ = 2607 (decimal)

Estudiaremos a continuación los algoritmos para que, dada la representación de un número en una cierta base, podamos hallar la correspondiente representación en otra base dada.

### 1.4 Conversión de Base de Números Enteros

Dado un número *N* entero en una base B representado por

N = A~n~B^n^ + … + A~0~B^0^

se desea hallar su expresión en una base *b.*

En definitiva lo que buscamos es hallar los valores de *a*~m~ , *a*~m-1~ , . . . , *a*~0~

- *Caso* A:

Conversión de una base B a una base b usando la aritmética de la base b (muy útil para pasar de cualquier base a la base 10).

La conversión se hace a través del polinomio característico, expresando los símbolos *A*~n\ .\ .\ .~*A*~0~ y la base B en la base b y evaluando el polinomio, realizando las operaciones en la base b.

<!-- Nota 01, p. 4 -->

Ejemplo: Convertir A2Fh a decimal.

A2Fh = 10.16^2^ + 2.16^1^ + 15.16^0^ = 2607

A F

2

- *Caso* B:

Conversión de una base B a una base b usando la aritmética de la base B (muy útil para pasar de base 10 a cualquier base)

Previamente notemos que cualquier número N se puede expresar como:

![](img/01_Sistemas_de_Numeracion/n01-p004-fig-01.png){width=18%}

donde se repite la división entera entre b hasta llegar a un *N*~n~ menor que b (la próxima división daría cociente 0).

Por lo que los valores *a*~0\ .\ .\ .~*a*~n-1~ son los restos de las divisiones de *N* entre *b* realizadas en la aritmética de la base B.

![](img/01_Sistemas_de_Numeracion/n01-p004-fig-02.png){width=35%}

Ejemplo: Convertir 653 a binario.

![](img/01_Sistemas_de_Numeracion/n01-p004-fig-03.png){width=76%}

653 = 1010001101b

<!-- Nota 01, p. 5 -->

Ejemplo: Convertir 653 a base 5.

![](img/01_Sistemas_de_Numeracion/n01-p005-fig-04.png){width=39%}

653 = 10103~5~

Los ejemplos vistos son siempre de decimal a otra base; si quisiéramos pasar desde una base *b*(*b* \<\> 10) a la base B existe la posibilidad de hacer las operaciones con la base *b* o, por simplicidad, cambiar primero a base 10 y luego de esta a la base B.

### 1.5 Conversión de Números con parte Fraccionaria

Sea un número *N = N*~e~ *+ N*~f~*= a*~n~· *b*^n^*+...+**a*~1~· *b + a*~0~*+ a*~-1~· *b*^-1^ + ... donde *N*~e~ y *N*~f~ son la parte entera y la parte fraccionaria respectivamente. La parte fraccionaria sigue siempre a la parte entera en cualquier base. Por lo tanto *N*~e~ puede convertirse igual que antes y *N*~f~ se convierte por separado

Estudiaremos entonces como convertir partes fraccionarias. Sean:

*N*~f~ *= A*~-1~· *B*^-1^*+ A*~-2~· *B*^-2^ *+ ... en base B*

*N*~f~ *= a*~-1~· *b*^-1^*+ a*~-2~· *b*^-2^ *+ ... en base b*

- *Caso* A:

Conversión de base *B* a una base *b* usando la aritmética de la base *b* (muy útil para pasar de cualquier base a base 10 )

Sea N~f~ = A~-1~· B^-1^+ A~-2~· B^-2^ + ...+ A~-m~· B^-m^

lo que hago es desarrollar el polinomio equivalente.

Sea P(x) = A~-1~· x^1^+ A~-2~· x^2^ + ...+ A~-m~· x^m^

Si se calcula el valor numérico de *P(x)* para *x* = *B*^-1^usando aritmética b obtendremos el valor buscado.

Ejemplo : pasar 0.213~(8~ a base decimal

*N=*2 · 8^-1^ + 1 · 8^-2^ + 3 · 8^-3^⇒ *P(x) =* 3 · *x*^3^ *+ x*^2^ *+ 2* · *x*

A^-1^A^-2^A^-3^

x = B^-1^ = 8^-1^

<!-- Nota 01, p. 6 -->

![](img/01_Sistemas_de_Numeracion/n01-p006-fig-05.png){width=39%}

*P(x)* = 3 ∗ 0.125^3^+ 0.125^2^+ 2 ∗ 0.125 = 0.27148...

- *Caso* B:

Conversión de una base B a una base b operando con la aritmética de la B (lo que la hace muy útil para pasar de base 10 a cualquier base)

Para determinar los coeficientes *a*~-1~, *a*~-2~, etc. para la base b se observa que cada uno de tales coeficientes es, en si mismo un entero.

Primero se multiplica por b (con aritmética *B*):

*b* · *N*~f~ = *a*~-1~· *b*^-1^· b*+ a*~-2~· *b*^-2^· b*+* ...+ *a*~-3~· *b*^-3^· b = *a*~-1~*+ a*~-2~· *b*^-1^ *+* ...+ *a*~-3~· *b*^-2^

parte entera de b.Nf

En donde, la parte entera de *b* · *N*~f~ es *a*~-1~. A continuación se resta *a*~-1~ y se vuelve a multiplicar nuevamente por b: *b* (*b* · *N*~f~ - *a*~-1~) = *a*~-2~ + *a*~-3~· *b*~-1~ + ... determinando así *a*~-2~. Se sigue este proceso hasta que se obtengan tantos coeficientes como se deseen. En el siguiente procedimiento puede ocurrir que el proceso no termine.

Ejemplo: Convertir 653.61 a base 2

![](img/01_Sistemas_de_Numeracion/n01-p006-fig-06.png){width=30%}

*653 = 1010001101b* ⇒ *653.61 = 1010001101.10011...b*

### 1.6 Caso Particular bases 8 y 16

La base 8 (octal) y la base 16 (hexadecimal) tienen una íntima relación con la base 2. Puesto que 8 = 2^3^cada dígito octal corresponde a 3 dígitos binarios. El procedimiento entonces para convertir un número binario en número octal es dividir en grupos de 3 bits a partir del punto binario y asignando el dígito octal correspondiente a cada grupo.

Ejemplo: convertir 11001010011.111110011~(2~ a base 8

![](img/01_Sistemas_de_Numeracion/n01-p006-fig-07.png){width=45%}

<!-- Nota 01, p. 7 -->

La conversión de base 8 a base 2 se hace a la inversa, convirtiendo en binario cada dígito octal, así:

![](img/01_Sistemas_de_Numeracion/n01-p007-fig-08.png){width=37%}

Es importante notar los ceros a la izquierda en este proceso.

El equivalente hexadecimal de un número binario se obtiene, simplemente, dividiendo al primero en grupos de 4 bits, rellenando con ceros (a la izquierda en la parte entera y a la derecha en la parte fraccionaria).

Ejemplo :

![](img/01_Sistemas_de_Numeracion/n01-p007-fig-09.png){width=48%}

Análogamente se realiza para pasar de hexadecimal a binario.

*DB86.A3h*

*D*~16~ *= 1101*~b~

*B*~16~ *= 1011*~b~ *=\> DB86.A3h = 1101101110000110.10100011*~b~

![](img/01_Sistemas_de_Numeracion/n01-p007-fig-10.png){width=14%}

Es importante notar los ceros a la izquierda en este proceso también.

La Tabla 1 presenta la combinación binaria equivalente a cada uno de los símbolos del sistema hexadecimal.

| 0000 | 0 | 1000 | 8 |
|---|---|---|---|
| 0001 | 1 | 1001 | 9 |
| 0010 | 2 | 1010 | A |
| 0011 | 3 | 1011 | B |
| 0100 | 4 | 1100 | C |
| 0101 | 5 | 1101 | D |
| 0110 | 6 | 1110 | E |
| 0111 | 7 | 1111 | F |

**Tabla 1 - Conversión binario hexadecimal.**

