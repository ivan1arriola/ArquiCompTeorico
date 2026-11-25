---
id: "T09_2022_clase_20_jerarquia_de_memoria"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T09"
tema: "Rendimiento, pipeline, superescalares y jerarquía de memoria"
tipo: "teorico_2022"
anio: 2022
numero: 20
titulo: "Clase 20: Rendimiento y optimización II (Jerarquía de memoria)"
duracion: "02:19:34"
fragmentos: 28
subtitulos: 1844
palabras: 13706
fuente_vtt: "OpenFING/Teorico_2022/vtt_originales/2022_clase_20_jerarquia_de_memoria.vtt"
archivo_jsonl: "OpenFING/Teorico_2022/2022_clase_20_jerarquia_de_memoria_fragmentos.jsonl"
fuente_drive: "https://drive.google.com/file/d/1YhYy9oOziNQqscmMorRtx9KYkn_sdYw2/view"
---

# Clase 20: Rendimiento y optimización II (Jerarquía de memoria) (2022)

- **Tema:** T09 — Rendimiento, pipeline, superescalares y jerarquía de memoria
- **Tipo:** Clase teórica (2022) | **Año:** 2022 | **Duración:** `02:19:34` | **Fragmentos:** 28 | **Palabras:** 13706
- **VTT original:** `OpenFING/Teorico_2022/vtt_originales/2022_clase_20_jerarquia_de_memoria.vtt` | **JSONL RAG:** `OpenFING/Teorico_2022/2022_clase_20_jerarquia_de_memoria_fragmentos.jsonl`

> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:01 – 00:05:00` | 576 | Bueno, se acuerdan que la vez pasada les comentaba que estos dos últimos te... |
| `p002` | `00:05:05 – 00:10:08` | 582 | ¿Eran más baratas las dinámicas? ¿Por qué? No, no era por eso. La afirmació... |
| `p003` | `00:10:09 – 00:15:03` | 544 | memoria flash. ¿Se acuerdan que también estudiamos la evolución de las memo... |
| `p004` | `00:15:09 – 00:20:06` | 451 | En gigas o decenas de gigabytes. O sea, cuando yo compro una computadora ho... |
| `p005` | `00:20:10 – 00:25:11` | 512 | Mismo la memoria de caché originalmente nació como una única memoria de cac... |
| `p006` | `00:25:11 – 00:30:08` | 545 | disco. Ese mecanismo de paginado para implementar los sistemas de movilidad... |
| `p007` | `00:30:12 – 00:35:12` | 544 | ¿Por qué? Bueno, porque uno programa normalmente... digamos, en función de ... |
| `p008` | `00:35:12 – 00:40:17` | 579 | Proporcionalmente inverso. No. Si lo sumaste da 1. O sea, entre no encontra... |
| `p009` | `00:40:17 – 00:45:18` | 479 | Poder trabajar sobre el hit time, pero eso me va a implicar costos. Y tambi... |
| `p010` | `00:45:20 – 00:50:26` | 559 | Y entonces lo que yo hago es accedo primero al A y después no accedo al A d... |
| `p011` | `00:50:26 – 00:55:21` | 567 | que maneja todo esto y un banco de memoria que oficia como memoria de caché... |
| `p012` | `00:55:27 – 01:00:27` | 535 | corresponde a la línea. Y normalmente la línea son varias palabras de la CP... |
| `p013` | `01:00:27 – 01:05:25` | 467 | cuando el beneficio logrado no guarda mucha relación con el costo de haber ... |
| `p014` | `01:05:29 – 01:10:32` | 502 | Entonces, de acuerdo con esa relación, también tendré distintos niveles de ... |
| `p015` | `01:10:34 – 01:15:32` | 422 | la línea de la calle, escribe la línea en la memoria y después recién la re... |
| `p016` | `01:15:35 – 01:20:41` | 492 | la dirección de memoria que presenta la CPU, voy a tener tres campos defini... |
| `p017` | `01:20:41 – 01:25:40` | 409 | Entonces, lo que me define esto que está acá, esto me identifica cuál de es... |
| `p018` | `01:25:42 – 01:30:43` | 478 | tiene... Una memoria de tags. Cuando ocurre un miss y voy a la memoria y me... |
| `p019` | `01:30:44 – 01:35:45` | 513 | del orden de 64 kilobytes una porción del código de la otra porción de códi... |
| `p020` | `01:35:45 – 01:40:52` | 417 | El tamaño es el tamaño de la memoria, es la cantidad de líneas por el tamañ... |
| `p021` | `01:40:53 – 01:45:53` | 415 | de la dirección se le presenta a esta memoria asociativa y de ella obtiene ... |
| `p022` | `01:45:54 – 01:50:55` | 474 | Y entonces, tengo esta acá. Tengo este acá. Y ahora. Este que está acá a la... |
| `p023` | `01:51:12 – 01:56:11` | 434 | Sí, claro. Y por qué no? Quieres ahorrar algún bit por ahí? Bien, a ver. De... |
| `p024` | `01:56:13 – 02:01:14` | 494 | que es el usado menos frecuentemente. Ahora no importa cuánto hace que lo a... |
| `p025` | `02:01:15 – 02:06:17` | 614 | lógica en el manejo de la información que está almacenada en la calle. O se... |
| `p026` | `02:06:20 – 02:11:19` | 415 | El DMA escribe en... Línea de memoria que está en caché. O sea, hay un acce... |
| `p027` | `02:11:20 – 02:16:21` | 382 | la escribe en la memoria y libera el bus para que el DMA siga adelante. Con... |
| `p028` | `02:16:22 – 02:19:34` | 305 | que es escribir en línea que está callada en el otro CPU con política Ray-B... |

---
## 00:00:01 – 00:05:00

Bueno, se acuerdan que la vez pasada les comentaba que estos dos últimos temas que estamos viendo esta semana corresponden a aspectos que podríamos decirles avanzados o que van más allá de lo básico de la arquitectura de Walt Newman, que es lo que habíamos estado analizando y estudiando hasta el momento. y en particular tienen que ver con aspectos de rendimiento o aspectos de cómo lograr que una computadora, en particular la CPU en el caso de la vez pasada, ahora ya con el tema de hoy es un concepto un poco más amplio que tiene que ver con la computadora en su conjunto, como una computadora es capaz de ejecutar más rápido los programas con todas las salvedades que mencionamos la vez pasada, hay que tener en consideración cuando se dice esto de ejecutar más rápido, porque es un tema bastante, bastante, digamos, polémico, por lo menos, comparar los rendimientos de las computadoras es todo un arte y de eso hoy, por ejemplo, más adelante, cuando demos el concepto, vamos a mencionar un ejemplo al respecto.

El otro día, nos abocamos a la tarea de cómo poder ejecutar más instrucciones por ciclo de máquina, por ciclo de reloj. Si bien no modificamos o no planteamos cómo mejorar o cómo disminuir la cantidad de ciclos de reloj necesarios para ejecutar una instrucción, vimos que la técnica de PyBlan que se aplica cuando hay determinadas condiciones y tiene cierta efectividad en función de todos los obstáculos que se pueden presentar para el buen desempeño del pipeline y cómo están resueltos esos obstáculos, lo que mejoran es la capacidad de producción de la CPU respecto a las instrucciones, que son su materia prima, por decirlo así.

Entonces, mejoramos la cantidad de instrucciones por ciclo de reloj. que se podían ejecutar. Hoy vamos a ver otro aspecto que incide directamente en la capacidad de proceso de las computadoras. Porque en definitiva, las instrucciones y los operandos están almacenados en la memoria. Yo tengo que ir a leerlos a la memoria para poder procesarlos, con lo cual Yo podría tener el mejor piling del mundo, los mejores recursos de hardware en la CPU, toda la predicción de salto que se les ocurra. Si mi memoria es muy lenta y tengo que esperar mucho para leer la memoria, para poder acceder o para poder escribir, porque también eso afecta, voy a ver...

afectada la capacidad de producción, esa capacidad de ejecutar instrucciones que en definitiva nos lleva a determinar el rendimiento, la performance de una computadora. Y entonces vamos a estar primero introduciendo el concepto este de jerarquía de memoria, que es el título de este capítulo. Y tiene que ver con lo siguiente. Nosotros ya aproximamos. Cuando vimos memorias, ¿se acuerdan que mencionamos? Ok, las memorias SRAM, las que terminaron siendo llamándose Static RAM, que ustedes ya estudiaron, o sea que van a poder responder fácilmente esta pregunta. ¿Cómo se comparaban o cómo se comparan con las DRAM, con las Dynamic RAM?

Si yo comparo esas dos tecnologías, ¿qué puedo decir de una y de otra? Estoy bien a punto que fue una pregunta de parcela, así que espero que lo sepan contestar. Sí, la dinámica tiene un refresh. Bien, ¿alguna otra característica? ¿No? La dinámica tiene un refresh, punto. Ya está, terminé. Me retiro. ¿Nadie más? Lo único que se le ocurrió al compañero es mencionar que la dinámica tiene refresh. Que es correcto, es correcto.

¿Algo más?

## 00:05:05 – 00:10:08

¿Eran más baratas las dinámicas? ¿Por qué? No, no era por eso. La afirmación tuya es correcta, la justificación no. O sea, las de RAM somos baratas, pero por una razón distinta a la que decís. ¿Por qué? Y la estática también. La estática, en base a qué se construían, qué son en definitiva. O si quieren, al revés, capaz que se acuerdan más de la dinámica. ¿Dónde se almacenaba la información en la dinámica? la carga residual, o sea, en un capacitor residual que hay que almacena carga en transistor.

¿Y las estáticas? En FIFLOPS. Habíamos dicho, en el mejor diseño electrónico, ¿cuántos transistores se precisaban para almacenar un bit en un FIFLOPS? ¿Se acuerdan? Seis. 6 era el mínimo electrónicamente razonable de almacenar un bit. En cambio, la dinámica en principio almacena un bit en un transistor. Por lo tanto, la densidad de las dinámicas es 6 a 1. A una misma tecnología de fabricación somos baratas, simplemente porque almacenan más. La relación megabyte o gigabyte o kilobyte, lo que quieran, es mejor para la dinámica.

O sea, que en principio parece que eran mejores, pero ¿qué contrapartida tienen? Sí. Sí, es el refresh que mencionó el compañero. Pero eso en principio es un problema del diseñador de la máquina. Eran más lentas. Exacto. Son más lentas porque en particular, ¿se acuerdan cómo se acceden? con el CAS y el RAS. O sea, yo para acceder a un bit tengo que presentar dos direcciones, la parte baja y la parte alta de dirección que se van a una matriz y de eso accedo.

Entonces, solamente por esa razón son más lentas que las memorias estáticas. Además, por el tipo de transistor que se usa, y ahí sí es lo que vos mencionabas, son incluso un poco más lentas porque tienen que usar un transistor que que justamente tenga mucha carga, tenga mucho condensador o capacitor parásito para poder almacenar la carga y eso repercute en la velocidad del transistor. Bien, fenómeno. Entonces, ya en este concepto vimos en su momento que en memorias hay una solución o compromiso entre el tamaño y la velocidad, entre el costo y la velocidad. Las que son más baratas y tienen más capacidad y por tanto cuestan menos dólares o menos pesos por bit almacenado, son normalmente más lentas.

Las que son más baratas son más lentas. Y eso pasa en todo el ecosistema de memoria que no se limita a la memoria principal, que es la memoria donde ejecuto los programas de donde voy a buscar las instrucciones de donde voy a buscar esperando. Porque en las computadoras también tenemos las llamadas memorias secundarias. Que son memorias, por ejemplo, que permiten almacenar en forma permanente los programas que voy a correr en esa computadora. Ustedes se acuerdan que la memoria principal, la llamada memoria RAM en las computadoras. ¿Qué sucede cuando yo pago la computadora?

se borra. No queda nada. Entonces, si yo solamente tuviera memoria de ese tipo, cuando enciende la computadora no tendría nada. Cada vez que la apago tendría que programar todo de vuelta, cargar el programador de vuelta a mano y ahí recién podría ejecutar y cuando apagara se perdía todo. Por eso se usan memorias que permanecen. Típicamente los discos. que son memorias de tipo, originalmente eran sistemas más complicados, pero después pasaron a ser básicamente memorias electromagnéticas y que después evolucionaron a memorias ópticas y que últimamente directamente pasaron a ser memorias de tipo electrónica, de tipo

## 00:10:09 – 00:15:03

memoria flash. ¿Se acuerdan que también estudiamos la evolución de las memorias hasta llegar a la memoria flash. La evolución de las ROMs, que está bien, si yo puse una ROM en una computadora, fenómeno, no pierdo el programa, cuando la enciendo tiene el programa. El problema que tenía la ROM es que ese programa no se puede modificar, no se puede upgradear, no puede actualizarlo. Entonces habíamos evolucionado a la EEPROM, a la EEPROM, a la EEPROM y finalmente a la flash, que hoy en día es muy habitual encontrar Flash usándose como discos duros. Que ahí se va a almacenar, en definitiva, los programas y los datos permanentes.

Por ejemplo, el resultado de una ejecución de un programa, bueno, va a generar un archivo de salida donde voy a guardar los datos procesados en el disco duro para que procesarlos más tarde de otra forma o, digamos, tenerlos disponibles. Entonces, En función de los tiempos, o sea, naturalmente los discos duros son memorias mucho más lentas que las memorias electrónicas que puede usar. Capaz que la memoria flash es un poquito más rápida que un disco duro, pero igual todavía está lejos de tener la velocidad que puede tener la memoria principal. Y a su vez la memoria principal, ¿se acuerdan que dijimos?

es más lenta que una memoria muy particular que se pone dentro de la CPU justamente para que sea más rápida. ¿Y cómo se llama esa memoria particular que va dentro de la CPU? El banco de registros. Los registros son una memoria rápida, que por ser rápida es cara y por lo tanto, bueno, va alojada ahí bien cerquita de la CPU para que ni siquiera los cables y la velocidad de luz sea un... una barrera para tener la mejor performance, el mejor tiempo de acceso a esa memoria. Entonces, en función de, por un lado, el tiempo que yo demoro en poder acceder a un dato en esas memorias y también, de alguna manera, en función del costo y en función del volumen de almacenamiento que puedo lograr, Se arma una pirámide, podemos decir una jerarquía, donde en la parte más arriba de esa jerarquía yo voy a tener los registros.

Los registros son memorias que andan en el orden de los 10 nanosegundos, más o menos, O sea, 10 por 10 a la menos 9 segundos es lo que demoro entre que yo accedo a un registro y el registro me devuelve la información que contiene. Esos registros que son en el CPU, están hechos típicamente con FIFLOPS, o sea, son memorias estáticas, en definitiva, de tipo LATCH. Y registros, ahí, son, pongámosle... decenas de bytes. Pensemos en registros de 32 bits. En un procesador RISC tenemos 32 registros de 32 bits. Son 32 por 4, 128 bytes dedicados a hacer registros, digamos.

O sea, son muy rápidas, pero son relativamente escasas en la cantidad. Después por aquí, vamos a dejar un huequito por ahora, aparece la memoria principal. La llamada memoria RAM de las computadoras. Actualmente, pongámosle que una memoria principal debe andar del orden de 100 a... 500 nanosegundos. Esto también varía mucho. Esto va cambiando año a año porque la tecnología se va superando. Y la diapositiva principal hoy anda, pongámosle, en

## 00:15:09 – 00:20:06

En gigas o decenas de gigabytes. O sea, cuando yo compro una computadora hoy, bueno, razonablemente, no sé, la compro con 4, con 8, con 16 gigas. Son las configuraciones típicas. Hoy casi no se compra en máquinas con menos de 4 gigabytes de memoria principal. Después... Tenemos los discos. Los discos, los velocidades de acceso andamos en los 10 milisegundos. Capaz de acá fui muy optimista en la vida principal. 500 nanosegundos capaz que es muy poco. Vamos a ver que va de los 100 nanos.

a los 10 micros. Los discos, hoy por hoy, estamos hablando de centenas de gigas hasta, pongámosle, teras. O sea, terabytes. Hoy podemos comprar discos de 4 terabytes, de 8 terabytes, capaz que alguno más grande, inclusive de 12 terabytes. Y normalmente los discos más chicos que hay hoy disponibles son de algunas centenas de gigabytes. Capaz que si voy a discos de estado sólido, o sea discos flash, Hay todavía en el mercado alguno que es pata por debajo de los 100 GB, pero serán de 80, serán de 60 GB.

Y finalmente, no hay que despreciar, dijera Tannenbaum, las cintas. Las cintas tienen... Tiempos de acceso del orden de segundos, de 1 a... No sé, 100 segundos pueden llegar a ser, depende de cosa sea, también están los robots. Pero claro, esto está en... Centenas o más de terabytes. Y a su vez... Lo que sucede también es que cuando yo voy bajando en esta jerarquía, el costo por byte almacenado o por bit almacenado, en definitiva, va bajando significativamente.

O sea, hoy te puede suceder, no sé, que un buen banco de memoria de 16 gigabytes te cueste más o menos lo mismo que un disco de un par de teras. Dependiendo, por supuesto, de las marcas y algunas otras características, pero en definitiva uno ve que uno tiene, no sé, 100 veces la capacidad del otro y el precio es el mismo. O sea que el precio en un nivel de esta jerarquía puede ser 100 veces mejor en relación a lo que almacena, que la jerarquía superior. Pero a su vez, si ven, las velocidades también cambian drásticamente. O sea, estamos hablando de saltos que pueden ser de tres órdenes de magnitud, con lo cual el problema de dónde guardo las cosas no es un problema menor.

Y para cubrir este gap, que está por acá, entre los registros y la memoria principal, apareció hace muchos años una memoria especial que la vamos a estudiar al final de esta clase, que es la llamada memoria caché. Y la memoria caché ALDA accesos de entre 10 y pongámosle 50 nanosegundos. Y acá está el orden de los kilobytes a megabytes.

## 00:20:10 – 00:25:11

Mismo la memoria de caché originalmente nació como una única memoria de caché. y ha ido evolucionando en el tiempo y hoy por hoy es normal encontrar que las computadoras tienen tres niveles de memoria caché. Lo que se llama caché L1, L2 y L3. El caché L1 es de algunas decenas de kilobytes. Son de las decenas de kilobytes. El L2 es de centenas. Acá cuando pongo 10 no es que es 10, es decenas de. Lo mismo que pongo 100. Y L3 en megabytes.

Hoy típicamente los cachés de nivel L1, las memorias caché nivel L1 y L2, están dentro de la pastilla del CPU. O sea, están dentro del mismo chip. y el L3 sigue estando fuera, están digamos en la motherboard, por decirlo así, junto o cercano a los bancos de memoria. Y justamente la idea de utilizar este concepto de jerarquía de memoria es para encontrar una solución de compromiso entre el costo de la memoria que preciso y el rendimiento que puedo obtener. Por supuesto, si yo construyera mis máquinas con la memoria principal que tuviera la misma velocidad que los registros de 19 segundos, sería fantástico.

Volaría todo. Sería buenísimo. Sería rapidísimo. Pero me costaría muy caro. por aquello de que la memoria estática es mucho más rápido, pero mucho más cara que la memoria dinámica. La memoria principal se tiende a hacer con memoria dinámica en alguna de sus variantes actualmente DDR3, DDR4, próximamente DDR5, capaz que ya hay alguna por la vuelta. Entonces, como la memoria principal se hace normalmente, ¿por qué se hace normalmente con memoria dinámica? Porque es más barata.

Y yo quiero tener 8 GB de memoria, si la hiciera con memoria estática y con memoria de 10 nanosegundos, digamos, de tiempo de acceder a ella, me saldría carísimo la computadora. Entonces, esta solución de compromiso, que después vamos a profundizar más adelante, es la memoria de caché, aplica una idea que es fundamental en este sistema jerárquico. Bueno, ¿qué voy a hacer? Yo voy a mantener copias de la información que más uso en las capas superiores de la jerarquía, porque si es la información que más uso de alguna manera, voy a tener mejor rendimiento, hago una solución de compromiso entre la cantidad que puedo guardar y el tiempo de acceso a esa información que voy a poder tener.

Y esa solución de compromiso, en definitiva, se basa en lo que se llama el principio de localidad. Es decir, la posibilidad de tener una memoria caché o tres niveles de memoria caché, o tener estructuras de disco que me permitan almacenar más allá de la capacidad de memoria principal, Los sistemas operativos, ustedes van a ver el año que viene, implementan el concepto de memoria virtual, por lo cual, en realidad, las computadoras hoy, en cada instante del tiempo, están ejecutando programas que si uno suma la ocupación de memoria de cada uno de ellos, supera la memoria física disponible.

Y eso lo hace con un sistema que se llama sistema de paginado, que tiene que ver el

## 00:25:11 – 00:30:08

disco. Ese mecanismo de paginado para implementar los sistemas de movilidad virtual, como el mecanismo de movilidad calle, buscan el mismo objetivo, esa solución de compromiso que mencionaba hace un rato, entre el costo del almacenamiento y la velocidad de acceso a la información. Y se basan en este principio de localidad, que básicamente dice que los programas en promedio tienden a usar información que se ha usado recientemente. O sea que, digamos... Hasta se podría generalizar y decir, tienden a usar información cercana. Y el principio tiene dos variantes.

La llamada localidad temporal y la llamada localidad espacial. ¿Qué dice la localidad temporal? El principio localidad aplicada a la localidad temporal dice, bueno, si en este momento la CPU accedió a este dato, es razonable pensar que dentro de poco va a acceder de nuevo a ese dato. O sea que no en mucho tiempo es razonable pensar que ese dato va a ser utilizado nuevamente. Y la localidad espacial, el principio indica que si la CPU accedió ahora, en este momento, a este dato, es razonable pensar que en breve va a acceder a datos que están cercanos en las direcciones de la memoria, próximos a esta posición que estoy accediendo a este momento.

Son los dos principios. que en definitiva llevados al macro tiempo, dicen que en el macro tiempo la CPU ejecuta básicamente, hemos dicho, trabaja básicamente en la misma área de memoria. Ya sea porque vuelva a trabajar sobre los mismos datos o instrucciones o porque trabaja en cosas cercanas. Entonces, si uno piensa, esto es bastante razonable, ¿no? En particular porque las técnicas de programación desde hace mucho tiempo se basan en lenguajes de qué tipo. ¿Cuáles son los lenguajes que han estudiado ustedes hasta ahora? El Pascal, el C, el Python, no sé, todos esos que han visto por ahí.

¿Qué? De alto nivel. Sí, estoy hablando siempre de lenguajes de alto nivel. El C, el C++. son imperativos. ¿Y qué más? Pueden ser compilados o no, pero sí, supuestamente que son compilados. Estructurados. Exactamente. Son lenguajes estructurados. Y en particular, las estructuras de control típicas son los bucles, ya sea la estructura for, la estructura while, el do and till.

Son estructuras repetitivas. donde nomás viendo eso uno ve que las instrucciones van por un lado, la instrucción más probable que voy a ejecutar es la que viene a continuación en la memoria, o sea que está próxima en la dirección y como es un loop es razonable que dentro de poco tiempo vuelva a usar, vuelva a trabajar sobre la misma instrucción. A su vez los tipos de datos sobre los cuales trabajo muchas veces son o arreglos o matrices, o sea, arreglos n-dimensionales, con lo cual nuevamente se aplica de que los datos que yo accedo son cercanos en geografía, por decirlo así, en direcciones a los que estoy trabajando en este momento.

Con lo cual, los programas escritos en lenguajes estructurados cumplen razonablemente el principio de localidad. Por supuesto que yo siempre puedo escribir un programa, aunque use un lenguaje de tipo estructurado, puedo escribir un programa que no cumpla nada de esto. O sea, esto es así, sí. Es así y se puede hacer. Lo que pasa es que normalmente no se hace.

## 00:30:12 – 00:35:12

¿Por qué? Bueno, porque uno programa normalmente... digamos, en función de las cosas que son las buenas prácticas. Y yo si bien un loop lo podría hacer un for, lo podría hacer copiando el código tantas veces como es el bucle del for, la cantidad de condiciones del for, y hacerlo todo lineal, sin bucle, Con lo cual no tendría ningún principio de localidad porque todo sería, o sea, si bien también espacial se podría decir que sí se cumple, la temporal no se cumple porque yo sigo largo y no vuelvo al principio a hacer el bucle. Bien, si bien entonces decía, pueden existir programas que no lo cumplan, estamos hablando del promedio de los programas y entonces cuando yo introduzco una memoria con una memoria caché que vamos a estudiar en breve esto le estoy permitiendo que a ese promedio de los programas le estoy permitiendo aprovechar este principio y estar accediendo a información que va a estar almacenada en una memoria mucho más rápida que Lo que sería si tengo que recurrir a la memoria principal.

¿Se entendió esto? ¿Sí? Bien. Antes de seguir vamos a... a introducir algunos términos que vamos a estar usando en este tema. Vamos a hablar de hit. Yo voy a decir que tengo un hit cuando el dato que busco lo encuentro en el nivel de la jerarquía al cual fui a buscarlo. Eso es un hit. Por ejemplo, yo fui a buscar el dato a la memoria de caché y está en la memoria de caché.

Yo fui a buscar el dato a la memoria principal y está en la memoria principal. Yo fui a buscar el dato al disco y está en el disco. Bueno, en la cinta supuestamente ya está y siempre está porque si no ya no existe más el dato y listo. Entonces el hit es el haber acertado y el haber encontrado el dato que busqué en el lugar donde lo busqué. El miss es lo contrario. Si yo tengo un miss, quiere decir que el dato que fui a buscar no está en el lugar donde fui a buscarlo. Y fíjense que esto siempre es posible que suceda. ¿Por qué?

Porque esta jerarquía de memoria me establece una pirámide en tamaños. Donde a medida que subo en esa pirámide, la cantidad de memoria disponible en un nivel es mucho menor. Tengo algunas decenas de bytes en los registros, tengo... entre kilobytes y megabytes en la memoria que hallé, tengo algún giga en la memoria principal, tengo algún tera en los discos. O sea, siempre tengo de que más arriba en la jerarquía, que es donde me interesa estar, tengo menos espacio. Entonces, no necesariamente siempre va a estar el dato que yo busco. Entonces, voy a tener miss. Después vamos a hablar del hit rate.

Hit rate o tasa de aciertos. Que consiste básicamente en el cociente entre la cantidad de veces que encuentro un dato en el nivel jerárquico que lo fui a buscar sobre la cantidad total de intentos que hice o de accesos que hice. También tenemos, por lo tanto, un miss rate. ¿Cómo se relaciona el miss rate? ¿Cómo piensan ustedes que se relaciona el miss rate con el hit rate? ¿Qué? Proporcionalmente inverso.

## 00:35:12 – 00:40:17

Proporcionalmente inverso. No. Si lo sumaste da 1. O sea, entre no encontrarlo y encontrarlo está el universo. Con lo cual la suma de las dos tasas tiene que dar 1. Con lo cual el miss rate es 1 menos el hit rate. Lo ideal sería que el hit rate fuera 1, pero eso sabemos que es imposible porque significaría que todo está guardado en el lugar que yo dije que está. Y si eso fue el caché, capaz que tuve mucha suerte y escribí un programa que entra entero en la mía caché. Pero entonces, en definitiva, estoy corriendo ese programa en la computadora que me sobra por todos lados.

Posiblemente lo haya errado en el diseño del sistema en algún lugar. Bueno, después tenemos el hit time. El hit time es el tiempo que me lleva a acceder a la información en el nivel de jerarquía donde fui a buscarlo. Es lo que está en la columna de izquierda, es lo llamado tiempo de acceso. de la memoria. Ustedes se acuerdan que ni siquiera los circuitos electrónicos son de respuesta inmediata. Se acuerdan que existe el tiempo de propagación, todas esas cosas que habíamos conversado en su momento y que me lleva a que desde que yo le presento a una memoria la dirección a la cual quiero acceder y la memoria me entrega en forma confiable la información almacenada en esa dirección, ocurre un cierto tiempo.

Ese tiempo es el tiempo de acceso y el hit time habla del tiempo de acceso de la memoria en el nivel donde hice el hit. Y después está el miss penalty, que se define como el tiempo adicional al hit time que se precisa para llegar a la información almacenada en la jerarquía, que acá suponemos que es la jerarquía inferior. Dado que no la encontré en la jerarquía donde la fui a buscar, tendré que ir a buscarlo a la jerarquía de nivel inferior. y voy a por lo tanto agregar un cierto tiempo adicional dependiendo de las velocidades relativas de la memoria en este caso por ejemplo particular entre la calle y la memoria principal.

Típicamente el miss penalty es mucho mayor que el hit time, o sea normalmente ocurre que las relaciones son bastante importantes, o sea Si ahí vemos que acceder a la calle puede ocuparme 10 nanosegundos y acceder a la memoria principal me puede ocupar 100 nanosegundos, en los mejores casos tengo una diferencia de 10 o más. Y entonces eso significa que el miss penalty es realmente grande respecto al hit time. Y finalmente definimos el llamado tiempo de acceso mínimo. promedio como el hit time más el miss rate por el miss penalty.

Es decir, sumo el tiempo que me lleva normalmente a acceder cuando tengo un hit, le sumo el tiempo adicional por la tasa de veces, el tiempo adicional de errarle, y tengo que ir a buscarlo más abajo, por la tasa de probabilidad de que eso ocurra. Y eso me da una especie de tiempo de acceso promedio, o sea, cuánto promedialmente me lleva a acceder a la memoria. Y si pensamos que a los efectos, por ejemplo, de ejecutar instrucciones, este va a ser el tiempo de acceso a esas instrucciones, a mí me va a interesar que el tiempo de acceso promedio sea el menor posible, con lo cual yo podré trabajar sobre el miss penalty, o sea, el tiempo de la memoria, digamos, de abajo.

## 00:40:17 – 00:45:18

Poder trabajar sobre el hit time, pero eso me va a implicar costos. Y también puedo trabajar sobre el miss rate, que es la tasa. Y en eso, cuando veamos cómo se diseña un sistema de memoria caché, bueno, justamente en los parámetros de diseño de un sistema de memoria caché, queda definido cuál es el miss rate promedio para un programa promedio de la memoria de calle que yo haya diseñado. Y por tanto, elegir apropiadamente esos parámetros incide directamente sobre la capacidad de proceso que va a tener la computadora. ¿Se entendió esto? ¿Sí? ¿Preguntas? Comentemos algo más también sobre los tiempos de la memoria.

O algunas técnicas que se usan para mejorar los tiempos de acceso, el hit time, por ejemplo, o el missed penalty. Para acceder a una memoria, inciden dos tiempos distintos. El llamado tiempo de acceso puro, o tiempo de acceso nada más, que es el que venimos comentando, que es entre que yo presento una dirección, cuánto tiempo le lleva a la memoria devolver el dato. Ahora, el problema es que Ese no es el único parámetro que incide en mi capacidad de leer la memoria. Porque las memorias también tienen el llamado tiempo de ciclo. El tiempo de ciclo es el tiempo que demora la memoria en estar disponible para iniciar un nuevo ciclo de lectura.

O sea, el tiempo de ciclo en realidad está formado por el tiempo de acceso más el tiempo de recuperación. La memoria necesita cierto tiempo para recuperarse de la lectura efectuada y está en condiciones de ser leída nuevamente. Entonces, el tiempo de acceso es un parámetro sí importante, pero el que determina de alguna manera el hit time o el miss penalty es el tiempo de ciclo, porque el tiempo de ciclo es el que determina cuál es la tasa la velocidad a la cual yo puedo transferir porque en definitiva me da la cadencia de cada cuánto puedo leer la memoria. Entonces, para mejorar esta situación que si uno observa en términos gráficos sería algo así.

Yo tengo el tiempo de acceso y el tiempo de recuperación me dan el tiempo de ciclo que es lo que determina la tasa de transferencia o determina en definitiva qué tan rápido puedo acceder a la memoria para mejorar los tiempos equivalentes o los tiempos en los cuales yo puedo leer la memoria de vuelta se recurre a algunos trucos, en particular a generar bancos de memoria. Y entonces, dado que estos tiempos están involucrados con los chips de memoria, es el chip de memoria que tiene que recuperarse, es la propia electrónica que tiene que acomodar las cargas eléctricas que tuvo y todo lo demás para que esté disponible por un nuevo ciclo, lo que se hace es En vez de tener un único banco de memoria, tengo el banco A y el banco B.

## 00:45:20 – 00:50:26

Y entonces lo que yo hago es accedo primero al A y después no accedo al A de vuelta, accedo al B. Entonces pongo direcciones contiguas, por ejemplo, una palabra está en el banco A, la palabra siguiente está en el banco B, la palabra siguiente está en el banco A, la palabra siguiente está en el banco B, la palabra siguiente... y así. Voy entrelazando las direcciones de memoria entre dos bancos de memoria separados. Dos estructuras de chips de memoria separados, que cada una tendrá su tiempo de recuperación, sí, Pero, por supuesto, en función de cómo sea la relación entre TA, el tiempo de acceso, y TR, el tiempo de recuperación, podré tener un cierto nivel de solapamiento de la recuperación con el acceso a la otra.

Con lo cual, en el caso ideal de que TA y TR fueran iguales, con dos bancos, El único impacto que tengo es el tiempo de acceso. El tiempo de recuperación no influye. O mejor dicho, no influye siempre y cuando está accediendo a posiciones contiguas de la memoria. Lo cual nuevamente, si se cumple el principio de calidad espacial, se va a cumplir y entonces un banco de memoria estructurado en realidad como dos bancos entrelazados va a tener mejor rendimiento va a tener un tiempo de acceso equivalente, mucho mejor que un banco de memoria construido sin entrelazar. Es un poco la forma de mejorar esto trabajando a nivel de los bancos de memoria.

Y como esto normalmente no alcanza, porque como decimos, los tiempos de acceso son distintos para las distintas tecnologías, es que nació, como anunciábamos hoy, la memoria caché. La memoria caché es una aproximación distinta, es una aproximación ya más referida no a cómo optimizo una jerarquía de memoria particular, en particular memoria electrónica, ya sea la memoria caché o la memoria principal, sino que nos referimos ya a cómo estructuro, cómo uso el principio de localidad en una jerarquía de memoria para tener mejor rendimiento. Y eso es lo que vamos a ver a continuación, en definitiva, la memoria caché.

Nunca me quedó del todo claro cómo se pronuncia. Concentramos ahora entonces en la parte de arriba de la jerarquía y vamos a ver qué pasa entre la CPU la memoria caché y la memoria principal. La idea de la memoria caché es sencilla. Es aplicar el concepto de la jerarquía de memoria y el principio de localidad. Cuando la CPU Quiere acceder a una cierta posición de la memoria principal. Primera cosa importante de decir, capaz que una aclaración. La memoria caché es transparente para el programador.

O sea, nosotros como programadores aún de bajo nivel no tenemos ni idea de que eso existe. No tengo que hacer nada. Bueno, si soy el que escribe el sistema operativo voy a tener que preocuparme de programar adecuadamente el controlador de la memoria caché. Pero si no, no me entero. Entonces, mi programa en principio va a ir a buscar la instrucción que va a ejecutar, las instrucciones que va a ejecutar mi programa, va a ir a buscar operando a la memoria. La propia CPU va a buscar la próxima instrucción a ejecutar a la memoria principal. Y en realidad ahí se dispara un mecanismo que está manejado por esa memoria KJ, que en realidad es un subsistema conformado por un controlador.

## 00:50:26 – 00:55:21

que maneja todo esto y un banco de memoria que oficia como memoria de caché. Y si sucede, pueden ser dos cosas. Y arrancamos por la más normal. No está el dato en la caché, entonces lo que voy a hacer, la CPU y el controlador de caché, va a hacer que la CPU termine leyendo de la memoria principal. Y se le entrega el dato a la CPU como si hubiera sido normalmente un ciclo de lectura directamente de la memoria principal, como si no hubiera existido la memoria caché. Pero este controlador de caché, este subsistema de caché, hace algo más. Se trae los bytes o las palabras cercanas al acceso que tuvo recién.

Y las escribe en la memoria caché. Si se cumple el principio de localidad, el siguiente acceso que va a ser la CPU seguramente caiga en una edición cercana. Y por tanto, ahora no va a dar de nuevo un miss como dio antes, sino que ahora va a dar un hit en el nivel de jerarquía caché. Porque cuando leí el dato que fue originalmente a leer la CPU, también leí todos los datos que estaban alrededor. Y entonces hago un hit y devuelvo el dato, ahora usando el tiempo de acceso de la memoria caché en lugar del tiempo de acceso de la memoria principal. Ok.

Es el principio básico de funcionamiento del caché. No tiene mucho más misterio que ese. Voy a leer un dato de la memoria principal. El caché se fija si está en la memoria caché. Si está es un hit y devuelve desde la memoria caché. Si no está es un miss. Va a la principal, trae el dato y a su vez trae un cierto bloque de información. que se va a guardar en un lugar que se denomina línea en el caché, una línea del caché. O sea, la memoria de caché está organizada como un conjunto de líneas.

Vamos a ver que hay distintas formas de organizarla, pero en definitiva está dividida, si quieren, en una serie de líneas. Y esas líneas son, en realidad, la unidad de transferencia con la memoria principal. Y la gracia, para que esto sea más eficiente, es que el tamaño de bus de datos entre la memoria principal y la memoria de caché es del tamaño de la línea de la caché. Para que yo traiga la línea entera. Siempre. ¿No?

De manera tal que en el siguiente ciclo de lectura, cuando la CPU vaya a querer traer un dato próximo, lo encuentre en la calle y no tenga que ir a buscarlo a la memoria principal. Entonces, aquí tenemos el ancho de del bus de datos de la CPU. Por ejemplo, 8 bits, 16 bits, 32 bits, 64 bits. Normalmente el ancho de bus de datos de la CPU coincide con el tamaño de palabra de la CPU. Capaz que los microprocesadores de 16 bits son la excepción, porque algunas variantes sean de 8, ya lo discutimos con el 8088 y demás. Pero en general, el 8086 tiene un bus de datos de 16 bits, el 8386 tiene de 32 bits, el 486 tiene de...

Perdón, de... No, los últimos core tienen 64 bits. Y todos, digamos, son 32 bits en su registro, son 32 bits o 64 bits en su registro y 64 bits en sus datos. Pero acá, este ancho de bus

## 00:55:27 – 01:00:27

corresponde a la línea. Y normalmente la línea son varias palabras de la CPU. Por ejemplo, si la CPU de 16 bits es común tener una línea que en vez de ser de 4 bytes sea, por ejemplo, de 16 bytes. O sea, que sean cuatro palabras de las que maneja normalmente el bus de datos o que sean ocho palabras. Ok. O 16. Típicamente siempre se usa una potencia de 2, porque en este mundo de la informática ustedes se han dado cuenta ya que vivimos las potencias de 2. En general se trabaja con potencia de 2.

La razón de que se hace esto es para, bueno, justamente traer todo junto más rápido, de manera tal que Cuando venga enseguida el próximo acceso, ya esté todo en la calle y no haya que volver a ir a buscar algo a la memoria principal. Entonces... Vamos a hablar ahora un poco de ese buen fenómeno. ¿Cómo hago para construir o cómo se hace para construir un sistema de mueble de calle? ¿Cómo se diseña? Y vamos a ver los elementos que yo tengo que tener en cuenta y que afectan de alguna manera el rendimiento de la calle que el rendimiento de la calle repercute directamente en el hit rate y si repercute en el hit rate va a repercutir en el tiempo de acceso promedio y por tanto en el rendimiento de la computadora entonces vamos a repasar algunos elementos que inciden en ese comportamiento del sistema de Cagé.

Uno obvio es el tamaño. El tamaño de la memoria Cagé. Cuanto más memoria Cagé tengo, más probabilidad tengo de tener todo ahí. Claro, bueno, pero pasa que ahí me estoy alejando de qué principio. me estoy alejando del principio de jerarquía de memoria, me va a salir más caro, exactamente. Entonces, si yo tengo igual cantidad de memoria que ayer, que de memoria principal, fantástico, pero eso no es económicamente viable. Con lo cual, el tamaño es una solución de compromiso. Si aumenta el tamaño, aumenta el hit rate, pero también aumenta el costo, Y típicamente lo que sucede en estos sistemas, en estos ambientes, es que uno busca un momento en el cual el incremento diferencial que se obtiene no es significativo.

Por ejemplo, sucede que, no sé, si yo arranco, pongámosle una memoria principal de 4 GB, arranco con un caché de 100 kilobytes, o 128 kilobytes. El G-Ray va a ser malo. Lo aumento a 256, va a mejorar notoriamente. Lo aumento a 512, va a mejorar, capaz que no tanto. Lo aumento a un mega y va a mejorar, pero no mucho, poquito. Entonces, cuando yo entro a comparar que duplicar el tamaño, por ejemplo, de la calle, me genera un porcentaje no muy grande de beneficio en el hit rate, entonces llega un momento en que no tiene más sentido. Desde el punto de vista ingenieril, no tiene más sentido seguir creciendo. Porque el crecimiento va a implicar costos y eso lo quiero evitar.

Entonces la seducción es una seducción que se llama de compromiso entre el costo y la mejora en el rendimiento. Y normalmente hay una especie de punto óptimo o pseudo óptimo que me indica

## 01:00:27 – 01:05:25

cuando el beneficio logrado no guarda mucha relación con el costo de haber implementado o haber obtenido ese beneficio. ¿Sí? Bueno, ¿qué más? Tenemos el tamaño de línea. El tamaño de línea es lo que decíamos que es la unidad de transferencia entre la demora principal y la calle. También es un elemento que influye en el hit rate. ¿Y por qué influye en el hit rate? ¿Con qué está relacionado el tamaño de la línea?

¿Con qué está relacionado lo que yo trasiego entre la memoria principal y la calle? Sí. ¿Cómo? con la localidad espacial. Efectivamente. Uno tendría a pensar que cuanto más grande es la línea, mejor, porque traigo muchas más cosas al mismo tiempo. Eso, además de complicarme un poco el bus de datos y demás, en realidad no es tan conveniente porque cuanto más grande sea la línea, más me voy a estar alejando del acceso que tuvo la CPU en este momento. Con lo cual el principio de localidad espacial se está alejando.

En el caso extremo, traje demasiado y en realidad dentro de un rato el principio no se va a cumplir eternamente. O sea, dice algo próximo, pero no algo que esté tan lejos que me haya costado enormemente traerlo, porque tuve que traer una línea gigantesca. Y en realidad la CPU va a recorrer solamente algunos pedacitos de esa línea al final del día. Entonces, como un tamaño de línea muy grande de alguna forma va contra el principio de calidad espacial, también hay una sensación de compromiso entre tener un tamaño de línea más grande para que haya menos accesos a la memoria principal y se encuentre más en la memoria caché versus cumplir a rajatabla o de la mejor manera posible el principio de localidad espacial, también se obtiene una solución de compromiso.

Y como decíamos hoy, normalmente se implementan líneas que son algunas potencias de dos palabras de HPU. Cuatro, ocho palabras más o menos son las soluciones clásicas. También está la llamada función de correspondencia. Y después vamos a volver sobre esta con mayor detalle, pero por ahora en este listado digamos que la función de correspondencia refiere a la relación que hay con una cierta posición en la memoria y qué lugar le toca en la memoria de caché.

O sea, es lo que me determina. Ok, la CPU quiere acceder a esta posición de memoria principal que, pongámosle, no está en el caché. tengo que traerla a la calle. Ok, ¿en qué línea la guardo? Y no hay una única respuesta, como vamos a ver, hay por lo menos tres maneras distintas, tres funciones de correspondencia distintas, que ya las enunciamos, pero vamos a ver en detalle más adelante, que son la directa, la totalmente directa, y la asociativa por N vías.

## 01:05:29 – 01:10:32

Entonces, de acuerdo con esa relación, también tendré distintos niveles de hit rate en mi sistema de memoria caché. Otro elemento que influye es el algoritmo de sustitución. Ya sea porque el lugar que tiene asignado en la memoria de caché un cierto bloque de memoria, un cierto lugar de memoria principal está ocupado o que la calle está llena y no hay más lugar para nada, enfrentado a ese problema, yo tengo que traer una nueva línea a la calle porque acabo de dar un mis y tengo que cumplir con este asunto de facilitar el cumplimiento del principio de localidad, tengo que sacar algo de la calle, ¿no?

Entonces, en algunas funciones de correspondencia no voy a tener demasiadas chances. Por ejemplo, vamos a ver más tarde que en la correspondencia directa no hay chance. Está determinado qué es lo que tengo que sacar, porque hay un solo lugar posible. Pero en la totalmente asociativa o en la asociativa por n vías, tengo chance de elegir a quién saco. Y entonces, van a haber distintos algoritmos que van a determinar a quién se saca, cuál es la línea que se quita del caché para poner esta nueva que acaba de generarse por la situación del nuevo MIS. Ese es el algoritmo de sustitución. Después está la política de escritura.

Porque bien, hasta ahora hemos hablado de hits y de miss en lectura. Voy a leer la memoria principal y no obtengo el dato. Voy a leer la memoria principal, no obtengo el dato en la calle, tengo que ir a la memoria principal, etc. Pero en la escritura pasa algo parecido. O sea, en la escritura también, cuando yo voy a escribir, también sucede... que se aplica el concepto de memoria caché y se aplica el mismo sistema y todo funciona. Pero con una diferencia, que es ¿qué pasa cuando una escritura da un hit?

O sea, el dato que yo quiero modificar está en la caché. Ahí se abren dos chances. o dos estrategias posibles, dos políticas. El write-through o el write-back. El write-through lo que hace es escribir al mismo tiempo en la caché y en la principal. O sea, hace el ciclo de escritura completo. Lo escribe en los dos lados. El inconveniente que tiene eso es que el tiempo que demora corresponde al tiempo de acceso a la memoria principal.

O sea, no me sirvió de mucho haber tenido el hit en la escritura. El Ray-Ban lo que hace es escribir solamente en la calle. O sea, cuando tengo un hit en escritura, escribo solamente en la calle. Ahora bien, con eso solamente no alcanza. ¿Por qué? Claro, porque la principal quedaría con una copia desactualizada. Y supónganse que yo ahora vengo a reemplazar esa línea que de alguna forma actualicé con una escritura. Si yo directamente la reemplazo, voy a perder ese dato que fue modificado.

Entonces el write back lo que hace es cuando tengo que aplicar el algoritmo de sustitución, antes de quitar

## 01:10:34 – 01:15:32

la línea de la calle, escribe la línea en la memoria y después recién la reemplaza. De esa manera, sincroniza al momento del reemplazo, sincroniza la memoria principal con la memoria caché. ¿Se entiende? ¿Sí? Bien, entonces con todos estos elementos, jugando con estos elementos, yo obtengo un cierto diseño de un sistema de memoria de calle que va a tener un cierto rendimiento, por lo tanto va a tener un cierto hit rate. Y como siempre hay de alguna manera soluciones de compromiso entre la complejidad de implementar y por lo tanto el costo de implementar algunas de las soluciones posibles y La eficiencia que logro, el hit rate que estoy obteniendo.

Vamos a detenernos un poco más ahora en alguno de estos elementos de diseño. En particular en las funciones de correspondencia. Dijimos hoy que las funciones de correspondencia son las que vinculan una posición de memoria con el lugar del calle donde tengo que guardarla, donde puedo guardarla. Dijimos que teníamos tres y vamos a comenzar por la más simple, que es la correspondencia directa. La correspondencia directa hace esto. Pensemos que tenemos una memoria que allí, que está separada en líneas, en un conjunto de líneas. ¿Ok?

Y lo que hacemos es, la memoria principal, la dividimos en... regiones, en sectores, que tenga el mismo tamaño que la nebula KJ. Supongamos que esta nebula KJ tiene 64 kilobytes. 64 KB. Y entonces esta va a tener 64 KB. Esto también va a tener 64 KB. Y la correspondencia directa es tal que a esta palabra, acá estoy armando el mismo ancho de la línea, o pienso que la memoria está organizada como del tamaño de la línea para este dibujo, y separo en bloques del mismo tamaño de la calle.

Esto que está acá, este lugar, esta posible línea de la calle, va a tener asociado este lugar. Tal que la distancia desde el comienzo de la calle coincida con la distancia desde el comienzo de esa región o de ese sector. Ahora, este que está acá, que está a la misma distancia, también va en ese lugar y no puede ir en ningún otro lugar. Y también le pasa a este que está acá, que está a la misma distancia, también va a ese lugar.

O sea, en la correspondencia directa de la memoria caché, todas las líneas de los sectores de memoria que estén a la misma distancia del comienzo del sector, tienen como destino el mismo lugar de memoria que ayer. Entonces, si yo imagino

## 01:15:35 – 01:20:41

la dirección de memoria que presenta la CPU, voy a tener tres campos definidos distintos. Un campo que va a decirme cuál es el byte al que quiero acceder. Se acuerdan capaz que, no sé si insistí en ese tema, pero todas las CPUs, todas las computadoras direccionan a bytes. O sea, la dirección que generan es de un byte. O mejor dicho, apunta a un byte. Hay computadoras, uno podría diseñar computadoras que no hagan eso, pero todas las computadoras comerciales disponibles direccionan a bytes.

Por lo tanto, yo tengo que tener capacidad siempre de direccionar hasta un byte. La dirección que presenta la CPU identifica un byte. Una línea va a tener múltiples bytes. Entonces, dentro de la dirección... Yo voy a tener un conjunto de bits aquí que me va a identificar al byte dentro de una línea, ya sea de la calle o de lo que va a ocupar en la memoria o el equivalente de esa línea en la memoria principal, digamos. Pregunta. ¿Cuántos bits tiene ese campo de bytes que yo estoy identificando en la dirección que me presenta la CPU?

¿Cuántos bits preciso y tener ahí, o sea, identificar en esa dirección? ¿De qué depende la cantidad de esas? El tamaño de la calle. De la cantidad de líneas. Te vas aproximando. Depende del tamaño de línea. ¿No? El tamaño de la línea me define cuántos bytes tiene la línea. Y por tanto, la parte más baja de esa dirección me va a decir, bueno, ¿cuál byte dentro de la línea es el que estoy buscando?

Después... va a venir otra parte de la dirección que va a ser la línea. Justamente va a decidir cuál es la distancia que hay desde el comienzo. Y finalmente, el de más a la izquierda se llama tag. El tag va a identificar cuál de estos sectores es el que está ocupando ese lugar reservado, o sea, la línea de cuál de estos sectores es la que está en este momento en la calle. Entonces, la dirección que presenta la CPU queda conformada y así es interpretada por el control de caché por tres campos.

El campo de los bits menos significativos corresponden al byte para saber dentro de la línea qué byte busca la CPU. En la parte de los bits intermedios van a definir cuál es la línea de las líneas que yo tenga. Por ejemplo, si acá tengo la línea, es de 4 bytes, pongámosle, estoy trabajando en un microplazador de 16 bits, le pongo 4 bytes a la línea, ¿cuántas líneas tengo? Si tengo una memoria caché de tamaño 64 kilobytes y tengo líneas de 4 bytes, ¿cuántas líneas tengo? 16 16 16 16k ¿no?

16 es poquito tengo 64 kilobytes y cada línea ocupa 4 bytes es 64 kilobytes dividido 4 eso da 16 kilobytes 16 kilos. Tengo 16.536 líneas de 4 bytes cada uno que me generan una memoria de 64 kilobytes.

## 01:20:41 – 01:25:40

Entonces, lo que me define esto que está acá, esto me identifica cuál de estas 16 kilobytes, de estas 16 kilolíneas de 4 bytes cada una, es la que estoy queriendo acceder. Y el tag, que son los bits más significativos de dirección, me va a estar indicando de dónde tomé yo o de qué parte de la memoria proviene esa línea. Vamos a ver por este caso, ya que pusimos un ejemplo. En este caso concreto, ¿cuántos bits tiene byte? 8, 2.

Ocho. ¿Dos? ¿Por qué ocho? Bueno, pero este es el número de bytes. No es un byte. Esto señala al byte dentro de la línea. Identifica el byte. No es el byte. Estos son direcciones. Esto es una dirección, ¿no? Son campos que yo identifico dentro de una dirección para saber si el dato está, o sea, el dato pedido por la CPU en esa dirección está o no está en la calle.

Entonces, esto es, identifica el byte dentro de una línea. ¿Cuántos bits tengo que dedicarle en este ejemplo particular a ese campo de bytes? Dos. ¿Por qué? Porque son cuatro bytes. Exacto. Entonces son dos bits. Con dos bits puedo identificar cuatro bytes. Dos a la dos. ¿Se entendió? ¿Sí?

Bien. ¿Cuántos bits preciso para identificar la línea? ¿Sí? Se complicó. 15. ¿Están todos de acuerdo? ¿Quién dijo 15? ¿Por qué? 16K líneas. Bien. ¿Y cuál es la relación entre 16K y 15?

¿Sí? 14. O sea, si tengo 16 K líneas, y como bien dijo el compañero, K es 2 a la 10, 16 es 2 a la 4, esto es 2 a la 14 líneas. Entonces preciso 14 bits. Suponiendo que la memoria fuera, por ejemplo, la memoria de un procesador 8086, ¿Cuánto tendría el TAG? ¿Cuánto tendría el TAG?

Y no me digan que no saben cuánto me voy a demorar. Ah, también fue en el parcial eso. Es más, fue pregunta del parcial. 4. ¿Por qué 4? ¿20? 20 bits. Exacto. Acá hay 4 porque Intel tiene 20, perdón, 8086 tiene 20 bits de dirección para diseñar un megabyte.

Un mega, 2 a la 10 por 2 a la 10 es 2 a la 20. ¿No? Un K por un K. ¿Se entendió? ¿Sí? ¿Se entendió? ¿Por qué yo hago esto? Para identificar la línea, el byte y el tag. ¿Sí? ¿Y la gracia cuál es? La gracia es que la memoria caché, además de la memoria de líneas,

## 01:25:42 – 01:30:43

tiene... Una memoria de tags. Cuando ocurre un miss y voy a la memoria y me traigo la línea, el controlador del subsistema del caché escribe en esa memoria de tags el tag correspondiente a la región de la memoria desde donde leyó la línea. Entonces, ¿cómo sé si algo está en el caché o no? Sí. No. El compañero dijo, si el tag machea con la memoria principal. Mi respuesta fue no. Sí.

Sí. Exacto. El compañero dijo, va a la línea que le indica la dirección y se fija si en el tag de esa línea está guardado la parte más alta de la dirección. Compara esto, lo compara contra esto. Si son iguales, si los bits más significativos en este ejemplo, si los cuatro bits más significativos de dirección coinciden con lo que está guardado en el vector de tags en la dirección línea, el índice línea dado por estos 14 bits de la dirección, entonces quiere decir que en ese lugar está guardada la línea que se está buscando.

Y el byte será uno de estos, será el que está acá. Esto me va a indicar esto. Y ahí lo leo. Entonces, fíjense en que este mecanismo, porque claro, cuando dice, busco en la calle a ver si está. No, no puedo buscar en la calle, no voy a hacer un algoritmo de búsqueda. Esto se tiene que hacer en un ciclo, es más, en un flanco de reloj. entonces en el flanco del reloj lo que ocurre es que se le presenta a este vector de tags a esa memoria se la direcciona con estos 14 bits y hay un comparador que compara la salida de esa memoria contra los cuatro bits más significativos si coincide ¿Qué sucede?

Es un hit. Si no coincide, es un miss. ¿Ok? Entonces, lo que tiene de interesante la función de correspondencia directa es que es muy sencilla de implementar. Alcanza con una memoria de tags y un comparador. No tiene mucho más misterio que eso. Se puede hacer en forma eficiente y con bajo costo. ¿Qué contra le ven a esto? Siempre precisas. Eso, eso, si no, no funciona esto.

Sí. Exacto. Lo que dice el compañero es, se va a tener que sustituir aunque la memoria acá llena esté llena. ¿Qué pasa si mi programa tiene un loop medio grande o está programado medio raro y ejecuto un pedacito de programa por acá, ponele, pero después salto a otra parte del loop y la hago acá. Entonces estoy continuamente pasándome de acá a acá. Y capaz que me manejo acá, no sé, en un kilobyte y acá me manejo también en un kilobyte.

O sea que mi programa en total tiene dos kilobytes. Pero como el compilador no fue muy feliz o yo metí la pata programando, me quedó algo que cuando ejecuta, ejecuta distanciado

## 01:30:44 – 01:35:45

del orden de 64 kilobytes una porción del código de la otra porción de código. ¿No? O, por ejemplo, organizo mal mis datos y resulta que estoy continuamente saltándome para recorrer una matriz. ¿No? Me estoy saltando siempre de un lugar a otro. ¿Qué pasa? esta línea y esta van al único lugar. Con lo cual, si me sucede eso que acabo de describir, la memoria va a tener que ser reemplazada, mejor dicho, la memoria que allí va a tener que ser reemplazada en sus líneas.

Por supuesto, esta línea más todas las que están aquí formando ese sector que voy a estar repitiendo. Aunque En realidad yo voy a estar usando en este ejemplo que puse un kilobyte de los 64 kilobytes digamos disponibles, voy a estar usando un kilobyte y nada más que un kilobyte. Sin embargo, como la estructura de correspondencia es rígida, voy a tener que reemplazar y el reemplazo no es bueno porque el reemplazo es un miss, es empezar de vuelta con el miss. Sí. Todo, no, reemplazas la línea. Sí.

Pero te va a pasar, ¿no? Yo vengo ejecutando acá, ponele, ¿no? O sea, yo arranqué mi loop y mi loop ejecutó acá, acá, acá y acá. Cuatro líneas. ¿Está? Suponete. Y después tuve un salto y voy a ejecutar estas cuatro líneas. Acá reemplazo la primera, reemplazo la segunda, reemplazo la tercera, reemplazo la cuarta. Terminé, vuelvo acá. Reemplazo, reemplazo, reemplazo. Vuelvo acá, reemplazo, reemplazo, reemplazo.

Y paso reemplazando. ¿No? Si bien tengo hits porque me traje algún dato más, ¿no? No tengo, no estoy usando la máxima expresión del principio de calidad. Porque justamente porque este programa no cumple el principio de calidad. Pero me puede pasar. Entonces no es lo más eficiente desde el punto de vista. Porque tengo memoria vacía, memoria de caché vacía, y igual estoy reemplazando. Sí. Sí. En una memoria paralela a la memoria que allí.

Acá. Es una memoria, directamente es una memoria. Que es paralela a donde se guardan las líneas. No forma parte de la línea, ¿no? Pero tiene la misma dirección de la línea. O sea, se direcciona con la línea. Igual que la otra. De nada. ¿Se entendió esta? Porque si no se entendió esta, las otras se entienden menos. ¿Se entendió con la ponencia directa? ¿Sí?

¿Sí? El diseñador. El tamaño de línea es un parámetro de diseño. La cantidad de líneas. O sea, si yo tengo, a ver, vos de esos tres elementos, tamaño de la calle, tamaño de línea y cantidad de líneas, con dos queda determinado el tercero. Si vos, por ejemplo, en este ejemplo, yo había dicho que tenía 64 kilobytes y dije, tengo líneas de 4 bytes, queda determinado que son 16.566 líneas. Si yo dije, quiero tener 32K líneas de 8 bytes cada una, ¿Qué tamaño de cache preciso? 32K líneas de 8 bytes cada una.

¿Qué tamaño de cache preciso? 256 kilobytes. Correcto. ¿No? O sea, los tres parámetros esos, tamaño de cache, cantidad de líneas de cache, tamaño de la línea, están relacionados, ¿no?

## 01:35:45 – 01:40:52

El tamaño es el tamaño de la memoria, es la cantidad de líneas por el tamaño de la línea. ¿De acuerdo? ¿Sí? Bueno, vamos a ir ahora a la full associative. O totalmente asociativa. La full associative hace algo un poco distinto. O, si quieren, en el extremo distinto, en el extremo opuesto. Una línea de cualquier región, una línea de cualquier parte de la memoria puede ir en cualquier parte de la calle.

Listo, fácil. O sea, cualquier pedazo de memoria de tamaño de la línea puede ir en cualquier línea. La única cuestión es que Esto siempre lo conocemos a frontera de línea. Las líneas no pueden empezar en el medio. Siempre se formatea la memoria, digamos, considerando como que estuvieran también en un conjunto de líneas. Cualquier línea puede ir en cualquier línea. Para hacer esto, la dirección está formada solamente por dos campos.

El byte y el tag. No aprecio más nada. Dado que cualquier línea puede estar en cualquier lado, no hay línea a identificar. Yo no tengo que identificar la línea. No tengo que saber en qué lugar a dónde está la línea. No tengo que en la dirección darme cuenta de nada, porque cualquiera puede estar en cualquier lado. Esto también se implementa guardando una memoria de tags. Pero con un detalle. ¿Qué tendría que hacer acá para saber si tengo un hit o no? Buscar el tag en mi memoria de tags.

Exacto. Es lo mismo. Sí. Bien. ¿Y cómo hacemos eso? Tenés que recorrer todo. Bien. No parece ser una solución, ¿no? Porque dijimos, esto lo tengo que hacer en un ciclo de reloj. ¿No? Porque yo no puedo recorrer un vector alegremente buscando si está para acceder a cada palabra de muero que hay que acceder.

Me muero. Bien. Bien. Entonces, en realidad, esa memoria que guarda los tags, porque también guarda los tags, es una memoria muy especial. Se llama memoria asociativa. Y funciona algo así como al revés de las memorias normales. Una memoria normal yo le entrego una dirección y me devuelve el dato que está almacenado en la dirección. Una memoria asociativa yo le entrego un dato y me devuelve la dirección donde está guardada.

Donde está guardado ese dato. Si es que está guardado, ¿no? O sea, me devuelve si está guardado y la dirección donde está guardada. Entonces, la forma de funcionar de la correspondencia totalmente asociativa es cuando la CPU presenta la dirección, el tag, la parte del componente tag

## 01:40:53 – 01:45:53

de la dirección se le presenta a esta memoria asociativa y de ella obtiene o que no está o la línea donde está. Y al obtener la línea donde está, con los bits de bytes, identifico el byte y le entrego a la CPU el byte. Sí. Porque eso lo hace en un ciclo de reloj. La solución que vos propusiste era recorrer el vector. Está bien. ¿Cómo hace la memoria asociativa para hacer la asociativa? Bien. En realidad... Las memorias asociativas tienen un conjunto de comparadores igual a la cantidad de líneas.

¿Se acuerdan que acá teníamos un comparador para comparar el tag con el tag? Acá tengo tantos comparadores en paralelo como líneas tengo. O sea, como salida tengo de esa memoria. Entonces lo que hace en realidad es usar una gran cantidad de electrónica, una gran cantidad de compuertas y lo que hace es comparar en un solo ciclo de reloj al mismo tiempo todos los tags contra el tag que le presento. En vez de hacer lo que vos proponías, que es recorrer, compara todo al mismo tiempo. Para eso tiene que tener memorias que sea posible leer todas al mismo tiempo, cosa que no es fácil, no tiene que ser todas individuales, tiene que tener todos los comparadores, o sea, tenés que tener una electrónica pesada que es más cara, exactamente.

La memoria asociativa es cara y difícil de implementar. Bueno, como siempre. Ahora que nos sobran transistores por todos lados, es más fácil. Antes, cuando los transistores eran un bien escaso todavía, la memoria asociativa, digamos, está muy lindo, pero consume muchos recursos. ¿Pero se te dio la idea cuál es? ¿Sí? Bien. Y nos queda comentar una de las funciones, que es la de asociativa n vías o n ways.

otro nombre que recibe esto es asociativa por conjuntos vamos a ver por qué Digamos que la asociativa por conjunto, asociativa por N vías, asociativa por conjunto de N vías, es como una solución intermedia entre las dos soluciones extremas que son la correspondencia directa y la totalmente asociativa. Y consisten N memorias, como he dicho, N sistemas caché con correspondencia directa asociados entre ellos. O sea, hay asociatividad. Asociatividad significa comparación en paralelo, ¿no? Y tenemos N comparaciones en paralelo, en definitiva, de esos N memorias.

Sistema de correspondencia directa. Entonces, a una memoria caché de 64 kilobytes, en realidad, por ejemplo, si hago una de dos vías, la separo en dos memorias de 32K cada una.

## 01:45:54 – 01:50:55

Y entonces, tengo esta acá. Tengo este acá. Y ahora. Este que está acá a la misma distancia. Por ejemplo, puede estar acá. Y este que está acá. a la misma distancia puede estar acá. O sea, cada uno de estos lugares, cada una de estas líneas en estos sectores de memoria tiene dos posibilidades o en general tiene n posibilidades de estar en la calle. pueden estar en alguna de las n calles directas que tengo implementadas. ¿Se entiende?

Entonces, lo que sucede es que también tengo mi memoria de tags acá y acá. Y entonces lo que va a suceder es que ahora la dirección, va a tener los bits del byte, va a tener el tag y acá va a tener el identificador del conjunto. El identificador del conjunto va a decir esta distancia, pero no va a decir en cuál. ¿En cuál lo va a determinar la comparación simultánea, paralela, que yo voy a hacer entre esto, esto y esto?

Voy a comparar este tag con este tag y este tag al mismo tiempo. En este ejemplo es de dos vías, ¿no? Las DN vías se hacen de 2, 4, 6, la única vez que se rompe con la potencia de 2, y 8 vías. De más de 8 vías como que no hay demasiado casos que conozca, por lo menos. Y la razón es porque, nuevamente, a medida que aumentan las vías, es más complejo hacer esto porque tengo más comparaciones en paralelo. y el aumento del heat rate no es tan significativo. Como que 8 ya llegamos a un lugar que ya pasar más del 8 como que no me redunda en un beneficio notorio en el heat rate del sistema. Ok.

Si mantenemos aquel ejemplo donde tenemos 64 kilobytes de memoria cache en total, los 20 bits de dirección de direccionamiento de la CPU 8886 y líneas de 4 bytes. ¿Cuántos bits tengo para el byte? Sigo teniendo 2 ¿no? ¿Cuántos bits tengo para el conjunto? ¿Perdón? Dos vías. Tres. ¿Por qué? Claro, porque la cantidad de líneas la partí en dos porque tenía dos vías.

Yo mantuve el tamaño de la calle y mantuve el tamaño de las líneas. Entonces, la cantidad de líneas por cada calle... La cantidad de líneas total sigue siendo la misma. Pero como ahora me importa la cantidad de cada caché directa, esa cantidad de líneas se redujo a la mitad. Antes tenía 14 bits, ahora tengo 13 bits. Antes tenía 16K líneas de caché, ahora tengo 8K líneas de caché en cada caché. En total sigo teniendo 16K. Pero las que me importan a los efectos de comparación, de encontrar si estoy o no estoy en el caché, son esas. Y acá siguen siendo ahora, el tag, ¿cuánto es ahora? Cinco.

Para completar los 20 bits que dijimos que tenía.

## 01:51:12 – 01:56:11

Sí, claro. Y por qué no? Quieres ahorrar algún bit por ahí? Bien, a ver. De los tres, de las tres situaciones, ¿cuál es la más general? Esta última, exacto. Esta última es la más general. ¿Por qué? Bueno, si se quiere, sí, estoy de acuerdo contigo. Es una solución de compromiso buena que agregando una complejidad no muy grande consigue resultados similares a la más compleja.

Desde ese punto de vista es una buena solución de compromiso. Pero yo apuntaba más a otra cosa. Apuntaba que esta solución general, porque en definitiva puedo llevar esto a los dos esquemas límite. Por ejemplo... Una correspondencia directa, ¿cómo la armo en función de esta? n igual 1, ¿no? Con n igual 1, esta se convierte en la directa. ¿Y con qué n esta se convierte en la totalmente asociativa? Igual a la cantidad de líneas de la calle total. Exacto. O sea que con n igual 16.516 me convierto en la totalmente asociativa.

En definitiva, ¿el n qué es? El n es la cantidad de comparaciones simultáneas en paralelo que tengo que hacer para saber si el tag está o no está en la calle. Entonces, con n igual 1, una sola comparación, con la potencia directa, con n igual, en el ejemplo que pusimos numérico, 16.536, es totalmente asociativo. ¿Se entendió? ¿Sí? Vamos a hablar un poco más de otros elementos de diseño que enumeramos al principio sobre este tema de la calle. Vamos a ver un poquito más de los algoritmos de sustitución o algoritmos de reemplazo.

Bueno, ahora a ustedes ya les quedó un poquito más claro que en el caso de correspondencia directa no hay un algoritmo de reemplazo. Porque no hay lugar para elegir, o sea, el lugar está predeterminado, lo tengo que cambiar en ese lugar y listo. Pero ya desde dos vías asociativas hasta totalmente asociativa, potencialmente, mejor dicho, más que potencialmente, en la práctica tengo más de un lugar para Suponiendo que están todos llenos, igual tengo más de un lugar para elegir. Y por tanto aparecen distintos algoritmos, distintas estrategias para decidir a quién reemplazo.

Algunas basadas en el uso y otras no tanto. Por ejemplo, un algoritmo posible es el LRU, o Least Recently Used. El menos usado recientemente. O sea, el más viejo, para decirlo de otra forma, el que ha sido accedido hace más tiempo. Dejo los que han sido accedidos hace menos tiempo y elijo el que tiene un tiempo de accedido más lejano. Un momento se ha accedido más lejano.

Uno parecido a este es el LFU. List Frequently User Dates.

## 01:56:13 – 02:01:14

que es el usado menos frecuentemente. Ahora no importa cuánto hace que lo accedí, sino importa cuántas veces accedí a cada línea. Y voy a elegir la que tiene peor indicador, ¿no? O sea, la que sigue accedido menos veces en los últimos tiempos. ¿No? Después tenemos algunos un poquito más sencillos. Como directamente el FIFO.

First in, first out. Simplemente el primero que escribí en la calle, en los lugares posibles, es el que se va. Y no importa si lo usé o no lo usé, si es el último accedido, no importa. Es el último, el primero que se va. Política FIFO tradicional. Otra política es random. En realidad nunca es un random puro, sino que típicamente se implementa a través de un pseudo random, basado en alguna cosa que esté por ahí dando vueltas, que tenga un suficiente grado de aleatoriedad para oficiar como el elegidor de la línea a ser reemplazada.

No me voy a poner a generar un número random, no piensen que hace eso en la calle. Bien, hay muchas cosas que puedes usar. Por ejemplo, podés llevar contadores por hardware que se te reseteen con alguna condición que se dé en cualquier lugar de la CPU, ¿no? O sea, y llevas contadores y tomás el módulo N, siendo N la cantidad de días. Y ese contador, pa, lo reseteas porque, no sé, suponete, porque la CPU ejecutó una instrucción... Yo qué sé, cualquier cosa. Es una forma.

O sea, típicamente se hace con mirando los buses o cosas que puedan variar mucho en el tiempo y que no tenga un patrón predeterminado. Por eso digo que es pseudo random en realidad, ¿no? Si te pones exquisito, todo tiene un patrón. Pero por eso es que es un pseudo random. Los random por hardware en general siempre se hacen de esa manera. Se hacen con timers que se cortan en cualquier momento o con contadores incrementados o reseteados por alguna condición media inesperada, cosas por el estilo. ¿Más preguntas?

¿No? Bien, creo que no hemos olvidado de ninguno. No. Y bueno, para terminar con este tema... Y en definitiva con el curso de este año vamos a tocar un problema que aparece cuando implemento este tipo de sistemas. Que es el problema de la coherencia del caché o de la caché como quieran. El género de esto es memoria o sistema, no sé.

Bien. El problema de la calle de memoria es el que aparece porque yo en definitiva estoy teniendo una copia en la calle de información que también está en la memoria. ¿No? Mientras nadie más que la CPU utilice esa calle y esa memoria, en principio no pasa nada. Porque la única incoherencia que se podría suceder, que sea en el RAIVAC, política de escritura RAIVAC, que yo actualice solamente la calle, bueno, pues mientras la memoria sea solamente mía, eso no hay problema.

No hay ninguna circunstancia en la cual se provoque una inconsistencia

## 02:01:15 – 02:06:17

lógica en el manejo de la información que está almacenada en la calle. O sea, podría haber una inconsistencia temporal en el cual tengo dos copias, una de las cuales no está actualizada. Pero como vimos, eso se resuelve al momento de reemplazo y queda todo fenómeno, no pasó nada. Lo que pasa... que esta hipótesis es correcta mientras se cumpla que solamente la CPU accede a la memoria principal. Y esta afirmación no es cierta en dos situaciones comunes, muy comunes en las computadoras modernas. Esas dos situaciones se llaman DMA y multiprocesador.

DMA significa Direct Memory Access. Acceso a memoria directa. Son sistemas que se implementan para poder transferir grandes volúmenes de información entre la entrada-salida y la memoria sin la necesidad que intervenga el CPU. Supóngase ustedes que yo tengo un disco y tengo un control de disco que lee el disco. Los discos se leen a sectores de a muchos bytes. Por ejemplo, el sector de un disco, la unidad básica de transferencia de un disco, es de 512 bytes o 1024 o 4096 bytes.

O sea, son tamaños grandes. Supóngase que el disco lo manda el controlador y está en un buffer, está en una memoria del controlador y el controlador interrumpe y dice a la CPU, mirá que tenés, te terminé de leer el sector que me pediste. Bárbaro, ¿qué va a hacer la CPU? Va a ir, en principio, si no hubiera ningún otro mecanismo, va a hacer 1024 INS, operaciones de lectura de entrada a salida, sobre el controlador para leer ese buffer y traerlo a la memoria principal. O sea, va a tener que hacer IN y STORE o lo que sea como operación de memoria. Se va a tener un tráfico de CPU impresionante solamente para mover esos 1024 bytes, pongámosle, entre la entrada y salida y la memoria. El DMA es un mecanismo por el cual existe un controlador que hace eso sin que la CPU lo precise.

¿Y cómo lo hace DMA? Toma el control del bus y inicia una operación de lectura sobre el registro del controlador de entrada y salida y a la vez una operación de escritura sobre memoria. Y en un solo ciclo de reloj logra moverlo. O sea, es doblemente eficiente. No uso la CPU, que podría estar trabajando con instrucciones en su caché y sigue procesando. Y además lo hago en menos ciclos de reloj. Antes tenía que leer la instrucción, traer a un registro la entrada y salida y después escribir en la siguiente instrucción, escribir en la memoria. O sea, por lo menos cuatro ciclos de lectura y escritura para mover un byte.

Ahora lo muevo directamente en un solo ciclo. Eso es el Direct Memory Access. Y es en todas las computadoras en particular en todos los microprocesadores, en los PCs, todos esos tienen DMA. Y se usa para mucha cosa, en particular para todo lo que son trasiego de grandes volúmenes de información, por ejemplo, entre los discos, los DVDs, los puertos de Ethernet, todo ese tipo de cosas que el USB, por ejemplo, podría ser, los puertos seriales de alta velocidad, todas esas cosas funcionan con DMA. ¿Qué pasa con eso?

Lo que pasa es que aparece un nuevo agente que va a acceder a la memoria. La hipótesis que dicen hace un rato de que nadie me toca la memoria, entonces yo puedo tener copias actualizadas, dos fenómenos y no pasa nada. Aquí deja de funcionar. Hay otro que trabaja con la memoria. El acceso directo a la memoria, el DMA, la entrada-salida. Entonces, cuando trabajo con entrada-salida, con DMA, se van a aparecer las siguientes situaciones. Situación número 1.

## 02:06:20 – 02:11:19

El DMA escribe en... Línea de memoria que está en caché. O sea, hay un acceso directo que transfiere desde la entrada a la salida y lo escribe en la posición de memoria. Y esa posición de memoria está en el caché. ¿Qué problema tengo ahí? Claro, eso desactualiza inmediatamente el caché. ¿Ok?

Este problema y otros se atacan con una técnica que se llama el bus snooping. El bus snooping o fijoneo, chusmear, ¿no? Es... El controlador de Calle está continuamente viendo las transacciones en el bus de memoria. ¿Para qué? Para detectar situaciones como esta. Y la situación, si se detecta esta situación, que es el controlador de DMA escribe sobre una posición de memoria que está almacenada en Calle en ese momento, lo que hace el controlador de Calle mediante el bus Snooping es...

poner en 1 el dirty bit o sea dice que esa posición de memoria dice que esa línea de caché está desactualizada. Entonces, si bien el tag sigue estando ahí, cuando la CPU vaya a intentar acceder a esa posición de memoria, el controlador de caché va a decir esto no es un hit, esto es un miss. ¿Por qué? Porque a través de la técnica de bus snooping se dio cuenta que alguien le toqueteó, alguien le modificó la posición de memoria que estaba cacheada, que estaba contenida en el cache.

Entonces, ese escenario, cuando la entrada-salida, o sea, a través del DMA, escribe la memoria, se resuelve de esta manera. El otro caso es cuando el DMA lee en línea de memoria que está en caché. O sea, es al revés. Quiero escribir en el disco y entonces va a leer y se detecta que esa posición está en caché.

¿Tenemos problemas en ese caso? Sí, porque está desactualizada la memoria, dice el compañero. ¿Están de acuerdo? Correcto. La respuesta es sí, más o menos. Sí, pero, lo que dice el compañero, depende de la política. Sí, Raybac. Entonces, estamos en un problema político. Si es write-through, pasa nada, porque el write-through, dijimos, apenas escriben la caché, escriben la memoria, entonces la memoria siempre está actualizada respecto a la caché en materia de escrituras.

Pero, si es write-back, no. Entonces, de vuelta, el bus snooping lo que hace es, provoca la escritura. Acá lo que sucede es que el controlador de caché... Se da cuenta de la situación, frena el DMA, le quita el control del bus para frenarlo, vuelca a memoria la línea de calle,

## 02:11:20 – 02:16:21

la escribe en la memoria y libera el bus para que el DMA siga adelante. Conclusión, para el DMA no pasó nada, más que un tropezón, ahí un tironeo. Pero cuando fue a leer estaba el dato correcto. ¿Ok? Bien. Eso es en materia de DMA. ¿Qué pasa en los multiprocesadores? Tendría una CPU con un caché. Tendría otra CPU con su caché. Y ambas irían contra la misma memoria.

Ustedes luego hacen la materia... Digamos, las arquitecturas avanzadas, que es la continuación de esta, que es opcional, según diría, la hacen. Ahí ven, digamos, sistemas multiprocesadores de forma más profunda. Sistemas multiprocesadores hay muchos. El problema que estamos analizando se da en los que son con memoria compartida. O sea, porque los sistemas multiprocesadores pueden tener también su propia memoria, cada CPU. Y en ese caso no existía este problema. Habría otros, pero este no. Este se da cuando tengo una memoria única accedida entre los dos. Porque aquí pasa algo parecido a lo que estamos viendo con el DMA.

Hay otro actor que está actuando sobre la misma memoria. Tengo dos CPUs que están trabajando sobre la misma memoria. Entonces, el problema de que CPU1 escribe en línea callada... En CPU2 se resuelve igual que en el DMA. Bus Snooping, el controlador de calle del 2, estuvo viendo que acá, digamos, la CPU le escribió la línea en la memoria y inhabilita la entrada de calle con el Dictibit.

Está todo bárbaro. Pero ¿esto vale en qué caso? O sea, detectar esta situación acá en el bus snooping, que es el bus de memoria, fijonear el bus de memoria, ¿detecta esta situación en qué caso? En write-through, ¿no? CPU 1 lee en línea en caché de 2. De vuelta es parecido a lo que pasaba con el DMA. Esta CPU va a leer acá algo que está en el caché de este Si tengo política right through, no pasa nada. Si tengo política right back, estoy en el mismo problema del DMA y lo arreglo igual.

O sea que este caso de la lectura se arregla igual que en DMA. Y este caso de la escritura, cuando es right through, se arregla igual que en el DMA. Pero hay un caso que no se arregla igual que en el DMA.

## 02:16:22 – 02:19:34

que es escribir en línea que está callada en el otro CPU con política Ray-Ban. ¿Por qué? Porque en ese caso la CPU 1 escribió acá y acá no hubo nada. El controlador de calle de la CPU2 estuvo mirando el bus todo el tiempo y no detectó absolutamente nada. Entonces, esa situación con Rayback necesita un bus snooping distinto. Necesitas mirar este bus de datos. Tengo que mirar el bus de datos de la CPU con el caché.

No me alcanza con mirar el bus de datos de la memoria. ¿Y qué problema tiene esto? Que con dos CPUs tengo... Bueno, está, mira el bus de la otra. Si tengo tres CPUs. Cada uno tiene que mirar dos buses. Si tengo cuatro CPUs, cada CPU tiene que mirar tres buses. Y en general, si tengo n CPUs, tengo que mirar n-1 buses de los demás. Acá siempre miro el bus de memoria, que es uno solo. El tema es que cuando tengo política de writeback, La técnica de bus snooping no es escalable. Entonces, normalmente, cuando se llega a una situación, porque la arrayback es buena desde el punto de vista de performance, termina siendo que todo esto termina en que los sistemas de multiprocesador infinitiva, los multicore, son estos, no tienen muchos cores.

Porque la complejidad del bus snooping aumenta a medida que aumenta el número de cores. O sea, la complejidad es lineal con el número de cores o SPUs. Mientras que en el otro caso, en los demás casos, o en el caso que tuviera drive-thru, la complejidad siempre es la misma. Tengo que mirar un solo bus siempre. Bien, ¿se entendió esto? ¿Sí? ¿Preguntas?

Bueno, si hay preguntas nos vemos el lunes a las que quieran hacer el repaso y si no, suerte en el parcial y en el examen.
