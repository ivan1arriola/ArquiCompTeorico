# Capítulo X86 · Intel 8086 {#cap-x86}

::: pendiente
**Base convertida automáticamente; cotejo visual pendiente.** No equivale a una transcripción certificada ni a un capítulo enriquecido.
:::

## Fuente 1: Notas_8086_Microprocesador_General_2011_v2.2

Origen: Material_Curso/Temario/11_Arquitectura_Intel_x86/Notas_8086_Microprocesador_General_2011_v2.2.pdf (blob d51c44462841133f279ed9bf26057b39787a437d).

### Página PDF 1

MICROPOCESADOR 8086

NOTAS DE CURSO

(Versión 2.2)

Arquitectura de Computadores 
Facultad de Ingeniería

### Página PDF 2

Microprocesador 8086
Notas del Curso

ÍNDICE

DIRECCIONAMIENTO DE MEMORIA.............................................................................................................2

MODOS DE DIRECCIONAMIENTO.................................................................................................................3

REGISTRO.......................................................................................................................................................................................3
VALOR o INMEDIATO.....................................................................................................................................................................3
DIRECTO..........................................................................................................................................................................................3
INDIRECTO......................................................................................................................................................................................3
INSTRUCCIONES............................................................................................................................................ 5

CÓDIGO.................................................................................5
ARITMÉTICAS..................................................................................................................................................................................6

ADD....................................................................................6
ADC....................................................................................6
SUB ...................................................................................6
SBB....................................................................................6
MUL....................................................................................7
DIV....................................................................................8
NEG....................................................................................9
CBW....................................................................................9
INC....................................................................................9
DEC...................................................................................10
LÓGICAS........................................................................................................................................................................................11

AND...................................................................................11
OR....................................................................................11
XOR...................................................................................11
NOT...................................................................................12
CMP...................................................................................12
DESPLAZAMIENTO.......................................................................................................................................................................13

SAL/SHL...............................................................................13
SHR...................................................................................14
SAR...................................................................................14
ROL...................................................................................15
ROR...................................................................................16
MOVIMIENTO e I/O........................................................................................................................................................................17

MOV...................................................................................17
IN....................................................................................17
OUT...................................................................................18
MANEJO DE FLAGS......................................................................................................................................................................19

CLC...................................................................................19
STC...................................................................................19
CLI...................................................................................19
STI...................................................................................20
BIFURCACIÓN INCONDICIONAL.................................................................................................................................................21

CALL..................................................................................21
JMP...................................................................................22
RET...................................................................................22
BIFURCACIÓN CONDICIONAL.....................................................................................................................................................23

JA / JNBE (no considera signo)........................................................23
JB / JNAE / JC (no considera signo)...................................................24
JNB / JAE / JNC (no considera signo)..................................................24
JBE/JNA (no considera signo)..........................................................25
JE/JZ ................................................................................25
JG/JNLE (considera signo).............................................................26
JNG/JLE (considera signo).............................................................26
JNE/JNZ...............................................................................27
JNO...................................................................................27
JNS...................................................................................28
JO....................................................................................28
JS....................................................................................29
MANEJO DE STACK......................................................................................................................................................................30

PUSH..................................................................................30
POP...................................................................................30
PUSHF.................................................................................30
POPF..................................................................................31
INTERRUPCIONES.......................................................................................................................................................................32

INT...................................................................................32
IRET..................................................................................32

Arquitectura de Computadores
1
Facultad de Ingeniería

### Página PDF 3

Microprocesador 8086
Notas del Curso

DIRECCIONAMIENTO DE MEMORIA

Los registros del 8086 son de 16 bits, por lo tanto el número de direcciones posibles a 
direccionar con 1 solo registro es:

2
65536
10000
16
10
16
=
=

lo cual representa un total de 64 Kbytes y los valores de direcciones se encuentran en el 
rango de 0 a FFFF.

Para superar este límite se utilizan 2 registros para direccionar memoria: Uno de 
SEGMENTO y otro de DESPLAZAMIENTO (offset) dentro del segmento. La notación 
utilizada para una dirección segmentada es:

SEGMENTO:DESPLAZAMIENTO

La relación entre la dirección de memoria real y la dirección segmentada es:

DIR = SEGMENTO * 16 + DESPLAZAMIENTO

Al multiplicar por 16 se obtienen 4 bits más con lo que ahora se tiene:

2
1048576
100000
20
10
16
=
=

con lo cual tenemos un total de 1024Kb = 1Mb de memoria direccionable. Los valores para 
las direcciones reales se encuentran en el rango 0 a FFFFFh.

Es importante hacer notar que una misma dirección de memoria puede ser direccionada 
con distintos valores de segmento y desplazamiento

Ej:

100:50 = 105:0 =0:1050, trabajando en base 16.

Arquitectura de Computadores
2
Facultad de Ingeniería

### Página PDF 4

Microprocesador 8086
Notas del Curso

MODOS DE DIRECCIONAMIENTO

Se entiende por modos de direccionamiento a las diferentes formas que pueden tomar los 
parámetros de las instrucciones del procesador.

Diferentes autores clasifican en forma distinta los modos de direccionamiento del 8086.

Nosotros distinguiremos fundamentalmente cuatro modos diferentes:

REGISTRO

Un parámetro que direcciona a un registro está utilizando el modo de direccionamiento 
REGISTRO.

Ej:
MOV Ax,Bx

En este ejemplo los dos parámetros direccionan un registro.
VALOR o INMEDIATO

El modo de direccionamiento INMEDIATO es utilizado cuando se hace referencia a un valor 
constante. Este se codifica junto con la instrucción. Es decir dicho parámetro representa a su 
valor y no a una dirección de memoria o un registro que lo contiene.

Ej:
MOV Ax,500

En este ejemplo el número 500 es un parámetro inmediato.
DIRECTO

Se utiliza el modo directo cuando se referencia a una dirección de memoria y la misma esta 
codificada junto con la instrucción.

Ej:

MOV Al,[127]

En este ejemplo el desplazamiento de la dirección de memoria se codifica junto con la 
instrucción y el segmento se asume a DS.

Si MEMORIA es un array de bytes que representa a la memoria la instrucción anterior se 
puede poner como:

Al := MEMORIA[ DS:127 ]
INDIRECTO

Se utiliza el modo directo cuando se referencia a una dirección de memoria a través de uno 
o varios registros

Ej:
MOV Al,[Bx]

Aquí el offset de la dirección de memoria está contenido en el registro Bx y al igual que el 
caso anterior como no se especifica el segmento se asume DS.

Si MEMORIA es un array de bytes que representa a la memoria la instrucción anterior se 
puede poner como:

Al := MEMORIA[ DS:Bx ]

La especificación completa de las expresiones que van dentro de los paréntesis rectos es:

{ Bx | Bp }   [ + { Si | Di } ]   [ + desplazamiento ]     |

{ Si | Di }     [ + desplazamiento ]     |

desplazamiento

Arquitectura de Computadores
3
Facultad de Ingeniería

### Página PDF 5

Microprocesador 8086
Notas del Curso

Donde la expresión entre {} es obligatoria, la expresión entre [] es opcional y el signo | 
implica opción entre dos expresiones.

Fuera del paréntesis recto se puede indicar cual es el registro de segmento usado para 
completar la dirección de memoria. En caso que este no se especifique siempre se asume 
uno por defecto.

 Ejemplos:

Mov Ax, [Bp + 3]

Add [Bx + Si ], 4

Sub Es:[Bx + Di + 5],Dx

En la Tabla 1 se indican las combinaciones posibles entre registros índice y los segmentos 
así como las asignaciones por defecto.

Tabla 1.Combinación entre registros de segmento e indices.

|  | CS | SS | DS | ES |
| --- | --- | --- | --- | --- |
| IP | Si |  |  |  |
| SP |  | si |  |  |
| BP | Prefijo | por defecto | prefijo | prefijo |
| BX | Prefijo | prefijo | por defecto | prefijo |
| SI | Prefijo | prefijo | por defecto | prefijo |
| DI | Prefijo | prefijo | por defecto | por defecto<br>(cadenas) |

[Datos CSV](tablas/X86-n01-p005-tabla-01.csv)

Arquitectura de Computadores
4
Facultad de Ingeniería

### Página PDF 6

Microprocesador 8086
Notas del Curso

INSTRUCCIONES

Para describir a cada una de las instrucciones usaremos el siguiente formato:

CÓDIGO

Formato:
CÓDIGO
op1,
op2

Tipo Args: 
Se indica qué forma puede tomar cada parámetro poniendo debajo del 
mismo una lista de códigos entre paréntesis que definimos así:

A
dirección absoluta inmediata ( 4 bytes )

a
dirección absoluta inmediata ( 2 bytes )

i 
operando inmediato ( 1 o 2 bytes )

d
desplazamiento inmediato ( 1 byte )

r 
registro de uso general ( 8 o 16 bits )

R
registro de uso general ( 16 bits )

m
palabra de memoria ( 1 o 2 bytes )

M
palabra de memoria ( 2 bytes )

W
doble palabra de memoria ( 4 bytes )

CL
el nombre de un registro en particular

Lógica:
Se indica usando pseudo código cual es
 
la lógica de la instrucción.

Descripción:
Descripción de la semántica de la instrucción.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | - | - | - | ? | X | X | X | X |

[Datos CSV](tablas/X86-n01-p006-tabla-01.csv)

En la tabla de Banderas se indica cómo afecta a las flags del procesador la 
ejecución de la instrucción, usando el siguiente código:

X
→ 
afecta siempre el valor de la flag colocando el valor apropiado 
según corresponda.

?
→
el valor de la flag luego de la ejecución de la instrucción es 
indeterminado

-
→
la ejecución de la instrucción no afecta el valor de flag

Arquitectura de Computadores
5
Facultad de Ingeniería

### Página PDF 7

Microprocesador 8086
Notas del Curso

ARITMÉTICAS

ADD

Formato:
ADD
op1,
op2

Tipo Args: 
( r,m) 
(r,m,i)

Lógica:
op
op
op
1
1
2
←
+

Descripción:
Suma los dos operandos y almacena el resultado en op1, por lo tanto 
ambos deben tener el mismo tipo

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | - | - | - | X | X | X | X | X |

[Datos CSV](tablas/X86-n01-p007-tabla-01.csv)

ADC

Formato:
ADC
op1,
op2

Tipo Args: 
( r,m) 
(r,m,i)

Lógica:
op
op
op
c
1
1
2
←
+
+

Descripción:
Idem a ADD pero además suma el valor del carry.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | - | - | - | X | X | X | X | X |

[Datos CSV](tablas/X86-n01-p007-tabla-02.csv)

SUB

Formato:
SUB
op1,
op2

Tipo Args: 
( r,m) 
(r,m,i)

Lógica:
op
op
op
1
1
2
←
−

Descripción: 
Idem a ADD pero realiza la resta en lugar de la suma.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | - | - | - | X | X | X | X | X |

[Datos CSV](tablas/X86-n01-p007-tabla-03.csv)

SBB

Formato:
SBB
op1,
op2

Tipo Args: 
( r,m) 
(r,m,i)

Lógica:
op
op
op
c
1
1
2
←
−
−

Descripción:
Idem a SUB pero además resta el carry.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | - | - | - | X | X | X | X | X |

[Datos CSV](tablas/X86-n01-p007-tabla-04.csv)

Arquitectura de Computadores
6
Facultad de Ingeniería

### Página PDF 8

Microprocesador 8086
Notas del Curso

MUL

Formato:
MUL
op

Tipo Args: 
( r,m)

Lógica:

si op es de tipo byte ⇒

    Ax = Al*op
sino si op es de tipo palabra ⇒

    Dx, Ax = Ax*op
fin si
si la mitad superior del resultado es 0

CF
0
=
sino

CF
1
=
fin si
OF
CF
=

Descripción:
Multiplica sin considerar el signo, el acumulador (Ax o Ax) por el 
operando op según este último sea de tipo byte o palabra.

En caso que op sea de tipo byte ls resultado se almacena en Ax si es de 
tipo palabra se almacena en el par de registros Ax, Dx colocando la parte 
más significativa en Dx.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | - | - | - | ? | ? | ? | ? | X |

[Datos CSV](tablas/X86-n01-p008-tabla-01.csv)

Arquitectura de Computadores
7
Facultad de Ingeniería

### Página PDF 9

Microprocesador 8086
Notas del Curso

DIV

Formato:
DIV
op

Tipo Args: 
( r,m)

Lógica:

si op es de tipo byte ⇒

si Ax div
FFh
  
 op >
⇒
 
 
INT 0
else

Al
Ax div
= 
  
    op 
Ah
Ax mod
= 
  
 op
fin si

fin si
sino si op es de tipo palabra ⇒

si Dx Ax div
FFh
:
  
 op >
⇒
 
 
INT 0
else

Ax
Dx Ax div
= 
  
    
:
op
Dx
Ax mod
= 
  
 op
fin si

Descripción: 
Divide sin considerar el signo, el acumulador Ax por el operando op si 
este último es de tipo byte. Si op es de tipo palabra el número dividido por 
éste es Dx Ax
:
.

En caso que op sea de tipo byte el cociente se almacena en Al y el resto 
en Ah. Si es de tipo palabra el cociente se almacena en Ax y el resto en

Dx

Si el cociente es mayor que el número máximo representable (FFh o FFFFh 
según sea el caso), el resultado queda indefinido y se genera una 
interrupción tipo 0.

Banderas

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ? | - | - | - | ? | ? | ? | ? | ? |

[Datos CSV](tablas/X86-n01-p009-tabla-01.csv)

Arquitectura de Computadores
8
Facultad de Ingeniería

### Página PDF 10

Microprocesador 8086
Notas del Curso

NEG

Formato:
NEG
op

Tipo Args: 
( r,m)

Lógica:

si op es de tipo byte ⇒

op
op
=
−
FFh
op
op
=
+1
sino si op es de tipo palabra ⇒

op
op
=
−
FFFFh
op
op
=
+1
fin si

Descripción:
Calcula el complemento a 2 de op

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | - | - | - | X | X | X | X | X |

