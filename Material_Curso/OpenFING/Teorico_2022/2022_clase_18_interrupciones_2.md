---
id: "T08_2022_clase_18_interrupciones_2"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T08"
tema: "Entrada/salida, interrupciones y DMA"
tipo: "teorico_2022"
anio: 2022
numero: 18
titulo: "Clase 18: Interrupciones II"
duracion: "02:17:29"
fragmentos: 28
subtitulos: 1833
palabras: 13481
fuente_vtt: "OpenFING/Teorico_2022/vtt_originales/2022_clase_18_interrupciones_2.vtt"
archivo_jsonl: "OpenFING/Teorico_2022/2022_clase_18_interrupciones_2_fragmentos.jsonl"
fuente_drive: "https://drive.google.com/file/d/1eSQrtSSjFqxETN49CqnTGBfDKtGjPwD9/view"
---

# Clase 18: Interrupciones II (2022)

- **Tema:** T08 — Entrada/salida, interrupciones y DMA
- **Tipo:** Clase teórica (2022) | **Año:** 2022 | **Duración:** `02:17:29` | **Fragmentos:** 28 | **Palabras:** 13481
- **VTT original:** `OpenFING/Teorico_2022/vtt_originales/2022_clase_18_interrupciones_2.vtt` | **JSONL RAG:** `OpenFING/Teorico_2022/2022_clase_18_interrupciones_2_fragmentos.jsonl`

> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:01 – 00:05:01` | 647 | Buenas tardes. Bueno, hoy la idea es continuar con el tema de interrupcione... |
| `p002` | `00:05:01 – 00:10:03` | 616 | rutina de atención, puede suceder que haya quedado un controlador o más sin... |
| `p003` | `00:10:03 – 00:15:07` | 484 | por flanco. Bien, ¿alguna pregunta? ¿Alguna duda hasta acá de lo que ha sid... |
| `p004` | `00:15:08 – 00:20:08` | 595 | que habilitar las interrupciones porque si no, esa interrupción no va a ocu... |
| `p005` | `00:20:09 – 00:25:09` | 516 | En el IN, de vuelta, en función de si es de 8 bits o 16 bits la dirección, ... |
| `p006` | `00:25:10 – 00:30:17` | 609 | va a quedar establecida una prioridad. Obviamente la CPU no puede atender l... |
| `p007` | `00:30:18 – 00:35:22` | 408 | una prioridad igual o mayor a la del controlador que está siendo atendido p... |
| `p008` | `00:35:22 – 00:40:25` | 609 | Esta definición de máquina dedicada y no dedicada apunta a asociarlas a la ... |
| `p009` | `00:40:25 – 00:45:24` | 612 | la división de retorno, o sea, el IP, el valor actual del IP. En el caso de... |
| `p010` | `00:45:26 – 00:50:26` | 585 | digamos, extrema o radical. Y la tercera estrategia posible es hacer una co... |
| `p011` | `00:50:26 – 00:55:29` | 425 | ¿De acuerdo? Bien, ¿alguna pregunta? ¿Se entendió esto? Algunas consideraci... |
| `p012` | `00:55:31 – 01:00:33` | 554 | Y de ahí a... al equivalente de la pantalla azul. Estamos a milisegundos. B... |
| `p013` | `01:00:34 – 01:05:33` | 638 | evento del hardware. Siempre está el hardware y está el hecho de que sea si... |
| `p014` | `01:05:35 – 01:10:38` | 465 | Y esto es muy importante porque mucha gente le genera la confusión y termin... |
| `p015` | `01:10:41 – 01:15:44` | 459 | Los problemas de productor-consumidor. ¿Ustedes ya lo estudiaron eso? El pa... |
| `p016` | `01:15:46 – 01:20:46` | 422 | es menor o igual que la tasa de salida de este canal común, está todo bien.... |
| `p017` | `01:20:48 – 01:25:48` | 474 | Y ese carácter, en caso que esté, se puede leer en el registro cuya direcci... |
| `p018` | `01:25:52 – 01:30:42` | 471 | hice hincapié fuertemente en donde se sienten cómodos cada uno de ustedes. ... |
| `p019` | `01:30:56 – 01:35:56` | 405 | ¿Qué? Los canales, dice el compañero. ¿Los canales están todos de acuerdo? ... |
| `p020` | `01:35:58 – 01:41:00` | 428 | ¿Cómo hago para obtenerlo? En datos 1. Hago in datos 1 y tengo el carácter.... |
| `p021` | `01:41:00 – 01:46:01` | 379 | Voy a ver. Ah, no. Acá sí es preciso. Entonces, sí. El futuro incremento qu... |
| `p022` | `01:46:03 – 01:50:49` | 344 | Más 1. Módulo. Lar. Y acá. Terminé. Y en principio. Acá terminé la rutina. ... |
| `p023` | `01:51:08 – 01:56:07` | 418 | ¿Prom? Bien, correcto. Acá estoy asumiendo que hay en el buffer. Pero en re... |
| `p024` | `01:56:17 – 02:01:18` | 436 | No, no se modifica ese bit. Ese lo modifica el hardware. Ese bit es un refl... |
| `p025` | `02:01:18 – 02:06:30` | 446 | Tenés que resolverlo vos. Sí. Sí. Sí. Sí. A ver, para ir definiendo, el seg... |
| `p026` | `02:06:30 – 02:11:30` | 383 | Ah, a mí me encanta programar la lógica en las rutinas. A ver, ¿por qué sie... |
| `p027` | `02:11:32 – 02:16:33` | 554 | bandera en true. La bandera la inicializa en true para forzar que el primer... |
| `p028` | `02:16:33 – 02:17:29` | 99 | ¿No? Y esto no. Esta rutina se invoca si hay un evento que la invoque. Y si... |

---
## 00:00:01 – 00:05:01

Buenas tardes. Bueno, hoy la idea es continuar con el tema de interrupciones y habiendo ya presentado a nuestro personaje estrella en este tema, vamos a tratar de terminar la formalización o darle un poco más de tono académico a los distintos ejemplos de la vida cotidiana que transmitimos con nuestro relato del otro día. Y ahí hemos quedado, si no me equivoco, en lo que tenía que ver con la identificación del dispositivo que hace la solicitud de pedido de interrupción. Ahí hemos visto distintos mecanismos de detección por hardware, o sea que donde el hardware nos asistía a través de Por ejemplo, distintas líneas de pedido de interrupción, donde en función de qué línea es la que está detectando una solicitud, se definirá cuál es el controlador que está conectado a esa línea.

El mecanismo que propuso, que implementa Intel, que es a través... de una señal de interrupt acknowledge que permite una especie de handshaking, un protocolo de sincronización para que el controlador de entrada y salida que está solicitando el pedido de interrupción se manifieste y coloque su identificador en el bus de datos para que la CPU pueda leerlo y de esa manera obtener cuál es el controlador que hizo el pedido. Y después ya estaba la identificación por software donde esta tarea se quedaba de alguna forma bajo la responsabilidad del software asociado a la línea de pedido de introducción. Y esto se da en cualquier caso donde yo conecte más de un controlador de entrada a salida a una misma línea, ya sea que esa línea sea de la propia CPU ya sea que sea de un controlador de interrupciones que, por ejemplo, es el que usa Intel para adaptar su mecanismo propio a controladores de entrada-salida que no dispongan del mecanismo de Int-Int-A.

Y hemos visto que las estrategias de software que uno implemente para de alguna manera realizar la parte del código, la parte de la rutina de atención que va a proceder a identificar el dispositivo, me iba a determinar algunas características del sistema de interrupciones visto como un todo. Por ejemplo, podía estar a través del algoritmo determinando una jerarquía, una prioridad. Si, por ejemplo, mi algoritmo comenzaba siempre preguntando por el mismo controlador de entrada-salida y entonces si ese controlador de alguna forma pedía mucho iba a ser más atendido en forma preferencial respecto a otros que fueran consultados a posteriori.

Después analizamos la posibilidad de hacer un mecanismo alternativo que brindara mayor equidad en la distribución de la atención por lo menos de la CPU Y después nos quedamos con el problema que ya lo habíamos planteado en su momento de qué pasa si tengo dos controladores o más controladores a una misma línea de interrupción y tenemos que la detección por parte del controlador de interrupciones o por parte de la CPU es por flanco en vez de por nivel. Primero analizamos el caso por nivel y dijimos no pasa nada porque haga lo que haga, si yo encuentro uno, lo atiendo y salgo de la rutina, si hay otro que está pidiendo, ese pedido va a quedar pendiente porque el estado de la línea de interrupción va a estar en 1 y entonces se va a volver a invocar la rutina de interrupción y por lo tanto se va a volver a identificar aquel controlador que quedó sin atender.

Pero el caso en que la detección sea por flanco, es algo distinto y nos llevaba a un problema que en principio parecía no tener solución. Que decíamos, bueno, ¿qué pasa si mientras encuentro el primero que estaba pidiendo y lo atiendo pide otro? Ese segundo flanco en realidad no es tal, no es un flanco y por lo tanto esa interrupción no está pedida. Y entonces si yo aplico el mismo criterio de atiendo el que encontré y me voy de la

## 00:05:01 – 00:10:03

rutina de atención, puede suceder que haya quedado un controlador o más sin atender y por tanto la línea de entrada esté en 1 y no se detectan más flancos. Eso bloquea el sistema de interrupciones, con lo cual claramente es una situación que se debe evitar, porque si no estamos en un problema. Y bueno, ahí estuvimos discutiendo algunas alternativas, por ejemplo, bueno, fenómeno, En vez de atender y salir, atiendo y sigo buscando un próximo. Pero bueno, ese algoritmo de alguna forma tenía que tener algún fin, tenía que tener alguna salida. Porque eso de estar siempre buscando uno nuevo que esté pidiendo, que potencialmente haya pedido, podía conducirnos a estar continuamente buscando dentro de la tuya una interrupción y esa no es la idea.

Y si no me equivoco, el compañero por allá propuso una solución a ese problema. Aunque no supo justificarla. O sea, dijo, tengo que seguir buscando hasta dar una vuelta completa sin que haya ninguno que esté pidiendo interrupción. Y el trabajo de todos ustedes es colaborar con el compañero y encontrar la justificación. ¿Por qué es eso? ¿Por qué ese algoritmo, esa estrategia que está bien, esa sí es la solución, ya le habíamos dicho la vez pasada, ¿por qué resuelve este problema? A ver, ¿quién pensó esto y ayuda al compañero con eso? O capaz que el compañero ya lo sabe, ya estudió, ya lo pensó y encontró la respuesta.

Capaz, bueno. ¿Y? Dale. Bien, el compañero de acá dice que si es posible dar una vuelta completa y no encontrar ninguno, quiere decir que todos los dispositivos dejaron de pedir. No me convence. Suponga que yo arranco acá. Vengo así. Acá encuentro uno.

Entonces arranco. Lo atiendo. Arranco. No encuentro ninguno, ninguno, ninguno. Vengo, doy la vuelta. Vengo, vengo, vengo. Y cuando estoy llegando de vuelta y por lo tanto cumpliendo la condición de salida, este que está acá pide. Eso que acabas de afirmar no se cumple. ¿Sí? Sí. Lo que plantea el compañero es que si vamos a dar esa vuelta completa, ese que podría haber pedido después, que pasamos por él, va a haber generado un flanco.

Porque lo que sí me asegura dar una vuelta completa y no encontrar ninguno, lo que me asegura es que en algún momento... Ninguno estaba pidiendo y en ese momento la entrada estaba en cero. La entrada de pedido, o sea, la línea de pedido de interrupción estaba en cero. Con lo cual, si al momento de salir de la rutina, alguno está pidiendo, en ese momento, quiere decir que existió un flanco y quiere decir que ese flanco se pudo detectar y por tanto vamos a volver a ingresar a la rutina para atender el nuevo pedido de interrupción. Yo no puedo asegurar que en el momento en que voy a salir de la rutina, cuando di la vuelta completa sin encontrar ninguno, en ese momento yo no puedo asegurar que no haya ninguno pidiendo. No puedo, no tengo forma.

Pero sí lo que puedo hacer es asegurar que en algún momento entre que empecé a recorrer y terminé el recorrido, en alguno de esos momentos estaban todos en cero. ¿Ok? ¿Sí? Fíjense que ese algoritmo siempre, si encuentro a uno que está pidiendo, tengo que parar, atender y arrancar de vuelta la vuelta completa. Siempre la vuelta es desde el último que atendí. Vuelta completa. Porque no es recordar una vuelta y listo. No. Tengo que recordar una vuelta completa sin atender a ninguno. ¿OK?

Bien. Efectivamente, esa es la solución del algoritmo. de ese problema de las interrupciones, las múltiples interrupciones en el mismo porto de entrada o porto de pedido con detección

## 00:10:03 – 00:15:07

por flanco. Bien, ¿alguna pregunta? ¿Alguna duda hasta acá de lo que ha sido este tema? Bueno, nos queda hablar de algunos aspectos. Uno de ellos es la habilitación de interrupciones. ¿Se acuerdan que dijimos que nuestro amigo C.P. Rodríguez, si estaba... o estaba muy presionado porque tenía el examen encima y quería concentrarse y no quería ser molestado, tenía básicamente dos mecanismos para cumplir ese objetivo de no ser interrumpido.

Uno era, dijimos en el ejemplo, ponerse auriculares, por ejemplo, y no escuchar ni el timbre, ni la puerta, ni el teléfono, ni nada. O sea, ignorar por completo... todas las posibles interrupciones o pedidos de interrupción que hubieran en el sistema. Y la otra era una estrategia más selectiva, donde se actuaba sobre el dispositivo. Se desconectaba el teléfono, se apagaba el timbre o lo que fuera. Y entonces en ese caso se admitían o se admiten algunas interrupciones y otras no. A nivel de la computadora pasa exactamente lo mismo. Y tenemos dos alternativas.

Lo que se llama habitualmente enmascaramiento. Que esto ya lo mencionamos la vez pasada. Y lo que podríamos decir la deshabilitación. Deshabilitación. En el enmascaramiento se acuerdan que lo mencionamos cuando vimos cómo era el proceso que hacía la CPU para invocar la rutina, o sea, para atender al dispositivo y terminar invocando la rutina. Y dijimos lo que consiste es en poner a cero un bit que típicamente está en el registro de estado del procesador y ese bit se usa haciendo un AND con el hardware que detecta la condición de pedido de interrupción.

Y ese AND es lo que se considera como el pedido efectivo. Es decir, lo que la CPU entiende como que hay un pedido de interrupción. Ese bit recibe distintos nombres. Depende del procesador. Es el bit enable e interrupt. Trap, Enable, no sé. Hay distintos nombres. Y en particular en el 8086 hay dos instrucciones que trabajan sobre ese bit. Las instrucciones específicas para el caso 8086 son CLI y STI. CLI es Clear Interrupt.

Y STI es Set Interrupt. Esto, la primera, la CLI pone a cero ese bit y por tanto inhibe que las interrupciones sean procesadas por la CPU. La STI pone a uno ese bit y por lo tanto habilita el procesamiento de las interrupciones por parte de la CPU. Como dijimos, esto es general a la CPU, o sea, ignora o acepta todas en este caso. Y recuerden dos situaciones. Las interrupciones, o sea, la rutina de atención o interrupción, comienza con ese bit en cero, porque de alguna manera es como que la CPU hubiera ejecutado la instrucción CLI en el proceso de invocar a la rutina de atención.

Si por algún motivo, estando en una rutina de atención a la interrupción, yo tengo necesidad de esperar un evento que ocurre y que es detectado por otra rutina de interrupción, necesariamente voy a tener

## 00:15:08 – 00:20:08

que habilitar las interrupciones porque si no, esa interrupción no va a ocurrir, ese evento que estoy esperando nunca va a suceder y por lo tanto me voy a quedar trancado en mi rutina de interrupción. Por lo tanto, en ese caso hay que usar la instrucción STI a nivel de ASCEND. Nosotros a nivel de alto nivel, o sea, a nivel del lenguaje C, usamos dos funciones. Disable y Enable. Disabilito o habilito. Y esas dos funciones que usamos cuando hacemos programas de alto nivel y estamos trabajando con interrupciones, tienen su correlato en estas dos instrucciones de máquina. La CLI para el Disable, la CTI para el Enable.

¿Ok? Otra condición, que me olvidé de decir es la segunda, es todas las CPUs encienden con las interrupciones deshabilitadas. Con lo cual, en algún momento, antes de poder manejar interrupciones, hay que hacer un enable. Hay que hacer un STI si estamos escribiendo en lenguaje ensamblador. ¿Ok? Si no hacemos un enable no va a andar nada, no va a andar las interrupciones y por lo tanto el sistema que esté construyendo en base a las interrupciones no va a funcionar. La otra vía, la deshabilitación, es la que corresponde a trabajar, actuar sobre los controles de entrada y salida y configurarlos para que no pidan interrupción.

Y ahí esto se hace típicamente sobre el registro de control o algún registro de control de los que tienen el control de entrada-salida. ¿Se acuerdan que cuando hablamos de entrada-salida dijimos típicamente los controladores de entrada-salida tienen uno o más registros de control que sirven para configurarle parámetros de funcionamiento? entre los parámetros de fusionamiento que puedo configurarles es si habilito o no que genere interrupciones. Inclusive en algunos casos se puede hacer eso en forma más granular. Por ejemplo, los controladores que tienen múltiples fuentes de posibles pedidos de interrupción, yo puedo controlar a cada uno en forma individual.

Por ejemplo, un controlador de comunicaciones puede generar interrupciones porque recibe un mensaje o porque terminó de transmitir un mensaje o porque detectó un error en el mensaje o un error en la transmisión. Ahí tengo cuatro fuentes posibles de interrupción. Algunos controladores, no todos, me permite elegir cuál de estas va a interrumpir y cuál no. O sea que yo puedo configurar en forma individual la habilitación de los pedidos de interrupción por parte del controlador de entrada-salida. ¿Se entiende? Entonces, si yo quiero hacer esto, básicamente voy a tener que, a través de instrucciones out, a través de...

se acuerdan el out y el in que nosotros también lo vemos a nivel de C como funciones y a nivel de assembler es la out y la in en la cartilla tienen la sintaxis pero básicamente la instrucción out Por la instrucción IN recibe un único parámetro que es la dirección. Y este, perdón, no, recibe dos AL también. En cualquier caso, el registro que se puede usar es AL o AX en función de si estoy leyendo un puerto de 8 bits o un puerto de 16 bits. Y después lo que tengo que brindar es la dirección.

La dirección es la dirección de entrada-salida, es la dirección donde está el controlador y en particular donde está el registro específico del controlador que yo quiero leer o que quiero escribir. Y entonces lo que hago es coloco en AL o en AX, coloco el valor que quiero escribir y escribo. En un inmediato o en el registro de X coloco la dirección donde quiero escribir y hago out y eso escribe en ese lugar.

## 00:20:09 – 00:25:09

En el IN, de vuelta, en función de si es de 8 bits o 16 bits la dirección, ahí tiene que ir en el registro de X o no, etc. Eso todos los detalles están en la cartilla. El resultado de la instrucción IN va a depositar en AL o en AX lo que se lea de ese inicio. de esa posición de entrada a salida. A nivel del lenguaje C de alto nivel, trabajamos también con dos funciones, out, que recibe el valor a escribir y la dirección donde se quiere escribir, e in, que recibe la dirección y devuelve lo que lee. Out no devuelve nada, out en realidad es un procedimiento, no devuelve. Bien, entonces esto en materia de cómo manejamos la posibilidad de que habiliten o que ocurran o no las interrupciones.

Para terminar con este punto nos queda mencionar que en general todas las CPUs tienen una entrada adicional de pedido de interrupción que se llama NMI. y NMI significa Non Maskable Interrupt. Un pedido de interrupción no es mascarable. La entrada NMI de pedido de interrupción es una entrada que no está afectada por el bit de habilitación ese que me permite modificar en el caso de 8086 la instrucción CLI o la instrucción STI. Y por lo tanto, todo pedido de interrupción que se genere en la entrada NMI siempre va a provocar la tensión por parte de la CPU. Esta entrada la CPU la tiene pensando en implementar cosas como, por ejemplo, detectar que hay un apagón y que, por lo tanto, la energía se está yendo.

y entonces con los últimos electrones que puedan circular, voy por ejemplo a salvar las cosas en algún lugar. O sea, a salvar los registros en una memoria Neolatina. O habilito una batería para que me mantenga el estado. paso a alguna situación que pueda bajar la energía y seguir funcionando. Son para situaciones de emergencia, donde tengo que siempre estar en condiciones de atender esa solicitud. El diseño del PC no la usa. La tiene el 8086, pero el PC decidió no usar esto. Por lo tanto, no hace nada con eso. Está no utilizada la entrada. Bien.

Siguiente punto que vamos a comentar, también ya algo estuvimos avanzando. ¿Qué es el tema de las prioridades? Las prioridades lo que determinan es Si hay dos o más pedidos de interrupción que de alguna forma se dan en el mismo tiempo, bueno, ¿qué hago? ¿Qué hace la CPU en ese caso? ¿A cuál procesa primero? Y demás. Y los dos escenarios donde esto puede ocurrir son las interrupciones simultáneas o las interrupciones que podemos llamar anidadas.

O sea, una dentro de otra. Anidadas. En el primer escenario tenemos la situación en la cual ocurren dos pedidos o más de interrupción al mismo tiempo. y son detectados al mismo tiempo. Supongamos que estamos en una condición en la cual la detección es por hardware, con lo cual no va a depender del algoritmo que hagamos nosotros. Bueno, ¿qué sucede en este caso? Y sucede que dependiendo de cómo esté estructurado el hardware,

## 00:25:10 – 00:30:17

va a quedar establecida una prioridad. Obviamente la CPU no puede atender las dos interrupciones al mismo tiempo. Tiene que elegir siempre por una de ellas. Fíjense además que cuando decimos al mismo tiempo significa durante el tiempo en el cual es la detección posible y que no hay una tensión todavía disparada. Por ejemplo, si las interrupciones están habilitadas Durante todo el ciclo de ejecución de una instrucción, se acuerdan que la CPU se fijaba al final del ciclo de instrucción si había un pedido de instrucción, puede caer pedido de instrucción. No tiene que ser exactamente en el mismo instante del tiempo, sino que puede ser todo en esa ventana de tiempo generada por la ejecución de instrucción.

Pero además, si tenemos las instrucciones deshabilitadas, La ventana de tiempo que genera la simultaneidad de pedidos es mucho más grande, que es durante todo el tiempo en el cual tuvimos las interrupciones deshabilitadas. Bueno, en este caso lo que sucede es que Dependiendo de cómo sea el hardware va a quedar establecido en forma fija, por ejemplo, el mecanismo INT, INT A determina en forma fija quién tiene prioridad, porque se acuerdan que se encadenaba el INT A y el primer controlador de la cadena que tuviera un pedido de introducción era el que informaba el ID, con lo cual si había más para aguas abajo de esa cadena, tenía que esperar.

Entonces, ahí ya se establece una prioridad por hardware. Otra forma, las CPUs que tienen, por ejemplo, entradas codificadas o tienen múltiples entradas, típicamente le asignan prioridad en función del número de entrada. Y si la tengo codificada, va a depender del hardware de codificación. En caso de que haya dos al mismo tiempo que piden, cuál es el número que presenta. Y es un problema resolver porque ese codificador tiene que estar bien hecho, porque cuando hay dos tiene que presentar solamente una, porque si no sería un desastre. Eso es cuando está determinado directamente por el hardware. Pero hay condiciones que si bien lo determina el hardware, son configurables.

Por ejemplo, el controlador de interrupciones. Cuando yo tengo el controlador de interrupciones, ese dispositivo me permite configurarle qué prioridad le va a dar a cada una de sus líneas. Las CPUs que tienen múltiples líneas no codificadas también podrían tener una forma de configurar la prioridad asignada a las distintas entradas de pedido de interrupción. Bien. Y entonces, Ya sea por el hardware en forma rígida o por el hardware programable a través del controlador, cuando ocurren dos simultáneas, al momento de informarle a la CPU cuál es el dispositivo, va a ser elegido el que tenga la mayor prioridad asignada en forma fija o programada.

Básicamente esa es la situación. Y el otro caso de interrupciones anidadas estamos hablando de cuando una interrupción tiene que interrumpir a la rutina de atención de una interrupción que está siendo procesada porque pidió antes. ¿Qué sucede en ese caso? Bien, obviamente si... La rutina de atención de la primera interrupción que sucedió no habilita las interrupciones, no sucede nada. O sea, esto ni siquiera se discute. Lo que hay que analizar es, suponiendo que la rutina de atención a la interrupción de la que se está procesando habilita las interrupciones, ¿qué pasa si llega una nueva interrupción?

Y ahí hay distintos esquemas y uno en particular tiene en cuenta las prioridades. Y entonces, ya sea el controlador de interrupciones, ya sea el hardware de ACPU que tenga múltiples entradas, ya sea el que defina, va a procesar eso como un pedido de interrupción siempre y cuando El nuevo pedido, el controlador está pidiendo ahora, tenga asignada

## 00:30:18 – 00:35:22

una prioridad igual o mayor a la del controlador que está siendo atendido por la rutina en este momento. Entonces, un controlador, un pedido de interrupción generado por un controlador al cual se le asigna una menor prioridad que el que está siendo atendido actualmente, en ese caso, ese controlador no puede interrumpir a la rutina actual de atención, aunque estén habilitadas las interrupciones. para hacerlo tiene que tener por lo menos el mismo nivel de claridad. Bueno, preguntas Bueno, con todo esto que estuvimos viendo, básicamente lo que hemos hecho es mencionar, digamos, la funcionalidad a nivel de la CPU, a nivel de la computadora, de los distintos ejemplos que asociamos con nuestra vida cotidiana en el cuentito que hicimos.

Y con esto más o menos cerramos lo que tiene que ver con llamémosle la teoría del mecanismo de interrupciones. Ahora vamos a ver un poco más del lado del software, o sea, algunas consideraciones vamos a realizar sobre cómo se desarrolla software en un ambiente de interrupciones, cómo escribo rutinas de interrupción. Entonces vamos a ver la programación bien El primer elemento fundamental que tiene que tener en consideración cualquiera que quiera programar una rutina de atención a la interrupción es el problema de salvar el contexto.

En términos generales, Salvar el contexto es mandatorio, porque por definición de lo que es el mecanismo de interrupción, existe un programa, o eventualmente otra rutina de interrupción, que está siendo interrumpido para ejecutar el código que yo estoy escribiendo como rutina de atención. Esa interrupción, como dijimos en la definición, es asíncrona a la lógica del programa, que es interrumpido y está fuera de su control, con lo cual el programa no sabe que fue interrumpido y si alguien le toca, ese alguien sería la rutina de atención, modifica alguna parte de su contexto, sus contextos son todas subvariables tanto las variables globales, las temporales, como todas las variables que puedan estar en ese momento con sus valores, si alguien toca eso, incluyendo los registros de la CPU, puede provocar un desastre a nivel de la lógica del programa que fue interrumpido.

Entonces, salvar el contexto es mandatorio. Aunque puede haber excepciones. y eso tiene que ver con la modalidad que nosotros concebimos en qué modalidad va a trabajar la computadora a la cual nosotros vamos a estar diseñando o programando rutinas de interrupción. Y ahí tenemos dos situaciones. Tenemos la máquina no dedicada y la máquina dedicada.

## 00:35:22 – 00:40:25

Esta definición de máquina dedicada y no dedicada apunta a asociarlas a la característica de para qué se usa. Y cuando decimos máquinas dedicadas, típicamente nos referimos a computadoras que están destinadas a un uso específico y concreto, típicamente en el mundo de los microcontroladores o los controladores. Por ejemplo, la computadora que maneja un ascensor, que maneja un semáforo, que maneja un auto, que maneja un lavarropa, que maneja un microondas. Porque en definitiva se llamará microcontrolador, microprocesador, lo que sea, son pequeñas computadoras que están manejando todo eso. Eso es una máquina dedicada, porque un semáforo en principio trabaja para eso.

La máquina esa lo que hace es apagar las luces y no se dedica a otra cosa. No resuelve ocasiones diferenciales, no hace nada de eso. Se dedica a controlar el tránsito de una esquina. Por contraposición, las máquinas no dedicadas son las otras. Son las que son, llamémosle, de propósito general, que, digamos, tienen múltiples aplicaciones dependiendo de cada momento del tiempo. Otra característica que la diferencia es que la máquina dedicada uno puede asumir que fue programada por el mismo equipo de desarrolladores o por equipos coordinados. O sea que hay un trabajo, llamémosle monolítico, donde por más complejo que sea el sistema, va a haber equipos, pero que responden a un trabajo conjunto. dado que el objetivo es uno solo.

En las máquinas no dedicadas esa hipótesis no es posible, no se cumple, porque uno tiene que suponer que va a correr programas hechos de múltiples procedencias, desarrollados por equipos completamente desconectados y diversos. Entonces Pensando en las máquinas no dedicadas, además típicamente tiene un sistema operativo. Donde al final del día las interrupciones son manejadas por el sistema operativo. Con lo cual, si uno quiere escribir rutinas de interrupción en una máquina no dedicada, seguramente va a terminar escribiendo parte del kernel del sistema operativo. Porque no hay a nivel de usuario la posibilidad de manejarnos a ese nivel.

Las máquinas no dedicadas, en contrario, sí. No tienen sistema operativo, en general no lo tienen y es más habitual poder enfrentarse a tener que desarrollar sistemas con interrupciones. La ventaja que tengo ahí es que potencialmente podría coordinarme entre todos los equipos de desarrollo para no tener necesidad de salvar el contexto. Porque, por ejemplo, si sabemos que el programa principal usa el registro A y el B, bueno, en la rutina de atención no uso ni el A ni el B. No siempre eso es posible porque se acuerdan que, especialmente en Intel, que es bastante quisquilloso con eso de que este registro se usa para esto y no para aquello, no sé qué, no sé cuánto.

No siempre es tan fácil coordinar de que yo te uso estos registros y vos usas estos, porque hay instrucciones que necesariamente usan un solo registro, un solo tipo de registro, con lo cual se complica. Pero, por ejemplo, si yo trabajo con una máquina RIS que tiene 32 registros, de los cuales 31 son usables y son todos igualitos, no es tan difícil decir, bueno, vos usás 10, vos usás 10 y vos usás 10. Listo. Tenemos resuelto el problema. ¿OK? El otro tema que tiene que ver con la programación de rutinas de atención a la instrucción es el de la estrategia.

La estrategia de programación. Perdón, capaz que una observación creo que ya la mencionamos, pero... Para salvar el contexto, en el caso de Intel, que es una arquitectura que tiene stack, lo razonable, lo más directo, lo que usa todo el mundo, es salvar el stack. En el caso de Intel, el Intel, digamos, toda CPU tiene que salvar necesariamente

## 00:40:25 – 00:45:24

la división de retorno, o sea, el IP, el valor actual del IP. En el caso de Intel, se acuerda que mencioné, también salva la FLAX, o sea, el registro de estado del procesador, pero no salga más nada. Entonces, todo lo demás que yo vaya a utilizar, todos los registros que yo vaya a utilizar en la rutina de atención, deben ser salvados mediante push y recuperados mediante pops en el orden inverso para poder mantener los valores de los registros. En ese sentido, se parece mucho a esas funciones que mencionamos en su momento recursivas o no, que salvan el contexto del programa llamador, o sea, no tocan los registros del programa llamador.

Bueno, una rutina de atención de interrupción es como si fuera una rutina de esas que preserva el contexto. Solamente como el programa llamador no sabe cuándo la va a llamar, porque es interrumpido, tiene que tomar alguna precaución adicional al respecto. Volviendo entonces a la estrategia de programación. Esto está vinculado al siguiente problema. Cuando yo, en particular en las máquinas dedicadas, pensando en, ok, me piden que construya los programas necesarios para que una CPU... con determinados puertos de entrada y salida, determinados controladores y bla, bla, bla, funcione como, no sé, el control para una máquina que hace pan.

La máquina hace pan, tiene un motor que gira ahí, entrevea la masa y después otro, digamos, un interruptor que enciende una estufa y la calienta, un horno, no sé qué, y sale el pan. Pongámoslo ahí. Entonces, todo para ese procedimiento, para todo ese proceso que yo tengo que hacer, hay una cierta lógica. Hay una serie de cosas que tienen que suceder, una serie de eventos que yo voy a tener que considerar. voy a tener que mirar la velocidad de rotación del motor para tener en cuenta la velocidad, voy a tener que medir la temperatura del horno y en función de eso encender la segunda parrilla o no, no sé, cosas, lógica.

Ese sistema va a tener que tener determinada lógica implementada en el programa, en los programas que constituye. Y ahí surgen básicamente tres alternativas de estrategia que es ¿Dónde programo esa lógica? ¿Dónde coloco esa lógica? Y las estrategias hay dos extremas que es sólo el main o sólo en ISR, Interrupt Service Routine o mezclado. Cuando yo digo que la lógica está solo en el main, solo en el programa principal, quiero decir que las rutinas de interrupción solamente van a ser algo muy chiquito.

Por ejemplo, van a modificar el valor de una variable bandera que va a decir ocurrió la interrupción. Y esa variable va a ser mirada en forma continua por el programa principal y va a actuar en función de eso. Pero toda la lógica de la secuencia de eventos, los controles y todo lo que pasa va a estar en el programa principal, en el main. Esa es una estrategia extrema. La otra estrategia extrema es el programa main, y estoy hablando siempre de una máquina dedicada en este caso, el programa main simplemente inicializa todo, instala las rutinas de interrupción, inicializa todas las variables, habilita las interrupciones, eso es obligatorio, Y se queda en un loop eterno.

Un while true, punto y coma. Listo. Y toda la lógica está en las rutinas de atención a la interrupción que tenga el sistema. Todo lo que tengo que hacer, lo que tengo que verificar, las acciones que tengo que tomar y lo que tengo que escribir en los puertos de entrada y salida para que las cosas ocurran y todo lo demás, está en las rutinas de interrupción. Esa es la segunda estrategia básica.

## 00:45:26 – 00:50:26

digamos, extrema o radical. Y la tercera estrategia posible es hacer una combinación. Parte de la lógica está en el programa principal y parte de la lógica está en las rutinas de atención e interrupción. En el curso nosotros no tenemos ninguna preferencia por ninguna de estas estrategias. Para el curso, si quieren una recomendación, es eviten la última. La última, que es la mezclada, es la más complicada porque rápidamente puede conducir a errores.

Son más claras las que son solo main o las que son solo ISR. Y entre esas dos, sinceramente, No hay una recomendación porque va a depender de cómo funcione la cabeza de cada uno de ustedes. Hay gente que piensa en forma más eficiente en modo secuencial, que se llama, y hay gente que piensa en forma más eficiente en modo evento. Los que piensan en forma secuencial y piensan en la secuencia de las cosas, ¿no? Esas personas deberían ir por la opción solo a main. Los que piensan más fácilmente las cosas como cosas que ocurren, eventos que ocurren y que se atienden, esos deberían ir por el lado de solo ICR, solo en la rutina de atención.

Porque justamente son los dos casos extremos, ¿no? Pero como les digo, para el curso ustedes pueden hacer lo que quieran. Nosotros no pedimos nada en esto. Solamente que funcione, básicamente. En la vida real es un poquito distinto. En la vida real, si alguna vez se topan con esto en su vida profesional, la recomendación es la primera. ¿Por qué? Por lo siguiente. O mejor dicho, la primera o la tercera, pero que las rutinas de atención a la interrupción sean lo más chicas posibles.

¿Cuál es el problema? Hacer el debug de rutinas de interrupción es muy complicado. Porque, ¿qué pasa? Cuando yo tengo un ambiente de debug, básicamente lo que yo hago es colocar breakpoints en mi código y entonces cuando llego a ese lugar se detiene, me permite analizar la memoria, todas las variables, mido todo, ejecuto paso a paso, todo ese tipo de cosas que se usan en los debuggers. El problema es que las interrupciones ocurren cuando quieren las interrupciones, no cuando yo quiero. Y entonces, si yo coloco un breakpoint en una interrupción, ejecutar paso a paso después de esa interrupción, por ejemplo, no reproduce exactamente lo que ocurriría en la vida real cuando ese código esté corriendo en tiempo real.

Porque los eventos que va a considerar son otros. Las interrupciones o no, los tiempos entre interrupciones van a ser distintos, van a estar distorsionados por el debugging. Entonces, si yo coloco lógica muy compleja en la interrupción, voy a tener pocas herramientas para depurar eso. Porque mis debuggers no van a funcionar bien. Van a darme pistas de lo que puede estar mal, pero no me van a ayudar demasiado porque el factor tiempo, el factor simultaneidad, el factor que tiene que ver con cómo ocurren los eventos en el tiempo real, no son sencillos de reproducir, no son sencillos de simular en un ambiente controlado como es el ambiente de debugging.

Yo diría que prácticamente es imposible de variar lógica en rutines de interrupción, con lo cual si yo la mantengo muy acotada, que sea un código muy sencillo, que fácilmente, simplemente por técnicas estáticas de depuración, yo pueda determinar que ese código está correcto, entonces eso me facilita el problema. y me permite devaluar con técnicas más clásicas el programa principal y la lógica que esté en él.

## 00:50:26 – 00:55:29

¿De acuerdo? Bien, ¿alguna pregunta? ¿Se entendió esto? Algunas consideraciones para las interrupciones en 8086. Algunas de ellas ya hemos estado conversando. tanto en la clase del otro día como hoy, pero vamos a, digamos, a numerarlas todas juntas. Primero, como dijimos, el 8086 implementa un mecanismo de identificación por hardware con una ID De 8 bits.

Dijimos que el mecanismo SINTA también se puede implementar usando un controlador de interrupciones que me facilite el tema de poder trabajar con controladores que no tengan esa capacidad de identificarse por sí mismos. ¿Ok? Con SID de 8 bits utiliza un vector de interrupciones para obtener la dirección de la rutina el cs dos puntos ip ese vector de interrupciones en el caso de 8086 tiene 256 elementos porque corresponde a los 8 bits del identificador.

El identificador va a funcionar como un índice a ese vector y por lo tanto con 8 bits puedo representar 256 identificadores distintos. Tengo un vector de interrupciones de 256 elementos y cada elemento tiene 4 bytes. ¿Por qué? Porque tiene que guardar la dirección segmentada de donde está la rutina de atención de interrupciones para SID, para cada uno de los SID. Por ejemplo, supónganse que interrumpe el controlador de teclado del PC. Se identifica con el número 5, ¿no? Lo que hace la CPU Intel es va a elemento 5 contando desde 0, o sea multiplica por 4 el 5 y en ese lugar va a tener la dirección IP y en los dos siguientes el code segment, el nuevo valor que va a tener que usar para el segmento de código y el nuevo valor que va a tener que usar para el punteo de instrucción.

Se acuerdan que siempre es liquid Indian, con lo cual lo primero que está en la memoria es el nuevo punteo de instrucción y lo siguiente es el nuevo valor del code segment. Una de las tareas que yo tengo que hacer cuando trabajo con interrupciones en 8086 es instalar la rutina de interrupción. Instalar la rutina de interrupción consiste en escribir su dirección en el vector. Entonces yo tengo, yo sé dónde va a quedar en la memoria mi rutina y entonces lo que hago es guardarla, guardar esa dirección en el vector, porque si yo habilito las interrupciones sin que ese vector haya sido completado, la CPU va a procesar el pedido y va a ir a buscar ese lugar y no va a encontrar nada, con lo cual se va a ir, como se dice habitualmente, a las chapas.

## 00:55:31 – 01:00:33

Y de ahí a... al equivalente de la pantalla azul. Estamos a milisegundos. Bien. ¿Se acuerdan que guarda el IP y el CS y también guarda la FLAX? O sea, En el stack, cuando ocurre una interrupción y es atendida, al comenzar a ejecutar la rutina de atención a la interrupción, lo que está arriba son las flags y después está el punteo de instrucción y el segmento de código. Eso es lo que se encuentra en el stack. Nosotros no...

No vamos a hacer muchas consideraciones en el curso porque esto no es un curso de Assemble, así que no nos interesa. Pero si algún día se enfrentan con esto, si se les va a ocurrir habilitar las interrupciones o tienen necesidad de habilitar las interrupciones dentro de una rutina de atención e interrupción, tengan cuidado de hacer lugar en el stack, cambiar el stack. Porque hay una regla no escrita que todos los compiladores respetan. y que todo programador debería también respetar, que es ningún programa puede consumir todo el stack. Tiene que dejar lugar por lo menos para un pedido de interrupción. O sea, por lo menos tiene que dejar 6 bytes libres en el stack.

Porque si no, cuando viene la interrupción no hay lugar en el stack Y ocurre algo peor. Da una excepción. Lo que se llama una excepción que es Stack Overflow. Y ahí de vuelta a las chapas. Entonces, lo único que uno tiene asegurado es que hay 6 bytes disponibles para mi rutina, para esta instancia. Pero si yo dejo que otro interrumpa, tengo que hacer lugar. Lo más normal es cambiar de Stack. O sea, modificar el valor del stack segment y del stack pointer apuntando a un nuevo stack de mi rutina de interrupción para que los que interrumpan usen ese stack y no el del programa interrumpido.

¿Se entiende? Pero esto, insisto, es para si algún día se cruzan ahí contra el que hacer algo en serio, se preocupen por eso. Acá en el curso nosotros asumimos que eso existe. No importa. Hay lugar. Bueno, de una rutina de interrupción se vuelve con la instrucción RETI. La instrucción RETI dispara el proceso inverso que hizo el 8086 para invocarla, que es tomar del stack la FLAX, el punto de instrucción y el segmento de código. Lo hace en el orden inverso en que lo hizo la CPU al momento de invocar.

Y eso hace que se pase a ejecutar la instrucción que estaba a continuación en el programa, en la lógica del programa, de la instrucción donde ocurrió el pedido de introducción y fue aceptado. Y aquí no pasa nada, digamos. Si todo hicimos las cosas bien... Si antes de ejecutar la red I tuve la precaución de hacer el pop de todos los registros que estuve tocando y recuperé los valores originales que tenía el programa llamado, el programa que fue interrumpido. Cuando ejecuto la red I, todos felices, sigue todo bien y el programa siguió curso. El procesador Intel también... tiene una instrucción INT.

Y aquí tenemos que tener cuidado. Porque esta instrucción INT que tiene el Intel 8086 puede dar lugar a confusiones. Las interrupciones son, de acuerdo a la definición, rutinas invocadas por el hardware o alteraciones de la lógica de la secuencia de ejecución provocadas por un

## 01:00:34 – 01:05:33

evento del hardware. Siempre está el hardware y está el hecho de que sea sincrónico. Todo eso Es así en las interrupciones, en lo que se llama interrupción. Entonces, en ese contexto, una instrucción int para que se pueda ser ejecutada por un programa no parece tener mucho sentido porque contradice completamente la definición, porque sería bajo el control del programa, en forma sincrónica, o sea, cuando quisiera él. ¿Qué pasa? Lo que pasa es que la instrucción INT básicamente es un call que usa el mecanismo del vector de interrupciones para acceder a la dirección de la rutina a la cual quiere llamar.

Y entonces, en vez de hacer un sistema paralelo, Intel dijo, bueno, pongamos la instrucción INT, que en realidad... No es una interrupción de hardware, sino que es una invocación a una rutina que utiliza en realidad el mismo mecanismo que usa las interrupciones para hacer la invocación. ¿Para qué sirve esto? Lo que sirve es justamente... para poder ubicar rutinas en cualquier lugar de memoria que sean accesibles para cualquier programa que corra en la máquina. Por ejemplo, el punto de entrada al sistema operativo se guarda o se invoca a través de una int en lenguaje asamblador en 8086.

Porque yo no sé el punto de entrada del sistema operativo, dónde va a quedar cargado. Por eso va a depender de la versión del sistema operativo, de cantidad de cosas. Entonces, cuando el sistema operativo carga en la memoria, deja en un lugar del vector de interrupciones, conocido para todos los programas que van a correr bajo ese sistema operativo. Y entonces, es una forma sencilla de que el programa lo puede invocar sin saber necesariamente dónde es que está. es lo que se llama la posibilidad de escribir, digamos, programas relocables, o sea, relocalizables, que puedas ubicar en cualquier lugar de la memoria y que no haya problema de invocarlos. Entonces es un mecanismo, insisto, que usa, es una forma de invocación que usa el mismo mecanismo de las interrupciones.

El 8086, como todas las CPUs en general, tiene también Otra funcionalidad que usa el mecanismo de las interrupciones que son las excepciones. ¿Qué es una excepción? Una excepción es un evento que lo genera, en este caso, la propia ejecución del código. El ejemplo más típico que se usa para lo que nosotros vemos acá es la división por cero. Supongan que ustedes hacen por error una división por cero. Claramente la división por 0 no está definida. Con lo cual el procesador va a generar esta situación excepcional que lo que va a hacer es invocar a una rutina que esté en un lugar específico del vector de interrupciones que está dedicado a las excepciones.

Que si no me equivoco es la posición 0. Entonces Eso va a permitir establecer que exista un código que tome ese error y proceda a hacer algo. Por ejemplo, cancelar el programa que está corriendo, o sea, hacer alguna cosa. Típicamente las excepciones son capturadas por el sistema operativo en caso de que sea una máquina no dedicada. Otras excepciones ustedes van a verlas el año que viene en sistemas operativos que tienen que ver con el sistema de páginas y con otra cantidad de cosas, con el sistema de paginación de memoria y otra cantidad de cosas, memoria virtual y demás. Pero son, digamos, condiciones que se dan por la propia ejecución del software dentro del sistema.

A diferencia de las interrupciones, no la genera el hardware externo, la entrada-salida, sino que la genera la propia ejecución de instrucciones por alguna situación no esperada que se da, no admitida, la cual se puede llegar y también usan el mismo mecanismo. Pero no confundamos en ningún caso las excepciones y menos que menos la instrucción int para... con lo que es las interrupciones.

## 01:05:35 – 01:10:38

Y esto es muy importante porque mucha gente le genera la confusión y termina suponiendo que si uno en un programa pone la instrucción int fuerza que el evento de hardware ocurra. No, no va a ocurrir el evento de hardware porque uno invoca la rutina. Justamente. El evento de hardware hace la invocación automática en la rutina a través del mecanismo de interrupciones. La instrucción int es para otra cosa. Nunca se puede usar para hacer que ocurran eventos de hardware. Eso no es así.

¿Se entiende? ¿Preguntas? Sí. Bueno, justamente ahí lo que voy a tener que hacer es que, sí, de alguna forma generar el evento de hardware. Por ejemplo, si es un controlador de comunicaciones, mandarle un carácter para que el tipo lo reciba y haga algo. Si es, las más fáciles son las llavecitas, ¿no? De que interrumpe, es un botón e interrumpe, ¿no? Pero las otras tenés que encontrar alguna manera de generar el evento, efectivamente.

Si no, está difícil. ¿Más preguntas? Bueno, si no hay más preguntas, todo lo que se puede ver teórico... de este tema es esto, no hay mucho más. Y de hecho, si se fijaron, se podría haber dado toda la clase pasada si no hacíamos el cuentito, pero claro, quedaba mal porque iba a quedar en deuda con esta generación y no les contaba la fábula de nuestro amigo C.P. Rodríguez. Y además, bueno, es un nuevo intento de que les quede esta idea, porque esta idea es complicada. O sea, parece que uno mira acá y dice, ah, sí, prioridades, cosas, etc.

Listo. El problema es que plasmar esto en la práctica no es tan sencillo. Porque el tema de los eventos, el tema de que las cosas ocurren en algún momento, y que yo no controlo en qué momento ocurren, y tengo que reaccionar apropiadamente, y tengo que pensar... de alguna forma en cosas que ocurren en paralelo, no es tan sencillo. Por eso es muy importante en este tema que ustedes hagan práctica. Ustedes que vayan al taller de los prácticos porque ahí es donde se juega gran parte de este partido. Como les dije, en mi opinión hay dos grandes temas complicados en esta asignatura.

Uno es la representación interna de datos y este es el segundo. Interrupciones es el segundo problema o tema complejo difícil de aprender, o sea, de internalizar y que ustedes naturalmente puedan encarar un problema de interrupciones y sepan cómo resolverlo o por dónde ir. Entonces, vamos a ver por lo menos un ejemplo hoy y después ustedes van a ver más en... en el taller y en los prácticos. Y vamos a proponernos hacer un multiplexor de comunicación. Este problema entra en la...

Digamos, en el paradigma clásico de los problemas de productor-consumidor.

## 01:10:41 – 01:15:44

Los problemas de productor-consumidor. ¿Ustedes ya lo estudiaron eso? El paradigma productor-consumidor. Ese paradigma es así. En un sistema yo puedo tener... En un sistema donde yo tenga... un productor que produce cosas. Supóngase que producimos, no sé, galletitas. Entonces, fabrico galletitas y después tengo uno o más consumidores de galletitas. El sistema puede estar en distintas condiciones.

Una puede ser que, digamos, esté en sincronía, que es todas las galletas que se producen se consumen y entonces salen de la fábrica y los consumidores la agarran y se la van comiendo. Mientras la tasa de consumo sea igual o superior a la tasa de producción, el sistema no tiene problemas. Porque a lo sumo la gente se queda con hambre, con ansias de comer más galletitas, pero yo produzco y se comen todas. Pero cuando la tasa de consumo es inferior a la tasa de producción, aparece un problema. ¿Cuál?

Tengo un excedente de galletitas. Si esa diferencia de tasa de consumo respecto a la tasa de producción fuera permanente, no hay solución. Porque se me acumularían y reviento. O sea, reviento el universo. Es como una entropía. Pero si esa situación es por ráfagas, por ejemplo, Supónganse que vienen hordas de comensales, arrasan las heridas y desaparecen y después vuelven al rato. Puede suceder que en el macro tiempo la condición de que la tasa de consumo sea igual o superior a la tasa de producción se cumple y por lo tanto el sistema es viable, pero en el micro tiempo no se cumple.

Y la tasa de consumo es menor que la tasa de producción. Este problema, cuando ocurre por ráfagas, sí es resoluble. Lo puedo resolver. ¿Cómo? ¿Cómo se resuelve eso? En el mundo de las cajetitas. Sí, tengo una góndola de galletitas en la carpeta del compañero. En definitiva, una góndola de galletitas, ¿qué es? ¿Una forma de hacer qué con las galletitas? Almacenarlas. O sea, tengo un almacén.

Si yo cuento con un almacén, logro resolver la diferencia de flujos que tengo en cada instante particular del tiempo. Y mientras se cumpla que en el macro tiempo la relación de consumo versus de producción... es viable, entonces con un almacenamiento intermedio, un almacenamiento entre la producción y el consumo, logro resolver esas diferencias puntuales o en ciertos momentos del tiempo. En el mundo del software ocurre algo parecido. Si yo hago llegar mucha información a un sistema, que en este caso va a ser un multiplexor de comunicaciones que vamos a imaginar tiene dos canales el canal 1 y el canal 2 que son fuentes de información le entran mensajes supongamos de caracteres y quiero pasarlo por un único canal Si la tasa de arriba en el macro-tiempo combinada de estos dos canales

## 01:15:46 – 01:20:46

es menor o igual que la tasa de salida de este canal común, está todo bien. Si pasa que esa relación se cumple en el macro-tiempo, pero en cierto instante del tiempo la tasa de arribo de caracteres es mayor que la tasa posible de salida de caracteres, estamos en el problema de las galletitas. Y aquí se resuelve también haciendo almacenamiento. ¿Dónde? Almacenamiento acá adentro. ¿Y dónde se almacena? ¿Cuál es, ustedes piensen, sería el lugar apropiado para almacenar? En la memoria. ¿Y qué estructura...?

que supongo que sí ya conocen las estructuras estas, ¿qué estructura les parece más apropiada para almacenar algo en forma transitoria? No. No. ¿Eh? ¿Arraíz? Sí, un array. Sí, efectivamente. Pero un tipo especial de array. ¿Qué? una raíz circular o una cola circular.

¿Ustedes no vieron las colas circulares? Esto lo que hace es implementar un buffer. Buffer significa en inglés amortiguador. porque es algo que amortigua la ráfaga de llegada para que pueda salir a la cadencia que admite la salida. Y la forma más habitual de implementar un buffer es una cola circular, que básicamente hace una política FIFO. O sea, lo primero que llegó fue lo primero que va a salir a medida que pueda salir. Entonces, nosotros vamos a considerar, vamos a construir, mediante una CPU dedicada, vamos a construir un multiplexor con capacidad de buffer.

O sea, que sea capaz de... manejar esa diferencia en las tasas instantáneas de flujo de información que vienen por los canales de comunicación de entrada y que no pueden ser, digamos, desviados al canal común de salida. Entonces, algunos datos para ver cómo vamos a implementarlos, más detalles de implementación. Vamos a suponer que todo lo que arriba son caracteres ASCII de 7 bits y los vamos a sacar los que vengan del canal 1 igual y los que vengan del canal 2 con el bit más significativo en 1.

O sea, aprovechando que el ASCII es 7 bits, para identificar cuál carácter corresponde al canal 2, debe aprender el octavo bit, el bit más significativo. Después vamos a considerar que el controlador, digamos, tengo dos controladores. para cada canal de entrada de forma independiente y un controlador para el canal de salida el canal 1 es accesible tiene un registro estado 1 y tiene un registro datos 1 estas son las direcciones o sea en la dirección estado 1 está el registro de estado del controlador que en su bit 4 indica si ese controlador tiene un byte recibido, tiene un carácter recibido.

## 01:20:48 – 01:25:48

Y ese carácter, en caso que esté, se puede leer en el registro cuya dirección es datos 1. Estos dos registros son bytes, son de 8 bits. Son entrada-salida, por supuesto, y son de 8 bits. El 2, lo mismo. Tengo estado 2 y datos 2. También tienen el bit 4. Y finalmente tengo... estado C y datos C y aquí el bit 6 de estado C me indica si está en 1 quiere decir que Él terminó de transmitir lo último que haya sido escrito en el registro datos C y está disponible para recibir un nuevo byte, un nuevo carácter a ser transmitido en el registro datos C.

Eso está indicado en el bit 6 de ese registro. Ok. Tengo una CPU dedicada. Tengo esos tres controladores de entrada y salida. de comunicación de serie. Los de canal 1 y canal 2 son solamente de entrada, con lo cual solamente tiene un registro de datos de entrada, que solamente puedo leerlo. El registro de estado me indica en un bit, en el bit 4 en ese caso, si hay un carácter recibido. Y tengo un controlador de comunicaciones de salida que Tiene también un registro de escritura para escribir el carácter que quiero mandar y tiene un registro de estado que en su bit 6 me indica si está libre, digamos, el controlador para poder mandar un nuevo carácter.

¿Ok? Los controladores de entrada, canal 1 y canal 2, interrumpen e invocan a la rutina int canal in. La interrupción es detectada por nivel, con lo cual no tengo problemas con el algoritmo de... digamos de detección. O sea, las dos interrumpen la misma línea, pero lo hacen por nivel. La detección es por nivel. Mientras que el de salida interrumpe e invoca la rutina int canal C.

Si esto lo fuéramos a compilar en Assemble de 8086, deberíamos agregar a la información cuál es el ID de las interrupciones para poder completar el vector de interrupciones e instalar las interrupciones. Como nosotros vamos a hacer en alto nivel nada más, no me preocupa por ahora cuáles son las los identificadores de interrupción que suministran los controladores al ASA del PENDI. Bueno, creo que más o menos con esto tomamos nota. Esto lo borro así tengo más espacio, más pizarrones para usar. Bueno. Bien.

Esta es la letra del problema. Estamos en Sí. Es la rutina de introducción que se invoca cuando el controlador de salida, que está asociado al canal C, termina de, o está libre para transmitir un carácter. Bien. Bien. Sean por un momento entonces E. Pedro Rodríguez, llegó él y el examen, llegó él y le dieron esta letra de problema en el examen. ¿Qué hacen?

¿Por dónde arrancamos? ¿Por la puerta de salida? ¿Por la puerta de salida? Bien, hoy cuando les comenté las estrategias de programación,

## 01:25:52 – 01:30:42

hice hincapié fuertemente en donde se sienten cómodos cada uno de ustedes. O sea, como dije, hay gente que se siente más cómoda pensando las cosas de forma lineal o secuencial y otros en forma paralela o de eventos. También hay otro elemento que puede incidir en la elección de estrategia que es, hay algunos problemas que son más, como se dice, cantados para ser de una forma que de otra. Porque, por ejemplo, hay problemas donde uno como que ve la lógica en las interrupciones, como que queda muy claro, lo que hacer en materia de introducciones y cuando uno lo pasa al programa principal termina, digamos, oscureciendo la lógica. Termina haciendo como una programación un poco menos elegante, por decirlo así.

Bueno, este es uno de los casos donde es muy tentador adoptar uno de los criterios. ¿Cuál les parece que puede ser ese criterio? o estrategia de programación de los que vimos. Capaz que un paso anterior. Conceptualmente, ¿qué tenemos que hacer para resolver el problema? Bueno, está bien, sí, o las rutinas en general, ¿no? Pero antes vamos a programar conceptualmente. ¿Qué es lo que tiene que hacer el sistema este que me pidieron programar? Exacto. Tiene que implementar, como dice el compañero, bueno, el compañero dice, leer lo que viene por los canales unidos en un buffer y después sacarlo de ahí para después.

Tiene que implementar el paradigma productor-consumidor. Tengo que hacer un productor... que lea la entrada, o sea que cada vez que recibe caracteres de entrada los vaya poniendo en el almacén y tengo que pensar construir un consumidor que vaya tomando mientras haya el almacén, lo vaya tomando y lo saque por el canal común. El único detalle es que cuando yo guardo el almacén tengo que marcar distinto los caracteres que vinieron del canal 2 respecto al canal 1. Pero tengo que almacenarlos en el orden además en que llegaron para que salgan todos parejitos después. Pero conceptualmente tengo que hacer eso. Tengo que hacer un subsistema productor y un subsistema consumidor vinculados por un buffer.

Y bueno, entonces ¿Dónde está la tentación? Que esos dos subsistemas parecen ser claramente lógicas separadas o bastante desacopladas, aunque tienen vinculación. ¿Y están asociados a qué? Al evento. O sea, están asociados a las interrupciones. El productor está asociado a la interrupción de entrada. El consumidor está asociado a la interrupción de salida. Entonces, este problema tiene como características que llaman a programarlo con la lógica en las rutinas de interrupción.

O sea, que el problema principal solamente inicialice y no haga más nada. Y bueno, pensemos de esa manera. Vamos a ver entonces cómo serían las rutina que ya me olvidé cómo la llamé, pero empecemos a escribir la rutina. ¿Se había llamado int? Canal int. Perfecto. ¿Qué recibe como argumento esta rutina?

## 01:30:56 – 01:35:56

¿Qué? Los canales, dice el compañero. ¿Los canales están todos de acuerdo? ¿Están todos de acuerdo? Los canales. ¿Sí? ¿Cerramos los canales? No. ¿Número de canal? No. ¿Las entradas y salidas? No.

¿El char? Menos. Las rutinas de introducción nunca reciben un parámetro porque no son invocadas por nadie. Las invoca el hardware. El hardware no pasa parámetros. Entonces ustedes nunca van a recibir un parámetro en una rutina de introducción. Bien, entonces. ¿Qué va a suceder en la rutina in canal in? La canal de entrada. O sea, acá voy a llegar cuando arrive un byte, un carácter, ya sea por el canal 1 o por el canal 2.

¿Qué es lo primero que tengo que hacer en esta rutina? ¿Se acuerdan que cuando yo tenía que identificar, cuando no tenía identificación por hardware, tenía que identificar por software. Y lo primero que tengo que hacer es identificar quién es el que está interrumpiendo. Entonces, ¿cómo averiguo cuál es el que está interrumpiendo? Mirando. ¿Qué miro? Tengo que mirar todos. Hasta que encuentre uno.

Exacto. Bien. ¿Cómo hago eso? ¿Cómo miro eso? Me fijo en el bit 4 del registro de estado. Y entonces lo que hago es... ¿Cómo hago para fijarme en el bit 4? Una máscara. Muy bien. ¿Con qué? El bit 4 siempre se cuenta el 0 es el menos significativo. Nosotros históricamente tomamos eso que es el estándar actual en informática que es el bit 0 es el menos significativo.

Decime en hexa porque me complica el binario. 1, 0. Bien, ¿cómo puedo hacer la pregunta esta? Vamos a hacerla explícita. Voy a preguntar si ese bit está en 1. Voy a hacerlo explícitamente. ¿Qué tengo que poner ahí? 0x10. Error habitual. Para preguntar por 1. Error habitual. Hago esto, igual, igual, 1.

No funciona. Bien. Entonces, si ocurre que in estado and 0x10 es igual a 0x10, ¿qué sucede? Es el que está interrumpiendo. ¿Ok? Perfecto. Entonces, ¿qué tengo que hacer ahora? ¿O qué tendría que hacer? Porque en realidad después voy a tener que hacer algo antes de eso. ¿Qué tendría que hacer ahora? En el DEN, ¿no?

O sea, estoy en una situación en la cual efectivamente esto se cumple. ¿Qué tengo que hacer a continuación? Bien. Agregar a la cola circular, que funciona como buffer, tengo que agregar el carácter que llegó por el canal 1. ¿Dónde obtengo el carácter que llegó por el canal 1?

## 01:35:58 – 01:41:00

¿Cómo hago para obtenerlo? En datos 1. Hago in datos 1 y tengo el carácter. Bien. Tengo que entonces obtener el carácter que está en el registro de datos 1 y tengo que guardarlo en la cola circular. Pero antes, ¿qué tengo que hacer? Antes de hacer eso. No. Bueno, a ver. Estoy en alto nivel, con lo cual quiere decir que eso se va del contexto, solamente lo hago...

en bajo nivel. Cuando yo pongo el C, por lo menos los compiladores C que admiten manejar interrupciones, cuando yo digo, voy interrupt, ya sabe que el compilador te agrega todo el código para salvar el contexto. Tengo que hacer algo antes. Perdón. Eso. La compañía dice, fijarme si la cola está llena. Porque, a ver, nadie me ha afirmado que yo diseñé esto a prueba de balas. Con lo cual, podría darse el caso que por más buffer que ponga, en un cierto momento del tiempo, la cantidad de caracteres que arribaron superaron la capacidad del buffer.

Y en ese caso, yo podría haber tomado otra estrategia. Decir, no me importa que pase por arriba. Pero... no es la más adecuada. Normalmente se tiende a descartar lo último que llegó y no algo que ya había llegado y le pasamos por arriba con lo nuevo. No queda muy elegante. Entonces vamos a tener que fijarnos si la cola está llena. Entonces, primero vamos a suponer que tenemos... definido el buffer.

Vamos a definir con cierto largo y vamos a definir dos punteros pCarga IP descarga. Y aquí, bueno, vamos a tomar algún criterio para definir cuándo la cola está llena y cuándo está vacía, que son las dos situaciones que se va a dar. Entonces. Vamos a definir que la cola está llena si al descargar, digamos, me encimo a la descarga.

O sea, si ya di una vuelta completa, en definitiva, en el vaso particular. Entonces, lo que tengo que comparar es si... voy a tener que dejar un lugar libre siempre para permitir la comparación, que sea si yo al incrementar el punteo de carga para apuntar al siguiente lugar a cargar estoy encima del punteo de descarga ahí estaría empezando a pisar y entonces voy a entender que la cola está llena ¿cuándo? no cuando el P carga sea igual al P descarga sino cuando el P carga más 1 quede igual y eso en sentido circular porque hay que implementar los bordes también entonces la pregunta que voy a hacer básicamente es P carga más 1 módulo largola es distinto de P descarga.

## 01:41:00 – 01:46:01

Voy a ver. Ah, no. Acá sí es preciso. Entonces, sí. El futuro incremento que todavía no hice, sí. Sí. Exacto. O sea, no voy a usar pCarga. O sea, el lugar que está el pCarga no lo voy a cargar. Dejo un lugar libre. Porque yo voy a cuidar de que esta condición... A ver, hay distintas formas de hacer esto.

O pones una variable externa adicional que te lleve el control de eso. O dejas un lugar libre. No hay muchas soluciones posibles para indicar que está lleno. Exacto. Entonces, esto lo que hace es decir, bueno, OK, si lo que yo voy a hacer luego de cargar termino pisando, a lo que todavía no se descargó, no lo puedo hacer. Me tengo que dar el molde y tengo que descartar. Pero entonces, si es distinto, puedo hacer la carga, con lo cual lo que hago es buffer de pCarga es igual a in de datos1.

Y ahora sí hago p carga igual p carga más 1 módulo lar cola. Bueno, con esto ya revisé el 1 y en caso que no haya problema, si haya lugar en el buffer, pongo en el buffer el dato que leí de la entrada. Bien, acá podría ser un if de NELS o podría ser directamente otro if. En realidad la estrategia es la misma.

Ya que estamos, revisamos los dos. Capaz que interrumpió los dos al mismo tiempo, o sea que hago lo mismo para el 2. In estado 2 and 0x10 igual 0x10 y de vuelta if pCarga Más 1. Módulo lar cola. Distinto de p descarga.

Lo que hago es buffer igualito de p carga. Igual in de datos 2. Pero aquí tengo un detalle, ¿no? Acá tengo que hacer otra cosita. ¿Qué dijimos que tenía que suceder con los datos de canal 2? ¿Cómo tenían que salir luego por el canal común? Tengo que prenderle el bit más significativo. Como dijo el compañero, efectivamente, necesitamos diferenciar en el canal común, los caracteres que son del canal 2, prendiendo el bit más significativo.

¿Y eso cómo lo hago? Lo hago con un OR con... No me va a complicar ese binario. 1, 0, ¿no? 8. Es un OR... Con 0x80. Luego hago lo mismo. Pcarga. Igual pcarga.

## 01:46:03 – 01:50:49

Más 1. Módulo. Lar. Y acá. Terminé. Y en principio. Acá terminé la rutina. En realidad a esto le falta alguna cosita, ¿no? No terminamos. Pero por ahora viene así. Después nos vamos a dar cuenta que nos falta algo.

Así que haremos alguna llamada con asterisco y escribimos más código. Pero por ahora vayamos a escribir la otra rutina, la rutina consumidora. Esto es la rutina productora. Falta ahora la rutina consumidora. La artícula consumidora es. Voy. No escriba nada. Interrupt. Int. Canal. C. Bien. Aquí, en realidad, no sería necesario leer el registro de estado para saber que hay un pedido de interrupción.

¿Por qué? Porque en principio es el único controlador que está en esa línea, con lo cual si hay un pedido de interrupción no puede ser otro que ese. Sin embargo, algo que no explicitamos al momento de introducir el problema es... ¿Cómo hacíamos o cómo hacía este controlador para darse por satisfecho, para darse por atendido? Porque se acuerdan que yo necesito hacer algo siempre sobre el controlador de entrada y salida para que baje el pedido de interrupción. Si no, voy a volver a entrar. En caso de pedido por nivel, vuelvo a entrar, vuelvo a entrar, vuelvo a entrar. Podría ser...

escribir en el registro de datos de salida un nuevo byte. Podría ser. Normalmente, para los casos de controladores en la salida de comunicaciones en salida, eso no es así, porque no necesariamente yo tengo algo para transmitir nuevo. Con lo cual, lo más típico es que esto se resuelva leyendo el registro de estado. Simplemente el hecho de leer el registro de estado, por más que ni siquiera me importe el valor del bit, alcanzaría. Entonces vamos a hacerlo. Simplemente para Simplemente para dar por cumplido la tensión.

Esto es para indicar controlado de tendida. Bien. Bien. ¿Y después qué tengo que hacer? Tengo que tomar un body buffer y mandarlo para afuera. Entonces, lo que tengo que hacer es un out a datos C. de buffer de pdescarga.

Y tengo que actualizar pdescarga.

## 01:51:08 – 01:56:07

¿Prom? Bien, correcto. Acá estoy asumiendo que hay en el buffer. Pero en realidad es una hipótesis que debería verificar. Porque nadie me asegura que después del último byte que transmití recién, todavía queden cosas en el buffer. Con lo cual deberíamos verificar. ¿Y esto hacerlo solamente en qué caso? ¿Cuál es la condición de que hay algo en el buffer? La condición es que P carga y P descarga sean distintos. No importa, digamos, en qué sentido, porque sean distintos. Si P carga es distinto de P descarga, efectivamente hago esto que está acá.

¿Tengo que hacer algo más? En principio, no. lo que nos falta por ahora sería escribir el main que el main lo que hace es instalar interrupciones lo que hace es hacer pCarga igual cero pDescarga Igual cero. Enable. No se olviden que tienen que hacer enable porque si no habilitas interrupciones esto no anda. Y luego. O sea, el problema principal, lo único que hace es inicializar las variables, que son en este caso pCarga y pDescarga.

Ahí puse como comentario instalar las interrupciones, porque eso, si lo voy a hacer en el lenguaje ensamblador, es escribir en el vector, pero acá no lo hacemos. De hecho, dependiendo del compilador C y demás, en el ambiente que estén trabajando, hay funciones para instalar las interrupciones, pero nosotros simplemente dejamos como comentario. Habilitamos las interrupciones porque eso es muy importante, porque si no habilitamos esto no anda, no anda directamente. Después nos quedamos en loop infinito porque la lógica está en las rutinas de interrupción. Como dijimos, esto se... Sí, digamos, era muy apropiado pensarlo en términos de rutina de interrupción y así lo hicimos.

Bien. ¿Esto está bien? ¿Funciona? ¿Entregan y se van para sus casas? ¿Tranquilos? ¿Se puede ver que Rodríguez entregó esto así como está y se va para su casa, feliz de la vida? Sí. Sí. Bueno, podría suceder, pero en este caso, como no hicimos ningún enable, no están permitidas. O sea, la respuesta es no.

No puede una interrupción interrumpir a la otra porque no está habilitada. Sí. Sí. Aquí podríamos haber dicho, o sea, el contador puede haber sido de que se dé por satisfecho en el in del estado o eventualmente en el in de los datos. Pero eso está bien. Repito la pregunta. C.P.U. Rodríguez entrega esto y se va para la casa, destapa una cerveza y llama a Memoria Fernández para celebrar que le fue bárbaro en el examen de arquitectura. Sí.

Sí.

## 01:56:17 – 02:01:18

No, no se modifica ese bit. Ese lo modifica el hardware. Ese bit es un reflejo de la señal de hardware que está pidiendo la interrupción. Y cuando vos haces algún tipo de acción, por ejemplo, leer el registro de estado o leer el registro de datos... El controlador dice, ah, me atendieron. Entonces, baja esa señal y, por consiguiente, baja ese bit. Ese bit, en general, salvo algún controlador medio rebelde, en general, lo maneja el hardware. Vos solamente lo leés para saber si hay un pedido de interrupción. Bueno.

¿De esta forma sabés así? Si ustedes fueran amigos de CPU Rodríguez, le dirían, tranquilo, que salvaste bien. ¿Le dirían eso a CPU? Si le dijera eso, serían malos amigos. Porque esto no anda ni para atrás. ¿Por qué no anda? Y esto es lo difícil de este tipo de cosas. Parece que hicimos todo bien. Interrumpe un control de entrada, me fijo cuál es, guardo en la cola, si hay lugar, no sé qué, interrumpe la salida, si hay algo en la cola, lo saco de la salida, lo mando.

¿Qué puede fallar? No, a ver. ¿Vos decís de que esta interrupción esté saturando? Potencialmente podría ser un problema. Pero ese no es el problema de este código. O sea, lo que vos decís de que esta interrupción saturara o aquella saturara y entonces ahí se va a ir un lío. Bueno, aquella no puede nunca saturar. La que puede saturar es esta porque es externa. Está bien, puede suceder, pero no es el problema de este código. Este código se tranca solito. No precisa nadie de afuera para trancarse.

Les quedan 20 minutos para encontrar el problema y salvar a Sergio Rodríguez. A ver, unas preguntas orientadoras. ¿Cuándo se ejecuta este código? Ese código se ejecuta cuando interrumpe uno o dos canales y cuando interrumpe uno o dos canales. Sí, pero cuando ocurre qué cosa, ¿qué es lo que dispara que ocurra la interrupción in canal in? A nivel conceptual, ¿no? No está bien, se prende el bit, no sé qué, ¿por qué se prende el bit? Porque llegaron datos, ¿no? Llega un dato, ya sea por el canal 1, por el canal 2 o por los dos canales, se genera esa interrupción y se ejecuta ese código.

Bien. ¿Cuándo se ejecuta este código? Cuando está libre. Cuando alguien envía un dato. ¿Quién es ese alguien? Alguien envía un dato. Ahí ya entramos en un terreno... Hay una entidad allá que envía datos. No. El que envía datos es el programa. No hay ninguna entidad divina, mágica, que va a resolverte el problema.

## 02:01:18 – 02:06:30

Tenés que resolverlo vos. Sí. Sí. Sí. Sí. A ver, para ir definiendo, el segundo código se ejecuta luego de haber transmitido un byte. Y solamente luego de haber transmitido un byte. ¿No? Lo que dijimos. El controlador de salida interrumpe cuando terminó de transmitir lo que tenía para transmitir y está libre para una nueva transmisión.

O si quieren, cuando está libre, entonces arranco, prendo la máquina, el controlador está libre, interrumpe, se ejecuta el código. No hay nada en la cola, no hay nada en la cola, sigo largo, terminé. ¿Cuándo interrumpe la próxima vez? No. ¿Ya leíste el estado? ¿Diste por satisfecho de que está libre? Ah. So sorry. ¿Qué peticiones?

Pero si vos mandas peticiones. El compañero de acá dice que hay que mandar peticiones. Una cartita, le mandamos controlador, despertate, interrumpí. ¿Qué hacemos? ¿A qué problema estamos enfrentando? Estamos enfrentando a que este código responde a un evento. Y ese evento no necesariamente ocurre. Aquel Este también responde a un evento. Pero si el evento que produce esto no ocurre, a mí no me preocupa. ¿Por qué? Porque quiere decir que no están llegando caracteres.

Y por lo tanto yo no tengo que hacer nada. Si yo soy un multiplexor. Si no llega nada, no tengo que mandar nada. Y cuando llegue algo, estoy seguro que este código ejecuta. Entonces no me hago drama. Pero acá tengo un problema. Porque el evento que hace ejecutar eso, lo genero yo. Habiendo escrito antes un byte para transmitir. Y si en algún momento no tengo nada para transmitir, no se va a generar el evento. Y si me siguen llegando cosas, las voy a seguir guardando en el buffer y no voy a poder mandarlas para afuera porque esto no se va a ejecutar.

Porque el evento que dispara esa rutina no está ocurriendo. Esto es lo complejo que tiene este problema. El código ejecuta por eventos. Hay eventos que hacen ejecutar el código y yo tengo que siempre pensar si esos eventos van a ocurrir. Porque si no, me puedo quedar trancado. Esto es una condición de llamada de deadlock. Me tranqué y no hago más nada. Esta máquina así programada no dura ni 300 milisegundos, creo. Lo que hice es ejecutar eso y se terminó. Ya está.

Bien. ¿Cómo arreglamos esto? Ya tenemos el diagnóstico del problema. ¿Cómo lo arreglamos? No, yo no puedo manejar el orden de eventos. ¿Qué? No, funcionar no, porque las situaciones son separadas. No puedo funcionar. Cuando se llene el buffer, llamar al otro evento. ¿Qué dijimos de invocar a interrupciones hace un rato? Las interrupciones no se invocan desde el software, las invoca el hardware.

## 02:06:30 – 02:11:30

Ah, a mí me encanta programar la lógica en las rutinas. A ver, ¿por qué siempre piensan soluciones extrañas y rebuscadas? Cuando lo sencillo es, ok, lo que yo tengo que hacer es detectar que la situación que me genera el problema ocurrió y luego salir de esa condición. O sea, lo primero que tengo que hacer es marcar que no había nada para transmitir. Y como no había nada para transmitir, pues todavía hay un problema. Porque la introducción de salida no se va a ejecutar sola. Alguien va a tener que transmitir y no va a ser la rutina de salida. Entonces esto se resuelve bastante sencillo. Pongamos por acá una bandera, una flag de bandera.

Y hacemos así. Vamos a toquetear un poco el código. Esto no termina acá, como habíamos dicho. Le vamos a hacer un else a esto. Y en el else... ponemos bandera igual true. ¿Qué quiere decir bandera igual true? Quiere decir que yo, la última vez que ejecuté la rutina de interrupción in canal C, no transmití. Y por tanto, no se va a invocar sola de nuevo. ¿Para qué me sirve esa bandera que marqué ahí? Que para ser consistente, acá tengo que poner un false, ¿no?

Para no hacerme averiguo. ¿Para qué me va a servir? Para, en el único lugar que estoy seguro que se ejecuta siempre que haya datos de entrada, tenerla en cuenta y forzar la transmisión si es que no hubo una transmisión, si es que no hay una transmisión en curso que va a asegurar que se invoque. ¿Cuál es esa rutina? La rutina es esta. Entonces, en realidad, lo que tengo que hacer no es lo más prolijo de todo, pero voy a hacer una llamada acá. Y la vamos a escribir por acá.

Podría hacerlo de forma más eficiente fijándome antes y demás. Lo voy a hacer de una manera no demasiado elegante. Pero una vez que guardé la cola. Me fijo. Y bandera. y en ese caso lo que hago es básicamente hago esta parte fíjense que en este caso No tengo que preguntar si la cola tiene algo porque acabo de colocar algo en la cola. Esa pregunta no tiene sentido. Actualizo pDescarga. Y pongo la bandera en false.

Y acá me faltó poner

## 02:11:32 – 02:16:33

bandera en true. La bandera la inicializa en true para forzar que el primer carácter que llegue sea transmitido por la rutina de entrada y no por la de salida porque la de salida no va a interrumpir. ¿Se entendió? Sí. ¿Por qué tenemos que hacer eso? Bien, perfecto. Tratemos de buscar la vuelta de explicar por qué tenemos que hacer esto. Bien. ¿Estás de acuerdo que cuando esto se ejecuta, Y la condición P carga distinto de P descarga no es cierta porque la cola está vacía.

Si no está esto, vos salís de la rutina de interrupción. Habiendo leído el registro de estado, por lo tanto, le dijiste al controlador, estás atendido. Y el controlador bajó el pedido de interrupción. Y no escribiste nada en su registro de datos. Hasta ahí estamos de acuerdo. Como ya viste por satisfecha la interrupción que provocó la ejecución de ese código. Ya está. Y no escribiste nada. ¿Cuándo va a interrumpir de nuevo el control de salida?

A ver, la semántica era, el controlador de salida interrumpe cuando termina de transmitir el byte que le escribas. Si vos no le escribiste ningún byte, no va a terminar nunca de transmitir algo que no escribiste. Con lo cual, no interrumpe nunca. ¿Por qué? Porque lo que dispara la interrupción es el evento, terminé de transmitir lo que me diste para transmitir. Si no me das nada para transmitir, yo no interrumpo. Si no tengo nada. Ya lo que había hecho, ya lo hice, te avisé, te dije, ok, terminé. ¿Algo más?

Me dijiste que no, me voy a dormir tranquilo y listo. Llámame cuando tengas algo. Pero yo no interrumpo más. Ya cumplió con su semántica, con lo que tenía que hacer. Entonces, si yo no agregaba este mecanismo de la bandera, esto no ejecuta nunca más y con lo cual no saco nunca más de la cola por más que se empiece a llenar de vuelta. Y esta condición que me llevó a no escribir nada se revierta porque esta empezó a ejecutarse de vuelta y tengo amontonado en la cola. Nadie va a sacar de la cola. El único código que sacaba de la cola antes de que agregamos es este.

Y este no va a escuchar más. Con lo cual, en un rato la cola se llena, el sistema se detuvo, no hacemos nada. Y la forma de zafar es dejar marcado que esa situación pasó, no transmití nada, porque no había nada para transmitir. Y Verificar esa situación cuando me llega un carácter y estoy seguro que tengo algo para transmitir, verifico si estoy en esa situación y es esta rutina la que transmite, no aquella. Es esta la que manda el out a Tato C. Y ahí disparo de vuelta el mecanismo. Porque ahora va a interrumpir de vuelta y si puse mucha cosa en la cola, este va a sacar la cola y va a seguir funcionando hasta que se va de vuelta a encontrar la cola vacía.

Va a dejar marcada la bandera. Cuando llegue de vuelta algo, se va a realizar la escritura en datos de salida acá. Y entonces el mecanismo nunca se tranca. ¿Quedó más claro ahora? Mazo. No es sencillo. No es sencillo por esto. Porque uno está muy acostumbrado a que las rutinas invocan.

## 02:16:33 – 02:17:29

¿No? Y esto no. Esta rutina se invoca si hay un evento que la invoque. Y si ese evento no se produce más, no se invoca. Y si no se invoca, ¿quién transmite? Nadie. Entonces tengo que hacer que otro transmita. ¿Y dónde lo pongo? Bueno, esta rutina siempre se invoca siempre que haya algo. OK. Candidata a arreglarme el problema.

Cuando detecto que hay algo, me fijo si estoy en la condición, digamos, de trancazo y lo destrabo. OK. ¿Más preguntas? ¿No hay preguntas? ¿No? ¿Ni siquiera cómo le fue a Cepedro Rodríguez? Salvo. Nos vemos el lunes.
