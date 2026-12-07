# Capítulo X86 · Intel 8086 {#cap-x86}

::: pendiente
**Base convertida automáticamente; revisión por fuente.** Fuente 4 (Interrupciones y DMA, 2017): 37 páginas inspeccionadas, diapositivas completas y contenido gráfico seleccionado recuperado. Fuentes 1–3: pendientes de revisión. No equivale a una transcripción certificada.
:::

## Fuente 1: Notas_8086_Microprocesador_General_2011_v2.2

Origen: Material_Curso/Temario/11_Arquitectura_Intel_x86/Notas_8086_Microprocesador_General_2011_v2.2.pdf (blob d51c44462841133f279ed9bf26057b39787a437d).

### Página PDF 1 {#nota-x86-n01-p001}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p001-pagina.jpg)

MICROPOCESADOR 8086

NOTAS DE CURSO

(Versión 2.2)

Arquitectura de Computadores 
Facultad de Ingeniería

### Página PDF 2 {#nota-x86-n01-p002}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p002-pagina.jpg)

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

### Página PDF 3 {#nota-x86-n01-p003}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p003-pagina.jpg)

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

### Página PDF 4 {#nota-x86-n01-p004}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p004-pagina.jpg)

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

### Página PDF 5 {#nota-x86-n01-p005}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p005-pagina.jpg)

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

![Recurso de la Nota, página PDF 5; pie pendiente de cotejo](diagramas/X86-n01-p005-visual-01.png)

|  | CS | SS | DS | ES |
| --- | --- | --- | --- | --- |
| IP | Si |  |  |  |
| SP |  | si |  |  |
| BP | Prefijo | por defecto | prefijo | prefijo |
| BX | Prefijo | prefijo | por defecto | prefijo |
| SI | Prefijo | prefijo | por defecto | prefijo |
| DI | Prefijo | prefijo | por defecto | por defecto<br>(cadenas) |

[Datos CSV](tablas/X86-n01-p005-tabla-01.csv)

CS
SS
DS
ES
IP
Si
SP
si
BP
Prefijo
por defecto
prefijo
prefijo
BX
Prefijo
prefijo
por defecto
prefijo
SI
Prefijo
prefijo
por defecto
prefijo
DI
Prefijo
prefijo
por defecto
por defecto

(cadenas)

Arquitectura de Computadores
4
Facultad de Ingeniería

### Página PDF 6 {#nota-x86-n01-p006}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p006-pagina.jpg)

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