[Datos CSV](tablas/X86-n01-p010-tabla-01.csv)

X
-
-
-
X
X
X
X
X
CBW

Formato:
CBW

Lógica:

si Al < 80h

Ah
h
= 00
sino

Ah
FFh
=
fin si

Descripción:
Copia el bit 7 del registro AL en todos los bits del registro AH; es decir 
expande el bit de signo de AL

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p010-tabla-02.csv)

-
-
-
-
-
-
-
-
-
INC

Formato:
INC
op

Tipo Args: 
( r,m)

Lógica:
op
op
=
+1

Descripción:
Incrementa el operando destino.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | - | - | - | X | X | X | X | - |

[Datos CSV](tablas/X86-n01-p010-tabla-03.csv)

Arquitectura de Computadores
9
Facultad de Ingeniería

### Página PDF 11

Microprocesador 8086
Notas del Curso

DEC

Formato:
DEC
op

Tipo Args: 
( r,m)

Lógica:
op
op
=
−1

Descripción:
Decrementa el operando destino.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | - | - | - | X | X | X | X | - |

[Datos CSV](tablas/X86-n01-p011-tabla-01.csv)

Arquitectura de Computadores
10
Facultad de Ingeniería

### Página PDF 12

Microprocesador 8086
Notas del Curso

LÓGICAS

AND

Formato:
AND
op1,
op2

Tipo Args: 
( r,m) 
(r,m,i)

Lógica:

op
op
op
1
1
2
←
∧

CF
OF
0
=
=

Descripción:
Calcula el "y" lógico bit a bit entre op1 y op2 .

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | - | - | - | X | X | ? | X | 0 |

[Datos CSV](tablas/X86-n01-p012-tabla-01.csv)

OR

Formato:
OR
op1,
op2

Tipo Args: 
( r,m) 
(r,m,i)

Lógica:

op
op
op
1
1
2
←
∨

CF
OF
0
=
=

Descripción:
Calcula el "o" lógico inclusivo bit a bit entre op1 y op2

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | - | - | - | X | X | ? | X | 0 |

[Datos CSV](tablas/X86-n01-p012-tabla-02.csv)

XOR

Formato:
XOR
op1,
op2

Tipo Args: 
( r,m) 
(r,m,i)

Lógica:

op
op
op
1
1
2
←
⊗
CF
OF
0
=
=

Descripción:
Calcula el "o" lógico exclusivo bit a bit entre op1 y op2 .

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | - | - | - | X | X | ? | X | 0 |

[Datos CSV](tablas/X86-n01-p012-tabla-03.csv)

Arquitectura de Computadores
11
Facultad de Ingeniería

### Página PDF 13

Microprocesador 8086
Notas del Curso

NOT

Formato:
NOT
op

Tipo Args: 
( r,m)

Lógica: 
op ←¬op

Descripción:
Calcula el complemento a 1 de op . Es decir, cambia unos por cero y ceros 
por unos.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p013-tabla-01.csv)

CMP

Formato:
CMP
op1,
op2

Tipo Args: 
( r,m) 
(r,m,i)

Lógica:
op
op
1
2
−

Descripción:
Resta op1  de op2 pero solo afecta las flags ignorando el resultado. Los 
operandos quedan inalterados pudiéndose consultar las flags mediante una 
operación de bifurcación condicional.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | - | - | - | X | X | X | X | X |

[Datos CSV](tablas/X86-n01-p013-tabla-02.csv)

Arquitectura de Computadores
12
Facultad de Ingeniería

### Página PDF 14

Microprocesador 8086
Notas del Curso

DESPLAZAMIENTO

SAL/SHL

Formato:
SAL
op1,
op2

SHL
op1,
op2

Tipo Args: 
( r,m) 
(1, CL)

Lógica:
corre op1, op2 lugares a la izq.

Ej:
SAL Al,1

a
b
c
d
e
f
g
h
CF

Al

![Recurso de la Nota, página PDF 14; pie pendiente de cotejo](diagramas/X86-n01-p014-visual-01.png)

| a | b | c | d | e | f | g | h |
| --- | --- | --- | --- | --- | --- | --- | --- |

[Datos CSV](tablas/X86-n01-p014-tabla-01.csv)

Antes

?

Al

![Recurso de la Nota, página PDF 14; pie pendiente de cotejo](diagramas/X86-n01-p014-visual-04.png)

| b | c | d | e | f | g | h | 0 |
| --- | --- | --- | --- | --- | --- | --- | --- |

[Datos CSV](tablas/X86-n01-p014-tabla-02.csv)

Despues
b
c
d
e
f
g
h

0
h

Descripción:
Desplaza a la izquierda los bits de op1 el nro. de bits especificado por op2. 
Los bits a la derecha se rellenan con ceros.

Si el nro. de bits a desplazar es 1, se puede especificar directamente. Si es 
mayor que 1 debe cargarse en CL.

CF contiene luego de la ejecución el ultimo bit de op1 en ser desplazado 
"fuera" de la representación.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | - | - | - | X | X | ? | X | X |

[Datos CSV](tablas/X86-n01-p014-tabla-03.csv)

Arquitectura de Computadores
13
Facultad de Ingeniería

### Página PDF 15

Microprocesador 8086
Notas del Curso

SHR

Formato:
SHR
op1,
op2

Tipo Args: 
( r,m) 
(1, CL)

Lógica:
corre op1, op2 lugares a la der.

Ej:
SHR Al,1

?
Al

CF

| a | b | c | d | e | f | g | h |
| --- | --- | --- | --- | --- | --- | --- | --- |

[Datos CSV](tablas/X86-n01-p015-tabla-01.csv)

![Recurso de la Nota, página PDF 15; pie pendiente de cotejo](diagramas/X86-n01-p015-visual-02.png)

Antes

Al

| 0 | a | b | c | d | e | f | g |
| --- | --- | --- | --- | --- | --- | --- | --- |

[Datos CSV](tablas/X86-n01-p015-tabla-02.csv)

![Recurso de la Nota, página PDF 15; pie pendiente de cotejo](diagramas/X86-n01-p015-visual-05.png)

Despues

0
a
b
c
d
e
f
g
h

Descripción:
Desplaza a la derecha los bits de op1 el nro. de bits especificado por op2. 
Los bits a la derecha se rellenan con ceros.

Si el nro. de bits a desplazar es 1, se puede especificar directamente. Si es 
mayor que 1 debe cargarse en CL.

CF contiene luego de la ejecución el ultimo bit de op1 en ser desplazado 
"fuera" de la representación.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | - | - | - | X | X | ? | X | X |

[Datos CSV](tablas/X86-n01-p015-tabla-03.csv)

X
-
-
-
X
X
?
X
X
SAR

Formato:
SAR
op1,
op2

Tipo Args: 
( r,m) 
(1, CL)

Lógica:
corre op1, op2 lugares a la derecha expandiendo el signo.

Ej:
SAR Al,1

Al

CF

| a | b | c | d | e | f | g | h |
| --- | --- | --- | --- | --- | --- | --- | --- |

[Datos CSV](tablas/X86-n01-p015-tabla-04.csv)

![Recurso de la Nota, página PDF 15; pie pendiente de cotejo](diagramas/X86-n01-p015-visual-08.png)

Antes

?

Al

| a | a | b | c | d | e | f | g |
| --- | --- | --- | --- | --- | --- | --- | --- |

[Datos CSV](tablas/X86-n01-p015-tabla-05.csv)

![Recurso de la Nota, página PDF 15; pie pendiente de cotejo](diagramas/X86-n01-p015-visual-11.png)

Despues
a

a
b
c
d
e
f
g
h

Descripción:
Desplaza a la derecha los bits de op1 el nro. de bits especificado por op2. 
Los bits a la derecha se rellenan con el signo del primero operando.

Si el nro. de bits a desplazar es 1, se puede especificar directamente. Si es 
mayor que 1 debe cargarse en CL.

CF contiene luego de la ejecución el ultimo bit de op1 en ser desplazado 
"fuera" de la representación.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | - | - | - | X | X | ? | X | X |

[Datos CSV](tablas/X86-n01-p015-tabla-06.csv)

Arquitectura de Computadores
14
Facultad de Ingeniería

### Página PDF 16

Microprocesador 8086
Notas del Curso

ROL

Formato:
ROL
op1,
op2

Tipo Args: 
( r,m) 
(1, CL)

Lógica:
rota op1, op2 lugares a la izquierda.

Ej:
ROL Al,1

a
b
c
d
e
f
g
h
CF

Al

![Recurso de la Nota, página PDF 16; pie pendiente de cotejo](diagramas/X86-n01-p016-visual-01.png)

| a | b | c | d | e | f | g | h |
| --- | --- | --- | --- | --- | --- | --- | --- |

[Datos CSV](tablas/X86-n01-p016-tabla-01.csv)

Antes

?

Al

![Recurso de la Nota, página PDF 16; pie pendiente de cotejo](diagramas/X86-n01-p016-visual-04.png)

| b | c | d | e | f | g | h | a |
| --- | --- | --- | --- | --- | --- | --- | --- |

[Datos CSV](tablas/X86-n01-p016-tabla-02.csv)

Despues
b
c
d
e
f
g
h
a
a

Descripción:
Rota a la izquierda los bits de op1 el numero de bits especificado por op2

Si el nro. de bits a desplazar es 1, se puede especificar directamente. Si es 
mayor que 1 debe cargarse en CL.

CF contiene luego de la ejecución el ultimo bit de op1 en ser desplazado 
"fuera" de la representación.

OF contiene el xor del CF con el bit más significativo del resultado.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | - | - | - | - | - | - | - | X |

[Datos CSV](tablas/X86-n01-p016-tabla-03.csv)

Arquitectura de Computadores
15
Facultad de Ingeniería

### Página PDF 17

Microprocesador 8086
Notas del Curso

ROR

Formato:
ROR
op1,
op2

Tipo Args: 
( r,m) 
(1, CL)

Lógica:
rota op1, op2 lugares a la izquierda.

Ej:
ROR Al,1

?
Al

CF

| a | b | c | d | e | f | g | h |
| --- | --- | --- | --- | --- | --- | --- | --- |

[Datos CSV](tablas/X86-n01-p017-tabla-01.csv)

![Recurso de la Nota, página PDF 17; pie pendiente de cotejo](diagramas/X86-n01-p017-visual-02.png)

Antes

Al

| h | a | b | c | d | e | f | g |
| --- | --- | --- | --- | --- | --- | --- | --- |

[Datos CSV](tablas/X86-n01-p017-tabla-02.csv)

![Recurso de la Nota, página PDF 17; pie pendiente de cotejo](diagramas/X86-n01-p017-visual-05.png)

Despues
a
b
c
d
e
f
g

h

Descripción:
Rota a la derecha los bits de op1 el numero de bits especificado por op2

Si el nro. de bits a desplazar es 1, se puede especificar directamente. Si es 
mayor que 1 debe cargarse en CL.

CF contiene luego de la ejecución el ultimo bit de op1 en ser desplazado 
"fuera" de la representación.

OF contiene el xor del CF con el bit menos significativo del resultado.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | - | - | - | - | - | - | - | X |

[Datos CSV](tablas/X86-n01-p017-tabla-03.csv)

Arquitectura de Computadores
16
Facultad de Ingeniería

### Página PDF 18

Microprocesador 8086
Notas del Curso

MOVIMIENTO e I/O

MOV

Formato:
MOV
op1,
op2

Tipo Args: 
( r,m) 
(r,m,i)

Lógica:
op
op
1
2
←

Descripción:
Transfiere un byte o una palabra desde el operando fuente al operando 
destino.
Ambos operandos deben ser del mismo tipo (byte o palabra). 
El contenido especificado por el elemento fuente se copia sobre el 
elemento destino, quedando inalterado el elemento fuente.

Atención: 
No se puede mover memoria a memoria.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p018-tabla-01.csv)

IN

Formato:
IN
op1,
op2

Tipo Args:
(AL, AX) 
(i,DX)

Lógica:

si op1 = Al

Al = I/ O(op )
2
sino si op1 = AX

Ax = I/ O(op )
2
fin si

Descripción:
Transfiere un byte o una palabra de una puerta de entrada del procesador 
al registro Al o Ax, respectivamente.

El nro. de la puerta se puede especificar mediante:

•
Un valor fijo (de o a 255).

•
Un valor variable, el contenido en el registro Dx (de 0 a 65535), 
pudiéndose acceder a 64K puertas de entrada.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p018-tabla-02.csv)

Arquitectura de Computadores
17
Facultad de Ingeniería

### Página PDF 19

Microprocesador 8086
Notas del Curso

OUT

Formato:
OUT
op1,
op2

Tipo Args:
(i,DX) 
(Al, Ax)

Lógica:

si op1 = Al

I/ O(op )
2 = Al
sino si op1 = Ax

I/ O(op )
2 = Ax
fin si

Descripción:
Transfiere un byte o una palabra desde el registro Al o Ax a una puerta de 
salida del procesador

El nro. de la puerta se puede especificar mediante:

•
Un valor fijo (de o a 255).

•
Un valor variable, el contenido en el registro Dx ( de 0 a 65535), 
pudiéndose acceder a 64K puertas de salida.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p019-tabla-01.csv)

Arquitectura de Computadores
18
Facultad de Ingeniería

### Página PDF 20

Microprocesador 8086
Notas del Curso

MANEJO DE FLAGS

CLC

Formato:
CLC

Lógica:
CF := 0

Descripción:
Borra la bandera de acarreo (CF) sin afectar a ninguna otra bandera.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | 0 |

[Datos CSV](tablas/X86-n01-p020-tabla-01.csv)

STC

Formato:
STC

Lógica:
CF := 1

Descripción: 
Pone en 1 la bandera de acarreo (CF) sin afectar a ninguna otra bandera.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | 1 |

[Datos CSV](tablas/X86-n01-p020-tabla-02.csv)

CLI

Formato:
CLI

Lógica:
IF := 0

Descripción: 
Borra la bandera de activación de interrupciones (IF) y desactiva las 
interrupciones enmascarables (las que aparecen sobre la linea INTR del 
procesador).

