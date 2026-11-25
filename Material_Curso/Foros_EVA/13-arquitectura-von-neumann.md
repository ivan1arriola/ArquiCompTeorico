# Arquitectura Von Neumann

- **Curso:** Arquitectura de Computadoras (arqcomp)
- **Sección:** 10- Máquina Lógica General
- **Debates publicados:** 2
- **Foro en EVA:** [Abrir foro](https://eva.fing.edu.uy/mod/forum/view.php?f=4215)

## Descripción

Foro de consultas para dudas sobre máquina lógica general.

## Debates (2)

### Pregunta practico 6, direcciones impares

[Abrir debate](https://eva.fing.edu.uy/mod/forum/discuss.php?d=16707)

#### Mensaje 1

**Pregunta practico 6, direcciones impares · de FLORENCIA MARIA TRINIDAD VILA - martes, 13 de octubre de 2026, 18:58 · Número de respuestas: 4**

> en el ej1, que pide sumar el contenido de las direcciones en un rango, dir arranca en 0xABCD, que es impar. ¿Se asume que se puede leer una palabra en una dirección impar? O se omite el valor ese (es decir, empezar por 0xABCE) , o en general como funciona el acceder a memoria con una direccion que no define el principio de un valor? 

#### Mensaje 2

**En respuesta a FLORENCIA MARIA TRINIDAD VILA · Re: Pregunta practico 6, direcciones impares · de FLORENCIA MARIA TRINIDAD VILA - martes, 13 de octubre de 2026, 20:31 · En el Ej. 5 se piden sumar las 16 palabras a partir de 0x0100, guardar la suma en 0x0110 y el mayor en 0x0111. Si la memoria es direccionable por byte y las palabras son de 16 bits (como los registros), los datos ocupan de 0x0100 a 0x011F. Entonces 0x0110 y 0x0111 quedan dentro de los datos, y se estaria reescribiendo los resultados en los datos iniciales, no importa reescribir en casos asi los datos iniciales? . Además, la suma ocupa 0x0110 y 0x0111, así que al guardar el mayor en 0x0111 se pisa la mitad de la suma. ¿que se hace en este caso y como se soluciona?**

_(Mensaje sin texto.)_

#### Mensaje 3

**En respuesta a FLORENCIA MARIA TRINIDAD VILA · Re: Pregunta practico 6, direcciones impares · de Federico Rivero - jueves, 15 de octubre de 2026, 09:57 · Hola Florencia,**

> Bueno creo que ese ejercicio intenta utilizar direccionamiento por palabra. Es decir, que cada dirección de memoria apunta a una palabra de memoria diferente. Con ese entendido no se pisarían los resultados. En la mayoría de los ejercicios la arquitectura es direccionable de a byte (cada byte tiene una dirección diferente), y en ese caso pasaría lo que vos dijiste y no hay nada para solucionalo, lo que escribís pisaría parte del arreglo a sumar.
>
> Saludos,
> Federico

#### Mensaje 4

**En respuesta a FLORENCIA MARIA TRINIDAD VILA · Re: Pregunta practico 6, direcciones impares · de Federico Rivero - miércoles, 14 de octubre de 2026, 09:58 · Buen día Florencia,**

> Con respecto a acceder a direcciones impares de memoria, depende de la arquitectura. En las arquitecturas que vemos en este curso se puede acceder a memoria a partir de cualquier dirección (incluyendo direcciones impares). Y la respuesta a la pregunta de 'cómo funciona' es que simplemente se lee la palabra de memoria a partir de esa dirección. Ejemplo, si la memoria tiene estos valores:
>
> dir                valor
> 0x0000:       0x10
> 0x0001:       0x20
> 0x0002:       0x30
> 0x0003:       0x40
>
> Si la palabra de memoria es de 16 bits y la arquitectura es little endian, entonces al leer una palabra en la dirección 0 de memoria se lee 0x2010, si se lee una palabra de memoria en la dirección 1 se lee 0x3020, si se lee una palabra en la dirección 2 se lee 0x4030, etc. Es decir, la arquitectura te permite leer la dirección que quieras. Es trabajo del programador leer con sentido la memoria. Por ejemplo, si en el caso anterior la dirección 0 almacena un arreglo de shorts (palabras de 16 bits), entonces lo que tendría sentido sería leer la dirección 0 y la dirección 2, obteniendo las palabras 0x2010 y 0x4030 respectivamente.
>
> Algunas arquitecturas restringen el acceso a direcciones que no están alineadas con una palabra de memoria, elevando una señal de excpepción en caso de que se lea una dirección de memoria inválida (que se atiende con el mecanismo de interrupciones que se verá más adelante en el curso). En el ejemplo anterior, las direcciones válidas serían 0 y 2 y las inválidas 1 y 3. 
>
> Saludos,
>
>          Federico

#### Mensaje 5

**En respuesta a FLORENCIA MARIA TRINIDAD VILA · Re: Pregunta practico 6, direcciones impares · de MATIAS FABIAN RODRIGUEZ DIAZ - miércoles, 14 de octubre de 2026, 09:59**

> Hola Florencia.
>
> Ayer hice esa pregunta en el teórico. Se puede, pero podría ser necesario leer el resto de la palabra en otro registro no contiguo, haciendo que sea menos eficiente.
>
> Sergio decía algo así como que hay directivas para pedir memoria, y el compilador te da una dirección de memoria que cumple lo necesario para que sea eficiente.
>
> Igual esperemos la respuesta complementaria de los profes.

### Presentacion practico 6

[Abrir debate](https://eva.fing.edu.uy/mod/forum/discuss.php?d=16460)

#### Mensaje 1

**Presentacion practico 6 · de FLORENCIA MARIA TRINIDAD VILA - jueves, 8 de octubre de 2026, 19:18 · Número de respuestas: 1**

> hola! Queria preguntar si pueden subir la presentacion del practico 6. 

#### Mensaje 2

**En respuesta a FLORENCIA MARIA TRINIDAD VILA · Re: Presentacion practico 6 · de Belen Brandino - jueves, 8 de octubre de 2026, 21:32 · ya quedó disponible, saludos!**

_(Mensaje sin texto.)_
