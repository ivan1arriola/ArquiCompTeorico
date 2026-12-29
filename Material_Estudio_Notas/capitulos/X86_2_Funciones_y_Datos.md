# Intel 8086, parte 2: funciones y datos (2016) {#nota-x86-2}

<!-- Fuente: Material_Curso/Temario/11_Arquitectura_Intel_x86/Notas_8086_Parte2_Funciones_y_Datos_2016.pdf -->

<!-- Nota X86-2, p. 1 -->

![](img/X86_2_Funciones_y_Datos/nx862-p001-fig-01.png){width=100%}

Departamento de Arquitectura^1^

^1^Instituto de Computación Facultad de Ingeniería Universidad de la República

Arquitectura de Computadoras, 2016

<!-- Nota X86-2, p. 2 -->

#### Temas

![](img/X86_2_Funciones_y_Datos/nx862-p002-fig-02.png){width=6%}

1 Variables

![](img/X86_2_Funciones_y_Datos/nx862-p002-fig-03.png){width=6%}

2 Tipos de datos

- Tipos atómicos

- Tipos estructurados

- Tipos compuestos

![](img/X86_2_Funciones_y_Datos/nx862-p002-fig-04.png){width=6%}

3 Funciones

- Instrucciones y directivas

- Invocación

- Contexto de Ejecución

- Pasaje de Parámetros

![](img/X86_2_Funciones_y_Datos/nx862-p002-fig-05.png){width=6%}

Recursión

<!-- Nota X86-2, p. 3 -->

#### Introducción

Por definición, una variable es *un espacio en memoria con un* *nombre asignado*. En alto nivel todos conocemos el concepto de variable. En assembler, esto se mapea a posiciones de memoria con una etiqueta. El tipo de una variable de alto nivel se refleja en el tamaño que ocupan en memoria. Tampoco hay new o delete, son funciones de alto nivel.

<!-- Nota X86-2, p. 4 -->

#### Tipos en memoria

![](img/X86_2_Funciones_y_Datos/nx862-p004-fig-06.png){width=100%}

<!-- Nota X86-2, p. 5 -->

#### ¿Cómo se compila?

Las variables siempre tendrán una posición de memoria asignada. En base a su alcance, decidiremos si almacenarla en memoria, stack o un registro.

<!-- Nota X86-2, p. 6 -->

#### Alcance

Una variable con un alcance (*scope*) corto, podremos ubicarla únicamente en un registro. Una variable global, sí o sí debe tener un espacio en memoria principal. Veremos más sobre esto al ver funciones.

<!-- Nota X86-2, p. 7 -->

#### Programación bajo nivel

*Impasse* Hay ”malas prácticas”de programación en alto nivel que son **necesarias** en bajo nivel.

- while (true)

- Variables globales

- goto/jmp

Es importante tener en cuenta la diferencia de herramientas y objetivos!

<!-- Nota X86-2, p. 8 -->

#### Introducción

A pesar de que varios de los conceptos vertidos aquí son de alcance general, nos restringiremos a la arquitectura Intel 8086.

<!-- Nota X86-2, p. 9 -->

#### Tipos Básicos

- char (1 byte)

- short y unsigned short (2 bytes)

<!-- Nota X86-2, p. 10 -->

#### Punteros

Los punteros en Intel 8086 pueden ser:

- en el mismo segmento (2 bytes para el desplazamiento)

- en otro segmento (4 bytes, 2 desplazamiento y 2 segmento)

Usualmente trabajaremos con punteros en el mismo segemento.

<!-- Nota X86-2, p. 11 -->

#### Compilar Arreglos

Para compilar un arreglo en Intel, disponemos un elemento del arreglo a continuación del otro. Cada elemento del arreglo ocupa lo que ocupa el tipo de datos del arreglo.

<!-- Nota X86-2, p. 12 -->

#### Manipular arreglos

Sumar 10 elementos de un arreglo de enteros que comienza en

```
[BX]
```

![](img/X86_2_Funciones_y_Datos/nx862-p012-fig-07.png){width=100%}

<!-- Nota X86-2, p. 13 -->

#### Arreglo en memoria

![](img/X86_2_Funciones_y_Datos/nx862-p013-fig-08.png){width=100%}

<!-- Nota X86-2, p. 14 -->

#### Compilar Structs

Para compilar un struct en Intel, disponemos un elemento del struct continuación del otro en el orden que son declarados. El struct ocupa la suma de lo que ocupan sus elementos.

<!-- Nota X86-2, p. 15 -->

#### Manipular Structs