•
Las interrupciones enmascarables se pueden activar o desactivar.

•
Las interrupciones no enmascarables (las que aparecen sobre la 
linea NMI) no se pueden desactivar.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | 0 | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p020-tabla-03.csv)

Arquitectura de Computadores
19
Facultad de Ingeniería

### Página PDF 21

Microprocesador 8086
Notas del Curso

STI

Formato:
STI

Lógica:
IF := 1

Descripción:
Pone en 1 la bandera de activación de interrupciones (IF) y activa las 
interrupciones enmascarables (las que aparecen sobre la linea INTR del 
procesador)

Una interrupción pendiente no será reconocida hasta que no se haya 
ejecutado la instrucción que sigue a STI.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | 1 | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p021-tabla-01.csv)

Arquitectura de Computadores
20
Facultad de Ingeniería

### Página PDF 22

Microprocesador 8086
Notas del Curso

BIFURCACIÓN INCONDICIONAL

CALL

Formato:
CALL
op1

Tipo Args: 
(R,M,a,A,W)

Lógica:

Si llamada FAR

PUSH CS
PUSH IP
CS := segmento op1
IP := offset op1
sino { llamada NEAR }

PUSH IP
IP := op1
fin si

Descripción: 
Modifica el flujo de control, cambiando el puntero de programa (CS:IP) a la 
dirección indicada por op1, guardando previamente en la pila la dirección 
de la instrucción siguiente, para volver a esta instrucción una vez ejecutado 
el procedimiento.

El procedimiento llamado puede estar:

•
Dentro del mismo segmento (llamada NEAR). En este caso, se 
almacena en la pila el desplazamiento de la instrucción siguiente.

•
En otro segmento (llamada FAR). En este caso se almacena en la 
pila primero el segmento y segundo el desplazamiento de la 
instrucción siguiente.

La llamada puede ser a su vez:

•
Directa, es decir op1 es el valor a asignar a el puntero de 
instrucción. Se supone siempre un salto NEAR a menos que se 
indique lo contrario.

•
Indirecta, es decir op1 contiene la dirección de memoria donde se 
encuentra el valor a asignar al puntero de instrucción. Si se utiliza 
WORD PTR, el contenido es la nueva dirección o desplazamiento. 
Si en cambio se utiliza DWORD PTR la primera palabra contiene el 
desplazamiento y la segunda el segmento. De esta forma se 
pueden hacer llamadas NEAR o FAR, respectivamente.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p022-tabla-01.csv)

Arquitectura de Computadores
21
Facultad de Ingeniería

### Página PDF 23

Microprocesador 8086
Notas del Curso

JMP

Formato:
JMP
op1

Tipo Args: 
(R,M,a,A,W)

Lógica:

Si llamada FAR

CS := segmento op1
IP := offset op1
sino

IP := op1
fin si

Descripción:
Igual al CALL sin guardar la dirección de retorno en el stack:

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p023-tabla-01.csv)

RET

Formato:
RET

Lógica:

POP IP
si procedimiento FAR

POP CS
fin si

Descripción:
Retorna de un procedimiento invocado por un CALL, utilizando como 
dirección de retorno el valor almacenado en el tope del stack.

El ensamblador genera un RET distinto según el procedimiento sea NEAR 
o FAR:

•
SI es NEAR se asume que en el tope del STACK contiene el nuevo 
valor de IP.

•
SI es FAR se asume que en el tope del STACK contiene el nuevo 
valor de IP y luego esta el nuevo valor de CS.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p023-tabla-02.csv)

Arquitectura de Computadores
22
Facultad de Ingeniería

### Página PDF 24

Microprocesador 8086
Notas del Curso

BIFURCACIÓN CONDICIONAL

Este conjunto de instrucciones se utilizan para efectuar un salto CONDICIONAL a una 
dirección de memoria ubicada en el segmento CS a una distancia menor a 128 bytes de la 
instrucción actual.

Todas verifican cierta condición que deben cumplir algunos bits del registro de flags para 
realizar la transferencia de control. Si dicha condición no se cumple entonces el salto no se 
realiza.

JA / JNBE (no considera signo)

Formato:
JA
op1
(Jump Above)

JNBE 
op1
(Jump Not Below or Equal)

Tipo Args: 
(d)

Lógica:

Si CF = 0  y  ZF = 0

IP 
+ IP
←op1

Descripción:
Transfiere el control a la instrucción (IP + op1) si se cumple la condición 
CF=0 y ZF=0.

El desplazamiento es un valor con signo de 8 bits, es decir esta 
comprendido entre -128 y 127.

Ej:

CMP a,b
; comparar a y b

JA  DIR.
; saltar a DIR si a > b

; sin considerar signo

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p024-tabla-01.csv)

Arquitectura de Computadores
23
Facultad de Ingeniería

### Página PDF 25

Microprocesador 8086
Notas del Curso

JB / JNAE / JC (no considera signo)

Formato:
JB
op1

JNAE
op1

JC
op1

Tipo Args: 
(d)

Lógica:

Si CF = 1

IP 
+ IP
←op1

Descripción:
Transfiere el control a la instrucción (IP + op1) si se cumple la condición 
CF=1 .

El desplazamiento es un valor con signo de 8 bits, es decir esta 
comprendido entre -128 y 127.

Ej:

CMP a,b
; comparar a y b

JC  DIR.
; saltar a DIR si a < b
; sin considerar signo

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p025-tabla-01.csv)

JNB / JAE / JNC (no considera signo)

Formato:
JNB
op1

JAE
op1

Tipo Args: 
(d)

Lógica:

Si CF = 0

IP 
+ IP
←op1

Descripción:
Transfiere el control a la instrucción (IP + op1) si se cumple la condición 
CF=0 .

El desplazamiento es un valor con signo de 8 bits, es decir esta 
comprendido entre -128 y 127.

Ej:

CMP a,b
; comparar a y b

JNB  DIR.
; saltar a DIR si a ≥ b

; sin considerar signo

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p025-tabla-02.csv)

Arquitectura de Computadores
24
Facultad de Ingeniería

### Página PDF 26

Microprocesador 8086
Notas del Curso

JBE/JNA (no considera signo)

Formato:
JBE
op1

JNA
op1

Tipo Args: 
(d)

Lógica:

Si CF = 1 o ZF = 1

IP 
+ IP
←op1

Descripción:
Transfiere el control a la instrucción (IP + op1) si se cumple la condición 
CF=1 o ZF=1.

El desplazamiento es un valor con signo de 8 bits, es decir esta 
comprendido entre -128 y 127.

Ej:

CMP a,b
; comparar a y b

JNA  DIR.
; saltar a DIR si a ≤ b

; sin considerar signo

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p026-tabla-01.csv)

JE/JZ

Formato:
JE
op1

JZ
op1

Tipo Args: 
(d)

Lógica:

Si ZF = 1

IP 
+ IP
←op1

Descripción:
Transfiere el control a la instrucción (IP + op1) si se cumple la condición 
ZF=1 .

El desplazamiento es un valor con signo de 8 bits, es decir esta 
comprendido entre -128 y 127.

Ej:

CMP a,b
; comparar a y b

JC  DIR.
; saltar a DIR si a = b

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p026-tabla-02.csv)

Arquitectura de Computadores
25
Facultad de Ingeniería

### Página PDF 27

Microprocesador 8086
Notas del Curso

JG/JNLE (considera signo)

Formato:
JG
op1

JNLE
op1

Tipo Args: 
(d)

Lógica:

Si ZF = 0  y  SF = OF

IP 
+ IP
←op1

Descripción:
Transfiere el control a la instrucción (IP + op1) si se cumple la condición 
ZF=0 y SF=OF .

El desplazamiento es un valor con signo de 8 bits, es decir esta 
comprendido entre -128 y 127.

Ej:

CMP a,b
; comparar a y b

JG  DIR.
; saltar a DIR si a > b

; considerando el signo

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p027-tabla-01.csv)

JNG/JLE (considera signo)

Formato:
JNG
op1

JLE
op1

Tipo Args: 
(d)

Lógica:

Si ZF = 1  o  SF 
 OF
≠
IP 
+ IP
←op1

Descripción:
Transfiere el control a la instrucción (IP + op1) si se cumple la condición 
ZF=1 y SF≠OF .

El desplazamiento es un valor con signo de 8 bits, es decir esta 
comprendido entre -128 y 127.

Ej:

CMP a,b
; comparar a y b

JNG  DIR.
; saltar a DIR si a ≤ b

; considerando el signo

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p027-tabla-02.csv)

Arquitectura de Computadores
26
Facultad de Ingeniería

### Página PDF 28

Microprocesador 8086
Notas del Curso

JNE/JNZ

Formato:
JNE
op1

JNZ
op1

Tipo Args: 
(d)

Lógica:

Si ZF = 0

IP 
+ IP
←op1

Descripción:
Transfiere el control a la instrucción (IP + op1) si se cumple la condición 
ZF=0 .

El desplazamiento es un valor con signo de 8 bits, es decir esta 
comprendido entre -128 y 127.

Ej:

CMP a,b
; comparar a y b

JNE  DIR.
; saltar a DIR si a ≠ b

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p028-tabla-01.csv)

JNO

Formato:
JNO
op1

Tipo Args: 
(d)

Lógica:

Si OF = 0

IP 
+ IP
←op1

Descripción:
Transfiere el control a la instrucción (IP + op1) si se cumple la condición 
OF=0 .

El desplazamiento es un valor con signo de 8 bits, es decir esta 
comprendido entre -128 y 127.

Ej:

ADD a,b
; a=a+b

JNO  DIR.
; saltar a DIR si no hubo overflow

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p028-tabla-02.csv)

Arquitectura de Computadores
27
Facultad de Ingeniería

### Página PDF 29

Microprocesador 8086
Notas del Curso

JNS

Formato:
JNS
op1

Tipo Args: 
(d)

Lógica:

Si SF = 0

IP 
+ IP
←op1

Descripción:
Transfiere el control a la instrucción (IP + op1) si se cumple la condición 
SF=0 .

El desplazamiento es un valor con signo de 8 bits, es decir esta 
comprendido entre -128 y 127.

Ej:

CMP a,b
; comparar a y b

JNS  DIR.
; saltar a DIR si a ≥ b

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p029-tabla-01.csv)

JO

Formato:
JO
op1

Tipo Args: 
(d)

Lógica:

Si OF = 1

IP 
+ IP
←op1

Descripción:
Transfiere el control a la instrucción (IP + op1) si se cumple la condición 
OF=1.

El desplazamiento es un valor con signo de 8 bits, es decir esta 
comprendido entre -128 y 127.

Ej:

ADD a,b
; a=a+b

JO  DIR.
; saltar a DIR si hubo overflow

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p029-tabla-02.csv)

Arquitectura de Computadores
28
Facultad de Ingeniería

### Página PDF 30

Microprocesador 8086
Notas del Curso

JS

Formato:
JS
op1

Tipo Args: 
(d)

Lógica:

Si SF = 1

IP 
+ IP
←op1

Descripción:
Transfiere el control a la instrucción (IP + op1) si se cumple la condición 
SF=0 .

El desplazamiento es un valor con signo de 8 bits, es decir esta 
comprendido entre -128 y 127.

Ej:

CMP a,b
; comparar a y b

JNS  DIR.
; saltar a DIR si a < b

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p030-tabla-01.csv)

Arquitectura de Computadores
29
Facultad de Ingeniería

### Página PDF 31

Microprocesador 8086
Notas del Curso

MANEJO DE STACK

El stack del 8086 está implementado utilizando fundamentalmente las operaciones PUSH 
y POP conjuntamente con los registros SS y SP.

El tope del stack está apuntado por SS:SP y las operaciones PUSH y POP los actualizan 
de forma de obtener la semántica de stack como veremos más adelante.

PUSH

Formato:
PUSH 
op1

Tipo Args: 
(R,M)

Lógica:

SP=SP-2
MOV SS:[SP],op1

Descripción:
Decrementa el puntero del stack, SP y transfiere la palabra especificada 
por op1 a la dirección SS:SP

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p031-tabla-01.csv)

POP

Formato:
POP 
op1

Tipo Args: 
(R,M)

Lógica:

MOV op1,SS:[SP]
SP=SP+2

Descripción:
Transfiere la palabra en tope del stack al operando op1 y luego incrementa 
el puntero del stack, SP.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p031-tabla-02.csv)

PUSHF

Formato:
PUSHF

Lógica:

SP=SP-2
MOV SS:[SP],FLAGS

Descripción:
Coloca el registro de flags en al tope del stack.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p031-tabla-03.csv)

Arquitectura de Computadores
30
Facultad de Ingeniería

### Página PDF 32

Microprocesador 8086
Notas del Curso

POPF

Formato:
POPF

Lógica:

SP=SP-2
MOV FLAGS, SS:[SP]

Descripción:
Restaura los registros de flags desde el tope del stack.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | X | X | X | X | X | X | X | X |

[Datos CSV](tablas/X86-n01-p032-tabla-01.csv)

Arquitectura de Computadores
31
Facultad de Ingeniería

### Página PDF 33

Microprocesador 8086
Notas del Curso

INTERRUPCIONES

La tabla de interrupciones del 8086 se encuentra en la dirección absoluta 0 y ocupa el 
primer kilobyte de memoria.

Dicha tabla posee 256 entradas de 4 bytes cada una. La entrada i-ésima de esta tabla 
posee la dirección de memoria del manejador de la interrupción i. Los primeros 2 bytes 
corresponden al offset del manejador y los últimos 2 corresponden al segmento del mismo.

INT

Formato:
INT
op1

Tipo Args: 
(i)

Lógica:

PUSHF
IF=0
TF=0
CALL FAR tabla_int( op1 )

Descripción:
Genera una interrupción software tipo op1.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | x | x | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p033-tabla-01.csv)

IRET

Formato:
IRET

Lógica:

RET
POPF

Descripción:
Retorna de una interrupción. Funciona en forma equivalente al RET 
utilizado para retornar de una llamada CALL con la diferencia que esta 
instrucción restaura las flags del stack antes de retornar.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | x | x | x | x | x | x | x | x |

