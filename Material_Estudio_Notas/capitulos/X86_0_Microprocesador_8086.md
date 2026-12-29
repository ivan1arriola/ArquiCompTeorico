# Microprocesador 8086 (notas de curso 2011) {#nota-x86-0}

<!-- Fuente: Material_Curso/Temario/11_Arquitectura_Intel_x86/Notas_8086_Microprocesador_General_2011_v2.2.pdf -->

<!-- Nota X86-0, p. 1 (portada) -->

::: portada
**MICROPOCESADOR 8086**

**NOTAS DE CURSO**

(Versión 2.2)

:::

<!-- Nota X86-0, p. 2 -->

![](img/X86_0_Microprocesador_8086/nx860-p002-fig-01.png){width=100%}

<!-- Nota X86-0, p. 3 -->

## DIRECCIONAMIENTO DE MEMORIA

Los registros del 8086 son de 16 bits, por lo tanto el número de direcciones posibles a direccionar con 1 solo registro es: = = 16 2 65536 10000 10 16 lo cual representa un total de 64 Kbytes y los valores de direcciones se encuentran en el rango de 0 a FFFF. Para superar este límite se utilizan 2 registros para direccionar memoria: Uno de SEGMENTO y otro de DESPLAZAMIENTO (offset) dentro del segmento. La notación utilizada para una dirección segmentada es: SEGMENTO:DESPLAZAMIENTO La relación entre la dirección de memoria real y la dirección segmentada es: DIR = SEGMENTO \* 16 + DESPLAZAMIENTO Al multiplicar por 16 se obtienen 4 bits más con lo que ahora se tiene: = = 20 2 1048576 100000 10 16 con lo cual tenemos un total de 1024Kb = 1Mb de memoria direccionable. Los valores para las direcciones reales se encuentran en el rango 0 a FFFFFh. Es importante hacer notar que una misma dirección de memoria puede ser direccionada con distintos valores de segmento y desplazamiento Ej: 100:50 = 105:0 =0:1050, trabajando en base 16.

<!-- Nota X86-0, p. 4 -->

## MODOS DE DIRECCIONAMIENTO

Se entiende por modos de direccionamiento a las diferentes formas que pueden tomar los parámetros de las instrucciones del procesador. Diferentes autores clasifican en forma distinta los modos de direccionamiento del 8086. Nosotros distinguiremos fundamentalmente cuatro modos diferentes:

### REGISTRO

Un parámetro que direcciona a un registro está utilizando el modo de direccionamiento REGISTRO. Ej: MOV Ax,Bx En este ejemplo los dos parámetros direccionan un registro.

**VALOR o INMEDIATO**

El modo de direccionamiento INMEDIATO es utilizado cuando se hace referencia a un valor constante. Este se codifica junto con la instrucción. Es decir dicho parámetro representa a su valor y no a una dirección de memoria o un registro que lo contiene. Ej: MOV Ax,500 En este ejemplo el número 500 es un parámetro inmediato.

### DIRECTO

Se utiliza el modo directo cuando se referencia a una dirección de memoria y la misma esta codificada junto con la instrucción. Ej: MOV Al,\[127\] En este ejemplo el desplazamiento de la dirección de memoria se codifica junto con la instrucción y el segmento se asume a DS. Si MEMORIA es un array de bytes que representa a la memoria la instrucción anterior se puede poner como: Al := MEMORIA\[ DS:127 \]

### INDIRECTO

Se utiliza el modo directo cuando se referencia a una dirección de memoria a través de uno o varios registros Ej: MOV Al,\[Bx\] Aquí el offset de la dirección de memoria está contenido en el registro Bx y al igual que el caso anterior como no se especifica el segmento se asume DS. Si MEMORIA es un array de bytes que representa a la memoria la instrucción anterior se puede poner como: Al := MEMORIA\[ DS:Bx \] La especificación completa de las expresiones que van dentro de los paréntesis rectos es:

**{ Bx \| Bp } \[ + { Si \| Di } \] \[ + desplazamiento \] \|**

**{ Si \| Di } \[ + desplazamiento \] \|**

**desplazamiento**

<!-- Nota X86-0, p. 5 -->

Donde la expresión entre {} es obligatoria, la expresión entre \[\] es opcional y el signo \| implica opción entre dos expresiones. Fuera del paréntesis recto se puede indicar cual es el registro de segmento usado para completar la dirección de memoria. En caso que este no se especifique siempre se asume uno por defecto. Ejemplos:

