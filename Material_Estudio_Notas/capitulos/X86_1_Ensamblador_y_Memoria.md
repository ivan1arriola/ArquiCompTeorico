# Intel 8086, parte 1: ensamblador y memoria (2016) {#nota-x86-1}

<!-- Fuente: Material_Curso/Temario/11_Arquitectura_Intel_x86/Notas_8086_Parte1_Ensamblador_y_Memoria_2016.pdf -->

<!-- Nota X86-1, p. 1 -->

![](img/X86_1_Ensamblador_y_Memoria/nx861-p001-fig-01.png){width=100%}

Departamento de Arquitectura^1^

^1^Instituto de Computación Facultad de Ingeniería Universidad de la República

Arquitectura de Computadoras, 2016

<!-- Nota X86-1, p. 2 -->

#### Temas

![](img/X86_1_Ensamblador_y_Memoria/nx861-p002-fig-02.png){width=6%}

1 Lenguaje ensamblador 2 Introducción 3 Memoria

- Registros

- Segmentación

- Stack

![](img/X86_1_Ensamblador_y_Memoria/nx861-p002-fig-03.png){width=6%}

4 Instrucciones

- Set de instrucciones

- Formato de Instrucción

![](img/X86_1_Ensamblador_y_Memoria/nx861-p002-fig-04.png){width=6%}

5 Assembler 8086

- Generalidades

    - Constantes, instrucciones y etiquetas

        - Directivas

        - Ejemplos

![](img/X86_1_Ensamblador_y_Memoria/nx861-p002-fig-05.png){width=6%}

Estructuras de Control

- Introducción

- IF

- IF-ELSE

- While

- Anidado

- Recomendaciones

<!-- Nota X86-1, p. 3 -->

#### Lenguajes

- Lenguaje de alto nivel.

- **Lenguaje ensamblador**.

- Lenguaje máquina.

<!-- Nota X86-1, p. 4 -->

#### Por qué estudiar lenguajes ensamblador

- Clarifica la ejecución de instrucciones.

- Muestra como los datos se almacenan en memoria.

- Muestran como interactuar con el SO, el procesador y la E/S.

- Clarifican como los programas acceden a los dispositivos externos.

- Mejora el desempeño como programador de alto nivel.

<!-- Nota X86-1, p. 5 -->

#### Lenguaje ensamblador

- Lenguaje de programación alejado un paso del lenguaje máquina.

- Cada instrucción ensamblador se traduce a una única instrucción máquina.

- Depende del hardware.

- El programador debe conocer la arquitectura.

<!-- Nota X86-1, p. 6 -->

#### Desventajas

- Tiempo de desarrollo.

- Confiabilidad y seguridad

- Debugging y verificación.

- Mantenimiento.

- Portabilidad.

- Los compiladores han mejorado mucho en los últimos años.

<!-- Nota X86-1, p. 7 -->

#### Ventajas

- Debugging y verificación.

- Desarrollo de compiladores.

- Sistemas embebidos.

- Drivers y código del sistema.

- Acceder a instrucciones no accesible desde los lenguajes de alto nivel.

- Optimizar el tamaño del código.

- Optimizar el código en tiempo de ejecución.

<!-- Nota X86-1, p. 8 -->

#### Assembler, Linker y Loader

- Assembler, herramienta (programa utilitario) que traduce lenguaje ensamblador a lenguaje máquina.

- Compiler, herramienta que convierte un programa de un lenguaje de programación a lenguaje máquina (código objeto).

- Linker, herramienta que combina uno o más códigos objetos en un único archivo que contiene código cargable (loadable) o código ejecutable.

- Loader, herramienta que copia un programa ejecutable en memoria para su ejecución.

<!-- Nota X86-1, p. 9 -->

#### Assembler, Linker y Loader

![](img/X86_1_Ensamblador_y_Memoria/nx861-p009-fig-06.png){width=72%}

<!-- Nota X86-1, p. 10 -->

#### Historia

Desarrollado a fines de la década de 1970, es el pilar de la exitosisima familia x86 de Intel. Una variante de este dispositivo, el 8088, fue el utilizado en el IBM PC. Los procesadores modernos de Intel aún responden a las ideas básicas del 8086.

<!-- Nota X86-1, p. 11 -->

#### Historia

Intel se basó en la compatibilidad hacia atrás para dar soportes a *software* ya existente como estrategia comercial. Eso impactó en el diseño de la arquitectura enormemente.

<!-- Nota X86-1, p. 12 -->

#### Intel 8086

