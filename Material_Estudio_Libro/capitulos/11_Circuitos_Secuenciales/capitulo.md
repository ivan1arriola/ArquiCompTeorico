# Capítulo 11 · Circuitos Secuenciales {#cap-11}

::: pendiente
**Base convertida automáticamente (segunda extracción); cotejo visual pendiente.** No equivale a una transcripción certificada ni a un capítulo enriquecido.
:::

## Fuente 1: Notas_11_Circuitos_Secuenciales_2026_v5

Origen: Material_Curso/Temario/08_Circuitos_Secuenciales/Notas_11_Circuitos_Secuenciales_2026_v5.pdf (blob c0916177f6da7e3db51fa6bb6117263dd0108ea2).

### Página PDF 1 {#nota-11-n01-p001}

[Referencia visual de la página original](verificaciones/paginas/11-n01-p001-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

Departamento de Arquitectura         Instituto de Computación

Universidad de la República

Montevideo - Uruguay

Notas de Teórico

Circuitos Secuenciales

Arquitectura de Computadoras

(Versión 5 - 2026)

Instituto de Computación - Facultad de Ingeniería - UDELAR
1

### Página PDF 2 {#nota-11-n01-p002}

[Referencia visual de la página original](verificaciones/paginas/11-n01-p002-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

11
CIRCUITOS SECUENCIALES

11.1
Definición

Un circuito secuencial es un sistema en el cual la salida depende de la entrada y del 
valor de las entradas anteriores. Un ejemplo ya visto de estos circuitos son los flip-flops.

Los sistemas secuenciales se caracterizan por tener memoria, la que se puede 
asociar a la existencia de estados internos. Estos estados son los que determinan, junto a la 
entrada actual, el comportamiento futuro del sistema. Como vimos los estados de alguna 
forman memorizan la evolución en el tiempo que tuvieron las entradas y por ende el sistema 
en su conjunto.

Un sistema secuencial se describe por las ecuaciones:

Y = G(X, E)
E' = H (X, E)

siendo Y la salida, X la entrada, E el estado interno y E’ el nuevo valor del estado luego de 
la transición provocada por la presencia de una nueva entrada.

Y
X

![Recurso de la Nota, página PDF 2; pie pendiente de cotejo](diagramas/11-n01-p002-visual-01.png)

G

H

E
E'

Memoria

Esto significa que la salida no depende solo de las entradas (como en los sistemas 
combinatorios) sino también del llamado vector de estado E.

Los estados internos se describen por un grafo denominado Diagrama de Estados, 
que no es más que un AFD con salida o máquina secuencial como las ya vistas, donde los 
círculos representan los estados (que a nivel del circuito se almacenan en flip-flops) y los 
arcos representan las transiciones.

Los rótulos de los arcos indican los eventos que generan cambios de estado, que 
corresponden a los posibles valores del vector de entrada para un nuevo vector de entrada. 
Notemos que decir “nuevo vector de entrada” no implica que exista un “nuevo valor del 
vector de entrada” (el valor puede ser el mismo que el anterior). Por esto es necesario que 
el sistema tenga una forma de reconocer que debe procesar una nueva entrada (aunque el

Instituto de Computación - Facultad de Ingeniería - UDELAR
2

### Página PDF 3 {#nota-11-n01-p003}

[Referencia visual de la página original](verificaciones/paginas/11-n01-p003-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

valor no haya cambiado). Esto se logra típicamente por un reloj de sincronismo y es la 
forma que utilizaremos en este curso.

Notemos que las ecuaciones características de los circuitos secuenciales que 
presentamos al principio del capítulo:

Y = G(X, E)
E' = H (X, E)

formalmente corresponden a los circuitos que se diseñen en base a la Máquina de Mealy.

Si el diseño fuera hecho en base a la Máquina de Moore, las ecuaciones deberían lucir así:

Y = G(E)
E' = H (X, E)

ya que en el caso de Moore la salida depende solamente del estado actual de la máquina, 
mientras que el nuevo estado nuevo sí depende del estado actual y la entrada.

11.2
 Diseño de Circuitos Secuenciales

El diseño de un circuito secuencial en base a las máquinas de estado (en particular 
en el curso utilizaremos la de Mealy) se realiza en base a la especificación del AFD que 
define el comportamiento esperado del circuito. Los estados se almacenan en flip-flops (p.e. 
tipo D ó J-K, sincrónicos por flanco) y las funciones G (de salida ó transferencia) y H (de 
transición) se implementan en lógica combinatoria.

En base a estos principios de diseño, se pueden establecer una metodología que 
consta de las siguientes etapas, que deben ejecutarse para obtener el diseño del circuito:


Modelado del sistema a implementar mediante la especificación del AFD 
correspondiente mediante un Diagrama de Estados (este es un paso no 
obligatorio, que conviene realizar por razones de claridad de visualización del 
comportamiento que se especifica).

Especificación de la Tabla de Estados (tabla que establece para cada estado 
cual es el próximo estado y cuáles las salidas en función de las entradas) a 
partir del Diagrama de Estados (o especificarla directamente en base al 
comportamiento esperado del AFD, si no se hizo el paso anterior).

Determinar cantidad de bits y sistema de codificación para la(s) entrada(s) y 
la(s) salida(s).

Determinar el número de flip-flops necesarios para codificar todos los estados 
posibles del sistema y determinar la codificación a utilizar.

Incorporar la codificación de los estados, entradas y salidas a la Tabla de 
Estados para obtener la Tabla de Transiciones y Salidas.

Seleccionar los flip-flops a utilizar y en base a las ecuaciones de los mismos 
pasar de la Tabla de Transiciones y Salidas a las tablas de verdad de las 
funciones lógicas que permitirán determinar el valor de la(s) salida(s) en base a 
la(s) entrada(s) y las salidas de los flip-flops, y el valor a presentar en las 
entradas de los flip-flops para almacenar el nuevo estado en ellos.

Minimizar las expresiones lógicas en dos niveles mediante un método 
sistemático (en el curso utilizamos Diagramas de Karnaugh).

Dibujar el circuito lógico resultante en base a los flip-flops y compuertas básicas 
(AND, OR y NOT).

Instituto de Computación - Facultad de Ingeniería - UDELAR
3

### Página PDF 4 {#nota-11-n01-p004}

[Referencia visual de la página original](verificaciones/paginas/11-n01-p004-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

A continuación veremos ejemplos de cómo aplicar esta metodología de diseño de 
circuitos secuenciales.

11.3
Ejemplos

11.3.1Contador Binario (modulo cuatro)

En este primer ejemplo vamos a diseñar un contador de módulo 4 (de 0 a 3). Este 
circuito es bastante particular ya que no tiene entrada, por lo que el cambio de estado es 
incondicional y ocurre en cada flanco ascendente del reloj. Si se quiere contar los cambios 
de nivel (flanco ascendente) de una señal cualquiera, basta utilizar esa señal como reloj del 
contador. Si, en cambio, se desea contar las transiciones de 0 a 1 de una señal en forma 
sincrónica respecto a un reloj general del sistema, entonces se debe utilizar el contador que 
veremos en el próximo punto.

Para construir el contador binario, de acuerdo al método propuesto, primero 
debemos especificar el problema mediante un AFD con salida (máquina de estado de 
Mealy), para lo que vamos a dibujar su diagrama de estados:

![Recurso de la Nota, página PDF 4; pie pendiente de cotejo](ilustraciones/11-n01-p004-visual-01.png)

El siguiente paso 
es obtener la Tabla de Estados:

![Recurso de la Nota, página PDF 4; pie pendiente de cotejo](diagramas/11-n01-p004-visual-02.png)

| E<br>n | E<br>n+1 | Salida |
| --- | --- | --- |
| e<br>0 | e<br>1 | 0 |
| e<br>1 | e<br>2 | 1 |
| e<br>2 | e<br>3 | 2 |
| e<br>3 | e<br>0 | 3 |

[Datos CSV](tablas/11-n01-p004-tabla-01.csv)

En
En+1
Salida
e0
e1
0
e1
e2
1
e2
e3
2
e3
e0
3

Tengamos presente que esta tabla no hace otra cosa que mostrar la información de 
las funciones de transición  y de salida , resumidas en el comúnmente llamado “Diagrama 
de Estados” del AFD M = ({e0, e1, e2, e3}, {}, {0, 1, 2, 3}, , , e0) con salida dibujado.

El diagrama de estados tiene cuatro estados por lo que necesitamos dos flip-flops 
para poder representarlos (cuyas salidas anotaremos q1 y q0).

A continuación debemos asignar la codificación a cada estado. En este caso parece 
natural codificar en base al subíndice utilizado en la denominación de los estados 
expresado en binario. Lo mismo para la salida (el valor expresado en binario en 2 bits)

La Tabla de Transiciones y Salidas queda entonces así:

Instituto de Computación - Facultad de Ingeniería - UDELAR
4

### Página PDF 5 {#nota-11-n01-p005}

[Referencia visual de la página original](verificaciones/paginas/11-n01-p005-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

![Recurso de la Nota, página PDF 5; pie pendiente de cotejo](diagramas/11-n01-p005-visual-01.png)

| E<br>n<br>q q<br>1 0 | E<br>n+1<br>q q<br>1 0 | Salida<br>s s<br>1 0 |
| --- | --- | --- |
| 00 | 01 | 00 |
| 01 | 10 | 01 |
| 10 | 11 | 10 |
| 11 | 00 | 11 |

[Datos CSV](tablas/11-n01-p005-tabla-01.csv)

En
q1 q0

En+1
q1 q0

Salida

s1s0

00
01
00
01
10
01
10
11
10
11
00
11

Usaremos flip-flops tipo D, por lo que de la tabla anterior podemos pasar a la Tabla 
de Verdad, usando la ecuación del flip-flop tipo D:

Qn+1 = Dn
y queda:

![Recurso de la Nota, página PDF 5; pie pendiente de cotejo](diagramas/11-n01-p005-visual-02.png)

| q q<br>1 0 | d<br>1 | d<br>0 | s<br>1 | s<br>0 |
| --- | --- | --- | --- | --- |
| 00 | 0 | 1 | 0 | 0 |
| 01 | 1 | 0 | 0 | 1 |
| 10 | 1 | 1 | 1 | 0 |
| 11 | 0 | 0 | 1 | 1 |

[Datos CSV](tablas/11-n01-p005-tabla-02.csv)

q1 q0
d1
d0
s1
s0
00
0
1
0
0
01
1
0
0
1
10
1
1
1
0
11
0
0
1
1

Ahora lo que resta es hacer los diagramas de Karnaugh que minimicen los circuitos 
combinatorios que implementarán la función de transición y la función de salida, en base a 
las tablas de verdad obtenidas. Dichos circuitos tienen como entrada la(s) entrada(s) del 
circuito secuencial, y el valor del estado anterior y como salidas deben dar el próximo 
estado (que oficiarán como entradas de los flip-flops tipo D) y la(s) salida(s) esperada(s) del 
circuito secuencial en su conjunto, respectivamente.

Dado que la codificación elegida para los estados coincide exactamente con la 
salida, resulta que el circuito combinatorio que implementa la función de salida es la 
identidad sobre salidas q de los FF. Por esto sólo nos resta minimizar el circuito 
combinatorio para la función de transición.

d1

![Recurso de la Nota, página PDF 5; pie pendiente de cotejo](diagramas/11-n01-p005-visual-03.png)

| q \ q<br>1 0 | 0 |  |  | 1 |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 |  |  |  | 1 |  |
| 1 |  | 1 |  | 0 |  |  |

[Datos CSV](tablas/11-n01-p005-tabla-03.csv)

q1 \ q0
0
1
0
0
1
1
1
0

d1 = q1’. q0 + q1. q0’

d0

![Recurso de la Nota, página PDF 5; pie pendiente de cotejo](diagramas/11-n01-p005-visual-04.png)

| q \ q<br>1 0 | 0 |  |  | 1 |
| --- | --- | --- | --- | --- |
| 0 |  | 1 |  | 0 |
| 1 | 1 |  |  | 0 |

[Datos CSV](tablas/11-n01-p005-tabla-04.csv)

q1 \ q0
0
1
0
1
0
1
1
0

d0 = q0’

Instituto de Computación - Facultad de Ingeniería - UDELAR
5

### Página PDF 6 {#nota-11-n01-p006}

[Referencia visual de la página original](verificaciones/paginas/11-n01-p006-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

Quedando entonces el siguiente circuito secuencial:

![Recurso de la Nota, página PDF 6; pie pendiente de cotejo](ilustraciones/11-n01-p006-visual-01.png)

11.3.2Reconocedor de Secuencia

En este ejemplo construiremos un circuito que reconozca la secuencia 11011 en su 
único bit de entrada. La salida será Falsa (F) mientras la secuencia no sea reconocida. Será 
Verdadera (V) al momento de reconocerla y volverá a Falsa (F) para esperar una nueva 
secuencia correcta.

Comencemos por plantear el diagrama de estados de la máquina. Para ello 
consideramos un estado inicial E1 (espero 1) en el cuál la máquina estará hasta que llegue 
el primer "1" de la secuencia a reconocer. Cuando llega el primer "1" pasamos al estado V1 
(vino 1). Estando en V1, si llega otro "1" pasamos al estado V11 (vino 1 y luego 1), pero si 
llega 0 volvemos al anterior (la secuencia debe comenzar de nuevo, ya que "10" no forma 
de la secuencia válida). En el estado V11 en caso que llegue un "0" entonces pasamos a un 
nuevo estado V110 (vino 1, luego 1 y luego 0). Si en cambio llega un "1" entonces debemos 
quedarnos en el mismo estado, porque significa que llegaron hasta ahora "111", lo que 
significa que también vino un "1" y luego otro "1". El próximo paso es analizar si estando en 
V110 llega un "1": hay que pasar al estado V1101 (ya que por ahora la secuencia puede ser 
válida), en cambio si llega un "0" debemos volver al inicio (E1) ya que la posible secuencia 
válida se frustró. Finalmente si estando en el estado V1101 viene un "0" entonces la salida 
será Falsa y pasaremos al estado E1 a esperar el primer "1" de una nueva posible 
secuencia válida. Si en cambio llega un "1" entonces la salida será Verdadera. Queda por 
definir a qué estado vamos. De hecho existen dos alternativas: si consideramos el "1" que 
llegó como fin de una secuencia válida y como posible comienzo de una nueva secuencia 
válida, entonces debemos pasar al estado V11 (ya que habrían llegado dos "1" seguidos de 
una posible nueva secuencia válida). En caso contrario debemos ir al estado E1.

Notar que en cualquier máquina secuencial para diseñar correctamente el diagrama 
de estados es necesario analizar qué sucede a partir de cada estado con todos y cada uno 
de los posibles valores de la entrada (en este caso se reduce a "0" ó "1", en otro caso 
podrían haber más posibilidades).

Instituto de Computación - Facultad de Ingeniería - UDELAR
6

### Página PDF 7 {#nota-11-n01-p007}

[Referencia visual de la página original](verificaciones/paginas/11-n01-p007-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

Alternativa 1:

![Recurso de la Nota, página PDF 7; pie pendiente de cotejo](ilustraciones/11-n01-p007-visual-01.png)

Alternativa 2:

![Recurso de la Nota, página PDF 7; pie pendiente de cotejo](ilustraciones/11-n01-p007-visual-02.png)

Vamos a continuar con la implementación de la alternativa 1. La tabla de salidas y 
transiciones unificada para este caso queda:

![Recurso de la Nota, página PDF 7; pie pendiente de cotejo](diagramas/11-n01-p007-visual-03.png)

| E<br>n | Entrada | E<br>n+1 | Salida |
| --- | --- | --- | --- |
| E1 | 0 | E1 | F |
| E1 | 1 | V1 | F |
| V1 | 0 | E1 | F |
| V1 | 1 | V11 | F |
| V11 | 0 | V110 | F |
| V11 | 1 | V11 | F |
| V110 | 0 | E1 | F |
| V110 | 1 | V1101 | V |
| V1101 | 0 | E1 | F |
| V1101 | 1 | V11 | V |

[Datos CSV](tablas/11-n01-p007-tabla-01.csv)

En
Entrada
En+1
Salida
E1
0
E1
F
E1
1
V1
F
V1
0
E1
F
V1
1
V11
F
V11
0
V110
F
V11
1
V11
F
V110
0
E1
F
V110
1
V1101
V
V1101
0
E1
F
V1101
1
V11
V

En este caso tenemos 5 estados, por lo que requerimos 3 flip-flops para almacenar

Instituto de Computación - Facultad de Ingeniería - UDELAR
7

### Página PDF 8 {#nota-11-n01-p008}

[Referencia visual de la página original](verificaciones/paginas/11-n01-p008-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

la codificación de los mismos.

Debemos ahora codificar los estados, la entrada y la salida. La entrada ya está en 
booleano (0 ó 1) y la salida parece natural codificarla F  0 y V 1. Los estados los 
codificamos de 000 a 100 en el orden presentado en la tabla. Con estas codificaciones la 
Tabla de Transiciones y Salidas queda:

![Recurso de la Nota, página PDF 8; pie pendiente de cotejo](diagramas/11-n01-p008-visual-01.png)

| E<br>n<br>q q q<br>2 1 0 | Entrada<br>e | E<br>n+1<br>q q q<br>2 1 0 | Salida<br>s |
| --- | --- | --- | --- |
| 000 | 0 | 000 | 0 |
| 000 | 1 | 001 | 0 |
| 001 | 0 | 000 | 0 |
| 001 | 1 | 010 | 0 |
| 010 | 0 | 011 | 0 |
| 010 | 1 | 010 | 0 |
| 011 | 0 | 000 | 0 |
| 011 | 1 | 100 | 0 |
| 100 | 0 | 000 | 0 |
| 100 | 1 | 010 | 1 |

[Datos CSV](tablas/11-n01-p008-tabla-01.csv)

En
q2 q1 q0

Entrada

En+1
q2 q1 q0

Salida

s
000
0
000
0
000
1
001
0
001
0
000
0
001
1
010
0
010
0
011
0
010
1
010
0
011
0
000
0
011
1
100
0
100
0
000
0
100
1
010
1

e

Usando flip-flops tipo D pasamos de la Tabla de Transiciones y Salidas a las tablas 
de verdad de las funciones de transición y salida. Notemos que en este caso hay más 
códigos binarios de estados que estados reales, con lo que las tablas de verdad incluirán 
“X” (don’t care) en los lugares que correspondan a las codificaciones que no representan 
ningún estado de la máquina. Esto es así porque estas codificaciones pueden considerarse 
como estados "inalcanzables", ya que ninguna evolución de la máquina secuencial pasará 
por ellos. Por esta razón las funciones de transición y de salida para esos estados 
inalcanzables no importa qué valor toman (ya que nunca sucederán), por lo que puede 
usarse como valores "comodín" (X) a los efectos de lograr una mayor minimización de los 
circuitos.

Instituto de Computación - Facultad de Ingeniería - UDELAR
8

### Página PDF 9 {#nota-11-n01-p009}

[Referencia visual de la página original](verificaciones/paginas/11-n01-p009-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

![Recurso de la Nota, página PDF 9; pie pendiente de cotejo](diagramas/11-n01-p009-visual-01.png)

| q q q e<br>2 1 0 | q<br>2 | q<br>1 | q<br>0 | s |
| --- | --- | --- | --- | --- |
| 0000 | 0 | 0 | 0 | 0 |
| 0001 | 0 | 0 | 1 | 0 |
| 0010 | 0 | 0 | 0 | 0 |
| 0011 | 0 | 1 | 0 | 0 |
| 0100 | 0 | 1 | 1 | 0 |
| 0101 | 0 | 1 | 0 | 0 |
| 0110 | 0 | 0 | 0 | 0 |
| 0111 | 1 | 0 | 0 | 0 |
| 1000 | 0 | 0 | 0 | 0 |
| 1001 | 0 | 1 | 0 | 1 |
| 1010 | X | X | X | X |
| 1011 | X | X | X | X |
| 1100 | X | X | X | X |
| 1101 | X | X | X | X |
| 1110 | X | X | X | X |
| 1111 | X | X | X | X |

[Datos CSV](tablas/11-n01-p009-tabla-01.csv)

q2 q1 q0 e
q2
q1
q0
s
0000
0
0
0
0
0001
0
0
1
0
0010
0
0
0
0
0011
0
1
0
0
0100
0
1
1
0
0101
0
1
0
0
0110
0
0
0
0
0111
1
0
0
0
1000
0
0
0
0
1001
0
1
0
1
1010
X
X
X
X
1011
X
X
X
X
1100
X
X
X
X
1101
X
X
X
X
1110
X
X
X
X
1111
X
X
X
X

A continuación realizaremos la minimización de las funciones, utilizando los 
diagramas de Karnaugh:

d2

![Recurso de la Nota, página PDF 9; pie pendiente de cotejo](diagramas/11-n01-p009-visual-02.png)

| q e \ q q<br>0 2 1 | 00 | 01 |  | 11 | 10 |
| --- | --- | --- | --- | --- | --- |
| 00 |  |  |  | X |  |
| 01 |  |  |  | X |  |
|  |  |  |  |  |  |
| 11 |  | 1 |  | X | X |
| 10 |  |  |  | X | X |

[Datos CSV](tablas/11-n01-p009-tabla-02.csv)

q0e \ q2q1
00
01
11
10
00
X
01
X
11
1
X
X
10
X
X

d2 = q1.q0.e

d1

![Recurso de la Nota, página PDF 9; pie pendiente de cotejo](diagramas/11-n01-p009-visual-03.png)

|  | q e \ q q<br>0 2 1 | 00 | 01 |  | 11 | 10 |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | 00 |  |  | 1 | X |  |  |  |
|  | 01 |  | 1 |  | X | 1 |  |  |
|  |  |  |  |  |  |  |  |  |
|  | 11 | 1 |  |  | X | X |  |  |
|  | 10 |  |  |  | X | X |  |  |

[Datos CSV](tablas/11-n01-p009-tabla-03.csv)

q0e \ q2q1
00
01
11
10
00
1
X
01
1
X
1
11
1
X
X
10
X
X

d1 = q'1.q0.e + q2.e + q1.q'0

Instituto de Computación - Facultad de Ingeniería - UDELAR
9

### Página PDF 10 {#nota-11-n01-p010}

[Referencia visual de la página original](verificaciones/paginas/11-n01-p010-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

d0

![Recurso de la Nota, página PDF 10; pie pendiente de cotejo](diagramas/11-n01-p010-visual-02.png)

| q e \ q q<br>0 2 1 | 00 |  | 01 |  | 11 |  | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 00 |  |  |  | 1 | X |  |  |
| 01 | 1 |  |  |  | X |  |  |
| 11 |  |  |  |  | X |  | X |
| 10 |  |  |  |  | X |  | X |

[Datos CSV](tablas/11-n01-p010-tabla-01.csv)

q0e \ q2q1
00
01
11
10
00
1
X
01
1
X
11
X
X
10
X
X

d0 = q'2.q'1.q'0.e + q1.q'0.e'
s

![Recurso de la Nota, página PDF 10; pie pendiente de cotejo](diagramas/11-n01-p010-visual-03.png)

| q e \ q q<br>0 2 1 | 00 | 01 | 11 | 10 |
| --- | --- | --- | --- | --- |
| 00 |  |  | X |  |
| 01 |  |  | X | 1 |
| 11 |  |  | X | X |
| 10 |  |  | X | X |

[Datos CSV](tablas/11-n01-p010-tabla-02.csv)

q0e \ q2q1
00
01
11
10
00
X
01
X
1
11
X
X
10
X
X

s = q2.e

El circuito queda entonces de la siguiente forma:

![Recurso de la Nota, página PDF 10; pie pendiente de cotejo](ilustraciones/11-n01-p010-visual-01.png)

11.3.3Control de Ascensor

Como forma de ejemplificar que los circuitos secuenciales no solamente son 
apropiados para generar o reconocer secuencias, como lo podría estar indicando su 
denominación y los ejemplos vistos hasta ahora, vamos a encarar el diseño de un circuito 
para controlar un modelo simplificado de un ascensor.

Este ascensor atenderá tres pisos: PB, 1° y 2°. Consideraremos solamente la

Instituto de Computación - Facultad de Ingeniería - UDELAR
10

### Página PDF 11 {#nota-11-n01-p011}

[Referencia visual de la página original](verificaciones/paginas/11-n01-p011-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

botonera interna en la caja como entrada (botones PB, 1° y 2°) y como salida deberemos 
controlar el encendido del motor (ON/OFF) y el sentido de marcha (SUBE/BAJA). No nos 
preocuparemos de cómo es que se detiene el motor al llegar al piso (obviamente en un 
control de ascensor real esto debería ser tenido en cuenta).

Comencemos con el diagrama de estados. Los estados "naturales" de este sistema 
parecen ser los pisos en los que está el ascensor (dado que hemos simplificado el modelo y 
no tenemos en cuenta el "viaje" de un piso a otro, no hay estados que no sean estar en un 
piso). En función del piso actual (estado) y qué botón pulse el usuario (entrada) quedará 
determinado si el ascensor debe moverse (encendido del motor) y con qué sentido. No es 
difícil arribar al siguiente diagrama de estados, siendo la única consideración especial el 
hecho de utilizar la salida "X" (indiferente) en "sentido" en el caso que el motor esté 
detenido (ya que en ese caso no importa si sube o baja ya que no se mueve):

![Recurso de la Nota, página PDF 11; pie pendiente de cotejo](diagramas/11-n01-p011-visual-01.png)

1°/OFF, X

2°/ON, SUBE

1°/ON, SUBE

°

2°/OFF, X
PB/ON, BAJA
PB/OFF,X
B
°

1°/ON, BAJA

PB/ON, BAJA

2°/ON, SUBE

A partir del diagrama de estados, el próximo paso es escribir la Tabla de Estados:

![Recurso de la Nota, página PDF 11; pie pendiente de cotejo](diagramas/11-n01-p011-visual-02.png)

| E<br>n | Entrada | E<br>n+1 | Salidas<br>Motor Sentido |  |
| --- | --- | --- | --- | --- |
| PB | PB | PB | OFF | X |
| PB | 1° | 1° | ON | SUBE |
| PB | 2° | 2° | ON | SUBE |
| 1° | PB | PB | ON | BAJA |
| 1° | 1° | 1° | OFF | X |
| 1° | 2° | 2° | ON | SUBE |
| 2° | PB | PB | ON | BAJA |
| 2° | 1° | 1° | ON | BAJA |
| 2° | 2° | 2° | OFF | X |

[Datos CSV](tablas/11-n01-p011-tabla-01.csv)

En
Entrada
En+1
Salidas
Motor      Sentido
PB
PB
PB
OFF
X
PB
1°
1°
ON
SUBE
PB
2°
2°
ON
SUBE
1°
PB
PB
ON
BAJA
1°
1°
1°
OFF
X
1°
2°
2°
ON
SUBE
2°
PB
PB
ON
BAJA
2°
1°
1°
ON
BAJA
2°
2°
2°
OFF
X

En este caso tenemos 3 estados por lo que precisamos 2 bits para representarlos 
(PB 00, 1° 01, 2° 10). Por su lado vamos a codificar la entrada también en 2 bits 
(usaremos la misma codificación que para los estados), mientras que para las salidas 
tomaremos 1 bit para cada una (OFF 0, ON 1, BAJA  0, SUBE  1).

Instituto de Computación - Facultad de Ingeniería - UDELAR
11

### Página PDF 12 {#nota-11-n01-p012}

[Referencia visual de la página original](verificaciones/paginas/11-n01-p012-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

Con estas codificaciones la tabla anterior se transforma en la siguiente Tabla de 
Transiciones y Salidas:

![Recurso de la Nota, página PDF 12; pie pendiente de cotejo](diagramas/11-n01-p012-visual-01.png)

| En<br>q q<br>1 0 | Entrada<br>e e<br>1 0 | En+1<br>q q<br>1 0 | Salidas |  |
| --- | --- | --- | --- | --- |
|  |  |  | motor | sentido |
| 00 | 00 | 00 | 0 | X |
| 00 | 01 | 01 | 1 | 1 |
| 00 | 10 | 10 | 1 | 1 |
| 01 | 00 | 00 | 1 | 0 |
| 01 | 01 | 01 | 0 | X |
| 01 | 10 | 10 | 1 | 1 |
| 10 | 00 | 00 | 1 | 0 |
| 10 | 01 | 01 | 1 | 0 |
| 10 | 10 | 10 | 0 | X |

[Datos CSV](tablas/11-n01-p012-tabla-01.csv)

En

En+1

Salidas
motor
sentido
00
00
00
0
X
00
01
01
1
1
00
10
10
1
1
01
00
00
1
0
01
01
01
0
X
01
10
10
1
1
10
00
00
1
0
10
01
01
1
0
10
10
10
0
X

Entrada

q1 q0

e1 e0

q1 q0

Si usamos flip-flops tipo D y aplicamos su ecuación, agregando los códigos de 
estados inalcanzables (como en el ejemplo anterior) y aprovechando también que hay 
entradas "inexistentes" (codificaciones que no corresponden a entradas reales), podemos 
pasar a las tablas de verdad de las funciones de transición y salida:

![Recurso de la Nota, página PDF 12; pie pendiente de cotejo](diagramas/11-n01-p012-visual-02.png)

| q q e e<br>1 0 1 0 | q<br>1 | q<br>0 | m | s |
| --- | --- | --- | --- | --- |
| 0000 | 0 | 0 | 0 | X |
| 0001 | 0 | 1 | 1 | 1 |
| 0010 | 1 | 0 | 1 | 1 |
| 0011 | X | X | X | X |
| 0100 | 0 | 0 | 1 | 0 |
| 0101 | 0 | 1 | 0 | X |
| 0110 | 1 | 0 | 1 | 1 |
| 0111 | X | X | X | X |
| 1000 | 0 | 0 | 1 | 0 |
| 1001 | 0 | 1 | 1 | 0 |
| 1010 | 1 | 0 | 0 | X |
| 1011 | X | X | X | X |
| 1100 | X | X | X | X |
| 1101 | X | X | X | X |
| 1110 | X | X | X | X |
| 1111 | X | X | X | X |

[Datos CSV](tablas/11-n01-p012-tabla-02.csv)

q1 q0 e1 e0
q1
q0
m
s
0000
0
0
0
X
0001
0
1
1
1
0010
1
0
1
1
0011
X
X
X
X
0100
0
0
1
0
0101
0
1
0
X
0110
1
0
1
1
0111
X
X
X
X
1000
0
0
1
0
1001
0
1
1
0
1010
1
0
0
X
1011
X
X
X
X
1100
X
X
X
X
1101
X
X
X
X
1110
X
X
X
X
1111
X
X
X
X

El próximo paso es la minimización de las tablas de verdad de las entradas de los 
flip-flops y las salidas:

Instituto de Computación - Facultad de Ingeniería - UDELAR
12

### Página PDF 13 {#nota-11-n01-p013}

[Referencia visual de la página original](verificaciones/paginas/11-n01-p013-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

d1

![Recurso de la Nota, página PDF 13; pie pendiente de cotejo](diagramas/11-n01-p013-visual-01.png)

| e e \ q q<br>1 0 1 0 | 00 | 01 | 11 | 10 |
| --- | --- | --- | --- | --- |
| 00 |  |  | X |  |
| 01 |  |  | X |  |
| 11 | X | X | X | X |
| 10 | 1 | 1 | X | 1 |
|  |  |  |  |  |

[Datos CSV](tablas/11-n01-p013-tabla-01.csv)

e1e0 \ q1q0
00
01
11
10
00
X
01
X
11
X
X
X
X
10
1
1
X
1

d1 = e1

d0

![Recurso de la Nota, página PDF 13; pie pendiente de cotejo](diagramas/11-n01-p013-visual-02.png)

| e e \ q q<br>1 0 1 0 | 00 | 01 | 11 | 10 |
| --- | --- | --- | --- | --- |
| 00 |  |  | X |  |
| 01 | 1 | 1 | X | 1 |
| 11 | X | X | X | X |
| 10 |  |  | X |  |

[Datos CSV](tablas/11-n01-p013-tabla-02.csv)

e1e0 \ q1q0
00
01
11
10
00
X
01
1
1
X
1
11
X
X
X
X
10
X

d0 = e0

![Recurso de la Nota, página PDF 13; pie pendiente de cotejo](diagramas/11-n01-p013-visual-03.png)

m

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| e e \ q q<br>1 0 1 0 | 00 |  | 01 | 11 | 10 |
| 00 |  | 1 |  | X | 1 |
| 01 | 1 |  |  | X | 1 |
| 11 | X | X |  | X | X |
| 10 | 1 | 1 |  | X |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |

[Datos CSV](tablas/11-n01-p013-tabla-04.csv)

e1e0 \ q1q0
00
01
11
10
00
1
X
1
01
1
X
1
11
X
X
X
X
10
1
1
X

     m = q'1.e1 + q1.e'1 + q0.e'0 + q'0.e0

s

![Recurso de la Nota, página PDF 13; pie pendiente de cotejo](diagramas/11-n01-p013-visual-04.png)

| E e \ q q<br>1 0 1 0 | 00 |  | 01 | 11 | 10 |
| --- | --- | --- | --- | --- | --- |
| 00 | X |  |  | X |  |
| 01 | 1 |  | X | X |  |
| 11 |  | X | X | X | X |
| 10 | 1 |  | 1 | X | X |
|  |  |  |  |  |  |

[Datos CSV](tablas/11-n01-p013-tabla-05.csv)

E1e0 \ q1q0
00
01
11
10
00
X
X
01
1
X
X
11
X
X
X
X
10
1
1
X
X

    s = e1 + q'1.e0

Instituto de Computación - Facultad de Ingeniería - UDELAR
13

### Página PDF 14 {#nota-11-n01-p014}

[Referencia visual de la página original](verificaciones/paginas/11-n01-p014-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

El circuito queda como se ve en la figura siguiente:

![Recurso de la Nota, página PDF 14; pie pendiente de cotejo](ilustraciones/11-n01-p014-visual-01.png)

Instituto de Computación - Facultad de Ingeniería - UDELAR
14
