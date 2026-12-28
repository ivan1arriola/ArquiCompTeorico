# Microprocesador 8086 (notas de curso 2011) {#nota-x86-0}

<!-- Fuente: Material_Curso/Temario/11_Arquitectura_Intel_x86/Notas_8086_Microprocesador_General_2011_v2.2.pdf -->

<!-- Nota X86-0, p. 1 (portada) -->

::: portada
**MICROPOCESADOR 8086**

**NOTAS DE CURSO**

(Versión 2.2)

Arquitectura de Computadores Facultad de Ingeniería

:::

<!-- Nota X86-0, p. 2 -->

**ÍNDICE**

DIRECCIONAMIENTO DE MEMORIA.............................................................................................................2 MODOS DE DIRECCIONAMIENTO.................................................................................................................3 REGISTRO.......................................................................................................................................................................................3 VALOR o INMEDIATO.....................................................................................................................................................................3 DIRECTO..........................................................................................................................................................................................3 INDIRECTO......................................................................................................................................................................................3 INSTRUCCIONES............................................................................................................................................ 5

```
                CÓDIGO.................................................................................5
```

ARITMÉTICAS..................................................................................................................................................................................6

```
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
```

LÓGICAS........................................................................................................................................................................................11

```
                AND...................................................................................11
                OR....................................................................................11
                XOR...................................................................................11
                NOT...................................................................................12
                CMP...................................................................................12
```

DESPLAZAMIENTO.......................................................................................................................................................................13

```
                SAL/SHL...............................................................................13
                SHR...................................................................................14
                SAR...................................................................................14
                ROL...................................................................................15
                ROR...................................................................................16
```

MOVIMIENTO e I/O........................................................................................................................................................................17

```
                MOV...................................................................................17
                IN....................................................................................17
                OUT...................................................................................18
```

MANEJO DE FLAGS......................................................................................................................................................................19

```
                CLC...................................................................................19
                STC...................................................................................19
                CLI...................................................................................19
                STI...................................................................................20
```

BIFURCACIÓN INCONDICIONAL.................................................................................................................................................21

```
                CALL..................................................................................21
                JMP...................................................................................22
                RET...................................................................................22
```

BIFURCACIÓN CONDICIONAL.....................................................................................................................................................23

```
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
```

MANEJO DE STACK......................................................................................................................................................................30

```
                PUSH..................................................................................30
                POP...................................................................................30
                PUSHF.................................................................................30
                POPF..................................................................................31
```

INTERRUPCIONES.......................................................................................................................................................................32

```
                INT...................................................................................32
                IRET..................................................................................32
```

Arquitectura de Computadores 1 Facultad de Ingeniería

<!-- Nota X86-0, p. 3 -->

**DIRECCIONAMIENTO DE MEMORIA**

Los registros del 8086 son de 16 bits, por lo tanto el número de direcciones posibles a direccionar con 1 solo registro es:

![](img/X86_0_Microprocesador_8086/nx860-p003-fig-01.png){width=23%}

lo cual representa un total de 64 Kbytes y los valores de direcciones se encuentran en el rango de 0 a FFFF. Para superar este límite se utilizan 2 registros para direccionar memoria: Uno de SEGMENTO y otro de DESPLAZAMIENTO (offset) dentro del segmento. La notación utilizada para una dirección segmentada es: SEGMENTO:DESPLAZAMIENTO La relación entre la dirección de memoria real y la dirección segmentada es: DIR = SEGMENTO \* 16 + DESPLAZAMIENTO Al multiplicar por 16 se obtienen 4 bits más con lo que ahora se tiene:

![](img/X86_0_Microprocesador_8086/nx860-p003-fig-02.png){width=26%}

con lo cual tenemos un total de 1024Kb = 1Mb de memoria direccionable. Los valores para las direcciones reales se encuentran en el rango 0 a FFFFFh. Es importante hacer notar que una misma dirección de memoria puede ser direccionada con distintos valores de segmento y desplazamiento Ej: 100:50 = 105:0 =0:1050, trabajando en base 16.

Arquitectura de Computadores 2 Facultad de Ingeniería

<!-- Nota X86-0, p. 4 -->

**MODOS DE DIRECCIONAMIENTO**

Se entiende por modos de direccionamiento a las diferentes formas que pueden tomar los parámetros de las instrucciones del procesador. Diferentes autores clasifican en forma distinta los modos de direccionamiento del 8086. Nosotros distinguiremos fundamentalmente cuatro modos diferentes:

**REGISTRO**

Un parámetro que direcciona a un registro está utilizando el modo de direccionamiento REGISTRO. Ej: MOV Ax,Bx En este ejemplo los dos parámetros direccionan un registro.

**VALOR o INMEDIATO**

El modo de direccionamiento INMEDIATO es utilizado cuando se hace referencia a un valor constante. Este se codifica junto con la instrucción. Es decir dicho parámetro representa a su valor y no a una dirección de memoria o un registro que lo contiene. Ej: MOV Ax,500 En este ejemplo el número 500 es un parámetro inmediato.