![](img/X86_1_Ensamblador_y_Memoria/nx861-p012-fig-07.png){width=100%}

<!-- Nota X86-1, p. 13 -->

#### Características

- Procesador de *16 bits*.

- Memoria *segmentada*.

- 12 registros visibles, con *personalidad*.

- *Little Endian*.

- Diseño CISC, incluyendo instrucciones de multiplicación y división enteras.

- Stack por Hardware.

<!-- Nota X86-1, p. 14 -->

#### Ancho de Palabra

Es un procesador de 16 bits, o sea, *su camino de datos* tiene un ancho de 16 bits. Esto incluye Registros, ALU y buses internos. Diferentes implementaciones trabajan hacia el exterior con una cantidad diferente de bits (8088 trabaja con buses de 8). Cuando digamos palabra, nos referiremos a 16 bits. La memoria en un sistema x86 se direcciona de a byte. **Nota**: 2^16^== 65536

<!-- Nota X86-1, p. 15 -->

#### Intro Instrucciones

Brevemente, en Intel 8086, las instrucciones aceptan a lo sumo dos operandos.

![](img/X86_1_Ensamblador_y_Memoria/nx861-p015-fig-08.png){width=100%}

Más adelante retomaremos el tema

<!-- Nota X86-1, p. 16 -->

#### Registros

12 registros visibles: CS, DS, SS, ES, AX, BX, CX, DX, SI, DI, SP y BP Son registros visibles pero no de uso genérico. Registros parcialmente visibles: FLAGS e IP

<!-- Nota X86-1, p. 17 -->

#### Descripción Registros

- CS, DS, SS, ES: Registros de segmento. Code, Data, Stack y Extra Segments.

- AX, BX, CX, DX: Registros de uso general. Acumulator, Base, Counter y Data.

- SP y BP: Registros Stack y Base Pointer. Implementación de stack.

- SI y DI: Registros Source y Destination Index.

<!-- Nota X86-1, p. 18 -->

#### Registros de 8 bits

Los registros X permiten acceder a su parte alta o baja independientemente. Los registros High y Low. Ej: CH se corresponde con la parte alta de CX.

![](img/X86_1_Ensamblador_y_Memoria/nx861-p018-fig-09.png){width=100%}

<!-- Nota X86-1, p. 19 -->

#### Flags

Existe un registro parcialmente visible en donde se almacenan bits de resultado y configuración.

![](img/X86_1_Ensamblador_y_Memoria/nx861-p019-fig-10.png){width=72%}

La CPU lo actualiza de acuerdo al resultado de algunas instrucciones.

<!-- Nota X86-1, p. 20 -->

#### Flags

Esto permite conocer características de un resultado (*¿es cero?*) y del CPU (*¿están habilitadas las interrupciones?*). Para implementar estructuras de control (if, while, for) utilizaremos saltos condicionales, en base a las flags.

<!-- Nota X86-1, p. 21 -->

#### Fundamento segmentación

Con direcciones de 16 bits, se pueden direccionar únicamente 64 KB. Para sobreponerse a esto, se accede a la memoria de manera segmentada pero con direcciones de 20 bits que permiten acceder a 1MB. No por esto deja de ser de 16 bits la arquitectura.

<!-- Nota X86-1, p. 22 -->

#### Funcionamiento

Se disponen 4 registros de segmento (CS, DS, SS y ES) que se utilizaran exclusivamente para el acceso a memoria. Para acceder a memoria **siempre** utilizamos un registro de segmento, el cual se multiplicará por 16 y se sumará a la dirección indicada. Dirección final \[20\] = Registro de segmento \* 2^4^+ Dirección Indicada

<!-- Nota X86-1, p. 23 -->

#### Segmentos

Esto de facto genera segmentos en la memoria. Si CS = 0x3100, su segmento abarca desde 0x31000 hasta 0x40FFF. Esto es una *construcción* y no un elemento visible en los datos de la memoria. Puede existir solapamiento, incluso completo.

<!-- Nota X86-1, p. 24 -->

#### Vista

![](img/X86_1_Ensamblador_y_Memoria/nx861-p024-fig-11.png){width=69%}

<!-- Nota X86-1, p. 25 -->

#### Ejercicio Segmentos

Si quisiera guardar un dato en la dirección física 0x31002, dados los siguientes valores de registro de segmento. ¿Cuál debería ser la dirección segmentada?

![](img/X86_1_Ensamblador_y_Memoria/nx861-p025-fig-12.png){width=100%}

<!-- Nota X86-1, p. 26 -->

![](img/X86_1_Ensamblador_y_Memoria/nx861-p026-fig-13.png){width=100%}