![](img/X86_0_Microprocesador_8086/nx860-p005-fig-02.png){width=21%}

En la Tabla 1 se indican las combinaciones posibles entre registros índice y los segmentos así como las asignaciones por defecto. **Tabla 1.Combinación entre registros de segmento e indices.**

|   | CS | SS | DS | ES |
|---|---|---|---|---|
| IP | Si |   |   |   |
| SP |   | si |   |   |
| BP | Prefijo | por defecto | prefijo | prefijo |
| BX | Prefijo | prefijo | por defecto | prefijo |
| SI | Prefijo | prefijo | por defecto | prefijo |
| DI | Prefijo | prefijo | por defecto | por defecto (cadenas) |

<!-- Nota X86-0, p. 6 -->

## INSTRUCCIONES

Para describir a cada una de las instrucciones usaremos el siguiente formato:

#### CÓDIGO

Formato: CÓDIGO *op*~1~, *op*~2~

Tipo Args: Se indica qué forma puede tomar cada parámetro poniendo debajo del mismo una lista de códigos entre paréntesis que definimos así:

A dirección absoluta inmediata ( 4 bytes )

a dirección absoluta inmediata ( 2 bytes )

i operando inmediato ( 1 o 2 bytes )

d desplazamiento inmediato ( 1 byte )

r registro de uso general ( 8 o 16 bits )

R registro de uso general ( 16 bits )

m palabra de memoria ( 1 o 2 bytes )

M palabra de memoria ( 2 bytes )

W doble palabra de memoria ( 4 bytes )

CL el nombre de un registro en particular

![](img/X86_0_Microprocesador_8086/nx860-p006-fig-03.png){width=84%}

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| X | - | - | - | ? | X | X | X | X |

En la tabla de Banderas se indica cómo afecta a las flags del procesador la ejecución de la instrucción, usando el siguiente código: → X afecta siempre el valor de la flag colocando el valor apropiado según corresponda. → ? el valor de la flag luego de la ejecución de la instrucción es indeterminado → - la ejecución de la instrucción no afecta el valor de flag

<!-- Nota X86-0, p. 7 -->

![](img/X86_0_Microprocesador_8086/nx860-p007-fig-04.png){width=91%}

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| X | - | - | - | X | X | X | X | X |

![](img/X86_0_Microprocesador_8086/nx860-p007-fig-05.png){width=88%}

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| X | - | - | - | X | X | X | X | X |

![](img/X86_0_Microprocesador_8086/nx860-p007-fig-06.png){width=88%}

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| X | - | - | - | X | X | X | X | X |

![](img/X86_0_Microprocesador_8086/nx860-p007-fig-07.png){width=88%}

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| X | - | - | - | X | X | X | X | X |

<!-- Nota X86-0, p. 8 -->

![](img/X86_0_Microprocesador_8086/nx860-p008-fig-08.png){width=31%}

![](img/X86_0_Microprocesador_8086/nx860-p008-fig-09.png){width=84%}

En caso que ^op^ sea de tipo byte ls resultado se almacena en **Ax** si es de tipo palabra se almacena en el par de registros **Ax**, **Dx** colocando la parte más significativa en **Dx**. Banderas:

![](img/X86_0_Microprocesador_8086/nx860-p008-fig-10.png){width=47%}

<!-- Nota X86-0, p. 9 -->

![](img/X86_0_Microprocesador_8086/nx860-p009-fig-11.png){width=31%}

![](img/X86_0_Microprocesador_8086/nx860-p009-fig-12.png){width=84%}

Si el cociente es mayor que el número máximo representable (FFh o FFFFh según sea el caso), el resultado queda indefinido y se genera una interrupción tipo 0. Banderas

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| ? | - | - | - | ? | ? | ? | ? | ? |

<!-- Nota X86-0, p. 10 -->

![](img/X86_0_Microprocesador_8086/nx860-p010-fig-13.png){width=31%}

![](img/X86_0_Microprocesador_8086/nx860-p010-fig-14.png){width=84%}

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| X | - | - | - | X | X | X | X | X |

#### CBW

Formato: CBW

![](img/X86_0_Microprocesador_8086/nx860-p010-fig-15.png){width=84%}

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

![](img/X86_0_Microprocesador_8086/nx860-p010-fig-16.png){width=88%}

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| X | - | - | - | X | X | X | X | - |

<!-- Nota X86-0, p. 11 -->

#### DEC