**DIRECTO**

Se utiliza el modo directo cuando se referencia a una dirección de memoria y la misma esta codificada junto con la instrucción. Ej: MOV Al,\[127\] En este ejemplo el desplazamiento de la dirección de memoria se codifica junto con la instrucción y el segmento se asume a DS. Si MEMORIA es un array de bytes que representa a la memoria la instrucción anterior se puede poner como: Al := MEMORIA\[ DS:127 \]

**INDIRECTO**

Se utiliza el modo directo cuando se referencia a una dirección de memoria a través de uno o varios registros Ej: MOV Al,\[Bx\] Aquí el offset de la dirección de memoria está contenido en el registro Bx y al igual que el caso anterior como no se especifica el segmento se asume DS. Si MEMORIA es un array de bytes que representa a la memoria la instrucción anterior se puede poner como: Al := MEMORIA\[ DS:Bx \] La especificación completa de las expresiones que van dentro de los paréntesis rectos es:

**{ Bx \| Bp } \[ + { Si \| Di } \] \[ + desplazamiento \] \|**

**{ Si \| Di } \[ + desplazamiento \] \|**

**desplazamiento**

Arquitectura de Computadores 3 Facultad de Ingeniería

<!-- Nota X86-0, p. 5 -->

Donde la expresión entre {} es obligatoria, la expresión entre \[\] es opcional y el signo \| implica opción entre dos expresiones. Fuera del paréntesis recto se puede indicar cual es el registro de segmento usado para completar la dirección de memoria. En caso que este no se especifique siempre se asume uno por defecto. Ejemplos:

![](img/X86_0_Microprocesador_8086/nx860-p005-fig-03.png){width=21%}

En la Tabla 1 se indican las combinaciones posibles entre registros índice y los segmentos así como las asignaciones por defecto. **Tabla 1.Combinación entre registros de segmento e indices.**

|   | CS | SS | DS | ES |
|---|---|---|---|---|
| IP | Si |   |   |   |
| SP |   | si |   |   |
| BP | Prefijo | por defecto | prefijo | prefijo |
| BX | Prefijo | prefijo | por defecto | prefijo |
| SI | Prefijo | prefijo | por defecto | prefijo |
| DI | Prefijo | prefijo | por defecto | por defecto (cadenas) |

Arquitectura de Computadores 4 Facultad de Ingeniería

<!-- Nota X86-0, p. 6 -->

**INSTRUCCIONES**

Para describir a cada una de las instrucciones usaremos el siguiente formato:

**CÓDIGO**

Formato: CÓDIGO *op*~1~, *op*~2~

Tipo Args: Se indica qué forma puede tomar cada parámetro poniendo debajo del mismo una lista de códigos entre paréntesis que definimos así:

![](img/X86_0_Microprocesador_8086/nx860-p006-fig-04.png){width=38%}

Lógica: Se indica usando pseudo código cual es

la lógica de la instrucción.

Descripción: Descripción de la semántica de la instrucción.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| X | - | - | - | ? | X | X | X | X |

En la tabla de Banderas se indica cómo afecta a las flags del procesador la ejecución de la instrucción, usando el siguiente código: → X afecta siempre el valor de la flag colocando el valor apropiado según corresponda. → ? el valor de la flag luego de la ejecución de la instrucción es indeterminado → - la ejecución de la instrucción no afecta el valor de flag

Arquitectura de Computadores 5 Facultad de Ingeniería

<!-- Nota X86-0, p. 7 -->

![](img/X86_0_Microprocesador_8086/nx860-p007-fig-05.png){width=46%}

Descripción: Suma los dos operandos y almacena el resultado en *op*~1~, por lo tanto ambos deben tener el mismo tipo Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| X | - | - | - | X | X | X | X | X |

![](img/X86_0_Microprocesador_8086/nx860-p007-fig-06.png){width=61%}

Descripción: Idem a ADD pero además suma el valor del carry.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| X | - | - | - | X | X | X | X | X |

![](img/X86_0_Microprocesador_8086/nx860-p007-fig-07.png){width=61%}

Descripción: Idem a ADD pero realiza la resta en lugar de la suma.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| X | - | - | - | X | X | X | X | X |

![](img/X86_0_Microprocesador_8086/nx860-p007-fig-08.png){width=61%}

Descripción: Idem a SUB pero además resta el carry.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| X | - | - | - | X | X | X | X | X |

Arquitectura de Computadores 6 Facultad de Ingeniería

<!-- Nota X86-0, p. 8 -->

![](img/X86_0_Microprocesador_8086/nx860-p008-fig-09.png){width=31%}

Lógica:

![](img/X86_0_Microprocesador_8086/nx860-p008-fig-10.png){width=33%}