![Recurso de la Nota, página PDF 6; pie pendiente de cotejo](diagramas/X86-n01-p006-visual-01.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | - | - | - | ? | X | X | X | X |

[Datos CSV](tablas/X86-n01-p006-tabla-01.csv)

OF
DF
IF
TF
SF
ZF
AF
PF
CF

X
-
-
-
?
X
X
X
X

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

### Página PDF 7 {#nota-x86-n01-p007}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p007-pagina.jpg)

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

![Recurso de la Nota, página PDF 7; pie pendiente de cotejo](diagramas/X86-n01-p007-visual-01.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | - | - | - | X | X | X | X | X |

[Datos CSV](tablas/X86-n01-p007-tabla-01.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

X
-
-
-
X
X
X
X
X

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

![Recurso de la Nota, página PDF 7; pie pendiente de cotejo](diagramas/X86-n01-p007-visual-02.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | - | - | - | X | X | X | X | X |

[Datos CSV](tablas/X86-n01-p007-tabla-02.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

X
-
-
-
X
X
X
X
X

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

![Recurso de la Nota, página PDF 7; pie pendiente de cotejo](diagramas/X86-n01-p007-visual-03.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | - | - | - | X | X | X | X | X |

[Datos CSV](tablas/X86-n01-p007-tabla-03.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

X
-
-
-
X
X
X
X
X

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

![Recurso de la Nota, página PDF 7; pie pendiente de cotejo](diagramas/X86-n01-p007-visual-04.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | - | - | - | X | X | X | X | X |

[Datos CSV](tablas/X86-n01-p007-tabla-04.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

X
-
-
-
X
X
X
X
X

Arquitectura de Computadores
6
Facultad de Ingeniería

### Página PDF 8 {#nota-x86-n01-p008}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p008-pagina.jpg)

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

![Recurso de la Nota, página PDF 8; pie pendiente de cotejo](diagramas/X86-n01-p008-visual-01.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | - | - | - | ? | ? | ? | ? | X |

[Datos CSV](tablas/X86-n01-p008-tabla-01.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

X
-
-
-
?
?
?
?
X

Arquitectura de Computadores
7
Facultad de Ingeniería

### Página PDF 9 {#nota-x86-n01-p009}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p009-pagina.jpg)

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

![Recurso de la Nota, página PDF 9; pie pendiente de cotejo](diagramas/X86-n01-p009-visual-01.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ? | - | - | - | ? | ? | ? | ? | ? |

[Datos CSV](tablas/X86-n01-p009-tabla-01.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

?
-
-
-
?
?
?
?
?

Arquitectura de Computadores
8
Facultad de Ingeniería

### Página PDF 10 {#nota-x86-n01-p010}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p010-pagina.jpg)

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

![Recurso de la Nota, página PDF 10; pie pendiente de cotejo](diagramas/X86-n01-p010-visual-01.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | - | - | - | X | X | X | X | X |

[Datos CSV](tablas/X86-n01-p010-tabla-01.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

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

![Recurso de la Nota, página PDF 10; pie pendiente de cotejo](diagramas/X86-n01-p010-visual-02.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p010-tabla-02.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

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

![Recurso de la Nota, página PDF 10; pie pendiente de cotejo](diagramas/X86-n01-p010-visual-03.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | - | - | - | X | X | X | X | - |

[Datos CSV](tablas/X86-n01-p010-tabla-03.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

X
-
-
-
X
X
X
X
-

Arquitectura de Computadores
9
Facultad de Ingeniería

### Página PDF 11 {#nota-x86-n01-p011}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p011-pagina.jpg)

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

![Recurso de la Nota, página PDF 11; pie pendiente de cotejo](diagramas/X86-n01-p011-visual-01.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | - | - | - | X | X | X | X | - |

[Datos CSV](tablas/X86-n01-p011-tabla-01.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

X
-
-
-
X
X
X
X
-

Arquitectura de Computadores
10
Facultad de Ingeniería

### Página PDF 12 {#nota-x86-n01-p012}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p012-pagina.jpg)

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

![Recurso de la Nota, página PDF 12; pie pendiente de cotejo](diagramas/X86-n01-p012-visual-01.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | - | - | - | X | X | ? | X | 0 |

[Datos CSV](tablas/X86-n01-p012-tabla-01.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

0
-
-
-
X
X
?
X
0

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

![Recurso de la Nota, página PDF 12; pie pendiente de cotejo](diagramas/X86-n01-p012-visual-02.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | - | - | - | X | X | ? | X | 0 |

[Datos CSV](tablas/X86-n01-p012-tabla-02.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

0
-
-
-
X
X
?
X
0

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

![Recurso de la Nota, página PDF 12; pie pendiente de cotejo](diagramas/X86-n01-p012-visual-03.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | - | - | - | X | X | ? | X | 0 |

[Datos CSV](tablas/X86-n01-p012-tabla-03.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

0
-
-
-
X
X
?
X
0

Arquitectura de Computadores
11
Facultad de Ingeniería

### Página PDF 13 {#nota-x86-n01-p013}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p013-pagina.jpg)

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

![Recurso de la Nota, página PDF 13; pie pendiente de cotejo](diagramas/X86-n01-p013-visual-01.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p013-tabla-01.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

-
-
-
-
-
-
-
-
-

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

![Recurso de la Nota, página PDF 13; pie pendiente de cotejo](diagramas/X86-n01-p013-visual-02.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | - | - | - | X | X | X | X | X |

[Datos CSV](tablas/X86-n01-p013-tabla-02.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

X
-
-
-
X
X
X
X
X

Arquitectura de Computadores
12
Facultad de Ingeniería

### Página PDF 14 {#nota-x86-n01-p014}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p014-pagina.jpg)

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

![Recurso de la Nota, página PDF 14; pie pendiente de cotejo](diagramas/X86-n01-p014-visual-02.png)

Antes

?

Al

![Recurso de la Nota, página PDF 14; pie pendiente de cotejo](diagramas/X86-n01-p014-visual-04.png)

![Recurso de la Nota, página PDF 14; pie pendiente de cotejo](diagramas/X86-n01-p014-visual-05.png)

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

![Recurso de la Nota, página PDF 14; pie pendiente de cotejo](diagramas/X86-n01-p014-visual-06.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | - | - | - | X | X | ? | X | X |

[Datos CSV](tablas/X86-n01-p014-tabla-03.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

X
-
-
-
X
X
?
X
X

Arquitectura de Computadores
13
Facultad de Ingeniería

### Página PDF 15 {#nota-x86-n01-p015}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p015-pagina.jpg)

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

![Recurso de la Nota, página PDF 15; pie pendiente de cotejo](diagramas/X86-n01-p015-visual-01.png)

![Recurso de la Nota, página PDF 15; pie pendiente de cotejo](diagramas/X86-n01-p015-visual-02.png)

Antes

a
b
c
d
e
f
g
h

Al

![Recurso de la Nota, página PDF 15; pie pendiente de cotejo](diagramas/X86-n01-p015-visual-04.png)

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

![Recurso de la Nota, página PDF 15; pie pendiente de cotejo](diagramas/X86-n01-p015-visual-06.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | - | - | - | X | X | ? | X | X |

[Datos CSV](tablas/X86-n01-p015-tabla-03.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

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

![Recurso de la Nota, página PDF 15; pie pendiente de cotejo](diagramas/X86-n01-p015-visual-07.png)

![Recurso de la Nota, página PDF 15; pie pendiente de cotejo](diagramas/X86-n01-p015-visual-08.png)

Antes

a
b
c
d
e
f
g
h

?

Al

![Recurso de la Nota, página PDF 15; pie pendiente de cotejo](diagramas/X86-n01-p015-visual-10.png)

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

![Recurso de la Nota, página PDF 15; pie pendiente de cotejo](diagramas/X86-n01-p015-visual-12.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | - | - | - | X | X | ? | X | X |

[Datos CSV](tablas/X86-n01-p015-tabla-06.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

X
-
-
-
X
X
?
X
X

Arquitectura de Computadores
14
Facultad de Ingeniería

### Página PDF 16 {#nota-x86-n01-p016}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p016-pagina.jpg)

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

![Recurso de la Nota, página PDF 16; pie pendiente de cotejo](diagramas/X86-n01-p016-visual-02.png)

Antes

?

Al

![Recurso de la Nota, página PDF 16; pie pendiente de cotejo](diagramas/X86-n01-p016-visual-04.png)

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

![Recurso de la Nota, página PDF 16; pie pendiente de cotejo](diagramas/X86-n01-p016-visual-05.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | - | - | - | - | - | - | - | X |

[Datos CSV](tablas/X86-n01-p016-tabla-03.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

X
-
-
-
-
-
-
-
X

Arquitectura de Computadores
15
Facultad de Ingeniería

### Página PDF 17 {#nota-x86-n01-p017}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p017-pagina.jpg)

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

![Recurso de la Nota, página PDF 17; pie pendiente de cotejo](diagramas/X86-n01-p017-visual-01.png)

![Recurso de la Nota, página PDF 17; pie pendiente de cotejo](diagramas/X86-n01-p017-visual-02.png)

Antes

a
b
c
d
e
f
g

h

Al

![Recurso de la Nota, página PDF 17; pie pendiente de cotejo](diagramas/X86-n01-p017-visual-04.png)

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

h

Descripción:
Rota a la derecha los bits de op1 el numero de bits especificado por op2

Si el nro. de bits a desplazar es 1, se puede especificar directamente. Si es 
mayor que 1 debe cargarse en CL.

CF contiene luego de la ejecución el ultimo bit de op1 en ser desplazado 
"fuera" de la representación.

OF contiene el xor del CF con el bit menos significativo del resultado.

Banderas:

![Recurso de la Nota, página PDF 17; pie pendiente de cotejo](diagramas/X86-n01-p017-visual-06.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | - | - | - | - | - | - | - | X |

[Datos CSV](tablas/X86-n01-p017-tabla-03.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

X
-
-
-
-
-
-
-
X

Arquitectura de Computadores
16
Facultad de Ingeniería

### Página PDF 18 {#nota-x86-n01-p018}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p018-pagina.jpg)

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

![Recurso de la Nota, página PDF 18; pie pendiente de cotejo](diagramas/X86-n01-p018-visual-01.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p018-tabla-01.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

-
-
-
-
-
-
-
-
-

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

![Recurso de la Nota, página PDF 18; pie pendiente de cotejo](diagramas/X86-n01-p018-visual-02.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p018-tabla-02.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

-
-
-
-
-
-
-
-
-

Arquitectura de Computadores
17
Facultad de Ingeniería

### Página PDF 19 {#nota-x86-n01-p019}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p019-pagina.jpg)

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

![Recurso de la Nota, página PDF 19; pie pendiente de cotejo](diagramas/X86-n01-p019-visual-01.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p019-tabla-01.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

-
-
-
-
-
-
-
-
-

Arquitectura de Computadores
18
Facultad de Ingeniería

### Página PDF 20 {#nota-x86-n01-p020}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p020-pagina.jpg)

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

![Recurso de la Nota, página PDF 20; pie pendiente de cotejo](diagramas/X86-n01-p020-visual-01.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | 0 |

[Datos CSV](tablas/X86-n01-p020-tabla-01.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

-
-
-
-
-
-
-
-
0

STC

Formato:
STC

Lógica:
CF := 1

Descripción: 
Pone en 1 la bandera de acarreo (CF) sin afectar a ninguna otra bandera.

Banderas:

![Recurso de la Nota, página PDF 20; pie pendiente de cotejo](diagramas/X86-n01-p020-visual-02.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | 1 |

[Datos CSV](tablas/X86-n01-p020-tabla-02.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

-
-
-
-
-
-
-
-
1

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

![Recurso de la Nota, página PDF 20; pie pendiente de cotejo](diagramas/X86-n01-p020-visual-03.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | 0 | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p020-tabla-03.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

-
-
0
-
-
-
-
-
-

Arquitectura de Computadores
19
Facultad de Ingeniería

### Página PDF 21 {#nota-x86-n01-p021}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p021-pagina.jpg)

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

![Recurso de la Nota, página PDF 21; pie pendiente de cotejo](diagramas/X86-n01-p021-visual-01.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | 1 | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p021-tabla-01.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

-
-
1
-
-
-
-
-
-

Arquitectura de Computadores
20
Facultad de Ingeniería

### Página PDF 22 {#nota-x86-n01-p022}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p022-pagina.jpg)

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

![Recurso de la Nota, página PDF 22; pie pendiente de cotejo](diagramas/X86-n01-p022-visual-01.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p022-tabla-01.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

-
-
-
-
-
-
-
-
-

Arquitectura de Computadores
21
Facultad de Ingeniería

### Página PDF 23 {#nota-x86-n01-p023}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p023-pagina.jpg)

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

![Recurso de la Nota, página PDF 23; pie pendiente de cotejo](diagramas/X86-n01-p023-visual-01.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p023-tabla-01.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

-
-
-
-
-
-
-
-
-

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

![Recurso de la Nota, página PDF 23; pie pendiente de cotejo](diagramas/X86-n01-p023-visual-02.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p023-tabla-02.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

-
-
-
-
-
-
-
-
-

Arquitectura de Computadores
22
Facultad de Ingeniería

### Página PDF 24 {#nota-x86-n01-p024}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p024-pagina.jpg)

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

![Recurso de la Nota, página PDF 24; pie pendiente de cotejo](diagramas/X86-n01-p024-visual-01.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p024-tabla-01.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

-
-
-
-
-
-
-
-
-

Arquitectura de Computadores
23
Facultad de Ingeniería

### Página PDF 25 {#nota-x86-n01-p025}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p025-pagina.jpg)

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

![Recurso de la Nota, página PDF 25; pie pendiente de cotejo](diagramas/X86-n01-p025-visual-01.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p025-tabla-01.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

-
-
-
-
-
-
-
-
-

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

![Recurso de la Nota, página PDF 25; pie pendiente de cotejo](diagramas/X86-n01-p025-visual-02.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p025-tabla-02.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

-
-
-
-
-
-
-
-
-

Arquitectura de Computadores
24
Facultad de Ingeniería

### Página PDF 26 {#nota-x86-n01-p026}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p026-pagina.jpg)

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

![Recurso de la Nota, página PDF 26; pie pendiente de cotejo](diagramas/X86-n01-p026-visual-01.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p026-tabla-01.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

-
-
-
-
-
-
-
-
-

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

![Recurso de la Nota, página PDF 26; pie pendiente de cotejo](diagramas/X86-n01-p026-visual-02.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p026-tabla-02.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

-
-
-
-
-
-
-
-
-

Arquitectura de Computadores
25
Facultad de Ingeniería

### Página PDF 27 {#nota-x86-n01-p027}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p027-pagina.jpg)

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

![Recurso de la Nota, página PDF 27; pie pendiente de cotejo](diagramas/X86-n01-p027-visual-01.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p027-tabla-01.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

-
-
-
-
-
-
-
-
-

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

![Recurso de la Nota, página PDF 27; pie pendiente de cotejo](diagramas/X86-n01-p027-visual-02.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p027-tabla-02.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

-
-
-
-
-
-
-
-
-

Arquitectura de Computadores
26
Facultad de Ingeniería

### Página PDF 28 {#nota-x86-n01-p028}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p028-pagina.jpg)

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

![Recurso de la Nota, página PDF 28; pie pendiente de cotejo](diagramas/X86-n01-p028-visual-01.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p028-tabla-01.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

-
-
-
-
-
-
-
-
-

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

![Recurso de la Nota, página PDF 28; pie pendiente de cotejo](diagramas/X86-n01-p028-visual-02.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p028-tabla-02.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

-
-
-
-
-
-
-
-
-

Arquitectura de Computadores
27
Facultad de Ingeniería

### Página PDF 29 {#nota-x86-n01-p029}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p029-pagina.jpg)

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

![Recurso de la Nota, página PDF 29; pie pendiente de cotejo](diagramas/X86-n01-p029-visual-01.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p029-tabla-01.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

-
-
-
-
-
-
-
-
-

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

![Recurso de la Nota, página PDF 29; pie pendiente de cotejo](diagramas/X86-n01-p029-visual-02.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p029-tabla-02.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

-
-
-
-
-
-
-
-
-

Arquitectura de Computadores
28
Facultad de Ingeniería

### Página PDF 30 {#nota-x86-n01-p030}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p030-pagina.jpg)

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

![Recurso de la Nota, página PDF 30; pie pendiente de cotejo](diagramas/X86-n01-p030-visual-01.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p030-tabla-01.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

-
-
-
-
-
-
-
-
-

Arquitectura de Computadores
29
Facultad de Ingeniería

### Página PDF 31 {#nota-x86-n01-p031}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p031-pagina.jpg)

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

![Recurso de la Nota, página PDF 31; pie pendiente de cotejo](diagramas/X86-n01-p031-visual-01.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p031-tabla-01.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

-
-
-
-
-
-
-
-
-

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

![Recurso de la Nota, página PDF 31; pie pendiente de cotejo](diagramas/X86-n01-p031-visual-02.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p031-tabla-02.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

-
-
-
-
-
-
-
-
-

PUSHF

Formato:
PUSHF

Lógica:

SP=SP-2
MOV SS:[SP],FLAGS

Descripción:
Coloca el registro de flags en al tope del stack.

Banderas:

![Recurso de la Nota, página PDF 31; pie pendiente de cotejo](diagramas/X86-n01-p031-visual-03.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | - | - | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p031-tabla-03.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

-
-
-
-
-
-
-
-
-

Arquitectura de Computadores
30
Facultad de Ingeniería

### Página PDF 32 {#nota-x86-n01-p032}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p032-pagina.jpg)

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

![Recurso de la Nota, página PDF 32; pie pendiente de cotejo](diagramas/X86-n01-p032-visual-01.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | X | X | X | X | X | X | X | X |

[Datos CSV](tablas/X86-n01-p032-tabla-01.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

X
X
X
X
X
X
X
X
X

Arquitectura de Computadores
31
Facultad de Ingeniería

### Página PDF 33 {#nota-x86-n01-p033}

[Referencia visual de la página original](verificaciones/paginas/X86-n01-p033-pagina.jpg)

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

![Recurso de la Nota, página PDF 33; pie pendiente de cotejo](diagramas/X86-n01-p033-visual-01.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | - | x | x | - | - | - | - | - |

[Datos CSV](tablas/X86-n01-p033-tabla-01.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

-
-
x
x
-
-
-
-
-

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

![Recurso de la Nota, página PDF 33; pie pendiente de cotejo](diagramas/X86-n01-p033-visual-02.png)

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X | x | x | x | x | x | x | x | x |

[Datos CSV](tablas/X86-n01-p033-tabla-02.csv)

OF DF
IF
TF
SF
ZF
AF
PF
CF

X
x
x
x
x
x
x
x
x

Arquitectura de Computadores
32
Facultad de Ingeniería

## Fuente 2: Notas_8086_Parte1_Ensamblador_y_Memoria_2016

Origen: Material_Curso/Temario/11_Arquitectura_Intel_x86/Notas_8086_Parte1_Ensamblador_y_Memoria_2016.pdf (blob 7e30c6a6db718f959ea6d092992d9738552f5007).

### Página PDF 1 {#nota-x86-n02-p001}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p001-pagina.jpg)

![Recurso de la Nota, página PDF 1; pie pendiente de cotejo](diagramas/X86-n02-p001-visual-08.png)

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

Intel 8086

Departamento de Arquitectura1

1Instituto de Computaci´on
Facultad de Ingenier´ıa
Universidad de la Rep´ublica

Arquitectura de Computadoras, 2016

Departamento de Arquitectura
Intel 8086

### Página PDF 2 {#nota-x86-n02-p002}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p002-pagina.jpg)

![Recurso de la Nota, página PDF 2; pie pendiente de cotejo](diagramas/X86-n02-p002-visual-26.png)

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control
Temas

![Recurso de la Nota, página PDF 2; pie pendiente de cotejo](ilustraciones/X86-n02-p002-visual-03.png)

Constantes, instrucciones y
etiquetas
Directivas
Ejemplos

1
Lenguaje ensamblador

2
Introducci´on

3
Memoria

Registros
Segmentaci´on
Stack

6
Estructuras de Control

Introducci´on
IF
IF-ELSE
While
Anidado
Recomendaciones

4
Instrucciones

Set de instrucciones
Formato de Instrucci´on

5
Assembler 8086

Generalidades

Departamento de Arquitectura
Intel 8086

### Página PDF 3 {#nota-x86-n02-p003}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p003-pagina.jpg)

![Recurso de la Nota, página PDF 3; pie pendiente de cotejo](diagramas/X86-n02-p003-visual-08.png)

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control
Lenguajes

![Recurso de la Nota, página PDF 3; pie pendiente de cotejo](ilustraciones/X86-n02-p003-visual-03.png)

Lenguaje de alto nivel.

Lenguaje ensamblador.

Lenguaje m´aquina.

Departamento de Arquitectura
Intel 8086

### Página PDF 4 {#nota-x86-n02-p004}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p004-pagina.jpg)

![Recurso de la Nota, página PDF 4; pie pendiente de cotejo](diagramas/X86-n02-p004-visual-10.png)

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control
Por qu´e estudiar lenguajes ensamblador

![Recurso de la Nota, página PDF 4; pie pendiente de cotejo](ilustraciones/X86-n02-p004-visual-03.png)

Clariﬁca la ejecuci´on de instrucciones.

Muestra como los datos se almacenan en memoria.

Muestran como interactuar con el SO, el procesador y la E/S.

Clariﬁcan como los programas acceden a los dispositivos
externos.

Mejora el desempe˜no como programador de alto nivel.

Departamento de Arquitectura
Intel 8086

### Página PDF 5 {#nota-x86-n02-p005}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p005-pagina.jpg)

![Recurso de la Nota, página PDF 5; pie pendiente de cotejo](diagramas/X86-n02-p005-visual-09.png)

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control
Lenguaje ensamblador

![Recurso de la Nota, página PDF 5; pie pendiente de cotejo](ilustraciones/X86-n02-p005-visual-03.png)

Lenguaje de programaci´on alejado un paso del lenguaje
m´aquina.

Cada instrucci´on ensamblador se traduce a una ´unica
instrucci´on m´aquina.

Depende del hardware.

El programador debe conocer la arquitectura.

Departamento de Arquitectura
Intel 8086

### Página PDF 6 {#nota-x86-n02-p006}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p006-pagina.jpg)

![Recurso de la Nota, página PDF 6; pie pendiente de cotejo](diagramas/X86-n02-p006-visual-11.png)

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control
Desventajas

![Recurso de la Nota, página PDF 6; pie pendiente de cotejo](ilustraciones/X86-n02-p006-visual-03.png)

Tiempo de desarrollo.

Conﬁabilidad y seguridad

Debugging y veriﬁcaci´on.

Mantenimiento.

Portabilidad.

Los compiladores han mejorado mucho en los ´ultimos a˜nos.

Departamento de Arquitectura
Intel 8086

### Página PDF 7 {#nota-x86-n02-p007}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p007-pagina.jpg)

![Recurso de la Nota, página PDF 7; pie pendiente de cotejo](diagramas/X86-n02-p007-visual-12.png)

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control
Ventajas

![Recurso de la Nota, página PDF 7; pie pendiente de cotejo](ilustraciones/X86-n02-p007-visual-03.png)

Debugging y veriﬁcaci´on.

Desarrollo de compiladores.

Sistemas embebidos.

Drivers y c´odigo del sistema.

Acceder a instrucciones no accesible desde los lenguajes de
alto nivel.

Optimizar el tama˜no del c´odigo.

Optimizar el c´odigo en tiempo de ejecuci´on.

Departamento de Arquitectura
Intel 8086

### Página PDF 8 {#nota-x86-n02-p008}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p008-pagina.jpg)

![Recurso de la Nota, página PDF 8; pie pendiente de cotejo](diagramas/X86-n02-p008-visual-09.png)

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control
Assembler, Linker y Loader

![Recurso de la Nota, página PDF 8; pie pendiente de cotejo](ilustraciones/X86-n02-p008-visual-03.png)

Assembler, herramienta (programa utilitario) que traduce
lenguaje ensamblador a lenguaje m´aquina.

Compiler, herramienta que convierte un programa de un
lenguaje de programaci´on a lenguaje m´aquina (c´odigo objeto).

Linker, herramienta que combina uno o m´as c´odigos objetos
en un ´unico archivo que contiene c´odigo cargable (loadable) o
c´odigo ejecutable.

Loader, herramienta que copia un programa ejecutable en
memoria para su ejecuci´on.

Departamento de Arquitectura
Intel 8086

### Página PDF 9 {#nota-x86-n02-p009}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p009-pagina.jpg)

![Recurso de la Nota, página PDF 9; pie pendiente de cotejo](diagramas/X86-n02-p009-visual-06.png)

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control
Assembler, Linker y Loader

![Recurso de la Nota, página PDF 9; pie pendiente de cotejo](ilustraciones/X86-n02-p009-visual-03.png)

![Recurso de la Nota, página PDF 9; pie pendiente de cotejo](ilustraciones/X86-n02-p009-visual-05.png)

Departamento de Arquitectura
Intel 8086

### Página PDF 10 {#nota-x86-n02-p010}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p010-pagina.jpg)

![Recurso de la Nota, página PDF 10; pie pendiente de cotejo](diagramas/X86-n02-p010-visual-05.png)

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control
Historia

![Recurso de la Nota, página PDF 10; pie pendiente de cotejo](ilustraciones/X86-n02-p010-visual-03.png)

Desarrollado a ﬁnes de la d´ecada de 1970, es el pilar de la
exitosisima familia x86 de Intel.
Una variante de este dispositivo, el 8088, fue el utilizado en el IBM
PC.
Los procesadores modernos de Intel a´un responden a las ideas
b´asicas del 8086.

Departamento de Arquitectura
Intel 8086

### Página PDF 11 {#nota-x86-n02-p011}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p011-pagina.jpg)

![Recurso de la Nota, página PDF 11; pie pendiente de cotejo](diagramas/X86-n02-p011-visual-05.png)

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control
Historia

![Recurso de la Nota, página PDF 11; pie pendiente de cotejo](ilustraciones/X86-n02-p011-visual-03.png)

Intel se bas´o en la compatibilidad hacia atr´as para dar soportes a
software ya existente como estrategia comercial.
Eso impact´o en el dise˜no de la arquitectura enormemente.

Departamento de Arquitectura
Intel 8086

### Página PDF 12 {#nota-x86-n02-p012}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p012-pagina.jpg)

![Recurso de la Nota, página PDF 12; pie pendiente de cotejo](diagramas/X86-n02-p012-visual-04.png)

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

Intel 8086

![Recurso de la Nota, página PDF 12; pie pendiente de cotejo](ilustraciones/X86-n02-p012-visual-03.png)

Departamento de Arquitectura
Intel 8086

### Página PDF 13 {#nota-x86-n02-p013}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p013-pagina.jpg)

![Recurso de la Nota, página PDF 13; pie pendiente de cotejo](diagramas/X86-n02-p013-visual-11.png)

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control
Caracter´ısticas

![Recurso de la Nota, página PDF 13; pie pendiente de cotejo](ilustraciones/X86-n02-p013-visual-03.png)

Procesador de 16 bits.

Memoria segmentada.

12 registros visibles, con personalidad.

Little Endian.

Dise˜no CISC, incluyendo instrucciones de multiplicaci´on y
divisi´on enteras.

Stack por Hardware.

Departamento de Arquitectura
Intel 8086

### Página PDF 14 {#nota-x86-n02-p014}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p014-pagina.jpg)

![Recurso de la Nota, página PDF 14; pie pendiente de cotejo](diagramas/X86-n02-p014-visual-05.png)

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control
Ancho de Palabra

![Recurso de la Nota, página PDF 14; pie pendiente de cotejo](ilustraciones/X86-n02-p014-visual-03.png)

Es un procesador de 16 bits, o sea, su camino de datos tiene un
ancho de 16 bits. Esto incluye Registros, ALU y buses internos.
Diferentes implementaciones trabajan hacia el exterior con una
cantidad diferente de bits (8088 trabaja con buses de 8).
Cuando digamos palabra, nos referiremos a 16 bits. La memoria en
un sistema x86 se direcciona de a byte.
Nota: 216 == 65536

Departamento de Arquitectura
Intel 8086

### Página PDF 15 {#nota-x86-n02-p015}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p015-pagina.jpg)

![Recurso de la Nota, página PDF 15; pie pendiente de cotejo](diagramas/X86-n02-p015-visual-11.png)

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control
Intro Instrucciones

![Recurso de la Nota, página PDF 15; pie pendiente de cotejo](ilustraciones/X86-n02-p015-visual-03.png)

Brevemente, en Intel 8086, las instrucciones aceptan a lo sumo dos
operandos.

Ejemplo

ADD AX, BX ; Realiza AX = AX + BX
MOV CX, AX ; Realiza CX = AX
NOT CX ; Realiza CX = !CX

M´as adelante retomaremos el tema

Departamento de Arquitectura
Intel 8086

### Página PDF 16 {#nota-x86-n02-p016}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p016-pagina.jpg)

![Recurso de la Nota, página PDF 16; pie pendiente de cotejo](diagramas/X86-n02-p016-visual-05.png)

Lenguaje ensamblador

Introducci´on

Registros
Segmentaci´on
Stack

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 16; pie pendiente de cotejo](ilustraciones/X86-n02-p016-visual-03.png)

Registros

12 registros visibles: CS, DS, SS, ES, AX, BX, CX, DX, SI, DI, SP
y BP
Son registros visibles pero no de uso gen´erico.
Registros parcialmente visibles: FLAGS e IP

Departamento de Arquitectura
Intel 8086

### Página PDF 17 {#nota-x86-n02-p017}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p017-pagina.jpg)

![Recurso de la Nota, página PDF 17; pie pendiente de cotejo](diagramas/X86-n02-p017-visual-09.png)

Lenguaje ensamblador

Introducci´on

Registros
Segmentaci´on
Stack

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 17; pie pendiente de cotejo](ilustraciones/X86-n02-p017-visual-03.png)

Descripci´on Registros

CS, DS, SS, ES: Registros de segmento. Code, Data, Stack y
Extra Segments.

AX, BX, CX, DX: Registros de uso general. Acumulator, Base,
Counter y Data.

SP y BP: Registros Stack y Base Pointer. Implementaci´on de
stack.

SI y DI: Registros Source y Destination Index.

Departamento de Arquitectura
Intel 8086

### Página PDF 18 {#nota-x86-n02-p018}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p018-pagina.jpg)

![Recurso de la Nota, página PDF 18; pie pendiente de cotejo](diagramas/X86-n02-p018-visual-11.png)

Lenguaje ensamblador

Introducci´on

Registros
Segmentaci´on
Stack

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 18; pie pendiente de cotejo](ilustraciones/X86-n02-p018-visual-03.png)

Registros de 8 bits

Los registros X permiten acceder a su parte alta o baja
independientemente.
Los registros High y Low. Ej: CH se corresponde con la parte alta
de CX.

Ejemplo
mov CH, 1
mov CL, 0
; CX vale 0x0100

Departamento de Arquitectura
Intel 8086

### Página PDF 19 {#nota-x86-n02-p019}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p019-pagina.jpg)

![Recurso de la Nota, página PDF 19; pie pendiente de cotejo](diagramas/X86-n02-p019-visual-06.png)

Lenguaje ensamblador

Introducci´on

Registros
Segmentaci´on
Stack

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 19; pie pendiente de cotejo](ilustraciones/X86-n02-p019-visual-03.png)

Flags

Existe un registro parcialmente visible en donde se almacenan bits
de resultado y conﬁguraci´on.

![Recurso de la Nota, página PDF 19; pie pendiente de cotejo](ilustraciones/X86-n02-p019-visual-05.png)

La CPU lo actualiza de acuerdo al resultado de algunas
instrucciones.

Departamento de Arquitectura
Intel 8086

### Página PDF 20 {#nota-x86-n02-p020}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p020-pagina.jpg)

![Recurso de la Nota, página PDF 20; pie pendiente de cotejo](diagramas/X86-n02-p020-visual-05.png)

Lenguaje ensamblador

Introducci´on

Registros
Segmentaci´on
Stack

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 20; pie pendiente de cotejo](ilustraciones/X86-n02-p020-visual-03.png)

Flags

Esto permite conocer caracter´ısticas de un resultado (¿es cero?) y
del CPU (¿est´an habilitadas las interrupciones?).
Para implementar estructuras de control (if, while, for) utilizaremos
saltos condicionales, en base a las ﬂags.

Departamento de Arquitectura
Intel 8086

### Página PDF 21 {#nota-x86-n02-p021}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p021-pagina.jpg)

![Recurso de la Nota, página PDF 21; pie pendiente de cotejo](diagramas/X86-n02-p021-visual-05.png)

Lenguaje ensamblador

Introducci´on

Registros
Segmentaci´on
Stack

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 21; pie pendiente de cotejo](ilustraciones/X86-n02-p021-visual-03.png)

Fundamento segmentaci´on

Con direcciones de 16 bits, se pueden direccionar ´unicamente 64
KB.
Para sobreponerse a esto, se accede a la memoria de manera
segmentada pero con direcciones de 20 bits que permiten acceder
a 1MB.
No por esto deja de ser de 16 bits la arquitectura.

Departamento de Arquitectura
Intel 8086

### Página PDF 22 {#nota-x86-n02-p022}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p022-pagina.jpg)

![Recurso de la Nota, página PDF 22; pie pendiente de cotejo](diagramas/X86-n02-p022-visual-05.png)

Lenguaje ensamblador

Introducci´on

Registros
Segmentaci´on
Stack

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 22; pie pendiente de cotejo](ilustraciones/X86-n02-p022-visual-03.png)

Funcionamiento

Se disponen 4 registros de segmento (CS, DS, SS y ES) que se
utilizaran exclusivamente para el acceso a memoria.
Para acceder a memoria siempre utilizamos un registro de
segmento, el cual se multiplicar´a por 16 y se sumar´a a la direcci´on
indicada.
Direcci´on ﬁnal [20] = Registro de segmento * 24 + Direcci´on Indicada

Departamento de Arquitectura
Intel 8086

### Página PDF 23 {#nota-x86-n02-p023}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p023-pagina.jpg)

![Recurso de la Nota, página PDF 23; pie pendiente de cotejo](diagramas/X86-n02-p023-visual-05.png)

Lenguaje ensamblador

Introducci´on

Registros
Segmentaci´on
Stack

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 23; pie pendiente de cotejo](ilustraciones/X86-n02-p023-visual-03.png)

Segmentos

Esto de facto genera segmentos en la memoria.
Si CS = 0x3100, su segmento abarca desde 0x31000 hasta
0x40FFF.
Esto es una construcci´on y no un elemento visible en los datos de
la memoria. Puede existir solapamiento, incluso completo.

Departamento de Arquitectura
Intel 8086

### Página PDF 24 {#nota-x86-n02-p024}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p024-pagina.jpg)

![Recurso de la Nota, página PDF 24; pie pendiente de cotejo](diagramas/X86-n02-p024-visual-06.png)

Lenguaje ensamblador

Introducci´on

Registros
Segmentaci´on
Stack

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 24; pie pendiente de cotejo](ilustraciones/X86-n02-p024-visual-03.png)

Vista

![Recurso de la Nota, página PDF 24; pie pendiente de cotejo](ilustraciones/X86-n02-p024-visual-05.png)

Departamento de Arquitectura
Intel 8086

### Página PDF 25 {#nota-x86-n02-p025}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p025-pagina.jpg)

![Recurso de la Nota, página PDF 25; pie pendiente de cotejo](diagramas/X86-n02-p025-visual-11.png)

Lenguaje ensamblador

Introducci´on

Registros
Segmentaci´on
Stack

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 25; pie pendiente de cotejo](ilustraciones/X86-n02-p025-visual-03.png)

Ejercicio Segmentos

Si quisiera guardar un dato en la direcci´on f´ısica 0x31002, dados
los siguientes valores de registro de segmento. ¿Cu´al deber´ıa ser la
direcci´on segmentada?

Ejemplo
CS=0x3200
DS=0x5200
ES=0x3000
SS=0x0100

Departamento de Arquitectura
Intel 8086

### Página PDF 26 {#nota-x86-n02-p026}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p026-pagina.jpg)

![Recurso de la Nota, página PDF 26; pie pendiente de cotejo](diagramas/X86-n02-p026-visual-06.png)

Lenguaje ensamblador

Introducci´on

Registros
Segmentaci´on
Stack

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 26; pie pendiente de cotejo](ilustraciones/X86-n02-p026-visual-03.png)

Direcciones segmentadas
Desplazamiento

![Recurso de la Nota, página PDF 26; pie pendiente de cotejo](ilustraciones/X86-n02-p026-visual-05.png)

Departamento de Arquitectura
Intel 8086

### Página PDF 27 {#nota-x86-n02-p027}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p027-pagina.jpg)

![Recurso de la Nota, página PDF 27; pie pendiente de cotejo](diagramas/X86-n02-p027-visual-06.png)

Lenguaje ensamblador

Introducci´on

Registros
Segmentaci´on
Stack

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 27; pie pendiente de cotejo](ilustraciones/X86-n02-p027-visual-03.png)

Direcciones segmentadas
Segmento

![Recurso de la Nota, página PDF 27; pie pendiente de cotejo](ilustraciones/X86-n02-p027-visual-05.png)

Departamento de Arquitectura
Intel 8086

### Página PDF 28 {#nota-x86-n02-p028}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p028-pagina.jpg)

![Recurso de la Nota, página PDF 28; pie pendiente de cotejo](diagramas/X86-n02-p028-visual-08.png)

Lenguaje ensamblador

Introducci´on

Registros
Segmentaci´on
Stack

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 28; pie pendiente de cotejo](ilustraciones/X86-n02-p028-visual-03.png)

Endianess

Una palabra de memoria es un byte, una palabra del CPU son 2.
¿C´omo se dispone cuando se guarda en memoria?

El endianess como se almacena en memoria una palabra de la
arquitectura de tama˜no mayor.

Little endian indica que en la posici´on menor, va el byte
menos signiﬁcativo.

Big endian indica que en la posici´on menor, va el byte m´as
signiﬁcativo. (Internet)

Departamento de Arquitectura
Intel 8086

### Página PDF 29 {#nota-x86-n02-p029}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p029-pagina.jpg)

![Recurso de la Nota, página PDF 29; pie pendiente de cotejo](diagramas/X86-n02-p029-visual-11.png)

Lenguaje ensamblador

Introducci´on

Registros
Segmentaci´on
Stack

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 29; pie pendiente de cotejo](ilustraciones/X86-n02-p029-visual-03.png)

Ejercicio Segmentos

Si ejecutamos el siguiente c´odigo:

Ejemplo
mov AX, 0x1234
mov ES:[0x1000], AX

¿Qu´e hay en ES:[0x1001]?

Departamento de Arquitectura
Intel 8086

### Página PDF 30 {#nota-x86-n02-p030}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p030-pagina.jpg)

![Recurso de la Nota, página PDF 30; pie pendiente de cotejo](diagramas/X86-n02-p030-visual-05.png)

Lenguaje ensamblador

Introducci´on

Registros
Segmentaci´on
Stack

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 30; pie pendiente de cotejo](ilustraciones/X86-n02-p030-visual-03.png)

Introducci´on

La arquitectura Intel provee como herramienta para el programador
un stack implementado por hardware sobre memoria.
Este stack es un elemento central en la arquitectura, principalmente
en el pasaje de par´ametros y la invocaci´on a funciones.

Departamento de Arquitectura
Intel 8086

### Página PDF 31 {#nota-x86-n02-p031}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p031-pagina.jpg)

![Recurso de la Nota, página PDF 31; pie pendiente de cotejo](diagramas/X86-n02-p031-visual-07.png)

Lenguaje ensamblador

Introducci´on

Registros
Segmentaci´on
Stack

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 31; pie pendiente de cotejo](ilustraciones/X86-n02-p031-visual-03.png)

Funcionamiento

El stack se encuentra implementado en hardware como una pila
circular en el Stack Segmenta (SS) mediante dos punteros:

Stack Pointer, es el puntero a la ´ultima posici´on ocupada del
Stack.

Base Pointer, para direccionar en el stack.

Las posiciones del stack siempre ocupan dos bytes,
independientemente del tama˜no del dato que se inserta.

Departamento de Arquitectura
Intel 8086

### Página PDF 32 {#nota-x86-n02-p032}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p032-pagina.jpg)

![Recurso de la Nota, página PDF 32; pie pendiente de cotejo](diagramas/X86-n02-p032-visual-11.png)

Lenguaje ensamblador

Introducci´on

Registros
Segmentaci´on
Stack

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 32; pie pendiente de cotejo](ilustraciones/X86-n02-p032-visual-03.png)

Instrucciones

Con la instrucci´on PUSH agregaremos datos al stack.

Ejemplo
PUSH AX; Inserta el contenido del registro AX

; en el tope del stack.

Departamento de Arquitectura
Intel 8086

### Página PDF 33 {#nota-x86-n02-p033}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p033-pagina.jpg)

![Recurso de la Nota, página PDF 33; pie pendiente de cotejo](diagramas/X86-n02-p033-visual-11.png)

Lenguaje ensamblador

Introducci´on

Registros
Segmentaci´on
Stack

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 33; pie pendiente de cotejo](ilustraciones/X86-n02-p033-visual-03.png)

Instrucciones

Con la instrucci´on POP los retiraremos hacia otra posici´on. El
destino puede ser un registro u otra posici´on de memoria.

Ejemplo
POP CX; Carga en CX el contenido en el tope del stack.
POP ES:[BX]; Carga en la posici´on de memoria ES*16 +BX

; el contenido del tope del stack.

Departamento de Arquitectura
Intel 8086

### Página PDF 34 {#nota-x86-n02-p034}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p034-pagina.jpg)

![Recurso de la Nota, página PDF 34; pie pendiente de cotejo](diagramas/X86-n02-p034-visual-06.png)

Lenguaje ensamblador

Introducci´on

Registros
Segmentaci´on
Stack

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 34; pie pendiente de cotejo](ilustraciones/X86-n02-p034-visual-03.png)

Ejemplo

![Recurso de la Nota, página PDF 34; pie pendiente de cotejo](ilustraciones/X86-n02-p034-visual-05.png)

Departamento de Arquitectura
Intel 8086

### Página PDF 35 {#nota-x86-n02-p035}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p035-pagina.jpg)

![Recurso de la Nota, página PDF 35; pie pendiente de cotejo](diagramas/X86-n02-p035-visual-06.png)

Lenguaje ensamblador

Introducci´on

Registros
Segmentaci´on
Stack

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 35; pie pendiente de cotejo](ilustraciones/X86-n02-p035-visual-03.png)

Ejemplo

![Recurso de la Nota, página PDF 35; pie pendiente de cotejo](ilustraciones/X86-n02-p035-visual-05.png)

Departamento de Arquitectura
Intel 8086

### Página PDF 36 {#nota-x86-n02-p036}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p036-pagina.jpg)

![Recurso de la Nota, página PDF 36; pie pendiente de cotejo](diagramas/X86-n02-p036-visual-10.png)

Lenguaje ensamblador

Introducci´on

Set de instrucciones
Formato de Instrucci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 36; pie pendiente de cotejo](ilustraciones/X86-n02-p036-visual-03.png)

Set de Instrucciones

Intel 8086 es una arquitectura tipo CISC, set de instrucciones
amplio. Ej: CMPS, MUL
Instrucciones con accesos a memoria impl´ıcitos, duraci´on variable y
de largo variable.
Provee instrucciones:

Aritm´eticas (ADD, SUB, INC)

L´ogicas (AND, OR, XOR)

Control (JMP, JZ)

Transferencia de datos (MOV, IN, OUT, PUSH, POP)

Conﬁguraci´on (STI, CLI)

Departamento de Arquitectura
Intel 8086

### Página PDF 37 {#nota-x86-n02-p037}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p037-pagina.jpg)

![Recurso de la Nota, página PDF 37; pie pendiente de cotejo](diagramas/X86-n02-p037-visual-09.png)

Lenguaje ensamblador

Introducci´on

Set de instrucciones
Formato de Instrucci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 37; pie pendiente de cotejo](ilustraciones/X86-n02-p037-visual-03.png)

Caracter´ısticas b´asicas

Provee instrucciones:

Codiﬁcadas en largo variable (1 a 6 bytes).

Aceptan (a lo sumo) 2 operandos.

M´aximo 1 operando puede ser memoria.

Su formato nemot´ecnico es INSTR op1, op2

Departamento de Arquitectura
Intel 8086

### Página PDF 38 {#nota-x86-n02-p038}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p038-pagina.jpg)

![Recurso de la Nota, página PDF 38; pie pendiente de cotejo](diagramas/X86-n02-p038-visual-10.png)

Lenguaje ensamblador

Introducci´on

Set de instrucciones
Formato de Instrucci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 38; pie pendiente de cotejo](ilustraciones/X86-n02-p038-visual-03.png)

Modos de direccionamiento

Inmediato - mov AX, 2

Directo a Registro - mov AX, 2

Directo a Memoria - mov AX, ES:[0x200]

Indirecto por registro - mov AX, ES:[BX]

Indizado - mov AX, ES:[BX+SI]

Departamento de Arquitectura
Intel 8086

### Página PDF 39 {#nota-x86-n02-p039}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p039-pagina.jpg)

![Recurso de la Nota, página PDF 39; pie pendiente de cotejo](diagramas/X86-n02-p039-visual-06.png)

Lenguaje ensamblador

Introducci´on

Set de instrucciones
Formato de Instrucci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 39; pie pendiente de cotejo](ilustraciones/X86-n02-p039-visual-03.png)

Codiﬁcaci´on

![Recurso de la Nota, página PDF 39; pie pendiente de cotejo](ilustraciones/X86-n02-p039-visual-05.png)

Departamento de Arquitectura
Intel 8086

### Página PDF 40 {#nota-x86-n02-p040}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p040-pagina.jpg)

![Recurso de la Nota, página PDF 40; pie pendiente de cotejo](diagramas/X86-n02-p040-visual-10.png)

Lenguaje ensamblador

Generalidades
Constantes, instrucciones y etiquetas
Directivas
Ejemplos

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 40; pie pendiente de cotejo](ilustraciones/X86-n02-p040-visual-03.png)

Introducci´on

Veremos una versi´on b´asica de assembler Intel 8086.
Un programa escrito en assembler 8086 se compone de:

Comentarios

Constantes

Instrucciones

Etiquetas

Directivas

Con esto, el ensamblador generar´a el bitcode necesario.

Departamento de Arquitectura
Intel 8086

### Página PDF 41 {#nota-x86-n02-p041}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p041-pagina.jpg)

![Recurso de la Nota, página PDF 41; pie pendiente de cotejo](diagramas/X86-n02-p041-visual-11.png)

Lenguaje ensamblador

Generalidades
Constantes, instrucciones y etiquetas
Directivas
Ejemplos

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 41; pie pendiente de cotejo](ilustraciones/X86-n02-p041-visual-03.png)

Comentarios

Todo lo que se encuentre luego de un car´acter ; se toma como un
comentario.

Ejemplo
ADD AX, BX ; Esto es un comentario
; Esto tambi´en es un comentario
; MOV CX, AX esto no es una instrucci´on

Departamento de Arquitectura
Intel 8086

### Página PDF 42 {#nota-x86-n02-p042}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p042-pagina.jpg)

![Recurso de la Nota, página PDF 42; pie pendiente de cotejo](diagramas/X86-n02-p042-visual-15.png)

Lenguaje ensamblador

Generalidades
Constantes, instrucciones y etiquetas
Directivas
Ejemplos

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 42; pie pendiente de cotejo](ilustraciones/X86-n02-p042-visual-03.png)

Constantes

Utilizado para indicar datos constantes y datos iniciales.

Binarios, octales y hexadecimales

001101b
664o
FE53h o 0xFE53
Enteros

23
-120
Strings

‘‘c’’
‘‘Hola mundo!’’

Departamento de Arquitectura
Intel 8086

### Página PDF 43 {#nota-x86-n02-p043}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p043-pagina.jpg)

![Recurso de la Nota, página PDF 43; pie pendiente de cotejo](diagramas/X86-n02-p043-visual-05.png)

Lenguaje ensamblador

Generalidades
Constantes, instrucciones y etiquetas
Directivas
Ejemplos

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 43; pie pendiente de cotejo](ilustraciones/X86-n02-p043-visual-03.png)

Instrucciones

Las instrucciones se escribir´an una a continuaci´on de la otra, el
ensamblador las traducir´a a bytes y concatenar´a en memoria de la
misma forma.
Cada instrucci´on tiene un largo variable, por lo que no es f´acil
saber cuanto ocupa un programa o una instrucci´on en memoria.
Lista fundamental en la cartilla del curso (disponible en ex´amenes
y pruebas).

Departamento de Arquitectura
Intel 8086

### Página PDF 44 {#nota-x86-n02-p044}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p044-pagina.jpg)

![Recurso de la Nota, página PDF 44; pie pendiente de cotejo](diagramas/X86-n02-p044-visual-06.png)

Lenguaje ensamblador

Generalidades
Constantes, instrucciones y etiquetas
Directivas
Ejemplos

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 44; pie pendiente de cotejo](ilustraciones/X86-n02-p044-visual-03.png)

Instrucciones
ADD en la notas

![Recurso de la Nota, página PDF 44; pie pendiente de cotejo](ilustraciones/X86-n02-p044-visual-05.png)

Departamento de Arquitectura
Intel 8086

### Página PDF 45 {#nota-x86-n02-p045}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p045-pagina.jpg)

![Recurso de la Nota, página PDF 45; pie pendiente de cotejo](diagramas/X86-n02-p045-visual-05.png)

Lenguaje ensamblador

Generalidades
Constantes, instrucciones y etiquetas
Directivas
Ejemplos

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 45; pie pendiente de cotejo](ilustraciones/X86-n02-p045-visual-03.png)

Etiquetas

Utilizado para tener referencias accesibles a diferentes posiciones
de memoria de datos o c´odigo.
Referencia la primera posici´on del dato o instrucci´on a
continuaci´on.
Pueden estar formadas por letras y n´umeros.

Departamento de Arquitectura
Intel 8086

### Página PDF 46 {#nota-x86-n02-p046}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p046-pagina.jpg)

![Recurso de la Nota, página PDF 46; pie pendiente de cotejo](diagramas/X86-n02-p046-visual-06.png)

Lenguaje ensamblador

Generalidades
Constantes, instrucciones y etiquetas
Directivas
Ejemplos

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 46; pie pendiente de cotejo](ilustraciones/X86-n02-p046-visual-03.png)

Etiquetas

![Recurso de la Nota, página PDF 46; pie pendiente de cotejo](ilustraciones/X86-n02-p046-visual-05.png)

Departamento de Arquitectura
Intel 8086

### Página PDF 47 {#nota-x86-n02-p047}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p047-pagina.jpg)

![Recurso de la Nota, página PDF 47; pie pendiente de cotejo](diagramas/X86-n02-p047-visual-08.png)

Lenguaje ensamblador

Generalidades
Constantes, instrucciones y etiquetas
Directivas
Ejemplos

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 47; pie pendiente de cotejo](ilustraciones/X86-n02-p047-visual-03.png)

Directivas

Utilizado para indicar datos constantes y datos iniciales.

EQU

DB, DW, DDW, DUP

PROC y ENDP

Departamento de Arquitectura
Intel 8086

### Página PDF 48 {#nota-x86-n02-p048}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p048-pagina.jpg)

![Recurso de la Nota, página PDF 48; pie pendiente de cotejo](diagramas/X86-n02-p048-visual-11.png)

Lenguaje ensamblador

Generalidades
Constantes, instrucciones y etiquetas
Directivas
Ejemplos

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 48; pie pendiente de cotejo](ilustraciones/X86-n02-p048-visual-03.png)

EQU

EQU se utiliza para deﬁnir constantes y atajos para programar.

Ejemplo
max_posiciones EQU 8
tam_arreglo EQU max_posiciones * 4

Departamento de Arquitectura
Intel 8086

### Página PDF 49 {#nota-x86-n02-p049}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p049-pagina.jpg)

![Recurso de la Nota, página PDF 49; pie pendiente de cotejo](diagramas/X86-n02-p049-visual-11.png)

Lenguaje ensamblador

Generalidades
Constantes, instrucciones y etiquetas
Directivas
Ejemplos

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 49; pie pendiente de cotejo](ilustraciones/X86-n02-p049-visual-03.png)

DB, DW, DDW

DB, DW y DDW se utilizan para declarar datos inicializados. Byte,
Word y Double Word respectivamente.

Ejemplo
db 0x93 ; un byte con valor 0x93
db 0x94,0x95,0x96,0x97 ; cuatro bytes consecutivos
db ’q’ ; un byte con el valor ascii de q
dw 0x5A0 ; 0xA0 0x05
dw ’abc’ ; 4 bytes con 0x61 0x62 0x63 0x00
ddw 0x12345678 ; ocho bytes 0x78 0x56 0x34 0x12

Departamento de Arquitectura
Intel 8086

### Página PDF 50 {#nota-x86-n02-p050}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p050-pagina.jpg)

![Recurso de la Nota, página PDF 50; pie pendiente de cotejo](diagramas/X86-n02-p050-visual-11.png)

Lenguaje ensamblador

Generalidades
Constantes, instrucciones y etiquetas
Directivas
Ejemplos

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 50; pie pendiente de cotejo](ilustraciones/X86-n02-p050-visual-03.png)

DUP

DUP permite repetir declaraciones.

Ejemplo
db 5 dup(0x93) ; 5 bytes con valor 0x93
dw 3 dup(0x5A0) ; 6 bytes 0xA0 0x05 0xA0 0x05 0xA0 0x05

Departamento de Arquitectura
Intel 8086

### Página PDF 51 {#nota-x86-n02-p051}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p051-pagina.jpg)

![Recurso de la Nota, página PDF 51; pie pendiente de cotejo](diagramas/X86-n02-p051-visual-11.png)

Lenguaje ensamblador

Generalidades
Constantes, instrucciones y etiquetas
Directivas
Ejemplos

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 51; pie pendiente de cotejo](ilustraciones/X86-n02-p051-visual-03.png)

PROC y ENDP

Marcan el principio y ﬁn de procedimientos.
Para deﬁnir un procedimiento

Ejemplo
nombreProc PROC

ADD AX, ...
...
nombreProc ENDP

Departamento de Arquitectura
Intel 8086

### Página PDF 52 {#nota-x86-n02-p052}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p052-pagina.jpg)

![Recurso de la Nota, página PDF 52; pie pendiente de cotejo](diagramas/X86-n02-p052-visual-05.png)

Lenguaje ensamblador

Generalidades
Constantes, instrucciones y etiquetas
Directivas
Ejemplos

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 52; pie pendiente de cotejo](ilustraciones/X86-n02-p052-visual-03.png)

Ejemplo 1

Intercambiar el contenido de AX y BX.

intercambiar PROC

push AX
mov AX, BX
pop BX
ret
intercambiar ENDP

Departamento de Arquitectura
Intel 8086

### Página PDF 53 {#nota-x86-n02-p053}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p053-pagina.jpg)

![Recurso de la Nota, página PDF 53; pie pendiente de cotejo](diagramas/X86-n02-p053-visual-05.png)

Lenguaje ensamblador

Generalidades
Constantes, instrucciones y etiquetas
Directivas
Ejemplos

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 53; pie pendiente de cotejo](ilustraciones/X86-n02-p053-visual-03.png)

Ejemplo 2

Calcular la suma de una posici´on en memoria con AX y guardar en
otra.

; En DS

push AX
add AX, [BX]
mov BX, resultadoMem
mov [BX], AX
pop AX
ret
sumaMem ENDP

operandoMem dw ...
resultadoMem dw 0

; En CS
sumaMem PROC

; Cargo dir en BX
mov BX, operandoMem

Departamento de Arquitectura
Intel 8086

### Página PDF 54 {#nota-x86-n02-p054}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p054-pagina.jpg)

![Recurso de la Nota, página PDF 54; pie pendiente de cotejo](diagramas/X86-n02-p054-visual-05.png)

Introducci´on
IF
IF-ELSE
While
Anidado
Recomendaciones
Introducci´on

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 54; pie pendiente de cotejo](ilustraciones/X86-n02-p054-visual-03.png)

Para implementar algoritmos, precisamos controlar el ﬂujo de
nuestro programa.
La siguiente instrucci´on a ejecutar por el CPU puede que no sea la
que est´a a continuaci´on.

Departamento de Arquitectura
Intel 8086

### Página PDF 55 {#nota-x86-n02-p055}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p055-pagina.jpg)

![Recurso de la Nota, página PDF 55; pie pendiente de cotejo](diagramas/X86-n02-p055-visual-05.png)

Introducci´on
IF
IF-ELSE
While
Anidado
Recomendaciones
Introducci´on

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 55; pie pendiente de cotejo](ilustraciones/X86-n02-p055-visual-03.png)

Para esto, contamos en assembler con las instrucciones de salto.
Mediante su combinaci´on y estructurando el c´odigo
adecuadamente, lograremos compilar estructuras de control de alto
nivel.

Departamento de Arquitectura
Intel 8086

### Página PDF 56 {#nota-x86-n02-p056}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p056-pagina.jpg)

![Recurso de la Nota, página PDF 56; pie pendiente de cotejo](diagramas/X86-n02-p056-visual-05.png)

Introducci´on
IF
IF-ELSE
While
Anidado
Recomendaciones
CMP

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 56; pie pendiente de cotejo](ilustraciones/X86-n02-p056-visual-03.png)

La instrucci´on CMP es ´util (aunque no indispensable) para compilar
estructuras de control.
Nos permite comparar dos operandos, sin necesidad de almacenar
el resultado aunque si modiﬁcando las ﬂags.
Realiza una resta entre los operandos y descarta el resultado.

Departamento de Arquitectura
Intel 8086

### Página PDF 57 {#nota-x86-n02-p057}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p057-pagina.jpg)

![Recurso de la Nota, página PDF 57; pie pendiente de cotejo](diagramas/X86-n02-p057-visual-07.png)

Introducci´on
IF
IF-ELSE
While
Anidado
Recomendaciones
Jumps

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 57; pie pendiente de cotejo](ilustraciones/X86-n02-p057-visual-03.png)

Las instrucciones de salto (jumps) son imprescindibles para
compilar estructuras de control.
T´ıpicamente:

Si estamos frente a una bifurcaci´on, tomaremos un salto hacia
delante en el c´odigo.

Si estamos frente al ﬁnal de un bucle, tomaremos un salto
hacia atr´as en el c´odigo.

Departamento de Arquitectura
Intel 8086

### Página PDF 58 {#nota-x86-n02-p058}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p058-pagina.jpg)

![Recurso de la Nota, página PDF 58; pie pendiente de cotejo](diagramas/X86-n02-p058-visual-13.png)

Introducci´on
IF
IF-ELSE
While
Anidado
Recomendaciones
Jumps

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 58; pie pendiente de cotejo](ilustraciones/X86-n02-p058-visual-03.png)

Las instrucciones de salto (jumps) pueden ser condicionales o
incondicionales:

El salto incondicional (JMP) se toma siempre.
Los saltos condicionales se toman de acuerdo al valor de una
condici´on, las cuales se calculan de acuerdo al valor de las
ﬂags.

JZ - Jump If Zero
JNZ - Jump If Not Zero
JA - Jump If Above (Sin signo)
JG - Jump If Great (Con signo)
JNLE - Jump If Not Less or Equal (Con signo)
. . .

Departamento de Arquitectura
Intel 8086

### Página PDF 59 {#nota-x86-n02-p059}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p059-pagina.jpg)

![Recurso de la Nota, página PDF 59; pie pendiente de cotejo](diagramas/X86-n02-p059-visual-06.png)

Introducci´on
IF
IF-ELSE
While
Anidado
Recomendaciones
IF

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 59; pie pendiente de cotejo](ilustraciones/X86-n02-p059-visual-03.png)

¿C´omo es una estructura IF?

![Recurso de la Nota, página PDF 59; pie pendiente de cotejo](ilustraciones/X86-n02-p059-visual-05.png)

Departamento de Arquitectura
Intel 8086

### Página PDF 60 {#nota-x86-n02-p060}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p060-pagina.jpg)

![Recurso de la Nota, página PDF 60; pie pendiente de cotejo](diagramas/X86-n02-p060-visual-06.png)

Introducci´on
IF
IF-ELSE
While
Anidado
Recomendaciones
Alto Nivel

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 60; pie pendiente de cotejo](ilustraciones/X86-n02-p060-visual-03.png)

En alto nivel, ´unicamente si la condici´on es verdadera ejecutaremos
un cierto bloque de c´odigo.

![Recurso de la Nota, página PDF 60; pie pendiente de cotejo](ilustraciones/X86-n02-p060-visual-05.png)

Departamento de Arquitectura
Intel 8086

### Página PDF 61 {#nota-x86-n02-p061}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p061-pagina.jpg)

![Recurso de la Nota, página PDF 61; pie pendiente de cotejo](diagramas/X86-n02-p061-visual-06.png)

Introducci´on
IF
IF-ELSE
While
Anidado
Recomendaciones
Ensamblador

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 61; pie pendiente de cotejo](ilustraciones/X86-n02-p061-visual-03.png)

En ensamblador, si la condici´on no es cierta, nos saltearemos un
cierto bloque de c´odigo.

![Recurso de la Nota, página PDF 61; pie pendiente de cotejo](ilustraciones/X86-n02-p061-visual-05.png)

Departamento de Arquitectura
Intel 8086

### Página PDF 62 {#nota-x86-n02-p062}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p062-pagina.jpg)

![Recurso de la Nota, página PDF 62; pie pendiente de cotejo](diagramas/X86-n02-p062-visual-05.png)

Introducci´on
IF
IF-ELSE
While
Anidado
Recomendaciones
Ejemplo

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 62; pie pendiente de cotejo](ilustraciones/X86-n02-p062-visual-03.png)

Ejercicio:
Implementar una funci´on que reciba en AX un n´umero y devuelva
en DX 1 si es m´ultiplo de 4 o 0 en caso contrario

Departamento de Arquitectura
Intel 8086

### Página PDF 63 {#nota-x86-n02-p063}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p063-pagina.jpg)

![Recurso de la Nota, página PDF 63; pie pendiente de cotejo](diagramas/X86-n02-p063-visual-06.png)

Introducci´on
IF
IF-ELSE
While
Anidado
Recomendaciones
IF-ELSE

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 63; pie pendiente de cotejo](ilustraciones/X86-n02-p063-visual-03.png)

¿C´omo es una estructura IF-ELSE?

![Recurso de la Nota, página PDF 63; pie pendiente de cotejo](ilustraciones/X86-n02-p063-visual-05.png)

Departamento de Arquitectura
Intel 8086

### Página PDF 64 {#nota-x86-n02-p064}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p064-pagina.jpg)

![Recurso de la Nota, página PDF 64; pie pendiente de cotejo](diagramas/X86-n02-p064-visual-06.png)

Introducci´on
IF
IF-ELSE
While
Anidado
Recomendaciones
Alto Nivel

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 64; pie pendiente de cotejo](ilustraciones/X86-n02-p064-visual-03.png)

En alto nivel, si una condici´on es verdadera se ejecutar´a un cierto
bloque de c´odigo. Si no, se ejecutar´a otro bloque de c´odigo.

![Recurso de la Nota, página PDF 64; pie pendiente de cotejo](ilustraciones/X86-n02-p064-visual-05.png)

Departamento de Arquitectura
Intel 8086

### Página PDF 65 {#nota-x86-n02-p065}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p065-pagina.jpg)

![Recurso de la Nota, página PDF 65; pie pendiente de cotejo](diagramas/X86-n02-p065-visual-06.png)

Introducci´on
IF
IF-ELSE
While
Anidado
Recomendaciones
Ensamblador

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 65; pie pendiente de cotejo](ilustraciones/X86-n02-p065-visual-03.png)

![Recurso de la Nota, página PDF 65; pie pendiente de cotejo](ilustraciones/X86-n02-p065-visual-05.png)

Departamento de Arquitectura
Intel 8086

### Página PDF 66 {#nota-x86-n02-p066}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p066-pagina.jpg)

![Recurso de la Nota, página PDF 66; pie pendiente de cotejo](diagramas/X86-n02-p066-visual-05.png)

Introducci´on
IF
IF-ELSE
While
Anidado
Recomendaciones
Ejemplo

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 66; pie pendiente de cotejo](ilustraciones/X86-n02-p066-visual-03.png)

Ejercicio:
Implementar una funci´on que reciba en AX una letra y devuelva en
DX 1 si es anterior a la ’Z’.

Departamento de Arquitectura
Intel 8086

### Página PDF 67 {#nota-x86-n02-p067}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p067-pagina.jpg)

![Recurso de la Nota, página PDF 67; pie pendiente de cotejo](diagramas/X86-n02-p067-visual-06.png)

Introducci´on
IF
IF-ELSE
While
Anidado
Recomendaciones
WHILE

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 67; pie pendiente de cotejo](ilustraciones/X86-n02-p067-visual-03.png)

¿C´omo es una estructura WHILE?

![Recurso de la Nota, página PDF 67; pie pendiente de cotejo](ilustraciones/X86-n02-p067-visual-05.png)

Departamento de Arquitectura
Intel 8086

### Página PDF 68 {#nota-x86-n02-p068}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p068-pagina.jpg)

![Recurso de la Nota, página PDF 68; pie pendiente de cotejo](diagramas/X86-n02-p068-visual-06.png)

Introducci´on
IF
IF-ELSE
While
Anidado
Recomendaciones
Alto Nivel

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 68; pie pendiente de cotejo](ilustraciones/X86-n02-p068-visual-03.png)

En alto nivel, si una condici´on es verdadera se ejecutar´a un cierto
bloque de c´odigo. Al terminar, volver´a a evaluarse la condici´on.
Siempre que sea falsa, no se ejecutar´a el bloque de c´odigo y se
seguir´a a continuaci´on.

![Recurso de la Nota, página PDF 68; pie pendiente de cotejo](ilustraciones/X86-n02-p068-visual-05.png)

Departamento de Arquitectura
Intel 8086

### Página PDF 69 {#nota-x86-n02-p069}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p069-pagina.jpg)

![Recurso de la Nota, página PDF 69; pie pendiente de cotejo](diagramas/X86-n02-p069-visual-06.png)

Introducci´on
IF
IF-ELSE
While
Anidado
Recomendaciones
Ensamblador

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 69; pie pendiente de cotejo](ilustraciones/X86-n02-p069-visual-03.png)

![Recurso de la Nota, página PDF 69; pie pendiente de cotejo](ilustraciones/X86-n02-p069-visual-05.png)

Departamento de Arquitectura
Intel 8086

### Página PDF 70 {#nota-x86-n02-p070}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p070-pagina.jpg)

![Recurso de la Nota, página PDF 70; pie pendiente de cotejo](diagramas/X86-n02-p070-visual-06.png)

Introducci´on
IF
IF-ELSE
While
Anidado
Recomendaciones
Anidado

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 70; pie pendiente de cotejo](ilustraciones/X86-n02-p070-visual-03.png)

Es posible anidar estructuras de control.

![Recurso de la Nota, página PDF 70; pie pendiente de cotejo](ilustraciones/X86-n02-p070-visual-05.png)

Departamento de Arquitectura
Intel 8086

### Página PDF 71 {#nota-x86-n02-p071}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p071-pagina.jpg)

![Recurso de la Nota, página PDF 71; pie pendiente de cotejo](diagramas/X86-n02-p071-visual-05.png)

Introducci´on
IF
IF-ELSE
While
Anidado
Recomendaciones
Claridad del c´odigo

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 71; pie pendiente de cotejo](ilustraciones/X86-n02-p071-visual-03.png)

Es importante mantener el c´odigo claro mientras se realiza en
papel.
Es f´acil perderse y confundir saltos, olvidarse etiquetas, etc. . .
M´as a´un en un examen.

Departamento de Arquitectura
Intel 8086

### Página PDF 72 {#nota-x86-n02-p072}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p072-pagina.jpg)

![Recurso de la Nota, página PDF 72; pie pendiente de cotejo](diagramas/X86-n02-p072-visual-05.png)

Introducci´on
IF
IF-ELSE
While
Anidado
Recomendaciones
Evitar condiciones complejas

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 72; pie pendiente de cotejo](ilustraciones/X86-n02-p072-visual-03.png)

Al escribir c´odigo de alto nivel, hay que tratar de estar atento a no
utilizar condiciones extremadamente complejas o de muchos
t´erminos en las estructuras de control.
Es f´acil confundirse y perderse. M´as a´un en un examen.

Departamento de Arquitectura
Intel 8086

### Página PDF 73 {#nota-x86-n02-p073}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p073-pagina.jpg)

![Recurso de la Nota, página PDF 73; pie pendiente de cotejo](diagramas/X86-n02-p073-visual-05.png)

Introducci´on
IF
IF-ELSE
While
Anidado
Recomendaciones
Evitar anidaciones excesivas

Lenguaje ensamblador

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

![Recurso de la Nota, página PDF 73; pie pendiente de cotejo](ilustraciones/X86-n02-p073-visual-03.png)

Al escribir c´odigo de alto nivel, hay que tratar de estar atento a no
utilizar estructuras de control anidadas en exceso.
Es f´acil perderse y confundir saltos, olvidarse etiquetas, etc. . .
M´as a´un en un examen.

Departamento de Arquitectura
Intel 8086

### Página PDF 74 {#nota-x86-n02-p074}

[Referencia visual de la página original](verificaciones/paginas/X86-n02-p074-pagina.jpg)

![Recurso de la Nota, página PDF 74; pie pendiente de cotejo](diagramas/X86-n02-p074-visual-03.png)

Lenguaje ensamblador

Introducci´on
IF
IF-ELSE
While
Anidado
Recomendaciones

Introducci´on

Memoria
Instrucciones
Assembler 8086
Estructuras de Control

Preguntas

Departamento de Arquitectura
Intel 8086

## Fuente 3: Notas_8086_Parte2_Funciones_y_Datos_2016

Origen: Material_Curso/Temario/11_Arquitectura_Intel_x86/Notas_8086_Parte2_Funciones_y_Datos_2016.pdf (blob e66cbc6be3ed9097c0bdf8d3bed4e0b31c177f30).

### Página PDF 1 {#nota-x86-n03-p001}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p001-pagina.jpg)

![Recurso de la Nota, página PDF 1; pie pendiente de cotejo](diagramas/X86-n03-p001-visual-08.png)

Variables
Tipos de datos

Funciones
Recursi´on

Funciones y Datos en Intel 8086

Departamento de Arquitectura1

1Instituto de Computaci´on
Facultad de Ingenier´ıa
Universidad de la Rep´ublica

Arquitectura de Computadoras, 2016

Departamento de Arquitectura
Funciones 8086

### Página PDF 2 {#nota-x86-n03-p002}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p002-pagina.jpg)

![Recurso de la Nota, página PDF 2; pie pendiente de cotejo](diagramas/X86-n03-p002-visual-16.png)

Variables
Tipos de datos

Funciones
Recursi´on
Temas

![Recurso de la Nota, página PDF 2; pie pendiente de cotejo](ilustraciones/X86-n03-p002-visual-03.png)

3
Funciones

1
Variables

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros

2
Tipos de datos

Tipos at´omicos
Tipos estructurados
Tipos compuestos

4
Recursi´on

Departamento de Arquitectura
Funciones 8086

### Página PDF 3 {#nota-x86-n03-p003}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p003-pagina.jpg)

![Recurso de la Nota, página PDF 3; pie pendiente de cotejo](diagramas/X86-n03-p003-visual-05.png)

Variables
Tipos de datos

Funciones
Recursi´on
Introducci´on

![Recurso de la Nota, página PDF 3; pie pendiente de cotejo](ilustraciones/X86-n03-p003-visual-03.png)

Por deﬁnici´on, una variable es un espacio en memoria con un
nombre asignado.
En alto nivel todos conocemos el concepto de variable. En
assembler, esto se mapea a posiciones de memoria con una
etiqueta.
El tipo de una variable de alto nivel se reﬂeja en el tama˜no que
ocupan en memoria.
Tampoco hay new o delete, son funciones de alto nivel.

Departamento de Arquitectura
Funciones 8086

### Página PDF 4 {#nota-x86-n03-p004}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p004-pagina.jpg)

![Recurso de la Nota, página PDF 4; pie pendiente de cotejo](diagramas/X86-n03-p004-visual-06.png)

Variables
Tipos de datos

Funciones
Recursi´on
Tipos en memoria

![Recurso de la Nota, página PDF 4; pie pendiente de cotejo](ilustraciones/X86-n03-p004-visual-03.png)

![Recurso de la Nota, página PDF 4; pie pendiente de cotejo](ilustraciones/X86-n03-p004-visual-05.png)

Departamento de Arquitectura
Funciones 8086

### Página PDF 5 {#nota-x86-n03-p005}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p005-pagina.jpg)

![Recurso de la Nota, página PDF 5; pie pendiente de cotejo](diagramas/X86-n03-p005-visual-05.png)

Variables
Tipos de datos

Funciones
Recursi´on
¿C´omo se compila?

![Recurso de la Nota, página PDF 5; pie pendiente de cotejo](ilustraciones/X86-n03-p005-visual-03.png)

Las variables siempre tendr´an una posici´on de memoria asignada.
En base a su alcance, decidiremos si almacenarla en memoria,
stack o un registro.

Departamento de Arquitectura
Funciones 8086

### Página PDF 6 {#nota-x86-n03-p006}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p006-pagina.jpg)

![Recurso de la Nota, página PDF 6; pie pendiente de cotejo](diagramas/X86-n03-p006-visual-05.png)

Variables
Tipos de datos

Funciones
Recursi´on
Alcance

![Recurso de la Nota, página PDF 6; pie pendiente de cotejo](ilustraciones/X86-n03-p006-visual-03.png)

Una variable con un alcance (scope) corto, podremos ubicarla
´unicamente en un registro.
Una variable global, s´ı o s´ı debe tener un espacio en memoria
principal.
Veremos m´as sobre esto al ver funciones.

Departamento de Arquitectura
Funciones 8086

### Página PDF 7 {#nota-x86-n03-p007}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p007-pagina.jpg)

![Recurso de la Nota, página PDF 7; pie pendiente de cotejo](diagramas/X86-n03-p007-visual-08.png)

Variables
Tipos de datos

Funciones
Recursi´on
Programaci´on bajo nivel

![Recurso de la Nota, página PDF 7; pie pendiente de cotejo](ilustraciones/X86-n03-p007-visual-03.png)

Impasse
Hay ”malas pr´acticas”de programaci´on en alto nivel que son
necesarias en bajo nivel.

while (true)

Variables globales

goto/jmp

Es importante tener en cuenta la diferencia de herramientas y
objetivos!

Departamento de Arquitectura
Funciones 8086

### Página PDF 8 {#nota-x86-n03-p008}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p008-pagina.jpg)

![Recurso de la Nota, página PDF 8; pie pendiente de cotejo](diagramas/X86-n03-p008-visual-05.png)

Variables
Tipos de datos

Tipos at´omicos
Tipos estructurados
Tipos compuestos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 8; pie pendiente de cotejo](ilustraciones/X86-n03-p008-visual-03.png)

Introducci´on

A pesar de que varios de los conceptos vertidos aqu´ı son de alcance
general, nos restringiremos a la arquitectura Intel 8086.

Departamento de Arquitectura
Funciones 8086

### Página PDF 9 {#nota-x86-n03-p009}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p009-pagina.jpg)

![Recurso de la Nota, página PDF 9; pie pendiente de cotejo](diagramas/X86-n03-p009-visual-07.png)

Variables
Tipos de datos

Tipos at´omicos
Tipos estructurados
Tipos compuestos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 9; pie pendiente de cotejo](ilustraciones/X86-n03-p009-visual-03.png)

Tipos B´asicos

char (1 byte)

short y unsigned short (2 bytes)

Departamento de Arquitectura
Funciones 8086

### Página PDF 10 {#nota-x86-n03-p010}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p010-pagina.jpg)

![Recurso de la Nota, página PDF 10; pie pendiente de cotejo](diagramas/X86-n03-p010-visual-07.png)

Variables
Tipos de datos

Tipos at´omicos
Tipos estructurados
Tipos compuestos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 10; pie pendiente de cotejo](ilustraciones/X86-n03-p010-visual-03.png)

Punteros

Los punteros en Intel 8086 pueden ser:

en el mismo segmento (2 bytes para el desplazamiento)

en otro segmento (4 bytes, 2 desplazamiento y 2 segmento)

Usualmente trabajaremos con punteros en el mismo segemento.

Departamento de Arquitectura
Funciones 8086

### Página PDF 11 {#nota-x86-n03-p011}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p011-pagina.jpg)

![Recurso de la Nota, página PDF 11; pie pendiente de cotejo](diagramas/X86-n03-p011-visual-05.png)

Variables
Tipos de datos

Tipos at´omicos
Tipos estructurados
Tipos compuestos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 11; pie pendiente de cotejo](ilustraciones/X86-n03-p011-visual-03.png)

Compilar Arreglos

Para compilar un arreglo en Intel, disponemos un elemento del
arreglo a continuaci´on del otro.
Cada elemento del arreglo ocupa lo que ocupa el tipo de datos del
arreglo.

Departamento de Arquitectura
Funciones 8086

### Página PDF 12 {#nota-x86-n03-p012}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p012-pagina.jpg)

![Recurso de la Nota, página PDF 12; pie pendiente de cotejo](diagramas/X86-n03-p012-visual-11.png)

Variables
Tipos de datos

Tipos at´omicos
Tipos estructurados
Tipos compuestos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 12; pie pendiente de cotejo](ilustraciones/X86-n03-p012-visual-03.png)

Manipular arreglos

Sumar 10 elementos de un arreglo de enteros que comienza en
[BX]

Ejemplo

MOV SI, 0
MOV AX, 0
MOV CX, 0
evaluar:

ADD AX, [BX+SI]
ADD SI, 2 ; Tama~no elem
INC CX ; Posici´on
JMP evaluar
fin: ...

CMP CX, 10
JE fin

Departamento de Arquitectura
Funciones 8086

### Página PDF 13 {#nota-x86-n03-p013}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p013-pagina.jpg)

![Recurso de la Nota, página PDF 13; pie pendiente de cotejo](diagramas/X86-n03-p013-visual-06.png)

Variables
Tipos de datos

Tipos at´omicos
Tipos estructurados
Tipos compuestos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 13; pie pendiente de cotejo](ilustraciones/X86-n03-p013-visual-03.png)

Arreglo en memoria

![Recurso de la Nota, página PDF 13; pie pendiente de cotejo](ilustraciones/X86-n03-p013-visual-05.png)

Departamento de Arquitectura
Funciones 8086

### Página PDF 14 {#nota-x86-n03-p014}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p014-pagina.jpg)

![Recurso de la Nota, página PDF 14; pie pendiente de cotejo](diagramas/X86-n03-p014-visual-05.png)

Variables
Tipos de datos

Tipos at´omicos
Tipos estructurados
Tipos compuestos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 14; pie pendiente de cotejo](ilustraciones/X86-n03-p014-visual-03.png)

Compilar Structs

Para compilar un struct en Intel, disponemos un elemento del
struct continuaci´on del otro en el orden que son declarados.
El struct ocupa la suma de lo que ocupan sus elementos.

Departamento de Arquitectura
Funciones 8086

### Página PDF 15 {#nota-x86-n03-p015}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p015-pagina.jpg)

![Recurso de la Nota, página PDF 15; pie pendiente de cotejo](diagramas/X86-n03-p015-visual-05.png)

Variables
Tipos de datos

Tipos at´omicos
Tipos estructurados
Tipos compuestos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 15; pie pendiente de cotejo](ilustraciones/X86-n03-p015-visual-03.png)

Manipular Structs

Acceso a los componentes de un struct ubicado en [BX]

struct ejemplo{

; si BX apunta al incio

short x, y;
char a, b;
};
// ocupa 6 bytes

mov AX, [BX] ; x
mov AX, [BX+2] ; y
mov AX, [BX+4] ; a
mov AX, [BX+5] ; b

Departamento de Arquitectura
Funciones 8086

### Página PDF 16 {#nota-x86-n03-p016}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p016-pagina.jpg)

![Recurso de la Nota, página PDF 16; pie pendiente de cotejo](diagramas/X86-n03-p016-visual-05.png)

Variables
Tipos de datos

Tipos at´omicos
Tipos estructurados
Tipos compuestos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 16; pie pendiente de cotejo](ilustraciones/X86-n03-p016-visual-03.png)

Manipular Structs

Acceso a los componentes de un struct ubicado en [BX]

struct ejemplo{
short x, y;
char a, b;
};
// ocupa 6 bytes

; si BX apunta al incio
mov AX, [BX] ; x
mov AX, [BX+2] ; y

mov AX, [BX+4] ; a
mov AX, [BX+5] ; b

Departamento de Arquitectura
Funciones 8086

### Página PDF 17 {#nota-x86-n03-p017}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p017-pagina.jpg)

![Recurso de la Nota, página PDF 17; pie pendiente de cotejo](diagramas/X86-n03-p017-visual-06.png)

Variables
Tipos de datos

Tipos at´omicos
Tipos estructurados
Tipos compuestos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 17; pie pendiente de cotejo](ilustraciones/X86-n03-p017-visual-03.png)

Struct en memoria

![Recurso de la Nota, página PDF 17; pie pendiente de cotejo](ilustraciones/X86-n03-p017-visual-05.png)

Departamento de Arquitectura
Funciones 8086

### Página PDF 18 {#nota-x86-n03-p018}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p018-pagina.jpg)

![Recurso de la Nota, página PDF 18; pie pendiente de cotejo](diagramas/X86-n03-p018-visual-05.png)

Variables
Tipos de datos

Tipos at´omicos
Tipos estructurados
Tipos compuestos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 18; pie pendiente de cotejo](ilustraciones/X86-n03-p018-visual-03.png)

Compilar Tipos Compuestos

Nos referimos como tipos compuestos aquellos que utilizan m´as de
un tipo estructurado en su deﬁnici´on.
Para compilarlos, seguiremos las pautas planteadas para cada uno
de los tipos, teniendo en cuenta ´unicamente que sus componentes
no son tipos b´asicos.

Departamento de Arquitectura
Funciones 8086

### Página PDF 19 {#nota-x86-n03-p019}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p019-pagina.jpg)

![Recurso de la Nota, página PDF 19; pie pendiente de cotejo](diagramas/X86-n03-p019-visual-05.png)

Variables
Tipos de datos

Tipos at´omicos
Tipos estructurados
Tipos compuestos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 19; pie pendiente de cotejo](ilustraciones/X86-n03-p019-visual-03.png)

Manipular Tipos Compuestos

Sumar 10 componentes enteros de un arreglo de structs que
comienza en [BX]

typedef struct{

evaluar:
CMP CX, 10
JE fin
ADD AX, [BX+SI+1]
ADD SI, 3 ; Tama~no elem
INC CX ; Posici´on
JMP evaluar
fin: ...

char a;
short x;
} ejemplo;
ejemplo arreglo[10];

; arreglo

MOV SI, 0
MOV AX, 0
MOV CX, 0

Departamento de Arquitectura
Funciones 8086

### Página PDF 20 {#nota-x86-n03-p020}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p020-pagina.jpg)

![Recurso de la Nota, página PDF 20; pie pendiente de cotejo](diagramas/X86-n03-p020-visual-06.png)

Variables
Tipos de datos

Tipos at´omicos
Tipos estructurados
Tipos compuestos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 20; pie pendiente de cotejo](ilustraciones/X86-n03-p020-visual-03.png)

