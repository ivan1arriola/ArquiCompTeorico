---
id: "T09_2022_clase_19_rendimiento_y_pipeline"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T09"
tema: "Rendimiento, pipeline, superescalares y jerarquía de memoria"
tipo: "teorico_2022"
anio: 2022
numero: 19
titulo: "Clase 19: Rendimiento y optimización I (Pipeline)"
duracion: "01:54:31"
fragmentos: 23
subtitulos: 1486
palabras: 11465
fuente_vtt: "OpenFING/Teorico_2022/vtt_originales/2022_clase_19_rendimiento_y_pipeline.vtt"
archivo_jsonl: "OpenFING/Teorico_2022/2022_clase_19_rendimiento_y_pipeline_fragmentos.jsonl"
fuente_drive: "https://drive.google.com/file/d/1-YZ-lQeoAAxPRorVKM1Z96ecNTv2DgT5/view"
---

# Clase 19: Rendimiento y optimización I (Pipeline) (2022)

- **Tema:** T09 — Rendimiento, pipeline, superescalares y jerarquía de memoria
- **Tipo:** Clase teórica (2022) | **Año:** 2022 | **Duración:** `01:54:31` | **Fragmentos:** 23 | **Palabras:** 11465
- **VTT original:** `OpenFING/Teorico_2022/vtt_originales/2022_clase_19_rendimiento_y_pipeline.vtt` | **JSONL RAG:** `OpenFING/Teorico_2022/2022_clase_19_rendimiento_y_pipeline_fragmentos.jsonl`

> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:01 – 00:05:01` | 643 | Buenas tardes. Bueno, hoy comenzamos los dos últimos temas. O sea, hoy vamo... |
| `p002` | `00:05:02 – 00:10:04` | 565 | resolver una instrucción. Cinco, ¿no? Tengo cinco etapas, cada una paso un ... |
| `p003` | `00:10:04 – 00:15:06` | 619 | computadoras crecía más o menos siguiendo la ley de Moore, acompañaba esa l... |
| `p004` | `00:15:07 – 00:20:10` | 580 | Entonces, para que lambda, que mide 10 centímetros para 3 gigahertz, sea mu... |
| `p005` | `00:20:11 – 00:25:12` | 458 | Chaplin, no me acuerdo si es Clis Moderno, me confundo con el disco de Chal... |
| `p006` | `00:25:13 – 00:30:14` | 425 | una vez que termine la primera, con lo cual yo puedo poner aquí la carga de... |
| `p007` | `00:30:16 – 00:35:16` | 363 | En ese caso, ¿cuál sería el rendimiento de esta lavandería? O sea, nuevamen... |
| `p008` | `00:35:20 – 00:40:25` | 627 | Porque todas las estaciones van a estar trabajando en forma continua, en fo... |
| `p009` | `00:40:25 – 00:45:32` | 402 | nunca el rendimiento teórico máximo, o sea, no logra mejorar el rendimiento... |
| `p010` | `00:45:32 – 00:50:37` | 451 | el execute y el write. Y este pipeline nos va a servir para empezar a estud... |
| `p011` | `00:50:37 – 00:55:38` | 501 | operación de ALU. ¿Por qué podríamos tener una dificultad con el fetch de l... |
| `p012` | `00:55:40 – 01:00:42` | 460 | era el utilizado por las primeras estaciones de diseño gráfico que se usaro... |
| `p013` | `01:00:42 – 01:05:44` | 493 | etapa de ejecución de la instrucción y la etapa de fetch es esta, por ejemp... |
| `p014` | `01:05:47 – 01:10:50` | 368 | Cuando es un load, esta etapa sirve para guardar en el banco de registros e... |
| `p015` | `01:10:51 – 01:15:55` | 522 | La etapa de read y la etapa de fetch de un Python clásico necesitan acceder... |
| `p016` | `01:15:55 – 01:20:59` | 490 | satisfacer el hecho de no tener que usar ese recurso común que implicaría d... |
| `p017` | `01:21:00 – 01:25:52` | 476 | que es calculado por una instrucción anterior. Y si todavía ese cálculo no ... |
| `p018` | `01:26:01 – 01:30:58` | 473 | Vamos a hacerlo con RISC, más fácil. Acá es más sencillo. Acá yo sumo R1 y ... |
| `p019` | `01:31:01 – 01:36:03` | 520 | Y ahí puede suceder que tenga saltos absolutos, saltos no condicionales, en... |
| `p020` | `01:36:03 – 01:41:05` | 488 | El prefetch lo que hace básicamente es asumir las dos posibilidades. O sea,... |
| `p021` | `01:41:30 – 01:46:33` | 643 | Por supuesto, va en un orden creciente de complejidad de implementación. La... |
| `p022` | `01:46:33 – 01:51:35` | 574 | saltos globales. O sea, hacerlo para todos los saltos, a comparación. No es... |
| `p023` | `01:51:35 – 01:54:31` | 324 | La ejecución fuera de orden Es una técnica muy avanzada porque requiere har... |

---
## 00:00:01 – 00:05:01

Buenas tardes. Bueno, hoy comenzamos los dos últimos temas. O sea, hoy vamos a dar uno de los dos últimos temas del curso. De hecho, si todo sigue más o menos así, el viernes terminamos y el lunes que viene y capaz que el viernes también hacemos algún tipo de repaso, problemas de examen, alguna cosa por el estilo. Y estos dos últimos temas del curso, en realidad, tienen que ver con cómo mejorar la arquitectura de Von Neumann. O sea, vamos a seguir dentro del tema arquitectura de Von Neumann, pero ya cubrimos todos los elementos característicos y todo lo que hay que saber sobre la arquitectura de Von Neumann.

Y ahora vamos a ver en el día de hoy y en el próximo viernes dos temas que tienen que ver con la performance, con el rendimiento de las computadoras en particular construidas en base a la arquitectura de Von Neumann. Y cuando hablamos del rendimiento de la performance nos referimos a la capacidad de procesamiento. La capacidad de procesamiento normalmente se mide en millones de instrucciones por segundo o en miles de instrucciones por segundo, millones de instrucciones por segundo, que es capaz de ejecutar una CPU. Porque ese número de alguna manera tiene relación con qué tan rápido puede esa computadora ejecutar un programa.

Pero ya convengamos que no hay una relación lineal y directa. Es decir, no necesariamente una computadora que ejecuta más millones de instrucciones va a ejecutar más rápido un programa determinado que otra computadora que tenga una capacidad menor. ¿Y esto por qué ocurre? Bueno, porque el tema del rendimiento real, de la capacidad real de procesamiento de un programa específico va a depender de una cantidad de factores que no siempre están correctamente modelados en los índices que se usan para caracterizar los comportamientos de las CPUs. De hecho, todo el tema de cómo se comparan los rendimientos, cómo se comparan las capacidades de proceso de distintas computadoras, es todo un tema en debate y que sigue todavía en debate desde hace décadas, porque no hay una forma...

como se dice, como se puede decir, una forma indiscutible, una forma absoluta de determinar la capacidad de una máquina. Porque en particular para ejecutar programas yo necesito normalmente compilarlos. Entonces los compiladores influyen en el rendimiento de las computadoras. Hay determinados tipos de programas que se adaptan mejor a unas computadoras que a otras. En la clase que viene vamos a ver, por ejemplo, un un elemento que colabora en el rendimiento de los computadores y que tiene una incidencia notable en que si yo programo de una manera, programo de otra, va a suceder que el rendimiento es completamente distinto.

Entonces, manteniéndonos dentro del Arquetipo de Von Neumann, vamos a analizar hoy lo que se conoce como pipeline, que es una técnica para mejorar el rendimiento de los computadores. Ustedes se acuerdan, para arrancar, para posicionarnos de vuelta en el tema, se acuerdan que en definitiva lo que hace la CPU es ejecutar el ciclo de instrucción, ¿no? El ciclo de instrucción que nosotros vimos, es uno de los tantos posibles que uno puede imaginar, tenía ¿cuántas etapas? Cinco etapas, ¿no? El fetch, el read, el fetch, el decode, el read, el execute y el write, ¿no? Y cada una de esas etapas estaba marcada por el reloj del sistema, el reloj de la CPU.

O sea, yo iba pasando en principio de una etapa a otra en función de la cadencia de ese reloj. Entonces, lo que podemos afirmar es que en principio, en una computadora que yo diseñé con ese ciclo de instrucción como el que vimos, Y suponiendo que no usamos ninguna técnica de saltearnos el read o el write cuando no corresponda, simplemente discutamos siempre lo mismo para hacer un CPU simple, tendríamos que precisaríamos cuántos ciclos de reloj para poder

## 00:05:02 – 00:10:04

resolver una instrucción. Cinco, ¿no? Tengo cinco etapas, cada una paso un ciclo de reloj. Para completar una instrucción preciso cinco ciclos de reloj. Entonces, si tuviera un hipotético reloj de, por ejemplo, un gigahertz, ¿no? Esa computadora, ¿qué capacidad de ejecución tendría mi computadora, la que diseñé con el ciclo de instrucción que vimos en clase? ¿Cuántas etapas? ¿Cuántos millones de instrucciones por segundo podría ejecutar esa computadora? O sea, CPU.

¿Regla de tres? ¿Se acuerdan? Liceo. ¿Uno es a cinco? ¿Cómo? Eso no. Es fácil la pregunta. Reloj de un gigahertz. Claro, ustedes están preguntando cuántos megahertz son un gigahertz, ¿no? ¿Cuántos son? ¿Qué es lo que viene después del...?

Vamos a empezar a repasar. ¿Qué viene después del kilo? El mega. ¿Qué viene después del mega? El giga. ¿Qué viene después del giga? El tera. Bien, entonces, ¿cuántos megas son un giga? Bueno, 1024 o 1000. Resulta que cuando hablo de frecuencias uso la base 10, uso el sistema métrico decimal internacional. Entonces es 1000.

O sea, 1 GHz son 1000 MHz. Y por lo tanto, en términos de Hz, ¿cuántos Hz son? Mil millones, o sea, 10 a la 9 hertz. Un millón son 10 a la 6, o sea, y la división 10 a la 9 dividido 10 a la 6 te da mil. Perfecto. ¿Cuántos? ¿Cuántas millones de instrucciones por segundo es capaz de ejecutar esa máquina que diseñé con un reloj de un gigahertz y un ciclo de instrucción clásico de cinco etapas? 200 millones.

¿Por qué? ¿Qué cuenta hiciste? 1.000 divido 5, ¿no? Si cada instrucción me lleva 5 ciclos de reloj, y tengo 1.000 millones de ciclos de reloj por segundo, podré ejecutar 1.000 millones dividido 5, 200 millones de instrucciones por segundo. ¿Cómo aumentar la capacidad de ejecutar instrucciones? Bueno, una forma es simplemente subo el reloj, ¿no? Aumento el reloj y en vez de 1 GHz le pongo 2 GHz, le pongo 3 GHz, le pongo 5 GHz, le pongo 700 GHz y vamos rápido. ¿Sí?

El problema es que eso no es tan sencillo como se dice. Se enuncia muy fácil, pero no es tan sencillo. Y no es tan sencillo porque las leyes de la física se complican a medida que yo voy subiendo la frecuencia. Antes la frecuencia subía muy rápido, o sea, subía más o menos siguiendo los principios básicos de la ley de Gronmur. ¿Conocen la ley de Mur? Bien, ¿qué dice la ley de Mur? Sí, exacto. La discusión sería cada dos años, cada 18 meses.

Bueno, la discusión era esa, pero básicamente es que la capacidad de los procesadores, los circuitos integrados, en realidad, que son la base de los procesadores, se duplica cada año y medio o dos años. Con lo cual, visto así, no parece mucho, pero piensen que la potencia de dos es muy sólida y dos a diez, o sea, en diez años, son mil veces. Entonces, es un dato interesante la ley de Gordon Moore. Y también un dato interesante es que, en realidad, era como una profecía autocumplida de la industria, porque todos hacían lo que la ley decía que supuestamente hacían. En realidad, las leyes naturales describen la realidad. Esta era una ley que predecía lo que tenía que hacer la industria para...

para mantenerse alineada. Bueno, al principio los megahertz, los kilohertz, todo el reloj del sistema de las

## 00:10:04 – 00:15:06

computadoras crecía más o menos siguiendo la ley de Moore, acompañaba esa ley. Para que tengan idea, el reloj de la primer PC era de 4,7 megahertz, la segunda PC, la XT, salió con 8 megahertz y ya era... fantástico, un par de años después. Pero en los últimos años se complicó eso y ya van a ver que últimamente desde ya las generaciones que empezaron con los core múltiples de Intel, o sea hace como 10, 15 años, y bueno ya hace 10 o 15 años había microprocesadores de 3 GHz. Y hoy hay microprocesadores de 3 GHz y son la excepción. Hay, o actualmente hay algunos más rápidos, con más reloj, pero no son tantos.

¿Y por qué es eso? Bueno, porque la cosa tiene que ver con las propiedades de algunas leyes, en particular de la física del electromagnetismo, que nos condiciona, yo ya les comenté esto, que les condiciona un poco... el problema de diseñar los circuitos integrados. Y tiene que ver con que, de alguna manera, las señales deben propagarse, incluso dentro del circuito integrado, de un extremo a otro para propagar que un 1 es un 1 y que un 0 es un 0. Y eso, creo que ya lo habíamos comentado, está condicionado por la velocidad de luz. Y, de alguna manera, Eso queda determinado por lo que se llama la longitud de onda de la frecuencia correspondiente a la cual quiero trabajar.

La longitud de onda tiene que ver con la onda viajando en el espacio, digamos, en función del tiempo. Y eso hace que para que yo pueda diseñar circuitos, en particular también circuitos integrados, usando las leyes clásicas de la electricidad, que son la ley de Ohm, la ley de Kirchhoff, las corrientes, la suma de corrientes de acero, todo ese tipo de cosas, se tiene que cumplir que la longitud de onda de la frecuencia a la cual trabajo tiene que ser mucho mayor que el tamaño del circuito. O sea, para que se cumpla, que yo pueda usar las ecuaciones lineales sencillas del mundo de la ley de Ohm, del mundo de la ley de Kirchhoff, de la ley de Joule, todas esas son ecuaciones lineales.

B igual a R por I, sumatoria de corrientes igual a cero en un punto, todo eso son ecuaciones lineales absolutamente. Bueno, para que eso se pueda cumplir tiene que ser lambda mucho mayor que las dimensiones del circuito. ¿Y cuánto es lambda? ¿Cómo se calcula lambda? La longitud de onda de una frecuencia. Digamos, habría que usar estrictamente hablando la velocidad de propagación de la onda, pero la vamos a aproximar por velocidad de la luz. Estrictamente hablando es un poquito menos, pero como no es mucho menos, no vamos a complicarnos si vamos a usar la velocidad de la luz.

Entonces, Velocidad sobre frecuencia. ¿Qué velocidad? La velocidad de la luz. Entonces, lambda es C sobre F. ¿No? Entonces, vamos a calcular, por ejemplo, cuánto es lambda para 3 GHz. ¿No? ¿Cuál es la velocidad de la luz? ¿Cuál es la velocidad de la luz? 300.000 kilómetros por segundo.

Eso es 3 por 10 a la 5 por 10 a la 3 metros, ¿no? ¿Están de acuerdo? Es 10 a la 5, 10 a la 3. ¿Sí? Porque son kilómetros. Y acá tenemos 3 por 10 a la 9. Acabamos de decir gigahertz es 10 a la 9. ¿No? ¿Esto cuánto da? Esto se me va, 10 a la 8 sobre 10 a la 9 me da 10 a la menos 1 metros.

Esto es 10 centímetros. ¿No? Normalmente se entiende que algo es mucho mayor cuando es por lo menos 10 veces mayor que lo que estoy comparando.

## 00:15:07 – 00:20:10

Entonces, para que lambda, que mide 10 centímetros para 3 gigahertz, sea mucho mayor que la dimensión del circuito, ¿cuál sería el tamaño máximo del circuito? Un centímetro. ¿No? Nada. ¿Y cuál es el problema de salir de esta zona de confort? ¿Alguien se acuerda? ¿Cuáles son las ecuaciones que tengo que usar en vez de la ley de Ohm, la ley de Kirchhoff y demás? ¿No se acuerdan? En el liceo vieron alguna cosa, mencionaban al señor Maxwell. Las ecuaciones de Maxwell.

Bien, yo no voy a escribir las ecuaciones de Maxwell porque no me acuerdo, pero los invito a buscarlas y son ecuaciones diferenciales, ¿no? Porque es la derivada de la intensidad de campo considerada en la esfera, no sé qué, no sé cuánto, la derivada en la tercera, no sé qué, es igual a la derivada en el tiempo de... Bueno, todo así. Imagínense ustedes diseñar circuitos con ecuaciones diferenciales. Estaría bastante complicado. Entonces, tenemos este problemita... Y claro, a medida que los integrados son más chiquitos, porque la litografía permite hacer transitorios más chiquitos, capaz que puedo jugar un poquito más y subir, pero ya no es tan fácil seguir subiendo. Bien.

Pensando en términos del ciclo de instrucción, Si subir el reloj no parece ser una opción demasiado aplicable o demasiado tentadora, por lo menos, porque nos puede meternos en un lío bastante grande, lo que queda es tratar de que las instrucciones se ejecuten En menos ciclos. O se ejecuten más instrucciones por ciclo. Que en definitiva, a mí me da lo mismo. A mí en realidad no me preocupa en cuánto tiempo se ejecuta una instrucción. Me preocupa cuántas instrucciones por segundo son capaces de ejecutarse.

¿No? A ese mismo problema ya se había enfrentado la industria automotriz anterior. a principios del siglo XX. ¿Qué pasaba? Cuando se empezaban a construir los primeros autos, se hacían de la forma en que uno pensaba que se hacían las cosas en ese momento, que es, bueno, se juntaba un conjunto de operarios y empezaban. Armaban el chasis, le ponían las ruedas, colocaban el motor, ponían la carrocería, la pintaban, hacían todo eso, le ponían el tapizado, el volante y lo probaban. ¿No? hasta que vino un señor, que seguramente su apellido ustedes lo conocen, que se llama Henry Ford, y se le ocurrió un método que tenía por objetivo construir automóviles más baratos para que fueran más populares y estuvieran más al alcance de toda la población.

Y el método de construcción de autos que diseñó se usó a partir de allí en prácticamente toda la industria manufacturera que tuviera ciertas características ya que los productos de construyera tuvieran ciertas características que permitían aplicar el mecanismo de la producción en serie La producción en serie Consiste en separar el trabajo a realizar en una secuencia de tareas que se pueden encadenar de tal forma que se especialice a un grupo de operarios a realizar cada una de las tareas y que se concentren y se especialicen y sean bien eficientes en hacer eso y nada más que eso.

Con eso lo que se logra es que si bien el tiempo total para construir, en este caso la idea de Ford de construir autos es el mismo, la cantidad de autos que se construyen es mayor. Esa idea que es bastante vieja y que también ha tenido sus detractores en la historia y ha tenido sus resistencias, Les recomiendo ver un clásico del cine mundial, es

## 00:20:11 – 00:25:12

Chaplin, no me acuerdo si es Clis Moderno, me confundo con el disco de Chale García, no sé cuál es cuál. donde, claro, se cuestiona la alineación que sufren los operarios por hacer siempre lo mismo. El ejemplo típico, conocidísima, la escena que muestra a Chaplin saliendo de la fábrica haciendo lo mismo que hacía todo el día, que era ajustar una tuerca. Estaba planteando un extremo, digamos, por el absurdo, pero en definitiva mostraba la contracara problemática de esa situación. Bueno, entonces vamos a ver, porque acá justamente tenemos en el ciclo de instrucción ya identificadas tareas que son separadas de alguna forma, y que están encadenadas además.

O sea que parece un buen candidato para trabajar en la producción en serie. Para entender un poco más la producción en serie, vamos a hacer un ejemplo. Vamos a seguir más o menos el ejemplo que está en las notas, que es un ejemplo de lavandería. Vamos a pensar cómo mejorar el trabajo y en qué condiciones se puede hacer mejorar el trabajo en lavandería. Esa lavandería, para respetar los tiempos, tiene tres actividades. que es el lavado, el secado y el planchado o el doblado, lo que sea, planchado, doblado, lo que sea.

Estas son las tres actividades que están identificadas en la lavandería. Y el lavado se hace con una máquina que demora 30 minutos. El secado se hace con una máquina que demora 40 minutos. Y el doblado y planchado lo hace un operario que demora 20 minutos. Entonces, la primera pregunta es, ¿cuánto tiempo demoramos en tener pronto una carga de ropa? Una carga de ropa es, me trae un cliente un conjunto de prendas para lavar y yo tengo que hacer esas tres tareas en forma consecutiva sobre ese grupo, sobre esa carga de ropa, sobre lo que me trajo el cliente. ¿Cuánto demoró?

Demoro 90 minutos. O sea, en total son 90 minutos. Perfecto. Entonces viene el señor Ford a la lavandería y dice, momento, hagamos esto. Así como estamos, estamos sacando una carga de ropa cada hora y media, cada 90 minutos. Esto me da una carga cada 1,5 horas. Este es el rendimiento de mi lavandería. Entonces viene el señor Ford y dice, no, no, no, vamos a hacer un cambio y vamos a mejorar la cantidad de cargas de ropa que podemos utilizar.

y entonces esto que se hacía así esto demoraba 30 esto demoraba 40 y esto demoraba 20 y después empezaba con 1 de 30 1 de 40 y 1 de 20 la propuesta En vez de hacer esto, que es hacer una carga por vez, vamos a hacer esto. O sea, la secuencia sigue siendo la misma, pero yo puedo colocar la segunda carga a lavar

## 00:25:13 – 00:30:14

una vez que termine la primera, con lo cual yo puedo poner aquí la carga de 30. Y puedo poner la segunda carga a secar una vez que terminó de sacarse la primera. O sea, lo puedo hacer acá. Y acá finalmente hago... el secado y el planchado y el doblado entonces ahora para dos cargas vamos a empezar por la fácil ¿cuánto tiempo demora una carga?

hora y media 90 minutos no cambió nada O sea, tanto la carga 1 demora 90 minutos, la carga 2 en definitiva también demora un poquito más que 90 minutos, pero la más eficiente es 90 minutos. Pero dos cargas, ¿cuánto demora? Dos horas. 90 más 20 más 20, ¿no? Sería, en realidad, un poquito más de dos horas. Vos terminaste, está bien, 30, 40, 30, 40, 40, 40, tenés razón. 40, 40, no, está bien, pará.

60 más 40 más 30, ¿no? 20 más 40 más 40 más 30. Es ese orden. O sea, lo que te corresponde acá es este, ¿no? Porque este tiene que arrancar después de este. Entonces es 20 más 40 son 60, más 40 son 100, 130. 130 minutos. Entonces, si yo mido la productividad de esta lavandería con el nuevo sistema, saca cargas cada cuánto tiempo. Cada 65 minutos. De hecho, este sistema lo puedo seguir empleando. Puedo seguir haciendo lo mismo.

Acá hago lo de 30. Después tengo que esperar acá lo de 40. Y acá hago el de 20. O sea, todo esto lo sigo repitiendo. Y ahora vamos a ver hasta dónde podemos llegar con esto. Pero acá nomás haciendo con 2... ya tengo una mejora de la productividad notoria. Bien, ¿cuáles son los elementos que me pueden complicar esta técnica? Que acá están a la vista, es decir, ineficiencias que de alguna forma estoy teniendo al aplicar esta técnica y que si no fuera de esta manera, capaz inclusive podría mejorar aún más el rendimiento.

¿Qué problema tengo? Primero tengo este desfasaje que se me genera acá, ¿no? ¿Por qué se produce ese desfasaje? Y son distintos, exactamente. Este desfasaje que está acá se produce porque el tiempo de lavado es distinto, en particular menor, que el tiempo de secado. Y entonces me genera este tiempo muerto, que es una pérdida de eficiencia en la producción en serie. ¿Lo ideal qué sería? Lo ideal sería que todas las tareas duraran lo mismo. En este caso que teníamos 90 minutos, lo ideal sería que las tres tareas fueran iguales y que tuvieran 30 minutos de duración cada una.

## 00:30:16 – 00:35:16

En ese caso, ¿cuál sería el rendimiento de esta lavandería? O sea, nuevamente, una carga duraría, o sea, pasaría por dentro de la lavandería durante 90 minutos. Sin embargo, yo podría... ¿Cuántas cargas podría sacar? O sea, ¿cada cuánto sacaría una carga pronta de la lavandería? Una hora. Vamos a ver, supongamos que son 30... 30... y 30. Acá sería 30, 30, 30. 30, 30, 30.

¿No? ¿Cuánto demoré en total para las tres cargas acá? Demoré 90, 120, 150. no y entonces cada cuánto y sacando una carga 50 minutos y seguimos y vemos el régimen de esto Tenemos que al ser las tres iguales no me genera ninguna ineficiencia. Acá los describe el espacio, pero en este espacio no está muerto, sino simplemente está una continuación de otra. Y eso me está dando...

En régimen me estaría dando... 30 más 30 más 30... Acabamos de llegar al régimen, preciso uno más, ¿no? Preciso este. 30 más 30 más 30 más 30 más 30. Son 90, 120, 120, 150, 210. Hice un 2, 3, 4, 5, 6. Sin la 10 me faltó uno más. Bien. Para 7 serían en definitiva 2.40 dividido 7.

A lo que quería llegar es que en definitiva... en régimen lo que sucede cuando yo tengo estaciones exactamente iguales es que el rendimiento termina siendo digamos mejorado en un número igual a la cantidad de estaciones que tengo separado el sistema y entonces el régimen de esto debería ser en definitiva 90 minutos que es lo que demora una carga dividido 3, que es la cantidad de estaciones. Lo que pasa es que al hacer la cuenta así estoy teniendo los problemas del arranque y los problemas de la parada, que son casos que yo pierdo.

O sea, para mirar el régimen debería haber algo donde de alguna forma no tenga en cuenta ni la parada ni... que sería, por ejemplo, mirar desde acá y mirarlo hasta acá, por ejemplo. Hay que analizar un poquito cómo llegamos a pensar el régimen, pero digamos, si yo tengo tres estaciones exactamente iguales, la capacidad de sacar en este caso cargas de ropa, va a ser lo que demore una estación.

## 00:35:20 – 00:40:25

Porque todas las estaciones van a estar trabajando en forma continua, en forma permanente, con lo cual lo que va a demorar en salir una nueva carga de ropa es lo que va a demorar en la última estación producir una nueva carga. Y como son todas iguales, no hay ninguna ineficiencia en el medio que me retrase esa condición y por lo tanto la última de las estaciones va a estar trabajando al máximo su capacidad y va a demorar 30 minutos en sacar una nueva carga de ropa. Entonces, si uno continúa con esto hasta el infinito, esto debería converger a 30 minutos, que es lo que... nos genera los 90 minutos que demora todo el proceso dividido las tres estaciones que tenemos. Entonces, primera cuestión.

Para que la producción en serie sea eficiente, necesitamos que las estaciones... O sea, se llama estación a la actividad particular que estoy considerando y se llama estaciones porque las cosas vienen en serie. Pasan de una estación a otra de producción y después a otra y a otra hasta completar la tarea. Esas estaciones deben durar aproximadamente lo mismo. Si no duran aproximadamente lo mismo, tengo una ineficiencia que me aleja de máxima aceleración teórica que es llegar a multiplicar por n la capacidad de producción siendo n la cantidad de etapas o la cantidad de estaciones que tiene la producción en serie. Y el otro problema que tengo, aquí podríamos verlo por ejemplo, yo ahí uso dos máquinas, uso una lavadora y una secadora, ¿no?

¿Qué pasa si, por ejemplo, el consumo eléctrico sumado de esas dos máquinas me hace saltar la llave general? Porque no tengo tanta capacidad contratada con la empresa eléctrica. No podría usar las dos máquinas al mismo tiempo. Con lo cual yo no podría hacer este paralelismo, ni este, por supuesto, que es lo mismo. ese paralelismo no sería posible. Entonces, ahí por ejemplo, si yo necesito de un uso de un recurso común a dos estaciones, ese pasa a ser un recurso escaso, un recurso limitado, y que por tanto va a impedir también que pueda lograr el máximo de paralelismo. En ese caso podría paralelizar solamente la actividad laboral, del operario con las máquinas, pero las máquinas tendrán que estar en secuencia.

Entonces ahí vemos dos condiciones que se tiene que cumplir en el pipeline. Esto se llama el pipeline. La tubería por la cual van avanzando, en este caso las cargas de ropa, en la fábrica de Ford los autos y en nuestra computadora las instrucciones. En esa tubería, en ese pipeline, tienen que cumplirse dos condiciones. Las tareas en las cuales yo separo la tarea principal, la que tengo que hacer en etapas, esas etapas tienen que ser más o menos de la misma duración y tienen que ser independientes dentro de lo posible, o sea no deben tener interdependencias entre ellas. Cualquiera de estos dos aspectos que no se cumplan va a impactar en la performance, en el rendimiento que obtiene el pipeline y por tanto en el rendimiento de la computadora.

Entonces es muy importante que eso ocurra de esa manera para aprovechar al máximo el pipeline. O sea, el pipeline o la producción en serie siempre da ventajas. El problema es que esas ventajas pueden ser mínimas o pueden ser muy chicas si no se cumplen estas características. Por lo menos lo más posible. Puede haber excepciones, puede haber situaciones que no se cumplan y eso va a impactar en la performance Y de hecho, en las computadoras con el ciclo de instrucción vamos a ver que efectivamente no se cumplen estas hipótesis en todos los casos y por eso es que normalmente contar con un pipeline en una CPU, en un procesador, no logra

## 00:40:25 – 00:45:32

nunca el rendimiento teórico máximo, o sea, no logra mejorar el rendimiento en su máxima potencialidad justamente porque ocurren este tipo de fenómenos. ¿Bien? Bueno, entonces. ¿Cómo llevamos esto al mundo del pipeline? Al mundo de la CPU. Y bueno, la base está en el ciclo de instrucción, claramente, ¿no? Aunque los primeros pipelines que se implementaron fueron un poquito más modestos. Fueron un poco menos ambiciosos y no quisieron, no aspiraron a cubrir todo el ciclo de instrucción. En particular, el pipeline más sencillo Es el pipeline de dos etapas que por ejemplo implementó el 8086.

La arquitectura que nosotros vemos como ejemplo implementó un pipeline de dos etapas. Básicamente la fetch y la execute. De alguna manera, la etapa de fetch de este pipeline, lo que hacía era la primera parte de la ejecución de la instrucción, que es ir a buscarla a la memoria. También hacía un pedacito de decodificación porque para poder continuar con el próximo fetch sin que la instrucción se haya ejecutado, necesita saber por lo menos qué tipo de instrucción es.

Se acuerdan que Intel tiene largo variable, con lo cual necesita un grado de decodificación a nivel de etapa de fetch para poder traer los bytes apropiados. Pero, por ejemplo, la parte de saltos condicionales no lo resolvía. Lo resolvía la etapa de execute. Entonces, el procesador 8086 tiene una unidad especializada en el fetch y tiene una unidad especializada en la ejecución de las instrucciones. El fetch las trae de memoria y las deja en un buffer intermedio, interno de la CPU. Y... la unidad de ejecución saca de ese bafo intermedio que si no recuerdo mal son de 6 instrucciones en el caso del 8086 y ejecuta con esto logra digamos mejorar aunque no demasiado porque el único grado de paralelismo que estamos teniendo es entre traer de memoria la instrucción Y nada más.

Y la ejecución. Todo lo que es operandos, interfaz con memoria, digamos, de los operandos y demás. Todo eso no está tenido en cuenta aquí. Y entonces el grado de paralelismo que logra no es muy significativo. Pero, bueno, algo es algo. Y ese es el primer pipeline que podemos imaginarnos. Después... tenemos nuestro pailán de cinco etapas llamémosle clásico que es el que vimos como ejemplo cuando desarrollamos el concepto de ciclo de instrucción Es un pipeline que se para en el fetch, el decode, el read,

## 00:45:32 – 00:50:37

el execute y el write. Y este pipeline nos va a servir para empezar a estudiar, para empezar a calibrar lo que veníamos hablando de los problemas que pueden aparecer cuando tenemos esta situación. y que luego vamos a desarrollar en forma más exhaustiva dentro de un rato. Si vemos en el macro tiempo, si hacemos un diagrama de la secuencia, tendríamos la instrucción 1, haría fetch, decode, read, write, execute, write. Fetch the code, read, execute, write.

La instrucción 2 haría fetch the code, read, execution, write. La instrucción 3, fetch the code, read, execute, write. Y así sucesivamente. Notemos aquí que primero, bueno, desde el punto de vista de la duración, como nosotros habíamos asumido en nuestro análisis de que cada etapa demora un ciclo de reloj, no estaríamos con problemas desde ese punto de vista. O sea, todas durarían lo mismo. Pero, ¿qué pasa con los elementos comunes?

¿Qué pasa con la interdependencia? Bien, acá vamos a empezar a notar que podemos llegar a tener un problema. Por ejemplo, vamos a agregar una que la voy a precisar. fetch, decode, read, execution, write. Por ejemplo, la etapa de read de instrucción 1, ¿qué tiene que hacer? Traer los operandos de la memoria. O sea, tiene que acceder a la memoria para leer un operando.

El fetch de la instrucción 3, ¿qué tiene que hacer? Traer la memoria a la instrucción. Entonces, ambas etapas, la etapa read de instrucción 1 y la etapa fetch de instrucción 3, requieren ir a memoria. Y por tanto, requieren el uso del bus de direcciones y el bus de datos que los conecta con la memoria. Por lo tanto, acá tengo una situación de conflicto. ¿Verdad? Después vamos a profundizar en esto. Pero la solución más sencilla a este problema es separar la memoria de instrucciones de la memoria de operandos o de datos.

¿Y eso quién lo hace? lo hace la arquitectura hardware. Exactamente. Es una forma de resolver esta situación y lograr que esta etapa de read y de fetch sean independientes porque, al menos independientes desde el punto de vista de ir a buscar a la memoria. Entonces logramos desvincularlas porque si no, no podrían ser ejecutadas al mismo tiempo. O sea, una debería esperar por la otra. Y eso generaría una ineficiencia en el pipeline. Bien.

Pero hay otra posibilidad. Miremos un momento esto y esto. Supongamos que la instrucción 1 es una suma. ¿Por qué podríamos tener el problema con el fetch de la instrucción 4? El execute de la 1, si es una suma, podría tener, o si es una cualquier cosa, si es una operación, puede ser una operación lógica, una resta, lo que sea, una

## 00:50:37 – 00:55:38

operación de ALU. ¿Por qué podríamos tener una dificultad con el fetch de la instrucción 4? ¿Se acuerdan que dijimos que hacía el fetch además de ir a leer la instrucción a memoria? Actualiza el program counter, efectivamente. Y como actualiza el program counter, ¿qué precisa? Precisa la ALU. Pero la ALU está siendo utilizada en ese mismo momento por la instrucción 1 para ser ejecutada. Para calcular la operación que le mandaban a hacer. Por lo tanto, tengo un recurso común, en este caso la ALU, que está pretendiendo ser usado por las dos etapas al mismo tiempo.

La etapa de execute para la instrucción 1 y la etapa de fetch para la instrucción 4. Tengo que resolverlo de alguna manera. Bien, podría haber muchas. Ahora en un ratito vamos a ver una que es un pipeline particular. que lo resolvió poniendo una ALU específica para sumarle lo que necesite el punteo de instrucción. O sea, como en definitiva no es una ALU completa, sino que es un sumador, directamente le pusieron un sumador en la etapa de fetch y listo. Usa ese hardware y no precisa tener la ALU dedicada a actualizar el punteo de instrucción. Bien. ¿Hasta ahora se entendió esto?

Entonces. Fíjense que, por ejemplo, si yo tuviera esta situación de este pipeline de cinco etapas y lograra la independencia de etapas y lograra que no hubiera interlaciones, que todo funcionara en su máxima expresión. estaría aumentando en 5 la capacidad de procesamiento de instrucciones. Con lo cual, en el ejemplo que pusimos, que teníamos un reloj de 1 GHz y que ejecutaba 200 millones de instrucciones por segundo, pasaríamos a ejecutar cuántas instrucciones por segundo. ¿Millón? Mil millones, ¿no? Doscientos por cinco, mil millones de instrucciones por segundo.

Y eso es consistente, porque en definitiva, ¿cuántas instrucciones por segundo despacharía? Mejor dicho, ¿cuántas instrucciones por ciclo de reloj despacharía? ¿Cuántas instrucciones por ciclo de reloj despacharía? Y fíjense que en cada ciclo de reloj hay una instrucción que está terminando su write. Por lo cual, con un pipeline ideal, con un pipeline perfecto, soy capaz de ejecutar una instrucción por ciclo de reloj. Si tengo un reloj de un gigahertz, tendré un giga instrucción por segundo, un HIPS. En vez de un MIPS, un HIPS. ¿Ok?

Y esa es la gracia del Pipeline. Esa es la gracia de contar con esta técnica. Que, por supuesto, nunca se llega a esos niveles porque vamos a ver que hay algunos detallecitos importantes. Pero antes de eso vamos a poner otro ejemplo de otro Pipeline. Este es un caso de un Pipeline real. que es el pylon del procesador MIPS. El procesador MIPS fue un procesador RISC muy famoso a finales de la década del 80 y durante los 90, que luego cayó un poquito en desgracia, como en general todos los RISC sobre finales de la década del 90 y que actualmente creo que ya no es más utilizado por nadie.

Pero este procesador fue muy famoso porque

## 00:55:40 – 01:00:42

era el utilizado por las primeras estaciones de diseño gráfico que se usaron para hacer efectos especiales en cine. La marca llamada Silicon Graphics. Silicon Graphics es muy famosa porque puso plata, o dicho, puso estaciones de trabajo, workstations, para varias películas famosas. Entre ellas aparecen en el laboratorio de, ¿cómo se llama? De Jurassic Park. Si ustedes ven, las computadoras son Silicon Graphics y, además, las muestran en primer plano porque para hacer todos los efectos especiales se necesitan esas máquinas. Y entonces, bueno, había que pagarlo de alguna manera. MIPS no quiere decir millones de instrucciones por segundo.

Es una sigla, por supuesto, puesta en manera ingeniosa para que quedara lo mismo que millones de instrucciones por segundo. Porque en particular era muy, muy, muy rápida, muy eficiente, como en la mayoría de máquinas RISC. Quiere decir microprocesor without, aquí la W la sacaron, interlock pylón stage. Quiere decir que es un microprocesador, un pipeline, con etapas de pipeline sin interloquear. ¿Qué quiere decir esto? Bueno, ¿qué pasa cuando en un pipeline tengo un problema en una etapa?

Por ejemplo, no sé, ocurre un conflicto de los que vimos recién que no puedo resolver. Lo más normal es que el pipeline se detenga continúe la instrucción que entró primero, libere el recurso, libere el conflicto y después la otra que estaba esperando siga. Eso se llama interlock. Eso el hardware normalmente lo detecta, el hardware del pipeline lo detecta en forma transparente para el programador y permite que todo funcione a pesar de que existan conflictos entre las etapas que tienen que ser resueltos. Bueno, los amigos que diseñaron MIPS se ve que eran fundamentalistas del RISC y dijeron no, no, no, no voy a complicar el hardware por eso, que lo haga el programador.

Entonces, escribir compiladores para MIPS o programar en lenguaje de máquina MIPS Es una tarea muy interesante porque uno tiene que tener en cuenta todos los problemas que pueden aparecer y que vamos a detallar en un ratito en el programa. Porque el hardware no va a hacer nada para resolverlo. Si hay un conflicto, el hardware va a seguir para adelante y dale que es tarde y no se va a preocupar por nada. Y por eso se dice without interlocks. O sea, no tiene interlocks. ningún mecanismo de protección en el pipeline para evitar conflictos de uso de recursos. Bien, ¿cómo es el pipeline que inventó esta gente? Bueno, es un pipeline de cinco etapas también, que son el Fetch, El fetch lo que tiene, le pusieron un sumador, Si se fijan acá, como les comentaba hoy, justamente la arquitectura que le agrega un sumador a la etapa de fetch para resolver el problema del conflicto que puede haber entre la

## 01:00:42 – 01:05:44

etapa de ejecución de la instrucción y la etapa de fetch es esta, por ejemplo. Y aquí explícitamente está la suma. En el caso de RISC, Está bueno porque hay que sumar siempre 4, ¿no? Las instrucciones de los RISC son siempre de largo fijo y tienen 4 bytes siempre, con lo cual siempre hay que sumar de a 4. Y lo que se guarda en el puntero de instrucción es o el puntero de instrucción más 4 o lo que viene de acá, que todavía no apareció en la fuente, pero que va a ser el resultado de una instrucción de salto, que es un cálculo del nuevo punto de instrucción provocado por el salto.

Bueno, la etapa siguiente es llamada Instruction Register, o sea el registrar instrucción, traerla y el Decode Fetch. Instrucción de Code y el Register Fetch y el traer los registros o acceder a los registros que van a ser utilizados. Y entonces esta etapa. Usa. Los registros, el banco de registros Bueno, en realidad no importa mucho los detalles, porque si me voy a llenar de líneas el pizarrón no va a mantener nada. Esta tiene la execute.

Tiene la memory access. Y tiene la writeback. Estos que están acá son las interfaces en las cuales se comunican las distintas etapas. Si quieren, en la nota después están el detalle, pero no. Igual no vamos a hacer mucha hincapié en esto porque no interesan los detalles. Entonces, después del fetch hace una etapa de codificación y traer los registros, o sea, presentar los registros a la ALU que está acá. Básicamente consiste en conectar los registros a la ALU.

En la etapa de execute se hacen las operaciones lógicas y aritméticas. Se acuerdan que las máquinas RIS tienen básicamente las operaciones básicas ejecutadas en un ciclo de máquina, o sea, Son todas operaciones no complejas que se hacen a través de una ALU combinatoria. Lo curioso o lo llamativo de esta arquitectura es esto. Tiene una etapa de Memory Access. ¿Qué pasa? Las arquitecturas RIS, ¿se acuerdan? usan un modelo de direccionamiento, o mejor dicho, usan un formato de instrucción bastante particular, que es todas operaciones aritméticas y lógicas se realizan entre registros.

O sea, no se realizan operaciones con memoria. Las únicas operaciones con memoria son la load y la Store. Load trae de memoria un valor y lo copia en un registro. Store guarda en memoria, copia el valor de un registro a una posición de memoria. Entonces, dado que estas son las únicas operaciones de memoria, o sea que acceden a memoria, La arquitectura MIPS implementa una etapa de su pipeline específicamente para hacer esto. No precisa ni etapa de read para ir a buscar operaciones de memoria y la etapa de write, que es el write back que está allá atrás, que está allá, tiene que ver con volver a guardar en los registros los resultados o eventualmente lo que trajo de memoria.

## 01:05:47 – 01:10:50

Cuando es un load, esta etapa sirve para guardar en el banco de registros el resultado que se trajo de la memoria. ¿Ok? MIPS ejecuta el memory access siempre, por más que no sea una instrucción de loadstock. O sea, justamente buscando la simplificación máxima, Es un pipeline de cinco etapas que son ejecutadas siempre y no hay vuelta. ¿Ok? Bien. Bueno, dijimos que para que un pipeline sea óptimo, no tiene que existir interdependencias entre las etapas del pipeline.

Eso me va a condicionar un poco la cantidad... De acuerdo al principio ese que dijimos al comienzo, que a medida que agrego etapas al pipeline, aumento la productividad de la computadora en este caso. Entonces es fácil diseñar un pipeline de 15 etapas y aumento por 15 la performance original. El problema es que cuando yo empiezo a agregar etapas, a subdividir el conjunto de actividades que tengo que realizar para llevar adelante una instrucción en más partes, ¿qué sucede? Va a ser cada vez más difícil que no haya interdependencia entre las partes, entre las etapas. Va a ser más complicado dotar, digamos, de falta de interrelación a las etapas que voy a diseñar y por eso que los pipelines no son tan grandes, ¿no?

O sea, lo que, bueno, este pylon es cinco etapas, es un pylon razonable, hay etapas de, hay algún pylon de siete etapas, alguno por ahí llegó encima de diez, pero normalmente no son de tantas etapas porque justamente se complica cada vez más mantener esa independencia. Y justamente, ahora vamos a ver en mayor detalle el problema de los hazards. u obstáculos. Los Hazards son los obstáculos que tenemos justamente a que el pipeline pueda cumplir con todo a su potencial. O sea, toda cuestión que pueda afectar que el pipeline llegue a la máxima capacidad, que es mejorar por N el rendimiento original, se considera un hazard o un obstáculo.

Y estas dificultades, estos obstáculos, se clasifican en tres categorías. Los hazards estructurales, los hazards de datos y los hazards de control. Capaz que los hazards estructurales son los más sencillos de ver, los más sencillos de visualizar y son los que vimos hoy. Se acuerdan que aquí dijimos

## 01:10:51 – 01:15:55

La etapa de read y la etapa de fetch de un Python clásico necesitan acceder a la memoria. La etapa de execute y la etapa de fetch necesitan acceder a la ALU. Entonces, los hazards estructurales refieren a recursos de hardware compartidos. Tenemos un recurso que lo necesitan simultáneamente dos instrucciones que están dentro del Python ejecutando. Se habla que en este ejemplo La instrucción 1, 2, 3, la 4 y hasta la 5 van a estar simultáneamente en el pipeline.

Están dentro del pipeline porque por lo menos están ejecutando una parte, o sea, una de las etapas de esas instrucciones. Entonces, en el caso más de pipeline completo, tengo la primera instrucción que entró en write, la segunda en execute, la tercera en read, la cuarta en decode y la quinta en fetch. Si cualquiera de esas etapas necesita usar el mismo recurso de hardware, esto es un problema. Y ese problema básicamente se arregla de dos maneras. Una es deteniendo el pipeline Normalmente se detiene a la instrucción más nueva en el pipeline.

Se espera que la instrucción más vieja haga uso del recurso y se continúa. Entonces, una forma de resolver este problema son los locks. También llamada las burbujas. Llamaba burbuja porque aparece como una instrucción fantasma en el pipeline que me está consumiendo un tiempo y el pipeline como que comenzó a ejecutar una instrucción nula, una instrucción que no existe en realidad, pero que está consumiendo el tiempo porque, claro, como lo detuve, dejé de hacer fetch. Y eso equivale a haber hecho el fetch de una instrucción que no hace nada. ¿No?

De hecho, la forma de resolver un problema, un hazard estructural en MIPS es agregar una instrucción que no haga nada. Pero eso es problema del programador. El programador tiene que agregar la instrucción que no hace nada para resolver un conflicto de recursos. La otra solución que tenemos a esto son agregar recursos. Por ejemplo, lo que hizo MIPS. Ok, tengo un conflicto entre la etapa de fetch y potencialmente la de read o la de write a memoria.

Y entonces lo que hago es Perdón, la etapa, sí, porque, perdón, dije mal. Tengo un conflicto entre la etapa de fetch y la etapa de execute porque necesito el recurso común ALU y entonces pongo un sumador específico para la etapa de fetch y me independizo. Separo el fetch de la ejecución, con lo cual no tengo un conflicto ahí. O lo que dijimos, el conflicto entre el read y el fetch, o entre el fetch y el write, o entre el write y el read. Bueno, el write y el read no da arreglo. Pero entre el fetch y el read, o el fetch y el write, la arquitectura hardware, que en definitiva es agregar más recursos, porque tengo un bus de direcciones para instrucciones, tengo un bus de direcciones para datos, tengo, perdón, para datos, sí, para los grandos, tengo un bus de datos para instrucciones, tengo un bus de datos para datos, o sea, Estoy duplicando todos los recursos de buses y de bancos de memoria para poder

## 01:15:55 – 01:20:59

satisfacer el hecho de no tener que usar ese recurso común que implicaría detener el pailan hasta que se resuelva. Yo creo que les comenté en su momento que actualmente todas las CPUs son hardware. Todas las CPUs que se conocen actualmente, que están disponibles comercialmente, son hardware. Y en particular son hardware porque todas las CPUs implementan PyLen. Y si no fueran hardware tendrían un problema muy serio. especialmente las que son como Intel, que tenés, digamos, las operaciones usan memoria, cualquiera sea. O sea, sería mucho más difícil desacoplar. Entonces el impacto que tendría sobre el pipeline sería enorme y por lo tanto fueron a hardware ya hace muchísimo tiempo.

Bueno, entonces. Ese es el tema de los estructurales. Categoría hazard estructural. Después tenemos otra categoría que dijimos era la de datos. Esta es un poco más complicada de entender. En particular, algunos casos que vamos a mencionar que se dan en situaciones muy raras. Aquí el problema aparece por lo siguiente. No aparece porque haya un recurso de hardware que tiene que ser usado simultáneamente por dos instrucciones, sino que aparece un dato que tiene que ser usado simultáneamente por dos instrucciones.

En particular, El caso más simple de imaginarnos es el problema que tengo cuando yo preciso para una instrucción posterior un dato que es calculado por una instrucción anterior. Supónganse que yo tengo... Vamos a hacer el ejemplo en RISC para que quede más claro... Add... Vamos a hacer en Intel, no importa. Add AX BX Sub CX BX Perdón, AX. O sea, la primera instrucción resta el contenido de BX de lo que hay en AX y lo guardan AX y la segunda instrucción resta le resta a lo que haya en ese x el valor de ax que fue previamente calculado en la instrucción anterior.

Supongan que yo tengo un ciclo de instrucciones así y que la etapa que guarda en el banco de registros es la etapa de write. Pónganse, vamos a suponer eso, no es tan así, pero supongamos que pasa eso. Entonces, la instrucción 2, cuando va a ejecutar, va a ser al mismo tiempo que la instrucción 1 está guardando en el registro AX el resultado de la instrucción anterior. con lo cual todavía no va a estar guardado en el registro AX el valor de la instrucción anterior y por lo tanto el cálculo que va a hacer la instrucción 2, la resta, va a ser equivocado.

¿Por qué? Porque todavía no se actualizó el resultado de la instrucción 1, no actualizó 1 operando que es necesario en la instrucción 2. Acá lo puse con instrucción 1, instrucción 2, podría suceder en algún otro caso. Si pensamos que la etapa de read es la que lee, sería peor, porque en realidad podría suceder hasta la instrucción 3. Pero la idea que tenemos acá es, bueno, hay un operando en fuente, digamos, operando de entrada de una instrucción posterior,

## 01:21:00 – 01:25:52

que es calculado por una instrucción anterior. Y si todavía ese cálculo no fue reflejado en el lugar correspondiente, voy a tener una inconsistencia de datos. Y aquí el problema no es que no pueda ejecutarlo porque me falta hardware. Lo puedo ejecutar. El problema es peor. Voy a tener inconsistencia de datos. El resultado de la lógica del programa no va a ser la de la ejecución. O sea, va a haber una inconsistencia entre lo que va a resultar de la ejecución del programa y lo que desde el punto de vista lógico debería suceder. Este caso se denomina Hazard Datos R.A.W.

read after write que quiere decir que es lo que debe suceder yo debo leer después de escribir para que eso sea consistente entonces el read after write ocurre cuando justamente no leo después de escribir sino que leo antes que la otra instrucción haya escrito. En los pylons clásicos, en los pylons que vimos hasta acá, o sea, en estas máquinas con pylons de la cantidad de etapas que quieran y todo demás, es el único hazard de datos que puede existir.

En otros pylons que vamos a tratar de explicar un poquito más adelante, aparecen a su vez otros dos. El llamado war y el llamado wab, si no me equivoco. Right after right y right after read. Exacto. A ver. A ver. Insisto, estos dos no se pueden dar en este tipo de pipelines. El WAR significa que el write after write diría que tengo que escribir después de leer.

Y eso aplicaría a que una instrucción posterior escribe un resultado anterior. sobre un operando de la instrucción anterior antes que la instrucción lo obtenga. O sea, es raro, pero vamos a ver cuándo ocurre esto. O sea, sería que esta instrucción, por ejemplo esta, hace este write sobre un operando que esta está intentando leer en el read y todavía el read no ocurrió. Es como que en aquellas dos instrucciones, ¿no? En realidad...

Bueno, en este caso no tengo la situación porque faltaría usar acá. Vamos a hacer el ejemplo este. Acá tengo ACX, ¿no? Entonces lo que sucedía acá es que O tampoco se podría dar este caso. Ah, sí. Vamos a poner dx. En este caso, ¿qué pasaría? Desde el punto de vista lógico, yo primero haría la suma entre x y cx y después le restaría cx de x. Pero, ¿qué pasa si por alguna extraña razón esta instrucción termina llegando a la etapa de write antes que esta la etapa de read?

Esta instrucción, digamos, perdón, dije mal. Acá. Si esta instrucción llega a la etapa de write antes que esta, la de read, lo que estaría sumando, lo que estaría tomando acá es que no estaría, no, tampoco es este caso. A ver, ¿cuál es el caso? Tengo que destruir operando fuente.

## 01:26:01 – 01:30:58

Vamos a hacerlo con RISC, más fácil. Acá es más sencillo. Acá yo sumo R1 y R2, lo guardo en R3. Entonces, ¿qué pasa si... Mal. R1. ¿Qué pasa si esta instrucción... R5. ¿Qué pasa? Si el segundo ADD que suma R5, R4 y R1, escribe sobre R1 antes que esta instrucción pueda leerlo.

Esta instrucción no va a tomar el valor de R1 que traía la lógica acá, sino que va a tener un valor generado después. Por lo tanto, lo que vaya a quedar en R3 es cualquier cosa. No va a ser lo que quede en R1 capaz que es correcto, pero lo que va a quedar en R3 no es consistente con la lógica del programa. Bien, ustedes dirán y bueno, ¿y cómo hago yo para ejecutar la instrucción 2 antes de la 1? Porque de acuerdo a este pipeline eso no puede ocurrir nunca. Efectivamente, como dije, en estos pipelines no se puede dar el hazard de datos WAR.

Se da en algo que vamos a ver en un ratito. que son los sistemas de ejecución fuera de orden. Una técnica muy avanzada de Python que lo que hace es ejecutar las instrucciones a medida que están disponibles sus operandos. Y, por tanto, podría llegar a darse un WAR si justamente el hardware de ejecución fuera de orden no lo tuviera en cuenta para evitar esa situación. Y finalmente el write after write nuevamente indica qué es lo que tendría que ocurrir. La manera más sencilla de diseñarme es acá supongamos 3, 1. Tengo estas dos instrucciones que las dos graban en R1.

Desde el punto de vista lógico lo que tendría que ocurrir es que en R1 quedara la suma de R5 y R4. Pero, ¿qué pasa si esta instrucción termina de ejecutar antes que esta? Lo que va a quedar grabado en R1 es la suma de R2 y R3. Por lo cual, el write after write es lo que tendría que ocurrir. O sea, primero tendría que ocurrir el write de instrucción 1 y después el write de instrucción 2 para que el valor del registro común a ambas destinos de ambas instrucciones fuera consistente. Nuevamente, esa condición no se puede dar en pipelines comunes y solamente se da en ejecución fuera de orden. ¿Ok?

¿Se entendió? ¿Sí? Bueno y para completar el análisis de los Hazards. Vamos a ver. Los de control. El hazard de control se produce por la interrelación que existe básicamente entre la etapa de fetch y la execute. ¿Por qué? Por los saltos absolutos y en particular por los saltos condicionados. Cuando yo tengo la etapa de fetch, la etapa de fetch tiene que ir a buscar la próxima instrucción a ejecutar.

Que todo bien es siempre la que está a continuación de la memoria, salvo cuando tenga un salto.

## 01:31:01 – 01:36:03

Y ahí puede suceder que tenga saltos absolutos, saltos no condicionales, en los cuales, bueno, fenómeno, capaz que... En la propia etapa de fetch me puedo dar cuenta si es un salto y ahí voy a buscar la instrucción correcta. Si la instrucción anterior fue un salto ya actualizo correctamente lo que voy a seguir. Pero cuando es condicional se me complica bastante porque normalmente los saltos condicionales se resuelven en la etapa de ejecución. porque hay que actualizar el power and counter con una suma o una resta, todo demás y no siempre se hace, se hace de función de las condiciones, bla, bla, bla. Entonces, ¿qué sucede? Si se fijan, que yo hice este fetch, este fetch, este fetch, Y cuando iba a hacer este fetch, cuando ya hice este fetch también, aquí me doy cuenta que en realidad no tendría que haber hecho ni este fetch, ni este fetch, ni este fetch.

Porque tendría que haber ido a otro lugar de la memoria y hacer otro fetch. Esto es muy fuerte en el pipeline porque significa tener que vaciar el pipeline y empezar a cargar desde otro lugar. Este hazard, este obstáculo para la buena performance, para el buen rendimiento de los pylons en las CPUs, es posiblemente el más fuerte. Por la sencilla razón que un programa está lleno de saltos. Entonces... Vamos a ver... ¿Cómo se puede resolver este asunto? O sea, ¿qué es lo que podemos hacer para poder mitigar, poder minimizar el impacto que tienen los Hazards de control en la performance de un Pyramid?

Y técnicas hay muchas. Por ejemplo, El salto de morado. Esto fue un invento de la arquitectura de Spark. La arquitectura de Spark, una arquitectura RISC, muy famosa también en los 80 y los 90, adoptó como criterio, tenía un pipeline de cuatro etapas. Y adoptó como criterio la ejecución, digamos, la instrucción que está a continuación del salto se ejecuta siempre. Ya sea se tome o no se tome. Listo. Entonces, con eso lograba, como ese pipeline resolvía los saltos en la segunda etapa del pipeline, nunca estaba trayendo instrucciones inútiles.

Porque siempre cuando empezaba el fetch, tenía correctamente la instrucción que tenía que ejecutar. Claro, no siempre es fácil colocar una instrucción útil después de un salto. Pero hay técnicas para hacer. Por ejemplo, si estoy en una especie de estructura tipo FOR, en vez de preguntar por menor o igual, pregunto por menor o estricto y incremento. en lo que se llama el delay slot, la ranura demorada. Entonces la instrucción es útil porque hago la suma del índice, aprovecho y no tengo necesidad entonces de colocar una instrucción NOP ahí, de NOPERATION.

Porque claro, poner una instrucción NOPERATION resuelve el problema de mantener la lógica del programa. pero no estoy optimizando el uso del Python. La idea, la gracia es que ya sea el compilador o el programador lenguaje de máquina del Spark, logre colocar una instrucción útil en ese salto demorado, en la instrucción a continuación de un salto, para que se ejecute algo que valga la pena. Algunos otros Soluciones. El prefetch.

## 01:36:03 – 01:41:05

El prefetch lo que hace básicamente es asumir las dos posibilidades. O sea, trae la próxima instrucción a la memoria y trae la instrucción a la cual iría en caso de de salto. Estas soluciones de prefetch sirven para pylons cortos, porque si la decisión de saltar o no saltar la tomo muy adentro del pylon, esta solución que trae simplemente una y una, como que no me sirve, porque avanzaría demasiado en el pylon y igual tendría un efecto. Una solución Digamos, avanzada o si quieren la siguiente, el prefetch, es los múltiples caminos.

Y aquí tengo directamente algo así como dos pipelines. Tengo, el uno lo voy cargando por donde supongo que va a ir, que es bajo el shock. Un pipeline lo voy cargando con las instrucciones que están a continuación en la memoria, como que el salto no ocurre, y otro pipeline lo voy cargando con las instrucciones que corresponden a que el salto se tome. Y entonces, en ese caso, ahí sí lo puedo aplicar con pipelines más grandes, pero me exige tener una cantidad de recursos adicionales importante, que puede significar hasta dos ALUs, por ejemplo, o más. O sea, depende de qué es lo que tenga que hacer. Entonces, los múltiples caminos es una solución también posible.

Otro muy usado es usar técnicas de predicción del salto. Cuando yo tengo saltos incondicionales, o sea saltos que saltan siempre, se puede resolver más o menos fácil adelantando la decodificación de la instrucción y haciendo en la etapa del fetch una pre decodificación, identificando que es un salto y entonces ahí ya actualizo el punteo de instrucción correctamente, sabiendo que es un salto que se va a hacer siempre. Y con eso más o menos resuelve el problema. El punto está en que los saltos condicionales no son fáciles de resolver muy adelante en el pailan, siempre van más adelante, van normalmente en la etapa de ejecución.

Con lo cual, la técnica tiene que ser un poquito más elaborada y ahí se recurre a técnicas de predecir el salto. O sea, yo puedo decodificar en la etapa de Fetch y saber que es un salto condicional, pero en realidad no voy a saber hasta más adelante si se toma o no se toma. Pero lo que sí puedo hacer en la etapa de Fetch es asumir algo. O sea, tomar una decisión previa a la real, con los riesgos que eso conlleva. O sea, esta técnica no es perfecta, es una técnica perfecta. probabilística que tiene sus probabilidades valga la redundancia de éxito pero es mejor tenerla que no tenerla porque claramente si puedo predecir con una razonable tasa de éxito entonces es mejor para no olvidar ninguna la lista completa de las técnicas de presión de salto son Asumir no ejecuta.

Asumir siempre ejecuta. Predecir basado en el salto, en la condición. conmutar, taken, no taken, y tabla con historia de saltos.

## 01:41:30 – 01:46:33

Por supuesto, va en un orden creciente de complejidad de implementación. Las primeras dos son sencillas. Bueno, asumo que no se ejecuta el salto. O sea, asumo que el salto no se va a producir y entonces continúo, digamos, con la instrucción que está a continuación en la memoria. O, por el contrario, asumo siempre que el salto ejecuta, o sea, que se va a dar. Y, por lo tanto, siempre voy a buscar por la dirección IP a la cual me mandan. Eso, digamos, tiene éxito porque de alguna manera las estructuras de los programas permiten Los saltos tienen cierta probabilidad de ejecutarse siempre o ejecutarse nunca.

Y entonces en función del programa, una estrategia de este tipo va a ser mejor que una estrategia. Porque la programación estructurada nos lleva a eso de alguna manera. Nos lleva a que cuando tengo un salto condicional, por ejemplo, en un loop, Y sí, lo más probable es que lo haga siempre. O casi siempre. En realidad, no es que lo voy a hacer siempre. Una vez me voy a fallar la predicción. Pero las n veces que acerté o las n menos 1 veces que acerté, está bueno. Mejoré. Los basados en la condición también tienen que ver con las estructuras de control.

Y entonces... se basan en analizar qué tipo de salto son. Por ejemplo, en función de cuáles son las condiciones que verifica y si son hacia adelante o hacia atrás. O sea, si le restan al punto de instrucción o le suman. Nuevamente, las estructuras de tipo de control repetitivo, que son saltos hacia atrás en la memoria, tiende a ser más probable que se tomen. que los saltos que son hacia adelante. Por ejemplo. Entonces. Ese es un poquito más complejo porque tengo que analizar, bueno, cómo es el salto y no es tan sencillo porque tengo que tomar una decisión en base a si es para atrás, si es para adelante, eventualmente los flashes de condición que está verificando.

El comutar taken no taken es una pequeña máquina de estados que básicamente lo que hace es repite lo último que hizo hasta que cambia, hasta que se da cuenta que le erró y entonces empieza, o sea, viene, asume que se toma, va por donde se toma y si después se da cuenta que tuvo que vaciar el pipeline, le llega la indicación y la máquina de estados cambia y se pasa a ser no se va a tomar. y los que vienen a continuación dicen que no se va a tomar. Nuevamente, esto es bastante útil en loops. Porque una vez que capaz que le arregle el primero, pero ya el segundo y todos los continuos a continuación, ya la máquina de estados conmutó y está prediciendo apropiadamente lo que va a ocurrir.

Y finalmente, o sea, encontrar esa maquinita de estados es más complejo que tener, digamos, un salto basado en condición, que a su vez es más complejo que asumir o que salta siempre o que no salta nunca. Por eso decía que está en el orden creciente de dificultad, de complejidad de implementación en hardware. Y lo más complejo a nivel de predicción de salto son las tablas con historia de saltos. Donde, de alguna manera, se lleva la cuenta, lo ideal es llevar la cuenta específica de cada salto, si se tomó o no se tomó, y tomar la decisión en base al mayor de los dos antecedentes. Si es mayoritariamente de que ese salto se tomó en el pasado, asumir que se va a tomar en el presente, Y después, cuando sucede lo correcto, digamos, lo que el programa tiene que hacer, se actualizan esos contadores y después, igualmente, siempre se asume la historia.

Eso se puede hacer a nivel de cada salto, que sería lo ideal, o se puede hacer de

## 01:46:33 – 01:51:35

saltos globales. O sea, hacerlo para todos los saltos, a comparación. No es tan eficiente, pero claramente llevarle hardware para todos los saltos es mucho más complejo que llevar un hardware para la globalidad de los saltos. Llevar la estadística a la globalidad no es lo mismo que llevar la estadística individual. Lo ideal sería poder hacerlo para un número importante de saltos, el mayor número posible de saltos y son todos mejor. Pero eso implica bastante complejidad a nivel del hardware que se requiere. Entonces, todas las técnicas lo que buscan es mitigar.

Los hazards de control no pueden ser eliminados. ¿Por qué no pueden ser eliminados? Y bueno, porque el problema de, digamos, de... del flujo, que el flujo no es siempre en un solo sentido, sino que puede saltar hacia distintos lugares en función de la lógica del programa, no es un problema que podamos resolverlo. O sea, el control de flujo va a existir siempre en los programas. Es parte inherente de la programación, con la cual no me puedo zafar de eso. Y las técnicas de múltiples caminos, por ejemplo, que uno puede decir, bueno, pero yo no puedo tener ocho pylons en paralelo para tener en cuenta todas las condiciones que, además se va a abrir un árbol, ¿no?

O sea, si tiene un salto, continuación de un salto, continuación de un salto, tengo que empezar a abrir todas las posibilidades y empezar a ver que si fue por aquí, que si fue por allá, es de locos, o sea, si tengo pylons gris, además, aún la técnica de múltiples caminos tiene su punto de falla, tiene su punto en el cual no va a poder con el problema. Lo que más se utiliza actualmente son las predicciones de salto y algunos múltiples caminos también. Y una técnica que es la más óptima que vamos a ver a continuación, pero antes creo que me olvidé de mencionar cuando vimos el hazard de datos, mencionar justamente cómo se resuelve el hazard de datos.

El hazard data se resuelve de vuelta con la famosa burbuja, o sea, esperando para que en particular estoy hablando del row, del read after write. Se resuelve o con la espera, detengo el pylon hasta que se termine de escribir el operando que necesito en la instrucción siguiente, o con la técnica que se llama, este para el row, Register Forwarding. Que básicamente consiste en realimentar directamente de la salida de la ALU a la entrada de la ALU un operando que necesita en la instrucción que está a continuación. No esperar que pase por el ciclo de escritura en el banco de registros para ser accedido nuevamente, sino que se lo adelanta ahí el nombre, ¿no?

Adelantamiento de registros. Se le presenta el valor al mismo tiempo de la etapa de write para que lo escriba en el banco de registros, se le presenta de vuelta la etapa de execute para que lo use como plan. ¿Ok? O la etapa de read para que lo presenta la algo. Entonces, el register forwarding me ayuda a resolver el problema de un hazard de datos sin necesidad de recurrir a detener el pylon o a colocar en él una burbuja. En definitiva, detenerlo equivale a agregar una instrucción inútil en el camino de la lógica del programa. Bien.

Finalmente, mencionemos la técnica posiblemente más avanzada que estuvimos hablando hoy, que es la ejecución fuera de orden.

## 01:51:35 – 01:54:31

La ejecución fuera de orden Es una técnica muy avanzada porque requiere hardware realmente complejo que consiste en prácticamente desacoplar todo. El fetch trae todo lo que pueda de múltiples caminos y va trayendo y va dejando adentro de la CPU un pool de instrucciones. Un gran pool de instrucciones. Y hay una especie de despachador de instrucciones que se va fijando que se cumplan todas las reglas del read after write, del write after read, del write after write.

Que esté disponible el recurso de hardware que se precisa para hacer la operación y que los operandos de instrucciones estén disponibles. Cuando los operandos de instrucción están disponibles, la instrucción queda en estado de posible ejecución y apenas esté el recurso de hardware libre, la ALU típicamente, se manda la instrucción a la ALU y se termina de ejecutar. Y es fuera de orden porque en realidad puede suceder que los operandos de instrucciones que están después en la lógica estén disponibles antes de operandos que estén en instrucciones previas. Y por lo tanto, las instrucciones que están después pueden estar en condiciones ejecutadas antes que instrucciones que están antes en el programa.

Y eso sin modificar la lógica del programa, porque esa lógica de la ejecución fuera de orden justamente va a tener en cuenta todas las interrelaciones desde el punto de vista lógico que hay entre los datos. Y entonces mantiene la coherencia del programa y a su vez mantiene la más alta eficiencia de uso de los recursos de la CPU. A eso apunta la ejecución fuera de orden. que también es una técnica muy usada actualmente, porque ahora no sobran transistores, tenemos transistores para arriba. Entonces hay que emplearlos y es común encontrar implementaciones de este tipo en microprocesadores modernos.

Bien, ¿alguna pregunta? ¿Se entendió más o menos el tema este? ¿Sí? Bueno, Si no hay más preguntas, el viernes vemos el último tema del curso por este año.