Acceso a los componentes de un struct ubicado en \[BX\]

```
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
```

<!-- Nota X86-2, p. 16 -->

#### Manipular Structs

Acceso a los componentes de un struct ubicado en \[BX\]

```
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
```

<!-- Nota X86-2, p. 17 -->

#### Struct en memoria

![](img/X86_2_Funciones_y_Datos/nx862-p017-fig-09.png){width=100%}

<!-- Nota X86-2, p. 18 -->

#### Compilar Tipos Compuestos

Nos referimos como tipos compuestos aquellos que utilizan más de un tipo estructurado en su definición. Para compilarlos, seguiremos las pautas planteadas para cada uno de los tipos, teniendo en cuenta únicamente que sus componentes no son tipos básicos.

<!-- Nota X86-2, p. 19 -->

#### Manipular Tipos Compuestos

Sumar 10 componentes enteros de un arreglo de structs que comienza en \[BX\]

```
typedef struct{
 char a;
 short x;
} ejemplo;
ejemplo arreglo[10];
; arreglo
 MOV SI, 0
 MOV AX, 0
 MOV CX, 0
                         evaluar:
                         CMP CX, 10
                         JE fin
                         ADD AX, [BX+SI+1]
                         ADD SI, 3 ; Tama~no elem
                         INC CX ; Posición
                         JMP evaluar
                        fin: ...
```

<!-- Nota X86-2, p. 20 -->

#### Ejemplo en memoria

![](img/X86_2_Funciones_y_Datos/nx862-p020-fig-10.png){width=100%}

<!-- Nota X86-2, p. 21 -->

#### Introducción

Como la mayoría de las arquitecturas, Intel 8086 incluye un mecanismo para implementar funciones y llamados. Difiere de un flujo condicional en cuanto a que se retorna luego de un llamado.

<!-- Nota X86-2, p. 22 -->

#### Llamado Funciones

¿Cómo es la secuencia de pasos en este programa?

![](img/X86_2_Funciones_y_Datos/nx862-p022-fig-11.png){width=100%}

<!-- Nota X86-2, p. 23 -->

#### Llamado Funciones

^1^Pasar parámetros 4 y 5

^2^Saltar a la función suma

^3^Ejecutar la función suma

^4^Pasar resultado a devolver

^5^Volver al punto de invocación

^6^Asignar a dato el resultado

^7^. . .

<!-- Nota X86-2, p. 24 -->

#### Pasaje de parámetros

Al llamar una función, es posible pasar los parámetros mediante dos formas:

^1^Por REGISTRO. Se cargan los parámetros en registros antes de hacer el llamado.

^2^Por STACK. Se hace PUSH de los parámetros antes de hacer el llamado.

El retorno del **resultado** es análogo. Veremos esto más adelante.

<!-- Nota X86-2, p. 25 -->

#### Stack

El mecanismo para el llamado de funciones en Intel es naturalmente **el stack**. Es la herramienta que provee la arquitectura para guardar el contexto del llamador (en particular, la posición actual).

<!-- Nota X86-2, p. 26 -->

#### Instrucciones

Las dos instrucciones para implementar llamados a funciones son:

^1^CALL: Realiza el llamado.

^2^RET: Devuelve el control al llamador.

<!-- Nota X86-2, p. 27 -->

#### CALL

CALL permite invocar una rutina definida mediante la directiva PROC. Para esto, sencillamente realiza el PUSH de la posición actual en la ejecución y salta a la etiqueta.

^1^PUSH IP

^2^JMP funcion

<!-- Nota X86-2, p. 28 -->

#### CALL FAR

Si para invocar la rutina se debe cambiar el valor de CS, el call modifica su comportamiento. Hace PUSH además del IP, del CS.

^1^PUSH CS

^2^PUSH IP

^3^JMP funcion (nuevo CS e IP)

<!-- Nota X86-2, p. 29 -->

#### RET

RET nos permite volver al punto anterior de ejecución. Para esto, toma del tope del stack la dirección de retorno y vuelve hacia allí.

^1^POP IP

Notar que el RET asume que lo que se encuentra en el tope del stack, es la dirección de retorno. Si es *otra cosa* el sistema tendrá un comportamiento desconocido. ¿Qué pasa si hay que retornar de un CALL FAR?

<!-- Nota X86-2, p. 30 -->

#### Ejemplo Invocación

![](img/X86_2_Funciones_y_Datos/nx862-p030-fig-12.png){width=100%}

<!-- Nota X86-2, p. 31 -->

#### Compilar funcion

Definimos el protocolo de recibir los parámetros en AX y BX respectivamente, devolviendo el resultado en AX