Ejemplo en memoria

![Recurso de la Nota, página PDF 20; pie pendiente de cotejo](ilustraciones/X86-n03-p020-visual-05.png)

Departamento de Arquitectura
Funciones 8086

### Página PDF 21 {#nota-x86-n03-p021}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p021-pagina.jpg)

![Recurso de la Nota, página PDF 21; pie pendiente de cotejo](diagramas/X86-n03-p021-visual-05.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Introducci´on

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 21; pie pendiente de cotejo](ilustraciones/X86-n03-p021-visual-03.png)

Como la mayor´ıa de las arquitecturas, Intel 8086 incluye un
mecanismo para implementar funciones y llamados.
Diﬁere de un ﬂujo condicional en cuanto a que se retorna luego de
un llamado.

Departamento de Arquitectura
Funciones 8086

### Página PDF 22 {#nota-x86-n03-p022}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p022-pagina.jpg)

![Recurso de la Nota, página PDF 22; pie pendiente de cotejo](diagramas/X86-n03-p022-visual-11.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Llamado Funciones

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 22; pie pendiente de cotejo](ilustraciones/X86-n03-p022-visual-03.png)

¿C´omo es la secuencia de pasos en este programa?

Ejemplo
int sumar(int a, int b){

return a+b;
}

int main(){

...
int dato = sumar(4,5);
...
}