Descripción: Multiplica sin considerar el signo, el acumulador **(Ax o Ax)** por el operando ^op^ según este último sea de tipo byte o palabra. En caso que ^op^ sea de tipo byte ls resultado se almacena en **Ax** si es de tipo palabra se almacena en el par de registros **Ax**, **Dx** colocando la parte más significativa en **Dx**. Banderas:

![](img/X86_0_Microprocesador_8086/nx860-p008-fig-11.png){width=47%}

Arquitectura de Computadores 7 Facultad de Ingeniería

<!-- Nota X86-0, p. 9 -->

![](img/X86_0_Microprocesador_8086/nx860-p009-fig-12.png){width=31%}

Lógica:

![](img/X86_0_Microprocesador_8086/nx860-p009-fig-13.png){width=36%}

Descripción: Divide sin considerar el signo, el acumulador **Ax** por el operando ^op^ si este último es de tipo byte. Si ^op^ es de tipo palabra el número dividido por éste es **Dx Ax** : . En caso que ^op^ sea de tipo byte el cociente se almacena en **Al** y el resto en **Ah**. Si es de tipo palabra el cociente se almacena en **Ax** y el resto en

**Dx**

![](img/X86_0_Microprocesador_8086/nx860-p009-fig-14.png){width=80%}

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| ? | - | - | - | ? | ? | ? | ? | ? |

Arquitectura de Computadores 8 Facultad de Ingeniería

<!-- Nota X86-0, p. 10 -->

![](img/X86_0_Microprocesador_8086/nx860-p010-fig-15.png){width=31%}

Lógica:

![](img/X86_0_Microprocesador_8086/nx860-p010-fig-16.png){width=28%}

Descripción: Calcula el complemento a 2 de ^op^

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| X | - | - | - | X | X | X | X | X |

![](img/X86_0_Microprocesador_8086/nx860-p010-fig-17.png){width=61%}

Lógica:

![](img/X86_0_Microprocesador_8086/nx860-p010-fig-18.png){width=20%}

Descripción: Copia el bit 7 del registro AL en todos los bits del registro AH; es decir expande el bit de signo de AL

![](img/X86_0_Microprocesador_8086/nx860-p010-fig-19.png){width=63%}

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

Descripción: Incrementa el operando destino.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| X | - | - | - | X | X | X | X | - |

Arquitectura de Computadores 9 Facultad de Ingeniería

<!-- Nota X86-0, p. 11 -->

![](img/X86_0_Microprocesador_8086/nx860-p011-fig-20.png){width=31%}

| Formato: | DEC |   | op |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Tipo Args: |   |   | ( r,m) |   |   |   |   |   |   |
| Lógica: | op | = op | −1 |   |   |   |   |   |   |
| Descripción: | Decrementa el |   |   | operando destino. |   |   |   |   |   |
| Banderas: |   |   |   |   |   |   |   |   |   |
|   | OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|   | X | - | - | - | X | X | X | X | - |

Arquitectura de Computadores 10 Facultad de Ingeniería

<!-- Nota X86-0, p. 12 -->

![](img/X86_0_Microprocesador_8086/nx860-p012-fig-21.png){width=46%}

Lógica:

![](img/X86_0_Microprocesador_8086/nx860-p012-fig-22.png){width=20%}

Descripción: Calcula el "y" lógico bit a bit entre *op*~1~ y *op*~2~ .

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| 0 | - | - | - | X | X | ? | X | 0 |

![](img/X86_0_Microprocesador_8086/nx860-p012-fig-23.png){width=61%}

Lógica:

![](img/X86_0_Microprocesador_8086/nx860-p012-fig-24.png){width=20%}

Descripción: Calcula el "o" lógico inclusivo bit a bit entre *op*~1~ y *op*~2~

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| 0 | - | - | - | X | X | ? | X | 0 |

![](img/X86_0_Microprocesador_8086/nx860-p012-fig-25.png){width=61%}

Lógica:

![](img/X86_0_Microprocesador_8086/nx860-p012-fig-26.png){width=20%}

Descripción: Calcula el "o" lógico exclusivo bit a bit entre *op*~1~ y *op*~2~ .

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| 0 | - | - | - | X | X | ? | X | 0 |

Arquitectura de Computadores 11 Facultad de Ingeniería

<!-- Nota X86-0, p. 13 -->

![](img/X86_0_Microprocesador_8086/nx860-p013-fig-27.png){width=31%}

Descripción: Calcula el complemento a 1 de ^op^. Es decir, cambia unos por cero y ceros por unos. Banderas:

![](img/X86_0_Microprocesador_8086/nx860-p013-fig-28.png){width=47%}

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

![](img/X86_0_Microprocesador_8086/nx860-p013-fig-29.png){width=42%}

Descripción: Resta *op*~1~ de *op*~2~ pero solo afecta las flags ignorando el resultado. Los operandos quedan inalterados pudiéndose consultar las flags mediante una operación de bifurcación condicional. Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| X | - | - | - | X | X | X | X | X |

