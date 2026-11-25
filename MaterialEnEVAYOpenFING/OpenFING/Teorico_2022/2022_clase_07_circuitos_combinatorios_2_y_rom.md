---
id: "T03_2022_clase_07_circuitos_combinatorios_2_y_rom"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T03"
tema: "Álgebra de Boole, circuitos combinatorios y memorias ROM"
tipo: "teorico_2022"
anio: 2022
numero: 7
titulo: "Clase 07: Circuitos combinatorios II y ROM"
duracion: "02:17:55"
fragmentos: 28
subtitulos: 1768
palabras: 12551
fuente_vtt: "OpenFING/Teorico_2022/vtt_originales/2022_clase_07_circuitos_combinatorios_2_y_rom.vtt"
archivo_jsonl: "OpenFING/Teorico_2022/2022_clase_07_circuitos_combinatorios_2_y_rom_fragmentos.jsonl"
fuente_drive: "https://drive.google.com/file/d/1ASP8aIjzwC2EDsW0Toaeg8PaWMoctbAE/view"
---

# Clase 07: Circuitos combinatorios II y ROM (2022)

- **Tema:** T03 — Álgebra de Boole, circuitos combinatorios y memorias ROM
- **Tipo:** Clase teórica (2022) | **Año:** 2022 | **Duración:** `02:17:55` | **Fragmentos:** 28 | **Palabras:** 12551
- **VTT original:** `OpenFING/Teorico_2022/vtt_originales/2022_clase_07_circuitos_combinatorios_2_y_rom.vtt` | **JSONL RAG:** `OpenFING/Teorico_2022/2022_clase_07_circuitos_combinatorios_2_y_rom_fragmentos.jsonl`

> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:00 – 00:05:03` | 523 | Buenas noches. Hoy vamos a continuar con el tema que comenzamos la vez pasa... |
| `p002` | `00:05:03 – 00:10:02` | 362 | cosita, pero en principio tiene un conjunto de M entradas y n salidas. Esta... |
| `p003` | `00:10:03 – 00:15:07` | 425 | aplicar un método de minimización que será Carnot si la cantidad de filas e... |
| `p004` | `00:15:11 – 00:20:12` | 471 | La columna I. Pero si yo no sé la cantidad de 1, sí quiero hacerlo genérico... |
| `p005` | `00:20:12 – 00:25:16` | 444 | siempre utilice la misma, es un circuito estándar. ¿Se entiende? Ahora desp... |
| `p006` | `00:25:18 – 00:30:18` | 417 | vamos a ponerlo así para que quede con un decodificador de M entradas, dond... |
| `p007` | `00:30:19 – 00:35:25` | 471 | cierto índice o una dirección que me dice o me selecciona qué elemento del ... |
| `p008` | `00:35:29 – 00:40:32` | 426 | La otra utilidad que tienen las ROMs es una utilidad que, ¿se acuerdan? La ... |
| `p009` | `00:40:32 – 00:45:33` | 522 | no podría estar almacenada en esa memoria volátil, en esa memoria que se va... |
| `p010` | `00:45:34 – 00:50:33` | 538 | En particular con el objetivo de contener, almacenar los programas BIOS de ... |
| `p011` | `00:50:35 – 00:55:34` | 518 | contenido en la propia fábrica, en la propia planta de producción de los PC... |
| `p012` | `00:55:42 – 01:00:44` | 603 | Un detalle interesante es que si ustedes ven alguna EPROM usada, o sea las ... |
| `p013` | `01:00:45 – 01:05:47` | 486 | donde si yo le inyecto determinadas corrientes o tensión, no importa, logro... |
| `p014` | `01:05:49 – 01:10:45` | 513 | rapidísimo un disco duro que hace digamos hasta que aparecieron los discos ... |
| `p015` | `01:11:43 – 01:16:45` | 379 | Bueno, vamos a ver los conceptos de capacidad y organización de las memoria... |
| `p016` | `01:16:46 – 01:21:48` | 476 | del departamento de marketing de los discos duros en la época de la histori... |
| `p017` | `01:21:50 – 01:26:49` | 401 | otra de un k por 8. ¿Cuántas entradas tiene una memoria ROM de un k por 8? ... |
| `p018` | `01:26:51 – 01:31:51` | 369 | Exacto. Como dice el compañero, conecto. La de arriba va a tender la parte ... |
| `p019` | `01:31:52 – 01:36:54` | 465 | de 0. Bueno, en realidad... Me salté un paso, ¿no? Podríamos verificar, per... |
| `p020` | `01:36:54 – 01:41:55` | 554 | Estoy haciendo esto, digamos, de... Acá pongo el A9 aquel, ¿no? O sea, y ac... |
| `p021` | `01:41:56 – 01:47:02` | 392 | Esto sería D1, D0 y esto es D0 y esto es D7. Esta es la entrada A de contro... |
| `p022` | `01:47:02 – 01:52:07` | 395 | multiplexores o usando la SANS y la SORT en forma más sencilla. Preciso. Pr... |
| `p023` | `01:52:09 – 01:57:09` | 530 | Es decir, si yo uno dos salidas, la D7, bueno, la uno y la saco como D7... ... |
| `p024` | `01:57:15 – 02:02:15` | 459 | Esto también recibe el nombre de tri-state. O lógica de tres estados. Y bue... |
| `p025` | `02:02:17 – 02:07:19` | 560 | por un lado el A10 negado en uno y directo en otro. Y aquí va a tener el Op... |
| `p026` | `02:07:19 – 02:12:19` | 307 | construyan ROMs completas. Y bien, y para terminar veamos un caso que se es... |
| `p027` | `02:12:23 – 02:17:24` | 474 | Tenemos que elegir entre, claro, ¿qué 8 bits tengo que presentar a la salid... |
| `p028` | `02:17:26 – 02:17:55` | 71 | La mayoría de las comportas no tiene tree state. La mayoría de los integrad... |

---
## 00:00:00 – 00:05:03

Buenas noches. Hoy vamos a continuar con el tema que comenzamos la vez pasada de los circuitos combinatorios, que en definitiva son parte de esa construcción que estamos haciendo para llegar a entender, a definir lo que es una computadora. Hasta ahora vimos estos circuitos que en definitiva son aquellos, dijimos la vez pasada, en los que la salida del circuito está determinada en forma exclusiva por el valor actual de sus entradas, por la combinación de valores de las entradas. De ahí el nombre de circuito combinatorio.

Y hoy vamos a continuar, en realidad, viendo un caso bastante particular de circuitos combinatorios, pero que por sus características y por sus aplicaciones merecen tener una consideración especial dentro del curso. Y me estoy refiriendo a las llamadas ROM. ROM es una sigla que significa Read Only Y bueno, no va a ser la primera vez que en esta industria nos topemos con algunas siglas, algunos nombres, por lo menos curiosos o por lo menos cuestionables o polémicos, por decirlo así, ¿no?

Porque la traducción literal de Read Only Memory es memoria de solo lectura. Es decir, estamos hablando de una memoria que solamente se puede leer. Y claramente se contradice bastante con el concepto que nosotros intrínsecamente y sin haber hecho todavía el resto del curso de arquitectura, traemos de lo que es una memoria, ¿no? La memoria o una memoria. ¿Ustedes qué piensan que debe tener como característica? Guardar cosas, ¿no? Almacenar cosas. Ahora, si yo solamente puedo leer, ¿cómo almaceno? Para almacenar, ¿qué tengo que hacer?

Tengo que poder escribir en la memoria, ¿no? Entonces, parece medio extraño... Que tengamos una memoria que es solo lectura. O sea, que solamente la puedo leer. Esto tiene algunas explicaciones. Uno es esa manía que tiene la industria electrónica, que también copió la industria informática, de llamar a todo por siglas de tres letras. Entonces, hay que ponerle una sigla de tres letras a cualquier cosa que invente, porque si no, no tiene, digamos... gancho en el mercado.

Hay un tema ahí de marketing que no se logra mucho entender, pero funciona así. Y lo otro es por analogía. En realidad después vamos a ver unas memorias, como deben ser, ajustadas a derecho. que sí se puede guardar cosas, se pueden escribir y se pueden leer lo que se escribió, o sea, almacenan información, que tienen una forma de estar organizadas muy parecida, prácticamente la misma, que las que vamos a ver como Read Only Memories. Y como decíamos hoy, las Read Only Memories son en definitiva un circuito combinatorio.

Un caso particular del circuito combinatorio, porque vamos a ver que En cualquier momento las salidas de una ROM está determinada en forma exclusiva por los valores a sus entradas. En cada combinación de entradas tengo una salida. ¿Ok? Bien. Antes de seguir, ¿se entendió la clase pasada cómo se diseña un circuito combinatorio? Es decir, los pasos, hay alguna duda, alguna consulta sobre lo que vimos? No? Bien, entonces avancemos a este circuito particular que básicamente se representa por una caja negra que en principio, después vamos a ver que tiene alguna otra

## 00:05:03 – 00:10:02

cosita, pero en principio tiene un conjunto de M entradas y n salidas. Estas son las entradas. Las entradas se nombran como am-1, am-2 y así hasta a cero y las salidas como DN-1, DN-2 y así hasta DC. Esto que está ahí entonces es una ROM. La tabla de verdad de este circuito Viene a ser algo como AM-1, AM-2, A0, DN-1, DN-2, T0.

Y acá tendré desde el 0, 0, todos ceros, al 0, 0, 1, 0, 0, 1, 0. Y así hasta el 1, 1, 1, 1 y todos unos. Y acá tendré... De... n-1 sub 0, de n-2 sub 0, de 0 sub 0, de n-1 1, de n-2 1, de 0 1, hasta de n-1. ¿Y cuál sería el subíndice de acá?

El segundo subíndice. Fíjense en que el segundo subíndice que pongo corresponde a la fila. ¿Cuál es esta fila? No. No. 2 a la n. No. 2 a la m menos 1. ¿Por qué? Porque tengo m entradas. ¿No? Una tabla de verdad que tenga m entradas, ¿cuántas filas tiene?

Bueno, tiene todas combinaciones posibles de 0 y 1 tomados de m. Y eso es 2 a la m. Y por lo tanto, la cantidad de filas es 2 a la m. Si arranco en la número 0, termino en la 2 a la m menos 1. ¿De acuerdo? dn-2 2 a la m-1 y el último d0 2 a la m-1. ¿Ok? Ahí puse dn-1 sub 0, dn-2 sub 1, d sub 0 2 a la m-1 como datos genéricos.

Así los puse en genérico. Pero eso en la tabla de verdad concreta de una ROM concreta y específica, van a ser 0s o 1s. ¿Se entiende? O sea, puse una tabla de verdad media genérica porque, en definitiva, yo puedo tener múltiples ROMs distintas. Y tendrán esta tabla de verdad. ¿OK? Bien. Si yo quisiera construir, si ustedes dijeran, bueno, voy a construir de una manera sencilla, porque claro, yo podría tomar cada una para un m y un n concretos, específicos, podría, y por supuesto los valores de sub j respectivos, podría tomar la tabla de verdad correspondiente a la columna n-1,

## 00:10:03 – 00:15:07

aplicar un método de minimización que será Carnot si la cantidad de filas es razonable, la cantidad de bits de entrada básicamente es razonable o será un método numérico que me permita reducir, tendré un circuito reducido, una expresión algebraica reducida de esa función booleana correspondiente a la columna n-1 Y tendré un circuito, tendré también lo mismo para la columna de menos 2 y así hasta completar las n columnas. Tendré entonces el circuito de la ROM. Pero si ustedes dijeran, no, voy a hacer algo más sencillo. Voy a hacer un circuito que por más no sea mínimo, me permita acomodarme a cualquier tabla mientras el número m y n sea conocido, me acomodo después a cualquier tabla de estas.

Si esa fuera la hipótesis de diseño, ¿cómo construirían ustedes el circuito interno de una ROM? ¿Cómo lo harían? Para hablar de una pista, concentrémonos primero en un bit de salida. Vamos a concentrarnos en cuál sería el circuito correspondiente al D sub i sub j. Correspondiente a la columna i y la fila j de la tabla de verdad. O sea, uno que estaría por acá. Y en general voy a pensar cómo haría este para construir todo el de i. ¿Cómo podría, a partir de conceptualizar cómo construiría el de su i sub j, para construir el de su i?

La salida de su i del circuito ROM, circuito combinatorio. Escucho fuertes. Una forma no eficiente, pero segura, de construir un circuito a partir de una tabla de verdad, ¿cuál es? La primera que vimos. A ver si te entendí. ¿Vos querés saber qué valores te llevan de entrada, te llevan al d sub i sub j? ¿No? Y a partir de ahí, no te entendí. Una secuencia de ans para hacer qué. Sí.

Creo que va a ser rumbeado, pero todavía falta algo. Pero vayamos a la básica. Cuando vimos circuitos combinatorios, dijimos tabla de verdad. Dijimos la tabla de verdad. ¿Cuál es la forma más sencilla de expresar una función teniendo la tabla de verdad como una expresión algebraica? La suma de productos canabónicos. Y entonces, considerando la columna I... Sexta, voy a considerar la suma de qué. La suma de todos los productos canónicos que corresponden a la columna I. ¿Cuántos productos canónicos tiene esta función que tiene M entradas? 2 a la M. Efectivamente tiene 2 a la M. ¿Y cómo se arma un producto canónico?

Exacto. Entonces, conceptualmente yo voy a tener un conjunto de ANDs. En particular, en esta columna, ¿cuántas ANDs voy a tener?

## 00:15:11 – 00:20:12

La columna I. Pero si yo no sé la cantidad de 1, sí quiero hacerlo genérico por ahora. Tengo que poner 2 a la m ans. ¿No? Y tengo que poner una or para hacer el or entre todas esas ans. O sea, esta es una or de 2 a la m ans. Entradas. ¿OK? Y estas ANDs, ¿cuántas entradas tienen? N.

Sí. N, si conozco a priori, cuánto vale cada uno de los d sub i. Si no los conociera, lo que podría hacer es agregarle una entrada más y dejarlo con un valor que voy a poner o no en función del valor correcto concreto de d sub i sub j. Entonces esto sería... Desde AM-1 a A0 todas directas a AM-1, AM-2 y A0 las M entradas todas invertidas. Y en el medio todo lo que ustedes deseen.

Todas las combinaciones posibles. Espero que deciden todas. Y aquí, en la de más arriba, le pongo, este sería el de 2 a la m menos 1. Perdón, me faltó el índice inicial. De su i, 2 a la m menos 1. Y este de acá es el D sub i sub cero. Y así lo hago con cada una de las ANDs. Y después, este circuito. que construí con estas 2 a la m ANDs de n más 1 entradas y una OR de 2 a la m entradas, lo repito para cada columna de la tabla de verdad.

O sea, lo repito ¿cuántas veces? N veces. Esto se puede ver de otra manera. ¿Se atendió primero esto? Claro, está bien. Porque vos seguís pensando en qué es construir el circuito mínimo y qué es construir una ROM una única vez. Los fabricantes de ROM no piensan como vos. Los que inventaron la ROM dijeron, no, no, no, yo no voy a hacer algo cada vez que alguien me pida una tabla de verdad distinta de mi ROM. No voy a construir una ROM específica. Voy a directamente conectar esto a un 0 o a un 1, cada uno de los d sub i sub j, en función de lo que me pide a mi cliente.

Mi cliente me va a mandar esto y yo voy a... El circuito ya lo tengo prediseñado, simplemente lo que hago es cambiarle si eso va a un 1 o va a un 0. Con el mismo circuito, haciendo mínimos cambios, consigo construir cualquier ROM Para cualquier cliente que me la pida. ¿No? Exacto. Porque en definitiva, yo lo que estoy logrando es, de esta manera genérica, yo en cada uno de los ANDs que me definen cuál va a estar la salida, voy a colocar el valor 0 o 1 que corresponde a la especificación que me dan. Pero esto me permite que siempre haga, siempre utilice la misma cantidad de AND,

## 00:20:12 – 00:25:16

siempre utilice la misma, es un circuito estándar. ¿Se entiende? Ahora después cuando expliquemos el enfoque de por qué esto es una memory, por qué se llama memory, capaz que queda más claro este concepto. Sí. La entrada, sí. No, ah, perdón, sí, sí, tenés razón. Es M más 1, sí. M más 1. Sí, sí. Bien, entonces, tenemos las ANDs con M más 1 entradas. Tenemos la OR con 2 a la M entradas.

La entrada adicional que tienen las AND corresponde al valor que quiero darle, 01, a cada bit, a cada salida de la ROM. Y eso lo repito n veces porque ese circuito que acabo de dibujar solamente corresponde a una columna, una de las n columnas de la ROM. Sí. Bien. El compañero acaba de preguntar. si en la práctica se utilizan estas ORs con tantas entradas o se ponen en cascada ORs de menor cantidad de entradas. Las respuestas son dos posibles.

Primero, cuando vos consideras las familias de circuitos integrados que implementaron las comportas estándar, y que de alguna forma fueron los primeros circuitos integrados que existieron en la industria disponibles, tienen un número limitado de entradas. Hay de 2, de 3, de 4, alguna llega a tener, creo que la más grande que hay disponible tiene 13 entradas o algo así. Pero no es infinita la disponibilidad. Cuando vos diseñas un circuito, y sos por ejemplo un fabricante de ROMs, no estás limitado a eso e internamente vos de alguna forma... Si te acordás cómo se hacía la NOR, es cuestión de agregar transistores simplemente.

Hay ciertas limitaciones por algunas consideraciones electrónicas que tenés que tener en cuenta, pero esa restricción se te levanta bastante. Lo cual no quiere decir que si este M es muy grande, termines haciendo algún tipo de cascada. Pero, digamos, por eso que la respuesta es media ambigua, porque no hay una respuesta única a tu pregunta. ¿Alguna otra duda? Esta se puede ver de otra manera. Ustedes se acuerdan que la vez pasada vimos algunos circuitos, algunos bloques constructivos y en particular vimos uno que tiene una forma parecida a esta.

Que tiene eso de tener ANDs que reciben todas las variables de entrada y las reciben en forma directa e inversa en todas sus combinaciones. ¿Qué circuito hacía eso? ¿Tenía su circuito interno hecho de esa manera? ¿El multiplexor? No. Porque el multiplexor... Bueno, sí está bien. El multiplexor tiene alguno de esas, sí. Pero hay otro que hablamos que justamente servía para elegir cosas. qué circuito servía para elegir cosas el decodificador exactamente el decodificador es un circuito que sirve para elegir y entonces yo puedo hacer esto

## 00:25:18 – 00:30:18

vamos a ponerlo así para que quede con un decodificador de M entradas, donde le coloco las entradas A. Dado que tiene M entradas, ¿cuántas salidas va a tener el decodificador? Bueno, voy a buscar al revés. Queda más lindo el dibujo, si no me hace un lío con esto. ¿Cuántas salidas tiene un decodificador de M entradas? 2 a la M. Acá tendré la salida 2 a la M menos 1. 2 a la M menos 2. Y así hasta tener la salida 2 a la M. La salida 1 y la salida 0.

Y entonces aquí yo pongo las ANDs y le pongo el D sub i2 a la m-1 y aquí pongo esto. Aquí pongo el D sub i2 ALM-1 y pongo esto. Aquí pongo el D sub I sub 1. Y aquí pongo el D sub I sub 0. Y acá pongo la OR, la misma OR que puse ahí.

Lo estoy haciendo en un nivel más, porque acá el decodificador, ¿cómo se construía? Se construía con estas ANDs, donde no van a tener el de su I, nada más. El de su I, su J. Y le agregué una AND para elegir cuál de las D voy a colocar en la salida y para cada combinación de entradas A. ¿Se entendió? ¿Sí? O sea, acá ven cómo se puede aplicar un circuito decodificador que podría estar prediseñado y ya simplemente lo utilizo. Es más óptimo en tema retardo de propagación, en tema cantidad de niveles, este diseño que este.

Pero tiene la ventaja de usar un bloque conocido que ya puede estar implementado. Bien. Vamos ahora un poco a tratar de entender por qué se llama memoria, en definitiva. Que eso de lectura está claro, porque yo lo único que puedo hacer es leer cosas, o sea, puedo leer la salida, no puedo hacer más nada, no puedo cambiar la salida. Una vez que esto está construido, una vez que el fabricante puso un cero o un uno en cada patita de la sans donde deja pasar el dato, digamos, donde estos d sub i sub j estén asignados a c sub 1, se acabó. Ya está. Lo fabriqué, lo metí adentro de un plástico, le puse patitas y salió a la venta.

Listo. ¿Y por qué se le dice memoria? Bueno, se le dice memoria Porque se puede ver o se puede interpretar como que esto es un arreglo de palabras de n bits. ¿Por qué? Porque un arreglo tiene un

## 00:30:19 – 00:35:25

cierto índice o una dirección que me dice o me selecciona qué elemento del arreglo yo estoy obteniendo. O sea, un vector, el famoso vector. Estamos hablando de un arreglo unidimensional, tipo vector, en el cual yo tengo 2 a la m lugares en ese vector, en ese arreglo unidimensional. Entonces, esto si yo estuviera trabajando en C, Supongamos que tuviera definido el tipo palabra, sería palabra arreglo de 2 a la m. Vamos a poner... Entonces, un arreglo, los arreglos de variables, una variable tipo arreglo unidimensional.

Cuando ustedes dan un índice, cuando ustedes dan una dirección de ese arreglo, el arreglo les devuelve el contenido. ¿Verdad? ¿De acuerdo? ¿De acuerdo? Bueno, la diferencia entre un arreglo de un lenguaje alto nivel y esto es que ese contenido siempre es el mismo. Por eso es read-only. Porque yo le presento una cierta dirección de entrada y me entrega un contenido de n bits. Entonces, esto funciona como si fuera una memoria en la cual no puedo escribir.

Cuando leo esta memoria, en definitiva los arreglos, son la abstracción de la memoria física de las computadoras. Y la diferencia de este tipo de memorias, entre comillas, es que solamente las puedo leer. Veo algunas cargas escépticas. ¿Se entiende? ¿Se entiende la analogía con los arreglos? Ustedes han trabajado con arreglos, ¿no? O sea, han programado ya. ¿Correcto? Y han recorrido el for i igual cero, i menor que tamaño menos uno, o menor que tamaño, perdón, i más más, y no sé qué, vector de i igual no sé qué.

Eso han hecho. Bueno. También el concepto, si bien todavía no definimos nada, el concepto de lo que es una memoria de una computadora lo tienen. Conceptualmente saben que eso que ustedes escriben en lenguaje alto nivel se guarda en algún lado en la computadora, se guarda en la memoria de la computadora. Y que la representación en los lenguajes alto nivel son las variables y en particular los arreglos Son un tipo de variables que está muy asociado al concepto de memoria, porque bueno, porque lo puedo recorrer en base a una dirección. O digamos, es un índice, pero está, llamémosle dirección, porque en definitiva me dice dónde está el elemento que quiero acceder.

Entonces estas ROMs, Read Only Memories, son básicamente estructuras de arreglos de hardware Tesoro de lectura. Solamente las puedo leer. Y entonces, como se parecen, como funcionan como arreglos, como lugares donde puedo almacenar en forma estructurada, en un arreglo continuo, unidimensional, información, las ROMs son un circuito que se usa mucho para almacenar información permanente. Para almacenar cosas que no cambian o que no deben cambiar en el tiempo. Y el uso principal que se hace de las ROMs es para guardar particularmente programas permanentes.

Programas que no necesiten ser modificados. ¿Se entendió hasta acá?

## 00:35:29 – 00:40:32

La otra utilidad que tienen las ROMs es una utilidad que, ¿se acuerdan? La mencionamos para el circuito Era el... Multiplexor. ¿No? ¿Se acuerdan qué dijimos del circuito multiplexor? ¿Qué podía ser? No lo dijimos, capaz. ¿Eh? Funciones lógicas. Exactamente.

Puedo implementar funciones lógicas. ¿Por qué? Porque si yo le asigno el valor que quiero a las entradas de datos, con las entradas de control, me va a aparecer en la salida el valor que yo coloque. Y si ustedes se fijan, ¿cuál sería la diferencia entre una ROM y la tabla de verdad de una función lógica cualquiera? Ninguna. Una función lógica de m variables de entrada y n variables de salida tiene esta forma. Claro, tendrá la forma con los ceros y los unos colocados en los lugares que corresponden.

Entonces, dada una cierta función de m entradas... Y n salidas, una función booleana de m variables con n salidas, perfectamente la puedo construir a través de una ROM. Y de hecho puedo construir cualquier función de m o de menos de m en realidad y menos de n. Dada una ROM de m entradas y n salidas, puedo tener... una función booleana de m variables de entrada y n salidas. Entonces las dos funciones típicas de una ROM, las dos aplicaciones típicas de una ROM son el construir fusiones booleanas de m variables de entrada y n salidas o contener información en forma permanente.

Y en particular, este sería una de las aplicaciones, la otra aplicación es contener información. Y una de las informaciones, dijimos hoy, que es habitual se almacene, se guarde, en realidad lo guarda el fabricante, no yo, lo guarda el que la construye, son los programas iniciales de las computadoras. Algo que vamos a volver sobre esto más adelante. Pero algo que no sucede cuando yo enciendo una computadora, yo le aplico energía por primera vez. Las computadoras van a empezar a ejecutar un programa.

Eso ustedes ya lo saben porque están acostumbrados a usarlas. Lo que capaz que no sabían el detalle de que en realidad hasta que logran acceder al sistema operativo que lo van a traer desde el disco de la máquina, las computadoras tienen que correr un programa. Porque la memoria, la computadora, la memoria RAM, la computadora, lo que se llama la RAM, dentro de la clase que viene, calculo que ya vamos a ver de qué se trata. Si no tiene energía, no guarda nada. O sea, guarda mientras tiene energía. Entonces el programa de arranque, el primer programa que corre la computadora,

## 00:40:32 – 00:45:33

no podría estar almacenada en esa memoria volátil, en esa memoria que se va apenas yo borro, desconecto la computadora de la energía eléctrica. Entonces ese programa se almacena en memoria no volátil. Y las primeras computadoras almacenaban en ROM. A partir de la llegada del PC, además, esos programas de arranque o ese conjunto de utilidades de arranque reciben un nombre que permanece desde entonces. Esos programas se llaman BIOS y BIOS.

POST y finalmente hay otro que se llama el BOOSTRAP. Esos tres programas están residentes en las ROMs de las primeras computadoras. El primero en ejecutarse es el POST que significa Power On Self Test. autotest encendido, que consistía en un conjunto básico de verificaciones que el propio programa hacía del funcionamiento de la máquina. Comprobaba que las piezas de hardware esenciales para que la computadora pudiera ejecutar el resto de programas funcionaran bien. Si el PowerSelfTest falla, la computadora no continúa y se queda en un mensaje del tipo no puedo hacer nada, todo corrupto, está todo mal, cambie la computadora.

Tírela y compre otra. Una vez pasado el Power On Self Test, lo que viene a continuación es el Bootstrap. El Bootstrap lo que hace ese programa es ir al disco de la máquina, ya sean los viejos y queridos discos duros o los discos modernos tipo discos SSD, a buscar el sistema operativo y trae el sistema operativo hacia la memoria. Ahora sí, no la memoria ROM, sino la memoria común. Y le pasa el control al sistema operativo para que luego el sistema operativo me presente la interfaz de usuario y me permite ejecutar programas y todo lo demás. ¿Ok? Y bueno, ¿y qué es el BIOS? El BIOS significa Basic Input Output Subroutines.

Subrutinas básicas de entrada a salida. Era un conjunto de piezas de software que manejaban los periféricos del PC original. Manejaban lo que mostramos en la pantalla, o sea, el manejador de pantallas, manejaban el teclado, La disquetera, el disco duro, el puerto de impresora y alguna otra cosa que tenían las PCs originales. Ese Vigos después fue avanzando y también incluye, bueno, ahora los puertos UCB o las cosas que tienen las computadoras modernas. Por un tema de nombre, esos tres programas se conocen habitualmente solamente con el nombre de Vigos, ¿no?

Pero que en realidad el BIOS hoy por hoy prácticamente no se usa porque el sistema operativo reemplaza todas esas rutinas por rutinas propias. Entonces, sirve solamente en un momento de arranque para el bootstrap y muy poca cosa más el BIOS. Y también para el post, para el self-test. Pero en definitiva, Ustedes obviamente han oído hablar del BIOS, de las computadoras y de que hay que actualizar el BIOS y que no sé qué, que se corrompió el BIOS y todo eso. Bueno, se refiere no solamente a esas rutinas, sino también se refiere al test de encendido y se refiere al programa de carga del sistema operativo.

¿Ok? Bien. ¿A qué viene todo este cuento? Viene porque ahora vamos a repasar brevemente las distintas tecnologías que se han ido aplicando a la fabricación de ROMs.

## 00:45:34 – 00:50:33

En particular con el objetivo de contener, almacenar los programas BIOS de las computadoras. La primera tecnología es la ROM clásica, la que acabamos de ver. La ROM clásica, yo la envío al fabricante de la ROM, le envío la tabla de verdad de alguna manera, después vamos a ver cómo. o qué formas hay. Le envío la tabla de verdad y el fabricante agarra su circuito básico, pone los unos y los ceros donde corresponda, hace la famosa máscara que les expliqué, todo eso para construirlo, fabrica la ROM, me la manda.

Imaginen ustedes que nada de eso se hace por 10 integrados por 10 ROMs. O sea, todo esto se hace por miles, decenas de miles. Cada lote de fabricación de estas cosas es decenas de miles. Entonces, imaginen ustedes los primeros PCs, los primeros PCs, en particular la línea de IBM, los primeros IBM PCs, tenían ROM, efectivamente, como parte de su diseño. Entonces los ingenieros de IBM escribían el BIOS, escribían el POS, escribían el BUSTRA y todo lo demás. Tenían todo fabuloso. Con la codificación de todo eso en 0 y 1, que después vamos a entender nosotros de qué se trata todo esto que estoy hablando más adelante.

Bueno, tenían todo ese programa, se lo mandaban al fabricante de ROMs y recibían 50.000 ROMs para los primeros 50.000 PCs a construir. Y supónganse que en ese proceso ustedes, responsables del área de desarrollo de software del BIOS del UMPC, viene uno de los desarrolladores y le dice, ¿sabés que me di cuenta que le erramos en una instrucción? ¿Qué hacen ustedes? ¿Qué hacen ustedes? Aparte de matarlo, lo menos que se podía hacer era asesinarlo directamente, era llamar a la fábrica y decirle, no, pará, ya te los produje. Están en un camión, van para ahí, te llegan mañana. ¿Qué te pasó?

No, no, el contenido está mal. Y bueno, mandame un nuevo contenido y un nuevo cheque, porque sin cheque no funciona esto. Bien. Bien. Entonces, el mundo funcionaba de esa manera hasta que un fabricante dijo, yo quiero ser el proveedor de IBM, entonces vamos a hacer algo más ingenioso, vamos a, por lo menos que esto, digamos, no sea tan así. E inventaron la que se llama la PROM, que es una programable, rom. Creo que van con dos emes en inglés.

Una rom programable. ¿Cómo hacían este truco? Este truco lo hicieron haciendo que cada una de estas patitas, las que son correspondientes a los de su i sub j, tenía simultáneamente una conexión hacia la fuente para generar el 1 y hacia la tierra para generar el 0. Y esas conexiones estaban hechas con fusibles que se podían quemar. Entonces, había unos aparatitos llamados quemadores de PROM que, a través de un software especial y a través de una patita especial que tenían estos circuitos PROM, permitía que yo le volcara un contenido que significaba básicamente quemar los fusibles que no iba a usar.

Entonces, ahora la gerencia de producción de IBM, en vez de comprar ROMs, empezó a comprar PROMs. Y entonces, por lo menos, no tenía que ir a fabricarlas de vuelta con el fabricante, compraba prompts sin contenido y las quemaba, las convertía al

## 00:50:35 – 00:55:34

contenido en la propia fábrica, en la propia planta de producción de los PCs, las computadoras. Una buena mejora. Porque ahora, ok, producíamos datos chiquitos, probábamos las ROMs y si caía el desarrollador a decir nos equivocamos, tranquilo, perdimos poca cosa. Tiramos algunas, pero no hicimos la locura de perder 50.000 chips de una. Perfecto. Pero ustedes vieron que esto del software no solamente se encuentran errores en el momento, sino que esos errores saltan con el tiempo, los usuarios siempre son gente muy molesta, son lo peor que hay básicamente porque te encuentran problemas, te encuentran errores, prueban combinaciones que nunca se había ocurrido probar eso y te hacen fallar.

Entonces los bugs, aquellas cucarachas que estaban entre los contactos de los relés de la Mark I salen en los programas BIOS y tengo que corregirlos o viene el gerente de marketing y dice tenemos una nueva funcionalidad que incorporarle porque va a salir una campaña de marketing para sacar ventaja de los demás competidores con esta funcionalidad y uno como gerente de producción lo mira y también lo quiere matar. Porque dice, ¿y cómo hago con las 100.000 computadoras que están ya vendidas a usuarios y las tienen en sus casas? ¿Qué hacemos? Tenemos que tirar todo. Bueno, entonces, ahí los fabricantes de PROMS dijeron, ah, se me ocurre una idea.

Y si hacemos las EPROMS, que es una erasable from esto que quiere decir una memoria solo de lectura programable borrable entonces yo puedo mandarle el nuevo contenido a mis distribuidores a mis servicios técnicos en todo el mundo Y que por lo menos el cliente que no sepa hacerlo lo lleve al centro de atención y ahí van a poder borrar la prompt y grabarla de nuevo con el nuevo contenido. ¿Cómo se hacía esto? ¿Cómo se hace? Porque todavía existen estas, todavía se siguen usando.

Esos fusibles que tenían las prompts se pueden regenerar mediante un proceso óptico. En realidad a través de radiaciones ultravioletas. Un proceso de radiación que regenera lo que quemó, entre comillas, ya no deja de ser un fusible en realidad. En realidad lo que se hace ahora es a través de una... De un campo eléctrico y una corriente eléctrica se altera un material, que es el que hace la conexión hacia un lado o hacia otro, y luego esa alteración puede ser recompuesta a través de exponer el circuito a luz ultravioleta durante varios minutos.

Las EPROM tienen una característica muy particular. Que es, tiene una ventanita transparente en el medio del chip, muy característica, que si uno la mira, ve adentro lo que es el silicio. Y entonces, lo que uno debe hacer es agarrar la EPROM, colocar con esa ventanita abajo una lámpara especial de luz ultravioleta, y unos 10, 15, 20 minutos como máximo se borra completamente la EPROM y está en condiciones de ser programada de nuevo. En un grabador de EPROMs, que son distintos que los grabadores de PROM o los quemadores de PROM. Son otro aparatito que también usando programas especiales y tensiones y corrientes especiales logran programar la EPROM. Bien.

## 00:55:42 – 01:00:44

Un detalle interesante es que si ustedes ven alguna EPROM usada, o sea las que están en uso, van a ver que esa ventanita está tapada y típicamente está tapada con un papel o mejor está tapada con una lámina de aluminio. ¿Por qué están tapadas? Bueno, porque en realidad Son susceptibles a la radiación ultravioleta, pero también son susceptibles a otras radiaciones que están presentes, digamos, en la naturaleza. En particular, a los rayos cósmicos. Bien, no se rían, no. Es en serio, no estoy hablando de ciencia ficción, no.

Son los rayos cósmicos. Los rayos cósmicos... Se llama genéricamente a todas las radiaciones que provienen del espacio exterior y que de alguna forma llegan a la Tierra superando las protecciones naturales que hay en la atmósfera. Y entonces, si estuviera descubierto, la acción de esas radiaciones sería más intensa que si está tapadito. También le podría pasar que se lo ponen al Sol, el integrado, El sol tiene un componente ultravioleta también importante y por lo tanto también le podría pasar que se borre. El tema es que los rayos cómicos, hay varias radiaciones que atraviesan, por más que le pongan papel de aluminio, con lo cual las EPROMs se terminan borrando.

Tienen una vida útil de unos 15 o 20 años. Y es posiblemente por esa razón que si ustedes se compran un PC de la década del 80, PC originales, no arranque. Porque se le borró la EEPROM por los rayos cómicos. No sé si ustedes calibran el dato que les pasé. A ver... Cuando dentro de unos años ustedes hacen ingenieros y viene el dueño de la empresa que los contrató para hacer un aparatito ahí para controlar la producción y demás y que no dejó de funcionar, ustedes digan, y jefe, fue unos rayos cósmicos, usted sabe, ¿no?

De que esto pasa, ¿no? Bueno, los fabricantes de... de EPROMs y de ROMs, o sea, fabricantes de circuitos, son gente muy ingeniosa y también ambiciosa. Siempre quieren estar en la cresta de la ola y analizar qué cosas le pueden servir a sus clientes. Son gente muy orientada al cliente, con mucha vocación de servicio. Y entonces dijeron, bueno, sí, la verdad está fantástico esto de que se puedan borrar para poder grabarlas de nuevo, pero tengo que esperar 15 minutos abajo de una lámpara, sacar el coso, sacarle la etiqueta, no sé qué. Estaba uno hace un tiempo, porque por supuesto todos los hobbyistas siempre queríamos grabar epos y todo lo demás, y las lámparas especiales costaban una fortuna.

hasta que te pasaba en el pique que si comprabas una lámpara de gas a mercurio, o sea que estaba en las calles, y le sacabas la protección, tenía una alta carga de lustre y teolieta, con lo cual en media hora te borraba cualquier EEPROM que pusieras. Son esos piques que yo no les decimos para nada, porque ustedes no creo que ven una EEPROM en su vida, así que felices ustedes, ¿no? No digo nada al respecto. Bueno, pero hacer ese procedimiento de 20 minutos es una tranza, es horrible. Necesitamos algo más rápido. Y dijeron, pa, si el problema acá es que usar luz ultravioleta para borrarlas es una cosa complicada porque hay que conseguir la luz ultravioleta, hay que sacar el chip, sacarlo de la computadora, llevarlo a otro lugar.

No, no sirve. Y entonces dijeron, ¿por qué no hacemos... las EEPROM, que es Electrical EEPROM. Y las Electrical EEPROM, la ventaja que tienen sobre las EEPROM tradicionales es que se borran mediante electricidad, o sea, mediante un circuito eléctrico especial, tiene una patita,

## 01:00:45 – 01:05:47

donde si yo le inyecto determinadas corrientes o tensión, no importa, logro el mismo efecto y relativamente más rápido, o sea, en algún, pero en casos segundos o en el orden de los algunos decenas o cientos de milisegundos, logré borrar la EEPROM. Entonces, estas EEPROM se usaron bastante como dispositivo para almacenar la configuración de cosas. Porque si bien tenían la virtud de ser guardables eléctricamente, No eran tampoco tan sencillas de hacerlo porque tenían sus bemoles ahí de cómo se borraba, se borraban de bloques completos y todo un tema.

Pero bueno, funcionaban. Pero en particular porque las primeras EEPROM que se construyeron eran de poca capacidad. Entonces no venían bien para los vivos, que eran cosas bastante grandes ya en aquella época. Entonces esto se usó mucho en la industria para... guardar, digamos, información. Por ejemplo, la configuración de una computadora, la configuración de una máquina que tuviera un microprocesador, de cualquier dispositivo que necesita guardar el famoso setup, es decir, la configuración inicial que tiene para poder funcionar, se usaron en las EEPROM.

Yo les conté la historia de AMD, no, no, no las conté. La AMD, la fabricante AMD. Ah, sí, las conté entonces. Bueno, EANEPRO es lo que copiaba. En ese caso, en aquel, en esa anécdota se refería a una EAPRO. Bueno, entonces. Continuando el desarrollo, alguien dijo, bueno, está bien, mejoramos. Todavía estamos medio lentos porque borrar toda una EEPROM me lleva algunos segundos, por más que es eléctrica yo no tengo que retirarla, no tengo que sacarle ninguna ventanita, no tengo que hacer nada, no tengo que poner una lámpara ultravioleta, está todo bárbaro, pero sigue siendo comparado con una memoria normal que yo puedo modificarla en tiempos mucho más chicos, más breves, Esto todavía sigue siendo algo medio lento.

Entonces ahí apareció un japonés que inventó la Flash EE Pro. Y el término Flash viene del hecho de que es bastante más rápida que una EEPROM normal. El uso del lenguaje llevó a que estas Flash EEPROM terminan siendo nombradas solamente Flash. Y se habla de las memorias Flash. Las memorias Flash Entonces son eEPROMs, son memorias de solo lectura, programables, borrables eléctricamente en forma rápida. El flash es de velocidad.

Entonces llegaron a hacerse memorias de gran capacidad y veloces comparadas con el procedimiento de borrar una eEPROM o comparadas con borrar una eEPROM. igual comparado contra memorias normales, entre comillas, las que vamos a ver en las clases siguientes, siguen siendo lentas. ¿Por qué? Porque estamos hablando que las flash, y bueno, pueden hacer un ciclo de borrado, pongámosle en algún milisegundo, ahora ya las modernas también en cerca de dos microsegundos, o sea, 10 a la menos 3, 10 a la menos... seis segundos pero eso para la tecnología moderna de memoria sigue siendo medio lento pero comparado con los tiempos que se demora en escribir o leer de un disco duro es

## 01:05:49 – 01:10:45

rapidísimo un disco duro que hace digamos hasta que aparecieron los discos de estado sólido discos ssd se construían a través de discos magnéticos que eran un plato que giraba alrededor de un eje y la información se almacenaba por la orientación de las partículas magnéticas que se lograba a través de, digamos, hacer pasar el disco que está girando por una cabeza que le inducía un campo electromagnético. Y ahí yo orientaba las partículas magnéticas como si fuera un imán y con eso grababa información. Como todo lo mecánico, habíamos comentado en su momento, lo mecánico siempre es mucho más lento que lo electrónico.

Un disco duro tiene entre que ubica... gira el disco y pasa por la cabeza lectora la zona donde está grabada la información que yo quiero y la puedo leer y todo lo demás y estamos hablando del orden de milisegundos de 7, 8, 10 milisegundos promedio en el mejor de los casos los discos más rápidos que hay y acá estamos hablando de milisegundos o microsegundos. O sea, podemos tener, no sé, 100 veces más rápido una flash que un disco duro. Por eso es que ahora muchas computadoras y en particular los laptops, las computadoras de, digamos, transportables, tienen su disco basado en discos SSD.

Y también los pendrives, los famosos pendrives de almacenamiento de información, las memorias que son tarjetitas de memoria, las que se colocan de lado afuera del PC, las que sirven para almacenar como si fuera un disco. Todas esas cosas están hechas con flash, con memoria flash, o sea, con memorias de solo lectura, programables, borrables, eléctricamente rápidas. Y hoy por hoy las computadoras traen su BIOS almacenado en Flash. Y es bastante común que cada tanto el fabricante del BIOS nos mande una alerta de que hay una nueva versión del BIOS y hay que flashear. El famoso flashear el BIOS significa escribir una nueva versión del BIOS en la memoria Flash actual. que lo almacena en la computadora.

Lo cual no está exento de riesgos. Una computadora costosa típicamente tiene dos bancos de memoria flash, o sea, está duplicada la flash. Entonces, en realidad yo escribo una actualización sobre el segundo banco y después con mutuo Y levanta, prende la computadora desde el segundo banco y si no puede, puedo volver a la versión anterior. Las computadoras más económicas tienen, que son la mayoría, tienen un solo banco. Con lo cual, si el proceso de flasheado por algún motivo no termina exitosamente, corro serios riesgos de que la computadora no levante más. Chau. Si tengo suerte y se salvó, por lo menos, el programa que hace el flasheado dentro de la flash, puedo intentar de vuelta.

Y ahí, si corro con suerte, va todo bien. Por eso le dicen, no apaguen la computadora mientras hacen un flash de una memoria para el BIOS. Porque si la apagan, es altamente probable que no la puedan poder aprender más. ¿OK? Consejo, nunca hagan un flash salvo que sea estrictamente necesario porque no es para cualquiera. ¿Preguntas? Andamos de hora. Bien. ¡Vámonos!

## 01:11:43 – 01:16:45

Bueno, vamos a ver los conceptos de capacidad y organización de las memorias ROM. Dado que, como dijimos hace un rato, puedo ver estos circuitos combinatorios, los puedo asimilar a arreglos de 2 a la m posiciones de n bits cada uno. En definitiva, la capacidad de una ROM, una EPROM, una flash o lo que sea, es la cantidad de bits que tiene grabado, que puedo leer de esa EPROM, ROM, flash o lo que sea. Y la capacidad, entonces, Son los bits.

Cuando hablo de bits hablo de kilobits. Megabits. Gigabits o lo que corresponda. O sea, estoy hablando de todos los múltiplos de bits. Ahora, decir la capacidad o especificar la capacidad de una memoria ROM no alcanza para caracterizarla completamente. Porque que tenga, pongámosle, no sé, un megabit de capacidad no me dice nada de cómo está organizada. La organización... En definitiva es, ¿cuántas palabras y qué ancho de palabra?

O sea, cantidad de palabras, para ser más explícito, y el ancho de cada una de ellas. ¿Dónde? ¿Acá? Sí. Kilobits. Es una K. Bits, kilobits, megabits, gigabits. Todos los variantes de múltiplos de bits. Entonces, la organización me define cuántas palabras tiene la memoria. O sea, cuántas posiciones. En definitiva, me dice cuántas entradas tiene.

Y me define el ancho de... Entonces, por ejemplo, voy a decir que tengo una ROM de 1K por 8. ¿Qué significa una ROM de 1K por 8? Que tiene un kilo palabras de 8 bits cada una. Por lo tanto, ¿su capacidad cuánto es? 8 kbits, exactamente, 8 kilobits. Decir que tiene un K por 8 como organización, ¿cuántas palabras tiene? ¿Cuántas? Un K, sí, ¿cuántos es un K?

No. No. Claro, acá estamos en el problema de que estamos en informática y el 1K en informática, salvo en los discos, es lo más próximo a potencia de 2. Entonces, 1K es 1024, 1M es 1024 por 1024. Un giga es 1024 por 1024 por 1024. Ok. Estamos hablando de kilobytes o de kilobits, perdón. O sea, kilos, megas, gigas en términos informáticos donde se usa la potencia de 2 más próxima a la correcta, a la que corresponde el sistema métrico decimal.

Eso vale para todo menos para los discos duros, no se dejen engañar, porque los

## 01:16:46 – 01:21:48

del departamento de marketing de los discos duros en la época de la historia de la computación decidieron usar, digamos, el decimal puro. ¿Por qué razón, piensan ustedes? Porque aparenta que tiene más capacidad que otro. Exacto. Y entonces, ¿no? Es mejor decir que tengo un disco de 1024 gigas a que tengo un disco de 1000 gigas, pongámosle, ¿no? Entonces, eso es la pequeña trampita que hicieron. O incluso te lo especifican en megabytes o en kilobytes, que es un número así enorme de que te cuesta mucho hasta decodificar de cuántos teras o gigas estamos hablando, ¿no?

Bien, entonces esto quiere decir que esta ROM que dije que es de un K por 8 corresponde a 1024 posiciones, 1024 direcciones, elementos de 8 bits cada uno de ellos. ¿De acuerdo? ¿Sí? Bien, ahora lo que vamos a ver a continuación es el tema de arreglos reales. de memoria. ¿Qué son los arreglos de memoria? Bueno, es una técnica que me va a permitir construir ROMs del tamaño o la organización que yo necesite en función de ROMs que estén disponibles.

Por ejemplo, Supónganse que yo quiero construir determinada función lógica. Y para eso necesito cierta cantidad de entradas y cierta cantidad de salidas. Y voy al supermercado electrónica y no hay ninguna EPROM que tenga esa cantidad de entradas y esa cantidad de salidas. Hay muchos tipos de EPROMs, pero justo la que preciso no está. Entonces lo que vamos a aprender con esto es cómo puedo yo, a partir de ROMs que sí consiga, construir ROMs que no dispongo. Y vamos a ver distintos casos. El caso primero que vamos a ver es quiero de mayor tamaño de palabra.

O sea, yo quiero, por ejemplo, quiero construir una memoria de 1024 posiciones de 16 bits cada posición y no hay, no encuentro en el mercado un fabricante que tenga memorias de 1024 por 16, o sea, un K por 16. Las que tengo son de un K por 8. Entonces quiero un K por 16 y tengo un K por 8. Ese es el problema que tengo que resolver. Entonces una primera aproximación al problema es tratar de ver cuántas memorias voy a precisar. Y me puedo fijar en la capacidad, ¿no?

La capacidad que necesito y la capacidad que dispongo. ¿Qué capacidad preciso? ¿Cuántos bits necesito para esa función que quiero construir? 16 kilobits, ¿no? Y las memorias que tengo, que puedo comprar, ¿cuántos tienen? 8 kilobits. Entonces, en principio, con una primera aproximación por lo menos, ¿Cuántas memorias tengo que comprar en el supermercado de electrónica? Dos. Ok. Y ahora vamos a ver si con esas dos le encuentro la vuelta a cómo conectarlas para que funcionen como la memoria que yo quiero.

¿No? Entonces, yo tengo una ROM Vamos a poner acá adentro un k por 8 y acá tengo

## 01:21:50 – 01:26:49

otra de un k por 8. ¿Cuántas entradas tiene una memoria ROM de un k por 8? ¿Entradas? 10. ¿Por qué 10? Porque 1024, que es un CAES, 2 a la 10. Por lo cual tengo que tener 10 entradas. que son de A9, A8, AC. Creo que no lo mencioné, pero la letra A se usa para identificar las entradas de las ROMs porque viene del address en inglés, que es dirección. Entonces, es una convención habitual nombrar las entradas de las ROMs como A.

Por address, dirección. OK. ¿Cuántas arillas tenemos en un K por 8? 8. la ROM que quiero construir ¿cuántas entradas tiene? también tiene 10 con lo cual yo puedo decir que si yo punteo así y lo que está dentro del punteado es la ROM que quiero construir estas son las entradas de la ROM que quiero construir tengo 10 Bueno, ahí ya les di la pista de cómo empezar a conectar.

Porque de hecho, ¿qué hice? Exacto. Primero. Veamos capaz que para que quede más claro lo que acaba de decir el compañero, que efectivamente dio la solución correcta. Podemos pensar, ¿cuántas salidas tiene la ROM que quiero construir? 16. O sea que... Va de D15, D14, D9, D8, D7, D6 hasta D0. Puse vallas en el medio para que quede claro algo que voy a hacer en un ratito.

Entonces... La forma de lograr tener una ROM de 16 bits de palabra teniendo ROMs de 8 bits de palabra que tienen la misma cantidad de palabras que la que quiero construir es haciendo que una de las ROMs aporte la parte baja de la palabra que quiero construir y la otra ROM aporte la parte alta de la palabra. Con lo cual, Las entradas de dirección de ambas ROMs, como bien dijo el compañero, tienen que coincidir y coincidir con la entrada de la ROM construida. Por eso que yo me adelanté y conecté las entradas de la ROM a construir directamente a las entradas de una de las ROMs y ahora lo que voy a hacer es conectarlas con la otra.

Entonces, cada vez que yo ponga una dirección en las entradas A de la ROM construida, voy a presentar la misma dirección a las dos ROMs que están adentro, digamos, de ese circuito. ¿Y cómo conecto las salidas? ¿Sí? ¿La ROM está abierta? ¿La ROM está abierta? ¿La ROM está abierta?

## 01:26:51 – 01:31:51

Exacto. Como dice el compañero, conecto. La de arriba va a tender la parte alta, con lo cual la D7 de la ROM de arriba va a la D15 de la ROM compuesta, la ROM construida, la D6 a la D14 y así hasta la D0 que va a la D8. Esto lo hago así. y la D7 de la ROM de abajo va a la D7 de la salida, la D6 a la D6 y la D0 a la D0. Entonces, de esta manera, a través de dos ROMs más chicas en tamaño de palabra, construí una ROM más grande en el tamaño de la palabra.

Pero que tiene la misma cantidad de direcciones, las ROM disponibles tenían la misma cantidad de direcciones que las ROM grandes, que la ROM me la construí, perdón. ¿Se entendió como lo hicimos? ¿Sí? OK. Bueno, vamos a ver otro caso. Vamos a ver el caso opuesto a este. ¿Qué es? más palabras de igual tamaño o sea acá vamos a analizar un mayor tamaño de palabra capaz que faltó aclarar igual cantidad para que quede más claro que el problema implicaba de una forma eso si bien estaba implícito lo que explicamos pongámoslo explícitamente ahora es el caso inverso quiero construir una ROM de 2K por 8 quiero 2K por 8 Tengo la misma de hoy, un K por 1, un K por 8.

Entonces, el tamaño de la palabra de la ROM disponible coincide con el tamaño de la palabra de la ROM que quiero construir. Pero la cantidad de direcciones es menor. Tengo ROMs de 1024 palabras y quiero una ROM de cuántas. De 2048 palabras. ¿Ok? Entonces... ¿Cómo harían? Por ahora vamos dibujando lo mismo. Vamos a dibujar... ...un cápsula.

un K por 8 un K por 8 esto tiene de A9 voy a ponerlo acá para que me quede lugar para las rayitas hasta A0 tiene de A9 hasta A0 esto tiene de D7 a D0, de D7 a D0. Y siguiendo la misma idea vamos a ver la ROM que quiero construir cuántas entradas tiene.

Tiene 11. O sea, tiene A10, A9 y así hasta A0. ¿Cuántas salidas tiene? Tiene 8, ¿no? De 7, de 6,

## 01:31:52 – 01:36:54

de 0. Bueno, en realidad... Me salté un paso, ¿no? Podríamos verificar, pero el paso era medio evidente, que es la cantidad de EPROM, la cantidad de ROMs, perdón, que preciso. La que quiero construir, ¿qué capacidad tiene? 16 kilobits. Y las que tengo tienen 8 kilobits, por lo tanto, en principio necesito 2. Ahí puse las 2 y ahora... Tenemos que conectar las entradas apropiadamente y las salidas apropiadamente para que esto funcione. ¿Qué se les ocurre?

Sí. Sí. Bien. Bien. Lo que dice el compañero es, podemos usar o elegir usar una de las dos ROMs cuando la entrada A10 vale 1 y la otra ROM cuando vale 0. Y de alguna manera, a través de algún circuito, hacer que la salida correspondiente provenga de la ROM que ha sido seleccionada. Eso que dice el compañero es correcto y equivale a decir que la mitad de las direcciones la va a suministrar una de las ROMs y la otra mitad la va a suministrar la otra ROM.

¿Se acuerdan que en el ejemplo anterior la mitad de la palabra de cada palabra la suministraba una ROM y la mitad de cada palabra suministraba la otra? Una suministraba la parte baja de los 16 bits y otra la parte alta de los 16 bits. Acá cambiamos y acá lo que sucede es la parte baja de las direcciones, en particular las primeras 1024 direcciones de las 2048 que necesito, van a provenir de una de las ROMs, por ejemplo la de abajo. Y las otras 1024 direcciones, los otros 1024 contenidos, van a provenir de la ROM, la otra, la de arriba. ¿Se entiende? Eso es lo que propuso el compañero y es correcto. ¿Y cómo hacemos eso entonces?

¿Cómo conectamos las entradas? Empecemos a pensar las entradas primero. Sí. Perfecto. Para empezar, la parte baja de la dirección no entra en el juego que el compañero que está allá hoy dijo. Por lo tanto, como bien dice el compañero que está aquí, la parte baja de direcciones van derechas a cada una de las ROMs porque coinciden. O sea, yo voy a usar el A10 para elegir cuál de las ROMs, pero en cada ROM tengo 1024 posiciones. Sí. ¿En la entrada?

Sí. Lo que pasa es que si pongo un AND, siempre va a la 9. O sea, vos decís, ¿pongo un AND dónde? En la 9 pongo un AND. ¿Acá? ¿Acá? ¿En todos estos? Acá. Pero eso lo que hace es que la que, por ejemplo, la que no esté negado va a tener la dirección. ¿Está bien? Y la que esté negado, ¿qué va a tener estas entradas?

Cero. Cero es una dirección. Cuando dice... Sí, sí, sí. A ver, acá. Vamos a hacer este ejemplo. Acá pongo el A10.

## 01:36:54 – 01:41:55

Estoy haciendo esto, digamos, de... Acá pongo el A9 aquel, ¿no? O sea, y acá pongo el A0. Y vamos a decir, cuando el A10 vale 1, estas andan todas 0. ¿Por qué se bloquea? No, no. El AND es una función lógica. No. El AND siempre tiene una salida.

Es lógica combinatoria. O sea, si este es cero, esta entrada va a ser cero porque este es uno, ¿la salida cuánto vale? No. Cero. Cero AND cualquier cosa es cero. O sea, vos estás haciendo este ejemplo. A ver. Yo tengo esto, así. Le pongo un 1 y acá tengo A. ¿Cuánto vale la salida? 0.

¿Y por qué acá va a ser distinto? Exacto. Pero pará. Cuando vale 1, vos me decís que vale 0. Y en este, ¿no? Sí, pero cuando vale... Vos, en este caso, cuando va... Bien, yo te entiendo. Vos tenés este otro acaso. Acá, ¿no? A 10. Acá pongo a 10. Acá pongo a.

Acá, cuando este vale 1, sale a. Y acá sale 0. Entonces, yo voy a decir, si yo tengo esto y acá tengo el directo, ¿no? Entonces, acá queda la dirección correcta. Y acá queda cero. No, pero perdón. Pero cero. ¿Es una dirección o no? Sí. Entonces tenés, esta está direccionada, esta está direccionada. Esta está en una dirección cualquiera, no sé cuál, y acá está en cero. O sea, el AND no bloquea.

El AND bloquea en términos lógicos, pero genera una salida siempre. Con lo cual le estás presentando una dirección acá siempre. No sirve para bloquear esta, no sirve para eliminarla. Vos querías que esta desapareciera mientras estuviera la 10 en 1, ¿no? No lo lográs así, porque esto es una función lógica, combinatoria. Pero eso es otra cosa. No me metan transistores raros y cosas raras, que ya después vamos a ver algo raro y se van a asustar suficiente con el final de la clase. Así que no me vengan con más cosas raras.

Bien, entonces, retomando lo que decía el compañero, efectivamente yo voy a poner el A9 de entrada, lo voy a llevar a todas... las ROMs, también el A0. O sea, las entradas de dirección de la ROM de arriba y la ROM de abajo van a estar en paralelo con la parte baja de la dirección de entrada. El A10 tengo que usarlo para elegir cuál, pero no lo puse a la entrada. Pues no tengo forma a la entrada de elegir una. Por lo menos en este concepto de circuito, así como está. No puedo elegir. Tengo que elegir, ¿dónde?

A la salida. Entonces, a la salida yo voy a tener que decir que este D7... Cuando A10 valga 1, va a tener que, porque dije que el de arriba suministraba la parte de arriba, el de abajo la parte de abajo, va a tener que elegir este D7 y cuando A10 valga 0 va a tener que elegir este D7. ¿Y qué circuito hace esa elección entre dos cosas y me da una única salida? El multiplexor. Entonces acá lo que pongo... Es un MUX donde le entro el D7 y el D7.

Y le entro el D0 y el D0. ¿Y cuál es la señal de control? Y el A10... Funciona, acá está la entrada, la entrada de control A.

## 01:41:56 – 01:47:02

Esto sería D1, D0 y esto es D0 y esto es D7. Esta es la entrada A de control. Esto es D1 y D0. Entonces, cuando la señal de control del multiplexor diga que va a elegir el de arriba, Va a salir hacia la salida de la ROM compuesta, va a salir el contenido de la ROM que está arriba. Y cuando A10 valga cero, la entrada de control del multiplexor va a elegir la entrada de abajo, la D sub cero. Y entonces va a salir el contenido de la ROM de abajo. Esta es la forma de elegir.

Tengo que elegir a la salida, no puedo elegir a la entrada. Bien, ¿se entendió? Si nosotros recordamos cómo era el circuito multiplexor, vamos a ver que eso en definitiva, por ejemplo, para el bit 7 hace esto. O sea, el A10 en aquel circuito entra negado en el de abajo, directo en el de arriba. O sea, aquel MUX que dibujé allá arriba de todo, el circuito interno del MUX es este, ¿no? Son dos AND y una OR. ¿Ok?

Y con esto estoy eligiendo cuál de las D7, si la ROM de arriba... Sería la ROM1, sería la ROM2. Tengo la elección hecha a través de este multiplexor. Esto lo puse así en forma explícita porque vamos a introducir una entrada que no habíamos dibujado hasta ahora que tienen las ROMs. La entrada a la que me refiero se llama chip select o CS. El chip select o selección de pastillas, selección de chip, selección de integrado, como quieran llamarlo, es una entrada adicional que tienen las ROMs que le Facilita la vida a quien tiene que armar arreglos de ROM.

Porque nos va a permitir ahorrarnos estas ANDs porque van a venir adentro de la ROM. Entonces, el chip select lo que hace es... Volvamos a la ROM genérica de N-1 a D0. De AM-1 a 0. Es una entrada adicional. Que cuando vale 1, la ROM se comporta como lo que ya vimos. Uno coloca una dirección y a la salida entrega el contenido de esa dirección. Y si el chip select está en 0, la salida vale 0. Todas.

Entonces, el cs en 1 es normal. Y en 0 es salidas igual 0. Todas. Entonces, yo puedo hacer aquel circuito, aquel arreglo que hice usando los

## 01:47:02 – 01:52:07

multiplexores o usando la SANS y la SORT en forma más sencilla. Preciso. Preciso, las dos ROM de vuelta. Que ahora van a tener el chip select. Vamos de vuelta a tener el A10, el A9 y el A0. Esto va a ir de vuelta directo para ahí. Del A9 al A0. Del A9 al A0. Y la diferencia va a ser que ahora... Voy a colocar el A10 directo al chip select de la de arriba y negado al chip select de abajo.

Y aquí lo que voy a hacer es colocar ORS. Y aquí tendré la salida de 7 a la salida de 0, la salida de 7 a la salida de 0. Entonces con el chip select me ahorro todas las compuertas AND de los multiplexores esos que estaban construidos de esta manera. ¿Se entendió el uso del chip select? En las ROMs, EEPROMs y todas las demás cosas modernas, el chip select cumple otra función, una función eléctrica también, que nosotros en el curso no vamos a considerar. Nosotros vamos a usar el viejo chip select que solamente cumple la función lógica. pone a cero toda la salida cuando el chip se lee cero. En las EEPROM o las ROM modernas, cuando el chip se lee está en cero, además se apaga, baja el consumo del circuito.

Pero eso complica, así que no olvídense. Si lo leen por ahí, que seguramente si buscan en internet van a encontrar esa explicación, nosotros no vemos eso en el curso. O sea, nosotros consideramos el chip se lee desde el punto de vista lógico. Bueno, los fabricantes de ROM les dije que eran gente muy ingeniosa y siempre volcada al cliente, ¿no? Siempre pensando cómo le puedo simplificar la vida al cliente. Inventaron el chiselet para simplificarnos el uso de ANTS, de los multiplexores, para hacer estos casos, ¿no? Pero todavía tengo que seguir usando ORS, ¿no? Entonces, después de mucho pensar, los fabricantes llegaron a una solución.

Vamos a eliminar las ORS. Y alguien dijo, bueno, agarramos la salida D7 de arriba y la unimos con la salida D7 de abajo. Agarramos y ponemos un cable y listo. ¿Para qué más? ¿Para qué tanto lío con una OR? ¿Qué opinión les merece esa idea que tuvieron al principio? Llega a uno ser uno y el otro cero, le pasa la corriente y... Exacto.

## 01:52:09 – 01:57:09

Es decir, si yo uno dos salidas, la D7, bueno, la uno y la saco como D7... Mientras las dos ROMs tengan en ese lugar, en esa dirección, en ese bit, el mismo valor, está todo bien. ¿No? Si las dos son uno, bárbaro. Si las dos son cero, pasa nada. Pero si una es uno y la otra es cero o al revés, voy a estar haciendo o intentando hacer una identidad entre cero y uno. Le voy a estar forzando a que el cero sea igual que uno. Y eso desde el punto de vista lógico está mal. Desde el punto de vista eléctrico pasa lo que dijo el compañero.

Explota. Sale un mito. Muy divertido. ¿Y por qué pasa eso? ¿Se acuerdan ustedes cómo se construía una compuerta? Piensen en el caso más sencillo, en el NOT. Simplemente queda un transistor apuntando para arriba y un transistor para abajo negados. Cuando uno estaba en conducción, el otro estaba cortado. Entonces, cuando está en conducción el de arriba, es como que hay un cable con la fuente. Si yo uno, uno que está en esa condición, que está conduciendo el de arriba, lo uno a otro que está conduciendo el de abajo porque tiene un cero, ¿qué sucede?

Es como que pusiera un cable entre los dos extremos de la fuente. ¿Alguien alguna vez hizo la prueba de poner un cable entre los extremos de la batería del auto? No se los aconsejo. Esto no lo hagan en sus casas, como dicen en la televisión. Ahí comprenderían que explota todo. Lo que sucede es, pensando en términos eléctricos, ¿se acuerdan que existe la llamada ley de Ohm? ¿Se acuerdan que el voltaje era igual a la resistencia, el valor de resistencia por la corriente? Con lo cual, si yo despejo la corriente, la corriente es el voltaje dividido a resistencia.

¿Qué pasa si el transistor S tiene resistencia casi nula y el transistor de acá abajo tiene resistencia casi nula? La resistencia... que ve la corriente que circula es casi cero. ¿Cuánto da algo dividido casi cero? Da casi infinito, o sea, muy grande. ¿Qué pasa con una corriente muy grande? Por más que la corriente, por más que haya poca resistencia, va a generar un calor enorme. va a generar una energía tan grande que se va primero a romper las fuentes, obviamente va a reventar el integrado, la fuente, todo. No nos va a quedar nada, básicamente.

Bien, entonces no fue una muy buena idea. Pero esta gente es muy terca. Y dijeron, yo quiero hacer eso, porque no es más fácil. Poner un cablecito y lo ato así. Y alguien dijo, bueno, dejá de pensar un poquito. y al rato cayó, tengo tu solución. Agreguemos una entrada adicional a la ROM. Y a esa entrada la vamos a llamar Output Enable. Esto casi se quedó sin tinta. El Output Enable Es una nueva entrada.

que se adiciona al chip select y esta OE tiene la siguiente función. Si OE es 1, salidas normales. ¿Qué quiere decir normales? Están en estado lógico. En 0 o en 1. Si OE está en cero, salidas en tercer estado.

## 01:57:15 – 02:02:15

Esto también recibe el nombre de tri-state. O lógica de tres estados. Y bueno, acá ya, antes que empiecen a chiflar... No, está bien. Vimos la álgebra de Boole, ceros, unos, dos estados, oh, no, cerrado, apagado, conduciendo, cosa, todo eso, sigue siendo válido. El output de NLB es un truco electrónico. No es que realmente van a redefinir la álgebra de Boole y definir tres estados posibles de las variables, nada por el estilo. Y el truco electrónico... Tiene que ver con lo que nosotros acabamos de mencionar de cómo se construye la salida de las compuertas.

Lo que le agregan es a esos transistores le agregan una entrada a cada uno, el de arriba y el de abajo. Le agregan una lógica en realidad, más que una entrada, una lógica que hace que cuando el output enable está en cero, los dos estén cortados. Si yo corto a los dos transistores que hacen la salida de un circuito, una comporta, es como que el circuito no estuviera a los efectos del resto del circuito, porque no conduce ninguno de los dos. O sea, el punto de unión, ¿se acuerdan que es la salida? No está definido. si va a la fuente a valer 1 o si va a la tierra a valer 0.

O sea, ese circuito no lo define porque los dos transistores están cortados. No conducen ninguna corriente. Por lo tanto, está indefinido el valor de esa salida. Y si yo entonces la uno a otra con un cable nomás, y tengo la precaución de que todas las salidas que uní estén cortadas menos una, va a ser esa una la que va a fijar el estado lógico de todas. Evito el cortocircuito, evito el cable entre los extremos de la batería, evito que todo explote. Pero tengo que tener cuidado, porque tengo que asegurarme que todas las salidas que yo uní, todas menos una, estén deshabilitadas. El nombre lo indica, output enable, habilitación de salida.

Es una entrada que permite deshabilitar desde el punto de vista eléctrico las salidas y como consecuencia logro que pueda construir los llamados OR cableados. Esto permite hacer entonces el OR cableado, que es una forma de decir en vez de usar la comporta OR, uno directamente las salidas. ¿Ok? Entonces, este circuito que teníamos por ahí, usando el Opus Enable, se simplifica y queda de la siguiente manera. Pongo las dos, un K por 8, un K por 8, este mismo ejemplo.

y ahora voy a hacer así efectivamente voy a unir las salidas pero ahora voy a tener la precaución de hacer algo con el output enable. Y lo que voy a hacer es Voy a hacer un AND en el output enable donde voy a poner

## 02:02:17 – 02:07:19

por un lado el A10 negado en uno y directo en otro. Y aquí va a tener el Opul Enable de la ROM general. Y después voy a ponerle también el... Chip Select general, que el Chip Select lo voy a conectar directo a las dos ROMs. O sea, acá es el Chip Select. Perdón, es el Open Enable. Es el OE. Aquí es el OE. Acá es el Chip Select. Acá es el Chip Select.

Acá es A0. Acá es A9. Acá es A9. A0, Chip Select y Open Enable. Entonces, como ahora yo puse que la AND está, cuando el A10 y supongamos que el OE está en 1, el A10 está en 1, el OPENABLE habilita estas salidas. Y como acá entra negado, este OPENABLE va a estar en 0. Cuando este OPENABLE esté en 0, estas salidas es como que no estuvieran. No es que valen 0, no están, se van. Cuando el A10 pasa a ser cero, este se activa, este output enable se activa, esta ROM tiene salida lógica, pero esta, como A10 está en cero, tiene un cero en su output enable, con lo cual estas salidas de acá, estas de acá, desaparecen.

Y quedan las de abajo. Sí. A ver. El CS en realidad... Si vos vas a seleccionar la ROM completa, si la pones en cero, tiene que salir todo cero. Entonces, en realidad podrías hacer un NAND también, pero como que no tiene sentido. O sea, sí tenía sentido cuando no había Open Enable, tenías que usar ORS a la salida. Pero acá, como en realidad el que te va a elegir la ROM es el Open Enable, el hechizo de ley lo podés poner en directo.

Bueno, porque son dos funciones distintas. El chip select cumple la función lógica de poner todo en cero a salidas, porque vos a su vez vas a poder querer usar esto, por ejemplo, en un circuito como aquel. Porque tenés una ROM que no tiene output enable, ponele, ¿no? Esta sí lo tiene. Construiste esta y después tenés que sumarla a una que no tiene output enable, con lo cual pese a chip select. ¿Se entiende? Una cosa importante. Nosotros cuando les pedimos a ustedes que nos construyan ROMs, siempre pedimos que construyan ROMs completas.

¿Qué quiere decir? Que las ROMs que les pedimos construir tienen que tener Open Enable y Chips Electro. Y salvo que digamos expresamente lo contrario, las ROMs que ustedes van a disponer para hacer estos ejercicios, estas topologías, tienen Open Level y tienen Chips Select. Pero es necesario que ustedes construyan ROMs completas. Y más aún cuando van a usar estas ROMs para hacer otras. ¿Por qué? A ver, nosotros vimos dos ejemplos. Construir de mayor palabra y construir de más palabras.

La mayor parte de los casos se resumen a eso. Porque genéricamente voy a querer más palabras de mayor tamaño. Genéricamente. Con lo cual voy a construir bloques y voy a armar, aplicar la técnica, la primera de ellas y la segunda después o al revés, hasta llegar a la ROM que quiero. Bueno, si en alguna de esas técnicas uso Open Enable con un bloque que construí, si ese bloque no tiene Open Enable propio, estamos en un problema serio. Porque revienta todo, ¿no? Entonces recuerden como regla nosotros siempre les pedimos a ustedes que

## 02:07:19 – 02:12:19

construyan ROMs completas. Y bien, y para terminar veamos un caso que se escapa de esa regla. Acá vamos a decir que la mayoría de los casos o cualquier caso que se me pueda plantear va a terminar siendo algo de más palabras y más ancho de palabra que las que dispongo, excepto en un caso, que vamos a ver cómo se resuelve a continuación. El caso que me refiero es el de más palabras de menor tamaño.

Entonces, tengo, por ejemplo, Que el problema es, quiero 2K por 8 y tengo 1K por 16. Quiero una ROM de 16 kilobits y tengo una ROM de 16 kilobits. Viene bárbaro. El problema es que la organización no es la que quiero. Entonces, ¿cómo hago esto? Bien. Dibujemos lo de siempre. Arranquemos con la ROM de 1K por 16. Bien.

¿Cuántas entradas tiene la ROM De un K por 16. 10. De A9 a A10. Voy a hacerle que tenga chip select y que tenga output en negro. ¿Cuántas salidas tiene? 16, de 15, de 14, de 8, de 7, de 6, de 0.

La ROM que quiero construir. ¿Cuántas entradas tiene? 11. Tiene A10, A9, A0. ¿Y cuántas arigas tiene? Tiene 8. Bueno, ¿cómo hago esto? Perfecto. Lo que dice el compañero es, razonemos de la siguiente manera.

Ahora, cada palabra de la ROM de un K por 16 va a aportar dos palabras de la ROM de 2K por 8. Y entonces, la parte baja de la palabra va a aportar una dirección, la parte alta va a aportar otra dirección. ¿Y quién va a elegir eso? A 10, por ejemplo. Lo que me queda más cómodo, se podría hacer distinto, ahora vamos a ver las implicancias, pero ya que venimos haciéndolo así, lo hacemos así y elegimos con A10. Y ahora, ¿qué tenemos que elegir?

## 02:12:23 – 02:17:24

Tenemos que elegir entre, claro, ¿qué 8 bits tengo que presentar a la salida en cada caso? Con lo cual, de vuelta estamos en un problema parecido al que ya tuvimos. ¿Y qué tenemos que usar? Multiplexores. Perfecto. ¿Puedo usar orcableado acá? No, no puedo usar orcableado. ¿Por qué? Porque corresponden a palabras distintas. Entonces, digamos, tengo que elegir con el A10 obligativamente y no puedo elegir, no puedo enheber, porque no puedo enheber y me habilita o me deshabilita a todas.

Entonces no hay orcableado posible. Entonces tengo que poner de vuelta el MUX. Y acá va a venir el D15 y el D7. Y acá va a venir... El D8 y el D0. Y la línea de control de este MUX, en definitiva, de vuelta va a ser el A10. Todavía no dibujo esta línea. ¿Por qué? Porque así como está, si yo pusiera la salida de los multiplexores directo a la salida de la ROM compuesta, ¿qué problema tendría?

mi ROM compuesta no tendría output enable porque esta ROM también tiene chip select y también tiene output enable el chip select es fácil lo pongo acá y listo el output enable lo puedo poner acá también pero Este operable no hace nada sobre estas salidas. Hace sobre estas. Yo puedo dejar desconectadas todas estas. Pero este MUX tiene salida lógica. Las compuertas no propagan el tree state. El tree state es una condición de la salida. Es como si yo pongo opulenevel en cero en ese circuito, así como está dibujado, lo que sucede es que los MOOCs van a ver que no tienen nada conectado a su entrada, con lo cual la salida está indeterminada.

Es lógica, pero ni siquiera puedo saber si es cero o uno, porque va a depender de otras cosas. Por ejemplo, del ruido que haya en el ambiente. ¿Cómo hago para tener point enable? Bueno, hay unos circuititos que me ayudan a eso, que son los llamados buffer tree state. Que se dibujan así. y estos van al Opus de Nego. Vamos a dibujar más grande para que quede más claro. Ese circuito que es un símbolo, es un triángulo. Por lo tanto la función es AA pero tienen entrada de Opus de Nego.

O sea, esto es un OE. Con lo cual, implementan la función identidad, son como si fuera un cable, que tengo la posibilidad de cortar. Si yo le pongo un 0 en la entrada de Open Enable, es como que cortar el cable. Si pongo un 1, cumple la función identidad. La salida es igual que la entrada. Entonces, ahora sí, Tengo Opus Enable en la salida. Ese buffer tree state me sirve para agregarle lógica de tres estados o de tree state o de tercer estado o salida flotante, tiene muchos nombres esto, a una comporta que no la tenga.

## 02:17:26 – 02:17:55

La mayoría de las comportas no tiene tree state. La mayoría de los integrados no tiene. Tienen sí las ROMs y vamos a ver después también tienen las memorias, las otras, las comunes. Pero le puedo agregar un MOOC, le puedo agregar un OR, le puedo agregar un ANC, cualquier cosa le agrego ese buffer tree state, buffer de tercer estado para lograr el mismo efecto. ¿Preguntas? Nos vemos el viernes.