Departamento de Arquitectura
Funciones 8086

### Página PDF 23 {#nota-x86-n03-p023}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p023-pagina.jpg)

![Recurso de la Nota, página PDF 23; pie pendiente de cotejo](diagramas/X86-n03-p023-visual-12.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Llamado Funciones

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 23; pie pendiente de cotejo](ilustraciones/X86-n03-p023-visual-03.png)

1 Pasar par´ametros 4 y 5

2 Saltar a la funci´on suma

3 Ejecutar la funci´on suma

4 Pasar resultado a devolver

5 Volver al punto de invocaci´on

6 Asignar a dato el resultado

7 . . .

Departamento de Arquitectura
Funciones 8086

### Página PDF 24 {#nota-x86-n03-p024}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p024-pagina.jpg)

![Recurso de la Nota, página PDF 24; pie pendiente de cotejo](diagramas/X86-n03-p024-visual-07.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Pasaje de par´ametros

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 24; pie pendiente de cotejo](ilustraciones/X86-n03-p024-visual-03.png)

Al llamar una funci´on, es posible pasar los par´ametros mediante
dos formas:

1 Por REGISTRO. Se cargan los par´ametros en registros antes
de hacer el llamado.

2 Por STACK. Se hace PUSH de los par´ametros antes de hacer
el llamado.

