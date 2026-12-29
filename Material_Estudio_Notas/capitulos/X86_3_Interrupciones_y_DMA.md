# Intel 8086, parte 3: interrupciones y DMA (2017) {#nota-x86-3}

<!-- Fuente: Material_Curso/Temario/11_Arquitectura_Intel_x86/Notas_8086_Parte3_Interrupciones_y_DMA_2017.pdf -->

<!-- Nota X86-3, p. 1 -->

![](img/X86_3_Interrupciones_y_DMA/nx863-p001-fig-01.png){width=100%}

Departamento de Arquitectura^1^

^1^Instituto de Computación Facultad de Ingeniería Universidad de la República

Arquitectura de Computadoras, 2017

<!-- Nota X86-3, p. 2 -->

#### Contextualización

- Motivación de las interrupciones.

- Pedido, detección y atención.

- Controlador de interrupciones.

- Aspectos generales de 8086.

- E/S e interrupciones.

<!-- Nota X86-3, p. 3 -->

#### Contenido

![](img/X86_3_Interrupciones_y_DMA/nx863-p003-fig-02.png){width=7%}

1 Conociendo más del 8086

![](img/X86_3_Interrupciones_y_DMA/nx863-p003-fig-03.png){width=7%}

2 Interrupciones en 8086

- Detalles del procesador

- Aspectos de programación

![](img/X86_3_Interrupciones_y_DMA/nx863-p003-fig-04.png){width=7%}

3 Ejercicio

![](img/X86_3_Interrupciones_y_DMA/nx863-p003-fig-05.png){width=7%}

4 Acceso directo a memoria

<!-- Nota X86-3, p. 4 -->

#### Construyendo un sistema basado en el 8086/8

- Los microprocesadores 8086/8 necesitan circuitos extra para construir un sistema.

- Los buses de datos y direcciones se multiplexan en los mismos pines del procesador. Se necesita lógica extra para demultiplexar direcciones y datos, y poder acceder a RAMs y ROMs.

- Modos de funcionamiento (Máximo y Mínimo).

- El Modo Máximo el 8086/8 necesita al menos los siguientes circuitos extra: 8288 Bus Controller, 8284A Clock Generator, 74HC373s y 74HC245s.

<!-- Nota X86-3, p. 5 -->

#### Circuitos en modo máximo

![](img/X86_3_Interrupciones_y_DMA/nx863-p005-fig-06.png){width=100%}

<!-- Nota X86-3, p. 6 -->

#### Evolución: 80186/80188

- Set de Instrucciones aumentado

- Componentes del sistema “on-chip” (SOC)

    - Clock generator

    - Controlador DMA

    - Controlador interrupciones

    - Timer

    - etc. . .

- No utilizado en PCs

- Popular en sistemas embebidos

<!-- Nota X86-3, p. 7 -->

#### Señal RESET

#### RESET es activa en nivel bajo.

- Pone al 8086/8 en un estado definido

    - Limpia los registros de flags, segmento, etc.

    - Pone la dirección de programa efectiva en 0xFFFF0 (CS = 0xF000 e IP = 0xFFF0)

- Programas en el 8086/8 siempre arrancan en FFFF0H después de un Reset

- En esta dirección deben instalarse las rutinas de inicialización del sistema: en el PC, la ROM BIOS

- Esta característica se mantiene en las últimas generaciones de procesadores

<!-- Nota X86-3, p. 8 -->

#### Direccionamiento de memoria y E/S

- Los procesadores Intel tienen el espacio de direccionamiento de E/S separado de la memoria principal.

- Uso de las señales IOR\# y IOW\#

- Se corresponden con instrucciones separadas para acceder la E/S y la memoria

    - MOV AL, \[BX\] ; acceso a memoria

    - IN AL, 2Ch ; acceso a E/S

- Algunos procesadores tienen un espacio de direcciones unificado. Los dispositivos de E/S son decodificados en el mapa de memoria principal (“E/S mapeada en memoria”)

<!-- Nota X86-3, p. 9 -->

![](img/X86_3_Interrupciones_y_DMA/nx863-p009-fig-07.png){width=100%}