[Datos CSV](tablas/X86-n01-p033-tabla-02.csv)

Arquitectura de Computadores
32
Facultad de Ingeniería

## Fuente 2: Notas_8086_Parte1_Ensamblador_y_Memoria_2016

Origen: Material_Curso/Temario/11_Arquitectura_Intel_x86/Notas_8086_Parte1_Ensamblador_y_Memoria_2016.pdf (blob 7e30c6a6db718f959ea6d092992d9738552f5007).

### Página PDF 1

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control |  |
| --- | --- |
| Intel 8086<br>Departamento de Arquitectura1<br>1Instituto de Computaci´on<br>Facultad de Ingenier´ıa<br>Universidad de la Repu´blica<br>Arquitectura de Computadoras, 2016 |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p001-tabla-01.csv)

### Página PDF 2

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control |  |
| --- | --- |
| Temas<br>1 Lenguaje ensamblador Constantes, instrucciones y<br>2 Introducci´on etiquetas<br>3 Memoria Directivas<br>Registros Ejemplos<br>Segmentaci´on 6 Estructuras de Control<br>Stack Introducci´on<br>4 Instrucciones IF<br>Set de instrucciones IF-ELSE<br>Formato de Instrucci´on While<br>5 Assembler 8086 Anidado<br>Generalidades Recomendaciones |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p002-tabla-01.csv)

### Página PDF 3

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control |  |
| --- | --- |
| Lenguajes<br>Lenguaje de alto nivel.<br>Lenguaje ensamblador.<br>Lenguaje m´aquina. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p003-tabla-01.csv)

### Página PDF 4

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control |  |
| --- | --- |
| Por qu´e estudiar lenguajes ensamblador<br>Clarifica la ejecuci´on de instrucciones.<br>Muestra como los datos se almacenan en memoria.<br>Muestran como interactuar con el SO, el procesador y la E/S.<br>Clarifican como los programas acceden a los dispositivos<br>externos.<br>Mejora el desempen˜o como programador de alto nivel. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p004-tabla-01.csv)

### Página PDF 5

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control |  |
| --- | --- |
| Lenguaje ensamblador<br>Lenguaje de programaci´on alejado un paso del lenguaje<br>m´aquina.<br>Cada instrucci´on ensamblador se traduce a una u´nica<br>instrucci´on m´aquina.<br>Depende del hardware.<br>El programador debe conocer la arquitectura. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p005-tabla-01.csv)

### Página PDF 6

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control |  |
| --- | --- |
| Desventajas<br>Tiempo de desarrollo.<br>Confiabilidad y seguridad<br>Debugging y verificaci´on.<br>Mantenimiento.<br>Portabilidad.<br>Los compiladores han mejorado mucho en los u´ltimos an˜os. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p006-tabla-01.csv)

### Página PDF 7

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control |  |
| --- | --- |
| Ventajas<br>Debugging y verificaci´on.<br>Desarrollo de compiladores.<br>Sistemas embebidos.<br>Drivers y c´odigo del sistema.<br>Acceder a instrucciones no accesible desde los lenguajes de<br>alto nivel.<br>Optimizar el taman˜o del c´odigo.<br>Optimizar el c´odigo en tiempo de ejecuci´on. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p007-tabla-01.csv)

### Página PDF 8

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control |  |
| --- | --- |
| Assembler, Linker y Loader<br>Assembler, herramienta (programa utilitario) que traduce<br>lenguaje ensamblador a lenguaje m´aquina.<br>Compiler, herramienta que convierte un programa de un<br>lenguaje de programaci´on a lenguaje m´aquina (c´odigo objeto).<br>Linker, herramienta que combina uno o m´as c´odigos objetos<br>en un u´nico archivo que contiene c´odigo cargable (loadable) o<br>co´digo ejecutable.<br>Loader, herramienta que copia un programa ejecutable en<br>memoria para su ejecuci´on. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p008-tabla-01.csv)

### Página PDF 9

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control |  |
| --- | --- |
| Assembler, Linker y Loader |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p009-tabla-01.csv)

### Página PDF 10

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control |  |
| --- | --- |
| Historia<br>Desarrollado a fines de la d´ecada de 1970, es el pilar de la<br>exitosisima familia x86 de Intel.<br>Una variante de este dispositivo, el 8088, fue el utilizado en el IBM<br>PC.<br>Los procesadores modernos de Intel au´n responden a las ideas<br>b´asicas del 8086. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p010-tabla-01.csv)

### Página PDF 11

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control |  |
| --- | --- |
| Historia<br>Intel se bas´o en la compatibilidad hacia atr´as para dar soportes a<br>software ya existente como estrategia comercial.<br>Eso impact´o en el disen˜o de la arquitectura enormemente. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p011-tabla-01.csv)

### Página PDF 12

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control |  |
| --- | --- |
| Intel 8086 |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p012-tabla-01.csv)

### Página PDF 13

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control |  |
| --- | --- |
| Caracter´ısticas<br>Procesador de 16 bits.<br>Memoria segmentada.<br>12 registros visibles, con personalidad.<br>Little Endian.<br>Disen˜o CISC, incluyendo instrucciones de multiplicaci´on y<br>divisi´on enteras.<br>Stack por Hardware. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p013-tabla-01.csv)

### Página PDF 14

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control |  |
| --- | --- |
| Ancho de Palabra<br>Es un procesador de 16 bits, o sea, su camino de datos tiene un<br>ancho de 16 bits. Esto incluye Registros, ALU y buses internos.<br>Diferentes implementaciones trabajan hacia el exterior con una<br>cantidad diferente de bits (8088 trabaja con buses de 8).<br>Cuando digamos palabra, nos referiremos a 16 bits. La memoria en<br>un sistema x86 se direcciona de a byte.<br>Nota: 216 == 65536 |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p014-tabla-01.csv)

### Página PDF 15

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control |  |
| --- | --- |
| Intro Instrucciones<br>Brevemente, en Intel 8086, las instrucciones aceptan a lo sumo dos<br>operandos.<br>Ejemplo<br>ADD AX, BX ; Realiza AX = AX + BX<br>MOV CX, AX ; Realiza CX = AX<br>NOT CX ; Realiza CX = !CX<br>M´as adelante retomaremos el tema |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p015-tabla-01.csv)

### Página PDF 16

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Registros<br>Segmentaci´on<br>Stack |
| --- | --- |
| Registros<br>12 registros visibles: CS, DS, SS, ES, AX, BX, CX, DX, SI, DI, SP<br>y BP<br>Son registros visibles pero no de uso gen´erico.<br>Registros parcialmente visibles: FLAGS e IP |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p016-tabla-01.csv)

### Página PDF 17

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Registros<br>Segmentaci´on<br>Stack |
| --- | --- |
| Descripci´on Registros<br>CS, DS, SS, ES: Registros de segmento. Code, Data, Stack y<br>Extra Segments.<br>AX, BX, CX, DX: Registros de uso general. Acumulator, Base,<br>Counter y Data.<br>SP y BP: Registros Stack y Base Pointer. Implementaci´on de<br>stack.<br>SI y DI: Registros Source y Destination Index. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p017-tabla-01.csv)

### Página PDF 18

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Registros<br>Segmentaci´on<br>Stack |
| --- | --- |
| Registros de 8 bits<br>Los registros X permiten acceder a su parte alta o baja<br>independientemente.<br>Los registros High y Low. Ej: CH se corresponde con la parte alta<br>de CX.<br>Ejemplo<br>mov CH, 1<br>mov CL, 0<br>; CX vale 0x0100 |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p018-tabla-01.csv)

### Página PDF 19

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Registros<br>Segmentaci´on<br>Stack |
| --- | --- |
| Flags<br>Existe un registro parcialmente visible en donde se almacenan bits<br>de resultado y configuraci´on.<br>La CPU lo actualiza de acuerdo al resultado de algunas<br>instrucciones. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p019-tabla-01.csv)

### Página PDF 20

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Registros<br>Segmentaci´on<br>Stack |
| --- | --- |
| Flags<br>Esto permite conocer caracter´ısticas de un resultado (¿es cero?) y<br>del CPU (¿est´an habilitadas las interrupciones?).<br>Para implementar estructuras de control (if, while, for) utilizaremos<br>saltos condicionales, en base a las flags. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p020-tabla-01.csv)

### Página PDF 21

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Registros<br>Segmentaci´on<br>Stack |
| --- | --- |
| Fundamento segmentaci´on<br>Con direcciones de 16 bits, se pueden direccionar u´nicamente 64<br>KB.<br>Para sobreponerse a esto, se accede a la memoria de manera<br>segmentada pero con direcciones de 20 bits que permiten acceder<br>a 1MB.<br>No por esto deja de ser de 16 bits la arquitectura. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p021-tabla-01.csv)

### Página PDF 22

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Registros<br>Segmentaci´on<br>Stack |
| --- | --- |
| Funcionamiento<br>Se disponen 4 registros de segmento (CS, DS, SS y ES) que se<br>utilizaran exclusivamente para el acceso a memoria.<br>Para acceder a memoria siempre utilizamos un registro de<br>segmento, el cual se multiplicar´a por 16 y se sumar´a a la direcci´on<br>indicada.<br>Direcci´on final [20] = Registro de segmento * 24 + Direcci´on Indicada |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p022-tabla-01.csv)

### Página PDF 23

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Registros<br>Segmentaci´on<br>Stack |
| --- | --- |
| Segmentos<br>Esto de facto genera segmentos en la memoria.<br>Si CS = 0x3100, su segmento abarca desde 0x31000 hasta<br>0x40FFF.<br>Esto es una construcci´on y no un elemento visible en los datos de<br>la memoria. Puede existir solapamiento, incluso completo. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p023-tabla-01.csv)

### Página PDF 24

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Registros<br>Segmentaci´on<br>Stack |
| --- | --- |
| Vista |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p024-tabla-01.csv)

### Página PDF 25

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Registros<br>Segmentaci´on<br>Stack |
| --- | --- |
| Ejercicio Segmentos<br>Si quisiera guardar un dato en la direcci´on f´ısica 0x31002, dados<br>los siguientes valores de registro de segmento. ¿Cu´al deber´ıa ser la<br>direcci´on segmentada?<br>Ejemplo<br>CS=0x3200<br>DS=0x5200<br>ES=0x3000<br>SS=0x0100 |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p025-tabla-01.csv)

### Página PDF 26

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Registros<br>Segmentaci´on<br>Stack |
| --- | --- |
| Direcciones segmentadas<br>Desplazamiento |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p026-tabla-01.csv)

### Página PDF 27

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Registros<br>Segmentaci´on<br>Stack |
| --- | --- |
| Direcciones segmentadas<br>Segmento |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p027-tabla-01.csv)

### Página PDF 28

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Registros<br>Segmentaci´on<br>Stack |
| --- | --- |
| Endianess<br>Una palabra de memoria es un byte, una palabra del CPU son 2.<br>¿C´omo se dispone cuando se guarda en memoria?<br>El endianess como se almacena en memoria una palabra de la<br>arquitectura de taman˜o mayor.<br>Little endian indica que en la posici´on menor, va el byte<br>menos significativo.<br>Big endian indica que en la posici´on menor, va el byte m´as<br>significativo. (Internet) |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p028-tabla-01.csv)

### Página PDF 29

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Registros<br>Segmentaci´on<br>Stack |
| --- | --- |
| Ejercicio Segmentos<br>Si ejecutamos el siguiente c´odigo:<br>Ejemplo<br>mov AX, 0x1234<br>mov ES:[0x1000], AX<br>¿Qu´e hay en ES:[0x1001]? |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p029-tabla-01.csv)

### Página PDF 30

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Registros<br>Segmentaci´on<br>Stack |
| --- | --- |
| Introducci´on<br>La arquitectura Intel provee como herramienta para el programador<br>un stack implementado por hardware sobre memoria.<br>Este stack es un elemento central en la arquitectura, principalmente<br>en el pasaje de par´ametros y la invocaci´on a funciones. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p030-tabla-01.csv)

### Página PDF 31

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Registros<br>Segmentaci´on<br>Stack |
| --- | --- |
| Funcionamiento<br>El stack se encuentra implementado en hardware como una pila<br>circular en el Stack Segmenta (SS) mediante dos punteros:<br>Stack Pointer, es el puntero a la u´ltima posici´on ocupada del<br>Stack.<br>Base Pointer, para direccionar en el stack.<br>Las posiciones del stack siempre ocupan dos bytes,<br>independientemente del taman˜o del dato que se inserta. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p031-tabla-01.csv)

### Página PDF 32

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Registros<br>Segmentaci´on<br>Stack |
| --- | --- |
| Instrucciones<br>Con la instrucci´on PUSH agregaremos datos al stack.<br>Ejemplo<br>PUSH AX; Inserta el contenido del registro AX<br>; en el tope del stack. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p032-tabla-01.csv)

### Página PDF 33

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Registros<br>Segmentaci´on<br>Stack |
| --- | --- |
| Instrucciones<br>Con la instrucci´on POP los retiraremos hacia otra posici´on. El<br>destino puede ser un registro u otra posici´on de memoria.<br>Ejemplo<br>POP CX; Carga en CX el contenido en el tope del stack.<br>POP ES:[BX]; Carga en la posici´on de memoria ES*16 +BX<br>; el contenido del tope del stack. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p033-tabla-01.csv)

### Página PDF 34

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Registros<br>Segmentaci´on<br>Stack |
| --- | --- |
| Ejemplo |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p034-tabla-01.csv)

### Página PDF 35

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Registros<br>Segmentaci´on<br>Stack |
| --- | --- |
| Ejemplo |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p035-tabla-01.csv)

### Página PDF 36

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Set de instrucciones<br>Formato de Instrucci´on |
| --- | --- |
| Set de Instrucciones<br>Intel 8086 es una arquitectura tipo CISC, set de instrucciones<br>amplio. Ej: CMPS, MUL<br>Instrucciones con accesos a memoria impl´ıcitos, duraci´on variable y<br>de largo variable.<br>Provee instrucciones:<br>Aritm´eticas (ADD, SUB, INC)<br>Lo´gicas (AND, OR, XOR)<br>Control (JMP, JZ)<br>Transferencia de datos (MOV, IN, OUT, PUSH, POP)<br>Configuraci´on (STI, CLI) |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p036-tabla-01.csv)