El retorno del resultado es an´alogo. Veremos esto m´as adelante.

Departamento de Arquitectura
Funciones 8086

### Página PDF 25 {#nota-x86-n03-p025}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p025-pagina.jpg)

![Recurso de la Nota, página PDF 25; pie pendiente de cotejo](diagramas/X86-n03-p025-visual-05.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Stack

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 25; pie pendiente de cotejo](ilustraciones/X86-n03-p025-visual-03.png)

El mecanismo para el llamado de funciones en Intel es
naturalmente el stack.
Es la herramienta que provee la arquitectura para guardar el
contexto del llamador (en particular, la posici´on actual).

Departamento de Arquitectura
Funciones 8086

### Página PDF 26 {#nota-x86-n03-p026}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p026-pagina.jpg)

![Recurso de la Nota, página PDF 26; pie pendiente de cotejo](diagramas/X86-n03-p026-visual-07.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Instrucciones

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 26; pie pendiente de cotejo](ilustraciones/X86-n03-p026-visual-03.png)

Las dos instrucciones para implementar llamados a funciones son:

1 CALL: Realiza el llamado.

2 RET: Devuelve el control al llamador.

Departamento de Arquitectura
Funciones 8086

### Página PDF 27 {#nota-x86-n03-p027}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p027-pagina.jpg)

![Recurso de la Nota, página PDF 27; pie pendiente de cotejo](diagramas/X86-n03-p027-visual-07.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
CALL

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 27; pie pendiente de cotejo](ilustraciones/X86-n03-p027-visual-03.png)

CALL permite invocar una rutina deﬁnida mediante la directiva
PROC.
Para esto, sencillamente realiza el PUSH de la posici´on actual en la
ejecuci´on y salta a la etiqueta.

1 PUSH IP

2 JMP funcion

Departamento de Arquitectura
Funciones 8086

### Página PDF 28 {#nota-x86-n03-p028}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p028-pagina.jpg)

![Recurso de la Nota, página PDF 28; pie pendiente de cotejo](diagramas/X86-n03-p028-visual-08.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
CALL FAR

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 28; pie pendiente de cotejo](ilustraciones/X86-n03-p028-visual-03.png)

Si para invocar la rutina se debe cambiar el valor de CS, el call
modiﬁca su comportamiento.
Hace PUSH adem´as del IP, del CS.

1 PUSH CS

2 PUSH IP

3 JMP funcion (nuevo CS e IP)

Departamento de Arquitectura
Funciones 8086

### Página PDF 29 {#nota-x86-n03-p029}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p029-pagina.jpg)

![Recurso de la Nota, página PDF 29; pie pendiente de cotejo](diagramas/X86-n03-p029-visual-06.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
RET

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 29; pie pendiente de cotejo](ilustraciones/X86-n03-p029-visual-03.png)

RET nos permite volver al punto anterior de ejecuci´on.
Para esto, toma del tope del stack la direcci´on de retorno y vuelve
hacia all´ı.

1 POP IP

Notar que el RET asume que lo que se encuentra en el tope del
stack, es la direcci´on de retorno. Si es otra cosa el sistema tendr´a
un comportamiento desconocido.
¿Qu´e pasa si hay que retornar de un CALL FAR?

Departamento de Arquitectura
Funciones 8086

### Página PDF 30 {#nota-x86-n03-p030}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p030-pagina.jpg)

![Recurso de la Nota, página PDF 30; pie pendiente de cotejo](diagramas/X86-n03-p030-visual-11.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Ejemplo Invocaci´on

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 30; pie pendiente de cotejo](ilustraciones/X86-n03-p030-visual-03.png)

Ejemplo
int sumar(int a, int b){

return a+b;
}

int main(){

...
int dato = sumar(4,5);
...
}

Departamento de Arquitectura
Funciones 8086

### Página PDF 31 {#nota-x86-n03-p031}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p031-pagina.jpg)

![Recurso de la Nota, página PDF 31; pie pendiente de cotejo](diagramas/X86-n03-p031-visual-11.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Compilar funcion

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 31; pie pendiente de cotejo](ilustraciones/X86-n03-p031-visual-03.png)

Deﬁnimos el protocolo de recibir los par´ametros en AX y BX
respectivamente, devolviendo el resultado en AX

Ejemplo
proc SUMAR:

add AX, BX
ret
endproc

proc main:

...
mov AX, 4
mov BX, 5
call SUMAR
; AX es 9

Departamento de Arquitectura
Funciones 8086

### Página PDF 32 {#nota-x86-n03-p032}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p032-pagina.jpg)

![Recurso de la Nota, página PDF 32; pie pendiente de cotejo](diagramas/X86-n03-p032-visual-05.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Contexto de Ejecuci´on

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 32; pie pendiente de cotejo](ilustraciones/X86-n03-p032-visual-03.png)

¿Qu´e es el contexto de ejecuci´on?
El contexto de ejecuci´on consiste en el valor de los registros del
CPU. Esto incluye los registros de datos as´ı como los registros de
estado.
Este concepto tambi´en existe en alto nivel y se relaciona con el
alcance de una variable.

Departamento de Arquitectura
Funciones 8086

### Página PDF 33 {#nota-x86-n03-p033}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p033-pagina.jpg)

![Recurso de la Nota, página PDF 33; pie pendiente de cotejo](diagramas/X86-n03-p033-visual-11.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Alto Nivel

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 33; pie pendiente de cotejo](ilustraciones/X86-n03-p033-visual-03.png)

Cuando llamamos una funci´on en c´odigo alto nivel, al retornar,
nuestras variables valen lo mismo antes y despu´es del llamado.

Ejemplo
int sumar(int a, int b){

// Nada de lo que se haga aqui
// modifica previoDato
return a+b;
}

int dato = sumar(4,5);
// previoDato == 8
return;
}

Departamento de Arquitectura
Funciones 8086

### Página PDF 34 {#nota-x86-n03-p034}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p034-pagina.jpg)

![Recurso de la Nota, página PDF 34; pie pendiente de cotejo](diagramas/X86-n03-p034-visual-05.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
¿Qu´e pasa en bajo nivel?

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 34; pie pendiente de cotejo](ilustraciones/X86-n03-p034-visual-03.png)

En Intel, al ejecutar una funci´on el valor de los registros (contexto)
no se preserva autom´aticamente como en alto nivel.

Departamento de Arquitectura
Funciones 8086

### Página PDF 35 {#nota-x86-n03-p035}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p035-pagina.jpg)

![Recurso de la Nota, página PDF 35; pie pendiente de cotejo](diagramas/X86-n03-p035-visual-11.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Bajo nivel

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 35; pie pendiente de cotejo](ilustraciones/X86-n03-p035-visual-03.png)

Cuando llamamos una funci´on en Intel, al retornar, los registros
pueden cambiar.

Ejemplo

proc SUMAR:

proc main:

xor CX, CX
add AX, BX
ret
endproc

mov CX, 30
mov AX, 4
mov BX, 5
call SUMAR
; AX es 9 y CX es 0!

Departamento de Arquitectura
Funciones 8086

### Página PDF 36 {#nota-x86-n03-p036}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p036-pagina.jpg)

![Recurso de la Nota, página PDF 36; pie pendiente de cotejo](diagramas/X86-n03-p036-visual-05.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Firmas de funciones en Intel y pasaje de par´ametros

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 36; pie pendiente de cotejo](ilustraciones/X86-n03-p036-visual-03.png)

Veremos esto en detalle m´as adelante, pero una funci´on debe
especiﬁcar como recibe par´ametros, cu´al es su comportamiento
respecto al contexto y d´onde devuelve su resultado.

Departamento de Arquitectura
Funciones 8086

### Página PDF 37 {#nota-x86-n03-p037}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p037-pagina.jpg)

![Recurso de la Nota, página PDF 37; pie pendiente de cotejo](diagramas/X86-n03-p037-visual-05.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Preservar el contexto

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 37; pie pendiente de cotejo](ilustraciones/X86-n03-p037-visual-03.png)

En Intel, el mecanismo para preservar el contexto es el stack.
Intel preserva el contexto m´ınimo de la funci´on ”padre”, esto es, el
punto de ejecuci´on previo a la llamada (a d´onde volver luego).
El programador debe preservar manualmente el contexto y
restaurarlo, pero es una tarea opcional.

Departamento de Arquitectura
Funciones 8086

### Página PDF 38 {#nota-x86-n03-p038}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p038-pagina.jpg)

![Recurso de la Nota, página PDF 38; pie pendiente de cotejo](diagramas/X86-n03-p038-visual-09.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
C´omo preservar el contexto?

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 38; pie pendiente de cotejo](ilustraciones/X86-n03-p038-visual-03.png)

En t´erminos generales, el procedimiento es:

1 Al comenzar la funci´on, almacenar en el stack el valor de
todos los registros que se utilizan.

2 Ejecutar el cuerpo de la funci´on

3 Restaurar desde el stack en orden inverso los registros.

4 Retornar (el tope del stack debe contener el valor del IP
anterior!)

Existen excepciones, por ejemplo si un registro se utiliza para
devolver el resultado (como AX en la suma).

Departamento de Arquitectura
Funciones 8086

### Página PDF 39 {#nota-x86-n03-p039}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p039-pagina.jpg)

![Recurso de la Nota, página PDF 39; pie pendiente de cotejo](diagramas/X86-n03-p039-visual-11.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
No preserva contexto

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 39; pie pendiente de cotejo](ilustraciones/X86-n03-p039-visual-03.png)

Ejemplo

proc SUMAR:

proc main:

xor CX, CX
add DX, DX
add AX, BX
ret
endproc

mov CX, 30
mov DX, 40
mov AX, 4
mov BX, 5
call SUMAR
; AX = 9, BX = 5,
; CX = 0, DX = 80

Departamento de Arquitectura
Funciones 8086

### Página PDF 40 {#nota-x86-n03-p040}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p040-pagina.jpg)

![Recurso de la Nota, página PDF 40; pie pendiente de cotejo](diagramas/X86-n03-p040-visual-11.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Preserva contexto

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 40; pie pendiente de cotejo](ilustraciones/X86-n03-p040-visual-03.png)

Ejemplo

proc SUMAR:

proc main:

push CX
push DX
xor CX, CX
xor DX, DX
add AX, BX
pop DX
pop CX
ret
endproc

mov CX, 30
mov DX, 40
mov AX, 4
mov BX, 5
call SUMAR
; AX = 9, BX = 5,
; CX = 30, DX = 40

Departamento de Arquitectura
Funciones 8086

### Página PDF 41 {#nota-x86-n03-p041}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p041-pagina.jpg)

![Recurso de la Nota, página PDF 41; pie pendiente de cotejo](diagramas/X86-n03-p041-visual-05.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Introducci´on

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 41; pie pendiente de cotejo](ilustraciones/X86-n03-p041-visual-03.png)

Como ya se mencion´o, el pasaje de par´ametros y resultados puede
hacerse tanto por stack como por registros.
Las funciones pueden utilizar simult´aneamente ambos mecanismos.

Departamento de Arquitectura
Funciones 8086

### Página PDF 42 {#nota-x86-n03-p042}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p042-pagina.jpg)

![Recurso de la Nota, página PDF 42; pie pendiente de cotejo](diagramas/X86-n03-p042-visual-11.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Pasaje por registros

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 42; pie pendiente de cotejo](ilustraciones/X86-n03-p042-visual-03.png)

Al deﬁnir una funci´on, podemos especiﬁcar los registros utilizados
para el intercambio de informaci´on.
Para el caso de sumar del ´ultimo ejemplo anterior:

Ejemplo
SUMAR es una funci´on que preserva el contexto, recibe en AX y
BX los operandos a sumar y retorna en AX el valor de la suma.

Departamento de Arquitectura
Funciones 8086

### Página PDF 43 {#nota-x86-n03-p043}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p043-pagina.jpg)

![Recurso de la Nota, página PDF 43; pie pendiente de cotejo](diagramas/X86-n03-p043-visual-07.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Inconvenientes

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 43; pie pendiente de cotejo](ilustraciones/X86-n03-p043-visual-03.png)

El pasaje de par´ametros y resultados por registros tiene varios
inconvenientes:

1 Pocos Registros La cantidad de par´ametros a pasar es muy
limitada.

2 Liberar registros para resultadoPara retornar resultados, el
llamador debe liberar registros.

Departamento de Arquitectura
Funciones 8086

### Página PDF 44 {#nota-x86-n03-p044}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p044-pagina.jpg)

![Recurso de la Nota, página PDF 44; pie pendiente de cotejo](diagramas/X86-n03-p044-visual-08.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Pasaje por stack

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 44; pie pendiente de cotejo](ilustraciones/X86-n03-p044-visual-03.png)

El mecanismo m´as ﬂexible para el pasaje de par´ametros y retorno
de resultados es el stack.
El esquema b´asico para el llamado de una funci´on que recibe y
devuelve los par´ametros por stack es:

1 PUSH de par´ametros Antes de invocar la funci´on, se realiza
el push de los par´ametros.