| Formato: | DEC |   | op |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Tipo Args: |   |   | ( r,m) |   |   |   |   |   |   |
| Lógica: | op | = op | −1 |   |   |   |   |   |   |
| Descripción: | Decrementa el |   |   | operando destino. |   |   |   |   |   |
| Banderas: |   |   |   |   |   |   |   |   |   |
|   | OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|   | X | - | - | - | X | X | X | X | - |

<!-- Nota X86-0, p. 12 -->

![](img/X86_0_Microprocesador_8086/nx860-p012-fig-17.png){width=46%}

![](img/X86_0_Microprocesador_8086/nx860-p012-fig-18.png){width=84%}

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| 0 | - | - | - | X | X | ? | X | 0 |

![](img/X86_0_Microprocesador_8086/nx860-p012-fig-19.png){width=42%}

![](img/X86_0_Microprocesador_8086/nx860-p012-fig-20.png){width=84%}

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| 0 | - | - | - | X | X | ? | X | 0 |

![](img/X86_0_Microprocesador_8086/nx860-p012-fig-21.png){width=42%}

![](img/X86_0_Microprocesador_8086/nx860-p012-fig-22.png){width=84%}

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| 0 | - | - | - | X | X | ? | X | 0 |

<!-- Nota X86-0, p. 13 -->

![](img/X86_0_Microprocesador_8086/nx860-p013-fig-23.png){width=88%}

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

![](img/X86_0_Microprocesador_8086/nx860-p013-fig-24.png){width=88%}

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| X | - | - | - | X | X | X | X | X |

<!-- Nota X86-0, p. 14 -->

![](img/X86_0_Microprocesador_8086/nx860-p014-fig-25.png){width=46%}

![](img/X86_0_Microprocesador_8086/nx860-p014-fig-26.png){width=84%}

Si el nro. de bits a desplazar es 1, se puede especificar directamente. Si es mayor que 1 debe cargarse en CL. CF contiene luego de la ejecución el ultimo bit de *op*~1~ en ser desplazado "fuera" de la representación. Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| X | - | - | - | X | X | ? | X | X |

<!-- Nota X86-0, p. 15 -->

![](img/X86_0_Microprocesador_8086/nx860-p015-fig-27.png){width=48%}

![](img/X86_0_Microprocesador_8086/nx860-p015-fig-28.png){width=84%}

Si el nro. de bits a desplazar es 1, se puede especificar directamente. Si es mayor que 1 debe cargarse en CL. CF contiene luego de la ejecución el ultimo bit de *op*~1~ en ser desplazado "fuera" de la representación. Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| X | - | - | - | X | X | ? | X | X |

![](img/X86_0_Microprocesador_8086/nx860-p015-fig-29.png){width=60%}

![](img/X86_0_Microprocesador_8086/nx860-p015-fig-30.png){width=84%}

Si el nro. de bits a desplazar es 1, se puede especificar directamente. Si es mayor que 1 debe cargarse en CL. CF contiene luego de la ejecución el ultimo bit de *op*~1~ en ser desplazado "fuera" de la representación. Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| X | - | - | - | X | X | ? | X | X |

<!-- Nota X86-0, p. 16 -->

![](img/X86_0_Microprocesador_8086/nx860-p016-fig-31.png){width=43%}

![](img/X86_0_Microprocesador_8086/nx860-p016-fig-32.png){width=84%}

Si el nro. de bits a desplazar es 1, se puede especificar directamente. Si es mayor que 1 debe cargarse en CL. CF contiene luego de la ejecución el ultimo bit de *op*~1~ en ser desplazado "fuera" de la representación. OF contiene el xor del CF con el bit más significativo del resultado. Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| X | - | - | - | - | - | - | - | X |

<!-- Nota X86-0, p. 17 -->

![](img/X86_0_Microprocesador_8086/nx860-p017-fig-33.png){width=43%}

![](img/X86_0_Microprocesador_8086/nx860-p017-fig-34.png){width=84%}

Si el nro. de bits a desplazar es 1, se puede especificar directamente. Si es mayor que 1 debe cargarse en CL. CF contiene luego de la ejecución el ultimo bit de *op*~1~ en ser desplazado "fuera" de la representación. OF contiene el xor del CF con el bit menos significativo del resultado. Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| X | - | - | - | - | - | - | - | X |

<!-- Nota X86-0, p. 18 -->

![](img/X86_0_Microprocesador_8086/nx860-p018-fig-35.png){width=91%}