### Página PDF 37

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Set de instrucciones<br>Formato de Instrucci´on |
| --- | --- |
| Caracter´ısticas b´asicas<br>Provee instrucciones:<br>Codificadas en largo variable (1 a 6 bytes).<br>Aceptan (a lo sumo) 2 operandos.<br>M´aximo 1 operando puede ser memoria.<br>Su formato nemot´ecnico es INSTR op1, op2 |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p037-tabla-01.csv)

### Página PDF 38

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Set de instrucciones<br>Formato de Instrucci´on |
| --- | --- |
| Modos de direccionamiento<br>Inmediato - mov AX, 2<br>Directo a Registro - mov AX, 2<br>Directo a Memoria - mov AX, ES:[0x200]<br>Indirecto por registro - mov AX, ES:[BX]<br>Indizado - mov AX, ES:[BX+SI] |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p038-tabla-01.csv)

### Página PDF 39

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Set de instrucciones<br>Formato de Instrucci´on |
| --- | --- |
| Codificaci´on |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p039-tabla-01.csv)

### Página PDF 40

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Generalidades<br>Constantes, instrucciones y etiquetas<br>Directivas<br>Ejemplos |
| --- | --- |
| Introducci´on<br>Veremos una versi´on b´asica de assembler Intel 8086.<br>Un programa escrito en assembler 8086 se compone de:<br>Comentarios<br>Constantes<br>Instrucciones<br>Etiquetas<br>Directivas<br>Con esto, el ensamblador generar´a el bitcode necesario. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p040-tabla-01.csv)

### Página PDF 41

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Generalidades<br>Constantes, instrucciones y etiquetas<br>Directivas<br>Ejemplos |
| --- | --- |
| Comentarios<br>Todo lo que se encuentre luego de un car´acter ; se toma como un<br>comentario.<br>Ejemplo<br>ADD AX, BX ; Esto es un comentario<br>; Esto tambi´en es un comentario<br>; MOV CX, AX esto no es una instrucci´on |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p041-tabla-01.csv)

### Página PDF 42

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Generalidades<br>Constantes, instrucciones y etiquetas<br>Directivas<br>Ejemplos |
| --- | --- |
| Constantes<br>Utilizado para indicar datos constantes y datos iniciales.<br>Binarios, octales y hexadecimales<br>001101b<br>664o<br>FE53h o 0xFE53<br>Enteros<br>23<br>-120<br>Strings<br>‘‘c’’<br>‘‘Hola mundo!’’ |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p042-tabla-01.csv)

### Página PDF 43

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Generalidades<br>Constantes, instrucciones y etiquetas<br>Directivas<br>Ejemplos |
| --- | --- |
| Instrucciones<br>Las instrucciones se escribir´an una a continuaci´on de la otra, el<br>ensamblador las traducir´a a bytes y concatenar´a en memoria de la<br>misma forma.<br>Cada instrucci´on tiene un largo variable, por lo que no es f´acil<br>saber cuanto ocupa un programa o una instrucci´on en memoria.<br>Lista fundamental en la cartilla del curso (disponible en ex´amenes<br>y pruebas). |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p043-tabla-01.csv)

### Página PDF 44

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Generalidades<br>Constantes, instrucciones y etiquetas<br>Directivas<br>Ejemplos |
| --- | --- |
| Instrucciones<br>ADD en la notas |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p044-tabla-01.csv)

### Página PDF 45

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Generalidades<br>Constantes, instrucciones y etiquetas<br>Directivas<br>Ejemplos |
| --- | --- |
| Etiquetas<br>Utilizado para tener referencias accesibles a diferentes posiciones<br>de memoria de datos o c´odigo.<br>Referencia la primera posici´on del dato o instrucci´on a<br>continuaci´on.<br>Pueden estar formadas por letras y nu´meros. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p045-tabla-01.csv)

### Página PDF 46

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Generalidades<br>Constantes, instrucciones y etiquetas<br>Directivas<br>Ejemplos |
| --- | --- |
| Etiquetas |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p046-tabla-01.csv)

### Página PDF 47

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Generalidades<br>Constantes, instrucciones y etiquetas<br>Directivas<br>Ejemplos |
| --- | --- |
| Directivas<br>Utilizado para indicar datos constantes y datos iniciales.<br>EQU<br>DB, DW, DDW, DUP<br>PROC y ENDP |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p047-tabla-01.csv)

### Página PDF 48

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Generalidades<br>Constantes, instrucciones y etiquetas<br>Directivas<br>Ejemplos |
| --- | --- |
| EQU<br>EQU se utiliza para definir constantes y atajos para programar.<br>Ejemplo<br>max posiciones EQU 8<br>_<br>tam arreglo EQU max posiciones * 4<br>_ _ |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p048-tabla-01.csv)

### Página PDF 49

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Generalidades<br>Constantes, instrucciones y etiquetas<br>Directivas<br>Ejemplos |
| --- | --- |
| DB, DW, DDW<br>DB, DW y DDW se utilizan para declarar datos inicializados. Byte,<br>Word y Double Word respectivamente.<br>Ejemplo<br>db 0x93 ; un byte con valor 0x93<br>db 0x94,0x95,0x96,0x97 ; cuatro bytes consecutivos<br>db ’q’ ; un byte con el valor ascii de q<br>dw 0x5A0 ; 0xA0 0x05<br>dw ’abc’ ; 4 bytes con 0x61 0x62 0x63 0x00<br>ddw 0x12345678 ; ocho bytes 0x78 0x56 0x34 0x12 |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p049-tabla-01.csv)

### Página PDF 50

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Generalidades<br>Constantes, instrucciones y etiquetas<br>Directivas<br>Ejemplos |
| --- | --- |
| DUP<br>DUP permite repetir declaraciones.<br>Ejemplo<br>db 5 dup(0x93) ; 5 bytes con valor 0x93<br>dw 3 dup(0x5A0) ; 6 bytes 0xA0 0x05 0xA0 0x05 0xA0 0x05 |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p050-tabla-01.csv)

### Página PDF 51

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Generalidades<br>Constantes, instrucciones y etiquetas<br>Directivas<br>Ejemplos |
| --- | --- |
| PROC y ENDP<br>Marcan el principio y fin de procedimientos.<br>Para definir un procedimiento<br>Ejemplo<br>nombreProc PROC<br>ADD AX, ...<br>...<br>nombreProc ENDP |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p051-tabla-01.csv)

### Página PDF 52

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Generalidades<br>Constantes, instrucciones y etiquetas<br>Directivas<br>Ejemplos |
| --- | --- |
| Ejemplo 1<br>Intercambiar el contenido de AX y BX.<br>intercambiar PROC<br>push AX<br>mov AX, BX<br>pop BX<br>ret<br>intercambiar ENDP |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p052-tabla-01.csv)

### Página PDF 53

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Generalidades<br>Constantes, instrucciones y etiquetas<br>Directivas<br>Ejemplos |
| --- | --- |
| Ejemplo 2<br>Calcular la suma de una posici´on en memoria con AX y guardar en<br>otra.<br>; En DS push AX<br>operandoMem dw ... add AX, [BX]<br>resultadoMem dw 0 mov BX, resultadoMem<br>mov [BX], AX<br>; En CS pop AX<br>sumaMem PROC ret<br>; Cargo dir en BX sumaMem ENDP<br>mov BX, operandoMem |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p053-tabla-01.csv)

### Página PDF 54

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Introduccio´n<br>IF<br>IF-ELSE<br>While<br>Anidado<br>Recomendaciones |
| --- | --- |
| Introducci´on<br>Para implementar algoritmos, precisamos controlar el flujo de<br>nuestro programa.<br>La siguiente instrucci´on a ejecutar por el CPU puede que no sea la<br>que est´a a continuaci´on. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p054-tabla-01.csv)

### Página PDF 55

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Introduccio´n<br>IF<br>IF-ELSE<br>While<br>Anidado<br>Recomendaciones |
| --- | --- |
| Introducci´on<br>Para esto, contamos en assembler con las instrucciones de salto.<br>Mediante su combinaci´on y estructurando el c´odigo<br>adecuadamente, lograremos compilar estructuras de control de alto<br>nivel. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p055-tabla-01.csv)

### Página PDF 56

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Introduccio´n<br>IF<br>IF-ELSE<br>While<br>Anidado<br>Recomendaciones |
| --- | --- |
| CMP<br>La instrucci´on CMP es u´til (aunque no indispensable) para compilar<br>estructuras de control.<br>Nos permite comparar dos operandos, sin necesidad de almacenar<br>el resultado aunque si modificando las flags.<br>Realiza una resta entre los operandos y descarta el resultado. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p056-tabla-01.csv)

### Página PDF 57

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Introduccio´n<br>IF<br>IF-ELSE<br>While<br>Anidado<br>Recomendaciones |
| --- | --- |
| Jumps<br>Las instrucciones de salto (jumps) son imprescindibles para<br>compilar estructuras de control.<br>T´ıpicamente:<br>Si estamos frente a una bifurcaci´on, tomaremos un salto hacia<br>delante en el c´odigo.<br>Si estamos frente al final de un bucle, tomaremos un salto<br>hacia atr´as en el c´odigo. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p057-tabla-01.csv)

### Página PDF 58

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Introduccio´n<br>IF<br>IF-ELSE<br>While<br>Anidado<br>Recomendaciones |
| --- | --- |
| Jumps<br>Las instrucciones de salto (jumps) pueden ser condicionales o<br>incondicionales:<br>El salto incondicional (JMP) se toma siempre.<br>Los saltos condicionales se toman de acuerdo al valor de una<br>condici´on, las cuales se calculan de acuerdo al valor de las<br>flags.<br>JZ - Jump If Zero<br>JNZ - Jump If Not Zero<br>JA - Jump If Above (Sin signo)<br>JG - Jump If Great (Con signo)<br>JNLE - Jump If Not Less or Equal (Con signo)<br>. . . |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p058-tabla-01.csv)

### Página PDF 59

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Introduccio´n<br>IF<br>IF-ELSE<br>While<br>Anidado<br>Recomendaciones |
| --- | --- |
| IF<br>¿C´omo es una estructura IF? |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p059-tabla-01.csv)

### Página PDF 60

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Introduccio´n<br>IF<br>IF-ELSE<br>While<br>Anidado<br>Recomendaciones |
| --- | --- |
| Alto Nivel<br>En alto nivel, u´nicamente si la condici´on es verdadera ejecutaremos<br>un cierto bloque de c´odigo. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p060-tabla-01.csv)

### Página PDF 61

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Introduccio´n<br>IF<br>IF-ELSE<br>While<br>Anidado<br>Recomendaciones |
| --- | --- |
| Ensamblador<br>En ensamblador, si la condici´on no es cierta, nos saltearemos un<br>cierto bloque de c´odigo. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p061-tabla-01.csv)

### Página PDF 62

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Introduccio´n<br>IF<br>IF-ELSE<br>While<br>Anidado<br>Recomendaciones |
| --- | --- |
| Ejemplo<br>Ejercicio:<br>Implementar una funci´on que reciba en AX un nu´mero y devuelva<br>en DX 1 si es mu´ltiplo de 4 o 0 en caso contrario |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p062-tabla-01.csv)

### Página PDF 63

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Introduccio´n<br>IF<br>IF-ELSE<br>While<br>Anidado<br>Recomendaciones |
| --- | --- |
| IF-ELSE<br>¿C´omo es una estructura IF-ELSE? |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p063-tabla-01.csv)

### Página PDF 64

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Introduccio´n<br>IF<br>IF-ELSE<br>While<br>Anidado<br>Recomendaciones |
| --- | --- |
| Alto Nivel<br>En alto nivel, si una condici´on es verdadera se ejecutar´a un cierto<br>bloque de c´odigo. Si no, se ejecutar´a otro bloque de c´odigo. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p064-tabla-01.csv)

### Página PDF 65

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Introduccio´n<br>IF<br>IF-ELSE<br>While<br>Anidado<br>Recomendaciones |
| --- | --- |
| Ensamblador |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p065-tabla-01.csv)

### Página PDF 66

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Introduccio´n<br>IF<br>IF-ELSE<br>While<br>Anidado<br>Recomendaciones |
| --- | --- |
| Ejemplo<br>Ejercicio:<br>Implementar una funci´on que reciba en AX una letra y devuelva en<br>DX 1 si es anterior a la ’Z’. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p066-tabla-01.csv)

### Página PDF 67

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Introduccio´n<br>IF<br>IF-ELSE<br>While<br>Anidado<br>Recomendaciones |
| --- | --- |
| WHILE<br>¿C´omo es una estructura WHILE? |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p067-tabla-01.csv)

### Página PDF 68

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Introduccio´n<br>IF<br>IF-ELSE<br>While<br>Anidado<br>Recomendaciones |
| --- | --- |
| Alto Nivel<br>En alto nivel, si una condici´on es verdadera se ejecutar´a un cierto<br>bloque de c´odigo. Al terminar, volver´a a evaluarse la condici´on.<br>Siempre que sea falsa, no se ejecutar´a el bloque de c´odigo y se<br>seguir´a a continuaci´on. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p068-tabla-01.csv)

### Página PDF 69

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Introduccio´n<br>IF<br>IF-ELSE<br>While<br>Anidado<br>Recomendaciones |
| --- | --- |
| Ensamblador |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p069-tabla-01.csv)

### Página PDF 70

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Introduccio´n<br>IF<br>IF-ELSE<br>While<br>Anidado<br>Recomendaciones |
| --- | --- |
| Anidado<br>Es posible anidar estructuras de control. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p070-tabla-01.csv)

### Página PDF 71

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Introduccio´n<br>IF<br>IF-ELSE<br>While<br>Anidado<br>Recomendaciones |
| --- | --- |
| Claridad del c´odigo<br>Es importante mantener el c´odigo claro mientras se realiza en<br>papel.<br>Es f´acil perderse y confundir saltos, olvidarse etiquetas, etc. . .<br>M´as au´n en un examen. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p071-tabla-01.csv)