2 Invocaci´on La rutina invocada puede o no preservar el
contexto.

3 Retrono y POP de resultados Al retornar al llamador, en el
tope del stack se encuentran los resultados.

Departamento de Arquitectura
Funciones 8086

### Página PDF 45 {#nota-x86-n03-p045}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p045-pagina.jpg)

![Recurso de la Nota, página PDF 45; pie pendiente de cotejo](diagramas/X86-n03-p045-visual-11.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Especiﬁcaci´on pasaje por stack

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 45; pie pendiente de cotejo](ilustraciones/X86-n03-p045-visual-03.png)

Al especiﬁcar la ﬁrma de la funci´on, en el caso de utilizar el stack
para el pasaje de par´ametros se debe especiﬁcar la cantidad y el
orden de los mismos. Aplica lo mismo para el resultado.
Notar que la cantidad de par´ametros y resultados son
independientes.

Ejemplo
DIV-ENTERA es una funci´on que preserva el contexto, recibe en el
stack DIVIDENDO y DIVISOR con el ´ultimo en el tope. Devuelve
RESTO y COCIENTE con el ´ultimo en el tope.

Departamento de Arquitectura
Funciones 8086

### Página PDF 46 {#nota-x86-n03-p046}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p046-pagina.jpg)

![Recurso de la Nota, página PDF 46; pie pendiente de cotejo](diagramas/X86-n03-p046-visual-11.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Especiﬁcaci´on pasaje por stack

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 46; pie pendiente de cotejo](ilustraciones/X86-n03-p046-visual-03.png)

Otra manera de expresar lo mismo es abusar un poco la
notaci´on. . .

Ejemplo

push DIVIDENDO ; push op1
push DIVISOR ; push op2
call DIV_ENTERA
pop COCIENTE ; pop res1
pop RESTO ; pop res2

Departamento de Arquitectura
Funciones 8086

### Página PDF 47 {#nota-x86-n03-p047}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p047-pagina.jpg)

![Recurso de la Nota, página PDF 47; pie pendiente de cotejo](diagramas/X86-n03-p047-visual-11.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Accediendo a los par´ametros

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 47; pie pendiente de cotejo](ilustraciones/X86-n03-p047-visual-03.png)

Al pasar los par´ametros por stack, surge la inc´ognita de c´omo los
podemos acceder. Notar que la direcci´on de retorno es lo que la
rutina tiene en el tope del stack.

Ejemplo

...
mov CX, 1705
push CX
mov CX, 6
push CX

call DIV_ENTERA
pop AX ; AX = 284
pop BX ; BX = 1
...

Departamento de Arquitectura
Funciones 8086

### Página PDF 48 {#nota-x86-n03-p048}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p048-pagina.jpg)

![Recurso de la Nota, página PDF 48; pie pendiente de cotejo](diagramas/X86-n03-p048-visual-06.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Accediendo a los par´ametros

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 48; pie pendiente de cotejo](ilustraciones/X86-n03-p048-visual-03.png)

![Recurso de la Nota, página PDF 48; pie pendiente de cotejo](ilustraciones/X86-n03-p048-visual-05.png)

Departamento de Arquitectura
Funciones 8086

### Página PDF 49 {#nota-x86-n03-p049}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p049-pagina.jpg)

![Recurso de la Nota, página PDF 49; pie pendiente de cotejo](diagramas/X86-n03-p049-visual-06.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Accediendo a los par´ametros

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 49; pie pendiente de cotejo](ilustraciones/X86-n03-p049-visual-03.png)

![Recurso de la Nota, página PDF 49; pie pendiente de cotejo](ilustraciones/X86-n03-p049-visual-05.png)

Departamento de Arquitectura
Funciones 8086

### Página PDF 50 {#nota-x86-n03-p050}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p050-pagina.jpg)

![Recurso de la Nota, página PDF 50; pie pendiente de cotejo](diagramas/X86-n03-p050-visual-05.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Accediendo a los par´ametros

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 50; pie pendiente de cotejo](ilustraciones/X86-n03-p050-visual-03.png)

DIV-ENTERA ejecuta su contenido y . . .

Departamento de Arquitectura
Funciones 8086

### Página PDF 51 {#nota-x86-n03-p051}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p051-pagina.jpg)

![Recurso de la Nota, página PDF 51; pie pendiente de cotejo](diagramas/X86-n03-p051-visual-06.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Accediendo a los par´ametros

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 51; pie pendiente de cotejo](ilustraciones/X86-n03-p051-visual-03.png)

![Recurso de la Nota, página PDF 51; pie pendiente de cotejo](ilustraciones/X86-n03-p051-visual-05.png)

Departamento de Arquitectura
Funciones 8086

### Página PDF 52 {#nota-x86-n03-p052}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p052-pagina.jpg)

![Recurso de la Nota, página PDF 52; pie pendiente de cotejo](diagramas/X86-n03-p052-visual-05.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Accediendo a los par´ametros con BP

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 52; pie pendiente de cotejo](ilustraciones/X86-n03-p052-visual-03.png)

Para poder manipular el stack y sus par´ametros, utilizaremos BP.
Cargaremos BP con un valor conocido (SP) que nos permita
acceder a otras posiciones del stack.

Departamento de Arquitectura
Funciones 8086

### Página PDF 53 {#nota-x86-n03-p053}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p053-pagina.jpg)

![Recurso de la Nota, página PDF 53; pie pendiente de cotejo](diagramas/X86-n03-p053-visual-11.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Accediendo a los par´ametros con BP

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 53; pie pendiente de cotejo](ilustraciones/X86-n03-p053-visual-03.png)

Ejemplo

PROC DIV-ENTERA

; SS:[BP+4] -> Divisor
; SS:[BP+6] -> Dividendo
...

push BP ;respaldo BP
mov BP, SP ; BP=SP
; SS:[BP] -> BP anterior
; SS:[BP+2] -> IP_retorno

Departamento de Arquitectura
Funciones 8086

### Página PDF 54 {#nota-x86-n03-p054}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p054-pagina.jpg)

![Recurso de la Nota, página PDF 54; pie pendiente de cotejo](diagramas/X86-n03-p054-visual-06.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Accediendo a los par´ametros con BP

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 54; pie pendiente de cotejo](ilustraciones/X86-n03-p054-visual-03.png)

![Recurso de la Nota, página PDF 54; pie pendiente de cotejo](ilustraciones/X86-n03-p054-visual-05.png)

Departamento de Arquitectura
Funciones 8086

### Página PDF 55 {#nota-x86-n03-p055}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p055-pagina.jpg)

![Recurso de la Nota, página PDF 55; pie pendiente de cotejo](diagramas/X86-n03-p055-visual-11.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Accediendo a los par´ametros con BP

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 55; pie pendiente de cotejo](ilustraciones/X86-n03-p055-visual-03.png)

Ejemplo

PROC DIV-ENTERA

; DX =0x1, AX=0x11C
mov [BP+6], DX
mov [BP+4], AX
pop CX
pop DX
pop AX
pop BP
ret
ENDPROC

push BP ;respaldo BP
mov BP, SP ; BP=SP
push AX
push DX
push CX
mov DX, 0
mov AX, [BP+6]
mov CX, [BP+4]
div CX ; ver cartilla

Departamento de Arquitectura
Funciones 8086

### Página PDF 56 {#nota-x86-n03-p056}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p056-pagina.jpg)

![Recurso de la Nota, página PDF 56; pie pendiente de cotejo](diagramas/X86-n03-p056-visual-06.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Accediendo a los par´ametros con BP

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 56; pie pendiente de cotejo](ilustraciones/X86-n03-p056-visual-03.png)

![Recurso de la Nota, página PDF 56; pie pendiente de cotejo](ilustraciones/X86-n03-p056-visual-05.png)

Departamento de Arquitectura
Funciones 8086

### Página PDF 57 {#nota-x86-n03-p057}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p057-pagina.jpg)

![Recurso de la Nota, página PDF 57; pie pendiente de cotejo](diagramas/X86-n03-p057-visual-06.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Accediendo a los par´ametros con BP

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 57; pie pendiente de cotejo](ilustraciones/X86-n03-p057-visual-03.png)

![Recurso de la Nota, página PDF 57; pie pendiente de cotejo](ilustraciones/X86-n03-p057-visual-05.png)

Departamento de Arquitectura
Funciones 8086

### Página PDF 58 {#nota-x86-n03-p058}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p058-pagina.jpg)

![Recurso de la Nota, página PDF 58; pie pendiente de cotejo](diagramas/X86-n03-p058-visual-06.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Accediendo a los par´ametros con BP

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 58; pie pendiente de cotejo](ilustraciones/X86-n03-p058-visual-03.png)

![Recurso de la Nota, página PDF 58; pie pendiente de cotejo](ilustraciones/X86-n03-p058-visual-05.png)

Departamento de Arquitectura
Funciones 8086

### Página PDF 59 {#nota-x86-n03-p059}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p059-pagina.jpg)

![Recurso de la Nota, página PDF 59; pie pendiente de cotejo](diagramas/X86-n03-p059-visual-05.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Ajuste de stack

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 59; pie pendiente de cotejo](ilustraciones/X86-n03-p059-visual-03.png)

Cuando la cantidad de par´ametros y de resultados son diferentes,
es necesario manipular el stack para ajustarlo, de forma tal que al
ejecutar RET se encuentre la direcci´on de retorno en el tope del
stack y debajo est´en los resultados.

Departamento de Arquitectura
Funciones 8086

### Página PDF 60 {#nota-x86-n03-p060}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p060-pagina.jpg)

![Recurso de la Nota, página PDF 60; pie pendiente de cotejo](diagramas/X86-n03-p060-visual-11.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Ejemplo ajuste stack

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 60; pie pendiente de cotejo](ilustraciones/X86-n03-p060-visual-03.png)

Veamos un ejemplo con m´as par´ametros que resultados.

Ejemplo

push MINUENDO ; push op1
push SUSTRAENDO ; push op2
call RESTA ; preserva contexto
pop DIFERENCIA ; pop res1 (op1-op2)

Departamento de Arquitectura
Funciones 8086

### Página PDF 61 {#nota-x86-n03-p061}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p061-pagina.jpg)

![Recurso de la Nota, página PDF 61; pie pendiente de cotejo](diagramas/X86-n03-p061-visual-11.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Ejemplo ajuste stack

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 61; pie pendiente de cotejo](ilustraciones/X86-n03-p061-visual-03.png)

Ejemplo

PROC RESTA

mov [BP+4], CX; [BP+4] = dir
pop CX
pop BP
add SP, 2
ret
ENDPROC

push BP ;respaldo BP
mov BP, SP ; BP=SP
push CX
mov CX, [BP+6]
sub CX, [BP+4]
mov [BP+6], CX
mov CX, [BP+2]; CX = dir ret

Departamento de Arquitectura
Funciones 8086

### Página PDF 62 {#nota-x86-n03-p062}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p062-pagina.jpg)

![Recurso de la Nota, página PDF 62; pie pendiente de cotejo](diagramas/X86-n03-p062-visual-06.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Ejemplo ajuste stack

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 62; pie pendiente de cotejo](ilustraciones/X86-n03-p062-visual-03.png)

![Recurso de la Nota, página PDF 62; pie pendiente de cotejo](ilustraciones/X86-n03-p062-visual-05.png)

Departamento de Arquitectura
Funciones 8086

### Página PDF 63 {#nota-x86-n03-p063}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p063-pagina.jpg)

![Recurso de la Nota, página PDF 63; pie pendiente de cotejo](diagramas/X86-n03-p063-visual-06.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Ejemplo ajuste stack

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 63; pie pendiente de cotejo](ilustraciones/X86-n03-p063-visual-03.png)

![Recurso de la Nota, página PDF 63; pie pendiente de cotejo](ilustraciones/X86-n03-p063-visual-05.png)

Departamento de Arquitectura
Funciones 8086

### Página PDF 64 {#nota-x86-n03-p064}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p064-pagina.jpg)

![Recurso de la Nota, página PDF 64; pie pendiente de cotejo](diagramas/X86-n03-p064-visual-06.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Ejemplo ajuste stack

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 64; pie pendiente de cotejo](ilustraciones/X86-n03-p064-visual-03.png)

![Recurso de la Nota, página PDF 64; pie pendiente de cotejo](ilustraciones/X86-n03-p064-visual-05.png)

Departamento de Arquitectura
Funciones 8086

### Página PDF 65 {#nota-x86-n03-p065}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p065-pagina.jpg)

![Recurso de la Nota, página PDF 65; pie pendiente de cotejo](diagramas/X86-n03-p065-visual-06.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Ejemplo ajuste stack

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 65; pie pendiente de cotejo](ilustraciones/X86-n03-p065-visual-03.png)

![Recurso de la Nota, página PDF 65; pie pendiente de cotejo](ilustraciones/X86-n03-p065-visual-05.png)

Departamento de Arquitectura
Funciones 8086

### Página PDF 66 {#nota-x86-n03-p066}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p066-pagina.jpg)

![Recurso de la Nota, página PDF 66; pie pendiente de cotejo](diagramas/X86-n03-p066-visual-05.png)

Instrucciones y directivas
Invocaci´on
Contexto de Ejecuci´on
Pasaje de Par´ametros
Ejemplo ajuste stack

Variables
Tipos de datos

Funciones
Recursi´on

![Recurso de la Nota, página PDF 66; pie pendiente de cotejo](ilustraciones/X86-n03-p066-visual-03.png)

En caso de que se tengan m´as resultados que par´ametros se deben
reservar posiciones de stack al inicio de la rutina
Ver examen Febrero 2016

Departamento de Arquitectura
Funciones 8086

### Página PDF 67 {#nota-x86-n03-p067}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p067-pagina.jpg)

![Recurso de la Nota, página PDF 67; pie pendiente de cotejo](diagramas/X86-n03-p067-visual-05.png)

Variables
Tipos de datos

Funciones
Recursi´on
Introducci´on

![Recurso de la Nota, página PDF 67; pie pendiente de cotejo](ilustraciones/X86-n03-p067-visual-03.png)

Un tipo especial de rutinas, son las rutinas recursivas. Nos
interesar´a sobre las mismas su comportamiento y su consumo de
stack.
En particular nos interesa conocer su consumo m´aximo posible de
stack.

Departamento de Arquitectura
Funciones 8086

### Página PDF 68 {#nota-x86-n03-p068}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p068-pagina.jpg)

![Recurso de la Nota, página PDF 68; pie pendiente de cotejo](diagramas/X86-n03-p068-visual-11.png)

Variables
Tipos de datos

Funciones
Recursi´on
Ejemplo recursi´on

![Recurso de la Nota, página PDF 68; pie pendiente de cotejo](ilustraciones/X86-n03-p068-visual-03.png)

Para estudiar las rutinas recursivas, utilizaremos la funci´on factorial
como caso de estudio.

Ejemplo
short factorial(short n){

if (n == 0){

return 1;
}
else {

return n * factorial (n-1);
}
}

Departamento de Arquitectura
Funciones 8086

### Página PDF 69 {#nota-x86-n03-p069}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p069-pagina.jpg)

![Recurso de la Nota, página PDF 69; pie pendiente de cotejo](diagramas/X86-n03-p069-visual-11.png)

Variables
Tipos de datos

Funciones
Recursi´on
Factorial - Ejemplo 1

![Recurso de la Nota, página PDF 69; pie pendiente de cotejo](ilustraciones/X86-n03-p069-visual-03.png)

Veamos una compilaci´on posible para la funci´on factorial:

Ejemplo
FACT es una funci´on que recibe en AX un n´umero positivo mayor
o igual a 0 y devuelve en BX su factorial. No preserva registros.

Departamento de Arquitectura
Funciones 8086

### Página PDF 70 {#nota-x86-n03-p070}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p070-pagina.jpg)

![Recurso de la Nota, página PDF 70; pie pendiente de cotejo](diagramas/X86-n03-p070-visual-06.png)

Variables
Tipos de datos

Funciones
Recursi´on
Factorial - Ejemplo 1
Assembler

![Recurso de la Nota, página PDF 70; pie pendiente de cotejo](ilustraciones/X86-n03-p070-visual-03.png)

![Recurso de la Nota, página PDF 70; pie pendiente de cotejo](ilustraciones/X86-n03-p070-visual-05.png)

Departamento de Arquitectura
Funciones 8086

### Página PDF 71 {#nota-x86-n03-p071}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p071-pagina.jpg)

![Recurso de la Nota, página PDF 71; pie pendiente de cotejo](diagramas/X86-n03-p071-visual-11.png)

Variables
Tipos de datos

Funciones
Recursi´on
Factorial - Ejemplo 1
Consumo

![Recurso de la Nota, página PDF 71; pie pendiente de cotejo](ilustraciones/X86-n03-p071-visual-03.png)

Planteo de la recurrencia

![Recurso de la Nota, página PDF 71; pie pendiente de cotejo](ilustraciones/X86-n03-p071-visual-10.png)

consumo(0) = 2
consumo(n) = 2+consumo(n−1)
Resolviendo la recurrencia

consumo(n) = 2 ∗(n + 1)

Departamento de Arquitectura
Funciones 8086

### Página PDF 72 {#nota-x86-n03-p072}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p072-pagina.jpg)

![Recurso de la Nota, página PDF 72; pie pendiente de cotejo](diagramas/X86-n03-p072-visual-05.png)

Variables
Tipos de datos

Funciones
Recursi´on
Factorial - Ejemplo 2

![Recurso de la Nota, página PDF 72; pie pendiente de cotejo](ilustraciones/X86-n03-p072-visual-03.png)

Veamos otra compilaci´on posible para la funci´on factorial que
utiliza el stack durante la ejecuci´on.

Departamento de Arquitectura
Funciones 8086

### Página PDF 73 {#nota-x86-n03-p073}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p073-pagina.jpg)

![Recurso de la Nota, página PDF 73; pie pendiente de cotejo](diagramas/X86-n03-p073-visual-06.png)

Variables
Tipos de datos

Funciones
Recursi´on
Factorial - Ejemplo 2
Assembler

![Recurso de la Nota, página PDF 73; pie pendiente de cotejo](ilustraciones/X86-n03-p073-visual-03.png)

![Recurso de la Nota, página PDF 73; pie pendiente de cotejo](ilustraciones/X86-n03-p073-visual-05.png)

Departamento de Arquitectura
Funciones 8086

### Página PDF 74 {#nota-x86-n03-p074}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p074-pagina.jpg)

![Recurso de la Nota, página PDF 74; pie pendiente de cotejo](diagramas/X86-n03-p074-visual-11.png)

Variables
Tipos de datos

Funciones
Recursi´on
Factorial - Ejemplo 2
Consumo

![Recurso de la Nota, página PDF 74; pie pendiente de cotejo](ilustraciones/X86-n03-p074-visual-03.png)

Planteo de la recurrencia

![Recurso de la Nota, página PDF 74; pie pendiente de cotejo](ilustraciones/X86-n03-p074-visual-10.png)

consumo(0) = 2
consumo(n) = 4+consumo(n−1)
Resolviendo la recurrencia

consumo(n) = 4 ∗n + 2

Departamento de Arquitectura
Funciones 8086

### Página PDF 75 {#nota-x86-n03-p075}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p075-pagina.jpg)

![Recurso de la Nota, página PDF 75; pie pendiente de cotejo](diagramas/X86-n03-p075-visual-05.png)

Variables
Tipos de datos

Funciones
Recursi´on
Factorial - Ejemplo 3

![Recurso de la Nota, página PDF 75; pie pendiente de cotejo](ilustraciones/X86-n03-p075-visual-03.png)

Veamos otra compilaci´on posible para la funci´on factorial que
utiliza el stack para el pasaje de par´ametros.

Departamento de Arquitectura
Funciones 8086

### Página PDF 76 {#nota-x86-n03-p076}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p076-pagina.jpg)

![Recurso de la Nota, página PDF 76; pie pendiente de cotejo](diagramas/X86-n03-p076-visual-06.png)

Variables
Tipos de datos

Funciones
Recursi´on
Factorial - Ejemplo 3
Assembler

![Recurso de la Nota, página PDF 76; pie pendiente de cotejo](ilustraciones/X86-n03-p076-visual-03.png)

![Recurso de la Nota, página PDF 76; pie pendiente de cotejo](ilustraciones/X86-n03-p076-visual-05.png)

Departamento de Arquitectura
Funciones 8086

### Página PDF 77 {#nota-x86-n03-p077}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p077-pagina.jpg)