Atención: **No se puede mover memoria a memoria.**

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

![](img/X86_0_Microprocesador_8086/nx860-p018-fig-36.png){width=88%}

El nro. de la puerta se puede especificar mediante:

- Un valor fijo (de o a 255).

- Un valor variable, el contenido en el registro Dx (de 0 a 65535), pudiéndose acceder a 64K puertas de entrada.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

<!-- Nota X86-0, p. 19 -->

![](img/X86_0_Microprocesador_8086/nx860-p019-fig-37.png){width=43%}

![](img/X86_0_Microprocesador_8086/nx860-p019-fig-38.png){width=84%}

El nro. de la puerta se puede especificar mediante:

- Un valor fijo (de o a 255).

- Un valor variable, el contenido en el registro Dx ( de 0 a 65535), pudiéndose acceder a 64K puertas de salida.

Banderas:

![](img/X86_0_Microprocesador_8086/nx860-p019-fig-39.png){width=47%}

<!-- Nota X86-0, p. 20 -->

![](img/X86_0_Microprocesador_8086/nx860-p020-fig-40.png){width=91%}

Banderas:

![](img/X86_0_Microprocesador_8086/nx860-p020-fig-41.png){width=47%}

#### STC

| Formato: | STC |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Lógica: | CF := 1 |   |   |   |   |   |   |   |   |
| Descripción: | Pone en | 1 la bandera de acarreo |   |   |   | (CF) sin afectar a ninguna otra bandera. |   |   |   |
| Banderas: |   |   |   |   |   |   |   |   |   |
|   | OF DF | IF | TF | SF | ZF | AF | PF | CF |   |
|   | - - | - | - | - | - | - | - | 1 |   |

![](img/X86_0_Microprocesador_8086/nx860-p020-fig-42.png){width=88%}

- Las interrupciones enmascarables se pueden activar o desactivar.

- Las interrupciones no enmascarables (las que aparecen sobre la linea NMI) no se pueden desactivar.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | 0 | - | - | - | - | - | - |

<!-- Nota X86-0, p. 21 -->

![](img/X86_0_Microprocesador_8086/nx860-p021-fig-43.png){width=88%}

Una interrupción pendiente no será reconocida hasta que no se haya ejecutado la instrucción que sigue a STI. Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | 1 | - | - | - | - | - | - |

<!-- Nota X86-0, p. 22 -->

### BIFURCACIÓN INCONDICIONAL

![](img/X86_0_Microprocesador_8086/nx860-p022-fig-44.png){width=37%}

![](img/X86_0_Microprocesador_8086/nx860-p022-fig-45.png){width=84%}

El procedimiento llamado puede estar:

- Dentro del mismo segmento (llamada NEAR). En este caso, se almacena en la pila el desplazamiento de la instrucción siguiente.

- En otro segmento (llamada FAR). En este caso se almacena en la pila primero el segmento y segundo el desplazamiento de la instrucción siguiente.

La llamada puede ser a su vez:

- Directa, es decir ^op^^1^ es el valor a asignar a el puntero de instrucción. Se supone siempre un salto NEAR a menos que se indique lo contrario. Indirecta, es decir ^op^^1^ contiene la dirección de memoria donde se

- encuentra el valor a asignar al puntero de instrucción. Si se utiliza WORD PTR, el contenido es la nueva dirección o desplazamiento. Si en cambio se utiliza DWORD PTR la primera palabra contiene el desplazamiento y la segunda el segmento. De esta forma se pueden hacer llamadas NEAR o FAR, respectivamente.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

<!-- Nota X86-0, p. 23 -->

![](img/X86_0_Microprocesador_8086/nx860-p023-fig-46.png){width=38%}

![](img/X86_0_Microprocesador_8086/nx860-p023-fig-47.png){width=84%}

Banderas:

![](img/X86_0_Microprocesador_8086/nx860-p023-fig-48.png){width=47%}

#### RET

![](img/X86_0_Microprocesador_8086/nx860-p023-fig-49.png){width=84%}

Descripción: Retorna de un procedimiento invocado por un CALL, utilizando como dirección de retorno el valor almacenado en el tope del stack. El ensamblador genera un RET distinto según el procedimiento sea NEAR o FAR:

- SI es NEAR se asume que en el tope del STACK contiene el nuevo valor de IP.

- SI es FAR se asume que en el tope del STACK contiene el nuevo valor de IP y luego esta el nuevo valor de CS.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