### Página PDF 72

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Introduccio´n<br>IF<br>IF-ELSE<br>While<br>Anidado<br>Recomendaciones |
| --- | --- |
| Evitar condiciones complejas<br>Al escribir c´odigo de alto nivel, hay que tratar de estar atento a no<br>utilizar condiciones extremadamente complejas o de muchos<br>t´erminos en las estructuras de control.<br>Es f´acil confundirse y perderse. M´as au´n en un examen. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p072-tabla-01.csv)

### Página PDF 73

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Introduccio´n<br>IF<br>IF-ELSE<br>While<br>Anidado<br>Recomendaciones |
| --- | --- |
| Evitar anidaciones excesivas<br>Al escribir c´odigo de alto nivel, hay que tratar de estar atento a no<br>utilizar estructuras de control anidadas en exceso.<br>Es f´acil perderse y confundir saltos, olvidarse etiquetas, etc. . .<br>M´as au´n en un examen. |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p073-tabla-01.csv)

### Página PDF 74

| Lenguaje ensamblador<br>Introducci´on<br>Memoria<br>Instrucciones<br>Assembler 8086<br>Estructuras de Control | Introduccio´n<br>IF<br>IF-ELSE<br>While<br>Anidado<br>Recomendaciones |
| --- | --- |
| Preguntas |  |
| Departamento de Arquitectura | Intel 8086 |

[Datos CSV](tablas/X86-n02-p074-tabla-01.csv)

## Fuente 3: Notas_8086_Parte2_Funciones_y_Datos_2016

Origen: Material_Curso/Temario/11_Arquitectura_Intel_x86/Notas_8086_Parte2_Funciones_y_Datos_2016.pdf (blob e66cbc6be3ed9097c0bdf8d3bed4e0b31c177f30).

### Página PDF 1

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on |  |
| --- | --- |
| Funciones y Datos en Intel 8086<br>Departamento de Arquitectura1<br>1Instituto de Computaci´on<br>Facultad de Ingenier´ıa<br>Universidad de la Repu´blica<br>Arquitectura de Computadoras, 2016 |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p001-tabla-01.csv)

### Página PDF 2

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on |  |
| --- | --- |
| Temas<br>3 Funciones<br>1 Variables<br>Instrucciones y directivas<br>2 Tipos de datos Invocaci´on<br>Tipos at´omicos Contexto de Ejecuci´on<br>Tipos estructurados Pasaje de Par´ametros<br>Tipos compuestos 4 Recursi´on |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p002-tabla-01.csv)

### Página PDF 3

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on |  |
| --- | --- |
| Introducci´on<br>Por definici´on, una variable es un espacio en memoria con un<br>nombre asignado.<br>En alto nivel todos conocemos el concepto de variable. En<br>assembler, esto se mapea a posiciones de memoria con una<br>etiqueta.<br>El tipo de una variable de alto nivel se refleja en el taman˜o que<br>ocupan en memoria.<br>Tampoco hay new o delete, son funciones de alto nivel. |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p003-tabla-01.csv)

### Página PDF 4

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on |  |
| --- | --- |
| Tipos en memoria |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p004-tabla-01.csv)

### Página PDF 5

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on |  |
| --- | --- |
| ¿Co´mo se compila?<br>Las variables siempre tendr´an una posici´on de memoria asignada.<br>En base a su alcance, decidiremos si almacenarla en memoria,<br>stack o un registro. |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p005-tabla-01.csv)

### Página PDF 6

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on |  |
| --- | --- |
| Alcance<br>Una variable con un alcance (scope) corto, podremos ubicarla<br>u´nicamente en un registro.<br>Una variable global, s´ı o s´ı debe tener un espacio en memoria<br>principal.<br>Veremos m´as sobre esto al ver funciones. |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p006-tabla-01.csv)

### Página PDF 7

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on |  |
| --- | --- |
| Programaci´on bajo nivel<br>Impasse<br>Hay ”malas pr´acticas”de programaci´on en alto nivel que son<br>necesarias en bajo nivel.<br>while (true)<br>Variables globales<br>goto/jmp<br>Es importante tener en cuenta la diferencia de herramientas y<br>objetivos! |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p007-tabla-01.csv)

### Página PDF 8

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Tipos ato´micos<br>Tipos estructurados<br>Tipos compuestos |
| --- | --- |
| Introducci´on<br>A pesar de que varios de los conceptos vertidos aqu´ı son de alcance<br>general, nos restringiremos a la arquitectura Intel 8086. |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p008-tabla-01.csv)

### Página PDF 9

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Tipos ato´micos<br>Tipos estructurados<br>Tipos compuestos |
| --- | --- |
| Tipos B´asicos<br>char (1 byte)<br>short y unsigned short (2 bytes) |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p009-tabla-01.csv)

### Página PDF 10

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Tipos ato´micos<br>Tipos estructurados<br>Tipos compuestos |
| --- | --- |
| Punteros<br>Los punteros en Intel 8086 pueden ser:<br>en el mismo segmento (2 bytes para el desplazamiento)<br>en otro segmento (4 bytes, 2 desplazamiento y 2 segmento)<br>Usualmente trabajaremos con punteros en el mismo segemento. |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p010-tabla-01.csv)

### Página PDF 11

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Tipos ato´micos<br>Tipos estructurados<br>Tipos compuestos |
| --- | --- |
| Compilar Arreglos<br>Para compilar un arreglo en Intel, disponemos un elemento del<br>arreglo a continuaci´on del otro.<br>Cada elemento del arreglo ocupa lo que ocupa el tipo de datos del<br>arreglo. |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p011-tabla-01.csv)

### Página PDF 12

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Tipos ato´micos<br>Tipos estructurados<br>Tipos compuestos |
| --- | --- |
| Manipular arreglos<br>Sumar 10 elementos de un arreglo de enteros que comienza en<br>[BX]<br>Ejemplo<br>MOV SI, 0 ADD AX, [BX+SI]<br>MOV AX, 0 ADD SI, 2 ; Tama~no elem<br>MOV CX, 0 INC CX ; Posici´on<br>evaluar: JMP evaluar<br>CMP CX, 10 fin: ...<br>JE fin |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p012-tabla-01.csv)

### Página PDF 13

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Tipos ato´micos<br>Tipos estructurados<br>Tipos compuestos |
| --- | --- |
| Arreglo en memoria |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p013-tabla-01.csv)

### Página PDF 14

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Tipos ato´micos<br>Tipos estructurados<br>Tipos compuestos |
| --- | --- |
| Compilar Structs<br>Para compilar un struct en Intel, disponemos un elemento del<br>struct continuaci´on del otro en el orden que son declarados.<br>El struct ocupa la suma de lo que ocupan sus elementos. |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p014-tabla-01.csv)

### Página PDF 15

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Tipos ato´micos<br>Tipos estructurados<br>Tipos compuestos |
| --- | --- |
| Manipular Structs<br>Acceso a los componentes de un struct ubicado en [BX]<br>struct ejemplo{ ; si BX apunta al incio<br>short x, y; mov AX, [BX] ; x<br>char a, b; mov AX, [BX+2] ; y<br>}; mov AX, [BX+4] ; a<br>// ocupa 6 bytes mov AX, [BX+5] ; b |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p015-tabla-01.csv)

### Página PDF 16

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Tipos ato´micos<br>Tipos estructurados<br>Tipos compuestos |
| --- | --- |
| Manipular Structs<br>Acceso a los componentes de un struct ubicado en [BX]<br>struct ejemplo{ ; si BX apunta al incio<br>short x, y; mov AX, [BX] ; x<br>char a, b; mov AX, [BX+2] ; y<br>};<br>// ocupa 6 bytes<br>mov AX, [BX+4] ; a<br>mov AX, [BX+5] ; b |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p016-tabla-01.csv)

### Página PDF 17

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Tipos ato´micos<br>Tipos estructurados<br>Tipos compuestos |
| --- | --- |
| Struct en memoria |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p017-tabla-01.csv)

### Página PDF 18

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Tipos ato´micos<br>Tipos estructurados<br>Tipos compuestos |
| --- | --- |
| Compilar Tipos Compuestos<br>Nos referimos como tipos compuestos aquellos que utilizan m´as de<br>un tipo estructurado en su definici´on.<br>Para compilarlos, seguiremos las pautas planteadas para cada uno<br>de los tipos, teniendo en cuenta u´nicamente que sus componentes<br>no son tipos b´asicos. |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p018-tabla-01.csv)

### Página PDF 19

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Tipos ato´micos<br>Tipos estructurados<br>Tipos compuestos |
| --- | --- |
| Manipular Tipos Compuestos<br>Sumar 10 componentes enteros de un arreglo de structs que<br>comienza en [BX]<br>typedef struct{ evaluar:<br>char a; CMP CX, 10<br>short x; JE fin<br>} ejemplo; ADD AX, [BX+SI+1]<br>ejemplo arreglo[10]; ADD SI, 3 ; Tama~no elem<br>INC CX ; Posici´on<br>; arreglo JMP evaluar<br>MOV SI, 0 fin: ...<br>MOV AX, 0<br>MOV CX, 0 |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p019-tabla-01.csv)

### Página PDF 20

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Tipos ato´micos<br>Tipos estructurados<br>Tipos compuestos |
| --- | --- |
| Ejemplo en memoria |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p020-tabla-01.csv)

### Página PDF 21

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Introducci´on<br>Como la mayor´ıa de las arquitecturas, Intel 8086 incluye un<br>mecanismo para implementar funciones y llamados.<br>Difiere de un flujo condicional en cuanto a que se retorna luego de<br>un llamado. |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p021-tabla-01.csv)

### Página PDF 22

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Llamado Funciones<br>¿C´omo es la secuencia de pasos en este programa?<br>Ejemplo<br>int sumar(int a, int b){<br>return a+b;<br>}<br>int main(){<br>...<br>int dato = sumar(4,5);<br>...<br>} |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p022-tabla-01.csv)

### Página PDF 23

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Llamado Funciones<br>1 Pasar par´ametros 4 y 5<br>2 Saltar a la funci´on suma<br>3 Ejecutar la funcio´n suma<br>4 Pasar resultado a devolver<br>5 Volver al punto de invocaci´on<br>6 Asignar a dato el resultado<br>7 . . . |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p023-tabla-01.csv)

### Página PDF 24

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Pasaje de par´ametros<br>Al llamar una funci´on, es posible pasar los par´ametros mediante<br>dos formas:<br>1 Por REGISTRO. Se cargan los par´ametros en registros antes<br>de hacer el llamado.<br>2 Por STACK. Se hace PUSH de los par´ametros antes de hacer<br>el llamado.<br>El retorno del resultado es an´alogo. Veremos esto m´as adelante. |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p024-tabla-01.csv)

### Página PDF 25

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Stack<br>El mecanismo para el llamado de funciones en Intel es<br>naturalmente el stack.<br>Es la herramienta que provee la arquitectura para guardar el<br>contexto del llamador (en particular, la posici´on actual). |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p025-tabla-01.csv)

### Página PDF 26

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Instrucciones<br>Las dos instrucciones para implementar llamados a funciones son:<br>1 CALL: Realiza el llamado.<br>2 RET: Devuelve el control al llamador. |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p026-tabla-01.csv)

### Página PDF 27

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| CALL<br>CALL permite invocar una rutina definida mediante la directiva<br>PROC.<br>Para esto, sencillamente realiza el PUSH de la posici´on actual en la<br>ejecucio´n y salta a la etiqueta.<br>1 PUSH IP<br>2 JMP funcion |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p027-tabla-01.csv)

### Página PDF 28

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| CALL FAR<br>Si para invocar la rutina se debe cambiar el valor de CS, el call<br>modifica su comportamiento.<br>Hace PUSH adem´as del IP, del CS.<br>1 PUSH CS<br>2 PUSH IP<br>3 JMP funcion (nuevo CS e IP) |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p028-tabla-01.csv)

### Página PDF 29

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| RET<br>RET nos permite volver al punto anterior de ejecuci´on.<br>Para esto, toma del tope del stack la direcci´on de retorno y vuelve<br>hacia all´ı.<br>1 POP IP<br>Notar que el RET asume que lo que se encuentra en el tope del<br>stack, es la direcci´on de retorno. Si es otra cosa el sistema tendr´a<br>un comportamiento desconocido.<br>¿Qu´e pasa si hay que retornar de un CALL FAR? |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p029-tabla-01.csv)

### Página PDF 30

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Ejemplo Invocaci´on<br>Ejemplo<br>int sumar(int a, int b){<br>return a+b;<br>}<br>int main(){<br>...<br>int dato = sumar(4,5);<br>...<br>} |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p030-tabla-01.csv)

### Página PDF 31

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Compilar funcion<br>Definimos el protocolo de recibir los par´ametros en AX y BX<br>respectivamente, devolviendo el resultado en AX<br>Ejemplo<br>proc SUMAR:<br>add AX, BX<br>ret<br>endproc<br>proc main:<br>...<br>mov AX, 4<br>mov BX, 5<br>call SUMAR<br>; AX es 9 |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p031-tabla-01.csv)

### Página PDF 32

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Contexto de Ejecuci´on<br>¿Qu´e es el contexto de ejecuci´on?<br>El contexto de ejecuci´on consiste en el valor de los registros del<br>CPU. Esto incluye los registros de datos as´ı como los registros de<br>estado.<br>Este concepto tambi´en existe en alto nivel y se relaciona con el<br>alcance de una variable. |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p032-tabla-01.csv)

### Página PDF 33

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Alto Nivel<br>Cuando llamamos una funci´on en c´odigo alto nivel, al retornar,<br>nuestras variables valen lo mismo antes y despu´es del llamado.<br>Ejemplo<br>int sumar(int a, int b){<br>// Nada de lo que se haga aqui<br>// modifica previoDato<br>return a+b;<br>}<br>int dato = sumar(4,5);<br>// previoDato == 8<br>return;<br>} |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p033-tabla-01.csv)

### Página PDF 34

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| ¿Qu´e pasa en bajo nivel?<br>En Intel, al ejecutar una funci´on el valor de los registros (contexto)<br>no se preserva autom´aticamente como en alto nivel. |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p034-tabla-01.csv)

