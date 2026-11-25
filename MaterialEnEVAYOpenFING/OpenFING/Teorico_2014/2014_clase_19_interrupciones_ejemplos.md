---
id: "T08_2014_clase_19_interrupciones_ejemplos"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T08"
tema: "Entrada/salida, interrupciones y DMA"
tipo: "teorico_2014"
anio: 2014
numero: 19
titulo: "Clase 2014 #19: Interrupciones — Ejemplos"
duracion: "02:28:41"
fragmentos: 30
subtitulos: 2061
palabras: 13966
fuente_vtt: "OpenFING/Teorico_2014/vtt_originales/2014_clase_19_interrupciones_ejemplos.vtt"
archivo_jsonl: "OpenFING/Teorico_2014/2014_clase_19_interrupciones_ejemplos_fragmentos.jsonl"
---

# Clase 2014 #19: Interrupciones — Ejemplos (2014)

- **Tema:** T08 — Entrada/salida, interrupciones y DMA
- **Tipo:** Clase teórica (2014) | **Año:** 2014 | **Duración:** `02:28:41` | **Fragmentos:** 30 | **Palabras:** 13966
- **VTT original:** `OpenFING/Teorico_2014/vtt_originales/2014_clase_19_interrupciones_ejemplos.vtt` | **JSONL RAG:** `OpenFING/Teorico_2014/2014_clase_19_interrupciones_ejemplos_fragmentos.jsonl`

> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:17 – 00:05:19` | 583 | Bueno, el tema que veníamos tratando es el tema de interrupciones y hoy lo ... |
| `p002` | `00:05:19 – 00:10:21` | 560 | ¿Por qué? Porque el programa principal es consciente de que la rutina de in... |
| `p003` | `00:10:23 – 00:15:25` | 542 | El ejemplo concreto que vamos a hacer es imaginarnos que tenemos que constr... |
| `p004` | `00:15:26 – 00:20:27` | 546 | En nuestro modelo la comunicación con la entrada-salida siempre es a través... |
| `p005` | `00:20:30 – 00:25:31` | 539 | Entonces, los dos pedidos de interrupción del controlador 1 y el controlado... |
| `p006` | `00:25:33 – 00:30:34` | 593 | todo el software que sea necesario para hacer funcionar este hardware como ... |
| `p007` | `00:30:34 – 00:35:35` | 488 | de interrupción, no va a pegar en el palo, va a necesitar como primera etap... |
| `p008` | `00:35:35 – 00:40:40` | 511 | producción, del sistema este? ¿Qué podemos decir? que es impracticable, no ... |
| `p009` | `00:40:41 – 00:45:43` | 427 | Entonces, lo que va a suceder es que nosotros vamos a pensar este sistema c... |
| `p010` | `00:45:44 – 00:50:47` | 462 | Después vamos a ver que en realidad de eso hay un detalle, por la forma en ... |
| `p011` | `00:50:50 – 00:55:48` | 644 | ¿Es necesario poner el doble igual? ¿Por qué no es que si es punto de cero ... |
| `p012` | `00:55:50 – 01:00:50` | 419 | Bien. Y esa cola circular la hacemos con un array y ¿qué otra cosa? Sí. Típ... |
| `p013` | `01:00:51 – 01:05:53` | 296 | If int estado 2 and 0x80 igual a 0x80 entonces lo que hago de vuelta, if p ... |
| `p014` | `01:05:53 – 01:10:53` | 367 | Siempre que haya un carácter en la cola para mandar. Entonces, lo que deber... |
| `p015` | `01:10:57 – 01:16:02` | 492 | ¿Cómo sabe dónde está una rutina de introducción a CPU? La dirección de com... |
| `p016` | `01:16:02 – 01:21:02` | 454 | Yo años anteriores escribía todo seguido y después hacía insertar cosas en ... |
| `p017` | `01:21:03 – 01:26:03` | 481 | O sea, la rutina de salida se invoca cuando termina de transmitir un caráct... |
| `p018` | `01:26:03 – 01:31:03` | 420 | Y la solución es, ok, ¿cuál es la rutina que estoy seguro que siempre que h... |
| `p019` | `01:31:07 – 01:36:07` | 432 | ¿Qué hago en ese caso? Vamos a hacer un poquito más de lugar para que vean ... |
| `p020` | `01:36:07 – 01:41:12` | 612 | Esto es un código que simplemente manda. Es muy parecido a salida, pero no ... |
| `p021` | `01:41:12 – 01:46:18` | 522 | Y la letra del problema número 1 dice algo como esto. La empresa Porquelle.... |
| `p022` | `01:46:18 – 01:51:20` | 541 | ¿Ok? Bien. También se cuenta con los siguientes puertos de entrada-salida. ... |
| `p023` | `01:51:21 – 01:56:40` | 370 | la calle que está cruzando, mientras el semáforo está en rojo, es la infrac... |
| `p024` | `01:56:40 – 02:01:39` | 529 | a pensar un nivel de abstracción de vuelta superior. Está bien. Yo tengo qu... |
| `p025` | `02:01:44 – 02:06:44` | 500 | Y bueno, 72 kilómetros por hora, ¿cuántos decímetros por hora son? Porque a... |
| `p026` | `02:06:44 – 02:11:44` | 420 | Olvídense. Esto es... Tablas o Arrays. Punto. Nada de estructuras complejas... |
| `p027` | `02:11:44 – 02:16:46` | 326 | ¿Cuál será un lugar libre? Aquel que tenga qué condición. Posición cero, po... |
| `p028` | `02:16:46 – 02:21:45` | 352 | Entonces, ¿para eso qué tengo que hacer? Y bueno, tengo que también recorre... |
| `p029` | `02:21:47 – 02:26:47` | 331 | en caso que no lo haya multado tengo que poner auto de i punto cruce roja ¿... |
| `p030` | `02:26:48 – 02:28:41` | 207 | La única parte que me interesa inicializar, porque esta estructura se inici... |

---
## 00:00:17 – 00:05:19

Bueno, el tema que veníamos tratando es el tema de interrupciones y hoy lo que vamos a ver básicamente es cómo aplicamos los conceptos que estuvimos viendo, tanto a nivel un poco de la introducción al tema con aquel cuentito de la vida cotidiana, a un poco la formalización que hicimos en la última clase. Bueno, todo eso vamos a tratar de aplicarlo en términos prácticos, tratando de resolver algunos problemas que vamos a plantearnos de sistemas que manejan interrupciones y cómo haríamos nosotros la implementación del software, la implementación de las rutinas que harían que ese sistema funcionara. Entonces vamos a intentar completar un par de casos. Vamos a aplicar las técnicas o las estrategias de programación que vimos la vez pasada.

Recuerdan que dijimos que había... O que podíamos considerar dos clases de máquinas y en función de qué clase de máquinas tuviéramos, a su vez teníamos distintas estrategias de programación. ¿Recuerdan cuáles eran las máquinas o los posibles tipos de máquinas que íbamos a considerar? Dedicada y no dedicada. Dedicada y no dedicada. ¿Cuál era la diferencia? ¿Por qué hablábamos en un caso de máquina dedicada y en otro caso de máquina no dedicada? Sí, esa es una característica. Sí, bien.

¿Y qué más? Había otra característica que importaba respecto justamente a la parte que nos compete, el software. En la máquina dedicada hay un bucle en el mail, pero ¿qué más hay? Sí, más que eso era... aquella característica que hacía que todo el software que esa máquina se ejecutaba estaba desarrollado por el mismo equipo de personas, el mismo equipo de programadores o por equipos coordinados, con lo cual había algunas precauciones que nosotros planteábamos en términos genéricos para la programación de interrupciones, como ser la preservación del contexto, que para ese caso particular podrían llegar a ser obviadas.

digo podrían porque no necesariamente hay que hacerlo, simplemente es una característica que tienen las máquinas dedicadas que nos permiten coordinar las distintas piezas de software y poder hacer que en realidad aquellos elementos que aparecían en forma común a los programas que son interrumpidos en las rutinas de interrupción, de atención a las interrupciones, esos recursos comunes, en particular y muy especialmente los registros de la CPU, puede ser coordinado su uso de manera tal de que no haya necesidad de salvar y restaurar su valor antes de retornar de la rutina de interrupción porque está como segmentado el uso de esos registros, se asigna por parte de los equipos de programación, bueno, estos registros los usa el programa principal, estos registros los usa tal rutina de introducción, estos registros los usa tal otra rutina de introducción, y entonces nadie se solapa, nadie tiene una disputa por el uso de recursos compartidos o que puede estar pisándole valores a otro.

¿Se entiende? Entonces, eso eran los dos o los dos escenarios posibles. Las máquinas no dedicadas, ¿qué otra característica habitual tienen? ¿Qué poseen? Sí. Sí. A ver, eso es a rajatabla en las máquinas no dedicadas. En las máquinas dedicadas, como te digo, está más relativizado porque vos podés coordinar los contextos. Y de hecho, podés tener contextos comunes que te interesen y que te sirvan. Como hay todos los programas, los haces vos, entonces como que tenés más, llamémosle más...

control sobre los recursos que estás utilizando y por tanto podés llegar a Digamos, no necesitar cada vez que vea usar un registro, salvarlo en la rutina de introducción antes de usarlo y después recuperar su valor.

## 00:05:19 – 00:10:21

¿Por qué? Porque el programa principal es consciente de que la rutina de introducción le puede tocar ese registro y no lo usa. O si lo usa, justamente lo usan como mecanismo de intercambio de información entre las rutinas de introducción y el programa principal. Por ejemplo, podría usar un registro para eso. Sí, por ejemplo. Bueno, volviendo a la pregunta, ¿qué tienen en general las máquinas no dedicadas de distinto respecto a las dedicadas? Exacto.

Las máquinas no dedicadas normalmente ejecutan un sistema operativo que es el que gobierna los recursos de hardware, en particular maneja las interrupciones, en particular maneja la ejecución de los programas. Y eso también es una diferencia respecto a las máquinas dedicadas. Y con respecto a las estrategias de programación, ¿qué habíamos dicho? ¿Qué dijimos el otro día respecto a cuando tengo que desarrollar un sistema, tengo que implementar determinada... determinado... El comportamiento de una máquina, digamos de un controlador, ponemos un ejemplo, el controlador de un semáforo, de un ascensor, el controlador de un lavarropa o, no sé, cualquier otra cosa que a ustedes les pueda ocurrir que necesita de una inteligencia y necesita de una computadora para ser gobernado.

esa lógica, ese comportamiento va a estar en la programación de esa computadora. Y dijimos que cuando esa computadora a su vez tenía, o ese sistema estaba manejado a través de interrupciones, que el hardware que yo tenía que de alguna forma manipular, le realizaba la CPU para informar determinados eventos, como que había... distintas estrategias posibles para la programación de esas rutinas de introducción y de programa principal que podían ser aplicados en distintos casos en función también de que sea máquina dedicada o no dedicada. ¿Ustedes recuerdan cuál era la clasificación que hacíamos en distintas estrategias de programación? No, pero eso era antes.

Estrategia de programación respecto a dónde va la lógica, dónde pongo la parte que implementa, digamos, el funcionamiento del sistema. No. No. Exacto. Las categorías que habíamos definido eran básicamente que la lógica estudia todas las rutinas de interrupción y el programa principal, el main, no hiciera nada, o hiciera muy poco. Que la lógica estudia todo en el programa principal y las rutinas de interrupción no hicieran nada, apenas simplemente cambiar una variable para indicar que hubo una interrupción. Y la tercera alternativa era una mezcla, combinar ambas estrategias, que era poner parte de la lógica en las rutinas de introducción y parte de la lógica en el programa principal.

Dijimos que las tres aplicaban a qué tipo de máquina. ¿La máquina? Dedicada, perfecto. Y a la máquina no dedicada, ¿cuál o cuáles aplican? Tienen que estar todas en la rutina de introducción. La lógica, la única estrategia posible en máquinas no dedicadas es que la lógica esté en las rutinas de introducción. Bien. Entonces, hoy lo que vamos a ver básicamente son algunos ejemplos, un par de ejemplos, como dije. Y vamos a aplicar estas estrategias para ver dónde colocamos la lógica en cada caso.

Vamos a discutirlo y vamos a tratar de implementar Dos ejemplos. ¿Preguntas? ¿Alguna duda de la clase pasada? ¿Alguna duda del tema de introducciones, la parte más teórica, digamos? ¿No? Bien. Entonces, el primer ejemplo que vamos a poner, el que llamo yo el ejemplo del productor-consumidor. Lo llamo así porque es básicamente el tipo de sistema que vamos a implementar.

## 00:10:23 – 00:15:25

El ejemplo concreto que vamos a hacer es imaginarnos que tenemos que construir un multiplexor de comunicaciones. Ese multiplexor de comunicaciones lo que va a hacer es recibir dos canales de comunicación o sea, recibir caracteres a través de dos canales de comunicación, de dos líneas de comunicación independientes, y mandar todo junto, lo que recibe entre ambos, o sea, de ambos, mandarlos por una única línea. O sea que, multiplexo, en el tiempo, el uso de esa línea de comunicación es compartida entre dos líneas de comunicación. Entonces, básicamente, mi caja... Va a ser una línea de comunicación que va a estar multiplexada a partir de la línea de comunicaciones 1 y la línea de comunicaciones 2.

¿Ok? Ese es el sistema que voy a construir, ese es el sistema que me piden que diseñe. Y para eso, ya supongamos que ya vino el ingeniero de hardware, el ingeniero electrónico, y diseñó un hardware. Y nosotros tenemos que hacer la parte de programación, o sea, nosotros tenemos que hacer las rutinas, todo el software que necesitemos para que esto funcione. El ingeniero de electrónica, el que diseñó el hardware, nos dice, bueno, vamos a usar una CPU dedicada, con memoria, o sea, vamos a tener una máquina del tipo dedicada, o sea, vamos a tener que hacer todos los programas nosotros, no va a haber ningún otro equipo de programación trabajando en el tema, no va a haber sistema operativo, no va a haber nada de eso.

No nos vamos a preocupar por ahora en el dimensionado de todo eso, suponemos que está bien dimensionado y contamos con un hardware de entrada-salida que nos permite de alguna forma recibir los caracteres, recibir los bytes que vienen por las líneas de comunicación de entrada y a su vez un hardware que me permite mandar, hacer de interfaz de comunicación hacia la línea multiplexada. Entonces vamos a tener Distintos controles de entrada y salida. Vamos a tener los de comunicación de entrada. Vamos a precisar dos, ¿verdad? Y el de comunicación de salida.

Por ahora no nos preocupa demasiado qué son. Esto podría ser interfaces de comunicación serial, por fila óptica o por cable coaxil. En realidad no nos importa mucho. Vamos a hacer un modelo de abstracción, un nivel de abstracción superior. Sabemos que esos dispositivos de interfaz, esos controladores de comunicaciones, lo que hacen es los que reciben la comunicación de entrada reciben bytes y los de salida envían bytes por la línea. O sea, uno recibe lo que venga por la línea, como sea físicamente esa línea, sea una fibra óptica, un cable coaxil, un cable partrensado, lo que sea, y lo convierte a bits que me dicen, me entregan 8 bits por cada vez, y a su vez el controlador de comunicación de salida Yo le entrego un byte y el sistema lo transmite por el medio físico que corresponda.

Esa parte está resuelta por el ingenio de Harvard. Bien. ¿Qué voy a necesitar saber de estos controladores de entrada a salida? ¿Qué información? Si ustedes dijeran, bueno, tienen que hacer los programas para esto. ¿Qué información le van a pedir al ingenio de hardware? Los registros. ¿Por qué precisamos los registros? Polar, razón obvia de que nuestro modelo...

## 00:15:26 – 00:20:27

En nuestro modelo la comunicación con la entrada-salida siempre es a través de registros. Dijimos, la forma en que tiene la CPU y por tanto los programas que corren en ella de comunicarse con la entrada-salida es a través de registros. Entonces vamos a necesitar conocer los registros de estos dispositivos. Para simplificar, vamos a solamente considerar registro de estado y registro de datos, o sea, no vamos a considerar el registro de control. Esto es una simplificación del problema, porque en la práctica, si esto fuera a ser un controlador de comunicaciones real, tendría uno o más registros de control que me permitirían configurar velocidad de transmisión, características de transmisión, la cantidad de parámetros que cualquier controlador de comunicaciones requiere para funcionar.

Eso lo vamos a obviar en mi sistema, eso lo sacamos de esta aproximación, simplemente para simplificar el programa. Entonces, los controles de entrada van a tener básicamente un registro estado 1 o 2 y van a tener un registro datos 1 y 2. El registro estado 1, ahí estoy dando como etiqueta lo que sería la dirección de entrada-salida correspondiente al registro de estado. Estado 1 es la etiqueta con la dirección del registro de estado del controlador que atiende la línea 1. Y estado 2 es la etiqueta que referencia la dirección del controlador que atiende a la línea 2.

Lo mismo con el registro de datos. Del registro de estado solamente me va a interesar el bit más significativo. que lo que indica es pedido de introducción. O sea que el bit más significativo del registro de estado, de cada uno de los registros de estado, de los controladores de entrada, de comunicación de entrada, va a indicar en ese bit más significativo si hubo un pedido de introducción. ¿Cuándo? es que el controlador de comunicaciones de entrada pide interrupción es cuando recibe un character, recibe un byte. O sea, cuando recibe un character, entonces genera un pedido de interrupción y a su vez coloca en uno, o sea, copia el valor de la salida del pedido de interrupción en el bit más significativo del registro de estado.

Cuando hace ese pedido de interrupción, cuando prende el bit más significativo del registro de estado, a su vez, en el registro de datos correspondiente, va a dejar el carácter que recibió por la línea. Una cosa que vamos a suponer es que la detección de las interrupciones siempre es por nivel y que los dos controladores de entrada interrumpen en la misma línea de interrupción y esa línea de interrupción llama a la rutina INT Esto también, se los digo ahora para que se vayan acostumbrando, es algo típico que hacemos en los problemas que les planteamos a ustedes.

O sea, nos abstraemos de todo el tema del identificador de interrupción, del vector de interrupciones, todas esas cosas que explicamos, debe ocurrir. Cuando trabajamos en lenguaje de alto nivel, lo obviamos y les decimos, ok, cuando este controlador interrumpe, provoca la invocación de tal rutina de interrupción. O sea, int entrada es una rutina de interrupción. Que por supuesto tienen que escribirle a ustedes, ¿no? O sea, no es que esté dada, sino que lo que saben ustedes es que es la que va a ser invocada cuando ocurra la interrupción.

## 00:20:30 – 00:25:31

Entonces, los dos pedidos de interrupción del controlador 1 y el controlador 2 están en orcableado a la misma entrada de pedido de detección de pedidos de interrupción que trabaja por nivel y en cualquiera de los dos que interrumpa, cuando esa entrada de pedido de interrupción está en 1, entonces es invocada la rutina de interrupción int entrada. A su vez de comunicación salida tendremos datos S, que es un registro de datos que hace que cuando yo escribo en ese registro de datos, lo que yo escriba se transmite por la línea de comunicaciones.

El controlador de salida, de comunicación de salida, también tiene una interrupción que llama a int salida. Y la condición para que el controlador de salida genere un pedido de interrupción es que finalizó la transmisión anterior. Hasta tanto no se finalice la transmisión anterior, no se debería escribir nuevamente el registro de datos, porque si yo hago eso, genera una corrupción en lo que se está transmitiendo. O sea, que en realidad, Yo tengo que tener la precaución de escribir en el registro de datos de salida solamente cuando estoy seguro que no está transmitiendo nada que haya resultado de una operación de escritura previa sobre ese mismo registro. ¿Ok?

¿Se entiende? ¿Sí? Bueno, ¿y cómo funciona mi multiplexor? ¿Qué es lo que... Digamos, el departamento de marketing de mi compañía decidió poner a la venta y promocionar. El multiplexor lo que hace es recibir caracteres ASCII codificados en el ASCII, digamos, puro. Por tanto, son de cuántos bits reales. O sea, si bien lo reciben 8, ¿cuántos bits tiene un carácter ASCII puro? 7. Perfecto.

Entonces recibe caracteres ASCII codificados en 7 bits, lo recibe en un byte porque tanto el controlador de comunicaciones 1 como el 2 están conectados a líneas que transmiten de a byte y mi multiplexador tendrá que sacar a medida que van llegando sacar por la línea de comunicaciones multiplexada los caracteres que vengan Por la línea 1 van a tener que salir con el bit más significativo en 0 y los que vienen por la línea 2 tendrán que salir con el bit más significativo en 1. ¿Para qué? Para que luego lo que se coloque más allá en la línea sepa si originalmente ese carácter vino por la línea 1 o vino por la línea 2.

¿Cómo se hará eso? Simplemente quien reciba esto en el otro extremo de la comunicación averiguará si el bit más significativo está en 0, con lo cual dirá, ok, esto es la línea 1, o sea, originalmente llegó por la línea 1, y si el bit más significativo está en 1, va a decir, esto originalmente llegó por la línea 2. ¿De acuerdo? ¿Se entendió entonces cuál es el objetivo del problema? ¿Sí? El otro dato que tiene el problema es que Todas las líneas de comunicación, todos estos canales de comunicación, trabajan a la misma velocidad.

Todos trabajan, pongámosle a 100 kilobits por segundo. Todos. Son de 100 kilobits por segundo. O de 1 megabit por segundo, no sé, el número que quieran ustedes, no importa. pero todos transmiten a la misma velocidad instantánea, a la misma velocidad de ráfaga. Bien. La letra del problema es escribir

## 00:25:33 – 00:30:34

todo el software que sea necesario para hacer funcionar este hardware como un multiplexor de datos tal cual describimos, que en la línea multiplexada saque los caracteres que vienen por una línea de entrada con el bit apagado y los que vienen por la otra línea de entrada con el bit prendido, el más significativo. Esa es la letra del problema. ¿OK? Bien. ¿Qué hacemos? Nos vamos. Salimos corriendo del salón.

Huimos. Y volvemos en febrero. Podemos poner un multiplexor que tenga un clock que está cambiando y que la ventana pueda salir. Podemos poner un menú que cuando esté disponibilizado Vos querés resolver por hardware. Me encantan los ingenieros de software que quieren resolver cosas por hardware. Te equivocaste de carrera. Porque, ¿sabés lo peor? Es que los ingenieros de hardware quieren resolver todo por software. Hay que juntarlos y decirles, pónganse de acuerdo cómo se resuelve.

Ahora estamos resolviendo por software. El hardware ya está. Es este. Me entregaron la plaquetita. Esta es la plaqueta. Acá enchufá la línea de entrada. Acá enchufá el coso. Esta es tu memoria. Poné una memoria EEPROM con el programa acá. Y esto tiene que andar. Listo. Ahora es tu parte.

Ahora, el primer análisis que hay que hacer es, vamos a hacer el inventario de qué software tenemos que escribir. Empecemos por ahí. Un main y dos interrupciones. Muy bien. Tenemos un main. Ese main ya sabemos qué característica tiene. Ya sea en cualquier estrategia posible de programación. Ese main, ¿cómo está? Está en loop infinito. Porque la máquina tiene que andar siempre. Desde que la prendo hasta que la apago, la máquina esto multiplexa.

Entonces está en loop infinito. Bien. Tengo que hacer un main que va a tener un loop infinito y tengo que hacer dos rutinas de interrupción. Eso es lo que tengo que hacer. Perfecto. Bueno. Muchos de ustedes están tentados de escribir la palabra void main, paréntesis, corchete y arrancarlo. No, vamos a tratar de pensar un poco porque tenemos que diseñar una estrategia de programación, tenemos que ver qué hacemos con esto. Y créanme, vale la pena planificar antes de escribir.

Yo sé que ustedes son de una generación donde la inmediatez es lo que vale y por tanto van a intentar arrancar a escribir el programa ya, ya mismo. No, vamos a ir en la vieja escuela, en la vieja guardia, vamos a pensar un poquito. Un poquito nada más, tampoco se alarmen demasiado. Bien. ¿Qué hacemos? Chequear el estado. Sí. ¿Para qué precisa chequear el estado? ¿Cómo vas a sacar el dato? ¿Cómo?

¿Qué? Perdón. Para saber dónde sacar el dato. Sí. O sea, vos ya me estás diciendo cómo escribir la rutina de introducción inte-entrada. Más o menos. No estoy diciendo cómo escribir la introducción. Está, pero si estás hablando del estado, el estado solamente aplica a la entrada. Ya estás pensando en la rutina, o estás pensando en la parte de la entrada. Más o menos. Bien.

Eso que dice el compañero es cierto. O sea, en algún momento, en algún lado, todavía no decimos dónde, vamos a tener que identificar qué controlador de entrada está interrumpiendo, porque tenemos dos, están en la misma línea, por lo tanto, ¿se acuerdan que en ese caso, cuando tengo dos controladores de interrupciones interrumpiendo por la misma línea de pedido, de quién es responsabilidad de identificar el controlador que interrumpió? el software. Solamente lo puede hacer el software, no lo puede hacer el hardware. Entonces el software, después veremos quién, pero seriamente va a ser la rutina

## 00:30:34 – 00:35:35

de interrupción, no va a pegar en el palo, va a necesitar como primera etapa identificar cuál de los dos controladores fue el que pedía interrupción. Y eso se hace ¿cómo? Como dijo el compañero, El registro de estado por algo tiene ese bit más significativo que dice si el controlador está pidiendo interrupción, con lo cual lo más razonable parece consultar ese bit. Si ese bit está en 1, quiere decir que ese controlador está pidiendo interrupción. ¿Ok? Bien, esa es una idea. Pero yo quiero algo, si se quiere, previo, algo anterior a esto.

¿No? Conceptualizar un poco más el problema. A ver, supongan que tengo, supongan que, como dijo el compañero, ok, pregunto en algún lado por el controlador de entrada, me dice, tal, el controlador 1 está interrumpiendo, voy y leo el registro de datos del controlador 1. ¿Y qué hago con ese carácter? ¿Cuál es el registro de datos? ¿Cuál es el registro de datos? ¿Y cómo chequeo si terminó? Supongamos que puedo chequear. Simplifico el problema. Supongamos que puedo chequear que terminó o no terminó.

Si terminó, ¿qué hago? Lo pongo ahí. ¿Y si no terminó? ¿Y qué hago con eso? Espero. Sí. ¿Y qué pasa si mientras estoy esperando me llega uno en la línea 2? Ajá, lo encolás. Bien. Entonces, apareció un elemento nuevo que hasta ahora no estaba en todo esto que... es una cola, exactamente.

Y ahí empezamos a modelizar en forma más abstracta este problema y llegamos al título. Este es un problema típico de producción y consumidor, productor-consumidor. ¿Por qué? Porque se puede pensar que este sistema tenemos alguien o alguienes, en este caso, que están produciendo, en este caso caracteres, y alguien que está consumiendo caracteres. Yo produzco y consumo.

¿De acuerdo? Este es un ejemplo típico de un sistema productor-consumidor. Y los sistemas productor-consumidor tienen algunos problemas típicos que corresponden a ciertas características que tenga la producción y ciertas características que tenga el consumo. Para que todo funcione de maravillas, ¿qué tendría que suceder? Para que todo sea un relojito. Exacto. La tasa de producción... debería ser igual que la tasa de consumo. Eso en algunos casos sucede en algunos sistemas, en otros sistemas no sucede.

Cuando la tasa de producción es menor que la tasa de consumo, en principio no tengo problemas. ¿Por qué? Porque voy consumiendo a medida que aparezca la producción. O sea, yo estoy esperando que aparezca un producto y después lo consumo. O sea, cuando son iguales está todo bárbaro. Cuando la tasa de producción es menor que la tasa de consumo, en principio no hay problema tampoco. Pero, ¿qué pasa cuando la tasa de producción es mayor que la tasa de consumo? Exacto.

Aquí tenemos un problema. Se empieza a apilar producción. Y entonces, llegamos a la situación que si la tasa de producción es sistemáticamente mayor que la tasa de consumo, ¿qué podemos decir del sistema de

## 00:35:35 – 00:40:40

producción, del sistema este? ¿Qué podemos decir? que es impracticable, no es factible. ¿Por qué? Porque se producía una acumulación al infinito. O sea, si siempre consumo menos de lo que produzco, acumula, acumula, acumula, acumula, acumula, acumulo y no tiene límite. Entonces, los sistemas productor-consumidor no pueden tener una tasa promedio o efectiva de producción mayor que la de consumo porque si no, revienta. Pero sí puede pasar que la tasa instantánea de producción supere a la tasa instantánea de consumo.

Y en esos casos, ¿cómo se arregla? cuando tengo una tasa de producción que instantáneamente es mayor que la tasa de consumo, pero en largo plazo no. Lo arreglo acumulando. Yo produzco, acumulo y luego consumo a la tasa que corresponda. Pero como globalmente... Las tasas promedio están bien, entonces el único problema es aguantar la ráfaga de producción. Para eso sirven los depósitos. Cuando yo fabrico mercadería, la guardo en depósitos y después la voy despachando. Ejemplo típico, si quieren pensarlo así, las fábricas de fuegos artificiales.

no producen, digamos, el día antes de Navidad o de fin de año, ¿no? Se producen todo el año y de a poquito van guardando, van guardando y si no se les prende fuego logran venderlo a fin de año, ¿no? Entonces ahí tenemos un ejemplo típico de que con una producción a lo largo del tiempo que es, digamos, mayor que el consumo instantáneo de ese momento, el consumo global, medido en el macro-tiempo, es mayor o igual que la producción, o sea, será igual por lo menos, y entonces no tengo problemas con eso. En el ejemplo que estamos poniendo, ¿cómo son las tasas instantáneas de producción y de consumo?

¿A qué velocidad pueden llegar los caracteres? ¿Qué? Pueden llegar, si cada línea es de 100 kilobits por segundo, los caracteres pueden llegar a 200 kilobits por segundo. Eso hay que dividirlo entre 8 para que me vea la cantidad de kilobytes por segundo o kilocaracteres por segundo. Este... Estamos hablando de 12.5 por 2, o sea 25 kilobytes por segundo. ¿Y a qué velocidad salen? A 100, o sea a 12.5 kilobytes por segundo. O sea que a nivel de tasas instantáneas estamos en el problema de que la tasa de producción es mayor que la tasa de consumo.

Con lo cual en realidad... Falta un dato en la letra del problema que dimos y el dato que falta es que esas son tasas instantáneas y que en realidad en la tasa promedio, en la tasa en el macro tiempo, la relación correcta se cumple. Quiere decir que la tasa de consumo o la tasa de producción es menor que la capacidad de consumo. Pero como estoy en el caso en el cual tengo la situación de las tasas de producción mayor que la tasa de consumo, tengo que hacer depósito. Y una forma razonable de hacer depósito, o sea, de depositar cosas en software, ¿cuál es? La que planteó el compañero.

una cola que me permita ir guardando e ir sacando a medida que la voy precisando.

## 00:40:41 – 00:45:43

Entonces, lo que va a suceder es que nosotros vamos a pensar este sistema como un productor-consumidor y que tenga un amortiguador, un buffer, una cola... de manera tal de compensar las ráfagas de entrada respecto a la capacidad de salida. ¿Se entendió? ¿Sí? Preguntas. Bueno. Y como este es un productor consumidor, ¿quién sería el productor acá, allá a nivel de software? ¿Quién representaría en el software al productor? Los controladores de entrada, o sea, los que son atendidos por Intentrada.

¿Y quién sería el consumidor? La salida. Entonces acá si ven como que de las distintas estrategias que vimos el otro día, Ustedes tuvieran que elegir una estrategia posible. En este caso, ¿por cuál se inclinarían? ¿Qué? Poner la lógica en el main o en la salida. Pero las alternativas eran, no eran esas, eran en el main, en las interrupciones o mezcla. En el main. En el main.

En el main. Ustedes no les parece que conceptualizado esto es algo así? Esto es un buffer donde la entrada va poniendo y la salida va sacando? Conceptualmente no es esto? Sí, ¿no? Lo acabamos de discutir y más o menos acordar.

Y eso, ¿a qué se parece mucho? A escribir una rutina de introducción de entrada que guarde caracteres de una cola y escribir una rutina de introducción de salida que saque caracteres de una cola. Y el problema principal, básicamente, no haga nada. ¿No? ¿Por qué? Porque acá está claramente identificado y está desacoplado casi, en realidad vamos a ver que en realidad no es tan así, pero está bastante desacoplado qué hace cada quien. Entonces, en vez de tener un plan principal que tenga que estar pensando, no, ahí interrumpió la entrada, entonces voy a ver la entrada, después veo si me interrumpo de salida, entonces hago el de salida, es bastante más directo, bastante más, llamémosle...

Claro que si yo hago una rutina de entrada que mueva la entrada hacia la cola que hace de buffer, el almacenamiento, y haga una rutina de salida que lo que haga es sacar para afuera hacia el control de entrada de salida lo que está en esa cola, parece que es un diseño bastante limpio, bastante elegante para este problema. ¿Les suena? ¿Les parece? ¿Comparten la observación? Los que propusieron, igual estamos dispuestos a charlar con los que propusieron main.

¿Por qué la lógica en el main les pareció más apropiado? Alguien que regule qué. ¿Qué es lo que tenés que regular? Están desacopladas. Uno guarda en la cola, el otro saca de la cola.

## 00:45:44 – 00:50:47

Después vamos a ver que en realidad de eso hay un detalle, por la forma en que se genera la interrupción, que en Instagram sí, o sea, hay cierto grado de acoplamiento. Pero desde el punto de vista, sabemos, de diseño, de teórico, parece bastante desacoplada las tareas, ¿no? Uno está guardando y otro está sacando. Entonces, parece razonable. Por allá también habían partidarios del Main, ¿no? No sé si alguien quiere defender su posición. Bueno, como siempre gana la banca y entonces vamos a hacer lo que yo digo y listo. Bueno, vamos a implementar esto.

Entonces vamos a implementar las rutinas. Vamos a empezar por la rutina de entrada, ¿no? ¿Qué argumentos recibe Inde Entrada? Ninguno. Bien. Eso les quedó. Bueno. ¿Qué? Ah, sos de los puristas. Bien, sí, tenés razón. Igual, el Kahneman-Richie compila igual.

Hay algún compilador más sensible que te lo señale. Bueno, ¿qué tengo que hacer en la rutina de entrada? Perfecto. Es lo que decía hoy el compañero por acá. Tengo que saber, porque dado que la int entrada se llama cada vez que interrumpe un control de entrada, tengo que averiguar cuál de los dos fue, en particular para poder leer su registro de datos, y segundo, para poder prender el bit más significativo o no para mandarlo a la salida, o sea, en realidad para encolarlo. Entonces, ¿cómo hago eso? Sí. Sí, todavía no la definí. Bueno, yo voy a escribir todos los programas, así que si está inicializado o no va a ser responsabilidad mía.

Ahora vamos a pensar cómo hacemos para conseguir el carácter y después vamos a ver cómo lo guardamos. Bien, ¿cómo conseguimos averiguar qué controlador interrumpió? Máscara, perfecto. Entonces lo que hacemos es... If in de estado 1 and, ¿qué máscara? 1 y 2, 0. Sí, ¿en hexa? 8, 0.

8, 0. Hago este AND y pregunto si esto es qué. ¿1? ¿Igual a 1? Si hago así, si lo hago igual, ¿igual a qué tiene que ser? ¿A 1? Ah, sí. Ojo. Lo que acabas de hacer es un error muy habitual. O sea, me quedo con el bit y pregunto si es 1. No, está bien.

Pero la forma de preguntar si ese bit es 1 es esta. La única forma en que coincida lo que vos decís con lo que hay que hacer es si es 0, 1 en la máscara. Ahí sí podés preguntar por 1. Bien, entonces, si esto ocurre, ¿qué quiere decir? Estoy en que el bit más significativo está en 1, con lo cual el control 1 tiene un dato para entregarme, tiene un carácter para entregarme. Entonces, ¿qué tendría que hacer? Tendría que leer ese dato y guardarlo en esa estructura de una cola.

Bien, ¿cómo implementamos la estructura cola?

## 00:50:50 – 00:55:48

¿Es necesario poner el doble igual? ¿Por qué no es que si es punto de cero lo tomamos? Sí. Todos los truquitos del C valen. Yo prefiero explicitarlos para que sea más fácil la lectura del código y por razones de portabilidad. Si un día agarrás un compilador que te hace algo distinto, estás en un problema. Pero tenés razón, sí. Puedes preguntarle. Puedes preguntarle si es distinto, cosas por el estilo, es lo mismo.

Bien. Bien. Si van a usar los truquitos del C cuando escriban soluciones de problemas, de examen especialmente, está permitido, pero háganlo bien. Bueno. ¿Cómo implemento la estructura de la cola? ¿Eh? Con un arreglo. Buena respuesta. Estaba esperando la respuesta... tail, ese tipo de cosas fantásticas y head y todas esas cosas fantásticas que acá no funcionan estamos escribiendo una maquinita que tiene que capaz funcionar con un microprocesador absolutamente mínimo y por tanto esas fantásticas estructuras de alto nivel que ustedes ya conocen de otras asignaturas acá no, acá hay que hacerlo a pedal y la forma de hacerlo a pedal es con un array ¿ok?

Y para tener un array, lo mejor es hacer un array que simplemente una cola circular, ¿verdad? Porque yo tengo que ir colocando e ir sacando a medida, o sea, una política FIFO, ¿no? First in, first out. Y eso está muy bien resuelto con las colas circulares. ¿Cómo implemento una cola circular? Sí. Es una buena pregunta. ¿De qué tamaño dirías tú que es ese arreglo? ¿O qué debería ser? Justamente porque vos al establecer un tamaño, si estoy haciendo más, la cosa no va a tener colado.

Es por lo que, si me llegan a abrir más, me la ponen. Bien. ¿Y dónde la ponés? No sé. A ver. Solamente hay dos respuestas. O le caminás por arriba al último... O lo descartás. O la caminás por arriba al primero. Primero sería la peor. Esa yo la descarto. O sea, caminarle por arriba al primero, no.

Eso es horrible. Caminarle por arriba al último, y bueno, sí, puede ser una estrategia posible. O descartarlo es la otra estrategia posible. Ahora, ese es un límite físico. Si yo tengo tanta memoria para hacer esa estructura... Y si me llega más que eso, algo tengo que decidir, no puedo hacer magia. Y el tamaño de esa estructura es un parámetro de diseño del sistema condicionado por el hardware de memoria que dispongas y también condicionado por una realidad. ¿Qué es lo que tendrías que verificar si vos quisieras hacer un diseño óptimo? Tendrías que dialogar con el ingenio de hardware y con el departamento de marketing y decir, ok, bueno, ¿Ustedes quieren que esto soporte qué?

Y ahí te dejo para que me completes la pregunta. ¿Qué tienen que preguntarle al jefe de producto, al que diseña el producto, al que piensa el producto? ¿Qué tienen que preguntarle? ¿Tienen que preguntarle cuál es el peor caso de qué? ¿De que soporte respecto a? Respecto a la tasa efectiva de transmisión, o sea, ¿cuál es la peor ráfaga que querés que esto banque? O sea, ¿cuántos caracteres a lo máximo querés que esto banque como ráfaga? Y bueno, te digan, no, bueno, yo ráfaga de más de 1024 caracteres, está, ok, no, que se pierdan. Está, perfecto, entonces ya sabes cuál es el tamaño de tu estructura.

¿No? Este... Y si te dicen, no, yo quiero que banque todo, ¿qué le tenés que decir? Buscate otro programador. A mí no me pidas eso. ¿Ok? Entonces, acá vamos a suponer que tiene un cierto valor, no importa, le llamaremos largo cola, la raíz S, y está, está. Es una etiqueta que alguien definirá. cuánto vale en función de todos esos elementos de diseño que tienen que ver con el hardware disponible y a su vez tienen que ver con el objetivo del producto.

## 00:55:50 – 01:00:50

Bien. Y esa cola circular la hacemos con un array y ¿qué otra cosa? Sí. Típicamente un índice o un puntero de carga y un índice o puntero de descarga. Y ahí, ¿qué más hay que definir para completar la definición de la estructura de tipo cola? Claro, ¿cuáles son las condiciones de cola llena y cuáles son las condiciones de cola vacía? Son las dos condiciones que tienen que suceder. Y ahí hay más de un criterio. Por ejemplo, algún criterio posible que ustedes propongan. Cuando el de carga sea el inmediatamente anterior al de descarga, decís.

Sí. Y cuando está vacía. Cuando son iguales. Está bien. Bien, eso sería efectivamente un criterio, vamos a usarlo, que vamos a considerar que si tengo que avanzar encima del primero, entonces para mí está lleno y el punteo de carga no puede avanzar, digamos, sobre el de descarga. Es otra posible. Si... No, a ver.

Acá yo estoy escribiendo todo el software. Puedo tener varias globales, puedo tener lo que quiera. O sea, en esto no tengo ningún problema. O sea, de hecho, si... Esta estructura de la cola va a estar compartida entre la rutina de introducción de entrada y la rutina de introducción de salida. Y posiblemente también el programa principal porque tiene que inicializarla. O sea, todo el software que estoy escribiendo va a tener como necesidad de acceso a la misma estructura. Con lo cual... Claramente todo va a ser global. Entonces, bien.

Acá entonces, ¿qué tendría que hacer? Preguntar si está llena. ¿Y cómo pregunto si está llena? Acabamos de decir. De lo que tenemos que evitar es que si yo incremento el puntero de carga, quede encima del puntero de descarga. Con lo cual, la pregunta que tengo que hacer es, if p carga más 1, ¿y acá qué hago? ¿Módulo qué? módulo largo cola, que es el tamaño del array.

Si esto es igual a... ¿a quién? O mejor dicho, vamos a hacer al revés. Si esto es distinto distinto de P descarga entonces ¿qué hago? puedo guardar el byte y eso voy a hacer en buffer de P carga voy a poner el IN de datos1, llamé, ¿no?

Sí. Datos1. Y acá voy a actualizar pCarga. En pCarga voy a poner pCarga más 1. Dejen lugar. Por acá dejen lugar. Después vamos a ver por qué. Bien. Con eso terminé este if. Con ese lugarcito que dejé, un par de rengloncitos que dejé.

¿Y después qué hago? ¿Qué? Preguntar por el segundo.

## 01:00:51 – 01:05:53

If int estado 2 and 0x80 igual a 0x80 entonces lo que hago de vuelta, if p carga más 1 módulo largo cola distinto de pDescarga, entonces lo que hago es buffer de pCarga igual a qué?

InDatos2 InDatos2 nomás? ¿Qué me falta? Tengo que prenderle el bit más significativo, porque recordemos que la rutina de salida va a tomar directamente los caracteres de la cola y los va a mandar para afuera. Entonces ya tenemos que colocar el bit más significativo, el octavo bit, en 1 para indicar que este carácter vino por la línea 2. ¿Cómo hago eso? Or 80. Y después hago lo mismo que ahí. Perdón, acá me faltó algo.

Me faltó el módulo. ¿Cuál? ¿Este? ¿Eh? No, el Lord tiene... son dos rayitas verticales. Bueno, depende de qué tabla ASCII uses. En general, en la tabla ASCII aparece así. Tiene una pequeña separación. Es el Lord. Por si capaz que en algún juego de caracteres aparece en línea derecha, pero, o sea, completa. Pero en general es así.

Largo cola. Dejen espacio. Y con esto terminé, ¿no? ¿Cómo, cómo? ¿Qué paréntesis? ¿Cómo? Sí, pero esto no precisa... No, no. Bueno, esto hace la expresión y la asigna acá.

Funciona así. No, no. No precisa así. Si ponemos bañantes tampoco, digamos, no tiene problema. O sea, pero no son necesarios. Bueno, tenemos la rutina de entrada. Vamos a hacer la rutina de salida. Bueno, ¿qué tiene que hacer la rutina de salida? A ver. A ver. ¿Cuál es el objetivo primario de la rutina de introducción y salida? En el esquema de diseño que hicimos por ahí, acá en esto.

¿Qué tiene que hacer? Tiene que sacar un carácter de la cola y mandarlo. Ahora, ¿eso lo tiene que hacer siempre qué?

## 01:05:53 – 01:10:53

Siempre que haya un carácter en la cola para mandar. Entonces, lo que debería hacer esta rutina, dado que esta rutina interrumpe cada vez que terminó de transmitir un carácter, o sea que está en condiciones de transmitir el siguiente, lo que debería hacer sería fijarse si hay algún carácter en la estructura y en ese caso mandarlo. Entonces, ¿qué tiene que hacer? Tiene que averiguar si la cola no está vacía. ¿Y cómo se hace eso? Si son distintos. Lo que hago en este caso es out en datos S buffer de pDescarga.

Y luego hago pDescarga igual p descarga más uno módulo largo cola. Acá cierro este paréntesis, dejo en un lugar, cierro la rutina de introducción. Y en principio lo único que me faltaría Sería definir las estructuras. O sea, tendría que tener un define, largo cola, y aquí pondría el número que me diga el jefe producto, el diseñador, el arquitecto.

Acá pondría unsigned chart. buffer largo cola acá pondría enteros p carga p descarga y acá pondría void main void sí Un sign and char significa que usás los 8 bits. Estás definiendo un byte sin signo. Es eso.

¿Dónde? No. Ahí, vamos a empezar. Afuera del main, lo único que puse son definiciones de estructuras. Afuera del main, o sea, código solamente puede ir en la rutina de introducción o en el main. No puedo poner código volando. ¿Qué tendría que hacer en el main de acuerdo a lo que vine haciendo en la estrategia de programación que usé? ¿Qué tengo que hacer en el main? Tengo básicamente que inicializar las variables...

y tengo que habilitar las interrupciones y tengo que quedarme en loop. No tengo mucho más que hacer. También tendría que hacer otra cosa si estuviera trabajando en bajo nivel, que es instalar las rutinas de interrupción. También si estuviera trabajando en un sistema operativo tendría que hacerlo. Acá simplemente le vamos a poner como comentario. ¿Qué significa instalar las rutinas de interrupción? ¿Qué? Instalar las rutinas de interrupción significa armar la estructura de datos que usa la CPU para invocar a las rutinas de interrupción.

¿Qué estructura de datos usa la CPU para invocar las rutinas de interrupción?

## 01:10:57 – 01:16:02

¿Cómo sabe dónde está una rutina de introducción a CPU? La dirección de comienzo de la primera instrucción de la rutina de introducción. ¿Y eso dónde está? Sí, ¿en qué lugar? ¿Eh? No. ¿Cómo se llama la estructura de datos que contiene las direcciones o, digamos... La forma de acceder a la rutina de interrupción. Ya se olvidaron. Vector de interrupciones. ¿Se acuerdan de lo que era el vector de interrupciones?

Una estructura de datos que, en el caso del procesador RIS, contenía las cuatro primeras instrucciones de la rutina de interrupción. O, en el caso de Intel, contiene la dirección de la primera instrucción de la rutina de interrupción. ¿Y cómo se accede a ese vector? Se accede con el identificador del pedido de interrupción. Acá, en este modelo, que es un nivel de abstracción superior, nosotros asumimos que ya alguien mágicamente colocó eso, y cuando el controlador de entrada interrumpa, se va a invocar int entrada, y cuando el controlador de salida interrumpa, se va a invocar int salida. Pero en realidad eso...

Para hacerlo bien, habría que colocar la dirección de comienzo de la rutina int entrada en memoria, o sea, donde quede ubicada en la memoria, habría que colocarlo en el vector de interrupciones en el lugar correspondiente al identificador de la interrupción entrada. Y lo mismo habría que hacer con la de salida. Bien, entonces por ahora es solamente un comentario. Luego lo que hago es hacer pcarga. igual cero para inicializar, para estar seguro. pDescarga igual cero. ¿Necesito inicializar el buffer? No, no es necesario porque en efectiva voy a ir escribiendo encima de lo que haya y no me preocupa.

Y lo que sí tengo que hacer es el enable. Ahí me falta una cosita. No importa. Enable. Enable. Y luego hago ¿qué? ¿Qué le falta al final? Un while ¿qué? Un while true. O while 1. Punto y coma.

Y acá terminó mi programa principal. Los compiladores aceptan cualquier cosa en general. O sea, lo que sí tenés que indicar, y nuevamente, si no usas el main como programa inicial, tenés que indicar en algún lado cuál es el programa inicial. Si no, si vos escribís un main, el compilador asume que el main es el programa que empieza. Sí. ¿Por qué declaraste el buffer fuera del main y no dentro del main? Para que sea global. Para que sea visible también a la rutina de introducción. Lo mismo hice con el pCarga y el pDescarga para que use todas las variables globales. Bueno, ¿se entendió?

Y ahora la gran pregunta. ¿Por qué no anda esto? Repito, ¿por qué esto no funciona? Esto prendes y no anda. Se queda ahí mismo. ¿Qué? No llamaste a la interrupción dentro del while. ¿Quién llama a las interrupciones? Enseñanza. Ustedes invocan a una rutina de introducción dentro del while y ya ni vengan a la muestra. ¿Por qué esta no manda?

Una sagrada observación en el compañero.

## 01:16:02 – 01:21:02

Yo años anteriores escribía todo seguido y después hacía insertar cosas en el medio y se me quejaban, no, queda todo manchado acá, tengo que poner llamadas. O sea, digo, no, dejen el lugar y ya les doy pistas de que efectivamente algo falta. Claro. ¿Qué falta? ¿Quién saca caracteres de la cola? Insalida. Vamos a hacer una pregunta previa. ¿Quién coloca los caracteres en la cola? Indentrada. Indentrada, ¿cuándo se invoca?

¿En qué condición se invoca indentrada? ¿En qué condición se invoca? Sí, sí, pero ¿qué quiere decir eso? Correcto, depende del bit de estado, pero ¿por qué? Bueno, pero ¿por qué interrumpe uno? Porque llega un carácter. O sea, cada vez que llega un carácter, el hardware produce una interrupción, se ejecuta una rutina que su código lo que hace es guardar, mientras, digamos, haya lugar, guarda. Ya que estamos en un pequeño paréntesis, ¿qué estrategia, por defecto, porque ni siquiera la preguntamos, ¿qué estrategia implementé? ¿Qué hago en caso de que no haya más lugar en la cola?

¿Qué? Descartes. Sí. Descartes. No, se apaga solo. Es una pregunta que puede... Está bien. Normalmente las bits se apagan solo. Por ejemplo, el hecho de leer el registro de estado provoca que se apague el bit. Eso capaz que no lo acabe explícitamente, pero es normal que ocurra eso. ¿Perdón? Sí, sí. El control de entrada y salida lo que hace es cuando vos lees el registro de estado, asume que lo atendiste.

Bien, entonces, volviendo a la pregunta. La rutina de entrada, cuando viene un carácter, se dispara y guarda el carácter. ¿Cuándo se ejecuta la rutina que saca los caracteres, la rutina de salida? No. No. No. ¿Cuándo dijimos que interrumpía? ¿En qué condiciones interrumpe el control de salida? Cuando termina de transmitir el carácter que previamente se haya escrito en su registro de datos. ¿Ok?

Entonces supónganse que yo le escribo en un momento, ¿no? Nuestra rutina está por acá. Escribo el carácter en un momento, fenómeno, hago el audatos, el tipo viene, saca ese byte por la línea, se queda, digamos, vacío el registro de datos, o sea, logró despacharlo, interrumpe. Vengo acá y digo, P carga distinto a P descarga, no, P carga es igual a P descarga. Entonces, ¿esta rutina qué hace? Así como está programada. Termina. Se va.

¿Ok? Entonces, termina la rutina de salida sin escribir nada en datos salida. ¿Y eso qué provoca? ¿Qué provoca? Quiere decir que no voy a transmitir nada. Porque si yo no escribo nada en datos S, no se transmite nada. Y si no se transmite nada, ¿qué sucede? No hay más interrupciones en salida. Porque la interrupción en salida ocurre si... se termina de transmitir un carácter.

## 01:21:03 – 01:26:03

O sea, la rutina de salida se invoca cuando termina de transmitir un carácter. Si yo no escribo ningún carácter, ningún byte, en el registro de datos salida, no va a transmitir nada y si no transmite nada, no va a interrumpir. Entonces, el problema que tengo es que por la forma que interrumpe este controlador, De la manera que programé las rutinas, llegado el caso que la cola esté vacía, que es quizás bastante habitual, me trancaría. O sea, no se invocaría nuevamente la rutina de salida y, por tanto, por más que luego lleguen caracteres y se acumulen en la cola circular, nadie los va a transmitir para afuera. ¿OK? Entonces, ¿qué tengo que hacer para corregir esto?

Y en ese caso, ¿qué tengo que hacer? Si la cola está vacía, ¿qué tendría que hacer? Bueno, a ver, podría tomar una decisión, pero que eso es cambiar de letra el problema. Que es que si no tengo nada en la cuerda, transmito algo. Fijo. Que no es nada. Eso podría ser una solución, pero no es lo que dice la letra. La letra dice que los caracteres que vienen por la 1 van a iguales y los caracteres que vienen por la 2 van con el mismo significado prendido.

No hable nada de que si no viene nada por ninguna de las dos, manda tal cosa. Y en principio puedo venir cualquier carácter de 7 bits y cualquier carácter de 7 bits con el bit más significativo prendido puede ser, o apagado, puede ser cualquier combinación de 0, 6, 1, 8 bits. Con lo cual no tengo ninguno reservado para esa función. Y lo confundiría con un dato de una línea de entrada. Con lo cual en principio esa solución está descartada. Transmitir algo igual está descartado. ¿Qué tengo que hacer entonces? ¿Y eso lo puedo controlar? ¿Eso lo podría controlar? No, sí, lo sabés.

La respuesta es no. Porque vos no controlás cuando llegan los caracteres. Y que vas a poliarlo, entonces. Igual tenés el problema. Sí. ¿Habilitar las interrupciones y volver a llamarse a ella misma? Todo eso es... O sea, repitamos, el compañero quiere habilitar las interrupciones y llamarse a sí misma. O sea, que esa es una función recursiva de las interrupciones. No. No.

Mala idea. ¿Por qué mala idea? Primero, porque dijimos que hay una regla de oro. Nunca llames a una rutina de interrupción. Jamás. Y el compañero estaría llamando a una rutina de interrupción, como si fuera de software. O sea, estaría haciendo un call a una rutina de interrupción. Entonces ya me está violentando la primera regla básica. La segunda regla básica es, para que vos puedas hacer eso tendrás que escribir una rutina de introducción reentrante, lo cual ya es toda una problemática adicional. No es una buena idea, créanme.

¿Qué hacemos? ¿No tiene solución esto? Obviamente sí tiene solución.

## 01:26:03 – 01:31:03

Y la solución es, ok, ¿cuál es la rutina que estoy seguro que siempre que haya caracteres se va a ejecutar? La de entrada. Entonces la rutina de entrada va a tener que determinar si no hay ningún carácter en la cola o si en realidad lo que sucedió anteriormente para ser más explícito es la última vez que se ejecutó la rutina de introducción y salida no transmitió nada entonces tengo que hacer algo distinto que guardar en la cola o si quieren guardo en la cola y tengo que sacar también ¿para qué? para que la rutina de entrada sea la que escriba en la salida para volver a hacer funcionar el mecanismo si no me quedo trancado entonces lo que hay que hacer acá es poner una variable en true, simplemente para indicar, le llamé con la vacía, No sé, me fui sin mandar, no mandé, yo qué sé, cualquier nombre.

¿No? Si quieren, más explícito con la función que quiero que tenga. Salida no mandó. Es bien hemotécnica. ¿Ok? Sí. Sí. En realidad, sí, tenés razón. By NLs. Sí, sí. Fue mi intención, pero me olvidé.

Perfecto. Entonces, pongo esa variable en true. Esta variable la voy a tener que inicializar. La tengo que definir también. ¿En qué valor la tengo que inicializar? ¿En false o en true? ¿Qué? Exacto. ¿Por qué? Porque al principio no ocurrió ninguna transmisión anterior, con lo cual el controlador, si la semántica es estrictamente la que dije, que es anuncia que terminó de transmitir lo anterior...

no va a haber transmitido, nunca, y por tanto no va a interrumpir. A veces los controladores de este tipo tienen una semántica distinta e interrumpen cuando está vacío, o sea, cuando no hay nada escrito en el dato, si en ese caso interrumpiría, pero está. Pero ahora es en true la semántica que asigné al controlador. Bien. ¿Y qué hago en la de entrada? Bueno, podría hacer varias cosas. Podría controlar cada vez que voy a cargar si está vacía y en ese caso no cargar. El problema que tiene esa estrategia es que voy a precisar más líneas que las que dejé acá. O capaz que lo que puedo hacer es que después que hice la carga, ¿no?

O sea, después que pasé por acá y pasé por acá, antes de irme, ¿qué hago? No. Antes de irme, pregunto si está seteada esa variable. Y si está seteada esa variable, hago de rutina de salida. ¿Qué hago? Hago if salida... No mandó.

## 01:31:07 – 01:36:07

¿Qué hago en ese caso? Vamos a hacer un poquito más de lugar para que vean que están juntos. Si salía no mandó, lo que hago es, igual que aquella, hago el out de datos S. de buffer de pDescarga y hago pDescarga igual pDescarga más 1 módulo largo cola. ¿Y qué más tengo que hacer?

O sea, saqué el dato, actualicé el punteo de descarga y ¿qué más tengo que hacer? Tengo que poner el esfuerzo. Salida, no mando, igual, esfuerzo. ¿Se entendió? ¿Sí? A ver, ¿podría darse el caso que no entradas a ninguno de los dos if? No. O sea, estoy usando una simplificación. Que si yo entré ahí en la entrada, estoy seguro que uno de los dos interrumpió.

Estoy seguro que voy a tener algo en la cola. Entonces, no verifico nada. Saco en caso que no haya sacado la rutina de salida o que no esté habilitado esto. Entonces, sí que tengo algo para sacar. Porque por lo menos guardé uno, que fue el que interrumpió en la entrada. ¿De acuerdo? Bien. ¿Se entendió el problema? ¿Se entendió cómo se encaró? ¿Ok? Bueno. Sí, decime.

Se ejecuta siempre que se haya un carácter. Sí. ¿Cuál? Pero si no entró nada, ¿vos tenés que sacar algo? ¿No? ¿Y entonces por qué querés ejecutar? O sea, si desde que vos prendiste tu máquina no llegó nada, no tengo nada para sacar. ¿No? Y la primera vez que llega un carácter, salía, no mandó, va a estar en true, con lo cual vas a guardarlo en la cola y enseguida lo vas a sacar. Está.

Capaz que es más óptimo poner un código acá que verifique en caso que sea no sé qué, entonces no guardarlo siquiera. Pero está. Hicimos una solución capaz menos elegante desde ese punto de vista, pero más efectiva. Especialmente porque no tenía lugar. Sí, pero eso no tiene sentido. ¿Cómo? ¿Cómo? ¿Cómo? Pero si no vino nada. A ver, si no viene nada.

¿Tu máquina qué tiene que hacer? Nada. ¿Y qué hace tu máquina? ¿Qué hace esta máquina cuando no viene nada? No hace nada. Está en el loop este. ¿O el true? True, true, true, true, true. Nada. Sí. Sacó todo. Vino, vino entre los caracteres, manchaste la cola, llegaste acá, pusiste...

No queda nada. Salida no mandó, igual true. Y no es preciso que se ejecute esto hasta que venga otro carácter. ¿No? Va a ir percalándose de cuándo se ejecuta el salida dentro de la entrada, cuándo se ejecuta el salida Pero esto no es en salida, dentro de entrada.

## 01:36:07 – 01:41:12

Esto es un código que simplemente manda. Es muy parecido a salida, pero no es salida. Hacen la misma cosa, pero conceptualmente esto no es una interrupción. Esto es un código dentro de entrada. ¿Te quedó más claro ahora? ¿Qué es lo que no entendés? ¿Eh? Ah, no sé lo que... Sí. No, esa fue la solución que propuso el otro compañero, yo le dije que eso no era contradictorio con la letra. Lo que tenemos que arreglar es, insalida cuando encuentra la cola vacía, termina sin hacer nada, o terminaba sin hacer nada.

Eso que provocaba, provocaba que nunca más se ejecutara. Porque nadie, hasta que nosotros agregamos aquel parte del código, había una sola parte del código que escribía en el registro de datos salida, esta. Y esta es condición necesaria para que luego haya interrupción. Si vos entrabas, como estaba escrito antes, entrabas acá, te salteabas esto y te ibas, nunca pasabas por un out a datos. Y, por tanto, nunca iba a interrumpir de vuelta. Ahora, le agregué un código parecido en la entrada. Quiere decir que como la rutina de entrada se ejecuta cuando llegan caracteres evento externo y que indica que tengo algo para hacer, llega un carácter y ahí en ese caso, si es el primer carácter y por lo tanto lo acabo de colocar en la cola y estoy en esta situación, La rutina de entrada es la que la escribe, la saca, lo pone en la cola y lo saca de la cola la rutina de entrada.

Es una especie de trampita a este esquema teórico que hicimos, muy elegante, pero que por la semántica de la interrupción tenés que hacer esta trampa para que funcione, si no, no funciona. Sí. Claro, el tema es, va a depender a qué velocidad lleguen las cosas y a qué velocidad podés sacarlas. Si vos llegas muy rápido, vas a ir acumulando. Y vas a ir sacando. Depende, porque acuérdate que la entrada va al doble velocidad que la salida. Entonces, potencialmente vas a ir acumulando. Sabemos que vas a ir acumulando por ciertos momentos del tiempo, porque se supone que quien diseñó esto te definió un largo para el buffer suficientemente grande como para que el sistema funcione.

Entonces vas a acumular, eventualmente hasta que se llene, pero a su vez la salida va a ir sacando. Y el problema se ocurre cuando saca todo y cuando estamos esperando una nueva láfaga. Ahí tenemos que tener este mecanismo para poder recuperar las interrupciones. Exacto. Vos con aquello lográs que la int de entrada despierte a las futuras insalidas. Y si se vuelve a dormir, aquella la vuelve a despertar. Se vuelve a reactivar el mecanismo de interrupciones y salidas. ¿Ok? Bueno, ¿se entendió esto? Sí. No, no, al final me decidí por poner solamente aquello.

Porque hay otra forma de hacer esto más elegante, que es en cada caso fijarse y decir, esta cosa está vacía, y hacerlo. Pero me di cuenta que había dejado muy poco lugar en el pizarrón, por lo menos, para hacerlo de esa forma. Entonces, me decidí por una solución que capaz que no es tan pura, pero es efectiva. Ah, perdón. Sí, me faltó un colchete. Tengo razón. Faltó ese corchete. Sí. Estaba mal puesto el corchete.

Este corchete va acá. O sea, está al mismo nivel que este if y que este if. O sea, son los tres if al mismo nivel. Por el siguiente ejemplo que vamos a poner, que calculo que no nos va a dar para terminarlo, pero por lo menos lo analizamos. Es un problema de examen, fresquito, es de julio de este año.

## 01:41:12 – 01:46:18

Y la letra del problema número 1 dice algo como esto. La empresa Porquelle... está ingresando en el mercado de radares de fiscalización de tránsito y ha diseñado el siguiente dispositivo para detectar velocidad excesiva y o cruce con luz roja. Había una fotito del aparatito, pero imaginen los que están colocando la Intendencia por allí, ¿no? El dispositivo consta de una cámara y sensores que permiten reconocer la matrícula del auto y la distancia a la que se encuentra de la ubicación del radar. Entonces, este dibujo no estaba, pero para hacerlo más rápido, es así.

Acá está el poste donde está la cámara mirando para allá. Los autos circulan para allá y acá hay un semáforo. Entonces, esta cámara va a controlar dos cosas. La velocidad de estos autos, la infracción por exceso de velocidad y la infracción de cruzar esta calle con Roja. El cruce de calle se encuentra a 25 metros del radar, o sea que esto de acá a acá es 25 metros, y la calle tiene 5 metros. Cuando un auto sobrepasa el límite de 72 kilómetros por hora, o cruza con roja, el sistema le toma una única fotografía con flash por cada tipo de infracción a los efectos de registrar la misma.

A ver, si el auto va a 72 km por hora, le tomo solamente, o más de 72 km por hora, le tomo solamente una foto. De hecho, yo lo voy a estar detectando durante un trayecto Y no voy a tomarle una foto cada vez que detecto que está a más de 72 kilómetros. Le tomo una foto y listo. Lo mismo con el cruce con la luz roja. Si el tipo se para en la mitad de la calle con la luz roja, no voy a tomarle foto, foto, foto, foto, foto, foto, que se mueva. No. Le tomo una y listo. Ahora, si hace las dos infracciones, tengo que tener una foto por la luz roja y una foto por la velocidad.

¿Ok? Bien. Se cuenta con las siguientes interrupciones, o sea, hay hardware que interrumpe, una se llama autodetectado y se ejecuta cada vez que una nueva matrícula es detectada por la cámara. En el puerto de entrada-salida de solo lectura de 16 bits en la dirección chapa, queda accesible un identificador numérico relacionado a la matrícula del auto detectado. O sea, esto solamente detecta que hay un auto y te da un identificador numérico asociado a su matrícula.

Ustedes saben que las matrículas nuestras ahora tienen letras y números. Esto solamente te entrega un número. Hace una función de hash sobre la matrícula y te entrega un número. Y timer, que es una rutina que se ejecuta a una frecuencia de 10 Hz. También esto es muy típico, contar con hardware de timer. Hardware de timer es un hardware que produce interrupciones periódicas a una cierta frecuencia o con un cierto periodo que es equivalente. ¿Qué quiere decir que interrumpe a una frecuencia de 10 Hz? ¿Cuántas veces interrumpe por segundo? Diez.

Eso quiere decir, o es lo mismo que decir que interrumpe 10 veces por segundo.

## 01:46:18 – 01:51:20

¿Ok? Bien. También se cuenta con los siguientes puertos de entrada-salida. Estas son las interrupciones. Estas son las interrupciones. Y ahora la entrada-salida es... un puerto de entrada-salida de 16 bits de solo escritura en la dirección leer distancia, donde se debe escribir el identificador del auto del cual se quiere saber la distancia a la que está del radar. O sea, yo escribo en ese puerto y el radar me va a decir a qué distancia está esa matrícula o ese identificador de matrícula.

Puerto de entrada-salida de 16 bits de solo lectura en la dirección decímetros. que contiene la distancia al radar del auto cuyo identificador se haya escrito previamente en el puerto en la dirección leer distancia. La distancia está expresada en décimas de metro, como el nombre de la dirección indica. Tener presente que por la manera en que está instalado el radar, los autos se alejan del mismo. El valor 0 en dicho puerto significa que el auto solicitado salió del alcance del radar. O sea que si el auto pasó y se fue lejos y el radar ya no lo ve, si yo pido la distancia a la que está ese auto, me va a devolver 0. O sea, a continuación leo en decímetros y me da 0.

Puerto de entrada-salida de 8 bits de solo lectura en la dirección semáforo. Esto es escritura. Esto es lectura. Semáforo. Es de lectura. Que indica qué luz está encendida para la calle que se controla. O sea, quiere decir que la luz en rojo en ese semáforo es el cruce prohibido, o sea, es lo que estoy controlando. El bit 7, el más significativo, indica el estado de la luz verde, el bit 6, el de la amarilla, y el bit 5, el de la roja. O sea, bit 7, verde, bit 6, amarilla, bit 5, roja.

Y finalmente tenemos un puerto o un registro de entrada y salida de 8 bits de solo escritura en la elección foto. Al escribir en este puerto, la cámara toma la foto con flash. En los dos bits más significativos se debe indicar la o las infracciones cometidas por el auto. En realidad es la infracción cometida porque dijimos que son separadas. El bit 7 en 1 significa cruce con roja, el bit 6 velocidad excesiva. Acá es el bit 7 roja, el bit 6 velocidad. Y la letra termina diciendo, se pide implementar en un lenguaje de alto nivel, preferentemente C... todas las rutinas necesarias del sistema de radar electrónico.

Se dispone de un procesador dedicado para la tarea. Se puede asumir que nunca existirán más de 50 autos en el campo de detección del sistema. Se entiende que se genera una infracción por velocidad si en cualquier momento se detecta una velocidad instantánea mayor o igual a la permitida. Ocurre una infracción de cruce con roja si detecta un auto en cualquier lugar de la calle que cruza mientras está en rojo el semáforo. O sea, la infracción de velocidad es, este auto en cualquier momento que esté bajo la visibilidad del radar, su velocidad instantánea calculada es mayor o igual a 72 km por hora, constituye una infracción. Y si este auto aparece en cualquier lugar de

## 01:51:21 – 01:56:40

la calle que está cruzando, mientras el semáforo está en rojo, es la infracción por rojo. ¿Se entendió? ¿Sí? Bien. ¿Cómo lo hacemos? Julio 2018. Fresquito. Repitamos la pregunta, seguimos corriendo, nos presentamos en diciembre. No, el auto detectado se ejecuta cada vez que una nueva matrícula, o sea, un auto con una matrícula nueva, está bien, si hay dos autos que hay una matrícula, se invoca dos veces, pero normalmente eso no pasa.

O sea, se invoca una sola vez por matrícula. O sea, tenemos un conjunto de dispositivos de entrada-salida, tenemos la forma de saber si el semáforo está en rojo, tenemos una lectura de radar que yo por cada... digamos, matrícula que yo le entrego, el radar me devuelve a qué distancia está. Tengo un puerto para sacar la foto y con un bit indico si la foto es por exceso de velocidad o es por roja. Entonces, mi sistema lo que tiene que hacer es sacar fotos, básicamente. ¿En qué condiciones tengo que sacar fotos? Cuando ocurran infracciones. Y el otro hardware que tengo es un sistema de cámara que me dice cuándo aparece por primera vez un auto en el rango de acción del radar.

Y tengo un timer que me hace ejecutar periódicamente, cada 100 milisegundos, una rutina de interrupción. Sí. Sí. Yo lo que hago es... Para usar el radar, yo tengo que escribir, en leer distancia, tengo que escribir el identificador numérico del auto. Y cuando yo hago eso, a continuación, si leo decímetros, me devuelve la distancia en decímetros de ese identificador. Y si la distancia que me devuelve es cero, quiere decir que ese identificador ya no está más accesible al radar.

Ya se fue lejos. ¿Cuál rutina? ¿Cuál rutina? Bien. Wildecímetros. ¿Ustedes se quedan esperando por cada auto para controlar cada auto? Avísenme dónde están en ese radar porque entonces veo a qué auto están controlando y yo voy como taponazo, no pasa nada. No me agarren. Si vos te quedás enganchado con un auto, hay varios carriles, ¿no?

O sea, vos engañaste justo al pobre Dominguero que salió a 35, ¿no? Así de pasito y te pasa una Ferrari a 140 y chau, la ignorás por completo. Vamos

## 01:56:40 – 02:01:39

a pensar un nivel de abstracción de vuelta superior. Está bien. Yo tengo que controlar el cruce con roja. ¿El cruce con roja qué significa? Significa que tengo que detectar una situación que ocurre en una especie de AND, ¿no? Entre que la luz está en roja y que del vehículo. Que esté a más de 25 y menos de 30. Si se dan esas dos condiciones juntas, eso es infracción. Perfecto.

Eso en algún lado tengo que hacerlo. ¿Qué más tengo que hacer? Tengo que calcular la velocidad. ¿Y qué dispongo para calcular la velocidad? Dispongo de distancia nada más. Nada más por ahora. y del tiempo. Entonces, lo que tengo que hacer es, dado que lo que yo tengo es un timer y algo que me mide distancias, puedo de alguna forma traducir la restricción de velocidad a una restricción ¿de qué tipo? De variación de la distancia entre ticks del timer. ¿No?

Dije que como la velocidad es instantánea, yo la velocidad en forma instantánea con mejor precisión que puedo lograr calcular, ¿cuál es? Es la que la gran unidad de mi base de tiempo me permite. ¿Cuál es la gran unidad de mi base de tiempo? A mí me interrumpen cada 100 milisegundos, o sea, voy a tener eso como base instantánea. Si el tipo subió a 120 y bajó a 60 en menos de 100 milisegundos, yo no tengo forma de darme cuenta. Eso es medio raro que pase, ¿no? Para empezar. Entonces, razonablemente, yo puedo convertir esa restricción, que es una restricción en velocidad, en distancia recorrida entre dos interrupciones del timer.

Bueno, podemos ver qué implica, pero vamos a tratar de entender qué tengo que hacer, qué es lo que tengo que hacer. La de la luz roja resultó más o menos fácil, lo que tengo que hacer es fácil, o relativamente fácil. La de la velocidad está un poquito más complicada, pero si lo traduzco a distancia entre dos ticks del timer, La condición esta de menor o igual a 72, o sea, o en realidad mayor o igual a 72 es multa. O sea, esto lo quiero traducir a algo que yo pueda manipular. Que lo que yo puedo manipular es distancia. Entonces voy a convertirlo a distancia relativa entre dos ticks del timer, entre dos interrupciones del timer.

Fíjense ustedes que si yo hago un diagrama en el tiempo, el timer me interrumpe acá, me interrumpe acá, me interrumpe acá, y entre estos dos, ¿qué hay? Hay 100 milisegundos, ¿no? O sea, tengo una base constante de tiempo que cada 100 milisegundos me genera una interrupción. Si yo de alguna forma puedo medir cuánto recorrió el auto entre este T0 y este T1, la velocidad que es igual es la distancia, o sea, el delta de distancia dividido T1 menos T0.

Esto es constante. para cada intervalo. Siempre es en milisegundos. Entonces, yo puedo convertir esto en una restricción de distancia entre tics. ¿Y cómo sería eso? Y bueno, podemos ver cuánto significa 72 kilómetros por hora. En 100 milisegundos. ¿Cuánto recorre un auto que va a 72 kilómetros por hora? En 100 milisegundos. ¿Y cómo hago esa cuenta?

## 02:01:44 – 02:06:44

Y bueno, 72 kilómetros por hora, ¿cuántos decímetros por hora son? Porque además la cuenta es en decímetros, porque lo que yo tengo para leer son decímetros. A ver, 72... Kilómetros es 1, 2, 3 para llegar a metros. Y para llegar a decímetros, un cero más. Si yo lo divido por la cantidad de segundos que tengo en una hora, ¿qué me da? ¿Cuántos segundos tienen ahora?

3600. ¿Esto qué me da? Esto me da 7200 dividido 36. ¿Esto qué es? 200. 200. O sea, que la velocidad límite son 200 decímetros por segundo. Y esto es equivalente a cuántos decímetros por tic. 20. Estos son 20 decímetros por tic.

Perfecto. Entonces, esta es posiblemente la parte más complicada del problema, que es traducir las restricciones que tengo a algo que pueda manejar con lo que dispongo. ¿No? Entonces, tenía una restricción de velocidad, la traduje en la restricción de decímetros, entre tics de un timer que también dispongo. Sí. ¿Cuánto es todo? 50. Bueno, y acá viene la parte de poner un poquito de suspicacia.

¿Para qué me habrán dicho que como máximo tengo 50 autos? Y porque en realidad, ¿qué voy a precisar yo? La parte de la luz roja, capaz que lo hago en forma instantánea. Porque es lo que ocurre ahora, pero esto tengo que saber cuánto había antes. Porque lo que me importa es la variación de decímetros entre un tic y el siguiente, y lo que el radar siempre me da es la distancia al radar, no la distancia relativa al último tic. Yo tengo que leer en un tic tengo que la distancia, guardarla y a su vez compararla con el tic anterior. Si lo hubo. ¿No? ¿Y cómo hago eso?

¿Qué preciso para tener eso? Preciso tener una estructura de datos que me permita guardar cosas tales como la distancia al radar del último tic. ¿Y qué tamaño tiene que tener esa estructura de datos, por lo menos? Tiene que tener 50 lugares. Porque lo que la letra me dice es, no hay más de 50 autos en la zona. También me dice algo la letra que me ayuda a manejar esa estructura de datos. ¿Qué me dice la letra? Exacto, que cuando se alejan del radar quedan en cero. Con lo cual... Digamos, lo que yo puedo hacer es usar ese cero como indicación de que ese elemento de la estructura está libre para ser utilizado.

Y simplificar la tarea de hacer una rutina de clean, pues ya tendría que hacer una estructura que tendría que acomodar, limpiarla. Esas cosas no se hacen cuando estoy escribiendo código para máquinas de este tipo. O sea, siempre piensen que estas cosas son, tienen que ser muy simples. Porque esto tiene que ser muy rápido. Esto tiene que volar. Sí, eso te pasa. Pero eso es más eficiente que estar acomodando las estructuras, limpiando, haciendo... Porque acá uno empieza a fantasear y hace listas y cosas encadenadas. No, no, no, nada de eso.

## 02:06:44 – 02:11:44

Olvídense. Esto es... Tablas o Arrays. Punto. Nada de estructuras complejas. En esta asignatura no hay estructuras complejas. Punto. Sí, acá lo que conviene es tener... Se puede hacer, sí, Arrays 2.0. Acá lo que conviene hacer es definir un elemento, definir un struct que tenga los datos que es preciso mantener del auto. ¿No? ¿No?

Tengo que mantener, ¿qué tengo que mantener en el auto? La chapa, o sea, el identificador numérico asociado a la chapa. Tengo que guardar la última distancia. ¿Y qué más me va a convenir guardar? Si saqué foto o no, exactamente. ¿Por qué? Para evitar sacar otra foto. ¿Qué? Para cada elemento. Para cada caso puedo hacerlo en forma independiente, pero como te fijás que tiene unos bits, capaz que puedo hacer un truquito y usar un solo byte.

Entonces, efectivamente, lo que vamos a hacer es definir una estructura que vamos a llamarle, acá en la solución le habíamos puesto autos. Una struct. que tiene un int la chapa, o digamos, chapa, tiene un int que es la posición y tiene un... Vamos a hacerlo separado, char... Char cruce roja y Char velocidad excesiva.

Y esto es autos de 50. Sí, sí, sí. Eso no es el problema. Son a raíz multidimensionales, en definitiva. Te podemos saber que estos son muy fáciles de pasar al lenguaje de máquina, inclusive, porque es simplemente calcular el tamaño de la estructura y moverte en la memoria con el tamaño de la estructura. Es bastante sencillo. Si ya manejás aritmética de puntero o cosas de ese estilo, se te podría complicar un poquito, pero así está bien. Entonces, esta estructura me va a servir para mis fines.

Y ahora vamos a programar. Antes de programar, pensemos brevemente. ¿Qué estrategia de programación les parece a ustedes de seguida? O sea, es máquina dedicada, puedo seguir cualquier estrategia. A ver, la esencia de la detección está en el timer, porque es la que fija la variación, donde yo voy a calcular la variación... Voy a actualizar los datos de distancia. Entonces, parece razonable, nuevamente, al igual que el ejemplo anterior, parece razonable que pongamos la lógica en las rutinas de interrupción. Y el programa principal no haga prácticamente nada más que inicializar. Entonces, escribamos las rutinas de interrupción.

¿Qué tiene que hacer... la rutina autodetectado la rutina autodetectado que tiene que hacer exactamente tiene que insertar un auto en la estructura Y para hacer eso, como dice el compañero, tengo que recorrer el array hasta encontrar un lugar libre.

## 02:11:44 – 02:16:46

¿Cuál será un lugar libre? Aquel que tenga qué condición. Posición cero, porque dijimos que es la que está fuera de distancia. Entonces, lo que voy a hacer es... Vamos a definir un índice y voy a hacer el índice igual cero y voy a hacer un while y menor que 50 y y auto auto de i punto posición distinto de cero ¿qué hago?

hago i++ y con eso salgo de este while usé i menor que 50 por proligidad porque si bien la letra me asegura que no se va a dar la condición por las dudas, programación defensiva no está de más en esto entonces si i es distinto de 50 entonces lo que hago es insertar el auto en la estructura. ¿Cómo hago para insertar el auto en la estructura? Bien, lo que hago es auto.di.chapa es igual a IN de chapa, auto de I punto, como puse, cruce con roja, igual false, auto de I punto velocidad excesiva, Es igual false.

Y finalmente, ahí tengo un detallecito. Bueno. El tema es que capaz que haber usado el 0 como marca de que no está, no es la mejor idea, porque posiblemente cuando detecte el auto se considera que está a la distancia 0 del radar. Eso es algo que uno podría suponer. De hecho, lo aclaramos en el momento del examen porque nos decía la letra. Entonces, en realidad, lo que conviene es usar un menos 1 acá como marca de no está. y acá inicializar en cero punto posición igual cero para que estemos indicando eso.

Esta es la rutina de introducción de autodetectado. Ya me estoy pasando la hora así que hacemos brevemente la rutina del timer. Bien, ¿qué tiene que hacer el timer? O sea... Tengo que actualizar los datos en la estructura, tengo que verificar si se cumplen las condiciones de multa y multar. ¿No? Y sacar la foto. Tengo que hacer todo, básicamente, en el time.

## 02:16:46 – 02:21:45

Entonces, ¿para eso qué tengo que hacer? Y bueno, tengo que también recorrer la estructura, ¿no? Y entonces... Para cada auto, o sea, para cada lugar de la estructura que no esté libre, tengo que procesar. Entonces, pregunto primero si auto de i.posición está distinto de menos 1. Entonces, en este caso, tengo que procesarlo. Entonces, ¿qué hago? Y bueno, por ejemplo, voy a leer la nueva posición. Con la nueva posición voy a hacer dos cosas.

Voy a verificar que no se cumpla la condición de roja y voy a verificar la condición de velocidad comparando, o sea, restando la anterior. Entonces, ¿qué tengo que hacer? Tengo que hacer un out a leer distancia. ¿Qué tengo que poner acá? Tengo que poner la chapa, ¿no? Luego que puse ese auto en la distancia, ¿qué voy a poder hacer? Voy a poder leer... nueva pos, nueva posición es igual in de decímetros. ¿Qué puede suceder en este caso?

¿Qué me puede devolver me puede volver cero, entonces tengo que verificar if nueva posición igual cero entonces lo que tengo que hacer es auto de i punto posición igual menos 1, o sea, lo pongo en libre, en lugar. Y si no, en el else, lo que tengo que hacer es calcular ahora las dos condiciones. Tengo que verificar las dos condiciones.

Entonces, primero pregunto, if nueva posición Mayor o igual a 25 era, ¿no? Si no me equivoco. Y... 20 era... No, el cruce se encuentra a 25 y tiene 5. O sea, es 25 y la nueva posición... es menor o igual que 30. Entonces, si se dan esas dos condiciones, ¿qué sucede? Perdón, tenés razón, ¿sí? Porque son decímetros.

250 y 300. Buena observación. Porque lo que me devuelve posiciones es decímetros. Si se cumple esa condición, ¿qué tengo que hacer? Primero tengo que fijarme si ya lo multé. Porque si ya lo multé, no tengo que sacar foto. Entonces, en ese caso hago if auto de i punto cruce con roja cruce roja cruce roja en realidad lo que vamos a hacer es preguntar por el negado de este

## 02:21:47 – 02:26:47

en caso que no lo haya multado tengo que poner auto de i punto cruce roja ¿Lo tengo que poner dentro? Ah, perdón, sí, no, faltó acá. Perdón, teníamos totalmente razón, pero eso faltó acá. Tengo que ver que esta condición se cumpla y a su vez se cumpla, ¿cuál condición? El bit 5 está en 1. O sea que, in semáforo, and. ¿Qué máscara? ¿Cuál es la máscara para el bit 5?

20, ¿no? 0x20 sea igual a 0x20. Y ahora sí, si se le da que la posición está entre 250 y 300 y además la luz está en roja, se configura la infracción. Con lo cual, si todavía no lo multé, voy a multarlo haciendo out en foto de... No me acuerdo cuál bit prendía. Era... el bit más significativo, o sea tengo que mandar un 0x80.

Entonces, ahora estoy abajo de este if, ya pregunté si la condición de la roja se cumplía y ahora voy a consultar la distancia. Entonces, ¿qué tengo que hacer? If nueva posición menos auto de i punto posición mayor o igual que 20, ¿Qué tiene que suceder? Tengo que verificar si ya la multé.

If not auto de i punto velocidad excesiva. En este caso pongo auto de i punto velocidad excesiva. Excesiva, igual true. Y lo que hago es out, foto, 0x40. ¿OK? ¿Y luego qué hago? Actualizo la posición con la nueva posición, porque ya le hice el cálculo, así que ahora puedo hacer autoDI, punto posición, igual, nueva posición.

Y acá termino el for y termino la rutina. Sí. Sí. Sí. El true es 1. Está esa conversión. Bien. ¿Y qué faltaría hacer? Faltaría solamente hacer el main. Si me dan un minutito, hacemos el main. Podríamos hacerlo por acá.

¿Eso supone que cada vez que distancia un auto está exactamente a distancia cero de la cámara? Sí, sí. Está suponiendo eso, exactamente. Bueno, lo que tengo que hacer es instalar las introducciones. Tengo que inicializar la estructura.

## 02:26:48 – 02:28:41

La única parte que me interesa inicializar, porque esta estructura se inicializa sola ya, Lo que tengo que inicializar... Igual 0, i menor que 50, i más más. Tengo que poner autos de i punto posición al menos 1. Porque de esta forma dejo todo el mundo libre. Fíjense que acá yo inicializo después cada una de las... Los lugares libres le pongo el valor en cero, el true y todo lo demás. Pongo el enable. Y pongo el while true. Para el loop infinito.

Y terminé. Esto como muchas veces pasa... algunas veces pasan los exámenes, lo que había que escribir de código era muy chico, o sea, entra en una página, o sea, podés escribir una página más todo esto, pero llevaba pensar un rato. O sea, ustedes se van a encontrar con dos tipos de problemas siempre, ¿no? Los problemas que el código, una vez que uno lo piensa, es muy cortito, o... en los otros problemas donde no hay mucho que pensar y simplemente hay que escribir. Este era del primer tipo, donde, digamos, pensando un poquito cómo armar la estructura de datos y cuáles eran las condiciones, luego el código era muy sencillo. ¿Preguntas?

Nos vemos el lunes. Buen fin de semana.
