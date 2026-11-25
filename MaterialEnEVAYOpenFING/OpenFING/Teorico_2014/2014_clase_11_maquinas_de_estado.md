---
id: "T05_2014_clase_11_maquinas_de_estado"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T05"
tema: "Máquinas de estado y diseño secuencial"
tipo: "teorico_2014"
anio: 2014
numero: 11
titulo: "Clase 2014 #11: Máquinas de estado"
duracion: "02:51:45"
fragmentos: 34
subtitulos: 2584
palabras: 20296
fuente_vtt: "OpenFING/Teorico_2014/vtt_originales/2014_clase_11_maquinas_de_estado.vtt"
archivo_jsonl: "OpenFING/Teorico_2014/2014_clase_11_maquinas_de_estado_fragmentos.jsonl"
---

# Clase 2014 #11: Máquinas de estado (2014)

- **Tema:** T05 — Máquinas de estado y diseño secuencial
- **Tipo:** Clase teórica (2014) | **Año:** 2014 | **Duración:** `02:51:45` | **Fragmentos:** 34 | **Palabras:** 20296
- **VTT original:** `OpenFING/Teorico_2014/vtt_originales/2014_clase_11_maquinas_de_estado.vtt` | **JSONL RAG:** `OpenFING/Teorico_2014/2014_clase_11_maquinas_de_estado_fragmentos.jsonl`

> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:18 – 00:05:23` | 735 | Bueno, hoy vamos a continuar viendo memorias. Sergio me comentó que había a... |
| `p002` | `00:05:23 – 00:10:27` | 603 | Bueno, de los tipos de memorias. No sé si lo vieron, entonces cuando tenemo... |
| `p003` | `00:10:27 – 00:15:28` | 630 | más común para las memorias es que tengan un camino único de datos tanto pa... |
| `p004` | `00:15:28 – 00:20:32` | 685 | Acá hay una pelotita, que es la que entiendo que está faltando en las notas... |
| `p005` | `00:20:32 – 00:25:33` | 726 | capacidad parásita del transistor, bueno, puede querer decir que tengo un b... |
| `p006` | `00:25:33 – 00:30:33` | 655 | escritura, tanto de lectura como de escritura. Y el acceso, si la canilla s... |
| `p007` | `00:30:34 – 00:35:36` | 721 | en algún momento, cada cierto tiempo, leer toda la memoria para poder, cuan... |
| `p008` | `00:35:37 – 00:40:38` | 789 | Tienen un reloj asociado que les marca cuándo leo o escribo. La memoria es ... |
| `p009` | `00:40:38 – 00:45:37` | 759 | otro de salida, para poder estar leyendo y escribiendo la memoria de video ... |
| `p010` | `00:45:39 – 00:50:39` | 551 | Todo, prendo de vuelta esto. Vamos a prender la luz y vamos a arrancar con ... |
| `p011` | `00:50:40 – 00:55:42` | 518 | Y a partir de ese punto la salida también es la misma, pasa a ser la misma.... |
| `p012` | `00:55:42 – 01:00:41` | 517 | y van llegando una secuencia de símbolos de entrada, voy a irme moviendo a ... |
| `p013` | `01:00:42 – 01:05:44` | 713 | como si la función de transferencia en este caso para cualquier símbolo de ... |
| `p014` | `01:05:44 – 01:10:47` | 591 | que era indicar si había repetido en la entrada el mismo símbolo o no. Ahor... |
| `p015` | `01:10:49 – 01:15:48` | 602 | Secuencial en el sentido de que tiene memoria, de que sigue lo que dijimos ... |
| `p016` | `01:15:50 – 01:20:52` | 641 | Y H, que es la función de transición. También, a partir de el estado actual... |
| `p017` | `01:20:52 – 01:25:53` | 533 | transición y de transferencia. O sea, el sigma y el lambda. Sigma chico y e... |
| `p018` | `01:25:53 – 01:30:54` | 561 | ¿Y qué puse yo en el 3? Ay, perdón. Este. Este es el 6. Tabla de transición... |
| `p019` | `01:30:54 – 01:35:56` | 676 | O sea, al final de todo, para terminar todo, tengo que dibujar el circuito.... |
| `p020` | `01:35:56 – 01:40:58` | 631 | Ahora tengo que armar las tablitas. Tengo que decir... Tengo que ver cuánto... |
| `p021` | `01:41:01 – 01:46:03` | 580 | ¿Cuándo estoy? Cuando estoy en E0... El siguiente estado era E1, que es 0, ... |
| `p022` | `01:46:04 – 01:51:01` | 609 | El estado actual. Quiero calcular a partir del estado actual cuál va a ser ... |
| `p023` | `01:51:06 – 01:56:05` | 678 | Y esto mantiene toda la función de transición. Porque tiene la memoria que ... |
| `p024` | `01:56:27 – 02:01:29` | 630 | Supónganse que lo que yo quiero ahora es reconocer una secuencia de entrada... |
| `p025` | `02:01:29 – 02:06:29` | 652 | Así que no reconocí y tengo que arrancar de vuelta porque la secuencia 1, 1... |
| `p026` | `02:06:30 – 02:11:34` | 665 | 0, 1, 0, 1. 0, 1, 1, 0. 1, 2, 3, 0, 1, 1, 1, 4, 1, 0, 0, 0, 1, 0, 0, 1. Ten... |
| `p027` | `02:11:35 – 02:16:35` | 604 | cuando tengo 0, 0 el Q siguiente es Q cuando tengo 0, 1 es 0 cuando tengo 1... |
| `p028` | `02:16:36 – 02:21:38` | 593 | Solo que ahora van a ver cómo van a empezar a jugar todas las cruces que vi... |
| `p029` | `02:21:38 – 02:26:39` | 585 | arranque en alguno de los que están acá abajo, que yo no los había consider... |
| `p030` | `02:26:40 – 02:31:41` | 489 | Nuevamente, ahí hay magia. Digo, no tengo ningún problema. Si ustedes despu... |
| `p031` | `02:31:41 – 02:36:44` | 253 | Convertir esto en la tabla de estados. Entonces, estado... entrada próximo ... |
| `p032` | `02:36:44 – 02:41:49` | 480 | y 1, 0, 1, 0. Y aquí próximo estado es 00, 01, 10, 00, 01, 10, 00, 01, 10. ... |
| `p033` | `02:41:49 – 02:46:52` | 309 | 0 1 1 1 y ahora todo con 1. 1 0 0 0, 1 0 0 1, 1 0 1 0, 1 0 1 1. Y finalment... |
| `p034` | `02:46:52 – 02:51:45` | 332 | Acá. Después tienen 1, 0, 0, 1, 1, 0, 0, 1, que es acá. Y después tiene X e... |

---
## 00:00:18 – 00:05:23

Bueno, hoy vamos a continuar viendo memorias. Sergio me comentó que había arrancado con el tema, pero había cortado ahí cerca del principio. Así que vamos a hacer un repasito. terminarlo y después vamos a arrancar con circuitos secuenciales de memoria no estoy seguro bien hasta qué punto llegaron pero lo que vieron habían visto cuando vieron flip flop que era un circuito que permitía mantener un bit de estado, de memoria. Era un circuito que permitía recordar un valor previamente asignado a ese circuito y luego lo podía utilizar para lo que yo quisiera.

Y seguramente hablaron de que cuando se tiene un conjunto de estos circuitos que mantienen un bit de memoria, hablamos de una palabra o un registro. Eso lo vieron con Sergio, vieron que tomamos un conjunto de estos flip-flops y con ellos podemos formar lo que se llama un registro. Van a ver en posteriores clases que estos registros los van a utilizar en la computadora y va a haber un mapeo directo entre lo que entiende una computadora y es con lo que va a trabajar la computadora directamente. Si va a trabajar con los registros que van a estar asociados a la CPU. Y lo otro que seguramente vieron fue que cuando se tiene un conjunto de una memoria de un tamaño ya más grande, una cierta cantidad de palabras de N bits, ahí hablamos de una RAM.

RAM de Random Access Memory. memoria de acceso aleatorio y seguramente Sergio les comentó que el aleatorio no quiere decir que es azaroso sino que simplemente es que yo la puedo acceder a cualquier posición de ese arreglo cuando yo quiera no necesariamente al principio se tenía que acceder secuencialmente a la memoria Luego, al día de hoy, hace ya muchísimos años, se permite que si yo tengo un chip, una RAM, puedo acceder a cualquier fila de esa memoria. O sea, es muy parecido a una ROM, con la diferencia de que la ROM viene prefabricada con la tabla de la verdad de cierta función lógica, de palabras de N bits. y en una RAM más bien se puede mapear en términos de programación que van a estar acostumbrados a un arreglo un arreglo de cierta cantidad de filas y el tamaño de palabra define cuántos bits hay por cada una de esas filas Luego, no sé si lo vieron, cómo se construye un registro, cómo se construye una memoria.

Hay distintas metodologías para construir las memorias, las RAMs. que dependen de las características que va a tener dicha memoria. ¿Qué características tiene que tener? ¿Qué propiedades tiene una memoria? Hay que ver si los caminos por los cuales yo escribo un dato en la memoria son los mismos por los cuales yo los leo. Es decir, ustedes cuando vieron los flip-flops, que era la memoria de un bit, tenían caminos separados. Tenían por un lado, por ejemplo, un flip-flop tipo D, tenía una entrada de datos Y el flip flop, a su vez, tenía una salida Q, que era la salida que tenía el estado del flip flop en ese momento.

Bueno, en las memorias puede ser que tengamos eso también. que por un lado entren los datos que yo quiero cargar en la memoria y por otro salgan los datos cuando los quiero leer o puede ser que tengan el mismo camino físico para los datos ya sean de entrada o de salida. Cuando quiero escribir un dato simplemente voy a tener que estarle indicando a esa memoria que quiero escribir un dato en ella y pasarán por el camino físico los datos que quiero escribir Y cuando no quiera estar escribiendo, sino que quiero estar leyendo, los datos van a fluir en el otro sentido y voy a poder utilizarlos, leer el contenido de la memoria para hacer algo. Obviamente, para que no se generen cortocircuitos, eso lo van a ver un poquito más adelante, hay cierta circuitería adicional que hay que hacer para que las señales no se vayan a chocar.

Porque si el camino de escritura y de lectura es el mismo, lo que no quiero es que esté... siendo un dato desde la memoria hacia el resto del circuito y a la vez esté queriendo yo en cierta parte del circuito escribir un dato en la memoria a la misma vez y el camino es el mismo, se generaría un cortocircuito. Bien. Entonces.

## 00:05:23 – 00:10:27

Bueno, de los tipos de memorias. No sé si lo vieron, entonces cuando tenemos una cantidad cotada de bits, es decir, una palabra de memoria, en general se le llama registro o latch muchas veces. Cuando se tiene más bien un arreglo de palabras, ahí estamos hablando de una RAM. La RAM pueden ser de distinto tipo. Para el caso del registro, a ver si había un dibujito. Registro de latch, vamos a hacer un dibujito. Este es el dibujito. Aput Enable. Tenemos por acá registro de datos. De 0, de 1, de 2, de 3, de 4, de 5.

Q0, Q1, Q2, Q3, Q4, Q5. Y algo que me indique... En este caso, este es un dibujo típico de un chip de un registro. En este caso, el registro está sincronizado, de acuerdo a como ustedes vieron, por ejemplo, el flow tipo D, que se carga con el flanco ascendente del reloj. Tiene una patita, una entrada que sería el output enable del registro, que lo que haría es que me indica cuando quiero grabar o no un dato en este registro y en cualquier momento en este caso es un registro que comúnmente tienen caminos separados de entrada y de salida por lo tanto las salidas las tengo en las Q, las entradas las tengo en las D En este caso acá, generalmente está con esta pelotita que quiere decir que viene con lógica negada.

Cuando la señal aquí vale 1, no quiero grabar nada en este registro. Por lo tanto, aunque haya un flanco ascendente, no se va a grabar el contenido en este registro. Y cuando la señal vale 1, ahí sí, en el momento que se genere un flanco ascendente de reloj, se va a cargar los datos que habían de en las entradas de adentro del contenido si esto lo pueden visualizar como que acá adentro hubiera n flip flops en este caso 5 flip flops y el registro los está agrupando de alguna manera bueno luego sobre las memorias Tenemos distintos tipos de memoria de acuerdo a la tecnología de construcción. La más sencilla es pensar que estoy trabajando con un arreglo de registros.

De vuelta pensando que estoy trabajando con flip-flops para almacenar la memoria. En ese caso se llama Static RAM, SRAM. ¿Hasta ahí lo habían visto? La idea de una Static RAM simplemente yo tengo un arreglo de En realidad tengo una matriz de flip-flops, de N filas y M columnas. Y luego tengo una interfaz hacia esa matriz por la cual yo puedo cargar, grabar cualquier fila de esa matriz. Y también si quiero puedo leer cualquier fila. Esa sería la memoria estática.

Hasta ahí llegaron. No sé si vieron un dibujito del chip, pero básicamente hago el mismo dibujito para tener. En este caso tengo cierta cantidad de líneas de dirección. Esto es muy parecido o como lo veían en una ROM. Tengo el chip select al igual que en una ROM, que es para seleccionar o no seleccionar el chip. Tengo el output enable. Y además necesito tener una patita nueva que se llama ReadWrite. En el ejemplito, ReadWrite está así.

Y luego tengo la salida de datos de 0, no sé, de 1 hasta DM. Cuando quiero grabar un dato en esta RAM, en esta memoria SRAM, memoria estática, Lo que hago es colocarle un cero en esta patita, de tal manera de que le estoy indicando al chip que quiero escribir. en las entradas de dirección estaría poniendo cuál es la dirección que quiero escribir y en este ejemplito estas salidas también son entradas, es un ejemplito lo

## 00:10:27 – 00:15:28

más común para las memorias es que tengan un camino único de datos tanto para leer como para escribir por lo tanto en el caso en el cual yo quiera escribir en realidad los datos estarían fluyendo desde otra parte del circuito hacia dentro de la memoria cuando quiero leer Esta entrada se pondría en 1, la tendría que yo activar en 1 y los datos ahora empezarían a fluir para este lado. Este es el esquema general. Podemos ver cómo se desagregaría cada uno de los bits de la matriz que componen una de estas memorias. Piensen esto como que es una matriz en la cual yo tengo Dos a la N filas, cada una de ellas con M celdas de memoria de un bit.

Flip-flops de un bit. Entonces, ¿cómo sería el acceso, la lectura o la escritura de una celda? Y ahí podemos separarlo, ya sea que comparten camino o tienen caminos diferenciados. En el caso en el cual tienen camino diferenciado, lo típico es que sean en realidad parte de un registro, o sea, una única palabra. En el caso en el cual tengan el mismo camino físico, probablemente estemos tratando con una RAM. Entonces el dibujito, y ojo que en las notas está mal, el dibujito tiene un errorcito, pero ya van a ver, es muy sencillo, en realidad el error se darían cuenta rápidamente.

Está dibujándolo con un flip-flop RS. El cotecho no se está usando para nada. Por aquí, usamos el dibujito. Selección. Entrada. Read o Write. Y por acá tenemos otro muy parecido. Que simplemente... Ponería por aquí. Y a la salida.

Ahí está. Esta sería un bit de memoria que probablemente sería parte de un registro o un latch. ¿Cuál es la idea? Si fuera parte de una memoria de SRAM, también podría ser, si tuviera dos caminos independientes. Selección me está indicando que estoy tratando de trabajar con esta celda particular de memoria, con este bit. Entrada es el dato que quiero escribir, en este caso. Y read or write me está indicando si lo que yo quiero hacer es una lectura o una escritura. Cuando yo lo que quiero hacer es una lectura, read va a estar en 1.

Por lo tanto, este not que está aquí va a hacer que la salida de esta compuerta sea 0 y la salida de esta compuerta también sea 0. ¿Qué pasa con un flip flop de tipo RS cuando las entradas R y S valen 0? queda como estaba, o sea, mantiene el estado anterior. Por lo tanto, por aquí va a salir el estado anterior. Selección me está indicando si quiero o no estar trabajando con esta celda. Y read estaba en 1. Por lo tanto, la salida va a ser el contenido de este flip flop. ¿Sí? Ahora, ¿qué pasa cuando yo quiero escribir un dato en esta celda particular? Bueno, tengo que activar la señal de selección.

Poner en cero la señal de read or write para indicar que lo que quiero hacer es escribir. Y entonces ahora, ¿qué estaría pasando? Si lo que yo quiero escribir es un 1, esta entrada acá valdría 1. En ese caso, R y S, ¿qué valores tienen que tener para que se almacene un 1? Tiene que tener, si se acuerdan de la tabla de la verdad, el R y S. 0, 0, 0, 1, 1, 0, 1, 1. 0, 0. El Q siguiente, digamos, era el contenido del estado, o sea, mantiene el estado. 0, 1 lo pone en 1.

1, 0 lo pone en 0. Y 1, 1 es inválido. No se podría dar. No podemos hacer que pase esto. Entonces, cuando acá, por ejemplo, yo quiera grabar un 1... Con este not lo estoy convirtiendo en un 0.

## 00:15:28 – 00:20:32

Acá hay una pelotita, que es la que entiendo que está faltando en las notas. Por lo tanto, esta salida es un 0. Esta entrada acá es un 0. Pero acá viene un 1. Right estaba en 0. Con el not queda en 1. Y selección estaba en 1. Por lo tanto, acá viene un 1. 0, 1. Lo que hace es... grabar en este free-flop el valor 1. Y por lo tanto, ahora esta celda de memoria tiene ese dato.

En el caso en el cual la entrada era un 0, se invierte lo que pasa acá, porque esta pelotita convierte este 0 en un 1 y por lo tanto esta salida pasa a valer 1 y esta salida pasa a valer 0. Queda entonces 1, 0, con lo cual el free-flop se carga con un 0. ¿Se entiende? En el caso en el cual la memoria compartiera el camino de datos, en este caso están separados la entrada y la salida, en el caso en el cual se compartiera, tenemos que agregar algunas compuertas extra para lograr eso. No voy a tener una entrada por aquí, sino que esta ya no va a ser una salida, sino que va a ser de entrada a salida.

En ese caso, el circuito no cambia mucho, de hecho. Ahora esto es una entrada-salida. Pero lo que tenemos que hacer es conectarle un dispositivo de tercer estado, que lo que hace es cortar... la señal en un caso y cambiar lo que antes había una entrada de datos, ahora en realidad va a provenir de esta señal que ahora va a ser bidireccional. El circuito no cambia mucho, lo único que tenemos que tener mucho cuidado es de que no se vaya a chocar lo que trata de sacar el flip flop como salida con lo que yo quiero entrar en la memoria eso lo hace este dispositivo de tercer estado que actúa como barrera entonces cuando yo lo que estoy queriendo hacer es escribir cuando lo que yo estoy haciendo es querer escribir voy a apagar esta señal para que acá quede un circuito abierto y no se genera un cortocircuito entre el dato que está fluyendo por este lado y el dato que quiere pasar por este.

¿Se entiende? Bien. Esto ya lo hablamos, ya lo hablamos. Muy bien. Bueno, esto aplica a lo que le llamamos memoria, una RAM estática, que utiliza flip flops como los vistos en el curso. En realidad, Nosotros vemos los flip-flops desde un punto de vista más bien lógico, pero en la implementación real hoy en día lo que se utilizan son transistores, que nosotros en Ingeniería en Computación no los vemos ni de pasada, por lo tanto simplemente sepan que en realidad un flip-flop se construye con seis, más o menos seis transistores, dependiendo de cómo lo construya, pero en general se construye con seis transistores y yo puedo armar un flip flop y por lo tanto puedo generar una celda, un bit de memoria si tuviera una RAM necesaria 6 transistores por cada uno de los bits que componen la memoria que quiero construir ahora Eso ocupa espacio.

Espacio físico. Y yo, en cierto momento de la tecnología, puedo meter cierta cantidad de transistores. En cada estadio de la tecnología puedo meter cierta cantidad de transistores en un chip. Entonces, esto me está ocupando bastante. 6 transistores por... bit de memoria, es bastante considerando que hay una manera con la cual puedo utilizar un único transistor para almacenar un bit de información. La idea de eso, hay todo un tema físico que no se ve en esta carrera, se ve en una carrera de ingeniería eléctrica, pero el transistor genera una capacidad parásita, probablemente algo de eso vieron en física, la capacitancia, se genera una capacidad parásita Que, si bien normalmente para los circuitos no lo queremos, para el caso de las memorias me puede ser muy útil porque puedo utilizar ese hecho, el que se genera esta capacidad, para almacenar un bit de información.

Si tengo cierta cantidad de carga Q almacenada, entre comillas, en la

## 00:20:32 – 00:25:33

capacidad parásita del transistor, bueno, puede querer decir que tengo un bit en 1 o en 0. Y si no tengo, en un caso tendré un 1 y en otro caso tendré un 0. Eso hace que yo pueda construir memorias mucho más grandes en el mismo espacio y con un costo mucho menor, porque en vez de necesitar seis transistores, necesito solamente uno por cada bit de memoria que quiera. Eso es una gran ventaja. La desventaja es que para cargar, en ese caso, grabar un bit, lo que tengo que hacer es cargar la capacitancia y si quiero que quede un cero, por ejemplo, descargarla totalmente o al revés, dependiendo de cómo esté implementado, cuál es el cero o el uno, dependiendo de si tiene carga o no tiene carga.

Pero, más allá de todo eso, una vez que está cargado, el transistor tiene esa carga acumulada, Con el paso del tiempo se va descargando solo. Existen fugas que hacen que se vaya perdiendo esa carga. Por lo tanto, en un diseño de memoria en el cual estoy utilizando la tecnología de utilizar un transistor por cada bit, preciso sí o sí, Tener que recargar el valor de cada bit de memoria cada cierto tiempo porque si no se pierde. Y tal vez lo que yo creía que era un bit 1 perdió la carga y pasó a valer 0. O era un 0 porque cuando tenía carga valía 0, pierde la carga y pasa a valer 1 y eso sería desastroso. Entonces para hacer eso lo que se precisa es simplemente refrescar ese valor, recargar la capacidad que había ahí acumulada en el transistor como capacidad parásita.

Para hacer eso lo que tengo que hacer normalmente simplemente es leer cada uno de los bits, al leer el bit lo que estoy haciendo es refrescar esa memoria y a la vez que leo el dato y lo saco por la salida ya hay como un loop y lo vuelvo a recargar con el mismo valor que tenía. O sea que aunque yo no quiera acceder en ese momento a tal o cual bit de memoria, cada cierto tiempo sí o sí tengo que leer todos los bits de la memoria para ir recargando el valor y que no se vaya a perder la capacidad que había ahí, la carga que había ahí, y por lo tanto me cambia el valor de bit. Entonces, se complica un poquito el circuito por un lado, pero me baja mucho los costos y me permite tener una densidad mucho mayor de memoria por tamaño. ¿Qué otra cosa?

Voy a poner ahora así porque creo que tengo unas PPTs para mostrar unos dibujitos reales. ¿Qué otro problema tengo históricamente? Que hoy en día no lo es tanto, pero igualmente... Vamos a poner acá. Estos son un par de PPT. No sé si es de este lado. No, puede ser de este lado. Acá estamos viendo un circuito de una memoria estática de 256 por 128 por 8. Está puesta de una manera matricial.

¿Qué quiere decir esto? Yo tengo palabras de 8 bits. ¿Cuántas palabras de 8 bits tengo? 256 por 128. ¿Por qué está hecho de esta manera? Porque... Si ustedes miran... Lo que hice fue dividir el espacio de direccionamiento de la memoria en dos partes. Lo que es una fila y lo que es una columna. Es una manera de disponer cada uno de los bits de memoria. Después vamos a ver que eso lo vamos a reutilizar bastante en el caso de las memorias dinámicas.

En el caso de las memorias estáticas, en este ejemplito, no importa mucho. La cantidad de direcciones está aquí, es cualquiera. Tengo 15 bits de dirección. Yo le presento esto al circuito y tengo un único camino de entrada a salida, típico en las memorias RAM. Si yo quiero leer o escribir, para eso uso los dispositivos de tercer estado, como vimos en un ejemplito para un caso. Esto es un circuito más real. Y esta lógica de control que es la que determina qué es lo que hay que hacer, qué apagar, qué prender, etc. Y yo le doy tal dirección y él me va a alargar a la vez la palabra completa.

En este caso son 8 bits cada una de las palabras que pueden ser tanto de

## 00:25:33 – 00:30:33

escritura, tanto de lectura como de escritura. Y el acceso, si la canilla se abre para un lado o para otro a través de los dispositivos de tercer estado. En el caso en el cual yo tengo una memoria relativamente pequeña, puedo perfectamente tener un chip con la cantidad de pines necesaria para direccionar a la vez la dirección que quiero acceder. Pero a medida que yo voy agrandando el tamaño de la memoria, cada vez voy precisando más pines para ella. Cuando empezó a crecer el tamaño necesario para las aplicaciones reales, digamos, de uso en la memoria, el costo de la memoria bajó, o sea que podía tener memorias más grandes, pero la cantidad de pines que preciso para direccionarla tal vez se me empezaba a complicar.

Entonces... Vamos a ver otro dibujito que es el de... Un ejemplito típico de una memoria dinámica, en este caso de 4 megabits. Y acá vemos la pastillita en formato PDIP. Es el formato del chip. Ustedes todavía pueden comprar chips que tengan patitas PDIP. Son las más sencillas para hacer un circuito, digamos, casero. En la cual realmente tengo una cantidad cotada de pines disponibles. Para colocar ahí mis datos. Si yo quiero tener, en este caso, una memoria de 4 megabits. Lo que preciso son cuántas líneas de dirección. 4 megabits.

Una RAM. En este caso es una RAM de 4 megabits. Un mega es 2 a la 20, eso es un mega, por 2 a la 2 es 4. Por lo tanto, yo precisaría 22 patitas de dirección para poder direccionar cualquier bit de la memoria. Y eso puede ser mucho. Fíjense que acá en este chip tengo en total tan solo 26 patitas. Y yo preciso patitas para muchas otras cosas. Por ejemplo, para dar la fuente, para... leer o escribir un dato para indicar si lo que estoy queriendo hacer es leer o escribir.

Entonces, dado de que ya me sirve tener la información mencionada de manera matricial, o sea, separar el arreglo de palabras en una tabla, como quien dice, que se divida en filas y columnas, Lo que se hace es justamente eso. Separar el direccionamiento en dos partes. Lo que se llama una columna y lo que se llama una fila. La fila está en algún lado. Entonces, ¿cuál es la idea de esto? Yo solamente utilizo, por ejemplo, en este caso, la mitad de patitas de pines para direccionar la memoria.

Y tengo que cargar primero la mitad de la dirección y luego la otra mitad. ¿Sí? Con algunos registros internos yo almaceno momentáneamente cuál es la parte, por ejemplo, la fila que estoy tratando de acceder y dentro de esa fila qué columna quiero acceder dentro de ella. ¿Me entiende la idea? De esta manera estoy aprovechando la cantidad de pinos que estoy usando. Para hacer eso preciso agregar ciertas señales extra. Una que me indique cuándo quiero cargar una fila Y cuándo quiero cargar una columna. Una fila de dirección o una columna de dirección. Normalmente lo que va a pasar es que uno quiera cargar una fila y luego leer muchas columnas de esa fila.

Luego cargar otra fila y leer muchas columnas de esa fila y así sucesivamente. Entonces... Para eso se usan estas señales RAS y CAS. RAS viene del inglés Row Address Strobe, que viene a ser un flanco de carga de fila. Y CAS, que es Column Address Strobe, que viene a ser un flanco de carga de columna, de dirección. Y luego, simplemente puedo leer el dato. por el data out, o puedo ingresarle un dato nuevo y ciertas señales de control que en este dibujito no se están dibujadas, acá write enable o no, me está indicando si quiero leer o escribir la memoria.

¿Qué pasa? Puedo aprovechar, yo comenté de que preciso sí o sí refrescar, este es un ejemplo de una memoria dinámica, necesito leer siempre,

## 00:30:34 – 00:35:36

en algún momento, cada cierto tiempo, leer toda la memoria para poder, cuando la leo, volverla a escribir y de esa manera no perder la carga que tenía, que era la que realmente estaba almacenando la información dentro del transistor asociado a cada bit. En este ejemplito tenemos por acá un... automáticamente un pedacito de circuito que lo que va haciendo se comunica con un controlador de refresco de reloj que va aumentando automáticamente todas las filas y las va leyendo y va leyendo por cada fila todas las columnas y de esa manera puede refrescar toda la memoria para que no se vaya a perder.

Recuerden que si pasa demasiado tiempo sin que yo vuelva a refrescar el dato que había, en una memoria dinámica esta se va a perder. Sobre las variantes tecnológicas de memoria. Básicamente las dividimos según las propiedades. Si es un registro, un latch, que va a tener una única palabra. Si es una RAM, hay que saber de cuántos bits es. Hay que saber si tiene caminos separados para datos de lectura y escritura o camino unificado. Tenemos que saber si es estática o dinámica. En el caso de dinámica, precisa circuitería adicional para poder recargar los bits y que no se pierda la memoria, ir leyendo cada uno de los datos. Tengan presente que si bien es mucho más barata la memoria dinámica, también es más lenta que la estática.

La memoria estática en sí es más rápida. Si bien es más costosa, es más rápida. Ocupa más espacio, pero es más rápida. Así que estas dos son las que vimos. Luego, a medida que fue avanzando los estadios de la tecnología, hace 25 o 30 años, apareció una variante de la memoria dinámica que era una RAM dinámica FPM, Fast Page Mode. ¿Cuál era la idea de la Fast Page Mode? Cuando era lo que comentaba hoy, generalmente lo que yo voy a querer es leer, seleccionar una fila y luego ir leyendo varias columnas de esa fila. Esta variante lo que hacía era... Y me permitía fácilmente leer la fila, digamos.

Leer todas las columnas de una fila. O sea, no era necesario tener que cargar fila y columna cada vez, sino que podía haber cargado una fila y luego ir cambiando la columna e ir leyendo directamente las columnas. Esto sería por el... 90 por ahí. Un par de años después salió lo que era la Edo RAM, Enhanced Data Out. La idea de la Edo RAM es una pequeña mejora por la cual una vez que yo leo un dato de salida automáticamente ya se incrementa para leer el siguiente dato. O sea, me permite mantener una secuencia de lecturas una tasa de lecturas más alta, porque ya automáticamente voy leyendo una columna, la siguiente, la siguiente, la siguiente, y en ese caso funciona más.

Luego vino la Bedo de RAM, que es Burst Edo, Burst viene de ráfaga, en el cual es una pequeña mejora que simplemente me permitiría leer unos cuantos bits más allá, o sea, varias columnas a la vez, como quien dice, una columna, la siguiente, la siguiente, la siguiente, rápidamente las podía acceder. Luego pasamos a lo que es la memoria sincrónica. La S esta es de Synchronous Dynamic RAM. Una memoria sincrónica lo que hace es, está asociada a un reloj que es el que le marca los tiempos por los cuales puedo yo ir leyendo o escribiendo. Solamente leo o escribo cuando se genera un flanco en el reloj que está conectado a esa memoria. Eso tiene muchas ventajas, lo van a ver cuando veamos cómo se construye un computador, porque va a estar asociado el reloj de la memoria principal del computador con el reloj de la CPU, que es el corazón de una computadora.

Entonces, esto me permite sincronizar todo el sistema y que el acceso al bus, todavía no vieron lo que es un bus, pero el acceso a lo que hace que los datos pasen de la memoria a la CPU y de la CPU a la memoria, sea armonioso y muy eficiente. El siguiente estadio de la tecnología también hará 15, 20 años por ahí. Lo que se llama RDRAM. La R es del fabricante que era RAMBUS. La idea es, de acá para acá son memorias sincrónicas.

## 00:35:37 – 00:40:38

Tienen un reloj asociado que les marca cuándo leo o escribo. La memoria es sincrónica, simplemente lee o escribe, supónganse, en el flanco ascendente del reloj. La memoria R de RAM no solamente lee o escribe en el flanco ascendente, sino que también puede trabajar con el flanco descendente. Por lo tanto, aumenta la transferencia efectiva, la duplica. La transferencia de información que yo puedo realizar se queda duplicada porque a la misma frecuencia de reloj transmito el doble de datos. ¿Sí? Esta era una tecnología patentada, entonces toda la competencia que no quería licenciar esa patente inventó algo que es la misma idea y le llamó DDR, Double Data Rate, que es acceso a memoria sincrónica.

de tasa doble. Tasa doble en el sentido de que puede trabajar en el flanco ascendente como en el descendente y de vuelta transfiere el doble de información que si solo trabajara con un flanco. Cada una de estas tecnologías vino de DDR2, hoy en día estamos en DDR3, las que usan las computadoras. Y de DR4 nos falta, entonces acá DR4 esto va a seguir avanzando a medida que pasan los años va a seguir cambiando. ¿Qué cambia entre un estadio de la tecnología y el siguiente? Cambia un par de cosas. La frecuencia a la cual puede trabajar la memoria.

y por lo tanto la tasa de transferencia que puede generar. Cuando se inició esto, la memoria sincrónica trabajaba a la velocidad, todavía no lo vieron, del bus con el cual se conectaba la computadora, pero era algo así como 66 MHz. Eso se empezó a duplicar y DDR3 ya anda en algo así como 800 MHz, que a su vez como trabaja con flanco ascendente y descendente, se duplica y quedarían unos 1600 MHz, lo cual es bastante. DDR4 habría que ver por cuánto anda. Además de eso, generalmente las tecnologías son incompatibles entre sí. No puedo poner un chip DDR donde un circuito que me está pidiendo un chip DDR3, porque no sólo cambia la frecuencia a la cual puede trabajar, sino cambian otras cosas.

Por ejemplo, puede cambiar el voltaje con el cual trabajan. A medida que ha pasado los años, lo que ha pasado es que todas las memorias han ido trabajando cada vez con voltajes más bajos. Arrancaron con voltajes altos, voltajes de continuo altos, no sé, 12 volt, 5 volt, no sé cuánto. Bajaron a 3 volt, probablemente acá creo que ya estaban en 1,8 volt y DDR4 no sé en cuántos volt estará. Trabajar en un circuito con bajo voltaje generalmente es muy bueno porque, si vieron de física, la potencia disipada depende cuadráticamente del voltaje del circuito. ¿Se acuerdan?

Por lo tanto, si yo quiero que el circuito consuma menos, sea más eficiente y no recaliente, me conviene generalmente que trabaje con bajos voltajes. Y no solo eso, sino que la interfaz puede cambiar. O sea, cuáles son los pinos que estoy usando entre uno y otro suelen ser incompatibles. Otro tipo de memoria es la que se llama PS RAM, pseudoestática. Esa se utiliza hoy en día todavía. La idea es que la interfaz hacia el mundo externo sea el de una memoria estática, es decir, que no precisa circuito de refresco, no necesita estarse refrescando, porque en realidad lo que está haciendo es el propio chip adentro tiene el circuito que refresca la memoria dinámica y hacia afuera lo hace ver como si fuera una memoria estática.

Y eso, según tengo entendido, los iPhones usan ese tipo de memoria. Es una interfaz muy sencilla, la de la memoria estática, más sencilla que la de las dinámicas que tenían las columnas y las filas, etc. Y lo hago ver como que fuera estática cuando de hecho es dinámica. Luego tenemos un caso bastante particular que es el de la memoria, la VRAM, la memoria de video. La memoria de video lo que tiene es que generalmente tiene que ser con caminos separados. O sea, con dos puertos. Tiene que tener un puerto de entrada y un puerto de salida. Porque a la vez yo quiero siempre estar mostrando la información que hay en la tarjeta de video para mostrarla en el monitor.

y a su vez quiero estarle grabando datos nuevos, el valor de los píxeles que quiero mostrar, a la vez que también el monitor precisa leer los datos. Por lo tanto, preciso dos caminos distintos para que pueda estar leyendo y escribiendo a la vez. O sea que es un caso de una memoria que no es un registro, que en el caso del registro sí era generalmente de dos vías. El caso de la memoria de video también va a ser de dos puertos, uno de entrada y

## 00:40:38 – 00:45:37

otro de salida, para poder estar leyendo y escribiendo la memoria de video a la vez. Y el último caso para comentar, todas estas son volátiles, son todas memorias volátiles, eso quiere decir que para funcionar necesitan estar energizadas, necesitan que esté conectada la corriente y si yo le quito la corriente, se borran. El caso de una memoria que esté implementada con un transistor con la capacidad parásita, lo que va a pasar cuando le quito la energía es que eventualmente va a perder la carga y por lo tanto va a perder el valor que tenía la memoria. Pero muchas veces yo quiero mantener el valor de esta memoria, persistirlo, aunque yo apague la computadora, le quite la energía. No tiene por qué ser una computadora, le quite la energía.

Eso le llamamos NBRAM, la NB por non volátil, o sea, memoria no volátil. ¿Cuál es la idea de esto? Bueno, asociarle algo que le dé energía cuando la energía normal de la memoria no esté presente, por ejemplo, porque era una computadora y la apagué, bueno, tiene una pila que lo que hace es mantener refrescando la memoria para que no vaya a perder, mantenerla energizada la memoria, si es dinámica tendrá que refrescarla, si es estática simplemente tiene que mantener una energía para que no se pierda el valor de los flip-flops. Luego sobre los módulos de memoria, también han ido cambiando a medida que fue evolucionando la tecnología. Acá simplemente para comentar, por ejemplo, hace 40 años, 35 años, se usaba lo que eran SIM, Single Inline Memory Module.

Era una plaquetita que vos le tenías que conectar al computador y tiene por acá la memoria y acá tiene los pines de acceso con la interfaz. Por ejemplo, para una memoria dinámica para acceder a ellos. Ese es un ejemplito, un bus de memoria de 8 bits. Estamos hablando para computadores de los 80, por ahí. 80 y algo. Acá tenemos otro ejemplito con más pines. En el caso de para buses de memoria de 32 bits. Eso quiere decir que va a poder transferir a la CPU de a 32 bits. Leer o escribir de a 32 bits. Luego pasamos a lo que llamó DIMM, Dual Inline Memory Module.

Acá solo se ve un lado, obviamente, porque es una PPT, pero del lado de atrás normalmente tiene otro set de chips parecidos a estos y tiene las patitas de un lado, se conectan con las de uno de los chips y del otro lado con el otro, con el otro set de chips y me duplica en efecto la cantidad de pines con las cuales estoy conectando este módulo de memoria. Otro ejemplito es el de las DDR. A medida que va cambiando la tecnología, también cambia la interfaz con la organización, con la computadora, cómo hago para conectarlas. Estos simplemente son ejemplitos. No sé si me queda alguno más. El de Rambus es otro tipo distinto.

Son todos incompatibles entre sí, como siempre. Así que cuando uno compra uno, tiene que saber bien lo que está usando. Lo último para terminar de comentar esta parte. Se acabó la PPT. Entonces es que tengo que tener bastante en cuenta cuando quiera diseñar un circuito qué tipo de memoria voy a requerir. Cuando quiero usar poca memoria, pero rápida para alguna cosa, probablemente use registros. Si quiero relativamente poca memoria, pero sí un arreglo, probablemente quiero usar una memoria estática. si es que es rápida o no, o si no, una memoria dinámica.

Las dinámicas como las que vimos al principio, que mostré el dibujito, ya no se usan más. Se usan las DDR, por ejemplo, DDR2, DDR3. Cada una de ellas va a tener características en el sentido de cada cuánto tiempo puedo escribir o leer, la frecuencia máxima a la cual pueden trabajar. Mismo para un registro, aunque no sea sincrónico, yo no puedo estarle escribiendo datos a cualquier frecuencia, con cualquier tasa, sino que el circuito queda determinado de acuerdo a cómo está construido, cuánto tiempo preciso tener el dato presente para que realmente se pueda almacenar en el feedflop. y cuánto tiempo necesito para poder leer para que ese dato una vez que lo grabé esté disponible y pueda ser leído confiablemente en el caso en el que tengo que hacer por filas y columnas también tengo cierta frecuencia de trabajo máxima que quiere decir cada cuánto tiempo puedo estar cambiando la fila o la columna y que el circuito funcione bien y no falle así que sobre memorias sería

## 00:45:39 – 00:50:39

Todo, prendo de vuelta esto. Vamos a prender la luz y vamos a arrancar con máquinas de estado. ¿Alguna duda de memorias? Ahora sí. Bueno, muy bien. Sobre máquinas de estados, entonces. Vamos a ver, arrancar con máquinas de estados y con circuitos secuenciales. Ustedes, vamos a ver que vamos a plantear una metodología para poder implementar o sintetizar en un circuito algún problema que se pueda modelar como una máquina de estados. ¿Sí?

Máquina de estados acá la vamos a presentar muy livianamente porque en otros cursos lo van a ver con más rigurosidad. Acá simplemente lo que queremos ver es la idea básica con la cual vamos a trabajar. Máquina de estados. La idea es que yo tengo Quiero modelar para cierta entrada de datos. Tengo cierto alfabeto con una entrada por la cual vienen fluyendo los datos. Y a partir de esa secuencia de datos que viene fluyendo, yo quiero ir generando cierta salida. O sea, quiero procesar la entrada para generar una salida. ¿Para eso?

¿Eso para qué puede ser útil, por ejemplo? Y bueno, quiero hacer un... En el caso del ejemplo en las notas, por ejemplo, quiero hacer un contador que vaya contando números. Entonces, en ese caso... cada vez que por ejemplo venga un 1 quiero contar uno más, entonces cada vez que va viniendo un 0 mantengo la salida en el valor que estaba, cuando venga un 1 quiero que pase a valer 1 la salida, mientras siga 0 mantengo el 1, cuando venga otro 1 pongo una salida 2, etcétera, etcétera. Para eso lo podemos representar con lo que se llama un autómata finito determinista. Pero antes que eso hay que explicar lo que es un estado.

Supónganse que yo tengo una secuencia, tengo un alfabeto de datos de entrada y un alfabeto de datos de salida. Un alfabeto de salida y un alfabeto de entrada y tengo una secuencia de símbolos que van llegando. Supónganse que tengo, el caso más sencillo es que tengo un alfabeto con dos símbolos, por ejemplo 0 y 1. Y tengo una secuencia de estos símbolos. Por ejemplo, 0 0 0 1 0 1 0 0 1 1 0 0 0 1 1 1 0 1. No sé, inventé cualquier secuencia. Y para esta secuencia yo quiero ir generando cierta salida.

Por ejemplo, 0 0 0 0 0 1 0 0 1 0 1 0 0 1 1 0. Esto acá sigue potencialmente. Y acá sigue. Y ahora tengo otra secuencia de entrada y quiero... En principio es infinita, secuencia entrada infinita con una secuencia también salida infinita. Utilicé en este caso como alfabeto de entradas los símbolos 0 y 1 y también como salida 0 y 1, pero podían haber sido cualquier otra cosa. Y acá tengo otra, por ejemplo 0, 0, 1, 0, 0, 1, 1, 0, 1, 1, 0, 0, 0, 1, 1, 0, 1. Y como salidas...

1, 1, 1, 0, 0, 1, 0, 1. 0, 0. 0, 0, 1, 1, 0, 1, 1. Entonces lo que nos interesa es... generar clases de equivalencia entre las secuencias y decir que dos secuencias pertenecen a la misma clase de equivalencia cuando a partir de cierto punto de la secuencia tengo dos secuencias que a partir de cierto punto la entrada es la misma

## 00:50:40 – 00:55:42

Y a partir de ese punto la salida también es la misma, pasa a ser la misma. En ese caso lo que digo es que están en el mismo estado. Esa relación de equivalencia la voy a llamar estado y voy a decir que están en el mismo estado. Entonces si uno mira estas dos secuencias van a ver que al principio no son iguales, pero en cierto punto la entrada empieza a ser igual. Y la salida empieza a ser igual en este ejemplito a partir de este punto. O sea que... Si lo dibujé bien, a partir de este punto las secuencias empiezan a ser iguales. Acá estoy suponiendo que tengo muchos más símbolos, siguen potencialmente infinitos, pero que a partir de estos puntos...

La cadena de entrada es exactamente igual para la tira 1 que para la tira 2 y la salida también. En ese caso lo que estoy diciendo es que comparten el mismo estado. Entonces, ustedes ya vieron, eso lo que nos va a permitir es justamente poder modelar realidades en las cuales yo tengo ciertas secuencias finitas, perdón, tengo ciertas secuencias potencialmente infinitas, pero que las puedo clasificar en una cantidad finita de estados o de clases de equivalencia. Si yo puedo realizar eso, vamos a ver que voy a poder... generar un circuito que reconozca la entrada y produzca la salida que yo quiero. Esa va a ser nuestra idea.

Para eso lo que usamos es un autómata finito determinista. Voy a dibujarlo como está acá. Un autómata finito determinista. AFD es una cuaterna M con los siguientes parámetros. Un conjunto de estados, que son las clases de equivalencia. Un alfabeto de entrada, que son los símbolos que pueden aparecer en cualquier secuencia de entrada. Una función de transición que me va a indicar de un estado a cuál estado paso.

Y un estado inicial. Y por ahora no estoy comentando el caso de la salida. Simplemente estoy pensando en las clases de equivalencia que definen las secuencias en la entrada. En este caso entonces E es el conjunto de estados. Clases de equivalencia. Son clases de equivalencia de la secuencia. Yo suponga que acá encontré un estado. Porque esto me va a generar una clase de equivalencia.

Podría haber generado muchas más. Luego tengo sigma, que es el alfabeto de entrada. Son los símbolos que pueden aparecer en la entrada. Esta que era delta, creo. No, delta no es. No me acuerdo cómo se llama este símbolo. ¿Quién está haciendo cálculo? Sigma, sigma chica. Esta es sigma grande. Entonces es la función de transición que toma una entrada y un símbolo y me da otro estado.

La función de transición. Transición. Y E0 es un estado. Viene a ser el estado inicial. A partir de esto, esto define un autómata finito determinista. Nos va a interesar, quiere decir que... Dada una secuencia, él va a siempre hacer el mismo camino. Para la misma secuencia va a generar siempre el mismo camino. Porque como tiene definido cuál es la función esta de transición, una vez que arranco en un estado inicial...

## 00:55:42 – 01:00:41

y van llegando una secuencia de símbolos de entrada, voy a irme moviendo a partir de la función de transición hacia distintos estados y voy a obtener siempre el mismo resultado, voy a pasar siempre por los mismos estados. Por eso es un automata finito determinista. Nos van a interesar solamente los que son finitos, o sea, los cuales el conjunto este de estados sea acotado, o sea, no sea infinito. A partir de esto lo vamos a extender un poquito más y vamos a definir lo que es una máquina de estados de mili. Máquina de estados de Millie. La máquina de estados de Millie es un automata finito determinista pero con salida.

Más parecido a lo que puse ya al principio que tenía una secuencia de entrada y además una secuencia de salida. Una máquina de estados de Millie es un automata finito determinista que va a tener una salida. En ese caso la máquina esta se define por un conjunto de estados esto va a ser muy parecido el alfabeto de entrada el alfabeto de salida estos son cuáles símbolos puedo obtener como salida la función de transición Le llamamos lambda a la función de salida o transferencia y de vuelta el estado cero.

O sea, es igual a lo que vimos hoy, solo que ahora se le agrega delta, que es el alfabeto de salida. Alfabeto de salida y... lambda que es, recibe un estado y un símbolo de entrada y produce como salida un símbolo de salida. A esto se le llama función De transferencia.

Función de transferencia o, si no, le pueden también llamar la función de salida. Es lo que va a producir la salida. O sea, va a ir consumiendo símbolos en la entrada, se va a ir moviendo por el automata finito y a la vez que va haciendo eso, va liberando, digamos, va poniendo como salida símbolos del alfabeto de salida. El alfabeto de entrada y el alfabeto de salida no tienen por qué coincidir. La otra máquina, nosotros vamos a trabajar principalmente en este curso con la máquina de estados de Millie. O sea que para cada estado, dada una entrada voy a pasar a algún estado, que puede ser el mismo, de hecho puedo quedarme en el mismo estado, esa puede ser la función de transferencia para un estado particular, de transición para un estado particular, es que me quede donde esté, y va a su vez producir un símbolo de salida.

La otra máquina, que en general en este curso no la vamos a usar, es la máquina de estados de Moore. La máquina de estados de Moore, le voy a llamar MO, es similar... Voy a escribir de vuelta esto... tiene delta, enigma, tiene lambda. O sea, tienen las mismas características, conjunto de estados, alfabeto de entrada, alfabeto de salida, función de transición, función de transferencia, estado inicial, pero la diferencia es que la función de transferencia va a ser simplemente una función inicial. del estado y no del símbolo de entrada que haya en ese momento o sea que la salida es

## 01:00:42 – 01:05:44

como si la función de transferencia en este caso para cualquier símbolo de entrada la salida fuera siempre el mismo símbolo en ese caso se convierte en una máquina de estados de muro en el cual la salida está más bien asociada al estado y no a la transición de un estado a otro entonces No sé si hay un ejemplito. Esto puedo borrar, ¿correcto? ¿Cómo hago para definir entonces una máquina de estados? Por ejemplo, una máquina de estados de mili. Tengo que definir todas estas cosas. Los estados que voy a tener, el alfabeto de entrada, el alfabeto de salida, la función de transición, la función de transferencia y el estado inicial.

Una vez que hice eso, tengo mi máquina de estados. Entonces supónganse que lo que yo quiero es una máquina de estados que lo que haga sea con dos símbolos de entrada. Cero y uno. Y que cuando se repita el símbolo anterior... el símbolo pasado, como salía, produzca un indicador de que estoy repitiendo el mismo símbolo. Y cuando lo que llega es un símbolo distinto, entonces voy a decir que no se repitió el símbolo. Supóngase que quiero hacer eso. Entonces, ¿qué tengo que hacer?

Bueno, voy a tener que ver cuál es el conjunto de estados. Todavía no lo sé. Lo que sí sé es cuál es mi alfabeto de entrada. que son, dije que eran ceros y unos. Sé cuál es mi alfabeto de salida, que en este caso es S y N. Se repitió y no se repitió. Y me falta definir la función sigma, la función negativa. lambda y el estado inicial. Esto lo puedo hacer con tablas, pero normalmente lo que hacemos es con dibujitos, en el cual usamos un globito para indicar un estado y para indicar la función tanto de transición como de transferencia vamos a usar un arco que vaya de un estado hacia otro, o sea de un globito hacia otro.

A cada estado a su vez le podemos poner un nombre que sea interesante para entender la máquina de estados. En este caso lo que yo estoy tratando de hacer es tratar de ver si se repetían o no los símbolos de entrada, los ceros y unos. Entonces supónganse que me defino un estado inicial que por ahora no me va a interesar. Ese cero que en realidad, como lo que yo quiero ver es si se repitió el símbolo anterior... no me interesa, va a ser un caso particular, especial, es el paso base de esta máquina de estados, porque no hay estado anterior, es donde arrancó la máquina de estados.

En ese caso, si lo que me llega es un cero, ¿cuál tendría que ser la salida? Y bueno, en principio no hay estado pasado para el estado inicial en este ejemplo, pero si yo lo que quiero modelar es que si se repitió el símbolo anterior, la salida vendría a ser un... Lo puse con el... Una N, no se repitió. ¿Y a qué estado iría? Voy a un estado en el cual le digo, por ejemplo, S, E, E, es E1. Vamos a llamarle E1 por ahora, no le estoy dando ningún significado. Pero, en realidad, ¿qué quiere decir?

Que llegó un cero. Le llamé uno, pero lo que es es que llegó un cero. ¿Qué pasa si lo que llega es un uno? La salida de vuelta no se repitió nada, así que le pongo que no. Este le voy a poner E2 como nombre del estado y, entre comillas, por ahora simplemente le digo que lo que vino fue un uno. ¿Qué pasa si ahora... Estando en este estado, llega un 0. Me quedo en el mismo, pero se repitió el símbolo. Por lo tanto, pongo una S. Sí se repitió. Y si llega un 1, me paso para acá.

¿Se repitió el símbolo? No. Así que pongo una N. En este caso, si llega un 0... Me voy para acá y no se repitió el símbolo. Y si llega un 1, me quedo en este estado, porque es el que me interesa, y pongo una S. Y esto es una representación gráfica de la máquina de estados que primero la describí con palabras, que era lo que yo quería hacer,

## 01:05:44 – 01:10:47

que era indicar si había repetido en la entrada el mismo símbolo o no. Ahora puedo escribir esto como una tablita. sigma minúscula esta la puedo escribir como una tablita. Si yo digo, estando en E0, si la entrada es un 0, ¿a dónde voy? O sea, E por 0 me lleva a E1. E0 por 1 me lleva a E2. E1 por 0 me lleva a... E1 por 0 me lleva de vuelta a E1. E1 por 1 me lleva a E2. E2 por 0 me lleva a E1.

Y E2 por 1 me deja en E2. Esta es la función de transición. La podía haber escrito así. Y la de transferencia... También era, voy a reutilizar esto, pero en definitiva lo que cambia, esta es delta, lo que cambia es cuál era la salida. Acá era una N, acá era una N, acá era una S, acá era una N, acá era una N y acá era una S. Y con eso quedó definida mi máquina de estados. ¿Bien? Es tan sencillo como es.

A ver cómo estamos a tiempo. Solo para ejemplificar, porque después ya les digo, en general vamos a trabajar con las máquinas de... solamente con estas, con las de Millie. Yo podría escribir una máquina de Moore que sea equivalente a esta máquina de Millie. ¿Cómo haría eso? Voy a hacer el dibujito nomás de la máquina de Moore. No vamos a hacer toda la tabla porque no tiene sentido. Igual es equivalente al dibujo. Pero arranco en algún estado inicial. Ahora, el estado ya tiene que indicar cuál es la salida, porque es una máquina de Moore y el propio estado me está indicando cuál es la salida.

Si me llega un 0, me voy a algún estado E1, que todavía tiene salida que no. Si me llega a venir... Si me llega a venir... Otro 0. Ahora, ¿qué quiere decir? Que sí vinieron 2. Por lo tanto, a este estado, que le llamo E2, la salida va a ser una S. Si acá llegan a seguir viniendo ceros, todos los ceros que quiera, me voy a mantener en este estado con S. Este estado va a tener como salida S. Esto es simétrico, en realidad.

E2, E3. Si me llega un 1, E3 tiene acá una N. E4, si me llega otro 1, tengo ahora una S. Si tengo un 1, la salida es una S. Siempre tengo que definir todas las posibles transiciones. Así que acá me están faltando. De acá puede llegar un 1. Si me llega un 1, ¿a dónde iría? A acá. Si de acá me llega un 0, iría para acá. Si acá me llega un 1, iría para acá porque tuve el primer 1 nomás.

Y si de acá me llega un 0, iría para acá. ¿Entendió cómo construí la máquina de Moore? Igual, en general no vamos a trabajar con esta máquina, pero... De hecho, se puede construir una máquina de Millie con la misma semática que una de Moore, siempre que lo que yo haga es que la función esta, delta, tenga para todas las combinaciones de entrada siempre la misma salida. En ese caso, la máquina termina siendo de Moore. Bien. Entonces, ahora pasamos a circuitos secuenciales. Porque todo esto es una introducción para poder llegar a...

Puedo borrar todo esto, ¿verdad? ¿Verdad? a circuitos secuenciales. Ustedes vieron muchos circuitos combinatorios. Por ejemplo una ROM o un circuito que tenga compuertas básicas. Vieron un ejemplito de circuito secuencial mínimo que es el flip flop.

## 01:10:49 – 01:15:48

Secuencial en el sentido de que tiene memoria, de que sigue lo que dijimos recién, da una secuencia, en este caso es la mínima, solamente puede almacenar un bit de información, pero el flip-flop viene a ser un circuito secuencial. Bueno, ahora vamos a extender esta idea para poder armar circuitos secuenciales con los cuales Dada una secuencia de entrada de cierto alfabeto de entrada, voy a generar de manera determinista una salida que se va a repetir siempre para la misma cadena de entrada. Dado un estado inicial, voy a construir una máquina de estados en la cual voy a tener un estado inicial.

Voy a definir las funciones de transición, de transferencia, etc. Y luego a partir de eso voy a tener un método sistemático para construir un circuito que implementa esa máquina de estados y por lo tanto para una cierta secuencia de entrada va a generar siempre la misma salida. Y eso es la base de una computadora, de hecho. A partir de eso puedo armar una computadora. ¿Por qué? Porque procesa una entrada y genera una salida. Eso es lo que hacen las computadoras. Entonces, ¿qué es un circuito secuencial? Es un circuito que responde a dos ecuaciones, que acá le llamamos I y E', donde I es una función de dos cosas, de X y E, esto es una G, Y e' es una función h de x y e.

¿Qué quiere decir esto? Quiere decir que las x van a ser los símbolos de entrada de mi circuito secuencial. Las y van a ser los símbolos de salida que genera ese circuito. ¿De qué depende la salida del circuito? Depende del estado en el que estoy y de la entrada que haya en ese momento. Y eso va a producir cierta salida. Ahora, si yo solo dejo esto, X, y no tengo nada más que me cambie E, si E nunca se modifica, el estado nunca se modifica, esto pasa a ser un circuito combinatorio, porque solo tiene un estado...

que en el fondo termina siendo una función de una única variable que es una función de la entrada y genera una salida, eso es un circuito combinatorio, por ejemplo una ROM. Lo que voy a tener es otra función h que dada cierto estado y cierta entrada me va a decir cuál va a ser e' que es el siguiente estado dentro de mi circuito secuencial. ¿Esto cómo se modela normalmente? ¿Cómo lo modelarían ustedes? Como que tengo una entrada Tengo una cajita G que computa la función. Esta cajita va a computar la función G que tiene que recibir dos cosas.

X y el estado actual. Acá lo que voy a tener es una memoria. Esto acá es el estado actual. Luego voy a tener una cajita que va a computar la función de transferencia o de salida. Perdón, esta es la función de transferencia o de salida, esta es la de transición. Y acá sale E'. Es decir, si yo con estos tres bloques constructivos voy a poder construir cualquier circuito secuencial, lo que preciso es una memoria que mantenga, de alguna manera mantenga cuál es el estado actual del sistema.

De mi circuito secuencial, en qué lugar del circuito estoy, en cuál clase de equivalencia de las que vimos al principio estoy parado. Eso lo puedo almacenar en memoria. Una función G que, dada la entrada actual y el estado actual, me computa la salida para ese estado y esa entrada. Eso lo voy a poder hacer. Esto es una función que se realiza con un circuito combinatorio. Genera una función.

## 01:15:50 – 01:20:52

Y H, que es la función de transición. También, a partir de el estado actual, que va a estar almacenado en memoria, y la entrada actual, va a poder computar de manera combinatoria, un circuito combinatorio, cuál va a ser el próximo estado del sistema. Y esto tiene que retroalimentarse en la memoria y cargar el nuevo estado en la memoria. A partir de que se cargue, voy a estar en el estado nuevo y estoy en condiciones de computar la siguiente entrada de mi secuencia de datos. Esa es la idea. Esto es para el caso de Millie. En el caso de Moore, más allá de que después de hoy no lo vamos a ver, lo que va a cambiar es que esta función g no tiene como entrada esta x.

Solo tiene como entrada e, porque la función de transferencia o de salida no depende de la entrada, sino solamente del estado que va a estar albergado en memoria. Bueno, entonces, ¿cómo hago yo para construir un circuito secuencial? La idea va a ser la siguiente. Voy a tener que modelar la realidad que quiero plantear como una máquina de estados. Una vez que yo pueda modelar la realidad que quiera como una máquina de estados, voy a tener unas herramientas, que es la metodología del curso, por la cual voy a hacer una serie de pasos y voy a llegar a un circuito que va a tener una parte combinatoria, que era la que calculaba G y H, y va a tener una parte de memoria que la vamos a implementar con flip-flops.

Ahí vamos a alargar el estado. Y a partir de eso voy a poder procesar cualquier entrada y generar cualquier salida. O sea que si yo puedo modelar cualquier realidad que quiera como una máquina de estados, finita, o sea con tamaño de estados acotado, voy a poder utilizar este método sistemático para... genera un circuito que implemente esa realidad y ese modelo de la realidad entonces tengo que hacer ocho pasos tengo acá anotado porque no me quiero saltear ninguno esta es la metodología metodología del curso para implementar secuenciales.

Esta es la metodología, cuando digamos metodología del curso para implementar un circuito o una realidad, van a tener que utilizar esta metodología. Ustedes ya vieron otras maneras de implementar circuitos secuenciales, porque por ejemplo ya vieron contadores, ¿cierto? Cuando vieron contadores, no usaron, no sé si lo vieron como una máquina de estados o no, pero de hecho la implementación no va a seguir esta metodología que acabamos de ver. En ese caso, simplemente alguien se ingenió para armar un contador a partir de flip-flops y cierta lógica combinatoria. Lo que vamos a ver ahora es un método sistemático para, a partir de una realidad, que yo la voy a poder modelar como una máquina de estados, pueda llegar a un circuito equivalente.

Entonces, el primer paso. Es modelar el sistema como una máquina de estados. En este caso, nosotros vamos a usar máquinas de estado de mili. O sea, vamos a tener el autómata finito determinista que implementa una máquina de estado de mili con la realidad que quiero implementar. A partir de eso, tengo que deducir la tabla de estados. La tabla de estados, esto generalmente, modelar el sistema como una máquina de estados es hacer esos dibujitos que hicimos hoy con pelotitas y flechitas.

Una vez que tengo hecho el dibujito que implementa la realidad que yo quiero, bueno, a partir de eso deduzco cuál es la tabla de estados, cuáles son los estados que tiene mi sistema. O sea, hoy habíamos puesto que era una E, la E era el conjunto de estados del sistema. Bueno, deduzco cuál es el conjunto de estados del sistema. Además de eso, tengo que indicar para cada estado cuáles son las funciones de

## 01:20:52 – 01:25:53

transición y de transferencia. O sea, el sigma y el lambda. Sigma chico y el lambda. O delta, no sé, está con la letra E al final. Esa letra y el lambda. Después de eso... Después van a ver que nunca vamos a escribirlo de esta manera. Vamos a ver que lo vamos a escribir de otra manera, todo más compacto. Tengo que determinar la cantidad de bits y codificación de bits.

En realidad es del alfabeto de entrada y salida. O sea, el... Voy a tener que determinar cuáles son los símbolos y cómo los voy a codificar. Ahora los quiero codificar en binario, usando alguna codificación, por ejemplo, en binario. Es decir, en el ejemplito de hoy, la S es un 1 y la N es un 0, por ejemplo. Tengo que saber cuántos bits preciso para poder codificar todas las letras del alfabeto de entrada y qué codificación, qué asignación del símbolo a su codificación voy a hacer para cada uno de ellos.

Y lo mismo para el alfabeto de salida. Para cada elemento del alfabeto de salida, ¿qué codificación le voy a dar en bits? Paso 4. Este viene a ser incorporar la información esta, 3, a la tabla de estados. Y con eso voy a generar lo que se llama la tabla de transiciones y salidas. Luego van a ver que hay algunos pasos que a veces los podemos saltear. Pero primero vamos a ver bien cuáles son todos los pasos y después vemos si alguno se puede saltear o cómo.

Una vez que hice todo esto, ya estoy pronto para pasar porque, como quien dice acá, terminé con la parte de la máquina de estados. Ahora falta la parte de transferir eso, convertir eso o sintetizarlo en un circuito. Entonces, para la parte de memoria, lo que tengo que saber es cuánto flip-flop voy a usar. O sea... determinar, tengo que hacer dos cosas. Tengo que ver qué tipo de flip-flop voy a usar. Ustedes vieron los D, los T, los JK, los RS. Nosotros vamos a usar en general solamente los D o los JK para implementar esta metodología.

Entonces acá lo que tenemos que hacer es elegir tipo de flip-flops Y en realidad todavía el tipo no está en el paso 5. En realidad lo hacemos en otro caso. Acá simplemente, perdón, primero solamente es determinar la cantidad. El elegir el tipo es en un paso más adelante. Así que determinar cantidad de flip flops que preciso. para codificar los estados que haya en el sistema. Entonces, por ejemplo, si yo tengo cuatro estados en mi máquina de estados, ¿cuántos flip-flops voy a precisar?

Dos flip-flops. Porque con dos flip-flops puedo elegir entre cuatro cosas. Si tengo cinco estados, voy a precisar tres flip-flops. O sea que tengo que contar cuál es el logaritmo en base 2 de la cantidad de estados y el techito de eso me da... la cantidad de flip-flops que voy a precisar. Una vez que tengo eso, tengo que incorporar la codificación. Paso 2. Paso 6. Tengo que incorporar la codificación de los estados, entrar y salir a la tabla de estados para obtener la tabla de transiciones y salidas.

## 01:25:53 – 01:30:54

¿Y qué puse yo en el 3? Ay, perdón. Este. Este es el 6. Tabla de transición y salida. Ya tengo que haber terminado esto y me falta el paso 4. Disculpenme. El paso 4, en realidad, que es lo otro que tengo que hacer, es... Determinar cantidad de bits y sistema de codificación para las entradas y salidas. Eso ya lo puse. Cantidad de bits y codificación.

Algo me salté. Modelo, deduzco, determino cantidad de bits. Determino número de flip flops. Ese está bien. Y luego incorporo la codificación. Lo que hice mal... es que este era 4 y este era 5. O sea, estos dos están cambiados. Primero digo cuántos flip-flops hay y después incorporo la tabla de transiciones y salidas. ¿Qué más me falta?

Seleccionar los flip-flops a usar. Seleccionar tipos de flip-flops a utilizar. Y esto de vuelta, en general van a ser D o JK. Esos son los que vamos a usar nosotros. Y a partir de la ecuación característica del flip-flop, tengo que convertir la tabla de transiciones y salidas en las tablas de verdad de acuerdo a la ecuación de los flip-flops. Porque los flip-flops tienen distintas ecuaciones. No sé si se acuerdan de eso, pero la ecuación del flip-flop tipo D... Q siguiente es igual a D. Era la ecuación más sencilla. Pero la ecuación del JK, el Q siguiente, este es en un flip-flop tipo D. Pero en un flip-flop tipo JK, el Q siguiente, o sea lo que voy a cargar, es igual a JK.

más, acá te echo Q. Tienen una ecuación distinta. Eso después se va a ver en un ejemplito cómo voy a tener que hacer para transformar. En el caso del flip-flop tipo D no tengo que hacer nada especial porque la ecuación es que Q siguiente es igual al D. O sea, lo que le entra en la entrada D es lo que se carga en el flip-flop. No hay mucha vuelta en ese caso. Así que, una vez que hice eso, paso la tabla de transiciones y aplico y aplico ecuaciones características de los flip-flops. Del tipo de flip-flop utilizado.

Una vez que hago eso, ahora sí lo único que tengo que hacer es minimizar esto. Minimizar. ¿Qué tengo que minimizar? Las salidas. que tenga y las funciones de transición. O sea, transición. Funciones. Minimizar. Funciones de salida y funciones de transición.

¿Cómo voy a minimizar esto? Esta es la parte que es combinatoria. Lo voy a hacer usando Carnot. Hay que usar algún método sistemático. El que vemos en este curso son los diagramas de Carnot. Así que voy a aplicar Carnot para minimizar la función de salida y la función de transición. Para el caso de la función... De transición, antes le tuve que haber aplicado las ecuaciones características del flip-flop para tener cuál es realmente la transición. Para poder cargar en la memoria en el flip-flop el estado, tengo que ver, en el caso del flip-flop tipo JK, tengo que saber cómo es que se comporta las dos entradas que tiene el free flop para poder cargarle el valor del próximo estado.

En el caso de un free flop tipo D, simplemente es lo que le estoy entrando a la entrada D, así que no tengo que hacer mucho. Y el último paso es dibujar el circuito. Tengo que dibujar el circuito.

## 01:30:54 – 01:35:56

O sea, al final de todo, para terminar todo, tengo que dibujar el circuito. Ahora... En el caso que vimos hoy para máquina de estado, esto hay que tenerlo bien en cuenta cuando apliquemos la metodología. Nosotros cuando vimos la máquina de estados, esa máquina simplemente se movía de acuerdo a cuál era la entrada que iba teniendo. Ahora, ¿qué pasa si yo quiero modelar un circuito secuencial en el cual la entrada puede ser que sea la misma pero la salida vaya variando? ¿Cómo hago para hacer eso? Porque como yo dibujé hoy la máquina de estados, eso no lo podía hacer. Porque ¿cuándo sé que tengo que cambiar la salida o no? Normalmente lo que se hace es agregarle un sincronismo al circuito.

Un sincronismo utilizando una señal de reloj. Todos saben lo que es una señal de reloj, ¿verdad? Porque vieron contadores, así que saben lo que es la señal de reloj. Lo que hago es sincronizar el sistema. O sea, la máquina de estados va a tener implícitamente una entrada especial, una señal de reloj que va a indicar en qué momento estoy evaluando la entrada para ver a qué lugar paso. O sea, solamente paso de un estado a otro cuando se genera un flanco ascendente en la señal de reloj que tenga ese circuito que voy a terminar armando. De esa manera, yo voy a poder trabajar con secuencias de entrada que... Pueden mantenerla para la misma... Puedo tener tres veces que sigan tres ceros y eso y escriba 101 o algo así.

O sea, lo que yo quiero es poder sincronizar el sistema. En ese caso se está evaluando la máquina de estados en el momento en el cual el flanco es ascendente. Ahí yo tengo que saber en qué estado estoy parado y cuál es la entrada en ese momento. Y eso es lo que en realidad es el momento en el cual se dispara la carga de los flip-flops. Porque los flip-flops tipo D y tipo JK también tienen una entrada de reloj activa por flanco. Por lo tanto, van a recargar la memoria y pasar al próximo estado cuando se genere ese flanco. Entonces ahora vamos a ver algún ejemplito.

Bien. El ejemplo más sencillo. ¿Puedo borrar todo esto? Sí. Para ver cómo aplicar la metodología. Vamos a suponer que quiero el ejemplito más sencillo. Quiero hacer un contador cíclico de 0 a 3. Caso bien sencillo. Ustedes eso en realidad ya lo vieron cómo construirlo, pero no con la metodología. Lo vieron cómo construir un contador viendo cómo se construyen los contadores, digamos, a mano, digamos, pero no utilizando la metodología. Ahora lo vamos a hacer aplicando la metodología.

Entonces, ese contador, ¿qué va a tener? Si quiero hacer un contador... de cero a tres cíclico. O sea, después del tres vuelve otra vez al cero. ¿Cuántos estados va a tener? ¿Cómo vamos a hacer esto? Lo primero que tengo que hacer es el primer paso de la metodología. Tengo que construir mi máquina de estados que modele el problema que quiero resolver. En este caso, voy a tener un estado de cero con qué entrada va a pasar al estado E1.

Todo esto se va moviendo a la velocidad del reloj. Recuerden que hay un reloj implícito que es el que me va indicando cuándo se va a generar una transición, en qué momento voy a censar las entradas y voy a generar salidas. Bien. Este caso es un caso particular, no tiene ninguna entrada. Porque no depende de nada, yo quiero contar cada vez que ocurra un flanco ascendente en el reloj de entrada de este circuito, quiero ir cambiando ese contador. Así que no tiene ninguna entrada, solo tiene salidas. En el primer caso supónganse que acá la salida es 0. Acá la salida es 1.

Acá la salida es 2. Y acá la salida es 3. Y no puse nada acá a la izquierda porque no tengo ninguna entrada en este circuito. ¿Qué es lo siguiente que tengo que hacer entonces?

## 01:35:56 – 01:40:58

Ahora tengo que armar las tablitas. Tengo que decir... Tengo que ver cuántos estados tengo. Vamos a seguir exactamente igual el... Bueno, reducimos la tabla de estados. Para cada estado, ¿cuál es el próximo estado? Así que, tengo para E0, en realidad entradas no tiene en este caso, ¿cuál es el siguiente estado? Este es... Para E0 va E1, para E1 va E2, para E2 va E3, y para E3 va E4. Ahí...

Ya tenemos la tabla de estados. ¿Cuáles son las salidas? Perdón, el 4 no es 0. ¿Cuáles son las salidas? Para E0, no importa la entrada, la salida es... No tiene entrada en realidad, la salida es 0. Acá dije que era 1, acá dije que es 2, acá dije que es 3. Con eso se dice el segundo paso. Cantidad de bits y sistema de codificación para entradas y las salidas. En este caso no tiene entradas, pero sí tiene salidas. ¿Cuántos bits preciso para representar todo este alfabeto?

Dos bits. ¿Y cuál es la codificación que le voy a dar? Preciso dos bits para codificar salidas. Y tengo que indicar Para el alfabeto, entrada, ¿cuál es la codificación? Después van a ver que eventualmente estos, algunos pasos se los van a saltear y directamente van a escribir la codificación en la propia máquina de estados. Pero en este caso, 0, ¿cuál sería la codificación en 2 bits más lógica? 0, 0.

1, 0, 1. 2, 1, 0. 3, 1, 1. Ahora tengo la codificación para las salidas. En este caso no tiene entradas. Cantidad de flip-flops que preciso para codificar todos los estados posibles del sistema. Tengo cuatro estados. Por lo tanto, preciso dos flip-flops. ¿Cierto? Y ahora tengo que ver cuál es la codificación que le voy a dar a cada uno de los estados.

Al estado cero. Acá lo elijo yo. Cualquiera de ustedes puede elegir la codificación que quiera. Pero parece ilógico ponerles así, ¿no? Codificar de esta manera los estados. Yo sé que voy a tener dos flip-flops. Y esta va a ser mi codificación de estados. Ahora, sí. Preciso dos bits porque tengo cuatro estados. Entonces, si te acordás, la memoria que yo preciso en total para poder saber en cuál de los cuatro estados estoy en un momento determinado es de dos bits.

Porque con dos bits puedo representar cuatro cosas distintas. Una para esta, una para esta, una para esta y una para esta. Una para cada una distinta. Entonces todo esto cierra bien porque yo acá usé, con dos flip-flops pude asignarle códigos distintos a cada uno de los estados. No puede pasar que dos estados tengan el mismo código. Porque si no serían el mismo estado. Lo puse porque yo lo elegí. Si quiero elijo cualquier otra codificación. Lo que pasa es que como a esta le llamé cero, ya le puse cero cero. Pero podía haber elegido otra. Y ojo que a veces, dependiendo de cómo elige esto, después la minimización de Carnot puede quedar más o menos linda.

Así que a veces es bueno mirar un poquito el ojo para ver cuál codificación usar. Por ahora no nos interesa, elijo cualquiera. En particular elegí esta. Que parece la más sensata porque justo en los subíndices les había puesto el cero, el uno, el dos y el tres. Ahora tengo que incorporar estas codificaciones a las entradas y salidas de la tabla de estados. Tengo que incorporar esto, el próximo estado, que es el siguiente, y la salida.

Entonces, cuando estoy en el cero, me voy a pasar a E1. Por lo tanto, la salida siguiente, ¿cuál va a ser? 0, 1. ¿Sí? Tengo dos flip-flops, los voy a poner Q1 y Q0, los voy a nombrar. Dos flip-flops, Q1 y Q0, a uno de ellos...

## 01:41:01 – 01:46:03

¿Cuándo estoy? Cuando estoy en E0... El siguiente estado era E1, que es 0, 1. Cuando estoy en E1, que el estado es 0, 1, ¿a dónde voy? A 1, 0. Cuando estoy en E2, que el estado es 1, 0, ¿a dónde voy? A 1, 1. Cuando estoy en E3, que el estado es 1, 1, ¿a dónde voy? A 0, 0. ¿Cuáles son las salidas en cada caso? Había dicho que en este caso la salida era cero y según mi codificación tengo dos bits de salida, ese uno y ese cero.

Dos bits de salida. Cuando la salida es cero entonces acá es cero cero. Cuando la salida es uno miro mi codificación y yo le asigné cero uno. Cuando es dos miro mi codificación y es uno cero. Y cuando es tres miro mi codificación y es uno uno. Entonces ahora ya tengo todo hecho como para poder, casi casi poder empezar a minimizar. Me está faltando elegir los flip flops. Normalmente en un problema nosotros ya le vamos a decir qué tipo de flip flop cuentan. Si no, pueden elegirlos ustedes.

En este caso vamos a suponer que vamos a usar flip flop tipo D. Así que al aplicar las ecuaciones características... que viene a ser tratar de ver qué es lo que tengo que poner en cada uno de los flip-flops. De hecho, la ecuación característica del flip-flop es que es igual el Q igual a D. Por lo tanto, queda como está. Esta es la ecuación característica. Si nos da el tiempo, hacemos un ejemplito. Después van a tener unos cuantos en los cuales hacen con JK, que ahí van a tener que aplicar un cambiazo extra para poder, recién ahí, poder minimizar.

Entonces ahora lo que tengo que hacer es minimizar esto. ¿Qué tengo que minimizar? Tengo que minimizar Q1, Q0, S1 y S0. Y para eso tengo que hacer Carnot. Carnot de cuántas entradas. En este caso son... Carnot de dos entradas. Así que lo que yo tengo es... Carnot de dos entradas no tiene mucho sentido. Pero bueno.

Tengo... Para la ecuación de Q1. No tengo ninguna entrada. Y tengo 0, 1, 0, 1... Cuando estoy en 0,0 estoy calculando Q1. Cuando estoy en 0,0, ¿a dónde voy? Voy a 0,1, por lo tanto Q1 es 0. Este acá es... Vamos a ponerle a este Q1 y a este Q0. Así que cuando estoy en 0,0 la salida es 0. Estoy mirando esta tablita. Cuando estoy en 0, 1, 0, 1, la salida es 1. Cuando estoy en 1, 0, la salida es 1.

Y cuando estoy en 1, 1, la salida es 0. En realidad estos carnos no puedo minimizar mucho porque solo tengo estos dos términos. Así que esto es... Q1, techo, Q0, más Q1, Q0, techo. Esto de hecho sería un XOR, pero no da XOR, es Carnot, así que no minimizamos más que esto. Llegamos a esto. Mínimo en dos niveles. Ahora tengo que hacer lo mismo para Q1. Para Q0, perdón.

Así que tengo 0, 1, 0, 1, Q1, Q0... Y vuelvo a mirar la tablita, pero ahora veo que de 0, 0 voy a 0, 1. Así que acá va un 1. De 0, 1 voy a 1, 0. Así que pongo un 0. Sí. No, esto es el próximo Q. En realidad este es el Q1 siguiente, si querés. Es el próximo estado. Estoy calculando el próximo estado a partir del estado anterior.

## 01:46:04 – 01:51:01

El estado actual. Quiero calcular a partir del estado actual cuál va a ser el estado siguiente. Eso fue lo que yo hice acá. Dije, cuando yo estoy en E0, que se codificaba como 0,0, voy a pasar a 0,1. Por lo tanto, el flip-flop Q1 tenía un 0 acá y mantuvo el 0. Y el Q0 tenía un 0 y pasó a valer 1. Y eso es lo que estoy escribiendo. Ahora tengo 1, me quedan 2 más. 1, 0. Paso a... De 1, 0 paso a 1, 1.

Así que de 1, 0 paso a 1, 1. Y de 1, 1 paso a 0, 0. Entonces en este caso, bueno, sí pude minimizar un poquito. Es este. Así que me queda que Q0, el siguiente Q0, lo que estoy calculando es a dónde voy a ir. Esto es igual a Q0 techo. ¿Bien? ¿Qué más tengo que hacer? Calcular para la salida. O sea que tengo que en teoría hacer dos carnos más. Q1, Q0, 0, 1, 0, 1.

Para S1. Cuando estoy en el estado 0, la salida es 0. Cuando estoy en el estado 0, 1, la salida para el pozo también es 0. Cuando estoy en 1, 0, S1 vale 1 y en el otro también vale 1. ¿Sí? Así que ustedes esto ya lo ven que en realidad... S1 ¿a qué es igual? a Q1 y va a quedar muy similar Q0, Q1 cuando vea la de la de S0 cuando E0 fíjense que en realidad ya se ve que la salida es igual a la entrada en este caso Porque estoy mostrando, en realidad estoy indicando en qué estado estoy.

O sea, la salida de este circuito es en qué estado estoy. Gracias a que elegí esta codificación para los estados, la borré, pero la codificación de estados que había elegido, gracias a que elegí esa codificación de estados, que justo era igual a la codificación que me servía para la salida, me van a quedar que es la identidad. Porque ahora... ese 0 en 0,0 vale 0 en 0,1 vale 1 en 1,0 vale 0 y en 1,1 vale 1 y esto es igual a U0 si yo hubiese elegido una codificación distinta para los estados no me iba a quedar tan sencillo esto una vez que usted, aparte acá eran igual eran carnos muy chiquitos pero cuando tengan carnos de más variables y se dan cuenta que una salida es igual al valor de alguna de los estados, digamos, directamente ya lo pueden decir.

Esto es igual a esto y punto. O si ven que hay dos salidas que son equivalentes, ya calculé para Q0 y esa es igual a la de S0, no tengo que volver a hacer el Carnot otra vez porque es el mismo. O sea, dicen esto es igual a esto porque tienen la misma tabla de la verdad y por lo tanto son el mismo. Entonces, para terminar, ¿qué es lo único que me falta hacer? El circuito. Entonces, el circuito en este caso, ¿qué precisa? Precisa dos flip-flops. Porque precisaba dos flip-flops para tener el estado. Entonces, ¿qué es lo que le tiene que entrar?

Este le voy a llamar, este es Q1 y este Q0 le voy a poner. Entonces, en Q1 lo que tiene que llegar es... Unor de dos AND, según lo que veo ahí. Y el AND es el de Q1 negado. A ver si le pongo la pelotita. Y Q0. Más Q1 negado. Y Q0 negado. Bien. Para Q0, la ecuación que había llegado era que Q0 es igual a Q0 techo.

Así que acá simplemente pongo un NOT.

## 01:51:06 – 01:56:05

Y esto mantiene toda la función de transición. Porque tiene la memoria que mantiene el estado, más la lógica combinatoria que indica cuál es el próximo estado. Cómo cargar el próximo estado. Estos flip-flops, todos tienen un reloj. Una entrada de reloj. Y ahora tengo que además calcular las salidas. Pero yo dije que las salidas S0 era Q0. Así que este es S0 y S1 era Q1. ¿Terminó acá el circuito?

Casi, casi. Les falta un detalle nomás. ¿Se acuerdan que en una máquina de estados había un S0 chiquito que yo dije que era el estado inicial? Tengo que poner un estado inicial en todos estos circuitos secuenciales. Porque si no, cuando yo prendo el circuito, lo energizo y le doy corriente y arranca el circuito, los flip-flops en realidad no sé qué valores van a tener. Entonces potencialmente empieza en cualquier lado mi máquina de estados. Mi circuito secuencial empezaría en cualquier estado. Y van a ver qué puede pasar de que pase a un estado que realmente no existe. En este caso no, porque de las cuatro combinaciones posibles que puede haber con dos flip-flops, todas están asociados a un estado.

Pero luego van a ver de qué tal vez hay combinaciones que pueda generar con el flip-flop que no tienen ningún estado asociado. Entonces, en ese caso, sería complicado si yo enciendo el circuito y justo empieza ahí. Entonces, lo que tengo que hacer es agregar una línea de reset. Bien. Una línea de reset. Y esta línea yo quiero que sea un reset asincrónico. O sea, en cualquier momento no va a depender del reloj del sistema, sino que cuando yo ponga en uno reset, el circuito se vaya al estado inicial. ¿Cuál es el estado inicial de este circuito? En realidad yo no dije cuál era, pero vamos a suponer que es E0.

Parece razonable por decir algo. Así que, si el circuito su estado inicial es E0, tengo que ver cuál era la codificación para E0, que es 00. Entonces tengo que hacer que cuando reset vale 1, los flip flops queden cargados con 0. Para eso voy a usar las entradas extra que tienen los flip flops. ¿Se acuerdan? CLRN y PRN. Lo vieron eso, ¿verdad? Acá hay una cosita con una pelotita que se llama CLRN y acá una que se llama PRN. Estas dos no es obligatorio usarlas, conectarlas a nada, pero sí las puedo conectar si las preciso.

Y en este caso las quiero conectar. Lo que quiero hacer es que cuando el reset vale 1, el flip-flop... CRST quede en cero. ¿Por qué tiene este NOT? Porque si vieron esto, el CLRN y el PRN, si lo vieron, tenía una pelotita acá que indica que trabaja con lógica negada. Que quiere decir que cuando le llega un cero, la entrada CLRN hace que el feedflop quede cargado con cero en ese momento. Y si le llega un 1, lo deja como está. Funciona como funcionaría el flip-flop normalmente. Entonces cuando reset vale 0, este NOT lo pone en 1 y por lo tanto es como que no hubiera hecho nada.

Dejo funcionar el circuito como viene. Cuando reset vale 1, este NOT lo pone en 0 y cuando le llega un 0 acá, el circuito se resetea y queda con 0-0 los flip-flops. Pero si quiero puedo resetearlo en otro estado inicial que no sea 00. Si por ejemplo quisiera iniciarlo en el 01, lo que tendría que hacer es, en vez de conectarlo, el Q0, en vez de conectarlo a esta patita, lo hubiera conectado a esta de acá, que es la de preset. Y en ese caso, cuando viene un 0 por acá... el flip-flop queda cargado con uno. Entonces siempre tengo un reset que me deja el circuito en un estado consistente desde donde ahí en adelante puedo arrancar y funcionar.

Bien, entonces... ¿Qué es lo siguiente que vamos a ver? Esto lo puedo borrar. Vamos a ver un caso en el cual efectivamente tenga una entrada. Así hacemos algo más útil.

## 01:56:27 – 02:01:29

Supónganse que lo que yo quiero ahora es reconocer una secuencia de entrada parecida a lo que habíamos visto hoy cuando vimos máquinas de estado que yo les mostraba que estaba reconociendo si la entrada anterior era igual a la que venía. Ahora en realidad lo que quiero es reconocer el problema. Reconocer es 011... 0, 1, 1. Quiero reconocer estas secuencias. O sea, me va a ir llegando una secuencia de entradas. El alfabeto va a ser 0 y 1. Y quiero alargar sí cuando la entrada pasada, lo último que reconocí es esta secuencia.

Entonces, lo primero que te voy a hacer de vuelta es la máquina de estados que hace esto. Entonces, ¿cómo hago esa máquina de estados? arranco en algún estado inicial. Siempre tengo que tener las dos opciones. Si llega a un cero, ¿a dónde voy? Al mismo estado. Y la salida es no. No reconocí. Si llega un uno, vamos a darle nombre, vino uno.

Si llega un 1, entonces yo sé que estoy en el estado en el cual vino 1 y la salida sigue siendo no. Si ahora llega un 0, ¿a dónde me tendría que ir? Para acá de vuelta. Con un no. Si llega un 1, ¿qué hago? Me voy a otro estado que se llame vino 1, 1. Ojo, no tomen mucho. Y la salida es no. Si llega un cero ahora. Perdón, estoy acá, si ya puse los dos casos.

Siempre en todos los estados tengo que poner todas las opciones posibles de salida y a dónde voy. Eso es importante. No puedo dejar alguna sin saber qué va a pasar. Porque si no, no sería determinista. Quedaría determinado por el azar. Estando en este estado, si llega un cero, a dónde voy. a 1 que me diga vino 1, 1, 0. Si llega a un 1, acá, voy a vino 1, porque... No, perdón, me quedo en vino 1, 1.

Porque lo último que vino, si miro la secuencia hacia atrás, siguió viniendo 1, 1. Entonces me quedo acá. Con un 1, me quedo en vino 1-1, porque yo venía de estar en 1, ya tenía dos 1s, tres 1s, incluye a dos 1s. Así que me quedo en este estado. Es importantísimo modelar bien la máquina de estado, porque si le erran en el modelado, van a ser un circuito que no está representando la realidad que quieren modelar. Entonces tienen que tener bien presente la máquina de estado que sea correcta. Cuando estoy acá, si viene un 0... ¿A dónde me voy?

Sí. ¿Cómo? No, pensé que alguien había hecho una punta. Acá me voy, acá hay cero, ¿no? Porque si vino otro cero más, estoy en 1, 1, 0, 0. Claramente no reconoce esto. Tengo que arrancar de vuelta a reconocer el primer uno. Por lo tanto, acá, con un cero, me vuelvo al estado inicial a que estoy esperando el primer cero, el primer uno. Si viene un 1, me voy a otro estado por acá, que sea vino 1, 1, 0, 1. Si acá viene un 0, me voy a 0, porque de vuelta tengo que arrancar con la secuencia porque no va a ser...

Sí. No, ¿por qué digo que no vuelvo a la estabilidad? Digo que me quedo acá. Porque yo lo que quiero reconocer es si lo último que procesé es, quiero sacar una S cuando haya reconocido 1, 1, 0, 1, 1. Entonces, si a mí me viene esto, yo reconocí acá eso. Entonces, por eso me quedo ahí parado. La N es de que no reconocí. Si le puse n, estoy poniendo toda n de que no reconocí 1, 1, 0, 1, 1. Entonces, ahora de acá, si me viene un 0, tengo que arrancar de vuelta.

## 02:01:29 – 02:06:29

Así que no reconocí y tengo que arrancar de vuelta porque la secuencia 1, 1, 0, 1, 0, tengo que volver a arrancar con 1, 1. Si viene un 1, ahí reconocí la secuencia porque estaba en 1, 1, 0, 1 y pasé a estar en 1, 1, 0, 1, 1. Así que ahí la salida sé que va a ser S. Ahora la pregunta es, ¿a qué estado me voy? Si me voy al estado inicial, para intentar encontrar otra vez la secuencia, supóngase que estaba así. Si estoy acá, cuando procesé 1, 1, 0, 1, 1, voy a dar una S. Cuando procesé este, acá voy a alargar S. Ahora, ¿qué pasa si ahora viene 0, 1, 1? Si es lo siguiente.

Acá, ¿quiero sacar otra S porque acá de vuelta reconocí 1, 1, 0, 1 o no? Bueno, eso va a depender del problema de lo que quiera hacer. Acá voy a suponer como que sí quiero eso. O sea que quiero reconocer estos últimos dos, se pueden solapar con los siguientes unos, como si ya hubiera procesado los primeros 2, 1, 1 de la siguiente secuencia que reconozco. Entonces me voy a quedar acá. No, acá no. Perdón, perdón, perdón, perdón. Acá no. Me voy a 1-1. Ahora sí.

No, 1-1-0-1 y viene un 1, es 1-1-0-1-1. No sé quién preguntó. ¿Se entendió? Estoy en... Fijate que arranco acá. Vamos a ver que justo viene la secuencia que quiero. 1, 1, 0, 1, 1 y en este 1 ya estoy sacando la S. En la transición indico la salida porque es una máquina de Millie. ¿Bien? Bueno, entonces ahora... Estoy acá, ya estoy en posición. Voy a hacerlo ahora más resumido, sin hacer todos los pasos uno por uno. Y simplemente, sí voy a poner cuáles son las codificaciones que voy a elegir.

Ya sé cuántos flip flops voy a usar. Tengo uno, dos, tres, cuatro, cinco estados. ¿Cuántos flip flops preciso? Tres flip flops. Muy bien. ¿Qué codificación le voy a dar? La elijo yo, pero por ejemplo voy a elegir... Voy a tener tres flip-flops. La codificación va a ser el 0, 0, 0, 0. Vino 1, 0, 0, 1. Vino 1, 1, 0, 1, 0. Vino 1, 1, 0.

A ese le voy a llamar 0, 1, 1. Al vino 1, 1, 0, 1. Me faltó 1, ¿no? A ver... vino 1, vino 1, 1, vino 1, 1, 0, vino 1, 1, 0, 1, ese es 1, 0, 0, 1, 2, 3, 4, 5, perfecto, 5 está. Bien, voy a hacer esta codificación porque, solo porque se me antojó. Y para complicarlo un poco, ya de prefijo les digo que voy a usar FreeFlop JK. No voy a usar FreeFlop tipo D porque solo tengo JK para resolver este problema. Supónganse que ese es el tema. Entonces ahora lo que tengo que hacer es escribir la máquina de estas estados como las transiciones que tengan.

Para la entrada era muy sencilla, solo preciso un bit, es 0 o 1. Y para las salidas también, a la N 0. Le voy a asignar 0 y a la S le asigno 1, es lo más sencillo. Y la entrada ya era 0, 1, así que ya está todo codificado de esta manera. Entonces, cuando yo tengo este, voy a llamarle E2, E1, E0. Así que ahora acá hago E2, E1, E0, E1. Las salidas que yo... El siguiente estado, perdón.

El siguiente. E2 siguiente. E1 siguiente. El estado 0 siguiente. Y la salida es una salida S. Escribo esto de vuelta. 0, 0, 0, 0, 0, 1. 0, 1, 0, 0, 1, 1. 1, 0, 0. De E0, 0, 0 voy a vino 1. 0, 0, 1.

Perdón, tengo que poner la entrada. Me había olvidado de poner la entrada. Y me conviene ponerlas así. 0, 0, 1, 0. 0, 0, 1, 1. 0, 1, 0, 0.

## 02:06:30 – 02:11:34

0, 1, 0, 1. 0, 1, 1, 0. 1, 2, 3, 0, 1, 1, 1, 4, 1, 0, 0, 0, 1, 0, 0, 1. Tengo todas las combinaciones de estados y entradas posibles. Sí. Sí, sí, perdón. Entonces, acá con 0 dije que me quedaba donde estaba. Y la salida era 0 porque era no. Con 1 pasaba al siguiente estado, así que voy a 0, 0, 1 y la salida también es no. Con este, con un 0, volví al estado inicial. Y la salida es un 0.

Con un 1 voy al siguiente estado, así que voy a 0, 1, 0, 0. Si me llega un 0 acá... ¿A dónde voy? Estoy en 0, 1, 0, 0. Perdón, estoy en 0, 1, 0, que es en B, 1, 1. Si en B, 1, 1 llega a un 0, dije que me iba al siguiente. Así que voy al 0, 1, 1, 0. Y si venía un 1, me volvía a quedar donde estaba. Así que 0, 1, 0, 0. Si estoy ahora en 1, 1, que es en vino 1, 1, 0, y me llega un 0, volvía a E0. Así que 0, 0, 0, 0.

Y si llegaba un 1, iba a el siguiente estado, que era vino 1, 1, 0, 1. Vino 1, 1, 0, 1 es 1, 0, 0, 0. Estando en 1, 0, 0, 0, si llega un 0, me iba para E0. Así que me voy a 0, 0, 0, 0 y si estaba en 1 me volvía a vino 1, 1 que es 0, 1, 0. Y la salida es 1. Bien, ahí completé la tabla esta. En realidad no la completé, ¿qué me falta? Si bien puse todas las combinaciones de estados posibles y las transiciones, los flip-flops, en realidad, que van a estar asociados al estado, pueden tomar más valores. Pueden tomar el valor 1, 0, 1, 1, 1, 0, 1, 1, 1.

¿Qué hago con esos valores? Lo que hago es que yo nunca voy a llegar a ese estado. Por lo tanto, suponiendo que estuviese en ese estado, puedo ir a cualquier lado. Y la salida puede ser cualquier cosa, porque en realidad nunca voy a llegar ahí. Y eso le voy a sacar jugo a eso. O sea que en realidad esta tabla, para terminar, tengo que poner 1, 0, 1, 0 y todas las demás combinaciones que me faltaron. En ese caso, para todas esas combinaciones que no las puse ahí, que me faltaron, el siguiente estado no me interesa cuál es. Le pongo una X, que se llama don't care. Y la salida tampoco me importa cuál sea. Le pongo una X que es don't care.

La gracia de eso es que cuando minimice, esas X yo las voy a agrupar si quiero. Y si no quiero, no las agrupo. las voy a agrupar cuando las precise para formar un término más grande. En este caso, tengo varios estados de los b-flops que no se pueden alcanzar y por lo tanto, a partir de ese estado, la salida puede ser cualquiera. Y por eso pongo X. ¿Se entiende? Entonces... Muy bien. Ahora supónganse que quiero... Como voy a usar flip-flop JK, voy a precisar saber la ecuación del flip-flop JK. Yo hoy le escribí cuál era la ecuación del flip-flop JK, que era Q siguiente es igual a JQ techo más K techo Q.

Porque ustedes recuerdan que un flip-flop JK... además de la señal de reloj, tiene una entrada J y una entrada K. Y depende, para meterle un valor adentro del reflop, tengo que ver qué combinación poner acá. ¿Se acuerdan? 0, 0 mantiene, 1, 0 pone, no sé qué, 1, 1 invierte el valor. Entonces para eso me sirve acordarme de cuál era, más allá de que tengo esta ecuación, de cuál es en la tablita. O sea que si tengo J y K, si tengo 0, 0, 0, 1, 1, 0, 1, 1, el Q siguiente...

## 02:11:35 – 02:16:35

cuando tengo 0, 0 el Q siguiente es Q cuando tengo 0, 1 es 0 cuando tengo 1, 0 es 1 y cuando tengo 1, 1 es Q techo esa era la ecuación del JK pero voy un paso más y digo en realidad para cuando pase la tablita me va a servir esta otra que es la que dice cuando tengo Q JK cuando Q vale 0 Y acá tengo 0 y cualquier cosa en la K, el Q siguiente es 0. Cuando tengo 0, 1. El Q siguiente es 1. Cuando tengo 1, 0. Perdón. Cuando tengo 1, perdón, 1X1, el Q siguiente es 0.

Y cuando tengo 1X0, el Q siguiente es 1. ¿Sí? Vean esto. Si yo mi Q actual, el valor de flip-flop es 0, si yo miro esta tablita y yo quiero que el siguiente valor de Q siga siendo 0, tengo dos opciones. O mantengo J y K los dos en 0, o... Dejo j en 0 y k le pongo 1. Por lo tanto me vale cualquiera de los dos valores de k para que q siga valiendo 0. Y eso es lo que se ve acá. Cuando q vale a 0 y lo que yo quiero es que q ahora pase a valer 1, me sirven también dos combinaciones.

O 1, 1 que le da vuelta el valor a q, que pasa de tener 0 a 1. O 1, 0, que lo pone en 1. Por lo tanto, 1, X me sirve para que el próximo Q sea 1. Y lo mismo para las otras dos combinaciones. ¿Lo ven eso? Entonces, ¿por qué voy a hacer eso? Porque ahora que yo tengo cuál es el siguiente estado, ahora sí aplico las ecuaciones, esas que tengo ahí, para ver qué tengo que poner en las entradas de los flip-flops para que se cargue el próximo estado. Entonces, en realidad voy a tener... Un J2K2, J1K1 y J0K0.

O sea, voy a tener... Por cada flip-flop, dos ecuaciones voy a tener que minimizar. ¿Por qué? Porque el flip-flop JK tiene dos entradas. Entonces, si yo estaba en 0... Y voy a 0, miro la tablita esta y sé que de 0 a 0 es 0x. Cuando estaba en 0, todas estas son todas ceros. Así que 0x, 0x, 0x. Acá sigo yendo todo de 0 a x. 0x. Acá también 0x.

Acá pasa de 0 a 1. De 0 a 1, si yo miro aquella tablita, me sirve 1x. Entonces pongo 1x. ¿Lo ven? Ahora estoy de 1 a 0. De 1 a 0, de aquella tablita, la que me sirve es X1. Y de 1 a 0, la que me sirve es de 1 a 0, X1. Ahora ya era la que yo había puesto. Y estas, obviamente, se mantienen con X. Si era X acá, acá son 2X.

Y de ahí para abajo las demás todas X. ¿Lo ven eso? Tengo que hacer lo mismo para J1K1 y J0K0. Porque ahora cada flip-flop necesito resolver dos ecuaciones. Entonces ahora vamos a ver cómo resuelvo una de ellas. La ecuación para un flip-flop. Voy a borrar esto. Para la cual en realidad tengo que resolver dos ecuaciones. O sea, dos minimizaciones de Carnot tengo que hacer. Para... J2. Voy a hallar J2.

Ahora el Carnot, ¿cuántas entradas tiene? Tiene 4 entradas, porque tiene E2, E1, E0 y E, que era la entrada de entrada. Entonces pongo E2, E1, E0, E. Y acá 0, 0, 0, 1, 1, 1, 1, 0. 0, 0, 0, 1, 1, 1, 1, 0. Esto es el Carnot de toda la vida.

## 02:16:36 – 02:21:38

Solo que ahora van a ver cómo van a empezar a jugar todas las cruces que vimos. Ahora simplemente tengo que pasar esa tablita. Estoy calculando la de J2. Así que si miro, en realidad veo que tiene todos ceros. 0, 0... 0, 2, 3, 4 ceros. 5, 6, 7, 8. 5, 6, 7 y este es un 1. Y luego tengo cruz en 0, 1, 1, 1.

en 0, 1, no, en 1, 0, 0, 0, 1, 0, 0, 0, ya tengo una cruz, 1, 0, 0, 1, también tenía una cruz, y todo el resto, fue lo que dije hoy, son todas donkers, porque de ahí para abajo son cosas que nunca puedo llegar en teoría, así que pongo cruces. Bueno, entonces, ¿cómo minimizo esto?, Esta, ¿qué me conviene hacer? Tengo este 1. En realidad me conviene agruparlo con esta X. Y está, no tengo nada más. Aproveché esa X para agrupar porque me servía. Entonces la ecuación de J2 quedó en E1, E0, E.

Bien. Bien. Ahora, pero vean una cosa, justo para este lado me quedaron muchos ceros. Pero vean que del otro lado, miren lo que pasó. Está lleno de X. Porque cuando utilizo los libros JK, siempre una de las dos ecuaciones, o J o K, una de las dos tiene un valor y la otra tiene un donker. Entonces en ese caso lo aprovecho. Y si ustedes miran ahí, en realidad me quedó... Voy a borrar los ceros y ahora estoy calculando J1. Y lo que tengo son...

Un 1 en 1, 0, 0, 0 y un 1 en 1, perdón, acá, un 1, solo este 1 tengo, que es en 0, 1, 1, 0. Así que en 0, 1, 1, 0, tengo un 1. Y en todo lo demás, tengo donkers. ¿Sí? Bueno, ¿cómo minimizo esto? A ver, sí, capaz que me falta un 1. Sí, K2 de R. Puse acá, mezclé. Es un 1 acá, era en 1, 0, 0, 0 y en 1, 0, 0, 1. Es en 1, 0, 0, 0. Perdón, agarré el equivocado.

Y en 1, 0, 0, 1. Estos dos son los que tienen 1. Y los demás tienen todos donker. Igual la minimización en este caso no va a cambiar. ¿Qué da esto? ¿Qué es todo? 1. O sea que K2... Es igual a 1. Ahora estoy viendo, perdón, esto era K2. ¿Sí? Tengo que hacer lo mismo para J1, K1, J0 y K0.

Minimizar todas esas. Y además tengo que minimizar S. ¿Sí? No vamos a hacerlo, obviamente, pero lo que sí le voy a decir es que para este flip-flop particular, que es el único que vimos, que era E2... Tiene entonces J y K, y por acá una señal de reloj. K2 es 1, así que acá simplemente le conecto BCC, que es 1. Y J2 quedó acá, en teoría voy a tener un flip-flop para E1 y un flip-flop para E0. Y el J2 quedó como el AND de E1.

E0 y E que es la entrada. La señal de reloj sigue siendo la señal de reloj. Y de vuelta, en este... Digo, no vamos a las ecuaciones de los otros, pero las podría hacer y la ecuación de la salida también sería análoga a lo que hicimos. También en este caso, también tengo que aplicarle... Ahora con mayor... Es más claro de que tengo que aplicarle un reset a esto. Tiene que tener una señal de reset porque donde... Cuando yo prenda el circuito, no arranque los flip-flops en alguno de estos estados,

## 02:21:38 – 02:26:39

arranque en alguno de los que están acá abajo, que yo no los había considerado y les puse don't care, ahí el circuito se va a comportar dependiendo de cómo haya minimizado mis ecuaciones. Puede hacer cualquier cosa. Por lo tanto, tengo que resetearlo en algún lugar adecuado. Por ejemplo, en este caso, lugar adecuado, ya borré la máquina de estados original, pero era E0. Así que acá tengo el CLRN, por lo tanto... a todos estos lift-flops, les voy a conectar con un nota acá el reset. Entonces cuando reseteo el circuito, el estado de esta máquina va a quedar toda en cero.

¿Lo ven? Obviamente con j acá tengo que hacer el doble de ecuaciones. Porque tengo que hacer una para... La doble ecuación es para los estados. Una para cada J y una para cada K. Pero son minimizaciones generalmente mucho más sencillas. Y para la salida sigue siendo el carno de siempre. Y lo otro antes de terminar, aunque en este caso, acá vimos un ejemplo en el cual reconociamos una secuencia. Las máquinas, un circuito de secuencia, generalmente lo que hace es procesa una entrada y genera una salida. Nosotros en este curso, de hecho, lo podemos utilizar, toda esta metodología, para representar cualquier realidad que se pueda representar como una máquina de estados.

En las notas hay un ejemplito de un ascensor. Y si van a los exámenes, hay 20.000 ejemplos en el cual lo que nosotros les presentamos es una realidad. que se puede representar o modelar como una máquina de estados finita, o sea, con cantidad de estados acotada. Y, por lo tanto, le podemos aplicar la metodología y a partir de ella construir el circuito que modela esa realidad. Bien. Para que... No nos quedemos con la idea que las máquinas de estado y por tanto las circuitas secuenciales solamente sirven para reconocer secuencias.

Vamos a hacer algo que se escape totalmente de eso. Vamos a hacer el control de un ascensor. Vamos a hacer una versión, por supuesto, muy simplificada, un modelo muy reducido de lo que es un ascensor y su sistema de control. Vamos a considerar un ascensor de tres pisos nada más, o sea, un ascensor que atiende planta baja, primer piso, segundo piso. Vamos a no incluir en el modelo todo el asunto... del freno del motor y cómo frena y cómo se detiene y todas esas cosas que no nos van a interesar vamos a un ascensor que solamente tiene botonera interior o sea no vamos a modelizar las botoneras de los pisos solamente me importa lo que hay adentro la botonera de adentro y entonces básicamente vamos a considerar un ascensor que va a tener como entrada El botón que aprieta el usuario cuando ingresa el ascensor.

Que el botón va a ser el botón de planta baja. El botón de primero y el botón de segundo. Estas son las entradas. Y las salidas van a ser el motor y el sentido. Entonces, nosotros queremos decir, una vez que el ascensor por ahora mágicamente se detuvo en un piso, abrió las puertas, ingresó la persona, apretó un botón, tengo que decir, con un circuito secuencial, tengo que decir si el motor se enciende o no y si sube o si baja. O sea, el motor, los valores posibles son on y off y el sentido es sube o baja.

Ese es el modelo, un modelo muy simplificado. El motor va a subir hasta el siguiente piso que le corresponda.

## 02:26:40 – 02:31:41

Nuevamente, ahí hay magia. Digo, no tengo ningún problema. Si ustedes después quieren hacerlo con todo chiche, no me opongo. Pueden ejemplificarlo. Se complica un poquito más. Tenemos algunos estados más. Le va a llevar un tiempito. Bueno, entonces... ¿Cómo les parece a ustedes hacer un diagrama de estados que modele este sistema? Exacto. Lo más directo en este caso es modelar que los estados sean los pisos.

y tener tres estados el estado planta baja el estado primero y el estado segundo entonces ahora vamos a analizar qué pasa en función del botón que se apriete estando en cada uno de los estados. Si estoy en planta baja y me apretan el botón de planta baja, ¿qué tengo que hacer? Me tengo que quedar en planta baja. O sea, tengo que hacer esto, una transición al mismo estado. O sea, si la entrada es planta baja, ¿saldré con qué salidas? Off, motor apagado.

Off. Y... No importa, efectivamente. El sentido, si el motor está apagado, no importa si sube o si baja. Es lo mismo. ¿No? Si estoy en vanta baja y me apretan el 1, el primero. Y voy ahí al estado primero. Esto es porque la entrada fue primero, la salida es... ON, el motor tiene que estar encendido y el sentido es sube. Y si estando en planta baja me apretan el segundo, ¿qué sucede? Voy al segundo con ON y sube.

Acá está la simplificación del modelo. Obviamente para ir al segundo tengo que pasar por el primero. Pero como no voy a parar en el primero, porque me apretaron en segundo, voy directo al segundo. Bien. Fíjense que ya revisé Del estado planta baja, ya analicé las tres entradas posibles. Planta baja, primero y segundo. Y ya dije qué pasaba en cada uno de esos casos. Vamos ahora a revisar lo mismo para el estado primero. Para el estado primero, puede suceder que me aprieten planta baja. ¿Qué hace?

Baja a planta baja. Con planta baja, motor on, baja. Si estando en primero me apretan primero, me quedo en el mismo estado con el motor OFF y el sentido no me preocupa. Si en cambio me apretan en el segundo, voy al segundo con motor ON y sube. Y finalmente, ya revisé los tres casos del primero, me faltan revisar los casos del segundo. Estando en segundo, me apretan planta baja, voy a planta baja con ON y baja. Si me apretan primero, voy a primero con ON y baja.

Y si me apretan en segundo, me quedo en el segundo con OFF y X. ¿Ok? Es un diagrama sencillo, bueno, porque el modelo claramente está muy simplificado, ¿no? O sea, le sacamos todas las cosas que complican. Pero ya igual nos va a permitir hacer algunas cosas complementarias de las que vimos para el ejemplo anterior. Según la metodología, este es el primer paso, diagrama de estados. ¿Cuál es el siguiente paso?

## 02:31:41 – 02:36:44

Convertir esto en la tabla de estados. Entonces, estado... entrada próximo estado salida salidas en este caso bien estado planta baja tengo entrada planta baja primero y segundo Próximo estado, planta baja, planta baja, planta baja. Planta baja primero, primero. Planta baja segundo, segundo. Salidas.

Off. X. On. Sube. On. Sube. Estado primero. Planta baja. Primero. segundo esto es planta baja esto es primero esto es segundo on baja off x y on sube en segundo De vuelta, entradas planta baja, primero y segundo.

Planta baja, primero y segundo. Esto es ON baja, ON baja y OFF X. Bueno, siguiente paso, codificar estado, entradas y salidas. Bueno, por suerte mi nomenclatura hizo coincidir estados y entradas, ¿no? O sea, con lo cual codifico una sola vez. Planta baja, ¿qué le ponen? 00 por decir algo al primero le ponemos 01 y al segundo le ponemos 10 al off le ponemos 0 al on le ponemos 1 al baja le ponemos 0 al sube le ponemos 1 ya tengo codificación de entradas y estados que es la misma y las salidas entonces puedo convertir la tabla de transiciones la tabla de estados en tabla de transiciones y esto resulta así Estado, entrada, próximo estado, salidas.

O si quieren vamos a poner ya motor y sentido. Esto da 0, 0, 0, 0. 0, 0, 0, 1. 0, 0, 1, 0. 1, perdón, 0, 1. 0, 1, 0, 0. 0, 1, 0, 1. 0, 1, 1, 0 y 1, 0, 0, 0, 1, 0, 0, 1

## 02:36:44 – 02:41:49

y 1, 0, 1, 0. Y aquí próximo estado es 00, 01, 10, 00, 01, 10, 00, 01, 10. La salida es 0x, 11, 11, 10, 0x. 1, 1, y esto es 1, 0, 1, 0, 0, X. Entonces, para obtener la tabla de transiciones lo que hice fue tomar la tabla de estado y agregarle la codificación que puse hasta ahora, que definí hasta ahora. la codificación para las entradas, para los estados y las salidas. Habíamos dicho que planta baja tanto para estado como para entrada se codificaba con 0,0 que primero se codificaba con 0,1 y que segundo con 1,0. Dijimos que el off era 0, que el on era 1, que el sube era 1 y que el baja era 0.

Y con eso escribí aquella tabla de transiciones. Algo que no hicimos pero que Es más o menos obvio. Es definir cuántos flip-flops precisamos para mantener el estado. ¿Cuántos precisamos? Dos, ¿no? Ya que precisamos dos bits para codificar el estado, precisamos dos flip-flops para guardarlo. Bien, ¿y ahora qué hacemos? Tenemos que elegir el flip-flop. Vamos a simplificar, vamos a elegir flip-flop tipo D. Y ahora, ¿qué tenemos que hacer?

Tenemos que pasar de la tabla de transiciones a las tablas de verdad, usando la ecuación del FIFLOPS. Que básicamente lo que consiste en transformar los Qn más 1 del próximo estado en los dn de las entradas actuales de FIFLOPS. Ahora, en este caso hay un pequeño detalle adicional para transformar la tabla de transiciones en tabla de verdad. ¿Cuál es ese detalle? ¿Perdón? Eso para simplificar te puede servir, pero para transformar una tabla de transiciones en tablas de verdad, además de incorporar la ecuación del filóptipo D y convertir las columnas próximo estado en entradas D, hay otro detalle en este ejemplo.

Sí, todo valoró eso para simplificar. Sí. Hay codificaciones no utilizadas. Que en las tablas de transiciones y de estados no tengo por qué ponerlas. Pero en las tablas de verdad sí tengo que ponerlas. La tabla de verdad siempre son todas las combinaciones, aunque no se den, que es lo que me tienen que dar. Por supuesto, si hay combinaciones de entrada que no se pueden dar... porque el sistema es así, las salidas van a ser X. Pero ¿por qué tengo que ponerlo? Porque esos X me sirven para simplificar. Recuerden siempre que las X ayudan a simplificar.

Entonces, las tablas de verdad van a ser Q1, Q0... E1 y E0 que son las... vamos a llamarle X1 y X0 para que quede más claro. X1 y X0 que son los vives de entrada. Va a ser D1, D0, va a ser motor y sentido. Entonces va a ser 0000, 0001, 0010, 0011. Fíjense que esta no existe, ¿no? La entrada 11 no existe. Después 0 1 0 0, 0 1 0 1, 0 1 1 0,

## 02:41:49 – 02:46:52

0 1 1 1 y ahora todo con 1. 1 0 0 0, 1 0 0 1, 1 0 1 0, 1 0 1 1. Y finalmente 1100, 1101, 1110 y 1111. O sea, tengo las 16 combinaciones de entradas posibles y estados posibles. O sea, las 16 combinaciones de las tablas de verdad. Bien. ¿Qué va acá? Cero, ¿no? Acá va... 0, X. Aquí va 0, 1, 1, 1.

Acá va 1, 0, 1, 1. ¿Y qué va acá? Todas X. Porque la entrada 1, 1 no existe. No hay ninguna posibilidad de tener un botón tercero. Porque nuestro modelo no lo tiene. O sea, no se puede dar... Salvo que armemos un circuito codificador que esté mal, la entrada 1, 1 no es posible. Entonces esto da, siguiendo, 0, 0, 1, 0. Da 0, 1, 0x.

Da 1, 0, 1, 1. Y esto de vuelta da todo x, ¿verdad? Finalmente este de aquí da 0, 0 y da 1, 0. Da 0, 1 y 1, 0 y da 1, 0, 0x. Y esta da todo x. ¿Y cuánto da la siguiente? Todas x. Todas x. Y la siguiente todas X. Y la siguiente todas X. Y la siguiente todas X. ¿Por qué?

Porque estas últimas cuatro filas corresponden a valores del estado que no se pueden dar. ¿Preguntas hasta ahora? Bueno, ¿qué haríamos a continuación entonces? De acuerdo a nuestra metodología. Tengo que hacer los Carnot, ¿no? Ya tengo hasta la desverdad, voy a hacer los Carnot. Vamos a agarrar, por ejemplo, la del motor. Vamos a hacer el motor. El motor tiene en 001, 0001 tiene un 1, en 0010 tiene un 1, en 0011 tiene una X.

En 0100, 0100 tiene un 1, en 0110, 0110 tiene un 1, en 0111 tiene una X. y en 1, 0, 0, 0, 1, 0, 0, 0, ¿no?

## 02:46:52 – 02:51:45

Acá. Después tienen 1, 0, 0, 1, 1, 0, 0, 1, que es acá. Y después tiene X en 1, 0, 1, 1, 1, 0, 1, 1. Y después hay X en todo 1, 1. ¿Perdón? ¿Cuál? Ah, este de acá. Este, ¿no? El 1, 0, 1, 1. 1, 0, 1, la X. Muy bien.

¿Cómo simplificamos? ¿Hay de 8? No. ¿Hay de 4? Sí. ¿Cuáles? Yo agarraría esto, ¿no? Agarraría... estos y después agarraría acá tengo varias chances para hacer pero vamos a hacer esto y esto y esto y esto ¿no? bueno entonces M es igual Este de acá es Q1, X1 barra.

Este de acá es Q1 barra, X1. Este de acá es Q0 y X0 barra. y el último que es este de acá es Q0 barra y es X0 bien y vamos a hacer por ejemplo D1 para ver otro ejemplo Bien, D1 tiene un 1 en 0010, 0010.

Tiene una X en 0011, 0011. Tiene un 1 en 0101, 0101. Tiene una X en 0111. Acá es una X esta, ¿no? XXX. Tiene un 1 en 1, 0. Y después, perdón, creo que me equivoqué, ¿no? Y después todo tiene X. Desde el 1, 0, 1, 1. 1, 0, 1, 1.

Y acá tiene todo X. A ver, de 1 tiene 1, 2, 3. Puse el 1 de más, me parece. A ver, D1 tiene en 0010, 0010 está bien. D1 tiene en 0110, 01... 0110 no va, ¿no? Estamos de acuerdo. Este segundo es 0110, 0110 es acá. Y el último es 1010, 1010. O sea que este 1 que está acá tampoco va, es una X, ¿no? Bien. ¿Esto qué da?

Da que D1 es igual a X1. Si hacen el de 0, ¿qué va a dar? X0, ¿no? Porque es bastante obvio que esta columna es prácticamente... Esta columna, a menos de las x, que como las x ponen algo que yo quiera, la pongo ahí. Y lo mismo que de c. ¿Ok?