Arquitectura de Computadores 12 Facultad de Ingeniería

<!-- Nota X86-0, p. 14 -->

![](img/X86_0_Microprocesador_8086/nx860-p014-fig-30.png){width=46%}

Lógica: corre *op*~1~, *op*~2~ lugares a la izq.

**Ej: SAL Al,1**

![](img/X86_0_Microprocesador_8086/nx860-p014-fig-31.png){width=54%}

![](img/X86_0_Microprocesador_8086/nx860-p014-fig-32.png){width=54%}

Descripción: Desplaza a la izquierda los bits de *op*~1~ el nro. de bits especificado por *op*~2~. Los bits a la derecha se rellenan con ceros. Si el nro. de bits a desplazar es 1, se puede especificar directamente. Si es mayor que 1 debe cargarse en CL. CF contiene luego de la ejecución el ultimo bit de *op*~1~ en ser desplazado "fuera" de la representación. Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| X | - | - | - | X | X | ? | X | X |

Arquitectura de Computadores 13 Facultad de Ingeniería

<!-- Nota X86-0, p. 15 -->

![](img/X86_0_Microprocesador_8086/nx860-p015-fig-33.png){width=48%}

Lógica: corre *op*~1~, *op*~2~ lugares a la der.

**Ej: SHR Al,1**

![](img/X86_0_Microprocesador_8086/nx860-p015-fig-34.png){width=52%}

![](img/X86_0_Microprocesador_8086/nx860-p015-fig-35.png){width=52%}

Descripción: Desplaza a la derecha los bits de *op*~1~ el nro. de bits especificado por *op*~2~. Los bits a la derecha se rellenan con ceros. Si el nro. de bits a desplazar es 1, se puede especificar directamente. Si es mayor que 1 debe cargarse en CL. CF contiene luego de la ejecución el ultimo bit de *op*~1~ en ser desplazado "fuera" de la representación. Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| X | - | - | - | X | X | ? | X | X |

![](img/X86_0_Microprocesador_8086/nx860-p015-fig-36.png){width=61%}

Lógica: corre *op*~1~, *op*~2~ lugares a la derecha expandiendo el signo.

**Ej: SAR Al,1**

![](img/X86_0_Microprocesador_8086/nx860-p015-fig-37.png){width=52%}

![](img/X86_0_Microprocesador_8086/nx860-p015-fig-38.png){width=52%}

Descripción: Desplaza a la derecha los bits de *op*~1~ el nro. de bits especificado por *op*~2~. Los bits a la derecha se rellenan con el signo del primero operando. Si el nro. de bits a desplazar es 1, se puede especificar directamente. Si es mayor que 1 debe cargarse en CL. CF contiene luego de la ejecución el ultimo bit de *op*~1~ en ser desplazado "fuera" de la representación. Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| X | - | - | - | X | X | ? | X | X |

Arquitectura de Computadores 14 Facultad de Ingeniería

<!-- Nota X86-0, p. 16 -->

![](img/X86_0_Microprocesador_8086/nx860-p016-fig-39.png){width=43%}

Lógica: rota *op*~1~, *op*~2~ lugares a la izquierda.

**Ej: ROL Al,1**

![](img/X86_0_Microprocesador_8086/nx860-p016-fig-40.png){width=56%}

![](img/X86_0_Microprocesador_8086/nx860-p016-fig-41.png){width=56%}

Descripción: Rota a la izquierda los bits de *op*~1~ el numero de bits especificado por *op*~2~ Si el nro. de bits a desplazar es 1, se puede especificar directamente. Si es mayor que 1 debe cargarse en CL. CF contiene luego de la ejecución el ultimo bit de *op*~1~ en ser desplazado "fuera" de la representación. OF contiene el xor del CF con el bit más significativo del resultado. Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| X | - | - | - | - | - | - | - | X |

Arquitectura de Computadores 15 Facultad de Ingeniería

<!-- Nota X86-0, p. 17 -->

![](img/X86_0_Microprocesador_8086/nx860-p017-fig-42.png){width=43%}

Lógica: rota *op*~1~, *op*~2~ lugares a la izquierda.

**Ej: ROR Al,1**

![](img/X86_0_Microprocesador_8086/nx860-p017-fig-43.png){width=53%}

![](img/X86_0_Microprocesador_8086/nx860-p017-fig-44.png){width=54%}

Descripción: Rota a la derecha los bits de *op*~1~ el numero de bits especificado por *op*~2~ Si el nro. de bits a desplazar es 1, se puede especificar directamente. Si es mayor que 1 debe cargarse en CL. CF contiene luego de la ejecución el ultimo bit de *op*~1~ en ser desplazado "fuera" de la representación. OF contiene el xor del CF con el bit menos significativo del resultado. Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| X | - | - | - | - | - | - | - | X |

Arquitectura de Computadores 16 Facultad de Ingeniería

<!-- Nota X86-0, p. 18 -->