![Recurso de la Nota, página PDF 77; pie pendiente de cotejo](diagramas/X86-n03-p077-visual-11.png)

Variables
Tipos de datos

Funciones
Recursi´on
Factorial - Ejemplo 3
Consumo

![Recurso de la Nota, página PDF 77; pie pendiente de cotejo](ilustraciones/X86-n03-p077-visual-03.png)

Planteo de la recurrencia

![Recurso de la Nota, página PDF 77; pie pendiente de cotejo](ilustraciones/X86-n03-p077-visual-10.png)

consumo(0) = 4
consumo(n) = 4+consumo(n−1)
Resolviendo la recurrencia

consumo(n) = 4 ∗n + 4

Departamento de Arquitectura
Funciones 8086

### Página PDF 78 {#nota-x86-n03-p078}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p078-pagina.jpg)

![Recurso de la Nota, página PDF 78; pie pendiente de cotejo](diagramas/X86-n03-p078-visual-05.png)

Variables
Tipos de datos

Funciones
Recursi´on
Factorial - Ejemplo 4

![Recurso de la Nota, página PDF 78; pie pendiente de cotejo](ilustraciones/X86-n03-p078-visual-03.png)

Veamos otra compilaci´on posible para la funci´on factorial que
utiliza el stack para el pasaje de par´ametros y preserva el contexto.

Departamento de Arquitectura
Funciones 8086

### Página PDF 79 {#nota-x86-n03-p079}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p079-pagina.jpg)

![Recurso de la Nota, página PDF 79; pie pendiente de cotejo](diagramas/X86-n03-p079-visual-06.png)

Variables
Tipos de datos

Funciones
Recursi´on
Factorial - Ejemplo 4
Assembler

![Recurso de la Nota, página PDF 79; pie pendiente de cotejo](ilustraciones/X86-n03-p079-visual-03.png)

![Recurso de la Nota, página PDF 79; pie pendiente de cotejo](ilustraciones/X86-n03-p079-visual-05.png)

Departamento de Arquitectura
Funciones 8086

### Página PDF 80 {#nota-x86-n03-p080}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p080-pagina.jpg)

![Recurso de la Nota, página PDF 80; pie pendiente de cotejo](diagramas/X86-n03-p080-visual-11.png)

Variables
Tipos de datos

Funciones
Recursi´on
Factorial - Ejemplo 4
Consumo

![Recurso de la Nota, página PDF 80; pie pendiente de cotejo](ilustraciones/X86-n03-p080-visual-03.png)

Planteo de la recurrencia

![Recurso de la Nota, página PDF 80; pie pendiente de cotejo](ilustraciones/X86-n03-p080-visual-10.png)

consumo(0) = 10
consumo(n) =
10 + consumo(n −1)
Resolviendo la recurrencia

consumo(n) = 10 ∗(n + 1)

Departamento de Arquitectura
Funciones 8086

### Página PDF 81 {#nota-x86-n03-p081}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p081-pagina.jpg)

![Recurso de la Nota, página PDF 81; pie pendiente de cotejo](diagramas/X86-n03-p081-visual-09.png)

Variables
Tipos de datos

Funciones
Recursi´on
Repaso

![Recurso de la Nota, página PDF 81; pie pendiente de cotejo](ilustraciones/X86-n03-p081-visual-03.png)

1 Tipos de datos. B´asicos, estructurados.

2 Funciones. Contexto.

3 Pasaje de par´ametros. Ajuste de stack.

4 Recursi´on.

Departamento de Arquitectura
Funciones 8086

### Página PDF 82 {#nota-x86-n03-p082}

[Referencia visual de la página original](verificaciones/paginas/X86-n03-p082-pagina.jpg)

![Recurso de la Nota, página PDF 82; pie pendiente de cotejo](diagramas/X86-n03-p082-visual-03.png)

Variables
Tipos de datos

Funciones
Recursi´on

¿Preguntas?

Departamento de Arquitectura
Funciones 8086

## Fuente 4: Notas_8086_Parte3_Interrupciones_y_DMA_2017

Origen: Material_Curso/Temario/11_Arquitectura_Intel_x86/Notas_8086_Parte3_Interrupciones_y_DMA_2017.pdf (blob 5afa3d01d1d26dc8f22773b3e56fb7baaf27eef8).

### Página PDF 1 — Interrupciones en 8086 {#nota-x86-n04-p001}

![Diapositiva original: Interrupciones en 8086](verificaciones/paginas/X86-n04-p001-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p001-visual-08.png)

Conociendo m´as del 8086

Interrupciones en 8086

Ejercicio
Acceso directo a memoria

Interrupciones en 8086

Departamento de Arquitectura1

1Instituto de Computaci´on
Facultad de Ingenier´ıa
Universidad de la Rep´ublica

Arquitectura de Computadoras, 2017

Departamento de Arquitectura
Ejercicios de interrupciones

### Página PDF 2 — Contextualización {#nota-x86-n04-p002}

![Diapositiva original: Contextualización](verificaciones/paginas/X86-n04-p002-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p002-visual-10.png)

Conociendo m´as del 8086

Interrupciones en 8086

Ejercicio
Acceso directo a memoria
Contextualizaci´on

[Recorte automático conservado](ilustraciones/X86-n04-p002-visual-03.png)

Motivaci´on de las interrupciones.

Pedido, detecci´on y atenci´on.

Controlador de interrupciones.

Aspectos generales de 8086.

E/S e interrupciones.

Departamento de Arquitectura
Ejercicios de interrupciones

### Página PDF 3 — Contenido {#nota-x86-n04-p003}

![Diapositiva original: Contenido](verificaciones/paginas/X86-n04-p003-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p003-visual-11.png)

Conociendo m´as del 8086

Interrupciones en 8086

Ejercicio
Acceso directo a memoria
Contenido

[Recorte automático conservado](ilustraciones/X86-n04-p003-visual-03.png)

1
Conociendo m´as del 8086

2
Interrupciones en 8086

Detalles del procesador
Aspectos de programaci´on

3
Ejercicio

4
Acceso directo a memoria

Departamento de Arquitectura
Ejercicios de interrupciones

### Página PDF 4 — Construyendo un sistema basado en el 8086/8 {#nota-x86-n04-p004}

![Diapositiva original: Construyendo un sistema basado en el 8086/8](verificaciones/paginas/X86-n04-p004-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p004-visual-09.png)

Conociendo m´as del 8086

Interrupciones en 8086

Ejercicio
Acceso directo a memoria
Construyendo un sistema basado en el 8086/8

[Recorte automático conservado](ilustraciones/X86-n04-p004-visual-03.png)

Los microprocesadores 8086/8 necesitan circuitos extra para
construir un sistema.

Los buses de datos y direcciones se multiplexan en los mismos
pines del procesador. Se necesita l´ogica extra para
demultiplexar direcciones y datos, y poder acceder a RAMs y
ROMs.

Modos de funcionamiento (M´aximo y M´ınimo).

El Modo M´aximo el 8086/8 necesita al menos los siguientes
circuitos extra: 8288 Bus Controller, 8284A Clock Generator,
74HC373s y 74HC245s.

Departamento de Arquitectura
Ejercicios de interrupciones

### Página PDF 5 — Circuitos en modo máximo {#nota-x86-n04-p005}

![Diapositiva original: Circuitos en modo máximo](verificaciones/paginas/X86-n04-p005-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p005-visual-06.png)

Conociendo m´as del 8086

Interrupciones en 8086

Ejercicio
Acceso directo a memoria
Circuitos en modo m´aximo

[Recorte automático conservado](ilustraciones/X86-n04-p005-visual-03.png)

[Recorte automático conservado](ilustraciones/X86-n04-p005-visual-05.png)

Departamento de Arquitectura
Ejercicios de interrupciones

### Página PDF 6 — Evolución: 80186/80188 {#nota-x86-n04-p006}

![Diapositiva original: Evolución: 80186/80188](verificaciones/paginas/X86-n04-p006-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p006-visual-14.png)

Conociendo m´as del 8086

Interrupciones en 8086

Ejercicio
Acceso directo a memoria
Evoluci´on: 80186/80188

[Recorte automático conservado](ilustraciones/X86-n04-p006-visual-03.png)

Set de Instrucciones aumentado
Componentes del sistema “on-chip” (SOC)

Clock generator
Controlador DMA
Controlador interrupciones
Timer
etc. . .

No utilizado en PCs

Popular en sistemas embebidos

Departamento de Arquitectura
Ejercicios de interrupciones

### Página PDF 7 — Señal RESET {#nota-x86-n04-p007}

![Diapositiva original: Señal RESET](verificaciones/paginas/X86-n04-p007-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p007-visual-12.png)

Conociendo m´as del 8086

Interrupciones en 8086

Ejercicio
Acceso directo a memoria
Se˜nal RESET

[Recorte automático conservado](ilustraciones/X86-n04-p007-visual-03.png)

RESET es activa en nivel bajo.
Pone al 8086/8 en un estado deﬁnido

Limpia los registros de ﬂags, segmento, etc.
Pone la direcci´on de programa efectiva en 0xFFFF0 (CS =
0xF000 e IP = 0xFFF0)

Programas en el 8086/8 siempre arrancan en FFFF0H despu´es
de un Reset

En esta direcci´on deben instalarse las rutinas de inicializaci´on
del sistema: en el PC, la ROM BIOS

Esta caracter´ıstica se mantiene en las ´ultimas generaciones de
procesadores

Departamento de Arquitectura
Ejercicios de interrupciones

### Página PDF 8 — Direccionamiento de memoria y E/S {#nota-x86-n04-p008}

![Diapositiva original: Direccionamiento de memoria y E/S](verificaciones/paginas/X86-n04-p008-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p008-visual-11.png)

Conociendo m´as del 8086

Interrupciones en 8086

Ejercicio
Acceso directo a memoria
Direccionamiento de memoria y E/S

[Recorte automático conservado](ilustraciones/X86-n04-p008-visual-03.png)

Los procesadores Intel tienen el espacio de direccionamiento
de E/S separado de la memoria principal.

Uso de las se˜nales IOR# y IOW#
Se corresponden con instrucciones separadas para acceder la
E/S y la memoria

MOV AL, [BX] ; acceso a memoria
IN AL, 2Ch ; acceso a E/S

Algunos procesadores tienen un espacio de direcciones
uniﬁcado. Los dispositivos de E/S son decodiﬁcados en el
mapa de memoria principal (“E/S mapeada en memoria”)

Departamento de Arquitectura
Ejercicios de interrupciones

### Página PDF 9 — Direccionamiento de memoria y E/S: comparación {#nota-x86-n04-p009}

![Diapositiva original: Direccionamiento de memoria y E/S: comparación](verificaciones/paginas/X86-n04-p009-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p009-visual-14.png)

Conociendo m´as del 8086

Interrupciones en 8086

Ejercicio
Acceso directo a memoria
Direccionamiento de memoria y E/S
Comparaci´on

[Recorte automático conservado](ilustraciones/X86-n04-p009-visual-03.png)

Ventajas de la E/S mapeada en memoria

