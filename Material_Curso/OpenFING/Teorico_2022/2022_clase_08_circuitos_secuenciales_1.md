---
id: "T04_2022_clase_08_circuitos_secuenciales_1"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T04"
tema: "Circuitos secuenciales, flip-flops, contadores y memorias RAM"
tipo: "teorico_2022"
anio: 2022
numero: 8
titulo: "Clase 08: Circuitos secuenciales I"
duracion: "02:03:30"
fragmentos: 25
subtitulos: 1624
palabras: 11694
fuente_vtt: "OpenFING/Teorico_2022/vtt_originales/2022_clase_08_circuitos_secuenciales_1.vtt"
archivo_jsonl: "OpenFING/Teorico_2022/2022_clase_08_circuitos_secuenciales_1_fragmentos.jsonl"
fuente_drive: "https://drive.google.com/file/d/1D4BakJC3QbUfMH6F4zl1d83k7MgrAMd8/view"
---

# Clase 08: Circuitos secuenciales I (2022)

- **Tema:** T04 — Circuitos secuenciales, flip-flops, contadores y memorias RAM
- **Tipo:** Clase teórica (2022) | **Año:** 2022 | **Duración:** `02:03:30` | **Fragmentos:** 25 | **Palabras:** 11694
- **VTT original:** `OpenFING/Teorico_2022/vtt_originales/2022_clase_08_circuitos_secuenciales_1.vtt` | **JSONL RAG:** `OpenFING/Teorico_2022/2022_clase_08_circuitos_secuenciales_1_fragmentos.jsonl`

> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:01 – 00:05:02` | 472 | Buenas noches. Veo que a algunos nos asustó la amenaza de lluvia o siguen f... |
| `p002` | `00:05:03 – 00:10:07` | 577 | Hay una patita de salida conectada a una entrada. De hecho, cualquier circu... |
| `p003` | `00:10:07 – 00:15:07` | 495 | 0 que negado me da 1. Perfecto. Hasta ahora este circuito anda chiche bombó... |
| `p004` | `00:15:09 – 00:20:07` | 542 | marcados por pedidos iguales o intervalos de tiempo iguales. Esos instantes... |
| `p005` | `00:20:09 – 00:25:14` | 572 | Porque hasta ahora venía bárbaro. El nombre que yo le había puesto a la sal... |
| `p006` | `00:25:14 – 00:30:17` | 546 | comportes. ¿Se acuerdan del famoso tiempo de propagación? El tiempo de prop... |
| `p007` | `00:30:20 – 00:35:20` | 479 | Q, Q techo. Lo que sucede... es que normalmente ustedes no van a encontrar ... |
| `p008` | `00:35:26 – 00:40:27` | 581 | Vamos a marcar las rayitas en los pasajes de 1 a 0. Esto es n, esto es n má... |
| `p009` | `00:40:29 – 00:45:28` | 370 | La velocidad del reloj, la frecuencia del reloj, a mí me interesa que sea m... |
| `p010` | `00:45:30 – 00:50:28` | 449 | Y si yo tengo tanto tiempo, tanto como la mitad del período en 1 la señal, ... |
| `p011` | `00:50:30 – 00:55:29` | 459 | En el sincronismo por nivel sí me preocupa cuánto tiempo está en 1, y yo te... |
| `p012` | `00:55:33 – 01:00:35` | 608 | Claro, pica para todos los circuitos. Lo que pasa es que acá fue la primera... |
| `p013` | `01:00:36 – 01:05:34` | 404 | en ese momento la entrada de clock. Por lo tanto, el filtro de tipo D es la... |
| `p014` | `01:05:42 – 01:10:42` | 333 | ¿Sí? ¿Sí? TNQN negado. ¿No? Es un exhort, sí. Entonces, la ecuación caracte... |
| `p015` | `01:10:48 – 01:15:52` | 500 | Hay dos cosas que suceden con el segundo flip flop. Las dos muy interesante... |
| `p016` | `01:15:52 – 01:20:51` | 443 | 1. Y vamos a suponer por un momento que Qn, esto siempre es n, instante n, ... |
| `p017` | `01:20:54 – 01:25:58` | 416 | Y Q barra da 1. 1 and 1. Es un 1. R1 vale 1. Por lo tanto, U1, n más 1, ¿cu... |
| `p018` | `01:25:58 – 01:30:54` | 481 | 2 tampoco cambian. Y si las entradas no cambian, las salidas tampoco. Por l... |
| `p019` | `01:30:59 – 01:35:59` | 513 | Bien, entonces, en ambas casos, cuando j es k y k son 1, la salida está per... |
| `p020` | `01:36:01 – 01:41:01` | 428 | Cuando las entradas son 0 dijimos que Q es Q barra. Q es QN. QN más 1 es QN... |
| `p021` | `01:41:04 – 01:46:03` | 379 | El frigio óptico D lo que hago es J igual D K igual D negado. Ustedes se ac... |
| `p022` | `01:46:05 – 01:51:08` | 566 | Estas entradas son asíncronas. ¿Qué quiere decir esto? Al contrario de las ... |
| `p023` | `01:51:10 – 01:56:14` | 483 | Lo de que normalmente está conectado al power good es para que haya un rese... |
| `p024` | `01:56:14 – 02:01:15` | 396 | reloj. Y yo pregunto, ¿qué reloj? El que le llega. ¿Y por qué menos fiable?... |
| `p025` | `02:01:21 – 02:03:30` | 202 | es agregando al FreeFLOG en particular del tipo D, que es el más usado para... |

---
## 00:00:01 – 00:05:02

Buenas noches. Veo que a algunos nos asustó la amenaza de lluvia o siguen festejando la nostalgia, no sé. Un poco menos auditorio hoy. Esperemos que sea solamente por eso y no ya por un síntoma de deserción. Bueno, hoy nos toca continuar con esa construcción que estamos haciendo de los distintos... elementos constitutivos de lo que va a ser la computadora. Empezamos la vez pasada con la parte circuital y en particular comenzamos con unos circuitos que tienen la característica de que el valor actual de sus salidas está determinado en forma exclusiva por el valor actual de sus entradas de ahí que reciben el nombre de circuitos combinatorios porque en definitiva está vinculado el nombre a que la salida resulta de la combinación de entradas que está presente en cada momento.

Hoy continuando con circuitos vamos a ver o vamos a entrar en un tema distinto de, podríamos decir, la otra categoría de circuitos que existen. Y ya vamos adelantando que el nombre de estos circuitos se llaman circuitos secuenciales. Hoy no vamos a explicar por qué se llaman secuenciales y lo vamos a ver posiblemente la semana que viene, porque la primera aproximación que vamos a hacer a este nuevo tipo de circuitos es a través del circuito secuencial más elemental, el circuito secuencial básico, el que permite construir todos los demás. Y ese circuito secuencial básico se llama Flip-Flop.

Un nombre muy simpático que sí vamos a ver hoy por qué, a qué se debe esto del flip-flop. El circuito de un flip-flop o en realidad. Vamos a ver, vamos a comenzar viendo un flip-flop particular. que nos va a permitir de alguna manera construir los demás, o sea, entender cómo funcionan los distintos tipos de flip-flops que hay, porque no hay uno solo, hay muchos. Y el más elemental de todos responde al siguiente circuito. Está construido con dos NORs. Por ser NORs, El dibujo es una OR y tiene el circulito de la salida para identificar que es una NOR.

Y tiene dos entradas. La entrada R, la entrada S, la salida Q y la salida Q techo. Y está conectado así. O sea, la salida que nombré Q va a la entrada del NOR que tiene a su vez la otra entrada como S y la salida que nombré Q-techo va conectada a la NOR cuya otra entrada es R. ¿Cuáles son nombres? R, S, Q, Q-techo. Son entradas y salidas. Ahora, ¿qué ven de particular en este circuito?

¿Le llama la atención algo a este circuito? Sí. Bueno, si es la pregunta, la respuesta ya me agobia, ¿no? Ahora va a ser el punto más difícil. ¿Qué le llama la atención? ¿Cómo? ¿Cómo? Que la patita de salida está conectada a una patita de entrada. Pero este circuito, por ejemplo, también tiene esa característica.

## 00:05:03 – 00:10:07

Hay una patita de salida conectada a una entrada. De hecho, cualquier circuito tiene eso de que hay una salida conectada a una entrada, salvo las salidas finales del circuito. Que están en el mismo nivel. Exacto. En los circuitos que habíamos visto hasta ahora, de alguna manera, si uno miraba cómo evolucionaba una entrada hacia las salidas, siempre la entrada como que iba impactando en los distintos niveles de compuertas que había hacia adelante. Iba, como se dibuja habitualmente, de izquierda a derecha y uno podía recorrer una serie de compuertas que estaban sucesivamente en niveles progresivos.

Si acá decíamos que esto es el nivel 1, esta entrada pasaba primero por el nivel 1 a través de esta compuerta, después esta salida impactaba en el nivel 2 a través de esta compuerta. Esta otra entrada iba directamente al nivel 2. ¿No? ¿Pero qué sucede? En este circuito, Como bien dijeron por ahí, la salida, si yo sigo la entrada R, por ejemplo, la entrada R impacta o afecta a la salida que se llama Q, que está en el nivel 1 de compuertas de ese circuito.

Y luego, de alguna manera, también impacta sobre la NOR de abajo, la salida Q, techo, que está en el mismo nivel. En principio, porque yo podría decir, está bien, porque lo dibujaste al mismo nivel, pero muevo esto para acá. Pongo esto acá, pero no me cambia la cuestión, porque si muevo esto para acá y miro a la S, la S le pasa lo mismo, va para atrás. O sea, no tengo forma de hacer el dibujo de ese circuito sin que pase que las entradas van a recorrer hacia adelante y van a volver hacia atrás en el nivel de compuertas que considere.

Eso en términos habitualmente de electrónica se llama que es un circuito realimentado. O sea, cuando una entrada se vuelve a introducir a un circuito, se dice que se realimenta el circuito con una salida. Perdón, dije mal. Si una salida vuelve a ser una entrada del circuito, o sea, se presenta como entrada del circuito, se dice que es un circuito realimentado. Y entonces, ese circuito que está allí, efectivamente es un circuito realimentado. Y eso va a traer algunas consecuencias interesantes cuando intentemos entender cómo funciona ese circuito. Supongamos que quiero hacer la tabla de verdad de ese circuito.

Si use un circuito, yo podría decir, bueno, es una caja negra, tiene entradas R, salidas Q, Q barra. Bueno, ¿cuánto vale cada, en función de las entradas, cuánto vale la salida? Y bueno, vamos a empezar entonces a hacer la tabla de verdad RSQQTECH. Vamos a probar para 00, para 01, para 10 y para 11. En este caso, porque de alguna forma conozco el nombre de asesino de la película, no voy a empezar por pensar el 00. Vamos a empezar por el 01. Vamos a analizar el caso 0-1. r igual 0, s igual 1. Y voy a empezar por acá. Como el s vale 1, ¿cuánto vale q barra?

0. Forzadamente, si s vale 1, q barra vale 0, porque 1 or cualquier cosa, no me importa que sea, Vale 0 y negado, perdón, vale 1, or cualquier cosa vale 1 y negado vale 0. ¿OK? Perfecto. Ahora bien, si Q barra vale 0 y eso es independiente de, solamente depende de S, ¿cuánto vale Q? R vale 0, Q barra vale 0, 0 or 0 me da 0.

## 00:10:07 – 00:15:07

0 que negado me da 1. Perfecto. Hasta ahora este circuito anda chiche bombón. Exacto. Para el 1, 0 el razonamiento es totalmente análogo y opuesto. Como R es 1, el que vale 0 forzadamente es Q. Y como Q vale 0 y S también vale 0... 0 or 0 da 0, negado me da 1. Bien. Hasta acá venimos más o menos bien. Ahora bien, ¿qué pasa si R y S valen 0? Veamos.

Si este y este valen 0, bueno, esta OR en realidad Q va a valer y básicamente lo opuesto que valga esta otra entrada. Porque si esta entrada es 1, 1 OR 0 da 1, negado da 0. ¿No? Y si esta entrada es 0, 0 or 0 da 0, negado da 1. Bien, buen dato. Pero no me ayuda mucho a decidirme qué es, ¿no? Porque, digamos, hay dos situaciones que me dan un valor, ¿no?

Perfecto. Si aplicamos el mismo razonamiento aquí, pasa algo parecido, ¿no? Si Q es 0 y S es 0, Q barra es 1. Y si Q es 1, 1 or 0 da 1, negado a 0, Q barra es 0. Lo que pasa es que esto o esto Estas dos combinaciones son en principio consistentes. ¿No?

Que Q sea 0 y Q barra sea 1 es consistente con que las entradas R y S valgan 0. Que Q sea 1 y Q barra sea 0 son consistentes con que R y S valgan 0. Y entonces, ¿cuánto vale esa lidia? No puedo determinarlo. Por lo menos, solamente basado en el valor de las entradas. Ahí va. Viene por ahí. Lo que dijo el compañero... que se ve que también en la película esta y presume quién es el asesino, es que tenés que saber qué pasaba antes, tenés que saber qué valor tenía antes Q y Q barra para saber qué valor va a tener ahora.

Entonces, la primera conclusión que sacamos con este análisis y antes de pasar a lo que dice el compañero, que en definitiva esta conclusión es previa, la conclusión es esto es ¿Es un circuito combinatorio? No. Bueno, ya hemos dicho que no era, pero lo comprobamos ahora. Efectivamente, esto no es un circuito combinatorio. ¿Por qué? Porque el valor de las salidas no depende solamente del valor de las entradas. ¿Y de qué parece depender? Bueno, el compañero, digamos, se la jugó por una interpretación y dice, depende de lo que pasó antes.

O sea, depende de la historia. Depende del tiempo. O sea, el tiempo entendido como lo que sucedió antes del instante del tiempo que estoy considerando ahora. Sí. A partir de ahí podés conocer la evolución. Exacto. Nosotros vamos a trabajar por ahora y después vamos a explicar por qué. Un ratito nada más. vamos a trabajar con un concepto discreto del tiempo. O sea, no vamos a considerar un continuum en esto, sino que vamos a considerar los tiempos tomados en ciertos instantes

## 00:15:09 – 00:20:07

marcados por pedidos iguales o intervalos de tiempo iguales. Esos instantes los vamos a llamar N. Y entonces voy a considerar las entradas a un tiempo N y determinar Las salidas en el tiempo n más 1. Considerar en realidad entradas y salidas en el tiempo n y determinar las salidas en el tiempo n más 1, que es lo que me interesa. O sea, para tener en cuenta la historia. En los flip-flops la historia alcanza con saber el instante anterior. No es necesario ir para atrás, más que eso. Entonces, las tablas de verdad de los freeflops, en particular, introducen un elemento adicional, que es el tiempo.

Y en forma correcta se escriben así. R en N, S en N, Q en N más 1, Q techo en N más 1. Y entonces... Lo primero, lo que habíamos analizado para estos dos casos. Estos dos casos son independientes del tiempo. Dan uno cero y cero uno. No importa cuánto valía Q y Q barra antes. Es lo mismo. Pero el primer caso que vimos que dependía de qué había pasado antes es este.

¿Por qué? Porque en definitiva. Pensemos lo siguiente, supongamos que yo estaba en el caso R igual 1, S igual 0, ¿no? Por lo tanto la salida era 0, 1. Si yo bajo, paso de 1 a 0, la R me queda 0, 0. En ese caso la salida ¿cuánto va a ir? Va a quedar en 0,1 porque es donde estaba. No hay ninguna razón para que se mueva porque el circuito estaba estable en esa posición. O sea, estaba en una posición lógica y con esa realimentación estaba como trancado ahí.

Si yo bajo, o sea, si yo cambio el R de 1 a 0 y paso a los 2 en 0, no cambia nada. O sea, que queda igual que antes. Y si yo estaba en el 0, 1, o sea R igual 0, S igual 1, pasa algo similar cuando el S pasa a 0. El Q va a quedar en 1 y el Q barra va a quedar en 0. Fíjense a nivel de las comportas NOR. Yo tenía acá el 1, acá el 0, acá tenía el 0, acá tenía el 1. Si yo ahora paso este a cero, no cambia nada porque el cero este está determinado por el uno este. Este uno no afecta. No era necesario.

Si yo paso a cero, me queda el mismo cero de antes. Y el razonamiento inverso es, para el caso de r igual cero es igual uno, es lo mismo. ¿Ok? Entonces, ¿qué quiere decir esto? ¿Cuánto vale qn más 1? ¿Cuánto vale q en el instante n más 1 cuando r y s valen 0 en el instante n? qn. Vale, lo mismo que valía antes. Y q barra, obviamente, vale también lo mismo. Es qn. y Q barra F. ¿Ok?

Bien. ¿Y qué pasa cuando los dos están en 1? Cuando los dos están en 1, este está en 1, Q vale 0, y cuando este está en 1, Q barra vale 0, porque el 1 alcanza para que cualquiera de estos NORs tenga salida 0. Bueno, en realidad lo que sucede es esto. Y ustedes dirán, qué lástima, ¿no?

## 00:20:09 – 00:25:14

Porque hasta ahora venía bárbaro. El nombre que yo le había puesto a la salida, Q y Q barra, se parecían mucho a Q y Q negado. ¿No? O sea que el nombre parecía bien puesto. Pero me estropea todo la última fila, el 1, 1. Porque daría 0, 0. Y en ese caso no se cumpliría que Q es igual a Q barra, a Q barra negado. ¿No? Bien. Se entiende por qué, ¿no?

El primer caso, Q y Q barra, son negados porque son los anteriores. Que corresponden a dos casos donde se cumple la regla. 1, 0, 0, 1. Lo que me estaría estropeando esa, digamos, nomenclatura de las salidas Q y Q barra, sería el último caso. Pero no solo me estropea eso. El último caso, el 1, 1, tiene un problemita adicional. ¿A qué valor pasa o en qué valor queda o cuál es la condición a la que va el flip-flop? Cuando pasamos de R igual S igual 1 a R igual S igual 0. ¿Lo 2, 1, 1? ¿Es posible eso?

¿Lo 2, 0, 0? ¿Es posible eso? Si los dos son 0, este es 1, por lo tanto, este es 0. ¿No? O sea, los 2, 0, 0 no pueden ser, nunca. Por la forma que están entrelazados, los 2, 0, 0, perdón, los 2, los 2, 0, 0 sí pueden ser, lo que no pueden ser es los 2, 1, 1. Los 2, 0, 0 con R igual 0 y S igual 0, ¿pueden ser? 0 or 0 da 0, salida 1. Y si pensamos por acá, cero or cero, cero salida uno. O sea, todo cero no puede ser.

Las entradas y salidas cero, todas, no pueden ser al mismo tiempo porque como están realimentadas, eso me lleva a una inconsistencia. Si yo supongo que con las entradas R igual S igual cero, las dos salidas son cero, llega a una inconsistencia del circuito. Porque esto sí valía. valía que cuando las dos son en cero, una vale cero y la otra vale uno, o una vale uno y la otra vale cero. Eso se cumplía por la forma que están enganchados los dos NOR. Entonces, volvemos a la pregunta. Si pasamos de entradas R igual uno, S igual uno, que dan salidas ambas cero, pasamos a R igual cero, S igual cero, ¿cuánto vale la salida?

¿Por qué? Bien. ¿Y de qué dependería eso? Para la grabación. Lo que dice el compañero que... Digamos, que podrían ser muchas alternativas, porque podría ser uno cero, cero uno, en definitiva, ¿no? O sea que si una pasa a uno, determina la otra en cero, y si la otra pasa a uno, determina la anterior en cero. Pero que en definitiva no sabemos con cuál se va a quedar. Bien. ¿Y qué pensás de qué depende la que ocurre en la realidad?

De un factor físico. Efectivamente. A ver, desde el punto de vista lógico, la respuesta es la salida queda indeterminada. No podemos decir desde el punto de vista lógico a cuál va. Porque tanto 0, 1 como 1, 0 son dos respuestas totalmente válidas y totalmente equivalentes. Que son las únicas combinaciones posibles. Esta y esta. ¿A cuál va? Adopta el flip-flop, no tenemos la menor idea y no podemos determinarlo desde el punto de vista lógico.

Lo que ocurre en la práctica, en la realidad, es que esto está construido con

## 00:25:14 – 00:30:17

comportes. ¿Se acuerdan del famoso tiempo de propagación? El tiempo de propagación no es exactamente el mismo en todo el circuito electrónico. pequeñas variaciones de fabricación de los transistores involucrados en las compuertas, en lo que sea, provoca que hay uno que va a ser un poquito más rápido que el otro. Va a demorar menos en que la salida refleje las entradas. ¿Qué va a suceder? Ese va a ganar. Y va a setear el valor de la salida. ¿No? Y el otro se va a acomodar.

Porque no va a poder... Digamos, ya va a tener una nueva entrada y se va a terminar acomodando el circuito. Entonces, lo que sucede en la práctica es que por un tema físico, la indeterminación queda determinada. O sea, que si conociéramos todo el detalle físico de estos circuitos, nosotros podríamos... Decir cuál es A. Esto sigue siendo lógico. No es el principio de incertidumbre. O sea, no estamos manejándonos en el mundo de la cuántica. Estamos en un mundo de, llamémosle, electromagnetismo clásico.

Lo que pasa es que nosotros en el modelo lógico omitimos toda esa parte de la electrónica y en el mundo lógico me queda determinado. En el mundo físico no. En el mundo físico está determinado. Lo que pasa es que a nosotros no nos interesa trabajar con el modelo físico. Es muy complicado. Tendremos que hacer las ecuaciones, la ley de Ohm, no sé qué, la regla de Kirchhoff, todo un lío espectacular para determinar a dónde va el piflop. Entonces, esa situación, esa tercera, esa cuarta fila de la tabla de verdad me molesta. Molesta realmente. Entonces, lo que...

Se adopta como criterio, como convención, es no se puede presentar a este tipo de FIFLOPS las entradas en uno simultáneamente. Listo. Y entonces, esto de acá es un estado prohibido. Y en resumen, la tabla de verdad de este FIFLOPS queda así. No lo admito. Y como no admito esa situación, no voy a permitir, y eso va a ser un problema, porque no es tan fácil hacerlo, no voy a permitir eso, es que Se va a cumplir, para todos los casos que son aceptados, se va a cumplir que la salida Q barra es la negación de Q.

Con lo cual, la tabla pasa a tener solamente una columna de salida. Ya que me alcanza con decir cuánto vale Q en instante N más 1, porque Q barra es el opuesto, es el complemento. Y así queda la tabla de este FIFLOP. que recibe el nombre de FreeFlop RS o RS básico. El FreeFlop RS Tiene sus entradas R y S con ese nombre, con esa letra, porque la R, ¿qué hace? No, hace un reset. Y la S hace un set. O sea, en inglés, set es asignar un valor. Nosotros lo castellanizamos diciendo setear, que es fijar un valor, dar un valor.

Y reset es asignar. Resetear, volver, se entiende que un reset vuelve a cero las cosas. Vuelve al origen, al inicio, a cero típicamente. De ahí que el nombre de las entradas sean R de reset y S de set. Bien, ¿se entendió el flip flop RS? Este es el flip flop más básico. Su representación es mediante una caja, como todos, simplemente R, S,

## 00:30:20 – 00:35:20

Q, Q techo. Lo que sucede... es que normalmente ustedes no van a encontrar disponibles, o sea, nadie fabrica Free Flops RS con este circuito. ¿Por qué? Bueno, porque está medio complicado eso de asegurar que las entradas nunca van a valer uno en forma simultánea, ¿no? Para poder hacer eso, imaginen ustedes que yo estoy insertando un flip flop de estos, un circuito de estos, en un circuito grande que tiene muchas compuertas y muchas cosas y que, en definitiva, R y S resultan de funciones booleanas aplicadas a un sinnúmero de variables que exigen una cantidad de compuertas y todo lo demás.

Asegurarme que en función de los tiempos de propagación y todo eso, justo R y S nunca sean 1, 1 al mismo tiempo, no está fácil. ¿No? Como diseñar circuitos de ese tipo de una forma compensando retardo de propagación, agregando compuertas, digamos, llamémosle compuertas dummy, que no hagan nada simplemente para agregar retardos y compensar caminos y todo eso, son diseños muy complejos. Son prácticamente inabarcables, más allá de circuitos muy sencillos que uno pueda diseñar. Por eso es que normalmente, y de hecho en nuestro curso solamente vamos a considerar los circuitos que de alguna forma se sincronizan con alguna señal, con alguna variable que va a oficiar de decir, ahora miren las entradas.

No antes, no importa lo que pasó antes, no. Ahora son válidas. Va a dar una sincronización de cuándo los FIFLOPS deben evaluar su entrada. tabla de verdad y setear y colocar las salidas al valor que correspondan a la tabla de verdad. Esos son los circuitos llamados sincrónicos. Los circuitos sincrónicos entonces van a tener una variable, o sea, una entrada, por decirlo así, a todo el circuito, que va a servir para sincronizar los momentos en los cuales se van a evaluar las funciones booleanas de los circuitos combinatorios y evaluar, o sea, evaluar las tablas de verdad de los circuitos combinatorios y evaluar las tablas de verdad de los flip-flops.

Y poner todas las salidas de circunstancia. Exactamente. Es lo que determina cuándo es n y cuándo es n más 1. O sea, típicamente, los circuitos sincrónicos se logran a través de un llamado, una variable, una entrada, una señal de reloj. o de clock, como se dice en inglés. Y típicamente las señales de clock, las fuentes de sincronismo, o sea, lo que permite sincronizar, si yo grafico esa entrada de clock, esto es el clock, Esto es n, esto es n más 1, n más 2 y así.

O sea, en realidad, los periodos, ¿no? Si quieren vamos a hacerlo mejor, para que no crean que solamente es en el 1. Este es n, este es n más 1, este es n más 2 y así. Perdón, vamos a hacerlo bien porque... Acá dibujé un inverso. Vamos a marcar las rayitas en otro lado.

## 00:35:26 – 00:40:27

Vamos a marcar las rayitas en los pasajes de 1 a 0. Esto es n, esto es n más 1, esto es n más 2. ¿Ok? Entonces, típicamente el sincronismo, la fuente de sincronización, corresponde a una señal que varía entre 0 y 1 en forma periódica, a una cierta frecuencia, o sea, con un cierto período. ¿Qué es la frecuencia de una señal o qué es la frecuencia de una variable? La rapidez con el cambio de valor. Ok, perfecto. ¿Y qué es el período de una señal? Una señal repetitiva. Es el tiempo que demora entre que subió y volvió a subir.

Esto de acá es el periodo. ¿Qué relación hay entre la frecuencia y el periodo? Son inversos. Muy bien. Tengan claro ese concepto porque luego lo vamos a explicar mucho más adelante. En el curso vamos a aplicar mucho el concepto de la frecuencia y el periodo y el hecho que son inversos. Bien. Ok, hasta aquí más o menos se entendió, se entendió el flip flop RS, se entendió el concepto de circuito realimentado, lo que nos genera como efecto. Donde de alguna manera aparece un elemento nuevo, aparece el tiempo.

involucrado en la determinación de la tabla de verdad del circuito. No alcanza con las entradas. Necesito saber lo que pasó antes, en el caso de flip-flop, lo que pasó inmediatamente antes. El instante de tiempo anterior en ese tiempo discreto que vamos a utilizar. Y vamos a usar el tiempo discreto porque vamos a considerar exclusivamente en el curso circuitos sincrónicos. Aquellos que tienen una fuente de sincronismo basada en una señal de reloj, que varía periódicamente, con un cierto periodo, es decir, una cierta frecuencia, y que van a ser la base de determinar cuándo las entradas se deben considerar válidas.

Detalle. No es... El reloj no determina cuando las entradas son válidas, determina cuando se consideran válidas. Si yo estuviera trabajando en un diseño de un circuito real, me debería cuidar que, a ver si alguien logra razonar qué me debería cuidar, Exacto. ¿Y eso de qué depende? ¿Y por qué depende del circuito? Exactamente. O sea, el otro tiempo que hemos hablado hasta ahora, ¿cuál es?

El tipo de propagación, ¿no? Si yo digo, ahora las entradas son válidas, ¿no? Y dentro del período del reloj digo, ahora de vuelta son válidas, pero en el medio las entradas fueron calculadas a partidas anteriores y tuvieron que atravesar una serie de compuertas, bla, bla, bla, que tienen un cierto tiempo de propagación. Si la suma de tiempos de propagación de las comportas involucradas en el camino más largo para que las entradas que estaban en N afecten las entradas, las salidas de N más 1 y logren ser las entradas de N más 2, si no logré que el periodo de la...

Digamos que, mejor dicho, al revés. Si no logré que el tiempo de propagación de todas las comportas que tuve que atravesar fuera menor que el período de la señal del reloj, ¿qué va a pasar? Van a tomar como válidas entradas que no son válidas. Porque no responden a la función lógica que implementa el circuito. ¿Por qué? Porque lo estoy cambiando muy rápido. ¿Se acuerdan que les dije, les comenté en su momento? que el tiempo de propagación era muy importante y por eso no se podía hacer tantas cascadas. ¿Por qué? Porque me afectaba a qué tan rápido podía cambiar las cosas.

Y, bueno, efectivamente aquí tenemos.

## 00:40:29 – 00:45:28

La velocidad del reloj, la frecuencia del reloj, a mí me interesa que sea muy alta porque eso me va a permitir hacer más cosas por unidad de tiempo. Pero, sin embargo, no puede ser demasiado alta porque si no, El tiempo de propagación no me va a dar para que las entradas del instante siguiente hayan sido correctamente computadas, correctamente determinadas. ¿Se entiende? ¿Ok? Bien, bueno. Vamos a ver ahora la aplicación del sincronismo a los FIFLOPS RS y vamos a ver como primero el RS sincrónico. Vamos a dibujar cómo sería un circuito de un RS sincrónico Adelantando que hay dos modos de sincronismo, pero vamos a dibujar el circuito para entender por qué hay dos modos de sincronismo.

Podemos presentar. El ERS sincrónico está conformado por un ERS estándar, el que ya vimos. y dos compuertas AND que reciben la R, la S, junto con una entrada adicional en ambas AND que se llama G. G de gate o compuerta. También se llama entrada de control. ¿Cuál es la función de G? Fíjense en que Si G igual 1, ¿qué sucede? R y S actúan. Y si G es igual 0, ¿qué sucede? Las entradas al free flop real, digamos, están en 0, las dos.

Con lo cual, está en el modo memorizo. Con lo cual, Q y Q barra no cambian. Quiere decir que a través del agregado de estas dos ANDs, lo que sucede es que el FIFLOP va a considerar el valor de R y S solamente cuando G valga 1. Esto se llama sincronismo por nivel. ¿Por qué se llama sincronismo por nivel? Porque mientras la entrada G esté en 1, en el nivel 1, las R y S impactan en las salidas. Bien.

Esto es un adelanto sobre lo que teníamos. Sobre aquello. Y esto se representa así. Le agregamos a la cajita R, G y S. Tenemos Q y QI. ¿OK? Es un adelanto, pero todavía no del todo perfecto, o mejor dicho, no tan útil, porque mientras el reloj esté en 1, que ocurre típicamente durante mucho tiempo, de hecho, normalmente se usa como reloj una onda cuadrada, una onda cuadrada está al mismo tiempo en 0 que en 1.

## 00:45:30 – 00:50:28

Y si yo tengo tanto tiempo, tanto como la mitad del período en 1 la señal, asegurarme que mientras esté la señal de clock en 1, no pasen por 1, 1, está medio complicado. Entonces, existe otra forma de sincronismo que no vamos a dibujar el circuito, en realidad lo vamos a dibujar sobre el final de la clase, que se construye de otra manera, pero que implica el sincronismo por flanco. Y en este caso se dibuja así. Se le dibuja una especie de triangulito a la entrada que va a ser el sincronismo. Y significa lo siguiente.

Las entradas van a ser consideradas válidas y por lo tanto se va a aplicar la tabla de verdad que corresponde al FIFLOC solamente en el momento en que la entrada CLK, de clock, la entrada de reloj, Cambie de 0 a 1. En la transición, en el flanco ascendente de la señal de reloj. Entonces, fíjense en que está en forma mucho más precisa definido el momento en que yo voy a considerar las entradas válidas. En el sincronismo por nivel, durante casi un, digamos, en realidad durante la mitad del período prácticamente, si usamos onda cuadrada, estamos considerando válidas las entradas.

Mientras que en el sincronismo por flanco, solamente en ese pequeño instante de transición entre el 0 y el 1. ¿Ok? ¿Se entiende? Por ahora es medio mágico esto, pero después vamos a ver cómo se hace. No es tan difícil. ¿Se entendió? ¿Sí? Ah, perdón, sí. Gracias. Una aclaración adicional.

Típicamente cuando tenemos sincronismo por nivel, a la entrada se llama, como decíamos hoy, con puerta, gate, control. Y cuando tenemos sincronismo por flanco se llama clock a la entrada. Aunque la fuente sea siempre la misma señal cuadrada de sincronismo, como que aplica en modo distinto por esta característica de que en un caso responde al nivel y en otro caso responde al flanco, es que los nombres que se le dan a esas entradas son de, digamos, son distintas. G, digamos, control, entrada con puerta y la otra es clock.

Bien, ahora vamos a ver otro tipo de flip flops Que normalmente los que vamos a ver a continuación, se implementan solamente... Sí. Las entradas. No. No, porque es esto. Fíjate que yo lo que voy a hacer es, yo tengo esta onda cuadrada. La pregunta del compañero fue, si en realidad el tiempo del CLK arriba vale poquito tiempo. La respuesta es no, porque en realidad yo puedo tener una onda cuadrada igual, que está al mismo tiempo en 1 y en 0, y como esto responde solamente a la transición de 0 a 1, no me importa cuánto tiempo está en 1.

## 00:50:30 – 00:55:29

En el sincronismo por nivel sí me preocupa cuánto tiempo está en 1, y yo tendría a usar... no ondas cuadradas, sino yo preferiría en este caso usar ondas que fueran bien finitas, ¿no? Tratando de minimizar el tiempo en el cual las entradas van a ser evaluadas. ¿Ok? Esas ondas bien finitas, esas señales bien finitas, no son tan sencillas de conseguir. Se pueden hacer, pero no son tan sencillas de conseguir. Es mucho más sencillo conseguir una onda cuadrada. Por eso se usa el flanco.

¿Ok? Bien, entonces, dijimos que vamos a ver otros tipos de FIFLOP. Sí, perdón. Sí. Perdón. Al mismo tiempo, el 1 y 0, ¿de dónde? No, no, no. Ah, sí, sí, esto. Espérame. La pregunta del compañero es, no entendió que está al mismo tiempo en 1 y 0.

En realidad yo si dije eso, dije mal. Están el mismo tiempo en 1 y en 0. Este tiempo de acá y este tiempo de acá son iguales. Una onda cuadrada se llama aquella en la cual el tiempo en que está en 1 coincide con el tiempo que está en 0. Capaz que me trabuqué un el por... Al, por él, o algo así. En, por él. Bien. Entonces, decía que los flip-flops que vamos a ver a continuación se implementan típicamente en modo flanco.

Reloj, o sea, entrada de control por flanco. Sincronismo por flanco. Ok. Vamos a ver primero el flip flop D o tipo D. El flip flop D consiste básicamente en un flip flop RS al cual le vamos a colocar... Me quedó un poquito...

El siguiente circuito. O sea, el circuito interno del filtro óptico D es este. Bueno, razonemos. Sí. Sí, claro. No, el clock lo que sirve es para sincronizar. El problema de sincronizar siempre lo tenés. O sea, yo lo presenté por la necesidad de evitar el 1-1. Pero en realidad... Sincronizar los circuitos siempre lo precisás porque tenés el problema de los tipos de propagación variables. Entonces, siempre vas a precisar un reloj.

A ver, para que no se tomen las cosas que digo al pie de la letra. Se podrían diseñar circuitos sin reloj. Lo que pasa es que es de un grado de dificultad tan grande que nadie lo hace. Todo el mundo diseña circuitos, digamos, por lo menos circuitos lógicos con reloj. porque el diseño es mucho más grande, mucho más simple. Asumiendo ciertos parámetros y conociendo los tipos de propagación involucrados, uno puede saber, por ejemplo, hasta qué frecuencia de reloj puede ir y que el circuito funcione de acuerdo a la función lógica que vos dijiste que iba a ser. Entonces, el sincronismo no es solamente para evitar el 1-1. El sincronismo es para poder diseñar circuitos confiables.

## 00:55:33 – 01:00:35

Claro, pica para todos los circuitos. Lo que pasa es que acá fue la primera vez que se hizo evidente por qué lo precisábamos. Lo introdujimos en este momento por eso, porque si bien habíamos adelantado que estaba el problema del tiempo de propagación, el problema de que eso me iba a afectar de alguna forma qué tan rápido podía cambiar y todo eso, Como queda más claro, cuando vimos el problema del 1-1 del RS, queda más evidente que, bueno, tengo un problema ahí. Y el problema puede afectarme seriamente. Entonces, tengo que tomar alguna acción. Bueno, la acción es diseñar circuitos sincrónicos. De hecho, a ver, ¿llevan reloj?

Sí, implícito. Porque los circuitos combinatorios no tienen reloj en sentido estricto. ¿Por qué? Porque en realidad los que vos tenés que de alguna manera determinar son el momento en que vos definís evaluar. En el circuito combinatorio lo mismo que hace es la salida va a valer en el flanco del reloj. Listo. O sea que no va a valer en otro momento. Bien. Bueno.

El compañero en su observación ya nos adelantó algo. En este ejemplo, R y S son siempre negados. Con lo cual, de la tabla de verdad original del RS, la primer fila no va. La última fila no va. Entonces, en realidad, tengo solamente dos situaciones. DN o vale 0 o vale 1. ¿Y cuánto vale qn más 1? Bueno, si vale 0 de n, r vale 1 y s vale 0. ¿Cuánto vale qn más 1? ¿1? Es un reset, ¿no? Si yo no me acuerdo mal, si dije bien.

0, ¿no? Ah. ¿Estamos de acuerdo? El reset. El reset está en 1. O sea, si D vale 0, R vale 1 y S vale 0. Cuando R es 0 y S es 1, ¿cuál es la salida del RS? Cuando R es 1 y S es 0. Porque, a ver, estoy en este caso. D vale 0. Si D vale 0, R ¿cuánto vale? 1.

Y S vale 0. Estoy en el caso 1, 0. La salida era 0. ¿No? Y si D vale 1, R vale 0, S vale 1, vale 1. O sea, el flip-flop tipo D lo que hace es acordarse qué valor había en la entrada en instante anterior. definiendo por instante el momento en que sube el reloj y se mantiene en ese valor durante todo el periodo del reloj hasta que vuelva a subir y en ese caso se fijará el nuevo valor, si es que cambió, que haya en la entrada y eventualmente la salida va a cambiar.

¿Qué les parece o qué les suena familiar este free flop tipo D? ¿Qué es lo que hace? Es una memoria. Dice el compañero, ¿es como una memoria? Yo digo exactamente, es una memoria. Una memoria de ¿cuántos bits? Un bit. El free flop tipo D es la base del bit de memoria. Si yo quiero almacenar algo en el flip-flop, quiero recordar algo, lo que tengo que hacer es poner ese algo en D y hacer que suba la entrada de control, la entrada de reloj. Ustedes me dirán, si yo alimento el clock con una onda cuadrada, bueno, está bien.

No puedo alimentar el clock en ese caso con una onda cuadrada, tengo que... alimentar con una onda cuadrada y con ciertas, digamos, controlando esa onda para que impacte o no en el clock en función de si quiero o no guardar algo en el flip-flop. En definitiva, la propiedad de recordar lo que yo quiero que recuerde, la puedo cumplir poniendo lo que quiero que guarde y subiendo de 0 a 1

## 01:00:36 – 01:05:34

en ese momento la entrada de clock. Por lo tanto, el filtro de tipo D es la unidad básica de almacenamiento, la unidad básica de memoria. ¿Se entiende? ¿Sí? Bien, a continuación vamos a ver el free flop T. El free flop T por ahora no vamos a ver el circuito interno, simplemente vamos a dar su tabla de verdad. La tabla de verdad de Free Flop T... Perdón. Es así.

Si la entrada está en 0, Qn más 1 vale Qn. Y si la entrada está en 1, Qn más 1 vale el complemento de Qn. O sea, es un flop medio aburrido, porque si le pones la entrada a c, no hace nada. Y si pones la entrada a 1, se pasa cambiando. Hace flip, flop, flip, flop, flip, flop. De ahí el nombre del flip, flop. Algo que se suele usar también, además de las tablas de verdad para los flip-flops. Sí.

Bueno, buena pregunta. El compañero dice, pregunta, ¿por qué la necesidad de tener flip-flops que tengan el Q y el Q negado? O sea, ¿por qué están las dos salidas? Si en realidad el Q negado se obtiene del Q, básicamente negándolo. La razón quizás la vayamos a entender cuando usemos los free flow para hacer otro tipo de circuitos secuenciales. Donde claramente vas a hacer participar las salidas directas y las salidas negadas. Y ahí conviene no aumentar la cantidad de comportas por el tema de propagación y demás. Y por eso es que en general, en general, los fabricantes de...

de free flops te hacen o te generan las dos salidas para que tengan en el mismo nivel, digamos, de comporta. Decía que además de la tabla de verdad, se suele especificar los free flops a través de lo que se llama la ecuación característica o la ecuación que la define. Que básicamente es decir o expresar Qn más 1 como una expresión algebraica de la entrada. Si yo quiero encontrar la ecuación característica del flip-flop tipo D, Qn más 1, ¿cómo es en relación a Dn? Es directamente Dn, o bien señalado en G. Esta es la ecuación característica que en definitiva es una forma alternativa de escribir la tabla de verdad.

Estoy escribiendo lo mismo, solamente hay que tener como una expresión algebraica. Para el free flow tipo T, ¿cuál sería la ecuación característica? Qn más 1. ¿Cómo sería en función de la entrada T?

## 01:05:42 – 01:10:42

¿Sí? ¿Sí? TNQN negado. ¿No? Es un exhort, sí. Entonces, la ecuación característica del free-flop tipo D queda muy sencilla. Qn más 1 es dn y la del free-flop tipo T es un poquito más compleja porque dice tn negado por Qn or tn por Qn negado. Nuevamente son lo mismo. Yo puedo especificar el free-flop a través de su tabla de verdad o lo puedo especificar a través de su ecuación característica, su expresión algebraica equivalente.

¿De acuerdo? Bien. ¿Hasta aquí se va entendiendo esto? Bueno. Entonces, si hasta aquí se entendió, podemos encarar el más complicadito de los FIFLOPS que vamos a ver. Pero también el más potente y más interesante. Me estoy refiriendo al Free Flop JK. El Free Flop JK está construido en base a dos Free Flops RS sincrónicos por nivel.

conectados en cascada. Y a su vez, realimentando las salidas a las entradas de una manera particular. Entonces, el filo JK es esto, ¿no? Tiene su entrada clock, su entrada J, su entrada K. y vamos a tratar de encontrar como siempre su tabla de verdad. Observemos primero Los dos FreeFlop RS con entrada de control por nivel G. Entrada G en ambos casos.

Conectadas a la entrada de Clock del FreeFlop JK. Que tiene la propiedad de que está alimentando en forma directa la entrada de control del primer FreeFlop. Llamémosle FreeFlop número 1. y en forma negada la entrada de control del segundo flip flop. A su vez, las entradas J y K no alimentan directamente el primer flip flop, sino que tienen un AND de J con Q barra y de K con Q. ¿Se entiende cómo está planteado el circuito? ¿Sí? Bueno.

La forma que están conectados los dos Free Flop RS y la forma que tienen su entrada de control por nivel conectadas con la entrada de control del Free Flop JK hacen que se cumpla una propiedad. ¿Qué propiedad imaginen ustedes que se cumple? ¿Qué sucede con el segundo Free Flop?

## 01:10:48 – 01:15:52

Hay dos cosas que suceden con el segundo flip flop. Las dos muy interesantes. No. Bueno, el resultado final es ese. Pero, pará. Vamos un poquito antes. Sí. Se puede decir de la siguiente manera. Cuando este FIFLOP está habilitado, este no está habilitado y viceversa. ¿Y eso qué genera? Genera que las entradas de este FIFLOP, ¿cómo son?

Mientras G está en 1, este G, el G del 2 está en 1, o sea, el clock está en 0. Mientras el clock está en 0, ¿cómo son R y S del 2? Opuestas y constantes. por ser la salida Q y Q barra, son opuestas y constantes. Por ahora estamos asumiendo que R y S, estos R y S, no pasan por situaciones como el 1, 1. Por ahora estamos suponiendo eso, lo cual vamos a ver que se cumple. La primera observación, entonces, que la forma de conexión que tienen estos dos FIFLOPS R y S hace que Las entradas al free-flop 2 sean estables, ¿qué quiere decir? Valen siempre lo mismo mientras g vale 1 y son opuestas ambas.

Con lo cual no estamos ni en la fila 1 ni en la fila 4 de la tabla de verdad. ¿En cuál estamos? ¿Estamos en la r igual 0, s igual 1 o en la r igual 1, s igual 0? Con lo cual, Q y Q' van a estar en oposición. Una va a ser 1 y la otra va a ser 0 o 0 y 1. Bien, esa es la primera observación que tenemos. Bien, empecemos entonces teniendo en cuenta eso, a imaginarnos qué pasa en las distintas combinaciones de J y K. Analicemos por ejemplo el caso J igual K igual cero, ambos en cero. ¿Qué pasa cuando J y K valen 0?

El R y el S del primer flip flop valen 0. Con lo cual, el flip flop número 1, ¿en qué lugar de la tabla está? Está en la primera fila y la primera fila significa recordar lo último que había. ¿No? Y por lo tanto, las salidas, ¿cómo son? Qn más 1 es igual a Qn, ¿no? Y si Qn más 1 del flip-flop número 1 es igual a Qn, o sea, se mantiene, ¿qué va a suceder con la entrada R y la entrada S de este flip-flop cuando el clock cambia?

Van a ser las mismas que antes. ¿No? Nada cambió. Si no cambió el flip-flop número 1, las salidas del flip-flop número 1 se mantienen incambiadas. Por lo tanto, las entradas del flip-flop 2 se mantienen incambiadas. Si las entradas del flip-flop 2 se mantienen incambiadas, ¿qué sucede con las salidas del flip-flop número 2? No cambian. Como dice el compañero por ahí. Y por tanto, Qn más 1, ¿cómo va a ser? Va a ser Qn.

Va a ser lo que había antes. Bien. Vamos ahora a ver el siguiente caso. Vamos a suponer... La segunda fila, vamos a analizar el caso J igual 0, K igual

## 01:15:52 – 01:20:51

1. Y vamos a suponer por un momento que Qn, esto siempre es n, instante n, instante n, Qn era 0. Perdón, vamos a... Qn... No, Qn vale 1. Primer análisis vamos a hacerlo con Qn en 1. Bien. Entonces, si J vale 0, K vale 1 y Qn... Vale 1.

¿Cuánto va a valer qn más 1 en este caso? Bien, veamos. ¿Qué sucede? Si j vale 0, ¿cuánto vale el r del primer free-flop? 0. Si k vale 1, s va a depender del valor de q. Como q vale 1... 1 o AND 1 va a ser 1, por lo tanto voy a estar en el caso que el R1 vale 0 y S1 vale 1. ¿Esto qué es? Para el FIFLOC número 1.

Es un SET. Entonces esto implica Que el Q1. N más 1. Es 1. ¿No? Es un set. Ahora bien. El Qn más 1. O sea, el instante inmediatamente. Siguiente. Es cuando.

Esta entrada. Deja de valer 1. Es en ese momento. Es la última vez que se consideran las entradas. Cuando el clock. que apunta aquí al G del flip-flop número 1, deja de valer 1, el Q se mantiene en ese estado. 1, 0. Ahora, al pasar eso, clock de 0 a 1, la entrada G del número 2 pasa de 0 a 1. Por lo tanto, el flip-flop número 2 va a reaccionar al valor de ese momento de las entradas que van a ser 0.

0, perdón, es un set. 1, 0. Un 1 acá, un 0 acá. Por lo tanto, ¿cuánto vale qn más 1? Es un reset, vale 0. ¿Se entendió esto? ¿Va de vuelta? Dije J igual 0, R vale 0, K igual 1 y como Q vale 1, S vale 1, este FIFLOCK va a ser un SET y al momento en que el CLOCK cambie de 1 a 0, Esta entrada del 2 va a cambiar de 0 a 1 y va a ver que en sus entradas, que son estables, no cambian más, porque el fiflor número 1 ya pasó a recordar, valen 1, 0.

Como son 1, 0, es un reset. Como es un reset, la salida del fiflor número 2 pasa a valer 0, que es justamente la salida del JK. Bien. En forma análoga vamos a hacer el caso Jn igual 1, Kn igual 0 y Qn igual 0. La pregunta es ¿cuánto vale Qn más 1 en este caso? Bueno, vamos a ver qué pasa acá. K igual 0 significa que el S vale 0 porque 0 o cualquier cosa da 0. S1 es 0.

Y R1 ¿cuánto vale? J es 1.

## 01:20:54 – 01:25:58

Y Q barra da 1. 1 and 1. Es un 1. R1 vale 1. Por lo tanto, U1, n más 1, ¿cuánto vale? Es un reset. Vale 0. El R es 1. O sea, la salida del primer flip-flop, como su entrada es 1, 0, R igual 1, S igual 0, tiene salida 0, 1.

Cuando clock pase de 1 a 0, resulta que el G va a ver en su entrada lo siguiente. Va a ver 0, 1. Eso es un set. Por lo tanto, la salida del 2 va a ser 1, 0. La respuesta de Qn más 1 es 1. ¿Me siguieron? ¿Sí? Bueno, y ahora vamos a ver los casos que son un poquito más complicados. Vamos a ver J igual 0, K igual 1, UN igual 0 y la pregunta es la misma.

¿Cuánto vale UN más 1? Bueno. Si j igual 0, r vale 0. O sea, el r del primer flip-flop vale 0. O sea, r1 vale 0. Si k es 1 y q es 0, s1 también vale 0. Por tanto, ¿cuánto vale q1n más 1? Vale q1n.

Lo mismo que había antes. Bien. Ahora bien, este de acá tiene lo mismo que había antes. Por lo tanto, el 2, ¿qué tiene? Tiene lo opuesto. Si este tiene lo mismo que antes, las entradas del 2 son las mismas que antes. Por lo tanto, las salidas del 2 son las mismas que antes. El 1 no cambia. Pero como no cambia el 1, tampoco cambia el 2. ¿Se entiende?

Mismas salidas para el 1, lleva como consecuencia mismas salidas para el 2. Por lo tanto, Qn más 1 es 0. Completé el caso J igual 0. k igual 0, bueno, k igual 1. De igual manera, vamos a ver el caso j igual 1, k igual 0, qn igual 1, y nos vamos a preguntar de nuevo cuánto vale qn más 1. Vamos a ver cuánto vale r1, s1, y consecuentemente cuánto vale q1n más 1. A ver en este caso, como K vale 0, S vale 0. Como J vale 1, pero Q vale 1, por lo tanto Q barra vale 0, R también vale 0.

Entonces R1 vale 0, S1 vale 0 y por lo tanto ¿cuánto vale Q sub 1 N más 1? Esto significa que las salidas del free-flop número 1 no cambian. Está memorizando. Son iguales que las anteriores. Como las salidas del free-flop número 1 no cambian, las entradas del free-flop número

## 01:25:58 – 01:30:54

2 tampoco cambian. Y si las entradas no cambian, las salidas tampoco. Por lo tanto, ahí hemos supuesto que Qn valía 1 y concluimos que Qn más 1 vale lo mismo, vale 1. Entonces, el caso 1, 0, la salida es 1. Hasta aquí, esa tabla de verdad, ¿a qué se parece? ¿A qué otra tabla de verdad que vimos? A la del RS, ¿no? El RS, si sus dos entradas, R y S, valen 0, la salida permanece incambiada. Si valen 0, 1, da al revés. O sea, el K sería el reset, ¿no?

Si una de ellas, la R, en este caso la K, vale 1 y la otra 0, pasa a 0. Y si una de ellas vale 1 y la otra 0, en este caso la J que sería la S y la K que es el 0, vale 1. O sea, es muy parecido al RS haciendo R igual K y J igual S. Ahora bien, la gran diferencia que tiene el JK con el RS es que admite y es consistente cuando ambas entradas son 1. Y vamos a ver entonces qué pasa cuando ambas entradas son 1. Entonces, si suponemos jn igual 1, k sub n igual 1 y q sub n igual 0, la pregunta es ¿cuánto vale qn más 1? Bien, si j y k son 1 ambos, y ahí supuse que q sub n es 0...

q sub n barra es 1, con lo cual j igual 1 and 1 del q barra me da que r1 vale 1. Como k es igual 1 y q vale 0, el and k, qn me da 0. Entonces ese 1 es un 0. Casi no escribe. Y por tanto eso es un reset del fichero óptimo 1, por lo cual q1n1 ¿cuánto da? Da 0. Y si qn1 da 0...

Q1 negado va a dar 1, por lo tanto las entradas del flip-flop número 2 cuando cambia el clock van a ser 0, 1. Van a ser un set. Con lo cual, Qn más 1 va a ser 1. Vamos a ver ahora el otro caso. Si esto es todo igual, pero Qn es 1. Vamos a preguntarnos de vuelta cuánto da qn más 1. En este caso es el inverso de anterior, con lo cual lo que se puede esperar es que pase lo que? Lo opuesto de lo anterior, ¿no? O sea, ahora el que va a ser 1 es s1 porque corresponde a k igual 1 y a q igual 1 y r1 va a ser 0.

R1 es 0, S1 es 1, por lo que Q1n más 1 es ¿cuánto? Es un set, es 1. Si tengo un 1 aquí y un 0 aquí, las entradas cuando cambia el clock van a ser 1, 0, es un reset. Con lo cual Qn más 1 va a ser un 0.

## 01:30:59 – 01:35:59

Bien, entonces, en ambas casos, cuando j es k y k son 1, la salida está perfectamente determinada. No tengo ningún problema en consistencia. Si el q valía 0 pasa a valer 1 y si el q valía 1 pasa a valer 0. Por lo tanto, la tabla de verdad la completo con qué? QN complemento. Porque, a ver, muy buena la observación. La pregunta del compañero es, ¿por qué si usamos circuitos con compuerta G, o sea, que son sincrónicos por nivel, la entrada del JK es clock, que sería por flanco?

Porque en realidad... ¿En qué momento de este circuito se evalúan o se tienen en cuenta las entradas J y K? Cuando el clock cambia de 0 a 1. Porque en realidad Q y Q barra, las salidas del free flop, están estables mientras clock vale 0. Porque, digamos, el free flop número... Perdón. Cuando clock vale 1, las salidas... están estables, porque su entrada de control vale cero. En realidad, hay una observación.

Así como está dibujado el circuito, cambian del 1 al 0. En realidad, la explicación es más fácil haciéndolo así. El circuito real tiene una negación distinta. O sea, pone el negado en el primero y el directo en el segundo. Pero es más sencillo analizarlo de esta manera. Entonces, si ustedes se fijan, las entradas Q y Q barra de estas AND están estables mientras este reloj está en 1. Y las salidas de este free flow número 1 entonces van a responder a las variaciones que puedan tener J y K mientras esta entrada de arreglo esté en 1.

¿Ok? Y cuando esta entrada de arreglo pase a 0, en ese momento las salidas Q y Q barra del primer free flow no cambian más. Y son esas las que determinan los nuevos valores de Q y Q barra del 2, que son a su vez el Qilq barra del Fiflo JK. Entonces, lo que me interesa saber nada más es cuánto vale en JK el momento en que esta entrada clock pasa de 1 a 0. En realidad, el circuito, y por lo tanto también se representa de esta manera, el JK es con entrada flanco ascendente. El triangulito escrito así significa flanco ascendente. J K Q igual.

¿Se entendió entonces por qué a partir de dos feedflops o de dos circuitos que son sincrónicos por nivel logramos construir un sincrónico por flanco? Bueno, se construyen así. O sea, dos circuitos por nivel, podés construir uno por flanco. Bien, así como hicimos la ecuación del flip-flop JK, perdón, el flip-flop D y el flip-flop T, vamos a hacer la ecuación del JK. Entonces, para hacer la ecuación del JK, vamos a escribir su tabla de verdad completa, no la reducida, porque la reducida no nos permite hacer mucha cosa. En el caso del T, sí era fácil, acá no. Hacemos JN, KN, QN y ponemos QN más 1.

0, 0, 0, 0, 0, 1. 0, 1, 0, 0, 1, 1. 1, 0, 0, 1, 0, 1. 1, 1, 0 y 1, 1, 1.

## 01:36:01 – 01:41:01

Cuando las entradas son 0 dijimos que Q es Q barra. Q es QN. QN más 1 es QN. Con lo cual a cada 0, a cada 1. Cuando JA vale 0 y K vale 1, dijimos que la salida vale 0 en ambos casos. Cuando JA vale 1 y K vale 0, dijimos que la salida es 1 en ambos casos. Y cuando ambos son 1, dijimos que la salida es opuesta. Entonces la tabla de verdad completa es así. Si yo hago Carnot para minimizar esa expresión. Y acá pongo J, K y Q.

El 1 lo tengo en el 0, 0, 1, acá. Lo tengo en el 1, 0, 0, acá. Lo tengo en el 1, 0, 1, acá. Y en el 1, 1, 0, acá. entonces agrupó así y así y por lo tanto qn más uno es este término acá el que no cambia es jn y qn negado y este de acá que el que no cambia es kn negado por qn Esta es la ecuación característica del flip-flop JK.

Sí. El que no cambia es KN, ¿no? KN barra. Y si no cambia, no sería el que va. El que va. No cambia K y está negado, si querés. No, si es acá. O sea, estoy en este término. La variable que no cambia, J cambia. No cambia K y está negado, por lo tanto va. Y no cambia Q, que está directo, porque vale 1.

Cuidado, cuidado acá. No usen la ecuación para recordar el circuito. Porque la ecuación se parece mucho al circuito. pero hay una diferencia sustancial. ¿Cuál es? No, bueno, el reloj, por supuesto. No, ¿qué pasa? Uno mira esa ecuación y dice JQ barra, JQ barra es este. No, dice, ah, la otra es KQ negado. No. No.

La ecuación es K barra funegado. Así que ojo con deducir visualmente la ecuación mirando el circuito. No es directo. ¿No? Mucha gente se equivoca con eso porque se acuerda una de las dos cosas y le erra al deducir la otra en forma directa, ¿no? Preguntas? Se entendió hasta ahora? El flip flop JK es un flip flop muy interesante porque recibe el nombre de flip flop universal.

Por qué? Porque con el JK puedo construir cualquiera de los otros Free Flop que vimos. De hecho, para construir el RS, ¿cómo hago? Acá pongo el R y acá pongo el S. Con la ventaja adicional que no tiene problema con el 1, 1. O sea que con el 1, 1 hace algo. Consistente. El frigio óptico D.

## 01:41:04 – 01:46:03

El frigio óptico D lo que hago es J igual D K igual D negado. Ustedes se acuerdan que el fisiop tipo D se construía haciendo D igual S y R igual denegado. Como J sale al revés, o sea, tengo que hacer en el J poner el D y en el K poner el denegado. ¿Y cómo sería el T? Directamente hago J igual T, K igual T. Si se fijan en la tabla de verdad, el T cuando era cero recordaba lo que estaba antes.

Cuando hago J igual K igual T, ambas entradas son cero, queda Qn más 1 igual Qn. Pero si ahora hago... J igual K igual T igual 1. Estoy en la última fila de la tabla de verdad. Y Qn más 1 es lo opuesto de Qn. Que es lo que hacía el T. Entonces, el mismo feedflop JK conectado de tres maneras distintas logra comportarse como los tres feedflops que ya vimos. ¿Preguntas hasta acá? ¿Se entendió? ¿Sí?

Bien. Los Free Flops, además de tener las entradas que hemos visto, en el caso del JK, la entrada J, la entrada K, la entrada de Clock, en el caso del D, el D y el Clock, en el caso del T, el T y el Clock, tienen alguna entrada adicional. En particular hoy, Mencionaban ustedes por allí de que se necesitaba un valor inicial de los circuitos muchas veces, porque si los FIFLOPS, por ejemplo, el RS o el JK arrancan en 0,0 sus entradas, tienen que recordar lo anterior. ¿Y qué es lo anterior?

Cuando yo energizo por primera vez el circuito, no sé qué es lo anterior. Y nuevamente, dependiendo de cómo sea el circuito electrónico, va a quedar un cierto valor que va a estar memorizado, digamos. Ese valor, de vuelta, no está determinado en el momento inicial, en el T igual cero, que es cuando yo aplico energía eléctrica a mis circuitos. Para evitar esa incertidumbre, para evitar esa situación no deseada de no conocer el estado inicial de los circuitos, en particular de los feedflops, es que se le agregan entradas asíncronas que se llaman preset y reset.

También se llaman clear. Clear. Clear, Reset, Reset, Set, Clear, Reset, Reset. Depende del fabricante, le pone nombres distintos.

## 01:46:05 – 01:51:08

Estas entradas son asíncronas. ¿Qué quiere decir esto? Al contrario de las entradas J, K, T y D, que solamente se considera su valor al momento del flanco, o al momento de la entrada de control en 1, si es por nivel, y en particular al momento del flanco, cuando es por flanco. O sea, son entradas sincrónicas. Las entradas de clicker y de set, o de preset, o como quieran llamarlas, son asincrónicas, actúan sobre la salida En cualquier momento y mientras estén en el valor que corresponde.

Típicamente esas entradas son negadas. Por lo que el esquema del FIFLOCK, vamos a considerar por ejemplo el JK. Es J, el CLOCK aquí. El K aquí. El Q barra. Y acá tienen la entrada... Esta podría ser la llamada clear y esta es la set. Entonces, mientras la entrada clear esté en cero, clear igual cero implica q igual cero, q techo igual uno.

y la entrada Z en cero significa Q igual uno, Q techo igual cero. La razón por la cual tienen lógica negada O sea, no son activas, se llama activas en cero porque cumplen su función cuando están en cero. La razón es una razón electrónica, en realidad, que es que la mayoría de circuitos, cuando no se conecta una entrada, o sea, se la deja sin cablecitos a otra conexión, el circuito asume que es un uno. O sea, electrónicamente se considera como si fuera un uno.

Con lo cual, si las entradas fueran activas en 1, o sea, cumplían la función cuando valen 1, clear o set, si yo las dejo desconectadas, me haría un lío terrible porque estarían siempre actuando. Entonces, al ser negadas, solamente si las pongo a cero a propósito, hacen su función. De más está decir que no puedo poner clear en en cero al mismo tiempo que el set en cero. Tengo que elegir una de dos. Típicamente, al momento de diseñar mi circuito, yo voy a elegir si el valor inicial que quiero es un cero o el valor inicial es un uno.

Si es un cero, uso la entrada de clear y la entrada de set o la dejo libre o la conecto a la fuente para que sea un uno puro y no me moleste. Y si quiero tener un 1 en ese flip-flop, hago al revés. Uso la set. Y se hace eso con una entrada que normalmente tiene todo circuito, además de entrada de clock, todo circuito general, un circuito diseñado con múltiples comportas, flip-flops y todo tipo de cosas, tiene una entrada llamada entrada de reset. Esa entrada de reset típicamente se conecta a una señal que genera la fuente de alimentación que se llama Power Good. Que es una señal que me genera la fuente de alimentación que me dice cuándo el voltaje de la fuente de alimentación es estable y puede alimentar correctamente el circuito.

Y ese Power Good lo que hace es que me mantiene en cero los feedflops hasta que toda la fuente esté estable y ya pueda empezar a trabajar bien. Y entonces me mantiene a cero o el clear o me mantiene a cero el set en función de lo que quiere hacer con eso. Nosotros usualmente vamos a llamarle a esa entrada, entrada de reset, porque cumple la función de resetear el circuito. Resetear el circuito significa volverlo a su condición inicial.

## 01:51:10 – 01:56:14

Lo de que normalmente está conectado al power good es para que haya un reset al inicio cuando se enciende la máquina. También puedo tener un botoncito de reset de mi circuito para poder empezar de vuelta cada vez que quiera. Y esa entrada reset se conecta o al clear o al set con la lógica adecuada, ¿no? Si la señal de reset es activa en 1, tengo que negarla para aplicarla a las entradas asincrónicas. Si esa señal es activa en 0, ya la puedo aplicar directamente. ¿Se entiende la función de clear y set? O de preset y reset y demás. ¿Sí?

Bien. Hay una entrada adicional que tiene la Free Flops. Otra más. No todos, pero algunos sí tienen. ¿Qué es para resolver el siguiente problema? En realidad, típicamente la tiene el flip-flop tipo D. Que es la entrada de Clock Enable. ¿Se acuerdan cuando nosotros dijimos Que el flip flop tipo D era la unidad de almacenamiento del bit básico, no es la unidad básica de almacenamiento de un bit de memoria.

Dijimos, ok, cuando quiero guardar un bit de información, quiero guardar un bit que vale 0 o vale 1, lo presento en la entrada D y cambio la entrada de reloj del D para que suba, para que haga el flanco y ahí queda guardado el bit. Entonces yo haría algo así, ¿no? tendría una lógica que hace el cálculo del valor del bit y esa lógica iría a la entrada D y tendría una lógica de sincronismo o sea una lógica de Sí, de sincronismo.

Que iría a un AND con el clock del sistema. El clock sería el clock general de todo el circuito que estoy diseñando. Y entonces, para guardar el bit solamente en el momento que yo quiero, tendría que aplicar Además del cálculo del valor del bit, para presentarlo en la puerta, digamos en el pin D, la entrada D del circuito FIFLOB tipo D, tendría que tener una lógica de sincronismo que me determine, o lógica más que de sincronismo, lógica de selección, por llamarle para que quede más claro. Una lógica de selección que me diga cuándo quiero guardar.

Porque acuérdense, en el clock es una señal de onda cuadrada, típicamente. Es periódica, está siempre andando, está siempre funcionando. Con lo cual, si yo quiero guardar sólo cuando me interese, tengo que frenar de alguna forma esa señal de clock del sistema y no presentarla siempre en la entrada clock del flip-flop, porque si no, siempre me va a estar guardando lo que aparezca en la entrada d. Bien, esta aproximación, si bien se puede usar, es un tanto riesgosa. ¿Por qué piensan ustedes que esta aproximación es un tanto riesgosa? ¿Ustedes se la jugarían en un circuito así?

Sí. Menos fiable el reloj. ¿Qué reloj? El compañero dice que por el tiempo de propagación se vuelve menos fiable el

## 01:56:14 – 02:01:15

reloj. Y yo pregunto, ¿qué reloj? El que le llega. ¿Y por qué menos fiable? Puedo crear pulso cuando no lo quiero. ¿Por qué? Imagínense ustedes un diagrama en el tiempo. Y acá vamos a Dibujar el Clock del sistema. Que es esa onda cuadrada. Y acá vamos a dibujar la entrada de Clock del Free Flop.

y acá vamos a dibujar la salida de la lógica de selección. Si yo considero estas transiciones lo ideal sería que esta lógica en este momento subiera 1 y se mantuviera estable hasta acá y bajaría a 0 con lo cual el AND me daría esto.

Entonces en este flanco tendría un único flanco activado por la señal de selección. ¿Pero qué pasa si la señal de selección hace esto? O sea, llega correctamente el momento del flanco al reloj a estar en el 1 para seleccionar, con lo cual acá voy a tener un flanco así. Pero después las señales de entrada de esta lógica de selección empiezan a cambiar y por tanto la salida de la lógica de selección empiezan a cambiar. y eventualmente va a pasar por ceros y unos nuevamente hasta volver a quedar en cero cuando venga el próximo francorglobo.

Si yo asumo que solamente en un instante del tiempo, entre comillas, vale 1 la lógica de selección, nada más segura de que mientras esto está ocurriendo, mientras aquí esto sigue, el clock sigue en 1, el clock del sistema sigue en 1, no tenga subidas y bajadas entre 1 y 0 de la señal de selección. ¿Y eso qué genera en el clock del free flop? Genera esto. Genera nuevos flancos, lo que decía el compañero aquí, pulsos espurios, pulsos no deseados, que ¿qué hacen? hacen que vuelva a leer el D y lo grabe. Entonces, en realidad, el D que va a grabar va a ser el que haya en el último flanco, no el que había al momento del flanco del reloj del sistema.

Entonces, dependiendo de la complejidad de esa lógica de selección, dependiendo de algunos otros parámetros, Esto puede ser muy riesgoso porque puede ser que lo que se produzca es almacenamiento de valores no deseados. Porque en realidad lo que ocurre es que estoy activando el reloj del FIFLOB tipo D en momentos no oportunos, no deseados. La forma de resolver este problema es de la siguiente manera.

## 02:01:21 – 02:03:30

es agregando al FreeFLOG en particular del tipo D, que es el más usado para estas cosas, una entrada adicional que se llama Clock Enable, CE. Y lo que hace esto es el siguiente diagrama interno. Lo que hago es en la entrada D del FreeFLOG interno, digamos por decirlo así, Coloco un multiplexor seleccionado por el clock enable. Y entonces, si el clock enable está en 0, lo que hago es guardar Q. O sea, guardo que ya está. Y si el clock enable está en 1, activo guardar a D.

Entonces, de esa manera me evito que esos glitches, esos pequeños pulsitos generados por los tiempos de propagación desiguales que hay en los circuitos, me generen un almacenamiento erróneo de la información que quiero guardar en un cierto instante del tiempo. ¿Se entiende? ¿Sí? Algunos circuitos flip-flops tipo D tienen clock enable, no todos. Si no lo tengo y lo quiero implementar, lo puedo hacer así. Entonces tengo un bloque que lo construyo con un flip-flop tipo D que no tiene clock enable, le agrego ese multiplexor y consigo tener un flip-flop con clock enable.

¿Preguntas? ¿Quedó claro todo esto? ¿Sí? Bueno, buen fin de semana. Nos vemos el lunes.
