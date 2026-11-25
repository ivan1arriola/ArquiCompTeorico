# E-S e Interrupciones

- **Curso:** Arquitectura de Computadoras (arqcomp)
- **Sección:** 13 - E/S e Interrupciones
- **Debates publicados:** 5
- **Foro en EVA:** [Abrir foro](https://eva.fing.edu.uy/mod/forum/view.php?f=4218)

## Descripción

Foro de consultas para dudas sobre interrupciones.

## Debates (5)

### Práctico 9 ejercicio 6

[Abrir debate](https://eva.fing.edu.uy/mod/forum/discuss.php?d=18943)

#### Mensaje 1

**Práctico 9 ejercicio 6 · de ROMINA PAOLA BLANDOR ALTESOR - lunes, 16 de noviembre de 2026, 15:57 · Número de respuestas: 1**

> Hola, en el ejercicio 6 (control de iluminación) del práctico 9 en las rutinas boton() y tiempo() es correcto hacer disable() escribir en el puerto y luego un enable() ?
>
> Cuando  la letra no aclara si la máquina está o no dedicada, la asumo no dedicada?
>
> Gracias.
>
> Saludos.

#### Mensaje 2

**En respuesta a ROMINA PAOLA BLANDOR ALTESOR · Re: Práctico 9 ejercicio 6 · de Federico Rivero - jueves, 19 de noviembre de 2026, 10:20 · Hola Romina,**

> Disculpame por la demora en la respuesta. Con respecto a las rutinas boton() y tiempo(), no tiene sentido invocar disable() y enable() antes de escribir en el puerto. El disable() antes de escribir no tiene efecto porque las interrupciones ya están deshabilitadas al entrar en las rutinas. El enable() entonces habilita las interrupciones luego de escribir en el puerto, pero no entiendo por qué lo harías.
>
> En este caso podés asumir que es dedicada. En realidad deberíamos aclararlo siempre y siempre lo vamos a hacer en las evaluaciones.
>
> Saludos,
> Federico

### Practico 10 ejercicio 4

[Abrir debate](https://eva.fing.edu.uy/mod/forum/discuss.php?d=18228)

#### Mensaje 1

**Practico 10 ejercicio 4 · de GONZALO IRIGOIN PAIVA - viernes, 6 de noviembre de 2026, 09:32 · Número de respuestas: 1**

> Una consulta, ¿En alto nivel, cómo guardo un valor en una dirección de memoria absoluta como: 0x34008? 

#### Mensaje 2

**En respuesta a GONZALO IRIGOIN PAIVA · Re: Practico 10 ejercicio 4 · de Federico Rivero - viernes, 6 de noviembre de 2026, 11:23 · hola Gonzalo,**

> Podrías hacer algo así:
>
> short* dirResultado = 0x34008;
> *dirResultado = ... ; // el valor a guardar.
>
> Saludos,
> Federico

### Extractor de bits en interrupciones

[Abrir debate](https://eva.fing.edu.uy/mod/forum/discuss.php?d=162)

#### Mensaje 1

**Extractor de bits en interrupciones · de JUAN TOMÁS CHIMAYLOV BELOQUI - lunes, 9 de febrero de 2026, 16:23 · Número de respuestas: 1**

> Hola,
>
> mi pregunta es si puedo declarar e implementar antes del main() de una maquina dedicada o no, de manejo interrupciones una función como la del practico 2 :
> "Int extraerBits(int palabra, int bitAlto, int bitBajo)"
>
> y usarla a la hora de manejar bits en la lógica o en las rutinas de atención a interrupciones
>
>
> gracias.

#### Mensaje 2

**En respuesta a JUAN TOMÁS CHIMAYLOV BELOQUI · Re: Extractor de bits en interrupciones · de Gustavo Brown - lunes, 9 de febrero de 2026, 17:27**

> Hola,
>
>   Podes utilizar cualquier rutina que implementes. 
>
> Saludos,
>
>     Gustavo 

### Consulta por interrupciones en máquina no dedicada y como cargar el vector de interrupciones en 8086

[Abrir debate](https://eva.fing.edu.uy/mod/forum/discuss.php?d=98)

#### Mensaje 1

**Consulta por interrupciones en máquina no dedicada y como cargar el vector de interrupciones en 8086 · de SANTIAGO VALENTE PETRONE - sábado, 7 de febrero de 2026, 09:55 · Número de respuestas: 2**

> Hola, quería preguntar en las máquinas no dedicadas como tiene que ser el main del código. No entiendo bien primero si es necesario poner disable() o no y que es lo que hay que poner luego de cargar el vector de interrupciones y poner enable en el código. ¿Debo poner un while true vacío o no pongo nada despúes del enable?
> La otra consulta es como se carga el vector de interrupciones en assambler x86

#### Mensaje 2

**En respuesta a SANTIAGO VALENTE PETRONE · Re: Consulta por interrupciones en máquina no dedicada y como cargar el vector de interrupciones en 8086 · de Federico Rivero - sábado, 7 de febrero de 2026, 10:50 · Hola Santiago!**

> Te redirijo a algunos recursos:
>
> En las diapos de interrupciones en 8086 tenés en las diapos 25-26 un mini ejemplo de interrupción en máquina no dedicada: https://eva.fing.edu.uy/pluginfile.php/44565/mod_resource/content/1/12-interrupciones-8086.pdf
>
> Y complemento: en una máquina no dedicada el programa que vos escribís convive con otros, y por lo tanto no podés capturar la CPU con un while true (de lo contrario los demás programas no ejecutarían). En este tipo de problemas, el 'main' es básicamente una rutina de inicialización. La lógica que resuelve el problema debe estar entonces en las interrupciones.
>
> Por otro lado, la carga del vector de interrupciones la podés ver bien explicada al final de este video de open fing: https://open.fing.edu.uy/courses/ac-2020p/14/ (minuto 44 ponele)
>
> Saludos,
> Federico

#### Mensaje 3

**En respuesta a Federico Rivero · Re: Consulta por interrupciones en máquina no dedicada y como cargar el vector de interrupciones en 8086 · de SANTIAGO VALENTE PETRONE - domingo, 8 de febrero de 2026, 10:40 · Muchísimas gracias por la respuesta.**

> Un saludo,
> Santiago

### Consulta: arreglos en 8086

[Abrir debate](https://eva.fing.edu.uy/mod/forum/discuss.php?d=96)

#### Mensaje 1

**Consulta: arreglos en 8086 · de AGUSTÍN BOLAZZI PEÑA - sábado, 7 de febrero de 2026, 03:25 · Número de respuestas: 1**

> Buenas, escribo para realizar la siguiente consulta: 
> En los ejercicios en los que debemos compilar interrupciones a 8086, es usual que las variables globales que manejábamos en C, las manejemos en 8086 de la forma: cant db/dw 0, por ejemplo. Mi duda surge en los casos en que, en el código de C, usamos algún arreglo auxiliar para hacer el código más limpio. Ese arreglo, cómo podría declararse, inicializarse y utilizarse en 8086? 
> Muchas gracias, Agustín.

#### Mensaje 2

**En respuesta a AGUSTÍN BOLAZZI PEÑA · Re: Consulta: arreglos en 8086 · de Federico Rivero - sábado, 7 de febrero de 2026, 10:40**

> Hola!
>
> Para reservar múltiples palabras o bytes de memoria podés usar DB o DW con DUP. Está explicado en las diapositivas 50/51 el primer teórico de 8086
>
> https://eva.fing.edu.uy/pluginfile.php/44563/mod_resource/content/2/06-intel-8086-1%20%282%29.pdf
>
> Si como en el ejemplo definís:
>
> arr db 5 dup(0x93)
>
> podés escribir, por ejemplo:
>
> MOV AL, DS:[arr]
>
> para acceder al primer elemento del arreglo, o 
>
> MOV AL, DS:[arr + 3]
>
> para acceder al 4to byte.
>
> De igual modo, si quisieras iterar en ese arreglo podrías acceder así: 
>
> MOV AL, DS:[arr + BX]
>
> con valores apropiados de BX [0 - 4]
>
>
> Saludos,
>
>       Federico