Dispositivos de E/S accedidos por instrucciones normales - no
se necesitan instrucciones separadas
Se reduce el tama˜no del set de instrucciones
No se necesitan pines especiales (IOR# y IOW#)
Ventajas de espacios de direccionamiento separados

Todo el mapa de direcciones disponible para memoria
La E/S puede usar instrucciones m´as peque˜nas y r´apidas
F´acil distinguir accesos de E/S en lenguaje ensamblador
Menos hardware para decodiﬁcar E/S.

Departamento de Arquitectura
Ejercicios de interrupciones

### Página PDF 10 — Tipos de interrupciones {#nota-x86-n04-p010}

![Diapositiva original: Tipos de interrupciones](verificaciones/paginas/X86-n04-p010-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p010-visual-11.png)

Conociendo m´as del 8086

Detalles del procesador
Aspectos de programaci´on

Interrupciones en 8086

Ejercicio
Acceso directo a memoria

[Recorte automático conservado](ilustraciones/X86-n04-p010-visual-03.png)

Tipos de interrupciones

Tipos

Hardware: dispositivos de entrada salida
Internas: divisi´on entre cero (instrucci´on DIV)
Software: llamadas al sistema (instrucci´on INT)
No enmascarables.

Cada interrupci´on lleva asociado un n´umero que identiﬁca al
servicio que se debe invocar.

Departamento de Arquitectura
Ejercicios de interrupciones

### Página PDF 11 — Vector de interrupciones {#nota-x86-n04-p011}

![Diapositiva original: Vector de interrupciones](verificaciones/paginas/X86-n04-p011-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p011-visual-11.png)

Conociendo m´as del 8086

Detalles del procesador
Aspectos de programaci´on

Interrupciones en 8086

Ejercicio
Acceso directo a memoria

[Recorte automático conservado](ilustraciones/X86-n04-p011-visual-03.png)

Vector de interrupciones

Las localizaciones de memoria 00000H a 003FFH est´an
reservadas para el vector de interrupciones.

Existen 256 tipos posibles de interrupciones

Cada Handler o Rutina de Servicio de Interrupci´on
est´a direccionada por un puntero de 4 bytes: 16 bits de
segmento y 16 bits de oﬀset
Las rutinas y los punteros deben instalarse antes de habilitar
las interrupciones

Servicios de la BIOS
Servicios del Sistema Operativo

Departamento de Arquitectura
Ejercicios de interrupciones

### Página PDF 12 — Vector de interrupciones: esquema {#nota-x86-n04-p012}

![Diapositiva original: Vector de interrupciones: esquema](verificaciones/paginas/X86-n04-p012-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p012-visual-06.png)

Conociendo m´as del 8086

Detalles del procesador
Aspectos de programaci´on

Interrupciones en 8086

Ejercicio
Acceso directo a memoria

[Recorte automático conservado](ilustraciones/X86-n04-p012-visual-03.png)

Vector de interrupciones

[Recorte automático conservado](ilustraciones/X86-n04-p012-visual-05.png)

Departamento de Arquitectura
Ejercicios de interrupciones

**Lectura del gráfico:** cada entrada ocupa dos palabras de 16 bits; primero IP, luego CS. Se identifican los vectores 0 (divide error), 1 (single step), 2 (NMI), 3 (breakpoint), 4 (overflow), 31, 32 y 255. El esquema distingue entradas reservadas de las disponibles para el usuario.

### Página PDF 13 — Controlador 8259 {#nota-x86-n04-p013}

![Diapositiva original: Controlador 8259](verificaciones/paginas/X86-n04-p013-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p013-visual-10.png)

Conociendo m´as del 8086

Detalles del procesador
Aspectos de programaci´on

Interrupciones en 8086

Ejercicio
Acceso directo a memoria

[Recorte automático conservado](ilustraciones/X86-n04-p013-visual-03.png)

Controlador 8259

Un dispositivo genera una se˜nal de interrupci´on
Si no hay otra interrupci´on de mayor prioridad ejecut´andose o
pendiente, el 8259 env´ıa la se˜nal INTR al 8086
Si IF est´a a 1, el 8086 acepta la interrupci´on enviando una
se˜nal INTA al 8259
El 8259 coloca en el bus de datos el identiﬁcador del
dispositivo elegido

[Recorte automático conservado](ilustraciones/X86-n04-p013-visual-09.png)

Departamento de Arquitectura
Ejercicios de interrupciones

### Página PDF 14 — Interrupciones enmascarables y no enmascarables {#nota-x86-n04-p014}

![Diapositiva original: Interrupciones enmascarables y no enmascarables](verificaciones/paginas/X86-n04-p014-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p014-visual-12.png)

Conociendo m´as del 8086

Detalles del procesador
Aspectos de programaci´on

Interrupciones en 8086

Ejercicio
Acceso directo a memoria

[Recorte automático conservado](ilustraciones/X86-n04-p014-visual-03.png)

Interrupciones enmascarables y no enmascarables

Las interrupciones pueden enmascararse globalmente usando
la bandera Interrupt Enable (IF o I)

IF es seteada por la instrucci´on STI y reseteada mediante CLI

Interrupciones no enmascarables (Non Maskable
Interrupts-NMI) son prioritarias y como su nombre indica NO
se pueden enmascarar
Uso de la NMI

Parity Error
Power fail
Etc

Departamento de Arquitectura
Ejercicios de interrupciones

### Página PDF 15 — Assembler {#nota-x86-n04-p015}

![Diapositiva original: Assembler](verificaciones/paginas/X86-n04-p015-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p015-visual-12.png)

Conociendo m´as del 8086

Detalles del procesador
Aspectos de programaci´on

Interrupciones en 8086

Ejercicio
Acceso directo a memoria

[Recorte automático conservado](ilustraciones/X86-n04-p015-visual-03.png)

Assembler

Operadores

Operador oﬀset y seg
Formato: oper etiqueta—variable
Instrucciones

INT
CLI y STI
IRET

Departamento de Arquitectura
Ejercicios de interrupciones

### Página PDF 16 — Instrucción INT {#nota-x86-n04-p016}

![Diapositiva original: Instrucción INT](verificaciones/paginas/X86-n04-p016-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p016-visual-06.png)

Conociendo m´as del 8086

Detalles del procesador
Aspectos de programaci´on

Interrupciones en 8086

Ejercicio
Acceso directo a memoria

[Recorte automático conservado](ilustraciones/X86-n04-p016-visual-03.png)

Instrucci´on INT

[Recorte automático conservado](ilustraciones/X86-n04-p016-visual-05.png)

Departamento de Arquitectura
Ejercicios de interrupciones

**Contenido gráfico recuperado:** formato `INT op1`, operando inmediato. Lógica representada: `PUSHF`, `IF=0`, `TF=0`, `CALL FAR tabla_int(op1)`. Genera interrupción software de tipo `op1`. La tabla marca IF y TF como modificadas.

### Página PDF 17 — Instrucción CLI {#nota-x86-n04-p017}

![Diapositiva original: Instrucción CLI](verificaciones/paginas/X86-n04-p017-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p017-visual-06.png)

Conociendo m´as del 8086

Detalles del procesador
Aspectos de programaci´on

Interrupciones en 8086

Ejercicio
Acceso directo a memoria

[Recorte automático conservado](ilustraciones/X86-n04-p017-visual-03.png)

Instrucci´on CLI

[Recorte automático conservado](ilustraciones/X86-n04-p017-visual-05.png)

Departamento de Arquitectura
Ejercicios de interrupciones

**Contenido gráfico recuperado:** formato `CLI`; `IF := 0`. Desactiva las interrupciones enmascarables de INTR, no las de NMI. La tabla indica IF=0 y las demás banderas no modificadas.

### Página PDF 18 — Instrucción IRET {#nota-x86-n04-p018}

![Diapositiva original: Instrucción IRET](verificaciones/paginas/X86-n04-p018-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p018-visual-06.png)

Conociendo m´as del 8086

Detalles del procesador
Aspectos de programaci´on

Interrupciones en 8086

Ejercicio
Acceso directo a memoria

[Recorte automático conservado](ilustraciones/X86-n04-p018-visual-03.png)

Instrucci´on IRET

[Recorte automático conservado](ilustraciones/X86-n04-p018-visual-05.png)

Departamento de Arquitectura
Ejercicios de interrupciones

**Contenido gráfico recuperado:** formato `IRET`; lógica esquemática `RET`, `POPF`. Retorna de una interrupción restaurando las banderas de la pila. La tabla marca todas las banderas como restauradas. El gráfico original permanece como referencia.

### Página PDF 19 — Habilitación de interrupciones {#nota-x86-n04-p019}

![Diapositiva original: Habilitación de interrupciones](verificaciones/paginas/X86-n04-p019-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p019-visual-10.png)

Conociendo m´as del 8086

Detalles del procesador
Aspectos de programaci´on

Interrupciones en 8086

Ejercicio
Acceso directo a memoria

[Recorte automático conservado](ilustraciones/X86-n04-p019-visual-03.png)

Habilitaci´on de interrupciones

Instrucci´on STI
IRET

Restaura CS:IP desde el stack
Restaura el registro de banderas desde el stack

¿Qui´en habilita interrupciones?

Departamento de Arquitectura
Ejercicios de interrupciones

### Página PDF 20 — Instrucción IN {#nota-x86-n04-p020}

![Diapositiva original: Instrucción IN](verificaciones/paginas/X86-n04-p020-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p020-visual-06.png)

Conociendo m´as del 8086

Detalles del procesador
Aspectos de programaci´on

Interrupciones en 8086

Ejercicio
Acceso directo a memoria

[Recorte automático conservado](ilustraciones/X86-n04-p020-visual-03.png)

Instrucci´on IN

[Recorte automático conservado](ilustraciones/X86-n04-p020-visual-05.png)

Departamento de Arquitectura
Ejercicios de interrupciones

**Contenido gráfico recuperado:** formato `IN op1, op2`, tipos `(AL, AX)` e `(i, DX)`. Si el destino es AL se transfiere un byte, si es AX una palabra. El número de puerto puede ser inmediato 0–255 o contenido de DX 0–65535.

### Página PDF 21 — Instrucción OUT {#nota-x86-n04-p021}

![Diapositiva original: Instrucción OUT](verificaciones/paginas/X86-n04-p021-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p021-visual-06.png)

Conociendo m´as del 8086

Detalles del procesador
Aspectos de programaci´on

Interrupciones en 8086

Ejercicio
Acceso directo a memoria

[Recorte automático conservado](ilustraciones/X86-n04-p021-visual-03.png)

Instrucci´on OUT

[Recorte automático conservado](ilustraciones/X86-n04-p021-visual-05.png)

Departamento de Arquitectura
Ejercicios de interrupciones

**Contenido gráfico recuperado:** formato `OUT op1, op2`, tipos `(i, DX)` y `(AL, AX)`. Transfiere un byte o palabra desde AL/AX al puerto. El número de puerto puede ser inmediato 0–255 o contenido de DX 0–65535. La lógica gráfica presenta una inconsistencia en los índices de operandos; se conserva el original y se anota en los aportes.

### Página PDF 22 — Resumen {#nota-x86-n04-p022}

![Diapositiva original: Resumen](verificaciones/paginas/X86-n04-p022-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p022-visual-15.png)

Conociendo m´as del 8086

Detalles del procesador
Aspectos de programaci´on

Interrupciones en 8086

Ejercicio
Acceso directo a memoria

[Recorte automático conservado](ilustraciones/X86-n04-p022-visual-03.png)

Resumen

Acciones tomadas por el microprocesador

Salva las banderas en el stack
Deshabilita interrupciones
Salva CS:IP actual en el stack
Salta a la rutina de atenci´on requerida
Debe tenerse en cuenta que

Debo salvar el contexto
Cuidado con el stack
El vector de interrupciones ocupa desde la direcci´on de
memoria absoluta 0 a la 1023.
Cada elemento del vector de interrupciones es una direcci´on
segmentada que indica donde se encuentra el c´odigo del
manejador de la interrupci´on.

Departamento de Arquitectura
Ejercicios de interrupciones

### Página PDF 23 — Preservar el contexto {#nota-x86-n04-p023}

![Diapositiva original: Preservar el contexto](verificaciones/paginas/X86-n04-p023-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p023-visual-08.png)

Conociendo m´as del 8086

Detalles del procesador
Aspectos de programaci´on

Interrupciones en 8086

Ejercicio
Acceso directo a memoria

[Recorte automático conservado](ilustraciones/X86-n04-p023-visual-03.png)

Preservar el contexto

[Recorte automático conservado](ilustraciones/X86-n04-p023-visual-07.png)

8086, stack.

SPARC, ventanas.

Departamento de Arquitectura
Ejercicios de interrupciones

### Página PDF 24 — Realidad: ejercicio LED {#nota-x86-n04-p024}

![Diapositiva original: Realidad: ejercicio LED](verificaciones/paginas/X86-n04-p024-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p024-visual-09.png)

Conociendo m´as del 8086

Interrupciones en 8086

Ejercicio
Acceso directo a memoria
Realidad

[Recorte automático conservado](ilustraciones/X86-n04-p024-visual-03.png)

Se desea controlar un LED conectado al bit menos
signiﬁcativo del byte de ES s´olo escritura ES LED, de modo
que permanezca por siempre un segundo prendido y otro
segundo apagado.
Notas:

El procesador no est´a dedicado a esta aplicaci´on.
La interrupci´on de TIMER es la 08h (elemento de ´ındice 8
dentro del vector de interrupciones), y se ejecuta 18 veces por
segundo.

Departamento de Arquitectura
Ejercicios de interrupciones

### Página PDF 25 — Alto nivel {#nota-x86-n04-p025}

![Diapositiva original: Alto nivel](verificaciones/paginas/X86-n04-p025-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p025-visual-06.png)

Conociendo m´as del 8086

Interrupciones en 8086

Ejercicio
Acceso directo a memoria
Alto nivel

[Recorte automático conservado](ilustraciones/X86-n04-p025-visual-03.png)

[Recorte automático conservado](ilustraciones/X86-n04-p025-visual-05.png)

Departamento de Arquitectura
Ejercicios de interrupciones

**Transcripción del pseudocódigo de la diapositiva (sin corregir):**

```text
var
  cantTics: integer;
  estadoLED: byte;
procedure principal()
begin
  cantTics:=0;
  estadoLED:=0;
  out(ES_LED,estadoLED);
  {deshabilitoInterrupciones}
  {instaloManejadorTimer}
  {habilitoInterrupciones}
end;

procedure TIMER();
begin
  if (cantTics=18) then
  begin
    cantTics:=0;
    estadoLED:=notb(estadoLED);
    out(ES_LED,estadoLED);
  end
  else
    cantTics:=cantTics+1;
end
```

### Página PDF 26 — Assembler: ejercicio LED {#nota-x86-n04-p026}

![Diapositiva original: Assembler: ejercicio LED](verificaciones/paginas/X86-n04-p026-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p026-visual-06.png)

Conociendo m´as del 8086

Interrupciones en 8086

Ejercicio
Acceso directo a memoria
Assembler

[Recorte automático conservado](ilustraciones/X86-n04-p026-visual-03.png)

[Recorte automático conservado](ilustraciones/X86-n04-p026-visual-05.png)

Departamento de Arquitectura
Ejercicios de interrupciones

**Transcripción del ensamblador de la diapositiva (sin corregir; comentarios originales conservados en la imagen):**

```asm
ES_LED equ ...
cantTics db 0
estadoLED db 0
principal proc
    mov byte ptr CS:[cantTics],0
    mov byte ptr CS:[estadoLED],0
    mov dx,ES_LED
    xor al,al
    out dx,al
    xor ax,ax
    mov es,ax
    cli
    mov word ptr es:[8*4],offset TIMER
    mov word ptr es:[8*4+2],cs
    sti
    ret
principal endp
TIMER proc far
    push ax
    push bx
    push dx
    mov bl,cs:[cantTics]
    cmp bl,18
    jne else
    mov bl,0
    mov al,cs:[estadoLED]
    not al
    mov cs:[estadoLED],al
    mov dx,ES_LED
    out dx,al
    jmp fin
else:
    inc bl
fin:
    mov cs:[cantTics],bl
    pop dx
    pop bx
    pop ax
    iret
TIMER endp
```

### Página PDF 27 — Controlador de interrupciones {#nota-x86-n04-p027}

![Diapositiva original: Controlador de interrupciones](verificaciones/paginas/X86-n04-p027-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p027-visual-10.png)

Conociendo m´as del 8086

Interrupciones en 8086

Ejercicio
Acceso directo a memoria
Controlador de interrupciones

[Recorte automático conservado](ilustraciones/X86-n04-p027-visual-03.png)

8259.
Registros:

Deﬁnir identiﬁcadores para cada IRQ.
Prioridades.
Flanco o nivel.

Departamento de Arquitectura
Ejercicios de interrupciones

### Página PDF 28 — Alternativas a INT/INTA {#nota-x86-n04-p028}

![Diapositiva original: Alternativas a INT/INTA](verificaciones/paginas/X86-n04-p028-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p028-visual-07.png)

Conociendo m´as del 8086

Interrupciones en 8086

Ejercicio
Acceso directo a memoria
Controlador de interrupciones
Alternativas a INT/INTA

[Recorte automático conservado](ilustraciones/X86-n04-p028-visual-03.png)

M´ultiples l´ıneas de interrupci´on.

M´ultiples l´ıneas de interrupci´on codiﬁcadas.

Departamento de Arquitectura
Ejercicios de interrupciones

### Página PDF 29 — Identificación por software {#nota-x86-n04-p029}

![Diapositiva original: Identificación por software](verificaciones/paginas/X86-n04-p029-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p029-visual-07.png)

Conociendo m´as del 8086

Interrupciones en 8086

Ejercicio
Acceso directo a memoria
Identiﬁcaci´on por software

[Recorte automático conservado](ilustraciones/X86-n04-p029-visual-03.png)

[Recorte automático conservado](ilustraciones/X86-n04-p029-visual-05.png)

Programa chequeando estado de cada controlador.

Departamento de Arquitectura
Ejercicios de interrupciones

### Página PDF 30 — Determinar el manejador a ejecutar {#nota-x86-n04-p030}

![Diapositiva original: Determinar el manejador a ejecutar](verificaciones/paginas/X86-n04-p030-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p030-visual-09.png)

Conociendo m´as del 8086

Interrupciones en 8086

Ejercicio
Acceso directo a memoria
Determinar el manejador a ejecutar

[Recorte automático conservado](ilustraciones/X86-n04-p030-visual-03.png)

Identiﬁcaci´on por software.
Identiﬁcaci´on por hardware.

Vector de direcciones (8086).
Vector de instrucciones (Sparc).

Departamento de Arquitectura
Ejercicios de interrupciones

### Página PDF 31 — Introducción al DMA {#nota-x86-n04-p031}

![Diapositiva original: Introducción al DMA](verificaciones/paginas/X86-n04-p031-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p031-visual-12.png)

Conociendo m´as del 8086

Interrupciones en 8086

Ejercicio
Acceso directo a memoria
Introducci´on

[Recorte automático conservado](ilustraciones/X86-n04-p031-visual-03.png)

E/S programada y por interrupciones requieren la intervenci´on
activa de la CPU

Limita la velocidad de transferencia
CPU “queda atada” a la E/S
Alternativa DMA

M´odulo adicional (hardware) en el bus
El controlador de DMA “sustituye” a la CPU en tareas de E/S

[Recorte automático conservado](ilustraciones/X86-n04-p031-visual-11.png)

Departamento de Arquitectura
Ejercicios de interrupciones

### Página PDF 32 — Cómo funciona el DMA {#nota-x86-n04-p032}

![Diapositiva original: Cómo funciona el DMA](verificaciones/paginas/X86-n04-p032-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p032-visual-17.png)

Conociendo m´as del 8086

Interrupciones en 8086

Ejercicio
Acceso directo a memoria
C´omo funciona el DMA

[Recorte automático conservado](ilustraciones/X86-n04-p032-visual-03.png)

La CPU programa el controlador de DMA:

Lectura/Escritura
Direcci´on del dispositivo
Direcci´on de comienzo del bloque de memoria
Cantidad de datos a transferir

La CPU hace otra tarea mientras el controlador de DMA se
encarga de la transferencia

El controlador de DMA interrumpe cuando ﬁnaliza
“Robo” de ciclos del DMA

Por cada palabra transferida, el DMA se adue˜na del bus
No es una interrupci´on (no hay que cambiar de contexto)
La CPU queda suspendida si necesita acceder al bus
Puede enlentecer la CPU, pero no tanto como si la CPU
tuviera que hacer la transferencia

Departamento de Arquitectura
Ejercicios de interrupciones

### Página PDF 33 — Direct Memory Access: registros {#nota-x86-n04-p033}

![Diapositiva original: Direct Memory Access: registros](verificaciones/paginas/X86-n04-p033-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p033-visual-06.png)

Conociendo m´as del 8086

Interrupciones en 8086

Ejercicio
Acceso directo a memoria
Direct Memory Access

[Recorte automático conservado](ilustraciones/X86-n04-p033-visual-03.png)

[Recorte automático conservado](ilustraciones/X86-n04-p033-visual-05.png)

Departamento de Arquitectura
Ejercicios de interrupciones

**Lectura del gráfico:** módulo DMA con contador de datos, registro de datos, registro de dirección y lógica de control; líneas de datos y direcciones, solicitud, reconocimiento, interrupción, lectura y escritura.

### Página PDF 34 — Direct Memory Access: conexión 8237 {#nota-x86-n04-p034}

![Diapositiva original: Direct Memory Access: conexión 8237](verificaciones/paginas/X86-n04-p034-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p034-visual-06.png)

Conociendo m´as del 8086

Interrupciones en 8086

Ejercicio
Acceso directo a memoria
Direct Memory Access

[Recorte automático conservado](ilustraciones/X86-n04-p034-visual-03.png)

[Recorte automático conservado](ilustraciones/X86-n04-p034-visual-05.png)

Departamento de Arquitectura
Ejercicios de interrupciones

**Lectura del gráfico:** CPU, 8237 DMA, memoria principal y controlador de disco comparten buses de datos, direcciones y control. HRQ: petición de cesión; HLDA: reconocimiento de cesión; DREQ: solicitud DMA; DACK: reconocimiento DMA.

### Página PDF 35 — Técnicas para leer un bloque de datos {#nota-x86-n04-p035}

![Diapositiva original: Técnicas para leer un bloque de datos](verificaciones/paginas/X86-n04-p035-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p035-visual-06.png)

Conociendo m´as del 8086

Interrupciones en 8086

Ejercicio
Acceso directo a memoria
T´ecnicas para leer un bloque de datos

[Recorte automático conservado](ilustraciones/X86-n04-p035-visual-03.png)

[Recorte automático conservado](ilustraciones/X86-n04-p035-visual-05.png)

Departamento de Arquitectura
Ejercicios de interrupciones

**Lectura del gráfico:** tres procedimientos de lectura de bloque: E/S programada (consulta de estado), E/S por interrupciones (espera notificada) y DMA (orden de bloque y consulta de estado del DMA al finalizar). El gráfico completo conserva el flujo y las condiciones de error.

### Página PDF 36 — Lecturas recomendadas {#nota-x86-n04-p036}

![Diapositiva original: Lecturas recomendadas](verificaciones/paginas/X86-n04-p036-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p036-visual-08.png)

Conociendo m´as del 8086

Interrupciones en 8086

Ejercicio
Acceso directo a memoria
Lecturas Recomendadas

[Recorte automático conservado](ilustraciones/X86-n04-p036-visual-03.png)

Departamento de arquitectura.
Interrupciones.
Notas de te´orico. 2011.

Departamento de Arquitectura
Ejercicios de interrupciones

### Página PDF 37 — Preguntas {#nota-x86-n04-p037}

![Diapositiva original: Preguntas](verificaciones/paginas/X86-n04-p037-pagina.jpg)

[Recorte automático conservado](diagramas/X86-n04-p037-visual-03.png)

Conociendo m´as del 8086

Interrupciones en 8086

Ejercicio
Acceso directo a memoria

Preguntas

Departamento de Arquitectura
Ejercicios de interrupciones

## Aportes a la fuente 4: Interrupciones y DMA {#x86-aportes-fuente-4}

Esta sección distingue expresamente correcciones y ampliaciones propias de la transcripción original.

### Erratas técnicas detectadas

**RESET (fuente 4, pág. 7).** El pin RESET del Intel 8086 es activo en alto. El estado inicial del 8086/8088 original es CS=FFFFh e IP=0000h; el acceso físico es FFFF0h. La pareja F000h:FFF0h también representa esa dirección física, pero no es el estado de registros de RESET de este procesador. Referencias primarias: [Intel 8086 Family User's Manual, tabla 2-4, pág. impresa 2-29, PDF 55](https://www.ceibo.com/eng/datasheets/Intel_8086_Family_Users_Manual.pdf#page=55) y [Intel 8086, datasheet 231455-005, tabla 1, PDF 3](https://datasheets.chipdb.org/Intel/x86/808x/datashts/8086/231455-005.pdf#page=3), consultadas visualmente.

**OUT (fuente 4, pág. 21).** La descripción y el formato son correctos; en la lógica de la diapositiva se intercambian los índices de operandos. El puerto es el primer operando y AL/AX el segundo.

**LED (fuente 4, págs. 24–26).** Si el contador empieza en 0 y se compara con 18 antes de incrementar, la primera conmutación ocurre en el tic 19, no en el 18. La corrección consiste en incrementar primero y comprobar después. Para invertir exclusivamente el bit 0 se puede usar XOR 1 en vez de NOT, que invierte el byte entero. Se presupone que los otros bits deben permanecer en 0 según la inicialización del ejemplo; en un dispositivo real hay que respetar los bits reservados.

### Instrucciones de interrupción y E/S

| Instrucción | Efecto en 8086 | Restricción |
| --- | --- | --- |
| INT n | Apila FLAGS, CS, IP; limpia IF y TF; carga vector n | n inmediato de 8 bits |
| CLI | IF=0 | No inhibe NMI ni INT software |
| STI | IF=1 | Reconocimiento INTR tras la instrucción siguiente |
| IRET | Desapila IP, CS y FLAGS | No equivale a RET cercano |
| IN AL/AX, puerto | Lee 8/16 bits | Puerto inmediato 8 bits o DX |
| OUT puerto, AL/AX | Escribe 8/16 bits | Puerto inmediato 8 bits o DX |

[Tabla editable](tablas/instrucciones-es-interrupciones.csv).

El INTR del 8086 original es activo en alto y sensible a nivel; NMI es sensible al flanco ascendente y usa el vector 2. No confundir el modo de detección del PIC con el pin de la CPU. El datasheet Intel anterior documenta ambos.

### Vector de interrupciones (IVT)

En modo real del 8086, la tabla ocupa 1024 bytes, desde 00000h hasta 003FFh. Cada entrada contiene primero el desplazamiento IP y luego el segmento CS, ambos en little endian. Para vector n, sus direcciones físicas son 4n y 4n+2.

| Vector decimal | Dirección del IP | Dirección del CS |
|---:|---:|---:|
| 0 | 0x0000 | 0x0002 |
| 2 | 0x0008 | 0x000A |
| 8 | 0x0020 | 0x0022 |
| 15 | 0x003C | 0x003E |
| 40 | 0x00A0 | 0x00A2 |
| 255 | 0x03FC | 0x03FE |

La dirección de la rutina se calcula como (CS × 16 + IP) módulo 2²⁰. Al instalar una entrada con acceso directo a la IVT, impedir que se atienda una interrupción enmascarable durante la actualización de sus dos palabras; conservar el estado previo de IF si el contrato lo exige. Esto no constituye una garantía de atomicidad frente a NMI. En una máquina no dedicada también se debe considerar el mecanismo del sistema operativo, la residencia del manejador anterior y el protocolo de reconocimiento al controlador.

### Ejercicio de clase: LED con timer

Fuente: diapositivas 24–26 (2017); no es un ejercicio de examen. Se usa el supuesto explícito de 18 interrupciones por segundo, no se afirma que un timer físico de PC funcione exactamente a esa frecuencia.

Estado: contador de 0 a 17 y LED de un bit. En cada tic se incrementa el contador; cuando llega a 18 vuelve a cero y cambia el LED. El período completo del LED es de 36 tics, equivalente a dos segundos con el supuesto de la letra.

```text
TIMER:
    contador ← contador + 1
    si contador = 18:
        contador ← 0
        estadoLED ← estadoLED XOR 1
        OUT(ES_LED, estadoLED)
    retornar de interrupción
```

![Máquina de estado del LED: contador y conmutación](maquinas_de_estado/led-timer.svg)

[Ensamblador corregido](codigo/led_timer.asm). Se conserva el contexto de AX y DX y se usa CS para las variables residentes. Este fragmento no es un programa completo: la inicialización, instalación de la ISR y el protocolo del controlador de interrupciones dependen del entorno. Véase el [modelo comprobable](verificaciones/led_timer.py).

Se comprobó el modelo en JavaScript durante 360 tics: 20 conmutaciones, en los tics 18, 36, ..., 360. El algoritmo original conmuta en 19, 38, ... . No se ejecutó el ensamblador ni el archivo Python; se incluyen para reproducir la revisión.

### DMA y contexto

En el modelo de las diapositivas 31–35, la CPU programa el controlador, que solicita el bus y efectúa las transferencias. El robo de un ciclo puede suspender accesos al bus sin apilar CS:IP ni FLAGS. Una interrupción posterior es un mecanismo distinto. La granularidad, arbitraje, señal de finalización y modo de transferencia dependen del hardware. Véanse los [capítulos 15](../15_Entrada_y_Salida/capitulo.md) y [16](../16_Interrupciones/capitulo.md).

Pendiente: cotejar las instrucciones de las fuentes 1–3, incorporar prácticas y exámenes reales de ensamblador, verificar código con un ensamblador/emulador y cubrir el catálogo completo.