<!-- Nota X86-0, p. 24 -->

### BIFURCACIÓN CONDICIONAL

Este conjunto de instrucciones se utilizan para efectuar un salto CONDICIONAL a una dirección de memoria ubicada en el segmento CS a una distancia menor a 128 bytes de la instrucción actual. Todas verifican cierta condición que deben cumplir algunos bits del registro de flags para realizar la transferencia de control. Si dicha condición no se cumple entonces el salto no se realiza.

**JA / JNBE (no considera signo)**

*op*~1~

Formato: JA (Jump Above)

*op*~1~

JNBE (Jump Not Below or Equal)

Tipo Args: (d)

![](img/X86_0_Microprocesador_8086/nx860-p024-fig-50.png){width=84%}

El desplazamiento es un valor con signo de 8 bits, es decir esta comprendido entre -128 y 127. Ej: CMP a,b ; comparar a y b JA DIR. ; saltar a DIR si a \> b ; sin considerar signo Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

<!-- Nota X86-0, p. 25 -->

**JB / JNAE / JC (no considera signo)**

![](img/X86_0_Microprocesador_8086/nx860-p025-fig-51.png){width=26%}

![](img/X86_0_Microprocesador_8086/nx860-p025-fig-52.png){width=84%}

El desplazamiento es un valor con signo de 8 bits, es decir esta comprendido entre -128 y 127. Ej: CMP a,b ; comparar a y b JC DIR. ; saltar a DIR si a \< b ; sin considerar signo Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

**JNB / JAE / JNC (no considera signo)**

![](img/X86_0_Microprocesador_8086/nx860-p025-fig-53.png){width=84%}

El desplazamiento es un valor con signo de 8 bits, es decir esta comprendido entre -128 y 127. Ej: CMP a,b ; comparar a y b JNB DIR. ; saltar a DIR si a ≥ b ; sin considerar signo Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

<!-- Nota X86-0, p. 26 -->

**JBE/JNA (no considera signo)**

![](img/X86_0_Microprocesador_8086/nx860-p026-fig-54.png){width=26%}

![](img/X86_0_Microprocesador_8086/nx860-p026-fig-55.png){width=84%}

El desplazamiento es un valor con signo de 8 bits, es decir esta comprendido entre -128 y 127. Ej: CMP a,b ; comparar a y b JNA DIR. ; saltar a DIR si a ≤ b ; sin considerar signo Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

![](img/X86_0_Microprocesador_8086/nx860-p026-fig-56.png){width=88%}

El desplazamiento es un valor con signo de 8 bits, es decir esta comprendido entre -128 y 127. Ej: CMP a,b ; comparar a y b JC DIR. ; saltar a DIR si a = b Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

<!-- Nota X86-0, p. 27 -->

**JG/JNLE (considera signo)**

![](img/X86_0_Microprocesador_8086/nx860-p027-fig-57.png){width=26%}

![](img/X86_0_Microprocesador_8086/nx860-p027-fig-58.png){width=84%}

El desplazamiento es un valor con signo de 8 bits, es decir esta comprendido entre -128 y 127. Ej: CMP a,b ; comparar a y b JG DIR. ; saltar a DIR si a \> b ; considerando el signo Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

**JNG/JLE (considera signo)**

![](img/X86_0_Microprocesador_8086/nx860-p027-fig-59.png){width=84%}

El desplazamiento es un valor con signo de 8 bits, es decir esta comprendido entre -128 y 127. Ej: CMP a,b ; comparar a y b JNG DIR. ; saltar a DIR si a ≤ b ; considerando el signo Banderas:

![](img/X86_0_Microprocesador_8086/nx860-p027-fig-60.png){width=47%}

<!-- Nota X86-0, p. 28 -->

![](img/X86_0_Microprocesador_8086/nx860-p028-fig-61.png){width=30%}

![](img/X86_0_Microprocesador_8086/nx860-p028-fig-62.png){width=84%}

El desplazamiento es un valor con signo de 8 bits, es decir esta comprendido entre -128 y 127. Ej: CMP a,b ; comparar a y b JNE DIR. ; saltar a DIR si a ≠ b Banderas:

![](img/X86_0_Microprocesador_8086/nx860-p028-fig-63.png){width=47%}

![](img/X86_0_Microprocesador_8086/nx860-p028-fig-64.png){width=88%}

El desplazamiento es un valor con signo de 8 bits, es decir esta comprendido entre -128 y 127. Ej: ADD a,b ; a=a+b JNO DIR. ; saltar a DIR si no hubo overflow Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

