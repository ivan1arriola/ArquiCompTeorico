---
id: "T08_2014_clase_18_interrupciones_2"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T08"
tema: "Entrada/salida, interrupciones y DMA"
tipo: "teorico_2014"
anio: 2014
numero: 18
titulo: "Clase 2014 #18: Interrupciones II"
duracion: "02:12:41"
fragmentos: 22
subtitulos: 1425
palabras: 10268
fuente_vtt: "OpenFING/Teorico_2014/vtt_originales/2014_clase_18_interrupciones_2.vtt"
archivo_jsonl: "OpenFING/Teorico_2014/2014_clase_18_interrupciones_2_fragmentos.jsonl"
---

# Clase 2014 #18: Interrupciones II (2014)

- **Tema:** T08 — Entrada/salida, interrupciones y DMA
- **Tipo:** Clase teórica (2014) | **Año:** 2014 | **Duración:** `02:12:41` | **Fragmentos:** 22 | **Palabras:** 10268
- **VTT original:** `OpenFING/Teorico_2014/vtt_originales/2014_clase_18_interrupciones_2.vtt` | **JSONL RAG:** `OpenFING/Teorico_2014/2014_clase_18_interrupciones_2_fragmentos.jsonl`

> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:01 – 00:05:06` | 488 | Buenas tardes. Antes de empezar unas informaciones administrativas. La sema... |
| `p002` | `00:05:07 – 00:10:10` | 501 | tiene que ver con la notoria diferencia de velocidad que tiene un sistema e... |
| `p003` | `00:10:10 – 00:15:10` | 524 | Int timer o lo que te guste. Entonces, como esa interrupción ocurre siempre... |
| `p004` | `00:15:11 – 00:20:16` | 555 | Bien. Después dijimos, ¿qué es lo que hace una CPU para atender un pedido d... |
| `p005` | `00:20:16 – 00:25:19` | 494 | El mecanismo que vimos, bueno, ahí vimos dos. ¿Cuáles fueron? Exacto. ¿Ese ... |
| `p006` | `00:25:19 – 00:30:20` | 562 | tenían mecanismo de INT-INTA. ¿Cómo hizo Intel eso? ¿Qué diseñó? Adaptador.... |
| `p007` | `00:30:24 – 00:35:26` | 489 | tenga... en este caso 8, pero tenga múltiples pedidos de entradas independi... |
| `p008` | `00:35:27 – 00:40:27` | 447 | Una, si tiene más de un pedido simultáneo aquí, tiene que elegir cuál. Y se... |
| `p009` | `00:40:28 – 00:45:32` | 461 | o sea, identificar al individuo, sino que además los tratamientos desde el ... |
| `p010` | `00:45:34 – 00:50:34` | 396 | rutina de interrupción. La rutina de atención, la ISR, ¿qué haría? Leo, así... |
| `p011` | `00:50:36 – 00:55:32` | 551 | el 1 y el 2 interrumpieron durante la ejecución de la misma instrucción. Qu... |
| `p012` | `00:55:38 – 01:00:37` | 438 | Ahora, si es por flanco. Vamos a ver un gráfico para entender bien qué es l... |
| `p013` | `01:00:39 – 01:05:41` | 566 | Por lo tanto, como 1 OR cualquier cosa da 1, no hay forma de detectar un nu... |
| `p014` | `01:05:41 – 01:10:32` | 497 | Y es muy importante la letra del problema. Sí, decime. No. No. No es recurs... |
| `p015` | `01:10:55 – 01:15:55` | 465 | ¿Se acuerdan que dijimos, cuando vimos nuestro ejemplo de la vida cotidiana... |
| `p016` | `01:15:56 – 01:20:57` | 475 | ¿Cuál es la razón de fondo? Hay una razón muy importante. Vos, estás hablan... |
| `p017` | `01:20:59 – 01:26:02` | 472 | Porque un control de entrada y salida puede ser que tenga varias situacione... |
| `p018` | `01:26:02 – 01:31:03` | 496 | Por ejemplo, en los PCs no se implementa NMI. No se usa. Pero cuando se usa... |
| `p019` | `01:31:03 – 01:32:37` | 182 | En definitiva, va a determinar cuál identificador le va a entregar la CPU c... |
| `p020` | `02:02:18 – 02:07:18` | 554 | Este es de los modelos viejos. Entonces, ese sistema que yo voy a construir... |
| `p021` | `02:07:20 – 02:12:24` | 638 | tiene que ir en las rutinas de interrupción. ¿Por qué? Porque las rutinas d... |
| `p022` | `02:12:24 – 02:12:41` | 17 | tiene problemas de lógica. ¿Ok? El lunes vamos a ver algunos ejemplos para ... |

---
## 00:00:01 – 00:05:06

Buenas tardes. Antes de empezar unas informaciones administrativas. La semana que viene, el lunes tenemos teórico, pero el viernes no hay teórico porque es la entrega del laboratorio. ¿Se acuerdan? Bien. Lo otro que va a pasar la semana que viene es, se va a hacer el taller, en los horarios normales del taller, se va a volver a trabajar sobre interrupciones en ese taller, pero no va a haber prácticos. Lo que va a haber es clase de consulta de laboratorio en los mismos horarios que fueron esta semana, es decir, fueron martes, miércoles, jueves y viernes.

Bueno, en los mismos horarios... que ya fueron utilizados esta semana para la consulta de laboratorio, se va a trabajar la semana que viene en consulta de laboratorio. No va a haber práctico, sí va a haber taller, y en este taller se va a volver a ver el tema interrupciones. Bien, recuerden el viernes es la fecha de entrega del trabajo. Recuerden una cosa importante, cuando entregan tienen que poner en forma explícita los integrantes del grupo que está entregando. ¿Se acuerdan que eso es una regla? Porque si eventualmente el grupo se formó con cuatro personas y durante el trabajo de ese grupo uno decidió que no quería continuar y eso no lo informan, Nosotros asumimos que trabajaron los cuatro.

Y por tanto, los cuatro deberían presentarse a la defensa. Y si hay un compañero que ya, digamos, abandonó, el efecto que tiene, además del abandono del compañero, es que los otros tres tienen que pasar a defender todos. Porque se asume que no concurrió uno de los integrantes del grupo. Por eso es muy importante que cuando ustedes entreguen, indiquen quiénes están entregando el trabajo. O sea, cuál es el grupo y los integrantes del grupo efectivos, los actuales, los que realmente le siguen la tarea. ¿De acuerdo? ¿Preguntas? ¿Alguna duda del tema qué es lo que pasa formalmente la semana que viene?

Bien. Bueno, la vez pasada arrancamos a ver el tema de interrupciones. Y por un lado intentamos justificar por qué Existe el mecanismo de interrupciones, o sea, de dónde surge la necesidad, de dónde surge la conveniencia. De tener un mecanismo de estas características, lo habíamos ilustrado, esa oportunidad que existía, con dos ejemplos. ¿Se acuerdan de los dos ejemplos que vimos que de alguna forma justificaban el hecho de que se hubiera diseñado un mecanismo de interrupciones? ¿Qué dos ejemplos?

digamos, realidades o situaciones, planteamos como ejemplos que desaprovechaban, entre comillas, recursos de procesamiento y que, por tanto, convenía disponer de un mecanismo flexible para poder aprovechar mejor esa capacidad. ¿Se acuerdan qué casos eran? Exacto. Vimos un ejemplo básicamente de interfaz hombre-máquina, o sea, la velocidad de interacción que tiene la máquina con un usuario tecleando. Y vimos el tema de la entrada-salida a nivel, por ejemplo, de almacenamiento, donde esa situación aprovechable en cuanto a recursos que si no se desperdiciarían,

## 00:05:07 – 00:10:10

tiene que ver con la notoria diferencia de velocidad que tiene un sistema electrónico de un sistema electromecánico. Y eso nos llevaba a que mientras el disco cumplía la tarea de leer o escribir, o sea, un bloque de información, se podían ejecutar muchas instrucciones de máquina. Bien, después presentamos a nuestro personaje C.P. Rodríguez y sus aventuras y a continuación intentamos dar una definición o un par de definiciones en realidad de lo que es el mecanismo de interrupciones.

¿Alguien se acuerda de cómo era la primera definición? O cualquiera de ellas, no importa, una cualquiera. ¿Cómo definen ustedes una interrupción o un mecanismo de interrupciones? De a uno, de a uno que si no, no escucho bien. ¿Ya se olvidaron? ¿Ya se olvidaron? La segunda que vimos, capaz que es más fácil de acordarse, era ¿qué? ¿Qué era? ¿Qué decíamos que era una interrupción o un mecanismo de interrupción? Bien, exacto. Es una alteración del orden de ejecución, del orden lógico de ejecución del programa.

El programa que está corriendo. Perfecto. Esa es la primera parte de la definición. ¿Qué más? ¿Quién complementa lo que inició el compañero? ¿Quién provoca esa alteración de la secuencia lógica de ejecución de instrucciones? El hardware. Típicamente un control de entrada y salida. Bien. Entonces, es una alteración... de la secuencia lógica de ejecución provocada por el hardware, en particular por la entrada-salida, por un control de entrada-salida.

¿Qué más? ¿Qué otra característica tiene? Hay dos características que tiene esa alteración provocada por el hardware. Es asíncrona a la ejecución del programa, quiere decir que puede ocurrir en cualquier momento. ¿Y cuál es la otra característica? No, eso debe suceder, pero no es una característica. Está fuera del control del programa. O sea, es algo que ocurre externo al programa, lo provoca el hardware, fuera de su control en cualquier momento. Eso es básicamente un mecanismo de introducción. La otra definición tenía que ver con definirla como la ejecución de una rutina de software, un procedimiento, de alguna forma...

Ha pedido el hardware, o sea, disparado esa ejecución por el hardware de entrada a salida. Eso son los dos conceptos, las dos aproximaciones al concepto de mecanismo de introducción. Sí. Sí. Sí. No, el tema es, claro, pasa que ahí capaz que hay unos aspectos de jerga, que se llama cobrar de fondo. Lo que tenías ahí era un control de entrada y salida, que es un contador de tiempo, que generaba una introducción periódica que invocaba una rutina.

esa rutina de interrupción era la rutina a tiempo o como se llamara. Pero eso, nuevamente, era un hardware especial que no era un disco, no era un controlador de comunicaciones, era un timer. O sea, un dispositivo que lo que hace es contar segundos o contar milisegundos o nanosegundos o lo que quieras en tiempo y te genera una interrupción. Esa interrupción está de alguna forma asociada a un determinado rutina. A una rutina que se llama tiempo, se llamará lo que sea.

## 00:10:10 – 00:15:10

Int timer o lo que te guste. Entonces, como esa interrupción ocurre siempre, es como que la rutina esa ejecuta en el fondo, ¿no? Ejecuta siempre. Que es lo que también sucede en sistemas operativos, ¿no? O sea, hay un timer que provoca que haya rutinas que ejecuten siempre. ¿Más preguntas? Bueno, después dijimos, la vez pasada, una vez que hicimos esa definición, estuvimos estudiando, primero, cómo es que se generaba el pedido de interrupción por parte de los controles de entrada y salida. ¿Cómo era?

¿Cómo? ¿Nadie se acuerda de cómo un control entre salidas generaba un pedido de interrupción? Claro. Hay una señal, ¿no? Una señal eléctrica, una señal booleana, como parte del circuito, que cuando el control de introducción, el controlador de entrada-salida, detecta que está en condición de pedir una introducción, que eso dependerá de cuál es la condición, levanta uno esa señal. Y esa es la forma de generación del pedido. El pedido se genera por el controlador de entrada-salida a través de una salida, una señal de salida que tiene el control de entrada y salida, valga la redundancia, que va a anunciarle a la CPU que él está solicitando interrupción.

Es un pedido. También vimos cómo es que en principio la CPU recibe ese pedido. Lo recibe a través de una entrada. Después vamos a ver que hay otras variantes. pero en principio a través de una entrada. Y dijimos que había dos modalidades en que la CPU de alguna manera miraba, evaluaba esa entrada de pedido de interrupción. ¿Cuáles eran esas dos modalidades que dijimos existían? ¿Poleo? No, eso es otra cosa. Poleo es consultar a la entrada y salida.

Poleo es el mecanismo que no es interrupción, digamos. Es estar continuamente preguntándole al control de entrada y salida a través de su registro de estado si tiene algo, si está en una condición de ser requerida la atención de parte de la CPU. Por nivel y por flanco. Por nivel y por flanco. Perfecto. Entonces, a la entrada de pedir interrupción a la CPU, la detección... Del pedido de introducción se hace a través de dos mecanismos distintos. Uno es por nivel y otro por flanco. ¿Cuál es la diferencia? ¿En qué casos se hace por nivel?

Describamos un poco qué significa detección por nivel y qué significa detección por flanco. Bien, la idea está bastante cercana, pero hay un detalle. Cuando es por nivel, la CPU detecta que hay un pedido de interrupción mientras esté en 1 la entrada. Si la entrada está en 1, hay pedido. Listo. Mientras que por flanco, la CPU detecta que hay un pedido cuando existe una transición de 0 a 1 en la entrada. Porque eso es independiente de si se mantiene o no se mantiene. O sea, eso es un tema del control de entrada y salida. Y esto lo que importa es la detección.

La detección es como lo vea CPU. Si la CPU ve, mientras ve un 1, por nivel hay interrupción. Por flanco, no importa si está en 0 o en 1. Importa que haya existido una transición en flanco. ¿Ok? ¿Estamos de acuerdo?

## 00:15:11 – 00:20:16

Bien. Después dijimos, ¿qué es lo que hace una CPU para atender un pedido de interrupción? ¿Y qué es lo que hace? ¿Cuáles son los pasos que da la CPU para atender un pedido de interrupción de un control de entrada y salida? ¿Y qué es lo que está haciendo? La instrucción en curso. Primero, lo primero que hace la CPU es terminar de ejecutar la instrucción en curso. Perfecto. Siguiente paso.

Guarda la dirección en la que estaba. Bien. Guarda la dirección de la próxima instrucción a ejecutar según la lógica del programa. O sea, cuál hubiera sido el próximo fecha. Bien. ¿Qué más hace? Siguiente paso. Identifica al control dentro de la salida que generó el pedido de interrupción. Muy bien. Siguiente paso. No, no hay.

Falta un paso antes de eso. Exacto. A partir del identificador que obtiene del controlador que pide interrupción, obtiene la dirección donde está almacenada en la memoria la rutina de atención a ese pedido de interrupción. Bien, después, ¿qué hace? Enmascara las interrupciones en general. Enmascarar las interrupciones, ¿qué significa eso? La palabra enmascarar. Significa deshabilitarlas, en general, a nivel de la CPU. ¿Cómo hace eso?

¿Se acuerdan? No. ¿Cómo se deshabilita? ¿Cómo se enmascara? El AND interviene, pero en otra cosa. Con el bit de habilitación de interrupción. Normalmente se llama enableInterRap o trapEnable o cosas por el estilo. Es un bit con el cual se hace un AND. No sé quién lo dijo el AND por acá. Él. Se hace un AND al momento de verificar si hay un pedido de interrupción. Si ese bit está en cero, el AND siempre da cero, no hay interrupción por más que la haya.

Por más que el hardware esté pidiendo, si el AND da cero, para la CPU no hay. Perfecto. Y luego... ejecuta la primera instrucción de la rutina de introducción, de la rutina de atención a la introducción. A veces yo le llamo rutina de introducción, le llamo rutina de atención a la introducción. En inglés a veces se llama ISR, Interrupt Service Routine, o rutina de atención o de servicio a la introducción. En definitiva es el programa, o sea, la pieza de código que se ejecuta para atender el pedido de introducción.

¿Qué significa atender el pedido de introducción? Significa llevar adelante las acciones que sean requeridas para satisfacer la acción que el controlador de entrada y salida nos está requiriendo. Por ejemplo, si el pedido de introducción es porque llegó un byte a través de una línea de comunicación, la rutina de atención va a tener que leer ese byte y guardarlo en algún lado, por ejemplo. O hacer algo con él, procesarlo, no sé, hacer algo, devolverlo por otra línea, no sé, lo que sea. La rutina de atención e introducción ejecuta, valga la redundancia, una rutina que realiza acciones interactuando con el control de entrada y salida para llevar adelante la tarea que corresponda al pedido de interrupción que ocurrió.

¿Hasta ahí estamos de acuerdo? Bien, sigamos. Lo otro que vimos, y fue por allí más o menos que quedamos, fue el tema de la identificación. O sea, esa etapa que ocurre que es identificar al control de entrada y salida que interrumpió, Vimos que había distintas formas de hacerlo. Primero comenzamos el otro día viendo un mecanismo por hardware.

## 00:20:16 – 00:25:19

El mecanismo que vimos, bueno, ahí vimos dos. ¿Cuáles fueron? Exacto. ¿Ese mecanismo es diseño de quién? ¿De qué empresa? De Intel. La propuesta de Intel, original, en su familia x86, fue tener un mecanismo denominado IN-IN-A. ¿Por qué? asocia a la entrada de pedido de interrupción Int, le asocia que está en la CPU, como entrada, una salida de la CPU que es Int A, Interrupt Acknowledge, o reconocimiento de interrupción o aceptación de la interrupción.

Y entonces la idea, ¿se acuerdan cuál era? ¿Qué hacíamos con esa salida Int A? ¿A dónde la conectábamos? al control de entrada-salida y después a todos en paralelo o cómo? Qué tenía el control de entrada-salida? Tenía una entrada para recibir la INT A y qué más tenía? Una salida para conectarse a la siguiente entrada INT A del siguiente controlador y así sucesivamente. Cuál era el mecanismo que permitía a la CPU identificar qué controlador interrumpió. ¿Qué sucedía cuando la CPU aceptaba una interrupción?

Exactamente. La CPU cuando recibe un pedido de interrupción y decide procesarlo, o sea desencadena el mecanismo de atención, pone en 1, o sea activa la salida INT A. Esa salida ingresa al primer controlador de la cascada, de la cadena que se arma del encadenamiento INT A. Y el controlador propaga esa señal hacia su salida si no tiene un pedido pendiente, o sea, si él no fue el que interrumpió, el que pide interrupción, lo propaga hasta que llegamos al controlador de entrada y salida que hizo la solicitud de interrupción. En ese caso, se termina la propagación de la señal y ese controlador se espera que lo que haga es colocar en el bus de datos su identificador de 8 bits y ese identificador es leído por la CPU.

O sea, la CPU levanta el Int A e inicia un ciclo de lectura sobre el bus de datos y espera recibir el identificador. Y ya que estamos, ¿qué hace con ese identificador 8 bits? ¿Qué tiene que hacer a continuación? De acuerdo a lo que dijimos hace un rato, son las etapas de un proceso de atención de un pedido de interrupción. ¿Qué tiene que hacer a continuación? Tiene que obtener la elección de la rutina, ¿no? ¿Y cómo hace eso el mecanismo de Intel con ese identificador 8 bits? ¿Qué es lo que hay en memoria? ¿Le suena vector de interrupciones?

¿Qué es el vector de interrupciones? es un vector de 256 posiciones, dado que son 8 bits de identificador, donde en cada posición, en cada elemento del vector, tiene la dirección de la rutina correspondiente a ese identificador. Después vimos otro ejemplo de mecanismo de identificación de dispositivos. Hicimos algunos comentarios críticos que la industria le hizo a Intel en su momento y que generó de una forma que Intel creara algún otro mecanismo para poder compatibilizar su sistema de INT-INTA con el resto de la industria que usaba controles de entrada y salida que no

## 00:25:19 – 00:30:20

tenían mecanismo de INT-INTA. ¿Cómo hizo Intel eso? ¿Qué diseñó? Adaptador. Bueno, lo que hacía era convertir el Min A hacia la CPU y para el otro lado le daba una entrada y le decía, con eso le codificaba el controlador que le pedía el Min A.

Bien, alguna idea tenés, alguna idea tenés, pero no, no era tan así. Por ahí sí, había un identificador, había INTA, había una cosa ahí, sí. Vamos a tratar de afinar un poco y ayudar al compañero. ¿Quién le da una mano al compañero para terminar de rondear la idea? Ese adaptador, ¿cómo se llama en realidad? controlador de interrupciones. Es una especie de control de entrada-salida especial que lo que se dedica a controlar son los pedidos de interrupción. Y ese controlador está conectado a la CPU a través de qué? a través de la señal INT y la señal INT-A. O sea, ese controlador de interrupciones tiene una salida INT que va conectado a la entrada INT del CPU, es el pedido de interrupción, y tiene a su vez una entrada INT-A que va a recibir la señal INT-A desde el CPU.

¿Y después qué entradas tiene? Y en particular el que... ¿Perdón? Exacto, ¿qué de los controladores? El pedido de interrupción. Esas entradas se llaman en el caso de Intel IRQs, por Interrupt Request. Son ocho las entradas que tiene independientes de pedido de interrupción. El control de entrada y salida. Y lo que dijimos, que entonces, ¿qué sucede? Cuando el control de entrada y salida, por ejemplo, recibe un pedido, se le activa, se le pasa a uno, la entrada IRQ3. ¿Qué es lo que hace el control de interrupciones? Le avisa a la CPU.

La CPU viene y levanta el INT A. ¿Qué hace el controlador? ¿Perdón? No escuché. El controlador de interrupciones. ¿Qué hace cuando recibe la señal INT A? En este ejemplo. Interrumpió IRQ3. ¿Qué hace cuando recibe la señal INT A? ¿El controlador? ¿Asigna un ID?

No. Pone el ID que tiene programado, tiene configurado para el IRQ-3 en el bus de datos. ¿Y dónde está configurado ese identificador que va a estar asociado con el IRQ-3? ¿Dónde está configurado? Está dentro del controlador en registros del controlador de interrupciones. Hay una cantidad de registros que son accesibles en el espacio de entrada-salida a través de qué instrucciones a alto nivel vamos a modelizar la entrada-salida. ¿Se acuerdan? IN y OUT.

Si yo quiero escribir en un registro, uso OUT. Si quiero leer en un registro, uso IN. Bien. Entonces, en registros que tiene internos el control de introducciones, el programador puede configurar cuál es el identificador que va a estar asociado a cada una de las líneas de pedido de introducción que tiene como entrada. De IRCUS 0 hasta IRCUS 7. A su vez, el control de introducciones puede ser programado, configurado para otras cosas. Por ejemplo, tema prioridades, por ejemplo, si es por flanco o por nivel la detección en cada una de las líneas de interrupción y algunas otras características de funcionamiento.

Todo eso son registros que tiene ese controlador que se pueden escribir o eventualmente leer en función de las cosas que yo necesite. Bueno, hasta ahí nos hemos llegado la vez pasada. Nos quedó por mencionar, dentro del mecanismo hardware, que es el mecanismo más directo, que es que la propia CPU

## 00:30:24 – 00:35:26

tenga... en este caso 8, pero tenga múltiples pedidos de entradas independientes de pedido de interrupción. O sea, es como si construyera una CPU Intel con el control de interrupciones adentro de la CPU, ¿no? Entonces hacia afuera yo tendría 7 pedidos de interrupción independientes, bueno, 8 entradas de pedido de interrupción independientes. Pero en vez de tener un controlador de interrupciones lo estoy haciendo directamente sobre la CPU. Vimos que en el ejemplo de Intel no elige, por lo menos a nivel de sus procesadores principales, no elige esta arquitectura de tener múltiples entradas de pedido de interrupción y elige tener una única entrada, la INT.

Y por eso es que necesita un mecanismo de tipo INT-A o un controlador de interrupciones para poder abrir, para poder desarmar eso en múltiples pedidos de interrupción. Y después la otra variante es la CPU tiene entradas de pedido de introducción pero que no son independientes. Esas entradas lo que hacen es codificar el identificador de la línea de pedido de introducción que está solicitando introducción. Entonces, por ejemplo, si yo tengo cuatro entradas de pedido de introducción de esta modalidad codificada, sería codificada.

¿Cuántos pedidos de introducción distintos tengo por hardware? Este sistema necesita un codificador externo que pase de líneas de pedido de interrupción independientes a el código binario que las representa. Este sistema de entradas de pedido de interrupción codificadas es habitual en los procesadores RISC. O sea, los RISC tienen normalmente sus entradas de pedido de introducción codificadas. Un problema interesante a resolver aquí es cómo hago este decodificador. Tengo que tener cuidado. Porque el decodificador lo que tiene que lograr es que Si yo tengo más de una línea activada, tiene que darme como resultado una de ellas.

Y de hecho, los codificadores que se usan van a, seguramente, a determinar una jerarquía. Porque dado el conflicto de dos o más pedidos de instrucción simultáneos, van a poder codificar uno solo. Yo acá, en esto, Puedo tener más de una de estas entradas en uno. Vamos a suponer que es por nivel esto, ¿no? Entonces podría tener simultáneamente que la CPU está viendo más de un pedido de interrupción simultáneo. En función del esquema de prioridades que tenga la CPU, atenderá primero una u otra. ¿Ok? Eso cuando tengo líneas independientes, cada una entrando a la CPU.

Pero cuando tengo líneas codificadas, ¿qué sucede? ¿Puede darse que haya dos pedidos o tres pedidos de instrucción al mismo tiempo? A nivel de la CPU no. A nivel de la CPU va a ser el código binario de una sola. ¿Puede haber controladores pidiendo simultáneamente? Sí. Pero el circuito codificador que va acá. Acá hay un codificador. que hace esto y acá tienen del IRQ 0 al IRQ 15.

Este circuito decodifica. Coloco acá el código binario de la IRQ que elige para notificar a la CPU que pide interrupción. Entonces, ese codificador te debe cumplir dos características.

## 00:35:27 – 00:40:27

Una, si tiene más de un pedido simultáneo aquí, tiene que elegir cuál. Y segundo, esa elección tiene que ser siguiendo algún tipo de criterios. Por ejemplo, un criterio de jerarquía. Siempre elijo el número más bajo o siempre elijo el más alto. Pero, digamos, tiene que... Allí está implementada por Harvard la jerarquía del manejo de prioridades en la atención de los pedidos de interrupción y eso ocurre fuera de la CPU. La CPU ya recibe el pedido priorizado. ¿Ok? ¿Se me ha puesto?

¿Sí? ¿Preguntas? Bueno, estos todos eran casos donde la identificación del control de entrada-salida ocurría por hardware. De alguna forma, a través de un sistema de codificación externo, a través de múltiples entradas, a través de una única entrada y el encadenamiento A, o a través de un control de interrupciones, Por hardware estoy obteniendo la dirección del identificador, estoy reconociendo quién es el que pide la interrupción y voy a poder conseguir entonces la dirección de la rutina para pasar el control. También existe la identificación por software.

¿Qué es identificación por software? ¿Cuándo ocurre esto? Esto ocurre cuando tengo múltiples controladores de entrada-salida en la misma línea. Esto que estuvimos comentando hasta ahora del reconocimiento por hardware, la identificación por hardware, estábamos asumiendo que había un único controlador por cada línea de pedido de introducción, en particular en los casos de controlador de introducciones y de múltiples entradas de pedido de introducción en la CPU o de entradas codificadas externamente.

¿Por qué? Porque yo estoy asociando la línea, el identificador de la línea de entrada de pedido de interrupción de la CPU o del controlador de interrupciones con el tipo de dispositivo que está pidiendo la interrupción. Eso es válido siempre y cuando en una entrada de pedido de introducción de la CPU o del controlador de introducciones esté conectado un y solo un controlador de entrada-salida. Pero qué pasa si yo tengo más de un controlador de entrada-salida conectado, un OR cableado, a la misma línea de pedido de interrupción, ya sea de ACPU o del controlador de interrupciones o del codificador de pedidos.

Ya no tengo forma de saber cuál es el controlador que interrumpió, porque eventualmente tengo más de uno. De hecho, en la hipótesis de trabajo tengo más de uno. Incluso podrían ser controladores del mismo tipo, en cuyo caso la problemática sería distinguir simplemente cuál de los dos controladores o tres controladores del mismo tipo es, pero el código, digamos, lo que sería la estrategia de programación sería la misma. O podrían tratarse de controladores totalmente distintos, un controlador de teclado y un controlador de disco. donde no solo el problema es identificar la unidad,

## 00:40:28 – 00:45:32

o sea, identificar al individuo, sino que además los tratamientos desde el punto de vista de la programación no tienen nada que ver si yo tengo que hacer una rutina de atención para un controlador de disco o para un controlador de teclado. Entonces, en los casos que tengo más de un controlador de entrada-salida pidiendo interrupción por la misma entrada de pedido de interrupción, es responsabilidad del software hacer la identificación. ¿Y cómo se hace? Bueno, la rutina de atención al pedido de interrupción tiene que comenzar con una porción del código que lo que hace es averiguar ¿Cuál es el controlador que solicitó la interrupción?

Y ahora viene la pregunta. ¿Cómo hace la rutina de atención al pedido de interrupción para averiguar cuál fue el controlador que pidió la interrupción? Exacto. ¿Y cómo hace eso? ¿Cómo pregunta si pidió o no? ¿Qué es lo que hace para lograr ese cometido? ¿Y dónde se lee eso habitualmente? ¿Se acuerdan que cuando mencionamos al principio... La forma en que pedía interrupción un controlador de entrada y salida, la clase pasada, dijimos que típicamente el controlador de entrada y salida, esa señal que saca por su línea de petición de interrupción hardware, es copia del estado de un bit.

que tiene en el registro de estado el controlador que dice si está en 1 estoy pidiendo interrupción, si está en 0 no estoy pidiendo interrupción. Entonces tendré que leer el registro de estado del controlador correspondiente y acceder al valor de ese bit particular, esté donde esté, si es el menos significativo, el más significativo, el medio, lo que sea. Y una vez que leo ese bit, voy a saber si ese bit está en 1, quiere decir que el controlador está pidiendo interrupción. Si ese bit está en 0, quiere decir que ese controlador no está pidiendo interrupción. Entonces, se aplica en estos casos. Se averigua leyendo registro de estado. El bit de pedido de introducción.

¿Ok? Ahora bien, cuando yo tengo esta situación donde debo hacer identificación por software porque tengo más de un control de entrada y salida cuyos pedidos de introducción hardware están conectados mediante un OR cableado a la entrada de pedido de introducción del controlador de la CPU, me surge aquel problema que ya adelantamos que le podía pasar a nuestro amigo JPU Rodríguez y tenía esas timbres especiales modernas y demás pero como dijimos visto desde el lado de ahora desde la detección y me refiero a analizar qué sucede con la rutina de atención a la interrupción para distintos escenarios en lo que tiene que ver con el mecanismo de detección del P de interrupción.

O sea, si la detección es por flanco o por nivel. Entonces, veamos un esqueleto de cómo sería esta

## 00:45:34 – 00:50:34

rutina de interrupción. La rutina de atención, la ISR, ¿qué haría? Leo, así dicho en forma violenta, Estado Controlador 1, if controlador1 pide int proceso controlador1 leo estado controlador 2 y controlador 2 pide int proceso controlador 2 y así hasta el leo estado controlador n y Y así el proceso N. Esto es muy abstracto, muy allá arriba, solamente para entender la lógica.

O sea, la lógica de la ICR, de la Routina de Atención e Introducción, que sería una única ICR, o la asociada a la línea de introducción donde tenga múltiples controlos de entradas y aconectados, tendría que tener una apariencia de este estilo. obtengo ese famoso bit de alguna manera, leo un registro, le hago una máscara, no sé, lo que corresponda, no importa. Y si confirmo que ese controlador está pidiendo introducción, proceso la parte del código que corresponda a atender a ese controlador particular. ¿No? En mi ejemplo, los hice independientes, o sea... Que, por ejemplo, si está el 1 y el 2 pidiendo al mismo tiempo, pues esos son los dos.

Pero podría, de hecho, ¿no? Y es de NELS. O sea que, si encuentro al 1, no sigo recorriendo y me voy. ¿No? Por acá tendría el fin de la rutina. ¿Ok? Bien. Si quieren vamos a hacerlo más claro con el else primero. Así. No, perdón, acá. El else va acá. Más o menos, o sea, vamos a con el else y vamos a quitar el else.

Entonces, esta sería una primera aproximación al problema. Vamos a analizar qué sucede con esta estructura del programa de atención a la rutina, al pedido de interrupción, cuando tengo detección por nivel. Y vamos a suponer que el controlador 1 y el controlador 2... piden interrupción al mismo tiempo o casi al mismo tiempo, porque en realidad el al mismo tiempo, ¿qué significa en materia de pedido de interrupción? ¿Tiene que ser exactamente el mismo instante de tiempo? No. ¿Cuándo es que la CPU mira, entre comillas, la entrada de pedido de introducción?

Al final del ciclo de instrucción. Quiere decir que si el controlador 1 pidió introducción en el decode y el controlador 2 lo pidió en el execute, a los efectos de la CPU son en el mismo momento. Porque los va a censar los dos al mismo tiempo. Entonces, si tengo introducción por nivel, detección por nivel,

## 00:50:36 – 00:55:32

el 1 y el 2 interrumpieron durante la ejecución de la misma instrucción. Quiere decir que están los dos para ser procesados. La CPU llega al final de la instrucción, mira la entrada, dice la entrada está en 1 porque el OR cableado la salida del control 1 que está en 1 y la salida del control 2 que está en 1, 1 or 1 da 1. Por tanto, IP de interrupción desencadena el mecanismo de llamada de la rutina de interrupción y comienza a ejecutar. Hace todos los pasos intermedios que necesita y comienza a ejecutar. Vamos a seguir la lógica.

Leo el controlador, el registro de estado del controlador 1. Me fijo en el bit de pedido de introducción. Este bit va a estar en 1 o en 0. Este if va a dar true o false. En el ejemplo que puse. Eso va a dar true o false. True. Acabo de decir, el control 1 pide interrupción, el control 2 pide interrupción. Los dos están pidiendo interrupción. Por lo tanto, el bid estado pedido de interrupción del control 1 está en 1. Porque pide interrupción.

¿Qué hago? Proceso control 1. ¿Qué hago a continuación? Me voy. ¿Ok? Bien. El controlador 2 quedó sin atender. ¿Qué pasa a continuación? La CPU está terminando la última instrucción de la rutina de interrupción. Se fija. ¿Hay pedido de interrupción? Por nivel.

A ver, ¿qué pasó? Vamos a ver qué valor tiene la entrada de pedido de interrupción. El controlador 1, su señal pasó a cero porque, por ejemplo, cuando yo leí o cuando lo procesé, algo hice para atenderlo. Con lo cual, él entendió, ya fue atendido. Con lo cual, la salida del controlador 1, pedido de interrupción, está en cero. Pero, dado que el controlador 2 no fue atendido... No hice nada sobre él, no leí un registro, no le escribí nada, nada, porque no ejecuté ningún código que corresponda al controlador 2. El controlador 2 sigue pidiendo interrupción. Salida en 1. 0 or 1 da 1.

A la entrada del pedido de interrupción de la CPU hay un 1. Si la detección es por nivel, la CPU ¿qué dice? Hay un pedido de interrupción. Y si hay un pedido de interrupción, ¿qué hace la CPU? Dispara el mecanismo de ejecución de la rutina de atención y vuelve a entrar en esta rutina. Inmediatamente. Lee el estado del control 1. Dijimos recién, el control 1 ya había sido atendido. Por lo tanto, ya no está pidiendo interrupción. Entonces viene este else. Lee el estado del control 2.

El control 2 sí está pidiendo interrupción. Por tanto, el bit va a estar en 1. y por tanto va a ejecutar la rutina correspondiente que procesa el pedido para el Contralor 2. Cuando ejecuta este proceso, termina y se va. Perfecto. Los dos pedidos de interrupción que estaban pendientes fueron resueltos. Si en vez de 2 hubiera habido 25 al mismo tiempo, esto se repite 25 veces, Y a medida que voy entrando, voy limpiando de a uno los contratoes pedidos.

¿Ok? Podría darse que No, si tengo 25, bueno, cuando voy procesando el 24, me interrumpe el 3. Bueno, está, sigo. Volveré a entrar y así hasta que no queden más pedidos pendientes. Bien. Esto era por nivel. Por nivel dijimos...

## 00:55:38 – 01:00:37

Ahora, si es por flanco. Vamos a ver un gráfico para entender bien qué es lo que pasa. Vamos a suponer que tenemos la IRQ1 es la salida del controlador de entrada-salida 1. El IRQ2 es la salida del controlador de entrada-salida 2. Pedido de interrupción. Y la entrada de pedido de interrupción de la CPU o del controlador de interrupciones o lo que sea. ¿Ok? Supongamos que la IRQ1 pasa a 1. Y por tanto, por ser un OR cableado, al mismo tiempo la IN pasa a 1.

¿Estamos de acuerdo? ¿Ok? Un rato después, como acá hay un flanco, perdón, acá hay un flanco, ¿verdad? Un rato después, ocurre El pedido de interrupción del RQ2. Pero este pedido de interrupción ocurre antes de que el controlador 1 sea atendido por la rutina de interrupción. Entonces vamos a ver qué pasa. Vamos a analizar qué sucede en este caso con nuestro código rutina de interrupción para RQ2.

múltiples controles de entrada y salida en la misma línea. Estamos en detección por flanco. Bueno, como aquí ocurrió un flanco, la CPU detecta que hay un pedido de interrupción y por lo tanto dispara, desencadena el mecanismo de atención. O sea, llegamos a ejecutar la ICR, la Interrupt Service Routine. lee el estado del control 1 el bit del control 1 como está y según el ejemplo IRRECU1 está activa quiere decir que el control 1 está pidiendo interrupción por tanto procede a ejecutar la rutina correspondiente a lo que requiera el control 1 para ser atendido procesa el pedido del control 1 termina el proceso del contador 1 y se va.

Entonces eso se ve reflejado porque cierto tiempo después... Perdón, es acá. Es acá. Cierto tiempo después... de que el controlador 1 pidió la interrupción, llegó a la parte del código del proceso controlador 1, que realizó la tarea que el controlador entendió, indicaba que la CPU estaba atendiendo su pedido de interrupción. Recuerden, eso puede ser que se le lea un registro o puede ser que se le escriba un registro. O puede ser que se requiere una combinación de ambas acciones para lograr decirle al controlador que atendí.

Ya está. No pidas más. Bien. Atendí el controlador 1 y salí de la rutina. No hay problema. Como vimos hace un rato, vuelvo a entrar. ¿No? Bien. No. Me dicen que no. ¿Por qué no?

Porque no hay pedido de introducción pendiente para la CPU. La CPU solamente vio el pedido de introducción del controlador 1. ¿Por qué? Porque el pedido del controlador 2 quedó escondido detrás del nivel 1 que había marcado el controlador 1.

## 01:00:39 – 01:05:41

Por lo tanto, como 1 OR cualquier cosa da 1, no hay forma de detectar un nuevo flanco. El flanco que se genera en el contrador 2 de 0 a 1, ese no ocurre en la entrada del pedido de interrupción. Por lo tanto, el pedido de interrupción del contrador 2, si bien existe, porque el contrador está pidiendo interrupción, la CP1 lo detectó. Con lo cual... ¿Qué sucede si empleo esta estrategia de programación de la rutina? Lo que sucede es que dejo todo trancado. Atiendo una interrupción y se acabó. No atiendo más. Ni del controlador 2, ni del controlador 1, ni del controlador 23.

No hay más. ¿Se acuerdan del ejemplo del timbre que vimos? Que pasaba esto. Bueno, ¿cómo lo arreglamos? Y bueno, la primera que una que dice es a Cámara o Cells. ¿Y cómo sabés que no hay nada? Bueno, vamos por partes. La primera aproximación que uno se le ocurre es a Carlos Sells. ¿No?

Y entonces en principio parece funcionar. ¿Por qué? Porque yo leo al controlador 1, lo proceso, el controlador 1 apaga. Y luego leo al controlador 2 y digo, mira vos el controlador 2 está pidiendo también, así que lo proceso. Entonces el controlador 2 también apagaría. y aquí logro que baje ok pareciera ser una solución pero como dice el compañero qué pasa bueno primera cosa si en vez de hacer dos fueran 15 que se instruyeron al mismo tiempo.

Entonces recorro, el 1 la atiendo, el 2 la atiendo, voy, sigo, el 3, el 5, el 8, el 9, el 10, el 14, el 17, el 20, el 21, y el 24 que es el último, ya no pide, me voy. Ya los recorrí todos, ya atendí a todos los que estaban pidiendo, por tanto, adiós. ¿Sí o no? No. ¿Por qué? Porque mientras estuve recorriendo a todos, capaz que el de acá arriba, el 1, que lo había atendido ya, y ya generó una nueva pérdida de introducción y subió su línea a 1. ¿Qué es apagarlo?

No, porque yo no puedo bajar el int. El int es una entrada. ¿No? Yo puedo bajar el IRQ1 o el IRQ2 o el IRQ3 haciendo ¿qué? Leyendo o escribiendo los registros del control de entrada y salida correspondientes. Yo puedo actuar sobre los controles de entrada y salida. Yo no puedo actuar sobre la entrada hardware del pedido de interrupción. ¿No? Bien. Interesante problema. ¿Qué hacemos?

No hacemos flanco, listo. Bueno, ahora que tenemos un fin de semana por delante y una clase el lunes que va a ser también de introducciones, les planteo como desafío que encuentren un algoritmo que logra resolver este problema. Primero, les advierto, tiene solución. ¿No? Sabiendo, primero, porque mucha gente tiende rápidamente a hacer algo parecido a lo que la compañía propuso. Es, leo int. No, no se puede leer int. No hay forma de leer int. Uno sabe que hay int porque se dispara el mecanismo de interrupciones.

No hay forma de leer esa entrada a través de nada. Yo puedo saber los controladores si están pidiendo o no están pidiendo. Y sé que hay pedido si me dispara la rutina de atención. Es la única forma que sé. No tengo más datos que esos. Sin embargo, a pesar de ello, hay un algoritmo a este nivel que resuelve el problema. ¿Cuál es el problema a resolver?

## 01:05:41 – 01:10:32

Y es muy importante la letra del problema. Sí, decime. No. No. No es recursivo. Si lo haces recursivo, en realidad la palabra no es recursivo, sino es reentrante. Que es que vos aceptadas hay interrumpido por esto mismo. ¿No? Sería... Está bien. Por ahí viene la solución, pero no es por recursión.

¿Está? Pero... Sí. Sí. ¿Estás asumiendo que la condición del igual se ejecute instantáneamente y eso no es cierto? ¿Estás asumiendo que la condición esa que vos ponés, que es el OR de todos los bits, se ejecute en una sola instrucción? Cosa que no es cierta. No, no, se va a...

Mientras... Sí. Por circuito corto no entendí esa parte. Or, sería. Y después allí, parece X, S... Está bien. Pero nuevamente, vos estás haciendo una estructura de while que intentás ejecutar una condición que es múltiple. ¿No? El bit del 1, or el bit del 2, or el bit del 3, or el bit del 25.

Todos los or de sí, ¿no? Bien. Esa condición no es atómica. ¿Qué se llama una condición atómica? Es algo que se resuelve en una sola instrucción de máquina. Eso no es atómico. Tenés que hacerlo con un if-else. Y te hacen el mismo problema. ¿No? Porque te podés... Vos, cuando es el or, zafás por el primero. Siempre. ¿Está?

Pero el tema es que si yo zafé del primero y pasé por el quinto y ahí me dio que la condición y fue ejecutar, ¿te puede haber activado el primero de vuelta? Claro. Cuando el primero se sube y cuando se sube de nuevo, va a preguntar por el primero. Si el primero es el primero, ya cuando baja, hace el primero. Está bien, entendí. Capaz que funciona así, puede ser. Pero hay una solución más elegante. No, no hay forma, vos no tenés forma de acceder a la entrada. Sí. Es por ahí. Vamos a hacer una cosa igual.

Vamos a dejar que todos el fin de semana piensen... Si no, tienen dos compañeros que van bastante encaminados, así que los pueden consultar. Y el lunes hacemos la solución del acertijo. Pero tienen solución. Y la solución elegante tiene que ver con algo interesante. Recuerden que el problema que quiero resolver es no dejar colgado el mecanismo de interrupciones. No piensen que necesariamente es atender a todos los que estén pidiendo interrupción ahora. Yo lo que tengo que lograr es que el mecanismo siga funcionando. Si piensan en eso, van a ver que la solución se aproxima más a lo que plantea el compañero de allá que el compañero de acá, aunque creo que la tuya también puede llegar a funcionar.

No la tengo pensada por ese lado. Nosotros hicimos una que es parecida a lo que plantea el compañero. Bueno, entonces, ya tienen tarea para el fin de semana, para que no estén aburridos. Ahora seguimos con el siguiente punto que es el tema de la habilitación y deshabilitación en general de interrupciones.

## 01:10:55 – 01:15:55

¿Se acuerdan que dijimos, cuando vimos nuestro ejemplo de la vida cotidiana, que había dos estrategias posibles para manejar el asunto de si atiendo o no atiendo los pedidos de introducción? O sea, si dejo que un programa sea interrumpido o no. ¿Cuáles eran esas dos estrategias posibles? ¿En qué se diferenciaban? Sí. Exacto. Una estrategia era a nivel de nuestro personaje, ¿se acuerdan? En este caso va a ser nuestra CPU. Que es hacer que la CPU no escuche ningún pedido de interrupción.

Y la otra estrategia posible es actuar sobre los generadores de pedido de interrupción, es decir, en nuestro caso, sobre los controles de entrada y salida. Cuando la habilitación se hace sobre la CPU, lo que se hace, como ya adelantamos la vez pasada, es trabajar sobre ese famoso bit. que es el bit de habilitación de interrupciones, o el enable interrap, o el trap enable, depende del nombre de cada arquitectura, que es el que la CPU usa para hacer el AND con el pedido hardware. Poniendo ese bit a cero, logro inhibir, logro enmascarar las interrupciones y no escucho ninguna interrupción. Ninguna. Las... Apago a todas a la vez.

Esto a nivel de rutinas de alto nivel, vamos a hacerlo a través de dos funciones. La función Disable y la función Enable. La función disable pone ese bit a 0, con lo cual deshabilita la atención a los pedidos de interrupción. La función enable pone ese bit a 1, por lo tanto habilita la atención a los pedidos de interrupción. Un detalle importantísimo. Recuerden que ya dijimos que uno de los pasos que hace la CPU en el momento que decide atender un pedido de interrupción es ¿cuál?

Deshabilitar las interrupciones. O sea, pone ese bit a cero. Es como si ejecutara un disable. Por tanto... Cuando yo ejecuto una rutina de atención e interrupción, las interrupciones están deshabilitadas y a menos que yo explícitamente ponga un Enable en el código, nadie me puede interrumpir. Y cuidado, después vamos a ver que hay situaciones, hay estrategias de programación Hay soluciones a problemas de interrupciones que exigen que una interrupción interrumpa a otra.

Y por tanto, si yo no pongo explícitamente el Enable, eso no funciona. Y está 100% mal. ¿Se entendió? Bien. Lo otro importante. Cuando una CPU comienza a funcionar, o sea, cuando se la enciende por primera vez, cuando arranca por primera vez, también arranca con las interrupciones deshabilitadas. También coloca inicialmente ese bit a cero. ¿Por qué piensan ustedes que los diseñadores de CPU hacen eso? ¿Qué razón puede haber para hacer eso?

¿Y por qué? Está bien, ese es el objetivo. O sea, yo tengo que poder ejecutar el principio de mi sistema sin que nadie me interrumpa. ¿Y por qué tengo que hacer eso?

## 01:15:56 – 01:20:57

¿Cuál es la razón de fondo? Hay una razón muy importante. Vos, estás hablando del mouse, estás allá lejos, ¿no? Estás en Tanganica del Norte, más o menos, respecto a donde estamos. No, no te explicaste, pero está cerca. A ver. Vamos a suponer que no estamos hablando de una máquina que tiene sistema operativo, que tiene Windows o Linux o lo que sea. Vamos a ver. Supongamos que tenemos un controlador ascensor. Un aparatito que tiene una ROM que tiene el programa.

Ahí no tengo que cargar ningún sistema, ni esperar por el mouse, ni nada por el estilo. Todo el software está en la ROM. Aún así, necesito arrancar con las introducciones deshabitadas. ¿Por qué? Las introducciones interrumpen, el programa está corriendo. Después me perdí lo que dijiste, pero está. No, bien. Para antes de habilitar las interrupciones, antes de permitir ser interrumpido, ¿qué tengo que hacer que es fundamental? Tengo que tener algo. Bien, suponete tengo que tener una rutina de interrupción.

Eso ya está en la ROM. pero ¿qué es lo que no está en la ROM? ¿Qué del mecanismo de interrupciones no está en la ROM? El vector de interrupciones. Entonces, yo todavía no armé la estructura que va a permitir saltar a las rutinas de interrupción. Entonces no puedo permitir que me interrumpan. Porque si yo permitiera eso, va a saltar a una dirección aleatoria que está en la memoria, que van a saber cuál es. La memoria RAM. Porque el vector de interrupciones siempre va en la RAM. Está en memoria dinámica.

Por eso es que las interrupciones arrancan deshabilitadas. Para que el programador tenga tiempo de cargar el vector de interrupciones y también, de paso, inicializar los controles de entrada y salida, o sea, programar los valores que tengan que programar en los distintos controles de entrada y salida antes de habilitarlos e interrumpirlos. Esa es la razón por la cual arrancan deshabilitados. Con lo cual, cuando yo hago rutina, hago sistemas que van a ser del tipo microcontrolador, es decir, van a No tienen un sistema operativo, sino que tienen directamente... Yo estoy programando una ROM para que eso cumpla la función de controlar un semáforo, controlar un ascensor o controlar un lavarropa.

Después de inicializar lo que tenga que inicializar, ¿qué tengo que hacer? Si mi sistema va a tener interrupciones, tengo que poner el enable. Si no pongo el enable, el sistema nunca arranca. Nunca funciona. Por lo menos las interrupciones. Nunca interrumpo. ¿Ok? Bien. Esto es a nivel de CPU. También... al nivel del controlador de entrada-salida.

¿Qué hago? Escribo registros o registro de control. O sea, los controladores de entrada-salida tendrán uno o más registros de control A través de cuyos bits yo puedo configurar si interrumpe o no interrumpe. Y también en muchos casos puedo configurar en qué situaciones pide interrupción.

## 01:20:59 – 01:26:02

Porque un control de entrada y salida puede ser que tenga varias situaciones o varios eventos que pueden requerir la atención de la CPU. Por ejemplo, un control de disco puede... digamos, puede generar un evento de pedido de introducción cuando termina de leer un bloque de información, cuando tiene un error puede generar un pedido de introducción distinto, cuando termina de escribir un evento distinto. Entonces, hay potencialmente más de una causa que provoca un pedido de introducción. Y yo eventualmente, eso depende del controlador y ya no hay una regla general, el programador puede inhibir en forma individual o colectiva esos pedidos de introducción. O sea, podría ser el caso que yo a un controlador de disco le diga, no me interrumpas cuando escribís, pero sí interrumpime cuando lees y cuando tenés error.

O no me interrumpas en ningún caso. Le apago los tres casos. ¿Se entiende? O sea, dependiendo del tipo de controlador, dependiendo también del controlador particular, es decir, el fabricante, cómo lo diseñó, yo puedo tener más de un bit que puedo usar para controlar, para configurar el comportamiento de ese controlador respecto a los pedidos de introducción. Pero siempre es a través de escribir algún bit en algún registro que justamente sirve para configurar el comportamiento esperado que va a tener ese controlador en materia de pedidos de introducción.

¿Se entendió? Un comentario adicional sobre el tema de la inhibición o el mascaramiento de interrupciones, en particular a nivel de CPU. La mayoría de las CPUs tienen, además de la entrada INT o de las múltiples entradas INT, dependiendo del caso, estas las INT o las múltiples INT son las que son enmascarables, son las que se inhiben a través del Disable y se habilitan a través del Enable. La mayoría de CPUs tienen una entrada adicional que se llama NMI.

NMI significa Non Maskable Interrupt. O sea, interrupción no enmascarable. ¿Qué quiere decir esto? Que los pedidos de interrupción que ingresan por esa entrada adicional, distinta de la int, no son afectados por el estado, por el valor que tenga el bit de habilitación. O sea que hacer un disable deshabilita los pedidos de interrupción que entran por la int Pero no deshabilitan los pedidos de interrupción que ingresen por la NMI. ¿Para qué se usa NMI? Sí, yo diría que más de mayor prioridad para interrupciones ya de emergencia o dramáticas.

Típicamente cuando se usan, se usan para alertar sobre el estado de la fuente de alimentación. En particular cuando la fuente de alimentación se está apagando. ¿Y para qué se hace eso? Bueno, para que eventualmente la CPU tenga un cierto tiempo de salvar en algún lado su estado, por lo menos, algunos valores de sus registros y eso, para poder retomar después el funcionamiento. Normalmente no hay muchos lugares donde está implementado.

## 01:26:02 – 01:31:03

Por ejemplo, en los PCs no se implementa NMI. No se usa. Pero cuando se usa, se usa para ese tipo de situaciones de emergencia. O cuando quiero restaurar, digamos, un sistema a su funcionamiento original o cosas por el estilo. Bien. Vamos a ver ahora el tema de prioridades. El tema de prioridades en la atención de pedido de interrupción, o si quieren, la situación donde entra a tallar un eventual esquema de prioridades, son básicamente dos situaciones posibles.

La situación de que hay más de un pedido de interrupción en forma simultánea. O la situación en la cual hay un pedido de interrupción a una interrupción. Entonces, el primero que vamos a ver es interrupciones simultáneas. Ahora estamos considerando líneas de pedido de interrupción independientes. O sea, salimos del problema aquel de los múltiples controladores en la misma línea de interrupción. Volvemos al tema clásico. Después, al final del tema prioridades, vamos a comentar algo sobre el caso software.

Estamos en el momento, estamos en el sistema de identificación de controladores por hardware. Entonces, cuando tengo interrupciones simultáneas, El tratamiento, vas a ver, el problema que tengo que resolver, ¿cuál es? Es obvio. ¿A cuál atiendo primero? Una pregunta bastante obvia. Si hay más de una simultánea y no puedo atender a todas a la vez, tengo que decidir. ¿Cómo decido? Bueno, por ejemplo, a través de un sistema de prioridades.

Es sistema de prioridades a nivel de hardware fijo. Ejemplo, si tengo un sistema de entradas de pedido de introducción codificadas, dijimos que el codificador de hardware tiene que resolver el problema de los pedidos simultáneos. Y en la forma, en el circuito como esté diseñado, la forma en que lo resuelve, va a establecer una jerarquía, va a establecer una prioridad. Y ahí atenderá primero a los números más grandes, más chicos, lo que sea. Pero una vez que yo construí ese codificador, ya estoy estableciendo la jerarquía de atención. Si tengo múltiples entradas en la CPU, También en la CPU podré determinar en forma fija o programable cuál es el orden de prioridad.

Si es fija, yo iré de vuelta. Ok, IRQ0 tiene prioridad sobre IRQ1 que tiene prioridad sobre IRQ2 y así sucesivamente. O eventualmente yo podría asignarle a cada entrada de pedido de introducción un nivel de prioridad. Y entonces comparar el nivel asignado IRQ0 es el nivel 5, el nivel asignado al IRQ1 es el nivel 4. 4 es más bajo como nivel, por lo tanto es más prioritario. Atiendo primero IRQ1 y después IRQ0. Eso sí, es configurable. Lo mismo pasa cuando uso un controlador de interrupciones, en el caso Intel. El controlador de interrupciones, yo le puedo programar la prioridad de cada una de las entradas IRQ.

Y entonces, en caso de que haya más de un pedido en forma simultánea, el controlador de interrupciones, en función del esquema de prioridad que está programado, va a determinar cuál va a ser la que va a atender.

## 01:31:03 – 01:32:37

En definitiva, va a determinar cuál identificador le va a entregar la CPU cuando levante la hinta A. Obviamente, en el mecanismo de int a encadenado, ya hay una jerarquía. ¿Cuál es la prioridad? Es el que está más cerca de la CPU es más prioritario. Porque alcanza con que él corte para atender él. Entonces, cuando tengo interrupciones simultáneas, y tengo un mecanismo de identificación por hardware el propio mecanismo por hardware va a determinar la prioridad o existirá cierta flexibilidad de programación, de configuración en realidad, que va a permitir que el programador decida cuál va a ser el orden de prioridad de atención.

Pero una vez que está configurado eso, ya sea en la CPU o sea en el control de entradas de interrupciones, todas las interrupciones van a ser procesadas igual. Van a ocurrir dos pedidos de interrupción o tres y el hardware configurable o fijo va a decidir cuál procesa. Y las demás quedan pendientes. En función, ¿no? Se han atendido después. Esto es prioridad. No tiene que ver con inhibiciones. En qué orden voy a hacerlo.

## 02:02:18 – 02:07:18

Este es de los modelos viejos. Entonces, ese sistema que yo voy a construir, que va a tener que escribir sus rutinas, su programa principal, las rutinas de atención e introducción y demás, va a tener que hacer algo. Va a tener que controlar un semáforo, va a tener que hacer funcionar la licuadora, va a tener que manejar el control remoto de un video grabador o de un televisor o yo qué sé, va a tener que hacer lo que yo quiera que haga. Y el sistema va a tener distintos control de entrada y salida que van a estar programados para hacer interrupciones, bla, bla, bla. Y por tanto, una de las preguntas que yo puedo formularme es ¿qué me conviene hacer?

¿Me conviene colocar la lógica de mi sistema en el programa principal, el que es interrumpido? ¿O la lógica me conviene ponerla en las rutinas de interrupción? ¿Se entiende esta cuestión? ¿Se entiende por qué yo me planteé esta pregunta? Es decir, mi sistema de programas, ahora tengo un programa principal y rutinas de interrupción, tiene que hacer alguna función. Por lo tanto, va a tener que tener una cierta lógica, va a tener que tener un cierto algoritmo implementado. La pregunta que yo estoy intentando responder es, ¿dónde me conviene implementar el algoritmo que hace lo que yo tengo que hacer con el sistema? ¿Dónde está el algoritmo que maneja las luces del semáforo?

Que prende la verde, apaga, amarilla, yo qué sé, bla, bla, bla. ¿Dónde va eso? ¿Dónde me conviene hacerlo? ¿Qué? La respuesta, en realidad, depende primero del tipo de sistema que estoy haciendo. Y hay dos tipos de sistemas básicos. Lo que llamamos nosotros máquinas dedicadas o Las no dedicadas. Sí. El programa va a venir a ROM.

Exacto. Toda rutina de introducción. Las máquinas dedicadas es cuando tengo un procesador, tengo una CPU que solo va a cumplir una función. Va a ser el que controla el lavarropa. va a ser el control del microondas va a ser el semáforo pero va a ser para eso va a ser una computadora autónoma que no va a tener normalmente no tienen sistema operativo normalmente aunque podrían tenerlo pero no van a tener en principio y sirven para esa única función y todos y normalmente Todos los programas que están en ese sistema han sido programados por el mismo equipo de programación o incluso a veces por el único programador.

Esa característica de la máquina dedicada. Las máquinas no dedicadas son lo contrario. Son máquinas donde normalmente hay múltiples programas corriendo simultáneamente que no han sido escritos por los mismos programadores y que normalmente tienen un ambiente de un sistema operativo que lo controla. Bueno, es una buena pregunta. Los cajeros automáticos de hace 25 años eran máquinas dedicadas, ahora son PCs y corren un sistema operativo. Yo estaba más seguro hace 25 años sacando para un cajero, pero eso es otro problema. Es un caso que es una máquina no dedicada, pero que cumple una función dedicada. Por lo tanto, podría ser objeto de un problema que tengas que enfrentarte. Porque si bien ahí tenés un sistema operativo, el resto de los programas que vas a hacer los haces vos.

Los hace el equipo de programación. Entonces, cuando las máquinas son no dedicadas La lógica

## 02:07:20 – 02:12:24

tiene que ir en las rutinas de interrupción. ¿Por qué? Porque las rutinas de interrupción yo sé que ejecutan cuando viene la interrupción. Mi programa no voy a saber cuándo está ejecutando porque va a depender de la competencia que tenga con los otros programas del sistema. Por tanto, se tiende, esto, primera observación, no hay nada absoluto en esto que estoy diciendo, ¿no? Son todas estrategias posibles. Se tiende a hacer, en las máquinas dedicadas, lógica de un ambiente, ojo, de un ambiente con interrupciones, se tiende a poner la lógica en las rutinas de interrupción. En las máquinas dedicadas, en teoría, Yo puedo tener los tres sabores posibles.

La lógica de mi sistema en el programa principal y las rutinas de interrupción lo más chicas posibles. Simplemente avisan que hubo una interrupción y todo lo hago en el programa principal. Puedo ir al otro extremo, toda la lógica en la rutina de interrupción y el programa principal nada más es un loop de espera que no hace nada. eterno, no hace nada, todo lo hace la introducción, o puedo hacer una estrategia combinada. Parte de la lógica está en el programa principal, parte de la lógica está en las rutinas de introducción. O sea, tengo las tres estrategias posibles. ¿Cuál es mejor?

Y acá viene la gran cuestión. La respuesta es distinta si utilizamos la pregunta, ¿qué es mejor en la práctica y qué es mejor en el curso? En la práctica, yo sugiero siempre la primera estrategia. Toda la lógica en el programa principal. ¿Por qué? Porque en la práctica, en la vida real, uno tiene que depurar los programas. ¿No? Y cuando uno depura los programas, es mucho más complejo depurar rutinas de interrupción que depurar programas comunes. ¿Qué? Porque son asincrónicos, exacto.

Mucho más complejo. Se puede hacerlo. Hay sistemas para hacerlo. Pero es más complejo, hay que hacer simulaciones, hay que tener un hardware especial, tenés que tener una parafernalia importante para hacer eso. y en general es complicado. Por eso es la estrategia de rutinas cortitas, me aseguran que casi no puedo errar en la rutina de introducción, en programarla, porque son muy chiquitas, y el programa principal más o menos lo manejo con técnicas de depuración clásicas. En teoría, o sea, cuando estamos en ambientes académicos, por decirlo así, en realidad No hay una preferencia por ninguna de las estrategias.

Si quieren, desde mi punto de vista, la única que sería no recomendable es la combinación, la que mezcla. Hay gente que prefiere hacer todo en el programa principal. Pero hay que reconocer que hay problemas que se adecúan fuertemente y que son mucho más fáciles de resolver haciendo la lógica de la rutina de interrupción. Porque uno puede desacoplar claramente las funciones que hace un controlador, que hace otro, le hace la rutinita respectiva y ya queda resuelto. En cambio, si uno pasa esa lógica al plan principal, tiene que estar preguntando de aquel fue este, aquel o otro y engancharlo al plan principal. es más complicado. Hay gente que visualiza mucho mejor ambientes de la lógica de distribuir las rutinas de distribución que en el programa principal.

Hay gente que es al revés, prefiere lo otro. ¿Cuál es la receta? La que ustedes quieran. Normalmente, yo no aconsejo MITI-MITI o combinaciones de ese tipo porque Porque como yo tengo la lógica, parte en el programa principal y parte en minutería de interrupción, y realmente hacer verificación simplemente más o menos tratando de ejecutar cómo funciona, se complica. Tienden a cometer errores cuando hacen eso. Es muy fácil cometer errores de sintonismo o errores de... O sea, ¿se acuerdan que el problema de las interrupciones es que está el tiempo involucrado? Ustedes no saben cuándo interrumpe.

Entonces, a veces hay problemas de sincronización entre una y otra, y eso

## 02:12:24 – 02:12:41

tiene problemas de lógica. ¿Ok? El lunes vamos a ver algunos ejemplos para practicar un poco esto.
