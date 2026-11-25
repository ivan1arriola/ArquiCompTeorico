---
id: "T04_2022_clase_10_circuitos_secuenciales_3_contadores_ram"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T04"
tema: "Circuitos secuenciales, flip-flops, contadores y memorias RAM"
tipo: "teorico_2022"
anio: 2022
numero: 10
titulo: "Clase 10: Circuitos secuenciales III, contadores y RAM"
duracion: "02:12:48"
fragmentos: 27
subtitulos: 1727
palabras: 12353
fuente_vtt: "OpenFING/Teorico_2022/vtt_originales/2022_clase_10_circuitos_secuenciales_3_contadores_ram.vtt"
archivo_jsonl: "OpenFING/Teorico_2022/2022_clase_10_circuitos_secuenciales_3_contadores_ram_fragmentos.jsonl"
fuente_drive: "https://drive.google.com/file/d/13mc-6dIpGPEkULlMq2ShlP3iwfQyiq1-/view"
---

# Clase 10: Circuitos secuenciales III, contadores y RAM (2022)

- **Tema:** T04 — Circuitos secuenciales, flip-flops, contadores y memorias RAM
- **Tipo:** Clase teórica (2022) | **Año:** 2022 | **Duración:** `02:12:48` | **Fragmentos:** 27 | **Palabras:** 12353
- **VTT original:** `OpenFING/Teorico_2022/vtt_originales/2022_clase_10_circuitos_secuenciales_3_contadores_ram.vtt` | **JSONL RAG:** `OpenFING/Teorico_2022/2022_clase_10_circuitos_secuenciales_3_contadores_ram_fragmentos.jsonl`

> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:01 – 00:05:00` | 531 | Buenas noches. Bueno, hoy nos toca seguir con el tema que ya arrancamos hac... |
| `p002` | `00:05:02 – 00:10:03` | 588 | las que se denominan máquinas de estado. El modelado de circuitos secuencia... |
| `p003` | `00:10:05 – 00:15:09` | 457 | dice que dos secuencias son equivalentes si se cumplen dos condiciones en f... |
| `p004` | `00:15:09 – 00:20:11` | 518 | equivalentes que deben todas, a partir del mismo punto, ser iguales y a par... |
| `p005` | `00:20:11 – 00:25:12` | 528 | máquina en el futuro. Y eso es lo que mencionábamos hoy como concepto, diga... |
| `p006` | `00:25:15 – 00:30:16` | 386 | Ahora, una máquina con un número finito de estados, una máquina construible... |
| `p007` | `00:30:16 – 00:35:17` | 446 | que poner n más 3 y así n más m. Me tendría que acordar de un número infini... |
| `p008` | `00:35:18 – 00:40:19` | 488 | me va a interesar saber a qué estado siguiente voy a pasar, o sea, cuál va ... |
| `p009` | `00:40:19 – 00:45:17` | 534 | para Millie, van a tener asociado las entradas que provocan la transición y... |
| `p010` | `00:45:19 – 00:50:23` | 583 | esta secuencia. No voy a generarla, la voy a reconocer. Voy a determinar si... |
| `p011` | `00:50:23 – 00:55:24` | 498 | ¿Ok? Hagamos lo mismo con el estado llegó cero. Bien. ¿Qué pasa si llegó ce... |
| `p012` | `00:55:24 – 01:00:30` | 480 | Termina. ¿Qué es terminar? Terminar. Vuelvo al principio porque en realidad... |
| `p013` | `01:00:30 – 01:05:29` | 431 | Sí, claro. A ver. Esta es máquina de Millie. En la máquina de Millie la sal... |
| `p014` | `01:05:32 – 01:10:30` | 399 | y a partir del estado y tendríamos una caja negra H que me da el estado N m... |
| `p015` | `01:10:38 – 01:15:44` | 452 | que en realidad no me da el EN más 1, sino que me da los valores de D, las ... |
| `p016` | `01:15:44 – 01:20:45` | 590 | próximo estado y me dice cuál es la salida es una tabla que tiene todos los... |
| `p017` | `01:20:47 – 01:25:24` | 422 | Queda determinado. Podríamos llamarlo el paso 4, a ver si lo pusimos así se... |
| `p018` | `01:26:01 – 01:31:00` | 434 | Lo otro que va a pasar aquí, que se puede hacer en este mismo paso, porque ... |
| `p019` | `01:31:06 – 01:36:07` | 585 | Suponete que estás... No sé, a ver, haciendo el control de un lavarropas. Q... |
| `p020` | `01:36:07 – 01:40:49` | 316 | Ya suponemos que el diagrama de estados es esa máquina que hicimos, ese dia... |
| `p021` | `01:41:17 – 01:46:23` | 359 | ¿Acá estamos? ¿Sí? ¿Cuál era el paso 3? Codificar. Efectivamente, el paso 3... |
| `p022` | `01:46:23 – 01:51:25` | 298 | 0. Si llegó al 1 voy al siguiente con salida 0. Estando en el 0, 1, 0 estoy... |
| `p023` | `01:51:26 – 01:56:27` | 520 | 1, 1, 0. 1, 1, 0, 0. 1, 1, 0, 1. Y ahora sigo el 1, 1, 1, 0. Y 1, 1, 1, 1. ... |
| `p024` | `01:56:31 – 02:01:36` | 578 | A ver. Se los pregunto a ustedes, ¿por qué les parece que use este razonami... |
| `p025` | `02:01:36 – 02:06:14` | 344 | O sea que es de 0 a 0, 0x. Y el tercero que es un 0 pasa a ser un 1, ¿no? P... |
| `p026` | `02:06:46 – 02:11:46` | 469 | A ver, K1 tiene 1 en 0, 1, 0, 1. 0, 1, 0, 1. Tiene 1 en 0, 1, 1, 0. 0, 1, 1... |
| `p027` | `02:11:48 – 02:12:48` | 119 | Pongo la función de salida en función de la entrada y Q2. Me lo digo muy se... |

---
## 00:00:01 – 00:05:00

Buenas noches. Bueno, hoy nos toca seguir con el tema que ya arrancamos hace un par de clases, que tiene que ver con el otro tipo de circuitos. La otra categoría de circuitos, hemos visto los circuitos combinatorios y ahora estamos desarrollando el tema de circuito secuencial. Hasta ahora hemos visto, de los circuitos secuenciales, primero vimos la definición de alguna forma, o los caracterizamos, a diferencia de circuitos combinatorios, ¿Por cuál cualidad? ¿Qué es lo que los diferencia a los circuitos secuenciales y los circuitos combinatorios?

¿Su salida depende de una secuencia de entradas? Sí, correcto. O si quieren, para decirlo en comparación con los combinatorios... no depende solamente del valor actual de las entradas, sino que depende también del valor histórico o el valor anterior o, como bien señaló el compañero, y de ahí el nombre, por la secuencia pasada de entradas que tuvo ese circuito. Después de haber hecho esta introducción en, digamos, hace un par de clases a este tipo de circuitos, vimos por un lado el circuito más simple, el FIFLOP. Y luego, la vez pasada, vimos dos circuitos secuenciales particulares.

Uno que son los contadores, que aprendimos cómo construir contadores de alguna forma O en base a FIFLOC tipo T, en el caso de contadores binarios, módulo potencia de 2, que esos son un diseño muy sencillo de hacer con el FIFLOC tipo T, aprovechando que el FIFLOC tipo T funciona como un divisor de frecuencias cuando su entrada vale 1, porque va conmutando la salida en función de cada flanco de reloj. Y luego fuimos un contador... código gray que contaba hasta 10. Sabíamos cómo diseñar un contador que contara no binario, que contara otra cosa y que contara no una potencia de 2, en ese caso 10. Y luego el otro circuito particular secuencial especial que vimos fueron las memorias RAM, que es el circuito secuencial que nos permite almacenar información en las computadoras.

Es decir, un conjunto de flip-flops. Después vimos que había otras técnicas posibles basadas en algunos trucos electrónicos, pero que bueno, en principio desde el punto de vista lógico es un conjunto de flip-flops que almacenan bits de información ordenados o organizados, para ser más preciso, en arreglos de 2 a la m palabras y n bits cada palabra. Bueno, hoy vamos a ver, vamos a comenzar a ver en realidad, esto nos va a llevar la clase de hoy y la del lunes, una metodología para diseñar circuitos secuenciales en forma genérica. O sea, salirnos de esos casos particulares, en particular de los contadores, que aprendimos una forma de diseñarlos pero bueno son circuitos muy especiales porque en particular qué característica tiene un contador que lo hace especial como circuito secuencial no tiene nada de raro no tiene entrada exacto es un circuito secuencial que Tiene un reloj, eso está en todos los circuitos sincrónicos y tiene solamente salidas, no hay entradas.

Bueno, hoy vamos a empezar a ver una metodología para poder diseñar circuitos secuenciales que tengan entradas, además de salidas y de un reloj. Y para eso vamos a introducir o mejor dicho, vamos a basarnos, esa metodología se va a basar en un modelado de

## 00:05:02 – 00:10:03

las que se denominan máquinas de estado. El modelado de circuitos secuenciales a través de máquinas de estado es una forma de diseñar circuitos secuenciales. Pueden existir otras. O sea, nosotros no decimos que esta sea la única manera de encarar el diseño de un circuito secuencial. Pero es la que vamos a usar en el curso. Por lo cual, primero vamos a estudiar el concepto de máquina de estados, de cómo se especifica una máquina de estados, porque en esa especificación de máquina de estados vamos luego a desarrollar, vamos a, digamos, describir la metodología que vamos a emplear para diseñar los circuitos secuenciales.

Entonces... La idea de la máquina de estados aplicada a un circuito secuencial tiene que ver justamente con lo que el compañero señalaba como característica de estos circuitos. La secuencia de entradas. Dijimos, las salidas de un circuito secuencial dependen no solamente del valor actual de las entradas, sino de la historia, lo que pasó antes. ¿Cuál fue la secuencia de valores de entrada en el tiempo? Y entonces las máquinas de estado lo que nos permiten es de alguna manera abstraernos, abstraer el concepto de esa secuencia de entradas, porque en particular las secuencias de entradas tienen algunos inconvenientes para ser encaradas así tan, digamos, de forma tan directa, porque las secuencias de entrada que yo puedo considerar son infinitas y además de largo infinito.

Porque, bueno, podríamos considerar, hacia el pasado podríamos decir que empezaron cuando se encendió la máquina, pero hacia el futuro, mientras la máquina está encendida, son infinitas. Entonces, manejar los infinitos no es algo tan sencillo. Necesitamos algo que nos permita mover de ese mundo infinito a un mundo finito, un mundo que podamos manejar. Y ahí aparece el concepto de máquinas de estados y, en particular, el concepto de estado. El concepto de estado va a, mejor dicho, busca y logra realizar esa abstracción. O sea, reemplazar las infinitas secuencias por otro concepto, el concepto de estado.

Ahora, a continuación, la vamos a tratar de definir en forma más precisa. en términos formales, pero lo primero que hay que decir es que la palabra está elegida porque se refiere también a la acepción cotidiana que nosotros le damos a la palabra Estado. No nos estamos refiriendo al Estado, digamos, el gobierno de un país, una sociedad, no estamos hablando de Estado-nación, no puede ser, estamos hablando del Estado de las cosas. Cuando uno coloquialmente habla ¿Cómo llegué a este estado? Eso a veces uno se pregunta, por ejemplo, los domingos de madrugada, después de un sábado de noche intenso, y obviamente casi nadie se acuerda de cómo uno llegó a ese estado.

Bueno, pero ese concepto es el mismo que vamos a aplicar, porque en realidad no nos va a importar cómo llegamos a ese estado el domingo mañana, sino que nos va a importar qué hacemos para salir del estado bueno. Y acá va a aplicar exactamente la misma idea. No nos interesa demasiado cómo se llegó a ese estado, sino nos interesa lo que pasa a partir de ahí hacia adelante. En el caso del ejemplo de esa vida cotidiana con nuestras vidas, acá con las máquinas secuenciales o con los circuitos secuenciales. Y entonces, ahora sí, yendo a una definición un poquito más formal, Para aproximarnos al concepto de estado, lo que vamos a establecer entre las distintas e infinitas secuencias que le puedo presentar a una máquina, a un circuito secuencial, vamos a establecer una relación de equivalencias.

Esta relación de equivalencia

## 00:10:05 – 00:15:09

dice que dos secuencias son equivalentes si se cumplen dos condiciones en forma simultánea. Primera condición, que a partir de cierto punto coinciden. O sea, condición 1 coinciden... a partir de cierto punto. Y la segunda condición para la equivalencia es que la salida de la máquina es la misma a partir de ese mismo punto.

Entonces, primera cosa, ya nos vamos dando cuenta que la relación de equivalencia depende de la máquina que estoy trabajando. O sea, no es independiente de la máquina, no es una relación de equivalencia genérica y abstracta, sino que es concreta y específica para cada máquina. La máquina que yo estoy diseñando, que yo estoy analizando, que yo estoy modelando. Y tiene que cumplirse al mismo tiempo que, para que haya equivalencia entre dos secuencias, a partir de cierto valor, de cierto momento, de cierto lugar, son la misma. Coinciden hasta el infinito. Y además, a partir de ese mismo punto, la salida de la máquina es la misma. Entonces, Por ejemplo, 0 1 1 1 0 0 1 1 0 1 0 1 1 0 1 y la 1 0 1 1 1 0 0 1 0 1 0 1 1 0 1 y así siguen todo igual.

Estas dos secuencias a partir de aquí coinciden. Esta es la secuencia A, esta es la secuencia B. Esta es una de las condiciones en que se debe cumplir. La otra condición es que la salida para A Acá sería 0 0 1 1 0 1 0 0 0 1 0 0 0 1 0 y la salida para B que era 1, 0, 1, 0, 1, 1, 1, 0, 0, 1, 0, 0, 0, 1, 0. Para el mismo punto y a partir de ese mismo punto, las salidas de la máquina también coinciden.

Sí. No. No. Tiene que ser el mismo punto. O sea... Bueno, a ver. Está bien. Esas dos... Si vos decís, la salida en realidad coincide a partir de acá, la relación de equivalencia está definida a partir de acá. Esas dos... Porque el punto es parte de la relación de equivalencia. Es parte de definición. O sea...

porque ya vamos a ver a qué está asociado el punto. O sea, al decir a partir de este lugar son iguales y a partir de este lugar en la salida es la misma, el lugar es parte de lo que vamos a definir a continuación, que es dada la relación de equivalencia, que es lo que normalmente uno hace con las relaciones de equivalencia. ¿Para qué? Dividir en clases. O sea, las relaciones de equivalencia me permite clasificar. O sea, dividir en clases de equivalencia. Entonces... una clase de equivalencia va a estar conformada por todas las secuencias

## 00:15:09 – 00:20:11

equivalentes que deben todas, a partir del mismo punto, ser iguales y a partir del mismo punto tener las salidas iguales. Pero notemos que, apuntando un poco a lo que preguntaba recién el compañero de qué pasa si la coincidencia de salidas es más adelante, Una misma secuencia puede pertenecer a distintas clases de equivalencia si concedió puntos distintos a partir de los cuales se cumple la equivalencia. Simplemente que va a ser equivalente a otra y capaz que a otras. Entonces, la clase de equivalencia está asociada a qué? Está asociada a ese punto a partir del cual... coinciden las secuencias de entrada y coinciden las salidas. ¿Se entiende?

O sea, defino la relación de equivalencia considerando un punto a partir del cual se cumplen estas propiedades. A partir de allí separo en clases de equivalencia que la clase de equivalencia claramente va a estar relacionada con ese punto. No es independiente el punto. El punto es a partir del cual se cumplen las propiedades de equivalencia. es parte sustancial de la clasificación. Y como las secuencias son infinitas, puede ser que una secuencia a partir de un cierto punto es equivalente con una y a partir de otro punto es equivalente con otra. O sea, una secuencia infinita dada puede pertenecer a todas las clases de equivalencia, pero a partir de puntos distintos.

¿Se entiende? Bien. Para ustedes, esas clases de equivalencia, ¿qué representan? ¿O qué me permiten abstraer? Esta parte es de un conjunto, sí, está bien. Como toda clasificación, hemos partido el conjunto, pero... Ahí va. No tengo que analizar todas las secuencias. Tengo que analizar solamente las clases de equivalencia de las secuencias. Y en realidad, ¿qué me está abstrayendo esa clase de equivalencia? Me está abstrayendo todo el pasado.

Porque a partir de ahí todo ocurre igual. Y no me importa cómo llegue hasta acá. No me importa si esta fue la secuencia A y esta la B y acá hubo una C distinta, una D distinta y no sé cuántas. Si se cumple a partir de acá, el pasado no me importa. La evolución que hubo en el pasado de las secuencias individuales pertenecientes a la misma clase no me interesa. Entonces me alcanza con analizar la evolución de las clases de secuencias y no de las secuencias. Y si esta relación de equivalencia, en función de la máquina que definí, arroja un conjunto finito de clases de equivalencia, entonces puedo reducir el análisis de algo que es infinito al análisis de algo que es finito.

¿Hasta aquí se entendió? ¿Sí? Las clases de equivalencia, o en realidad a cada clase de equivalencia, se le asocia un estado. Porque como la clase de equivalencia realiza la abstracción de lo que pasó en el pasado y solo le importa de dónde estoy y hacia dónde voy en el futuro, es el equivalente de no me importa cómo llegué hasta acá. Llegué hasta acá. Si vine por aquel camino, por aquel o por aquel, me da lo mismo. Porque ahora, con esta abstracción, yo voy a poder saber cómo va a evolucionar la

## 00:20:11 – 00:25:12

máquina en el futuro. Y eso es lo que mencionábamos hoy como concepto, digamos, intuitivo de estado. Y de ahí que las clases de equivalencia que se definen están relacionadas con los estados. Y por tanto, el requisito que mencionamos hace un rato... Se traduce en que la cantidad de estados sea finita. Y puedo hablar de la cantidad de estados de la máquina, porque como dijimos, la relación de equivalencia que definí depende de cada máquina. No es neutral, no es una cosa que sea independiente. Entonces los estados son, como consecuencia, parte inherente de la máquina.

el conjunto de estados, o sea, el conjunto de clases de equivalencia que van a resultar de la relación de equivalencia definida para la máquina particular que yo estoy pensando, que estoy diseñando o que estoy analizando, va a determinar un cierto conjunto de estados que son específicos de la máquina. Que en definitiva me van a decir o me van a permitir representar, modelar su comportamiento. Las máquinas de estado son en definitiva lo que se llaman autómatas finitos deterministas los AFDs ustedes van a estudiar esto en teoría o en alguna asignatura vinculada a ciencias digamos la teoría de la computación acá nosotros no nos va a preocupar esta parte más teórica pero en definitiva las máquinas de estado corresponde al concepto de autómatas finitos deterministas Determinista en el sentido de que las salidas están determinadas en función de la secuencia histórica de entrada.

Finito, pero lo acabamos de decir, porque tiene un conjunto finito de estados y por tanto va a poder ser construible. Y el automata, bueno, porque es una máquina, en definitiva. Esto... Tiene importancia y ustedes lo van nuevamente a estudiar a fondo en otras asignaturas, pero lo que sí quería comentar, porque tiene cierta relevancia también para nuestra asignatura, es que esto de ser un automata finito determinista está vinculado con la computabilidad de los problemas. O sea, no todo problema es computable, en el sentido de que no todo problema es resoluble por una máquina.

Es algo que hoy por hoy me tienen que creer, pero que ustedes van a estudiar y van a demostrar. Y nosotros vamos a construir máquinas que en definitiva todo el objetivo final de toda esta historia que estamos recorriendo es llegar a construir una computadora o llegar a decir cómo es una computadora, cómo se construye una computadora. Ya haciendo un poco de spoiler del final, les voy avisando que una computadora es un automata finito determinista en definitiva. Y por tanto va a poder resolver un cierto conjunto de problemas que justamente se definen como aquellos que son computables. Para poner un par de ejemplos para que ustedes entiendan la relación de finito y computable, que si bien son relaciones parecidas, no son lo mismo.

Porque nosotros impusimos la restricción de número finito de estados. Eso va a ser para poder construir la máquina. Si nosotros tuviéramos una máquina con un infinito de estados, no podríamos construirla. Y entonces, algo que no es construible y que requiriera una máquina no construible para resolverse, es un problema no resoluble para una máquina. Ese es el concepto.

## 00:25:15 – 00:30:16

Ahora, una máquina con un número finito de estados, una máquina construible, puede manejar, por ejemplo, puede manejar problemas que son de entradas infinitas. O sea, el infinito no es en principio el problema. No asocien de que, ah, bueno, cualquier cosa que es infinito no es computable. No. Es computable siempre y cuando me conduzca una máquina que tiene un número finito de estados. Ejemplo. Hay algunos conocidos que son sencillos de ver cómo son.

Por ejemplo, el problema de generar la siguiente secuencia de salidas. Salidas. Que es 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1 y así. Para ustedes, ese problema, o sea, ¿puedo construir una máquina que haga eso? O sea, si esa secuencia es una secuencia infinita, definida por n ceros seguido de un 1, y acá va n más 1 seguido de un 1, y con n es genérico, ese problema no se puede, yo no puedo construir una máquina que haga eso.

La puedo hacer con la restricción que dijo el compañero, que es hasta cierto punto. Pero no puedo hacer una máquina genética que haga eso. O sea, el problema de generación de esa secuencia no es resoluble. Ahí tenemos un ejemplo de una... Secuencia infinita que no puedo generar. Y esta... 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1 y así. ¿Puedo construir una máquina que haga secuencia infinita? Sí, porque repite el mismo 4.

Exacto. Porque siempre hago lo mismo. Llevado fácilmente pensando ahora en términos de estados. Vamos a empezar por la de abajo que es la fácil de hacer. ¿Qué tendría que acordarme yo? Generé un cero. Ahora genero un uno. Luego tengo que generar dos ceros. Luego tengo que generar un cero.

Y ahora tengo que generar un cero que es volver al principio. Ya está. Vuelve al principio. Terminó. Me tengo que acordar básicamente de cuatro cosas. No mucho más que eso. En realidad son cinco. Si consideramos cada salida. Podría aplicar la misma técnica acá. Y bueno, me tendría que acordar que aquí puse n ceros, pongo un 1 y ahora tengo que poner n más 1 ceros y la siguiente tendría que poner n más 2 ceros y la siguiente tendría

## 00:30:16 – 00:35:17

que poner n más 3 y así n más m. Me tendría que acordar de un número infinito de ceros. O sea, pensándolo en de qué me tengo que acordar, digamos, que tengo que llevar la cuenta. Tengo que llevar la cuenta de cuántos ceros puse antes. Y ese número de ceros que puse antes crece indefinidamente, no tengo un top. Y claramente yo no puedo contar hasta el infinito. No puedo, no tengo forma de contar hasta el infinito. Matemáticamente yo puedo representar el infinito y mentalmente lo puedo representar, pero el infinito no es un número. En sí mismo, ¿no? O sea, no lo puedo guardar en algún lado, no lo puedo escribir en ningún lado.

¿Se entiende? Entonces, lo que vamos a hacer son máquinas que puedan construir o puedan resolver este tipo de problemas. Nunca van a poder resolver este otro tipo de problemas. ¿Ok? Porque estos son problemas que son resolubles, los de abajo, por autómatas finitos deterministas. Que es, en definitiva, las máquinas de estado terminan siendo eso. Como les dije, la parte más formal y más teórica de todo este tema de computabilidad, lo van a ver, si ya no lo vieron, lo van a ver en alguna asignatura de teoría próximamente. ¿Se entendió esto?

¿Se entendió el concepto de estado? Las clases de equivalencia y asociar el estado a cada clase de equivalencia que se obtiene a partir de aplicar la relación de equivalencia a las secuencias infinitas de entrada a una máquina. ¿Sí? ¿Preguntas? Bien. Dentro de las máquinas de estado... se consideran dos clases de máquinas de estado. Están las llamadas máquinas o máquina de Millie y la máquina de Moore.

La máquina de Millie define o especifica una máquina de estados a través de dos funciones que son la salida y es una función de la entrada x y el estado y e' es una función de la entrada y el estado, e' es el siguiente estado. Si quieren verlo de otra forma, Para especificar una máquina de estados, la máquina de Millie hace dos tablas, que son básicamente equivalentes a estas dos funciones.

Una se llama tabla de salida. También se denomina tabla de transferencia o función de transferencia. y la otra es la tabla de transiciones. ¿Por qué tenemos estas dos tablas? Estas dos tablas me van a alcanzar para especificar o para definir, modelar una cierta máquina de estados. En este caso, usando el concepto de máquina de mili. Porque en definitiva, como yo abstraje toda la historia pasada en el estado, lo que me va a interesar saber es, dado una cierta entrada que se presenta estando en un cierto estado,

## 00:35:18 – 00:40:19

me va a interesar saber a qué estado siguiente voy a pasar, o sea, cuál va a ser a la siguiente clase de equivalencia que va a pertenecer todas las secuencias que pertenecen a esta clase de equivalencia cuando se muevan mediante un 0 o mediante un 1, que son las únicas dos posibles valores si tengo una sola entrada, si tengo un bit. Si tengo n bits de entrada se da la combinación 2 a la n posibles estados destino distintos para esa entrada, para esa combinación de entradas. Y lo otro que me va a interesar saber es cuál va a ser la salida de la máquina, porque dijimos la salida va a ser ahí misma y como abstraje En la clase de equivalencia y la salida pasa a depender solamente de la clase de equivalencia.

Yo me voy moviendo en clase de equivalencia, que básicamente es moverme en el punto a partir del cual son equivalentes, y voy generando distintas salidas en función de las clases de equivalencia que voy recorriendo. Entonces, con esas dos funciones, esas dos tablas, voy a poder describir completamente el funcionamiento de la máquina. Una tabla que me va a decir cuál es la salida y una tabla que me va a decir cuál es el próximo estado. La tabla que me define cuál es la salida se llama tabla de salidas o tabla de transferencia o función de salida o función de transferencia, como quieran. Se especifica como tabla o se especifica como función. Y la que me dice a qué estado voy, cuál es el siguiente estado, es la tabla o función de transición, transiciones.

Cómo hago la transición de un estado a otro. Las máquinas de Millie, sus tablas de salidas, o si quieren, las salidas dependen de la entrada y el estado, y las transiciones también dependen de las entradas y el estado, mientras que la máquina de Moore... La salida solamente depende del estado y la tabla de transiciones es la que depende de ambos. O sea, en las máquinas de Moore, la diferencia con las máquinas de Milley radica en que La de Moore, la función de salida no tiene como en consideración la entrada. La función de salida está definida solamente por el estado. En ambas, la transición, que parece lógico, depende de la entrada y del estado.

Bien. ¿Hasta qué hora se entendió más o menos? ¿Sí? Bueno, una herramienta que es muy útil para especificar estas funciones, estas tablas de salida y de transiciones, o de transferencia y transiciones, son los denominados diagramas de estado. los diagramas de estado son una representación gráfica a través de un grafo de la máquina de estados y entonces en estos grafos voy a usar los círculos para representar los estados y los arcos de flecha con flecha para representar las transiciones.

Y luego las transiciones van a tener asociado para las máquinas de Millie,

## 00:40:19 – 00:45:17

para Millie, van a tener asociado las entradas que provocan la transición y las salidas que genera esa transición. Las de Moore van a tener asociado las salidas al estado. O sea, van a estar en ese estado. Y acá en las Moore van a estar solamente las entradas. Si quieren, para tenerlo completo, acá es Moore. O sea, asociado a las flechas...

de transiciones, en las máquinas de Milley voy a tener que colocar el valor de las entradas que provoca la transición y el valor de las salidas que se generan. En las máquinas de Moore, en las transiciones, es decir, en las flechas, va solamente a las entradas y las salidas están asociadas a los círculos, a los estados. De ahí por qué se desprende de la definición misma de cada uno de los tipos de máquinas. Veamos con un ejemplo cómo usamos un diagrama de estados para representar una máquina de estados. Primero, y antes de continuar, una aclaración.

En el curso siempre vamos a usar máquinas de mili. O sea, no nos van a preocupar máquinas de Moore. Aún en aquellos casos donde una máquina de Moore parezca ser la máquina más apropiada para encarar un problema particular que planteemos, nosotros siempre vamos a considerar máquinas de 1000. Segunda consideración. ¿Se acuerdan que estamos trabajando siempre con circuitos secuenciales sincrónicos? La definición de máquina de Millie o máquina de Moore son independientes de si son sincrónicas o no.

Pero nosotros vamos a trabajar siempre con máquinas sincrónicas. Con lo cual, lo que sucede en particular con las máquinas de Millie es que las salidas son solamente válidas en la transición en el flanco ascendente del reloj. Que es cuando se muestran los valores de entradas. ¿Se acuerdan que en los circuitos sincrónicos las variables en general pueden tener variaciones en función de los retratos de propagación y todo lo demás? Bueno, por eso es que se dice que se establece un reloj, que se establece un flanco de reloj para sincronizar y por lo tanto todas las variables que se consideren son solamente válidas en los flancos de reloj. En las máquinas de Moore, como la salida depende del estado y el estado, vamos a ver dentro de un rato, se almacena en FIFLOPS, como que la salida es estable en todo el ciclo del reloj, porque está almacenado en el FIFLOPS.

Eso podría permitir aplicarlo, o mejor dicho, ser, como decirles, más apropiado para ciertos problemas que vamos a plantear. Pero a nosotros no nos va a preocupar eso. vamos a considerar siempre máquinas de mili y en todo caso imaginarnos, pero no es serlo, pero imaginarnos que si precisamos que queden fijas las salidas en todo el ciclo reloj, lacheamos en un free flop adicional las salidas y listo. Y quedan fijas en un free flop tipo D. O sea, nos va a preocupar el problema de que La máquina de Milley implica que la salida solamente es válida en el franco ascendente del reloj. Nos despreocupamos del tema ese. ¿Ok?

Bien. Entonces, hagamos un ejemplo. Y vamos a hacer ese ejemplo. Vamos a construir... Vamos a hacer el revés. Vamos a construir la máquina que reconoce

## 00:45:19 – 00:50:23

esta secuencia. No voy a generarla, la voy a reconocer. Voy a determinar si esa secuencia vino o no. O sea, voy a construir una máquina cuya salida va a ser cero, false, hasta que detecte que llegó la secuencia 0 1 0 0 1. Y ahí, cuando detecta que vino el 1, el último 1 de esa secuencia, o sea, el último de los 5 bits, los 5 valores de entrada, ahí va a dar un 1 en la salida diciendo true, reconocí la secuencia. Ok. Bueno, entonces. Arranquemos con un estado, siempre, ¿no? Arrancamos con un estado.

Ese primer estado que voy a considerar en mi análisis, ¿cuál sería ese primer estado? Es como un estado inicial, es como que todavía no arrancó la secuencia, si todavía la secuencia no arrancó, ¿qué es lo que yo estoy haciendo en verdad? ¿Qué estoy esperando que pase? ¿Qué estoy esperando que pase? ¿Cuál entrada? El cero. Estoy esperando un cero. Entonces voy a ponerle espero cero.

Le pongo el nombre espero cero al estado. Nadie me dijo que no puede usar nombres. Así que voy a usar el nombre. Bien mnemotécnico. El estado se llama espero cero. Bien. Bien. ¿Qué pasa si estando en el estado espero cero, que es decir, estoy esperando que llegue un cero, llega un uno? Y me quedo ahí. Entonces voy a tener una transición que va del estado espero cero al propio estado espero cero.

Esa transición va a ocurrir cuando la entrada es uno. ¿Y qué salida tengo que dar? Cero. Tengo que dar un false, un falso, porque todavía la secuencia ni empezó. O sea, claramente no está la secuencia todavía. Perfecto. Bien, ¿qué pasa si estando en el estado de despedo cero, llega un cero? Tengo que pasar a un estado distinto, porque ahora ya llegó el primer cero de la secuencia. Con lo cual, estoy despegando otra cosa. Estoy despegando que llegue un uno.

Lo que pasa es que ahora le cambio el nombre porque después se va a complicar, porque siempre va a ser 0 por un 1. Y entonces voy a ponerle, llegó el 0. Perfecto. Y acá estoy con 0. ¿Y cuál sería la salida? 0. Todavía la secuencia no se completó. Fíjense entonces, acá tenemos distintos elementos del diagrama de estado. Tengo los estados con su nombre, representados por círculos, las transiciones de estados entre un estado y otro o de un estado a sí mismo, asociados a la entrada que provoca esa transición y asociado a la salida que se da en esa transición.

Y como analicé, y bueno analicé, me paré en ese determinado estado y dije ¿qué pasa si llega uno de los valores posibles? ¿Qué pasa si llega el otro de los valores posibles? Si tuviera más entradas, si fueran por ejemplo dos variables booleanas de entrada, tendría cuatro casos posibles 00, 01, 10, 11 y tendría que analizar las cuatro combinaciones posibles de valores de entradas para determinar qué pasaría en cada caso. Esto que estoy haciendo acá para una entrada de un solo bit se puede fácilmente extender a entradas de más bits, de n bits en general. Entonces el análisis es tratar en forma exhaustiva todas las combinaciones posibles de entradas que se pueden dar en un cierto estado y determinar a qué estado se pasa el siguiente tabla o función de transiciones y cuál es la salida que tengo que dar en ese caso, tabla de salida o función de transferencia.

## 00:50:23 – 00:55:24

¿Ok? Hagamos lo mismo con el estado llegó cero. Bien. ¿Qué pasa si llegó cero? Bueno, si llega cero de vuelta, ¿qué sucede? Bien, vuelvo al principio. Ahí las dos respuestas que ustedes dan, vuelvo al principio o me quedo esperando, son las dos en principio correctas. O sea, porque en realidad nadie me dijo que si no llegó, a partir de un cero que vino, si no llegó el uno enseguida, ese cero que vino no puede ser el comienzo de una nueva secuencia válida.

Podría serlo. O capaz que mi definición de la máquina es, a partir de que yo la aprendo, si cualquier cosa que falle tiene que volver al principio y empezar a buscar el primer cero de vuelta. O sea que me como, entre comillas, ese cero que vino mal, no lo considero válido y listo. No sé, tomamos cualquiera. Agarremos y aceptemos que ese cero puede ser el inicio de una nueva secuencia válida. Y si viene un 1, Paso a otro estado que es el llegó 01.

Bien. Esto ocurre si viene el 1 y la salida sigue siendo 0 todavía. ¿Cómo seguimos? Bien, estando en llegó 01... También de vuelta, puede ser que llegue un 0 o que llegue un 1. Lo que estoy esperando que llegue realmente es un 0. Entonces vamos a analizar primero el caso en que llegó efectivamente 0 1 0 y me voy de aquí para acá con 0 y 0 de salida porque todavía la secuencia no está reconocida. Y si viene un 1, ahora sí vuelvo al inicio, como dice el compañero, porque no. Digamos, ese 1, yo dije que la secuencia de Kioro con C empieza en 0.

No empieza en 1. Con lo cual ese 1 no es nada. Ese 1 es inválido e invalida lo que estoy haciendo. Perfecto. Si llegó un 1 acá, vuelvo al inicio y doy salida C. Bien, estando en llegó 0 1 0 puede suceder que venga un otro 0. En ese caso ¿qué va a suceder? Voy a avanzar a un nuevo estado que es llegó 0 1 0 0 y esto es así con 0 y sigue siendo 0.

Y en caso que venga un 1 estando en 0, 1, 0 ¿qué sucede? También vuelvo al inicio porque eso es una secuencia no válida y tampoco puede ser el inicio de una válida. Con lo cual voy al inicio. Ya completé el análisis de llegó 0, 1, 0. Ahora tengo que ir a analizar el estado llegó 0, 1, 0, 0. Y ahí supongamos que llegó un 0. Yo estoy esperando que llegue un 1, pero llegó un 0. ¿Qué hago? Ahí va. Nosotros dijimos, para ser coherentes con la definición que tomamos en el primer caso, Aceptamos que un 0 sea parte de la nueva secuencia válida.

Con lo cual, si llega un 0, voy para ahí. Con salida 0 porque la secuencia es inválida. Y si llega un 1, ¿qué hago?

## 00:55:24 – 01:00:30

Termina. ¿Qué es terminar? Terminar. Vuelvo al principio porque en realidad yo quiero una máquina que me reconozca la secuencia en forma infinita. O sea, siempre que aparezca la quiero reconocer. No es la quiero reconocer una vez. Quizás faltó especificar en forma explícita eso, pero salvo que se diga explícitamente que quiero hacerlo una única vez, una sola vez, siempre voy a intentar Construir máquinas que sean cíclicas, o sea, hagan siempre lo mismo eternamente. Por lo cual, ¿dónde tengo que ir y qué valores tengo que poner en la salida?

Voy al estado inicial que se llamaba espero cero. Y ahora es uno y doy uno en la salida porque reconocí la secuencia. Esto es un problema típico de máquinas de estados que se denomina, una máquina típica de máquinas de estado, o si quieren una máquina de estado típica, que se denomina reconocedor de secuencia. Porque el objetivo que tiene es reconocer una secuencia dada en una secuencia infinita de entradas, ¿no? Un cierto patrón. ¿Ok? Y es una característica... De todo reconocer la secuencia, ¿cuántos estados preciso para reconocer una secuencia?

La misma cantidad que los bits del largo de la secuencia, los bits que tiene la secuencia. Fíjense en que la secuencia que quise reconocer en este caso tenía 5 bits. valores definidos 0 1 0 0 1 y precisé 5 estados. Eso no es casual, es porque en definitiva para reconocer una secuencia yo tengo que acordarme de qué parte de la secuencia vino antes. Y eso es hasta que venga el último bit y tengo que tener un estado para que me quede esperando el primero de la secuencia. Entonces siempre tengo la misma cantidad de estados que de bits a reconocer en la secuencia.

No, a ver, eso es una definición de semántica de la máquina. El compañero preguntó si todas las máquinas reconocidas de secuencias tienen la característica que pusimos acá, que no vuelven al principio cuando encuentran una secuencia inválida. Esa es una definición. Podríamos haber definido que sí, que volviera al principio porque entendíamos que cualquier apartamiento de la secuencia que estoy buscando significa borrar y empezar de vuelta. Aquí tomamos una definición un poco más laxa, que significa que se acepta que el bit que invalida una secuencia previa sea el comienzo de una nueva secuencia potencialmente válida. Con lo cual, no vuelvo al principio, sino que vuelvo al lugar donde eso, digamos, se da.

¿Se entiende? ¿Sí? Bien, ¿algunas preguntas de cómo se construye esto? Sí. No. No tiene por qué. A ver, acá se dio que justo, digamos, el bit, el valor que te define que llegó es distinto del inicial. Si acá fuera, por ejemplo, un 0, ¿no? Yo podría volver al segundo estado con salida 1. ¿No? O sea, eso depende de cada máquina y no hay una regla general para eso, ¿no?

Bien.

## 01:00:30 – 01:05:29

Sí, claro. A ver. Esta es máquina de Millie. En la máquina de Millie la salida es vale 1 en el flanco de reloj. Cuando hace la transición. ¿Ok? Y solamente ahí. ¿Por qué? Porque normalmente estamos en circuitos sincrónicos y en circuitos sincrónicos aseguran la validez de las variables solamente en el momento del flanco. Las máquinas de Moore, como dependen del estado de implementación, después vamos a ver, ahora no más, que vamos a usar free flop para eso, el free flop mantiene la salida durante todo el ciclo.

Con lo cual, si la función de salida está hecha solamente sobre el estado... No cambia durante todo el ciclo del reloj. Pero eso, como dijimos hoy, no nos preocupa. Nos olvidamos. Esto es así. Tengan en cuenta que acá hicimos una máquina de mili. Esto es una máquina de mili, una máquina de Moore. Una máquina de Moore se diseña un poquito distinto, ¿no? Porque en la máquina de Moore uno tiene que pensar la salida, ¿no?

Porque el estado hace función de la salida, para la salida hace función del estado. Entonces, no podría ir con 1 al mismo estado y en este estado tener una salida 0 y una salida 1. No, no podría, tendría que pensarlo distinto. ¿Ok? ¿Ok? Pero nuevamente, no se complican las máquinas de Moore. Nosotros en el curso máquinas de Milley y listo y otra cosa. No, nos olvidamos de eso. Bueno.

Podría haberlo usado. Ustedes me dicen después igual. Los uso como banco de memoria. Entonces... dijimos que los circuitos secuenciales nosotros vamos a diseñarlos como máquinas de estado y por tanto vamos a pensar cómo implementamos esa máquina de estado y dijimos vamos a usar máquinas de mili y entonces la máquina de mili acabamos de definir que establece que la salida es una función de la entrada y el estado y que E', siendo E' el siguiente estado, es una función también de la entrada y el estado.

Si lo llevamos a un modelo de máquina de mili sincrónica, donde entramos a tallar el reloj del sistema que sincroniza y los pedidos de reloj, podríamos decir que la salida de instante N... es igual a una función de la entrada en instante n y el estado en instante n, y que el estado en n más 1 es una función de la entrada en instante n y el estado en instante n. Si nosotros representamos esto como un diagrama de bloques tendríamos una caja negra que es la G que me da la Y a partir de la X

## 01:05:32 – 01:10:30

y a partir del estado y tendríamos una caja negra H que me da el estado N más 1 a partir del mismo estado N y la misma entrada x. Ahora bien, para completar esto yo necesito algo más, porque yo tengo, tengo el estado siguiente calculado en función del estado actual, pero el estado siguiente, o sea, es el instante n más 1.

¿Cómo hago para cuando llegue n más 1 saber cuánto es el estado que se convirtió ahora en el actual para poder de vuelta aplicar las funciones? ¿Qué necesito hacer con n más 1? Necesito memorizarlo, almacenarlo. Y por tanto, aquí necesito un bloque de memoria que me guarde el en más 1 para convertirlo en el EN en la próxima vez. Y ahora pensando en términos de circuitos. ¿Qué tipo de circuito Me genera una cierta salida en función de dos ciertas entradas en un cierto instante del tiempo n. ¿Eh? Flip flop jk.

¿Le te parece? A ver. A ver. Esto que está acá. IN igual G de XN EN. ¿Qué es esto que está acá? Es una función booleana. Que me dice una salida ahora en función de entradas ahora. Ningún problema. El tiempo no está en ningún lado. Está todo bárbaro. Entonces lo hago a través de un circuito combinatorio.

O sea que esto que está acá. Es un circuito combinatorio. La función H, que me define el nuevo estado, en función del estado actual y la entrada actual, tiene la dificultad que lo que tengo a la izquierda es lo mismo que tengo en parte a la derecha, pero en un instante de tiempo posterior. Es un problema porque yo no tengo fácilmente forma de determinar algo a futuro en función de algo actual. Pero ese mismo problema ya lo tuvimos en un momento. Por ejemplo, cuando diseñamos los circuitos contadores, Nos enfrentamos a la misma situación.

Nosotros teníamos los valores de Q en N más 1, o sea, los que queríamos llegar en función de los que teníamos ahora. ¿Y qué hicimos para poder vincular esas variables que son la misma en momentos del tiempo distintos? ¿Qué usamos? Usamos FIFLOPS. en particular usamos el flip-flop tipo D. Con lo cual yo voy a poner flip-flops. Puedo usar D, puedo usar MJK, lo mismo, no importa. Y esto, H, ¿qué pasa a ser? Pasa a ser un circuito combinatorio también.

## 01:10:38 – 01:15:44

que en realidad no me da el EN más 1, sino que me da los valores de D, las entradas de afiflops, que necesito ahora para que guarden el próximo estado. ¿No? Para que las salidas queden como el próximo estado. Entonces, en definitiva, Las máquinas de Mili se pueden implementar mediante Free Flops para almacenar el estado y circuitos combinatorios para implementar las funciones de salida y transiciones.

O sea, la G y la H que estamos colocando aquí, en este diagrama de bloques. Si yo pongo flip-flops, guardo el estado en los flip-flops. Que es donde preciso memoria, donde interviene el tiempo. n más 1 y n. Y después las funciones g y h las implemento a través de circuitos combinatorios. Y son funciones booleanas. Que van a determinar no el estado siguiente, sino lo que tengo que colocar a la entrada de FIFLOC para obtener el estado siguiente. El mismo truco que usamos para los contadores. Entonces... Esto me va a permitir crear una metodología de diseño de circuitos secuenciales basados en máquinas de estado.

Nosotros la denominamos la metodología del curso. Cuando ustedes en un programa de examen lean la letra, deberá utilizarse la metodología del curso Quiere decir que tienen que seguir la metodología que vamos a describir a continuación. Punto por punto. Y hasta vamos a aclarar qué se pueden saltear y qué no. ¿Ok? Hay otra, sí. Como dije hoy, hacer diseño de circuitos secuenciales por máquina de estado no es la única forma de diseñar. Hay otras formas.

Y cuando vas a una máquina de estado, como que caes en esto. O sea, capaz que podés hacer una variante, pero más o menos vas por acá, porque el primer paso de la metodología es especificar la máquina mediante una máquina de estados a través de su diagrama de estados. El primer paso del método es hacer el diagrama de estado de la máquina. Ustedes en las notas del curso van a leer que este paso es opcional. Mentira. Están mal las notas. Este paso no es opcional. ¿Y por qué no es opcional? En realidad es un consejo que es opcional.

Lo que tienen de bueno siempre los métodos gráficos es que son métodos que tienden a reducir los errores que uno comete al especificar cosas. ¿Por qué? Porque la visualización gráfica en general permite detectar situaciones que es más difícil en otras formas de expresión. Porque este diagrama de estados, en realidad, si ustedes lo piensan, es equivalente al segundo punto que es hacer la llamada tabla de estados. la tabla de estados es una tabla que para cada estado con su nombre y cada combinación de entradas me dice cuál es el

## 01:15:44 – 01:20:45

próximo estado y me dice cuál es la salida es una tabla que tiene todos los estados para cada estado tiene todas combinaciones posibles de entrada y para cada combinación de estado y entrada combinación de entradas me dice el próximo estado y me dice la salida. Hacer un dibujo, un flujo, un grafo o hacer una tabla es lo mismo. O sea, desde el punto de vista formal de especificación se puede usar cualquiera de los dos. Lo que nosotros decimos es que es más fácil cometer errores en la tabla que comete errores en hacer el diagrama.

O sea, es más fácil equivocarse. ¿Por qué? ¿Qué pasa? Cuando uno hace análisis con el diagrama, fácilmente detecta las cosas estas. Ah, voy al principio o voy al que estaba antes porque es lo mismo, porque yo dije que no sé qué. Si lo pongo en tabla, me empieza a perder... y especialmente cuando tengo, no sé, siete, ocho estados, ya no sé ni dónde estoy, en qué fila estoy, entonces me confundo. Si veo el dibujo, ah, no, acá no, esta transición que hice acá, en realidad tendría que haberla hecho para acá. Entonces, es un camino más seguro para no cometer errores.

Y se los aconsejamos fuertemente a tal punto que es obligatorio y listo. Se acabó. Chao. Pero bueno. Lo que viene a continuación, que es los siguientes pasos para llegar a construir el circuito, van a ser tabulares. Porque si pensamos en construir circuitos, ¿en qué estamos pensando en particular? Ustedes para construir un circuito combinatorio, ¿qué precisan? La tabla de verdad. O sea, precisan tablas. Entonces, bueno, ahora a partir del punto 2 de metodología, voy a empezar a...

Tratar de aproximarme a las tablas de verdad. O sea, llegar a algo que pueda llegar a un circuito, que pueda implementarlo. Entonces, el punto 2 es pasar del grama de estados a la tabla de estados, que es absolutamente equivalente. Simplemente hacerlo prolijito. Para cada estado que yo considere, poner la tabla, poner la combinación de entradas, hacia dónde fui, a salidas, todo baroro, tabulo y listo. El siguiente paso... es codificar estados, entradas y salidas.

Y acá, a ver, el ejemplo que hicimos recién, nosotros a los estados les pusimos nombre y la entrada como era un 0, un 1, no le pusimos un nombre, o sea, ni una etiqueta. Dijimos 0 y 1 y listo, y la salida, de hecho, ya la codificamos porque dijimos falso o verdadero y ya pusimos 0, 1. Pero ese trabajo hay que hacerlo en forma explícita porque yo podría haber hecho el diagrama de estado todo con letras, todo con viene un cero, viene un uno, ill, false, doy como salía false, falso, o doy como salía verdadero. O de hecho es eso. En el paso tres de metodología, yo tengo que codificar, ¿por qué?

Bueno, porque voy a construir circuitos, voy a construir circuitos que se basan en ceros y unos y por tanto necesito tener códigos binarios que me representen esos objetos. ¿Qué son cuáles? Los estados, todos los que tengo. Las entradas. Cuando tengo un bit de entrada, parece bastante obvio el sistema de codificación. Cuando tengo múltiples, o sea, tengo muchos valores de variedades posibles, capaz que se me complique un poco, pero siempre es elegir la mínima cantidad de bits que necesito para poder representar, para poder codificar todas las posibles entradas que tengo y lo mismo para hacer con todas las posibles salidas que tengo.

Entonces. Hecho eso, de alguna forma.

## 01:20:47 – 01:25:24

Queda determinado. Podríamos llamarlo el paso 4, a ver si lo pusimos así separado o no. Sí. El paso 4, que es un resultado directo de lo que hice en el paso 3 con los estados, es determino número de feedflops. ¿Y el número de feedflops cuál va a ser? ¿Cuál piensan ustedes que es el número de feedflops que yo voy a utilizar en la máquina?

¿De dónde se desprende el número de feedflops? ¿La cantidad de? Efectivamente. La cantidad de bits que necesite para codificar todos los estados posibles que me llevó a definir la máquina que estoy construyendo. que normalmente aquí vamos a considerar sistemas de codificación mínimos. O sea, voy a usar la mínima cantidad de bits, no quiero ni redundancia ni nada. Mínima cantidad de bits. Por ejemplo, el ejemplo que vimos hace un rato, teníamos ¿cuántos estados? Cinco estados, ¿no? Si tengo cinco estados, ¿cuántos bits preciso para codificar cinco estados? ¿5?

3 bits. ¿No? Es porque va de 000, 001, 010, 011, 100 y 101. Lo más normal, ¿no? Perdón, de 0 a 4. El último 0 es 100. ¿OK? Bien. El paso 5 es transformar la tabla de estados en lo que llamamos tabla de transiciones y salidas.

Esto básicamente es tomar la tabla de estados y reemplazar los nombres, las etiquetas que usé para los estados, para las entradas y para las salidas, por la codificación binaria que corresponde. Es eso. La tabla de transiciones y salidas no es nada más que la transformación de la tabla de estados utilizando la codificación que elegí para los estados, las entradas y las salidas. El tema es que esa tabla de transiciones de estados va a seguir hablando de próximo estado. Va a tener unas variables que son básicamente donde se almacena el valor del estado y el estado está almacenado en un free flop, con lo cual van a ser en definitiva las salidas del free flop.

van a estar en el instante n y también en el instante n más 1. Yo necesito tablas de verdad. Las tablas de verdad no pueden estar en instantes del tiempo distintos. ¿Qué tengo que hacer que ya hicimos en el caso del contador? ¿Cómo puedo pasar de tablas que están vinculando variables, la misma variable en distintos momentos del tiempo, que en este caso son salidas de un flip-flop, ¿cómo puedo hacer para pasar a tablas que estén las variables en el mismo instante de tiempo? Utilizo la ecuación de los flip-flops. Entonces, el paso 6...

## 01:26:01 – 01:31:00

Lo otro que va a pasar aquí, que se puede hacer en este mismo paso, porque si yo utilizo las ecuaciones de FIFLOPS para llevar al mismo instante de tiempo, voy a convertir la tabla de transiciones y salidas en algo bastante parecido a las tablas de verdad que preciso. ¿Pero qué puede pasar que de hecho ya nos pasó cuando hicimos el contador aquel? ¿Qué nos pasó? Bien, si me cuidé la codificación de los estados, y acá lo puedo ya, la tabla de transición y salidas, hacerla ya ordenada. Pero lo que sí va a pasar potencialmente es que me queden algunas combinaciones de entrada o algunas combinaciones... de codificación de estados o de codificación de entradas que no se den.

O sea que si tengo cinco estados y uso tres bits para representar, va a haber tres combinaciones de ceros y unos que codifican el estado que no van a representar estados reales. Y algo parecido me podría parecer con las entradas. En el ejemplo que vimos hasta ahora no se da porque hay una solo bit. No hay chance. Pero después vamos a ver ejemplos donde se puede dar eso. Y entonces aquí lo que tengo que hacer es completar con estados o entradas inexistentes.

Una cosa importante aquí de señalar es que el concepto de entrada inexistente se puede dar por dos motivos. Uno es porque tengo, por ejemplo, tres valores posibles de entrada y usé dos bits para codificar los tres valores posibles de entrada, con lo cual hay una combinación del código binario que no se usa. Pero también puede pasarme que por ciertas restricciones físicas o lógicas de la máquina que estoy construyendo, una combinación, un código no se pueda dar en un cierto estado y sí se puede dar en otros estados. Esos también se consiguen inexistentes porque no van a estar en la tabla de estados y como no van a estar en la tabla de estados porque no son físicamente posibles, no van a estar en la tabla de transiciones, pero sí tienen que estar cuando transforme eso en las tablas de verdad.

Todo esto lleva a tener las tablas de verdad. Y el objetivo de tener las tablas de verdad ¿Cuál es? Parece bastante evidente. Hacer diagrama de Carnot para encontrar expresiones mínimas. Entonces ahora minimizo por Carnot y tengo expresiones mínimas. Y el último punto de la metodología, ¿cuál es? Dibujar el circuito. Si tienen soldado y estaño, la pueden también ya implementar. También se puede hacer en protoboard sin necesidad de tener que soldar nada.

Sí. A ver. Por ejemplo.

## 01:31:06 – 01:36:07

Suponete que estás... No sé, a ver, haciendo el control de un lavarropas. Que estás haciendo un programa para manejar la válvula de entrada de agua y que gire el motor y todo lo demás en función de lo que eligió la persona, ¿no? Y decís, bueno, por ejemplo, tengo un sensor de temperatura para saber si el agua llegó a una temperatura adecuada. Bien, hasta que yo no prenda el calefactor, la temperatura en realidad no me importa cuánto vale porque no tiene sentido. O sea, cuando estoy entrando el agua y antes que haya llenado el tanque de la lavarropa para empezar a calentar el agua, No tiene sentido que yo me pregunte la temperatura del agua, ¿para qué la quiero?

Me es indiferente. ¿Entiende? Entonces, en ese caso vas a tener entradas que van a estar en la combinación de códigos posibles que van a valer en un cierto momento, sí, o sea, en algún momento te va a importar la entrada temperatura, pero acá no te va a importar. Te va a dar lo mismo para cualquier valor de entrada de temperatura. Entonces, en realidad, más que inexistente es indiferente. Capaz. Capaz que el término me equivoco. Inexistente capaz es medio extremista como concepto para el ejemplo de entradas.

Son entradas o indiferentes o que no se pueden dar. Además de las que por codificación no existen. ¿Sí? ¿Más preguntas? ¿Se entendió? Bueno, vamos a intentar aplicar esta metodología que acabamos de... Ah, perdón. Faltaba decirles que de todo esto se puede saltear. La tabla que se pueden saltear o el paso que se pueden saltear es el 5. El 5, o sea, es relativamente sencillo pasar de la tabla de estados a las tablas de verdad. En particular, cuando usamos Free Flops tipo D. Cuando usamos Free Flop JK, yo le sugiero no saltearse el paso 5 de esta metodología.

O sea, no saltearse la construcción de la tabla de transiciones y salidas. ¿Por qué? Porque imaginarse cómo se codifica y cómo logro que esa codificación funcione con el fisiótipo JK para pasar al siguiente estado, las dos cosas mentalmente no es fácil. Con el fisiótipo D es un boleto, porque básicamente lo que uno tiene que pensar es que el D tiene que valer el Q. O sea, el D es el Q de más uno, o sea que pongo el código binario del estado que quiero ir y ya es el D. Pero en el JK eso no, porque yo tengo dos entradas JK que van a ser combinaciones de 0, 1 y X. Y pensar las dos cosas, qué combinación de 0, 1 y X en cada J y K me lleva al valor que quiero, depende del valor en que vengo.

Entonces tengo que pensar de dónde vengo, a dónde voy y qué voy a usar Para mí ya son demasiadas cosas para hacerlo mental. Se puede, pero la probabilidad que le erren sube fuertemente. Entonces, mi consejo, ustedes lo toman o lo dejan, porque lo que sí siempre aceptamos es que te podés saltear el paso 5, eso es una regla. Pero mi consejo es que no lo hagan si están trabajando o si les pedimos que trabajen con Fishlops JK. ¿Se entiende? ¿Sí? Bueno, tratemos de aplicar esta metodología, estaba diciendo, al ejemplo que vimos recién.

No voy a repetir el diagrama de estados porque ya lo hicimos. Si ustedes lo tienen por ahí seguramente dibujado. Vamos a arrancar en el punto 2 entonces.

## 01:36:07 – 01:40:49

Ya suponemos que el diagrama de estados es esa máquina que hicimos, ese diagrama con 5 estados. Se reconoce de secuencia 0 1 0 0 1. Y entonces ahora voy a armar la tabla de estados. Paso 2. Tabla de estados. Entonces, estado actual, entrada, próximo estado, salida. Estado actual dijimos espero 0.

Las entradas posibles son 0 o 1. Para entrada 0 el próximo estado es llegó 0. Y la salida es cero. Para la entrada uno dijimos que nos quedábamos en el mismo estado, ¿verdad? Esperando. Espero cero. Con salida cero. Ahora paso al estado llegó el cero. Nuevamente voy a tener la entrada en cero, la entrada en uno. Para la entrada en cero, ¿qué estaba esperando en este momento?

Llegó el cero y estaba esperando que llegara el uno, ¿no? Llegaba el primer uno. Por lo tanto, si llega un cero, dijimos que adoptábamos el criterio de quedarnos en el mismo lugar porque asumíamos que ese cero podía ser el comienzo de una nueva secuencia. Entonces quedó y llegó cero. Con salida cero. Si viene el 1, voy al estado llegó 01 con salida C. El estado llegó 01. También tiene el 0 y el 1.

Si viene un 0, vamos al llegó 01. 0 1 0 con salida 0 y si viene un 1 dijimos que volvíamos al principio verdad o sea vuelvo a espero 0 con 0 Vamos entonces a continuar la tabla acá. Y es... Llegó 0, 1, 0. Entrada 0, entrada 1. Llegó 0, 1, 0. Entrada 0.

Voy al siguiente estado que es... 0, 1, 0, 0. Salida 0. Sigue 1. Vamos al principio. Salida 0. Y finalmente si estamos en estado llegó 0, 1, 0, 0. Esto sobró. Vamos a tener La entrada 0 me lleva a llego 0 con salida 0.

Y la entrada 1 me lleva al espero 0 al principio con salida 1.

## 01:41:17 – 01:46:23

¿Acá estamos? ¿Sí? ¿Cuál era el paso 3? Codificar. Efectivamente, el paso 3 era codificar. Bueno, acá parece que las entradas y las salidas tienen una codificación inmediata porque ya las habíamos codificado. La entrada es 0 o 1 y la salida es 0 o 1. Lo único que me queda codificar es el estado, los estados. Como dijimos hoy, tenemos 5 estados posibles, por lo tanto precisamos 3 bits. Y codificamos lineal nomás, para no complicar.

Espero 0 es el 0. 0, 0. Llegó 0. Es el 001. Llegó 01 es el 010. Llegó 010 es el 011. Y llegó 0100 es el 100. Bien. Paso 4, bastante trivial, porque ya lo hicimos de alguna forma.

Es, hizo 3 freeflops. Y ya que estamos, vamos a complicarlo un poquito. Así hacemos todos los pasos. Vamos a usar Free Flop JK. Ya que estamos. Creo que nos vamos a aburrir de sacar, ¿no? Pero hacemos alguno más y este fin de semana se dedican Como previo al clásico hacer diagrama de Carnot, va a estar divertidísimo. Bien. Ahora tenemos que transformar la tabla de estados, paso 5, en la tabla de transiciones y salidas, que es aplicar la codificación a la tabla de estado.

Y entonces... Vamos a poner Q2 en N, Q1 en N, Q0 en N, que es el estado. Voy a poner la entrada E. Voy a poner Q2 en N más 1, Q1 en N más 1. q0n1 que es el próximo estado y voy a poner s que es la salida y entonces acá tengo estado espero cero que es habíamos dicho teníamos esto y esto 0 1 acá tengo 0 0 0 acá iba al 0 0 1, acá va al 0, 0, 0, 0, 0.

1, 2, 3, 4, 5. Bien, acá vamos a poner el estado 0, 0, 1. Acá el 0, 1, 0. Acá el 0, 1, 1. Acá el estado 1, 0, 0. Acá siempre va 0, 1, 0, 1, 0, 1, 0, 1. Después, ya tengo medio lejos, pero es... Este llegó 0, si llega otro 0 me quedo en el mismo que es 0, 0, 1, salida

## 01:46:23 – 01:51:25

0. Si llegó al 1 voy al siguiente con salida 0. Estando en el 0, 1, 0 estoy esperando un 1, o sea que esto me queda... No, estoy esperando un 0, ¿no? Sí. Entonces si llega al 0 voy al siguiente... Y si no, me voy al principio. Ambos con cero. Este es 0, 0, 0, 1, 1. Si llegó un cero, voy al siguiente. Y si no, me voy al principio. Ambos con cero.

Perdón, no. Voy al siguiente o voy al principio. Ese sí. Este sí. Si viene un 0, me voy al segundo, que es el 001. Con 0. Y si viene un 1, voy al principio, pero con salida 1. Bien, y ahora vamos a generar las tablas de verdad, ¿no? Porque ya pasé por el paso 5, voy al paso 6.

Y el paso 6, el objetivo es generar tabla. q2 en n q1 en n q0 en n la entrada en n j2 en n k2 en n j1 en n k1 en n J0 en N. K0 en N. Y la salida en N. O sea, voy a tener algo que está siempre en el mismo instante de tiempo N. Y aquí voy a tener 0, 0, 0.

0, 0, 0, 1. 0, 0, 0. Perdón. 1, 0. 0, 0, 1, 1. 0, 1, 0. 1 0 0 1 1 1 1 0 0 0 1 0 0 1 1 0 1 0 1 0 1 0 1 1 1 0 0, 1, 1, 0, 1, 1, 1, me faltó 1, ¿no?

1, 2, 3, 4, 5, 6, ah, sí, me faltó 1. Sí, me faltó acá. Vamos de vuelta. Acá me faltó el 10 y el 010. Acá sí voy al 011, 011, 100, 100, 101, 101, 101, no.

## 01:51:26 – 01:56:27

1, 1, 0. 1, 1, 0, 0. 1, 1, 0, 1. Y ahora sigo el 1, 1, 1, 0. Y 1, 1, 1, 1. 1, 2, 3, 4, 5, 6, 7, 8. Perfecto. Tengo entonces todas las combinaciones posibles Porque esto ya es tabla de verdad. O sea, tengo que considerar todos los códigos binarios posibles, los sentados. Y bueno, en este caso los códigos binarios de las entradas son 0, 1, nada más. Bien, y ahora tengo que definir, aplicando la ecuación del flip flop JK, tengo que decir qué valores preciso colocar en J y K para lograr el Q2 N más 1.

el 1 y 1 para el q1 n más 1 y el j0 y el k0 para el q0 n más 1. Y para saber qué valores tengo que poner vamos a pensar un minuto en cómo es la ecuación del flip-flop jk y cómo es la tabla de verdad del j y k. Se acuerdan que j y k en n y n más 1 si era 0, 0, 0, 1, 1, 0 y 1, 1 era qn. Este era el 0, este el 1 y este el cunegado.

No le erré porque yo siempre le erro en la mitad acá, en el medio le erro. Bien, entonces fíjense que si yo tengo qn y quiero ir a qn más 1, si yo tengo 0 en qn y quiero ir a 0 en qn más 1, ¿Qué valores de J y K me sirven? Me sirven 0, 0 porque queda lo mismo. Y me sirven 0, 1 porque me lleva a 0. Entonces, lo que importa, ¿qué es?

Que J valga 0, ¿no? Si J vale 0, en realidad no me importa el valor de K y yo tengo siempre lo que quiero. Si quiero pasar de 0 a 1, si quiero pasar de Q0 a 1, me sirve 1, 0 y me sirve 1, 1. Porque 1, 1 me hace cambiar Q por QnE. por q barra con lo cual si estaba en 0 pasa a 1 entonces me sirve 1 a 0 y 1 a 1 con lo cual me sirve que j valga 1 y no me importa cuando valga x si estoy en 1 y quiero ir a 0 o si estoy en 1 y quiero ir a 1 hago un razonamiento parecido y digo si estoy en 1 y quiero ir a 0 si voy a 0 Puedo ir poniendo 0, 0.

Perdón, 0, 1. O puedo ir poniendo 1, 1. Porque 1, 1 niega al 1 y lo convierte en 0. Y 0, 1 pone 0. Entonces son estos dos. El 0, 1 y el 1, 1. ¿Qué es lo que importa? Que K valga 1. No me importa el valor de J y que un 1 en K. Y para... Ir de 1, o sea, quedarme en 1, en realidad me sirve el 0,0 porque queda igual.

O me sirve el 1,0 porque va a 1 forzado. Entonces, no me importa cuánto valga j, mientras que cal valga 0, consigo el efecto. ¿Por qué usé este racionamiento?

## 01:56:31 – 02:01:36

A ver. Se los pregunto a ustedes, ¿por qué les parece que use este razonamiento y arme esa tablita de JK al revés? ¿No? Como de dónde quiero, de dónde sale, de dónde quiero ir y qué tengo que poner. Para poder convertir la tabla, la tabla de tablas. Sí, lo voy a usar ahora para convertir la tabla de transición y salidas a las tablas de verdad. ¿Pero por qué hice esto? Podría haber usado una sola combinación. Podría haber dicho, bueno, está, yo quiero poner un 0, pongo 0, 1. Quiero poner un 1, pongo 1, 0.

Listo. ¿Por qué? Exacto. De esta manera, como bien dijo el compañero, genera una posibilidad de mayor minimización porque hago aparecer X. Y se acuerdan que las X tenían la propiedad que las puedo considerar 0 o 1 a conveniencia. Con lo cual, en principio, la abundancia de X en mis diagramas de Carnot me permiten potencialmente al menos una mejor minimización y llegar a una expresión óptima. Más chica que lo que llegaría de otra manera. ¿Sí?

Por eso es que uso este razonamiento. Y lo aplicamos ahora. Entonces, me van a tener que ayudar porque no veo mucho de acá. A ver, al primero quiero ir al 001, o sea que voy, estoy en el primer caso para los dos primeros y estoy en el segundo caso para el último, ¿verdad? Porque quise ir al 001 sin el resto. Para el segundo caso me quedo en 000, con lo cual corresponde de 0 a 0.

Entonces siempre es 0x, 0x, 0x. Perdón, sí, sí, sí, 1x. Sí, 1x. 0x, 0x, 1x, 0x, 0x, 0x. Bien. Vamos a ver, en el segundo caso, en el primero me quedo en el mismo y en el segundo voy al 0.10. Me quedo en el mismo, quiere decir que de 0 voy al 0, 0x, del 0 voy al 0, 0x y del 1 me quedo en 1, x0, que es el último.

Y después para el 1 voy al 0, 1, 0, ¿verdad? Voy al 0, 1, 0. O sea, que en el 0 me quedo. El 0 lo cambio por 1. Estoy en el segundo. 1, X. Y el tercero, el 1 lo cambio por 0. Estoy en el tercero. X, 1. El siguiente 0 1 0 voy al 0 1 1. 0 1 0 voy al 0 1 1.

El primero me quedo en el mismo. El segundo me quedo en el mismo, pero en el 1, que es x0. Y el tercero voy de 0 a 1, ¿verdad? Que es el segundo, 1x. Para el 0, 1, 0, 1 voy al 0, 0, 0. Quiere decir que voy de 0 a 0, es 0x. Voy de 1 a 0, que es x1. Y voy de 0 a 0, que es 0x. El 0, 1, 1 voy al 100. O sea, voy al 100, cambio 0 por 1. Acá cambio todo. 0 por 1, 1x.

Cambio 1 por 0, que es x1, y cambio 1 por 0, que es x1. Y con 1, el 0, 1, 1, voy al 0, 0, 0. O sea que el primero queda igual, que es 0x. El segundo voy del 1 al 0, que es x1. Y el tercero voy del 1 al 0, que es x1 de vuelta. Finalmente en el caso 0 voy al 001. Cambio el primero de 1 a 0, es X1. El segundo voy a dejarlo igual.

## 02:01:36 – 02:06:14

O sea que es de 0 a 0, 0x. Y el tercero que es un 0 pasa a ser un 1, ¿no? Porque voy al 0, 0, 1. Entonces de 0 a 1 es 1x. Y finalmente de el... No, el R de acá, perdón. Perdón, perdón, perdón, perdón. Esta rayita de acá está mal. Esta rayita es de acá. Y ahora esta de acá. De 1, 0, 0 con 1 voy al 0 que es cambio el 1 por 0 que es x1 y después mantengo los otros dos ceros que es 0x.

Todo acá es 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1. Bien, ¿y qué pasa en los siguientes seis casos? Es todo X, porque no me importa dónde vaya. X, todo. Incluyendo la salida, porque no está determinada, porque no son estados válidos, ni transiciones válidas. Muy bien. Tenemos entonces ahora escritas las tablas de verdad correspondientes a esta máquina de estados, de este circuito secuencial implementado mediante la metodología de máquina de estados. ¿Cuál es el siguiente paso? Acercar no de todo eso.

No vamos a acercar no de todo esto, ya les aviso. Vamos a hacer algunos nomás, además ya son bastante tarde. Hagamos algún ejemplo. Vamos a hacer, por ejemplo, J2. Y acá ponemos... Q2, Q1, Q0, E. 00, 01, 11, 10. 00, 01, 11, 10. A ver, tiene unos... J2 tiene uno en 01, 10. 01, 10. Acá. Y después no tiene más, ¿no?

Lo que tiene son X. Tiene X en 1, 0, 0. 1, 0, 0, 0. 1, 0, 0, 0. 1, 0, 0, 1. 1, 0, 0, 1. Y después tiene en 1, 0, 1, 0. 1, 0, 1, 1. O sea, acá.

Y tiene todas estas. ¿Ok? Bueno. ¿Cómo utilizamos J2? Tengo un solo uno para cubrir, con lo cual no tiene mucho misterio esto, ¿no? Agarro lo mejor que pueda, que lo mejor que pueda es esto, ¿no? O sea que J2 es igual a Q1, Q0 y negado. Vamos a hacer por ejemplo...

Cada uno. Otro ejemplo.

## 02:06:46 – 02:11:46

A ver, K1 tiene 1 en 0, 1, 0, 1. 0, 1, 0, 1. Tiene 1 en 0, 1, 1, 0. 0, 1, 1, 0. Y tiene 1 en 0, 1, 1, 1, ¿no? 0, 1, 1, 1. Y después tiene X en muchos lugares. En 0, 0, 0, 0. tiene en 0 0 0 1, tiene en 0 0 1 0 y 0 0 1 1, tiene x...

Si, en realidad el 0 está en 0 1, correcta la desvaluación, 0 1 0 0, no el 0. 0, 1, 0, 0. 0, 1. Acá está de 0. Todo más es X. Acá ustedes están viendo la ventaja de usar JK. En realidad están viendo porque todavía no hicimos el ejemplo con el D. Pero el JK llena de X los Carnot. Con lo cual generan simplificaciones muy notorias. Quedan circuitos muy chiquitos. En escasa hay muchos más, pero te quedan circuitos más chiquitos.

Entonces, cada uno como queda. Y bueno, a ver, vamos a minimizar. ¿Tenemos de 16? No, pues tuvimos arca. ¿Tenemos de 8? Sí. ¿Cuántos? Tenemos por lo menos este y me queda todavía en uno que lo hago con este. No, te quedan, te queda, son seis, ¿no? O sea, precisás dos que serían de cuatro. Bueno, sí, podría ser, pero está.

Acá te quedan dos chiquitas y un oro, ¿no? Estoy de acuerdo que con el cero te cae uno solo, ¿no? Pero vamos a hacerlo con el clásico, con los unos. Este de acá abajo es el básicamente U0, ¿no? Y este del medio es básicamente E. Y para terminar, porque el resto lo van a hacer ustedes, que van a estar muy aburridos este fin de semana. Hagamos el S, la salida. Bueno, el S tiene un solo 1, que es en el 1, 0, 0, 1.

¿No? 1, 0, 0, 1. Acá está el 1. Y después tiene X en 1, 0, 1, 0. 1, 0, 1, 1. Y en todos estos. Por lo tanto, S, minimizando, tomo este de acá para cubrir el 1. Y me da Q2, E. Lo que resta para hacer, bueno, son todos los demás carnos. Son unos cuantos, pero son simples.

O sea, el circuito resultante es simple. Son chiquitos porque hay muchas X. Fíjense que no solamente están las X estas que están en todos los carnos, sino que hay muchas X desparramadas, digamos, por la propia propiedad que usé para armar los JKs. Que no usé los sets directos, sino que usé el truco de aprovechar dos valores posibles. Y uno pasa a ser indiferente y ese lo uso como X para que me quede lo más chico posible. Pasado esto, lo que se hace es, se colocan los tres feedflops JK. Que dijimos, precisamos para resolver el problema.

Ponemos las funciones X.

## 02:11:48 – 02:12:48

Pongo la función de salida en función de la entrada y Q2. Me lo digo muy sencillo, es un AND. Y pongo las funciones, las expresiones booleanas para las entradas K de cada uno de los flip-flops y con eso ya me queda el circuito. Es una tarea que pueden completar. E incluso hasta capaz que le das para ver el clásico y todo. Y si son hinchas de Peñarol como yo... Hagamos ejercicios de arquitectura el domingo a tres y media porque va a ser la mejor opción. Sí. Perdón.

Claro. A la entrada acá tenés que conectar K1. Tenés que conectar un OR entre Q0 y E. ¿Alguna otra pregunta? ¿Alguna otra pregunta? Nos vemos el lunes.