### Página PDF 35

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Bajo nivel<br>Cuando llamamos una funci´on en Intel, al retornar, los registros<br>pueden cambiar.<br>Ejemplo<br>proc SUMAR: proc main:<br>xor CX, CX mov CX, 30<br>add AX, BX mov AX, 4<br>ret mov BX, 5<br>endproc call SUMAR<br>; AX es 9 y CX es 0! |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p035-tabla-01.csv)

### Página PDF 36

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Firmas de funciones en Intel y pasaje de par´ametros<br>Veremos esto en detalle m´as adelante, pero una funci´on debe<br>especificar como recibe par´ametros, cu´al es su comportamiento<br>respecto al contexto y d´onde devuelve su resultado. |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p036-tabla-01.csv)

### Página PDF 37

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Preservar el contexto<br>En Intel, el mecanismo para preservar el contexto es el stack.<br>Intel preserva el contexto m´ınimo de la funci´on ”padre”, esto es, el<br>punto de ejecuci´on previo a la llamada (a d´onde volver luego).<br>El programador debe preservar manualmente el contexto y<br>restaurarlo, pero es una tarea opcional. |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p037-tabla-01.csv)

### Página PDF 38

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| C´omo preservar el contexto?<br>En t´erminos generales, el procedimiento es:<br>1 Al comenzar la funci´on, almacenar en el stack el valor de<br>todos los registros que se utilizan.<br>2 Ejecutar el cuerpo de la funci´on<br>3 Restaurar desde el stack en orden inverso los registros.<br>4 Retornar (el tope del stack debe contener el valor del IP<br>anterior!)<br>Existen excepciones, por ejemplo si un registro se utiliza para<br>devolver el resultado (como AX en la suma). |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p038-tabla-01.csv)

### Página PDF 39

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| No preserva contexto<br>Ejemplo<br>proc SUMAR: proc main:<br>xor CX, CX mov CX, 30<br>add DX, DX mov DX, 40<br>add AX, BX mov AX, 4<br>ret mov BX, 5<br>endproc call SUMAR<br>; AX = 9, BX = 5,<br>; CX = 0, DX = 80 |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p039-tabla-01.csv)

### Página PDF 40

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Preserva contexto<br>Ejemplo<br>proc SUMAR: proc main:<br>push CX mov CX, 30<br>push DX mov DX, 40<br>xor CX, CX mov AX, 4<br>xor DX, DX mov BX, 5<br>add AX, BX call SUMAR<br>pop DX ; AX = 9, BX = 5,<br>pop CX ; CX = 30, DX = 40<br>ret<br>endproc |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p040-tabla-01.csv)

### Página PDF 41

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Introducci´on<br>Como ya se mencion´o, el pasaje de par´ametros y resultados puede<br>hacerse tanto por stack como por registros.<br>Las funciones pueden utilizar simult´aneamente ambos mecanismos. |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p041-tabla-01.csv)

### Página PDF 42

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Pasaje por registros<br>Al definir una funci´on, podemos especificar los registros utilizados<br>para el intercambio de informaci´on.<br>Para el caso de sumar del u´ltimo ejemplo anterior:<br>Ejemplo<br>SUMAR es una funcio´n que preserva el contexto, recibe en AX y<br>BX los operandos a sumar y retorna en AX el valor de la suma. |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p042-tabla-01.csv)

### Página PDF 43

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Inconvenientes<br>El pasaje de par´ametros y resultados por registros tiene varios<br>inconvenientes:<br>1 Pocos Registros La cantidad de par´ametros a pasar es muy<br>limitada.<br>2 Liberar registros para resultadoPara retornar resultados, el<br>llamador debe liberar registros. |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p043-tabla-01.csv)

### Página PDF 44

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Pasaje por stack<br>El mecanismo m´as flexible para el pasaje de par´ametros y retorno<br>de resultados es el stack.<br>El esquema b´asico para el llamado de una funci´on que recibe y<br>devuelve los par´ametros por stack es:<br>1 PUSH de par´ametros Antes de invocar la funci´on, se realiza<br>el push de los par´ametros.<br>2 Invocaci´on La rutina invocada puede o no preservar el<br>contexto.<br>3 Retrono y POP de resultados Al retornar al llamador, en el<br>tope del stack se encuentran los resultados. |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p044-tabla-01.csv)

### Página PDF 45

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Especificaci´on pasaje por stack<br>Al especificar la firma de la funci´on, en el caso de utilizar el stack<br>para el pasaje de par´ametros se debe especificar la cantidad y el<br>orden de los mismos. Aplica lo mismo para el resultado.<br>Notar que la cantidad de par´ametros y resultados son<br>independientes.<br>Ejemplo<br>DIV-ENTERA es una funci´on que preserva el contexto, recibe en el<br>stack DIVIDENDO y DIVISOR con el u´ltimo en el tope. Devuelve<br>RESTO y COCIENTE con el u´ltimo en el tope. |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p045-tabla-01.csv)

### Página PDF 46

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Especificaci´on pasaje por stack<br>Otra manera de expresar lo mismo es abusar un poco la<br>notaci´on. . .<br>Ejemplo<br>push DIVIDENDO ; push op1<br>push DIVISOR ; push op2<br>call DIV ENTERA<br>_<br>pop COCIENTE ; pop res1<br>pop RESTO ; pop res2 |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p046-tabla-01.csv)

### Página PDF 47

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Accediendo a los par´ametros<br>Al pasar los par´ametros por stack, surge la inc´ognita de c´omo los<br>podemos acceder. Notar que la direcci´on de retorno es lo que la<br>rutina tiene en el tope del stack.<br>Ejemplo<br>... call DIV ENTERA<br>_<br>mov CX, 1705 pop AX ; AX = 284<br>push CX pop BX ; BX = 1<br>mov CX, 6 ...<br>push CX |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p047-tabla-01.csv)

### Página PDF 48

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Accediendo a los par´ametros |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p048-tabla-01.csv)

### Página PDF 49

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Accediendo a los par´ametros |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p049-tabla-01.csv)

### Página PDF 50

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Accediendo a los par´ametros<br>DIV-ENTERA ejecuta su contenido y . . . |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p050-tabla-01.csv)

### Página PDF 51

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Accediendo a los par´ametros |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p051-tabla-01.csv)

### Página PDF 52

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Accediendo a los par´ametros con BP<br>Para poder manipular el stack y sus par´ametros, utilizaremos BP.<br>Cargaremos BP con un valor conocido (SP) que nos permita<br>acceder a otras posiciones del stack. |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p052-tabla-01.csv)

### Página PDF 53

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Accediendo a los par´ametros con BP<br>Ejemplo<br>PROC DIV-ENTERA ; SS:[BP+4] -> Divisor<br>push BP ;respaldo BP ; SS:[BP+6] -> Dividendo<br>mov BP, SP ; BP=SP ...<br>; SS:[BP] -> BP anterior<br>; SS:[BP+2] -> IP retorno<br>_ |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p053-tabla-01.csv)

### Página PDF 54

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Accediendo a los par´ametros con BP |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p054-tabla-01.csv)

### Página PDF 55

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Accediendo a los par´ametros con BP<br>Ejemplo<br>PROC DIV-ENTERA ; DX =0x1, AX=0x11C<br>push BP ;respaldo BP mov [BP+6], DX<br>mov BP, SP ; BP=SP mov [BP+4], AX<br>push AX pop CX<br>push DX pop DX<br>push CX pop AX<br>mov DX, 0 pop BP<br>mov AX, [BP+6] ret<br>mov CX, [BP+4] ENDPROC<br>div CX ; ver cartilla |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p055-tabla-01.csv)

### Página PDF 56

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Accediendo a los par´ametros con BP |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p056-tabla-01.csv)

### Página PDF 57

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Accediendo a los par´ametros con BP |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p057-tabla-01.csv)

### Página PDF 58

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Accediendo a los par´ametros con BP |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p058-tabla-01.csv)

### Página PDF 59

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Ajuste de stack<br>Cuando la cantidad de par´ametros y de resultados son diferentes,<br>es necesario manipular el stack para ajustarlo, de forma tal que al<br>ejecutar RET se encuentre la direcci´on de retorno en el tope del<br>stack y debajo est´en los resultados. |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p059-tabla-01.csv)

### Página PDF 60

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Ejemplo ajuste stack<br>Veamos un ejemplo con m´as par´ametros que resultados.<br>Ejemplo<br>push MINUENDO ; push op1<br>push SUSTRAENDO ; push op2<br>call RESTA ; preserva contexto<br>pop DIFERENCIA ; pop res1 (op1-op2) |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p060-tabla-01.csv)

### Página PDF 61

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Ejemplo ajuste stack<br>Ejemplo<br>PROC RESTA mov [BP+4], CX; [BP+4] = dir<br>push BP ;respaldo BP pop CX<br>mov BP, SP ; BP=SP pop BP<br>push CX add SP, 2<br>mov CX, [BP+6] ret<br>sub CX, [BP+4] ENDPROC<br>mov [BP+6], CX<br>mov CX, [BP+2]; CX = dir ret |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p061-tabla-01.csv)

### Página PDF 62

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Ejemplo ajuste stack |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p062-tabla-01.csv)

### Página PDF 63

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Ejemplo ajuste stack |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p063-tabla-01.csv)

### Página PDF 64

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Ejemplo ajuste stack |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p064-tabla-01.csv)

### Página PDF 65

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Ejemplo ajuste stack |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p065-tabla-01.csv)

### Página PDF 66

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on | Instrucciones y directivas<br>Invocacio´n<br>Contexto de Ejecuci´on<br>Pasaje de Par´ametros |
| --- | --- |
| Ejemplo ajuste stack<br>En caso de que se tengan m´as resultados que par´ametros se deben<br>reservar posiciones de stack al inicio de la rutina<br>Ver examen Febrero 2016 |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p066-tabla-01.csv)

### Página PDF 67

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on |  |
| --- | --- |
| Introducci´on<br>Un tipo especial de rutinas, son las rutinas recursivas. Nos<br>interesar´a sobre las mismas su comportamiento y su consumo de<br>stack.<br>En particular nos interesa conocer su consumo m´aximo posible de<br>stack. |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p067-tabla-01.csv)

### Página PDF 68

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on |  |
| --- | --- |
| Ejemplo recursi´on<br>Para estudiar las rutinas recursivas, utilizaremos la funci´on factorial<br>como caso de estudio.<br>Ejemplo<br>short factorial(short n){<br>if (n == 0){<br>return 1;<br>}<br>else {<br>return n * factorial (n-1);<br>}<br>} |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p068-tabla-01.csv)

### Página PDF 69

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on |  |
| --- | --- |
| Factorial - Ejemplo 1<br>Veamos una compilaci´on posible para la funci´on factorial:<br>Ejemplo<br>FACT es una funci´on que recibe en AX un nu´mero positivo mayor<br>o igual a 0 y devuelve en BX su factorial. No preserva registros. |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p069-tabla-01.csv)

### Página PDF 70

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on |  |
| --- | --- |
| Factorial - Ejemplo 1<br>Assembler |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p070-tabla-01.csv)

### Página PDF 71

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on |  |
| --- | --- |
| Factorial - Ejemplo 1<br>Consumo<br>Planteo de la recurrencia<br>consumo(0) = 2<br>consumo(n) = 2+consumo(n−1)<br>Resolviendo la recurrencia<br>consumo(n) = 2 ∗(n + 1) |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p071-tabla-01.csv)

### Página PDF 72

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on |  |
| --- | --- |
| Factorial - Ejemplo 2<br>Veamos otra compilaci´on posible para la funci´on factorial que<br>utiliza el stack durante la ejecuci´on. |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p072-tabla-01.csv)

### Página PDF 73

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on |  |
| --- | --- |
| Factorial - Ejemplo 2<br>Assembler |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p073-tabla-01.csv)

### Página PDF 74

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on |  |
| --- | --- |
| Factorial - Ejemplo 2<br>Consumo<br>Planteo de la recurrencia<br>consumo(0) = 2<br>consumo(n) = 4+consumo(n−1)<br>Resolviendo la recurrencia<br>consumo(n) = 4 ∗n + 2 |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p074-tabla-01.csv)

### Página PDF 75

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on |  |
| --- | --- |
| Factorial - Ejemplo 3<br>Veamos otra compilaci´on posible para la funci´on factorial que<br>utiliza el stack para el pasaje de par´ametros. |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p075-tabla-01.csv)

### Página PDF 76

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on |  |
| --- | --- |
| Factorial - Ejemplo 3<br>Assembler |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p076-tabla-01.csv)

### Página PDF 77

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on |  |
| --- | --- |
| Factorial - Ejemplo 3<br>Consumo<br>Planteo de la recurrencia<br>consumo(0) = 4<br>consumo(n) = 4+consumo(n−1)<br>Resolviendo la recurrencia<br>consumo(n) = 4 ∗n + 4 |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p077-tabla-01.csv)

### Página PDF 78

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on |  |
| --- | --- |
| Factorial - Ejemplo 4<br>Veamos otra compilaci´on posible para la funci´on factorial que<br>utiliza el stack para el pasaje de par´ametros y preserva el contexto. |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p078-tabla-01.csv)

### Página PDF 79

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on |  |
| --- | --- |
| Factorial - Ejemplo 4<br>Assembler |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p079-tabla-01.csv)

### Página PDF 80

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on |  |
| --- | --- |
| Factorial - Ejemplo 4<br>Consumo<br>Planteo de la recurrencia<br>consumo(0) = 10<br>consumo(n) =<br>10 + consumo(n −1)<br>Resolviendo la recurrencia<br>consumo(n) = 10 ∗(n + 1) |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p080-tabla-01.csv)

