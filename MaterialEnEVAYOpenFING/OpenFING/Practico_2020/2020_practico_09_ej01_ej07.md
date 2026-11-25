---
id: "T08_2020_practico_09_ej01_ej07"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T08"
tema: "Entrada/salida, interrupciones y DMA"
tipo: "practico_2020"
anio: 2020
numero: 9
titulo: "Práctico 9, ejercicios 1 y 7 — E/S e interrupciones"
anuncio_docente_2020: "Práctico 7, ejercicios 1 y 7"
duracion: "01:09:12"
fragmentos: 14
subtitulos: 1098
palabras: 8578
fuente_vtt: "OpenFING/Practico_2020/vtt_originales/2020_practico_09_ej01_ej07.vtt"
archivo_jsonl: "OpenFING/Practico_2020/2020_practico_09_ej01_ej07_fragmentos.jsonl"
---

# Práctico 9, ejercicios 1 y 7 — E/S e interrupciones (OpenFING 2020)

- **Tema:** T08 — Entrada/salida, interrupciones y DMA
- **Tipo:** Clase práctica (2020) | **Año:** 2020 | **Duración:** `01:09:12` | **Fragmentos:** 14 | **Palabras:** 8578
- **VTT original:** `OpenFING/Practico_2020/vtt_originales/2020_practico_09_ej01_ej07.vtt` | **JSONL RAG:** `OpenFING/Practico_2020/2020_practico_09_ej01_ej07_fragmentos.jsonl`

> **Ejercicio:** numeración de la letra 2023 (Práctico 9, ejercicios 1 y 7). En el video el docente lo anuncia como "Práctico 7, ejercicios 1 y 7" (numeración del curso 2020). Ver [`README_ejercicios.md`](README_ejercicios.md).


> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:01 – 00:05:01` | 630 | Buenas. Esta semana vamos a trabajar en el práctico 7 de entrada, salida e ... |
| `p002` | `00:05:01 – 00:10:04` | 745 | un void leer caracteres, que lea los caracteres obtenidos en datos del tecl... |
| `p003` | `00:10:12 – 00:15:12` | 710 | In de dato teclado. Ya voy tomando nota para el siguiente ejercicio que ten... |
| `p004` | `00:15:13 – 00:20:12` | 671 | El sistema debe encender el extractor toda vez que se detecte escape de gas... |
| `p005` | `00:20:14 – 00:25:12` | 687 | diseño. Este es el estado inicial. Se puede anotar de esa manera. Entonces,... |
| `p006` | `00:25:18 – 00:30:22` | 580 | que tiene 8 bits. Y el bit menos significativo, este, indica si la concentr... |
| `p007` | `00:30:22 – 00:35:22` | 569 | va a tomar solo poquitos estados, porque el char va a tomar solo el valor 1... |
| `p008` | `00:35:24 – 00:40:20` | 471 | Estoy aplicando optimizaciones al código escrito en el aire. Encender extra... |
| `p009` | `00:40:25 – 00:45:24` | 586 | Lo estoy haciendo con funciones porque no me entra el pizarrón también. Si ... |
| `p010` | `00:45:26 – 00:50:25` | 596 | sino que la tengo que hacer acá. tx igual 0, pero definirla arriba. Bueno, ... |
| `p011` | `00:50:27 – 00:55:26` | 554 | Entonces, ACK es igual a ACK OR 1. Vamos a tener el byte cualquiera. Imagín... |
| `p012` | `00:55:29 – 01:00:29` | 750 | Y luego hacen out accesorio con la variable acc. ¿Está bien? Bueno, ahí tie... |
| `p013` | `01:00:31 – 01:05:31` | 557 | Y la combinación también es un poco a gusto del consumidor. Podrían ser, bu... |
| `p014` | `01:05:32 – 01:09:12` | 472 | Que los ticks son mayores o iguales que 30. Voy a cerrar la válvula. Ir al ... |

---
## 00:00:01 – 00:05:01

Buenas. Esta semana vamos a trabajar en el práctico 7 de entrada, salida e interrupciones. Vamos a hacer el ejercicio 1 y 7. ¿Está bien? El ejercicio 1 es de entrada, salida puramente. Y el ejercicio 7 ya incorpora interrupciones. Son ejercicios... Bueno, el primero es bastante fácil, aunque vamos a ver que... Vamos a hablar de bastantes cosas que habilita este ejercicio. Y el 7 ya es un ejercicio más parecido a lo que podría ser un ejercicio de parcial o de examen, quizás un poquito más fácil, pero ya van a ver que son ejercicios con letra.

Es decir, que presentan un problema, que hay que modelarlo y resolverlo con la técnica adecuada. Así que bueno, voy a leer el ejercicio 1, que dice, se considera el teclado de una terminal de caracteres controlada por un microprocesador. El dispositivo es accesible mediante dos registros de un byte estado teclado y dato teclado, accesibles en direcciones de entrada, salida de solo lectura. El hardware coloca el valor 1 en el bit más significativo de estado teclado cuando hay un carácter disponible. Cuando se lee el carácter disponible en dato teclado, el hardware coloca el valor 0 en el bit más significativo de estado teclado.

Escribir un procedimiento que lea los caracteres y los almacene en una lista de largo variable. Entonces, este ejercicio presenta una realidad donde hay un dispositivo de entrada-salida, que en este caso es el teclado, que desea transmitir caracteres hacia la CPU. La CPU, para interactuar con el dispositivo de entrada-salida, esto ya lo vieron en teórico, lo hace a través de los registros de entrada-salida que están en la controladora. En este caso, la controladora del teclado tiene el puerto de entrada-salida estado teclado, el registro de estado teclado, que es de solo lectura, de los cuales interesa solamente el bit más significativo.

Si vemos acá, este es el bit menos significativo, el bit 0. Este es el bit más significativo, el bit 7. Y el bit más significativo indica que hay un carácter disponible. Por otro lado, está también el puerto de entrada-salida de solo lectura, dato teclado, el cual contiene claramente el carácter a escribir, o sea, el dato que quiere transmitir el dispositivo de entrada-salida hacia la CPU. Y la letra menciona que el dispositivo de entrada y salida coloca un 1 en el bit más significativo del registro de estado teclado cuando hay un carácter disponible, es decir, cuando podemos leer este registro de entrada y salida. Y al leerlo, al realizar la lectura, se coloca un 0 acá.

El dispositivo de entrada y salida coloca un 0 acá. Entonces, lo primero a... A ver, esto tenemos que hacer un... ¿Cómo se llama? Un programa de alto nivel. Es cómo realizar las lecturas y las escrituras en el espacio de entrada salida. Esto está aplicado en teórico, pero disponemos de dos pseudo instrucciones en realidad. Que son IN, que recibe un puerto. Que lo que hace es leer en la dirección de entrada salida indicada por puerto.

Y eso devuelve lo que, dependiendo del tamaño del puerto de entrada y salida. Es decir, si es un carácter, devuelve un char. Si es un puerto de 16 bits, devuelve un short. Si es un puerto de 32 bits, devolverá un int. Vamos a ponerlo así. Devuelve un cierto dato. Y después, la pseudo instrucción out... que recibe un puerto, o sea, una dirección y un dato. Y escribe, o sea, realiza una escritura en la dirección de entrada, salida, puerto, colocando estos datos.

Lo que dice la letra es que cuando se realiza un IN del estado teclado, perdón, del dato teclado, el hardware, la controladora pone un cero, coloca un cero acá. ¿Está bien? Entonces, se pide escribir un procedimiento,

## 00:05:01 – 00:10:04

un void leer caracteres, que lea los caracteres obtenidos en datos del teclado y los guarde en una lista de largo variables. Para hacer la lista, Podemos usar cualquier cosa. Esto no es parte del curso, ¿está bien? Pueden usar algún TAD como los que vieron en programación 2. O si ya realizaron programación 4 pueden usar alguna clase. Eso no es demasiado importante qué lenguaje utilizan. Mientras sea claro, ¿está bien? Entonces vamos a hacer por acá una variable global de un TAD llamado lista.

Y vamos a usar una función crearLista que supondremos... existente en el TAD, que va a darle una lista nueva. También ahí vamos a guardar los caracteres. Esto, de vuelta, no es demasiado importante la sintaxis que usen, pero que sea clara. Entonces la pregunta es, ¿cómo puede este procedimiento saber que hay un carácter disponible en datos teclados? Claramente hay que utilizar la segunda instrucción IN para leer este byte. Pero la pregunta es cuándo hacerlo. Porque si este procedimiento ejecuta, se lee el estado teclado y hay un cero en la bit más significativo de este registro, significa que en ese momento no hay un carácter disponible, pero puedo verlo más adelante.

Entonces, lo que vamos a hacer, esto va a resultar un poco extraño y le voy a explicar después por qué lo hago. Vamos a hacer un while true, o sea, un loop infinito. que lo que va a hacer es, ahora sí, en cada iteración del bucle, leer este registro de entrada y salida de estado teclado y si hay un carácter nuevo, lo vamos a leer y lo vamos a guardar en la lista. Es súper simple y por eso es que está catalogado como un ejercicio fácil, porque vamos a ver que el código es muy simple. Vamos a echar estado igual in del puerto estado teclado. Normalmente en los ejercicios solemos poner un define estado teclado, puntitos suspensivos, acá no lo hice para ahorrar un poquito de espacio.

Entonces, ¿esto qué va a hacer? Va a colocar en el carácter estado, en la variable estado, el contenido del puerto de entrada y salida de solo lectura estado teclado. ¿Y por qué tipo char? Porque es 8 bits. También esto es importante, respetar el tipo de datos del puerto que están leyendo. para que matchee. En este caso, como el char tiene 8 bits y el puerto es de 1 byte también, esto está bien. Y ahora lo que tenemos que hacer es evaluar, o sea, averiguar qué es lo que hay en este primer bit.

El bit más significativo del registro, de la variable. Eso lo que hay que hacer, se puede hacer una máscara. Lo que hay que hacer en realidad es una máscara. Es decir, utilizar el ant bit a bit, con una constante apropiada recuerden que AND es un solo AND en este caso vamos a usar la constante 0x80 y voy a poner un comentario la primera vez nomás recordando que 0x80 es en binario 1 0 0 0 0 0 0 0 Entonces, ¿qué va a hacer esto? Al realizar el AND bit a bit, esto lo pueden recordar en el práctico 2 o 3, al realizar el AND bit a bit entre esta variable y esta constante, los 7 bits menos significativos se van a igualar a 0, porque AND con 0 da A, AND 0 da 0, no importa lo que valga A.

Y lo único que va a dejar este AND bit a bit es el valor del bit más significativo. O sea que esto puede devolver o la constante 0, O sea, el valor 0 si el bit más significativo de estado teclado era 0. O el valor 0x80 si este bit varía 1. ¿Está bien? Pueden verificar las cuentas de ustedes y ver que son esas dos opciones dependiendo del bit más significativo. En el caso de que el bit más significativo valga 1, este AND va a dar 0x80 y eso va a evaluar a positivo. No es necesario ponerle igual a igual nada porque en C todo lo que no sea 0 evalúa a positivo.

O sea que si el bit más significativo está prendido, vale 1. este if va a entrar acá adentro, ¿está bien? Se va a ingresar adentro del if. O sea que esto significaría que hay un carácter nuevo para leer. En caso de que haya un carácter nuevo para leer, hay que leerlo, efectivamente.

## 00:10:12 – 00:15:12

In de dato teclado. Ya voy tomando nota para el siguiente ejercicio que tengo que achicar la letra un poco. Porque claramente no. El otro ejercicio tiene más código, no me va a entrar. Character igual in data teclado. De nuevo es el tipo char porque es un solo byte. Y ahora simplemente agregarlo a la lista. Vamos a hacer alguna función del tab lista. Insertar en la lista L el carácter.

Cierra el if, cierra el while, cierra la función. Entonces, el código del ejercicio es este. Es simplemente cómo interactuar con los dispositivos de entrada y salida. En este caso, a través del int. Y tomando nota de que la letra dice que no es necesario escribir este registro en cero, no es necesario decir, ah, ya lo leí e informo al registro en esta salida que ya lo leí escribiendo un cero acá, sino que automáticamente ya leyendo el registro.

el byte de entrada-salida del dato teclado, el hardware se encarga de colocar un cero acá. O sea que la siguiente vez que lea, en dos iteraciones siguientes del loop, no voy a entrar al if a menos que haya dos caracteres nuevos. Es decir, yo verifico que hay un char nuevo y al hacer este int, ya me estoy asegurando que en la siguiente iteración, al leer este estado, el bit más significativo va a leer cero. O uno en caso de que el teclado haya procesado un carácter nuevo. Por temas de tiempo, eso es poco probable que pase porque el dispositivo de entrada y salida es razonable que demore en procesar dos caracteres nuevos, lo que uno demora en apretar dos teclas, que es mucho más lento que lo que se demora en hacer un loop en una CPU.

¿Está bien? Bueno, iba a decir eso y por otro lado comentar un poco sobre este while true. Que en realidad, si ustedes escriben esto y lo ejecutan, bien, su CPU va a obtener los caracteres desde la entrada, salida y guardados en la lista. Pero la CPU así, si ustedes están en un contexto como el del obligatorio, donde tienen un monoprocesador y no hay ningún sistema operativo ni nada, parecería como que la CPU se va a colgar. Porque esto va a estar ejecutando siempre. Bueno, eso a priori es cierto. En realidad no he pensado decir más nada acá, sino que cuando den sistemas operativos van a hablar un poco de procesos y de cómo un proceso que realice esto puede coexistir con otros procesos ejecutados al mismo tiempo.

Y también es un poco motivador para notar que esto en realidad no hay que hacerlo así en la vida real. En la vida real Este tipo de bucle para verificar si un bit de entrada-salida cambió de valor, que se llama polling, no tiene mucho sentido. Por este tipo de cosas, por la complicación que exige estar leyendo todo el tiempo, es que se recurre a las interrupciones. Es mucho más práctico que el dispositivo de entrada-salida avise a la CPU cuando hay un byte nuevo para leer. ¿Está bien? Espero que se haya entendido eso.

Tengo impulsos de preguntarle a la clase A si entendieron, pero claramente no va a ser muy efectivo. Bueno, este es el ejercicio 1. Voy a leer el ejercicio 7, que es el próximo a hacer. Y van a ver que es un poquito más complicado y trata sobre interrupciones y también va a permitir hablar bastante sobre interrupciones. Ejercicio 7. También es un problema. Va a explicar una realidad y la vamos a modelar correspondientemente. Se desea controlar el escape de gas en una fábrica de recarga de garrafas. También el contexto es una fábrica de recarga de garrafas.

Por ese motivo se instala un sistema de seguridad controlado por un procesador utilizado en forma dedicada. El sistema está formado por un sensor de gas, un extractor y una válvula de corte. El sensor controla la concentración de gas en el ambiente. Es posible conocer si la concentración de gas es peligrosa o no consultando el registro de entrada-salida del sensor. El extractor y la válvula pueden controlarse manipulando el registro de lectura-escritura asociado a ellos. Una vez cerrada, la válvula sólo puede abrirse manualmente.

## 00:15:13 – 00:20:12

El sistema debe encender el extractor toda vez que se detecte escape de gas, o es decir, que la concentración de gas es peligrosa, y apagarlo cuando el escape culmine. Si el escape persiste por más de 30 segundos, se debe cerrar la válvula y apagar el extractor cuando el escape haya finalizado. Voy a leer hasta ahí, después continúo leyendo sobre el resto del tema. de la especificación que habla un poquito sobre cómo funcionan los dispositivos de entrada y salida y cuáles son los registros a utilizar. Pero voy a parar un poquito para hablar de cómo vamos a modelar el problema.

Primero que nada, mencionar que como esto es un procesador dedicado, Nosotros vamos a... Eso significa que el procesador que vamos a utilizar solo va a ejecutar nuestro programa y nada más. O sea que en ese caso no hay problema de utilizar una estructura de while true como la que escribimos en el ejercicio anterior. Los problemas de interrupciones que... que son contra procesadores dedicados, se espera que tengan un programa principal que sea un while true. ¿Por qué? Porque todo el código que va a ejecutar ese CPU va a ser el que vamos a ejecutar, a escribir nosotros.

Y si escribimos un procedimiento que empieza y termina, el CPU tiene que ejecutar algo a continuación y va a ejecutar basura, como lo vieron en el obligatorio. Pero dejando eso de lado, Quería modelar un poquito con la máquina de estados, que es una buena manera de trabajar este tipo de problemas, porque son problemas que responden a eventos externos. Mucha parte del tiempo consiste en estar realizando tareas repetitivas o esperando un evento de entrada-salida externo, para lo cual hay que caer en bucle infinito. Y esperar una interrupción. Entonces, ese tipo de problemas que se ejecutan con un bucle gigante, es útil manejarlos con una máquina de estados.

Es práctico modelarlos con una máquina de estados. Entonces, el problema dice que al inicio, cuando encendemos el sistema, la concentración de gas es segura. O mejor dicho... no hay escape de gas. Cuando se prende el sistema, se asume que no hay escape de gas. Estando en este estado, lo que se debe hacer es ir verificando permanentemente el puerto sensor. Y si el bit menos significativo, como dice la letra, está encendido, significa que la concentración es peligrosa.

Si la concentración es peligrosa, se debe encender el extractor Y por ahora vamos a poner solo eso, encender el extractor para intentar apaciguar el escape de gas. Entonces, si estamos en estado seguro y ocurre el evento concentración peligrosa, esta anotación la voy a explicar. Lo de la izquierda es el evento que desencadena la transición y lo de la derecha es qué hay que hacer en caso de detectar la transición, o sea, detectar el evento. En este caso son dos cosas, pero por ahora voy a poner una. Uno, encender extractor y vamos a ir al estado peligroso.

¿Está bien? En ese estado Hay dos maneras de salir de este estado. La letra dice que si el escape de gas persiste por 30 segundos, o sea que de alguna manera hay que medir esos 30 segundos y ahora vamos a hablar de eso. En ese caso hay que cerrar la válvula y esperar a que la válvula sea abierta manualmente. La interpretación de qué significa ser abierta manualmente, por lo menos la que le doy yo, es que el sistema tiene que estar reseteado externamente. O sea que en caso de que encontrar que la concentración de gas persiste por más de 30 segundos, vamos a poner escape por más de 30 segundos.

En ese caso lo que tengo que hacer es cerrar la válvula y me voy a ir a un estado que le voy a llamar válvula cerrada hasta en espera de este estado no voy a salir en espera hasta que se resete el sistema Cuando se resete el sistema, el sistema va a reiniciar el estado seguro por

## 00:20:14 – 00:25:12

diseño. Este es el estado inicial. Se puede anotar de esa manera. Entonces, voy a leer un poquito más de la letra porque la letra va a mencionar cómo podemos medir el tiempo. La letra dice, bueno, hablé un poquito sobre los puertos de entrada y salida. El sensor está ubicado en la dirección de entrada, salida, sensor. El bit 0 tiene el valor 1 si la concentración de gas es peligrosa y el valor 0 cuando no lo es. Los bits del 1 al 7 son reservados. El extractor y la válvula se controlan mediante la dirección de entrada-salida accesorio, donde el bit 0 se setea a 1 para encender el extractor y 0 para apagarlo, y el bit 1 se setea a 0 para cerrar la válvula.

Los bits del 2 al 7 son reservados. Escribir todas las rutinas necesarias para implementar el sistema de seguridad en un lenguaje de alto nivel. Y ahora viene la parte de medir el tiempo. Dice, se dispone de un reloj externo que genera una interrupción cada 10 Hz que es atendida por la rutina tiempo. Entonces tenemos un timer. Y esto con una interrupción que va a ejecutar con frecuencia 10 Hz. O sea, una vez cada 0,1 segundo. Y esto es muy clásico. Nosotros vamos a tener un cierto código que va a ser nuestro main, que va a estar en un bucle infinito.

Y por otro lado vamos a tener una interrupción, que es el timer, que se va a invocar una vez cada 10 segundos. Perdón, 10 veces por segundo, o sea, una vez cada 0,1 segundo. Esa interrupción, entonces, ¿para qué nos va a servir? Va a interactuar con el programa principal a través de variables. Y en particular el timer es muy clásico. Normalmente siempre se utiliza de la misma manera, que es llevar una cuenta en una variable de cuánto tiempo pasó. Es decir, podemos inicializar una variable en el main con el valor cero y desde ese momento sabremos cuánto tiempo pasó desde que se inicializó la variable. Porque si en la rutina timer se le incrementa el valor en una, si en cierto momento el valor de esa variable vale 10, sabremos que pasó un segundo porque se invocó en la rutina de interrupción 10 veces.

Entonces esa descripción que la hice señalando el aire, digo, todavía no escribí nada, era para mencionar que en este diagrama de estados, otra de las cosas que voy a tener que hacer cuando pase al estado peligroso es inicializar el timer. O mejor dicho, inicializar el tiempo. Esto que es, es tomar una variable y cargarla con cero. Y, por ejemplo, incrementarla de uno en uno en el timer, en la interrupción del timer. Cosa de saber que una vez que pasé de estado peligroso a válvula cerrada, una vez que sepa, perdón, que yo sigo en este estado peligroso y la variable tiene un valor que me dice que pasaron 30 segundos, yo pueda moverme de peligroso a válvula cerrada.

¿Está bien? Así es como se interactúa con los dispositivos de entrada y salida para obtener información del mundo real. Otra manera de salir del estado peligroso es simplemente que la concentración del gas deje de ser peligrosa. O sea, vamos a poner acá concentración no peligrosa. Y en ese caso lo que hay que hacer es apagar el extractor nomás. Eso es para volver de peligroso a seguro. Y luego en válvula cerrada en realidad hay una autotransición que ocurre cuando la concentración deja de ser peligrosa porque acá también hay que apagar el extractor.

La letra dice, por más que cerramos la válvula, de todos modos hay que mantener el extractor encendido hasta que... hasta que la concentración del gas deje de ser peligrosa. O sea que voy a poner también concentración no peligrosa. Apagar extractor. Bien. Voy a dejar esta parte para el código, que me va a llevar probablemente dos pizarrones. Y voy a anotar en chiquito acá la parte de los puertos de entrada y salida. Porque dice que está el puerto de entrada y salida sensor,

## 00:25:18 – 00:30:22

que tiene 8 bits. Y el bit menos significativo, este, indica si la concentración es peligrosa. Y después está, este es el puerto, hay que aclarar, es de solo lectura. Qué horrible que me quede escribido en este lado, pero si me paro acá, no salgo en el video. accesorio después está el puerto entrada salida de lectura escritura accesorio ahora vamos a ver por qué es importante la lectura escritura que es también de un byte y tiene en el bit menos significativo eso no lo tengo escrito creo que en el bit menos significativo se controlaba el extractor Sí.

El bit 0 se setea a 1 para encender el extractor y 0 para apagarlo. Este es el extractor. Y el bit 1 es la válvula. El bit 1 se setea a 0 para cerrar la válvula. 0, cierra. Y acá 1, abre. Está bien, van a tener que girar un poco la cabeza para leer esto, pero sepan disculpar. El resto de los bits son reservados. ¿Qué significa esto?

Que no los podemos escribir. O sea, el registro del controlador, de entrada a salida, se reserva esos bits del registro para uso interno y no los podemos sobreescribir. En el caso del registro de solo lectura no hay problema porque solo lo vamos a leer, o sea, no podemos escribirlo. Pero en el caso del registro de lectura-escritura es un poquito más complicado. Porque si yo quiero escribir el bit 0 o el 1, no puedo simplemente hacer un... Mi única instrucción es out, es la única que yo le mando un byte entero. O sea que no hay manera de solo escribir estos dos bits. Lo que se hace de esa manera es leer el registro entero y realizar una máscara para cambiar solo el valor de estos bits y luego escribir el byte entero.

O sea que yo estaría recordando lo que hay en los bits más significativos, en los 6 bits más significativos, le sobre escribo el valor del bit 1 y 0 Y luego escribo ese byte entero en el espacio de otra salida. De esa manera vuelvo a escribir lo que había. Bueno, vamos a escribir el código. Ahora cuando escribe el código le va a quedar, espero que quede súper claro, por qué es beneficioso mantener esta estructura de de máquina de estado porque pasar de una máquina de estados a código de interrupciones a un código de esta forma con loop infinito es súper sencillo o es bastante sencillo voy a dejar algún espacio para constantes y variables tratar de escribir con un poco de letra un poco más chica void main y bueno algunas cosas Voy a dejar un poco de espacio de inicialización.

Y vamos a empezar el while true. Lo primero que nada es que la inicialización va a precisar una cierta variable que por ahora la voy a poner acá, pero cuando llegue a la parte de interrupciones vamos a discutir un poco dónde tiene que ir esa variable, que va a ser el estado. Vamos a ponerlo así. CHAR estado igual estado seguro. Y esto es una constante que se puede definir acá arriba. Ya lo tengo en lugar así que lo voy a hacer.

Vamos a hacer un DEFINE estado seguro Igual, no, no va igual a nada. Vamos a ponerle 1. Al estar seguro. ¿Por qué char acá? Esto es como una cosita de arquitectura de, bueno, si voy a tener una variable que

## 00:30:22 – 00:35:22

va a tomar solo poquitos estados, porque el char va a tomar solo el valor 1, 2 o 3. Bueno, tiene sentido utilizar una variable con pocos bits para ahorrar un poquito. No es que sea necesario, pero los docentes de arquitectura vemos con buenos ojos utilizar los tipos de datos apropiados para guardar la cantidad de datos que corresponde. Lo que quiero decir es que no es que ahorrar 3 bytes o 7 bytes vaya a ser importante en la computación de hoy en día. Pero sí demuestra que ustedes entienden que como estos son solo 3 valores, con un char me da. Si tuvieran variables de 2 bits, usarían variables de 2 bits. Pero como la más chica que da C es de 8, usen una de 8. Bueno, entonces en estado voy a dejar un poquito de código acá, pero la estructura de operar con una máquina de estados es que te queda un while de un switch.

Es decir... while true es un loop que vamos a ejecutar siempre y después lo que hagamos depende del estado en el cual estemos y eso ordena bastante el código porque si ustedes empiezan a usar variables booleanas para decir estoy en estado seguro o estoy en estado peligroso Después en realidad lo que tienen que implementar para hacer algo parecido a esto es codificar los estados con esas variables booleanas. Y créanme que queda complejo. Lo pasa seguido de que se saltean algún caso. O algún caso sería alguna combinación de esas variables booleanas que no están considerando.

Utilizar un switch case ayuda mucho. Porque las opciones son o esta, o esta, o esta y listo. Y una variable sola. Entonces vamos a hacer switch estado. Y si estoy en el estado seguro, ¿qué tengo que hacer? Tengo que verificar si la concentración es peligrosa. Esto en realidad tendría que hacer un int de la variable sensor para chequear el bit cero y ver si la concentración es peligrosa y lo podría hacer acá, pero como en realidad habiendo hecho la solución ya sé que lo voy a tener que hacer en casi todos los estados, lo voy a poner acá arriba.

Antes del loop, antes del switch, voy a hacer un char. vamos a ponerle concentración cons igual perdón, vamos a cambiarle esto voy a hacer un boolean directamente no, vamos a las variables char concentración igual in del puerto sensor este sería la valía de sensor y ahora quiero un boolean peligroso concentración AND 1 está bien en realidad este byte es el contenido del registro de lectura Detrás salida sobre lectura.

Y esta es la variable AND 1. Yo tengo un booleano ahí que... Que lo que hace es... Tomo este byte entero. Le hago el AND con el valor 1. Al hacer el AND bit a bit con el valor 1, eso va a mandar a cero todos los bits más significativos. Y luego el booleano va a ser true si lo que hay acá es 1 o false si lo que hay acá es 0. ¿Está bien? Entonces, ahora sí. Si peligroso...

Si estoy en estado seguro y la concentración de gas es peligrosa, tengo que hacer estas dos cosas. Encender el extractor, iniciar el tiempo y cambiar de estado. encender extractor lo podemos hacer con una función vamos a ver si funciona apagar extractor no, perdón, es encender en este caso

## 00:35:24 – 00:40:20

Estoy aplicando optimizaciones al código escrito en el aire. Encender extractor. Porque además no me da el espacio. Y ahora lo voy a escribir ahí arriba. Encender extractor. Inicializar el tiempo. O sea que vamos a tener una variable tix. Igual cero. Que ahora también la voy a inicializar por acá. Pero después vamos a ver que va en otro lado. Int tix. igual 0 tics igual 0 para inicializar los tics del timer y moverme de estado esto va a ser estado igual estado peligroso y listo y ahí estaré terminando este caso del switch case La función de sender extractor capaz que la hago por acá.

Más adelante. Ahora vamos a continuar con el switch case. Acá arriba. ¿Está bien? Esto sigue acá. Case. Estado peligroso. que la vamos a definir acá arriba define estado peligroso y ya podríamos poner la segunda variable también estado peligroso 2 y define estado válvula cerrada que vamos a ponerle solo v corta cerrada Bien, entonces si estoy en el estado peligroso, tengo dos condiciones para irme de ese estado, o sea que tengo dos cosas para verificar.

Uno, que la concentración no sea peligrosa, que es lo primero que vamos a verificar. If not peligroso. Eso estoy acá. Vamos a llamar a la función apagarExtractor. Que también lo voy a hacer después. Tenemos encenderExtractor y apagarExtractor para hacer más adelante. Y moverme de estado. Estado igual estadoSeguro. Y ahora, si la concentración seguía siendo peligrosa, o sea que no se dio esta transición, vamos a verificar si se da esta.

Hay que verificar si los tics son mayores que cuánto. Porque este tics todavía no lo utilicé, pero se va a incrementar en la interrupción del timer. Es decir, que va a aumentar a razón de 10 veces por segundo. O sea, tics igual 10 equivale a un segundo. O sea, que si yo quiero 30 segundos, tengo que esperar a que tics sea por lo menos mayor o igual que 300. Si tics mayor o igual que 300... Y acá, algo que solemos hacer en la asignatura es usar una constante.

Es decir, ponerle acá 30 segundos a esto. Y definirlo también acá arriba. Esto es un tip de prolijidad que después creemos que a ustedes les, o por lo menos a mí me parece, que les ayuda cuando hacen las soluciones, les ayuda a leerlas. Y también nos ayuda a nosotros a corregir. Eso seguro. Porque no solo de arquitectura y del hombre, también damos buenas prácticas de programación acá. 30SEG, 300. Bien, entonces cuando lleguen acá va a ser si TIX es mayor o igual que 300, se va a haber dado esta transición.

El escape es por más de 30 segundos. En ese caso hay que cerrar la válvula, que también lo vamos a hacer con la función.

## 00:40:25 – 00:45:24

Lo estoy haciendo con funciones porque no me entra el pizarrón también. Si no... Cerramos válvula. El timer no me interesa y puedo moverme al estado válvula cerrada. Estado igual... Le he puesto estado allá arriba. B cerrada. ¿Está bien? Y ahora break para salir de este case. Por último, tengo que estar en estado válvula cerrada, case, estado B cerrada. Si notan algo de lo que estoy haciendo, la resolución del problema estuvo acá.

Lo que estoy haciendo ahora es traducir esa máquina de estados a código. Pero en realidad no estoy pensando lo que tiene que hacer este código. La parte de pensar la hice acá. De decir, bueno, está así. ¿Cómo muevo este sistema? Si estoy en estado seguro y viene la concentración peligrosa, me muevo de estado. Me acuerdo de inicializar el tiempo. Si hay más de 100 segundos, me muevo acá. Y luego estoy básicamente copiando. De un lenguaje no de programación a un lenguaje de programación.

Acá la única transición es una autotransición, o sea que no me voy a mover más de este estado. Y digo, si la concentración es no peligrosa, tengo que apagar el extractor. y break switch y el while ven acá termina el main esto sería switch el fin del switch y acá sería el fin del while ahora después hable un poquito sobre esto sobre esta parte del final porque esto en realidad va a quedar continuamente apagando el extractor después hablamos un poquito sobre eso Entonces el main sería así. Ahora vamos a hablar un poquito de las interrupciones.

Tenemos que implementar la interrupción del timer, que es una sección de código chiquita. Y vamos a poner void. También importante que las interrupciones no devuelvan nada. La palabra reservada interrupt. Y el nombre de la rutina, que en este caso se llamaba timer. algunas cosas. Recuerden que las rutinas de interrupción siempre void porque no devuelven nada. Esta palabra reservada es para ayudarnos a la corrección también. Saber, bueno, esta es una interrupción, no se puede invocar desde el software, se invoca desde el hardware y no recibe parámetros.

Porque el hardware no le pasa parámetros a la CPU. En todo caso, si le quiere transmitir una información a la CPU se hace a través de los registros de entrada y salida, no a través de parámetros en la interrupción. Acuérdense, el dispositivo de entrada-salida coloca un 1 en la señal INT-R o INT. La CPU detecta esa señal y realiza el mecanismo que va a invocar esta interrupción. Y el mecanismo no incluye parámetros por ningún lado. El mecanismo es enmascarar las interrupciones, verificar cuál fue el dispositivo que interrumpió, buscar la dirección de la rutina. preservar el contexto en caso de que la CPU tenga un contexto que preservar y saltar a la rutina de interrupción correspondiente.

En nada de esos cinco pasos hay algo que implique pasar parámetros al timer o a la interrupción en cuestión. Entonces, acuérdense, algo que es eliminatorio en estos ejercicios es ponerle variables a la interrupción. Bueno, entonces... La interrupción del timer, en este caso, no va a ser nada más que tics++. Después podemos hacer un poquito de verificar correctitud, a ver si habrá que ponerle un if dependiendo del estado. Si no, ahora lo vemos, después lo vemos. Pero a priori, solo quiero que cuente. Entonces, algo importante acá es que como esta variable está utilizada tanto en la interrupción del timer como en el main, Esta definición no la puedo hacer acá,

## 00:45:26 – 00:50:25

sino que la tengo que hacer acá. tx igual 0, pero definirla arriba. Bueno, pongamos que la inicial hice dos veces, pero la definí acá arriba. Entonces puede ser utilizada tanto en el main como en la interrupción. Es una variable global del sistema. importante no definirla acá también se entiende otra cosa realizar es la instalación de las interrupciones usted está en una máquina dedicada Le dan un reset al sistema. O sea, lo prenden, por decirlo de una manera. Y el sistema empieza a ejecutar el código que ustedes escribieron.

Porque es una máquina dedicada. No hay más código en el sistema. Empieza a ejecutar esto. Al inicializar una máquina, la máquina tiene las interrupciones deshabilitadas. Cuando llegan al main, tienen que habilitarlas ustedes. Es decir... tienen que invocar a lo que se llama la instalación de las interrupciones. Eso lo vamos a ver en bajo nivel. Cómo sería realizar las configuraciones necesarias para que cuando el timer interrumpa se ejecute efectivamente esta rutina. Luego inicializar las variables y eventualmente antes del while llamar a la función Tenía que haber dejado un lugarcito acá.

Llamar a la función enable para habilitar las interrupciones. Esto de vuelta es una pseudo instrucción. La usamos nosotros en arquitectura. No es que exista de verdad. Esto lo que decimos es habilitar interrupciones. que sería esto es poner en uno o poner en cero dependiendo del desactivo por nivel bajo alto el bit de las flags que indica que las interrupciones están habilitadas si la máquina fuera ¿Cómo se llama?

Fuera no dedicada, entonces lo que ustedes tienen que asumir, lo que ustedes saben, es que antes de este código se ejecutó otra cosa. Antes de este código se ejecutó el código de asigno operativo, por ejemplo. Entonces, si ustedes tienen que instalar rutinas adicionales, antes que todo, o sea, arriba del todo, al empezar, tienen que llamar a la función disable. Para deshabilitar las interrupciones. Ustedes no pueden inicializar interrupciones y inicializar variables en la interrupción con las rutinas habilitadas. En particular, la instalación no se puede hacer con las rutinas habilitadas. Entonces tienen que invocar el disable, instalar las interrupciones, inicializar las variables y luego inicializar las interrupciones.

O habilitarlas, mejor dicho. En este caso, como es una máquina dedicada y el sistema inicia con las interrupciones deshabilitadas, no es necesario escribir esto. ¿Está bien? Eso quería escribir. Recuerden que antes del while true en general siempre van a tener que poner un enable para habilitar las interrupciones. Lo que nos faltaba ahora era escribir esas funciones chiquititas. que van a operar con la entrada salida, les había dejado después para después porque no me daba el espacio, así que vamos a ponerlas por acá, tenemos la función encender extractor que tiene que hacer?

tiene que colocar un 1 en el bit menos significativo del puerto entrada salida accesorio, está bien? Entonces eso no es una sola instrucción porque como les comenté hoy más antes el registro entre lectura y escritura hay que leerlo pasarle por arriba el valor de este bit y después volver a escribirlo. Vamos a poner char accesorio vamos a ponerle acc igual in del puerto accesorio luego una máscara para habilitar, o sea, para setear el bit 0 de este byte. Entonces, ¿qué máscara puedo hacer yo para colocar un 1 acá? Si quiero colocar 0 es fácil, es un AND con 0 en ese lugar. Perdón, AND con 0 en todos los demás. AND con 1 en todos los demás.

Si quiero colocar un 1 acá, tengo que poner un OR.

## 00:50:27 – 00:55:26

Entonces, ACK es igual a ACK OR 1. Vamos a tener el byte cualquiera. Imagínense un byte que tenga esto. O sea, un byte con bits aleatorios. Y al hacerle el OR bit a bit con algo que es 0, 0, 0, 0, 0, 0, 0, 1, que es lo que estoy realizando acá, esto va a dejar todos los bits más significativos como estaban. Y en la posición del bit menos significativo va a escribir un 1, porque acá no importa lo que hubiera, OR con 1 da 1. Entonces esto en definitiva deja igual todos los bits de la variable ACC, excepto el bit menos significativo que le pone un 1.

Ahora le vamos a hacer out accesorio con el valor ACC. También esto es el encender extractor. La función apagar extractor es muy similar. Vamos a hacer acced igual in de accesorio. Y ahora tenemos que escribir un cero. Esta parte es un poco más interesante. Un cero en el bit menos significativo.

En clase, cada vez que preguntamos esto, lo primero que pasa es alguien que dice, ah, un or con cero. No, porque si acá era un or con uno, acá era un or con cero. Pero no, or con cero no hace nada. ¿Está bien? Or con cero deja lo mismo que estaba. Escribir un cero es un poquito más complicado. Hay que hacer un AND dejando todos unos en la posición que yo no quiero modificar y cero en la que yo quiero modificar. Entonces, de vuelta, agarremos el ejemplo anterior.

Un byte cualquiera. Y yo le quiero poner un... Vamos a ponerle uno acá. Yo quiero ponerle un cero en el bit menos significativo. Y tengo que hacerle un AND bit a bit con algo que deje los primeros siete bits iguales. eso es AND con 1 y luego 0 en el bit menos significativo de forma tal que yo hago 0 AND 1 0 1 AND 1 1 1 AND 1 1 así en definitiva donde haya unos queda exactamente lo que estaba arriba y en el bit menos significativo escribo 0 o sea lo esfuerzo a 0 importante. Los siete primeros quedan iguales.

El cero baja cero forzado por esta máscara. Entonces, ¿qué constante es esta? Bueno, en decimal, capaz que tienen que hacer unas cuentas, pero en hexadecimal es súper fácil. 0XFE. ¿Está bien? F porque es este y esta es E1110. 14. Luego hacen out al puerto de entrada y salida de lectura, escritura y accesorio. Con esta constante. Con esta variable. Y así es que apagan el extractor.

Después nos queda una función más. Acá tenemos el encender extractor, el apagar extractor, el apagar extractor y queda cerrar válvula. Va a ser igual porque es el mismo puerto entrada-salida. Luego lo que hay que hacer es escribirle un 0 en el bit 1. Bueno, si llamamos este 1 es el bit 2. No me acuerdo como se llama la letra. Típicamente este es el bit 0 y este es el bit 1. Y el de acá es el bit 7. Tiene que poner un 0 en el bit 1. O sea que vamos a hacer una constante muy parecida a esta.

Solo que el AND tiene que ser... FD. ¿Está bien? Porque es 11111101. Y esto es la D13. ¿Está bien?

## 00:55:29 – 01:00:29

Y luego hacen out accesorio con la variable acc. ¿Está bien? Bueno, ahí tienen las funcioncitas esas para operar con entrada-salida, por lo menos para este ejercicio. Quería comentar un par de cositas. Esta canción tiene algunas sutilezas en algunas partes que me parece que vale la pena comentar. En primer lugar es que acá este tics nunca lo cambiamos.

Nunca se hace un if para ver si hay que aumentar. Siempre se aumenta. O sea que mientras esté en el estado de estado seguro, esta variable tics va a estar aumentando. Tics puede valer muchísimo. Si yo me quedo en estado seguro minutos u horas, esta variable tics va a seguir aumentando, aumentando, aumentando. Eso no importa. Porque recién vamos a empezar a contar a partir de transición. Cuando el estado es peligroso, yo enciendo el extractor y acá aprieto tics igual cero. A partir de acá es que me voy a estar cambiando de estado.

A estado peligroso. Entonces este if tics mayor o igual que 30 segundos está a salvo porque se empieza a contar los 30 segundos a partir de que yo hago la transición hacia el estado peligroso. Eso es una cosa que quería comentar. Otra cosa que quería comentar es qué pasa en el estado B cerrada, válvula cerrada. Yo me quedo en el estado permanentemente, o sea que la CPU va a estar ejecutando este loop y entrando en este switch todo el tiempo. Y cuando la concentración deje de ser peligrosa, esto va a estar apagando el extractor todo el tiempo. Eso a priori...

Da un poquito de ruido, pero no tiene por qué tener nada malo. El problema no dice que no se puede escribir todo el tiempo el puerto de solo escritura. El puerto de trasalía de lectura y escritura. Así que no hay problema de esto. En caso de que el problema dijera que una vez que se apaga el tractor no se puede volver a escribir el puerto. Bueno, bastaría comprar una variable recordando que ya la escribí. Y no volver a entrar a ese if. Eso es algo que se podría hacer. Aparte de esas cuestiones de este código en particular, hay otra cosa que quería mencionar, que es una pregunta que nos hacen todo el tiempo y que es muy pertinente en este tipo de ejercicios, que es dónde colocar la lógica de estos problemas.

Porque se puede hacer todo en el main, todo en la interrupción o una combinación entre el main y la interrupción. La lógica siempre en el main, siempre se... Perdón, voy a empezar por un caso extremo, un caso diferente. Si la máquina es no dedicada, en ese caso no van a poder hacer la lógica en el main porque no va a haber un while true. Si la lógica es no dedicada, si la máquina es no dedicada, ustedes no van a tener un while true porque su programa tiene que empezar, terminar... Y dejarle la CPU a otras tareas de otros programas que estén ejecutando en este sistema no dedicado.

Entonces, en ese caso, sí o sí, la lógica tiene que estar en las interrupciones. En el caso de la máquina no dedicada. Cuando la máquina es dedicada a la tarea, como en este caso, tienen que tener while true. Y pueden, les decía, optar por una combinación de la lógica o por la lógica en el main o en la interrupción. Y acá sí. La lógica en el main... Siempre la pueden hacer, porque peor caso la interrupción puede tener una bandera que diga se ejecutó la interrupción y el loop del main verificar esa bandera y básicamente estaría como inyectando el código de la interrupción en el main. O sea que la opción de escribir la lógica en el main siempre está.

La opción de escribir la lógica en las interrupciones depende un poco de qué interrupción sea. El timer se ejecuta periódicamente. O sea, estas evaluaciones de estados se podrían hacer en el timer y no habría mayor problema en este problema. Algunos otros problemas tienen interrupciones que se ejecutan no periódicamente, sino que depende de eventos externos que se pueden ejecutar una vez, dos veces o sin ningún tipo de regularidad. En ese caso no pueden poner la lógica ahí. Depende del problema.

O sea, depende del problema, de lo que quieren hacer en la interrupción, si pueden poner la lógica ahí o no. O sea, que eso no les pueda dar una receta general.

## 01:00:31 – 01:05:31

Y la combinación también es un poco a gusto del consumidor. Podrían ser, bueno, este problema tiene una variante donde esta transición, donde el verificar... que yo esté más de 30 segundos en el estado peligroso, se haga dentro del timer. Porque esto es una cosa que depende del timer. Imagínense esto. Imagínense sacar un poco esta lógica acá. Sacar un poco este del SIF. Y acá en timer preguntar. Si estoy en estado peligroso, tics más más. Y ahí me fijo.

Si los tics son mayores o iguales a 30, cierro la válvula y me muevo al estado de válvula cerrada. Eso es algo que pueden hacer. Lo voy a hacer, ¿saben qué? Lo voy a hacer ahora porque eso da lugar a una discusión interesante. Estoy improvisando acá. Voy a poner este código acá abajo. Vamos a dar if. Estado peligroso. Estado. Igual, igual.

Estado peligroso. Debería ponerle una advertencia a esto que estoy diciendo ahora porque voy a entrar en tópicos un poco más complejos. O sea que pueden rever esta parte del práctico después de haber hecho algunos ejercicios. Si el todo es peligroso, tics más más. Si los tics son mayores o iguales a 30 segundos, Estoy copiando el código de arriba. Cerrar válvula. Y el estado me muevo a... Válvula cerrada.

Cierro, cierro. Y borro esta parte de acá. ¿Está bien? Bueno. Primer cosa que hay que arreglar un poquito de esto es que ahora estado es una variable global. Estado la estoy usando en la interrupción. Entonces ya no puedo definirla acá. Si voy a poner... Si no hay que definirla acá. char estado igual estado Seguro.

Bien. Es una variable global ahora. Se utiliza tanto en el main como en el timer. Y a priori parece como que funciona bien, ¿no? Porque bueno, ustedes tienen este loop infinito donde esta parte de la máquina de estados la evalúan acá. Y esta interrupción, la interrupción evalúan la otra transición. Yo incremento los ticks siempre. Y si estoy en más que 30 segundos, hago la otra transición y me voy en estado de cerrada. Ahora, ¿qué es lo complejo de trabajar de esta forma con interrupciones?

Lo complejo de trabajar con interrupciones de esta manera es que Lo complejo de trabajar con interrupciones en general es que la interrupción puede ocurrir en cualquier momento. Ustedes saben que la CPU evalúa que existe una interrupción o no al final del ciclo de instrucción. O sea que entre cualquier dos instrucciones de nuestro código puede aparecer una interrupción. En particular hay un lugar de este código donde si aparece una interrupción hay problema. Si yo estoy acá... Imagínense que estoy ejecutando esa parte del código. Y me interrumpen.

Y me interrumpen y yo salto a ejecutar el timer. Es true que estoy en estado peligroso. Es verdadero porque estoy acá. Aumento los ticks. Imagínense que justo es el tick número 30. O sea, a la misma vez ocurrió que dejó de haber estado peligroso, la concentración bajó, pero yo no llegué a actualizar esta variable aún. Entonces, si bien es cierto que la concentración no es peligrosa realmente, mi programa todavía no se enteró, o sea, no le llegó a actualizar. En particular no se enteró en la rutina de interrupción. Entra a este if, a este tics, si justo se daba también

## 01:05:32 – 01:09:12

Que los ticks son mayores o iguales que 30. Voy a cerrar la válvula. Ir al estado peligroso, al estado válvula cerrada. Salir de la interrupción. Continuar ejecutando esto. E ir al estado seguro con la válvula cerrada. ¿Está bien? O sea, es un caso que no se debería dar. Es un caso que no estaba modelado en la máquina de estados. Cerré la válvula y me quedo acá en el estado seguro. Tengan cuidado cuando hagan este tipo de problemas, porque sucede, y es uno de los problemas que más comúnmente aparecen, que no verificar las variables en lugares correctos y tener lógica mezclada, que puede complicar en caso de interrumpir en lugares oportunos.

les puede traer problemas. La manera de solucionar esto acá es antes de realizar, si hubiéramos hecho la lógica así y quisiéramos dejarla así y que funcione, antes de evaluar estado peligroso habría que poner un disable y al finalizar un enable de nuevo. O sea, Hacer toda esta parte sin interrupciones. Cuestiones de que no me interrumpan en ese momento y me rompan la lógica del problema. ¿Está bien? De todos modos, esto es algo que nosotros no recomendamos hacerlo por diseño.

¿Está bien? Si ustedes están haciendo un problema y les pasa esto, que les puede pasar. O sea, hacen un problema y se encuentran con un caso que se les rompe. Bueno, ahí sí, está bien. Lo pueden arreglar con un cierto disable enable, con cuidado. Pero no hacerlo diseñando. No lo conciban así. Traten de construir soluciones que no tengan esto. Una manera de hacerlo es teniendo la lógica toda en el main. Eso es bastante seguro en general. Otra cosa, último pique antes de terminar este práctico.

Recuerden que las interrupciones tienen las interrupciones habilitadas. O sea, cuando se ingresa acá, por parte del mecanismo de la CPU para atender la interrupción, está deshabilitar las interrupciones. O enmascararlas, ¿está bien? Enmascar las interrupciones. La causa número uno de pérdida de exámenes de interrupciones es que ustedes llegan acá, ustedes, alguno, algún osado, Llega el código de la interrupción y pone un while true o algo así, o un loop esperando un evento, donde ese evento lo habilita otra interrupción. Entonces están en una interrupción esperando que la interrumpa otra. Y eso, por lo que acabo de decir, no pasa porque las interrupciones al entrar al timer están enmascaradas.

Y a cualquier interrupción. Está bien, no sé que tengan mucho cuidado con eso. Acuérdense que al ingresar a la interrupción están deshabilitadas y no los va a interrumpir otra interrupción cuando estén ejecutando este código. El código del main sí es plausible de ser interrumpido en cualquier momento. Y por eso ocurre el problema este que les comentaba. Bueno, este fue el problema 7 del práctico 7. Nos vemos en la que viene.