![](img/X86_1_Ensamblador_y_Memoria/nx861-p026-fig-14.png){width=100%}

<!-- Nota X86-1, p. 27 -->

![](img/X86_1_Ensamblador_y_Memoria/nx861-p027-fig-15.png){width=100%}

![](img/X86_1_Ensamblador_y_Memoria/nx861-p027-fig-16.png){width=100%}

<!-- Nota X86-1, p. 28 -->

#### Endianess

Una palabra de memoria es un byte, una palabra del CPU son 2. ¿Cómo se dispone cuando se guarda en memoria?

- El *endianess* como se almacena en memoria una palabra de la arquitectura de tamaño mayor.

- *Little endian* indica que en la posición menor, va el byte menos significativo.

- *Big endian* indica que en la posición menor, va el byte más significativo. (Internet)

<!-- Nota X86-1, p. 29 -->

#### Ejercicio Segmentos

Si ejecutamos el siguiente código:

![](img/X86_1_Ensamblador_y_Memoria/nx861-p029-fig-17.png){width=100%}

¿Qué hay en ES:\[0x1001\]?

<!-- Nota X86-1, p. 30 -->

#### Introducción

La arquitectura Intel provee como herramienta para el programador un stack implementado por hardware sobre memoria. Este stack es un elemento central en la arquitectura, principalmente en el pasaje de parámetros y la invocación a funciones.

<!-- Nota X86-1, p. 31 -->

#### Funcionamiento

El stack se encuentra implementado en hardware como una pila circular en el Stack Segmenta (SS) mediante dos punteros:

- Stack Pointer, es el puntero a la última posición ocupada del Stack.

- Base Pointer, para direccionar en el stack.

Las posiciones del stack siempre ocupan dos bytes, independientemente del tamaño del dato que se inserta.

<!-- Nota X86-1, p. 32 -->

#### Instrucciones

Con la instrucción PUSH agregaremos datos al stack.

![](img/X86_1_Ensamblador_y_Memoria/nx861-p032-fig-18.png){width=100%}

<!-- Nota X86-1, p. 33 -->

#### Instrucciones

Con la instrucción POP los retiraremos hacia otra posición. El destino puede ser un registro u otra posición de memoria.

![](img/X86_1_Ensamblador_y_Memoria/nx861-p033-fig-19.png){width=100%}

<!-- Nota X86-1, p. 34 -->

#### Ejemplo

![](img/X86_1_Ensamblador_y_Memoria/nx861-p034-fig-20.png){width=100%}

<!-- Nota X86-1, p. 35 -->

#### Ejemplo

![](img/X86_1_Ensamblador_y_Memoria/nx861-p035-fig-21.png){width=100%}

<!-- Nota X86-1, p. 36 -->

#### Set de Instrucciones

Intel 8086 es una arquitectura tipo CISC, set de instrucciones amplio. Ej: CMPS, MUL Instrucciones con accesos a memoria implícitos, duración variable y de largo variable. Provee instrucciones:

- Aritméticas (ADD, SUB, INC)

- Lógicas (AND, OR, XOR)

- Control (JMP, JZ)

- Transferencia de datos (MOV, IN, OUT, PUSH, POP)

- Configuración (STI, CLI)

<!-- Nota X86-1, p. 37 -->

#### Características básicas

Provee instrucciones:

- Codificadas en largo variable (1 a 6 bytes).

- Aceptan (a lo sumo) 2 operandos.

- Máximo 1 operando puede ser memoria.

- Su formato nemotécnico es INSTR op1, op2

<!-- Nota X86-1, p. 38 -->

#### Modos de direccionamiento

- Inmediato - mov AX, **2**

- Directo a Registro - mov **AX**, 2

- Directo a Memoria - mov AX, **ES:\[0x200\]**

- Indirecto por registro - mov AX, **ES:\[BX\]**

- Indizado - mov AX, **ES:\[BX+SI\]**

<!-- Nota X86-1, p. 39 -->

#### Codificación

![](img/X86_1_Ensamblador_y_Memoria/nx861-p039-fig-22.png){width=82%}

<!-- Nota X86-1, p. 40 -->

#### Introducción

Veremos una versión básica de *assembler* Intel 8086. Un programa escrito en *assembler* 8086 se compone de:

- Comentarios

- Constantes

- Instrucciones

- Etiquetas

- Directivas

Con esto, el *ensamblador* generará el bitcode necesario.

<!-- Nota X86-1, p. 41 -->

#### Comentarios

Todo lo que se encuentre luego de un carácter ; se toma como un comentario.