![](img/X86_0_Microprocesador_8086/nx860-p018-fig-45.png){width=46%}

Descripción: Transfiere un byte o una palabra desde el operando fuente al operando destino. Ambos operandos deben ser del mismo tipo (byte o palabra). El contenido especificado por el elemento fuente se copia sobre el elemento destino, quedando inalterado el elemento fuente. Atención: **No se puede mover memoria a memoria.** Banderas:

![](img/X86_0_Microprocesador_8086/nx860-p018-fig-46.png){width=47%}

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

![](img/X86_0_Microprocesador_8086/nx860-p018-fig-47.png){width=42%}

Lógica:

![](img/X86_0_Microprocesador_8086/nx860-p018-fig-48.png){width=22%}

Descripción: Transfiere un byte o una palabra de una puerta de entrada del procesador al registro Al o Ax, respectivamente. El nro. de la puerta se puede especificar mediante:

- Un valor fijo (de o a 255).

- Un valor variable, el contenido en el registro Dx (de 0 a 65535), pudiéndose acceder a 64K puertas de entrada.

Banderas:

![](img/X86_0_Microprocesador_8086/nx860-p018-fig-49.png){width=47%}

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

Arquitectura de Computadores 17 Facultad de Ingeniería

<!-- Nota X86-0, p. 19 -->

![](img/X86_0_Microprocesador_8086/nx860-p019-fig-50.png){width=43%}

Lógica:

![](img/X86_0_Microprocesador_8086/nx860-p019-fig-51.png){width=22%}

Descripción: Transfiere un byte o una palabra desde el registro Al o Ax a una puerta de salida del procesador El nro. de la puerta se puede especificar mediante:

- Un valor fijo (de o a 255).

- Un valor variable, el contenido en el registro Dx ( de 0 a 65535), pudiéndose acceder a 64K puertas de salida.

Banderas:

![](img/X86_0_Microprocesador_8086/nx860-p019-fig-52.png){width=47%}

Arquitectura de Computadores 18 Facultad de Ingeniería

<!-- Nota X86-0, p. 20 -->

![](img/X86_0_Microprocesador_8086/nx860-p020-fig-53.png){width=30%}

Descripción: Borra la bandera de acarreo (CF) sin afectar a ninguna otra bandera. Banderas:

![](img/X86_0_Microprocesador_8086/nx860-p020-fig-54.png){width=47%}

![](img/X86_0_Microprocesador_8086/nx860-p020-fig-55.png){width=25%}

| Formato: | STC |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Lógica: | CF := 1 |   |   |   |   |   |   |   |   |
| Descripción: | Pone en | 1 la bandera de acarreo |   |   |   | (CF) sin afectar a ninguna otra bandera. |   |   |   |
| Banderas: |   |   |   |   |   |   |   |   |   |
|   | OF DF | IF | TF | SF | ZF | AF | PF | CF |   |
|   | - - | - | - | - | - | - | - | 1 |   |

![](img/X86_0_Microprocesador_8086/nx860-p020-fig-56.png){width=61%}

Descripción: Borra la bandera de activación de interrupciones (IF) y desactiva las interrupciones enmascarables (las que aparecen sobre la linea INTR del procesador).

- Las interrupciones enmascarables se pueden activar o desactivar.

- Las interrupciones no enmascarables (las que aparecen sobre la linea NMI) no se pueden desactivar.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | 0 | - | - | - | - | - | - |

Arquitectura de Computadores 19 Facultad de Ingeniería

<!-- Nota X86-0, p. 21 -->

![](img/X86_0_Microprocesador_8086/nx860-p021-fig-57.png){width=25%}

Descripción: Pone en 1 la bandera de activación de interrupciones (IF) y activa las interrupciones enmascarables (las que aparecen sobre la linea INTR del procesador) Una interrupción pendiente no será reconocida hasta que no se haya ejecutado la instrucción que sigue a STI. Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | 1 | - | - | - | - | - | - |

Arquitectura de Computadores 20 Facultad de Ingeniería

<!-- Nota X86-0, p. 22 -->

**BIFURCACIÓN INCONDICIONAL**

![](img/X86_0_Microprocesador_8086/nx860-p022-fig-58.png){width=37%}

Lógica:

![](img/X86_0_Microprocesador_8086/nx860-p022-fig-59.png){width=25%}

Descripción: Modifica el flujo de control, cambiando el puntero de programa (CS:IP) a la dirección indicada por *op*~1~, guardando previamente en la pila la dirección de la instrucción siguiente, para volver a esta instrucción una vez ejecutado el procedimiento. El procedimiento llamado puede estar:

- Dentro del mismo segmento (llamada NEAR). En este caso, se almacena en la pila el desplazamiento de la instrucción siguiente.

- En otro segmento (llamada FAR). En este caso se almacena en la pila primero el segmento y segundo el desplazamiento de la instrucción siguiente.

La llamada puede ser a su vez:

- Directa, es decir ^op^^1^ es el valor a asignar a el puntero de instrucción. Se supone siempre un salto NEAR a menos que se indique lo contrario. Indirecta, es decir ^op^^1^ contiene la dirección de memoria donde se

- encuentra el valor a asignar al puntero de instrucción. Si se utiliza WORD PTR, el contenido es la nueva dirección o desplazamiento. Si en cambio se utiliza DWORD PTR la primera palabra contiene el desplazamiento y la segunda el segmento. De esta forma se pueden hacer llamadas NEAR o FAR, respectivamente.

Banderas:

![](img/X86_0_Microprocesador_8086/nx860-p022-fig-60.png){width=47%}

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

Arquitectura de Computadores 21 Facultad de Ingeniería

<!-- Nota X86-0, p. 23 -->

![](img/X86_0_Microprocesador_8086/nx860-p023-fig-61.png){width=38%}

Lógica:

![](img/X86_0_Microprocesador_8086/nx860-p023-fig-62.png){width=25%}

Descripción: Igual al CALL sin guardar la dirección de retorno en el stack:

Banderas:

![](img/X86_0_Microprocesador_8086/nx860-p023-fig-63.png){width=47%}

**RET**

Formato: RET

Lógica:

![](img/X86_0_Microprocesador_8086/nx860-p023-fig-64.png){width=20%}

Descripción: Retorna de un procedimiento invocado por un CALL, utilizando como dirección de retorno el valor almacenado en el tope del stack. El ensamblador genera un RET distinto según el procedimiento sea NEAR o FAR:

- SI es NEAR se asume que en el tope del STACK contiene el nuevo valor de IP.

- SI es FAR se asume que en el tope del STACK contiene el nuevo valor de IP y luego esta el nuevo valor de CS.

Banderas:

![](img/X86_0_Microprocesador_8086/nx860-p023-fig-65.png){width=47%}

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

Arquitectura de Computadores 22 Facultad de Ingeniería

<!-- Nota X86-0, p. 24 -->

**BIFURCACIÓN CONDICIONAL**

Este conjunto de instrucciones se utilizan para efectuar un salto CONDICIONAL a una dirección de memoria ubicada en el segmento CS a una distancia menor a 128 bytes de la instrucción actual. Todas verifican cierta condición que deben cumplir algunos bits del registro de flags para realizar la transferencia de control. Si dicha condición no se cumple entonces el salto no se

![](img/X86_0_Microprocesador_8086/nx860-p024-fig-66.png){width=59%}

*op*~1~

JNBE (Jump Not Below or Equal)

Tipo Args: (d)

Lógica:

![](img/X86_0_Microprocesador_8086/nx860-p024-fig-67.png){width=22%}

Descripción: Transfiere el control a la instrucción (IP + *op*~1~) si se cumple la condición CF=0 y ZF=0. El desplazamiento es un valor con signo de 8 bits, es decir esta comprendido entre -128 y 127. Ej:

![](img/X86_0_Microprocesador_8086/nx860-p024-fig-68.png){width=33%}

Banderas:

![](img/X86_0_Microprocesador_8086/nx860-p024-fig-69.png){width=47%}

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

Arquitectura de Computadores 23 Facultad de Ingeniería

<!-- Nota X86-0, p. 25 -->

![](img/X86_0_Microprocesador_8086/nx860-p025-fig-70.png){width=40%}

Lógica:

![](img/X86_0_Microprocesador_8086/nx860-p025-fig-71.png){width=22%}

Descripción: Transfiere el control a la instrucción (IP + *op*~1~) si se cumple la condición CF=1 . El desplazamiento es un valor con signo de 8 bits, es decir esta comprendido entre -128 y 127. Ej: CMP a,b ; comparar a y b JC DIR. ; saltar a DIR si a \< b ; sin considerar signo Banderas:

![](img/X86_0_Microprocesador_8086/nx860-p025-fig-72.png){width=47%}

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

**JNB / JAE / JNC (no considera signo)**

![](img/X86_0_Microprocesador_8086/nx860-p025-fig-73.png){width=26%}

Lógica:

![](img/X86_0_Microprocesador_8086/nx860-p025-fig-74.png){width=22%}

Descripción: Transfiere el control a la instrucción (IP + *op*~1~) si se cumple la condición CF=0 . El desplazamiento es un valor con signo de 8 bits, es decir esta comprendido entre -128 y 127. Ej:

![](img/X86_0_Microprocesador_8086/nx860-p025-fig-75.png){width=33%}

Banderas:

![](img/X86_0_Microprocesador_8086/nx860-p025-fig-76.png){width=47%}

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

Arquitectura de Computadores 24 Facultad de Ingeniería

<!-- Nota X86-0, p. 26 -->

![](img/X86_0_Microprocesador_8086/nx860-p026-fig-77.png){width=34%}

Lógica:

![](img/X86_0_Microprocesador_8086/nx860-p026-fig-78.png){width=22%}

Descripción: Transfiere el control a la instrucción (IP + *op*~1~) si se cumple la condición CF=1 o ZF=1. El desplazamiento es un valor con signo de 8 bits, es decir esta comprendido entre -128 y 127. Ej:

![](img/X86_0_Microprocesador_8086/nx860-p026-fig-79.png){width=33%}

Banderas:

![](img/X86_0_Microprocesador_8086/nx860-p026-fig-80.png){width=47%}

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

![](img/X86_0_Microprocesador_8086/nx860-p026-fig-81.png){width=30%}

Lógica:

![](img/X86_0_Microprocesador_8086/nx860-p026-fig-82.png){width=22%}

Descripción: Transfiere el control a la instrucción (IP + *op*~1~) si se cumple la condición ZF=1 . El desplazamiento es un valor con signo de 8 bits, es decir esta comprendido entre -128 y 127. Ej: CMP a,b ; comparar a y b JC DIR. ; saltar a DIR si a = b Banderas:

![](img/X86_0_Microprocesador_8086/nx860-p026-fig-83.png){width=47%}

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

Arquitectura de Computadores 25 Facultad de Ingeniería

<!-- Nota X86-0, p. 27 -->

![](img/X86_0_Microprocesador_8086/nx860-p027-fig-84.png){width=30%}

Lógica:

![](img/X86_0_Microprocesador_8086/nx860-p027-fig-85.png){width=22%}

Descripción: Transfiere el control a la instrucción (IP + *op*~1~) si se cumple la condición ZF=0 y SF=OF . El desplazamiento es un valor con signo de 8 bits, es decir esta comprendido entre -128 y 127. Ej:

![](img/X86_0_Microprocesador_8086/nx860-p027-fig-86.png){width=34%}

Banderas:

![](img/X86_0_Microprocesador_8086/nx860-p027-fig-87.png){width=47%}

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

![](img/X86_0_Microprocesador_8086/nx860-p027-fig-88.png){width=30%}

Lógica:

![](img/X86_0_Microprocesador_8086/nx860-p027-fig-89.png){width=22%}

Descripción: Transfiere el control a la instrucción (IP + *op*~1~) si se cumple la condición ZF=1 y SF≠OF . El desplazamiento es un valor con signo de 8 bits, es decir esta comprendido entre -128 y 127. Ej:

![](img/X86_0_Microprocesador_8086/nx860-p027-fig-90.png){width=34%}

Banderas:

![](img/X86_0_Microprocesador_8086/nx860-p027-fig-91.png){width=47%}

Arquitectura de Computadores 26 Facultad de Ingeniería

<!-- Nota X86-0, p. 28 -->

![](img/X86_0_Microprocesador_8086/nx860-p028-fig-92.png){width=30%}

Lógica:

![](img/X86_0_Microprocesador_8086/nx860-p028-fig-93.png){width=22%}

Descripción: Transfiere el control a la instrucción (IP + *op*~1~) si se cumple la condición ZF=0 . El desplazamiento es un valor con signo de 8 bits, es decir esta comprendido entre -128 y 127. Ej: CMP a,b ; comparar a y b JNE DIR. ; saltar a DIR si a ≠ b Banderas:

![](img/X86_0_Microprocesador_8086/nx860-p028-fig-94.png){width=47%}

![](img/X86_0_Microprocesador_8086/nx860-p028-fig-95.png){width=30%}

Lógica:

![](img/X86_0_Microprocesador_8086/nx860-p028-fig-96.png){width=22%}

Descripción: Transfiere el control a la instrucción (IP + *op*~1~) si se cumple la condición OF=0 . El desplazamiento es un valor con signo de 8 bits, es decir esta comprendido entre -128 y 127. Ej: ADD a,b ; a=a+b JNO DIR. ; saltar a DIR si no hubo overflow Banderas:

![](img/X86_0_Microprocesador_8086/nx860-p028-fig-97.png){width=47%}

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

Arquitectura de Computadores 27 Facultad de Ingeniería

<!-- Nota X86-0, p. 29 -->

![](img/X86_0_Microprocesador_8086/nx860-p029-fig-98.png){width=30%}

Lógica:

![](img/X86_0_Microprocesador_8086/nx860-p029-fig-99.png){width=22%}

Descripción: Transfiere el control a la instrucción (IP + *op*~1~) si se cumple la condición SF=0 . El desplazamiento es un valor con signo de 8 bits, es decir esta comprendido entre -128 y 127. Ej: CMP a,b ; comparar a y b JNS DIR. ; saltar a DIR si a ≥ b Banderas:

![](img/X86_0_Microprocesador_8086/nx860-p029-fig-100.png){width=47%}

![](img/X86_0_Microprocesador_8086/nx860-p029-fig-101.png){width=30%}

Lógica:

![](img/X86_0_Microprocesador_8086/nx860-p029-fig-102.png){width=22%}