![](img/X86_2_Funciones_y_Datos/nx862-p031-fig-13.png){width=100%}

<!-- Nota X86-2, p. 32 -->

#### Contexto de Ejecución

¿Qué es el contexto de ejecución? El contexto de ejecución consiste en el valor de los registros del CPU. Esto incluye los registros de datos así como los registros de estado. Este concepto también existe en alto nivel y se relaciona con el alcance de una variable.

<!-- Nota X86-2, p. 33 -->

#### Alto Nivel

Cuando llamamos una función en código alto nivel, al retornar, nuestras variables valen lo mismo antes y después del llamado.

![](img/X86_2_Funciones_y_Datos/nx862-p033-fig-14.png){width=100%}

<!-- Nota X86-2, p. 34 -->

#### ¿Qué pasa en bajo nivel?

En Intel, al ejecutar una función el valor de los registros (contexto) no se preserva automáticamente como en alto nivel.

<!-- Nota X86-2, p. 35 -->

#### Bajo nivel

Cuando llamamos una función en Intel, al retornar, los registros pueden cambiar.

![](img/X86_2_Funciones_y_Datos/nx862-p035-fig-15.png){width=100%}

<!-- Nota X86-2, p. 36 -->

#### Firmas de funciones en Intel y pasaje de parámetros

Veremos esto en detalle más adelante, pero una función debe especificar como recibe parámetros, cuál es su comportamiento respecto al contexto y dónde devuelve su resultado.

<!-- Nota X86-2, p. 37 -->

#### Preservar el contexto

En Intel, el mecanismo para preservar el contexto es el stack. Intel preserva el contexto mínimo de la función ”padre”, esto es, el punto de ejecución previo a la llamada (a dónde volver luego). El programador **debe** preservar manualmente el contexto y restaurarlo, pero es una tarea *opcional*.

<!-- Nota X86-2, p. 38 -->

#### Cómo preservar el contexto?

En términos generales, el procedimiento es:

^1^Al comenzar la función, almacenar en el stack el valor de todos los registros que se utilizan.

^2^Ejecutar el cuerpo de la función

^3^Restaurar desde el stack *en orden inverso* los registros.

^4^Retornar (el tope del stack debe contener el valor del IP anterior!)

Existen excepciones, por ejemplo si un registro se utiliza para devolver el resultado (como AX en la suma).

<!-- Nota X86-2, p. 39 -->

#### No preserva contexto

![](img/X86_2_Funciones_y_Datos/nx862-p039-fig-16.png){width=100%}

<!-- Nota X86-2, p. 40 -->

#### Preserva contexto

![](img/X86_2_Funciones_y_Datos/nx862-p040-fig-17.png){width=100%}

<!-- Nota X86-2, p. 41 -->

#### Introducción

Como ya se mencionó, el pasaje de parámetros y resultados puede hacerse tanto por stack como por registros. Las funciones pueden utilizar simultáneamente ambos mecanismos.

<!-- Nota X86-2, p. 42 -->

#### Pasaje por registros

Al definir una función, podemos especificar los registros utilizados para el intercambio de información. Para el caso de *sumar* del último ejemplo anterior:

![](img/X86_2_Funciones_y_Datos/nx862-p042-fig-18.png){width=100%}

<!-- Nota X86-2, p. 43 -->

#### Inconvenientes

El pasaje de parámetros y resultados por registros tiene varios inconvenientes:

^1^**Pocos Registros** La cantidad de parámetros a pasar es muy limitada.

^2^**Liberar registros para resultado**Para retornar resultados, el llamador debe liberar registros.

<!-- Nota X86-2, p. 44 -->

#### Pasaje por stack

El mecanismo más flexible para el pasaje de parámetros y retorno de resultados es el stack. El esquema básico para el llamado de una función que recibe y devuelve los parámetros por stack es:

^1^**PUSH de parámetros** *Antes* de invocar la función, se realiza el push de los parámetros.

^2^**Invocación** La rutina invocada puede o no preservar el contexto.

^3^**Retrono y POP de resultados** Al retornar al llamador, en el tope del stack se encuentran los resultados.

<!-- Nota X86-2, p. 45 -->

#### Especificación pasaje por stack

Al especificar la firma de la función, en el caso de utilizar el stack para el pasaje de parámetros se debe especificar **la cantidad y el** **orden de los mismos**. Aplica lo mismo para el resultado. Notar que la cantidad de parámetros y resultados son independientes.

![](img/X86_2_Funciones_y_Datos/nx862-p045-fig-19.png){width=100%}