![](img/X86_1_Ensamblador_y_Memoria/nx861-p041-fig-23.png){width=100%}

<!-- Nota X86-1, p. 42 -->

#### Constantes

Utilizado para indicar datos constantes y datos iniciales.

- Binarios, octales y hexadecimales

    - 001101b

    - 664o

    - FE53h o 0xFE53

- Enteros

    - 23

    - -120

- Strings

```
       ‘‘c’’
       ‘‘Hola mundo!’’
```

<!-- Nota X86-1, p. 43 -->

#### Instrucciones

Las instrucciones se escribirán una a continuación de la otra, el ensamblador las traducirá a bytes y concatenará en memoria de la misma forma. Cada instrucción tiene un largo variable, por lo que no es fácil saber cuanto ocupa un programa o una instrucción en memoria. Lista fundamental en la cartilla del curso (disponible en exámenes y pruebas).

<!-- Nota X86-1, p. 44 -->

![](img/X86_1_Ensamblador_y_Memoria/nx861-p044-fig-24.png){width=100%}

![](img/X86_1_Ensamblador_y_Memoria/nx861-p044-fig-25.png){width=100%}

<!-- Nota X86-1, p. 45 -->

#### Etiquetas

Utilizado para tener referencias accesibles a diferentes posiciones de memoria de datos o código. Referencia la primera posición del dato o instrucción a continuación. Pueden estar formadas por letras y números.

<!-- Nota X86-1, p. 46 -->

#### Etiquetas

![](img/X86_1_Ensamblador_y_Memoria/nx861-p046-fig-26.png){width=59%}

<!-- Nota X86-1, p. 47 -->

#### Directivas

Utilizado para indicar datos constantes y datos iniciales.

- EQU

- DB, DW, DDW, DUP

- PROC y ENDP

<!-- Nota X86-1, p. 48 -->

#### EQU

EQU se utiliza para definir constantes y atajos para programar.

![](img/X86_1_Ensamblador_y_Memoria/nx861-p048-fig-27.png){width=100%}

<!-- Nota X86-1, p. 49 -->

#### DB, DW, DDW

DB, DW y DDW se utilizan para declarar datos inicializados. *Byte*, *Word* y *Double Word* respectivamente.

![](img/X86_1_Ensamblador_y_Memoria/nx861-p049-fig-28.png){width=100%}

<!-- Nota X86-1, p. 50 -->

#### DUP

DUP permite repetir declaraciones.

![](img/X86_1_Ensamblador_y_Memoria/nx861-p050-fig-29.png){width=100%}

<!-- Nota X86-1, p. 51 -->

#### PROC y ENDP

Marcan el principio y fin de procedimientos. Para definir un procedimiento

![](img/X86_1_Ensamblador_y_Memoria/nx861-p051-fig-30.png){width=100%}

<!-- Nota X86-1, p. 52 -->

#### Ejemplo 1

Intercambiar el contenido de AX y BX.

```
intercambiar PROC
 push AX
 mov AX, BX
 pop BX
 ret
intercambiar ENDP
```

<!-- Nota X86-1, p. 53 -->

#### Ejemplo 2

Calcular la suma de una posición en memoria con AX y guardar en otra.

```
; En DS
 operandoMem dw ...
 resultadoMem dw 0
; En CS
sumaMem PROC
 ; Cargo dir en BX
 mov BX, operandoMem
                         push AX
                         add AX, [BX]
                         mov BX, resultadoMem
                         mov [BX], AX
                         pop AX
                         ret
                        sumaMem ENDP
```

<!-- Nota X86-1, p. 54 -->

#### Introducción

Para implementar algoritmos, precisamos controlar el flujo de nuestro programa. La *siguiente* instrucción a ejecutar por el CPU puede que no sea la que está *a continuación*.

<!-- Nota X86-1, p. 55 -->

#### Introducción

Para esto, contamos en assembler con las instrucciones de salto. Mediante su combinación y estructurando el código adecuadamente, lograremos compilar estructuras de control de alto nivel.

<!-- Nota X86-1, p. 56 -->

#### CMP

La instrucción CMP es útil (aunque no indispensable) para compilar estructuras de control. Nos permite *comparar* dos operandos, sin necesidad de almacenar el resultado aunque si modificando las flags. Realiza una resta entre los operandos y descarta el resultado.

<!-- Nota X86-1, p. 57 -->

#### Jumps

Las instrucciones de salto (*jumps*) son imprescindibles para compilar estructuras de control. Típicamente:

- Si estamos frente a una bifurcación, tomaremos un salto hacia delante en el código.