Descripción: Transfiere el control a la instrucción (IP + *op*~1~) si se cumple la condición OF=1. El desplazamiento es un valor con signo de 8 bits, es decir esta comprendido entre -128 y 127. Ej:

|   | ADD a,b |   |   | ; a=a+b |   |   |   |
|---|---|---|---|---|---|---|---|
|   | JO | DIR. |   | ; saltar a DIR si hubo overflow |   |   |   |
| OF | DF | IF | TF | SF ZF | AF | PF | CF |
| - | - | - | - | - - | - | - | - |

Banderas:

Arquitectura de Computadores 28 Facultad de Ingeniería

<!-- Nota X86-0, p. 30 -->

![](img/X86_0_Microprocesador_8086/nx860-p030-fig-103.png){width=30%}

Lógica:

![](img/X86_0_Microprocesador_8086/nx860-p030-fig-104.png){width=22%}

Descripción: Transfiere el control a la instrucción (IP + *op*~1~) si se cumple la condición SF=0 . El desplazamiento es un valor con signo de 8 bits, es decir esta comprendido entre -128 y 127. Ej: CMP a,b ; comparar a y b JNS DIR. ; saltar a DIR si a \< b Banderas:

![](img/X86_0_Microprocesador_8086/nx860-p030-fig-105.png){width=47%}

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

Arquitectura de Computadores 29 Facultad de Ingeniería

<!-- Nota X86-0, p. 31 -->

**MANEJO DE STACK**

El stack del 8086 está implementado utilizando fundamentalmente las operaciones PUSH y POP conjuntamente con los registros SS y SP. El tope del stack está apuntado por SS:SP y las operaciones PUSH y POP los actualizan de forma de obtener la semántica de stack como veremos más adelante.

![](img/X86_0_Microprocesador_8086/nx860-p031-fig-106.png){width=32%}

Lógica:

SP=SP-2

MOV SS:\[SP\],*op*~1~

Descripción: Decrementa el puntero del stack, SP y transfiere la palabra especificada por *op*~1~ a la dirección SS:SP Banderas:

![](img/X86_0_Microprocesador_8086/nx860-p031-fig-107.png){width=47%}

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

![](img/X86_0_Microprocesador_8086/nx860-p031-fig-108.png){width=32%}

Lógica:

MOV *op*~1~,SS:\[SP\]

SP=SP+2

Descripción: Transfiere la palabra en tope del stack al operando *op*~1~ y luego incrementa el puntero del stack, SP. Banderas:

![](img/X86_0_Microprocesador_8086/nx860-p031-fig-109.png){width=47%}

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

**PUSHF**

Formato: PUSHF

Lógica:

SP=SP-2

MOV SS:\[SP\],FLAGS

Descripción: Coloca el registro de flags en al tope del stack.

Banderas:

![](img/X86_0_Microprocesador_8086/nx860-p031-fig-110.png){width=47%}

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

Arquitectura de Computadores 30 Facultad de Ingeniería

<!-- Nota X86-0, p. 32 -->

**POPF**

Formato: POPF

Lógica:

SP=SP-2

MOV FLAGS, SS:\[SP\]

Descripción: Restaura los registros de flags desde el tope del stack.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| X | X | X | X | X | X | X | X | X |

Arquitectura de Computadores 31 Facultad de Ingeniería

<!-- Nota X86-0, p. 33 -->

**INTERRUPCIONES**

La tabla de interrupciones del 8086 se encuentra en la dirección absoluta 0 y ocupa el primer kilobyte de memoria. Dicha tabla posee 256 entradas de 4 bytes cada una. La entrada i-ésima de esta tabla posee la dirección de memoria del manejador de la interrupción i. Los primeros 2 bytes corresponden al offset del manejador y los últimos 2 corresponden al segmento del mismo.

![](img/X86_0_Microprocesador_8086/nx860-p033-fig-111.png){width=30%}

| Formato: | INT | op 1 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Tipo Args: |   | (i) |   |   |   |   |   |   |
| Lógica: | PUSHF IF=0 TF=0 |   |   |   |   |   |   |   |
|   | CALL FAR tabla\_int( |   |   | op ) 1 |   |   |   |   |
| Descripción: | Genera una interrupción software |   |   |   |   | tipo op . 1 |   |   |
| Banderas: |   |   |   |   |   |   |   |   |
|   | OF DF | IF | TF | SF | ZF | AF | PF | CF |
|   | - - | x | x | - | - | - | - | - |

![](img/X86_0_Microprocesador_8086/nx860-p033-fig-112.png){width=61%}

Lógica:

RET

POPF

Descripción: Retorna de una interrupción. Funciona en forma equivalente al RET utilizado para retornar de una llamada CALL con la diferencia que esta instrucción restaura las flags del stack antes de retornar. Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| X | x | x | x | x | x | x | x | x |

Arquitectura de Computadores 32 Facultad de Ingeniería