- Ventajas de la E/S mapeada en memoria

    - Dispositivos de E/S accedidos por instrucciones normales - no se necesitan instrucciones separadas

    - Se reduce el tamaño del set de instrucciones

    - No se necesitan pines especiales (IOR\# y IOW\#)

- Ventajas de espacios de direccionamiento separados

    - Todo el mapa de direcciones disponible para memoria

    - La E/S puede usar instrucciones más pequeñas y rápidas

    - Fácil distinguir accesos de E/S en lenguaje ensamblador

    - Menos hardware para decodificar E/S.

<!-- Nota X86-3, p. 10 -->

#### Tipos de interrupciones

- Tipos

    - Hardware: dispositivos de entrada salida

    - Internas: división entre cero (instrucción DIV)

    - Software: llamadas al sistema (instrucción INT)

    - No enmascarables.

- Cada interrupción lleva asociado un número que identifica al servicio que se debe invocar.

<!-- Nota X86-3, p. 11 -->

#### Vector de interrupciones

- Las localizaciones de memoria 00000H a 003FFH están reservadas para el vector de interrupciones.

- Existen 256 tipos posibles de interrupciones

- Cada Handler o Rutina de Servicio de Interrupción está direccionada por un puntero de 4 bytes: 16 bits de segmento y 16 bits de offset

- Las rutinas y los punteros deben instalarse antes de habilitar las interrupciones

    - Servicios de la BIOS

    - Servicios del Sistema Operativo

<!-- Nota X86-3, p. 12 -->

#### Vector de interrupciones

![](img/X86_3_Interrupciones_y_DMA/nx863-p012-fig-08.png){width=68%}

<!-- Nota X86-3, p. 13 -->

#### Controlador 8259

#### Un dispositivo genera una señal de interrupción

#### Si no hay otra interrupción de mayor prioridad ejecutándose o

pendiente, el 8259 envía la señal INTR al 8086

- Si IF está a 1, el 8086 acepta la interrupción enviando una señal INTA al 8259

- El 8259 coloca en el bus de datos el identificador del dispositivo elegido

![](img/X86_3_Interrupciones_y_DMA/nx863-p013-fig-09.png){width=90%}

<!-- Nota X86-3, p. 14 -->

#### Interrupciones enmascarables y no enmascarables

- Las interrupciones pueden enmascararse globalmente usando la bandera Interrupt Enable (IF o I)

- IF es seteada por la instrucción STI y reseteada mediante CLI

- Interrupciones no enmascarables (Non Maskable Interrupts-NMI) son prioritarias y como su nombre indica NO se pueden enmascarar

- Uso de la NMI

    - Parity Error

    - Power fail

    - Etc

<!-- Nota X86-3, p. 15 -->

#### Assembler

- Operadores

    - Operador offset y seg

    - Formato: oper etiqueta—variable

- Instrucciones

    - INT

    - CLI y STI

    - IRET

<!-- Nota X86-3, p. 16 -->

#### Instrucción INT

![](img/X86_3_Interrupciones_y_DMA/nx863-p016-fig-10.png){width=100%}

<!-- Nota X86-3, p. 17 -->

#### Instrucción CLI

![](img/X86_3_Interrupciones_y_DMA/nx863-p017-fig-11.png){width=100%}

<!-- Nota X86-3, p. 18 -->

#### Instrucción IRET

![](img/X86_3_Interrupciones_y_DMA/nx863-p018-fig-12.png){width=100%}

<!-- Nota X86-3, p. 19 -->

#### Habilitación de interrupciones

- Instrucción STI

- IRET

    - Restaura CS:IP desde el stack

    - Restaura el registro de banderas desde el stack

- ¿Quién habilita interrupciones?

<!-- Nota X86-3, p. 20 -->

#### Instrucción IN

![](img/X86_3_Interrupciones_y_DMA/nx863-p020-fig-13.png){width=100%}

<!-- Nota X86-3, p. 21 -->

#### Instrucción OUT

![](img/X86_3_Interrupciones_y_DMA/nx863-p021-fig-14.png){width=100%}

<!-- Nota X86-3, p. 22 -->

#### Resumen

#### Acciones tomadas por el microprocesador

- Salva las banderas en el stack

- Deshabilita interrupciones

- Salva CS:IP actual en el stack

- Salta a la rutina de atención requerida

- Debe tenerse en cuenta que

- Debo salvar el contexto

- Cuidado con el stack

- El vector de interrupciones ocupa desde la dirección de memoria absoluta 0 a la 1023.

- Cada elemento del vector de interrupciones es una dirección segmentada que indica donde se encuentra el código del manejador de la interrupción.

<!-- Nota X86-3, p. 23 -->

#### Preservar el contexto

- 8086, stack.

- SPARC, ventanas.

![](img/X86_3_Interrupciones_y_DMA/nx863-p023-fig-15.png){width=61%}

<!-- Nota X86-3, p. 24 -->

#### Realidad

- Se desea controlar un LED conectado al bit menos significativo del byte de ES sólo escritura ES LED, de modo que permanezca por siempre un segundo prendido y otro segundo apagado.

- Notas:

    - El procesador no está dedicado a esta aplicación.

    - La interrupción de TIMER es la 08h (elemento de índice 8 dentro del vector de interrupciones), y se ejecuta 18 veces por segundo.

<!-- Nota X86-3, p. 25 -->

#### Alto nivel

![](img/X86_3_Interrupciones_y_DMA/nx863-p025-fig-16.png){width=100%}

<!-- Nota X86-3, p. 26 -->

#### Assembler

![](img/X86_3_Interrupciones_y_DMA/nx863-p026-fig-17.png){width=100%}

<!-- Nota X86-3, p. 27 -->

#### Controlador de interrupciones

- 8259.

- Registros:

    - Definir identificadores para cada IRQ.

    - Prioridades.

    - Flanco o nivel.

<!-- Nota X86-3, p. 28 -->

![](img/X86_3_Interrupciones_y_DMA/nx863-p028-fig-18.png){width=100%}

- Múltiples líneas de interrupción.

- Múltiples líneas de interrupción codificadas.

<!-- Nota X86-3, p. 29 -->

#### Identificación por software

![](img/X86_3_Interrupciones_y_DMA/nx863-p029-fig-19.png){width=100%}

- Programa chequeando estado de cada controlador.

<!-- Nota X86-3, p. 30 -->

#### Determinar el manejador a ejecutar

- Identificación por software.

- Identificación por hardware.

    - Vector de direcciones (8086).

    - Vector de instrucciones (Sparc).

<!-- Nota X86-3, p. 31 -->

#### Introducción

#### E/S programada y por interrupciones requieren la intervención

activa de la CPU

- Limita la velocidad de transferencia

- CPU “queda atada” a la E/S

- Alternativa DMA

- Módulo adicional (hardware) en el bus

- El controlador de DMA “sustituye” a la CPU en tareas de E/S

![](img/X86_3_Interrupciones_y_DMA/nx863-p031-fig-20.png){width=100%}

<!-- Nota X86-3, p. 32 -->

#### Cómo funciona el DMA

#### La CPU programa el controlador de DMA:

#### Lectura/Escritura

- Dirección del dispositivo

- Dirección de comienzo del bloque de memoria

- Cantidad de datos a transferir

- La CPU hace otra tarea mientras el controlador de DMA se encarga de la transferencia

- El controlador de DMA interrumpe cuando finaliza

- “Robo” de ciclos del DMA

- Por cada palabra transferida, el DMA se adueña del bus

- No es una interrupción (no hay que cambiar de contexto)

- La CPU queda suspendida si necesita acceder al bus

- Puede enlentecer la CPU, pero no tanto como si la CPU tuviera que hacer la transferencia

<!-- Nota X86-3, p. 33 -->

#### Direct Memory Access

![](img/X86_3_Interrupciones_y_DMA/nx863-p033-fig-21.png){width=79%}

<!-- Nota X86-3, p. 34 -->

#### Direct Memory Access

![](img/X86_3_Interrupciones_y_DMA/nx863-p034-fig-22.png){width=100%}

<!-- Nota X86-3, p. 35 -->

#### Técnicas para leer un bloque de datos

![](img/X86_3_Interrupciones_y_DMA/nx863-p035-fig-23.png){width=100%}

<!-- Nota X86-3, p. 36 -->

#### Lecturas Recomendadas

![](img/X86_3_Interrupciones_y_DMA/nx863-p036-fig-24.png){width=5%}

- Departamento de arquitectura.

Interrupciones.

*Notas de teórico*. 2011.

<!-- Nota X86-3, p. 37 -->

Preguntas