- Si estamos frente al final de un bucle, tomaremos un salto hacia atrás en el código.

<!-- Nota X86-1, p. 58 -->

#### Jumps

Las instrucciones de salto (*jumps*) pueden ser condicionales o incondicionales:

- El salto incondicional (JMP) se toma **siempre**.

- Los saltos condicionales se toman de acuerdo al valor de una condición, las cuales se calculan de acuerdo al valor de las flags.

    - JZ - Jump If Zero

    - JNZ - Jump If Not Zero

    - JA - Jump If Above (Sin signo)

    - JG - Jump If Great (Con signo)

    - JNLE - Jump If Not Less or Equal (Con signo)

    - . . .

<!-- Nota X86-1, p. 59 -->

#### IF

#### ¿Cómo es una estructura IF?

![](img/X86_1_Ensamblador_y_Memoria/nx861-p059-fig-31.png){width=72%}

<!-- Nota X86-1, p. 60 -->

#### Alto Nivel

En alto nivel, únicamente si la condición es verdadera ejecutaremos un cierto bloque de código.

![](img/X86_1_Ensamblador_y_Memoria/nx861-p060-fig-32.png){width=62%}

<!-- Nota X86-1, p. 61 -->

#### Ensamblador

En ensamblador, si la condición no es cierta, nos saltearemos un cierto bloque de código.

![](img/X86_1_Ensamblador_y_Memoria/nx861-p061-fig-33.png){width=82%}

<!-- Nota X86-1, p. 62 -->

#### Ejemplo

Ejercicio: Implementar una función que reciba en AX un número y devuelva en DX 1 si es múltiplo de 4 o 0 en caso contrario

<!-- Nota X86-1, p. 63 -->

#### IF-ELSE

#### ¿Cómo es una estructura IF-ELSE?

![](img/X86_1_Ensamblador_y_Memoria/nx861-p063-fig-34.png){width=72%}

<!-- Nota X86-1, p. 64 -->

#### Alto Nivel

En alto nivel, si una condición es verdadera se ejecutará un cierto bloque de código. Si no, se ejecutará otro bloque de código.

![](img/X86_1_Ensamblador_y_Memoria/nx861-p064-fig-35.png){width=62%}

<!-- Nota X86-1, p. 65 -->

#### Ensamblador

![](img/X86_1_Ensamblador_y_Memoria/nx861-p065-fig-36.png){width=82%}

<!-- Nota X86-1, p. 66 -->

#### Ejemplo

Ejercicio: Implementar una función que reciba en AX una letra y devuelva en DX 1 si es anterior a la ’Z’.

<!-- Nota X86-1, p. 67 -->

#### WHILE

#### ¿Cómo es una estructura WHILE?

![](img/X86_1_Ensamblador_y_Memoria/nx861-p067-fig-37.png){width=82%}

<!-- Nota X86-1, p. 68 -->

#### Alto Nivel

En alto nivel, si una condición es verdadera se ejecutará un cierto bloque de código. Al terminar, volverá a evaluarse la condición. Siempre que sea falsa, no se ejecutará el bloque de código y se seguirá a continuación.

![](img/X86_1_Ensamblador_y_Memoria/nx861-p068-fig-38.png){width=62%}

<!-- Nota X86-1, p. 69 -->

#### Ensamblador

![](img/X86_1_Ensamblador_y_Memoria/nx861-p069-fig-39.png){width=82%}

<!-- Nota X86-1, p. 70 -->

#### Anidado

Es posible anidar estructuras de control.

![](img/X86_1_Ensamblador_y_Memoria/nx861-p070-fig-40.png){width=82%}

<!-- Nota X86-1, p. 71 -->

#### Claridad del código

Es importante mantener el código claro mientras se realiza en papel. Es fácil perderse y confundir saltos, olvidarse etiquetas, etc. . . **Más aún en un examen**.

<!-- Nota X86-1, p. 72 -->

#### Evitar condiciones complejas

Al escribir código de alto nivel, hay que tratar de estar atento a no utilizar condiciones extremadamente complejas o de muchos términos en las estructuras de control. Es fácil confundirse y perderse. **Más aún en un examen**.

<!-- Nota X86-1, p. 73 -->

#### Evitar anidaciones excesivas

Al escribir código de alto nivel, hay que tratar de estar atento a no utilizar estructuras de control anidadas en exceso. Es fácil perderse y confundir saltos, olvidarse etiquetas, etc. . . **Más aún en un examen**.

<!-- Nota X86-1, p. 74 -->

Preguntas

