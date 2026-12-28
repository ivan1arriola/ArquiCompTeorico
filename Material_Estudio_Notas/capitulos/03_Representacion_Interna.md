# Representación interna de datos {#nota-03}

<!-- Fuente: Material_Curso/Temario/03_Representacion_interna_de_datos/Notas_03_Representacion_Interna_de_Datos_2026_v5.pdf -->

<!-- Nota 03, p. 1 (portada) -->

::: portada
Departamento de Arquitectura Instituto de Computación

Universidad de la República

Montevideo - Uruguay

**Notas de Teórico**

**Representación Interna de Datos**

**Arquitectura de Computadoras**

(Versión 5 - 2026)

:::

<!-- Nota 03, p. 2 -->

## 3 REPRESENTACIÓN INTERNA DE DATOS

### 3.1 Introducción

Como ya adelantamos en este capítulo analizaremos como se construyen las representaciones de los distintos tipos de datos en función de los códigos binarios, formados por estructuras de bits.

### 3.2 Tipo Carácter

**3.2.1 Introducción**

Comenzaremos viendo cómo se representan los caracteres mediante códigos binarios. Entendemos por caracteres los símbolos que se utilizan en el lenguaje natural escrito: letras, números, símbolos de puntuación, símbolos especiales, entre otros.

La forma en que se codifican los caracteres ha ido evolucionando con el tiempo y han existido, y existen actualmente, múltiples formas distintas de hacerlo. Los sistemas de codificación de caracteres muchas veces dependen de los idiomas y por tanto difieren según las geografías donde se apliquen y su popularidad depende en parte de la importancia geopolítica y económica de dichas regiones.

Durante los 80 y los 90 la forma más difundida de representar estos símbolos es la establecida por el denominado código **ISO-8859-1** para los idiomas de Europa Occidental. Este código fue diseñado por la International Standard Organization (ISO) en forma original como **ISO/IEC 8859-1** (que tenía menos caracteres definidos), adoptado en forma oficial por la Internet Assigned Numbers Authority (IANA, organismo que regula actualmente la actividad en internet) y fue utilizado por los sistemas operativos UNIX (o derivados). Una variante del ISO/IEC 8859-1 es el **Windows-1252**, utilizado por el sistema operativo Windows en sus primeras versiones (hasta Windows 95).

Actualmente la tendencia es hacia la utilización del Universal Character Set (UCS), que es la parte de especificación de caracteres del proyecto Unicode, el cuál se diseño para ser un estándar universal de cómo representar texto en múltiples idiomas y de múltiples tipos (ej: fórmulas matemáticas) en las computadoras. El Unicode fue adoptado por la ISO bajo la denominación ISO 10646. Existen distintos sistemas de codificación del Unicode/ISO 10646. El más difundido es el UTF-8 ya que ha sido adoptado como de soporte obligatorio en sitios y navegadores de Internet y el UTF-16 usado por las versiones actuales de Windows (de XP en adelante) en forma nativa. También existe el UTF-32. El UTF-8 es un sistema de codificación de largo variable, compatible con el **ASCII** (American Standard Code for Information Interchange), origen también del ISO-8859 y muchos otros sistemas de codificación de caracteres.

**3.2.2 Representación ASCII**

El **ASCII** es un código de 7 bits que especifica la representación de las letras y símbolos especiales usados en el idioma Inglés (más exactamente Inglés norteamericano) además de los números, y es muy similar al alfabeto número 5 del **CCITT** (Comité Consultivo Internacional sobre Telefonía y Telecomunicaciones), actualmente **ITU** (International Telecomunication Union), organismo que, entre otras funciones, establece propuestas de estandarización en materia de comunicaciones.

De los 128 valores posibles del código (7 bits) 10 se utilizan para los dígitos

<!-- Nota 03, p. 3 -->