<!-- Nota X86-2, p. 46 -->

#### Especificación pasaje por stack

Otra manera de expresar lo mismo es abusar un poco la notación. . .

![](img/X86_2_Funciones_y_Datos/nx862-p046-fig-20.png){width=100%}

<!-- Nota X86-2, p. 47 -->

#### Accediendo a los parámetros

Al pasar los parámetros por stack, surge la incógnita de cómo los podemos acceder. Notar que **la dirección de retorno** es lo que la rutina tiene en el tope del stack.

![](img/X86_2_Funciones_y_Datos/nx862-p047-fig-21.png){width=100%}

<!-- Nota X86-2, p. 48 -->

#### Accediendo a los parámetros

![](img/X86_2_Funciones_y_Datos/nx862-p048-fig-22.png){width=100%}

<!-- Nota X86-2, p. 49 -->

#### Accediendo a los parámetros

![](img/X86_2_Funciones_y_Datos/nx862-p049-fig-23.png){width=100%}

<!-- Nota X86-2, p. 50 -->

#### Accediendo a los parámetros

DIV-ENTERA ejecuta su contenido y . . .

<!-- Nota X86-2, p. 51 -->

#### Accediendo a los parámetros

![](img/X86_2_Funciones_y_Datos/nx862-p051-fig-24.png){width=100%}

<!-- Nota X86-2, p. 52 -->

#### Accediendo a los parámetros con BP

Para poder manipular el stack y sus parámetros, utilizaremos BP. Cargaremos BP con un valor conocido (SP) que nos permita acceder a otras posiciones del stack.

<!-- Nota X86-2, p. 53 -->

#### Accediendo a los parámetros con BP

![](img/X86_2_Funciones_y_Datos/nx862-p053-fig-25.png){width=100%}

<!-- Nota X86-2, p. 54 -->

#### Accediendo a los parámetros con BP

![](img/X86_2_Funciones_y_Datos/nx862-p054-fig-26.png){width=100%}

<!-- Nota X86-2, p. 55 -->

#### Accediendo a los parámetros con BP

![](img/X86_2_Funciones_y_Datos/nx862-p055-fig-27.png){width=100%}

<!-- Nota X86-2, p. 56 -->

#### Accediendo a los parámetros con BP

![](img/X86_2_Funciones_y_Datos/nx862-p056-fig-28.png){width=100%}

<!-- Nota X86-2, p. 57 -->

#### Accediendo a los parámetros con BP

![](img/X86_2_Funciones_y_Datos/nx862-p057-fig-29.png){width=100%}

<!-- Nota X86-2, p. 58 -->

#### Accediendo a los parámetros con BP

![](img/X86_2_Funciones_y_Datos/nx862-p058-fig-30.png){width=100%}

<!-- Nota X86-2, p. 59 -->

#### Ajuste de stack

Cuando la cantidad de parámetros y de resultados son diferentes, es necesario manipular el stack para ajustarlo, de forma tal que al ejecutar RET se encuentre la dirección de retorno en el tope del stack y debajo estén los resultados.

<!-- Nota X86-2, p. 60 -->

#### Ejemplo ajuste stack

Veamos un ejemplo con más parámetros que resultados.

![](img/X86_2_Funciones_y_Datos/nx862-p060-fig-31.png){width=100%}

<!-- Nota X86-2, p. 61 -->

#### Ejemplo ajuste stack

![](img/X86_2_Funciones_y_Datos/nx862-p061-fig-32.png){width=100%}

<!-- Nota X86-2, p. 62 -->

#### Ejemplo ajuste stack

![](img/X86_2_Funciones_y_Datos/nx862-p062-fig-33.png){width=100%}

<!-- Nota X86-2, p. 63 -->

#### Ejemplo ajuste stack

![](img/X86_2_Funciones_y_Datos/nx862-p063-fig-34.png){width=100%}

<!-- Nota X86-2, p. 64 -->

#### Ejemplo ajuste stack

![](img/X86_2_Funciones_y_Datos/nx862-p064-fig-35.png){width=100%}

<!-- Nota X86-2, p. 65 -->

#### Ejemplo ajuste stack

![](img/X86_2_Funciones_y_Datos/nx862-p065-fig-36.png){width=100%}

<!-- Nota X86-2, p. 66 -->

#### Ejemplo ajuste stack

En caso de que se tengan más resultados que parámetros se deben reservar posiciones de stack al inicio de la rutina Ver examen Febrero 2016

<!-- Nota X86-2, p. 67 -->

#### Introducción