<!-- Nota X86-0, p. 29 -->

![](img/X86_0_Microprocesador_8086/nx860-p029-fig-65.png){width=30%}

![](img/X86_0_Microprocesador_8086/nx860-p029-fig-66.png){width=84%}

El desplazamiento es un valor con signo de 8 bits, es decir esta comprendido entre -128 y 127. Ej: CMP a,b ; comparar a y b JNS DIR. ; saltar a DIR si a ≥ b Banderas:

![](img/X86_0_Microprocesador_8086/nx860-p029-fig-67.png){width=47%}

![](img/X86_0_Microprocesador_8086/nx860-p029-fig-68.png){width=88%}

El desplazamiento es un valor con signo de 8 bits, es decir esta comprendido entre -128 y 127. Ej:

|   | ADD a,b |   |   | ; a=a+b |   |   |   |
|---|---|---|---|---|---|---|---|
|   | JO | DIR. |   | ; saltar a DIR si hubo overflow |   |   |   |
| OF | DF | IF | TF | SF ZF | AF | PF | CF |
| - | - | - | - | - - | - | - | - |

Banderas:

<!-- Nota X86-0, p. 30 -->

![](img/X86_0_Microprocesador_8086/nx860-p030-fig-69.png){width=30%}

![](img/X86_0_Microprocesador_8086/nx860-p030-fig-70.png){width=84%}

El desplazamiento es un valor con signo de 8 bits, es decir esta comprendido entre -128 y 127. Ej: CMP a,b ; comparar a y b JNS DIR. ; saltar a DIR si a \< b Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

<!-- Nota X86-0, p. 31 -->

### MANEJO DE STACK

El stack del 8086 está implementado utilizando fundamentalmente las operaciones PUSH y POP conjuntamente con los registros SS y SP. El tope del stack está apuntado por SS:SP y las operaciones PUSH y POP los actualizan de forma de obtener la semántica de stack como veremos más adelante.

![](img/X86_0_Microprocesador_8086/nx860-p031-fig-71.png){width=32%}

![](img/X86_0_Microprocesador_8086/nx860-p031-fig-72.png){width=84%}

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

![](img/X86_0_Microprocesador_8086/nx860-p031-fig-73.png){width=88%}

Descripción: Transfiere la palabra en tope del stack al operando *op*~1~ y luego incrementa el puntero del stack, SP. Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

#### PUSHF

![](img/X86_0_Microprocesador_8086/nx860-p031-fig-74.png){width=84%}

Descripción: Coloca el registro de flags en al tope del stack.

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - |

<!-- Nota X86-0, p. 32 -->

#### POPF

Formato: POPF

![](img/X86_0_Microprocesador_8086/nx860-p032-fig-75.png){width=84%}

Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| X | X | X | X | X | X | X | X | X |

<!-- Nota X86-0, p. 33 -->

### INTERRUPCIONES

La tabla de interrupciones del 8086 se encuentra en la dirección absoluta 0 y ocupa el primer kilobyte de memoria. Dicha tabla posee 256 entradas de 4 bytes cada una. La entrada i-ésima de esta tabla posee la dirección de memoria del manejador de la interrupción i. Los primeros 2 bytes corresponden al offset del manejador y los últimos 2 corresponden al segmento del mismo.

#### INT

| Formato: | INT | op 1 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Tipo Args: |   | (i) |   |   |   |   |   |   |
| Lógica: | PUSHF IF=0 TF=0 |   |   |   |   |   |   |   |
|   | CALL FAR tabla\_int( |   |   | op ) 1 |   |   |   |   |
| Descripción: | Genera una interrupción software |   |   |   |   | tipo op . 1 |   |   |
| Banderas: |   |   |   |   |   |   |   |   |
|   | OF DF | IF | TF | SF | ZF | AF | PF | CF |
|   | - - | x | x | - | - | - | - | - |

#### IRET

![](img/X86_0_Microprocesador_8086/nx860-p033-fig-76.png){width=84%}

Descripción: Retorna de una interrupción. Funciona en forma equivalente al RET utilizado para retornar de una llamada CALL con la diferencia que esta instrucción restaura las flags del stack antes de retornar. Banderas:

| OF | DF | IF | TF | SF | ZF | AF | PF | CF |
|---|---|---|---|---|---|---|---|---|
| X | x | x | x | x | x | x | x | x |