### Página PDF 81

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on |  |
| --- | --- |
| Repaso<br>1 Tipos de datos. B´asicos, estructurados.<br>2 Funciones. Contexto.<br>3 Pasaje de par´ametros. Ajuste de stack.<br>4 Recursi´on. |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p081-tabla-01.csv)

### Página PDF 82

| Variables<br>Tipos de datos<br>Funciones<br>Recursi´on |  |
| --- | --- |
| ¿Preguntas? |  |
| Departamento de Arquitectura | Funciones 8086 |

[Datos CSV](tablas/X86-n03-p082-tabla-01.csv)

## Fuente 4: Notas_8086_Parte3_Interrupciones_y_DMA_2017

Origen: Material_Curso/Temario/11_Arquitectura_Intel_x86/Notas_8086_Parte3_Interrupciones_y_DMA_2017.pdf (blob 5afa3d01d1d26dc8f22773b3e56fb7baaf27eef8).

### Página PDF 1

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria |  |
| --- | --- |
| Interrupciones en 8086<br>Departamento de Arquitectura1<br>1Instituto de Computaci´on<br>Facultad de Ingenier´ıa<br>Universidad de la Repu´blica<br>Arquitectura de Computadoras, 2017 |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p001-tabla-01.csv)

### Página PDF 2

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria |  |
| --- | --- |
| Contextualizaci´on<br>Motivaci´on de las interrupciones.<br>Pedido, detecci´on y atenci´on.<br>Controlador de interrupciones.<br>Aspectos generales de 8086.<br>E/S e interrupciones. |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p002-tabla-01.csv)

### Página PDF 3

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria |  |
| --- | --- |
| Contenido<br>1 Conociendo m´as del 8086<br>2 Interrupciones en 8086<br>Detalles del procesador<br>Aspectos de programaci´on<br>3 Ejercicio<br>4 Acceso directo a memoria |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p003-tabla-01.csv)

### Página PDF 4

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria |  |
| --- | --- |
| Construyendo un sistema basado en el 8086/8<br>Los microprocesadores 8086/8 necesitan circuitos extra para<br>construir un sistema.<br>Los buses de datos y direcciones se multiplexan en los mismos<br>pines del procesador. Se necesita l´ogica extra para<br>demultiplexar direcciones y datos, y poder acceder a RAMs y<br>ROMs.<br>Modos de funcionamiento (M´aximo y M´ınimo).<br>El Modo M´aximo el 8086/8 necesita al menos los siguientes<br>circuitos extra: 8288 Bus Controller, 8284A Clock Generator,<br>74HC373s y 74HC245s. |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p004-tabla-01.csv)

### Página PDF 5

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria |  |
| --- | --- |
| Circuitos en modo m´aximo |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p005-tabla-01.csv)

### Página PDF 6

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria |  |
| --- | --- |
| Evoluci´on: 80186/80188<br>Set de Instrucciones aumentado<br>Componentes del sistema “on-chip” (SOC)<br>Clock generator<br>Controlador DMA<br>Controlador interrupciones<br>Timer<br>etc. . .<br>No utilizado en PCs<br>Popular en sistemas embebidos |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p006-tabla-01.csv)

### Página PDF 7

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria |  |
| --- | --- |
| Sen˜al RESET<br>RESET es activa en nivel bajo.<br>Pone al 8086/8 en un estado definido<br>Limpia los registros de flags, segmento, etc.<br>Pone la direcci´on de programa efectiva en 0xFFFF0 (CS =<br>0xF000 e IP = 0xFFF0)<br>Programas en el 8086/8 siempre arrancan en FFFF0H despu´es<br>de un Reset<br>En esta direcci´on deben instalarse las rutinas de inicializaci´on<br>del sistema: en el PC, la ROM BIOS<br>Esta caracter´ıstica se mantiene en las u´ltimas generaciones de<br>procesadores |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p007-tabla-01.csv)

### Página PDF 8

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria |  |
| --- | --- |
| Direccionamiento de memoria y E/S<br>Los procesadores Intel tienen el espacio de direccionamiento<br>de E/S separado de la memoria principal.<br>Uso de las sen˜ales IOR# y IOW#<br>Se corresponden con instrucciones separadas para acceder la<br>E/S y la memoria<br>MOV AL, [BX] ; acceso a memoria<br>IN AL, 2Ch ; acceso a E/S<br>Algunos procesadores tienen un espacio de direcciones<br>unificado. Los dispositivos de E/S son decodificados en el<br>mapa de memoria principal (“E/S mapeada en memoria”) |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p008-tabla-01.csv)

### Página PDF 9

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria |  |
| --- | --- |
| Direccionamiento de memoria y E/S<br>Comparaci´on<br>Ventajas de la E/S mapeada en memoria<br>Dispositivos de E/S accedidos por instrucciones normales - no<br>se necesitan instrucciones separadas<br>Se reduce el taman˜o del set de instrucciones<br>No se necesitan pines especiales (IOR# y IOW#)<br>Ventajas de espacios de direccionamiento separados<br>Todo el mapa de direcciones disponible para memoria<br>La E/S puede usar instrucciones m´as pequen˜as y r´apidas<br>F´acil distinguir accesos de E/S en lenguaje ensamblador<br>Menos hardware para decodificar E/S. |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p009-tabla-01.csv)

### Página PDF 10

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria | Detalles del procesador<br>Aspectos de programaci´on |
| --- | --- |
| Tipos de interrupciones<br>Tipos<br>Hardware: dispositivos de entrada salida<br>Internas: divisi´on entre cero (instrucci´on DIV)<br>Software: llamadas al sistema (instrucci´on INT)<br>No enmascarables.<br>Cada interrupci´on lleva asociado un nu´mero que identifica al<br>servicio que se debe invocar. |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p010-tabla-01.csv)

### Página PDF 11

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria | Detalles del procesador<br>Aspectos de programaci´on |
| --- | --- |
| Vector de interrupciones<br>Las localizaciones de memoria 00000H a 003FFH est´an<br>reservadas para el vector de interrupciones.<br>Existen 256 tipos posibles de interrupciones<br>Cada Handler o Rutina de Servicio de Interrupci´on<br>est´a direccionada por un puntero de 4 bytes: 16 bits de<br>segmento y 16 bits de offset<br>Las rutinas y los punteros deben instalarse antes de habilitar<br>las interrupciones<br>Servicios de la BIOS<br>Servicios del Sistema Operativo |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p011-tabla-01.csv)

### Página PDF 12

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria | Detalles del procesador<br>Aspectos de programaci´on |
| --- | --- |
| Vector de interrupciones |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p012-tabla-01.csv)

### Página PDF 13

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria | Detalles del procesador<br>Aspectos de programaci´on |
| --- | --- |
| Controlador 8259<br>Un dispositivo genera una sen˜al de interrupci´on<br>Si no hay otra interrupci´on de mayor prioridad ejecut´andose o<br>pendiente, el 8259 env´ıa la sen˜al INTR al 8086<br>Si IF est´a a 1, el 8086 acepta la interrupci´on enviando una<br>sen˜al INTA al 8259<br>El 8259 coloca en el bus de datos el identificador del<br>dispositivo elegido |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p013-tabla-01.csv)

### Página PDF 14

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria | Detalles del procesador<br>Aspectos de programaci´on |
| --- | --- |
| Interrupciones enmascarables y no enmascarables<br>Las interrupciones pueden enmascararse globalmente usando<br>la bandera Interrupt Enable (IF o I)<br>IF es seteada por la instrucci´on STI y reseteada mediante CLI<br>Interrupciones no enmascarables (Non Maskable<br>Interrupts-NMI) son prioritarias y como su nombre indica NO<br>se pueden enmascarar<br>Uso de la NMI<br>Parity Error<br>Power fail<br>Etc |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p014-tabla-01.csv)

### Página PDF 15

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria | Detalles del procesador<br>Aspectos de programaci´on |
| --- | --- |
| Assembler<br>Operadores<br>Operador offset y seg<br>Formato: oper etiqueta—variable<br>Instrucciones<br>INT<br>CLI y STI<br>IRET |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p015-tabla-01.csv)

### Página PDF 16

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria | Detalles del procesador<br>Aspectos de programaci´on |
| --- | --- |
| Instrucci´on INT |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p016-tabla-01.csv)

### Página PDF 17

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria | Detalles del procesador<br>Aspectos de programaci´on |
| --- | --- |
| Instrucci´on CLI |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p017-tabla-01.csv)

### Página PDF 18

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria | Detalles del procesador<br>Aspectos de programaci´on |
| --- | --- |
| Instrucci´on IRET |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p018-tabla-01.csv)

### Página PDF 19

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria | Detalles del procesador<br>Aspectos de programaci´on |
| --- | --- |
| Habilitaci´on de interrupciones<br>Instrucci´on STI<br>IRET<br>Restaura CS:IP desde el stack<br>Restaura el registro de banderas desde el stack<br>¿Qui´en habilita interrupciones? |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p019-tabla-01.csv)

### Página PDF 20

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria | Detalles del procesador<br>Aspectos de programaci´on |
| --- | --- |
| Instrucci´on IN |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p020-tabla-01.csv)

### Página PDF 21

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria | Detalles del procesador<br>Aspectos de programaci´on |
| --- | --- |
| Instrucci´on OUT |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p021-tabla-01.csv)

### Página PDF 22

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria | Detalles del procesador<br>Aspectos de programaci´on |
| --- | --- |
| Resumen<br>Acciones tomadas por el microprocesador<br>Salva las banderas en el stack<br>Deshabilita interrupciones<br>Salva CS:IP actual en el stack<br>Salta a la rutina de atenci´on requerida<br>Debe tenerse en cuenta que<br>Debo salvar el contexto<br>Cuidado con el stack<br>El vector de interrupciones ocupa desde la direcci´on de<br>memoria absoluta 0 a la 1023.<br>Cada elemento del vector de interrupciones es una direcci´on<br>segmentada que indica donde se encuentra el c´odigo del<br>manejador de la interrupci´on. |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p022-tabla-01.csv)

### Página PDF 23

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria | Detalles del procesador<br>Aspectos de programaci´on |
| --- | --- |
| Preservar el contexto<br>8086, stack.<br>SPARC, ventanas. |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p023-tabla-01.csv)

### Página PDF 24

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria |  |
| --- | --- |
| Realidad<br>Se desea controlar un LED conectado al bit menos<br>significativo del byte de ES s´olo escritura ES LED, de modo<br>que permanezca por siempre un segundo prendido y otro<br>segundo apagado.<br>Notas:<br>El procesador no est´a dedicado a esta aplicaci´on.<br>La interrupci´on de TIMER es la 08h (elemento de ´ındice 8<br>dentro del vector de interrupciones), y se ejecuta 18 veces por<br>segundo. |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p024-tabla-01.csv)

### Página PDF 25

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria |  |
| --- | --- |
| Alto nivel |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p025-tabla-01.csv)

### Página PDF 26

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria |  |
| --- | --- |
| Assembler |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p026-tabla-01.csv)

### Página PDF 27

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria |  |
| --- | --- |
| Controlador de interrupciones<br>8259.<br>Registros:<br>Definir identificadores para cada IRQ.<br>Prioridades.<br>Flanco o nivel. |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p027-tabla-01.csv)

### Página PDF 28

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria |  |
| --- | --- |
| Controlador de interrupciones<br>Alternativas a INT/INTA<br>Mu´ltiples l´ıneas de interrupci´on.<br>Mu´ltiples l´ıneas de interrupci´on codificadas. |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p028-tabla-01.csv)

### Página PDF 29

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria |  |
| --- | --- |
| Identificaci´on por software<br>Programa chequeando estado de cada controlador. |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p029-tabla-01.csv)

### Página PDF 30

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria |  |
| --- | --- |
| Determinar el manejador a ejecutar<br>Identificaci´on por software.<br>Identificaci´on por hardware.<br>Vector de direcciones (8086).<br>Vector de instrucciones (Sparc). |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p030-tabla-01.csv)

### Página PDF 31

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria |  |
| --- | --- |
| Introducci´on<br>E/S programada y por interrupciones requieren la intervenci´on<br>activa de la CPU<br>Limita la velocidad de transferencia<br>CPU “queda atada” a la E/S<br>Alternativa DMA<br>M´odulo adicional (hardware) en el bus<br>El controlador de DMA “sustituye” a la CPU en tareas de E/S |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p031-tabla-01.csv)

### Página PDF 32

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria |  |
| --- | --- |
| C´omo funciona el DMA<br>La CPU programa el controlador de DMA:<br>Lectura/Escritura<br>Direcci´on del dispositivo<br>Direcci´on de comienzo del bloque de memoria<br>Cantidad de datos a transferir<br>La CPU hace otra tarea mientras el controlador de DMA se<br>encarga de la transferencia<br>El controlador de DMA interrumpe cuando finaliza<br>“Robo” de ciclos del DMA<br>Por cada palabra transferida, el DMA se aduen˜a del bus<br>No es una interrupci´on (no hay que cambiar de contexto)<br>La CPU queda suspendida si necesita acceder al bus<br>Puede enlentecer la CPU, pero no tanto como si la CPU<br>tuviera que hacer la transferencia |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p032-tabla-01.csv)

### Página PDF 33

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria |  |
| --- | --- |
| Direct Memory Access |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p033-tabla-01.csv)

### Página PDF 34

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria |  |
| --- | --- |
| Direct Memory Access |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p034-tabla-01.csv)

### Página PDF 35

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria |  |
| --- | --- |
| T´ecnicas para leer un bloque de datos |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p035-tabla-01.csv)

### Página PDF 36

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria |  |
| --- | --- |
| Lecturas Recomendadas<br>Departamento de arquitectura.<br>Interrupciones.<br>Notas de te´orico. 2011. |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p036-tabla-01.csv)

### Página PDF 37

| Conociendo m´as del 8086<br>Interrupciones en 8086<br>Ejercicio<br>Acceso directo a memoria |  |
| --- | --- |
| Preguntas |  |
| Departamento de Arquitectura | Ejercicios de interrupciones |

[Datos CSV](tablas/X86-n04-p037-tabla-01.csv)