Un tipo especial de rutinas, son las rutinas recursivas. Nos interesará sobre las mismas su comportamiento y su consumo de stack. En particular nos interesa conocer su consumo máximo posible de stack.

<!-- Nota X86-2, p. 68 -->

#### Ejemplo recursión

Para estudiar las rutinas recursivas, utilizaremos la función factorial como caso de estudio.

![](img/X86_2_Funciones_y_Datos/nx862-p068-fig-37.png){width=100%}

<!-- Nota X86-2, p. 69 -->

#### Factorial - Ejemplo 1

Veamos una compilación posible para la función factorial:

![](img/X86_2_Funciones_y_Datos/nx862-p069-fig-38.png){width=100%}

<!-- Nota X86-2, p. 70 -->

![](img/X86_2_Funciones_y_Datos/nx862-p070-fig-39.png){width=100%}

![](img/X86_2_Funciones_y_Datos/nx862-p070-fig-40.png){width=100%}

<!-- Nota X86-2, p. 71 -->

![](img/X86_2_Funciones_y_Datos/nx862-p071-fig-41.png){width=100%}

- Planteo de la recurrencia

    - *consumo*(0) = 2

    - *consumo*(*n*) = 2+*consumo*(*n−*1)

- Resolviendo la recurrencia

    - *consumo*(*n*) = 2 *∗*(*n* + 1)

![](img/X86_2_Funciones_y_Datos/nx862-p071-fig-42.png){width=30%}

<!-- Nota X86-2, p. 72 -->

#### Factorial - Ejemplo 2

Veamos otra compilación posible para la función factorial que utiliza el stack durante la ejecución.

<!-- Nota X86-2, p. 73 -->

![](img/X86_2_Funciones_y_Datos/nx862-p073-fig-43.png){width=100%}

![](img/X86_2_Funciones_y_Datos/nx862-p073-fig-44.png){width=100%}

<!-- Nota X86-2, p. 74 -->

![](img/X86_2_Funciones_y_Datos/nx862-p074-fig-45.png){width=100%}

- Planteo de la recurrencia

    - *consumo*(0) = 2

    - *consumo*(*n*) = 4+*consumo*(*n−*1)

- Resolviendo la recurrencia

    - *consumo*(*n*) = 4 *∗n* + 2

![](img/X86_2_Funciones_y_Datos/nx862-p074-fig-46.png){width=30%}

<!-- Nota X86-2, p. 75 -->

#### Factorial - Ejemplo 3

Veamos otra compilación posible para la función factorial que utiliza el stack para el pasaje de parámetros.

<!-- Nota X86-2, p. 76 -->

![](img/X86_2_Funciones_y_Datos/nx862-p076-fig-47.png){width=100%}

![](img/X86_2_Funciones_y_Datos/nx862-p076-fig-48.png){width=100%}

<!-- Nota X86-2, p. 77 -->

![](img/X86_2_Funciones_y_Datos/nx862-p077-fig-49.png){width=100%}

- Planteo de la recurrencia

    - *consumo*(0) = 4

    - *consumo*(*n*) = 4+*consumo*(*n−*1)

- Resolviendo la recurrencia

    - *consumo*(*n*) = 4 *∗n* + 4

![](img/X86_2_Funciones_y_Datos/nx862-p077-fig-50.png){width=38%}

<!-- Nota X86-2, p. 78 -->

#### Factorial - Ejemplo 4

Veamos otra compilación posible para la función factorial que utiliza el stack para el pasaje de parámetros y preserva el contexto.

<!-- Nota X86-2, p. 79 -->

![](img/X86_2_Funciones_y_Datos/nx862-p079-fig-51.png){width=100%}

![](img/X86_2_Funciones_y_Datos/nx862-p079-fig-52.png){width=100%}

<!-- Nota X86-2, p. 80 -->

![](img/X86_2_Funciones_y_Datos/nx862-p080-fig-53.png){width=100%}

- Planteo de la recurrencia

    - *consumo*(0) = 10

    - *consumo*(*n*) = 10 + *consumo*(*n −*1)

- Resolviendo la recurrencia

    - *consumo*(*n*) = 10 *∗*(*n* + 1)

![](img/X86_2_Funciones_y_Datos/nx862-p080-fig-54.png){width=38%}

<!-- Nota X86-2, p. 81 -->

#### Repaso

^1^Tipos de datos. Básicos, estructurados.

^2^Funciones. Contexto.

^3^Pasaje de parámetros. Ajuste de stack.

^4^Recursión.

<!-- Nota X86-2, p. 82 -->

¿Preguntas?

