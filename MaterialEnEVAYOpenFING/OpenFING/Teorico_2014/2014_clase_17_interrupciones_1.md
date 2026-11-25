---
id: "T08_2014_clase_17_interrupciones_1"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T08"
tema: "Entrada/salida, interrupciones y DMA"
tipo: "teorico_2014"
anio: 2014
numero: 17
titulo: "Clase 2014 #17: Interrupciones I"
duracion: "02:08:57"
fragmentos: 26
subtitulos: 1836
palabras: 13494
fuente_vtt: "OpenFING/Teorico_2014/vtt_originales/2014_clase_17_interrupciones_1.vtt"
archivo_jsonl: "OpenFING/Teorico_2014/2014_clase_17_interrupciones_1_fragmentos.jsonl"
---

# Clase 2014 #17: Interrupciones I (2014)

- **Tema:** T08 — Entrada/salida, interrupciones y DMA
- **Tipo:** Clase teórica (2014) | **Año:** 2014 | **Duración:** `02:08:57` | **Fragmentos:** 26 | **Palabras:** 13494
- **VTT original:** `OpenFING/Teorico_2014/vtt_originales/2014_clase_17_interrupciones_1.vtt` | **JSONL RAG:** `OpenFING/Teorico_2014/2014_clase_17_interrupciones_1_fragmentos.jsonl`

> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:17 – 00:05:19` | 570 | Buenas tardes. Bueno, como les había advertido el pasado viernes, hoy nos t... |
| `p002` | `00:05:20 – 00:10:23` | 618 | para poder interactuar con el teclado. Un loop. ¿Un loop haciendo qué? Un l... |
| `p003` | `00:10:25 – 00:15:26` | 491 | y después que el usuario apriete una tecla, lee la tecla y lo que hace es c... |
| `p004` | `00:15:28 – 00:20:32` | 555 | bueno, ¿por qué no usamos una misma CPU? para hacer múltiples editores de t... |
| `p005` | `00:20:32 – 00:25:34` | 540 | teclado, la pantalla, las impresoras y demás, también se usa para otras act... |
| `p006` | `00:25:34 – 00:30:37` | 529 | ¿Cuántas instrucciones puedo ejecutar mientras espero el disco? Regla de tr... |
| `p007` | `00:30:37 – 00:35:38` | 526 | sistemas operativos. Permite escribir el núcleo del sistema operativo, que ... |
| `p008` | `00:35:38 – 00:40:40` | 564 | Entonces está estudiando. Estoy estudiando un libro de arquitectura de comp... |
| `p009` | `00:40:40 – 00:45:44` | 575 | si no hubiera sonado el timbre de la puerta, lo que hubiera hecho era atend... |
| `p010` | `00:45:44 – 00:50:46` | 629 | estaba atendiendo el teléfono. Mientras que en el segundo ejemplo en el que... |
| `p011` | `00:50:47 – 00:55:48` | 573 | él no va a estar ya con los auriculares, no va a estar con los tapones en e... |
| `p012` | `00:55:48 – 01:00:48` | 548 | Y hasta que no atienda, no aflojan. ¿No? Bien. Bien. Entonces, veamos qué p... |
| `p013` | `01:00:48 – 01:05:49` | 524 | Muy bien. Entonces, ¿cómo sería? Sería, atiendo la puerta principal, le pag... |
| `p014` | `01:05:50 – 01:10:52` | 551 | Y fuera del control de este. Vamos a repetirla y vamos a ir analizando las ... |
| `p015` | `01:10:52 – 01:15:54` | 598 | vuelvo y sigo. Como si no hubiera pasado nada. El programa que fue interrum... |
| `p016` | `01:15:54 – 01:20:54` | 499 | disco. Mueven los motores, mueven las cabezas. le codifican la lectura que ... |
| `p017` | `01:20:57 – 01:25:58` | 456 | Es el ejemplo del timbre. Mientras el timbre está sonando, hay un pedido de... |
| `p018` | `01:26:00 – 01:31:02` | 452 | Como lo hace, bueno, se fija solamente al final de la instrucción actual si... |
| `p019` | `01:31:02 – 01:36:03` | 450 | una pieza de código, invocada por el hardware, por decirlo de alguna manera... |
| `p020` | `01:36:04 – 01:41:06` | 522 | ningún pedido de interrupción era ponerse tapones de oídos, auriculares, lo... |
| `p021` | `01:41:06 – 01:46:05` | 531 | Si no hice esto, tengo que atenderla. Entonces, termino de ejecutar la prim... |
| `p022` | `01:46:06 – 01:51:10` | 482 | que lo pone a 1 el bit de máscara. Y una instrucción CLI, que lo pone en 0.... |
| `p023` | `01:51:10 – 01:56:13` | 433 | INT-A es la CPU, tiene una entrada de pedido de introducción, INT, y una sa... |
| `p024` | `01:56:13 – 02:01:12` | 582 | la tensión del pedido de interrupción. Entonces, ¿qué sucede? Si un control... |
| `p025` | `02:01:13 – 02:06:13` | 370 | Intel fabrica un control de teclado y se le asigna un identificador, pero h... |
| `p026` | `02:06:15 – 02:08:57` | 326 | Entonces, ¿cómo es el mecanismo? Supongamos que interrumpa un pedido de int... |

---
## 00:00:17 – 00:05:19

Buenas tardes. Bueno, como les había advertido el pasado viernes, hoy nos toca encarar uno de esos temas que dijimos, adelantamos desde el principio, es complicado. Un tema que es difícil para ustedes, en particular porque rompe algunos paradigmas que ustedes han venido desarrollando o han venido estudiando. en las asignaturas de programación, básicamente. Como por ejemplo, el paradigma de que la sentencia de un lenguaje de alto nivel que se ejecuta a continuación de una que está escrita antes, es la que está escrita después. O sea, que si yo tengo I++ A igual I, después de I++ se ejecuta A igual I.

Es algo que para ustedes está asumido y es parte del paradigma de programación imperativo que ustedes han estudiado. Bueno, acá les vamos a decir que eso no es cierto. Y después les vamos a explicar en qué contexto no es cierto esto. y qué cosas suceden en el medio, qué pasa o qué puede pasar eventualmente en el medio y en qué condiciones. Y justamente de eso es una de las cosas que trata el tema de interrupciones. Entonces, para comenzar a entender, comenzar a presentar el tema de interrupciones, Conviene quizás entender primero cuál es la motivación, o sea, por qué a alguien se le ocurrió algo así, por qué a alguien se le ocurrió romper un paradigma tan bonito, tan elegante como ese que acabamos de describir.

Y cuál es el objetivo de todo esto, aparte de... torturar a los estudiantes de arquitectura de computadoras que tengan que estudiar para el examen y hacer problemas de interrupciones, que supongo no estaba en principio y en todo caso, digamos, en la mente de quienes diseñaron esto y en todo caso es un daño colateral, como muchas veces pasa en la vida. ¿Por qué se origina esto? ¿De dónde viene el... La idea de que a alguien se le ocurrió este mecanismo, que todavía no sabemos cuál es, todavía no vamos a introducirnos en cómo se hace esto, sino vamos a estudiar primero las motivaciones que condujeron a esto, porque eso puede ayudar luego a entender de qué se trata.

Entonces, lo primero que conviene... revisar es cómo haríamos nosotros para manejar una entrada-salida. Si no tuvimos este mecanismo, que todavía no sabemos qué es, pero que luego vamos a presentar más formalmente, ¿cómo haríamos para manejar la entrada-salida? Aquello que vimos la vez pasada. ¿Se acuerdan qué dijimos? Nosotros vamos a comunicar con los periféricos, con los dispositivos de entrada-salida, a través de la lectura o escritura de registros, en principio.

Objetos de memoria que pertenecen al controlador de entrada y salida, que le da la inteligencia al periférico y que yo puedo leer o escribir en función de la actividad que quiera hacer. Entonces, por ejemplo, supongamos que tenemos un controlador de teclado. O sea, un teclado... y un controlador que le da la inteligencia para saber qué tecla apretamos. Entonces, supongamos que ese teclado, ese controlador, tiene un registro de estado que en uno de sus bits me dice si hay una nueva tecla apretada. Y después tiene un registro de datos donde yo puedo leer cuál es el valor o cuál es el código, el identificador de esa tecla.

Entonces, si ustedes tuvieran que hacer un programa que aceptara teclas, el momento en el cual ustedes tienen que esperar por una tecla, ¿qué harían? ¿Cómo sería ese programa que ustedes harían

## 00:05:20 – 00:10:23

para poder interactuar con el teclado. Un loop. ¿Un loop haciendo qué? Un loop que básicamente lo que hace dentro de esa estructura tipo while, básicamente, con una condición de salida, es leer el registro de estado de ese controlador de teclado y fijarse si el bit que dice que hay una nueva tecla apretada está en 1 o está en 0. Mientras ese bit está en 0, sigo en mi loop de espera. Porque supongamos que llegué a la parte del programa que necesito esperar por la tecla de confirmación. ¿Desea borrar todo el contenido del disco? Sí o no.

Estoy en ese momento crítico. Entonces el programa se pone a consultar al control de teclado para ver si hay una tecla. Y recién cuando entienda, cuando lea ese registro de estado y vea que hay una tecla no apretada, va a ir a leer el registro de datos para saber qué tecla es. Pero lo primero que tiene que hacer es consultar en forma permanente y continua en principio hasta que el usuario decida apretar la tecla. Esa técnica de vinculación, de interacción, de consulta al controlador de entrada y salida para determinar Si hay algo para hacer con ese controlador, o sea, si tiene una tecla en este caso particular, podría haber otros casos, como por ejemplo si se recibió un mensaje por la conexión Ethernet, o si se transmitió un mensaje, o si el disco terminó de leer un sector del disco, o cualquier otra actividad se va a ver reflejada en un bit del registro de estado y entonces, consultando ese bit del registro de estado, yo voy a saber cuándo el controlador tiene algo para mí.

Tiene algo para mi programa, ¿no? Para el programa. Bien, esta técnica se llama técnica de poleo o polling, una traducción media libre de la palabra polling, que significa estar continuamente preguntándole al control de entrada y salida, hasta que el controlador dice, tengo algo. Y ahí salgo de esa estructura repetitiva, un bucle de espera, que no solamente es espera, o sea, es consulta continua. Y después sigo con la lógica del programa. Leo la tecla y en función de lo que hace la tecla, veo qué tengo que hacer. Bien. Supónganse que yo haga, digamos, Tengo por objetivo, como desafío, escribir un editor de texto básico para una computadora.

Vamos a escribir un editor de programas, o sea, de TXT, o sea, texto simple, sin nada raro. Y entonces, supongamos que me dan una computadora que tiene un procesador que es capaz de ejecutar un millón de instrucciones por segundo. Hoy por hoy sería algo totalmente lento para nuestros estándares actuales, pero hace unos años se podría considerar una máquina razonablemente rápida. Pensemos que la primera computadora que más o menos... En forma masiva se difundió a nivel de universidades.

La VAX 11780 era capaz de ejecutar un millón de instrucciones por segundo. En ese momento, en el año 1980, costaba varias decenas de miles de dólares. Luego los PCs, hasta llegar a un millón de instrucciones por segundo, pasaron como hasta la mitad de la década del 80 para llegar a esa performance. Pero hoy cualquier cosa que ustedes tengan... en vuestros bolsillos ejecuta mucho más que eso. Pero bueno, vamos a poner por ejemplo, para hacer las cuentas más fáciles, un millón de discusiones por segundo. Entonces vamos a escribir un editor de texto. ¿No? Pensemos así en grandes ideas, cómo sería...

digamos, el loop principal de ese editor de texto, la parte esencial de ese loop de texto, de ese programa de texto, editor de texto. ¿Qué estaría haciendo? Y bueno, básicamente estaría esperando para que el usuario apriete una tecla

## 00:10:25 – 00:15:26

y después que el usuario apriete una tecla, lee la tecla y lo que hace es colocar la tecla en la línea de la pantalla donde esté y bueno, en la memoria, en la estructura de datos que tenga el programa para llevar el texto que estoy editando. Supongamos que esa actividad nos lleva 2000 líneas de código. Pongámosle, tengo que mover, tengo que insertar, entonces tengo que mover todas para allá. Y tengo que hacer lugar y tengo que ver si no hago cambio de línea y algunas otras cosas raras que podría hacer mi editor de texto. Pero bueno, supongamos que gasto algunos miles de instrucciones en eso.

Ahora bien. Vamos a pensar... ¿En qué invierte el tiempo la CPU en este programa, en mi editor de texto? ¿Alguien tiene idea de cuánto, de qué velocidad de tipeo, o sea, a qué velocidad un ser humano razonablemente puede escribir un texto? Perdón, vamos a precisar más la pregunta. Un ser humano entrenado... y que haya aprendido dactilografía, por ejemplo, ¿es capaz de escribir un texto? ¿100 qué? 60 palabras por minuto es aproximadamente lo que una persona medianamente entrenada, sin ser un fenómeno, es capaz de escribir.

O sea que... Haciendo una cuenta bastante fácil, ¿cuántos segundos hay en un minuto? 60 es una palabra por segundo. Se asume que promedialmente el idioma español tiene aproximadamente un tamaño medio de palabras entre 4 y 5 letras, pongamos que son 5 letras para simplificar la cuenta. Entonces, este tipiador más o menos calificado es capaz de escribir, en definitiva, 5 letras por segundo. Por lo tanto, es capaz de generar 5 ingresos de teclas nuevas por segundo. ¿No? Entonces...

En ese loop de espera hasta que la persona aprieta una tecla, ¿cuántas instrucciones ejecuta aproximadamente la CPU? ¿Perdón? Aritmética básica, regla de tres básica. La pregunta es, en ese loop de espera, en el procesamiento de una tecla que incluye esperar por la tecla y ejecutar lo que tenga que hacer, ¿cuántas instrucciones por cada tecla ejecuta? ¿Qué es todas? Sí, sí, pero ¿y en el loop de espera? 200,000. ¿Por qué 200.000?

Si dijimos que era capaz de ejecutar un millón de instrucciones por segundo y la persona digita cinco teclas por segundo, cada tecla implica, regla de tres básica, 200.000 instrucciones. De las cuales dijimos, alrededor de 2.000, hacemos la cuenta con 5.000 y de lo mismo, y 5.000 instrucciones para hacer la inserción de una tecla en una pantalla, realmente hay que ser un muy mal programador para hacer eso. Pero supongamos que son 5,000 instrucciones necesarias para colocar la tecla en el lugar, la letra esa que digitó. Las 195,000 instrucciones restantes, ¿en qué se están invirtiendo? ¿Qué? En consultar, en esperar que esté pronto.

O sea, en nada. Nada. O sea, para 5.000 instrucciones efectivas, hay 195.000 que no se usan para nada. ¿No? Entonces, a alguien, brillantemente, se le ocurrió en un momento, y

## 00:15:28 – 00:20:32

bueno, ¿por qué no usamos una misma CPU? para hacer múltiples editores de texto. Pongo múltiples teclados, múltiples pantallas y escribo un súper editor de texto multiusuario. ¿Por qué? Y, bueno, si tengo 195,000 instrucciones desperdiciadas, voy a hacer eso. ¿Cómo llegaría ese sistema? Y, bueno, fácil. Pregunto si hay una tecla en el teclado 1. Si no hay, pregunto si hay una tecla en el teclado 2. Si no hay, sigo así hasta el teclado J. ¿El teclado J tiene tecla?

OK, proceso la tecla del teclado J, lo coloco en la pantalla J y en el buffer J y sigo. Y así cíclicamente. Así, más o menos, en números redondos. En estas condiciones, ¿cuántos teclados podría, hasta cuántos teclados podría bancar, digamos? Más o menos con las cuentas que hicimos. ¿Qué? 20. ¿Por qué 20? Sí. 20 más 20.

O sea, 40. Bien. Bien. Entonces yo podría con una misma CPU soportar, tolerar hasta tener 40 combinaciones de pantalla y teclado trabajando con una única CPU en edición de texto. Eso da una idea del desperdicio que significaría usar una CPU para un único editor de texto. Ahora bien, el problema que tiene Para lograr este objetivo de usar mejor, de usar en multiusuario una CPU, que tiene esta aproximación de la técnica de poleo, es que mi programa, el editor de texto, básicamente depende, tengo que escribir un editor de texto para cada combinación de teclados que yo consiga en la máquina.

O sea, si mi máquina tiene, soporta, no sé, o le conecto hasta 10 teclados y pantallas, tengo que escribir un editor de texto para 10. O tengo que escribir un editor de texto para 15, un editor de texto para 40, para 30, para 45. Y además, en principio, todos serían editores de texto. Yo no podría tener una de esas pantallas trabajando en Yo qué sé, en otra cosa, en hacer un cálculo, una aprobación geométrica. ¿Por qué? Bueno, porque si no tenés que escribir un programa que, para el caso del teclado 33, en realidad no haga una edición de texto, sino que ingrese eso como un dato para hacer un cálculo matemático.

Y sería otro programa. En realidad, una rutina del mismo programa. O sea, mi programa es siempre, en principio, en esta aproximación, monolítico. Yo escribo desde la primera línea hasta la última, y entonces tengo que modificarlo cada vez que cambia la configuración de la máquina de hardware, la cantidad de teclados y pantallas, o lo que quiera hacer en cada uno de esos teclados y pantallas de cada uno de esos usuarios. Entonces, la técnica de poleo no es muy flexible. para poder implementar apropiadamente ambientes multiusuario, como el que estamos describiendo. Tener múltiples pantallas de edición de texto o de algún otro tipo de actividad.

Esa es una primer motivación para que haya aparecido el mecanismo de interrupciones. El mecanismo introducido, vamos a ver, es un método mucho más flexible para lograr el mismo objetivo. Para lograr un objetivo de que una CPU se puede usar en un ambiente multiusuario. Que haya múltiples usuarios de esa CPU corriendo distintos programas. Bien. ¿Hasta acá se entendió más o menos? ¿Sí? OK.

Segunda motivación. Nosotros dijimos que la entrada-salida, además de ser utilizada para, por ejemplo, interactuar con el ser humano a través del

## 00:20:32 – 00:25:34

teclado, la pantalla, las impresoras y demás, también se usa para otras actividades. Por ejemplo, para el almacenamiento en medios masivos, almacenamiento de memoria masiva. Por ejemplo, almacenamiento en disco. Entonces, yo por ejemplo, supónganse que tengo un programa que va a procesar una colección muy grande de datos. Y esa colección grande de datos, como no entra totalmente en la memoria de la máquina, está guardada en un archivo en disco. Y entonces lo que yo hago es leo un determinado bloque, un determinado conjunto de datos del disco, los procesos, leo el siguiente conjunto, los procesos y así sucesivamente hasta obtener el resultado.

Entonces mi programa va a ser lectura de disco, proceso, lectura de disco, proceso, lectura de disco, proceso. Eso es lo que está haciendo mi programa. Ahora bien. Supongamos que es un disco magnético. ¿Alguien tiene idea de cuánto demora en estar disponible para la CPU un bloque de información que esté guardado en un disco magnético? ¿Idea? No compran discos ustedes ya.

Ya están para el estado sólido, ya todo es flash. Un milisegundo es poco. Comprás de buenos discos, se ve vos. Más o menos anda, un disco moderno anda promedialmente en los 10 milisegundos, entre 10, 15 milisegundos, dependiendo cómo hagas la cuenta. Ese tiempo de acceso está conformado por dos tiempos. El tiempo promedio que demora la cabeza del disco en posicionarse y el tiempo medio de giro del disco, que eso depende de las resoluciones por minuto. Por eso un disco que gira más rápido es más rápido. Porque al girar más rápido, uno lee la información, la encuentra más rápido en el disco.

Estamos hablando de milisegundos en cualquier caso, pongamos 10 milisegundos. ¿Por qué estamos hablando de 10 milisegundos, o sea, del orden de magnitud milisegundos? Porque un disco magnético es un sistema mecánico. Tiene electrónica, por supuesto, para leer, grabar, todo eso, pero esencialmente tiene motores que hacen girar el disco y tiene motores lineales, se llaman, que desplazan las cabezas, las mueven. ¿Alguien sabe cómo es un disco magnético? Tiene un sistema de cabezas móviles que es radial, digamos, al giro del disco, que se desplazan hasta pararse en el lugar de la pista correspondiente.

Y después la cabeza lectora lo lee. Los dispositivos mecánicos tienen algo que se llama la inercia, tienen masa. Al tener masa, valen las leyes de Newton y por tanto no es tan fácil mover, o sea, quitar del reposo y acelerarlo para llevarlo a una cierta velocidad hasta llegar al lugar, no es fácil. No es mover electrones que se mueven más rápidamente y mucho más fácil. Es mover una masa. Entonces, el mundo mecánico siempre es mucho más lento que el mundo electrónico. En particular, si hablamos de un millón de instrucciones por segundo, ¿una instrucción en qué tiempo se ejecuta?

¿En un? ¿Diez a la menos? Menos 6. ¿Y 10 a menos 6 qué es? Microsegundo. Tenemos el milisegundo, 10 a menos 3. El microsegundo es 10 a menos 6. El nanosegundo es 10 a menos 9. ¿Y el 10 a menos 12? El pico segundo. Bien. Entonces...

Una instrucción se ejecuta en un microsegundo, pero el dato que está en el disco lo consigo en 10 milisegundos.

## 00:25:34 – 00:30:37

¿Cuántas instrucciones puedo ejecutar mientras espero el disco? Regla de tres básica. ¿Eh? Nueve. Wow. Esa respuesta no la esperaba. Esperaba una que tenía un 1 y hay unos ceros. No sé cuántos, porque ahí depende de si hacen bien la cuenta o no, pero nueve me mató. Mil. Diez mil. Muy bien, ¿por qué diez mil?

Perfecto. Si en un milisegundo se ejecutan mil instrucciones, porque tenemos una orden de magnitud de 10 a la 3 entre micro y mili. Y dado que son 10 milisegundos lo que demora el disco, entonces puedo ejecutar 10 mil instrucciones mientras espero que el disco me devuelva el dato. Entonces, aquí estoy en un problema parecido al que vimos recién. Capaz que no es tan dramático. El orden de magnitud es un poco menos. Hoy hablábamos de cientos de casi 200.000 instrucciones derrochadas. Acá estamos hablando de 10.000. Pero 10.000 instrucciones son 10.000 instrucciones.

Todo lo que se puede hacer con 10.000 instrucciones es impresionante. Entonces, a alguien se le ocurrió... Porque mientras el disco está leyendo el dato que yo preciso, empleo la CPU en hacer otra cosa. Perdón. Empleo la CPU en otras tareas. De ahí surge el concepto de ambientes multitarea o multitasking. donde mientras el sistema de entrada-salida, los discos o lo que corresponda, o el CD o el DVD o cualquier cosa de esas, está ejecutando la acción que le mandé realizar, la CPU la dedico a hacer otra cosa. Que puede ser otra tarea del mismo usuario o eventualmente una tarea de otro usuario del sistema.

¿Bien? Ahora bien. ¿Cómo sincronizo eso? Porque, ¿cómo lo haría? Yo llego, necesito el disco, le mando un comando al disco, le digo, léeme este bloque de información y me voy a hacer otra cosa. ¿Cómo me entero cuando el disco terminó? Bien, ¿y cómo me avisa el disco? ¿Hasta ahora qué mecanismos conocemos para hacer eso? El control de entrada y salida del disco, el control del disco tendrá un registro donde yo leeré algún bit que me dice, terminé de leer. Entonces, estoy en un programa parecido al que vimos recién.

Tengo que usar una técnica de poleo, estar continuamente preguntando si el disco está pronto. Si no está pronto, sigo con la otra tarea. Pero eso es un enredo de programación bastante fuerte, porque tengo que estar en la otra tarea, en un loop preguntando cada tanto tiempo, preguntando si el disco terminó para devolverle el control a la tarea que pidió la lectura y así sucesivamente. Entonces eso es complicado para hacerlo programáticamente mediante la técnica de poleo, de polling. De ahí también surge la idea de usar un mecanismo distinto, usar un mecanismo de interrupciones. que de alguna manera hace, invierte la cuestión y en vez de ser el programa que le pregunta al disco, el disco le avisa al programa.

O si quieren, en vez de estar la CPU preguntando al control de entrada y salida, si tiene algo el control de salida le avisa a la CPU cuando tiene algo. Y entonces eso permite una programación mucho más eficiente, mucho más flexible. Y en particular, el mecanismo de interrupciones permite escribir los

## 00:30:37 – 00:35:38

sistemas operativos. Permite escribir el núcleo del sistema operativo, que es el que se encarga de despachar las tareas, de crear ese ambiente multarea y multiusuario, donde... Convierte una única CPU en múltiples CPU virtuales para los distintos usuarios o distintas tareas que están corriendo en el sistema. Si no existiera el mecanismo de interrupciones, los sistemas operativos, si bien se podrían escribir igual, serían realmente un enredo bastante impresionante y serían mucho más ineficientes que los sistemas operativos que se basan en ambiente de interrupciones para funcionar. Se entendió los dos casos que estudiamos, entrada-salida y el tema de la técnica de poleo aplicada a la interfaz hombre-máquina.

Porque acá tenemos dos situaciones. Una es la interacción hombre-máquina y la otra la interacción entrada-salida-máquina. La CPU con la entrada-salida. Y esas son las que dijimos motivaciones. O sea, ¿por qué históricamente a alguien se le ocurrió todo esto? ¿De dónde sale la idea? ¿De dónde sale la necesidad? ¿Y cuál era el problema a resolver? ¿Ok? Bien. ¿Se entendió hasta acá?

En realidad, simplemente de interrupciones dijimos que es un mecanismo que avisa. Y lo único que hemos hecho es un mecanismo de... Aviso. Es un mecanismo por el cual la entrada-salida avisa, tengo algo. Por ejemplo, el teclado dice, tengo una tecla. El control de disco dice, leí el sector o leí el bloque. Bien. ¿Preguntas hasta aquí? ¿Todo claro? Bueno.

Ahora correspondería formalmente definir lo que es el mecanismo de interrupciones. Pero para que ustedes no sean la excepción histórica de esta asignatura, vamos a hacer la misma técnica, digamos, didáctica que hemos empleado en el pasado. que consiste en emular a los publicistas que hacen publicidades malas a propósito para que la gente recuerde la publicidad, que ese es el único objetivo que tiene la publicidad, no por lo bueno, sino por lo malo. Entonces, para que recuerden para siempre...

el tema de interrupciones, o para siempre, por lo menos hasta el examen, que es lo que a ustedes seguramente les importa en esto. Vamos a salirnos de la formalidad de hacer definiciones y hablar de cosas serias, y vamos a contar un cuento. Las conocidas fábulas del señor C.P.U. Rodríguez, que podrían titularse así como las desventuras de C.P.U. Rodríguez. ¿Quién es C.P.U. Rodríguez? ¿Quién es el personaje de esta fábula que vamos a contar? C.P.U.

Rodríguez es un estudiante de ingeniería en computación que está cursando arquitectura de computadoras. O sea, básicamente un desgraciado, ¿no? O sea, ustedes coincidirán en eso. Es un tipo que está cerca del examen, ¿no?, Y está estudiando. Recuerden, esto es una fábula, ¿no? Es un cuento, es una historia ficticia, ¿no? Tiene por qué corresponderse con la realidad. Bien, C.P.

Rodríguez está en la casa, está solo en la casa, y está estudiando. ¿Estudiando qué? Estudiando arquitectura de computadoras, como corresponde. Está sentado en su escritorio con un libro. Podemos cambiar por una tableta, algo así más moderno, pero hagamos la versión libro que es más linda. Tiene ese gustito de lo tradicional, el papel, el olor a tinta, todo eso que ustedes desconocen completamente, pero tiene cierto folclore en el tema del libro.

## 00:35:38 – 00:40:40

Entonces está estudiando. Estoy estudiando un libro de arquitectura de computadoras. Y vamos a empezar a plantearle situaciones a nuestro personaje. Está estudiando y de pronto suena el teléfono. La pregunta es, ¿qué hace ese Pedro Rodríguez cuando suena el teléfono? ¿Perdón? No, no, sí, sí, sí, acá es libre, podés... Sigue estudiando. Bueno, pará. Esto era una fantasía, pero no tan grande, ¿no? No exageremos tampoco, ¿no? ¿Vos cuando estudiás y suena el teléfono, no atendés? Obvio, me parece muy bien.

Muy bien. Si el examen fuera por puntos, como en el boxeo, ya tendrías varios. Tendrías la mitad del examen y estabas elevado. Bueno, ¿qué hace ese Pedro Rodríguez? Lo que dijo el compañero me parece un poquito exagerado, pero bueno. Depende de quién sea. Depende de quién sea. ¿Y cómo sabes quién es? El captor. ¿Eh? El captor. Bueno, bueno, bueno.

Está bien. Vamos a suponer primero. No es el celular. Suena el teléfono fijo de la casa. Eso es un minículo medio raro que todavía existe en algunos hogares. ¿No? Suena. Y no tiene captor. Tenés que ir, ¿no? O sea, es de los teléfonos que tenés que levantarte e ir a atender. ¿Qué hace ese Pedro Rodríguez? ¿Perdón?

No, suena el teléfono, se levanta a atender. ¿Estamos todos de acuerdo? ¿Ustedes estudian así? Si estudian así, marchamos. ¿No? O sea, ustedes vienen estudiando... Si el mecanismo de interrupciones es... Así estudian. Me lo temía. En realidad esperaba encontrar otra respuesta, pero me temía que esa era la respuesta. Bueno, supongamos que este estudiante es un estudiante modelo, es un estudiante dedicado, abnegado, un traga, ¿qué se dice un traga?

Entonces, ¿qué hace un estudiante de esas características? Mínimamente termina de leer la frase en la que está, porque uno no es, lo agarra en la mitad de la frase y sale corriendo a atender el teléfono, salvo que uno esté absolutamente cansado de estudiar y aborrezca la materia, lo que podría ser verdad en la mayor parte de ustedes. Pero bueno, supongamos que no es cierto eso y que está estudiando realmente interesado, entonces termina la frase. ¿Y qué más hace? Marca dónde quedó. Tiene un marcador o tiene algo, pone una reglita, algo, y dice, hasta acá llegué. Porque si no, después, para reengancharse, se le complica. Entonces, E.P.U.

Rodríguez, cuando suena el teléfono, está estudiando, termina la frase que estaba leyendo, marca hasta dónde llegó, y luego se levanta y va a atender el teléfono. Atiene el teléfono. Es, supongamos, no importa para quién es, se pone a hablar. Está hablando por teléfono y suena el timbre de la puerta. ¿Qué hace ese pobre Rodríguez? ¿Qué hace ese pobre Rodríguez? Bueno, a ver, esto también es fácil, ¿no? Tiene creo que dos chances, no tiene muchas más que esas. Sí. Bien.

Lo que normalmente hará, después vamos a ver que hay variantes de esto, ¿no? Pero supongamos que en una situación promedio le dice a la persona que está al otro lado de la línea, espera un minuto que me suene la puerta, o dice, pará, pará, llegas a cierto punto, va y atiende la puerta. No supongamos que era un cobrador, entonces C.P. Rodríguez le paga al cobrador, cierra la puerta y vuelve a estudiar. No, vuelve al teléfono, continúa la charla donde había dejado, termina la charla, cuelga el teléfono y vuelve a estudiar.

Entonces,

## 00:40:40 – 00:45:44

si no hubiera sonado el timbre de la puerta, lo que hubiera hecho era atender el teléfono, charlaba, terminaba la charla, colgaba y volvía a estudiar. Lo que introdujimos fue una variante que es, estando en la conversación telefónica, hay otra solicitud de que interrumpa la conversación telefónica, que es el timbre de la puerta, va a atender. Bien. Este mecanismo que estamos describiendo es muy parecido, yo diría casi el mismo, que el mecanismo de interrupciones en la CPU. El teléfono es un dispositivo de entrada-salida que tiene algo para la CPU.

¿Y entonces qué hace? Le avisa. tengo algo y CPU va y atiende ese pedido de interrupción. Pero antes de atender ese pedido de interrupción, terminó de leer la frase y marcó dónde había quedado para poder retomar luego la tarea que estaba haciendo. A su vez... Si estando atendiendo un pedido de interrupción que había ocurrido, que es el teléfono, hay otro pedido de interrupción de otro dispositivo, en este caso se llama timbre de la puerta, nuestro personaje hace exactamente lo mismo. Acuerda hasta dónde había llegado con el interlocutor que tenía atrás de la línea, va hasta la puerta, realiza una cierta rutina, en este caso pagarle al cobrador, Vuelve al teléfono, completa la rutina de conversación con la madre.

Sí, mamá, ¿cómo andás? No sé qué. Sí, sí, sí, lo mismo de siempre. Termina, cuelga y vuelve a estudiar. Bien, hasta acá se entendió más o menos la historia de la vida real. Bueno, vamos a complicarla un poco. Vamos a darle una vueltita más a la historia. Vamos a suponer que C.P.U. Rodríguez sabe que el único que puede venir a tocar timbre a esta hora es un cobrador.

Y no está con muchas ganas de pagar. Y supongamos que cuando suena el teléfono, antes que el timbre, igual que hoy, la que está del otro lado de la línea es Memoria Fernández, su novia. Entonces, por supuesto, cuando sale el teléfono, se puso esperando una llamada de su novia, va y atiende. Suena el timbre. ¿Qué va a pasar? Dice, no, un cobrador, ¿para qué? No, sigue hablando con la novia, no sé qué, no sé cuánto. Termina y vuelve a estudiar, ignorando, o sea, dando...

por un tema de prioridades, no atendió a, en ese momento, al señor que estaba en la puerta. Supongamos que por algo aquel señor que estaba en la puerta se fue, se aburrió y se fue, entonces ya quedó así y no pasó más nada que eso. Entonces... Variemos un poco esto y supongamos ahora que en realidad, la charla con, digamos, él no sabe que en la puerta hay un corador, no sabe quién es todavía, pero sí en el teléfono está la novia. Entonces, en ese caso, ¿cómo procedería C. Pedro Rodríguez? ¿Qué haría?

Atendería el teléfono. Pero conocer el timbre, como Regan no sabe quién es, pero para él lo más importante en la vida, después del estudio, es la novia. ¿Qué va a hacer con la puerta? No la va a atender, pero cuando cuelgue el teléfono después de largas horas de charla con su novia, ¿qué va a hacer? Va a la puerta. para ver quién era. Entonces ahí, fíjense en que tenemos el funcionamiento de un esquema de prioridades.

En el primer ejemplo que hicimos cuando sonó el timbre de la puerta, ese pedido de interrupción tuvo prioridad sobre la atención del teléfono, cuando

## 00:45:44 – 00:50:46

estaba atendiendo el teléfono. Mientras que en el segundo ejemplo en el que acabamos de poner, La prioridad la tenía el teléfono y cuando sonó el timbre no la atendió en el momento, sino que terminó primero de atender el teléfono para luego atender el timbre. Este ejemplo que lo hicimos encadenado, es decir, un pedido de interrupción cuando estoy atendiendo una interrupción previa, también se puede aplicar cuando ocurren los dos fenómenos al mismo tiempo. Supongan que se está estudiando y suena el teléfono y suena el timbre a la vez. ¿Qué va a hacer? Y depende, ¿no? Si le da lo mismo quién puede estar llamando en el teléfono que quién puede estar en la puerta tocando, bueno, tirar una monedita y verá si va primero a la puerta o primero al teléfono.

Ahora, si él sabe que está esperando una llamada de la novia y no sabe ni tiene idea ni se preocupa de quién está en la puerta, va a ir primero el teléfono. Pero si está esperando que la visite la novia, cosa no aconsejable para días de estudio, va a ir primero a la puerta. Entonces, ese esquema de prioridades va a depender del tipo de pedido de interrupción y del controlador que esté asociado al periférico, por decirlo así, que esté asociado a cada pedido. Bien. ¿Hasta acá se entendió más o menos cómo es esto? ¿Cómo funciona?

Vamos a darle una vuelta de tu barca más. Vamos a poner otro escenario. Supongamos que ese Pedro Rodríguez está desesperado. Tiene el examen mañana, le falta la mitad de los temas más para estudiar, no puede atender a nadie. no puede, tiene que dedicarse al estudio porque si no, no llega, va a perder el examen. Y se acuerdan que era un estudiante aplicado, ¿no? O sea, se acuerdan que nada que ver con la realidad, pero eso es así.

En la fábula esta, C. Pedro Rodríguez es un estudiante aplicado. Entonces dice, no voy a atender nada. ¿Qué es lo que hace C. se coloca unos buenos auriculares, con música clásica para no distraerse demasiado, y entonces se pone a estudiar, suena el teléfono, suena el timbre, hay una guerra nuclear afuera. O sea, Pedro Rodríguez sigue leyendo, sigue estudiando, sigue estudiando, sigue estudiando. Fíjense que en este caso, él... con esos tapones en los oídos que se puso, dejó de escuchar los pedidos de interrupción.

Y no importó si el pedido de interrupción era del teléfono o si era de la puerta. O sea que bloqueó todos los pedidos de interrupción. Pero en realidad lo que hizo fue dejar de escucharlos. Los pedidos de interrupción estaban ahí. Si ya se sacan en un momento los tapones del oído, los auriculares que se puso, va a escucharlos. ¿De acuerdo? Bien. Esa es una forma de ignorar los pedidos de interrupción.

Una forma que lo hace la CPU, que lo hace nuestro personaje en este caso. en el mecanismo de introducción informático, lo va a hacer la CPU. Pero no es la única forma de hacer esto. Hay otra, que es más selectiva. Supónganse que CPU Rodríguez es realmente un estudiante aplicado, pero no exageremos. Él dice, no, si me está para llamar mi novia, si dejo de atender a mi novia, será un lío peor que perder el examen. peor que tener que recursar la arquitectura y tener que bancarme los docentes de arquitectura de vuelta. No hay nada peor que una mujer a la cual no atiendas en el momento oportuno.

Este es el comentario machista del día. Entonces, ¿qué hace ese Pedro Rodríguez? Ese Pedro Rodríguez va... Y apaga el timbre, ¿no? Agarra y desconecta el timbre de la puerta, pero deja el teléfono. Entonces, si lo llaman por teléfono,

## 00:50:47 – 00:55:48

él no va a estar ya con los auriculares, no va a estar con los tapones en el oído. Si suena el teléfono, va y lo atiende. Pero si viene alguien y toca el timbre, el timbre no funciona. Ese controlador de entrada a salida es la puerta, tiene inhibido su pedido de interrupción. No es que nuestro personaje CPU no lo escuche, es que no se genera. No hay una alerta hacia la CPU de que está pasando algo en la puerta. El mismo efecto que dijimos al principio de ignorar todo, lo puedo lograr apagando todos los pedidos. También podría ir y apagar el timbre del teléfono, o sea, apagar la campanilla. Con lo cual, puedo estar sin los tapones de oído, estar sin los auriculares, y tampoco escuchar porque no se producen ni el pedido de interrupción del teléfono, ni el pedido de interrupción de la puerta.

Entonces, para inhibir los pedidos de interrupción, se puede hacer de una forma no selectiva, que es a través de bloquearlos a nivel de la CPU, a nivel de lo que la CPU escucha. O bloquear la generación de los pedidos a nivel de cara, periférico, a nivel de cada controlador de entrada y salida. Son los dos mecanismos que tenemos. Uno es no selectivo, o sea, general, va al barrer. El otro puede usarse en forma selectiva. Puedo decidir a quién sí y a quién no. Bien.

¿Alguna pregunta está aquí? ¿Sí? ¿Está todo claro? Sigamos un poco más. Veamos otra vuelta de tuerca al ejemplo de la vida cotidiana. Ustedes vieron que hay... Para las casas hay dos tipos de timbres. Está el timbre tradicional, que es el timbre de campanilla... que yo cuando aprieto el botón hace ring, hasta que no suelte el botón sigue haciendo ring. Es básicamente un sistema de vibración que se conecta con el botón del timbre y hace sonar la campanilla mientras está el timbre apretado.

Pero también hay otros sistemas más modernos y más bonitos, que cuando uno aprieta el botón generan una campanada. Hacen un gong. Y ya está. Hacen un gong y se acabó. Y si yo mantengo apretado el botón, no hace otro gong. Tengo que soltar el botón y volver a apretar para que hagan de vuelta. ¿Lo conocen esos sistemas? ¿Sí? Bueno. Vamos a imaginarnos...

Que C.P. Rodríguez vive en un apartamento que tiene una puerta principal y una puerta de servicio. En la puerta principal y en la puerta de servicio hay dos botones de timbre. Y están conectados al mismo timbre. O sea, hay un único timbre, pero que tiene dos botones, uno en cada puerta. ¿Ok? Entonces... Imaginen esta situación. Sepúlveda Rodríguez tiene serios problemas de dinero. Lo acosan los acreedores.

Los cobradores viven visitando su apartamento intentando cobrar. Está muy preocupado estudiando y con esa excusa ha zafado hasta ahora de tener que afrontar sus deudas. con la sociedad o con, por lo menos, los acreedores. Entonces, ya tiene bastante molesto a los acreedores, y los acreedores, ustedes saben que los cobradores son gente muy, ¿cómo decirlo?, muy persistente, gente que él no la convence tan fácil. Entonces, vienen de a montañas, vienen de a uno, de a dos, de a tres, vienen... Son como hordas de cobradores que asolan el departamento de Cepedro Rodríguez. ¿No? Entonces caen dos casi al mismo tiempo y son de los que hacen esto.

Se apoyan en el timbre.

## 00:55:48 – 01:00:48

Y hasta que no atienda, no aflojan. ¿No? Bien. Bien. Entonces, veamos qué pasa en el primer caso. Timbre clásico ese del ring permanente. Vienen dos cobradores casi al mismo tiempo. Uno viene por la puerta principal, otro viene por la puerta de servicio. Los dos, pum, se plantan en el botón del timbre y no aflojan.

Se pregunta estudiando qué siente. Siente que suena el timbre de la puerta. Bueno, como no había dudas y capaz que venía la novia y eso, cae en la trampa y... Se levanta, o sea, termina de leer la frase en la que estaba, marca dónde estaba, se levanta, va a la puerta, abre. ¿Para qué abrí? Pero bueno, saca el billete, paga el cobrador, el cobrador retira la mano del timbre. Cierra la puerta y ¿qué está escuchando en ese momento? Sigue escuchando el timbre. ¿Por qué?

Porque en la puerta de servicio hay otro cobrador que está con la mano encima del botón. Entonces, el CPU va a la puerta de servicio, abre, saca su billetera, le paga y ahí el timbre se apaga. Vuelve a estudiar. Fíjense que si mientras él estaba atendiendo al cobrador de la puerta de servicio, hubiera llegado otro cobrador a la puerta principal y se hubiera parado, o sea, se hubiera plantado encima del timbre, cuando él terminaba con la puerta de servicio, hubiera seguido escuchando el timbre, hubiera ido a la puerta principal y ese juego hubiera seguido. en caso que aparecieran nuevos cobradores, esa gorda que dijimos, bueno, iba a llegar así hasta que se acabaran los cobradores, o se acabara la plata, y ya decían atender más, y de luego volvía a estudiar.

Ahora bien, veamos este mismo ejemplo con el caso del otro timbre, el timbre de la campanita, del gong. Viene el primer cobrador, se apoya en el botón del timbre, ¿qué pasa en el timbre? Suena, gong, ¿no? Viene el segundo cobrador, mientras todavía C.P. Rodríguez no fue, recién escuchó el gong y está yendo a atender la puerta. En ese momento llega el segundo cobrador y se apoya... en el timbre de servicio.

CPU llega, abre la puerta y dice, saca la billetera, paga. Cierra la puerta y ¿qué hace? Se va a estudiar. ¿Por qué? Porque no escuchó más nada. Porque como el señor tenía apretado el botón, el gong sonó una sola vez Y el segundo botón apretado, como está en paralelo con el primero, no hizo ningún cambio. O sea, no hizo ruido porque dijimos que el gong ocurre siempre que el botón está suelto, o sea, está no apretado, y que al momento de apretar el botón. Pero si hay un botón apretado, como la lógica es paralela, ya está cerrado el circuito.

Entonces... El GON no entendió que había una apertura y un nuevo cierre del circuito. ¿Se entendió eso? ¿Sí? Entonces, CPU Rodríguez dejó sin atender al cobrador de la puerta de servicio. Pero algo peor aún. Si ahora viene su novia a la puerta principal, ¿qué pasa? Mientras el cobrador, que sabíamos que es un gente tenaz, sigue prendido al botón, él no escucha más el timbre, no suena. Bien, ¿cómo arreglan eso? ¿Cómo le dicen ustedes a Cepedro Rodríguez para solucionar este problema?

Que revise por las dudas.

## 01:00:48 – 01:05:49

Muy bien. Entonces, ¿cómo sería? Sería, atiendo la puerta principal, le pago al cobrador y antes de irme a estudiar de vuelta por las dudas, voy a la puerta de servicio. Abro la puerta de servicio, otro cobrador. Saco billetera, le pago. Cierro, me voy a estudiar. Tengo que revisar la bolsa. Voy a la puerta principal, puerta principal, otro cobrador. Le pago, ¿no?

¿Qué hago? Voy a la otra puerta, ¿no? Cuando llego a la puerta, abro, no hay nadie. Cierro, me voy. ¿Está bien eso? Sí, con dos puertas está bien. Pero si fueran tres puertas. Vamos a hacerlo con tres puertas, para que vean. Con dos se puede hacer así, pero con tres es más complicado. Voy a la primera puerta, tengo el cobrador. Voy a la segunda, tengo cobrador.

Voy a la tercera, no hay nadie. Me voy a estudiar. ¿Qué pasa? Bueno, no es tan fácil porque en la tercera no hay. Pero mientras yo atendía la segunda, capaz que llegó uno a la primera puerta. Entonces, después de la tercera, que no hay, tengo que ir a la primera. La primera, hay. Entonces, pago. Voy a la segunda, no hay. Entonces, me voy a estudiar. No, tengo que ir a la tercera porque capaz que vino justo uno mientras yo estaba atendiendo la primera y todavía no había soltado el timbre, ¿no?

Bien. Está bueno, ¿no? Me voy a hacer toda la tarde revisando puertas. ¿Qué hago? No me den respuesta ahora porque les vamos a dejar planteado este problema para que lo piensen. Ya después en términos informáticos, en términos de cómo es que funciona realmente esta situación, cómo es que se da en las computadoras. Bueno, ¿se entendió más o menos todo el cuentito este? ¿Cómo es? Realmente, esta fábula de nuestro desventurado C. Pedro Rodríguez, es muy parecido, muy, muy, muy parecido a cómo funciona el mecanismo de interrupciones en las CPUs, en las computadoras.

Todo lo que hemos descripto es, en definitiva, el mecanismo, es una descripción del mecanismo que se utiliza... para aprovechar mejor la CPU. El objetivo era ese, aprovechar mejor los ciclos de instrucción de la CPU. Y para eso se crea este mecanismo que tiene un comportamiento muy similar al que en la vida cotidiana ocurre cuando nosotros procesamos interrupciones, procesamos pedidos de interrupción de CPU. entidades que nos requieren atención. Bien, entonces, cada vez que ustedes tengan una duda, interrupciones, acuérdense de C.P.U.

Rodríguez y su compañera inseparable, Memoria Fernández, y ahí van a tener la respuesta de qué es lo que pasa en el interior de una computadora. Bueno, ahora vamos a ser formales, vamos a ponernos serios nuevamente y vamos a dar una definición académica de las interrupciones. ¿Y qué es una interrupción? Vamos a tratar de dar un par de definiciones de qué es una interrupción. O qué es el mecanismo de interrupción. Una interrupción es... o el mecanismo de interrupción, si quieren, es la alteración de la secuencia lógica de ejecución de un programa, provocada por el hardware, provocado típicamente por el hardware de entrada-salida, que ocurre en forma asíncrona a la ejecución del programa,

## 01:05:50 – 01:10:52

Y fuera del control de este. Vamos a repetirla y vamos a ir analizando las distintas partes de la frase. ¿Qué quiere decir? Primero dijimos, el mecanismo de interrupciones es una alteración de la secuencia lógica de ejecución de un programa. ¿Cuál es la secuencia lógica de ejecución de un programa? Para ustedes, ¿qué significa esa frase? Se ejecuta en el orden que la lógica del programa diga. Si tenés un if, y ese if hace ir a otra parte del programa, la secuencia lógica incluye eso. Es ejecutar la instrucción que está a continuación, Y si tenés un salto, tenés una condición que es que salteás una parte del código y te vas a ejecutar otra, la siguiente instrucción es la que lógicamente corresponde en función del programa.

¿Ok? O sea, no siempre la siguiente instrucción que está en la memoria es la siguiente instrucción que se va a ejecutar. Porque existen los saltos. O sea, existen los, ¿no? Los, este... Las condiciones de control que hacen que pase a ejecutar en otra parte del programa. ¿OK? Entonces, es una alteración de esa secuencia lógica. ¿Quién provoca esa alteración? Esa alteración es provocada por el hardware.

O sea, se genera a partir del hardware. El hardware de entrada a salida. O sea, no responde a la lógica del programa. Responde a una actividad del hardware de entrada-salida. ¿OK? Ahora bien, dijimos que ocurre en forma asíncrona, o sea, Esa alteración que es provocada por el hardware de entrada y salida ocurre en forma asíncrona. ¿Qué quiere decir esto en el contexto de que estamos hablando?

¿Qué quiere decir asíncrona? No. Tiene que ver con... A ver, los francos no es el mundo. Te viene en cualquier momento. Quiere decir eso. De forma asíncrona significa que en cualquier momento de ejecución del programa puede ocurrir. Vamos a ver que se puede controlar levemente eso. Pero en principio eso es asíncrono. No hay un sincronismo entre la ejecución del programa y que aparezca esta alteración. Y finalmente dijimos alteración asíncrona fuera del control de esto.

Esto complementa el asíncrono. El programa no puede, después vamos a ver que puede hacer unas cosas, pero en general no puede controlar en qué momento ocurre el pedido de interrupción, en qué momento va a dispararse el mecanismo por el cual se va a alterar la secuencia lógica de ejecución de instrucciones. Esta es la primera definición formal de mecanismo de interrupciones. Otra forma de ver el mecanismo de interrupciones, si quieren más programático, dice que el mecanismo de interrupciones consiste en ejecutar una rutina a pedido del hardware de entrada y salida en cualquier momento de la ejecución del programa principal o del programa que está corriendo. Yo tengo un programa corriendo.

Y de pronto, ¡paf!, se invoca una subrutina. Esa rutina corre, cuando termina, vuelve al punto que estaba el programa y sigue. ¿Cuál es ese punto que está el programa? No sé. No es una rutina del programa, no es un call, una llamada hecha desde el programa. No es el llamado a un procedimiento, no es la invocación a una función, invocación a una rutina. hecha por el programa. Es, yo estoy ejecutando i igual i más 1, paf. El hardware pidió que se ejecute la rutina, se ejecute la rutina, después

## 01:10:52 – 01:15:54

vuelvo y sigo. Como si no hubiera pasado nada. El programa que fue interrumpido para que se ejecutara esa pieza de código que se llama rutina de interrupción, no se entera de que eso pasó. No tiene por qué saber que eso pasó. Y es más, todo tiene que estar programado de forma tal que el programa no se entere. Que no sea afectado el programa que está siendo ejecutado. El que es interrumpido no puede verse afectado por la ejecución de esa rutina. Entonces, estas son dos formas de ver lo mismo. Son dos formas de definir qué es lo que hace el mecanismo de interrupciones. ¿De acuerdo?

¿Sí? Preguntas. Sí. Claro. Sí, sí. No puede haber afectado su lógica. ¿No? Sí, claro. Si vos tenés muchas interrupciones, vas a demorar más en ejecutar. Lo que no puede suceder es que si yo estaba haciendo i igual i más 1, i valía 3 y la asignación quedaba en 4, tu rutina de introducción ponga i igual 23. Porque si no vas a seguir y vas a decir if i igual 5 tal cosa, i no es 5, hiciste otra y el programa reventó.

Claro, o sea que... La rutina de introducción tiene que ser transparente al programa que está siendo ejecutado desde el punto de vista lógico. No es transparente desde el punto de vista del tiempo, porque las CPUs usan solas. ¿De acuerdo? Bien. Sí. ¿Se llama el qué? El stack. No. Esto a nivel de programación de alto nivel, lo más parecido que existe es el thread.

La programación por eventos y lo más parecido que hay al mecanismo de interrupciones. Porque de hecho, cuando vos programás por eventos en un ambiente de tipo, por ejemplo, mente de ventanas y demás, vos lo que estás recibiendo son eventos del mouse o del teclado. y por ejemplo recibís el foco, entonces lanzás una rutina o una parte de tu programa en función de lo que hace el mouse. Es lo más parecido que hay, pero en realidad eso es programación orientada a eventos, que es levemente distinto, aunque está emparentado con las interrupciones. El mecanismo de interrupciones, las rutinas esas que yo llamo rutinas de interrupción, típicamente están vinculadas a entradas-salidas. vas a tener una rutina de atención al disco, una rutina de atención al teclado, una rutina de atención al mouse, una rutina de atención a la puerta de la interfaz Ethernet, una rutina de interrupción para el CD o para el bus USB.

Todas generan interrupciones. Y son rutinas específicas para procesar esa entrada y salida. Normalmente no hay... lógica de programa en las computadoras de ambiente sistema operativo. En los sistemas dedicados, que vamos a ver muchos en nuestra materia, sí, vos tenés lógica del programa en las rutinas de introducción. Vamos a ver un poquito más adelante el tema ese. ¿Preguntas? ¿Se va a entender más o menos por dónde viene el tema? Los pedidos de interrupción los hace el hardware. Los hace el hardware de entrada y salida. Es lo que decíamos en el principio.

Cuando tengo una tecla, aviso, tengo una tecla. Cuando terminé de leer el disco, terminé. Y por ahora levanto el dedo, ¿no? Le aviso a la CPU. Eso es el pedido de interrupción. ¿Cómo se hace el pedido de interrupción? Los controladores de entrada y salida son un circuito. Un circuito integrado, muchos, interconectados, que cumplen la función de dar la inteligencia al periférico. Por ejemplo, el controlador del disco. Es un conjunto de circuitos que le dan la posibilidad de leer y escribir en el

## 01:15:54 – 01:20:54

disco. Mueven los motores, mueven las cabezas. le codifican la lectura que hace, etcétera, etcétera. Ese circuito, cuando termina la operación que le mandé a hacer, genera una señal. Tiene una señal física, tiene un cable, que es el pedido de interrupción. Normalmente el pedido de interrupción, además de ser una señal física, una señal booleana, 0 o 1, esa además se ve reflejado en el registro de estado en un bit, que ese bit dice cuándo hay un pedido de interrupción pendiente.

¿Para qué se genera esa señal eléctrica? Pedido de interrupción. Bueno, es para conectarla a la CPU para que la CPU entienda que hay un pedido de interrupción. Entonces, simétricamente al pedido de interrupción, funciona la detección de interrupción. La detección de la interrupción la hace la CPU. tiene una o más, después vamos a ver algunas variantes al respecto, pero pensemos por ahora que tenemos una entrada en la CPU, que es la entrada de pedido de interrupción.

Bien. A los efectos de la generación del pedido de interrupción, Y esta es posiblemente la única diferencia entre el ejemplo informático de las computadoras y el ejemplo de la vida real de nuestro personaje de fantasía, en que difiere el ejemplo con el caso, que es cómo se genera un pedido de introducción. Los pedidos de interrupción siempre se generan por el mecanismo del timbre, el primer timbre, el que suena siempre. Lo que hacen los controladores de entrada y salida cuando tienen un pedido de interrupción es ponen a uno la señal de pedido de interrupción y solo la apagan cuando la ejecución de la rutina de interrupción pasa por alguna instrucción que procede a hacer algo sobre los registros del controlador de entrada y salida que le dicen al controlador de entrada y salida, ok, te atendí.

Algunos controladores de entrada y salida dan por atendido su pedido de interrupción cuando le leen el registro de estado, otros cuando leen el registro de datos. Otro cuando leen el de datos y el de estado. Otro cuando escriben en el de datos. O sea, ¿cuándo es que un controlador de entrada y salida da por satisfecha la interrupción, da por satisfecho el pedido de interrupción que hizo? Depende del controlador. No hay una regla general. Pero siempre consiste en hacer algo sobre los registros. Y hasta que no se haga eso que el controlador está esperando, El bit sigue, esa señal sigue en uno. Sigue el timbre sonando.

¿OK? Eso se llama generación por nivel. ¿Por qué se llama por nivel? Porque lo que importa es el valor actual de la señal, el nivel de la señal. Nivel 0 es no hay pedido. Nivel 1, hay pedido. ¿OK? Ahora bien, la CPU en el mecanismo de detección de la interrupción tiene dos formas de hacerlo.

Tiene la forma detección por nivel, La detección por nivel es, mientras la entrada de pedido de introducción a la CPU esté en 1, hay un pedido de introducción pendiente.

## 01:20:57 – 01:25:58

Es el ejemplo del timbre. Mientras el timbre está sonando, hay un pedido de introducción. Hay alguien en la puerta que está esperando ser atendido. Pero la CPU también tiene la detección por flanco. La detección por flanco es aquella en la cual la CPU entiende que hay un pedido de interrupción cuando ocurre una transición de 0 a 1 en su entrada de pedido de interrupción. Es el ejemplo del timbre tipo GOM. Cuando aprieto el timbre y ocurre la transición, ocurre el GOM. En el ejemplo de CPU Rodríguez, Lo hacíamos en la generación.

Los dos tipos de timbre eran lo que eran distintos. En las CPUs, en realidad, el timbre funciona siempre igual. El que funciona distinto es la CPU. La detección por flanco o por nivel ocurre en la CPU. Y eso es lo único que es distinto en el mundo... computacional respecto al cuento que hicimos. Vamos a ver cómo se hace para... ¿Qué ocurre cuando hay que atender? Atención del pedido de introducción. Por ahora vamos a quedarnos con que tenemos una entrada en la CPU que es la entrada que...

procesa los pedidos de interrupción. O sea, por allí llegan los pedidos de interrupción. Y esa entrada funciona por nivel o por flanco. O sea, detecta por nivel o detecta por flanco. Vamos a suponer que, ya sea por un mecanismo o por otro, detectó la CPU un pedido de interrupción. O sea, llega un pedido de interrupción. Vamos a ver ahora, en secuencia, ¿Cuáles son los pasos que realiza la CPU para atender ese pedido de interrupción? Siguiendo un poco el ejemplo, ¿qué suponen que es lo primero que hace la CPU cuando recibe un pedido de interrupción?

¿Y qué es terminar de hacer lo que estaba haciendo en sentido de CPU? Termina de ejecutar la instrucción en curso. O sea, lo primero que hace es termina de ejecutar la instrucción en curso. que es el efecto visible, en realidad se obtiene desde el momento en que la CPU lo que hace es fijarse en el pedido de introducción en la última etapa del ciclo de instrucción. En el write. ¿Se acuerdan que Aquel ciclo de instrucción que vimos, fetch, decode, read, execute, write.

Bueno, en realidad, la CPU lo que hace es, durante todo el ciclo de instrucción, de ejecución de instrucción, no se fija en el pedido de introducción, se fija en la etapa de write. Y cambia el fetch en función de si hay pedido de introducción o no. O sea, modifica la próxima instrucción que va a ejecutar en función de si hay un periodo de interrupción. Si uno lo ve desde lo macro, es como que termina la instrucción que está siendo ejecutada.

## 01:26:00 – 01:31:02

Como lo hace, bueno, se fija solamente al final de la instrucción actual si hay un periodo de interrupción. ¿Se entendió eso? OK. Bueno. ¿Qué hace a continuación? ¿Qué se imaginan ustedes que hace? ¿Qué así hace Pedro Rodríguez? Exacto. ¿Y qué guarda esa instrucción, les parece a ustedes? ¿Guarda la instrucción? ¿Guarda la siguiente instrucción?

Guarda dirección, exactamente. Guarda la dirección de la próxima instrucción que hubiera ejecutado. Ojo, no es la dirección de la próxima instrucción de memoria. Es la dirección de la próxima instrucción que la lógica del programa indica. Por ejemplo, si la instrucción donde ocurre el pedido de interrupción es un salto, guarda la dirección del salto, si es que ese salto se hubiera ejecutado, o guarda la siguiente instrucción, la memoria, si el salto no se ejecutaba.

¿Ok? Bien. ¿Qué es lo que es a continuación? Volvamos por un minuto al ejemplo porque faltó un detalle para que ustedes sepan qué hay que hacer en este siguiente paso. Supongamos el ejemplo que nuestro amigo Sepedro Rodríguez tiene varios teléfonos. Y los tiene ahí todos en la mesita. Cuando está estudiando y suena el teléfono. ¿Qué tiene que hacer? Aparte de terminar la sentencia, la frase donde estaba, marcar donde dejó y atender. Primero fijarse qué teléfono está sonando.

O sea, tiene que identificar el teléfono que está pidiendo interrupción. Y bien, ¿qué mecanismos se imaginan ustedes que puede haber para que ese Pedro Rodríguez sepa qué teléfono está sonando? ¿Qué? Prueba y error. Eso significaría... Levanto uno, no es, levanto el otro, no es, levanto, es. O que tengan tonos diferentes. O que tengan una lucecita también. O sea, puede haber un mecanismo hardware por el cual es el propio teléfono, a través de su hardware, ya sea por el tono del timbrado distinto o porque tiene una lamparita, que está indicando a la CPU cuál es el que está sonando, o por un mecanismo soft, que significa emplear un procedimiento, un algoritmo, de averiguo, no es, averiguo, no es, y así hasta que encuentre cuál es.

Entonces, al igual que CPU Rodríguez con los múltiples teléfonos, La CPU, luego que termine de ejecutar la instrucción en curso, luego que guarda la lección de la próxima instrucción que hubiera ejecutado, lo siguiente que tiene que hacer, ¿qué es? Tiene que identificar el controlador que pidió la introducción. Es decir, tenemos que saber cuál controlador de entrada y salida fue el que pidió la introducción. Una vez que tiene identificado el objetivo que va a seguir, o sea, ¿cuál es el objetivo del mecanismo de interrupción? Ejecutar la rutina de interrupción, ¿no?

¿Se acuerdan que una de las definiciones que dimos fue la ejecución de una rutina,

## 01:31:02 – 01:36:03

una pieza de código, invocada por el hardware, por decirlo de alguna manera, ¿no? Entonces, una vez que logró identificar el control de entrada y salida, sabe cuál es la rutina que corresponde a ese controlador. Claramente, la rutina que atiende el teclado no es igual que la rutina que atiende el disco o que la rutina que atiende el puerto de internet. Son cosas totalmente distintas. Lo que hay que hacer para que, digamos, en el caso que esté interrumpiendo ya el disco, es totalmente distinto que el caso que está interrumpiendo el teclado. Entonces, lo que tiene que hacer es obtener dirección de la rutina de interrupción.

Los mecanismos habituales para obtener la dirección de la rutina de interrupción utilizan lo que se llama un vector de interrupciones. En el paso anterior, al momento que se identifica cuál es el control de entrada-salida que está pidiendo la interrupción, se logra un identificador de ese controlador y ese identificador se utiliza como un índice, hay una estructura de tipo array, de tipo vector, donde están guardadas las direcciones de memoria donde se encuentra la primera instrucción de la rutina que va a atender ese pedido de introducción particular. Ese vector tendrá dirección de comienzo de la rutina del teclado, dirección de comienzo de la rutina del disco, dirección de comienzo de la rutina del mouse y así sucesivamente.

Entonces, con el identificador que obtengo del control de entrada y salida, voy a ese vector, obtengo la dirección de la rutina. Hago una cosa que por ahora no voy a decir y lo último que hago que es... pasa a ejecutar rutina de atención. Entonces, el último paso de la secuencia es pasar el control a la rutina de atención de la interrupción. ¿Qué eso qué significa? Es hacer el fetch de la primera instrucción de la rutina de atención de la interrupción.

¿Dónde hace ese fetch? En la dirección que obtuvo del vector de interrupciones en función del identificador del pedido de interrupción. ¿Se entendió hasta acá? Bien, les dije que hay que dejarlo en un lugar. ¿Por qué hay que dejarlo en un lugar? Porque hay algo más que hace la CPU. Que no es tan claro el ejemplo de la vida real que tengas necesario, pero sí necesario a nivel laboral. de programa. Y lo que hace la CPU antes de comenzar a ejecutar la rutina de interrupción es enmascarar las interrupciones.

Y ustedes estarán preguntando, ¿qué diablos es enmascarar las introducciones? Pasamos de por Rodríguez al zorro o alguna de esas otras fábulas de por ahí. Bien. ¿Se acuerdan que dijimos... que una forma que tenía CPU Rodríguez de concentrarse en el estudio y no atender

## 01:36:04 – 01:41:06

ningún pedido de interrupción era ponerse tapones de oídos, auriculares, lo que fuera, y dejaba de escuchar todos los pedidos de interrupción. ¿Cómo hace la CPU real, digamos, para hacer eso? ¿Qué mecanismo tiene? Bueno... Las CPUs tienen por allí, en algún lugar, en un registro interno, un bit que es el bit de máscara de interrupción. A veces se llama EI, ese bit, por Enable Interrupt, habilitación de interrupciones.

A veces se llama TE, en algunos procesadores, por trap enable. Se llama trap a un pedido de interrupción. Pero, en definitiva, hay un bit normalmente en un registro de la CPU, en el registro interno, que ese bit, si está en uno, las interrupciones se procesan. Y si ese bit está en cero, las interrupciones se ignoran. ¿Cómo se hace? ¿Cómo funcionan entonces ese bit? En realidad, cuando la CPU consulta el estado del pedido de interrupción en la etapa de write, al finalizar la ejecución de la instrucción, lo que hace es fijarse si el AND de entre el pedido de introducción hardware, el que está detectado en la entrada hardware de pedido de introducción, y ese bit da 1 o da 0.

Si da 0, no hay pedido de introducción. Si da 1, hay pedido de introducción. Entonces, ¿cuál es el efecto de poner ese bit a 0? ¿El AND cuánto va a dar? Cero, siempre. Con lo cual, para la CPU no va a haber interrupciones. No va a haber pedido interrupción. Por más que exista a nivel de hardware, pedir interrupción para la CPU no va a haber. ¿Por qué se llama bit de máscara? Por aquello famoso de las máscaras que se usan para los ANDs. ¿Se acuerdan por qué se llama máscara algo que yo explico en un AND?

Porque los lugares que están en 1, permiten dejar ver lo que hay en ese lugar en el otro operando del AND. Si hago un AND bit a bit, los unos, AND de 1 con algo, da ese algo. Mientras que el AND de 0 con cualquier cosa, da 0. Con lo cual, una máscara permite quedarnos solamente con los bits que yo quiero. Esta máscara es de un solo bit, con lo cual, O deja pasar el valor de la interrupción o lo bloquea. ¿Qué significa enmascarar las interrupciones? Significa poner ese bit a cero. Ustedes se preguntarán, ¿por qué hace esto la CPU? La explicación tiene que ver con el propio mecanismo de interrupción.

¿Qué pasa? Puede pasar dos cosas. Podemos tener problemas con esto o podemos tener problemas con la rutina de interrupción. ¿Por qué podemos tener problemas con esto? Supongamos que hay un pedido de interrupción. del teclado y ocurre simultáneamente, supongamos esto, hay un pedido de interrupción en el teclado y Ejecuto todo esto, termino la instrucción que está en curso, guardo la próxima instrucción que había en el programa, identifico que es el teclado, obtengo la instrucción del teclado y supongamos que no está esto.

Y voy a ejecutar la instrucción del teclado. Comienza a ejecutar la primera instrucción del teclado y en ese momento interrumpe el disco. ¿Qué hago?

## 01:41:06 – 01:46:05

Si no hice esto, tengo que atenderla. Entonces, termino de ejecutar la primera instrucción de la rutina de interrupción del teclado. Guardo la dirección de la próxima instrucción de la rutina del teclado. Exactamente. Potencialmente, dependiendo de cómo haga eso de guardar, potencialmente pierdo la dirección del retorno original. Entonces, lo que tendría que lograr en ese caso es la primera instrucción de rutina de introducción tendría que salvar eso.

Y si eso no es estrictamente posible porque tengo que obtener una dirección y tengo que implementar alguna cosa, tengo un riesgo de perder la dirección original. El otro problema que ocurre es el siguiente. Supongamos que En realidad, tengo una rutina de introducción de teclado. Vamos a poner teclado. Y paso a ejecutar la rutina de introducción de teclado. Y leo la tecla. y la voy a guardar en una estructura de memoria, en una variable de memoria, para procesarla, y me interrumpe de vuelta el teclado.

¿No? Como, si esto no está, yo termino de ejecutar la instrucción que guardaba la tecla en la variable, voy... Guardo la dirección de retorno, que es la siguiente rutina de introducción. Supongamos que esto funciona, que tengo un stack para hacer eso. No tengo problema. Identifico, es el control de entrada y salida del teclado. Obtengo la dirección del teclado, llamo de vuelta a la misma rutina. La rutina viene, lee la tecla y la guarda en la variable. ¿Qué hice? Pisé la tecla anterior.

Perdí la tecla anterior. ¿Y eso por qué? Porque la rutina de introducción del teclado que yo escribí no tiene la característica de lo que se llama ser reentrante. Que pueda llamarse varias veces a sí misma en el medio. O sea, que pueda ser interrumpida por sí misma. Si uno puede escribir rutinas reentrantes, o sea, rutinas que acepten esa situación, pero si no tengo el cuidado ese, ahí lo que estaría perdiendo es teclas. ¿No? En cambio, si yo enmascar las interrupciones, yo leo la tecla, la guardo en la variable, termino de procesarla, salgo de la rutina de interrupción y ahí recién entro de vuelta.

Porque la interrupción quedó pendiente de atenderse. Y ahí no tengo problema. Porque ya terminé de ejecutar la rutina de interrupción. ¿Se entiende? Entonces, por esa razón, para evitar problemas de de consistencia, ya sea porque tengo problemas para procesar adecuadamente el almacenamiento de las direcciones de retorno donde tengo que volver, o para poder programar sin preocuparme por la reentrancia, es que las CPUs enmascaran los pedido de introducción antes de entrar a ejecutar la rutina de introducción.

Entonces, a menos que explícitamente el programador habilite de nuevo las introducciones, es decir, ponga ese bit A1 nuevamente en forma explícita en el código de la rutina de introducción, las introducciones están siempre deshabilitadas, están impedidas, inhibidas durante toda la ejecución de la rutina de introducción. hay instrucciones específicas para poner a 1 y a 0 ese bit. Nosotros en alto nivel la vamos a llamar por dos funciones, enable y disable. Estas funciones de alto nivel se traducen en instrucciones de máquina.

Que luego vamos a ver, por ejemplo, en el 8086, hay una instrucción que es STI,

## 01:46:06 – 01:51:10

que lo pone a 1 el bit de máscara. Y una instrucción CLI, que lo pone en 0. Entonces, al llamar a la rutina de introducción, antes de llamar a la rutina de introducción, hay que comenzar a ejecutarla. Ese bit se pone en cero, se enmascaran las interrupciones. Y las rutinas de interrupción, al final de todo, cuando retornan, el retorno de una rutina de interrupción no es un retorno cualquiera, no es un retorno de una rutina genérica. Se usa una instrucción específica de la máquina que es retorno de interrupción. Esa estructura se llama IRET o RETI, depende del procesador, del lenguaje de assembler del procesador.

Pero lo que hace es pasar a ejecutar en la dirección guardada y además poner a uno el bit de pedido de interrupción. O sea, repone... el 1 que estaba en el bit de máscara de introducción al momento de ocurrir la introducción. Y vuelve a ejecutar la siguiente instrucción que hubiera sido ejecutada para que la cosa siga como si nada hubiera pasado. ¿Se entendió esto? ¿Sí? ¿Preguntas?

Raro que no haya preguntas. Yo creo que ustedes están en un mar de dudas, pero bueno, capaz que se ahogaron, entonces ya no da ni para preguntar. Bueno. Vamos a profundizar algunos de los aspectos que allí dijimos... medio genéricamente. En particular me interesa profundizar el tema de cómo se identifica cuál control de entrada-salida fue el que interrumpió. O sea, vamos a ver el tema de identificación. El problema de identificación es un problema que tiene distintas soluciones.

Nosotros dijimos, la CPU puede tener o va a tener una entrada de pedido de introducción. Y si es lo único que la CPU tiene una entrada de pedido de introducción y no hay más nada para hacer, ¿cuál es la única forma de encontrar qué control de entrada de salida fue el que pidió de introducción? Revisarlo, o sea, hacer el algoritmo, hacerlo por software. Si hay una única entrada y un único pedido de interrupción, va a haber una única rutina de atención e interrupción porque yo no puedo identificarlos. Entonces, esta etapa en realidad no existe. La dirección la obtengo de un solo lugar porque hay una única rutina de atención e interrupción y la rutina de atención va a tener que, al principio de la misma, salir a fijarse en los registros de estado de cada uno de los controles hasta encontrar el que pidió interrupción.

¿Ok? Bien. Casi todas las arquitecturas de computadora implementan mecanismos por hardware. Un poco más, digamos, ¿cómo decirlo? Que colaboran con el programador para que no tenga gasto por software. Y que haya mecanismos por hardware. Uno de los mecanismos por hardware es lo que se llama INT-A. Este es el mecanismo en particular que diseñó Intel para sus procesadores x86 y que continúa la historia en el tiempo hasta los procesadores actuales Intel.

## 01:51:10 – 01:56:13

INT-A es la CPU, tiene una entrada de pedido de introducción, INT, y una salida... Int A, que es Interrupt Acknowledge, o reconocimiento de interrupción o aceptación de la interrupción. Es la notificación externa, hacia afuera, de que aceptó el pedido de interrupción. Entonces, ¿cuál es la idea? La idea de Intel fue tener la CPU, Aquí un controlador de entrada-salida. Aquí otros. Acá tengo la memoria.

Y voy a diferenciar del bus estas dos líneas, la INT y la INTA. Todos los controladores tienen su pedido de interrupción conectado en formato orcableado a la entrada INT. Esto es una entrada. Y acá están en OR cableado. Todos se unen por OR cableado a la única entrada de introducción del procesador Intel. Y la salida, que es INT A, va a la entrada INT A del primer controlador, que a su vez tiene una salida de INT A que va hacia el siguiente controlador, a la entrada de Int A del siguiente controlador, que a su vez tiene una salida de Int A que va al siguiente en la cadena y así sucesivamente.

O sea, cada controlador tiene una entrada de Int A y una salida de Int A. ¿Se acuerdan? Int A es Interrupt Acknowledge. Entonces, ¿cómo es el mecanismo diseñado por Intel? Intel dice, cuando la CPU procesa el pedido de interrupción y llega a este punto, a que tiene que identificar el control dentro de la salida, activa la salida Int A. Y espera que el control dentro de la salida que está interrumpiendo, que está pidiendo interrupción, coloque en el bus de datos su identificador.

Y entonces la CPU levanta el IN A y hace una lectura del bus de datos. Lee lo que haya en el bus de datos. Si todo funciona como Intel espera, ¿qué estará leyendo? No. Estará leyendo el identificador del controlador que pidió interrupción. ¿No? Entonces... Si todo funciona como se espera, cuando la CPU levanta el Int A porque llegó a esta etapa, el controlador que está pidiendo la opción, coloca en el bus de datos el identificador, su identificador, la CPU lee, obtiene el identificador.

Y después sigue. Obtiene la elección del vector. Sí. Justo la pregunta que iba a hacer yo. ¿Qué pasa si hay dos que al mismo tiempo están pidiendo interrupción? ¿Qué? ¿Por qué es el primero en el orden? ¿Por qué es el primero en el orden? Efectivamente, que los controles de entrada y salida tengan una entrada de int A y una salida de int A y se encadene así, es para establecer un orden jerárquico en

## 01:56:13 – 02:01:12

la tensión del pedido de interrupción. Entonces, ¿qué sucede? Si un control de entrada y salida no está pidiendo interrupción, copia en su salida de int A el valor de la entrada de int A. Pero si un controlador de entradas está pidiendo introducción, no copia el int a hacia los demás. Y él coloca en el bus de datos su identificador. Entonces, fíjense en que eso funciona. ¿Por qué? Porque suponga que salga acá uno del medio que no dibujé. Ese que pidió. El primero no pidió.

Entonces, cuando venga el int a, esta entrada va a ser a 1. La salida de int a va a ser 1. Va a llegar el control del medio. El control del medio va a recibir una entrada int a en 1. Pero él está pidiendo interrupción. Con lo cual, ¿qué va a hacer? No va a poner en 1 su salida. Va a dejarla en 0. Y va a colocar en el bus de datos su identificador. Como el tercer controlador, por más que esté pidiendo interrupción, no le llegó una A, porque lo bloqueó el controlador anterior, para el último controlador, la CPU no atendió todavía la interrupción.

Con lo cual, no va a hacer nada. Es una forma de resolver el conflicto que habría, que no se puede resolver por tiempo, porque sería muy arriesgado. Entonces establece un encadenamiento lógico por hardware, digamos, un encadenamiento jerárquico, perdón, por hardware, para que el primero en la cadena que esté pidiendo interrupción bloquee la propagación de la señal de interrupción, perdón, de acknowledge de interrupción, y sea él el que conteste el pedido de la CPU. ¿Bien? Bueno, resulta que Intel... Este diseño lo hizo con un identificador de 8 bits.

Esto viene de la época del 80-80, poco menos. Entonces, de 8 bits, por lo tanto, su vector de interrupciones tiene 256 lugares. Porque si tenemos un identificador de 8 bits, puede haber 256 identificadores distintos, con lo cual puede haber 256 rutinas de introducción distintas. Este mecanismo, si bien ingenioso, fue bastante criticado en su momento. ¿Por qué? Primero, porque Intel esperaba que todos los fabricantes adoptaran este procedimiento, en particular todos los fabricantes de controles de entrada y salida.

Los de Intel, por supuesto, que hacían esto. Pero los demás, la propuesta de Intel era sumate a esta definición, a esta especificación. En ese momento, cuando Intel intenta imponer este mecanismo, Se daba que Intel no era el líder de la industria de microprocesadores. El líder de la industria de microprocesadores era Motorola. Estamos hablando de fines de la década del 70, muy al principio de la década del 80, cuando todavía el PC no se había impuesto como estándar. Y los controladores que se diseñaban para el entorno Motorola, que era el estándar de facto de los microprocesadores, o Los Rockwell, los 6500, que eran una copia de los Motorola que se usaban en Apple, en las Apple II, no usaban este mecanismo.

Tenían un pedido de interrupción y no tenían identificador, punto. No había un identificador en ningún lado, no ponían nada en el bus de datos, no hacían nada de esto. Con lo cual, toda familia de controladores que se producían para los Motorola, no funcionaban en procesadores Intel. ¿Y cuál era el otro problema? Que en realidad podía suceder que esos 256 controles distintos que teníamos, bueno, podíamos tener un problema con si queríamos asignarle un identificador distinto realmente a cada controlador distinto. Entonces, supongan que

## 02:01:13 – 02:06:13

Intel fabrica un control de teclado y se le asigna un identificador, pero hay otra fábrica que le fabrica un control de teclado que es levemente distinto, su rutina de atención es distinta. Entonces no podría tener el mismo identificador, porque si no, yo invocaba la misma rutina de interrupción que, como el teclado es un poquito distinto, iba a ser macana si no iba a funcionar. Tendría que asignarle un identificador distinto a cada fabricante de cada tipo de controlador y rápidamente se me acaban los identificadores. Entonces, en realidad, este procedimiento no fue muy exitoso. Y de hecho, Intel lo abandonó. Aunque no del todo, sino que lo que hizo básicamente es usar un truco para adaptarlo.

¿Cuál fue el truco? Y con eso terminamos por el día de hoy. El truco fue el controlador de interrupciones. ¿Cómo funciona el controlador de interrupciones? Funciona así. Tengo la CPU. Tengo un controlador específico que se llama controlador de interrupciones. Y tengo los controladores de entrada y salida. Vamos a hacerlo separado porque se va a confundir si no. Creo un controlador de entrada-salida especial que se llama controlador de interrupciones.

¿Qué es lo que hace el controlador de interrupciones? Recibe los pedidos de interrupción de controladores de entrada-salida que no tienen implementado el mecanismo INT-INT-A y los convierte al mecanismo INT-INT-A. El controlador de interrupciones tiene una salida de pedido de interrupción que va conectada a la entrada de pedido de interrupción de la CPU. Y tiene una entrada de interrupt acknowledge que va conectada a la salida de aceptación de la interrupción de la CPU. Y luego tiene 8 entradas de pedido de interrupción que se enumeran de IRQ por Interrupt Request 0 a IRQ 7. Y este controlador es totalmente programable.

Yo le puedo decir cuál es el identificador asociado a cada una de las entradas de pedido de interrupción. Le puedo decir cuál es el sistema de detección, si por flanco o por nivel, de cada una de las entradas de pérdida de interrupción. Le puedo decir cuál es el nivel de prioridad de cada una de las líneas de entrada de interrupción. Todo eso, ¿cómo lo hago? Programando registros que tiene el controlador de interrupciones.

## 02:06:15 – 02:08:57

Entonces, ¿cómo es el mecanismo? Supongamos que interrumpa un pedido de interrupción el controlador este, el primero. Él va a levantar su salida de pedido de interrupción que va a llegar como un 1 a la entrada IRQ0 del controlador de interrupciones. El controlador de interrupciones va a ver que hay un pedido de interrupción, por lo tanto va a levantar su pedido de interrupción en el CPU. La CPU va a llegar, va a recibir el pedido de interrupción, va a completar la instrucción en curso, va a guardar la dirección de retorno y va a pasar a identificar el dispositivo. ¿Cómo hace eso? Levanta su salida INTA a 1.

En ese momento el controlador de interrupciones recibe en su entrada de aceptación de la interrupción un 1. Y coloca en el bus de datos el identificador que tiene programado para el IRQ0. Que puede ser cualquiera, el que el programador decidió que sea. Con ese identificador va al vector de interrupciones y así sigue sucesivamente. Entonces, la ventaja del controlador de interrupciones es que permite usar controladores que no estén diseñados específicamente para el mecanismo INT-A y que es absolutamente programable. Puedo programarle todo. Cuáles son los identificadores, cuál es la prioridad. Puedo enmascarar, o sea, puedo apagar selectivamente una IRQ u otra.

Y también estos controladores de interrupciones se pueden usar en cascada. Yo puedo... Poner otro controlador de interrupciones que interrumpa a este. En particular, la arquitectura PC, los PCs tienen dos controladores de interrupciones en cascada. Para un total de 15 interrupciones distintas. ¿Por qué 15? Porque hay una que estoy usando en la cascada. O sea, pierdo una por tener la cascada. Cascada es, conecto un segundo controlador de interrupciones, cuyo pedido de interrupción, su salida de interrupción, entra en una IRQ.

Y así podría seguir, podría poner todos en cascada, una cantidad en cascada. La arquitectura PC pone dos. Bien, preguntas. Si no hay preguntas, nos vemos el viernes.