decimales (del 30h al 39h), 26 para las letras mayúsculas (del 41h al 5Ah), 26 para letras minúsculas (del 61h al 7Ah), 34 para símbolos especiales (espacio, !, \#,\$,%,/,&,+,-,\*, etc.) y los 32 primeros se denominan genéricamente "caracteres de control" y se utilizan básicamente en la comunicación de datos y con fines de dar formato a los textos en impresoras y pantallas de video. Algunos de estos caracteres de control son:

- 00h ⇒ NUL (Null) Es la ausencia de información, se utiliza como carácter de relleno.

- 02h ⇒ STX (Start of Text) Muchos protocolos de comunicación lo utilizan para indicar el comienzo de un texto.

- 03h ⇒ ETX (End of Text) Idem para fin de texto.

- 06h ⇒ ACK (Acknowledge) Se utiliza en comunicaciones para contestar afirmativamente la recepción correcta de un mensaje.

- 15h ⇒ NAK (Negative acknowledge) Idem para recepción incorrecta.

- 0Ah ⇒ LF (Line Feed) Indica pasar a la siguiente línea (en una impresora o pantalla).

- 0Ch ⇒ FF (Form Feed) Indica pasar a página siguiente.

- 0Dh ⇒ CR (Carriage Return) Indica volver a la primera posición dentro de la línea.

- 11h ⇒ DC1 (Data Control 1) Indica dispositivo libre (disponible).

- 12h ⇒ DC2 (Data Control 2) Indica dispositivo ocupado (no disponible).

- 1Bh ⇒ ESC (Escape) Indica el comienzo de una "secuencia de escape".

La forma más habitual de representar el código ASCII, y en general todos los sistemas de codificación de caracteres, es a través de una matriz cuyas columnas están asociadas a los 3 bits más significativos (a la izquierda de la tira) del código, y sus filas a los 4 bits menos significativos (a la derecha de la tira) tal como se muestra en la siguiente tabla:

![](img/03_Representacion_Interna/n03-p003-fig-01.png){width=62%}

**Tabla 1 - Código ASCII**

Como ya hemos establecido, el ASCII codifica los caracteres utilizados para escribir textos en idioma Inglés y los signos de puntuación y símbolos especiales propios de dicha lengua. ¿Qué pasa entonces con otras lenguas como el español? Como se puede observar, la Ñ, por ejemplo, no está codificada, tampoco las letras acentuadas, así como signos de puntuación característicos de nuestro idioma como "¿" y "¡". La situación en este campo fue confusa hasta la última década del pasado siglo y existieron distintas propuestas de codificación aceptadas. Se propusieron dos mecanismos básicos para atacar el problema: uno fue modificar el ASCII de 7 bits adaptándolo a cada lengua; el otro fue utilizar un código de 8 bits, que en

<!-- Nota 03, p. 4 -->

sus primeros 128 valores coincidiera con el ASCII y los restantes utilizarlos para representar los caracteres propios de un conjunto relativamente grande de idiomas. Un ejemplo del mecanismo de modificación del ASCII es el que fue utilizado por EPSON en sus impresoras y que se convirtió en un "estándar de facto" en el mundo de las computadoras personales al ser aceptado y soportado por la casi totalidad de los otros fabricantes de impresoras. El mecanismo consiste en sustituir caracteres (en general símbolos especiales) por los caracteres que le "faltan" al ASCII para adaptarse a cada lengua en particular. Así tenemos un "ASCII español", un "ASCII francés", un "ASCII inglés (de Inglaterra)", etc.

**3.2.3 Representación IBM437**

Un ejemplo de código de 8 bits es el que utilizó por IBM en sus primeras computadoras personales, el cual puede considerarse también un "estándar de facto". Utiliza los 128 valores más altos para letras y símbolos de otros idiomas y para caracteres gráficos (que permiten dibujar recuadros y cosas similares). Posee también algunas versiones adaptadas a distintas regiones del mundo. La utilizada para la mayoría de los idiomas de Occidente es la **IBM437** (o CP437, por Code Page 437). En la tabla 2 se muestran los caracteres "agregados" al ASCII (incompleta) para esta variante.

![](img/03_Representacion_Interna/n03-p004-fig-02.png){width=99%}

<!-- Nota 03, p. 5 -->

**Tabla 2 - Código IBM437 de 8 bits (con código Unicode asociado).**

<!-- Nota 03, p. 6 -->

**3.2.4 Representación ISO-8859-1**

El código **ISO-8859-1** está representado en la tabla 3, incluyendo los caracteres agregados por la codificación **Windows-1252** (también conocida como Windows Latin-1).

![](img/03_Representacion_Interna/n03-p006-fig-03.png){width=100%}

**Tabla 3 - ISO-8859-1 (en las filas 80 y 90 están los caracteres agregados por** **Windows-1252).** **3.2.5 Representación ISO 10646**

El **ISO 10646** es un estándar de representación de caracteres propuesto por la ISO que coincide con la parte de representación de caracteres del UCS (Universal Code Character Set) del Proyecto Unicode. El **UCS** de **Unicode** pretende codificar texto (no solamente caracteres) y toda clase de símbolos dando soporte a áreas tales como las matemáticas, la lingüística y los lenguajes de programación, entre otras. Una de las ventajas de la representación Unicode es que incluye a todos los lenguajes escritos conocidos (o al menos a casi todos).

El sistema de representación de caracteres asocia a cada carácter/símbolo un “punto de código” (“code point”) es decir un valor numérico. En la página unicode.org se encuentran los “charts” que muestran la expresión gráfica de cada punto de código.

En la tabla 4 se muestran los caracteres previstos en Unicode/ISO 10646 para la lengua tibetana

<!-- Nota 03, p. 7 -->

![](img/03_Representacion_Interna/n03-p007-fig-04.png){width=87%}

**Tabla 4 - Unicode/ISO 10646 para la lengua tibetana. Nota: la tabla presenta los dígitos** **más significativos del “punto de código” en las columnas.** El UCS se definió de tal modo que los primeros 127 caracteres coinciden con los definidos en el ASCII original.

Los “puntos de código” se codifican de distintas formas. Las más utilizadas con el UTF-16 y el UTF-8.

<!-- Nota 03, p. 8 -->

El UTF-16 es un sistema de codificación de “puntos de código” del UCS de largo variable, que utiliza 2 o 4 bytes para representar los “puntos de código”. Es decir que la mínima cantidad de bits usada para representar un carácter es 16. Es el sistema utilizado por Windows en sus versiones actuales.

El UTF-8 es también un sistema de codificación de los “puntos de código” del UCS de largo variable, con la diferencia que utiliza de 1 a 6 bytes (aunque en la práctica se usa hasta 3 bytes) por lo que el mínimo requerido son 8 bits.

La siguiente tabla muestra los rangos de “puntos de código” (indicados por Uhhhhhhhh, donde hhhhhhhh son 8 dígitos hexadecimales) y su respectiva codificación según este algoritmo:

| U-00000000 – U-0000007F: | 0xxxxxxx |
|---|---|
| U-00000080 – U-000007FF: | 110xxxxx 10xxxxxx |
| U-00000800 – U-0000FFFF: | 1110xxxx 10xxxxxx 10xxxxxx |
| U-00010000 – U-001FFFFF: | 11110xxx 10xxxxxx 10xxxxxx 10xxxxxx |
| U-00200000 – U-03FFFFFF: | 111110xx 10xxxxxx 10xxxxxx 10xxxxxx 10xxxxxx |
| U-04000000 – U-7FFFFFFF: | 1111110x 10xxxxxx 10xxxxxx 10xxxxxx 10xxxxxx 10xxxxxx |

El UTF-8 tiene la interesante propiedad que los “puntos de código” correspondientes al ASCII se codifican en solo 1 byte, con lo que un texto que contenga solamente caracteres representables en ASCII tendrá la misma representación en ASCII que en UTF-8. El UTF-8 es el sistema de codificación del UCS que se está convirtiendo en el estándar universal, ya que está adoptado en forma obligatoria por los sitios y navegadores de Internet.

### 3.3 Tipo String

El tipo string es una sucesión de caracteres. Existen varias formas de representación interna. Lo principal a saber es dónde termina la sucesión.

- Una primera manera es emplear largo fijo. Esta representación es demasiado rígida.

- Una segunda manera es reservar un código especial para fin de string. Este código especial no podrá formar parte del string. Por ejemplo, el lenguaje "C" utiliza el NULL para fin de string. Cuando se utiliza combinado con codificación la codificación de los caracteres en ASCII (u otro sistema de representación de caracteres similar). Esta representación recibe el nombre de ASCIIZ.

- Una tercera manera consiste en convertir los strings en un registro donde el primer campo tiene el largo y el segundo tiene el contenido. En BASIC se pueden encontrar ejemplos de esta representación.

<!-- Nota 03, p. 9 -->

### 3.4 Tipo Natural (entero sin signo)

**3.4.1 Representación Binaria**

Los enteros sin signo (siempre positivos, incluyendo el 0) poseen la representación más simple: su código binario coincide con su expresión en base 2 restringida a un número fijo de bits. Se utilizan para contadores, direcciones, punteros y para derivar otros tipos.

Las operaciones elementales de este tipo son las cuatro usuales para los números enteros (+ - \* / ).

Por ejemplo en la suma de 2 enteros sin signo, se aplica el algoritmo usual para los números binarios. Veamos un par de casos considerando representaciones de 8 bits

Ejemplo 1:

000110000 ← bits de acarreo, carry final = 0

![](img/03_Representacion_Interna/n03-p009-fig-05.png){width=24%}

Ejemplo 2:

111110000 ← bits de acarreo, carry final = 1

```
     25   00011001
     +234   11101010
```

259 00000011 ⇒ la representación no es correcta

Los bits de carry (acarreo) de las operaciones anteriores (000110000 y 111110000) se presentan en la primera línea de la operación. Notar que si el último bit de acarreo (es el denominado bit de acarreo o ***carry*** de la operación) es 1, el código binario resultante no representa al resultado de la operación. En ese caso (carry = 1) ha sucedido un desbordamiento, lo que indica que nos hemos salido del rango de la representación.

El problema principal en esta representación, que es común a todas las basadas en un tamaño fijo de palabra, es que estamos restringidos en el tamaño y las operaciones pueden, por tanto, generar un desbordamiento (en este caso indicado por el carry en 1).

Los tamaños usuales para esta representación son: el byte (0 a 255 ), la palabra de 2 bytes (16 bits, 0 a 2^16^-1), la palabra de 4 bytes (32 bits, 0 a 2^32^-1) y, actualmente, la palabra de 8 bytes (64 bits, 0 a 2^64^-1). En general el rango de la representación para *n* bits será: 0 ≤ N ≤ 2^n^ -1

### 3.5 Tipo Entero (con signo)

**3.5.1 Representación Valor Absoluto y Signo**

Si tenemos *n* bits para representar el número, tomamos uno para el signo y el resto representa el valor absoluto del número en binario (expresión del numero en base 2).

<!-- Nota 03, p. 10 -->

![](img/03_Representacion_Interna/n03-p010-fig-06.png){width=32%}

***b***~n-1~ *= Signo.*

*b*~n-2~ *... b*~1~*b*~0~ *= Valor absoluto*

- Si ***b***~n-1~ = 1 entonces el número es negativo.

- Si ***b***~n-1~ = 0 entonces es positivo.

![](img/03_Representacion_Interna/n03-p010-fig-07.png){width=29%}

Para *n* bits el rango del número representado es:

- (2^n-1^ – 1) ≤ N ≤ 2^n-1^ - 1

En esta representación tenemos dos formas de representar el cero, 1000 y 0000 (para n=4). Esto puede verse como un inconveniente. Además las operaciones no trabajan directamente con la representación sino que deben interpretarse en base a los signos relativos.

**3.5.2 Representación Complemento a Uno**

Los números positivos se representan en binario, y los números negativos se representan como el valor absoluto complementado bit a bit.

Para *n* bits el rango del número representado es:

- (2^n-1^ – 1) ≤ N ≤ 2^n-1^ - 1

si *n = 8*

|   | msb | Lsb |
|---|---|---|
| 5 • | 0000 0101 |   |
| -5 • | 1111 1010 |   |

Ejemplo: (*n = 4*)

| -7 | 1000 |   | 0 | 0000 |
|---|---|---|---|---|
| -6 | 1001 |   | 1 | 0001 |
| -5 | 1010 |   | 2 | 0010 |
| -4 | 1011 |   | 3 | 0011 |
| -3 | 1100 |   | 4 | 0100 |
| -2 | 1101 |   | 5 | 0101 |
| -1 | 1110 |   | 6 | 0110 |
| 0 | 1111 |   | 7 | 0111 |

1 MSB (Most Significant Bit). lsb (least significant bit).

<!-- Nota 03, p. 11 -->

El orden en binario (interpretando los códigos como si fueran números en base 2, aunque no lo son) no corresponde al orden de los números que representa. Otra desventaja, es que hay dos representaciones distintas para el cero (*0000 y 1111*).

**3.5.3 Representación Desplazamiento**

La representación por desplazamiento supone un corrimiento de los valores a representar según un valor *d* (llamado desplazamiento), y posteriormente se la aplica el módulo para que se pueda almacenar en el tamaño de la representación deseada. Para el desplazamiento, se supone que el valor codificado (resultado de la operación *N + d*), es un número que para n bits es un valor entre *0* y *2*^n^*-1*, por lo que permite representar valores desde *–d* a *2*^n^*-d-1*. En general para representar *2*^n^ números diferentes, se asigna a *d* el valor *2*^n-1^, o *2*^n-1^*-1*.

*N* ⇒ *( N + d ) representado con n bits*

![](img/03_Representacion_Interna/n03-p011-fig-08.png){width=22%}

La propiedad más importante de esta representación es que los códigos conservan el orden de los números, con o sin signo. En particular, toda representación de un número negativo es menor que cualquiera de un número positivo. Otra ventaja, es que hay una sola representación para el cero. El principal inconveniente de esta representación es que los algoritmos de las operaciones usuales son más complejos.

**3.5.4 Representación Complemento a Dos**

Los números positivos se representan directamente en binario y para conseguir el código de los negativos, se complementa el valor absoluto y se los incrementa en uno.

![](img/03_Representacion_Interna/n03-p011-fig-09.png){width=42%}

Por ejemplo, para números de 8 bits se tiene:

Si *70 = 01000110*, entonces para lograr *-70* hago el complemento a uno (negación bit a bit) de esta configuración y luego le sumo uno, luego:

![](img/03_Representacion_Interna/n03-p011-fig-10.png){width=33%}

<!-- Nota 03, p. 12 -->

Las propiedades más importantes de esta representación son:

- Mantiene la suma (la suma con o sin signo es la misma operación, es decir que el algoritmo es el mismo). Es decir la suma de las representaciones da la representación de la suma de los números representados, sean estos positivos o negativos.

- Es coherente la representación del cero:

![](img/03_Representacion_Interna/n03-p012-fig-11.png){width=24%}

repr( 0 ) = repr( -0 )

- Se pierde la relación de orden. El algoritmo de comparación de A con B depende de los signos de A y de B.

- La resta se hace sumando el negativo del sustraendo, con lo que tambien se mantiene.

A - B = A + ( -B ) = A + not B + 1

Al igual que en toda representación de largo fijo las operaciones pueden generar *overflow.* Pero a diferencia del caso de la representación binaria (entero sin signo) en este caso el bit de carry no indica por sí solo esta condición. Veamos algunos ejemplos ilustrativos de los distintos casos posibles:

![](img/03_Representacion_Interna/n03-p012-fig-12.png){width=57%}

99 01100001 ⇒ representación correcta (overflow = 0)

![](img/03_Representacion_Interna/n03-p012-fig-13.png){width=57%}

3 00000011 ⇒ representación correcta (overflow = 0)

![](img/03_Representacion_Interna/n03-p012-fig-14.png){width=57%}

139 10001011 ⇒ -117 representación incorrecta (overflow = 1)

<!-- Nota 03, p. 13 -->

![](img/03_Representacion_Interna/n03-p013-fig-15.png){width=57%}

-142 01110010 ⇒ 114 representación incorrecta (overflow = 1)

En esta representación para saber si hubo *overflow* al final de la operación hay que verificar la existencia de acarreo en los dos bits más significativos. Dejamos a cargo del lector determinar la expresión lógica del *overflow* en función de dichos acarreos.

Para el caso de la multiplicación sucede algo paradójico: si bien la representación mantiene también dicha operación, la forma usual de implementar la operación no lo hace.

Veamos primero con ejemplos la primer parte de la afirmación:

![](img/03_Representacion_Interna/n03-p013-fig-16.png){width=37%}

75 01001011 ⇒ representación correcta

![](img/03_Representacion_Interna/n03-p013-fig-17.png){width=37%}

-66 10111110 ⇒ representación correcta

El problema es que la multiplicación binaria se implementa normalmente dando el resultado en el doble de bits que los operandos. Esto es: si los operandos son de ***n*** bits, el resultado de la multiplicación se calcula en ***2n*** bits. Esto es porque de otra manera rápidamente nos iríamos de representación aunque multiplicáramos operandos pequeños. Al extender el resultado de la operación a 2n bits, la propiedad de mantener la multiplicación deja de ser cumplida por la representación complemento a 2. De allí es que se diga habitualmente que la representación complemento a 2 mantiene la suma pero no la multiplicación (aunque estrictamente no sea correcta la afirmación).

De hecho la propiedad del mantenimiento de ambas operaciones (suma y multiplicación) se desprende del hecho que en el fondo la aritmética de la representación de complemento a 2 tiene un vínculo muy estrecho con la aritmética del módulo. Veamos este punto. Primero observemos que para n bits, el complemento a 1 de un numero cumple con:

<!-- Nota 03, p. 14 -->

N + N = 2^n^- 1

Por tanto:

N + N + 1 = 2^n^

o sea:

N + N = 2^n^⇒ -N = -1 x 2^n^+ N

dicho de otra manera el complemento a 2 de un número es lo que le falta para llegar a 2^n^ (por ejemplo en 8 bits, el complemento a 2 de 22 es 234, el complemento a 2 de 117 es 139 y así). La segunda parte es una forma equivalente de plantear la primera, de forma de evidenciar lo que viene a continuación.

Consideremos ahora la representación de un número N cualquiera. Si N es positivo se cumple siempre que:

N = 0 x 2^n^+ N

y si fuera negativo se cumplirá que:

-N = -1 x 2^n^+ N

Entonces en ambos casos la representación del número coincide con el resto de la división entera del numero entre 2n. Es una propiedad conocida que la aritmética del resto (aritmética de módulo) mantiene las operaciones de suma y multiplicación, siempre que se tenga la precaución de tomar el módulo (resto de la división entera) de la operación realizada entre los módulos. Esto equivale a quedarse con los n bits menos significativos del resultado. Como vimos esto se hace en la práctica con la suma, pero no se hace con la multiplicación (ya que se extiende a 2n bits), por lo que la propiedad solo se aplica a la suma en el caso práctico.

**3.5.5 Representación Decimal**

Se usan para sumar cantidades de muchos dígitos donde no se puede perder precisión. En aplicaciones comerciales se tiene un caso típico. Pueden ser del largo que se quiera y se representan internamente en forma similar a un string formado por los dígitos de su expresión en base 10, incluyendo el signo de “-“ al comienzo si es negativo.

La codificación típica es utilizando ASCII para los dígitos, signo y punto (o cualquier otro sistema de codificación de caracteres compatible con él):

![](img/03_Representacion_Interna/n03-p014-fig-18.png){width=18%}

Observamos que en la representación en 8 bits para dígitos, se usan 10 de los 256 códigos, es decir es muy ineficiente.

Los algoritmos para las operaciones son similares a los empleados en las operaciones decimales hechas a mano. Para sumar, por ejemplo, primero se deben alinear los strings de modo que los finales estén enfrentados. Se deben rellenar hacia la izquierda

<!-- Nota 03, p. 15 -->

el mas corto con “0” para que los dos strings tengan el mismo largo. Luego se recorre de derecha a izquierda dígito a dígito. Se debe obtener el valor del dígito de cada sumando a partir de su representación como carácter. Si la codificación es ASCII se puede hacer una operación de “máscara” (AND bit a bit) con 0x0F, ó restar el carácter ‘0’ (si el lenguaje lo permite) ó utilizar la función “ordinal” o similar que algunos lenguajes poseen (que recibe el carácter como argumento y devuelve el dígito que representa como número entero). Luego que se obtiene la pareja de dígitos se realiza la operación (teniendo en cuenta los signos de los sumandos). Si el resultado es mayor que nueve (para el caso de suma) se resta 10 y se acarrea 1 para la suma de los próximos dígitos. Si el resultado es menor que cero (para la resta), se suma 10 y se acarrea un -1 para la resta de la siguiente pareja de dígitos. Al finalizar el proceso se deben quitar los 0 a la izquierda del número para terminar de darle formato al string que representará al resultado de la operación.

**3.5.6 Representación Decimal Empaquetado (BCD)**

En la representación Decimal se emplean 8 bits para cada lugar, cuando solamente necesita 4 bits. Por esta razón se define la representación Decimal Empaquetado, en los cuales se codifica con 4 bits cada dígito, ocupando así un solo “nibble” (“nibble” es el conjunto de 4 bits). También se les llama Packed BCD (Binary Coded Decimal).

Vemos un ejemplo de codificación:

12345 =\> 000100100011010001011100

12345 =\> 000100100011010001011100

![](img/03_Representacion_Interna/n03-p015-fig-19.png){width=35%}

1 2 3 4 5 +

1 2 3 4 5 +

El nibble más a la derecha se utiliza como marca de fin e indica el signo del número. El código 1100 (C hexadecimal) indica el fin de un positivo, mientras que el 1101 (D) indica el fin de un negativo. A veces también se utiliza el código 1111 (F) para indicar el fin (sería sin signo, es decir positivo).

Para operar con estas representaciones es necesario alinear los números (para que los dígitos del mismo peso queden enfrentados) y luego se suma dígito a dígito teniendo en cuenta el signo. Para obtener cada dígito recurro a técnicas de “máscara” (AND con 0x0F) para obtener el dígito del nibble inferior y de desplazamiento (SHIFT) a la derecha (4 bits) para obtener el dígito del nibble superior. En el resto el algoritmo es como el descripto para el caso de la representación Decimal. Luego que se tienen los dos digitos de un byte del resultado se arma el byte desplazando el digito de la parte alta del byte a la izquierda (4 bits) y haciendo un OR con el dígito de la parte baja del byte.

### 3.6 Tipo Fraccionario

**3.6.1 Representación Decimal con parte fraccional**

Es una extensión de la representación Decimal, donde además se representa el punto decimal con el carácter “.”.

En este caso para sumar primero se deben alinear los strings de modo que los puntos decimales estén enfrentados. Se deben rellenar hacia la derecha y/o izquierda con “0” para que los dos strings tengan el mismo largo. Luego el algoritmo es análogo al ya descripto para la representación Decimal.

<!-- Nota 03, p. 16 -->

**3.6.2 Representación Punto Fijo**

Para representar números con parte fraccional se puede utilizar un número determinado de bits (ej: 16, 32, 64), asignando un cierto número *fijo* de bits para representar la parte entera del número y el resto para la parte fraccional. La parte entera siempre ocupa los bits más significativos del código.

La representación se obtiene representando en Complemento a 2 el número resultante de multiplicar N por 2^f^, siendo f el número de bits dedicados a la parte fraccional.

**Ejemplo:** Si se desea convertir 15,25~10~ a punto fijo de 10 bits, utilizando 5 bits para la parte fraccional, primero se debe multiplicar el número por 2^5^. Ahora, es conveniente recordar, que multiplicar por 2^f^ es muy sencillo de realizar directamente en binario, ya que implica multiplicar por la base, operación coloquialmente conocida como “correr la coma”. Entonces, primero se convierte 15,25~10~a base 2: 15,25~10~= 1111,01~2~. Luego:

1111,01~2~ \* 2^5^~10~= 111101000

Finalmente, se agregan ceros a la izquierda hasta completar los 10 bits, dando como resultado 0111101000.

Si el número a convertir fuera -15,25, bastaría con complementar a 2 el resultado obtenido en el punto anterior.

**3.6.2.1 Operaciones en Representación Punto Fijo**

Para sumar y restar se opera directamente con las representaciones y el resultado es consistente. Para la multiplicación se requiere corregir el resultado dividiendo entre 2^f^. Para la división se debe multiplicar el resultado por dicho número.

**3.6.3 Representación Punto Flotante**

En las distintas arquitecturas de computadoras se han utilizado diversas representaciones para expresar números reales, todas ellas basadas en la siguiente notación :

![](img/03_Representacion_Interna/n03-p016-fig-20.png){width=21%}

![](img/03_Representacion_Interna/n03-p016-fig-21.png){width=42%}

Las bases utilizadas han sido, normalmente, 10 y 2. Dado que esta representación es ambigua (existen varias representaciones para un mismo numero) se utiliza una versión más restringida que se llama **normalizada**. Los números normalizados son aquellos en que el bit más significativo de la mantisa es distinto de cero o, lo que es equivalente, son aquellos en que la mantisa sea máxima.

**3.6.3.1 Estándar IEEE 754 de punto flotante**

Para que los números representados en punto flotante fueran posibles intercambiar entre distintas arquitecturas se establece el estándar IEEE 754 que define el formato y las operaciones con estos. El estándar IEEE 754 usa la base 2 (b = 2) y su mantisa

<!-- Nota 03, p. 17 -->

normalizada es de la forma 1,F. La representación utiliza el signo, el exponente (codificado usando repreentación desplazamiento) y la parte fraccional de la mantisa (lo que está después de la “coma binaria”). En definitiva el número se representa por la terna de códigos binarios S (codificación del signo),E (codificación del exponente en desplazamiento),F (codificación de la parte fraccional de la mantisa en binario).

El estándar define tres formatos (en función de la cantidad de bits utilizados):

|   | S (bits) | E (bits) | F (bits) | Total (bytes) |
|---|---|---|---|---|
| Simple Precisión | 1 | 8 | 23 | 4 |
| Doble Precisión | 1 | 11 | 52 | 8 |
| Precisión Extendida | 1 | 15 | 64 | 10 |

La “Precisión Extendida” se usa para resultados intermedios de operaciones, pero no para almacenamiento permanente.

Los números se almacenan de la siguiente forma :

![](img/03_Representacion_Interna/n03-p017-fig-22.png){width=93%}

En el curso usaremos también la "Media Precisión" (no se usa en la práctica) que tiene:

|   | S (bits) | E (bits) | F (bits) | Total (bytes) |
|---|---|---|---|---|
| Media Precisión | 1 | 5 | 10 | 2 |

Los números normalizados son de la forma : (-1)^s^ 1,F 2^e^, donde el bit más significativo de la mantisa es un 1. Como todos los números normalizados tienen un uno en el bit más significativo el estándar define una representación que omite este bit (para optimizar). Esta consiste en: un 1 implícito, una coma implícita y luego la parte "fraccional" de la mantisa.

Por lo tanto la representación a utilizar es de la forma :

![](img/03_Representacion_Interna/n03-p017-fig-23.png){width=67%}

El conjunto de valores posibles pueden ser divididos en los siguientes:

- cero

- números normalizados

- números desnormalizados

- infinitos

- NaN (¬E, no es un número, como por ejemplo, la raíz cuadrada de un número negativo)

Las clases se distinguen principalmente por el valor del campo “E” (exponente), siendo modificada ésta por el campo “F” (fracción). Cada clase se representa con los siguientes rangos de valores:

<!-- Nota 03, p. 18 -->

|   | E (Exponente) | F (Fracción) |
|---|---|---|
| Normalizados | 0000….0 \< Exp \< 1111….1 | Cualquier combinación |
| Desnormalizados | 0000………………………..0 | • 0 |
| Cero | 0000………………………..0 | 0 |
| Infinito | 1111..................................1 | 0 |
| Not a Number | 1111..................................1 | • 0 |

Los números desnormalizados sirven para operar con números menores que el menor número normalizado representable. Estos números asumen un 0 implícito en vez del 1 implícito de los números normalizados. Por lo tanto cuando tenemos un número en notación punto flotante desnormalizado estamos representando el número (ejemplo para simple precisión):

(−1)^s^.2^−126^.(0*, F* )

donde el exponente coincide con el exponenete del mas negativo normalizado

**3.6.3.2 Operaciones en Representación Punto Flotante**

Las operaciones (suma, resta, multiplicación) se realizan mediante algoritmos especializados para la representación.

Para la suma se debe:

- alinear los exponentes (llevando el menor al mayor), adecuando

concordamentemente la mantisa (teniendo en cuenta el 1 omitido)

- sumar las mantisas teniendo en cuenta los signos

- normalizar, acomodando la mantisa y el exponente, si corresponde

Para la multiplicación se debe:

- determinar el signo en base a los signos de los operandos

- sumar los exponentes

- multiplicar las mantisas

- normalizar, acomodando la mantisa y el exponente, si corresponde

**3.6.3.3 Normalización y Pérdida de Información**

Como vimos los números normalizados son de la forma: 1,F. donde el bit más significativo de la mantisa es un 1. Todos los números deben ser representados en su forma normalizada (siempre que se pueda) y los resultados finales de operaciones se deben normalizar. El método de normalización utilizado es mover la coma a la parte más significativa de la cifra, es decir, variando el peso aritmético de los dígitos que lo componen. Ejemplo: Representación de un decimal a binario en punto flotante (precisión simple):

Se codificará el número decimal -118,625 usando el sistema de la IEEE 754.

Dado que es un número negativo, el signo es "1".

Primero, hay que escribir el número (sin signo) usando su expresión en base 2. El resultado es 1110110,101. Luego se mueve la coma “binaria” a la izquierda, dejando sólo un dígito a su izquierda. 1110110,101 = 1,110110101×2^6^.

<!-- Nota 03, p. 19 -->

Esto es un número en punto flotante normalizado.

La parte fraccional de la mantisa es la parte a la derecha de la coma binaria, rellenada con ceros a la derecha hasta obtener los 23 bits. Es decir F = 11011010100000000000000. El exponente es 6, que debe ser representado en Desplazamiento. Para el formato IEEE 754 de 32 bits, el desplazamiento es 127, así es que 6 + 127 = 133. En binario, esto se escribe como 10000101. E = 10000101

El numero queda entonces:

| S | E | F |
|---|---|---|
| 1 | 10000101 | 11011010100000000000000 |

**3.6.3.4 Perdida de Precisión**

Una característcia de esta representación es que el conjunto de números representados no es contínuo, pudiendo existir "huecos" importantes. Esto lleva que en una suma puede suceder que el resultado coincida con el mayor de los operandos. Es fácil de ver si se piensa qué pasa si el numero de bits a correr hacia la derecha (para alinear los exponentes) hace que el bit más significativo sea menos significante que el bit menos significativo de la otra mantisa: al sumar y tomar los bits mas significativos sólo se estarán considerando los bits de la mantisa del número mayor.

### 3.7 Tipo Moneda

Para representar cantidades monetarias se suele utilizar una representación del tipo "punto fijo", con un numero suficiente de dígitos luego de punto fraccional de forma de darle cierta precisión a las operaciones financieras hasta el nivel de los "centavos".

Una forma alternativa de verlo es pensar que lo que se almacena es la parte entera de la cantidad multiplicada por una potencia de 10. Por ejemplo el BASIC de Microsoft define el tipo "currency" como un entero de 64 bits que resulta de multiplicar la cantidad original por 10.000.

Es importante tener en cuenta que representaciones con precisión variable, como el Punto Flotante, no son buenas representaciones para este tipo de información.

